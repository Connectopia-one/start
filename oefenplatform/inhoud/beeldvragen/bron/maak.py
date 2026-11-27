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
]


def main():
    import importlib
    koppeling, lijst = {}, ["# Beelden bij gewone vragen", "",
                            "Tekeningen (svg) zijn zelf getekend. Foto's (webp) komen van Wikimedia Commons (enkel publiek domein of CC0) of zijn eigen beelden van Connectopia, gemaakt met AI; de bron staat onder elke foto en hieronder.", ""]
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
        data = json.loads((PLATFORM / "inhoud" / bestand).read_text(encoding="utf-8"))
        titels = {h["titel"]: h for h in data["hoofdstukken"]}
        vak = koppeling.setdefault(bestand, {})
        lijst += [f"## {bestand}", ""]
        for titel, nr, naam in mod.KOPPELING:
            if titel not in titels:
                raise SystemExit(f"Hoofdstuk bestaat niet: {titel}")
            vraag = titels[titel]["vragen"][nr]
            if naam in fotos:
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
        ongebruikt = (set(namen) | set(fotos)) - {n for _, _, n in mod.KOPPELING}
        if ongebruikt:
            raise SystemExit(f"Beelden zonder vraag: {sorted(ongebruikt)}")
        lijst.append("")
        print(f"{bestand}: {len(mod.PRENTEN)} beelden, {len(mod.KOPPELING)} vragen")
    (HIER.parent / "koppeling.json").write_text(json.dumps(koppeling, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (HIER.parent / "PRENTEN.md").write_text("\n".join(lijst) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
