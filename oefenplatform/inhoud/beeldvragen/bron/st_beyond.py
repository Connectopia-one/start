"""Beelden bij gewone vragen van statistiek 🌌 Beyond doorstroom.

Zelf getekend. Het beeld toont de situatie uit de vraag; de uitkomst staat
er nooit op (een rood vraagteken staat waar het antwoord zou komen).
"""
from teken import (Prent, mens, DONKER, GROEN, LICHTGROEN, BLAUW, LICHTBLAUW,
                   ORANJE, ROOD, GEEL, GRIJS, LICHTGRIJS, BRUIN, ZAND, PAARS)
from zoek import koppelaar

MAP = "statistiek-beyond"
PRENTEN = []
KOPPELING = []
kv = koppelaar("beyond/statistiek.json", KOPPELING)


def prent(naam, wat):
    p = Prent(naam, wat)
    PRENTEN.append(p)
    return p


def vraag(p, x, y, g=48):
    p.tekst(x, y, "?", g, "middle", ROOD, True)


def dobbel(p, x, y, n, z=90, vul="#ffffff"):
    p.rect(x, y, z, z, vul, DONKER, 14, 4)
    o = {1: [(2, 2)], 2: [(1, 1), (3, 3)], 3: [(1, 1), (2, 2), (3, 3)], 4: [(1, 1), (3, 1), (1, 3), (3, 3)],
         5: [(1, 1), (3, 1), (2, 2), (1, 3), (3, 3)], 6: [(1, 1), (3, 1), (1, 2), (3, 2), (1, 3), (3, 3)]}[n]
    for a, b in o:
        p.cirkel(x + a * z / 4, y + b * z / 4, z / 11, DONKER, DONKER, 1)


# --- telregels ----------------------------------------------------------------
p = prent("menukaart-4-6", "Een menukaart met vier voorgerechten en zes hoofdgerechten")
p.rect(220, 20, 360, 460, "#fffaf0", BRUIN, 12, 4)
p.tekst(400, 70, "MENU", 36, vet=True, kleur=BRUIN)
p.tekst(400, 115, "voorgerechten", 26, vet=True)
for i, t in enumerate(("soep", "salade", "kroketjes", "carpaccio")):
    p.tekst(400, 150 + i * 30, t, 24)
p.lijn(270, 275, 530, 275, GRIJS, 2)
p.tekst(400, 310, "hoofdgerechten", 26, vet=True)
for i, t in enumerate(("vol-au-vent", "pasta", "vis", "stoofvlees", "curry", "burger")):
    p.tekst(310 if i % 2 == 0 else 490, 345 + (i // 2) * 34, t, 24)
p.tekst(660, 250, "2 gangen:", 26, vet=True)
vraag(p, 660, 310, 60)
kv("Een menu heeft vier voorgerechten en zes hoofdgerechten", "menukaart-4-6")

p = prent("fietsslot-4-ringen", "Een cijferslot met vier draaiende ringen, op elke ring de cijfers 0 tot 9")
p.pad("M190,250 Q190,60 400,60 Q610,60 610,250", "none", GRIJS, 26)
p.rect(150, 230, 500, 170, "#2f2f2f", DONKER, 24, 4)
for i in range(4):
    x = 205 + i * 105
    p.rect(x, 255, 90, 120, "#d9d9d9", DONKER, 10, 3)
    for j, c in enumerate((("8", 285), ("9", 330), ("0", 368))):
        pass
    p.tekst(x + 45, 290, "9", 26, kleur=GRIJS)
    p.tekst(x + 45, 333, "0", 40, vet=True)
    p.tekst(x + 45, 368, "1", 26, kleur=GRIJS)
p.tekst(400, 450, "elke ring: 0 tot 9", 28, vet=True)
kv("Een fietsslot heeft vier ringen", "fietsslot-4-ringen")

p = prent("ijshoorn-10-smaken", "Een ijssalon met tien bakken ijs en een hoorntje met twee lege bollen (1 en 2)")
kl = ("#f6d7e0", "#7a5230", "#fff3c4", "#c8e6a0", "#f4b183", "#e57373", "#d1c4e9", "#ffe082", "#a5d6a7", "#ffffff")
for i in range(10):
    x, y = 60 + (i % 5) * 100, 60 + (i // 5) * 110
    p.rect(x, y, 86, 80, kl[i], DONKER, 6, 3)
    p.tekst(x + 43, y + 50, str(i + 1), 26, vet=True)
p.tekst(270, 290, "10 smaken", 30, vet=True)
p.veelhoek([(640, 470), (590, 330), (690, 330)], ZAND, BRUIN, 4)
for i, y in enumerate((290, 210)):
    p.cirkel(640, y, 48, "#ffffff", DONKER, 4, 'stroke-dasharray="10 8"')
    p.tekst(640, y + 12, str(i + 1), 32, vet=True, kleur=GRIJS)
vraag(p, 740, 240, 56)
kv("Een ijssalon heeft tien smaken", "ijshoorn-10-smaken")

p = prent("routes-park-school", "Drie wegen van thuis naar het park, en vier wegen van het park naar school")
for x, t in ((90, "thuis"), (400, "park"), (710, "school")):
    p.cirkel(x, 250, 52, LICHTGROEN if t == "park" else "#ffe9a8", DONKER, 4)
    p.tekst(x, 258, t, 24, vet=True)
for dy in (-90, 0, 90):
    p.pad(f"M142,250 Q271,{250 + dy * 2} 348,250", "none", ORANJE, 5)
for dy in (-120, -40, 40, 120):
    p.pad(f"M452,250 Q555,{250 + dy * 1.6} 658,250", "none", BLAUW, 5)
p.tekst(245, 470, "3 wegen", 28, vet=True, kleur=ORANJE)
p.tekst(555, 470, "4 wegen", 28, vet=True, kleur=BLAUW)
vraag(p, 400, 90, 56)
kv("Een fietspad loopt via drie wegen", "routes-park-school")

p = prent("twee-dobbelstenen-zes", "Twee dobbelstenen, een rode en een blauwe, met de vraag naar minstens één zes")
p.rect(150, 160, 160, 160, "#f4c7c3", ROOD, 22, 5)
p.rect(490, 160, 160, 160, LICHTBLAUW, BLAUW, 22, 5)
for x in (150, 490):
    for a, b in ((1, 1), (3, 1), (1, 2), (3, 2), (1, 3), (3, 3)):
        p.cirkel(x + a * 40, 160 + b * 40, 13, DONKER, DONKER, 1)
p.tekst(400, 420, "minstens één zes", 32, vet=True)
vraag(p, 400, 250, 64)
kv("Je gooit twee dobbelstenen. Hoeveel worpen geven minstens", "twee-dobbelstenen-zes")

# --- combinaties ---------------------------------------------------------------
p = prent("toernooi-10-ploegen", "Tien ploegen in een kring, elke ploeg speelt één keer tegen elke andere")
import math
pts = [(400 + 190 * math.cos(math.radians(-90 + 36 * i)), 250 + 190 * math.sin(math.radians(-90 + 36 * i))) for i in range(10)]
for (x1, y1), (x2, y2) in ((pts[0], pts[3]), (pts[0], pts[6]), (pts[0], pts[1])):
    p.lijn(x1, y1, x2, y2, GRIJS, 3, True)
kl = (ROOD, BLAUW, GROEN, ORANJE, PAARS, "#2a9d8f", "#e76f51", "#264653", "#c9a227", "#8d6e63")
for i, (x, y) in enumerate(pts):
    p.pad(f"M{x-28},{y-30} L{x+28},{y-30} L{x+28},{y+2} Q{x+28},{y+26} {x},{y+36} Q{x-28},{y+26} {x-28},{y+2} Z", kl[i], DONKER, 3)
    p.tekst(x, y + 9, str(i + 1), 24, vet=True, kleur="#ffffff")
vraag(p, 400, 268, 60)
kv("In een toernooi met tien ploegen", "toernooi-10-ploegen")

p = prent("bord-wissen-20", "Een klas van twintig leerlingen; twee van hen worden gekozen om het bord te wissen")
p.rect(200, 30, 400, 150, "#2f4a3a", BRUIN, 6, 8)
p.tekst(400, 115, "2 van de 20", 40, vet=True, kleur="#ffffff")
for i in range(20):
    x, y = 110 + (i % 10) * 64, 300 + (i // 10) * 110
    mens(p, x, y, 1.4, ORANJE if i in (3, 14) else GRIJS)
p.rect(600, 160, 40, 20, ZAND, BRUIN, 4, 2)
vraag(p, 720, 110, 60)
kv("In een klas van twintig leerlingen kiest de leraar twee", "bord-wissen-20")

# --- binomiaal en verwachting --------------------------------------------------
p = prent("lopende-band-20-stukken", "Een machine maakt stukken op een lopende band; twintig stukken worden nagekeken")
p.rect(30, 120, 170, 210, LICHTGRIJS, DONKER, 8, 4)
p.tekst(115, 210, "machine", 26, vet=True)
p.tekst(115, 250, "5 % fout", 26, vet=True, kleur=ROOD)
p.rect(200, 300, 570, 30, GRIJS, DONKER, 14, 3)
for x in range(225, 770, 60):
    p.cirkel(x, 315, 9, "#ffffff", DONKER, 2)
for i in range(9):
    p.rect(215 + i * 60, 252, 40, 46, ZAND, BRUIN, 4, 3)
p.tekst(490, 400, "steekproef: 20 stukken", 30, vet=True)
p.tekst(490, 450, "aantal afgekeurde stukken:", 26)
vraag(p, 700, 455, 40)
kv("Een machine maakt \\(5\\) procent afgekeurde stukken", "lopende-band-20-stukken")

p = prent("penalty-80", "Een penaltyschutter voor een doel met een bal; hij scoort in 80 procent van de gevallen en neemt 15 penalty's")
p.rect(0, 380, 800, 120, LICHTGROEN, "none", 0, 0)
p.rect(380, 120, 380, 260, "none", DONKER, 0, 8)
for x in range(400, 760, 30):
    p.lijn(x, 125, x, 378, LICHTGRIJS, 2)
for y in range(150, 378, 30):
    p.lijn(384, y, 756, y, LICHTGRIJS, 2)
mens(p, 160, 420, 2.4)
p.cirkel(230, 410, 18, "#ffffff", DONKER, 3)
p.tekst(150, 80, "raakt 80 %", 30, vet=True)
p.tekst(150, 120, "15 penalty's", 30, vet=True)
p.tekst(570, 460, "doelpunten:", 28, vet=True)
vraag(p, 700, 465, 44)
kv("Een penaltyschutter raakt in \\(80\\) procent", "penalty-80")

# --- normale verdeling ---------------------------------------------------------
p = prent("histogram-twee-toppen", "Een histogram van examenscores met twee duidelijke toppen")
p.pijl(80, 430, 760, 430, DONKER, 4)
p.pijl(80, 430, 80, 40, DONKER, 4)
hs = (30, 70, 150, 230, 180, 90, 60, 100, 190, 250, 170, 80, 30)
for i, h in enumerate(hs):
    p.rect(100 + i * 50, 430 - h * 1.4, 48, h * 1.4, LICHTBLAUW, BLAUW, 0, 2)
p.tekst(740, 470, "examenscore", 24, "end")
p.tekst(95, 30, "aantal", 24, "start")
kv("Een histogram van de examenscores heeft twee", "histogram-twee-toppen")

# --- hypothesetoetsen -----------------------------------------------------------
p = prent("pak-500-gram", "Een pak met het opschrift 500 g op een weegschaal; een controleur twijfelt")
p.rect(230, 380, 340, 40, LICHTGRIJS, DONKER, 8, 4)
p.rect(300, 420, 200, 50, GRIJS, DONKER, 6, 3)
p.rect(345, 432, 110, 28, "#d9f2d0", DONKER, 4, 2)
p.tekst(400, 455, "? ? ?", 22, vet=True)
p.rect(300, 150, 200, 230, "#f6e3b4", BRUIN, 6, 4)
p.tekst(400, 250, "MEEL", 34, vet=True, kleur=BRUIN)
p.tekst(400, 310, "500 g", 40, vet=True, kleur=ROOD)
mens(p, 660, 400, 2.4)
p.tekst(660, 160, "te licht?", 30, vet=True)
kv("Een fabrikant beweert dat zijn pakken gemiddeld vijfhonderd gram", "pak-500-gram")

p = prent("rookmelder-brand", "Een rookmelder aan het plafond blijft stil terwijl er rook en vlammen in de kamer zijn")
p.rect(0, 0, 800, 30, LICHTGRIJS, "none", 0, 0)
p.rect(340, 30, 120, 30, "#ffffff", DONKER, 10, 3)
p.cirkel(400, 45, 6, GRIJS, DONKER, 1)
p.tekst(520, 60, "stil", 30, vet=True, kleur=GRIJS)
for x, y, r in ((300, 220, 50), (380, 190, 60), (470, 210, 55), (420, 260, 50)):
    p.cirkel(x, y, r, "#bdbdbd", "none", 0, 'opacity="0.7"')
p.pad("M330,450 Q300,370 360,330 Q350,380 390,390 Q380,320 430,290 Q440,360 470,370 Q500,330 490,300 Q540,370 500,450 Z", "#f4a261", ROOD, 4)
p.rect(260, 450, 280, 20, BRUIN, BRUIN, 4, 1)
kv("Een rookmelder gaat niet af", "rookmelder-brand")

# --- spreiding en correlatie ---------------------------------------------------
p = prent("voeten-lezen", "Kinderen van verschillende grootte met een boek; grote voeten en kleine voeten naast elkaar")
for i, k in enumerate((1.6, 2.2, 2.9)):
    x = 160 + i * 240
    mens(p, x, 330, k)
    p.rect(x + 12 * k, 330 - 34 * k, 22 * k, 16 * k, BLAUW, DONKER, 2, 2)
    p.ellips(x, 400, 18 + i * 12, 10 + i * 4, ZAND, BRUIN, 3)
p.tekst(400, 470, "voetlengte  en  leesscore", 28, vet=True)
kv("Een onderzoek vindt dat kinderen met grotere voeten", "voeten-lezen")

p = prent("remafstand-auto", "Een auto remt; de snelheid en de remafstand tot hij stilstaat worden gemeten")
p.rect(0, 360, 800, 100, "#9e9e9e", "none", 0, 0)
for x in range(20, 800, 120):
    p.rect(x, 405, 60, 8, "#ffffff", "none", 0, 0)
p.rect(60, 270, 190, 70, ROOD, DONKER, 18, 3)
p.pad("M100,270 L130,225 L210,225 L235,270 Z", "#f4c7c3", DONKER, 3)
p.cirkel(105, 345, 22, DONKER, DONKER, 1)
p.cirkel(210, 345, 22, DONKER, DONKER, 1)
p.pijl(260, 440, 720, 440, BLAUW, 5)
p.pijl(720, 440, 260, 440, BLAUW, 5)
p.tekst(490, 490, "remafstand", 28, vet=True, kleur=BLAUW)
p.tekst(150, 200, "snelheid", 28, vet=True)
p.lijn(720, 300, 720, 450, DONKER, 4)
vraag(p, 490, 330, 56)
kv("Je meet bij vijftig auto's de snelheid en de remafstand", "remafstand-auto")
