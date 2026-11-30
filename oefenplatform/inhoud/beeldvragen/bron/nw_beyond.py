"""Beelden bij gewone vragen van natuurwetenschappen 🌌 Beyond doorstroom.

Zelf getekend. Waar de situatie dezelfde is als bij biologie, chemie of
fysica Beyond, hergebruiken we dat beeld. Het beeld verklapt nooit het antwoord.
"""
import math
from teken import (Prent, mens, DONKER, GROEN, LICHTGROEN, BLAUW, LICHTBLAUW,
                   ORANJE, ROOD, GEEL, GRIJS, LICHTGRIJS, BRUIN, ZAND, PAARS)
from zoek import koppelaar

MAP = "natuurwetenschappen-beyond"
PRENTEN = []
KOPPELING = []
kv = koppelaar("beyond/natuurwetenschappen.json", KOPPELING)


def prent(naam, wat):
    p = Prent(naam, wat)
    PRENTEN.append(p)
    return p


def vraag(p, x, y, g=48):
    p.tekst(x, y, "?", g, "middle", ROOD, True)


# --- hergebruik ----------------------------------------------------------------
kv("Een plantencel ligt in zuiver water", "biologie-beyond/cel-in-zuiver-water")
kv("Wat is de functie van de huidmondjes op een blad", "biologie-boost/huidmondje")
kv("Een man met bloedgroep O en een vrouw met bloedgroep AB", "biologie-beyond/ouders-ab-o")
kv("In een stamboom hebben twee ouders zonder het kenmerk", "biologie-beyond/stamboom-gezonde-ouders")
kv("Een gasevenwicht heeft links \\(3\\) mol gas", "chemie-beyond/spuit-gas-indrukken")
kv("In een evenwicht met een bruin gas en een kleurloos gas", "chemie-beyond/evenwicht-koud-warm")
kv("Drie ladingen liggen op een rij", "fysica-beyond/drie-ladingen-lijn")
kv("Je duwt een magneet sneller in dezelfde spoel", "fysica-beyond/magneet-in-spoel")
kv("Je wil onderzoeken of plantengroei van de hoeveelheid licht", "biologie-beyond/plant-zon-schaduw")

# --- nieuw ---------------------------------------------------------------------
p = prent("gist-suikerwater", "Een erlenmeyer met gist in suikerwater; er borrelen belletjes op en een slang leidt het gas naar een tweede buis")
p.pad("M200,120 L200,200 L110,420 L390,420 L300,200 L300,120 Z", "#fbeec9", DONKER, 4)
p.pad("M140,350 L360,350 L390,420 L110,420 Z", "#f3d98b", "none", 0)
for x, y in ((180, 380), (230, 330), (260, 390), (300, 300), (250, 260), (210, 230), (320, 370)):
    p.cirkel(x, y, 9, "#ffffff", DONKER, 2)
p.rect(190, 100, 120, 24, GRIJS, DONKER, 4, 3)
p.pad("M250,100 L250,60 L560,60 L560,240", "none", DONKER, 6)
p.rect(510, 220, 100, 220, LICHTBLAUW, DONKER, 10, 4)
p.tekst(250, 470, "gist + suikerwater", 26, vet=True)
p.tekst(660, 160, "welk gas?", 26, vet=True)
vraag(p, 660, 220, 50)
kv("Een gistcultuur in suikerwater", "gist-suikerwater")

p = prent("kalk-brokjes-poeder", "Twee bekers met evenveel zuur: in de ene gaan brokjes kalk, in de andere dezelfde hoeveelheid kalkpoeder")
for x, t in ((130, "brokjes"), (480, "poeder")):
    p.pad(f"M{x},140 L{x},420 Q{x},440 {x + 20},440 L{x + 170},440 Q{x + 190},440 {x + 190},420 L{x + 190},140", "#eaf4fb", DONKER, 4)
    p.rect(x + 3, 250, 184, 187, LICHTBLAUW, "none", 0, 0)
    p.tekst(x + 95, 490, t, 28, vet=True)
for dx, dy in ((40, 410), (90, 400), (140, 412), (70, 380)):
    p.rect(130 + dx - 14, dy - 14, 28, 26, "#efefef", GRIJS, 4, 3)
for i in range(40):
    p.cirkel(500 + (i * 37) % 150, 420 - (i * 13) % 26, 3, "#efefef", GRIJS, 1)
p.tekst(400, 80, "zelfde massa kalk, zelfde zuur", 28, vet=True)
kv("Je laat eenzelfde hoeveelheid kalk reageren met zuur", "kalk-brokjes-poeder")

p = prent("ballon-muur", "Een ballon die in iemands haar gewreven werd, blijft aan een muur hangen")
p.rect(560, 0, 240, 500, "#efe9da", DONKER, 0, 4)
p.ellips(470, 210, 85, 105, ROOD, DONKER, 4)
p.pad("M470,315 L460,330 L480,330 Z", ROOD, DONKER, 2)
p.pad("M470,330 Q440,400 480,460", "none", DONKER, 3)
p.cirkel(170, 230, 70, "#f3d3b5", DONKER, 4)
p.pad("M100,210 Q100,130 170,130 Q240,130 240,210 Q260,140 230,110 Q200,70 160,90 Q110,70 95,130 Q80,160 100,210", "#6b4423", DONKER, 3)
p.lijn(170, 300, 170, 420, DONKER, 8)
p.tekst(330, 460, "eerst in het haar gewreven", 24, vet=True)
p.tekst(680, 250, "muur", 26, vet=True, kleur=GRIJS)
kv("Je wrijft een ballon in je haar", "ballon-muur")

p = prent("magneet-gebroken", "Een staafmagneet met N en Z wordt in twee gebroken; de nieuwe uiteinden zijn een vraagteken")
p.rect(150, 70, 250, 80, ROOD, DONKER, 4, 4)
p.rect(400, 70, 250, 80, BLAUW, DONKER, 4, 4)
p.tekst(200, 125, "N", 40, vet=True, kleur="#ffffff")
p.tekst(600, 125, "Z", 40, vet=True, kleur="#ffffff")
p.pijl(400, 180, 400, 250, DONKER, 4)
p.rect(80, 290, 250, 80, ROOD, DONKER, 4, 4)
p.pad("M330,290 L345,310 L325,330 L345,350 L330,370", "none", DONKER, 3)
p.rect(470, 290, 250, 80, BLAUW, DONKER, 4, 4)
p.pad("M470,290 L455,310 L475,330 L455,350 L470,370", "none", DONKER, 3)
p.tekst(130, 345, "N", 40, vet=True, kleur="#ffffff")
p.tekst(670, 345, "Z", 40, vet=True, kleur="#ffffff")
p.tekst(290, 348, "?", 44, "middle", "#ffffff", True)
vraag(p, 510, 348, 44)
kv("Je breekt een staafmagneet in twee", "magneet-gebroken")

p = prent("magneet-koperen-buis", "Een magneet valt door een rechtopstaande koperen buis; een gewone steen valt ernaast")
p.rect(300, 40, 120, 420, "#d98c4a", "#8a4b1c", 6, 4)
p.rect(320, 40, 80, 420, "#f2c49b", "none", 0, 0)
p.rect(335, 180, 50, 70, ROOD, DONKER, 4, 3)
p.tekst(360, 225, "N", 26, vet=True, kleur="#ffffff")
p.tekst(360, 30, "koper", 24, vet=True, kleur="#8a4b1c")
p.cirkel(560, 360, 26, GRIJS, DONKER, 3)
p.tekst(560, 430, "steen", 24, vet=True)
p.pijl(470, 200, 470, 260, DONKER, 4)
p.pijl(620, 200, 620, 330, DONKER, 4)
p.tekst(130, 250, "valt traag", 26, vet=True)
kv("Je laat een magneet door een koperen buis vallen", "magneet-koperen-buis")

p = prent("vrachtwagen-auto-kracht", "Een vrachtwagen en een auto krijgen elk dezelfde duwkracht F")
p.lijn(0, 440, 800, 440, DONKER, 4)
p.rect(100, 180, 220, 190, "#e8e8e8", DONKER, 6, 4)
p.rect(320, 240, 90, 130, BLAUW, DONKER, 8, 4)
for x in (150, 280, 370):
    p.cirkel(x, 395, 34, DONKER, DONKER, 1)
p.pijl(10, 290, 95, 290, ROOD, 7)
p.tekst(50, 270, "F", 32, vet=True, kleur=ROOD)
p.rect(580, 330, 160, 60, ORANJE, DONKER, 14, 3)
p.pad("M610,330 L635,290 L700,290 L720,330 Z", "#f6d3ad", DONKER, 3)
p.cirkel(615, 405, 22, DONKER, DONKER, 1)
p.cirkel(705, 405, 22, DONKER, DONKER, 1)
p.pijl(490, 360, 575, 360, ROOD, 7)
p.tekst(530, 340, "F", 32, vet=True, kleur=ROOD)
kv("Een vrachtwagen en een auto krijgen dezelfde kracht", "vrachtwagen-auto-kracht")

p = prent("bus-remt", "Een bus remt plots; de passagiers schuiven naar voren")
p.lijn(0, 440, 800, 440, DONKER, 4)
p.rect(80, 130, 620, 270, "#f6e3b4", DONKER, 20, 4)
for x in range(120, 680, 110):
    p.rect(x, 160, 80, 90, LICHTBLAUW, DONKER, 6, 3)
for x in (180, 590):
    p.cirkel(x, 410, 36, DONKER, DONKER, 1)
for x in (260, 400, 520):
    p.svg(f'<g transform="rotate(18 {x} 380)">')
    mens(p, x, 380, 2.0)
    p.svg("</g>")
p.pijl(720, 80, 560, 80, ROOD, 6)
p.tekst(640, 60, "remt", 26, vet=True, kleur=ROOD)
p.pijl(80, 80, 280, 80, BLAUW, 6)
p.tekst(180, 60, "rijrichting", 24, vet=True, kleur=BLAUW)
kv("Een bus remt plots", "bus-remt")

p = prent("blok-4kg-12N", "Een blok van 4 kg op een glad vlak met een resulterende kracht van 12 N")
p.lijn(60, 380, 740, 380, DONKER, 4)
p.rect(300, 230, 170, 150, LICHTBLAUW, DONKER, 6, 4)
p.tekst(385, 320, "4 kg", 36, vet=True)
p.pijl(470, 305, 680, 305, ROOD, 7)
p.tekst(580, 280, "12 N", 32, vet=True, kleur=ROOD)
p.tekst(400, 460, "a =", 32, vet=True)
vraag(p, 460, 462, 44)
kv("Op een voorwerp van \\(4\\) kg werkt", "blok-4kg-12N")

p = prent("golf-2m-5Hz", "Een golf met een golflengte van 2 meter en een frequentie van 5 hertz")
pts = " ".join(f"{60 + x},{240 - 90 * math.sin(math.radians(x * 360 / 300))}" for x in range(0, 661, 5))
p.svg(f'<polyline points="{pts}" fill="none" stroke="{BLAUW}" stroke-width="5"/>')
p.lijn(60, 240, 740, 240, GRIJS, 2, True)
p.pijl(135, 110, 435, 110, ROOD, 4)
p.pijl(435, 110, 135, 110, ROOD, 4)
p.tekst(285, 90, "2 m", 30, vet=True, kleur=ROOD)
p.tekst(600, 420, "f = 5 Hz", 32, vet=True)
p.tekst(200, 420, "v =", 32, vet=True)
vraag(p, 260, 422, 44)
kv("Een golf heeft een golflengte van \\(2\\) meter", "golf-2m-5Hz")

p = prent("geluid-twee-afstanden", "Een luidspreker; een persoon staat op afstand r, een tweede persoon op afstand 2r")
p.rect(40, 180, 90, 140, DONKER, DONKER, 8, 1)
p.cirkel(85, 250, 32, GRIJS, "#ffffff", 3)
for r in (60, 90, 120):
    p.pad(f"M{130 + r * 0.3},{250 - r * 0.8} Q{130 + r},250 {130 + r * 0.3},{250 + r * 0.8}", "none", GRIJS, 3)
mens(p, 350, 400, 2.4)
mens(p, 650, 400, 2.4, GRIJS)
p.pijl(130, 440, 350, 440, BLAUW, 4)
p.pijl(350, 440, 130, 440, BLAUW, 4)
p.tekst(240, 430, "r", 28, vet=True, kleur=BLAUW)
p.pijl(130, 470, 650, 470, ORANJE, 3)
p.tekst(520, 455, "2r", 28, vet=True, kleur=ORANJE)
p.tekst(650, 230, "dB?", 30, vet=True, kleur=ROOD)
kv("Je gaat twee keer zo ver van een geluidsbron staan", "geluid-twee-afstanden")

p = prent("lintmeter-12-3456", "Een lintmeter met centimeters; op een briefje staat 12,3456 cm")
p.rect(40, 180, 720, 70, GEEL, DONKER, 6, 3)
for c in range(0, 21):
    x = 60 + c * 34
    p.lijn(x, 180, x, 215, DONKER, 3)
    if c % 2 == 0:
        p.tekst(x, 240, str(c), 20, vet=True)
p.rect(240, 320, 320, 100, "#ffffff", DONKER, 6, 3)
p.tekst(400, 385, "12,3456 cm", 40, vet=True, kleur=BLAUW)
p.pijl(400, 315, 468, 220, DONKER, 3)
kv("Je meet met een lintmeter in centimeters", "lintmeter-12-3456")
