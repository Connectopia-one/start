"""
Geschiedenis 🌟 Beyond (3de graad, doorstroom en dubbele finaliteit): hoofdstukken in de stijl
van het echte examen van de Examencommissie (vakfiches geschiedenis 3DDO/3DDG/3DU 2027).

Kim, 3 december 2026: het echte examen geschiedenis was veel moeilijker dan de leerstof op het
platform (lange bronnen, zes bronnen tegelijk vergelijken, kaarten interpreteren, open
uitlegvragen). Na Spark en Boost "zeker ook Beyond" (8 december).

Dezelfde vier hoofdstukken komen bij beyond-doorstroom en beyond-dubbele-finaliteit.

Kaarten en grafieken: eigen tekeningen op Natural Earth (publiek domein). Foto's: Wikimedia
Commons en andere open collecties, bron in de uitleg. Prenten in
public/examenvormen/geschiedenis-beyond-examenstijl/.

Draaien: python3 inhoud/beyond/bron/geschiedenis_beyond_examenstijl.py
"""
import json
import os
import re
import sys

HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HIER)
sys.path.insert(0, os.path.join(HIER, "..", "..", "spark", "bron"))
from geschiedenis_examenvormen import tabel, keuze, volgorde, koppel, sorteer, open_, casus, tel  # noqa: E402
from geschiedenis_beyond_bronnendossiers import D as DOSSIERS, V, K  # noqa: E402

UIT = os.path.join(HIER, "..", "geschiedenis-examenstijl.json")
MAP = "/examenvormen/geschiedenis-beyond-examenstijl"
FOUT = "Drie stellingen zijn juist, één is fout. Welke stelling is FOUT?"
AFL = ["Kun je afleiden", "Kun je niet afleiden"]
BRON = json.load(open(os.path.join(HIER, "geschiedenis_beyond_fotobronnen.json"), encoding="utf-8"))


def mk(vraag, juist, fout, uitleg):
    return {"type": "meerkeuze", "vraag": vraag, "opties": [juist] + fout, "antwoord": 0, "uitleg": uitleg}


def prent(naam, vraag):
    vraag["afbeelding_url"] = f"{MAP}/{naam}.webp"
    if naam in BRON:
        vraag["uitleg"] = (vraag.get("uitleg") or "") + f" ({BRON[naam]}.)"
    return vraag


def kaart(naam, vraag):
    vraag["afbeelding_url"] = f"{MAP}/kaart-{naam}.webp"
    return vraag


H = {}

# ---------------------------------------------------------------------------
H["Examenstijl — Kaarten en grafieken lezen"] = [
    kaart("europa-1815", sorteer(
        "Bekijk de kaart van Europa na het Congres van Wenen (1815). Bij welke staat hoorde dit gebied?",
        ["koninkrijk der Nederlanden", "Pruisen", "keizerrijk Oostenrijk", "Rusland"],
        [["Brussel en Antwerpen", "koninkrijk der Nederlanden"], ["het Rijnland (Keulen)", "Pruisen"], ["Lombardije en Venetië", "keizerrijk Oostenrijk"], ["het grootste deel van Polen", "Rusland"], ["Berlijn", "Pruisen"], ["Amsterdam", "koninkrijk der Nederlanden"]],
        "Lees de kleuren in de legende. Het noorden en het zuiden van de Nederlanden werden één koninkrijk. Pruisen kreeg het Rijnland, Oostenrijk Noord-Italië, Rusland het grootste deel van Polen.",
    )),
    kaart("europa-1815", tabel(
        "Bekijk opnieuw de kaart van Europa in 1815. Wat kun je afleiden uit de kaart, en wat niet?",
        [("Frankrijk werd aan de noord- en oostkant omringd door sterkere buren.", "Kun je afleiden"),
         ("Pruisen bestond uit twee delen, met een stuk aan de Rijn.", "Kun je afleiden"),
         ("Italië was in 1815 geen eenheidsstaat.", "Kun je afleiden"),
         ("De Belgen waren ontevreden over koning Willem I.", "Kun je niet afleiden"),
         ("De vorsten wilden nieuwe revoluties voorkomen.", "Kun je niet afleiden")],
        "Een kaart toont grenzen en gebieden. Gevoelens van de bevolking of de bedoelingen van de vorsten staan er niet op; die haal je uit andere bronnen.",
        kolommen=AFL,
    )),
    kaart("europa-1815", mk(
        "Bekijk de kaart. Welke doelstelling van het Congres van Wenen zie je het duidelijkst op deze kaart?",
        "Frankrijk omringen met sterke buurlanden, zoals het koninkrijk der Nederlanden en Pruisen aan de Rijn.",
        ["Elk volk een eigen staat geven.", "Duitsland en Italië verenigen.", "Polen onafhankelijk maken."],
        "Het congres hield geen rekening met het nationalisme: Polen werd verdeeld, Italië en Duitsland bleven verdeeld. Wel kwam er een 'gordel' van sterke staten rond Frankrijk.",
    )),
    kaart("europa-1815", mk(
        "Bekijk opnieuw de kaart. " + FOUT,
        "De Duitse Bond was één staat met één koning.",
        ["De Duitse Bond was een los verbond van Duitse staten, met Oostenrijk en Pruisen erin.", "Wenen ligt in het keizerrijk Oostenrijk.", "Het Ottomaanse Rijk lag op de Balkan."],
        "De Duitse Bond (stippellijn) was een los verbond van 39 staten. Pas in 1871 werd Duitsland één keizerrijk.",
    )),
    kaart("allianties-1914", sorteer(
        "Bekijk de kaart van Europa in 1914. Bij welk kamp hoorde dit land in 1914?",
        ["Triple Entente en bondgenoten", "Centrale mogendheden", "neutraal"],
        [["Frankrijk", "Triple Entente en bondgenoten"], ["Rusland", "Triple Entente en bondgenoten"], ["Duitsland", "Centrale mogendheden"], ["Oostenrijk-Hongarije", "Centrale mogendheden"], ["Italië", "neutraal"], ["België (tot de Duitse inval)", "neutraal"]],
        "Frankrijk, Rusland en het Verenigd Koninkrijk vormden de Triple Entente. Duitsland en Oostenrijk-Hongarije waren de Centrale mogendheden. Italië hoorde bij de Driebond, maar bleef in 1914 neutraal en koos in 1915 de kant van de Entente.",
    )),
    kaart("allianties-1914", mk(
        "Bekijk de kaart van 1914. Waarom vreesde Duitsland een oorlog op twee fronten?",
        "Duitsland lag tussen Frankrijk in het westen en Rusland in het oosten, die bondgenoten waren.",
        ["Duitsland grensde aan de Atlantische Oceaan.", "Italië en Oostenrijk-Hongarije waren vijanden van Duitsland.", "België was een bondgenoot van Frankrijk."],
        "Daarom maakte Duitsland het Schlieffenplan: eerst snel Frankrijk verslaan via België, dan Rusland.",
    )),
    kaart("allianties-1914", keuze(
        "Bekijk opnieuw de kaart. De aanslag op Frans Ferdinand gebeurde in [[*Sarajevo|Belgrado|Wenen]], in [[*Bosnië, toen een deel van Oostenrijk-Hongarije|Servië|het Ottomaanse Rijk]]. Oostenrijk-Hongarije verklaarde daarna de oorlog aan [[*Servië|Italië|Frankrijk]]. Omdat [[*Rusland|het Verenigd Koninkrijk|Italië]] Servië steunde, werd een plaatselijk conflict een Europese oorlog.",
        "Het netwerk van bondgenootschappen maakte van een conflict op de Balkan een wereldoorlog.",
    )),
    kaart("allianties-1914", tabel(
        "Bekijk de kaart van 1914. Wat kun je afleiden uit de kaart, en wat niet?",
        [("België lag tussen Duitsland en Frankrijk.", "Kun je afleiden"),
         ("Servië grensde aan Oostenrijk-Hongarije.", "Kun je afleiden"),
         ("Duitsland viel België binnen in augustus 1914.", "Kun je niet afleiden"),
         ("Het Ottomaanse Rijk koos later de kant van de Centrale mogendheden.", "Kun je afleiden"),
         ("Duitsland was alleen schuldig aan de oorlog.", "Kun je niet afleiden")],
        "De legende vermeldt het Ottomaanse Rijk 'vanaf november 1914'. De inval in België en de schuldvraag staan niet op de kaart.",
        kolommen=AFL,
    )),
    kaart("afrika-1914", sorteer(
        "Bekijk de kaart van Afrika in 1914. Welke Europese macht bestuurde dit gebied?",
        ["Brits", "Frans", "Duits", "Belgisch", "Portugees", "Italiaans"],
        [["Zuid-Afrika", "Brits"], ["Algerije en de Sahara", "Frans"], ["Namibië", "Duits"], ["Congo", "Belgisch"], ["Angola en Mozambique", "Portugees"], ["Libië", "Italiaans"]],
        "Groot-Brittannië en Frankrijk hadden de grootste koloniale rijken in Afrika. België had één, maar zeer grote kolonie: Congo (Belgisch sinds 1908).",
    )),
    kaart("afrika-1914", mk(
        "Bekijk de kaart van Afrika in 1914. " + FOUT,
        "Duitsland had geen enkele kolonie in Afrika.",
        ["Bijna heel Afrika was in 1914 verdeeld onder Europese landen.", "Frankrijk bestuurde een groot deel van West- en Noord-Afrika.", "Ethiopië en Liberia waren onafhankelijk."],
        "Duitsland had onder meer kolonies in het huidige Namibië, Tanzania, Kameroen en Togo. Na de Eerste Wereldoorlog verloor het die allemaal.",
    )),
    kaart("afrika-1914", tabel(
        "Bekijk opnieuw de kaart van Afrika in 1914. Wat kun je afleiden uit de kaart, en wat niet?",
        [("De Britse gebieden liepen bijna van Egypte tot Zuid-Afrika.", "Kun je afleiden"),
         ("Veel grenzen zijn rechte lijnen.", "Kun je afleiden"),
         ("De kolonisatie was voor Europa winstgevend.", "Kun je niet afleiden"),
         ("Afrikanen werden gedwongen om rubber te verzamelen.", "Kun je niet afleiden"),
         ("Congo grensde aan gebieden van vier verschillende Europese landen.", "Kun je afleiden")],
        "Congo grensde aan Franse, Britse, Duitse en Portugese gebieden. Winst en dwangarbeid staan niet op de kaart: daarvoor heb je andere bronnen nodig.",
        kolommen=AFL,
    )),
    kaart("afrika-1914", mk(
        "De grenzen van veel Afrikaanse staten van vandaag zijn dezelfde als op deze kaart van 1914. Welk gevolg had dat na de onafhankelijkheid?",
        "Binnen één staat leefden vaak volkeren die weinig met elkaar te maken hadden, en sommige volkeren waren over meerdere staten verdeeld. Dat leidde soms tot conflicten.",
        ["Alle Afrikaanse staten hadden meteen één taal.", "De grenzen werden in 1960 allemaal veranderd.", "Er waren nooit grensconflicten in Afrika."],
        "De Afrikaanse Unie besloot in 1964 de koloniale grenzen te behouden, om nog meer oorlogen te vermijden. Dat is een onbedoeld gevolg op lange termijn van de Conferentie van Berlijn.",
    )),
    kaart("nsdap-grafiek", tabel(
        "Bekijk de grafiek met de stemmen voor de NSDAP en het aantal werklozen in Duitsland. Wat kun je afleiden uit de grafiek, en wat niet?",
        [("De NSDAP groeide sterk tussen 1928 en juli 1932.", "Kun je afleiden"),
         ("De NSDAP haalde nooit meer dan de helft van de stemmen.", "Kun je afleiden"),
         ("In november 1932 verloor de NSDAP stemmen.", "Kun je afleiden"),
         ("Alle werklozen stemden voor de NSDAP.", "Kun je niet afleiden"),
         ("Hitler werd in januari 1933 kanselier.", "Kun je niet afleiden")],
        "De grafiek toont twee reeksen naast elkaar, maar niet wie op wie stemde. Dat twee cijfers samen stijgen, bewijst nog geen oorzaak. Uit onderzoek naar kiezers blijkt dat veel werklozen eerder communistisch stemden.",
        kolommen=AFL,
    )),
    kaart("nsdap-grafiek", mk(
        "Bekijk de grafiek. Welk verband tussen de economische crisis en de NSDAP is het best onderbouwd?",
        "De grote groei van de NSDAP viel samen met de economische crisis na 1929: de crisis is een belangrijke oorzaak, maar niet de enige.",
        ["De werkloosheid was de enige oorzaak van de opkomst van Hitler.", "De NSDAP was al groot vóór de crisis van 1929.", "De werkloosheid daalde terwijl de NSDAP groeide."],
        "In 1928, vóór de crisis, haalde de NSDAP nauwelijks 2,6 %. Andere oorzaken: wrok over Versailles, angst voor het communisme, propaganda en een zwakke democratie.",
    )),
    kaart("rubber-grafiek", mk(
        "Bekijk de grafiek van de rubberuitvoer uit Congo-Vrijstaat. Welke conclusie is het best onderbouwd?",
        "De uitvoer van rubber steeg tussen 1890 en 1901 enorm, van ongeveer 100 naar ongeveer 6000 ton.",
        ["De uitvoer daalde tussen 1890 en 1901.", "De grafiek toont hoeveel Congolezen stierven.", "Rubber was in 1890 het belangrijkste product van Congo."],
        "Een grafiek toont alleen de cijfers die gemeten zijn. Om te weten hoe die rubber verzameld werd (dwangarbeid, gijzelingen), heb je andere bronnen nodig, zoals het rapport van Casement.",
    )),
]


# ---------------------------------------------------------------------------
def dossier(d):
    delen = [f"Historische vraag: {d['titel']}", d["context"]]
    prent_van = {}
    for b in d["bronnen"]:
        n = int(b["kop"].split()[-1])
        kop = f"{b['kop']}. {b['meta']}"
        if "beeld" in b:
            prent_van[n] = b["beeld"].rsplit(".", 1)[0].lower()
        if "kaart" in b:
            prent_van[n] = "kaart-" + b["kaart"].replace("_", "-")
        if b.get("tekst"):
            delen.append(kop + "\n“" + b["tekst"] + "”" + (" (De afbeelding staat bij een vraag over deze bron.)" if "beeld" in b else ""))
        else:
            delen.append(kop + " (De afbeelding staat bij de vraag over deze bron.)")
    getoond = set()

    def zet_prent(vraag, n):
        naam = prent_van[n]
        vraag["afbeelding_url"] = f"{MAP}/{naam}.webp"
        vraag["vraag"] = f"De afbeelding is bron {n}. " + vraag["vraag"]
        if naam in BRON:
            vraag["uitleg"] = (vraag.get("uitleg") or "") + f" ({BRON[naam]}.)"
        getoond.add(n)

    def met_prent(vraag):
        nrs = set(int(x) for x in re.findall(r"bron (\d)", vraag["vraag"], re.I))
        kaarten = [n for n, naam in prent_van.items() if naam.startswith("kaart-")]
        if len(nrs) == 1 and (n := nrs.pop()) in prent_van:
            zet_prent(vraag, n)
        elif not nrs and kaarten and re.search(r"\b(kaart|grafiek)\b", vraag["vraag"], re.I):
            zet_prent(vraag, kaarten[0])
        return vraag

    lijst = list(d["vragen"])
    if d["nr"] in V:
        lijst.insert(len(lijst) - 1, ("sleep", "Vergelijk de bronnen twee aan twee. Bevestigen ze elkaar of spreken ze elkaar tegen over dit punt?", K, V[d["nr"]]))
    vragen = []
    for q in lijst:
        if isinstance(q[-1], dict):
            q = q[:-1]
        soort = q[0]
        if soort == "mc":
            v = mk(q[1], q[2][0], q[2][1:], "Juist: " + q[2][0] + " Kijk altijd wie de bron maakte, wanneer en waarom.")
        elif soort == "dd":
            juist = [m.split("|")[0] for m in re.findall(r"\{([^}]*)\}", q[2])]
            zin = re.sub(r"\{([^}]*)\}", lambda m: "[[*" + m.group(1) + "]]", q[2])
            v = keuze(q[1] + " " + zin if not q[1].startswith("Kies") else zin, "Juist: " + ", ".join(juist) + ".")
        elif soort == "sleep":
            rijen = [(r, q[2][i]) for r, i in q[3]]
            v = tabel(q[1], rijen, " ".join(f"{r}: {q[2][i]}." for r, i in q[3]), kolommen=list(q[2]))
        elif soort == "volgorde":
            v = volgorde(q[1], list(q[2]), "Juiste volgorde: " + " → ".join(q[2]) + ".")
        elif soort == "open":
            model = " ".join(c.rsplit(" (", 1)[0] for c in q[3])
            punten = " ".join(f"• {c}" for c in q[3])
            v = open_(q[1] + f" ({q[2]} punten)", model,
                      ["Standpunt: ...", "Argument 1 (bron ...): ...", "Argument 2 (bron ...): ...", "Betrouwbaarheid / waarom schrijft de maker zo: ..."],
                      uitleg="Zo verdeel je de punten: " + punten)
        else:
            raise ValueError(soort)
        vragen.append(met_prent(v))
    for n in sorted(set(prent_van) - getoond):
        vrij = [v for v in vragen if "afbeelding_url" not in v]
        doel = next((v for v in vrij if v["type"] != "open" and str(n) in re.findall(r"bron (\d)", v["vraag"] + " ".join(v.get("rijen", [])), re.I)), None)
        doel = doel or next((v for v in vrij if v["type"] == "open"), None)
        if doel:
            zet_prent(doel, n)
    return casus("\n\n".join(delen), vragen)


H["Examenstijl — Bronnen vergelijken"] = [dossier(d) for d in DOSSIERS]

# ---------------------------------------------------------------------------
STAP3 = "Stap 3 van het stappenplan: bepaal het onderwerp, het doelpubliek en de bedoeling."
H["Examenstijl — Kunst en beeldvorming"] = [
    prent("romantiek-friedrich", mk(
        "Dit is 'De wandelaar boven de nevelzee' van Caspar David Friedrich (± 1818). Tot welke kunststroming behoort dit werk?",
        "romantiek: gevoel, de grootsheid van de natuur en de eenzame mens",
        ["realisme: het harde leven van gewone arbeiders", "impressionisme: losse toetsen en het vluchtige licht", "kubisme: vormen in geometrische vlakken"],
        "De romantiek (± 1800 – 1850) reageerde op de Verlichting: niet de rede, maar gevoel, verbeelding en het overweldigende van de natuur staan centraal.",
    )),
    prent("delacroix-vrijheid", keuze(
        "Dit is 'De Vrijheid leidt het volk' van Eugène Delacroix, geschilderd na de Julirevolutie van 1830 in Parijs. " + STAP3 + " Onderwerp: [[*een revolutie, met de Vrijheid als vrouw met de Franse vlag|een veldslag van Napoleon|het leven op het platteland]]. De vrouw is een [[*allegorie|portret van een echte vrouw|heilige]]. Bedoeling: [[*de revolutie en de vrijheid verheerlijken|de koning eren|de kijker informeren over mode]]. Het werk hoort bij de [[*romantiek|barok|popart]], omdat het vooral [[*emoties en idealen|wetenschappelijke feiten|geometrische vormen]] wil oproepen.",
        "Delacroix toont mensen uit verschillende standen samen op de barricade. De Franse driekleur en de Vrijheid als vrouw maken er een symbool van liberalisme en nationalisme van.",
    )),
    prent("realisme-courbet", mk(
        "Dit zijn 'De steenkappers' van Gustave Courbet (1849). Waarom hoort dit werk bij het realisme?",
        "Courbet schildert gewone arbeiders bij hun zware werk, zonder het mooier te maken.",
        ["Courbet schildert een heilige in de hemel.", "Courbet schildert alleen vlakken en lijnen.", "Courbet toont een droomwereld vol gevoel."],
        "Het realisme (± 1850) koos bewust voor het dagelijkse leven van gewone mensen, ook het harde. Dat paste bij de aandacht voor de sociale kwestie.",
    )),
    prent("millet-arenleesters", keuze(
        "Dit zijn 'De arenleesters' van Jean-François Millet (1857). Drie arme vrouwen rapen de aren op die na de oogst blijven liggen. Op de achtergrond zie je de grote oogst van de [[*rijke boer|koning|kerk]]. Het werk hoort bij het [[*realisme|impressionisme|kubisme]]. Veel rijke Parijzenaars vonden het schilderij gevaarlijk, omdat het [[*de armoede en de ongelijkheid toonde|de koning bespotte|te abstract was]].",
        "Millet toont het contrast tussen arm en rijk op het platteland. In de tijd na de revolutie van 1848 leek dat voor sommigen een politieke boodschap.",
    )),
    prent("impressionisme-monet", tabel(
        "Dit is 'Impressie, opkomende zon' van Claude Monet (1872). Aan dit werk dankt het impressionisme zijn naam. Welke kenmerken van het impressionisme zie je?",
        [("losse, zichtbare penseelstreken", True), ("aandacht voor het licht op een bepaald moment", True), ("scherpe lijnen en veel details", False), ("buiten geschilderd, met een indruk van het moment", True), ("een religieus of mythologisch onderwerp", False)],
        "De impressionisten schilderden buiten (en plein air), snel en met losse toetsen, om de indruk van licht en kleur vast te leggen. De tube verf en de trein naar de kust maakten dat mogelijk.",
        kolommen=["kenmerk", "geen kenmerk"],
    )),
    prent("expressionisme-munch", mk(
        "Dit is 'De Schreeuw' van Edvard Munch (1893). Wat wil de kunstenaar vooral tonen?",
        "een innerlijk gevoel van angst, met vervormde vormen en felle kleuren",
        ["een zo juist mogelijke foto van een brug in Oslo", "de schoonheid van de natuur bij zonsondergang", "een wetenschappelijke studie van het licht"],
        "Munch is een voorloper van het expressionisme: de kunstenaar drukt zijn eigen gevoelens uit, en vervormt daarvoor de werkelijkheid.",
    )),
    prent("artnouveau-mucha", keuze(
        "Dit is een affiche van Alfons Mucha (1896) voor JOB, een merk van sigarettenpapier. " + STAP3 + " Doelpubliek: [[*kopers in de stad|soldaten aan het front|monniken]]. Bedoeling: [[*reclame maken|een revolutie steunen|informeren over gezondheid]]. Je herkent de [[*art nouveau|barok|popart]] aan de [[*sierlijke, golvende lijnen en motieven uit de natuur|rechte lijnen en primaire kleuren|donkere kleuren en scherpe hoeken]].",
        "Art nouveau (± 1890 – 1910) gebruikte golvende lijnen, bloemen en lange haren, ook in architectuur (Victor Horta in Brussel) en in reclame.",
    )),
    prent("kubisme-gris", mk(
        "Dit is een portret van Pablo Picasso door Juan Gris (1912). Tot welke kunststroming behoort het?",
        "kubisme: het onderwerp wordt opgedeeld in geometrische vlakken, van verschillende kanten tegelijk bekeken",
        ["impressionisme: losse toetsen en licht", "realisme: een getrouwe weergave van de werkelijkheid", "romantiek: gevoel en natuur"],
        "Picasso en Braque begonnen rond 1907 met het kubisme. Gris werkte in Parijs met hen samen.",
    )),
    prent("abstract-kandinsky", mk(
        "Dit is 'Compositie VII' van Wassily Kandinsky (1913). Wat is het belangrijkste kenmerk van abstracte kunst?",
        "Het werk stelt niets herkenbaars voor: kleuren, lijnen en vormen staan op zichzelf.",
        ["Het werk toont een landschap zo juist mogelijk.", "Het werk vertelt een verhaal uit de Bijbel.", "Het werk is een reclameaffiche."],
        "Kandinsky wilde met kleur en vorm een gevoel opwekken, zoals muziek dat doet zonder woorden.",
    )),
    prent("abstract-mondriaan", sorteer(
        "Bekijk deze compositie van Piet Mondriaan (1930). Bij welke kunststroming hoort dit kenmerk het best?",
        ["romantiek", "realisme", "impressionisme", "abstracte kunst"],
        [["alleen rechte lijnen en de primaire kleuren rood, geel en blauw", "abstracte kunst"], ["het licht van een moment, met losse toetsen", "impressionisme"], ["de grootse natuur en het gevoel van de mens", "romantiek"], ["het zware werk van gewone arbeiders", "realisme"]],
        "Mondriaan zocht een zuivere, universele kunst met alleen horizontale en verticale lijnen en primaire kleuren.",
    )),
    prent("justitiepaleis-brussel", mk(
        "Het Justitiepaleis in Brussel (architect Joseph Poelaert, 1866 – 1883) was een van de grootste gebouwen van de 19de eeuw. Voor de bouw werd een deel van de Marollen afgebroken. Welke bedoeling had dit gebouw vooral?",
        "De macht en de rijkdom van de jonge Belgische staat tonen.",
        ["Arbeiders goedkope woningen geven.", "Een kerk bouwen voor de Marollen.", "Een museum voor moderne kunst bouwen."],
        "Onder Leopold II liet België grote monumenten bouwen. De inwoners van de Marollen moesten wijken: 'architect' werd er een scheldwoord.",
    )),
    prent("remember-belgium", keuze(
        "Deze Britse affiche uit 1915 zegt 'Remember Belgium – Enlist today' (Denk aan België – Neem vandaag dienst). Ze toont een Britse soldaat, een vluchtende vrouw met een kind en een brandend dorp. Doelpubliek: [[*Britse mannen|Duitse soldaten|Belgische kinderen]]. Bedoeling: [[*mannen overtuigen om soldaat te worden|vrede sluiten met Duitsland|informeren over de landbouw]]. Het is een voorbeeld van [[*oorlogspropaganda|neutrale berichtgeving|reclame voor een merk]].",
        "De Duitse inval in het neutrale België en de geweldplegingen tegen burgers werden in Groot-Brittannië sterk gebruikt om vrijwilligers te werven.",
    )),
    prent("culturele-revolutie-affiche", mk(
        "Deze Chinese affiche uit 1968 toont Mao boven een menigte met het Rode Boekje. Welk kenmerk van een totalitaire staat herken je?",
        "personencultus: de leider wordt als een bijna heilige figuur vereerd",
        ["vrije verkiezingen met meerdere partijen", "een onafhankelijke pers", "scheiding der machten"],
        "Tijdens de Culturele Revolutie (1966 – 1976) zetten Mao en de Rode Gardes de bevolking op tegen 'vijanden' in de partij, de scholen en de cultuur.",
    )),
    prent("bestorming-bastille", tabel(
        "Deze tekening van Jean-Pierre Houël toont de bestorming van de Bastille in Parijs (14 juli 1789). Welke uitspraak gaat over de gebeurtenis, en welke over de herinnering eraan?",
        [("Parijzenaars namen een gevangenis in die symbool stond voor de macht van de koning.", "over de gebeurtenis"), ("Sinds 1880 is 14 juli de nationale feestdag van Frankrijk.", "over de herinnering"), ("De bestorming wordt vandaag gezien als het begin van de moderne tijd.", "over de herinnering"), ("Er zaten maar zeven gevangenen in de Bastille.", "over de gebeurtenis")],
        "Een gebeurtenis en de betekenis die men er later aan geeft, zijn twee verschillende dingen. Periodisering en herdenkingen zijn keuzes van later.",
        kolommen=["over de gebeurtenis", "over de herinnering"],
    )),
    tabel(
        "Historische beeldvorming. Welke historische redeneerwijze gebruik je? Kruis aan.",
        [("Je vergelijkt hoe een Belgisch en een Congolees schoolboek de onafhankelijkheid van 1960 beschrijven.", "meerdere perspectieven hanteren"),
         ("Je toont dat 'de Duitsers waren allemaal nazi's' een te snelle uitspraak is.", "veralgemening analyseren"),
         ("Je legt uit dat de crisis van 1929 de opkomst van de NSDAP mee verklaart.", "oorzaak en gevolg"),
         ("Je legt uit dat standbeelden van Leopold II in 2020 anders bekeken werden dan in 1926.", "continuïteit en verandering")],
        "Historische redeneerwijzen helpen je om een beargumenteerd antwoord te geven op een historische vraag.",
        kolommen=["meerdere perspectieven hanteren", "veralgemening analyseren", "oorzaak en gevolg", "continuïteit en verandering"],
    ),
]

# ---------------------------------------------------------------------------
H["Examenstijl — Tijd, betekenis en vergelijken"] = [
    volgorde(
        "Zet deze scharnierpunten in de juiste volgorde.",
        ["Franse Revolutie (1789)", "Congres van Wenen (1815)", "Belgische revolutie (1830)", "Conferentie van Berlijn (1884 – 1885)", "begin van de Eerste Wereldoorlog (1914)", "einde van de Tweede Wereldoorlog (1945)", "val van de Berlijnse Muur (1989)"],
        "Twee grote scharnierpunten in de westerse periodisering: 1789 (begin van de moderne tijd) en 1945 (begin van de hedendaagse tijd).",
    ),
    mk(
        "Waarom kiezen historici het einde van de Tweede Wereldoorlog (1945) als begin van de hedendaagse tijd?",
        "Na 1945 veranderde de wereld grondig: twee supermachten, de Koude Oorlog, de Verenigde Naties, de dekolonisatie en de Europese samenwerking.",
        ["Omdat er na 1945 nooit meer oorlog was.", "Omdat de Verenigde Naties dat zo beslisten.", "Omdat de computer toen werd uitgevonden."],
        "Een scharnierpunt markeert een overgang met grote, blijvende gevolgen. Het is een keuze van historici achteraf.",
    ),
    tabel(
        "Gebeurden deze dingen in dezelfde periode (gelijktijdigheid)? Kruis aan wat in de 19de eeuw (1801 – 1900) gebeurde.",
        [("de eerste spoorlijn in België (Brussel – Mechelen)", True), ("de onafhankelijkheid van Congo", False), ("de eenmaking van Duitsland", True), ("de Russische Oktoberrevolutie", False), ("de Conferentie van Berlijn over Afrika", True)],
        "Spoorlijn Brussel – Mechelen: 1835. Duitse eenmaking: 1871. Conferentie van Berlijn: 1884 – 1885. De Oktoberrevolutie (1917) en de onafhankelijkheid van Congo (1960) vallen in de 20ste eeuw.",
        kolommen=["19de eeuw", "niet in de 19de eeuw"],
    ),
    tabel(
        "Continuïteit of verandering? Kruis aan.",
        [("België blijft na 1831 een monarchie, met een koning aan het hoofd.", "continuïteit"), ("België wordt na 1970 stap voor stap een federale staat.", "verandering"), ("Na 1989 vallen de communistische regimes in Oost-Europa.", "verandering"), ("Rusland en het Westen blijven na 1991 elkaar wantrouwen.", "continuïteit")],
        "Bij continuïteit blijft iets (bijna) hetzelfde over een langere tijd; bij verandering wordt het anders, snel (breuk) of geleidelijk (evolutie).",
        kolommen=["continuïteit", "verandering"],
    ),
    koppel(
        "Welke ideologie hoort bij welk kernidee?",
        [["liberalisme", "individuele vrijheid en een grondwet die de macht van de vorst beperkt"], ["nationalisme", "elk volk heeft recht op een eigen staat"], ["socialisme", "gelijkheid en bescherming van de arbeiders, via vakbonden en wetten"], ["fascisme", "de natie boven alles, één leider, geweld tegen tegenstanders"]],
        ["de macht van de vorst komt van God"],
        "De extra optie hoort bij het conservatisme (restauratie): het gezag van vorst en Kerk komt van God.",
    ),
    sorteer(
        "Kenmerken van samenlevingen vergelijken: hoort dit bij een democratische rechtsstaat of bij een totalitaire staat?",
        ["democratische rechtsstaat", "totalitaire staat"],
        [["vrije verkiezingen met meerdere partijen", "democratische rechtsstaat"], ["één partij en een leider die alles beslist", "totalitaire staat"], ["onafhankelijke rechters", "democratische rechtsstaat"], ["geheime politie en kampen voor tegenstanders", "totalitaire staat"], ["vrije pers", "democratische rechtsstaat"], ["propaganda in alle media en op school", "totalitaire staat"]],
        "Nazi-Duitsland en de Sovjet-Unie onder Stalin waren totalitaire staten: de staat wilde elk deel van het leven controleren.",
    ),
    tabel(
        "Vergelijk de Eerste en de Tweede Wereldoorlog. Geldt dit voor WOI, voor WOII of voor allebei?",
        [("een lange loopgravenoorlog aan het westfront", "WOI"), ("bliksemoorlog met tanks en vliegtuigen", "WOII"), ("België werd door Duitsland bezet", "allebei"), ("de genocide op de Europese joden", "WOII"), ("na afloop een nieuwe internationale organisatie voor de vrede", "allebei")],
        "Na WOI kwam de Volkenbond (1920), na WOII de Verenigde Naties (1945). In beide oorlogen werd België bezet.",
        kolommen=["WOI", "WOII", "allebei"],
    ),
    mk(
        "In 1914 was er geen algemeen stemrecht voor vrouwen in België; vandaag wel. Een leerling zegt: 'Vrouwen in 1914 waren dom, want ze kwamen er niet voor op.' Wat is er fout aan die redenering?",
        "Ze beoordeelt het verleden met de normen van vandaag (anachronisme) en veralgemeent: er waren wel vrouwen die streden voor stemrecht.",
        ["Niets: de redenering is historisch correct.", "Vrouwen mochten in 1914 al stemmen.", "Stemrecht bestond in 1914 nog niet voor niemand."],
        "Historisch contextualiseren: kijk naar de omstandigheden van toen. Feministes zoals Isala Van Diest en Marie Popelin streden al rond 1900 voor vrouwenrechten.",
    ),
    keuze(
        "Lagen van identiteit. Een Genkenaar met Italiaanse grootouders die in de mijnen werkten, voelt die geschiedenis vooral als deel van zijn [[*afkomst en migratiegeschiedenis|godsdienst|beroep]]. Wie op 11 juli de Guldensporenslag herdenkt, verbindt dat met zijn [[*Vlaamse|Europese|Afrikaanse]] identiteit. Wie op 21 juli naar het defilé kijkt, viert een [[*Belgische|Waalse|Duitse]] feestdag.",
        "Historische gebeurtenissen geven mee vorm aan lagen van identiteit: lokaal, Vlaams, Belgisch, Europees, en via afkomst en levensbeschouwing.",
    ),
    tabel(
        "Collectieve herinnering. Welke betekenis geeft deze groep vooral aan de koloniale tijd in Congo? Kruis aan.",
        [("Belgische schoolboeken rond 1950", "een beschavingswerk"), ("Patrice Lumumba in zijn toespraak van 30 juni 1960", "onderdrukking en uitbuiting"), ("koning Filip in zijn brief van 30 juni 2020", "diepe spijt voor het leed"), ("de Expo 58 in Brussel", "een beschavingswerk")],
        "Dezelfde periode krijgt andere betekenissen, afhankelijk van wie ernaar kijkt en wanneer. Zie bronnendossier 5.",
        kolommen=["een beschavingswerk", "onderdrukking en uitbuiting", "diepe spijt voor het leed"],
    ),
    tabel(
        "Napoleon, de Verlichting en de Franse Revolutie lieten sporen na die vandaag nog bestaan. Is elke uitspraak juist of fout?",
        [("De mensenrechten (Verklaring van 1789) inspireerden latere grondwetten.", True), ("De scheiding der machten van Montesquieu vind je terug in de Belgische grondwet.", True), ("Het burgerlijk wetboek van Napoleon is de basis van ons recht.", True), ("De Franse Revolutie voerde stemrecht voor vrouwen in.", False)],
        "De Belgische grondwet van 1831 steunt op de ideeën van de Verlichting. Vrouwen kregen in België pas in 1948 stemrecht voor het parlement.",
    ),
    mk(
        "Verleden, heden en toekomst. Welke uitspraak gebruikt de geschiedenis op een verantwoorde manier om iets te zeggen over vandaag?",
        "De crisis van de jaren 1930 toont dat economische onzekerheid extreme partijen kan helpen; dat is een reden om de democratie vandaag te beschermen, al is de situatie nooit precies dezelfde.",
        ["Alles wat in de jaren 1930 gebeurde, zal zeker opnieuw gebeuren.", "Het verleden heeft niets met vandaag te maken.", "Elk land dat vandaag een crisis heeft, wordt een dictatuur."],
        "Actualiseren kan, maar wees voorzichtig: verschillen in context zijn even belangrijk als gelijkenissen.",
    ),
    tabel(
        "Groeikansen en bedreigingen voor de democratische rechtsstaat. Kruis aan.",
        [("verspreiding van nepnieuws via sociale media", "bedreiging"), ("burgers die zich inzetten in verenigingen en verkiezingen", "groeikans"), ("rechters die worden ontslagen als ze de regering tegenspreken", "bedreiging"), ("onderwijs over mensenrechten en de geschiedenis van dictaturen", "groeikans")],
        "De vakfiche vraagt dat je groeikansen en bedreigingen herkent en zegt hoe burgers verantwoordelijkheid kunnen opnemen.",
        kolommen=["groeikans", "bedreiging"],
    ),
]


def main():
    hoofdstukken = []
    for niveau in ("beyond-doorstroom", "beyond-dubbele-finaliteit"):
        hoofdstukken += [{"titel": t, "niveau": niveau, "vragen": v} for t, v in H.items()]
    with open(UIT, "w", encoding="utf-8") as f:
        json.dump({"hoofdstukken": hoofdstukken}, f, ensure_ascii=False, indent=2)
        f.write("\n")
    for t, v in H.items():
        print(f"{tel(v):3d}  {t}")
    print(f"{sum(tel(v) for v in H.values())} vragen per niveau -> {os.path.normpath(UIT)}")


if __name__ == "__main__":
    main()
