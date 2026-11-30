"""Beelden bij gewone vragen van kunstbeschouwing en filosofie 🌌 Beyond doorstroom.

Zelf getekend, plus de nagemaakte prent van een grotschildering die al bij
Spark geschiedenis staat. Enkele beelden passen ook bij een vraag van
kunstbeschouwing en filosofie Boost (vierde element van de koppeling).
Het beeld verklapt nooit de stroming, de functie of het begrip.
"""
import math
from teken import (Prent, mens, DONKER, GROEN, LICHTGROEN, BLAUW, LICHTBLAUW,
                   ORANJE, ROOD, GEEL, GRIJS, LICHTGRIJS, BRUIN, ZAND, PAARS)
from zoek import koppelaar

MAP = "kunst-beyond"
PRENTEN = []
KOPPELING = []
kv = koppelaar("beyond/kunstbeschouwing-en-filosofie.json", KOPPELING)
kb = koppelaar("boost-doorstroom/kunstbeschouwing-en-filosofie.json", KOPPELING, ander=True)
FOTOS = {"foto-grotschildering": "Nagemaakte prent van een grotschildering met dieren"}


def prent(naam, wat):
    p = Prent(naam, wat)
    PRENTEN.append(p)
    return p


kb("Waarom weet men niet zeker waarvoor grotkunst diende", "foto-grotschildering")
kv("Je ziet een ongezien gebouw: hoge spitse torens", "kunst-boost/kerk-luchtbogen")

p = prent("ruiterbeeld-plein", "Een bronzen ruiterstandbeeld op een hoge sokkel midden op een plein")
p.rect(0, 430, 800, 70, "#e8e2cf", "none", 0, 0)
p.rect(300, 270, 200, 160, LICHTGRIJS, DONKER, 4, 4)
p.rect(280, 250, 240, 24, "#d8d3c4", DONKER, 2, 3)
BR = "#6d5a3a"
p.ellips(400, 180, 95, 38, BR, DONKER, 3)
p.pad("M480,170 L520,110 L545,115 L540,140 L500,185 Z", BR, DONKER, 3)
for x1, x2 in ((330, 320), (360, 365), (440, 450), (470, 500)):
    p.lijn(x1, 205, x2, 250, BR, 12)
p.pad("M310,170 Q270,190 280,230", "none", BR, 10)
p.lijn(410, 145, 410, 95, BR, 16)
p.cirkel(410, 80, 16, BR, DONKER, 2)
p.lijn(410, 110, 470, 70, BR, 8)
for x in (90, 700):
    mens(p, x, 470, 1.8, GRIJS)
kv("Een vorst laat zichzelf afbeelden in een groot ruiterstandbeeld", "ruiterbeeld-plein")
kb("Een bronzen ruiterbeeld op een plein", "ruiterbeeld-plein")

p = prent("kerk-glasramen", "Hoge, kleurige glasramen in een kerk; elk vakje toont een klein tafereel en er valt gekleurd licht binnen")
p.rect(0, 0, 800, 500, "#d8d3c4", "none", 0, 0)
kl = (ROOD, BLAUW, GEEL, GROEN, PAARS, ORANJE)
for w in range(3):
    x = 110 + w * 220
    p.pad(f"M{x},440 L{x},120 Q{x + 70},20 {x + 140},120 L{x + 140},440 Z", "#3a3a3a", DONKER, 4)
    for r in range(4):
        for c in range(2):
            p.rect(x + 10 + c * 62, 140 + r * 74, 58, 70, kl[(w + r + c) % 6], DONKER, 2, 3)
            p.cirkel(x + 39 + c * 62, 165 + r * 74, 9, "#f3d3b5", DONKER, 1)
    p.veelhoek([(x + 70, 440), (x - 40, 500), (x + 180, 500)], kl[w], "none", 0)
kv("Een reeks glasramen in een kerk vertelt", "kerk-glasramen")
kb("Een kerk met veel licht door hoge glasramen", "kerk-glasramen")

p = prent("masker-vitrine", "Een houten Afrikaans masker in een glazen vitrine van een museum, met een klein bordje")
p.rect(0, 0, 800, 500, "#f1ede3", "none", 0, 0)
p.rect(250, 380, 300, 100, "#ffffff", DONKER, 0, 3)
p.rect(260, 60, 280, 320, "#eaf4fb", GRIJS, 0, 4)
p.pad("M400,100 Q470,110 470,200 Q470,300 400,340 Q330,300 330,200 Q330,110 400,100 Z", "#8d5a2b", DONKER, 4)
for x in (370, 430):
    p.ellips(x, 190, 20, 9, DONKER, DONKER, 1)
p.pad("M400,210 L390,260 L410,260 Z", "#6b4423", DONKER, 2)
p.ellips(400, 295, 22, 10, DONKER, DONKER, 1)
for y in (140, 230, 320):
    p.lijn(345, y, 455, y, "#c69c6d", 3)
p.rect(560, 300, 90, 50, "#ffffff", DONKER, 4, 2)
for i in range(3):
    p.lijn(570, 312 + i * 12, 640 - i * 10, 312 + i * 12, GRIJS, 3)
mens(p, 120, 470, 2.6, GRIJS)
kb("Een Afrikaans masker in een Europees museum", "masker-vitrine")

p = prent("zaal-vol-stoelen", "Een lege tentoonstellingszaal vol honderden oude stoelen, waartussen bezoekers lopen")
p.rect(0, 0, 800, 500, "#f1ede3", "none", 0, 0)
p.veelhoek([(0, 330), (800, 330), (800, 500), (0, 500)], "#d8d3c4", "none", 0)
import random
rnd = random.Random(7)
for i in range(60):
    x, y = rnd.randint(20, 760), rnd.randint(300, 470)
    k = 0.5 + (y - 300) / 300
    kl = rnd.choice((BRUIN, "#a0522d", "#8b7355", GRIJS))
    p.rect(x, y - 30 * k, 26 * k, 6 * k, kl, "none", 0, 0)
    p.rect(x + 20 * k, y - 60 * k, 6 * k, 36 * k, kl, "none", 0, 0)
    p.lijn(x + 2, y - 24 * k, x + 2, y, kl, 3)
    p.lijn(x + 24 * k, y - 24 * k, x + 24 * k, y, kl, 3)
mens(p, 300, 420, 2.2)
mens(p, 520, 380, 1.8, BLAUW)
kv("Een kunstenaar vult een lege zaal met honderden oude stoelen", "zaal-vol-stoelen")

p = prent("schedel-kaars", "Een stilleven: een schedel naast een kaars die opbrandt, op een donkere tafel")
p.rect(0, 0, 800, 500, "#2b2620", "none", 0, 0)
p.rect(0, 360, 800, 140, "#4a3a2a", "none", 0, 0)
p.pad("M280,360 L280,300 Q250,290 250,240 Q250,160 330,160 Q410,160 410,240 Q410,290 380,300 L380,360 Z", "#efe6d2", DONKER, 3)
p.ellips(300, 240, 22, 26, DONKER, DONKER, 1)
p.ellips(360, 240, 22, 26, DONKER, DONKER, 1)
p.pad("M330,270 L320,295 L340,295 Z", DONKER, DONKER, 1)
for x in range(300, 365, 14):
    p.rect(x, 315, 10, 18, "#ffffff", DONKER, 1, 1)
p.rect(530, 230, 50, 130, "#f6f0dc", DONKER, 2, 3)
p.pad("M530,240 Q545,260 540,290", "none", "#d9cfb3", 4)
p.lijn(555, 230, 555, 212, DONKER, 3)
p.pad("M555,212 Q540,190 555,160 Q570,190 555,212 Z", GEEL, ORANJE, 2)
p.ellips(555, 380, 70, 14, "#b08d57", DONKER, 2)
kv("Een schilderij van een schedel naast een kaars", "schedel-kaars")

p = prent("farao-relief", "Een Egyptisch reliëf: een heel grote farao naast veel kleinere mensen")
p.rect(0, 0, 800, 500, ZAND, "none", 0, 0)
p.rect(40, 40, 720, 420, "#e6c98f", BRUIN, 6, 4)
def figuur(x, y, h, kl):
    k = h / 100
    p.cirkel(x, y - 88 * k, 10 * k, kl, DONKER, 2)
    p.veelhoek([(x - 14 * k, y - 76 * k), (x + 14 * k, y - 76 * k), (x + 10 * k, y - 40 * k), (x - 10 * k, y - 40 * k)], kl, DONKER, 2)
    p.veelhoek([(x - 12 * k, y - 40 * k), (x + 14 * k, y - 40 * k), (x + 18 * k, y), (x - 16 * k, y)], "#f6f0dc", DONKER, 2)
    p.lijn(x + 12 * k, y - 70 * k, x + 34 * k, y - 50 * k, kl, 4 * k + 1)
figuur(220, 430, 360, "#b5651d")
p.rect(196, 54, 48, 30, BLAUW, DONKER, 4, 2)
for i in range(4):
    figuur(420 + i * 80, 430, 140, "#c98a4b")
for i in range(5):
    for j in range(2):
        p.rect(430 + i * 60, 90 + j * 50, 30, 30, "none", BRUIN, 4, 2)
kv("Waarom is de farao op Egyptische reliëfs", "farao-relief")

p = prent("heilige-stralenkrans", "Een geschilderde heilige met een gouden stralenkrans rond het hoofd")
p.rect(0, 0, 800, 500, "#efe6d2", "none", 0, 0)
p.rect(220, 30, 360, 440, "#3b5a8a", BRUIN, 4, 10)
p.cirkel(400, 160, 80, GEEL, "#c9a227", 4)
for a in range(0, 360, 15):
    r = math.radians(a)
    p.lijn(400 + 82 * math.cos(r), 160 + 82 * math.sin(r), 400 + 96 * math.cos(r), 160 + 96 * math.sin(r), "#c9a227", 3)
p.cirkel(400, 170, 45, "#f3d3b5", DONKER, 3)
p.pad("M300,460 L330,260 Q400,220 470,260 L500,460 Z", ROOD, DONKER, 3)
p.pad("M355,165 Q400,110 445,165 Q440,125 400,118 Q360,125 355,165 Z", "#6b4423", DONKER, 2)
kv("Een schilderij toont een heilige met een stralenkrans", "heilige-stralenkrans")
