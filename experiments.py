"""Definice scénářů, replikace, agregace a export výsledků.

Spuštění:  python experiments.py [--config config.toml] [--out results]

Výstupy (adresář results/):
  runs.csv              – neagregované výsledky každé replikace každého scénáře
  summary.csv           – agregace přes replikace (n, průměr, výb. sm. odchylka, 95% IS)
  paired_diff.csv       – párové rozdíly vůči základnímu scénáři a vůči nejlepší variantě
  recommendation.json   – výsledek předem stanoveného rozhodovacího pravidla
  metadata.json         – verze, konfigurace, seedy, příkaz a čas spuštění
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import hashlib
import json
import math
import platform
import sys
import time
import tomllib
from pathlib import Path

import numpy as np
import simpy

from metrics import compute_metrics
from simulation import BreakPlan, ScenarioConfig, ServiceDist, generate_inputs, simulate

# Kritické hodnoty Studentova t-rozdělení t_{0,975; df} (oboustranný 95% IS).
_T975 = {1: 12.706, 2: 4.303, 3: 3.182, 4: 2.776, 5: 2.571, 6: 2.447, 7: 2.365, 8: 2.306,
         9: 2.262, 10: 2.228, 11: 2.201, 12: 2.179, 13: 2.160, 14: 2.145, 15: 2.131,
         16: 2.120, 17: 2.110, 18: 2.101, 19: 2.093, 20: 2.086, 21: 2.080, 22: 2.074,
         23: 2.069, 24: 2.064, 25: 2.060, 26: 2.056, 27: 2.052, 28: 2.048, 29: 2.045,
         30: 2.042, 40: 2.021, 60: 2.000, 120: 1.980}


def t975(df: int) -> float:
    if df < 1:
        return math.nan
    if df in _T975:
        return _T975[df]
    keys = sorted(k for k in _T975 if k <= df)
    return _T975[keys[-1]] if df <= 120 else 1.960  # konzervativně nejbližší nižší df


SUMMARY_METRICS = ["A", "D", "U", "U_QB", "U_SB", "U_QK", "U_SK", "throughput_per_h",
                   "Lq_B_mean", "Lq_B_max", "Lq_K_mean", "Lq_K_max", "W_B_mean", "W_B_max",
                   "W_K_mean", "W_K_max", "W_B_cens_n", "W_K_cens_n", "rho_B", "rho_K",
                   "rho_B_shift", "rho_K_shift", "break_B_min", "break_K_min",
                   "break_B_delay_mean", "break_K_delay_mean", "T_sys_mean", "drain_after_H_min"]


def load_config(path: Path) -> dict:
    with open(path, "rb") as f:
        return tomllib.load(f)


def _dist(d: dict, override: str | None = None) -> ServiceDist:
    kind = override or d["distribution"]
    return ServiceDist(kind, float(d["mean"]), int(d.get("k", 1)) if kind == "erlang" else 1)


def build_scenarios(conf: dict) -> list[ScenarioConfig]:
    n = int(conf["model"]["total_staff"])
    h = float(conf["model"]["shift_length"])
    if conf["arrivals"]["distribution"] != "exponential":
        raise ValueError("Podporován je Poissonův proces příchodů (exponenciální intervaly)")
    loads = conf["loads"]
    if loads["high"]["rate_per_hour"] <= loads["base"]["rate_per_hour"]:
        raise ValueError("Zvýšená intenzita musí být skutečně vyšší než základní")
    splits = [(b, n - b) for b in range(1, n)] if conf["experiment"]["splits"] == "all" \
        else [tuple(s) for s in conf["experiment"]["splits"]]
    if len(splits) < 2:
        raise ValueError("N musí umožnit porovnání alespoň dvou rozdělení (N ≥ 3)")
    base = conf["experiment"]["baseline"]
    pk, ck = conf["service"]["packing"], conf["service"]["checking"]
    bc = conf.get("breaks", {})
    plan = BreakPlan(float(bc["length"]), float(bc["window_start"])) if bc.get("enabled") else None

    out: list[ScenarioConfig] = []
    for load in ("base", "high"):
        lam = float(loads[load]["rate_per_hour"]) / 60.0
        for b, k in splits:
            tags = ("main",)
            if load == base["load"] and b == base["packers"] and k == base["checkers"]:
                tags = ("main", "baseline")
            out.append(ScenarioConfig(f"{load}_B{b}K{k}", load, lam, b, k, n, h,
                                      _dist(pk), _dist(ck), tags, plan))
    if plan is not None and bc.get("compare_without_breaks"):
        for load in ("base", "high"):
            lam = float(loads[load]["rate_per_hour"]) / 60.0
            for b, k in splits:
                out.append(ScenarioConfig(f"nobreak_{load}_B{b}K{k}", load, lam, b, k, n, h,
                                          _dist(pk), _dist(ck), ("nobreak",), None))
    sens = conf.get("sensitivity", {})
    if sens.get("enabled"):
        kind = sens["distribution"]
        for load in sens["loads"]:
            lam = float(loads[load]["rate_per_hour"]) / 60.0
            for b, k in sens["splits"]:
                out.append(ScenarioConfig(f"sens-{kind}_{load}_B{b}K{k}", load, lam, b, k, n, h,
                                          _dist(pk, kind), _dist(ck, kind), ("sensitivity",), plan))
    for s in out:
        s.validate()  # neplatné scénáře se nespustí
    return out


def run_all(scenarios: list[ScenarioConfig], replications: int, base_seed: int) -> list[dict]:
    rows = []
    for s in scenarios:
        for r in range(replications):
            seed = base_seed + r  # stejný seed pro všechna B/K ⇒ párové srovnání
            inputs = generate_inputs(s, seed)
            run = simulate(s, inputs, check_invariants=True)
            row = compute_metrics(run)
            row["replication"] = r
            row["group"] = next(g for g in ("sensitivity", "nobreak", "main") if g in s.tags)
            row["baseline"] = "baseline" in s.tags
            rows.append(row)
    return rows


def summarize(rows: list[dict]) -> list[dict]:
    out = []
    by_sc: dict[str, list[dict]] = {}
    for r in rows:
        by_sc.setdefault(r["scenario_id"], []).append(r)
    for sid, rs in by_sc.items():
        first = rs[0]
        row = {k: first[k] for k in ("scenario_id", "group", "baseline", "load", "arrival_rate_per_h",
                                     "B", "K", "N", "H_min", "packing", "checking", "breaks")}
        row["replications"] = len(rs)
        for m in SUMMARY_METRICS:
            x = np.array([r[m] for r in rs], dtype=float)
            x = x[np.isfinite(x)]
            nv = len(x)
            mean = float(np.mean(x)) if nv else math.nan
            sd = float(np.std(x, ddof=1)) if nv > 1 else math.nan
            row[f"{m}__n"] = nv
            row[f"{m}__mean"] = mean
            row[f"{m}__sd"] = sd
            row[f"{m}__ci95"] = t975(nv - 1) * sd / math.sqrt(nv) if nv > 1 else math.nan
        # Vážený průměr čekání přes všechny objednávky všech replikací (≠ průměr průměrů)
        for st in ("B", "K"):
            tot_n = sum(r[f"W_{st}_n"] for r in rs)
            row[f"W_{st}_pooled_mean"] = sum(r[f"W_{st}_sum"] for r in rs) / tot_n if tot_n else math.nan
            row[f"W_{st}_pooled_n"] = tot_n
        out.append(row)
    return out


def paired(rows: list[dict], a: str, b: str, metric: str) -> dict:
    """Párový rozdíl metric(a) − metric(b) přes replikace se stejným seedem."""
    ra = {r["replication"]: r[metric] for r in rows if r["scenario_id"] == a}
    rb = {r["replication"]: r[metric] for r in rows if r["scenario_id"] == b}
    d = np.array([ra[i] - rb[i] for i in sorted(ra) if i in rb
                  and math.isfinite(ra[i]) and math.isfinite(rb[i])], dtype=float)
    n = len(d)
    mean = float(d.mean()) if n else math.nan
    sd = float(d.std(ddof=1)) if n > 1 else math.nan
    hw = t975(n - 1) * sd / math.sqrt(n) if n > 1 else math.nan
    base_mean = float(np.mean([rb[i] for i in rb if math.isfinite(rb[i])])) if rb else math.nan
    rel = mean / base_mean * 100 if base_mean not in (0.0,) and math.isfinite(base_mean) else math.nan
    return {"a": a, "b": b, "metric": metric, "n": n, "diff_mean": mean, "diff_sd": sd,
            "ci95_low": mean - hw if n > 1 else math.nan, "ci95_high": mean + hw if n > 1 else math.nan,
            "rel_pct_vs_b": rel,
            "significant": bool(n > 1 and (mean - hw > 0 or mean + hw < 0))}


def decide(rows: list[dict], summary: list[dict], load: str, group: str = "main") -> dict:
    """Předem stanovené rozhodovací pravidlo (vlastní návrh, ne požadavek Z1):

    1. Kandidát = varianta s nejvyšším průměrným D.
    2. Varianty, jejichž párový rozdíl D vůči kandidátovi není statisticky významný
       (95% IS rozdílu obsahuje 0), tvoří skupinu „srovnatelných“.
    3. Ve skupině se volí nejnižší součet vážených průměrných čekání W_B + W_K.
       (U se samostatně neporovnává: při párovém návrhu mají varianty téhož zatížení
       stejné A, takže U = A − D je jen zrcadlem D – oprava pravidla, viz decisions.md.)
    4. Vytížení a maxima front se uvádějí jako doplňující informace.
    """
    cand = [s for s in summary if s["load"] == load and s["group"] == group]
    best = max(cand, key=lambda s: s["D__mean"])
    group = []
    for s in cand:
        if s["scenario_id"] == best["scenario_id"]:
            group.append(s)
            continue
        p = paired(rows, s["scenario_id"], best["scenario_id"], "D")
        if not p["significant"]:
            group.append(s)

    def wait_key(s):
        wb = s["W_B_pooled_mean"] if math.isfinite(s["W_B_pooled_mean"]) else math.inf
        wk = s["W_K_pooled_mean"] if math.isfinite(s["W_K_pooled_mean"]) else math.inf
        return wb + wk

    chosen = min(group, key=wait_key)
    return {
        "load": load,
        "max_D_variant": best["scenario_id"],
        "comparable_by_D": [s["scenario_id"] for s in group],
        "recommended": chosen["scenario_id"],
        "recommended_B": chosen["B"],
        "recommended_K": chosen["K"],
        "rule": "max D; mezi variantami bez významného párového rozdílu D min (W_B + W_K)",
        "wait_sum_by_variant": {s["scenario_id"]: wait_key(s) for s in group},
    }


def write_csv(path: Path, rows: list[dict]) -> None:
    keys: list[str] = []
    for r in rows:
        for k in r:
            if k not in keys:
                keys.append(k)
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=keys)
        w.writeheader()
        for r in rows:
            w.writerow({k: ("" if isinstance(v, float) and math.isnan(v) else v) for k, v in r.items()})


def main(argv: list[str] | None = None) -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--config", default="config.toml")
    ap.add_argument("--out", default="results")
    args = ap.parse_args(argv)

    cfg_path, out = Path(args.config), Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    conf = load_config(cfg_path)
    reps = int(conf["experiment"]["replications"])
    base_seed = int(conf["experiment"]["base_seed"])
    if reps < 2:
        raise ValueError("Pro náhodné vstupy jsou nutné alespoň 2 replikace")

    t0 = time.perf_counter()
    scenarios = build_scenarios(conf)
    rows = run_all(scenarios, reps, base_seed)
    summary = summarize(rows)
    elapsed = time.perf_counter() - t0

    # Párové rozdíly: každá varianta vs. základní scénář téhož zatížení a vs. 3/3 při vyšší zátěži
    base = conf["experiment"]["baseline"]
    diffs = []
    for load in ("base", "high"):
        ref = f"{load}_B{base['packers']}K{base['checkers']}"
        for s in summary:
            if s["load"] == load and s["group"] == "main" and s["scenario_id"] != ref:
                for m in ("D", "U", "W_B_mean", "W_K_mean", "Lq_B_mean", "Lq_K_mean", "rho_B", "rho_K"):
                    diffs.append({"reference": ref, **paired(rows, s["scenario_id"], ref, m)})
    # Vliv intenzity při stejném rozdělení (párováno seedem; vstupy časově zhuštěny)
    for s in summary:
        if s["load"] == "high" and s["group"] == "main":
            ref = s["scenario_id"].replace("high_", "base_")
            for m in ("D", "U", "W_B_mean", "W_K_mean"):
                diffs.append({"reference": ref, **paired(rows, s["scenario_id"], ref, m)})

    # Vliv pauz při stejném rozdělení a zatížení (párováno seedem, identické vstupy)
    for s in summary:
        if s["group"] == "main":
            ref = "nobreak_" + s["scenario_id"]
            if any(x["scenario_id"] == ref for x in summary):
                for m in ("D", "U", "W_B_mean", "W_K_mean", "Lq_B_mean", "Lq_K_mean"):
                    diffs.append({"reference": ref, **paired(rows, s["scenario_id"], ref, m)})

    rec = {load: decide(rows, summary, load) for load in ("base", "high")}
    if any(s["group"] == "nobreak" for s in summary):
        rec["without_breaks"] = {load: decide(rows, summary, load, group="nobreak") for load in ("base", "high")}
    # Citlivost: zachová se pořadí doporučené varianty i při exponenciálních dobách obsluhy?
    sens = [s for s in summary if s["group"] == "sensitivity"]
    if sens:
        rec["sensitivity"] = {}
        for load in conf["sensitivity"]["loads"]:
            items = [s for s in sens if s["load"] == load]
            rec["sensitivity"][load] = {s["scenario_id"]: {"D": s["D__mean"], "U": s["U__mean"],
                                                           "W_B": s["W_B_pooled_mean"],
                                                           "W_K": s["W_K_pooled_mean"]} for s in items}
            if len(items) >= 2:
                a, b = items[0]["scenario_id"], items[1]["scenario_id"]
                rec["sensitivity"][load]["paired_D"] = paired(rows, b, a, "D")
                rec["sensitivity"][load]["paired_U"] = paired(rows, b, a, "U")

    write_csv(out / "runs.csv", rows)
    write_csv(out / "summary.csv", summary)
    write_csv(out / "paired_diff.csv", diffs)
    with open(out / "recommendation.json", "w", encoding="utf-8") as f:
        json.dump(rec, f, ensure_ascii=False, indent=2)
    meta = {
        "command": " ".join([Path(sys.executable).name] + sys.argv),
        "started_utc": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
        "elapsed_s": round(elapsed, 2),
        "python": platform.python_version(),
        "simpy": simpy.__version__,
        "numpy": np.__version__,
        "platform": platform.platform(),
        "config_file": str(cfg_path),
        "config_sha256": hashlib.sha256(cfg_path.read_bytes()).hexdigest(),
        "config": conf,
        "replications": reps,
        "seeds": [base_seed + r for r in range(reps)],
        "scenarios": [s.scenario_id for s in scenarios],
        "n_runs": len(rows),
    }
    with open(out / "metadata.json", "w", encoding="utf-8") as f:
        json.dump(meta, f, ensure_ascii=False, indent=2)
    print(f"Hotovo: {len(scenarios)} scénářů × {reps} replikací = {len(rows)} běhů za {elapsed:.1f} s")
    short = {k: {ld: v[ld]["recommended"] for ld in ("base", "high")} if k == "without_breaks"
             else v["recommended"] for k, v in rec.items() if k != "sensitivity"}
    print(json.dumps(short, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
