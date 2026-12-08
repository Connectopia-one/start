"""
Foto's en officiële pictogrammen voor techniek ✨ Spark in examenstijl.

Bron: Kims beeldbank op de stick (E:\\Afbeeldingen lesmateriaal, met bronnen.txt).
Gebruik: python3 techniek_beelden.py <map met de beeldbank>
Schrijft .webp naar public/examenvormen/techniek-spark-examenstijl/.
"""
import os
import sys
from PIL import Image, ImageDraw, ImageFont

HIER = os.path.dirname(os.path.abspath(__file__))
UIT = os.path.join(HIER, "..", "..", "..", "public", "examenvormen", "techniek-spark-examenstijl")
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

# slug -> pad in de beeldbank
FOTO = {
    "ghs-bijtend": "Natuurwetenschappen/Chemie/gevarensymbool-bijtend.png",
    "ghs-gas-onder-druk": "Natuurwetenschappen/Chemie/gevarensymbool-gas-onder-druk.png",
    "ghs-gezondheid": "Natuurwetenschappen/Chemie/gevarensymbool-gezondheid.png",
    "ghs-giftig": "Natuurwetenschappen/Chemie/gevarensymbool-giftig.png",
    "ghs-milieu": "Natuurwetenschappen/Chemie/gevarensymbool-milieu.png",
    "ghs-ontvlambaar": "Natuurwetenschappen/Chemie/gevarensymbool-ontvlambaar.png",
    "ghs-schadelijk": "Natuurwetenschappen/Chemie/gevarensymbool-schadelijk.png",
    "tandwielen-schuin": "Techniek en STEM/tandwielen-schuin.jpg",
    "windturbine": "Techniek en STEM/windturbine-dichtbij.jpg",
    "magneet-ijzervijlsel": "Natuurwetenschappen/Fysica/magneet-ijzervijlsel-1.jpg",
    "zonnepanelen-dak": "Natuurwetenschappen/Fysica/zonnepanelen-dak-1.jpg",
}
# Techniek en STEM/Examenstijl (8/12/2026): slug = bestandsnaam zonder extensie
EX = "Techniek en STEM/Examenstijl/"
for _n in ["ghs-explosief.png", "ghs-oxiderend.png", "elektrische-auto-laadpaal.jpg", "mobilhome-trekt-auto.jpg",
           "kapstok-hout.jpg", "brooddoos.jpg", "broodzak-plastic.jpg", "zuurkool-in-pot.jpg", "verliesstroomschakelaar.jpg",
           "multimeter-digitaal.jpg", "schuifmaat.jpg", "fietsketting-tandwielen.jpg", "beits-of-lak-op-hout.jpg",
           "heggenschaar-elektrisch.jpg", "kerstverlichting-lichtsnoer.jpg",
           "iso-m003-gehoor.png", "iso-m004-veiligheidsbril.png", "iso-m008-veiligheidsschoenen.png", "iso-m009-handschoenen.png",
           "iso-m010-beschermende-kledij.png", "iso-m013-gelaatsscherm.png", "iso-m014-helm.png", "iso-m016-masker.png",
           "iso-m017-ademhaling.png", "iso-w012-elektrische-spanning.png", "iso-w026-accu-laden.png", "symbool-dubbele-isolatie.png",
           "symbool-aarding.png", "groene-punt.png", "mobius-recycleerbaar.png", "kunststofcode-1-PET.png", "kunststofcode-5-PP.png",
           "tidyman-vuilnisbak.png", "glas-vork-voedselveilig.png", "symbool-vaatwasser.png", "symbool-microgolf.png", "symbool-diepvries.png"]:
    FOTO[_n.rsplit(".", 1)[0]] = EX + _n

# samengestelde bladen met letters: naam -> slugs
BLADEN = {
    "pbm-A-tot-I": ["iso-m003-gehoor", "iso-m004-veiligheidsbril", "iso-m008-veiligheidsschoenen", "iso-m009-handschoenen",
                    "iso-m010-beschermende-kledij", "iso-m013-gelaatsscherm", "iso-m014-helm", "iso-m016-masker", "iso-m017-ademhaling"],
    "elektriciteit-A-tot-D": ["iso-w012-elektrische-spanning", "iso-w026-accu-laden", "symbool-dubbele-isolatie", "symbool-aarding"],
    "verpakking-A-tot-H": ["groene-punt", "mobius-recycleerbaar", "kunststofcode-1-PET", "tidyman-vuilnisbak", "glas-vork-voedselveilig",
                           "symbool-microgolf", "symbool-diepvries", "kunststofcode-5-PP"],
    "ghs-negen-A-tot-I": ["ghs-ontvlambaar", "ghs-bijtend", "ghs-giftig", "ghs-milieu", "ghs-schadelijk", "ghs-gezondheid",
                          "ghs-gas-onder-druk", "ghs-explosief", "ghs-oxiderend"],
}

GHS_RIJ = ["ghs-ontvlambaar", "ghs-bijtend", "ghs-giftig", "ghs-milieu", "ghs-schadelijk", "ghs-gezondheid", "ghs-gas-onder-druk"]


def wit(im):
    if im.mode in ("RGBA", "LA", "P"):
        im = im.convert("RGBA")
        bg = Image.new("RGB", im.size, "white")
        bg.paste(im, mask=im.split()[-1])
        return bg
    return im.convert("RGB")


def main(bank):
    os.makedirs(UIT, exist_ok=True)
    geladen = {}
    for slug, pad in FOTO.items():
        p = os.path.join(bank, pad)
        if not os.path.exists(p):
            print("ontbreekt:", p)
            continue
        im = wit(Image.open(p))
        maxb = 420 if p.endswith(".png") else 900
        im.thumbnail((maxb, maxb))
        im.save(os.path.join(UIT, slug + ".webp"), quality=86)
        geladen[slug] = im
    # rij van 7 GHS-pictogrammen met letters A-G
    if all(s in geladen for s in GHS_RIJ):
        s = 180
        blad = Image.new("RGB", (len(GHS_RIJ) * (s + 20) + 20, s + 80), "white")
        d = ImageDraw.Draw(blad)
        f = ImageFont.truetype(FONT, 30)
        for i, slug in enumerate(GHS_RIJ):
            im = geladen[slug].copy()
            im.thumbnail((s, s))
            x = 20 + i * (s + 20)
            blad.paste(im, (x, 10))
            d.text((x + s / 2, s + 45), "ABCDEFG"[i], fill="#5e2d91", font=f, anchor="mm")
        blad.save(os.path.join(UIT, "ghs-zeven-A-tot-G.webp"), quality=88)
    for naam, slugs in BLADEN.items():
        if not all(x in geladen for x in slugs):
            print("blad onvolledig:", naam)
            continue
        s, per = 170, 5 if len(slugs) > 5 else len(slugs)
        rijen = (len(slugs) + per - 1) // per
        blad = Image.new("RGB", (per * (s + 30) + 30, rijen * (s + 70) + 10), "white")
        d = ImageDraw.Draw(blad)
        f = ImageFont.truetype(FONT, 28)
        for i, slug in enumerate(slugs):
            im = geladen[slug].copy()
            im.thumbnail((s, s))
            x = 30 + (i % per) * (s + 30) + (s - im.width) // 2
            y = 10 + (i // per) * (s + 70) + (s - im.height) // 2
            blad.paste(im, (x, y))
            d.text((30 + (i % per) * (s + 30) + s / 2, 10 + (i // per) * (s + 70) + s + 32), "ABCDEFGHIJ"[i], fill="#5e2d91", font=f, anchor="mm")
        blad.save(os.path.join(UIT, naam + ".webp"), quality=88)
    print(len(geladen), "beelden ->", os.path.normpath(UIT))


if __name__ == "__main__":
    main(sys.argv[1])
