"""Beelden bij gewone vragen van bedrijfswetenschappen en recht 🌌 Beyond doorstroom.

Zelf getekend. Het beeld toont de situatie uit de vraag; het begrip of de
uitkomst staat er nooit op (een rood vraagteken staat waar het antwoord komt).
Bedrijfseconomie Beyond leent dezelfde hoofdstukken; daar komen dezelfde
beelden via de SQL.
"""
import math
from teken import (Prent, mens, DONKER, GROEN, LICHTGROEN, BLAUW, LICHTBLAUW,
                   ORANJE, ROOD, GEEL, GRIJS, LICHTGRIJS, BRUIN, ZAND, PAARS)
from ec_boost import vraag, factuur, winkel, fabriek, vrachtwagen
from zoek import koppelaar

MAP = "bwr-beyond"
PRENTEN = []
KOPPELING = []
kv = koppelaar("beyond/bedrijfswetenschappen-en-recht.json", KOPPELING)


def prent(naam, wat):
    p = Prent(naam, wat)
    PRENTEN.append(p)
    return p


def bestelwagen(p, x, y, kl="#ffffff"):
    p.rect(x, y - 110, 200, 110, kl, DONKER, 8, 3)
    p.pad(f"M{x + 200},{y - 110} L{x + 250},{y - 110} L{x + 290},{y - 55} L{x + 290},{y} L{x + 200},{y} Z", kl, DONKER, 3)
    p.pad(f"M{x + 212},{y - 98} L{x + 245},{y - 98} L{x + 275},{y - 58} L{x + 212},{y - 58} Z", LICHTBLAUW, DONKER, 2)
    for xx in (x + 55, x + 235):
        p.cirkel(xx, y + 4, 24, DONKER, DONKER, 0)
        p.cirkel(xx, y + 4, 9, "#cccccc", "none", 0)


p = prent("factuur-handelskorting", "Een aankoopfactuur: handelsgoederen 2 000 euro, handelskorting 10 procent, na korting een vraagteken")
factuur(p, [("Handelsgoederen", "2 000,00", False), ("Handelskorting 10 %", "", False), ("Na handelskorting", "?", True)])
kv("Een aankoopfactuur: handelsgoederen 2 000 euro", "factuur-handelskorting")

p = prent("bestelwagen-30000", "Een nieuwe bestelwagen met een prijskaartje: 30 000 euro plus 21 procent btw, op krediet")
p.lijn(0, 420, 800, 420, DONKER, 3)
bestelwagen(p, 80, 400)
p.rect(480, 80, 280, 150, "#ffffff", DONKER, 10, 3)
p.tekst(620, 130, "30 000 €", 34, vet=True)
p.tekst(620, 172, "+ btw 21 %", 28, vet=True, kleur=GRIJS)
p.tekst(620, 210, "op krediet", 24, vet=True, kleur=ROOD)
kv("Een bedrijf koopt een bestelwagen van 30 000 euro", "bestelwagen-30000")

p = prent("kassa-1210", "Een kassaticket met de dagontvangsten: 1 210 euro, btw inbegrepen")
p.rect(260, 30, 280, 440, "#ffffff", DONKER, 4, 3)
p.tekst(400, 80, "DAGTOTAAL", 30, vet=True)
for i in range(5):
    p.lijn(290, 120 + i * 34, 510 - (i % 2) * 60, 120 + i * 34, LICHTGRIJS, 4)
p.lijn(285, 300, 515, 300, DONKER, 2, True)
p.tekst(400, 350, "1 210,00 €", 36, vet=True)
p.tekst(400, 390, "btw 21 % inbegrepen", 22, kleur=GRIJS)
p.tekst(400, 440, "zonder btw:", 24, vet=True)
vraag(p, 650, 260, 64)
kv("Dagontvangsten van 1 210 euro", "kassa-1210")

p = prent("loonfiche-2500", "Een loonfiche: brutoloon 2 500, RSZ werknemer 326,75, bedrijfsvoorheffing 400, nettoloon een vraagteken")
p.rect(150, 30, 500, 430, "#ffffff", DONKER, 8, 3)
p.rect(150, 30, 500, 60, "#eef3e6", DONKER, 8, 3)
p.tekst(180, 72, "LOONFICHE", 30, "start", GROEN, True)
for i, (l, r) in enumerate((("brutoloon", "2 500,00"), ("RSZ werknemer", "326,75"), ("bedrijfsvoorheffing", "400,00"))):
    p.tekst(180, 160 + i * 70, l, 26, "start")
    p.tekst(620, 160 + i * 70, r, 26, "end", vet=True)
p.lijn(170, 345, 630, 345, DONKER, 3)
p.tekst(180, 400, "nettoloon", 28, "start", vet=True)
vraag(p, 590, 405, 50)
kv("Brutoloon 2 500 euro, RSZ werknemer", "loonfiche-2500")

p = prent("machine-5-jaar", "Een machine van 50 000 euro en een tijdlijn van vijf jaar")
p.rect(80, 120, 260, 200, LICHTGRIJS, DONKER, 8, 4)
p.cirkel(160, 220, 45, "#ffffff", DONKER, 4)
p.cirkel(160, 220, 12, GRIJS, DONKER, 2)
p.rect(240, 160, 70, 40, GEEL, DONKER, 4, 3)
p.rect(240, 230, 70, 60, GRIJS, DONKER, 4, 3)
p.tekst(210, 370, "50 000 €", 34, vet=True)
for j in range(5):
    p.rect(400 + j * 76, 220, 70, 70, "#ffffff", BLAUW, 6, 3)
    p.tekst(435 + j * 76, 265, f"j{j + 1}", 24, vet=True, kleur=BLAUW)
p.tekst(590, 180, "geen restwaarde", 24, vet=True, kleur=GRIJS)
p.tekst(590, 360, "per jaar:", 26, vet=True)
vraag(p, 590, 420, 50)
kv("Een machine kost 50 000 euro en wordt lineair afgeschreven", "machine-5-jaar")

p = prent("dagen-voorraad-klant-leverancier", "Drie balken: voorraad ligt 60 dagen, de klant betaalt na 45 dagen, de leverancier wil betaald worden na 30 dagen")
s = 4
p.rect(60, 80, 60 * s, 60, LICHTGROEN, DONKER, 6, 3)
p.tekst(60 + 30 * s, 120, "voorraad 60 d", 24, vet=True)
p.rect(60 + 60 * s, 160, 45 * s, 60, LICHTBLAUW, DONKER, 6, 3)
p.tekst(60 + 82 * s, 200, "klant 45 d", 24, vet=True)
p.rect(60, 240, 30 * s, 60, "#f4c7c3", DONKER, 6, 3)
p.tekst(60 + 15 * s, 280, "lev. 30 d", 22, vet=True)
p.lijn(60, 40, 60, 330, DONKER, 3)
p.tekst(400, 410, "netto te financieren periode:", 28, vet=True)
vraag(p, 400, 470, 50)
kv("Omlooptijd voorraad 60 dagen", "dagen-voorraad-klant-leverancier")

p = prent("bakkerij-oven-40000", "Een bakker naast een nieuwe grote oven van 40 000 euro")
p.rect(250, 120, 340, 320, LICHTGRIJS, DONKER, 10, 4)
for i in range(3):
    p.rect(280, 150 + i * 90, 280, 70, "#2f2f2f", DONKER, 6, 3)
    p.rect(300, 165 + i * 90, 240, 40, ORANJE, "none", 4, 0, 'opacity="0.5"')
p.rect(560, 60, 200, 70, "#ffffff", DONKER, 8, 3)
p.tekst(660, 108, "40 000 €", 30, vet=True)
mens(p, 140, 440, 3)
p.rect(115, 270, 50, 20, "#ffffff", DONKER, 6, 2)
kv("Een bakkerij wil een nieuwe oven", "bakkerij-oven-40000")

p = prent("robotarm", "Een gele robotarm aan het werk bij een lopende band")
p.rect(0, 420, 800, 80, LICHTGRIJS, "none", 0, 0)
p.rect(380, 330, 400, 40, GRIJS, DONKER, 14, 3)
for x in range(410, 780, 60):
    p.cirkel(x, 350, 9, "#ffffff", DONKER, 2)
for x in (440, 560, 680):
    p.rect(x, 280, 70, 50, ZAND, BRUIN, 4, 3)
p.rect(110, 380, 140, 40, DONKER, DONKER, 6, 1)
p.rect(150, 300, 60, 80, GEEL, DONKER, 8, 4)
p.pad("M180,310 L260,170 L420,190", "none", GEEL, 34)
p.pad("M180,310 L260,170 L420,190", "none", DONKER, 4, 'stroke-dasharray="0"')
for x, y in ((180, 310), (260, 170)):
    p.cirkel(x, y, 22, DONKER, DONKER, 1)
p.pad("M420,190 L460,250 M420,190 L480,215", "none", DONKER, 8)
kv("Een bedrijf koopt een robot die het werk goedkoper maakt", "robotarm")

p = prent("concurrent-zelfde-straat", "Een winkelstraat: naast een bestaande winkel opent een nieuwe winkel van een concurrent")
p.lijn(0, 420, 800, 420, DONKER, 3)
winkel(p, 80, 420, 1.5, "MODE LISA")
winkel(p, 460, 420, 1.5, "NIEUW!")
p.rect(470, 120, 230, 40, GEEL, DONKER, 6, 3)
p.tekst(585, 150, "opening", 26, vet=True)
kv("Een nieuwe concurrent opent een winkel", "concurrent-zelfde-straat")

p = prent("e-bikes", "Een fietsenwinkel met gewone fietsen en elektrische fietsen; voor de e-bikes staat een rij klanten")
def fiets(x, y, kl, e=False):
    p.cirkel(x, y, 40, "none", DONKER, 5)
    p.cirkel(x + 130, y, 40, "none", DONKER, 5)
    p.pad(f"M{x},{y} L{x + 50},{y - 70} L{x + 110},{y - 70} L{x + 130},{y} M{x + 50},{y - 70} L{x + 65},{y} L{x + 110},{y - 70}", "none", kl, 6)
    if e:
        p.rect(x + 60, y - 62, 40, 22, GROEN, DONKER, 4, 2)
        p.tekst(x + 80, y - 45, "⚡", 18, kleur=GEEL)
fiets(60, 380, GRIJS)
fiets(450, 380, BLAUW, True)
fiets(450, 230, BLAUW, True)
for i in range(4):
    mens(p, 660 + i * 35, 460, 1.4)
p.tekst(130, 160, "gewone fiets", 26, vet=True, kleur=GRIJS)
p.tekst(520, 110, "e-bike", 28, vet=True, kleur=BLAUW)
kv("Een fietsenwinkel ziet dat e-bikes", "e-bikes")

p = prent("drie-wasmachines", "Drie wasmachines naast elkaar, elk met een ander merk en een ander prijskaartje")
for i, (m, pr) in enumerate((("merk A", "549 €"), ("merk B", "629 €"), ("merk C", "479 €"))):
    x = 70 + i * 240
    p.rect(x, 150, 190, 260, "#ffffff", DONKER, 12, 4)
    p.rect(x, 150, 190, 50, LICHTGRIJS, DONKER, 12, 3)
    p.cirkel(x + 95, 300, 70, LICHTBLAUW, DONKER, 5)
    p.cirkel(x + 95, 300, 48, "#d6e6f5", GRIJS, 3)
    p.tekst(x + 95, 135, m, 26, vet=True)
    p.rect(x + 40, 420, 110, 50, GEEL, DONKER, 6, 3)
    p.tekst(x + 95, 455, pr, 26, vet=True)
mens(p, 40, 470, 1.6)
kv("Een nieuwe wasmachine waarvoor je prijzen", "drie-wasmachines")

p = prent("bouwwerf-vorst", "Een bouwwerf in de winter: ijs, sneeuw en een thermometer op min 10 graden; de bouwvakkers staan stil")
p.rect(0, 0, 800, 500, "#eef3f8", "none", 0, 0)
p.rect(0, 420, 800, 80, "#ffffff", "none", 0, 0)
for r in range(4):
    for c in range(6 - r % 2):
        p.rect(240 + c * 60 + (r % 2) * 30, 380 - r * 34, 58, 32, "#c46a4a", DONKER, 2, 2)
p.lijn(620, 420, 620, 80, ORANJE, 8)
p.lijn(560, 80, 780, 80, ORANJE, 8)
for x in range(40, 800, 90):
    p.cirkel(x, 60 + (x % 3) * 40, 6, "#ffffff", LICHTBLAUW, 2)
p.rect(90, 140, 40, 200, "#ffffff", DONKER, 20, 3)
p.cirkel(110, 340, 26, ROOD, DONKER, 3)
p.rect(102, 260, 16, 80, ROOD, "none", 4, 0)
p.tekst(110, 120, "−10 °C", 28, vet=True, kleur=BLAUW)
mens(p, 700, 420, 2.2)
kv("Een bouwvakker kan niet werken door zware vorst", "bouwwerf-vorst")

p = prent("personeel-200-20", "Tweehonderd werknemers voorgesteld door kleine mannetjes; twintig ervan wandelen weg")
for i in range(180):
    mens(p, 40 + (i % 20) * 24, 140 + (i // 20) * 38, 0.6, GRIJS)
for i in range(20):
    mens(p, 610 + (i % 5) * 32, 200 + (i // 5) * 42, 0.6, ORANJE)
p.tekst(260, 80, "gemiddeld 200 werknemers", 26, vet=True)
p.pijl(540, 260, 600, 260, ORANJE, 5)
p.tekst(680, 420, "20 vertrekken", 26, "middle", ORANJE, True)
kv("Een bedrijf heeft gemiddeld 200 werknemers", "personeel-200-20")
