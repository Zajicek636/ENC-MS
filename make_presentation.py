"""Vytvoří presentation.pptx z výsledků v results/ (stejná data jako summary.csv).

Spuštění:  python make_presentation.py   (po experiments.py a report.py)
"""
from __future__ import annotations

import csv
import json
import math
from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.util import Emu, Inches, Pt

OUT = Path("results")
BLUE = RGBColor(0x0B, 0x4A, 0x8F)
GREY = RGBColor(0x44, 0x44, 0x44)


def f(x):
    return float(x) if x not in ("", None) else math.nan


def load_results():
    with open(OUT / "summary.csv", encoding="utf-8") as fh:
        s = {r["scenario_id"]: r for r in csv.DictReader(fh)}
    with open(OUT / "recommendation.json", encoding="utf-8") as fh:
        rec = json.load(fh)
    with open(OUT / "paired_diff.csv", encoding="utf-8") as fh:
        d = list(csv.DictReader(fh))
    with open(OUT / "metadata.json", encoding="utf-8") as fh:
        meta = json.load(fh)
    return s, rec, d, meta


prs = Presentation()
prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
BLANK = prs.slide_layouts[6]


def slide(title: str, subtitle: str | None = None):
    sl = prs.slides.add_slide(BLANK)
    tb = sl.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(12.3), Inches(0.9))
    p = tb.text_frame.paragraphs[0]
    p.text = title
    p.font.size, p.font.bold, p.font.color.rgb = Pt(30), True, BLUE
    if subtitle:
        p2 = tb.text_frame.add_paragraph()
        p2.text = subtitle
        p2.font.size, p2.font.color.rgb = Pt(14), GREY
    line = sl.shapes.add_shape(1, Inches(0.5), Inches(1.25), Inches(12.3), Emu(25400))
    line.fill.solid()
    line.fill.fore_color.rgb = BLUE
    line.line.fill.background()
    return sl


def bullets(sl, items, x=0.5, y=1.5, w=12.3, h=5.6, size=18):
    tb = sl.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    first = True
    for it in items:
        lvl = 0
        if isinstance(it, tuple):
            lvl, it = it
        p = tf.paragraphs[0] if first else tf.add_paragraph()
        first = False
        p.text = ("• " if lvl == 0 else "– ") + it
        p.level = lvl
        p.font.size = Pt(size - 2 * lvl)
        p.space_after = Pt(6)
    return tb


def table(sl, header, rows, x=0.5, y=1.5, w=12.3, row_h=0.4, size=12, col_w=None):
    shp = sl.shapes.add_table(len(rows) + 1, len(header), Inches(x), Inches(y), Inches(w),
                              Inches(row_h * (len(rows) + 1)))
    t = shp.table
    for j, htxt in enumerate(header):
        c = t.cell(0, j)
        c.text = htxt
        c.text_frame.paragraphs[0].font.size = Pt(size)
        c.text_frame.paragraphs[0].font.bold = True
    for i, r in enumerate(rows, 1):
        for j, v in enumerate(r):
            c = t.cell(i, j)
            c.text = str(v)
            c.text_frame.paragraphs[0].font.size = Pt(size)
    if col_w:
        for j, cw in enumerate(col_w):
            t.columns[j].width = Inches(cw)
    return t


def note(sl, text, y=6.85, size=11):
    tb = sl.shapes.add_textbox(Inches(0.5), Inches(y), Inches(12.3), Inches(0.5))
    tb.text_frame.word_wrap = True
    p = tb.text_frame.paragraphs[0]
    p.text = text
    p.font.size, p.font.italic, p.font.color.rgb = Pt(size), True, GREY


def count_tests() -> int:
    """Počet prošlých testů z posledního logu (results/test_log.txt)."""
    import re
    txt = (OUT / "test_log.txt").read_text(encoding="utf-8", errors="replace")
    m = re.findall(r"(\d+) passed", txt)
    if not m or re.search(r"\d+ failed", txt):
        raise RuntimeError("Log testů chybí nebo obsahuje selhání – nejdřív spusťte pytest")
    return int(m[-1])


def main():
    global N_TESTS
    N_TESTS = count_tests()
    s, rec, diffs, meta = load_results()
    reps = meta["replications"]

    def pd(a, ref, m):
        for d in diffs:
            if d["a"] == a and d["reference"] == ref and d["metric"] == m:
                return d
        raise KeyError((a, ref, m))

    # 1 Titul
    sl = prs.slides.add_slide(BLANK)
    tb = sl.shapes.add_textbox(Inches(0.8), Inches(2.0), Inches(11.7), Inches(3.5))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "Balení objednávek malého e-shopu"
    p.font.size, p.font.bold, p.font.color.rgb = Pt(40), True, BLUE
    for txt, sz in (("Diskrétní simulace systému hromadné obsluhy – Python / SimPy, Petriho síť", 22),
                    ("ENC-MS Modelování a simulace · PEF MENDELU · semestrální projekt", 18),
                    ("Bc. Radek Dvořák", 18),
                    ("Fiktivní systém – všechny vstupní hodnoty jsou modelové předpoklady, ne měření.", 14)):
        q = tf.add_paragraph()
        q.text = txt
        q.font.size, q.font.color.rgb = Pt(sz), GREY
        q.space_before = Pt(10)

    # 2 Cíl
    sl = slide("Cíl projektu a otázky", "Zadání projektu, oddíl 1 a 4")
    bullets(sl, [
        "Objednávka prochází dvěma po sobě jdoucími operacemi: zabalení → závěrečná kontrola.",
        "Obě pracoviště mají omezený počet zaměstnanců; když není nikdo volný, objednávka čeká ve frontě.",
        "Pevný celkový počet N = 6 zaměstnanců; hledáme rozdělení B baličů / K kontrolorů (B, K ≥ 1).",
        "Otázky:",
        (1, "Jak rozdělení B/K ovlivní dokončené objednávky, fronty, čekání, vytížení a nedokončené?"),
        (1, "Kde vzniká kapacitní omezení (úzké hrdlo)?"),
        (1, "Platí doporučení i při zvýšeném přísunu objednávek (+30 %)?"),
    ])

    # 3 Vymezení
    sl = slide("Vymezení systému (abstraktní model)", "Tandem dvou uzlů obsluhy v sérii (SHO)")
    bullets(sl, [
        "Hranice: od vzniku objednávky po úspěšné dokončení kontroly (odchod hotové zásilky).",
        "Prvky: zdroj objednávek → fronta Q_B → balicí pracoviště (B linek) → fronta Q_K → "
        "kontrolní pracoviště (K linek) → výstup.",
        "Transakce = objednávka; obslužný zdroj = zaměstnanec; události = vznik, zahájení/dokončení balení, "
        "zahájení/dokončení kontroly.",
        "Stavové veličiny: počty v Q_B, S_B, Q_K, S_K, D, volní pracovníci a pracovníci na pauze.",
        "Střídavé obědové pauzy: každý zaměstnanec 30 min, na pracovišti vždy nejvýše jeden na pauze.",
        "Okolí: zákazníci e-shopu (vstupní proud) a expedice (výstupní proud).",
        "Mimo model: sklad, doprava, reklamace; dále (zjednodušení) bez odmítání objednávek, přepracování, "
        "poruch, priorit objednávek a přesunů personálu během směny.",
    ], size=17)

    # 4 Petriho síť
    sl = slide("Formální model: P/T Petriho síť", "Σ = (P, T, F, W, C, M0) podle skript, s. 31–32")
    sl.shapes.add_picture(str(OUT / "petri_net.png"), Inches(0.3), Inches(1.32), height=Inches(4.5))
    bullets(sl, [
        "Hlavní tok: t_arr → Q_B → t_sB → S_B → t_eB → Q_K → t_sK → S_K → t_eK → D; váhy W = 1. "
        "Kapacita pracoviště je ve struktuře: t_sB potřebuje značku v Q_B i R_B (volného baliče).",
        "Pauzy: t_bsB (priorita 1 před t_sB, konflikt o R_B) přesune volného baliče do Pz_B, t_beB ho vrátí; "
        "Pc_B = počet nevyčerpaných pauz, C(Pz_B) = 1 ⇒ nejvýše jeden na pauze.",
        "Invarianty: R_B + S_B + Pz_B = B, R_K + S_K + Pz_K = K, Q_B + S_B + Q_K + S_K + D = A.",
    ], y=5.8, h=1.6, size=13)

    # 5 Síť ↔ SimPy
    sl = slide("Implementace v SimPy a vazba na Petriho síť")
    table(sl, ["Petriho síť", "SimPy (simulation.py)"], [
        ["t_arr (G → G + Q_B), časováno Exp(1/λ)", "generátor source(): env.timeout(interval), env.process(order(i))"],
        ["Q_B / Q_K", "fronta požadavků packers.queue / checkers.queue (FIFO)"],
        ["R_B, S_B / R_K, S_K", "simpy.PriorityResource(capacity=B) / (capacity=K): volné / obsazené"],
        ["t_sB / t_sK", "yield packers.request(priority=1) / yield checkers.request(priority=1)"],
        ["časování přechodu S_B → t_eB", "yield env.timeout(doba balení) / env.timeout(doba kontroly)"],
        ["t_eB / t_eK", "uvolnění zdroje (konec bloku with) a přechod do další fronty / do D"],
        ["t_bsB, Pz_B, t_beB (pauzy)", "proces break_schedule(): v plánovaný čas request(priority=0), "
                                       "env.timeout(30), uvolnění"],
    ], y=1.5, row_h=0.52, size=13, col_w=[4.3, 8.0])
    bullets(sl, [
        "Každý běh: nové prostředí Environment, nové zdroje, nové statistiky; bez GUI.",
        "Při každé události se odpálí přechod sítě a kontroluje se proveditelnost a všechny invarianty.",
    ], y=5.95, h=1.4, size=15)

    # 6 Předpoklady
    b = s["base_B3K3"]
    sl = slide("Parametry a předpoklady simulace", "MODELOVÝ PŘEDPOKLAD – návrh (zadání hodnoty nestanovuje)")
    table(sl, ["Parametr", "Hodnota", "Zdůvodnění"], [
        ["Délka směny H", "480 min (jednotka času: minuta)", "jedna osmihodinová směna"],
        ["Zaměstnanci N", "6; B + K = 6, B, K ≥ 1 ⇒ 5 rozdělení", "umožní porovnat několik rozdělení"],
        ["Příchody", "Poissonův proces, intervaly Exp; λ = 30 obj./h, zvýšená 39 obj./h (+30 %)",
         "nezávislé objednávky od mnoha zákazníků"],
        ["Doba balení", "Erlang k = 2, střední hodnota 5 min", "kladná, proměnlivá podle objednávky"],
        ["Doba kontroly", "Erlang k = 3, střední hodnota 3 min", "kratší a standardizovanější úkon"],
        ["Pauzy", "každý 30 min, střídavě po jednom na pracovišti, plán od 180. min (≈ 11:00); "
                  "pauza nepřeruší obsluhu, ale má přednost před frontou", "obědová pauza bez zastavení provozu"],
        ["Start, fronty", "prázdný systém, volní pracovníci; FIFO, fronty bez limitu", "jednoduchý výchozí stav"],
        ["Horizont", "příchody v [0, H); hotovo, pokud kontrola skončí ≤ H; doběh zvlášť", "jasná hranice měření"],
        ["Replikace", f"{reps} na scénář, seed = 20261101 + r; stejné vstupy pro všechna B/K",
         "párové srovnání, 95% IS"],
    ], y=1.45, row_h=0.5, size=12, col_w=[2.0, 6.3, 4.0])
    note(sl, "Nominální kapacita (hrubý odhad): balení B·12 obj./h, kontrola K·20 obj./h. Při 3/3: 36 a 60 obj./h; "
             "při 4/2: 48 a 40 obj./h – během pauzy kontrolora jen 20 obj./h.", y=6.95)

    # 7 Verifikace
    sl = slide("Verifikace modelu a návrh experimentů")
    bullets(sl, [
        f"{N_TESTS} automatických testů (pytest) – všechny prošly:",
        (1, "jedna objednávka, ručně spočtená fronta a FIFO, paralelní obsluha nejvýše do kapacity;"),
        (1, "hraniční stavy v H (čekání, obsluha, dokončení přesně v H), nulové příchody, neplatné konfigurace;"),
        (1, "pauzy: čekání během pauzy, pauza nepřeruší obsluhu a má přednost, nejvýše jeden na pauze, každý jednou;"),
        (1, "invarianty sítě při každé události, bilance A = D + U, vytížení v ⟨0; 1⟩, reprodukovatelnost seedů."),
        f"Kontrola věrohodnosti: průměrně {f(b['A__mean']):.1f} příchodů za směnu (očekáváno λ·H = 240), "
        f"při zvýšené zátěži {f(s['high_B3K3']['A__mean']):.1f} (očekáváno 312).",
        f"Experimenty: 5 rozdělení × 2 zatížení × 30 replikací s pauzami, totéž bez pauz pro srovnání, "
        f"citlivost na exponenciální doby obsluhy (3/3 a 4/2) = {meta['n_runs']} běhů.",
        "Základní provozní scénář: rovnoměrné rozdělení 3/3 při 30 obj./h.",
        "Rozhodovací pravidlo (stanoveno předem): max. D; mezi variantami bez významného rozdílu D "
        "nejmenší součet čekání W_B + W_K.",
    ], size=16)

    # 8 Výsledky – základní zatížení
    def row(sid):
        r = s[sid]
        return [f"{r['B']}/{r['K']}", f"{f(r['D__mean']):.1f} ± {f(r['D__ci95']):.1f}",
                f"{f(r['U__mean']):.1f}", f"{f(r['W_B_pooled_mean']):.1f}", f"{f(r['W_K_pooled_mean']):.1f}",
                f"{f(r['Lq_B_mean__mean']):.2f}", f"{f(r['Lq_K_mean__mean']):.2f}",
                f"{f(r['rho_B__mean']) * 100:.0f} %", f"{f(r['rho_K__mean']) * 100:.0f} %"]

    hdr = ["B/K", "D (± 95% IS)", "U", "W_B [min]", "W_K [min]", "Lq_B", "Lq_K", "ρ_B", "ρ_K"]
    for load, title in (("base", "Výsledky – základní zatížení 30 obj./h"),
                        ("high", "Výsledky – zvýšené zatížení 39 obj./h")):
        sl = slide(title, f"Se střídavými pauzami; průměry přes {reps} replikací, směna 480 min; "
                          f"A ≈ {f(s[load + '_B3K3']['A__mean']):.0f}; ρ = vytížení z dostupného času")
        table(sl, hdr, [row(f"{load}_B{bb}K{6 - bb}") for bb in range(1, 6)], y=1.45, row_h=0.42, size=13)
        sl.shapes.add_picture(str(OUT / "fig_completed.png"), Inches(0.5), Inches(4.15), height=Inches(3.2))
        sl.shapes.add_picture(str(OUT / "fig_utilization.png"), Inches(6.15), Inches(4.4), height=Inches(2.6))

    # 10 Grafy front a čekání
    sl = slide("Fronty a čekání – kde je úzké hrdlo", "Logaritmická osa; chybové úsečky = 95% IS")
    sl.shapes.add_picture(str(OUT / "fig_waiting.png"), Inches(0.4), Inches(1.4), width=Inches(12.5))
    note(sl, "Málo baličů (1/5, 2/4) ⇒ fronta před balením roste po celou směnu; jediný kontrolor (5/1) ⇒ fronta před "
             "kontrolou. Čekání u B = 1, 2 je podhodnocené: objednávky čekající v H jsou cenzorované a nejsou v průměru.",
         y=6.55, size=12)

    # 11 Kompromis
    d_wb = pd("base_B4K2", "base_B3K3", "W_B_mean")
    d_wk = pd("base_B4K2", "base_B3K3", "W_K_mean")
    d_d = pd("base_B4K2", "base_B3K3", "D")
    h_d = pd("high_B4K2", "high_B3K3", "D")
    h_wb = pd("high_B4K2", "high_B3K3", "W_B_mean")
    h_wk = pd("high_B4K2", "high_B3K3", "W_K_mean")
    sig = lambda d: "statisticky významné" if d["significant"] == "True" else "statisticky nevýznamné"  # noqa: E731
    hk = s["high_B4K2"]
    sl = slide("Provozní kompromis: přesun pracovníka 3/3 → 4/2", "Jeden kontrolor přejde na balení; párové rozdíly 4/2 − 3/3 s 95% IS (s pauzami)")
    bullets(sl, [
        f"30 obj./h: čekání na balení {f(d_wb['diff_mean']):+.1f} min (IS {f(d_wb['ci95_low']):.1f}; {f(d_wb['ci95_high']):.1f}), "
        f"čekání na kontrolu {f(d_wk['diff_mean']):+.1f} min (IS {f(d_wk['ci95_low']):.1f}; {f(d_wk['ci95_high']):.1f}); "
        f"D {f(d_d['diff_mean']):+.1f} ks (IS {f(d_d['ci95_low']):.1f}; {f(d_d['ci95_high']):.1f}) – {sig(d_d)}.",
        f"39 obj./h: D {f(h_d['diff_mean']):+.1f} ks (IS {f(h_d['ci95_low']):.1f}; {f(h_d['ci95_high']):.1f}), "
        f"čekání na balení {f(h_wb['diff_mean']):+.1f} min, na kontrolu {f(h_wk['diff_mean']):+.1f} min.",
        "Jedna fronta se zkrátí a druhá prodlouží – fronta se přesune k pracovišti, které ztratilo kapacitu.",
        "Při 3/3 a 39 obj./h je úzkým hrdlem balení (kapacita ≈ 36 obj./h < 39, během pauz jen 24): fronta Q_B roste.",
        f"Při 4/2 je citlivým místem kontrola: během pauzy kontrolora jen 20 obj./h ⇒ fronta Q_K v poledne naroste "
        f"(průměrné maximum {f(hk['Lq_K_max__mean']):.0f} při 39 obj./h, ρ_K ≈ {f(hk['rho_K__mean']) * 100:.0f} %), "
        "přesto celkově více dokončených objednávek.",
    ], size=15, h=4.0)
    sl.shapes.add_picture(str(OUT / "fig_queue_trace.png"), Inches(1.6), Inches(4.6), height=Inches(2.55))
    note(sl, "Graf dole: jediný ilustrační běh (seed 20261101) – ukazuje mechanismus, nejde o reprezentativní výsledek.",
         y=7.1, size=10)

    # 12 Vliv pauz
    def pb(sid, m):
        return pd(sid, "nobreak_" + sid, m)

    sl = slide("Vliv střídavých obědových pauz", "Párové rozdíly „s pauzami − bez pauz“ při stejném rozdělení a stejných vstupech")
    sl.shapes.add_picture(str(OUT / "fig_breaks_effect.png"), Inches(0.4), Inches(1.45), height=Inches(3.4))
    table(sl, ["Scénář", "ΔD [ks]", "ΔW_B [min]", "ΔW_K [min]"], [
        [f"{ld_lab} {sp}", f"{f(pb(f'{ld}_B{sp[0]}K{sp[2]}', 'D')['diff_mean']):+.1f}",
         f"{f(pb(f'{ld}_B{sp[0]}K{sp[2]}', 'W_B_mean')['diff_mean']):+.1f}",
         f"{f(pb(f'{ld}_B{sp[0]}K{sp[2]}', 'W_K_mean')['diff_mean']):+.1f}"]
        for ld, ld_lab in (("base", "30/h"), ("high", "39/h")) for sp in ("3/3", "4/2")
    ], x=9.45, y=1.5, w=3.6, row_h=0.42, size=11, col_w=[1.15, 0.8, 0.85, 0.8])
    wb = rec.get("without_breaks", {})
    same = wb and all(wb[ld]["recommended"].replace("nobreak_", "") == rec[ld]["recommended"] for ld in ("base", "high"))
    bullets(sl, [
        "Pauza ubere pracovišti na 30 min jednoho pracovníka: fronta naroste na pracovišti, které je už tak "
        "vytížené – u 3/3 před balením, u 4/2 před kontrolou (2 → 1 kontrolor).",
        f"Při 39 obj./h pauzy sníží D o {-f(pb('high_B3K3', 'D')['diff_mean']):.0f} (3/3) a "
        f"o {-f(pb('high_B4K2', 'D')['diff_mean']):.0f} (4/2) objednávek za směnu.",
        ("Pořadí variant se nezměnilo: 4/2 je doporučená varianta s pauzami i bez nich." if same
         else "Pozor: bez pauz vychází jiné doporučení než s pauzami."),
    ], y=5.15, h=2.2, size=14)

    # 13 Doporučení
    rb, rh = rec["base"], rec["high"]
    sens = rec.get("sensitivity", {})
    bk = s["base_B4K2"]
    base_line = (f"30 obj./h: 4/2 dokončí o {f(d_d['diff_mean']):.1f} objednávky více než 3/3 (malý, ale "
                 f"statisticky významný rozdíl, IS {f(d_d['ci95_low']):.1f}; {f(d_d['ci95_high']):.1f}) a má kratší celkové "
                 f"čekání ({f(bk['W_B_pooled_mean']) + f(bk['W_K_pooled_mean']):.1f} vs. "
                 f"{f(s['base_B3K3']['W_B_pooled_mean']) + f(s['base_B3K3']['W_K_pooled_mean']):.1f} min).") \
        if d_d["significant"] == "True" else \
        (f"30 obj./h: 3/3 a 4/2 dokončí srovnatelně (rozdíl D nevýznamný); 4/2 má kratší celkové čekání.")
    sl = slide("Doporučení", "Platí jen pro definovaný fiktivní systém, zvolené parametry (včetně pauz) a testovaná rozdělení při N = 6")
    items = [
        f"Doporučené rozdělení: {rb['recommended_B']} baliči / {rb['recommended_K']} kontroloři pro základní i zvýšené zatížení."
        if rb["recommended"].split("_")[1] == rh["recommended"].split("_")[1] else
        f"Doporučení: {rb['recommended']} při základním a {rh['recommended']} při zvýšeném zatížení.",
        (1, base_line),
        (1, f"39 obj./h: 4/2 dokončí nejvíce objednávek ({f(hk['D__mean']):.0f} z ≈ {f(hk['A__mean']):.0f}), "
            f"o {f(h_d['diff_mean']):.0f} více než 3/3; nedokončeno ≈ {f(hk['U__mean']):.0f}."),
        "Extrémní rozdělení (1/5, 2/4, 5/1) jsou nevhodná – přetížené pracoviště nestíhá, ostatní zahálí.",
        "Organizace pauz: kontroloři (u 4/2 jen dva) jsou během pauzy úzkým hrdlem – vhodné je dát jim pauzu "
        "v době nejnižšího přísunu, nebo je po dobu pauzy zastoupit baličem (neověřeno simulací).",
        f"Při 39 obj./h je 4/2 u limitu kontroly (ρ_K ≈ {f(hk['rho_K__mean']) * 100:.0f} %). Další růst poptávky N = 6 "
        "nezvládne žádným rozdělením – návrh: 7. zaměstnanec nebo pružný pracovník pro špičky (neověřeno simulací).",
    ]
    if sens:
        items.append("Citlivost: při exponenciálních dobách obsluhy (vyšší variabilita) zůstává 4/2 lepší než 3/3 "
                     "při obou zatíženích.")
    bullets(sl, items, size=15)

    # 13 Omezení a zdroje
    sl = slide("Omezení a použité zdroje")
    bullets(sl, [
        "Hodnoty parametrů jsou modelové předpoklady – bez měření nelze provést empirickou validaci vůči reálnému e-shopu.",
        "Jedna směna s prázdným startem (přechodový režim), stálá intenzita příchodů i během poledne, homogenní "
        "pracovníci, FIFO, pevný plán pauz (jedna 30min pauza na osobu, žádné další přestávky).",
        "Neměří se náklady; doporučení vychází jen ze simulačních ukazatelů.",
        "Zdroje: zadání projektu (návrh, listopad 2026); Požadavky na projekt [ENC-MS]; Skripta.pdf "
        "s. 15–34 (teorie systémů, Petriho sítě) a 53–58 (SHO, Kendall); simulace_systemu_05.pdf (SHO); "
        "cv2_teorie.pdf (SimPy); cv3_random_generators.pdf (rozdělení, seed).",
        "Reprodukce: python experiments.py && python report.py && python make_presentation.py "
        "(zdrojové kódy a výsledky v repozitáři projektu).",
        "Zdrojové kódy se odevzdávají do odevzdávárny den před obhajobou; prezentace probíhá na cvičení.",
    ], size=16)

    prs.save("presentation.pptx")
    print(f"presentation.pptx uložena ({len(prs.slides)} snímků)")


if __name__ == "__main__":
    main()
