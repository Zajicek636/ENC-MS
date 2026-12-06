"""Výpočet ukazatelů jednoho běhu ze záznamu časových značek.

Konvence sledovaného intervalu (vlastní návrh):
  * příchody se generují v intervalu [0, H) – objednávka v čase přesně H už nevznikne,
  * událost s časem t ≤ H se považuje za nastalou do konce směny
    (dokončení kontroly přesně v H se počítá mezi dokončené D),
  * vše po H (doběh) se vykazuje zvlášť a do ukazatelů intervalu se nezapočítá.

Vytížení ρ = ∫busy(t)dt / (kapacita·H − čas pauz v [0, H]) – podíl dostupného
pracovního času, kdy pracovník obsluhoval objednávku; bez pauz se jmenovatel rovná c·H.

Stav objednávky v okamžiku H (prázdný start):
  D   … t_eK ≤ H                 S_K … t_sK ≤ H < t_eK
  Q_K … t_eB ≤ H < t_sK          S_B … t_sB ≤ H < t_eB
  Q_B … H < t_sB
"""
from __future__ import annotations

import math

import numpy as np

from simulation import RunRecord

ARR, SB, EB, SK, EK = range(5)


def _overlap(start: np.ndarray, end: np.ndarray, h: float) -> np.ndarray:
    """Délka průniku intervalů [start, end) s [0, H]."""
    return np.clip(np.minimum(end, h) - np.maximum(start, 0.0), 0.0, None)


def _max_level(enter: np.ndarray, leave: np.ndarray, h: float) -> int:
    """Maximální počet současně přítomných v intervalu [0, H] (změny ve stejném čase
    se nejdříve sečtou, teprve pak se hodnota porovná s maximem)."""
    ev_t = np.concatenate([enter[enter <= h], leave[leave <= h]])
    ev_d = np.concatenate([np.ones(np.sum(enter <= h)), -np.ones(np.sum(leave <= h))])
    if len(ev_t) == 0:
        return 0
    order = np.argsort(ev_t, kind="stable")
    ev_t, ev_d = ev_t[order], ev_d[order]
    level, best, i = 0, 0, 0
    while i < len(ev_t):
        j = i
        while j < len(ev_t) and ev_t[j] == ev_t[i]:
            level += ev_d[j]
            j += 1
        best = max(best, level)
        i = j
    return int(best)


def _stats(x: np.ndarray) -> tuple[float, float, float]:
    """(průměr, maximum, součet); prázdný výběr ⇒ průměr i maximum nedefinované (NaN)."""
    if len(x) == 0:
        return math.nan, math.nan, 0.0
    return float(np.mean(x)), float(np.max(x)), float(np.sum(x))


def compute_metrics(run: RunRecord) -> dict[str, float | int | str]:
    cfg = run.config
    h = cfg.shift_length
    t = run.times
    a = t[:, ARR]
    n = len(a)

    in_d = t[:, EK] <= h
    in_sk = (t[:, SK] <= h) & ~in_d
    in_qk = (t[:, EB] <= h) & (t[:, SK] > h)
    in_sb = (t[:, SB] <= h) & (t[:, EB] > h)
    in_qb = t[:, SB] > h
    A, D = n, int(in_d.sum())
    U = int(in_qb.sum() + in_sb.sum() + in_qk.sum() + in_sk.sum())
    assert A == D + U, "bilance objednávek nesouhlasí"

    # Čekání – jen objednávky, které obsluhu v dané fázi zahájily do H (necenzurovaná pozorování)
    started_b = t[:, SB] <= h
    w_b = t[started_b, SB] - a[started_b]
    started_k = t[:, SK] <= h
    w_k = t[started_k, SK] - t[started_k, EB]
    # Pravostranně cenzorovaná čekání: v H stále ve frontě, dosavadní čekání
    cens_b = h - a[in_qb]
    cens_k = h - t[in_qk, EB]

    wb_mean, wb_max, wb_sum = _stats(w_b)
    wk_mean, wk_max, wk_sum = _stats(w_k)

    # Časově vážená délka front ∫Q(t)dt / H a vytížení ∫busy(t)dt / (c·H)
    lq_b = float(_overlap(a, t[:, SB], h).sum() / h)
    lq_k = float(_overlap(t[:, EB], t[:, SK], h).sum() / h)
    busy_b = float(_overlap(t[:, SB], t[:, EB], h).sum())
    busy_k = float(_overlap(t[:, SK], t[:, EK], h).sum())

    # Pauzy: čas pauz v [0, H] a zpoždění skutečného začátku proti plánu
    brk = {"B": [], "K": []}
    for st, planned, start, end in run.breaks:
        brk[st].append((planned, start, end))
    def break_time(st):
        if not brk[st]:
            return 0.0
        arr = np.array(brk[st])
        return float(_overlap(arr[:, 1], arr[:, 2], h).sum())
    def break_delay(st):
        if not brk[st]:
            return math.nan
        arr = np.array(brk[st])
        return float(np.mean(arr[:, 1] - arr[:, 0]))
    brk_b, brk_k = break_time("B"), break_time("K")
    avail_b = cfg.n_packers * h - brk_b   # dostupný pracovní čas baličů v [0, H]
    avail_k = cfg.n_checkers * h - brk_k

    tsys = t[in_d, EK] - a[in_d]
    ts_mean, ts_max, _ = _stats(tsys)
    drain_end = float(np.max(t[:, EK])) if n else math.nan

    return {
        "scenario_id": cfg.scenario_id,
        "load": cfg.load,
        "arrival_rate_per_h": cfg.arrival_rate * 60,
        "B": cfg.n_packers,
        "K": cfg.n_checkers,
        "N": cfg.total_staff,
        "H_min": h,
        "packing": cfg.packing.describe(),
        "checking": cfg.checking.describe(),
        "seed": run.seed,
        "A": A,
        "D": D,
        "U": U,
        "U_QB": int(in_qb.sum()),
        "U_SB": int(in_sb.sum()),
        "U_QK": int(in_qk.sum()),
        "U_SK": int(in_sk.sum()),
        "throughput_per_h": D / h * 60,
        "Lq_B_mean": lq_b,
        "Lq_B_max": _max_level(a, t[:, SB], h),
        "Lq_K_mean": lq_k,
        "Lq_K_max": _max_level(t[:, EB], t[:, SK], h),
        "W_B_n": int(len(w_b)),
        "W_B_mean": wb_mean,
        "W_B_max": wb_max,
        "W_B_sum": wb_sum,
        "W_B_cens_n": int(len(cens_b)),
        "W_B_cens_mean_elapsed": _stats(cens_b)[0],
        "W_K_n": int(len(w_k)),
        "W_K_mean": wk_mean,
        "W_K_max": wk_max,
        "W_K_sum": wk_sum,
        "W_K_cens_n": int(len(cens_k)),
        "W_K_cens_mean_elapsed": _stats(cens_k)[0],
        # vytížení z dostupného pracovního času (kapacita·H minus pauzy v [0, H])
        "rho_B": busy_b / avail_b,
        "rho_K": busy_k / avail_k,
        # vytížení z celé délky směny (včetně času pauz ve jmenovateli)
        "rho_B_shift": busy_b / (cfg.n_packers * h),
        "rho_K_shift": busy_k / (cfg.n_checkers * h),
        "breaks": cfg.breaks.describe() if cfg.breaks else "bez pauz",
        "break_B_min": brk_b,
        "break_K_min": brk_k,
        "break_B_delay_mean": break_delay("B"),
        "break_K_delay_mean": break_delay("K"),
        "T_sys_mean": ts_mean,
        "T_sys_max": ts_max,
        "drain_end_min": drain_end,
        "drain_after_H_min": max(0.0, drain_end - h) if n else 0.0,
    }
