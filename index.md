# Index kontextu — Modelování a simulace

[Otevřít context.md](context.md)

## Jak kontext používat

1. Zvol téma v tematickém rozcestníku.
2. Otevři příslušnou sekci `Sxx` nebo konkrétní fyzickou stranu `Sxx-Pyyy`.
3. Použij zdrojové bloky a popisy obrazů; pokud je nutný přesný vzorec, detail diagramu nebo spustitelný kód, zkontroluj originál.
4. Zaznamenej zdroj v odpovědi. Nevymýšlej chybějící zadání ani řešení; viz [nesrovnalosti](#nesrovnalosti-a-omezení).

## Tematický rozcestník

| Téma / hledané pojmy | Primární místo | Související zdroj |
|---|---|---|
| Zápočet, zkouška, body, klasifikace | [S01](context.md#s01) | [S02 s. 2–4](context.md#s02-p002), [S08 s. 2](context.md#s08-p002) |
| Projekt, volba spojité nebo diskrétní simulace, zadání do UIS | [S02](context.md#s02) | [S08](context.md#s08), [S13](context.md#s13) |
| Systém, model, modelování, simulace, fáze a výhody/nevýhody | [S03](context.md#s03) | [S15 s. 8–14](context.md#s15-p008) |
| Klasifikace modelů (Fischwick), pružina, zákazníci v obchodě, SIMLIB/C++ | [S03](context.md#s03) | [S05](context.md#s05) |
| Atributy prvků, vstupní a stavový prostor, časová množina, relace, okolí, událost, interakce, izomorfismus, homomorfismus | [S04](context.md#s04) | [S15 s. 15–25](context.md#s15-p015) |
| Spojité a diskrétní prvky, implicitní funkce, funkční měnič, sumátor, integrátor, derivátor, NAND/NOR, stochastické prvky | [S05](context.md#s05) | [S15 s. 26–30](context.md#s15-p026) |
| Petriho sítě, P/T, přechody, priority, konflikty | [S15 s. 31–34](context.md#s15-p031) | [S03 s. 40](context.md#s03-p040) |
| Diferenciální rovnice, analogové počítače, tlumení kola | [S15 s. 35–50](context.md#s15-p035) | [S06 s. 10–14](context.md#s06-p010), [S03 s. 33–38](context.md#s03-p033) |
| Lexikální analyzátor | [S06 s. 15–20](context.md#s06-p015) | [S15 s. 51–53](context.md#s15-p051) |
| SHO, fronta, vstup, obsluha, FIFO/LIFO/SIFO, intenzita, Kendall X/Y/n | [S07](context.md#s07) | [S15 s. 53–58](context.md#s15-p053) |
| Python list/dictionary, funkce, třídy, SimPy Environment/Process/Event/Resource | [S09](context.md#s09) | [S08](context.md#s08) |
| Pošta, mycí linka, simulační experimenty, RealtimeEnvironment | [S10](context.md#s10) | [S08 s. 4–6](context.md#s08-p004) |
| Pseudonáhodnost, seed, LCG, uniform, normal, binomial, Poisson, exponential, NumPy | [S11](context.md#s11) | [S15 s. 173–177](context.md#s15-p173) |
| Konečné automaty, determinace, redukce, normovaný tvar, ekvivalence | [S12](context.md#s12) | [S15 s. 58–82](context.md#s15-p058) |
| Gramatiky, Chomského hierarchie, regulární výrazy, L-systémy, fraktály | [S12](context.md#s12) | [S15 s. 83–102](context.md#s15-p083) |
| MATLAB, matice, Simulink, modelování rovnic | [S15 s. 103–132](context.md#s15-p103) | [S08 s. 3](context.md#s08-p003) |
| Obrazový přenos, póly/nuly, stavový popis, odezvy, Bode, Nyquist, bloková algebra, diskrétní přenosy, statistika, ARX/ARMAX | [S15 s. 133–179](context.md#s15-p133) | [Podrobný index skript](#podrobný-index-kapitol-skript) |
| Digitální dvojče, ADT, DTDL, JSON-LD, RealEstateCore, Twin Graph, IoT, ingress/egress, Event Routes, 3D Scenes Studio, AI | [S14](context.md#s14) | [S13](context.md#s13) |

## Inventář a postup zpracování

| Krok | Soubor | Obsah | Strany/snímky | Popisy vizuálních stran |
|---:|---|---|---:|---:|
| 1 | [Pozadavky_na_ukonceni.pdf](context.md#s01) | Podmínky zápočtu a zkoušky | 1 | 0 |
| 2 | [cv1_uvod.pdf](context.md#s02) | Úvod do cvičení a závěrečný projekt | 11 | 2 |
| 3 | [simulace_systemu_01.pdf](context.md#s03) | Úvod, simulace, modely a klasifikace modelů | 44 | 12 |
| 4 | [simulace_systemu_02.pdf](context.md#s04) | Teorie systémů, prvky, atributy, vztahy a chování | 46 | 9 |
| 5 | [simulace_systemu_03.pdf](context.md#s05) | Klasifikace prvků, spojité, diskrétní a stochastické prvky | 17 | 8 |
| 6 | [simulace_systemu_04.pdf](context.md#s06) | Klasifikace systémů, tlumení kola, lexikální analyzátor | 20 | 8 |
| 7 | [simulace_systemu_05.pdf](context.md#s07) | Systémy hromadné obsluhy, Kendallova klasifikace | 20 | 3 |
| 8 | [cv1.pdf](context.md#s08) | MATLAB, SimPy, mycí linka, pošta | 6 | 0 |
| 9 | [cv2_teorie.pdf](context.md#s09) | Python, SimPy, prostředí, procesy, události, zdroje | 10 | 0 |
| 10 | [cv2.pdf](context.md#s10) | Úlohy diskrétní simulace České pošty | 3 | 0 |
| 11 | [cv3_random_generators.pdf](context.md#s11) | Generátory náhodných čísel a rozdělení pravděpodobnosti | 15 | 2 |
| 12 | [CV-KA.pdf](context.md#s12) | Gramatiky, konečné automaty a regulární výrazy | 24 | 13 |
| 13 | [SimulaceAModelovaniReadingWeek.pdf](context.md#s13) | Řízené samostudium 2.–6. 11. 2026 a zadání projektu | 1 | 0 |
| 14 | [AzureDTSimulaceAModelovani.pptx](context.md#s14) | Digitální dvojčata, Azure Digital Twins, DTDL, IoT | 30 | 5 |
| 15 | [Skripta.pdf](context.md#s15) | Úplná studijní podpora Modelování a simulace | 185 | 120 |
| **Celkem** | **15 zdrojů** | | **433** | **182** |

## Nesrovnalosti a omezení

- [cv2_teorie.pdf, strana/snímek 3](context.md#s09-p003): Ukázka funkce obsahuje `parametr 2` a nedefinovaný `parametr3`; ponecháno podle snímku. Nejde o spustitelný kód bez úprav.
- [cv2.pdf, strana/snímek 3](context.md#s10-p003): U otázky 2 není uveden časový horizont. U otázky 3 není stanoveno, zda má být nepřekročení kapacity zaručeno, nebo pouze pozorováno ve stochastických bězích. Zadání neupřesňuje, zda se do kapacity počítá obsluhovaný zákazník.
- [cv1_uvod.pdf, strana/snímek 2](context.md#s02-p002): Podmínky zápočtu se liší od Pozadavky_na_ukonceni.pdf. Zde se výslovně požaduje test i projekt, každý 20 bodů s minimem 60 %. Nelze určit aktuální platnost jen z těchto zdrojů.
- [Pozadavky_na_ukonceni.pdf, strana/snímek 1](context.md#s01-p001): V tomto dokumentu je pro zápočet uveden pouze projekt. cv1_uvod.pdf (s. 2–3) uvádí navíc test a bodové minimum. Rozpor se nepřepisuje jako jedna sjednocená podmínka.
- [CV-KA.pdf, strana/snímek 3](context.md#s12-p003): V gramatice je přísudek „vlastní“, v odvození na s. 4 se však používá „má“. Ponecháno jako v materiálu.
- [CV-KA.pdf, strana/snímek 7](context.md#s12-p007): Zdroj zapisuje počáteční stav jako s∈S, ačkoli množinu stavů označuje Q. Bez tiché opravy.
- [CV-KA.pdf, strana/snímek 2](context.md#s12-p002): Text mluví o množině (neprázdných) řetězců, ale příklad zahrnuje ε. Rozlišovat zdrojová tvrzení, nepřepisovat příklad.
- [simulace_systemu_04.pdf, strana/snímek 20](context.md#s06-p020): Obě množiny jsou ve snímku označeny σ_s(A), včetně abecedy {d,l,#}. Ponecháno.
- [AzureDTSimulaceAModelovani.pptx, strana/snímek 12](context.md#s14-p012): Ukázka je opsána přesně z obrázku; neobsahuje klíč @context. Není ověřována jako funkční model v ADT.
- [AzureDTSimulaceAModelovani.pptx, strana/snímek 4](context.md#s14-p004): Historické tvrzení je převzato z prezentace, nikoli samostatně ověřeno externě.
- [Skripta.pdf, strana/snímek 2](context.md#s15-p002): Obsah skript odkazuje na čísla stran posunutá o +1 proti skutečným stránkám PDF u kapitol 1–9. Rozcestník používá skutečné fyzické strany.
- [Skripta.pdf, strana/snímek 167](context.md#s15-p167): Ve výkladu redukce bloků je slovně uvedeno spojení S7 a E, ale zobrazený vzorec F je S1·S6; viz také příkazy na s. 168. Ponecháno bez rozhodnutí, který zápis autor zamýšlel.
- Všechny původní textové vrstvy jsou přeneseny, ale extrakce z PDF nezaručuje identický matematický zápis, zejména indexy, zlomky, speciální symboly a tabulky. Obrázky jsou popsány, nikoli připojeny jako originální rastry; úplnost drobných popisků a všech hran složitých grafů nelze garantovat.
- Odkazy uvedené ve zdrojích nejsou samostatně stažené zdrojové dokumenty.
- Opakované snímky zůstávají zachovány. Datum vydání některých materiálů není uvedeno, proto nelze spolehlivě určit prioritu všech rozporných požadavků.

## Podrobný index kapitol skript

Fyzická čísla stran jsou ověřena proti nadpisům v PDF; původní obsah je zachován v S15 s. 2–7.

| Kapitola | Skutečná strana |
|---|---:|
| 1 Úvod do simulace systémů | [10](context.md#s15-p010) |
| 1.1 Výpočetní prostředky pro simulaci systémů | [10](context.md#s15-p010) |
| 1.2 Simulační jazyky | [11](context.md#s15-p011) |
| 1.3 Vymezení pojmu „simulace systémů“ | [13](context.md#s15-p013) |
| 2 Základy teorie systémů | [15](context.md#s15-p015) |
| 2.1 Prvek systému | [15](context.md#s15-p015) |
| 2.2 Prvky se stejným chováním | [16](context.md#s15-p016) |
| 2.3 Charakteristika systému | [17](context.md#s15-p017) |
| 2.4 Pojem systém | [20](context.md#s15-p020) |
| 2.5 Okolí systému | [20](context.md#s15-p020) |
| 2.6 Pojem událost | [21](context.md#s15-p021) |
| 2.7 Pojem interakce mezi prvky systému | [22](context.md#s15-p022) |
| 2.8 Chování systému | [24](context.md#s15-p024) |
| 2.9 Systémy se stejným chováním | [24](context.md#s15-p024) |
| 3 Klasifikace prvků systému | [26](context.md#s15-p026) |
| 3.1 Spojité prvky | [26](context.md#s15-p026) |
| 3.2 Příklady spojitých prvků: | [26](context.md#s15-p026) |
| 3.2.1 Implicitní funkce: | [26](context.md#s15-p026) |
| 3.2.2 Funkční měnič | [26](context.md#s15-p026) |
| 3.2.3 Diskrétní prvky | [27](context.md#s15-p027) |
| 3.2.4 Diskrétní integrátor: | [27](context.md#s15-p027) |
| 3.2.5 Logický prvek NAND | [28](context.md#s15-p028) |
| 3.3 Deterministické a nedeterministické prvky | [29](context.md#s15-p029) |
| 3.4 Stochastické prvky | [29](context.md#s15-p029) |
| 3.5 Klasifikace systémů | [29](context.md#s15-p029) |
| 3.5.1 Spojité systémy | [29](context.md#s15-p029) |
| 3.5.2 Logické systémy | [29](context.md#s15-p029) |
| 3.5.3 Diskrétní systémy | [30](context.md#s15-p030) |
| 3.5.4 Kombinované systémy | [30](context.md#s15-p030) |
| 3.5.5 Deterministické, nedeterministické a stochastické systémy | [30](context.md#s15-p030) |
| 3.6 Petriho sítě | [31](context.md#s15-p031) |
| 3.6.1 P/T Petriho síť | [31](context.md#s15-p031) |
| 3.6.2 Pravidla pro uskutečnění přechodu v Petriho síti | [32](context.md#s15-p032) |
| 3.6.3 Prioritní přechody | [32](context.md#s15-p032) |
| 3.6.4 Struktura a vlastnosti Petriho sítí | [33](context.md#s15-p033) |
| 3.6.5 Konfliktní přechody | [33](context.md#s15-p033) |
| 4 Řešení spojitých systémů | [35](context.md#s15-p035) |
| 4.1 Zápis diferenciálních rovnic | [35](context.md#s15-p035) |
| 4.2 Analogové počítače | [36](context.md#s15-p036) |
| 4.3 Lineární operační jednotky | [36](context.md#s15-p036) |
| 4.3.1 Invertor | [36](context.md#s15-p036) |
| 4.3.2 Sumátor | [37](context.md#s15-p037) |
| 4.3.3 Integrátor | [37](context.md#s15-p037) |
| 4.3.4 Derivátor | [38](context.md#s15-p038) |
| 4.4 Operační jednotky s elektromechanickými prvky | [38](context.md#s15-p038) |
| 4.4.1 Násobení konstantou – potenciometr na vstupu invertoru | [38](context.md#s15-p038) |
| 4.4.2 Dělení konstantou – potenciometr na výstupu invertoru | [39](context.md#s15-p039) |
| 4.5 Řešení jednoduchých diferenciálních rovnic | [39](context.md#s15-p039) |
| 4.5.1 Diferenciální rovnice prvního řádu | [39](context.md#s15-p039) |
| 4.5.2 Diferenciální rovnice druhého řádu | [40](context.md#s15-p040) |
| 4.6 Řešení diferenciálních rovnic vyšších řádů | [41](context.md#s15-p041) |
| 4.6.1 Metoda snižování řádu derivace | [41](context.md#s15-p041) |
| 4.6.2 Metoda postupné integrace | [45](context.md#s15-p045) |
| 4.6.3 Kombinace metod postupné integrace a snižování řádu derivace | [47](context.md#s15-p047) |
| 4.7 Příklad spojitého systému | [48](context.md#s15-p048) |
| 5 Systémy s diskrétním chováním | [51](context.md#s15-p051) |
| 5.1 Lexikální analyzátor | [51](context.md#s15-p051) |
| 5.2 Systémy hromadné obsluhy | [53](context.md#s15-p053) |
| 5.2.1 Klasifikace prvků systému hromadné obsluhy | [56](context.md#s15-p056) |
| 5.2.2 Možnosti analytického řešení stochastického SHO | [57](context.md#s15-p057) |
| 5.2.3 Kendallova klasifikace systémů hromadné obsluhy | [57](context.md#s15-p057) |
| 5.3 Konečné automaty a jejich reprezentace | [58](context.md#s15-p058) |
| 5.3.1 Krabička | [58](context.md#s15-p058) |
| 5.3.2 Jednoduchý sekvenční obvod | [59](context.md#s15-p059) |
| 5.3.3 Systém psaní slov | [60](context.md#s15-p060) |
| 5.3.4 Reprezentace konečného automatu | [61](context.md#s15-p061) |
| 5.4 Jazyky rozpoznatelné konečnými automaty | [63](context.md#s15-p063) |
| 5.5 Způsoby reprezentace formálních jazyků konečnými automaty | [64](context.md#s15-p064) |
| 5.6 Kritéria pro návrh automatu | [65](context.md#s15-p065) |
| 5.7 Redukce konečného automatu | [65](context.md#s15-p065) |
| 5.8 Rozklad množiny stavů Q na ∼ třídy | [66](context.md#s15-p066) |
| 5.9 Rozklad Q/ ∼ pro automat A zadaný tabulkou | [66](context.md#s15-p066) |
| 5.10 Normovaný tvar automatu | [68](context.md#s15-p068) |
| 5.10.1 Ověření ekvivalence automatů | [70](context.md#s15-p070) |
| 6 Metody návrhu konečných automatů | [73](context.md#s15-p073) |
| 6.1 Nedeterministické konečné automaty | [73](context.md#s15-p073) |
| 6.2 Tvorba deterministického automatu | [75](context.md#s15-p075) |
| 6.3 Příklady využití konečných automatů | [76](context.md#s15-p076) |
| 6.4 Simulace systému pomocí konečného automatu | [76](context.md#s15-p076) |
| 6.4.1 Definice konečného automatu | [77](context.md#s15-p077) |
| 6.4.2 Implemetace konečného automatu v Matlabu | [79](context.md#s15-p079) |
| 6.5 Systémy s kombinovaným chováním | [82](context.md#s15-p082) |
| 6.6 Systémy s deterministickým, nedeterministickým a stochastickým chováním | [82](context.md#s15-p082) |
| 7 Gramatiky | [83](context.md#s15-p083) |
| 7.1 Generativní gramatika | [83](context.md#s15-p083) |
| 7.2 Chomského hierarchie | [85](context.md#s15-p085) |
| 7.3 Regulární gramatiky a jazyky | [86](context.md#s15-p086) |
| 7.3.1 Vytvoření ekvivalentní gramatiky typu 3 | [87](context.md#s15-p087) |
| 7.3.2 Jazyky rozpoznatelné konečným automatem | [88](context.md#s15-p088) |
| 7.3.3 Příklad gramatiky | [89](context.md#s15-p089) |
| 7.4 Příklady aplikace | [92](context.md#s15-p092) |
| 7.4.1 Příklad gramatiky pro telocentrické chromozomy | [92](context.md#s15-p092) |
| 7.4.2 Návrh syntaktického popisu | [93](context.md#s15-p093) |
| 7.5 L-Systémy | [94](context.md#s15-p094) |
| 7.5.1 Příklad zápisu gramatiky | [96](context.md#s15-p096) |
| 7.5.2 Aplikace gramatiky ke tvorbě Gosperovy křivky | [97](context.md#s15-p097) |
| 8 Prostředky simulace | [103](context.md#s15-p103) |
| 8.1 Základy Matlabu | [103](context.md#s15-p103) |
| 8.1.1 Základní příkazy MATLABu | [105](context.md#s15-p105) |
| 8.1.2 Zadání aktuálních cest | [106](context.md#s15-p106) |
| 8.1.3 Uložení souboru | [106](context.md#s15-p106) |
| 8.1.4 Otevření souboru | [107](context.md#s15-p107) |
| 8.1.5 Operace s maticemi | [108](context.md#s15-p108) |
| 8.2 Simulink | [109](context.md#s15-p109) |
| 8.2.1 Creating a New Model | [110](context.md#s15-p110) |
| 8.2.2 Editing an Existing Model | [110](context.md#s15-p110) |
| 8.2.3 Entering Simulink Commands | [110](context.md#s15-p110) |
| 8.2.4 Simulink Windows | [112](context.md#s15-p112) |
| 8.2.5 Selecting Objects | [113](context.md#s15-p113) |
| 8.2.6 Blocks | [114](context.md#s15-p114) |
| 8.2.7 Connecting Blocks | [122](context.md#s15-p122) |
| 8.2.8 Building Models | [129](context.md#s15-p129) |
| 8.2.9 Modeling Equations | [130](context.md#s15-p130) |
| 9 Řešení typových příkladů | [133](context.md#s15-p133) |
| 9.1 Obrazový přenos | [133](context.md#s15-p133) |
| 9.2 Převod obrazového přenosu | [133](context.md#s15-p133) |
| 9.3 Stavový popis | [134](context.md#s15-p134) |
| 9.4 Identifikace dat | [135](context.md#s15-p135) |
| 9.5 Zadávání pomocí pólů a nul | [135](context.md#s15-p135) |
| 9.6 Převod nul a pólů na stavový popis | [136](context.md#s15-p136) |
| 9.7 Převod nul a pólů na obrazový přenos | [136](context.md#s15-p136) |
| 9.8 Zadávání pomocí stavového popisu | [137](context.md#s15-p137) |
| 9.9 Převod stavového popisu na nuly a póly | [138](context.md#s15-p138) |
| 9.10 Převod stavového popisu na obrazový přenos | [138](context.md#s15-p138) |
| 9.11 Nastavení parametrů obrazového přenosu | [139](context.md#s15-p139) |
| 9.12 Dopravní zpoždění | [142](context.md#s15-p142) |
| 9.13 Generování spojitého systému | [142](context.md#s15-p142) |
| 9.14 Rozklad na parciální zlomky | [143](context.md#s15-p143) |
| 9.15 Výpočet kořenů polynomu | [144](context.md#s15-p144) |
| 9.16 Zobrazení pólů a nul v komplexní rovině | [144](context.md#s15-p144) |
| 9.17 Graf frekvenční charakteristiky v komplexní rovině | [145](context.md#s15-p145) |
| 9.18 Logaritmická amplitudová a fázová charakteristika | [146](context.md#s15-p146) |
| 9.19 Přechodová funkce | [147](context.md#s15-p147) |
| 9.20 Impulzní přechodová funkce | [149](context.md#s15-p149) |
| 9.21 Odezva systému na budící signál | [150](context.md#s15-p150) |
| 9.22 Zobrazení přenosů do společného grafu | [153](context.md#s15-p153) |
| 9.23 Způsoby zobrazení hodnot | [155](context.md#s15-p155) |
| 9.24 Zobrazení pomocí spektra | [158](context.md#s15-p158) |
| 9.25 Zobrazení podle lichoběžníkového pravidla | [158](context.md#s15-p158) |
| 9.26 Návrh zpětné vazby s kompenzátorem | [159](context.md#s15-p159) |
| 9.27 Bloková algebra | [162](context.md#s15-p162) |
| 9.28 Převod spojitého přenosu na diskrétní | [169](context.md#s15-p169) |
| 9.29 Změna vzorkovacího času u diskrétního přenosu | [169](context.md#s15-p169) |
| 9.30 Převod diskrétního přenosu na spojitý | [170](context.md#s15-p170) |
| 9.31 Specifikace diskrétního přenosu v DSP formátu | [171](context.md#s15-p171) |
| 9.32 Zadání diskrétního přenosu pomocí funkce TF | [171](context.md#s15-p171) |
| 9.33 Zadání diskrétního přenosu pomocí funkce SS | [172](context.md#s15-p172) |
| 9.34 Zadání diskrétního přenosu pomocí funkce ZPK | [172](context.md#s15-p172) |
| 9.35 Zadání náhodných hodnot | [173](context.md#s15-p173) |
| 9.36 Výpočet střední hodnoty | [173](context.md#s15-p173) |
| 9.37 Směrodatná odchylka, rozptyl | [174](context.md#s15-p174) |
| 9.38 Vzájemná kovariance | [175](context.md#s15-p175) |
| 9.39 Vzájemná korelace | [175](context.md#s15-p175) |
| 9.40 Dvojrozměrná vzájemná korelace | [176](context.md#s15-p176) |
| 9.41 Výpočet kovarianční matice | [176](context.md#s15-p176) |
| 9.42 Matice korelačních koeficientů | [177](context.md#s15-p177) |
| 9.43 Výstupní a stavová kovariance systému s bílým šumem | [177](context.md#s15-p177) |
| 9.44 Diskrétní identifikace pomocí modelu ARX | [178](context.md#s15-p178) |
| 9.45 Diskrétní identifikace pomocí modelu ARMAX | [178](context.md#s15-p178) |

## Stránkový index všech zdrojů

Každý identifikátor směřuje do přesného místa v `context.md`. Titul je první neprázdný řádek textové vrstvy; u pokračujících stran skript nemusí jít o skutečný nadpis.

### S01 — Pozadavky_na_ukonceni.pdf

[Podmínky zápočtu a zkoušky](context.md#s01)

| Strana/snímek | Orientační text | Obrazový popis |
|---:|---|---|
| [S01-P001](context.md#s01-p001) | Požadavky na ukončení: | — |

### S02 — cv1_uvod.pdf

[Úvod do cvičení a závěrečný projekt](context.md#s02)

| Strana/snímek | Orientační text | Obrazový popis |
|---:|---|---|
| [S02-P001](context.md#s02-p001) | ENC-MS | — |
| [S02-P002](context.md#s02-p002) | Podmínky pro udělení zápočtu | — |
| [S02-P003](context.md#s02-p003) | Závěrečný projekt - simulace | — |
| [S02-P004](context.md#s02-p004) | Závěrečný projekt - simulace | — |
| [S02-P005](context.md#s02-p005) | Základní pojmy | — |
| [S02-P006](context.md#s02-p006) | Základní pojmy | — |
| [S02-P007](context.md#s02-p007) | Základní pojmy | — |
| [S02-P008](context.md#s02-p008) | Základní pojmy | ano |
| [S02-P009](context.md#s02-p009) | Základní pojmy | — |
| [S02-P010](context.md#s02-p010) | Proces simulace | ano |
| [S02-P011](context.md#s02-p011) | Prázdný / obrazový snímek | — |

### S03 — simulace_systemu_01.pdf

[Úvod, simulace, modely a klasifikace modelů](context.md#s03)

| Strana/snímek | Orientační text | Obrazový popis |
|---:|---|---|
| [S03-P001](context.md#s03-p001) | Modelovánı́ a simulace 01 | — |
| [S03-P002](context.md#s03-p002) | Přehled | — |
| [S03-P003](context.md#s03-p003) | Úvod | — |
| [S03-P004](context.md#s03-p004) | Úvod | — |
| [S03-P005](context.md#s03-p005) | Úvod | ano |
| [S03-P006](context.md#s03-p006) | Pojmy – systém, model, modelovánı́, simulace | — |
| [S03-P007](context.md#s03-p007) | Pojmy – systém, model, modelovánı́, simulace | — |
| [S03-P008](context.md#s03-p008) | Simulačnı́ jazyky | — |
| [S03-P009](context.md#s03-p009) | Simulace systémů | — |
| [S03-P010](context.md#s03-p010) | Fáze simulace systémů | — |
| [S03-P011](context.md#s03-p011) | Fáze simulace systémů | — |
| [S03-P012](context.md#s03-p012) | Teorie systémů | — |
| [S03-P013](context.md#s03-p013) | Přı́klady použitı́ simulace v praxi | — |
| [S03-P014](context.md#s03-p014) | Výhody simulačnı́ch metod | — |
| [S03-P015](context.md#s03-p015) | Nevýhody simulačnı́ch metod | — |
| [S03-P016](context.md#s03-p016) | Alternativnı́ přı́stup | — |
| [S03-P017](context.md#s03-p017) | Kdy použı́t simulačnı́ metody? | — |
| [S03-P018](context.md#s03-p018) | Modely a modelovánı́ | — |
| [S03-P019](context.md#s03-p019) | Abstraktnı́ modely | — |
| [S03-P020](context.md#s03-p020) | Vytvořenı́ abstraktnı́ho modelu | — |
| [S03-P021](context.md#s03-p021) | Vytvořenı́ abstraktnı́ho modelu | — |
| [S03-P022](context.md#s03-p022) | Vytvořenı́ simulačnı́ho modelu | — |
| [S03-P023](context.md#s03-p023) | Klasifikace modelů | — |
| [S03-P024](context.md#s03-p024) | Klasifikace modelů dle Fischwick | — |
| [S03-P025](context.md#s03-p025) | Klasifikace modelů dle Fischwick | ano |
| [S03-P026](context.md#s03-p026) | Konceptuálnı́ modely | — |
| [S03-P027](context.md#s03-p027) | Deklarativnı́ modely | — |
| [S03-P028](context.md#s03-p028) | Funkcionálnı́ modely | — |
| [S03-P029](context.md#s03-p029) | Metody popsané rovnicemi (constraint) | — |
| [S03-P030](context.md#s03-p030) | Prostorové (spatial) modely | — |
| [S03-P031](context.md#s03-p031) | Multimodely | — |
| [S03-P032](context.md#s03-p032) | Přı́klady (spojitý, diskrétnı́) | — |
| [S03-P033](context.md#s03-p033) | Přı́klad 1: závažı́ na pružině (spojitý) | ano |
| [S03-P034](context.md#s03-p034) | Přı́klad 1: závažı́ na pružině (spojitý) | — |
| [S03-P035](context.md#s03-p035) | Přı́klad 1: závažı́ na pružině (spojitý) | ano |
| [S03-P036](context.md#s03-p036) | Přı́klad 1: závažı́ na pružině (spojitý) | ano |
| [S03-P037](context.md#s03-p037) | Přı́klad 1: závažı́ na pružině (spojitý) | ano |
| [S03-P038](context.md#s03-p038) | Přı́klad 1: závažı́ na pružině (spojitý) | ano |
| [S03-P039](context.md#s03-p039) | Přı́klad 2: Zákaznı́ci v obchodě (diskrétnı́) | ano |
| [S03-P040](context.md#s03-p040) | Přı́klad 2: Zákaznı́ci v obchodě (diskrétnı́) | ano |
| [S03-P041](context.md#s03-p041) | Přı́klad 2: Zákaznı́ci v obchodě (diskrétnı́) | ano |
| [S03-P042](context.md#s03-p042) | Přı́klad 2: Zákaznı́ci v obchodě (diskrétnı́) | ano |
| [S03-P043](context.md#s03-p043) | Přı́klad 2: Zákaznı́ci v obchodě (diskrétnı́) | ano |
| [S03-P044](context.md#s03-p044) | Shrnutı́ | — |

### S04 — simulace_systemu_02.pdf

[Teorie systémů, prvky, atributy, vztahy a chování](context.md#s04)

| Strana/snímek | Orientační text | Obrazový popis |
|---:|---|---|
| [S04-P001](context.md#s04-p001) | Modelovánı́ a simulace 02 | — |
| [S04-P002](context.md#s04-p002) | Přehled | — |
| [S04-P003](context.md#s04-p003) | Prvek systému | — |
| [S04-P004](context.md#s04-p004) | Atributy prvku | — |
| [S04-P005](context.md#s04-p005) | Atributy prvku | — |
| [S04-P006](context.md#s04-p006) | Atributy prvku | ano |
| [S04-P007](context.md#s04-p007) | Atributy prvku | — |
| [S04-P008](context.md#s04-p008) | Atributy prvku | — |
| [S04-P009](context.md#s04-p009) | Prvky se stejným chovánı́m | — |
| [S04-P010](context.md#s04-p010) | Prvky se stejným chovánı́m | — |
| [S04-P011](context.md#s04-p011) | Prvky se stejným chovánı́m | — |
| [S04-P012](context.md#s04-p012) | Charakteristika systému | ano |
| [S04-P013](context.md#s04-p013) | Charakteristika systému | — |
| [S04-P014](context.md#s04-p014) | Charakteristika systému | ano |
| [S04-P015](context.md#s04-p015) | Charakteristika systému | — |
| [S04-P016](context.md#s04-p016) | Charakteristika systému | — |
| [S04-P017](context.md#s04-p017) | Charakteristika systému | — |
| [S04-P018](context.md#s04-p018) | Charakteristika systému | — |
| [S04-P019](context.md#s04-p019) | Charakteristika systému | — |
| [S04-P020](context.md#s04-p020) | Charakteristika systému | ano |
| [S04-P021](context.md#s04-p021) | Charakteristika systému | — |
| [S04-P022](context.md#s04-p022) | Charakteristika systému | — |
| [S04-P023](context.md#s04-p023) | Charakteristika systému | ano |
| [S04-P024](context.md#s04-p024) | Pojem systém | — |
| [S04-P025](context.md#s04-p025) | Okolı́ systému | ano |
| [S04-P026](context.md#s04-p026) | Okolı́ systému | — |
| [S04-P027](context.md#s04-p027) | Okolı́ systému | — |
| [S04-P028](context.md#s04-p028) | Okolı́ systému | — |
| [S04-P029](context.md#s04-p029) | Pojem událost | — |
| [S04-P030](context.md#s04-p030) | Pojem událost | — |
| [S04-P031](context.md#s04-p031) | Pojem interakce mezi prvky systému | — |
| [S04-P032](context.md#s04-p032) | Pojem interakce mezi prvky systému | — |
| [S04-P033](context.md#s04-p033) | Pojem interakce mezi prvky systému | — |
| [S04-P034](context.md#s04-p034) | Pojem interakce mezi prvky systému | — |
| [S04-P035](context.md#s04-p035) | Pojem interakce mezi prvky systému | — |
| [S04-P036](context.md#s04-p036) | Pojem interakce mezi prvky systému | — |
| [S04-P037](context.md#s04-p037) | Pojem interakce mezi prvky systému | — |
| [S04-P038](context.md#s04-p038) | Pojem interakce mezi prvky systému | — |
| [S04-P039](context.md#s04-p039) | Chovánı́ systému | — |
| [S04-P040](context.md#s04-p040) | Chovánı́ systému | — |
| [S04-P041](context.md#s04-p041) | Chovánı́ systému | ano |
| [S04-P042](context.md#s04-p042) | Systémy se stejným chovánı́m | ano |
| [S04-P043](context.md#s04-p043) | Systémy se stejným chovánı́m | — |
| [S04-P044](context.md#s04-p044) | Systémy se stejným chovánı́m | — |
| [S04-P045](context.md#s04-p045) | Systémy se stejným chovánı́m | — |
| [S04-P046](context.md#s04-p046) | Systémy se stejným chovánı́m | ano |

### S05 — simulace_systemu_03.pdf

[Klasifikace prvků, spojité, diskrétní a stochastické prvky](context.md#s05)

| Strana/snímek | Orientační text | Obrazový popis |
|---:|---|---|
| [S05-P001](context.md#s05-p001) | Modelovánı́ a simulace 03 | — |
| [S05-P002](context.md#s05-p002) | Přehled | — |
| [S05-P003](context.md#s05-p003) | Klasifikace prvků systému | — |
| [S05-P004](context.md#s05-p004) | Klasifikace prvků systému | — |
| [S05-P005](context.md#s05-p005) | Klasifikace prvků systému spojité prvky | — |
| [S05-P006](context.md#s05-p006) | Klasifikace prvků systému spojité prvky | ano |
| [S05-P007](context.md#s05-p007) | Klasifikace prvků systému spojité prvky | ano |
| [S05-P008](context.md#s05-p008) | Klasifikace prvků systému spojité prvky | ano |
| [S05-P009](context.md#s05-p009) | Klasifikace prvků systému spojité prvky | ano |
| [S05-P010](context.md#s05-p010) | Klasifikace prvků systému spojité prvky | ano |
| [S05-P011](context.md#s05-p011) | Klasifikace prvků systému diskrétnı́ prvky prvky | — |
| [S05-P012](context.md#s05-p012) | Klasifikace prvků systému diskrétnı́ prvky prvky | ano |
| [S05-P013](context.md#s05-p013) | Klasifikace prvků systému diskrétnı́ prvky prvky | ano |
| [S05-P014](context.md#s05-p014) | Klasifikace prvků systému diskrétnı́ prvky prvky | ano |
| [S05-P015](context.md#s05-p015) | Deterministické a nedeterministické prvky | — |
| [S05-P016](context.md#s05-p016) | Stochastické prvky | — |
| [S05-P017](context.md#s05-p017) | Stochastické prvky | — |

### S06 — simulace_systemu_04.pdf

[Klasifikace systémů, tlumení kola, lexikální analyzátor](context.md#s06)

| Strana/snímek | Orientační text | Obrazový popis |
|---:|---|---|
| [S06-P001](context.md#s06-p001) | Modelovánı́ a simulace 04 | — |
| [S06-P002](context.md#s06-p002) | Přehled | — |
| [S06-P003](context.md#s06-p003) | Klasifikace systémů | — |
| [S06-P004](context.md#s06-p004) | Spojité systémy | — |
| [S06-P005](context.md#s06-p005) | Logické systémy | — |
| [S06-P006](context.md#s06-p006) | Logické systémy | — |
| [S06-P007](context.md#s06-p007) | Diskrétnı́ systémy | — |
| [S06-P008](context.md#s06-p008) | Kombinované systémy | — |
| [S06-P009](context.md#s06-p009) | Deterministické, nedeterministické a stochastické systémy | — |
| [S06-P010](context.md#s06-p010) | Přı́klad spojitého systému | ano |
| [S06-P011](context.md#s06-p011) | Přı́klad spojitého systému | ano |
| [S06-P012](context.md#s06-p012) | Přı́klad spojitého systému | ano |
| [S06-P013](context.md#s06-p013) | Přı́klad spojitého systému | ano |
| [S06-P014](context.md#s06-p014) | Přı́klad spojitého systému | ano |
| [S06-P015](context.md#s06-p015) | Přı́klad diskrétnı́ho systému - Lexikálnı́ analyzátor | — |
| [S06-P016](context.md#s06-p016) | Přı́klad diskrétnı́ho systému - Lexikálnı́ analyzátor | ano |
| [S06-P017](context.md#s06-p017) | Přı́klad diskrétnı́ho systému - Lexikálnı́ analyzátor | ano |
| [S06-P018](context.md#s06-p018) | Přı́klad diskrétnı́ho systému - Lexikálnı́ analyzátor | — |
| [S06-P019](context.md#s06-p019) | Přı́klad diskrétnı́ho systému - Lexikálnı́ analyzátor | — |
| [S06-P020](context.md#s06-p020) | Přı́klad diskrétnı́ho systému - Lexikálnı́ analyzátor | ano |

### S07 — simulace_systemu_05.pdf

[Systémy hromadné obsluhy, Kendallova klasifikace](context.md#s07)

| Strana/snímek | Orientační text | Obrazový popis |
|---:|---|---|
| [S07-P001](context.md#s07-p001) | Modelovánı́ a simulace 05 | — |
| [S07-P002](context.md#s07-p002) | Přehled | — |
| [S07-P003](context.md#s07-p003) | Systémy hromadné obsluhy (SHO) | — |
| [S07-P004](context.md#s07-p004) | Systémy hromadné obsluhy (SHO) | — |
| [S07-P005](context.md#s07-p005) | Systémy hromadné obsluhy (SHO) | ano |
| [S07-P006](context.md#s07-p006) | Systémy hromadné obsluhy (SHO) | — |
| [S07-P007](context.md#s07-p007) | Systémy hromadné obsluhy (SHO) | — |
| [S07-P008](context.md#s07-p008) | Systémy hromadné obsluhy (SHO) | — |
| [S07-P009](context.md#s07-p009) | Systémy hromadné obsluhy (SHO) | — |
| [S07-P010](context.md#s07-p010) | Systémy hromadné obsluhy (SHO) | — |
| [S07-P011](context.md#s07-p011) | Klasifikace prvků systému hromadné obsluhy | ano |
| [S07-P012](context.md#s07-p012) | Klasifikace prvků systému hromadné obsluhy | — |
| [S07-P013](context.md#s07-p013) | Klasifikace prvků systému hromadné obsluhy | — |
| [S07-P014](context.md#s07-p014) | Klasifikace prvků systému hromadné obsluhy | — |
| [S07-P015](context.md#s07-p015) | Klasifikace prvků systému hromadné obsluhy | — |
| [S07-P016](context.md#s07-p016) | Klasifikace prvků systému hromadné obsluhy | — |
| [S07-P017](context.md#s07-p017) | Možnosti analytického řešenı́ stochastického SHO | — |
| [S07-P018](context.md#s07-p018) | Možnosti analytického řešenı́ stochastického SHO | — |
| [S07-P019](context.md#s07-p019) | Kendalova klasifikace systémů hromadné obsluhy | — |
| [S07-P020](context.md#s07-p020) | Kendalova klasifikace systémů hromadné obsluhy | ano |

### S08 — cv1.pdf

[MATLAB, SimPy, mycí linka, pošta](context.md#s08)

| Strana/snímek | Orientační text | Obrazový popis |
|---:|---|---|
| [S08-P001](context.md#s08-p001) | ENC-MS | — |
| [S08-P002](context.md#s08-p002) | Projekt - simulace | — |
| [S08-P003](context.md#s08-p003) | Spojitá simulace - Matlab | — |
| [S08-P004](context.md#s08-p004) | Diskrétní simulace - SimPy | — |
| [S08-P005](context.md#s08-p005) | Diskrétní simulace - SimPy | — |
| [S08-P006](context.md#s08-p006) | Diskrétní simulace - SimPy | — |

### S09 — cv2_teorie.pdf

[Python, SimPy, prostředí, procesy, události, zdroje](context.md#s09)

| Strana/snímek | Orientační text | Obrazový popis |
|---:|---|---|
| [S09-P001](context.md#s09-p001) | ENC-MS | — |
| [S09-P002](context.md#s09-p002) | Datové struktury - Python | — |
| [S09-P003](context.md#s09-p003) | Funkce - Python | — |
| [S09-P004](context.md#s09-p004) | Třídy - Python | — |
| [S09-P005](context.md#s09-p005) | SimPy | — |
| [S09-P006](context.md#s09-p006) | SimPy Environment | — |
| [S09-P007](context.md#s09-p007) | SimPy Procesy | — |
| [S09-P008](context.md#s09-p008) | SimPy Eventy | — |
| [S09-P009](context.md#s09-p009) | SimPy Resource | — |
| [S09-P010](context.md#s09-p010) | SimPy - Příklad - Mycí linka | — |

### S10 — cv2.pdf

[Úlohy diskrétní simulace České pošty](context.md#s10)

| Strana/snímek | Orientační text | Obrazový popis |
|---:|---|---|
| [S10-P001](context.md#s10-p001) | ENC-MS | — |
| [S10-P002](context.md#s10-p002) | Diskrétní simulace - SimPy | — |
| [S10-P003](context.md#s10-p003) | Diskrétní simulace - SimPy | — |

### S11 — cv3_random_generators.pdf

[Generátory náhodných čísel a rozdělení pravděpodobnosti](context.md#s11)

| Strana/snímek | Orientační text | Obrazový popis |
|---:|---|---|
| [S11-P001](context.md#s11-p001) | ENC-MS | — |
| [S11-P002](context.md#s11-p002) | Generátory náhodných čísel - motivace | — |
| [S11-P003](context.md#s11-p003) | Pesudonáhodná čísla | — |
| [S11-P004](context.md#s11-p004) | Generování náhodných čísel: | — |
| [S11-P005](context.md#s11-p005) | Generování pseudonáhodných čísel: | ano |
| [S11-P006](context.md#s11-p006) | Kongruentní generátory | ano |
| [S11-P007](context.md#s11-p007) | Kongruentní generátory - příklad | — |
| [S11-P008](context.md#s11-p008) | Kongruentní generátory - požadavky | — |
| [S11-P009](context.md#s11-p009) | Rozložení pravděpodobností | — |
| [S11-P010](context.md#s11-p010) | Rovnoměrné rozložení | — |
| [S11-P011](context.md#s11-p011) | Normální rozložení | — |
| [S11-P012](context.md#s11-p012) | Binomické rozložení | — |
| [S11-P013](context.md#s11-p013) | Poissonovo rozložení | — |
| [S11-P014](context.md#s11-p014) | Exponenciální rozložení | — |
| [S11-P015](context.md#s11-p015) | Prázdný / obrazový snímek | — |

### S12 — CV-KA.pdf

[Gramatiky, konečné automaty a regulární výrazy](context.md#s12)

| Strana/snímek | Orientační text | Obrazový popis |
|---:|---|---|
| [S12-P001](context.md#s12-p001) | Gramatiky, konečné | — |
| [S12-P002](context.md#s12-p002) | Základní pojmy | — |
| [S12-P003](context.md#s12-p003) | Gramatiky | — |
| [S12-P004](context.md#s12-p004) | Gramatiky - definice | — |
| [S12-P005](context.md#s12-p005) | Chomského klasifikace gramatik | — |
| [S12-P006](context.md#s12-p006) | Konečné automaty, regulární výrazy | — |
| [S12-P007](context.md#s12-p007) | Konečný automat | — |
| [S12-P008](context.md#s12-p008) | Konečný automat | ano |
| [S12-P009](context.md#s12-p009) | Konečný automat | ano |
| [S12-P010](context.md#s12-p010) | Příklad – KA semafor | — |
| [S12-P011](context.md#s12-p011) | Příklad – KA reklamace | — |
| [S12-P012](context.md#s12-p012) | Nedeterministický KA | ano |
| [S12-P013](context.md#s12-p013) | Nedeterministický KA | ano |
| [S12-P014](context.md#s12-p014) | Nedeterministický KA | ano |
| [S12-P015](context.md#s12-p015) | Nedeterministický KA | ano |
| [S12-P016](context.md#s12-p016) | Nedeterministický KA – příklad | ano |
| [S12-P017](context.md#s12-p017) | Regulární výrazy - definice | — |
| [S12-P018](context.md#s12-p018) | Regulární výrazy | ano |
| [S12-P019](context.md#s12-p019) | Regulární výrazy | ano |
| [S12-P020](context.md#s12-p020) | Regulární výrazy | ano |
| [S12-P021](context.md#s12-p021) | Regulární výraz - příklad | ano |
| [S12-P022](context.md#s12-p022) | Regulární výraz - příklad | ano |
| [S12-P023](context.md#s12-p023) | Převod RV na KA | ano |
| [S12-P024](context.md#s12-p024) | Příklady RV na KA | — |

### S13 — SimulaceAModelovaniReadingWeek.pdf

[Řízené samostudium 2.–6. 11. 2026 a zadání projektu](context.md#s13)

| Strana/snímek | Orientační text | Obrazový popis |
|---:|---|---|
| [S13-P001](context.md#s13-p001) | Přednáška | — |

### S14 — AzureDTSimulaceAModelovani.pptx

[Digitální dvojčata, Azure Digital Twins, DTDL, IoT](context.md#s14)

| Strana/snímek | Orientační text | Obrazový popis |
|---:|---|---|
| [S14-P001](context.md#s14-p001) | Azure Digital Twins | — |
| [S14-P002](context.md#s14-p002) | Cíle lekce | — |
| [S14-P003](context.md#s14-p003) | Co je digitální dvojče | — |
| [S14-P004](context.md#s14-p004) | Historie pojmu „Digital Twin“ | — |
| [S14-P005](context.md#s14-p005) | Příklady využití v praxi | — |
| [S14-P006](context.md#s14-p006) | Co je Azure Digital Twins (ADT) | — |
| [S14-P007](context.md#s14-p007) | Vztah k simulaci a modelování | — |
| [S14-P008](context.md#s14-p008) | Architektura Azure Digital Twins | — |
| [S14-P009](context.md#s14-p009) | Klíčové pojmy v ADT | — |
| [S14-P010](context.md#s14-p010) | Digital Twins Definition Language (DTDL) | — |
| [S14-P011](context.md#s14-p011) | JSON-LD (JavaScript Object Notation for Linked Data) | — |
| [S14-P012](context.md#s14-p012) | Ukázka DTDL modelu | ano |
| [S14-P013](context.md#s14-p013) | Ontologie v praxi | — |
| [S14-P014](context.md#s14-p014) | Ontologie v praxi | — |
| [S14-P015](context.md#s14-p015) | Převzetí a rozšíření ontologií | — |
| [S14-P016](context.md#s14-p016) | Twin Graph (graf dvojčat) | — |
| [S14-P017](context.md#s14-p017) | Twin Graph (graf dvojčat) | ano |
| [S14-P018](context.md#s14-p018) | Propojení s IoT | — |
| [S14-P019](context.md#s14-p019) | Data ingress a egress | — |
| [S14-P020](context.md#s14-p020) | Dotazovací jazyk | ano |
| [S14-P021](context.md#s14-p021) | Dotazovací jazyk | ano |
| [S14-P022](context.md#s14-p022) | 3D Scenes Studio | — |
| [S14-P023](context.md#s14-p023) | 3D Scenes Studio | ano |
| [S14-P024](context.md#s14-p024) | Ukázka scénáře: Chytrá budova | — |
| [S14-P025](context.md#s14-p025) | Integrace s AI a analytikou | — |
| [S14-P026](context.md#s14-p026) | Simulace „co kdyby“ | — |
| [S14-P027](context.md#s14-p027) | Bezpečnost a správa přístupu | — |
| [S14-P028](context.md#s14-p028) | Monitoring a ladění | — |
| [S14-P029](context.md#s14-p029) | Monitoring a ladění | — |
| [S14-P030](context.md#s14-p030) | Limity a výzvy | — |

### S15 — Skripta.pdf

[Úplná studijní podpora Modelování a simulace](context.md#s15)

| Strana/snímek | Orientační text | Obrazový popis |
|---:|---|---|
| [S15-P001](context.md#s15-p001) | Mendelova univerzita v Brně | ano |
| [S15-P002](context.md#s15-p002) | Obsah | — |
| [S15-P003](context.md#s15-p003) | 3.5.2 Logické systémy . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 30 | — |
| [S15-P004](context.md#s15-p004) | 4.6.3 Kombinace metod postupné integrace a snižování řádu derivace . . . . . . . 48 | — |
| [S15-P005](context.md#s15-p005) | 6.4.2 Implemetace konečného automatu v Matlabu . . . . . . . . . . . . . . . . . 80 | — |
| [S15-P006](context.md#s15-p006) | 8.2.4 Simulink Windows . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 113 | — |
| [S15-P007](context.md#s15-p007) | 9.21 Odezva systému na budící signál . . . . . . . . . . . . . . . . . . . . . . . . . . 151 | — |
| [S15-P008](context.md#s15-p008) | Intro | — |
| [S15-P009](context.md#s15-p009) | Realita → Znalosti → Abstraktní model → Simulační model | ano |
| [S15-P010](context.md#s15-p010) | 1 Úvod do simulace systémů | — |
| [S15-P011](context.md#s15-p011) | rozsáhlejší a kvalitnější analogovou techniku. Vznikly však potíže spojené s programováním na | — |
| [S15-P012](context.md#s15-p012) | • Umožnit zadávání úlohy pomocí blokových schémat nebo ve tvaru standardně upravených rovnic | — |
| [S15-P013](context.md#s15-p013) | • Závěr výpočtu. | — |
| [S15-P014](context.md#s15-p014) | projektovaných, i systémy, které nemají bezprostřední vztah k objektivní realitě. | — |
| [S15-P015](context.md#s15-p015) | 2 Základy teorie systémů | — |
| [S15-P016](context.md#s15-p016) | Chování prvků ve vzájemných interakcích, které vyplývají ze struktury systému, určuje chování celého | — |
| [S15-P017](context.md#s15-p017) | nichž předpokládáme, že \|X(ui )\| = \|X(uj )\| , \|S(ui )\| = \|S(uj )\| a \|Y (ui )\| = \|Y (uj )\| , tj., že | — |
| [S15-P018](context.md#s15-p018) | obr. 2.1: Příklad binární relace | ano |
| [S15-P019](context.md#s15-p019) | charakteristika systému a je definována vzorcem č. 2.18. | ano |
| [S15-P020](context.md#s15-p020) | Důležité jsou rovněž otázky strukturální podobnosti systémů. Tato problematika vede někdy pouze | — |
| [S15-P021](context.md#s15-p021) | h) ΩO (u0 ) = {(w1, w2, ..., wq )} prostor reakcí . | ano |
| [S15-P022](context.md#s15-p022) | • množinu vstupních událostí prvku ui | — |
| [S15-P023](context.md#s15-p023) | vstupních proměnných x ∈ Xj (ui ) prvku ui s výstupními proměnnými y ∈ Yi (uj ). Označme dále: | — |
| [S15-P024](context.md#s15-p024) | Zobrazení ve vzorci č.2.41 popisuje závislost výstupních událostí (reakcí systému) na vstupních | — |
| [S15-P025](context.md#s15-p025) | Tato zobrazení přiřazují podnětům systému S1 podněty systému S2 a reakcím systému S1 reakce | — |
| [S15-P026](context.md#s15-p026) | 3 Klasifikace prvků systému | ano |
| [S15-P027](context.md#s15-p027) | obr. 3.2: Funkční měnič | ano |
| [S15-P028](context.md#s15-p028) | Počáteční podmínka: p = konst. Časovou množinou Ti prvku bude ekvidistantní dělení intervalu | ano |
| [S15-P029](context.md#s15-p029) | 3.3 Deterministické a nedeterministické prvky | — |
| [S15-P030](context.md#s15-p030) | a) Fyzikální úroveň. Předmětem zkoumání v této úrovni je systém, v němž uvažujeme základní prvky, | — |
| [S15-P031](context.md#s15-p031) | 3.6 Petriho sítě | ano |
| [S15-P032](context.md#s15-p032) | • T je množina přechodů, P ∩ T = ∅ | ano |
| [S15-P033](context.md#s15-p033) | obr. 3.7: Prioritní přechody | ano |
| [S15-P034](context.md#s15-p034) | obr. 3.9: Nezávislé přechody obr. 3.10: Konfliktní přechody | ano |
| [S15-P035](context.md#s15-p035) | 4 Řešení spojitých systémů | ano |
| [S15-P036](context.md#s15-p036) | Použijeme-li takto definovaného diferenciálního operátoru, zjednoduší se nám podstatně zápis | ano |
| [S15-P037](context.md#s15-p037) | 4.3.2 Sumátor | ano |
| [S15-P038](context.md#s15-p038) | integrátoru do tvaru: | ano |
| [S15-P039](context.md#s15-p039) | obr. 4.9: Schéma zapojení násobení konstantou. obr. 4.10: Schématická značka násobení konstantou | ano |
| [S15-P040](context.md#s15-p040) | řádu derivace. Osamostatníme nejvyšší derivaci a protože ji nepotřebujeme znát, budeme rovnici | ano |
| [S15-P041](context.md#s15-p041) | obr. 4.15: Programové schéma obr. 4.16: . Časový průběh | ano |
| [S15-P042](context.md#s15-p042) | integrátor provádí integraci vstupní veličiny, čili, že nám snižuje řád derivace. Nesmíme zapomínat, | ano |
| [S15-P043](context.md#s15-p043) | jeden sumátor 6‘). Odpovídající schéma je na obrázku 4.20. Sumátor můžeme popsat rovnicí 6‘): | ano |
| [S15-P044](context.md#s15-p044) | obr. 4.22: Schéma se sumačním integrátorem | ano |
| [S15-P045](context.md#s15-p045) | 4.6.2 Metoda postupné integrace | ano |
| [S15-P046](context.md#s15-p046) | Protože budeme v soustavě rovnic potřebovat obě polarity y a z, doplníme soustavu o dva | ano |
| [S15-P047](context.md#s15-p047) | Budou-li počáteční podmínky nenulové, lze provést úpravu, která je však mimo rámec rozsahu | — |
| [S15-P048](context.md#s15-p048) | změnu znamének operačních bloků: | ano |
| [S15-P049](context.md#s15-p049) | kde: | ano |
| [S15-P050](context.md#s15-p050) | y 1 = x1 − x2 (4.76) | ano |
| [S15-P051](context.md#s15-p051) | 5 Systémy s diskrétním chováním | ano |
| [S15-P052](context.md#s15-p052) | obr. 5.2: Návrh lexikálního analyzátoru | ano |
| [S15-P053](context.md#s15-p053) | Zobrazení ξ1 je dáno maticí přechodů: | — |
| [S15-P054](context.md#s15-p054) | obr. 5.3: Činnost systému hromadné obsluhy | ano |
| [S15-P055](context.md#s15-p055) | b) neohraničené | — |
| [S15-P056](context.md#s15-p056) | 5.2.1 Klasifikace prvků systému hromadné obsluhy | ano |
| [S15-P057](context.md#s15-p057) | V případě omezené délky fronty přistupuje další veličina b, která udává počet neobsloužených | — |
| [S15-P058](context.md#s15-p058) | 2) zákona rozložení délky obsluhy | ano |
| [S15-P059](context.md#s15-p059) | možno posunem některé kostky na volný čtverec. V každém ze stavů je možno posunout právě jednu | ano |
| [S15-P060](context.md#s15-p060) | obr. 5.8: Schéma sekvenčního obvodu | ano |
| [S15-P061](context.md#s15-p061) | D) obsahuje všechny posloupnosti nepatřící do A | ano |
| [S15-P062](context.md#s15-p062) | nyní ilustrovat na automatu z předchozího zadání. | ano |
| [S15-P063](context.md#s15-p063) | obr. 5.12: Reprezentace stavovým stromem | ano |
| [S15-P064](context.md#s15-p064) | Posloupnost a1 , . . ., an ∈ X ⋆ budeme zapisovat a1 . . . an . Každou takovou posloupnost | — |
| [S15-P065](context.md#s15-p065) | 5.6 Kritéria pro návrh automatu | ano |
| [S15-P066](context.md#s15-p066) | V automatu na obr. 5.14 jsou stavy q0 , q1 , q2 dosažitelné a stav q3 je nedosažitelný. | ano |
| [S15-P067](context.md#s15-p067) | Tabulka č. 3: Tabulka zadání automatu A | ano |
| [S15-P068](context.md#s15-p068) | Protože již není možno rozklad dále zjemnit a tedy R2 = R1 , je výsledkem rozklad | ano |
| [S15-P069](context.md#s15-p069) | .. | ano |
| [S15-P070](context.md#s15-p070) | 5.10.1 Ověření ekvivalence automatů | ano |
| [S15-P071](context.md#s15-p071) | Tabulka č. 12: Normovaný automat A1 | ano |
| [S15-P072](context.md#s15-p072) | V obou případech jsme dostali stejný normovaný tvar reduktu z čehož vyplývá, že A1 a A2 jsou | — |
| [S15-P073](context.md#s15-p073) | 6 Metody návrhu konečných automatů | ano |
| [S15-P074](context.md#s15-p074) | Tabulka č. 14: Nedeterministický automat A | ano |
| [S15-P075](context.md#s15-p075) | 6.2 Tvorba deterministického automatu | ano |
| [S15-P076](context.md#s15-p076) | obr. 6.4: Stavové diagramy automatu | ano |
| [S15-P077](context.md#s15-p077) | V jednom kroku můžeme vždy pohnout pouze jedním kamenem ležící vedle mezery, což lze | ano |
| [S15-P078](context.md#s15-p078) | Jednotlivé stavy hracího pole je nutno označit. V našem případě si je označíme písmeny A - I | ano |
| [S15-P079](context.md#s15-p079) | Spojením obrázku s možnými stavy a grafu konečného automatu dostaneme výsledné grafické | ano |
| [S15-P080](context.md#s15-p080) | soubor moveDown.m | ano |
| [S15-P081](context.md#s15-p081) | Funkce fsm realizuje vlastní změny hracího pole podle zadaných příkazů. Nejprve je nalezen | ano |
| [S15-P082](context.md#s15-p082) | 6 ' ', 'B', 'D', ' '; | ano |
| [S15-P083](context.md#s15-p083) | 7 Gramatiky | — |
| [S15-P084](context.md#s15-p084) | S ⇒(1) SaBC ⇒(1) SaBCaBC ⇒(2) aBCaBCaBC ⇒(7) aCBaBCaBC ⇒(5) CaBaBCaBC ⇒ | — |
| [S15-P085](context.md#s15-p085) | <číslice> ::= 0 \| 1 \| 2 \| 3 \| 4 \| 5 \| 6 \| 7 \| 8 \| 9 | — |
| [S15-P086](context.md#s15-p086) | L0 ⊇ L1 ⊇ L2 ⊇ L3 , kde symbolem L (pro i = 0, 1, 2, 3) značíme třídu všech jazyků typu i. | ano |
| [S15-P087](context.md#s15-p087) | Automat definovaný na obrázku 7.2 odpovídá této definované regulární gramatice: | ano |
| [S15-P088](context.md#s15-p088) | kde P1 , . . . , Zm jsou opět nově přidané neterminály | — |
| [S15-P089](context.md#s15-p089) | Ke gramatice G | ano |
| [S15-P090](context.md#s15-p090) | Σ = {a, b, c} | ano |
| [S15-P091](context.md#s15-p091) | obr. 7.5: Trojúhelník abc | ano |
| [S15-P092](context.md#s15-p092) | 7.4 Příklady aplikace | ano |
| [S15-P093](context.md#s15-p093) | (a) Příklad babcbabe (b) Příklad acae (c) Příklad acbbabbe | ano |
| [S15-P094](context.md#s15-p094) | obr. 7.12: Objekt popsaný gramatikou | ano |
| [S15-P095](context.md#s15-p095) | obr. 7.13: Gosperova křivka | ano |
| [S15-P096](context.md#s15-p096) | obr. 7.15: Kochova vločka | ano |
| [S15-P097](context.md#s15-p097) | kde symbol je neterminál a výraz se symboly sestává ze sekvence symbolů nebo sekvencí oddělených | — |
| [S15-P098](context.md#s15-p098) | ◦ → přepis | ano |
| [S15-P099](context.md#s15-p099) | (a) posuny pracovního vektoru (b) druhá iterace | ano |
| [S15-P100](context.md#s15-p100) | • Funkce findReplacement() najde v seznamu pravidel přepis pro daný znak | ano |
| [S15-P101](context.md#s15-p101) | iterace. | ano |
| [S15-P102](context.md#s15-p102) | • Vytvořte parser „parserSierpinski.m“ pravidel pro generování Sierpinského trojúhelníku: | ano |
| [S15-P103](context.md#s15-p103) | 8 Prostředky simulace | — |
| [S15-P104](context.md#s15-p104) | obr. 8.1: Matlab graf, vykreslení posloupnosti | ano |
| [S15-P105](context.md#s15-p105) | ROUND(X) zaokrouhlí X směrem k nejbližšímu celému číslu (klasické zaokrouhlování) | — |
| [S15-P106](context.md#s15-p106) | echo on/off Pokud nechceme vypisovat při spouštění M-souboru, co který řádek provádí, | — |
| [S15-P107](context.md#s15-p107) | V případě „save, save filename, save filename variables“ se bude soubor ukládat ve tvaru –mat | — |
| [S15-P108](context.md#s15-p108) | load promene mat | — |
| [S15-P109](context.md#s15-p109) | Levé dělení A\B. Jestliže A je čtvercová matice, je A\B ve výsledku totéž jako inv(A) ∗ B. | ano |
| [S15-P110](context.md#s15-p110) | your system. You can build models by copying blocks from the Library Browser into a model window | ano |
| [S15-P111](context.md#s15-p111) | Using the Simulink Menu Bar to Enter Commands | ano |
| [S15-P112](context.md#s15-p112) | • Adding, deleting, or moving a block | ano |
| [S15-P113](context.md#s15-p113) | • Select Zoom Out from the View menu (or type v) to shrink the view. | ano |
| [S15-P114](context.md#s15-p114) | obr. 8.7: Simulink sine wave Scope 1 | ano |
| [S15-P115](context.md#s15-p115) | how to use blocks to build models of dynamic systems. | ano |
| [S15-P116](context.md#s15-p116) | copy them from the Simulink block library to a model. This is done to avoid unnecessarily cluttering | — |
| [S15-P117](context.md#s15-p117) | To move more than one block, including connecting lines: | — |
| [S15-P118](context.md#s15-p118) | obr. 8.10: Simulink block properties | ano |
| [S15-P119](context.md#s15-p119) | The attributes format string can be any text string that has embedded parameter names. An | ano |
| [S15-P120](context.md#s15-p120) | obr. 8.12: Simulink van der Pol Equation | ano |
| [S15-P121](context.md#s15-p121) | the Simulink Format menu. To set the foreground color of a block or annotation, first select the item. | ano |
| [S15-P122](context.md#s15-p122) | may have different colors if they are driven by sources having different sample times. In this case, the | — |
| [S15-P123](context.md#s15-p123) | obr. 8.14: Simulink connect block 1 | ano |
| [S15-P124](context.md#s15-p124) | Simulink can connect a group of source blocks to a destination block or a source block to a group of | ano |
| [S15-P125](context.md#s15-p125) | obr. 8.20: Simulink connect group destination block 2 | ano |
| [S15-P126](context.md#s15-p126) | obr. 8.23: Simulink drawing line 3 | ano |
| [S15-P127](context.md#s15-p127) | end of the segment and draw another segment. Simulink draws the segments as horizontal and vertical | ano |
| [S15-P128](context.md#s15-p128) | obr. 8.28: Simulink draw line segment 4 | ano |
| [S15-P129](context.md#s15-p129) | Inserting Blocks in a Line | ano |
| [S15-P130](context.md#s15-p130) | • Cleaning up models | ano |
| [S15-P131](context.md#s15-p131) | obr. 8.36: Simulink convert C to F 2 | ano |
| [S15-P132](context.md#s15-p132) | obr. 8.38: Simulink modeling system 2 | ano |
| [S15-P133](context.md#s15-p133) | 9 Řešení typových příkladů | ano |
| [S15-P134](context.md#s15-p134) | Zadání: | — |
| [S15-P135](context.md#s15-p135) | 9.4 Identifikace dat | ano |
| [S15-P136](context.md#s15-p136) | Výsledek: Zero/pole/gain: | — |
| [S15-P137](context.md#s15-p137) | Pro tuto operaci se v Matlabu používá funkce zp2tf „Zero-pole to transfer function“. | — |
| [S15-P138](context.md#s15-p138) | u1 | — |
| [S15-P139](context.md#s15-p139) | Příklad: A = [−2, −1; 1, 0] | — |
| [S15-P140](context.md#s15-p140) | Ts: 0 Vzorkovací čas | — |
| [S15-P141](context.md#s15-p141) | Příklad: Bs = [1, 2] ; | — |
| [S15-P142](context.md#s15-p142) | Output delays (listed by channel): 2 | — |
| [S15-P143](context.md#s15-p143) | Pro získání obrazového přenosu nebo stavového popisu z konstant ζ a ωn nám slouží funkce ord2. | ano |
| [S15-P144](context.md#s15-p144) | Výsledek: R= | ano |
| [S15-P145](context.md#s15-p145) | Příklad: Bs = [1, 2] | ano |
| [S15-P146](context.md#s15-p146) | Příklad: Bs = [1, 2] | ano |
| [S15-P147](context.md#s15-p147) | Výsledek: | ano |
| [S15-P148](context.md#s15-p148) | Při zadávání můžeme napsat za SYS dobu simulace, po kterou se budou vypočítávat hodnoty. | ano |
| [S15-P149](context.md#s15-p149) | 0.3153 0.3200 | — |
| [S15-P150](context.md#s15-p150) | Numericke Vyjadreni = | ano |
| [S15-P151](context.md#s15-p151) | perioda vzorkování, T f – celková doba simulace, T s – vzorkovací čas. Pokud se chceme podívat na | ano |
| [S15-P152](context.md#s15-p152) | Takto bude reagovat soustava na definovaný budící signál. Je vidět, že by chtěla zvětšit doba | ano |
| [S15-P153](context.md#s15-p153) | Numericke Vyjadreni = | — |
| [S15-P154](context.md#s15-p154) | Příklad: Bs = [1, 2] ; | ano |
| [S15-P155](context.md#s15-p155) | 9.23 Způsoby zobrazení hodnot | — |
| [S15-P156](context.md#s15-p156) | Příklad: SYS1 = tf ([12] , [121]); | — |
| [S15-P157](context.md#s15-p157) | Výsledek: příkaz plot | ano |
| [S15-P158](context.md#s15-p158) | 9.24 Zobrazení pomocí spektra | ano |
| [S15-P159](context.md#s15-p159) | Příklad: X(1 : 5) = 0 | ano |
| [S15-P160](context.md#s15-p160) | Zadání je ve tvaru: | ano |
| [S15-P161](context.md#s15-p161) | hodnotu –1, máme zápornou zpětnou vazbu (která je nastavena default), v případě hodnoty +1 | ano |
| [S15-P162](context.md#s15-p162) | 9.27 Bloková algebra | ano |
| [S15-P163](context.md#s15-p163) | a) pro obr. 9.5 SYS = FEEDBACK(SYS1, −SYS2) | ano |
| [S15-P164](context.md#s15-p164) | Výsledek: Tranfer Function: SYS_ZV | ano |
| [S15-P165](context.md#s15-p165) | Úpravou systémů S3 a S5 vyřešíme zpětnou vazbu a vzniká kombinovaný systém A. Úpravou | ano |
| [S15-P166](context.md#s15-p166) | obr. 9.11: Bloková algebra krok 4 | ano |
| [S15-P167](context.md#s15-p167) | D = S1 ∗ S6 | ano |
| [S15-P168](context.md#s15-p168) | obr. 9.16: Bloková algebra krok 9 | ano |
| [S15-P169](context.md#s15-p169) | Zde je popsán jeden konkrétní příklad řešení Blokové Algebry. Pro lepší orientaci je vhodné | — |
| [S15-P170](context.md#s15-p170) | Výsledek: Tranfer Function: | ano |
| [S15-P171](context.md#s15-p171) | 9.31 Specifikace diskrétního přenosu v DSP formátu | ano |
| [S15-P172](context.md#s15-p172) | 9.33 Zadání diskrétního přenosu pomocí funkce SS | — |
| [S15-P173](context.md#s15-p173) | Zadání: SYS = ZPK(N, P, K, Ts) kde Ts ... je vzorkovací čas | — |
| [S15-P174](context.md#s15-p174) | Výsledek: Y= | ano |
| [S15-P175](context.md#s15-p175) | 327.7000 | — |
| [S15-P176](context.md#s15-p176) | Zadání: R = XCORR(X, Y,′ coeff ′ ) | ano |
| [S15-P177](context.md#s15-p177) | Při zadávání můžeme posuzovat pouze dvě proměnné, proto pokud potřebujeme porovnat více signálů, | ano |
| [S15-P178](context.md#s15-p178) | 9.44 Diskrétní identifikace pomocí modelu ARX | — |
| [S15-P179](context.md#s15-p179) | Seznam obrázků | — |
| [S15-P180](context.md#s15-p180) | 4.14 Časový průběh . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 41 | — |
| [S15-P181](context.md#s15-p181) | 5.9 Přechody mezi stavy automatu . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 61 | — |
| [S15-P182](context.md#s15-p182) | 7.10 Příklady telocentrických chromozómů . . . . . . . . . . . . . . . . . . . . . . . . . 94 | — |
| [S15-P183](context.md#s15-p183) | 8.19 Simulink connect group destination block 1 . . . . . . . . . . . . . . . . . . . . . . 125 | — |
| [S15-P184](context.md#s15-p184) | 9.7 Blokové schéma paralelní zapojení . . . . . . . . . . . . . . . . . . . . . . . . . . . 164 | — |
| [S15-P185](context.md#s15-p185) | Seznam tabulek | — |

## Kontrola úplnosti

- 15/15 zdrojů zahrnuto.
- 433 fyzických stran/snímků; všechny mají vlastní sekci.
- 182 stránkových popisů plus společné popisy šablon.
- Textová vrstva obsahuje celkem 437,926 znaků před vložením popisů a metadat.
- Nejde o důkaz znakové a vizuální shody 1:1, ale o kontrolu pokrytí zdrojů.

### Kontrolní součty zdrojů (SHA-256)

| Soubor | SHA-256 |
|---|---|
| `Pozadavky_na_ukonceni.pdf` | `3e7db3aba150387e220efdb7e0bf86546a5d2e1f38601848446069bd9030266c` |
| `cv1_uvod.pdf` | `ed68897895ca6669454cd1cace940b6af3fadd18a25995a28d9f90eae861178d` |
| `simulace_systemu_01.pdf` | `9b956fd9150e4f252abf077005ef6621a1918733a2dcd1c25468b44fe219be83` |
| `simulace_systemu_02.pdf` | `a9012de2a1cdad03d9a9ce66e0f0ef8bdfcc36341b8166c2fd0fd013edc4f530` |
| `simulace_systemu_03.pdf` | `4a8212adcf244c302d561196e5250c7b053a90412d78eaef92b5c77ae8cd1dbc` |
| `simulace_systemu_04.pdf` | `8507e945b0ce23a043c859e378b88d6ce768b4e7c54095575c9244c66e297166` |
| `simulace_systemu_05.pdf` | `6c7d94a524d431d5aa96a80bb2c3b8720d2196006bc981af60d0dcd8e58b2d19` |
| `cv1.pdf` | `36e6de22b12e0795f43932652f6ebe208f14ae1c0cbc4fc09bd5d3336ba09d8d` |
| `cv2_teorie.pdf` | `b76b749381b69d796067e0c38c3e0c800b3f1c8e87861a9f5e1c782664869a54` |
| `cv2.pdf` | `620b1c7ae96e0a30dbd261baa9b5669e1de8b5d01e9e593fa92d411b46f95a42` |
| `cv3_random_generators.pdf` | `fe41c735cc63bde41a51f131f4efc5bbbb67adce7b62efd5a8128bf54742f819` |
| `CV-KA.pdf` | `8a4e3f0cf466033108641e13fc0c9098631b78dbbd42a00e959e52e2df329eb5` |
| `SimulaceAModelovaniReadingWeek.pdf` | `1030be950e85bd5d0737e0de664523bf71d60f652e9737941de2760e794cca54` |
| `AzureDTSimulaceAModelovani.pptx` | `60c2292592a3448145b0188b7ee9e55620828ba14bb316e1a43f9d98981fb4a8` |
| `Skripta.pdf` | `4aa9eefecf42655b955d11e11c4bddba2c24da9e48f31597343ce2727ab2a4f0` |
