# Kontext předmětu Modelování a simulace (ENC-MS)

[Rozcestník a index zdrojů](index.md)

## Pravidla použití pro Claude

- Role: vysokoškolský student, středně pokročilý v modelování a simulaci.
- Tento soubor je stránkově členěný přepis dodaných materiálů, nikoli nově vytvořená učebnice. Používej údaje z konkrétního zdroje a cituj název souboru a fyzickou stranu / snímek.
- Rozlišuj text zdroje (bloky `text`) od doplněných popisů `[image/graph]` a redakčních poznámek. Při rozporu uváděj oba zdroje; nedoplňuj chybějící údaje bez upozornění.
- Nezaměňuj zadání cvičení za jejich řešení. V materiálech mohou být překlepy, starší rozhraní a neúplné příklady kódu.
- Text je převzat z textové vrstvy PDF v prostorovém pořadí (`pdftotext -layout`) a z textových objektů PPTX, s Unicode normalizací NFC. Vzorce a tabulky jsou zachovány jako prostorový text; zejména zlomky, superskripty a indexy nelze považovat za bezchybně převedené do lineárního zápisu. Ověřuj proti původní stránce.
- Značka `[image/graph]` označuje obrazový obsah nebo významnou grafickou matematickou sazbu. Popisy nejsou náhradou pixelově přesného obrázku ani úplného číselného datasetu. U opakované grafiky šablon je uveden společný popis.
- Externí URL jsou pouze odkazy přítomné v materiálech; jejich cílový obsah nebyl součástí tohoto přepisu.

## S01

**Krok 1. Zdroj:** `Pozadavky_na_ukonceni.pdf`

**Obsah:** Podmínky zápočtu a zkoušky.

**Rozsah:** 1 fyzická strana.

### S01-P001

**Zdroj:** `Pozadavky_na_ukonceni.pdf` — strana 1/1.

```text
Požadavky na ukončení:


Podmínky pro udělení zápočtu:

- Vypracování projektu dle zadání na cvičení.



Podmínky pro udělení zkoušky:

- Zkouška se skládá ze dvou písemných částí, z nichž lze získat celkem 100 bodů.
První termín první část zkoušky, za kterou lze získat až 66 bodů, bude v osmém
výukovém týdnu, první termín druhé části zkoušky, za kterou lze získat až 34 bodů,
bude ve třináctém výukovém týdnu. Další termíny obou částí zkoušky budou vypsány
ve zkouškovém období.

- Podmínkou pro úspěšné složení zkoušky je získání minimálně 38 bodů z první části
zkoušky a zároveň minimálně 22 bodů ze druhé části zkoušky.
Písemné zkoušky mohou být doplněny ústními dotazy.

- Klasifikační bodová stupnice:

A 90–-100
B 83–-89
C 75–-82
D 68–-74
E 60–-67
F < 60
```

**Poznámka ke zdroji:** V tomto dokumentu je pro zápočet uveden pouze projekt. cv1_uvod.pdf (s. 2–3) uvádí navíc test a bodové minimum. Rozpor se nepřepisuje jako jedna sjednocená podmínka.

[Zpět na index](index.md)

## S02

**Krok 2. Zdroj:** `cv1_uvod.pdf`

**Obsah:** Úvod do cvičení a závěrečný projekt.

**Rozsah:** 11 fyzických stran.

[image/graph] Opakovaná šablona cvičení: světle šedé polygonové pozadí, tmavomodré titulky, šedě zvýrazněné ukázky kódu; na titulním snímku logo MENDELU / Provozně ekonomická fakulta s modrými kruhy. Dekorativní prvky nejsou samostatným učivem.

### S02-P001

**Zdroj:** `cv1_uvod.pdf` — strana 1/11.

```text
ENC-MS

Modelování a simulace
Úvod




                        1
```

### S02-P002

**Zdroj:** `cv1_uvod.pdf` — strana 2/11.

```text
Podmínky pro udělení zápočtu
 1. Závěrečný test na cvičení (20 bodů, minimum 60 %)
 2. Vypracování projektu dle zadání na cvičení (20 bodů, minimum 60 %)




                                                                         2
```

**Poznámka ke zdroji:** Podmínky zápočtu se liší od Pozadavky_na_ukonceni.pdf. Zde se výslovně požaduje test i projekt, každý 20 bodů s minimem 60 %. Nelze určit aktuální platnost jen z těchto zdrojů.

### S02-P003

**Zdroj:** `cv1_uvod.pdf` — strana 3/11.

```text
Závěrečný projekt - simulace
  pozorování reality -> znalosti
  modelování -> abstrakční model -> simulační model ( SimPy )
  20b, minimum 12b




                                                                3
```

### S02-P004

**Zdroj:** `cv1_uvod.pdf` — strana 4/11.

```text
Závěrečný projekt - simulace
Na výběr:

    Spojitá simulace - Matlab
    Diskrétní simulace - SimPy




                                 4
```

### S02-P005

**Zdroj:** `cv1_uvod.pdf` — strana 5/11.

```text
Základní pojmy

Systém
 Systém je soubor elementárních prvků, které jsou spojené mezi sebou pomocí
 určitých vazeb.

  Reálná i imaginární věc složena z komponent, které mezi sebou mají nějaký vztah
  Příklady: kyvadlo, počítačový program, jaderná elektrárna.




                                                                                    5
```

### S02-P006

**Zdroj:** `cv1_uvod.pdf` — strana 6/11.

```text
Základní pojmy

Model
  Napodobuje systém jiným systémem
  Příklady: Počítačový 3D model, model F1 ve větrném tunelu




                                                              6
```

### S02-P007

**Zdroj:** `cv1_uvod.pdf` — strana 7/11.

```text
Základní pojmy

Modelování
  Vytváření modelu systému
  Při modelování zjednodušujeme popisovaného systému
  Příklady: Matematické modely, fyzikální modely




                                                       7
```

### S02-P008

**Zdroj:** `cv1_uvod.pdf` — strana 8/11.

```text
Základní pojmy

Simulace




                 8
```

[image/graph] Fotografie fotbalisty v modrém dresu ležícího na zeleném trávníku a držícího se za nohu; vedle něho je fotbalový míč. Obrázek ilustruje hovorový význam slova simulace, nikoli výpočetní model.

### S02-P009

**Zdroj:** `cv1_uvod.pdf` — strana 9/11.

```text
Základní pojmy

Simulace
  Získávání nových znalostí o systému experimentováním s modelem tohoto
  systému
  Někdy jediná dostupná (fyzicky, cenově) možnost zjištění informací o systému
  Příklady: SimPy, Simulink, Matlab




                                                                                 9
```

### S02-P010

**Zdroj:** `cv1_uvod.pdf` — strana 10/11.

```text
Proces simulace




                  10
```

[image/graph] Schéma R → Z → AM → SM: realita R se pozorováním a experimenty mění na znalosti Z; modelováním vzniká abstraktní model AM; programováním vzniká simulační model SM; experimenty se SM vracejí nové znalosti do Z. Zpětná šipka vytváří opakovatelný cyklus.

### S02-P011

**Zdroj:** `cv1_uvod.pdf` — strana 11/11.

```text
11
```

[Zpět na index](index.md)

## S03

**Krok 3. Zdroj:** `simulace_systemu_01.pdf`

**Obsah:** Úvod, simulace, modely a klasifikace modelů.

**Rozsah:** 44 fyzických stran.

[image/graph] Opakovaná šablona snímků: malé zeleno-černé logo MENDELU, šedý titulkový pruh, červené titulky a zápatí s názvem, datem a číslem snímku; kulaté modré odrážky. Tyto dekorativní prvky nepředstavují další učivo.

### S03-P001

**Zdroj:** `simulace_systemu_01.pdf` — strana 1/44.

```text
                          Modelovánı́ a simulace 01
                                        v 1.2m



                              Mendelova univerzita v Brně


                               7. února 2022, Brno




(http://www.mendelu.cz)            Modelovánı́ a simulace   7. února 2022   1 / 44
```

### S03-P002

**Zdroj:** `simulace_systemu_01.pdf` — strana 2/44.

```text
Přehled

1   Úvod
       Pojmy – systém, model, modelovánı́, simulace
       Fáze simulace systémů
       Výhody simulačnı́ch metod
       Nevýhody simulačnı́ch metod

2   Modely a modelovánı́

3   Klasifikace modelů
      Přı́klad 1: závažı́ na pružině (spojitý)
      Přı́klad 2: Zákaznı́ci v obchodě (diskrétnı́)

4   Shrnutı́


     (http://www.mendelu.cz)        Modelovánı́ a simulace   7. února 2022   2 / 44
```

### S03-P003

**Zdroj:** `simulace_systemu_01.pdf` — strana 3/44.

```text
Úvod
Prezentovaný obsah je stručným výčtem, podrobnějšı́ informace
jsou součástı́ přednášky.

Potřeby aplikované kybernetiky → vznik disciplı́ny simulace

V praxi:
    Máme matematický popis soustavy, neznáme chovánı́
    Ověřujeme výsledků chovánı́ systému
    Programátor je spoluřešitel úlohy
Tyto činnosti nazýváme:
    Modelovánı́
    Matematické modelovánı́
    Kybernetické modelovánı́
    Simulace systémů ...
   (http://www.mendelu.cz)    Modelovánı́ a simulace   7. února 2022   3 / 44
```

### S03-P004

**Zdroj:** `simulace_systemu_01.pdf` — strana 4/44.

```text
Úvod




    Historické řešenı́ pomocı́ analogových a hybridnı́ch PC
    Logický přechod na čı́slicové PC
    Vı́ce jak 40 let vývoje speciálnı́ch simulačnı́ch jazyků
    Teorie systémů usnadňuje řešenı́ technických a ekonomických
    problémů
    Zobrazovánı́ reálných objektů pouze zjednodušeně




   (http://www.mendelu.cz)       Modelovánı́ a simulace           7. února 2022   4 / 44
```

### S03-P005

**Zdroj:** `simulace_systemu_01.pdf` — strana 5/44.

```text
Úvod
        Cı́lem je zı́skánı́ nových znalostı́ o modelovaném systému.
     Parametry nastavujeme dokud nedostaneme požadovaný výstup.




          Obr. 1: Realita - Znalosti - Abstraktnı́ model - Simulačnı́ model
   (http://www.mendelu.cz)         Modelovánı́ a simulace        7. února 2022   5 / 44
```

[image/graph] Obr. 1: viz cv1_uvod.pdf s. 10; R → Z (experimenty a pozorování) → AM (modelování) → SM (programování), SM → Z (experimenty). Cílem je získat znalosti a upravovat parametry.

### S03-P006

**Zdroj:** `simulace_systemu_01.pdf` — strana 6/44.

```text
Pojmy – systém, model, modelovánı́, simulace
Systém
Soubor elementárnı́ch (nedělitelných) prvků systému, spojené mezi sebou
pomocı́ určitých vazeb
    Reálné systémy
    Nereálné systémy (fiktivnı́ či ještě neexistujı́cı́)

Model
Napodobuje systém jiným systémem nejčastěji v počı́tači
    Model = reprezentace znalostı́
    Rozdělujeme na modely
            Fyzikálnı́
            Matematické
            Statické/dynamické modely
     Přı́rodnı́ zákony jsou matematické modely
            Ohmův zákon (R = UI )
    (http://www.mendelu.cz)       Modelovánı́ a simulace        7. února 2022   6 / 44
```

### S03-P007

**Zdroj:** `simulace_systemu_01.pdf` — strana 7/44.

```text
Pojmy – systém, model, modelovánı́, simulace

Modelovánı́
Vytvářenı́ modelů systémů
     Modelovat lze jen to co známe a umı́me popsat
     Velmi použı́vaná metoda

Simulace
Zı́skávánı́ nových znalostı́ o systému experimentovánı́m s modelem tohoto
systému
     Použijeme simulaci pouze na čı́slicových PC
     Výstupem jsou charakteristické změny implementované zpět do
     systému


    (http://www.mendelu.cz)      Modelovánı́ a simulace     7. února 2022   7 / 44
```

### S03-P008

**Zdroj:** `simulace_systemu_01.pdf` — strana 8/44.

```text
Simulačnı́ jazyky

Zabezpečujı́ výpočetnı́ prostředek pro simulaci

     Zadávánı́
            Pomocı́ blokových schémat, upravených rovnic, smı́šeně
     Dostatek přı́kazů
     Umožněnı́ zásahu v průběhu simulačnı́ho běhu
            Snadná modifikace, kontrolovatelnost a registrovatelnost
     Zajišt’ovánı́ zlepšovánı́ modelu dle kritériı́ a strategiı́
     Jednoznačná komunikace mezi PC a uživatelem
            Klávesnice, světelné pero, grafické zobrazenı́ . . .
     Vybudovánı́ diagnostiky
            Předpoklad i nekvalifikovaných uživatelů

Můžeme použı́t i obecných programovacı́ch jazyků

    (http://www.mendelu.cz)            Modelovánı́ a simulace          7. února 2022   8 / 44
```

### S03-P009

**Zdroj:** `simulace_systemu_01.pdf` — strana 9/44.

```text
Simulace systémů



Klasifikace dohodou co je Simulace systémů:

    Specifická forma procesu poznánı́
           Zkoumánı́ i projektovánı́ objektů, výuka, výcvik, sdělovánı́ poznatků
    Systémy vymezené na objektech poznánı́
           Existujı́cı́, projektované, fiktivnı́ (aktuálně nereálné)
    Vyvozovánı́ závěrů o simulovaném systému
           Experimenty s jeho simulačnı́m modelem
    Napodobovánı́ představ simulovaného systému




   (http://www.mendelu.cz)            Modelovánı́ a simulace               7. února 2022   9 / 44
```

### S03-P010

**Zdroj:** `simulace_systemu_01.pdf` — strana 10/44.

```text
Fáze simulace systémů
    Vymezenı́ objektu zkoumánı́
           Určenı́ použitelných dı́lčı́ch objektů
    Vymezenı́ simulovaného systému na objektu poznánı́
           Volba hledisek
    Vytvořenı́ představy o simulovaném systému
           Formulace hypotéz
    Vytvořenı́ simulačnı́ho modelu
           Návrh a realizace modelu
    Ověřenı́ správnosti modelu
           Srovnánı́ s představou
    Ověřenı́ pravdivosti
           Srovnánı́ s požadavky a realizovatelnostı́
    Použitı́ modelu v procesu poznánı́ mı́sto simulovaného systému
           Vědecká aplikace, optimalizace, výuka, výcvik . . .
   (http://www.mendelu.cz)             Modelovánı́ a simulace       7. února 2022   10 / 44
```

### S03-P011

**Zdroj:** `simulace_systemu_01.pdf` — strana 11/44.

```text
Fáze simulace systémů

Souvislosti

    Výchozı́ znalosti : pozorovánı́ a reálné experimenty
    Učenı́, hry – co se stane když“
                  ”
    Programovánı́, OOP – Simulačnı́ model je program
    Algoritmy, datové struktury
    HW vybavenı́ – superpočı́tače
    GPU - Grafická vizualizace výsledků
    Teorie systémů – stabilita, citlivost, chaos
    Numerická matematika - Integračnı́ metody
    Pravděpodobnost, statistika – SHO, Monte Carlo
    Dalšı́ obory souvisejı́cı́ s modelovaným systémem

   (http://www.mendelu.cz)      Modelovánı́ a simulace        7. února 2022   11 / 44
```

### S03-P012

**Zdroj:** `simulace_systemu_01.pdf` — strana 12/44.

```text
Teorie systémů


Usnadněnı́ řešenı́ složitých technických a ekonomických problémů

    Jde o nástroj zobrazujı́cı́ reálné objekty pouze zjednodušeně
           Nemožnost úplného pochopenı́ reality
           Každý model zobrazuje jen část projevů
    Existence nezahrnutých faktorů do systému
           Tyto faktory nezasahujı́cı́ citelně do systému ignorujeme
           Nutnost průběžného ověřovánı́ ovlivňujı́cı́ch faktorů
    Důsledek simulace
           Zanesenı́ minoritnı́ch chyb do systému
           Nemožnost úplného zbavenı́ se těchto chyb




   (http://www.mendelu.cz)          Modelovánı́ a simulace          7. února 2022   12 / 44
```

### S03-P013

**Zdroj:** `simulace_systemu_01.pdf` — strana 13/44.

```text
Přı́klady použitı́ simulace v praxi
    Věda
           Biologie, lékařstvı́, ekologie, chemie, jaderná fyzika, astronomie,
           sociologie, . . .
    Predikce
           Předpověd’ počası́, predikce časových řad (vývoj cen na burze, . . . ), . . .
    Technika
           Crash testy, simulace MCU, optimalizace parametrů, nanotechnologie,
           ...
    Ekonomika
           Systém hromadné obsluhy=SHO (supermarkety, . . . )
    Strojı́renstvı́, stavebnictvı́, doprava
           Dynamika konstrukcı́
    Výuka
           Demonstračnı́ modely, hry (simulátory letadel a strojů)
    Film
           Vizuálnı́ efekty
   (http://www.mendelu.cz)            Modelovánı́ a simulace            7. února 2022    13 / 44
```

### S03-P014

**Zdroj:** `simulace_systemu_01.pdf` — strana 14/44.

```text
Výhody simulačnı́ch metod

     Cena
            Crash test automobilů, . . .
     Rychlost
            Pohyb planet, vesmı́rné lety, růst rostlin, . . .
     Bezpečnost
            Jaderné reakce, šı́řenı́ epidemiı́, . . .
     Mnohdy jediný způsob
            Srážky galaxiı́, procesy na vzdálených planetách, . . .
     Modelovánı́ extrémně složitých procesů
            Počası́, biologické systémy, MCU

Simulovánı́ s modely je výhodnějšı́, rychlejšı́ a mnohdy jediné možné
řešenı́, než práce s originálnı́mi systémy

    (http://www.mendelu.cz)              Modelovánı́ a simulace           7. února 2022   14 / 44
```

### S03-P015

**Zdroj:** `simulace_systemu_01.pdf` — strana 15/44.

```text
Nevýhody simulačnı́ch metod




    Problém validity (platnosti) modelu
    Někdy velmi vysoká náročnost vytvořenı́ modelu
    Nároky na výkon PC
    Výsledky jen pro konkrétnı́ sadu vstupnı́ch parametrů
           Nutnost opakovánı́ celé simulace při jediné změně parametru
    Nepřesnost a nestabilita numerického řešenı́




   (http://www.mendelu.cz)         Modelovánı́ a simulace         7. února 2022   15 / 44
```

### S03-P016

**Zdroj:** `simulace_systemu_01.pdf` — strana 16/44.

```text
Alternativnı́ přı́stup

Analytické řešenı́ modelu – napřı́klad model volného pádu ve vakuu

     Popis chovánı́ systému matematickými vztahy a jeho matematické
     řešenı́
     Vhodné pro jednoduché systémy nebo zjednodušené popisy složitých
     systémů
     Výsledku jsou ve formě funkčnı́ch vztahů
            Proměněné se vyskytujı́ ve formě parametrů modelu
     Změnou a dosazenı́m konkrétnı́ch hodnot zı́skáme řešenı́

Hlavnı́ přednostı́ analytického řešenı́ je přesnost a menšı́ časová
náročnost výpočtu řešenı́ matematického modelu.
Takto řešit umı́me jen modely jednoduché nebo velmi zjednodušené.

    (http://www.mendelu.cz)         Modelovánı́ a simulace          7. února 2022   16 / 44
```

### S03-P017

**Zdroj:** `simulace_systemu_01.pdf` — strana 17/44.

```text
Kdy použı́t simulačnı́ metody?

Když:

    Neexistuje
           Úplná matematická formulace problému
           Nejsou známé analytické metody řešenı́ matematického modelu
    Analytické metodu vyžadujı́ tak zjednodušujı́cı́ předpoklady, že je
    nelze akceptovat pro daný model
    Analytické metody jsou dostupné pouze teoreticky
           Jejich použitı́ by bylo obtı́žné
           Simulačnı́ řešenı́ je jednoduššı́
    Je obtı́žné prováděnı́ experimentů v reálném prostředı́ a modelovánı́
    na počı́tači je jedinou možnostı́ zı́skánı́ výsledků
    Potřebujeme změnit časovou osu
           V simulaci můžeme v modelu měnit rychlost prováděnı́ přı́slušných dějů

   (http://www.mendelu.cz)              Modelovánı́ a simulace       7. února 2022   17 / 44
```

### S03-P018

**Zdroj:** `simulace_systemu_01.pdf` — strana 18/44.

```text
Modely a modelovánı́



Osnova:

    Modelovánı́ – proces vytvářenı́ modelů
           Abstraktnı́ model
           Simulačnı́ model
    Klasifikace modelů
           Popis modelů
    Přı́klady jednoduchých modelů




   (http://www.mendelu.cz)      Modelovánı́ a simulace   7. února 2022   18 / 44
```

### S03-P019

**Zdroj:** `simulace_systemu_01.pdf` — strana 19/44.

```text
Abstraktnı́ modely
Způsoby matematického popisu modelů

    Konečný automat
    Petriho sı́t’
    Turingův stroj
    Algebraické rovnice
    Diferenciálnı́ rovnice
           Obyčejné
           Parciálnı́
    Diferenčnı́ rovnice
    Markovské procesy
    A dalšı́ . . .

Pozn. Klasifikace abstraktnı́ch modelů
   (http://www.mendelu.cz)     Modelovánı́ a simulace   7. února 2022   19 / 44
```

### S03-P020

**Zdroj:** `simulace_systemu_01.pdf` — strana 20/44.

```text
Vytvořenı́ abstraktnı́ho modelu

Formuluje se zjednodušený popis systému abstrahujı́cı́ho (oproštěného) od
všech nedůležitých skutečnostı́ s ohledem na konkrétnı́ cı́l a účel modelu

     Nelze postihnout reálný svět v celé komplexnosti
     Zajı́majı́ nás jen ohraničené části
     Nutnost identifikovat vhodné složky systému
     Systém nemusı́ být založen na reálných objektech
            Pak vycházı́me ze znalostı́ analogických systémů

Z hlediska teorie systémů předpokládáme homomorfnı́ vztah mezi
modelovaným a abstraktnı́m systémem. Zachovávajı́ se tedy vztahy, ale jde
o jednoduššı́ obraz systému. Pozn. Opak abstraktnı́ho je konkrétnı́“
                                                           ”


    (http://www.mendelu.cz)         Modelovánı́ a simulace        7. února 2022   20 / 44
```

### S03-P021

**Zdroj:** `simulace_systemu_01.pdf` — strana 21/44.

```text
Vytvořenı́ abstraktnı́ho modelu


Specifické cı́le a účely modelů

     Studium chovánı́ systému pro určitá specifická kritéria
            Závislost mezi parametry a odezvou systému
     Predikce
            Vyhodnocenı́ chovánı́ systému za určitých podmı́nek
     Analýza citlivosti
            Určenı́ parametrů (faktorů), které jsou nejvýznamnějšı́ pro činnost
            systému
     Optimalizace
            Nalezenı́ kombinacı́ parametrů, které povedou k nejlepšı́ odezvě
            systému



    (http://www.mendelu.cz)           Modelovánı́ a simulace           7. února 2022    21 / 44
```

### S03-P022

**Zdroj:** `simulace_systemu_01.pdf` — strana 22/44.

```text
Vytvořenı́ simulačnı́ho modelu

Simulačnı́ model = abstraktnı́ model zapsaný formou programu

Vztahy mezi modely:
    Homomorfnı́ vztah
           Modelovaný systém – abstraktnı́ model
    Izomorfnı́ vztah
           Abstraktnı́ model – simulačnı́ model

Poznámky:
    Izomorfnı́ vztah → shodnost struktur a chovánı́ prvků obou systémů
    Implementace simulačnı́ho modelu je závislá na typu modelu a
    použitém simulačnı́m nástroji


   (http://www.mendelu.cz)        Modelovánı́ a simulace   7. února 2022   22 / 44
```

### S03-P023

**Zdroj:** `simulace_systemu_01.pdf` — strana 23/44.

```text
Klasifikace modelů



Tradičnı́ rozdělenı́ modelů:

     Spojité modely
     Diskrétnı́ modely
     Kombinované modely

Poznámky:
DEVS (Discrete Event System Specification) systém časovaných událostı́




    (http://www.mendelu.cz)       Modelovánı́ a simulace   7. února 2022   23 / 44
```

### S03-P024

**Zdroj:** `simulace_systemu_01.pdf` — strana 24/44.

```text
Klasifikace modelů dle Fischwick


Rozdělenı́ modelů dle Fishwick:

    Konceptuálnı́ modely
    Deklarativnı́ modely
    Funkcionálnı́ modely
    Modely popsané rovnicemi (constraint)
    Prostorové (spatial) modely
    Multimodely
           Model složený z různých typů modelů




   (http://www.mendelu.cz)          Modelovánı́ a simulace   7. února 2022   24 / 44
```

### S03-P025

**Zdroj:** `simulace_systemu_01.pdf` — strana 25/44.

```text
Klasifikace modelů dle Fischwick




                             Obr. 2: Klasifikace modelů dle Fischwick

   (http://www.mendelu.cz)                Modelovánı́ a simulace        7. února 2022   25 / 44
```

[image/graph] Obr. 2: Fischwickova klasifikace: horní konceptuální model směřuje do čtyř druhů — deklarativní, funkcionální, modely popsané rovnicemi, prostorové; všechny čtyři se sbíhají do multimodelů.

### S03-P026

**Zdroj:** `simulace_systemu_01.pdf` — strana 26/44.

```text
Konceptuálnı́ modely




    Modely, jejichž komponenty nebyly prozatı́m přesně popsány v rámci
    teorie systémů
    Nejčastěji se použı́vajı́ v ranných fázı́ch modelovánı́ pro vyjasněnı́
    souvislostı́ a komunikaci v týmu
    Majı́ formu textů či obrázků




   (http://www.mendelu.cz)        Modelovánı́ a simulace         7. února 2022    26 / 44
```

### S03-P027

**Zdroj:** `simulace_systemu_01.pdf` — strana 27/44.

```text
Deklarativnı́ modely

    Popis přechodů mezi stavy systému
    Model je definován stavy a událostmi, způsobujı́cı́ přechod z jednoho
    stavu do druhého za konkrétnı́ch podmı́nek
    Vhodné pro diskrétnı́ modely
    Obvykle zapouzdřeny do objektů
           Hierarchická struktura

Poznámky:
    Konečné automaty
           Deterministické
           Nedeterministické – Markovovy modely
    Petriho sı́tě
    Událostmi řı́zené systémy s kalendářem

   (http://www.mendelu.cz)           Modelovánı́ a simulace   7. února 2022   27 / 44
```

### S03-P028

**Zdroj:** `simulace_systemu_01.pdf` — strana 28/44.

```text
Funkcionálnı́ modely

     Grafy zobrazujı́cı́ funkce a proměnné
     Existujı́ 2 možné modifikace
            Uzel grafu je funkce
            Uzel grafu je proměnná

Přı́klady:
       SHO se zařı́zenı́mi a frontami
            Queuing systems
     Bloková schémata
            Spojitá simulace
     Kompartmentové systémy
     Grafy signálových toků
     Systémová dynamika

    (http://www.mendelu.cz)        Modelovánı́ a simulace   7. února 2022   28 / 44
```

### S03-P029

**Zdroj:** `simulace_systemu_01.pdf` — strana 29/44.

```text
Metody popsané rovnicemi (constraint)
     Rovnice – Algebraické, diferenciálnı́, diferenčnı́
     Neorientované grafy – Elektrické schémata, Bond - Graphs“
                                                   ”
Přı́klady:
     Diferenciálnı́ rovnice systému dravec-kořist
                                 dxk
                                     = k1 xk − k2 xk xd
                                 dt
                                 dxk
                                     = k2 xk xd − k3 xd
                                 dt


     Balistika, kyvadlo, RC článek, Chaos (např. Lorenz equation“)
                                                   ”
     Logistická rovnice
                                   x ← ax(1 − x)
    (http://www.mendelu.cz)       Modelovánı́ a simulace    7. února 2022   29 / 44
```

### S03-P030

**Zdroj:** `simulace_systemu_01.pdf` — strana 30/44.

```text
Prostorové (spatial) modely



Rozdělujı́ systém na prostorově menšı́ ohraničené podsystémy

Přı́klady:
     Parciálnı́ diferenciálnı́ rovnice
     Celulárnı́ automaty (hra Life“)
                               ”
     L-systémy
      N-body problem“
     ”
     Mechanické modely těles (kolize,. . . )




    (http://www.mendelu.cz)         Modelovánı́ a simulace   7. února 2022   30 / 44
```

### S03-P031

**Zdroj:** `simulace_systemu_01.pdf` — strana 31/44.

```text
Multimodely
Modely složené z různých typů modelů

    Obvykle heterogennı́ (popsané různým způsobem)
    Většina netriviálnı́ch modelů spadá do této kategorie
Přı́klady:
       Kombinované modely
           Např. spojité + diskrétnı́
    Modely s neurčitostı́
           Např. spojité + fuzzy
    Modely na různé úrovni abstrakce
           Kvalitativnı́ + kvantitativnı́
    Propojené simulačnı́ systémy
           HLA
    ...
   (http://www.mendelu.cz)            Modelovánı́ a simulace     7. února 2022   31 / 44
```

### S03-P032

**Zdroj:** `simulace_systemu_01.pdf` — strana 32/44.

```text
Přı́klady (spojitý, diskrétnı́)



Ukažme si přı́klady, kde je vidět různé zpracovánı́ modelů dle Fishwick
klasifikace na totožných přı́kladech.

Na přı́kladech je názorné, že každá metoda má svá specifika, konkrétnı́
vizuálnost a použitelnost pro danou situaci a použitı́.
Přičemž stále jde vždy o stejný model.

Přı́klad 1 – Závažı́ na pružině (Spojitý)
Přı́klad 2 – Zákaznı́ci v obchodě (Diskrétnı́)




    (http://www.mendelu.cz)        Modelovánı́ a simulace       7. února 2022    32 / 44
```

### S03-P033

**Zdroj:** `simulace_systemu_01.pdf` — strana 33/44.

```text
Přı́klad 1: závažı́ na pružině (spojitý)




                              Obr. 3: konceptuálnı́ model



    (http://www.mendelu.cz)         Modelovánı́ a simulace   7. února 2022   33 / 44
```

[image/graph] Obr. 3: konceptuální model závaží m na svislé pružině K upevněné ke stropu. Svislá osa y roste nahoru, plný obdélník m je na y=0, přerušovaný obdélník značí y=-1.

### S03-P034

**Zdroj:** `simulace_systemu_01.pdf` — strana 34/44.

```text
Přı́klad 1: závažı́ na pružině (spojitý)
Diferenciálnı́ rovnice = abstraktnı́ model (constraint)

                                  ′′                 K
                                 y = −g −              y
                                                     m
Počátečnı́ podmı́nky:

                                       y (0) = −1
                                       ′
                                   y (0) = 0


Poznámky:
     Počátečnı́ podmı́nky
     Dodržet shodné jednotky
            Pozice: metry / stopy
            Čas: sekundy / dny / roky
    (http://www.mendelu.cz)       Modelovánı́ a simulace   7. února 2022   34 / 44
```

### S03-P035

**Zdroj:** `simulace_systemu_01.pdf` — strana 35/44.

```text
Přı́klad 1: závažı́ na pružině (spojitý)




              Obr. 4: Blokové schéma = abstraktnı́ model (funkcionálnı́)



    (http://www.mendelu.cz)         Modelovánı́ a simulace         7. února 2022   35 / 44
```

[image/graph] Obr. 4: blokové schéma. Vstup -g se sčítá se zpětnou vazbou y násobenou -K/m; vzniká y''. První integrátor s počáteční hodnotou 0 dává y', druhý s počáteční hodnotou -1 dává y, který se vrací do vazby.

### S03-P036

**Zdroj:** `simulace_systemu_01.pdf` — strana 36/44.

```text
Přı́klad 1: závažı́ na pružině (spojitý)




                              Obr. 5: Program = simulačnı́ model

    (http://www.mendelu.cz)             Modelovánı́ a simulace     7. února 2022   36 / 44
```

[image/graph] Obr. 5: kód SIMLIB/C++ (přepis z obrázku):
```cpp
// popis modelu v SIMLIB/C++
struct Model {
    Integrator y, v;
    Model(double m, double K, double y0) :
        v(-g - K/m * y, 0),
        y(v, y0) {}
};
Model s(1, 1e3, -1);   // instance modelu s parametry
// vynechán popis simulačního experimentu
```

### S03-P037

**Zdroj:** `simulace_systemu_01.pdf` — strana 37/44.

```text
Přı́klad 1: závažı́ na pružině (spojitý)




                              Obr. 6: Výsledky simulace (tabulka)


    (http://www.mendelu.cz)             Modelovánı́ a simulace      7. února 2022   37 / 44
```

[image/graph] Obr. 6: výstupní tabulka simulace (čas, y, v).
| čas | y | v |
|---|---|---|
|0.000|-1|0|
|0.001|-0.9995|0.99|
|0.002|-0.998|1.979|
|0.003|-0.9955|2.966|
|0.004|-0.9921|3.95|
|0.005|-0.9876|4.93|
|0.006|-0.9822|5.906|
|0.007|-0.9758|6.875|
|0.008|-0.9685|7.837|
|0.009|-0.9602|8.792|
|0.010|-0.9509|9.738|
Další řádky jsou označeny třemi tečkami.

### S03-P038

**Zdroj:** `simulace_systemu_01.pdf` — strana 38/44.

```text
Přı́klad 1: závažı́ na pružině (spojitý)




                              Obr. 7: Výsledky simulace (graf)
    (http://www.mendelu.cz)            Modelovánı́ a simulace    7. února 2022   38 / 44
```

[image/graph] Obr. 7: graf y(t) v čase 0–0,5, svislá osa -1 až 1, vodorovná tečkovaná přímka y=0. Periodické kmitání začíná v -1, maxima kolem t=0,1; 0,3; 0,5, minima kolem 0,2 a 0,4; amplituda se viditelně nemění.

### S03-P039

**Zdroj:** `simulace_systemu_01.pdf` — strana 39/44.

```text
Přı́klad 2: Zákaznı́ci v obchodě (diskrétnı́)




                             Obr. 8: Obrázek = konceptuálnı́ model


    Zákaznı́ci přicházejı́ s určitým rozloženı́m pravděpodobnosti
    Jsou obsluhovánı́ zařı́zenı́m po určitou dobu
    Vzniká fronta zákaznı́ku



   (http://www.mendelu.cz)               Modelovánı́ a simulace       7. února 2022   39 / 44
```

[image/graph] Obr. 8: konceptuální model obchodu; postavy zákazníků přicházejí zleva, skupina čeká před obdélníkem obsluhy, uvnitř je jeden zákazník a obsloužený zákazník odchází doprava.

### S03-P040

**Zdroj:** `simulace_systemu_01.pdf` — strana 40/44.

```text
Přı́klad 2: Zákaznı́ci v obchodě (diskrétnı́)




                 Obr. 9: Petriho sı́t’ = abstraktnı́ model (deklarativnı́)




            Obr. 10: Blokové schéma = abstraktnı́ model (funkcionálnı́)

   (http://www.mendelu.cz)           Modelovánı́ a simulace         7. února 2022   40 / 44
```

[image/graph] Obr. 9: Petriho síť: počáteční místo obsahuje značku a má smyčku přes přechod exponential(1e3/80); příchody jdou do čekacího místa, zahájení obsluhy vyžaduje značku z dolního místa volného zdroje, dokončení po 10 vrací značku zdroje a přesouvá transakci do výstupního místa. Obr. 10: funkcionální model G (generátor) → fronta → Z (zařízení) → výstup.

### S03-P041

**Zdroj:** `simulace_systemu_01.pdf` — strana 41/44.

```text
Přı́klad 2: Zákaznı́ci v obchodě (diskrétnı́)




                             Obr. 11: Program = simulačnı́ model

   (http://www.mendelu.cz)             Modelovánı́ a simulace      7. února 2022   41 / 44
```

[image/graph] Obr. 11: program SIMLIB/C++ (přepis z obrázku):
```cpp
Facility Linka("Linka");
class Zakaznik : public Process { // třída zákazníků
  void Behavior() {             // --- popis chování
    Seize(Linka);               // obsazení zařízení
    Wait(10);                   // obsluha
    Release(Linka);             // uvolnění zařízení
  }
};
class Generator : public Event { // generátor zák.
  void Behavior() {               // --- popis chování
    (new Zakaznik)->Activate();   // nový zákazník
    Activate(Time+Exponential(1e3/80)); // interval
  }
}; // ... vynechán popis experimentu a sběr statistik
```

### S03-P042

**Zdroj:** `simulace_systemu_01.pdf` — strana 42/44.

```text
Přı́klad 2: Zákaznı́ci v obchodě (diskrétnı́)




                             Obr. 12: Výsledky simulace textově

   (http://www.mendelu.cz)             Modelovánı́ a simulace      7. února 2022   42 / 44
```

[image/graph] Obr. 12: textový výstup: FACILITY Linka; Time interval = 0 - 10000; Number of requests = 797; Average utilization = 0.796405. Input queue 'Linka.Q1': Maximal length = 12; Average length = 1.37766; Minimal time = 0.00798347; Maximal time = 112.171; Average time = 22.1489; Standard deviation = 31.087.

### S03-P043

**Zdroj:** `simulace_systemu_01.pdf` — strana 43/44.

```text
Přı́klad 2: Zákaznı́ci v obchodě (diskrétnı́)




         Obr. 13: Výsledky simulace (Histogram): čas strávený v systému

   (http://www.mendelu.cz)        Modelovánı́ a simulace         7. února 2022   43 / 44
```

[image/graph] Obr. 13: histogram času stráveného v systému (osa t 0–160, osa n 0–450). Nejvyšší interval přibližně 10–20 má přes 400 výskytů, další interval 20–30 asi 140, 30–40 asi 90; četnosti pak rychle klesají, ojedinělé hodnoty přes 100. Přesná data jednotlivých sloupců nejsou uvedena.

### S03-P044

**Zdroj:** `simulace_systemu_01.pdf` — strana 44/44.

```text
Shrnutı́



    Modely různých typů a úrovnı́ abstrakce
    Možné popisy stejného systému
    Obvyklá nutnost kombinace modelů = multimodely
    Vhodné použitı́ OOP
    Použitı́ hotových modelů jako komponent
    ...

Vše se odrážı́ v implementaci nástrojů pro simulaci




   (http://www.mendelu.cz)     Modelovánı́ a simulace     7. února 2022   44 / 44
```

[Zpět na index](index.md)

## S04

**Krok 4. Zdroj:** `simulace_systemu_02.pdf`

**Obsah:** Teorie systémů, prvky, atributy, vztahy a chování.

**Rozsah:** 46 fyzických stran.

[image/graph] Opakovaná šablona snímků: malé zeleno-černé logo MENDELU, šedý titulkový pruh, červené titulky a zápatí s názvem, datem a číslem snímku; kulaté modré odrážky. Tyto dekorativní prvky nepředstavují další učivo.

### S04-P001

**Zdroj:** `simulace_systemu_02.pdf` — strana 1/46.

```text
                          Modelovánı́ a simulace 02
                                        v 2.1m



                              Mendelova univerzita v Brně


                               8. února 2022, Brno




(http://www.mendelu.cz)            Modelovánı́ a simulace   8. února 2022   1 / 46
```

### S04-P002

**Zdroj:** `simulace_systemu_02.pdf` — strana 2/46.

```text
Přehled


1   Prvek systému
      Atributy prvku
      Prvky se stejným chovánı́m

2   Charakteristika systému
      Pojem systém
      Okolı́ systému
      Pojem událost
      Pojem interakce mezi prvky systému

3   Chovánı́ systému
      Systémy se stejným chovánı́m



    (http://www.mendelu.cz)     Modelovánı́ a simulace   8. února 2022   2 / 46
```

### S04-P003

**Zdroj:** `simulace_systemu_02.pdf` — strana 3/46.

```text
Prvek systému


    Prvky systému jsou nedělitelné části systému
    Prvky popisujeme strukturálnı́ vlastnosti systému
    Chovánı́ prvků ve vzájemných iteracı́ch
           Vyplývá ze struktury systému
           Určuje chovánı́ celého systému
    Systém S je tvořen konečnou množinou prvků nazývané universum
    systému S
                            U = {u1 , u2 , · · · , un }
    Každý prvek systém je vymezen atributy




   (http://www.mendelu.cz)          Modelovánı́ a simulace   8. února 2022   3 / 46
```

### S04-P004

**Zdroj:** `simulace_systemu_02.pdf` — strana 4/46.

```text
Atributy prvku
     Množina vstupnı́ch proměnných prvku ui (obecně zahrnujı́ jakýkoli
     přı́pad)
                           X (ui ) = u1i , u2i , · · · , uki
                                                          i
                                    {︀                       }︀

     Množina stavových proměnných prvku ui

                            S(ui ) = s1i , s2i , · · · , slii
                                     {︀                       }︀


     Množina výstupnı́ch proměnných prvku ui

                            Y (ui ) = y1i , y2i , · · · , ymi
                                                           i
                                     {︀                       }︀

     Množiny určujı́cı́ obory hodnot vstupnı́ch, stavových a výstupnı́ch
     proměnných
            Abecedy vstupnı́ch, stavových a výstupnı́ch proměnných

Pozn.: Index i“ určuje ke kterému prvku patřı́
            ”
    (http://www.mendelu.cz)          Modelovánı́ a simulace       8. února 2022   4 / 46
```

### S04-P005

**Zdroj:** `simulace_systemu_02.pdf` — strana 5/46.

```text
Atributy prvku


       Množina kombinacı́ hodnot vstupnı́ch, stavových, výstupnı́ch
       proměnných
              Vstupnı́, stavové a výstupnı́ prostory prvku ui
              Reprezentace vektory (záležı́ na pořadı́ prvku)

ΩI (ui ) = {︀x1i , x2i , · · · , xkii }︀
           {︀                           }︀
                                             Vstupnı́ prostor prvku ui
ΩS (ui ) = {︀s1i , s2i , · · · , slii }︀     Stavový prostor prvku ui
ΩO (ui ) = y1i , y2i , · · · , ymi    i      Výstupnı́ prostor prvku ui

Jde o uspořádané q-matice (q = ki , resp. li , resp. mi ) prvků abeced
vstupnı́ch, stavových, výstupnı́ch proměnných prvku ui

Jedná se o vektory, záležı́ tedy na pořadı́ prvků v množině


     (http://www.mendelu.cz)                 Modelovánı́ a simulace       8. února 2022   5 / 46
```

### S04-P006

**Zdroj:** `simulace_systemu_02.pdf` — strana 6/46.

```text
Atributy prvku
    Časová množina Ti
           Prvky t ∈ Ti reprezentujı́ časové okamžiky ve kterých se měnı́ hodnoty
           vstupnı́ch, výstupnı́ch proměnných prvku ui




                              Obr. 1: Časová množina
   (http://www.mendelu.cz)         Modelovánı́ a simulace         8. února 2022   6 / 46
```

[image/graph] Obr. 1: nahoře diskrétní signál, vodorovná osa Td má 1–7, samostatné body různých výšek; dole spojitý signál Ts na intervalu 1–7, hladká křivka se dvěma vrcholy a dvěma údolími. Ukazuje rozdíl izolovaných okamžiků a spojitého času.

### S04-P007

**Zdroj:** `simulace_systemu_02.pdf` — strana 7/46.

```text
Atributy prvku
     Přı́klad
            Diskrétnı́ časová množina
                    Td = {1, 2, 3, 4, 5, 6, 7}
            Spojitá časová množina
                    Ts = ⟨1.0, 7.0⟩

Na čı́slicovém počı́tači se spojitá časová množina vždy diskretizuje

Máme 3 základnı́ pojmy času:
     Reálný čas - ve kterém probı́há skutečný děj v reálném systému
     (fyzikálnı́ definice času)
     Modelový čas - je časová osa modelu (modeluje se reálný čas ze
     vzorového systému) např. t v diferenciálnı́ rovnici y ′′ = −g Při
     simulaci nemusı́ být synchronnı́ s reálným časem
     Strojový čas - je čas spotřebovaný CPU na výpočet programu (závisı́
     na složitosti simulačnı́ho modelu a nesouvisı́ přı́mo s modelovým
     časem)
    (http://www.mendelu.cz)              Modelovánı́ a simulace   8. února 2022   7 / 46
```

### S04-P008

**Zdroj:** `simulace_systemu_02.pdf` — strana 8/46.

```text
Atributy prvku

    Dvojice zobrazenı́ popisujı́cı́ změny stavových a výstupnı́ch vektorů
    prvku ui v čase
           obecně hodnoty stavových a výstupnı́ch proměnných prvku ui čase t2
           závisejı́ na hodnotách vstupnı́ch a stavových proměnných v čase t1 ,
           přičemž t2 ≥ t1


                         ΩI (ui ) × ΩS (ui ) × Ti → ΩO (ui ) × Ti
                         ΩI (ui ) × ΩS (ui ) × Ti → ΩS (ui ) × Ti

Dvojici zobrazenı́, popisujı́cı́ch změny stavových a výstupnı́ch vektorů
prvku ui označı́me symbolem zi a nazveme chovánı́m prvku ui . Zobrazenı́
zi specifikujı́ funkčnı́ obsah prvku ui a proto je můžeme chápat jako
sémantiku prvku ui .

   (http://www.mendelu.cz)            Modelovánı́ a simulace       8. února 2022      8 / 46
```

### S04-P009

**Zdroj:** `simulace_systemu_02.pdf` — strana 9/46.

```text
Prvky se stejným chovánı́m



    Stanovı́me podmı́nky za kterých budeme předpokládat chovánı́ dvou
    prvků za stejné
    Podmı́nkou je shodnost chovánı́ dvou prvků ui a uj se shodným
    zobrazenı́m zi a zj
    Implikovaná shodnost definičnı́ch oborů a oborů hodnot zobrazenı́ zi a
    zj je však omezujı́cı́
    Omezenı́ odstranı́me transformacı́ I , O, S prostoru prvku ui aby byl
    shodný s přı́slušným prostorem prvku uj




   (http://www.mendelu.cz)     Modelovánı́ a simulace      8. února 2022   9 / 46
```

### S04-P010

**Zdroj:** `simulace_systemu_02.pdf` — strana 10/46.

```text
Prvky se stejným chovánı́m
    Označı́me symbolem |A| počet prvků množiny A a máme 2 prvky
    systému ui a uj systému S kdy předpokládáme:


                                  |X (ui )| = |X (uj )|
                                   |S(ui )| = |S(uj )|
                                  |Y (ui )| = |Y (uj )|
    Rovněž předpokládáme existenci bijektivnı́ch zobrazenı́ ( vzájemně
    jednoznačné zobrazenı́) 𝜙ij , 𝛿ij , 𝜓ij , 𝜏ij

                             𝜙ij : ΩI (ui ) → ΩI (uj )
                             𝛿ij : ΩS (ui ) → ΩS (uj )
                             𝜓ij : ΩO (ui ) → ΩO (uj )
                                  𝜏ij : Ti → TI (uj )
   (http://www.mendelu.cz)        Modelovánı́ a simulace     8. února 2022    10 / 46
```

### S04-P011

**Zdroj:** `simulace_systemu_02.pdf` — strana 11/46.

```text
Prvky se stejným chovánı́m
    Zobrazenı́ 𝜙 , 𝛿 , 𝜓 lze vytvářet na základě korespondence
                       ij           ij      ij

    abeced vstup., stav. a výst. proměnných prvků u a u jejichž         i               j

    prostřednictvı́m jsou kódovány vstupy, stavy a výstupy prvků systému
    Zobrazenı́ 𝜏 zachovává uspořádánı́, tzn., že pro libovolné t1 , t2 ∈ T
                      ij                                                                                                    i

    pro které platı́ t2 ≥ t1 , je 𝜏 (t2 ) ≥ 𝜏 (t1 ).   ij             ij


    Necht’ z je chovánı́ prvku u , z je chovánı́ prvku u a necht’
                i                                   i        j                           j

    zobrazenı́ 𝜙 , 𝛿 , 𝜓 jsou bijektivnı́ zobrazenı́ definovaná mezi
                      ij           ij      ij

    vstupnı́m, stavovým a výstupnı́m prostorem prvku u a prvku u a 𝜏                   i                    j        ij

    je prosté zobrazenı́ definované mezi časovými množinami T a T .                               i          j

    Prvky u a u majı́ stejné chovánı́, což se značı́ z ≡z , jestliže pro
                i          j                                                         i           j

    každý prvek [x, s, t] definičnı́ho oboru zobrazenı́ z a jeho obraz        i

    [y , t1 ], resp. [s, t2 ] v zobrazenı́ z platı́:             j



                               [𝜙ij (x), 𝛿ij (s), 𝜏ij (t)] → [𝜓ij (x), 𝜏ij (t1 )]
                               [𝜙ij (x), 𝛿ij (s), 𝜏ij (t)] → [𝛿ij (s), 𝜏ij (t2 )]
   (http://www.mendelu.cz)                       Modelovánı́ a simulace                     8. února 2022           11 / 46
```

### S04-P012

**Zdroj:** `simulace_systemu_02.pdf` — strana 12/46.

```text
Charakteristika systému
Schéma zapojenı́ v matematické zápisu




                     Obr. 2: Schéma zapojenı́ v matematické zápisu

   (http://www.mendelu.cz)           Modelovánı́ a simulace        8. února 2022   12 / 46
```

[image/graph] Obr. 2: sériově vstup → S1 → S2 → výstup; paralelně vstup se větví do S1 a S2, výstupy se spojí; zpětná vazba vrací výstup S na vstup S.

### S04-P013

**Zdroj:** `simulace_systemu_02.pdf` — strana 13/46.

```text
Charakteristika systému

    Mějme systém S obsahujı́cı́ prvky u1 , u2 , . . . , un , které tvořı́
    univerzum U systému S
    Je chovánı́ u1 závislé na u2
    Definujeme vazby mezi prvky realizované propojenı́m vstupnı́ch
    proměnných prvků ui s výstupnı́mi proměnnými prvku uj
    Necht’ X (ui ) je množina vstupnı́ch proměnných prvku ui a Y (uj ) je
    množina výstupnı́ch proměnných prvku uj
    Propojenı́ ui a uj lze zapsat pomocı́ binárnı́ relace Rij
                                  Rij = {(xki , ylj )}
Vstupnı́ proměnná xki prvku ui je propojená s výstupnı́ proměnnou ylj
prvku uj
    Do charakteristiky systému bude spadat vše, co je spolu propojené

   (http://www.mendelu.cz)         Modelovánı́ a simulace          8. února 2022   13 / 46
```

### S04-P014

**Zdroj:** `simulace_systemu_02.pdf` — strana 14/46.

```text
Charakteristika systému




                                  Obr. 3: Přı́klad binárnı́ relace


        Rij = {(x1i , y2j ), (x2i , y3j ), (x3i , y4j ), (x4i , y5j )}           sériově
        Rii = ∅                                                          zpětná vazba
        Rjj = {(x1j , y5j )}                                             zpětná vazba
   (http://www.mendelu.cz)                  Modelovánı́ a simulace         8. února 2022   14 / 46
```

[image/graph] Obr. 3: prvky ui a uj; výstupy uj y2–y5 vedou na vstupy ui x1–x4; y1 uj jde mimo, y5 uj se navíc vrací na x1 uj. Vstup x5 ui je externí; ui má tři výstupy. Pod obrázkem jsou relace Rij, Rii prázdná, Rjj obsahující (x1^j,y5^j).

### S04-P015

**Zdroj:** `simulace_systemu_02.pdf` — strana 15/46.

```text
Charakteristika systému

      Předpokládáme jen jedno spojenı́ vstupnı́ proměnné na jednu výstupnı́
      proměnnou
      Vyloučı́me tı́m vznik konfliktnı́ch situacı́
      Relace Rij pak implikuje existenci funkce
                                  fij : Xj (ui ) → Yi (uj )
Kde

         Xj (ui ) ⊆ X (ui ); Xj (ui ) = {xki ; (xki , ylj ) ∈ Rij pro všechna ylj }
         Yi (uj ) ⊆ Y (uj ); Yi (uj ) = {ylj ; (xki , ylj ) ∈ Rij pro všechna xki }
                             fij (xki ) = {ylj ; (xki , ylj ) ∈ Rij }



   (http://www.mendelu.cz)            Modelovánı́ a simulace           8. února 2022   15 / 46
```

### S04-P016

**Zdroj:** `simulace_systemu_02.pdf` — strana 16/46.

```text
Charakteristika systému




    Množina Xj (ui ) reprezentuje ty vstupnı́ proměnné prvku ui , jejichž
    prostřednictvı́m chovánı́ prvku ui přı́mo závisı́ na chovánı́ prvku uj
    Množina Yi (uj ) reprezentuje ty výstupnı́ proměnné prvku uj , které
    přı́mo ovlivňujı́ chovánı́ prvku ui
    Funkce fij představuje zobrazenı́ na množinu Yi (uj )




   (http://www.mendelu.cz)       Modelovánı́ a simulace        8. února 2022    16 / 46
```

### S04-P017

**Zdroj:** `simulace_systemu_02.pdf` — strana 17/46.

```text
Charakteristika systému

Pro počet prvků množiny

                                   Xj (ui ) a Yi (uj )

platı́:
                                 |Xj (ui )| ≥ |Yi (uj )|


      Je-li Yi (uj. ) = ∅, pak také Xj (ui. ) = ∅
             Prvek ui nenı́ propojen s prvkem uj


      Je-li i = j , pak také Yi (uj. ) ̸= ∅
             Implikuje propojenı́ prvku se sebou samým
             Jednoduchá zpětná vazba


     (http://www.mendelu.cz)        Modelovánı́ a simulace   8. února 2022   17 / 46
```

### S04-P018

**Zdroj:** `simulace_systemu_02.pdf` — strana 18/46.

```text
Charakteristika systému



    Propojenı́ dvou prvků rozšı́řı́me na propojenı́ všech prvků
    Množina všech vstupnı́ch proměnných prvků systému

                             X = ∪X (ui ) pro i ∈ ⟨1; n⟩

    Množina všech výstupnı́ch proměnných prvků systému

                             Y = ∪Y (ui ) pro i ∈ ⟨1; n⟩




   (http://www.mendelu.cz)       Modelovánı́ a simulace       8. února 2022   18 / 46
```

### S04-P019

**Zdroj:** `simulace_systemu_02.pdf` — strana 19/46.

```text
Charakteristika systému

    Relace R definujı́cı́ propojenı́ vstupů a výstupů všech prvků universa U
    se nazývá Charakteristika systému

                             R = {(xki , ylj ); xki ∈X (ui ), ylj ∈ Y (uj )
                pro i, j ∈ ⟨1; n⟩, 1 ≤ k ≤ ki , 1 ≤ l ≤ lj a (xki , ylj ) ∈ Rij }

    Charakteristiku R vyjadřujeme binárnı́ relacı́ Rij

                                 R = ∪Rij         pro        i, j ∈ ⟨1; n⟩

    Charakteristika systému popisuje strukturu systému na nejnižšı́ úrovni
    jeho dekompozice
    Často se charakteristika systému udává ve tvaru tzv. incidenčnı́
    matice, která představuje maticovou reprezentaci binárnı́ relace

   (http://www.mendelu.cz)              Modelovánı́ a simulace               8. února 2022   19 / 46
```

### S04-P020

**Zdroj:** `simulace_systemu_02.pdf` — strana 20/46.

```text
Charakteristika systému




  Obr. 4: Přı́klad systému: vstupnı́ i výstupnı́ proměnné jsou indexovány zleva
   (http://www.mendelu.cz)         Modelovánı́ a simulace         8. února 2022   20 / 46
```

[image/graph] Obr. 4: systém pěti bloků u1 nahoře, u2/u3/u4 uprostřed, u5 dole. Orientované spoje zahrnují zpětné vazby i externí vstup a výstup. Vstupy a výstupy jsou indexovány zleva; přesné relace rozepisují následující snímky.

### S04-P021

**Zdroj:** `simulace_systemu_02.pdf` — strana 21/46.

```text
Charakteristika systému
     Univerzum systému U = {u1 , u2 , u3 , u4 , u5 }
     Množiny vstupnı́ch a výstupnı́ch proměnných prvků systému
                  X (u1 ) = {x11 , x21 , x31 , x41 }                  Y (u1 ) = {y11 }
                  X (u2 ) = {x12 , x22 }                              Y (u2 ) = {y12 , y22 }
                  X (u3 ) = {x13 , x23 }                              Y (u3 ) = {y13 , y23 , y33 }
                  X (u4 ) = {x14 }                                    Y (u4 ) = {y14 , y24 }
                  X (u5 ) = {x15 }                                    Y (u5 ) = {y15 , y25 }
     Charakteristika systému
                     R = {(x11 , y12 ), (x31 , y24 ), (x41 , y33 ), (x12 , y15 ), (x13 , y25 ),
                               (x22 , y22 ), (x23 , y11 ), (x14 , y23 ), (x15 , y13 )}
Poznámka: y23 (x-vstup, y-výstup), nahoře-čı́slo prvku, dole-pořadı́ vstupu
či výstupu zleva. Prvnı́ pozice v kulaté závorce je vždy VSTUP a druhá
pozice je VÝSTUP.
    (http://www.mendelu.cz)                 Modelovánı́ a simulace                      8. února 2022   21 / 46
```

### S04-P022

**Zdroj:** `simulace_systemu_02.pdf` — strana 22/46.

```text
Charakteristika systému
    Otázka strukturálnı́ podobnosti systémů
           Pouze vyšetřovánı́ existence či neexistence strukturálnı́ vazby mezi
           prvky daného systému
           Abstraktnějšı́ vymezenı́ systému relacı́ R ⊆ U 2
    Popsána takto:
                      R = {(ui , uj ); ui , uj ∈ U a existuje prvek r ∈ R
                    tak, že r = (xki , ylj ), kde xki ∈ X (ui ), ylj ∈ Y (uj )}
    Relace R určuje takové dvojice prvků, mezi nimiž existuje vazba
              R = {(u1 , u2 ), (u1 , u4 ), (u1 , u3 ), (u2 , u5 ), (u3 , u5 ), (u2 , u2 ),
                                  (u3 , u1 ), (u4 , u3 ), (u5 , u3 )}
    Pokud máme i a j totožné jde o zpětnou vazbu. Vstup a výstup by
    byl v témže prvku. V přı́kladu je o dvojici (u2 , u2 )
    Pokud nějaký vstup či výstup nenı́ ve vazbě ⇒ nepatřı́ do
    charakteristiky systému
   (http://www.mendelu.cz)             Modelovánı́ a simulace              8. února 2022   22 / 46
```

### S04-P023

**Zdroj:** `simulace_systemu_02.pdf` — strana 23/46.

```text
Charakteristika systému

                                    U = {(u1 , u2 , u3 )}
                  R = {(y11 , x21 ), (y12 , x31 ), (y31 , x22 ), (y21 , x32 )}




                        Obr. 5: jednoduchý přı́klad definice systému

   (http://www.mendelu.cz)             Modelovánı́ a simulace            8. února 2022   23 / 46
```

[image/graph] Obr. 5: u1 → u2 (y11→x21), u1 → u3 (y12→x31), u3 → u2 (y31→x22), u2 → u3 (y21→x32). U={u1,u2,u3}; R obsahuje právě tyto čtyři dvojice.

### S04-P024

**Zdroj:** `simulace_systemu_02.pdf` — strana 24/46.

```text
Pojem systém

    Systémem S rozumı́me dvojici S = (U, R)
           U je univerzum systému S
           R je charakteristika systému S
    Atributy jednotlivých prvků systému určujı́ atributy celého systému S
           množina všech vstupnı́ch proměnných prvků systému
           X = ∪X (ui ) pro i ∈ ⟨1; n⟩
           množina všech výstupnı́ch proměnných prvků systému
           Y = ∪Y (ui ) pro i ∈ ⟨1; n⟩
           množina stavových proměnných všech prvků systému
           S = ∪S(ui ) pro i ∈ ⟨1; n⟩
           chovánı́ všech prvků systému S
           Z = ∪Zi pro i ∈ ⟨1; n⟩
           časová množina systému S
           T = ∪Ti pro i ∈ ⟨1; n⟩

   (http://www.mendelu.cz)         Modelovánı́ a simulace        8. února 2022   24 / 46
```

### S04-P025

**Zdroj:** `simulace_systemu_02.pdf` — strana 25/46.

```text
Okolı́ systému
    Okolı́m systému chápeme entitu, která je zdrojem podnětů na systém
    S a která přijı́má reakce systému S na tyto podněty
    Okolı́ systému S označujeme u0 a někdy bývá součástı́ univerza
    systému S. u0 ∈ U




                   Obr. 6: Okolı́ systému Vn = vstupy, Wn = výstupy
   (http://www.mendelu.cz)          Modelovánı́ a simulace       8. února 2022   25 / 46
```

[image/graph] Obr. 6: kruh okolí u0 obklopuje hranici S s prvky ui a uj. Vnější vstupy v1…vp směřují do systému, výstupy w1…wq z něj; vyznačeno napojení vstupu na ui a výstupu uj na okolí.

### S04-P026

**Zdroj:** `simulace_systemu_02.pdf` — strana 26/46.

```text
Okolı́ systému
    Okolı́ je charakterizováno těmito parametry
           Množina vstupnı́ch proměnných celého systému S
           V = {v1, v2, . . . , vp }
           Množina výstupnı́ch proměnných celého systému S
           W = {w1, w2, . . . , wq }
           prvky množiny V nabývajı́ hodnot z množiny I , která se nazývá
           vstupnı́ abeceda systému
           prvky množiny W nabývajı́ hodnot z množiny O , která se nazývá
           výstupnı́ abeceda systému
           Vektor hodnot ze vstupnı́ abecedy I , tj. podnět z okolı́ na systém
           (v1, v2, . . . , vp )
           Vektor hodnot z výstupnı́ abecedy O , tj. reakce systému na podnět
           (w1, w2, . . . , wq )
           Prostor podnětů
           ΩI (u0 ) = {(v1, v2, . . . , vp )}
           Prostor relacı́
           ΩO (u0 ) = {(w1, w2, . . . , wq )}
   (http://www.mendelu.cz)        Modelovánı́ a simulace       8. února 2022     26 / 46
```

### S04-P027

**Zdroj:** `simulace_systemu_02.pdf` — strana 27/46.

```text
Okolı́ systému

Mějme množinu vstupnı́ch proměnných všech prvků systému X a množinu
výstupnı́ch proměnných všech prvků systému Y pak:
      Relace QI ⊆ X × V
           popisuje strukturu vstupnı́ vazby mezi okolı́m a systémem
    Způsobem r ∈ QI , r = (xki , vj )
           vstupnı́ proměnná xki ∈ X (ui ) prvku ui je ztotožněna se vstupnı́
           proměnnou vj ∈ V systému S
    Obdobně pro výstup:
    Relace QO ⊆ X × V
           popisuje strukturu výstupnı́ vazby mezi okolı́m a systémem
    Způsobem r ∈ QO , r = (wi , ylj )
           výstupnı́ proměnná ylj ∈ Y (uj ) prvku ui je ztotožněna s výstupnı́
           proměnnou vj ∈ V systému S

   (http://www.mendelu.cz)           Modelovánı́ a simulace          8. února 2022   27 / 46
```

### S04-P028

**Zdroj:** `simulace_systemu_02.pdf` — strana 28/46.

```text
Okolı́ systému

    Strukturu vzájemné vazby systému S a okolı́ u0 popisuje binárnı́
    relace Q = QI ∪ Q0 .
    Analogicky s definicı́ relace R můžeme definovat abstraktnějšı́ relaci
    Q0 ⊆ (U ∪ {u0 }) následujı́cı́m způsobem:

                               Q = {(ui , uj ); ui , uj ∈ (U∪{u0 })
                                     a existuje prvek r ∈ Q
                                      tak, že r = (xki , vj ),
                kde xki ∈ X (ui ), vj ∈ V pro uj = u0 a r = (wi , ylj ),
                             kde wi ∈ W , ylj ∈ Y (uj ) pro ui = u0 }



   (http://www.mendelu.cz)               Modelovánı́ a simulace        8. února 2022   28 / 46
```

### S04-P029

**Zdroj:** `simulace_systemu_02.pdf` — strana 29/46.

```text
Pojem událost
    Značı́ nejen změnu stavu prvku , ale i změnu hodnoty vstupnı́ nebo
    výstupnı́ proměnné prvku v určitém časovém okamžiku
Necht’ U je univerzum systému a pro každý prvek ui ∈ U je
                                ΩI (ui ) vstupnı́
                               ΩS (ui ) stavový
                               ΩO (ui ) výstupnı́
prostor a Ti ⊆ ⟨0; ∞⟩ je časová množina prvku ui .
Označı́me:
    Množina vstupnı́ch událostı́ prvku ui
    eI (ui ) ⊆ ΩI (ui ) × Ti
    Množina stavových událostı́ prvku ui
    eS (ui ) ⊆ ΩS (ui ) × Ti
    Množina výstupnı́ch událostı́ prvku ui
    eO (ui ) ⊆ ΩO (ui ) × Ti
    (http://www.mendelu.cz)      Modelovánı́ a simulace   8. února 2022   29 / 46
```

### S04-P030

**Zdroj:** `simulace_systemu_02.pdf` — strana 30/46.

```text
Pojem událost
     Pak lze chovánı́ prvku ui které je popsané dvojicı́ zobrazenı́:

                          ΩI (ui ) × ΩS (ui ) × T → ΩS (ui ) × Ti
                          ΩI (ui ) × ΩS (ui ) × T → ΩO (ui ) × Ti

Interpretovat způsobem:
     Vstupnı́ a nebo stavová událost prvku ui v čase t1 generuje stavovou
     událost prvku ui v čase t2
     Vstupnı́ a nebo stavová událost prvku ui v čase t1 generuje generuje
     výstupnı́ událost prvku ui v čase t2
Při platnosti podmı́nek:

                                        t1 , t2 ∈ Ti
                                             t2 ≥ t1

    (http://www.mendelu.cz)           Modelovánı́ a simulace       8. února 2022   30 / 46
```

### S04-P031

**Zdroj:** `simulace_systemu_02.pdf` — strana 31/46.

```text
Pojem interakce mezi prvky systému


    Existence strukturálnı́ch vazeb realizujı́ vstupnı́ proměnné prvku ui a
    výstupnı́ proměnné prvku uj . To má za následek ztotožněnı́ vstupnı́ch
    událostı́ prvku ui s výstupnı́mi událostmi prvku uj v rámci těchto
    vazeb
    Pak chovánı́ prvku ui je v určitém časovém okamžiku určeno dvěma
    faktory:
           Historiı́ chovánı́ prvku ⇒ realizované hodnotami stavových
           proměnných daného prvku
           Interakcemi s jinými prvky systému nebo okolı́m systému u0 ⇒
           realizovanými skládánı́m vstupnı́ch událostı́ daného prvku z výstupnı́ch
           událostı́ pouze těch prvků systému, se kterými má tento prvek
           strukturálnı́ vazby


   (http://www.mendelu.cz)          Modelovánı́ a simulace          8. února 2022   31 / 46
```

### S04-P032

**Zdroj:** `simulace_systemu_02.pdf` — strana 32/46.

```text
Pojem interakce mezi prvky systému

    Skládánı́ událostı́ umožňuje vyjádřenı́ povahy závislosti chovánı́
    systému na struktuře systému
    Toto je zajištěno pomocı́ skládánı́ vstupnı́ch událostı́ prvku ui z
    výstupnı́ch událostı́ těch prvků, které jsou zdrojem interakcı́ určujı́cı́ch
    chovánı́ prvku ui
    Uvažujme:
           R je relace popisujı́cı́ strukturálnı́ vazby mezi prvky
           Pro ui , uj ∈ U je (ui , uj ) ∈ R
           Yi (uj ) = ∅ resp. Xj (ui ) = ∅ je podmnožinou vstupnı́ch proměnných ui
           respektive výstupnı́ch proměnných uj nad kterými jsou realizovány
           strukturálnı́ vazby mezi prvkem ui a uj
           Tyto vazby popisuje zobrazenı́
                               fij : Xj (ui ) → Yi (uj )


   (http://www.mendelu.cz)         Modelovánı́ a simulace        8. února 2022   32 / 46
```

### S04-P033

**Zdroj:** `simulace_systemu_02.pdf` — strana 33/46.

```text
Pojem interakce mezi prvky systému
    Dále uvažujme:
                                          Tij ⊆ Ti ∩ Tj

           Ti a Tj jsou časové množiny prvku ui respektive uj a předpokládáme,
           že Tij ̸= ∅
    Množina Tij obsahuje časové okamžiky, ve kterých docházı́ k
    interakcı́m mezi prvkem ui a prvkem uj ztotožněnı́m vstupnı́ch
    proměnných x ∈ Xj (ui ) prvku ui s výstupnı́mi proměnnými y ∈ Yi (uj ).
    Označı́me si
    Stavový prostor vstupnı́ch proměnných prvku ui
                 ΩIj (ui ) = {(xi1 , xi2 , . . . , xim ); xik ∈ Xj (ui ), k ∈ ⟨1; m⟩}
    Stavový prostor výstupnı́ch proměnných prvku uj
                 ΩOi (uj ) = {(yj1 , yj2 , . . . , yjn ); yjk ∈ Yi (uj ), k ∈ ⟨1; n⟩}
   (http://www.mendelu.cz)             Modelovánı́ a simulace            8. února 2022   33 / 46
```

### S04-P034

**Zdroj:** `simulace_systemu_02.pdf` — strana 34/46.

```text
Pojem interakce mezi prvky systému

     Nad těmito prostory můžeme definovat vstupnı́ a výstupnı́ události
     tvořı́cı́ takové složky vstupnı́ch a výstupnı́ch událostı́ prvku ui a uj ,
     které jsou určeny propojenı́m fij prvku ui a uj
     Množinu vstupnı́ch událostı́ prvku ui pak zapisujeme:

                                 eIj (ui ) ⊆ ΩIj (ui ) × Tij

     Množinu výstupnı́ch událostı́ prvku uj pak zapisujeme:

                                eOi (uj ) ⊆ ΩOi (uj ) × Tij

Následně lze pomocı́ těchto množin událostı́ přesně vymezit význam pojmu
interakce mezi dvěma prvky systému.


    (http://www.mendelu.cz)        Modelovánı́ a simulace         8. února 2022      34 / 46
```

### S04-P035

**Zdroj:** `simulace_systemu_02.pdf` — strana 35/46.

```text
Pojem interakce mezi prvky systému


Vymezenı́ pojmu interakce mezi dvěma prvky systému
    Množiny událostı́ eIj (ui ) a eOi (uj ) jsou tvořeny těmi složkami
    vstupnı́ch událostı́ prvku ui a výstupnı́ch událostı́ prvku uj , které jsou
    ztotožněny zobrazenı́m fij
           Pro každé t ∈ Tij , pro něž nastane vstupnı́ událost 𝛼 ∈ eIj (ui ), kde
           𝛼 = (s, t), existuje výstupnı́ událost 𝛽 ∈ eOi (uj ), kde 𝛽 = (s ′ , t)
           taková, že každá složka xik ∈ Xj (ui ) vstupnı́ho vektoru s ∈ ΩIj (ui ) je
           totožná s odpovı́dajı́cı́ složkou yjk ∈ Yi (uj ) výstupnı́ho vektoru
           s ′ ∈ ΩOi (uj ) , pro kterou platı́:
                                      yjk = fij (xik )




   (http://www.mendelu.cz)           Modelovánı́ a simulace           8. února 2022    35 / 46
```

### S04-P036

**Zdroj:** `simulace_systemu_02.pdf` — strana 36/46.

```text
Pojem interakce mezi prvky systému


    Uspořádaná trojice prvků (s, s ′ , t), kde s ∈ ΩIj (ui ), s ′ ∈ ΩOi (uj ),
    t ∈ Tij se nazývá interakcı́ prvku ui s prvkem uj v čase t
    Pokud je v čase t ∈ Tij vstupnı́m vektorem prvku ui vektor
    x = (x1, x2, . . . , xpi ) a výstupnı́m vektorem prvku uj vektor
    y = (y1, y2, . . . , yqj ), pak všechny složky xik vektoru x, pro něž platı́
    xik ∈ Xj (ui ), majı́ stejnou hodnotu jako ty složky yjk ∈ Yi (uj ) vektoru
    y , které jsou obrazem proměnných xik v zobrazenı́ fij
    Konstatujeme tedy, že hodnoty všech složek vstupnı́ho a výstupnı́ho
    vektoru, které jsou ztotožněny prostřednictvı́m zobrazenı́ fij , popisujı́
    interakci prvku ui s prvkem ui v čase t .



   (http://www.mendelu.cz)         Modelovánı́ a simulace         8. února 2022    36 / 46
```

### S04-P037

**Zdroj:** `simulace_systemu_02.pdf` — strana 37/46.

```text
Pojem interakce mezi prvky systému
    Aplikujeme tento postup na všechny prvky ujk univerza systému
    včetně okolı́ u0 , se kterými má prvek ui definované strukturálnı́ vazby
    pro které platı́:
                                    (ui , ujk ) ∈ R ∪ Q
    Pak vstupnı́ událost prvku ui v čase t je kompozicı́ prvků ujk systému
    S a okolı́ u0 v čase t nám popisuje závislost výstupnı́ch událostı́ na
    vstupnı́ch událostech (reakcı́ systému na podnětech okolı́)
           Množina vstupnı́ch událostı́ systému, T je časová množina systému S

                                       eI (u0 ) ⊆ ΩI (u0 ) × T

           Množina výstupnı́ch událostı́ systému, T je časová množina systému S

                                      eO (u0 ) ⊆ ΩO (u0 ) × T

           Zobrazenı́
                                        𝜁 : eI (u0 ) → eO (u0 )
   (http://www.mendelu.cz)          Modelovánı́ a simulace         8. února 2022   37 / 46
```

### S04-P038

**Zdroj:** `simulace_systemu_02.pdf` — strana 38/46.

```text
Pojem interakce mezi prvky systému
    Uzavřený systém: okolı́ je součástı́ univerza systému u0 ∈ U
    Otevřený systém: okolı́ nenı́ součástı́ univerza systému u0 ∈
                                                                      /U
    Co odlišuje okolı́ u0 od libovolného prvku univerza systému:
           Nelze obecně považovat vstupnı́ události systému za závislé na
           výstupnı́ch událostech systému
           Vstupnı́ událost systému nelze chápat jako kompozici interakcı́ systému
           s okolı́m ani okolı́ se sebou samým
    Pro okolı́ nejde definovat chovánı́, pak jde o otevřený systém
    Tato vlastnost však může omezovat v přı́padech:
           Kdy okolı́ systému je v interakci se systémem i ve směru systém ⇒
           okolı́ (tj. kdyby podněty na systém závisely na reakcı́ch systému)
           Pak by muselo dojı́t ke specifikaci:
                   Stavových proměnných systému (pamět’ okolı́)
                   Popsánı́ závislostı́ podnětů na reakcı́ch systému
                   Okolı́ by muselo mı́t stejné atributy jako libovolný prvek systému
    V těchto přı́padech budeme okolı́ uvažovat jako prvek univerza
    systému, (u0 ∈ U) a systém by se pak nazýval jako uzavřený systém
   (http://www.mendelu.cz)             Modelovánı́ a simulace            8. února 2022   38 / 46
```

### S04-P039

**Zdroj:** `simulace_systemu_02.pdf` — strana 39/46.

```text
Chovánı́ systému


    Každému časovému průběhu vstupnı́ch proměnných se přiřazuje
    časový průběh výstupnı́ch proměnných
    To je způsobeno vzájemnými interakcemi mezi prvky systému
    Mějme systém S = (U, R), a jeho okolı́ u0
           Systém S má strukturálnı́ vazby prostřednictvı́m relace Q
    Chovánı́m systému se rozumı́ závislost reakcı́ systému S na podněty z
    okolı́ u0 s uvažovanou časovou závislostı́ v čase t
    Označı́me ΩI (u0 ) jako prostor podnětů na systém S
    Označı́me ΩO (u0 ) jako prostor reakcı́ na systém S
    Prvky těchto prostorů jsou podněty na systém a reakce systému
           Jde o vektory vstupnı́ch a výstupnı́ch proměnných systému S



   (http://www.mendelu.cz)         Modelovánı́ a simulace         8. února 2022   39 / 46
```

### S04-P040

**Zdroj:** `simulace_systemu_02.pdf` — strana 40/46.

```text
Chovánı́ systému
     Časová množina systému je T ⊆ ⟨0; ∞)
            Prvky této množiny jsou časové okamžiky ve kterých docházı́ k
            reakci na podnět z okolı́ u0 systému S
            Jde o vektor, prvnı́ prvek je podnět na vstupu a druhý prvek vektoru je
            výstupnı́ reakce systému S na podnět na vstupu
     Tuto reakci systému S definuje zobrazenı́

                              𝜁 : ΩI (u0 ) × T → ΩO (u0 ) × T

     Nebo ekvivalentnı́ zápis

                                   𝜁 : eI (u0 ) → eO (u0 )

Interpretace je pak:
Podnětu s ∈ ΩI (u0 ) v čase t ∈ T přı́slušı́ reakce s ′ ∈ ΩO (u0 ) v čase
t ′ ∈ T , přičemž předpokládáme, že t ≤ t ′ , tj. že podnět předcházı́
reakci.
    (http://www.mendelu.cz)         Modelovánı́ a simulace         8. února 2022   40 / 46
```

### S04-P041

**Zdroj:** `simulace_systemu_02.pdf` — strana 41/46.

```text
Chovánı́ systému

Přı́klad:
Spojitý systém S a jeho odezva na výstupu Y na jednotkový skok na
vstupu X




                             Obr. 7: Reakce na jednotkový skok




   (http://www.mendelu.cz)            Modelovánı́ a simulace     8. února 2022   41 / 46
```

[image/graph] Obr. 7: vlevo červený jednotkový skok X(t) z nuly na konstantu; X vstupuje do bloku S, výstup Y vpravo vykazuje tlumené překmity a ustálení.

### S04-P042

**Zdroj:** `simulace_systemu_02.pdf` — strana 42/46.

```text
Systémy se stejným chovánı́m
    Systémy S1 a S2 považujeme za systémy se stejným chovánı́m,
    vyvolajı́ li stejné podněty u obou systémů stejné reakce
    Stejnými podněty/reakcemi rozumı́me ty dvojice podnětů/reakcı́,
    které jsou spolu vzájemně přiřazeny definovaným vstupnı́m/výstupnı́m
    zobrazenı́m




                             Obr. 8: Systémy se stejným chovánı́m

   (http://www.mendelu.cz)              Modelovánı́ a simulace        8. února 2022   42 / 46
```

[image/graph] Obr. 8: dva bloky S1 a S2, každý se vstupem in 1/in 2 a výstupem out 1/out 2; obousměrné šipky mezi vstupy a mezi výstupy vyjadřují příslušná zobrazení, přerušovaná mezi S1/S2 stejné chování.

### S04-P043

**Zdroj:** `simulace_systemu_02.pdf` — strana 43/46.

```text
Systémy se stejným chovánı́m
     Chovánı́ systému S1 a S2 lze definovat jako zobrazenı́ vstupnı́ch
     událostı́ systému na výstupnı́ události přı́slušných systémů

                 𝜁1 : eI (u0 )/S1 → eO (u0 )/S1               𝜁 = Zeta
                 𝜁2 : eI (u0 )/S2 → eO (u0 )/S2               𝜁 = Zeta

Systémy budou mı́t stejné chovánı́ když:
    Ke každé dvojici vstupnı́ a výstupnı́ události (eI , eO ) systému S1 , pro
    niž platı́ eO = 𝜁1 (eI ) existuje jediná dvojice vstupnı́ a výstupnı́
    události (eI′ , eO
                      ′ ) systému S , pro niž platı́ e ′ = 𝜁 (e ′ ).
                                      2                 O       2 I
    Systémy S1 a S2 majı́ tedy stejné chovánı́, jsou-li reakce systému S1
    na podněty z okolı́ stejné jako reakce systému S2 . To však platı́ pouze
    za předpokladu existence vstupnı́ho a výstupnı́ho zobrazenı́, které
    převádı́ vstupnı́ a výstupnı́ vektory systému S1 na vstupnı́ a výstupnı́
    vektory systému S2 .
    (http://www.mendelu.cz)         Modelovánı́ a simulace       8. února 2022   43 / 46
```

### S04-P044

**Zdroj:** `simulace_systemu_02.pdf` — strana 44/46.

```text
Systémy se stejným chovánı́m

Izomorfnı́ systém
    Zobrazenı́ prvků jednoho systému na druhý je vzájemně
    jednoznačné
    Systémy S1 = (U1 , R1 ) a S2 = (U2 , R2 ) jsou izomorfnı́, jen pokud:
           Prvky universa U1 lze vzájemně jednoznačně relacı́ 1 : 1 přiřadit
           prvkům univerza U2 a opačně
           Prvky charakteristiky R1 lze vzájemně jednoznačně přiřadit prvkům
           charakteristiky R2 tak, že prvku charakteristiky R1 , s orientovaným
           vztahem mezi dvěma prvky univerza U1 , je vždy přiřazen konkrétnı́
           prvek charakteristiky R2 s orientovaným vztahem přesně opačným mezi
           odpovı́dajı́cı́ dvojicı́ prvků univerza U2 a opačně
                   Existuje relace jednoho prvku systému s prvkem druhého systému a
                   zároveň existuje tato stejná relace i naopak (relace mezi dvěma prvky
                   různých systémů)

   (http://www.mendelu.cz)             Modelovánı́ a simulace           8. února 2022   44 / 46
```

### S04-P045

**Zdroj:** `simulace_systemu_02.pdf` — strana 45/46.

```text
Systémy se stejným chovánı́m
Homomorfnı́ systém
    Zobrazenı́ prvků jednoho systému na druhý nenı́ ekvivalentnı́
    opačnému
    Systémy S1 = (U1 , R1 ) a S2 = (U2 , R2 ) jsou homomorfnı́ pokud:
           Prvkům universa U1 je možno přiřadit relacı́ 1 : 1 prvky univerza U2 ,
           ale opačně už to tak být nemusı́ a použila by se relace N : 1
           Prvkům charakteristiky R1 je možno jednoznačně přiřadit prvky
           charakteristiky R2 tak, že prvku charakteristiky R1 , s orientovaným
           vztahem mezi dvěma prvky univerza U1 , je vždy přiřazen právě ten
           prvek charakteristiky R2 s orientovaným vztahem mezi dvojicı́ prvků
           univerza U2 s návaznostı́ na předchozı́ bod
                   U systému homomorfnı́ho můžeme přiřadit jednoznačně každému prvku
                   A1 prvek A2 , ale opačné přiřazenı́ už nenı́ jednoznačné
                   To vyjadřuje jednosměrnost vztahu
Homomorfnı́ vztahy jsou základnı́m principem modelovánı́
   (http://www.mendelu.cz)             Modelovánı́ a simulace          8. února 2022   45 / 46
```

### S04-P046

**Zdroj:** `simulace_systemu_02.pdf` — strana 46/46.

```text
Systémy se stejným chovánı́m
Izomorfnı́ systém




                               Obr. 9: Izomorfnı́ systém

Homomorfnı́ systém




                             Obr. 10: Homomorfnı́ systém
   (http://www.mendelu.cz)          Modelovánı́ a simulace   8. února 2022   46 / 46
```

[image/graph] Obr. 9 a 10: izomorfismus 1:1, čtyři body S1 mají každý jediný odpovídající bod S2; homomorfismus N:1, čtyři body S1 jsou zobrazeny na dva body S2.

[Zpět na index](index.md)

## S05

**Krok 5. Zdroj:** `simulace_systemu_03.pdf`

**Obsah:** Klasifikace prvků, spojité, diskrétní a stochastické prvky.

**Rozsah:** 17 fyzických stran.

[image/graph] Opakovaná šablona snímků: malé zeleno-černé logo MENDELU, šedý titulkový pruh, červené titulky a zápatí s názvem, datem a číslem snímku; kulaté modré odrážky. Tyto dekorativní prvky nepředstavují další učivo.

### S05-P001

**Zdroj:** `simulace_systemu_03.pdf` — strana 1/17.

```text
                          Modelovánı́ a simulace 03
                                        v 3.1m



                              Mendelova univerzita v Brně


                              21. února 2022, Brno




(http://www.mendelu.cz)            Modelovánı́ a simulace   21. února 2022   1 / 17
```

### S05-P002

**Zdroj:** `simulace_systemu_03.pdf` — strana 2/17.

```text
Přehled




1   Klasifikace prvků systému
      Klasifikace prvků systému spojité prvky
      Klasifikace prvků systému diskrétnı́ prvky prvky
      Deterministické a nedeterministické prvky
      Stochastické prvky




    (http://www.mendelu.cz)      Modelovánı́ a simulace    21. února 2022   2 / 17
```

### S05-P003

**Zdroj:** `simulace_systemu_03.pdf` — strana 3/17.

```text
Klasifikace prvků systému


    Klasifikace prvků systému 1
           Prvky se spojitým chovánı́m
           Prvky s diskrétnı́m chovánı́m
    Klasifikace prvků systému 2
           Prvky s deterministickým chovánı́m
           Prvky nedeterministickým chovánı́m
    Přı́klady
           Šumová dioda ⇒ spojitý prvek, stochastické chovánı́
           FIFO = fronta First In First Out ) ⇒ diskrétnı́ prvek, deterministické
           chovánı́




   (http://www.mendelu.cz)         Modelovánı́ a simulace       21. února 2022   3 / 17
```

### S05-P004

**Zdroj:** `simulace_systemu_03.pdf` — strana 4/17.

```text
Klasifikace prvků systému

Typ konkrétnı́ho systému závisı́ na typu jeho prvků
    Klasifikace systémů 1
           Spojité systémy
                   Všechny prvky systému majı́ spojité chovánı́
           Diskrétnı́ systémy
                   Všechny prvky systému majı́ diskrétnı́ chovánı́
           Kombinované systémy
                   Systém obsahuje spojité i diskrétnı́ prvky (stačı́ i jen jeden prvek od
                   každého a jde o kombinovaný systém)
    Klasifikace systémů 2
           Deterministické systémy
                   Všechny prvky systému jsou deterministické
           Nedeterministické systémy
                   Pokud jeden prvek systému je nedeterministický


   (http://www.mendelu.cz)              Modelovánı́ a simulace            21. února 2022       4 / 17
```

### S05-P005

**Zdroj:** `simulace_systemu_03.pdf` — strana 5/17.

```text
Klasifikace prvků systému spojité prvky
Mějme prvek systému ui , jeho časovou množinu Ti a chovánı́ prvku
popsané dvojicı́ zobrazenı́:
                         ΩI (ui ) × ΩS (ui ) × Ti → ΩO (ui ) × Ti
                         ΩI (ui ) × ΩS (ui ) × Ti → ΩS (ui ) × Ti


    Prvek ui je spojitý prvek (tedy prvek se spojitým chovánı́m ), jestliže:
           Jeho časová množina Ti = J − R , kde J ⊆ ⟨0; ∞) je interval, R je
           konečná nebo spočetná množina reálných čı́sel
           A jestliže dvojici zobrazenı́ lze zapsat ve tvaru:
                                       y (t) = 𝜇1 (x(t), s(t), t)
                                       s(t) = 𝜇2 (x(t), s(t), t)
           Kde t ∈ Ti a 𝜇1 , 𝜇2 jsou spojité funkce definované na množině
                                        ΩI (ui ) × ΩS (ui ) × Ti
   (http://www.mendelu.cz)            Modelovánı́ a simulace       21. února 2022   5 / 17
```

### S05-P006

**Zdroj:** `simulace_systemu_03.pdf` — strana 6/17.

```text
Klasifikace prvků systému spojité prvky
Implicitnı́ funkce

Schématické znázorněnı́ obecně
Vektor vstupnı́ch proměnných prvku

       x = (x1, x2, . . . , xn , xn+1 )
Vektor výstupnı́ch proměnných prvku
               y = (y1 )
Časová množina prvku                                             Obr. 1: Implicitnı́ funkce
              T = ⟨a, b⟩
Chovánı́ tohoto prvku je dáno zobrazenı́m f1 , které přiřazuje n-tici
spojitých funkcı́ x1 (t), x2 (t), . . . , xn (t) spojitou funkci y (t) tak, že pro
každé t ∈ ⟨a, b⟩ platı́:
           y (t) = f1 (x1 (t), x2 (t), . . . , xn (t), y (t))
    (http://www.mendelu.cz)               Modelovánı́ a simulace             21. února 2022    6 / 17
```

[image/graph] Obr. 1: blok f1 se vstupy x1…xn a zpětně přivedeným vlastním výstupem y1 jako dalším vstupem (implicitní funkce).

### S05-P007

**Zdroj:** `simulace_systemu_03.pdf` — strana 7/17.

```text
Klasifikace prvků systému spojité prvky

Funkčnı́ měnič

Schématické znázorněnı́ obecně
Vektor vstupnı́ch proměnných prvku

           x = (x1 , x2 , . . . , xn )
Vektor výstupnı́ch proměnných prvku                             Obr. 2: Funkčnı́ měnič
               y = (y1 )
Časová množina prvku T je interval neobsahujı́cı́ body, ve kterých nenı́
funkce F definována. Funkce F je spojitá.
Chovánı́ prvku je jednoznačně určeno rovnicı́ y = F (x).


    (http://www.mendelu.cz)              Modelovánı́ a simulace            21. února 2022    7 / 17
```

[image/graph] Obr. 2: blok F se vstupy x1…xn zleva a jediným výstupem y1 doprava, bez zpětné vazby.

### S05-P008

**Zdroj:** `simulace_systemu_03.pdf` — strana 8/17.

```text
Klasifikace prvků systému spojité prvky


Sumátor
Schématické znázorněnı́ obecně
     Použitı́ v analogových počı́tačı́ch
     Provádı́ sumaci signálů (sčı́tánı́)                Obr. 3: Sumátor obecně
     za pomoci operačnı́ho zesilovače
     s odporovou sı́tı́ na vstupu
     a záporné zpětné vazby.
     Vstupnı́ signály jsou vždy násobeny
     konstantou danou vstupnı́m odporem.
     Pozor obracı́ znaménko.

                                                             Obr. 4: Sumátor zapojenı́

    (http://www.mendelu.cz)        Modelovánı́ a simulace             21. února 2022    8 / 17
```

[image/graph] Obr. 3 a 4: značka sumátoru je trojúhelník se vstupy U1(t), U2(t), U3(t) a výstupem U0(t). V obvodu vedou vstupy přes R1,R2,R3 do společného uzlu operačního zesilovače, zpětná vazba přes R0 z výstupu; obrací znaménko.

### S05-P009

**Zdroj:** `simulace_systemu_03.pdf` — strana 9/17.

```text
Klasifikace prvků systému spojité prvky


Integrátor
Schématické znázorněnı́ obecně
     Použitı́ v analogových počı́tačı́ch
     Provádı́ integraci za pomocı́
     operačnı́ho zesilovače s kapacitorem                  Obr. 5: Integrátor obecně
     v záporné zpětné vazbě, tedy
     snižuje derivaci
     Počátečnı́ podmı́nky jsou dány
     nenulovým stavem kapacitoru jeho
     přednabitı́m
     Pozor obracı́ znaménko

                                                             Obr. 6: Integrátor zapojenı́
    (http://www.mendelu.cz)        Modelovánı́ a simulace              21. února 2022      9 / 17
```

[image/graph] Obr. 5 a 6: značka integrátoru, vstup U1(t), počáteční podmínka U0(t0) shora, výstup U0(t). Zapojení: odpor R na vstupu a kondenzátor C0 v záporné zpětné vazbě; počáteční napětí odpovídá přednabití.

### S05-P010

**Zdroj:** `simulace_systemu_03.pdf` — strana 10/17.

```text
Klasifikace prvků systému spojité prvky

Derivátor
Schématické znázorněnı́ obecně
     V praxi se v tomto zapojenı́ nevyužı́vá
     Provádı́ derivaci za pomocı́                             Obr. 7: Derivátor obecně
     operačnı́ho zesilovače s kapacitorem
     na vstupu a zápornou zpětnou vazbou
     Docházı́ k derivaci také šumu
     a poruchových signálů
     Po derivaci majı́ na výstupu
     šumy a poruchové signály mnohem
     většı́ amplitudu, než užitečný signál
     Pozor obracı́ znaménko                                   Obr. 8: Derivátor zapojenı́


    (http://www.mendelu.cz)          Modelovánı́ a simulace              21. února 2022     10 / 17
```

[image/graph] Obr. 7 a 8: značka derivátoru s prohnutou vstupní hranou; zapojení kondenzátor C na vstupu, odpor R0 ve zpětné vazbě zesilovače, vstup U1(t), výstup U0(t).

### S05-P011

**Zdroj:** `simulace_systemu_03.pdf` — strana 11/17.

```text
Klasifikace prvků systému diskrétnı́ prvky prvky
Diskrétnı́ prvky:
    Prvek ui bude diskrétnı́m prvkem pokud platı́ současně že:
            Časová množina Ti prvku ui je dána konečným nebo spočetným
            souborem stejných časových okamžiků
            Pro dvojici zobrazenı́ která popisuje chovánı́ prvku ui platı́:
                                    y (t1 ) = 𝜇1 (x(t), s(t), t)
                                    s(t2 ) = 𝜇2 (x(t), s(t), t)

Kde:
       x(t)∈ΩI (ui ) je vstupnı́ vektor proměnných prvku ui v čase t
       y (t) ∈ ΩO (ui ) je stavový vektor proměnných prvku ui v čase t
       s(t) ∈ ΩS (ui ) je výstupnı́ vektor proměnných prvku ui v čase t
       Pro časové okamžiky t1 , t2 ∈ Ti platı́, že t ≤ t1 , t2
       𝜇1 , 𝜇2 jsou diskrétnı́ funkce definované na množině
       ΩI (ui ) × ΩS (ui ) × Ti
   (http://www.mendelu.cz)         Modelovánı́ a simulace         21. února 2022   11 / 17
```

### S05-P012

**Zdroj:** `simulace_systemu_03.pdf` — strana 12/17.

```text
Klasifikace prvků systému diskrétnı́ prvky prvky
Diskrétnı́ integrátor
Schématické znázorněnı́ obecně
Nutná počátečnı́ podmı́nka p
     V praxi se v tomto zapojenı́ nevyužı́vá
     Vektor vstupnı́ch
     proměnných prvku: x = (x1 )
     Vektor stavových
     proměnných prvku: s = (s1 ), sloužı́ k     Obr. 9: Diskrétnı́ intergátor
     uchovánı́ výstupu z předchozı́ho stavu
     Vektor výstupnı́ch proměnných
     prvku: y = (y1 )
Časovou množinou Ti prvku bude ekvidistantnı́ dělenı́ intervalu ⟨a, b⟩ s
krokem h (kroky stejné délky). Lze popsat pomocı́ Eulerovy formule pro
aproximaci.      y (t ) = 𝜇 (x(t), s(t)), s(t ) = 𝜇 (x(t), s(t))
                          1   1                     1        2

    (http://www.mendelu.cz)        Modelovánı́ a simulace       21. února 2022   12 / 17
```

[image/graph] Obr. 9: diskrétní integrátor I, vstup x1, počáteční podmínka p v kruhu a výstup y1.

### S05-P013

**Zdroj:** `simulace_systemu_03.pdf` — strana 13/17.

```text
Klasifikace prvků systému diskrétnı́ prvky prvky
Logický prvek NAND
Schématické znázorněnı́ obecně
      Vektor vstupnı́ch proměnných
      prvku je negovaný x = ∼ (x1 , x2 )
      Vektor výstupnı́ch proměnných
      prvku y = (y1 )
      Vstupnı́ i výstupnı́ abecedou
      prvku je binárnı́ abeceda {0, 1}                              Obr. 10: NAND obecně
      Časová množina prvku Ti je tvořena
      diskrétnı́mi časovými okamžiky
      Nemá stavové proměnné (pamět’)
Chovánı́ reprezentuje zobrazenı́ zi ,
které je zredukováno na zobrazenı́ 𝜇1
            𝜇i : y (ti ) = 𝜇1 (x(ti ), ti )                      Obr. 11: 𝜇1 Pravdivostnı́ tabulka

    (http://www.mendelu.cz)            Modelovánı́ a simulace                21. února 2022   13 / 17
```

[image/graph] Obr. 10 a 11: NAND má dva negované vstupy x1, x2 a výstup y1. Pravdivostní tabulka (x1,x2→y1): 00→1, 01→1, 10→1, 11→0.

### S05-P014

**Zdroj:** `simulace_systemu_03.pdf` — strana 14/17.

```text
Klasifikace prvků systému diskrétnı́ prvky prvky

Logický prvek NOR


     Analogicky
     řešený prvek jako prvek NAND,
     ale se zobrazenı́m 𝜇1 , kdy je toto
     zobrazenı́ dané jinou pravdivostnı́
     tabulkou                                                 Obr. 12: 𝜇1 Pravdivostnı́ tabulka
     Nemá stavové proměnné (pamět’)

Chovánı́ reprezentuje stejně jako u NAND
zobrazenı́ zi , které je zredukováno na zobrazenı́ 𝜇1

                              𝜇i : y (ti ) = 𝜇1 (x(ti ), ti )


    (http://www.mendelu.cz)         Modelovánı́ a simulace                21. února 2022   14 / 17
```

[image/graph] Obr. 12: pravdivostní tabulka NOR (x1,x2→y1): 00→1, 01→0, 10→0, 11→0.

### S05-P015

**Zdroj:** `simulace_systemu_03.pdf` — strana 15/17.

```text
Deterministické a nedeterministické prvky
Mějme:
     Prvek ui
     vektor jeho vstupnı́ch proměnných x(t) ∈ ΩI (ui )
     vektor stavových proměnných s(t) ∈ ΩS (ui )
     vektor výstupnı́ch proměnných y (t) ∈ ΩO (ui )
     časové okamžiky t1 , t2 ∈ Ti
            přičemž platı́ : t1 ≤ t2
Chovánı́ prvku ui lze zapsat ve tvaru:
                               y (t2 ) = 𝜇1 (x(t1 ), s(t1 ), t1 )
                               s(t2 ) = 𝜇2 (x(t1 ), s(t1 ), t1 )
     Prvek ui bude deterministický (jednoznačně určený přechod)
            Pokud je chovánı́ prvku ui určeno jednoznačnými zobrazenı́mi 𝜇1 a 𝜇2
     Prvek ui bude nedeterministický (nenı́ jednoznačně určený přechod)
            Pokud je chovánı́ prvku ui určeno obecně vı́ceznačným zobrazenı́m 𝜇1 a
            𝜇2
    (http://www.mendelu.cz)               Modelovánı́ a simulace   21. února 2022   15 / 17
```

### S05-P016

**Zdroj:** `simulace_systemu_03.pdf` — strana 16/17.

```text
Stochastické prvky
Prvek ui bude stochastický (prvek se stochastickým chovánı́m) za
předpokladu, že jeho chovánı́ lze popsat stochastickými závislostmi
     Vstupnı́, stavový a výstupnı́ prostor stochastického prvku ui jsou
     náhodné vektory (vı́cerozměrné náhodné veličiny)
     Zobrazenı́ 𝜇1 a 𝜇2 popisujı́cı́ chovánı́ prvku ui se nazývajı́ náhodné
     funkce nebo také stochastické procesy
Dle tvaru časové množiny rozlišujeme:
     Diskrétnı́ stochastické prvky
            Časová množina je tvořena konečným souborem časových okamžiků
            Přı́klad: výsledek házenı́ kostkou
     Spojité stochastické prvky
            Časová množina je tvořena intervalem
            Přı́klad: čas mezi vstupy jednotlivých zákaznı́ků do prodejny
Přechod stavu prvku z jednoho stavu do druhého, přı́padně výstup
přı́slušejı́cı́ k danému stavu, je ohodnocen určitou pravděpodobnostı́
    (http://www.mendelu.cz)          Modelovánı́ a simulace         21. února 2022   16 / 17
```

### S05-P017

**Zdroj:** `simulace_systemu_03.pdf` — strana 17/17.

```text
Stochastické prvky

Stochastické prvky jsou zvláštnı́m přı́padem nedeterministických
prvků
Vı́cerozměrné náhodné veličiny, které tvořı́ vstupnı́, stavový a výstupnı́
prostor:
     Jsou takové veličiny, které nabývajı́ konkrétnı́ch hodnot jako výsledek
     pokusů, kde předem nevı́me jakou nabydou hodnotu
     Můžeme je zadat:
            Distribučnı́ funkcı́
            Rozdělenı́m pravděpodobnosti (napřı́klad funkce hustoty
            pravděpodobnosti)
                    Binomické rozdělenı́ (diskrétnı́)
                    Poissonovo rozdělenı́ (diskrétnı́)
                    Normálnı́ rozdělenı́ (spojité)
                    Studentovo rozdělenı́ (spojité)
                    ...

    (http://www.mendelu.cz)               Modelovánı́ a simulace   21. února 2022   17 / 17
```

[Zpět na index](index.md)

## S06

**Krok 6. Zdroj:** `simulace_systemu_04.pdf`

**Obsah:** Klasifikace systémů, tlumení kola, lexikální analyzátor.

**Rozsah:** 20 fyzických stran.

[image/graph] Opakovaná šablona snímků: malé zeleno-černé logo MENDELU, šedý titulkový pruh, červené titulky a zápatí s názvem, datem a číslem snímku; kulaté modré odrážky. Tyto dekorativní prvky nepředstavují další učivo.

### S06-P001

**Zdroj:** `simulace_systemu_04.pdf` — strana 1/20.

```text
                          Modelovánı́ a simulace 04
                                        v 4.1m



                              Mendelova univerzita v Brně


                               7. února 2022, Brno




(http://www.mendelu.cz)            Modelovánı́ a simulace   7. února 2022   1 / 20
```

### S06-P002

**Zdroj:** `simulace_systemu_04.pdf` — strana 2/20.

```text
Přehled


1   Klasifikace systémů
      Spojité systémy
      Logické systémy
      Diskrétnı́ systémy
      Kombinované systémy
      Deterministické, nedeterministické a stochastické systémy

2   Přı́klad spojitého systému

3   Přı́klad diskrétnı́ho systému - Lexikálnı́ analyzátor



     (http://www.mendelu.cz)        Modelovánı́ a simulace      7. února 2022   2 / 20
```

### S06-P003

**Zdroj:** `simulace_systemu_04.pdf` — strana 3/20.

```text
Klasifikace systémů


Systémy klasifikujeme jako:

     Spojité systémy
     Logické systémy
     Diskrétnı́ systémy
     Kombinované systémy
     Deterministické, nedeterministické a stochastické systémy

Následně si je probereme podrobněji.




    (http://www.mendelu.cz)     Modelovánı́ a simulace      7. února 2022   3 / 20
```

### S06-P004

**Zdroj:** `simulace_systemu_04.pdf` — strana 4/20.

```text
Spojité systémy


Systém se nazývá spojitým systémem (systémem se spojitým chovánı́m),
jestliže všechny jeho prvky jsou spojité (majı́ spojité chovánı́)

     Atributy jsou vyjádřeny pomocı́ vektorů hodnot
     Může existovat jejich nespojitost
     Popisujı́ se rovnicemi obyčejnými, diferenciálnı́mi, parciálnı́mi,
     algebraickými, apod.
     Mechanické systémy, elektronické systémy,. . .
     Také krevnı́ oběh člověka




    (http://www.mendelu.cz)          Modelovánı́ a simulace     7. února 2022   4 / 20
```

### S06-P005

**Zdroj:** `simulace_systemu_04.pdf` — strana 5/20.

```text
Logické systémy



Logické systémy mohou být spojité, diskrétnı́ nebo kombinované.
Charakteristickým znakem těchto systémů je konečný počet složek vektorů
hodnot v ustáleném stavu (obvykle dvě).

     Realizujı́ funkce matematické logiky
     Kombinačnı́ nebo sekvenčnı́ automatiky a čı́slicové počı́tače

Z hlediska modelovánı́ rozlišujeme u logických systémů čtyři úrovně.




    (http://www.mendelu.cz)       Modelovánı́ a simulace        7. února 2022   5 / 20
```

### S06-P006

**Zdroj:** `simulace_systemu_04.pdf` — strana 6/20.

```text
Logické systémy


Fyzikálnı́ úroveň Předmětem zkoumánı́ v této úrovni je systém, v němž
                 uvažujeme základnı́ prvky, napřı́klad rezistory a tranzistory.
                 Veličiny majı́ fyzikálnı́ rozměry.
Úroveň logických členů Vektory hodnot majı́ již pouze logickou hodnotu.
               Jednotlivé členy realizujı́cı́ základnı́ logické funkce, napřı́klad
               logický součin a součet.
Úroveň meziregistrových přenosů Celky sestavené z logických členů, jako
              je dekodér, pamět’, registr,. . .
Úroveň systémová Na zařı́zenı́ nebo na jeho část je možné se dı́vat jako na
               obslužný systém.



    (http://www.mendelu.cz)         Modelovánı́ a simulace         7. února 2022   6 / 20
```

### S06-P007

**Zdroj:** `simulace_systemu_04.pdf` — strana 7/20.

```text
Diskrétnı́ systémy

O těchto systémech se hovořı́ také jako o systémech nespojitých nebo o
systémech hromadné obsluhy.

     Obsahujı́ v nejjednoduššı́m přı́padě zařı́zenı́ - uzel obsluhy, který
     zpracovává jednotlivé položky – transakce
     Transakce vznikajı́ ve zvláštnı́ch prvcı́ch, kterým řı́káme zdroje
     požadavků – generátory transakcı́
     Pokud je uzel obsluhy obsazený, transakce musı́ čekat na zpracovánı́ v
     dalšı́m prvku systému, který se nazývá fronta

Systém S se nazývá diskrétnı́m systémem (systémem s diskrétnı́m
chovánı́m), jestliže všechny jeho prvky jsou diskrétnı́ (majı́ diskrétnı́
chovánı́).

    (http://www.mendelu.cz)        Modelovánı́ a simulace         7. února 2022   7 / 20
```

### S06-P008

**Zdroj:** `simulace_systemu_04.pdf` — strana 8/20.

```text
Kombinované systémy




    Diskrétnı́ a spojité systémy představujı́ disjunktnı́ třı́dy obecných
    systémů
    V praxi se často vyskytujı́ systémy, které jsou složeny současně z
    prvků diskrétnı́ch i spojitých
    Systémy tohoto druhu se nazývajı́ systémy kombinované (systémy s
    kombinovaným chovánı́m




   (http://www.mendelu.cz)        Modelovánı́ a simulace        7. února 2022   8 / 20
```

### S06-P009

**Zdroj:** `simulace_systemu_04.pdf` — strana 9/20.

```text
Deterministické, nedeterministické a stochastické systémy



    Systém S nazveme deterministickým systémem (systémem s
    deterministickým chovánı́m), jestliže všechny jeho prvky jsou
    deterministické (majı́ deterministické chovánı́)
    Systém, jehož všechny nedeterministické prvky jsou stochastické (majı́
    stochastické chovánı́), nazveme stochastickým systémem (systémem
    se stochastickým chovánı́m).
    Systémy s diskrétnı́m i spojitým chovánı́m mohou být současně
    deterministické, nedeterministické nebo stochastické.




   (http://www.mendelu.cz)     Modelovánı́ a simulace       7. února 2022   9 / 20
```

### S06-P010

**Zdroj:** `simulace_systemu_04.pdf` — strana 10/20.

```text
Přı́klad spojitého systému
Uvažujeme systém tlumenı́ kola automobilu schématicky zobrazeného na
obrázku, který je popsán diferenciálnı́ rovnicı́ druhého řádu.

                 My ′′ + By ′ + Ky = F (t),                 y (0) = y ′ (0) = 0

                                          M je hmotnost kola
                                          K je tuhost pružiny
                                          B je tlumı́cı́ faktor
                                          B je tlumı́cı́ faktor
                                          F(t) je budı́cı́ sı́la
                                          Označenı́ proměnných:
                                          z – zrychlenı́
                                          v – rychlost
                                          y – dráha kola automobilu
   (http://www.mendelu.cz)        Modelovánı́ a simulace                  7. února 2022   10 / 20
```

[image/graph] Zavěšení automobilového kola: hmotnost M, pružina K a tlumič B paralelně k pevné horní ploše, budicí síla F(t) působí svisle na M, y značí posunutí.

### S06-P011

**Zdroj:** `simulace_systemu_04.pdf` — strana 11/20.

```text
Přı́klad spojitého systému


                                      y′ = v
                                        v′ = z
                                              1
                                         z = (F (t) − Ky − Bv )
                                             M
                             y (0) − v (0) = 0
    Prvek reprezentujı́cı́ násobenı́ znázorňujeme symbolicky značkou.




                                         y = x1 · x2
   (http://www.mendelu.cz)             Modelovánı́ a simulace    7. února 2022   11 / 20
```

[image/graph] Násobicí blok X se vstupy x1 zleva, x2 shora a výstupem y=x1·x2 doprava.

### S06-P012

**Zdroj:** `simulace_systemu_04.pdf` — strana 12/20.

```text
Přı́klad spojitého systému



    Prvek reprezentujı́cı́ odečı́tánı́ znázorňujeme symbolicky značkou.




                                 y1 = x1 − x2




   (http://www.mendelu.cz)      Modelovánı́ a simulace       7. února 2022   12 / 20
```

[image/graph] Odečítací blok − se vstupy x1 zleva, x2 shora a výstupem y1=x1−x2.

### S06-P013

**Zdroj:** `simulace_systemu_04.pdf` — strana 13/20.

```text
Přı́klad spojitého systému

             Uvažovaný spojitý systém pak vyjádřı́me schématem.




             Obr. 1: Schéma spojitého systému tlumenı́ kola automobilu



   (http://www.mendelu.cz)         Modelovánı́ a simulace       7. února 2022   13 / 20
```

[image/graph] Obr. 1: t→F→F(t) (zdroj vně S). Uvnitř přerušované hranice S dva odečítací bloky odčítají K·y a B·v, násobení 1/M vytvoří z. Dva integrátory s nulovými podmínkami vytvoří v a y. v a y jsou zpětně přivedeny na násobicí bloky B a K.

### S06-P014

**Zdroj:** `simulace_systemu_04.pdf` — strana 14/20.

```text
Přı́klad spojitého systému
Takto uvedený systém chápeme jako systém otevřený, kde zdroj budı́cı́ sı́ly
F (t ) je součástı́ okolı́ systému. Budeme-li uvažovat sı́lu F (t ) jako součást
systému, pak lze systém tlumenı́ popsat jednoduššı́m homomorfnı́m
systémem, kde prvek G realizuje funkci.
                                                1
                          z = G (t, y , v ) =     (F (t) − Ky − Bv )
                                                M




    Obr. 2: Schéma simulace homomorfnı́ho systému tlumenı́ kola automobilu

    (http://www.mendelu.cz)             Modelovánı́ a simulace        7. února 2022   14 / 20
```

[image/graph] Obr. 2: zjednodušený homomorfní systém, t a zpětné signály y, v vstupují do G, G vydá z=(F(t)−Ky−Bv)/M, dva integrátory s nulovými podmínkami dávají v a y.

### S06-P015

**Zdroj:** `simulace_systemu_04.pdf` — strana 15/20.

```text
Přı́klad diskrétnı́ho systému - Lexikálnı́ analyzátor

Systém S nazveme systémem s diskrétnı́m chovánı́m nebo diskrétnı́m
systémem, majı́-li všechny jeho prvky diskrétnı́ chovánı́.

Jako přı́klad diskrétnı́ho systému uvažujeme lexikálnı́ analyzátor

     Úkolem je rozeznat slova“ určitého textu
                             ”
     Použı́ván jako součást překladačů programů pro kontrolu syntaxe
     zadaného programu
     Řetězce znaků nad danou abecedou jsou oddělovány znakem #
     Podněty jsou reprezentovány znaky tvořı́cı́mi řetězce včetně
     koncového znaku #
     Diskrétnı́ okamžiky tvořı́ časovou množinu systému, kdy jsou čteny
     znaky
     Výstupem je, jestli zpracovaná posloupnost znaků je slovem

    (http://www.mendelu.cz)       Modelovánı́ a simulace       7. února 2022   15 / 20
```

### S06-P016

**Zdroj:** `simulace_systemu_04.pdf` — strana 16/20.

```text
Přı́klad diskrétnı́ho systému - Lexikálnı́ analyzátor




                             Obr. 3: Lexikálnı́ analyzátor

Vzniká systém jehož univerzum tvořı́ dva prvky A) a K




   (http://www.mendelu.cz)          Modelovánı́ a simulace    7. února 2022   16 / 20
```

[image/graph] Obr. 3: vstupní soubor S1#S2#…#Sn# dává proud v1 do lexikálního analyzátoru; jeho výstup je w1.

### S06-P017

**Zdroj:** `simulace_systemu_04.pdf` — strana 17/20.

```text
Přı́klad diskrétnı́ho systému - Lexikálnı́ analyzátor
Prvek K realizuje transformaci vstupnı́ch znaků.
Prvek A je tvořen konečným automatem realizujı́cı́m vlastnı́ lexikálnı́
analýzu.




                              Obr. 4: Návrh lexikálnı́ho analyzátoru


    (http://www.mendelu.cz)               Modelovánı́ a simulace         7. února 2022   17 / 20
```

[image/graph] Obr. 4: sériové spojení v1≡x1 → K (transformace znaků) → y1≡x2 → A (automat) → w1≡y2.

### S06-P018

**Zdroj:** `simulace_systemu_04.pdf` — strana 18/20.

```text
Přı́klad diskrétnı́ho systému - Lexikálnı́ analyzátor

Vstupnı́ abeceda systému I = L ∪ D ∪ {#} je dána sjednocenı́m latinské
abecedy, množiny arabských čı́slic a koncového znaku slova #.

Výstupnı́ abecedou systému je binárnı́ abeceda {0, 1} s významem:
    0 - nenı́ slovem“
       ”
    1 - je slovem“
       ”
Chovánı́ prvku K bude popsáno zobrazenı́m:

                                                   d je-li x1 (t) ∈ D
                         y1 (t) = 𝜉(x1 (t)) =       l je-li x1 (t) ∈ L
                                                   # je-li x1 (t) = #

                                        kde t ∈ T


   (http://www.mendelu.cz)            Modelovánı́ a simulace            7. února 2022   18 / 20
```

### S06-P019

**Zdroj:** `simulace_systemu_04.pdf` — strana 19/20.

```text
Přı́klad diskrétnı́ho systému - Lexikálnı́ analyzátor


Jazyk identifikátorů a celých čı́sel může být popsán regulárnı́ gramatikou G
podle vzorce
                        G = ({d, 1, #}, {S, N, I }, P, S)
Množina přepisovacı́ch pravidel P má tvar dle vzorce

                                  S ::= I #| N#
                                  I ::= l | Il | Id
                                   N = d | Nd

tak je snadné nalézt zobrazenı́ 𝜉1 a 𝜉2 určujı́cı́ chovánı́ prvku A.




    (http://www.mendelu.cz)       Modelovánı́ a simulace        7. února 2022   19 / 20
```

### S06-P020

**Zdroj:** `simulace_systemu_04.pdf` — strana 20/20.

```text
Přı́klad diskrétnı́ho systému - Lexikálnı́ analyzátor
Zobrazenı́ 𝜉1 je dáno maticı́ přechodů:




                               𝜎s (A) = {S, I , N, E }
                               𝜎s (A) = {d, l, #}
kde E značı́ chybový stav.
Zobrazenı́ 𝜉 2 je neúplné zobrazenı́
             y2 (t) = w1 (t) =𝜉2 (x2 (t), s(t)) ∈ 𝜎I (A), s(t) ∈ 𝜎S (A) :
                               𝜉2 (#, I ) = 𝜉2 (#, N) = 1
                               𝜉2 (#, E ) = 0
    (http://www.mendelu.cz)        Modelovánı́ a simulace       7. února 2022   20 / 20
```

[image/graph] Matice přechodů ξ1 (sloupce S,I,N,E; řádky d,l,#): d→N,I,N,E; l→I,I,E,E; #→E,S,S,S. E je chybový stav; snímek dvakrát uvádí σs(A), jednou se stavy a jednou s abecedou. Výstup ξ2(#,I)=ξ2(#,N)=1; ξ2(#,E)=0.

**Poznámka ke zdroji:** Obě množiny jsou ve snímku označeny σ_s(A), včetně abecedy {d,l,#}. Ponecháno.

[Zpět na index](index.md)

## S07

**Krok 7. Zdroj:** `simulace_systemu_05.pdf`

**Obsah:** Systémy hromadné obsluhy, Kendallova klasifikace.

**Rozsah:** 20 fyzických stran.

[image/graph] Opakovaná šablona snímků: malé zeleno-černé logo MENDELU, šedý titulkový pruh, červené titulky a zápatí s názvem, datem a číslem snímku; kulaté modré odrážky. Tyto dekorativní prvky nepředstavují další učivo.

### S07-P001

**Zdroj:** `simulace_systemu_05.pdf` — strana 1/20.

```text
                          Modelovánı́ a simulace 05
                                        v 5.1m



                              Mendelova univerzita v Brně


                               7. února 2022, Brno




(http://www.mendelu.cz)            Modelovánı́ a simulace   7. února 2022   1 / 20
```

### S07-P002

**Zdroj:** `simulace_systemu_05.pdf` — strana 2/20.

```text
Přehled




1   Systémy hromadné obsluhy (SHO)
      Klasifikace prvků systému hromadné obsluhy
      Možnosti analytického řešenı́ stochastického SHO
      Kendalova klasifikace systémů hromadné obsluhy




    (http://www.mendelu.cz)      Modelovánı́ a simulace      7. února 2022   2 / 20
```

### S07-P003

**Zdroj:** `simulace_systemu_05.pdf` — strana 3/20.

```text
Systémy hromadné obsluhy (SHO)


Proces uspokojovánı́ náhodně i hromadně vznikajı́cı́ch požadavků na
obsluhu se nazývá proces hromadné obsluhy.

     Matematické rozpracovánı́ a analyzovánı́ systémů poskytujı́cı́
     hromadnou obsluhu nějakých zařı́zenı́
     Obsluhové zařı́zenı́ poskytujı́cı́ obsluhu určitého druhu
     Mı́sto pojmu zákaznı́ci použı́ván termı́n požadavky na obsluhu“
                                                   ”
     Obsluhové zařı́zenı́ se může skládat z jednoho nebo vı́ce mı́st, na
     kterých se poskytuje konkrétnı́ obsluha.
     Uzel obsluhy



    (http://www.mendelu.cz)       Modelovánı́ a simulace        7. února 2022   3 / 20
```

### S07-P004

**Zdroj:** `simulace_systemu_05.pdf` — strana 4/20.

```text
Systémy hromadné obsluhy (SHO)



SHO je tvořený uzly obsluhy, které poskytujı́ obsluhu požadavkům,
přicházejı́cı́m ve vstupnı́m proudu. Po ukončenı́ obsluhy trvajı́cı́ stanovenou
dobu se uzel obsluhy uvolňuje a realizovaný požadavek odcházı́ ve
výstupnı́m proudu.

     Omezenı́ uzlů obsluhy
     Pokud nenı́ žádný volný uzel, požadavky se řadı́ do fronty
     Může dojı́t k situaci, kdy požadavek opustı́ frontu bez zpracovánı́




    (http://www.mendelu.cz)      Modelovánı́ a simulace       7. února 2022   4 / 20
```

### S07-P005

**Zdroj:** `simulace_systemu_05.pdf` — strana 5/20.

```text
Systémy hromadné obsluhy (SHO)
Obrázek znázorňuje činnost systému v závislosti na čase, kde T1p , . . ., T4p
představujı́ časy vstupu transakce do systému a T1O , . . ., T4O představujı́
časy výstupu transakcı́ z uzlu obsluhy. Silné čáry znázorňujı́ dobu pobytu
transakcı́ ve frontě a v uzlu obsluhy.




    (http://www.mendelu.cz)        Modelovánı́ a simulace       7. února 2022   5 / 20
```

[image/graph] Časový diagram transakcí 1–4. Horní vodorovná čára představuje frontu, střední čas t přibližně 1–11, dolní uzel obsluhy. Příchody přibližně 1,4,5,6; první dvě vstupují do obsluhy bez čekání, další čekají do uvolnění uzlu; odchody přibližně 3,8,10,11. Silné úseky ukazují čekání t_f a obsluhu t_s, spodní šipka celkový čas t_c.

### S07-P006

**Zdroj:** `simulace_systemu_05.pdf` — strana 6/20.

```text
Systémy hromadné obsluhy (SHO)



Systém hromadné obsluhy je vždy tvořen následujı́cı́mi prvky:

     vstupnı́ proud
     fronta
     uzly obsluhy
     výstupnı́ proud




    (http://www.mendelu.cz)      Modelovánı́ a simulace      7. února 2022   6 / 20
```

### S07-P007

**Zdroj:** `simulace_systemu_05.pdf` — strana 7/20.

```text
Systémy hromadné obsluhy (SHO)
Kritéria vstupnı́ho proudu
  1    podle počtu požadavků
          1   omezený
          2   neomezený
  2    podle povahy
          1   deterministický
          2   stochastický
  3    podle druhu obsluhy
          1   stejnorodý - všechny požadavky požadujı́ stejný druh obsluhy
          2   různorodý – požadavky požadujı́ různé druhy obsluhy
  4    podle přı́chodu
          1   jednotlivě
          2   skupinově
  5    podle intenzity vstupu
          1   konstantnı́
          2   proměnlivá
      (http://www.mendelu.cz)         Modelovánı́ a simulace         7. února 2022   7 / 20
```

### S07-P008

**Zdroj:** `simulace_systemu_05.pdf` — strana 8/20.

```text
Systémy hromadné obsluhy (SHO)
Kritéria druhu obsluhy
  1    podle fronty
          1   ohraničené
          2   neohraničené
  2    podle doby zdrženı́
          1   omezený
          2   neomezený
  3    podle způsobu odchodu z fronty
          1   FIFO – prvnı́ přijde, prvnı́ odejde
          2   LIFO – poslednı́ přijde, prvnı́ odejde
          3   SIFO – náhodné pořadı́ odchodů
          4   PRI – podle priorit (atributů)
          5   GE – obecné řazenı́ fronty
  4    podle přednosti položek
          1   slabé
          2   silné
      (http://www.mendelu.cz)          Modelovánı́ a simulace   7. února 2022   8 / 20
```

### S07-P009

**Zdroj:** `simulace_systemu_05.pdf` — strana 9/20.

```text
Systémy hromadné obsluhy (SHO)
Kritéria z pohledu sı́tě SHO

  1    paralelnı́ řazenı́
  2    sériové řazenı́
  3    kombinované řazenı́

Kritéria z pohledu obsluhy SHO
  1    podle povahy doby obsluhy
          1   deterministický
          2   stochastický
  2    podle intenzity obsluhy
          1   konstantnı́
          2   proměnné
  3    podle počtu uzlů obsluhy
          1   proměnný
          2   konstantnı́
      (http://www.mendelu.cz)       Modelovánı́ a simulace   7. února 2022   9 / 20
```

### S07-P010

**Zdroj:** `simulace_systemu_05.pdf` — strana 10/20.

```text
Systémy hromadné obsluhy (SHO)

Při návrhu SHO na sebe narážejı́ dva protichůdné požadavky:

     Zákaznı́k chce čekat co nejkratšı́ dobu, což znamená co největšı́
     kapacitu
     Snaha redukovat náklady a minimalizovat počet uzlů obsluhy

Rozlišujeme tedy dva druhy SHO
Deterministický systém Výskyt jednotlivých vstupů požadavků a jejich
             doba zpracovánı́ jsou deterministické veličiny (linky
             hromadné výroby,...)
Stochastický systém Výskyt jednotlivých vstupů požadavků a doba jejich
              zpracovánı́ jsou náhodnými veličinami (supermarket,...)


    (http://www.mendelu.cz)       Modelovánı́ a simulace       7. února 2022   10 / 20
```

### S07-P011

**Zdroj:** `simulace_systemu_05.pdf` — strana 11/20.

```text
Klasifikace prvků systému hromadné obsluhy




                             Obr. 1: Systém hromadné obsluhy


              x vstup požadavků do systému
              b odmı́tnuté požadavky
              c realizované položky

   (http://www.mendelu.cz)            Modelovánı́ a simulace    7. února 2022   11 / 20
```

[image/graph] Obr. 1: zdroj požadavků → x → systém obsluhy [fronta → uzel] → c; odbočka b před vstupem ukazuje odmítnuté požadavky. Pod frontou t_f, pod uzlem t_s.

### S07-P012

**Zdroj:** `simulace_systemu_05.pdf` — strana 12/20.

```text
Klasifikace prvků systému hromadné obsluhy



Zdroj požadavků

    Ve zdroji požadavků vznikajı́ transakce
    Rozdělenı́ pravděpodobnosti časů mezi vstupy transakcı́ do systému
           exponenciálnı́ rozdělenı́ pravděpodobnosti
           rovnoměrné rozdělenı́ pravděpodobnosti
    Erlangovo rozdělenı́ pravděpodobnosti (popis dále)




   (http://www.mendelu.cz)          Modelovánı́ a simulace   7. února 2022   12 / 20
```

### S07-P013

**Zdroj:** `simulace_systemu_05.pdf` — strana 13/20.

```text
Klasifikace prvků systému hromadné obsluhy

Erlangovo rozdělenı́ pravděpodobnosti, charakterizuje např. životnost
některých elektronických zařı́zenı́

                      𝜆e −𝜆x .(𝜆x)m−1
              f (x) =                 pro x > 0, 𝜆 > 0, m = 1, ..., n
                          (m − 1)!
              f (x) = 0 pro x ≤ 0

Pro m = 1 přejde Erlangovo rozdělenı́ v rozdělenı́ exponenciálnı́ ve tvaru:

                              f (x) = 𝜆e −𝜆x pro x > 0
                              f (x) = 0 pro x ≤ 0

Pro m = 0 platı́: f (x ) = konstanta


    (http://www.mendelu.cz)        Modelovánı́ a simulace    7. února 2022   13 / 20
```

### S07-P014

**Zdroj:** `simulace_systemu_05.pdf` — strana 14/20.

```text
Klasifikace prvků systému hromadné obsluhy


Fronta

Kvantitativnı́ hodnocenı́ fronty je představováno veličinou lf , která udává
počet transakcı́ ve frontě v závislosti na čase.

     střednı́ hodnota E (f )
     maximálnı́ hodnota fmax

V přı́padě omezené délky fronty přistupuje dalšı́ veličina b , která udává
počet neobsloužených transakcı́.




    (http://www.mendelu.cz)         Modelovánı́ a simulace         7. února 2022     14 / 20
```

### S07-P015

**Zdroj:** `simulace_systemu_05.pdf` — strana 15/20.

```text
Klasifikace prvků systému hromadné obsluhy

Uzel obsluhy

Podle počtu současně zpracovávaných transakcı́ je uzel obsluhy dán jednou
nebo vı́ce paralelnı́mi linkami.

     Je charakterizován dobou zpracovánı́ ts dané transakce
     Může být bud’ spolehlivý nebo nespolehlivý

Základnı́ charakteristikou uzlu obsluhy tvořı́ využitı́ uzlu obsluhy S ve
tvaru:
                                         ts
                                    S= i
                                         tc
což je poměr celkového času činnosti obsluhy tis k celkovém času tc .


    (http://www.mendelu.cz)       Modelovánı́ a simulace       7. února 2022   15 / 20
```

### S07-P016

**Zdroj:** `simulace_systemu_05.pdf` — strana 16/20.

```text
Klasifikace prvků systému hromadné obsluhy


Dalšı́ charakteristiky systémů hromadné obsluhy

  1    Počet prvků čekajı́cı́ch ve frontě v daném čase – značı́ se lf .
  2    Počet obsluhovaných prvků (u vı́ce paralelnı́ch linek) – značı́ se ls .
  3    Celkový počet transakcı́ v systému lq : lq = ls + lf .
  4    Střednı́ hodnoty pro uvedené počty transakcı́:
       Lq = E (lq ); Ls = E (ls ); Lf = E (lf )
  5    Doba čekánı́ transakce ve frontě – značı́ se tf .
  6    Doba obsluhy transakce v uzlu obsluhy – značı́ se ts .
  7    Doba existence transakce v systému tq : tq = tf + ts .



      (http://www.mendelu.cz)        Modelovánı́ a simulace         7. února 2022   16 / 20
```

### S07-P017

**Zdroj:** `simulace_systemu_05.pdf` — strana 17/20.

```text
Možnosti analytického řešenı́ stochastického SHO

Možnosti analytického řešenı́ stochastického SHO

Předpokládá se, že pravděpodobnost výskytu vı́ce než jednoho požadavku
na obsluhu je v daném okamžiku nulová. Tyto proudy požadavků se
nazývajı́ ordinárnı́.

     Parametr proudu požadavků 𝜆(t )
     Proud požadavků je stacionárnı́, je-li 𝜆 = konst

Tzn. že pravděpodobnost výskytu určitého počtu požadavků v intervalu
⟨t ; t + Δt ⟩ nezávisı́ na t , ale na intervalu Δt .

Dále budeme uvažovat pouze se stacionárnı́mi Markovovými procesy.


    (http://www.mendelu.cz)     Modelovánı́ a simulace      7. února 2022    17 / 20
```

### S07-P018

**Zdroj:** `simulace_systemu_05.pdf` — strana 18/20.

```text
Možnosti analytického řešenı́ stochastického SHO



Pro matematický popis systému hromadné obsluhy potřebujeme znát
následujı́cı́ informace:

    Informace o přı́chodu zákaznı́ků
    Informace o době obsluhy
    Informace o počtu obsluhových linek
    Informace o zákaznı́cı́ch, kteřı́ nemohou být v době svého přı́chodu
    okamžitě obslouženi




   (http://www.mendelu.cz)      Modelovánı́ a simulace       7. února 2022     18 / 20
```

### S07-P019

**Zdroj:** `simulace_systemu_05.pdf` — strana 19/20.

```text
Kendalova klasifikace systémů hromadné obsluhy


Systémy jsou třı́děny podle třı́ hlavnı́ch hledisek:

  1    Typu stochastického procesu popisujı́cı́ho přı́chod požadavků do
       systému
  2    Zákona rozloženı́ délky obsluhy
  3    Počtu obsluhových linek, jenž jsou zákaznı́kům k dispozici

Informace o těchto třech charakteristikách je zakódována ve tvaru X/Y/n,
kde na mı́stě X a Y jsou velká pı́smena a n je přirozené čı́slo (popř symbol
∞), značı́cı́ počet linek obsluhy.

Význam pı́smen X a Y je vysvětlen v tabulce dále.



      (http://www.mendelu.cz)      Modelovánı́ a simulace      7. února 2022   19 / 20
```

### S07-P020

**Zdroj:** `simulace_systemu_05.pdf` — strana 20/20.

```text
Kendalova klasifikace systémů hromadné obsluhy




                       Obr. 2: charakteristiky Kendalovy klasifikace



   (http://www.mendelu.cz)            Modelovánı́ a simulace          7. února 2022   20 / 20
```

[image/graph] Obr. 2: tabulka Kendallovy klasifikace (označení | X příchody | Y obsluha): M | Poissonův proces, exponenciální rozložení vzájemně nezávislých intervalů | exponenciální doba; E_K | Erlangovo rozložení intervalů (λ,k) | Erlangovo rozložení doby (λ,k); K_N | χ² intervaly (n stupňů volnosti) | χ² doba; D | pravidelné deterministické příchody | konstantní doba; G | obecný případ bez předpokladů | jakékoli rozložení doby; GI | rekurentní proces příchodů | prázdné (pomlčka).

[Zpět na index](index.md)

## S08

**Krok 8. Zdroj:** `cv1.pdf`

**Obsah:** MATLAB, SimPy, mycí linka, pošta.

**Rozsah:** 6 fyzických stran.

[image/graph] Opakovaná šablona cvičení: světle šedé polygonové pozadí, tmavomodré titulky, šedě zvýrazněné ukázky kódu; na titulním snímku logo MENDELU / Provozně ekonomická fakulta s modrými kruhy. Dekorativní prvky nejsou samostatným učivem.

### S08-P001

**Zdroj:** `cv1.pdf` — strana 1/6.

```text
ENC-MS
Modelování a simulace




                        1
```

### S08-P002

**Zdroj:** `cv1.pdf` — strana 2/6.

```text
Projekt - simulace
  pozorování reality -> znalosti
  modelování -> abstrakční model -> simulační model ( SimPy )
  20b, minimum 12b




                                                                2
```

### S08-P003

**Zdroj:** `cv1.pdf` — strana 3/6.

```text
Spojitá simulace - Matlab




                            3
```

### S08-P004

**Zdroj:** `cv1.pdf` — strana 4/6.

```text
Diskrétní simulace - SimPy
  https://simpy.readthedocs.io/en/latest/
  python knihovna pro modelování diskrétních událostí

  modelování real-life procesů (fronta)
  možnost krokování, nebo spuštění "co nejrychleji je to možné" - lze omezeně
  simulovat i spojité události
  Spyder , PyCharm , Google Colab




                                                                                4
```

### S08-P005

**Zdroj:** `cv1.pdf` — strana 5/6.

```text
Diskrétní simulace - SimPy

  Příklad - Mycí linka

      https://colab.research.google.com/drive/1xg1ABHWxwcToMoOURaVHWiFV9
      uWxI5-O?usp=sharing
      příjíždějí auta do mycí linky, omezený počet

  Otázka: V čem se liší prostředí Environment a RealtimeEnvironment ?

  Otázka: Jak je potřeba upravit parametry aby auto každé auto co přijede mělo
  volno?


                                                                                 5
```

**Cíle hypertextových odkazů ve zdroji:**
- <https://colab.research.google.com/drive/1xg1ABHWxwcToMoOURaVHWiFV9uWxI5-O?usp=sharing>

### S08-P006

**Zdroj:** `cv1.pdf` — strana 6/6.

```text
Diskrétní simulace - SimPy
Zkuste obdobně namodelovat následující situaci - Česká pošta:

    pošta má pouze 1 přepážku otevřenou
    každé 2 minuty přijde zákazník
    osoba za přepážkou má dva způsoby jak se se zákazníkem vypořádá:
        pošle ho rovnou pryč (šance 50 %)
        bude se mu věnovat 5 minut

Za jak dlouho se pošta naplní (kapacita 50 zákazníků) pokud osoba za přepážkou
nikoho nepošle rovnou pryč?



                                                                                 6
```

[Zpět na index](index.md)

## S09

**Krok 9. Zdroj:** `cv2_teorie.pdf`

**Obsah:** Python, SimPy, prostředí, procesy, události, zdroje.

**Rozsah:** 10 fyzických stran.

[image/graph] Opakovaná šablona cvičení: světle šedé polygonové pozadí, tmavomodré titulky, šedě zvýrazněné ukázky kódu; na titulním snímku logo MENDELU / Provozně ekonomická fakulta s modrými kruhy. Dekorativní prvky nejsou samostatným učivem.

### S09-P001

**Zdroj:** `cv2_teorie.pdf` — strana 1/10.

```text
ENC-MS
Modelování a simulace


[Jan Havlík ~
xhavlik@mendelu.cz]
Diskrétní simulace




                        1
```

### S09-P002

**Zdroj:** `cv2_teorie.pdf` — strana 2/10.

```text
Datové struktury - Python
  List
     Uchování různých datových typů v kolekci
     Seřazené
     Lze měnit

         x = [1, '2', False]

  Dictionary
     Úložiště klíč-hodnota
     Klíč musí být unikátní
     Lze zanořovat

         x = {"a": 1, "b": False}

                                                2
```

### S09-P003

**Zdroj:** `cv2_teorie.pdf` — strana 3/10.

```text
Funkce - Python
  Znovupoužitelné části kódu, lze volat opakovaně
   def funkce(parametr1, parametr2):
       print(parametr1, parametr2)
       x = parametr1 + parametr 2
       print(f"Soucet hodnot {parametr3} a {parametr2} je {x}")
       return x




                                                                  3
```

**Poznámka ke zdroji:** Ukázka funkce obsahuje `parametr 2` a nedefinovaný `parametr3`; ponecháno podle snímku. Nejde o spustitelný kód bez úprav.

### S09-P004

**Zdroj:** `cv2_teorie.pdf` — strana 4/10.

```text
Třídy - Python
  Šablona pro vytváření objektů v Pythonu
  Podporuje principy OOP

   class Trida:
       def __init__(self, pozdrav):
           self.pozdrav = pozdrav

       def metoda1(self, parametr):
           # Prace s parametrem
           return parametr

   objekt = Trida("ahoj")



                                            4
```

### S09-P005

**Zdroj:** `cv2_teorie.pdf` — strana 5/10.

```text
SimPy
  Knihovna pro simulaci diskrétních událostí
  Modelování reálných procesů apod.
  Hlavní prvky:
      Environment
      Process
      Event
      Resource



                                               5
```

### S09-P006

**Zdroj:** `cv2_teorie.pdf` — strana 6/10.

```text
SimPy Environment
  Kontext, ve kterém probíhá simulace
  Funkce: Stará se o čas simulace a obstarává události

   env = simpy.Environment()




                                                         6
```

### S09-P007

**Zdroj:** `cv2_teorie.pdf` — strana 7/10.

```text
SimPy Procesy
  Definují chování entit v simulaci
  Definována jako generátor (proto se používá yield )
   def process_car(env):
       while True:
           print('Start parking at', env.now)
           yield env.timeout(5)
           print('Start driving at', env.now)
           yield env.timeout(3)




                                                        7
```

### S09-P008

**Zdroj:** `cv2_teorie.pdf` — strana 8/10.

```text
SimPy Eventy
  Diskrétní body v čase, kdy je splněna nějaká podmínka
  Procesy čekají na Eventy (události), aby mohly pokračovat v činnosti
  Spuštění procesu, změna stavu atd.
   import simpy

   def event_semafor(env):
       while True:
           print(f"Semafor je ZELENÝ v {env.now}")
           yield env.timeout(30) # Semafor je zelený po dobu 30 jednotek času
           print(f"Semafor je ORANŽOVÝ v {env.now}")
           yield env.timeout(5) # Semafor je oranžový po dobu 5 jednotek času
           print(f"Semafor je ČERVENÝ v {env.now}")
           yield env.timeout(20) # Semafor je červený po dobu 20 jednotek času

   env = simpy.Environment()
   env.process(event_semafor(env))
   env.run(until=120) # Spustíme simulaci na dobu 120 jednotek času
                                                                                 8
```

### S09-P009

**Zdroj:** `cv2_teorie.pdf` — strana 9/10.

```text
SimPy Resource
  počet linek/přepážek atd.
   garage = simpy.Resource(env, capacity=2)   # Vytvoření garaze pro 2 auta




                                                                              9
```

### S09-P010

**Zdroj:** `cv2_teorie.pdf` — strana 10/10.

```text
SimPy - Příklad - Mycí linka
  https://colab.research.google.com/drive/1xg1ABHWxwcToMoOURaVHWiFV9uWxI
  5-O?usp=sharing

  Otázka: V čem se liší prostředí Environment a RealtimeEnvironment ?

  Otázka: Jak je potřeba upravit parametry aby auto každé auto co přijede mělo
  volno?




                                                                                 10
```

**Cíle hypertextových odkazů ve zdroji:**
- <https://colab.research.google.com/drive/1xg1ABHWxwcToMoOURaVHWiFV9uWxI5-O?usp=sharing>

[Zpět na index](index.md)

## S10

**Krok 10. Zdroj:** `cv2.pdf`

**Obsah:** Úlohy diskrétní simulace České pošty.

**Rozsah:** 3 fyzických stran.

[image/graph] Opakovaná šablona cvičení: světle šedé polygonové pozadí, tmavomodré titulky, šedě zvýrazněné ukázky kódu; na titulním snímku logo MENDELU / Provozně ekonomická fakulta s modrými kruhy. Dekorativní prvky nejsou samostatným učivem.

### S10-P001

**Zdroj:** `cv2.pdf` — strana 1/3.

```text
ENC-MS
Modelování a simulace




                        1
```

### S10-P002

**Zdroj:** `cv2.pdf` — strana 2/3.

```text
Diskrétní simulace - SimPy
Zkuste namodelovat následující situaci - Česká pošta:

    pošta má pouze 1 přepážku otevřenou
    každé 3 minuty přijde zákazník
    před otevřením přepážky už čeká 6 zákazníků
    osoba za přepážkou má dva způsoby jak se se zákazníkem vypořádá:
        pošle ho rovnou pryč (šance 50 %) - pozor na první úkol
        bude se mu věnovat 5 minut



                                                                       2
```

### S10-P003

**Zdroj:** `cv2.pdf` — strana 3/3.

```text
Diskrétní simulace - SimPy

 1. Za jak dlouho se pošta naplní (kapacita 50 zákazníků) pokud osoba za přepážkou
   nikoho nepošle rovnou pryč?

 2. Kolik zvládne odbavit zákazníků osoba za přepážkou pokud pošle zákazníka v 50
   % pryč (průměrně za 20 běhů simulace)?

 3. Kolik přepážek musí pošta minimálně otevřít, aby při příchodu zákazníka každou
    1 minutu , šanci na odmítnutí 20 % a době odbavení 6 minut nedošlo k
   naplnění kapacity po dobu 8h simulačního času?

 4. Jak se změní průběh simulace, pokud místo třídy Environment použijete
     RealtimeEnvironment ?

 5. Bonus: V které části simulace bychom využili Poissonovo rozdělení
    pravděpodobnosti?
                                                                                     3
```

**Poznámka ke zdroji:** U otázky 2 není uveden časový horizont. U otázky 3 není stanoveno, zda má být nepřekročení kapacity zaručeno, nebo pouze pozorováno ve stochastických bězích. Zadání neupřesňuje, zda se do kapacity počítá obsluhovaný zákazník.

**Cíle hypertextových odkazů ve zdroji:**
- <https://numpy.org/doc/stable/reference/random/generated/numpy.random.poisson.html>

[Zpět na index](index.md)

## S11

**Krok 11. Zdroj:** `cv3_random_generators.pdf`

**Obsah:** Generátory náhodných čísel a rozdělení pravděpodobnosti.

**Rozsah:** 15 fyzických stran.

[image/graph] Opakovaná šablona cvičení: světle šedé polygonové pozadí, tmavomodré titulky, šedě zvýrazněné ukázky kódu; na titulním snímku logo MENDELU / Provozně ekonomická fakulta s modrými kruhy. Dekorativní prvky nejsou samostatným učivem.

### S11-P001

**Zdroj:** `cv3_random_generators.pdf` — strana 1/15.

```text
ENC-MS
Modelování a simulace


[Jan Havlík ~
xhavlik@mendelu.cz]
Generátory náhodných čísel




                             1
```

### S11-P002

**Zdroj:** `cv3_random_generators.pdf` — strana 2/15.

```text
Generátory náhodných čísel - motivace
  použití náhodných čísel pro experimenty

      simulace běhu reálných dějů při simulaci

  možné problémy výsledků simulace:

      nekvalitní generátor pseudonáhodných čísel
      špatně zvolené pravděpodobnostní rozložení náhodných veličin




                                                                     2
```

### S11-P003

**Zdroj:** `cv3_random_generators.pdf` — strana 3/15.

```text
Pesudonáhodná čísla
    Posloupnost čísel je náhodná pokud
        neexistuje kratší způsob vyjádření takové posloupnosti, než tato posloupnost
        samotná

Proto nelze žádnou posloupnost vyjádřenou výpočtem označit za náhodnou, ale pouze
za pseudonáhodnou.

    Jak tedy vznikají náhodná čísla?




                                                                                       3
```

### S11-P004

**Zdroj:** `cv3_random_generators.pdf` — strana 4/15.

```text
Generování náhodných čísel:
  Mechanický

      losování, házení kostkami, ...

  Fyzikální

      měření fyzikálního jevu, který nastává náhodně (?)

  Tabulky náhodných čísel

      Tippetova tabulka

  Softwarové algoritmy

      pseudonáhodnost

                                                           4
```

### S11-P005

**Zdroj:** `cv3_random_generators.pdf` — strana 5/15.

```text
Generování pseudonáhodných čísel:
    Většina algoritmů máíá rekurentní tvar:


, kde   je vhodně zvolená počáteční hodnota zvaná seed a F je příslušná funkce.

    Nejrošířenějšími softwarovými generátory jsou kongruenční generátory.




                                                                                  5
```

[image/graph] Rovnice vykreslená jako matematický objekt: $x_{n+1}=F(x_n,x_{n-1},\ldots,x_0)$; $x_0$ je seed.

### S11-P006

**Zdroj:** `cv3_random_generators.pdf` — strana 6/15.

```text
Kongruentní generátory
  Problém - periodicita
  Aditivni (Fibonacciho):
  Mutliplikativní (Lehmerův):
  Smíšený (Lineární kongruentní generátor):




                                              6
```

[image/graph] Rovnice vykreslené jako matematické objekty: aditivní $x_{n+1}=(x_n+x_{n-1})\bmod M$; multiplikativní $x_{n+1}=ax_n\bmod M$; smíšený $x_{n+1}=(ax_n+b)\bmod M$.

### S11-P007

**Zdroj:** `cv3_random_generators.pdf` — strana 7/15.

```text
Kongruentní generátory - příklad
def lcg(seed, a=123456, c=44444, m=500):
    """Lineární kongruentní generátor"""
    state = seed
    while True:
        state = (a * state + c) % m
        yield state

generator = lcg(seed=1)
for _ in range(200):
    print(next(generator))




                                           7
```

### S11-P008

**Zdroj:** `cv3_random_generators.pdf` — strana 8/15.

```text
Kongruentní generátory - požadavky
  Dlouhé posloupnosti bez opakování
  Rychlost algoritmu




                                      8
```

### S11-P009

**Zdroj:** `cv3_random_generators.pdf` — strana 9/15.

```text
Rozložení pravděpodobností
  Pravidlo, kdy se každému jevu popsanému touto veličinou přiřazuje určitá
  pravděpodobnost

      Zobrazení, kdy se každému elementárnímu jevu přiřadí reálné číslo, které
      charakterizuje pravděpodobnost tohoto jevu

  Základní typy rozdělení pravděpodobnosti:

      Rovnoměrné rozložení (Uniform)
      Normální rozložení (Gaussian)
      Binomické rozložení
      Poissonovo rozložení
      Exponenciální rozložení
                                                                                 9
```

### S11-P010

**Zdroj:** `cv3_random_generators.pdf` — strana 10/15.

```text
Rovnoměrné rozložení
  Příklad použití:

      Modelování náhodného výběru z konečné množiny možností, kde je každá
      možnost stejně pravděpodobná
   import numpy as np
   uniform_data = np.random.uniform(0, 1, 1000)




                                                                             10
```

### S11-P011

**Zdroj:** `cv3_random_generators.pdf` — strana 11/15.

```text
Normální rozložení
  Příklad použití:

      Modelování chyb měření, výsledků IQ testů, ...
   import numpy as np
   data = np.random.normal(0, 1, 1000)




                                                       11
```

### S11-P012

**Zdroj:** `cv3_random_generators.pdf` — strana 12/15.

```text
Binomické rozložení
  Příklad použití:

      Počet úspěchů v N pokusech (házení mincí)
   import numpy as np
   data = np.random.binomial(10, 0.5, 1000)




                                                  12
```

### S11-P013

**Zdroj:** `cv3_random_generators.pdf` — strana 13/15.

```text
Poissonovo rozložení
  Příklad použití:

      Modelování počtu událostí v určitém časovém období nebo prostoru, např.
      počet hovorů v call centru za hodinu.
   import numpy as np
   data = np.random.poisson(5, 1000)




                                                                                13
```

### S11-P014

**Zdroj:** `cv3_random_generators.pdf` — strana 14/15.

```text
Exponenciální rozložení
  Příklad použití:

      Modelování doby mezi událostmi v procesu Poissonova rozložení, např.
      čekání na příjezd autobusu.
   import numpy as np
   data = np.random.exponential(1, 1000)




                                                                             14
```

### S11-P015

**Zdroj:** `cv3_random_generators.pdf` — strana 15/15.

```text
15
```

[Zpět na index](index.md)

## S12

**Krok 12. Zdroj:** `CV-KA.pdf`

**Obsah:** Gramatiky, konečné automaty a regulární výrazy.

**Rozsah:** 24 fyzických stran.

### S12-P001

**Zdroj:** `CV-KA.pdf` — strana 1/24.

```text
 Gramatiky, konečné
automaty, reg. výrazy
        Lukáš Junek
```

### S12-P002

**Zdroj:** `CV-KA.pdf` — strana 2/24.

```text
Základní pojmy
• Abeceda (Σ): neprázdná množina symbolů (znaků, písmen)
   • Anglická, německá, česká, ruská
   • Programovací jazyky – anglická + speciální znaky + číslice
• Řetězce (slovo, věta): konečná posloupnost symbolů abecedy
   • Prázdný řetězec je také řetězec
   • Programovací jazyky – speciální slova: !=, <, <=, …
• Jazyk (L): množina všech (neprázdných) řetězců nad abecedou
   • 𝐿 ⊆ ∑∗ (𝐿 ⊆ ∑+ )
   • 𝐿 = 0𝑛 1𝑛 , 𝑛 ≥ 0 = {𝜖, 01,0011,000111, … }
```

**Poznámka ke zdroji:** Text mluví o množině (neprázdných) řetězců, ale příklad zahrnuje ε. Rozlišovat zdrojová tvrzení, nepřepisovat příklad.

### S12-P003

**Zdroj:** `CV-KA.pdf` — strana 3/24.

```text
Gramatiky
• Jednoduchý příklad – oznamovací věta v přirozeném jazyce
   • [věta] ::= [podmět] [přísudek] [předmět]
   • [podmět] ::= Petr
   • [přísudek] ::= vlastní
   • [předmět] ::= počítač
   • [předmět] ::= dům
   •…
• Jazyk je popisován pomocí nonterminálů, terminálů, generujících
  pravidel, počátečního symbolu
```

**Poznámka ke zdroji:** V gramatice je přísudek „vlastní“, v odvození na s. 4 se však používá „má“. Ponecháno jako v materiálu.

### S12-P004

**Zdroj:** `CV-KA.pdf` — strana 4/24.

```text
Gramatiky - definice
• G = (N, T, P, S) nebo (N, Σ, P, S)
   • N je konečná neprázdná množina nonterminálních symbolů
   • T je konečná množina terminálních symbolů
       • 𝑁⋂𝑇 = ∅
   • P je konečná množina produkčních (derivačních, generujících) pravidel
       • 𝑃 ⊆ 𝑁 ∪ 𝑇 ∗ 𝑁 𝑁 ∪ 𝑇 ∗ × (𝑁 ∪ 𝑇)∗
   • S je startovací symbol gramatiky
       • 𝑆∈𝑁
• Generování věty
   • [věta] => [podmět][přísudek][předmět]
       => Petr [přísudek][předmět] => Petr má [předmět]
       => Petr má počítač
```

### S12-P005

**Zdroj:** `CV-KA.pdf` — strana 5/24.

```text
Chomského klasifikace gramatik
• Gramatiky typu 0
   • Na pravidla nejsou kladeny žádné požadavky
   • 𝛼 → 𝛽, 𝛼 ∈ 𝑁 ∪ 𝑇 ∗ 𝑁 𝑁 ∪ 𝑇 ∗ , 𝛽 ∈ 𝑁 ∪ 𝑇 ∗
• Gramatiky typu 1 (Kontextové)
   • 𝛼𝐴𝛽 → 𝛼𝛾𝛽; 𝐴 ∈ 𝑁; 𝛼, 𝛽 ∈ 𝑁 ∪ 𝑇 ∗ ; 𝛾 ∈ 𝑁 ∪ 𝑇 +
• Gramatiky typu 2 (Bezkontextové)
   • 𝐴 → 𝛼; 𝐴 ∈ 𝑁; 𝛼 ∈ 𝑁 ∪ 𝑇 ∗
• Gramatiky typu 3 (Lineární/Regulární)
   • 𝐴 → 𝛼𝐵 ∣ 𝛼; 𝐴, 𝐵 ∈ 𝑁; 𝛼 ∈ 𝑇 ∗
```

### S12-P006

**Zdroj:** `CV-KA.pdf` — strana 6/24.

```text
Konečné automaty, regulární výrazy
• Regulární jazyky lze popsat
   • Konečný automat
      • Popis jazyka pomocí stavového automatu bez paměti
   • Regulární gramatika
      • Popis pomocí gramatických pravidel
   • Regulární výraz
      • Popis jazyka pomocí konkatenací, sjednocení a iterací znaků
```

### S12-P007

**Zdroj:** `CV-KA.pdf` — strana 7/24.

```text
Konečný automat
• Automat definovaný konečnou množinou stavů a přechodových
  pravidel
• M = (Q, Σ, R, s, F)
  • Q je konečná množina stavů
  • ∑ je množina vstupních symbolů (vstupní abeceda)
  • R je konečná množina pravidel
     • 𝑝𝑎 → 𝑞; 𝑝, 𝑞 ∈ 𝑄; 𝑎 ∈ Σ ∪ {𝜀}
  • s je počáteční stav 𝑠 ∈ 𝑆
  • F je množina konečných stavů
```

**Poznámka ke zdroji:** Zdroj zapisuje počáteční stav jako s∈S, ačkoli množinu stavů označuje Q. Bez tiché opravy.

### S12-P008

**Zdroj:** `CV-KA.pdf` — strana 8/24.

```text
Konečný automat
```

[image/graph] Fotografie červené varné konvice a automat se dvěma stavy: počáteční a koncový V (dvojitý ovál), V --zapni--> Z, Z --vypni--> V.

### S12-P009

**Zdroj:** `CV-KA.pdf` — strana 9/24.

```text
Konečný automat
```

[image/graph] Fotografie žlutého automatu na jízdenky. Počáteční/koncový Připraven → Zobrazena cena (druh jízdenky); Zobrazena cena má smyčku provést změny, návrat do Připraven (zrušit) a přechod do Tisk (vhodit mince); Tisk → Připraven (vzít lístek).

### S12-P010

**Zdroj:** `CV-KA.pdf` — strana 10/24.

```text
Příklad – KA semafor
• Stavy: vypnuto, žluté přerušované světlo, červená, červená-žlutá,
  zelená, žlutá
• Přechod v běžném cyklu po určitém čase t
• Řídící systém vydává příkaz k přechodu do přerušované žluté, vypnuta
• Vypnout lze semafor jen z přerušované žluté
• Po zapnutí následuje přerušovaná žlutá
• Po přerušované žluté následuje červená a pak standardní cyklus
• Do přerušované žluté lze přejít pouze z červené
• Počáteční, finální stav je vypnuto
```

### S12-P011

**Zdroj:** `CV-KA.pdf` — strana 11/24.

```text
Příklad – KA reklamace
• Stavy: zaslána reklamace, zkoumání pobočka, zkoumání centrála,
  zasláno nové zboží, zasláno původní zboží
• Počáteční stav je zaslání reklamace
• Jsou-li splněny formální požadavky následuje zkoumání na pobočce
• Je-li uznána, následuje zkoumání na centrále
• Je-li uznána, je zasláno nové zboží
• V případě jakéhokoliv zamítnutí je zasláno původní zboží
• Konečné stavy jsou zaslání nového/původního zboží
```

### S12-P012

**Zdroj:** `CV-KA.pdf` — strana 12/24.

```text
Nedeterministický KA
• Máme definovanou gramatiku G =({S,A,B}, {0,1}, P, S)
```

[image/graph] Gramatika z obrázku: S→0A | 1S; A→0B | 0A | 1A | 1; B→0S | 1B | 0. Počáteční QS, koncový QF. Tabulka: QS: 0→{QA},1→{QS}; QA: 0→{QB,QA},1→{QA,QF}; QB: 0→{QS,QF},1→{QB}; QF: obě prázdné. Graf obsahuje právě tyto hrany, smyčky QS/1, QA/0,1 a QB/1.

### S12-P013

**Zdroj:** `CV-KA.pdf` — strana 13/24.

```text
Nedeterministický KA
```

[image/graph] Tři tabulky determinizačního postupu. První odpovídá s. 12; druhá sjednocuje množiny a přidává QAB, QAF, QSF. Třetí přidává QABSF a QABF. Finální tabulka (stav: 0,1): QS: QA,QS; QA: QAB,QAF; QB: QSF,QB; QF: prázdné,prázdné; QAB: QABSF,QABF; QAF: QAB,QAF; QSF: QA,QS; QABSF: QABSF,QABSF; QABF: QABSF,QABF.

### S12-P014

**Zdroj:** `CV-KA.pdf` — strana 14/24.

```text
Nedeterministický KA
```

[image/graph] Graf k poslední tabulce s. 13, včetně nedosažitelných QB,QSF,QF. Počáteční QS, koncové stavy obsahující F. QF je samostatný bez vstupních hran; přechody odpovídají sloupcům 0/1 tabulky.

### S12-P015

**Zdroj:** `CV-KA.pdf` — strana 15/24.

```text
Nedeterministický KA
M = ({QS,QA,QAB,QAF,QAFB,QABSF}, {0, 1}, q, QS, {QAF,QABF,QABSF})
```

[image/graph] Redukovaný graf po odstranění nedosažitelných stavů. QS: 0→QA,1→QS; QA: 0→QAB,1→QAF; QAB: 0→QABSF,1→QABF; QAF: 0→QAB,1→QAF; QABF: 0→QABSF,1→QABF; QABSF: 0,1→QABSF. Koncové QAF,QABF,QABSF; v textu je varianta názvu QAFB (nesoulad s grafem QABF).

### S12-P016

**Zdroj:** `CV-KA.pdf` — strana 16/24.

```text
Nedeterministický KA – příklad
M = ({QS,QA,QB,QF}, {0, 1}, q, QS, {QF})
```

[image/graph] Nedeterministický automat: start QS, cíl QF. Tabulka (stav: 0,1): QS: {QA,QB},{QF}; QA: {QB,QF},{QA,QF}; QB: {QF},{QB}; QF: {QF},∅. Graf má stejné hrany, včetně smyček QA/1, QB/1, QF/0.

### S12-P017

**Zdroj:** `CV-KA.pdf` — strana 17/24.

```text
Regulární výrazy - definice
• Další možná reprezentace Regulárních jazyků
• RV jsou definovány nad abecedou Σ, 𝑅𝐸 Σ = Σ ∪ {∅, 𝜖, +,∗, (, )}
   1. Základní RV jsou: 𝜖, ∅, 𝛼, 𝑘𝑑𝑒 𝛼 ∈ Σ
   2. Jsou-li E a F RV, pak (E+F), (E∙F) a (E)* jsou RV
   3. Nic jiného není RV
• Dnes se běžně používají RV s rozšířenou definicí, které jsou jednodušší
   • PRE (POSIX Regular Expressions)
   • PCRE (Perl Compatible Regular Expressions)
```

### S12-P018

**Zdroj:** `CV-KA.pdf` — strana 18/24.

```text
Regulární výrazy
• RV pro semafor
  • ( z ( z (t t t t)* v )* v )*
```

[image/graph] Semafor: RV `(z(z(tttt)*v)*v)*`. Graf: V (start/cíl) --z→ PŽ; PŽ --v→ V, --z→ Č; Č --v→ PŽ, --t→ ČŽ; ČŽ --t→ Z; Z --t→ Ž; Ž --t→ Č. Stavové zkratky jsou uvedeny v diagramu.

### S12-P019

**Zdroj:** `CV-KA.pdf` — strana 19/24.

```text
Regulární výrazy
• RV pro reklamaci
   • z + ( s ( z + s ( s + z )))
```

[image/graph] Reklamace: RV `z+(s(z+s(s+z)))`. Graf: ZR --s→ ZP, --z→ ZPZ; ZP --s→ ZC, --z→ ZPZ; ZC --s→ ZNZ, --z→ ZPZ; ZPZ a ZNZ jsou konečné stavy.

### S12-P020

**Zdroj:** `CV-KA.pdf` — strana 20/24.

```text
Regulární výrazy

1*0 (11*+ 011* + 11*011* + 001* + 000* + 11*000* + 11*001* + 011*01* + 011*00* + 11*011*0* + 1*011*1*)
```

[image/graph] Graf shodný s redukovaným automatem s. 15. Nad ním je uveden regulární výraz: `1*0 (11*+ 011* + 11*011* + 001* + 000* + 11*000* + 11*001* + 011*01* + 011*00* + 11*011*0* + 1*011*1*)`. Zápis je přepisem snímku, nikoli nově odvozeným výsledkem.

### S12-P021

**Zdroj:** `CV-KA.pdf` — strana 21/24.

```text
Regulární výraz - příklad
```

[image/graph] Opakovaný obrázek automatu na jízdenky ze s. 9, tentokrát jako zadání převodu na regulární výraz.

### S12-P022

**Zdroj:** `CV-KA.pdf` — strana 22/24.

```text
Regulární výraz - příklad
```

[image/graph] Automat se stavy QS, QAB, QABF, QBF, QB, QF. QS: 0→QAB,1→QF; QAB: 0→QBF,1→QABF; QABF: 0→QBF,1→QABF; QBF: 0→QF,1→QB; QB: 0→QF,1→QB; QF: 0→QF. Start QS, koncové QABF,QBF,QF. Šipky vycházející ze stavů doprava označují konečnost.

### S12-P023

**Zdroj:** `CV-KA.pdf` — strana 23/24.

```text
Převod RV na KA
• ( a + b )* c ( a a + b )* d d*




• ( a + b )* ( c d + d ( a + b)* c ) + ( a + b ) ( a + b )*
```

[image/graph] Dva převody RV na KA. První výraz `(a+b)*c(aa+b)*dd*`: počáteční stav má smyčky a,b, c vede do druhého stavu, ten má smyčku b a dvoukrokový cyklus a,a přes pomocný stav; d vede do koncového se smyčkou d. Druhý výraz `(a+b)*(cd+d(a+b)*c)+(a+b)(a+b)*` je vytištěn vedle grafu, který má počáteční smyčky a,b, větev d do stavu se smyčkami a,b a poté c, druhou větev c a d do společného stavu, z něj a/b do koncového se smyčkami a,b. Pozor: opis druhého výrazu a graf mohou vyžadovat kontrolu vůči originálu (znaménko + a závorky).

### S12-P024

**Zdroj:** `CV-KA.pdf` — strana 24/24.

```text
Příklady RV na KA
• (a+b)(ba* bb* a)*
• a (b+aa)* ba (ab)* aa*
• (ab*a(cd)*) + (baa*)
```

[Zpět na index](index.md)

## S13

**Krok 13. Zdroj:** `SimulaceAModelovaniReadingWeek.pdf`

**Obsah:** Řízené samostudium 2.–6. 11. 2026 a zadání projektu.

**Rozsah:** 1 fyzická strana.

### S13-P001

**Zdroj:** `SimulaceAModelovaniReadingWeek.pdf` — strana 1/1.

```text
Přednáška
Informace k výuce v týdnu od 2. do 6. listopadu 2026 (Řízené samostudium)

V souladu s Nařízením děkana PEF MENDELU č. 09/2026 probíhá výuka předmětu
Simulace a modelování pro studenty prezenční formy studia v týdnu od 2. do 6.
listopadu 2026 distanční formou bez prezenční složky. Výuka má podobu řízeného
samostudia zaměřeného na problematiku digitálních dvojčat a platformy Azure
Digital Twins (ADT). (Poznámka: Výuka pro kombinovanou formu studia probíhá
kontaktně dle platného rozvrhu.)

Cíle samostudia

   •   Pochopit princip digitálních dvojčat jako živých modelů fyzických systémů a
       jejich vztah k simulacím a prediktivnímu řízení.

   •   Seznámit se s architekturou cloudové platformy Azure Digital Twins (modelovací,
       provozní a datová vrstva, integrace).

   •   Porozumět standardním ontologiím (např. RealEstateCore) a modelování
       prostředí pomocí jazyka DTDL (Digital Twins Definition Language) založeného na
       formátu JSON-LD.

   •   Zvládnout principy reprezentace grafu dvojčat (Twin Graph) a základy
       dotazovacího jazyka v ADT.

Studijní podklady

   1. Prezentace k lekci: Azure Digital Twins, dostupná v dokumentech předmětu v
      UIS.

   2. Oficiální dokumentace Microsoft Learn:

          1. https://azure.microsoft.com/cs-cz/products/digital-twins

          2. https://learn.microsoft.com/cs-cz/azure/digital-twins/overview

   3. Referenční ontologie: Ukázky pro modelování chytrých budov.

          1. https://github.com/Azure/opendigitaltwins-smartcities


Cvičení
Definujte oblast a problematiku, kterou se bude váš projekt zabývat. Minimálně půl
stránky A4. Výsledný popis nahrajte do odevzdávárny v UIS.
```

[Zpět na index](index.md)

## S14

**Krok 14. Zdroj:** `AzureDTSimulaceAModelovani.pptx`

**Obsah:** Digitální dvojčata, Azure Digital Twins, DTDL, IoT.

**Rozsah:** 30 snímků.

### S14-P001

**Zdroj:** `AzureDTSimulaceAModelovani.pptx` — snímek 1/30.

```text
Azure Digital Twins  

simulace a digitalizace skutečného světa
```

### S14-P002

**Zdroj:** `AzureDTSimulaceAModelovani.pptx` — snímek 2/30.

```text
Cíle lekce

Pochopit princip digitálních dvojčat 
a jejich využití v simulacích.
Seznámit se se službou Azure Digital Twins (ADT) 
a její architekturou.
Naučit se základní modelování prostředí pomocí DTDL.
Vyzkoušet práci s Azure Digital Twins Explorer.
Diskutovat možné scénáře použití ve výuce a praxi.
```

### S14-P003

**Zdroj:** `AzureDTSimulaceAModelovani.pptx` — snímek 3/30.

```text
Co je digitální dvojče

Digitální dvojče je virtuální model fyzického systému.
Obsahuje nejen statické informace (rozměry, vlastnosti), 
ale i dynamické chování, 
které se mění podle dat z reálného světa.
Díky propojení s fyzickými senzory lze sledovat, 
jak se objekt chová v reálném čase.
```

### S14-P004

**Zdroj:** `AzureDTSimulaceAModelovani.pptx` — snímek 4/30.

```text
Historie pojmu „Digital Twin“

Koncept vznikl na počátku 2000s v NASA, 
kde sloužil pro simulaci kosmických lodí.
V průmyslu se začal používat s rozvojem IoT 
a cloud computingu.
Dnes je digitální dvojče klíčovou technologií 
Průmyslu 4.0 a chytrých měst.
```

**Poznámka ke zdroji:** Historické tvrzení je převzato z prezentace, nikoli samostatně ověřeno externě.

### S14-P005

**Zdroj:** `AzureDTSimulaceAModelovani.pptx` — snímek 5/30.

```text
Příklady využití v praxi

Průmysl: simulace výrobních linek, prediktivní údržba.
Energetika: optimalizace spotřeby, predikce zátěže.
Doprava: řízení toků, údržba infrastruktury.
Chytré budovy: správa teplot, osvětlení, obsazenosti.
Zdravotnictví: simulace nemocnic a toků pacientů.
```

### S14-P006

**Zdroj:** `AzureDTSimulaceAModelovani.pptx` — snímek 6/30.

```text
Co je Azure Digital Twins (ADT)

Azure Digital Twins je cloudová platforma pro tvorbu, 
provoz a správu digitálních dvojčat.
Umožňuje propojit data z IoT zařízení, 
databází a aplikací do jednoho logického modelu.
Model je reprezentován jako graf propojených 
entit a vztahů.
```

### S14-P007

**Zdroj:** `AzureDTSimulaceAModelovani.pptx` — snímek 7/30.

```text
Vztah k simulaci a modelování

Digitální dvojče není jen databáze 
– je to živý model systému.
Na rozdíl od klasických simulací může reagovat 
na aktuální data z prostředí.
Díky tomu se dá využít jak pro simulaci, 
tak pro prediktivní řízení nebo optimalizaci procesů.
```

### S14-P008

**Zdroj:** `AzureDTSimulaceAModelovani.pptx` — snímek 8/30.

```text
Architektura Azure Digital Twins

Modelovací vrstva (DTDL) – definice typů objektů.
Provozní vrstva (Twin Graph) – instance a jejich vztahy.
Datová vrstva (Ingress/Egress) – přenos dat do a z digitálního dvojčete.
Integrace (Event Routes, Functions, AI) – propojení s dalšími službami Azure.
```

### S14-P009

**Zdroj:** `AzureDTSimulaceAModelovani.pptx` — snímek 9/30.

```text
Klíčové pojmy v ADT

Modelovací vrstva (DTDL) – definice typů objektů.
Provozní vrstva (Twin Graph) – instance a jejich vztahy.
Datová vrstva (Ingress/Egress) – přenos dat do a z digitálního dvojčete.
Integrace (Event Routes, Functions, AI) – propojení s dalšími službami Azure.
```

### S14-P010

**Zdroj:** `AzureDTSimulaceAModelovani.pptx` — snímek 10/30.

```text
Digital Twins Definition Language (DTDL)

DTDL je jazyk pro popis digitálních dvojčat založený na JSON-LD.
Definuje vlastnosti, vztahy, příkazy a komponenty objektu.
Například: model „Room“ může mít vlastnost temperature 
a vztah contains k modelu „Sensor“.
Verze 2 a 3 DTDL jsou kompatibilní s Azure Digital Twins.
```

### S14-P011

**Zdroj:** `AzureDTSimulaceAModelovani.pptx` — snímek 11/30.

```text
JSON-LD (JavaScript Object Notation for Linked Data)

formát založený na JSON, který se používá k popisu propojených dat (linked data).
V rámci Azure Digital Twins se využívá k definici modelů v jazyce DTDL
 (Digital Twins Definition Language).

Pomocí JSON-LD lze:
- strukturovaně popsat model digitálního dvojčete (např. budovu, místnost, senzor),
- jednoznačně definovat vztahy mezi objekty,
- zajistit, že data mají sémantický význam (strojově čitelný i lidsky pochopitelný),
- a usnadnit interoperabilitu mezi systémy, různé aplikace chápou stejná data stejně.

Typická definice modelu v DTDL (v JSON-LD) obsahuje klíče jako "@id", "@type", 
"contents", "properties", "relationships", které určují strukturu a chování 
digitálního dvojčete.
```

### S14-P012

**Zdroj:** `AzureDTSimulaceAModelovani.pptx` — snímek 12/30.

```text
Ukázka DTDL modelu
```

[image/graph] Ukázka DTDL (text z obrázku, bez doplnění chybějících klíčů):
```json
{
  "@id": "dtmi:example:Room;1",
  "@type": "Interface",
  "displayName": "Room",
  "contents": [
    { "@type": "Property", "name": "temperature", "schema": "double" },
    { "@type": "Relationship", "name": "contains", "target": "dtmi:example:Sensor;1" }
  ]
}
```

**Poznámka ke zdroji:** Ukázka je opsána přesně z obrázku; neobsahuje klíč @context. Není ověřována jako funkční model v ADT.

### S14-P013

**Zdroj:** `AzureDTSimulaceAModelovani.pptx` — snímek 13/30.

```text
Ontologie v praxi

Ontologie propojují modely do větších celků.
Například ontologie RealEstateCore popisuje budovy, patra, místnosti, senzory, 
zařízení a jejich vztahy.
Použitím standardní ontologie lze snadno sdílet modely mezi různými organizacemi.
```

### S14-P014

**Zdroj:** `AzureDTSimulaceAModelovani.pptx` — snímek 14/30.

```text
Ontologie v praxi

Ontologie propojují modely do větších celků.
Například ontologie RealEstateCore popisuje budovy, patra, místnosti, senzory, 
zařízení a jejich vztahy.
Použitím standardní ontologie lze snadno sdílet modely mezi různými organizacemi.
```

### S14-P015

**Zdroj:** `AzureDTSimulaceAModelovani.pptx` — snímek 15/30.

```text
Převzetí a rozšíření ontologií

Azure Digital Twins umožňuje převzít existující ontologii a přizpůsobit ji.
Například univerzita může vzít RealEstateCore a doplnit modely pro učebny, 
laboratoře a vybavení.
Tento přístup zaručuje kompatibilitu s jinými systémy a snadnější integraci.
```

### S14-P016

**Zdroj:** `AzureDTSimulaceAModelovani.pptx` — snímek 16/30.

```text
Twin Graph (graf dvojčat)

Graf dvojčat tvoří logickou strukturu propojení objektů.
Každé dvojče je uzel, každý vztah je hrana.
Graf lze vizualizovat a dotazovat podobně jako v grafové databázi.
```

### S14-P017

**Zdroj:** `AzureDTSimulaceAModelovani.pptx` — snímek 17/30.

```text
Twin Graph (graf dvojčat)
```

[image/graph] Snímek Azure Digital Twins Explorer: nahoře Query Explorer s dotazem `SELECT * FROM digitaltwins` a tlačítkem Run Query, vlevo Model View se seznamem typů, uprostřed Graph View s barevnými uzly a hranami výrobního procesu (např. Fanning, Winnowing, Grinding, Conching, Moulding; strojové a procesní uzly), vpravo Property Explorer s atributy vybraného dvojčete. Některé identifikátory jsou zkráceny v rozhraní.

### S14-P018

**Zdroj:** `AzureDTSimulaceAModelovani.pptx` — snímek 18/30.

```text
Propojení s IoT

ADT se často propojuje s Azure IoT Hubem, 
odkud přicházejí data ze senzorů.
Každé zařízení má své digitální dvojče, 
které aktualizuje stav v grafu.Události pak mohou vyvolávat akce, 
např. spuštění Azure Functions nebo změnu jiného dvojčete.
```

### S14-P019

**Zdroj:** `AzureDTSimulaceAModelovani.pptx` — snímek 19/30.

```text
Data ingress a egress

Ingress – příjem dat z IoT, API nebo simulátorů.
Egress – odesílání dat do analytiky, databází nebo dashboardů.
Směrování událostí se provádí pomocí Event Routes, 
které určují cílové služby (např. Event Grid).
```

### S14-P020

**Zdroj:** `AzureDTSimulaceAModelovani.pptx` — snímek 20/30.

```text
Dotazovací jazyk

Azure Digital Twins podporuje dotazovací jazyk podobný SQL.
Lze vyhledávat dvojčata podle hodnot, typu i vztahů.
Dotazy se používají pro analýzu, monitorování a řízení.
```

[image/graph] SQL podobný dotaz z obrázku: `SELECT * FROM DIGITALTWINS WHERE temperature > 25`.

### S14-P021

**Zdroj:** `AzureDTSimulaceAModelovani.pptx` — snímek 21/30.

```text
Dotazovací jazyk

Azure Digital Twins podporuje dotazovací jazyk podobný SQL.
Lze vyhledávat dvojčata podle hodnot, typu i vztahů.
Dotazy se používají pro analýzu, monitorování a řízení.
```

[image/graph] Stejný dotaz jako na snímku 20: `SELECT * FROM DIGITALTWINS WHERE temperature > 25`.

### S14-P022

**Zdroj:** `AzureDTSimulaceAModelovani.pptx` — snímek 22/30.

```text
3D Scenes Studio

3D Scenes Studio umožňuje vizualizaci digitálních dvojčat ve 3D prostoru.
Scéna může reprezentovat budovu, továrnu nebo město.
Dvojčata jsou propojena s 3D objekty a mění se podle reálných dat.
```

### S14-P023

**Zdroj:** `AzureDTSimulaceAModelovani.pptx` — snímek 23/30.

```text
3D Scenes Studio
```

[image/graph] Azure Digital Twins Preview, scéna Distribution Center. Vlevo panel Elements: Arm1 (červený stav, Box506 failed) a Arm2 (oranžový). Uprostřed 3D model haly s regály, stroji a robotickými rameny; barevné značky ukazují jejich stavy. Karta Arm1 má záložky State/All properties, Packing Line Efficiency, Box506 failed, ukazatel Hydraulic Pressure 17.5 a Live arm camera s tlačítkem Open link. Vpravo nahoře režimy Build/View, vybrán View, výběr Default; dole ovládání pohledu a zoomu.

### S14-P024

**Zdroj:** `AzureDTSimulaceAModelovani.pptx` — snímek 24/30.

```text
Ukázka scénáře: Chytrá budova

Modelujeme univerzitní budovu:
- Budova obsahuje patra.
- Patra obsahují místnosti.
- Místnosti mají senzory teploty a CO₂.
- Systém sleduje spotřebu energie a komfort.
```

### S14-P025

**Zdroj:** `AzureDTSimulaceAModelovani.pptx` — snímek 25/30.

```text
Integrace s AI a analytikou

Na data z ADT lze aplikovat umělou inteligenci.
Například predikovat budoucí spotřebu energie 
nebo automaticky upravovat provozní parametry.
Pro integraci se často používá Azure Machine Learning 
nebo Azure Synapse Analytics.
```

### S14-P026

**Zdroj:** `AzureDTSimulaceAModelovani.pptx` — snímek 26/30.

```text
Simulace „co kdyby“

Na data z ADT lze aplikovat umělou inteligenci.
Například predikovat budoucí spotřebu energie 
nebo automaticky upravovat provozní parametry.
Pro integraci se často používá Azure Machine Learning 
nebo Azure Synapse Analytics.
```

### S14-P027

**Zdroj:** `AzureDTSimulaceAModelovani.pptx` — snímek 27/30.

```text
Bezpečnost a správa přístupu

Azure Digital Twins využívá Azure Active Directory pro řízení přístupu.
Role určují, kdo může číst, zapisovat nebo spravovat dvojčata.
Je možné také logovat přístupy a auditovat změny v modelech.
```

### S14-P028

**Zdroj:** `AzureDTSimulaceAModelovani.pptx` — snímek 28/30.

```text
Monitoring a ladění

Sledování provozu probíhá přes Azure Monitor 
nebo Application Insights.
Tyto nástroje umožňují sledovat latence, 
chyby, počet zpráv a výkon modelu.
```

### S14-P029

**Zdroj:** `AzureDTSimulaceAModelovani.pptx` — snímek 29/30.

```text
Monitoring a ladění

Sledování provozu probíhá přes Azure Monitor 
nebo Application Insights.
Tyto nástroje umožňují sledovat latence, 
chyby, počet zpráv a výkon modelu.
```

### S14-P030

**Zdroj:** `AzureDTSimulaceAModelovani.pptx` — snímek 30/30.

```text
Limity a výzvy

Náročnost návrhu modelů a ontologií.
Nutnost standardizace mezi různými doménami.
Zatím omezená podpora složitých simulací přímo v ADT.
Zpracování velkých objemů dat může být finančně náročné.
```

[Zpět na index](index.md)

## S15

**Krok 15. Zdroj:** `Skripta.pdf`

**Obsah:** Úplná studijní podpora Modelování a simulace.

**Rozsah:** 185 fyzických stran.

### S15-P001

**Zdroj:** `Skripta.pdf` — strana 1/185.

```text
Mendelova univerzita v Brně
Mendel University in Brno



Provozně ekonomická fakulta
Faculty of Business and Economics



Ústav informatiky
Department of Informatics



Modelování a simulace
Modeling and Simulation




Studijní podpora
verze TeX-07m
upraveno 15.07.2022
Autoři: prof. RNDr. Ing. Jiří Šťastný CSc., Ing. Michal Ježek, Ing. Kamil Staněk
```

[image/graph] Logo MENDELU: čtyři zelené kruhy a černý nápis Mendelova univerzita v Brně. Titulní stránka bilingvně uvádí univerzitu, fakultu, ústav a název studijní podpory.

### S15-P002

**Zdroj:** `Skripta.pdf` — strana 2/185.

```text
Obsah
 1     Úvod do simulace systémů . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .          11

     1.1       Výpočetní prostředky pro simulaci systémů . . . . . . . . . . . . . . . . . . . . .       11

     1.2       Simulační jazyky . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .    12

     1.3       Vymezení pojmu „simulace systémů“ . . . . . . . . . . . . . . . . . . . . . . . .         14

 2     Základy teorie systémů . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .        16

     2.1       Prvek systému . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .     16

     2.2       Prvky se stejným chováním . . . . . . . . . . . . . . . . . . . . . . . . . . . . .       17

     2.3       Charakteristika systému . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .     18

     2.4       Pojem systém . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .      21

     2.5       Okolí systému . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .     21

     2.6       Pojem událost . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .     22

     2.7       Pojem interakce mezi prvky systému . . . . . . . . . . . . . . . . . . . . . . . .        23

     2.8       Chování systému . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .     25

     2.9       Systémy se stejným chováním . . . . . . . . . . . . . . . . . . . . . . . . . . . .       25

 3     Klasifikace prvků systému . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .         27

     3.1       Spojité prvky . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .   27

     3.2       Příklady spojitých prvků: . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .     27

       3.2.1        Implicitní funkce: . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .   27

       3.2.2        Funkční měnič . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .      27

       3.2.3        Diskrétní prvky . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .    28

       3.2.4        Diskrétní integrátor: . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .    28

       3.2.5        Logický prvek NAND . . . . . . . . . . . . . . . . . . . . . . . . . . . . .         29

     3.3       Deterministické a nedeterministické prvky . . . . . . . . . . . . . . . . . . . . .       30

     3.4       Stochastické prvky . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .    30

     3.5       Klasifikace systémů . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .     30

       3.5.1        Spojité systémy . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .    30

                                                      2
```

**Poznámka ke zdroji:** Obsah skript odkazuje na čísla stran posunutá o +1 proti skutečným stránkám PDF u kapitol 1–9. Rozcestník používá skutečné fyzické strany.

### S15-P003

**Zdroj:** `Skripta.pdf` — strana 3/185.

```text
      3.5.2        Logické systémy . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .       30

      3.5.3        Diskrétní systémy . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .     31

      3.5.4        Kombinované systémy . . . . . . . . . . . . . . . . . . . . . . . . . . . . .         31

      3.5.5        Deterministické, nedeterministické a stochastické systémy . . . . . . . . . .         31

    3.6       Petriho sítě . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .   32

      3.6.1        P/T Petriho síť . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .     32

      3.6.2        Pravidla pro uskutečnění přechodu v Petriho síti . . . . . . . . . . . . . . . .      33

      3.6.3        Prioritní přechody . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .      33

      3.6.4        Struktura a vlastnosti Petriho sítí . . . . . . . . . . . . . . . . . . . . . . . .   34

      3.6.5        Konfliktní přechody . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .       34

4     Řešení spojitých systémů . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .         36

    4.1       Zápis diferenciálních rovnic . . . . . . . . . . . . . . . . . . . . . . . . . . . . .     36

    4.2       Analogové počítače . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .       37

    4.3       Lineární operační jednotky . . . . . . . . . . . . . . . . . . . . . . . . . . . . .       37

      4.3.1        Invertor . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .    37

      4.3.2        Sumátor . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .     38

      4.3.3        Integrátor . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .    38

      4.3.4        Derivátor . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .     39

    4.4       Operační jednotky s elektromechanickými prvky . . . . . . . . . . . . . . . . . .          39

      4.4.1        Násobení konstantou – potenciometr na vstupu invertoru . . . . . . . . . . .          39

      4.4.2        Dělení konstantou – potenciometr na výstupu invertoru . . . . . . . . . . . .         40

    4.5       Řešení jednoduchých diferenciálních rovnic . . . . . . . . . . . . . . . . . . . . .       40

      4.5.1        Diferenciální rovnice prvního řádu . . . . . . . . . . . . . . . . . . . . . . .      40

      4.5.2        Diferenciální rovnice druhého řádu . . . . . . . . . . . . . . . . . . . . . .        41

    4.6       Řešení diferenciálních rovnic vyšších řádů . . . . . . . . . . . . . . . . . . . . .       42

      4.6.1        Metoda snižování řádu derivace . . . . . . . . . . . . . . . . . . . . . . . .        42

      4.6.2        Metoda postupné integrace . . . . . . . . . . . . . . . . . . . . . . . . . . .       46

                                                     3
```

### S15-P004

**Zdroj:** `Skripta.pdf` — strana 4/185.

```text
      4.6.3        Kombinace metod postupné integrace a snižování řádu derivace . . . . . . .          48

    4.7       Příklad spojitého systému . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .    49

5     Systémy s diskrétním chováním . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .        52

    5.1       Lexikální analyzátor . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .   52

    5.2       Systémy hromadné obsluhy . . . . . . . . . . . . . . . . . . . . . . . . . . . . .       54

      5.2.1        Klasifikace prvků systému hromadné obsluhy . . . . . . . . . . . . . . . . .        57

      5.2.2        Možnosti analytického řešení stochastického SHO . . . . . . . . . . . . . . .       58

      5.2.3        Kendallova klasifikace systémů hromadné obsluhy . . . . . . . . . . . . . .         58

    5.3       Konečné automaty a jejich reprezentace . . . . . . . . . . . . . . . . . . . . . . .     59

      5.3.1        Krabička . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .    59

      5.3.2        Jednoduchý sekvenční obvod . . . . . . . . . . . . . . . . . . . . . . . . . .      60

      5.3.3        Systém psaní slov . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .   61

      5.3.4        Reprezentace konečného automatu . . . . . . . . . . . . . . . . . . . . . . .       62

    5.4       Jazyky rozpoznatelné konečnými automaty . . . . . . . . . . . . . . . . . . . . .        64

    5.5       Způsoby reprezentace formálních jazyků konečnými automaty . . . . . . . . . . .          65

    5.6       Kritéria pro návrh automatu . . . . . . . . . . . . . . . . . . . . . . . . . . . . .    66

    5.7       Redukce konečného automatu . . . . . . . . . . . . . . . . . . . . . . . . . . . .       66

    5.8       Rozklad množiny stavů Q na ∼ třídy . . . . . . . . . . . . . . . . . . . . . . . .       67

    5.9       Rozklad Q/ ∼ pro automat A zadaný tabulkou . . . . . . . . . . . . . . . . . . .         67

    5.10      Normovaný tvar automatu . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .      69

      5.10.1       Ověření ekvivalence automatů . . . . . . . . . . . . . . . . . . . . . . . . .      71

6     Metody návrhu konečných automatů . . . . . . . . . . . . . . . . . . . . . . . . . . .           74

    6.1       Nedeterministické konečné automaty . . . . . . . . . . . . . . . . . . . . . . . .       74

    6.2       Tvorba deterministického automatu . . . . . . . . . . . . . . . . . . . . . . . . .      76

    6.3       Příklady využití konečných automatů . . . . . . . . . . . . . . . . . . . . . . . .      77

    6.4       Simulace systému pomocí konečného automatu . . . . . . . . . . . . . . . . . . .         77

      6.4.1        Definice konečného automatu . . . . . . . . . . . . . . . . . . . . . . . . .       78

                                                    4
```

### S15-P005

**Zdroj:** `Skripta.pdf` — strana 5/185.

```text
      6.4.2        Implemetace konečného automatu v Matlabu . . . . . . . . . . . . . . . . .           80

    6.5       Systémy s kombinovaným chováním . . . . . . . . . . . . . . . . . . . . . . . .           83

    6.6       Systémy s deterministickým, nedeterministickým a stochastickým chováním . . .             83

7     Gramatiky . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .       84

    7.1       Generativní gramatika . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .     84

    7.2       Chomského hierarchie . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .      86

    7.3       Regulární gramatiky a jazyky . . . . . . . . . . . . . . . . . . . . . . . . . . . .      87

      7.3.1        Vytvoření ekvivalentní gramatiky typu 3 . . . . . . . . . . . . . . . . . . . .      88

      7.3.2        Jazyky rozpoznatelné konečným automatem . . . . . . . . . . . . . . . . . .          89

      7.3.3        Příklad gramatiky . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .    90

    7.4       Příklady aplikace . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .   93

      7.4.1        Příklad gramatiky pro telocentrické chromozomy . . . . . . . . . . . . . . .         93

      7.4.2        Návrh syntaktického popisu . . . . . . . . . . . . . . . . . . . . . . . . . .       94

    7.5       L-Systémy . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .     95

      7.5.1        Příklad zápisu gramatiky . . . . . . . . . . . . . . . . . . . . . . . . . . . .     97

      7.5.2        Aplikace gramatiky ke tvorbě Gosperovy křivky . . . . . . . . . . . . . . .          98

8     Prostředky simulace . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 104

    8.1       Základy Matlabu . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 104

      8.1.1        Základní příkazy MATLABu . . . . . . . . . . . . . . . . . . . . . . . . . . 106

      8.1.2        Zadání aktuálních cest . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 107

      8.1.3        Uložení souboru . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 107

      8.1.4        Otevření souboru . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 108

      8.1.5        Operace s maticemi . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 109

    8.2       Simulink . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 110

      8.2.1        Creating a New Model . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 111

      8.2.2        Editing an Existing Model . . . . . . . . . . . . . . . . . . . . . . . . . . . 111

      8.2.3        Entering Simulink Commands . . . . . . . . . . . . . . . . . . . . . . . . . 111

                                                     5
```

### S15-P006

**Zdroj:** `Skripta.pdf` — strana 6/185.

```text
      8.2.4        Simulink Windows . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 113

      8.2.5        Selecting Objects . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 114

      8.2.6        Blocks . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 115

      8.2.7        Connecting Blocks . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 123

      8.2.8        Building Models . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 130

      8.2.9        Modeling Equations . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 131

9     Řešení typových příkladů . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 134

    9.1       Obrazový přenos . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 134

    9.2       Převod obrazového přenosu . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 134

    9.3       Stavový popis . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 135

    9.4       Identifikace dat . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 136

    9.5       Zadávání pomocí pólů a nul . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 136

    9.6       Převod nul a pólů na stavový popis . . . . . . . . . . . . . . . . . . . . . . . . . 137

    9.7       Převod nul a pólů na obrazový přenos . . . . . . . . . . . . . . . . . . . . . . . . 137

    9.8       Zadávání pomocí stavového popisu . . . . . . . . . . . . . . . . . . . . . . . . . 138

    9.9       Převod stavového popisu na nuly a póly . . . . . . . . . . . . . . . . . . . . . . . 139

    9.10      Převod stavového popisu na obrazový přenos . . . . . . . . . . . . . . . . . . . . 139

    9.11      Nastavení parametrů obrazového přenosu . . . . . . . . . . . . . . . . . . . . . . 140

    9.12      Dopravní zpoždění . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 143

    9.13      Generování spojitého systému . . . . . . . . . . . . . . . . . . . . . . . . . . . . 143

    9.14      Rozklad na parciální zlomky . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 144

    9.15      Výpočet kořenů polynomu . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 145

    9.16      Zobrazení pólů a nul v komplexní rovině . . . . . . . . . . . . . . . . . . . . . . 145

    9.17      Graf frekvenční charakteristiky v komplexní rovině . . . . . . . . . . . . . . . . . 146

    9.18      Logaritmická amplitudová a fázová charakteristika . . . . . . . . . . . . . . . . . 147

    9.19      Přechodová funkce . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 148

    9.20      Impulzní přechodová funkce . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 150

                                                    6
```

### S15-P007

**Zdroj:** `Skripta.pdf` — strana 7/185.

```text
9.21   Odezva systému na budící signál . . . . . . . . . . . . . . . . . . . . . . . . . . 151

9.22   Zobrazení přenosů do společného grafu . . . . . . . . . . . . . . . . . . . . . . . 154

9.23   Způsoby zobrazení hodnot . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 156

9.24   Zobrazení pomocí spektra . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 159

9.25   Zobrazení podle lichoběžníkového pravidla . . . . . . . . . . . . . . . . . . . . . 159

9.26   Návrh zpětné vazby s kompenzátorem . . . . . . . . . . . . . . . . . . . . . . . . 160

9.27   Bloková algebra . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 163

9.28   Převod spojitého přenosu na diskrétní . . . . . . . . . . . . . . . . . . . . . . . . 170

9.29   Změna vzorkovacího času u diskrétního přenosu . . . . . . . . . . . . . . . . . . 170

9.30   Převod diskrétního přenosu na spojitý . . . . . . . . . . . . . . . . . . . . . . . . 171

9.31   Specifikace diskrétního přenosu v DSP formátu . . . . . . . . . . . . . . . . . . 172

9.32   Zadání diskrétního přenosu pomocí funkce TF . . . . . . . . . . . . . . . . . . . 172

9.33   Zadání diskrétního přenosu pomocí funkce SS . . . . . . . . . . . . . . . . . . . 173

9.34   Zadání diskrétního přenosu pomocí funkce ZPK . . . . . . . . . . . . . . . . . . 173

9.35   Zadání náhodných hodnot . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 174

9.36   Výpočet střední hodnoty . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 174

9.37   Směrodatná odchylka, rozptyl . . . . . . . . . . . . . . . . . . . . . . . . . . . . 175

9.38   Vzájemná kovariance . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 176

9.39   Vzájemná korelace . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 176

9.40   Dvojrozměrná vzájemná korelace . . . . . . . . . . . . . . . . . . . . . . . . . . 177

9.41   Výpočet kovarianční matice . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 177

9.42   Matice korelačních koeficientů . . . . . . . . . . . . . . . . . . . . . . . . . . . 178

9.43   Výstupní a stavová kovariance systému s bílým šumem . . . . . . . . . . . . . . . 178

9.44   Diskrétní identifikace pomocí modelu ARX . . . . . . . . . . . . . . . . . . . . . 179

9.45   Diskrétní identifikace pomocí modelu ARMAX . . . . . . . . . . . . . . . . . . 179




                                            7
```

### S15-P008

**Zdroj:** `Skripta.pdf` — strana 8/185.

```text
Intro

     Tato publikace vás seznámí se základy modelování a simulace systémů a uvede vás do
problematiky počítačové simulace. Předtím než začnete číst tuto učební pomůcku a studovat první
kapitolu „Úvod do simulace systému“, je třeba si vymezit základní pojmy a říci oč se jedná.


    Základními pojmy jsou:


systém


     Systém je soubor elementárních (nedělitelných) prvků systému, spojené mezi sebou pomocí
určitých vazeb. Obecně lze systémem nazvat jakoukoliv věc, ať už reálnou či imaginární, složenou
z komponent, které jsou mezi sebou nějak propojené. Může jít například o oblíbené kyvadlo,
počítačový program nebo jadernou elektrárnu.


model


     Model napodobuje systém jiným systémem. V dřívějších dobách se například jednalo o
zjednodušenou zmenšeninu jejíž pomocí se ověřovala funkčnost zařízení nebo některé parametry
projektovaného zařízení. Typický příklad je model automobilu testovaný v aerodynamickém tunelu.
V dnešní době jsou modely nejčastěji virtuální určené pro zkoumání prostřednictvím výpočetní
techniky. Může se jednat o počítačový 3D model automobilu, který je následně podroben simulaci ve
virtuálním aerodynamickém tunelu.


modelování


     Jedná se o proces vytváření modelů systémů. Modelovat lze pouze to co známe a umíme popsat.
Popisovat můžeme například matematicky nebo pomocí formálních jazyků. Důležitý je výběr způsobu
popisu s ohledem na následující simulaci. Při modelování dochází ke zjednodušování popisovaného
systému ze kterého jsou vynechávaná fakta nepodstatné pro konkrétní účel modelu.


simulace


     Cílem simulace je získávání nových znalostí o systému experimentováním s modelem tohoto
systému. Při simulaci napodobujeme reálné situace kterým může být systém vystaven. Simulace může
být v některých případech jedinou (nebo jedinou rozumně dosažitelnou) cestou jak získat informace o
systému nebo procesu, který zkoumáme. Neexistuje jiný způsob, jak získat informace o velkém třesku,
než počítačovou simulací. Nebo simulace jaderného výbuchu je bezpečnější a dostupnější způsob jak
získat data o neřízené štěpné jaderné reakci.

                                                8
```

### S15-P009

**Zdroj:** `Skripta.pdf` — strana 9/185.

```text
                      Realita → Znalosti → Abstraktní model → Simulační model



      Proces kterým se simulace systémů zabývá lze rozdělit do čtyř hlavních kroků. Prvním krokem
je pozorování reality R a případné experimenty se zkoumaným systémem. Výsledkem prvního kroku
jsou znalosti Z jejichž pomocí je systém popsán. Druhým krokem je modelování. Výsledkem je
patřičně zjednodušený abstraktní model AM popsaný jazykem srozumitelným pro simulační model
SM. Třetím krokem je programování simulačního modelu, kde je abstraktní model upraven podle
potřeb simulačního prostředku (v našem případě se bude jednat o Matlab nebo případně Simulink).
Výsledkem je simulační model, který umožňuje model systému „spouštět“ a pozorovat jeho chování
za podmínek definovaných v simulačním programu. Čtvrtým krokem je vlastní simulace nebo jinak
řečeno experimenty. Data získaná simulací přidáváme k předchozím znalostem, s ohledem na nová
data upravujeme abstraktní model a následně i parametry simulačního modelu. Tento proces „zpětné
vazby“ opakujeme dokud nedosáhneme požadovaných výstupních dat. Může se samozřejmě stát, že je
simulace neúspěšná a v tomto případě se musíme vrátit na začátek procesu a začít znovu. I neúspěch
je také výsledek.




                                                9
```

[image/graph] R → Z → AM → SM; zpětná šipka SM → Z (experimenty). Stejné schéma jako cv1_uvod.pdf s. 10 a simulace_systemu_01.pdf s. 5.

### S15-P010

**Zdroj:** `Skripta.pdf` — strana 10/185.

```text
1      Úvod do simulace systémů
      Vznik discipliny simulace systémů na počítačích vyvolaly praktické potřeby aplikované
kybernetiky. Již řadu let se kromě běžných požadavků na výpočty různých úloh objevují zadání úloh
typu: zadavatel chce studovat soustavu, pro kterou má její matematický popis. Chce zjistit, zda je
matematický popis originálu dostatečně věrný, jak jej má upravit a doplnit, jaké má provést zásahy do
systému, jestliže chce, aby se systém chovat tak, jak požaduje. Dalšími běžnými otázkami jsou např.
otázky, nakolik je možno věřit výsledkům, které dostaneme při řešení matematického zápisu systému,
je-li matematický zápis vůbec dostatečný, jak daleko je chování systému od optimálního chování
atd. Tyto kvalitativně nové požadavky mění úlohu programátora i počítače. Programátor se stává
spoluřešitelem úlohy a počítač už není výpočetním prostředkem ve smyslu logaritmického pravítka
nebo kalkulačky, ale stává se modelem originálu vybudovaným na základě matematického popisu
systému. Práce spojená s vytvořením matematického popisu a s jeho realizací na počítači, dostala
název modelování, matematické modelování, kybernetické modelování, simulace systémů apod.

     Podstatným rysem simulace je spojení výpočetní činnosti se studiem systému. Programátor
se stává spolutvůrcem matematického popisu systému, sleduje a účastní se všech rozborů, které by
formálně patřily pouze k úkolům zadavatele. Z uvedeného je zřejmé, že programátor by měl mít
znalosti z fyziky, teorie počítačů, aplikované matematiky. Pro složité úlohy z modelování je optimální
tým pracovníků - programátorů - inženýrů a matematiků. Pro menší úlohy je optimální, je-li zadavatel
úlohy sám programátorem.

     Během let se při modelování systémů hromadila řada poznatků a jejich postupné zobecňování
dalo základ vzniku simulace jako samostatné discipliny v rámci technické kybernetiky.

     Teoretické základy simulace vycházejí z teorie počítačů a jejich programování, z teorie
automatické regulace, pravděpodobnosti a statistiky, numerické matematiky, z teorie stability
diferenciálních rovnic, teorie her, teorie hromadné obsluhy a z dalších teoretických disciplín. Proto
čerpám názvosloví simulace systémů především z těchto oborů a pouze je přizpůsobuji potřebám
simulace.

1.1     Výpočetní prostředky pro simulaci systémů
     Dlouhou dobu bylo modelování systémů doménou analogového počítače. Bylo tomu tak proto,
že tento výpočetní prostředek zajišťoval potřebnou variabilnost při modelování, dovoloval imitaci
různých mezních podmínek, havarijních stavů a hypotetických situací a umožňoval snadné budování a
zdokonalování matematických modelů. Přitom všem bylo programování analogového počítače snadné
a přehledné. Metody analogového programování vytvořili inženýři a celým jeho pojetím vybudovali
optimální způsob komunikace mezi výpočetním prostředkem a uživatelem.

     Toto monopolní postavení analogových počítačů pro potřeby modelování zpočátku neohrozil ani
první nástup masové exploatace číslicových počítačů, poněvadž tento druh výpočetní techniky byl
přes řadu výhod pro potřeby modelování těžkopádný. Programové vybavení číslicových počítačů
budovali především matematici a jeho pojetí bylo vzdálené běžnému inženýrskému uživateli. Ani
přechod od programování ve strojových kódech k programovacím jazykům se v oblasti modelování
markantně neodrazil a stěžejními výpočetními prostředky pro modelování systémů zůstaly zpočátku
nadále analogové počítače.

      Rostoucí rozsah modelovaných soustav a jejich stále dokonalejší identifikace vyžadovaly stále

                                                 10
```

### S15-P011

**Zdroj:** `Skripta.pdf` — strana 11/185.

```text
rozsáhlejší a kvalitnější analogovou techniku. Vznikly však potíže spojené s programováním na
rozsáhlých počítačích jako např. vhodná formalizace programování, operace s měřítky, ladění
(oživování) programů, kompenzace chyb, statické testy atd. Řada potíží byla brzy vyřešena pomocí
moderních metod programování a využitím číslicových počítačů pro přípravu úlohy (statické testy,
nastavování měničů ap.).

     Při řešení rozsáhlých úloh se často ukazovala potřeba opakovaného výpočtu, desítky a stovky
alternativních řešení nebyly vzácností. Bylo zjevné, že je nutno zvýšit rychlost repetičních výpočtů.
V řadě úloh se některé proměnné pohybovaly ve značném rozsahu a byly omezenou rozlišovací
schopností analogových počítačů silně limitovány na úkor celkové přesnosti výpočtu. Tak začaly
vznikat jednotky pracující v tzv. hybridním kódu. Řešení výše uvedených potíží však mělo za
následek růst ceny modernizovaného analogového počítače a s ní i ceny strojového času, který je pro
potřeby modelování vždy neúměrně delší než pro ostatní úlohy.

     Řada úloh jako parciální diferenciální rovnice, algebraické rovnice, statistické úlohy, integrální
rovnice atd. nebyly pro potřeby modelování uspokojivě na analogovém počítači zvládnuty.

     Nasnadě tedy byla otázka spojení výhod číslicového a analogového počítače. Spojením
analogového pojetí standardních bloků a numerického provádění operací v bloku vznikly číslicové
diferenciální analyzátory. Jejich přesnost byla sice vyšší než u klasického analogového počítače, byly
však pomalejší a dražší a tak nenašly širšího uplatnění jako univerzální výpočetní prostředky.
Očekávaného efektu bylo dosaženo až spojením rychlého analogového počítače (iteračního
diferenciálního analyzátoru) s rychlým číslicovým počítačem. Tak vznikla hybridní výpočetní
soustava - hybridní počítač. Z hlediska přístrojového se objevily nové problémy s rychlým přenosem
operačních i řídicích signálů mezi oběma částmi hybridní soustavy, ale díky existenci rychlých
převodníků a multiplexorů byl tento problém vyřešen. Z hlediska hardware hybridní počítač pokryl
beze zbytku všechny požadavky modelování. Na jeho rychlém vývoji měly hlavní podíl nejlépe
financované úseky vědy, kosmický a raketový výzkum. Záhy se však hybridní počítače uplatnily i v
nukleární fyzice, biologii, lékařství apod. Otevřenou otázkou zůstala cena hybridní soustavy.

     Paralelně s modelováním na hybridním počítači se vyvíjelo modelování na číslicovém počítači.
Uživatelé číslicových počítačů brzy zjistili, že forma zadávání úlohy a interpretace výsledků musí být
pro potřeby modelování stejné, jako u analogového počítače – jednoduchá a inženýrská.

     Více než třicet let již vznikají speciální simulační jazyky, které zajišťují modelování dynamických
systémů spojitých (diferenciálních, diferenčních, smíšených) i diskrétních (soustavy s frontami a
omezenou kapacitou propustnosti - hromadná obsluha).

     V minulosti tedy mohly být problémy modelování řešeny na modernizovaném rychlém
analogovém počítači nebo na hybridním počítači. V současné době je tato problematika řešena
pomocí simulačních jazyků na rychlém číslicovém počítači.

1.2    Simulační jazyky
     Cestou, která zabezpečuje vhodný výpočetní prostředek pro simulaci systému byla tvorba
specializovaných programovacích prostředků pro simulaci na číslicových počítačích.               Tyto
programovací prostředky dnes známe pod názvem simulační jazyky. Koncepce simulačních
jazyků vycházejí z uživatelských hledisek a snaží se zabezpečit především tyto vlastnosti jazyka:



                                                  11
```

### S15-P012

**Zdroj:** `Skripta.pdf` — strana 12/185.

```text
 • Umožnit zadávání úlohy pomocí blokových schémat nebo ve tvaru standardně upravených rovnic
   popisujících systém a nebo ve formě smíšené (bloky i rovnice).
 • Poskytovat dostatek vhodně agregovaných bloků (příkazů) využívajících širokého výběru
   numerických metod.
 • Dovolovat zásahy do programu v průběhu řešení. tj. i uvnitř jednoho simulačního běhu. Všechny
   tyto modifikace musí být snadno kontrolovatelné a registrovatelné.
 • Zajistit alespoň minimální automatické zlepšování modelu (iterace) podle zadaných kritérií a
   strategií.
 • Zabezpečit snadnou a jednoznačnou komunikaci mezi uživatelem a počítačem (nové vstupní a
   výstupní prostředky jako světelná pera, klávesnicové vstupy. grafické zobrazovací jednotky atd.
   jsou pro zvýšené nároky na komunikaci zvláště přínosnými).
 • Mít dokonale vybudovanou diagnostiku, která předpokládá „nekvalifikovaného“ uživatele.

     Simulační jazyky jak pro spojité tak pro diskrétní systémy se postupně standardizovaly. Ty,
které vznikly ve druhé polovině šedesátých let. byly již poměrně dokonalé a měly téměř všechny
vyjmenované vlastnosti. Řada jazyků se vyskytuje v několika modifikacích, které většinou respektují
vývoj hardware počítačů, pro který byly původně navrženy. Verze vyvinuté v posledních letech již
předpokládají dostupnost moderních vstupních a výstupních zařízení číslicového počítače. Využití
simulačních jazyků pro výstavbu modelů pracujících v reálném čase bylo však velmi problematické.
Teprve ve spojení se speciálním hardware mají simulační jazyky v „real-time“ modelování své místo.
Jde však o velmi jednoduché, maximálně časově efektivní programové prostředky. V těchto jazycích
jsou použity nejjednodušší integrační formule a formálně jsou blokově orientovány.

     Simulační výpočet spojité soustavy představuje především opakované řešení soustavy
diferenciálních rovnic, kdy se jedno řešení od druhého liší nějakou modifikací programu. Jde o
přestavení rovnic a parametrů. Program musí zajistit snadnost těchto změn. Pokud přicházíme na
počítač s hotovým, definitivním matematickým zápisem a budeme řešit konkrétní zadanou variantu
úlohy, nepotřebujeme simulační jazyk, výhodně použijeme obecný programovací jazyk.

     Vlastní název simulační jazyk bývá chápán nepřesně, lépe by bylo hovořit o simulačním systému.
Vlastní simulační jazyk představuje množinu příkazů pro popis simulovaného systému a řídicí
příkazy pro práci se simulačním modelem. Výkonné jádro programovacího systému tvoří procesor,
který zabezpečuje posloupnost zpracování úlohy, vstupy a výstupy dat. Všimněme si role procesoru
podrobněji. Výčet funkcí, které musí zabezpečit:




                                                12
```

### S15-P013

**Zdroj:** `Skripta.pdf` — strana 13/185.

```text
 • Závěr výpočtu.
 • Výpočet nových proměnných (použití numerické integrační metody).
 • Výstup ve formě tabulky, grafu, obrazu.
 • Obsluha kroku výpočtu a výstupů.
 • Zkouška konvergence implikátorů.
 • Výpočet funkcí a stavových proměnných, včetně iteračního výpočtu implicitních smyček.
 • Načtení parametrů a počátečních podmínek.
 • Třídění a nalezení implicitní smyčky.
 • Výpis programu a výpis chyb.
 • Analýza a překlad.
 • Načtení popisu modelu.

     Vlastní závěr výpočtu jakož i načtení parametrů může představovat „samostatné“ rozsáhlé
výpočty související např. s nadřazenou strategií přestavování modelu (optimalizace, identifikace,
náhodné pokusy atd.). Je vidět, že numerické řešení diferenciálních rovnic je jedním z mnoha úkolů
procesoru simulačního systému. Funkční zásoba reprezentuje vybavení systému standardizovanými
funkčními bloky. Jsou to výše zmíněné integrátory diferenciálních rovnic, funkční měniče (y = f (x))
a funkční generátory (y = f (t)). V této části programového vybavení se nejlépe odráží rozdíl mezi
blokově a „rovnicově“ orientovaným simulačním jazykem.

    Od 60. let vznikla velká řada simulačních jazyků. Nejznámější a nejvíce provozované byly jazyky
CSMP 1130 (pro malý počítač) a CSMP S 360 (pro tehdy velký systém). V důsledku normalizačních
snah vznikl jazyk CSSL a dodnes existuje řada jeho variant a mutací. Lze říci, že všechny spojité
simulační jazyky, které vznikly v posledních dvaceti letech, jsou dokonalé a vyhoví uživatelským
požadavkům. Řada z nich dovoluje výběr deseti i více integračních formulí, včetně specializovaných
a má bohatou funkční zásobu nejrůznějších nelinearit.

1.3    Vymezení pojmu „simulace systémů“
     Obsah pojmů vědeckého jazyka a jejich termínová fixace je vždy záležitostí dohody, i když
ta má většinou „tichý“ charakter. Zvláště v souvislosti s bouřlivým rozvojem vědy a techniky v
posledních desetiletích se však stále častěji opakuje historie, kdy stejnými termíny jsou různými autory
fixovány různé pojmy, či naopak stejné pojmy jsou slovně označovány jednotlivými autory zcela
odlišně. Jediným řešením je v takovém případě pokus o přijetí dohody na základě otevřené diskuse
k základnímu návrhu. Důkazem, že takové řešení je možné, je Dohoda o chápání pojmu „simulace
systémů“, která byla přijata na půdě Komitétu aplikované kybernetiky v roce 1985. Dohoda má
následující znění:

1. Simulace systémů je specifická forma procesu poznání
      Simulaci systémů lze použít při zkoumání objektů i při projektování objektů, ale také při výuce,
   výcviku a v dalších případech sdělování poznatků a hypotéz.

2. Předmětem simulace systémů jsou systémy vymezené na objektech poznání a jejich pohyb (ve
   smyslu jakékoliv změny v čase)
      Předmětem simulace systémů mohou být systémy vymezené na objektech jak existujících, tak

                                                  13
```

### S15-P014

**Zdroj:** `Skripta.pdf` — strana 14/185.

```text
  projektovaných, i systémy, které nemají bezprostřední vztah k objektivní realitě.

3. Základním principem simulace systémů je vyvozování soudů o simulovaném systému pomocí
   experimentů s jeho simulačním modelem
     Metoda experimentů se simulačním modelem odlišuje simulaci systémů od jiných forem procesu
  poznání, a proto považujeme tuto metodu za simulaci systémů v užším slova smyslu. Soudy
  vyvozené na základě jejího použití se uplatňují ve všech fázích iterativně probíhajícího procesu
  simulace systémů. Těmito fázemi jsou:

   • vymezení objektu poznání (vydělením zkoumaného objektu z ostatního světa, resp. stanovením
     požadavků na projektovaný objekt a určením použitelných. dílčích objektů)
   • vymezení simulovaného systému na objektu poznání (volbou hlediska, ze kterého je objekt
     nazírán, a rozlišovací úrovně)
   • vytvoření aktuální představy o simulovaném systému a jeho pohybu (tj. formulace hypotézy o
     zkoumaném systému, resp. zpracování projektu systému a identifikace použitých subsystémů)
   • vytvoření simulačního modelu (tj. jeho návrh a realizace)
   • ověření správnosti simulačního modelu (tj. ověření, zda model odpovídá aktuální představě o
     simulovaném systému a jeho pohybu)
   • ověření pravdivosti simulačního modelu (tj. verifikace hypotézy o zkoumaném systému, resp.
     ověření, zda vyprojektovaný systém splňuje stanovené požadavky a dá se prakticky realizovat)
   • další použití ověřeného simulačního modelu v procesu poznání místo simulovaného systému
     (např. k prognózování, vědecké predikci, optimalizaci projektu, výuce, výcviku apod.).

4. Simulační model je systém, který napodobuje aktuální představu o simulovaném systému a jeho
   pohybu a je vymezen na umělém hmotném objektu vytvořeném nebo přizpůsobeném k tomuto
   účelu.
   Návrh simulačního modelu může, ale nemusí vycházet z matematického popisu (modelu) aktuální
   představy o simulovaném systému a jeho pohybu. Za simulační považujeme pouze takový model,
   který při napodobování pohybu simulovaného systému zachovává stejné uspořádání změn v čase.
   Do třídy simulačních modelů zahrnujeme i jiné modely než modely na počítačích, s výjimkou
   modelů založených na geometrické podobnosti.




                                                14
```

### S15-P015

**Zdroj:** `Skripta.pdf` — strana 15/185.

```text
2     Základy teorie systémů
     Vznik moderní teorie systémů byl vyvolán zejména růstem složitosti technických a ekonomických
objektů a jejich řídicích soustav. Roste obtížnost řešení problémů z oblasti projektování technických
systémů řízení hospodářských soustav. Teorie systémů je pomezní vědní disciplína z oblasti systémové
vědy. Systémová věda je poměrně nová vědní oblast, která se zformovala v období vědeckotechnické
revoluce. Zahrnuje kromě teorie systémů také kybernetiku, systémovou analýzu a syntézu, systémové
inženýrství, operační výzkum a některé další systémové disciplíny. Teorie systémů je v podstatě určitá
zobecněná teorie modelování systémových vlastností hmoty. V současné době se užívá jako základní
metodologický nástroj ve všech ostatních disciplínách systémové vědy. Systémová věda má široký
okruh aplikací jak v technice, tak v oblasti řízení ekonomiky.

     Přesné vymezení předmětu teorie systémů je dosti obtížné. V současné době jde o celkem
rozsáhlou vědní disciplinu. Existuje řada různých názorů na koncepci této teorie, které jsou často
odlišné. Různí autoři mají na předmět teorie systémů různé názory. Nesporně však jde o teorii, která
má do značné míry formální, logicko-matematickou a metodologickou povahu. Předmětem teorie
systémů je studium abstraktních systémů, které mají význam pro analýzu systémových vlastností
hmoty. Analýza systémových vlastností hmoty se zaměřuje obvykle jednak na vyšetřování statických
strukturních vlastností a dále na vyšetřování dynamických vlastností (chování) a složitých kauzálních
vztahů, které se projevují v jejím pohybu. Teorie systémů nám usnadňuje zejména studium množin
různorodých spojení příčin a následků, které se vyskytují v množinách rozmanitých jevů (prvků), jež
na sebe vzájemně působí. Tato teorie vznikla prakticky z pokusů o sjednocení vědeckých pojmů,
principů a modelů, které by mohly posloužit úsilí o zvládnutí dynamických soustav s těsnými a
bohatými vzájemnými vazbami mezi jejich částmi.

     Teorie systémů nám značně usnadňuje řešení složitých technických a ekonomických problémů.
Musíme si však uvědomovat, že jde pouze o nástroj, který může zobrazovat reálné objekty pouze
zjednodušeně. Každý reálný objekt má velmi mnoho vlastností a při komplexním řešení daného
problému lze uvažovat velmi mnoho projevů objektu.

     Každý systémový model může zobrazovat jen poměrně malou část těchto projevů. Proto
obvykle předpokládáme, že faktory, které jsme do systémového modelu nezahrnuli, neovlivňují
vývoj modelovaného procesu do té míry, že naše závěry se stanou nepoužitelnými. Splnění tohoto
předpokladu musíme vždy prověřovat. Obecné systémové modely nejsou proto samy o sobě
dostatečnými nástroji, které by umožňovaly práci s objektivní realitou a vedly k úplnému pochopení
vlastností reálných objektů.

     V našich úvahách budeme vycházet z pojetí obecného kybernetického systému, které vede k
dekompozici zkoumaného systému na prvky a vazby mezi nimi. Toto pojetí je velmi rozšířené v
mnoha vědních oborech a je rovněž blízké technickému pohledu na zkoumané objekty. Pro vymezení
základních pojmů použijeme jednoduchého matematického aparátu (množin, relací, funkcí), jenž
je funkční nejen z hlediska výstavby abstraktních modelů, ale má rovněž význam pro vlastní
programování simulačních modelů, které jsou v podstatě přísně formalizovaným zápisem daným
syntaxí a sémantikou příslušného programovacího jazyka.

2.1    Prvek systému
     Prvky systému jsou obecně elementární, dále nedě1itelné části systému, které představují jeho
rozkladové (dekompoziční) složky. Prostřednictvím prvků popisujeme strukturální vlastnosti systému.

                                                 15
```

### S15-P016

**Zdroj:** `Skripta.pdf` — strana 16/185.

```text
Chování prvků ve vzájemných interakcích, které vyplývají ze struktury systému, určuje chování celého
systému.

    Systém S je tvořen konečnou množinou prvků U definované vzorcem 2.1 kterou nazýváme
universum systému S.
                                   U = {u1, u2, ..., un }                          (2.1)
Libovolný prvek systému ui ∈U je vymezen následujícími atributy:

  a) množina X(ui ) = {xi1 , xi2, ..., xiki } vstupních proměnných prvku ui
 b) množina S(ui ) = {si1 , si2, ..., sili } stavových proměnných prvku ui
  c) množina Y (ui ) = {y1i , y2,
                               i        i
                                  ..., ymi } výstupních proměnných prvku ui
 d) množiny určující obory hodnot vstupních, stavových a výstupních proměnných - tzv. abecedy
    vstupních, stavových a výstupních proměnných.
  e) množiny kombinací hodnot vstupních, stavových a výstupních proměnných - tzv. vstupní,
     stavové a výstupní prostory prvku ui :
     ΩI (ui ) = {(xi1 , xi2, ..., xiki )} vstupní prostor prvku ui
     ΩS (ui ) = {(si1 , si2, ..., sili )} stavový prostor prvku ui
     ΩY (ui ) = {(y1i , y2,
                          i
                             ..., ymii
                                        )} výstupní prostor prvku ui
     Prvky těchto prostorů nazýváme vstupní, stavové a výstupní vektory prvku ui , které jsou
     reprezentovány uspořádanými q-ticemi (q = ki , resp. li , resp. mi ) prvků abeced vstupních,
     stavových a výstupních proměnných prvku ui .
  f) Časová množina Ti . Prvky této množiny t∈Ti reprezentují časové okamžiky, ve kterých se mění
     hodnoty vstupních, stavových a výstupních proměnných prvku ui .
 g) Dvojice zobrazení, která popisuje změny stavových a výstupních vektorů prvku ui v čase (obecně
    hodnoty stavových a výstupních proměnných prvku ui čase t2 závisejí na hodnotách vstupních
    a stavových proměnných v čase t1 , přičemž t2 ≥ t1 ):
                                   ΩI (ui ) × ΩS (ui ) × Ti → ΩO (ui ) × Ti                       (2.2)
                                   ΩI (ui ) × ΩS (ui ) × Ti → ΩS (ui ) × Ti                       (2.3)
      Dvojici zobrazení, popisujících změny stavových a výstupních vektorů prvku ui označíme
      symbolem zi a nazveme chováním prvku ui . Zobrazení zi specifikují funkční obsah prvku ui
      a proto je můžeme chápat jako sémantiku prvku ui .

2.2     Prvky se stejným chováním
    Nyní stanovíme podmínky, za kterých můžeme pokládat chování zi prvku ui a chování zj prvku
uj za stejné.

     Vyjdeme-li z definice chování prvku, pak je podmínkou pro shodnost chování dvou prvků ui a uj
shodnost zobrazení zi a zj . Tato podmínka však implikuje shodnost definičních oborů a oborů hodnot
zobrazení zi a zj . Z hlediska modelování, kdy je volba konkrétních kódování podnět ů, stavů, či reakcí
prvků závislá na prostředí, v němž model vytváříme, je tato implikace příliš omezující. Abychom toto
omezení odstranili, musíme nejdříve transformovat vstupní, výstupní a stavový prostor prvku ui tak,
aby byl shodný s příslušným prostorem prvku uj a teprve pak můžeme srovnávat jejich chování.

      Označme symbolem |A| počet prvků množiny A a uvažujme dva prvky ui a uj systému S, o

                                                   16
```

### S15-P017

**Zdroj:** `Skripta.pdf` — strana 17/185.

```text
nichž předpokládáme, že |X(ui )| = |X(uj )| , |S(ui )| = |S(uj )| a |Y (ui )| = |Y (uj )| , tj., že
vstupní, stavové a výstupní vektory prvku ui mají stejný počet složek jako vstupní, stavové a výstupní
vektory prvku uj . Dále předpokládejme existenci bijektivních zobrazení φij , δij , ψij , τij
(bijekce znamená „vzájemně jednoznačné zobrazení na“):
                                          φij : ΩI (ui ) → ΩI (uj )                               (2.4)
                                          δij : ΩS (ui ) → ΩS (uj )                               (2.5)
                                          ψij : ΩO (ui ) → ΩO (uj )                               (2.6)
                                                τij : Ti → TI (uj )                               (2.7)
Zobrazení φij , δij , ψij lze vytvářet na základě korespondence abeced vstupních, stavových a
výstupních proměnných prvků ui a uj jejichž prostřednictvím jsou kódovány vstupy, stavy a výstupy
prvků systému.


      Zobrazení τij zachovává uspořádání, tzn., že pro libovolné t1 , t2 ∈ Ti pro které platí t2 ≥ t1 ,
je τij (t2 ) ≥ τij (t1 ).


     Nechť zi je chování prvku ui , zj je chování prvku uj a nechť zobrazení φij , δij , ψij jsou
bijektivní zobrazení definovaná mezi vstupním, stavovým a výstupním prostorem prvku ui a prvku
uj a τij je prosté zobrazení definované mezi časovými množinami Ti a Tj . Prvky ui a uj mají stejné
chování, což se značí zi ≡zj , jestliže pro každý prvek [x, s, t] definičního oboru zobrazení zi a jeho
obraz [y, t1 ], resp. [s, t2 ] v zobrazení zj platí:
                                [φij (x), δij (s), τij (t)] → [ψij (x), τij (t1 )]                (2.8)
                                [φij (x), δij (s), τij (t)] → [δij (s), τij (t2 )]                (2.9)


2.3      Charakteristika systému

     Mějme systém S obsahující prvky u1 , u2 , . . . , un , které tvoří univerzum U systému S.
Jsou-li ui a uj dva libovolné prvky systému S, zajímá nás, zda je chování prvku ui závislé na
chování prvku uj . Nejdříve zodpovíme otázku „přímé závislosti“ definováním vazeb mezi prvky
systému realizovaných propojením některých vstupních proměnných prvku ui s některými výstupními
proměnnými prvku uj .


     Nechť X(ui ) je množina vstupních proměnných prvku ui a Y (uj ) je množina výstupních
proměnných prvku uj . Propojení prvku ui s prvkem uj lze popsat jako binární relaci Rij která
je definovaná takto:


       Rij = {(xik , ylj )} ; vstupní proměnná xik prvku ui je propojena s výstupní proměnnou ylj prvku
uj .


       Příklad binární relace Rij pro prvky ui a uj je na obrázku č.2.1.


       Výsledné relace jsou patrné ve vzorcích 2.10 - 2.12

                                                       17
```

### S15-P018

**Zdroj:** `Skripta.pdf` — strana 18/185.

```text
                                        obr. 2.1: Příklad binární relace




                              Rij = {(xi1 , y2j ), (xi2 , y3j ), (xi3 , y4j ), (xi4 , y5j )}     (2.10)
                              Rii = ∅                                                            (2.11)
                              Rjj = {(xj1 , y5j )}                                               (2.12)
Dále budeme předpokládat, že libovolná vstupní proměnná může být propojena nanejvýš s jedinou
výstupní proměnnou. Tento předpoklad vylučuje možnost vzniku konfliktních situací při interakci
prvků. Relace Rij potom implikuje existenci funkce fij : Xj (ui ) → Yi (uj ), kde:
                   Xj (ui ) ⊆ X(ui ); Xj (ui ) = {xik ; (xik , ylj ) ∈ Rij pro všechna ylj }     (2.13)
                    Yi (uj ) ⊆ Y (uj ); Yi (uj ) = {ylj ; (xik , ylj ) ∈ Rij pro všechna xik }   (2.14)
                                       fij (xik ) = {ylj ; (xik , ylj ) ∈ Rij }                  (2.15)
Funkce fij představuje zobrazení na množinu Yi (uj ). Množina Xj (ui ) reprezentuje ty vstupní
proměnné prvku ui jejichž prostřednictvím chování prvku ui přímo závisí na chování prvku uj .
Množina Yi (uj ) reprezentuje ty výstupní proměnné prvku uj které přímo ovlivňují chování prvku ui .

    Pro počet prvků množiny Xj (ui ) a Yi (uj ) platí: |Xj (ui )| ≥ |Yi (uj )|

     Je-li Yi (uj . ) = ∅, pak také Xj (ui. ) = ∅, což znamená, že prvek ui není propojen (není přímo
závislý) s prvkem uj . Je-li i = j , pak Yi (uj . ) ̸= ∅ implikuje propojení prvku ui se sebou samým.
Tento specifický typ propojení prvku ui se nazývá jednoduchá zpětná vazba prvku ui .

    Propojení dvou prvků se dá snadno rozšířit na propojení všech prvků systému:


 • množina všech vstupních proměnných prvků systému
   X = ∪X(ui ) pro i ∈ ⟨1; n⟩                                                                    (2.16)
 • množina všech výstupních proměnných prvků systému
   Y = ∪Y (ui ) pro i ∈ ⟨1; n⟩                                                                   (2.17)

Relace R, která definuje propojení vstupů a výstupů všech prvků univerza U , se nazývá

                                                           18
```

[image/graph] Obr. 2.1: binární relace; dva bloky ui, uj, výstupy uj y2–y5 vedou na vstupy ui x1–x4, y5 se navíc vrací na vstup uj x1; ui má vlastní výstupy a externí vstup. Relace jsou vypsány pod obrázkem.

### S15-P019

**Zdroj:** `Skripta.pdf` — strana 19/185.

```text
charakteristika systému a je definována vzorcem č. 2.18.
 R = {(xik , ylj ); xik ∈X(ui ), ylj ∈ Y (uj ) pro i, j ∈ ⟨1; n⟩, 1 ≤ k ≤ ki , 1 ≤ l ≤ lj a (xik , ylj ) ∈ Rij }
                                                                                                           (2.18)
Charakteristiku systému R lze vyjádřit pomocí binární relace Rij vzorcem 2.19
                                                    R = ∪Rij pro i, j ∈ ⟨1; n⟩                                                               (2.19)
Charakteristika systému popisuje strukturu systému na nejnižší úrovni jeho dekompozice. Často
se charakteristika systému udává ve tvaru tzv. incidenční matice, která představuje maticovou
reprezentaci binární relace.

     Příklad:

    Mějme systém, znázorněný na obrázku č.2.2. Budeme předpokládat, že vstupní a výstupní
proměnné jednotlivých prvků systému jsou indexovány zleva doprava.




                                                       obr. 2.2: Příklad systému



     Univerzum systému : U = {u1 , u2 , u3 , u4 , u5 }

     Množiny vstupních a výstupních proměnných prvků systému :
                       X(u1 ) = {x11 , x12 , x13 , x14 }                                 Y (u1 ) = {y11 }
                       X(u2 ) = {x21 , x22 }                                             Y (u2 ) = {y12 , y22 }
                       X(u3 ) = {x31 , x32 }                                             Y (u3 ) = {y13 , y23 , y33 }
                       X(u4 ) = {x41 }                                                   Y (u4 ) = {y14 , y24 }
                       X(u5 ) = {x51 }                                                   Y (u5 ) = {y15 , y25 }

     Charakteristika systému:



        R = {(x11 , y12 ), (x13 , y24 ), (x14 , y33 ), (x21 , y15 ), (x31 , y25 ), (x22 , y22 ), (x32 , y11 ), (x41 , y23 ), (x51 , y13 )}

                                                                       19
```

[image/graph] Obr. 2.2: pět bloků u1 nahoře, u2/u3/u4 uprostřed, u5 dole, se směrovými propoji a zpětnými vazbami; přesné indexy a R jsou vypsány pod obrázkem. Stejné schéma je v simulace_systemu_02.pdf s. 20.

### S15-P020

**Zdroj:** `Skripta.pdf` — strana 20/185.

```text
Důležité jsou rovněž otázky strukturální podobnosti systémů. Tato problematika vede někdy pouze
k vyšetřování existence, resp. neexistence strukturální vazby mezi prvky daného systému. Z toho
důvodu se zavádí abstraktnější vymezení pojmu propojení prvků systému, popsané relací R ⊆ U 2 ,
která je definována takto:
R = {(ui , uj ); ui , uj ∈ U a existuje prvek r ∈ R tak, že r = (xik , ylj ), kde xik ∈ X(ui ), ylj ∈ Y (uj )}
Relace R určuje takové dvojice prvků systému, mezi nimiž existuje vazba. Pro předchozí příklad
systému má relace R následující podobu:
        R = {(u1 , u2 ), (u1 , u4 ), (u1 , u3 ), (u2 , u5 ), (u3 , u5 ), (u2 , u2 ), (u3 , u1 ), (u4 , u3 ), (u5 , u3 )}

2.4     Pojem systém
      Systémem S rozumíme dvojici: S = (U, R)

      kde U je univerzum systému S a R je charakteristika systému S.

      Atributy jednotlivých prvků systému určují atributy celého systému S následujícím způsobem:

 • množina všech vstupních proměnných prvků systému
   X = ∪X(ui ) pro i ∈ ⟨1; n⟩                                                                                              (2.20)
 • množina všech výstupních proměnných prvků systému
   Y = ∪Y (ui ) pro i ∈ ⟨1; n⟩                                                                                             (2.21)
 • množina stavových proměnných všech prvků systému
   S = ∪S(ui ) pro i ∈ ⟨1; n⟩                                                                                              (2.22)
 • chování všech prvků systému S
   Z = ∪Zi pro i ∈ ⟨1; n⟩                                                                                                  (2.23)
 • časová množina systému S
   T = ∪Ti pro i ∈ ⟨1; n⟩                                                                                                  (2.24)

2.5     Okolí systému
     Pod pojmem okolí systému budeme rozumět takovou entitu, která je zdrojem podnětů na systém
a která přijímá reakce systému na tyto podněty. Okolí systému S značíme symbolem u0 a v některých
případech je považujeme za prvek univerza systému S, tj. u0 ∈ U .

      Okolí systému je charakterizováno následujícími atributy:

a) množina V = {v1, v2, ..., vp } vstupních proměnných celého systému S
b) množina W = {w1, w2, ..., wq } výstupních proměnných celého systému S
c) prvky množiny V nabývají hodnot z množiny I, která se nazývá vstupní abeceda systému
d) prvky množiny W nabývají hodnot z množiny O, která se nazývá výstupní abeceda systému
e) vektor (v1, v2, ..., vp ) hodnot ze vstupní abecedy I, tj. podnět z okolí na systém
f) vektor (w1, w2, ..., wq ) hodnot z výstupní abecedy O , tj. reakce systému na podnět
g) ΩI (u0 ) = {(v1, v2, ..., vp )} prostor podnětů

                                                              20
```

### S15-P021

**Zdroj:** `Skripta.pdf` — strana 21/185.

```text
h) ΩO (u0 ) = {(w1, w2, ..., wq )} prostor reakcí .

Strukturu propojení okolí u0 a systému S zachycuje obrázek č. 2.3.




                                          obr. 2.3: Okolí systému S



     Mějme množinu vstupních proměnných všech prvků systému X a množinu výstupních
proměnných všech prvků systému Y . Pak relace QI ⊆ X × V popisuje strukturu vstupní vazby mezi
okolím a systémem následujícím způsobem: r ∈ QI , r = (xik , vj ), vstupní proměnná xik ∈ X(ui )
prvku ui je ztotožněna se vstupní proměnnou vj ∈ V systému S.

    Obdobně relace: Q0 ⊆ W × Y popisuje strukturu výstupní vazby mezi systémem a okolím tímto
způsobem: r ∈ QO , r = (wi , ylj ), výstupní proměnná wi ∈ W systému S je ztotožněna s výstupní
proměnnou ylj ∈ Y (uj ) prvku uj .

      Strukturu vzájemné vazby systému S a okolí u0 popisuje binární relace Q = QI ∪ Q0 .

     Analogicky s definicí relace R můžeme definovat abstraktnější relaci Q0 ⊆ (U ∪ {u0 })
následujícím způsobem:
 Q = {(ui , uj ); ui , uj ∈ (U ∪{u0 }) a existuje prvek r ∈ Q tak, že r = (xik , vj ),
                                                                                                    (2.25)
  kde xik ∈ X(ui ), vj ∈ V pro uj = u0 a r = (wi , ylj ), kde wi ∈ W, ylj ∈ Y (uj ) pro ui = u0 }


2.6     Pojem událost
    Pod pojmem událost budeme rozumět nejen změnu stavu prvku (hodnoty některé stavové
proměnné prvku), ale také změnu hodnoty vstupní nebo výstupní proměnné prvku v určitém časovém
okamžiku.

      Nechť U je univerzum systému a pro každý prvek ui ∈ U je ΩI (ui ), resp. ΩS (ui ), resp.
ΩO (ui ) vstupní, resp. stavový, resp. výstupní prostor a nechť Ti ⊆ ⟨0; ∞) je časová množina prvku
ui . Označíme:



                                                      21
```

[image/graph] Obr. 2.3: kruh okolí u0 kolem obdélníku S, uvnitř ui a uj; vnější vstupy v1…vp směřují dovnitř a výstupy w1…wq ven. Vyznačeny vazby okolí na konkrétní vstup a výstup prvků.

### S15-P022

**Zdroj:** `Skripta.pdf` — strana 22/185.

```text
 • množinu vstupních událostí prvku ui
                                           eI (ui ) ⊆ ΩI (ui ) × Ti                           (2.26)
 • množinu stavových událostí prvku ui
                                          eS (ui ) ⊆ ΩS (ui ) × Ti                            (2.27)
 • množinu výstupních událostí prvku ui
                                          eO (ui ) ⊆ ΩO (ui ) × Ti                            (2.28)

Pak lze chování prvku ui které je popsané dvojicí zobrazení:
                                ΩI (ui ) × ΩS (ui ) × T → ΩS (ui ) × Ti                       (2.29)
                                ΩI (ui ) × ΩS (ui ) × T → ΩO (ui ) × Ti                       (2.30)
interpretovat následujícím způsobem:

 • vstupní a (nebo) stavová událost prvku ui v čase t1 generuje stavovou událost prvku ui v čase t2
 • vstupní a (nebo) stavová událost prvku ui v čase t1 generuje výstupní událost prvku ui v čase t2

Přitom platí: t1 , t2 ∈ Ti a t2 ≥ t1 .

2.7    Pojem interakce mezi prvky systému
     Uvědomíme-li si, že existence určitých strukturálních vazeb, které jsou realizovány ztotožněním
vstupních proměnných prvku ui s výstupními proměnnými prvku uj má za následek ztotožnění
vstupních událostí prvku ui s výstupními událostmi prvku uj , pak chování prvku ui v určitém
časovém okamžiku je určeno dvěma následujícími faktory:

 • historií chování prvku, reprezentovanou stavovými proměnnými (hodnotami těchto stavových
   proměnných) daného prvku
 • interakcemi s jinými prvky systému, resp. s okolím systému u0 realizovanými skládáním
   vstupních událostí daného prvku z výstupních událostí těch prvků systému, se kterými má tento
   prvek strukturální vazby.

Dále upřesníme pojem skládání vstupní události prvku ui z výstupních událostí těch prvků, které
jsou zdrojem interakcí určujících chování prvku ui . Ve zobecněném pohledu pojem skládání událostí
umožní vyjádřit povahu závislosti chování systému na struktuře systému.

      Nechť R je relace popisující strukturální vazby mezi prvky systému a nechť pro ui , uj ∈ U je
(ui , uj ) ∈ R. Dále nechť Yi (uj ) = ∅, resp. Xj (ui ) = ∅ je podmnožinou vstupních proměnných
prvku ui , resp. výstupních proměnných prvku uj , nad nimiž jsou realizovány strukturální vazby
mezi prvkem ui a uj . Tyto vazby popisuje zobrazení:
                                         fij : Xj (ui ) → Yi (uj )                            (2.31)
Dále uvažujeme:
                                             Tij ⊆ Ti ∩ Tj                                    (2.32)
kde Ti , resp. Tj je časová množina prvku ui resp. uj a předpokládejme, že Tij ̸= ∅ . Množina Tij
obsahuje časové okamžiky, ve kterých dochází k interakcím mezi prvkem ui a prvkem uj ztotožněním

                                                    22
```

### S15-P023

**Zdroj:** `Skripta.pdf` — strana 23/185.

```text
vstupních proměnných x ∈ Xj (ui ) prvku ui s výstupními proměnnými y ∈ Yi (uj ). Označme dále:

 • stavový prostor vstupních proměnných prvku ui
                        ΩIj (ui ) = {(xi1 , xi2 , ..., xim ); xik ∈ Xj (ui ), k ∈ ⟨1; m⟩}        (2.33)
 • stavový prostor výstupních proměnných prvku uj
                         ΩOi (uj ) = {(yj1 , yj2 , ..., yjn ); yjk ∈ Yi (uj ), k ∈ ⟨1; n⟩}       (2.34)

Nad těmito prostory můžeme definovat vstupní a výstupní události tvořící takové složky vstupních a
výstupních událostí prvku ui a uj které jsou určeny propojením fij prvku ui a ui Množinu vstupních
událostí prvku ui lze zapsat:
                                       eIj (ui ) ⊆ ΩIj (ui ) × Tij                           (2.35)
a množinu výstupních událostí prvku uj lze zapsat:
                                        eOi (uj ) ⊆ ΩOi (uj ) × Tij                              (2.36)
Pomocí množin událostí eIj (ui ) a eOi (uj ) se dá přesně vymezit význam pojmu interakce mezi dvěma
prvky systému následujícím způsobem:

      Množiny událostí eIj (ui ) a eOi (uj ) jsou tvořeny těmi složkami vstupních událostí prvku ui a
výstupních událostí prvku uj , které jsou ztotožněny zobrazením fij . Pro každé t ∈ Tij , pro něž
nastane vstupní událost α ∈ eIj (ui ), kde α = (s, t), existuje výstupní událost β ∈ eOi (uj ), kde β =
(s′ , t) taková, že každá složka xik ∈ Xj (ui ) vstupního vektoru s∈ΩI j(ui) je totožná s odpovídající
složkou yjk ∈ Yi (uj ) výstupního vektoru s′ ∈ ΩOi (uj ) , pro kterou platí:
                                               yjk = fij (xik )                                  (2.37)
Uspořádaná trojice prvků (s, s′ , t), kde s ∈ ΩIj (ui ), s′ ∈ ΩOi (uj ), t ∈ Tij se nazývá interakcí
prvku ui s prvkem uj v čase t. Je-li tedy v čase t ∈ Tij vstupním vektorem prvku ui vektor x =
(x1, x2, ..., xpi ) a výstupním vektorem prvku uj vektor y = (y1, y2, ..., yqj ), pak všechny složky xik
vektoru x, pro něž platí xik ∈ Xj (ui ), mají stejnou hodnotu jako ty složky yjk ∈ Yi (uj ) vektoru y ,
které jsou obrazem proměnných xik v zobrazení fij . Lze tedy říci, že hodnoty všech složek vstupního
a výstupního vektoru, které jsou ztotožněny prostřednictvím zobrazení fij , popisují interakci prvku
ui s prvkem ui v čase t .

    Aplikujme tento postup na všechny prvky ujk univerza systému včetně okolí u0 , se kterými má
prvek ui definované strukturální vazby, tj. pro něž platí:
                                             (ui , ujk ) ∈ R ∪ Q                                 (2.38)
Pak vstupní událost prvku ui v čase t je kompozicí interakcí prvků ujk systému s a okolí u0 v čase
t . Označíme:

 • množinu vstupních událostí systému
                                            eI (u0 ) ⊆ ΩI (u0 ) × T                              (2.39)
 • množinu výstupních událostí systému
                                            eO (u0 ) ⊆ ΩO (u0 ) × T                              (2.40)

kde T je časová množina systému S.

                                                      23
```

### S15-P024

**Zdroj:** `Skripta.pdf` — strana 24/185.

```text
    Zobrazení ve vzorci č.2.41 popisuje závislost výstupních událostí (reakcí systému) na vstupních
událostech (podnětech okolí).
                                      ζ : eI (u0 ) → eO (u0 )                                 (2.41)
Na rozdíl od vstupních událostí prvku nelze obecně považovat vstupní události systému za závislé
na výstupních událostech systému, tedy na výstupních událostech jeho jednotlivých prvků. Vstupní
událost systému nelze chápat jako kompozici interakcí systému s okolím, ani okolí se sebou samým.
Tato skutečnost odlišuje okolí od libovolného prvku univerza systému. To však znamená, že pro okolí
nelze definovat chování, tj. závislost reakcí okolí na reakcích systému.

     Tímto způsobem pojatá vlastnost okolí systému by se mohla jevit jako omezující v případě, kdy
okolí systému je v interakci se systémem i ve směru systém - okolí, tj. kdyby podněty na systém
závisely na reakcích systému. Specifikace okolí by pak nutně vyžadovala kromě vstupních proměnných
systému a výstupních proměnných systému rovněž stavové proměnné systému (paměť okolí) a dále
popis závislosti podnětů na reakcích systému. To by však znamenalo, že okolí má stejné atributy
jako libovolný prvek systému. V tomto případě je výhodnější uvažovat okolí jako prvek univerza
systému, tedy u0 ∈ U . Takové systémy se nazývají systémy uzavřené (vzhledem k okolí). Systémy z
předchozího odstavce se nazývají otevřené, tj. systémy, u nichž u0 ∈
                                                                   / U.

2.8     Chování systému
     Mějme systém S = (U, R) a jeho okolí u0 , které má se systémem S definované strukturální
vazby prostřednictvím relace Q. Chováním systému se rozumí závislost reakcí systému S na podněty
z okolí u0 přičemž je tato závislost uvažována v čase t.

     V souladu s předchozím označme ΩI (u0 ) prostor podnětů na systém S a ΩO (u0 ) prostor reakcí
systému S. Prvky těchto prostorů jsou podněty na systém a reakce systému, které jsou reprezentovány
vektory hodnot vstupních a výstupních proměnných systému S. Časová množina systému je T ⊆
<0; ∞). Prvky časové množiny T jsou časové okamžiky, ve kterých přicházejí z okolí u0 systému S
podněty a ve kterých vznikají reakce systému S na tyto podněty.

      Chování systému S definuje zobrazení:
                                   ζ : ΩI (u0 ) × T → ΩO (u0 ) × T                           (2.42)
které lze ekvivalentně zapsat ve tvaru:
                                          ζ : eI (u0 ) → eO (u0 )                             (2.43)
Chování pak můžeme interpretovat takto:

    Podnětu s ∈ ΩI (usub0 ) v čase t ∈ T přísluší reakce s′ ∈ ΩO (u0 ) v čase ť ∈ T , přičemž
předpokládáme, že t ≤ ť, tj. že podnět předchází reakci.

2.9     Systémy se stejným chováním
     Mějme dán systém S1 = (U1 , R1 ) s časovou množinou T1 a chováním ζ1 a dále systém
S2 = (U2 , R2 ) s časovou množinou T1 a chováním ζ2 . Nechť I1 je vstupní abeceda a O1 výstupní
abeceda systému S1 , I2 vstupní abeceda a O2 výstupní abeceda systému S2 a dále nechť existují
bijektivní zobrazení:
                         γ : I1 → I2                                σ : O1 → O2               (2.44)

                                                    24
```

### S15-P025

**Zdroj:** `Skripta.pdf` — strana 25/185.

```text
Tato zobrazení přiřazují podnětům systému S1 podněty systému S2 a reakcím systému S1 reakce
systému S2 následujícím způsobem:

      Je-li v = (v1, v2, ..., vp ) podnětem systému S1 , tj. v ∈ ΩI (u0 )/S1 (symbolem / S1 rozumíme
prostor příslušející k systému S1 ), pak v ′ = (γ(v1 ), γ(v2 ), ..., γ(vp )) je podnětem systému S1 , tj.
v ′ ∈ ΩI (u0 )/S 2 . Zobrazení γ nazýváme vstupním zobrazením.

     Analogicky, je-li w = (w1, w2, ..., wq ) reakcí systému S1 , tj. w ∈ ΩO (u0 )/S 1 , pak

    w′ = (σ(w1 ), σ(w2 ), ..., σ(wq )) je reakcí systému S2 , tj. w′ ∈ ΩO (u0 )/S 2 . Zobrazení σ se
nazývá výstupní zobrazení. Korespondenci vektorů w a w′ můžeme zapsat ve tvaru w′ = σ(w) .

     Dále předpokládejme existenci bijektivního zobrazení:
                                               ω : T1 → T2                                           (2.45)
s touto vlastností: pro každé t, t′ ∈ T1 , pro které t ≤ t′ , platí ω(t) ≤ ω(t′ ). Zobrazení ω je tedy
homomorfismem.

    Chování systémů S1 a S2 lze definovat jako zobrazení vstupních událostí systému na výstupní
události příslušných systémů:
                                      ζ1 : eI (u0 )/S1 → eO (u0 )/S1                                 (2.46)
                                      ζ2 : eI (u0 )/S2 → eO (u0 )/S2                                 (2.47)
Řekneme, že systémy S1 a S1 mají stejné chování , právě když platí:

     Ke každé dvojici vstupní a výstupní události (eI , eO ) systému S1 , pro niž platí eO = ζ1 (eI )
existuje jediná dvojice vstupní a výstupní události (e′I , e′O ) systému S2 , pro niž platí e′O = ζ2 (e′I ).

     Systémy S1 a S2 mají tedy stejné chování, jsou-li reakce systému S1 na podněty z okolí stejné jako
reakce systému S2 . To však platí pouze za předpokladu existence vstupního a výstupního zobrazení,
které převádí vstupní a výstupní vektory systému S1 na vstupní a výstupní vektory systému S2 .




                                                    25
```

### S15-P026

**Zdroj:** `Skripta.pdf` — strana 26/185.

```text
3       Klasifikace prvků systému
3.1     Spojité prvky
      Mějme prvek systému ui , jeho časovou množinu Ti a chování prvku popsané dvojicí zobrazení:
                                 ΩI (ui ) × ΩS (ui ) × Ti → ΩO (ui ) × Ti                       (3.1)
                                 ΩI (ui ) × ΩS (ui ) × Ti → ΩS (ui ) × Ti                       (3.2)
Prvek ui je spojitý prvek (prvek se spojitým chováním), jestliže jeho časová množina T i = J − R,
kde J ⊆ ⟨0; ∞) je interval, R je konečná nebo spočetná množina reálných čísel a jestliže dvojici
zobrazení lze zapsat ve tvaru:
                                         y(t) = µ1 (x(t), s(t), t)                              (3.3)
                                         s(t) = µ2 (x(t), s(t), t)                              (3.4)
kde t ∈ T i aµ1 , µ2 jsou spojité funkce definované na množině ΩI (ui ) × ΩS (ui ) × Ti .

3.2     Příklady spojitých prvků:
3.2.1    Implicitní funkce:
      Schematické znázornění spojitého prvku – implicitní funkce je uvedeno na obrázku č.3.1.

      Vektor vstupních proměnných prvků: x = (x1, x2, ..., xn , xn+1 )




                                         obr. 3.1: Implicitní funkce



      Vektor výstupních proměnných prvků: y = (y1 )

      Časová množina prvku: T = ⟨a, b⟩

      Chování tohoto prvku je dáno zobrazením f1 , které přiřazuje n-tici spojitých funkcí
x1 (t), x2 (t), ..., xn (t) spojitou funkci y(t) tak, že pro každé t ∈ ⟨a, b⟩ platí:
                                 y(t) = f1 (x1 (t), x2 (t), ..., xn (t), y(t))                  (3.5)

3.2.2    Funkční měnič
      Schematické znázornění spojitého prvku – funkční měnič je na obrázku č.3.2.

                                                      26
```

[image/graph] Obr. 3.1: implicitní funkce f1, vstupy x1…xn a zpětně vedený výstup y1 jako další vstup.

### S15-P027

**Zdroj:** `Skripta.pdf` — strana 27/185.

```text
                                       obr. 3.2: Funkční měnič


    Vektor vstupních proměnných prvku: x = (x1 , x2 , ..., xn )

    Vektor výstupních proměnných prvku: y = (y1 )

    Časová množina prvku T je interval neobsahující body, ve kterých není funkce F definována.
Funkce F je spojitá. Chování prvku je jednoznačně určeno rovnicí y = F (x).

3.2.3   Diskrétní prvky
    Prvek ui nazveme diskrétním prvkem (prvkem s diskrétním chováním), je-li časová množina
Ti prvku ui dána konečným nebo spočetným souborem časových okamžiků a jestliže pro dvojici
zobrazení která popisuje chování prvku ui platí:
                                      y(t1 ) = µ1 (x(t), s(t), t)                               (3.6)
                                      s(t2 ) = µ2 (x(t), s(t), t)                               (3.7)
kde x(t)∈ΩI (ui ) , y(t) ∈ ΩO (ui ) a s(t) ∈ ΩS (ui ) je po řadě vstupní, výstupní a stavový vektor
proměnných prvku ui v čase t. Dále pro časové okamžiky t1 , t2 ∈ Ti platí: t ≤ t1 , t2 a µ1 , µ2 jsou
diskrétní funkce definované na množině ΩI (ui ) × ΩS (ui ) × Ti .

    Příklady diskrétních prvků:

3.2.4   Diskrétní integrátor:
    Schematické znázornění prvku - diskrétní integrátor je na obrázku č.3.3.

    Vektor vstupních proměnných prvku: x = (x1 )




                                     obr. 3.3: Diskrétní integrátor


    Vektor výstupních proměnných prvku: y = (y1 )

    Vektor stavových proměnných prvku: s = (s1 )

                                                  27
```

[image/graph] Obr. 3.2: funkční měnič F se vstupy x1…xn a výstupem y1, bez zpětné vazby. Obr. 3.3: diskrétní integrátor I se vstupem x1 a počáteční podmínkou p, výstup y1.

### S15-P028

**Zdroj:** `Skripta.pdf` — strana 28/185.

```text
      Počáteční podmínka: p = konst. Časovou množinou Ti prvku bude ekvidistantní dělení intervalu
⟨a, b⟩ s krokem h. Chování tohoto prvku při použití Eulerovy formule pro aproximaci výstupu lze
popsat dvojicí zobrazení:
                            y(t1 ) = µ1 (x(t), s(t)), s(t1 ) = µ2 (x(t), s(t))               (3.8)
kde zobrazení µ1 = µ2 = s1 (t) + h∗x1 (t), přičemž s1 (a) = p. Stavová proměnná s, slouží k
uchování výstupu z předchozího kroku. Dále pro časové okamžiky t, t1 ∈ T platí: t1 = t + h.

3.2.5    Logický prvek NAND

      Schematické znázornění diskrétního prvku - NAND je na obrázku č. 3.4.




                                         obr. 3.4: NAND prvek



      Vektor vstupních proměnných prvku: x = ∼(x1 , x2 )

      Vektor výstupních proměnných prvku: y = (y1 )

     Vstupní a výstupní abecedou tohoto prvku je binární abeceda {0, 1} . Časová množina prvku Ti
je tvořena diskrétními časovými okamžiky. Tento prvek nemá stavové proměnné.

     Chování tohoto prvku je reprezentováno zobrazením zi , které je redukováno pouze na zobrazení
µi : y(ti ) = µ1 (x(ti ), ti )

    kde x je vektor vstupních proměnných prvku, y je vektor výstupních proměnných prvku a µ1 je
zobrazení dané uvedenou tabulkou.


 x1                   x2                       y1
 0                    0                        1
 0                    1                        1
 1                    0                        1
 1                    1                        0

                                                    28
```

[image/graph] Obr. 3.4: NAND znázorněný obdélníkem se symbolem disjunkce, dva negované vstupy x1,x2, výstup y1. Pravdivostní tabulka 00→1, 01→1, 10→1, 11→0.

### S15-P029

**Zdroj:** `Skripta.pdf` — strana 29/185.

```text
3.3     Deterministické a nedeterministické prvky
      Mějme prvek ui , vektor jeho vstupních proměnných x(t) ∈ ΩI (ui ) , vektor výstupních
proměnných y(t) ∈ ΩO (ui ), vektor stavových proměnných s(t) ∈ ΩS (ui ) a časové okamžiky
t1, t2 ∈ Ti , přičemž platí : t1 ≤ t2 . Chování prvku ui lze zapsat ve tvaru:
                                     y(t2 ) = µ1 (x(t1 ), s(t1 ), t1 )                          (3.9)
                                     s(t2 ) = µ2 (x(t1 ), s(t1 ), t1 )                         (3.10)
Jestliže chování prvku ui je určeno jednoznačnými zobrazeními µ1 a µ2 , pak prvek ui nazveme
deterministickým prvkem (prvkem s deterministickým chováním). Jestliže chování prvku ui je
určeno obecně víceznačným zobrazením µ1 , nebo µ2 , pak se prvek ui nazývá nedeterministickým
prvkem (prvkem s nedeterministickým chováním). To znamená, že obrazem některého bodu (x, s, t1 )
definičního oboru zobrazení µ1 , nebo µ2 není jediný bod (y, t2 ) v zobrazení µ1 a jediný bod (s, t2 )
v zobrazení µ2 , ale množina všech možných bodů (y, t2 ) v zobrazení µ1 a množina všech možných
bodů (s, t2 ) v zobrazení µ2 .

3.4     Stochastické prvky
     Prvek ui nazveme stochastickým prvkem (prvkem se stochastickým chováním), jestliže lze
jeho chování popsat stochastickými závislostmi. Vstupní prostor, výstupní prostor a stavový prostor
stochastického prvku ui jsou dány náhodnými vektory, neboli tzv. vícerozměrnými náhodnými
veličinami. Zobrazení µ1 a µ2 , která popisují chování prvku ui se nazývají náhodné funkce nebo
také stochastické procesy. Podle tvaru časové množiny se rozlišují diskrétní nebo spojité stochastické
prvky. Jestliže časová množina je tvořena konečným nebo spočetným souborem časových okamžiků,
mluvíme o diskrétních stochastických prvcích. Je-li časová množina tvořena intervalem, mluvíme
o spojitých stochastických prvcích. Přechod z jednoho stavu prvku do druhého, případně výstup
příslušející k danému stavu, je ohodnocen určitou pravděpodobností. Stochastické prvky jsou
zvláštním případem prvků nedeterministických.

3.5     Klasifikace systémů
3.5.1   Spojité systémy
     Systém se nazývá spojitým systémem (systémem se spojitým chováním), jestliže všechny jeho
prvky jsou spojité (mají spojité chování). U těchto systémů budou atributy vyjádřeny pomocí vektorů
hodnot (vstupních, výstupních nebo stavových), přičemž zde může existovat i jejich nespojitost, která
je podmíněna událostmi spojitými i nespojitými (dopředu známými i neznámými). Z matematického
hlediska jsou spojité systémy popsané v kombinaci s diferenciálními rovnicemi obyčejnými i
parciálními, diferenčními rovnicemi, algebraickými rovnicemi, apod. Jako příklady lze uvést
mechanické systémy, elektronické systémy, ale také třeba krevní oběh člověka.

3.5.2   Logické systémy
     Logické systémy mohou být spojité, diskrétní nebo kombinované. Charakteristickým znakem
těchto systémů je konečný počet složek vektorů hodnot v ustáleném stavu (obvykle dvě). Tyto systémy
realizují funkce matematické logiky, respektive zpracovávají informace v číslicové formě. Příkladem
těchto systémů jsou různé kombinační nebo sekvenční automatiky a číslicové počítače. Z hlediska
modelování rozlišujeme u logických systémů čtyři úrovně:



                                                   29
```

### S15-P030

**Zdroj:** `Skripta.pdf` — strana 30/185.

```text
a) Fyzikální úroveň. Předmětem zkoumání v této úrovni je systém, v němž uvažujeme základní prvky,
   například rezistory a tranzistory. Vlastnosti těchto prvků jsou dány fyzikálními veličinami, které
   charakterizují jejich funkci. Veličiny mají fyzikální rozměry. Systémy v této úrovni jsou popsány
   například diferenciálními rovnicemi a spadají tedy do problematiky spojitých systémů.
b) Úroveň logických členů. Zkoumání systémů v této úrovni vychází již z určitých abstrakcí. Vektory
   hodnot mají již pouze logickou hodnotu a elementárními prvky jsou zde jednotlivé členy realizující
   základní logické funkce, například logický součin a součet. Změny vektorů hodnot se předpokládají
   obvykle skokové a dynamika se postihuje časovým zpožděním výstupů logických členil v závislosti
   na vstupech.
c) Úroveň meziregistrových přenosů Tato úroveň předpokládá složitější celky, které jsou v podstatě
   sestavené z logických členů, například paměť, dekodér a registr. Je zde možné vyčlenit skupinu
   řídicích vektorů hodnot a jinou skupinu vektorů hodnot, kterou tvoří zobrazené informace.
d) Úroveň systémová. Tato úroveň se nejčastěji rozlišuje v souvislosti s výpočetními systémy. Na
   zařízení nebo na jeho část je možné se dívat jako na obslužný systém, který splňuje požadavky
   ve smyslu zpracování informací. Tato problematika spadá do oblasti systémů nespojitých
   (diskrétních).

3.5.3   Diskrétní systémy

      O těchto systémech se hovoří také jako o systémech nespojitých nebo o systémech hromadné
obsluhy. Systémy tohoto druhu obsahují v nejjednodušším případě zařízení - uzel obsluhy, který
zpracovává jednotlivé položky – transakce. Transakce vznikají ve zvláštních prvcích, kterým říkáme
zdroje požadavků – generátory transakcí. Jestliže vznikne požadavek na další zpracování ve formě
příchodu další transakce a uzel obsluhy je obsazený, transakce musí čekat na zpracování v dalším prvku
systému, který se nazývá fronta. Kromě uvedených základních prvků systémů zde mohou existovat
ještě další prvky, které mohou navzájem vytvářet značně složité systémy. Příklady takových systémů
jsou řídící číslicový počítač napojený na technologický proces, pokladna kina nebo dílna výrobního
závodu.

     Systém S se nazývá diskrétním systémem (systémem s diskrétním chováním), jestliže všechny
jeho prvky jsou diskrétní (mají diskrétní chování).

3.5.4   Kombinované systémy

     Diskrétní a spojité systémy představují disjunktní třídy obecných systémů. V praxi se často
vyskytují systémy, které jsou složeny současně z prvků diskrétních i spojitých. Systémy tohoto druhu
se nazývají systémy kombinované (systémy s kombinovaným chováním).

3.5.5   Deterministické, nedeterministické a stochastické systémy

      Systém S nazveme deterministickým systémem (systémem s deterministickým chováním),
jestliže všechny jeho prvky jsou deterministické (mají deterministické chování). Systém, který
obsahuje jeden nebo více nedeterministických prvků (prvků s nedeterministickým chováním),
nazveme nedeterministickým systémem (systémem s nedeterministickým chováním). Systém,
jehož všechny nedeterministické prvky jsou stochastické (mají stochastické chování), nazveme
stochastickým systémem (systémem se stochastickým chováním). Systémy s diskrétním i spojitým
chováním mohou být současně deterministické, nedeterministické nebo stochastické.

                                                 30
```

### S15-P031

**Zdroj:** `Skripta.pdf` — strana 31/185.

```text
3.6     Petriho sítě
      V roce 1962 Carl Adam Petri definoval formalismus pro popis souběžných synchronních
distribučních systémů. Jde o grafický popis a analýzu systémů, ve kterých se vyskytují synchronizační,
komunikační a zdroje sdílející procesy. Tento systém umožňující grafický popis paralelních procesů
a konfliktních závislostí se vyznačuje jednoduchostí, přehledností a schopností modelování dynamiky
procesů. Existuje několik typů Petriho sítí:

 • C/E (Condition/Event) Petriho sítě
 • P/T (Place/Transitions) Petriho sítě
 • P/T Petriho sítě s inhibičními hranami
 • P/T Petriho sítě s prioritami
 • TPN Časované (Timed) Petriho sítě
 • CPN Barevné (Coloured, barvené) Petriho sítě
 • HPN Hierarchické (Hierarchical) Petriho sítě
 • OOPN Objektové (Object Oriented) Petriho sítě

Pro správné pochopení funkce Petriho sítě je třeba znát tyto základní pojmy:

 • Places (místa) obsahují stavovou informaci ve formě značek (token) jsou znázorňovány kružnicemi

 • Transitions (přechody) vyjadřují možné změny stavů (vzory možných událostí) jsou znázorňovány
   obdélníky
 • Arcs (orientované hrany) určují logické vazby (incidenční relace) jsou znázorňovány šipkami


Grafický popis Petriho sítí je orientovaným biparitním multigrafem ve kterém orientovaná hrana může
spojit místo s přechodem nebo přechod s místem. Nikdy nemůžeme hranou spojit místo s místem ani
přechod s přechodem.

3.6.1   P/T Petriho síť




                              obr. 3.5: Povolené a nepovolené spojení prvků



   Formálně je P/T Petriho síť (Place/Transitions Petriho síť) je definována jako šestice:
Σ = (P, T, F, W, C, M0 ) kde:

 • P je množina míst

                                                   31
```

[image/graph] Obr. 3.5: vlevo povolené spojení kruhového místa s obdélníkovým přechodem; vpravo červeně přeškrtnuté spojení přechod–přechod a místo–místo. Petriho síť je bipartitní graf.

### S15-P032

**Zdroj:** `Skripta.pdf` — strana 32/185.

```text
 • T je množina přechodů, P ∩ T = ∅
 • F ⊆ (P × T ) ∪ (T × P ) je incidenční relace
 • W : F → {1, 2, ...} je váhová funkce
 • Kapacity míst: C : P → N
 • M0 počáteční značení, M0 : P → N (M se nazývá značení Petriho sítě)


3.6.2   Pravidla pro uskutečnění přechodu v Petriho síti

     Uskutečnění přechodu Petriho sítě bývá označováno jako odpálení přechodu.

     Přítomnost značky v místě indikuje, že daný aspekt stavu je momentálně aktuální, respektive, že
je podmínka splněna.

    Každý přechod má vstupní a výstupní místa – tím je určeno, které aspekty podmiňující výskyt
událostí a jaké skutečnosti jsou výskytem této události ovlivněny.

     Označme z(p) počet značek v místě p.

     Přechod mezi stavy je proveditelný při značení M jsou-li splněny všechny vstupní podmínky, tj.
z(pi ) > 0 pro všechna vstupní místa pi daného přechodu.

     Během procesu uskutečnění přechodu dojde k těmto změnám:

     u všech vstupních míst ubereme jednu značku (z ′ (pi ) = z(pi ) − 1)

     ve všech výstupních místech přidáme jednu značku (z ′ (pj ) = z(pj ) + 1)




                               obr. 3.6: Uskutečnění přechodu Petriho sítě




3.6.3   Prioritní přechody

     Je-li více přechodů proveditelných z jednoho značení, můžeme jim dát priority pt ∈ {0, 1, 2, 3, 4, . . .}
kde vyšší číslo znamená vyšší prioritu. Implicitně pt = 0. Příklad prioritních přechodů je na obr. 3.7

                                                   32
```

[image/graph] Obr. 3.6: před odpálením tři vstupní místa mají 2,1,1 značku, dvě výstupní 1,0; po odpálení jsou vstupní 1,0,0 a výstupní 2,1.

### S15-P033

**Zdroj:** `Skripta.pdf` — strana 33/185.

```text
                                    obr. 3.7: Prioritní přechody




3.6.4   Struktura a vlastnosti Petriho sítí

• Petriho síť nazýváme bezpečnou, jestliže pro každé její ohodnocení platí z(p) ≤ 1.
• Petriho síť nazýváme ohraničenou, jestliže ∃k ∈ N0 ; ∀z, p; z(p) ≤ k
• Petriho síť nazýváme
                  P konzervativní, jestliže pro každý její stav platí, že celkový počet značek je
  konstantní. ∀i; z (i) (pj ) = k
• Petriho síť nazýváme živou, jestliže jsou živé všechny její přechody, tj., jestliže ke každému
  ohodnocení z existuje dosažitelné ohodnocení z ′ , z → z ′ , které aktivuje daný přechod
  ∀z∃z ′ ; z → z ′




                               obr. 3.8: Ohraničená, konzervativní síť




3.6.5   Konfliktní přechody

     Dva současně proveditelné přechody jsou konfliktní, když provedení jednoho způsobí, že druhý
přestane být proveditelný.

    Konfliktní přechody modelují soupeření o zdroje a vzájemnou výlučnost dvou událostí.

    Nezávislé přechody modelují asynchronnost a paralelismus.

                                                 33
```

[image/graph] Obr. 3.7: jedno místo s jednou značkou a tři konkurenční přechody, priority p=0,1,2. Obr. 3.8: dvě místa a dva přechody v cyklu; horní místo se dvěma značkami, váhy hran 2 na levé větvi a 1 na pravé, ukázka ohraničené konzervativní sítě.

### S15-P034

**Zdroj:** `Skripta.pdf` — strana 34/185.

```text
obr. 3.9: Nezávislé přechody        obr. 3.10: Konfliktní přechody




                               34
```

[image/graph] Obr. 3.9: dva nezávislé přechody s oddělenými vstupními místy a samostatnými výstupními místy. Obr. 3.10: dva přechody sdílejí jedno vstupní místo, druhý má navíc vlastní vstup; soutěží o značku.

### S15-P035

**Zdroj:** `Skripta.pdf` — strana 35/185.

```text
4      Řešení spojitých systémů
    Základem řešení spojitých systémů je řešení obyčejných lineárních diferenciálních rovnic s
konstantními koeficienty.

4.1     Zápis diferenciálních rovnic
      K zápisu diferenciálních rovnic se používá několik způsobů. Např.:

a)
                          dn y         dn−1 y         dn−2 y            dy
                        an   n
                               + a n−1   n−1
                                              + a n−2   n−2
                                                             + .... + a1 + ao y=
                          dt           dt             dt                dt                              (4.1)
                            m             m−1             m−2
                          d z           d     z         d     z            dz
                       =bm m + bm−1 m−1 + bm−2 m−2 + ..... + b1 + bo z
                           dt           dt              dt                 dt
                             dn−1 y       dn−1 yo         dy       dy
                                n−1 (o) =    n−1 , .....,    (o) =    , y(o) = yo                       (4.2)
                             dt           dt              dt       dt
                             dm−1 y       dm−1 zo         dz      dz
                                m−1 (o) =    m−1 , .....,    (o) = , z(o) = zo                          (4.3)
                             dt           dt              dt      dt


b)
                   an y (n) + a(n−1) y (n−1) + a(n−2) y (n−2) + ..... + a2 y ′′ + a1 y ′ + a0 y=
                                                                                                        (4.4)
                   =bm z (m) + b(m−1) z (m−1) + b(m−2) z (m−2) + ..... + b2 z ′′ + b1 z ′ + b0 z
                                                      (n−1)
                             y (n−1) (0) = y0                 (0), ....., y ′ (0) = y0′ , y(0) = y0     (4.5)
                                                      (m1 )
                             z (m−1) (0) = z0                 (0), ....., z ′ (0) = z0′ , z(0) = z0     (4.6)


c)
                          n                           m
                          X                           X                    kde k = 0, 1, 2, ....., n
                                 ak y   (k)
                                              (t) =         bj z (j) (t)                                (4.7)
                           k=0                        j=0
                                                                               j = 0, 1, 2, ....., m

                              y (k) (0) = y0 (k)                 kde k = 0, 1, 2, ....., n − 1
                                                                                                        (4.8)
                              z (j) (0) = z0 (j)                       j = 0, 1, 2, ....., m − 1


d) Při programování na analogových počítačích s výhodou používáme zjednodušeného zápisu pomocí
   diferenciálního operátoru p, který definujeme pouze jako odlišný způsob zápisu d/dt. Takto
   definovaný diferenciální operátor však nesmíme zaměňovat za Laplaceův operátor. Jak je známo,
   tak jsou si tyto dva operátory rovny pouze při nulových počátečních podmínkách.

                                         d               dy        d2 y
                                         p≡; např. py = , p2 y = 2                                      (4.9)
                                        dt               dt        dt
                              Z t                   Z t            Z tZ
                          1                   1              1
                            ≡     ()dt; např. y =       ydt, 2 y =      [ ydt]dt                       (4.10)
                          p    0              p       0     p       0

                                                                 35
```

[image/graph] Graficky vysázené ekvivalentní zápisy diferenciálních rovnic včetně operátoru p a 1/p, sum a počátečních podmínek; zachovány v textovém přepisu, nutno kontrolovat polohu indexů vůči PDF.

### S15-P036

**Zdroj:** `Skripta.pdf` — strana 36/185.

```text
   Použijeme-li takto definovaného diferenciálního operátoru, zjednoduší se nám podstatně zápis
   diferenciální rovnice a to nám zjednoduší i všechny operace při úpravě rovnic pro vytvoření
   programu. Zápis rovnice bude následující:

                           an pn y + an−1 pn−1 y + an−2 pn−2 y + ..... + a1 py + a0 y=
                          =bm pm z + bm−1 pm−1 z + bm−2 pm−2 z + ..... + b1 pz + b0 z
                                                                                                     (4.11)
                               pn−1 y(0) = pn−1 y0 , ....., py(0) = py 0 , y(0) = y0
                               pm−1 z(0) = pm−1 z0 , ....., pz (0) = pz 0 , z(0) = z0

4.2      Analogové počítače
     Pro simulaci spojitých systémů bývaly v historii používány analogové počítače. Přestože se již
běžně nepoužívají, použijeme právě analogových počítačů pro ilustraci postupů úprav diferenciálních
rovnic. Nejprve je třeba se seznámit s používanými komponentami analogových počítačů.

4.3      Lineární operační jednotky
     Základním prvkem je stejnosměrný operační zesilovač. Abychom dosáhli co nejvyšší přesnosti,
musí přenášet celé pásmo kmitočtů, které jsou obsaženy ve vstupním signálu (včetně kmitočtů
nulových) se stejným zesílením A. Zesilovač musí mít co největší zesílení, aby chyba, která vznikne
konečným zesílením byla malá. Zesílení bývá asi 106 – 109 . Zesilovač musí obracet fázi vstupního
signálu o 180° při všech přenášených kmitočtech, aby bylo možno zavést zápornou zpětnou vazbu.
Kvůli propojování jednotlivých operačních zesilovačů při realizaci počítací sítě musí mít velký
vstupní a malý výstupní odpor. Také nesmí měnit svoje parametry během provozu.

4.3.1     Invertor
    Zapojíme-li do vstupu operačního zesilovače pouze jeden odpor Z1 (s) = R1 a do zpětné vazby
rovněž jeden odpor Z0 (s) = R0 , dostaneme lineární operační jednotku nazývanou Invertor. Invertor
násobí konstantou a obrací znaménko vstupního napětí.




        obr. 4.1: Schéma zapojení invertoru                      obr. 4.2: Schématická značka invertoru

      Invertor můžeme popsat vztahem:
                                                     R0
                                              U0 (s) = −U1 (s)                                       (4.12)
                                                     R1
Provedeme-li zpětnou Laplaceovu transformaci, obdržíme:
                                                 R0                  R0
                              uO (t) = −u1 (t)      = −ku1 (t) , kde    =k                           (4.13)
                                                 R1                  R1

                                                      36
```

[image/graph] Obr. 4.1: invertující operační zesilovač, odpor Ri na vstupu Ui(t), R0 ve zpětné vazbě, výstup U0(t). Obr. 4.2: jeho trojúhelníková schématická značka.

### S15-P037

**Zdroj:** `Skripta.pdf` — strana 37/185.

```text
4.3.2     Sumátor
    Do vstupu zapojíme n odporů a do zpětné vazby rovněž odpor R0 . Sumátor násobí vstupy
konstantami, provede jejich sečtení a obrátí znaménko.




        obr. 4.3: Schéma zapojení sumátoru                 obr. 4.4: Schématická značka sumátoru

4.3.3     Integrátor
     Lineární operační jednotka, která má jeden vstup. Vstupní impedance je tvořena odporem R a
zpětnovazební impedance kondenzátorem C0 .




     obr. 4.5: Schéma zapojení integrátoru                obr. 4.6: Schématická značka integrátoru

    Výstupní napětí u0 integrátoru lze vyjádřit vztahem:
                            Z t                 Z t
                         1                                          1
           uO (t) = −           u1 (t)dt = −k       u1 (t)dt , kde       = k; R1 C0 = T        (4.14)
                      C0 R1 0                    0                 C0 R1
k je zisk integrátoru. Převrácená hodnota zisku je časová konstanta T . Bude-li k = 1, znamená
to, že za jednu sekundu bude napětí na výstupu stejné velikosti jako na vstupu, ale opačné polarity.
Zisk integrátoru má rozměr s−1 . Znamená to tedy, že integrátor násobí konstantou k a tuto veličinu
integruje, přičemž obrací znaménko.

     Jestliže v čase t = 0 bylo na zpětnovazebním kondenzátoru C0 nenulové napětí uc (0) ̸= 0, pak
to znamená počáteční podmínku:
                                           uc (0) = u0 (0)                                  (4.15)
Napětí na zpětnovazebním kondenzátoru (v čase t = 0) představuje nenulovou počáteční podmínku.
Nulová počáteční podmínka se v blokových schématech neoznačuje. Pokud je nenulová, označuje se
způsobem uvedeným na obrázku 4.6

    Za předpokladu nenulové počáteční podmínky přepíšeme rovnici 4.14 pro výstupní napětí

                                                37
```

[image/graph] Obr. 4.3–4.4: sumátor, tři vstupy přes R1,R2,R3 do společného uzlu zesilovače, R0 ve zpětné vazbě; značka trojúhelník se třemi vstupy. Obr. 4.5–4.6: integrátor, vstupní odpor R, zpětnovazební C0, počáteční napětí U0(t0), značka integrátoru s přívodem počáteční podmínky shora.

### S15-P038

**Zdroj:** `Skripta.pdf` — strana 38/185.

```text
integrátoru do tvaru:
                                                            Z t
                                                     1
                                  uO (t) = u0 (0) −               u1 (t)dt                            (4.16)
                                                    C0 R1    0



4.3.4    Derivátor
     Lineární operační jednotka s jedním vstupem, kde vstupní impedance je tvořena kondenzátorem
C a zpětnovazební impedance je tvořena odporem R0 . Derivátor násobí vstupní napětí konstantou,
derivuje a obrací znaménko.




      obr. 4.7: Schéma zapojení derivátoru                       obr. 4.8: Schématická značka derivátoru

     V tomto zapojení v analogových počítačích nepoužívá, derivují se totiž také šumy a poruchové
signály, které mají mnohem vyšší kmitočet než užitečný signál a po derivaci tedy mají na výstupu
mnohem větší amplitudu, než užitečný signál.

    Kromě těchto lineárních operačních jednotek existují i nelineární, diodové omezovače napětí a
proudu, diodové funkční měniče, diodové násobičky atd.

     Dále budou uvedeny metody řešení diferenciálních rovnic pro potřeby simulace a tvorby
výsledného schématu pro naprogramování analogového počítače.

4.4     Operační jednotky s elektromechanickými prvky
     Protože většinou nemáme k dispozici takový výběr vstupních a zpětnovazebních impedancí,
abychom mohli realizovat i necelistvé hodnoty přenosu, používáme potenciometrů. Jedná se o
elektromechanické prvky, převádějící mechanický pohyb na změnu elektrického odporu. Používají se
k násobení konstantou, k nastavení koeficientů, k převodu fyzikálních veličin na elektrické, atd. Pro
použití v analogových počítačích nejsou vhodné běžné potenciometry, používané v radiotechnice.
Zapojením potenciometru do vstupu nebo na výstup operační jednotky můžeme plynule měnit přenos
v širokých mezích.

4.4.1    Násobení konstantou – potenciometr na vstupu invertoru
    Zapojíme potenciometr do vstupu tak, že vstupní napětí přivádíme na asymetrický, uzemněný
potenciometr a z běžce potenciometru odebíráme napětí pro invertor. Získáme tak obvod, jímž
můžeme plynule měnit zisk invertoru od nuly do velikosti dané poměrem zpětnovazebního odporu
R0 a vstupního rezistoru R1 invertoru. Schéma zapojení popisované obvode je na obrázku 4.9.
Schématická značka násobení konstantou je na obrázku 4.10. Toto zapojení lze použít i u integrátoru.

                                                  38
```

[image/graph] Obr. 4.7: derivátor se vstupním kondenzátorem C a zpětnovazebním odporem R0. Obr. 4.8: schématická trojúhelníková značka se zakřivenou vstupní stranou.

### S15-P039

**Zdroj:** `Skripta.pdf` — strana 39/185.

```text
obr. 4.9: Schéma zapojení násobení konstantou.             obr. 4.10: Schématická značka násobení konstantou

      Přenos je dán výrazem:
                                            
                         u2 (t)           R0                           u2 (t)        R0
                u0 (t) =          −u1 (t)      = −u1 (t)k1 k2 kde k2 =        , k1 =                 (4.17)
                         u1 (t)           R1                           u1 (t)        R1

4.4.2    Dělení konstantou – potenciometr na výstupu invertoru
     Podobným způsobem můžeme zapojit asymetrický, uzemněný potenciometr a z běžce
potenciometru odebíráme napětí pro zpětnou vazbu. Tímto obvodem můžeme zvyšovat přenos
invertoru nad úroveň danou poměrem zpětnovazebního a vstupního odporu invertoru, nebo-li
můžeme dělit konstantou. Toto zapojení nelze použít u integrátoru. Schéma zapojení je uvedeno na
obrázku 4.11. Schématická značka je uvedena na obrázku 4.12.




 obr. 4.11: Schéma zapojení dělení konstantou               obr. 4.12: Schématická značka dělení konstantou

      Přenos je dán výrazem:
                                                   R0
                               u′O (t) = −u1 (t)      , kde u′O = k2 uO (t)                          (4.18)
                                                   R1

4.5     Řešení jednoduchých diferenciálních rovnic
4.5.1    Diferenciální rovnice prvního řádu
      Naším úkolem je vyřešit diferenciální rovnici prvního řádu:
                                        py = b0 z ;       y(0) = 0                                   (4.19)
Budeme předpokládat, že z je konstantní a v našem případě to bude 1SJ. Použijeme metody snižování

                                                     39
```

[image/graph] Obr. 4.9–4.10: potenciometr na vstupu invertoru (násobení konstantou), značka kruhový k2 před trojúhelníkem k1. Obr. 4.11–4.12: potenciometr na výstupu invertoru ve zpětnovazebním obvodu (dělení konstantou), značka k1 následovaná 1/k2.

### S15-P040

**Zdroj:** `Skripta.pdf` — strana 40/185.

```text
řádu derivace. Osamostatníme nejvyšší derivaci a protože ji nepotřebujeme znát, budeme rovnici
derivovat:
                                   py = b0 .z                                                  (4.20)
                                           1
                                 1) y = − (−b0 .z)       y(0) = 0                              (4.21)
                                           p




        obr. 4.13: Programové schéma                                obr. 4.14: Časový průběh




4.5.2   Diferenciální rovnice druhého řádu




    Naším úkolem je vyřešit diferenciální rovnici druhého řádu:
                                 p2 y = b0 z ; py(0) = 0 ; y(0) = 0                            (4.22)
Budeme postupovat stejným způsobem jako při řešení rovnice prvního řádu a odvodíme programové
schéma:
                                        1
                          1) − py = − (b0 z) py(0) = y(0) = 0                           (4.23)
                                        p
                                        1
                          2)     y = − (−py)                                            (4.24)
                                        p




     Rovnicím 1) a 2) odpovídá programové schéma na obrázku 4.15 a průběh y = f (t) je zakreslen
na obrázku 4.16

                                                40
```

[image/graph] Obr. 4.13: konstantní vstup -15 J přes kruhový blok 1 do integrátoru 1, výstup y. Obr. 4.14: časový průběh y(t), přímka z počátku rostoucí lineárně.

### S15-P041

**Zdroj:** `Skripta.pdf` — strana 41/185.

```text
         obr. 4.15: Programové schéma                                  obr. 4.16: . Časový průběh


4.6     Řešení diferenciálních rovnic vyšších řádů
4.6.1    Metoda snižování řádu derivace

     Metoda snižování řádu derivace je v literatuře o analogovém programování nejvíce rozšířena.
Název metody vyplývá z toho, že spojujeme za sebou bloky, které snižují řád derivace. Metody
snižování řádu derivace lze použít pouze pro rovnice, u nichž se vyskytují derivace pouze na levé
straně.
                                        Xn
                                             ak y (k) = b0 z                               (4.25)
                                             k=0
                                             Xn
                                                    ak y (k) = 0                                    (4.26)
                                              k=0

Postup si vysvětlíme na příkladech. Pro zjednodušení při počátečních úvahách budeme předpokládat,
že všechny počáteční podmínky jsou nulové. Máme odvodit blokové programové schéma pro řešení
obyčejné lineární diferenciální rovnice s konstantními koeficienty:
                                p4 y + a3 p3 y + a2 p2 y + a1 py + a0 y = b0 z                      (4.27)
Osamostatníme nejvyšší derivaci na levé straně a všechny ostatní členy převedeme na pravou stranu.
                             1)p4 y = −(a3 p3 y + a2 p2 y + a1 py + a0 y − b0 z)                    (4.28)
                                     Rovnici můžeme realizovat sumátorem.          Znaménko – před
                                     závorkou odpovídá obrácení znaménka sumátorem. Sumátor
                                     řešící rovnici č. 4.28 je na obrázku č. 4.17. Každou rovnici
                                     upravenou pro kreslení programového schéma si označíme číslem
                                     odpovídající operačnímu bloku. Bude-li rovnice upravena tímto
                                     způsobem, vynikne nám i názornost, neboť levá strana rovnice je
                                     výstup operačního bloku a pravá strana jsou vstupy do operačního
                                     bloku. Vstupní veličiny přivádíme se stejnými znaménky, neboť
                                     znaménko mínus před závorkou respektuje vlastnost operačního
                                     bloku, tj. obrácení znaménka.
        obr. 4.17: Sumátor
      Nyní potřebujeme získat veličiny, které musíme přivádět na vstup sumátoru. Víme již, že

                                                       41
```

[image/graph] Obr. 4.15: vstup -15 J přes blok 1, dvojice sériových integrátorů 1,2, výstup y. Obr. 4.16: y(t) roste z nuly konvexně. Obr. 4.17: sumátor několika vstupů (členy pravé strany a derivace y) tvoří nejvyšší derivaci.

### S15-P042

**Zdroj:** `Skripta.pdf` — strana 42/185.

```text
integrátor provádí integraci vstupní veličiny, čili, že nám snižuje řád derivace. Nesmíme zapomínat,
že nám obrací znaménko. Tuto vlastnost integrátoru budeme zapisovat symbolem − p1 . Napíšeme-li
si další rovnice, můžeme je realizovat řetězcem integrátorů, jak je uvedeno na obrázku č. 4.18.
                                                  1
                                      2) −p3 y = − (p4 y)                                     (4.29)
                                                  p
                                                  1
                                      3) p2 y = − (−p3 y)                                    (4.30)
                                                  p
                                                  1
                                      4) −py = − (p2 y)                                       (4.31)
                                                  p
                                                  1
                                      5)     y = − (−py)                                     (4.32)
                                                  p




                                    obr. 4.18: Řetězec integrátorů



    Nyní můžeme řetězec integrátorů připojit na výstup sumátoru č. 4.28. Chceme-li přivést
odpovídající veličiny na vstup sumátoru, musíme provést vynásobení konstantami a0 až a3 .
Vynásobení provedeme pomocí potenciometrů. Dále zjistíme, že nemáme potřebné znaménko
proměnné na výstupu integrátoru č. 4.29 a 4.31. K obrácení znaménka použijeme invertorů, které
můžeme popsat rovnicemi:
                                        6) p3 y = −(−p3 y)                                    (4.33)
                                        7) py = −(−py)                                        (4.34)
Po spojení operačních bloků obdržíme schéma uvedené na obrázku č. 4.19




                           obr. 4.19: Schéma se spojenými operačními bloky



    Snažíme se, abychom použili co nejmenší operačních bloků. Sloučíme proto invertory 6) a 7) v

                                                 42
```

[image/graph] Obr. 4.18: čtyři sériové integrátory 2,3,4,5 od nejvyšší derivace až po y, střídání znamének. Obr. 4.19: vstupní sumátor 1 napojený na stejný řetězec, zpětné větve přes koeficienty 2–5 a invertory 6,7 vracejí derivace a y.

### S15-P043

**Zdroj:** `Skripta.pdf` — strana 43/185.

```text
jeden sumátor 6‘). Odpovídající schéma je na obrázku 4.20. Sumátor můžeme popsat rovnicí 6‘):
                           6‘)    (a3 p3 y + a1 py) = −(−a3 p3 y + a1 py)                   (4.35)
Původní rovnici jsme napsali za předpokladu, že koeficient n nejvyšší derivace an = 1. Je-li
koeficient an ̸= 1, můžeme jím celou rovnici vydělit, protože se jedná o rovnici s konstantními
koeficienty. Toto je vhodné pouze když počítáme pouze jednu rovnici. Máme-li řešit větší množství
rovnic stejného typu, snažíme se vyhnout dělení a upravíme schéma tak, abychom další rovnice mohli
řešit pouze nastavením nových koeficientů na potenciometrech. Použijeme proto některého možného
zapojení, např. implikátoru s potenciometrem ve zpětné vazbě místo sumátoru tak jak je uvedeno na
obrázku č. 4.21. Nepotřebujeme-li znát p4 y, můžeme sumátor 1) a integrátor 2) nahradit sumačním
integrátorem. Toto rozhodnutí můžeme provést hned při prvních úpravách tak, že rovnici 1) budeme
integrovat a stejným způsobem odvodíme schéma uvedené na obrázku 4.22.




                             obr. 4.20: Schéma se sloučenými sumátory




                                 obr. 4.21: Potenciometr ve zpětné vazbě




                                     1
                     1“)   − p3 y = − (a3 p3 y − a2 p2 y − a1 py − a0 y + b0 z)             (4.36)
                                     p

                                                   43
```

[image/graph] Obr. 4.20: oproti 4.19 jsou dva invertory sloučeny do jediného sumátoru 6'. Obr. 4.21: potenciometr a4 ve zpětné vazbě prvního sumátoru 1*, jeho výstup jde do integrátoru 2.

### S15-P044

**Zdroj:** `Skripta.pdf` — strana 44/185.

```text
                             obr. 4.22: Schéma se sumačním integrátorem



    Uvedenou úpravou jsme se vyhnuli použití derivátorů při řešení rovnic (z důvodů uvedených
v kapitole 4.3.4), u nichž se vyskytují derivace vynucující funkce. V původní rovnici byl koeficient
a4 = 1; bude-li koeficient a4 ̸= 1, použijeme některé z uvedených zapojení, jímž nahradíme sumátor
1. Úprava je uveden a na obrázku 4.23




                                       obr. 4.23: Implikátor I



     Budou-li počáteční podmínky nenulové, bude úprava poněkud složitější. Pokud bychom řešili
rovnici 4.27 s nenulovými podmínkami, tak by schéma z obrázku 4.20 vypadalo jako na obrázku 4.24.
Vlastní výpočty však jsou mimo rámec těchto skript.




                 obr. 4.24: Programové schéma s nenulovými počátečními podmínkami

                                                 44
```

[image/graph] Obr. 4.22: sumační integrátor 1' nahrazuje sumátor a první integrátor, za ním integrátory 3,4,5, zpětné větve s koeficienty. Obr. 4.23: implikátor I, sumátor 1 s vlastní zpětnou vazbou a4. Obr. 4.24: programové schéma jako 4.20, ale s nenulovými počátečními podmínkami na integrátorech 2–5.

### S15-P045

**Zdroj:** `Skripta.pdf` — strana 45/185.

```text
4.6.2   Metoda postupné integrace
     Pro řešení rovnic, u nichž se vyskytují derivace vstupní funkce, můžeme použít rovněž i metody
postupné integrace. Nazýváme tak úpravu, kterou provádíme tak, že zadanou diferenciální rovnici
postupně integrujeme. Dosazujeme pomocné proměnné tak, abychom vystačili s jednoduchými
integrátory. Postup si vysvětlíme na rovnici z předchozího příkladu.

     Osamostatníme nejvyšší derivaci na levé straně a na pravé straně dáme členy se stejným řádem
derivace k sobě:
        p4 y = b4 p4 z − p3 (a3 y − b3 z) − p2 (a2 y − b2 z) − p(a1 y − b1 z) − (a0 y − b0 z)   (4.37)
Provedeme integraci a obdržíme:
                                                                            1
        p3 y = b4 p3 z − p2 (a3 y − b3 z) − p(a2 y − b2 z) − (a1 y − b1 z) − (a0 y − b0 z)      (4.38)
                                                                            p
Za poslední člen si dosadíme novou pomocnou proměnnou:
                                               1
                                           y1 = (a0 y − b0 z)                                   (4.39)
                                               p
Stejným způsobem budeme postupně integrovat, až odstraníme všechny derivace:
                                                                   1
                  p2 y = b4 p2 z − p(a3 y − b3 z) − (a2 y − b2 z) − (a1 y − b1 z + y1 )         (4.40)
                                                                   p
                         1
                   y2 = (a1 y − b1 z + y1 )                                                     (4.41)
                         p
                                                  1
                   py = b4 pz − (a3 y − b3 z) − (a2 y − b2 z + y2 )                             (4.42)
                                                  p
                         1
                   y3 = (a2 y − b2 z + y2 )                                                     (4.43)
                         p
                                  1
                     y = b4 pz − (a3 y − b3 z + y3 )                                            (4.44)
                                  p
                         1
                   y4 = (a3 y − b3 z + y3 )                                                     (4.45)
                         p
                     y = b4 z − y 4                                                             (4.46)
Nyní musíme upravit rovnice tak, abychom mohli nakreslit programové schéma za respektování
změny znamének operačních bloků. Rovnici pro y budeme řešit sumátorem. Proto ji upravíme tak,
aby všechny vstupní veličiny byly v závorce a před závorkou bylo – p1 , protože je budeme realizovat
sumačními integrátory. Znaménko pomocných proměnných budeme upravovat tak, abychom vždy
obdrželi potřebnou polaritu.
                                   5)   y = −(−b4 z + y4 )                                      (4.47)
                                             1
                                   4) y4 = − (−a3 y + b3 z − y3 )                               (4.48)
                                             p
                                             1
                                   3) −y3 = − (a2 y − b2 z + y2 )                               (4.49)
                                             p
                                             1
                                   2) y2 = − (−a1 y + b1 z − y1 )                               (4.50)
                                             p
                                             1
                                   1) −y1 = − (a0 y − b0 z)                                     (4.51)
                                             p


                                                    45
```

[image/graph] Graficky vysázené matematické kroky postupné integrace, rovnice 4.37–4.51; textový přepis zachovává dvourozměrné rozložení pouze přibližně.

### S15-P046

**Zdroj:** `Skripta.pdf` — strana 46/185.

```text
     Protože budeme v soustavě rovnic potřebovat obě polarity y a z, doplníme soustavu o dva
invertory.




                                    obr. 4.25: Schéma rovnice




                                         6) −z = −(z)                                        (4.52)
                                         7) −y = −(y)                                        (4.53)

    Z uvedených rovnic můžeme nakreslit programové schéma uvedené na obrázku 4.25.




                                     obr. 4.26: Implikátor II



    Bude-li a4 ̸= 1, nahradíme sumátor 5 implikátorem tak, jak je uvedeno na obrázku 4.26.

                                               46
```

[image/graph] Obr. 4.25: programové schéma postupné integrace s řetězcem 1–5, větvemi vstupu z přes b-koeficienty a výstupu y přes a-koeficienty, invertory 6 a 7. Obr. 4.26: implikátor II nahrazuje sumátor 5, zpětná větev s koeficientem a4, vstup přes b4.

### S15-P047

**Zdroj:** `Skripta.pdf` — strana 47/185.

```text
     Budou-li počáteční podmínky nenulové, lze provést úpravu, která je však mimo rámec rozsahu
skript.


4.6.3   Kombinace metod postupné integrace a snižování řádu derivace

     Pokud je nutno řešit rovnice podobného typu jako v rovnici 4.54, u nichž je m < n, čili řád
derivace pravé strany rovnice je nižší než řád derivace levé strany rovnice, můžeme pro úpravu
použít metody snižování řádu derivace se zavedení pomocné proměnné. Výhodnější je však použít
kombinování metod postupné integrace a snižování řádu derivace, protože získáme na výstupu mimo
funkce y i její derivace a to až do řádu n − m. Postup úpravy si ukážeme na příkladu řešení rovnice:
                     p4 y + a3 p3 y + a2 p2 y + a1 py + a0 y = b2 p2 z + b1 pz + b0 z         (4.54)
Nejprve použijeme metodu postupné integrace. Osamostatníme nejvyšší derivaci:
                  p4 y = −a3 p3 y − p2 (a2 y − b2 z) − p(a1 y − b1 pz) − (a0 y − b0 z)        (4.55)
Provedeme integraci rovnice a obdržíme:
                                                                     1
                  p3 y = −a3 p2 y − p(a2 y − b2 z) − (a1 y − b1 pz) − (a0 y − b0 z)           (4.56)
                                                                     p
Za poslední člen si dosadíme pomocnou proměnnou:
                                              1
                                          y1 = (a0 y − b0 z)                                  (4.57)
                                              p
Stejným způsobem budeme postupně integrovat až odstraníme všechny derivace u funkce z:
                                                       1
                        p2 y = −a3 py − (a2 y − b2 z) − (a1 y − b1 pz + y1 )                  (4.58)
                                                       p


                                           1
                                       y2 = (a1 y − b1 pz + y1 )                              (4.59)
                                           p




                                  p2 y = −(a3 py + a2 y − b2 z + y2 )                        (4.60)



Další úpravu provedeme metodou snižování řádu derivace:
                                                 1
                                             py = (p2 y)                                      (4.61)
                                                 p


                                                  1
                                               y = (py)                                      (4.62)
                                                  p


Nyní upravíme rovnice do tvaru vhodného pro kreslení programového schéma a budeme respektovat

                                                   47
```

### S15-P048

**Zdroj:** `Skripta.pdf` — strana 48/185.

```text
změnu znamének operačních bloků:
                                              1
                           1)            y = − (−py)                                    (4.63)
                                              p
                                              1
                           2)        −py = − (p2 y)                                     (4.64)
                                              p
                           3)          2
                                      p y = −(a3 py + a2 y − b2 z + y2 )                (4.65)
                                              1
                           4)          y2 = − (−a1 y + b1 pz − y1 )                     (4.66)
                                              p
                                              1
                           5)        −y1 = − (a0 y − b0 z)                              (4.67)
                                              p
                           6)          py = −(−py)                                      (4.68)
                           7) −a1 y + b1 z = −(a1 y − b1 z)                             (4.69)


      Ze soustavy rovnic můžeme nakreslit programové schéma uvedené na obrázku 4.27




                         obr. 4.27: Programové schéma kombinované metody


4.7     Příklad spojitého systému
    Uvažujeme systém tlumení kola automobilu schématicky zobrazeného na obrázku 4.28, který je
popsán diferenciální rovnicí druhého řádu.
                         My ′′ + By ′ + Ky = F (t),     y(0) = y ′ (0) = 0              (4.70)




                                                48
```

[image/graph] Obr. 4.27: kombinovaná metoda; propojené integrátory/sumátory 5,4,3,2,1, invertory 6,7 a vážené zpětné i vstupní větve; odpovídající rovnice 4.63–4.69 jsou výše na stránce.

### S15-P049

**Zdroj:** `Skripta.pdf` — strana 49/185.

```text
                                                                    kde:

                                                                  M je hmotnost kola
                                                                  K je tuhost pružiny
                                                                  B je tlumící faktor
                                                                  F(t) je budící síla
                                                                  Označení proměnných:
                                                                  z – zrychlení
                                                                  v – rychlost
                                                                  y – dráha kola automobilu

                                                                    Diferenciální  rovnici    4.70
                                                                popisující danou úlohu převedeme
            obr. 4.28: Tlumení kola automobilu                  na soustavu diferenciálních rovnic
                                                                prvního řádu:



                                        y′ = v                                                (4.71)
                                        v′ = z                                                (4.72)
                                              1
                                         z=     (F (t) − Ky − Bv )                            (4.73)
                                             M
                               y(0) − v(0) = 0                                                (4.74)
Prvek reprezentující násobení znázorňujeme symbolicky značkou




                                         obr. 4.29: Násobení




                                            y = x1 · x 2                                      (4.75)
Prvek reprezentující odečítání znázorňujeme symbolicky značkou




                                         obr. 4.30: Odečítání

                                                 49
```

[image/graph] Obr. 4.28: hmotnost M kola spojená paralelní pružinou K a tlumičem B s pevnou plochou; budicí síla F(t) a dráha y. Obr. 4.29: násobení x1·x2→y; obr. 4.30: odečítání x1−x2→y1.

### S15-P050

**Zdroj:** `Skripta.pdf` — strana 50/185.

```text
                                           y 1 = x1 − x2                                  (4.76)
Uvažovaný spojitý systém pak vyjádříme schématem na obr. 4.31




                     obr. 4.31: Schéma spojitého systému tlumení kola automobilu



     Takto uvedený systém chápeme jako systém otevřený, kde zdroj budící síly F (t) je součástí
okolí systému. Budeme-li uvažovat sílu F (t) jako součást systému, pak lze systém tlumení popsat
jednodušším homomorfním systémem na obr. 4.32, kde prvek G realizuje funkci 4.77.
                                                1
                             z = G(t, y, v) =     (F (t) − Ky − Bv )                      (4.77)
                                                M




              obr. 4.32: Schéma simulace homomorfního systému tlumení kola automobilu




                                                 50
```

[image/graph] Obr. 4.31: F(t) minus K·y minus B·v, násobení 1/M dává z, dva integrátory s nulovými počátečními podmínkami dávají v a y; zpětné vazby v,y. Obr. 4.32: homomorfní zjednodušení blokem G(t,y,v), za ním dvojice integrátorů, zpětné vedení v,y do G.

### S15-P051

**Zdroj:** `Skripta.pdf` — strana 51/185.

```text
5     Systémy s diskrétním chováním

    Systém S nazveme systémem s diskrétním chováním nebo diskrétním systémem, mají-li
všechny jeho prvky diskrétní chování.



5.1    Lexikální analyzátor

     Jako příklad diskrétního systému uvažujeme lexikální analyzátor, jehož úkolem je rozeznat
„slova“ určitého textu. Lexikální analyzátor je používán jako součást překladačů programů pro
kontrolu syntaxe zadaného programu. Pro názornost předpokládejme, že ve zpracovávaném textovém
souboru analyzátoru jsou umístěny řetězce znaků nad danou abecedou a že jsou oddělovány
znakem #. Principiální schéma je znázorněno na obrázku 5.1. Podněty uvažovaného systému
budou reprezentovány znaky tvořícími řetězce včetně koncového znaku #, reakcemi systému budou
informace o tom, zda zpracovaná posloupnost vstupních znaků je slovem (výstup „1“) nebo není
slovem (výstup „0“). Časovou množinu uvažovaného systému tvoří diskrétní okamžiky, v nichž jsou
čteny jednotlivé znaky ze vstupního souboru.


     Z teorie formálních jazyků je známo, že po transformaci vstupních znaků do tzv. abecedy
terminálních symbolů, může být „jazyk slov“ popsán regulární gramatikou a reprezentován obecně
nedeterministickým konečným automatem. Na základě těchto poznatků můžeme tedy navrhnout
lexikální analyzátor jako systém, jehož univerzum tvoří dva prvky znázorněné na obrázku 5.2. Jeden
prvek realizuje transformaci vstupních znaků (prvek K) a druhý prvek je tvořen konečným automatem
realizujícím vlastní lexikální analýzu (prvek A).




                                    obr. 5.1: Lexikální analyzátor




     Pro ilustraci nyní uvedeme postup návrhu lexikálního analyzátoru na příkladě konkrétních slov –
identifikátorů a celých čísel bez znaménka:

                                                 51
```

[image/graph] Obr. 5.1: vstupní soubor S1#S2#…#Sn# → v1 → lexikální analyzátor → w1.

### S15-P052

**Zdroj:** `Skripta.pdf` — strana 52/185.

```text
                                 obr. 5.2: Návrh lexikálního analyzátoru



     Vstupní abeceda systému I = L ∪ D ∪ {#} je dána sjednocením latinské abecedy, množiny
arabských číslic a koncového znaku slova #.

      Výstupní abecedou systému je binární abeceda {0, 1} s významem:

      0 - „není slovem“

      1 - „je slovem“

      Chování prvku K bude popsáno zobrazením
                                                     d je-li x1 (t) ∈ D
                                y1 (t) = ξ(x1 (t)) = l je-li x1 (t) ∈ L                         (5.1)
                                                     # je-li x1 (t) = #
kde t ∈ T

      Protože jazyk identifikátorů a celých čísel může být popsán regulární gramatikou G podle vzorce
5.2
                                   G = ({d, 1, #}, {S, N, I}, P, S)                             (5.2)
kde množina přepisovacích pravidel P má tvar dle vzorce 5.3
                                             S ::= I#| N #
                                            I ::= l | Il | Id                                   (5.3)
                                              N = d | Nd
je snadné nalézt zobrazení ξ1 a ξ2 určující chování prvku A.



                                                   52
```

[image/graph] Obr. 5.2: v1≡x1 → K (transformace vstupních znaků) → y1≡x2 → A (konečný automat) → w1≡y2.

### S15-P053

**Zdroj:** `Skripta.pdf` — strana 53/185.

```text
       Zobrazení ξ1 je dáno maticí přechodů:
 σ s (a)               S                  I                        N                  E
 σ I (a)
 d                     N                  I                        N                  E
 l                     I                  I                        E                  E
 #                     E                  S                        S                  S



                                           σs (A) = {S, I, N, E}                                  (5.4)
                                           σs (A) = {d, l, #}                                     (5.5)
kde E značí chybový stav.


      Zobrazení ξ 2 je neúplné zobrazení
                       y2 (t) = w1 (t) =ξ2 (x2 (t), s(t)) ∈ σI (A), s(t) ∈ σS (A) :
                                        ξ2 (#, I) = ξ2 (#, N ) = 1                                (5.6)
                                        ξ2 (#, E) = 0


5.2     Systémy hromadné obsluhy

     Proces uspokojování náhodně i hromadně vznikajících požadavků na obsluhu se nazývá proces
hromadné obsluhy. Předmětem teorie hromadné obsluhy, někdy také označované jako teorie
front (anglicky queueing theory), je matematické rozpracování a analyzování systémů poskytující
hromadnou obsluhu nějakých zařízení. Systém hromadné obsluhy je obsluhové zařízení poskytující
obsluhu určitého druhu. Do tohoto zařízení vstupují zákazníci, požadující konkrétní obsluhu. Zde je
nutné podotknout, že pod pojmem zákazníci se rozumí nejenom lidé, ale i neživé objekty požadující
obsloužení systémem hromadné obsluhy. Proto je také někdy místo pojmu zákazníci používáno
termínu „požadavky na obsluhu“. Zákazníci po svém obsloužení systém hromadné obsluhy opouštějí.
Obsluhové zařízení se může skládat z jednoho nebo více míst, na kterých se poskytuje konkrétní
obsluha. Tato místa se nazývají uzel obsluhy.


     Systém hromadné obsluhy (SHO) je teoretický model pro realizaci obslužných procesů. SHO je
tvořený uzly obsluhy, které poskytují obsluhu požadavkům, přicházejícím ve vstupním proudu. Po
ukončení obsluhy trvající stanovenou dobu se uzel obsluhy uvolňuje a realizovaný požadavek odchází
ve výstupním proudu.


     Protože uzel obsluhy má omezenou, je nutno řešit situaci v případě příchodu požadavku kdy není
volný žádný uzel obsluhy. V tomto případě jsou přicházející požadavky řazeny do fronty kde čekají na
obsloužení. Mohou nastat případy že požadavek na obsluhu opustí systém bez zpracování, například
pokud je fronta příliš dlouhá, obsazená, pomalé vyřizování požadavků a podobně.


     Obrázek 5.3 znázorňuje činnost systému v závislosti na čase, kde T1p , . . ., T4p představují časy
vstupu transakce do systému a T1O , . . ., T4O představují časy výstupu transakcí z uzlu obsluhy. Silné
čáry znázorňují dobu pobytu transakcí ve frontě a v uzlu obsluhy.

                                                    53
```

### S15-P054

**Zdroj:** `Skripta.pdf` — strana 54/185.

```text
                                 obr. 5.3: Činnost systému hromadné obsluhy


    Systém hromadné obsluhy je vždy tvořen následujícími prvky:

 • vstupní proud
 • fronta
 • uzly obsluhy
 • výstupní proud

Systémy hromadné obsluhy mohou být děleny podle mnoha kritérií. Zde jsou uvedeny některé z nich:

A) Kritéria vstupního proudu
     1) podle počtu požadavků
            a) omezený
            b) neomezený
     2) podle povahy
            a) deterministický
            b) stochastický
     3) podle druhu obsluhy
            a) stejnorodý - všechny požadavky požadují stejný druh obsluhy
            b) různorodý – požadavky požadují různé druhy obsluhy
     4) podle příchodu
            a) jednotlivě
            b) skupinově
     5) podle intenzity vstupu
            a) konstantní
            b) proměnlivá
B) Kritéria druhu obsluhy
     1) podle fronty
            a) ohraničené

                                                    54
```

[image/graph] Obr. 5.3: časový diagram čtyř transakcí, příchozí okamžiky zhruba 1,4,5,6, odchozí 3,8,10,11; horní úsek fronty a dolní úsek obsluhy, tučné úseky ukazují délky čekání a obsluhy. Stejný obrázek v simulace_systemu_05.pdf s. 5.

### S15-P055

**Zdroj:** `Skripta.pdf` — strana 55/185.

```text
          b) neohraničené
    2) podle doby zdržení
          a) omezený
          b) neomezený
    3) podle způsobu odchodu z fronty
          a) FIFO – první přijde, první odejde
          b) LIFO – poslední přijde, první odejde
          c) SIFO – náhodné pořadí odchodů
          d) PRI – podle priorit (atributů)
          e) GE – obecné řazení fronty
    4) podle přednosti položek
          a) slabé
          b) silné
C) Kritéria z pohledu sítě SHO
     a) paralelní řazení
     b) sériové řazení
     c) kombinované řazení
D) Kritéria z pohledu obsluhy SHO
     1) podle povahy doby obsluhy
         a) deterministický
         b) stochastický
     2) podle intenzity obsluhy
         a) konstantní
         b) proměnné
     3) podle počtu uzlů obsluhy
         a) proměnný
         b) konstantní

Při návrhu SHO na sebe narážejí dva protichůdné požadavky:

 • zákazník chce čekat co nejkratší dobu, což znamená co největší kapacitu
 • snaha redukovat náklady a minimalizovat počet uzlů obsluhy:

V zásadě rozlišujeme dva základní druhy systémů hromadné obsluhy

A) Deterministický systém. Jedná se o takový systém hromadné obsluhy, kdy výskyt jednotlivých
   vstupů požadavků a jejich doba zpracování jsou deterministické veličiny. Příkladem takových
   systémů jsou například linky hromadné výroby. Deterministický systém lze popsat jednoduchými
   matematickými závislostmi.
B) Stochastický systém. Tento systém hromadné obsluhy je charakteristický tím, že výskyt
   jednotlivých vstupů požadavků a doba jejich zpracování jsou náhodnými veličinami. Sem patří
   například různé obchodní systémy, pokladny v supermarketu, a jiné. Tyto systémy tvoří základ
   teorie hromadné obsluhy.

                                               55
```

### S15-P056

**Zdroj:** `Skripta.pdf` — strana 56/185.

```text
5.2.1   Klasifikace prvků systému hromadné obsluhy




                                 obr. 5.4: Systém hromadné obsluhy

 • x – vstup požadavků do systému
 • b – odmítnuté požadavky
 • c – realizované položky

Zdroj požadavků Ve zdroji požadavků vznikají transakce s požadavkem na zpracování v uzlu
obsluhy. Charakteristikou zdroje požadavků je rozdělení pravděpodobnosti časů mezi vstupy transakcí
do systému. Jedním extrémem je exponenciální rozdělení pravděpodobnosti, druhým extrémem je
rovnoměrné rozdělení pravděpodobnosti. Pro většinu případů v systému hromadné obsluhy se používá
Erlangovo rozdělení pravděpodobnosti ve tvaru:
                              λe−λx .(λx)m−1
                      f (x) =                pro x > 0, λ > 0, m = 1, ..., n                  (5.7)
                                 (m − 1)!
                      f (x) = 0 pro x ≤ 0                                                     (5.8)
Pro m = 1 přejde Erlangovo rozdělení v rozdělení exponenciální ve tvaru:


                                     f (x) = λe−λx pro x > 0                                  (5.9)
                                     f (x) = 0 pro x ≤ 0                                     (5.10)
Pro m = 0 platí: f (x) = konstanta

     Toto rozdělení charakterizuje např.      životnost některých elektronických zařízení.     Při
kvantitativním popisu systému je zdroj požadavků dán náhodnou proměnnou x s dalšími statistickými
charakteristikami. Se zdrojem požadavků bezprostředně souvisí charakteristiky transakcí. Transakce
mohou být obecně nositeli různých informací, které získávají při vstupu do systému nebo během
průchodu systémem. Tyto informace se mohou po dobu existence transakce v systému měnit.

Fronta Kvantitativní hodnocení fronty je představováno veličinou lf , která udává počet transakcí
ve frontě v závislosti na čase. Nejdůležitější kvantitativní charakteristiky jsou:

 • střední hodnota E(f )
 • maximální hodnota fmax

                                                56
```

[image/graph] Obr. 5.4: zdroj → x → fronta → uzel obsluhy → c; odbočka b jsou odmítnuté požadavky, t_f čas ve frontě, t_s čas obsluhy.

### S15-P057

**Zdroj:** `Skripta.pdf` — strana 57/185.

```text
V případě omezené délky fronty přistupuje další veličina b, která udává počet neobsloužených
transakcí.

Uzel obsluhy Podle počtu současně zpracovávaných transakcí je uzel obsluhy dán jednou nebo více
paralelními linkami. Uzel obsluhy je charakterizován dobou zpracování ts dané transakce. Uzel
obsluhy může být buď spolehlivý nebo nespolehlivý (pokud v něm vznikají problémy).

    Základní charakteristikou uzlu obsluhy tvoří využití uzlu obsluhy S ve tvaru:
                                                    tsi
                                               S=                                          (5.11)
                                                    tc
což je poměr celkového času činnosti obsluhy tsi k celkovém času tc .

Další charakteristiky systémů hromadné obsluhy K dalším charakteristikám systémů hromadné
obsluhy řadíme:

1) Počet prvků čekajících ve frontě v daném čase – značí se lf .
2) Počet obsluhovaných prvků (u více paralelních linek) – značí se ls .
3) Celkový počet transakcí v systému lq : lq = ls + lf .
4) Střední hodnoty pro uvedené počty transakcí: Lq = E(lq ); Ls = E(ls ); Lf = E(lf )
5) Doba čekání transakce ve frontě – značí se tf .
6) Doba obsluhy transakce v uzlu obsluhy – značí se ts .
7) Doba existence transakce v systému tq : tq = tf + ts .

5.2.2   Možnosti analytického řešení stochastického SHO
    Předpokládá se, že pravděpodobnost výskytu více než jednoho požadavku na obsluhu je v daném
okamžiku nulová. Takovéto proudy požadavků se nazývají ordinární. Přitom se zavádí tzv. parametr
proudu požadavků λ(t). Proud požadavků je stacionární, je-li λ = konst. Tzn., že pravděpodobnost
výskytu určitého počtu požadavků v intervalu ⟨t; t + ∆t⟩ nezávisí na t, ale na intervalu ∆t. Dále
budeme uvažovat pouze se stacionárními Markovovými procesy. Pro matematický popis systému
hromadné obsluhy potřebujeme znát následující informace:

 • informace o příchodu zákazníků
 • informace o době obsluhy
 • informace o počtu obsluhových linek
 • informace o zákaznících, kteří nemohou být v době svého příchodu okamžitě obslouženi

Podle výše uvedených kritérií lze systémy hromadné obsluhy klasifikovat do několika kategorií.
Nejčastější je tzv. Kendallova klasifikace systémů hromadné obsluhy.

5.2.3   Kendallova klasifikace systémů hromadné obsluhy
    V této klasifikaci jsou systémy tříděny podle tří hlavních hledisek:

1) typu stochastického procesu popisujícího příchod požadavků do systému

                                                 57
```

### S15-P058

**Zdroj:** `Skripta.pdf` — strana 58/185.

```text
2) zákona rozložení délky obsluhy
3) počtu obsluhových linek, jenž jsou zákazníkům k dispozici

Informace o těchto třech charakteristikách je zakódována ve tvaru X/Y/n,

     kde na místě X a Y jsou velká písmena a n je přirozené číslo (popř symbol ∞), značící počet
linek obsluhy. Význam písmen X a Y je vysvětlen v tabulce 1.
                         Tabulka č. 1: Charakteristiky Kendallovy klasifikace


    Písmeno                                    Význam, dosazeno za
                 X                                       Y
                 Poissonův        proces      příchodů,
        M        tj. exponenciální rozložení (navzájem Exponenciální rozložení doby obsluhy
                 nezávislých) intervalů mezi příchody
                 Erlangovo rozložení intervalů mezi Erlangovo rozložení doby obsluhy
        EK
                 příchody (s parametry λ a k)            ( s parametry λ a k)
                 Rozložení χ intervalů mezi příchody
                              2
        KN                                               Rozložení χ2 doby obsluhy
                 (n stupňů volnosti)
        D        Pravidelné deterministické příchody     Konstantní doba obsluhy
                 Obecný případ – žádné předpoklady Obecné, tj. jakékoliv rozložení doby
        G
                 o procesu příchodů                      obsluhy
        GI       Rekurentní proces příchodů              –

5.3     Konečné automaty a jejich reprezentace
    Předmětem zájmu teorie konečných automatů je každý systém, u kterého můžeme vymezit
konečné množství stavů, do nichž se může dostat a konečné množství druhů vnějších podnětů
působící změny stavů. Přitom je podstatné, aby stav systému a vnější podnět vždy dohromady
jednoznačně určovaly následující stav. Od fyzikální povahy systému, jeho geometrické struktury
apod. zcela abstrahujeme. Pro ilustraci uveďme tři velmi jednoduché příklady takových systémů.

5.3.1    Krabička
     Mějme krabičku se čtvercovým dnem o hraně délky d a v ní tři kostky o hranách délky d/2, viz
obr. 5.5




                                          obr. 5.5: Krabička


    Omezíme-li se na situace, kdy jsou kostky umístěny v rozích krabičky, dostáváme pouze čtyři
navzájem různé stavy, tak jak jsou zachyceny na obr. 5.6. Přecházet z jednoho stavu do druhého je

                                                 58
```

[image/graph] Tabulka Kendallovy klasifikace M, E_K, K_N, D, G, GI je v textu; shodná s tabulkou v simulace_systemu_05.pdf s. 20. Obr. 5.5: čtvercová krabička 2×2 se třemi čtvercovými kostkami (červená nahoře vlevo, modrá nahoře vpravo, zelená dole vlevo), čtvrtá pozice prázdná.

### S15-P059

**Zdroj:** `Skripta.pdf` — strana 59/185.

```text
možno posunem některé kostky na volný čtverec. V každém ze stavů je možno posunout právě jednu
kostku horizontálním nebo vertikálním směrem. Označme horizontální posun písmenem h a vertikální
posun písmenem v. Přechody mezi stavy označenými na obr 5.6 písmeny a, b, c, d jsou znázorněny
na obr 5.7.




                                   obr. 5.6: Možné stavy krabičky




     Šipky označené písmenem h označují změny stavů způsobené horizontálními posuny, šipky v
odpovídají vertikálním posunům. Úroveň abstrakce, se kterou je systém zachycen na obr. 5.7 je pro
teorii automatů charakteristická.




                                obr. 5.7: přechody mezi stavy krabičky




5.3.2   Jednoduchý sekvenční obvod

     Obrázek 5.8 představuje jednoduchý sekvenční obvod. M1 a M2 jsou paměti, z nichž každá
může uchovávat buď hodnotu 0, nebo 1. Paměti pracují v diskrétní časové škále. V každém okamžiku
vystupuje obsah pamětí na výstupech o1 a o2 a jsou do nich ukládány symboly ze vstupů i1 a i2 .

     Výstupy o1 a o2 jsou přiváděna do hradla realizující logickou disjunkci a výstup tohoto hradla
je připojen na vstup i2 . To znamená, že do paměti M2 vstupuje jednička právě tehdy, jestliže ji v
předchozím okamžiku obsahovala alespoň jedna z obou pamětí. Na vstup i1 se v každém časovém
okamžiku přivádí jedna ze vstupních hodnot, tedy 0 nebo 1.

                                                 59
```

[image/graph] Obr. 5.6: čtyři konfigurace a,b,c,d krabičky (a: R,B/G,prázdno; b: R,B/prázdno,G; c: prázdno,B/R,G; d: B,prázdno/R,G). Obr. 5.7: kosočtverec stavů a nahoře, b vpravo, c vlevo, d dole; hrany vodorovných h a svislých v posunů mezi sousedními stavy, podrobné vysvětlení v textu.

### S15-P060

**Zdroj:** `Skripta.pdf` — strana 60/185.

```text
                                obr. 5.8: Schéma sekvenčního obvodu



     Vstupními symboly tohoto automatu jsou tedy symboly 0 a 1 a celé zařízení se může dostávat
do čtyř různých tvarů podle toho, jaký je stav paměti M1 a M2 . Tyto stavy je možno charakterizovat
dvojicemi 00, 01, 10, 11. První symbol ve dvojici zachycuje obsah paměti M1 , druhý symbol obsah
paměti M2 . Přechody mezi stavy automatu způsobené vstupními hodnotami 0 a 1 (na vstupu i1 ) lze
znázornit diagramem na obr 5.9.




                                obr. 5.9: Přechody mezi stavy automatu


5.3.3    Systém psaní slov
     V obou předchozích příkladech 5.3.1 a 5.3.1 bylo nalezení konečné množiny stavů jednoduchou
a víceméně jednoznačnou záležitostí. Ukážeme si proto nyní jak i v komplikovaných a nekonečných
systémech lze někdy nalézt strukturu odpovídající konečnému automatu. Kromě toho se bude tento
příklad na rozdíl od předchozích vyznačovat naprostou nezávislostí na konkrétní realizaci.

     Zkoumejme systém psaní slov složených ze symbolů a, b. Elementárním stavem tohoto systému
je vždy nějaká konečná posloupnost (slovo) symbolů a, b a dvěma vnějšími podněty měnícími
stav systému připisováním symbolů a či b zprava. Všech možných konečných posloupností a, b je
nekonečně mnoho, a proto i elementárních stavů tohoto systému je nekonečně mnoho. Přesto lze
rozdělit všechny uvažované posloupnosti do několika disjunktních tříd tak, že při tomto hrubším
pohledu se celý systém bude jevit jako konečný automat. Uveďme jedno z možných rozdělení na
třídy:

A) obsahuje všechny posloupnosti končící na aab
B) obsahuje všechny posloupnosti končící na aa
C) obsahuje všechny posloupnosti končící na a a nepatřící do B (tzn. patří sem posloupnosti končící
   na ba a jednočlenná posloupnost a)

                                                 60
```

[image/graph] Obr. 5.8: sekvenční obvod, vstup x1 do paměti M1, paměť M2 a logická disjunkce V, jejíž výstup je zpětně veden na vstup M2. Obr. 5.9: stavový graf 00,01,10,11 s hranami 0/1 podle dvojic uložených bitů; 00,01 mají smyčku 0, 11 smyčku 1.

### S15-P061

**Zdroj:** `Skripta.pdf` — strana 61/185.

```text
D) obsahuje všechny posloupnosti nepatřící do A
                                                       S        S
                                                            B       C

Je vidět, že libovolná posloupnost patřící do třídy A po připsání symbolu a zprava přejde do C, zatímco
po připsání b každá taková posloupnost přejde do D. Podobně libovolná posloupnost z třídy B zůstane
po připsání symbolu a opět v B, zatímco připsání symbolu b ji převede do A. Analogicky toto platí
pro třídy C a D, jak to znázorňuje obr. 5.10




                                    obr. 5.10: Změna stavů systému



     Uvedený rozklad množiny posloupností na čtyři třídy je jen jednou z nekonečně mnoha možností,
jak na uvedený systém pohlížet jako na konečný automat. Zkuste si sami načrtnout podobný diagram
jako na obr. 5.10, např pro rozklad na pouhé dvě třídy, z nichž jedna obsahuje právě ty posloupnosti,
které obsahují sudý počet výskytů symbolu a a druhá právě ty posloupnosti s lichým počtem výskytů
a.

      K charakteristikám konečného automatu, které jsme neformálně vyslovili v úvodu, přistupuje
ještě určení jednoho stavu jako počátečního a množiny koncových stavů.

     Konečným automatem nazýváme každou pětici A = (Q, X, δ, q0 , F ), kde Q je konečná
neprázdná množina (množina stavů, stavový prostor), X je konečná neprázdná množina (množina
vstupních symbolů, vstupní abeceda), δ je zobrazení QxX → Q (přechodová funkce), q0 ∈ Q
(počáteční stav, iniciální stav), F ⊆ Q (cílová množina, množina koncových stavů). Konečný
automat lze specifikovat zadáním všech pěti parametrů, které jej určují.

5.3.4   Reprezentace konečného automatu
     Jistý konečný automat A = (Q, X, δ, q0 , F ) je zadán výčtem stavů Q = {q0 , q1 , q2 , q3 },
vstupních symbolů X = {0, 1}, hodnotami přechodové funkce pro jednotlivé argumenty
                                    δ(q0 , 0) = q0 ,        δ(q0 , 1) = q2 ,
                                    δ(q1 , 0) = q1 ,        δ(q1 , 1) = q3 ,
                                    δ(q2 , 0) = q1 ,        δ(q2 , 1) = q3 ,
                                    δ(q3 , 0) = q1 ,        δ(q3 , 0) = q3 ,

     Specifikováním počátečního stavu q0 a cílové množiny F = {q1 , q2 }

    Lepší představě o struktuře konečného automatu napomáhá vhodná grafická reprezentace
automatu. V dalším textu budeme používat tři typy reprezentace konečného automatu. Budeme je

                                                       61
```

[image/graph] Obr. 5.10: stavy A,B,C,D pro třídy slov; A→D na b, B→A na b a smyčka a, C→B a C→A na a, C→D na b, D→C na a a smyčka b.

### S15-P062

**Zdroj:** `Skripta.pdf` — strana 62/185.

```text
nyní ilustrovat na automatu z předchozího zadání.

     Konečný automat můžeme reprezentovat tabulkou, která v případě předchozího zadání vypadá
takto:
                       Tabulka č. 2: Reprezentace konečného automatu tabulkou


               0                   1
 −→ q0         q0                  q2
 ←− q1         q1                  q3
 ←− q2         q1                  q3
    q3         q1                  q3

      Tabulka udává přechodovou funkci δ automatu, počáteční stav je v ní označen −→ (šipkou mířící
na symbol stavu), koncové stavy ←− (šipkou mířící ze symbolu stavu) a v případě, že počáteční stav
leží v cílové množině, je označen ←→.

     Dalším typem reprezentace je stavový diagram znázorněný na obr. 5.11. Vrcholy stavového
diagramu odpovídají stavům automatu, hrany označují možné přechody mezi stavy a jsou ohodnoceny
příslušnými vstupními symboly. Obdobně jako v tabulce jsou počáteční stav, respektive konečné stavy
označeny neohodnocenými šipkami do stavu vcházejícími, respektive z něho vycházejícími. (až na
označení význačných stavů jsou obrázky 5.9 a 5.10 stavové diagramy).




                             obr. 5.11: Reprezentace stavovým diagramem




     Nakonec uvedeme reprezentaci stavovým stromem znázorněným na obr. 5.12. Ve stavovém
stromu z každého vrcholu, který není listem, vychází právě tolik hran, kolik je symbolů vstupní
abecedy. Kořen stromu je ohodnocen počátečním stavem. Následníci každého vrcholu jsou
ohodnoceni v souladu s přechodovou funkcí. Jestliže se nějaký stav objeví jako ohodnocení několika
vrcholů, stačí, když hrany vycházejí jen z jednoho z těchto vrcholů. Koncové stavy jsou vyznačeny
stejně jako v předchozích případech, počáteční stav není třeba vyznačovat.

                                                62
```

[image/graph] Obr. 5.11: stavový diagram čtyř stavů q0…q3; hrany a smyčky odpovídají tabulce 2 nad obrázkem, šipka vstupu q0, výstupní šipky q1,q3 značí konečné stavy.

### S15-P063

**Zdroj:** `Skripta.pdf` — strana 63/185.

```text
                               obr. 5.12: Reprezentace stavovým stromem



     Stavovým stromem je možné reprezentovat pouze automaty, u nichž je každý stav dosažitelný
z počátečního stavu. Pochopitelně nic podstatného neztrácíme, jestliže se omezíme pouze na takové
automaty. Stavový diagram dostaneme ze stavového stromu tak, že ztotožníme vrcholy ohodnocené
stejným stavem a vyznačíme počáteční stav.

     Každá z uvedených reprezentací automatu umožňuje snadno zjistit, jaká bude reakce automatu
na libovolnou posloupnost vstupních symbolů.

     Například výše uvedený automat reaguje na posloupnost symbolů 010010 tak, že se z počátečního
stavu q0 dostane postupně do stavů q0 , q2 , q1 , q1 , q3 , q1 . Uvedená posloupnost tedy převede automat
ze stavu q0 do stavu q1 . Posloupností s touto vlastností je zřejmě nekonečně mnoho. Při pozornějším
prozkoumání automatu zjistíme, že jsou to všechny posloupnosti obsahující alespoň jednu jedničku a
končící nulou. V dalším výkladu bude středem pozornosti právě možnost charakterizovat množiny (i
nekonečné) vstupních posloupností pomocí konečných automatů.

     Vstupní posloupnosti lze interpretovat různými způsoby. Nejvíce se nabízí možnost chápat
každou posloupnost vstupních symbolů jako sled obrazů jisté probíhající události tak, jak je
zachycena „čidly“ automatu. Některé události převedou automat z počátečního stavu do koncového
stavu. Pokud by automat popisoval kontrolní zařízení, pak by skutečnost, že se dostal do koncového
stavu, mohla například znamenat, že zaznamenal kombinaci vstupních symbolů signalizující poruchu.

     Konečný automat nemá k dispozici žádnou jinou paměť, vše potřebné si "pamatuje"
prostřednictvím stavu.

     Jiná možnost je chápat posloupnosti vstupních symbolů jako řetězec symbolů v jisté abecedě, čili
jakési věty. Tuto představu budeme formalizovat v následující kapitole.

5.4    Jazyky rozpoznatelné konečnými automaty
     Je-li X libovolná konečná množina (abeceda), pak X + označujeme množinu všech konečných
neprázdných posloupnostíS utvořených z prvků množiny X, e označujeme prázdnou posloupnost a
                      +
definujeme X* = X         {e}.

                                                   63
```

[image/graph] Obr. 5.12: stavový strom rozvětvený podle symbolů 0 a 1 od q0, ukončený při opakování stavu; vodorovná výstupní šipka u konečných stavů.

### S15-P064

**Zdroj:** `Skripta.pdf` — strana 64/185.

```text
    Posloupnost a1 , . . ., an ∈ X ⋆ budeme zapisovat a1 . . . an . Každou takovou posloupnost
nazýváme řetězcem nebo slovem v abecedě X, e nazýváme prázdným slovem.

    O X ⋆ mluvíme jako o množině všech řetězců nad abecedou X, o X + jako o množině
neprázdných řetězců nad X.

     Jestliže u = a1 . . .an ∈ X ⋆ a v = b1 . . .bn ∈ X ⋆ , pak řetězec uv = a1 . . . an b1 . . . bm
nazveme zřetězením slov u a v. Speciálně eu = ue = u. Symbol un budeme označovat n-násobné
zřetězení slova u, tzn u1 = u, u2 = uu, ui+1 = ui u. Délku řetězce u budeme značit |u|, tj.
|a1 . . . an | = n, (ai ∈ X) a |e| = 0.

      Je-li X konečná abeceda a L ⊆ X ⋆ , pak L nazýváme jazykem nad abecedou X.

     Ve smyslu této definice je každý přirozený jazyk, např. i čeština, jazykem nad konečnou
abecedou. Řetězce tohoto jazyka jsou všechny správně utvořené české věty. Do příslušné konečné
abecedy patří kromě všech symbolů české abecedy ještě všechny interpunkční znaménka a mezera.
Jiným typem objektů, které je užitečné zkoumat aparátem formálních jazyků, jsou programovací
jazyky. tak například řetězcem patřícím do formálního jazyka Pascal je každý syntakticky správný
program v tomto jazyce.


5.5     Způsoby reprezentace formálních jazyků konečnými automaty

    Přechodovou funkci δ : QxX → Q konečného automatu Q, X, δ, q0 , F rozšíříme na
zobecněnou přechodovou funkci δ ⋆ : QxX ⋆ → Q takto:


1. δ ⋆ (q, e) = q pro každé q ∈ Q
2. δ ⋆ (q, wa) = δ(δ ⋆ (q, w), a) pro každé q ∈ Q, w ∈ X ⋆ , a ∈ X.


Jazykem rozpoznávaným konečným automatem A pak nazveme jazyk
                               L(A) = {w; w ∈ X ⋆ &δ ⋆ (q0 , w) ∈ F }                        (5.12)
Říkáme, že řetězec w ∈ X ⋆ je přijímán automatem A, právě když w ∈ L(A).

    Existuje-li konečný automat X takový, že jazyk L = L(A), říkáme, že jazyk L je rozpoznatelný
konečným automatem.

    Symbolem F budeme označovat množinu všech jazyků rozpoznatelných konečným automatem.
Uvedeme si dva příklady jazyků patřících do F .

      L1 = {w ∈ {0, 1}⋆ ; w začíná i končí stejným symbolem, |w| ≥ 2}

      L2 = {w ∈ {a, b}⋆ ; w končí řetězcem abba}

     Jazyky L1 a L2 jsou rozpoznávané konečnými automaty, které jsou znázorněné na obrázku 5.13.
L1 je znázorněn na 5.13 a) a L2 na obrázku 5.13 b)

                                                64
```

### S15-P065

**Zdroj:** `Skripta.pdf` — strana 65/185.

```text
5.6     Kritéria pro návrh automatu




                                obr. 5.13: Rozpoznávání jazyků L1 a L2



     Dva konečné automaty A, B se nazývají ekvivalentní, jestliže rozpoznávají tentýž jazyk.,
tzn. L(A) = L(B). Ke každému konečnému automatu existuje nekonečně mnoho dalších s ním
ekvivalentních automatů. To je vidět např. z toho, že ke každému automatu lze přidat libovolný počet
zbytečných, z počátečního stavu nedosažitelných stavů.

     Problém najít k danému jazyku konečný automat, který by jej rozpoznával, tedy buď vůbec nemá
řešení anebo má nekonečně mnoho různých řešení. Při výběru jednoho z těchto řešení se zpravidla
explicitně či implicitně řídíme určitým kritériem. Většinou převládá jedno ze dvou kritérií.

      Prvním z nich je požadavek, aby navržený automat byl co nejmenší, tj. aby měl co možná
nejmenší počet stavů. Čím menší počet stavů automatu, tím má automat menší paměťové nároky
při jeho technické realizaci.

      Druhým kritériem je přehlednost a jasnost návrhu umožňující snadno ověřit jeho správnost.

     Obě kritéria jsou často v rozporu. Zmenšení automatu obvykle dosáhneme za cenu, že se jeho
struktura stane nepřehlednější. V kapitole 6, která se podrobněji zabývá metodami návrhu konečných
automatů je výrazněji preferováno kritérium přehlednosti a jednoduchosti návrhu. Tento přístup
podporuje mimo jiné i existence tzv. algoritmus redukce, kterému je věnována kapitola 5.7. Tento
algoritmus umožňuje snadno přejít od libovolného konečného automatu navrženého k rozpoznání
určitého jazyka k vůbec nejmenšímu možnému konečnému automatu rozpoznávající tentýž jazyk.
Z tohoto důvodu nebývá nutné věnovat kritériu minimality přílišnou pozornost již ve stádiu návrhu
automatu, protože po ověření jeho funkčnosti na přehledné konstrukci je možno tento automat v
závěrečné fázi návrhu jednoduše zminimalizovat.

5.7     Redukce konečného automatu
     Definice konečného automatu v kapitole 5.3.3 připouští existenci stavů, do nichž se nelze dostat
z počátečního stavu na základě žádné vstupní posloupnosti.

   Stav q konečného automatu A = (Q, X, δ, q0 , F ) se nazývá dosažitelný, jestliže existuje slovo
w ∈ X ⋆ takové, že δ(q0 , w) = q. Stavy, které nejsou dosažitelné, se nazývají nedosažitelné.

                                                 65
```

[image/graph] Obr. 5.13: dva stavové grafy rozpoznávání jazyků L1 a L2; vlevo binární hrany 0/1 a dvě koncové větve, vpravo hrany a/b a smyčky a návraty. Přesné jazyky jsou v okolním textu.

### S15-P066

**Zdroj:** `Skripta.pdf` — strana 66/185.

```text
      V automatu na obr. 5.14 jsou stavy q0 , q1 , q2 dosažitelné a stav q3 je nedosažitelný.

     Zjistit dosažitelné stavy automatu je snadný úkol. Na začátku označíme počáteční stav a dále
postupně značíme stavy do nichž je možné se dostat z nějakého již označeného stavu v jediném kroku
(tzn. stavy, do nichž ve stavovém diagramu vede z nějakého již označeného stavu orientovaná hrana).
Proceduru zakončíme v okamžiku, kdy nelze označit žádný další stav. Označené stavy jsou pak právě
všechny dosažitelné stavy.




                                   obr. 5.14: Stavový diagram automatu




      Odstraněním nedosažitelných stavů dostaneme automat ekvivalentní s původním automatem.


5.8     Rozklad množiny stavů Q na ∼ třídy
    Nechť A = (Q, X, δ, q0 , F ) je konečný automat a p, q ∈ Q. Řekneme, že stavy p, q jsou
ekvivalentní, symbolicky p ∼ q, jestliže pro každé w ∈ X* je δ(p, w) ∈ F ⇔ δ(q, w) ∈ F .

      Relace ∼ z předchozí definice je zřejmě relací ekvivalence na Q.

      Rozklad Q/ ∼ se sestrojí těmito kroky:


1. Sestrojí se rozklad R0 ; i := 0
2. Sestrojí se Ri+1 a provede se přiřazení i := i + 1
3. Jestliže Ri ̸= Ri–1 , opakuje se operace 2, jinak se pokračuje operací 4
4. Jako výsledný rozklad se označí Ri .


5.9     Rozklad Q/ ∼ pro automat A zadaný tabulkou
     V této kapitole bude podrobně probrána konstrukce rozkladů Ri pro automat A zadaný tabulkou
číslo 3.

                                                   66
```

[image/graph] Obr. 5.14: start q0, graf stavů q0,q1,q2,q3, hrany 0/1; q3 nemá cestu z q0 a je nedosažitelný. Příklad redukce automatu.

### S15-P067

**Zdroj:** `Skripta.pdf` — strana 67/185.

```text
                               Tabulka č. 3: Tabulka zadání automatu A

                      a            b
   −→ 1               2            3
    2                 2            4
   ←− 3               3            5
    4                 2            7
   ←− 5               6            3
   ←− 6               6            6
    7                 7            4
    8                 2            3
    9                 9            4


     Rozklad R0 : množina stavů Q se rozpadá do dvou tříd. Jednu z nich tvoří koncové, druhou
ostatní stavy. Označme R0 -třídy římskými číslicemi I a II a pro každou R0 -třídu sestavme tabulku,
ze které vyplyne do které R0 -třídy jsou stavy jednotlivými symboly převáděny.

       Rozklad R0 na třídy: I = {1, 2, 4, 7, 8, 9}, II = {3, 5, 6}

                                   Tabulka č. 4: Rozklad R0 na třídy

             a       b                        a         b
   1         I       II                3      II        II
   2         I       I                 5      II        II
   4         I       I                 6      II        II
   7         I       I
   8         I       II
   9         I       I


     Rozklad R1 bude zjemněním R0 . Ve stejné třídě rozkladu R1 budou ležet stavy, které jsou
ze stejné R0 -třídy stejným vstupním symbolem převedeny vždy do stejné R0 -třídy. Ve stejné třídě
rozkladu R1 budou ležet ty prvky, kterým odpovídají v tabulce stejné řádky.

       Rozklad R1 na třídy: I = {1, 8}, II = {2, 4, 7, 9}, III = {3, 5, 6}.

                                   Tabulka č. 5: Rozklad R1 na třídy

             a        b                       a         b
   1         II      III               2      II        II
   2         II      III               4      II        II
                                       7      II        II
                                       9      II        II
              a       b
   3         III     III
   5         III     III
   6         III     III


       Rozklad R2 na třídy: I = {1, 8}, II = {2, 4, 7, 9}, III = {3, 5, 6}.

                                                   67
```

[image/graph] Sada tabulek 3–5: původní přechody devíti stavů, rozdělení na třídy I, II a následně I, II, III podle přechodů a konečnosti. Hodnoty jsou v textové vrstvě stránky.

### S15-P068

**Zdroj:** `Skripta.pdf` — strana 68/185.

```text
   Protože již není možno rozklad dále zjemnit a tedy R2 = R1 , je výsledkem rozklad
Q/ ∼ = R2 . Stavový graf rozkladu je znázorněn na obrázku 5.15




                                 obr. 5.15: Stavový diagram rozkladu R1



    Pokud označíme třídy rozkladu Q/ ∼ takto: R = {1, 8}, S = {2, 4, 7, 9}, T = {3, 5, 6}.
Potom automat A/ ∼ je dán tabulkou 6.

                                      Tabulka č. 6: Automat A/ ∼

                  a           b
   →R             S           T
    S             S           S
   ←T             T           T


5.10     Normovaný tvar automatu
     Jestliže A je libovolný automat a A1 , A2 jsou jeho libovolné redukty (neobsahují nedosažitelné
stavy), potom A1 a A1 jsou izomorfní automaty. Proto je přirozené, že redukt automatu může být
určen nejvýše až na izomorfismus, tzn. vlastně až na pojmenování stavů. Libovůli v pojmenování
stavů lze vyloučit převedením automatů do tzv. normovaného tvaru.

     Konečný automat A = (Q, X, δ, q0 , F ) bez nedosažitelných stavů se převede do normovaného
tvaru procedurou, kterou nyní popíšeme. Všechny automaty s abecedou X se převádějí do
normovaného tvaru v závislosti na předem daném lineárním uspořádání množiny X = {a1 , . . . , an }.
Výsledkem normalizační procedury je jistá tabulka automatu izomorfního s A. Při konstrukci
tabulky postupujeme takto: Jestliže |Q| = n, bude množinou stavů nového automatu množina
{1, 2, . . . , n}. Struktura konstruované tabulky je znázorněna v tabulce 7.
                             Tabulka č. 7: Tabulka normovaného automatu


           a1         a2   ...       an



                                                  68
```

[image/graph] Obr. 5.15: skupiny stavů R={1,8}, S={2,4,7,9}, T={3,5,6}, tečkované obrysy; hrany a/b mezi původními stavy. Výsledná tabulka: R→S,T; S→S,S; T→T,T (sloupce a,b).

### S15-P069

**Zdroj:** `Skripta.pdf` — strana 69/185.

```text
   1
   2
   3
   ..
    .
   n

     K tomu abychom ji vyplnili, stačí určit vzájemně jednoznačnou korespondenci h : {1, . . ., n} → Q.
Přitom postupujeme tímto způsobem:

1. h(1) = df q0
2. Tabulku vyplňujeme po řádcích směrem shora dolů a každý řádek zleva doprava. Předpokládejme,
   že již máme vyplněn určitý počáteční úsek tabulky a máme stanoveno přiřazení h(1). . . . , h(i)
   pro nějaké i ≤ n. Pokračujeme ve vyplňování tabulky (podle přechodové funkce automatu A) tak
   dlouho, dokud nenarazíme na nutnost zanést do tabulky stav odpovídající stavu q, který se ještě
   nevyskytuje mezi h(1), . . . , h(i). V tomto případě položíme h(i + 1) = q a na příslušné místo
   zaneseme i + 1. Po vyplnění celé tabulky vyznačíme v levém sloupci počáteční stav, tj. A, a
   koncové stavy.

Normovaný tvar automatu daného tabulkou 8 je při uspořádání a < b dán tabulkou 9 a) a při
uspořádání b < a tabulkou 9 b).

                                   Tabulka č. 8: Zadání automatu

                  a           b
    A             B           A
   ↔B             D           C
    C             A           D
   ←D             A           B

                            Tabulka č. 9: Normované tvary automatu a) b)
            a     b                                   b      a
  ↔1        2     3     h(1) = B            ↔1        2      3      h(1) = B
  ←2        4     1     h(2) = D            2         3      4      h(2) = C
   3        4     2     h(3) = C            ↔3        1      4      h(3) = D
   4        1     4     h(4) = A            4         4      1      h(4) = A




     Za povšimnutí stojí, že při použití popsaného normalizačního postupu na automat neobsahující
nedosažitelné stavy se tabulka jednoznačně zaplňuje až do okamžiku, kdy jsou vyčerpány všechny
dosažitelné stavy. Zakončíme-li proces v tomto okamžiku, dostáváme normovaný tvar automatu
vzniklého z výchozího automatu odstraněním nedosažitelných stavů. Lze tedy normalizaci spojit s
odstraněním nedosažitelných stavů. Tak budeme postupovat v následujícím ověření ekvivalence dvou
automatů.

                                                69
```

[image/graph] Tabulky 7–9: prázdná šablona normovaného automatu, zadaný automat A–D a dva normované tvary pro pořadí a<b nebo b<a, včetně bijekce h. Hodnoty jsou v textovém přepisu.

### S15-P070

**Zdroj:** `Skripta.pdf` — strana 70/185.

```text
5.10.1     Ověření ekvivalence automatů
    Zjišťujeme zda automaty A1 a A2 zadané následujícími tabulkami 10 a 11 jsou ekvivalentní.

                                                Tabulka č. 10: Automat A1

                        a                  b
    ↔ q0                q0                 q5
     q1                 q1                 q3
     q2                 q2                 q7
     q3                 q3                 q2
    ← q4                q6                 q1
     q5                 q5                 q1
    ← q6                q4                 q2
     q7                 q7                 q0



                                                Tabulka č. 11: Automat A2

                        b                  a
    A                   G                  H
     B                  A                  B
     C                  D                  E
    D                   B                  D
     E                  D                  C
     F                  E                  F
    ↔G                  F                  G
    H                   G                  A



      Jak již bylo řečeno na začátku kapitoly 5.10, automaty A1 , A2 jsou ekvivalentní, právě když
se normalizované tvary jejich reduktů rovnají. Jelikož budeme převádět redukt do normovaného
tvaru, je výhodnější použít obráceného postupu rovněž zmíněného v kapitole 5.10 a nejprve provést
sloučení ekvivalentních stavů. Pro konstrukci A1 / ∼ použijeme algoritmu pro rozklad automatu do
tříd uvedeném v kapitole 5.8. Vzniknou tyto rozklady (ověřte):

    R0 : {q0 , q4 , q6 }, {q1 , q2 , q3 , q5 , q7 }

    R1 : {q0 , q4 , q6 }, {q1 , q2 , q3 , q5 }, {q7 }

    R2 : {q0 , q4 , q6 }, {q1 , q3 , q5 }, {q2 }, {q7 }

    R3 : {q0 , q4 }, {q6 }, {q1 , q5 },{q3 }, {q2 }, {q7 }

    R4 : {q0 }, {q4 }, {q6 }, {q1 }, {q5 },{q3 }, {q2 }, {q7 }

    Žádné dva stavy automatu tedy nejsou ekvivalentní. Zbývá už jen odstranit nedosažitelné stavy
a vzniklý automat převést do normalizovaného stavu. Oba úkoly lze provést zároveň, jak jsme už
upozornili. Výsledkem je automat uvedený v tabulce 12.

                                                             70
```

[image/graph] Tabulky 10–11: přechodové tabulky A1 a A2 s jinými názvy stavů i pořadím sloupců; pod nimi iterace rozkladů R0…R4 pro test ekvivalence.

### S15-P071

**Zdroj:** `Skripta.pdf` — strana 71/185.

```text
                               Tabulka č. 12: Normovaný automat A1

              a         b
  ↔1          1         2        h(1) = q0
  2           2         3        h(2) = q5
  3           3         4        h(3) = q1
  4           4         5        h(4) = q3
  5           5         6        h(5) = q2
  6           6         1        h(6) = q7


    Zkonstruujeme A2 / ∼

    R0 : {A, B, C, D, E, F, H}, {G}

    R1 : {A, H}, {B, C, D, E, F}, {G}

    R2 : {A, H}, {B}, {C, D, E, F}, {G}

    R3 : {A, H}, {B}, {C, D, E, F}, {G}

    R4 : {A, H}, {B}, {C, E}, {F}, {D}, {G}

    R5 : {A, H}, {B}, {C, E}, {F}, {D}, {G}

    R4 = R : 5, to znamená, že R5 je rovno rozkladu stavového prostoru automatu A2 podle
ekvivalence ∼. Automat A2 / ∼ popíšeme tabulkou, ve které je každá ∼-třída označena některým
svým reprezentantem.

                  b             a
    A             G             A
     B            A             B
     C            D             C
     F            C             F
    D             B             D
    ↔G            F             G


     Při převádění do normovaného tvaru je třeba dbát aby symboly vstupní abecedy byly v tabulce
stejně uspořádány, jako v prvním případě. Pak dostaneme tuto tabulku:

                               Tabulka č. 13: Normovaný automat A2

              a         b
  ↔1          1         2        h(1) = G
  2           2         3        h(2) = F
  3           3         4        h(3) = C
  4           4         5        h(4) = D
  5           5         6        h(5) = B
  6           6         1        h(6) = A

                                               71
```

[image/graph] Tabulky 12–13: normované automaty A1 a A2, šest stavů; mezi nimi postup rozkladu a redukce A2. Shoda přechodových tabulek slouží k ověření ekvivalence.

### S15-P072

**Zdroj:** `Skripta.pdf` — strana 72/185.

```text
    V obou případech jsme dostali stejný normovaný tvar reduktu z čehož vyplývá, že A1 a A2 jsou
ekvivalentní. Bez dalšího dokazování konstatujeme fakt, že mezi všemi automaty ekvivalentními s
daným automatem má každý jeho redukt nejmenší počet stavů.




                                              72
```

### S15-P073

**Zdroj:** `Skripta.pdf` — strana 73/185.

```text
6      Metody návrhu konečných automatů
    Teoretické nástroje, se kterými se seznámíme v této kapitole, lze často využít při návrhu
konečných automatů. Jejich použití zpravidla umožňuje navrhnout automat s menší mentální
námahou a usnadňuje kontrolu návrhu.

6.1     Nedeterministické konečné automaty
     Typickou situaci, ve které při návrhu konečného automatu pomáhá pojem nedeterministického
automatu, probereme v následujícím příkladu návrhu konečného automatu přijímající právě všechna
slova v abecedě {0,1}, která splňují alespoň jednu z těchto podmínek:


    A) slovo začíná úsekem (prefixem) 01001

    B) slovo obsahuje 01010 jako podslovo (tzn. je ve tvaru u01010v, kde u, v {0,1}*)

    C) slovo končí úsekem (sufixem) 0011
       Automat rozpoznávající tento jazyk je reprezentován obrázkem 6.1




                                  obr. 6.1: Stavový diagram automatu


Přesto, že se jedná o jednoduchý příklad, vyžaduje návrh příslušného automatu značnou dávku
pozornosti. Ani ověření, že automat skutečně rozpoznává jazyk, není úplně jednoduchou záležitostí,
jak se sami můžete přesvědčit. U komplikovanějších případů, zahrnující např. větší počet podmínek
nebo delší kontrolovaná podslova, by se návrh podobného konečného automatu mohl stát skutečným
problémem a existovalo by reálné nebezpečí, že se do návrhu vloudí chyba. Vítanou pomocí v tomto
a podobných případech bude pojem nedeterministický konečný automat, který si nyní zavedeme.

     Nedeterministickým konečným automatem budeme nazývat pětici A = (Q, X, δ, I, F ), kde
Q a X jsou po řadě neprázdné konečné množiny stavů a vstupních symbolů, δ : QxX → P (Q)
je přechodová funkce [ P (Q) označuje množinu všech podmnožin množiny Q], I ⊆ Q je množina
počátečních stavů a F ⊆ Q je množina koncových stavů.

     Pojem nedeterministického konečného automatu je zobecněním pojmu konečného automatu.
Také tyto automaty lze analogicky reprezentovat tabulkou či stavovým diagramem. Na rozdíl od
deterministického případu nemusí být u nedeterministických automatů stavem a vstupním symbolem

                                                 73
```

[image/graph] Obr. 6.1: stavový diagram deterministického automatu pro sjednocení podmínek A/B/C uvedených na stránce; mnoho hran 0/1 a smyček, koncové stavy označeny výstupními šipkami. Jednotlivé hrany jsou v malém obrázku obtížně čitelné.

### S15-P074

**Zdroj:** `Skripta.pdf` — strana 74/185.

```text
                              Tabulka č. 14: Nedeterministický automat A

                     a             b
     ↔1             1,2            3
     →2              3             4
     3              1,3            3
     ←4              1             3


jednoznačně určen stav do kterého automat přejde. Je vymezena pouze množina stavů, do kterých
může přejít. Druhým rozdílným rysem je obecně víceprvková množina počátečních stavů. Příklad
reprezentace tabulkou nedeterministického automatu je v tabulce 14.

    Zobecnění automatu na nedeterministický automat vyžaduje příslušné rozšíření definice
rozpoznávání jazyka. Slovo je nedeterministickým konečným automatem přijímáno, jestliže
odpovídá nějaké cestě z některého počátečního do některého koncového stavu. Formálně tedy
můžeme definovat:

    Neprázdné slovo w = x1 . . .xn ∈ X + je přijímáno nedeterministickým konečným automatem
A = (Q, X, δ, I, F ), jestliže existuje posloupnost q1 , . . . , qn+1 stavů z Q taková, že q1 ∈ I, qn+1 ∈ F
a pro všechna i ∈ {1, . . ., n} je qi+1 = δ(qi , xi ). Prázdné slovo je automatem přijímáno,
právě když I ∩ F ̸= 0. L(A) označuje jazyk rozpoznávaný nedeterministickým konečným
automatem A, tj. množinu slov tímto automatem přijímaných. Říkáme, že jazyk L je rozpoznatelný
nedeterministickým konečným automatem, právě když existuje nedeterministický konečný automat
A takový, že L(A) = L.

     Jazyk definovaný na začátku kapitoly 6.1 je rozpoznáván nedeterministickým automatem z obr.
6.2. Srovnejte, jak odpovídá struktura zadání zadaného jazyka se strukturou diagramu na obr. 6.2.




                                  obr. 6.2: Nedeterministický automat



     Kromě toho si na obrázku povšimněte ještě jednoho zajímavého rysu plynoucího z předchozí
definice. Z některých vrcholů vycházejí méně než dvě šipky. To je zcela korektní, protože podle
této definice přiřazuje přechodová funkce každé dvojici z Q × X jistou množinu pokračování. Také
například prázdnou množinu. Pokud máte pochybnosti, jaký vliv má na přijetí slova výpočet, který
takto uvázne v některém stavu, vraťte se ke zmiňované definici a znovu si ji promyslete.

    Na každý konečný automat lze pohlížet jako na speciální případ nedeterministického konečného
automatu. Proto každý jazyk rozpoznatelný deterministickým automatem je také rozpoznatelný
automatem nedeterministickým. Důležité je, že platí i obrácené tvrzení.

                                                  74
```

[image/graph] Obr. 6.2: nedeterministický automat pro tentýž jazyk jako 6.1; tři větve odpovídají prefixu, podřetězci a sufixu, značky 0/1 a smyčky. Nahoře je tabulka nedeterministických přechodů.

### S15-P075

**Zdroj:** `Skripta.pdf` — strana 75/185.

```text
6.2    Tvorba deterministického automatu

     Postup vytvoření deterministického automatu o n stavech vede k vytvoření deterministického
automatu o 2n stavech. Tomuto enormnímu vzrůstu velikosti se často můžeme vyhnout tím, že
okamžitě vyloučíme stavy, které nejsou dosažitelné z počátečního stavu. Většinou přímo konstruujeme
stavový strom příslušného deterministického automatu tak jak to ukážeme v následujícím příkladu.
Výsledný automat lze často zmenšit algoritmem redukce konečného automatu popsaného v kapitole
5.7. Výsledkem je vůbec nejmenší možný deterministický konečný automat ekvivalentní s výchozím
automatem. Přechod od výchozího nedeterministického automatu k výslednému deterministickému
konečnému automatu je čistě mechanický a lze jej realizovat na počítači.


    K nedeterministickému automatu definovaného tabulkou 14 sestrojíme ekvivalentní deterministický
konečný automat. Konstruujeme přímo stavový strom automatu. Výsledek je na obr. 6.3. Dostáváme
pouze 5 stavů, zatímco P (Q), množina všech podmnožin množiny Q má 16 prvků. Redukt tohoto
automatu má dokonce jen 4 stavy.




                             obr. 6.3: Stavový strom konečného automatu




     Definujme zobecněný nedeterministický konečný automat jako pětici A = (Q, X, δ, I, F ),
kde Q, X, I, F jsou po řadě konečné množiny stavů, vstupních symbolů, počátečních a koncových
stavů a δ je přechodová funkce δ : Qx(X ∪ {e}) → P (Q) . Oproti nedeterministickému
konečnému automatu zde přechodová funkce připouští e-přechody, tzn. možnost přejít z jednoho
stavu do druhého aniž by se přečetl další vstupní symbol.


     Zobecněné nedeterministické konečné automaty je možné zcela analogicky, jako nedeterministické
konečné automaty, reprezentovat stavovým grafem. Jednoduchý příklad takového diagramu je na obr.
6.4. Tento automat zřejmě přijímá slova tvořená sudým počtem symbolů a následovaných sudým
počtem symbolů b.


    Každý jazyk rozpoznatelný zobecněným nedeterministickým konečným automatem je
rozpoznatelný konečným automatem.

                                                75
```

[image/graph] Obr. 6.3: stavový strom determinizačního postupu, start množina {1,2,3}, větvení a,b na množiny {1,2}, {3,4}, {1,3}, {3}, opakující se množiny uzavírají větve. Výstupní šipky značí konečné množiny stavů.

### S15-P076

**Zdroj:** `Skripta.pdf` — strana 76/185.

```text
                               obr. 6.4: Stavové diagramy automatu



6.3    Příklady využití konečných automatů
     Konečné automaty potkáváme prakticky na každém kroku. Příkladem může být automat
na nápoje, který po vhození „libovolného“ množství mincí vydá požadovaný nápoj a vrátí zpět
přebytečnou částku. Dalším příkladem může být turniket, který vpustí zákazníka až po uhrazení
dostatečné      částky      peněz        podobně    jako        automat       na      nápoje.
Konečný automat definovaný Σ, S, s0 , δ, F kde:

  Σ - abeceda

  S - množina stavů

  s0 - počáteční stav

  δ - přepisovací pravidla
                                                                      obr. 6.5: Praktické využití KA
  F - množina konečných stavů (může být prázdná)

Konečný automat můžeme reprezentovat pomocí grafu. Graf na obrázku 6.6 znázorňuje práci
konečného automatu řídícího turniket.
• hrany - přechody
• uzly - stavy




                             obr. 6.6: Reprezentace KA pomocí grafu


6.4    Simulace systému pomocí konečného automatu
     Pomocí konečného automatu budeme simulovat hrací pole podobně jako v kapitole 5.3.1, které
rozšíříme na pole o rozměrech 3 x 3. Pole tedy bude mít tyto parametry:
• 9 polí
• 8 kamenů
• 1 volné pole

                                               76
```

[image/graph] Obr. 6.4: dva grafy automatů, vlevo přechod ε a hrany a,b, vpravo odpovídající graf bez ε. Obr. 6.5: obrázek turniketu. Obr. 6.6: Locked/Unlocked, přechod Locked→Unlocked Coin, Unlocked→Locked Push, smyčka Locked Push a Unlocked Coin.

### S15-P077

**Zdroj:** `Skripta.pdf` — strana 77/185.

```text
V jednom kroku můžeme vždy pohnout pouze jedním kamenem ležící vedle mezery, což lze
interpretovat jako přesun mezery. Systém se tedy může nacházet v jednom z devíti stavů znázorněných
na obrázku č. 6.8. Konečný automat bude přijímat povely pro přesun mezery jak je naznačeno na
obrázku č. 6.7. Lze přijímat pouze platnou sekvenci povelů, což znamená, že se mezera zadáním
povelu nesmí přesunout mimo hrací plochu.
   U - nahoru
   R - doprava
   D - dolů
   L - doleva

6.4.1   Definice konečného automatu
     V několika následujících krocích provedeme definici konečného automatu představující hrací pole
jehož implementaci budeme následně realizovat v prostředí Matlab.




                           obr. 6.7: Povely přijímané konečným automatem




                              obr. 6.8: Možné stavy konečného automatu

                                                77
```

[image/graph] Obr. 6.7: červené hrací pole 3×3, volný střed a čtyři šipky U,R,D,L. Obr. 6.8: devět stavů podle polohy jediné bílé (volné) buňky, ostatní jsou červené.

### S15-P078

**Zdroj:** `Skripta.pdf` — strana 78/185.

```text
    Jednotlivé stavy hracího pole je nutno označit. V našem případě si je označíme písmeny A - I
(pozor, Matlab rozlišuje velikosti písmen).




                       obr. 6.9: Možné stavy konečného automatu s označením




                                obr. 6.10: Graf konečného automatu

                                               78
```

[image/graph] Obr. 6.9: devět konfigurací označených A–I po řádcích podle polohy volného pole. Obr. 6.10: mřížka stavů A B C / D E F / G H I, horizontální sousedé propojeni R doprava a L doleva, vertikální D dolů a U nahoru.

### S15-P079

**Zdroj:** `Skripta.pdf` — strana 79/185.

```text
    Spojením obrázku s možnými stavy a grafu konečného automatu dostaneme výsledné grafické
znázornění funkce konečného automatu, viz obrázek č. 6.11.




                                 obr. 6.11: Konečný automat s grafem


     Jako poslední krok je nutno vytvořit tabulku přechodů, které je možno uskutečnit z jednotlivých
stavů. Tato tabulka představuje jinou reprezentaci konečného automatu a je výhodnější pro
programovou implementaci konečného automatu. Tato výsledná tabulka č. 15 udává přes které
symboly abecedy se dostaneme z jednoho stavu hracího pole do jiného.
                                    Tabulka č. 15: Tabulka přechodů

                                         U        R        D          L
                                A                 B        D
                                B                 C        E          A
                                C                          F          B
                                D        A        E        G
                                E        B        F        H          D
                                F        C                 I          E
                                G        D        H
                                H        E        I                   G
                                I        F                            H


6.4.2   Implemetace konečného automatu v Matlabu
    Implementaci KA zahájíme definicemi funkcí jednotlivých „pohybů“ hracího pole moveDown,
moveUp, moveLeft, moveRight, které reprezentují jednotlivé hrany grafu.

                                                  79
```

[image/graph] Obr. 6.11: překryv mřížky stavů A–I s jejich konfiguracemi a šipkami U/R/D/L; tabulka přechodů 15 pod grafem obsahuje všechny povolené posuny.

### S15-P080

**Zdroj:** `Skripta.pdf` — strana 80/185.

```text
soubor moveDown.m

 1   function moveDown()
 2     global state;
 3     [r, c] = find(state == 0);
 4
 5    state(r, c) = 1;
 6    state(r + 1, c) = 0;
 7
 8     % vypsat stav
 9     state
10   end


soubor moveUp.m

 1   function moveUp()
 2     global state;
 3     [r, c] = find(state == 0);
 4
 5    state(r, c) = 1;
 6    state(r - 1, c) = 0;
 7

 8     % vypsat stav
 9     state
10   end


soubor moveLeft.m

 1   function moveLeft()
 2     global state;
 3     [r, c] = find(state == 0);
 4
 5    state(r, c) = 1;
 6    state(r, c - 1) = 0;
 7
 8     % vypsat stav
 9     state
10   end


soubor moveRight.m

 1   function moveRight()
 2     global state;
 3     [r, c] = find(state == 0);
 4

 5    state(r, c) = 1;
 6    state(r, c + 1) = 0;
 7
 8     % vypsat stav
 9     state
10   end



                                    80
```

[image/graph] Čtyři orámované výpisy MATLAB funkcí moveDown, moveUp, moveLeft, moveRight, včetně čísel řádků; v textové vrstvě.

### S15-P081

**Zdroj:** `Skripta.pdf` — strana 81/185.

```text
    Funkce fsm realizuje vlastní změny hracího pole podle zadaných příkazů. Nejprve je nalezen
vhodný přechod včetně kontroly zda jej lze realizovat pomocí funkce findTransition a poté je změna
provedena.

soubor fsm.m

 1   function steps = fsm(alphabet, states, transitions, init, commands, actions)
 2
 3    state = init; steps = [state];
 4    for c = commands
 5
 6      [r, c] = findTransition(state, states, c, alphabet);
 7
 8      if transitions(r, c) ̸= ' '
 9        state = transitions(r, c);
10        steps(end + 1) = state;
11
12         act = actions{c};        % vybrat odpovidajici funkci
13         act();                   % zavolat ji
14
15       else
16         error('Nepovoleny prechod.');
17       end
18     end
19   end


soubor findTransition.m

 1   function [r, c] = findTransition(state, states, c, alphabet)
 2
 3      % najdeme kde jsme
 4    r = find(state == states);
 5

 6      % najde podle prikazu, kam se presunout
 7    c = find(c == alphabet);
 8
 9     if isempty(r) || isempty(c)
10       error('Nenalezeno.');
11     end
12   end


     Hlavní program main.m obsahuje definice stavů (states na řádku 3), abecedy (alphabet na řádku
4), přechodů (transitions od řádku 5) ve kterém řádky představují stavy a sloupce představují abecedu.
Dále se v něm nachází definice proměnné stavu hracího pole (state od řádku 25), výchozí stav (init na
řádku 17) a sekvence příkazů, které jsou po spuštění programu provedeny (commands na řádku 19).

soubor main.m

 1   clear all; close all; clc; disp('Konecny automat');
 2
 3   states = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I'];
 4   alphabet = ['U', 'R', 'D', 'L'];
 5   transitions = [

                                                 81
```

[image/graph] Výpisy MATLAB fsm.m, findTransition.m a začátek main.m. Číslované řádky v textovém přepisu.

### S15-P082

**Zdroj:** `Skripta.pdf` — strana 82/185.

```text
 6   ' ', 'B', 'D', ' ';
 7   ' ', 'C', 'E', 'A';
 8   ' ', ' ', 'F', 'B';
 9   'A', 'E', 'G', ' ';
10   'B', 'F', 'H', 'D';
11   'C', ' ', 'I', 'E';
12   'D', 'H', ' ', ' ';
13   'E', 'I', ' ', 'G';
14   'F', ' ', ' ', 'H';
15   ];
16
17   init = 'A';
18   %commands = 'RRDLLDRR';
19   commands = 'RRDDLLUR';
20
21   %states = fsm(alphabet, states, transitions, init, commands)
22
23   % zavedeme globalni promennou pro stav pole
24   global state;
25   state = [
26     0,1,1;
27     1,1,1;
28     1,1,1
29   ];
30

31   % ukazatele na funkce pomoci @
32   actions = {@moveUp, @moveRight, @moveDown, @moveLeft};
33
34   states = fsm(alphabet, states, transitions, init, commands, actions)



6.5     Systémy s kombinovaným chováním
     Spojité a diskrétní systémy představují disjunktní třídy obecných systémů. Často je potřebné
uvažovat systémy, které připouštějí koexistenci spojitých i diskrétních prvků. Tyto systémy budeme
dále označovat jako systémy kombinované.

6.6     Systémy s deterministickým, nedeterministickým a stochastickým
        chováním
     Systém označíme jako systém s deterministickým chováním, respektive systém deterministický,
mají-li všechny jeho prvky deterministické chování. Systém, jenž obsahuje alespoň jeden
nedeterministický prvek, označíme jako systém nedeterministický. Systém, jehož všechny
nedeterministické prvky jsou stochastické, označíme jako systém stochastickým.




                                               82
```

[image/graph] Pokračování main.m (přechodová matice, počáteční stav, sekvence příkazů, hrací pole a funkční handly), v textové vrstvě.

### S15-P083

**Zdroj:** `Skripta.pdf` — strana 83/185.

```text
7      Gramatiky

7.1     Generativní gramatika

     Generativní gramatika je uspořádaná čtveřice G = (N, Σ, S, P ), kde N a Σ jsou dvě
disjunktní konečné abecedy, S ∈ N , a P je konečná množina přepisovacích pravidel tvaru
α −→ β, kde α, β jsou slova z abecedy N ∪ Σ, přičemž α obsahuje alespoň jeden symbol z
abecedy N .

    N se nazývá množina neterminálů (proměnných), Σ se nazývá množina terminálů a S je
počáteční symbol.

    Generativní gramatika G = (N, Σ, S, P ) určuje přepisovací systém (Π ∪ Σ, P ).           V
souvislostí s gramatikou G jsou výrazy „(přímo) generuje“, „odvození“ atd. podobně jako symboly
⇒, ⇒ ⋆ chápány jako tyto výrazy a symboly definované pro přepisovací pravidla (Π ∪ Σ, P )

     Jazyk L(G ) generovaný generativní gramatikou G je definován rovnicí 7.1.
                                                               ∗
                                 L(G ) = {w; w ∈ Σ ⋆ a S ⇒ w}                                  (7.1)
                                                               G
Je tedy tvořen všemi slovy v terminální abecedě, která lze dovodit z počátečního symbolu.

      Generování slov pomocí generativní gramatiky si předvedeme v následujících příkladech.


1. Nechť G = (N, Σ, S, P ) je generativní gramatika, kde N = {S}, Σ = {0, 1},
   P = {S −→ 0S1, S −→ 01}. Ze zadání je ihned zřejmé: L(G ) = {0n 1n ; n ≥ 1}.
2. Nechť G = (N, Σ, S, P ), kde N = {S, B, C, }, Σ = {a, b, c}.
   P nechť je tvořeno těmito pravidly:
     1. S → SaBC
     2. S → aBC
     3. aB → Ba
     4. Ba → Ab
     5. aC → Ca
     6. Ca → Ac
     7. BC → CB
     8. CB → BC
     9. B → b
    10. C → c


V tomto případě L(G ) obsahuje právě všechna neprázdná slova ze Σ∗, v nichž se vyskytuje stejný
počet symbolů a, b i c. Na ukázku si odvodíme slovo caabbcbac:

                                                83
```

### S15-P084

**Zdroj:** `Skripta.pdf` — strana 84/185.

```text
S ⇒(1) SaBC ⇒(1) SaBCaBC ⇒(2) aBCaBCaBC ⇒(7) aCBaBCaBC ⇒(5) CaBaBCaBC ⇒
                (10) caBaBCaBC ⇒(4) caaBBCaBC ⇒(9) caabBCaBC ⇒(9) caabbCaBC ⇒

                           (10) caabbcaaBC ⇒(3) caabbcBaC ⇒(10) caabbcBac ⇒(9) caabbcabc
                                                                                   (7.2)
V odvození jsou pro lepší orientaci zapsána i čísla použitých pravidel.

    Ověřme, že gramatika skutečně generuje daný jazyk. Nejprve ukažme, že každé slovo z L(G )
obsahuje stejný počet symbolů a, b, c. Nechť w ∈ L(G ). Potom S ⇒ ⋆w a existuje odvození
S ⇒ w1 ⇒ w2 ⇒ ... ⇒ wn = w pro nějaké n ≥ 1.

     Z tvaru přepisovacích pravidel této gramatiky vyplývá, že všechna slova v odvození mají nutně
tuto vlastnost:

     Jestliže u(x) označuje počet symbolů X ve slově u, potom
                   wi (a) = wi (b) + wi (B) = wi (c) + wi (C), 1 ≤ i ≤ n
Protože wn = w obsahuje pouze terminály, je wn (B) = wn (c) = 0 a tedy
w(a) = w(b) = w(c).

    Zbývá ukázat, že každé neprázdné slovo tvořené stejným počtem symbolů a, b, c patří do
L(G ). Zvolme proto libovolné slovo w ∈ Σ∗ obsahující n(n ≥ 1) symbolů a, b, c. Zvolené slovo
vytvoříme takto:

 I. Nejprve (n-1)-krát použijeme pravidlo (1), potom jednou pravidlo (2).         Tím vznikne slovo
    (aBC)n .
II. Pomocí pravidel (2) až (8) přeskupíme symboly ve slově (aBC)n tak aby vzniklo slovo, které se
    liší od slova w pouze tím, že na místě b stojí vždy B a na místě c stojí C.
III. Pomocí pravidel (9) a (10) změníme všechna B na b a všechna C na c.

V dalším příkladě si uvedeme gramatiku, která generuje právě všechny zápisy čísel přípustné v jazyce
Algol 60. Gramatiku zapíšeme v tzv. Backusově-Naurově formě (BNF). V ní se místo symbolu užívá
::=, neterminály jsou značeny slovy uzavřenými do závorek < > a všechna pravidla se stejnou levou
stranou se shrnou do jednoho zápisu tak, že se zapíše společná levá strana, potom znak ::= a napravo
od něho postupně všechny pravé strany pravidel oddělené svislými čarami. Pravidla této gramatiky
vypadají takto:

<číslo> ::= <číslo bez znaménka> | + <číslo bez znaménka> | - <číslo bez znaménka>,
<číslo bez znaménka> ::= <desetinné číslo> | <exponentová část> | <desetinné číslo> <exponentová
část>,
<desetinné číslo> ::= <celé číslo bez znaménka> | <desetinná část> | <celé číslo bez znaménka>
<desetinná část>
<exponentová část> ::= 10<celé číslo>
<desetinná část> ::= .<celé číslo bez znaménka>
<celé číslo> ::= <celé číslo bez znaménka> | + <celé číslo bez znaménka> | - <celé číslo bez znaménka>
<celé číslo bez znaménka> ::= <číslice> | <celé číslo bez znaménka><číslice>

                                                 84
```

### S15-P085

**Zdroj:** `Skripta.pdf` — strana 85/185.

```text
<číslice> ::= 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9

     Počátečním symbolem této gramatiky je neterminál <číslo>, terminály jsou 0, 1, 2, 3, 4, 5, 6, 7,
8, 9, +, -, ., 10, celkem tedy 14 terminálních symbolů, kde poslední terminál „10“ je základem pro
exponentovou část a nepředstavuje spojení dvou terminálů 1 a 0. Zkuste si sami podle této gramatiky
vygenerovat slova 299, -.981 10-06 nebo .1234, které jsou přípustnými zápisy čísel v Algolu 60.

7.2      Chomského hierarchie
     Některé jazyky lze generovat i gramatikami, které mají přepisovací pravidla speciálního typu, tj.
nevyužívají všech možností nabízených obecnou definicí gramatiky. Má proto smysl třídit gramatiky
podle tvarů pravidel, které obsahují. Nejstarší a nejznámější klasifikací gramatik založených na tomto
principu je klasifikace, kterou zavedl N. Chomsky.

    Gramatiku G v obecném formě tak, jak byla definována v kapitole 7.1 budeme nazývat
gramatikou typu 0. Jazyk generovaný gramatikou typu 0 se nazývá jazyk typu 0.

    Gramatika G = (N, Σ, S, P ) se nazývá gramatika typu 1 nebo kontextová gramatika, právě
když každé přepisovací pravidlo z P je ve tvaru
                                                      αXβ → αγβ                                  (7.3)
kde α, β ∈ (N ∪ Σ)⋆, X ∈ N a γ ∈ (N ∪ Σ)+ ( tzn. |γ| ≥ 1), neboli je γ neprázdný řetězec.
Jedinou výjimkou může být pravidlo S → e, jehož výskyt však znamená, že S se nesmí objevit na
pravé straně žádného přepisovacího pravidla z P . Jazyk typu 1 nebo kontextový jazyk je každý jazyk,
který lze generovat nějakou kontextovou gramatikou.

    Gramatika typu 2 neboli bezkontextová gramatika je každá gramatika G = (N, Σ, S, P ) , kde
P obsahuje pouze pravidla typu
                                   X → γ, kde X ∈ N a γ ∈ (N ∪ Σ)⋆                               (7.4)
Jazyk se nazývá bezkontextový nebo typu 2, právě tehdy když jej lze vygenerovat nějakou
bezkontextovou gramatikou.

    Gramatika G = (N, Σ, S, P ) je typu 3 neboli regulární (nebo také pravá lineární), jestliže je
každé pravidlo z P v jednom z těchto tvarů:
                                                       X → wY                                    (7.5)
                                                       X→w                                       (7.6)
                                             kde X, Y ∈ N, w ∈ Σ⋆
Jazyk se nazývá regulární neboli typu 3, jestliže jej lze generovat regulární gramatikou.

     Použití kontextového pravidla αXβ → αγβ i bezkontextového pravidla X → γ má stejný
efekt: Neterminál X se přepíše na γ, ostatní části slova zůstanou nezměněny. V prvním případě však
k tomu dojde jen tehdy, jestliže je X obklopeno řetězci α a β, tj. možnost přepsání na γ závisí
na kontextu, ve kterém se X vyskytuje. Ve druhém případě přepsání X na kontextu nezávisí. Toto
pozorování vysvětluje, proč se gramatiky typu 1 nazývají kontextové a gramatiky typu 2 bezkontextové.

     Poslední věta v definici kontextové gramatiky hovořící o pravidle S → e je do definice
pojata pouze proto aby další teorie byla co nejjednodušší, speciálně aby platilo tvrzení inkluze

                                                         85
```

### S15-P086

**Zdroj:** `Skripta.pdf` — strana 86/185.

```text
L0 ⊇ L1 ⊇ L2 ⊇ L3 , kde symbolem L (pro i = 0, 1, 2, 3) značíme třídu všech jazyků typu i.
Jiný význam tento požadavek nemá. Na druhé straně je podmínka aby |γ| ≥ 1 velmi důležitá.




                                  obr. 7.1: Inkluze gramatik a jazyků


7.3     Regulární gramatiky a jazyky
    V této kapitole ukážeme, že jazyky typu 3 nazývané regulární jazyky jsou právě jazyky
rozpoznatelné konečnými automaty.

      Pokud je L jazyk rozpoznatelný konečným automatem, pak je jazyk L typu 3.

   Nechť L = L(A ) pro nějaký konečný automat A = (Q, X, δ, q0 , F ) definujeme gramatikou
G = (Q, X, q0 , P ) takto:
             P = {q → aq ′ ; δ(q, a) = q ′ , q, q ′ ∈ Q, a ∈ X} ∪ {q → e; q ∈ F }       (7.7)
Z definice G je vidět, že pro libovolné a1 . . . an ∈ Σ+ a stav q ∈ Q je q0 ⇒ G∗ a1 . . . an q právě
když A ze stavu q0 přejde na základě a1 . . . an do q. Proto:
                                     ∗
    a1 . . . an ∈ L(A) ⇔ q0 ⇒ a1 . . . an q pro nějaké q ∈ F ⇔ q0 ⇒* a1 . . . an                (7.8)
                                    G
neboť q → e patří do P právě pro koncová q. Pro každé neprázdné slovo w je tedy w ∈ L(A ) ⇔ w ∈ L(G )

      Probereme ještě zvlášť případ prázdného slova
                      e ∈ L(A ) ⇔ q0 ∈ F ⇔ q0 → e ∈ P ⇔ e ∈ L(G )                       (7.9)
Úhrnem dostáváme, že L(G) = L(A)

                                                  86
```

[image/graph] Obr. 7.1: vnořené elipsy jazyky typu 0 ⊃ kontextové ⊃ bezkontextové ⊃ regulární; přiřazené prostředky obecná gramatika/Turingův stroj, kontextová gramatika/lineárně omezený automat, bezkontextová gramatika/zásobníkový automat, regulární gramatika/konečný automat.

### S15-P087

**Zdroj:** `Skripta.pdf` — strana 87/185.

```text
      Automat definovaný na obrázku 7.2 odpovídá této definované regulární gramatice:
                                             q0 → 0q0 |1q1 |e
                                             q1 → 0q0 |1q2
                                             q2 → 0q0 |1q2
 v níž q0 , q1 , q2 jsou neterminály, 0, 1 jsou terminály a q0 je počáteční symbol.

 7.3.1    Vytvoření ekvivalentní gramatiky typu 3




                                        obr. 7.2: Regulární automat



     V následujícím odstavci si dokážeme tvrzení že ke každému jazyku L typu 3 lze nalézt konečný
 automat rozpoznávající tento jazyk L a to za předpokladu, že ke každé gramatice typu 3 existuje s ní
 ekvivalentní gramatika typu 3, která má pouze pravidla tvaru:

      X → aY , X → Y neboX → e, kde X, Y jsou neterminály a a je terminál.

      Budiž G = (Π, Σ, S, P ) libovolná gramatika typu 3. Sestrojme gramatiku G ‘ = (Π, Σ, S, P ‘)
 , kde P ‘ bude splňovat tyto podmínky:

 I. bude obsahovat všechna pravidla typu
                                      X → aY , X → Y, X → e                                     (7.10)
    patřící do P
II. místo každého pravidla tvaru
                                 X → a1 ...an Y (n ≥ 2, a1, ...an ∈ Σ)                          (7.11)
    patřícího do P bude do P ‘ zahrnuta soustava pravidel
                                X → a1 Y2, Y2 → a2 Y3 , ..., Yn → an Y                          (7.12)
    kde Y2 , . . . , Yn jsou nově přidané neterminály nevyskytující se v žádných jiných pravidlech P
III. místo každého pravidla tvaru
                                 Z → b1 ...bm (m ≥ 1, b1 , ..., bm ∈ Σ)                         (7.13)
    patřícího do P bude do P‘ zahrnuta soustava pravidel.
                        Z → b1 Z1, Z1 → b2 Z2, ..., Zm−1 → bm Zm , Zm → e                       (7.14)

                                                    87
```

[image/graph] Obr. 7.2: regulární automat q0 (start/cíl, smyčka 0), q1 a q2; q0→q1 na 0, q1→q0 na 1, q1→q2 na 1, q2→q0 na 0, q2 smyčka 1. Nad grafem je gramatika.

### S15-P088

**Zdroj:** `Skripta.pdf` — strana 88/185.

```text
   kde P1 , . . . , Zm jsou opět nově přidané neterminály

Množina Π‘ bude tvořena všemi neterminály vyskytujícími se v pravidlech P ‘

     Nově vytvořená gramatika je zřejmě požadovaného tvaru a je s G ekvivalentní, neboť aplikací
každého pravidla G nepatřícího do G ‘ lze v G ‘ nahradit postupnou aplikací odpovídající soustavy
pravidel. Obráceně každé pravidlo G ‘ nepatřící do G je částí některé soustavy pravidel popsané v (2)
a (3). Protože nově přidané neterminály se nevyskytují mimo příslušnou soustavu, je nutné v každém
odvození terminálního slova podle G ‘ takovou soustavu aplikovat celou v několika na sebe navazujících
přepsáních. Aplikace celé soustavy pravidle je ovšem rovnocenná aplikaci odpovídajícího pravidla G
a lze ji v odvození podle G aplikací tohoto pravidla nahradit.

    Ke gramatice
                                         S → A|B,
                                         A → aaA|bba,                                          (7.15)
                                         B → bA|baB|e
se konstrukcí pomocí pravidel v předchozích odstavcích sestrojí ekvivalentní gramatika
                                          S → A|B,
                                          A → aA2 |bC1 ,
                                         A2 → aA,
                                         C1 → bC2 ,
                                                                                               (7.16)
                                         C2 → aC3 ,
                                         C3 → e,
                                         B → bA|bB2 |e
                                         B2 → aB,

7.3.2   Jazyky rozpoznatelné konečným automatem
    V následující části si dokážeme tvrzení že každý jazyk typu 3 je rozpoznatelný konečným
automatem.

    Nechť L = L(G ) pro nějakou gramatiku G typu 3. Můžeme předpokládat, že G = (N, Σ, S, P )
má pouze pravidla tvaru X → aY, X → Y nebo X → e . Sestrojíme zobecněný nedeterministický
konečný automat A = (Q, Σ, I, F ) rozpoznávající L(G ) . Tím bude důkaz uzavřen, protože lze
A převést na ekvivalentní konečný automat. Definujeme
                        Q = N, I = {S}, F = {Z; Z → e je pravidlo z P },
                δ(Z, a) = {Y ; Z → aY je v P } pro libovolná Z ∈ Q, a ∈ Σ,
                        δ(Z, a) = {Y ; Z → Y je v P } pro libovolná Z ∈ Q.
Potom zřejmě pro libovolné Z, Y ∈ Q, u ∈ Σ∗ platí, že S ⇒ G∗ uY , právě když

     (X, u) ⊢ A∗ Y . Jelikož pro libovolné w ∈ Σ⋆ platí, že S ⇒ G∗ w, právě když S ⇒ ∗ wY ⇒ w,
pro nějaké Y takové, že Y → e patří do P , je také S ⇒ ∗w ⇔ (S, w) ⊢ A∗ Y pro nějaké y ∈ F ,
tzn. S ⇒⋆ w, právě když w ∈ L(A)

    Tímto jsme ověřili, že L(A ) = L(G )

                                                 88
```

### S15-P089

**Zdroj:** `Skripta.pdf` — strana 89/185.

```text
    Ke gramatice G
                                        S → A|B,
                                        A → aaA|bba,                                          (7.17)
                                        B → bA|baB|e
sestrojíme ekvivalentní zobecněný nedeterministický konečný automat.

     Výchozí gramatika není ve tvaru, který předpokládá důkaz, že každý jazyk typu 3 je
rozpoznatelný konečným automatem. Do tohoto tvaru je nutno ji převést pomocí pravidel
definovaných v kapitole 7.3.1. Z takto získané gramatiky je pak podle popsané konstrukce možno
přejít k automatu znázorněném na obr. 7.3. Čtenář se může sám přesvědčit, že k tomuto automat lze
přejít přímo od gramatiky G .

     Všimněme si ještě, že stejnou generativní sílu jako regulární gramatiky mají i bezkontextové
gramatiky, u nichž se na pravé straně každého pravidla vyskytuje nejvýše jeden neterminál a to pouze
jako levý krajní symbol.




                                     obr. 7.3: Konečný automat



    Jazyk je generovaný levou lineární gramatikou, právě když je lineární.

    Tuto definici si zde ihned dokážeme:

    Budiž G = (N, Σ, S, P ) levá lineární gramatika. Definujme gramatiku G ‘ = (N, Σ, S, P ‘)
předpisem X → αR ∈ P ′ ⇔ X → α ∈ P . Potom G ‘ je zřejmě pravá lineární gramatika neboli
gramatika typu 3. Dále je vidět, že L(G ‘) = [L(G )]R .

     Tedy jazyk L je generovaný levou lineární gramatikou, právě když LR je typu 3, což je právě
tehdy, když L je regulární.

7.3.3   Příklad gramatiky

    Příklad gramatiky G = (N, Σ, S, P ) kde:

N = {S, A, B, C, D}

                                                89
```

[image/graph] Obr. 7.3: konečný automat vytvořený z gramatiky 7.17; start S, větve přes A a B, pomocné stavy pro vícesymbolové produkce, hrany a/b a konečné výstupní šipky.

### S15-P090

**Zdroj:** `Skripta.pdf` — strana 90/185.

```text
Σ = {a, b, c}
                                        P = {S → aSBC
                                             S → abC
                                           CB → CD
                                           BD → BC
                                            bB → bb
                                             C → c}


    Slovo abc získáme použitím těchto pravidel:


1. S → abC
2. C → c


Slovo aabbcc pak generujeme pravidly:


1. S → aSBC
2. S → abC       = aabCBC
3. CB → CD        = aabCDC
4. CD → BD        = aabBDC
5. BD → BC        = aabBCC
6. bB → bb       = aabbCC
7. C → c        = aabbcc


Jednotlivé terminály označíme jako primitiva:


    Pak je tato gramatika schopna generovat trojúhelníky abc:




                                    obr. 7.4: Primitiva terminálů




    Rovněž může generovat trojúhelníky dvakrát větší aabbcc :

                                                 90
```

[image/graph] Obr. 7.4: primitiva a = šipka doprava, b = šipka nahoru, c = šikmá šipka doleva dolů; slouží ke kreslení trojúhelníku.

### S15-P091

**Zdroj:** `Skripta.pdf` — strana 91/185.

```text
 obr. 7.5: Trojúhelník abc




obr. 7.6: Trojúhelník aabbcc




            91
```

[image/graph] Obr. 7.5: pravoúhlý trojúhelník abc se základnou a doprava, stranou b nahoru, c zpět po úhlopříčce. Obr. 7.6: dvojnásobný trojúhelník aabbcc, každá strana ze dvou odpovídajících primitiv.

### S15-P092

**Zdroj:** `Skripta.pdf` — strana 92/185.

```text
7.4     Příklady aplikace

     Regulární gramatiku lze použít k popisu tvaru chromozómů. Konečný automat ekvivalentní s
touto gramatiku lze použít k identifikaci chromozómu a případně k odhalení nestandardního tvaru
chromozómu a tím odhalením nežádoucí mutace. Pro popis chromozómu nám stačí definovat 5
primitiv a gramatiku pro příslušný typ chromozómu.

                                           Navržená primitiva:

                                           A - záporně orientovaný oblouk


                                           B - přímý úsek


                                           C - kladně orientovaný oblouk


                                           D - zářez


                                           E - široký, záporně orientovaný oblouk

      obr. 7.7: Navržená primitiva




         obr. 7.8: Příklad chromozomu 1                            obr. 7.9: Příklad chromozomu 2


7.4.1     Příklad gramatiky pro telocentrické chromozomy

      G = (S, A, B, C, a, b, c, e, S, P)

      S → aA | bS

      A → cB | bA

      B → aC | bB

      C → e | bC

                                                       92
```

[image/graph] Obr. 7.7: A záporně orientovaný oblouk, B přímý úsek, C kladně orientovaný oblouk, D zářez, E široký záporně orientovaný oblouk. Obr. 7.8: obrys chromozomu 1 složený z označených oblouků, úseků, zářezů, symetrický tvar. Obr. 7.9: chromozom 2 s širokým obloukem E vlevo a dvěma zaoblenými větvemi vpravo, označení primitiv A–C.

### S15-P093

**Zdroj:** `Skripta.pdf` — strana 93/185.

```text
          (a) Příklad babcbabe                   (b) Příklad acae                 (c) Příklad acbbabbe

                                 obr. 7.10: Příklady telocentrických chromozómů


7.4.2   Návrh syntaktického popisu
    Gramatiky lze rovněž využít pro popisy jednoduchých objektů.

    Ukázka návrhu syntaktického popisu objektu

    Návrh primitiv: (a, b, . . . , g) pro 8 směrů po 45° ,

    i, j – kladný a záporný oblouk

    Určení počátku a směru postupu popisu objektu

    Případné stanovení problematických míst




                                  (a)




                                  (b)                                     (c)

                  obr. 7.11: Syntaktický popis objektu. (a) objekt (b) detail (c) primitiva



    Příklad gramatiky pro uvedený popis:

                                                       93
```

[image/graph] Obr. 7.10: tři obrysy telocentrických chromozomů z úseků a oblouků, šipky orientace. Obr. 7.11: černý obrys stavby s horními zkosenými rohy a obloukovým průchodem, počátek a směr popisu, detail průchodu, osm směrů po 45° a kruhová primitiva i,j.

### S15-P094

**Zdroj:** `Skripta.pdf` — strana 94/185.

```text
                                 obr. 7.12: Objekt popsaný gramatikou




       Gramatika generující      Gramatika generující
          řetězec                    řetězce
                                   dfbcjbcag,
            dfbcajbcag              dfbcajcag,
                                       dfbcjcag


             S → dA                    S → dA
             A → fB                    A → fB
             B → bC                    B → bC
             C → cD                    C → cD
             D → aE                    C → cE
             E → jB                    D → aE
             e→g                       E → jB
                                       E → jC
                                       e→g




7.5    L-Systémy
      L-systémy, v minulosti též známé pod názvem Lindenmayerovy systémy, jsou skupinou fraktálů
definovaných ve své nejjednodušší podobě pomocí regulárních nebo bezkontextových přepisovacích
gramatik. Název této skupiny fraktálů, na jejichž výzkumu má největší podíl Aristid Lindenmayer
(1925–1989) a Przemyslaw Prusinkiewicz, pochází ze zkráceniny anglického sousloví LOGO-like
turtle. LOGO je velmi zajímavý programovací jazyk vycházející z funkcionálního programovacího
jazyka LISP. L-systém je přepisovací systém (gramatika), který se používá k modelování růstu rostlin,
simulaci přírodních struktur a vykreslování některých fraktálů, lze vytvářet i 3D objekty...

                                                 94
```

[image/graph] Obr. 7.12: obrys objektu s jednotlivými úseky označenými písmeny a,b,c,d,f,g a obloukovým průchodem j. Pod ním tabulka dvou variant gramatiky generující řetězce, pravidla zachycena textovou vrstvou.

### S15-P095

**Zdroj:** `Skripta.pdf` — strana 95/185.

```text
   obr. 7.13: Gosperova křivka




obr. 7.14: Sierpinského trojúhelník

                95
```

[image/graph] Obr. 7.13: Gosperova křivka, hustá jediná klikatá křivka vyplňující přibližně šestiúhelníkový fraktální tvar. Obr. 7.14: Sierpinského trojúhelník, velký rovnostranný trojúhelník s rekurzivně odebranými obrácenými středními trojúhelníky.

### S15-P096

**Zdroj:** `Skripta.pdf` — strana 96/185.

```text
                                      obr. 7.15: Kochova vločka



     Princip funkce L-systémů je v zásadě jednoduchý. Pomocí námi nadefinované gramatiky
vytvoříme program jehož výsledkem je řetězec příkazů. Následně pomocí jednoduchého parseru
řetězec příkazů přečteme a vygenerujeme obraz reprezentovaný posloupností X,Y souřadnic, které
můžeme snadno zobrazit například v Matlabu příkazem plot()

Pro zopakování: gramatika G = N, T, P, S je čtveřice:

N – množina neterminálů
T – množina terminálů
P – množina produkčních pravidel
S – počáteční symbol

Výsledek lze zpracovat konečným automatem

7.5.1   Příklad zápisu gramatiky
     Backusova-Naurova forma (BNF) je způsob zápisu bezkontextových gramatik používaných
pro popis formálních jazyků. BNF vytvořil John Backus pro popis syntaxe programovacího jazyka
ALGOL a zdokonalil ji Peter Naur. BNF používá dva typy pravidel: lexikální a syntaktická.

BNF je sadou odvozovacích pravidel tvaru:

<symbol> ::= <výraz se symboly>

                                                 96
```

[image/graph] Obr. 7.15: Kochova vločka, uzavřený přibližně šestiramenný obrys s rekurzivními trojúhelníkovými výstupky.

### S15-P097

**Zdroj:** `Skripta.pdf` — strana 97/185.

```text
kde symbol je neterminál a výraz se symboly sestává ze sekvence symbolů nebo sekvencí oddělených
svislou čárou „|“, která indikuje možnost výběru. Celek představuje možnou náhradu za symbol vlevo.
Symboly, které se na levé straně nikdy neobjeví, jsou terminály.

    Na jednoduchém příkladu si ukážeme definici pravidel pomocí BNF a následně její použití.
Nejprve je tedy třeba nadefinovat pravidla:
1. <expr> ::= <number>|<func>;
2. <func> ::= ’sin’,’(’,<expr>,’)’|’cos’,’(’,<expr>,’)’;
3. <number> ::= ’0’|’1’|’2’|’3’|’4’|’5’|’6’|’7’|’8’|’9’|’10’;
     Následují přepisy symbolů (neterminálů) využitím definovaných pravidel pro počáteční symbol
S =< expr >. Způsob přepisu terminálů se může různit dle podmínek a požadavků (vše v jedné
úrovni překladu, vždy poslední/první). Počáteční symbol přepíšeme pravidlem č. 1 na „<func>“, v
dalším kroku symbol „<func>“ přepíšeme pomocí pravidla č. 2 na „sin(<expr>)“, atd. V posledním
kroku přepíšeme „<number>“ pomocí pravidla č. 3 na vybrané číslo „5“. Tím je proces ukončen,
protože už nelze aplikovat žádné pravidlo.

< expr > · · · < f unc > . . . sin(< expr >) . . . sin(< f unc >) . . . sin(cos(< expr >)) . . .
sin(cos(< number >)) . . . sin(cos(5))

7.5.2       Aplikace gramatiky ke tvorbě Gosperovy křivky
     Tento příklad demonstruje využití gramatiky ke generování Gosperovy křivky. Složitost
Gosperovy křivky (podobně jako u ostatních L-systémů) je dán počtem iterací neboli aplikování
přepisovacích pravidel na řetězec představující Gosperovu křivku. Vygenerovaný řetězec je následně
použit v Matlab programu, který vygeneruje Gosperovu křivku do grafické podoby.

Definice gramatiky pro tvorbu Gosperovy křivky:
 • abeceda:
         ◦ L, R, +, −
 • pravidla:
         ◦ L → L + R + +R − L − −LL − R+
         ◦ R → −L + RR + +R + L − −L − R
 • počáteční řetězec:
         ◦ L
 • interpretace:
         ◦ L, R            kresli dopředu
         ◦ +               otoč v kladném směru o 60°
         ◦ −               otoč v záporném směru o 60°
    Přepisování funguje tak, že prochází znak po znaku v řetězci a pokud narazí na symbol, který lze
přepsat (neterminál), nahradí jej podle pravidel. 1
 • 1. iterace:
         ◦ L                                           vstupní symbol
   1
       při šesté iteraci má řetězec pro vygenerování křivky již 274513 znaků

                                                             97
```

### S15-P098

**Zdroj:** `Skripta.pdf` — strana 98/185.

```text
      ◦ →                                          přepis

      ◦ L + R + +R − L − −LL − R+                  řetězec po přepisu první iterace

• 2. iterace:

      ◦ L + R + +R − L − −LL − R+                  vstupní řetězec druhé iterace

      ◦ →                                          přepis

      ◦ L + R + +R − L − −LL − R + + − L + RR + +R + L − −L − R + + − L + RR + +R +
        L − −L − R − L + R + +R − L − −LL − R + − − L + R + +R − L − −LL − R + L +
        R + +R − L − −LL − R + − − L + RR + +R + L − −L − R+
        řetězec po přepisu druhé iterace

• 3. iterace:
  ..............




               (a) první iterace                 (b) druhá iterace                 (c) třetí iterace

                                   obr. 7.16: první tři iterace Gosperovy křivky




„Program“ vygenerovaný gramatikou:

L+R++R-L--LL-R++-L+RR++R+L--L-R++-L+RR++R+L--L-R-L+R++R-L--LL-R+--L+R++R-L--
LL-R+L+R++R-L--LL-R+--L+RR++R+L--L-R++-L+R++R-L--LL-R++-L+RR++R+L--L-R-L+RR
++R+L--L-R++-L+RR++R+L--L-R+L+R++R-L--LL-R+--L+R++R-L--LL-R+--L+RR++R+L--L-R
++-L+R++R-L--LL-R++-L+RR++R+L--L-R-L+RR++R+L--L-R++-L+RR++R+L--L-R+L+R++R-
L--LL-R+--L+R++R-L--LL-R+--L+RR++R+L--L-R-L+R++R-L--LL-R++-L+RR++R+L--L-R++-L
+RR++R+L--L-R-L+R++R-L--LL-R+--L+R++R-L--LL-R+L+R++R-L--LL-R+--L+RR++R+L--L-
R+--L+R++R-L--LL-R++-L+RR++R+L--L-R++-L+RR++R+L--L-R-L+R++R-L--LL-R+--L+R++
R-L--LL-R+L+R++R-L--LL-R+--L+RR++R+L--L-R+L+R++R-L--LL-R++-L+RR++R+L--L-R++-
L+RR++R+L--L-R-L+R++R-L--LL-R+--L+R++R-L--LL-R+L+R++R-L--LL-R+--L+RR++R+L--L
-R+--L+R++R-L--LL-R++-L+RR++R+L--L-R-L+RR++R+L--L-R++-L+RR++R+L--L-R+L+R++
R-L--LL-R+--L+R++R-L--LL-R+--L+RR++R+L--L-R+

     Parser vytvořený v Matlabu pak bere znak po znaku a pomocí pracovního vektoru počítá nové
souřadnice

                                                        98
```

[image/graph] Obr. 7.16: tři grafy postupných iterací Gosperovy křivky — jednoduchý lomený tvar, složitější klikatá křivka, hustý fraktál; nad obrázkem jsou přepisované řetězce.

### S15-P099

**Zdroj:** `Skripta.pdf` — strana 99/185.

```text
                 (a) posuny pracovního vektoru                      (b) druhá iterace

                                      obr. 7.17: vykreslování vektoru



      V Matlabu je nutno vytvořit hlavní program (main.m) a podpůrné funkce.

soubor main.m

 1   clear all; close all; clc;
 2
 3   % prepisovaci pravidla pro Gosperovu krivku
 4   rule1 = struct('source', 'L', 'replacement','L+R++R-L--LL-R+');
 5   rule2 = struct('source', 'R', 'replacement','-L+RR++R+L--L-R');
 6   % vygenerovani pozadovane iterace retezce
 7   program = generator('L', 6, {rule1, rule2});
 8
 9   % zpracovani parserem programu
10   [x, y] = parserGosper(program);
11   % vlastni vykresleni krivky
12   figure();
13   plot(x, y);
14   axis equal


soubor generator.m

• Funkce generator() zpracuje počáteční řetězec do určité hloubky (počet iterací) podle definovaných
přepisovacích pravidel

 1   function ret = generator(init, depth, rules)
 2     ret = init;
 3     for i = 1:depth
 4       newRet = '';
 5       for c = ret
 6         rep = findReplacement(c, rules);
 7         newRet = strcat(newRet, rep);
 8       end
 9       ret = newRet;
10     end
11   end


soubor findReplacement.m

                                                    99
```

[image/graph] Obr. 7.17: vlevo postupné posuny pracovního vektoru (lomená čára se šipkami), vpravo výsledná druhá iterace Gosperovy křivky na souřadnicových osách. Pod obrázkem výpisy main.m a generator.m.

### S15-P100

**Zdroj:** `Skripta.pdf` — strana 100/185.

```text
• Funkce findReplacement() najde v seznamu pravidel přepis pro daný znak

 1   function ret = findReplacement(char, rules)
 2     ret = char;
 3     for i = 1:length(rules)
 4       if char == rules{i}.source
 5         ret = rules{i}.replacement;
 6         return
 7       end
 8     end
 9   end




soubor parserGosper.m


• Funkce parserGosper zpracuje vygenerovaný „program“ 2

 1   function [x, y] = parserGosper(program)
 2     x = [0]; y = [0];
 3     len = 10; angle = 60 * pi / 180;
 4     v = [0, -len];
 5     for c = program
 6       if c == 'L' || c == 'R'
 7         x(end + 1) = x(end) + v(1);
 8         y(end + 1) = y(end) + v(2);
 9       end
10       if c == '+'; v = rotate2d(v, angle); end
11       if c == '-'; v = rotate2d(v, - angle); end
12     end
13   end




soubor rotate2d.m


• Funkce rotate2d otočí vektor o daný úhel (v radiánech)

 1   function ret = rotate2d(p, a)
 2       R = [ cos(a), -sin(a); sin(a), cos(a) ];
 3       ret = p * R';
 4   end




         Po spuštění programu (main.m) je zobrazena požadovaná Gosperova křivka. V našem případě 4.


     2
     Náš parser nepodporuje operace „push“ a „pop“ pro uložení pozice. Obvykle jsou v gramatice označené jako terminály
’[’ a ’]’. Parser je možné vylepšit aby byly vracené souřadnice rozdělené do více polí pro funkci plot.

                                                         100
```

[image/graph] Orámované výpisy findReplacement.m, parserGosper.m, rotate2d.m s čísly řádků, zachycené v textové vrstvě.

### S15-P101

**Zdroj:** `Skripta.pdf` — strana 101/185.

```text
iterace.




                               obr. 7.18: Výsledná Gosperova křivka



Samostatné úkoly

• Vytvořte parser „parserKoch.m“ pravidel pro generování Kochovy vločky:

      • abeceda:
           ◦ F, +, −
      • pravidla:
           ◦ F → F − F + +F − F
      • počáteční řetězec:
           ◦ F + +F + +F
      • interpretace:
           ◦ F           kresli dopředu
           ◦ +           otoč v kladném směru o 60°
           ◦ −           otoč v záporném směru o 60°

                                               101
```

[image/graph] Obr. 7.18: výsledná světle modrá hustá Gosperova křivka na osách, přibližně šestiúhelníková. Dole u úkolu Kochova vločka jako rekurzivní uzavřený obrys.

### S15-P102

**Zdroj:** `Skripta.pdf` — strana 102/185.

```text
• Vytvořte parser „parserSierpinski.m“ pravidel pro generování Sierpinského trojúhelníku:
     • abeceda:
          ◦ A, B, +, −
     • pravidla:
          ◦ A → B − A − BF
          ◦ B →A+B+A
     • počáteční řetězec:
          ◦ A
     • interpretace:
          ◦ A, B         kresli dopředu
          ◦ +            otoč v kladném směru o 60°
          ◦ −            otoč v záporném směru o 60°




                                               102
```

[image/graph] Sierpinského trojúhelník u samostatného úkolu: velký trojúhelník s hierarchií prázdných převrácených trojúhelníků. Pravidla a interpretace jsou v textu.

### S15-P103

**Zdroj:** `Skripta.pdf` — strana 103/185.

```text
8      Prostředky simulace

8.1     Základy Matlabu

Formát čísel:
Matlab má několik možných formátů zobrazování čísel. Pro všechny formáty napíšeme HELP
FORMAT.


Zde jsou nejpoužívanější:


FORMAT                       základní nastavení, stejné jako short
FORMAT SHORT                 číslo s pěti místy za desetinou čárkou
FORMAT LONG                  číslo s patnácti místy za desetinou čárkou
FORMAT SHORT E               číslo s pohyblivou des. čárkou a exponentem, 5 míst za des. čárkou
FORMAT LONG E                číslo s pohyblivou des. čárkou a exponentem, 15 místy za des. čárkou


    Pro případ, že se nám příkaz, který chceme zadat, nevejde na řádek, můžeme ho zapsat na dva
řádky, přičemž za část příkazu na prvním řádku napíšeme tři tečky, stiskneme ENTER a na další řádek
dopíšeme zbytek příkazu.


      Příklad:


x = [1 5 6 7 1 3 ...
5 1 6]


Dvojtečka:
Vytvoření dlouhých polí lze usnadnit použitím dvojtečky „:“. Standardní přírůstek je 1. Pokud chceme
jiný přírůstek napíšeme X = 0.1 : 0.15 : 1.5, což znamená od 0.1 do 1.5 s přírůstkem 0.15.


      Příklad:


X(1 : 1 : 5) = 0;
X(6 : 1 : 15) = 1;
X(16 : 1 : 25) = 2;
Z = (0.1 : 0.1 : 2);      pro klesání si vytvoříme rostoucí posloupnost čísel
X(26 : 1 : 45) = (2 − Z); posloupnost odečteme od maxima.
STEM(X)                   pro vykreslení posloupnosti X použijeme příkaz STEM


      Výsledek:

                                                103
```

### S15-P104

**Zdroj:** `Skripta.pdf` — strana 104/185.

```text
                             obr. 8.1: Matlab graf, vykreslení posloupnosti



Středník:
Středník ";" použitý za příkazem způsobí, že se potlačí výpis hodnot.

Čárka:
Na jeden řádek můžeme umístit více příkazů. Musí být však odděleny čárkou, popřípadě středníkem.
Středník nám potlačí výpis, zatímco čárka ne.

Proměnné a matice:
Každá proměnná v Matlabu je brána jako matice, přestože má rozměr 1x1. Dimenzování ani
deklarování typu se v Matlabu nepoužívá, protože Matlab to dělá automaticky. Index v Matlabu u
matic začíná vždy od jedničky, ne od nuly. Jednotlivé prvky se zapisují řádkovým a sloupcovým
indexem. Např. A(1, 2) je prvek na prvním řádku a ve druhém sloupci.

Dvojtečka:
Je také používána pro označení celého rozsahu hodnot. Proto když napíšeme A(2, :) Matlab vypíše
celý druhý řádek.

Komplexní čísla:
Proměnné v Matlabu nemusí být pouze reálné, ale mohou být také komplexní. Pro imaginární část
se používají symboly i a j. Zadávají se pak ve formátu např.: c = 2 + 6i. Vypsání jednotlivých
částí takovéhoto čísla se provádí: C_re = real(c), C_im = imag(c) Pro absolutní hodnotu a úhel
použijeme příkazy: C_abs = abs(c), C_uhel_rad = angle(c)

Pozn.: Úhel je udáván v radiánech. Pro převod z radiánů na stupně je možno použít tento výpočet
C_uhel_deg = C_uhel_rad ∗ 180/pi.

Zaokrouhlování čísel:

                                                 104
```

[image/graph] Obr. 8.1: MATLAB Figure No. 1, diskrétní stem graf; zhruba první hodnoty 0, následující plošina 1, pak plošina 2 a lineární pokles k 0 u x≈45. Osy x 0–45, y 0–2.

### S15-P105

**Zdroj:** `Skripta.pdf` — strana 105/185.

```text
ROUND(X)         zaokrouhlí X směrem k nejbližšímu celému číslu (klasické zaokrouhlování)
FIX(X)           odřízne desetinnou část
FLOOR(X)         „zaokrouhlí“ X směrem k nižšímu celému číslu
CEIL(X)          „zaokrouhlí“ X směrem k vyššímu celému číslu

Zjištění Minima a Maxima sloupce:
Příkazy MIN(X), MAX(X) vrací hodnotu minima resp. maxima z každého sloupce matice X

8.1.1       Základní příkazy MATLABu

close name       uzavře námi požadovanou aktivní „figure“ - graf
close all        uzavře všechna okna kromě „MATLAB Editor/Debugger“
dir              vypíše obsah aktuálního adresáře – obdobně jako DOS
path             vypíše všechny přístupné adresáře
what             vypíše jednotlivé soubory Matlabu podle typu (resp. přípony) z aktuálního adresáře
                 M-files in the current directory D : \P rojekt
                 MAT-files in the current directory D : \P rojekt
                 MDL-files in the current directory D : \P rojekt
type             vypíše obsah souboru s příponou M, bez otevření MATLAB Editor /Debugger
who              vypíše na obrazovky veškeré proměnné, které jsou momentálně zadány do Matlabu
whos             stejný výpis jako who, jen s tím rozdílem, že Matlab vypíše nejen názvy
                 proměnných, ale také jejich velikost (Size), počet bytů alokovaných pro dané
                 pole dané proměnné (Bytes) a jejich typ (Class)
workspace        otevře Workspace Browser, který podává stejné informace jako whos. Rozdíl je v
                 tom, že umožňuje jednotlivé proměnné jednoduše vymazat, nebo si tyto proměnné
                 otevřít v MATLAB Editor/Debuggeru, který zobrazí jejich hodnoty a kde můžeme
                 tyto hodnoty velmi jednoduše přepisovat a měnit samotnou velikost proměnné
                 (prodloužit, zkrátit, přidat sloupce,...). Pokud v Workspace Browseru dvakrát
                 klikneme pomalu na nějakou proměnnou, můžeme změnit také její název.
edit             tento příkaz nám otevře MATLAB Editor /Debugger
edit name        nám otevře MATLAB Editor /Debugger se zadaným souborem
                 Pokud chceme smazat nějakou proměnou nebo pokud chceme smazat všechny
                 proměnné, použijeme příkaz CLEAR
clear name       smaže proměnnou, kde name představuje název proměnné
clear all        smaže všechny proměnné
clc              vymaže obrazovku v Matlabu (Clear Command Window)
clf              pokud máme otevřený nějaký graf a chceme ho vymazat, použijeme příkazu clf
                 (Clear current figure window) vymaže aktuální „figuru“

                                               105
```

### S15-P106

**Zdroj:** `Skripta.pdf` — strana 106/185.

```text
echo on/off        Pokud nechceme vypisovat při spouštění M-souboru, co který řádek provádí,
                   napíšeme na konec středník. Pokud později chceme vypisovat veškeré řádky včetně
                   jejich příkazů, použijeme příkaz echo on. Tento příkaz začne vypisovat nejen řádky
                   se středníkem na konci, ale také informační řádky (před ty se na začátek řádku dává
                   znak %). Pro vypnutí tohoto zobrazování máme funkci echo off
size               tento příkaz nám slouží ke zjištění velikosti matice, kde první číslo z výsledku
                   znamená počet řádků a druhé číslo počet sloupců
length             příkaz LENGTH nám vrací délku proměnné a to délku která je „větší“, což
                   znamená, že pokud máme matici M × N , kde M > N , tak nám vrací hodnotu M .
                   Jinak se dá říci, že příkaz LENGTH nám vrací „větší“ hodnotu z příkazu SIZE
input              při programování v M-souborech se používá INPUT pro načtení proměnné z
                   klávesnice.
                   použití: A = input(′ zdenapishodnotupromenneA :′ )

disp               při programování v M-souborech se tento příkaz používá, pokud chceme vypsat
                   nějakou hlášku uživateli na obrazovku
                   použití: disp(‘Toto je text, ktery vam chci sdelit.’)

pause (n)          příkaz pro pozdržení dalších výpočtů, kde n představuje čas v sekundách, na který
                   se výpočet zastaví. Pokud napíšeme PAUSE – bez udání času, Matlab bude čekat
                   na stisk libovolné klávesy

8.1.2     Zadání aktuálních cest

     Pro práci se soubory je nutno se naučit používat nastavování cest. K tomu nám slouží buďto
zadání cesty stejně jako v DOSu (příkaz CD), nebo můžeme použít v menu Matlabu „File“ - „Set
Path. . . “, kde se můžeme podívat jak na aktuální adresář, tak na všechny adresáře, do kterých máme
přímý přístup. Do tohoto seznamu si můžeme přidat také svoje cesty (ikona Add to path). Current
Directory nám ukazuje aktuální adresář, jenž můžeme změnit pomocí ikony Browse. . . Pro vypsání
aktuální cesty přímo z Matlabu použijeme funkci PWD.

8.1.3     Uložení souboru

       Pro uložení souboru nám slouží funkce save ve tvarech:

save                                      Při použití tohoto výrazu nám Matlab uloží veškeré
                                          proměnné, které jsme použili od chvíle, kdy jsme naposled
                                          použili příkaz CLEAR ALL do souboru „matlab.mat“ v
                                          aktuálním adresáři.
save filename                             dtto bod „save“ jen s tím rozdílem, že proměnné uloží do
                                          námi zvoleného souboru v aktuálním adresáři.
save filename variables                   Uloží do námi zvoleného souboru v aktuálním adresáři
                                          zvolené proměnné (ty musí být ovšem definovány).
save filename options                     dtto bod „save filename“ pouze můžeme zvolit, v jakém
                                          tvaru se bude soubor ukládat
save filename variables options           dtto bod „save filename variables“ pouze můžeme zvolit, v
                                          jakém tvaru se bude soubor ukládat

                                                 106
```

### S15-P107

**Zdroj:** `Skripta.pdf` — strana 107/185.

```text
V případě „save, save filename, save filename variables“ se bude soubor ukládat ve tvaru –mat

options:

-ascii                            uloží v 8-číselném ASCII formátu
-ascii –double                    uloží v 16-číselném ASCII formátu
-ascii –tabs                      uloží v 8-číselném ASCII formátu, tabelátorem oddělené
-ascii -double –tabs              uloží v 16-číselném ASCII formátu, tabelátorem oddělené
-V4                               uloží ve formátu Matlabu verze 4.0
-append                           uloží na konec souboru (pouze pro soubory typu –mat)

     Příklad:
c = [0 0 0 0 1 5 6 7 4 1 6 5 4 6 9 7 1 3 2 5 4 6 8 4 4 6 5 6 7 5 6 9 1 3 5];
d = [0; 0; 0; 0; 1; 5; 6; 7; 4; 1; 6; 5; 4; 6; 9; 7; 1; 3; 2; 5; 4; 6; 8; 4; 4; 6; 5; 6; 7; 5; 6; 9; 1; 3; 5];
e = [0 0; 0 0; 1 5; 6 7; 4 1; 6 4; 6 9; 5 7; 1 3; 2 5; 4 6];

save promenne.mat c d
save promenne.mat e –append
save promenne.txt c d e –ascii –tabs                                pozor - takto uložený soubor nepůjde již v
                                                                    Matlabu otevřít
save promenne.txt c d e –ascii –tabs –double                        pozor - takto uložený soubor nepůjde již v
                                                                    Matlabu otevřít

8.1.4      Otevření souboru
Pro otevření souboru nám slouží funkce load ve tvarech:

1) load
2) load filename
3) load (’filename’)
4) load filename -ascii
5) load filename –mat

1) Při použití tohoto výrazu Matlab otevře soubor „matlab.mat“ v aktuálním adresáři, pokud existuje.
2) Matlab nám otevře zadaný soubor za předpokladu, že byl vytvořen a uložen z Matlabu, s příponou
   *.mat
3) Řeší nám tentýž problém, pouze se zde dá zadat kompletní cesta k souboru, opět se musí jednat o
   soubor vytvořený v Matlabu, s příponou *.mat
4) Otevře soubor typu ascii. Pokud již máme zadán soubor pouze s vytvořenými čísly, musíme tento
   soubor otevřít ve tvaru ASCII. To znamená, že tento soubor nebude vytvářen v Matlabu. Název
   proměnné, do které se nám soubor otevře, je shodný s názvem souboru.
5) Otevře soubor typu .mat, což označuje soubory vytvořené a uložené v Matlabu.

     Příklad:

                                                        107
```

### S15-P108

**Zdroj:** `Skripta.pdf` — strana 108/185.

```text
load promene mat

    nebo

load ('d:\Work\Mat0lab\promene.mat')

8.1.5   Operace s maticemi
Některé důležité matice v MATLABu:

Z = zeros(5, 3)              je matice 5x3, kde všechny prvky jsou rovny nule
O = ones(3, 3)               je matice 3x3, kde všechny prvky jsou rovny jedné
E = eye(3)                   je jednotková matice 3x3

Operace s maticemi jsou v Matlabu dobře propracovány, ale při jejich používání může vzniknout
řada chyb, a proto je třeba při jejich používání dávat velký pozor! Pro lepší pochopení si vysvětlíme
jejich použití na dvou maticích A a B.
A = [12; 56]
B = [34; 21]

Transpozice matice:
Pro transpozici se používá znak apostrofu (’). Pozn.: U matic s komplexními čísly použití symbolu ’
vytvoří matici transponovanou s prvky komplexně

    Příklad:

C = [2 + i − 1 + 5i; 64 + 3i]
D = C′                             povšimněte si znamének u imaginární části

Pokud bychom chtěli provést pouze transpozici bez sdružení, musíme použít symbol .’ (tečka apostrof)

Sčítání a odčítání:
Tyto operace jsou vykonávány běžným způsobem, tzn. prvek po prvku. Př: A + B
Pokud chceme ke každému prvku matice přičíst (resp. odečíst) stejné číslo, můžeme tuto operaci
zapsat takto:
A+6
Podmínkou sčítání a odčítání matic je, že matice musí mít stejný rozměr, jinak Matlab hlásí chybu.

Násobení:
Operace A. ∗ B (tečka hvězdička) představuje násobení příslušných prvků matic. Matice A, B musí
mít stejný rozměr, nebo jedna z nich musí být skalár.

Skutečný maticový součin se zapíše jako A ∗ B, ovšem musí platit, že počet sloupců matice A musí
souhlasit s počtem řádků matice B.

Dělení:
Dělení jednotlivých prvků matic se označuje A./B (tečka lomítko)
Operace A/B není již tak úplně zřejmá na pochopení. Navíc existuje tzv. levé dělení (\) a pravé dělení
(/).

                                                 108
```

### S15-P109

**Zdroj:** `Skripta.pdf` — strana 109/185.

```text
Levé dělení A\B. Jestliže A je čtvercová matice, je A\B ve výsledku totéž jako inv(A) ∗ B.
Pravé dělení A/B = B ∗ inv(A)

Exponenciální operace:
Opět existuje prvková (.∧ ) a maticová (∧ ). Dále máme možnost použít funkce SQRT a EXP, které
pracují běžným způsobem s prvky matic.

8.2     Simulink
     To start Simulink, you must first start MATLAB. Consult your MATLAB documentation for more
information. You can then start Simulink in two ways:

• Click on the Simulink icon on the MATLAB toolbar.
• Enter the simulink command at the MATLAB prompt.

On Microsoft Windows platforms, starting Simulink displays the Simulink Library Browser.




                                   obr. 8.2: Simulink library browser


      The Library Browser displays a tree-structured view of the Simulink block libraries installed on

                                                 109
```

[image/graph] Obr. 8.2: starší Simulink Library Browser; vlevo strom knihoven Continuous, Discrete, Functions & Tables, Math, Nonlinear, Signals & Systems, Sinks, Sources, Subsystems; vpravo odpovídající ikony, vybrána Continuous.

### S15-P110

**Zdroj:** `Skripta.pdf` — strana 110/185.

```text
your system. You can build models by copying blocks from the Library Browser into a model window
(this procedure is described later in this chapter).

      On UNIX platforms, starting Simulink displays the Simulink block library window.




                                       obr. 8.3: Simulink Library



    The Simulink library window displays icons representing the block libraries that come with
Simulink. You can create models by copying blocks from the library into a model window.

     On Windows, you can display the Simulink library window by right-clicking the Simulink node
in the Library Browser window.

8.2.1    Creating a New Model
     To create a new model, click the New button on the Library Browser’s toolbar (Windows only)
or choose New from the library window’s File menu and select Model. You can move the window as
you do other windows.

8.2.2    Editing an Existing Model
      To edit an existing model diagram, either:

 • Click the Open button on the Library Browser’s toolbar (Windows only) or select Open from the
   Simulink library window’s File menu and then choose or enter the model filename for the model
   to edit.
 • Enter the name of the model (without the .mdl extension) in the MATLAB command window. The
   model must be in the current directory or on the path.

8.2.3    Entering Simulink Commands
      You run Simulink and work with your model by entering commands. You can enter commands
by:

 • Selecting items from the Simulink menu bar
 • Selecting items from a context-sensitive Simulink menu (Windows only)
 • Clicking buttons on the Simulink toolbar (Windows only)
 • Entering commands in the MATLAB command window

                                                   110
```

[image/graph] Obr. 8.3: okno Simulink Library na UNIX, řada ikon knihoven, menu File/Edit/View/Simulation/Format/Tools, tlačítka pomoc a demo.

### S15-P111

**Zdroj:** `Skripta.pdf` — strana 111/185.

```text
     Using the Simulink Menu Bar to Enter Commands
The Simulink menu bar appears near the top of each model window. The menu commands apply to
the contents of that window.

     Using Context-Sensitive Menus to Enter Commands
Simulink displays a context-sensitive menu when you click the right mouse button over a model or
block library window. The contents of the menu depend on whether a block is selected. If a block is
selected, the menu displays commands that apply only to the selected block. If no block is selected,
the menu displays commands that apply to a model or library as a whole.

   Using the Simulink Toolbar to Enter Commands
Model windows in the Windows version of Simulink optionally display a toolbar beneath the Simulink
menu bar. To display the toolbar, check the Toolbar option on the Simulink View menu.




                                      obr. 8.4: Simulink toolbar



     The toolbar contains buttons corresponding to frequently used Simulink commands, such as those
for opening, running, and closing models. You can Toolbar run such commands by clicking on the
corresponding button. For example, to open a Simulink model, click on the button containing the open
folder icon. You can determine which command a button executes by moving the mouse pointer over
the button. A small window appears containing text that describes the button. The window is called a
tooltip. Each button on the toolbar displays a tooltip when the mouse pointer hovers over it. You can
hide the toolbar by unchecking the Toolbar option on the Simulink View menu.

   Using the MATLAB Window to Enter Commands
When you run a simulation and analyze its results, you can enter MATLAB commands in the
MATLAB command window.

    Undoing a Command
You can cancel the effects of up to 101 consecutive operations by choosing Undo from the Edit menu.
You can undo these operations:

                                                111
```

[image/graph] Obr. 8.4: prázdné modelové okno untitled; červená šipka Toolbar směřuje k horní liště pod menu s ikonami vytvoření/otevření/uložení modelu, spuštění a dalších operací.

### S15-P112

**Zdroj:** `Skripta.pdf` — strana 112/185.

```text
 • Adding, deleting, or moving a block
 • Adding, deleting, or moving a line
 • Adding, deleting, or moving a model annotation
 • Editing a block name
 • Creating a subsystem

You can reverse the effects of an Undo command by choosing Redo from the Edit menu.

8.2.4    Simulink Windows
     Simulink uses separate windows to display a block library browser, a block library, a model, and
graphical (scope) simulation output. These windows are not MATLAB figure windows and cannot
be manipulated using Handle Graphics® commands. Simulink windows are sized to accommodate
the most common screen resolutions available. If you have a monitor with exceptionally high or low
resolution, you may find the window sizes too small or too large. If this is the case, resize the window
and save the model to preserve the new window dimensions.

    Status Bar
The Windows version of Simulink displays a status bar at the bottom of each model and library window.




                                      obr. 8.5: Simulink status bar


     When a simulation is running, the status bar displays the status of the simulation, including the
current simulation time and the name of the current solver. You can display or hide the status bar by
checking or unchecking the Status Bar option on the Simulink View menu.

    Zooming Block Diagrams
Simulink allows you to enlarge or shrink the view of the block diagram in the current Simulink window.
To zoom a view:

 • Select Zoom In from the View menu (or type r) to enlarge the view.

                                                  112
```

[image/graph] Obr. 8.5: stejné prázdné okno, šipka Status bar ukazuje spodní řádek se stavem, měřítkem a informací o simulaci.

### S15-P113

**Zdroj:** `Skripta.pdf` — strana 113/185.

```text
 • Select Zoom Out from the View menu (or type v) to shrink the view.
 • Select Fit System to View from the View menu (or press the space bar) to fit the diagram to the
   view.
 • Select Normal from the View menu to view the diagram at actual size.

By default, Simulink fits a block diagram to view when you open the diagram either in the model
browser’s content pane or in a separate window. If you change a diagram’s zoom setting, Simulink
saves the setting when you close the diagram and restores the setting the next time you open the
diagram.

8.2.5    Selecting Objects

     Many model building actions, such as copying a block or deleting a line, require that you first
select one or more blocks and lines (objects).

     Selecting One Object
To select an object, click on it. Small black square “handles” appear at the corners of a selected block
and near the end points of a selected line. For example, the figure below shows a selected Sine Wave
block and a selected line.




                                      obr. 8.6: Simulink sine wave



When you select an object by clicking on it, any other selected objects become deselected.

     Selecting More than One Object
You can select more than one object either by selecting objects one at a time, by selecting objects
located near each other using a bounding box, or by selecting the entire model.

     Selecting Multiple Objects One at a Time
To select more than one object by selecting each object individually, hold down the Shift key and click
on each object to be selected. To deselect a selected object, click on the object again while holding
down the Shift key.

    Selecting Multiple Objects Using a Bounding Box
An easy way to select more than one object in the same area of the window is to draw a bounding box
around the objects:

1) Define the starting corner of a bounding box by positioning the pointer at one corner of the box,
   then pressing and holding down the mouse button. Notice the shape of the cursor.

                                                  113
```

[image/graph] Obr. 8.6: vybraný blok Sine Wave má úchyty v rozích, vedle je vybraný spojovací segment s úchyty na koncích a šipkou směru.

### S15-P114

**Zdroj:** `Skripta.pdf` — strana 114/185.

```text
                                 obr. 8.7: Simulink sine wave Scope 1

2) Drag the pointer to the opposite corner of the box. A dotted rectangle encloses the selected blocks
   and lines.




                                 obr. 8.8: Simulink sine wave Scope 2

3) Release the mouse button. All blocks and lines at least partially enclosed by the bounding box are
   selected.




                                 obr. 8.9: Simulink sine wave Scope 3


     Selecting the Entire Model
To select all objects in the active window, choose Select All from the Edit menu. You cannot create a
subsystem by selecting blocks and lines in this way.

8.2.6    Blocks
    Blocks are the elements from which Simulink models are built. You can model virtually any
dynamic system by creating and interconnecting blocks in appropriate ways. This section discusses

                                                 114
```

[image/graph] Obr. 8.7–8.9: Sine Wave → Scope. Nejprve křížový kurzor v rohu oblasti, pak obdélníkový výběr kolem obou bloků a spoje, po uvolnění myši mají vybrané objekty úchyty.

### S15-P115

**Zdroj:** `Skripta.pdf` — strana 115/185.

```text
how to use blocks to build models of dynamic systems.

     Block Data Tips
On Microsoft Windows, Simulink displays information about a block in a pop-up window when you
allow the pointer to hover over the block in the diagram view. To disable this feature or control what
information a data tip includes, select Block data tips options from the Simulink View menu.

     Virtual Blocks
When creating models, you need to be aware that Simulink blocks fall into two basic categories:
nonvirtual and virtual blocks. Nonvirtual blocks play an active role in the simulation of a system.
If you add or remove a nonvirtual block, you change the model’s behavior. Virtual blocks, by contrast,
play no active role in the simulation; they help organize a model graphically. Some Simulink blocks
are virtual in some circumstances and nonvirtual in others. Such blocks are called conditionally virtual
blocks. The following table lists Simulink virtual and conditionally virtual blocks.

                         Tabulka č. 16: Virtual and Conditionally Virtual Blocks

   Block Name             Condition Under Which Block Will Be Virtual
   Bus Selector           Always virtual.
   Data Store Memory      Always virtual.
   Demux                  Always virtual.
   Enable Port            Always virtual.
   From                   Always virtual.
   Goto                   Always virtual.
   Goto Tag Visibility    Always virtual.
   Ground                 Always virtual.
   Inport                 Virtual unless the block resides in a conditionally executed subsystem
                          and has a direct connection to an outport block.
   Mux                    Always virtual.
   Outport                Virtual when the block resides within any subsystem block (conditional
                          or not), and does not reside in the root (top-level) Simulink window.
   Selector               Virtual except in matrix mode.
   Subsystem              Virtual except if the block is conditionally executed and/or the block’s
                          Treat as Atomic Unit option is selected.
   Terminator             Always virtual.
   Trigger Port           Virtual when the outport port is not present.

    Copying and Moving Blocks from One Window to Another
As you build your model, you often copy blocks from Simulink block libraries or other libraries or
models into your model window. To do this, follow these steps:

1) Open the appropriate block library or model window.
2) Drag the block to copy into the target model window. To drag a block, position the cursor over the
   block icon, then press and hold down the mouse button. Move the cursor into the target window,
   then release the mouse button.

You can also drag blocks from the Simulink Library Browser into a model window.

     Simulink hides the names of Sum, Mux, Demux, Bus Creator, and Bus Selector blocks when you

                                                  115
```

[image/graph] Tabulka 16: Virtual and Conditionally Virtual Blocks, dvousloupcová tabulka názvů bloků a podmínek virtuality; text je ve vrstvě PDF.

### S15-P116

**Zdroj:** `Skripta.pdf` — strana 116/185.

```text
copy them from the Simulink block library to a model. This is done to avoid unnecessarily cluttering
the model diagram. (The shapes of these blocks clearly indicate their respective functions.)

You can also copy blocks by using the Copy and Paste commands from the Edit menu:

1) Select the block you want to copy.
2) Choose Copy from the Edit menu.
3) Make the target model window the active window.
4) Choose Paste from the Edit menu.

     Simulink assigns a name to each copied block. If it is the first block of its type in the model, its
name is the same as its name in the source window. For example, if you copy the Gain block from
the Math library into your model window, the name of the new block is Gain. If your model already
contains a block named Gain, Simulink adds a sequence number to the block name (for example,
Gain1, Gain2). You can rename blocks.

     When you copy a block, the new block inherits all the original block’s parameter values.

     Simulink uses an invisible five-pixel grid to simplify the alignment of blocks. All blocks within
a model snap to a line on the grid. You can move a block slightly up, down, left, or right by selecting
the block and pressing the arrow keys.

    You can display the grid in the model window by typing the following command in the MATLAB
window.

     set_param(′ < modelname >′ ,′ showgrid′ ,′ on′ )

To change the grid spacing, type

     set_param(′ < modelname >′ ,′ gridspacing′ , < numberofpixels >)

For example, to change the grid spacing to 20 pixels, type

     set_param(′ < modelname >′ ,′ gridspacing′ , 20)

   For either of the above commands, you can also select the model, and then type gcs instead of
<model name>.

     You can copy or move blocks to compatible applications (such as word processing programs)
using the Copy, Cut, and Paste commands. These commands copy only the graphic representation
of the blocks, not their parameters.

    Moving blocks from one window to another is similar to copying blocks, except that you hold
down the Shift key while you select the blocks.

     You can use the Undo command from the Edit menu to remove an added block.

    Moving Blocks in a Model
To move a single block from one place to another in a model window, drag the block to a new location.
Simulink automatically repositions lines connected to the moved block.

                                                  116
```

### S15-P117

**Zdroj:** `Skripta.pdf` — strana 117/185.

```text
To move more than one block, including connecting lines:



1) Select the blocks and lines. If you need information about how to select more than one block.
2) Drag the objects to their new location and release the mouse button.



      Copying Blocks in a Model
You can copy blocks in a model as follows. While holding down the Ctrl key, select the block with
the left mouse button, then drag it to a new location. You can also do this by dragging the block using
the right mouse button. Duplicated blocks have the same parameter values as the original blocks.
Sequence numbers are added to the new block names.


      Block Parameters
All Simulink blocks have a common set of parameters, called block properties, that you can set
properties. In addition, many blocks have one or more block-specific parameters that you can set. By
setting these parameters, you can customize the behavior of the block to meet the specific requirements
of your model.


     Setting Block-Specific Parameters
Every block that has block-specific parameters has a dialog box that you can use to view and set the
parameters. You can display this dialog by selecting the block in the model window and choosing
BLOCK Parameters from the model window’s Edit menu or from the model window’s context
(right-click) menu, where BLOCK is the name of the block you selected, e.g., Constant Parameters.
You can also display a block’s parameter dialog box by double-clicking its icon in the model or library
window.


     This holds true for all blocks with parameter dialog boxes except for the Subsystem block. You
must use the model window’s Edit menu or context menu to display a Subsystem block’s parameter
dialog.


     For information on the parameter dialog of a specific block you can set any block parameter, using
the Simulink set_param command.


     You can use any MATLAB constant, variable, or expression that evaluates to an acceptable result
when specifying the value of a parameter in a block parameter dialog or a set_param command. You
can also use variables or expressions that evaluate to Simulink data objects as parameters


     Block Properties Dialog Box
This dialog box lets you set a block’s properties. To display this dialog, select the block in the model
window and then select BLOCK Properties from the Edit menu, where BLOCK is the name of the
block you selected, e.g., Constant.

                                                  117
```

### S15-P118

**Zdroj:** `Skripta.pdf` — strana 118/185.

```text
                                   obr. 8.10: Simulink block properties



The dialog box contains the following fields.

     Description
Brief description of the block’s purpose.

    Priority
Execution priority of this block relative to other blocks in the model.

    Tag
A general text field that is saved with the block.

   Open function
MATLAB (M-) function to be called when a user opens this block.

     Attributes format string
Current value of the block’s AttributesFormatString parameter. This parameter specifies which
parameters to display beneath a block’s icon. Appendix describes the parameters that a block can
have. You can use the AttributesFormatString parameter to display the values of specified parameters
beneath the block’s icon.

                                                     118
```

[image/graph] Obr. 8.10: dialog Block Properties: Integrator, horní Info, pole Description, Priority, Tag, Open function, Attributes format string a tlačítka OK, Cancel, Help, Apply. Text vysvětluje význam polí.

### S15-P119

**Zdroj:** `Skripta.pdf` — strana 119/185.

```text
     The attributes format string can be any text string that has embedded parameter names. An
embedded parameter name is a parameter name preceded by %<and followed by>, for example,
%<priority>. Simulink displays the attributes format string beneath the block’s icon, replacing each
parameter name with the corresponding parameter value. You can use line-feed characters (\n) to
display each parameter on a separate line. For example, specifying the attributes format string



     pri = % < priority > \ngain = % < Gain >



for a Gain block displays




                                        obr. 8.11: Simulink gain




    If a parameter’s value is not a string or an integer, Simulink displays N/S (not supported) for the
parameter’s value. If the parameter name is invalid, Simulink displays „???“ as the parameter value.



     Deleting Blocks
To delete one or more blocks, select the blocks to be deleted and press the Delete or Backspace key.
You can also choose Clear or Cut from the Edit menu. The Cut command writes the blocks into the
clipboard, which enables you to paste them into a model. Using the Delete or Backspace key or the
Clear command does not enable you to paste the block later. You can use the Undo command from
the Edit menu to replace a deleted block.



     Displaying Block Execution Order
To display the execution order of blocks during simulation, select Execution order from the Simulink
Format menu. Selecting this option causes Simulink to display a number in the top right corner of
each block in a block diagram.

                                                 119
```

[image/graph] Obr. 8.11: trojúhelníkový blok Gain s hodnotou 1, pod ním popis Gain, pri=10, gain=1 (zobrazení formátovaných atributů).

### S15-P120

**Zdroj:** `Skripta.pdf` — strana 120/185.

```text
                                obr. 8.12: Simulink van der Pol Equation



     The number indicates the execution order of the block relative to other blocks in the diagram. For
example, 1 indicates that the block is the first block executed on every time step, 2 indicates that the
block is the second block executed on every time step, and so on.

     Using Drop Shadows
You can add a drop shadow to a block by selecting the block, then choosing Show Drop Shadow from
the Format menu. When you select a block with a drop shadow, the menu item changes to Hide Drop
Shadow. The figure below shows a Subsystem block with a drop shadow.




                                    obr. 8.13: Simulink drop shadow



     Specifying Block Diagram Colors
Simulink allows you to specify the foreground and background colors of any block or annotation in a
diagram, as well as the diagram’s background color. To set the background color of a block diagram,
select Screen color from the Simulink Format menu. To set the background color of a block or
annotation or group of such items, first select the item or items. Then select Background color from

                                                  120
```

[image/graph] Obr. 8.12: okno Simulink vdp, van der Pol Equation; propojené sumátory, integrátory, Gain, součin a Scope, vyznačené pořadí vykonávání bloků čísly. Obr. 8.13: obdélníkový Subsystem s černým stínem vpravo a dole.

### S15-P121

**Zdroj:** `Skripta.pdf` — strana 121/185.

```text
the Simulink Format menu. To set the foreground color of a block or annotation, first select the item.
Then select Foreground color from the Simulink Format menu.

     Specifying Colors Programmatically
You can use the set_param command at the MATLAB command line or in an M-file program to set
parameters that determine the background color of a diagram and the background color and foreground
color of diagram elements. The following table summarizes the parameters that control block diagram
colors.

                           Tabulka č. 17: Specifying Colors Programmatically

                  Parameter            Determines
                  ScreenColor          Background color of block diagram
                  BackgroundColor      Background color of blocks and annotations
                  ForegroundColor      Foreground color of blocks and annotations

You may set these parameters to any of the following values: ’black’, ’white’, ’red’, ’green’, ’blue’,
’cyan’, ’magenta’, ’yellow’, ’gray’, ’lightBlue’, ’orange’, ’darkGreen’.

     Sample Time Colors
Simulink can color-code the blocks and lines in your model to indicate the sample rates at which the
blocks operate.

                                  Tabulka č. 18: Sample Time Colors

       Color          Use
       Black          Continuous blocks
       Magenta        Constant blocks
       Yellow         Hybrid (subsystems grouping blocks, or Mux or Demux blocks grouping
                      signals with varying sample times)
       Red            Fastest discrete sample time
       Green          Second fastest discrete sample time
       Blue           Third fastest discrete sample time
       Light Blue     Fourth fastest discrete sample time
       Dark Green     Fifth fastest discrete sample time
       Orange         Sixth fastest discrete sample time
       Cyan           Blocks in triggered subsystems
       Gray           Fixed in minor step

To enable the sample time colors feature, select Sample Time Colors from the Format menu.

     Simulink does not automatically recolor the model with each change you make to it, so you must
select Update Diagram from the Edit menu to explicitly update the model coloration. To return to
your original coloring, disable sample time coloration by again choosing Sample Time Colors.

     When using sample time colors, the color assigned to each block depends on its sample time with
respect to other sample times in the model.

     It is important to note that Mux and Demux blocks are simply grouping operators – signals passing
through them retain their timing information. For this reason, the lines emanating from a Demux block

                                                 121
```

[image/graph] Tabulka 17 parametrů ScreenColor, BackgroundColor, ForegroundColor a tabulka 18 barev vzorkovacího času, včetně anglických významů; zachyceny v textu.

### S15-P122

**Zdroj:** `Skripta.pdf` — strana 122/185.

```text
may have different colors if they are driven by sources having different sample times. In this case, the
Mux and Demux blocks are color coded as hybrids (yellow) to indicate that they handle signals with
multiple rates.

     Similarly, Subsystem blocks that contain blocks with differing sample times are also colored as
hybrids, because there is no single rate associated with them. If all of the blocks within a subsystem
run at a single rate, then the Subsystem block is colored according to that rate.

     Associating User Data with Blocks
You can use Simulink’s set_param command to associate your own data with a block. For example,
the following command associates the value of the variable mydata with the currently selected block.

     set_param(gcb,′ UserData′ , mydata)

The value of mydata can be any MATLAB data type, including arrays, structures, objects, and
Simulink data objects.. Use get_param to retrieve the user data associated with a block.

     get_param(gcb,′ UserData′ )

The following command causes Simulink to save the user data associated with a block in the model
file of the model containing the block.

     set_param(gcb,′ UserDataPersistent′ ,′ on′ );

     State Properties Dialog Box
The State Properties dialog box allows you to specify code generation options for certain blocks
with discrete states. To get help on using this dialog box, you must install the Real-Time Workshop
documentation and refer to the section entitled "Block States: Storing and Interfacing."

8.2.7    Connecting Blocks

     Simulink block diagrams use lines to represent pathways for signals among blocks in a model
Simulink can connect blocks for you or you can connect the blocks yourself by drawing lines from
their output ports to their input ports.

     Autoconnecting Blocks
You can command Simulink to connect blocks automatically. This eliminates the need for you to draw
the connecting lines yourself. When connecting blocks, Simulink routes lines around intervening
blocks to avoid cluttering the diagram.

    Connecting Two Blocks
To autoconnect two blocks:


1) Select the source block.

                                                  122
```

### S15-P123

**Zdroj:** `Skripta.pdf` — strana 123/185.

```text
                                 obr. 8.14: Simulink connect block 1

2) Hold down Ctrl and left-click the destination block.

   Simulink connects the source block to the destination block, routing the line around intervening
   blocks if necessary.




                                 obr. 8.15: Simulink connect block 2

   When connecting two blocks, Simulink draws as many connections as possible between the two
   blocks as illustrated in the following example.




                                 obr. 8.16: Simulink connect block 3


     Connecting Groups of Blocks

                                                123
```

[image/graph] Obr. 8.14–8.16: vybraný Sine Wave a cílový Integrator; po Ctrl+kliknutí vznikne spoj obejitím existujícího Constant→Gain. Příklad Before autoconnect / After autoconnect spojuje dostupné výstupy Subsystem s vstupy cíle.

### S15-P124

**Zdroj:** `Skripta.pdf` — strana 124/185.

```text
Simulink can connect a group of source blocks to a destination block or a source block to a group of
destination blocks.

     To connect a group of source blocks to a destination block:

1) Select the source block.




                              obr. 8.17: Simulink connect group source block 1


2) Hold down Ctrl and left-click the destination block.




                              obr. 8.18: Simulink connect group source block 2


     To connect a source block to a group of destination blocks:

1) Select the source block.




                         obr. 8.19: Simulink connect group destination block 1


2) Hold down Ctrl and left-click the destination block.

                                                    124
```

[image/graph] Obr. 8.17–8.19: výběr dvojice Sine Wave a Sine Wave1, Ctrl+kliknutí na společný cílový blok (černý svislý pruh) vytvoří dva spoje; opačný případ vybírá zdroj a dva cílové Display.

### S15-P125

**Zdroj:** `Skripta.pdf` — strana 125/185.

```text
                          obr. 8.20: Simulink connect group destination block 2


    Connecting Blocks Manually
Simulink allows you to draw lines manually between blocks or between lines and blocks. You may
want to do this if you need to control the path of the line or to create a branch line.

    Drawing a Line Between Blocks
To connect the output port of one block to the input port of another block:

1) Position the cursor over the first block’s output port. It is not necessary to position the cursor
   precisely on the port. The cursor shape changes to a cross hair.




                                   obr. 8.21: Simulink drawing line 1


2) Press and hold down the mouse button.
3) Drag the pointer to the second block’s input port. You can position the cursor on or near the port,
   or in the block. If you position the cursor in the block, the line is connected to the closest input
   port. The cursor shape changes to a double cross hair.




                                   obr. 8.22: Simulink drawing line 2


4) Release the mouse button. Simulink replaces the port symbols by a connecting line with an arrow
   showing the direction of the signal flow. You can create lines either from output to input, or from
   input to output. The arrow is drawn at the appropriate input port, and the signal is the same.

                                                  125
```

[image/graph] Obr. 8.20: zdrojový pruh propojen se dvěma Display. Obr. 8.21–8.22: ruční kreslení spoje od výstupního portu Constant k vstupnímu portu Gain; kurzor na portu se mění na kříž.

### S15-P126

**Zdroj:** `Skripta.pdf` — strana 126/185.

```text
                                     obr. 8.23: Simulink drawing line 3


Simulink draws connecting lines using horizontal and vertical line segments. To draw a diagonal line,
hold down the Shift key while drawing the line.

    Drawing a Branch Line
A branch line is a line that starts from an existing line and carries its signal to the input port of a block.
Both the existing line and the branch line carry the same signal. Using branch lines enables you to
cause one signal to be carried to more than one block. In this example, the output of the Product block
goes to both the Scope block and the To Workspace block.




                                     obr. 8.24: Simulink drawing line 4



To add a branch line, follow these steps:

1) Position the pointer on the line where you want the branch line to start.
2) While holding down the Ctrl key, press and hold down the left mouse button.
3) Drag the pointer to the input port of the target block, then release the mouse button and the Ctrl
   key.

You can also use the right mouse button instead of holding down the left mouse button and the Ctrl
key.

    Drawing a Line Segment
You may want to draw a line with segments exactly where you want them instead of where Simulink
draws them. Or, you might want to draw a line before you copy the block to which the line is connected.
You can do either by drawing line segments.

    To draw a line segment, you draw a line that ends in an unoccupied area of the diagram. An arrow
appears on the unconnected end of the line. To add another line segment, position the cursor over the

                                                    126
```

[image/graph] Obr. 8.23: dokončený přímý spoj Constant→Gain. Obr. 8.24: výstup Product se větví do Scope a To Workspace (simout).

### S15-P127

**Zdroj:** `Skripta.pdf` — strana 127/185.

```text
end of the segment and draw another segment. Simulink draws the segments as horizontal and vertical
lines. To draw diagonal line segments, hold down the Shift key while you draw the lines.

    Moving a Line Segment
To move a line segment, follow these steps:

1) Position the pointer on the segment you want to move.




                                obr. 8.25: Simulink draw line segment 1


2) Press and hold down the left mouse button.




                                obr. 8.26: Simulink draw line segment 2


3) Drag the pointer to the desired location.




                                obr. 8.27: Simulink draw line segment 3


4) Release the mouse button.

                                                 127
```

[image/graph] Obr. 8.25–8.27: Sine Wave a Constant jsou připojeny k Product. Kurzorem se vybere vodorovný/svislý segment, myší se přesune; černé úchyty a tečkovaná poloha znázorňují tažení.

### S15-P128

**Zdroj:** `Skripta.pdf` — strana 128/185.

```text
                                 obr. 8.28: Simulink draw line segment 4


To move the segment connected to an input port, position the pointer over the port and drag the end of
the segment to the new location. You cannot move the segment connected to an output port.

    Moving a Line Vertex
To move a vertex of a line, follow these steps:

1) Position the pointer on the vertex, then press and hold down the mouse button. The cursor changes
   to a circle that encloses the vertex.




                                  obr. 8.29: Simulink draw line vertex 1


2) Drag the pointer to the desired location.




                                  obr. 8.30: Simulink draw line vertex 2


3) Release the mouse button.




                                  obr. 8.31: Simulink draw line vertex 3

                                                  128
```

[image/graph] Obr. 8.28: výsledný přemístěný segment mezi Constant a Product. Obr. 8.29–8.31: spoj Constant→Scope s ohybem, výběr vrcholu a jeho přetažení dolů, výsledná lomená čára.

### S15-P129

**Zdroj:** `Skripta.pdf` — strana 129/185.

```text
     Inserting Blocks in a Line
You can insert a block in a line by dropping the block on the line. Simulink inserts the block for you at
the point where you drop the block. The block that you insert can have only one input and one output.

To insert a block in a line:

1) Position the pointer over the block and press the left mouse button.




                                    obr. 8.32: Simulink insert block 1


2) Drag the block over the line in which you want to insert the block.




                                    obr. 8.33: Simulink insert block 2


3) Release the mouse button to drop the block on the line. Simulink inserts the block where you
   dropped it.




                                    obr. 8.34: Simulink insert block 3

8.2.8    Building Models
     Here are some model-building hints you might find useful:

 • Memory issues
   In general, the more memory, the better Simulink performs.
 • Using hierarchy
   More complex models often benefit from adding the hierarchy of subsystems to the model.
   Grouping blocks simplifies the top level of the model and can make it easier to read and understand
   the model.

                                                  129
```

[image/graph] Obr. 8.32–8.34: blok Gain se uchopí, přetáhne na spoj Sine Wave→Scope a po uvolnění vloží do cesty signálu, takže Sine Wave→Gain→Scope.

### S15-P130

**Zdroj:** `Skripta.pdf` — strana 130/185.

```text
 • Cleaning up models
   Well organized and documented models are easier to read and understand. Signal labels and model
   annotations can help describe what is happening in a model.
 • Modeling strategies
   If several of your models tend to use the same blocks, you might find it easier to save these blocks
   in a model. Then, when you build new models, just open this model and copy the commonly used
   blocks from it. You can create a block library by placing a collection of blocks into a system and
   saving the system. You can then access the system by typing its name in the MATLAB command
   window.
   Generally, when building a model, design it first on paper, then build it using the computer. Then,
   when you start putting the blocks together into a model, add the blocks to the model window before
   adding the lines that connect them. This way, you can reduce how often you need to open block
   libraries.

8.2.9   Modeling Equations
    One of the most confusing issues for new Simulink users is how to model equations. Here are
some examples that may improve your understanding of how to model equations.

    Converting Celsius to Fahrenheit
To model the equation that converts Celsius temperature to Fahrenheit

    TF = 9/5(TC ) + 32

First, consider the blocks needed to build the model:

 • A Ramp block to input the temperature signal, from the Sources library
 • A Constant block to define a constant of 32, also from the Sources library
 • A Gain block to multiply the input signal by 9/5, from the Math library
 • A Sum block to add the two quantities, also from the Math library
 • A Scope block to display the output, from the Sinks library

Next, gather the blocks into your model window.




                                  obr. 8.35: Simulink convert C to F 1



     Assign parameter values to the Gain and Constant blocks by opening (double-clicking on) each
block and entering the appropriate value. Then, click on the Close button to apply the value and close
the dialog box.

    Now, connect the blocks.

                                                  130
```

[image/graph] Obr. 8.35: samostatné bloky pro převod °C na °F: Ramp, Gain, Constant, Sum, Scope. Rovnice TF=9/5·TC+32 je v textu.

### S15-P131

**Zdroj:** `Skripta.pdf` — strana 131/185.

```text
                                     obr. 8.36: Simulink convert C to F 2



     The Ramp block inputs Celsius temperature. Open that block and change the Initial output
parameter to 0. The Gain block multiplies that temperature by the constant 9/5. The Sum block adds
the value 32 to the result and outputs the Fahrenheit temperature.

     Open the Scope block to view the output. Now, choose Start from the Simulation menu to run
the simulation. The simulation will run for 10 seconds.

    Modeling a Simple Continuous System
To model the differential equation,

        x′ (t) = −2x(t) + u(t)

     where u(t) is a square wave with an amplitude of 1 and a frequency of 1 rad/sec. The Integrator
block integrates its input, x’, to produce x. Other blocks needed in this model include a Gain block
and a Sum block. To generate a square wave, use a Signal Generator block and select the Square Wave
form but change the default units to radians/sec. Again, view the output using a Scope block. Gather
the blocks and define the gain.

     In this model, to reverse the direction of the Gain block, select the block, then use the Flip Block
command from the Format menu. Also, to create the branch line from the output of the Integrator
block to the Gain block, hold down the Ctrl key while drawing the line.

        Now you can connect all the blocks.




                                    obr. 8.37: Simulink modeling system 1



     An important concept in this model is the loop that includes the Sum block, the Integrator block,
and the Gain block. In this equation, x is the output of the Integrator block. It is also the input to the
blocks that compute x’, on which it is based. This relationship is implemented using a loop.

        The Scope displays x at each time step. For a simulation lasting 10 seconds, the output looks like
this.

                                                    131
```

[image/graph] Obr. 8.36: Ramp→Gain 9/5→Sum, do Sum vstupuje Constant 32; výsledek jde do Scope. Obr. 8.37: Signal Generator→Sum→Integrator 1/s→Scope, výstup integrátoru zpět přes Gain -2 na Sum; model x'=-2x+u.

### S15-P132

**Zdroj:** `Skripta.pdf` — strana 132/185.

```text
                                 obr. 8.38: Simulink modeling system 2



     The equation you modeled in this example can also be expressed as a transfer function. The model
uses the Transfer Fcn block, which accepts u as input and outputs x. So, the block implements x/u. If
you substitute sx for x’ in the above equation, you get

      sx = −2x + u

solving for x gives

      x = u/(s + 2)

or,

      x/u = 1/(s + 2)

      The Transfer Fcn block uses parameters to specify the numerator and denominator coefficients. In
this case, the numerator is 1 and the denominator is s+2. Specify both terms as vectors of coefficients
of successively decreasing powers of s. In this case the numerator is [1] (or just 1) and the denominator
is [1 2]. The model now becomes quite simple.




                                 obr. 8.39: Simulink modeling system 3



The results of this simulation are identical to those of the previous model.


                                                  132
```

[image/graph] Obr. 8.38: Scope, žlutá křivka reakce x(t) na obdélníkový signál, střídavě exponenciální přiblížení k -0,5 a +0,5, osa t 0–10. Obr. 8.39: ekvivalentní model Signal Generator→Transfer Fcn 1/(s+2)→Scope.

### S15-P133

**Zdroj:** `Skripta.pdf` — strana 133/185.

```text
9     Řešení typových příkladů
9.1     Obrazový přenos
Definice:
Laplaceův obraz výstupní veličiny podle Laplaceova obrazu vstupní veličiny při nulových počátečních
podmínkách zleva.
                                   B(s)       bm .sm + · · · + b1 .s + b0
                          F (s) =        = r                                                   (9.1)
                                   A(s)    s .(an .sn + · · · + a1 .s + a0 )

kde: r je řád astatismu
     n + r je řád soustavy
V Matlabu se pro výpočet Obrazového přenosu používá funkce tf (transfer function). Zadává se
pomocí čitatele B(s) a jmenovatele A(s). Musí se zadat zvlášť čitatel do určité proměnné, například
do B, a to ve tvaru B = [bm , bm−1 , . . . , b1 , b0 ] a zvlášť jmenovatel do jiné proměnné, např. A, a to ve
tvaru A = [an , an−1 , . . . , a1 , a0 ]

Zadání:
                                          SYS = tf (Bs, As)

Příklad: Bs = [1, 2]
         As = [1, 2, 1]
         SYS = tf (Bs, As)


Výsledek:       Tranfer Function:
                    s+2
                s^2 + 2s + 1


9.2     Převod obrazového přenosu
Definice:
Polynom ve jmenovateli obrazového přenosu se nazývá charakteristický polynom a jeho kořeny se
nazývají póly - P systému.
Kořeny v čitateli se nazývají jako nuly - N dynamického systému.
Časová konstanta - K je podíl vyjádřených hodnot bm , an
                        B(s)   bm .(s − s1b ).(s − s2b ) . . . (s − smb )                  bm
              F (s) =        = r                                          ;          K=                (9.2)
                        A(s)  s .an (s − s1 ) − (s − s2 ) . . . (s − sn )                  an
V Matlabu se k vypsání pólů (P), nul (N) a časové konstanty (K) se používá funkce tf2zp - převod
"transfer function to zero-pole".

Zadání:
                                     [N, P, K] = tf 2zp(Bs, As)
Pokud chceme vypsat pouze nuly, póly nebo zesílení, použijeme funkce: pole, zero, dcgain

                                                     133
```

[image/graph] Vysázené zlomky obrazového přenosu a rozklad na póly/nuly; vzorce 9.1–9.2 jsou v textové vrstvě.

### S15-P134

**Zdroj:** `Skripta.pdf` — strana 134/185.

```text
Zadání:
                                          P = pole(SYS )
                                          N = zero(SYS )
                                          K= dcgain(SYS )

Příklad: Bs = [1, 2]
         As = [1, 2, 1]
         [N, P, K] = tf 2zp(Bs, As)

Výsledek:       N=
                      -2
                P=
                      -1
                      -1
                K=
                      1

9.3     Stavový popis
Definice:
Stavový popis je definován ve tvaru:
                                               dx
                                           ẋ =   = Ax + Bu                                     (9.3)
                                               dt
                                           y = Cx + Du                                          (9.4)

      Pro tuto operaci se v Matlabu používá funkce tf2ss "transfer function to state-space"..

Zadání:
                                    [A, B, C, D] = tf 2ss(B, A)

Příklad: Bs = [1, 2]
          As = [1, 2, 1]
          [A, B, C, D] = tf 2ss(Bs, As)
    nebo:
          [A, B, C, D] = tf 2ss([1, 2] , [1, 2, 1])

Výsledek:       A=
                      -2    -1
                      1     0
                B=
                      1
                      0
                C=
                      1     2
                D=
                      0

                                                      134
```

### S15-P135

**Zdroj:** `Skripta.pdf` — strana 135/185.

```text
9.4    Identifikace dat
Definice:
                                     B(s)     bm .sm + · · · + b1 .s + b0
                             F (s) =      = r                                             (9.5)
                                     A(s)  s .(an .sn + · · · + a1 .s + a0 )

     Pokud máme již zadán obrazový přenos nebo převedeme jiný způsob na obrazový přenos a
potřebujeme zjistit, jaké jsou v Obrazovém přenosu zadané hodnoty, můžeme použít funkci tfdata.

Zadání:
                                              [Bs, As]= T F DAT A(SYS , ‘v ′ )
                   nebo
                                              [Bs, As]= T F DAT A(SYS )

Příklad: SYS = tf ([1 2] , [1 2 1])
         [Bs, As] = tf data(SYS ,′ v ′ )
         [Bs, As] = tf data(SYS )

Výsledek:      Continuous-time transfer function.
                   s+2
               s^2 + 2s + 1
               Bs =
                    0     1    2
               P=
                    1     2    1
               Bs =
                    1x3 double =>matice o jednom řádku a třech sloupcích
               As =
                    1x3 double


9.5    Zadávání pomocí pólů a nul
Definice:
Polynom ve jmenovateli obrazového přenosu se nazývá charakteristický polynom a jeho kořeny se
nazývají póly P systému.
Kořeny v čitateli se nazývají jako nuly N dynamického systému.
Časová konstanta K je podíl vyjádřených hodnot bm , an
                       B(s)   bm .(s − s1b ).(s − s2b ) . . . (s − smb )            bm
             F (s) =        = r                                          ;     K=         (9.6)
                       A(s)  s .an (s − s1 ) − (s − s2 ) . . . (s − sn )            an
Zadání:
                                        SYS = zpk(N, P, K)

Příklad: N = [−1]
         P = [−1; −1]
         K = [1]
         SYS = zpk(N, P, K)

                                                    135
```

[image/graph] Vysázený obrazový přenos a příklady identifikace jeho koeficientů a zadání nul/pólů, vzorce 9.5–9.6 v textu.

### S15-P136

**Zdroj:** `Skripta.pdf` — strana 136/185.

```text
Výsledek:     Zero/pole/gain:
               (s + 2)
              (s + 1)^2


9.6    Převod nul a pólů na stavový popis
Definice:
Stavový popis je definován ve tvaru:
                                               dx
                                           ẋ =   = Ax + Bu                               (9.7)
                                               dt
                                           y = Cx + Du                                    (9.8)
Pro tuto operaci se v Matlabu používá funkce zp2ss (Zero-pole to state-space).

Zadání:
                                  [A, B, C, D] = zp2ss(N, P, K)

Příklad: N = [−1]
          P = [−1; −1]
          K = [1]
          SYS = zp2ss(N, P, K)
    nebo:
          SYS = zp2ss([−2] , [−1; −1] , [1])


Výsledek:     A=
                    -2       -1
                    1        0
              B=
                    1
                    0
              C=
                    1        2
              D=
                    0


9.7    Převod nul a pólů na obrazový přenos
Definice:
Obrazový přenos se definuje jako Laplaceův obraz výstupní veličiny ku Laplaceově obrazu vstupní
veličiny při nulových počátečních podmínkách zleva.
                                       B(s)     bm .sm + · · · + b1 .s + b0
                             F (s) =        = r                                           (9.9)
                                       A(s)  s .(an .sn + · · · + a1 .s + a0 )

kde: r je řád astatismu
     n + r je řád soustavy

                                                    136
```

### S15-P137

**Zdroj:** `Skripta.pdf` — strana 137/185.

```text
      Pro tuto operaci se v Matlabu používá funkce zp2tf „Zero-pole to transfer function“.

Zadání:
                                 [N U M, DEN ] = zp2tf (N, P, K)

Příklad: N = [−1]
          P = [−1; −1]
          K = [1]
          [N U M, DEN ] = zp2tf (N, P, K)
    nebo:
          [N U M, DEN ] = zp2tf ([−2] , [−1; −1] , [1])


Výsledek:      NUM =
                        0        1   2
               DEN =
                        1        2   1


9.8     Zadávání pomocí stavového popisu
Definice:
Stavový popis je definován ve tvaru:
                                               dx
                                           ẋ =   = Ax + Bu                                  (9.10)
                                               dt
                                           y = Cx + Du                                       (9.11)
Zadání:
                                         SYS = ss(A, B, C, D)

Příklad: A = [−2, −1; 1, 0]
         B = [1; 0]
         C = [1; 2]
         D = [0]
         SYS = ss(A, B, C, D)


Výsledek:      a=
                                          x1       x2
                            x1            -2       -1
                            x2            1        0
               b=
                                          u1
                            x1            1
                            x2            0
               c=
                                          x1       x2
                            y1            1        2
               d=

                                                  137
```

### S15-P138

**Zdroj:** `Skripta.pdf` — strana 138/185.

```text
                                          u1
                             y1           0


9.9     Převod stavového popisu na nuly a póly
Definice:
Polynom ve jmenovateli obrazového přenosu se nazývá charakteristický polynom a jeho kořeny se
nazývají póly P systému.
Kořeny v čitateli se nazývají jako nuly N dynamického systému.
Časová konstanta K je podíl vyjádřených hodnot bm , an
                        B(s)   bm .(s − s1b ).(s − s2b ) . . . (s − smb )             bm
              F (s) =        = r                                          ;     K=             (9.12)
                        A(s)  s .an (s − s1 ) − (s − s2 ) . . . (s − sn )             an
Zadání:
                                   [N, P, K] = ss2zp(A, B, C, D)

Příklad: A = [−2, −1; 1, 0]
         B = [1; 0]
         C = [1; 2]
         D = [0]
         [N, P, K] = ss2zp(A, B, C, D)


Výsledek:      N=
                        -2
               P=
                        -1
                        -1
               K=
                        1


9.10      Převod stavového popisu na obrazový přenos
Definice:
Obrazový přenos se definuje jako Laplaceův obraz výstupní veličiny ku Laplaceově obrazu vstupní
veličiny při nulových počátečních podmínkách zleva.
                                      B(s)     bm .sm + · · · + b1 .s + b0
                              F (s) =      = r                                                 (9.13)
                                      A(s)  s .(an .sn + · · · + a1 .s + a0 )

kde: r je řád astatismu
     n + r je řád soustavy

      Pro tuto operaci se v Matlabu používá funkce ss2tf „State-space to transfer function“.

Zadání:
                               [N U M, DEN ] = ss2tf (A, B, C, D)

                                                     138
```

### S15-P139

**Zdroj:** `Skripta.pdf` — strana 139/185.

```text
Příklad: A = [−2, −1; 1, 0]
          B = [1; 0]
          C = [1; 2]
          D = [0]
          [N, P, K] = ss2tf (A, B, C, D)
    nebo:
          [N U M, DEN ] = ss2tf ([−2, −1; 1, 0] , [1; 0] , [1, 2] , [0])


Výsledek:      NUM =
                         0            1           2
               DEN =
                         1.0000       2.0000      -11.0000


9.11      Nastavení parametrů obrazového přenosu
Matlab nám umožňuje též měnit nejen nastavení základních parametrů, ale také mnoho dalších (např.
vstupní zpoždění, výstupní zpoždění, název vstupní proměnné, název výstupní proměnné, . . . atd.). K
těmto hodnotám nám umožní nejjednodušší přístup funkce get a set, kde pomocí funkce get zjišťujeme
již zadané informace. Pomocí funkce set tyto hodnoty měníme.

Zadání:
                                                get(tf )
                                                get(ss)
                                                get(zpk)

Výsledek:


              num:     {}                       Polynom As
               den:    {}                       Polynom Bs
          Variable:    ′ ′
                        s                       Proměnná (s, p, z, z − 1, q)
                Ts:    0                        Vzorkovací čas
       InputDelay:     [0x1 double]             Vstupní zpoždění
     OutputDelay:      [0x1 double]             Výstupní zpoždění
   ioDelayMatrix:      []                       Vstupní/Výstupní matice zpoždění
       InputName:      {0x1 cell}               Jméno vstupní veličiny
     OutputName:       {0x1 cell}               Jméno výstupní veličiny
      InputGroup:      {0x2 cell}               Vstupní skupina
     OutputGroup:      {0x2 cell}               Výstupní skupina
            Notes:     {}                       Popis, poznámky
         UserData:     []                       Uživatelská data, která mohou být libovolná
                 a:    []                       Matice A
                 b:    []                       Matice B
                 c:    []                       Matice C
                 d:    []                       Matice D
                 e:    []                       Matice E
       StateName:      {0x1 cell}               Jméno Stavového popisu

                                                    139
```

### S15-P140

**Zdroj:** `Skripta.pdf` — strana 140/185.

```text
                Ts:   0                    Vzorkovací čas
       InputDelay:    [0x1 double]         Vstupní zpoždění
     OutputDelay:     [0x1 double]         Výstupní zpoždění
   ioDelayMatrix:     []                   Vstupní/Výstupní matice zpoždění
       InputName:     {0x1 cell}           Jméno vstupní veličiny
     OutputName:      {0x1 cell}           Jméno výstupní veličiny
      InputGroup:     {0x2 cell}           Vstupní skupina
     OutputGroup:     {0x2 cell}           Výstupní skupina
            Notes:    {}                   Popis, poznámky
         UserData:    []                   Uživatelská data, která mohou být libovolná
                 z:   {}                   Hodnoty nul
                 p:   {}                   Hodnoty pólů
                 k:   []                   Hodnota konstanty zesílení
          Variable:   ′ ′
                       s                   Proměnná (s, p, z, z − 1, q)
                Ts:   0                    Vzorkovací čas
       InputDelay:    [0x1 double]         Vstupní zpoždění
     OutputDelay:     [0x1 double]         Výstupní zpoždění
   ioDelayMatrix:     []                   Vstupní/Výstupní matice zpoždění
       InputName:     {0x1 cell}           Jméno vstupní veličiny
     OutputName:      {0x1 cell}           Jméno výstupní veličiny
      InputGroup:     {0x2 cell}           Vstupní skupina
     OutputGroup:     {0x2 cell}           Výstupní skupina
            Notes:    {}                   Popis, poznámky
         UserData:    []                   Uživatelská data, která mohou být libovolná




   Pro změnu některé z uvedených položek se použije funkce SET. Musíme si však nejprve zavést
SYS1, SYS2, SYS3, postupně Obrazový přenos, Stavový popis, Nuly, póly a konstantu zesílení.




Zadání:
                                  set(SY S1, ‘P roperties′ , V alue)
                                  set(SY S2, ‘P roperties′ , V alue)
                                  set(SY S3, ‘P roperties′ , V alue)
                          kde Properties je hodnota, kterou chceme měnit

                                               140
```

### S15-P141

**Zdroj:** `Skripta.pdf` — strana 141/185.

```text
Příklad: Bs = [1, 2] ;
         As = [1, 2, 1] ;
         SY S1 = tf (Bs, As)
         set(SY S1,′ V ariable′ ,′ p′ );
         SY S1
         A = [−2, −1; 1, 1] ;
         B = [1; 0] ;
         C = [1, 0] ;
         D = [0] ;
         SY S2 = ss(A, B, C, D)
         set(SY S2,′ InputDelay ′ , 1.5);
         set(SY S2,′ OutputDelay ′ , 2);
         SY S2
         N = [−2] ;
         P = [−1; −1] ;
         K = [1] ;
         SY S2 = zpk(N, P, K)
         set(SY S3,′ InputN ame′ ,′ u(t)′ );
         set(SY S3,′ OutputN ame′ ,′ y(t)′ );
         SY S3


Výsledek:     Transfer function:
                  s+2
              s^2 + 2s + 1

              Transfer function:
                  p+2
              p^2 + 2p + 1

              a=
                                                  x1   x2
                                x1                -2   -1
                                x2                1    0
              b=
                                                  u1
                                x1                1
                                x2                0
              c=
                                                  x1   x2
                                y1                1    2
              b=
                                                  u1
                                y1                0

              Input delays (listed by channel): 1.5

                                                141
```

### S15-P142

**Zdroj:** `Skripta.pdf` — strana 142/185.

```text
               Output delays (listed by channel): 2
               Continuous-time model.

               Zero/pole/gain:
                (s + 2)
               (s + 1)^2

               Zero/pole/gain from input "u(t)" to output "y(t)":
                (s + 2)
               (s + 1)^2


9.12      Dopravní zpoždění
Definice:
Pokud máme zavedený určitý přenos a v něm zadáno vstupní dopravní zpoždění nebo výstupní
dopravní zpoždění či oboje a potřebujeme zjistit celkové dopravní zpoždění, použijeme příkaz
totaldelay. K nastavení zpoždění je nejlepší použít funkci set (popsanou dříve).

Zadání:
                                           totaldelay(SYS )

Příklad: Bs = [1, 2] ;
         As = [1, 2, 1] ;
         SYS = tf (Bs, As)
         set(SYS ,′ InputDelay ′ , 1.5);
         set(SYS ,′ OutputDelay ′ , 2);
         SYS
         totaldelay(SYS )

                                     s+2
Výsledek:      exp(−3.5 ⋆ s) ⋆
                                 s^2 + 2s + 1

               ans =
                    3.5000


9.13      Generování spojitého systému
Definice:
Pro generování spojitého systému nám jako základ slouží rovnice:
                                                         1
                                       h(s) =                                         (9.14)
                                                s2 + 2ζω          2
                                                           n s + ωn

              1
kde: ωn =        . . . přirozená úhlová frekvence (wn)
              Tn
     ζ . . . poměrné tlumení <0,1> (z)

                                                   142
```

### S15-P143

**Zdroj:** `Skripta.pdf` — strana 143/185.

```text
    Pro získání obrazového přenosu nebo stavového popisu z konstant ζ a ωn nám slouží funkce ord2.

Zadání:
                                    [Bs, As] = ord2(wn, z)
                                [A, B, C, D] = ord2(wn, z)

Příklad: [Bs, As] = ord2(0.4, 2.4)
         [A, B, C, D] = ord2(0.4, 2.4)
         Z toho vyplývá ωn = 2.4rad/sec; ζ = 0.4


Výsledek:     Bs =
                      1
              As =
                      1.0000      1.9200     0.1600
              A=
                      0           1.0000
                      -0.1600     -1.9200
              B=
                      0
                      1
              C=
                      1           1
              D=
                      0



9.14      Rozklad na parciální zlomky
Definice:
Rozklad polynomu na parciální zlomky se provádí pomocí limitních vztahů, který je matematicky
definován takto:
                           B(s)      bm .sm + · · · + b1 .s + b0
                  F (s) =        = r
                           A(s)    s .(an .sn + · · · + a1 .s + a0 )
                           B(s)      r1         r2                 rn
                  F (s) =        =         +           + ··· +         + k(s)
                           A(s)    s − p1 s − p2                s − pn

     Pro tuto operaci se v Matlabu používá funkce residue. Musíme však znát některé podmínky
rozkladu na parciální zlomky, a to ty, že pokud máme n-násobné kořeny, tak se v rozkladu zobrazí
nejen samotný kořen, ale též kořen na druhou až na n-násobnost kořene.

Zadání:
                                [R, P, K] = residue(Bs, As)

Příklad: Bs = [1, 2]
         As = [1, 2, 1]
         [R, P, K] = residue(Bs, As)

                                              143
```

[image/graph] Vysázené zlomky rozkladu přenosu a matice příkladu ord2; textová vrstva zachovává jejich obsah, nikoli vždy přesné zarovnání.

### S15-P144

**Zdroj:** `Skripta.pdf` — strana 144/185.

```text
Výsledek:     R=
                    1
                    1
              P=
                    -1
                    -1
              K=
                    []


Z čehož vyplývá, že K = 0. Pro tento příklad (jehož polynom je vícenásobný) je výsledek ve tvaru:
                                        B(s)     1      1
                              F (s) =        =      +         +0
                                        A(s)   s + 1 (s + 1)2

9.15      Výpočet kořenů polynomu
Definice:
Jestliže máme přechodovou funkci a vyjádříme z ní charakteristickou rovnici, můžeme pomocí funkce
roots zjistit její kořeny.
                                 B(s)         bm .sm + · · · + b1 .s + b0
                          F (s) =        = r
                                 A(s)       s .(an .sn + · · · + a1 .s + a0 )
                          Ch.r. sr .(an .sn + · · · + a1 .s + a0 )

Zadání:
                                         K = roots(As)

Příklad: As = [1, 2, 1]
         K = roots(As)


Výsledek:     K=
                    -1
                    -1


Z čehož vyplývá, že kořeny jsou s1 = −1; s2 = −1 ⇒ (s + 1)(s + 1)

9.16      Zobrazení pólů a nul v komplexní rovině
Definice:
Zobrazení pólů a nul se dá také vyjádřit v komplexní rovině, na imaginární a reálné ose. Pro tuto
operaci existuje v Matlabu funkce pzmap (PoleZeroMap). K jejímu vyjádření použijeme již dříve
získanou proměnnou SYS.

Zadání:
                                        pzmap = (SYS )

                                                 144
```

[image/graph] Vysázený rozklad na parciální zlomky, kořeny charakteristického polynomu; textová vrstva obsahuje výsledky.

### S15-P145

**Zdroj:** `Skripta.pdf` — strana 145/185.

```text
Příklad: Bs = [1, 2]
         As = [1, 2, 1]
         SYS = tf (Bs, As)
         pzmap(SYS )


Výsledek:     Nuly jsou zobrazeny jako koležka a póly jako křížky




9.17      Graf frekvenční charakteristiky v komplexní rovině
Definice:

Frekvenční charakteristiku dostaneme, jestliže dosadíme v přenosové funkci F (s) = F (iω).
                                       Y (iω)
                              F (iω) =        = F (s) s−iω
                                       U (iω)
                              F (iω) = Re {F (iω)} + iIm {F (iω)}

   Matlab neumí převést Obrazový přenos teoreticky, pouze nám ho umožňuje zobrazit graficky
pomocí funkce nyquist.

Zadání:
                                         nyquist(SYS )

                                               145
```

[image/graph] Pole-zero map: reálná osa -2 až 0, imaginární přibližně -1 až 1, nuly jako kroužky a póly jako křížky; příklad má nulu -2 a dvojnásobný pól -1 podle uvedeného přenosu.

### S15-P146

**Zdroj:** `Skripta.pdf` — strana 146/185.

```text
Příklad: Bs = [1, 2]
         As = [1, 2, 1]
         SYS = T F (Bs, As)
         nyquist(SYS )

Výsledek:




9.18      Logaritmická amplitudová a fázová charakteristika
Definice:
                              F (iω) = F (s) s−iω = F (iω) .expiϕ(ω)
                           F (iω) dB = 20. log F (iω)

    K této operaci nám v Matlabu slouží funkce bode, která nám opět pouze vykreslí Logaritmicko
amplitudovou a fázovou charakteristiku.

Zadání:
                                         bode(SYS )

Příklad: Bs = [1, 2]
         As = [1, 2, 1]
         SYS = T F (Bs, As)
         bode(SYS )

                                             146
```

[image/graph] Nyquist Diagrams: křivka uzavřená symetricky kolem reálné osy, od přibližně 0 do 2 na reálné ose, imaginární složka přibližně ±1, šipky orientace; frekvenční charakteristika z uvedeného příkladu.

### S15-P147

**Zdroj:** `Skripta.pdf` — strana 147/185.

```text
Výsledek:


V otevřeném okně se nahoře vykreslí Logaritmicko amplitudová charakteristika a dole je
Logaritmicko fázová charakteristika.




9.19      Přechodová funkce
Definice:
Přechodová funkce h(t) je reakce dynamického systému na budící funkci ve tvaru jednotkového skoku
při nulových počátečních podmínkách zleva.
                                         1
                            H(s) = F (s). ;       h(t) = L−1 (H(s))                        (9.15)
                                         s

    Pro získání klasické přechodové funkce h(t) použijeme funkci ilaplace „Inverzní Laplaceova
funkce“ z funkce H(s). Pro vykreslení přechodové funkce použijeme funkci step - čili odezvu
obrazového přenosu na jednotkový skok s počátečními podmínkami rovnými nule (p.p. = 0) zleva.
Pokud chceme znát konkrétní hodnoty v závislosti na čase, použijeme přiřazení dle příkladu.

Zadání:
                             ilaplace(„Přenosová funkce“ ⋆ 1/s)
                             step(SYS )
                             [x, t] = step(SYS )
                             Numericke_Vyjadreni = [x, t]

                                              147
```

[image/graph] Bode Diagrams: dva grafy nad sebou se společnou logaritmickou osou Frequency (rad/sec); nahoře klesající amplituda v dB, dole klesající fáze ve stupních, obě se mění zejména kolem střední frekvence.

### S15-P148

**Zdroj:** `Skripta.pdf` — strana 148/185.

```text
Při zadávání můžeme napsat za SYS dobu simulace, po kterou se budou vypočítávat hodnoty.
                       step(SYS , T )                     kde T je čas simulace
                       [x, t] = step(SYS , T )


Příklad: Bs = [1, 2] ;
         As = [1, 2, 1] ;
         SYS = tf (Bs, As);
         syms s t;
              syms nám udává, že budeme pracovat s neurčitými proměnnými
         ilaplace((s + 2)/(s^2 + 2 ⋆ s + 1) ⋆ 1/s)
              použitá čísla jsou získána z přenosové funkce tf
         step(SYS )
         [x, t] = step(SYS );
         N umerickeV yjadreni = [x, t] ;

Výsledek:     ans = -t*exp(-t)-2*exp(-t)+2




              Numerické vyjád°ení =
                        0           0
                        0.1277      0.1280
                        0.2535      0.2560

                                                   148
```

[image/graph] Step Response: hladká rostoucí odezva z nuly k ustálené hodnotě 2; vodorovná osa Time (sec.), přibližně 0–7, svislá Amplitude; pod grafem numerické hodnoty.

### S15-P149

**Zdroj:** `Skripta.pdf` — strana 149/185.

```text
                             0.3153       0.3200
                             0.5519       0.5760
                             0.6079       0.6400
                             0.8179       0.8960
                             0.9139       1.0240
                             1.1663       1.4080




9.20      Impulzní přechodová funkce
Definice:

Matematická definice impulzní přechodové funkce je dána jako první derivace Přechodové funkce.
Fyzikálně jde o reakci dynamického systému na budící funkci ve tvaru Dirackova pulsu U (A) = δ(A)
při nulových počátečních podmínkách zleva.
                                h(t)
                       g(t) =        ;     g(t) = L−1 (G(s));      G(s) = F (s).1           (9.16)
                                 dt

     Pro získání Impulzní (váhové) přechodové funkce g(t) použijeme funkci ilaplace „Inverzní
Laplaceova funkce“ z funkce F (s). Pro vykreslení Impulzní (váhové) přechodové fce použijeme
funkci impulse - čili odezvu obrazového přenosu na Dirackův puls s počátečními podmínkami
rovnými nule (p.p. = 0) zleva. Pokud chceme znát konkrétní hodnoty v závislosti na čase, použijeme
přiřazení dle příkladu.

Zadání:
                                  ilaplace(`P enosovf unkceı)
                                  impulse(SYS )
                                  [x, t] = step(SYS )
                                  N umerickeV yjadreni = [x, t]



Příklad: Bs = [1, 2] ;
         As = [1, 2, 1] ;
         SYS = tf (Bs, As);
         syms s t;
              syms nám udává, že budeme pracovat s neurčitými proměnnými
         ilaplace((s + 2)/(s^2 + 2 ⋆ s + 1) ⋆ 1/s)
                použitá čísla jsou získána z přenosové funkce tf
            step(SYS )
            [x, t] = impulse(SYS );
            N umerickeV yjadreni = [x, t] ;


Výsledek:       ans = -t*exp(-t)+exp(-t)

                                                     149
```

### S15-P150

**Zdroj:** `Skripta.pdf` — strana 150/185.

```text
               Numericke Vyjadreni =
                         1.0000     0
                         0.9723     0.2560
                         0.8202     0.7680
                         0.4281     1.9200
                         0.3932     2.0480
                         0.2077     2.9440
                         0.0940     3.9680
                         0.0407     4.9920
                         0.0191     5.8880
                         0.0079     6.9120
                         0.0032     7.9360
                         0.0013     8.9600
                         0.0005     9.9840
                         0.0001     11.9040


9.21     Odezva systému na budící signál
Definice:
Pokud chceme zjistit, jakou bude mít systém odezvu na zvolený budící signál, musíme jej nejprve
definovat. A to buď sami tím, že napíšeme do Matlabu u a t , což budou matice o jednom řádku a
n prvcích. Obě matice musí být stejně dlouhé. Anebo při přípravě budícího signálu můžeme použít
funkci [u, t] = gensig(type, τ, T f, T s), kde type je buď ‘sine’ - sinusový signál, ‘square’ – schodová
funkce nebo ‘pulse’ – signál složený z jednotlivých pulsů (pro všechny tři je um ax rovno jedné). τ je

                                                  150
```

[image/graph] Impulse Response: křivka začíná na 1, po krátkém úseku klesá k nule; čas přibližně 0–15 s, amplituda 0–1, pod grafem tabulka hodnot a časů.

### S15-P151

**Zdroj:** `Skripta.pdf` — strana 151/185.

```text
perioda vzorkování, T f – celková doba simulace, T s – vzorkovací čas. Pokud se chceme podívat na
námi vytvořenou budící funkci použijeme příkaz plot.

     Nyní, když si připravíme budící signál, můžeme začít simulovat, k čemuž nám dopomůže funkce
lsim.

Zadání:
               [u, t] = gensig(type, τ, T f, T s)           type ∈ {sine, square, pulse}
               plot(u, t)
               lsim(SYS , u, t)

Příklad: Bs = [1, 2] ;
         As = [1, 2, 1] ;
         SYS = tf (Bs, As);
         [u, t] = gensig(′ square′ , 5, 30, 0.1);
               perioda = 5, celkový čas simulace = 30, vzorkovací čas = 0.1
          plot(t, u)
          lsim(SYS , u, t);
           [y, t] = lsim(SYS , u, t);
          N umerickeV yjadreni = [y, u] ;
          plot(t, N umerickev yjadreni)
Výsledek: Toto bude výsledek funkce Plot, kde jsme pomocí příkazu gensig nadefinovali jednotlivé
skoky. Podívejme se na zadání: τ = 5, T f = 30, T s = 0.1 . . . . Zkreslení vstupního signálu se projeví
pouze na lehkém zešikmení skoků.




                                                    151
```

[image/graph] Graf budicího obdélníkového signálu: hodnoty 0 a 1, opakované skoky v intervalu 0–30, perioda 5 podle zadání.

### S15-P152

**Zdroj:** `Skripta.pdf` — strana 152/185.

```text
      Takto bude reagovat soustava na definovaný budící signál. Je vidět, že by chtěla zvětšit doba
periody, protože nedáváme dostatek času soustavě na ustálení. Ze zadání víme, že hodnota ustálení je
2, ale zde se dostáváme pouze k hodnotě 1,6.




     Zobrazením obou signálů do jednoho obrázku získáme informaci o časové závislosti výstupního
signálu na vstupním.




                                                152
```

[image/graph] Horní Linear Simulation Results: periodicky rostoucí a klesající odezva, maxima kolem 1,8, minima kolem 0,2. Dolní společný graf překrývá odezvu s obdélníkovým vstupem 0/1 na stejné časové ose 0–30.

### S15-P153

**Zdroj:** `Skripta.pdf` — strana 153/185.

```text
             Numericke Vyjadreni =
                       0          0
                       0          1.0000
                       1.1006     1.0000
                       1.6008     1.0000
                       1.6306     0
                       0.3478     0
                       0.3222     1.0000
                       1.6465     1.0000
                       1.6725     0
                       0.3529     0
                       0.3269     1.0000
                       1.6470     1.0000
                       1.6730     0
                       0.3530     0
                       0.3270     1.0000
                       1.6470     1.0000
                       1.6730     0
                       0.3530     0
                       0.3270     1.0000
                       1.6470     1.0000
                       1.6730     0
                       0.3530     0
                       0.3270     1.0000
                       1.6470     1.0000
                       1.6730     0




9.22      Zobrazení přenosů do společného grafu

    V případě, že máme zadány dva nebo více přenosů (libovolně zadány) a potřebujeme je mezi
sebou porovnat, můžeme si je zobrazit do jednoho grafu pomocí funkce ltiview.

Zadání:

                       ltiview(plottype, SYS1 , SYS2 , . . . , SYSn)

kde:


step       Odezva na jednotkový skok
impulse    impulsní (váhová) přechodová funkce
bode       logaritmicko amplitudová a fázová charakteristika
nyquist    frekvenční charakteristiky v komplexní rovině
lsim       odezva na libovolně zvolenou budící funkci
...        a další, které nepoužíváme

                                               153
```

### S15-P154

**Zdroj:** `Skripta.pdf` — strana 154/185.

```text
Příklad: Bs = [1, 2] ;
         As = [1, 2, 1] ;
         N = [−3] ;
         P = [−3; −2] ;
         K = [1] ;
         SY S1 = tf (Bs, As)
         SY S2 = zpk(N, P, K)
         ltiview(′ step′ , SYS1 , SYS2 );                         . . . SYS1 je znázorněn tečkovaně



Výsledek:      Tranfer Function:
                   s+2
               s^2 + 2s + 1

               Zero/pole/gain:
                   (s + 3)
               (s + 3)(s + 2)




    Tento způsob zobrazování není špatný, ale neumožňuje vypsat numerické vyjádření přechodových
funkcí. Proto je ltiview vhodné používat pouze pro porovnání jednotlivých přenosů, ať už přechodové
funkce, impulzní (váhové) přechodové funkce a dalších výše popsaných funkcí.

                                               154
```

[image/graph] LTI Viewer Step Response: dvě přechodové odezvy v jednom grafu, jedna roste k 2, druhá k nižší hodnotě zhruba 0,5; tečkované odlišení, čas přibližně 0–10 s.

### S15-P155

**Zdroj:** `Skripta.pdf` — strana 155/185.

```text
9.23      Způsoby zobrazení hodnot


    Pokud potřebujeme znát numerické vyjádření funkcí, použijeme pro ně samostatné příkazy a
funkce (STEP, IMPULSE, LSIM) a vypíšeme si jejich hodnoty v kombinaci s plot.



    Při použití příkazu plot máme možnost zobrazovat pouze prvních X hodnot, a to ve tvaru (1 : 10),
čímž říkáme, že chceme zobrazit pouze prvních 10 hodnot. Dále máme mimo jiné k dispozici tyto
parametry:



subplot          Rozdělení grafu na N možných podgrafů. Pokud je použit příkaz subplot a později
                 je třeba použít opět pouze plot, je nutno nejprve zadat subplot (1,1,1). Jinak příkaz
                 plot vykreslí graf do posledního okna u příkazu subplot.
grid on/off      zapnutí nebo vypnutí mřížky
axis             velikost os nebo počet zobrazovaných hodnot
title            titulek okna
xlabel/ylabel    popisy os x a y
figure(N)        vytvoří nezávislé obrázkové okno, kde N je číslo aktivovaného okna
clf              smazání aktuálního okna
close(N)         Zavře požadované okno N



Zadání:
   plot(x)
   plot(t, x,′ b′ )                                      kde b je typ barvy
   subplot(m, n, N )                                     kde m je počet řádků
                                                         kde n je počet sloupců
                                                         kde N je pořadové číslo grafu
   axis([Xm inXm axYm inYm axZm inZm ax])                osa Z je pouze pro 3D grafy
   plot(x(1 : 100))                                      zobrazí prvních 100 hodnot proměnné x
   title(′ zde je možno napsat titulek′ )
   f igure(2)
   plot(x(1 : 50))                                       zobrazí prvních 50 hodnot proměnné x
   clf
   xlabel(′ toto je osa x′ )
   ylabel(′ toto je osa y′ )
   close(2)



                                                155
```

### S15-P156

**Zdroj:** `Skripta.pdf` — strana 156/185.

```text
Příklad: SYS1 = tf ([12] , [121]);
          SYS2 = tf ([32] , [156]);
          SYS3 = tf ([1] , [11.1920.16]);
          [x1, t1] = step(SYS1 , 50);
          [x2, t2] = step(SYS2 , 50);
          [x3, t3] = step(SYS3 , 50);
          f igure(2);
          plot(t1, x1, t2, x2, t3, x3);
          xlabel(′ čas t′ )
          ylabel(′ hodnota y′ )
    nebo:
          subplot(3, 1, 1)
          plot(t1, x1,′ b′ );
          axis([01002]);
          gridon;
          title(′ přechodová funkce č. 1′ )
          subplot(3, 1, 2)
          plot(t2, x2,′ g ′ );
          axis([0600.6]);
          gridon;
          title(′ přechodová funkce č. 2′ )
          subplot(3, 1, 3)
          plot(t3, x3,′ r′ );
          gridof f ;
          title(′ přechodová funkce č. 3′ )




                                              156
```

### S15-P157

**Zdroj:** `Skripta.pdf` — strana 157/185.

```text
Výsledek:   příkaz plot




            příkaz subplot




                             157
```

[image/graph] Nahoře výsledek plot: tři přechodové křivky ve společné ose s různými ustálenými hodnotami. Dole subplot: tytéž odezvy v samostatných panelech pod sebou, první rostoucí, druhá s překmitem, třetí pomalu rostoucí.

### S15-P158

**Zdroj:** `Skripta.pdf` — strana 158/185.

```text
9.24    Zobrazení pomocí spektra
    Pokud chceme zobrazit pouze číselné hodnoty místo spojitého obrazu, použijeme příkaz stem.



Příklad: X(1 : 5) = 0
         X(6 : 15) = 1
         X(16 : 25) = 2
         stem(X)
Výsledek:




    Porovnejte tento výsledek s výsledkem, který by dal příkaz plot (X).


9.25    Zobrazení podle lichoběžníkového pravidla
     Podle lichoběžníkového pravidla platí, že pokud máme diskrétní hodnoty, tak dokud nepřijde
další hodnota, výstup nám drží hodnotu příchozí.

    Pro zobrazování podle tohoto pravidla použijeme příkaz stairs (schody).

                                               158
```

[image/graph] Stem graf diskrétních hodnot X(1:5)=0, X(6:15)=1, X(16:25)=2. Svislé úsečky s otevřenými kružnicemi na hodnotách, vodorovná osa indexů do 25.

### S15-P159

**Zdroj:** `Skripta.pdf` — strana 159/185.

```text
Příklad: X(1 : 5) = 0
         X(6 : 15) = 1
         X(16 : 25) = 2
         stairs(X)
Výsledek:




    Porovnejte tento výsledek s výsledky, které by daly příkazy plot (X) a stem (X).



9.26    Návrh zpětné vazby s kompenzátorem

    Pro řešení návrhu zpětné vazby s kompenzátorem v soustavě s jedním vstupem a jedním výstupem
(SISO) je v Matlabu k dispozici nástroj nazvaný „Root Locus Editor for Open Loop“. Nástroj lze
vyvolat příkazem rltool zadaným do příkazového okna. po spuštění se zobrazí toto okno:

                                               159
```

[image/graph] Stairs graf týchž hodnot: schody z 0 na 1 při indexu 6, z 1 na 2 při indexu 16, konstantní úseky mezi skoky.

### S15-P160

**Zdroj:** `Skripta.pdf` — strana 160/185.

```text
Zadání je ve tvaru:
rltool(SYS )                   – kde SYS je zadaný přenos (pomocí ss, tf nebo zpk)
nebo
rltool(SYS , COM P )       – kde COMP je hodnota kompenzátoru (pomocí ss, tf nebo zpk).
                           Pozor, nestačí pouze hodnota zesílení.
    Zadaný přenos SYS se nahradí za P (zadání H, F je vysvětleno dále).

                                     Jsou dvě možnosti zapojení kompenzátoru, a to buď do přímé
                                větve nebo do zpětné vazby (viz obr. 9.1)

                                     Pro zadávání jedné z těchto dvou možností je:
                                     LocationFlag = 1         Poloha kompenzátoru v přímé větvi
                                (nastaveno jako default)
                                     LocationFlag = 2        Poloha kompenzátoru ve zpětné vazbě

                                     V tomto případě se zadání provádí:
                                     rltool (SYS, COMP, LocationFlag)
 obr. 9.1: zapojení kompenz.



                                  Lze také definovat, zda se jedná o kladnou nebo zápornou
zpětnou vazbu - nastaví se pomocí parametru FeedbackSign. Pokud nastavíme do této proměnné

                                                160
```

[image/graph] Horní anotovaný snímek Root Locus Design (rltool): šipky popisují nabídky importu, ovládání zobrazení, kompenzátor, typ zpětné vazby, póly/nuly a plochu kořenového hodografu. Obr. 9.1: dva blokové diagramy umístění kompenzátoru v přímé větvi nebo ve zpětné vazbě; žlutý kompenzační blok, zelený model a sumační uzel. Drobné popisky UI nejsou plně čitelné z náhledu.

### S15-P161

**Zdroj:** `Skripta.pdf` — strana 161/185.

```text
hodnotu –1, máme zápornou zpětnou vazbu (která je nastavena default), v případě hodnoty +1
dostáváme kladnou zpětnou vazbu.


V tomto případě se zadání provádí: rltool (SYS, COMP, LocationFlag, FeedbackSign)


     Jedna z možností je otevřít pouze rltool bez jakýchkoliv parametrů, kde parametry můžeme
nastavit až přes menu. Proto si nejprve navolíme přenosy (pomocí ss, tf nebo zpk). Otevřeme rltool
a v menu File – Import model . . . (Ctrl + I) můžeme dosadit za P , H nebo F námi zadané přenosy.
Můžeme zde též nastavit kompenzátor v menu Tolls – Edit Compensator . . . , kde zadáme nuly (zero)
a póly (pole). Hodnotu zesílení můžeme zadat přímo v okně Root Locus Design, stejně jako nastavení
kladné nebo záporné zpětné vazby. Můžeme si zde také nechat vykreslit přechodovou funkci (‘step’),
přechodovou (váhovou) funkci (‘impulse’), logaritmicko amplitudovou a fázovou charakteristiku
(‘bode’) nebo frekvenční charakteristiku v komplexní rovině (‘nyquist’) a další, které nepoužijeme.



Příklad: Bs = [1, 2] ;
         As = [1, 2, 1] ;
         SYS = tf (Bs, As);
         COMP = tf (2, 1);
         LocationF lag = 2;
         F eedbackSign = −1;
         rltool(SYS , COMP , LocationF lag, F eedbackSign)
Výsledek:




                                               161
```

[image/graph] Výsledek rltool: okno Root Locus Design: SYS, modrý uzavřený oválný kořenový hodograf v komplexní rovině, panely parametrů a schéma zpětné vazby v horní části.

### S15-P162

**Zdroj:** `Skripta.pdf` — strana 162/185.

```text
9.27      Bloková algebra
     Blokovými schématy vyjadřujeme vazby mezi dílčími – samostatnými systémy, které se vzájemně
ovlivňují a vytvářejí složitý dynamický celek.

     Systém úprav vedoucí k vyjádření dynamických vlastností těchto celků označujeme jako blokovou
algebru.

     Máme několik základních schémat, která umí Matlab velice jednoduše vyřešit, avšak rozklad na
tyto základní prvky musíme učinit sami.

Zpětná vazba




                                     obr. 9.2: Záporná zpětná vazba 1



     Vyjádření záporné zpětné vazby v Matlabu se provede pomocí příkazu FEEDBACK.




           obr. 9.3: Záporná zpětná vazba 2                    obr. 9.4: Záporná zpětná vazba 3

Zadání:

a) pro obr. 9.2       SYS = FEEDBACK(SYS1, SYS2)
b) pro obr. 9.3       SYS = FEEDBACK(G, 1)
c) pro obr. 9.4       SYS = FEEDBACK(1, G)




                                     obr. 9.5: Kladná zpětná vazba 4



     Vyjádření kladné zpětné vazby v Matlabu se provede pomocí příkazu FEEDBACK.

Zadání:

                                                   162
```

[image/graph] Obr. 9.2: záporná zpětná vazba SYS1 v přímé větvi, SYS2 ve zpětné. Obr. 9.3: G v přímé, jednotková zpětná vazba. Obr. 9.4: jednotková přímá, G ve zpětné větvi. Obr. 9.5: kladná zpětná vazba SYS1/SYS2. Příslušné volání FEEDBACK je uvedeno pod grafy.

### S15-P163

**Zdroj:** `Skripta.pdf` — strana 163/185.

```text
a) pro obr. 9.5                SYS = FEEDBACK(SYS1, −SYS2)
   Obdobně totéž, ale pro kladnou zpětnou vazbu dle obrázků
b) pro obr. 9.3                SYS = FEEDBACK(G, −1)
c) pro obr. 9.4                SYS = FEEDBACK(1, −G)

Sériové zapojení




                             obr. 9.6: Blokové schéma sériové zapojení


Zadání:
                            SY S = SERIES(SY S1, SY S2)

Paralelní zapojení




                            obr. 9.7: Blokové schéma paralelní zapojení


Zadání:
                          SY S = P ARALLEL(SY S1, SY S2)

V případě sčítacího místa s mínusy se zadání provádí pomocí –SYS1 (případně –SYS2)


Příklad: SYS1 = TF([2 1],[1 2 1]);
          SYS2 = TF([5],[1 5 6]);
          SYS_ZV = FEEDBACK (SYS1, SYS2)
          SYS_ZV_1 = FEEDBACK (SYS1, 1)
          SYS_ZV_2 = FEEDBACK (1, SYS2)
          SYS_SER = SERIES (SYS1, SYS2)
          SYS_PAR = PARALLEL (SYS1, SYS2)

                                               163
```

[image/graph] Obr. 9.6: série u→sys1→sys2→y. Obr. 9.7: paralelní větvení vstupu u do sys1 a sys2, součet výstupů→y. Funkce SERIES a PARALLEL.

### S15-P164

**Zdroj:** `Skripta.pdf` — strana 164/185.

```text
Výsledek:     Tranfer Function:        SYS_ZV
                    ∧        ∧
                  2s 3 + 11s 2 + 17s + 6
              s 4 + 7s∧ 3 + 17s∧ 2 + 27s + 11
               ∧


              Tranfer Function:          SYS_ZV_1
                  2s + 1
              s∧ 2 + 4s + 2

              Tranfer Function:          SYS_ZV_2
               s∧ 2 + 5s + 6
              s∧ 2 + 5s + 11

              Tranfer Function:       SYS_SER
                         10s + 5
              s 4 + 7s 3 + 17s∧ 2 + 17s + 6
               ∧       ∧


              Tranfer Function:         SYS_PAR
                 2s∧ 3 + 16s∧ 2 + 27s + 11
              s∧ 4 + 7s∧ 3 + 17s∧ 2 + 17s + 6



Příklad:

Postupným zjednodušováním systému dokážeme jednoduše určit jeho výsledný přenos pomocí
vzniklých rovnic.

           s+2                    s+2                 2               s+1
S1 =                  S2 =                     S3 =            S4 =
       s2 + 2s + 1           s2 + 2s + 1              s                s

       4s2 + 2s + 1                  1                          s+1
S5 =                  S6 =                            S7 =
          s2 + s             s2 + 1.92s + 0.16               s2 + 5s + 6




                                   obr. 9.8: Bloková algebra krok 1

                                                164
```

[image/graph] Obr. 9.8: počáteční složitý blokový systém S1 až S7 s několika součtovými uzly; horní cesta S1→S2 s paralelním S4, pak zpětná vazba S3/S5; spodní smyčka obsahuje S6 a S7. Přenosy S1…S7 jsou nad obrázkem.

### S15-P165

**Zdroj:** `Skripta.pdf` — strana 165/185.

```text
     Úpravou systémů S3 a S5 vyřešíme zpětnou vazbu a vzniká kombinovaný systém A. Úpravou
S2 vyřešíme sériové spojení s S1 (proto název systému S12) a oddělíme si systém S1. Dle obrázku
dostaneme:




                                  obr. 9.9: Bloková algebra krok 2


                                                  S3
                                        A=
                                              1 + S3 ∗ S5
                                         S12 = S1 ∗ S2


     Dále si vyřešíme prostý součet systémů S4 a S12, který nám vznikl úpravou na S12. Vzniká nový
systém B a nový obrázek systému:




                                  obr. 9.10: Bloková algebra krok 3



                                          B = S4 + S12


    Hned na první pohled se nabízí násobení dvou systémů B a A a vzniká nový systém C prostým
násobením.

                                                165
```

[image/graph] Obr. 9.9: S3 a S5 nahrazeny A=S3/(1+S3·S5), série S1,S2 nahrazena S12=S1·S2; odbočka S1 zůstává. Obr. 9.10: S4 a S12 sečteny do B=S4+S12, následuje A, spodní vazba nezměněna.

### S15-P166

**Zdroj:** `Skripta.pdf` — strana 166/185.

```text
                                 obr. 9.11: Bloková algebra krok 4



                                           C=B∗A


     Provedeme mezikrok abychom si upravili propojení systému S6 a šlo s ním dál pracovat. Jen se
vizuálně změní zapojení, bez změny rovnic.




                                 obr. 9.12: Bloková algebra krok 5



     Následkem předchozího zjednodušení můžeme spolu vynásobit systémy S1 a S6 a vytvořit nový
systém D. Zároveň si upravíme zpětnovazební zapojení spodního systému S6 a vyvoříme nový systém
E.




                                 obr. 9.13: Bloková algebra krok 6

                                               166
```

[image/graph] Obr. 9.11: C=B·A v horní větvi. Obr. 9.12: vizuální přeskupení spodní smyčky s duplikovaným blokem S6. Obr. 9.13: D=S1·S6 a E=1/(1+S6), horní C a dolní série S7,E.

### S15-P167

**Zdroj:** `Skripta.pdf` — strana 167/185.

```text
                                          D = S1 ∗ S6
                                                   1
                                          E=
                                                1 + S6


    Upravíme si vizuálně zpětnou vazbu za C systémem. a vynásobíme spolu systémy S7 a E, tím
vznikne nový systém F.




                                 obr. 9.14: Bloková algebra krok 7




                                          F = S1 ∗ S6



     Nyní sloučíme vstupy do spodního sumárního uzlu. Pozor vstup za D systémem je negovaný při
vstupu do uzlu, proto se nebude sčítat, ale odčítat. Vznikne nový systém G.




                                 obr. 9.15: Bloková algebra krok 8




                                          G=C−D



    Jednoduchým násobením zjednodušíme systémy G a F. Vznikne nový systém H.

                                               167
```

[image/graph] Obr. 9.14: přeskupení zpětné vazby C a dolní blok F (série předchozích bloků); obr. 9.15: slučuje C a D do G=C−D, dolní smyčka s F. Pozor na možný nesoulad textu, vzorce a příkazu MATLAB u F; viz s. 167–168.

**Poznámka ke zdroji:** Ve výkladu redukce bloků je slovně uvedeno spojení S7 a E, ale zobrazený vzorec F je S1·S6; viz také příkazy na s. 168. Ponecháno bez rozhodnutí, který zápis autor zamýšlel.

### S15-P168

**Zdroj:** `Skripta.pdf` — strana 168/185.

```text
                                 obr. 9.16: Bloková algebra krok 9


                                           H=G∗F

    Upravíme zpětnovazební zapojení systému H a vyvoříme nový systém I. Pozor na znaménko
mínus ve jmenovateli. Vnikne nám velmi jednoduchý obvod ja je vidět na obrázku.




                                 obr. 9.17: Bloková algebra krok 10

                                                 1
                                           I=
                                                1−H

     Nabízí se tedy násobení dvou systémů I a C a vzniká nový systém J prostým násobením. Vznikne
výsledná funkce J, která jde sestavit postupným dosazováním výrazů, které jsme zjednodušovali. My
jsme však schopni velmi jednoduše zapsat tyto rovnice do Matlabu pro výpočet přenosu.


Zadání v Matlabu: S1 = TF ([1 2],[1 2 1]);
                    S2 = TF ([3],[1 2]);
                    S3 = TF ([2],[1 0]);
                    S4 = TF ([1 1],[1 0]);
                    S5 = TF ([4 2 1],[1 1 0]);
                    S6 = TF ([1],[1 1.92 0.16]);
                    S7 = TF ([1 1],[1 5 6]);
                    A = FEEDBACK (S3,S5)
                    S12 = SERIES (S1,S2);
                    B = PARALLEL (S12,S4);
                    C = SERIES (A,B);
                    D = SERIES (S1,S6);
                    E = FEEDBACK (1,S6);
                    F = SERIES (S7,E);
                    G = PARALLEL (C,-D);
                    H = SERIES (G,F);
                    I = FEEDBACK (1,-H);
                    J = SERIES (I,C);

                                                168
```

[image/graph] Obr. 9.16: G a F nahrazeny H=G·F ve zpětné vazbě, horní C. Obr. 9.17: smyčka nahrazena I=1/(1−H), série I→C, výsledný přenos J. Dole úplný MATLAB postup.

### S15-P169

**Zdroj:** `Skripta.pdf` — strana 169/185.

```text
    Zde je popsán jeden konkrétní příklad řešení Blokové Algebry. Pro lepší orientaci je vhodné
vyzkoušet příklad v Matlabu i v Simulinku. Tak se nejlépe pozná, že výsledný přenos je ve všech
bodech řešení příkladu stejný. Výsledná funkce J bude relativně nepřehledná (v čitateli s21 a ve
jmenovateli s22 ). Pokud zapojíte první a poslední obrázek s příslušnými přenosy, bude se přechodová
funkce ve vyšších časech lišit. To je způsobeno zaokrouhlováním Matlabu ve výsledném přenosu J.

9.28      Převod spojitého přenosu na diskrétní
      V praxi se většinou nevyskytují Spojité systémy, ale většinou se jedná o Diskrétní systémy. Zde
je tento systém vzorkován v určitých časových intervalech (toto se v systému projeví jako vzorkovací
čas Ts). Matlab nám dává možnost volby několika metod přenosu:

Metody:       'zoh'             zero-order hold - přidržení nulového řádu
              'foh'             first-order hold - trojúhelníková aproximace
              'tustin'          vícelineární Tustinova aproximace
              'prewarp'         Tustinova aproximace s frekvenční překroucením
              'matched'         metoda párování póly-nuly

V Matlabu se používá funkce C2D “Continuous to Diskret system”

Zadání:       SYS = C2D(SYS1, Ts)                     Ts ... je vzorkovací čas

              nebo

              SYS = C2D(SYS, Ts, method)              method ... je zvolená metoda


Příklad: SYS1 = TF([1 2],[1 2 1]);
          SYS = C2D (SYS1, 0.1)


Výsledek:     Tranfer Function:
               0.09984z − 0.08173
              s∧ 2 − 1.81z + 0.8187

              Sampling time: 0.1


9.29      Změna vzorkovacího času u diskrétního přenosu
    Pokud již máme zadaný Diskrétní přenos a chceme změnit vzorkovací čas, použijeme funkci D2D
„Discret to Descret“.

Zadání:       SYS1 = D2D(SYS, Ts)


Příklad: SYS1 = TF([1 2],[1 5 6]);
          SYS = C2D (SYS1, 0.1)
          SYS = D2D (SYS, 0.05)

                                                169
```

### S15-P170

**Zdroj:** `Skripta.pdf` — strana 170/185.

```text
Výsledek:     Tranfer Function:
               0.08639z − 0.07073
              z ∧ 2 − 1.56z + 0.6065

              Sampling time: 0.1

              Tranfer Function:
               0.08639z − 0.07073
              z ∧ 2 − 1.56z + 0.6065

              Sampling time: 0.05


Tato funkce nelze použít u vícenásobných kořenů.

9.30      Převod diskrétního přenosu na spojitý
    Pokud máme zadaný nějaký Diskrétní přenos a potřebujeme z něj zjistit Spojitý přenos, použijeme
funkci D2C „Discret to Continuous system“.
Matlab nám dává možnost volby několika metod přenosu:


Metody:       'zoh'               zero-order hold - přidržení nulového řádu
              'tustin'            vícelineární Tustinova aproximace
              'prewarp'           Tustinova aproximace s frekvenční překroucením
              'matched'           metoda párování póly-nuly (pouze pro systémy SISO)


Zadání:       SYS = D2C(SYS1)

              nebo

              SYS = D2C(SYS1, method)                 method ... je zvolená metoda



Příklad: SYS1 = TF ([1 0.2],[1 0.1 0.5], 0.1)
          SYS = D2C (SYS1)



Výsledek:     Tranfer Function:
                   z − 0.2
               ∧
              z 2 − 0.1z + 0.5

              Sampling time: 0.1

              Tranfer Function:
                  75.45s − 2.11e004
               ∧
              s 2 − 69.31s + 2.815e004
                                                170
```

[image/graph] Vysázené diskrétní/spojité obrazové přenosy a výsledky D2C; koeficienty a vzorkovací časy v textu.

### S15-P171

**Zdroj:** `Skripta.pdf` — strana 171/185.

```text
9.31      Specifikace diskrétního přenosu v DSP formátu

                                    B(z)   b1 + b2 .z −1 + · · · + bn+1 .z −n
                         H(z) =          =                                                  (9.17)
                                    A(z)   1 + a2 .z −1 + · · · + an+1 .z −n

    DSP – zpracování digitálního signálu. K tomu se používá funkce FILT. Tato funkce umožňuje
zadat Diskrétní přenos v zadávání pomocí z −1 (přičemž z −1 = q).


Zadání:       SYS = FILT(Bz, Az, Ts)                   kde Ts ... je vzorkovací čas
                                                           Az ... je polynom jmenovatele
                                                           Bz ... je polynom čitatele


Příklad: Bz = [1 0.5];
          Az = [1 0.2 0.1];
          SYS = FILT (Bz, Az, 0.1)


Výsledek:     Tranfer Function:
                    1 + 0.5z ∧ − 1
              1 + 0.2z ∧ − 1 + 0.1z ∧ − 2

              Sampling time: 0.1


9.32      Zadání diskrétního přenosu pomocí funkce TF

                                    B(z)     bm .z m + · · · + b1 .z + b0
                          F (z) =        = r                                                (9.18)
                                    A(z)  z .(an .z n + · · · + a1 .z + a0 )

Pro zadání Diskrétního přenosu můžeme použít funkci TF, kterou jsme již používali dříve, zde ovšem
přidáme jeden parametr navíc, kterým je vzorkovací čas Ts.


Zadání:       SYS = TF(Bz, Az, Ts)


Příklad: Bz = [1 0.2]
          Az = [1 0.2 0.1]
          SYS = TF (Bz, Az, 0.1)


Výsledek:     Tranfer Function:
                   z + 0.2
               ∧
              z 2 + 0.2z + 0.1

              Sampling time: 0.1

                                                 171
```

[image/graph] Vysázené zlomky DSP formátu a TF, rovnice 9.17–9.18, příklady přenosů s časem 0,1 v textu.

### S15-P172

**Zdroj:** `Skripta.pdf` — strana 172/185.

```text
9.33      Zadání diskrétního přenosu pomocí funkce SS

                                     x[n + 1] = Ax[n] + Bu[n]                             (9.19)
                                      y[n] = Cx[n] + Du[n]                                (9.20)

Pro zadání Diskrétního stavového popisu můžeme použít funkci SS, kde zadáme navíc vzorkovací čas
Ts.


Zadání:       SYS = SS(A, B, C, D, Ts)                 kde Ts ... je vzorkovací čas


Příklad: A = [0.8 -0.09; 0.09 0.99];
          B = [0.09; 0.005];
          C = [12];
          D = [0];
          SYS = SS(A, B, C, D, 0.1)


Výsledek:     a=
                                                  x1                 x2
                                x1                0.8                -0.09
                                x2                0.09               0.99
              b=
                                                  u1
                                x1                0.09
                                x2                0.005
              c=
                                                  x1                 x2
                                y1                1                  2
              b=
                                                  u1
                                y1                0

              Sampling time: 0.1
              Discrete-time model.



9.34      Zadání diskrétního přenosu pomocí funkce ZPK

                                N (z)      (z − n1 ).(z − n2 ) . . . (z − nn )
                       H(z) =         = K.                                                (9.21)
                                P (z)      (z − p1 ).(z − p2 ) . . . (z − pn )

Pro zadání Diskrétní přechodové funkce můžeme použít funkci ZPK, kde zadáme navíc vzorkovací
čas Ts.

                                                172
```

### S15-P173

**Zdroj:** `Skripta.pdf` — strana 173/185.

```text
Zadání:       SYS = ZPK(N, P, K, Ts)                kde Ts ... je vzorkovací čas



Příklad: N = [0.8];
          P = [0.94; 0.94];
          K = 0.1;
          Ts = 0.1;
          SYS = ZPK (N, P, K ,Ts)


Výsledek:     Zero/pole/gain:
              0.1(z − 0.8)
              (z − 0.94)∧ 2

              Sampling time: 0.1


9.35      Zadání náhodných hodnot
     Pokud mluvíme o náhodných procesech a o šumu, který je s tímto procesem spojen, musíme
nejprve definovat tento náhodný proces (resp. šum). V Matlabu k tomu slouží funkce randn.


Zadání:       Y = randn(m, n)        kde m,n ... je počet řádků (resp. sloupců) v proměnné Y



Příklad: Y = randn (100,1)

Matlab vypíše matici hodnot o 100 řádcích a jednom sloupci. Pokud se chceme podívat jak tento
signál vypadá, použijeme funkci PLOT (Y).

9.36      Výpočet střední hodnoty

                                                  N
                                              1 X
                                         x̄ =       xi                                     (9.22)
                                              N i=1


Pokud chceme spočítat střední hodnotu, použijeme funkci MEAN. Tato funkce spočítá střední hodnotu
ve všech sloupcích matice.


Zadání:       STH = MEAN(Y)



Příklad: Y = [5 25 12; 6 64 19; 8 54 15; 1 23 17; 2 35 15]
          STH = MEAN (Y)

                                              173
```

### S15-P174

**Zdroj:** `Skripta.pdf` — strana 174/185.

```text
Výsledek:    Y=
                              5                  25                        12
                              6                  64                        19
                              8                  54                        15
                              1                  23                        17
                              2                  35                        15

             STH =
                              4.4000             40.2000                   15.6000


9.37      Směrodatná odchylka, rozptyl

                                                                       1
                                               N
                                                                   !
                                          1    X                       2
                                  s=              (xi − x̄i )2                               (9.23)
                                        N − 1 i=1
                                                                   1
                                             N
                                                               !
                                          1  X                     2
                                   s=           (xi − x̄i )2                                 (9.24)
                                          N i=1

Pokud chceme spočítat hodnotu rozptylu σ, použijeme funkci STD, a to buď dle vzorce 9.23 nebo
9.24.


Zadání:      S = STD(X, Flag)           kde Flag je typ 0 pro vzorec 9.23, typ 1 pro vzorec 9.24


Příklad: Y = [5 25 12; 6 64 19; 8 54 15; 1 23 17; 2 35 15];
          S = STD (Y)


Výsledek:    S=
                              2.8810             18.1025                   2.6077


    Rozptyl je směrodatná odchylka na druhou, proto pro jeho výpočet použijeme pouze jednoduché
vyjádření.


Příklad: Rozptyl1 = S(1,1)^2               V závorce je zadán první °ádek a první sloupec matice
          Rozptyl2 = S(1,2)^2              V závorce je zadán první °ádek a druhý sloupec matice
          Rozptyl3 = S(1,3)^2               V závorce je zadán první °ádek a t°etí sloupec matice


Výsledek:    Rozptyl1 =
                              8.3000
             Rozptyl2 =

                                               174
```

[image/graph] Vysázené dva vzorce směrodatné odchylky: jmenovatel N−1 nebo N, odmocnina ze sumy čtverců odchylek od průměru. Příklad STD a rozptyl jako druhá mocnina.

### S15-P175

**Zdroj:** `Skripta.pdf` — strana 175/185.

```text
                                      327.7000
                Rozptyl3 =
                                      6.8000




9.38      Vzájemná kovariance

                  N −l
              1 X
    cxy =              [(x (k)) − x̄)) . (y (k + l)) − ȳ)]    l = 0, 1, 2...N − 1; τ = K.Tv   (9.25)
            N − l k=1

V Matlabu můžeme použít pro výpočet vzájemné kovariance funkci XCOV, tento příkaz se dá použít
i pro výpočet autokovarianční funkce.

     Při použití funkce XCOV má vektor X velikost Nx, a vektor Y velikost Ny (kde Nx > Ny). Potom
výsledný vektor bude mít rozměr 2 ∗ N x − 1.

     Autokovarianční funkce ukazuje pravděpodobnost toho, že stochastický signál x(k) vztažený ke
střední hodnotě, který má v t1 hodnotu x1, bude mít v t1 + τ hodnotu x1.


Zadání:         C = XCOV(X, Y,′ coeff ′ )

                nebo

                C = XCOV(X, X,′ coeff ′ )          ... pro autokovarianční funkci



Příklad: Y = randn (30,1);
          X = randn (30,1);
          C = XCOV (X, Y, 'coeff');


9.39      Vzájemná korelace

                               N −l
                            1 X
                    Rxy =         x(k).y(k + l)         l = 0, 1, 2...N − 1; τ = K.Tv          (9.26)
                            N k=1


V Matlabu můžeme použít pro výpočet vzájemné korelace funkci XCORR, tento příkaz se dá použít
i pro výpočet autokorelační funkce.

    Při použití funkce XCORR má vektor X velikost Nx, a vektor Y velikost Ny (kde Nx > Ny).
Potom výsledný vektor bude mít rozměr 2 ∗ N x − 1.

    Autokorelační funkce ukazuje pravděpodobnost toho, že stochastický signál x(k) , který má v t1
hodnotu x1, bude mít v t1 + τ hodnotu x1.

                                                    175
```

### S15-P176

**Zdroj:** `Skripta.pdf` — strana 176/185.

```text
Zadání:       R = XCORR(X, Y,′ coeff ′ )

              nebo

              R = XCORR(X, X,′ coeff ′ ) ... pro autokorelační funkci


Příklad: Y = randn (30,1);
          X = randn (30,1);
          R = XCORR (X, Y, 'coeff');


9.40      Dvojrozměrná vzájemná korelace
V Matlabu se použije funkce XCORR2, která vrátí křížovou korelaci matice X a Y beze změny
měřítka. Tzn. vektor X má velikost Nx, a vektor Y velikost Ny. Potom výsledný vektor bude mít
rozměr N x + N y − 1.

    XCORR2 je dvojrozměrná verze XCORR.


Zadání:       R = XCORR2(X, Y);

              nebo

              R = XCORR2(X, X);                ... pro autokorelační funkci


Příklad: Y = randn (30,1);
          X = randn (30,1);
          R = XCORR2 (X, Y);


9.41      Výpočet kovarianční matice
Kovarianční matice má podobu:
           N                     N                                  N
       1 X              2     1 X                                1 X
              (xi − x̄)             (xi − x̄).(yi − ȳ)   ...          (xi − x̄).(zi − z̄)
       N i=1                  N i=1                              N i=1
       N                             N                              N
    1 X                           1 X                            1 X
          (yi − ȳ).(xi − x̄)           (yi − ȳ)2        ...          (yi − ȳ).(zi − z̄)
    N i=1                        N i=1                           N i=1
               .                         .                 .                .                (9.27)
               .                         .                   .              .
               .                         .                     .            .
       N                         N                                      N
    1 X                       1 X                                    1 X
          (zi − z̄).(xi − x̄)       (zi − z̄).(yi − ȳ)   ...              (zi − z̄)2
    N i=1                     N i=1                                 N i=1
Kovarianční matice spočítá hodnoty stochastických signálů vztažených ke střední hodnotě.

K tomu slouží v Matlabu funkce COV.

                                                176
```

[image/graph] Vysázená kovarianční matice 9.27, diagonála průměry čtverců odchylek, mimodiagonální položky průměry součinů odchylek dvou veličin; pod ní funkce COV.

### S15-P177

**Zdroj:** `Skripta.pdf` — strana 177/185.

```text
Při zadávání můžeme posuzovat pouze dvě proměnné, proto pokud potřebujeme porovnat více signálů,
musíme tyto signály vložit do jedné proměnné. Funkce COV tyto signály v jedné proměnné porovná
mezi sebou.



Zadání:       C = COV(X)



9.42      Matice korelačních koeficientů
Funkce CORRCOEF vrací matici korelačních koeficientů propočítaných z vstupní matice, jejíž řádky
jsou zkoumány a jejíž sloupce jsou proměnné.

Pokud C = COV (X), pak CORRCOEF (X) je matice, jejíž elementy (i, j) jsou
                                                   C(i, j)
                             CORRCOEF (i, j) = p
                                                C(i, i) ∗ C(j, j)



Zadání:       C = CORRCOEF(X)



9.43      Výstupní a stavová kovariance systému s bílým šumem
COVAR spočítá stacionární Kovarianci výstupu y u modelu LTI SYS řízeného Gaussovým bílým
šumem vstupu w. Tato funkce pracuje zároveň se spojitým a diskrétním časem.

P = covar(sys, W) vrací ustálenou hodnotu Kovariance výstupu.



Zadání:       [P, Q] = COVAR(SYS, W)            kde... W je intenzita bílého šumu
                                                       SYS je zadaný diskrétní přenos



Příklad: SYS = TF([2 1],[1 0.2 0.5],0.1)
          P = COVAR(SYS,5)



Výsledek:     Tranfer Function:
                     2z + 1
              z ∧ 2 + 0.2z + 0.5

              Sampling time: 0.1

              P=
                   30.3167

                                              177
```

[image/graph] Vysázený vzorec CORRCOEF(i,j)=C(i,j)/sqrt(C(i,i)*C(j,j)), příklad COVAR s diskrétním přenosem a výstupem P=30.3167.

### S15-P178

**Zdroj:** `Skripta.pdf` — strana 178/185.

```text
9.44      Diskrétní identifikace pomocí modelu ARX
ARX (AutoRegresive eXogenous) - odhaduje parametry modelu ARX nebo AR. Parametry ARX
modelu mají strukturu:
                           A(q).y(t) = B(q).u(t − nk) + e(t)                    (9.28)
Při zadávání do Matlabu použijeme th = arx(z, nn), kde th (theta) vrátí hodnoty odhadu modelu
ARX, z = [y, u], kde y je výstupní vektor a u je vstupní vektor, nn = [na nb nk], kde na je stupeň
polynomu A, nb je stupeň polynomu B a nk je vždy rovno jedné.


Zadání:       Z = [Y, U]
              NN = [na, nb, 1]
              TH = ARX(Z, NN)


Jestliže vypočteme matici th musíme jí převést na obrazový přenos s určitým vzorkovacím časem. Pro
tuto operaci použijeme funkci th2arx („theta to arx“).


Zadání:       [A, B] = th2arx(TH)
              SYS = TF(B, A, Ts)              kde T je vzorkovací čas


9.45      Diskrétní identifikace pomocí modelu ARMAX
ARMAX (AutoRegresive Moving Average eXogenous) - odhaduje parametry modelu ARMAX nebo
ARMA. Parametry ARMAX modelu mají strukturu:
                               A(q).y(t) = B(q).u(t − nk) + e(t)                            (9.29)
Při zadávání do Matlabu použijeme th = armax(z, nn), kde th (theta) vrátí hodnoty odhadu modelu
ARMAX, z = [y, u], kde y je výstupní vektor a u je vstupní vektor, nn = [na nb nc nk], kde na je
stupeň polynomu A, nb je stupeň polynomu B, nc je stupeň polynomu C a nk je vždy rovno jedné.


Zadání:       Z = [Y, U]
              NN = [na, nb, nc, 1]
              TH = ARMAX(Z, NN)


Jestliže vypočteme matici th musíme jí převést na obrazový přenos s určitým vzorkovacím časem. Pro
tuto operaci použijeme funkci th2arx („theta to arx“).


Zadání:       [A, B, C] = th2arx(TH)
              SYS1 = TF(B, A, Ts)             kde T je vzorkovací čas
              SYS2 = TF(C, A, Ts)             kde T je vzorkovací čas




                                               178
```

### S15-P179

**Zdroj:** `Skripta.pdf` — strana 179/185.

```text
Seznam obrázků
 2.1   Příklad binární relace . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .   19

 2.2   Příklad systému . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .    20

 2.3   Okolí systému S . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .    22

 3.1   Implicitní funkce . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .    27

 3.2   Funkční měnič . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .      28

 3.3   Diskrétní integrátor . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .   28

 3.4   NAND prvek . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .       29

 3.5   Povolené a nepovolené spojení prvků . . . . . . . . . . . . . . . . . . . . . . . . . .      32

 3.6   Uskutečnění přechodu Petriho sítě . . . . . . . . . . . . . . . . . . . . . . . . . . .      33

 3.7   Prioritní přechody . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .   34

 3.8   Ohraničená, konzervativní síť . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .    34

 3.9   Nezávislé přechody . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .     35

 3.10 Konfliktní přechody . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .     35

 4.1   Schéma zapojení invertoru . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .      37

 4.2   Schématická značka invertoru . . . . . . . . . . . . . . . . . . . . . . . . . . . . .       37

 4.3   Schéma zapojení sumátoru . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .       38

 4.4   Schématická značka sumátoru . . . . . . . . . . . . . . . . . . . . . . . . . . . . .        38

 4.5   Schéma zapojení integrátoru . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .      38

 4.6   Schématická značka integrátoru . . . . . . . . . . . . . . . . . . . . . . . . . . . .       38

 4.7   Schéma zapojení derivátoru . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .     39

 4.8   Schématická značka derivátoru . . . . . . . . . . . . . . . . . . . . . . . . . . . . .      39

 4.9   Schéma zapojení násobení konstantou. . . . . . . . . . . . . . . . . . . . . . . . . .       40

 4.10 Schématická značka násobení konstantou . . . . . . . . . . . . . . . . . . . . . . .          40

 4.11 Schéma zapojení dělení konstantou . . . . . . . . . . . . . . . . . . . . . . . . . . .       40

 4.12 Schématická. značka dělení konstantou . . . . . . . . . . . . . . . . . . . . . . . .         40

 4.13 Programové schéma . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .       41

                                                179
```

### S15-P180

**Zdroj:** `Skripta.pdf` — strana 180/185.

```text
4.14 Časový průběh . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .       41

4.15 Programové schéma . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .       42

4.16 . Časový průběh . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .       42

4.17 Sumátor . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .     42

4.18 Řetězec integrátorů . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .     43

4.19 Schéma se spojenými operačními bloky . . . . . . . . . . . . . . . . . . . . . . . .          43

4.20 Schéma se sloučenými sumátory . . . . . . . . . . . . . . . . . . . . . . . . . . . .         44

4.21 Potenciometr ve zpětné vazbě . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .      44

4.22 Schéma se sumačním integrátorem . . . . . . . . . . . . . . . . . . . . . . . . . . .         45

4.23 Implikátor I . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .    45

4.24 Programové schéma s nenulovými počátečními podmínkami . . . . . . . . . . . . .               45

4.25 Schéma rovnice . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .      47

4.26 Implikátor II . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .   47

4.27 Programové schéma kombinované metody . . . . . . . . . . . . . . . . . . . . . . .            49

4.28 Tlumení kola automobilu . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .       50

4.29 Násobení . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .      50

4.30 Odečítání . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .     50

4.31 Schéma spojitého systému tlumení kola automobilu . . . . . . . . . . . . . . . . . .          51

4.32 Schéma simulace homomorfního systému tlumení kola automobilu . . . . . . . . . .              51

5.1   Lexikální analyzátor . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .   52

5.2   Návrh lexikálního analyzátoru . . . . . . . . . . . . . . . . . . . . . . . . . . . . .      53

5.3   Činnost systému hromadné obsluhy . . . . . . . . . . . . . . . . . . . . . . . . . .         55

5.4   Systém hromadné obsluhy . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .        57

5.5   Krabička . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .   59

5.6   Možné stavy krabičky . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .     60

5.7   přechody mezi stavy krabičky . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .     60

5.8   Schéma sekvenčního obvodu . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .        61

                                               180
```

### S15-P181

**Zdroj:** `Skripta.pdf` — strana 181/185.

```text
5.9   Přechody mezi stavy automatu . . . . . . . . . . . . . . . . . . . . . . . . . . . . .      61

5.10 Změna stavů systému . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .      62

5.11 Reprezentace stavovým diagramem . . . . . . . . . . . . . . . . . . . . . . . . . . .        63

5.12 Reprezentace stavovým stromem . . . . . . . . . . . . . . . . . . . . . . . . . . . .        64

5.13 Rozpoznávání jazyků L1 a L2 . . . . . . . . . . . . . . . . . . . . . . . . . . . . .        66

5.14 Stavový diagram automatu . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .       67

5.15 Stavový diagram rozkladu R1 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .      69

6.1   Stavový diagram automatu . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .      74

6.2   Nedeterministický automat . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .     75

6.3   Stavový strom konečného automatu . . . . . . . . . . . . . . . . . . . . . . . . . . .      76

6.4   Stavové diagramy automatu . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .     77

6.5   využití KA . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .    77

6.6   Reprezentace KA grafem . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .      77

6.7   Povely přijímané konečným automatem . . . . . . . . . . . . . . . . . . . . . . . .         78

6.8   Možné stavy konečného automatu . . . . . . . . . . . . . . . . . . . . . . . . . . .        78

6.9   Možné stavy konečného automatu s označením . . . . . . . . . . . . . . . . . . . .          79

6.10 Graf konečného automatu . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .      79

6.11 Konečný automat s grafem . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .       80

7.1   Inkluze gramatik a jazyků . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .   87

7.2   Regulární automat . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .   88

7.3   Konečný automat . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .     90

7.4   Primitiva terminálů . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .   91

7.5   Trojúhelník abc . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .   92

7.6   Trojúhelník aabbcc . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .    92

7.7   Navržená primitiva . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .    93

7.8   Příklad chromozomu 1 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .      93

7.9   Příklad chromozomu 2 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .      93

                                              181
```

### S15-P182

**Zdroj:** `Skripta.pdf` — strana 182/185.

```text
7.10 Příklady telocentrických chromozómů . . . . . . . . . . . . . . . . . . . . . . . . .      94

7.11 Syntaktický popis objektu. (a) objekt (b) detail (c) primitiva . . . . . . . . . . . . .   94

7.12 Objekt opsaný gramatikou . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .     95

7.13 Gosperova křivka . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .   96

7.14 Sierpinského trojúhelník . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .   96

7.15 Kochova vločka . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .   97

7.16 první tři iterace Gosperovy křivky . . . . . . . . . . . . . . . . . . . . . . . . . . .   99

7.17 vykreslování vektoru . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 100

7.18 Výsledná Gosperova křivka . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 102

8.1   Matlab graf, vykreslení posloupnosti . . . . . . . . . . . . . . . . . . . . . . . . . . 105

8.2   Simulink library browser . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 110

8.3   Simulink Library . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 111

8.4   Simulink toolbar . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 112

8.5   Simulink status bar . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 113

8.6   Simulink sine wave . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 114

8.7   Simulink sine wave Scope 1 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 115

8.8   Simulink sine wave Scope 2 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 115

8.9   Simulink sine wave Scope 3 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 115

8.10 Simulink block properties . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 119

8.11 Simulink gain . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 120

8.12 Simulink van der Pol Equation . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 121

8.13 Simulink drop shadow . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 121

8.14 Simulink connect block 1 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 124

8.15 Simulink connect block 2 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 124

8.16 Simulink connect block 3 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 124

8.17 Simulink connect group source block 1 . . . . . . . . . . . . . . . . . . . . . . . . . 125

8.18 Simulink connect group source block 2 . . . . . . . . . . . . . . . . . . . . . . . . . 125

                                             182
```

### S15-P183

**Zdroj:** `Skripta.pdf` — strana 183/185.

```text
8.19 Simulink connect group destination block 1 . . . . . . . . . . . . . . . . . . . . . . 125

8.20 Simulink connect group destination block 2 . . . . . . . . . . . . . . . . . . . . . . 126

8.21 Simulink drawing line 1 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 126

8.22 Simulink drawing line 2 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 126

8.23 Simulink drawing line 3 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 127

8.24 Simulink drawing line 4 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 127

8.25 Simulink draw line segment 1 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 128

8.26 Simulink draw line segment 2 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 128

8.27 Simulink draw line segment 3 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 128

8.28 Simulink draw line segment 4 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 129

8.29 Simulink draw line vertex 1 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 129

8.30 Simulink draw line vertex 2 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 129

8.31 Simulink draw line vertex 3 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 129

8.32 Simulink insert block 1 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 130

8.33 Simulink insert block 1 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 130

8.34 Simulink insert block 1 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 130

8.35 Simulink convert C to F 1 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 131

8.36 Simulink convert C to F 2 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 132

8.37 Simulink modeligk system 1 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 132

8.38 Simulink modeligk system 2 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 133

8.39 Simulink modeligk system 3 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 133

9.1   zapojení kompenz. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 161

9.2   Záporná zpětná vazba 1 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 163

9.3   Záporná zpětná vazba 2 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 163

9.4   Záporná zpětná vazba 3 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 163

9.5   zpětná vazba 4 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 163

9.6   Blokové schéma sériové zapojení . . . . . . . . . . . . . . . . . . . . . . . . . . . . 164

                                              183
```

### S15-P184

**Zdroj:** `Skripta.pdf` — strana 184/185.

```text
9.7   Blokové schéma paralelní zapojení . . . . . . . . . . . . . . . . . . . . . . . . . . . 164

9.8   Bloková algebra krok 1 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 165

9.9   Bloková algebra krok 2 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 166

9.10 Bloková algebra krok 3 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 166

9.11 Bloková algebra krok 4 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 167

9.12 Bloková algebra krok 5 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 167

9.13 Bloková algebra krok 6 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 167

9.14 Bloková algebra krok 7 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 168

9.15 Bloková algebra krok 8 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 168

9.16 Bloková algebra krok 9 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 169

9.17 Bloková algebra krok 10 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 169




                                             184
```

### S15-P185

**Zdroj:** `Skripta.pdf` — strana 185/185.

```text
Seznam tabulek
 1    Charakteristiky Kendallovy klasifikace . . . . . . . . . . . . . . . . . . . . . . . . .    59

 2    Reprezentace konečného automatu tabulkou . . . . . . . . . . . . . . . . . . . . . .        63

 3    Tabulka zadání automatu A . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .     68

 4    Rozklad R0 na třídy . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .   68

 5    Rozklad R1 na třídy . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .   68

 6    Automat A/ ∼ . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .      69

 7    Tabulka normovaného automatu . . . . . . . . . . . . . . . . . . . . . . . . . . . .        69

 8    Zadání automatu . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .     70

 9    Normované tvary automatu a) b) . . . . . . . . . . . . . . . . . . . . . . . . . . . .      70

 10   Automat A1 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .    71

 11   Automat A2 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .    71

 12   Normovaný automat A1 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .      72

 13   Normovaný automat A2 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .      72

 14   Nedeterministický automat A . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .     75

 15   Tabulka přechodů . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .    80

 16   Virtual and Conditionally Virtual Blocks . . . . . . . . . . . . . . . . . . . . . . . . 116

 17   Specifying Colors Programmatically . . . . . . . . . . . . . . . . . . . . . . . . . . 122

 18   Sample Time Colors . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 122




                                              185
```

[Zpět na index](index.md)

## Kontrola přepisu

- Zpracováno 15 zdrojů, 433 fyzických stran/snímků, z toho 403 stran PDF a 30 snímků PPTX.
- Vloženo 182 stránkových popisů `[image/graph]` plus společné popisy dekorativních šablon.
- Všechny fyzické strany jsou zařazeny; textová vrstva všech stran je přenesena bez tematického krácení.
- Kontrola pokrytí je automatická na úrovni souborů a stran; přesnost všech znaků matematické sazby, všech pixelů a každé hrany složitých grafů nebyla ověřena jednotlivě. Drobné nečitelné popisky jsou označeny, přesné hodnoty bez zdrojových dat nejsou domýšleny.
- Zdrojové dokumenty zůstávají autoritativní pro přesný zápis.
