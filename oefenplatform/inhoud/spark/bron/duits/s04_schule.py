# -*- coding: utf-8 -*-
from _b import *

TITEL = "In der Schule: vakken, schoolspullen en ein, eine, kein"
BRON = EIGEN
INLEIDING = ("Waar gaat het over? Je leert de Duitse namen van vakken en schoolspullen. Je leert ook ein, eine en kein (geen) "
             "en het werkwoord sein (zijn). Lees eerst de tekst, tik op een onderstreept woord voor de betekenis.")
UITLEG = ("Vakken. Mathe (wiskunde), Deutsch, Englisch, Französisch, Geschichte (geschiedenis), Erdkunde (aardrijkskunde), Biologie, Sport (lichamelijke opvoeding), Kunst (beeld) en Musik.\n\n"
          "Schoolspullen. der Bleistift (potlood), der Kuli (balpen), der Radiergummi (gom), das Heft (schrift), das Buch (boek), das Lineal (lat), die Schere (schaar), die Schultasche (boekentas).\n\n"
          "Kein. Kein betekent geen. Je gebruikt het zoals ein: kein Heft, keine Schere. Ich habe keinen Kuli: ik heb geen balpen (mannelijk woord na haben: keinen).\n\n"
          "Sein. ich bin, du bist, er/sie/es ist, wir sind, ihr seid, sie sind. Mathe ist toll: wiskunde is tof. Zo zeg je wat je van een vak vindt: toll, super, interessant, langweilig (saai), schwer (moeilijk), leicht (gemakkelijk).")
TEKST = ("Ich bin im ersten Jahr der Sekundarschule. Mein Lieblingsfach ist Biologie, denn ich mag Tiere. Mathe ist schwer, aber unsere Lehrerin erklärt gut. "
         "Englisch ist leicht für mich. Geschichte finde ich langweilig. "
         "In meiner Schultasche habe ich zwei Hefte, ein Buch und ein Mäppchen. Heute habe ich keinen Kuli. Mein Freund Ben leiht mir einen Kuli. Danke, Ben!")
WOORDEN = Wl(
    ("ersten Jahr", "eerste jaar"),
    ("Sekundarschule", "middelbare school"),
    ("Lieblingsfach", "lievelingsvak"),
    ("denn", "want"),
    ("schwer", "moeilijk"),
    ("Lehrerin", "lerares"),
    ("erklärt", "legt uit"),
    ("leicht", "gemakkelijk"),
    ("langweilig", "saai"),
    ("Schultasche", "boekentas"),
    ("Mäppchen", "pennenzak"),
    ("keinen Kuli", "geen balpen"),
    ("leiht", "leent (uit)"),
)
VRAGEN = [
    mk("Welk vak is Erdkunde?", ["aardrijkskunde", "geschiedenis", "biologie", "wiskunde"], 0,
       "Erdkunde komt van Erde, de aarde: aardrijkskunde."),
    mk("Wat betekent Geschichte?", ["geschiedenis", "aardrijkskunde", "een verhaal", "muziek"], 0,
       "Geschichte is geschiedenis als vak. Het kan ook een verhaal betekenen, maar als vak is het geschiedenis."),
    koppel("Koppel het schoolwoord aan de vertaling.",
           [["der Bleistift", "het potlood"], ["das Heft", "het schrift"], ["die Schere", "de schaar"], ["das Lineal", "de lat"]],
           ["de boekentas"],
           "De boekentas is die Schultasche."),
    inv("Typ het Duitse woord voor boek (zonder lidwoord).", ["Buch"],
        "Das Buch, het boek. Ch na een u klinkt als de g in boeg."),
    mk("Wat betekent langweilig?", ["saai", "lang", "moeilijk", "traag"], 0,
       "Langweilig is saai. Het lijkt op lang, maar het betekent iets anders: een les die lang lijkt duren."),
    tabel("Klopt dit volgens de tekst?",
          [("Het lievelingsvak is biologie.", J), ("De schrijver vindt wiskunde gemakkelijk.", F), ("Engels is gemakkelijk.", J),
           ("Geschiedenis vindt de schrijver saai.", J), ("In de boekentas zitten drie schriften.", F), ("Ben vergeet zijn balpen.", F)],
          "Mathe ist schwer: wiskunde is moeilijk. Er zitten zwei Hefte in de tas. De schrijver heeft geen balpen, en Ben leent er een uit."),
    mk("Waarom vindt de schrijver biologie het leukst?", ["omdat het van dieren houdt", "omdat de lerares goed uitlegt", "omdat het zo gemakkelijk is", "omdat Ben in dezelfde klas zit"], 0,
       "Denn ich mag Tiere: want ik hou van dieren."),
    inv("Vul aan met sein: Mathe ___ schwer.", ["ist"],
        "Er, sie, es ist. Mathe ist schwer: wiskunde is moeilijk."),
    keuze("Vul aan: Ich [[*bin|ist|bist]] im ersten Jahr.",
          "Bij ich hoort bin: ich bin."),
    keuze("Vul aan: Wir [[*sind|seid|ist]] in der Schule.",
          "Bij wir hoort sind: wir sind, wij zijn."),
    mk("Wat betekent Ich habe kein Heft?", ["Ik heb geen schrift.", "Ik heb een schrift.", "Ik heb het schrift niet nodig.", "Ik wil een schrift."], 0,
       "Kein betekent geen."),
    keuze("Vul aan: Ich habe [[*keine|kein|keinen]] Schere.",
          "Schere is een die-woord, dus keine Schere, net zoals eine Schere."),
    keuze("Vul aan: Hast du [[*einen|eine|ein]] Bleistift?",
          "Bleistift is een der-woord. Na haben wordt ein dan einen."),
    tabel("Is dit juist Duits?",
          [("ein Buch", J), ("eine Schere", J), ("kein Heft", J), ("eine Bleistift", F), ("ein Schultasche", F), ("keine Buch", F)],
          "Juist is ein Bleistift (der), eine Schultasche (die) en kein Buch (das)."),
    mk("Welk woord betekent gemakkelijk?", ["leicht", "schwer", "langweilig", "toll"], 0,
       "Leicht is gemakkelijk en ook licht. Schwer is moeilijk en ook zwaar."),
    mk("Hoe zeg je: mijn lievelingsvak is muziek?", ["Mein Lieblingsfach ist Musik.", "Ich bin Lieblingsfach Musik.", "Musik hat mein Lieblingsfach.", "Mein Lieblingsfach sind Musik."], 0,
       "Mein Lieblingsfach ist ...: mijn lievelingsvak is ..."),
    inv("Typ het Duitse woord voor wiskunde dat leerlingen gebruiken (kort woord).", ["Mathe"],
        "Mathe is kort voor Mathematik."),
    mk("Wat is ein Mäppchen?", ["een pennenzak", "een kaart", "een klein boekje", "een map met bladen"], 0,
       "Das Mäppchen is de pennenzak met je potloden en balpennen."),
    mk("Wat betekent unsere Lehrerin erklärt gut?", ["Onze lerares legt goed uit.", "Onze lerares leert goed.", "Onze lerares kijkt goed na.", "Onze lerares is lief."], 0,
       "Erklären is uitleggen. Die Lehrerin is de lerares, der Lehrer de leraar."),
    mk("Welk vak is Sport?", ["turnen", "techniek", "muziekles", "beeld"], 0,
       "In Duitse scholen heet de turnles Sport."),
]
