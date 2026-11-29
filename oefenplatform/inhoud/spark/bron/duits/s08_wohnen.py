# -*- coding: utf-8 -*-
from _b import *

TITEL = "Mein Zimmer: wonen, meubels en waar iets staat"
BRON = EIGEN
INLEIDING = ("Waar gaat het over? Je beschrijft je huis en je kamer. Je leert es gibt (er is, er zijn) en kleine woordjes die zeggen waar iets staat: "
             "in, auf, unter, neben. Lees eerst de tekst, tik op een onderstreept woord voor de betekenis.")
UITLEG = ("Het huis. das Haus, die Wohnung (appartement), die Küche (keuken), das Badezimmer (badkamer), das Wohnzimmer (woonkamer), das Schlafzimmer (slaapkamer), der Garten (tuin).\n\n"
          "Meubels. das Bett, der Tisch (tafel), der Stuhl (stoel), der Schrank (kast), das Regal (rek), die Lampe, das Sofa, der Teppich (tapijt), das Fenster (raam), die Tür (deur).\n\n"
          "Es gibt. Es gibt betekent er is of er zijn. In meinem Zimmer gibt es ein Bett: in mijn kamer is er een bed. "
          "Na es gibt wordt ein bij mannelijke woorden einen: Es gibt einen Tisch.\n\n"
          "Waar? in (in), auf (op), unter (onder), neben (naast), hinter (achter), vor (voor), zwischen (tussen). "
          "Na deze woordjes verandert het lidwoord: der en das worden dem, die wordt der. Die Lampe steht auf dem Tisch. Die Katze liegt unter dem Bett. Das Buch liegt in der Schultasche.")
TEKST = ("Wir wohnen in einem Haus mit einem kleinen Garten. Mein Zimmer ist oben. Es ist nicht groß, aber es ist gemütlich. "
         "In meinem Zimmer gibt es ein Bett, einen Schrank und einen Schreibtisch. Der Schreibtisch steht vor dem Fenster. "
         "Auf dem Schreibtisch steht eine Lampe. Neben dem Bett liegt ein blauer Teppich. Meine Katze schläft oft unter dem Bett. Die Wände sind grün.")
WOORDEN = Wl(
    ("Garten", "tuin"),
    ("oben", "boven"),
    ("groß", "groot"),
    ("gemütlich", "gezellig"),
    ("gibt es", "is er (es gibt: er is, er zijn)"),
    ("Schrank", "kast"),
    ("Schreibtisch", "bureau"),
    ("vor dem Fenster", "voor het raam"),
    ("Lampe", "lamp"),
    ("Teppich", "tapijt"),
    ("unter dem Bett", "onder het bed"),
    ("Wände", "muren"),
)
VRAGEN = [
    mk("Waar is de kamer van de schrijver?", ["boven", "beneden", "in de tuin", "naast de keuken"], 0,
       "Mein Zimmer ist oben: mijn kamer is boven."),
    tabel("Klopt dit volgens de tekst?",
          [("Het huis heeft een kleine tuin.", J), ("De kamer is erg groot.", F), ("De kamer is gezellig.", J),
           ("Het bureau staat voor het raam.", J), ("De lamp staat op het bed.", F), ("De muren zijn blauw.", F)],
          "Es ist nicht groß: de kamer is niet groot. De lamp staat auf dem Schreibtisch, op het bureau. Het tapijt is blauw, de muren zijn grün, groen."),
    mk("Waar slaapt de kat vaak?", ["onder het bed", "op het bed", "naast het raam", "in de kast"], 0,
       "Meine Katze schläft oft unter dem Bett."),
    koppel("Koppel de kamer aan de vertaling.",
           [["die Küche", "de keuken"], ["das Badezimmer", "de badkamer"], ["das Wohnzimmer", "de woonkamer"], ["das Schlafzimmer", "de slaapkamer"]],
           ["de zolder"],
           "De zolder is der Dachboden."),
    koppel("Koppel het meubel aan de vertaling.",
           [["der Tisch", "de tafel"], ["der Stuhl", "de stoel"], ["der Schrank", "de kast"], ["das Regal", "het rek"]],
           ["de zetel"],
           "Een zetel is das Sofa of die Couch."),
    mk("Wat betekent Es gibt einen Schrank?", ["Er is een kast.", "Ik geef een kast.", "Het is een kast.", "Hij heeft een kast."], 0,
       "Es gibt: er is of er zijn."),
    keuze("Vul aan: In meinem Zimmer gibt es [[*einen|ein|eine]] Tisch.",
          "Tisch is een der-woord. Na es gibt wordt ein dan einen."),
    mk("Wat betekent neben?", ["naast", "onder", "achter", "tussen"], 0,
       "Neben is naast. Unter is onder, hinter is achter, zwischen is tussen."),
    tabel("Klopt de vertaling?",
          [("auf: op", J), ("unter: onder", J), ("hinter: achter", J), ("vor: naast", F), ("zwischen: boven", F), ("in: uit", F)],
          "Vor is voor, zwischen is tussen en in is gewoon in."),
    keuze("Vul aan: Die Lampe steht auf [[*dem|der|das]] Tisch.",
          "Na auf wordt der Tisch dem Tisch: auf dem Tisch."),
    keuze("Vul aan: Das Buch liegt in [[*der|dem|die]] Schultasche.",
          "Schultasche is een die-woord. Na in wordt die dan der: in der Schultasche."),
    inv("Typ het Duitse woord voor raam (zonder lidwoord).", ["Fenster"],
        "Das Fenster: het raam. Het lijkt op venster."),
    mk("Wat betekent gemütlich?", ["gezellig", "gemakkelijk", "klein", "netjes"], 0,
       "Gemütlich is gezellig, een warm en fijn gevoel."),
    mk("Wat is ein Schreibtisch?", ["een bureau", "een schrijfboek", "een eettafel", "een schoolbank"], 0,
       "Schreiben is schrijven, der Tisch is de tafel: een schrijftafel, een bureau."),
    inv("Vul aan: Die Katze liegt ___ dem Bett. (onder)", ["unter"],
        "Unter dem Bett: onder het bed."),
    mk("Hoe zeg je: ik woon in een appartement?", ["Ich wohne in einer Wohnung.", "Ich wohne in einem Garten.", "Ich bin eine Wohnung.", "Ich habe in einer Wohnung."], 0,
       "Die Wohnung is een appartement. Na in wordt eine dan einer."),
    mk("Wat ligt er naast het bed?", ["een blauw tapijt", "een groene lamp", "een kat", "een stoel"], 0,
       "Neben dem Bett liegt ein blauer Teppich."),
    inv("Typ het Duitse woord voor tuin (zonder lidwoord).", ["Garten"],
        "Der Garten: de tuin."),
    mk("Wat betekent Die Tür ist zu?", ["De deur is dicht.", "De deur is open.", "Het raam is dicht.", "De tafel is klein."], 0,
       "Die Tür is de deur. Zu is dicht, auf of offen is open."),
    mk("Welk woord past niet bij meubels?", ["der Garten", "der Stuhl", "das Sofa", "der Schrank"], 0,
       "Der Garten is de tuin. Stuhl, Sofa en Schrank zijn meubels."),
]
