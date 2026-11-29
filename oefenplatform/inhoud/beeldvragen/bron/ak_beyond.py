"""Beelden bij gewone vragen van aardrijkskunde 🌌 Beyond doorstroom.

Zelf getekend. Het beeld toont de situatie uit de vraag; de uitkomst staat
er nooit op (een vraagteken staat waar het antwoord zou komen).
KOPPELING: (hoofdstuktitel, vraagnummer vanaf 0, beeldnaam).
"""
import json
import math
from pathlib import Path
from teken import (Prent, mens, boom, DONKER, GROEN, LICHTGROEN, BLAUW, LICHTBLAUW,
                   ORANJE, ROOD, GEEL, GRIJS, LICHTGRIJS, BRUIN, ZAND, PAARS)

MAP = "aardrijkskunde-beyond"
BEST = "beyond/aardrijkskunde.json"
PRENTEN = []
KOPPELING = []
_HOOFD = json.loads((Path(__file__).resolve().parents[2] / BEST).read_text(encoding="utf-8"))["hoofdstukken"]
NACHT = "#1f2a44"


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


def vraag(p, x, y, g=48, kl=ROOD):
    p.tekst(x, y, "?", g, "middle", kl, True)


def ster(p, x, y, r=6, kl="#ffffff"):
    p.veelhoek([(x + r * math.cos(math.radians(a)) * (1 if i % 2 == 0 else 0.4),
                 y + r * math.sin(math.radians(a)) * (1 if i % 2 == 0 else 0.4))
                for i, a in enumerate(range(-90, 270, 36))], kl, kl, 1)


# --- situeren en heelal ----------------------------------------------------------
p = prent("poolster-oslo", "Iemand in Oslo (60° NB) kijkt 's nachts naar de poolster; de hoek boven de horizon is een vraagteken")
p.rect(0, 0, 800, 500, NACHT, "none", 0, 0)
for x, y in ((80, 60), (200, 120), (650, 70), (720, 200), (300, 40), (520, 150), (130, 220)):
    ster(p, x, y, 4)
p.rect(0, 400, 800, 100, "#2f3a2a", "none", 0, 0)
mens(p, 200, 400, 2.2, "#d9dde3")
ster(p, 500, 40, 14, GEEL)
p.tekst(530, 50, "poolster", 24, "start", GEEL, True)
p.lijn(220, 300, 495, 45, GEEL, 2, True)
p.lijn(220, 300, 700, 300, "#d9dde3", 2, True)
p.pad("M330,300 A110,110 0 0 0 298,222", "none", ROOD, 4)
vraag(p, 370, 270, 40)
p.tekst(60, 470, "Oslo, 60° NB", 26, "start", "#ffffff", True)
k("Situeren, kaarten en observatie", 2, 5, "poolster-oslo")

p = prent("planeet-verschuift", "Een sterrenhemel op drie avonden: één helder puntje schuift telkens een stukje op tussen de sterren")
p.rect(0, 0, 800, 500, NACHT, "none", 0, 0)
for x, y in ((90, 80), (180, 300), (300, 140), (420, 380), (540, 90), (650, 260), (720, 420), (360, 250), (250, 440), (600, 180)):
    ster(p, x, y, 5)
for i, (x, y) in enumerate(((260, 230), (380, 210), (500, 195))):
    p.cirkel(x, y, 12, "#ffe9a8" if i == 2 else "#8a7f5a", "none", 0)
    p.tekst(x, y + 40, f"avond {i + 1}", 20, kleur="#d9dde3", vet=True)
k("Situeren, kaarten en observatie", 2, 15, "planeet-verschuift")

p = prent("zonlicht-8-minuten", "De zon en de aarde met een lichtstraal ertussen: 8 minuten onderweg")
p.rect(0, 0, 800, 500, NACHT, "none", 0, 0)
p.cirkel(100, 250, 130, GEEL, ORANJE, 4)
p.cirkel(700, 250, 30, "#4f8fd6", "#ffffff", 2)
p.pijl(240, 250, 660, 250, GEEL, 5)
p.tekst(450, 220, "8 minuten", 30, vet=True, kleur="#ffffff")
k("Het heelal: ontstaan en afstanden", 2, 2, "zonlicht-8-minuten")

p = prent("sonde-5-lichtuur", "De aarde stuurt een bericht naar een ruimtesonde op 5 lichtuur; het antwoord komt terug")
p.rect(0, 0, 800, 500, NACHT, "none", 0, 0)
p.cirkel(110, 250, 55, "#4f8fd6", "#ffffff", 2)
p.rect(640, 225, 70, 50, "#c9ccd1", "#ffffff", 4, 2)
p.rect(600, 240, 40, 20, "#6c8ed6", "#ffffff", 0, 2)
p.rect(710, 240, 40, 20, "#6c8ed6", "#ffffff", 0, 2)
p.pijl(180, 210, 620, 210, GEEL, 4)
p.pijl(620, 300, 180, 300, LICHTGROEN, 4, stippel=True)
p.tekst(400, 190, "5 lichtuur", 28, vet=True, kleur="#ffffff")
vraag(p, 400, 360, 44, "#ff8a7a")
k("Het heelal: ontstaan en afstanden", 2, 19, "sonde-5-lichtuur")

# --- bewegingen van de aarde ------------------------------------------------------------
p = prent("zonnetijd-45-ol", "Een wereldbol met de meridianen van Brussel (12 uur) en 45° oosterlengte (vraagteken)")
p.cirkel(400, 270, 200, LICHTBLAUW, DONKER, 4)
for d in (-60, -30, 0, 30, 60):
    rx = abs(200 * math.sin(math.radians(d)))
    if d == 0:
        p.lijn(400, 70, 400, 470, DONKER, 2)
    else:
        p.pad(f"M400,70 A{rx:.0f},200 0 0 {1 if d > 0 else 0} 400,470", "none", GRIJS, 2)
p.pad("M400,70 A141,200 0 0 1 400,470", "none", ROOD, 5)
p.lijn(400, 70, 400, 470, BLAUW, 5)
p.tekst(390, 40, "Brussel", 24, "end", BLAUW, True)
p.tekst(560, 40, "45° OL", 24, "start", ROOD, True)
for x, t, kl in ((150, "12:00", BLAUW), (680, "?", ROOD)):
    p.cirkel(x, 440, 44, "#ffffff", kl, 4)
    p.tekst(x, 450, t, 24 if t != "?" else 40, vet=True, kleur=kl)
k("De bewegingen van de aarde", 1, 8, "zonnetijd-45-ol")

p = prent("datumgrens-tokio-hawai", "Een vliegtuig vliegt van Tokio naar Hawaï over de datumgrens, van west naar oost")
p.rect(0, 0, 800, 500, LICHTBLAUW, "none", 0, 0)
p.ellips(110, 200, 60, 90, LICHTGROEN, GROEN, 3)
p.cirkel(130, 190, 8, ROOD, DONKER, 2)
p.tekst(130, 160, "Tokio", 24, vet=True)
for x, y in ((650, 330), (680, 350), (710, 375)):
    p.ellips(x, y, 16, 10, LICHTGROEN, GROEN, 2)
p.tekst(680, 420, "Hawaï", 24, vet=True)
p.pad("M400,20 L400,160 L380,200 L380,320 L410,360 L410,490", "none", ROOD, 4)
p.svg('<path d="M400,20 L400,160 L380,200 L380,320 L410,360 L410,490" fill="none" stroke="#ffffff" stroke-width="4" stroke-dasharray="12 10"/>')
p.tekst(420, 60, "datumgrens", 22, "start", ROOD, True)
p.pijl(180, 220, 640, 320, DONKER, 3, stippel=True)
p.veelhoek([(420, 270), (470, 280), (420, 290)], DONKER)
vraag(p, 560, 200)
k("De bewegingen van de aarde", 1, 13, "datumgrens-tokio-hawai")

p = prent("zon-21-maart-51nb", "Iemand op 51° NB kijkt op 21 maart 's middags naar de zon; de hoogte van de zon is een vraagteken")
p.rect(0, 0, 800, 380, "#e8f3fb", "none", 0, 0)
p.rect(0, 380, 800, 120, "#9cc5a1", "none", 0, 0)
mens(p, 200, 380, 2.2)
p.cirkel(560, 170, 40, GEEL, ORANJE, 3)
p.lijn(215, 330, 560, 170, ORANJE, 2, True)
p.lijn(215, 330, 720, 330, GRIJS, 2, True)
p.pad("M335,330 A120,120 0 0 0 324,280", "none", ROOD, 4)
vraag(p, 390, 315, 40)
p.tekst(30, 460, "51° NB · 21 maart · 12 uur zonnetijd", 24, "start", DONKER, True)
p.tekst(740, 350, "Z", 26, vet=True)
k("De bewegingen van de aarde", 2, 10, "zon-21-maart-51nb")

p = prent("maan-wordt-kleiner", "Drie avonden na elkaar: een halve maan die elke avond kleiner wordt")
p.rect(0, 0, 800, 500, NACHT, "none", 0, 0)
for i, (x, d) in enumerate(((180, 0), (400, 30), (620, 55))):
    p.cirkel(x, 230, 70, "#3a4560", "none", 0)
    p.svg(f'<path d="M{x},160 A70,70 0 0 0 {x},300 A{d},70 0 0 {1 if d else 1} {x},160 Z" fill="#f3f0d0"/>')
    p.tekst(x, 370, f"avond {i + 1}", 24, vet=True, kleur="#d9dde3")
k("De maan, getijden en verduisteringen", 1, 15, "maan-wordt-kleiner")

# --- weer en klimaat ---------------------------------------------------------------
p = prent("isobaren-dicht", "Een weerkaartje met isobaren die heel dicht bij elkaar liggen rond een L")
p.rect(0, 0, 800, 500, "#f7f7f2", "none", 0, 0)
for i, r in enumerate(range(40, 260, 28)):
    p.ellips(300, 250, r * 1.3, r, "none", DONKER, 2)
p.tekst(300, 264, "L", 40, vet=True, kleur=ROOD)
for i, t in enumerate(("960", "968", "976")):
    p.tekst(300 + (68 + i * 36) * 1.3, 250, t, 16, "start", GRIJS, True)
k("Luchtdruk en winden", 1, 7, "isobaren-dicht")

p = prent("klimatogram-warm-nat", "Een klimatogram: twaalf maanden boven 25 °C en elke maand meer dan 150 mm neerslag")
x0, y0 = 120, 440
p.lijn(x0, y0, x0 + 560, y0, DONKER, 3)
p.lijn(x0, y0, x0, 60, DONKER, 3)
p.lijn(x0 + 560, y0, x0 + 560, 60, DONKER, 3)
regen = (260, 250, 280, 270, 220, 190, 170, 180, 200, 230, 250, 270)
for i, r in enumerate(regen):
    p.rect(x0 + 6 + i * 46, y0 - r * 1.2, 36, r * 1.2, LICHTBLAUW, BLAUW, 0, 2)
pts = " ".join(f"{x0 + 24 + i * 46},{y0 - t * 9:.0f}" for i, t in enumerate((27, 27, 28, 28, 27, 27, 26, 26, 27, 27, 27, 27)))
p.svg(f'<polyline points="{pts}" fill="none" stroke="{ROOD}" stroke-width="5"/>')
for i, m in enumerate("JFMAMJJASOND"):
    p.tekst(x0 + 24 + i * 46, y0 + 30, m, 20, vet=True)
p.tekst(x0 - 10, 45, "°C", 22, "end", ROOD, True)
p.tekst(x0 + 570, 45, "mm", 22, "start", BLAUW, True)
for t in (10, 20, 30):
    p.tekst(x0 - 10, y0 - t * 9 + 7, str(t), 18, "end", ROOD)
for r in (100, 200, 300):
    p.tekst(x0 + 570, y0 - r * 1.2 + 7, str(r), 18, "start", BLAUW)
k("Klimaatgebieden, biomen en zeestromen", 1, 17, "klimatogram-warm-nat")

p = prent("magmagang-aardlagen", "Een doorsnede met horizontale aardlagen en een gang van gestold magma die er schuin dwars doorheen snijdt")
for i, kl in enumerate(("#e9d7a8", "#d8c08a", "#c9a874", "#e0cfa0", "#b98f5f")):
    p.rect(60, 60 + i * 80, 680, 80, kl, DONKER, 0, 2)
p.veelhoek([(300, 460), (360, 460), (520, 60), (460, 60)], "#7a4b3a")
for i, t in enumerate("ABCDE"):
    p.tekst(90, 108 + i * 80, t, 26, vet=True)
p.tekst(560, 50, "magma", 22, "start", "#7a4b3a", True)
k("Gesteenten, mineralen en datering", 2, 2, "magmagang-aardlagen")
