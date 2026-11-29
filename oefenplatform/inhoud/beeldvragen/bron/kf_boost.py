"""Beelden bij gewone vragen van kunstbeschouwing en filosofie 🚀 Boost doorstroom.

Zelf getekend, plus twee schilderijen uit het publiek domein. Het beeld toont
de situatie uit de vraag; het begrip of de stroming staat er nooit op.
KOPPELING: (hoofdstuktitel, vraagnummer vanaf 0, beeldnaam).
"""
import math
from teken import (Prent, mens, DONKER, GROEN, LICHTGROEN, BLAUW, LICHTBLAUW,
                   ORANJE, ROOD, GEEL, GRIJS, LICHTGRIJS, BRUIN, ZAND, PAARS)

MAP = "kunst-boost"
T = lambda s, n: f"{s} — deel {n}"  # noqa: E731
PRENTEN = []


def prent(naam, wat):
    p = Prent(naam, wat)
    PRENTEN.append(p)
    return p


# --- urinoir op een sokkel in een museumzaal ---------------------------------
p = prent("urinoir-museum", "Een wit urinoir op een sokkel in een museumzaal, met een bordje en twee kijkers")
p.rect(0, 380, 800, 120, "#efe9da", "none", 0, 0)
p.lijn(0, 380, 800, 380, GRIJS, 3)
p.rect(330, 270, 160, 110, LICHTGRIJS, DONKER, 4, 3)          # sokkel
p.pad("M352,150 Q410,120 468,150 L460,230 Q410,275 360,230 Z", "#ffffff", DONKER, 4)
p.ellips(410, 200, 26, 18, "#f2f2f2", DONKER, 2)
p.rect(402, 255, 16, 15, "#ffffff", DONKER, 2, 2)
p.rect(540, 230, 90, 54, "#ffffff", DONKER, 4, 2)               # bordje
for i in range(3):
    p.lijn(552, 246 + i * 14, 618 - i * 12, 246 + i * 14, GRIJS, 3)
p.rect(70, 110, 170, 120, "#ffffff", BRUIN, 0, 8)              # schilderij aan de muur
p.pad("M86,214 L140,150 L180,190 L224,140 L224,214 Z", LICHTGROEN, "none", 0)
mens(p, 640, 440, 1.5)
mens(p, 700, 440, 1.3, GRIJS)

# --- monochord: snaar en halve snaar ------------------------------------------
p = prent("snaren-lengte", "Twee gespannen snaren: een hele snaar en een snaar die half zo lang is, met een muzieknootje bij elk")
for y, l in ((170, 460), (330, 230)):
    p.rect(110, y + 8, l + 40, 34, ZAND, BRUIN, 6, 3)
    p.lijn(130, y, 130 + l, y, DONKER, 4)
    p.rect(120, y - 14, 14, 28, BRUIN, BRUIN, 2, 1)
    p.rect(126 + l, y - 14, 14, 28, BRUIN, BRUIN, 2, 1)
    nx = 130 + l + 90
    p.ellips(nx, y + 10, 16, 12, DONKER, DONKER, 1)
    p.lijn(nx + 14, y + 8, nx + 14, y - 42, DONKER, 4)
p.tekst(360, 110, "hele snaar", 26, vet=True)
p.tekst(245, 290, "halve snaar", 26, vet=True)

# --- gotische kerk met luchtbogen (zijaanzicht) ---------------------------------
p = prent("kerk-luchtbogen", "Doorsnede van een hoge kerk met spitse vensters en schuine steunbogen aan de buitenkant")
p.lijn(40, 450, 760, 450, DONKER, 3)
p.veelhoek([(300, 450), (300, 170), (400, 70), (500, 170), (500, 450)], LICHTGRIJS)
p.veelhoek([(200, 450), (200, 300), (300, 250), (300, 450)], "#d8d3c4")
p.veelhoek([(500, 450), (500, 250), (600, 300), (600, 450)], "#d8d3c4")
for x in (130, 670):
    p.rect(x - 22, 230, 44, 220, "#cfc9b8", DONKER, 0, 3)
    p.veelhoek([(x - 22, 230), (x, 190), (x + 22, 230)], "#cfc9b8")
p.pad("M152,260 Q230,170 300,200", "none", DONKER, 10)
p.pad("M648,260 Q570,170 500,200", "none", DONKER, 10)
for x in (340, 460):
    p.pad(f"M{x-18},400 L{x-18},250 L{x},215 L{x+18},250 L{x+18},400 Z", LICHTBLAUW, DONKER, 3)
p.pad("M380,450 L380,380 L400,350 L420,380 L420,450 Z", BRUIN, DONKER, 3)

# --- gevel in één kleur met zuilen --------------------------------------------
p = prent("gevel-zuilen", "Gevel in één kleur, streng symmetrisch, met een driehoekig fronton en zes zuilen")
K = "#e9e2cf"
p.lijn(60, 450, 740, 450, DONKER, 3)
p.rect(150, 420, 500, 30, K, DONKER, 0, 3)
p.rect(170, 395, 460, 25, K, DONKER, 0, 3)
for i in range(6):
    x = 200 + i * 80
    p.rect(x, 190, 40, 205, K, DONKER, 0, 3)
    for k in range(1, 4):
        p.lijn(x + k * 10, 196, x + k * 10, 390, "#c9c0a8", 2)
    p.rect(x - 8, 178, 56, 14, K, DONKER, 0, 2)
p.rect(170, 150, 460, 28, K, DONKER, 0, 3)
p.veelhoek([(160, 150), (400, 60), (640, 150)], K)
p.cirkel(400, 118, 16, K, DONKER, 2)

# --- kleurcirkel zonder namen ---------------------------------------------------
p = prent("kleurcirkel", "Een kleurcirkel met twaalf vakken, zonder namen")
kleuren = ["#e8c547", "#c5c23a", "#6e9a4c", "#2f8a7a", "#3b6fa0", "#4b4f9c",
           "#7a4b8c", "#a03f78", "#b03a2e", "#d0582a", "#e07b2c", "#eba23a"]
for i, k in enumerate(kleuren):
    a1, a2 = math.radians(i * 30 - 105), math.radians(i * 30 - 75)
    r1, r2, cx, cy = 90, 210, 400, 250
    pts = f"M{cx + r1*math.cos(a1):.1f},{cy + r1*math.sin(a1):.1f} L{cx + r2*math.cos(a1):.1f},{cy + r2*math.sin(a1):.1f} " \
          f"A{r2},{r2} 0 0 1 {cx + r2*math.cos(a2):.1f},{cy + r2*math.sin(a2):.1f} L{cx + r1*math.cos(a2):.1f},{cy + r1*math.sin(a2):.1f} " \
          f"A{r1},{r1} 0 0 0 {cx + r1*math.cos(a1):.1f},{cy + r1*math.sin(a1):.1f} Z"
    p.pad(pts, k, "#ffffff", 3)

KUN = "Kunst als deel van een cultuur"
PRE = "Kunst van de prehistorie tot de middeleeuwen"
REN = "Kunststromingen van de renaissance tot vandaag"
MID = "Richtvragen en de middelen van vormgeving"
OOR = "De oorsprong van de westerse filosofie"
KOPPELING = [
    (T(KUN, 2), 10, "urinoir-museum"),
    (T(OOR, 2), 19, "snaren-lengte"),
    (T(PRE, 2), 17, "kerk-luchtbogen"),
    (T(MID, 2), 16, "gevel-zuilen"),
    (T(MID, 1), 4, "kleurcirkel"),
    (T(REN, 1), 11, "foto-kruisoprichting"),
    (T(REN, 2), 6, "foto-arenleesters"),
]
FOTOS = {
    "foto-kruisoprichting": "Peter Paul Rubens, De kruisoprichting (kathedraal van Antwerpen)",
    "foto-arenleesters": "Jean-François Millet, De arenleesters",
}
