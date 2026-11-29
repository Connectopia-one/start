# -*- coding: utf-8 -*-
from _b import *

TITEL = "Mein Tag: mijn dag en werkwoorden in de tegenwoordige tijd"
BRON = EIGEN
INLEIDING = ("Waar gaat het over? Je vertelt wat je op een gewone dag doet. Je leert hoe Duitse werkwoorden veranderen bij ich, du, er "
             "en hoe een werkwoord als aufstehen in twee stukken valt. Lees eerst de tekst, tik op een onderstreept woord voor de betekenis.")
UITLEG = ("Werkwoorden. Het hele werkwoord eindigt op -en: spielen, wohnen, lernen. Je haalt -en weg en zet er een uitgang aan: "
          "ich spiele, du spielst, er/sie/es spielt, wir spielen, ihr spielt, sie spielen. Let op: bij du komt -st, bij er -t.\n\n"
          "Een paar werkwoorden veranderen ook in het midden: essen (eten) wordt du isst, er isst. Fahren (rijden) wordt du fährst, er fährt. Lesen wordt er liest.\n\n"
          "Werkwoorden die splitsen. aufstehen (opstaan), anziehen (aankleden), fernsehen (tv kijken). Het eerste stukje gaat naar het einde van de zin: "
          "Ich stehe um sieben Uhr auf. Net zoals in het Nederlands: ik sta om zeven uur op.\n\n"
          "Het uur vooraan. Begin je de zin met een tijd, dan komt het werkwoord meteen daarna: Um acht Uhr fahre ich zur Schule.")
TEKST = ("Ich stehe jeden Tag um sieben Uhr auf. Zuerst dusche ich, dann ziehe ich mich an. Zum Frühstück esse ich ein Brot mit Käse. "
         "Um acht Uhr fahre ich mit dem Fahrrad zur Schule. Mein Bruder fährt mit dem Bus. "
         "Nach der Schule mache ich meine Hausaufgaben. Am Abend sehe ich ein bisschen fern oder ich lese ein Buch. Um neun Uhr gehe ich ins Bett.")
WOORDEN = Wl(
    ("stehe", "sta (aufstehen: opstaan)"),
    ("jeden Tag", "elke dag"),
    ("Zuerst", "eerst"),
    ("dusche", "douche"),
    ("ziehe ich mich an", "kleed ik me aan"),
    ("Frühstück", "ontbijt"),
    ("Käse", "kaas"),
    ("Fahrrad", "fiets"),
    ("Hausaufgaben", "huiswerk"),
    ("Abend", "avond"),
    ("sehe", "kijk (fernsehen: tv kijken)"),
    ("ins Bett", "naar bed"),
)
VRAGEN = [
    mk("Hoe laat staat de schrijver op?", ["om zeven uur", "om acht uur", "om negen uur", "om half zeven"], 0,
       "Ich stehe um sieben Uhr auf: ik sta om zeven uur op."),
    tabel("Klopt dit volgens de tekst?",
          [("De schrijver douchet eerst.", J), ("Bij het ontbijt eet de schrijver een boterham met kaas.", J), ("De schrijver gaat met de bus naar school.", F),
           ("De broer neemt de bus.", J), ("Na school speelt de schrijver eerst buiten.", F), ("De schrijver gaat om tien uur slapen.", F)],
          "De schrijver fietst: mit dem Fahrrad. Na school maakt hij of zij huiswerk, en om neun Uhr, negen uur, gaat het naar bed."),
    mk("Wat betekent Hausaufgaben?", ["huiswerk", "huishouden", "huisdieren", "taken in de klas"], 0,
       "Hausaufgaben zijn taken voor thuis: huiswerk."),
    inv("Vul aan: ich spiele, du ___ (spielen)", ["spielst"],
        "Bij du komt -st: du spielst."),
    inv("Vul aan: er ___ (wohnen)", ["wohnt"],
        "Bij er, sie, es komt -t: er wohnt."),
    keuze("Vul aan: Wir [[*lernen|lernt|lernst]] Deutsch.",
          "Bij wir blijft het hele werkwoord staan: wir lernen."),
    keuze("Vul aan: Du [[*isst|esst|essen]] ein Brot.",
          "Essen verandert bij du en er: du isst, er isst."),
    keuze("Vul aan: Mein Bruder [[*fährt|fahrt|fahre]] mit dem Bus.",
          "Fahren krijgt een ä bij du en er: du fährst, er fährt."),
    tabel("Is de vorm juist?",
          [("ich mache", J), ("du kommst", J), ("sie spielt", J), ("er spielen", F), ("ich wohnt", F), ("du lernt", F)],
          "Juist is er spielt, ich wohne en du lernst."),
    mk("Waar komt auf in de zin met aufstehen?", ["Ich stehe um sieben Uhr auf.", "Ich aufstehe um sieben Uhr.", "Ich stehe auf um sieben Uhr auf.", "Auf ich stehe um sieben Uhr."], 0,
       "Het stukje auf gaat naar het einde: ich stehe ... auf."),
    mk("Wat betekent Ich sehe fern?", ["Ik kijk tv.", "Ik kijk ver.", "Ik zie niets.", "Ik zie je straks."], 0,
       "Fernsehen is tv kijken. Fern betekent ver: beelden van ver weg."),
    keuze("Vul aan: Um acht Uhr [[*fahre ich|ich fahre|fahren ich]] zur Schule.",
          "Begint de zin met een tijd, dan komt het werkwoord meteen daarna: Um acht Uhr fahre ich."),
    mk("Welke zin is juist?", ["Am Abend lese ich ein Buch.", "Am Abend ich lese ein Buch.", "Am Abend ein Buch ich lese.", "Ich am Abend lese ein Buch."], 0,
       "Het werkwoord staat op de tweede plaats: Am Abend (1) lese (2) ich ein Buch."),
    inv("Typ het Duitse woord voor ontbijt (zonder lidwoord).", ["Frühstück", "Fruhstuck", "Fruehstueck"],
        "Das Frühstück: het ontbijt."),
    mk("Wat betekent Zuerst dusche ich, dann ziehe ich mich an?", ["Eerst douche ik, dan kleed ik me aan.", "Eerst kleed ik me aan, dan douche ik.", "Ik douche en ik ga naar bed.", "Ik douche nooit 's morgens."], 0,
       "Zuerst is eerst, dann is dan. Sich anziehen is zich aankleden."),
    koppel("Koppel het werkwoord aan de vertaling.",
           [["aufstehen", "opstaan"], ["lernen", "leren"], ["fahren", "rijden"], ["lesen", "lezen"]],
           ["slapen"],
           "Slapen is schlafen."),
    mk("Hoe zeg je: hij leest?", ["er liest", "er lest", "er lesen", "er leset"], 0,
       "Lesen verandert bij du en er: du liest, er liest."),
    inv("Vul aan: Ich gehe um neun Uhr ins ___. (naar bed)", ["Bett"],
        "Ins Bett gehen: naar bed gaan."),
    mk("Hoe gaat de schrijver naar school?", ["met de fiets", "te voet", "met de auto", "met de tram"], 0,
       "Mit dem Fahrrad: met de fiets."),
    mk("Wat doet de schrijver 's avonds volgens de tekst?", ["tv kijken of lezen", "voetballen met vrienden", "eerst huiswerk maken", "met de hond wandelen"], 0,
       "Am Abend sehe ich ein bisschen fern oder ich lese ein Buch."),
]
