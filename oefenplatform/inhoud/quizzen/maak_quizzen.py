"""
Maakt de quizzen in public/spellen/ uit de bestanden in deze map.
Kim, 8 december 2026.

  python3 inhoud/quizzen/maak_quizzen.py     (vanuit de map oefenplatform)

Elke quiz is een .py-bestand hier met TITEL, KOP, ONDERDELEN en VRAGEN.
Een gewone quiz toont na elke vraag meteen het juiste antwoord en een
uitleg. De examenquiz (wiskunde) werkt zoals op de examencomputer: je
beantwoordt alles, kan vrij heen en weer, en dient op het einde in.
"""
import importlib.util, json, pathlib, sys

HIER = pathlib.Path(__file__).resolve().parent
UIT = HIER.parent.parent / "public" / "spellen"
KLEUREN = ["#2f4a22", "#5e2d91", "#d96e25", "#1f6f8b", "#a8325e", "#7a5a1e", "#c8462a", "#3d7a5e", "#6a4c93", "#8a6d1f", "#2b5c8a"]

QUIZZEN = [
    ("techniek_spark", "techniekquiz-spark", "gewoon"),
    ("aardrijkskunde_spark", "aardrijkskundequiz-spark", "gewoon"),
    ("natuur_spark", "natuurquiz-spark", "gewoon"),
    ("wiskunde_spark_examen", "wiskundequiz-spark-examenstijl", "examen"),
]


def laad(naam):
    spec = importlib.util.spec_from_file_location(naam, HIER / f"{naam}.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def vragen_gewoon(m):
    uit = []
    for v in m.VRAGEN:
        if isinstance(v[2], bool):
            h, s, w, u = v
            uit.append({"h": h, "q": "Juist of fout?", "s": s, "o": ["juist", "fout"], "a": 0 if w else 1, "u": u, "jf": 1})
        else:
            h, q, o, u = v
            assert len(set(o)) == len(o), q
            uit.append({"h": h, "q": q, "o": o, "a": 0, "u": u})
    return uit


def vragen_examen(m):
    uit = []
    for v in m.VRAGEN:
        t = v[0]
        if t == "mk":
            _, h, q, o, u = v
            uit.append({"t": "mk", "h": h, "q": q, "o": o, "a": 0, "u": u})
        elif t == "jf":
            _, h, s, w, u = v
            uit.append({"t": "mk", "h": h, "q": "Juist of fout?", "s": s, "o": ["juist", "fout"], "a": 0 if w else 1, "u": u, "jf": 1})
        else:
            _, h, q, ok, eenheid, u = v
            uit.append({"t": "getal", "h": h, "q": q, "ok": ok, "e": eenheid, "u": u})
    return uit


def controleer(m, vragen):
    n = len(m.ONDERDELEN)
    assert all(0 <= v["h"] < n for v in vragen), m.TITEL
    mk = [v for v in vragen if v.get("o") and not v.get("jf")]
    langst = sum(1 for v in mk if len(v["o"][0]) > max(len(x) for x in v["o"][1:]))
    jf = [v for v in vragen if v.get("jf")]
    print(f"{m.TITEL}: {len(vragen)} vragen, {len(mk)} meerkeuze (juiste langste: {langst}), "
          f"{len(jf)} juist/fout ({sum(1 for v in jf if v['a'] == 0)} juist)")


def main():
    gewoon = (HIER / "sjabloon_quiz.html").read_text()
    examen = (HIER / "sjabloon_examen.html").read_text()
    for naam, slug, soort in QUIZZEN:
        m = laad(naam)
        vragen = vragen_examen(m) if soort == "examen" else vragen_gewoon(m)
        controleer(m, vragen)
        data = {"titel": m.TITEL, "kop": m.KOP, "delen": m.ONDERDELEN, "kleuren": KLEUREN[: len(m.ONDERDELEN)], "Q": vragen}
        html = (examen if soort == "examen" else gewoon)
        html = html.replace("__TITEL__", m.TITEL).replace("__DATA__", json.dumps(data, ensure_ascii=False).replace("</", "<\\/"))
        (UIT / f"{slug}.html").write_text(html)
        print("  ->", slug + ".html")


if __name__ == "__main__":
    main()
