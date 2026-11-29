# -*- coding: utf-8 -*-
from _b import *

TITEL = "Lectuur: ontdekken en de ander, van barbaren tot Nieuwe Wereld"
BRON = ("Eigen tekst van Connectopia, op basis van de Latijnse teksten in deze cursus (Vergilius, Horatius, Tacitus, Ausonius, Rubroek, Bembo, Cleynaerts) en algemene naslagwerken over Romeinse geografie en etnografie. "
        "Er werd niets uit die boeken overgenomen.")
INLEIDING = ("Waar gaat het over? Dit hoofdstuk heeft geen Latijnse tekst. Je leest een Nederlandse tekst die de achtergrond geeft bij het thema Terra incognita: hoe keken Romeinen en latere schrijvers naar onbekende landen en volkeren? "
             "Lees de tekst goed, tik op een onderstreept woord voor de betekenis.")
TEKST = """De wereld van de Romeinen

Voor de Romeinen lag de wereld rond de Middellandse Zee, die ze trots mare nostrum, onze zee, noemden. Hoe verder je van Rome wegging, hoe vreemder het werd. Aan de randen stroomde volgens de oude Grieken de wereldzee, de Oceanus. Wat daarachter lag, was een terra incognita, een onbekend land.

De Romeinen hadden goede kaarten van hun wegen, zoals de Via Appia waarover Horatius reisde, en lijsten met afstanden en pleisterplaatsen (itineraria). Maar over verre gebieden wisten ze weinig. Ze haalden hun kennis uit Griekse boeken, uit verslagen van generaals en uit de verhalen van handelaars, zoals de mannen die barnsteen van de Oostzee naar Italië brachten.

Wie is een barbaar?

Het woord barbarus komt uit het Grieks. Voor Grieken klonk een vreemde taal als bar-bar: gebrabbel. Een barbaar was eerst gewoon iemand die geen Grieks sprak. Later betekende het ook iemand zonder beschaving: geen steden, geen wetten, geen geschreven taal. De Romeinen namen dat idee over, ook al werden ze zelf eerst door de Grieken als barbaren gezien.

Toch keken Romeinse schrijvers niet altijd neer op barbaren. Tacitus prijst in zijn Germania de eenvoud en de trouw van de Germanen en houdt zo zijn eigen volk een spiegel voor: de Romeinse weelde (luxuria) maakt barnsteen duur, terwijl het voor de Aestii waardeloos is. Zo'n beschrijving van een volk, zijn gewoonten en zijn land noemen we etnografie. Herodotus had dat al gedaan in de vijfde eeuw voor Christus.

Het onbekende als gevaar

Veel verhalen over verre landen zijn vol monsters en wonderen. In de Aeneis ontsnappen de Trojanen aan Charybdis en zien ze de Cyclopen. Tacitus eindigt met mensen met een dierenlichaam, maar laat dat verhaal eerlijk in het midden. In de middeleeuwen vulden kaartmakers lege plekken met draken en vreemde wezens. Het onbekende was spannend en angstaanjagend tegelijk.

Van reisverslag tot ontdekkingsreis

In de dertiende eeuw schreef Willem van Rubroek nuchter wat hij bij de Mongolen zag, en zei eerlijk wat hij niet wist. In 1492 opende de reis van Columbus een Nieuwe Wereld. Humanisten als Pietro Bembo probeerden die nieuwe dingen in het Latijn te beschrijven: ze vergeleken maïs met graan en kolibries met onze vogels, omdat er nog geen woorden voor bestonden. Nicolaas Cleynaerts trok naar Fez om de taal en de cultuur van de islamitische wereld van binnenuit te leren kennen.

Het Latijn bleef in al die eeuwen de taal waarin geleerden over de wereld schreven. Een kaart van de wereld heette een mappa mundi, en de woorden voor nieuwe dieren en planten kregen vaak een Latijnse naam die we vandaag nog gebruiken."""
WOORDEN = Wl(
    ("mare", "mare nostrum: onze zee, de Middellandse Zee"),
    ("Oceanus", "de wereldzee rond de bewoonde aarde"),
    ("incognita", "terra incognita: onbekend land"),
    ("itineraria", "van itinerarium, de reisroute, de lijst met afstanden"),
    ("barbarus", "de vreemdeling, de barbaar"),
    ("luxuria", "de weelde, de verkwisting"),
    ("etnografie", "de beschrijving van een volk"),
    ("mappa", "mappa mundi: de wereldkaart"),
)

VRAGEN = [
    mk("Hoe noemden de Romeinen de Middellandse Zee?",
       ["mare nostrum", "Oceanus", "mare pigrum", "terra incognita"], 0,
       "Onze zee: alle landen rond de Middellandse Zee hoorden bij het Romeinse rijk."),
    tabel("Klopt dit over de kennis van de Romeinen?",
          [("Ze hadden goede lijsten met wegen en afstanden.", J),
           ("Over verre gebieden wisten ze weinig.", J),
           ("Ze gebruikten verhalen van handelaars.", J),
           ("Ze hadden satellietbeelden van Germanië.", F),
           ("Ze kenden Amerika.", F)],
          "Itineraria gaven de routes en pleisterplaatsen langs de wegen. Voor de verre landen waren ze afhankelijk van Griekse boeken en verhalen."),
    mk("Waar komt het woord barbaar vandaan?",
       ["vreemde taal klonk als bar-bar", "van een volk dat Barbari heette", "van het Latijnse barba, baard", "van een Germaanse god"], 0,
       "Voor Grieken klonk een vreemde taal als gebrabbel. Een barbaar was eerst iemand die geen Grieks sprak."),
    tabel("Hoe veranderde de betekenis van barbaar?",
          [("Eerst: iemand die geen Grieks sprak.", J),
           ("Later: iemand zonder beschaving.", J),
           ("De Grieken noemden de Romeinen altijd het meest beschaafde volk.", F),
           ("Het woord betekende altijd iemand met een baard.", F)],
          "Een barbaar was later iemand zonder steden, wetten of geschreven taal: een oordeel vanuit de eigen cultuur."),
    mk("Waarom prijst Tacitus de Germanen soms?",
       ["als spiegel voor Rome", "omdat hij zelf een Germaan was", "omdat ze Rome veroverd hadden", "omdat ze goed Latijn spraken"], 0,
       "Door de eenvoud van de barbaren te tonen, bekritiseert hij de Romeinse weelde (luxuria)."),
    mk("Wat is etnografie?",
       ["de beschrijving van een volk", "de leer van de sterren", "de geschiedenis van een stad", "de leer van de getallen"], 0,
       "Van het Griekse ethnos (volk) en graphein (schrijven). De Germania van Tacitus is een etnografie."),
    keuze("De eerste grote etnograaf was de Griek [[*Herodotus|Homerus|Plato]]. Hij schreef in de [[*vijfde eeuw voor Christus|eerste eeuw na Christus|middeleeuwen]].",
          "Herodotus beschreef de Egyptenaren, de Perzen en de Skythen in zijn Historiën."),
    tabel("Welke gevaren en wonderen komen voor in de teksten van deze cursus?",
          [("Charybdis en de Cyclopen bij Vergilius.", J),
           ("Mensen met een dierenlichaam bij Tacitus.", J),
           ("Draken bij Cicero in zijn brief aan Tiro.", F),
           ("Ruimteschepen bij Ausonius.", F)],
          "Het onbekende was spannend en angstaanjagend tegelijk. Tacitus laat zijn verhaal over de Hellusii en Oxiones wel eerlijk in het midden."),
    mk("Wat deden middeleeuwse kaartmakers met lege plekken?",
       ["ze tekenden er draken in", "ze lieten ze wit", "ze schreven er gedichten", "ze tekenden er steden"], 0,
       "Ze vulden de lege plekken met draken en vreemde wezens: het onbekende werd zo zichtbaar gevaarlijk."),
    mk("Wat is bijzonder aan het verslag van Rubroek?",
       ["hij zegt wat hij niet weet", "hij verzint veel monsters", "hij schrijft in verzen", "hij was er nooit"], 0,
       "Non intellexi quod ipsi recondant thesaurum cum mortuis: hij zegt eerlijk dat hij iets niet gehoord heeft."),
    keuze("Bembo beschrijft maïs door ze te vergelijken met [[*graan|rijst|aardappelen]], omdat er nog geen [[*woord|plant|kaart]] voor bestond.",
          "Wie iets nieuws beschrijft, vergelijkt het met iets wat de lezer kent. Ook kolibries worden met onze vogels vergeleken."),
    mk("Waarom trok Cleynaerts naar Fez?",
       ["om Arabisch te leren", "om er koning te worden", "om er handel te drijven", "om er oorlog te voeren"], 0,
       "Hij wilde de taal en de cultuur van de islamitische wereld van binnenuit leren kennen."),
    tabel("Klopt dit over de rol van het Latijn?",
          [("Geleerden schreven in het Latijn over de wereld.", J),
           ("Nieuwe dieren en planten kregen vaak een Latijnse naam.", J),
           ("Het Latijn verdween meteen na de Romeinen.", F),
           ("Een wereldkaart heette een terra incognita.", F)],
          "Ook vandaag hebben planten en dieren een wetenschappelijke naam in het Latijn, zoals Homo sapiens."),
    koppel("Koppel de schrijver aan het land dat hij beschrijft.",
           [["Tacitus", "Germanië"], ["Rubroek", "het Mongoolse rijk"], ["Bembo", "de eilanden van Columbus"], ["Cleynaerts", "Marokko"]],
           ["Brittannië"],
           "Elk van hen beschrijft een land dat voor zijn lezers onbekend was."),
    mk("Wat bedoelden de Grieken met de Oceanus?",
       ["de wereldzee", "de Middellandse Zee bij Rome", "de Zwarte Zee in het oosten", "de rivier de Nijl"], 0,
       "Volgens de oude Grieken stroomde de Oceanus als een grote rivier rond de bewoonde wereld."),
    mk("Wat betekent terra incognita?",
       ["onbekend land", "beloofd land", "vijandig land", "verwoest land"], 0,
       "Incognitus komt van in (niet) en cognitus (gekend). Het thema van dit deel van de cursus."),
    keuze("Het onbekende was voor de oude schrijvers [[*spannend en angstaanjagend|saai en onbelangrijk|altijd mooi]]. Daarom staan er in hun verhalen vaak [[*monsters en wonderen|enkel feiten|getallen]].",
          "Het onbekende prikkelt de verbeelding. Pas later kwamen nuchtere verslagen zoals dat van Rubroek."),
    mk("Waar haalden handelaars barnsteen vandaan?",
       ["aan de Oostzee", "uit de woestijn in Egypte", "uit de bergen van Spanje", "van de vulkaan op Sicilië"], 0,
       "De barnsteenroute liep van de kust van de Oostzee naar Italië. Tacitus noemt de Aestii, die het op het strand verzamelden."),
    sleep("Vul aan: een onbekend land heet in het Latijn terra [[incognita]], een wereldkaart heet een [[mappa]] mundi.",
          ["nota", "tabula"],
          "Twee Latijnse uitdrukkingen die we in het Nederlands nog gebruiken."),
    open_("Wat leren reisteksten ons over de schrijver zelf, en niet alleen over het verre land? Geef een voorbeeld uit deze cursus.",
          "Een reistekst toont hoe de schrijver naar de ander kijkt en wat hij normaal vindt. Tacitus prijst de Germanen om de Romeinse weelde te bekritiseren; Bembo vergelijkt alles met Europa, omdat dat zijn maatstaf is; Rubroek schrijft voor zijn koning en let op wat praktisch nuttig is. Het woord barbaar zelf toont hoe een volk zijn eigen taal en cultuur als norm neemt.",
          "Denk aan Tacitus, Bembo of Rubroek en aan het woord barbaar."),
]
