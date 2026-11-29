# -*- coding: utf-8 -*-
"""Zet de pittige hoofdstukken om in importbestanden.

    python3 inhoud/pittig/bron/bouw_pittig.py            # alles
    python3 inhoud/pittig/bron/bouw_pittig.py start_wiskunde

Bij élk hoofdstuk van een vak hoort hier een tweede, moeilijker hoofdstuk met
twintig vragen: "Getallenkennis — pittig" naast "Getallenkennis". Dat kwam er
op 28 september 2026 na een melding van een kind uit de testgroep dat een
leerjaar gesprongen was: "En nog vind ik deze oefeningen te makkelijk. Er
zitten oefeningen in die al een keer eerder in rekenen zijn voorgekomen. En
als een beetje goed geheugen hebt onthoud je de antwoorden."

Twee dingen volgen daaruit, en het script bewaakt ze allebei:

1. Moeilijker mag geen nieuwe leerstof zijn. Alles staat op wat in het gewone
   hoofdstuk al aan bod komt, zodat de leerbundel blijft dekken. De verdieping
   zit in de vraag: twee stappen, omgekeerd redeneren, een veelgemaakte fout
   die juist lijkt, of een besluit dat je zelf moet trekken.
2. Geen enkele vraag mag al ergens in dit niveau staan. Het script legt elke
   vraag naast alle bestaande vragen van hetzelfde niveau en weigert bij een
   herhaling.

Verder weigert het te schrijven bij een vraag zonder uitleg, een antwoord
buiten de opties, een rekenveld dat niet uitkomt, of een patroon waarmee je
zou kunnen gokken (zie inhoud/controleer_patronen.py).
"""
import importlib
import json
import pathlib
import re
import sys

HIER = pathlib.Path(__file__).parent
UIT = HIER.parent
sys.path.insert(0, str(UIT.parent))

from notatie import sluitend, zonder_notatie  # noqa: E402  (pad moet eerst klaarstaan)
INHOUD = UIT.parent
ACHTERVOEGSEL = " — pittig"

# Kim 11/11/2026: hoogbegaafde kinderen zien meteen als het juiste antwoord
# vaak het langste is. Daarom telt elke keer dat het juiste antwoord het
# langste is (geen speling meer) en mag dat hoogstens 30 % van de keren.
SPELING = 0
GRENS_LANGSTE = 0.3
WAAR_ONDER, WAAR_BOVEN = 0.35, 0.65


def getal(waarde):
    """Schrijft een uitgerekende waarde zoals een kind ze zou intypen."""
    if isinstance(waarde, float):
        if abs(waarde - round(waarde)) < 1e-9:
            waarde = round(waarde)
        else:
            waarde = f"{waarde:.10f}".rstrip("0").rstrip(".")
    return str(waarde).replace(".", ",")


def kaal(tekst):
    # de notatie eraf, anders is \(60\,000\) niet hetzelfde getal als 60000
    tekst = zonder_notatie(str(tekst)).replace("\\,", "").replace("\\%", "%")
    return tekst.replace(" ", "").replace("\u00a0", "").replace(".", ",").strip()


def vergelijkbaar(vraag):
    """De vraag zonder opmaak, om herhalingen mee op te sporen."""
    zonder = re.sub(r"\{\{[^}]*\}\}", " ", str(vraag).lower())
    return re.sub(r"[^a-z0-9]+", "", zonder)


def bestaande_vragen():
    """Elke vraag die al ergens in inhoud/ staat, per niveau en met waar ze staat.

    Per niveau, want dezelfde vraagzin in 🧱 Basis en in 🌱 Start is geen
    herhaling voor een kind dat maar één van die twee doet. Binnen hetzelfde
    niveau is ze dat wél, en dat is net wat de melding aankaartte.
    """
    gezien = {}
    for pad in sorted(INHOUD.glob("*/*.json")):
        if pad.parent.name == "pittig":
            continue
        try:
            data = json.loads(pad.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            continue
        if not isinstance(data, dict):
            # bv. beeldvragen/fotobronnen-*.json: een lijst, geen vragen.
            continue
        for h in data.get("hoofdstukken", []):
            niveau = h.get("niveau") or pad.parent.name
            for v in h.get("vragen", []):
                sleutel = (niveau, vergelijkbaar(v.get("vraag", "")))
                gezien.setdefault(sleutel, f"{pad.name} / {h.get('titel')}")
    return gezien


def narekenen(vraag):
    """Rekent het veld reken na tegen het antwoord dat in de vraag staat."""
    if "reken" not in vraag:
        return []
    uitkomst = getal(eval(vraag["reken"]))  # noqa: S307 - eigen bronbestand
    if vraag["type"] == "invultekst":
        verwacht = vraag["antwoord"]
    else:
        verwacht = vraag["opties"][vraag["antwoord"]]
    delen = [kaal(d) for d in str(verwacht).split(" of ")]
    delen += [d.split(None, 1)[0] for d in str(verwacht).split(" of ") if " " in d.strip()]
    # Een teken dat aan het getal vastgeschreven staat (55°, 87,5%) hoort niet
    # bij de berekening; hetzelfde onderscheid maakt components/Quiz.tsx.
    # 55° wordt \(55^{\circ}\): na het weglaten van de notatie blijft er een ^ over
    delen += [d.rstrip("°%€^ ") for d in list(delen)]
    if kaal(uitkomst) not in [kaal(d) for d in delen]:
        return [f"{vraag['vraag'][:60]}: reken geeft {uitkomst}, er staat {verwacht}"]
    return []


EXAMENVORMEN = {"tabel", "keuzelijst", "volgorde", "koppelen", "sorteren", "sleepzin", "hotspot", "open", "tekenen"}
PUBLIEK = UIT.parent.parent / "public"


def plat(vragen):
    """De vragen zonder casusgroepen: elke vraag uit een casus apart."""
    uit = []
    for v in vragen:
        if "casus" in v and "vragen" in v:
            uit += v["vragen"]
        else:
            uit.append(v)
    return uit


def examenvorm(kop, v):
    """Wat er minstens in een vraag van een examenvorm moet staan."""
    m = []
    t = v["type"]
    if t != "open" and t != "tekenen" and not v.get("uitleg"):
        m.append(f"{kop}: geen uitleg")
    if t in ("open", "tekenen") and not v.get("antwoord"):
        m.append(f"{kop}: geen voorbeeldantwoord")
    if t == "tabel":
        if len(v.get("rijen", [])) != len(v.get("antwoord", [])) or len(v.get("rijen", [])) < 3:
            m.append(f"{kop}: tabel met te weinig rijen of antwoorden")
        kol = v.get("kolommen")
        if not kol and len(set(v["antwoord"])) < 2:
            m.append(f"{kop}: alle rijen van de tabel hebben hetzelfde antwoord")
        if kol and any(not (a in kol or (isinstance(a, int) and 0 <= int(a) < len(kol))) for a in v["antwoord"]):
            m.append(f"{kop}: tabelantwoord niet in de kolommen")
        # De import leest een antwoord met enkel cijfers ("630") als kolomnummer.
        if any(isinstance(a, str) and a.strip().isdigit() for a in v["antwoord"]):
            m.append(f"{kop}: tabelantwoord met enkel cijfers: geef het kolomnummer")
    if t == "keuzelijst":
        lijsten = re.findall(r"\[\[([^\]]+)\]\]", v["vraag"])
        if not lijsten or any(l.count("*") != 1 or not l.startswith("*") and "|*" not in l for l in lijsten):
            m.append(f"{kop}: elke keuzelijst heeft precies één juist antwoord met *")
    if t == "sleepzin" and not re.search(r"\[\[[^\]]+\]\]", v["vraag"]):
        m.append(f"{kop}: sleepzin zonder [[woord]]")
    if t == "koppelen" and len({r for _, r in v.get("paren", [])}) < 2:
        m.append(f"{kop}: koppelvraag met te weinig paren")
    if t == "sorteren" and len({k for _, k in v.get("items", [])}) < 2:
        m.append(f"{kop}: sorteervraag gebruikt maar één kolom")
    if t == "volgorde" and len(v.get("opties", [])) < 3:
        m.append(f"{kop}: volgorde met minder dan drie stappen")
    if t == "hotspot" and not v.get("zones"):
        m.append(f"{kop}: klikvraag zonder zones")
    url = v.get("afbeelding_url")
    if url and not (PUBLIEK / url.lstrip("/")).exists() and not v.get("prent_volgt"):
        m.append(f"{kop}: prent {url} bestaat niet")
    return m


def nakijken(module, niveau, titel, vragen, elders, gezien):
    meldingen = []
    for v in plat(vragen):
        kop = f"{titel} / {v['vraag'][:50]}"
        sleutel = (niveau, vergelijkbaar(v["vraag"]))
        if sleutel in gezien:
            meldingen.append(f"{kop}: staat ook in {gezien[sleutel]}")
        elif sleutel in elders:
            meldingen.append(f"{kop}: staat al in {elders[sleutel]}")
        gezien[sleutel] = f"{module} / {titel}"
        if re.search(r"vakfiche|\bfiche\b", json.dumps(v, ensure_ascii=False), re.I):
            meldingen.append(f"{kop}: het woord fiche hoort niet in een vraag")
        if v["type"] in EXAMENVORMEN:
            meldingen += examenvorm(kop, v)
            continue
        if not v.get("uitleg"):
            meldingen.append(f"{kop}: geen uitleg")
        if v["type"] == "meerkeuze":
            opties = v.get("opties") or []
            antw = v["antwoord"] if isinstance(v["antwoord"], list) else [v["antwoord"]]
            if len(opties) < 3:
                meldingen.append(f"{kop}: minder dan drie opties")
            if any(not isinstance(i, int) or i < 0 or i >= len(opties) for i in antw):
                meldingen.append(f"{kop}: antwoord wijst naar een optie die er niet is")
            if len(set(opties)) != len(opties):
                meldingen.append(f"{kop}: twee keer dezelfde optie")
            if isinstance(v["antwoord"], list) and "wiskunde" in module:
                meldingen.append(f"{kop}: bij wiskunde geen meerkeuze met meerdere antwoorden")
        elif v["type"] == "invultekst":
            if not (isinstance(v["antwoord"], str) and v["antwoord"].strip()) and not (isinstance(v["antwoord"], list) and v["antwoord"] and all(isinstance(x, str) and x.strip() for x in v["antwoord"])):
                meldingen.append(f"{kop}: invulantwoord ontbreekt")
            if v.get("opties"):
                meldingen.append(f"{kop}: een invulvraag heeft geen opties")
        elif v["type"] == "waarofniet":
            if not isinstance(v["antwoord"], bool):
                meldingen.append(f"{kop}: waar of niet waar vraagt true of false")
        else:
            meldingen.append(f"{kop}: onbekend type {v['type']}")
        meldingen += narekenen(v)
    return meldingen


def gokpatronen(titel, vragen):
    meldingen = []
    vragen = plat(vragen)
    mk = [v for v in vragen if v["type"] == "meerkeuze"]
    langst = 0
    for v in mk:
        antw = v["antwoord"] if isinstance(v["antwoord"], list) else [v["antwoord"]]
        lengtes = [len(o) for o in (v.get("opties") or [""])]
        # "Geen van deze antwoorden" is bijna altijd de langste optie, en die
        # lengte zegt niets over de inhoud. Zulke opties blijven hier buiten.
        vrij = [i for i, o in enumerate((v.get("opties") or [""])) if not sluitend(o)]
        juist = [i for i in antw if i in vrij]
        anders = [lengtes[i] for i in vrij if i not in antw]
        if juist and anders and min(lengtes[i] for i in juist) > max(anders) + SPELING:
            langst += 1
    if mk and langst > GRENS_LANGSTE * len(mk):
        meldingen.append(
            f"{titel}: bij {langst} van de {len(mk)} meerkeuzevragen is het juiste "
            f"antwoord de langste optie. Maak de andere opties langer."
        )
    wn = [v["antwoord"] for v in vragen if v["type"] == "waarofniet"]
    if wn and not (WAAR_ONDER <= sum(1 for a in wn if a) / len(wn) <= WAAR_BOVEN):
        meldingen.append(
            f"{titel}: {sum(1 for a in wn if a)} van de {len(wn)} waar/niet-waar-vragen is waar."
        )
    return meldingen


def bouw(naam, elders):
    module = importlib.import_module(f"bron.{naam}")
    meldingen = []
    gezien = {}
    hoofdstukken = []
    for titel, vragen in module.HOOFDSTUKKEN:
        vragen = [dict(v) for v in vragen]
        meldingen += nakijken(naam, module.NIVEAU, titel, vragen, elders, gezien)
        meldingen += gokpatronen(titel, vragen)
        aantal = getattr(module, "AANTAL", 20)
        if len(plat(vragen)) != aantal:
            meldingen.append(f"{titel}: {len(plat(vragen))} vragen in plaats van {aantal}")
        for v in vragen:
            v.pop("reken", None)
            v.pop("prent_volgt", None)
            for w in v.get("vragen", []):
                w.pop("prent_volgt", None)
        hoofdstukken.append(
            {
                "titel": titel + ACHTERVOEGSEL,
                "niveau": module.NIVEAU,
                "gratis": False,
                "vragen": vragen,
            }
        )
    if meldingen:
        raise SystemExit(f"{naam} klopt nog niet:\n  - " + "\n  - ".join(meldingen))
    doel = UIT / module.BESTAND
    doel.write_text(
        json.dumps({"hoofdstukken": hoofdstukken}, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    aantal = sum(len(plat(h["vragen"])) for h in hoofdstukken)
    print(f"{doel.name:32} {module.VAK:24} {len(hoofdstukken)} hoofdstukken, {aantal} vragen")


def main():
    sys.path.insert(0, str(UIT))
    elders = bestaande_vragen()
    namen = sys.argv[1:] or sorted(
        p.stem for p in HIER.glob("*.py") if p.stem not in ("bouw_pittig", "__init__")
    )
    for naam in namen:
        bouw(naam, elders)


if __name__ == "__main__":
    main()
