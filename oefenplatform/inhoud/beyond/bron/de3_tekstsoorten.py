# -*- coding: utf-8 -*-
"""Tekstsoorten, het communicatiemodel, signaalwoorden en verwijswoorden.

Uit de vakfiche Duits van de 3de graad doorstroom (moderne talen): de
soorten lees- en luisterteksten (informatief, persuasief, opiniërend,
prescriptief, narratief en literair) en de leesstrategieën "gebruik het
communicatiemodel" en "let op structuuraanduiders": verwijswoorden zoals
ihr en Ihnen en signaalwoorden zoals zuerst, danach en leider.

Deel 1: tekstsoorten herkennen en het communicatiemodel.
Deel 2: signaalwoorden en verwijswoorden.
"""
from de3_hulp import M, W, I

HOTEL = ("Wir waren eine Woche im Hotel Seeblick. Das Zimmer war sauber und der Blick auf den See "
         "wunderschön. Das Frühstück fanden wir aber enttäuschend: wenig Auswahl und kalter Kaffee. "
         "Für den Preis hätten wir mehr erwartet. Drei von fünf Sternen.")
FITNESS = ("Endlich fit in den Sommer! Im Sportstudio Aktiv trainierst du mit modernen Geräten und "
           "netten Trainern. Nur im Mai: Der erste Monat ist gratis! Worauf wartest du noch? Komm vorbei!")
REZEPT = ("Kartoffelsalat: Koche die Kartoffeln 20 Minuten. Lass sie danach abkühlen und schneide sie in "
          "Scheiben. Gib eine Zwiebel, Essig, Öl, Salz und Pfeffer dazu. Lass den Salat eine Stunde ziehen.")
REISE = ("Am dritten Tag sind wir früh aufgestanden und mit dem Zug nach Salzburg gefahren. Dort haben "
         "wir das Geburtshaus von Mozart besichtigt. Am Abend war ich so müde, dass ich sofort eingeschlafen bin.")
NACHRICHT = ("Berlin. Ab Januar kostet das Deutschlandticket 63 Euro im Monat. Mit dem Ticket kann man "
             "in ganz Deutschland Busse, Straßenbahnen und Regionalzüge benutzen. Fernzüge wie der ICE sind nicht inbegriffen.")
GEDICHT = ("Der Herbst kommt leise durch das Tor,\nder Wind singt mir ein Lied ins Ohr.\n"
           "Die Blätter tanzen rot und gold,\nich hab den Sommer nicht gewollt,\ndoch geht er fort, wird mir ganz kalt.")
UMZUG = ("Familie Berger ist letzten Monat nach Hamburg umgezogen. Am Anfang war es für die Kinder schwer. "
         "Sie kannten niemanden, und die neue Schule war viel größer. Inzwischen haben sie aber Freunde gefunden. "
         "Außerdem gefällt ihnen der Hafen sehr. Trotzdem vermissen sie manchmal ihre Großeltern in Bayern.")
BRIEF = ("Liebe Frau Schmitt,\nvielen Dank für die Einladung. Leider kann ich am Freitag nicht kommen, "
         "weil ich eine Prüfung habe. Ich wünsche Ihnen und Ihrer Familie trotzdem ein schönes Fest.")

DEEL1 = [
    M(f"{HOTEL}\n\nWelke soort tekst is dit?",
      ["een opiniërende tekst", "een prescriptieve tekst", "een literaire tekst", "een informatieve tekst"], 0,
      "Een hotelbeoordeling op een online platform: iemand geeft zijn mening. Fanden wir enttäuschend is een oordeel."),
    M(f"{FITNESS}\n\nWelke soort tekst is dit?",
      ["een persuasieve tekst", "een narratieve tekst", "een opiniërende tekst", "een literaire tekst"], 0,
      "Een flyer van een fitnesscentrum wil je overtuigen: Worauf wartest du noch? Komm vorbei!"),
    M(f"{REZEPT}\n\nWelke soort tekst is dit?",
      ["een prescriptieve tekst", "een persuasieve tekst", "een narratieve tekst", "een opiniërende tekst"], 0,
      "Een recept legt uit hoe je iets doet. Je herkent de Imperativ: Koche, Lass, schneide, Gib."),
    M(f"{REISE}\n\nWelke soort tekst is dit?",
      ["een narratieve tekst", "een prescriptieve tekst", "een persuasieve tekst", "een informatieve tekst"], 0,
      "Een reisverslag vertelt wat er gebeurd is, in de verleden tijd: sind gefahren, haben besichtigt."),
    M(f"{NACHRICHT}\n\nWelke soort tekst is dit?",
      ["een informatieve tekst", "een opiniërende tekst", "een literaire tekst", "een narratieve tekst"], 0,
      "Een krantenbericht geeft feiten zonder mening: prijs, waar het ticket geldt en wat er niet bij hoort."),
    M(f"{GEDICHT}\n\nWelke soort tekst is dit?",
      ["een literaire tekst", "een informatieve tekst", "een prescriptieve tekst", "een persuasieve tekst"], 0,
      "Een gedicht met rijm en beelden (der Wind singt) speelt in op gevoelens: een literaire tekst."),
    W(f"{NACHRICHT}\n\nMet het Deutschlandticket mag je ook de ICE nemen.", False,
      "Fernzüge wie der ICE sind nicht inbegriffen: niet inbegrepen."),
    I(f"{NACHRICHT}\n\nHoeveel euro kost het ticket per maand vanaf januari? Schrijf het getal.", ["63", "drieënzestig"],
      "Ab Januar kostet das Deutschlandticket 63 Euro im Monat."),
    M("Een tekst wil je overtuigen om iets te doen of te kopen. Welke kenmerken verwacht je? Duid alles aan wat klopt.",
      ["een rechtstreekse aanspreking zoals du of Sie", "een aanbod of voordeel dat je overhaalt",
       "een droge opsomming van cijfers zonder oordeel", "een verhaal in de verleden tijd over een reis"], [0, 1],
      "Reclame spreekt je aan en geeft een reden om te kopen. Feiten zonder oordeel horen bij informatieve teksten."),
    W(f"{HOTEL}\n\nDe schrijver is helemaal tevreden over het hotel.", False,
      "Kamer en uitzicht zijn goed, maar het ontbijt was enttäuschend. Drie sterren op vijf."),
    M(f"{HOTEL}\n\nWat vond de schrijver goed? Duid alles aan wat klopt.",
      ["de kamer", "het uitzicht op het meer", "het ontbijt", "de prijs"], [0, 1],
      "Das Zimmer war sauber und der Blick auf den See wunderschön."),
    M("Een schoolreglement, een handleiding en een recept zijn allemaal ... teksten.",
      ["prescriptieve", "narratieve", "literaire", "opiniërende"], 0,
      "Ze schrijven voor wat of hoe je iets moet doen."),
    W("Een videoblog over een verblijf in het buitenland is een voorbeeld van een narratieve tekst.", True,
      "Een vlog vertelt wat iemand meemaakte, op een verhalende manier."),
    M("Het communicatiemodel helpt je een tekst te begrijpen. Welke vraag hoort daar NIET bij?",
      ["hoeveel woorden telt de tekst?", "van wie komt de tekst?", "waarom werd de tekst gemaakt?", "voor wie is de tekst bedoeld?"], 0,
      "Het communicatiemodel kijkt naar zender, doel en ontvanger. Het aantal woorden zegt daar niets over."),
    M(f"{FITNESS}\n\nWat is het doel van de schrijver?",
      ["je overhalen om lid te worden", "je uitleggen hoe je een toestel gebruikt",
       "vertellen hoe zijn eigen training verliep", "je informeren over de geschiedenis van de sportschool"], 0,
      "Gratis eerste maand en Komm vorbei: de tekst wil nieuwe klanten."),
    I(f"{GEDICHT}\n\nWelk seizoen komt eraan? Schrijf het Nederlandse woord.", ["herfst", "de herfst"],
      "Der Herbst kommt leise: de herfst. De zomer gaat weg (geht er fort)."),
    W(f"{GEDICHT}\n\nDe ik-figuur is blij dat de zomer voorbij is.", False,
      "Ich hab den Sommer nicht gewollt ... wird mir ganz kalt: de ik-figuur wil de zomer niet kwijt."),
    W(f"{REISE}\n\nDe schrijver bezocht in Salzburg het geboortehuis van Mozart.", True,
      "Dort haben wir das Geburtshaus von Mozart besichtigt."),
    I(f"{REZEPT}\n\nHoeveel minuten kook je de aardappelen? Schrijf het getal.", ["20", "twintig"],
      "Koche die Kartoffeln 20 Minuten."),
    M("Een reactie op sociale media waarin iemand zegt wat hij van een nieuwe film vindt, is een ...",
      ["opiniërende tekst", "prescriptieve tekst", "informatieve tekst", "literaire tekst"], 0,
      "Wie zijn mening geeft, schrijft een opiniërende tekst. Een recensie of review hoort er ook bij."),
]

DEEL2 = [
    M(f"{UMZUG}\n\nWaarnaar verwijst Sie in de derde zin?",
      ["naar de kinderen", "naar de grootouders", "naar de familie Berger in Beieren", "naar de scholen in Hamburg"], 0,
      "Sie kannten niemanden volgt op für die Kinder: sie verwijst naar de kinderen."),
    M(f"{UMZUG}\n\nWelk signaalwoord in de tekst geeft een tegenstelling aan? Duid alles aan wat klopt.",
      ["aber", "trotzdem", "außerdem", "am Anfang"], [0, 1],
      "Aber (maar) en trotzdem (toch) zetten iets tegenover het voorgaande. Außerdem (bovendien) voegt iets toe."),
    M(f"{UMZUG}\n\nWat betekent Inzwischen?",
      ["intussen", "in het begin", "daarom", "bijna"], 0,
      "Inzwischen: intussen, ondertussen. Het zet de huidige toestand tegenover Am Anfang."),
    W(f"{UMZUG}\n\nAußerdem voegt een extra positief punt toe.", True,
      "Außerdem betekent bovendien: naast de vrienden vinden ze ook de haven leuk."),
    W(f"{UMZUG}\n\nDe kinderen missen niemand meer sinds ze in Hamburg wonen.", False,
      "Trotzdem vermissen sie manchmal ihre Großeltern in Bayern: ze missen soms hun grootouders."),
    I(f"{UMZUG}\n\nWaarnaar verwijst ihnen in de zin Außerdem gefällt ihnen der Hafen sehr? Schrijf het Nederlandse woord.",
      ["kinderen", "de kinderen"],
      "Gefallen gebruikt de datief: ihnen gefällt = zij vinden het leuk. Het gaat nog altijd over de kinderen."),
    M(f"{BRIEF}\n\nWaarnaar verwijst Ihnen in de laatste zin?",
      ["naar mevrouw Schmitt", "naar de schrijver van de brief", "naar de leerlingen van de klas", "naar de examinatoren"], 0,
      "Ihnen met hoofdletter is de beleefde Sie-vorm in de datief: u, dus mevrouw Schmitt."),
    M(f"{BRIEF}\n\nWelk woord kondigt de reden aan waarom de schrijver niet komt?",
      ["weil", "leider", "trotzdem", "vielen Dank"], 0,
      "Weil ich eine Prüfung habe: omdat ik een examen heb."),
    W(f"{BRIEF}\n\nMet Leider laat de schrijver merken dat hij het jammer vindt.", True,
      "Leider betekent helaas: hij komt niet, en vindt dat jammer."),
    M("Welke signaalwoorden geven een volgorde aan? Duid alles aan wat klopt.",
      ["zuerst", "dann", "zum Schluss", "deshalb"], [0, 1, 2],
      "Zuerst (eerst), dann (dan) en zum Schluss (tot slot) ordenen stappen. Deshalb (daarom) geeft een gevolg."),
    M("Welk signaalwoord geeft een voorbeeld?",
      ["zum Beispiel", "zum Schluss", "deshalb", "obwohl"], 0,
      "Zum Beispiel, afgekort z. B., betekent bijvoorbeeld."),
    M("Wat betekent deshalb?",
      ["daarom", "hoewel", "bovendien", "vervolgens"], 0,
      "Deshalb leidt een gevolg in: Es regnet, deshalb bleiben wir zu Hause."),
    I("Vul het signaalwoord voor een tegenstelling in: Das Hotel war schön, ... das Essen war schlecht.", ["aber"],
      "Aber: maar. Het zet het slechte eten tegenover het mooie hotel."),
    W("Obwohl betekent omdat en leidt een reden in.", False,
      "Obwohl betekent hoewel: Obwohl es regnet, gehen wir spazieren. Een reden leid je in met weil of denn."),
    M("Ich habe heute keine Zeit. ... muss ich für die Prüfung lernen. Welk signaalwoord past het best?",
      ["Außerdem", "Zuerst", "Leider", "Trotzdem"], 0,
      "Außerdem voegt een tweede reden toe: geen tijd, en bovendien moet ik leren."),
    M("Welke woorden kunnen in een tekst verwijzen naar iets wat eerder genoemd werd? Duid alles aan wat klopt.",
      ["sie", "dort", "zuerst", "leider"], [0, 1],
      "Sie verwijst naar personen of zaken, dort naar een plaats. Zuerst en leider zijn signaalwoorden, geen verwijswoorden."),
    W("In de zin Meine Schwester wohnt in Wien, dort studiert sie Medizin verwijst dort naar Wenen.", True,
      "Dort (daar) verwijst naar een plaats die al genoemd is: Wien."),
    I("Vul het signaalwoord in dat het einde van een opsomming aankondigt: Zuerst wasche ich mich, dann frühstücke ich und zum ... gehe ich zur Schule.",
      ["Schluss"],
      "Zum Schluss: tot slot, ten slotte."),
    M("Ich gehe heute nicht zum Training, ... ich bin krank. Welk woord past?",
      ["denn", "deshalb", "obwohl", "trotzdem"], 0,
      "Denn betekent want en geeft de reden. Na denn blijft de woordvolgorde van een hoofdzin."),
    W("Het signaalwoord deshalb kondigt een tegenstelling aan.", False,
      "Deshalb kondigt een gevolg aan. Een tegenstelling herken je aan aber, doch of trotzdem."),
]
