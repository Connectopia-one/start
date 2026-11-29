# -*- coding: utf-8 -*-
"""Leerbundels, oefenbundels en uitlegbladen bij Duits ✨ Spark (1ste en 2de middelbaar).

Een eerste kennismaking met Duits (niveau A1), iets extra van Connectopia en niet
voor de Examencommissie. De bundels lezen de hoofdstukken rechtstreeks uit
`../../spark/bron/duits/`. Zelfde opbouw als maak_latijn_spark.py; in plaats van
vertalen krijgt de oefenbundel invuloefeningen uit de vragen.
"""
import sys, pathlib, re, importlib, html as _html
HIER = pathlib.Path(__file__).parent
sys.path.insert(0, str(HIER))
import bundel
import random
from ready_gemeen import prent_html

LAT = HIER.parent.parent / "spark" / "bron" / "duits"
sys.path.insert(0, str(LAT))

VAK = "Duits"
BOOST = "✨ Spark — 1ste en 2de middelbaar"
EXTRA = "Duits in Spark is iets extra van Connectopia: een eerste kennismaking met Duits voor wie er zin in heeft. Het hoort niet bij de examens van de Examencommissie. Op school begint Duits meestal pas in de 2de graad. Wie verder wil, gaat daarna naar Duits in Boost."
tabel = bundel.tabel
W = "200px"

BUNDELS = {}
OEFENBUNDELS = {}
UITLEGBLADEN = {}

HOE = [
    "Schrijf met potlood, dan kan je gerust iets uitgommen en opnieuw proberen.",
    "Leg de tekst en de uitleg uit je leerbundel naast je.",
    "Lees de Duitse zin hardop. Veel woorden lijken op het Nederlands.",
    "Het antwoordblad zit achteraan. Scheur het eraf voor je begint.",
]


def slug(t):
    import unicodedata
    t = unicodedata.normalize("NFKD", t).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-")


def e(s):
    return _html.escape(s, quote=False)


def papier(t):
    """De inleiding is geschreven voor het scherm (tik op een woord); op papier staan de woorden in de tabel."""
    t = re.sub(r"^Waar gaat het over\? ", "", t)
    t = t.replace("Lees eerst de tekst, tik op een onderstreept woord voor de betekenis.", "Lees eerst de tekst. De moeilijke woorden staan in de tabel na de tekst.")
    t = t.replace("Tik op een onderstreept woord voor de betekenis.", "De moeilijke woorden staan in de tabel na de tekst.")
    t = t.replace("hier helpen de onderstreepte woorden je op weg", "hier helpt de tabel met woorden je op weg")
    return t


def kale_vraag(v):
    """Een keuzevraag met [[*juist|fout]] wordt een zin met het juiste antwoord ingevuld."""
    return re.sub(r"\[\[([^\]]*)\]\]", lambda m: next(x[1:] for x in m.group(1).split("|") if x.startswith("*")), v)


def vertaalparen(M, tekst):
    """Stukjes 'Latijn: vertaling.' uit de uitleg, waarvan het Latijn echt in de tekst staat."""
    plat = re.sub(r"[^a-z ]", "", tekst.lower())
    paren, gezien = [], set()
    for v in M.VRAGEN:
        for m in re.finditer(r"(?:^|(?<=\. ))([A-Z][^:]{10,170}?): ([^.]{6,220}\.)", v.get("uitleg", "")):
            lat, nl = m.group(1).strip(), m.group(2).strip()
            sleutel = re.sub(r"[^a-z ]", "", lat.lower())
            woorden = sleutel.split()
            if len(woorden) < 3 or " ".join(woorden[:3]) not in plat or sleutel in gezien:
                continue
            gezien.add(sleutel)
            paren.append((lat, nl))
    return paren


def uitlegpunten(M):
    punten = []
    for v in M.VRAGEN:
        if v["type"] == "open":
            continue
        u = v.get("uitleg", "").strip()
        if u and u not in punten:
            punten.append(u)
    return punten


mods = sorted(p.stem for p in LAT.glob("s[0-9][0-9]_*.py"))
sys.modules.pop("_b", None)  # Latijn en Beyond hebben een eigen _b; die mag hier niet gebruikt worden
if sys.path[0] != str(LAT):
    sys.path.insert(0, str(LAT))
from prentvragen import PRENT
for m in mods:
    M = importlib.import_module(m)
    prenten = PRENT.get(m, [])
    latijn = True  # Duitse woorden schuin, met lang="de"
    sl = slug(M.TITEL) + "-spark"
    tekst = M.TEKST or ""
    alineas = []
    for a in [x.strip() for x in tekst.split("\n\n") if x.strip()]:
        if len(a) < 60 and not a.startswith("("):
            alineas.append(("p", f"<strong>{e(a)}</strong>"))
        else:
            # Toneeltekst (Plautus, Hrotsvita): elke beurt op een eigen regel.
            h = e(a).replace("\n", "<br>")
            alineas.append(("p", (f'<span lang="de"><em>{h}</em></span>' if latijn else h)))
    woorden = [[f"<em>{e(w['woord'])}</em>" if latijn else e(w["woord"]), e(w["uitleg"])] for w in M.WOORDEN]
    punten = uitlegpunten(M)
    BUNDELS[sl] = dict(
        vak=VAK, niveau=BOOST, titel=M.TITEL,
        # Een lange tekst past niet op één blad: laat die sectie gewoon doorlopen
        # in plaats van ze naar een nieuw blad te duwen (dan blijft blad 1 leeg).
        extra_css="section { break-inside: auto; } section p, section tr { break-inside: avoid; }",
        onder="De uitleg, een Duits tekstje met de woorden erbij, en alles wat je erover moet kunnen.",
        secties=[
            dict(kop="Zo werkt het", blokken=[("kader", "<p>" + e(EXTRA) + "</p>")]
                 + [("p", e(a).replace("\n", "<br>")) for a in M.UITLEG.split("\n\n") if a.strip()]),
            dict(kop="De tekst", blokken=[("p", e(papier(M.INLEIDING)))] + alineas
                 + [("kader", "<p><strong>Bron.</strong> " + e(M.BRON) + "</p>")]),
            dict(kop="Woorden bij de tekst", blokken=[("p", tabel(["Woord", "Betekenis"], woorden))]),
        ] + ([dict(kop="Kijk en leer", blokken=[("p", '<div style="display:flex;flex-wrap:wrap;gap:10px">' + "".join(
                f'<div style="flex:1 1 45%;border:1px solid #e4ded0;border-radius:12px;padding:8px;break-inside:avoid">'
                f'{prent_html(v["afbeelding_url"], "44mm")}<div style="margin-top:6px;text-align:center"><strong lang="de">{e(v["opties"][v["antwoord"]])}</strong></div></div>'
                for v in prenten) + "</div>")])] if prenten else []) + [
            dict(kop="Wat moet je over deze tekst weten?", blokken=[
                ("p", "<ul>" + "".join(f"<li>{e(p)}</li>" for p in punten) + "</ul>")]),
        ],
        onthoud=[e(p.split(". ")[0].rstrip(".") + ".") for p in punten if len(p) > 30][:5],
    )

    # ── oefenbundel
    reeksen, uitleg = [], []
    wl = M.WOORDEN[:12]
    if wl:
        rijen = [wl[i:i + 4] for i in range(0, len(wl), 4)]
        reeksen.append(dict(kop="Woorden", opdracht="Wat betekent het woord in de tekst?",
                            oefeningen=[("rij", [(f"<em>{e(w['woord'])}</em>" if latijn else e(w["woord"]), e(w["uitleg"])) for w in r], None, W) for r in rijen]))
        uitleg.append(dict(aanpak="Zoek het woord op in de tekst en lees de zin errond. Een woord krijgt zijn betekenis pas in zijn zin.",
                           waarom=[None] * len(rijen)))
    invul = [v for v in M.VRAGEN if v["type"] == "invultekst"][:6]
    if invul:
        reeksen.append(dict(kop="Schrijf het in het Duits", opdracht="Vul in of schrijf het Duitse woord.",
                            oefeningen=[("open", e(v["vraag"]), e(v["antwoord"][0] if isinstance(v["antwoord"], list) else v["antwoord"]), 1) for v in invul]))
        uitleg.append(dict(aanpak="Kijk in de uitleg van je leerbundel. Vergeet de hoofdletter niet bij een zelfstandig naamwoord.",
                           waarom=[e(v.get("uitleg", "")) or None for v in invul]))
    if prenten:
        oef = []
        for v in prenten:
            opties = list(v["opties"]); juist = opties[v["antwoord"]]
            random.Random(v["vraag"] + "papier").shuffle(opties)
            oef.append(("kies", f'<div>{prent_html(v["afbeelding_url"], "50mm")}</div>{e(v["vraag"])}', [e(o) for o in opties], opties.index(juist)))
        reeksen.append(dict(kop="Kijk goed naar de prent", opdracht="Kies het juiste Duitse antwoord.", oefeningen=oef))
        uitleg.append(dict(aanpak="Kijk eerst goed naar de prent en zeg in het Nederlands wat je ziet. Zoek dan het Duitse woord.",
                           waarom=[e(v["uitleg"]) for v in prenten]))
    waar = []
    for v in M.VRAGEN:
        if v["type"] == "tabel":
            for st, a in zip(v["rijen"], v["antwoord"]):
                waar.append((st, a, v.get("uitleg", "")))
    if waar:
        waar = waar[:8]
        reeksen.append(dict(kop="Juist of fout?", opdracht="Klopt dit volgens de tekst?",
                            oefeningen=[("waar", e(s), a) for s, a, _ in waar]))
        uitleg.append(dict(aanpak="Zoek de plaats in de tekst waar het over gaat. Klopt één stukje van de zin niet, dan is heel de zin fout.",
                           waarom=[None if a else e(u) for s, a, u in waar]))
    keuzes = [v for v in M.VRAGEN if v["type"] == "keuzelijst"][:4]
    if keuzes:
        reeksen.append(dict(kop="Kies het juiste woord", opdracht="Omcirkel het woord dat in de zin past.",
                            oefeningen=[("open", e(re.sub(r"^Vul aan: ", "", v["vraag"]).replace("[[", "( ").replace("]]", " )").replace("*", "").replace("|", " / ")), e(kale_vraag(re.sub(r"^Vul aan: ", "", v["vraag"]))), 1) for v in keuzes]))
        uitleg.append(dict(aanpak="Kijk naar het onderwerp (ich, du, er) of naar het lidwoord (der, die, das).",
                           waarom=[e(v["uitleg"]) for v in keuzes]))
    opens = [v for v in M.VRAGEN if v["type"] == "open"]
    if opens:
        v = opens[0]
        reeksen.append(dict(kop="Schrijven", opdracht="Antwoord in een paar zinnen.",
                            oefeningen=[("open", e(v["vraag"]), e(v["antwoord"]), 5)]))
        uitleg.append(dict(aanpak=e(v.get("uitleg", "Gebruik de tekst om je antwoord te staven.")), waarom=[None]))
    OEFENBUNDELS["oefenbundel-" + sl] = dict(
        vak=VAK, niveau=BOOST, titel=M.TITEL,
        onder="{aantal} oefeningen op papier, met een antwoordblad achteraan.", hoe=HOE, reeksen=reeksen)
    UITLEGBLADEN["oefenbundel-" + sl] = dict(reeksen=uitleg)

# Ruim op: andere maak_*.py-scripts (Latijn Beyond) hebben hun eigen _b.
sys.modules.pop("_b", None)
while str(LAT) in sys.path:
    sys.path.remove(str(LAT))

if __name__ == "__main__":
    for k, b in BUNDELS.items():
        print(k, sum(len(r["oefeningen"]) for r in OEFENBUNDELS["oefenbundel-" + k]["reeksen"]))
