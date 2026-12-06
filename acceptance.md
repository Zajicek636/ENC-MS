# Akceptační audit A01–A18 (krok 10)

Audit provedený nad skutečně vytvořenými výstupy (2026-12-06). Model zahrnuje střídavé obědové pauzy (doplněno na žádost uživatele, decisions.md). Testy: 39/39 prošlo ([results/test_log.txt](results/test_log.txt)). Experimenty: 720 běhů (s pauzami, bez pauz pro srovnání, citlivost). Opakovaný úplný běh dal bajtově shodné soubory `runs.csv`, `summary.csv` a `paired_diff.csv` (shodné SHA-256).

**Celkový stav: věcně splněno pro navržené parametry. Projekt NENÍ označen za připravený k odevzdání**, dokud uživatel nepotvrdí modelové parametry (decisions.md, otevřená otázka 1) a nevyřeší administrativní body A17/A18.

| ID | Kritérium | Zdroj | Důkaz (artefakt / test) | Stav |
|---|---|---|---|---|
| A01 | Fiktivní e-shop, cíl, hranice; sklad, doprava, reklamace vyloučeny | Z1 §1–2; Z2 | [model.md](model.md) §1.1, §1.5; [vymezeni_oblasti.md](vymezeni_oblasti.md); snímky 2–3 | SPLNĚNO |
| A02 | Dvě následné fáze balení → kontrola, vlastní fronty, uvolnění zdrojů | Z1 §1–3 | model.md §1.2, §3; `simulation.order()` (balič uvolněn před vstupem do fronty kontroly); testy `test_single_order`, `test_queue_before_checking`, `test_petri_cannot_check_before_packing` | SPLNĚNO |
| A03 | Parametry (λ, doby obsluhy, N, H) označené jako předpoklady | Z1 §2 | [config.toml](config.toml); model.md §2 (štítek MODELOVÝ PŘEDPOKLAD – návrh); validace `ScenarioConfig.validate`, test `test_invalid_config_rejected` | SPLNĚNO (hodnoty uživatel zatím nepotvrdil) |
| A04 | Petriho síť: místa čekání, obsluhy, dokončení, personálu; 5 typů přechodů | Z1 §3; Z2 | [petri_net.svg](petri_net.svg); model.md §3.1–3.4 (tabulky míst, přechodů, incidenční matice, M0); navíc podsíť pauz (Pc_*, Pz_*, prioritní t_bs*, t_be*); [petri_net.py](petri_net.py) | SPLNĚNO |
| A05 | Síť modeluje obsazení/uvolnění zdrojů a je v souladu se simulací | Z1 §3 | model.md §3.5 (invarianty), §4 (vazební tabulka); `PetriNetMarking.fire` je volán z SimPy při každé události a kontroluje invarianty; `check_structure()`, test `test_petri_structure_invariants`, `test_random_run_invariants_and_ranges`, `test_petri_break_priority_structure`, `test_petri_two_breaks_cannot_overlap` | SPLNĚNO |
| A06 | Python/SimPy, objednávky jako procesy, dvě samostatná Resource, časové události | Z1 §3; Z2 | [simulation.py](simulation.py): `env.process(order(i))`, `simpy.PriorityResource(capacity=B)` a `simpy.PriorityResource(capacity=K)` (priorita jen kvůli pauzám, objednávky mezi sebou FIFO), `env.timeout` | SPLNĚNO |
| A07 | Bez GUI | Z1 §3 | kontrola zdrojů: simulace běží bez tkinter/Qt/web/`plt.show`; matplotlib jen v režimu Agg do souborů. Animace [results/animace.html](results/animace.html) (doplněna na žádost uživatele) je samostatný přehrávač již zaznamenaných běhů, simulaci neřídí ani nepočítá | SPLNĚNO |
| A08 | Základní provozní scénář ověřen | Z1 §4 | `base_B3K3` (results/vysledky.md §1: A = 238,4 vs. očekávaných 240, ρ_B ze směny 0,80 vs. nominálních 0,83; čas pauz přesně 30·B, resp. 30·K); deterministické testy včetně pauz | SPLNĚNO |
| A09 | Několik rozdělení stejného N, B ≥ 1, K ≥ 1 | Z1 §4 | 5 rozdělení 1/5–5/1 při N = 6; `build_scenarios`, test `test_experiment_pipeline_small`, `test_staff_sum_must_match_N` | SPLNĚNO |
| A10 | Vybrané varianty při zvýšené intenzitě | Z1 §4 | `high_*` (39 obj./h, všech 5 rozdělení, mění se jen λ); párové rozdíly high − base v paired_diff.csv | SPLNĚNO |
| A11 | Počet dokončených objednávek | Z1 §4 | metrika `D` (kontrola skončila ≤ H), summary.csv, fig_completed.png | SPLNĚNO |
| A12 | Délka fronty a čekání pro obě pracoviště | Z1 §4 | `Lq_B/K_mean`, `Lq_B/K_max`, `W_B/K_*` včetně cenzorovaných; fig_queue.png, fig_waiting.png | SPLNĚNO |
| A13 | Vytížení a nedokončené do konce období | Z1 §4 | `rho_B`, `rho_K`; `U` a rozpad `U_QB/SB/QK/SK`; bilance A = D + U kontrolována v kódu; fig_unfinished.png | SPLNĚNO |
| A14 | Opakované běhy | Z1 §4 | 30 replikací na scénář, seedy v metadata.json, neagregovaná data runs.csv, agregace s 95% IS | SPLNĚNO |
| A15 | Prezentace: systém, Petriho síť, předpoklady, porovnání scénářů | Z1 §5; Z2 | [presentation.pptx](presentation.pptx), 14 snímků generovaných ze summary.csv (včetně snímku o vlivu pauz); vizuálně zkontrolováno exportem do PNG | SPLNĚNO (obsah vychází z nepotvrzených parametrů) |
| A16 | Konkrétní doporučení, kapacitní omezení, kompromisy, závěr jen pro model | Z1 §1, §5; Z2 | results/vysledky.md §3–5, snímky 11–13: 4/2, párové rozdíly, vliv pauz; malá praktická velikost rozdílu 3/3 vs. 4/2 při 30 obj./h (+1,7) výslovně přiznána | SPLNĚNO |
| A17 | Zdrojové kódy připravené k odevzdání den před obhajobou; prezentace na cvičení | Z2 | kódy, README s návodem, requirements.txt jsou připravené; **termín obhajoby neznámý, odevzdání neproběhlo** | ČÁSTEČNĚ |
| A18 | Vymezení oblasti min. ½ A4 pro UIS | S13-P001 | text [vymezeni_oblasti.md](vymezeni_oblasti.md) (≈ 260 slov, cca ½–⅔ A4) je připravený; **stav odevzdání do UIS neověřen** | NEOVĚŘENO |

## Kontrola návaznosti

zadání (Z1 §1–5) → předpoklady (model.md §2, config.toml) → Petriho síť (petri_net.py, model.md §3) → SimPy (simulation.py; síť je kontrolována při každé události) → testy (39/39) → experimenty (runs.csv) → agregace (summary.csv, paired_diff.csv) → rozhodovací pravidlo (recommendation.json) → grafy, tabulky a prezentace (generované ze stejných CSV) → doporučení 4/2.

## Interní kontrola kvality

- [x] Všech 15 kontextových zdrojů posouzeno (decisions.md), Z1 a Z2 pokryty; navíc nalezený soubor mimo inventář (`M S - sbírka příkladů.pdf`) nepoužit.
- [x] Zdrojové odkazy uvádějí fyzické strany a ID sekcí; známé nesrovnalosti jsou evidovány.
- [x] Nezadané hodnoty a vlastní volby jsou označené a zdůvodněné.
- [x] Síť a kód se shodují v toku, kapacitách a uvolňování (sdílená definice PRE/POST).
- [x] Vstupy, horizont, seedy, metriky a pravidlo umožňují opakování (ověřeno shodou hashů).
- [x] Surová i agregovaná data pocházejí ze skutečného běhu, prezentace používá tatáž data.
- [x] Doporučení nepřekračuje testované varianty a omezení jsou přiznána.
- [ ] Blokující body před odevzdáním: potvrzení parametrů, termín a forma odevzdání (A17), stav UIS (A18).
