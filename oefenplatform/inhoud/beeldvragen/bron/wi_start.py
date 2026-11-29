"""Beelden bij gewone vragen van wiskunde 🌱 Start (5de en 6de leerjaar).

Allemaal zelf getekend. Het vak staat in vijf importbestanden; een koppeling
met een vierde element hoort bij een ander bestand dan start/wiskunde.json.
De uitkomst staat er nooit op; wat gevraagd wordt, staat er als vraagteken op.
KOPPELING: (hoofdstuktitel, vraagnummer vanaf 0, beeldnaam[, importbestand]).
"""
import math
from teken import (Prent, DONKER, GROEN, LICHTGROEN, BLAUW, LICHTBLAUW,
                   ORANJE, ROOD, GEEL, GRIJS, LICHTGRIJS, BRUIN, ZAND, PAARS)

MAP = "wiskunde-start"
EXTRA = "start/wiskunde-extra.json"
MEET = "start/wiskunde-meetkunde.json"
BREUK = "start/wiskunde-rekenen-en-breuken.json"
ZESDE = "start/wiskunde-extra-6de.json"

PRENTEN = []


def prent(naam, wat):
    p = Prent(naam, wat)
    PRENTEN.append(p)
    return p


def vraag(p, x, y, g=48):
    p.tekst(x, y, "?", g, "middle", ROOD, True)


def klok(p, cx, cy, r, uur, minuut, label=None):
    p.cirkel(cx, cy, r, "#ffffff", DONKER, 6)
    for i in range(60):
        a = math.radians(i * 6 - 90)
        lang = i % 5 == 0
        r1 = r - (22 if lang else 10)
        p.lijn(cx + r1 * math.cos(a), cy + r1 * math.sin(a), cx + (r - 6) * math.cos(a), cy + (r - 6) * math.sin(a), DONKER, 4 if lang else 2)
    for u in range(1, 13):
        a = math.radians(u * 30 - 90)
        p.tekst(cx + (r - 48) * math.cos(a), cy + (r - 48) * math.sin(a) + 10, f"{u}", 28, vet=True)
    am = math.radians(minuut * 6 - 90)
    au = math.radians((uur % 12 + minuut / 60) * 30 - 90)
    p.lijn(cx, cy, cx + (r * 0.5) * math.cos(au), cy + (r * 0.5) * math.sin(au), DONKER, 10)
    p.lijn(cx, cy, cx + (r * 0.78) * math.cos(am), cy + (r * 0.78) * math.sin(am), DONKER, 6)
    p.cirkel(cx, cy, 9, DONKER, DONKER, 0)
    if label:
        p.tekst(cx, cy + r + 44, label, 28, vet=True)


def strook(p, delen, gekleurd, totaal, y=200, x0=100, b=600, h=90):
    d = b / delen
    p.tekst(x0 + b / 2, y - 60, f"{totaal}", 40, vet=True)
    p.pad(f"M{x0},{y - 30} Q{x0},{y - 45} {x0 + 20},{y - 45} L{x0 + b / 2 - 30},{y - 45} Q{x0 + b / 2},{y - 45} {x0 + b / 2},{y - 50} Q{x0 + b / 2},{y - 45} {x0 + b / 2 + 30},{y - 45} L{x0 + b - 20},{y - 45} Q{x0 + b},{y - 45} {x0 + b},{y - 30}", dik=3)
    for i in range(delen):
        p.rect(x0 + i * d, y, d, h, "#e8b04a" if i < gekleurd else "#ffffff", DONKER, 0, 4)
    p.pad(f"M{x0},{y + h + 25} Q{x0},{y + h + 40} {x0 + 20},{y + h + 40} L{x0 + gekleurd * d - 20},{y + h + 40} Q{x0 + gekleurd * d},{y + h + 40} {x0 + gekleurd * d},{y + h + 25}", dik=3, rand=ROOD)
    vraag(p, x0 + gekleurd * d / 2, y + h + 95)


def taart(p, cx, cy, r, stukken, vul="#e8b04a", gekleurd=None):
    gekleurd = stukken if gekleurd is None else gekleurd
    for i in range(stukken):
        a1, a2 = math.radians(-90 + i * 360 / stukken), math.radians(-90 + (i + 1) * 360 / stukken)
        p.pad(f"M{cx},{cy} L{cx + r * math.cos(a1):.1f},{cy + r * math.sin(a1):.1f} A{r},{r} 0 0 1 {cx + r * math.cos(a2):.1f},{cy + r * math.sin(a2):.1f} Z",
              vul if i < gekleurd else "#ffffff", DONKER, 4)


def balk3d(p, x, y, b, h, d, vul="#9cc3e6", stippel=False):
    """Balk met linkeronderhoek voorvlak op (x, y); d = schuine diepte."""
    dx, dy = d * 0.7, -d * 0.5
    p.veelhoek([(x, y), (x + b, y), (x + b, y - h), (x, y - h)], vul, DONKER, 3)
    p.veelhoek([(x, y - h), (x + b, y - h), (x + b + dx, y - h + dy), (x + dx, y - h + dy)], "#cfe2f3", DONKER, 3)
    p.veelhoek([(x + b, y), (x + b + dx, y + dy), (x + b + dx, y - h + dy), (x + b, y - h)], "#6f9fcc", DONKER, 3)
    if stippel:
        p.lijn(x, y, x + dx, y + dy, DONKER, 2, True)
        p.lijn(x + dx, y + dy, x + b + dx, y + dy, DONKER, 2, True)
        p.lijn(x + dx, y + dy, x + dx, y - h + dy, DONKER, 2, True)


def zak(p, cx, cy, kleuren):
    p.pad(f"M{cx - 150},{cy - 120} Q{cx - 210},{cy + 150} {cx},{cy + 160} Q{cx + 210},{cy + 150} {cx + 150},{cy - 120} Z", "#d9c4a0", BRUIN, 4)
    p.pad(f"M{cx - 160},{cy - 125} Q{cx},{cy - 100} {cx + 160},{cy - 125}", dik=6, rand=BRUIN)
    n = len(kleuren)
    for i, k in enumerate(kleuren):
        r, c = divmod(i, 4)
        x = cx - 110 + c * 68 + (25 if r % 2 else 0)
        yy = cy + 95 - r * 62
        p.cirkel(x, yy, 28, k, DONKER, 3)


def fles(p, x, y, inhoud):
    p.pad(f"M{x - 50},{y} L{x - 50},{y - 220} Q{x - 50},{y - 260} {x - 20},{y - 280} L{x - 20},{y - 320} L{x + 20},{y - 320} L{x + 20},{y - 280} Q{x + 50},{y - 260} {x + 50},{y - 220} L{x + 50},{y} Z", LICHTBLAUW, BLAUW, 4)
    p.rect(x - 22, y - 340, 44, 22, ROOD, DONKER, 4, 2)
    p.rect(x - 46, y - 170, 92, 70, "#ffffff", DONKER, 4, 2)
    p.tekst(x, y - 124, inhoud, 30, vet=True)


def glas(p, x, y, inhoud):
    p.pad(f"M{x - 45},{y - 150} L{x - 35},{y} L{x + 35},{y} L{x + 45},{y - 150}", "#ffffff", DONKER, 4)
    p.pad(f"M{x - 42},{y - 120} L{x - 35},{y} L{x + 35},{y} L{x + 42},{y - 120} Z", LICHTBLAUW, "none", 0)
    p.tekst(x, y + 40, inhoud, 28, vet=True)


# ── wiskunde.json ─────────────────────────────────────────────────────────────
p = prent("getallenas-4-2-4-4", "Een stuk getallenas van 4,2 tot 4,4 met een vraagteken in het midden")
p.pijl(40, 260, 770, 260, DONKER, 4)
for i, x in enumerate((140, 400, 660)):
    p.lijn(x, 230, x, 290, DONKER, 4)
for k in range(1, 20):
    x = 140 + k * 26
    if x != 400:
        p.lijn(x, 248, x, 272, GRIJS, 2)
p.tekst(140, 335, "4,2", 36, vet=True)
p.tekst(660, 335, "4,4", 36, vet=True)
vraag(p, 400, 340)

p = prent("plaatswaarde-2645130", "Een tabel met de plaatswaarden M, HD, TD, D, H, T, E en het getal 2 645 130")
koppen = ["M", "HD", "TD", "D", "H", "T", "E"]
cijfers = list("2645130")
for i, (k, c) in enumerate(zip(koppen, cijfers)):
    x = 85 + i * 92
    p.rect(x, 150, 92, 80, LICHTBLAUW, DONKER, 0, 3)
    p.rect(x, 230, 92, 100, "#ffffff", DONKER, 0, 3)
    p.tekst(x + 46, 202, k, 32, vet=True)
    p.tekst(x + 46, 298, c, 48, vet=True, kleur=ROOD if c == "6" else DONKER)
p.tekst(400, 410, "Welke waarde heeft de 6?", 30, vet=True, kleur=ROOD)

p = prent("strook-3-4-van-60", "Een strook van 60 in 4 gelijke stukken, waarvan 3 gekleurd")
strook(p, 4, 3, 60)

p = prent("half-en-kwart", "Een cirkel met de helft gekleurd en een cirkel met een kwart gekleurd")
taart(p, 200, 250, 130, 2, gekleurd=1)
p.tekst(400, 270, "+", 80, vet=True)
taart(p, 600, 250, 130, 4, gekleurd=1)
p.tekst(200, 440, "1/2", 40, vet=True)
p.tekst(600, 440, "1/4", 40, vet=True)

p = prent("klok-19-45", "Een klok die kwart voor acht aanwijst: de film begint om 19.45 u")
klok(p, 260, 240, 190, 7, 45)
p.rect(510, 150, 250, 150, "#2b2b2b", DONKER, 10, 3)
p.tekst(635, 210, "FILM", 32, kleur=GEEL, vet=True)
p.tekst(635, 262, "1 u 35 min", 30, kleur="#ffffff", vet=True)
p.tekst(635, 360, "Hoe laat gedaan?", 26, kleur=ROOD, vet=True)

p = prent("kubus-3cm", "Een kubus met een ribbe van 3 cm")
balk3d(p, 260, 400, 240, 240, 160)
p.lijn(260, 440, 500, 440, ROOD, 3)
p.lijn(260, 428, 260, 452, ROOD, 3)
p.lijn(500, 428, 500, 452, ROOD, 3)
p.tekst(380, 480, "3 cm", 30, kleur=ROOD, vet=True)


def dobbelsteen(p, x, y, s, ogen):
    p.rect(x, y, s, s, "#ffffff", DONKER, s * 0.18, 5)
    pos = {1: [(0.5, 0.5)], 2: [(0.25, 0.25), (0.75, 0.75)], 3: [(0.25, 0.25), (0.5, 0.5), (0.75, 0.75)],
           4: [(0.25, 0.25), (0.75, 0.25), (0.25, 0.75), (0.75, 0.75)],
           5: [(0.25, 0.25), (0.75, 0.25), (0.5, 0.5), (0.25, 0.75), (0.75, 0.75)],
           6: [(0.25, 0.25), (0.75, 0.25), (0.25, 0.5), (0.75, 0.5), (0.25, 0.75), (0.75, 0.75)]}
    for fx, fy in pos[ogen]:
        p.cirkel(x + fx * s, y + fy * s, s * 0.08, DONKER, DONKER, 0)


p = prent("dobbelsteen", "Een gewone dobbelsteen: de zes kanten naast elkaar")
for i in range(6):
    dobbelsteen(p, 40 + i * 125, 180, 105, i + 1)

p = prent("zak-2-wit-8-zwart", "Een zak met 2 witte en 8 zwarte ballen")
zak(p, 400, 260, ["#222222", "#ffffff", "#222222", "#222222", "#222222", "#222222", "#ffffff", "#222222", "#222222", "#222222"])

p = prent("fles-1-5l-glazen", "Een fles van 1,5 liter en een glas van 250 ml")
fles(p, 250, 430, "1,5 l")
glas(p, 560, 400, "250 ml")
vraag(p, 680, 300)

p = prent("pizza-8", "Een pizza in 8 gelijke stukken")
taart(p, 400, 250, 210, 8, "#e9b44c")
for a, rr in ((20, 120), (80, 150), (140, 90), (200, 140), (260, 110), (320, 150), (10, 60), (170, 170), (240, 60), (300, 80)):
    r = math.radians(a)
    p.cirkel(400 + rr * math.cos(r), 250 + rr * math.sin(r), 16, ROOD, "#7a2a20", 2)

# ── wiskunde-extra.json ───────────────────────────────────────────────────────
p = prent("strook-2-3-van-90", "Een strook van 90 in 3 gelijke stukken, waarvan 2 gekleurd")
strook(p, 3, 2, 90)

p = prent("klok-13-20", "Een klok die twintig over één aanwijst: de les begint om 13.20 u")
klok(p, 260, 240, 190, 1, 20)
p.rect(510, 150, 250, 150, "#ffffff", DONKER, 10, 3)
p.tekst(635, 210, "LES", 32, vet=True)
p.tekst(635, 262, "50 min", 32, vet=True)
p.tekst(635, 360, "Hoe laat gedaan?", 26, kleur=ROOD, vet=True)

p = prent("balk-4-3-2", "Een balk van 4 cm bij 3 cm bij 2 cm")
balk3d(p, 200, 400, 320, 160, 180)
p.tekst(360, 450, "4 cm", 30, kleur=ROOD, vet=True)
p.tekst(185, 330, "2 cm", 30, "end", ROOD, True)
p.tekst(665, 285, "3 cm", 30, "start", ROOD, True)

p = prent("zak-kaarten-geel-groen", "Een zak met 3 gele en 9 groene kaarten")
p.pad("M250,140 Q190,420 400,430 Q610,420 550,140 Z", "#d9c4a0", BRUIN, 4)
kl = [GEEL, "#5aa05a", "#5aa05a", "#5aa05a", GEEL, "#5aa05a", "#5aa05a", "#5aa05a", "#5aa05a", GEEL, "#5aa05a", "#5aa05a"]
for i, k in enumerate(kl):
    r, c = divmod(i, 4)
    x, y = 280 + c * 62, 200 + r * 70
    p.svg(f'<g transform="rotate({(i * 7) % 21 - 10} {x + 25} {y + 35})">')
    p.rect(x, y, 50, 70, k, DONKER, 6, 3)
    p.svg("</g>")

p = prent("terras-9-5", "Een rechthoekig terras van 9 m bij 5 m")
p.rect(130, 120, 540, 300, "#d8cbb3", DONKER, 0, 4)
p.tekst(400, 100, "9 m", 32, vet=True)
p.tekst(690, 280, "5 m", 32, "start", vet=True)
p.tekst(400, 475, "Hoeveel m² tegels?", 28, kleur=ROOD, vet=True)

p = prent("taart-12", "Een taart in 12 gelijke stukken")
taart(p, 400, 250, 210, 12, "#c97a8a")
p.cirkel(400, 250, 40, "#ffffff", "#c97a8a", 3)

# ── wiskunde-meetkunde.json ───────────────────────────────────────────────────
p = prent("kubus-ribben", "Een kubus waarvan je ook de achterste ribben ziet (stippellijnen)")
balk3d(p, 250, 400, 240, 240, 170, "#e6f0d8", stippel=True)
p.tekst(400, 470, "Hoeveel ribben?", 30, kleur=ROOD, vet=True)

p = prent("cirkel-straal", "Een cirkel met een lijn van het midden tot de rand en een vraagteken")
p.cirkel(400, 250, 200, "#e6f0d8", DONKER, 5)
p.cirkel(400, 250, 8, DONKER, DONKER, 0)
p.lijn(400, 250, 541, 109, ROOD, 6)
vraag(p, 500, 220)

p = prent("piramide", "Een piramide met een vierkant grondvlak")
p.veelhoek([(220, 400), (520, 400), (620, 330)], "#f4d08a", DONKER, 3)
p.veelhoek([(220, 400), (520, 400), (420, 80)], "#e8b04a", DONKER, 4)
p.veelhoek([(520, 400), (620, 330), (420, 80)], "#c98a3d", DONKER, 4)
p.lijn(220, 400, 320, 330, DONKER, 2, True)
p.lijn(320, 330, 620, 330, DONKER, 2, True)
p.lijn(320, 330, 420, 80, DONKER, 2, True)
p.tekst(400, 470, "Hoeveel vlakken?", 30, kleur=ROOD, vet=True)

p = prent("cirkel-diameter", "Een cirkel met een lijn dwars door het midden van rand tot rand en een vraagteken")
p.cirkel(400, 250, 200, "#e6f0d8", DONKER, 5)
p.cirkel(400, 250, 8, DONKER, DONKER, 0)
p.lijn(200, 250, 600, 250, ROOD, 6)
vraag(p, 400, 225)

# ── wiskunde-extra-6de.json ───────────────────────────────────────────────────
p = prent("weegschaal-koekjes", "Een doos koekjes op een weegschaal die 450 g aanwijst")
p.rect(200, 360, 400, 70, "#d0d0d0", DONKER, 10, 4)
p.rect(320, 375, 160, 40, "#e8f4e0", DONKER, 4, 2)
p.tekst(400, 405, "450 g", 30, vet=True)
p.rect(240, 330, 320, 30, "#bdbdbd", DONKER, 6, 3)
p.rect(270, 170, 260, 160, "#c0392b", DONKER, 6, 4)
p.tekst(400, 240, "KOEKJES", 34, kleur="#ffffff", vet=True)
for i in range(4):
    p.cirkel(320 + i * 54, 290, 20, "#e0b070", BRUIN, 2)
p.tekst(400, 480, "doos zelf: 50 g", 28, vet=True)

p = prent("bouwplaat-kruis", "Een kruis van zes vierkantjes: vier op een rij, met boven en onder het tweede vierkantje er nog één")
s = 90
for i in range(4):
    p.rect(355, 70 + i * s, s, s, "#f4d08a", DONKER, 0, 4)
p.rect(355 - s, 70 + s, s, s, "#f4d08a", DONKER, 0, 4)
p.rect(355 + s, 70 + s, s, s, "#f4d08a", DONKER, 0, 4)

p = prent("weide-200-150", "Een rechthoekige weide van 200 m bij 150 m met koeien")
p.rect(160, 110, 480, 320, "#bfe0a0", GROEN, 0, 4)
for x, y in ((280, 230), (470, 330), (520, 190)):
    p.ellips(x, y, 40, 22, "#ffffff", DONKER, 2)
    p.cirkel(x + 40, y - 12, 13, "#ffffff", DONKER, 2)
    p.cirkel(x - 10, y - 4, 8, DONKER, DONKER, 0)
    for dx in (-25, -10, 15, 28):
        p.lijn(x + dx, y + 18, x + dx, y + 38, DONKER, 3)
p.tekst(400, 90, "200 m", 32, vet=True)
p.tekst(660, 280, "150 m", 32, "start", vet=True)
p.tekst(400, 480, "Hoeveel hectare?", 28, kleur=ROOD, vet=True)

p = prent("cilinder", "Een cilinder")
p.rect(280, 130, 240, 270, "#9cc3e6", "none", 0, 0)
p.lijn(280, 130, 280, 400, DONKER, 4)
p.lijn(520, 130, 520, 400, DONKER, 4)
p.pad("M280,400 A120,40 0 0 0 520,400", "#9cc3e6", DONKER, 4)
p.pad("M280,400 A120,40 0 0 1 520,400", "none", DONKER, 2, 'stroke-dasharray="10 8"')
p.ellips(400, 130, 120, 40, "#cfe2f3", DONKER, 4)
p.tekst(400, 480, "Hoe ziet de bouwplaat eruit?", 28, kleur=ROOD, vet=True)


KOPPELING = [
    ("Getallenkennis", 1, "plaatswaarde-2645130"),
    ("Getallenkennis", 8, "getallenas-4-2-4-4"),
    ("Bewerkingen", 6, "strook-3-4-van-60"),
    ("Bewerkingen", 14, "half-en-kwart"),
    ("Meten en metend rekenen", 5, "klok-19-45"),
    ("Meten en metend rekenen", 9, "kubus-3cm"),
    ("Kansrekenen en statistiek", 0, "dobbelsteen"),
    ("Kansrekenen en statistiek", 19, "zak-2-wit-8-zwart"),
    ("Vraagstukken en problemen oplossen", 6, "fles-1-5l-glazen"),
    ("Vraagstukken en problemen oplossen", 11, "pizza-8"),
    ("Bewerkingen", 6, "strook-2-3-van-90", EXTRA),
    ("Meten en metend rekenen", 5, "klok-13-20", EXTRA),
    ("Meten en metend rekenen", 9, "balk-4-3-2", EXTRA),
    ("Kansrekenen en statistiek", 7, "zak-kaarten-geel-groen", EXTRA),
    ("Vraagstukken en problemen oplossen", 5, "terras-9-5", EXTRA),
    ("Vraagstukken en problemen oplossen", 11, "taart-12", EXTRA),
    ("Meetkunde", 2, "kubus-ribben", MEET),
    ("Meetkunde", 12, "cirkel-straal", MEET),
    ("Meetkunde", 17, "piramide", MEET),
    ("Meetkunde", 32, "cirkel-diameter", MEET),
    ("Rekenen en breuken", 15, "pizza-8", BREUK),
    ("Nog meer voor het 6de leerjaar", 16, "weegschaal-koekjes", ZESDE),
    ("Nog meer voor het 6de leerjaar", 21, "weide-200-150", ZESDE),
    ("Nog meer voor het 6de leerjaar", 28, "bouwplaat-kruis", ZESDE),
    ("Nog meer voor het 6de leerjaar", 30, "cilinder", ZESDE),
]
