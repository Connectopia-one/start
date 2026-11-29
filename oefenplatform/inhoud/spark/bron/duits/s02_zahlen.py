# -*- coding: utf-8 -*-
from _b import *

TITEL = "Zahlen, Tage und Uhrzeit: getallen, dagen en het uur"
BRON = EIGEN
INLEIDING = ("Waar gaat het over? Je leert tellen in het Duits, de dagen van de week en de maanden, en zeggen hoe laat het is. "
             "Lees eerst de tekst, tik op een onderstreept woord voor de betekenis.")
UITLEG = ("Tellen. eins, zwei, drei, vier, fünf, sechs, sieben, acht, neun, zehn, elf, zwölf. "
          "Daarna: dreizehn, vierzehn, fünfzehn, sechzehn, siebzehn, achtzehn, neunzehn, zwanzig. "
          "Net zoals in het Nederlands zeg je eerst de eenheid: einundzwanzig (21) is één-en-twintig. Tientallen: dreißig (30), vierzig, fünfzig, sechzig, siebzig, achtzig, neunzig, hundert.\n\n"
          "Dagen. Montag, Dienstag, Mittwoch, Donnerstag, Freitag, Samstag, Sonntag. Mittwoch is woensdag: het midden van de week. "
          "Maanden: Januar, Februar, März, April, Mai, Juni, Juli, August, September, Oktober, November, Dezember.\n\n"
          "Het uur. Wie spät ist es? betekent hoe laat is het? Es ist acht Uhr: het is acht uur. Halb neun is half negen, net zoals bij ons. "
          "Viertel nach acht is kwart na acht, Viertel vor neun is kwart voor negen. Um is om: um zehn Uhr, om tien uur.")
TEKST = ("Heute ist Mittwoch. Am Mittwoch habe ich nur am Morgen Schule. Der Unterricht beginnt um halb neun. "
         "Um zwölf Uhr gehe ich nach Hause. Am Nachmittag spiele ich Fußball. Das Training beginnt um Viertel nach drei. "
         "Meine Schwester hat am Samstag Geburtstag. Sie wird elf. Ihr Geburtstag ist am vierzehnten Mai.")
WOORDEN = Wl(
    ("Heute", "vandaag"),
    ("Mittwoch", "woensdag"),
    ("Morgen", "ochtend (am Morgen: 's ochtends)"),
    ("Unterricht", "les"),
    ("beginnt", "begint"),
    ("halb neun", "half negen"),
    ("nach Hause", "naar huis"),
    ("Nachmittag", "namiddag"),
    ("Viertel nach drei", "kwart na drie"),
    ("Schwester", "zus"),
    ("Geburtstag", "verjaardag"),
    ("wird", "wordt"),
)
VRAGEN = [
    mk("Hoe zeg je 7 in het Duits?", ["sieben", "siebzig", "sechs", "zehn"], 0,
       "Sieben is 7. Siebzig is 70."),
    mk("Welk getal is zwanzig?", ["20", "12", "2", "200"], 0,
       "Zwanzig is twintig. Zwei is 2, zwölf is 12."),
    inv("Typ in het Duits: 3", ["drei"],
        "Drei is 3. Ei klinkt als ai: drai."),
    mk("Hoe zeg je 21 in het Duits?", ["einundzwanzig", "zwanzigeins", "zweiundeins", "zwanzigundeins"], 0,
       "Zoals in het Nederlands: eerst de eenheid, dan het tiental. Ein-und-zwanzig: één-en-twintig."),
    mk("Welk getal is fünfzig?", ["50", "15", "5", "55"], 0,
       "Fünfzig is 50. Fünfzehn is 15, fünf is 5."),
    koppel("Koppel het Duitse getal aan het cijfer.",
           [["elf", "11"], ["zwölf", "12"], ["sechzehn", "16"], ["dreißig", "30"]],
           ["13"],
           "13 is dreizehn. Let op: zwölf is 12, niet twee."),
    mk("Welke dag is Mittwoch?", ["woensdag", "maandag", "middag", "vrijdag"], 0,
       "Mittwoch is woensdag, letterlijk het midden van de week."),
    mk("Welke dag komt na Freitag?", ["Samstag", "Donnerstag", "Sonntag", "Montag"], 0,
       "Freitag (vrijdag), dan Samstag (zaterdag) en Sonntag (zondag)."),
    tabel("Klopt dit?",
          [("Dienstag is dinsdag.", J), ("Donnerstag is donderdag.", J), ("Sonntag is zaterdag.", F),
           ("Montag is maandag.", J), ("Samstag is zondag.", F), ("März is mei.", F)],
          "Sonntag is zondag, Samstag is zaterdag en März is maart. Mei is Mai."),
    mk("Es ist halb neun. Hoe laat is het?", ["half negen", "half tien", "negen uur", "kwart na negen"], 0,
       "Halb neun is half negen, net zoals in het Nederlands."),
    mk("Hoe zeg je kwart na drie?", ["Viertel nach drei", "Viertel vor drei", "halb drei", "drei Uhr"], 0,
       "Nach is na, vor is voor. Viertel nach drei: kwart na drie."),
    inv("Vul aan: Wie ___ ist es? (hoe laat is het?)", ["spät"],
        "Wie spät ist es? Spät betekent laat. Je mag ook vragen: Wie viel Uhr ist es?"),
    keuze("Vul aan: Der Unterricht beginnt [[*um|am|im]] halb neun.",
          "Bij een uur gebruik je um: um halb neun, om half negen. Bij een dag gebruik je am: am Mittwoch."),
    keuze("Vul aan: [[*Am|Um|Im]] Samstag hat meine Schwester Geburtstag.",
          "Bij een dag gebruik je am: am Samstag, op zaterdag."),
    tabel("Klopt dit volgens de tekst?",
          [("Vandaag is het woensdag.", J), ("De les begint om negen uur.", F), ("Om twaalf uur gaat de schrijver naar huis.", J),
           ("De voetbaltraining begint om kwart na drie.", J), ("De zus wordt twaalf.", F), ("De zus verjaart op zondag.", F)],
          "De les begint um halb neun, om half negen. De zus wordt elf (elf jaar) en verjaart am Samstag, op zaterdag."),
    mk("Wanneer verjaart de zus volgens de tekst?", ["op 14 mei", "op 4 mei", "op 14 maart", "op 11 mei"], 0,
       "Am vierzehnten Mai: op veertien mei. Vierzehn is 14."),
    mk("Wat betekent Heute ist Montag?", ["Vandaag is het maandag.", "Morgen is het maandag.", "Gisteren was het maandag.", "Elke maandag."], 0,
       "Heute is vandaag. Morgen is morgen, gestern is gisteren."),
    inv("Typ de Duitse maand waarin Kerstmis valt.", ["Dezember"],
        "Kerstmis (Weihnachten) is op 25 Dezember."),
    mk("Hoeveel is zehn plus fünf?", ["fünfzehn", "fünfzig", "zwölf", "elf"], 0,
       "10 + 5 = 15, fünfzehn. Fünfzig is 50."),
    mk("Hoe zeg je: om tien uur?", ["um zehn Uhr", "am zehn Uhr", "zehn um Uhr", "im zehn Uhr"], 0,
       "Um zehn Uhr: om tien uur. Uhr betekent uur (en ook klok)."),
]
