"""Animace simulačního běhu – přehrávač zaznamenaných běhů (bez GUI v simulaci).

Skript spustí vybrané scénáře stejným modelem jako ``experiments.py`` (stejné seedy),
z časových značek objednávek a pauz sestaví záznam běhu a vloží ho do samostatné
HTML stránky ``results/animace.html``. Stránka simulaci nepočítá, jen přehrává
uložený průběh: lze ji spustit/zastavit, posouvat v čase, měnit rychlost a přepínat
scénáře a replikace. Otevře se v libovolném prohlížeči bez serveru a bez internetu.

Pracovníci jsou v modelu (i v Petriho síti) nerozlišitelní – značky v R_B, S_B, Pz_B.
Pro kreslení se proto každé obsluze a pauze přidělí „stůl“ (index linky) dodatečně:
nejnižší volný index v okamžiku zahájení. Přidělení nic nemění na výsledcích běhu.

Použití:  python make_animation.py [--reps 5]
"""
from __future__ import annotations

import argparse
import json
import tomllib
from pathlib import Path

import numpy as np

from experiments import build_scenarios
from metrics import compute_metrics
from simulation import generate_inputs, simulate

ROOT = Path(__file__).parent
TEMPLATE = ROOT / "templates" / "animace.html"
OUT = ROOT / "results" / "animace.html"
SB, EB, SK, EK = 1, 2, 3, 4


def assign_slots(intervals: list[tuple[float, float]], capacity: int) -> list[int]:
    """Přidělí intervalům obsazení [start, end) indexy linek 0..capacity−1.

    Při shodném čase se nejdřív uvolní končící obsluhy, teprve pak se obsazuje
    (stejná konvence jako stav v metrics.py: konec v t už linku neblokuje).
    Pokud by současně probíhalo víc obsazení, než je kapacita, vyvolá chybu.
    """
    events = []
    for i, (s, e) in enumerate(intervals):
        events.append((e, 0, i))  # 0 = uvolnění má při shodě času přednost
        events.append((s, 1, i))
    events.sort()
    free = list(range(capacity))
    slot = [-1] * len(intervals)
    for _, kind, i in events:
        if kind == 0:
            if slot[i] >= 0:
                free.append(slot[i])
                free.sort()
        else:
            if not free:
                raise AssertionError("Překročena kapacita pracoviště při přidělování linek")
            slot[i] = free.pop(0)
    return slot


def record_run(cfg, seed: int) -> dict:
    """Spustí jeden běh a vrátí kompaktní záznam pro přehrávač."""
    run = simulate(cfg, generate_inputs(cfg, seed), check_invariants=True)
    t = run.times
    m = compute_metrics(run)
    out = {"B": cfg.n_packers, "K": cfg.n_checkers}
    for st, c0, c1, cap in (("B", SB, EB, cfg.n_packers), ("K", SK, EK, cfg.n_checkers)):
        brk = [(s, e) for (bst, _p, s, e) in run.breaks if bst == st]
        iv = [(float(a), float(b)) for a, b in zip(t[:, c0], t[:, c1])] + brk
        slots = assign_slots(iv, cap)
        out[f"slot{st}"] = slots[: len(t)]
        out[f"brk{st}"] = [[round(s, 3), round(e, 3), sl] for (s, e), sl in zip(brk, slots[len(t):])]
    out["t"] = np.round(t, 3).tolist()
    out["m"] = {k: (None if isinstance(v, float) and v != v else round(v, 2) if isinstance(v, float) else v)
                for k, v in m.items() if k in ("A", "D", "U", "U_QB", "U_SB", "U_QK", "U_SK",
                                              "W_B_mean", "W_K_mean", "rho_B", "rho_K",
                                              "Lq_B_max", "Lq_K_max", "drain_after_H_min")}
    return out


def main(argv: list[str] | None = None) -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--config", default=str(ROOT / "config.toml"))
    ap.add_argument("--reps", type=int, default=5, help="počet replikací k přehrání (od r = 0)")
    args = ap.parse_args(argv)

    conf = tomllib.loads(Path(args.config).read_text(encoding="utf-8"))
    base_seed = int(conf["experiment"]["base_seed"])
    scen = [s for s in build_scenarios(conf) if "sensitivity" not in s.tags]
    loads = {k: {"label": v["label"], "rate": v["rate_per_hour"]} for k, v in conf["loads"].items()}
    bc = conf.get("breaks", {})
    data = {
        "H": float(conf["model"]["shift_length"]),
        "N": int(conf["model"]["total_staff"]),
        "loads": loads,
        "breakLength": bc.get("length"),
        "seeds": [base_seed + r for r in range(args.reps)],
        "runs": {},
    }
    for s in scen:
        for r in range(args.reps):
            data["runs"][f"{s.scenario_id}|{r}"] = record_run(s, base_seed + r)

    html = TEMPLATE.read_text(encoding="utf-8")
    marker = "/*__DATA__*/null"
    assert html.count(marker) == 1, "šablona neobsahuje značku pro data"
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    OUT.write_text(html.replace(marker, payload), encoding="utf-8")
    print(f"Animace uložena: {OUT.relative_to(ROOT)} ({len(data['runs'])} běhů, "
          f"{OUT.stat().st_size / 1e6:.1f} MB)")


if __name__ == "__main__":
    main()
