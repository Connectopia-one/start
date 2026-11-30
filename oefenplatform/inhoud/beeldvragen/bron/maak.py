"""Schrijft alle beelden en de koppeling.

    python3 inhoud/beeldvragen/bron/maak.py

- svg's naar public/beeldvragen/<map>/
- inhoud/beeldvragen/koppeling.json: per importbestand, per hoofdstuk, per
  vraagnummer het pad van het beeld. De bouwscripts van de vakken lezen dat
  bestand (zie lees_koppeling in koppeling.py), zodat een nieuwe bouw de
  beelden nooit kwijtspeelt.
- inhoud/beeldvragen/PRENTEN.md: de lijst van alle beelden met wat erop staat.
"""
import json
import pathlib
import sys

HIER = pathlib.Path(__file__).parent
sys.path.insert(0, str(HIER))
PLATFORM = HIER.parents[2]

VAKKEN = [  # module, importbestand (vanaf inhoud/)
    ("ak_boost", "boost-doorstroom/aardrijkskunde.json"),
    ("ch_boost", "boost-doorstroom/chemie.json"),
    ("bio_boost", "boost-doorstroom/biologie.json"),
    ("fys_boost", "boost-doorstroom/fysica.json"),
    ("nw_boost", "boost-doorstroom/natuurwetenschappen.json"),
    ("gs_boost", "boost-doorstroom/geschiedenis.json"),
    ("ak_spark", "spark/aardrijkskunde.json"),
    ("nw_spark", "spark/natuurwetenschappen.json"),
    ("gs_spark", "spark/geschiedenis.json"),
    ("tk_spark", "spark/techniek.json"),
    ("wi_spark", "spark/wiskunde.json"),
    ("wi_start", "start/wiskunde.json"),
    ("ak_start", "start/aardrijkskunde.json"),
    ("gs_start", "start/geschiedenis.json"),
    ("wt_start", "start/wetenschap-en-techniek.json"),
    ("ec_boost", "boost-doorstroom/economie.json"),
    ("wi_boost", "boost-doorstroom/wiskunde-gevorderd.json"),
    ("kf_boost", "boost-doorstroom/kunstbeschouwing-en-filosofie.json"),
    ("sgw_boost", "boost-doorstroom/sociale-en-gedragswetenschappen.json"),
    ("df_boost", "boost-dubbele-finaliteit/aardrijkskunde.json"),
    ("bio_beyond", "beyond/biologie.json"),
    ("ch_beyond", "beyond/chemie.json"),
    ("fys_beyond", "beyond/fysica.json"),
    ("ak_beyond", "beyond/aardrijkskunde.json"),
    ("wi_beyond", "beyond/wiskunde-gevorderd.json"),
    ("gs_beyond", "beyond/geschiedenis.json"),
    ("st_beyond", "beyond/statistiek.json"),
    ("wb_beyond", "beyond/wiskunde-basis.json"),
    ("ec_beyond", "beyond/economie.json"),
    ("bwr_beyond", "beyond/bedrijfswetenschappen-en-recht.json"),
    ("nw_beyond", "beyond/natuurwetenschappen.json"),
    ("se_beyond", "beyond/samenleving-en-economie.json"),
    ("sgw_beyond", "beyond/sociale-en-gedragswetenschappen.json"),
    ("filo_beyond", "beyond/filosofie-en-recht.json"),
    ("kfb_beyond", "beyond/kunstbeschouwing-en-filosofie.json"),
]


def main():
    import importlib
    koppeling, lijst = {}, ["# Beelden bij gewone vragen", "",
                            "Tekeningen (svg) zijn zelf getekend. Foto's (webp) komen van Wikimedia Commons (publiek domein, CC0, CC BY of CC BY-SA, met naam van de maker) of zijn eigen beelden van Connectopia, gemaakt met AI; de bron staat onder elke foto en hieronder.", ""]
    for modnaam, bestand in VAKKEN:
        if not (HIER / f"{modnaam}.py").exists():
            continue
        mod = importlib.import_module(modnaam)
        doel = PLATFORM / "public" / "beeldvragen" / mod.MAP
        doel.mkdir(parents=True, exist_ok=True)
        namen = {p.naam: p for p in mod.PRENTEN}
        fotos = getattr(mod, "FOTOS", {})
        bronpad = HIER.parent / f"fotobronnen-{mod.MAP}.json"
        bronnen = {b["naam"]: b for b in json.loads(bronpad.read_text(encoding="utf-8"))} if bronpad.exists() else {}
        for p in mod.PRENTEN:
            (doel / f"{p.naam}.svg").write_text(p.tekening(), encoding="utf-8")
        lijst += [f"## {bestand}", ""]
        # Een koppeling met een vierde element hoort bij een ander importbestand
        # van hetzelfde vak, bv. ("Meetkunde", 2, "kubus", "start/wiskunde-meetkunde.json").
        for titel, nr, naam, *ander in mod.KOPPELING:
            best = ander[0] if ander else bestand
            data = json.loads((PLATFORM / "inhoud" / best).read_text(encoding="utf-8"))
            titels = {h["titel"]: h for h in data["hoofdstukken"]}
            vak = koppeling.setdefault(best, {})
            if titel not in titels:
                raise SystemExit(f"Hoofdstuk bestaat niet: {titel}")
            vraag = titels[titel]["vragen"][nr]
            if "/" in naam:
                # Hergebruik van een beeld uit een ander vak, bv. "fysica-boost/sneeuwschoenen".
                gevonden = [e for e in ("svg", "webp") if (PLATFORM / "public" / "beeldvragen" / f"{naam}.{e}").exists()]
                if not gevonden:
                    raise SystemExit(f"Hergebruikt beeld bestaat niet: {naam}")
                vak.setdefault(titel, {})[str(nr)] = f"/beeldvragen/{naam}.{gevonden[0]}"
                lijst.append(f"- {titel}, vraag {nr + 1}: `{naam}.{gevonden[0]}` (hergebruikt uit een ander vak)")
            elif naam in fotos:
                if not (doel / f"{naam}.webp").exists() or naam not in bronnen:
                    raise SystemExit(f"Foto ontbreekt of heeft geen bron: {naam}")
                b = bronnen[naam]
                vak.setdefault(titel, {})[str(nr)] = f"/beeldvragen/{mod.MAP}/{naam}.webp"
                lijst.append(f"- {titel}, vraag {nr + 1}: `{naam}.webp` (foto) — {fotos[naam]}")
                lijst.append(f"  - bron: {b['maker']}, {b['licentie']}, {b['pagina']}")
            else:
                if naam not in namen:
                    raise SystemExit(f"Beeld bestaat niet: {naam}")
                vak.setdefault(titel, {})[str(nr)] = f"/beeldvragen/{mod.MAP}/{naam}.svg"
                lijst.append(f"- {titel}, vraag {nr + 1}: `{naam}.svg` — {namen[naam].wat}")
            lijst.append(f"  - vraag: {vraag['vraag']}")
        ongebruikt = (set(namen) | set(fotos)) - {k[2] for k in mod.KOPPELING}
        if ongebruikt:
            raise SystemExit(f"Beelden zonder vraag: {sorted(ongebruikt)}")
        lijst.append("")
        print(f"{bestand}: {len(mod.PRENTEN)} beelden, {len(mod.KOPPELING)} vragen")
    (HIER.parent / "koppeling.json").write_text(json.dumps(koppeling, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (HIER.parent / "PRENTEN.md").write_text("\n".join(lijst) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
