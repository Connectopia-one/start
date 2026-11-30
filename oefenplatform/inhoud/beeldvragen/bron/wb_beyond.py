"""Beelden bij gewone vragen van wiskunde basis 🌌 Beyond doorstroom.

Zelf getekend. Het beeld toont de situatie uit de vraag; de uitkomst staat
er nooit op (een rood vraagteken staat waar het antwoord zou komen).
Drie beelden komen van wiskunde gevorderd Beyond (zelfde situatie).
"""
import math
from teken import (Prent, mens, DONKER, GROEN, LICHTGROEN, BLAUW, LICHTBLAUW,
                   ORANJE, ROOD, GEEL, GRIJS, LICHTGRIJS, BRUIN, ZAND, PAARS)
from zoek import koppelaar

MAP = "wiskunde-basis-beyond"
PRENTEN = []
KOPPELING = []
kv = koppelaar("beyond/wiskunde-basis.json", KOPPELING)


def prent(naam, wat):
    p = Prent(naam, wat)
    PRENTEN.append(p)
    return p


def vraag(p, x, y, g=48):
    p.tekst(x, y, "?", g, "middle", ROOD, True)


# --- hergebruik ---------------------------------------------------------------
kv("Een krant vraagt lezers online te stemmen", "wiskunde-beyond/online-stemming")
kv("Een kaart uit een spel van \\(52\\) kaarten", "wiskunde-beyond/kaartspel-52")
kv("Je gooit twee keer met een munt. Wat is de kans op precies", "wiskunde-beyond/twee-munten")

# --- machten -------------------------------------------------------------------
p = prent("kubus-343", "Een kubus met inhoud 343 kubieke centimeter; de lengte van een ribbe is een vraagteken")
p.veelhoek([(250, 180), (470, 180), (470, 400), (250, 400)], LICHTBLAUW, DONKER, 4)
p.veelhoek([(250, 180), (330, 110), (550, 110), (470, 180)], "#d6e6f5", DONKER, 4)
p.veelhoek([(470, 180), (550, 110), (550, 330), (470, 400)], "#9fbfdc", DONKER, 4)
p.tekst(360, 300, "343 cm³", 40, vet=True)
p.lijn(250, 430, 470, 430, ROOD, 4)
vraag(p, 360, 480, 44)
kv("Een kubus heeft een inhoud van \\(343", "kubus-343")

# --- functies in situaties ----------------------------------------------------
p = prent("taxi-4-plus-2", "Een taxi met een bordje: instap 4 euro, per kilometer 2 euro")
p.rect(0, 380, 800, 120, "#9e9e9e", "none", 0, 0)
p.rect(170, 250, 420, 110, GEEL, DONKER, 24, 4)
p.pad("M250,250 L300,180 L470,180 L520,250 Z", "#fff3c4", DONKER, 4)
p.rect(330, 150, 100, 32, DONKER, DONKER, 6, 2)
p.tekst(380, 174, "TAXI", 22, vet=True, kleur=GEEL)
p.cirkel(260, 365, 36, DONKER, DONKER, 1)
p.cirkel(500, 365, 36, DONKER, DONKER, 1)
p.rect(600, 40, 180, 110, "#ffffff", DONKER, 10, 3)
p.tekst(690, 85, "instap: 4 €", 24, vet=True)
p.tekst(690, 125, "per km: 2 €", 24, vet=True)
p.tekst(120, 90, "prijs voor k km:", 26, vet=True)
vraag(p, 120, 150, 50)
kv("Een taxi rekent \\(4\\) euro instap", "taxi-4-plus-2")

p = prent("weide-40m-draad", "Een rechthoekige weide afgezet met 40 meter draad; de breedte heet x")
p.rect(0, 0, 800, 500, "#eef6e4", "none", 0, 0)
p.rect(170, 110, 460, 260, "#cfe5b4", BRUIN, 0, 6)
for x in range(170, 640, 46):
    p.rect(x - 4, 100, 8, 22, BRUIN, BRUIN, 1, 1)
    p.rect(x - 4, 360, 8, 22, BRUIN, BRUIN, 1, 1)
p.tekst(140, 250, "x", 40, vet=True, kleur=ROOD)
p.tekst(400, 440, "40 m draad in totaal", 30, vet=True)
p.ellips(400, 230, 40, 24, "#ffffff", DONKER, 3)
p.cirkel(445, 215, 14, "#ffffff", DONKER, 3)
kv("Een boer zet met \\(40\\) m draad", "weide-40m-draad")

p = prent("brug-steen-45", "Een steen valt van een brug 45 meter naar beneden in het water")
p.rect(0, 420, 800, 80, LICHTBLAUW, "none", 0, 0)
p.rect(60, 80, 380, 34, LICHTGRIJS, DONKER, 0, 4)
for x in (100, 400):
    p.rect(x - 18, 114, 36, 306, LICHTGRIJS, DONKER, 0, 4)
p.cirkel(470, 100, 14, GRIJS, DONKER, 3)
for y in (160, 230, 300, 370):
    p.cirkel(470, y, 6, LICHTGRIJS, "none", 0)
p.pijl(520, 100, 520, 420, ROOD, 4)
p.pijl(520, 420, 520, 100, ROOD, 4)
p.tekst(545, 270, "45 m", 34, "start", ROOD, True)
p.tekst(680, 120, "hoeveel", 26, vet=True)
p.tekst(680, 155, "seconden?", 26, vet=True)
kv("Een steen valt van een brug", "brug-steen-45")

p = prent("tuin-met-pad", "Een vierkant tuintje met zijde x, met rondom een pad van 1 meter breed")
p.rect(200, 40, 400, 400, ZAND, BRUIN, 0, 4)
p.rect(270, 110, 260, 260, "#a8c98a", GROEN, 0, 4)
p.tekst(400, 250, "tuin", 34, vet=True)
p.tekst(400, 395, "x", 36, vet=True, kleur=ROOD)
p.tekst(235, 250, "1 m", 24, vet=True)
p.tekst(400, 85, "1 m", 24, vet=True)
p.tekst(700, 230, "samen:", 26, vet=True)
p.tekst(700, 270, "49 m²", 30, vet=True)
kv("Een vierkant tuintje krijgt rondom een pad", "tuin-met-pad")

p = prent("auto-min-15", "Een auto met een prijskaartje; elk jaar gaat er 15 procent van de waarde af")
p.rect(120, 260, 380, 100, BLAUW, DONKER, 24, 4)
p.pad("M190,260 L240,190 L390,190 L440,260 Z", LICHTBLAUW, DONKER, 4)
p.cirkel(200, 365, 34, DONKER, DONKER, 1)
p.cirkel(420, 365, 34, DONKER, DONKER, 1)
p.rect(560, 120, 200, 90, "#ffffff", DONKER, 10, 3)
p.tekst(660, 178, "− 15 % per jaar", 24, vet=True, kleur=ROOD)
p.tekst(660, 280, "groeifactor:", 26, vet=True)
vraag(p, 660, 340, 54)
kv("Een auto verliest elk jaar \\(15", "auto-min-15")

# --- sinus ---------------------------------------------------------------------
p = prent("reuzenrad-40-22", "Een reuzenrad met een diameter van 40 meter; de as staat op 22 meter hoogte")
p.lijn(0, 470, 800, 470, DONKER, 4)
p.cirkel(360, 250, 200, "none", DONKER, 5)
for i in range(8):
    a = math.radians(i * 45)
    x, y = 360 + 200 * math.cos(a), 250 + 200 * math.sin(a)
    p.lijn(360, 250, x, y, GRIJS, 3)
    p.rect(x - 16, y - 2, 32, 26, ORANJE, DONKER, 4, 2)
p.lijn(360, 250, 280, 470, DONKER, 6)
p.lijn(360, 250, 440, 470, DONKER, 6)
p.cirkel(360, 250, 12, DONKER, DONKER, 1)
p.pijl(620, 470, 620, 250, ROOD, 4)
p.tekst(640, 370, "22 m", 30, "start", ROOD, True)
p.pijl(110, 50, 110, 450, BLAUW, 4)
p.pijl(110, 450, 110, 50, BLAUW, 4)
p.tekst(95, 255, "40 m", 28, "end", BLAUW, True)
p.tekst(700, 80, "1 toer:", 26, vet=True)
p.tekst(700, 115, "10 min", 26, vet=True)
kv("Een reuzenrad heeft een diameter van \\(40\\) m", "reuzenrad-40-22")

p = prent("haven-getij", "Een kademuur met een peilschaal: hoogwater op 5 meter, laagwater op 1 meter")
p.rect(80, 40, 180, 440, LICHTGRIJS, DONKER, 0, 4)
p.rect(260, 260, 540, 220, LICHTBLAUW, "none", 0, 0)
for m in range(0, 7):
    y = 460 - m * 66
    p.lijn(260, y, 300, y, DONKER, 3)
    p.tekst(315, y + 9, f"{m} m", 22, "start")
p.lijn(260, 130, 780, 130, BLAUW, 4, True)
p.tekst(620, 120, "hoogst: 5 m", 26, vet=True, kleur=BLAUW)
p.lijn(260, 394, 780, 394, BLAUW, 4, True)
p.tekst(620, 430, "laagst: 1 m", 26, vet=True, kleur=BLAUW)
p.tekst(560, 70, "periode: 12 uur", 28, vet=True)
kv("Het water in een haven staat op zijn hoogst", "haven-getij")

# --- vergelijkingen grafisch --------------------------------------------------
p = prent("gsm-abonnement-a-b", "Twee gsm-abonnementen: A kost 10 euro plus 5 cent per minuut, B kost 4 euro plus 10 cent per minuut")
for x, t, a, b, kl in ((90, "A", "10 €", "+ 0,05 €/min", "#d6e6f5"), (450, "B", "4 €", "+ 0,10 €/min", "#f6e3b4")):
    p.rect(x, 60, 260, 300, kl, DONKER, 24, 4)
    p.tekst(x + 130, 130, f"abonnement {t}", 28, vet=True)
    p.tekst(x + 130, 210, a, 40, vet=True)
    p.tekst(x + 130, 265, b, 28, vet=True)
p.tekst(400, 440, "evenveel bij hoeveel minuten?", 30, vet=True)
kv("Twee gsm-abonnementen: A kost", "gsm-abonnement-a-b")

p = prent("doos-karton-20", "Een vierkant karton van 20 bij 20 cm; in elke hoek wordt een vierkantje met zijde x weggeknipt")
p.rect(200, 50, 400, 400, ZAND, BRUIN, 0, 4)
for x, y in ((200, 50), (520, 50), (200, 370), (520, 370)):
    p.rect(x, y, 80, 80, "#ffffff", ROOD, 0, 3, 'stroke-dasharray="8 6"')
    p.tekst(x + 40, y + 52, "x", 30, vet=True, kleur=ROOD)
p.lijn(280, 130, 520, 130, BRUIN, 2, True)
p.lijn(280, 370, 520, 370, BRUIN, 2, True)
p.lijn(280, 130, 280, 370, BRUIN, 2, True)
p.lijn(520, 130, 520, 370, BRUIN, 2, True)
p.tekst(400, 490, "20 cm", 28, vet=True)
p.tekst(660, 260, "20 cm", 28, "start", DONKER, True)
kv("Een doos zonder deksel uit een karton", "doos-karton-20")

p = prent("vijver-algen", "Een vijver van 60 vierkante meter met een groene vlek algen die elke dag groter wordt")
p.ellips(400, 260, 330, 190, LICHTBLAUW, BLAUW, 5)
p.ellips(300, 230, 80, 50, "#7fb069", GROEN, 3)
p.ellips(330, 270, 50, 30, "#7fb069", "none", 0)
p.tekst(560, 300, "vijver: 60 m²", 32, vet=True, kleur=BLAUW)
p.tekst(300, 140, "algen: 5 m²", 26, vet=True, kleur=GROEN)
p.tekst(400, 490, "+ 20 % per dag", 28, vet=True)
kv("Een vijver raakt vol algen", "vijver-algen")

# --- rijen ---------------------------------------------------------------------
p = prent("zaal-stoelen-rijen", "Een zaal met rijen stoelen: 15 stoelen op de eerste rij, telkens 2 meer op de volgende rij")
p.rect(250, 20, 300, 40, BRUIN, DONKER, 6, 3)
p.tekst(400, 50, "podium", 24, vet=True, kleur="#ffffff")
for r, n in enumerate((15, 17, 19)):
    y = 110 + r * 70
    for i in range(n):
        x = 420 + (i - (n - 1) / 2) * 34
        p.rect(x - 13, y, 26, 26, ROOD, DONKER, 5, 2)
    p.tekst(10, y + 22, f"rij {r + 1}", 20, "start", vet=True)
p.tekst(400, 360, "⋮", 40, vet=True)
p.tekst(10, 440, "rij 12", 20, "start", vet=True)
vraag(p, 400, 450, 50)
kv("Een zaal heeft \\(15\\) stoelen op de eerste rij", "zaal-stoelen-rijen")

p = prent("bal-bots-75", "Een bal valt van 4 meter en botst telkens terug tot 75 procent van de vorige hoogte")
p.lijn(40, 450, 780, 450, DONKER, 4)
p.pijl(70, 450, 70, 60, DONKER, 3)
p.tekst(60, 80, "4 m", 26, "end", vet=True)
p.lijn(70, 80, 130, 80, GRIJS, 2, True)
h = 370
x = 130
p.cirkel(x, 450 - h, 14, ORANJE, DONKER, 2)
for i in range(3):
    nh = h * 0.75
    p.pad(f"M{x},{450 - h} Q{x + 20},450 {x + 40},450", "none", GRIJS, 3, 'stroke-dasharray="6 6"')
    p.pad(f"M{x + 40},450 Q{x + 90},{450 - nh * 2 + 40} {x + 140},{450 - nh}", "none", GRIJS, 3, 'stroke-dasharray="6 6"')
    x += 140
    h = nh
    p.tekst(x - 70, 490, f"bots {i + 1}", 22, vet=True)
p.cirkel(x, 450 - h, 14, ORANJE, DONKER, 2)
vraag(p, x + 60, 450 - h, 48)
p.tekst(560, 70, "telkens 75 %", 28, vet=True)
kv("Een bal valt van \\(4\\) m hoogte", "bal-bots-75")

# --- kans ----------------------------------------------------------------------
p = prent("vaas-5-3-2", "Een vaas met 5 rode, 3 blauwe en 2 groene knikkers")
p.pad("M260,90 L540,90 L520,140 Q620,260 560,430 L240,430 Q180,260 280,140 Z", "#eef3f8", DONKER, 4)
kn = [ROOD] * 5 + [BLAUW] * 3 + [GROEN] * 2
pos = [(300, 390), (360, 400), (420, 395), (480, 390), (330, 340), (390, 345), (450, 340), (510, 350), (360, 290), (430, 290)]
import random
r = random.Random(4)
r.shuffle(kn)
for (x, y), k in zip(pos, kn):
    p.cirkel(x, y, 26, k, DONKER, 2)
p.tekst(680, 200, "blauw:", 28, vet=True, kleur=BLAUW)
vraag(p, 680, 270, 56)
kv("Een vaas bevat \\(5\\) rode", "vaas-5-3-2")

# --- normale verdeling ---------------------------------------------------------
p = prent("deur-201", "Een deur van 201 centimeter hoog, met een rij mannen van verschillende lengte ernaast")
p.lijn(0, 460, 800, 460, DONKER, 4)
p.rect(80, 60, 160, 400, "#c8a27a", BRUIN, 4, 5)
p.cirkel(215, 270, 8, GEEL, DONKER, 2)
p.pijl(50, 460, 50, 60, ROOD, 4)
p.pijl(50, 60, 50, 460, ROOD, 4)
p.tekst(150, 40, "201 cm", 30, vet=True, kleur=ROOD)
for i, cm in enumerate((172, 185, 178, 194, 168)):
    x, top = 330 + i * 95, 460 - cm * 2
    kl = GRIJS if i % 2 else DONKER
    p.cirkel(x, top + 22, 20, kl, kl, 1)
    p.lijn(x, top + 42, x, 460 - cm * 0.95, kl, 14)
    p.lijn(x, 460 - cm * 0.95, x - 14, 458, kl, 10)
    p.lijn(x, 460 - cm * 0.95, x + 14, 458, kl, 10)
    p.lijn(x - 26, top + 70, x + 26, top + 70, kl, 10)
p.tekst(560, 40, "lengte mannen: N(180, 7)", 26, vet=True)
kv("De lengte van volwassen mannen is", "deur-201")
