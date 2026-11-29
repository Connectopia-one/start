"""Beelden bij gewone vragen van wiskunde 🔥 Spark.

Allemaal zelf getekend. Meetkunde en metend rekenen hebben al tekeningen in de
vraag zelf ({{hoek}}, {{maat}} ...), dus die hoofdstukken krijgen hier niets.
Wat gevraagd wordt, staat er als vraagteken op; de uitkomst staat er nooit op.
KOPPELING: (hoofdstuktitel, vraagnummer vanaf 0, beeldnaam).
"""
import math
from teken import (Prent, mens, DONKER, GROEN, LICHTGROEN, BLAUW, LICHTBLAUW,
                   ORANJE, ROOD, GEEL, GRIJS, LICHTGRIJS, BRUIN, ZAND, PAARS)

MAP = "wiskunde-spark"
T = lambda s, n: f"{s} — deel {n}"  # noqa: E731
NEG = "Negatieve getallen en procenten"
GET = "Getallenleer"
PRO = "Probleemoplossend denken"
RED = "Wiskundige redeneringen en uitspraken"
REL = "Relaties en verandering"
DAT = "Data en onzekerheid"
VER = "Verzamelingen"

PRENTEN = []


def prent(naam, wat):
    p = Prent(naam, wat)
    PRENTEN.append(p)
    return p


def vraag(p, x, y, g=48):
    p.tekst(x, y, "?", g, "middle", ROOD, True)


def thermometer(p, x, waarde, onder=-10, boven=10, y0=440, y1=70, label=None):
    """Verticale thermometer; waarde = hoogte van de vloeistof (None = leeg)."""
    stap = (y0 - y1) / (boven - onder)
    p.rect(x - 16, y1 - 20, 32, y0 - y1 + 40, "#ffffff", DONKER, 16, 3)
    p.cirkel(x, y0 + 30, 26, ROOD, DONKER, 3)
    if waarde is not None:
        yw = y0 - (waarde - onder) * stap
        p.rect(x - 8, yw, 16, y0 + 10 - yw, ROOD, ROOD, 0, 0)
    for t in range(onder, boven + 1):
        y = y0 - (t - onder) * stap
        lang = t % 5 == 0
        p.lijn(x + 16, y, x + (36 if lang else 26), y, DONKER, 2)
        if lang:
            p.tekst(x + 44, y + 9, f"{t}", 26, "start", vet=(t == 0))
    if label:
        p.tekst(x, 40, label, 26, vet=True)


def getallenas(p, y, van, tot, x0=60, x1=740, merk=(), labels=None):
    stap = (x1 - x0) / (tot - van)
    p.pijl(x0 - 20, y, x1 + 30, y, DONKER, 4)
    for t in range(van, tot + 1):
        x = x0 + (t - van) * stap
        p.lijn(x, y - 12, x, y + 12, DONKER, 3)
        if labels is None or t in labels:
            p.tekst(x, y + 46, f"{t}", 26, vet=(t == 0))
    for t, kleur in merk:
        p.cirkel(x0 + (t - van) * stap, y, 11, kleur, DONKER, 2)
    return lambda t: x0 + (t - van) * stap


def prijskaart(p, x, y, prijs, korting, b=230):
    p.veelhoek([(x, y), (x + b - 40, y), (x + b, y + 50), (x + b - 40, y + 100), (x, y + 100)], "#fff6d8", DONKER, 3)
    p.cirkel(x + b - 40, y + 50, 9, "#ffffff", DONKER, 2)
    p.tekst(x + 20, y + 62, prijs, 40, "start", vet=True)
    p.cirkel(x + b - 10, y - 10, 46, ROOD, ROOD, 0)
    p.tekst(x + b - 10, y + 2, korting, 30 if len(korting) < 5 else 24, kleur="#ffffff", vet=True)


def gezicht(p, x, y, bril=False, r=22):
    p.cirkel(x, y, r, "#f2c9a5", DONKER, 2)
    if bril:
        p.cirkel(x - 8, y - 3, 7, "#ffffff", DONKER, 3)
        p.cirkel(x + 8, y - 3, 7, "#ffffff", DONKER, 3)
        p.lijn(x - 1, y - 3, x + 1, y - 3, DONKER, 3)
    else:
        p.cirkel(x - 7, y - 3, 3, DONKER, DONKER, 0)
        p.cirkel(x + 7, y - 3, 3, DONKER, DONKER, 0)
    p.pad(f"M{x - 8},{y + 8} Q{x},{y + 14} {x + 8},{y + 8}", dik=2)


def venn(p, links, rechts, kader=None, midden=None, kleur_l=LICHTBLAUW, kleur_r="#f6d6a8", kleur_mid=None):
    if kader:
        p.rect(60, 40, 680, 420, "#ffffff", DONKER, 12, 3)
        p.tekst(80, 80, kader, 26, "start", vet=True)
    p.cirkel(320, 290, 140, kleur_l, BLAUW, 4, 'fill-opacity="0.7"')
    p.cirkel(480, 290, 140, kleur_r, ORANJE, 4, 'fill-opacity="0.7"')
    if kleur_mid:
        p.pad("M400,175.1 A140,140 0 0 1 400,404.9 A140,140 0 0 1 400,175.1 Z", kleur_mid, DONKER, 0)
        p.cirkel(320, 270, 150, "none", BLAUW, 4)
        p.cirkel(480, 270, 150, "none", ORANJE, 4)
    p.tekst(250, 132, links, 28, vet=True, kleur=BLAUW)
    p.tekst(550, 132, rechts, 28, vet=True, kleur=ORANJE)
    if midden:
        p.tekst(400, 302, midden, 34, vet=True)


# ── Negatieve getallen en procenten ───────────────────────────────────────────
p = prent("thermometer-min3", "Een thermometer die −3 °C aanwijst")
thermometer(p, 330, -3, label="'s ochtends")
p.pijl(470, 300, 470, 150, ROOD, 6, 24)
p.tekst(500, 235, "7 graden warmer", 28, "start", ROOD, True)
vraag(p, 560, 140)

p = prent("duiker", "Een duiker op 12 meter onder het wateroppervlak, met een dieptemeter")
p.rect(0, 90, 800, 410, LICHTBLAUW, LICHTBLAUW, 0, 0)
p.lijn(0, 90, 800, 90, BLAUW, 4)
for d in range(0, 17, 2):
    y = 90 + d * 24
    p.lijn(90, y, 120, y, DONKER, 3)
    p.tekst(80, y + 9, f"{-d if d else 0}", 24, "end", vet=(d == 0))
p.lijn(105, 90, 105, 90 + 16 * 24, DONKER, 3)
p.tekst(140, 75, "wateroppervlak", 24, "start", BLAUW)
yd = 90 + 12 * 24
p.ellips(420, yd, 70, 22, "#2b2b2b", DONKER, 2)
p.cirkel(500, yd - 6, 22, "#f2c9a5", DONKER, 2)
p.rect(495, yd - 18, 24, 16, LICHTBLAUW, DONKER, 4, 2)
p.veelhoek([(350, yd - 10), (300, yd - 30), (310, yd + 10)], GEEL, DONKER, 2)
p.lijn(130, yd, 340, yd, DONKER, 2, True)
p.pijl(600, yd, 600, yd - 120, ROOD, 6, 24)
p.tekst(625, yd - 50, "5 m omhoog", 28, "start", ROOD, True)

p = prent("jas-korting", "Een prijskaartje van € 60 met 20 % korting")
p.pad("M200,120 L260,90 L300,110 L340,90 L400,120 L440,240 L390,250 L385,440 L215,440 L210,250 L160,240 Z", "#6c8fb3", DONKER, 3)
p.lijn(300, 110, 300, 440, DONKER, 2)
for y in (180, 250, 320):
    p.cirkel(315, y, 6, "#ffffff", DONKER, 2)
prijskaart(p, 500, 200, "€ 60", "−20 %")
p.tekst(600, 400, "Wat betaal je?", 28, vet=True)

p = prent("klas-brillen", "25 gezichtjes van leerlingen, waarvan er 5 een bril dragen")
bril = {2, 8, 11, 17, 23}
for i in range(25):
    r, c = divmod(i, 5)
    gezicht(p, 220 + c * 90, 70 + r * 88, i in bril, 30)

p = prent("twee-thermometers", "Twee thermometers: −5 °C en 3 °C")
thermometer(p, 230, -5, label="eerst")
thermometer(p, 520, 3, label="later")
p.pijl(300, 260, 450, 200, ROOD, 5, 22)
vraag(p, 380, 200)

p = prent("twee-winkels", "Twee winkels met een jas van € 80: de ene −30 %, de andere € 25 korting")
for x, k in ((60, "−30 %"), (440, "− € 25")):
    p.rect(x, 140, 300, 280, "#fbf6ea", DONKER, 10, 3)
    p.veelhoek([(x - 10, 140), (x + 150, 70), (x + 310, 140)], ORANJE, DONKER, 3)
    p.tekst(x + 150, 125, "WINKEL " + ("A" if x < 200 else "B"), 26, kleur="#ffffff", vet=True)
    prijskaart(p, x + 30, 260, "€ 80", k)

# ── Getallenleer ──────────────────────────────────────────────────────────────
p = prent("breuk-3-4", "Een rond taartje in 4 gelijke stukken, waarvan er 3 gekleurd zijn, met de breuk 3/4")
cx, cy, r = 280, 260, 170
for i in range(4):
    a1, a2 = math.radians(-90 + i * 90), math.radians(-90 + (i + 1) * 90)
    vul = "#e8b04a" if i < 3 else "#ffffff"
    p.pad(f"M{cx},{cy} L{cx + r * math.cos(a1):.1f},{cy + r * math.sin(a1):.1f} A{r},{r} 0 0 1 {cx + r * math.cos(a2):.1f},{cy + r * math.sin(a2):.1f} Z", vul, DONKER, 4)
p.tekst(600, 230, "3", 90, vet=True)
p.lijn(550, 255, 650, 255, DONKER, 6)
p.tekst(600, 345, "4", 90, vet=True)
p.pijl(700, 320, 650, 315, ROOD, 5, 20)
vraag(p, 730, 335, 44)

p = prent("as-min7", "Een getallenas van −8 tot 2 met een bolletje op −7 en een boog tot 0")
x = getallenas(p, 330, -8, 2, merk=[(-7, ROOD), (0, GROEN)])
p.pad(f"M{x(-7)},{310} Q{(x(-7) + x(0)) / 2},{150} {x(0)},{310}", dik=4, rand=ROOD, extra='stroke-dasharray="10 8"')
vraag(p, (x(-7) + x(0)) / 2, 200)
p.tekst(400, 90, "afstand tot 0", 28, vet=True)

p = prent("plan-muur", "Een plan op schaal 1 : 100 met een muur van 3 cm")
p.rect(120, 90, 560, 330, "#ffffff", DONKER, 0, 3)
for i in range(1, 14):
    p.lijn(120 + i * 40, 90, 120 + i * 40, 420, LICHTGRIJS, 1)
for i in range(1, 9):
    p.lijn(120, 90 + i * 40, 680, 90 + i * 40, LICHTGRIJS, 1)
p.rect(240, 170, 120, 16, DONKER, DONKER, 0, 0)
p.lijn(240, 210, 240, 230, ROOD, 3)
p.lijn(360, 210, 360, 230, ROOD, 3)
p.lijn(240, 220, 360, 220, ROOD, 3)
p.tekst(300, 260, "3 cm", 30, kleur=ROOD, vet=True)
p.tekst(660, 400, "schaal 1 : 100", 28, "end", vet=True)
p.rect(400, 300, 160, 16, DONKER, DONKER, 0, 0)
p.rect(400, 186, 16, 130, DONKER, DONKER, 0, 0)

p = prent("broden", "Vier broden met een kassabon van € 6")
for i in range(4):
    bx = 110 + i * 130
    p.ellips(bx, 300, 58, 38, "#c98a3d", BRUIN, 3)
    for k in (-25, 0, 25):
        p.lijn(bx + k - 8, 280, bx + k + 8, 300, "#f3d9a7", 4)
p.rect(620, 150, 140, 200, "#ffffff", DONKER, 4, 3)
p.tekst(690, 200, "4 broden", 24)
p.lijn(640, 220, 740, 220, GRIJS, 2, True)
p.tekst(690, 280, "€ 6", 44, vet=True)
p.tekst(400, 440, "En tien broden?", 30, vet=True, kleur=ROOD)

# ── Probleemoplossend denken ──────────────────────────────────────────────────
p = prent("tuin-hek", "Een rechthoekige tuin van 12 m bij 8 m met een hek errond")
p.rect(180, 100, 440, 290, "#bfe0a0", GROEN, 0, 3)
for i in range(0, 45):
    t = i / 44
    for (x1, y1, x2, y2) in ((180, 100, 620, 100), (180, 390, 620, 390)):
        xx = x1 + (x2 - x1) * t
        p.lijn(xx, y1 - 14, xx, y1 + 14, BRUIN, 3)
for i in range(0, 30):
    t = i / 29
    for xx in (180, 620):
        yy = 100 + 290 * t
        p.lijn(xx - 14, yy, xx + 14, yy, BRUIN, 3)
boom_x = 300
p.cirkel(boom_x, 240, 40, "#6e9a4c", GROEN, 2)
p.tekst(400, 80, "12 m", 30, vet=True)
p.tekst(650, 255, "8 m", 30, "start", vet=True)

p = prent("zwembad-25m", "Een zwembad met banen van 25 meter")
p.rect(80, 120, 640, 260, "#7fc4e8", BLAUW, 6, 4)
for i in range(1, 5):
    y = 120 + i * 52
    for k in range(0, 32):
        p.cirkel(95 + k * 20, y, 5, ROOD if k % 4 == 0 else "#ffffff", DONKER, 1)
mens(p, 300, 180, 0.8)
p.lijn(80, 420, 720, 420, DONKER, 3)
p.lijn(80, 405, 80, 435, DONKER, 3)
p.lijn(720, 405, 720, 435, DONKER, 3)
p.tekst(400, 465, "25 m", 32, vet=True)

p = prent("doos-chocolaatjes", "Een doos chocolaatjes met 6 rijen van 8")
p.rect(110, 60, 580, 400, "#7a4b2f", DONKER, 14, 4)
for r in range(6):
    for c in range(8):
        p.cirkel(170 + c * 66, 110 + r * 62, 24, "#5a3320", "#3a2010", 3)
        p.cirkel(164 + c * 66, 104 + r * 62, 7, "#8a5a3a", "#8a5a3a", 0)

p = prent("truien-broeken", "Drie truien en twee broeken op een rek")
p.lijn(60, 80, 740, 80, GRIJS, 6)
for i, kl in enumerate((ROOD, BLAUW, GEEL)):
    x = 120 + i * 150
    p.pad(f"M{x - 10},80 L{x - 10},100", dik=3)
    p.pad(f"M{x - 60},120 L{x - 25},100 L{x + 5},100 L{x + 40},120 L{x + 60},200 L{x + 35},205 L{x + 30},300 L{x - 50},300 L{x - 55},205 L{x - 80},200 Z", kl, DONKER, 3)
for i, kl in enumerate(("#3d4f6b", "#9b8a6a")):
    x = 560 + i * 120
    p.pad(f"M{x},80 L{x},100", dik=3)
    p.pad(f"M{x - 45},100 L{x + 45},100 L{x + 50},380 L{x + 12},380 L{x},180 L{x - 12},380 L{x - 50},380 Z", kl, DONKER, 3)
p.tekst(400, 450, "Hoeveel combinaties?", 30, vet=True, kleur=ROOD)


def auto(p, x, y, kleur=BLAUW):
    p.pad(f"M{x},{y} L{x},{y - 40} L{x + 30},{y - 40} L{x + 55},{y - 75} L{x + 135},{y - 75} L{x + 165},{y - 40} L{x + 200},{y - 40} L{x + 200},{y} Z", kleur, DONKER, 3)
    for wx in (x + 45, x + 155):
        p.cirkel(wx, y, 22, "#333333", DONKER, 2)


def motor(p, x, y, kleur=ROOD):
    for wx in (x, x + 120):
        p.cirkel(wx, y, 26, "#ffffff", DONKER, 7)
    p.pad(f"M{x},{y} L{x + 40},{y - 45} L{x + 90},{y - 45} L{x + 120},{y} M{x + 40},{y - 45} L{x + 30},{y - 75} M{x + 50},{y - 50} L{x + 95},{y - 60}", dik=6, rand=kleur)


p = prent("auto-motor", "Een auto en een motor op een parking")
p.rect(0, 360, 800, 140, LICHTGRIJS, LICHTGRIJS, 0, 0)
for x in (60, 330, 600):
    p.lijn(x, 380, x, 480, "#ffffff", 6)
auto(p, 90, 420)
motor(p, 410, 420)
p.tekst(400, 80, "samen 20 voertuigen en 70 wielen", 30, vet=True)
p.tekst(400, 130, "Hoeveel motors?", 30, vet=True, kleur=ROOD)

p = prent("palen-tuin", "Een tuin van 20 m met palen om de 4 meter")
p.rect(60, 200, 680, 160, "#bfe0a0", GROEN, 0, 3)
p.rect(54, 150, 12, 100, BRUIN, DONKER, 2, 2)
p.rect(190, 150, 12, 100, BRUIN, DONKER, 2, 2)
p.lijn(60, 270, 196, 270, ROOD, 3)
p.tekst(128, 300, "4 m", 26, kleur=ROOD, vet=True)
p.rect(734, 150, 12, 100, BRUIN, DONKER, 2, 2)
vraag(p, 460, 190)
p.lijn(60, 410, 740, 410, DONKER, 3)
p.lijn(60, 395, 60, 425, DONKER, 3)
p.lijn(740, 395, 740, 425, DONKER, 3)
p.tekst(400, 455, "20 m", 32, vet=True)


def kubus(p, x, y, z, ox=320, oy=380):
    s, dx, dy = 70, 36, 24
    bx, by = ox + x * s + y * dx, oy - z * s - y * dy
    p.veelhoek([(bx, by), (bx + s, by), (bx + s, by - s), (bx, by - s)], "#e8b04a", DONKER, 2)
    p.veelhoek([(bx, by - s), (bx + s, by - s), (bx + s + dx, by - s - dy), (bx + dx, by - s - dy)], "#f4d08a", DONKER, 2)
    p.veelhoek([(bx + s, by), (bx + s + dx, by - dy), (bx + s + dx, by - s - dy), (bx + s, by - s)], "#c98a3d", DONKER, 2)


p = prent("kubus-3x3x3", "Een grote kubus van 3 bij 3 bij 3 kleine kubusjes")
for y in (2, 1, 0):
    for z in range(3):
        for x in range(3):
            kubus(p, x, y, z, 230, 440)

p = prent("drie-vrienden", "Drie vrienden aan een ronde tafel")
p.cirkel(400, 270, 110, "#d9b38c", BRUIN, 4)
for a in (-90, 30, 150):
    r = math.radians(a)
    x, y = 400 + 175 * math.cos(r), 270 + 175 * math.sin(r)
    gezicht(p, x, y, False, 38)
p.tekst(400, 480, "Iedereen geeft iedereen een hand.", 26, vet=True)

# ── Redeneringen ──────────────────────────────────────────────────────────────


def rechte_hoek(p, x, y, dx, dy, k=24):
    p.pad(f"M{x + dx * k},{y} L{x + dx * k},{y + dy * k} L{x},{y + dy * k}", dik=3, rand=ROOD)


p = prent("vierkant-rechte-hoeken", "Een vierkant met in elke hoek het teken van een rechte hoek")
p.rect(260, 110, 280, 280, LICHTBLAUW, DONKER, 0, 4)
rechte_hoek(p, 260, 110, 1, 1)
rechte_hoek(p, 540, 110, -1, 1)
rechte_hoek(p, 260, 390, 1, -1)
rechte_hoek(p, 540, 390, -1, -1)
for (x, y, hor) in ((400, 110, False), (400, 390, False), (260, 250, True), (540, 250, True)):
    if hor:
        p.lijn(x - 12, y, x + 12, y, DONKER, 4)
    else:
        p.lijn(x, y - 12, x, y + 12, DONKER, 4)

p = prent("regen-straat", "Een wolk met regen boven een straat")
p.ellips(400, 120, 170, 60, "#9aa4ad", DONKER, 3)
p.ellips(320, 100, 80, 55, "#9aa4ad", DONKER, 0)
p.ellips(470, 95, 90, 60, "#9aa4ad", DONKER, 0)
for i in range(12):
    x = 260 + i * 25
    p.lijn(x, 190 + (i % 3) * 20, x - 10, 220 + (i % 3) * 20, BLAUW, 4)
p.rect(0, 380, 800, 120, "#6f6f6f", DONKER, 0, 0)
for x in range(20, 800, 120):
    p.rect(x, 435, 70, 10, "#ffffff", "#ffffff", 0, 0)
p.tekst(400, 330, "Als het regent, is de straat nat.", 30, vet=True)

# ── Relaties en verandering ───────────────────────────────────────────────────
p = prent("assenstelsel-3-5", "Een assenstelsel met het punt (3, 5)")
ox, oy, s = 220, 440, 55
for i in range(0, 8):
    p.lijn(ox + i * s, oy, ox + i * s, oy - 7 * s, LICHTGRIJS, 2)
    p.lijn(ox, oy - i * s, ox + 7 * s, oy - i * s, LICHTGRIJS, 2)
p.pijl(ox, oy, ox + 7.6 * s, oy, DONKER, 4)
p.pijl(ox, oy, ox, oy - 7.6 * s, DONKER, 4)
for i in range(1, 7):
    p.tekst(ox + i * s, oy + 32, f"{i}", 22)
    p.tekst(ox - 14, oy - i * s + 8, f"{i}", 22, "end")
p.tekst(ox - 14, oy + 30, "0", 22, "end")
p.cirkel(ox + 3 * s, oy - 5 * s, 11, ROOD, DONKER, 2)
p.tekst(ox + 3 * s + 20, oy - 5 * s - 14, "(3, 5)", 30, "start", ROOD, True)
p.lijn(ox + 3 * s, oy, ox + 3 * s, oy - 5 * s, ROOD, 2, True)
p.lijn(ox, oy - 5 * s, ox + 3 * s, oy - 5 * s, ROOD, 2, True)

p = prent("tabel-x-y", "Een tabel met x = 2, 4, 5 en y = 6, 12, 15")
xs, ys = ("x", "2", "4", "5"), ("y", "6", "12", "15")
for i in range(4):
    for j, rij in enumerate((xs, ys)):
        p.rect(140 + i * 130, 150 + j * 100, 130, 100, LICHTBLAUW if i == 0 else "#ffffff", DONKER, 0, 3)
        p.tekst(205 + i * 130, 215 + j * 100, rij[i], 40, vet=(i == 0), schuin=(i == 0))
p.tekst(400, 420, "y = … ?", 36, vet=True, kleur=ROOD)


def lucifer(p, x1, y1, x2, y2):
    p.lijn(x1, y1, x2, y2, "#e2c08d", 10)
    p.cirkel(x2, y2, 8, ROOD, ROOD, 0)


p = prent("lucifers-vierkantjes", "Lucifers in vierkantjes: 1, 2 en 3 vierkantjes op een rij")
s = 95
for n, (x0, y0) in enumerate(((40, 110), (210, 110), (460, 110)), start=1):
    for k in range(n + 1):
        lucifer(p, x0 + k * s, y0 + s, x0 + k * s, y0 + 4)
    for k in range(n):
        lucifer(p, x0 + k * s + 4, y0, x0 + (k + 1) * s - 4, y0)
        lucifer(p, x0 + k * s + 4, y0 + s, x0 + (k + 1) * s - 4, y0 + s)
    p.tekst(x0 + n * s / 2, y0 + 150, f"{n} vierkant" + ("je" if n == 1 else "jes"), 26, vet=True)
    p.tekst(x0 + n * s / 2, y0 + 190, f"{3 * n + 1} lucifers", 26)
p.tekst(400, 440, "n vierkantjes: hoeveel lucifers?", 30, vet=True, kleur=ROOD)

p = prent("taxi", "Een taxi met een bordje: € 3 instappen, € 2 per km")
p.rect(0, 380, 800, 120, LICHTGRIJS, LICHTGRIJS, 0, 0)
auto(p, 120, 400, GEEL)
p.rect(190, 300, 60, 22, DONKER, DONKER, 4, 0)
p.tekst(220, 317, "TAXI", 18, kleur=GEEL, vet=True)
p.rect(440, 110, 300, 200, "#ffffff", DONKER, 10, 3)
p.tekst(590, 165, "instappen: € 3", 30, vet=True)
p.tekst(590, 215, "per km: € 2", 30, vet=True)
p.tekst(590, 275, "Je betaalt € 19.", 26, kleur=ROOD, vet=True)

# ── Data en onzekerheid ───────────────────────────────────────────────────────


def staven(p, waarden, namen, x0=120, y0=420, h=300, maxw=None, as_start=0, kleur=BLAUW, ticks=None):
    maxw = maxw or max(waarden)
    b = (640 / len(waarden))
    p.pijl(x0, y0, x0 + 660, y0, DONKER, 3)
    p.pijl(x0, y0, x0, y0 - h - 30, DONKER, 3)
    for t in (ticks or []):
        y = y0 - (t - as_start) / (maxw - as_start) * h
        p.lijn(x0 - 8, y, x0 + 660, y, LICHTGRIJS, 1)
        p.tekst(x0 - 14, y + 8, f"{t}", 22, "end")
    for i, (w, n) in enumerate(zip(waarden, namen)):
        hh = (w - as_start) / (maxw - as_start) * h
        p.rect(x0 + 30 + i * b, y0 - hh, b - 60, hh, kleur, DONKER, 0, 2)
        p.tekst(x0 + i * b + b / 2, y0 + 34, n, 24)


p = prent("staafdiagram-vervoer", "Een staafdiagram: hoe komen de leerlingen naar school")
staven(p, [10, 7, 5, 3], ["fiets", "te voet", "bus", "auto"], maxw=12, ticks=[0, 2, 4, 6, 8, 10, 12])
p.tekst(430, 60, "Hoe kom je naar school?", 28, vet=True)

p = prent("klas-fiets", "25 leerlingen, 10 komen met de fiets")
for i in range(25):
    r, c = divmod(i, 5)
    x, y = 120 + c * 95, 70 + r * 85
    gezicht(p, x, y, False, 28)
    if i < 10:
        p.cirkel(x, y, 33, "none", GROEN, 6)
p.cirkel(600, 140, 20, "none", GROEN, 6)
p.tekst(632, 148, "= met de fiets", 24, "start", GROEN, True)
p.tekst(400, 490, "Hoeveel procent komt met de fiets?", 26, vet=True, kleur=ROOD)

p = prent("staafdiagram-vanaf-90", "Een staafdiagram waarvan de verticale as begint bij 90")
staven(p, [92, 95, 98], ["klas A", "klas B", "klas C"], maxw=100, as_start=90, ticks=[90, 92, 94, 96, 98, 100])

p = prent("lijndiagram-temperatuur", "Een lijndiagram van de temperatuur per uur")
ox, oy = 110, 420
uren = list(range(10, 19))
temp = [12, 13, 14, 15, 16, 22, 23, 22, 20]
p.pijl(ox, oy, ox + 650, oy, DONKER, 3)
p.pijl(ox, oy, ox, 50, DONKER, 3)
for t in (10, 15, 20, 25):
    y = oy - (t - 10) * 22
    p.lijn(ox, y, ox + 640, y, LICHTGRIJS, 1)
    p.tekst(ox - 12, y + 8, f"{t}°", 22, "end")
pts = []
for i, (u, t) in enumerate(zip(uren, temp)):
    x, y = ox + 30 + i * 75, oy - (t - 10) * 22
    pts.append(f"{x},{y}")
    p.tekst(x, oy + 32, f"{u} u", 20)
p.svg(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{ROOD}" stroke-width="5" stroke-linejoin="round"/>')
for pt in pts:
    x, y = map(float, pt.split(","))
    p.cirkel(x, y, 6, ROOD, ROOD, 0)

# ── Verzamelingen ─────────────────────────────────────────────────────────────
p = prent("venn-voetbal-zwemmen", "Een venndiagram met voetbal en zwemmen, 3 leerlingen doen allebei")
venn(p, "voetbal (12)", "zwemmen (8)", midden="3")
p.tekst(400, 480, "Hoeveel doen er minstens één?", 26, vet=True, kleur=ROOD)

p = prent("venn-punt-midden", "Een venndiagram met een stip in het overlappende deel")
venn(p, "A", "B")
p.cirkel(400, 270, 14, ROOD, DONKER, 2)

p = prent("venn-frans-duits", "Een venndiagram in een kader van 30 leerlingen: Frans en Duits")
venn(p, "Frans (18)", "Duits (14)", kader="30 leerlingen", midden="5")
p.tekst(680, 440, "?", 44, "end", ROOD, True)

p = prent("venn-a-zonder-b", "Een venndiagram waarin de linkercirkel gekleurd is, behalve het overlappende deel")
p.cirkel(320, 290, 140, LICHTBLAUW, BLAUW, 4)
p.pad("M400,175.1 A140,140 0 0 1 400,404.9 A140,140 0 0 1 400,175.1 Z", "#ffffff", DONKER, 0)
p.cirkel(320, 290, 140, "none", BLAUW, 4)
p.cirkel(480, 290, 140, "none", ORANJE, 4)
p.tekst(250, 132, "A", 34, vet=True, kleur=BLAUW)
p.tekst(550, 132, "B", 34, vet=True, kleur=ORANJE)


KOPPELING = [
    (T(NEG, 1), 0, "thermometer-min3"),
    (T(NEG, 1), 10, "duiker"),
    (T(NEG, 1), 15, "jas-korting"),
    (T(NEG, 1), 16, "klas-brillen"),
    (T(NEG, 2), 7, "twee-thermometers"),
    (T(NEG, 2), 19, "twee-winkels"),
    (T(GET, 1), 3, "breuk-3-4"),
    (T(GET, 1), 10, "as-min7"),
    (T(GET, 2), 14, "plan-muur"),
    (T(GET, 2), 15, "broden"),
    (T(PRO, 1), 3, "tuin-hek"),
    (T(PRO, 1), 11, "zwembad-25m"),
    (T(PRO, 1), 13, "doos-chocolaatjes"),
    (T(PRO, 1), 18, "truien-broeken"),
    (T(PRO, 2), 2, "auto-motor"),
    (T(PRO, 2), 5, "drie-vrienden"),
    (T(PRO, 2), 9, "palen-tuin"),
    (T(PRO, 2), 15, "kubus-3x3x3"),
    (T(RED, 1), 7, "vierkant-rechte-hoeken"),
    (T(RED, 1), 12, "regen-straat"),
    (T(REL, 1), 0, "assenstelsel-3-5"),
    (T(REL, 1), 16, "tabel-x-y"),
    (T(REL, 2), 11, "taxi"),
    (T(REL, 2), 15, "lucifers-vierkantjes"),
    (T(DAT, 1), 11, "klas-fiets"),
    (T(DAT, 1), 17, "staafdiagram-vervoer"),
    (T(DAT, 2), 7, "staafdiagram-vanaf-90"),
    (T(DAT, 2), 19, "lijndiagram-temperatuur"),
    (T(VER, 1), 18, "venn-punt-midden"),
    (T(VER, 1), 19, "venn-voetbal-zwemmen"),
    (T(VER, 2), 14, "venn-a-zonder-b"),
    (T(VER, 2), 15, "venn-frans-duits"),
]
