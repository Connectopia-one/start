# -*- coding: utf-8 -*-
"""Prenten voor Frans in Ready (eerste kennismaking, Kim 29/11/2026).

Kim maakte 31 nieuwe prenten met een beeldgenerator (eigen beeld van Connectopia).
De originelen staan in /mnt/project-files/frans-ready/gegenereerd/ (fr-*.png).
Ze krijgen hetzelfde zachte filter als de andere Ready-prenten. De telgroepjes
(fr-tel-*) zetten we zelf samen uit Kims prenten van Ready en Launchpad, met
dezelfde code als bij Launchpad. Andere prenten (kat, hond, huis, ...) staan al
bij Launchpad en worden daar gewoon hergebruikt.

    python3 frans_prent.py"""
import pathlib, sys
from PIL import Image

HIER = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HIER))
sys.path.insert(0, str(HIER.parents[1] / "launchpad" / "bron"))
import foto as F  # noqa: E402
import lpprent as LPP  # noqa: E402

FR = pathlib.Path("/mnt/project-files/frans-ready/gegenereerd")
MAP = HIER.parents[2] / "public" / "examenvormen" / "ready"
BRON = "eigen beeld Connectopia (Kim, met een beeldgenerator, 29/11/2026)"


def bewaar(naam, im):
    if max(im.size) > 900:
        f = 900 / max(im.size); im = im.resize((round(im.width * f), round(im.height * f)), Image.LANCZOS)
    im.save(MAP / f"{naam}.webp", "WEBP", quality=80, method=6)
    b = MAP / "BRONNEN.txt"
    regels = b.read_text(encoding="utf-8").splitlines()
    kop, rest = regels[0], {l.split(": ", 1)[0]: l.split(": ", 1)[1] for l in regels[1:] if ": " in l}
    rest[f"{naam}.webp"] = BRON
    b.write_text(kop + "\n" + "".join(f"{k}: {v}\n" for k, v in sorted(rest.items())), encoding="utf-8")
    return f"/examenvormen/ready/{naam}.webp"


# Prenten zoals ze zijn, met het zachte filter
for p in sorted(FR.glob("fr-*.png")):
    bewaar(p.stem, F.zacht(Image.open(p)))
bewaar("fr-potlood", F.zacht(Image.open(LPP.LP / "lp-potlood.png")))

# Telgroepjes: Launchpad-code, maar opgeslagen bij Ready
LPP.bewaar = bewaar
_laad = LPP.laad


def laad(n, maat=None, knip=False):
    if n.startswith("fr-"):
        oud = LPP.RD; LPP.RD = FR
        try: return _laad(n, maat, knip)
        finally: LPP.RD = oud
    return _laad(n, maat, knip)


LPP.laad = laad
TEL = [("potloden", "lp-potlood", 3), ("appels", "appel", 4), ("gommen", "fr-gom", 5),
       ("schriften", "fr-schrift", 11), ("sterren", "lp-ster", 16), ("ballonnen", "lp-ballon", 17),
       ("bloemen", "lp-bloem", 19), ("potloden", "lp-potlood", 20)]
for naam, bron, n in TEL:
    LPP.groep(f"fr-tel-{naam}-{n}", bron, n)
print("klaar:", len(list(MAP.glob("fr-*.webp"))), "prenten")
