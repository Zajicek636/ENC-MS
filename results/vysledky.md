# Výsledky experimentů a interpretace (kroky 7–8)

> Všechna čísla pocházejí ze skutečného běhu `python experiments.py` (420 běhů, 2026-12-06; viz [metadata.json](metadata.json), [experiment_stdout.txt](experiment_stdout.txt)). Úplné tabulky generuje skript: [results_tables.md](results_tables.md). Surová data: [runs.csv](runs.csv), agregace: [summary.csv](summary.csv), párové rozdíly: [paired_diff.csv](paired_diff.csv).
> Výsledky platí jen pro fiktivní systém a **navržené, dosud nepotvrzené** modelové parametry (model.md §2).

## 1 Návrh experimentů

| Skupina | Scénáře | Účel |
|---|---|---|
| Základní provozní scénář | `base_B3K3`: rovnoměrné rozdělení 3/3, 30 obj./h | reference (Z1 §4) |
| Rozdělení při základní zátěži | `base_B1K5` … `base_B5K1` (všech 5 rozdělení N = 6) | vliv B/K při stejném N, H a vstupech |
| Rozdělení při zvýšené zátěži | `high_B1K5` … `high_B5K1`, 39 obj./h | opakování vybraných (zde všech) variant; mění se jen λ |
| Citlivost | `sens-exponential_{base,high}_B3K3/B4K2` | doby obsluhy exponenciální (stejné střední hodnoty, vyšší variabilita) |

- 30 replikací na scénář, seedy 20261101–20261130. Všechny varianty téhož zatížení mají v replikaci r identické vstupy (párový návrh).
- **Přiměřenost počtu replikací:** polovina 95% IS průměru D je 2,8–5,4 ks (≈ 2 % průměru u rozumných variant). Polovina IS párového rozdílu D mezi 4/2 a 3/3 je ±0,9 ks při 30 obj./h a ±5,2 ks při 39 obj./h. To stačí k rozlišení všech podstatných rozdílů, nejistota zbývá jen u dvojice 3/3 vs. 4/2 při základní zátěži, kde je skutečný rozdíl D malý.
- **Ověření základního scénáře:** průměrně 238,4 příchodu za směnu (očekáváno λ·H = 240) a 310,4 při zvýšené zátěži (očekáváno 312). Vytížení baličů při 3/3 je 0,81 proti nominálním 0,83; nižší hodnota odpovídá prázdnému startu. Při 4/2 je vytížení kontrolorů 0,72 proti nominálním 0,75. Chování přetížených variant (rostoucí fronta jen u přetížené stanice) odpovídá kapacitnímu odhadu v model.md §2.

## 2 Výsledky (průměr přes 30 replikací; ± = polovina 95% IS)

### Základní zatížení 30 obj./h (A ≈ 238)

| B/K | D | U | W_B [min] | W_K [min] | Lq_B | Lq_K | max Q_B | max Q_K | ρ_B | ρ_K |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1/5 | 94,7 ± 3,0 | 143,7 | 141,1* | 0,0 | 70,93 | 0,00 | 142,5 | 0,0 | 99 % | 12 % |
| 2/4 | 188,1 ± 4,3 | 50,3 | 47,9* | 0,0 | 24,24 | 0,00 | 50,3 | 0,6 | 98 % | 29 % |
| **3/3** (základní) | 231,9 ± 5,1 | 6,5 | 4,3 | 0,2 | 2,15 | 0,08 | 10,9 | 3,1 | 81 % | 48 % |
| **4/2** | 232,5 ± 5,4 | 5,9 | 0,7 | 1,9 | 0,36 | 0,96 | 5,8 | 7,5 | 61 % | 72 % |
| 5/1 | 157,8 ± 2,9 | 80,6 | 0,2 | 76,5* | 0,09 | 38,02 | 3,7 | 78,3 | 49 % | 98 % |

### Zvýšené zatížení 39 obj./h (A ≈ 310)

| B/K | D | U | W_B [min] | W_K [min] | Lq_B | Lq_K | max Q_B | max Q_K | ρ_B | ρ_K |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1/5 | 94,9 ± 3,0 | 215,5 | 162,9* | 0,0 | 106,65 | 0,00 | 214,3 | 0,0 | 100 % | 12 % |
| 2/4 | 189,5 ± 4,5 | 120,9 | 89,4* | 0,0 | 58,68 | 0,00 | 118,9 | 0,6 | 99 % | 30 % |
| 3/3 | 277,5 ± 4,8 | 32,9 | 23,1 | 0,3 | 15,27 | 0,15 | 33,8 | 3,7 | 97 % | 57 % |
| **4/2** | 294,9 ± 5,0 | 15,5 | 2,7 | 9,0 | 1,74 | 5,80 | 10,9 | 17,7 | 79 % | 92 % |
| 5/1 | 158,6 ± 2,8 | 151,8 | 0,6 | 111,6* | 0,36 | 72,25 | 6,6 | 147,9 | 64 % | 99 % |

W = vážený průměr čekání objednávek, které obsluhu zahájily do H. \* U přetížené stanice je W **podhodnocené**: desítky objednávek v H stále čekají (cenzorovaná pozorování, např. 1/5 při 30 obj./h v průměru 142 objednávek v Q_B) a do průměru nevstupují. Ani tak ale přetížené varianty v porovnání neobstojí.

Grafy: [fig_completed.png](fig_completed.png), [fig_waiting.png](fig_waiting.png), [fig_queue.png](fig_queue.png), [fig_utilization.png](fig_utilization.png), [fig_unfinished.png](fig_unfinished.png), ilustrační průběh front [fig_queue_trace.png](fig_queue_trace.png) (jediný běh, není reprezentativní).

## 3 Interpretace

### Kapacitní omezení

- **1/5 a 2/4:** úzkým hrdlem je balení. Baliči jsou vytíženi na 98–100 %, fronta Q_B roste po celou směnu a téměř všechny nedokončené objednávky čekají před balením. Kontroloři jsou vytíženi jen na 12–30 %. Vysoké vytížení je zde skutečným kapacitním problémem, protože ho provází rostoucí fronta a velké U.
- **5/1:** úzkým hrdlem je jediný kontrolor (ρ_K ≈ 98 %, Q_K až ≈ 78 při 30 obj./h). Baliči zabalí téměř vše, ale objednávky „uvíznou“ před kontrolou: v čase H jich tam čeká v průměru 76,9.
- **3/3 při 39 obj./h:** úzkým hrdlem je balení (nominální kapacita 36 obj./h < 39, ρ_B ≈ 97 %, U ≈ 33, z toho ≈ 28 ve frontě Q_B).
- **4/2 při 39 obj./h:** obě stanice stíhají, ale kontrola pracuje těsně u limitu (ρ_K ≈ 92 %, nominální kapacita 40 obj./h). Fronta Q_K je delší a kolísavější (průměrné maximum 17,7).

### Provozní kompromis: přesun jednoho pracovníka z kontroly na balení (3/3 → 4/2)

Párové rozdíly 4/2 − 3/3 (stejné vstupy, 95% IS):

| Zátěž | D | W_B [min] | W_K [min] | Lq_B | Lq_K |
|---|---|---|---|---|---|
| 30 obj./h | +0,6 [−0,3; 1,5], nevýznamné | −3,6 [−4,7; −2,4] | +1,8 [1,5; 2,0] | −1,79 | +0,88 |
| 39 obj./h | **+17,4 [12,2; 22,6]** (+6,3 %) | −20,7 [−25,1; −16,3] | +8,7 [6,7; 10,7] | −13,53 | +5,65 |

Hodnoty Lq jsou rozdíly průměrů ze summary.csv, jejich IS jsou v paired_diff.csv.

Přesun pracovníka **zkrátí frontu před balením a prodlouží frontu před kontrolou**, přesně jak předjímá Z1 §5. Při 30 obj./h se tím počet dokončených objednávek prakticky nezmění, protože obě varianty stíhají příchody. Změní se jen rozložení čekání: celkové čekání klesne z 4,5 na 2,7 min a hlavně zmizí delší fronty před balením (průměrné maximum Q_B 10,9 → 5,8). Při 39 obj./h odstraní přesun úzké hrdlo balení, a to převáží prodloužení fronty před kontrolou. Dokončí se o ≈ 17 objednávek více a nedokončené klesnou z ≈ 33 na ≈ 16.

Další přesun (4/2 → 5/1) už zhorší všechno: jediný kontrolor nestačí (kapacita 20 obj./h), D klesne o ≈ 75 při 30 obj./h a o ≈ 136 při 39 obj./h.

### Vliv zvýšené intenzity (stejné rozdělení, +30 % objednávek)

- 4/2: D +62,4 [59,6; 65,3], U +9,6, W_K +7,0 min. Systém přírůstek většinou zpracuje.
- 3/3: D +45,6 [40,1; 51,1], U +26,4, W_B +19,1 min. Přírůstek se zčásti hromadí ve frontě před balením.
- Optimum základní zátěže se tedy nepřenáší automaticky: při 30 obj./h jsou 3/3 a 4/2 srovnatelné v D, při 39 obj./h je 4/2 jednoznačně lepší.

### Citlivost na tvar rozdělení dob obsluhy

Při exponenciálních dobách obsluhy (variační koeficient 1, stejné střední hodnoty) zůstává 4/2 lepší než 3/3. Při 30 obj./h je rozdíl D +3,0 [0,6; 5,5], což je zde dokonce významné. Při 39 obj./h je rozdíl D +19,9 [13,6; 26,2]. Čekání a fronty jsou u obou variant delší než v hlavním experimentu. Doporučení tedy není citlivé na tuto změnu předpokladu.

## 4 Doporučení (podle předem stanoveného pravidla, model.md §2.2)

| Zátěž | Nejvyšší D | Srovnatelné v D (párový test) | Součet čekání W_B + W_K | **Doporučeno** |
|---|---|---|---|---|
| 30 obj./h | 4/2 | 3/3, 4/2 | 3/3: 4,5 min; 4/2: 2,7 min | **4/2** |
| 39 obj./h | 4/2 | jen 4/2 | 4/2: 11,6 min | **4/2** |

(Zdroj: [recommendation.json](recommendation.json).)

**Doporučené rozdělení: 4 baliči a 2 kontroloři, jako společná varianta pro základní i zvýšené zatížení.**

- Při základní zátěži je 4/2 v počtu dokončených objednávek srovnatelné s rovnoměrným 3/3. Rozdíl je statisticky nevýznamný, takže **nelze tvrdit, že 4/2 dokončí více**. Rozhoduje kratší celkové čekání a kratší špičkové fronty.
- Při zvýšené zátěži je 4/2 nejlepší ze všech testovaných rozdělení N = 6 ve všech hlavních ukazatelích kromě čekání na kontrolu, které se prodlouží na ≈ 9 min.
- Společná varianta 4/2 navíc nevyžaduje přeskupovat personál při změně poptávky.
- „Nejlepší“ zde znamená nejlepší z 5 testovaných rozdělení při N = 6 podle uvedeného pravidla, nejde o obecné optimum.

**Limit doporučení:** při 39 obj./h pracuje kontrola s vytížením ≈ 92 % a v H zůstává v průměru ≈ 16 nedokončených objednávek. Při dalším růstu poptávky (nad nominální kapacitu ≈ 40 obj./h pro K = 2, resp. 36 obj./h pro B = 3) **žádné rozdělení N = 6 nestačí**. Přesun pracovníka pak jen přesune úzké hrdlo z jedné stanice na druhou. Námět na další zlepšení (**neověřený simulací**): sedmý zaměstnanec nebo pružný pracovník, který ve špičce pomáhá na pracovišti s delší frontou. Ověření by vyžadovalo rozšíření modelu.

## 5 Omezení

- Hodnoty parametrů jsou modelové předpoklady, nejde o měření. Empirická validace vůči reálnému e-shopu nebyla možná. Ověřena byla jen konzistence se zadáním a teoretickými očekáváními.
- Jedna směna s prázdným startem (přechodový režim), konstantní λ, homogenní pracovníci, FIFO, žádné přestávky, poruchy ani chyby kontroly.
- Doporučení nezohledňuje náklady ani kvalifikaci pracovníků.
- Čekání u přetížených variant je kvůli cenzorování podhodnocené (viz \*).
