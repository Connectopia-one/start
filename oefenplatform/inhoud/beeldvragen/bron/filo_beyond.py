"""Beelden bij de filosofievragen van filosofie en recht 🌌 Beyond doorstroom.

Dezelfde filosofiehoofdstukken staan ook bij kunstbeschouwing en filosofie
Beyond; daar krijgen dezelfde vragen hetzelfde beeld. Zelf getekend; het
beeld verklapt nooit het begrip of de denker.
"""
import math
from teken import (Prent, mens, DONKER, GROEN, LICHTGROEN, BLAUW, LICHTBLAUW,
                   ORANJE, ROOD, GEEL, GRIJS, LICHTGRIJS, BRUIN, ZAND, PAARS)
from zoek import koppelaar

MAP = "filosofie-beyond"
PRENTEN = []
KOPPELING = []
_fr = koppelaar("beyond/filosofie-en-recht.json", KOPPELING)
_kf = koppelaar("beyond/kunstbeschouwing-en-filosofie.json", KOPPELING, ander=True)


def kv(begin, naam):
    _fr(begin, naam)
    _kf(begin, naam, mag_ontbreken=True)


def prent(naam, wat):
    p = Prent(naam, wat)
    PRENTEN.append(p)
    return p


kv("Een stok in het water lijkt geknikt", "fysica-boost/stok-in-water")

p = prent("witte-zwanen", "Een rij witte zwanen op het water, en op het einde een lege plek met een vraagteken")
p.rect(0, 300, 800, 200, LICHTBLAUW, "none", 0, 0)
for i in range(6):
    x = 70 + i * 105
    p.ellips(x, 300, 42, 22, "#ffffff", DONKER, 3)
    p.pad(f"M{x + 30},{295} Q{x + 50},{240} {x + 30},{220}", "none", DONKER, 8)
    p.pad(f"M{x + 30},{295} Q{x + 50},{240} {x + 30},{220}", "none", "#ffffff", 4)
    p.veelhoek([(x + 30, 214), (x + 48, 222), (x + 30, 228)], ORANJE, DONKER, 1)
p.ellips(720, 300, 42, 22, "none", GRIJS, 3)
p.tekst(720, 250, "?", 56, vet=True, kleur=ROOD)
p.tekst(330, 120, "1 000 keer gezien: wit", 30, vet=True)
kv("Je hebt duizend witte zwanen gezien", "witte-zwanen")

p = prent("bagage-kwijt", "Een lege bagageband in een luchthaven; een reiziger kijkt of zijn koffer komt")
p.rect(60, 280, 680, 80, GRIJS, DONKER, 40, 4)
p.rect(90, 300, 620, 40, "#5a5a5a", "none", 20, 0)
p.rect(560, 120, 200, 70, DONKER, DONKER, 8, 1)
p.tekst(660, 165, "vlucht 214", 24, vet=True, kleur=GEEL)
mens(p, 380, 470, 2.4)
p.tekst(260, 110, "geen koffer meer", 30, vet=True)
kv("Een stoïcijn verliest zijn bagage", "bagage-kwijt")

p = prent("ballon-knal", "Een ballon knapt met een harde knal; iemand schrikt")
for a in range(0, 360, 40):
    r = math.radians(a)
    p.lijn(300 + 60 * math.cos(r), 220 + 60 * math.sin(r), 300 + 120 * math.cos(r), 220 + 120 * math.sin(r), ORANJE, 6)
for dx, dy, k in ((-30, -20, 30), (20, 30, 25), (40, -40, 20)):
    p.pad(f"M{300 + dx},{220 + dy} l{k},{k / 2} l{-k / 3},{k}", "none", ROOD, 5)
p.tekst(300, 400, "KNAL!", 48, vet=True, kleur=ROOD)
mens(p, 620, 440, 3.2)
p.lijn(600, 330, 580, 290, DONKER, 7)
p.lijn(640, 330, 660, 290, DONKER, 7)
kv("Je schrikt van een harde knal", "ballon-knal")

p = prent("grot-schaduwen", "Mensen zitten in een grot met de rug naar een vuur en kijken naar schaduwen op de wand; achteraan is de uitgang naar het licht")
p.rect(0, 0, 800, 500, "#5b4a3a", "none", 0, 0)
p.pad("M0,0 L800,0 L800,40 Q600,90 400,60 Q200,30 0,80 Z", "#3e3226", "none", 0)
p.ellips(700, 120, 80, 100, "#fff3c4", "none", 0)
p.rect(40, 120, 300, 260, "#7a6650", "none", 10, 0)
for x in (110, 200, 280):
    p.ellips(x, 260, 26, 50, "#2b231b", "none", 0)
    p.cirkel(x, 200, 22, "#2b231b", "none", 0)
for x in (300, 370, 440):
    mens(p, x, 450, 2.0, "#e6d6c0")
p.pad("M560,460 Q580,380 600,460 Q620,400 640,460 Z", ORANJE, ROOD, 3)
kv("Wat is volgens de grotallegorie", "grot-schaduwen")

p = prent("regen-natte-straat", "Het regent en de straat is nat, met plassen")
p.rect(0, 0, 800, 260, "#cfd6de", "none", 0, 0)
for x, y in ((150, 70), (400, 50), (650, 70)):
    p.ellips(x, y, 150, 50, GRIJS, "none", 0)
for x in range(30, 800, 45):
    p.lijn(x, 120, x - 15, 190, BLAUW, 3)
p.rect(0, 260, 800, 240, "#7d7d7d", "none", 0, 0)
for x, w in ((150, 120), (420, 160), (650, 90)):
    p.ellips(x, 380, w, 22, LICHTBLAUW, "none", 0)
kv("Wat is het antecedens in de uitspraak", "regen-natte-straat")

p = prent("kelner", "Een kelner met een dienblad en een handdoek over de arm, heel stijf rechtop")
p.cirkel(400, 110, 40, "#f3d3b5", DONKER, 4)
p.rect(355, 155, 90, 170, "#ffffff", DONKER, 6, 4)
p.veelhoek([(385, 160), (400, 180), (415, 160)], DONKER, DONKER, 1)
p.rect(355, 230, 90, 100, DONKER, DONKER, 0, 1)
p.lijn(380, 330, 380, 450, DONKER, 16)
p.lijn(420, 330, 420, 450, DONKER, 16)
p.lijn(445, 180, 540, 220, DONKER, 12)
p.ellips(560, 210, 90, 14, LICHTGRIJS, DONKER, 3)
p.rect(530, 160, 20, 50, "#f6d7a7", DONKER, 3, 2)
p.rect(570, 175, 24, 35, "#ffffff", DONKER, 3, 2)
p.lijn(355, 180, 330, 300, DONKER, 12)
p.rect(315, 260, 30, 70, "#ffffff", DONKER, 3, 2)
kv("Een werknemer zegt: ik ben nu eenmaal een kelner", "kelner")
