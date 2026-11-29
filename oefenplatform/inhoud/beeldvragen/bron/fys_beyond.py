"""Beelden bij gewone vragen van fysica 🌌 Beyond doorstroom.

Zelf getekend. Het beeld toont de opstelling of de situatie uit de vraag;
de uitkomst staat er nooit op (geen baan, geen pijl met het antwoord).
KOPPELING: (hoofdstuktitel, vraagnummer vanaf 0, beeldnaam).
"""
import json
import math
from pathlib import Path
from teken import (Prent, mens, boom, DONKER, GROEN, LICHTGROEN, BLAUW, LICHTBLAUW,
                   ORANJE, ROOD, GEEL, GRIJS, LICHTGRIJS, BRUIN, ZAND, PAARS)

MAP = "fysica-beyond"
BEST = "beyond/fysica.json"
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


def weerstand(p, x, y, t, hor=True):
    if hor:
        p.rect(x - 45, y - 18, 90, 36, "#ffffff", DONKER, 2, 4)
        p.tekst(x, y - 30, t, 24, vet=True)
    else:
        p.rect(x - 18, y - 45, 36, 90, "#ffffff", DONKER, 2, 4)
        p.tekst(x + 30, y + 8, t, 24, "start", vet=True)


def bron(p, x, y, t=""):
    p.lijn(x - 8, y - 30, x - 8, y + 30, DONKER, 4)
    p.lijn(x + 8, y - 16, x + 8, y + 16, DONKER, 8)
    if t:
        p.tekst(x, y + 62, t, 24, vet=True)


def lading(p, x, y, r, t, kl):
    p.cirkel(x, y, r, kl, DONKER, 3)
    p.tekst(x, y + 9, t, 26, vet=True, kleur="#ffffff")


# --- elektrostatica ------------------------------------------------------------
p = prent("pvc-wol", "Een pvc-staaf wordt met een wollen doek gewreven")
p.rect(120, 220, 520, 44, "#d8dde2", DONKER, 22, 3)
p.pad("M330,190 Q380,170 440,190 Q470,240 440,290 Q380,310 330,290 Q300,240 330,190 Z", "#c9a874", BRUIN, 3)
for i in range(6):
    p.pad(f"M{335 + i * 18},200 q6,40 0,85", "none", "#a88a5a", 2)
p.pijl(280, 360, 480, 360, GRIJS, 4)
p.pijl(480, 390, 280, 390, GRIJS, 4)
p.tekst(170, 210, "pvc", 26, vet=True)
p.tekst(390, 150, "wol", 26, vet=True, kleur=BRUIN)
k("Elektrische lading, geleiders en influentie", 1, 12, "pvc-wol")

p = prent("twee-bollen-raken", "Twee gelijke metalen bollen op een isolerend voetje: +12 nC en −4 nC, ze raken elkaar even")
for x, t, kl in ((300, "+12 nC", ROOD), (500, "−4 nC", BLAUW)):
    p.cirkel(x, 220, 100, "#d8dde2", DONKER, 4)
    p.rect(x - 8, 320, 16, 120, "#c9a874", DONKER, 2, 2)
    p.rect(x - 50, 440, 100, 16, GRIJS, DONKER, 2, 2)
    p.tekst(x, 232, t, 30, vet=True, kleur=kl)
k("Elektrische lading, geleiders en influentie", 2, 1, "twee-bollen-raken")

p = prent("drie-ladingen-lijn", "Drie gelijke positieve ladingen op één rechte lijn, op gelijke afstanden")
p.lijn(80, 250, 720, 250, GRIJS, 2, True)
for x in (180, 400, 620):
    lading(p, x, 250, 40, "+", ROOD)
for a, b in ((180, 400), (400, 620)):
    p.lijn(a + 45, 330, b - 45, 330, DONKER, 2)
    p.tekst((a + b) / 2, 370, "r", 28, vet=True, schuin=True)
vraag(p, 400, 170)
k("De wet van Coulomb en het elektrisch veld", 1, 7, "drie-ladingen-lijn")

# --- schakelingen ---------------------------------------------------------------
p = prent("serie-4-6", "Een bron met twee weerstanden van 4,0 Ω en 6,0 Ω in serie")
p.pad("M150,120 L650,120 L650,380 L150,380 Z", "none", DONKER, 4)
p.rect(130, 230, 40, 40, "#ffffff", "none", 0, 0)
bron(p, 150, 250)
for x, t in ((320, "4,0 Ω"), (500, "6,0 Ω")):
    p.rect(x - 50, 100, 100, 40, "#ffffff", "none", 0, 0)
    weerstand(p, x, 120, t)
p.tekst(400, 450, "Rv = ?", 30, vet=True, kleur=ROOD)
k("Elektrodynamica: stroom, weerstand en schakelingen", 2, 2, "serie-4-6")

p = prent("parallel-4-6", "Een bron met twee weerstanden van 4,0 Ω en 6,0 Ω parallel")
p.pad("M150,100 L450,100 M450,100 L450,400 M150,400 L450,400 M150,100 L150,400", "none", DONKER, 4)
p.pad("M450,100 L620,100 L620,400 L450,400", "none", DONKER, 4)
p.rect(130, 230, 40, 40, "#ffffff", "none", 0, 0)
bron(p, 150, 250)
for x, t in ((450, "4,0 Ω"), (620, "6,0 Ω")):
    p.rect(x - 22, 200, 44, 100, "#ffffff", "none", 0, 0)
    weerstand(p, x, 250, t, hor=False)
p.tekst(300, 470, "Rv = ?", 30, vet=True, kleur=ROOD)
k("Elektrodynamica: stroom, weerstand en schakelingen", 2, 3, "parallel-4-6")

p = prent("gemengd-10-20-20", "Een weerstand van 10 Ω in serie met twee parallelle weerstanden van 20 Ω")
p.pad("M120,110 L460,110 M460,110 L460,390 M120,390 L460,390 M120,110 L120,390 M460,110 L640,110 L640,390 L460,390", "none", DONKER, 4)
p.rect(100, 230, 40, 40, "#ffffff", "none", 0, 0)
bron(p, 120, 250)
p.rect(240, 90, 100, 40, "#ffffff", "none", 0, 0)
weerstand(p, 290, 110, "10 Ω")
for x in (460, 640):
    p.rect(x - 22, 200, 44, 100, "#ffffff", "none", 0, 0)
    weerstand(p, x, 250, "20 Ω", hor=False)
p.tekst(330, 465, "Rv = ?", 30, vet=True, kleur=ROOD)
k("Elektrodynamica: stroom, weerstand en schakelingen", 2, 13, "gemengd-10-20-20")

# --- magnetisme ------------------------------------------------------------------
p = prent("magneten-n-n", "Twee staafmagneten met hun noordpolen naar elkaar toe")
for x, links in ((90, "Z"), (430, "N")):
    kl1, kl2 = (BLAUW, ROOD) if links == "Z" else (ROOD, BLAUW)
    p.rect(x, 210, 140, 80, kl1, DONKER, 0, 3)
    p.rect(x + 140, 210, 140, 80, kl2, DONKER, 0, 3)
    p.tekst(x + 70, 262, links, 34, vet=True, kleur="#ffffff")
    p.tekst(x + 210, 262, "N" if links == "Z" else "Z", 34, vet=True, kleur="#ffffff")
p.pijl(280, 360, 360, 360, GRIJS, 4)
p.pijl(560, 360, 480, 360, GRIJS, 4)
k("Magneten en het magnetisch veld", 1, 9, "magneten-n-n")

p = prent("twee-draden-zelfde-zin", "Twee evenwijdige draden waar de stroom in dezelfde zin loopt")
for x in (300, 500):
    p.lijn(x, 60, x, 440, DONKER, 8)
    p.pijl(x + 30, 330, x + 30, 170, ROOD, 5)
    p.tekst(x + 50, 260, "I", 30, "start", ROOD, True)
vraag(p, 400, 260)
k("De magnetische kracht op een stroom en op een lading", 1, 7, "twee-draden-zelfde-zin")

p = prent("magneet-in-spoel", "De noordpool van een staafmagneet wordt in een spoel geduwd; de spoel hangt aan een meter")
for i in range(7):
    p.ellips(430 + i * 34, 250, 22, 80, "none", BRUIN, 5)
p.rect(80, 215, 120, 70, ROOD, DONKER, 0, 3)
p.rect(200, 215, 120, 70, BLAUW, DONKER, 0, 3)
p.tekst(140, 262, "Z", 32, vet=True, kleur="#ffffff")
p.tekst(260, 262, "N", 32, vet=True, kleur="#ffffff")
p.rect(80, 215, 120, 70, BLAUW, DONKER, 0, 3)
p.rect(200, 215, 120, 70, ROOD, DONKER, 0, 3)
p.tekst(140, 262, "Z", 32, vet=True, kleur="#ffffff")
p.tekst(260, 262, "N", 32, vet=True, kleur="#ffffff")
p.pijl(150, 160, 330, 160, GRIJS, 5)
p.pad("M430,330 L430,420 L520,420 M634,330 L634,420 L580,420", "none", DONKER, 3)
p.cirkel(550, 420, 34, "#ffffff", DONKER, 3)
p.lijn(550, 420, 550, 395, DONKER, 3)
vraag(p, 700, 160)
k("Elektromagnetische inductie", 1, 8, "magneet-in-spoel")

p = prent("transformator-500-50", "Een transformator met 500 windingen primair op 230 V en 50 windingen secundair")
p.rect(250, 100, 300, 300, "none", GRIJS, 0, 30)
for i in range(10):
    p.ellips(250, 150 + i * 20, 40, 9, "none", ORANJE, 4)
for i in range(3):
    p.ellips(550, 210 + i * 36, 40, 12, "none", BLAUW, 4)
p.tekst(150, 260, "500", 30, vet=True, kleur=ORANJE)
p.tekst(660, 260, "50", 30, vet=True, kleur=BLAUW)
p.tekst(150, 460, "230 V", 30, vet=True)
p.tekst(660, 460, "?", 40, vet=True, kleur=ROOD)
k("Elektromagnetische inductie", 2, 4, "transformator-500-50")

# --- mechanica ------------------------------------------------------------------
p = prent("wip-30-40", "Een wip: een kind van 30 kg op 2 m van het draaipunt, een kind van 40 kg op een onbekende afstand")
p.veelhoek([(370, 420), (430, 420), (400, 330)], GRIJS)
p.rect(80, 318, 640, 16, BRUIN, DONKER, 4, 3)
mens(p, 160, 318, 2.0, BLAUW)
mens(p, 590, 318, 2.4, ORANJE)
p.tekst(160, 170, "30 kg", 26, vet=True, kleur=BLAUW)
p.tekst(590, 150, "40 kg", 26, vet=True, kleur=ORANJE)
p.lijn(160, 370, 400, 370, DONKER, 2)
p.tekst(280, 400, "2 m", 26, vet=True)
p.lijn(400, 450, 590, 450, DONKER, 2)
vraag(p, 495, 490, 36)
k("Statica: krachten, moment en evenwicht", 2, 8, "wip-30-40")

p = prent("kist-op-helling", "Een kist staat op een schuine helling")
p.veelhoek([(80, 430), (720, 430), (720, 150)], "#e9d7a8")
a = math.atan2(280, 640)
cx, cy = 440, 430 - 280 * (440 - 80) / 640
p.svg(f'<rect x="{cx - 60}" y="{cy - 100}" width="120" height="100" fill="#c98b5a" stroke="#24331b" stroke-width="3" '
      f'transform="rotate({-math.degrees(a):.1f} {cx} {cy})"/>')
k("Statica: krachten, moment en evenwicht", 1, 7, "kist-op-helling")

p = prent("paard-kar", "Een paard trekt een kar")
p.lijn(30, 430, 770, 430, DONKER, 3)
p.rect(80, 260, 220, 110, "#c98b5a", DONKER, 6, 3)
for x in (130, 250):
    p.cirkel(x, 390, 40, "#ffffff", DONKER, 5)
    p.cirkel(x, 390, 6, DONKER, DONKER, 1)
p.lijn(300, 300, 460, 300, BRUIN, 5)
p.ellips(540, 290, 110, 50, "#8a5a44", DONKER, 3)
p.pad("M620,270 L680,190 L720,200 L700,240 L650,300 Z", "#8a5a44", DONKER, 3)
for x in (460, 500, 590, 620):
    p.rect(x, 320, 16, 110, "#8a5a44", DONKER, 3, 2)
k("De wetten van Newton", 2, 13, "paard-kar")

p = prent("lift-omhoog", "Iemand staat in een lift die versnelt naar boven")
p.rect(280, 60, 240, 400, "#eef1f4", DONKER, 4, 5)
p.lijn(400, 0, 400, 60, DONKER, 4)
mens(p, 400, 455, 4.6)
p.pijl(600, 360, 600, 140, ROOD, 6)
p.tekst(640, 260, "a", 32, "start", ROOD, True)
k("De wetten van Newton", 2, 17, "lift-omhoog")

p = prent("fietser-heen-terug", "Een fietser rijdt 4,5 km naar het noorden en daarna 1,5 km terug")
p.lijn(200, 450, 200, 60, GRIJS, 3, True)
p.pijl(230, 440, 230, 80, BLAUW, 6)
p.tekst(260, 270, "4,5 km", 28, "start", BLAUW, True)
p.pijl(330, 80, 330, 200, ORANJE, 6)
p.tekst(360, 150, "1,5 km", 28, "start", ORANJE, True)
p.cirkel(200, 450, 10, DONKER, DONKER, 1)
p.tekst(120, 460, "start", 24, vet=True)
p.tekst(680, 90, "N", 34, vet=True)
p.pijl(680, 200, 680, 110, DONKER, 4)
k("Rechtlijnige beweging", 1, 6, "fietser-heen-terug")

p = prent("twee-kogels-tafel", "Twee kogels op dezelfde hoogte: de ene valt gewoon los, de andere wordt horizontaal weggeschoten")
p.lijn(30, 450, 770, 450, DONKER, 3)
p.rect(60, 150, 250, 20, BRUIN, DONKER, 2, 3)
p.lijn(90, 170, 90, 450, BRUIN, 8)
p.lijn(280, 170, 280, 450, BRUIN, 8)
p.cirkel(330, 135, 15, DONKER, DONKER, 1)
p.pijl(350, 135, 440, 135, ROOD, 4)
p.cirkel(330, 200, 15, GRIJS, DONKER, 1)
p.pijl(330, 220, 330, 290, GRIJS, 4)
k("De horizontale worp", 1, 4, "twee-kogels-tafel")

p = prent("klif-voetbal", "Een voetbal wordt horizontaal van een klif van 45 m weggetrapt en komt 60 m verder neer")
p.rect(0, 380, 800, 120, LICHTBLAUW, "none", 0, 0)
p.veelhoek([(0, 120), (200, 120), (220, 380), (0, 380)], "#b8a27e")
p.cirkel(185, 105, 15, "#ffffff", DONKER, 3)
p.pijl(205, 105, 290, 105, ROOD, 4)
p.tekst(300, 100, "v₀ = ?", 28, "start", ROOD, True)
p.lijn(250, 120, 250, 380, DONKER, 2)
p.tekst(270, 260, "45 m", 26, "start", vet=True)
p.lijn(220, 420, 700, 420, DONKER, 2)
p.tekst(460, 455, "60 m", 26, vet=True)
p.cirkel(700, 375, 8, "#ffffff", DONKER, 2)
k("De horizontale worp", 2, 10, "klif-voetbal")

p = prent("steen-touw-rond", "Iemand slingert een steen aan een touw rond, van bovenaf gezien")
p.cirkel(400, 250, 180, "none", GRIJS, 2, 'stroke-dasharray="10 10"')
p.cirkel(400, 250, 30, "#f3d9c0", DONKER, 3)
p.lijn(400, 250, 527, 123, BRUIN, 4)
p.cirkel(527, 123, 20, "#8a8470", DONKER, 3)
p.boogpijl("M250,355 A180,180 0 0 1 220,230", DONKER, 4)
vraag(p, 640, 90)
k("De gravitatiekracht en de cirkelbeweging", 1, 15, "steen-touw-rond")

p = prent("slee-heuvel-5m", "Een slee van 20 kg bovenaan een heuvel van 5 m hoog")
p.lijn(30, 440, 770, 440, DONKER, 3)
p.pad("M40,440 L40,160 Q300,160 520,440 Z", "#f4f7f9", DONKER, 3)
p.rect(70, 120, 90, 25, "#c0392b", DONKER, 4, 3)
p.lijn(70, 150, 170, 150, DONKER, 4)
p.tekst(115, 100, "20 kg", 26, vet=True)
p.lijn(20, 160, 20, 440, DONKER, 2)
p.tekst(30, 300, "5 m", 26, "start", vet=True)
p.tekst(640, 400, "v = ?", 30, vet=True, kleur=ROOD)
k("Arbeid, energie en vermogen", 2, 8, "slee-heuvel-5m")

p = prent("bal-stuitert", "Een bal valt van 2 m hoog en stuitert terug tot 1,4 m")
p.lijn(30, 440, 770, 440, DONKER, 3)
p.cirkel(280, 80, 22, ORANJE, DONKER, 3)
p.pijl(280, 110, 280, 410, GRIJS, 3, stippel=True)
p.cirkel(500, 176, 22, ORANJE, DONKER, 3)
p.pijl(500, 410, 500, 210, GRIJS, 3, stippel=True)
p.lijn(180, 80, 240, 80, DONKER, 2)
p.tekst(170, 88, "2 m", 26, "end", vet=True)
p.lijn(540, 176, 600, 176, DONKER, 2)
p.tekst(610, 184, "1,4 m", 26, "start", vet=True)
k("Arbeid, energie en vermogen", 2, 17, "bal-stuitert")

p = prent("duiker-20m", "Een duiker met een fles op 20 m diepte stijgt op naar het wateroppervlak")
p.rect(0, 60, 800, 440, "#4f8fd6", "none", 0, 0)
p.lijn(0, 60, 800, 60, DONKER, 3)
p.ellips(400, 360, 80, 26, "#2c3445", DONKER, 3)
p.rect(380, 320, 90, 20, "#f5a623", DONKER, 8, 2)
p.cirkel(310, 350, 20, "#2c3445", DONKER, 3)
p.pijl(400, 290, 400, 140, "#ffffff", 5)
p.lijn(720, 60, 720, 360, "#ffffff", 2)
p.tekst(735, 220, "20 m", 26, "start", "#ffffff", True)
for x, y in ((300, 300), (290, 260), (305, 220)):
    p.cirkel(x, y, 7, "none", "#ffffff", 2)
k("De gaswetten en de algemene gaswet", 2, 17, "duiker-20m")

p = prent("water-80-20", "Een kan met 1,0 kg water van 80 °C wordt gegoten bij 1,0 kg water van 20 °C")
for x, t, kl in ((140, "80 °C", ROOD), (460, "20 °C", BLAUW)):
    p.rect(x, 230, 180, 200, "#ffffff", DONKER, 6, 4)
    p.rect(x + 4, 300, 172, 126, LICHTBLAUW, "none", 0, 0)
    p.tekst(x + 90, 470, "1,0 kg", 26, vet=True)
    p.tekst(x + 90, 200, t, 30, vet=True, kleur=kl)
p.pijl(340, 260, 440, 300, GRIJS, 4)
vraag(p, 700, 330)
k("Warmteleer: temperatuur, warmte en faseovergangen", 1, 13, "water-80-20")

p = prent("bliksem-donder", "Een bliksemflits boven een veld en een stopwatch die 6,0 s aangeeft")
p.rect(0, 0, 800, 330, "#5d6878", "none", 0, 0)
p.ellips(250, 80, 200, 60, "#3e4756", "none", 0)
p.veelhoek([(240, 110), (200, 220), (240, 220), (210, 320), (290, 190), (250, 190), (280, 110)], GEEL, ORANJE, 3)
p.rect(0, 330, 800, 170, "#9cc5a1", "none", 0, 0)
p.cirkel(600, 330, 80, "#ffffff", DONKER, 5)
p.rect(590, 235, 20, 20, DONKER, DONKER, 2, 1)
p.tekst(600, 345, "6,0 s", 30, vet=True)
k("Licht, geluid en het elektromagnetisch spectrum", 2, 2, "bliksem-donder")
