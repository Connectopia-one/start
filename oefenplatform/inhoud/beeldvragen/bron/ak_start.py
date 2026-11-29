"""Beelden bij gewone vragen van aardrijkskunde 🌱 Start (5de en 6de leerjaar).

Zelf getekend. start/aardrijkskunde.json heeft geen bouwscript dat het hele
bestand opnieuw maakt; zet_beelden.py hangt de beelden er rechtstreeks aan.
KOPPELING: (hoofdstuktitel, vraagnummer vanaf 0, beeldnaam[, importbestand]).
"""
import math
from teken import Prent, DONKER, GROEN, BLAUW, LICHTBLAUW, ROOD, GEEL, GRIJS, LICHTGRIJS

MAP = "aardrijkskunde-start"
ZESDE = "start/aardrijkskunde-extra-6de.json"
PRENTEN = []


def prent(naam, wat):
    p = Prent(naam, wat)
    PRENTEN.append(p)
    return p


p = prent("windroos", "Een windroos met enkel N, O, Z en W, en een vraagteken tussen het noorden en het oosten")
cx, cy = 400, 260
for a, lang in ((0, 190), (90, 190), (180, 190), (270, 190), (45, 110), (135, 110), (225, 110), (315, 110)):
    r = math.radians(a - 90)
    l, b = math.radians(a - 90 - 90), math.radians(a - 90 + 90)
    br = 24 if lang > 150 else 16
    tip = (cx + lang * math.cos(r), cy + lang * math.sin(r))
    p.veelhoek([tip, (cx + br * math.cos(l), cy + br * math.sin(l)), (cx, cy)], DONKER if lang > 150 else GRIJS, DONKER, 2)
    p.veelhoek([tip, (cx + br * math.cos(b), cy + br * math.sin(b)), (cx, cy)], "#ffffff", DONKER, 2)
for t, x, y in (("N", 400, 50), ("O", 625, 272), ("Z", 400, 495), ("W", 175, 272)):
    p.tekst(x, y, t, 40, vet=True, kleur=ROOD if t == "N" else DONKER)
p.tekst(510, 150, "?", 52, vet=True, kleur=ROOD)


def maan(p, cx, cy, r, fase):
    """fase: "nieuw", "eerste" (rechterhelft verlicht), "vol", "laatste" (linkerhelft verlicht)."""
    licht = "#f6e7a6"
    p.cirkel(cx, cy, r, licht if fase == "vol" else "#3a3a4a", DONKER, 2)
    if fase == "eerste":
        p.pad(f"M{cx},{cy - r} A{r},{r} 0 0 1 {cx},{cy + r} Z", licht, "none", 0)
    elif fase == "laatste":
        p.pad(f"M{cx},{cy - r} A{r},{r} 0 0 0 {cx},{cy + r} Z", licht, "none", 0)
    p.cirkel(cx, cy, r, "none", "#cfcfcf", 2)


p = prent("maanfasen", "De maan in vier verschillende vormen, naast elkaar boven een donkere lucht")
p.rect(0, 0, 800, 500, "#1d2333", "#1d2333", 0, 0)
for i, f in enumerate(("nieuw", "eerste", "vol", "laatste")):
    maan(p, 115 + i * 190, 230, 75, f)
for i, t in enumerate(("1", "2", "3", "4")):
    p.tekst(115 + i * 190, 370, t, 34, kleur="#ffffff", vet=True)


# Eigen beelden van Connectopia, gemaakt met AI (Kim, 29/11); originelen in de projectmap
# beelden-gewone-hoofdstukken/eigen-beelden/start, bron in ../fotobronnen-aardrijkskunde-start.json.
FOTOS = {
    "foto-kompas-hand": "Een kompas in een hand boven een groen heuvellandschap (de windrichtingen op de wijzerplaat weggehaald)",
    "foto-hoge-venen": "Een heidelandschap met venen, mist en een houten vlonderpad",
    "foto-eb-vloed": "Hetzelfde stukje strand twee keer: links bij vloed, rechts bij eb",
    "foto-everest": "De Mount Everest, een besneeuwde bergtop (Commons)",
    "foto-woestijn-kameel": "Getekende kameel in een zandwoestijn met duinen (eigen beeld)",
    "foto-mijntoren": "Twee schachtbokken van de vroegere mijn in Genk (Commons)",
}

KOPPELING = [
    ("Kaartlezen en oriëntatie", 12, "windroos"),
    ("Nog meer voor het 6de leerjaar", 24, "maanfasen", ZESDE),
    ("Kaartlezen en oriëntatie", 0, "foto-kompas-hand"),
    ("België", 7, "foto-hoge-venen"),
    ("Nog meer voor het 6de leerjaar", 28, "foto-eb-vloed", ZESDE),
    ("Europa en de wereld", 4, "foto-everest"),
    ("Europa en de wereld", 16, "foto-woestijn-kameel"),
    ("Nog meer voor het 6de leerjaar", 7, "foto-mijntoren", ZESDE),
]
