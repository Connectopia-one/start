"""
Tekeningen voor techniek ✨ Spark in examenstijl (8 december 2026).

Schakelschema's met de symbolen uit bijlage 1 van de vakfiche techniek 1A,
logische poorten, aanzichten van een blokfiguur, een werktekening in mm,
een functiedriehoek, een voedingsetiket, Scratch-scripts en een grafiek.
Foto's en officiële pictogrammen komen uit de beeldbank (zie techniek_examenstijl.py).

Draaien: python3 inhoud/spark/bron/techniek_tekeningen.py
"""
import os

HIER = os.path.dirname(os.path.abspath(__file__))
UIT = os.path.join(HIER, "..", "..", "..", "public", "examenvormen", "techniek-spark-examenstijl")
INK = "#222222"
GROEN = "#2f4a22"
PAARS = "#5e2d91"
ORANJE = "#d96e25"
FONT = "Nunito, Arial, sans-serif"


def svg(naam, w, h, body):
    os.makedirs(UIT, exist_ok=True)
    with open(os.path.join(UIT, naam + ".svg"), "w", encoding="utf-8") as f:
        f.write(f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 {w} {h}' width='{w}' height='{h}' font-family='{FONT}'>\n")
        f.write(f"<rect width='{w}' height='{h}' fill='#ffffff'/>\n")
        f.write("\n".join(body))
        f.write("\n</svg>\n")


def t(x, y, s, size=20, anchor="middle", bold=False, fill=INK, italic=False):
    s = s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    return (f"<text x='{x}' y='{y}' font-size='{size}' text-anchor='{anchor}' fill='{fill}'"
            f"{' font-weight=\"700\"' if bold else ''}{' font-style=\"italic\"' if italic else ''}>{s}</text>")


def line(x1, y1, x2, y2, w=3, c=INK, dash=None):
    d = f" stroke-dasharray='{dash}'" if dash else ""
    return f"<line x1='{x1}' y1='{y1}' x2='{x2}' y2='{y2}' stroke='{c}' stroke-width='{w}' stroke-linecap='round'{d}/>"


def poly(pts, w=3, c=INK, fill="none"):
    p = " ".join(f"{x},{y}" for x, y in pts)
    return f"<polyline points='{p}' fill='{fill}' stroke='{c}' stroke-width='{w}' stroke-linejoin='round'/>"


def rect(x, y, w, h, sw=3, c=INK, fill="#ffffff", r=0):
    return f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='{r}' fill='{fill}' stroke='{c}' stroke-width='{sw}'/>"


def circle(x, y, r, sw=3, c=INK, fill="#ffffff"):
    return f"<circle cx='{x}' cy='{y}' r='{r}' fill='{fill}' stroke='{c}' stroke-width='{sw}'/>"


# --- symbolen (op een horizontale draad, middelpunt x,y) -------------------
def lamp(x, y, label=None, vert=False):
    r = 18
    d = 12.7
    out = [line(x - 40 if not vert else x, y if not vert else y - 40, x - r if not vert else x, y if not vert else y - r),
           line(x + r if not vert else x, y if not vert else y + r, x + 40 if not vert else x, y + 0 if not vert else y + 40),
           circle(x, y, r), line(x - d, y - d, x + d, y + d), line(x - d, y + d, x + d, y - d)]
    if label:
        out.append(t(x + (0 if not vert else 34), y - 28 if not vert else y + 7, label, 20, "middle" if not vert else "start", True))
    return out


def batterij(x, y, label=None, vert=False):
    if not vert:
        out = [rect(x - 5, y - 3, 10, 6, 0), line(x - 40, y, x - 6, y), line(x + 6, y, x + 40, y), line(x - 6, y - 24, x - 6, y + 24, 3),
               line(x + 6, y - 12, x + 6, y + 12, 7), t(x - 18, y - 28, "+", 18, bold=True)]
        if label:
            out.append(t(x, y + 50, label, 18))
    else:
        out = [rect(x - 3, y - 5, 6, 10, 0), line(x, y - 40, x, y - 6), line(x, y + 6, x, y + 40), line(x - 24, y - 6, x + 24, y - 6, 3),
               line(x - 12, y + 6, x + 12, y + 6, 7), t(x + 34, y - 10, "+", 18, bold=True)]
        if label:
            out.append(t(x - 34, y + 6, label, 18, "end"))
    return out


def schakelaar(x, y, label=None, open_=True, vert=False):
    if not vert:
        out = [rect(x - 17, y - 3, 34, 6, 0), line(x - 40, y, x - 18, y), circle(x - 18, y, 4, 2, fill=INK), circle(x + 18, y, 4, 2, fill=INK),
               line(x + 18, y, x + 40, y)]
        out.append(line(x - 18, y, x + 16, y - 20) if open_ else line(x - 18, y, x + 18, y))
        if label:
            out.append(t(x, y + 34, label, 20, bold=True))
    else:
        out = [rect(x - 3, y - 17, 6, 34, 0), line(x, y - 40, x, y - 18), circle(x, y - 18, 4, 2, fill=INK), circle(x, y + 18, 4, 2, fill=INK),
               line(x, y + 18, x, y + 40)]
        out.append(line(x, y - 18, x - 20, y + 16) if open_ else line(x, y - 18, x, y + 18))
        if label:
            out.append(t(x + 22, y + 6, label, 20, "start", True))
    return out


def meter(x, y, letter, vert=False):
    r = 18
    if not vert:
        return [line(x - 40, y, x - r, y), line(x + r, y, x + 40, y), circle(x, y, r), t(x, y + 7, letter, 20, bold=True)]
    return [line(x, y - 40, x, y - r), line(x, y + r, x, y + 40), circle(x, y, r), t(x, y + 7, letter, 20, bold=True)]


def weerstand(x, y, vert=False):
    if not vert:
        return [line(x - 40, y, x - 24, y), rect(x - 24, y - 10, 48, 20), line(x + 24, y, x + 40, y)]
    return [line(x, y - 40, x, y - 24), rect(x - 10, y - 24, 20, 48), line(x, y + 24, x, y + 40)]


def zoemer(x, y):
    return [line(x - 40, y, x - 18, y), line(x + 18, y, x + 40, y),
            f"<path d='M {x-18} {y} A 18 18 0 0 1 {x+18} {y} Z' fill='#ffffff' stroke='{INK}' stroke-width='3'/>"]


def led(x, y):
    return [line(x - 40, y, x - 14, y), line(x + 14, y, x + 40, y),
            f"<polygon points='{x-14},{y-14} {x-14},{y+14} {x+12},{y}' fill='#ffffff' stroke='{INK}' stroke-width='3'/>",
            line(x + 12, y - 14, x + 12, y + 14), line(x + 2, y - 18, x + 14, y - 30, 2), line(x + 10, y - 14, x + 22, y - 26, 2)]


def wissel(x, y):
    return [line(x - 40, y, x - 20, y), line(x + 20, y, x + 40, y), circle(x, y, 20),
            f"<path d='M {x-12} {y} q 6 -12 12 0 q 6 12 12 0' fill='none' stroke='{INK}' stroke-width='3'/>"]


def punt(x, y):
    return circle(x, y, 5, 2, fill=INK)


def knop(x, y, letter, kleur=PAARS):
    """Genummerd aanduidpunt (voor klikvragen)."""
    return [circle(x, y, 17, 3, kleur, "#ffffff"), t(x, y + 7, letter, 19, bold=True, fill=kleur)]


# ---------------------------------------------------------------------------
def schemas():
    # 1. parallel met meetpunten P, Q, R
    b = []
    b += [line(80, 80, 80, 320)]
    b += batterij(80, 200, vert=True)[0:0]
    b = [poly([(80, 160), (80, 80), (620, 80), (620, 320), (80, 320), (80, 240)])]
    b += batterij(80, 200, vert=True)
    b += [punt(340, 80), punt(340, 320), poly([(340, 80), (340, 320)], 0)]
    # takken: L1 op x=340..., opbouw: hoofdlijn boven, tak 1 verticaal x=340, tak 2 verticaal x=620
    b = [poly([(80, 160), (80, 80), (620, 80), (620, 160)]), poly([(620, 240), (620, 320), (80, 320), (80, 240)]),
         line(340, 80, 340, 160), line(340, 240, 340, 320), punt(340, 80), punt(340, 320)]
    b += batterij(80, 200, "6 V", vert=True)
    b += lamp(340, 200, "L1", vert=True)
    b += lamp(620, 200, "L2", vert=True)
    b += knop(210, 80, "P") + knop(470, 80, "Q") + knop(620, 275, "R") + knop(340, 275, "S")
    svg("schema-parallel-meetpunten", 700, 380, b)

    # 2. twee lampen in serie
    b = [poly([(80, 160), (80, 70), (520, 70), (520, 300), (80, 300), (80, 240)])]
    b += batterij(80, 200, "4,5 V", vert=True)
    b += lamp(260, 70, "L1") + lamp(430, 70, "L2")
    b += schakelaar(320, 300, "S", open_=False)
    svg("schema-serie-twee-lampen", 600, 360, b)

    # 3. twee lampen parallel
    b = [poly([(80, 160), (80, 60), (560, 60), (560, 320), (80, 320), (80, 240)]),
         line(300, 60, 300, 160), line(300, 240, 300, 320), punt(300, 60), punt(300, 320)]
    b += batterij(80, 200, "4,5 V", vert=True) + lamp(300, 200, "L1", vert=True) + lamp(560, 200, "L2", vert=True)
    b += schakelaar(200, 320, "S", open_=False)
    svg("schema-parallel-twee-lampen", 640, 380, b)

    # 4. gemengd: L1 in serie met (L2 // L3)
    b = [poly([(80, 160), (80, 60), (200, 60)]), poly([(280, 60), (360, 60)]), punt(360, 60),
         poly([(360, 60), (360, 140)]), poly([(360, 60), (560, 60), (560, 140)]),
         poly([(360, 220), (360, 320)]), poly([(560, 220), (560, 320), (80, 320), (80, 240)]), punt(360, 320)]
    b += batterij(80, 200, "9 V", vert=True) + lamp(240, 60, "L1") + lamp(360, 180, "L2", vert=True) + lamp(560, 180, "L3", vert=True)
    svg("schema-gemengd-drie-lampen", 660, 380, b)

    # 5. heggenschaar: twee schakelaars in serie met motor
    b = [poly([(80, 160), (80, 70), (560, 70), (560, 300), (80, 300), (80, 240)])]
    b += batterij(80, 200, "accu", vert=True)
    b += schakelaar(220, 70, "S1") + schakelaar(400, 70, "S2")
    b += meter(560, 200, "M", vert=True)
    svg("schema-heggenschaar", 640, 360, b)

    # 6. symbolenblad A-H
    b = []
    items = [("A", lamp), ("B", batterij), ("C", lambda x, y: schakelaar(x, y)), ("D", lambda x, y: meter(x, y, "A")),
             ("E", lambda x, y: meter(x, y, "V")), ("F", weerstand), ("G", led), ("H", zoemer)]
    for i, (L, f) in enumerate(items):
        cx = 110 + (i % 4) * 200
        cy = 90 + (i // 4) * 150
        b += [rect(cx - 85, cy - 60, 170, 120, 2, "#999999", "#ffffff", 10)]
        b += f(cx, cy)
        b += [t(cx - 70, cy - 36, L, 22, "start", True, PAARS)]
    svg("symbolen-A-tot-H", 820, 320, b)

    # 7. serie met ampèremeter-plaatsen: drie kandidaten
    b = []
    for i, soort in enumerate(["serie", "parallel-lamp", "parallel-bron"]):
        ox = 20 + i * 330
        b += [rect(ox, 20, 310, 300, 2, "#999999", "#ffffff", 12), t(ox + 22, 52, "ABC"[i], 24, "start", True, PAARS)]
        if soort == "serie":
            b += [poly([(ox + 60, 140), (ox + 60, 80), (ox + 250, 80), (ox + 250, 140)]), poly([(ox + 250, 220), (ox + 250, 280), (ox + 60, 280), (ox + 60, 220)])]
            b += batterij(ox + 60, 180, vert=True) + lamp(ox + 250, 180, vert=True)
            b += meter(ox + 160, 80, "A")
        elif soort == "parallel-lamp":
            b += [poly([(ox + 60, 140), (ox + 60, 80), (ox + 250, 80), (ox + 250, 140)]), poly([(ox + 250, 220), (ox + 250, 280), (ox + 60, 280), (ox + 60, 220)]),
                  poly([(ox + 250, 110), (ox + 290, 110), (ox + 290, 150)]), poly([(ox + 290, 210), (ox + 290, 250), (ox + 250, 250)]), punt(ox + 250, 110), punt(ox + 250, 250)]
            b += batterij(ox + 60, 180, vert=True) + lamp(ox + 250, 180, vert=True)
            b += [circle(ox + 290, 180, 18), t(ox + 290, 187, "A", 20, bold=True)]
        else:
            b += [poly([(ox + 60, 140), (ox + 60, 80), (ox + 250, 80), (ox + 250, 140)]), poly([(ox + 250, 220), (ox + 250, 280), (ox + 60, 280), (ox + 60, 220)]),
                  poly([(ox + 60, 110), (ox + 20 + 10, 110), (ox + 30, 160)]), poly([(ox + 30, 200), (ox + 30, 250), (ox + 60, 250)]), punt(ox + 60, 110), punt(ox + 60, 250)]
            b += batterij(ox + 60, 180, vert=True) + lamp(ox + 250, 180, vert=True)
            b += [circle(ox + 30, 180, 16), t(ox + 30, 187, "A", 18, bold=True)]
    svg("ampere-drie-schemas", 1010, 340, b)

    # 8. multimeter-aflezing (digitaal display)
    b = [rect(150, 30, 300, 420, 4, INK, "#f2c230", 30), rect(185, 65, 230, 95, 4, INK, "#c9d6b8", 8),
         t(395, 140, "0.25", 64, "end", True), t(405, 155, "A", 0), t(300, 200, "", 10)]
    b += [circle(300, 290, 70, 4, INK, "#333333"), t(408, 112, "A", 26, "start", True)]
    for ang, lab in [(-90, "V="), (-45, "V~"), (45, "A="), (90, "Ω"), (0, "OFF")]:
        import math
        a = math.radians(ang - 90)
        b.append(t(300 + 100 * math.cos(a), 290 + 100 * math.sin(a) + 7, lab, 20, bold=True))
    b += [circle(220, 410, 14, 3, INK, "#111111"), circle(300, 410, 14, 3, INK, "#111111"), circle(380, 410, 14, 3, INK, "#c0262d"),
          t(220, 444, "COM", 15, bold=True), t(300, 444, "V Ω", 15, bold=True), t(380, 444, "10 A", 15, bold=True)]
    b += [line(300, 290, 300 + 60 * math.cos(math.radians(45 - 90)), 290 + 60 * math.sin(math.radians(45 - 90)), 8, "#ffffff")]
    svg("multimeter-ampere", 600, 470, [x for x in b if "font-size='0'" not in x and "font-size='10'" not in x])


# ---------------------------------------------------------------------------
def poort(x, y, soort):
    """IEC-poort (rechthoek met &, ≥1 of 1), ingangen links op y-20 en y+20, uitgang rechts."""
    out = [rect(x, y - 45, 90, 90, 3)]
    lab = {"EN": "&", "OF": "≥1", "NIET": "1"}[soort]
    out.append(t(x + 45, y + 9, lab, 28, bold=True))
    if soort == "NIET":
        out += [circle(x + 98, y, 8, 3)]
    return out


def poorten():
    # (A EN B) OF C
    b = [t(40, 95, "A", 24, "start", True), t(40, 175, "B", 24, "start", True), t(40, 295, "C", 24, "start", True),
         line(70, 88, 200, 88), line(70, 168, 200, 168), line(70, 288, 400, 288), line(290, 128, 340, 128),
         poly([(340, 128), (340, 208), (400, 208)]), poly([(490, 248), (580, 248)]), t(600, 256, "Q", 24, "start", True)]
    b += poort(200, 128, "EN") + poort(400, 248, "OF")
    svg("poorten-A-EN-B-OF-C", 660, 340, b)
    # A EN (NIET B)
    b = [t(40, 95, "A", 24, "start", True), t(40, 215, "B", 24, "start", True), line(70, 88, 380, 88), line(70, 208, 160, 208),
         poly([(258, 208), (320, 208), (320, 168), (380, 168)]), line(470, 128, 560, 128), t(580, 136, "Q", 24, "start", True)]
    b += poort(160, 208, "NIET") + poort(380, 128, "EN")
    svg("poorten-A-EN-NIET-B", 640, 280, b)
    # (A OF B) EN C : alarm
    b = [t(30, 95, "A", 24, "start", True), t(30, 175, "B", 24, "start", True), t(30, 295, "C", 24, "start", True),
         line(60, 88, 200, 88), line(60, 168, 200, 168), line(60, 288, 400, 288), line(290, 128, 340, 128),
         poly([(340, 128), (340, 208), (400, 208)]), poly([(490, 248), (580, 248)]), t(600, 256, "Q", 24, "start", True)]
    b += poort(200, 128, "OF") + poort(400, 248, "EN")
    svg("poorten-A-OF-B-EN-C", 660, 340, b)
    # drie losse poorten benoemen
    b = []
    for i, s in enumerate(["EN", "OF", "NIET"]):
        ox = 40 + i * 260
        b += [t(ox + 10, 40, "XYZ"[i], 26, "start", True, PAARS)]
        if s == "NIET":
            b += [line(ox, 130, ox + 60, 130)] + poort(ox + 60, 130, s) + [line(ox + 158, 130, ox + 210, 130)]
        else:
            b += [line(ox, 110, ox + 60, 110), line(ox, 150, ox + 60, 150)] + poort(ox + 60, 130, s) + [line(ox + 150, 130, ox + 210, 130)]
    svg("drie-poorten-XYZ", 800, 220, b)


# ---------------------------------------------------------------------------
# Aanzichten van een blokfiguur (kubusjes op een rooster)
def aanzichten():
    import itertools
    # figuur 1: L-vorm met trapje. (x naar rechts, y naar achter, z omhoog)
    F1 = {(x, y, z) for x in range(3) for y in range(2) for z in range(1)} | {(0, y, 1) for y in range(2)} | {(0, 0, 2)}
    F2 = {(x, y, 0) for x in range(3) for y in range(3)} | {(0, y, 1) for y in range(3)} | {(2, 0, 1), (0, 0, 2), (0, 1, 2)}

    def iso(fig, ox, oy, s=36):
        import math
        cx, cy = math.cos(math.radians(30)) * s, math.sin(math.radians(30)) * s

        def P(x, y, z):
            return (ox + (x - y) * cx, oy + (x + y) * cy - z * s)
        out = []
        for (x, y, z) in sorted(fig, key=lambda c: (-(c[0] + c[1]) * 0 + c[2], c[0] + c[1])):
            pass
        order = sorted(fig, key=lambda c: (c[0] + c[1] + c[2], c[2]))
        # teken van achter naar voor: kijkrichting vanaf voor-rechts? gebruik x+y klein = achter
        order = sorted(fig, key=lambda c: (-(c[0]) - (c[1]) + 0, c[2]))
        order = sorted(fig, key=lambda c: (c[2], -c[1], c[0]))
        order = sorted(fig, key=lambda c: (c[0] - c[1] + c[2] * 0, ))
        # Kijk van links-voor: zichtbare vlakken: boven (z+), voor (y-), rechts (x+)
        def P2(x, y, z):
            return (ox + (x + y * 0.55) * s, oy - (z + y * 0.45) * s)
        out = []
        for (x, y, z) in sorted(fig, key=lambda c: (-c[1], c[2], c[0])):
            top = [P2(x, y, z + 1), P2(x + 1, y, z + 1), P2(x + 1, y + 1, z + 1), P2(x, y + 1, z + 1)]
            front = [P2(x, y, z), P2(x + 1, y, z), P2(x + 1, y, z + 1), P2(x, y, z + 1)]
            right = [P2(x + 1, y, z), P2(x + 1, y + 1, z), P2(x + 1, y + 1, z + 1), P2(x + 1, y, z + 1)]
            for pts, col in [(right, "#b9a2d6"), (top, "#efe6fa"), (front, "#d6c6ec")]:
                out.append("<polygon points='" + " ".join(f"{a:.1f},{b:.1f}" for a, b in pts) + f"' fill='{col}' stroke='{INK}' stroke-width='2' stroke-linejoin='round'/>")
        return out

    def view(fig, kant):
        """Geeft (cellen, diepte) voor VA (voor, kijk langs +y), BA (boven, kijk langs -z), LZA (links, kijk langs +x)."""
        d = {}
        for (x, y, z) in fig:
            if kant == "VA":
                k, dp = (x, z), y
            elif kant == "BA":
                k, dp = (x, y), -z
            else:  # LZA: van links kijken; rechts in beeld = voorkant (y klein)?
                k, dp = (-y, z), x
            if k not in d or dp < d[k]:
                d[k] = dp
        return d

    def teken_view(d, ox, oy, s=30, flipy=False):
        out = []
        xs = [k[0] for k in d]
        ys = [k[1] for k in d]
        minx, maxy = min(xs), max(ys)
        miny = min(ys)

        def pos(a, b):
            if flipy:   # BA: y naar achter = omhoog in beeld
                return ox + (a - minx) * s, oy + (max(ys) - b) * s
            return ox + (a - minx) * s, oy + (maxy - b) * s
        for (a, b2) in d:
            x0, y0 = pos(a, b2)
            out.append(f"<rect x='{x0}' y='{y0}' width='{s}' height='{s}' fill='#ffffff' stroke='none'/>")
        # randen: tussen cel en lege buur of buur met andere diepte
        for (a, b2), dp in d.items():
            x0, y0 = pos(a, b2)
            for (da, db, seg) in [(-1, 0, (x0, y0, x0, y0 + s)), (1, 0, (x0 + s, y0, x0 + s, y0 + s)),
                                  (0, 1, (x0, y0, x0 + s, y0)), (0, -1, (x0, y0 + s, x0 + s, y0 + s))]:
                n = (a + da, b2 + db)
                if n not in d or d[n] != dp:
                    out.append(line(*seg, w=3))
        return out

    for naam, fig in [("figuur-1", F1), ("figuur-2", F2)]:
        # het voorwerp alleen
        b = iso(fig, 120, 300, 60) + [t(60, 360, "voorkant", 18, "start", italic=True), line(60, 345, 220, 345, 2, "#888888")]
        svg(f"aanzichten-{naam}-voorwerp", 460, 380, b)

    # keuzeblad figuur 1: voorwerp + 4 tekeningen A-D (VA, BA, LZA, een foute)
    va = view(F1, "VA")
    ba = view(F1, "BA")
    lza = view(F1, "LZA")
    fout = dict(view(F1, "VA"))
    fout = {(-a, b): v for (a, b), v in fout.items()}  # gespiegeld VA
    b = iso(F1, 80, 280, 50) + [t(40, 330, "voorkant ↓", 18, "start", italic=True)]
    for i, (d, flip) in enumerate([(lza, False), (va, False), (fout, False), (ba, True)]):
        ox = 380 + (i % 2) * 230
        oy = 40 + (i // 2) * 170
        b += [rect(ox - 20, oy - 25, 200, 150, 2, "#999999", "#ffffff", 10), t(ox - 6, oy, "ABCD"[i], 22, "start", True, PAARS)]
        b += teken_view(d, ox + 50, oy + 5, 30, flip)
    svg("aanzichten-figuur-1-keuze", 840, 380, b)

    # figuur 2: de drie aanzichten (voor de verbetering)
    b = []
    for i, (lab, d, flip) in enumerate([("VA", view(F2, "VA"), False), ("LZA", view(F2, "LZA"), False), ("BA", view(F2, "BA"), True)]):
        ox, oy = [(60, 40), (300, 40), (60, 240)][i]
        b += teken_view(d, ox, oy, 40, flip) + [t(ox + 60, oy + 190 if lab != "BA" else oy + 165, lab, 20, bold=True, fill=GROEN)]
    svg("aanzichten-figuur-2-oplossing", 520, 420, b)
    return F1, F2


# ---------------------------------------------------------------------------
def werktekening():
    # plank van een wandkapstok: 600 x 120, 4 haken, 2 gaten Ø8
    s = 1.1
    ox, oy = 60, 90
    L, H = 600 * s, 120 * s
    b = [rect(ox, oy, L, H, 3, INK, "#ffffff")]
    for i in range(4):
        cx = ox + (90 + i * 140) * s
        b += [circle(cx, oy + 70 * s, 10, 2)]
    for gx in (30, 570):
        b += [circle(ox + gx * s, oy + 25 * s, 5, 2), line(ox + gx * s - 9, oy + 25 * s, ox + gx * s + 9, oy + 25 * s, 1, dash="4 3"),
              line(ox + gx * s, oy + 25 * s - 9, ox + gx * s, oy + 25 * s + 9, 1, dash="4 3")]
    # maatlijnen
    y = oy + H + 45
    b += [line(ox, oy + H + 8, ox, y + 8, 1), line(ox + L, oy + H + 8, ox + L, y + 8, 1), line(ox, y, ox + L, y, 1.5),
          f"<polygon points='{ox},{y} {ox+12},{y-5} {ox+12},{y+5}' fill='{INK}'/>",
          f"<polygon points='{ox+L},{y} {ox+L-12},{y-5} {ox+L-12},{y+5}' fill='{INK}'/>", t(ox + L / 2, y - 8, "600", 20)]
    x = ox + L + 40
    b += [line(ox + L + 8, oy, x + 8, oy, 1), line(ox + L + 8, oy + H, x + 8, oy + H, 1), line(x, oy, x, oy + H, 1.5),
          f"<polygon points='{x},{oy} {x-5},{oy+12} {x+5},{oy+12}' fill='{INK}'/>",
          f"<polygon points='{x},{oy+H} {x-5},{oy+H-12} {x+5},{oy+H-12}' fill='{INK}'/>",
          f"<text x='{x+26}' y='{oy+H/2+7}' font-size='20' text-anchor='middle' transform='rotate(-90 {x+26} {oy+H/2+7})'>120</text>"]
    # titelblok
    b += [rect(470, 330, 370, 110, 2), line(470, 365, 840, 365, 1.5), line(470, 400, 840, 400, 1.5), line(650, 365, 650, 440, 1.5),
          t(655, 356, "Wandkapstok – rugplank", 20, bold=True), t(480, 390, "Materiaal: grenen", 17, "start"),
          t(660, 390, "Dikte: 18", 17, "start"), t(480, 427, "Schaal 1:5", 17, "start"), t(660, 427, "Maten in ?", 17, "start"),
          t(60, 60, "Werktekening (vooraanzicht)", 22, "start", True, GROEN)]
    svg("werktekening-kapstok", 900, 460, b)

    # functiedriehoek leeg met vakken 1-4
    b = [f"<polygon points='400,60 120,420 680,420' fill='#ffffff' stroke='{INK}' stroke-width='4'/>"]
    for (x, y, n) in [(400, 40, "1"), (100, 440, "2"), (700, 440, "3"), (400, 300, "4")]:
        b += [rect(x - 75, y - 28, 150, 56, 3, PAARS, "#ffffff", 12), t(x, y + 9, n, 26, bold=True, fill=PAARS)]
    svg("functiedriehoek-leeg", 800, 500, b)


# ---------------------------------------------------------------------------
def etiket():
    W, H = 900, 640
    b = [rect(20, 20, W - 40, H - 40, 3, "#7a5c2e", "#fffdf6", 18), rect(20, 20, W - 40, 80, 0, fill="#7a5c2e", r=18),
         rect(20, 70, W - 40, 30, 0, fill="#7a5c2e"),
         t(W / 2, 72, "KRAKIE – Krokante haverkoekjes met chocolade", 30, bold=True, fill="#ffffff")]
    # zone A: ingrediënten (x 40-470, y 120-300)
    ing = ["Ingrediënten: HAVERvlokken (38 %), TARWEbloem,",
           "suiker, pure chocolade 15 % (suiker, cacaomassa,",
           "cacaoboter, emulgator: SOJAlecithine), palmvet,",
           "BOTER (MELK), EIEREN, rijsmiddel (natrium-",
           "waterstofcarbonaat), zout. Kan sporen bevatten",
           "van HAZELNOTEN."]
    b += [t(40, 140, ing[0], 18, "start")] + [t(40, 166 + 26 * i, s, 18, "start") for i, s in enumerate(ing[1:])]
    b += [t(40, 316, "Allergenen: zie ingrediënten in HOOFDLETTERS.", 16, "start", italic=True)]
    # zone B: voedingswaarde tabel (x 500-860, y 120-330)
    b += [rect(500, 118, 360, 230, 2), t(510, 144, "Voedingswaarde per 100 g", 18, "start", True)]
    rows = [("Energie", "1970 kJ / 470 kcal"), ("Vetten", "21 g"), ("– waarvan verzadigd", "11 g"), ("Koolhydraten", "60 g"),
            ("– waarvan suikers", "27 g"), ("Vezels", "5,5 g"), ("Eiwitten", "7,1 g"), ("Zout", "0,6 g")]
    for i, (a, v) in enumerate(rows):
        yy = 172 + 22 * i
        b += [line(500, yy - 17, 860, yy - 17, 1, "#999999"), t(510, yy, a, 16, "start"), t(850, yy, v, 16, "end")]
    # zone C: bereiding/gebruiksaanwijzing (x 40-470, y 330-430)
    b += [t(40, 350, "Gebruik: lekker bij koffie of thee. Even opwarmen?", 17, "start", True),
          t(40, 374, "Leg de koekjes 3 minuten in een voorverwarmde", 17, "start"),
          t(40, 398, "oven op 150 °C. Niet in de microgolfoven.", 17, "start")]
    # zone D: houdbaarheid (x 500-860, y 365-410)
    b += [rect(500, 368, 360, 46, 2, "#7a5c2e", "#ffffff", 6), t(512, 398, "Ten minste houdbaar tot: zie onderkant doos", 16, "start", True)]
    # zone E: bewaren (x 40-470, y 440-480)
    b += [t(40, 462, "Bewaren: droog en koel, niet in de zon. Na opening", 17, "start"),
          t(40, 486, "goed sluiten en binnen 2 weken opeten.", 17, "start")]
    # zone F: netto (x 500-860 y 430-490)
    b += [t(680, 480, "℮ 300 g", 40, bold=True)]
    # zone G: fabrikant (x 40-560, y 520-590)
    b += [t(40, 548, "Bakkerij De Krokante Haver bv, Industrieweg 12, 3500 Hasselt (fictief)", 16, "start"),
          t(40, 572, "Klantendienst: 011 00 00 00 – www.krakie.be (fictief)", 16, "start")]
    # zone H: nutriscore (x 640-860, y 515-600)
    cols = ["#038141", "#85bb2f", "#fecb02", "#ee8100", "#e63e11"]
    for i, c in enumerate(cols):
        b += [rect(650 + 40 * i, 525 + (0 if i != 3 else -8), 40, 50 + (0 if i != 3 else 16), 0, fill=c),
              t(670 + 40 * i, 560, "ABCDE"[i], 22 if i != 3 else 30, bold=True, fill="#ffffff")]
    b += [t(750, 600, "NUTRI-SCORE", 14, bold=True)]
    svg("etiket-koekjes", W, H, b)


# ---------------------------------------------------------------------------
SC = {"gebeurtenis": "#ffbf00", "uiterlijk": "#9966ff", "beweging": "#4c97ff", "besturen": "#ffab19"}


def blok(x, y, tekst, kleur, breed=None, hoed=False):
    w = breed or max(160, 11 * len(tekst) + 30)
    if hoed:
        d = f"M {x} {y+12} q {w*0.25} -26 {w*0.5} 0 l {w*0.5} 0 l 0 40 l {-w} 0 Z"
        return [f"<path d='M {x} {y+10} c 25 -22 55 -22 80 0 l {w-80} 0 l 0 44 l {-w} 0 Z' fill='{kleur}' stroke='#00000033' stroke-width='1.5'/>",
                t(x + 12, y + 40, tekst, 18, "start", True, "#ffffff")], w
    return [f"<path d='M {x} {y} l 15 0 l 6 7 l 18 0 l 6 -7 l {w-45} 0 l 0 40 l {-(w-45)} 0 l -6 7 l -18 0 l -6 -7 l -15 0 Z' fill='{kleur}' stroke='#00000033' stroke-width='1.5'/>",
            t(x + 12, y + 27, tekst, 18, "start", True, "#ffffff")], w


def script(ox, oy, regels):
    """regels: lijst (tekst, soort, inspring). 'herhaal' opent een C-blok tot ('einde',...)."""
    out = []
    y = oy
    stack = []
    for (tekst, soort, ins) in regels:
        if soort == "einde":
            x0, y0 = stack.pop()
            out.append(f"<path d='M {x0} {y0} l 0 {y-y0+20} l 160 0 l 0 -20' fill='none' stroke='{SC['besturen']}' stroke-width='16'/>")
            y += 24
            continue
        hoed = soort == "gebeurtenis"
        p, w = blok(ox + ins * 20, y, tekst, SC.get(soort, "#4c97ff"), hoed=hoed)
        out += p
        if soort == "besturen":
            stack.append((ox + ins * 20 + 8, y + 40))
        y += 50 if hoed else 42
    return out, y


def scratch():
    sets = {
        "A": [("wanneer op groene vlag wordt geklikt", "gebeurtenis", 0), ("maak grootte 100 %", "uiterlijk", 0),
              ("herhaal 5 keer", "besturen", 0), ("verander grootte met 10", "uiterlijk", 1), ("", "einde", 0),
              ("herhaal 5 keer", "besturen", 0), ("verander grootte met -10", "uiterlijk", 1), ("", "einde", 0)],
        "B": [("wanneer op groene vlag wordt geklikt", "gebeurtenis", 0), ("maak grootte 100 %", "uiterlijk", 0),
              ("herhaal 5 keer", "besturen", 0), ("verander grootte met 10", "uiterlijk", 1), ("", "einde", 0),
              ("herhaal 5 keer", "besturen", 0), ("verander grootte met 10", "uiterlijk", 1), ("", "einde", 0)],
        "C": [("wanneer op groene vlag wordt geklikt", "gebeurtenis", 0), ("maak grootte 100 %", "uiterlijk", 0),
              ("herhaal 5 keer", "besturen", 0), ("verander grootte met 10", "uiterlijk", 1), ("", "einde", 0),
              ("maak grootte 50 %", "uiterlijk", 0)],
        "D": [("wanneer op groene vlag wordt geklikt", "gebeurtenis", 0), ("maak grootte 100 %", "uiterlijk", 0),
              ("herhaal 5 keer", "besturen", 0), ("verander x met 10", "beweging", 1), ("", "einde", 0),
              ("herhaal 5 keer", "besturen", 0), ("verander x met -10", "beweging", 1), ("", "einde", 0)],
    }
    b = []
    for i, (L, r) in enumerate(sets.items()):
        ox = 30 + (i % 2) * 470
        oy = 30 + (i // 2) * 430
        b += [rect(ox - 10, oy - 10, 450, 410, 2, "#bbbbbb", "#f9f9f9", 12), t(ox + 410, oy + 30, L, 28, "middle", True, PAARS)]
        p, _ = script(ox + 10, oy + 20, r)
        b += p
    svg("scratch-groter-kleiner-ABCD", 940, 870, b)

    # speelveld met coördinaten en vier punten
    W, H = 720, 540
    b = [rect(0, 0, W, H, 0, fill="#ffffff")]
    s = 1.5
    cx, cy = W / 2, H / 2
    for gx in range(-240, 241, 40):
        b.append(line(cx + gx * s, 0, cx + gx * s, H, 1 if gx else 2.5, "#cccccc" if gx else "#555555"))
    for gy in range(-180, 181, 40):
        b.append(line(0, cy - gy * s, W, cy - gy * s, 1 if gy else 2.5, "#cccccc" if gy else "#555555"))
    b += [t(W - 10, cy - 8, "x", 20, "end", True), t(cx + 10, 22, "y", 20, "start", True),
          t(cx + 120 * s, cy + 22, "120", 15), t(cx - 120 * s, cy + 22, "-120", 15), t(cx + 6, cy - 80 * s + 5, "80", 15, "start"),
          t(cx + 6, cy + 80 * s + 5, "-80", 15, "start"), t(cx + 200 * s, cy + 22, "200", 15), t(cx + 6, cy - 160 * s + 5, "160", 15, "start")]
    pts = {"P": (120, 80), "Q": (-120, 80), "R": (120, -80), "S": (-120, -80), "T": (200, 160)}
    for L, (x, y) in pts.items():
        b += [circle(cx + x * s, cy - y * s, 18, 3, ORANJE, "#ffffff"), t(cx + x * s, cy - y * s + 7, L, 19, bold=True, fill=ORANJE)]
    svg("scratch-speelveld-PQRST", W, H, b)

    # script met coördinaten
    regels = [("wanneer op groene vlag wordt geklikt", "gebeurtenis", 0), ("ga naar x: 0 y: 0", "beweging", 0),
              ("verander x met 120", "beweging", 0), ("verander y met -80", "beweging", 0)]
    p, y = script(20, 20, regels)
    svg("scratch-script-coordinaten", 460, y + 20, p)

    # debug: bedoeling vierkant tekenen
    regels = [("wanneer op groene vlag wordt geklikt", "gebeurtenis", 0), ("pen neer", "beweging", 0),
              ("herhaal 4 keer", "besturen", 0), ("neem 100 stappen", "beweging", 1), ("draai 60 graden", "beweging", 1), ("", "einde", 0)]
    p, y = script(20, 20, regels)
    svg("scratch-script-vierkant-fout", 460, y + 20, p)


# ---------------------------------------------------------------------------
def grafiek_insecten():
    data = [("bijen", 52), ("vlinders", 47), ("kevers", 31), ("libellen", 12), ("sprinkhanen", 38)]
    W, H = 760, 420
    b = [t(W / 2, 34, "Aandeel soorten dat achteruitgaat, per groep insecten", 22, bold=True),
         t(W / 2, 58, "(verzonnen cijfers voor deze oefening)", 16, italic=True)]
    x0, y0, hmax = 110, 360, 260
    for p in range(0, 61, 10):
        yy = y0 - p / 60 * hmax
        b += [line(x0, yy, W - 30, yy, 1, "#dddddd"), t(x0 - 10, yy + 6, f"{p} %", 15, "end")]
    for i, (n, v) in enumerate(data):
        x = x0 + 30 + i * 120
        h = v / 60 * hmax
        b += [rect(x, y0 - h, 70, h, 2, GROEN, "#8fb573"), t(x + 35, y0 - h - 8, f"{v} %", 17, bold=True), t(x + 35, y0 + 24, n, 17)]
    b += [line(x0, y0, W - 30, y0, 2.5), line(x0, y0, x0, 80, 2.5)]
    svg("grafiek-insecten", W, H, b)


def riemen():
    b = []
    for i, gekruist in enumerate([False, True]):
        ox = 40 + i * 430
        b += [rect(ox - 20, 20, 400, 260, 2, "#999999", "#ffffff", 12), t(ox, 52, "AB"[i], 24, "start", True, PAARS)]
        a, c = (ox + 100, 160), (ox + 280, 160)
        b += [circle(a[0], a[1], 60, 3, INK, "#f4ecd8"), circle(c[0], c[1], 40, 3, INK, "#f4ecd8"), circle(a[0], a[1], 6, 2, fill=INK), circle(c[0], c[1], 6, 2, fill=INK)]
        if not gekruist:
            b += [line(a[0], a[1] - 60, c[0], c[1] - 40, 4), line(a[0], a[1] + 60, c[0], c[1] + 40, 4)]
        else:
            b += [line(a[0] + 10, a[1] - 59, c[0] - 8, c[1] + 39, 4), line(a[0] + 10, a[1] + 59, c[0] - 8, c[1] - 39, 4)]
        b += [t(a[0], a[1] + 90, "drijver", 17), t(c[0], c[1] + 70, "volger", 17),
              f"<path d='M {a[0]-30} {a[1]-30} A 42 42 0 0 1 {a[0]+30} {a[1]-30}' fill='none' stroke='{ORANJE}' stroke-width='4' marker-end='url(#pijl)'/>"]
    b.insert(0, f"<defs><marker id='pijl' markerWidth='10' markerHeight='10' refX='5' refY='5' orient='auto'><path d='M0,0 L10,5 L0,10 Z' fill='{ORANJE}'/></marker></defs>")
    svg("riemoverbrenging-AB", 880, 300, b)


def main():
    schemas()
    poorten()
    aanzichten()
    werktekening()
    etiket()
    scratch()
    grafiek_insecten()
    riemen()
    print("tekeningen ->", os.path.normpath(UIT))


if __name__ == "__main__":
    main()
