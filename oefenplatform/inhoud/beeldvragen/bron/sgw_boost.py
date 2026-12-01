"""Beelden bij gewone vragen van sociale en gedragswetenschappen 🚀 Boost doorstroom.

Zelf getekend. Het beeld toont de situatie uit de vraag; het begrip staat er
nooit op.
KOPPELING: (hoofdstuktitel, vraagnummer vanaf 0, beeldnaam).
"""
from teken import (Prent, mens, huis, DONKER, GROEN, LICHTGROEN, BLAUW, LICHTBLAUW,
                   ORANJE, ROOD, GEEL, GRIJS, LICHTGRIJS, BRUIN, ZAND, PAARS)

MAP = "sgw-boost"
T = lambda s, n: f"{s} — deel {n}"  # noqa: E731
PRENTEN = []


def prent(naam, wat):
    p = Prent(naam, wat)
    PRENTEN.append(p)
    return p


def wolk(p, x, y, b, h, t, g=26):
    p.rect(x, y, b, h, "#ffffff", DONKER, 22, 3)
    p.veelhoek([(x + 40, y + h - 2), (x + 30, y + h + 30), (x + 70, y + h - 2)], "#ffffff", DONKER, 3)
    p.rect(x + 36, y + h - 4, 30, 6, "#ffffff", "none", 0, 0)
    p.tekst(x + b / 2, y + h / 2 + 9, t, g, vet=True)


# --- An, Bo, Cis -------------------------------------------------------------
p = prent("an-bo-cis", "Drie kinderen naast elkaar: An is groter dan Bo, Bo is groter dan Cis")
p.lijn(80, 430, 720, 430, DONKER, 3)
for x, k, n, kl in ((220, 3.0, "An", BLAUW), (400, 2.5, "Bo", GROEN), (580, 2.0, "Cis", ORANJE)):
    mens(p, x, 430, k, kl)
    p.tekst(x, 475, n, 30, vet=True)
p.tekst(310, 390, ">", 56, vet=True, kleur=ROOD)
p.tekst(490, 390, ">", 56, vet=True, kleur=ROOD)

# --- bedrijf met tweehonderd werknemers ---------------------------------------
p = prent("bedrijf-200", "Een groot bedrijfsgebouw met een bord '200 werknemers' en een rij mensen die binnengaan")
p.lijn(30, 440, 770, 440, DONKER, 3)
p.rect(240, 120, 480, 320, "#d8d3c4", DONKER, 0, 3)
for r in range(4):
    for c in range(8):
        p.rect(262 + c * 57, 140 + r * 62, 36, 38, LICHTBLAUW, DONKER, 0, 2)
p.rect(450, 380, 60, 60, BRUIN, DONKER, 0, 2)
p.rect(300, 70, 360, 46, "#ffffff", DONKER, 8, 3)
p.tekst(480, 102, "200 werknemers", 28, vet=True)
for i in range(6):
    mens(p, 60 + i * 55, 440, 1.2, (DONKER, GRIJS)[i % 2])

# --- buren organiseren een straatfeest ------------------------------------------
p = prent("buren-feest", "Een straat met huizen, een slinger met vlaggetjes en buren die samen tafels klaarzetten")
p.lijn(20, 430, 780, 430, DONKER, 3)
for i, x in enumerate((40, 190, 340, 490, 640)):
    huis(p, x, 300, 120, ("#f3e3c3", "#e6e2d6", "#f0d9c0", "#e3ead6", "#f3e3c3")[i])
p.pad("M60,250 Q400,330 740,250", "none", DONKER, 2)
for i in range(13):
    t = i / 12
    x = (1 - t) ** 2 * 60 + 2 * (1 - t) * t * 400 + t ** 2 * 740
    y = (1 - t) ** 2 * 250 + 2 * (1 - t) * t * 330 + t ** 2 * 250
    p.veelhoek([(x - 12, y), (x + 12, y), (x, y + 26)], (ROOD, GEEL, BLAUW, GROEN)[i % 4], DONKER, 1)
p.rect(230, 360, 340, 16, BRUIN, DONKER, 2, 2)
p.lijn(250, 376, 250, 420, BRUIN, 6)
p.lijn(550, 376, 550, 420, BRUIN, 6)
for x, k in ((170, 1.4), (210, 1.2), (600, 1.4), (650, 1.3), (700, 1.4)):
    mens(p, x, 430, k)

# --- vlag en logo --------------------------------------------------------------
p = prent("vlag-logo", "Links een vlag aan een mast, rechts een logo van een sportclub")
p.lijn(160, 450, 160, 70, DONKER, 6)
p.rect(162, 80, 210, 140, "#ffffff", DONKER, 0, 3)
p.rect(162, 80, 70, 140, DONKER, "none", 0, 0)
p.rect(232, 80, 70, 140, GEEL, "none", 0, 0)
p.rect(302, 80, 70, 140, ROOD, "none", 0, 0)
p.rect(162, 80, 210, 140, "none", DONKER, 0, 3)
p.cirkel(580, 250, 130, GROEN, DONKER, 4)
p.cirkel(580, 250, 100, "#ffffff", GROEN, 3)
p.veelhoek([(580, 175), (600, 230), (655, 230), (612, 262), (628, 318), (580, 285), (532, 318), (548, 262), (505, 230), (560, 230)], GEEL, DONKER, 3)
p.tekst(580, 420, "SC ZUIDERPARK", 26, vet=True, kleur=GROEN)

# --- goed rekenen maar zegt 'ik kan het niet' -----------------------------------
p = prent("toets-9-op-10", "Een rekentoets met 9 op 10 en een leerling die zegt: ik kan niks van rekenen")
p.rect(90, 90, 300, 360, "#ffffff", DONKER, 6, 3)
p.tekst(240, 140, "Rekentoets", 30, vet=True)
for i in range(5):
    y = 190 + i * 40
    p.lijn(120, y, 300, y, GRIJS, 3)
    p.pad(f"M320,{y-10} l10,12 l20,-22", "none", GROEN, 5)
p.cirkel(320, 410, 34, "#ffffff", ROOD, 4)
p.tekst(320, 420, "9/10", 24, vet=True, kleur=ROOD)
mens(p, 560, 450, 2.4)
wolk(p, 430, 70, 330, 90, "Ik kan niks van rekenen.", 25)

GRO = "Sociale groepen en de typologie van Merton"
PIA = "De cognitieve ontwikkeling volgens Piaget"
CUL = "Cultuur en cultuuruitingen"
ZEL = "Het zelfconcept: zelfbeeld en zelfwaardering"
KOPPELING = [
    (T(PIA, 2), 3, "an-bo-cis"),
    (T(GRO, 1), 3, "bedrijf-200"),
    (T(GRO, 1), 16, "buren-feest"),
    (T(CUL, 1), 5, "vlag-logo"),
    (T(ZEL, 1), 5, "toets-9-op-10"),
    (T(CUL, 2), 8, "foto-skaters"),
]

# eigen beeld van Connectopia, gemaakt met AI (Kim, 1/12)
FOTOS = {"foto-skaters": "Een groep skaters in een skatepark"}
