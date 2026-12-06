"""Deterministické a hraniční testy modelu (krok 6 – verifikace).

TESTOVACÍ DATA: všechny vstupy v tomto souboru jsou ručně zvolená testovací data,
nejsou součástí experimentů ani výsledků v results/.
Spuštění:  python -m pytest -v
"""
import math
import sys
from pathlib import Path

import numpy as np
import pytest
import simpy

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from experiments import build_scenarios, load_config, paired, run_all  # noqa: E402
from metrics import compute_metrics  # noqa: E402
from petri_net import PLACES, PetriNetMarking, TransitionNotEnabled, check_structure  # noqa: E402
from simulation import BreakPlan, OrderInputs, ScenarioConfig, ServiceDist, generate_inputs, simulate  # noqa: E402

DET = ServiceDist("deterministic", 1.0)


def cfg(B=1, K=1, H=100.0, lam=0.5, pack=None, check=None, sid="test", breaks=None):
    return ScenarioConfig(sid, "test", lam, B, K, B + K, H, pack or DET, check or DET, breaks=breaks)


def run(c, arr, pack, check, **kw):
    r = simulate(c, OrderInputs(np.array(arr, float), np.array(pack, float), np.array(check, float)), **kw)
    return r, compute_metrics(r)


# --- Petriho síť -----------------------------------------------------------------
def test_petri_structure_invariants():
    assert all(check_structure().values())


def test_petri_cannot_check_before_packing():
    net = PetriNetMarking(1, 1)
    net.fire("t_arr")
    with pytest.raises(TransitionNotEnabled):
        net.fire("t_sK")  # Q_K je prázdné ⇒ kontrola nemůže začít před dokončením balení
    net.fire("t_sB")
    with pytest.raises(TransitionNotEnabled):
        net.fire("t_sB")  # žádný volný balič ani čekající objednávka


# --- Jedna objednávka --------------------------------------------------------------
def test_single_order():
    r, m = run(cfg(), [2.0], [5.0], [3.0], keep_log=True)
    assert r.times[0].tolist() == [2.0, 2.0, 7.0, 7.0, 10.0]
    assert m["W_B_mean"] == 0 and m["W_K_mean"] == 0
    assert m["T_sys_mean"] == 8.0 and m["D"] == 1 and m["U"] == 0
    assert [e[1] for e in r.log] == ["t_arr", "t_sB", "t_eB", "t_sK", "t_eK"]
    final = dict(zip(PLACES, r.log[-1][3]))
    assert final == {"G": 1, "Q_B": 0, "S_B": 0, "R_B": 1, "Pc_B": 0, "Pz_B": 0,
                     "Q_K": 0, "S_K": 0, "R_K": 1, "Pc_K": 0, "Pz_K": 0, "D": 1}  # oba zdroje uvolněny
    assert m["rho_B"] == pytest.approx(5 / 100) and m["rho_K"] == pytest.approx(3 / 100)


# --- Fronta a FIFO při jednom pracovníkovi --------------------------------------------
def test_fifo_single_server_hand_calculated():
    # příchody 0,1,2; balení 4; kontrola 1  ⇒ balení 0–4, 4–8, 8–12; kontrola 4–5, 8–9, 12–13
    r, m = run(cfg(H=100), [0, 1, 2], [4, 4, 4], [1, 1, 1])
    np.testing.assert_allclose(r.times[:, 1], [0, 4, 8])
    np.testing.assert_allclose(r.times[:, 4], [5, 9, 13])
    assert m["W_B_mean"] == pytest.approx((0 + 3 + 6) / 3)
    assert m["W_K_mean"] == 0
    # ∫Q_B = (4−1) + (8−2) = 9 ⇒ průměr 9/100; maximum 2 (v čase 2 čekají obj. 2 a 3)
    assert m["Lq_B_mean"] == pytest.approx(9 / 100) and m["Lq_B_max"] == 2
    assert m["rho_B"] == pytest.approx(12 / 100)


def test_fifo_order_kept_with_different_service_times():
    r, _ = run(cfg(), [0, 0.1, 0.2, 0.3], [5, 1, 1, 1], [0.5] * 4)
    assert list(np.argsort(r.times[:, 1], kind="stable")) == [0, 1, 2, 3]


def test_queue_before_checking():
    # balení rychlé (1), kontrola pomalá (5) ⇒ fronta vzniká před kontrolou
    r, m = run(cfg(B=1, K=1), [0, 0, 0], [1, 1, 1], [5, 5, 5])
    np.testing.assert_allclose(r.times[:, 3], [1, 6, 11])
    assert m["W_K_mean"] == pytest.approx((0 + 4 + 8) / 3)
    # Q_K: obj.2 čeká 2–6, obj.3 čeká 3–11 ⇒ v intervalu 3–6 čekají dvě ⇒ maximum 2
    assert m["Lq_K_max"] == 2
    assert m["Lq_K_mean"] == pytest.approx((4 + 8) / 100)


# --- Paralelní obsluha --------------------------------------------------------------
def test_parallel_capacity():
    r, m = run(cfg(B=2, K=1), [0, 0, 0], [4, 4, 4], [1, 1, 1])
    np.testing.assert_allclose(r.times[:, 1], [0, 0, 4])  # dva baliči současně, třetí čeká
    # souběžně nejvýše kapacita
    starts, ends = r.times[:, 1], r.times[:, 2]
    for t in np.linspace(0, 10, 101):
        assert np.sum((starts <= t) & (t < ends)) <= 2
    # balení obj. 3 (4–8) se překrývá s kontrolou obj. 1 (4–5): fáze se mohou překrývat
    assert r.times[2, 1] < r.times[0, 4]


# --- Hraniční stavy na konci směny H ----------------------------------------------------
def test_states_at_horizon():
    # H = 10, B = K = 1. Obj.0: 0–4 balení, 4–6 kontrola (hotovo). Obj.1: příchod 1,
    # balení 4–10, kontrola 10–12 ⇒ dokončení balení přesně v H ⇒ v H je v S_K (t_sK = 10 ≤ H).
    # Obj.2: příchod 2, balení 10–… ⇒ v H stále ve frontě Q_B? (t_sB = 10 ≤ H ⇒ S_B).
    # Obj.3: příchod 9 ⇒ v H čeká ve Q_B (cenzorované čekání 1).
    r, m = run(cfg(H=10), [0, 1, 2, 9], [4, 6, 3, 1], [2, 2, 2, 2])
    assert m["A"] == 4 and m["D"] == 1 and m["U"] == 3
    assert (m["U_QB"], m["U_SB"], m["U_QK"], m["U_SK"]) == (1, 1, 0, 1)
    assert m["W_B_n"] == 3 and m["W_B_cens_n"] == 1 and m["W_B_cens_mean_elapsed"] == pytest.approx(1)
    assert m["drain_after_H_min"] > 0  # doběh vykázán zvlášť
    assert m["throughput_per_h"] == pytest.approx(1 / 10 * 60)


def test_completion_exactly_at_H_counts_as_done():
    r, m = run(cfg(H=10), [0], [6], [4])
    assert r.times[0, 4] == 10 and m["D"] == 1 and m["U"] == 0


def test_order_in_service_at_H_not_counted():
    r, m = run(cfg(H=10), [5], [3], [4])  # kontrola 8–12
    assert m["D"] == 0 and m["U_SK"] == 1
    assert m["rho_K"] == pytest.approx(2 / 10)  # obsazenost oříznuta na [0, H]


def test_simpy_run_until_does_not_process_events_at_until():
    """Dokumentace chování API: env.run(until=H) nezpracuje události naplánované přesně na H.
    Proto model hranici H neurčuje pomocí run(until), ale z časových značek."""
    env = simpy.Environment()
    done = []

    def p():
        yield env.timeout(10)
        done.append(env.now)

    env.process(p())
    env.run(until=10)
    assert done == []


# --- Nulové příchody a neplatná konfigurace -------------------------------------------
def test_zero_arrivals():
    c = cfg(lam=0.0)
    inp = generate_inputs(c, seed=1)
    assert len(inp.arrival_times) == 0
    m = compute_metrics(simulate(c, inp))
    assert m["A"] == m["D"] == m["U"] == 0
    assert math.isnan(m["W_B_mean"]) and m["W_B_n"] == 0  # nedefinováno, ne 0
    assert m["rho_B"] == 0 and m["Lq_B_mean"] == 0


@pytest.mark.parametrize("kw", [dict(B=0, K=6), dict(B=6, K=0), dict(lam=-1.0), dict(H=0.0),
                                dict(lam=math.inf), dict(pack=ServiceDist("erlang", -1.0, 2)),
                                dict(check=ServiceDist("erlang", 3.0, 0)),
                                dict(pack=ServiceDist("normal", 3.0))])
def test_invalid_config_rejected(kw):
    with pytest.raises(ValueError):
        cfg(**kw).validate()


def test_staff_sum_must_match_N():
    c = ScenarioConfig("x", "t", 0.5, 2, 2, 6, 100.0, DET, DET)
    with pytest.raises(ValueError):
        c.validate()


def test_invalid_inputs_rejected():
    with pytest.raises(ValueError):
        OrderInputs(np.array([1.0, 0.5]), np.ones(2), np.ones(2))
    with pytest.raises(ValueError):
        simulate(cfg(H=5), OrderInputs(np.array([6.0]), np.ones(1), np.ones(1)))


# --- Náhodné běhy: invarianty, rozsahy, reprodukovatelnost, párování -----------------------
ERL = dict(pack=ServiceDist("erlang", 5.0, 2), check=ServiceDist("erlang", 3.0, 3))


@pytest.mark.parametrize("B,K,lam", [(3, 3, 0.5), (4, 2, 0.65), (1, 5, 0.65), (5, 1, 0.5)])
def test_random_run_invariants_and_ranges(B, K, lam):
    c = cfg(B=B, K=K, H=480, lam=lam, **ERL)
    r = simulate(c, generate_inputs(c, 123), check_invariants=True)  # invarianty při každém odpálení
    m = compute_metrics(r)
    assert m["A"] == m["D"] + m["U"] and m["D"] <= m["A"]
    assert 0 <= m["rho_B"] <= 1 and 0 <= m["rho_K"] <= 1
    assert m["Lq_B_mean"] >= 0 and m["Lq_K_mean"] >= 0
    assert (m["W_B_n"] == 0 or m["W_B_mean"] >= 0) and (m["W_K_n"] == 0 or m["W_K_mean"] >= 0)
    assert r.fired["t_arr"] == m["A"]


def test_reproducibility_and_independence():
    c = cfg(B=3, K=3, H=480, **ERL)
    m1 = compute_metrics(simulate(c, generate_inputs(c, 7)))
    _ = compute_metrics(simulate(c, generate_inputs(c, 8)))  # jiný běh mezi tím
    m2 = compute_metrics(simulate(c, generate_inputs(c, 7)))
    assert m1 == m2
    m3 = compute_metrics(simulate(c, generate_inputs(c, 8)))
    assert m3["A"] != m1["A"] or m3["W_B_mean"] != m1["W_B_mean"]


def test_common_random_numbers_across_splits_and_loads():
    a = generate_inputs(cfg(B=3, K=3, H=480, lam=0.5, **ERL), 11)
    b = generate_inputs(cfg(B=4, K=2, H=480, lam=0.5, **ERL), 11)
    np.testing.assert_array_equal(a.arrival_times, b.arrival_times)
    np.testing.assert_array_equal(a.packing_times, b.packing_times)
    hi = generate_inputs(cfg(B=4, K=2, H=480, lam=0.65, **ERL), 11)
    n = len(a.arrival_times)
    np.testing.assert_allclose(hi.arrival_times[: min(n, len(hi.arrival_times))],
                               (a.arrival_times * 0.5 / 0.65)[: min(n, len(hi.arrival_times))])
    np.testing.assert_array_equal(hi.packing_times[:n], a.packing_times)


def test_input_distributions_have_expected_means():
    c = cfg(B=3, K=3, H=200000, lam=0.5, **ERL)
    inp = generate_inputs(c, 99)
    assert np.mean(np.diff(inp.arrival_times)) == pytest.approx(2.0, rel=0.02)
    assert np.mean(inp.packing_times) == pytest.approx(5.0, rel=0.02)
    assert np.mean(inp.checking_times) == pytest.approx(3.0, rel=0.02)
    assert np.all(inp.packing_times > 0) and np.all(inp.checking_times > 0)


def test_experiment_pipeline_small():
    conf = load_config(Path(__file__).resolve().parents[1] / "config.toml")
    sc = build_scenarios(conf)
    assert {(s.n_packers, s.n_checkers) for s in sc if s.load == "base" and "main" in s.tags} == \
        {(1, 5), (2, 4), (3, 3), (4, 2), (5, 1)}
    assert all(s.n_packers + s.n_checkers == 6 for s in sc)
    rows = run_all([s for s in sc if s.scenario_id in ("base_B3K3", "base_B4K2")], 3, 1)
    p = paired(rows, "base_B4K2", "base_B3K3", "A")
    assert p["diff_mean"] == 0  # stejné vstupy ⇒ stejný počet příchodů


# --- Střídavé pauzy -------------------------------------------------------------
BRK = BreakPlan(length=30.0, window_start=10.0)


def test_order_waits_while_only_worker_is_on_break():
    # B = K = 1; pauza baliče 10–40, kontrolora 10–40. Objednávka v čase 15 čeká do 40.
    r, m = run(cfg(H=200, breaks=BRK), [15.0], [5.0], [3.0])
    assert r.times[0].tolist() == [15.0, 40.0, 45.0, 45.0, 48.0]
    assert m["W_B_mean"] == 25.0
    assert sorted(r.breaks) == [("B", 10.0, 10.0, 40.0), ("K", 10.0, 10.0, 40.0)]
    assert m["break_B_min"] == 30.0 and m["break_K_min"] == 30.0


def test_break_does_not_interrupt_service_and_has_priority():
    # Obj.0 se balí 5–15; pauza plánovaná na 10 začne až v 15 (obsluha se nepřerušuje).
    # Obj.1 přijde v 12 a čeká; pauza má přednost ⇒ obj.1 začne až po pauze v 45.
    r, m = run(cfg(H=200, breaks=BRK), [5.0, 12.0], [10.0, 2.0], [1.0, 1.0])
    pack_break = [b for b in r.breaks if b[0] == "B"][0]
    assert pack_break == ("B", 10.0, 15.0, 45.0)
    assert r.times[1, 1] == 45.0
    assert m["break_B_delay_mean"] == 5.0


def test_breaks_staggered_one_at_a_time_and_each_worker_once():
    c = cfg(B=4, K=2, H=480, lam=0.65, breaks=BreakPlan(30.0, 180.0), **ERL)
    r = simulate(c, generate_inputs(c, 5), check_invariants=True)
    for st, n in (("B", 4), ("K", 2)):
        bl = sorted(b for b in r.breaks if b[0] == st)
        assert len(bl) == n and r.fired[f"t_bs{st}"] == n and r.fired[f"t_be{st}"] == n
        for (_, _, s1, e1), (_, _, s2, _) in zip(bl, bl[1:]):
            assert s2 >= e1  # nepřekrývají se ⇒ nejvýše jeden na pauze
        assert all(start >= planned for _, planned, start, _ in bl)
    m = compute_metrics(r)
    assert 0 <= m["rho_B"] <= 1 and 0 <= m["rho_K"] <= 1
    assert m["rho_B"] >= m["rho_B_shift"]
    assert m["break_B_min"] == pytest.approx(120.0) and m["break_K_min"] == pytest.approx(60.0)


def test_breaks_change_nothing_when_disabled():
    c0 = cfg(B=3, K=3, H=480, **ERL)
    inp = generate_inputs(c0, 3)
    m0 = compute_metrics(simulate(c0, inp))
    assert m0["break_B_min"] == 0 and m0["rho_B"] == m0["rho_B_shift"]
    c1 = cfg(B=3, K=3, H=480, breaks=BreakPlan(30.0, 180.0), **ERL)
    m1 = compute_metrics(simulate(c1, inp))
    assert m1["A"] == m0["A"]  # stejné vstupy, pauzy mění jen dostupnou kapacitu
    assert m1["break_B_min"] == pytest.approx(90.0) and m1["break_K_min"] == pytest.approx(90.0)


def test_break_plan_validation():
    with pytest.raises(ValueError):
        cfg(B=5, K=1, H=300, breaks=BreakPlan(30.0, 180.0)).validate()  # 180 + 5·30 > 300
    with pytest.raises(ValueError):
        cfg(breaks=BreakPlan(0.0, 10.0)).validate()
    with pytest.raises(ValueError):
        cfg(breaks=BreakPlan(30.0, -1.0)).validate()


def test_petri_break_priority_structure():
    net = PetriNetMarking(1, 1, breaks=True)
    net.fire("t_bsB")
    with pytest.raises(TransitionNotEnabled):
        net.fire("t_bsB")  # druhá pauza: žádný volný balič (a kapacita Pz_B = 1)
    net.fire("t_arr")
    with pytest.raises(TransitionNotEnabled):
        net.fire("t_sB")  # jediný balič je na pauze
    net.fire("t_beB")
    net.fire("t_sB")
    assert net.m["Pc_B"] == 0 and net.m["S_B"] == 1


def test_petri_two_breaks_cannot_overlap():
    net = PetriNetMarking(2, 1, breaks=True)
    net.fire("t_bsB")
    assert not net.enabled("t_bsB")  # R_B = 1, Pc_B = 1, ale C(Pz_B) = 1


# --- Animace (přehrávač zaznamenaného běhu) -----------------------------------------
def test_animation_slot_assignment_handover_and_capacity():
    from make_animation import assign_slots
    # konec a začátek ve stejném čase: linka se uvolní dřív, než se znovu obsadí
    assert assign_slots([(0, 5), (5, 8), (1, 3)], 2) == [0, 0, 1]
    with pytest.raises(AssertionError):
        assign_slots([(0, 5), (1, 6), (2, 7)], 2)


def test_animation_record_consistent_with_model():
    from make_animation import record_run
    plan = BreakPlan(30.0, 180.0)
    c = cfg(B=3, K=2, H=480.0, lam=0.6, pack=ServiceDist("erlang", 5.0, 2),
            check=ServiceDist("erlang", 3.0, 3), breaks=plan)
    rec = record_run(c, seed=7)
    t = np.array(rec["t"])
    for st, cap, c0, c1 in (("B", 3, 1, 2), ("K", 2, 3, 4)):
        iv = [(a, b, s) for (a, b), s in zip(t[:, [c0, c1]], rec[f"slot{st}"])]
        iv += [(a, b, s) for a, b, s in rec[f"brk{st}"]]
        assert len(rec[f"brk{st}"]) == cap and all(0 <= s < cap for *_, s in iv)
        for s in range(cap):  # na jedné lince se obsazení nepřekrývají
            same = sorted((a, b) for a, b, x in iv if x == s)
            assert all(b1 <= a2 + 1e-3 for (_, b1), (a2, _) in zip(same, same[1:]))
    assert rec["m"]["A"] == rec["m"]["D"] + rec["m"]["U"] == len(t)
