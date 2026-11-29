"""Beelden bij gewone vragen van biologie 🌌 Beyond doorstroom.

Zelf getekend. Het beeld toont de situatie uit de vraag; de uitkomst of het
begrip staat er nooit op.
KOPPELING: (hoofdstuktitel, vraagnummer vanaf 0, beeldnaam).
"""
import json
import math
from pathlib import Path
from teken import (Prent, mens, boom, DONKER, GROEN, LICHTGROEN, BLAUW, LICHTBLAUW,
                   ORANJE, ROOD, GEEL, GRIJS, LICHTGRIJS, BRUIN, ZAND, PAARS)

MAP = "biologie-beyond"
BEST = "beyond/biologie.json"
PRENTEN = []
KOPPELING = []
_HOOFD = json.loads((Path(__file__).resolve().parents[2] / BEST).read_text(encoding="utf-8"))["hoofdstukken"]


def prent(naam, wat):
    p = Prent(naam, wat)
    PRENTEN.append(p)
    return p


def k(begin, deel, nr, naam):
    for h in _HOOFD:
        if h["titel"].startswith(begin) and h["titel"].endswith(f"deel {deel}"):
            KOPPELING.append((h["titel"], nr, naam))
            return
    raise SystemExit(f"Geen hoofdstuk {begin} deel {deel}")


def vraag(p, x, y, g=48):
    p.tekst(x, y, "?", g, "middle", ROOD, True)


def beker(p, x, y, b=170, h=200, vul=LICHTBLAUW, t=""):
    p.pad(f"M{x},{y - h} L{x},{y} L{x + b},{y} L{x + b},{y - h}", "none", DONKER, 4)
    p.rect(x + 3, y - h * 0.75, b - 6, h * 0.75 - 3, vul, "none", 0, 0)
    if t:
        p.tekst(x + b / 2, y + 36, t, 24, vet=True)


def stamboom_man(p, x, y, vol):
    p.rect(x - 22, y - 22, 44, 44, DONKER if vol else "#ffffff", DONKER, 0, 3)


def stamboom_vrouw(p, x, y, vol):
    p.cirkel(x, y, 23, DONKER if vol else "#ffffff", DONKER, 3)


# --- cel en weefsels ----------------------------------------------------------
p = prent("cel-veel-mitochondria", "Een cel met een kern en heel veel mitochondriën")
p.ellips(400, 250, 330, 200, "#f6ead8", DONKER, 4)
p.cirkel(400, 250, 60, "#d9c3e6", PAARS, 3)
for i in range(22):
    a = i * 2.39996
    r = 95 + (i * 37) % 95
    x, y = 400 + r * math.cos(a) * 1.4, 250 + r * math.sin(a) * 0.85
    rot = (i * 47) % 180
    p.ellips(x, y, 26, 12, "#f0b57a", ORANJE, 2, f'transform="rotate({rot} {x:.0f} {y:.0f})"')
    p.pad(f"M{x - 18:.0f},{y:.0f} q6,-8 12,0 t12,0 t12,0", "none", ORANJE, 1.5, f'transform="rotate({rot} {x:.0f} {y:.0f})"')
k("De cel, de organellen", 1, 14, "cel-veel-mitochondria")

p = prent("darmcel-uitsteeksels", "Een darmcel met aan de kant van de darmholte heel veel kleine vingertjes")
p.rect(250, 170, 300, 280, "#f6ead8", DONKER, 10, 4)
p.cirkel(400, 360, 45, "#d9c3e6", PAARS, 3)
for i in range(15):
    x = 262 + i * 19.5
    p.rect(x, 105, 14, 70, "#f6ead8", DONKER, 7, 2)
p.tekst(400, 70, "darmholte", 26, vet=True, kleur=GRIJS)
p.rect(560, 170, 30, 280, "#efe4d0", GRIJS, 6, 2)
p.rect(210, 170, 30, 280, "#efe4d0", GRIJS, 6, 2)
k("Celdifferentiatie, weefsels en celtypes", 2, 14, "darmcel-uitsteeksels")

# --- enzymen, osmose -----------------------------------------------------------
p = prent("enzym-37-70", "Twee bekers met een enzym: één bij 37 °C en één bij 70 °C, met een vraagteken bij de tweede")
for x, t, kl in ((120, "37 °C", ORANJE), (480, "70 °C", ROOD)):
    beker(p, x, 400, 200, 220, LICHTBLAUW)
    p.pad(f"M{x + 60},{300} a40,40 0 1,1 60,30 l-30,-10 z", LICHTGROEN, GROEN, 3)
    p.rect(x + 160, 120, 18, 200, "#ffffff", DONKER, 9, 3)
    p.cirkel(x + 169, 330, 18, kl, DONKER, 3)
    p.tekst(x + 100, 460, t, 30, vet=True, kleur=kl)
vraag(p, 600, 230)
k("Enzymen, transport door membranen", 1, 8, "enzym-37-70")

p = prent("gekookte-lever", "Een proefbuis met waterstofperoxide en een stukje gekookte lever; ernaast een pannetje met kokend water")
p.rect(230, 60, 90, 340, "#ffffff", DONKER, 0, 4)
p.ellips(275, 400, 45, 20, "#ffffff", DONKER, 4)
p.rect(234, 180, 82, 220, LICHTBLAUW, "none", 0, 0)
p.ellips(275, 340, 32, 20, "#8a5a44", DONKER, 3)
p.tekst(275, 460, "waterstofperoxide", 22, vet=True)
p.pad("M470,250 L470,360 Q470,390 500,390 L650,390 Q680,390 680,360 L680,250 Z", LICHTGRIJS, DONKER, 4)
p.lijn(680, 270, 750, 260, DONKER, 6)
for x in (520, 570, 620):
    p.pad(f"M{x},230 q-12,-20 0,-40 q12,-20 0,-40", "none", GRIJS, 3)
p.ellips(575, 300, 30, 18, "#8a5a44", DONKER, 3)
p.pijl(530, 300, 330, 330, GRIJS, 3, stippel=True)
k("Enzymen, transport door membranen", 1, 17, "gekookte-lever")

p = prent("cel-in-zuiver-water", "Een rode bloedcel in een beker met zuiver water, met een vraagteken")
beker(p, 270, 420, 260, 330, "#e8f3fb", "zuiver water")
p.ellips(400, 270, 55, 30, "#e45b4f", ROOD, 3)
p.ellips(400, 270, 25, 10, "#c9443a", "none", 0)
vraag(p, 480, 220)
k("Enzymen, transport door membranen", 2, 7, "cel-in-zuiver-water")

p = prent("plantencel-zout", "Een plantencel in een beker met een sterke zoutoplossing, met een vraagteken")
beker(p, 240, 430, 320, 340, "#f1ede0", "sterke zoutoplossing")
p.rect(330, 190, 140, 150, "#e7f2d8", GROEN, 10, 5)
p.rect(345, 205, 110, 120, LICHTBLAUW, BLAUW, 20, 2)
for x, y in ((280, 380), (510, 380), (300, 160), (520, 200), (420, 380)):
    p.rect(x, y, 10, 10, "#ffffff", GRIJS, 1, 1)
vraag(p, 500, 170)
k("Enzymen, transport door membranen", 2, 9, "plantencel-zout")

# --- fotosynthese ---------------------------------------------------------------
p = prent("waterplant-lamp", "Een lamp die steeds dichter bij een buis met een waterplant komt; de plant geeft gasbelletjes af")
p.rect(470, 90, 120, 330, "#e8f3fb", DONKER, 10, 4)
for i in range(4):
    p.pad(f"M530,{400 - i * 5} q{20 - i * 12},-80 {-10 + i * 6},-170", "none", GROEN, 6)
for y in (170, 140, 115, 160, 130):
    p.cirkel(535 + (y % 3) * 6, y, 6, "#ffffff", BLAUW, 2)
for x, kl in ((120, "#f7e9a6"), (250, "#f2dc6b"), (360, GEEL)):
    p.pad(f"M{x - 30},200 L{x + 30},200 L{x + 15},260 L{x - 15},260 Z", kl, DONKER, 3)
    p.lijn(x, 260, x, 430, DONKER, 4)
p.pijl(110, 460, 380, 460, GRIJS, 4)
p.tekst(245, 120, "meer licht", 26, vet=True, kleur=GRIJS)
k("Fotosynthese, celademhaling en gisting", 1, 12, "waterplant-lamp")

p = prent("plant-in-donker", "Een plant in een pot onder een donkere doos, buiten is het nacht")
p.rect(0, 0, 800, 500, "#2c3445", "none", 0, 0)
p.cirkel(680, 90, 40, "#f3f0d0", "none", 0)
p.cirkel(700, 80, 36, "#2c3445", "none", 0)
p.rect(230, 140, 340, 300, "#1a1f29", "#8a8470", 6, 4)
p.pad("M340,400 L460,400 L445,440 L355,440 Z", BRUIN, DONKER, 3)
p.pad("M400,400 L400,260", "none", "#4f7a3a", 6)
for s in (-1, 1):
    p.ellips(400 + s * 40, 300, 38, 16, "#4f7a3a", "none", 0, f'transform="rotate({s * -25} {400 + s * 40} 300)"')
k("Fotosynthese, celademhaling en gisting", 1, 19, "plant-in-donker")

# --- afweer en bloed --------------------------------------------------------------
p = prent("hondenbeet-spuit", "Iemand met een beet in de arm krijgt meteen een spuit; ernaast een hond")
p.ellips(220, 330, 110, 55, "#d9a066", BRUIN, 4)
p.cirkel(330, 270, 45, "#d9a066", BRUIN, 4)
p.ellips(360, 290, 28, 20, "#e7b980", BRUIN, 3)
for x in (150, 180, 260, 290):
    p.rect(x, 370, 18, 70, "#d9a066", BRUIN, 5, 3)
p.lijn(30, 440, 770, 440, DONKER, 3)
p.rect(470, 230, 290, 70, "#f3d9c0", DONKER, 35, 4)
for x in (560, 580, 600):
    p.cirkel(x, 265, 5, ROOD, ROOD, 1)
p.rect(520, 140, 160, 22, "#d8e6ee", DONKER, 4, 3)
p.lijn(500, 151, 520, 151, DONKER, 2)
p.lijn(500, 151, 540, 230, DONKER, 2)
p.rect(680, 145, 40, 12, GRIJS, GRIJS, 2, 1)
k("Immunisatie, bloedgroepen en falende afweer", 1, 6, "hondenbeet-spuit")

p = prent("bloedzak-a-naar-b", "Een bloedzak met groep A hangt aan een baxterpaal en loopt naar iemand met bloedgroep B")
p.lijn(200, 60, 200, 440, GRIJS, 6)
p.lijn(140, 440, 260, 440, GRIJS, 6)
p.lijn(200, 70, 290, 70, GRIJS, 5)
p.rect(240, 80, 100, 140, "#e45b4f", ROOD, 16, 4)
p.rect(260, 110, 60, 50, "#ffffff", DONKER, 6, 2)
p.tekst(290, 147, "A", 34, vet=True)
p.pad("M290,220 Q300,330 470,300", "none", ROOD, 4)
p.rect(460, 250, 300, 80, "#f3d9c0", DONKER, 40, 4)
p.cirkel(610, 200, 45, "#ffffff", DONKER, 3)
p.tekst(610, 213, "B", 36, vet=True)
p.lijn(610, 245, 600, 260, DONKER, 2)
vraag(p, 420, 230)
k("Immunisatie, bloedgroepen en falende afweer", 1, 17, "bloedzak-a-naar-b")

# --- erfelijkheid --------------------------------------------------------------
p = prent("ouders-ab-o", "Twee ouders met bloedgroep AB en O, en drie kinderen met een vraagteken")
for x, t in ((280, "AB"), (520, "O")):
    mens(p, x, 220, 2.6)
    p.rect(x - 38, 30, 76, 40, "#ffffff", ROOD, 8, 3)
    p.tekst(x, 60, t, 26, vet=True, kleur=ROOD)
p.lijn(300, 160, 500, 160, DONKER, 3)
p.lijn(400, 160, 400, 270, DONKER, 3)
p.lijn(220, 270, 580, 270, DONKER, 3)
for x in (220, 400, 580):
    p.lijn(x, 270, x, 300, DONKER, 3)
    mens(p, x, 440, 2.0, GRIJS)
    vraag(p, x + 45, 360, 40)
k("Overerving en de wetten van Mendel", 2, 4, "ouders-ab-o")

p = prent("stamboom-gezonde-ouders", "Een kleine stamboom: twee gezonde ouders (open symbolen) en een kind met de aandoening (gekleurd)")
stamboom_man(p, 300, 150, False)
stamboom_vrouw(p, 500, 150, False)
p.lijn(322, 150, 477, 150, DONKER, 3)
p.lijn(400, 150, 400, 240, DONKER, 3)
p.lijn(280, 240, 520, 240, DONKER, 3)
for x, vol, man in ((280, False, False), (400, True, True), (520, False, True)):
    p.lijn(x, 240, x, 300, DONKER, 3)
    (stamboom_man if man else stamboom_vrouw)(p, x, 325, vol)
k("Overerving en de wetten van Mendel", 2, 15, "stamboom-gezonde-ouders")

p = prent("stamboom-elke-generatie", "Een stamboom van drie generaties: in elke generatie heeft iemand de aandoening, zowel mannen als vrouwen")
stamboom_man(p, 330, 70, True)
stamboom_vrouw(p, 470, 70, False)
p.lijn(352, 70, 447, 70, DONKER, 3)
p.lijn(400, 70, 400, 140, DONKER, 3)
p.lijn(230, 140, 570, 140, DONKER, 3)
for x, vol, man in ((230, False, True), (400, True, False), (570, True, True)):
    p.lijn(x, 140, x, 190, DONKER, 3)
    (stamboom_man if man else stamboom_vrouw)(p, x, 213, vol)
stamboom_man(p, 520, 213, False)
p.lijn(423, 213, 498, 213, DONKER, 3)
p.lijn(460, 213, 460, 300, DONKER, 3)
p.lijn(380, 300, 540, 300, DONKER, 3)
for x, vol, man in ((380, True, True), (460, False, False), (540, True, False)):
    p.lijn(x, 300, x, 345, DONKER, 3)
    (stamboom_man if man else stamboom_vrouw)(p, x, 368, vol)
p.tekst(120, 78, "I", 30, vet=True, kleur=GRIJS)
p.tekst(120, 222, "II", 30, vet=True, kleur=GRIJS)
p.tekst(120, 377, "III", 30, vet=True, kleur=GRIJS)
k("Overerving en de wetten van Mendel", 2, 18, "stamboom-elke-generatie")

p = prent("codons-substitutie", "Twee rijen codons: AUG GCU UCA en AUG GCC UCA; de veranderde letter is omcirkeld")
for y, codons in ((150, ("AUG", "GCU", "UCA")), (330, ("AUG", "GCC", "UCA"))):
    for i, c in enumerate(codons):
        x = 150 + i * 190
        p.rect(x, y - 55, 160, 80, "#eef3e6" if y == 150 else "#fff3c4", DONKER, 10, 3)
        p.tekst(x + 80, y, c, 44, vet=True)
p.cirkel(477, 312, 30, "none", ROOD, 4)
p.pijl(400, 190, 400, 260, GRIJS, 4)
vraag(p, 720, 320)
k("Mutaties, mutagenen en kanker", 1, 8, "codons-substitutie")

p = prent("plant-zon-schaduw", "Twee planten uit hetzelfde zaad: links in de zon groot, rechts in de schaduw klein")
p.lijn(40, 440, 760, 440, DONKER, 3)
p.cirkel(110, 90, 45, GEEL, ORANJE, 3)
p.rect(470, 60, 300, 380, "#d9dde3", "none", 0, 0)
boom(p, 650, 440, 3.2)
for x, h in ((260, 260), (540, 110)):
    p.pad(f"M{x - 40},440 L{x + 40},440 L{x + 30},400 L{x - 30},400 Z", BRUIN, DONKER, 3)
    p.lijn(x, 400, x, 400 - h, "#4f7a3a", 6)
    for j in range(1, 4):
        yy = 400 - h * j / 4
        p.ellips(x - 25, yy, 26, 11, "#6e9a4c", GROEN, 2)
        p.ellips(x + 25, yy - 10, 26, 11, "#6e9a4c", GROEN, 2)
k("Genregulatie, epigenetica en nature of nurture", 2, 15, "plant-zon-schaduw")

p = prent("tweeling-apart", "Een eeneiige tweeling, apart opgegroeid, staat naast elkaar en is niet even groot")
p.lijn(100, 440, 700, 440, DONKER, 3)
mens(p, 320, 440, 5.6, BLAUW)
mens(p, 480, 440, 4.9, BLAUW)
p.lijn(250, 180, 400, 180, GRIJS, 2, True)
p.lijn(420, 215, 560, 215, GRIJS, 2, True)
k("Genregulatie, epigenetica en nature of nurture", 2, 11, "tweeling-apart")

# --- evolutie -----------------------------------------------------------------
p = prent("fossiel-pootvinnen", "Gesteentelagen met in een oude, diepe laag een fossiele vis met vinnen die op pootjes lijken")
for i, kl in enumerate(("#e9d7a8", "#d8c08a", "#c9a874", "#b98f5f", "#a87d52")):
    p.rect(0, 60 + i * 88, 800, 88, kl, DONKER, 0, 2)
p.ellips(420, 410, 110, 32, "#e9e2cf", DONKER, 3)
p.veelhoek([(530, 410), (580, 380), (580, 440)], "#e9e2cf", DONKER, 3)
p.cirkel(335, 402, 6, DONKER, DONKER, 1)
for x in (380, 450):
    p.pad(f"M{x},438 l-10,30 l14,0 M{x - 10},468 l-6,6 M{x - 3},468 l-2,8 M{x + 4},468 l2,7", "none", DONKER, 3)
p.tekst(60, 40, "jong", 22, "start", GRIJS, True)
p.tekst(60, 485, "oud", 22, "start", "#ffffff", True)
k("Argumenten voor evolutie", 1, 19, "fossiel-pootvinnen")

p = prent("eiland-storm-hagedissen", "Een eilandje na een storm met omgewaaide bomen; er zijn nog vijf hagedissen over")
p.rect(0, 0, 800, 500, LICHTBLAUW, "none", 0, 0)
p.ellips(400, 360, 330, 110, ZAND, BRUIN, 3)
for x, a in ((240, -70), (520, 75)):
    p.lijn(x, 330, x + 120 * math.cos(math.radians(a)) * (1 if a > 0 else -1), 330 - 20, BRUIN, 10)
for x, y in ((300, 380), (360, 340), (430, 395), (480, 350), (540, 390)):
    p.ellips(x, y, 22, 8, "#6e9a4c", GROEN, 2)
    p.lijn(x - 22, y, x - 45, y + 6, GROEN, 4)
    p.cirkel(x + 24, y - 2, 7, "#6e9a4c", GROEN, 2)
for i in range(4):
    p.pad(f"M{80 + i * 40},{90 + i * 10} q40,-20 80,0", "none", "#ffffff", 4)
k("Selectie, soortvorming en de menswording", 1, 13, "eiland-storm-hagedissen")

p = prent("twee-kikkers-kwaken", "Twee kikkers in hetzelfde moeras met een ander kwaakgeluid")
p.rect(0, 300, 800, 200, "#9cc5a1", "none", 0, 0)
for x, kl, golf in ((230, "#6e9a4c", "M0,0 q15,-25 30,0 t30,0 t30,0"), (570, "#8fb44a", "M0,0 l15,-25 l15,25 l15,-25 l15,25 l15,-25 l15,25")):
    p.ellips(x, 330, 70, 45, kl, DONKER, 3)
    p.cirkel(x - 35, 285, 16, "#ffffff", DONKER, 3)
    p.cirkel(x + 35, 285, 16, "#ffffff", DONKER, 3)
    p.cirkel(x - 35, 285, 6, DONKER, DONKER, 1)
    p.cirkel(x + 35, 285, 6, DONKER, DONKER, 1)
    p.ellips(x, 365, 40, 18, "#f5f0c8", DONKER, 2)
    p.pad(golf, "none", DONKER, 4, f'transform="translate({x - 45},180)"')
k("Selectie, soortvorming en de menswording", 2, 4, "twee-kikkers-kwaken")

# --- labo en onderzoek --------------------------------------------------------------
p = prent("warme-kolf-koude-tafel", "Een kolf die net van de brander komt, wordt op een koude stenen tafel gezet")
p.rect(40, 360, 720, 90, "#c9ccd1", DONKER, 0, 3)
for x in range(80, 760, 120):
    p.lijn(x, 360, x + 40, 450, "#b0b4ba", 2)
p.pad("M370,140 L370,220 L290,350 L510,350 L430,220 L430,140 Z", "#fde7c6", DONKER, 4)
p.rect(270, 290, 260, 60, "#f7c98a", "none", 0, 0)
p.pad("M370,140 L370,220 L290,350 L510,350 L430,220 L430,140 Z", "none", DONKER, 4)
for x in (360, 400, 440):
    p.pad(f"M{x},120 q-10,-18 0,-36 q10,-18 0,-36", "none", ORANJE, 3)
p.tekst(640, 330, "koud", 26, vet=True, kleur=BLAUW)
p.tekst(160, 120, "heet", 26, vet=True, kleur=ROOD)
k("Veilig en duurzaam werken in het labo", 1, 18, "warme-kolf-koude-tafel")

p = prent("meststof-zon-schaduw", "Proef: tien planten met meststof in de zon en tien planten zonder meststof in de schaduw")
p.lijn(30, 440, 770, 440, DONKER, 3)
p.cirkel(90, 80, 40, GEEL, ORANJE, 3)
p.rect(420, 40, 360, 400, "#d9dde3", "none", 0, 0)
for g, (x0, kl) in enumerate(((60, "#6e9a4c"), (440, "#6e9a4c"))):
    for i in range(5):
        for r in range(2):
            x = x0 + 30 + i * 62
            y = 440 - r * 70
            p.pad(f"M{x - 18},{y} L{x + 18},{y} L{x + 13},{y - 24} L{x - 13},{y - 24} Z", BRUIN, DONKER, 2)
            p.lijn(x, y - 24, x, y - 50, GROEN, 4)
            p.ellips(x - 9, y - 46, 10, 5, kl, GROEN, 1)
            p.ellips(x + 9, y - 52, 10, 5, kl, GROEN, 1)
p.rect(120, 140, 200, 60, "#ffffff", DONKER, 8, 3)
p.tekst(220, 180, "met meststof", 24, vet=True)
p.rect(500, 140, 220, 60, "#ffffff", DONKER, 8, 3)
p.tekst(610, 180, "zonder meststof", 24, vet=True)
k("Wetenschappelijk onderzoek, ontwerpen en STEM", 1, 9, "meststof-zon-schaduw")
