# Výsledky experimentů a interpretace (kroky 7–8)

> Všechna čísla pocházejí ze skutečného běhu `python experiments.py` (720 běhů, 2026-12-06; viz [metadata.json](metadata.json), [experiment_stdout.txt](experiment_stdout.txt)). Úplné tabulky generuje skript: [results_tables.md](results_tables.md). Surová data: [runs.csv](runs.csv), agregace: [summary.csv](summary.csv), párové rozdíly: [paired_diff.csv](paired_diff.csv).
> Výsledky platí jen pro fiktivní systém a **navržené, dosud nepotvrzené** modelové parametry (model.md §2), **včetně střídavých obědových pauz** (každý zaměstnanec 30 min, na pracovišti nejvýše jeden současně, od 180. min směny).

## 1 Návrh experimentů

| Skupina | Scénáře | Účel |
|---|---|---|
| Základní provozní scénář | `base_B3K3`: rovnoměrné rozdělení 3/3, 30 obj./h, s pauzami | reference (Z1 §4) |
| Rozdělení při základní zátěži | `base_B1K5` … `base_B5K1` (všech 5 rozdělení N = 6), s pauzami | vliv B/K při stejném N, H a vstupech |
| Rozdělení při zvýšené zátěži | `high_B1K5` … `high_B5K1`, 39 obj./h, s pauzami | opakování vybraných (zde všech) variant; mění se jen λ |
| Srovnání bez pauz | `nobreak_base_*`, `nobreak_high_*` (stejných 10 scénářů bez pauz) | vyčíslení vlivu pauz párovým rozdílem |
| Citlivost | `sens-exponential_{base,high}_B3K3/B4K2`, s pauzami | doby obsluhy exponenciální (stejné střední hodnoty, vyšší variabilita) |

- 30 replikací na scénář, seedy 20261101–20261130. Všechny varianty téhož zatížení (s pauzami i bez nich) mají v replikaci r identické vstupy (párový návrh).
- **Přiměřenost počtu replikací:** polovina 95% IS průměru D je 2,6–5,3 ks (≈ 2 % průměru u rozumných variant). Polovina IS párového rozdílu D mezi 4/2 a 3/3 je ±1,5 ks při 30 obj./h a ±5,3 ks při 39 obj./h. To stačí k rozlišení všech podstatných rozdílů.
- **Ověření základního scénáře:** průměrně 238,4 příchodu za směnu (očekáváno λ·H = 240) a 310,4 při zvýšené zátěži (očekáváno 312). Všechny pauzy se ve všech bězích vyčerpaly uvnitř směny (čas pauz přesně 30·B, resp. 30·K min). Skutečný začátek pauzy se proti plánu zpozdil v průměru o 0,1–1,2 min (dokončení rozpracované objednávky). Vytížení baličů při 3/3 je 0,80 vztaženo ke směně (bez pauz 0,81, nominálně 0,83); vztaženo k dostupnému času 0,86. Bez pauz dává model přesně tytéž výsledky jako původní verze bez pauz (regresní kontrola).

## 2 Výsledky (průměr přes 30 replikací; ± = polovina 95% IS; s pauzami)

### Základní zatížení 30 obj./h (A ≈ 238)

| B/K | D | U | W_B [min] | W_K [min] | Lq_B | Lq_K | max Q_B | max Q_K | ρ_B | ρ_K |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1/5 | 88,7 ± 3,0 | 149,7 | 150,2* | 0,0 | 74,51 | 0,00 | 148,9 | 0,0 | 99 % | 12 % |
| 2/4 | 176,3 ± 4,0 | 62,1 | 62,1* | 0,0 | 30,95 | 0,00 | 62,2 | 1,0 | 98 % | 29 % |
| **3/3** (základní) | 230,8 ± 4,8 | 7,6 | 9,5 | 0,2 | 4,72 | 0,11 | 17,0 | 3,2 | 86 % | 51 % |
| **4/2** | 232,5 ± 5,3 | 5,9 | 1,5 | 4,6 | 0,76 | 2,27 | 8,0 | 11,9 | 65 % | 77 % |
| 5/1 | 148,3 ± 2,7 | 90,1 | 0,4 | 89,9* | 0,18 | 43,90 | 4,7 | 88,0 | 52 % | 98 % |

### Zvýšené zatížení 39 obj./h (A ≈ 310)

| B/K | D | U | W_B [min] | W_K [min] | Lq_B | Lq_K | max Q_B | max Q_K | ρ_B | ρ_K |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1/5 | 89,0 ± 3,1 | 221,4 | 170,7* | 0,0 | 110,23 | 0,00 | 220,3 | 0,0 | 100 % | 12 % |
| 2/4 | 177,9 ± 4,3 | 132,6 | 101,2* | 0,0 | 65,52 | 0,00 | 130,4 | 1,0 | 99 % | 30 % |
| 3/3 | 261,3 ± 4,6 | 49,2 | 36,9 | 0,3 | 24,11 | 0,17 | 49,8 | 3,8 | 98 % | 58 % |
| **4/2** | 283,6 ± 4,6 | 26,8 | 6,9 | 17,5 | 4,46 | 11,27 | 17,3 | 28,6 | 85 % | 94 % |
| 5/1 | 148,9 ± 2,6 | 161,5 | 1,2 | 122,5* | 0,75 | 77,83 | 8,6 | 157,5 | 68 % | 99 % |

W = vážený průměr čekání objednávek, které obsluhu zahájily do H. ρ = vytížení z dostupného pracovního času (bez pauz); vytížení vztažené k celé směně je v [summary.csv](summary.csv) (`rho_*_shift`). \* U přetížené stanice je W **podhodnocené**: desítky objednávek v H stále čekají (cenzorovaná pozorování, např. 1/5 při 30 obj./h v průměru 148 objednávek v Q_B) a do průměru nevstupují. Ani tak ale přetížené varianty v porovnání neobstojí.

Grafy: [fig_completed.png](fig_completed.png), [fig_waiting.png](fig_waiting.png), [fig_queue.png](fig_queue.png), [fig_utilization.png](fig_utilization.png), [fig_unfinished.png](fig_unfinished.png), [fig_breaks_effect.png](fig_breaks_effect.png), ilustrační průběh front s vyznačenými pauzami [fig_queue_trace.png](fig_queue_trace.png) (jediný běh, není reprezentativní).

## 3 Interpretace

### Kapacitní omezení

- **1/5 a 2/4:** úzkým hrdlem je balení. Baliči jsou vytíženi na 98–100 %, fronta Q_B roste po celou směnu a téměř všechny nedokončené objednávky čekají před balením. Kontroloři jsou vytíženi jen na 12–30 %. Vysoké vytížení je zde skutečným kapacitním problémem, protože ho provází rostoucí fronta a velké U.
- **5/1:** úzkým hrdlem je jediný kontrolor (ρ_K ≈ 98 %, Q_K až ≈ 88 při 30 obj./h). Během jeho pauzy se kontrola na 30 min úplně zastaví. Baliči zabalí téměř vše, ale objednávky „uvíznou“ před kontrolou: v čase H jich tam čeká v průměru 86.
- **3/3 při 39 obj./h:** úzkým hrdlem je balení (nominální kapacita 36 obj./h < 39, během pauzy baliče jen 24 obj./h; ρ_B ≈ 98 %, U ≈ 49, z toho ≈ 44 ve frontě Q_B).
- **4/2 při 39 obj./h:** obě stanice stíhají, ale kontrola pracuje těsně u limitu (ρ_K ≈ 94 %, nominální kapacita 40 obj./h). Během dvou po sobě jdoucích pauz kontrolorů (≈ 11:00–12:00) zbývá jediný kontrolor s kapacitou 20 obj./h. Fronta Q_K proto v poledne naroste (průměrné maximum 28,6) a do konce směny se nestihne odbavit, protože rezerva kontroly je jen ≈ 1 obj./h. Z 26,8 nedokončených objednávek jich v H čeká před kontrolou 19,0.

### Provozní kompromis: přesun jednoho pracovníka z kontroly na balení (3/3 → 4/2)

Párové rozdíly 4/2 − 3/3 (stejné vstupy, s pauzami, 95% IS):

| Zátěž | D | W_B [min] | W_K [min] | Lq_B | Lq_K |
|---|---|---|---|---|---|
| 30 obj./h | **+1,7 [0,2; 3,2]**, významné, ale malé (+0,7 %) | −7,9 [−10,2; −5,6] | +4,3 [3,3; 5,4] | −3,96 [−5,11; −2,81] | +2,16 [1,60; 2,71] |
| 39 obj./h | **+22,4 [17,0; 27,7]** (+8,6 %) | −30,4 [−34,7; −26,1] | +17,3 [14,3; 20,3] | −19,64 [−22,38; −16,90] | +11,09 [9,07; 13,12] |

W jsou zde rozdíly průměrů jednotlivých běhů (`W_*_mean`), proto se mírně liší od rozdílů vážených průměrů v tabulkách výše.

Přesun pracovníka **zkrátí frontu před balením a prodlouží frontu před kontrolou**, přesně jak předjímá Z1 §5. Při 30 obj./h obě varianty příchody stíhají a D se liší jen o ≈ 1,7 objednávky; rozdíl je díky párovému návrhu statisticky významný, provozně je ale zanedbatelný. Podstatnější je rozložení čekání: celkové čekání klesne z 9,8 na 6,2 min a průměrné maximum Q_B klesne ze 17,0 na 8,0, zatímco maximum Q_K vzroste z 3,2 na 11,9. Při 39 obj./h odstraní přesun úzké hrdlo balení, a to převáží prodloužení fronty před kontrolou. Dokončí se o ≈ 22 objednávek více a nedokončené klesnou z ≈ 49 na ≈ 27.

Další přesun (4/2 → 5/1) už zhorší všechno: jediný kontrolor nestačí (kapacita 20 obj./h, během pauzy 0), D klesne o ≈ 84 při 30 obj./h a o ≈ 135 při 39 obj./h.

### Vliv střídavých obědových pauz

Párové rozdíly „s pauzami − bez pauz“ (stejné rozdělení, stejné vstupy, 95% IS), viz [fig_breaks_effect.png](fig_breaks_effect.png):

| Scénář | D | W_B [min] | W_K [min] | Lq_B | Lq_K |
|---|---|---|---|---|---|
| 3/3, 30 obj./h | −1,1 [−2,2; −0,1] | +5,2 | +0,1 | +2,57 | +0,03 |
| 4/2, 30 obj./h | −0,0 [−0,1; 0,0], nevýznamné | +0,8 | +2,6 | +0,40 | +1,31 |
| 3/3, 39 obj./h | **−16,3 [−18,1; −14,5]** | +13,8 | +0,1 | +8,84 | +0,02 |
| 4/2, 39 obj./h | **−11,3 [−13,8; −8,8]** | +4,2 | +8,7 | +2,72 | +5,47 |

U přetížených rozdělení pauzy sníží D o 6 (1/5), 12 (2/4) a 9–10 (5/1) objednávek, protože ubírají čas právě úzkému hrdlu.

- Pauza ubere pracovišti na 30 min jednoho pracovníka. Fronta naroste hlavně na pracovišti, které je už tak úzkým hrdlem: u 3/3 před balením, u 4/2 před kontrolou.
- **Při základní zátěži** systém výpadek kapacity dožene: u 4/2 se D nezmění vůbec, jen se dočasně prodlouží fronta před kontrolou; u 3/3 klesne D o ≈ 1 objednávku.
- **Při zvýšené zátěži** se ztráta kapacity projeví přímo v D (−16 u 3/3, −11 u 4/2), protože žádná stanice nemá rezervu na dohnání skluzu.
- Díky pauzám se rozdíl mezi 4/2 a 3/3 při základní zátěži zvětšil z nevýznamných +0,6 na významných +1,7 a při zvýšené zátěži z +17,4 na +22,4: pauzy postihují 3/3 víc, protože u 3/3 snižují kapacitu úzkého hrdla balení pod úroveň poptávky.
- **Pořadí variant se nezměnilo:** 4/2 je doporučená varianta s pauzami i bez nich.

### Vliv zvýšené intenzity (stejné rozdělení, +30 % objednávek)

- 4/2: D +51,2 [46,8; 55,5], U +20,9, W_K +13,0 min. Systém přírůstek většinou zpracuje, skluz se hromadí před kontrolou.
- 3/3: D +30,5 [25,0; 35,9], U +41,6, W_B +27,8 min. Přírůstek se z větší části hromadí ve frontě před balením.
- Optimum základní zátěže se tedy nepřenáší automaticky: při 30 obj./h jsou 3/3 a 4/2 v D téměř shodné, při 39 obj./h je 4/2 jednoznačně lepší.

### Citlivost na tvar rozdělení dob obsluhy

Při exponenciálních dobách obsluhy (variační koeficient 1, stejné střední hodnoty, s pauzami) zůstává 4/2 lepší než 3/3. Při 30 obj./h je rozdíl D +4,9 [1,8; 8,1], při 39 obj./h +26,3 [19,6; 33,1]. Čekání a fronty jsou u obou variant delší než v hlavním experimentu. Doporučení tedy není citlivé na tuto změnu předpokladu.

## 4 Doporučení (podle předem stanoveného pravidla, model.md §2.2)

| Zátěž | Nejvyšší D | Srovnatelné v D (párový test) | Součet čekání W_B + W_K | **Doporučeno** |
|---|---|---|---|---|
| 30 obj./h | 4/2 | jen 4/2 (bez pauz: 3/3 i 4/2) | 4/2: 6,2 min (3/3: 9,8 min) | **4/2** |
| 39 obj./h | 4/2 | jen 4/2 | 4/2: 24,4 min | **4/2** |

(Zdroj: [recommendation.json](recommendation.json); bez pauz vychází rovněž 4/2 při obou zátěžích.)

**Doporučené rozdělení: 4 baliči a 2 kontroloři, jako společná varianta pro základní i zvýšené zatížení.**

- Při základní zátěži dokončí 4/2 statisticky významně, ale jen nepatrně více objednávek než 3/3 (+1,7, tj. 0,7 %). Prakticky jsou obě varianty v D rovnocenné a pro 4/2 mluví hlavně kratší celkové čekání a kratší fronta před balením.
- Při zvýšené zátěži je 4/2 nejlepší ze všech testovaných rozdělení N = 6 ve všech hlavních ukazatelích kromě čekání na kontrolu, které se prodlouží na ≈ 17,5 min.
- Společná varianta 4/2 navíc nevyžaduje přeskupovat personál při změně poptávky.
- „Nejlepší“ zde znamená nejlepší z 5 testovaných rozdělení při N = 6 podle uvedeného pravidla, nejde o obecné optimum.

**Organizace pauz (neověřeno simulací):** u 4/2 jsou během pauz kontrolorů úzkým hrdlem právě dva kontroloři. Model ukazuje, že tehdy vzniká největší fronta. Námětem je zastoupit kontrolora po dobu pauzy jedním z baličů (balení má u 4/2 rezervu, ρ_B ≈ 65–85 %), nebo dát kontrolorům pauzu v době nejnižšího přísunu objednávek. Ověření by vyžadovalo rozšíření modelu (přesun pracovníka mezi stanicemi, nekonstantní λ).

**Limit doporučení:** při 39 obj./h pracuje kontrola s vytížením ≈ 94 % a v H zůstává v průměru ≈ 27 nedokončených objednávek, většinou před kontrolou. Při dalším růstu poptávky (nad nominální kapacitu ≈ 40 obj./h pro K = 2, resp. 36 obj./h pro B = 3) **žádné rozdělení N = 6 nestačí**. Přesun pracovníka pak jen přesune úzké hrdlo z jedné stanice na druhou. Námět na další zlepšení (**neověřený simulací**): sedmý zaměstnanec nebo pružný pracovník, který ve špičce a během pauz pomáhá na pracovišti s delší frontou.

## 5 Omezení

- Hodnoty parametrů jsou modelové předpoklady, nejde o měření. Empirická validace vůči reálnému e-shopu nebyla možná. Ověřena byla jen konzistence se zadáním a teoretickými očekáváními.
- Jedna směna s prázdným startem (přechodový režim), konstantní λ (žádná polední špička ani útlum), homogenní pracovníci, FIFO, pevný plán pauz (jedna 30min pauza na osobu, žádné další přestávky), žádné poruchy ani chyby kontroly.
- Výsledky závisí na plánu pauz: jiné okno nebo délka pauz by mohly velikost jejich vlivu změnit; doporučení 4/2 obstálo s pauzami i bez nich.
- Doporučení nezohledňuje náklady ani kvalifikaci pracovníků.
- Čekání u přetížených variant je kvůli cenzorování podhodnocené (viz \*).
