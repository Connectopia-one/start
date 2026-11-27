"""Beelden bij gewone vragen van aardrijkskunde 🚀 Boost doorstroom.

Allemaal zelf getekend. Elk beeld steunt de vraag (een schema, een kaartje,
een doorsnede), maar zet het antwoord er niet letterlijk op.
KOPPELING: (hoofdstuktitel, vraagnummer vanaf 0, beeldnaam).
"""
import math
from teken import (Prent, mens, huis, boom, flat, DONKER, GROEN, LICHTGROEN, BLAUW, LICHTBLAUW,
                   ORANJE, ROOD, GEEL, GRIJS, LICHTGRIJS, BRUIN, ZAND, PAARS)

MAP = "aardrijkskunde-boost"
SIT1, SIT2 = "Waar ligt het, en hoe weet je dat? — deel 1", "Waar ligt het, en hoe weet je dat? — deel 2"
WON1, WON2 = "Waar wonen de mensen? — deel 1", "Waar wonen de mensen? — deel 2"
BEV1, BEV2 = "Hoe een bevolking verandert — deel 1", "Hoe een bevolking verandert — deel 2"
STA1, STA2 = "Stad en platteland — deel 1", "Stad en platteland — deel 2"
GRO1, GRO2 = "Grondstoffen, energie en industrie — deel 1", "Grondstoffen, energie en industrie — deel 2"
LAN1, LAN2 = "Landbouw, handel en toerisme — deel 1", "Landbouw, handel en toerisme — deel 2"
MON1, MON2 = "Mondialisering — deel 1", "Mondialisering — deel 2"
DUU1, DUU2 = "Duurzaam omgaan met de ruimte — deel 1", "Duurzaam omgaan met de ruimte — deel 2"
BRO1, BRO2 = "Het versterkte broeikaseffect — deel 1", "Het versterkte broeikaseffect — deel 2"
OND1, OND2 = "Een geografisch onderzoek voeren — deel 1", "Een geografisch onderzoek voeren — deel 2"

PRENTEN = []


def prent(naam, wat):
    p = Prent(naam, wat)
    PRENTEN.append(p)
    return p


# --- situeren --------------------------------------------------------------
def bol(p, cx=400, cy=255, r=210):
    p.cirkel(cx, cy, r, LICHTBLAUW, DONKER, 3)
    return cx, cy, r


def breedtelijn(p, cx, cy, r, graden, kleur=DONKER, dik=3, stippel=True):
    y = cy - r * math.sin(math.radians(graden))
    w = r * math.cos(math.radians(graden))
    p.lijn(cx - w, y, cx + w, y, kleur, dik, stippel)
    return y, w


p = prent("poolcirkels", "Wereldbol met de evenaar, de twee keerkringen en de twee poolcirkels (zonder graden)")
cx, cy, r = bol(p, 230, 250, 200)
y, w = breedtelijn(p, cx, cy, r, 0, DONKER, 4, False)
p.tekst(cx + w + 12, y + 9, "evenaar", 26, "start")
for g, naam in ((23.44, "Kreeftskeerkring"), (-23.44, "Steenbokskeerkring")):
    y, w = breedtelijn(p, cx, cy, r, g, ORANJE, 3)
    p.tekst(cx + w + 12, y + 9, naam, 24, "start", ORANJE)
for g, naam in ((66.56, "noordpoolcirkel: ?° NB"), (-66.56, "zuidpoolcirkel: ?° ZB")):
    y, w = breedtelijn(p, cx, cy, r, g, ROOD, 5)
    p.tekst(cx + w + 16, y + 9, naam, 24, "start", ROOD, True)

p = prent("kwadranten", "Gradennet met de evenaar en de nulmeridiaan: welke helft is NB, ZB, OL en WL")
p.rect(80, 50, 640, 400, LICHTBLAUW, DONKER, 8, 3)
for i in range(1, 8):
    p.lijn(80 + i * 80, 50, 80 + i * 80, 450, "#ffffff", 2)
for j in range(1, 5):
    p.lijn(80, 50 + j * 80, 720, 50 + j * 80, "#ffffff", 2)
p.lijn(80, 250, 720, 250, ROOD, 5)
p.lijn(400, 50, 400, 450, BLAUW, 5)
p.tekst(700, 240, "evenaar 0°", 24, "end", ROOD, True)
p.tekst(410, 80, "nulmeridiaan 0°", 24, "start", BLAUW, True)
p.tekst(240, 160, "noorderbreedte (NB)", 24)
p.tekst(240, 195, "westerlengte (WL)", 24)
p.tekst(560, 160, "noorderbreedte (NB)", 24)
p.tekst(560, 195, "oosterlengte (OL)", 24)
p.tekst(240, 320, "zuiderbreedte (ZB)", 24)
p.tekst(240, 355, "westerlengte (WL)", 24)
p.tekst(560, 320, "zuiderbreedte (ZB)", 24)
p.tekst(560, 355, "oosterlengte (OL)", 24)

p = prent("mercator-raster", "Wereldkaart met een raster dat naar de polen toe uitrekt: de vakjes worden hoger, de landen lijken groter")
p.rect(60, 30, 440, 440, LICHTBLAUW, DONKER, 6, 3)
ys = [250]
for g in (15, 30, 45, 60, 75):
    d = 250 * math.log(math.tan(math.pi / 4 + math.radians(g) / 2)) / math.log(math.tan(math.pi / 4 + math.radians(80) / 2))
    ys += [250 - d * 0.88, 250 + d * 0.88]
for y in ys:
    p.lijn(60, y, 500, y, "#ffffff", 2)
for i in range(1, 8):
    p.lijn(60 + i * 55, 30, 60 + i * 55, 470, "#ffffff", 2)
p.lijn(60, 250, 500, 250, ROOD, 3)
p.tekst(70, 242, "evenaar", 22, "start", ROOD)
# hetzelfde vierkant van 1000 x 1000 km op twee breedtes
p.rect(300, 225, 40, 40, ORANJE, DONKER, 0, 3)
p.rect(300, 47, 40, 105, ORANJE, DONKER, 0, 3)
p.pijl(350, 245, 520, 245, DONKER, 3)
p.tekst(530, 238, "1000 × 1000 km", 22, "start")
p.tekst(530, 268, "bij de evenaar", 22, "start")
p.pijl(350, 100, 520, 100, DONKER, 3)
p.tekst(530, 93, "1000 × 1000 km", 22, "start")
p.tekst(530, 123, "ver in het noorden", 22, "start")
p.tekst(530, 330, "In werkelijkheid", 22, "start")
p.tekst(530, 360, "zijn de twee oranje", 22, "start")
p.tekst(530, 390, "vlakken even groot.", 22, "start")

p = prent("twee-ritten", "Twee ritten van 55 km: over de snelweg met airco, en over kleine wegen in de hitte")
for x0, titel in ((40, "snelweg, koele auto"), (420, "kleine wegen, warme auto")):
    p.rect(x0, 60, 340, 360, "#f7f4ea", GRIJS, 14, 2)
    p.tekst(x0 + 170, 100, titel, 24, vet=True)
    p.tekst(x0 + 170, 400, "55 km", 30, vet=True, kleur=ROOD)
# snelweg: rechte weg
p.pad("M 70 340 L 350 160", "none", GRIJS, 26)
p.pad("M 70 340 L 350 160", "none", "#ffffff", 3, 'stroke-dasharray="14 12"')
p.tekst(110, 200, "❄", 44, kleur=BLAUW)
# kronkelweg
p.pad("M 450 350 C 480 250, 560 380, 590 280 S 680 160, 650 230 S 720 300, 750 160", "none", GRIJS, 16)
p.tekst(700, 360, "☀", 48, kleur=ORANJE)

# --- waar wonen de mensen ---------------------------------------------------
p = prent("nijlvallei", "Schets van Egypte: woestijn met een smalle groene strook langs de Nijl en een delta bij de zee")
p.rect(0, 0, 800, 500, ZAND, ZAND, 0, 0)
p.rect(0, 0, 800, 70, LICHTBLAUW, LICHTBLAUW, 0, 0)
p.tekst(400, 45, "Middellandse Zee", 26, kleur=BLAUW, vet=True)
p.pad("M 330 70 L 470 70 L 420 150 L 410 480 L 390 480 L 380 150 Z", LICHTGROEN, GROEN, 2)
p.pad("M 400 480 C 398 380, 402 250, 400 150 M 400 150 L 345 72 M 400 150 L 455 72", "none", BLAUW, 5)
for x, y in ((390, 200), (410, 260), (395, 330), (405, 420), (370, 110), (430, 100), (400, 130)):
    p.cirkel(x, y, 6, DONKER, DONKER, 1)
p.tekst(170, 260, "woestijn", 34, kleur=BRUIN, vet=True)
p.tekst(640, 260, "woestijn", 34, kleur=BRUIN, vet=True)
p.tekst(470, 330, "Nijl", 28, "start", BLAUW, True)
p.tekst(30, 480, "● = stad", 22, "start")

p = prent("twee-spreidingen", "Twee gebieden met even veel inwoners op dezelfde oppervlakte: geclusterd in drie steden, of overal verspreid")
import random
random.seed(4)
p.rect(40, 70, 330, 330, "#f7f4ea", DONKER, 8, 3)
p.rect(430, 70, 330, 330, "#f7f4ea", DONKER, 8, 3)
p.tekst(205, 50, "gebied 1", 26, vet=True)
p.tekst(595, 50, "gebied 2", 26, vet=True)
for cx, cy in ((120, 150), (290, 190), (170, 320)):
    for _ in range(20):
        p.cirkel(cx + random.uniform(-25, 25), cy + random.uniform(-25, 25), 5, DONKER, DONKER, 1)
for _ in range(60):
    p.cirkel(random.uniform(450, 740), random.uniform(90, 380), 5, DONKER, DONKER, 1)
p.tekst(205, 440, "60 inwoners · 100 km²", 24)
p.tekst(595, 440, "60 inwoners · 100 km²", 24)
p.tekst(400, 480, "● = 1 inwoner", 22)

p = prent("hdi-schaal", "Een HDI-schaal van 0 tot 1 met land A op 0,92 en land B op 0,48")
p.rect(80, 220, 640, 50, "url(#hdi)", DONKER, 25, 3)
p.svg('<defs><linearGradient id="hdi"><stop offset="0" stop-color="#e9d7a8"/><stop offset="1" stop-color="#2f4a22"/></linearGradient></defs>')
for i in range(0, 11):
    x = 80 + i * 64
    p.lijn(x, 270, x, 288, DONKER, 3)
    if i % 2 == 0:
        p.tekst(x, 320, f"{i/10:.1f}".replace(".", ","), 24)
for waarde, land, kleur in ((0.92, "land A", BLAUW), (0.48, "land B", ORANJE)):
    x = 80 + waarde * 640
    p.pijl(x, 120, x, 212, kleur, 5)
    p.tekst(x, 95, f"{land}: {waarde:.2f}".replace(".", ","), 28, vet=True, kleur=kleur)
p.tekst(400, 400, "Human Development Index", 28, vet=True)

p = prent("tabel-of-kaart", "Dezelfde gegevens als tabel en als kaart in kleuren: op de kaart springen de patronen meteen in het oog")
p.rect(30, 80, 300, 330, "#ffffff", DONKER, 6, 2)
p.tekst(180, 60, "tabel", 26, vet=True)
for i, (s, w) in enumerate((("streek 1", "0,91"), ("streek 2", "0,88"), ("streek 3", "0,62"), ("streek 4", "0,55"), ("streek 5", "0,90"), ("streek 6", "0,58"))):
    y = 125 + i * 48
    p.tekst(60, y, s, 24, "start")
    p.tekst(300, y, w, 24, "end")
    p.lijn(40, y + 14, 320, y + 14, LICHTGRIJS, 2)
p.tekst(590, 60, "kaart", 26, vet=True)
donker, licht = "#2f4a22", "#e9d7a8"
vlakken = [("M420 90 L560 80 L570 200 L430 220 Z", donker), ("M560 80 L740 100 L720 210 L570 200 Z", donker),
           ("M430 220 L570 200 L580 330 L420 340 Z", licht), ("M570 200 L720 210 L730 330 L580 330 Z", licht),
           ("M420 340 L580 330 L590 420 L440 430 Z", donker), ("M580 330 L730 330 L720 420 L590 420 Z", licht)]
for d, k in vlakken:
    p.pad(d, k, DONKER, 2)
p.rect(420, 450, 24, 24, donker, DONKER, 0, 2)
p.tekst(452, 470, "hoog", 22, "start")
p.rect(540, 450, 24, 24, licht, DONKER, 0, 2)
p.tekst(572, 470, "laag", 22, "start")
p.pijl(345, 245, 400, 245, DONKER, 4)


# --- bevolking --------------------------------------------------------------
def histogram(p, breedtes, x0=400, y0=440, hoogte=34, titel=""):
    for i, w in enumerate(breedtes):
        y = y0 - (i + 1) * hoogte
        p.rect(x0 - w, y, w, hoogte - 3, LICHTBLAUW, DONKER, 0, 2)
        p.rect(x0, y, w, hoogte - 3, "#f2c6c0", DONKER, 0, 2)
    p.tekst(x0 - 150, 470, "mannen", 24)
    p.tekst(x0 + 150, 470, "vrouwen", 24)
    p.tekst(80, y0 - len(breedtes) * hoogte - 10, "leeftijd ↑", 22, "start")
    if titel:
        p.tekst(400, 36, titel, 26, vet=True)


p = prent("histogram-brede-basis", "Leeftijdshistogram met een heel brede basis die snel smal toeloopt")
histogram(p, [260, 225, 190, 160, 130, 105, 80, 58, 38, 22, 10])
p = prent("histogram-inkeping", "Leeftijdshistogram met een duidelijke inkeping in het midden")
histogram(p, [150, 155, 160, 165, 70, 75, 165, 160, 140, 110, 70, 30])


p = prent("demografische-transitie", "Grafiek van de demografische transitie: geboortecijfer en sterftecijfer door de tijd, met de fasen 1 tot 4")
L, R, T, O = 90, 760, 60, 400
p.lijn(L, O, R, O, DONKER, 3)
p.lijn(L, O, L, T - 10, DONKER, 3)
p.tekst(L - 10, T - 20, "‰", 26, "start")
p.tekst(R, T - 20, "tijd →", 24, "end")
for i in range(1, 4):
    p.lijn(L + i * (R - L) / 4, T, L + i * (R - L) / 4, O, GRIJS, 2, True)
for i in range(4):
    p.cirkel(L + (i + 0.5) * (R - L) / 4, O + 40, 20, "#ffffff", DONKER, 2)
    p.tekst(L + (i + 0.5) * (R - L) / 4, O + 49, str(i + 1), 24, vet=True)
p.pad(f"M {L} 110 L 250 105 C 330 100, 330 105, 420 120 C 520 160, 560 300, 600 320 L {R} 330", "none", BLAUW, 6)
p.pad(f"M {L} 120 C 130 95, 170 150, 200 110 C 230 90, 240 130, 255 125 C 320 200, 360 290, 420 300 L {R} 315", "none", ROOD, 6)
p.rect(530, 70, 225, 80, "#ffffff", GRIJS, 8, 2)
p.lijn(545, 98, 585, 98, BLAUW, 6)
p.tekst(595, 106, "geboortecijfer", 22, "start")
p.lijn(545, 132, 585, 132, ROOD, 6)
p.tekst(595, 140, "sterftecijfer", 22, "start")

# --- stad en platteland -------------------------------------------------------
p = prent("stad-naar-dorp", "Een gezin trekt van een appartement in de stad naar een huis met tuin in een dorp, twintig kilometer verder")
for i, x in enumerate((40, 110, 180)):
    flat(p, x, 400, 60, 180 + (i % 2) * 60)
p.tekst(150, 450, "stad", 28, vet=True)
huis(p, 560, 400, 80)
p.rect(650, 330, 120, 70, LICHTGROEN, GROEN, 0, 2)
boom(p, 700, 400, 1.2)
p.lijn(0, 400, 800, 400, DONKER, 3)
p.tekst(640, 450, "dorp", 28, vet=True)
p.pijl(270, 300, 530, 300, ORANJE, 6, 26)
p.tekst(400, 280, "20 km", 26, vet=True, kleur=ORANJE)
for k, x in enumerate((330, 360, 390, 420)):
    mens(p, x, 360, 0.8 if k > 1 else 1.0)

p = prent("bedrijf-snelweg", "Kaartje: een stad met een ring, een autosnelweg met een afrit en net daarbuiten een groot bedrijventerrein")
p.rect(0, 0, 800, 500, "#eef3e6", "#eef3e6", 0, 0)
p.cirkel(280, 250, 140, "#e2ddd0", GRIJS, 2)
p.cirkel(280, 250, 160, "none", ORANJE, 10)
p.tekst(280, 260, "stad", 30, vet=True)
p.lijn(620, 0, 620, 500, ROOD, 18)
p.lijn(620, 0, 620, 500, "#ffffff", 3, True)
p.pad("M 440 250 L 590 250 C 605 250, 610 240, 620 230", "none", ORANJE, 10)
p.rect(650, 170, 130, 120, "#cfc7e6", PAARS, 6, 3)
p.tekst(715, 225, "bedrijf", 24, vet=True, kleur=PAARS)
p.tekst(715, 255, "(nieuw)", 22, kleur=PAARS)
p.tekst(605, 40, "autosnelweg", 24, "end", ROOD, True)
p.tekst(520, 235, "afrit", 22, kleur=ORANJE)
p.tekst(280, 450, "ring", 24, kleur=ORANJE, vet=True)

p = prent("temperatuur-stad", "Doorsnede van platteland, stad en platteland met de temperatuur erboven: het midden is warmer")
p.lijn(40, 420, 760, 420, DONKER, 3)
for x in (60, 120, 650, 720):
    boom(p, x, 420, 1.1)
huis(p, 180, 420, 45)
huis(p, 570, 420, 45)
for x, h in ((250, 150), (310, 210), (370, 260), (430, 230), (490, 170)):
    flat(p, x, 420, 55, h)
p.pad("M 40 140 C 200 140, 220 70, 400 60 C 580 70, 600 140, 760 140", "none", ROOD, 6)
p.tekst(60, 125, "24 °C", 24, "start", ROOD, True)
p.tekst(400, 45, "?? °C", 26, kleur=ROOD, vet=True)
p.tekst(745, 125, "24 °C", 24, "end", ROOD, True)
p.tekst(400, 470, "zomeravond", 24, kleur=GRIJS)

p = prent("gemeente-1970-nu", "Twee schetsen van dezelfde gemeente: in 1970 en nu")
for x0, jaar, extra in ((30, "1970", False), (420, "nu", True)):
    p.rect(x0, 70, 350, 350, "#dbe8c8", DONKER, 6, 3)
    p.tekst(x0 + 175, 50, jaar, 30, vet=True)
    p.lijn(x0, 245, x0 + 350, 245, GRIJS, 10)
    p.lijn(x0 + 175, 70, x0 + 175, 420, GRIJS, 10)
    for dx, dy in ((140, 205), (200, 205), (140, 275), (200, 275), (150, 160)):
        p.rect(x0 + dx, 70 + dy - 80 + 40, 26, 26, "#c9a27a", DONKER, 0, 2)
    if extra:
        for dx in range(20, 330, 34):
            for dy in (100, 300, 340, 380):
                if not (150 < dx < 210):
                    p.rect(x0 + dx, dy, 24, 24, "#c9a27a", DONKER, 0, 2)
        p.rect(x0 + 230, 90, 100, 80, "#bbb", DONKER, 0, 2)
p.rect(260, 445, 24, 24, "#c9a27a", DONKER, 0, 2)
p.tekst(292, 465, "gebouw", 22, "start")
p.rect(420, 445, 24, 24, "#dbe8c8", DONKER, 0, 2)
p.tekst(452, 465, "akker of weide", 22, "start")

# --- grondstoffen en industrie -------------------------------------------------
p = prent("groeve-en-mijn", "Doorsnede: links een grote open put aan de oppervlakte, rechts een schacht met gangen diep onder de grond")
p.rect(0, 120, 800, 380, "#d9c3a0", "#d9c3a0", 0, 0)
p.rect(0, 0, 800, 120, "#eef5fb", "#eef5fb", 0, 0)
p.rect(0, 340, 800, 50, "#4a4a4a", "#4a4a4a", 0, 0)
p.pad("M 40 120 L 90 170 L 110 170 L 150 220 L 250 220 L 290 170 L 310 170 L 360 120 Z", "#eef5fb", DONKER, 3)
p.tekst(200, 90, "?", 40, vet=True)
p.rect(560, 120, 26, 270, "#eef5fb", DONKER, 0, 3)
p.lijn(586, 365, 760, 365, "#eef5fb", 18)
p.lijn(470, 365, 560, 365, "#eef5fb", 18)
p.veelhoek([(545, 120), (600, 120), (585, 60), (560, 60)], GRIJS, DONKER, 2)
p.tekst(640, 90, "?", 40, vet=True)
p.tekst(220, 375, "laag steenkool of erts", 22, kleur="#ffffff")
p.tekst(200, 290, "zand, klei of steen", 22, kleur=BRUIN)

p = prent("stuwdam", "Doorsnede van een stuwdam: een stuwmeer, water dat door een buis naar een turbine valt, en een rivier verder")
p.pad("M 0 120 L 330 120 L 330 470 L 0 470 Z", LICHTBLAUW, "none", 0)
p.pad("M 330 60 L 420 60 L 480 470 L 300 470 Z", "#c8c2b4", DONKER, 3)
p.pad("M 480 400 L 800 400 L 800 470 L 480 470 Z", LICHTBLAUW, "none", 0)
p.pad("M 0 470 L 800 470", "none", BRUIN, 6)
p.pad("M 330 300 L 450 380 L 520 380", "none", BLAUW, 16)
p.cirkel(470, 380, 26, GEEL, DONKER, 3)
for a in range(0, 360, 60):
    p.lijn(470, 380, 470 + 22 * math.cos(math.radians(a)), 380 + 22 * math.sin(math.radians(a)), DONKER, 3)
p.pad("M 470 352 L 470 290 L 560 290 L 560 200 L 640 200", "none", ORANJE, 4)
p.svg('<path d="M640 200 l 20 -20 l -10 20 l 20 0 l -20 20 l 10 -20 z" fill="#e8c547" stroke="#24331b" stroke-width="2"/>')
p.tekst(150, 230, "stuwmeer", 30, kleur=BLAUW, vet=True)
p.tekst(650, 440, "rivier", 26, kleur=BLAUW, vet=True)
p.tekst(470, 340, "", 20)
p.tekst(660, 160, "stroom", 24, vet=True, kleur=ORANJE)
p.tekst(560, 370, "turbine", 22, "start")


def wereldkaartje(p):
    """Heel eenvoudige, schematische werelddelen (geen echte kustlijnen)."""
    p.rect(0, 0, 800, 500, "#eaf2f9", "#eaf2f9", 0, 0)
    vorm = "#e8e1c8"
    p.pad("M 60 80 L 250 60 L 270 150 L 200 230 L 160 240 L 100 170 Z", vorm, GRIJS, 2)  # Noord-Amerika
    p.pad("M 190 260 L 260 270 L 280 340 L 230 450 L 200 440 L 185 330 Z", vorm, GRIJS, 2)  # Zuid-Amerika
    p.pad("M 360 80 L 450 70 L 460 140 L 380 160 L 350 130 Z", vorm, GRIJS, 2)  # Europa
    p.pad("M 360 180 L 470 170 L 500 260 L 450 400 L 410 400 L 370 280 Z", vorm, GRIJS, 2)  # Afrika
    p.pad("M 460 70 L 720 60 L 740 160 L 660 250 L 560 240 L 470 160 Z", vorm, GRIJS, 2)  # Azië
    p.pad("M 640 330 L 730 320 L 750 390 L 660 400 Z", vorm, GRIJS, 2)  # Oceanië


p = prent("kledingketen", "Wereldkaartje met pijlen: katoen uit één land, naaien in een land met lage lonen, verkopen in Europa")
wereldkaartje(p)
p.pijl(560, 200, 620, 200, ORANJE, 5)
p.cirkel(540, 200, 14, ORANJE, DONKER, 2)
p.tekst(540, 240, "katoen", 22, kleur=ORANJE, vet=True)
p.cirkel(645, 200, 14, ROOD, DONKER, 2)
p.tekst(680, 240, "naaiatelier", 22, kleur=ROOD, vet=True)
p.boogpijl("M 640 185 C 600 60, 480 60, 420 100", ROOD, 5)
p.cirkel(410, 110, 14, BLAUW, DONKER, 2)
p.tekst(400, 60, "winkel", 22, kleur=BLAUW, vet=True)

p = prent("haven-chemie", "Schets van een zeehaven: zeeschepen aan de kaai, opslagtanks, pijpleidingen naar fabrieken en een spoorlijn")
p.rect(0, 330, 800, 170, LICHTBLAUW, "none", 0, 0)
p.rect(0, 300, 800, 30, "#c8c2b4", DONKER, 0, 2)
for x in (60, 330):
    p.pad(f"M {x} 340 L {x+220} 340 L {x+200} 390 L {x+20} 390 Z", "#9b3d32", DONKER, 3)
    p.rect(x + 150, 300, 40, 40, "#ffffff", DONKER, 0, 2)
for x in (600, 680):
    p.rect(x, 200, 60, 100, "#dcdcdc", DONKER, 30, 3)
for x, h in ((120, 120), (230, 160), (380, 110)):
    p.rect(x, 300 - h, 80, h, "#cfc7e6", PAARS, 0, 3)
    p.rect(x + 55, 300 - h - 70, 16, 70, GRIJS, DONKER, 0, 2)
p.pad("M 600 260 L 470 260 L 470 230 L 310 230", "none", ORANJE, 6)
p.lijn(0, 285, 800, 285, DONKER, 4, True)
p.tekst(400, 470, "zee / Schelde", 26, kleur=BLAUW, vet=True)
p.tekst(170, 120, "fabrieken", 24, kleur=PAARS, vet=True)
p.tekst(670, 185, "opslagtanks", 22, kleur=DONKER)

# --- landbouw en toerisme -------------------------------------------------------
p = prent("erosie-helling", "Twee hellingen in een regenbui: één kaal na de oogst, één met een groenbedekker")
for x0, kaal in ((20, True), (420, False)):
    p.pad(f"M {x0} 440 L {x0+360} 440 L {x0+360} 260 Z", "#a07850" if kaal else "#8db86a", DONKER, 3)
    for i in range(6):
        p.lijn(x0 + 60 + i * 50, 80, x0 + 50 + i * 50, 120, BLAUW, 3)
        p.lijn(x0 + 80 + i * 50, 140, x0 + 70 + i * 50, 180, BLAUW, 3)
    if kaal:
        p.pijl(x0 + 300, 300, x0 + 60, 425, BRUIN, 7, 26)
        p.tekst(x0 + 180, 480, "kaal na de oogst", 24, vet=True)
    else:
        for i in range(12):
            xx = x0 + 40 + i * 27
            yy = 440 - (xx - x0) * 0.5
            p.lijn(xx, yy, xx, yy - 18, GROEN, 4)
        p.pijl(x0 + 250, 340, x0 + 250, 420, BLAUW, 5)
        p.tekst(x0 + 180, 480, "met groenbedekker", 24, vet=True)

p = prent("intensief-extensief", "Twee stukken grond van één hectare: één met weinig koeien op een groot veld, één met veel opbrengst per vierkante meter")
for x0, titel in ((30, "1 hectare, bedrijf A"), (420, "1 hectare, bedrijf B")):
    p.rect(x0, 70, 350, 330, LICHTGROEN, GROEN, 6, 3)
    p.tekst(x0 + 175, 50, titel, 24, vet=True)
for x, y in ((120, 180), (260, 290)):
    p.ellips(x, y, 34, 18, "#ffffff", DONKER, 3)
    p.cirkel(x + 30, y - 10, 10, "#ffffff", DONKER, 3)
p.rect(440, 90, 310, 290, "#eef5fb", GRIJS, 4, 2)
for r in range(6):
    for c in range(8):
        p.lijn(465 + c * 38, 360 - r * 45, 465 + c * 38, 330 - r * 45, GROEN, 5)
        p.cirkel(465 + c * 38, 325 - r * 45, 7, ROOD, ROOD, 1)
p.tekst(205, 440, "weinig arbeid, weinig mest", 22)
p.tekst(595, 440, "serre, veel arbeid en mest", 22)

p = prent("wintersport-hoogte", "Doorsnede van een gebergte met de hoogte en de temperatuur: hoe hoger, hoe kouder en hoe langer sneeuw")
p.pad("M 0 460 L 200 380 L 330 200 L 420 80 L 520 220 L 650 330 L 800 400 L 800 460 Z", "#a6b38a", DONKER, 3)
p.pad("M 360 160 L 420 80 L 480 160 L 450 150 L 420 170 L 390 150 Z", "#ffffff", DONKER, 2)
for hoogte, y, t in (("3000 m", 120, "−5 °C"), ("2000 m", 240, "+1 °C"), ("1000 m", 360, "+7 °C"), ("200 m", 450, "+12 °C")):
    p.lijn(40, y, 760, y, GRIJS, 1, True)
    p.tekst(20, y - 8, hoogte, 22, "start")
    p.tekst(780, y - 8, t, 22, "end", BLAUW, True)
p.tekst(780, 40, "januari", 24, "end", BLAUW)

p = prent("distributie-snelweg", "Kaartje: een groot distributiecentrum bij een knooppunt van twee autosnelwegen, de steden eromheen")
p.rect(0, 0, 800, 500, "#eef3e6", "#eef3e6", 0, 0)
p.lijn(0, 260, 800, 260, ROOD, 16)
p.lijn(430, 0, 430, 500, ROOD, 16)
p.cirkel(430, 260, 40, "none", ROOD, 10)
p.rect(470, 290, 160, 90, "#cfc7e6", PAARS, 4, 3)
p.tekst(550, 345, "magazijn", 24, vet=True, kleur=PAARS)
for x, y, n in ((100, 120, "stad"), (130, 400, "stad"), (700, 110, "stad"), (700, 420, "stad")):
    p.cirkel(x, y, 46, "#e2ddd0", GRIJS, 2)
    p.tekst(x, y + 9, n, 22, vet=True)
for i in range(4):
    p.rect(330 - i * 70, 228, 46, 22, ORANJE, DONKER, 3, 2)

# --- mondialisering --------------------------------------------------------------
p = prent("gsm-keten", "Wereldkaartje met de weg van een gsm: metalen uit Centraal-Afrika, ontwerp in de Verenigde Staten, montage in Oost-Azië, verkoop overal")
wereldkaartje(p)
p.cirkel(440, 300, 14, ORANJE, DONKER, 2)
p.tekst(440, 340, "metalen", 22, kleur=ORANJE, vet=True)
p.cirkel(170, 160, 14, BLAUW, DONKER, 2)
p.tekst(170, 135, "ontwerp", 22, kleur=BLAUW, vet=True)
p.cirkel(650, 180, 14, ROOD, DONKER, 2)
p.tekst(700, 215, "montage", 22, kleur=ROOD, vet=True)
p.boogpijl("M 450 290 C 520 250, 600 220, 640 190", ORANJE, 5)
p.boogpijl("M 185 160 C 300 20, 520 20, 640 170", BLAUW, 5)
p.boogpijl("M 650 195 C 600 300, 480 200, 420 120", ROOD, 5)

p = prent("container", "Eén container die zonder overladen van een schip op een trein en daarna op een vrachtwagen gaat")
p.pad("M 20 300 L 260 300 L 240 360 L 40 360 Z", "#9b3d32", DONKER, 3)
p.rect(70, 255, 100, 45, ORANJE, DONKER, 0, 3)
p.rect(170, 255, 60, 45, BLAUW, DONKER, 0, 3)
p.rect(0, 360, 800, 140, LICHTBLAUW, "none", 0, 0)
p.rect(300, 300, 200, 15, GRIJS, DONKER, 0, 2)
for x in (320, 480):
    p.cirkel(x, 325, 12, DONKER, DONKER, 1)
p.rect(320, 255, 160, 45, ORANJE, DONKER, 0, 3)
p.lijn(280, 340, 520, 340, DONKER, 4)
p.rect(560, 300, 150, 15, GRIJS, DONKER, 0, 2)
p.rect(710, 260, 60, 55, ROOD, DONKER, 6, 3)
p.rect(560, 255, 150, 45, ORANJE, DONKER, 0, 3)
for x in (585, 690, 745):
    p.cirkel(x, 325, 14, DONKER, DONKER, 1)
p.pijl(230, 200, 330, 200, DONKER, 4)
p.pijl(480, 200, 580, 200, DONKER, 4)
for x, t in ((140, "schip"), (400, "trein"), (660, "vrachtwagen")):
    p.tekst(x, 160, t, 26, vet=True)

p = prent("verpleegkundigen", "Pijl van een Afrikaans land naar Europa met figuurtjes van verpleegkundigen, met een ziekenhuis dat leeg achterblijft")
wereldkaartje(p)
for i in range(4):
    mens(p, 290 + i * 30, 200, 0.8, ROOD)
p.boogpijl("M 430 330 C 330 260, 330 160, 380 110", ROOD, 6)
p.rect(380, 330, 70, 50, "#ffffff", DONKER, 0, 2)
p.tekst(415, 368, "+", 36, vet=True, kleur=ROOD)

p = prent("lege-streek", "Een dorp in Zuid-Europa: dichte winkels, een school die sluit, oudere inwoners, en pijlen van jongeren naar de stad")
p.lijn(0, 400, 800, 400, DONKER, 3)
for x in (40, 140, 240):
    huis(p, x, 400, 80, "#f3e3c3")
p.rect(60, 360, 30, 40, GRIJS, DONKER, 0, 2)
p.tekst(180, 300, "TE KOOP", 20, vet=True, kleur=ROOD)
p.rect(340, 280, 140, 120, "#e8dcc0", DONKER, 0, 2)
p.tekst(410, 330, "school", 22, vet=True)
p.lijn(345, 285, 475, 395, ROOD, 5)
for x in (110, 220):
    mens(p, x, 400, 0.9, GRIJS)
for i in range(3):
    mens(p, 540 + i * 40, 400, 0.8, BLAUW)
p.pijl(530, 330, 760, 230, BLAUW, 6, 26)
p.tekst(690, 200, "stad, buitenland", 22, kleur=BLAUW, vet=True)

# --- duurzaam --------------------------------------------------------------------
p = prent("akker-wordt-terrein", "Dezelfde plek voor en na: een akker en een bedrijventerrein met loodsen en parkings")
for x0, titel in ((30, "vroeger"), (420, "nu")):
    p.rect(x0, 70, 350, 330, "#d9c38a" if x0 == 30 else "#bdbdbd", DONKER, 6, 3)
    p.tekst(x0 + 175, 50, titel, 26, vet=True)
for i in range(10):
    p.lijn(50, 100 + i * 30, 360, 100 + i * 30, "#a88c4a", 3)
for x, y in ((450, 110), (600, 110), (450, 260), (600, 260)):
    p.rect(x, y, 120, 100, "#e6e2d6", DONKER, 0, 3)
p.lijn(420, 235, 770, 235, DONKER, 8)

p = prent("compact-of-verspreid", "Twee manieren om 12 woningen te bouwen: verspreid over open ruimte, of samen in een compact blok met groen errond")
for x0, titel in ((30, "plan 1"), (420, "plan 2")):
    p.rect(x0, 70, 350, 330, LICHTGROEN, GROEN, 6, 3)
    p.tekst(x0 + 175, 50, titel, 26, vet=True)
random.seed(9)
for i in range(12):
    huis(p, 50 + (i % 4) * 82, 140 + (i // 4) * 110, 36)
p.lijn(30, 330, 380, 330, GRIJS, 6)
p.lijn(150, 70, 150, 400, GRIJS, 6)
flat(p, 540, 330, 110, 210)
for x, y in ((460, 380), (700, 380), (720, 200), (460, 200)):
    boom(p, x, y)

p = prent("verharding-regen", "Doorsnede in een regenbui: links verharding waar het water over wegloopt naar de riool, rechts groen waar het water in de grond zakt")
for x0, groen in ((20, False), (420, True)):
    p.rect(x0, 300, 360, 40, LICHTGROEN if groen else "#9a9a9a", DONKER, 0, 3)
    p.rect(x0, 340, 360, 130, "#c9a77a", "none", 0, 0)
    for i in range(7):
        p.lijn(x0 + 30 + i * 50, 70, x0 + 20 + i * 50, 110, BLAUW, 3)
        p.lijn(x0 + 45 + i * 50, 140, x0 + 35 + i * 50, 180, BLAUW, 3)
    if groen:
        for i in range(4):
            p.pijl(x0 + 60 + i * 80, 260, x0 + 60 + i * 80, 420, BLAUW, 5)
        boom(p, x0 + 300, 300)
    else:
        p.pijl(x0 + 30, 280, x0 + 300, 280, BLAUW, 6, 24)
        p.rect(x0 + 305, 290, 40, 60, "#555", DONKER, 0, 2)
        p.tekst(x0 + 325, 380, "riool", 22, kleur="#ffffff", vet=True)
p.tekst(200, 490, "beton en asfalt", 22, vet=True)
p.tekst(600, 490, "gras en bomen", 22, vet=True)

p = prent("versnippering", "Een natuurgebied dat door wegen en bebouwing in kleine stukjes verdeeld is, met een dier dat er niet meer door kan")
p.rect(0, 0, 800, 500, LICHTGROEN, "none", 0, 0)
p.lijn(0, 180, 800, 230, GRIJS, 22)
p.lijn(300, 0, 340, 500, GRIJS, 22)
p.lijn(560, 0, 520, 500, GRIJS, 18)
for x in range(40, 290, 60):
    huis(p, x, 320, 36)
for x, y in ((100, 120), (440, 110), (680, 110), (690, 380)):
    boom(p, x, y, 1.2)
p.ellips(430, 300, 28, 16, BRUIN, DONKER, 2)
p.cirkel(456, 290, 10, BRUIN, DONKER, 2)
p.tekst(430, 345, "?", 32, vet=True, kleur=ROOD)

# --- broeikaseffect ----------------------------------------------------------------
p = prent("broeikas-schema", "Schema: de zon schijnt op de aarde, de aarde straalt warmte terug, een deel van die warmte wordt in de dampkring tegengehouden")
p.cirkel(80, 80, 50, GEEL, ORANJE, 4)
p.pad("M 0 420 Q 400 340 800 420 L 800 500 L 0 500 Z", "#8db86a", DONKER, 3)
p.pad("M 0 220 Q 400 120 800 220", "none", BLAUW, 4, 'stroke-dasharray="14 10"')
p.tekst(700, 165, "dampkring", 24, kleur=BLAUW, vet=True)
p.pijl(120, 120, 300, 380, ORANJE, 6, 26)
p.tekst(150, 260, "zonlicht", 22, "end", ORANJE, True)
p.pijl(420, 375, 520, 180, ROOD, 6, 26)
p.pijl(560, 380, 640, 70, ROOD, 6, 26)
p.boogpijl("M 520 185 C 540 170, 580 240, 600 330", ROOD, 5)
p.tekst(560, 470, "warmte die de aarde uitstraalt", 22, vet=True, kleur=ROOD)

p = prent("ijs-en-water", "Zonnestralen op wit zee-ijs en op donker open water: van het ijs kaatst veel terug, het water neemt veel op")
p.rect(0, 280, 800, 220, "#1f4e79", "none", 0, 0)
p.rect(0, 260, 400, 60, "#ffffff", GRIJS, 0, 3)
p.tekst(200, 300, "zee-ijs", 26, vet=True)
p.tekst(600, 400, "open water", 26, vet=True, kleur="#ffffff")
p.pijl(80, 40, 180, 250, ORANJE, 6, 24)
p.pijl(200, 250, 300, 40, ORANJE, 6, 24)
p.pijl(480, 40, 580, 270, ORANJE, 6, 24)
p.pijl(600, 275, 640, 200, ORANJE, 2, 12)
p.svg('<g fill="#b03a2e" opacity="0.8"><circle cx="590" cy="350" r="10"/><circle cx="560" cy="380" r="8"/><circle cx="620" cy="370" r="8"/></g>')

p = prent("landijs-zeeijs", "Twee bakken water: in de ene drijft een ijsblok, in de andere ligt het ijs op een steen boven het water")
for x0, titel, drijvend in ((60, "ijs drijft in het water", True), (440, "ijs ligt op het land", False)):
    p.pad(f"M {x0} 120 L {x0} 420 L {x0+300} 420 L {x0+300} 120", "none", DONKER, 4)
    p.rect(x0 + 3, 260, 294, 157, LICHTBLAUW, "none", 0, 0)
    p.lijn(x0, 260, x0 + 300, 260, BLAUW, 3)
    p.tekst(x0 + 150, 470, titel, 24, vet=True)
    if drijvend:
        p.rect(x0 + 100, 230, 100, 70, "#ffffff", GRIJS, 6, 3)
    else:
        p.rect(x0 + 80, 220, 140, 197, "#8a7d6a", DONKER, 4, 3)
        p.rect(x0 + 100, 150, 100, 70, "#ffffff", GRIJS, 6, 3)

p = prent("co2-grafiek", "Lijngrafiek van de hoeveelheid CO₂ in de lucht van 1960 tot vandaag: een stijgende lijn met kleine golfjes per jaar")
L, R, T, O = 110, 760, 60, 410
p.lijn(L, O, R, O, DONKER, 3)
p.lijn(L, O, L, T - 10, DONKER, 3)
for i, jaar in enumerate(range(1960, 2030, 10)):
    x = L + i * (R - L) / 6.5
    p.lijn(x, O, x, O + 10, DONKER, 2)
    p.tekst(x, O + 38, str(jaar), 20)
for i, w in enumerate((300, 340, 380, 420)):
    y = O - 20 - i * 100
    p.lijn(L - 10, y, L, y, DONKER, 2)
    p.tekst(L - 16, y + 7, str(w), 20, "end")
    p.lijn(L, y, R, y, LICHTGRIJS, 1)
pts = []
for i in range(0, 640):
    jaar = 1960 + i / 10
    w = 317 + 0.8 * (jaar - 1960) + 0.0125 * (jaar - 1960) ** 2 + 3 * math.sin(2 * math.pi * jaar)
    x = L + (jaar - 1960) / 65 * (R - L)
    y = O - 20 - (w - 300) / 40 * 100
    pts.append(f"{x:.1f},{y:.1f}")
p.svg(f'<polyline points="{" ".join(pts)}" fill="none" stroke="#b03a2e" stroke-width="3"/>')
p.tekst(L + 5, T - 20, "CO₂ in ppm", 22, "start", vet=True)
p.tekst(R, T + 5, "meetstation Mauna Loa (Hawaï)", 18, "end", GRIJS)

# --- onderzoek ---------------------------------------------------------------------
p = prent("systeemdenkschema", "Voorbeeld van een systeemdenkschema over files: vakjes met oorzaken en gevolgen, verbonden met pijlen")
vak = [(135, 90, "meer auto's"), (400, 90, "files"), (665, 90, "fijn stof"), (400, 300, "langere reistijd"),
       (665, 300, "slechtere gezondheid"), (135, 300, "meer verkavelingen")]
for x, y, t in vak:
    p.rect(x - 125, y - 38, 250, 76, "#f7f4ea", GROEN, 14, 3)
    p.tekst(x, y + 8, t, 22, vet=True)
for a, b in ((5, 0), (0, 1), (1, 2), (1, 3), (2, 4)):
    x1, y1, _ = vak[a]
    x2, y2, _ = vak[b]
    if y1 == y2:
        p.pijl(x1 + 128, y1, x2 - 130, y2, DONKER, 4)
    else:
        p.pijl(x1, y1 + (40 if y2 > y1 else -40), x2, y2 + (-45 if y2 > y1 else 45), DONKER, 4)
p.tekst(400, 440, "elk vakje is een element, elke pijl een verband", 22, kleur=GRIJS)

p = prent("kaartlagen", "Drie doorzichtige kaartlagen boven elkaar: een luchtfoto, een laag met wegen en een laag met overstromingsgebied")


def laag(p, y, vul, t, extra=None):
    p.pad(f"M 80 {y} L 480 {y} L 580 {y+90} L 180 {y+90} Z", vul, DONKER, 3, 'fill-opacity="0.75"')
    p.tekst(610, y + 60, t, 24, "start", vet=True)
    if extra:
        extra(y)


laag(p, 330, "#8db86a", "luchtfoto")
laag(p, 200, "#ffffff", "wegen", lambda y: p.lijn(160, y + 60, 490, y + 30, GRIJS, 8))
laag(p, 70, LICHTBLAUW, "overstroming", lambda y: p.ellips(310, y + 45, 110, 28, BLAUW, BLAUW, 1, 'fill-opacity="0.6"'))
p.tekst(30, 480, "", 10)

p = prent("overstroming-wijk", "Luchtfoto-schets van een wijk met huizen en een beek, en daarover een blauwe laag van het overstromingsgevoelige gebied")
p.rect(0, 0, 800, 500, "#b9cf9c", "none", 0, 0)
p.pad("M 0 330 C 200 290, 300 380, 500 330 S 700 300, 800 340", "none", BLAUW, 18)
p.pad("M 0 280 C 200 230, 300 330, 500 270 S 700 240, 800 280 L 800 410 C 700 380, 600 410, 500 400 S 200 380, 0 390 Z", BLAUW, "none", 0, 'fill-opacity="0.35"')
for x in range(40, 780, 70):
    for y in (100, 180, 360, 440):
        p.rect(x, y, 34, 30, "#d8b48a", DONKER, 0, 2)
p.rect(20, 20, 300, 44, "#ffffff", GRIJS, 6, 2)
p.rect(32, 30, 26, 24, BLAUW, "none", 0, 0, 'fill-opacity="0.35"')
p.tekst(68, 50, "overstromingsgevoelig", 22, "start")

KOPPELING = [
    (SIT1, 5, "poolcirkels"),
    (SIT1, 19, "kwadranten"),
    (SIT2, 0, "mercator-raster"),
    (SIT2, 9, "twee-ritten"),
    (WON1, 6, "nijlvallei"),
    (WON1, 10, "twee-spreidingen"),
    (WON2, 4, "hdi-schaal"),
    (WON2, 13, "tabel-of-kaart"),
    (BEV1, 8, "histogram-brede-basis"),
    (BEV1, 10, "histogram-inkeping"),
    (BEV2, 1, "demografische-transitie"),
    (BEV2, 4, "demografische-transitie"),
    (STA1, 3, "stad-naar-dorp"),
    (STA1, 19, "bedrijf-snelweg"),
    (STA2, 15, "temperatuur-stad"),
    (STA2, 18, "gemeente-1970-nu"),
    (GRO1, 0, "groeve-en-mijn"),
    (GRO1, 15, "stuwdam"),
    (GRO2, 3, "haven-chemie"),
    (GRO2, 11, "kledingketen"),
    (LAN1, 2, "intensief-extensief"),
    (LAN1, 12, "erosie-helling"),
    (LAN2, 4, "wintersport-hoogte"),
    (LAN2, 16, "distributie-snelweg"),
    (MON1, 3, "gsm-keten"),
    (MON1, 7, "container"),
    (MON2, 8, "verpleegkundigen"),
    (MON2, 13, "lege-streek"),
    (DUU1, 13, "akker-wordt-terrein"),
    (DUU1, 16, "compact-of-verspreid"),
    (DUU2, 0, "versnippering"),
    (DUU2, 14, "verharding-regen"),
    (BRO1, 11, "ijs-en-water"),
    (BRO1, 12, "broeikas-schema"),
    (BRO2, 4, "landijs-zeeijs"),
    (BRO2, 17, "co2-grafiek"),
    (OND1, 10, "systeemdenkschema"),
    (OND2, 6, "kaartlagen"),
    (OND2, 8, "overstroming-wijk"),
]

# --- echte foto's (Wikimedia Commons, publiek domein of CC0) -------------------------
# Opgehaald met scratchpad-script haal.py; bron en licentie in ../fotobronnen-aardrijkskunde-boost.json
# en als regel onder elke foto.
FOTOS = {
    "foto-nijl-nacht": "Egypte 's nachts vanuit het ISS: de lichtjes volgen de Nijl en de delta",
    "foto-sahara": "Zandduinen in de Sahara",
    "foto-toendra": "Toendra in het hoge noorden van Alaska",
    "foto-dagbouw": "Een open mijn (dagbouw) in Alaska",
    "foto-windmolens-zee": "Windmolens op zee",
    "foto-rijstterrassen": "Rijstterrassen op de Filipijnen",
    "foto-ontbossing": "Satellietbeeld van ontbossing in het Amazonewoud (Rondônia)",
    "foto-serres-almeria": "Zee van serres bij Almería, gezien vanuit de ruimte",
    "foto-orkaan": "Een orkaan gezien vanuit het ISS",
    # eigen beelden van Connectopia, gemaakt met AI (Kim, 28/11)
    "foto-zonnepark": "Luchtbeeld van een zonnepark in een droog, zonnig gebied",
    "foto-nijldelta": "De groene Nijldelta in de woestijn, van bovenaf",
    "foto-gletsjer-smelt": "Een gletsjer op het land die afsmelt",
    "foto-haven": "Een zeehaven met tankers, containerkranen, opslagtanks en chemische fabrieken",
}
KOPPELING += [
    (WON1, 17, "foto-nijl-nacht"),
    (WON1, 5, "foto-sahara"),
    (WON1, 13, "foto-toendra"),
    (GRO1, 1, "foto-dagbouw"),
    (GRO1, 6, "foto-windmolens-zee"),
    (LAN1, 3, "foto-rijstterrassen"),
    (LAN1, 14, "foto-ontbossing"),
    (LAN1, 7, "foto-serres-almeria"),
    (BRO2, 8, "foto-orkaan"),
    (GRO1, 8, "foto-zonnepark"),
    (WON1, 15, "foto-nijldelta"),
    (BRO2, 3, "foto-gletsjer-smelt"),
    (GRO2, 19, "foto-haven"),
]
