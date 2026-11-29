# -*- coding: utf-8 -*-
from _b import *

TITEL = "De derde verbuiging (dux, corpus, fortis): het Romeinse leger"
BRON = EIGEN + " Over het Romeinse leger: A. Goldsworthy, The Complete Roman Army (Londen, 2003)."
INLEIDING = ("Waar gaat het over? Veel Latijnse woorden gaan niet zoals rosa, avus of donum. Ze horen bij de derde verbuiging: dux (de leider), corpus (het lichaam) en het bijvoeglijk naamwoord fortis (dapper, sterk). "
             "Het tekstje speelt in een Romeins legerkamp.")
UITLEG = ("Bij de derde verbuiging ken je de stam pas uit de genitief: dux, ducis (stam duc-), corpus, corporis (stam corpor-). Daarom leer je de genitief er altijd bij.\n\n"
          "dux (mannelijk of vrouwelijk): nominatief dux, genitief ducis, datief duci, accusatief ducem, ablatief duce. "
          "Meervoud: duces, ducum, ducibus, duces, ducibus.\n"
          "corpus (onzijdig): corpus, corporis, corpori, corpus, corpore. Meervoud: corpora, corporum, corporibus, corpora, corporibus.\n"
          "fortis: mannelijk en vrouwelijk fortis, onzijdig forte. Genitief fortis, datief en ablatief forti, accusatief fortem (onzijdig forte). "
          "Meervoud fortes (onzijdig fortia), genitief fortium, datief en ablatief fortibus.\n\n"
          "Let op: bij een onzijdig woord zijn nominatief en accusatief altijd gelijk, en het meervoud eindigt op -a: corpora, fortia. "
          "En een bijvoeglijk naamwoord van de derde verbuiging kan bij een woord van een andere verbuiging horen: servus fortis, puella fortis.")
TEKST = ("Legio Romana in castris est. Dux legionis est Gaius. Gaius dux fortis est. Milites ducem amant. "
         "Mane milites arma capiunt et in campum ambulant. Ibi corpora exercent: currunt, saliunt, pila iaciunt. "
         "Centurio milites monet: 'Milites, fortes estis! Sed etiam hostes fortes sunt.' "
         "Subito nuntius in castra venit. Nuntius duci litteras dat: 'Hostes prope flumen sunt!' Dux milites vocat. Milites arma capiunt.")
WOORDEN = Wl(
    ("Legio", "het legioen, een legerafdeling van ongeveer 5000 soldaten"),
    ("castris", "het legerkamp (castra, altijd meervoud)"),
    ("legionis", "van het legioen"),
    ("Milites", "de soldaten (miles, militis)"),
    ("Mane", "'s morgens"),
    ("arma", "de wapens"),
    ("campum", "van campus, het veld"),
    ("exercent", "oefenen, trainen (exercere)"),
    ("currunt", "lopen (currere)"),
    ("saliunt", "springen (salire)"),
    ("pila", "de werpsperen (pilum)"),
    ("iaciunt", "werpen (iacere)"),
    ("Centurio", "de centurio, een officier over honderd man"),
    ("etiam", "ook"),
    ("hostes", "de vijanden (hostis, hostis)"),
    ("Subito", "plots"),
    ("nuntius", "de bode"),
    ("litteras", "de brief"),
    ("flumen", "de rivier (flumen, fluminis)"),
)
VRAGEN = [
    mk("Waarom leer je bij dux ook de genitief ducis?", ["Pas in de genitief zie je de stam duc-.", "Omdat dux altijd in de genitief staat.", "Omdat de genitief de belangrijkste naamval is.", "Omdat dux anders vrouwelijk zou zijn."], 0,
       "Bij de derde verbuiging verandert de stam: dux, duc-is. Alle andere vormen bouw je op die stam."),
    mk("Wat is de accusatief enkelvoud van dux?", ["ducem", "ducis", "duci", "duce"], 0,
       "Milites ducem amant: de soldaten houden van hun leider. Ducem is lijdend voorwerp."),
    tabel("Klopt deze vorm?",
          [("ducis is genitief enkelvoud van dux.", J), ("corpora is nominatief en accusatief meervoud van corpus.", J), ("fortium is genitief meervoud van fortis.", J),
           ("corporem is accusatief enkelvoud van corpus.", F), ("duces is genitief meervoud van dux.", F), ("fortis is altijd nominatief.", F)],
          "Corpus is onzijdig: de accusatief is ook corpus. De genitief meervoud van dux is ducum. Fortis kan ook genitief enkelvoud zijn."),
    sorteer("Welke naamval is het hier?", ["nominatief", "genitief", "datief", "accusatief"],
            [["Dux (fortis est)", "nominatief"], ["legionis (dux legionis)", "genitief"], ["duci (litteras dat)", "datief"],
             ["ducem (amant)", "accusatief"], ["hostes (fortes sunt)", "nominatief"], ["milites (vocat)", "accusatief"]],
            "Hostes en milites kunnen nominatief en accusatief meervoud zijn. Kijk naar het werkwoord: sunt heeft een onderwerp nodig, vocat een lijdend voorwerp."),
    keuze("Corpora is [[*onzijdig|mannelijk|vrouwelijk]] meervoud, en daarom eindigt het op [[*-a|-es|-i]].",
          "Bij onzijdige woorden eindigt het meervoud van nominatief en accusatief altijd op -a: dona, corpora, flumina."),
    mk("Welke vorm van fortis past: puella ... est?", ["fortis", "forte", "fortem", "fortia"], 0,
       "Fortis is mannelijk en vrouwelijk. Puella is vrouwelijk nominatief: puella fortis est."),
    mk("Welke vorm van fortis past: corpus ... est?", ["forte", "fortis", "fortem", "fortes"], 0,
       "Corpus is onzijdig. Het onzijdige van fortis is forte."),
    mk("Wie is Gaius?", ["de leider van het legioen", "een gewone soldaat", "een bode met een brief", "de centurio van het kamp"], 0,
       "Dux legionis est Gaius: Gaius is de leider van het legioen. Legionis is genitief van legio."),
    mk("Wat doen de soldaten 's morgens op het veld?", ["Ze trainen hun lichaam.", "Ze bouwen een muur.", "Ze eten samen het ontbijt.", "Ze rusten in hun tenten."], 0,
       "Ibi corpora exercent: ze oefenen hun lichaam. Ze lopen, springen en werpen speren."),
    tabel("Klopt dit volgens de tekst?",
          [("De soldaten houden van hun leider.", J), ("De centurio zegt dat de vijanden ook sterk zijn.", J), ("De bode geeft de leider een brief.", J),
           ("De vijanden zijn in het kamp.", F), ("De soldaten werpen stenen.", F), ("De leider is bang.", F)],
          "De vijanden zijn prope flumen, bij de rivier. De soldaten werpen pila, speren. Gaius is dux fortis."),
    mk("Wat staat er in de brief?", ["De vijanden zijn bij de rivier.", "De vijanden hebben het kamp ingenomen.", "De keizer komt het kamp bezoeken.", "De soldaten krijgen een dag rust."], 0,
       "Hostes prope flumen sunt: de vijanden zijn dicht bij de rivier. Flumen is de rivier."),
    mk("Hoe vertaal je Nuntius duci litteras dat?", ["De bode geeft de leider een brief.", "De leider geeft de bode een brief.", "De bode leidt de brief.", "De brief van de leider is voor de bode."], 0,
       "Nuntius is onderwerp, duci datief (aan de leider), litteras lijdend voorwerp."),
    sleep("Vul in: Milites [[ducem]] amant. Dux [[fortis]] est.",
          ["dux", "forte"],
          "Ducem is lijdend voorwerp in de accusatief. Fortis congrueert met dux, mannelijk nominatief."),
    mk("Wat is de ablatief enkelvoud van corpus?", ["corpore", "corpori", "corporis", "corpus"], 0,
       "Corpus, corporis, corpori, corpus, corpore. Corpori is de datief."),
    mk("Welk woord hoort NIET bij de derde verbuiging?", ["campus", "miles", "flumen", "hostis"], 0,
       "Campus gaat zoals avus. Miles, militis, flumen, fluminis en hostis, hostis horen bij de derde verbuiging."),
    mk("Wat was een centurio?", ["een officier over honderd soldaten", "de leider van een heel groot legioen", "een soldaat die de brieven rondbracht", "een vijand van het Romeinse leger"], 0,
       "Centurio komt van centum, honderd. Een centurie had ongeveer tachtig tot honderd soldaten."),
    koppel("Koppel het Latijnse woord aan een woord dat ervan komt.",
           [["corpus", "corpulent"], ["dux", "duce (Italiaans: leider)"], ["miles", "militair"], ["fortis", "fort"], ["nuntius", "nuntius (gezant van de paus)"]],
           ["vuist"],
           "Vuist is een Germaans woord. Leuk weetje: van castra komen plaatsnamen op -chester, zoals Manchester, en kamp komt van campus."),
    mk("Welke vorm van dux staat in: de soldaten van de LEIDERS?", ["ducum", "ducibus", "duces", "ducis"], 0,
       "Van de leiders: genitief meervoud, ducum. Ducis is genitief enkelvoud."),
    volgorde("Zet de gebeurtenissen in de juiste volgorde.",
             ["de soldaten trainen op het veld", "de centurio spreekt de soldaten toe", "een bode komt in het kamp", "de leider roept de soldaten", "de soldaten nemen hun wapens"],
             "Subito (plots) is het keerpunt in de tekst: dan komt de bode."),
    open_("Waarom trainden Romeinse soldaten elke dag, ook als er geen oorlog was?",
          "Zo bleven ze sterk en snel, en leerden ze samen te vechten. Een goed getraind leger kon sneller winnen. In de tekst lopen, springen en werpen ze speren, en plots komt er nieuws over de vijand: dan moeten ze klaar zijn.",
          "Gebruik wat de soldaten in de tekst doen."),
]
