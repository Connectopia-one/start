"""Kleine grafiekjes naast elkaar in één prent (eigen SVG), voor de
examentraining wiskunde 🌍 Beyond: functies naast hun mogelijke afgeleiden, en
histogrammen naast elkaar. Zelfde tekenwerk als bij wiskunde basis
(beyond_wiskunde_basis_themas/examentraining.py).
"""
import math

DONKER, GROEN, BLAUW, ORANJE, RASTER = "#24331b", "#2f4a22", "#3b6fa0", "#b5651d", "#e7e2d2"


def tekst(x, y, t, grootte=18, kleur=DONKER, vet=True):
    w = ' font-weight="bold"' if vet else ""
    return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{grootte}" text-anchor="middle" fill="{kleur}"{w}>{t}</text>'


def paneel(x0, y0, w, h, f, kleur, label, xr=(-3, 3), yr=(-3, 3), staven=None):
    """Een klein assenstelsel met één kromme of een histogram."""
    d = [f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" rx="10" fill="#ffffff" stroke="#b9b29c" stroke-width="2"/>']
    m = 14
    L, R, T, O = x0 + m, x0 + w - m, y0 + 34, y0 + h - m
    X = lambda x: L + (x - xr[0]) / (xr[1] - xr[0]) * (R - L)
    Y = lambda y: O - (y - yr[0]) / (yr[1] - yr[0]) * (O - T)
    for k in range(math.ceil(xr[0]), math.floor(xr[1]) + 1):
        d.append(f'<line x1="{X(k):.1f}" y1="{T}" x2="{X(k):.1f}" y2="{O}" stroke="{RASTER}"/>')
    for k in range(math.ceil(yr[0]), math.floor(yr[1]) + 1):
        d.append(f'<line x1="{L}" y1="{Y(k):.1f}" x2="{R}" y2="{Y(k):.1f}" stroke="{RASTER}"/>')
    if staven:
        for xs, b, hs in staven:
            d.append(f'<rect x="{X(xs):.1f}" y="{Y(hs):.1f}" width="{X(xs + b) - X(xs):.1f}" height="{Y(0) - Y(hs):.1f}" fill="#cfe0c3" stroke="{GROEN}" stroke-width="2"/>')
        d.append(f'<line x1="{L}" y1="{Y(0):.1f}" x2="{R}" y2="{Y(0):.1f}" stroke="{DONKER}" stroke-width="2"/>')
    else:
        d.append(f'<line x1="{L}" y1="{Y(0):.1f}" x2="{R}" y2="{Y(0):.1f}" stroke="{DONKER}" stroke-width="2"/>')
        d.append(f'<line x1="{X(0):.1f}" y1="{T}" x2="{X(0):.1f}" y2="{O}" stroke="{DONKER}" stroke-width="2"/>')
        d.append(tekst(X(1), Y(0) + 18, "1", 13, vet=False))
        d.append(tekst(X(0) - 10, Y(1) + 5, "1", 13, vet=False))
        # Enkel de stukken binnen het venster tekenen, nooit afvlakken tegen de rand.
        stukken, nu = [], []
        for i in range(801):
            x = xr[0] + (xr[1] - xr[0]) * i / 800
            y = f(x)
            if yr[0] <= y <= yr[1]:
                nu.append(f"{X(x):.1f},{Y(y):.1f}")
            elif nu:
                stukken.append(nu)
                nu = []
        if nu:
            stukken.append(nu)
        for st in stukken:
            d.append(f'<polyline points="{" ".join(st)}" fill="none" stroke="{kleur}" stroke-width="3.5"/>')
    d.append(f'<circle cx="{x0 + 22}" cy="{y0 + 20}" r="15" fill="{kleur}"/>')
    d.append(tekst(x0 + 22, y0 + 26, label, 17, "#fff"))
    return d


