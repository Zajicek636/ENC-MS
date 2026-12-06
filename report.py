"""Grafy výsledků z results/summary.csv (a ilustrační průběh front).

Spuštění:  python report.py   (po experiments.py)
Grafy se ukládají do results/fig_*.png. Hodnoty jsou průměry přes replikace,
chybové úsečky = 95% interval spolehlivosti (t-rozdělení, n = počet replikací).
"""
from __future__ import annotations

import csv
import math
import tomllib
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

from experiments import build_scenarios  # noqa: E402
from simulation import generate_inputs, simulate  # noqa: E402

OUT = Path("results")
LOADS = {"base": "základní 30 obj./h", "high": "zvýšená 39 obj./h"}
COLORS = {"base": "#4C78A8", "high": "#E45756"}


def f(x: str) -> float:
    return float(x) if x not in ("", None) else math.nan


def load_summary():
    with open(OUT / "summary.csv", encoding="utf-8") as fh:
        return [r for r in csv.DictReader(fh) if r["group"] == "main"]


def series(rows, load, metric):
    rs = sorted([r for r in rows if r["load"] == load], key=lambda r: int(r["B"]))
    labels = [f"{r['B']}/{r['K']}" for r in rs]
    mean = np.array([f(r[f"{metric}__mean"]) for r in rs])
    ci = np.array([f(r[f"{metric}__ci95"]) for r in rs])
    return labels, mean, ci


def grouped(ax, rows, metric, ylabel, title):
    w = 0.38
    for i, load in enumerate(LOADS):
        labels, m, ci = series(rows, load, metric)
        x = np.arange(len(labels))
        ax.bar(x + (i - 0.5) * w, m, w, yerr=ci, capsize=3, color=COLORS[load], label=LOADS[load])
    ax.set_xticks(np.arange(len(labels)), labels)
    ax.set_xlabel("rozdělení zaměstnanců B/K (baliči/kontroloři), N = 6")
    ax.set_ylabel(ylabel)
    ax.set_title(title)
    ax.grid(axis="y", alpha=0.3)
    ax.legend()


def fig_completed(rows):
    fig, ax = plt.subplots(figsize=(8, 4.6))
    grouped(ax, rows, "D", "dokončené objednávky D za směnu [ks]", "Dokončené objednávky (H = 480 min)")
    for load in LOADS:
        a = np.mean([f(r["A__mean"]) for r in rows if r["load"] == load])
        ax.axhline(a, ls="--", lw=1, color=COLORS[load])
        ax.text(4.45, a, f"A ≈ {a:.0f}", va="bottom", ha="right", fontsize=8, color=COLORS[load])
    fig.tight_layout()
    fig.savefig(OUT / "fig_completed.png", dpi=160)
    plt.close(fig)


def fig_two(rows, mb, mk, ylabel, title, name, log=False):
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.4), sharey=True)
    for ax, m, st in ((axes[0], mb, "balení"), (axes[1], mk, "kontrola")):
        grouped(ax, rows, m, ylabel, f"{title} – {st}")
        if log:
            ax.set_yscale("symlog", linthresh=1)
    fig.tight_layout()
    fig.savefig(OUT / name, dpi=160)
    plt.close(fig)


def fig_unfinished(rows):
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.4), sharey=True)
    parts = [("U_QB", "fronta balení"), ("U_SB", "v balení"), ("U_QK", "fronta kontroly"), ("U_SK", "v kontrole")]
    cols = ["#9ecae9", "#3182bd", "#fdae6b", "#e6550d"]
    for ax, load in zip(axes, LOADS):
        bottom = None
        for (m, lab), c in zip(parts, cols):
            labels, mean, _ = series(rows, load, m)
            ax.bar(labels, mean, bottom=bottom, color=c, label=lab)
            bottom = mean if bottom is None else bottom + mean
        ax.set_title(f"Nedokončené v čase H – {LOADS[load]}")
        ax.set_xlabel("rozdělení B/K")
        ax.grid(axis="y", alpha=0.3)
    axes[0].set_ylabel("průměrný počet objednávek [ks]")
    axes[0].legend()
    fig.tight_layout()
    fig.savefig(OUT / "fig_unfinished.png", dpi=160)
    plt.close(fig)


def fig_queue_trace():
    """ILUSTRAČNÍ jeden běh (replikace 0) – není reprezentativní výsledek, jen ukázka
    mechanismu přesunu fronty mezi pracovišti při zvýšeném zatížení."""
    with open("config.toml", "rb") as fh:
        conf = tomllib.load(fh)
    sc = {s.scenario_id: s for s in build_scenarios(conf)}
    seed = int(conf["experiment"]["base_seed"])
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.0), sharey=True)
    for ax, sid in zip(axes, ("high_B3K3", "high_B4K2")):
        s = sc[sid]
        r = simulate(s, generate_inputs(s, seed))
        t = r.times
        grid = np.linspace(0, s.shift_length, 961)
        qb = [np.sum((t[:, 0] <= g) & (g < t[:, 1])) for g in grid]
        qk = [np.sum((t[:, 2] <= g) & (g < t[:, 3])) for g in grid]
        for st, col, yl in (("B", "#3182bd", (0.0, 0.5)), ("K", "#e6550d", (0.5, 1.0))):
            for j, (_, _, b0, b1) in enumerate(sorted(b for b in r.breaks if b[0] == st)):
                ax.axvspan(b0, b1, ymin=yl[0], ymax=yl[1], color=col, alpha=0.12, lw=0,
                           label=f"pauza ({'balič' if st == 'B' else 'kontrolor'})" if j == 0 else None)
        ax.step(grid, qb, where="post", label="fronta před balením Q_B(t)", color="#3182bd")
        ax.step(grid, qk, where="post", label="fronta před kontrolou Q_K(t)", color="#e6550d")
        ax.set_title(f"B/K = {s.n_packers}/{s.n_checkers}, 39 obj./h, s pauzami (ilustrační běh, seed {seed})",
                     fontsize=10)
        ax.set_xlabel("simulační čas [min]")
        ax.grid(alpha=0.3)
    axes[0].set_ylabel("počet čekajících objednávek")
    axes[0].legend(fontsize=8, loc="upper left")
    fig.tight_layout()
    fig.savefig(OUT / "fig_queue_trace.png", dpi=160)
    plt.close(fig)


def fmt(m, ci, d=1):
    if math.isnan(m):
        return "nedef."
    return f"{m:.{d}f} ± {ci:.{d}f}" if not math.isnan(ci) else f"{m:.{d}f}"


def write_tables():
    """Markdown tabulky generované přímo ze summary.csv (žádný ruční přepis čísel)."""
    with open(OUT / "summary.csv", encoding="utf-8") as fh:
        allrows = list(csv.DictReader(fh))
    lines = ["# Souhrnné výsledky (generováno skriptem report.py ze results/summary.csv)", "",
             "Průměr ± polovina 95% IS přes replikace (n = 30, t-rozdělení). ρ = vytížení z dostupného pracovního času (bez pauz). W = vážený průměr čekání přes "
             "všechny objednávky, které obsluhu zahájily do H (pooled). Lq = časově vážená délka fronty. "
             "Jednotky: ks, min, ρ jako podíl.", ""]
    for grp, title in (("main", "Hlavní experiment (se střídavými pauzami)"),
                       ("nobreak", "Srovnání: stejné scénáře bez pauz"),
                       ("sensitivity", "Citlivost: exponenciální doby obsluhy (s pauzami)")):
        lines += [f"## {title}", "",
                  "| scénář | λ [obj./h] | B/K | A | D | U | Lq_B | Lq_K | W_B [min] | W_K [min] | ρ_B | ρ_K | max Q_B | max Q_K | T_sys [min] |",
                  "|---|---:|:-:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|"]
        for r in allrows:
            if r["group"] != grp:
                continue
            g = lambda m, d=1: fmt(f(r[f"{m}__mean"]), f(r[f"{m}__ci95"]), d)  # noqa: E731
            sid = r["scenario_id"] + (" (základní)" if r["baseline"] == "True" else "")
            lines.append(
                f"| {sid} | {f(r['arrival_rate_per_h']):.0f} | {r['B']}/{r['K']} | {g('A')} | {g('D')} | {g('U')} | "
                f"{g('Lq_B_mean', 2)} | {g('Lq_K_mean', 2)} | {f(r['W_B_pooled_mean']):.2f} | {f(r['W_K_pooled_mean']):.2f} | "
                f"{g('rho_B', 3)} | {g('rho_K', 3)} | {g('Lq_B_max')} | {g('Lq_K_max')} | {g('T_sys_mean')} |")
        lines.append("")
    lines += ["## Rozpad nedokončených objednávek v čase H (průměr)", "",
              "| scénář | U | fronta balení | v balení | fronta kontroly | v kontrole | doběh po H [min] |",
              "|---|---:|---:|---:|---:|---:|---:|"]
    for r in allrows:
        if r["group"] == "main":
            lines.append(f"| {r['scenario_id']} | {f(r['U__mean']):.1f} | {f(r['U_QB__mean']):.1f} | {f(r['U_SB__mean']):.1f} | "
                         f"{f(r['U_QK__mean']):.1f} | {f(r['U_SK__mean']):.1f} | {f(r['drain_after_H_min__mean']):.1f} |")
    with open(OUT / "paired_diff.csv", encoding="utf-8") as fh:
        diffs = list(csv.DictReader(fh))
    lines += ["", "## Párové rozdíly vůči referenci (stejné seedy = stejné vstupy)", "",
              "| varianta | reference | ukazatel | rozdíl průměru | 95% IS rozdílu | rel. změna | významné |",
              "|---|---|---|---:|---|---:|:-:|"]
    for d in diffs:
        rel = f(d["rel_pct_vs_b"])
        lines.append(f"| {d['a']} | {d['reference']} | {d['metric']} | {f(d['diff_mean']):.2f} | "
                     f"[{f(d['ci95_low']):.2f}; {f(d['ci95_high']):.2f}] | "
                     f"{'' if math.isnan(rel) or abs(rel) > 1e6 else f'{rel:+.1f} %'} | {'ano' if d['significant'] == 'True' else 'ne'} |")
    (OUT / "results_tables.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def fig_breaks_effect():
    """Čekání s pauzami a bez nich pro rozdělení 3/3 a 4/2 (průměr ± 95% IS)."""
    with open(OUT / "summary.csv", encoding="utf-8") as fh:
        rows = {r["scenario_id"]: r for r in csv.DictReader(fh)}
    if not any(k.startswith("nobreak_") for k in rows):
        return
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.2), sharey=True)
    series_def = [("W_B_mean", "nobreak_", "čekání na balení – bez pauz", "#9ecae9"),
                  ("W_B_mean", "", "čekání na balení – s pauzami", "#3182bd"),
                  ("W_K_mean", "nobreak_", "čekání na kontrolu – bez pauz", "#fdae6b"),
                  ("W_K_mean", "", "čekání na kontrolu – s pauzami", "#e6550d")]
    splits = ["B3K3", "B4K2"]
    w = 0.2
    for ax, load in zip(axes, LOADS):
        for i, (m, pre, lab, col) in enumerate(series_def):
            vals = [f(rows[f"{pre}{load}_{sp}"][f"{m}__mean"]) for sp in splits]
            cis = [f(rows[f"{pre}{load}_{sp}"][f"{m}__ci95"]) for sp in splits]
            ax.bar(np.arange(2) + (i - 1.5) * w, vals, w, yerr=cis, capsize=3, color=col, label=lab)
        ax.set_xticks(np.arange(2), ["3/3", "4/2"])
        ax.set_xlabel("rozdělení B/K")
        ax.set_title(f"Vliv pauz na čekání – {LOADS[load]}")
        ax.grid(axis="y", alpha=0.3)
    axes[0].set_ylabel("průměrné čekání ve frontě [min]")
    axes[0].legend(fontsize=8)
    fig.tight_layout()
    fig.savefig(OUT / "fig_breaks_effect.png", dpi=160)
    plt.close(fig)


def main():
    write_tables()
    rows = load_summary()
    fig_completed(rows)
    fig_two(rows, "W_B_mean", "W_K_mean", "průměrné čekání ve frontě [min]", "Čekání", "fig_waiting.png", log=True)
    fig_two(rows, "Lq_B_mean", "Lq_K_mean", "časově vážená délka fronty [ks]", "Délka fronty", "fig_queue.png", log=True)
    fig_two(rows, "rho_B", "rho_K", "vytížení zaměstnanců ρ [–]", "Vytížení", "fig_utilization.png")
    fig_unfinished(rows)
    fig_queue_trace()
    fig_breaks_effect()
    print("Grafy uloženy do", OUT)


if __name__ == "__main__":
    main()
