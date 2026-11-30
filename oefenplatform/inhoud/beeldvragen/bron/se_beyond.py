"""Beelden bij gewone vragen van samenleving en economie 🌌 Beyond doorstroom.

Zelf getekend. Het beeld toont de situatie uit de vraag; het begrip of de
uitkomst staat er nooit op.
"""
from teken import (Prent, mens, huis, boom, DONKER, GROEN, LICHTGROEN, BLAUW, LICHTBLAUW,
                   ORANJE, ROOD, GEEL, GRIJS, LICHTGRIJS, BRUIN, ZAND, PAARS)
from ec_boost import vraag, winkel
from zoek import koppelaar

MAP = "samenleving-beyond"
PRENTEN = []
KOPPELING = []
kv = koppelaar("beyond/samenleving-en-economie.json", KOPPELING)


def prent(naam, wat):
    p = Prent(naam, wat)
    PRENTEN.append(p)
    return p


def fiets(p, x, y, kl=BLAUW):
    p.cirkel(x, y, 50, "none", DONKER, 5)
    p.cirkel(x + 160, y, 50, "none", DONKER, 5)
    p.pad(f"M{x},{y} L{x + 60},{y - 85} L{x + 135},{y - 85} L{x + 160},{y} M{x + 60},{y - 85} L{x + 80},{y} L{x + 135},{y - 85}", "none", kl, 7)


p = prent("school-hellend-vlak", "Een schoolingang met trappen en een nieuw hellend vlak; een leerling in een rolstoel rijdt naar binnen")
p.lijn(0, 440, 800, 440, DONKER, 4)
p.rect(420, 120, 360, 320, "#f3e3c3", DONKER, 0, 4)
p.rect(560, 290, 90, 150, BRUIN, DONKER, 0, 3)
p.rect(450, 70, 300, 50, GROEN, DONKER, 4, 3)
p.tekst(600, 105, "SCHOOL", 30, vet=True, kleur="#ffffff")
for i in range(3):
    p.rect(470 + i * 0, 440 - (i + 1) * 30, 60 - i * 0, 30, LICHTGRIJS, DONKER, 0, 2)
p.veelhoek([(150, 440), (420, 350), (420, 440)], "#d8d3c4", DONKER, 3)
p.cirkel(260, 380, 34, "none", DONKER, 5)
p.lijn(240, 330, 290, 330, DONKER, 5)
p.lijn(270, 330, 270, 380, DONKER, 5)
p.cirkel(270, 290, 14, DONKER, DONKER, 1)
p.lijn(270, 300, 270, 335, DONKER, 6)
p.lijn(270, 335, 305, 340, DONKER, 6)
p.lijn(305, 340, 310, 375, DONKER, 6)
kv("Een school bouwt een hellend vlak", "school-hellend-vlak")

p = prent("pleintje-twee-wensen", "Een leeg pleintje; de ene buur denkt aan een speeltuin, de andere aan parkeerplaatsen")
p.rect(250, 300, 300, 160, "#e8e2cf", DONKER, 6, 3)
p.tekst(400, 390, "pleintje", 28, vet=True, kleur=GRIJS)
mens(p, 110, 470, 2.4)
mens(p, 690, 470, 2.4, GRIJS)
p.ellips(170, 140, 150, 100, "#ffffff", DONKER, 3)
p.pad("M110,180 L140,110 L170,180 M125,145 L155,145", "none", ORANJE, 6)
p.lijn(200, 180, 240, 110, BLAUW, 6)
p.cirkel(242, 108, 10, BLAUW, BLAUW, 1)
p.ellips(630, 140, 150, 100, "#ffffff", DONKER, 3)
for i in range(3):
    p.rect(545 + i * 60, 110, 50, 80, "#ffffff", DONKER, 0, 3)
p.tekst(630, 85, "P", 30, vet=True, kleur=BLAUW)
kv("Twee buurtbewoners willen allebei iets anders", "pleintje-twee-wensen")

p = prent("auto-rijweg-gewonde", "Een auto staat schuin midden op de rijweg; er zit een gewonde in en er komt verkeer aan")
p.rect(0, 250, 800, 200, "#9e9e9e", "none", 0, 0)
for x in range(20, 800, 120):
    p.rect(x, 345, 60, 8, "#ffffff", "none", 0, 0)
p.svg('<g transform="rotate(-12 400 330)">')
p.rect(290, 290, 220, 80, ROOD, DONKER, 18, 3)
p.pad("M330,290 L360,240 L450,240 L480,290 Z", "#f4c7c3", DONKER, 3)
p.cirkel(400, 265, 14, DONKER, DONKER, 1)
p.svg("</g>")
p.rect(640, 290, 120, 50, BLAUW, DONKER, 12, 3)
p.pijl(630, 315, 560, 315, DONKER, 4)
mens(p, 150, 240, 2.4)
p.tekst(400, 80, "wat doe je eerst?", 30, vet=True, kleur=ROOD)
kv("Een auto staat midden op de rijweg met een gewonde", "auto-rijweg-gewonde")

p = prent("niet-reageert-gsm", "Iemand ligt bewusteloos op de grond; jij bent alleen en hebt je gsm in de hand")
p.lijn(0, 440, 800, 440, DONKER, 4)
p.cirkel(170, 410, 24, DONKER, DONKER, 1)
p.lijn(195, 415, 420, 420, DONKER, 12)
p.lijn(420, 420, 520, 430, DONKER, 10)
p.lijn(300, 418, 330, 435, DONKER, 8)
mens(p, 640, 440, 3)
p.rect(690, 270, 40, 70, DONKER, DONKER, 8, 1)
p.rect(696, 280, 28, 46, LICHTBLAUW, "none", 2, 0)
vraag(p, 760, 250, 50)
p.tekst(300, 340, "reageert niet", 26, vet=True)
p.tekst(300, 375, "ademt niet normaal", 26, vet=True)
kv("Je bent alleen bij iemand die niet reageert", "niet-reageert-gsm")

kv("Iemand heeft gereanimeerd maar bleef tijdens het meten", "biologie-boost/aed-toestel")

p = prent("marktkraam-kratten-over", "Een marktkraam 's avonds: er staan nog veel volle kratten groenten")
p.rect(0, 0, 800, 500, "#2a2f4a", "none", 0, 0)
p.cirkel(700, 80, 36, "#fff3c4", "none", 0)
p.rect(0, 430, 800, 70, "#555", "none", 0, 0)
p.pad("M120,150 L680,150 L640,90 L160,90 Z", ROOD, DONKER, 3)
for x in range(160, 660, 80):
    p.pad(f"M{x},150 Q{x + 40},180 {x + 80},150", "#ffffff", DONKER, 2)
p.rect(140, 300, 520, 130, BRUIN, DONKER, 0, 3)
p.lijn(150, 150, 150, 430, LICHTGRIJS, 6)
p.lijn(650, 150, 650, 430, LICHTGRIJS, 6)
for i in range(6):
    x = 170 + i * 80
    p.rect(x, 240, 70, 60, "#d9a25b", DONKER, 4, 3)
    for j in range(3):
        p.cirkel(x + 15 + j * 20, 245, 12, ROOD if i % 2 else "#6e9a4c", DONKER, 2)
for i in range(4):
    p.rect(170 + i * 80, 360, 70, 60, "#d9a25b", DONKER, 4, 3)
p.tekst(400, 480, "20 uur: nog veel over", 26, vet=True, kleur="#ffffff")
kv("Een marktkramer houdt elke avond kratten over", "marktkraam-kratten-over")

p = prent("uitverkocht-10-uur", "Een winkel met een bordje UITVERKOCHT, een klok op 10 uur en een rij klanten die weg moet")
winkel(p, 300, 430, 1.6, "WINKEL")
p.rect(350, 330, 160, 40, GEEL, DONKER, 6, 3)
p.tekst(430, 358, "UITVERKOCHT", 20, vet=True)
p.cirkel(130, 120, 70, "#ffffff", DONKER, 5)
p.lijn(130, 120, 130, 70, DONKER, 6)
p.lijn(130, 120, 92, 98, DONKER, 7)
p.tekst(130, 230, "10 uur", 26, vet=True)
for i in range(5):
    mens(p, 610 + i * 40, 440, 1.6, GRIJS)
p.lijn(0, 440, 800, 440, DONKER, 3)
kv("Een winkel verkoopt al om tien uur", "uitverkocht-10-uur")

p = prent("oogst-regen", "Een groenteveld in de regen: de kroppen liggen in plassen water en rotten")
p.rect(0, 0, 800, 220, "#cfd6de", "none", 0, 0)
for x, y in ((120, 70), (300, 50), (500, 70), (680, 55)):
    p.ellips(x, y, 110, 45, GRIJS, "none", 0)
for x in range(40, 800, 50):
    p.lijn(x, 110, x - 20, 190, BLAUW, 3)
p.rect(0, 220, 800, 280, "#8d6e63", "none", 0, 0)
for r in range(3):
    for c in range(8):
        x, y = 70 + c * 95, 290 + r * 70
        p.ellips(x, y + 18, 40, 10, LICHTBLAUW, "none", 0)
        p.cirkel(x, y, 22, "#9cae6b" if (r + c) % 3 else "#7a6a3a", DONKER, 2)
kv("Een zomer met slecht weer bederft", "oogst-regen")

p = prent("fiets-800-korting", "Een fiets met een prijskaartje: 800 euro, 10 procent korting, 25 euro leveringskost")
fiets(p, 90, 380)
p.rect(460, 100, 300, 200, "#ffffff", DONKER, 10, 3)
p.tekst(610, 150, "800 €", 40, vet=True)
p.tekst(610, 200, "− 10 % korting", 28, vet=True, kleur=GROEN)
p.tekst(610, 250, "+ 25 € levering", 28, vet=True, kleur=ROOD)
p.tekst(610, 380, "totaal:", 28, vet=True)
vraag(p, 610, 440, 50)
kv("Een fiets kost 800 euro", "fiets-800-korting")

p = prent("printer-twee-winkels", "Dezelfde printer in twee winkels: 180 euro met gratis levering, of 165 euro plus 20 euro levering")
for x, t, a, b in ((70, "winkel 1", "180 €", "levering gratis"), (450, "winkel 2", "165 €", "+ 20 € levering")):
    p.rect(x, 60, 280, 360, "#ffffff", DONKER, 12, 4)
    p.tekst(x + 140, 110, t, 28, vet=True)
    p.rect(x + 60, 150, 160, 80, LICHTGRIJS, DONKER, 8, 3)
    p.rect(x + 85, 135, 110, 20, "#ffffff", DONKER, 2, 2)
    p.tekst(x + 140, 300, a, 40, vet=True)
    p.tekst(x + 140, 360, b, 24, vet=True, kleur=GRIJS)
vraag(p, 400, 470, 44)
kv("Twee winkels verkopen dezelfde printer", "printer-twee-winkels")

p = prent("lening-36-maanden", "Een lening van 3 000 euro, terug te betalen in 36 maandelijkse schijven van 95 euro")
p.rect(40, 40, 230, 120, "#d9f2d0", GROEN, 10, 4)
p.tekst(155, 95, "lening", 26, vet=True)
p.tekst(155, 135, "3 000 €", 32, vet=True)
for i in range(36):
    x, y = 320 + (i % 12) * 38, 60 + (i // 12) * 70
    p.rect(x, y, 32, 52, "#ffffff", DONKER, 4, 2)
    p.tekst(x + 16, y + 34, "95", 14, vet=True)
p.tekst(545, 290, "36 maanden × 95 €", 28, vet=True)
p.tekst(400, 400, "totaal terug:", 30, vet=True)
vraag(p, 560, 405, 50)
kv("Je leent 3.000 euro en betaalt 36 maanden", "lening-36-maanden")

p = prent("machine-losse-kap", "Een machine op het werk waarvan de beschermkap los hangt, zodat je bij de draaiende delen kan")
p.lijn(0, 440, 800, 440, DONKER, 4)
p.rect(200, 180, 400, 260, LICHTGRIJS, DONKER, 8, 4)
p.cirkel(400, 290, 70, "#ffffff", DONKER, 4)
for a in range(0, 360, 45):
    import math
    p.lijn(400, 290, 400 + 60 * math.cos(math.radians(a)), 290 + 60 * math.sin(math.radians(a)), GRIJS, 4)
p.svg('<g transform="rotate(28 330 200)">')
p.rect(320, 190, 180, 50, GEEL, DONKER, 6, 3)
p.svg("</g>")
p.rect(220, 380, 60, 40, ROOD, DONKER, 6, 3)
mens(p, 700, 440, 2.8)
p.tekst(400, 120, "kap los", 28, vet=True, kleur=ROOD)
kv("Een machine heeft een losse kap", "machine-losse-kap")
