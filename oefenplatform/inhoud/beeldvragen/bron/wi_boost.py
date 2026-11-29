"""Beelden bij gewone vragen van wiskunde 🚀 Boost doorstroom (gevorderd en basis).

Allemaal zelf getekend. Wat gevraagd wordt, staat er als vraagteken op; de
uitkomst staat er nooit op. Een paar tekeningen horen bij allebei de vakken.
KOPPELING: (hoofdstuktitel, vraagnummer vanaf 0, beeldnaam[, importbestand]).
"""
import math
from teken import (Prent, mens, huis, boom, DONKER, GROEN, LICHTGROEN, BLAUW, LICHTBLAUW,
                   ORANJE, ROOD, GEEL, GRIJS, LICHTGRIJS, BRUIN, ZAND, PAARS)

MAP = "wiskunde-boost"
BASIS = "boost-doorstroom/wiskunde-basis.json"
T = lambda s, n: f"{s} — deel {n}"  # noqa: E731
PRENTEN = []


def prent(naam, wat):
    p = Prent(naam, wat)
    PRENTEN.append(p)
    return p


def vraag(p, x, y, g=48):
    p.tekst(x, y, "?", g, "middle", ROOD, True)


def grond(p, y=440):
    p.rect(0, y, 800, 500 - y, "#d7e8c4", "none", 0, 0)


def boog(p, cx, cy, r, a1, a2, kleur=ROOD):
    """Hoekboogje van a1 naar a2 graden (wiskundig, tegen de klok, y naar boven)."""
    x1, y1 = cx + r * math.cos(math.radians(a1)), cy - r * math.sin(math.radians(a1))
    x2, y2 = cx + r * math.cos(math.radians(a2)), cy - r * math.sin(math.radians(a2))
    p.pad(f"M{x1:.1f},{y1:.1f} A{r},{r} 0 0 0 {x2:.1f},{y2:.1f}", "none", kleur, 4)


def ladder(p, x1, y1, x2, y2):
    p.lijn(x1 - 10, y1, x2 - 10, y2, BRUIN, 6)
    p.lijn(x1 + 10, y1, x2 + 10, y2, BRUIN, 6)
    for i in range(1, 9):
        t = i / 9
        x, y = x1 + (x2 - x1) * t, y1 + (y2 - y1) * t
        p.lijn(x - 10, y, x + 10, y, BRUIN, 4)


def raster(p, x0, y0, n, m, s):
    for i in range(n + 1):
        p.lijn(x0 + i * s, y0, x0 + i * s, y0 - m * s, "#e3e3e3", 2)
    for j in range(m + 1):
        p.lijn(x0, y0 - j * s, x0 + n * s, y0 - j * s, "#e3e3e3", 2)
    p.pijl(x0, y0, x0 + n * s + 20, y0, DONKER, 3, 16)
    p.pijl(x0, y0, x0, y0 - m * s - 20, DONKER, 3, 16)
    p.tekst(x0 + n * s + 24, y0 + 8, "x", 24, "start")
    p.tekst(x0 - 8, y0 - m * s - 22, "y", 24, "end")


def boompje(p, x, y, h):
    p.rect(x - 10, y - h * 0.4, 20, h * 0.4, BRUIN, DONKER, 0, 3)
    p.ellips(x, y - h * 0.65, h * 0.28, h * 0.38, "#7fb069", GROEN, 3)


def venn(p, links, rechts, totaal, a, b, ab, vraag_waar):
    p.rect(60, 40, 680, 420, "#ffffff", DONKER, 16, 3)
    p.tekst(90, 80, totaal, 26, "start", vet=True)
    p.cirkel(320, 270, 150, "#bcd6ee", BLAUW, 4, 'fill-opacity="0.6"')
    p.cirkel(480, 270, 150, "#f6e7a6", ORANJE, 4, 'fill-opacity="0.6"')
    p.tekst(250, 150, links, 26, vet=True, kleur=BLAUW)
    p.tekst(550, 150, rechts, 26, vet=True, kleur=ORANJE)
    p.tekst(250, 290, a, 34, vet=True)
    p.tekst(550, 290, b, 34, vet=True)
    p.tekst(400, 290, ab, 34, vet=True)
    vraag(p, *vraag_waar)


# ── Een opgave aanpakken ────────────────────────────────────────────────────
p = prent("ladder-muur", "Een ladder staat schuin tegen een muur")
grond(p)
p.rect(560, 60, 120, 380, "#d9c3a5", DONKER, 0, 3)
for y in range(90, 440, 40):
    p.lijn(560, y, 680, y, "#b89a78", 2)
ladder(p, 330, 440, 560, 110)
vraag(p, 300, 200, 56)

p = prent("toren-kijkhoek", "Iemand kijkt naar de top van een toren; de afstand en de kijkhoek zijn gegeven, de hoogte is een vraagteken")
grond(p)
p.rect(560, 80, 110, 360, "#cfc6b3", DONKER, 0, 3)
p.veelhoek([(550, 80), (615, 20), (680, 80)], ROOD, DONKER, 3)
mens(p, 140, 440, 1.6)
p.lijn(140, 365, 560, 80, GRIJS, 3, True)
p.lijn(140, 365, 560, 365, GRIJS, 3, True)
boog(p, 140, 365, 70, 0, 34)
p.tekst(240, 350, "α", 30, kleur=ROOD, vet=True)
p.pijl(150, 470, 550, 470, DONKER, 3, 14)
p.pijl(550, 470, 150, 470, DONKER, 3, 14)
p.tekst(350, 462, "afstand", 24, vet=True)
p.tekst(720, 260, "h", 32, vet=True)
vraag(p, 760, 264, 44)

# ── Logica ──────────────────────────────────────────────────────────────────


def schakelaar(p, x, y, t):
    p.cirkel(x, y, 7, DONKER, DONKER, 0)
    p.cirkel(x + 80, y, 7, DONKER, DONKER, 0)
    p.lijn(x, y, x + 70, y - 36, DONKER, 5)
    p.tekst(x + 40, y + 42, t, 22, vet=True)


def lampje(p, x, y):
    p.cirkel(x, y, 34, "#fff7c2", DONKER, 4)
    p.lijn(x - 24, y - 24, x + 24, y + 24, DONKER, 3)
    p.lijn(x - 24, y + 24, x + 24, y - 24, DONKER, 3)


p = prent("lamp-twee-schakelaars", "Een lamp met twee schakelaars na elkaar in dezelfde kring")
p.pad("M100,380 L100,150 L180,150 M260,150 L380,150 M460,150 L580,150 M640,150 L700,150 L700,380 L100,380", "none", DONKER, 5)
schakelaar(p, 180, 150, "hoofdschakelaar")
schakelaar(p, 380, 150, "wandschakelaar")
lampje(p, 610, 150)
p.rect(330, 355, 140, 50, "#ffffff", "none", 0, 0)
p.lijn(370, 345, 370, 415, DONKER, 5)
p.lijn(400, 360, 400, 400, DONKER, 9)
vraag(p, 610, 260, 52)

p = prent("alarm-deur-raam", "Een huis met een deur en een raam die allebei met een alarmbel verbonden zijn")
p.rect(120, 160, 330, 260, "#f3e3c3", DONKER, 0, 4)
p.veelhoek([(100, 160), (285, 50), (470, 160)], ROOD, DONKER, 4)
p.rect(170, 290, 80, 130, BRUIN, DONKER, 0, 3)
p.rect(320, 230, 90, 80, LICHTBLAUW, DONKER, 0, 3)
p.tekst(210, 460, "deur", 26, vet=True)
p.tekst(365, 345, "raam", 26, vet=True)
p.cirkel(640, 200, 60, GEEL, DONKER, 4)
p.rect(632, 255, 16, 20, DONKER, DONKER, 0, 0)
p.lijn(250, 350, 520, 350, GRIJS, 3, True)
p.lijn(410, 270, 520, 270, GRIJS, 3, True)
p.lijn(520, 270, 520, 350, GRIJS, 3, True)
p.lijn(520, 310, 580, 230, GRIJS, 3, True)
p.tekst(640, 315, "alarm", 26, vet=True)
vraag(p, 640, 400, 52)

# ── Afronden en wetenschappelijke notatie ───────────────────────────────────
p = prent("weegschaal-2-5", "Een digitale weegschaal die 2,5 kg toont")
p.rect(200, 180, 400, 220, "#e6e2d6", DONKER, 24, 4)
p.rect(240, 120, 320, 50, "#cfcfcf", DONKER, 10, 3)
p.rect(290, 270, 220, 90, "#203020", DONKER, 10, 3)
p.tekst(400, 335, "2,5 kg", 50, kleur="#a8f0a0", vet=True)
vraag(p, 680, 300, 56)

p = prent("aarde-zon", "De zon en de aarde met een pijl ertussen van 1,5 · 10¹¹ meter; in kilometer is een vraagteken")
p.cirkel(110, 250, 120, "#f6b93b", ORANJE, 4)
p.cirkel(700, 250, 30, BLAUW, DONKER, 3)
p.pijl(240, 250, 660, 250, DONKER, 4, 18)
p.pijl(660, 250, 240, 250, DONKER, 4, 18)
p.tekst(450, 220, "1,5 · 10¹¹ m", 34, vet=True)
p.tekst(450, 320, "in km:", 30, vet=True)
vraag(p, 450, 385, 56)

# ── Ruimtefiguren en schaal ─────────────────────────────────────────────────
p = prent("balk", "Een balk in perspectief, met de verborgen ribben in stippellijn")
a, b_, c, d = (220, 400), (520, 400), (520, 220), (220, 220)
o = (130, -100)
p.veelhoek([a, b_, c, d], "#dbe8f5", DONKER, 4)
p.veelhoek([d, c, (c[0] + o[0], c[1] + o[1]), (d[0] + o[0], d[1] + o[1])], "#c6dbef", DONKER, 4)
p.veelhoek([b_, (b_[0] + o[0], b_[1] + o[1]), (c[0] + o[0], c[1] + o[1]), c], "#a9c7e3", DONKER, 4)
e = (a[0] + o[0], a[1] + o[1])
p.lijn(a[0], a[1], e[0], e[1], GRIJS, 3, True)
p.lijn(e[0], e[1], b_[0] + o[0], b_[1] + o[1], GRIJS, 3, True)
p.lijn(e[0], e[1], d[0] + o[0], d[1] + o[1], GRIJS, 3, True)
vraag(p, 730, 260, 56)

p = prent("kaart-8cm", "Een stukje landkaart met schaal 1 : 25 000; een weg meet 8 cm op de kaart")
p.rect(80, 40, 640, 330, "#f1f5e6", DONKER, 10, 3)
p.ellips(600, 120, 80, 40, LICHTBLAUW, BLAUW, 2)
p.pad("M150,300 C260,260 340,300 420,240 S600,200 650,260", "none", ORANJE, 8)
p.tekst(700, 355, "1 : 25 000", 26, "end", vet=True)
p.rect(150, 400, 400, 40, GEEL, DONKER, 4, 3)
for i in range(9):
    p.lijn(150 + i * 50, 400, 150 + i * 50, 420 if i % 2 else 430, DONKER, 2)
p.tekst(350, 475, "8 cm op de kaart", 26, vet=True)
p.tekst(640, 430, "echt:", 26, vet=True)
vraag(p, 710, 436, 48)

p = prent("kaart-4cm", "Een stukje landkaart met schaal 1 : 25 000 en een lijntje van 4 cm")
p.rect(80, 40, 640, 330, "#f1f5e6", DONKER, 10, 3)
p.ellips(220, 120, 80, 40, LICHTBLAUW, BLAUW, 2)
huis(p, 520, 260, 50)
huis(p, 600, 270, 46)
p.cirkel(300, 280, 9, ROOD, ROOD, 0)
p.cirkel(500, 280, 9, ROOD, ROOD, 0)
p.lijn(300, 280, 500, 280, ROOD, 4, True)
p.tekst(700, 355, "1 : 25 000", 26, "end", vet=True)
p.tekst(400, 420, "4 cm op de kaart", 28, vet=True)
p.tekst(400, 470, "in het echt:", 28, vet=True)
vraag(p, 530, 476, 48)

# ── Pythagoras en goniometrie ───────────────────────────────────────────────
p = prent("ladder-5-3", "Een ladder van 5 m tegen een muur, de voet 3 m van de muur; de hoogte is een vraagteken")
grond(p)
p.rect(560, 20, 120, 420, "#d9c3a5", DONKER, 0, 3)
ladder(p, 260, 440, 550, 40)
p.pijl(260, 470, 560, 470, DONKER, 3, 14)
p.pijl(560, 470, 260, 470, DONKER, 3, 14)
p.tekst(410, 462, "3 m", 28, vet=True)
p.tekst(360, 220, "5 m", 32, vet=True)
p.lijn(710, 40, 710, 440, ROOD, 3, True)
vraag(p, 750, 260, 52)

p = prent("boom-kijkhoek", "Iemand kijkt onder een hoek naar de top van een boom; de afstand tot de boom is gekend")
grond(p)
boompje(p, 620, 440, 380)
mens(p, 140, 440, 1.6)
p.lijn(140, 365, 620, 80, GRIJS, 3, True)
p.lijn(140, 365, 620, 365, GRIJS, 3, True)
boog(p, 140, 365, 70, 0, 31)
p.tekst(240, 352, "α", 30, kleur=ROOD, vet=True)
p.tekst(380, 470, "afstand", 26, vet=True)
vraag(p, 730, 250, 52)

p = prent("boom-45", "Iemand staat 20 m van een boom en kijkt onder 45° naar de top")
grond(p)
boompje(p, 600, 440, 360)
mens(p, 160, 440, 1.6)
p.lijn(160, 365, 600, 80, GRIJS, 3, True)
p.lijn(160, 365, 600, 365, GRIJS, 3, True)
boog(p, 160, 365, 70, 0, 33)
p.tekst(275, 352, "45°", 28, kleur=ROOD, vet=True)
p.pijl(170, 475, 590, 475, DONKER, 3, 14)
p.pijl(590, 475, 170, 475, DONKER, 3, 14)
p.tekst(380, 467, "20 m", 26, vet=True)
vraag(p, 720, 250, 52)

p = prent("landmeters-boom", "Twee landmeters staan 200 m uit elkaar en meten elk een hoek naar dezelfde boom aan de overkant van een rivier")
p.rect(0, 150, 800, 110, LICHTBLAUW, "none", 0, 0)
boompje(p, 430, 140, 120)
for x in (180, 620):
    p.lijn(x - 20, 420, x, 360, DONKER, 4)
    p.lijn(x + 20, 420, x, 360, DONKER, 4)
    p.rect(x - 14, 344, 28, 18, GRIJS, DONKER, 3, 2)
p.lijn(180, 360, 620, 360, DONKER, 3)
p.lijn(180, 360, 430, 110, GRIJS, 3, True)
p.lijn(620, 360, 430, 110, GRIJS, 3, True)
boog(p, 180, 360, 60, 0, 45)
boog(p, 620, 360, 60, 135, 180)
p.tekst(260, 345, "α", 28, kleur=ROOD, vet=True)
p.tekst(540, 345, "β", 28, kleur=ROOD, vet=True)
p.tekst(400, 470, "200 m", 28, vet=True)
vraag(p, 500, 200, 48)

# ── Vectoren ────────────────────────────────────────────────────────────────
p = prent("vector-a-b", "Een rooster met de punten A(1, 2) en B(4, 7) en een pijl van A naar B")
raster(p, 260, 460, 6, 8, 50)
ax, ay, bx, by = 260 + 50, 460 - 100, 260 + 200, 460 - 350
p.pijl(ax, ay, bx, by, BLAUW, 5, 20)
p.cirkel(ax, ay, 8, DONKER, DONKER, 0)
p.cirkel(bx, by, 8, DONKER, DONKER, 0)
p.tekst(ax - 14, ay + 6, "A", 28, "end", vet=True)
p.tekst(bx + 14, by + 6, "B", 28, "start", vet=True)
vraag(p, 640, 260, 56)

p = prent("boot-stroming", "Een boot vaart naar het noorden terwijl de stroming naar het oosten duwt")
p.rect(0, 0, 800, 500, LICHTBLAUW, "none", 0, 0)
for y in (80, 200, 320, 440):
    p.pad(f"M40,{y} q40,-14 80,0 t80,0 t80,0", "none", "#ffffff", 3)
p.veelhoek([(300, 330), (330, 260), (360, 330)], "#ffffff", DONKER, 3)
p.pijl(330, 250, 330, 90, ROOD, 7, 26)
p.tekst(350, 120, "boot", 26, "start", ROOD, True)
p.pijl(370, 300, 580, 300, BLAUW, 7, 26)
p.tekst(480, 345, "stroming", 26, vet=True, kleur=BLAUW)
p.tekst(330, 60, "N", 30, vet=True)
vraag(p, 560, 160, 60)

# ── Formules en vergelijkingen ──────────────────────────────────────────────
p = prent("driehoek-hoogte", "Een driehoek met basis 6 en oppervlakte 12; de hoogte is een vraagteken")
p.veelhoek([(180, 400), (620, 400), (460, 120)], "#dbe8f5", DONKER, 4)
p.lijn(460, 120, 460, 400, ROOD, 3, True)
p.rect(460, 380, 20, 20, "none", ROOD, 0, 2)
p.tekst(400, 445, "b = 6", 30, vet=True)
vraag(p, 500, 270, 50)
p.tekst(240, 180, "A = 12", 32, vet=True, kleur=BLAUW)

p = prent("rechthoek-40", "Een rechthoek met oppervlakte 40 m²; de lengte is 3 m meer dan de breedte, de breedte is een vraagteken")
p.rect(170, 120, 460, 260, "#eef3e6", DONKER, 0, 4)
p.tekst(400, 265, "40 m²", 44, vet=True)
p.tekst(130, 265, "?", 52, "end", ROOD, True)
p.tekst(400, 430, "breedte + 3 m", 30, vet=True)

p = prent("tabel-4-7-10", "Een tabel met x = 1, 2, 3 en de waarden 4, 7, 10")
p.rect(150, 140, 500, 160, "#ffffff", DONKER, 10, 3)
p.lijn(150, 220, 650, 220, DONKER, 3)
for i, (x, y) in enumerate(((1, 4), (2, 7), (3, 10))):
    xx = 300 + i * 125
    p.lijn(xx - 62, 140, xx - 62, 300, DONKER, 3)
    p.tekst(xx, 195, str(x), 32)
    p.tekst(xx, 275, str(y), 32)
p.tekst(194, 195, "x", 32, vet=True)
p.tekst(194, 275, "y", 32, vet=True)
vraag(p, 400, 400, 56)

p = prent("fietser-5km", "Een fietser die al 5 km ver is en aan 18 km per uur verder rijdt")
p.rect(0, 380, 800, 40, "#cfcfcf", "none", 0, 0)
p.lijn(60, 400, 760, 400, "#ffffff", 4, True)
p.lijn(60, 340, 60, 420, DONKER, 4)
p.tekst(60, 330, "start", 24, vet=True)
p.pijl(70, 460, 330, 460, DONKER, 3, 14)
p.tekst(200, 452, "5 km", 28, vet=True)
p.cirkel(340, 360, 28, "none", DONKER, 4)
p.cirkel(440, 360, 28, "none", DONKER, 4)
p.pad("M340,360 L380,300 L440,360 M380,300 L430,300", "none", BLAUW, 5)
mens(p, 395, 300, 1.3, BLAUW)
p.pijl(480, 270, 640, 270, ROOD, 6, 22)
p.tekst(560, 250, "18 km/u", 28, vet=True, kleur=ROOD)
vraag(p, 680, 200, 52)

p = prent("parabool-nulwaarden", "Een parabool die de x-as snijdt in -2 en 6; bij de symmetrieas staat een vraagteken")
p.pijl(60, 330, 760, 330, DONKER, 3, 16)
p.pijl(260, 470, 260, 30, DONKER, 3, 16)
p.pad("M" + " L".join(f"{260 + x * 50:.1f},{330 - (-(x + 2) * (x - 6)) * 12:.1f}" for x in [i / 10 for i in range(-30, 71)]), "none", BLAUW, 5)
p.cirkel(160, 330, 8, ROOD, ROOD, 0)
p.cirkel(560, 330, 8, ROOD, ROOD, 0)
p.tekst(150, 380, "−2", 28, "end", vet=True)
p.tekst(575, 380, "6", 28, "start", vet=True)
p.lijn(360, 470, 360, 30, GRIJS, 3, True)
vraag(p, 395, 470, 44)
p.tekst(770, 360, "x", 24, "end")

p = prent("evenwijdige-rechten", "Twee evenwijdige rechten in een assenstelsel")
raster(p, 120, 450, 12, 8, 50)
p.lijn(120, 400, 620, 50, BLAUW, 5)
p.lijn(320, 450, 720, 170, ORANJE, 5)
vraag(p, 600, 330, 56)

p = prent("rechte-0-1-2-7", "Een rechte door de punten (0, 1) en (2, 7) in een rooster")
raster(p, 300, 460, 4, 8, 50)
p.lijn(300, 410, 420, 50, BLAUW, 5)
p.cirkel(300, 410, 8, DONKER, DONKER, 0)
p.cirkel(400, 110, 8, DONKER, DONKER, 0)
p.tekst(285, 415, "(0, 1)", 24, "end", vet=True)
p.tekst(415, 115, "(2, 7)", 24, "start", vet=True)
p.tekst(620, 260, "a =", 36, vet=True)
vraag(p, 690, 266, 52)

# ── Tellen ──────────────────────────────────────────────────────────────────
p = prent("menu-3-4-2", "Een menukaart met 3 voorgerechten, 4 hoofdgerechten en 2 desserts")
p.rect(150, 30, 500, 440, "#fffaf0", DONKER, 14, 3)
p.tekst(400, 80, "MENU", 36, vet=True, kleur=GROEN)
for j, (t, n, k) in enumerate((("voorgerecht", 3, "#a8c98a"), ("hoofdgerecht", 4, "#e8b04a"), ("dessert", 2, "#d98bb5"))):
    y = 150 + j * 110
    p.tekst(190, y, t, 26, "start", vet=True)
    for i in range(n):
        p.cirkel(220 + i * 70, y + 45, 24, k, DONKER, 2)
vraag(p, 590, 380, 52)

p = prent("venn-25-sport", "Een venndiagram voor een klas van 25: 14 voetbal, 11 zwemmen, 5 allebei")
venn(p, "voetbal: 14", "zwemmen: 11", "klas: 25", "", "", "5", (680, 430, 44))

p = prent("pincode", "Een toetsenbord met de cijfers 0 tot 9 en een scherm met vier lege plaatsen")
p.rect(240, 20, 320, 460, "#e6e2d6", DONKER, 24, 4)
p.rect(270, 50, 260, 70, "#203020", DONKER, 8, 3)
for i in range(4):
    p.tekst(310 + i * 60, 102, "?", 40, kleur="#a8f0a0", vet=True)
for i, c in enumerate("123456789 0 "):
    if c == " ":
        continue
    x, y = 300 + (i % 3) * 100, 175 + (i // 3) * 80
    p.rect(x - 35, y - 32, 70, 60, "#ffffff", DONKER, 10, 3)
    p.tekst(x, y + 10, c, 30, vet=True)

# ── Statistiek ──────────────────────────────────────────────────────────────
p = prent("staven-2023-weg", "Een staafdiagram van de verkoop met 2022 en 2024 vlak naast elkaar, zonder 2023")
p.pijl(150, 420, 650, 420, DONKER, 4)
p.pijl(150, 420, 150, 60, DONKER, 4)
p.rect(230, 250, 120, 170, LICHTBLAUW, DONKER, 0, 3)
p.rect(420, 160, 120, 260, LICHTBLAUW, DONKER, 0, 3)
p.tekst(290, 455, "2022", 26, vet=True)
p.tekst(480, 455, "2024", 26, vet=True)
p.tekst(140, 70, "verkoop", 24, "end")
vraag(p, 640, 200, 56)

p = prent("trendlijn-voorspellen", "Een puntenwolk met een trendlijn die ver voorbij de laatste meting doorgetrokken is")
p.pijl(80, 440, 760, 440, DONKER, 4)
p.pijl(80, 440, 80, 30, DONKER, 4)
pts = [(120, 400), (150, 380), (170, 390), (200, 360), (220, 365), (250, 340), (270, 330), (300, 325), (320, 300), (340, 305)]
for x, y in pts:
    p.cirkel(x, y, 7, BLAUW, BLAUW, 0)
p.lijn(100, 410, 360, 290, ROOD, 4)
p.lijn(360, 290, 740, 115, ROOD, 4, True)
p.cirkel(720, 124, 10, "none", ROOD, 4)
vraag(p, 700, 90, 52)

p = prent("bus-20-50", "Een bus, en een balk van 50 leerlingen waarvan er 20 met de bus komen")
p.rect(170, 60, 460, 170, GEEL, DONKER, 24, 4)
for i in range(5):
    p.rect(200 + i * 82, 90, 64, 60, LICHTBLAUW, DONKER, 6, 3)
p.cirkel(260, 235, 30, DONKER, DONKER, 0)
p.cirkel(540, 235, 30, DONKER, DONKER, 0)
p.tekst(400, 205, "BUS", 30, vet=True)
for i in range(50):
    x = 110 + (i % 25) * 24
    y = 320 + (i // 25) * 50
    p.cirkel(x, y, 9, GEEL if i < 20 else "#dddddd", DONKER, 2)
p.tekst(400, 450, "20 van de 50", 30, vet=True)
vraag(p, 680, 120, 52)

p = prent("lengte-schoenmaat", "Een spreidingsdiagram van lengte en schoenmaat waarin de punten stijgen")
p.pijl(110, 440, 740, 440, DONKER, 4)
p.pijl(110, 440, 110, 40, DONKER, 4)
p.tekst(735, 480, "lengte", 26, "end")
p.tekst(100, 40, "schoenmaat", 24, "start")
import random
r = random.Random(7)
for i in range(22):
    x = 150 + i * 26
    y = 400 - i * 14 + r.randint(-35, 35)
    p.cirkel(x, y, 8, BLAUW, BLAUW, 0)
vraag(p, 680, 330, 52)

p = prent("korting-vanaf-50", "Een prijskaartje: korting vanaf 50 euro")
p.veelhoek([(180, 150), (520, 150), (620, 250), (520, 350), (180, 350)], GEEL, DONKER, 4)
p.cirkel(560, 250, 14, "#ffffff", DONKER, 3)
p.tekst(350, 230, "KORTING", 44, vet=True, kleur=ROOD)
p.tekst(350, 295, "vanaf 50 euro", 34, vet=True)
vraag(p, 700, 270, 56)

p = prent("stok-boom-schaduw", "Een stok van 1 m met 1,5 m schaduw en een boom met 12 m schaduw; de hoogte van de boom is een vraagteken")
grond(p, 400)
p.lijn(120, 400, 120, 320, BRUIN, 8)
p.lijn(120, 320, 240, 400, GRIJS, 3, True)
p.rect(120, 396, 120, 10, "#555555", "none", 0, 0)
p.tekst(95, 365, "1 m", 24, "end", vet=True)
p.tekst(180, 440, "1,5 m", 24, vet=True)
boompje(p, 360, 400, 300)
p.lijn(360, 100, 760, 400, GRIJS, 3, True)
p.rect(360, 396, 400, 10, "#555555", "none", 0, 0)
p.tekst(560, 440, "12 m", 26, vet=True)
vraag(p, 240, 230, 52)


KOPPELING = [
    (T("Een opgave aanpakken: van context naar wiskunde", 1), 11, "ladder-muur"),
    (T("Een opgave aanpakken: van context naar wiskunde", 2), 6, "toren-kijkhoek"),
    (T("Logica: symbolen, waarheidstabellen en poorten", 2), 6, "lamp-twee-schakelaars"),
    (T("Logica: symbolen, waarheidstabellen en poorten", 2), 7, "alarm-deur-raam"),
    (T("Ordenen, afronden, intervallen en wetenschappelijke notatie", 1), 12, "weegschaal-2-5"),
    (T("Ordenen, afronden, intervallen en wetenschappelijke notatie", 2), 10, "aarde-zon"),
    (T("Rechten, vlakken en gelijkvormigheid", 1), 12, "balk"),
    (T("Rechten, vlakken en gelijkvormigheid", 2), 4, "kaart-8cm"),
    (T("Pythagoras en de rechthoekige driehoek", 1), 5, "ladder-5-3"),
    (T("Pythagoras en de rechthoekige driehoek", 2), 3, "boom-kijkhoek"),
    (T("Sinusregel, cosinusregel en vectoren", 1), 10, "landmeters-boom"),
    (T("Sinusregel, cosinusregel en vectoren", 2), 8, "vector-a-b"),
    (T("Stelsels en tweedegraadsvergelijkingen", 1), 18, "evenwijdige-rechten"),
    (T("Stelsels en tweedegraadsvergelijkingen", 2), 19, "rechthoek-40"),
    (T("Functies en de rechte", 1), 10, "tabel-4-7-10"),
    (T("Functies en de rechte", 2), 8, "fietser-5km"),
    (T("De parabool, transformaties en functiekenmerken", 1), 11, "parabool-nulwaarden"),
    (T("Telproblemen met boom- en venndiagram", 1), 9, "menu-3-4-2"),
    (T("Telproblemen met boom- en venndiagram", 2), 4, "venn-25-sport"),
    (T("Statistiek: voorstellingen, centrum en spreiding", 1), 3, "wiskunde-spark/klas-fiets"),
    (T("Misleiding met cijfers, en verbanden in een puntenwolk", 1), 6, "staven-2023-weg"),
    (T("Misleiding met cijfers, en verbanden in een puntenwolk", 2), 9, "trendlijn-voorspellen"),
    # wiskunde basis
    (T("Getallen ordenen, afronden en intervallen", 2), 18, "korting-vanaf-50", BASIS),
    (T("Logica: bewerkingen en waarheidstabellen", 2), 12, "lamp-twee-schakelaars", BASIS),
    (T("Ruimtefiguren, vlakke voorstellingen en vectoren", 1), 13, "wiskunde-start/kubus-ribben", BASIS),
    (T("Ruimtefiguren, vlakke voorstellingen en vectoren", 2), 19, "boot-stroming", BASIS),
    (T("Schaalverandering en gelijkvormige figuren", 1), 10, "kaart-4cm", BASIS),
    (T("Schaalverandering en gelijkvormige figuren", 2), 12, "stok-boom-schaduw", BASIS),
    (T("Pythagoras en de goniometrische verhoudingen", 1), 14, "ladder-5-3", BASIS),
    (T("Pythagoras en de goniometrische verhoudingen", 2), 16, "boom-45", BASIS),
    (T("Formules omvormen", 1), 12, "driehoek-hoogte", BASIS),
    (T("Tweedegraadsvergelijkingen", 2), 15, "rechthoek-40", BASIS),
    (T("Het functiebegrip en de eerstegraadsfunctie", 2), 9, "rechte-0-1-2-7", BASIS),
    (T("Telproblemen en problemen oplossen", 1), 17, "pincode", BASIS),
    (T("Gegevens weergeven en samenvatten", 1), 16, "bus-20-50", BASIS),
    (T("Verbanden tussen twee grootheden", 1), 17, "lengte-schoenmaat", BASIS),
]
