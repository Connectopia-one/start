# Wiskundequiz Spark zoals op de examencomputer (1ste graad). Kim, 8 december 2026.
# Je beantwoordt alles, kan vrij terug en vooruit, en dient op het einde in.
# ("mk", onderdeel, vraag, [juist, fout, fout, fout], uitleg)
# ("getal", onderdeel, vraag, [aanvaarde antwoorden], eenheid achter het vakje, uitleg)
# ("jf", onderdeel, uitspraak, True of False, uitleg)
TITEL = "Wiskundequiz Spark zoals op de examencomputer"
KOP = "Wiskunde Spark, zoals op de examencomputer"
ONDERDELEN = [
    "Negatieve getallen en procenten", "Getallenleer", "Probleemoplossend denken", "Redeneren",
    "Meetkunde", "Metend rekenen", "Relaties en verandering", "Data en kansen", "Verzamelingen",
]
VRAGEN = [
    ("getal", 0, "Het is 's ochtends −3 °C. Tegen de middag is het 7 graden warmer. Hoe warm is het dan?", ["4"], "°C", "−3 + 7 = 4."),
    ("getal", 0, "Bereken: −7 − (−3)", ["-4"], "", "Een negatief getal aftrekken is het tegengestelde optellen: −7 + 3 = −4."),
    ("mk", 0, "Een jas van 60 euro krijgt 20 % korting. Wat betaal je?", ["48 euro", "40 euro", "12 euro", "58 euro"], "20 % van 60 is 12. 60 − 12 = 48 euro."),
    ("jf", 0, "Een korting van 25 % is hetzelfde als vermenigvuldigen met 0,75.", True, "Na 25 % korting betaal je nog 75 % van de prijs, en 75 % is 0,75."),

    ("getal", 1, "Bereken: √49", ["7"], "", "7 · 7 = 49."),
    ("getal", 1, "Wat is het kleinste gemeenschappelijk veelvoud van 4 en 6?", ["12"], "", "Veelvouden van 4: 4, 8, 12. Veelvouden van 6: 6, 12. Het kleinste gemeenschappelijke is 12."),
    ("mk", 1, "Welk getal is een priemgetal?", ["13", "15", "21", "27"], "13 is enkel deelbaar door 1 en door zichzelf. 15 = 3 · 5, 21 = 3 · 7, 27 = 3 · 9."),
    ("getal", 1, "Bereken: (2³)²", ["64"], "", "2³ = 8 en 8² = 64. Of: 2 tot de zesde macht."),

    ("getal", 2, "Een fles water kost 1,20 euro. Hoeveel kosten er zeven?", ["8,40", "8,4"], "euro", "7 · 1,20 = 8,40 euro."),
    ("getal", 2, "Een recept voor 4 personen vraagt 300 g rijst. Hoeveel gram heb je nodig voor 6 personen?", ["450"], "g", "Voor 1 persoon is dat 75 g. Voor 6 personen: 6 · 75 = 450 g."),
    ("mk", 2, "Je hebt drie truien en twee broeken. Hoeveel verschillende combinaties kan je aantrekken?", ["6", "5", "8", "3"], "Bij elke trui passen twee broeken: 3 · 2 = 6."),
    ("getal", 2, "Langs een pad van 20 m komt om de 4 meter een paal, ook aan het begin en aan het einde. Hoeveel palen zijn er?", ["6"], "palen", "20 : 4 = 5 stukken. Met een paal aan beide kanten heb je er één meer: 6."),

    ("mk", 3, "Iemand zegt: alle priemgetallen zijn oneven. Welk getal weerlegt dat?", ["2", "9", "1", "15"], "2 is een priemgetal en is even. Eén tegenvoorbeeld is genoeg."),
    ("jf", 3, "Het product van twee even getallen is altijd even.", True, "Een even getal is 2 keer iets. Een product met een even getal blijft dus deelbaar door 2."),
    ("mk", 3, "Als een getal deelbaar is door 6, dan is het deelbaar door 3. Klopt de omgekeerde uitspraak ook?", ["nee, 9 is deelbaar door 3 maar niet door 6", "ja, altijd", "ja, behalve voor 0", "nee, 12 is deelbaar door 6 maar niet door 3"], "De omgekeerde uitspraak is: als een getal deelbaar is door 3, dan ook door 6. Het tegenvoorbeeld 9 toont dat dat niet klopt."),
    ("jf", 3, "Het kwadraat van een getal is altijd groter dan het getal zelf.", False, "Kijk naar 1: 1² = 1. Of naar 0,5: 0,5² = 0,25, dat is kleiner."),

    ("getal", 4, "Hoeveel graden is de som van de hoeken van een driehoek?", ["180"], "°", "In elke driehoek samen 180°."),
    ("getal", 4, "Twee rechten snijden elkaar. Eén hoek is 70°. Hoe groot is de overstaande hoek?", ["70"], "°", "Overstaande hoeken zijn even groot."),
    ("getal", 4, "Drie hoeken van een vierhoek zijn 90°, 100° en 85°. Hoe groot is de vierde hoek?", ["85"], "°", "De hoeken van een vierhoek zijn samen 360°. 360 − 90 − 100 − 85 = 85."),
    ("mk", 4, "Hoeveel symmetrieassen heeft een gelijkzijdige driehoek?", ["3", "1", "0", "6"], "Elke as loopt van een hoekpunt naar het midden van de overstaande zijde."),

    ("getal", 5, "Hoeveel minuten is 2,5 uur?", ["150"], "minuten", "2 uur is 120 minuten, een half uur is 30 minuten."),
    ("getal", 5, "Wat is het volume van een kubus met een ribbe van 4 cm?", ["64"], "cm³", "4 · 4 · 4 = 64 cm³."),
    ("getal", 5, "Een ruit heeft diagonalen van 8 cm en 6 cm. Wat is de oppervlakte?", ["24"], "cm²", "Oppervlakte ruit = diagonaal · diagonaal : 2 = 8 · 6 : 2 = 24 cm²."),
    ("mk", 5, "Hoeveel is 2,5 m² in dm²?", ["250 dm²", "25 dm²", "2500 dm²", "0,25 dm²"], "1 m² is 100 dm², dus 2,5 m² is 250 dm²."),

    ("getal", 6, "Los op: x + 7 = 12. Wat is x?", ["5"], "", "Trek aan beide kanten 7 af: x = 5."),
    ("getal", 6, "Bereken 2a − b als a = 3 en b = −4.", ["10"], "", "2 · 3 − (−4) = 6 + 4 = 10."),
    ("mk", 6, "Werk uit: 2(3x − 5) + 4x", ["10x − 10", "10x − 5", "6x − 1", "2x − 10"], "2 · 3x = 6x en 2 · (−5) = −10. Dan 6x + 4x = 10x."),
    ("getal", 6, "Een rij begint met 3, 7, 11, 15. Welk getal komt er daarna?", ["19"], "", "Er komt telkens 4 bij."),

    ("getal", 7, "Bereken het gemiddelde van 4, 6 en 8.", ["6"], "", "(4 + 6 + 8) : 3 = 18 : 3 = 6."),
    ("getal", 7, "Wat is de mediaan van 3, 7, 9, 12, 20?", ["9"], "", "De getallen staan al gerangschikt. De middelste is 9."),
    ("getal", 7, "Een groep is 20 % van het geheel. Hoeveel graden krijgt die in een cirkeldiagram?", ["72"], "°", "20 % van 360° is 72°."),
    ("mk", 7, "Vier vrienden verdienen 10, 12, 14 en 500 euro per week. Welke maat geeft het eerlijkste beeld van wat een gewone vriend verdient?", ["de mediaan", "het gemiddelde", "het grootste getal", "de som"], "Eén uitschieter trekt het gemiddelde sterk omhoog. De mediaan heeft daar geen last van."),

    ("mk", 8, "Wat is de unie van {1, 2} en {2, 5}?", ["{1, 2, 5}", "{2}", "{1, 5}", "{1, 2, 2, 5}"], "In de unie zit alles wat in minstens één van beide verzamelingen zit. Elk element schrijf je maar één keer."),
    ("getal", 8, "Hoeveel elementen heeft de verzameling {3, 5, 5, 7}?", ["3"], "", "Dubbele elementen tel je maar één keer: 3, 5 en 7."),
    ("mk", 8, "A = {1, 2, 3, 4, 5} en B = {4, 5, 6}. Wat is B \\ A?", ["{6}", "{1, 2, 3}", "{4, 5}", "{1, 2, 3, 6}"], "B \\ A is wat in B zit maar niet in A. Dat is enkel 6."),
    ("getal", 8, "Van 30 leerlingen volgen er 18 Frans, 14 Duits en 5 allebei. Hoeveel volgen er geen van beide?", ["3"], "leerlingen", "Frans of Duits: 18 + 14 − 5 = 27. Dan volgen 30 − 27 = 3 leerlingen geen van beide."),
]
