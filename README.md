# Balení objednávek malého e-shopu – simulace (ENC-MS)

Semestrální projekt předmětu ENC-MS Modelování a simulace (PEF MENDELU). Jde o diskrétní simulaci systému hromadné obsluhy (dvě sériové fáze: balení → kontrola) v **Python / SimPy** s formálním modelem jako **P/T Petriho síť**. Projekt nemá grafické uživatelské rozhraní, výstupem jsou experimenty, tabulky, grafy a prezentace.

> Systém je fiktivní. Všechny vstupní hodnoty jsou **modelové předpoklady (návrh)**, nejde o měření reálného e-shopu.

## Výsledek ve zkratce

Při N = 6 zaměstnancích se doporučuje rozdělení **4 baliči / 2 kontroloři** pro základní (30 obj./h) i zvýšené (39 obj./h) zatížení. Model zahrnuje střídavé obědové pauzy (každý zaměstnanec 30 min, na pracovišti nejvýše jeden současně). Při 30 obj./h dokončí 4/2 nepatrně více než 3/3 (+1,7 objednávky) a s kratším celkovým čekáním. Při 39 obj./h dokončí o ≈ 22 objednávek za směnu více. Doporučení platí s pauzami i bez nich; pauzy při zvýšené zátěži sníží počet dokončených o 11–16 objednávek a u 4/2 v poledne prodlužují frontu před kontrolou. Podrobnosti jsou v [results/vysledky.md](results/vysledky.md).

## Spuštění

Ověřeno v prostředí Python 3.14.4 na Windows 11 (verze balíčků jsou v [requirements.txt](requirements.txt)).

```powershell
python -m venv .venv
```
```powershell
.venv\Scripts\python -m pip install -r requirements.txt
```
```powershell
.venv\Scripts\python -m pytest -v
```
```powershell
.venv\Scripts\python petri_net.py
```
```powershell
.venv\Scripts\python experiments.py
```
```powershell
.venv\Scripts\python report.py
```
```powershell
.venv\Scripts\python make_presentation.py
```
```powershell
.venv\Scripts\python make_animation.py
```

Pořadí kroků: testy → kontrola a diagram sítě → experimenty (720 běhů, několik sekund) → grafy a tabulky → prezentace → animace.

**Animace:** `make_animation.py` vytvoří samostatnou stránku [results/animace.html](results/animace.html), která se otevře v prohlížeči bez serveru a bez internetu. Přehrává zaznamenané běhy (všech 5 rozdělení × 2 zatížení × s pauzami / bez pauz × replikace 1–5, stejné seedy jako experimenty): spustit/zastavit, posun v čase (posuvník, tlačítka ±1/±10 min, kliknutí do grafu front, klávesy), rychlost 1–60 min/s. Vedle scény ukazuje značení Petriho sítě v čase t a výsledek běhu v H. Simulace sama zůstává bez GUI, stránka nic nepočítá, jen přehrává uložený průběh. Při stejném `config.toml` dávají experimenty identické výsledky (pevné seedy).

## Jednotky a konvence

- Čas se měří v **minutách**, intenzity se v konfiguraci zadávají v obj./h.
- Sledovaný interval je [0, H], H = 480 min, start s prázdným systémem. Objednávky vznikají v [0, H). Objednávka je dokončená, pokud její kontrola skončí v čase ≤ H. Doběh po H se vykazuje zvlášť.
- Vytížení se uvádí jako podíl 0–1 dostupného pracovního času (bez pauz), čekání v minutách a délky front v kusech.

## Struktura

| Soubor | Obsah |
|---|---|
| [config.toml](config.toml) | všechny parametry, scénáře, replikace a seedy |
| [petri_net.py](petri_net.py) | definice P/T sítě (P, T, F, W, C, M0), incidenční matice, invarianty, kontrola odpalování, kreslení diagramu |
| [simulation.py](simulation.py) | konfigurace a validace (včetně plánu pauz), generování náhodných vstupů, simulační model SimPy |
| [metrics.py](metrics.py) | výpočet ukazatelů jednoho běhu (stav v H, fronty, čekání, vytížení) |
| [experiments.py](experiments.py) | scénáře, replikace, agregace, párové rozdíly, rozhodovací pravidlo, export |
| [report.py](report.py) | grafy `results/fig_*.png` a tabulky `results/results_tables.md` |
| [make_presentation.py](make_presentation.py) | generuje [presentation.pptx](presentation.pptx) ze stejných dat |
| [make_animation.py](make_animation.py), [templates/animace.html](templates/animace.html) | export zaznamenaných běhů a šablona přehrávače → [results/animace.html](results/animace.html) |
| [tests/test_simulation.py](tests/test_simulation.py) | 39 deterministických, hraničních a reprodukčních testů (včetně pauz a animace) |
| [model.md](model.md) | vymezení systému, parametry, formální Petriho síť, vazba na SimPy, metriky |
| [petri_net.svg](petri_net.svg) | diagram Petriho sítě |
| [decisions.md](decisions.md) | vstupní audit, rozhodnutí, opravy, otevřené otázky |
| [results/vysledky.md](results/vysledky.md) | výsledky, interpretace, doporučení, omezení |
| [results/](results/) | `runs.csv` (surová data), `summary.csv`, `paired_diff.csv`, `recommendation.json`, `metadata.json`, `test_log.txt`, grafy |
| [vymezeni_oblasti.md](vymezeni_oblasti.md) | text vymezení oblasti projektu (min. ½ A4, pro UIS) |
| [acceptance.md](acceptance.md) | akceptační matice A01–A18 |

## Odevzdání

Prezentace probíhá na cvičení. Zdrojové kódy je nutné nahrát do odevzdávárny **den před obhajobou** (Požadavky na projekt [ENC-MS]). Termín obhajoby ani formát odevzdání nejsou v podkladech uvedeny a odevzdání zatím neproběhlo.
