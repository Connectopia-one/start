"""Beelden bij gewone vragen van fysica 🚀 Boost doorstroom.

Allemaal zelf getekend: opstellingen, krachtpijlen, grafieken, schakelingen,
stralengangen. Wat gevraagd wordt, staat er als vraagteken op.
KOPPELING: (hoofdstuktitel, vraagnummer vanaf 0, beeldnaam).
"""
import math
import random
from teken import (Prent, mens, DONKER, GROEN, LICHTGROEN, BLAUW, LICHTBLAUW,
                   ORANJE, ROOD, GEEL, GRIJS, LICHTGRIJS, BRUIN, ZAND, PAARS)

MAP = "fysica-boost"
T = lambda s, n: f"{s} — deel {n}"  # noqa: E731
GRO = "Grootheden, eenheden en nauwkeurig meten"
ERB = "Eenparig rechtlijnige beweging"
VER = "Versnelde beweging, vrije val en verticale worp"
KRA = "Krachten, krachtenbalans en zwaartekracht"
ARC = "Archimedeskracht, moment en evenwicht"
DRU = "Druk bij vaste stoffen en in vloeistoffen"
GAS = "Gassen, temperatuur en de gaswetten"
ARB = "Arbeid, energie, vermogen en rendement"
WAR = "Warmte, faseovergangen en de warmtebalans"
ELE = "Elektrische stroom, spanning en weerstand"
LIC = "Licht: weerkaatsing, breking en lenzen"
VEI = "Veilig werken, meten en onderzoek"

HUID = "#f2c9a5"
PRENTEN = []


def prent(naam, wat):
    p = Prent(naam, wat)
    PRENTEN.append(p)
    return p


def vraag(p, x, y, g=44):
    p.tekst(x, y, "?", g, "middle", ROOD, True)


def assen(p, x0, y0, b, h, xt, yt):
    p.pijl(x0, y0, x0 + b, y0, DONKER, 4)
    p.pijl(x0, y0, x0, y0 - h, DONKER, 4)
    p.tekst(x0 + b - 10, y0 - 14, xt, 24, "end")
    p.tekst(x0 + 14, y0 - h + 6, yt, 24, "start")


def kracht(p, x1, y1, x2, y2, t="", kleur=ROOD, dx=12, dy=-10):
    p.pijl(x1, y1, x2, y2, kleur, 6, 22)
    if t:
        p.tekst(x2 + dx, y2 + dy, t, 26, "start", kleur, True)


def blok(p, x, y, b, h, vul="#d9b38c", t=""):
    p.rect(x, y, b, h, vul, DONKER, 4, 3)
    if t:
        p.tekst(x + b / 2, y + h / 2 + 9, t, 26, vet=True)


def maatbeker(p, x, y, b, h, vol, schaal):
    """Maatcilinder met de onderkant op y."""
    p.rect(x, y - vol, b, vol, LICHTBLAUW, "none", 0, 0)
    p.pad(f"M {x-6} {y-h} L {x} {y-h+6} L {x} {y} L {x+b} {y} L {x+b} {y-h}", "none", DONKER, 4)
    p.rect(x - 20, y, b + 40, 12, LICHTGRIJS, DONKER, 4, 3)
    for i in range(1, 10):
        yy = y - i * h / 10
        p.lijn(x, yy, x + (18 if i % 5 else 30), yy, DONKER, 2)
    p.tekst(x + b / 2, y + 45, schaal, 22, vet=True)


def weerstand(p, x, y, t="", vert=False):
    if vert:
        p.rect(x - 14, y - 40, 28, 80, "#ffffff", DONKER, 0, 4)
        if t:
            p.tekst(x + 24, y + 9, t, 24, "start")
    else:
        p.rect(x - 40, y - 14, 80, 28, "#ffffff", DONKER, 0, 4)
        if t:
            p.tekst(x, y - 24, t, 24)


def lamp(p, x, y, stuk=False):
    p.cirkel(x, y, 22, "#ffffff" if stuk else "#fff3c4", DONKER, 4)
    p.lijn(x - 15, y - 15, x + 15, y + 15, DONKER, 3)
    p.lijn(x - 15, y + 15, x + 15, y - 15, DONKER, 3)


def bron(p, x, y):
    p.lijn(x - 8, y - 30, x - 8, y + 30, DONKER, 4)
    p.lijn(x + 8, y - 16, x + 8, y + 16, DONKER, 8)
    p.tekst(x - 22, y - 30, "+", 26, vet=True)


def meter(p, x, y, t):
    p.cirkel(x, y, 26, "#ffffff", DONKER, 4)
    p.tekst(x, y + 10, t, 28, vet=True)


# --- grootheden ------------------------------------------------------------------
p = prent("snelheidsmeter", "Snelheidsmeter van een auto waarvan de naald op 72 km/h staat")
p.cirkel(400, 290, 200, "#2a2f35", DONKER, 6)
for k in range(0, 13):
    a = math.radians(210 - k * 20)
    r1, r2 = 175, 150 if k % 2 == 0 else 162
    p.lijn(400 + r1 * math.cos(a), 290 - r1 * math.sin(a), 400 + r2 * math.cos(a), 290 - r2 * math.sin(a), "#ffffff", 4)
    if k % 2 == 0:
        p.tekst(400 + 122 * math.cos(a), 290 - 122 * math.sin(a) + 9, str(k * 20), 26, kleur="#ffffff", vet=True)
a = math.radians(210 - 72 / 20 * 20)
p.lijn(400, 290, 400 + 160 * math.cos(a), 290 - 160 * math.sin(a), ORANJE, 8)
p.cirkel(400, 290, 16, ORANJE, DONKER, 2)
p.tekst(400, 380, "km/h", 28, kleur="#ffffff", vet=True)

p = prent("potlood-meetlat", "Een potlood naast een meetlat: de punt valt tussen twee streepjes")
p.rect(60, 250, 680, 90, "#fbf0b8", DONKER, 6, 3)
for mm in range(0, 121):
    x = 90 + mm * 4.8
    if x > 720:
        break
    L = 40 if mm % 10 == 0 else (28 if mm % 5 == 0 else 16)
    p.lijn(x, 250, x, 250 + L, DONKER, 2)
    if mm % 10 == 0:
        p.tekst(x, 330, str(mm // 10), 22)
p.tekst(735, 300, "cm", 20)
p.pad("M 90 150 L 590 150 L 640 185 L 590 220 L 90 220 Z", GEEL, DONKER, 3)
p.pad("M 590 150 L 640 185 L 590 220 Z", ZAND, DONKER, 3)
p.pad("M 625 175 L 640 185 L 625 195 Z", DONKER, DONKER, 1)
p.lijn(640, 230, 640, 250, ROOD, 3, True)
p.cirkel(640, 280, 40, "none", ROOD, 3)
p.tekst(400, 430, "Is dit de exacte lengte van het potlood?", 26, kleur=ROOD, vet=True)

p = prent("veer-grafiek", "Grafiek van de veerkracht tegen de lengteverandering: een rechte door de oorsprong, met een stijgingsdriehoekje en een vraagteken")
assen(p, 100, 430, 640, 380, "Δl (m)", "F (N)")
p.lijn(100, 430, 640, 110, BLAUW, 6)
p.lijn(380, 264, 520, 264, ROOD, 3, True)
p.lijn(520, 264, 520, 181, ROOD, 3, True)
p.tekst(600, 240, "steilheid = ?", 30, kleur=ROOD, vet=True)
for x, y in ((180, 383), (260, 336), (340, 288), (420, 241), (500, 193), (580, 146)):
    p.cirkel(x, y, 8, "#ffffff", DONKER, 3)

# Melding 14/12/2026: de oude tekening toonde andere cilinders dan de keuzes
# (10 mL, 100 mL, 1 L met streepjes per 100 mL). Nu precies de vier cilinders
# uit de keuzes, elk met hun inhoud en de afstand tussen twee streepjes.
p = prent("drie-maatcilinders", "De vier maatcilinders uit de keuzes (1 L per 10 mL, 5 L per 100 mL, 100 mL per 1 mL, 50 mL per 0,5 mL) en een kan met 0,8 L water")


def cilinder(p, x, b, h, streepjes, inhoud, per):
    y = 400
    p.pad(f"M {x-6} {y-h} L {x} {y-h+6} L {x} {y} L {x+b} {y} L {x+b} {y-h}", "none", DONKER, 4)
    p.rect(x - 14, y, b + 28, 10, LICHTGRIJS, DONKER, 4, 3)
    for i in range(1, streepjes):
        yy = y - i * h / streepjes
        p.lijn(x, yy, x + (b * 0.45 if i % 10 == 0 else b * 0.22), yy, DONKER, 2 if i % 10 == 0 else 1)
    p.tekst(x + b / 2, y + 42, inhoud, 24, vet=True)
    p.tekst(x + b / 2, y + 68, "streepjes per", 16)
    p.tekst(x + b / 2, y + 88, per, 16, vet=True)


cilinder(p, 70, 60, 250, 100, "1 L", "10 mL")
cilinder(p, 210, 110, 330, 50, "5 L", "100 mL")
cilinder(p, 400, 34, 140, 100, "100 mL", "1 mL")
cilinder(p, 520, 30, 110, 100, "50 mL", "0,5 mL")
p.pad("M 640 290 L 640 400 L 730 400 L 730 290 Z", LICHTBLAUW, DONKER, 4)
p.pad("M 730 315 C 765 315, 765 375, 730 375", "none", DONKER, 6)
p.tekst(685, 272, "0,8 L", 28, kleur=BLAUW, vet=True)
p.tekst(400, 40, "Welke maatcilinder kies je?", 28, kleur=ROOD, vet=True)

# --- beweging -------------------------------------------------------------------
p = prent("atletiekpiste", "Een atletiekpiste van 400 m met een loper bij de start- en aankomstlijn")
p.pad("M 220 100 L 580 100 A 150 150 0 0 1 580 400 L 220 400 A 150 150 0 0 1 220 100 Z", "#c8553d", "none", 0)
p.pad("M 230 160 L 570 160 A 90 90 0 0 1 570 340 L 230 340 A 90 90 0 0 1 230 160 Z", "#9cc27a", "#ffffff", 4)
p.pad("M 220 100 L 580 100 A 150 150 0 0 1 580 400 L 220 400 A 150 150 0 0 1 220 100 Z", "none", "#ffffff", 3)
p.lijn(400, 340, 400, 400, "#ffffff", 8)
mens(p, 420, 385, 1.3, DONKER)
p.boogpijl("M 470 375 L 580 375 A 120 120 0 0 0 580 130", DONKER, 5)
p.tekst(400, 460, "start = aankomst", 26, vet=True)
p.tekst(400, 50, "één ronde = 400 m", 28, kleur=BLAUW, vet=True)

p = prent("getallenas-wandelaar", "Een x-as in meter: een wandelaar vertrekt bij 20 m en stopt bij 95 m")
p.pijl(40, 300, 770, 300, DONKER, 4)
for x in range(0, 111, 10):
    xx = 60 + x * 6.2
    p.lijn(xx, 290, xx, 310, DONKER, 3)
    p.tekst(xx, 345, str(x), 22)
p.tekst(760, 380, "x (m)", 24, "end")
for xm, kl, t in ((20, BLAUW, "start"), (95, ORANJE, "stop")):
    xx = 60 + xm * 6.2
    mens(p, xx, 290, 2.0, kl)
    p.tekst(xx, 170, t, 24, kleur=kl, vet=True)
p.pijl(60 + 20 * 6.2 + 30, 230, 60 + 95 * 6.2 - 30, 230, ROOD, 4)
vraag(p, 60 + 57 * 6.2, 215)

p = prent("xt-stilstand", "Een x(t)-grafiek met eerst een stijgende rechte, dan een horizontaal stuk met een vraagteken, dan weer stijgend")
assen(p, 90, 430, 660, 380, "t (s)", "x (m)")
p.pad("M 90 400 L 300 250 L 520 250 L 700 110", "none", BLAUW, 6)
p.lijn(300, 430, 300, 250, GRIJS, 2, True)
p.lijn(520, 430, 520, 250, GRIJS, 2, True)
vraag(p, 410, 220)

p = prent("vt-oppervlakte", "Een v(t)-grafiek met een horizontale lijn op −4 m/s van 0 tot 3 s; het vlak tussen de lijn en de tijdas is gekleurd")
p.pijl(90, 160, 740, 160, DONKER, 4)
p.pijl(90, 470, 90, 30, DONKER, 4)
p.tekst(730, 145, "t (s)", 24, "end")
p.tekst(104, 50, "v (m/s)", 24, "start")
for i in range(1, 5):
    x = 90 + i * 140
    p.lijn(x, 152, x, 168, DONKER, 3)
    p.tekst(x, 140, str(i), 22)
for v in (-2, -4, -6):
    y = 160 - v * 45
    p.lijn(82, y, 98, y, DONKER, 3)
    p.tekst(70, y + 8, str(v), 22, "end")
p.rect(90, 160, 420, 180, "#f6dcae", "none", 0, 0)
p.lijn(90, 340, 510, 340, BLAUW, 6)
vraag(p, 300, 270)

p = prent("vt-schuin", "Een v(t)-grafiek met een schuine rechte die stijgt vanaf de oorsprong")
assen(p, 90, 430, 660, 380, "t (s)", "v (m/s)")
p.lijn(90, 430, 680, 110, BLAUW, 6)
p.tekst(450, 120, "Wat doet het voorwerp?", 28, kleur=ROOD, vet=True)

p = prent("vt-a-en-b", "Een v(t)-grafiek met twee stijgende rechten vanuit de oorsprong: A is steiler dan B")
assen(p, 90, 430, 660, 380, "t (s)", "v (m/s)")
p.lijn(90, 430, 420, 90, ROOD, 6)
p.lijn(90, 430, 700, 230, BLAUW, 6)
p.tekst(440, 95, "A", 32, "start", ROOD, True)
p.tekst(710, 225, "B", 32, "start", BLAUW, True)

p = prent("worp-omhoog", "Een bal die recht omhoog gegooid wordt: pijlen voor de snelheid onderweg, bovenaan een vraagteken")
mens(p, 320, 480, 2.4)
for y, L in ((360, 90), (260, 60), (180, 30)):
    p.cirkel(400, y, 18, ORANJE, DONKER, 3)
    p.pijl(440, y + L / 2, 440, y - L / 2, BLAUW, 5, 16)
p.cirkel(400, 100, 18, ORANJE, DONKER, 3)
vraag(p, 455, 115)
p.tekst(560, 115, "hoogste punt", 24, "start", ROOD)
p.tekst(560, 290, "snelheid", 24, "start", BLAUW)

p = prent("parachutist", "Een parachutist aan een open valscherm, met een pijl naar beneden voor de zwaartekracht en een pijl naar boven voor de luchtweerstand")
p.pad("M 220 160 C 260 40, 540 40, 580 160 C 530 140, 470 140, 400 160 C 330 140, 270 140, 220 160 Z", ORANJE, DONKER, 4)
for x in (230, 320, 480, 570):
    p.lijn(x, 155, 400, 300, GRIJS, 2)
mens(p, 400, 380, 1.8)
kracht(p, 400, 390, 400, 480, "zwaartekracht", ROOD, 20, -10)
kracht(p, 660, 330, 660, 200, "", BLAUW)
p.tekst(660, 370, "luchtweerstand", 24, kleur=BLAUW, vet=True)
p.tekst(660, 400, "(op het scherm)", 20, kleur=BLAUW)

# --- krachten ---------------------------------------------------------------------
p = prent("boek-op-tafel", "Een boek dat stil op een tafel ligt, met twee krachtpijlen: één naar beneden en één naar boven, elk met een vraagteken")
p.rect(150, 300, 500, 30, BRUIN, DONKER, 4, 3)
p.rect(180, 330, 30, 150, BRUIN, DONKER, 0, 3)
p.rect(590, 330, 30, 150, BRUIN, DONKER, 0, 3)
p.rect(300, 240, 200, 60, BLAUW, DONKER, 6, 3)
p.rect(300, 285, 200, 15, "#ffffff", DONKER, 0, 2)
kracht(p, 400, 270, 400, 420, "", ROOD)
kracht(p, 400, 270, 400, 120, "", ROOD)
vraag(p, 440, 135)
vraag(p, 440, 430)

p = prent("slee-touw", "Een kind trekt een slee met een touw dat schuin omhoog loopt; de trekkracht langs het touw is getekend")
p.rect(0, 380, 800, 120, "#eef4fb", "none", 0, 0)
p.pad("M 120 380 L 360 380 C 400 380, 410 350, 400 330", "none", DONKER, 6)
p.rect(140, 320, 210, 40, "#c96b4a", DONKER, 6, 3)
p.lijn(160, 360, 160, 380, DONKER, 4)
p.lijn(330, 360, 330, 380, DONKER, 4)
p.lijn(350, 335, 600, 210, BRUIN, 4)
mens(p, 650, 380, 3.2)
kracht(p, 350, 335, 520, 250, "F", ROOD, 10, -10)
p.lijn(350, 335, 560, 335, GRIJS, 2, True)
p.tekst(400, 60, "In welke twee delen ontbind je F?", 28, kleur=ROOD, vet=True)

p = prent("twee-veren", "Twee verschillende veren met eenzelfde blokje eraan: veer A rekt verder uit dan veer B")
p.rect(100, 50, 600, 20, GRIJS, DONKER, 4, 2)
for x, n, L, t in ((270, 14, 300, "A"), (530, 10, 170, "B")):
    pts = " ".join(f"{x + (25 if i % 2 else -25)},{70 + i * L / n}" for i in range(n + 1))
    p.svg(f'<polyline points="{pts}" fill="none" stroke="{DONKER}" stroke-width="4"/>')
    blok(p, x - 45, 70 + L, 90, 70, "#9bb0c8", "1 kg")
    p.tekst(x - 90, 130, t, 36, "middle", ROOD, True)

# --- archimedes en moment -----------------------------------------------------------
p = prent("schip-en-bout", "Een bak water: een groot stalen schip drijft, een kleine stalen bout ligt op de bodem")
p.rect(60, 180, 680, 290, LICHTBLAUW, DONKER, 0, 4)
p.pad("M 160 150 L 440 150 L 400 230 L 200 230 Z", "#8a96a3", DONKER, 4)
p.rect(260, 100, 90, 50, "#ffffff", DONKER, 0, 3)
p.lijn(60, 180, 740, 180, BLAUW, 4)
p.rect(560, 440, 50, 26, "#8a96a3", DONKER, 4, 3)
p.rect(600, 430, 16, 46, "#8a96a3", DONKER, 2, 3)
p.tekst(300, 290, "staal, drijft", 24, kleur=DONKER, vet=True)
p.tekst(585, 410, "staal, zinkt", 24, kleur=DONKER, vet=True)

p = prent("dynamometer-water", "Een steen aan een dynamometer: links in de lucht wijst de meter 50 N aan, rechts in het water 32 N")
for x, waarde, nat in ((220, "50 N", False), (560, "32 N", True)):
    p.rect(x - 22, 40, 44, 170, "#ffffff", DONKER, 8, 3)
    p.tekst(x, 130, waarde, 26, vet=True, kleur=ROOD)
    p.lijn(x, 210, x, 270, DONKER, 3)
    if nat:
        p.rect(x - 130, 240, 260, 230, LICHTBLAUW, DONKER, 0, 4)
    p.pad(f"M {x-50} 280 L {x+40} 272 L {x+55} 330 L {x+10} 360 L {x-55} 340 Z", "#9a9488", DONKER, 3)

p = prent("moersleutels", "Een moer die je losdraait: met een korte en met een lange sleutel, met dezelfde handkracht aan het uiteinde")
for y, L in ((160, 230), (360, 480)):
    p.svg(f'<polygon points="{" ".join(f"{100+40*math.cos(math.radians(a))},{y+40*math.sin(math.radians(a))}" for a in range(0,360,60))}" fill="#bbb" stroke="{DONKER}" stroke-width="3"/>')
    p.rect(120, y - 16, L, 32, "#8a96a3", DONKER, 12, 3)
    kracht(p, 120 + L - 10, y - 20, 120 + L - 10, y - 110, "F", ROOD)
p.tekst(560, 160, "kort", 28, kleur=GRIJS, vet=True)

p = prent("wip-kinderen", "Een wip met een draaipunt in het midden: links een kind van 30 kg op 1,2 m, rechts een kind van 36 kg op een onbekende afstand")
p.veelhoek([(400, 330), (360, 420), (440, 420)], GRIJS, DONKER, 3)
p.rect(60, 318, 680, 16, BRUIN, DONKER, 4, 3)
mens(p, 130, 318, 2.6, BLAUW)
mens(p, 600, 318, 3.0, ORANJE)
p.tekst(130, 160, "30 kg", 28, kleur=BLAUW, vet=True)
p.tekst(600, 140, "36 kg", 28, kleur=ORANJE, vet=True)
p.pijl(400, 370, 130, 370, BLAUW, 3)
p.pijl(130, 370, 400, 370, BLAUW, 3)
p.tekst(265, 400, "1,2 m", 26, kleur=BLAUW, vet=True)
p.pijl(400, 370, 600, 370, ORANJE, 3)
p.pijl(600, 370, 400, 370, ORANJE, 3)
vraag(p, 500, 410)

# --- druk ---------------------------------------------------------------------------
p = prent("sneeuwschoenen", "Twee mensen in de sneeuw: de ene met gewone schoenen zakt diep weg, de andere met grote sneeuwschoenen blijft bovenop")
p.rect(0, 330, 800, 170, "#f4f8fd", "none", 0, 0)
p.lijn(0, 330, 800, 330, LICHTBLAUW, 4)
mens(p, 230, 400, 4.0)
p.pad("M 190 330 C 190 410, 270 410, 270 330", "#e1ebf6", LICHTBLAUW, 3)
mens(p, 580, 330, 4.0)
p.ellips(548, 335, 50, 12, "#b48a5a", DONKER, 3)
p.ellips(612, 335, 50, 12, "#b48a5a", DONKER, 3)
p.tekst(230, 460, "gewone schoenen", 24, vet=True)
p.tekst(580, 460, "sneeuwschoenen", 24, vet=True)

p = prent("blok-twee-zijden", "Hetzelfde blok op een tafel: links liggend op zijn grootste zijde, rechts rechtop op zijn kleinste zijde")
p.rect(40, 380, 720, 20, BRUIN, DONKER, 2, 3)
blok(p, 90, 300, 260, 80, "#d9b38c")
blok(p, 560, 120, 80, 260, "#d9b38c")
p.tekst(220, 460, "liggend", 26, vet=True)
p.tekst(600, 460, "rechtop", 26, vet=True)
p.tekst(400, 80, "Waar is de druk op de tafel groter?", 26, kleur=ROOD, vet=True)

p = prent("hydraulische-pers", "Een hydraulische pers: een kleine zuiger links met een kleine kracht naar beneden, een grote zuiger rechts die een auto omhoog duwt")
p.pad("M 100 200 L 100 420 L 700 420 L 700 220 L 460 220 L 460 380 L 160 380 L 160 200", LICHTBLAUW, DONKER, 4)
p.rect(100, 230, 60, 150, LICHTBLAUW, "none", 0, 0)
p.rect(100, 380, 600, 40, LICHTBLAUW, "none", 0, 0)
p.rect(460, 250, 240, 130, LICHTBLAUW, "none", 0, 0)
p.rect(100, 215, 60, 18, GRIJS, DONKER, 2, 3)
p.rect(460, 232, 240, 18, GRIJS, DONKER, 2, 3)
kracht(p, 130, 90, 130, 210, "klein", ROOD, 15, -40)
p.pad("M 480 232 L 490 180 L 530 150 L 640 150 L 680 180 L 690 232 Z", "#c96b4a", DONKER, 3)
p.cirkel(520, 230, 16, "#333", DONKER, 2)
p.cirkel(650, 230, 16, "#333", DONKER, 2)
p.tekst(580, 110, "?", 44, "middle", ROOD, True)

p = prent("vaten-zelfde-diepte", "Een smalle buis en een breed vat gevuld met water tot dezelfde hoogte, met op dezelfde diepte een punt A en een punt B")
p.rect(160, 100, 60, 360, LICHTBLAUW, DONKER, 0, 4)
p.rect(380, 100, 320, 360, LICHTBLAUW, DONKER, 0, 4)
p.lijn(140, 130, 720, 130, BLAUW, 2, True)
p.lijn(140, 360, 720, 360, ROOD, 2, True)
p.cirkel(190, 360, 10, ROOD, DONKER, 2)
p.cirkel(540, 360, 10, ROOD, DONKER, 2)
p.tekst(190, 400, "A", 30, kleur=ROOD, vet=True)
p.tekst(540, 400, "B", 30, kleur=ROOD, vet=True)
p.pijl(80, 130, 80, 360, DONKER, 3)
p.tekst(70, 260, "h", 30, "end", DONKER, True)

# --- gassen ---------------------------------------------------------------------------
p = prent("gas-deeltjes-vat", "Een gesloten vat met gasdeeltjes die alle kanten op bewegen en tegen de wanden botsen")
p.rect(150, 70, 500, 370, "#ffffff", DONKER, 10, 6)
random.seed(11)
for i in range(18):
    x, y = random.uniform(190, 610), random.uniform(110, 400)
    a = random.uniform(0, 2 * math.pi)
    p.cirkel(x, y, 13, BLAUW, DONKER, 2)
    p.pijl(x + 15 * math.cos(a), y + 15 * math.sin(a), x + 55 * math.cos(a), y + 55 * math.sin(a), GRIJS, 3, 12)
for x, y in ((152, 200), (648, 330), (400, 72)):
    p.svg(f'<circle cx="{x}" cy="{y}" r="22" fill="none" stroke="{ROOD}" stroke-width="3" stroke-dasharray="6 4"/>')
p.tekst(400, 480, "Hoe ontstaat de druk op de wand?", 26, kleur=ROOD, vet=True)

p = prent("luchtlagen-berg", "Een berg met een dorpje onderaan en een klimmer bovenaan; de luchtdeeltjes zitten onderaan dicht op elkaar en bovenaan ver uit elkaar")
p.veelhoek([(120, 470), (460, 90), (760, 470)], "#b7a58a", DONKER, 3)
p.veelhoek([(410, 146), (460, 90), (515, 152), (485, 165), (460, 150), (435, 162)], "#ffffff", DONKER, 2)
random.seed(4)
for i in range(130):
    y = 470 - (random.random() ** 2.2) * 430
    x = random.uniform(10, 790)
    p.cirkel(x, y, 4, BLAUW, "none", 0)
mens(p, 470, 92, 1.0, ROOD)
p.tekst(120, 90, "hoog", 26, kleur=GRIJS, vet=True)
p.tekst(60, 450, "laag", 26, kleur=GRIJS, vet=True)

p = prent("spuit-samendrukken", "Een afgesloten spuit met lucht: eerst 3,0 L bij 2,0 bar, daarna samengedrukt tot 1,0 L bij dezelfde temperatuur")
for y, L, t, d in ((140, 450, "3,0 L", "2,0 bar"), (350, 150, "1,0 L", "? bar")):
    p.rect(150, y - 50, 500, 100, "#ffffff", DONKER, 6, 4)
    p.rect(150, y - 46, L, 92, "#e9f3fb", "none", 0, 0)
    p.rect(150 + L, y - 46, 16, 92, GRIJS, DONKER, 2, 3)
    p.rect(166 + L, y - 8, 640 - L, 16, GRIJS, DONKER, 2, 3)
    p.rect(120, y - 12, 30, 24, DONKER, DONKER, 2, 1)
    p.tekst(150 + L / 2, y + 10, t, 28, vet=True, kleur=BLAUW)
    p.tekst(80, y - 60, d, 26, "start", ROOD if "?" in d else DONKER, True)

p = prent("spuitbus-zon", "Een spuitbus die in de felle zon op een vensterbank ligt")
p.cirkel(130, 120, 60, GEEL, ORANJE, 4)
for k in range(8):
    a = math.radians(k * 45)
    p.lijn(130 + 75 * math.cos(a), 120 + 75 * math.sin(a), 130 + 100 * math.cos(a), 120 + 100 * math.sin(a), ORANJE, 5)
p.rect(380, 150, 140, 280, "#d84f4f", DONKER, 16, 4)
p.rect(415, 110, 70, 40, LICHTGRIJS, DONKER, 6, 3)
p.rect(440, 85, 20, 25, "#ffffff", DONKER, 4, 3)
p.rect(380, 220, 140, 60, "#ffffff", DONKER, 0, 2)
p.tekst(450, 260, "spray", 24, vet=True)
p.rect(200, 430, 500, 30, LICHTGRIJS, DONKER, 4, 3)
p.pijl(220, 200, 360, 260, ORANJE, 4)

# --- arbeid en energie -------------------------------------------------------------------
p = prent("doos-dragen", "Iemand draagt een doos horizontaal door een kamer: de kracht van de armen wijst omhoog, de verplaatsing horizontaal")
p.lijn(0, 440, 800, 440, DONKER, 4)
mens(p, 300, 440, 5.0)
blok(p, 330, 230, 120, 90, "#d9b38c")
kracht(p, 390, 230, 390, 100, "F", ROOD, 12, 0)
p.pijl(470, 380, 720, 380, BLAUW, 6, 22)
p.tekst(600, 360, "verplaatsing", 26, kleur=BLAUW, vet=True)

p = prent("optillen-3m", "Een krat van 5,0 kg wordt van de grond 3,0 m omhoog getild tot op een plank")
p.lijn(0, 450, 800, 450, DONKER, 4)
p.rect(480, 140, 280, 20, BRUIN, DONKER, 2, 3)
p.rect(735, 160, 20, 290, BRUIN, DONKER, 0, 3)
blok(p, 300, 380, 100, 70, "#d9b38c", "5,0 kg")
blok(p, 560, 70, 100, 70, "#d9b38c", "5,0 kg")
p.boogpijl("M 350 370 C 360 200, 450 110, 550 105", GRIJS, 4)
p.pijl(200, 450, 200, 160, BLAUW, 4)
p.pijl(200, 160, 200, 450, BLAUW, 4)
p.tekst(185, 310, "3,0 m", 28, "end", BLAUW, True)

p = prent("bal-valt-muur", "Een bal valt van een muur naar beneden, met de snelheid die onderweg groter wordt")
p.rect(80, 120, 160, 340, "#c98b6b", DONKER, 0, 4)
for y in range(150, 460, 40):
    p.lijn(80, y, 240, y, DONKER, 2)
p.lijn(0, 460, 800, 460, DONKER, 4)
for i, y in enumerate((100, 190, 300, 420)):
    p.cirkel(330, y, 20, ORANJE, DONKER, 3)
    if i:
        p.pijl(380, y - 10 * i, 380, y + 20 * i, BLAUW, 5, 16)
p.tekst(560, 200, "Welke energie wordt", 26, kleur=ROOD, vet=True)
p.tekst(560, 235, "omgezet in welke?", 26, kleur=ROOD, vet=True)

p = prent("sankey-lamp", "Energiestroomdiagram van een lamp: 60 J elektrische energie komt binnen, een smalle pijl van 9 J licht gaat verder, een brede pijl warmte buigt af")
p.rect(60, 160, 300, 180, "#f6dcae", "none", 0, 0)
p.tekst(200, 260, "60 J", 36, kleur=DONKER, vet=True)
p.tekst(200, 140, "elektrische energie", 24, kleur=DONKER)
p.veelhoek([(360, 160), (640, 160), (640, 140), (720, 187), (640, 214), (640, 187), (360, 187)], GEEL, DONKER, 3)
p.tekst(560, 130, "licht: 9 J", 26, kleur=ORANJE, vet=True)
p.pad("M 360 187 L 360 340 C 360 410, 400 430, 460 430 L 460 450 L 520 410 L 460 370 L 460 390 C 440 390, 513 380, 513 340 L 513 187 Z", "#f3b3a5", DONKER, 3)
p.tekst(620, 420, "warmte", 26, kleur=ROOD, vet=True)
p.tekst(400, 50, "Hoeveel procent is het rendement?", 26, kleur=ROOD, vet=True)

# --- warmte ---------------------------------------------------------------------------
p = prent("warmtetransport-drie", "Een pan op een vuur met drie soorten warmtetransport aangeduid door A, B en C: door het handvat, door het bewegende water en als straling naar de hand")
p.rect(240, 420, 320, 30, "#555", DONKER, 4, 3)
for x in (300, 360, 420, 480):
    p.pad(f"M {x} 420 c -20 -30 10 -40 0 -70 c 25 25 30 50 0 70 Z", ORANJE, ROOD, 2)
p.pad("M 220 200 L 580 200 L 560 350 L 240 350 Z", "#8a96a3", DONKER, 4)
p.rect(236, 220, 328, 126, LICHTBLAUW, "none", 0, 0)
p.rect(580, 205, 180, 24, "#5a5a5a", DONKER, 8, 3)
p.boogpijl("M 330 320 C 300 260, 340 240, 380 250", ROOD, 4)
p.boogpijl("M 470 260 C 500 280, 470 320, 430 320", ROOD, 4)
p.tekst(400, 300, "B", 32, "middle", ROOD, True)
p.pijl(600, 190, 740, 190, ROOD, 4)
p.tekst(680, 170, "A", 32, "middle", ROOD, True)
p.svg(f'<path d="M 170 390 q 10 -10 0 -20 q -10 -10 0 -20 q 10 -10 0 -20" fill="none" stroke="{ORANJE}" stroke-width="4"/>')
p.cirkel(110, 330, 34, HUID, DONKER, 3)
p.tekst(165, 450, "C", 32, "middle", ROOD, True)
p.tekst(400, 60, "Hoe heten A, B en C?", 28, kleur=ROOD, vet=True)

p = prent("metaal-en-hout", "Een metalen lepel en een houten lepel die al uren in dezelfde kamer liggen, met een thermometer die 20 °C aangeeft")
p.ellips(220, 180, 70, 45, "#c6ccd4", DONKER, 4)
p.rect(205, 225, 30, 230, "#c6ccd4", DONKER, 12, 4)
p.ellips(500, 180, 70, 45, "#c99b6b", DONKER, 4)
p.rect(485, 225, 30, 230, "#c99b6b", DONKER, 12, 4)
p.tekst(220, 100, "metaal", 26, vet=True)
p.tekst(500, 100, "hout", 26, vet=True)
p.rect(680, 100, 30, 300, "#ffffff", DONKER, 15, 3)
p.rect(688, 260, 14, 135, ROOD, "none", 7, 0)
p.tekst(695, 440, "20 °C", 26, vet=True, kleur=ROOD)

p = prent("opwarmingscurve", "Opwarmingscurve van ijs: de temperatuur stijgt, blijft dan een tijd vlak op 0 °C (met vraagteken), stijgt dan weer")
assen(p, 110, 440, 640, 400, "tijd", "θ (°C)")
p.lijn(110, 330, 740, 330, GRIJS, 2, True)
p.tekst(100, 338, "0", 24, "end")
p.pad("M 110 420 L 230 330 L 460 330 L 700 120", "none", BLAUW, 6)
vraag(p, 345, 300)

p = prent("fasen-driehoek", "Drie toestanden vast, vloeibaar en gas met pijlen ertussen; de pijl van vast rechtstreeks naar gas heeft een vraagteken")
for x, y, t, k in ((150, 380, "vast", "#9bb0c8"), (650, 380, "vloeibaar", LICHTBLAUW), (400, 110, "gas", "#eef4fb")):
    p.rect(x - 100, y - 40, 200, 80, k, DONKER, 20, 3)
    p.tekst(x, y + 10, t, 30, vet=True)
p.pijl(260, 370, 540, 370, GRIJS, 4)
p.pijl(540, 400, 260, 400, GRIJS, 4)
p.pijl(620, 335, 470, 155, GRIJS, 4)
p.pijl(440, 150, 590, 330, GRIJS, 4)
p.pijl(185, 335, 335, 155, ROOD, 6)
vraag(p, 230, 240)

# --- elektriciteit ------------------------------------------------------------------
p = prent("lamp-230v", "Een gloeilamp op 230 V waar een stroom van 0,50 A door loopt")
p.cirkel(400, 200, 110, "#fff3c4", DONKER, 4)
p.pad("M 360 300 L 360 360 L 440 360 L 440 300", LICHTGRIJS, DONKER, 4)
p.pad("M 370 230 L 385 160 L 400 230 L 415 160 L 430 230", "none", ORANJE, 4)
for y in (320, 340):
    p.lijn(360, y, 440, y, DONKER, 2)
p.tekst(150, 200, "230 V", 36, kleur=BLAUW, vet=True)
p.tekst(650, 200, "0,50 A", 36, kleur=ORANJE, vet=True)
p.tekst(400, 440, "R = ?", 36, kleur=ROOD, vet=True)

p = prent("ampere-waar", "Een stroomkring met een bron en een lamp; een ampèremeter met een vraagteken: hoe moet die erin?")
p.pad("M 150 120 L 650 120 L 650 380 L 150 380 Z", "none", DONKER, 4)
p.rect(130, 220, 40, 60, "#ffffff", "none", 0, 0)
bron(p, 150, 250)
p.rect(380, 100, 40, 40, "#ffffff", "none", 0, 0)
lamp(p, 400, 120)
meter(p, 400, 260, "A")
vraag(p, 460, 240)

p = prent("kerstsnoer-serie", "Een snoer lampjes achter elkaar in één kring met een bron; één lampje is stuk en alle lampjes zijn uit")
p.pad("M 100 150 L 700 150 L 700 380 L 100 380 Z", "none", DONKER, 4)
p.rect(80, 240, 40, 60, "#ffffff", "none", 0, 0)
bron(p, 100, 270)
for i, x in enumerate((220, 340, 460, 580)):
    p.rect(x - 24, 126, 48, 48, "#ffffff", "none", 0, 0)
    lamp(p, x, 150, True)
p.pad("M 445 120 l 10 18 l -8 6 l 12 20", "none", ROOD, 4)
p.tekst(460, 100, "stuk", 24, kleur=ROOD, vet=True)
p.tekst(400, 450, "Waarom zijn ze allemaal uit?", 26, kleur=ROOD, vet=True)

p = prent("parallel-30-60", "Een schakeling met twee weerstanden van 30 Ω en 60 Ω in parallel over een bron")
p.pad("M 150 100 L 650 100 L 650 400 L 150 400 Z", "none", DONKER, 4)
p.lijn(450, 100, 450, 400, DONKER, 4)
p.rect(130, 220, 40, 60, "#ffffff", "none", 0, 0)
bron(p, 150, 250)
weerstand(p, 450, 250, "30 Ω", True)
weerstand(p, 650, 250, "60 Ω", True)
p.tekst(330, 470, "R_s = ?", 32, kleur=ROOD, vet=True)

# --- licht --------------------------------------------------------------------------
p = prent("kernschaduw", "Een kleine lamp, een bal en een scherm: achter de bal ligt een donkere zone op het scherm, met een vraagteken")
p.cirkel(110, 250, 22, GEEL, ORANJE, 4)
p.cirkel(380, 250, 60, "#8a96a3", DONKER, 4)
p.rect(680, 60, 20, 380, LICHTGRIJS, DONKER, 0, 3)
p.lijn(110, 250, 690, 250 - 580 * 60 / 270 * 0.98, GEEL, 3)
p.lijn(110, 250, 690, 250 + 580 * 60 / 270 * 0.98, GEEL, 3)
p.veelhoek([(380, 190), (680, 250 - 580 * 60 / 270 * 0.98), (680, 250 + 580 * 60 / 270 * 0.98), (380, 310)], "#3d3d3d", "none", 0)
p.cirkel(380, 250, 60, "#8a96a3", DONKER, 4)
vraag(p, 740, 260)

p = prent("vlakke-spiegel", "Een kind staat 2 m voor een vlakke spiegel; achter de spiegel zie je een vaag spiegelbeeld op een onbekende afstand")
p.rect(390, 60, 20, 380, LICHTBLAUW, DONKER, 2, 4)
mens(p, 200, 420, 4.0)
mens(p, 600, 420, 4.0, "#b8c2cc")
p.pijl(210, 450, 390, 450, BLAUW, 3)
p.pijl(390, 450, 210, 450, BLAUW, 3)
p.tekst(300, 485, "2 m", 26, kleur=BLAUW, vet=True)
p.pijl(410, 450, 590, 450, ROOD, 3)
p.pijl(590, 450, 410, 450, ROOD, 3)
vraag(p, 500, 495, 36)
p.tekst(400, 40, "spiegel", 24, kleur=GRIJS)

p = prent("stok-in-water", "Een stok die schuin in een bak water staat en aan het wateroppervlak geknikt lijkt")
p.rect(150, 200, 500, 260, LICHTBLAUW, DONKER, 0, 4)
p.lijn(150, 200, 650, 200, BLAUW, 4)
p.lijn(220, 60, 420, 200, BRUIN, 14)
p.lijn(420, 200, 560, 330, BRUIN, 14)
p.lijn(420, 200, 610, 420, BRUIN, 4, True)
p.tekst(600, 120, "Waarom lijkt", 26, kleur=ROOD, vet=True)
p.tekst(600, 155, "de stok geknikt?", 26, kleur=ROOD, vet=True)

p = prent("bolle-lens-ver", "Een bolle lens met de brandpunten F en 2F aan beide kanten; een voorwerpspijl staat verder dan 2F, het beeld is een vraagteken")
p.lijn(40, 260, 760, 260, DONKER, 2)
p.ellips(400, 260, 22, 170, LICHTBLAUW, BLAUW, 4)
for x, t in ((260, "F"), (120, "2F"), (540, "F"), (680, "2F")):
    p.cirkel(x, 260, 6, DONKER, DONKER, 1)
    p.tekst(x, 295, t, 24, vet=True)
p.pijl(70, 260, 70, 160, ORANJE, 6, 22)
p.lijn(70, 160, 400, 160, GEEL, 3)
p.lijn(400, 160, 650, 320, GEEL, 3, True)
p.lijn(70, 160, 400, 260, GEEL, 3)
p.lijn(400, 260, 650, 335, GEEL, 3, True)
vraag(p, 640, 400)

# --- meten ----------------------------------------------------------------------------
p = prent("meniscus-aflezen", "Een vergrote maatcilinder met een holle vloeistofrand en drie leeslijnen A, B en C")
p.rect(250, 60, 300, 400, "#ffffff", "none", 0, 0)
p.pad("M 250 60 L 250 460 M 550 60 L 550 460", "none", DONKER, 6)
p.pad("M 253 200 Q 400 300 547 200 L 547 457 L 253 457 Z", LICHTBLAUW, BLAUW, 3)
for y, t in ((200, "A"), (250, "B"), (275, "C")):
    p.lijn(170, y, 630, y, ROOD, 3, True)
    p.tekst(660, y + 10, t, 30, "middle", ROOD, True)
p.tekst(400, 40, "Waar lees je af?", 28, kleur=ROOD, vet=True)

p = prent("multimeter-draaiknop", "De draaiknop van een multimeter met standen zoals DCV, ACV, DCA en Ω")
p.rect(230, 30, 340, 440, "#f3d14b", DONKER, 30, 5)
p.rect(270, 60, 260, 100, "#cfd8c4", DONKER, 8, 3)
p.tekst(400, 130, "0.000", 48, kleur=DONKER, vet=True)
p.cirkel(400, 320, 80, "#333", DONKER, 4)
p.rect(392, 245, 16, 70, "#ffffff", "none", 4, 0)
for a, t in ((150, "DCV"), (100, "ACV"), (50, "DCA"), (10, "Ω"), (200, "OFF")):
    r = math.radians(a)
    p.tekst(400 + 130 * math.cos(r), 330 - 120 * math.sin(r), t, 24, vet=True)
p.tekst(680, 250, "gelijkspanning:", 22, kleur=ROOD, vet=True)
p.tekst(680, 280, "welke stand?", 22, kleur=ROOD, vet=True)

p = prent("bekers-afkoelen", "Drie bekers van glas, metaal en piepschuim met heet water en een thermometer in elk")
for x, k, t in ((160, LICHTBLAUW, "glas"), (400, "#c6ccd4", "metaal"), (640, "#ffffff", "piepschuim")):
    p.pad(f"M {x-80} 220 L {x-65} 440 L {x+65} 440 L {x+80} 220 Z", k, DONKER, 4)
    p.rect(x - 70, 260, 140, 170, "#bcd6ee", "none", 0, 0, 'opacity="0.6"')
    p.rect(x + 10, 120, 18, 260, "#ffffff", DONKER, 9, 3)
    p.rect(x + 14, 260, 10, 115, ROOD, "none", 5, 0)
    p.svg(f'<path d="M {x-30} 210 q 10 -15 0 -30 q -10 -15 0 -30" fill="none" stroke="{GRIJS}" stroke-width="3"/>')
    p.tekst(x, 480, t, 24, vet=True)
p.tekst(400, 60, "Wat moet je gelijk houden?", 26, kleur=ROOD, vet=True)


KOPPELING = [
    (T(GRO, 1), 4, "snelheidsmeter"),
    (T(GRO, 1), 14, "potlood-meetlat"),
    (T(GRO, 2), 8, "drie-maatcilinders"),
    (T(GRO, 2), 10, "veer-grafiek"),
    (T(ERB, 1), 1, "atletiekpiste"),
    (T(ERB, 1), 9, "getallenas-wandelaar"),
    (T(ERB, 2), 2, "xt-stilstand"),
    (T(ERB, 2), 7, "vt-oppervlakte"),
    (T(VER, 1), 3, "vt-schuin"),
    (T(VER, 1), 10, "vt-a-en-b"),
    (T(VER, 2), 3, "worp-omhoog"),
    (T(VER, 2), 9, "parachutist"),
    (T(KRA, 1), 1, "boek-op-tafel"),
    (T(KRA, 1), 6, "slee-touw"),
    (T(KRA, 2), 6, "twee-veren"),
    (T(ARC, 1), 7, "schip-en-bout"),
    (T(ARC, 1), 10, "dynamometer-water"),
    (T(ARC, 2), 4, "moersleutels"),
    (T(ARC, 2), 6, "wip-kinderen"),
    (T(DRU, 1), 4, "sneeuwschoenen"),
    (T(DRU, 1), 8, "blok-twee-zijden"),
    (T(DRU, 2), 6, "hydraulische-pers"),
    (T(DRU, 2), 11, "vaten-zelfde-diepte"),
    (T(GAS, 1), 0, "gas-deeltjes-vat"),
    (T(GAS, 1), 6, "luchtlagen-berg"),
    (T(GAS, 2), 3, "spuit-samendrukken"),
    (T(GAS, 2), 13, "spuitbus-zon"),
    (T(ARB, 1), 4, "doos-dragen"),
    (T(ARB, 1), 7, "optillen-3m"),
    (T(ARB, 2), 5, "sankey-lamp"),
    (T(ARB, 2), 7, "bal-valt-muur"),
    (T(WAR, 1), 2, "warmtetransport-drie"),
    (T(WAR, 1), 14, "metaal-en-hout"),
    (T(WAR, 2), 1, "fasen-driehoek"),
    (T(WAR, 2), 4, "opwarmingscurve"),
    (T(ELE, 1), 2, "lamp-230v"),
    (T(ELE, 1), 6, "ampere-waar"),
    (T(ELE, 2), 3, "parallel-30-60"),
    (T(ELE, 2), 7, "kerstsnoer-serie"),
    (T(LIC, 1), 6, "vlakke-spiegel"),
    (T(LIC, 1), 8, "kernschaduw"),
    (T(LIC, 2), 3, "stok-in-water"),
    (T(LIC, 2), 7, "bolle-lens-ver"),
    (T(VEI, 1), 2, "multimeter-draaiknop"),
    (T(VEI, 1), 5, "meniscus-aflezen"),
    (T(VEI, 2), 9, "bekers-afkoelen"),
]


# --- beelden van Kim (29/11): vervangen de tekening met dezelfde naam ---------------------
# Eigen beelden van Connectopia, gemaakt met AI (bron onder het beeld en in
# ../fotobronnen-fysica-boost.json); originelen in de projectmap beelden-gewone-hoofdstukken/eigen-beelden.
FOTOS = {
    "foto-dynamometer-water": "Twee dynamometers met dezelfde steen: in de lucht 50 N, in water 32 N",
}
_VERVANGEN = {n[len("foto-"):] for n in FOTOS}
PRENTEN = [p for p in PRENTEN if p.naam not in _VERVANGEN]
KOPPELING = [(t, nr, "foto-" + n if n in _VERVANGEN else n) for t, nr, n in KOPPELING]
