# -*- coding: utf-8 -*-
"""Lidwoorden, zelfstandige en bijvoeglijke naamwoorden en de vier naamvallen.

Uit de grammaticalijst van de vakfiche Duits van de 3de graad doorstroom
(moderne talen):
  * zelfstandige naamwoorden: woordgeslacht en getal; de verbuiging van
    zwakke en gemengde zelfstandige naamwoorden enkel verstaan
    (Gibt es hier einen Geldautomaten?);
  * bijvoeglijke naamwoorden: attributief met ondersteuning (op het examen
    krijg je een tabel met de verbuigingen), predicatief, en de trappen van
    vergelijking;
  * lidwoorden: bepaald en onbepaald;
  * naamvallen: nominatief, accusatief, datief en genitief van het lidwoord.

Deel 1: geslacht, meervoud, lidwoorden en de vier naamvallen.
Deel 2: bijvoeglijke naamwoorden, trappen van vergelijking en zwakke
zelfstandige naamwoorden.
"""
from de3_hulp import M, W, I

DEEL1 = [
    M("Welk lidwoord hoort bij Mädchen?",
      ["das", "die", "der", "den"], 0,
      "Woorden op -chen en -lein zijn altijd onzijdig: das Mädchen, das Brötchen."),
    M("Welke woorden zijn vrouwelijk (die)? Duid alles aan wat klopt.",
      ["Zeitung", "Freiheit", "Tisch", "Auto"], [0, 1],
      "Woorden op -ung, -heit, -keit en -schaft zijn vrouwelijk. Der Tisch, das Auto."),
    I("Wat is het meervoud van das Buch?", ["Bücher", "die Bücher"],
      "Das Buch, die Bücher: -er met Umlaut."),
    W("Het meervoud van der Bruder is die Brüder.", True,
      "De Umlaut maakt het verschil tussen enkelvoud en meervoud: Bruder, Brüder."),
    M("Welk lidwoord krijgen alle zelfstandige naamwoorden in het meervoud (nominatief)?",
      ["die", "der", "das", "den"], 0,
      "In de nominatief meervoud is het lidwoord altijd die: die Männer, die Frauen, die Kinder."),
    M("Vul aan: Ich sehe ... Hund im Garten.",
      ["den", "der", "dem", "des"], 0,
      "Sehen neemt een lijdend voorwerp: accusatief. Der Hund wordt den Hund."),
    M("Vul aan: Ich gebe ... Frau das Buch.",
      ["der", "die", "den", "des"], 0,
      "Wie krijgt het boek? Dat is het meewerkend voorwerp: datief. Die Frau wordt der Frau."),
    I("Vul het lidwoord in de genitief in: Das ist das Auto ... Vaters.", ["des"],
      "De genitief van der Vater is des Vaters: met des en een -s achter het woord."),
    W("Na het voorzetsel mit volgt altijd de datief.", True,
      "Mit, nach, bei, seit, von, zu, aus: altijd datief. Mit dem Bus, mit der Bahn."),
    M("Welke zinnen hebben een onderwerp in de nominatief en een lijdend voorwerp in de accusatief? Duid alles aan wat klopt.",
      ["Der Lehrer lobt den Schüler.", "Die Katze fängt eine Maus.", "Ich helfe dem Mann.", "Das ist der Sohn des Nachbarn."], [0, 1],
      "Loben en fangen nemen een accusatief. Helfen neemt een datief, en des Nachbarn is een genitief."),
    M("Vul aan: Ich habe ... Bruder und ... Schwester.",
      ["einen / eine", "ein / einer", "einem / eine", "ein / ein"], 0,
      "Haben neemt de accusatief: ein Bruder wordt einen Bruder, eine Schwester blijft eine Schwester."),
    I("Vul het onbepaald lidwoord in: Er wohnt in ... kleinen Stadt.", ["einer"],
      "In + waar? = datief. Eine Stadt wordt in einer Stadt."),
    W("In de zin Ich kaufe das Brot staat das Brot in de datief.", False,
      "Das Brot is het lijdend voorwerp: accusatief. Bij onzijdige woorden is het lidwoord in de nominatief en accusatief hetzelfde."),
    M("Welk woord staat in de genitief?",
      ["der Name des Kindes", "dem Kind", "das Kind", "die Kinder"], 0,
      "Des Kindes: van het kind. De genitief toont bezit."),
    M("Wat is het meervoud van das Handy?",
      ["die Handys", "die Handies", "die Handyen", "die Händy"], 0,
      "Woorden uit het Engels krijgen vaak een -s: das Handy, die Handys; das Auto, die Autos."),
    W("Kein is het negatieve lidwoord: Ich habe keine Zeit.", True,
      "Kein ontkent een zelfstandig naamwoord zonder bepaald lidwoord: Ich habe kein Auto, keine Zeit."),
    I("Vul het lidwoord in de datief meervoud in: Ich spiele mit ... Kindern.", ["den"],
      "Datief meervoud: den, en het zelfstandig naamwoord krijgt een -n: den Kindern."),
    M("Welk lidwoord hoort bij Lehrerin?",
      ["die", "der", "das", "dem"], 0,
      "Vrouwelijke personen op -in zijn vrouwelijk: die Lehrerin, die Ärztin."),
    W("Der Junge staat in de accusatief als den Junge.", False,
      "Der Junge is een zwak zelfstandig naamwoord: in de accusatief wordt het den Jungen."),
    M("Wat is het meervoud van die Frau?",
      ["die Frauen", "die Fraus", "die Frauer", "die Fräue"], 0,
      "Vrouwelijke woorden krijgen vaak -(e)n: die Frau, die Frauen."),
]

DEEL2 = [
    M("Vul aan: Das Wetter ist ...",
      ["schön", "schönes", "schöne", "schönen"], 0,
      "Predicatief (na sein, werden, bleiben) krijgt het bijvoeglijk naamwoord geen uitgang."),
    M("Vul aan: Wir haben heute ... Wetter.",
      ["schönes", "schön", "schöner", "schönem"], 0,
      "Attributief zonder lidwoord, onzijdig, accusatief: schönes Wetter."),
    I("Vul de uitgang aan: Ich trinke einen heiß... Tee. Schrijf het hele bijvoeglijk naamwoord.", ["heißen"],
      "Mannelijk, accusatief, na einen: heißen. Op het examen mag je de tabel met verbuigingen gebruiken."),
    W("In de zin Der neue Film ist gut staat neue attributief en gut predicatief.", True,
      "Neue staat voor het zelfstandig naamwoord (attributief, met uitgang), gut staat na ist (predicatief, zonder uitgang)."),
    M("Wat is de vergrotende trap van gut?",
      ["besser", "guter", "am besten", "gutter"], 0,
      "Gut, besser, am besten: onregelmatig, net zoals goed, beter, best."),
    M("Welke trappen van vergelijking zijn correct? Duid alles aan wat klopt.",
      ["alt – älter – am ältesten", "groß – größer – am größten", "viel – mehr – am meisten", "hoch – hocher – am hochsten"], [0, 1, 2],
      "Hoch is onregelmatig: hoch, höher, am höchsten."),
    I("Vul aan met de vergrotende trap van schnell: Ein Zug ist ... als ein Fahrrad.", ["schneller"],
      "Vergrotende trap met -er, en daarna als: schneller als."),
    M("Vul aan: Mein Bruder ist genauso groß ... ich.",
      ["wie", "als", "dann", "wann"], 0,
      "Gelijkheid: so ... wie of genauso ... wie. Ongelijkheid: größer als."),
    W("Am liebsten is de overtreffende trap van gern.", True,
      "Gern, lieber, am liebsten: graag, liever, het liefst."),
    M("Vul aan: Das ist der ... Berg in Deutschland. (hoogste)",
      ["höchste", "höher", "hochste", "höchsten"], 0,
      "Na der in de nominatief: der höchste Berg. De Zugspitze is der höchste Berg Deutschlands."),
    M("In welke zinnen staat het bijvoeglijk naamwoord predicatief? Duid alles aan wat klopt.",
      ["Die Suppe ist kalt.", "Der Test war schwer.", "Ich kaufe eine rote Jacke.", "Er hat einen kleinen Hund."], [0, 1],
      "Na ist en war: predicatief, zonder uitgang. Rote en kleinen staan voor het zelfstandig naamwoord."),
    I("Vul aan: Ich wohne in einem klein... Dorf. Schrijf het hele bijvoeglijk naamwoord.", ["kleinen"],
      "In + datief, onzijdig, na einem: kleinen."),
    M("Gibt es hier einen Geldautomaten? Wat zoekt de spreker?",
      ["een geldautomaat", "een parkeerautomaat", "een drankautomaat", "een bankbediende"], 0,
      "Der Automat is zwak: in de accusatief krijgt het een -en. Dat moet je enkel herkennen, niet zelf maken."),
    W("Der Kunde, den Kunden, dem Kunden: Kunde is een zwak zelfstandig naamwoord.", True,
      "Zwakke mannelijke woorden krijgen -(e)n buiten de nominatief enkelvoud: der Kunde, der Student, der Mensch, der Kollege."),
    M("Ich habe mit dem Studenten gesprochen. Over hoeveel studenten gaat het?",
      ["één student", "twee studenten", "veel studenten", "geen enkele student"], 0,
      "Dem wijst op enkelvoud. Studenten is hier enkelvoud: der Student is een zwak woord en krijgt -en in de datief."),
    W("Der Name verandert nooit van vorm: der Name, den Name, dem Name, des Name.", False,
      "Der Name is een gemengd woord: den Namen, dem Namen, des Namens. Herkennen volstaat."),
    I("Wat is de overtreffende trap van teuer? Schrijf am ...", ["teuersten", "am teuersten"],
      "Teuer, teurer, am teuersten."),
    W("Ein schöner Tag en der schöne Tag hebben dezelfde uitgang.", False,
      "Na ein krijgt het bijvoeglijk naamwoord de uitgang die het geslacht toont: -er. Na der staat dat al in het lidwoord: -e."),
    M("Vul aan: Berlin ist ... als München.",
      ["größer", "groß", "großer", "am größten"], 0,
      "Vergelijking met als: vergrotende trap met Umlaut, größer."),
    W("Na sein krijgt een bijvoeglijk naamwoord altijd een uitgang: Das Haus ist großes.", False,
      "Predicatief, na sein, krijgt het bijvoeglijk naamwoord geen uitgang: Das Haus ist groß."),
]
