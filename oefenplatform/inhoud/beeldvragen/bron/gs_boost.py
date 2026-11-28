"""Beelden bij gewone vragen van geschiedenis 🚀 Boost doorstroom.

Zelf getekend: tijdbalken, schema's, eenvoudige tekeningen van gebouwen,
werktuigen en bronnen. Namen en jaartallen die gevraagd worden, staan er niet
op; daar staat een vraagteken.
KOPPELING: (hoofdstuktitel, vraagnummer vanaf 0, beeldnaam).
"""
import math
from teken import (Prent, mens, huis, boom, DONKER, GROEN, LICHTGROEN, BLAUW, LICHTBLAUW,
                   ORANJE, ROOD, GEEL, GRIJS, LICHTGRIJS, BRUIN, ZAND, PAARS)

MAP = "geschiedenis-boost"
T = lambda s, n: f"{s} — deel {n}"  # noqa: E731
REF = "Het historisch referentiekader"
ROM = "Van Rome naar de Franken"
STA = "Standen, domein en stad"
GEL = "Geloof, kunst en macht in de middeleeuwen"
NIE = "De 'Nieuwe' Wereld en de driehoekshandel"
HUM = "Humanisme, Reformatie, renaissance en barok"
VOR = "Vorsten, opstand en de Verlichting"
AMF = "Amerika, Frankrijk en de industriële omwenteling"
OTT = "Het Ottomaanse Rijk en samenlevingen vergelijken"
RED = "Redeneren met historische bronnen"
BEE = "Beeldvorming en het verleden vandaag"

HUID = "#f2c9a5"
STEEN = "#d9cbb0"
PRENTEN = []


def prent(naam, wat):
    p = Prent(naam, wat)
    PRENTEN.append(p)
    return p


def vraag(p, x, y, g=44):
    p.tekst(x, y, "?", g, "middle", ROOD, True)


# --- referentiekader ------------------------------------------------------------
p = prent("tijdbalk-periodes", "Een tijdbalk met de westerse periodes in vakjes; het vakje meteen na de klassieke oudheid heeft een vraagteken")
vakken = [("prehistorie", 110, "#e9d7a8"), ("oude|nabije|oosten", 110, "#f3e3c3"), ("klassieke|oudheid", 110, "#f6dcae"),
          ("?", 100, "#f3c2a8"), ("vroeg-|moderne|tijd", 110, "#d8e6c8"), ("moderne|tijd", 110, "#c8dbe9"),
          ("heden-|daagse|tijd", 110, "#dcd3ea")]
x = 20
for t, b, k in vakken:
    p.rect(x, 200, b, 110, k, DONKER, 0, 3)
    if t == "?":
        vraag(p, x + b / 2, 272, 54)
    else:
        woorden = t.split("|")
        for i, w in enumerate(woorden):
            p.tekst(x + b / 2, 262 - (len(woorden) - 1) * 14 + i * 28, w, 20 if len(w) > 9 else 22, vet=True)
    x += b
p.pijl(20, 360, 780, 360, DONKER, 4)
p.tekst(780, 400, "tijd", 22, "end")

p = prent("vier-domeinen", "Vier vakjes voor de maatschappelijke domeinen politiek, economisch, sociaal en cultureel, en een kerkje met een vraagteken: in welk vakje hoort het?")
for i, (t, k) in enumerate((("politiek", "#c8dbe9"), ("economisch", "#f6dcae"), ("sociaal", "#d8e6c8"), ("cultureel", "#eed3e6"))):
    x, y = 60 + (i % 2) * 260, 60 + (i // 2) * 200
    p.rect(x, y, 240, 180, k, DONKER, 16, 3)
    p.tekst(x + 120, y + 100, t, 28, vet=True)
huis(p, 620, 330, 90, "#f3e3c3", GRIJS)
p.rect(650, 160, 30, 110, "#f3e3c3", DONKER, 0, 2)
p.veelhoek([(645, 160), (665, 110), (685, 160)], GRIJS, DONKER, 2)
p.lijn(665, 95, 665, 115, DONKER, 3)
p.lijn(656, 103, 674, 103, DONKER, 3)
p.tekst(665, 400, "godsdienst", 24, vet=True)
vraag(p, 740, 200)

p = prent("ruraal-stedelijk", "Links een landschap met velden, een boerderij en bomen, rechts een stad met huizen en een kerktoren; erboven de vraag wat ruraal betekent")
p.rect(30, 130, 360, 300, "#e5efd6", DONKER, 12, 3)
for i in range(4):
    p.rect(50 + i * 82, 330, 76, 80, ("#e9d7a8", "#cfe0b0", "#e9d7a8", "#cfe0b0")[i], GRIJS, 0, 2)
huis(p, 90, 300, 70)
boom(p, 250, 300, 1.6)
boom(p, 330, 290, 1.3)
p.rect(410, 130, 360, 300, "#eceae4", DONKER, 12, 3)
for i, (b, h) in enumerate(((60, 120), (50, 160), (70, 100), (55, 140), (60, 110))):
    x = 430 + i * 66
    p.rect(x, 410 - h, b, h, ("#e3b58a", "#d9cbb0", "#c98b6b", "#e3b58a", "#d9cbb0")[i], DONKER, 0, 2)
    p.veelhoek([(x, 410 - h), (x + b / 2, 380 - h), (x + b, 410 - h)], ROOD, DONKER, 2)
p.tekst(210, 470, "A", 32, kleur=DONKER, vet=True)
p.tekst(590, 470, "B", 32, kleur=DONKER, vet=True)
p.tekst(400, 70, "Welk van de twee is ruraal?", 28, kleur=ROOD, vet=True)

p = prent("tijdbalk-476", "Een tijdbalk van 300 tot 700 met een rode streep bij 476: links staat klassieke oudheid, rechts een volgende periode")
p.pijl(40, 260, 770, 260, DONKER, 4)
for jaar in range(300, 701, 100):
    x = 60 + (jaar - 300) * 1.7
    p.lijn(x, 248, x, 272, DONKER, 3)
    p.tekst(x, 305, str(jaar), 22)
x476 = 60 + 176 * 1.7
p.lijn(x476, 140, x476, 330, ROOD, 6)
p.tekst(x476, 360, "476", 30, kleur=ROOD, vet=True)
p.tekst(x476, 125, "einde West-Romeinse Rijk", 22, kleur=ROOD)
p.rect(60, 190, x476 - 60, 50, "#f6dcae", "none", 0, 0)
p.tekst((60 + x476) / 2, 222, "klassieke oudheid", 22, vet=True)
p.rect(x476, 190, 740 - x476, 50, "#f3c2a8", "none", 0, 0)
p.tekst((740 + x476) / 2, 222, "volgende periode", 22, vet=True)

# --- Franken ----------------------------------------------------------------------
p = prent("erfrecht-verdeling", "Een koning met een kroon en drie zonen; het rijk wordt bij zijn dood in drie stukken verdeeld")
p.rect(300, 40, 200, 160, "#f3e3c3", DONKER, 20, 3)
mens(p, 400, 180, 2.4)
p.veelhoek([(375, 92), (380, 72), (392, 84), (400, 66), (408, 84), (420, 72), (425, 92)], GEEL, DONKER, 2)
for i, (x, k) in enumerate(((140, "#c8dbe9"), (400, "#d8e6c8"), (660, "#f6dcae"))):
    p.pijl(400, 205, x, 280, GRIJS, 4)
    p.rect(x - 110, 290, 220, 150, k, DONKER, 10, 3)
    mens(p, x, 410, 1.6)
p.tekst(400, 480, "Wat gebeurt er telkens met het rijk?", 24, kleur=ROOD, vet=True)

p = prent("verdun-drie-delen", "Schets van een groot rijk dat in drie stroken uiteenvalt, met pijlen uit elkaar")
p.pad("M 120 120 C 250 60, 550 60, 690 140 C 730 260, 690 380, 600 420 C 450 470, 250 460, 140 400 C 80 320, 70 200, 120 120 Z", "#efe6d0", DONKER, 4)
p.pad("M 330 90 C 320 200, 340 330, 320 455", "none", ROOD, 5, 'stroke-dasharray="14 8"')
p.pad("M 470 80 C 470 200, 460 330, 480 455", "none", ROOD, 5, 'stroke-dasharray="14 8"')
p.tekst(210, 280, "deel 1", 26, vet=True)
p.tekst(400, 280, "deel 2", 26, vet=True)
p.tekst(590, 280, "deel 3", 26, vet=True)
p.tekst(400, 40, "843", 30, kleur=ROOD, vet=True)

# --- standen, domein en stad -----------------------------------------------------------
p = prent("drie-standen-prent", "Een prent zoals in een middeleeuws handschrift: een geestelijke die bidt, een ridder met zwaard en een boer met een spade, met een pennenveer erbij")
p.rect(40, 50, 720, 340, "#f6efdc", BRUIN, 10, 6)
for i, x in enumerate((180, 400, 620)):
    p.rect(x - 90, 80, 180, 280, "#fbf6ea", GRIJS, 8, 2)
    p.cirkel(x, 140, 26, HUID, DONKER, 3)
mens_k = ("#6d4c7d", "#8a96a3", "#7a5230")
for i, x in enumerate((180, 400, 620)):
    p.pad(f"M {x-40} 330 L {x-30} 175 L {x+30} 175 L {x+40} 330 Z", mens_k[i], DONKER, 3)
p.pad("M 170 210 L 190 210 L 180 240 Z", HUID, DONKER, 2)
p.lijn(440, 180, 470, 330, "#c6ccd4", 8)
p.lijn(425, 230, 455, 230, DONKER, 5)
p.lijn(670, 170, 670, 340, BRUIN, 6)
p.rect(655, 330, 30, 30, "#9aa3ad", DONKER, 2, 2)
p.pad("M 700 400 C 680 430, 660 460, 640 480 L 650 470 C 690 450, 720 420, 730 395 Z", "#ffffff", DONKER, 2)
p.tekst(400, 440, "Wie maakte zo'n prent, en voor wie?", 26, kleur=ROOD, vet=True)

p = prent("drieslagstelsel", "Drie velden van een dorp: op het eerste wintergraan, op het tweede zomergraan, het derde ligt er ongebruikt bij en heeft een vraagteken")
for i, (t, k) in enumerate((("wintergraan", "#e9d088"), ("zomergraan", "#cfe0b0"), ("?", "#d9c8a8"))):
    x = 40 + i * 250
    p.rect(x, 120, 230, 280, k, DONKER, 6, 3)
    if t != "?":
        for r in range(6):
            for c in range(5):
                p.lijn(x + 25 + c * 45, 150 + r * 42, x + 25 + c * 45, 180 + r * 42, GROEN if i else "#b89a3e", 3)
        p.tekst(x + 115, 440, t, 26, vet=True)
    else:
        vraag(p, x + 115, 280, 70)
        p.tekst(x + 115, 440, "dit jaar: ?", 26, kleur=ROOD, vet=True)
p.tekst(400, 70, "Het volgende jaar schuift alles één veld op.", 24, kleur=GRIJS)

p = prent("stad-aan-rivier", "Een middeleeuwse stad met een muur en een kerktoren aan een brede rivier, met schepen die aanmeren")
p.rect(0, 340, 800, 160, LICHTBLAUW, "none", 0, 0)
p.pad("M 0 340 C 200 330, 600 350, 800 335", "none", BLAUW, 3)
p.rect(80, 180, 640, 160, STEEN, DONKER, 0, 3)
for x in range(80, 720, 40):
    p.rect(x, 168, 24, 16, STEEN, DONKER, 0, 2)
for i, x in enumerate(range(120, 700, 70)):
    h = 70 + (i % 3) * 20
    p.rect(x, 180 - h, 55, h, ("#e3b58a", "#d9cbb0", "#c98b6b")[i % 3], DONKER, 0, 2)
    p.veelhoek([(x, 180 - h), (x + 27, 150 - h), (x + 55, 180 - h)], ROOD, DONKER, 2)
p.rect(380, 60, 50, 120, "#cfc4ad", DONKER, 0, 3)
p.veelhoek([(372, 60), (405, 15), (438, 60)], GRIJS, DONKER, 2)
for x in (180, 520):
    p.pad(f"M {x} 380 L {x+150} 380 L {x+125} 420 L {x+25} 420 Z", BRUIN, DONKER, 3)
    p.lijn(x + 75, 380, x + 75, 290, DONKER, 4)
    p.veelhoek([(x + 78, 295), (x + 78, 370), (x + 130, 365)], "#ffffff", DONKER, 2)
p.tekst(700, 470, "Waarom hier?", 26, "end", ROOD, True)

p = prent("belfort-en-kerk", "Twee torens naast elkaar: een kerktoren met een kruis en een belfort met een klok en een wapenschild")
p.rect(140, 120, 120, 340, STEEN, DONKER, 0, 4)
p.veelhoek([(130, 120), (200, 35), (270, 120)], GRIJS, DONKER, 3)
p.lijn(200, 8, 200, 40, DONKER, 4)
p.lijn(188, 20, 212, 20, DONKER, 4)
p.pad("M 180 460 L 180 400 A 20 20 0 0 1 220 400 L 220 460", "#8a6b4a", DONKER, 3)
p.tekst(200, 495, "kerktoren", 24, vet=True)
p.rect(500, 100, 150, 360, "#cdbf9f", DONKER, 0, 4)
for x in range(500, 650, 30):
    p.rect(x, 88, 18, 14, "#cdbf9f", DONKER, 0, 2)
p.cirkel(575, 170, 34, "#ffffff", DONKER, 3)
p.lijn(575, 170, 575, 148, DONKER, 3)
p.lijn(575, 170, 592, 178, DONKER, 3)
p.pad("M 550 250 L 600 250 L 600 300 C 600 320, 575 330, 575 330 C 575 330, 550 320, 550 300 Z", GEEL, DONKER, 3)
p.pad("M 560 270 l 10 -8 l 10 8 l 10 -8 M 563 292 l 24 0", "none", DONKER, 3)
p.pad("M 550 460 L 550 400 A 25 25 0 0 1 600 400 L 600 460", "#8a6b4a", DONKER, 3)
p.tekst(575, 495, "belfort", 24, vet=True)

# --- geloof en kunst ---------------------------------------------------------------
p = prent("bogen-rond-spits", "Twee vensters naast elkaar: links een ronde boog, rechts een boog met een punt bovenaan die een vraagteken heeft")
p.pad("M 120 440 L 120 230 A 110 110 0 0 1 340 230 L 340 440 Z", "#c8dbe9", DONKER, 6)
p.pad("M 460 440 L 460 230 Q 460 100 570 40 Q 680 100 680 230 L 680 440 Z", "#c8dbe9", DONKER, 6)
p.tekst(230, 485, "ronde boog", 24, vet=True)
p.tekst(570, 485, "deze boog: ?", 26, kleur=ROOD, vet=True)
vraag(p, 700, 60)

p = prent("zijderoute", "Schets van Europa links en China rechts, verbonden door een lange stippellijn over land met kamelen, en een lijn over zee")
p.pad("M 40 120 C 120 80, 200 100, 230 150 C 260 210, 220 260, 160 280 C 100 300, 50 250, 40 200 Z", "#e5efd6", DONKER, 3)
p.tekst(130, 200, "Europa", 24, vet=True)
p.pad("M 560 120 C 650 80, 760 110, 770 190 C 780 270, 720 320, 640 310 C 570 300, 540 240, 560 120 Z", "#f3e3c3", DONKER, 3)
p.tekst(660, 210, "China", 24, vet=True)
p.pad("M 220 190 C 330 150, 440 150, 560 190", "none", ORANJE, 5, 'stroke-dasharray="14 10"')
p.pad("M 170 290 C 280 420, 520 430, 640 320", "none", BLAUW, 4, 'stroke-dasharray="10 10"')
for x, y in ((330, 158), (450, 155)):
    p.ellips(x, y - 18, 22, 12, BRUIN, DONKER, 2)
    p.cirkel(x + 26, y - 34, 7, BRUIN, DONKER, 2)
    for dx in (-12, 12):
        p.lijn(x + dx, y - 8, x + dx, y + 8, BRUIN, 3)
p.tekst(400, 80, "Hoe heten deze handelswegen?", 26, kleur=ROOD, vet=True)
p.tekst(400, 470, "zijde, porselein en specerijen", 22, kleur=GRIJS)

# --- nieuwe wereld -----------------------------------------------------------------------
p = prent("astrolabium", "Een rond koperen meetinstrument met een ring om het op te hangen, een schaalverdeling en een draaibaar vizier")
p.cirkel(400, 270, 190, "#d9a441", BRUIN, 6)
p.cirkel(400, 270, 160, "#e8c06a", BRUIN, 3)
for k in range(72):
    a = math.radians(k * 5)
    L = 18 if k % 6 == 0 else 9
    p.lijn(400 + 160 * math.cos(a), 270 + 160 * math.sin(a), 400 + (160 - L) * math.cos(a), 270 + (160 - L) * math.sin(a), BRUIN, 2)
p.lijn(400 - 170 * math.cos(0.5), 270 + 170 * math.sin(0.5), 400 + 170 * math.cos(0.5), 270 - 170 * math.sin(0.5), DONKER, 8)
p.cirkel(400, 270, 14, BRUIN, DONKER, 3)
p.cirkel(400, 60, 22, "none", BRUIN, 6)
p.tekst(680, 240, "Hoe heet", 26, kleur=ROOD, vet=True)
p.tekst(680, 275, "dit toestel?", 26, kleur=ROOD, vet=True)


def driehoekshandel(p, vraag_hoeken, vraag_been):
    hoeken = [(470, 100), (620, 330), (150, 260)]
    namen = ["Europa", "West-Afrika", "Amerika"]
    for i in range(3):
        (x1, y1), (x2, y2) = hoeken[i], hoeken[(i + 1) % 3]
        d = math.hypot(x2 - x1, y2 - y1)
        p.pijl(x1 + (x2 - x1) * 70 / d, y1 + (y2 - y1) * 70 / d, x2 - (x2 - x1) * 70 / d, y2 - (y2 - y1) * 70 / d,
               ROOD if (vraag_been and i == 1) else BLAUW, 6, 22)
    for (x, y), t in zip(hoeken, namen):
        p.cirkel(x, y, 55, "#f3e3c3", DONKER, 3)
        if vraag_hoeken:
            vraag(p, x, y + 16)
        else:
            p.tekst(x, y + 8, t, 20, vet=True)
    p.pad("M 250 420 l 60 0 l -10 18 l -40 0 Z", BRUIN, DONKER, 2)
    p.lijn(280, 420, 280, 380, DONKER, 3)
    p.veelhoek([(282, 382), (282, 416), (310, 412)], "#ffffff", DONKER, 2)


driehoekshandel(prent("driehoekshandel", "Schema van een driehoek van scheepsroutes over de oceaan tussen drie werelddelen, met pijlen; de namen van de hoekpunten zijn vraagtekens"), True, False)
p = PRENTEN[-1]
p.tekst(560, 470, "Welke drie hoekpunten?", 26, kleur=ROOD, vet=True)
driehoekshandel(prent("driehoekshandel-oversteek", "Schema van de driehoekshandel tussen Europa, West-Afrika en Amerika; de oversteek van Afrika naar Amerika is rood"), False, True)
p = PRENTEN[-1]
p.tekst(560, 470, "Hoe heet de rode oversteek?", 26, kleur=ROOD, vet=True)

# --- humanisme en kunst --------------------------------------------------------------
p = prent("drukpers", "Een oude houten drukpers met een grote schroef en een hendel, en een stapel bedrukte bladen")
p.rect(220, 40, 30, 420, BRUIN, DONKER, 0, 3)
p.rect(530, 40, 30, 420, BRUIN, DONKER, 0, 3)
p.rect(200, 40, 380, 40, BRUIN, DONKER, 0, 3)
p.rect(200, 300, 380, 40, BRUIN, DONKER, 0, 3)
p.rect(380, 80, 20, 120, "#8a96a3", DONKER, 0, 3)
for y in range(90, 200, 16):
    p.lijn(380, y, 400, y + 8, DONKER, 2)
p.rect(300, 200, 180, 30, "#a57a50", DONKER, 0, 3)
p.lijn(400, 140, 520, 120, DONKER, 6)
p.rect(300, 270, 180, 30, "#ffffff", DONKER, 0, 2)
for i in range(4):
    p.rect(620 + i * 6, 380 - i * 14, 140, 90, "#fbf6ea", DONKER, 2, 2)
for y in range(320, 420, 14):
    p.lijn(660, y, 760, y, GRIJS, 2)

p = prent("kerkdeur-stellingen", "Een grote houten kerkdeur waarop iemand een blad met een lange lijst punten vastnagelt; erboven het jaartal 1517")
p.pad("M 220 470 L 220 180 A 180 180 0 0 1 580 180 L 580 470 Z", "#8a6b4a", DONKER, 5)
p.lijn(400, 30, 400, 470, DONKER, 3)
for y in (150, 330):
    for x in (240, 420):
        p.rect(x, y, 140, 16, "#5a5a5a", DONKER, 2, 2)
p.rect(270, 190, 110, 150, "#fbf6ea", DONKER, 2, 3)
for i, y in enumerate(range(210, 335, 12)):
    p.lijn(285, y, 365, y, GRIJS, 2)
p.cirkel(325, 196, 4, DONKER, DONKER, 1)
mens(p, 160, 470, 3.6)
p.lijn(185, 360, 270, 260, DONKER, 4)
p.tekst(680, 80, "1517", 36, kleur=ROOD, vet=True)
p.tekst(680, 130, "Wie?", 30, kleur=ROOD, vet=True)

p = prent("perspectief", "Een tekening van een lange gang met tegels en zuilen: alle lijnen lopen naar één punt in het midden")
fx, fy = 400, 220
for x in (0, 160, 320, 480, 640, 800):
    p.lijn(x, 500, fx, fy, GRIJS, 2)
for i, y in enumerate((260, 300, 350, 420)):
    t = (y - fy) / (500 - fy)
    p.lijn(fx - 400 * t, y, fx + 400 * t, y, GRIJS, 2)
for s in (-1, 1):
    for i, t in enumerate((1.0, 0.65, 0.42, 0.27)):
        x = fx + s * 330 * t
        h = 300 * t
        p.rect(x - 15 * t, fy + 280 * t - h, 30 * t, h, "#e6e2d6", DONKER, 0, 2)
p.cirkel(fx, fy, 9, ROOD, ROOD, 1)
p.tekst(fx, fy - 25, "verdwijnpunt", 22, kleur=ROOD)
p.lijn(0, fy, 800, fy, LICHTBLAUW, 2, True)

# --- vorsten en verlichting ----------------------------------------------------------
p = prent("zonne-embleem", "Een gouden zon met een gezicht en stralen, het teken dat een Franse koning voor zichzelf koos")
p.cirkel(400, 240, 110, GEEL, ORANJE, 5)
for k in range(16):
    a = math.radians(k * 22.5)
    L = 200 if k % 2 == 0 else 165
    p.veelhoek([(400 + 115 * math.cos(a - 0.12), 240 + 115 * math.sin(a - 0.12)),
                (400 + L * math.cos(a), 240 + L * math.sin(a)),
                (400 + 115 * math.cos(a + 0.12), 240 + 115 * math.sin(a + 0.12))], GEEL, ORANJE, 3)
p.cirkel(400, 240, 110, GEEL, ORANJE, 5)
p.cirkel(365, 215, 10, ORANJE, ORANJE, 1)
p.cirkel(435, 215, 10, ORANJE, ORANJE, 1)
p.pad("M 360 280 Q 400 310 440 280", "none", ORANJE, 5)
p.tekst(400, 480, "Wie koos dit als zijn teken?", 26, kleur=ROOD, vet=True)

p = prent("drie-machten", "Drie zuilen onder één dak: wetgevende macht, uitvoerende macht en rechterlijke macht; boven het dak een vraagteken bij de denker achter het idee")
p.veelhoek([(100, 160), (400, 50), (700, 160)], "#e6e2d6", DONKER, 4)
for i, t in enumerate(("wetgevend", "uitvoerend", "rechterlijk")):
    x = 150 + i * 200
    p.rect(x, 170, 100, 250, "#f3efe4", DONKER, 0, 4)
    for dx in (25, 50, 75):
        p.lijn(x + dx, 180, x + dx, 410, GRIJS, 2)
    p.tekst(x + 50, 460, t, 24, vet=True)
p.rect(80, 420, 640, 20, "#e6e2d6", DONKER, 0, 4)
p.tekst(400, 130, "Wie bedacht dit?", 26, kleur=ROOD, vet=True)

# --- revoluties ----------------------------------------------------------------------
p = prent("burcht-parijs", "Een zware burcht met acht ronde torens en een gracht, die op 14 juli 1789 bestormd werd")
p.rect(140, 160, 520, 260, "#bdb39c", DONKER, 0, 4)
for x in (140, 270, 400, 530, 660):
    p.rect(x - 40, 110, 80, 310, "#cfc4ad", DONKER, 30, 4)
    for dx in (-30, -10, 10):
        p.rect(x + dx, 96, 14, 16, "#cfc4ad", DONKER, 0, 2)
p.rect(0, 420, 800, 80, LICHTBLAUW, "none", 0, 0)
p.pad("M 370 420 L 370 340 A 30 30 0 0 1 430 340 L 430 420", "#5a4a3a", DONKER, 3)
p.tekst(400, 50, "14 juli 1789: hoe heet deze gevangenis?", 26, kleur=ROOD, vet=True)

p = prent("stoommachine", "Schema van een machine: een ketel met vuur eronder, stoom die een zuiger in een cilinder heen en weer duwt, en een groot vliegwiel")
p.rect(60, 240, 200, 150, "#a8b3bd", DONKER, 40, 4)
for x in (100, 150, 200):
    p.pad(f"M {x} 430 c -20 -30 10 -40 0 -60 c 25 25 30 40 0 60 Z", ORANJE, ROOD, 2)
p.rect(60, 430, 200, 30, "#555", DONKER, 4, 3)
p.pad("M 160 240 L 160 180 L 330 180 L 330 230", "none", DONKER, 10)
p.rect(300, 230, 200, 90, "#d6dde4", DONKER, 6, 4)
p.rect(380, 238, 26, 74, "#7d8790", DONKER, 2, 3)
p.lijn(406, 275, 580, 275, DONKER, 8)
p.lijn(580, 275, 640, 200, DONKER, 8)
p.cirkel(640, 270, 110, "none", DONKER, 10)
p.cirkel(640, 270, 18, DONKER, DONKER, 1)
for a in range(0, 360, 60):
    r = math.radians(a)
    p.lijn(640, 270, 640 + 105 * math.cos(r), 270 + 105 * math.sin(r), DONKER, 5)
p.svg(f'<path d="M 200 160 q 10 -20 0 -40 q -10 -20 0 -40" fill="none" stroke="{GRIJS}" stroke-width="4"/>')
p.tekst(400, 470, "Welke machine is dit?", 26, kleur=ROOD, vet=True)

# --- Ottomaans rijk -----------------------------------------------------------------
p = prent("moskee-koepels", "Een gebouw met een grote centrale koepel, kleinere halve koepels eromheen en vier slanke torens met een spitse punt")
p.rect(150, 300, 500, 150, "#ece4d2", DONKER, 0, 4)
p.pad("M 270 300 A 130 130 0 0 1 530 300 Z", "#d7cdb6", DONKER, 4)
p.lijn(400, 170, 400, 135, DONKER, 4)
for x in (210, 590):
    p.pad(f"M {x-60} 300 A 60 60 0 0 1 {x+60} 300 Z", "#d7cdb6", DONKER, 3)
for x in (90, 160, 640, 710):
    p.rect(x - 10, 120, 20, 330, "#f3efe4", DONKER, 0, 3)
    p.veelhoek([(x - 12, 120), (x, 60), (x + 12, 120)], GRIJS, DONKER, 2)
    p.rect(x - 16, 200, 32, 8, "#f3efe4", DONKER, 0, 2)
for x in range(200, 640, 60):
    p.pad(f"M {x} 430 L {x} 380 A 15 15 0 0 1 {x+30} 380 L {x+30} 430", "#a8c0d6", DONKER, 2)
p.lijn(0, 450, 800, 450, DONKER, 4)

p = prent("anachronisme", "Een middeleeuwse ridder in harnas die op een smartphone kijkt")
p.cirkel(400, 120, 45, "#c6ccd4", DONKER, 4)
p.rect(372, 110, 56, 10, DONKER, DONKER, 2, 1)
p.pad("M 340 170 L 460 170 L 480 330 L 320 330 Z", "#c6ccd4", DONKER, 4)
p.rect(345, 330, 40, 130, "#c6ccd4", DONKER, 0, 4)
p.rect(415, 330, 40, 130, "#c6ccd4", DONKER, 0, 4)
p.pad("M 460 180 L 520 260 L 470 280", "none", "#c6ccd4", 24)
p.rect(470, 225, 36, 62, "#222", DONKER, 6, 2)
p.rect(474, 231, 28, 48, "#7fb3e0", "none", 2, 0)
p.lijn(330, 190, 260, 300, "#c6ccd4", 22)
p.lijn(250, 300, 220, 460, "#9aa3ad", 8)
p.tekst(640, 230, "Wat klopt", 26, kleur=ROOD, vet=True)
p.tekst(640, 265, "hier niet?", 26, kleur=ROOD, vet=True)

# --- bronnen ------------------------------------------------------------------------
p = prent("bron-oud-nieuw", "Links een oude oorkonde met een zegel uit de middeleeuwen, rechts een modern geschiedenisboek over de middeleeuwen")
p.rect(80, 70, 260, 330, "#efe2c0", BRUIN, 4, 3)
for y in range(110, 330, 22):
    p.pad(f"M 110 {y} q 40 -6 80 0 t 80 0 t 40 0", "none", BRUIN, 2)
p.lijn(210, 400, 210, 440, ROOD, 3)
p.cirkel(210, 455, 28, ROOD, DONKER, 3)
p.tekst(270, 465, "A", 30, vet=True)
p.rect(460, 80, 240, 320, "#3b6fa0", DONKER, 8, 4)
p.rect(475, 80, 225, 320, "#4a80b4", DONKER, 8, 2)
p.tekst(587, 200, "De", 26, kleur="#ffffff", vet=True)
p.tekst(587, 235, "middeleeuwen", 26, kleur="#ffffff", vet=True)
p.tekst(587, 330, "2024", 22, kleur="#ffffff")
p.tekst(587, 455, "B", 30, vet=True)
p.tekst(400, 40, "Welke is primair, welke secundair?", 24, kleur=ROOD, vet=True)

p = prent("scherven-en-munt", "Opgegraven voorwerpen: scherven van een pot, een munt en een stuk van een muur in de grond")
p.rect(0, 160, 800, 340, "#c9a27a", "none", 0, 0)
p.lijn(0, 160, 800, 160, BRUIN, 4)
p.pad("M 120 300 L 200 280 L 230 340 L 160 370 Z", "#c9764b", DONKER, 3)
p.pad("M 240 300 L 300 290 L 310 350 L 250 345 Z", "#c9764b", DONKER, 3)
p.pad("M 150 280 Q 200 260, 260 285", "none", "#7a4b2a", 4)
p.cirkel(450, 320, 40, "#d9a441", BRUIN, 4)
p.cirkel(450, 320, 28, "none", BRUIN, 2)
p.tekst(450, 330, "II", 22, kleur=BRUIN, vet=True)
for r in range(3):
    for c in range(4):
        p.rect(560 + c * 50 + (r % 2) * 25, 260 + r * 30, 48, 28, "#bdb39c", DONKER, 0, 2)
p.tekst(400, 100, "Hoe noem je zo'n bron?", 28, kleur=ROOD, vet=True)

# --- beeldvorming --------------------------------------------------------------------

KOPPELING = [
    (T(REF, 1), 1, "tijdbalk-periodes"),
    (T(REF, 1), 12, "vier-domeinen"),
    (T(REF, 2), 1, "ruraal-stedelijk"),
    (T(REF, 2), 7, "tijdbalk-476"),
    (T(ROM, 1), 13, "erfrecht-verdeling"),
    (T(ROM, 2), 11, "verdun-drie-delen"),
    (T(STA, 1), 13, "drieslagstelsel"),
    (T(STA, 1), 19, "drie-standen-prent"),
    (T(STA, 2), 1, "stad-aan-rivier"),
    (T(STA, 2), 12, "belfort-en-kerk"),
    (T(GEL, 1), 13, "bogen-rond-spits"),
    (T(GEL, 2), 11, "zijderoute"),
    (T(NIE, 1), 2, "astrolabium"),
    (T(NIE, 2), 0, "driehoekshandel"),
    (T(NIE, 2), 2, "driehoekshandel-oversteek"),
    (T(HUM, 1), 3, "drukpers"),
    (T(HUM, 1), 8, "kerkdeur-stellingen"),
    (T(HUM, 2), 2, "perspectief"),
    (T(VOR, 1), 2, "zonne-embleem"),
    (T(VOR, 2), 2, "drie-machten"),
    (T(AMF, 1), 8, "burcht-parijs"),
    (T(AMF, 2), 2, "stoommachine"),
    (T(OTT, 1), 17, "moskee-koepels"),
    (T(OTT, 2), 17, "anachronisme"),
    (T(RED, 1), 3, "bron-oud-nieuw"),
    (T(RED, 1), 13, "scherven-en-munt"),
]
