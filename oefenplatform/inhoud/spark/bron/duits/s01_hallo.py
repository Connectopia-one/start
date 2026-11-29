# -*- coding: utf-8 -*-
from _b import *

TITEL = "Hallo! Begroeten, jezelf voorstellen en Duits uitspreken"
BRON = EIGEN
INLEIDING = ("Waar gaat het over? Je leert goeiedag en tot ziens zeggen in het Duits, en vertellen hoe je heet, hoe oud je bent en waar je woont. "
             "Je leert ook hoe je Duitse letters uitspreekt. Lees eerst de tekst, tik op een onderstreept woord voor de betekenis.")
UITLEG = ("Groeten. Hallo of Guten Tag zeg je overdag. 's Morgens zeg je Guten Morgen, 's avonds Guten Abend. Bij het slapengaan: Gute Nacht. "
          "Tot ziens is Auf Wiedersehen, tegen vrienden Tschüs. In het zuiden van Duitsland en in Oostenrijk hoor je ook Grüß Gott en Servus.\n\n"
          "Jezelf voorstellen. Ich heiße Lena: ik heet Lena. Ich bin zwölf Jahre alt: ik ben twaalf jaar. "
          "Ich komme aus Belgien: ik kom uit België. Ich wohne in Hasselt: ik woon in Hasselt. Vragen: Wie heißt du? Wie alt bist du? Woher kommst du? Wo wohnst du?\n\n"
          "Uitspraak. Ei klinkt als ai (heißen, drei). Ie klinkt als ie (Liebe). Sch klinkt als sj (Schule). "
          "W klinkt als onze w met de lippen tegen de tanden, bijna als v (Wie). V klinkt meestal als f (Vater). Z klinkt als ts (zwölf). "
          "De ß is een scherpe s, zoals ss (heißen). Op ä, ö en ü staan twee puntjes: de Umlaut. Ü klinkt als onze uu (Tschüs), ö als eu (schön).")
TEKST = ("Hallo! Ich heiße Lena. Ich bin zwölf Jahre alt. Ich komme aus Belgien und ich wohne in Hasselt. "
         "Das ist mein Freund Jonas. Er ist dreizehn. Jonas kommt aus Deutschland, aus Aachen. "
         "Aachen liegt ganz nah bei Belgien. Wir sprechen ein bisschen Deutsch und ein bisschen Niederländisch. "
         "Und du? Wie heißt du? Wie alt bist du? Tschüs, bis bald!")
WOORDEN = Wl(
    ("heiße", "heet (ich heiße: ik heet)"),
    ("zwölf", "twaalf"),
    ("Jahre", "jaren"),
    ("Belgien", "België"),
    ("wohne", "woon"),
    ("Freund", "vriend"),
    ("dreizehn", "dertien"),
    ("Deutschland", "Duitsland"),
    ("nah", "dichtbij"),
    ("sprechen", "spreken"),
    ("bisschen", "beetje"),
    ("bis bald", "tot snel"),
)
VRAGEN = [
    mk("Het is acht uur 's morgens. Hoe groet je in het Duits?", ["Guten Morgen!", "Guten Abend!", "Gute Nacht!", "Auf Wiedersehen!"], 0,
       "Guten Morgen is goedemorgen. Guten Abend zeg je 's avonds, Gute Nacht bij het slapengaan."),
    mk("Wat zeg je tegen een vriend als je weggaat?", ["Tschüs!", "Hallo!", "Guten Tag!", "Danke!"], 0,
       "Tschüs is tot ziens of dag, tegen vrienden. Tegen een volwassene zeg je Auf Wiedersehen."),
    mk("Wat betekent Ich heiße Lena?", ["Ik heet Lena.", "Ik ben Lena kwijt.", "Ik woon bij Lena.", "Ik roep Lena."], 0,
       "Heißen betekent heten. Ich heiße: ik heet."),
    inv("Vul aan: Ich ___ zwölf Jahre alt. (ik ben twaalf jaar)", ["bin"],
        "Ich bin: ik ben. Je leeftijd zeg je met sein (zijn), net zoals in het Nederlands."),
    mk("Hoe vraag je: waar woon jij?", ["Wo wohnst du?", "Woher kommst du?", "Wie heißt du?", "Wie alt bist du?"], 0,
       "Wo is waar. Woher is waarvandaan: Woher kommst du? betekent waar kom je vandaan?"),
    tabel("Klopt dit volgens de tekst?",
          [("Lena woont in Hasselt.", J), ("Jonas is twaalf jaar.", F), ("Jonas komt uit Aken.", J),
           ("Aken ligt ver van België.", F), ("Lena en Jonas spreken een beetje Duits.", J), ("Lena komt uit Duitsland.", F)],
          "Jonas is dreizehn, dertien. Aachen liegt ganz nah bei Belgien: Aken ligt vlak bij België. Lena komt aus Belgien."),
    koppel("Koppel de Duitse groet aan het moment waarop je hem zegt.",
           [["Guten Morgen", "'s morgens"], ["Guten Abend", "'s avonds"], ["Gute Nacht", "voor het slapengaan"], ["Auf Wiedersehen", "als je weggaat"]],
           ["als je iets krijgt"],
           "Als je iets krijgt, zeg je Danke: dank je."),
    mk("Hoe spreek je ei uit in heißen en drei?", ["als ai", "als ei in ei", "als ee", "als ie"], 0,
       "Ei klinkt in het Duits als ai: haisen, drai."),
    mk("Hoe klinkt de z in zwölf?", ["als ts", "als s", "als z in zon", "als dz"], 0,
       "De Duitse z klinkt als ts: tswölf. Net zoals in Zeit (tijd) en Zug (trein)."),
    tabel("Klopt deze uitspraak?",
          [("Sch in Schule klinkt als sj.", J), ("V in Vater klinkt meestal als f.", J), ("Ie in Liebe klinkt als ai.", F),
           ("De ß in heißen klinkt als een scherpe s.", J), ("Ü in Tschüs klinkt als oe.", F), ("W in Wie klinkt als onze oe.", F)],
          "Ie klinkt als ie, ü klinkt als uu en de w klinkt bijna als een v."),
    keuze("Vul aan: [[*Wie|Wo|Woher]] heißt du? Ich heiße Jonas.",
          "Wie betekent hoe. Wie heißt du? is letterlijk: hoe heet jij?"),
    keuze("Vul aan: Ich komme [[*aus|in|nach]] Belgien.",
          "Aus betekent uit. Ich komme aus Belgien: ik kom uit België. Ich wohne in Hasselt: ik woon in Hasselt."),
    inv("Typ het Duitse woord voor dank je.", ["danke", "danke schön", "dankeschön"],
        "Danke of danke schön. Bitte betekent alsjeblieft, en ook graag gedaan."),
    mk("Wat antwoord je op Wie geht's?", ["Gut, danke!", "Ich heiße Tom.", "Ich bin zwölf.", "Aus Belgien."], 0,
       "Wie geht's? betekent hoe gaat het? Gut, danke: goed, dank je."),
    mk("Wat betekent Woher kommst du?", ["Waar kom je vandaan?", "Waar woon je nu?", "Hoe oud ben je?", "Waar ga je naartoe?"], 0,
       "Woher is waarvandaan. Je antwoordt met aus: Ich komme aus Belgien."),
    inv("Vul aan: Ich ___ in Genk. (ik woon in Genk)", ["wohne"],
        "Wohnen is wonen. Ich wohne: ik woon."),
    mk("Wat zegt Jonas als hij zegt: Ich bin dreizehn?", ["Hij is dertien jaar.", "Hij heeft drie broers.", "Hij woont op nummer dertien.", "Hij komt om drie uur."], 0,
       "Dreizehn is dertien. Ich bin dreizehn: ik ben dertien (jaar)."),
    keuze("Vul aan: Das [[*ist|bin|bist]] mein Freund Jonas.",
          "Das ist betekent dat is. Ist hoort bij er, sie en es, en ook bij das."),
    mk("Welke groet hoor je vooral in Oostenrijk en het zuiden van Duitsland?", ["Grüß Gott", "Moin", "Bonjour", "Goedemiddag"], 0,
       "Grüß Gott en Servus zijn groeten uit het zuiden. In het noorden van Duitsland zegt men vaak Moin."),
    mk("Wat betekent bis bald?", ["tot snel", "tot morgen", "tot nooit", "tot vanavond"], 0,
       "Bis is tot, bald is snel of binnenkort. Bis morgen is tot morgen."),
]
