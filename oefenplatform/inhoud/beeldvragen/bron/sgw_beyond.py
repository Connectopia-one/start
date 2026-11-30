"""Beelden bij gewone vragen van sociale en gedragswetenschappen 🌌 Beyond doorstroom.

Zelf getekend. Het beeld toont de situatie uit de vraag; het begrip of de
theorie staat er nooit op.
"""
from teken import (Prent, mens, huis, DONKER, GROEN, LICHTGROEN, BLAUW, LICHTBLAUW,
                   ORANJE, ROOD, GEEL, GRIJS, LICHTGRIJS, BRUIN, ZAND, PAARS)
from zoek import koppelaar

MAP = "sgw-beyond"
PRENTEN = []
KOPPELING = []
kv = koppelaar("beyond/sociale-en-gedragswetenschappen.json", KOPPELING)


def prent(naam, wat):
    p = Prent(naam, wat)
    PRENTEN.append(p)
    return p


kv("Voor het experiment begint, laat een belletje de hond", "biologie-boost/foto-pavlov-hond")

p = prent("boekentas-sticker", "Een kind ruimt zijn boekentas op en krijgt een sticker met een ster op een kaart")
p.rect(60, 300, 200, 150, BLAUW, DONKER, 18, 4)
p.pad("M100,300 Q160,230 220,300", "none", DONKER, 6)
for i, kl in enumerate((ROOD, GEEL, GROEN)):
    p.rect(90 + i * 45, 255, 35, 70, kl, DONKER, 3, 2)
mens(p, 380, 450, 3.4)
p.rect(500, 90, 260, 260, "#ffffff", DONKER, 10, 3)
for r in range(3):
    for c in range(4):
        x, y = 530 + c * 60, 120 + r * 75
        p.cirkel(x + 20, y + 25, 22, GEEL if r * 4 + c < 6 else "#ffffff", DONKER, 2)
p.tekst(630, 400, "elke dag een sticker", 26, vet=True)
kv("Sofie krijgt een sticker", "boekentas-sticker")

p = prent("blokjes-en-letters", "Links rekent een kind met echte blokjes 3 + 2; rechts staat de som a + b op een blad")
for i in range(3):
    p.rect(60 + i * 60, 330, 54, 54, ROOD, DONKER, 4, 3)
p.tekst(260, 368, "+", 44, vet=True)
for i in range(2):
    p.rect(300 + i * 60, 330, 54, 54, BLAUW, DONKER, 4, 3)
p.tekst(220, 450, "lukt", 28, vet=True, kleur=GROEN)
p.rect(480, 150, 260, 220, "#ffffff", DONKER, 6, 3)
p.tekst(610, 280, "a + b", 56, vet=True)
p.tekst(610, 450, "loopt vast", 28, vet=True, kleur=ROOD)
p.tekst(400, 70, "kind van negen", 30, vet=True)
kv("Een kind van negen kan heel goed rekenen met echte blokjes", "blokjes-en-letters")

p = prent("vader-nachtdienst", "Een vader vertrekt 's avonds naar zijn nachtdienst terwijl zijn zoon thuis aan tafel zit")
p.rect(0, 0, 800, 500, "#2a2f4a", "none", 0, 0)
p.cirkel(690, 80, 40, "#fff3c4", "none", 0)
p.rect(60, 160, 380, 300, "#f3e3c3", DONKER, 0, 4)
p.veelhoek([(40, 160), (250, 40), (460, 160)], ROOD, DONKER, 4)
p.rect(110, 230, 120, 100, GEEL, DONKER, 0, 3)
mens(p, 170, 330, 1.4)
p.rect(330, 330, 70, 130, BRUIN, DONKER, 0, 3)
mens(p, 560, 460, 3.0, "#d9dde3")
p.rect(600, 360, 50, 40, LICHTGRIJS, DONKER, 4, 2)
p.pijl(620, 470, 760, 470, "#ffffff", 4)
p.tekst(600, 180, "nachtdienst", 28, vet=True, kleur="#ffffff")
kv("De vader van Tom krijgt op zijn werk nachtdienst", "vader-nachtdienst")

p = prent("pianist-publiek", "Een pianist speelt op een podium voor een zaal vol publiek")
p.rect(0, 330, 800, 30, BRUIN, DONKER, 0, 3)
p.pad("M300,200 L560,200 Q600,200 600,240 L600,300 L300,300 Z", DONKER, DONKER, 3)
p.rect(300, 240, 300, 22, "#ffffff", DONKER, 0, 2)
for x in range(305, 600, 16):
    p.rect(x, 240, 8, 13, DONKER, DONKER, 0, 0)
for x in (320, 580):
    p.lijn(x, 300, x, 330, DONKER, 6)
mens(p, 250, 330, 2.4)
for r in range(2):
    for c in range(10):
        p.cirkel(60 + c * 75 + r * 35, 410 + r * 50, 18, GRIJS if (r + c) % 2 else LICHTGRIJS, DONKER, 2)
p.tekst(400, 80, "voor publiek", 34, vet=True)
kv("Een gevorderde pianist speelt beter voor publiek", "pianist-publiek")

p = prent("rood-licht-oversteken", "Een rood voetgangerslicht; iedereen steekt toch over en een toerist met een kaart twijfelt")
p.rect(0, 280, 800, 140, "#9e9e9e", "none", 0, 0)
for x in range(40, 800, 70):
    p.rect(x, 290, 40, 120, "#ffffff", "none", 0, 0)
p.rect(80, 60, 70, 140, DONKER, DONKER, 8, 1)
p.cirkel(115, 100, 24, ROOD, ROOD, 1)
p.cirkel(115, 160, 24, "#3a3a3a", "none", 0)
p.lijn(115, 200, 115, 280, DONKER, 8)
for x in (300, 400, 500, 600):
    mens(p, x, 390, 2.0)
mens(p, 720, 470, 2.4, BLAUW)
p.rect(740, 380, 50, 36, "#fff3c4", DONKER, 2, 2)
p.tekst(660, 90, "vreemde stad", 28, vet=True)
kv("Je staat in een vreemde stad", "rood-licht-oversteken")

p = prent("twee-vrienden-na-fuif", "Twee vrienden na dezelfde drukke fuif: de ene heeft een volle batterij, de andere een lege")
p.rect(0, 0, 800, 120, "#2a2f4a", "none", 0, 0)
for x, kl in ((80, ROOD), (200, GEEL), (320, BLAUW), (460, GROEN), (600, PAARS), (720, ORANJE)):
    p.cirkel(x, 60, 18, kl, "none", 0)
p.tekst(400, 160, "na de fuif", 30, vet=True)
mens(p, 220, 440, 3.4)
mens(p, 580, 440, 3.4, GRIJS)
for x, vol, kl in ((320, 4, GROEN), (680, 0, ROOD)):
    p.rect(x - 30, 230, 60, 110, "#ffffff", DONKER, 6, 4)
    p.rect(x - 12, 218, 24, 14, DONKER, DONKER, 2, 1)
    for i in range(vol):
        p.rect(x - 22, 314 - i * 25, 44, 20, kl, "none", 2, 0)
    if not vol:
        p.rect(x - 22, 314, 44, 20, "#ffffff", ROOD, 2, 2)
kv("Twee vrienden komen van een drukke fuif", "twee-vrienden-na-fuif")

p = prent("avondritueel-peuter", "Elke avond dezelfde drie stappen: tanden poetsen, pyjama aan, voorlezen")
for i, t in enumerate(("1. tanden", "2. pyjama", "3. boekje")):
    x = 60 + i * 250
    p.rect(x, 120, 200, 220, "#ffffff", DONKER, 14, 4)
    p.tekst(x + 100, 390, t, 28, vet=True)
    if i < 2:
        p.pijl(x + 205, 230, x + 245, 230, DONKER, 4)
p.rect(110, 200, 100, 22, BLAUW, DONKER, 6, 3)
p.rect(110, 180, 30, 26, "#ffffff", DONKER, 3, 2)
p.pad("M330,180 L370,160 L410,160 L450,180 L430,210 L420,200 L420,300 L360,300 L360,200 L350,210 Z", LICHTBLAUW, DONKER, 3)
p.pad("M580,170 L650,190 L720,170 L720,290 L650,310 L580,290 Z", GEEL, DONKER, 3)
p.lijn(650, 190, 650, 310, DONKER, 3)
p.tekst(400, 70, "elke avond", 30, vet=True)
kv("Een ouder laat een peuter elke avond", "avondritueel-peuter")

p = prent("auto-snijdt-af", "Een auto snijdt een andere auto af op de autosnelweg")
p.rect(0, 150, 800, 260, "#9e9e9e", "none", 0, 0)
for x in range(20, 800, 120):
    p.rect(x, 275, 60, 8, "#ffffff", "none", 0, 0)
p.rect(120, 300, 200, 70, BLAUW, DONKER, 16, 3)
p.pad("M160,300 L190,260 L270,260 L290,300 Z", LICHTBLAUW, DONKER, 3)
p.tekst(220, 450, "jij", 30, vet=True, kleur=BLAUW)
p.svg('<g transform="rotate(10 470 260)">')
p.rect(380, 220, 200, 70, ROOD, DONKER, 16, 3)
p.pad("M420,220 L450,180 L530,180 L550,220 Z", "#f4c7c3", DONKER, 3)
p.svg("</g>")
p.pad("M300,240 Q380,300 470,320", "none", ROOD, 5, 'stroke-dasharray="10 8"')
p.tekst(560, 120, "wat denk je?", 30, vet=True)
kv("Iemand rijdt je voorbij en snijdt je af", "auto-snijdt-af")
