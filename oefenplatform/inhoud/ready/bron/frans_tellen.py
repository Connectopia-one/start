# -*- coding: utf-8 -*-
"""Ready Frans (eerste kennismaking): tellen tot 20 (Kim 29/11/2026)."""
from vr import mk, inv, wn
from frans_pad import L, T, uniek

TITEL = "Un, deux, trois! Tellen tot 20"
UITLEG_1 = "Tellen van 1 tot 10 in het Frans."
UITLEG_2 = "Tellen van 11 tot 20 in het Frans."

DEEL_1 = [
    mk("Hoeveel potloden zie je? Kies het Franse woord.", ["trois", "deux", "quatre", "cinq"], 0, "Je ziet 3 potloden: trois.", prent=T("potloden", 3)),
    mk("Welk getal is 'un'?", ["1", "2", "3", "7"], 0, "Un is 1. Je zegt het als 'un' met je neus."),
    mk("Hoe zeg je 2 in het Frans?", ["deux", "douze", "dix", "trois"], 0, "Deux is 2. Douze is 12 en dix is 10."),
    mk("Hoeveel appels zie je? Kies het Franse woord.", ["quatre", "quatorze", "trois", "cinq"], 0, "Je ziet 4 appels: quatre. Quatorze is 14.", prent=T("appels", 4)),
    wn("'Cinq' is 5.", True, "Cinq is 5. Je hebt cinq vingers aan één hand."),
    mk("Hoeveel gommen zie je? Kies het Franse woord.", ["cinq", "six", "sept", "quatre"], 0, "Je ziet 5 gommen: cinq.", prent=T("gommen", 5)),
    mk("Welk getal is 'six'?", ["6", "7", "5", "9"], 0, "Six is 6. Je zegt het als 'sies'."),
    mk("Hoeveel beertjes zie je? Kies het Franse woord.", ["six", "seize", "sept", "dix"], 0, "Je ziet 6 beertjes: six. Seize is 16.", prent=L("tot20-beertjes-6")),
    inv("Typ het Franse woord voor 1.", ["un", "une"], "Un is 1. Bij een meisjeswoord zeg je une."),
    mk("Hoeveel ballonnen zie je? Kies het Franse woord.", ["sept", "six", "huit", "neuf"], 0, "Je ziet 7 ballonnen: sept. Je zegt het als 'set'.", prent=L("tot20-ballonnen-7")),
    wn("'Huit' is 8.", True, "Huit is 8. Je zegt het als 'wiet'."),
    mk("Hoeveel eendjes zie je? Kies het Franse woord.", ["huit", "neuf", "six", "sept"], 0, "Je ziet 8 eendjes: huit.", prent=L("tafels-eendjes-8")),
    mk("Hoeveel sterren zie je? Kies het Franse woord.", ["neuf", "dix", "onze", "cinq"], 0, "Je ziet 9 sterren: neuf.", prent=L("tot20-sterren-9")),
    wn("'Dix' is 6.", False, "Dix is 10. Six is 6."),
    mk("Tel de beertjes. Hoeveel zijn het in het Frans?", ["dix", "deux", "douze", "six"], 0, "Je ziet 10 beertjes: dix. Je zegt het als 'dies'.", prent=L("plus20-beertjes-10")),
    mk("Welk getal komt na 'trois'?", ["quatre", "deux", "cinq", "quatorze"], 0, "Un, deux, trois, quatre: na 3 komt 4."),
    mk("Welk getal komt vóór 'sept'?", ["six", "huit", "cinq", "neuf"], 0, "Cinq, six, sept: vóór 7 komt 6."),
    inv("Typ in het Frans: 3", "trois", "Trois is 3."),
    wn("Je telt zo: un, trois, deux, quatre.", False, "De goede volgorde is un, deux, trois, quatre."),
    wn("'Quatre' is 5.", False, "Quatre is 4. Cinq is 5."),
    mk("Un + deux = ?", ["trois", "quatre", "deux", "cinq"], 0, "1 + 2 = 3, dus trois."),
    mk("Hoeveel vingers heb je aan één hand? Kies het Franse woord.", ["cinq", "dix", "quatre", "six"], 0, "Aan één hand heb je 5 vingers: cinq. Aan twee handen dix."),
    wn("'Sept' is 7 en je zegt het als 'set'.", True, "De p spreek je niet uit: sept klinkt als 'set'."),
    inv("Typ in het Frans: 10", "dix", "Dix is 10."),
]

DEEL_2 = [
    mk("Hoeveel schriften zie je? Kies het Franse woord.", ["onze", "douze", "dix", "un"], 0, "Je ziet 11 schriften: onze.", prent=T("schriften", 11)),
    mk("Hoe zeg je 12 in het Frans?", ["douze", "deux", "treize", "onze"], 0, "Douze is 12. Deux is 2."),
    mk("Hoeveel eendjes zie je? Kies het Franse woord.", ["douze", "seize", "deux", "treize"], 0, "Je ziet 12 eendjes: douze.", prent=L("tot20-eendjes-12")),
    mk("Hoeveel blokjes zie je? Kies het Franse woord.", ["treize", "trois", "quatorze", "quinze"], 0, "Je ziet 13 blokjes: treize.", prent=L("tot20-blokjes-13")),
    wn("'Quatorze' is 14.", True, "Quatorze is 14. Het begint zoals quatre, 4."),
    mk("Hoeveel knikkers zie je? Kies het Franse woord.", ["quatorze", "quatre", "quinze", "dix-quatre"], 0, "Je ziet 14 knikkers: quatorze. Dix-quatre bestaat niet.", prent=L("plus20-knikkers-14")),
    mk("Hoeveel knikkers zie je nu? Kies het Franse woord.", ["quinze", "cinq", "seize", "quatorze"], 0, "Je ziet 15 knikkers: quinze.", prent=L("tot20-knikkers-15")),
    mk("Welk getal is 'seize'?", ["16", "6", "15", "17"], 0, "Seize is 16. Six is 6."),
    mk("Hoeveel sterren zie je? Kies het Franse woord.", ["seize", "six", "dix-sept", "quinze"], 0, "Je ziet 16 sterren: seize.", prent=T("sterren", 16)),
    mk("Hoe zeg je 17 in het Frans?", ["dix-sept", "sept-dix", "dix-huit", "seize"], 0, "Dix-sept is 10 en 7: 17."),
    mk("Hoeveel ballonnen zie je? Kies het Franse woord.", ["dix-sept", "dix-huit", "sept", "seize"], 0, "Je ziet 17 ballonnen: dix-sept.", prent=T("ballonnen", 17)),
    wn("Dix-sept is 10 + 7.", True, "Vanaf 17 plak je de getallen aan elkaar: dix-sept is 10 en 7."),
    mk("Hoeveel snoepjes zie je? Kies het Franse woord.", ["dix-huit", "huit", "dix-neuf", "dix-sept"], 0, "Je ziet 18 snoepjes: dix-huit.", prent=L("tot20-snoepjes-18")),
    wn("Dix-huit is 10 + 9.", False, "Dix-huit is 10 + 8 = 18. Dix-neuf is 10 + 9 = 19."),
    mk("Hoeveel bloemen zie je? Kies het Franse woord.", ["dix-neuf", "neuf", "dix-huit", "vingt"], 0, "Je ziet 19 bloemen: dix-neuf.", prent=T("bloemen", 19)),
    mk("Hoe zeg je 20 in het Frans?", ["vingt", "douze", "deux", "dix"], 0, "Vingt is 20. Je zegt het als 'vin' met je neus."),
    mk("Hoeveel potloden zie je? Kies het Franse woord.", ["vingt", "dix", "douze", "dix-neuf"], 0, "Je ziet 20 potloden: vingt.", prent=T("potloden", 20)),
    inv("Typ in het Frans: 20", "vingt", "Vingt is 20. De g en de t hoor je niet."),
    inv("Typ in het Frans: 11", "onze", "Onze is 11."),
    mk("Welk getal komt na 'quinze'?", ["seize", "quatorze", "six", "dix-six"], 0, "Quinze, seize: na 15 komt 16. Dix-six bestaat niet."),
    wn("Na dix-neuf komt vingt.", True, "Dix-huit, dix-neuf, vingt: 18, 19, 20."),
    wn("'Douze' is 2.", False, "Douze is 12. Deux is 2."),
    mk("Dix + dix = ?", ["vingt", "dix-dix", "douze", "deux"], 0, "10 + 10 = 20, dus vingt."),
    mk("Tel verder: onze, douze, treize, …", ["quatorze", "quinze", "seize", "dix-sept"], 0, "Na treize (13) komt quatorze (14)."),
]

uniek(DEEL_1, DEEL_2)
