# -*- coding: utf-8 -*-
"""Een Duitse tekst lezen: onderwerp, hoofdgedachte, hoofdpunten en informatie.

Uit de vakfiche Duits van de 3de graad doorstroom (moderne talen),
onderdeel "Lezen en luisteren". Alleen het lezen: luisteren vraagt geluid.
Het ERK-niveau voor lezen is B1: iets langere teksten over het dagelijkse
leven, de samenleving en de school. De vakfiche geeft zelf het voorbeeld van
tweedehands kopen; dat staat hier als eerste tekst.

Deel 1: onderwerp, hoofdgedachte en hoofdpunten.
Deel 2: informatie selecteren en de leesstrategieën (voorspellen, het
communicatiemodel, woorden afleiden uit de context of de woordvorming).
"""
from de3_hulp import M, W, I

SECONDHAND = ("Immer mehr Jugendliche kaufen ihre Kleidung second hand, zum Beispiel auf Flohmärkten oder "
              "über Apps. Das ist gut für die Umwelt, denn für eine neue Jeans braucht man bis zu 7000 Liter "
              "Wasser. Doch Fachleute warnen: Wer gebrauchte Kleidung kauft, aber trotzdem jede Woche etwas "
              "Neues bestellt, hilft der Umwelt kaum. Second hand ist nur sinnvoll, wenn man insgesamt weniger kauft.")
MUENSTER = ("Münster gilt als die Fahrradhauptstadt Deutschlands. In der Stadt gibt es mehr Fahrräder als "
            "Einwohner, und fast die Hälfte aller Wege wird mit dem Rad zurückgelegt. Rund um die Altstadt "
            "führt eine Promenade, auf der Autos verboten sind. Am Bahnhof steht ein Parkhaus nur für Fahrräder "
            "mit über 3000 Plätzen. Trotzdem gibt es auch Probleme: Zu Stoßzeiten sind die Radwege oft voll, "
            "und jedes Jahr werden viele Räder gestohlen.")
SCHLAF = ("Viele Jugendliche sind morgens in der Schule müde. Forscher erklären, warum: In der Pubertät "
          "produziert der Körper das Schlafhormon Melatonin später als bei Kindern und Erwachsenen. "
          "Jugendliche werden deshalb abends erst spät müde. Weil die Schule aber schon um acht Uhr beginnt, "
          "schlafen viele zu wenig. Einige Schulen in Deutschland lassen den Unterricht deshalb erst um neun "
          "Uhr beginnen. Die Ergebnisse sind positiv: Die Schüler sind wacher und können sich besser konzentrieren.")
FERIENJOB = ("Ferienjob im Freibad Lindenau! Wir suchen für Juli und August Schülerinnen und Schüler ab "
             "16 Jahren für die Kasse und den Kiosk. Arbeitszeit: drei bis vier Tage pro Woche, jeweils sechs "
             "Stunden. Wir zahlen 13 Euro pro Stunde. Du solltest freundlich sein und gern mit Menschen "
             "arbeiten. Schwimmkenntnisse sind kein Muss. Bewirb dich bis zum 15. Mai per E-Mail bei Frau Krüger.")
BIBLIOTHEK = ("Liebe Besucherinnen und Besucher, ab dem 1. März ändern sich unsere Öffnungszeiten: Montag "
              "geschlossen, Dienstag bis Freitag 10 bis 19 Uhr, Samstag 10 bis 14 Uhr. Bücher kann man jetzt "
              "vier statt drei Wochen ausleihen. Neu ist auch unser Lernraum im ersten Stock: Dort dürfen "
              "Schülerinnen und Schüler in Gruppen arbeiten und leise sprechen. Essen ist in der ganzen "
              "Bibliothek verboten, Getränke in Flaschen sind erlaubt.")
TERMIN = ("Sehr geehrte Frau Weber,\nvielen Dank für Ihre Bewerbung. Leider ist der Termin am Montag nicht "
          "mehr frei. Könnten Sie stattdessen am Mittwoch um 10 Uhr zu einem Gespräch kommen? Bitte bringen "
          "Sie Ihren Lebenslauf mit.\nMit freundlichen Grüßen\nThomas Brandt")

DEEL1 = [
    M(f"{SECONDHAND}\n\nWat is het onderwerp van de tekst?",
      ["tweedehands kleding kopen", "de prijs van water in Duitsland", "zelf een jeans maken", "kledingwinkels in de stad"], 0,
      "Het onderwerp zeg je in een paar woorden: gebrauchte Kleidung, second hand kaufen."),
    M(f"{SECONDHAND}\n\nWat is de hoofdgedachte van de tekst?",
      ["tweedehands kopen helpt het milieu pas als je ook minder koopt",
       "jongeren bestellen tegenwoordig bijna al hun kleren via apps op hun gsm",
       "op een rommelmarkt vind je altijd betere kleren dan in de winkel",
       "voor een nieuwe jeans is er minder water nodig dan vroeger"], 0,
      "De belangrijkste boodschap staat op het einde: Second hand ist nur sinnvoll, wenn man insgesamt weniger kauft."),
    W(f"{SECONDHAND}\n\nVolgens de tekst is elke aankoop van tweedehandse kleding goed voor het milieu.", False,
      "Wie tweedehands koopt maar toch elke week iets nieuws bestelt, hilft der Umwelt kaum: helpt het milieu nauwelijks."),
    I(f"{SECONDHAND}\n\nHoeveel liter water is er volgens de tekst nodig voor een nieuwe jeans? Schrijf het getal.",
      ["7000", "7.000", "7 000"],
      "Bis zu 7000 Liter Wasser: tot 7000 liter."),
    M(f"{SECONDHAND}\n\nWelke hoofdpunten ondersteunen de hoofdgedachte? Duid alles aan wat klopt.",
      ["voor nieuwe kleding is veel water nodig", "wie wekelijks nieuwe kleren bestelt, helpt het milieu nauwelijks",
       "op rommelmarkten is het op zaterdag altijd heel druk", "apps zijn duurder dan gewone winkels"], [0, 1],
      "Beide punten staan in de tekst en leiden naar de boodschap. Over drukte of prijzen van apps zegt de tekst niets."),
    M(f"{SECONDHAND}\n\nWelk woord uit de tekst kondigt een tegenstelling aan?",
      ["Doch", "denn", "zum Beispiel", "immer mehr"], 0,
      "Doch betekent maar of toch: na het positieve volgt een waarschuwing. Denn geeft een reden, zum Beispiel een voorbeeld."),
    M(f"{MUENSTER}\n\nWat is het onderwerp van de tekst?",
      ["fietsen in Münster", "het openbaar vervoer in Duitsland", "de geschiedenis van de fiets", "autovrije zondagen in de stad"], 0,
      "Alle zinnen gaan over het fietsen in die ene stad: Fahrradhauptstadt Deutschlands."),
    W(f"{MUENSTER}\n\nIn Münster zijn er meer fietsen dan inwoners.", True,
      "In der Stadt gibt es mehr Fahrräder als Einwohner."),
    I(f"{MUENSTER}\n\nVolgens de tekst heeft de fietsparking aan het station meer dan ... plaatsen. Vul het getal in.",
      ["3000", "3.000", "3 000"],
      "Mit über 3000 Plätzen: über betekent hier meer dan."),
    M(f"{MUENSTER}\n\nWelke problemen noemt de tekst? Duid alles aan wat klopt.",
      ["volle fietspaden tijdens de spits", "veel gestolen fietsen", "te weinig parkeerplaatsen voor auto's", "fietsers die door het rode licht rijden"], [0, 1],
      "Zu Stoßzeiten sind die Radwege oft voll, und jedes Jahr werden viele Räder gestohlen."),
    M(f"{MUENSTER}\n\nWat betekent Trotzdem in de voorlaatste zin?",
      ["toch", "daarom", "bovendien", "daarna"], 0,
      "Trotzdem betekent toch of desondanks: ondanks al het goede zijn er ook problemen."),
    W(f"{MUENSTER}\n\nOp de promenade rond de oude stad mogen auto's rijden.", False,
      "Eine Promenade, auf der Autos verboten sind: daar zijn auto's verboden."),
    M(f"{SCHLAF}\n\nWat is de hoofdgedachte van de tekst?",
      ["omdat jongeren later moe worden, helpt een latere start van de school",
       "jongeren zouden 's avonds hun gsm altijd in een andere kamer moeten leggen",
       "melatonine is een hormoon dat vooral bij volwassenen te veel aangemaakt wordt",
       "volwassenen slapen gemiddeld minder dan jongeren"], 0,
      "De tekst legt uit waarom jongeren moe zijn en toont dat een latere start positieve resultaten geeft."),
    W(f"{SCHLAF}\n\nVolgens de tekst maakt het lichaam van jongeren het slaaphormoon vroeger aan dan dat van volwassenen.", False,
      "Später als bei Kindern und Erwachsenen: later, niet vroeger."),
    I(f"{SCHLAF}\n\nOm hoe laat begint de les op sommige Duitse scholen? Schrijf het uur als getal.",
      ["9", "9 uur", "negen", "9 Uhr", "neun"],
      "Erst um neun Uhr: pas om negen uur."),
    M(f"{SCHLAF}\n\nIn de tekst staat: Jugendliche werden deshalb abends erst spät müde. Wat drukt deshalb uit?",
      ["een gevolg", "een tegenstelling", "een tijdstip", "een voorbeeld"], 0,
      "Deshalb betekent daarom: het late melatonine heeft als gevolg dat jongeren laat moe worden."),
    M(f"{SCHLAF}\n\nWelke gevolgen van de latere start noemt de tekst? Duid alles aan wat klopt.",
      ["de leerlingen zijn wakkerder", "de leerlingen kunnen zich beter concentreren",
       "de leerlingen halen hogere punten voor wiskunde", "de leerlingen komen vaker met de fiets"], [0, 1],
      "Die Schüler sind wacher und können sich besser konzentrieren. Punten en fietsen staan niet in de tekst."),
    W(f"{SCHLAF}\n\nDe zin met weil geeft de reden waarom veel jongeren te weinig slapen.", True,
      "Weil die Schule schon um acht Uhr beginnt: omdat de school al om acht uur begint. Weil leidt een reden in."),
    I(f"{SCHLAF}\n\nWelk Duits woord in de tekst betekent onderzoekers?", ["Forscher"],
      "Forscher erklären, warum: onderzoekers leggen uit waarom. Forschen is onderzoeken."),
    M(f"{SCHLAF}\n\nVoor wie is deze tekst vooral bedoeld?",
      ["voor een breed publiek dat wil weten waarom jongeren moe zijn",
       "enkel voor artsen die slaapmiddelen voorschrijven aan hun patiënten",
       "voor kinderen van de lagere school die leren lezen",
       "voor de directeur van één bepaalde school in Berlijn"], 0,
      "Het communicatiemodel: de tekst legt eenvoudig iets uit en richt zich tot niemand in het bijzonder."),
]

DEEL2 = [
    M(f"{FERIENJOB}\n\nWat moet je doen als je de job wil?",
      ["voor 15 mei een mail sturen naar mevrouw Krüger",
       "op 15 mei langskomen aan de kassa van het openluchtzwembad",
       "eerst een zwembrevet halen in het zwembad",
       "mevrouw Krüger 's avonds na 18 uur opbellen"], 0,
      "Bewirb dich bis zum 15. Mai per E-Mail bei Frau Krüger. Sich bewerben is solliciteren."),
    W(f"{FERIENJOB}\n\nVoor deze job moet je goed kunnen zwemmen.", False,
      "Schwimmkenntnisse sind kein Muss: zwemmen kunnen is niet verplicht."),
    I(f"{FERIENJOB}\n\nHoeveel euro per uur verdien je? Schrijf het getal.", ["13", "dertien", "dreizehn"],
      "Wir zahlen 13 Euro pro Stunde."),
    M(f"{FERIENJOB}\n\nWat vraagt de advertentie van een kandidaat? Duid alles aan wat klopt.",
      ["minstens 16 jaar zijn", "vriendelijk zijn", "een rijbewijs hebben", "al eens in een zwembad gewerkt hebben"], [0, 1],
      "Ab 16 Jahren en Du solltest freundlich sein. Over een rijbewijs of ervaring staat er niets."),
    M(f"{FERIENJOB}\n\nWat betekent kein Muss in de advertentie?",
      ["niet verplicht", "heel belangrijk", "verboden", "een voordeel dat je zeker moet hebben"], 0,
      "Ein Muss is iets wat moet. Kein Muss: het hoeft niet."),
    W(f"{BIBLIOTHEK}\n\nOp maandag is de bibliotheek gesloten.", True,
      "Montag geschlossen."),
    I(f"{BIBLIOTHEK}\n\nHoeveel weken mag je een boek nu lenen? Schrijf het getal.", ["4", "vier", "vier weken", "4 weken"],
      "Vier statt drei Wochen: vier in plaats van drie weken."),
    M(f"{BIBLIOTHEK}\n\nWaar mogen leerlingen in groep werken?",
      ["in de leerruimte op de eerste verdieping", "in de leeszaal op het gelijkvloers naast de ingang",
       "overal in de bibliotheek", "nergens in de bibliotheek"], 0,
      "Unser Lernraum im ersten Stock: dort dürfen Schüler in Gruppen arbeiten."),
    W(f"{BIBLIOTHEK}\n\nJe mag in de bibliotheek een flesje water drinken.", True,
      "Getränke in Flaschen sind erlaubt. Enkel eten is verboden."),
    M(f"{BIBLIOTHEK}\n\nWat verandert er vanaf 1 maart? Duid alles aan wat klopt.",
      ["de openingsuren", "hoelang je een boek mag lenen", "de prijs van een lidkaart", "het adres van de bibliotheek"], [0, 1],
      "Ab dem 1. März ändern sich unsere Öffnungszeiten, en je leent nu vier weken in plaats van drie."),
    M("Je leest het woord Fahrradhelm en je kent het niet. Hoe vind je de betekenis het snelst?",
      ["je splitst het in Fahrrad en Helm: een fietshelm",
       "je zoekt elk woord van de hele tekst op in het woordenboek",
       "je slaat de hele alinea met dat woord over",
       "je raadt het woord op basis van de eerste letter"], 0,
      "Duits plakt woorden aan elkaar. Wie de delen kent, kent vaak het geheel."),
    W("Een onbekend woord in een Duitse tekst zoek je altijd op, ook als je de tekst zonder dat woord begrijpt.", False,
      "Bepaal eerst of het woord belangrijk is. Op het examen heb je geen tijd om elk woord op te zoeken."),
    M("Je krijgt een tekst met de titel Mein Jahr in Kanada en een foto van een besneeuwd landschap. Wat doe je best eerst?",
      ["met titel en foto voorspellen waarover de tekst gaat",
       "meteen de vragen beantwoorden zonder de titel te bekijken",
       "de hele tekst woord voor woord vertalen naar het Nederlands",
       "eerst alle werkwoorden in de tekst onderstrepen"], 0,
      "Titel, tussentitels en beelden helpen je voorspellen. Zo lees je daarna sneller en gerichter."),
    I("Wat betekent het Duitse woord Schulweg? Schrijf het in het Nederlands.",
      ["schoolweg", "weg naar school"],
      "Schule plus Weg: de weg naar school."),
    M("Welke woorden zijn signaalwoorden voor een volgorde? Duid alles aan wat klopt.",
      ["zuerst", "danach", "leider", "obwohl"], [0, 1],
      "Zuerst is eerst, danach is daarna. Leider betekent helaas en obwohl betekent hoewel."),
    M(f"{TERMIN}\n\nWat vraagt Thomas Brandt?",
      ["of mevrouw Weber woensdag om 10 uur kan komen",
       "of mevrouw Weber maandag haar cv kan doormailen naar het bedrijf",
       "of de afspraak van maandag toch mag doorgaan",
       "of mevrouw Weber hem zo snel mogelijk wil terugbellen"], 0,
      "Könnten Sie stattdessen am Mittwoch um 10 Uhr kommen? De maandag is niet meer vrij."),
    W(f"{TERMIN}\n\nMevrouw Weber moet haar cv meebrengen.", True,
      "Bitte bringen Sie Ihren Lebenslauf mit. Der Lebenslauf is het cv."),
    I(f"{TERMIN}\n\nWelk Duits woord hierboven betekent in plaats daarvan?", ["stattdessen"],
      "Statt betekent in plaats van. Stattdessen: in plaats daarvan."),
    M(f"{TERMIN}\n\nVan wie is deze mail en voor wie is ze bedoeld?",
      ["van een bedrijf aan iemand die solliciteert", "van een leerling aan zijn leraar",
       "van een moeder aan de school van haar kind", "van een klant aan een winkel"], 0,
      "Bewerbung, Gespräch en Lebenslauf: het gaat om een sollicitatie."),
    W(f"{TERMIN}\n\nThomas Brandt schrijft op een informele toon.", False,
      "Sehr geehrte Frau Weber, de Sie-vorm en Mit freundlichen Grüßen maken de mail formeel."),
]
