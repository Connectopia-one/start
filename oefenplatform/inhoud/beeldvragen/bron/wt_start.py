"""Beelden bij gewone vragen van wetenschap en techniek 🌱 Start (5de en 6de leerjaar).

Zelf getekend: proefjes, krachten, licht en schakelingen. Een paar beelden
komen uit andere vakken ("map/naam"). De uitkomst staat er nooit op.
KOPPELING: (hoofdstuktitel, vraagnummer vanaf 0, beeldnaam[, importbestand]).
"""
import math
from teken import (Prent, mens, DONKER, GROEN, LICHTGROEN, BLAUW, LICHTBLAUW,
                   ORANJE, ROOD, GEEL, GRIJS, LICHTGRIJS, BRUIN, ZAND, PAARS)

MAP = "wetenschap-start"
ZESDE = "start/wetenschap-extra-6de.json"
CHE = "Chemie: stoffen en mengsels"
ENE = "Natuurkunde: energie en krachten"
LIC = "Natuurkunde: licht, geluid en elektriciteit"
TEC = "Techniek: ontwerpen en maken"
AAR = "De aarde en de ruimte"
LIJ = "Biologie: het menselijk lichaam"

PRENTEN = []


def prent(naam, wat):
    p = Prent(naam, wat)
    PRENTEN.append(p)
    return p


def vraag(p, x, y, g=48):
    p.tekst(x, y, "?", g, "middle", ROOD, True)


def kaars(p, x, y, h=120, vlam=True):
    p.rect(x - 22, y - h, 44, h, "#f7f1e1", DONKER, 4, 3)
    p.lijn(x, y - h, x, y - h - 14, DONKER, 3)
    if vlam:
        p.pad(f"M{x},{y - h - 60} Q{x + 22},{y - h - 25} {x},{y - h - 10} Q{x - 22},{y - h - 25} {x},{y - h - 60} Z", "#f6b93b", ORANJE, 2)


def bekerglas(p, x, y, b, h, lagen):
    """lagen: lijst (hoogte, kleur) van onder naar boven."""
    yy = y
    for hh, k in lagen:
        p.rect(x + 4, yy - hh, b - 8, hh, k, "none", 0, 0)
        yy -= hh
    p.pad(f"M{x},{y - h} L{x},{y} L{x + b},{y} L{x + b},{y - h}", dik=5)


# ── Chemie ────────────────────────────────────────────────────────────────────
p = prent("kaars-onder-glas", "Een brandende kaars en een omgekeerd glas dat erover gezet wordt")
p.rect(0, 420, 800, 80, "#d9b38c", BRUIN, 0, 0)
kaars(p, 230, 420)
kaars(p, 560, 420)
p.pad("M470,420 L470,180 Q470,150 500,150 L620,150 Q650,150 650,180 L650,420", LICHTBLAUW, BLAUW, 5, 'fill-opacity="0.35"')
p.pijl(560, 60, 560, 130, DONKER, 5, 20)
vraag(p, 700, 260)

p = prent("olie-op-water", "Een glas met water onderaan en een laag olie erbovenop")
bekerglas(p, 300, 430, 200, 320, [(170, LICHTBLAUW), (70, "#f1d36b")])
p.tekst(530, 230, "olie", 30, "start", vet=True)
p.lijn(500, 222, 525, 222, DONKER, 2)
p.tekst(530, 350, "water", 30, "start", vet=True)
p.lijn(500, 342, 525, 342, DONKER, 2)

p = prent("filterpapier-viltstift", "Een strook filterpapier met een zwart streepje viltstift, met het puntje in een glas water")
bekerglas(p, 300, 440, 200, 200, [(70, LICHTBLAUW)])
p.lijn(280, 60, 520, 60, BRUIN, 8)
p.rect(370, 60, 60, 340, "#ffffff", DONKER, 0, 3)
p.rect(380, 330, 40, 10, "#222222", "#222222", 0, 0)
p.tekst(560, 340, "streepje viltstift", 26, "start", vet=True)
p.lijn(425, 335, 552, 335, DONKER, 2)
vraag(p, 600, 180)

# ── Energie en krachten ───────────────────────────────────────────────────────
p = prent("touwtrekken", "Twee ploegen trekken even hard aan hetzelfde touw, in tegengestelde richting")
p.rect(0, 380, 800, 120, "#bfe0a0", "none", 0, 0)
p.lijn(60, 300, 740, 300, BRUIN, 7)
p.svg(f'<rect x="392" y="290" width="16" height="22" fill="{ROOD}"/>')
for x in (110, 190, 270):
    mens(p, x, 380, 1.7, BLAUW)
for x in (530, 610, 690):
    mens(p, x, 380, 1.7, ORANJE)
p.pijl(330, 200, 120, 200, BLAUW, 7, 26)
p.pijl(470, 200, 680, 200, ORANJE, 7, 26)
p.tekst(225, 180, "even hard", 26, vet=True, kleur=BLAUW)
p.tekst(575, 180, "even hard", 26, vet=True, kleur=ORANJE)

p = prent("hefboom-wip", "Een plank op een steunpunt met een zware steen aan de ene kant, en een vraagteken bij het steunpunt")
p.rect(0, 420, 800, 80, "#d9b38c", "none", 0, 0)
p.veelhoek([(300, 420), (360, 420), (330, 330)], GRIJS, DONKER, 3)
p.svg('<g transform="rotate(-10 330 325)">')
p.rect(60, 315, 640, 20, "#c98a3d", DONKER, 4, 3)
p.svg("</g>")
p.ellips(150, 330, 70, 45, "#8a8a8a", DONKER, 3)
p.pijl(650, 170, 650, 255, ROOD, 7, 24)
p.tekst(650, 150, "duwen", 28, vet=True, kleur=ROOD)
p.pijl(330, 460, 330, 430, DONKER, 4, 16)
vraag(p, 395, 485, 42)

p = prent("katrol", "Een katrol aan een balk; een kist hangt aan het touw en iemand trekt aan het andere eind")
p.rect(80, 50, 640, 30, BRUIN, DONKER, 0, 3)
p.lijn(400, 80, 400, 120, DONKER, 4)
p.cirkel(400, 160, 45, "#cfcfcf", DONKER, 5)
p.cirkel(400, 160, 8, DONKER, DONKER, 0)
p.lijn(355, 160, 355, 330, BRUIN, 5)
p.lijn(445, 160, 445, 300, BRUIN, 5)
p.rect(295, 330, 120, 100, "#c98a3d", DONKER, 4, 3)
p.tekst(355, 392, "KIST", 26, vet=True, kleur="#ffffff")
mens(p, 500, 470, 3.2)
p.lijn(445, 300, 470, 380, BRUIN, 5)
p.pijl(560, 260, 560, 360, ROOD, 6, 22)
vraag(p, 620, 330)

# ── Licht, geluid en elektriciteit ────────────────────────────────────────────
p = prent("rietje-in-glas", "Een rietje schuin in een glas water: onder water lijkt het geknikt")
bekerglas(p, 290, 450, 220, 330, [(200, LICHTBLAUW)])
p.lijn(330, 90, 400, 250, ROOD, 14)
p.lijn(425, 250, 455, 425, ROOD, 14)
p.svg('<rect x="294" y="249" width="212" height="6" fill="#ffffff" fill-opacity="0.4"/>')
vraag(p, 600, 250)

p = prent("schaduw-zaklamp", "Een zaklamp schijnt op een hand voor een muur; op de muur staat de schaduw")
p.rect(680, 40, 60, 420, "#ece6d6", DONKER, 0, 3)
p.rect(60, 225, 120, 50, GRIJS, DONKER, 8, 3)
p.veelhoek([(180, 215), (215, 200), (215, 300), (180, 285)], "#bdbdbd", DONKER, 3)
p.veelhoek([(215, 200), (680, 80), (680, 420), (215, 300)], "#fff4b0", "none", 0)
p.ellips(420, 250, 30, 55, "#f2c9a5", DONKER, 3)
p.ellips(680, 250, 12, 110, "#555555", "none", 0)
p.pijl(400, 360, 260, 360, ROOD, 5, 20)
p.tekst(330, 400, "dichter bij de lamp", 24, vet=True, kleur=ROOD)
vraag(p, 600, 470, 44)

p = prent("serie-twee-lampjes", "Een stroomkring met een batterij en twee lampjes na elkaar; één lampje is stuk")


def lampje(p, x, y, stuk=False):
    p.cirkel(x, y, 34, "#fff7c2" if not stuk else "#e0e0e0", DONKER, 4)
    p.lijn(x - 24, y - 24, x + 24, y + 24, DONKER, 3)
    p.lijn(x - 24, y + 24, x + 24, y - 24, DONKER, 3)
    if stuk:
        p.tekst(x, y - 50, "stuk", 26, vet=True, kleur=ROOD)


p.pad("M140,380 L140,120 L660,120 L660,380 L470,380 M330,380 L140,380", dik=5)
p.rect(330, 350, 140, 60, "#ffffff", "none", 0, 0)
p.lijn(370, 345, 370, 415, DONKER, 5)
p.lijn(400, 360, 400, 400, DONKER, 9)
p.lijn(330, 380, 370, 380, DONKER, 5)
p.lijn(400, 380, 470, 380, DONKER, 5)
p.tekst(360, 340, "+", 28, vet=True)
p.tekst(410, 340, "−", 28, vet=True)
p.rect(260, 100, 90, 40, "#ffffff", "none", 0, 0)
lampje(p, 300, 120, stuk=True)
p.rect(470, 100, 90, 40, "#ffffff", "none", 0, 0)
lampje(p, 510, 120)
p.lijn(250, 120, 266, 120, DONKER, 5)
p.lijn(334, 120, 476, 120, DONKER, 5)
p.lijn(544, 120, 560, 120, DONKER, 5)
vraag(p, 510, 220)

# ── Techniek ──────────────────────────────────────────────────────────────────


def tandwiel(p, cx, cy, r, tanden, vul):
    pts = []
    for i in range(tanden * 2):
        a = math.pi * i / tanden
        rr = r + (12 if i % 2 == 0 else 0)
        for da in (-0.3, 0.3):
            aa = a + da * math.pi / tanden
            pts.append((cx + rr * math.cos(aa), cy + rr * math.sin(aa)))
    p.veelhoek(pts, vul, DONKER, 3)
    p.cirkel(cx, cy, r * 0.25, "#ffffff", DONKER, 3)


p = prent("tandwielen-klein-groot", "Een klein tandwiel dat een groot tandwiel aandrijft")
tandwiel(p, 230, 260, 75, 10, "#e8b04a")
tandwiel(p, 485, 260, 165, 22, "#9cc3e6")
p.boogpijl("M175,145 A110,110 0 0 1 310,150", ROOD, 5)
p.tekst(230, 120, "klein", 28, vet=True)
p.tekst(485, 470, "groot", 28, vet=True)
vraag(p, 700, 120)

# ── Aarde en ruimte ───────────────────────────────────────────────────────────
p = prent("zonnestelsel", "De zon met de acht planeten op een rij, zonder namen; bij de eerste planeet staat een vraagteken")
p.rect(0, 0, 800, 500, "#141a2a", "#141a2a", 0, 0)
p.cirkel(-60, 250, 170, "#f6b93b", ORANJE, 0)
planeten = [(150, 9, "#b0a090"), (210, 15, "#e6c27a"), (275, 16, "#4a90d9"), (335, 11, "#c1440e"),
            (440, 48, "#d8b48a"), (575, 40, "#e3cf9a"), (680, 26, "#9fd8e0"), (755, 25, "#4166d5")]
for x, r, k in planeten:
    p.cirkel(x, 250, r, k, "#ffffff", 1)
p.ellips(575, 250, 70, 14, "none", "#e3cf9a", 4)
p.tekst(150, 205, "?", 44, vet=True, kleur="#ff6b5a")


# Eigen beelden van Connectopia, gemaakt met AI (Kim, 29/11); originelen in de projectmap
# beelden-gewone-hoofdstukken/eigen-beelden/start, bron in ../fotobronnen-wetenschap-start.json.
FOTOS = {
    "foto-waterkoker-kalk": "Een open waterkoker met een witte, ruwe laag op de bodem",
    "foto-waterpas": "Een gele waterpas op een houten balk op een werf",
    "foto-bouwkraan": "Een gele bouwkraan met vakwerk naast een gebouw in aanbouw",
    "foto-telescoop": "Een telescoop op een driepoot bij valavond, met een sterrenwacht in de verte",
    "foto-aardbeiplant": "Een aardbeiplant met bloemen en rijpe aardbeien in een moestuin",
    "foto-stek-in-water": "Een afgeknipt takje in een glas water op de vensterbank, met wortels",
    "foto-honingbij": "Een honingbij op een paarse bloem (Commons)",
    "foto-regenworm": "Een regenworm op een hand met aarde (Commons)",
    "foto-paardenbloem": "Pluisjes van een paardenbloem (Commons)",
}

KOPPELING = [
    (CHE, 28, "kaars-onder-glas"),
    (CHE, 33, "filterpapier-viltstift"),
    (CHE, 34, "olie-op-water"),
    (ENE, 5, "fysica-boost/schip-en-bout"),
    (ENE, 16, "touwtrekken"),
    (ENE, 17, "hefboom-wip"),
    (ENE, 19, "katrol"),
    (ENE, 26, "fysica-boost/sneeuwschoenen"),
    (LIC, 11, "rietje-in-glas"),
    (LIC, 15, "schaduw-zaklamp"),
    (LIC, 30, "serie-twee-lampjes"),
    (TEC, 28, "tandwielen-klein-groot"),
    (AAR, 12, "aardrijkskunde-start/maanfasen"),
    (AAR, 19, "zonnestelsel"),
    (LIJ, 23, "biologie-boost/foto-arm-spierpaar"),
    (LIJ, 29, "biologie-boost/foto-oog-vooraanzicht"),
    (CHE, 37, "foto-waterkoker-kalk"),
    (TEC, 12, "foto-waterpas"),
    (TEC, 14, "foto-bouwkraan"),
    (AAR, 34, "foto-telescoop"),
    ("Nog meer voor het 6de leerjaar", 6, "foto-aardbeiplant", ZESDE),
    ("Nog meer voor het 6de leerjaar", 8, "foto-stek-in-water", ZESDE),
    ("Biologie: leven en ecologie", 6, "foto-honingbij"),
    ("Biologie: leven en ecologie", 12, "foto-regenworm"),
    ("Biologie: leven en ecologie", 33, "foto-paardenbloem"),
]
