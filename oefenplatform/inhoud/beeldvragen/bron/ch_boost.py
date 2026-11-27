"""Beelden bij gewone vragen van chemie 🚀 Boost doorstroom.

Allemaal zelf getekend: deeltjesmodellen, opstellingen, structuurformules,
schema's. Het beeld steunt de vraag, maar zet het antwoord er niet letterlijk op.
KOPPELING: (hoofdstuktitel, vraagnummer vanaf 0, beeldnaam).
"""
import math
import random
from teken import (Prent, molecuul, KLEUR_ATOOM as K, DONKER, GROEN, LICHTGROEN, BLAUW, LICHTBLAUW,
                   ORANJE, ROOD, GEEL, GRIJS, LICHTGRIJS, BRUIN, ZAND, PAARS)

MAP = "chemie-boost"
T = lambda s, n: f"{s} — deel {n}"  # noqa: E731
MEN = "Mengsels, zuivere stoffen en scheidingstechnieken"
ENK = "Enkelvoudige en samengestelde stoffen"
REA = "Chemische reacties en energie"
ATO = "De bouw van atomen en ionen"
PSE = "Het periodiek systeem der elementen"
BIN = "Chemische bindingen en roosters"
ANO = "Anorganische stofklassen en naamgeving"
ORG = "Organische stoffen en de alkanen"
WAT = "Stoffen in water: polariteit, oplossen en pH"
NEE = "Neerslag-, gas-, neutralisatie- en redoxreacties"
MOL = "Rekenen met mol, massa en concentratie"
VEI = "Veilig werken, meten en onderzoek"

PRENTEN = []


def prent(naam, wat):
    p = Prent(naam, wat)
    PRENTEN.append(p)
    return p


def beker(p, x, y, b=160, h=200, vulhoogte=140, vul=LICHTBLAUW):
    """Bekerglas met de linkeronderhoek op (x, y)."""
    if vulhoogte:
        p.rect(x + 3, y - vulhoogte, b - 6, vulhoogte - 3, vul, "none", 0, 0)
    p.pad(f"M {x-8} {y-h} L {x} {y-h+8} L {x} {y} L {x+b} {y} L {x+b} {y-h+8}", "none", DONKER, 4)
    for i in range(1, 4):
        p.lijn(x + b - 30, y - i * h / 4, x + b - 8, y - i * h / 4, DONKER, 2)


def atoom(p, x, y, t, r=None):
    r = r or (20 if t == "H" else 28)
    molecuul(p, [(x, y, t, K.get(t, LICHTGRIJS), r)])


# --- mengsels -------------------------------------------------------------------
p = prent("deeltjes-stof-mengsel", "Deeltjesmodel: links een doos met één soort deeltjes, rechts een doos met twee soorten deeltjes door elkaar")
random.seed(2)
for x0, titel, soorten in ((40, "zuivere stof", 1), (430, "mengsel", 2)):
    p.rect(x0, 80, 330, 330, "#ffffff", DONKER, 10, 4)
    p.tekst(x0 + 165, 55, titel, 28, vet=True)
    for r_ in range(5):
        for c in range(5):
            x = x0 + 45 + c * 60 + random.uniform(-8, 8)
            y = 125 + r_ * 60 + random.uniform(-8, 8)
            if soorten == 1 or (r_ * 5 + c) % 3:
                molecuul(p, [(x - 9, y, "", BLAUW, 14), (x + 9, y, "", BLAUW, 14)], [(0, 1, 1)])
            else:
                molecuul(p, [(x, y, "", ORANJE, 18)])

p = prent("suspensie-sap", "Glas vruchtensap waarin de stukjes pulp langzaam naar de bodem zakken")
beker(p, 300, 450, 200, 330, 290, "#f6c56b")
random.seed(5)
for i in range(45):
    y = random.uniform(200, 430) if i < 20 else random.uniform(400, 440)
    p.ellips(random.uniform(320, 480), y, 7, 4, ORANJE, BRUIN, 1)
for x in (560, 600):
    p.pijl(x, 200, x, 400, GRIJS, 4)
p.tekst(580, 440, "na een tijdje", 22, kleur=GRIJS)

p = prent("destillatie", "Opstelling voor destilleren: een kolf op een brander, een liebigkoeler met koelwater, en een opvangbeker")
p.cirkel(170, 300, 75, "#ffffff", DONKER, 4)
p.pad("M 100 320 A 75 75 0 0 0 240 320 Z", LICHTBLAUW, "none", 0)
p.rect(155, 160, 30, 70, "#ffffff", DONKER, 3)
p.rect(160, 120, 20, 40, GRIJS, DONKER, 0, 2)
p.tekst(170, 110, "thermometer", 20, kleur=GRIJS)
p.rect(150, 410, 40, 60, GRIJS, DONKER, 0, 2)
p.svg('<path d="M170 405 C 150 390, 160 375, 170 360 C 180 375, 190 390, 170 405 Z" fill="#3b6fa0"/>')
p.pad("M 185 190 L 600 330", "none", DONKER, 18)
p.pad("M 185 190 L 600 330", "none", "#ffffff", 10)
p.svg('<path d="M 290 195 L 590 295 L 570 355 L 270 255 Z" fill="#bcd6ee" fill-opacity="0.7" stroke="#24331b" stroke-width="3"/>')
p.pijl(560, 395, 560, 340, BLAUW, 4)
p.pijl(310, 210, 310, 160, BLAUW, 4)
p.tekst(480, 425, "koud water in", 20, kleur=BLAUW)
p.tekst(310, 145, "water uit", 20, kleur=BLAUW)
p.tekst(450, 230, "liebigkoeler", 24, kleur=DONKER, vet=True)
beker(p, 610, 470, 120, 120, 40)
p.svg('<circle cx="610" cy="345" r="5" fill="#3b6fa0"/><circle cx="612" cy="365" r="4" fill="#3b6fa0"/>')

p = prent("filtreren", "Opstelling voor filtreren: een trechter met filtreerpapier, de vaste stof blijft liggen, de vloeistof loopt in de erlenmeyer")
p.pad("M 280 80 L 520 80 L 420 230 L 380 230 Z", "#ffffff", DONKER, 4)
p.pad("M 300 92 L 500 92 L 410 222 L 390 222 Z", "#f4f1e6", GRIJS, 2)
random.seed(1)
for i in range(30):
    p.cirkel(random.uniform(370, 430), random.uniform(170, 215), 5, BRUIN, BRUIN, 1)
p.rect(388, 230, 24, 80, "#ffffff", DONKER, 0, 4)
p.pad("M 330 470 L 470 470 L 425 340 L 425 300 L 375 300 L 375 340 Z", "#ffffff", DONKER, 4)
p.pad("M 336 465 L 464 465 L 446 412 L 354 412 Z", LICHTBLAUW, "none", 0)
p.svg('<circle cx="400" cy="330" r="5" fill="#3b6fa0"/><circle cx="400" cy="352" r="5" fill="#3b6fa0"/>')
p.pijl(600, 190, 440, 195, DONKER, 4)
p.tekst(610, 180, "zand dat op het", 22, "start")
p.tekst(610, 208, "filter blijft liggen", 22, "start")
p.pijl(600, 440, 470, 440, DONKER, 4)
p.tekst(610, 448, "?", 34, "start", ROOD, True)
p.pijl(200, 110, 300, 110, DONKER, 4)
p.tekst(190, 118, "filtreerpapier", 22, "end")

# --- enkelvoudig / samengesteld -------------------------------------------------
p = prent("ozon", "Een molecule ozon: drie zuurstofatomen aan elkaar")
molecuul(p, [(280, 280, "O", ROOD, 50), (400, 200, "O", ROOD, 50), (520, 280, "O", ROOD, 50)], [(0, 1, 1), (1, 2, 2)])
p.tekst(400, 420, "O₃", 44, vet=True)

p = prent("twee-watermoleculen", "Twee watermoleculen naast elkaar, met de formule 2 H₂O")
for x0 in (230, 560):
    molecuul(p, [(x0 - 70, 270, "H", "#ffffff", 30), (x0, 220, "O", ROOD, 46), (x0 + 70, 270, "H", "#ffffff", 30)], [(0, 1, 1), (1, 2, 1)])
p.tekst(400, 420, "2 H₂O", 50, vet=True)

p = prent("grafiet-diamant", "De bouw van grafiet (vlakke lagen zeshoeken boven elkaar) en van diamant (elk atoom vast aan vier buren in alle richtingen)")
for laag_y in (120, 230, 340):
    for i in range(4):
        cx, cy = 70 + i * 70, laag_y + (i % 2) * 18
        pts = [(cx + 34 * math.cos(math.radians(a)), cy + 16 * math.sin(math.radians(a))) for a in range(0, 360, 60)]
        for k in range(6):
            p.lijn(*pts[k], *pts[(k + 1) % 6], DONKER, 3)
        for x, y in pts:
            p.cirkel(x, y, 7, GRIJS, DONKER, 1)
for y in (170, 280):
    p.lijn(180, y, 180, y + 25, GRIJS, 2, True)
p.tekst(185, 450, "grafiet", 30, vet=True)
# diamant: tetraëders
pos = [(560, 120), (500, 200), (620, 200), (560, 250), (440, 280), (680, 280), (500, 360), (620, 360), (560, 420)]
for a, b in ((0, 1), (0, 2), (0, 3), (1, 3), (2, 3), (1, 4), (2, 5), (3, 6), (3, 7), (4, 6), (5, 7), (6, 8), (7, 8)):
    p.lijn(*pos[a], *pos[b], DONKER, 4)
for x, y in pos:
    p.cirkel(x, y, 13, GRIJS, DONKER, 2)
p.tekst(560, 475, "diamant", 30, vet=True)

# --- reacties en energie ---------------------------------------------------------
p = prent("balans-gesloten-fles", "Een gesloten fles op een weegschaal vóór en na een reactie erin")
for x0, titel, kleur in ((60, "voor de reactie", LICHTBLAUW), (440, "na de reactie", "#f2c6c0")):
    p.rect(x0, 380, 300, 50, LICHTGRIJS, DONKER, 8, 3)
    p.rect(x0 + 90, 395, 120, 26, "#ffffff", DONKER, 4, 2)
    p.tekst(x0 + 150, 417, "250,0 g" if x0 == 60 else "? g", 22, vet=True)
    p.pad(f"M {x0+110} 380 L {x0+190} 380 L {x0+190} 260 L {x0+170} 230 L {x0+170} 190 L {x0+130} 190 L {x0+130} 230 L {x0+110} 260 Z", kleur, DONKER, 4)
    p.rect(x0 + 124, 170, 52, 24, BRUIN, DONKER, 4, 2)
    p.tekst(x0 + 150, 120, titel, 26, vet=True)
p.svg('<g fill="#ffffff" stroke="#24331b"><circle cx="610" cy="300" r="7"/><circle cx="590" cy="330" r="6"/><circle cx="615" cy="350" r="5"/></g>')

p = prent("kaars-weegschaal", "Een brandende kaars op een weegschaal, met gassen die vrijkomen en wegstromen in de lucht")
p.rect(250, 400, 300, 50, LICHTGRIJS, DONKER, 8, 3)
p.rect(340, 410, 120, 28, "#ffffff", DONKER, 4, 2)
p.tekst(400, 433, "48,6 g", 22, vet=True)
p.rect(370, 240, 60, 160, "#f6efd9", DONKER, 4, 3)
p.lijn(400, 240, 400, 222, DONKER, 3)
p.svg('<path d="M400 160 C 380 190, 385 215, 400 222 C 415 215, 420 190, 400 160 Z" fill="#e8c547" stroke="#b5651d" stroke-width="3"/>')
for x, t in ((330, "CO₂"), (470, "H₂O")):
    p.boogpijl(f"M 400 150 C {x} 120, {x} 90, {x + (x - 400)} 50", GRIJS, 4)
    p.tekst(x + (x - 400) * 1.3, 90, t, 26, vet=True, kleur=GRIJS)


def energiediagram(p, as_label, pijl_label):
    L, R, Tp, O = 120, 720, 50, 420
    p.lijn(L, O, R, O, DONKER, 3)
    p.pijl(L, O, L, Tp, DONKER, 3)
    p.tekst(L - 20, Tp + 120, as_label, 26, "end", ROOD if as_label == "?" else DONKER, True)
    p.tekst(R, O + 40, "reactieverloop →", 24, "end")
    p.lijn(170, 150, 300, 150, BLAUW, 6)
    p.tekst(235, 135, "reagentia", 24, kleur=BLAUW, vet=True)
    p.pad("M 300 150 C 360 150, 380 90, 420 90 C 470 90, 480 320, 560 320", "none", GRIJS, 3, 'stroke-dasharray="8 6"')
    p.lijn(560, 320, 690, 320, ORANJE, 6)
    p.tekst(625, 360, "reactieproducten", 24, kleur=ORANJE, vet=True)
    p.lijn(620, 150, 690, 150, GRIJS, 2, True)
    p.pijl(655, 155, 655, 312, DONKER, 4)
    if pijl_label:
        p.tekst(675, 245, pijl_label, 30, "start", ROOD, True)


p = prent("energiediagram-as", "Energiediagram van een reactie waarbij de naam van de verticale as ontbreekt")
energiediagram(p, "?", "")
p = prent("energiediagram-verschil", "Energiediagram van een reactie met een pijl tussen het niveau van de reagentia en dat van de reactieproducten")
energiediagram(p, "energie", "?")


def thermometer(p, x, waarde, label):
    p.rect(x - 14, 80, 28, 300, "#ffffff", DONKER, 14, 3)
    p.cirkel(x, 400, 28, ROOD, DONKER, 3)
    hoog = 380 - (waarde - 10) / 30 * 280
    p.rect(x - 7, hoog, 14, 390 - hoog, ROOD, "none", 0, 0)
    for t in range(10, 41, 5):
        y = 380 - (t - 10) / 30 * 280
        p.lijn(x + 14, y, x + 30, y, DONKER, 2)
        p.tekst(x + 36, y + 7, str(t), 20, "start")
    p.tekst(x, 470, label, 24, vet=True)


p = prent("thermometers-20-34", "Twee thermometers: bij de start van de reactie 20 °C, op het einde 34 °C")
thermometer(p, 230, 20, "start")
thermometer(p, 560, 34, "na de reactie")
p.pijl(330, 240, 470, 240, DONKER, 4)
p.tekst(400, 50, "°C", 28, vet=True)

# --- atoombouw ---------------------------------------------------------------------
p = prent("atoommodel", "Een atoommodel: een kern met twee soorten deeltjes (rood en grijs) en kleinere deeltjes in een wolk eromheen")
p.cirkel(400, 250, 200, "#eef5fb", BLAUW, 2, 'stroke-dasharray="8 8"')
random.seed(3)
kern = [(400, 240), (420, 255), (385, 262), (410, 230), (395, 280), (425, 275), (380, 240), (405, 258)]
for i, (x, y) in enumerate(kern):
    p.cirkel(x, y, 16, ROOD if i % 2 == 0 else GRIJS, DONKER, 2)
for a in (20, 110, 200, 290):
    x, y = 400 + 150 * math.cos(math.radians(a)), 250 + 150 * math.sin(math.radians(a))
    p.cirkel(x, y, 9, BLAUW, DONKER, 1)
p.cirkel(640, 110, 14, ROOD, DONKER, 2)
p.cirkel(640, 160, 14, GRIJS, DONKER, 2)
p.cirkel(640, 210, 9, BLAUW, DONKER, 1)
for y, t in ((118, "deeltje 1"), (168, "deeltje 2"), (218, "deeltje 3")):
    p.tekst(665, y, t, 22, "start")

p = prent("kern-stadion", "Schaalbeeld: als een atoom zo groot was als een voetbalstadion, was de kern een knikker in het midden")
p.ellips(400, 260, 340, 190, LICHTGROEN, GROEN, 4)
p.ellips(400, 260, 280, 140, "#8db86a", GROEN, 3)
p.lijn(400, 120, 400, 400, "#ffffff", 3)
p.cirkel(400, 260, 50, "none", "#ffffff", 3)
p.cirkel(400, 260, 6, ROOD, DONKER, 1)
p.pijl(560, 110, 410, 250, ROOD, 4)
p.tekst(570, 100, "knikker = kern", 26, "start", ROOD, True)
p.tekst(400, 490, "het hele stadion = het atoom", 26, vet=True)


def bohr(p, cx, cy, protonen, schillen, r0=60, stap=55, leeg=0, kleur=BLAUW, kern_t=None):
    p.cirkel(cx, cy, 34, "#f2c6c0", DONKER, 3)
    p.tekst(cx, cy + 9, kern_t or f"{protonen}+", 26, vet=True)
    for i, n in enumerate(schillen):
        r = r0 + i * stap
        p.cirkel(cx, cy, r, "none", GRIJS, 2)
        totaal = n + (leeg if i == len(schillen) - 1 else 0)
        for k in range(totaal):
            a = math.radians(-90 + k * 360 / max(totaal, 1))
            x, y = cx + r * math.cos(a), cy + r * math.sin(a)
            if k < n:
                p.cirkel(x, y, 10, kleur, DONKER, 1)
            else:
                p.cirkel(x, y, 10, "#ffffff", ROOD, 3, 'stroke-dasharray="4 3"')


p = prent("bohr-aluminium", "Schillenmodel van een aluminiumatoom: een kern met 13 protonen en 13 elektronen verdeeld over drie schillen")
bohr(p, 400, 250, 13, [2, 8, 3], 70, 65)
p.tekst(40, 60, "Al", 40, "start", vet=True)

p = prent("bohr-zuurstof", "Schillenmodel van een zuurstofatoom met zes elektronen in de buitenste schil en twee lege plaatsjes")
bohr(p, 400, 250, 8, [2, 6], 85, 95, leeg=2)
p.tekst(40, 60, "O", 40, "start", vet=True)
p.cirkel(620, 430, 10, "#ffffff", ROOD, 3, 'stroke-dasharray="4 3"')
p.tekst(640, 438, "plaats vrij", 22, "start", ROOD)

p = prent("bohr-natrium", "Schillenmodel van een natriumatoom: twee, acht en één elektron")
bohr(p, 400, 250, 11, [2, 8, 1], 70, 65)
p.tekst(40, 60, "Na", 40, "start", vet=True)


def mini_pse(p, kleur_kolom=None, kleur_rij=None):
    x0, y0, s = 70, 70, 34
    vakken = []
    for rij in range(7):
        for kol in range(18):
            if rij == 0 and kol not in (0, 17):
                continue
            if rij in (1, 2) and 2 <= kol <= 11:
                continue
            vakken.append((rij, kol))
    for rij, kol in vakken:
        vul = "#ffffff"
        if kleur_kolom is not None and kol == kleur_kolom:
            vul = GEEL
        if kleur_rij is not None and rij == kleur_rij:
            vul = LICHTGROEN
        p.rect(x0 + kol * (s + 3), y0 + rij * (s + 3), s, s, vul, DONKER, 3, 2)
    return x0, y0, s


p = prent("pse-kolom", "Schets van het periodiek systeem waarin één verticale kolom geel gekleurd is")
mini_pse(p, kleur_kolom=1)
p = prent("pse-rij", "Schets van het periodiek systeem waarin één horizontale rij groen gekleurd is")
mini_pse(p, kleur_rij=3)

# --- bindingen -----------------------------------------------------------------------
p = prent("lewis-ammoniak", "Lewisstructuur van ammoniak: een stikstofatoom met drie streepjes naar waterstof en één los streepje bovenaan")
p.tekst(400, 290, "N", 90, vet=True, kleur=BLAUW)
for x2, y2 in ((230, 350), (570, 350), (400, 440)):
    p.lijn(400 + (x2 - 400) * 0.25, 270 + (y2 - 270) * 0.25 + 10, 400 + (x2 - 400) * 0.75, 270 + (y2 - 270) * 0.75, DONKER, 6)
    p.tekst(x2, y2 + 25, "H", 70, vet=True)
p.lijn(370, 165, 430, 165, DONKER, 6)

p = prent("metaalrooster", "Een metaalrooster: positieve ionen op een rij, met losse elektronen die er vrij tussen bewegen")
random.seed(8)
for r_ in range(4):
    for c in range(6):
        x, y = 140 + c * 105, 100 + r_ * 100
        p.cirkel(x, y, 34, "#f2c6c0", DONKER, 3)
        p.tekst(x, y + 10, "+", 32, vet=True)
for _ in range(30):
    x, y = random.uniform(100, 700), random.uniform(70, 430)
    p.cirkel(x, y, 7, BLAUW, DONKER, 1)
p.tekst(400, 485, "● elektron", 22, kleur=BLAUW)


def ionrij(p, y, start_plus, verschuif=0):
    for c in range(6):
        x = 150 + c * 100 + verschuif
        plus = (c % 2 == 0) == start_plus
        p.cirkel(x, y, 38, "#f2c6c0" if plus else LICHTBLAUW, DONKER, 3)
        p.tekst(x, y + 11, "+" if plus else "−", 34, vet=True)


p = prent("ionrooster-schuift", "Een ionrooster waarvan de bovenste laag één plaats verschoven is, zodat plus tegenover plus en min tegenover min komt")
ionrij(p, 120, True, 100)
ionrij(p, 215, True)
ionrij(p, 310, False)
p.pijl(40, 120, 120, 120, ROOD, 6)
p.tekst(400, 420, "een tik op de bovenste laag", 26, vet=True)
for x in (350, 450, 550):
    p.tekst(x, 172, "↕", 30, kleur=ROOD, vet=True)

# --- anorganisch -----------------------------------------------------------------------
p = prent("ionen-zout", "Stukje keukenzout in het deeltjesmodel: natriumionen en chloride-ionen om en om")
for r_ in range(4):
    for c in range(6):
        x, y = 150 + c * 100, 90 + r_ * 95
        na = (r_ + c) % 2 == 0
        p.cirkel(x, y, 26 if na else 40, PAARS if na else "#7fb069", DONKER, 3)
        p.tekst(x, y + 9, "Na⁺" if na else "Cl⁻", 22 if na else 26, vet=True, kleur="#ffffff" if na else DONKER)
p.tekst(400, 480, "NaCl", 34, vet=True)

p = prent("ionen-hydroxide", "Natriumhydroxide in het deeltjesmodel: een natriumion en een hydroxide-ion (een zuurstof- en een waterstofatoom samen)")
p.cirkel(230, 250, 50, PAARS, DONKER, 3)
p.tekst(230, 262, "Na⁺", 34, vet=True, kleur="#ffffff")
molecuul(p, [(510, 250, "O", ROOD, 55), (600, 220, "H", "#ffffff", 34)], [(0, 1, 1)])
p.ellips(545, 240, 130, 95, "none", DONKER, 3, 'stroke-dasharray="10 8"')
p.tekst(545, 380, "−", 50, vet=True)

p = prent("bakpoeder-azijn", "Een bekerglas met bakpoeder waarop azijn gegoten wordt: er schuimt een gas op")
beker(p, 290, 450, 220, 250, 90, "#f4f1e6")
random.seed(6)
for _ in range(40):
    p.cirkel(random.uniform(305, 495), random.uniform(260, 400), random.uniform(5, 14), "#ffffff", GRIJS, 2)
p.pad("M 600 60 L 680 60 L 670 160 L 610 160 Z", "#fdf2d0", DONKER, 3)
p.tekst(640, 120, "azijn", 22, vet=True)
p.pad("M 610 160 C 560 190, 510 200, 470 230", "none", "#e8c547", 6)
p.tekst(400, 490, "bakpoeder", 24, vet=True)
p.tekst(200, 150, "gas?", 30, vet=True, kleur=ROOD)

# --- organisch -----------------------------------------------------------------------------
def keten(p, x0, y0, n, dubbel=0, stap=95, oh=False):
    """Structuurformule van een korte keten; dubbel = aantal bindingen tussen C1 en C2."""
    atomen, bind = [], []
    for i in range(n):
        atomen.append((x0 + i * stap, y0, "C", GRIJS, 24))
    for i in range(n - 1):
        bind.append((i, i + 1, dubbel if (i == 0 and dubbel) else 1))
    for i in range(n):
        x = x0 + i * stap
        boven = not (dubbel and i < 2)
        aantal_h = 2 if (dubbel and i < 2 and dubbel == 2) else (1 if dubbel == 3 and i < 2 else 3 if i in (0, n - 1) else 2)
        if dubbel == 2 and i < 2:
            aantal_h = 2 if n == 2 else (2 if i == 0 else 1)
        posities = []
        if aantal_h >= 1:
            posities.append((x, y0 - 70))
        if aantal_h >= 2:
            posities.append((x, y0 + 70))
        if aantal_h >= 3:
            posities.append((x - 70 if i == 0 else x + 70, y0))
        if dubbel and i < 2 and aantal_h == 2 and n == 2:
            posities = [(x + (-50 if i == 0 else 50), y0 - 55), (x + (-50 if i == 0 else 50), y0 + 55)]
        if dubbel == 3:
            posities = [(x - 70 if i == 0 else x + 70, y0)]
        for k, (hx, hy) in enumerate(posities):
            if oh and i == n - 1 and k == len(posities) - 1:
                atomen.append((hx, hy, "O", ROOD, 24))
                bind.append((i, len(atomen) - 1, 1))
                atomen.append((hx + 60, hy, "H", "#ffffff", 17))
                bind.append((len(atomen) - 2, len(atomen) - 1, 1))
            else:
                atomen.append((hx, hy, "H", "#ffffff", 17))
                bind.append((i, len(atomen) - 1, 1))
    molecuul(p, atomen, bind)


p = prent("alkanen-reeks", "Structuurformules van methaan, ethaan en propaan onder elkaar, met hun namen")
p.b, p.h = 800, 500
molecuul(p, [(140, 120, "C", GRIJS, 24), (140, 50, "H", "#ffffff", 17), (140, 190, "H", "#ffffff", 17),
             (70, 120, "H", "#ffffff", 17), (210, 120, "H", "#ffffff", 17)], [(0, 1, 1), (0, 2, 1), (0, 3, 1), (0, 4, 1)])
p.tekst(140, 240, "methaan", 26, vet=True)
keten(p, 450, 120, 2)
p.tekst(497, 240, "ethaan", 26, vet=True)
keten(p, 300, 360, 3)
p.tekst(640, 370, "propaan", 26, "start", vet=True)

p = prent("ethaan-etheen", "Structuurformules van ethaan (enkele binding) en etheen (dubbele binding) naast elkaar")
keten(p, 160, 230, 2)
p.tekst(210, 400, "ethaan", 30, vet=True)
keten(p, 550, 230, 2, dubbel=2)
p.tekst(600, 400, "etheen", 30, vet=True)

p = prent("methanol-ethanol", "Structuurformules van methanol en ethanol naast elkaar: ze lijken erg op elkaar")
molecuul(p, [(200, 230, "C", GRIJS, 24), (200, 160, "H", "#ffffff", 17), (200, 300, "H", "#ffffff", 17),
             (130, 230, "H", "#ffffff", 17), (270, 230, "O", ROOD, 24), (330, 230, "H", "#ffffff", 17)],
         [(0, 1, 1), (0, 2, 1), (0, 3, 1), (0, 4, 1), (4, 5, 1)])
p.tekst(230, 400, "methanol", 30, vet=True)
keten(p, 470, 230, 2, oh=True)
p.tekst(560, 400, "ethanol", 30, vet=True)

# --- water en pH ------------------------------------------------------------------------------
p = prent("watermolecule-hoek", "Een watermolecule: het zuurstofatoom in het midden en de twee waterstofatomen schuin naar onder, in een hoek")
molecuul(p, [(260, 330, "H", "#ffffff", 46), (400, 200, "O", ROOD, 80), (540, 330, "H", "#ffffff", 46)], [(0, 1, 1), (1, 2, 1)])
p.pad("M 330 265 A 100 100 0 0 0 470 265", "none", GRIJS, 3, 'stroke-dasharray="6 5"')
p.tekst(400, 320, "104,5°", 24, kleur=GRIJS)

p = prent("olie-op-water", "Een bekerglas met een laag olie bovenop het water, met de deeltjes van elk apart getekend")
beker(p, 200, 460, 220, 340, 300, LICHTBLAUW)
p.rect(203, 160, 214, 70, "#f6d77a", "none", 0, 0)
p.lijn(203, 230, 417, 230, ORANJE, 3)
p.tekst(470, 205, "olie", 28, "start", ORANJE, True)
p.tekst(470, 350, "water", 28, "start", BLAUW, True)
random.seed(11)
for _ in range(10):
    x, y = random.uniform(230, 390), random.uniform(250, 440)
    molecuul(p, [(x - 9, y + 6, "", "#ffffff", 6), (x, y, "", ROOD, 10), (x + 9, y + 6, "", "#ffffff", 6)])
for _ in range(5):
    x, y = random.uniform(240, 330), random.uniform(180, 215)
    p.pad(f"M {x} {y} l 14 -8 l 14 8 l 14 -8 l 14 8", "none", BRUIN, 3)

p = prent("ph-schaal", "pH-schaal van 0 tot 14 in kleuren, met een pijltje bij pH 3")
kleuren = ["#c0392b", "#d9534f", "#e67e22", "#f0a030", "#f4c542", "#e5d84a", "#b8d356", "#7cbf5a",
           "#4aa86b", "#3b9c8f", "#3b7fa0", "#3b6fa0", "#4b5ea0", "#5e4b9c", "#6d3f8c"]
for i, k in enumerate(kleuren):
    p.rect(55 + i * 46, 220, 46, 70, k, DONKER, 0, 2)
    p.tekst(78 + i * 46, 330, str(i), 22)
p.pijl(78 + 3 * 46, 140, 78 + 3 * 46, 212, DONKER, 6)
p.tekst(78 + 3 * 46, 125, "pH 3", 28, vet=True)
p.tekst(400, 420, "pH", 30, vet=True)

p = prent("zout-dissocieert", "Een zoutkristal in water: losse ionen worden door watermoleculen omringd")
p.rect(0, 0, 800, 500, LICHTBLAUW, "none", 0, 0)
for r_ in range(3):
    for c in range(3):
        na = (r_ + c) % 2 == 0
        p.cirkel(110 + c * 60, 300 + r_ * 60, 22 if na else 28, PAARS if na else "#7fb069", DONKER, 2)


def omring(cx, cy, ion_plus):
    p.cirkel(cx, cy, 28 if ion_plus else 34, PAARS if ion_plus else "#7fb069", DONKER, 3)
    p.tekst(cx, cy + 9, "+" if ion_plus else "−", 30, vet=True, kleur="#ffffff" if ion_plus else DONKER)
    for k in range(6):
        a = math.radians(k * 60)
        x, y = cx + 72 * math.cos(a), cy + 72 * math.sin(a)
        # zuurstof (rood) naar een plusion, waterstof (wit) naar een minion
        ox, oy = x, y
        hx = x + 22 * math.cos(a) * (1 if ion_plus else -1)
        hy = y + 22 * math.sin(a) * (1 if ion_plus else -1)
        p.cirkel(ox, oy, 14, ROOD, DONKER, 1)
        p.cirkel(hx + 10 * math.sin(a), hy - 10 * math.cos(a), 8, "#ffffff", DONKER, 1)
        p.cirkel(hx - 10 * math.sin(a), hy + 10 * math.cos(a), 8, "#ffffff", DONKER, 1)


omring(450, 150, True)
omring(640, 330, False)
p.pijl(260, 300, 360, 200, DONKER, 4)
p.pijl(260, 360, 540, 340, DONKER, 4)

# --- reactietypes ------------------------------------------------------------------------------
p = prent("neerslag-zilverchloride", "Een buisje met een heldere oplossing van zilvernitraat wordt in een bekerglas keukenzout gegoten: er vormt zich een witte troebeling die zakt")
beker(p, 280, 460, 240, 260, 180, LICHTBLAUW)
random.seed(12)
for _ in range(70):
    p.cirkel(random.uniform(295, 505), random.uniform(390, 452), random.uniform(3, 6), "#ffffff", GRIJS, 1)
for _ in range(25):
    p.cirkel(random.uniform(295, 505), random.uniform(300, 390), 3, "#ffffff", GRIJS, 1)
p.pad("M 560 70 L 600 50 L 700 230 L 670 250 Z", LICHTBLAUW, DONKER, 3)
p.pad("M 575 75 C 540 120, 470 190, 440 260", "none", LICHTBLAUW, 8)
p.tekst(700, 290, "zilvernitraat", 22, kleur=DONKER, vet=True)
p.tekst(400, 495, "keukenzout opgelost in water", 22, vet=True)

p = prent("toeschouwerionen", "Deeltjesmodel van een neerslagreactie: zilver- en chloride-ionen klitten samen tot een vaste stof, natrium- en nitraationen blijven los in het water")
p.rect(0, 0, 800, 500, LICHTBLAUW, "none", 0, 0)
random.seed(13)
plekken = [(80 + c * 108 + (r_ % 2) * 50, 70 + r_ * 95) for r_ in range(3) for c in range(6)]
random.shuffle(plekken)
for i, (x, y) in enumerate(plekken[:14]):
    x += random.uniform(-15, 15)
    if i % 2 == 0:
        p.cirkel(x, y, 26, PAARS, DONKER, 2)
        p.tekst(x, y + 7, "Na⁺", 18, vet=True, kleur="#ffffff")
    else:
        p.cirkel(x, y, 30, "#f0a030", DONKER, 2)
        p.tekst(x, y + 7, "NO₃⁻", 17, vet=True)
for r_ in range(2):
    for c in range(7):
        ag = (r_ + c) % 2 == 0
        x, y = 230 + c * 52, 400 + r_ * 50
        p.cirkel(x, y, 24, "#c0c0c0" if ag else "#7fb069", DONKER, 2)
        p.tekst(x, y + 7, "Ag⁺" if ag else "Cl⁻", 16, vet=True)

p = prent("brander-luchttoevoer", "Twee bunsenbranders: één met het luchtgat dicht en een gele, roetende vlam, één met het luchtgat open en een blauwe vlam")
for x0, open_ in ((220, False), (580, True)):
    p.rect(x0 - 70, 440, 140, 20, GRIJS, DONKER, 4, 2)
    p.rect(x0 - 16, 250, 32, 190, LICHTGRIJS, DONKER, 0, 3)
    p.rect(x0 - 20, 380, 40, 26, GRIJS if not open_ else "#ffffff", DONKER, 0, 3)
    if open_:
        p.svg(f'<path d="M{x0} 90 C {x0-30} 160, {x0-20} 220, {x0} 248 C {x0+20} 220, {x0+30} 160, {x0} 90 Z" fill="#6fa8dc" stroke="#3b6fa0" stroke-width="3"/>')
        p.pijl(x0 + 90, 393, x0 + 25, 393, BLAUW, 4)
        p.tekst(x0 + 95, 400, "lucht", 22, "start", BLAUW, True)
        p.tekst(x0, 490, "luchtgat open", 24, vet=True)
    else:
        p.svg(f'<path d="M{x0} 40 C {x0-50} 120, {x0-30} 210, {x0} 248 C {x0+30} 210, {x0+50} 120, {x0} 40 Z" fill="#f4c542" stroke="#b5651d" stroke-width="3"/>')
        for k in range(4):
            p.cirkel(x0 - 20 + k * 14, 30 - k * 6, 7, "#444", "#444", 1)
        p.tekst(x0, 490, "luchtgat dicht", 24, vet=True)

p = prent("roestende-spijker", "Twee ijzeren spijkers: een blanke in droge lucht en een roestbruine na een week in vochtige lucht")
for x0, roest in ((220, False), (580, True)):
    p.rect(x0 - 12, 120, 24, 260, "#b0b0b0" if not roest else "#9c4a1a", DONKER, 0, 3)
    p.rect(x0 - 40, 110, 80, 16, "#b0b0b0" if not roest else "#9c4a1a", DONKER, 3, 3)
    p.veelhoek([(x0 - 12, 380), (x0 + 12, 380), (x0, 420)], "#b0b0b0" if not roest else "#9c4a1a", DONKER, 3)
    if roest:
        random.seed(14)
        for _ in range(25):
            p.cirkel(x0 + random.uniform(-14, 14), random.uniform(130, 400), random.uniform(3, 7), "#c0662b", "none", 0)
p.tekst(220, 475, "droge lucht", 24, vet=True)
p.tekst(580, 475, "vochtige lucht, na een week", 24, vet=True)

# --- mol -------------------------------------------------------------------------------------
def schaal(p, x, gram, stof, kleur):
    p.rect(x - 110, 400, 220, 40, LICHTGRIJS, DONKER, 8, 3)
    p.rect(x - 60, 408, 120, 24, "#ffffff", DONKER, 4, 2)
    p.tekst(x, 428, gram, 20, vet=True)
    p.pad(f"M {x-70} 400 Q {x} {400 - 60 - len(gram) * 4} {x+70} 400 Z", kleur, DONKER, 3)
    p.tekst(x, 470, stof, 24, vet=True)


p = prent("een-mol-drie-stoffen", "Eén mol van drie stoffen op een weegschaal: water, keukenzout en suiker, met elk een andere massa")
schaal(p, 140, "18,0 g", "1 mol water", LICHTBLAUW)
schaal(p, 400, "58,5 g", "1 mol keukenzout", "#ffffff")
schaal(p, 660, "342 g", "1 mol suiker", "#f4f1e6")
p.tekst(400, 80, "telkens 6,02 · 10²³ deeltjes", 28, vet=True, kleur=GROEN)

p = prent("verdunnen", "Een maatkolf met 50 mL oplossing en daarnaast dezelfde opgeloste deeltjes in 250 mL: even veel deeltjes, meer water")
random.seed(15)
for x0, vol, hoog in ((120, "50 mL", 90), (430, "250 mL", 300)):
    beker(p, x0, 450, 240 if vol == "250 mL" else 180, 340, hoog)
    for _ in range(12):
        p.cirkel(x0 + random.uniform(20, (220 if vol == "250 mL" else 160)), random.uniform(455 - hoog, 440), 7, ROOD, DONKER, 1)
    p.tekst(x0 + (120 if vol == "250 mL" else 90), 490, vol, 26, vet=True)
p.pijl(320, 300, 420, 300, DONKER, 5)
p.tekst(370, 280, "+ water", 22)

p = prent("deeltjes-h2-o2", "Deeltjesmodel van de reactie 2 H₂ + O₂ → 2 H₂O: twee waterstofmoleculen en één zuurstofmolecule worden twee watermoleculen")
for y in (180, 320):
    molecuul(p, [(80, y, "H", "#ffffff", 24), (122, y, "H", "#ffffff", 24)], [(0, 1, 1)])
p.tekst(200, 262, "+", 44, vet=True)
molecuul(p, [(260, 250, "O", ROOD, 32), (318, 250, "O", ROOD, 32)], [(0, 1, 2)])
p.pijl(380, 250, 470, 250, DONKER, 6)
for y in (180, 330):
    molecuul(p, [(530, y + 30, "H", "#ffffff", 22), (590, y, "O", ROOD, 32), (650, y + 30, "H", "#ffffff", 22)], [(0, 1, 1), (1, 2, 1)])
p.tekst(100, 440, "2 H₂", 30, vet=True)
p.tekst(290, 440, "O₂", 30, vet=True)
p.tekst(590, 440, "2 H₂O", 30, vet=True)

# --- veilig werken ---------------------------------------------------------------------------------
p = prent("pictogram-druppels", "Een gevarenpictogram: rode ruit met twee buisjes waaruit druppels lopen op een hand en op een plaat")
p.veelhoek([(400, 30), (620, 250), (400, 470), (180, 250)], "#ffffff", ROOD, 16)
p.pad("M 290 140 L 340 120 L 350 145 L 300 165 Z", "#ffffff", DONKER, 3)
p.pad("M 450 120 L 500 140 L 490 165 L 440 145 Z", "#ffffff", DONKER, 3)
for x, y in ((310, 190), (300, 225)):
    p.svg(f'<path d="M{x} {y-14} C {x-9} {y}, {x-6} {y+8}, {x} {y+8} C {x+6} {y+8}, {x+9} {y}, {x} {y-14} Z" fill="#24331b"/>')
for x, y in ((480, 190), (490, 225)):
    p.svg(f'<path d="M{x} {y-14} C {x-9} {y}, {x-6} {y+8}, {x} {y+8} C {x+6} {y+8}, {x+9} {y}, {x} {y-14} Z" fill="#24331b"/>')
p.rect(250, 290, 90, 50, "#24331b", DONKER, 8, 2)
for k in range(4):
    p.rect(254 + k * 22, 250 + abs(k - 1.5) * 8, 16, 50, "#24331b", DONKER, 8, 2)
p.pad("M 340 300 L 372 280 L 380 292 L 340 330 Z", "#24331b", DONKER, 2)
p.pad("M 268 300 l 8 10 l 8 -10 M 300 300 l 8 10 l 8 -10", "none", "#ffffff", 3)
p.rect(440, 300, 130, 30, "#24331b", DONKER, 0, 2)
p.pad("M 460 300 l 10 -12 l 10 12 M 510 300 l 10 -14 l 10 14", "none", "#ffffff", 3)
p.rect(240, 345, 330, 12, "#24331b", DONKER, 0, 1)

p = prent("meniscus", "Een maatcilinder met water waarvan het oppervlak een holle boog vormt, en drie ogen op verschillende hoogtes")
p.rect(330, 50, 120, 410, "#ffffff", DONKER, 0, 4)
p.rect(334, 230, 112, 226, LICHTBLAUW, "none", 0, 0)
p.pad("M 334 214 Q 390 250 446 214 L 446 232 L 334 232 Z", LICHTBLAUW, "none", 0)
p.pad("M 334 214 Q 390 250 446 214", "none", BLAUW, 4)
for i in range(16):
    y = 90 + i * 22
    p.lijn(450, y, 470 if i % 5 else 490, y, DONKER, 2)
for k, (ey, lab) in enumerate(((150, "A"), (232, "B"), (320, "C"))):
    p.ellips(170, ey, 36, 20, "#ffffff", DONKER, 3)
    p.cirkel(178, ey, 10, DONKER, DONKER, 1)
    p.lijn(214, ey, 320, 232, GRIJS, 2, True)
    p.tekst(110, ey + 9, lab, 28, "end", vet=True)

p = prent("grafiek-proef", "Grafiek van een proef: de temperatuur van water die elke minuut gemeten wordt terwijl het opgewarmd wordt")
L, R, Tp, O = 120, 740, 60, 410
p.lijn(L, O, R, O, DONKER, 3)
p.lijn(L, O, L, Tp, DONKER, 3)
for i in range(0, 11, 2):
    x = L + i * (R - L) / 10
    p.lijn(x, O, x, O + 10, DONKER, 2)
    p.tekst(x, O + 36, str(i), 20)
for t in range(20, 101, 20):
    y = O - (t - 20) / 80 * (O - Tp)
    p.lijn(L - 10, y, L, y, DONKER, 2)
    p.tekst(L - 16, y + 7, str(t), 20, "end")
pts = [(L + i * (R - L) / 10, O - (min(20 + 9 * i, 100) - 20) / 80 * (O - Tp)) for i in range(11)]
p.svg('<polyline points="' + " ".join(f"{x:.0f},{y:.0f}" for x, y in pts) + '" fill="none" stroke="#b03a2e" stroke-width="4"/>')
for x, y in pts:
    p.cirkel(x, y, 7, ROOD, DONKER, 1)
p.tekst(R, O + 70, "tijd (min)", 24, "end", vet=True)
p.tekst(L - 10, Tp - 20, "temperatuur (°C)", 24, "start", vet=True)

KOPPELING = [
    (T(MEN, 1), 0, "deeltjes-stof-mengsel"),
    (T(MEN, 1), 5, "suspensie-sap"),
    (T(MEN, 2), 7, "filtreren"),
    (T(MEN, 2), 11, "destillatie"),
    (T(ENK, 1), 8, "ozon"),
    (T(ENK, 1), 14, "twee-watermoleculen"),
    (T(ENK, 2), 5, "grafiet-diamant"),
    (T(ENK, 2), 6, "grafiet-diamant"),
    (T(REA, 1), 0, "balans-gesloten-fles"),
    (T(REA, 1), 7, "kaars-weegschaal"),
    (T(REA, 2), 3, "energiediagram-as"),
    (T(REA, 2), 4, "energiediagram-verschil"),
    (T(REA, 2), 5, "thermometers-20-34"),
    (T(ATO, 1), 0, "atoommodel"),
    (T(ATO, 1), 13, "kern-stadion"),
    (T(ATO, 2), 4, "bohr-aluminium"),
    (T(ATO, 2), 12, "bohr-aluminium"),
    (T(PSE, 1), 0, "pse-kolom"),
    (T(PSE, 1), 16, "pse-rij"),
    (T(PSE, 2), 0, "bohr-natrium"),
    (T(PSE, 2), 3, "bohr-zuurstof"),
    (T(BIN, 1), 4, "lewis-ammoniak"),
    (T(BIN, 1), 5, "lewis-ammoniak"),
    (T(BIN, 2), 4, "metaalrooster"),
    (T(BIN, 2), 6, "ionrooster-schuift"),
    (T(ANO, 1), 12, "ionen-hydroxide"),
    (T(ANO, 1), 14, "ionen-zout"),
    (T(ANO, 2), 18, "bakpoeder-azijn"),
    (T(ORG, 1), 3, "alkanen-reeks"),
    (T(ORG, 1), 18, "alkanen-reeks"),
    (T(ORG, 2), 10, "methanol-ethanol"),
    (T(ORG, 2), 14, "ethaan-etheen"),
    (T(WAT, 1), 1, "watermolecule-hoek"),
    (T(WAT, 1), 4, "olie-op-water"),
    (T(WAT, 2), 1, "zout-dissocieert"),
    (T(WAT, 2), 7, "ph-schaal"),
    (T(NEE, 1), 1, "neerslag-zilverchloride"),
    (T(NEE, 1), 4, "toeschouwerionen"),
    (T(NEE, 2), 8, "brander-luchttoevoer"),
    (T(NEE, 2), 18, "roestende-spijker"),
    (T(MOL, 1), 11, "een-mol-drie-stoffen"),
    (T(MOL, 1), 12, "een-mol-drie-stoffen"),
    (T(MOL, 2), 6, "verdunnen"),
    (T(MOL, 2), 8, "deeltjes-h2-o2"),
    (T(MOL, 2), 11, "verdunnen"),
    (T(VEI, 1), 0, "pictogram-druppels"),
    (T(VEI, 1), 9, "meniscus"),
    (T(VEI, 2), 13, "grafiek-proef"),
]

# --- echte foto's (Wikimedia Commons, publiek domein of CC0) -------------------------
FOTOS = {
    "foto-steenzout": "Kristallen steenzout (haliet)",
    "foto-kalk-zoutzuur": "Zoutzuur op kalksteen: het bruist",
    "foto-gasfles": "Een grote propaantank",
    "foto-bunsenbrander": "Een bunsenbrander die een bekerglas verwarmt",
    "foto-rook": "Rook uit fabrieken boven een straat",
    "foto-kaarsen": "Brandende kaarsen",
    "foto-elektrolyse": "Toestel om water met stroom te ontleden",
    "foto-kalksteen": "Een stuk kalksteen",
    # eigen beelden van Connectopia, gemaakt met AI (Kim, 28/11)
    "foto-weerballon": "Twee mensen laten een weerballon op",
    "foto-brandnetel": "Een brandnetel van dichtbij, met de brandharen",
    "foto-magnesium": "Een lint magnesium dat fel wit brandt in een tang",
}
KOPPELING += [
    (T(BIN, 2), 2, "foto-steenzout"),
    (T(NEE, 1), 17, "foto-kalk-zoutzuur"),
    (T(ORG, 1), 10, "foto-gasfles"),
    (T(VEI, 1), 14, "foto-bunsenbrander"),
    (T(MEN, 1), 2, "foto-rook"),
    (T(REA, 2), 7, "foto-kaarsen"),
    (T(REA, 2), 8, "foto-elektrolyse"),
    (T(ANO, 2), 2, "foto-kalksteen"),
    (T(ENK, 2), 3, "foto-weerballon"),
    (T(ORG, 2), 9, "foto-brandnetel"),
    (T(NEE, 2), 4, "foto-magnesium"),
]
