# -*- coding: utf-8 -*-
from _b import *

TITEL = "Hobbys und Freizeit: hobby's en de plaats van het werkwoord"
BRON = EIGEN
INLEIDING = ("Waar gaat het over? Je vertelt over je hobby's en wat je in je vrije tijd doet. Je leert gern en lieber, "
             "en waar het werkwoord in een Duitse zin staat. Lees eerst de tekst, tik op een onderstreept woord voor de betekenis.")
UITLEG = ("Hobby's. Fußball spielen, schwimmen, tanzen, lesen, zeichnen (tekenen), malen (schilderen), Musik hören, Gitarre spielen, reiten (paardrijden), Rad fahren (fietsen), Computerspiele spielen.\n\n"
          "Gern en lieber. Ich spiele gern Fußball: ik voetbal graag. Ich schwimme lieber: ik zwem liever. Am liebsten lese ich: het liefst lees ik.\n\n"
          "Het werkwoord op plaats twee. In een gewone Duitse zin staat het werkwoord op de tweede plaats, net zoals in het Nederlands. "
          "Ich spiele am Samstag Fußball. Am Samstag spiele ich Fußball. Je ziet: als je met iets anders begint, komt ich na het werkwoord.\n\n"
          "Vragen. Bij een ja-neevraag staat het werkwoord vooraan: Spielst du Gitarre? Bij een vraag met een vraagwoord komt het werkwoord op plaats twee: Was machst du gern?")
TEKST = ("Was machst du in deiner Freizeit? Ich heiße Emma und ich habe viele Hobbys. Am Mittwoch gehe ich schwimmen. "
         "Am Samstag spiele ich Gitarre in einer Band. Ich zeichne auch gern, aber am liebsten lese ich Comics. "
         "Mein Freund Noah spielt lieber Computerspiele. Er spielt auch Fußball in einem Verein. Am Sonntag fahren wir zusammen Rad.")
WOORDEN = Wl(
    ("Freizeit", "vrije tijd"),
    ("viele", "veel"),
    ("schwimmen", "zwemmen"),
    ("Gitarre", "gitaar"),
    ("Band", "band, muziekgroep"),
    ("zeichne", "teken"),
    ("am liebsten", "het liefst"),
    ("Comics", "strips"),
    ("lieber", "liever"),
    ("Verein", "club"),
    ("zusammen", "samen"),
    ("Rad", "fiets (Rad fahren: fietsen)"),
)
VRAGEN = [
    mk("Wat doet Emma op woensdag?", ["zwemmen", "gitaar spelen", "fietsen", "voetballen"], 0,
       "Am Mittwoch gehe ich schwimmen."),
    tabel("Klopt dit volgens de tekst?",
          [("Emma speelt gitaar in een band.", J), ("Emma leest het liefst strips.", J), ("Emma tekent niet graag.", F),
           ("Noah speelt liever computerspelletjes.", J), ("Noah zit bij een basketbalclub.", F), ("Op zaterdag fietsen Emma en Noah samen.", F)],
          "Emma zeichnet auch gern: ze tekent ook graag. Noah voetbalt in einem Verein. Ze fietsen am Sonntag, op zondag."),
    mk("Wat betekent Freizeit?", ["vrije tijd", "vrijdag", "vriendschap", "vakantie"], 0,
       "Frei is vrij, die Zeit is de tijd."),
    koppel("Koppel de hobby aan de vertaling.",
           [["zeichnen", "tekenen"], ["tanzen", "dansen"], ["reiten", "paardrijden"], ["schwimmen", "zwemmen"]],
           ["zingen"],
           "Zingen is singen."),
    mk("Wat betekent Ich spiele gern Fußball?", ["Ik voetbal graag.", "Ik voetbal liever.", "Ik voetbal het liefst.", "Ik wil voetballen."], 0,
       "Gern is graag, lieber is liever, am liebsten is het liefst."),
    keuze("Vul aan: Ich lese gern, aber ich zeichne [[*lieber|gern|liebsten]].",
          "Lieber is liever. Ich zeichne lieber: ik teken liever."),
    inv("Vul aan: Am ___ lese ich Comics. (het liefst)", ["liebsten"],
        "Am liebsten: het liefst."),
    mk("Welke zin is juist?", ["Am Samstag spiele ich Gitarre.", "Am Samstag ich spiele Gitarre.", "Am Samstag Gitarre ich spiele.", "Ich am Samstag spiele Gitarre."], 0,
       "Het werkwoord staat op plaats twee. Begin je met Am Samstag, dan volgt eerst spiele en daarna ich."),
    mk("Hoe stel je een ja-neevraag?", ["Spielst du Gitarre?", "Du spielst Gitarre?", "Gitarre du spielst?", "Du Gitarre spielst?"], 0,
       "Bij een ja-neevraag staat het werkwoord vooraan: Spielst du ...?"),
    keuze("Vul aan: Was [[*machst du|du machst|machen du]] gern?",
          "Na een vraagwoord komt het werkwoord: Was machst du gern?"),
    tabel("Staat het werkwoord op de juiste plaats?",
          [("Ich höre gern Musik.", J), ("Heute spielt Noah Fußball.", J), ("Tanzt du gern?", J),
           ("Am Sonntag wir fahren Rad.", F), ("Heute Noah spielt Fußball.", F), ("Gern ich lese.", F)],
          "Juist is Am Sonntag fahren wir Rad, Heute spielt Noah Fußball en Gern lese ich."),
    inv("Typ het Duitse woord voor gitaar (zonder lidwoord).", ["Gitarre"],
        "Die Gitarre: de gitaar. Gitarre spielen: gitaar spelen."),
    mk("Wat betekent der Verein?", ["de club", "de vriend", "het veld", "de wedstrijd"], 0,
       "Der Verein is een club, zoals een voetbalclub."),
    keuze("Vul aan: Noah [[*spielt|spielst|spiele]] Computerspiele.",
          "Bij er, sie, es en een naam komt -t: Noah spielt."),
    mk("Wat betekent Wir fahren zusammen Rad?", ["We fietsen samen.", "We rijden samen met de auto.", "We spelen samen.", "We gaan samen naar huis."], 0,
       "Rad fahren is fietsen. Zusammen is samen."),
    inv("Vul aan: Ich höre gern ___. (muziek)", ["Musik"],
        "Musik hören: naar muziek luisteren."),
    mk("Hoe vraag je: wat doe jij in je vrije tijd?", ["Was machst du in deiner Freizeit?", "Wo bist du in deiner Freizeit?", "Wie heißt du in deiner Freizeit?", "Wann ist deine Freizeit?"], 0,
       "Was machst du ...? Wat doe jij ...?"),
    mk("Welke hobby heeft Emma het liefst?", ["strips lezen", "zwemmen", "gitaar spelen", "tekenen"], 0,
       "Am liebsten lese ich Comics: het liefst lees ik strips."),
    mk("Wat is zeichnen?", ["tekenen", "zingen", "zeilen", "zoeken"], 0,
       "Zeichnen is tekenen. Malen is schilderen."),
    mk("Waar voetbalt Noah?", ["bij een club", "op school", "in de tuin", "op straat"], 0,
       "Er spielt Fußball in einem Verein: bij een club."),
]
