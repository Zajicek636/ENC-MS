# Model systému: Balení objednávek malého e-shopu

Tento dokument pokrývá kroky 1–5 realizačního plánu: abstraktní model, parametry, formální Petriho síť, vazbu na implementaci a definice metrik.
Zdroje se uvádějí ve tvaru `soubor, fyzická strana, ID sekce v context.md`. **Z1** = `MS_zadani_baleni_objednavek_PEF_MENDELU.pdf`, s. 1. **Z2** = `Požadavky na projekt [ENC-MS].pdf`, s. 1.

---

## 1 Abstraktní model a vymezení SHO

**Zdroje:** Z1 §1–2; Z2; `cv1_uvod.pdf`, s. 10, S02-P010 (realita → znalosti → abstraktní model → simulační model); `simulace_systemu_01.pdf`, s. 9–10, S03-P009–P010 (fiktivní systém, fáze simulace); `Skripta.pdf`, s. 20–22, S15-P020–P022 (systém, okolí, událost); s. 29–30, S15-P029–P030 (diskrétní a stochastické systémy); s. 53–58, S15-P053–P058 a `simulace_systemu_05.pdf`, s. 3–20, S07 (SHO).

### 1.1 Systém, okolí a hranice

Systém je fiktivní expediční provoz malého e-shopu. Fiktivní systém je podle S03-P009 přípustným objektem simulace. Podle Z2 může být modelovaný systém i vymyšlený.

| Pojem (Skripta s. 20–22) | V tomto modelu |
|---|---|
| Univerzum U (prvky) | zdroj objednávek, fronta před balením, balicí pracoviště (B paralelních linek = baličů), fronta před kontrolou, kontrolní pracoviště (K linek = kontrolorů), výstup hotových zásilek |
| Vazby R | zdroj → fronta Q_B → balení → fronta Q_K → kontrola → výstup (sériové řazení dvou uzlů obsluhy, S07-P009) |
| Okolí u0 | zákazníci e-shopu, kteří vytvářejí objednávky (vstupní proud), a expedice/dopravce, kteří přebírají hotové zásilky (výstupní proud) |
| Hranice | začíná vznikem objednávky a končí dokončením kontroly (Z1 §2) |
| Vstupy (podněty z okolí) | okamžiky vzniku objednávek; parametry: λ, rozdělení dob balení a kontroly, B, K, N, H, plán pauz |
| Stavové veličiny | počet objednávek v Q_B, S_B, Q_K, S_K a D, počet volných baličů R_B a kontrolorů R_K, počet pracovníků na pauze Pz_B, Pz_K a dosud nevybraných pauz Pc_B, Pc_K, simulační čas |
| Výstupy (reakce) | dokončené objednávky, délky front a doby čekání, vytížení, nedokončené objednávky v H |
| Události (S15-P021) | vznik objednávky; zahájení balení; dokončení balení; zahájení kontroly; dokončení kontroly; začátek a konec pauzy pracovníka (zvlášť pro balení a kontrolu) |

### 1.2 Tok objednávky

```text
 okolí ──► [vznik objednávky] ──► fronta Q_B ──► BALENÍ (B baličů) ──► fronta Q_K ──► KONTROLA (K kontrolorů) ──► hotová zásilka ──► okolí
                                     FIFO           paralelní linky        FIFO          paralelní linky
```

Obě stanice mají vlastní omezenou paralelní kapacitu. Zaměstnanec obsluhuje vždy jednu objednávku a po dokončení operace se uvolní (Z1 §2). Balič se uvolní hned po zabalení, tedy nečeká s objednávkou na kontrolora.

**Střídavé obědové pauzy (doplněno na žádost zadavatele, MODELOVÝ PŘEDPOKLAD – návrh):** každý zaměstnanec má během směny jednu pauzu 30 min. Na každém pracovišti chodí pracovníci na pauzu postupně, nejvýše jeden současně; i-tá pauza pracoviště je plánována na 180 + 30·i min (při začátku směny v 8:00 přibližně od 11:00). Pauza nepřeruší rozpracovanou objednávku: pokud jsou v plánovaném okamžiku všichni pracovníci stanice obsazení, začne pauza, jakmile se první z nich uvolní, a má přednost před čekajícími objednávkami. Další pauza téhož pracoviště začne nejdříve po skončení předchozí. Objednávky během pauz dál přicházejí a délka směny se nemění. Během pauzy má tedy stanice o jednoho pracovníka méně; při K = 2 zůstává na kontrole po dobu 60 min jediný kontrolor, při K = 1 se kontrola na 30 min úplně zastaví.

### 1.3 Transakce, zdroje, události a čas

- **Transakce** je objednávka, tedy požadavek na obsluhu (S15-P053, S15-P030). **Obslužný zdroj** je zaměstnanec, tedy linka uzlu obsluhy.
- Změny stavu jsou **diskrétní události**. Simulační čas nabývá reálných hodnot (minuty jako desetinná čísla), ale stav se mění jen skokově v okamžicích událostí. Proto jde o diskrétní systém (S15-P030, 3.5.3).
- Příchody i doby obsluhy jsou náhodné veličiny, takže systém je **stochastický** (S15-P030, 3.5.5; S07-P010).

### 1.4 Klasifikace SHO (podle skutečně zvolených parametrů, viz kap. 2)

| Kritérium (S15-P054–P055) | Zařazení |
|---|---|
| Vstupní proud | neomezený, stochastický, stejnorodý, jednotlivé příchody, konstantní intenzita λ (stacionární a ordinární proud, S15-P057) |
| Fronty | neohraničené, neomezená doba zdržení, FIFO; bez odmítání a bez opuštění fronty |
| Síť SHO | sériové řazení dvou uzlů obsluhy |
| Obsluha | stochastická, konstantní intenzita na lince; počet dostupných linek se dočasně snižuje o 1 během plánovaných pauz |

Kendallův zápis X/Y/n (S15-P057–P058) se uvádí **pro každou stanici zvlášť**, celý tandem není jediný uzel:

- **Balení: M/E₂/B**, protože příchody tvoří Poissonův proces (exponenciální intervaly) a doba balení má Erlangovo rozdělení s k = 2.
- **Kontrola: G/E₃/K**, protože vstupem kontroly jsou odchody z balení. Ty obecně netvoří Poissonův proces (doba balení není exponenciální a jde o B paralelních linek), proto se pro příchody uvádí obecné G. Doba kontroly má rozdělení Erlang s k = 3.
- Kvůli pauzám počet linek během směny dočasně klesá (B → B − 1, K → K − 1). Kendallův zápis udává nominální počet linek.
- Model navíc pracuje s konečnou směnou a prázdným startem (přechodový režim). Analytické vzorce pro ustálený stav proto nejsou přímou náhradou simulace.

### 1.5 Co se nemodeluje (výslovné předpoklady)

- Sklad, doprava a reklamace jsou mimo model (Z1 §2).
- Zjednodušující předpoklady (vlastní návrh, nejde o požadavky): žádné odmítání ani opuštění objednávky, žádné přepracování po neúspěšné kontrole, žádné poruchy, priority objednávek, jiné přestávky než jedna obědová pauza ani přesun zaměstnanců během směny (zaměstnanec na pauze není nahrazen), všichni zaměstnanci téže stanice jsou stejně výkonní a rozdělení B/K je po celou směnu pevné.

---

## 2 Parametry, předpoklady a experimentální rozhodnutí

**Zdroje:** Z1 §2 a §4; S07-P012–P013 a S15-P056 (rozdělení intervalů mezi příchody, Erlangovo rozdělení); `cv3_random_generators.pdf`, s. 2, 5, 9–15, S11-P002, P005, P009–P014 (seed, rozdělení, Poisson vs. exponenciální); S15-P173–P175 (střední hodnota, směrodatná odchylka).

Z1 konkrétní hodnoty záměrně nestanovuje. **Všechny hodnoty v tabulce jsou MODELOVÝ PŘEDPOKLAD – návrh**, nejde o údaje z reálného e-shopu. Konfigurace je v [config.toml](config.toml).

| Parametr | Symbol | Jednotka | Hodnota / rozdělení | Původ | Zdůvodnění | Stav |
|---|---|---|---|---|---|---|
| Jednotka času | – | min | minuta | návrh | přirozené měřítko pro operace trvající jednotky minut | návrh, čeká na potvrzení |
| Délka směny | H | min | 480 | návrh | jedna osmihodinová směna | návrh |
| Celkový počet zaměstnanců | N | osoby | 6 | návrh | umožní 5 rozdělení (1/5 … 5/1) a zároveň vytváří kapacitní napětí | návrh |
| Baliči / kontroloři | B, K | osoby | B + K = 6, B ≥ 1, K ≥ 1, všechna celočíselná rozdělení | Z1 §4 (minimum jednoho na stanici), výčet je návrh | úplný výčet je výpočetně levný | návrh |
| Základní intenzita | λ_base | obj./h | 30 (0,5 obj./min) | návrh | průměrně jedna objednávka za 2 min | návrh |
| Zvýšená intenzita | λ_high | obj./h | 39 (0,65 obj./min), +30 % | návrh | výrazné zvýšení, které zatíží obě rozumná rozdělení | návrh |
| Časy mezi příchody | – | min | Exp se střední hodnotou 1/λ (Poissonův proces); první objednávka po prvním intervalu od t = 0 | návrh dle S11-P013–P014, S07-P012 | nezávislé objednávky mnoha zákazníků; počet příchodů za interval má Poissonovo rozdělení, intervaly mezi nimi exponenciální | návrh |
| Doba balení | – | min | Erlang k = 2, E = 5 min (gama, tvar 2, měřítko 2,5) | návrh dle S07-P013 | vždy kladná, pravostranně zešikmená, variační koeficient 0,71 (objednávky se liší velikostí) | návrh |
| Doba kontroly | – | min | Erlang k = 3, E = 3 min (gama, tvar 3, měřítko 1) | návrh | kratší a standardizovanější úkon, variační koeficient 0,58 | návrh |
| Obědové pauzy | – | min | 1 pauza 30 min na zaměstnance; na každém pracovišti postupně, nejvýše 1 současně; i-tá pauza plánována na 180 + 30·i; nepřerušuje obsluhu, má přednost před čekajícími objednávkami | návrh (doplněno na žádost zadavatele) | realističtější směna; střídání udrží obě stanice v provozu (kromě K = 1 nebo B = 1) | návrh |
| Srovnání bez pauz | – | – | stejné scénáře i seedy bez pauz (skupina `nobreak`) | návrh | vyčíslení vlivu pauz párovým rozdílem | návrh |
| Počáteční stav | M0 | – | prázdný systém, všichni zaměstnanci volní | návrh dle zadání kroku 2 | jednoduchý a reprodukovatelný začátek směny | návrh |
| Řazení a kapacita front | – | – | FIFO, bez kapacitního omezení | návrh, nejde o výslovnou hodnotu Z1 | Z1 odmítání nezmiňuje | návrh |
| Horizont | – | – | příchody v [0, H); objednávka je dokončená, pokud kontrola skončí v čase ≤ H; doběh po H se vykazuje zvlášť | návrh | jednoznačné hranice, testováno | návrh |
| Replikace | R | – | 30 nezávislých replikací na scénář | návrh | 95% IS průměru D má polovinu šířky ≈ 2 % průměru; párové rozdíly jsou rozlišitelné (viz výsledky) | návrh |
| Seedy | – | – | seed replikace r = 20261101 + r; tři oddělené proudy (příchody, balení, kontrola) přes `numpy.random.SeedSequence.spawn` | návrh dle S11-P005 | reprodukovatelnost a párové srovnání | návrh |
| Rozhodovací pravidlo | – | – | viz 2.2 | návrh | stanoveno před vyhodnocením | návrh (jednou opraveno, viz [decisions.md](decisions.md)) |

**Hrubá kontrola kapacit (nominální kapacita, homogenní pracovníci):** balení zvládne B / 5 min⁻¹ = 12·B obj./h, kontrola K / 3 min⁻¹ = 20·K obj./h.

| B/K | kapacita balení [obj./h] | kapacita kontroly [obj./h] | vůči 30 obj./h | vůči 39 obj./h |
|---|---:|---:|---|---|
| 1/5 | 12 | 100 | balení přetíženo | balení přetíženo |
| 2/4 | 24 | 80 | balení přetíženo | balení přetíženo |
| 3/3 | 36 | 60 | obě stačí (ρ_B ≈ 0,83) | balení přetíženo (kapacita = 92 % poptávky) |
| 4/2 | 48 | 40 | obě stačí (ρ_K ≈ 0,75) | kontrola těsně stačí (ρ_K ≈ 0,975) |
| 5/1 | 60 | 20 | kontrola přetížena | kontrola přetížena |

Pauzy snižují dostupnou kapacitu o 30 min na zaměstnance, tj. o 6,25 % směny; lokálně kolem poledne ale ubírají jednu celou linku (u 4/2 polovinu kontroly). Tento odhad slouží jen jako očekávání pro ověření modelu. Není to naměřený výsledek ani důkaz ustáleného stavu tandemu.

### 2.1 Rozlišení Poissonova a exponenciálního rozdělení

Počet objednávek za interval délky Δt má Poissonovo rozdělení s parametrem λ·Δt (S11-P013). Časy mezi příchody jsou nezávislé a exponenciální se střední hodnotou 1/λ (S11-P014). Model generuje **intervaly** z exponenciálního rozdělení (`simulation.generate_inputs`), Poissonův počet se jako doba nikde nepoužívá. Normální rozdělení se nepoužívá, protože by bez ořezávání mohlo dát záporné doby. Erlangovo rozdělení je vždy kladné, takže ořezávání ani opakované losování není potřeba.

### 2.2 Rozhodovací pravidlo (stanoveno před vyhodnocením)

1. Primární cíl: maximální průměrný počet dokončených objednávek D při stejném N.
2. Varianty, jejichž párový rozdíl D vůči nejlepší variantě není statisticky významný (95% IS rozdílu obsahuje 0), se považují za srovnatelné.
3. Ze srovnatelných variant se volí ta s nejmenším součtem vážených průměrných čekání W_B + W_K.
4. Vytížení a maxima front jsou doplňující informace.

Nejde o požadavek Z1, ale o vlastní operacionalizaci jeho kritérií. Původní znění kroku 3 („nejprve min U“) bylo opraveno, viz [decisions.md](decisions.md).

---

## 3 Formální P/T Petriho síť

**Zdroje:** Z1 §3; Z2; `Skripta.pdf`, s. 31–34, S15-P031–P034 (oddíl 3.6, včetně prioritních přechodů s. 32 a konfliktů s. 33–34); `simulace_systemu_01.pdf`, s. 40, S03-P040 (Petriho síť obchodu: generátorové místo se smyčkou, místo volného zdroje).

Diagram: [petri_net.svg](petri_net.svg) (také [results/petri_net.png](results/petri_net.png)). Diagram, simulace i strukturální kontrola používají tutéž definici v [petri_net.py](petri_net.py). Síť obsahuje podsíť střídavých pauz (místa Pc_*, Pz_* a přechody t_bs*, t_be*). Bez pauz má Pc_* v M0 nulu, přechody pauz nejsou nikdy proveditelné a síť se chová jako původní model.

![Petriho síť](results/petri_net.png)

### 3.1 Definice Σ = (P, T, F, W, C, M0) (Skripta s. 31–32)

- **P** = {G, Q_B, S_B, R_B, Pc_B, Pz_B, Q_K, S_K, R_K, Pc_K, Pz_K, D}
- **T** = {t_arr, t_sB, t_eB, t_bsB, t_beB, t_sK, t_eK, t_bsK, t_beK}, P ∩ T = ∅
- **F** ⊆ (P × T) ∪ (T × P), viz tabulka přechodů. Graf je bipartitní: kruhy jsou místa, obdélníky přechody a hrany vedou jen mezi uzly různého typu. Ověřuje to `check_structure()`.
- **W**: F → {1}, takže všechny váhy jsou 1.
- **C**: P → ℕ ∪ {ω}: C(G) = 1, C(S_B) = C(R_B) = C(Pc_B) = B, C(S_K) = C(R_K) = C(Pc_K) = K, C(Pz_B) = C(Pz_K) = 1, C(Q_B) = C(Q_K) = C(D) = ω.
  *Vlastní konvence:* skripta definují C: P → ℕ. Symbol ω zde znamená „bez kapacitního omezení“ u front a kumulativního místa D, protože fronty jsou podle předpokladu neohraničené.
- **M0** (prázdný start): G = 1, R_B = B, R_K = K, Pc_B = B, Pc_K = K (každý pracovník má jednu nevyčerpanou pauzu), ostatní místa 0.
- **Priority** (Skripta s. 32): t_bsB a t_bsK mají prioritu 1, ostatní přechody 0.

### 3.2 Místa

| Místo | Význam | C | M0 |
|---|---|---|---|
| G | pomocné místo generátoru objednávek (jedna značka, smyčka s t_arr jako v S03-P040) | 1 | 1 |
| Q_B | objednávky čekající před balením | ω | 0 |
| S_B | probíhající balení; značka = obsluhovaná objednávka i obsazený balič | B | 0 |
| R_B | volní baliči | B | B |
| Pc_B | pauzy baličů, které ještě nebyly vybrány | B | B |
| Pz_B | balič na pauze | 1 | 0 |
| Q_K | objednávky čekající před kontrolou | ω | 0 |
| S_K | probíhající kontrola; značka = objednávka i obsazený kontrolor | K | 0 |
| R_K | volní kontroloři | K | K |
| Pc_K | pauzy kontrolorů, které ještě nebyly vybrány | K | K |
| Pz_K | kontrolor na pauze | 1 | 0 |
| D | dokončené objednávky (po kontrole) | ω | 0 |

### 3.3 Přechody, podmínky odpálení a účinek

Podle pravidla na Skripta s. 32 je přechod proveditelný, pokud má každé vstupní místo alespoň tolik značek, kolik činí váha hrany (zde tedy z(p) > 0), a odpálením se nepřekročí kapacita výstupních míst. Po odpálení ubere jednu značku ze vstupních míst a přidá jednu do výstupních.

| Přechod | Význam | Vstupní místa (•t) | Výstupní místa (t•) | Podmínka | Účinek |
|---|---|---|---|---|---|
| t_arr | vznik objednávky | G | G, Q_B | G ≥ 1 (vždy, smyčka) | Q_B + 1 |
| t_sB | zahájení balení (obsazení baliče) | Q_B, R_B | S_B | Q_B ≥ 1 ∧ R_B ≥ 1 | Q_B − 1, R_B − 1, S_B + 1 |
| t_eB | dokončení balení (uvolnění baliče) | S_B | Q_K, R_B | S_B ≥ 1 | S_B − 1, Q_K + 1, R_B + 1 |
| t_bsB | začátek pauzy baliče (priorita 1) | Pc_B, R_B | Pz_B | Pc_B ≥ 1 ∧ R_B ≥ 1 ∧ Pz_B < 1 | Pc_B − 1, R_B − 1, Pz_B + 1 |
| t_beB | konec pauzy baliče | Pz_B | R_B | Pz_B ≥ 1 | Pz_B − 1, R_B + 1 |
| t_sK | zahájení kontroly (obsazení kontrolora) | Q_K, R_K | S_K | Q_K ≥ 1 ∧ R_K ≥ 1 | Q_K − 1, R_K − 1, S_K + 1 |
| t_eK | dokončení kontroly (uvolnění kontrolora) | S_K | D, R_K | S_K ≥ 1 | S_K − 1, D + 1, R_K + 1 |
| t_bsK | začátek pauzy kontrolora (priorita 1) | Pc_K, R_K | Pz_K | Pc_K ≥ 1 ∧ R_K ≥ 1 ∧ Pz_K < 1 | Pc_K − 1, R_K − 1, Pz_K + 1 |
| t_beK | konec pauzy kontrolora | Pz_K | R_K | Pz_K ≥ 1 | Pz_K − 1, R_K + 1 |

**Kapacita pracovišť je součástí struktury sítě.** Přechod t_sB nemůže odpálit bez značky v R_B, takže současně neprobíhá víc než B balení; během pauzy jednoho baliče nejvýše B − 1. Kapacita C(S_B) = B je s tím konzistentní.

**Střídání pauz zajišťuje kapacita C(Pz_*) = 1:** t_bsB není proveditelný, dokud je jiný balič na pauze, takže pauzy téhož pracoviště se nepřekrývají (test `test_petri_two_breaks_cannot_overlap`). Pc_B je nerostoucí, každý balič tedy čerpá nejvýše jednu pauzu.

**Pauza nepřerušuje obsluhu:** t_bsB odebírá značku z R_B (volný balič), nikoli z S_B. Rozpracované balení se tedy dokončí a na pauzu odejde až uvolněný balič.

**Zdrojový přechod t_arr:** v obyčejné P/T síti je t_arr díky smyčce s G stále proveditelný. V simulaci jej ale neodpaluje „okamžitě a neomezeně“, nýbrž řídí příchodový proces: odpálí se vždy po uplynutí exponenciálního intervalu a jen v čase < H. V diagramu je t_arr odlišen světlou barvou jako externě časovaný přechod.

### 3.4 Incidenční matice C = Post − Pre

| | t_arr | t_sB | t_eB | t_bsB | t_beB | t_sK | t_eK | t_bsK | t_beK |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| G | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Q_B | +1 | −1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| S_B | 0 | +1 | −1 | 0 | 0 | 0 | 0 | 0 | 0 |
| R_B | 0 | −1 | +1 | −1 | +1 | 0 | 0 | 0 | 0 |
| Pc_B | 0 | 0 | 0 | −1 | 0 | 0 | 0 | 0 | 0 |
| Pz_B | 0 | 0 | 0 | +1 | −1 | 0 | 0 | 0 | 0 |
| Q_K | 0 | 0 | +1 | 0 | 0 | −1 | 0 | 0 | 0 |
| S_K | 0 | 0 | 0 | 0 | 0 | +1 | −1 | 0 | 0 |
| R_K | 0 | 0 | 0 | 0 | 0 | −1 | +1 | −1 | +1 |
| Pc_K | 0 | 0 | 0 | 0 | 0 | 0 | 0 | −1 | 0 |
| Pz_K | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +1 | −1 |
| D | 0 | 0 | 0 | 0 | 0 | 0 | +1 | 0 | 0 |

(Výstup `python petri_net.py`, ověřeno.)

### 3.5 Invarianty a vlastnosti

Stavová rovnice: M = M0 + C·σ, kde σ je vektor počtů odpálení.

- **R_B + S_B + Pz_B = B** je P-invariant: y = (R_B, S_B, Pz_B) a y·C = 0. Balič je vždy buď volný, nebo pracuje, nebo je na pauze.
- **R_K + S_K + Pz_K = K** je P-invariant.
- **G = 1** je P-invariant.
- **Pc_B = B − σ(t_bsB)** (resp. pro K) plyne ze stavové rovnice. Pc_* je nerostoucí, takže každý pracovník čerpá nejvýše jednu pauzu.
- **Bilance objednávek:** Q_B + S_B + Q_K + S_K + D = A, kde A = σ(t_arr) je počet dosud vzniklých objednávek. Nejde o P-invariant, protože t_arr přidává značku, ale plyne ze stavové rovnice. Přechody pauz počet objednávek nemění.
- **Nezápornost:** plyne z pravidla odpálení. Simulace to navíc kontroluje při každém odpálení.
- **Kontrola nemůže začít před dokončením balení:** t_sK potřebuje značku v Q_K a tu vytváří jen t_eB. Ověřuje to test `test_petri_cannot_check_before_packing`.
- **Ohraničenost (Skripta s. 33):** místa S_B, R_B, Pc_B, Pz_B, S_K, R_K, Pc_K, Pz_K a G jsou ohraničená (≤ B, ≤ K, ≤ 1). **Síť jako celek ohraničená není**, protože Q_B, Q_K a D mohou růst neomezeně: fronty nemají limit a D kumuluje dokončené objednávky. Síť není ani konzervativní (t_arr přidává značky). Kapacitně omezená pracoviště se proto nezaměňují s globální ohraničeností.
- **Konflikty (Skripta s. 33–34):** (a) když v Q_B čeká více objednávek a v R_B je jediná značka, může se zahájit balení jen jedné z nich; (b) **t_sB a t_bsB sdílejí vstupní místo R_B**, takže jsou v konfliktu, kdykoli čeká objednávka a zároveň je splatná pauza. Konflikt (b) řeší priorita: t_bsB má prioritu 1, uvolněný balič tedy odejde na pauzu dřív, než převezme další objednávku (test `test_petri_break_priority_structure`). Totéž platí pro t_sK a t_bsK.

### 3.6 Co obyčejná síť negarantuje (doplňující sémantika)

Běžná nečasovaná P/T síť **nezajišťuje FIFO ani časy obsluhy**. Značky v Q_B jsou nerozlišitelné a síť neříká, kdy přechody odpálí. Proto se k síti doplňuje sémantika realizovaná v SimPy:

- **Časování:** t_arr odpálí po exponenciálním intervalu. t_eB odpálí za dobu balení po t_sB téže objednávky a t_eK za dobu kontroly po t_sK. t_be* odpálí 30 min po odpovídajícím t_bs*.
- **Splatnost pauz:** i-tá pauza pracoviště je splatná v plánovaném čase 180 + 30·i min, nejdříve však po skončení předchozí pauzy téhož pracoviště. Před splatností t_bs* neodpaluje, přestože je strukturálně proveditelný (časová podmínka nad rámec P/T sítě).
- **Strategie odpálení:** proveditelné t_sB/t_sK a splatné t_bs* odpálí okamžitě (bez zbytečné prodlevy). Pokud je volný pracovník a čeká objednávka, obsluha začne ihned.
- **Pořadí:** FIFO mezi objednávkami, splatná pauza před objednávkami (fronta požadavků `simpy.PriorityResource`).

Nejde o vlastnost samotné sítě, ale o specifikaci simulačního modelu. Odpovídá časované síti s individuálními objednávkami, kterou se zde formálně nezavádí.

---

## 4 Vazba Petriho síť ↔ SimPy

**Zdroje:** Z1 §3; `cv2_teorie.pdf`, s. 5–10, S09-P005–P010 (Environment, Process, Event, Resource, `yield`, `env.timeout`); `cv1.pdf`, s. 4–6, S08-P004–P006.

| Petriho síť | Stav / událost v SimPy ([simulation.py](simulation.py)) |
|---|---|
| G + t_arr | generátor `source()`: `yield env.timeout(t_i − env.now)`, potom `env.process(order(i))`; zaznamená `t_arr`; odpálí `t_arr` |
| Q_B | požadavek čekající ve frontě `packers` (`simpy.PriorityResource`; objednávky s prioritou 1, mezi sebou FIFO) |
| t_sB | `with packers.request() as req: yield req` je splněno, zaznamená se `t_start_pack` a odpálí `t_sB` |
| S_B, R_B | `packers.count` (obsazení), `packers.capacity − count` (volní); kapacita = B |
| časování S_B → t_eB | `yield env.timeout(packing_times[i])` |
| t_eB | konec bloku `with` uvolní baliče, zaznamená se `t_end_pack` a odpálí `t_eB` |
| Q_K, t_sK, S_K, R_K, t_eK | totéž pro zdroj `checkers` (kapacita = K) |
| Pc_B, t_bsB, Pz_B, t_beB | proces `break_schedule(packers, B, "B")`: pro i = 0..B−1 čeká do plánovaného času, `packers.request(priority=0)` (přednost před objednávkami), po přidělení odpálí `t_bsB`, `yield env.timeout(30)`, uvolní zdroj a odpálí `t_beB`; zaznamená (plán, začátek, konec) |
| Pc_K, t_bsK, Pz_K, t_beK | totéž pro `checkers` |
| D | objednávka s `t_end_check ≤ H` |
| M0 | nový `simpy.Environment()` a nové zdroje v každém běhu (prázdný systém) |

Každé odpálení volá `PetriNetMarking.fire()`. Ta odmítne neproveditelný přechod, po odpálení kontroluje všechny invarianty a ověřuje, že S_B + Pz_B ≤ `packers.count` ≤ B (resp. pro kontrolu). Nerovnost místo rovnosti je nutná proto, že SimPy přidělí uvolněný zdroj čekajícímu požadavku o krok dříve, než proces požadavku pokračuje a odpálí t_sB.

**Horizont:** `env.run(until=H)` v SimPy nezpracuje události naplánované přesně na H (ověřeno testem `test_simpy_run_until_does_not_process_events_at_until`). Model proto H neřeší přes `until`. Po H nevznikají nové objednávky, rozpracované objednávky doběhnou a stav v H se určí z časových značek (`metrics.py`). Doběh se vykazuje zvlášť (`drain_after_H_min`) a do D se nezapočítává.

**Párový návrh (společná náhodná čísla):** `generate_inputs` předem vygeneruje pro každou objednávku i čas příchodu, dobu balení a dobu kontroly ze tří oddělených proudů. Čísla se losují po blocích pevné velikosti, takže hodnota objednávky i závisí jen na seedu a na i. Všechna rozdělení B/K téhož zatížení a téže replikace tak dostávají **identické vstupy** (ověřeno testem `test_common_random_numbers_across_splits_and_loads`). Zvýšená zátěž používá tutéž posloupnost exponenciálních intervalů zkrácenou poměrem λ_base/λ_high a stejné doby obsluhy pro objednávky se stejným indexem.

---

## 5 Definice metrik

**Zdroje:** Z1 §4; `simulace_systemu_05.pdf`, s. 14–16, S07-P014–P016; `Skripta.pdf`, s. 56–57, S15-P056–P057 (l_f, E(f), f_max, t_f, t_s, t_q, využití S = t_s / t_c). Výpočetní konvence jsou vlastní operacionalizací požadovaných ukazatelů. Implementace je v [metrics.py](metrics.py).

Sledovaný interval je [0, H] s H = 480 min, prázdný start. Událost v čase t ≤ H se počítá jako nastalá.

| Ukazatel | Symbol v kódu | Definice |
|---|---|---|
| Příchody | `A` | počet objednávek vzniklých v [0, H) |
| Dokončené | `D` | objednávky s dokončenou kontrolou v čase ≤ H; samotné zabalení nestačí |
| Nedokončené | `U` | A − D = počet v Q_B + S_B + Q_K + S_K v čase H; rozpad `U_QB`, `U_SB`, `U_QK`, `U_SK` |
| Délka fronty | `Lq_B_mean`, `Lq_K_mean`; `Lq_*_max` | čekající bez obsluhovaných; časově vážený průměr ∫Q(t)dt / H přesně integrovaný z časů událostí včetně úseku do H; maximum v [0, H] |
| Čekání | `W_B_*`, `W_K_*` | čas od vstupu do fronty do zahájení obsluhy, zvlášť pro balení a kontrolu; započtena i nulová čekání; jen objednávky, které obsluhu zahájily do H (`W_*_n` = počet pozorování) |
| Cenzorované čekání | `W_*_cens_n`, `W_*_cens_mean_elapsed` | objednávky stále čekající v H (pravostranně cenzorované); uvádí se počet a dosavadní čekání, nejsou v průměru W |
| Vytížení | `rho_B`, `rho_K` | ∫busy(t)dt / (kapacita · H − čas pauz v [0, H]), doby obsluhy oříznuté na [0, H]; podíl dostupného pracovního času 0–1 (odpovídá S = t_s / t_c, S15-P057); bez pauz je jmenovatel kapacita · H |
| Vytížení ze směny | `rho_B_shift`, `rho_K_shift` | ∫busy(t)dt / (kapacita · H), tj. včetně času pauz ve jmenovateli (doplňující) |
| Pauzy | `break_B_min`, `break_K_min`; `break_*_delay_mean` | celkový čas pauz pracoviště v [0, H] (při plném čerpání 30·B, resp. 30·K); průměrné zpoždění skutečného začátku pauzy proti plánu (čekání na dokončení rozpracované objednávky nebo předchozí pauzy) |
| Průchodnost | `throughput_per_h` | D / H · 60 [obj./h] (doplňující) |
| Doba v systému | `T_sys_mean` | t_end_check − t_arr pro dokončené objednávky (doplňující, t_q = t_f + t_s) |
| Doběh | `drain_after_H_min` | jak dlouho po H trvá dokončení rozpracovaných objednávek (jen informativně) |

Pokud chybí pozorování (např. při nulových příchodech), je průměr čekání **nedefinovaný** (NaN, v CSV prázdná buňka), nikoli 0.

**Agregace přes replikace** ([experiments.py](experiments.py)): počet platných běhů, průměr, výběrová směrodatná odchylka a 95% IS průměru (t-rozdělení, n − 1 stupňů volnosti; předpokládá přibližnou normalitu průměru a nezávislé replikace). Pro čekání se navíc uvádí **vážený (pooled) průměr přes všechny objednávky** `W_*_pooled_mean` = Σ čekání / Σ pozorování, což je jiná veličina než průměr průměrů jednotlivých běhů. Párové rozdíly mezi variantami se počítají po replikacích se stejným seedem.
