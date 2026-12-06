# Záznam rozhodnutí, zjištění a otevřených otázek

## Krok 0: vstupní audit (2026-12-06)

| Položka | Stav |
|---|---|
| Z1 `MS_zadani_baleni_objednavek_PEF_MENDELU.pdf` | přítomno, přečteno (1 s.); obsah odpovídá §1–5 v promptu; označení „návrh zadání, listopad 2026“, schválení vyučujícím nedoloženo |
| Z2 `Požadavky na projekt [ENC-MS].pdf` | přítomno, přečteno (1 s.); odpovídá promptu |
| I `index.md`, K `context.md` | přítomny a čitelné; inventář 15 zdrojů / 433 stran |
| Originály S01–S15 | přítomny v `materials/` |
| Navíc `materials/M S - sbírka příkladů.pdf` | **není v inventáři I/K**; v projektu nepoužito, žádné tvrzení se o něj neopírá |
| Existující implementace | žádná (repo obsahovalo jen podklady), proto žádná paralelní implementace nevznikla |
| Prostředí | Python 3.14.4; SimPy, matplotlib, python-pptx a pytest nainstalovány do `.venv` (verze viz `requirements.txt`) |

### Posouzení relevance 15 zdrojů

| Zdroj | Použití |
|---|---|
| S01, S02 s. 2–4, S08 s. 2 | podmínky zápočtu: rozpor S01 vs. S02/S08 trvá (viz níže), na řešení projektu nemá vliv |
| S02 s. 10 | proces simulace R → Z → AM → SM (model.md §1) |
| S03 s. 9–11, 39–43 | fiktivní systém, fáze simulace, Petriho síť obchodu (vzor místa G a místa volného zdroje) |
| S04, S15 s. 15–25 | prvky, okolí, události (model.md §1.1) |
| S05, S06 s. 7–9, S15 s. 26–30 | diskrétní a stochastické systémy (model.md §1.3); spojité prvky a lexikální analyzátor nepoužity |
| S07, S15 s. 53–58 | SHO, klasifikace, Kendall, charakteristiky front a uzlů (model.md §1.4, §5) |
| S09, S08 s. 4–6 | SimPy Environment/Process/Event/Resource (implementace); vadný ukázkový kód S09-P003 nepřebírán; RealtimeEnvironment nepoužit |
| S10 | metodika opakovaných běhů; hodnoty pošty a odmítání nepřeneseny |
| S11 | seed, exponenciální vs. Poissonovo rozdělení; LCG neimplementován (není povinný) |
| S12 | konečné automaty: alternativní formalismus, nepoužit (Z1 předepisuje Petriho síť) |
| S13 | požadavek na vymezení oblasti (min. ½ A4, UIS), viz `vymezeni_oblasti.md` |
| S14 | digitální dvojčata / ADT: kontext předmětu, mimo rozsah fiktivního modelu bez živých dat |
| S15 s. 31–34 | definice P/T sítě, pravidla odpálení, vlastnosti (model.md §3) |
| S15 s. 173–177 | střední hodnota, směrodatná odchylka (agregace) |

### Známé rozpory (z promptu a indexu, bez vlivu na implementaci)

- S01-P001 vs. S02-P002–003, S08-P002: podmínky zápočtu (jen projekt vs. test + projekt, 20 b / min. 60 %, projekt min. 12 b). **Ověřit u vyučujícího.**
- Z1 je označeno jako návrh zadání. **Ověřit, zda bylo schváleno.**
- S09-P003 (chybný ukázkový kód), S10-P003, S12, S06-P020, S14, S15-P002/P167 jsou pro tento projekt vedlejší a beze změny.

## Technická rozhodnutí (vlastní návrhy)

1. **Parametry** (model.md §2): N = 6, H = 480 min, λ = 30/39 obj./h, balení Erlang(2, 5 min), kontrola Erlang(3, 3 min), prázdný start, FIFO, neomezené fronty, 30 replikací. Volbu jsem provedl sám, protože Z1 hodnoty nestanovuje. **Uživatel je dosud nepotvrdil**, výsledky proto platí pro tyto navržené hodnoty.
2. **Horizont:** stav v H se určuje z časových značek, ne přes `env.run(until=H)`, protože SimPy události přesně v H nezpracuje (ověřeno testem). Dokončení přesně v H se počítá do D.
3. **Párový návrh:** předgenerované vstupy pro každou objednávku (tři proudy, blokové losování), stejné pro všechna B/K téhož zatížení.
4. **Zdrojový přechod:** pomocné místo G se smyčkou podle vzoru S03-P040 místo přechodu bez vstupů.
5. **Kapacita ω** pro fronty a místo D je vlastní rozšíření zápisu C: P → ℕ ze skript.
6. **Experiment:** všech 5 rozdělení při obou zatíženích. Z1 požaduje „vybrané varianty“ při zvýšené intenzitě a úplný výčet je jeho nadmnožinou za zanedbatelnou výpočetní cenu. Navíc citlivost na exponenciální doby obsluhy (3/3, 4/2).
7. **Střídavé obědové pauzy** (doplněno 2026-12-06 na žádost uživatele, viz níže): jedna pauza 30 min na zaměstnance, na pracovišti nejvýše jeden současně, i-tá pauza plánována na 180 + 30·i min, pauza nepřerušuje rozpracovanou objednávku a má přednost před čekajícími. Délka, okno a pravidla jsou můj návrh (MODELOVÝ PŘEDPOKLAD – návrh).

## Rozšíření: obědové pauzy (2026-12-06)

- Uživatel se zeptal, zda model počítá s obědovou pauzou. Původní model pauzy neobsahoval (výslovný předpoklad v model.md §1.5).
- Na otázku, zda pauzy doplnit, uživatel zvolil **„Ano, střídavé pauzy“**, tj. pauzy se střídají tak, aby provoz nestál.
- Realizace: Petriho síť rozšířena o místa Pc_*, Pz_* a prioritní přechody t_bs*, t_be* (model.md §3); v SimPy `PriorityResource` a proces `break_schedule` (model.md §4); vytížení se nově vztahuje k dostupnému času bez pauz, vytížení ze směny se uvádí zvlášť (model.md §5). Přibylo 7 testů (celkem 37).
- Hlavní experiment běží s pauzami. Stejné scénáře bez pauz se počítají jako srovnávací skupina `nobreak` a dávají přesně původní výsledky (regresní kontrola).
- Dopad: doporučení 4/2 se nezměnilo. Při 30 obj./h je nově rozdíl D 4/2 − 3/3 statisticky významný (+1,7 [0,2; 3,2]), dříve nevýznamný (+0,6); pravidlo proto už neporovnává čekání, ale vybírá 4/2 přímo podle D. Při 39 obj./h pauzy sníží D o 11–16 objednávek (results/vysledky.md §3).

## Opravy během práce

| Datum | Co | Proč | Dopad |
|---|---|---|---|
| 2026-12-06 | Test `test_queue_before_checking`: očekávané maximum Q_K změněno z 1 na 2 | chyba v mém ručním výpočtu (objednávky 2 a 3 čekají současně v intervalu 3–6 min), model počítal správně | jen test |
| 2026-12-06 | Kontrola konzistence sítě a SimPy: rovnost S_B = `count` nahrazena nerovností S_B ≤ `count` ≤ B | SimPy přidělí zdroj čekajícímu požadavku o krok dříve, než proces odpálí t_sB | přísnost kontroly invariantů sítě beze změny |
| 2026-12-06 | Rozhodovací pravidlo, krok 3: „min U, pak min čekání“ nahrazeno „min (W_B + W_K)“ | při párovém návrhu mají varianty téhož zatížení identické A, takže U = A − D je jen zrcadlem D a krok byl redundantní (a mohl rozhodovat podle nevýznamného rozdílu) | doporučení se nezměnilo (4/2 v obou případech, ověřeno opakovaným během); oprava pravidla, nikoli úprava směřující k výsledku |

## Animace (2026-12-06)

- Na žádost uživatele vznikla simulační animace s ovládáním spustit/zastavit a posunem v čase.
- Aby zůstalo splněno „bez GUI“ (Z1 §3), simulace se nemění: `make_animation.py` spustí běhy stejným modelem a seedy jako experimenty a záznam (časové značky objednávek a pauz) vloží do samostatné HTML stránky `results/animace.html`, která průběh jen přehrává.
- Pracovníci jsou v modelu nerozlišitelní (značky v R_B, S_B, Pz_B). Pro kreslení se obsluze a pauze dodatečně přidělí linka (nejnižší volný index); výsledky běhu to nemění a testy ověřují, že se obsazení jedné linky nepřekrývají.
- Zobrazený čas hodin předpokládá začátek směny v 8:00 (stejně jako komentář plánu pauz v config.toml).

## Otevřené otázky pro uživatele / vyučujícího

1. **Potvrdit nebo upravit modelové parametry** (N, H, λ_base, λ_high, rozdělení a střední hodnoty dob obsluhy, plán pauz – délka 30 min a začátek okna 180. min, počet replikací). Po změně stačí `python experiments.py && python report.py && python make_presentation.py`.
2. Bylo zadání Z1 schváleno vyučujícím?
3. Termín obhajoby (zdrojové kódy se odevzdávají den předem) a požadovaný formát odevzdání (ZIP / repozitář).
4. Bylo již splněno odevzdání vymezení oblasti do UIS (S13)? Podklad je v `vymezeni_oblasti.md`.
5. Aktuální podmínky zápočtu (rozpor S01 vs. S02/S08).
