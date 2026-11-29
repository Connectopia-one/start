"""Participium, AcI en teksten lezen — pittig (✨ Spark, Latijn).

Bij de gewone hoofdstukken s17-s20: het participium praesens en perfectum, de
accusativus met infinitivus, woordvolgorde en tekstopbouw, en een ongeziene
tekst aanpakken. Met een nieuw kort tekstje over Arion en de dolfijn (naar
Herodotus I, 23-24), in eenvoudig Latijn."""
from .vormen import J, F, mk, inv, tabel, keuze, volgorde, koppel, sorteer, sleep, open_, casus

ARION = ("Lees: Arion, cantor clarus, in nave ad Graeciam navigabat. Nautae, pecuniam eius cupientes, eum necare volebant. "
         "Arion, mortem timens, nautas oravit: 'Sinite me cantare!' Deinde in mare desiluit. "
         "Delphinus, cantu motus, Arionem in tergo ad litus portavit. "
         "(cantor: zanger; clarus: beroemd; cupientes: begerig naar; sinite: laat toe; delphinus: dolfijn; cantus: het gezang; tergum: de rug; litus: de kust)")

VRAGEN = [
    casus(ARION, [
        mk("Welk woord is een participium praesens?", ["timens", "motus", "clarus", "cantor"], 0,
           "Timens, timentis: vrezend, terwijl hij vreesde. Motus is participium perfectum, clarus een bijvoeglijk naamwoord en cantor een zelfstandig naamwoord."),
        mk("Waarom wilden de zeelieden Arion doden?", ["Ze wilden zijn geld.", "Hij zong te luid.", "Hij was een vijand.", "Ze vreesden de dolfijn."], 0,
           "Pecuniam eius cupientes: begerig naar zijn geld. Het participium geeft hier de reden."),
        mk("Hoe vertaal je Delphinus, cantu motus, Arionem portavit het best?", ["Ontroerd door het gezang droeg de dolfijn hem.", "De dolfijn droeg Arion al zingend naar huis.", "Arion, ontroerd door de dolfijn, droeg hem.", "De dolfijn bewoog het gezang naar Arion toe."], 0,
           "Motus is participium perfectum passief en hoort bij delphinus. Cantu is een ablatief: door het gezang."),
        mk("Naar wie verwijst eius in pecuniam eius?", ["naar Arion", "naar de zeelieden", "naar de dolfijn", "naar Griekenland"], 0,
           "Eius is enkelvoud en verwijst naar iemand anders dan het onderwerp (nautae): naar Arion."),
        volgorde("Zet het verhaal van Arion in de juiste volgorde.",
                 ["Arion vaart naar Griekenland", "de zeelieden willen hem doden", "Arion vraagt om te mogen zingen", "hij springt in zee", "een dolfijn brengt hem naar de kust"],
                 "Deinde (daarna) helpt je de volgorde te volgen. Het participium timens zegt waarom Arion smeekt."),
    ]),
    mk("Welke zin bevat een AcI?", ["Nautae dicunt Arionem abesse.", "Nautae Arionem in mare iaciunt.", "Arion in mari cum delphino natat.", "Arion, mortem timens, nautas orat."], 0,
       "Na dicunt volgt een accusatief (Arionem) met een infinitief (abesse): de zeelieden zeggen dat Arion weg is."),
    mk("Hoe vertaal je Puto te verum dicere?", ["Ik denk dat jij de waarheid zegt.", "Ik denk dat ik de waarheid zeg.", "Jij denkt dat ik de waarheid spreek.", "Ik zeg jou de waarheid te denken."], 0,
       "Puto (ik denk) met een AcI: te (jij, accusatief) verum dicere (de waarheid zeggen)."),
    keuze("In Arion dicit se cantorem esse verwijst se naar [[*Arion zelf|iemand anders|de zeelieden]] en cantorem staat in de accusatief omdat het [[*naamwoordelijk gezegde in de AcI is|lijdend voorwerp van dicit is|een aanspreking is]].",
          "Se verwijst in een AcI naar het onderwerp van de hoofdzin. Het naamwoordelijk gezegde congrueert met se: accusatief."),
    tabel("Klopt dit over het participium?",
          [("Een participium perfectum is meestal passief.", J), ("Bij een deponens is het participium perfectum actief.", J), ("Een participium congrueert met zijn woord.", J),
           ("Timens betekent gevreesd.", F), ("Motus is een participium praesens.", F), ("Een participium heeft geen geslacht.", F)],
          "Timens betekent vrezend (praesens). Motus is participium perfectum. Een participium heeft wel geslacht, getal en naamval."),
    mk("Waarom staat Arionem vooraan in Arionem nautae necare volebant?", ["om de nadruk op Arion te leggen", "omdat het het onderwerp is", "omdat het een vocatief is", "omdat een accusatief altijd vooraan staat"], 0,
       "Arionem is lijdend voorwerp; de zeelieden (nautae) zijn het onderwerp. Een woord vooraan zetten geeft nadruk: Arion, die wilden ze doden."),
    mk("In welke zin staat een hyperbaton?", ["Magnam Arion pecuniam habebat.", "Arion magnam pecuniam habebat.", "Arion pecuniam habebat.", "Pecuniam Arion habebat."], 0,
       "Magnam en pecuniam horen bij elkaar, maar Arion staat ertussen. Zo valt magnam extra op: héél veel geld."),
    sleep("Vul in: Nautae Arionem [[cantantem]] audiverunt. Delphinus, cantu [[motus]], eum servavit.",
          ["cantans", "motum"],
          "Cantantem hoort bij Arionem (accusatief): ze hoorden Arion zingen. Motus hoort bij delphinus (nominatief)."),
    mk("Je kent het woord litus niet. Wat helpt je het best?", ["Het Franse littoral en de zin.", "Het Nederlandse woord lid of lijst.", "Het Engelse woord little (klein).", "Het Nederlandse woord liter voor water."], 0,
       "Littoral (kust) in het Frans, en een dolfijn die iemand naar een plaats brengt: de kust. Dwaalsporen zoals liter of little helpen niet."),
    mk("Welke tekst past het best bij het verhaal van Arion?", ["een sage met een wonder", "een brief aan een vriend", "een wet van de staat", "een verslag van een veldslag"], 0,
       "Een dolfijn die een zanger redt: een sage met een wonderlijke wending, zoals bij Androclus en de leeuw."),
    mk("Welke vorm hoort in: Magister dicit discipulos bene ... (dat de leerlingen goed leren)?", ["discere", "discunt", "discentes", "discant"], 0,
       "Na dicit: een AcI. Discipulos in de accusatief, en de persoonsvorm als infinitief: discere."),
    mk("Hoe vertaal je Romani hostes fugientes viderunt het best?", ["De Romeinen zagen de vijanden vluchten.", "De vluchtende Romeinen zagen de vijanden.", "De vijanden zagen de Romeinen vluchten.", "De Romeinen vluchtten voor de vijanden."], 0,
       "Fugientes is accusatief, want het hoort bij hostes, het lijdend voorwerp van viderunt."),
    sorteer("Participium praesens of participium perfectum?", ["praesens", "perfectum"],
            [["cupientes", "praesens"], ["motus", "perfectum"], ["timens", "praesens"], ["servatus", "perfectum"], ["natantem", "praesens"], ["locutus", "perfectum"]],
            "Praesens: -ns, -ntis (tegelijk). Perfectum: -tus of -sus (eerder). Locutus is van het deponens loqui: die gesproken had."),
    koppel("Koppel het leesbegrip aan wat het is.",
           [["leeseenheid", "woorden die bij elkaar horen"], ["signaalwoord", "toont het verband tussen zinnen"], ["verwijswoord", "staat voor iets wat al genoemd is"], ["inversie", "een woord vooraan voor de nadruk"], ["hyperbaton", "woorden die bij elkaar horen, uit elkaar gezet"]],
           ["een fout van de schrijver"],
           "Inversie en hyperbaton zijn geen fouten: de schrijver kiest ze om iets in de verf te zetten."),
    tabel("Volgt er na dit werkwoord vaak een AcI?",
          [("sperat (hoopt)", J), ("narrat (vertelt)", J), ("navigat (vaart)", F), ("desilit (springt naar beneden)", F), ("natat (zwemt)", F)],
          "Een AcI volgt na werkwoorden van zeggen, denken, weten, hopen of zien. Varen, springen en zwemmen horen daar niet bij."),
    open_("Vat het verhaal van Arion samen in twee zinnen. Leg daarna uit welk woord in de tekst zegt waarom de dolfijn hem helpt.",
          "Arion is een beroemde zanger die op een schip door de zeelieden bedreigd wordt omdat ze zijn geld willen. Hij springt in zee en een dolfijn brengt hem veilig naar de kust. Cantu motus zegt waarom: de dolfijn was ontroerd door zijn gezang.",
          "Zoek het participium bij delphinus."),
]
