# -*- coding: utf-8 -*-
from _b import *

TITEL = "Lectuur: het literaire leven in Rome, van de republiek tot Augustus"
BRON = ("Eigen tekst van Connectopia, op basis van de Latijnse teksten in deze cursus (Plautus, Catullus, Cicero, Vergilius, Horatius) en algemene naslagwerken over de Latijnse literatuur. "
        "Er werd niets uit die boeken overgenomen.")
INLEIDING = ("Waar gaat het over? Dit hoofdstuk heeft geen Latijnse tekst. Je leest een Nederlandse tekst over hoe Romeinse schrijvers leefden en werkten: wie betaalde hen, hoe werden boeken verspreid, en wat veranderde er onder keizer Augustus? "
             "Lees de tekst goed, tik op een onderstreept woord voor de betekenis.")
TEKST = """Grieken als voorbeeld

De Latijnse literatuur begon laat. Pas in de derde eeuw voor Christus vertaalde Livius Andronicus, een Griekse slaaf, de Odyssee in het Latijn. Daarna bewerkten Plautus en Terentius Griekse komedies voor het Romeinse publiek. De Romeinen namen niet alleen verhalen over, maar ook genres en metra: het epos, de tragedie, de komedie, het lyrische gedicht. Die navolging (imitatio) was geen kopiëren; het doel was de Grieken te evenaren en zelfs te overtreffen (aemulatio).

Otium en negotium

Een Romeinse man van stand hoorde zich bezig te houden met politiek, rechtspraak en oorlog: het negotium. Schrijven en lezen gebeurde in zijn vrije tijd, het otium. Cicero schreef zijn filosofische werken vooral wanneer hij politiek buitenspel stond. Dichters als Catullus kozen bewust voor een leven van otium, liefde en kunst, en lachten met de strenge oude mannen die daarop neerkeken.

Catullus hoorde bij een groep jonge dichters die Cicero spottend de neoteroi, de nieuwlichters, noemde. Ze volgden de Griekse dichters uit Alexandrië: korte, verfijnde gedichten vol geleerdheid in plaats van lange epen.

Beschermheren

Er bestond geen auteursrecht en een schrijver verdiende weinig aan de verkoop van zijn boeken. Wie niet rijk was, had een beschermheer (patronus) nodig. De bekendste was Gaius Maecenas, een vriend en raadgever van Augustus. Hij steunde Vergilius, Horatius en Propertius. Horatius kreeg van hem een landgoed in de Sabijnse heuvels. Ons woord mecenas komt van zijn naam.

Die steun had een prijs: de dichters schreven ook over de vrede en de grootheid van Rome onder Augustus. Vergilius maakte van de Aeneis een epos over de oorsprong van Rome en van de familie van Augustus. Toch zijn hun werken geen eenvoudige propaganda: de Aeneis toont ook het lijden van Dido en de prijs van de macht.

Hoe kwam een boek bij de lezer?

Een boek was een papyrusrol (volumen). Rijke Romeinen lieten slaven kopieën maken; boekhandelaars verkochten afschriften. Een nieuw werk werd vaak eerst voorgelezen voor vrienden of een publiek: de recitatio. Zo kon de schrijver reacties horen voor hij het werk uitgaf. Augustus liet de eerste openbare bibliotheken van Rome bouwen.

De gouden eeuw

De periode van Cicero tot de dood van Augustus (14 na Christus) noemen we de gouden eeuw van de Latijnse literatuur. Daarna volgde de zilveren eeuw, met schrijvers als Seneca, Martialis en Tacitus. Onder de latere keizers werd het gevaarlijker om vrij te schrijven: de dichter Ovidius werd door Augustus verbannen, en onder Tiberius werden de boeken van Cremutius Cordus verbrand."""
WOORDEN = Wl(
    ("imitatio", "de navolging"),
    ("aemulatio", "de wedijver: proberen te overtreffen"),
    ("negotium", "de bezigheid, het werk, de politiek"),
    ("otium", "de vrije tijd"),
    ("neoteroi", "de nieuwlichters, de jonge dichters"),
    ("patronus", "de beschermheer"),
    ("mecenas", "een rijke beschermer van kunstenaars"),
    ("volumen", "de boekrol"),
    ("recitatio", "de voorlezing"),
)

VRAGEN = [
    mk("Wie vertaalde als eerste de Odyssee in het Latijn?",
       ["Livius Andronicus", "Vergilius, de dichter van de Aeneis", "Cicero, de redenaar", "Homerus zelf"], 0,
       "Livius Andronicus, een Griekse slaaf uit Tarente, in de derde eeuw voor Christus. Met hem begint de Latijnse literatuur."),
    tabel("Klopt dit over imitatio en aemulatio?",
          [("Imitatio is navolging van Griekse voorbeelden.", J),
           ("Aemulatio is proberen de voorbeelden te overtreffen.", J),
           ("Imitatio betekende gewoon letterlijk kopiëren.", F),
           ("De Romeinen vonden zelf alle genres en metra uit.", F)],
          "Catullus 51 bewerkt Sappho, Vergilius volgt Homerus: telkens met eigen accenten."),
    mk("Wat is het verschil tussen otium en negotium?",
       ["vrije tijd tegenover werk", "rijkdom tegenover armoede", "oorlog tegenover vrede", "Grieks tegenover Latijn"], 0,
       "Negotium is nec-otium: geen vrije tijd. Politiek en rechtspraak hoorden bij het negotium, literatuur bij het otium."),
    mk("Wanneer schreef Cicero vooral zijn filosofische werken?",
       ["zonder politieke rol", "toen hij consul was in Rome", "als jonge student in Athene", "in de gevangenis"], 0,
       "Toen Caesar de macht had, kon Cicero weinig doen in de politiek. Hij gebruikte zijn otium om te schrijven."),
    mk("Wie waren de neoteroi?",
       ["jonge dichters", "Griekse filosofen uit Athene", "Romeinse generaals", "boekhandelaars in Rome"], 0,
       "Cicero noemde hen spottend de nieuwlichters. Ze schreven korte, verfijnde gedichten naar het voorbeeld van Alexandrië."),
    tabel("Wat waren de kenmerken van de poëzie van de neoteroi?",
          [("Korte gedichten.", J),
           ("Veel geleerdheid.", J),
           ("Lange epen over oorlogen.", F),
           ("Een voorbeeld in de oude Romeinse strijdliederen.", F)],
          "Ze kozen voor het kleine en verfijnde, tegen de lange, ouderwetse epen in."),
    mk("Waarom had een schrijver een patronus nodig?",
       ["boeken brachten weinig op", "het was verplicht", "anders mocht hij niet schrijven", "om Grieks te leren"], 0,
       "Er was geen auteursrecht. Een rijke beschermheer gaf geld, een huis of een landgoed."),
    tabel("Klopt dit over Maecenas?",
          [("Hij was een vriend en raadgever van Augustus.", J),
           ("Hij steunde Vergilius en Horatius.", J),
           ("Hij gaf Horatius een landgoed.", J),
           ("Hij was zelf keizer.", F),
           ("Hij verbood dichters over Augustus te schrijven.", F)],
          "Horatius reisde met hem naar Brundisium (Saturae I,5). Ons woord mecenas komt van zijn naam."),
    mk("Waarom zijn de werken van Vergilius geen eenvoudige propaganda?",
       ["ze tonen ook lijden", "ze zijn tegen Augustus", "ze gaan niet over Rome", "ze zijn grappig"], 0,
       "De Aeneis prijst Rome, maar toont ook het verdriet van Dido, de dood van Nisus en Euryalus en de prijs van de macht."),
    keuze("Een Romeins boek was een [[*papyrusrol|gebonden boek van papier|wastafeltje]]. In het Latijn heet dat een [[*volumen|codex|liber pictus]].",
          "Volumen komt van volvere, rollen. Later kwam de codex, een boek met bladzijden, zoals wij het kennen."),
    mk("Wat is een recitatio?",
       ["een voorlezing", "een toneelstuk in het theater", "een rechtszaak op het forum", "een gebed in de tempel"], 0,
       "De schrijver las zijn werk voor aan vrienden of een publiek, en kon zo reacties horen voor hij het uitgaf."),
    mk("Wie liet de eerste openbare bibliotheken in Rome bouwen?",
       ["Augustus", "Cicero", "Catullus", "Nero"], 0,
       "Onder Augustus kwamen er openbare bibliotheken, met Griekse en Latijnse boeken."),
    tabel("Welke schrijvers horen bij de gouden eeuw?",
          [("Cicero.", J),
           ("Vergilius.", J),
           ("Horatius.", J),
           ("Martialis.", F),
           ("Tacitus.", F)],
          "De gouden eeuw loopt van Cicero tot de dood van Augustus in 14 na Christus. Martialis en Tacitus horen bij de zilveren eeuw."),
    mk("Waarom werd het later gevaarlijker om vrij te schrijven?",
       ["keizers duldden geen kritiek", "papier was veel te duur geworden", "het Latijn verdween uit Rome", "de Grieken verboden het"], 0,
       "Ovidius werd verbannen, de boeken van Cremutius Cordus werden verbrand. Seneca moest later zelfmoord plegen op bevel van Nero."),
    koppel("Koppel het Latijnse woord aan de betekenis.",
           [["otium", "vrije tijd"], ["negotium", "werk, politiek"], ["patronus", "beschermheer"], ["recitatio", "voorlezing"]],
           ["oorlogsbuit"],
           "Begrippen die je helpen om het literaire leven in Rome te begrijpen."),
    keuze("Het Nederlandse woord mecenas komt van [[*Maecenas|Marcellus|Mercurius]]. Een mecenas is iemand die [[*kunstenaars steunt|een boek schrijft|een stad sticht]].",
          "Maecenas gaf geld, een landgoed en bescherming aan dichters."),
    mk("Welke dichter werd door Augustus verbannen?",
       ["Ovidius", "Vergilius", "Horatius", "Catullus"], 0,
       "Ovidius werd in 8 na Christus naar Tomis aan de Zwarte Zee verbannen, om een gedicht en een vergissing die hij nooit helemaal uitlegde."),
    tabel("Wat leer je over de verhouding tussen dichter en macht?",
          [("Steun van een patronus had een prijs.", J),
           ("Dichters schreven ook over de vrede onder Augustus.", J),
           ("Dichters waren helemaal vrij om alles te schrijven.", F),
           ("Kritiek op de keizer werd altijd beloond.", F)],
          "Literatuur en politiek waren in Rome nauw verbonden."),
    sleep("Vul aan: Navolging heet [[imitatio]], wedijver om te overtreffen heet [[aemulatio]].",
          ["recitatio", "negotium"],
          "Twee kernbegrippen voor de manier waarop Romeinen met Griekse voorbeelden omgingen."),
    open_("Kies een schrijver uit deze cursus en leg uit hoe zijn leven en werk passen bij wat je in deze tekst las.",
          "Bijvoorbeeld Horatius: hij werd gesteund door Maecenas, die hem een landgoed gaf; hij reisde met hem mee naar Brundisium en schreef daarover een satire; hij hoort bij de gouden eeuw onder Augustus. Of Catullus: hij hoorde bij de neoteroi, koos voor otium en liefde in plaats van politiek, en bewerkte Sappho (imitatio en aemulatio).",
          "Elk goed onderbouwd antwoord met een verwijzing naar de tekst is goed."),
]
