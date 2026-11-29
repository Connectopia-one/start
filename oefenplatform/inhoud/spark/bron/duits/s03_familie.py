# -*- coding: utf-8 -*-
from _b import *

TITEL = "Meine Familie: familie, huisdieren en der, die, das"
BRON = EIGEN
INLEIDING = ("Waar gaat het over? Je leert je familie en je huisdieren voorstellen. Je leert ook de drie Duitse lidwoorden der, die en das, "
             "en het werkwoord haben (hebben). Lees eerst de tekst, tik op een onderstreept woord voor de betekenis.")
UITLEG = ("Der, die, das. Het Duits heeft drie woorden voor de en het. Der voor mannelijke woorden (der Vater, der Hund), die voor vrouwelijke (die Mutter, die Katze), "
          "das voor onzijdige (das Kind, das Pferd). In het meervoud is het altijd die: die Kinder. Leer het lidwoord er altijd bij. Duitse zelfstandige naamwoorden schrijf je altijd met een hoofdletter.\n\n"
          "Ein en eine. Een is ein bij der- en das-woorden (ein Bruder, ein Kind) en eine bij die-woorden (eine Schwester).\n\n"
          "Haben. ich habe, du hast, er/sie/es hat, wir haben, ihr habt, sie haben. Ich habe eine Schwester: ik heb een zus. "
          "Na haben wordt ein bij mannelijke woorden einen: Ich habe einen Bruder, ich habe einen Hund.\n\n"
          "Mijn en jouw. mein Vater, meine Mutter, mein Kind. dein Bruder, deine Schwester. Bij die-woorden en in het meervoud komt er een e bij: meine Eltern.")
TEKST = ("Das ist meine Familie. Mein Vater heißt Peter und meine Mutter heißt Anna. Ich habe einen Bruder und eine Schwester. "
         "Mein Bruder Tim ist neun. Meine Schwester Mia ist sechzehn. Meine Oma wohnt bei uns. "
         "Wir haben auch Haustiere: einen Hund und zwei Katzen. Der Hund heißt Bello. Die Katzen schlafen den ganzen Tag. "
         "Hast du auch Geschwister?")
WOORDEN = Wl(
    ("Vater", "vader"),
    ("Mutter", "moeder"),
    ("Bruder", "broer"),
    ("Schwester", "zus"),
    ("Oma", "oma"),
    ("bei uns", "bij ons"),
    ("Haustiere", "huisdieren"),
    ("Hund", "hond"),
    ("Katzen", "katten"),
    ("schlafen", "slapen"),
    ("den ganzen Tag", "de hele dag"),
    ("Geschwister", "broers en zussen"),
)
VRAGEN = [
    mk("Wat betekent die Mutter?", ["de moeder", "de vader", "de zus", "de oma"], 0,
       "Die Mutter is de moeder. Der Vater is de vader."),
    mk("Wat betekent der Bruder?", ["de broer", "de zus", "de neef", "de vader"], 0,
       "Der Bruder is de broer. Die Schwester is de zus."),
    mk("Wat betekent die Geschwister?", ["broers en zussen", "de grootouders", "de ouders", "de kinderen"], 0,
       "Geschwister zijn je broers en zussen samen. Die Eltern zijn de ouders, die Großeltern de grootouders."),
    tabel("Klopt dit volgens de tekst?",
          [("De vader heet Peter.", J), ("Tim is negen jaar.", J), ("Mia is zes jaar.", F),
           ("Oma woont bij hen in huis.", J), ("Ze hebben twee honden.", F), ("De katten slapen de hele dag.", J)],
          "Mia ist sechzehn: zestien. Ze hebben einen Hund, één hond, en zwei Katzen, twee katten."),
    keuze("Vul aan: [[*Der|Die|Das]] Hund heißt Bello.",
          "Hund is een der-woord: der Hund."),
    keuze("Vul aan: [[*Die|Der|Das]] Katze schläft.",
          "Katze is een die-woord: die Katze."),
    keuze("Vul aan: [[*Das|Der|Die]] Kind spielt.",
          "Kind is een das-woord: das Kind. In het meervoud: die Kinder."),
    mk("Welk lidwoord krijgt een woord in het meervoud?", ["altijd die", "altijd der", "altijd das", "geen lidwoord"], 0,
       "In het meervoud is het lidwoord altijd die: die Kinder, die Hunde, die Katzen."),
    inv("Vul aan met haben: Ich ___ eine Schwester.", ["habe"],
        "Ich habe: ik heb."),
    inv("Vul aan met haben: Er ___ einen Hund.", ["hat"],
        "Er hat: hij heeft. Ich habe, du hast, er hat."),
    keuze("Vul aan: Du [[*hast|habe|hat]] zwei Katzen.",
          "Bij du hoort hast: du hast, jij hebt."),
    keuze("Vul aan: Ich habe [[*einen|eine|ein]] Bruder.",
          "Bruder is een der-woord. Na haben wordt ein dan einen: ich habe einen Bruder."),
    keuze("Vul aan: [[*Meine|Mein|Meinen]] Mutter heißt Anna.",
          "Mutter is een die-woord: meine Mutter. Bij der- en das-woorden is het mein: mein Vater."),
    tabel("Is het lidwoord juist?",
          [("der Vater", J), ("die Schwester", J), ("das Pferd", J), ("die Hund", F), ("der Katze", F), ("die Kind", F)],
          "Juist is der Hund, die Katze en das Kind."),
    koppel("Koppel het dier aan de vertaling.",
           [["der Hund", "de hond"], ["die Katze", "de kat"], ["das Pferd", "het paard"], ["der Vogel", "de vogel"]],
           ["de vis"],
           "De vis is der Fisch."),
    mk("Waarom schrijf je Hund met een hoofdletter?", ["Elk zelfstandig naamwoord krijgt er een.", "Het is de naam van een dier.", "Het staat helemaal vooraan in de zin.", "Het is eigenlijk een Engels woord."], 0,
       "In het Duits schrijf je alle zelfstandige naamwoorden met een hoofdletter: der Hund, die Schule, das Haus."),
    mk("Hoe vraag je: heb jij ook broers of zussen?", ["Hast du auch Geschwister?", "Bist du auch Geschwister?", "Hat du auch Geschwister?", "Habe du auch Geschwister?"], 0,
       "Bij du hoort hast: Hast du auch Geschwister?"),
    mk("Wat is die Oma van je moeder voor jou?", ["je overgrootmoeder", "je tante langs moederskant", "je oudere zus", "je nicht"], 0,
       "De oma van je moeder is je overgrootmoeder: die Urgroßmutter of Uroma."),
    inv("Typ het Duitse woord voor vader (zonder lidwoord).", ["Vater"],
        "Der Vater: de vader. De v klinkt als f: fater."),
    mk("Wat betekent Wir haben einen Hund?", ["We hebben een hond.", "We zijn een hond.", "We willen een hond.", "We zien een hond."], 0,
       "Wir haben: wij hebben."),
]
