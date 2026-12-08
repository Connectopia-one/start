"""
Tekeningen voor techniek ✨ Spark in examenstijl, reeks 2 (8 december 2026).

Zelfde soort prenten als reeks 1 (techniek_tekeningen.py), maar met andere
schakelingen, poorten, voorwerpen, getallen en scripts: het examen stelt nooit
exact dezelfde vragen, wel gelijkaardige.

Draaien: python3 inhoud/spark/bron/techniek_tekeningen_2.py
"""
import math
import os
import sys

HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HIER)
import techniek_tekeningen as T  # noqa: E402
from techniek_tekeningen import (t, line, poly, rect, circle, lamp, batterij, schakelaar, meter, weerstand, zoemer,  # noqa: E402
                                 led, punt, knop, poort, script, INK, GROEN, PAARS, ORANJE)

T.UIT = os.path.join(HIER, "..", "..", "..", "public", "examenvormen", "techniek-spark-examenstijl-2")
svg = T.svg


def schemas():
    # drie lampen in serie, met schakelaar
    b = [poly([(80, 160), (80, 70), (640, 70), (640, 300), (80, 300), (80, 240)])]
    b += batterij(80, 200, "9 V", vert=True) + lamp(220, 70, "L1") + lamp(380, 70, "L2") + lamp(540, 70, "L3")
    b += schakelaar(360, 300, "S", open_=False)
    svg("schema-serie-drie-lampen", 720, 360, b)

    # drie lampen parallel met meetpunten K, L, M, N
    b = [poly([(80, 160), (80, 60), (680, 60), (680, 150)]), poly([(680, 230), (680, 330), (80, 330), (80, 240)]),
         line(300, 60, 300, 150), line(300, 230, 300, 330), line(490, 60, 490, 150), line(490, 230, 490, 330),
         punt(300, 60), punt(490, 60), punt(300, 330), punt(490, 330)]
    b += batterij(80, 200, "4,5 V", vert=True) + lamp(300, 190, "L1", vert=True) + lamp(490, 190, "L2", vert=True) + lamp(680, 190, "L3", vert=True)
    b += knop(190, 60, "K") + knop(490, 285, "L") + knop(590, 60, "M") + knop(680, 285, "N")
    svg("schema-parallel-drie-lampen-KLMN", 760, 380, b)

    # schakelaar in een tak: S1 hoofdleiding, S2 alleen bij L2
    b = [poly([(80, 160), (80, 60), (620, 60), (620, 120)]), poly([(620, 280), (620, 330), (80, 330), (80, 240)]),
         line(360, 60, 360, 150), line(360, 230, 360, 330), punt(360, 60), punt(360, 330)]
    b += batterij(80, 200, "6 V", vert=True) + schakelaar(220, 60, "S1", open_=False)
    b += lamp(360, 190, "L1", vert=True) + schakelaar(620, 160, "S2", open_=True, vert=True) + lamp(620, 240, "L2", vert=True)
    svg("schema-twee-schakelaars", 720, 380, b)

    # voltmeter: drie plaatsingen
    b = []
    for i in range(3):
        ox = 20 + i * 330
        b += [rect(ox, 20, 310, 300, 2, "#999999", "#ffffff", 12), t(ox + 22, 52, "ABC"[i], 24, "start", True, PAARS)]
        b += [poly([(ox + 60, 140), (ox + 60, 80), (ox + 250, 80), (ox + 250, 140)]), poly([(ox + 250, 220), (ox + 250, 280), (ox + 60, 280), (ox + 60, 220)])]
        b += batterij(ox + 60, 180, vert=True) + lamp(ox + 250, 180, vert=True)
        if i == 0:
            b += meter(ox + 160, 80, "V")
        elif i == 1:
            b += [poly([(ox + 250, 110), (ox + 290, 110), (ox + 290, 160)]), poly([(ox + 290, 200), (ox + 290, 250), (ox + 250, 250)]),
                  punt(ox + 250, 110), punt(ox + 250, 250), circle(ox + 290, 180, 18), t(ox + 290, 187, "V", 20, bold=True)]
        else:
            b += meter(ox + 160, 280, "V")
    svg("voltmeter-drie-schemas", 1010, 340, b)

    # LED met weerstand en zoemer: componenten benoemen in schema P-T
    b = [poly([(80, 160), (80, 60), (700, 60), (700, 300), (80, 300), (80, 240)])]
    b += batterij(80, 200, vert=True) + schakelaar(200, 60) + weerstand(340, 60) + led(480, 60) + zoemer(620, 60)
    b += meter(390, 300, "A")
    for L, (x, y) in {"P": (80, 270), "Q": (200, 25), "R": (340, 25), "S": (480, 25), "T": (620, 25), "U": (390, 345)}.items():
        b += knop(x + (40 if L == "P" else 0), y if L != "P" else 200, L, ORANJE)
    svg("schema-componenten-PQRSTU", 780, 380, b)

    # analoge stroommeter / multimeter met display 1.5 V
    b = [rect(150, 30, 300, 420, 4, INK, "#3a7bd5", 30), rect(185, 65, 230, 95, 4, INK, "#c9d6b8", 8),
         t(370, 140, "4.48", 64, "end", True), t(380, 112, "V", 26, "start", True)]
    b += [circle(300, 290, 70, 4, INK, "#333333")]
    for ang, lab in [(0, "OFF"), (-90, "V="), (-45, "V~"), (45, "A="), (90, "Ω")]:
        a = math.radians(ang - 90)
        b.append(t(300 + 100 * math.cos(a), 290 + 100 * math.sin(a) + 7, lab, 20, bold=True, fill="#ffffff"))
    a = math.radians(-90 - 90)
    b += [line(300, 290, 300 + 60 * math.cos(a), 290 + 60 * math.sin(a), 8, "#ffffff")]
    b += [circle(220, 410, 14, 3, INK, "#111111"), circle(300, 410, 14, 3, INK, "#c0262d"), circle(380, 410, 14, 3, INK, "#c0262d"),
          t(220, 444, "COM", 15, bold=True, fill="#ffffff"), t(300, 444, "V Ω", 15, bold=True, fill="#ffffff"), t(380, 444, "10 A", 15, bold=True, fill="#ffffff")]
    svg("multimeter-volt", 600, 470, b)


def poorten():
    def drie(naam, p1, p2, niet_c=False):
        b = [t(40, 95, "A", 24, "start", True), t(40, 175, "B", 24, "start", True), t(40, 295, "C", 24, "start", True),
             line(70, 88, 200, 88), line(70, 168, 200, 168), line(290, 128, 340, 128),
             poly([(340, 128), (340, 208), (400, 208)]), poly([(490, 248), (580, 248)]), t(600, 256, "Q", 24, "start", True)]
        if niet_c:
            b += [line(70, 288, 200, 288)] + poort(200, 288, "NIET") + [poly([(298, 288), (400, 288)])]
        else:
            b += [line(70, 288, 400, 288)]
        b += poort(200, 128, p1) + poort(400, 248, p2)
        svg(naam, 660, 360, b)
    drie("poorten-A-OF-B-EN-NIET-C", "OF", "EN", True)
    drie("poorten-A-EN-B-EN-C", "EN", "EN")
    # NIET (A EN B)
    b = [t(40, 95, "A", 24, "start", True), t(40, 175, "B", 24, "start", True), line(70, 88, 200, 88), line(70, 168, 200, 168),
         line(290, 128, 360, 128), line(458, 128, 540, 128), t(560, 136, "Q", 24, "start", True)]
    b += poort(200, 128, "EN") + poort(360, 128, "NIET")
    svg("poorten-NIET-A-EN-B", 620, 230, b)


def aanzichten():
    F3 = {(x, y, 0) for x in range(3) for y in range(2)} | {(2, 0, 1), (2, 1, 1), (2, 1, 2), (0, 1, 1)}
    F4 = {(x, y, 0) for x in range(2) for y in range(3)} | {(0, 0, 1), (0, 1, 1), (0, 2, 1), (0, 2, 2), (1, 2, 1)}

    def iso(fig, ox, oy, s):
        def P2(x, y, z):
            return (ox + (x + y * 0.55) * s, oy - (z + y * 0.45) * s)
        out = []
        for (x, y, z) in sorted(fig, key=lambda c: (-c[1], c[2], c[0])):
            top = [P2(x, y, z + 1), P2(x + 1, y, z + 1), P2(x + 1, y + 1, z + 1), P2(x, y + 1, z + 1)]
            front = [P2(x, y, z), P2(x + 1, y, z), P2(x + 1, y, z + 1), P2(x, y, z + 1)]
            right = [P2(x + 1, y, z), P2(x + 1, y + 1, z), P2(x + 1, y + 1, z + 1), P2(x + 1, y, z + 1)]
            for pts, col in [(right, "#a9c79a"), (top, "#eef5e8"), (front, "#cfe3c4")]:
                out.append("<polygon points='" + " ".join(f"{a:.1f},{b:.1f}" for a, b in pts) + f"' fill='{col}' stroke='{INK}' stroke-width='2' stroke-linejoin='round'/>")
        return out

    def view(fig, kant):
        d = {}
        for (x, y, z) in fig:
            k, dp = {"VA": ((x, z), y), "BA": ((x, y), -z), "LZA": ((-y, z), x)}[kant]
            if k not in d or dp < d[k]:
                d[k] = dp
        return d

    def teken_view(d, ox, oy, s, flipy=False):
        out = []
        xs = [k[0] for k in d]
        ys = [k[1] for k in d]
        minx, maxy = min(xs), max(ys)

        def pos(a, b):
            return ox + (a - minx) * s, oy + (maxy - b) * s
        for (a, b2), dp in d.items():
            x0, y0 = pos(a, b2)
            for (da, db, seg) in [(-1, 0, (x0, y0, x0, y0 + s)), (1, 0, (x0 + s, y0, x0 + s, y0 + s)),
                                  (0, 1, (x0, y0, x0 + s, y0)), (0, -1, (x0, y0 + s, x0 + s, y0 + s))]:
                n = (a + da, b2 + db)
                if n not in d or d[n] != dp:
                    out.append(line(*seg, w=3))
        return out

    for naam, fig, juist in [("figuur-3", F3, "LZA"), ("figuur-4", F4, "BA")]:
        va, ba, lza = view(fig, "VA"), view(fig, "BA"), view(fig, "LZA")
        spiegel = {(-a, b): v for (a, b), v in va.items()}
        b = iso(fig, 80, 280, 50) + [t(40, 330, "voorkant ↓", 18, "start", italic=True)]
        keuzes = [ba, spiegel, va, lza] if naam == "figuur-3" else [lza, va, ba, spiegel]
        for i, d in enumerate(keuzes):
            ox = 380 + (i % 2) * 230
            oy = 40 + (i // 2) * 170
            b += [rect(ox - 20, oy - 25, 200, 150, 2, "#999999", "#ffffff", 10), t(ox - 6, oy, "ABCD"[i], 22, "start", True, PAARS)]
            b += teken_view(d, ox + 50, oy + 5, 30)
        svg(f"aanzichten-{naam}-keuze", 840, 380, b)
    svg("aanzichten-figuur-4-voorwerp", 460, 380, iso(F4, 120, 300, 60) + [t(60, 360, "voorkant", 18, "start", italic=True)])
    b = []
    for i, (lab, d) in enumerate([("VA", view(F4, "VA")), ("LZA", view(F4, "LZA")), ("BA", view(F4, "BA"))]):
        ox, oy = [(60, 40), (300, 40), (60, 240)][i]
        b += teken_view(d, ox, oy, 40) + [t(ox + 40, oy + 190 if lab != "BA" else oy + 165, lab, 20, bold=True, fill=GROEN)]
    svg("aanzichten-figuur-4-oplossing", 520, 440, b)


def werktekening():
    # onderzetter: vierkant 100 x 100 met rond gat Ø 40, schaal 1:2
    ox, oy, s = 120, 80, 2.4
    b = [rect(ox, oy, 100 * s, 100 * s, 3), circle(ox + 50 * s, oy + 50 * s, 20 * s, 3),
         line(ox + 50 * s - 60, oy + 50 * s, ox + 50 * s + 60, oy + 50 * s, 1, dash="10 4 2 4"),
         line(ox + 50 * s, oy + 50 * s - 60, ox + 50 * s, oy + 50 * s + 60, 1, dash="10 4 2 4")]
    y = oy + 100 * s + 40
    b += [line(ox, oy + 100 * s + 8, ox, y + 8, 1), line(ox + 100 * s, oy + 100 * s + 8, ox + 100 * s, y + 8, 1), line(ox, y, ox + 100 * s, y, 1.5),
          t(ox + 50 * s, y - 8, "100", 20)]
    b += [line(ox + 50 * s - 20 * s, oy + 50 * s + 20 * s + 30, ox + 50 * s + 20 * s, oy + 50 * s + 20 * s + 30, 1.5),
          t(ox + 50 * s, oy + 50 * s + 20 * s + 24, "Ø 40", 18)]
    x = ox - 40
    b += [line(x, oy, x, oy + 100 * s, 1.5), line(x - 8, oy, ox - 8, oy, 1), line(x - 8, oy + 100 * s, ox - 8, oy + 100 * s, 1),
          f"<text x='{x-12}' y='{oy+50*s}' font-size='20' text-anchor='middle' transform='rotate(-90 {x-12} {oy+50*s})'>100</text>"]
    b += [rect(470, 300, 300, 100, 2), line(470, 335, 770, 335, 1.5), line(470, 368, 770, 368, 1.5),
          t(620, 326, "Onderzetter (bovenaanzicht)", 18, bold=True), t(480, 359, "Materiaal: kurk, dikte 6", 16, "start"),
          t(480, 392, "Schaal 1:2 · maten in mm", 16, "start"), t(120, 50, "Werktekening", 22, "start", True, GROEN)]
    svg("werktekening-onderzetter", 800, 430, b)

    # ontvouwing van een doosje: 4 keuzes, één is geen kubus
    def net(ox, oy, cellen, s=40):
        return [rect(ox + c * s, oy + r * s, s, s, 2.5, INK, "#f4ecd8") for c, r in cellen]
    opties = [[(1, 0), (0, 1), (1, 1), (2, 1), (3, 1), (1, 2)],  # kruis: wel
              [(0, 0), (1, 0), (1, 1), (2, 1), (2, 2), (3, 2)],  # trap: wel
              [(0, 0), (1, 0), (2, 0), (3, 0), (1, 1), (2, 1)],  # niet
              [(0, 1), (1, 1), (2, 1), (2, 0), (3, 0), (1, 2)]]  # wel? 
    b = []
    for i, c in enumerate(opties):
        ox = 30 + (i % 2) * 260
        oy = 30 + (i // 2) * 190
        b += [rect(ox - 15, oy - 15, 240, 170, 2, "#999999", "#ffffff", 10), t(ox, oy + 8, "ABCD"[i], 22, "start", True, PAARS)]
        b += net(ox + 30, oy + 10, c, 38)
    svg("ontvouwingen-ABCD", 540, 400, b)


def etiket():
    W, H = 900, 640
    b = [rect(20, 20, W - 40, H - 40, 3, "#1f5f8b", "#f7fbff", 18), rect(20, 20, W - 40, 80, 0, fill="#1f5f8b", r=18),
         rect(20, 70, W - 40, 30, 0, fill="#1f5f8b"), t(W / 2, 72, "FRISSIE – Drinkyoghurt aardbei", 30, bold=True, fill="#ffffff")]
    ing = ["Ingrediënten: magere yoghurt (MELK) 85 %,",
           "aardbeien 6 %, suiker, glucosestroop,",
           "verdikkingsmiddel: pectine, natuurlijk aroma,",
           "melkzuurbacteriën. Kan sporen bevatten",
           "van NOTEN."]
    b += [t(40, 140 + 26 * i, s, 18, "start") for i, s in enumerate(ing)]
    b += [rect(500, 118, 360, 186, 2), t(510, 144, "Voedingswaarde per 100 mL", 18, "start", True)]
    rows = [("Energie", "330 kJ / 79 kcal"), ("Vetten", "1,2 g"), ("Koolhydraten", "12,5 g"), ("– waarvan suikers", "11,8 g"),
            ("Eiwitten", "3,6 g"), ("Zout", "0,12 g")]
    for i, (a, v) in enumerate(rows):
        yy = 172 + 22 * i
        b += [line(500, yy - 17, 860, yy - 17, 1, "#999999"), t(510, yy, a, 16, "start"), t(850, yy, v, 16, "end")]
    b += [t(40, 300, "Gebruik: goed schudden voor gebruik.", 17, "start", True), t(40, 324, "Lekker koud uit de koelkast.", 17, "start")]
    b += [rect(500, 322, 360, 60, 2, "#1f5f8b", "#ffffff", 6), t(512, 348, "Te gebruiken tot:", 16, "start", True), t(512, 372, "zie dop", 16, "start")]
    b += [t(40, 380, "Bewaren: in de koelkast tussen 2 °C en 6 °C.", 17, "start"), t(40, 404, "Na opening binnen 3 dagen opdrinken.", 17, "start")]
    b += [t(680, 450, "500 mL ℮", 40, bold=True)]
    b += [t(40, 548, "Zuivelhoeve Haspengouw nv, Melkweg 3, 3800 Sint-Truiden (fictief)", 16, "start"),
          t(40, 572, "BE 1234 EG (erkenningsnummer, fictief)", 16, "start")]
    b += [t(40, 470, "Fles: PET, recycleerbaar. Dop: PP.", 17, "start", True), t(40, 494, "Na gebruik in de pmd-zak.", 17, "start")]
    svg("etiket-drinkyoghurt", W, H, b)


def scratch():
    sets = {
        "A": [("wanneer op groene vlag wordt geklikt", "gebeurtenis", 0), ("ga naar x: 0 y: 0", "beweging", 0),
              ("herhaal 4 keer", "besturen", 0), ("verander x met 50", "beweging", 1), ("", "einde", 0)],
        "B": [("wanneer op groene vlag wordt geklikt", "gebeurtenis", 0), ("ga naar x: 0 y: 0", "beweging", 0),
              ("herhaal 4 keer", "besturen", 0), ("verander y met 50", "beweging", 1), ("", "einde", 0)],
        "C": [("wanneer op groene vlag wordt geklikt", "gebeurtenis", 0), ("ga naar x: 0 y: 0", "beweging", 0),
              ("herhaal 4 keer", "besturen", 0), ("verander x met -50", "beweging", 1), ("", "einde", 0)],
        "D": [("wanneer op groene vlag wordt geklikt", "gebeurtenis", 0), ("ga naar x: 0 y: 0", "beweging", 0),
              ("herhaal 2 keer", "besturen", 0), ("verander x met 50", "beweging", 1), ("verander y met 50", "beweging", 1), ("", "einde", 0)],
    }
    b = []
    for i, (L, r) in enumerate(sets.items()):
        ox = 30 + (i % 2) * 470
        oy = 30 + (i // 2) * 330
        b += [rect(ox - 10, oy - 10, 450, 310, 2, "#bbbbbb", "#f9f9f9", 12), t(ox + 410, oy + 30, L, 28, "middle", True, PAARS)]
        p, _ = script(ox + 10, oy + 20, r)
        b += p
    svg("scratch-bewegen-ABCD", 940, 670, b)

    regels = [("wanneer op groene vlag wordt geklikt", "gebeurtenis", 0), ("maak grootte 100 %", "uiterlijk", 0),
              ("herhaal 4 keer", "besturen", 0), ("verander grootte met 25", "uiterlijk", 1), ("", "einde", 0),
              ("wacht 1 sec.", "besturen", 0), ("herhaal 4 keer", "besturen", 0), ("verander grootte met ...", "uiterlijk", 1), ("", "einde", 0)]
    p, y = script(20, 20, regels)
    svg("scratch-script-grootte-puntjes", 480, y + 20, p)

    # speelveld met punten V W X Y Z
    W, H = 720, 540
    s = 1.5
    cx, cy = W / 2, H / 2
    b = [rect(0, 0, W, H, 0)]
    for gx in range(-240, 241, 40):
        b.append(line(cx + gx * s, 0, cx + gx * s, H, 1 if gx else 2.5, "#cccccc" if gx else "#555555"))
    for gy in range(-180, 181, 40):
        b.append(line(0, cy - gy * s, W, cy - gy * s, 1 if gy else 2.5, "#cccccc" if gy else "#555555"))
    b += [t(W - 10, cy - 8, "x", 20, "end", True), t(cx + 10, 22, "y", 20, "start", True)]
    for v in (-200, -160, -120, -80, -40, 40, 80, 120, 160, 200):
        b.append(t(cx + v * s, cy + 22, str(v), 13))
    for v in (-160, -120, -80, -40, 40, 80, 120, 160):
        b.append(t(cx + 6, cy - v * s + 5, str(v), 13, "start"))
    pts = {"V": (200, 0), "W": (0, 120), "X": (-160, -40), "Y": (80, -120), "Z": (-40, 160)}
    for L, (x, y) in pts.items():
        b += [circle(cx + x * s, cy - y * s, 18, 3, ORANJE, "#ffffff"), t(cx + x * s, cy - y * s + 7, L, 19, bold=True, fill=ORANJE)]
    svg("scratch-speelveld-VWXYZ", W, H, b)

    # flowchart met fout: lamp aan bij licht
    b = []

    def doos(x, y, w, h, tekst, vorm="rect"):
        if vorm == "ruit":
            return [f"<polygon points='{x},{y-h/2} {x+w/2},{y} {x},{y+h/2} {x-w/2},{y}' fill='#fff7e6' stroke='{INK}' stroke-width='3'/>", t(x, y + 7, tekst, 18, bold=True)]
        if vorm == "rond":
            return [rect(x - w / 2, y - h / 2, w, h, 3, INK, "#eef5e8", h / 2), t(x, y + 7, tekst, 18, bold=True)]
        return [rect(x - w / 2, y - h / 2, w, h, 3, INK, "#ffffff", 6), t(x, y + 7, tekst, 18, bold=True)]
    b += doos(300, 40, 160, 50, "start", "rond") + [line(300, 65, 300, 95)]
    b += doos(300, 125, 260, 50, "lees de lichtsensor") + [line(300, 150, 300, 180)]
    b += doos(300, 240, 260, 110, "is het donker?", "ruit")
    b += [line(430, 240, 520, 240), t(475, 230, "ja", 18, bold=True)] + doos(600, 240, 160, 50, "lamp UIT")
    b += [line(300, 295, 300, 340), t(318, 322, "nee", 18, "start", True)] + doos(300, 370, 160, 50, "lamp AAN")
    b += [poly([(220, 370), (60, 370), (60, 125), (170, 125)], 2.5), poly([(680, 240), (720, 240), (720, 20), (60, 20), (60, 125)], 2.5)]
    svg("flowchart-straatlamp-fout", 760, 420, b)


def grafiek():
    data = [("verwarming", 52), ("warm water", 18), ("koken", 6), ("verlichting", 4), ("toestellen", 20)]
    W, H = 760, 420
    b = [t(W / 2, 34, "Energieverbruik in een gezin, per toepassing", 22, bold=True),
         t(W / 2, 58, "(vereenvoudigde cijfers voor deze oefening)", 16, italic=True)]
    x0, y0, hmax = 110, 360, 260
    for p in range(0, 61, 10):
        yy = y0 - p / 60 * hmax
        b += [line(x0, yy, W - 30, yy, 1, "#dddddd"), t(x0 - 10, yy + 6, f"{p} %", 15, "end")]
    for i, (n, v) in enumerate(data):
        x = x0 + 30 + i * 120
        h = v / 60 * hmax
        b += [rect(x, y0 - h, 70, h, 2, PAARS, "#b9a2d6"), t(x + 35, y0 - h - 8, f"{v} %", 17, bold=True), t(x + 35, y0 + 24, n, 17)]
    b += [line(x0, y0, W - 30, y0, 2.5), line(x0, y0, x0, 80, 2.5)]
    svg("grafiek-energieverbruik", W, H, b)


def overbrengingen():
    # tandwielen 12 -> 36 -> (zelfde as) ... eenvoudig: drijver 12 tanden, volger 36 tanden
    def wiel(cx, cy, r, n, kleur):
        pts = []
        for k in range(n * 2):
            a = math.pi * k / n
            rr = r + (6 if k % 2 == 0 else -4)
            pts.append(f"{cx + rr*math.cos(a):.1f},{cy + rr*math.sin(a):.1f}")
        return [f"<polygon points='{' '.join(pts)}' fill='{kleur}' stroke='{INK}' stroke-width='2'/>", circle(cx, cy, 7, 2)]
    b = wiel(160, 170, 45, 12, "#e8b820") + wiel(320, 170, 120, 36, "#9fc3e6")
    b += [t(160, 300, "drijver · 12 tanden", 18, bold=True), t(330, 320, "volger · 36 tanden", 18, bold=True)]
    svg("tandwielen-12-36", 520, 340, b)

    # hefboom: kruiwagen / notenkraker / wip -> keuze
    b = [line(60, 260, 540, 200, 8, "#8a5a2b"), f"<polygon points='300,230 270,290 330,290' fill='{GROEN}'/>",
         rect(80, 200, 60, 50, 2, INK, "#bbbbbb"), t(110, 232, "40 kg", 16, bold=True),
         f"<path d='M 520 150 L 520 195' stroke='{ORANJE}' stroke-width='6' marker-end='url(#p)'/>",
         "<defs><marker id='p' markerWidth='10' markerHeight='10' refX='5' refY='5' orient='auto'><path d='M0,0 L10,5 L0,10 Z' fill='#d96e25'/></marker></defs>",
         t(520, 140, "kracht", 18, bold=True, fill=ORANJE), t(300, 320, "steunpunt", 18, bold=True, fill=GROEN)]
    svg("hefboom-wip", 600, 340, b)


def main():
    schemas()
    poorten()
    aanzichten()
    werktekening()
    etiket()
    scratch()
    grafiek()
    overbrengingen()
    print("tekeningen reeks 2 ->", os.path.normpath(T.UIT))


if __name__ == "__main__":
    main()
