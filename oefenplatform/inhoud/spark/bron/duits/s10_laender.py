# -*- coding: utf-8 -*-
from _b import *

TITEL = "Deutschland, Österreich, die Schweiz und Ostbelgien: waar spreekt men Duits?"
BRON = EIGEN + " Feiten over landen en talen: algemene kennis, ook te vinden op de website van de Duitstalige Gemeenschap (ostbelgien.eu)."
INLEIDING = ("Waar gaat het over? Je ontdekt waar mensen Duits spreken, ook in België. Je leert vraagwoorden zoals wer, was, wo en wie. "
             "Lees eerst de tekst, tik op een onderstreept woord voor de betekenis.")
UITLEG = ("Waar spreekt men Duits? In Deutschland (hoofdstad Berlin), Österreich (Oostenrijk, hoofdstad Wien) en in een groot deel van die Schweiz (Zwitserland). "
          "Ook in België: in het oosten, rond Eupen en Sankt Vith, spreken ongeveer 80 000 mensen Duits. Dat is de Duitstalige Gemeenschap, ook Ostbelgien genoemd. Duits is dus een van de drie officiële talen van België.\n\n"
          "Vraagwoorden. Wer? (wie?) Was? (wat?) Wo? (waar?) Woher? (waar vandaan?) Wohin? (waarheen?) Wann? (wanneer?) Wie? (hoe?) Warum? (waarom?) "
          "Let op: wer is wie, en wie is hoe. Dat is verwarrend voor wie Nederlands spreekt.\n\n"
          "Landen en talen. Ich komme aus Belgien. Ich spreche Niederländisch, Französisch und ein bisschen Deutsch. Er kommt aus Österreich. Sie wohnt in der Schweiz.")
TEKST = ("Hallo, ich bin Lukas. Ich komme aus Eupen. Eupen liegt in Belgien, ganz nah an der Grenze zu Deutschland. "
         "Bei uns spricht man Deutsch, auch in der Schule. Meine Oma wohnt in Wien, in Österreich. Im Sommer fahren wir mit dem Zug zu ihr. "
         "Meine Tante wohnt in Zürich, in der Schweiz. Dort spricht man auch Deutsch, aber es klingt ein bisschen anders. Wie viele Sprachen sprichst du?")
WOORDEN = Wl(
    ("komme aus", "kom uit"),
    ("liegt", "ligt"),
    ("Grenze", "grens"),
    ("spricht man", "spreekt men"),
    ("Wien", "Wenen"),
    ("Österreich", "Oostenrijk"),
    ("Zug", "trein"),
    ("Tante", "tante"),
    ("Schweiz", "Zwitserland"),
    ("Dort", "daar"),
    ("klingt", "klinkt"),
    ("Sprachen", "talen"),
)
VRAGEN = [
    mk("Waar komt Lukas vandaan?", ["uit Eupen", "uit Wenen", "uit Zürich", "uit Berlijn"], 0,
       "Ich komme aus Eupen. Eupen ligt in België, dicht bij Duitsland."),
    tabel("Klopt dit volgens de tekst?",
          [("Eupen ligt in België.", J), ("In de school van Lukas spreekt men Frans.", F), ("De oma woont in Wenen.", J),
           ("Ze gaan met de trein naar oma.", J), ("De tante woont in Duitsland.", F), ("Het Duits in Zwitserland klinkt precies hetzelfde.", F)],
          "Bei uns spricht man Deutsch, auch in der Schule. De tante woont in Zürich, in Zwitserland, en daar klinkt het Duits een beetje anders."),
    mk("Hoe heet de hoofdstad van Oostenrijk in het Duits?", ["Wien", "Berlin", "Bern", "Zürich"], 0,
       "Wien is Wenen. Berlin is de hoofdstad van Duitsland."),
    mk("Waar spreken mensen in België Duits?", ["rond Eupen", "aan de kust", "in Antwerpen", "rond Namen"], 0,
       "In Ostbelgien, rond Eupen en Sankt Vith, is Duits de taal van de mensen."),
    tabel("Is dit waar?",
          [("Duits is een officiële taal in België.", J), ("In Oostenrijk spreekt men Duits.", J), ("In Zwitserland spreken veel mensen Duits.", J),
           ("Österreich is Australië.", F), ("Die Schweiz is Zweden.", F), ("In Duitsland is de hoofdstad Wenen.", F)],
          "Österreich is Oostenrijk en die Schweiz is Zwitserland. Berlin is de hoofdstad van Duitsland."),
    mk("Wat betekent het vraagwoord wer?", ["wie", "waar", "wat", "hoe"], 0,
       "Wer is wie. Opgelet: het Duitse wie betekent hoe."),
    mk("Wat betekent het Duitse vraagwoord wie?", ["hoe", "wie", "wanneer", "waarom"], 0,
       "Wie geht's? Hoe gaat het? Wie heißt du? Hoe heet je?"),
    koppel("Koppel het vraagwoord aan de vertaling.",
           [["Wo?", "Waar?"], ["Wann?", "Wanneer?"], ["Warum?", "Waarom?"], ["Was?", "Wat?"]],
           ["Welke?"],
           "Welke is welcher, welche of welches."),
    keuze("Vul aan: [[*Woher|Wohin|Wann]] kommst du? Ich komme aus Belgien.",
          "Woher? betekent waar vandaan? Het antwoord begint met aus."),
    keuze("Vul aan: [[*Wo|Wer|Was]] wohnt deine Oma? In Wien.",
          "Wo? is waar? Het antwoord is een plaats."),
    keuze("Vul aan: [[*Wer|Wie|Wo]] ist das? Das ist meine Tante.",
          "Wer? is wie? Het antwoord is een persoon."),
    inv("Vul aan: Ich ___ aus Belgien. (ik kom uit België)", ["komme"],
        "Kommen: ich komme, du kommst, er kommt."),
    mk("Wat betekent Bei uns spricht man Deutsch?", ["Bij ons spreekt men Duits.", "Bij ons spreekt een man Duits.", "Wij spreken geen Duits.", "Wij leren Duits op school."], 0,
       "Man betekent men: iedereen in het algemeen, niet een man."),
    inv("Typ het Duitse woord voor Duitsland.", ["Deutschland"],
        "Deutschland: Duitsland. Deutsch is de taal."),
    mk("Wat betekent die Grenze?", ["de grens", "de grote stad", "de groene weide", "de gracht"], 0,
       "Die Grenze is de grens tussen twee landen."),
    mk("Hoe reist de familie in de zomer naar oma?", ["met de trein", "met het vliegtuig", "met de auto", "met de fiets"], 0,
       "Mit dem Zug: met de trein."),
    keuze("Vul aan: Er [[*spricht|sprecht|spreche]] Deutsch und Französisch.",
          "Sprechen verandert bij du en er: du sprichst, er spricht."),
    mk("Welke taal is Niederländisch?", ["Nederlands", "Noors", "Nederduits", "Deens"], 0,
       "Niederländisch is Nederlands. Französisch is Frans, Englisch is Engels."),
    inv("Typ het Duitse vraagwoord voor waarom.", ["warum"],
        "Warum? Waarom? Je antwoordt met weil of denn: omdat, want."),
    mk("Wat betekent Wie viele Sprachen sprichst du?", ["Hoeveel talen spreek jij?", "Welke talen leer jij?", "Waar spreek jij talen?", "Wie spreekt veel talen?"], 0,
       "Wie viele? is hoeveel? Die Sprache is de taal."),
]
