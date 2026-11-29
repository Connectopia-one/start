"""Beelden bij gewone vragen van chemie 🌌 Beyond doorstroom.

Zelf getekend. Het beeld toont de opstelling of de situatie uit de vraag;
de uitkomst staat er nooit op.
KOPPELING: (hoofdstuktitel, vraagnummer vanaf 0, beeldnaam).
"""
import json
from pathlib import Path
from teken import (Prent, mens, DONKER, GROEN, LICHTGROEN, BLAUW, LICHTBLAUW,
                   ORANJE, ROOD, GEEL, GRIJS, LICHTGRIJS, BRUIN, ZAND, PAARS, molecuul)

MAP = "chemie-beyond"
BEST = "beyond/chemie.json"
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


def beker(p, x, y, b=170, h=200, vul=LICHTBLAUW, niveau=0.6):
    p.rect(x + 3, y - h * niveau, b - 6, h * niveau - 3, vul, "none", 0, 0)
    p.pad(f"M{x},{y - h} L{x},{y} L{x + b},{y} L{x + b},{y - h}", "none", DONKER, 4)


def maatkolf(p, x, y, vul=LICHTBLAUW, t=""):
    """Maatkolf met de bodem op (x, y), x = midden."""
    p.pad(f"M{x - 18},{y - 300} L{x - 18},{y - 170} Q{x - 110},{y - 140} {x - 110},{y - 70} Q{x - 110},{y} {x},{y} "
          f"Q{x + 110},{y} {x + 110},{y - 70} Q{x + 110},{y - 140} {x + 18},{y - 170} L{x + 18},{y - 300}", vul, DONKER, 4)
    p.lijn(x - 26, y - 240, x + 26, y - 240, DONKER, 3)
    if t:
        p.rect(x - 60, y - 105, 120, 50, "#ffffff", DONKER, 6, 2)
        p.tekst(x, y - 70, t, 24, vet=True)


def weegschaal(p, x, y, t):
    p.rect(x - 140, y, 280, 60, LICHTGRIJS, DONKER, 10, 3)
    p.rect(x - 110, y - 12, 220, 14, GRIJS, DONKER, 3, 2)
    p.rect(x - 55, y + 14, 110, 34, "#dfe9d0", DONKER, 4, 2)
    p.tekst(x, y + 41, t, 24, vet=True)


H = lambda x, y: (x, y, "H", "#ffffff", 16)  # noqa: E731
O = lambda x, y: (x, y, "O", "#e45b4f", 22)  # noqa: E731
N = lambda x, y: (x, y, "N", "#6c8ed6", 22)  # noqa: E731


def atoomletters(p, atomen):
    for x, y, t, kl, r in atomen:
        p.tekst(x, y + 7, t, 18, vet=True, kleur=DONKER if kl == "#ffffff" else "#ffffff")


def h2(p, x, y):
    a = [H(x - 14, y), H(x + 14, y)]
    molecuul(p, a, [(0, 1, 1)])
    atoomletters(p, a)


def o2(p, x, y):
    a = [O(x - 20, y), O(x + 20, y)]
    molecuul(p, a, [(0, 1, 2)])
    atoomletters(p, a)


def n2(p, x, y):
    a = [N(x - 20, y), N(x + 20, y)]
    molecuul(p, a, [(0, 1, 3)])
    atoomletters(p, a)


# --- mol en concentratie -------------------------------------------------------
p = prent("water-36-gram", "Een beker water op een weegschaal die 36 gram aangeeft")
beker(p, 315, 330, 170, 200, LICHTBLAUW, 0.55)
weegschaal(p, 400, 335, "36 g")
p.tekst(400, 80, "water", 28, vet=True, kleur=BLAUW)
k("Chemisch rekenen", 1, 2, "water-36-gram")

p = prent("maatkolf-2-liter", "Een maatkolf van 2 liter met een etiket: 0,5 mol opgeloste stof")
maatkolf(p, 400, 460, LICHTBLAUW, "0,5 mol")
p.tekst(560, 140, "2 L", 34, vet=True)
k("Chemisch rekenen", 2, 0, "maatkolf-2-liter")

p = prent("verdunnen-10-100", "Een pipet van 10 mL met een oplossing van 2 mol/L boven een maatkolf van 100 mL")
maatkolf(p, 520, 470, "#e8f3fb", "100 mL")
p.rect(225, 40, 18, 300, "#ffffff", DONKER, 6, 3)
p.ellips(234, 200, 26, 44, "#c9dcf2", DONKER, 3)
p.rect(228, 160, 12, 140, "#9ec1e6", "none", 0, 0)
p.pad("M234,340 L234,380", "none", DONKER, 3)
p.tekst(150, 205, "10 mL", 26, "end", vet=True)
p.tekst(150, 245, "2 mol/L", 26, "end", vet=True, kleur=BLAUW)
p.pijl(260, 380, 400, 200, GRIJS, 3, stippel=True)
k("Chemisch rekenen", 2, 5, "verdunnen-10-100")

p = prent("wijn-12-procent", "Een wijnfles met een etiket waarop 12 % vol staat, en een glas")
p.pad("M330,450 L330,230 Q330,180 375,160 L375,60 L425,60 L425,160 Q470,180 470,230 L470,450 Z", "#5a2340", DONKER, 4)
p.rect(345, 280, 110, 110, "#f6efe0", DONKER, 6, 3)
p.tekst(400, 340, "12 %", 30, vet=True)
p.tekst(400, 374, "vol", 22, vet=True, kleur=GRIJS)
p.pad("M560,250 Q560,330 610,340 L610,430 M570,440 L650,440 M610,340 Q660,330 660,250 Z", "#f6dfe8", DONKER, 4)
p.pad("M562,290 Q570,330 610,336 Q650,330 658,290 Z", "#7a2c52", "none", 0)
k("Chemisch rekenen", 2, 9, "wijn-12-procent")

# --- stoichiometrie --------------------------------------------------------------
p = prent("n2-3h2-reactie", "Deeltjesmodel: één N₂-molecule en drie H₂-moleculen links van een pijl, rechts een vraagteken")
n2(p, 120, 250)
p.tekst(200, 262, "+", 40, vet=True)
for i, y in enumerate((170, 250, 330)):
    h2(p, 290, y)
p.pijl(370, 250, 470, 250, DONKER, 5)
p.rect(500, 130, 240, 240, "#f7f7f2", GRIJS, 16, 3)
vraag(p, 620, 270, 70)
k("Stoichiometrie, overmaat en de algemene gaswet", 1, 3, "n2-3h2-reactie")

p = prent("h2-o2-deeltjes", "Een bak met twee H₂-moleculen en twee O₂-moleculen die gaan reageren")
p.rect(150, 70, 500, 360, "#f7f7f2", DONKER, 20, 4)
for x, y in ((250, 160), (470, 330)):
    h2(p, x, y)
for x, y in ((520, 170), (280, 320)):
    o2(p, x, y)
p.tekst(400, 470, "2 mol H₂  en  2 mol O₂", 28, vet=True)
k("Stoichiometrie, overmaat en de algemene gaswet", 2, 1, "h2-o2-deeltjes")

p = prent("kalksteen-ballon", "Kalksteen wordt verhit in een proefbuis; het gas vult een ballon met een vraagteken bij het volume")
p.rect(250, 150, 60, 230, "#ffffff", DONKER, 0, 4)
p.ellips(280, 380, 30, 14, "#ffffff", DONKER, 4)
for x, y in ((268, 360), (292, 352), (280, 340)):
    p.cirkel(x, y, 12, "#e6e2d6", DONKER, 2)
p.pad("M260,420 L300,420 L310,470 L250,470 Z", "#9aa6b0", DONKER, 3)
p.pad("M280,410 q-14,-18 0,-34 q14,-16 0,-30", "#f5a623", ORANJE, 3)
p.pad("M310,165 Q420,120 470,180", "none", DONKER, 6)
p.ellips(540, 170, 85, 100, "#d7e7c4", GROEN, 4)
p.tekst(540, 185, "CO₂", 32, vet=True, kleur=GROEN)
vraag(p, 660, 110)
p.tekst(280, 120, "1 mol CaCO₃", 26, vet=True)
k("Stoichiometrie, overmaat en de algemene gaswet", 2, 9, "kalksteen-ballon")

# --- evenwicht ---------------------------------------------------------------------
p = prent("spuit-gas-indrukken", "Een afgesloten spuit met een gasmengsel; de zuiger wordt ingeduwd zodat het volume kleiner wordt")
p.rect(150, 190, 420, 120, "#f4f7f9", DONKER, 10, 4)
p.rect(380, 196, 24, 108, GRIJS, DONKER, 4, 3)
p.rect(404, 236, 330, 28, LICHTGRIJS, DONKER, 4, 3)
p.rect(730, 200, 24, 100, GRIJS, DONKER, 4, 3)
p.rect(120, 230, 30, 40, DONKER, DONKER, 4, 1)
for x, y in ((190, 225), (250, 280), (300, 220), (345, 270), (210, 265), (320, 245)):
    p.cirkel(x, y, 9, "#c98b5a", DONKER, 2)
p.pijl(760, 140, 460, 140, ROOD, 6)
k("Chemisch evenwicht en de wet van Le Chatelier", 2, 3, "spuit-gas-indrukken")

p = prent("evenwicht-koud-warm", "Twee proefbuizen met hetzelfde gekleurde evenwicht: in koud water donker, in heet water lichter")
for x, kl, bad, t in ((230, "#7a3b1a", "#cfe3f5", "koud"), (570, "#d8a37a", "#f6c7a8", "heet")):
    beker(p, x - 120, 450, 240, 250, bad, 0.7)
    p.rect(x - 22, 120, 44, 250, "#ffffff", DONKER, 0, 3)
    p.ellips(x, 370, 22, 12, kl, DONKER, 3)
    p.rect(x - 19, 230, 38, 140, kl, "none", 0, 0)
    p.tekst(x, 485, t, 26, vet=True)
k("Chemisch evenwicht en de wet van Le Chatelier", 2, 16, "evenwicht-koud-warm")

# --- zuren en basen ------------------------------------------------------------------
p = prent("regenwater-ph", "Regen valt in een bekertje; een pH-meter in het water toont 6,5")
for x in range(90, 760, 70):
    for y in (50, 130):
        p.lijn(x + (y // 3) % 30, y, x - 12 + (y // 3) % 30, y + 34, BLAUW, 3)
beker(p, 270, 450, 220, 200, LICHTBLAUW, 0.5)
p.rect(520, 220, 160, 110, "#2f4a22", DONKER, 10, 3)
p.rect(540, 240, 120, 50, "#e9f2df", DONKER, 4, 2)
p.tekst(600, 278, "pH 6,5", 26, vet=True)
p.lijn(540, 330, 400, 400, DONKER, 4)
k("pH, pOH en rekenen met zuren en basen", 1, 17, "regenwater-ph")

p = prent("titratie-20-ml", "Titratie: een buret met base van 0,1 mol/L boven een erlenmeyer met 20 mL zuur")
p.lijn(200, 40, 200, 460, GRIJS, 6)
p.lijn(130, 460, 330, 460, GRIJS, 8)
p.lijn(200, 120, 360, 120, GRIJS, 5)
p.rect(355, 40, 30, 280, "#ffffff", DONKER, 4, 3)
p.rect(358, 60, 24, 230, "#dde8f6", "none", 0, 0)
for i in range(10):
    p.lijn(358, 70 + i * 22, 370, 70 + i * 22, DONKER, 2)
p.pad("M370,320 L370,345", "none", DONKER, 3)
p.pad("M330,460 L345,380 L345,350 L395,350 L395,380 L410,460 Z", "#fbe4ee", DONKER, 4)
p.tekst(470, 90, "base 0,1 mol/L", 26, "start", vet=True, kleur=BLAUW)
p.tekst(470, 420, "20 mL zuur", 26, "start", vet=True, kleur=ROOD)
p.tekst(470, 250, "verbruikt: 20 mL", 26, "start", vet=True)
k("Buffers en zuurbasetitraties", 2, 11, "titratie-20-ml")

# --- redox -------------------------------------------------------------------------
p = prent("zink-in-kopersulfaat", "Een staafje zink in een beker met blauwe kopersulfaatoplossing, met een vraagteken")
beker(p, 260, 450, 280, 300, "#4f8fd6", 0.7)
p.rect(380, 80, 40, 340, "#a8b0b8", DONKER, 4, 3)
p.tekst(400, 60, "zink", 26, vet=True)
p.tekst(400, 490, "kopersulfaat", 24, vet=True, kleur=BLAUW)
vraag(p, 600, 280)
k("Oxidatiegetallen en redoxreacties", 2, 8, "zink-in-kopersulfaat")

p = prent("elektrolyse-water", "Elektrolyse van water: twee omgekeerde buisjes boven een min- en een pluspool, nog zonder gas")
beker(p, 180, 450, 440, 230, LICHTBLAUW, 0.85)
for x, t, kl in ((300, "−", BLAUW), (500, "+", ROOD)):
    p.rect(x - 30, 120, 60, 250, "#e8f3fb", DONKER, 0, 3)
    p.ellips(x, 120, 30, 10, "#e8f3fb", DONKER, 3)
    p.rect(x - 6, 330, 12, 110, GRIJS, DONKER, 2, 2)
    p.lijn(x, 440, x, 480, kl, 4)
    p.cirkel(x, 480, 14, kl, DONKER, 2)
    p.tekst(x, 489, t, 26, vet=True, kleur="#ffffff")
    vraag(p, x, 100, 40)
k("Galvanische cellen en elektrolyse", 2, 15, "elektrolyse-water")

# --- veilig werken ------------------------------------------------------------------
p = prent("maatcilinder-500-weinig", "Een grote maatcilinder van 500 mL met maar een heel klein laagje vloeistof onderaan")
p.rect(340, 40, 120, 400, "#ffffff", DONKER, 4, 4)
p.rect(343, 424, 114, 13, LICHTBLAUW, "none", 0, 0)
p.pad("M300,440 L500,440 L520,470 L280,470 Z", LICHTGRIJS, DONKER, 3)
for i in range(11):
    y = 80 + i * 34
    p.lijn(340, y, 365 + (12 if i % 5 == 0 else 0), y, DONKER, 2)
p.tekst(520, 90, "500 mL", 28, "start", vet=True)
p.tekst(520, 430, "5 mL", 28, "start", vet=True, kleur=BLAUW)
k("Veilig werken, meetinstrumenten en beduidende cijfers", 1, 9, "maatcilinder-500-weinig")

p = prent("stressbal-indrukken", "Een zacht balletje wordt platgedrukt en is daarna weer rond")
p.lijn(60, 380, 740, 380, DONKER, 3)
p.ellips(240, 345, 130, 35, "#f2a74b", ORANJE, 4)
p.rect(150, 230, 180, 70, LICHTGRIJS, DONKER, 8, 3)
p.pijl(240, 120, 240, 220, ROOD, 6)
p.cirkel(560, 300, 80, "#f2a74b", ORANJE, 4)
p.pijl(380, 300, 460, 300, GRIJS, 4)
p.tekst(240, 440, "indrukken", 26, vet=True, kleur=GRIJS)
p.tekst(560, 440, "loslaten", 26, vet=True, kleur=GRIJS)
k("Kunststoffen: polymeren en hun eigenschappen", 2, 16, "stressbal-indrukken")
