"""Beelden bij gewone vragen van biologie 🚀 Boost doorstroom.

Allemaal zelf getekend: schema's van organen, cellen en proeven, grafieken.
Het beeld steunt de vraag, maar zet het antwoord er niet letterlijk op: wat
gevraagd wordt, staat er als vraagteken.
KOPPELING: (hoofdstuktitel, vraagnummer vanaf 0, beeldnaam).
"""
import math
import random
from teken import (Prent, mens, boom, DONKER, GROEN, LICHTGROEN, BLAUW, LICHTBLAUW,
                   ORANJE, ROOD, GEEL, GRIJS, LICHTGRIJS, BRUIN, ZAND, PAARS)

MAP = "biologie-boost"
T = lambda s, n: f"{s} — deel {n}"  # noqa: E731
HOM = "Homeostase en waterhuishouding bij planten"
PRI = "Van prikkel tot reactie en het zenuwstelsel"
OOG = "Het oog"
OOR = "Het oor en het evenwicht"
SPI = "De spieren en de klieren"
VOO = "Voortplanting en de menstruatiecyclus"
BIO = "Biodiversiteit en micro-organismen"
GED = "Gedrag en interactie"
MAT = "Materie- en energiestromen in een ecosysteem"
KRI = "Kringlopen, voedselrelaties en de mens"
LEV = "Levensreddend handelen"
WET = "Wetenschappelijk onderzoek en STEM"

HUID = "#f2c9a5"
ROZE = "#e9a3a0"
PRENTEN = []


def prent(naam, wat):
    p = Prent(naam, wat)
    PRENTEN.append(p)
    return p


def vraagteken(p, x, y, tx, ty, g=40):
    """Rode pijl van een vraagteken (tx, ty) naar het punt (x, y)."""
    p.pijl(tx, ty, x, y, ROOD, 4)
    p.tekst(tx + (-18 if tx > x else 18), ty + 14, "?", g, "middle", ROOD, True)


def assen(p, x0, y0, b, h, xt, yt):
    p.pijl(x0, y0, x0 + b, y0, DONKER, 4)
    p.pijl(x0, y0, x0, y0 - h, DONKER, 4)
    p.tekst(x0 + b - 10, y0 - 14, xt, 22, "end")
    p.tekst(x0 + 12, y0 - h + 4, yt, 22, "start")


# --- planten ------------------------------------------------------------------
p = prent("cel-turgor", "Twee plantencellen: links een cel met een volle vacuole die tegen de celwand duwt, rechts een cel waarvan de vacuole is leeggelopen")
for x0, vol, t in ((80, True, "genoeg water"), (450, False, "te weinig water")):
    p.rect(x0, 90, 270, 300, "#e7f2d8", GROEN, 14, 6)
    if vol:
        p.rect(x0 + 18, 108, 234, 264, LICHTBLAUW, BLAUW, 40, 3)
        for a in range(0, 360, 45):
            cx, cy = x0 + 135, 240
            p.pijl(cx + 60 * math.cos(math.radians(a)), cy + 70 * math.sin(math.radians(a)),
                   cx + 105 * math.cos(math.radians(a)), cy + 115 * math.sin(math.radians(a)), BLAUW, 3, 14)
    else:
        p.pad(f"M {x0+60} 160 C {x0+120} 130, {x0+200} 170, {x0+210} 240 C {x0+220} 320, {x0+120} 340, {x0+70} 300 C {x0+40} 260, {x0+30} 190, {x0+60} 160 Z", LICHTBLAUW, BLAUW, 3)
    for i in range(6):
        p.ellips(x0 + 40 + (i % 3) * 95, 120 + (i // 3) * 250, 14, 8, "#6e9a4c", GROEN, 2)
    p.tekst(x0 + 135, 430, t, 26, vet=True)
p.tekst(400, 55, "Hoe noem je de druk in de volle vacuole?", 26, kleur=ROOD, vet=True)

p = prent("huidmondje", "Een huidmondje in de opperhuid van een blad, gezien van bovenaf: twee boonvormige cellen rond een opening")
random.seed(3)
for r in range(4):
    for c in range(6):
        x, y = 40 + c * 125 + (r % 2) * 50, 40 + r * 115
        p.pad(f"M {x} {y} l 110 {random.randint(-8,8)} l {random.randint(-6,6)} 100 l -110 {random.randint(-8,8)} Z", "#eef5e4", GRIJS, 2)
p.ellips(400, 250, 150, 105, "#eef5e4", "none", 0)
p.pad("M 400 155 C 300 155, 270 345, 400 345 C 360 300, 360 200, 400 155 Z", "#9cc27a", GROEN, 4)
p.pad("M 400 155 C 500 155, 530 345, 400 345 C 440 300, 440 200, 400 155 Z", "#9cc27a", GROEN, 4)
for x, y in ((345, 210), (340, 290), (455, 210), (460, 290)):
    p.ellips(x, y, 10, 6, GROEN, GROEN, 1)
p.tekst(400, 258, "opening", 18, kleur=GRIJS)
vraagteken(p, 330, 250, 170, 250)
vraagteken(p, 470, 250, 630, 250)

p = prent("vaatbundel", "Doorsnede van een stengel met een vaatbundel: buisjes voor water naar boven en buisjes voor suikers naar boven en beneden")
p.rect(90, 40, 260, 420, "#e7f2d8", GROEN, 30, 5)
for i, x in enumerate((140, 180)):
    p.rect(x, 60, 28, 380, LICHTBLAUW, BLAUW, 6, 3)
    for y in range(80, 440, 60):
        p.lijn(x, y, x + 28, y, BLAUW, 2)
for x in (250, 290):
    p.rect(x, 60, 26, 380, "#f6dcae", ORANJE, 6, 3)
    for y in range(90, 440, 50):
        p.lijn(x, y, x + 26, y + 6, ORANJE, 2)
p.pijl(110, 380, 110, 110, BLAUW, 5)
p.pijl(330, 140, 330, 380, ORANJE, 5)
p.pijl(330, 380, 330, 140, ORANJE, 5)
p.tekst(390, 140, "houtvaten (xyleem)", 26, "start", BLAUW, True)
p.tekst(390, 330, "zeefvaten (floëem)", 26, "start", ORANJE, True)
p.pad("M 125 30 L 125 18 L 325 18 L 325 30", "none", ROOD, 4)
p.tekst(390, 470, "samen heten ze: ?", 32, "start", ROOD, True)

p = prent("tropie-kiemplant", "Een kiemplantje op de vensterbank: de wortel groeit naar beneden, de stengel buigt naar het raam")
p.rect(560, 40, 200, 300, "#fff6c9", GEEL, 0, 6)
p.lijn(660, 40, 660, 340, GEEL, 4)
p.lijn(560, 190, 760, 190, GEEL, 4)
for y in (110, 200, 290):
    p.pijl(540, y, 440, y + 10, ORANJE, 5)
p.tekst(660, 380, "raam met licht", 24, kleur=ORANJE)
p.rect(120, 310, 360, 160, "#c9a27a", BRUIN, 6, 3)
p.lijn(120, 310, 480, 310, BRUIN, 5)
p.pad("M 280 320 C 278 380, 290 420, 270 460", "none", "#d9c8a0", 8)
p.pad("M 276 380 l -30 30 M 282 400 l 30 25", "none", "#d9c8a0", 4)
p.pad("M 280 310 C 280 220, 300 160, 380 120", "none", GROEN, 10)
p.ellips(395, 110, 32, 14, "#6e9a4c", GROEN, 3, 'transform="rotate(-25 395 110)"')
p.ellips(345, 150, 30, 12, "#6e9a4c", GROEN, 3, 'transform="rotate(30 345 150)"')

# --- zenuwstelsel ----------------------------------------------------------------
p = prent("reflexboog", "Schema: een hand raakt een hete pan, een signaal gaat langs een zenuw naar het ruggemerg en meteen terug naar de armspier")
p.ellips(140, 400, 110, 30, GRIJS, DONKER, 3)
p.rect(60, 360, 160, 40, "#555", DONKER, 8, 2)
for x in (100, 140, 180):
    p.pad(f"M {x} 350 c -15 -20 15 -30 0 -55", "none", ROOD, 4)
p.pad("M 150 300 C 170 250, 210 230, 260 225 L 420 225", "none", HUID, 40)
p.pad("M 150 300 C 170 250, 210 230, 260 225 L 420 225", "none", DONKER, 2, 'stroke-dasharray="1 0" opacity="0.3"')
p.ellips(330, 200, 70, 22, "#c97b6b", DONKER, 2)
p.rect(560, 60, 120, 380, "#f1e4c8", DONKER, 50, 4)
p.ellips(620, 250, 36, 50, "#d9c7a0", GRIJS, 2)
p.boogpijl("M 170 290 C 300 110, 480 90, 600 220", BLAUW, 5)
p.boogpijl("M 600 280 C 520 330, 420 320, 360 225", ROOD, 5)
p.tekst(380, 115, "zenuw naar binnen", 22, kleur=BLAUW)
p.tekst(420, 370, "zenuw naar de spier", 22, kleur=ROOD)
p.tekst(620, 480, "ruggemerg", 22)
p.tekst(400, 40, "Hoe noem je deze korte weg?", 28, kleur=ROOD, vet=True)

p = prent("kniepeesreflex", "Een been van iemand die zit, met een hamertje dat net onder de knieschijf tikt en het onderbeen dat naar voren schopt")
p.rect(60, 200, 300, 40, BRUIN, DONKER, 6, 2)
p.rect(80, 240, 20, 220, BRUIN, DONKER, 0, 2)
p.pad("M 120 160 L 420 160 L 420 230 L 120 230 Z", "#6c8fb5", DONKER, 3)
p.cirkel(420, 195, 38, HUID, DONKER, 3)
p.pad("M 400 225 L 520 430 L 560 410 L 445 205 Z", HUID, DONKER, 3)
p.pad("M 400 225 L 440 470 L 480 470 L 445 210 Z", HUID, GRIJS, 2, 'stroke-dasharray="8 6" opacity="0.5"')
p.boogpijl("M 470 470 C 520 470, 560 450, 575 420", ORANJE, 5)
p.lijn(600, 160, 470, 245, BRUIN, 10)
p.rect(440, 225, 50, 30, ROOD, DONKER, 6, 2, 'transform="rotate(-30 465 240)"')
p.tekst(640, 150, "tikje", 26, kleur=ROOD, vet=True)


def neuron(p, vraag):
    p.cirkel(150, 250, 55, "#f3d9b1", ORANJE, 4)
    p.cirkel(150, 250, 18, PAARS, PAARS, 1)
    for a in (110, 150, 190, 230, 260, 300):
        r = math.radians(a)
        x1, y1 = 150 + 55 * math.cos(r), 250 + 55 * math.sin(r)
        x2, y2 = 150 + 110 * math.cos(r), 250 + 110 * math.sin(r)
        p.lijn(x1, y1, x2, y2, ORANJE, 5)
        p.lijn(x2, y2, x2 + 25 * math.cos(r + 0.6), y2 + 25 * math.sin(r + 0.6), ORANJE, 3)
        p.lijn(x2, y2, x2 + 25 * math.cos(r - 0.6), y2 + 25 * math.sin(r - 0.6), ORANJE, 3)
    p.lijn(205, 250, 680, 250, ORANJE, 6)
    for x in range(240, 640, 90):
        p.rect(x, 232, 72, 36, "#fbf0b8", GEEL, 16, 3)
    for a in (-30, 0, 30):
        r = math.radians(a)
        p.lijn(680, 250, 680 + 60 * math.cos(r), 250 + 60 * math.sin(r), ORANJE, 4)
        p.cirkel(680 + 66 * math.cos(r), 250 + 66 * math.sin(r), 9, ORANJE, ORANJE, 1)
    if vraag == "dendrieten":
        vraagteken(p, 70, 200, 60, 60)
        vraagteken(p, 95, 340, 70, 450)
        p.tekst(600, 120, "korte uitlopers die", 24, kleur=ROOD)
        p.tekst(600, 150, "signalen opvangen", 24, kleur=ROOD)
    else:
        vraagteken(p, 321, 252, 330, 400)
        vraagteken(p, 411, 252, 450, 400)
        p.tekst(560, 130, "kleine onderbrekingen", 24, kleur=ROOD)
        p.tekst(560, 160, "in de witte schede", 24, kleur=ROOD)


neuron(prent("neuron-dendrieten", "Tekening van een zenuwcel: cellichaam met kern, korte vertakte uitlopers en een lang axon met een schede"), "dendrieten")
neuron(prent("neuron-ranvier", "Tekening van een zenuwcel met een lang axon dat in stukjes omhuld is, met kleine open plekjes tussen de stukjes"), "ranvier")

p = prent("synaps", "Een synaps: het eindknopje van een zenuwcel met blaasjes, een smalle spleet en de volgende cel met receptoren")
p.pad("M 40 150 C 200 150, 260 90, 380 120 C 470 140, 480 360, 380 380 C 260 410, 200 350, 40 350 Z", "#f3d9b1", ORANJE, 4)
random.seed(4)
for i in range(14):
    x, y = random.uniform(250, 420), random.uniform(170, 330)
    p.cirkel(x, y, 16, "#ffffff", PAARS, 3)
    for k in range(3):
        p.cirkel(x + random.uniform(-6, 6), y + random.uniform(-6, 6), 3, PAARS, PAARS, 0)
p.pad("M 760 100 L 530 100 C 510 200, 510 300, 530 400 L 760 400", "#e2ecd2", GROEN, 4)
for y in range(150, 380, 45):
    p.rect(515, y, 22, 26, GROEN, GROEN, 4, 1)
for i in range(10):
    p.cirkel(random.uniform(475, 510), random.uniform(170, 340), 4, PAARS, PAARS, 0)
p.pijl(150, 250, 260, 250, ORANJE, 5)
p.tekst(150, 230, "impuls", 22, kleur=ORANJE)
p.tekst(650, 260, "volgende cel", 24, kleur=GROEN, vet=True)
p.tekst(490, 450, "spleet", 22, kleur=GRIJS)

# --- oog ------------------------------------------------------------------------


def oogbol(p):
    p.cirkel(430, 250, 190, "#ffffff", DONKER, 6)
    p.pad("M 430 60 A 190 190 0 0 1 430 440", "none", ROZE, 10)
    p.ellips(245, 250, 30, 120, LICHTBLAUW, BLAUW, 3, 'fill-opacity="0.5"')
    p.pad("M 260 160 L 260 205 M 260 295 L 260 340", "none", "#5a8a4a", 14)
    p.ellips(290, 250, 26, 56, "#fff3c4", ORANJE, 3)
    p.pad("M 612 225 L 760 210 L 760 290 L 612 275", GEEL, DONKER, 3)


p = prent("oog-doorsnede", "Doorsnede van het oog met lichtstralen die van links binnenkomen; het voorste doorzichtige deel heeft een vraagteken")
oogbol(p)
for y in (200, 250, 300):
    p.pijl(30, y, 215, y + (250 - y) * 0.15, GEEL, 5)
vraagteken(p, 220, 150, 120, 70)

p = prent("oog-vooraanzicht", "Een oog van voren gezien: het wit, de gekleurde iris en de zwarte opening in het midden")
p.pad("M 100 250 C 250 80, 550 80, 700 250 C 550 420, 250 420, 100 250 Z", "#ffffff", DONKER, 5)
p.cirkel(400, 250, 120, "#5d8fb0", BLAUW, 4)
for a in range(0, 360, 15):
    r = math.radians(a)
    p.lijn(400 + 50 * math.cos(r), 250 + 50 * math.sin(r), 400 + 115 * math.cos(r), 250 + 115 * math.sin(r), "#3d6c8c", 2)
p.cirkel(400, 250, 48, "#111", "#111", 1)
p.cirkel(380, 230, 12, "#ffffff", "none", 0)
p.pijl(560, 110, 430, 230, ROOD, 4)
p.tekst(580, 100, "?", 44, "middle", ROOD, True)

p = prent("blinde-vlek", "Achterkant van het oog: het netvlies en de plaats waar de oogzenuw het oog verlaat")
oogbol(p)
for i, y in enumerate(range(120, 400, 22)):
    a = math.asin(max(-1, min(1, (y - 250) / 175)))
    x = 430 + 175 * math.cos(a)
    if abs(y - 250) > 30:
        p.lijn(x - 8, y, x + 4, y, PAARS, 3)
vraagteken(p, 612, 250, 650, 420)
p.tekst(700, 200, "oogzenuw", 22, kleur=DONKER)

p = prent("bijziend", "Een oog waarbij de lichtstralen van ver weg al vóór het netvlies samenkomen; voor het oog staat een bril met een vraagteken")
oogbol(p)
p.pad("M 30 190 L 290 200 L 520 250 L 600 280", "none", GEEL, 5)
p.pad("M 30 310 L 290 300 L 520 250 L 600 220", "none", GEEL, 5)
p.cirkel(520, 250, 9, ROOD, ROOD, 1)
p.rect(120, 150, 40, 200, "#ffffff", ROOD, 20, 4, 'stroke-dasharray="10 6"')
p.tekst(140, 130, "welke lens?", 24, kleur=ROOD, vet=True)
p.tekst(520, 470, "beeld valt vóór het netvlies", 22, kleur=ROOD)

# --- oor ------------------------------------------------------------------------


def oor(p):
    p.pad("M 60 120 C 20 160, 30 330, 90 380 C 130 400, 140 340, 120 300 C 105 270, 150 250, 150 230 C 150 150, 110 90, 60 120 Z", HUID, DONKER, 4)
    p.rect(140, 215, 190, 40, "#f6e3cf", DONKER, 12, 3)
    p.ellips(335, 235, 8, 45, ROZE, DONKER, 3)
    p.pad("M 345 215 L 375 200 L 395 230 L 425 220 L 440 240", "none", GRIJS, 8)
    p.cirkel(375, 200, 12, LICHTGRIJS, DONKER, 2)
    p.cirkel(410, 228, 12, LICHTGRIJS, DONKER, 2)
    p.pad("M 520 260 m -45 0 a 45 45 0 1 1 90 0 a 34 34 0 1 1 -68 0 a 23 23 0 1 1 46 0 a 12 12 0 1 1 -24 0", "#f7d9a8", ORANJE, 5)
    for a in (0, 70, 140):
        r = math.radians(a)
        p.ellips(500 + 60 * math.cos(r), 150 + 35 * math.sin(r), 45, 18, "none", BLAUW, 5, f'transform="rotate({a} {500+60*math.cos(r)} {150+35*math.sin(r)})"')
    p.pad("M 440 245 L 475 260", "none", GRIJS, 6)
    p.pad("M 360 270 C 380 330, 420 380, 460 420", "none", "#d9a066", 18)
    p.pad("M 565 250 L 730 250", "none", GEEL, 10)


p = prent("oor-middenoor", "Doorsnede van het oor: oorschelp, gehoorgang, trommelvel, drie kleine beentjes, slakkenhuis en zenuw; bij de beentjes staat een vraagteken")
oor(p)
vraagteken(p, 395, 215, 360, 80)

p = prent("oor-slakkenhuis", "Doorsnede van het oor: oorschelp, gehoorgang, trommelvel, gehoorbeentjes, een opgerold deel en de zenuw; bij het opgerolde deel staat een vraagteken")
oor(p)
vraagteken(p, 545, 280, 640, 410)

p = prent("evenwicht-kanaal", "Een kanaaltje van het evenwichtsorgaan als ring met vloeistof: het hoofd draait, de vloeistof blijft achter en buigt de haarcellen")
p.cirkel(300, 260, 170, "none", BLAUW, 50)
p.cirkel(300, 260, 170, "none", LICHTBLAUW, 40)
p.boogpijl("M 160 150 A 180 180 0 0 1 440 150", DONKER, 6)
p.tekst(300, 50, "het hoofd draait zo", 24, vet=True)
p.boogpijl("M 420 380 A 150 150 0 0 1 180 380", BLAUW, 4)
p.tekst(300, 485, "de vloeistof blijft achter", 22, kleur=BLAUW)
p.rect(115, 230, 40, 60, GEEL, ORANJE, 8, 3)
for i in range(4):
    p.pad(f"M {120+i*10} 230 q 8 -25 25 -30", "none", ORANJE, 3)
p.tekst(560, 220, "Hoe merkt het oor", 26, "start", ROOD, True)
p.tekst(560, 255, "dat je draait?", 26, "start", ROOD, True)

p = prent("wagenziek", "Een kind leest op de achterbank van een rijdende auto")
p.pad("M 60 330 L 120 220 L 520 210 L 640 300 L 740 310 L 740 390 L 60 390 Z", "#7aa6c8", DONKER, 4)
p.pad("M 150 230 L 330 225 L 330 300 L 130 300 Z", "#e9f3fb", DONKER, 3)
p.pad("M 350 225 L 510 222 L 590 300 L 350 300 Z", "#e9f3fb", DONKER, 3)
p.cirkel(200, 255, 20, HUID, DONKER, 2)
p.rect(205, 270, 40, 25, ROOD, DONKER, 2, 2, 'transform="rotate(-15 225 282)"')
for x in (190, 600):
    p.cirkel(x, 395, 45, "#333", DONKER, 3)
    p.cirkel(x, 395, 18, LICHTGRIJS, DONKER, 2)
for y in (250, 300, 350):
    p.lijn(770, y, 790, y, GRIJS, 4)
p.pijl(40, 450, 700, 450, GRIJS, 4)
p.tekst(370, 485, "de auto rijdt en draait", 22, kleur=GRIJS)
p.tekst(200, 120, "ogen: kijken naar het boek", 24, "start", BLAUW)
p.tekst(200, 160, "oren: voelen bochten en remmen", 24, "start", ORANJE)

# --- spieren en klieren -------------------------------------------------------
p = prent("arm-spierpaar", "Een gebogen arm met twee spieren: één aan de voorkant en één aan de achterkant van de bovenarm")
p.pad("M 90 230 L 430 230 L 430 290 L 90 290 Z", HUID, DONKER, 3)
p.pad("M 400 260 L 560 70 L 610 110 L 455 290 Z", HUID, DONKER, 3)
p.ellips(590, 70, 40, 34, HUID, DONKER, 3)
p.lijn(110, 260, 420, 260, "#f6f1e2", 14)
p.lijn(425, 262, 575, 95, "#f6f1e2", 12)
p.ellips(260, 205, 150, 42, "#d9776b", DONKER, 3)
p.pad("M 410 200 L 470 190", "none", DONKER, 4)
p.ellips(250, 312, 150, 34, "#e59a8e", DONKER, 3)
p.pad("M 395 315 L 445 290", "none", DONKER, 4)
p.tekst(260, 150, "spier A", 28, kleur=ROOD, vet=True)
p.tekst(250, 385, "spier B", 28, kleur=ROOD, vet=True)
p.tekst(400, 440, "Hoe werken A en B samen", 26, kleur=DONKER, vet=True)
p.tekst(400, 475, "als je de arm buigt en strekt?", 26, kleur=DONKER, vet=True)

p = prent("sarcomeer", "Een sarcomeer: dunne draden vast aan twee platen aan de zijkant, dikke draden in het midden; de platen hebben een vraagteken")
for x in (120, 680):
    p.rect(x - 8, 100, 16, 280, PAARS, PAARS, 2, 1)
for y in range(130, 380, 50):
    p.lijn(120, y, 360, y, "#6aa0c8", 5)
    p.lijn(440, y, 680, y, "#6aa0c8", 5)
for y in range(155, 360, 50):
    p.lijn(240, y, 560, y, ORANJE, 12)
vraagteken(p, 120, 100, 90, 40)
vraagteken(p, 680, 100, 710, 40)
p.tekst(400, 440, "dunne en dikke draden in een spiervezel", 24, kleur=GRIJS)

p = prent("glucose-maaltijd", "Grafiek van het suikergehalte in het bloed over enkele uren, met een maaltijd aangeduid; het verdere verloop is een vraagteken")
assen(p, 90, 430, 660, 370, "tijd (uur)", "glucose in het bloed")
p.lijn(90, 300, 740, 300, GRIJS, 2, True)
p.tekst(745, 290, "normaal", 20, "end", GRIJS)
p.pad("M 90 300 L 220 300 C 260 300, 280 160, 320 150", "none", ROOD, 6)
p.tekst(330, 150, "?", 48, "start", ROOD, True)
p.rect(190, 330, 70, 50, "#f6c56b", BRUIN, 8, 3)
p.tekst(225, 405, "boterham", 22)
for i, x in enumerate(range(90, 741, 130)):
    if i < 5:
        p.tekst(x, 460, str(i), 20)

p = prent("schildklier", "Een hals en een hoofd in zijaanzicht met een plek onderaan de hals vooraan, gemarkeerd met een vraagteken")
p.pad("M 320 470 L 320 330 C 250 320, 230 250, 240 170 C 250 80, 330 40, 410 50 C 500 60, 540 130, 535 200 L 560 250 L 530 260 C 530 300, 510 320, 470 320 L 470 470 Z", HUID, DONKER, 4)
p.pad("M 350 440 C 400 420, 440 420, 470 440", "none", GRIJS, 3)
p.ellips(470, 395, 24, 30, ROOD, DONKER, 3, 'fill-opacity="0.6"')
vraagteken(p, 490, 390, 640, 390)
p.tekst(620, 450, "een klier in de hals", 22, kleur=GRIJS)

# --- voortplanting ------------------------------------------------------------
p = prent("vrouwelijke-organen", "Schema van de baarmoeder met twee buizen naar de eierstokken; een eicel en zaadcellen ontmoeten elkaar in een buis met een vraagteken")
p.pad("M 330 160 C 330 300, 360 360, 400 360 C 440 360, 470 300, 470 160 Z", ROZE, DONKER, 4)
p.rect(380, 360, 40, 100, ROZE, DONKER, 8, 4)
p.pad("M 340 175 C 260 120, 200 120, 130 170", "none", ROZE, 22)
p.pad("M 460 175 C 540 120, 600 120, 670 170", "none", ROZE, 22)
p.ellips(130, 230, 50, 32, "#f3c2a8", DONKER, 3)
p.ellips(670, 230, 50, 32, "#f3c2a8", DONKER, 3)
p.cirkel(560, 135, 14, "#fff3c4", ORANJE, 3)
for i in range(4):
    x = 470 + i * 20
    p.cirkel(x, 160 - i * 4, 5, BLAUW, BLAUW, 1)
    p.pad(f"M {x-5} {160-i*4} l -18 8", "none", BLAUW, 2)
vraagteken(p, 570, 125, 640, 50)
p.tekst(400, 490, "Waar vindt de bevruchting meestal plaats?", 24, kleur=ROOD, vet=True)

p = prent("navelstreng", "Een ongeboren kind in de baarmoeder, verbonden met de placenta door een koord met een vraagteken")
p.ellips(400, 260, 260, 210, ROZE, DONKER, 5)
p.ellips(400, 260, 235, 185, "#dbeaf7", "none", 0)
p.pad("M 240 110 C 300 70, 380 70, 420 90 L 400 120 C 360 105, 300 110, 260 140 Z", "#b04a4a", DONKER, 3)
p.cirkel(470, 200, 60, HUID, DONKER, 3)
p.ellips(440, 320, 90, 70, HUID, DONKER, 3)
p.pad("M 380 360 C 340 330, 340 300, 370 280", "none", DONKER, 3)
p.pad("M 330 115 C 300 200, 330 280, 410 310", "none", "#c98aa8", 12)
vraagteken(p, 320, 220, 120, 260)
p.tekst(560, 470, "vruchtwater", 22, kleur=BLAUW)

p = prent("cyclus-28-dagen", "Een tijdbalk van 28 dagen: de menstruatie in de eerste dagen, een rijpend blaasje, en halverwege een moment met een vraagteken")
p.rect(60, 210, 680, 60, "#ffffff", DONKER, 10, 3)
p.rect(60, 210, 120, 60, ROZE, DONKER, 10, 3)
for d in range(0, 29, 7):
    x = 60 + d * 680 / 28
    p.lijn(x, 270, x, 290, DONKER, 3)
    p.tekst(x, 320, f"dag {d or 1}", 22)
p.tekst(120, 195, "menstruatie", 22, kleur=ROOD)
for i, r in enumerate((14, 22, 32)):
    p.cirkel(200 + i * 60, 130, r, "#fff3c4", ORANJE, 3)
p.pijl(340, 130, 395, 130, ORANJE, 3)
x14 = 60 + 14 * 680 / 28
p.cirkel(x14, 240, 16, ROOD, DONKER, 2)
vraagteken(p, x14, 225, 470, 90)
p.tekst(400, 430, "Wat gebeurt er rond dag 14?", 26, kleur=ROOD, vet=True)

p = prent("hormoon-cyclus", "Grafiek over 28 dagen: één hormoon van de eierstok stijgt in de eerste helft, een ander overheerst in de tweede helft")
assen(p, 80, 420, 680, 360, "dag van de cyclus", "hoeveelheid")
for d in (1, 7, 14, 21, 28):
    p.tekst(80 + d * 23, 450, str(d), 20)
p.pad("M 103 380 C 200 370, 300 200, 402 120 C 430 250, 470 300, 550 270 C 640 250, 700 360, 724 380", "none", ROOD, 6)
p.pad("M 103 400 C 300 400, 380 395, 420 380 C 500 170, 600 160, 660 260 C 690 330, 710 390, 724 400", "none", BLAUW, 6, 'stroke-dasharray="14 8"')
p.tekst(240, 230, "?", 48, "middle", ROOD, True)
p.tekst(600, 150, "progesteron", 22, kleur=BLAUW)

# --- biodiversiteit en micro-organismen ---------------------------------------
p = prent("ecoduct", "Een brug met bomen en struiken over een drukke autosnelweg, met een hert dat erover wandelt")
p.rect(0, 330, 800, 110, "#8a8a8a", "none", 0, 0)
for y in (370, 400):
    for x in range(20, 800, 80):
        p.lijn(x, y, x + 40, y, "#ffffff", 4)
for x, k in ((100, ROOD), (520, BLAUW), (690, GEEL)):
    p.rect(x, 345 if k != BLAUW else 395, 80, 32, k, DONKER, 8, 2)
p.pad("M 0 330 L 0 240 L 220 220 L 580 220 L 800 240 L 800 330 Z", "#b9d49a", GROEN, 0)
p.pad("M 180 330 L 180 230 L 620 230 L 620 330 Z", "#9cc27a", DONKER, 4)
p.rect(180, 300, 440, 30, LICHTGRIJS, DONKER, 0, 3)
for x in range(30, 800, 75):
    boom(p, x, 230 if 180 < x < 620 else 250, 1.2)
p.ellips(400, 205, 34, 16, BRUIN, DONKER, 2)
p.cirkel(440, 185, 12, BRUIN, DONKER, 2)
for dx in (-22, -10, 14, 26):
    p.lijn(400 + dx, 215, 400 + dx, 232, BRUIN, 4)
p.pad("M 445 172 l 8 -18 M 437 172 l -4 -18", "none", BRUIN, 3)

p = prent("gist-deeg", "Twee kommen deeg: in de ene met een onbekend ingrediënt is het deeg na een uur hoog gerezen, in de andere niet")
for x0, hoog, t in ((80, True, "met ?"), (450, False, "zonder")):
    if hoog:
        p.pad(f"M {x0+10} 280 C {x0} 140, {x0+260} 140, {x0+250} 280 Z", "#f3e0b5", BRUIN, 3)
    else:
        p.pad(f"M {x0+25} 290 C {x0+40} 250, {x0+220} 250, {x0+235} 290 Z", "#f3e0b5", BRUIN, 3)
    p.pad(f"M {x0} 280 L {x0+260} 280 L {x0+220} 400 L {x0+40} 400 Z", "#9fc0de", DONKER, 4)
    p.tekst(x0 + 130, 450, t, 30, kleur=ROOD if hoog else DONKER, vet=True)
p.tekst(400, 60, "na één uur op een warme plaats", 26, kleur=GRIJS)
random.seed(8)
for i in range(12):
    p.cirkel(random.uniform(120, 300), random.uniform(190, 270), random.uniform(4, 9), "#ffffff", BRUIN, 1)

p = prent("virus-bacterie", "Een bacterie met eigen celinhoud en een veel kleiner virus dat enkel uit een eiwitmantel met erfelijk materiaal bestaat")
p.ellips(260, 250, 190, 95, "#cfe3b4", GROEN, 5)
p.pad("M 150 230 C 200 180, 260 300, 320 230 C 360 190, 380 280, 350 280", "none", PAARS, 4)
random.seed(2)
for i in range(25):
    p.cirkel(random.uniform(120, 400), random.uniform(190, 310), 4, GROEN, GROEN, 0)
for i in range(6):
    p.pad(f"M {450} {220 + i*8} q 40 {-10 + i*4} 80 {10 - i*4}", "none", GROEN, 2)
p.tekst(260, 400, "bacterie", 26, vet=True)
cx, cy = 650, 250
pts = [(cx + 40 * math.cos(math.radians(a)), cy + 40 * math.sin(math.radians(a))) for a in range(0, 360, 60)]
p.veelhoek(pts, "#f6dcae", ORANJE, 4)
p.pad(f"M {cx-15} {cy} q 8 -18 16 0 q 8 18 16 0", "none", PAARS, 3)
for x, y in pts:
    p.lijn(x, y, cx + (x - cx) * 1.45, cy + (y - cy) * 1.45, ORANJE, 3)
p.tekst(cx, 340, "virus", 26, vet=True)
p.tekst(cx, 375, "(veel kleiner)", 20, kleur=GRIJS)
p.tekst(400, 470, "Wat heeft een bacterie dat een virus mist?", 24, kleur=ROOD, vet=True)

# --- gedrag ---------------------------------------------------------------------
p = prent("pavlov-hond", "Een hond die kwijlt bij het geluid van een belletje, nog voor er eten is")
p.ellips(330, 310, 140, 70, "#d9a066", BRUIN, 4)
p.cirkel(480, 230, 60, "#d9a066", BRUIN, 4)
p.ellips(520, 260, 38, 26, "#e7b980", BRUIN, 3)
p.ellips(455, 185, 18, 38, BRUIN, BRUIN, 1, 'transform="rotate(-20 455 185)"')
p.cirkel(495, 215, 6, DONKER, DONKER, 1)
p.cirkel(555, 252, 8, DONKER, DONKER, 1)
for x in (230, 270, 380, 420):
    p.rect(x, 360, 22, 80, "#d9a066", BRUIN, 6, 3)
p.pad("M 195 290 C 160 260, 150 230, 165 210", "none", BRUIN, 8)
for i in range(3):
    p.pad(f"M {525+i*10} 285 q 3 20 0 {30+i*10}", "none", BLAUW, 4)
p.pad("M 650 120 C 650 70, 720 70, 720 120 L 730 160 L 640 160 Z", GEEL, DONKER, 3)
p.cirkel(685, 168, 8, DONKER, DONKER, 1)
for a in (-40, 0, 40):
    r = math.radians(a - 90)
    p.pad(f"M {685+70*math.cos(r)} {120+70*math.sin(r)} q {10*math.cos(r+1.5)} {10*math.sin(r+1.5)} {20*math.cos(r)} {20*math.sin(r)}", "none", ORANJE, 4)
p.tekst(685, 210, "tring!", 26, kleur=ORANJE, vet=True)
p.rect(600, 400, 120, 40, "#ffffff", GRIJS, 20, 3, 'stroke-dasharray="8 6"')
p.tekst(660, 470, "nog geen eten", 22, kleur=GRIJS)

p = prent("inprenting", "Een rij jonge ganzen die achter een wandelende man aan loopt in plaats van achter hun moeder")
mens(p, 620, 400, 4.2)
for i in range(5):
    x = 480 - i * 95
    p.ellips(x, 380, 36, 24, "#f3d76b", ORANJE, 3)
    p.cirkel(x + 30, 352, 16, "#f3d76b", ORANJE, 3)
    p.veelhoek([(x + 44, 350), (x + 60, 356), (x + 44, 362)], ORANJE, ORANJE, 1)
    p.cirkel(x + 34, 348, 3, DONKER, DONKER, 0)
    p.lijn(x - 5, 402, x - 5, 420, ORANJE, 3)
    p.lijn(x + 8, 402, x + 8, 420, ORANJE, 3)
p.lijn(0, 422, 800, 422, GROEN, 4)
p.pijl(300, 460, 560, 460, GRIJS, 4)

p = prent("twee-vogels-boom", "Een boom: één vogelsoort zoekt insecten in de kruin, een andere soort klimt tegen de stam")
p.rect(370, 200, 60, 280, BRUIN, DONKER, 6, 3)
p.cirkel(400, 150, 140, "#7fae5a", GROEN, 4)
p.cirkel(300, 190, 80, "#7fae5a", GROEN, 4)
p.cirkel(500, 190, 80, "#7fae5a", GROEN, 4)


def vogel(p, x, y, kleur, k=1.0, draai=0):
    g = f'transform="rotate({draai} {x} {y})"'
    p.ellips(x, y, 30 * k, 18 * k, kleur, DONKER, 2, g)
    p.cirkel(x + 26 * k, y - 12 * k, 12 * k, kleur, DONKER, 2)
    p.veelhoek([(x + 36 * k, y - 14 * k), (x + 52 * k, y - 10 * k), (x + 36 * k, y - 6 * k)], ORANJE, DONKER, 1)


vogel(p, 330, 110, GEEL)
vogel(p, 470, 80, GEEL)
vogel(p, 455, 330, BLAUW, 1, -80)
p.tekst(130, 60, "soort A", 26, kleur=ORANJE, vet=True)
p.tekst(600, 360, "soort B", 26, kleur=BLAUW, vet=True)
p.pijl(195, 70, 300, 105, ORANJE, 3)
p.pijl(590, 350, 490, 335, BLAUW, 3)

p = prent("teek-hond", "Een hond met een vergrote teek die zich in de huid heeft vastgezet en bloed zuigt")
p.ellips(280, 320, 170, 80, "#d9a066", BRUIN, 4)
p.cirkel(460, 240, 65, "#d9a066", BRUIN, 4)
p.ellips(510, 270, 40, 28, "#e7b980", BRUIN, 3)
for x in (170, 220, 340, 390):
    p.rect(x, 370, 24, 90, "#d9a066", BRUIN, 6, 3)
p.cirkel(310, 270, 10, "#4a2c1a", DONKER, 2)
p.cirkel(600, 140, 95, "#ffffff", GRIJS, 4)
p.lijn(318, 262, 535, 205, GRIJS, 3, True)
p.ellips(600, 150, 48, 38, "#4a2c1a", DONKER, 3)
p.cirkel(600, 102, 12, "#4a2c1a", DONKER, 2)
for s in (-1, 1):
    for i in range(4):
        p.lijn(600 + s * 40, 130 + i * 15, 600 + s * 72, 115 + i * 22, DONKER, 3)
p.tekst(600, 270, "teek (vergroot)", 22, kleur=GRIJS)

# --- materie en energie ---------------------------------------------------------
p = prent("waterplant-belletjes", "Een waterplant in een buisje water onder een lamp; uit de plant stijgen belletjes op die je kan tellen")
p.pad("M 120 60 L 260 60 L 220 130 L 160 130 Z", GEEL, DONKER, 3)
p.lijn(190, 20, 190, 60, DONKER, 4)
for a in (60, 90, 120):
    r = math.radians(a)
    p.lijn(190 + 70 * math.cos(r), 130 + 70 * math.sin(r) - 40, 190 + 130 * math.cos(r), 130 + 130 * math.sin(r) - 40, GEEL, 4)
p.rect(330, 60, 160, 400, "#e9f3fb", DONKER, 20, 4)
p.rect(334, 120, 152, 336, LICHTBLAUW, "none", 16, 0)
p.pad("M 410 440 C 400 380, 420 320, 410 230", "none", GROEN, 8)
for y in range(260, 430, 30):
    p.ellips(395 if y % 60 else 425, y, 22, 9, "#6e9a4c", GROEN, 2, f'transform="rotate({-30 if y % 60 else 30} {395 if y % 60 else 425} {y})"')
for i, y in enumerate((200, 170, 140)):
    p.cirkel(412 + (i % 2) * 6, y, 7, "#ffffff", BLAUW, 2)
p.tekst(640, 160, "welk gas", 30, kleur=ROOD, vet=True)
p.tekst(640, 200, "zit in de", 30, kleur=ROOD, vet=True)
p.tekst(640, 240, "belletjes?", 30, kleur=ROOD, vet=True)
p.pijl(520, 150, 440, 170, ROOD, 3)

p = prent("plant-dag-nacht", "Een plant overdag in de zon en dezelfde plant 's nachts onder de maan, met pijlen voor gassen in en uit en vraagtekens")
for x0, dag in ((40, True), (420, False)):
    p.rect(x0, 40, 340, 420, "#fff8dc" if dag else "#2b3a55", "none", 20, 0)
    if dag:
        p.cirkel(x0 + 280, 100, 40, GEEL, ORANJE, 3)
    else:
        p.pad(f"M {x0+280} 60 a 40 40 0 1 0 30 70 a 32 32 0 1 1 -30 -70 Z", "#f3f0d0", "none", 0)
    p.pad(f"M {x0+170} 430 L {x0+170} 230", "none", GROEN, 8)
    p.ellips(x0 + 130, 270, 45, 18, "#6e9a4c", GROEN, 3)
    p.ellips(x0 + 210, 230, 45, 18, "#6e9a4c", GROEN, 3)
    p.rect(x0 + 110, 420, 120, 40, BRUIN, DONKER, 6, 2)
    kl = DONKER if dag else "#ffffff"
    p.pijl(x0 + 40, 180, x0 + 110, 240, kl, 4)
    p.pijl(x0 + 250, 260, x0 + 320, 200, kl, 4)
    p.tekst(x0 + 40, 165, "?", 36, "middle", ROOD if dag else "#ff9b8f", True)
    p.tekst(x0 + 325, 190, "?", 36, "middle", ROOD if dag else "#ff9b8f", True)
    p.tekst(x0 + 170, 85, "overdag" if dag else "'s nachts", 28, kleur=kl, vet=True)

p = prent("energiepiramide", "Een piramide met vier lagen: planten onderaan, daarboven planteneters, dan kleine en grote vleeseters; elke laag is veel smaller")
lagen = [("planten", "#9cc27a"), ("planteneters", "#f3d76b"), ("kleine vleeseters", "#f6b56b"), ("grote vleeseters", "#e98b7a")]
for i, (t, k) in enumerate(lagen):
    b = (640, 470, 330, 250)[i]
    y = 400 - i * 90
    p.rect(400 - b / 2, y, b, 80, k, DONKER, 6, 3)
    p.tekst(400, y + 50, t, 24, vet=True)
p.tekst(400, 40, "Waarom wordt elke laag smaller?", 26, kleur=ROOD, vet=True)

p = prent("voedselweb", "Een voedselweb met gras, konijn, muis, vos, uil en sprinkhaan, met pijlen die tonen wie door wie gegeten wordt")
knopen = {"gras": (400, 440), "konijn": (180, 300), "muis": (400, 300), "sprinkhaan": (620, 330),
          "vos": (250, 120), "uil": (520, 110), "merel": (700, 180)}
pijlen = [("gras", "konijn"), ("gras", "muis"), ("gras", "sprinkhaan"), ("konijn", "vos"), ("muis", "vos"),
          ("muis", "uil"), ("sprinkhaan", "merel"), ("merel", "uil"), ("sprinkhaan", "muis")]
for a, b in pijlen:
    (x1, y1), (x2, y2) = knopen[a], knopen[b]
    d = math.hypot(x2 - x1, y2 - y1)
    p.pijl(x1 + (x2 - x1) * 45 / d, y1 + (y2 - y1) * 30 / d, x2 - (x2 - x1) * 60 / d, y2 - (y2 - y1) * 34 / d, GRIJS, 3)
for t, (x, y) in knopen.items():
    p.rect(x - 70, y - 24, 140, 46, "#e7f2d8" if t == "gras" else "#fff3df", DONKER, 20, 3)
    p.tekst(x, y + 9, t, 24, vet=True)

# --- kringlopen -----------------------------------------------------------------
p = prent("koolstofkringloop", "Kringloop van koolstof: koolstofdioxide in de lucht, een boom, een dier, een fabriek en de bodem, met pijlen; één pijl van de lucht naar de boom heeft een vraagteken")
p.rect(200, 30, 400, 70, "#e9f3fb", BLAUW, 30, 3)
p.tekst(400, 75, "CO₂ in de lucht", 28, kleur=BLAUW, vet=True)
boom(p, 140, 380, 3.2)
p.ellips(420, 360, 60, 32, "#d9a066", BRUIN, 3)
p.cirkel(480, 330, 22, "#d9a066", BRUIN, 3)
for x in (385, 450):
    p.lijn(x, 385, x, 420, BRUIN, 6)
p.rect(620, 300, 110, 120, LICHTGRIJS, DONKER, 0, 3)
p.rect(690, 220, 26, 80, LICHTGRIJS, DONKER, 0, 3)
p.rect(0, 430, 800, 70, "#c9a27a", "none", 0, 0)
p.boogpijl("M 210 100 C 170 140, 150 180, 145 225", ROOD, 5)
p.tekst(200, 175, "?", 44, "middle", ROOD, True)
p.boogpijl("M 470 290 C 470 220, 440 150, 410 105", DONKER, 4)
p.boogpijl("M 705 215 C 690 160, 640 120, 590 95", DONKER, 4)
p.boogpijl("M 220 300 L 360 350", DONKER, 4)

p = prent("wortelknolletjes", "Wortel van een klaverplant met kleine bolletjes erop; een vergrootglas toont dat er bacteriën in zitten")
p.rect(0, 120, 800, 380, "#d8bf98", "none", 0, 0)
p.pad("M 200 120 L 200 85", "none", GROEN, 8)
for a in (-60, 0, 60):
    r = math.radians(a - 90)
    p.cirkel(200 + 34 * math.cos(r), 80 + 34 * math.sin(r), 22, "#6e9a4c", GROEN, 3)
p.pad("M 200 120 C 200 220, 180 300, 200 440 M 200 200 C 240 240, 280 260, 330 260 M 195 300 C 150 330, 120 360, 100 420 M 198 360 C 240 380, 260 420, 300 450", "none", "#efe3c5", 7)
for x, y in ((240, 238), (290, 258), (150, 340), (118, 390), (240, 390), (280, 435), (205, 250), (192, 330)):
    p.cirkel(x, y, 13, "#f3c2a8", BRUIN, 3)
p.cirkel(560, 300, 140, "#fbe7da", GRIJS, 6)
p.lijn(300, 260, 425, 270, GRIJS, 3, True)
random.seed(6)
for i in range(30):
    x, y = 560 + random.uniform(-100, 100), 300 + random.uniform(-100, 100)
    if math.hypot(x - 560, y - 300) < 110:
        p.ellips(x, y, 12, 6, PAARS, "none", 0, f'transform="rotate({random.randint(0,180)} {x} {y})"')
p.lijn(660, 400, 740, 480, GRIJS, 16)
p.tekst(560, 480, "in een knolletje", 22, kleur=DONKER)

p = prent("successie", "Vier tekeningen naast elkaar van hetzelfde stuk grond in de tijd: kale grond, dan grassen, dan struiken, dan een bos")
for i in range(4):
    x0 = 20 + i * 195
    p.rect(x0, 80, 180, 300, "#eef6ff", DONKER, 10, 3)
    p.rect(x0, 330, 180, 50, "#c9a27a", "none", 0, 0)
    random.seed(i)
    if i >= 1:
        for k in range(12):
            x = x0 + 10 + k * 14
            p.pad(f"M {x} 330 l -4 -{20+random.randint(0,15)} M {x} 330 l 5 -{18+random.randint(0,15)}", "none", GROEN, 3)
    if i >= 2:
        for k in range(3):
            p.cirkel(x0 + 40 + k * 50, 305, 26, "#7fae5a", GROEN, 2)
    if i == 3:
        for k in range(2):
            boom(p, x0 + 55 + k * 75, 300, 2.3)
    p.tekst(x0 + 90, 420, ["jaar 0", "jaar 2", "jaar 15", "jaar 80"][i], 22, vet=True)
    if i < 3:
        p.pijl(x0 + 182, 230, x0 + 194, 230, DONKER, 3, 10)
p.tekst(400, 50, "Hoe heet deze verandering?", 26, kleur=ROOD, vet=True)
p.tekst(400, 470, "", 10)

p = prent("draagkracht", "Grafiek van een populatie die eerst snel groeit en daarna rond een stippellijn blijft schommelen; de stippellijn heeft een vraagteken")
assen(p, 90, 430, 660, 370, "tijd", "aantal dieren")
p.lijn(90, 160, 740, 160, ROOD, 3, True)
p.tekst(720, 145, "?", 44, "middle", ROOD, True)
p.pad("M 92 420 C 250 415, 300 200, 400 175 C 470 155, 520 150, 560 168 C 600 185, 640 150, 680 155 C 710 160, 730 165, 740 162", "none", GROEN, 6)

# --- levensreddend handelen -----------------------------------------------------
p = prent("aed-toestel", "Een AED-toestel met een groen hartje en een bliksemteken, twee kleefelektroden en een knop")
p.rect(250, 90, 300, 330, "#2f8a4a", DONKER, 30, 4)
p.rect(280, 130, 240, 120, "#ffffff", DONKER, 10, 3)
p.pad("M 400 230 C 330 180, 330 140, 365 140 C 385 140, 400 160, 400 160 C 400 160, 415 140, 435 140 C 470 140, 470 180, 400 230 Z", ROOD, DONKER, 2)
p.veelhoek([(410, 150), (385, 192), (403, 192), (390, 225), (425, 178), (405, 178)], GEEL, DONKER, 2)
p.cirkel(400, 330, 40, ORANJE, DONKER, 4)
p.veelhoek([(405, 305), (385, 335), (400, 335), (392, 356), (418, 325), (403, 325)], "#ffffff", "none", 0)
p.tekst(400, 400, "AED", 32, kleur="#ffffff", vet=True)
for x0 in (100, 640):
    p.rect(x0, 340, 80, 110, "#ffffff", DONKER, 10, 3)
    p.pad(f"M {x0+40} 340 C {x0+40} 300, {x0 + (150 if x0 < 400 else -90)} 300, {x0 + (150 if x0 < 400 else -90)} 330", "none", DONKER, 4)
p.tekst(400, 50, "Wat doet dit toestel?", 28, kleur=ROOD, vet=True)

p = prent("brandwond-kraan", "Een arm onder een kraan met stromend water en een klok erbij met een vraagteken")
p.rect(150, 40, 200, 40, LICHTGRIJS, DONKER, 8, 3)
p.rect(300, 80, 40, 60, LICHTGRIJS, DONKER, 6, 3)
for i, x in enumerate((305, 318, 331)):
    p.lijn(x, 145, x - 6 + i * 6, 290, BLAUW, 4)
p.pad("M 60 320 C 200 300, 420 300, 520 310 L 600 300 L 640 320 L 600 345 L 520 345 C 420 355, 200 360, 60 360 Z", HUID, DONKER, 3)
p.ellips(320, 318, 40, 12, "#e47c6a", ROOD, 2)
p.cirkel(650, 140, 90, "#ffffff", DONKER, 5)
for k in range(12):
    r = math.radians(k * 30)
    p.lijn(650 + 75 * math.cos(r), 140 + 75 * math.sin(r), 650 + 84 * math.cos(r), 140 + 84 * math.sin(r), DONKER, 3)
p.lijn(650, 140, 650, 85, DONKER, 5)
p.lijn(650, 140, 690, 160, DONKER, 4)
p.tekst(650, 290, "hoe lang?", 30, kleur=ROOD, vet=True)

# --- onderzoek ------------------------------------------------------------------
p = prent("proef-licht-plant", "Twee groepen plantjes: de ene onder een felle lamp, de andere onder een zwakke lamp, met een meetlat ernaast")
for x0, fel in ((60, True), (440, False)):
    p.pad(f"M {x0+80} 60 L {x0+220} 60 L {x0+190} 110 L {x0+110} 110 Z", GEEL if fel else "#f3ecc4", DONKER, 3)
    for a in (70, 90, 110):
        r = math.radians(a)
        L = 120 if fel else 50
        p.lijn(x0 + 150 + 30 * math.cos(r), 115 + 30 * math.sin(r), x0 + 150 + (30 + L) * math.cos(r), 115 + (30 + L) * math.sin(r), GEEL, 5 if fel else 2)
    for k in range(3):
        x = x0 + 60 + k * 90
        p.rect(x - 30, 380, 60, 60, BRUIN, DONKER, 4, 3)
        p.lijn(x, 380, x, 300, GROEN, 6)
        p.ellips(x - 18, 310, 18, 8, "#6e9a4c", GROEN, 2)
        p.ellips(x + 18, 320, 18, 8, "#6e9a4c", GROEN, 2)
    p.tekst(x0 + 150, 480, "felle lamp" if fel else "zwakke lamp", 24, vet=True)
p.rect(380, 150, 28, 290, "#fbf0b8", DONKER, 2, 2)
for y in range(160, 440, 20):
    p.lijn(380, y, 392 if y % 40 else 400, y, DONKER, 2)
p.tekst(400, 40, "Wat meet je hier als uitkomst?", 26, kleur=ROOD, vet=True)

p = prent("proef-twee-factoren", "Twee bakken plantjes: de ene staat bij de verwarming met een thermometer op 26 °C, de andere aan het raam op 16 °C; de ene bak krijgt ook meer licht")
for x0, warm in ((60, True), (440, False)):
    p.rect(x0, 300, 300, 80, BRUIN, DONKER, 8, 3)
    for k in range(4):
        x = x0 + 45 + k * 70
        hoog = 120 if warm else 70
        p.lijn(x, 300, x, 300 - hoog, GROEN, 6)
        p.ellips(x - 15, 300 - hoog + 10, 16, 7, "#6e9a4c", GROEN, 2)
        p.ellips(x + 15, 300 - hoog + 20, 16, 7, "#6e9a4c", GROEN, 2)
    p.rect(x0 + 255, 90, 26, 130, "#ffffff", DONKER, 13, 3)
    p.rect(x0 + 262, 150 if warm else 190, 12, 60 if warm else 22, ROOD, "none", 6, 0)
    p.tekst(x0 + 268, 80, "26 °C" if warm else "16 °C", 24, vet=True, kleur=ROOD)
    p.tekst(x0 + 150, 430, "groep 1" if warm else "groep 2", 24, vet=True)
p.cirkel(150, 90, 34, GEEL, ORANJE, 3)
p.tekst(150, 150, "meer licht", 20, kleur=ORANJE)
p.tekst(530, 140, "minder licht", 20, kleur=GRIJS)

p = prent("microscoop", "Een lichtmicroscoop met het oculair bovenaan en de objectieven onderaan de tubus; beide hebben een vraagteken met een getal")
p.pad("M 260 460 L 540 460 L 520 420 L 280 420 Z", DONKER, DONKER, 2)
p.pad("M 470 420 C 520 330, 520 220, 440 150", "none", DONKER, 34)
p.rect(300, 280, 200, 20, GRIJS, DONKER, 4, 3)
p.rect(370, 60, 50, 170, LICHTGRIJS, DONKER, 6, 3, 'transform="rotate(-15 395 145)"')
p.rect(375, 40, 44, 30, "#333", DONKER, 4, 2, 'transform="rotate(-15 397 55)"')
for i, dx in enumerate((-20, 5, 30)):
    p.rect(395 + dx, 225, 14, 40 - i * 6, "#aaa", DONKER, 3, 2)
p.cirkel(400, 380, 18, GEEL, ORANJE, 3)
p.tekst(200, 50, "oculair: 10 x", 26, "middle", BLAUW, True)
p.pijl(260, 60, 365, 60, BLAUW, 3)
p.tekst(170, 250, "objectief: 40 x", 26, "middle", BLAUW, True)
p.pijl(260, 250, 385, 250, BLAUW, 3)
p.tekst(650, 200, "totale", 28, kleur=ROOD, vet=True)
p.tekst(650, 235, "vergroting?", 28, kleur=ROOD, vet=True)

p = prent("grafiek-assen", "Lege grafiek met twee assen en vraagtekens: wat komt op de horizontale en wat op de verticale as")
assen(p, 120, 410, 600, 340, "", "")
p.tekst(420, 470, "? (horizontale as)", 30, kleur=ROOD, vet=True)
p.tekst(60, 230, "?", 44, "middle", ROOD, True)
random.seed(1)
for i in range(7):
    x = 170 + i * 80
    p.cirkel(x, 380 - i * 40 + random.uniform(-15, 15), 9, BLAUW, DONKER, 2)


KOPPELING = [
    (T(HOM, 1), 4, "cel-turgor"),
    (T(HOM, 1), 7, "huidmondje"),
    (T(HOM, 2), 6, "vaatbundel"),
    (T(HOM, 2), 14, "tropie-kiemplant"),
    (T(PRI, 1), 6, "reflexboog"),
    (T(PRI, 1), 8, "kniepeesreflex"),
    (T(PRI, 2), 7, "neuron-dendrieten"),
    (T(PRI, 2), 9, "neuron-ranvier"),
    (T(PRI, 2), 12, "synaps"),
    (T(OOG, 1), 0, "oog-doorsnede"),
    (T(OOG, 1), 2, "oog-vooraanzicht"),
    (T(OOG, 2), 5, "blinde-vlek"),
    (T(OOG, 2), 12, "bijziend"),
    (T(OOR, 1), 4, "oor-middenoor"),
    (T(OOR, 1), 7, "oor-slakkenhuis"),
    (T(OOR, 2), 5, "evenwicht-kanaal"),
    (T(OOR, 2), 11, "wagenziek"),
    (T(SPI, 1), 4, "arm-spierpaar"),
    (T(SPI, 1), 7, "sarcomeer"),
    (T(SPI, 2), 9, "glucose-maaltijd"),
    (T(SPI, 2), 16, "schildklier"),
    (T(VOO, 1), 4, "vrouwelijke-organen"),
    (T(VOO, 1), 12, "navelstreng"),
    (T(VOO, 2), 3, "cyclus-28-dagen"),
    (T(VOO, 2), 9, "hormoon-cyclus"),
    (T(BIO, 1), 10, "ecoduct"),
    (T(BIO, 2), 2, "virus-bacterie"),
    (T(BIO, 2), 8, "gist-deeg"),
    (T(GED, 1), 6, "pavlov-hond"),
    (T(GED, 1), 15, "inprenting"),
    (T(GED, 2), 6, "teek-hond"),
    (T(GED, 2), 17, "twee-vogels-boom"),
    (T(MAT, 1), 8, "plant-dag-nacht"),
    (T(MAT, 1), 18, "waterplant-belletjes"),
    (T(MAT, 2), 4, "voedselweb"),
    (T(MAT, 2), 6, "energiepiramide"),
    (T(KRI, 1), 2, "koolstofkringloop"),
    (T(KRI, 1), 11, "wortelknolletjes"),
    (T(KRI, 2), 3, "draagkracht"),
    (T(KRI, 2), 6, "successie"),
    (T(LEV, 1), 15, "aed-toestel"),
    (T(LEV, 2), 2, "brandwond-kraan"),
    (T(WET, 1), 4, "proef-licht-plant"),
    (T(WET, 1), 16, "proef-twee-factoren"),
    (T(WET, 2), 2, "microscoop"),
    (T(WET, 2), 10, "grafiek-assen"),
]


# --- beelden van Kim (29/11): vervangen de tekening met dezelfde naam ---------------------
# Eigen beelden van Connectopia, gemaakt met AI (bron onder het beeld en in
# ../fotobronnen-biologie-boost.json); originelen in de projectmap beelden-gewone-hoofdstukken/eigen-beelden.
FOTOS = {
    "foto-kniepeesreflex": "Een arts tikt met een reflexhamer net onder de knieschijf en het onderbeen schiet vooruit",
    "foto-reflexboog": "Hand op een hete kookplaat: prikkel, gevoelszenuw naar het ruggenmerg, bewegingszenuw naar de spier; 'Hoe noem je deze korte weg?'",
    "foto-oog-doorsnede": "Doorsnede van het oog zonder namen",
    "foto-oog-vooraanzicht": "Close-up van een oog met iris en pupil",
    "foto-oor-middenoor": "Doorsnede van het oor zonder namen (bewerking naar NIH/NIDCD, Parts of the Ear, publiek domein)",
    "foto-evenwicht-kanaal": "Inwendig oor met een uitvergroot halfcirkelvormig kanaal: vloeistof stroomt langs zintuighaartjes",
    "foto-arm-spierpaar": "Gebogen arm met de spieren aan de voor- en achterkant van de bovenarm",
    "foto-navelstreng": "Ongeboren kind in de baarmoeder, met het koord naar de placenta",
    "foto-ecoduct": "Een natuurbrug met dieren over een autosnelweg",
    "foto-twee-vogels-boom": "Een koolmees in de kruin en een bonte specht op de stam van dezelfde boom",
    "foto-brandwond-kraan": "Een hand onder lauw stromend water aan de kraan",
    "foto-koolstofkringloop": "CO2 in de lucht: een pijl naar een boom, pijlen van een koe en een fabriek naar de lucht",
    "foto-pavlov-hond": "Een hond kwijlt bij het geluid van een belletje, de voerbak is leeg",
    "foto-teek-hond": "Een hond met een teek in de nek, uitvergroot",
}
_VERVANGEN = {n[len("foto-"):] for n in FOTOS}
PRENTEN = [p for p in PRENTEN if p.naam not in _VERVANGEN]
KOPPELING = [(t, nr, "foto-" + n if n in _VERVANGEN else n) for t, nr, n in KOPPELING]
