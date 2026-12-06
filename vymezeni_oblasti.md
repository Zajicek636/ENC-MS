# Vymezení oblasti projektu

**Předmět:** ENC-MS Modelování a simulace, PEF MENDELU
**Řešitel:** Bc. Radek Dvořák
**Téma:** Balení objednávek malého e-shopu

> Podklad pro požadavek cvičení „Definujte oblast a problematiku, kterou se bude váš projekt zabývat. Minimálně půl stránky A4. Výsledný popis nahrajte do odevzdávárny v UIS.“ (`SimulaceAModelovaniReadingWeek.pdf`, s. 1, S13-P001). **Stav odevzdání do UIS není ověřen.** Tento soubor je jen připravený text.

Projekt se zabývá fiktivním expedičním provozem malého internetového obchodu, který během pracovní směny průběžně přijímá objednávky. Každá objednávka musí před expedicí projít dvěma po sobě jdoucími operacemi: nejprve se zboží zabalí a potom proběhne závěrečná kontrola správnosti připravené zásilky. Na obou pracovištích pracuje omezený počet zaměstnanců. Jeden zaměstnanec se vždy věnuje jedné objednávce a po dokončení operace přebírá další. Pokud na pracovišti nikdo volný není, objednávka čeká ve frontě před tímto pracovištěm. Během směny má každý zaměstnanec obědovou pauzu; pauzy se na pracovišti střídají, takže provoz nestojí, ale pracoviště má po dobu pauzy o jednoho pracovníka méně.

Provoz má pevně daný celkový počet zaměstnanců a vedení se rozhoduje, kolik z nich přidělit k balení a kolik ke kontrole. Při příliš malém počtu baličů se objednávky hromadí před balením. Při příliš malém počtu kontrolorů jsou sice rychle zabalené, ale čekají na kontrolu. Cílem projektu je zjistit, jak rozdělení zaměstnanců ovlivňuje počet dokončených objednávek za směnu, délky front a doby čekání před oběma pracovišti, vytížení zaměstnanců a počet objednávek nedokončených do konce směny. Dále projekt hledá, kde vzniká kapacitní omezení, a navrhuje takové rozdělení, které obstojí i při zvýšeném přísunu objednávek.

Systém je modelován jako diskrétní stochastický systém hromadné obsluhy se dvěma sériově řazenými uzly obsluhy. Formální model tvoří P/T Petriho síť s místy pro čekající, zpracovávané a dokončené objednávky a s místy volných pracovníků. Simulační model je napsán v jazyce Python s knihovnou SimPy: objednávky jsou procesy a obě pracoviště jsou samostatné zdroje `Resource`. Vstupní hodnoty (intenzita příchodů, doby balení a kontroly, počet zaměstnanců, délka směny) jsou modelové předpoklady, nikoli měření skutečného obchodu. Pro každý scénář se provádí opakované simulační běhy. Skladové hospodářství, doprava a reklamace do modelu nepatří a závěry se vztahují jen k tomuto fiktivnímu systému.
