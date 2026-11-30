# -*- coding: utf-8 -*-
"""Leerbundels, oefenbundels en uitlegbladen voor Duits 🌍 Beyond doorstroom.

Gebaseerd op de vakfiche `2027_Duits_3MT` (richtingen moderne talen en
Latijn-moderne talen, ERK B1 voor lezen, A2+ voor schrijven). Enkel het
schriftelijke deel: lezen (ook literaire teksten en de cultuur van de
Duitstalige landen), schrijven, schriftelijke interactie, woordenschat en
grammatica. Luisteren, spreken en de gesprekken vragen geluid en een
gesprekspartner; achteraan elke bundel staat daarom een kleine opdracht om
luidop te oefenen.

Eén bundel per thema, niet per deel: deel 1 en deel 2 van hetzelfde thema
behandelen dezelfde leerstof met andere vragen. Kim uploadt de bundel dus twee
keer. De bundels dekken de vragen van `../../beyond/bron/de3_*.py`, met
dezelfde woorden. Witte achtergrond, zoals alle bundels.
"""
import sys, pathlib, re, unicodedata
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import bundel

VAK = "Duits"
BEYOND = "🌍 Beyond doorstroom — 5de en 6de middelbaar"
tabel = bundel.tabel
W = "130px"
WW = "200px"

BUNDELS = {}
OEFENBUNDELS = {}
UITLEGBLADEN = {}

HOE = [
    "Schrijf met potlood, dan kan je gerust iets uitgommen en opnieuw proberen.",
    "Schrijf Duitse zelfstandige naamwoorden altijd met een hoofdletter en met hun lidwoord.",
    "Twijfel je? Kijk eerst in je leerbundel, en probeer het daarna nog eens zonder.",
    "Het antwoordblad zit achteraan. Scheur het eraf voor je begint.",
]


def slug(t):
    t = unicodedata.normalize("NFKD", t).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-")


def luidop(tekst):
    return ("kader", "<p><strong>Luidop oefenen.</strong> " + tekst + "</p>")


def thema(titel, onder, secties, onthoud, reeksen, uitleg):
    k = slug(titel) + "-beyond"
    BUNDELS[k] = dict(vak=VAK, niveau=BEYOND, titel=titel, onder=onder, secties=secties, onthoud=onthoud,
                      hoofdstukken=[f"{titel} — deel 1", f"{titel} — deel 2"])
    OEFENBUNDELS["oefenbundel-" + k] = dict(vak=VAK, niveau=BEYOND, titel=titel,
                                           onder="{aantal} oefeningen op papier, met een antwoordblad achteraan.",
                                           hoe=HOE, reeksen=reeksen)
    UITLEGBLADEN["oefenbundel-" + k] = dict(reeksen=uitleg)


# ═════════════════════════ 1. Een Duitse tekst lezen
thema(
    "Een Duitse tekst lezen: onderwerp, hoofdgedachte en hoofdpunten",
    "Onderwerp, hoofdgedachte en hoofdpunten van een B1-tekst, gericht informatie zoeken en leesstrategieën.",
    [
        dict(kop="Vier vragen bij elke tekst", blokken=[
            ("p", tabel(["Wat zoek je?", "Hoe zeg je het?", "Voorbeeld (tweedehands kopen)"], [
                ["het onderwerp", "in één of enkele woorden: waarover gaat het?", "tweedehands kleding kopen"],
                ["de hoofdgedachte", "in één zin: wat is de belangrijkste boodschap?", "tweedehands kopen is pas zinvol als je ook minder koopt"],
                ["de hoofdpunten", "alles wat de hoofdgedachte ondersteunt", "tweedehands is ecologisch; veel kopen is niet ecologisch"],
                ["de informatie die je nodig hebt", "een gegeven dat je zoekt: een uur, een prijs, een plaats", "waar je tweedehandse kleding kan kopen"],
            ])),
            ("kader", "<strong>Hoofdzaak of bijzaak?</strong> Een voorbeeld of een detail (een getal, een naam) "
                      "licht een hoofdpunt toe, maar is zelf geen hoofdzaak. De hoofdgedachte staat vaak in de "
                      "eerste of de laatste zin, of net na een woord als <em>doch</em> of <em>aber</em>."),
        ]),
        dict(kop="Lezen met een plan", blokken=[
            ("p", "<ol><li><strong>Voorspel.</strong> Wat weet je al over het onderwerp? Kijk naar de titel, "
                  "de tussentitels, vetgedrukte woorden en de foto. <em>Mein Jahr in Kanada</em> met een foto vol sneeuw: "
                  "een verhaal over een verblijf in het buitenland.</li>"
                  "<li><strong>Gebruik het communicatiemodel.</strong> Van wie is de tekst, voor wie is hij bedoeld en "
                  "waarom is hij geschreven?</li>"
                  "<li><strong>Lees de vraag</strong>, zoek dan de plaats in de tekst en lees die grondig.</li>"
                  "<li><strong>Let op kleine woorden</strong>: <em>nicht ..., sondern ...</em> (niet ..., maar ...), "
                  "<em>nur</em> (alleen), <em>über 3000</em> (meer dan 3000), <em>kein Muss</em> (niet verplicht), "
                  "<em>unter 6 Jahren</em> (jonger dan zes).</li></ol>"),
        ]),
        dict(kop="Een woord afleiden", blokken=[
            ("p", "Bepaal eerst of een onbekend woord belangrijk is. Op het examen mag je een online woordenboek "
                  "gebruiken, maar je hebt geen tijd om alles op te zoeken. Vaak helpt de zin of de vorm van het woord:"),
            ("p", tabel(["Je leest", "Zo kom je erachter", "Betekenis"], [
                ["der Fahrradhelm", "Fahrrad + Helm", "de fietshelm"],
                ["der Schulweg", "Schule + Weg", "de weg naar school"],
                ["<em>Forscher erklären, warum ...</em>", "forschen = onderzoeken", "onderzoekers"],
                ["<em>Bitte bringen Sie Ihren <strong>Lebenslauf</strong> mit</em> (bij een sollicitatie)", "context", "het cv"],
                ["<em>Am Bahnhof steht ein <strong>Parkhaus</strong> nur für Fahrräder</em>", "Park + Haus", "de parkeergarage"],
            ])),
        ]),
        dict(kop="Woorden die je vaak leest", blokken=[
            ("p", tabel(["Duits", "Nederlands", "Duits", "Nederlands"], [
                ["gebraucht", "tweedehands", "die Umwelt", "het milieu"],
                ["trotzdem", "toch", "deshalb", "daarom"],
                ["die Öffnungszeiten", "de openingsuren", "ausleihen", "lenen (uit een bib)"],
                ["sich bewerben", "solliciteren", "stattdessen", "in plaats daarvan"],
                ["die Stoßzeit", "de spits", "erlaubt / verboten", "toegestaan / verboden"],
                ["die Pubertät", "de puberteit", "wach", "wakker"],
            ])),
            luidop("Lees een tekstje van deze bundel hardop voor. Vertel daarna in het Duits in één zin waarover het gaat: <em>Der Text handelt von ...</em>"),
        ]),
    ],
    ["Onderwerp: enkele woorden. Hoofdgedachte: één zin.",
     "Hoofdpunten ondersteunen de hoofdgedachte; details zijn bijzaken.",
     "Voorspel met titel en beeld, lees dan de vraag en zoek gericht.",
     "Leid een woord af uit de context of de delen van het woord voor je het opzoekt."],
    [
        dict(kop="Woorden uit de teksten", opdracht="Wat betekent het woord?", oefeningen=[
            ("rij", [("gebraucht", "tweedehands"), ("die Umwelt", "het milieu"), ("trotzdem", "toch"), ("ausleihen", "lenen")], None, W),
            ("rij", [("sich bewerben", "solliciteren"), ("stattdessen", "in plaats daarvan"), ("erlaubt", "toegestaan"), ("wach", "wakker")], None, W),
        ]),
        dict(kop="Lezen", opdracht="Lees de tekst en antwoord.", oefeningen=[
            ("tekst", "<p><em>Immer mehr Städte in Deutschland bieten Leihfahrräder an. Man bucht das Rad mit einer App "
                      "und kann es an vielen Stationen wieder abgeben. Die erste halbe Stunde ist gratis, danach kostet "
                      "jede halbe Stunde einen Euro. Kritiker sagen aber, dass viele Räder kaputt am Straßenrand liegen.</em></p>"),
            ("kort", "Wat is het onderwerp in enkele woorden?", "deelfietsen in Duitse steden", WW),
            ("kort", "Hoeveel betaal je voor de eerste halfuur?", "niets, het is gratis", W),
            ("waar", "Je moet de fiets terugbrengen naar dezelfde plaats.", False),
            ("waar", "Er is ook kritiek op de deelfietsen.", True),
            ("open", "Welk woord kondigt de kritiek aan?", "aber", 1),
        ]),
        dict(kop="Afleiden", opdracht="Wat betekent het vetgedrukte woord? Kijk naar de zin of naar de delen van het woord.", oefeningen=[
            ("kort", "Der <strong>Kühlschrank</strong> ist leer.", "de koelkast", W),
            ("kort", "Die <strong>Haltestelle</strong> ist direkt vor der Schule.", "de halte", W),
            ("kort", "Wir haben eine <strong>Fahrradtour</strong> gemacht.", "een fietstocht", W),
            ("open", "Waarom zoek je best niet elk onbekend woord meteen op?", "Je hebt niet genoeg tijd, en vaak kan je het woord afleiden of is het niet belangrijk om de tekst te begrijpen.", 2),
        ]),
    ],
    [
        dict(aanpak="Leer zulke woorden in een rijtje en zeg ze luidop.", waarom=[None, "Statt is in plaats van: stattdessen is in plaats daarvan."]),
        dict(aanpak="Lees eerst de vraag, zoek dan de plaats in de tekst.",
             waarom=[None, "Die erste halbe Stunde ist gratis.", "Man kann es an vielen Stationen wieder abgeben: aan veel stations.", None, "Aber kondigt een tegenstelling aan."]),
        dict(aanpak="Splits lange woorden in hun delen: Kühl + Schrank, Halte + Stelle, Fahrrad + Tour.", waarom=[None, None, None, None]),
    ],
)

# ═════════════════════════ 2. Tekstsoorten
thema(
    "Tekstsoorten, signaalwoorden en verwijswoorden",
    "De zes soorten teksten, het communicatiemodel, signaalwoorden en verwijswoorden.",
    [
        dict(kop="Zes soorten teksten", blokken=[
            ("p", tabel(["Soort", "Wat doet de tekst?", "Voorbeelden"], [
                ["informatief", "geeft informatie over een onderwerp", "krantenartikel, stukje uit een leerboek, mail aan een klant"],
                ["persuasief", "wil je overtuigen of beïnvloeden", "reclame, campagne tegen te snel rijden, flyer van een fitnesscentrum"],
                ["opiniërend", "iemand geeft zijn mening", "recensie van een boek, hotelbeoordeling, reactie op sociale media"],
                ["prescriptief", "zegt wat of hoe je iets moet doen", "recept, instructiefilmpje, schoolreglement"],
                ["narratief", "vertelt feiten en gebeurtenissen als een verhaal", "vlog, reisverslag, podcast, getuigenis over een verblijf in het buitenland"],
                ["literair", "heeft een esthetische waarde en speelt in op gevoelens", "lied, gedicht, cartoon, strip, kortverhaal, fragment uit een roman"],
            ])),
            ("kader", "<strong>Herken ze aan de taal.</strong> Een recept gebruikt de Imperativ (<em>Koche, Schneide</em>). "
                      "Een reisverslag staat in de verleden tijd. Reclame spreekt je aan (<em>Komm vorbei!</em>). "
                      "Een recensie geeft een oordeel (<em>enttäuschend, wunderschön</em>)."),
        ]),
        dict(kop="Het communicatiemodel", blokken=[
            ("p", "Stel drie vragen: <strong>van wie</strong> is de tekst, <strong>voor wie</strong> is hij bedoeld, "
                  "en <strong>waarom</strong> is hij gemaakt? Een flyer met <em>Der erste Monat ist gratis!</em> wil "
                  "nieuwe klanten. Een krantenbericht over een ticket wil informeren, zonder mening."),
        ]),
        dict(kop="Signaalwoorden", blokken=[
            ("p", tabel(["Verband", "Signaalwoorden", "Betekenis"], [
                ["opsomming", "und, auch, außerdem", "en, ook, bovendien"],
                ["tegenstelling", "aber, doch, trotzdem, nicht ..., sondern ...", "maar, toch, toch, niet ..., maar ..."],
                ["toegeving", "obwohl", "hoewel"],
                ["reden", "denn, weil", "want, omdat"],
                ["gevolg", "deshalb, also", "daarom, dus"],
                ["tijd en volgorde", "zuerst, dann, danach, zum Schluss, inzwischen, am Anfang", "eerst, dan, daarna, tot slot, intussen, in het begin"],
                ["voorbeeld", "zum Beispiel (z. B.)", "bijvoorbeeld"],
                ["gevoel van de schrijver", "leider, zum Glück", "helaas, gelukkig"],
            ])),
        ]),
        dict(kop="Verwijswoorden", blokken=[
            ("p", "Een verwijswoord verwijst naar iets wat al genoemd is. Het geslacht van dat woord bepaalt het "
                  "voornaamwoord, ook bij dingen: <em>der Hund → er, die Stadt → sie, das Auto → es</em>. "
                  "Plaatsen herhaal je met <em>dort</em> of <em>da</em>."),
            ("p", tabel(["Zin 1", "Zin 2", "Verwijst naar"], [
                ["Für die Kinder war es am Anfang schwer.", "<strong>Sie</strong> kannten niemanden.", "de kinderen"],
                ["Die Kinder haben Freunde gefunden.", "Außerdem gefällt <strong>ihnen</strong> der Hafen.", "de kinderen (datief)"],
                ["Liebe Frau Schmitt, ...", "Ich wünsche <strong>Ihnen</strong> ein schönes Fest.", "mevrouw Schmitt (beleefd)"],
                ["Meine Schwester wohnt in Wien.", "<strong>Dort</strong> studiert sie Medizin.", "Wenen"],
            ])),
            luidop("Lees de signaalwoorden uit de tabel hardop en maak met elk een korte zin."),
        ]),
    ],
    ["Zes tekstsoorten: informatief, persuasief, opiniërend, prescriptief, narratief en literair.",
     "Communicatiemodel: van wie, voor wie, waarom?",
     "Deshalb = gevolg, weil en denn = reden, trotzdem en aber = tegenstelling, obwohl = hoewel.",
     "Een verwijswoord volgt het geslacht van het woord waarnaar het verwijst."],
    [
        dict(kop="Welke tekstsoort?", opdracht="Schrijf de tekstsoort.", oefeningen=[
            ("kort", "Ein Rezept für Apfelkuchen", "prescriptief", WW),
            ("kort", "Eine Buchrezension: Das Ende hat mich enttäuscht.", "opiniërend", WW),
            ("kort", "Ein Plakat: Fahr langsam – Kinder spielen hier!", "persuasief", WW),
            ("kort", "Ein Gedicht über den Herbst", "literair", WW),
            ("kort", "Ein Blog über meine Woche in Wien", "narratief", WW),
        ]),
        dict(kop="Signaalwoorden", opdracht="Vul het passende signaalwoord in: aber, deshalb, weil, zuerst, obwohl.", oefeningen=[
            ("kort", "Es regnet, ... bleiben wir zu Hause.", "deshalb", W),
            ("kort", "Ich gehe spazieren, ... es regnet.", "obwohl", W),
            ("kort", "Ich komme nicht, ... ich krank bin.", "weil", W),
            ("kort", "Das Hotel war schön, ... das Essen war schlecht.", "aber", W),
            ("kort", "... mischst du Mehl und Milch, dann gibst du die Eier dazu.", "zuerst", W),
        ]),
        dict(kop="Verwijswoorden", opdracht="Waarnaar verwijst het vetgedrukte woord?", oefeningen=[
            ("kort", "Ich habe eine neue Jacke. <strong>Sie</strong> ist blau.", "de jas", W),
            ("kort", "Wir waren in Salzburg. <strong>Dort</strong> haben wir Mozarts Geburtshaus besucht.", "Salzburg", W),
            ("waar", "In Sehr geehrter Herr Lang, ich danke Ihnen verwijst Ihnen naar meneer Lang.", True),
        ]),
    ],
    [
        dict(aanpak="Vraag je af wat de tekst wil doen: informeren, overtuigen, een mening geven, voorschrijven, vertellen of ontroeren.", waarom=[None, "Enttäuscht is een oordeel.", "Het wil je overtuigen om traag te rijden.", None, "Een blog vertelt wat er gebeurde."]),
        dict(aanpak="Lees de hele zin: komt er een gevolg, een reden, een tegenstelling of een stap?", waarom=["Een gevolg van de regen.", "Iets gebeurt ondanks iets anders.", "De reden: ik ben ziek. Krank bin staat achteraan.", "Een tegenstelling.", "De eerste stap."]),
        dict(aanpak="Zoek in de vorige zin een woord met hetzelfde geslacht en getal.", waarom=["Die Jacke: sie.", "Dort verwijst naar een plaats.", "Ihnen met hoofdletter is de beleefdheidsvorm."]),
    ],
)

# ═════════════════════════ 3. Cultuur en literaire teksten
thema(
    "Cultuur van de Duitstalige landen en literaire teksten",
    "Het leven in Duitsland, Oostenrijk, Zwitserland en Oost-België, en je eigen beleving bij een literaire tekst verwoorden.",
    [
        dict(kop="Waar spreekt men Duits?", blokken=[
            ("p", "Duits is de moedertaal van de meeste mensen in de Europese Unie. Men spreekt het in Duitsland, "
                  "Oostenrijk, een groot deel van Zwitserland, Liechtenstein en Luxemburg, en ook in <strong>België</strong>: "
                  "in de Duitstalige Gemeenschap in het oosten van het land, rond <strong>Eupen</strong> en "
                  "<strong>Sankt Vith</strong>, met ongeveer 80 000 inwoners en een eigen parlement."),
            ("p", tabel(["Land", "Typisch", "Betekenis"], [
                ["Oostenrijk, Beieren", "Grüß Gott!", "goeiendag"],
                ["Oostenrijk", "der Jänner", "januari"],
                ["Zwitserland", "Grüezi! / die Strasse (geen ß)", "goeiendag / de straat"],
                ["Noord-Duitsland", "Moin!", "goeiendag"],
            ])),
        ]),
        dict(kop="School in Duitsland", blokken=[
            ("p", "Kinderen gaan meestal vier jaar naar de <em>Grundschule</em>. Daarna kiezen ze een "
                  "<em>weiterführende Schule</em>, bijvoorbeeld het <em>Gymnasium</em> of de <em>Realschule</em>. "
                  "Het Gymnasium eindigt met het <strong>Abitur</strong>: daarmee mag je aan de universiteit studeren. "
                  "Op het rapport (<em>das Zeugnis</em>) is <strong>1 het beste cijfer</strong> en 6 het slechtste."),
        ]),
        dict(kop="Gewoontes en beleefdheid", blokken=[
            ("p", tabel(["Gewoonte", "Uitleg"], [
                ["du of Sie", "Vroeger siezde men bijna alle volwassenen. Vandaag duzen veel collega's elkaar, en ook winkels en apps zeggen vaak du. Bij een arts, een overheidsdienst of in een sollicitatie blijft Sie de veilige keuze."],
                ["stipt zijn", "Op tijd komen is belangrijk. Je begroet elkaar vaak met een handdruk."],
                ["Kaffee und Kuchen", "Op zondagnamiddag koffie met taart. De warme maaltijd is meestal 's middags, 's avonds eet men vaak <em>Abendbrot</em>: brood met kaas of worst."],
                ["Sonntagsruhe", "Op zondag zijn de meeste winkels gesloten."],
                ["Pfand en Mülltrennung", "Op flessen betaal je statiegeld (vaak 25 cent) dat je terugkrijgt. Afval wordt nauwkeurig gesorteerd: papier, glas, verpakkingen, gft."],
                ["feesten", "Advent met Adventskranz, Heiligabend op 24 december (dan zijn de cadeaus), Silvester met <em>Guten Rutsch!</em>, Karneval of Fasching."],
            ])),
        ]),
        dict(kop="Je beleving bij een literaire tekst", blokken=[
            ("p", "Bij een gedicht, een lied of een kortverhaal vraagt men soms wat de tekst met <strong>jou</strong> doet. "
                  "Er is geen fout antwoord, zolang je uitlegt waarom. Stel jezelf deze vragen: spreekt de tekst me aan? "
                  "Herken ik me in een personage? Heb ik zoiets al meegemaakt? Welk gevoel roept de tekst op? "
                  "Hoe zou het verhaal kunnen aflopen?"),
            ("p", tabel(["Zo schrijf je het", "Betekenis"], [
                ["Das Gedicht gefällt mir, weil ...", "het gedicht bevalt me, omdat ..."],
                ["Der Text macht mich traurig / nachdenklich.", "de tekst maakt me verdrietig / doet me nadenken"],
                ["Ich kann mich gut in die Hauptfigur hineinversetzen.", "ik kan me goed inleven in de hoofdfiguur"],
                ["So etwas habe ich auch schon erlebt.", "zoiets heb ik ook al meegemaakt"],
                ["Ich würde genauso / anders handeln.", "ik zou net zo / anders handelen"],
                ["Am Ende könnte ...", "op het einde zou ... kunnen"],
            ])),
            ("kader", "Verhalen staan vaak in het <strong>Präteritum</strong>: <em>Es war schon dunkel, als Mia ankam.</em> "
                      "Liedjes korten soms woorden in: <em>unsre</em> = unsere, <em>hab</em> = habe."),
            luidop("Lees een kort gedicht hardop en zeg daarna in één Duitse zin wat het met je doet."),
        ]),
    ],
    ["In België is Duits een officiële taal: Eupen en Sankt Vith.",
     "Duitse cijfers: 1 is het beste, 6 het slechtste. Gymnasium eindigt met het Abitur.",
     "Sie bij artsen, overheid en sollicitaties; du wint terrein.",
     "Bij een literaire tekst: zeg wat de tekst met jou doet en waarom (weil ...)."],
    [
        dict(kop="Cultuur", opdracht="Waar of niet waar?", oefeningen=[
            ("waar", "Een Duitse leerling met een 6 op zijn rapport is heel tevreden.", False),
            ("waar", "In Oostenrijk hoor je vaak Grüß Gott.", True),
            ("waar", "Op zondag zijn in Duitsland de meeste winkels open.", False),
            ("waar", "Op een lege fles met Pfand krijg je geld terug.", True),
            ("kort", "Hoe heet het diploma aan het einde van het Gymnasium?", "das Abitur", W),
            ("kort", "Noem een stad in de Duitstalige Gemeenschap van België.", "Eupen of Sankt Vith", W),
        ]),
        dict(kop="Du of Sie?", opdracht="Schrijf du of Sie.", oefeningen=[
            ("rij", [("je vriendin", "du"), ("de dokter", "Sie"), ("een sollicitatiebrief", "Sie"), ("je broer", "du")], None, WW),
        ]),
        dict(kop="Een gedicht", opdracht="Lees het gedicht en antwoord.", oefeningen=[
            ("tekst", "<p><em>Der Regen klopft ans Fenster an,<br>ich sitz allein und denk daran,<br>"
                      "wie wir im Sommer Eis gegessen,<br>ich hab den Sommer nicht vergessen.</em></p>"),
            ("kies", "Welk gevoel past het best bij dit gedicht?", ["heimwee naar de zomer", "woede op het weer", "angst voor de winter"], 0),
            ("kort", "Welk woord rijmt op gegessen?", "vergessen", W),
            ("open", "Schrijf in het Duits één zin over wat het gedicht met jou doet. Begin met Das Gedicht ...", "Bijvoorbeeld: Das Gedicht macht mich ein bisschen traurig, weil ich auch an den Sommer denke.", 2),
        ]),
    ],
    [
        dict(aanpak="Denk aan de bundel: cijfers, begroetingen, zondag, statiegeld.", waarom=["1 is het beste, 6 het slechtste.", None, "Sonntagsruhe: de winkels zijn dicht.", None, None, None]),
        dict(aanpak="Ken je de persoon goed en is het informeel? Dan du. Anders Sie.", waarom=[None]),
        dict(aanpak="Lees het gedicht twee keer: eerst wat er staat, dan wat je erbij voelt.", waarom=["De ik-figuur zit alleen en denkt terug aan de zomer.", None, "Een beleving is persoonlijk: zeg wat en waarom."]),
    ],
)

# ═════════════════════════ 4. Schrijven
thema(
    "Schrijven en schriftelijke interactie",
    "Sociale contacten, een formele en een informele mail, informatie vragen, je mening geven, vertellen en uitleggen.",
    [
        dict(kop="Formeel of informeel?", blokken=[
            ("p", tabel(["", "Formeel (Sie)", "Informeel (du)"], [
                ["aanhef", "Sehr geehrte Frau Weber, / Sehr geehrter Herr Wagner, / Sehr geehrte Damen und Herren,", "Liebe Hanna, / Lieber Tom, / Hallo Lena,"],
                ["voornaamwoorden", "Sie, Ihnen, Ihr (met hoofdletter)", "du, dich, dir, dein"],
                ["slotzin", "Ich freue mich auf Ihre Antwort.", "Schreib mir bald!"],
                ["groet", "Mit freundlichen Grüßen", "Viele Grüße / Liebe Grüße / Bis bald!"],
            ])),
            ("kader", "Na de komma van de aanhef begint de eerste zin met een <strong>kleine letter</strong>: "
                      "<em>Sehr geehrte Frau Lang, ich schreibe Ihnen, weil ...</em> In de onderwerpregel "
                      "(<em>Betreff</em>) zeg je kort waarover het gaat: <em>Anfrage: Ferienjob im Juli</em>."),
        ]),
        dict(kop="Sociale contacten", blokken=[
            ("p", tabel(["Je wil ...", "Je schrijft"], [
                ["uitnodigen", "Hast du Lust, am Samstag zu meiner Party zu kommen?"],
                ["iets voorstellen", "Wollen wir ...? / Wie wäre es mit ...? / Ich schlage vor, dass ..."],
                ["bedanken", "Vielen Dank für ... / Ich danke Ihnen für ..."],
                ["je verontschuldigen", "Entschuldigung, dass ... / Es tut mir leid, ... / Sorry!"],
                ["reageren op een excuus", "Kein Problem, das macht nichts."],
                ["medeleven tonen", "Das tut mir leid für dich. / Gute Besserung!"],
                ["blij zijn", "Ich freue mich auf (iets wat komt) / über (iets wat er is) ..."],
            ])),
        ]),
        dict(kop="Informatie, mening, vertellen en uitleggen", blokken=[
            ("p", tabel(["Doel", "Zinnen"], [
                ["informatie vragen", "Könnten Sie mir bitte sagen, wie viel man pro Stunde verdient? (persoonsvorm achteraan na het vraagwoord)"],
                ["solliciteren", "Ich möchte mich für den Job als Kellner bewerben. Ich würde gern in Ihrem Team arbeiten."],
                ["je mening geven", "Ich finde, dass ... / Meiner Meinung nach ist ... / Ich bin der Meinung, dass ..."],
                ["iemands mening vragen", "Was hältst du von ...? / Was meinst du?"],
                ["beleefd tegenspreken", "Da bin ich anderer Meinung, weil ..."],
                ["vertellen", "Letzten Sommer bin ich nach Italien gefahren. Wir haben jeden Tag am Strand gelegen. (Perfekt of Präteritum)"],
                ["uitleggen", "Zuerst ..., dann ..., danach ..., zum Schluss ... / Gehen Sie geradeaus und dann die zweite Straße links."],
                ["een tip geven", "Iss jeden Tag Obst! / Du solltest mehr Wasser trinken."],
            ])),
            ("kader", "<strong>Opbouw:</strong> inleiding (waarom schrijf je?), midden (je vragen, je verhaal of je uitleg), "
                      "slot (een slotzin en de groet). Lees je tekst na: is hij volledig, duidelijk en beleefd? "
                      "Weet je een woord niet? Zeg het met woorden die je wel kent."),
            luidop("Lees een van je eigen mails hardop voor alsof je ze inspreekt als spraakbericht."),
        ]),
    ],
    ["Formeel: Sehr geehrte(r) ..., Sie, Mit freundlichen Grüßen.",
     "Informeel: Liebe(r) ..., du, Viele Grüße.",
     "Mening: Ich finde, dass ... (persoonsvorm achteraan).",
     "Verslag in het Perfekt of Präteritum, uitleg met zuerst, dann, zum Schluss."],
    [
        dict(kop="Aanhef en groet", opdracht="Formeel of informeel? Schrijf F of I.", oefeningen=[
            ("rij", [("Liebe Grüße", "I"), ("Sehr geehrte Damen und Herren", "F"), ("Mit freundlichen Grüßen", "F"), ("Bis bald!", "I")], None, W),
        ]),
        dict(kop="Wat schrijf je?", opdracht="Vul aan.", oefeningen=[
            ("kort", "Vielen ... für deine Hilfe!", "Dank", W),
            ("kort", "Ich freue mich ... Ihre Antwort.", "auf", W),
            ("kort", "Ich danke ... für die Einladung. (u)", "Ihnen", W),
            ("kort", "Du ... mehr Obst essen. (zou moeten)", "solltest", W),
            ("kort", "Meiner Meinung ... ist das falsch.", "nach", W),
        ]),
        dict(kop="Een korte mail", opdracht="Schrijf een formele mail van vier tot vijf zinnen.", oefeningen=[
            ("open", "Je wil informatie over een taalkamp in Freiburg: de prijs, de data en of er een slaapplaats is. Schrijf aan Frau Keller.",
             "Bijvoorbeeld: Sehr geehrte Frau Keller, ich interessiere mich für Ihr Sprachcamp in Freiburg. Könnten Sie mir bitte sagen, wie viel es kostet und wann es stattfindet? Gibt es auch eine Unterkunft? Ich freue mich auf Ihre Antwort. Mit freundlichen Grüßen, ...", 6),
        ]),
    ],
    [
        dict(aanpak="Liebe en Bis bald zijn voor vrienden; Sehr geehrte en Mit freundlichen Grüßen voor wie je niet goed kent.", waarom=[None]),
        dict(aanpak="Leer de vaste zinnen uit de tabel als één geheel.", waarom=[None, "Sich freuen auf: iets wat nog komt.", "Danken + datief, beleefd: Ihnen.", None, "Meiner Meinung nach: volgens mij."]),
        dict(aanpak="Aanhef, waarom je schrijft, je vragen, een slotzin, de groet en je naam.", waarom=[None]),
    ],
)

# ═════════════════════════ 5. Personen, gevoelens en gezondheid
thema(
    "Woordvelden: personen, gevoelens en gezondheid",
    "Persoonlijke gegevens, familie, landen en nationaliteiten, kleding, gevoelens, gezondheid en het lichaam.",
    [
        dict(kop="Persoonlijke gegevens", blokken=[
            ("p", tabel(["Op een formulier", "Betekenis", "Op een formulier", "Betekenis"], [
                ["der Vorname", "de voornaam", "der Nachname", "de familienaam"],
                ["das Geburtsdatum", "de geboortedatum", "der Geburtsort", "de geboorteplaats"],
                ["der Wohnort", "de woonplaats", "die Staatsangehörigkeit", "de nationaliteit"],
                ["der Familienstand: ledig / verheiratet / geschieden", "ongehuwd / gehuwd / gescheiden", "die Muttersprache", "de moedertaal"],
            ])),
        ]),
        dict(kop="Familie, landen en kleding", blokken=[
            ("p", tabel(["Familie", "Betekenis", "Kleding", "Betekenis"], [
                ["die Geschwister", "broers en zussen", "der Rock / das Kleid", "de rok / de jurk"],
                ["der Enkel, die Enkelin", "het kleinkind (vals vriendje!)", "der Gürtel", "de riem"],
                ["der Cousin / der Vetter, die Cousine", "de neef, de nicht (kinderen van oom of tante)", "der Anzug", "het kostuum"],
                ["der Neffe, die Nichte", "de neef, de nicht (kinderen van je broer of zus)", "die Mütze, der Schal, die Handschuhe", "muts, sjaal, handschoenen"],
                ["die Schwiegermutter", "de schoonmoeder", "die Brille", "de bril"],
            ])),
            ("p", tabel(["Land", "Inwoner", "Taal / bijvoeglijk"], [
                ["Belgien", "der Belgier, die Belgierin", "belgisch"],
                ["Österreich", "der Österreicher, die Österreicherin", "österreichisch"],
                ["Frankreich", "der Franzose, die Französin", "Französisch, französisch"],
                ["die Schweiz", "der Schweizer, die Schweizerin", "schweizerisch"],
                ["die Niederlande (mv.)", "der Niederländer, die Niederländerin", "Niederländisch"],
            ])),
            ("kader", "Landen met een lidwoord: <em>aus der Schweiz, in die Türkei, in den Niederlanden</em>. In een winkel: "
                      "<em>Kann ich die Hose anprobieren?</em> Te nauw is <em>zu eng</em>, ruim is <em>weit</em>."),
        ]),
        dict(kop="Gevoelens", blokken=[
            ("p", tabel(["Duits", "Nederlands", "Duits", "Nederlands"], [
                ["froh, glücklich", "blij, gelukkig", "traurig", "verdrietig"],
                ["nervös", "zenuwachtig", "wütend", "woedend"],
                ["stolz auf", "fier op", "enttäuscht", "ontgoocheld"],
                ["sich freuen auf / über", "uitkijken naar / blij zijn met", "Angst haben vor", "bang zijn van"],
                ["eifersüchtig, neidisch", "jaloers", "vermissen", "missen (iemand)"],
            ])),
        ]),
        dict(kop="Gezondheid en het lichaam", blokken=[
            ("p", tabel(["Lichaam", "Betekenis", "Bij de dokter", "Betekenis"], [
                ["das Gesicht, die Stirn, die Wange, das Kinn", "gezicht, voorhoofd, wang, kin", "Ich habe Halsschmerzen / Bauchschmerzen.", "ik heb keelpijn / buikpijn"],
                ["die Schulter, der Arm, die Hand, der Finger", "schouder, arm, hand, vinger", "Ich habe Fieber und Husten.", "ik heb koorts en hoest"],
                ["das Bein, das Knie, der Fuß", "been, knie, voet", "die Erkältung", "de verkoudheid"],
                ["der Rücken, der Bauch, der Hals", "rug, buik, keel/hals", "Mir ist schlecht.", "ik ben misselijk"],
                ["der Zahn", "de tand", "einen Termin machen", "een afspraak maken"],
            ])),
            ("kader", "Medicijnen koop je in de <em>Apotheke</em>, zeep en shampoo in de <em>Drogerie</em>. "
                      "Een tandarts is een <em>Zahnarzt</em>, een oogarts een <em>Augenarzt</em>. Wens een zieke "
                      "<em>Gute Besserung!</em>"),
            luidop("Beschrijf jezelf in vijf Duitse zinnen: naam, leeftijd, familie, wat je draagt en hoe je je voelt."),
        ]),
    ],
    ["Leer elk zelfstandig naamwoord met zijn lidwoord en meervoud.",
     "Valse vrienden: der Enkel = kleinkind, vermissen = iemand missen.",
     "Sich freuen auf (wat komt), über (wat er is). Angst haben vor.",
     "Pijn: ...schmerzen. Medicijnen: in der Apotheke."],
    [
        dict(kop="Formulier", opdracht="Wat betekent het?", oefeningen=[
            ("rij", [("der Nachname", "de familienaam"), ("der Wohnort", "de woonplaats"), ("ledig", "ongehuwd"), ("die Muttersprache", "de moedertaal")], None, W),
        ]),
        dict(kop="Familie en kleding", opdracht="Schrijf het Duitse woord met lidwoord.", oefeningen=[
            ("rij", [("het kleinkind", "der Enkel"), ("broers en zussen", "die Geschwister"), ("de riem", "der Gürtel"), ("de bril", "die Brille")], None, WW),
            ("kort", "Sie kommt aus ... Schweiz.", "der", W),
        ]),
        dict(kop="Gevoelens en gezondheid", opdracht="Vul aan.", oefeningen=[
            ("kort", "Ich habe Angst ... Hunden.", "vor", W),
            ("kort", "Ich freue mich ... die Ferien.", "auf", W),
            ("kort", "Mein Hals tut weh. Ich habe ...", "Halsschmerzen", WW),
            ("kies", "Je vriendin is ziek. Wat wens je haar?", ["Gute Besserung!", "Guten Appetit!", "Gute Reise!"], 0),
            ("waar", "Der Zahnarzt is de oogarts.", False),
        ]),
    ],
    [
        dict(aanpak="Denk aan een echt formulier, bijvoorbeeld voor een taalcursus.", waarom=[None]),
        dict(aanpak="Leer de woorden met lidwoord. Landen met een lidwoord: aus der Schweiz.", waarom=[None, "Aus + datief: die Schweiz wordt der Schweiz."]),
        dict(aanpak="Leer gevoelens met hun voorzetsel.", waarom=["Angst haben vor.", "Iets wat nog komt: auf.", None, None, "Der Zahnarzt is de tandarts."]),
    ],
)

# ═════════════════════════ 6. Wonen, eten, winkels, diensten en media
thema(
    "Woordvelden: wonen, eten, winkels, diensten en media",
    "De woning en haar meubels, voorwerpen en dagelijkse bezigheden, kleuren en materialen, eten, winkels, maten en media.",
    [
        dict(kop="Wonen", blokken=[
            ("p", tabel(["Duits", "Nederlands", "Duits", "Nederlands"], [
                ["die Wohnung, der Stock", "het appartement, de verdieping", "das Erdgeschoss", "het gelijkvloers"],
                ["die Miete (warm / kalt)", "de huur (met / zonder kosten)", "die Haustiere", "de huisdieren"],
                ["das Bett, der Kleiderschrank, der Nachttisch", "bed, kleerkast, nachtkastje", "das Sofa / die Couch, der Sessel", "de zetel, de fauteuil"],
                ["der Kühlschrank, der Herd, der Backofen", "koelkast, fornuis, oven", "die Spülmaschine, die Waschmaschine", "vaatwasser, wasmachine"],
                ["die Treppe, der Balkon", "de trap, het balkon", "die Badewanne, die Dusche", "het bad, de douche"],
            ])),
            ("p", tabel(["Bezigheid", "Betekenis", "Voorwerp", "Betekenis"], [
                ["aufstehen (ich stehe ... auf)", "opstaan", "der Schlüssel", "de sleutel"],
                ["sich die Zähne putzen", "zijn tanden poetsen", "der Regenschirm", "de paraplu"],
                ["staubsaugen, die Wäsche waschen", "stofzuigen, de was doen", "das Handtuch", "de handdoek"],
                ["den Tisch decken", "de tafel dekken", "die Handtasche", "de handtas"],
            ])),
            ("kader", "<strong>Kleuren, vormen en materialen:</strong> <em>lila</em> (paars), <em>rosa</em> (roze), <em>hell / dunkel</em> "
                      "(licht / donker); <em>rund, eckig, dreieckig</em>; <em>aus Holz, aus Glas, aus Metall, aus Leder, aus Kunststoff</em>."),
        ]),
        dict(kop="Eten, winkels en diensten", blokken=[
            ("p", tabel(["In het restaurant", "Betekenis", "Winkel of dienst", "Wat vind je er?"], [
                ["Ich hätte gern ...", "ik had graag ...", "die Bäckerei", "brood en broodjes (das Brötchen)"],
                ["die Speisekarte", "de menukaart", "die Metzgerei", "vlees en worst"],
                ["Die Rechnung, bitte.", "de rekening, alstublieft", "die Apotheke", "medicijnen"],
                ["Guten Appetit!", "smakelijk", "die Post", "pakjes en postzegels (die Briefmarke)"],
                ["der Saft, die Marmelade, das Müsli", "sap, confituur, muesli", "der Friseur, die Reinigung", "kapper, droogkuis"],
            ])),
            ("kader", "<em>an der Kasse zahlen</em> (aan de kassa betalen), <em>im Angebot</em> (in promotie), "
                      "<em>ausverkauft</em> (uitverkocht)."),
        ]),
        dict(kop="Getallen, maten en hoeveelheden", blokken=[
            ("p", "Bij getallen tussen 21 en 99 komen <strong>eerst de eenheden</strong>: <em>fünfundvierzig</em> = 45. "
                  "<em>Dreihundertzwanzig</em> = 320."),
            ("p", tabel(["Duits", "Betekenis"], [
                ["ein Kilo, ein halbes Kilo, 250 Gramm", "1000 gram, 500 gram, 250 gram"],
                ["ein Liter, ein halber Liter", "een liter, een halve liter"],
                ["ein Esslöffel, ein Teelöffel, eine Prise", "een eetlepel, een theelepel, een snuifje"],
                ["der Zentimeter, der Meter, der Quadratmeter (m²)", "centimeter, meter, vierkante meter"],
            ])),
        ]),
        dict(kop="Communicatie en media", blokken=[
            ("p", tabel(["Duits", "Nederlands", "Duits", "Nederlands"], [
                ["die Nachricht", "het bericht (mv.: ook het nieuws)", "anrufen", "opbellen"],
                ["herunterladen", "downloaden", "das Passwort", "het wachtwoord"],
                ["der Bildschirm", "het scherm", "der Akku (aufladen)", "de batterij (opladen)"],
            ])),
            luidop("Beschrijf je kamer in vijf zinnen: wat staat er, welke kleur, waarvan is het gemaakt?"),
        ]),
    ],
    ["Miete warm: met kosten; kalt: zonder.",
     "Bestellen: Ich hätte gern ... Betalen: Die Rechnung, bitte.",
     "Getallen: eerst de eenheden. Fünfundvierzig = 45.",
     "Apotheke = medicijnen, Drogerie = zeep en shampoo, Metzgerei = vlees."],
    [
        dict(kop="In huis", opdracht="Schrijf het Duitse woord met lidwoord.", oefeningen=[
            ("rij", [("de koelkast", "der Kühlschrank"), ("de trap", "die Treppe"), ("de sleutel", "der Schlüssel"), ("de vaatwasser", "die Spülmaschine")], None, WW),
            ("kort", "Ich stehe um sieben Uhr ... (aufstehen)", "auf", W),
        ]),
        dict(kop="Winkels en eten", opdracht="Waar koop je het? Of wat zeg je?", oefeningen=[
            ("kort", "brood", "in der Bäckerei", WW),
            ("kort", "medicijnen", "in der Apotheke", WW),
            ("kort", "Je wil betalen in een restaurant.", "Die Rechnung, bitte.", WW),
            ("kies", "Wat betekent ausverkauft?", ["uitverkocht", "in promotie", "te koop"], 0),
        ]),
        dict(kop="Getallen en media", opdracht="Schrijf het getal of vertaal.", oefeningen=[
            ("rij", [("fünfundvierzig", "45"), ("dreihundertzwanzig", "320"), ("ein halbes Kilo", "500 g"), ("siebenundachtzig", "87")], None, W),
            ("rij", [("het wachtwoord", "das Passwort"), ("opbellen", "anrufen"), ("het scherm", "der Bildschirm"), ("downloaden", "herunterladen")], None, WW),
        ]),
    ],
    [
        dict(aanpak="Wandel in gedachten door je huis en benoem alles in het Duits.", waarom=[None, "Aufstehen is scheidbaar: auf staat achteraan."]),
        dict(aanpak="Leer de winkels samen met wat je er koopt.", waarom=[None, None, None, "Er is niets meer."]),
        dict(aanpak="Lees de getallen van achter naar voor: eerst de eenheden.", waarom=[None, None]),
    ],
)

# ═════════════════════════ 7. School, werk, vrije tijd, reizen en weer
thema(
    "Woordvelden: school, werk, vrije tijd, reizen en weer",
    "School en instructietaal, beroepen, de tijd, feesten, sport, vervoer, reizen, het weer en valse vrienden.",
    [
        dict(kop="School en instructietaal", blokken=[
            ("p", tabel(["Opdracht", "Wat moet je doen?", "School", "Betekenis"], [
                ["Kreuzen Sie an.", "aankruisen", "der Stundenplan", "het lessenrooster"],
                ["Ergänzen Sie.", "aanvullen", "die Hausaufgaben", "het huiswerk"],
                ["Beantworten Sie die Fragen.", "de vragen beantwoorden", "das Zeugnis", "het rapport"],
                ["Ordnen Sie zu.", "koppelen", "eine Prüfung bestehen", "slagen voor een examen"],
                ["Unterstreichen Sie.", "onderstrepen", "durchfallen", "niet slagen"],
            ])),
        ]),
        dict(kop="Beroepen en werk", blokken=[
            ("p", tabel(["Beroep", "Betekenis", "Beroep", "Betekenis"], [
                ["der Koch, die Köchin", "kok", "der Krankenpfleger, die Krankenpflegerin", "verpleger, verpleegster"],
                ["der Bäcker, die Bäckerin", "bakker", "der Rechtsanwalt, die Rechtsanwältin", "advocaat"],
                ["der Elektriker", "elektricien", "der Hausmeister", "conciërge"],
            ])),
            ("kader", "<em>das Praktikum</em> is een stage, <em>die Bewerbung</em> een sollicitatie, <em>der Lebenslauf</em> een cv."),
        ]),
        dict(kop="De tijd en feesten", blokken=[
            ("p", tabel(["Duits", "Uur", "Duits", "Betekenis"], [
                ["Viertel nach acht", "8.15", "im Mai, im Sommer", "in mei, in de zomer"],
                ["Viertel vor acht", "7.45", "am Montag, am Wochenende", "op maandag, in het weekend"],
                ["halb zehn", "9.30", "übermorgen / vorgestern", "overmorgen / eergisteren"],
            ])),
            ("p", "Feesten: <em>Heiligabend</em> (24 december), <em>Silvester</em> (31 december: <em>Guten Rutsch!</em>), "
                  "<em>Ostern</em> (<em>Frohe Ostern!</em>). <em>Der Feiertag</em> is een feestdag, <em>der Werktag</em> een werkdag."),
        ]),
        dict(kop="Vrije tijd, reizen en weer", blokken=[
            ("p", tabel(["Reizen", "Betekenis", "Weer", "Betekenis"], [
                ["die Fahrkarte nach Köln", "het treinticket naar Keulen", "Es ist bewölkt.", "het is bewolkt"],
                ["das Gleis, der Bahnsteig", "het spoor, het perron", "Es schneit. Es friert.", "het sneeuwt, het vriest"],
                ["einsteigen, aussteigen, umsteigen", "instappen, uitstappen, overstappen", "Es ist glatt.", "het is glad"],
                ["der Flughafen, der Hafen", "de luchthaven, de haven", "Es ist schwül.", "het is drukkend warm"],
                ["das Einzelzimmer, die Halbpension", "eenpersoonskamer, half pension", "das Gewitter", "het onweer"],
                ["der Koffer, der Kofferraum", "de koffer, de koffer van een auto", "Die Sonne scheint.", "de zon schijnt"],
            ])),
            ("kader", "<strong>Valse vrienden:</strong> <em>bellen</em> = blaffen (opbellen is <em>anrufen</em>); "
                      "<em>fahren</em> = rijden én varen; <em>reiten</em> = paardrijden; <em>wandern</em> = een trektocht maken "
                      "(een korte wandeling is <em>spazieren gehen</em>). <em>Die Ferien</em> en <em>der Urlaub</em> zijn allebei vakantie. "
                      "Sporten doe je vaak in een <em>Verein</em> (club)."),
            luidop("Vertel in vijf Duitse zinnen hoe je naar school gaat en wat je in het weekend doet."),
        ]),
    ],
    ["Kreuzen Sie an = aankruisen, ergänzen = aanvullen, zuordnen = koppelen.",
     "Halb zehn = 9.30. Im + maand, am + dag.",
     "Bellen = blaffen, fahren = rijden of varen, reiten = paardrijden.",
     "Einsteigen, aussteigen, umsteigen."],
    [
        dict(kop="Instructietaal en school", opdracht="Wat moet je doen of wat betekent het?", oefeningen=[
            ("rij", [("ankreuzen", "aankruisen"), ("ergänzen", "aanvullen"), ("das Zeugnis", "het rapport"), ("bestehen", "slagen")], None, W),
        ]),
        dict(kop="De tijd", opdracht="Schrijf het uur in cijfers of vul aan.", oefeningen=[
            ("rij", [("halb zehn", "9.30"), ("Viertel nach acht", "8.15"), ("Viertel vor drei", "2.45"), ("halb sieben", "6.30")], None, W),
            ("kort", "Ich habe ... Mai Geburtstag.", "im", W),
            ("kort", "Wir spielen ... Samstag Fußball.", "am", W),
        ]),
        dict(kop="Reizen, weer en valse vrienden", opdracht="Vertaal of kies.", oefeningen=[
            ("rij", [("overstappen", "umsteigen"), ("de luchthaven", "der Flughafen"), ("het onweer", "das Gewitter"), ("het treinticket", "die Fahrkarte")], None, WW),
            ("kies", "Der Hund bellt. Wat doet de hond?", ["hij blaft", "hij belt aan", "hij slaapt"], 0),
            ("waar", "Mit dem Schiff fahren betekent varen met de boot.", True),
        ]),
    ],
    [
        dict(aanpak="Leer de opdrachtwoorden: ze staan in elk examen.", waarom=[None]),
        dict(aanpak="Halb + het volgende uur: halb zehn is 9.30.", waarom=[None, "Maanden: im.", "Dagen: am."]),
        dict(aanpak="Leer de valse vrienden apart: ze lijken op Nederlands maar betekenen iets anders.", waarom=[None, "Bellen is blaffen.", "Fahren is rijden en varen."]),
    ],
)

# ═════════════════════════ 8. Naamwoorden
thema(
    "Naamwoorden, bijvoeglijke naamwoorden en naamvallen",
    "Woordgeslacht en meervoud, bepaald en onbepaald lidwoord in vier naamvallen, bijvoeglijke naamwoorden en de trappen van vergelijking.",
    [
        dict(kop="Geslacht en meervoud", blokken=[
            ("p", tabel(["Regel", "Voorbeeld"], [
                ["-chen, -lein: altijd das", "das Mädchen, das Brötchen"],
                ["-ung, -heit, -keit, -schaft: altijd die", "die Zeitung, die Freiheit, die Freundschaft"],
                ["vrouwelijke personen op -in: die", "die Lehrerin, die Ärztin"],
                ["meervoud met Umlaut en -er", "das Buch – die Bücher, der Bruder – die Brüder"],
                ["meervoud met -(e)n (vaak vrouwelijk)", "die Frau – die Frauen"],
                ["meervoud met -s (leenwoorden)", "das Handy – die Handys, das Auto – die Autos"],
            ])),
        ]),
        dict(kop="De vier naamvallen", blokken=[
            ("p", tabel(["", "mannelijk", "vrouwelijk", "onzijdig", "meervoud"], [
                ["Nominativ (onderwerp)", "der / ein", "die / eine", "das / ein", "die / –"],
                ["Akkusativ (lijdend voorwerp)", "den / einen", "die / eine", "das / ein", "die / –"],
                ["Dativ (meewerkend voorwerp)", "dem / einem", "der / einer", "dem / einem", "den / – (+ n)"],
                ["Genitiv (bezit)", "des / eines (+ s)", "der / einer", "des / eines (+ s)", "der / –"],
            ])),
            ("kader", "<em>Ich sehe <strong>den</strong> Hund</em> (Akk.). <em>Ich gebe <strong>der</strong> Frau das Buch</em> (Dat.). "
                      "<em>Das Auto <strong>des</strong> Vaters</em> (Gen.). <em>Mit <strong>den</strong> Kindern</em> (Dat. mv., met -n). "
                      "<em>Kein</em> verbuigt als <em>ein</em>: <em>Ich habe keine Zeit, kein Auto, keinen Hund.</em>"),
        ]),
        dict(kop="Bijvoeglijke naamwoorden", blokken=[
            ("p", "<strong>Predicatief</strong> (na <em>sein, werden, bleiben</em>): geen uitgang. <em>Das Wetter ist schön.</em><br>"
                  "<strong>Attributief</strong> (voor het zelfstandig naamwoord): met uitgang. Op het examen krijg je "
                  "een tabel met de verbuigingen. Na <em>der/die/das</em> vaak -e of -en, na <em>ein</em> toont de uitgang het "
                  "geslacht: <em>der schöne Tag – ein schöner Tag</em>."),
            ("p", tabel(["Zin", "Uitleg"], [
                ["Wir haben heute schönes Wetter.", "zonder lidwoord, onzijdig: -es"],
                ["Ich trinke einen heißen Tee.", "mannelijk, accusatief na einen: -en"],
                ["Ich wohne in einem kleinen Dorf.", "datief na einem: -en"],
            ])),
            ("p", tabel(["Grondwoord", "Vergrotende trap", "Overtreffende trap"], [
                ["schnell", "schneller (als)", "am schnellsten"],
                ["alt, groß", "älter, größer", "am ältesten, am größten"],
                ["gut", "besser", "am besten"],
                ["viel, gern", "mehr, lieber", "am meisten, am liebsten"],
                ["hoch, teuer", "höher, teurer", "am höchsten, am teuersten"],
            ])),
            ("kader", "Gelijk: <em>so groß wie, genauso groß wie</em>. Ongelijk: <em>größer als</em>. "
                      "<strong>Zwakke woorden</strong> (enkel herkennen): <em>der Kunde, der Student, der Junge, der Automat</em> "
                      "krijgen -(e)n buiten de nominatief: <em>Gibt es hier einen Geldautomaten?</em> Gemengd: <em>der Name, des Namens</em>."),
            luidop("Vergelijk twee vrienden of twee steden in vier zinnen met als en wie."),
        ]),
    ],
    ["-chen = das, -ung/-heit/-keit = die.",
     "Akk.: den/einen; Dat.: dem/einem, der/einer, den + n; Gen.: des + s.",
     "Na sein geen uitgang: Das Haus ist groß.",
     "Gut – besser – am besten. Größer als, so groß wie."],
    [
        dict(kop="Lidwoorden", opdracht="Vul het lidwoord in.", oefeningen=[
            ("kort", "Ich sehe ... Hund. (der)", "den", W),
            ("kort", "Ich gebe ... Frau ein Buch. (die)", "der", W),
            ("kort", "Das ist das Auto ... Vaters. (der)", "des", W),
            ("kort", "Ich spiele mit ... Kindern.", "den", W),
            ("kort", "Ich habe ... Bruder. (een)", "einen", W),
        ]),
        dict(kop="Bijvoeglijke naamwoorden", opdracht="Vul de juiste vorm in.", oefeningen=[
            ("kort", "Das Wetter ist ... (schön)", "schön", W),
            ("kort", "Ich trinke einen ... Tee. (heiß)", "heißen", W),
            ("kort", "Ein Zug ist ... als ein Fahrrad. (schnell)", "schneller", W),
            ("kort", "Ich esse am ... Pizza. (gern)", "liebsten", W),
            ("waar", "Mein Bruder ist genauso groß als ich.", False),
        ]),
    ],
    [
        dict(aanpak="Wie of wat is het in de zin? Onderwerp, lijdend voorwerp, meewerkend voorwerp of bezit?", waarom=["Lijdend voorwerp: Akk.", "Aan wie: Dat.", "Van wie: Gen.", "Mit + Dat. meervoud: den + n.", "Haben + Akk."]),
        dict(aanpak="Staat het na sein? Geen uitgang. Staat het voor het woord? Kijk in de tabel.", waarom=[None, None, None, "Gern – lieber – am liebsten.", "Gelijkheid: genauso groß wie."]),
    ],
)

# ═════════════════════════ 9. Voornaamwoorden
thema(
    "Voornaamwoorden: ook onbepaald en betrekkelijk",
    "Persoonlijke, bezittelijke, aanwijzende, vragende, onbepaalde en betrekkelijke voornaamwoorden in de naamvallen.",
    [
        dict(kop="Persoonlijke voornaamwoorden", blokken=[
            ("p", tabel(["Nominativ", "Akkusativ", "Dativ", "Nominativ", "Akkusativ", "Dativ"], [
                ["ich", "mich", "mir", "wir", "uns", "uns"],
                ["du", "dich", "dir", "ihr", "euch", "euch"],
                ["er", "ihn", "ihm", "sie", "sie", "ihnen"],
                ["sie", "sie", "ihr", "Sie (u)", "Sie", "Ihnen"],
                ["es", "es", "ihm", "", "", ""],
            ])),
            ("kader", "Ook dingen krijgen het voornaamwoord van hun geslacht: <em>Wo ist der Schlüssel? Ich finde <strong>ihn</strong> nicht.</em> "
                      "Let op het werkwoord: <em>helfen, danken, gefallen, gehören</em> nemen de Dativ (<em>ich helfe dir</em>); "
                      "<em>kennen, sehen, fragen</em> de Akkusativ (<em>ich frage sie</em>)."),
        ]),
        dict(kop="Bezittelijke voornaamwoorden", blokken=[
            ("p", tabel(["Bezitter", "Bezittelijk", "Voorbeeld"], [
                ["ich / du", "mein / dein", "mein Fahrrad, mit meinem Fahrrad"],
                ["er, es / sie", "sein / ihr", "Tom und seine Schwester, Lisa und ihre Großeltern"],
                ["wir / ihr", "unser / euer", "unser Haus, eure Hausaufgaben"],
                ["sie (mv.) / Sie", "ihr / Ihr", "Frau Müller, ist das Ihr Auto?"],
            ])),
            ("p", "De uitgang volgt <em>ein</em>: <em>Ich rufe meinen Freund an</em> (Akk. mannelijk), <em>mit meiner Mutter</em> (Dat. vrouwelijk)."),
        ]),
        dict(kop="Aanwijzend, vragend en onbepaald", blokken=[
            ("p", tabel(["Soort", "Vormen", "Voorbeeld"], [
                ["aanwijzend", "dieser, diese, dieses (zoals der, die, das)", "Dieses Buch ist spannend. Mit diesem Zug fahre ich."],
                ["vragend (personen)", "wer, wen, wem, wessen", "Wem gehört die Tasche? Wessen Buch ist das?"],
                ["vragend (keuze)", "welcher, welche, welches", "Welcher Pullover gefällt dir?"],
                ["onbepaald", "man, jemand, niemand, etwas, nichts, alle", "In Deutschland spricht man Deutsch. Hat jemand einen Kuli?"],
            ])),
        ]),
        dict(kop="Betrekkelijke voornaamwoorden", blokken=[
            ("p", "Het betrekkelijk voornaamwoord neemt <strong>geslacht en getal</strong> over van het woord waarnaar het verwijst. "
                  "De <strong>naamval</strong> hangt af van zijn rol in de bijzin. In de bijzin staat de persoonsvorm achteraan."),
            ("p", tabel(["", "mannelijk", "vrouwelijk", "onzijdig", "meervoud"], [
                ["Nominativ", "der", "die", "das", "die"],
                ["Akkusativ", "den", "die", "das", "die"],
                ["Dativ", "dem", "der", "dem", "denen"],
            ])),
            ("p", tabel(["Zin", "Waarom?"], [
                ["Das ist der Mann, <strong>der</strong> hier wohnt.", "der Mann wohnt: onderwerp, Nom."],
                ["Das ist der Film, <strong>den</strong> ich gesehen habe.", "ich habe den Film gesehen: Akk."],
                ["Die Freundin, mit <strong>der</strong> ich fahre, heißt Sara.", "mit + Dat., vrouwelijk"],
                ["Die Kinder, <strong>denen</strong> ich helfe, sind nett.", "helfen + Dat., meervoud"],
            ])),
            luidop("Beschrijf drie personen uit je klas met een betrekkelijke bijzin: Das ist die Person, die ..."),
        ]),
    ],
    ["Helfen, danken, gefallen: Dativ (mir, dir, ihm, ihr).",
     "Sein bij hij, ihr bij zij, Ihr met hoofdletter = uw.",
     "Wer – wen – wem – wessen.",
     "Betrekkelijk: geslacht van het woord, naamval uit de bijzin, werkwoord achteraan."],
    [
        dict(kop="Persoonlijk en bezittelijk", opdracht="Vul het voornaamwoord in.", oefeningen=[
            ("kort", "Kennst du Paul? Ja, ich kenne ... gut.", "ihn", W),
            ("kort", "Das ist Anna. Ich gebe ... ein Geschenk.", "ihr", W),
            ("kort", "Tom besucht ... Schwester. (zijn)", "seine", W),
            ("kort", "Ich fahre mit ... Fahrrad. (mijn)", "meinem", W),
        ]),
        dict(kop="Vragend en onbepaald", opdracht="Vul aan.", oefeningen=[
            ("kort", "... gehört die Tasche? (wie, datief)", "Wem", W),
            ("kort", "Ich habe ... gesehen. (niemand)", "niemanden", W),
            ("waar", "In Hier spricht man Deutsch betekent man: de man.", False),
        ]),
        dict(kop="Betrekkelijke voornaamwoorden", opdracht="Vul het betrekkelijk voornaamwoord in.", oefeningen=[
            ("kort", "Das ist der Bus, ... um acht fährt.", "der", W),
            ("kort", "Das ist der Bus, ... ich jeden Tag nehme.", "den", W),
            ("kort", "Das Kind, ... ich helfe, ist sechs.", "dem", W),
            ("kort", "Die Kinder, ... im Park spielen, sind laut.", "die", W),
        ]),
    ],
    [
        dict(aanpak="Welke rol heeft het woord? En welke naamval vraagt het werkwoord?", waarom=["Kennen + Akk.", "Wie krijgt iets: Dat.", "Die Schwester: seine.", "Mit + Dat., onzijdig: meinem."]),
        dict(aanpak="Leer de reeks wer, wen, wem, wessen.", waarom=["Gehören + Dat.", "Niemand in de Akk.: niemanden.", "Man is men."]),
        dict(aanpak="Maak van de bijzin een gewone zin: der Bus fährt, ich nehme den Bus, ich helfe dem Kind.", waarom=["Onderwerp: der.", "Lijdend voorwerp: den.", "Helfen + Dat.: dem.", "Onderwerp meervoud: die."]),
    ],
)

# ═════════════════════════ 10. Präsens, Imperativ, Perfekt en Präteritum
thema(
    "Präsens, Imperativ, Perfekt en Präteritum",
    "Infinitief, persoonsvorm en voltooid deelwoord; de tegenwoordige tijd, de gebiedende wijs en de twee verleden tijden.",
    [
        dict(kop="Drie vormen herkennen", blokken=[
            ("p", tabel(["Vorm", "Voorbeeld", "Herken je aan"], [
                ["infinitief", "gehen", "staat na een modaal werkwoord of werden achteraan: Ich muss jetzt gehen."],
                ["persoonsvorm", "geht, ging", "past zich aan het onderwerp aan en staat op de tweede plaats"],
                ["voltooid deelwoord", "gegangen", "staat achteraan, samen met haben of sein"],
            ])),
        ]),
        dict(kop="Präsens en Imperativ", blokken=[
            ("p", tabel(["", "machen", "fahren", "lesen", "sein", "haben", "wissen"], [
                ["ich", "mache", "fahre", "lese", "bin", "habe", "weiß"],
                ["du", "machst", "fährst", "liest", "bist", "hast", "weißt"],
                ["er/sie/es", "macht", "fährt", "liest", "ist", "hat", "weiß"],
                ["wir", "machen", "fahren", "lesen", "sind", "haben", "wissen"],
                ["ihr", "macht", "fahrt", "lest", "seid", "habt", "wisst"],
                ["sie / Sie", "machen", "fahren", "lesen", "sind", "haben", "wissen"],
            ])),
            ("kader", "Sterke werkwoorden veranderen bij du en er: a → ä (<em>schlafen, schläft</em>), e → i (<em>essen, isst; sprechen, spricht</em>), "
                      "e → ie (<em>lesen, liest</em>). Stam op -t of -d: <em>du arbeitest</em>."),
            ("p", tabel(["Imperativ", "du", "ihr", "Sie"], [
                ["kommen", "Komm!", "Kommt!", "Kommen Sie!"],
                ["geben", "Gib!", "Gebt!", "Geben Sie!"],
                ["essen", "Iss!", "Esst!", "Essen Sie!"],
                ["sein", "Sei!", "Seid!", "Seien Sie!"],
            ])),
        ]),
        dict(kop="Perfekt", blokken=[
            ("p", "<strong>haben of sein + voltooid deelwoord achteraan.</strong> Sein bij beweging naar een plaats en bij "
                  "verandering, en bij <em>bleiben</em> en <em>sein</em>: <em>Ich bin ins Kino gegangen. Wir sind drei Tage geblieben.</em>"),
            ("p", tabel(["Soort", "Vorm", "Voorbeeld"], [
                ["zwak", "ge- + stam + -t", "kaufen – gekauft, spielen – gespielt"],
                ["sterk", "ge- + (veranderde) stam + -en", "schreiben – geschrieben, trinken – getrunken, essen – gegessen"],
                ["scheidbaar", "voorvoegsel + ge + ...", "aufstehen – aufgestanden, anrufen – angerufen"],
                ["onscheidbaar en -ieren", "zonder ge-", "besuchen – besucht, verstehen – verstanden, telefonieren – telefoniert"],
            ])),
        ]),
        dict(kop="Präteritum", blokken=[
            ("p", "In verhalen, verslagen en kranten gebruikt men het Präteritum. Ook in gesprekken zegt men "
                  "<em>ich war, ich hatte</em> en <em>ich konnte</em>."),
            ("p", tabel(["Infinitief", "Präteritum", "Perfekt", "Infinitief", "Präteritum", "Perfekt"], [
                ["sein", "war", "ist gewesen", "kommen", "kam", "ist gekommen"],
                ["haben", "hatte", "hat gehabt", "fahren", "fuhr", "ist gefahren"],
                ["machen", "machte", "hat gemacht", "gehen", "ging", "ist gegangen"],
                ["denken", "dachte", "hat gedacht", "sehen", "sah", "hat gesehen"],
                ["finden", "fand", "hat gefunden", "können", "konnte", "hat gekonnt"],
            ])),
            ("kader", "<em>Ich konnte</em> (Präteritum: ik kon) en <em>ich könnte</em> (Konjunktiv II: ik zou kunnen): de Umlaut maakt het verschil."),
            luidop("Vertel in vijf zinnen in het Perfekt wat je gisteren gedaan hebt."),
        ]),
    ],
    ["Persoonsvorm op plaats 2, infinitief en deelwoord achteraan.",
     "Du fährst, er liest, du isst: let op de klinkerwissel.",
     "Imperativ du: Komm! Gib! Iss! — zonder du en zonder -st.",
     "Perfekt met sein bij beweging en bij bleiben; zwak ge-...-t, sterk ge-...-en."],
    [
        dict(kop="Präsens en Imperativ", opdracht="Vul de juiste vorm in.", oefeningen=[
            ("kort", "du ... (fahren)", "fährst", W),
            ("kort", "er ... (lesen)", "liest", W),
            ("kort", "ihr ... (wissen)", "wisst", W),
            ("kort", "Imperativ du: ... mir das Salz! (geben)", "Gib", W),
            ("kort", "Imperativ Sie: ... Sie Platz! (nehmen)", "Nehmen", W),
        ]),
        dict(kop="Perfekt", opdracht="Vul haben of sein en het deelwoord in.", oefeningen=[
            ("kort", "Ich ... gestern ins Kino ... (gehen)", "bin ... gegangen", WW),
            ("kort", "Wir ... Karten ... (spielen)", "haben ... gespielt", WW),
            ("kort", "Sie ... ihre Oma ... (besuchen)", "hat ... besucht", WW),
        ]),
        dict(kop="Präteritum", opdracht="Schrijf het Präteritum (er).", oefeningen=[
            ("rij", [("sein", "war"), ("kommen", "kam"), ("fahren", "fuhr"), ("denken", "dachte")], None, W),
        ]),
    ],
    [
        dict(aanpak="Let op de klinkerwissel bij du en er.", waarom=["A wordt ä.", "E wordt ie.", "Ihr wisst.", "Geben: du gibst, dus Gib!", "Met Sie: werkwoord vooraan."]),
        dict(aanpak="Beweging naar een plaats: sein. Anders: haben.", waarom=[None, None, "Onscheidbaar be-: geen ge-."]),
        dict(aanpak="Leer de sterke werkwoorden in rijtjes: kommen, kam, gekommen.", waarom=[None]),
    ],
)

# ═════════════════════════ 11. Futur, Konjunktiv II, Konjunktiv I en passief
thema(
    "Futur, Konjunktiv II, Konjunktiv I en passief",
    "De toekomende tijd, beleefd vragen en wensen met de Konjunktiv II, en de Konjunktiv I en de lijdende vorm herkennen.",
    [
        dict(kop="Futur I", blokken=[
            ("p", "<strong>werden + infinitief achteraan.</strong> <em>Nächstes Jahr werde ich in Berlin studieren.</em> "
                  "Ich werde, du wirst, er wird, wir werden, ihr werdet, sie werden."),
            ("kader", "Zonder infinitief is <em>werden</em> gewoon <em>worden</em>: <em>Ich werde Lehrer.</em> "
                      "Met een tijdsbepaling volstaat vaak het Präsens: <em>Morgen fahre ich nach Berlin.</em>"),
        ]),
        dict(kop="Konjunktiv II: beleefd, wensen en raad", blokken=[
            ("p", tabel(["Werkwoord", "Konjunktiv II", "Gebruik"], [
                ["haben", "ich hätte", "Ich hätte gern einen Kaffee."],
                ["sein", "ich wäre", "Ich wäre gern Pilot."],
                ["können", "ich könnte", "Könnte ich bitte ein Glas Wasser haben?"],
                ["dürfen", "ich dürfte", "Dürfte ich kurz Ihr Telefon benutzen?"],
                ["müssen / sollen", "ich müsste / ich sollte", "Du solltest mehr Wasser trinken."],
                ["andere werkwoorden", "würde + infinitief", "Würden Sie mir bitte helfen? Ich würde gern nach Island fahren."],
            ])),
            ("kader", "Onwerkelijk: <em>Wenn ich mehr Zeit hätte, würde ich mehr lesen.</em> Raad: <em>An deiner Stelle würde ich ...</em> "
                      "De Umlaut maakt het verschil: <em>hatte, war, konnte</em> (verleden) tegenover <em>hätte, wäre, könnte</em>."),
        ]),
        dict(kop="Konjunktiv I herkennen", blokken=[
            ("p", "Kranten en het nieuws geven met de Konjunktiv I weer <strong>wat iemand anders gezegd heeft</strong> "
                  "(indirecte rede). Je moet die vormen enkel herkennen en begrijpen."),
            ("p", tabel(["Gewoon", "Konjunktiv I", "Voorbeeld"], [
                ["er ist", "er sei", "Der Sprecher sagte, der Unfall sei gegen 22 Uhr passiert."],
                ["er hat", "er habe", "Er sagte, er habe keine Zeit. (= Ich habe keine Zeit.)"],
                ["er kommt", "er komme", "Der Präsident sagte, er komme morgen."],
            ])),
        ]),
        dict(kop="De lijdende vorm herkennen", blokken=[
            ("p", "<strong>werden + voltooid deelwoord.</strong> Wie de handeling doet, staat na <em>von</em>. "
                  "Ook dit moet je enkel herkennen en begrijpen."),
            ("p", tabel(["Duits", "Nederlands"], [
                ["Das Museum wird renoviert.", "het museum wordt gerenoveerd"],
                ["Beide Männer wurden gerettet.", "beide mannen werden gered"],
                ["Sie wurden von einem Hubschrauber gefunden.", "ze werden door een helikopter gevonden"],
                ["Hier wird nicht geraucht.", "hier wordt niet gerookt"],
            ])),
            luidop("Bestel in een café beleefd drie dingen met Ich hätte gern ... en Könnte ich ...?"),
        ]),
    ],
    ["Futur: werden + infinitief achteraan.",
     "Beleefd: hätte, wäre, könnte, würde + infinitief.",
     "Konjunktiv I (sei, habe): iemand anders zegt het.",
     "Passief: werden + deelwoord, von = door."],
    [
        dict(kop="Futur en Konjunktiv II", opdracht="Vul aan.", oefeningen=[
            ("kort", "Nächstes Jahr ... ich in Berlin studieren.", "werde", W),
            ("kort", "Ich ... gern ein Stück Kuchen. (haben, beleefd)", "hätte", W),
            ("kort", "... Sie mir bitte helfen? (zou u)", "Würden", W),
            ("kort", "Wenn ich reich ..., würde ich reisen. (sein)", "wäre", W),
            ("kies", "Wat betekent Ich könnte dir helfen?", ["ik zou je kunnen helpen", "ik kon je helpen", "ik kan je helpen"], 0),
        ]),
        dict(kop="Herkennen", opdracht="Wat betekent het in het Nederlands?", oefeningen=[
            ("kort", "Das Haus wurde 1900 gebaut.", "het huis werd in 1900 gebouwd", WW),
            ("kort", "Er sagte, er sei krank.", "hij zei dat hij ziek was / is", WW),
            ("waar", "In Er wird Lehrer staat een lijdende vorm.", False),
        ]),
    ],
    [
        dict(aanpak="Zoek het hulpwerkwoord: werden + infinitief is Futur, hätte en würde zijn Konjunktiv II.", waarom=[None, "Ich hätte gern: beleefd bestellen.", None, "Onwerkelijk: wäre.", "Könnte met Umlaut: zou kunnen."]),
        dict(aanpak="Werden + deelwoord: lijdende vorm. Sei en habe: indirecte rede.", waarom=[None, None, "Zonder deelwoord betekent werden worden."]),
    ],
)

# ═════════════════════════ 12. Zinsbouw, voegwoorden, voorzetsels en uitspraak
thema(
    "Zinsbouw, voegwoorden, voorzetsels en uitspraak",
    "Soorten zinnen, zinsdelen, Satzklammer, neven- en onderschikking, voorzetsels, bijwoorden, telwoorden, uitspraak en spelling.",
    [
        dict(kop="Zinnen en zinsdelen", blokken=[
            ("p", tabel(["Soort zin", "Voorbeeld"], [
                ["mededelend", "Morgen fahren wir nach Hamburg."],
                ["vragend", "Kommst du mit? / Wann kommst du?"],
                ["bevelend", "Mach bitte das Licht aus!"],
                ["uitroepend", "Was für ein schöner Tag!"],
                ["ontkennend", "Ich habe keinen Hunger. Er kommt heute nicht."],
                ["bevestigend", "Ja, gern. / Doch! (op een ontkennende vraag)"],
            ])),
            ("p", "Zinsdelen: <strong>onderwerp</strong> (Nom.), <strong>persoonsvorm</strong>, <strong>lijdend voorwerp</strong> (Akk.), "
                  "<strong>meewerkend voorwerp</strong> (Dat.), <strong>bijwoordelijke bepaling</strong> (wanneer? waar? hoe?) en het "
                  "<strong>gezegde</strong>. <em>Ich schenke meiner Mutter (MV) Blumen (LV).</em>"),
        ]),
        dict(kop="Woordvolgorde", blokken=[
            ("p", tabel(["Regel", "Voorbeeld"], [
                ["persoonsvorm op plaats 2", "Morgen <strong>fahren</strong> wir nach Hamburg."],
                ["Satzklammer: tweede deel achteraan", "Ich <strong>rufe</strong> dich morgen <strong>an</strong>. Er <strong>ist</strong> gestern <strong>angekommen</strong>."],
                ["nevenschikkend: und, oder, aber, denn, sondern", "Ich komme nicht, denn ich <strong>habe</strong> keine Zeit."],
                ["onderschikkend: weil, dass, wenn, ob, obwohl, als", "Ich komme nicht, weil ich keine Zeit <strong>habe</strong>."],
                ["bijzin vooraan: persoonsvorm meteen daarna", "Wenn es regnet, <strong>bleiben</strong> wir zu Hause."],
            ])),
            ("kader", "<em>Nicht ..., sondern ...</em>: niet ..., maar wel. <em>Ob</em>: of (bij een ja-neevraag). "
                      "<em>Als</em> + verleden: één keer of één periode (<em>Als ich klein war ...</em>)."),
        ]),
        dict(kop="Voorzetsels, bijwoorden en telwoorden", blokken=[
            ("p", tabel(["Altijd Akkusativ", "Altijd Dativ", "Wechselpräpositionen"], [
                ["für, ohne, durch, gegen, um", "mit, bei, von, zu, aus, nach, seit", "in, an, auf, über, unter, vor, hinter, neben, zwischen"],
            ])),
            ("p", "Wechselpräpositionen: <strong>waar?</strong> → Dativ (<em>Das Buch liegt auf dem Tisch</em>), "
                  "<strong>waarheen?</strong> → Akkusativ (<em>Ich lege das Buch auf den Tisch</em>). Samentrekkingen: "
                  "<em>im, ins, am, zum, zur</em>. Naar een stad: <em>nach Berlin</em>; wonen: <em>in Gent</em>. "
                  "<em>Wegen</em> + Genitiv: <em>wegen des Regens</em>."),
            ("p", "Bijwoorden: <em>immer, oft, manchmal, selten, nie</em> (altijd, vaak, soms, zelden, nooit); <em>viel, sehr, gern</em>. "
                  "Rangtelwoorden: <em>am dritten Mai</em> (am 3. Mai), <em>im zweiten Stock</em> (2. Stock)."),
        ]),
        dict(kop="Uitspraak en spelling", blokken=[
            ("p", tabel(["Schrijf je", "Klinkt als", "Voorbeeld"], [
                ["ei", "aai", "mein, Wein"], ["ie", "ie", "Liebe, Wien"], ["eu, äu", "oi", "heute, Häuser"],
                ["ö / ü", "eu / uu", "schön, müde"], ["ch na a, o, u", "zoals ch in lach", "Buch, machen"],
                ["ch na i, e, l", "zachter, bijna sj", "ich, Milch"], ["z", "ts", "Zeit"], ["v", "f", "Vater"],
            ])),
            ("kader", "Hoofdletter bij elk zelfstandig naamwoord. <em>ß</em> na een lange klinker of tweeklank (<em>Straße, heißen</em>), "
                      "<em>ss</em> na een korte (<em>dass, essen</em>). Klemtoon op het scheidbare voorvoegsel: <em>ANrufen, AUFstehen</em>."),
            luidop("Lees de voorbeeldwoorden uit de klankentabel hardop. Let op het verschil tussen Wein en Wien."),
        ]),
    ],
    ["Persoonsvorm op plaats 2; bij weil, dass, wenn, ob, obwohl achteraan.",
     "Denn = want (gewone volgorde), weil = omdat (werkwoord achteraan).",
     "Waar? Dativ. Waarheen? Akkusativ.",
     "Ei = aai, ie = ie. ß na een lange klinker."],
    [
        dict(kop="Woordvolgorde", opdracht="Zet de woorden tussen haakjes op de juiste plaats.", oefeningen=[
            ("open", "Ich komme nicht, weil ich (habe / keine Zeit).", "Ich komme nicht, weil ich keine Zeit habe.", 1),
            ("open", "Morgen (wir / fahren) nach Hamburg.", "Morgen fahren wir nach Hamburg.", 1),
            ("open", "Ich (dich / rufe / an) morgen.", "Ich rufe dich morgen an.", 1),
            ("kort", "Nicht Paul, ... Lisa hat gewonnen.", "sondern", W),
            ("kort", "Ich weiß nicht, ... er kommt. (of)", "ob", W),
        ]),
        dict(kop="Voorzetsels", opdracht="Vul het lidwoord of het voorzetsel in.", oefeningen=[
            ("kort", "Ich lege das Buch auf ... Tisch. (waarheen?)", "den", W),
            ("kort", "Das Buch liegt auf ... Tisch. (waar?)", "dem", W),
            ("kort", "Ich gehe ... Arzt. (zu dem)", "zum", W),
            ("kort", "Ich fahre ... Berlin.", "nach", W),
        ]),
        dict(kop="Uitspraak en spelling", opdracht="Kies of beslis.", oefeningen=[
            ("kies", "Welk woord is juist geschreven?", ["die Straße", "die Strase", "die strasse"], 0),
            ("waar", "Ei in mein klinkt zoals ie in Liebe.", False),
            ("waar", "In anrufen ligt de klemtoon op an.", True),
        ]),
    ],
    [
        dict(aanpak="Zoek eerst het voegwoord: onderschikkend stuurt de persoonsvorm naar het einde.", waarom=["Weil: habe achteraan.", "Morgen staat vooraan, dus fahren op plaats 2.", "Scheidbaar: an achteraan.", "Na nicht: sondern.", "Ja-neevraag: ob."]),
        dict(aanpak="Waar of waarheen? Dat beslist de naamval.", waarom=["Beweging: Akk.", "Plaats: Dat.", None, "Stad zonder lidwoord: nach."]),
        dict(aanpak="Zeg het woord hardop en luister.", waarom=["Lange a: ß.", "Ei klinkt als aai.", None]),
    ],
)

if __name__ == "__main__":
    for k, b in BUNDELS.items():
        print(k, sum(len(r["oefeningen"]) for r in OEFENBUNDELS["oefenbundel-" + k]["reeksen"]))
