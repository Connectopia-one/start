# -*- coding: utf-8 -*-
from _b import *

TITEL = "Persoonlijke en bezittelijke voornaamwoorden: mannen en vrouwen in Rome"
BRON = EIGEN + " Over vrouwen in Rome: E. Fantham e.a., Women in the Classical World (Oxford, 1994)."
INLEIDING = ("Waar gaat het over? Je leert de woorden voor ik, jij, wij, jullie en zichzelf, en de bezittelijke voornaamwoorden mijn, jouw, ons, jullie en zijn of haar. "
             "In het tekstje praat Cornelia met haar moeder. Ze vraagt waarom zij niet naar school mag, en haar broers wel.")
UITLEG = ("Persoonlijke voornaamwoorden (nominatief, genitief, datief, accusatief, ablatief):\n"
          "ego (ik): mei, mihi, me, me. tu (jij): tui, tibi, te, te.\n"
          "nos (wij): nostri, nobis, nos, nobis. vos (jullie): vestri, vobis, vos, vobis.\n"
          "se (zichzelf, wederkerend): sui, sibi, se, se. Se verwijst altijd naar het onderwerp van de zin.\n\n"
          "Bezittelijke voornaamwoorden gaan zoals bonus, bona, bonum: meus (mijn), tuus (jouw), noster (ons), vester (jullie), suus (zijn, haar, hun).\n"
          "Suus verwijst altijd naar het onderwerp: Cornelia libros suos amat = Cornelia houdt van haar (eigen) boeken.\n"
          "Ze congrueren met het woord waarbij ze horen: filia mea, libros meos. Bij de aanspreking wordt meus mi: mi fili, mijn zoon.\n\n"
          "Met cum: mecum (met mij), tecum (met jou), nobiscum (met ons). Cum hangt dan achter het voornaamwoord.")
TEKST = ("Cornelia et mater in atrio sedent. Cornelia: 'Mater, cur ego in ludum non eo? Fratres mei in ludo sunt.' "
         "Mater: 'Filia mea, tu domi discis. Ego te lanam nere doceo. Etiam ego, cum puella eram, domi discebam. Sed avia tua mihi libros dabat. Nunc tibi libros meos do.' "
         "Cornelia laeta est. Libros suos amat. Pater Corneliae in foro est. Ibi de re publica cum amicis suis disputat. "
         "Cornelia: 'Feminae in foro non disputant. Sed olim ego quoque disputabo!' Mater ridet: 'Veni mecum, filia. Nos legemus.'")
WOORDEN = Wl(
    ("cur", "waarom"),
    ("eo", "ga ik (ire, gaan)"),
    ("Fratres", "de broers (frater)"),
    ("domi", "thuis"),
    ("discis", "leer je (discere)"),
    ("lanam", "van lana, de wol"),
    ("nere", "spinnen (van wol een draad maken)"),
    ("doceo", "leer ik aan (docere)"),
    ("cum puella eram", "toen ik een meisje was"),
    ("discebam", "leerde ik (discere)"),
    ("disputat", "discussieert, debatteert (disputare)"),
    ("Feminae", "de vrouwen (femina)"),
    ("olim", "ooit, later eens"),
    ("quoque", "ook"),
    ("ridet", "lacht (ridere)"),
    ("legemus", "we zullen lezen (legere)"),
)
VRAGEN = [
    mk("Wat is de datief van ego?", ["mihi", "me", "mei", "meus"], 0,
       "Ego, mei, mihi, me, me. Mihi libros dabat: zij gaf mij boeken."),
    mk("Wat betekent te in Ego te lanam nere doceo?", ["jou", "jij", "aan jou", "jouw"], 0,
       "Te is accusatief van tu: ik leer jou wol spinnen."),
    koppel("Koppel het voornaamwoord aan de betekenis.",
           [["mihi", "aan mij"], ["tibi", "aan jou"], ["nobis", "aan ons"], ["vobis", "aan jullie"], ["sibi", "aan zichzelf"]],
           ["aan hem (een ander)"],
           "Sibi is wederkerend: aan zichzelf. Aan een andere persoon zeg je met een aanwijzend voornaamwoord: ei, in hoofdstuk 12."),
    tabel("Klopt dit?",
          [("Mecum betekent met mij.", J), ("Nos is zowel nominatief als accusatief.", J), ("Se verwijst naar het onderwerp van de zin.", J),
           ("Tibi is de accusatief van tu.", F), ("Meus betekent ik.", F), ("Cum staat bij mecum vóór het voornaamwoord.", F)],
          "Tibi is datief, de accusatief is te. Meus betekent mijn. In mecum hangt cum achteraan."),
    keuze("In Cornelia libros suos amat verwijst suos naar [[*Cornelia|haar moeder|haar broers]], en het staat in de accusatief meervoud omdat het hoort bij [[*libros|Cornelia|amat]].",
          "Suus verwijst naar het onderwerp, maar congrueert met het woord waarbij het staat: libros suos."),
    mk("Welke vorm past: Filia ... (mijn dochter)?", ["mea", "meus", "meum", "mei"], 0,
       "Filia is vrouwelijk nominatief: filia mea. Bezittelijke voornaamwoorden gaan zoals bonus, bona, bonum."),
    mk("Hoe spreek je je zoon aan met mijn zoon?", ["mi fili", "meus filius", "mee filie", "meum filium"], 0,
       "Bij de aanspreking wordt meus mi, en filius wordt fili."),
    mk("Waarom gaat Cornelia niet naar school?", ["Meisjes leerden in rijke families vaak thuis.", "Ze is nog veel te jong om naar school te gaan.", "Ze is al een hele week te ziek voor school.", "De school ligt te ver van haar ouderlijk huis."], 0,
       "Tu domi discis: jij leert thuis. In Rome gingen meisjes uit rijke families soms ook naar de ludus, maar vaak leerden ze thuis."),
    tabel("Klopt dit volgens de tekst?",
          [("De broers van Cornelia zitten op school.", J), ("De moeder leert Cornelia wol spinnen.", J), ("De moeder geeft Cornelia haar boeken.", J),
           ("De vader is thuis bij Cornelia.", F), ("De grootmoeder verbood boeken.", F), ("De moeder wordt boos op Cornelia.", F)],
          "De vader is op het forum. Avia tua mihi libros dabat: de grootmoeder gaf boeken. Mater ridet: ze lacht."),
    mk("Wat doet de vader op het forum?", ["Hij discussieert over de staat met vrienden.", "Hij koopt wol voor zijn vrouw en dochter.", "Hij geeft les aan de broers van Cornelia.", "Hij bidt in een tempel voor zijn familie."], 0,
       "De re publica cum amicis suis disputat: hij praat over de staat met zijn vrienden. Suis verwijst naar de vader, het onderwerp."),
    mk("Wat wil Cornelia later?", ["zelf ook debatteren", "lerares worden", "wol verkopen", "naar Griekenland reizen"], 0,
       "Olim ego quoque disputabo: ooit zal ik ook debatteren. Disputabo is een futurum."),
    mk("Waarom staat ego in Sed olim ego quoque disputabo?", ["om nadruk te leggen: IK ook", "omdat disputabo anders hij betekent", "omdat het werkwoord geen uitgang heeft", "omdat het een vraag is"], 0,
       "Disputabo betekent al ik zal debatteren. Ego geeft nadruk, in tegenstelling tot de vrouwen die het niet doen."),
    sleep("Vul in: Avia tua [[mihi]] libros dabat. Veni [[mecum]], filia.",
          ["me", "tecum"],
          "Aan mij: datief mihi. Kom met mij: mecum."),
    mk("Welke vorm van noster past: amici ... (onze vrienden), als onderwerp?", ["nostri", "nostros", "nostrum", "noster"], 0,
       "Noster gaat zoals bonus. Amici is nominatief meervoud mannelijk: amici nostri."),
    mk("Wat betekent Nos legemus?", ["Wij zullen lezen.", "Wij lezen.", "Jullie zullen lezen.", "Wij lazen."], 0,
       "Nos is wij. Legemus is futurum van legere, net als regemus."),
    mk("Welke rol speelden vrouwen in het openbare leven van Rome?", ["Ze mochten niet stemmen of politiek voeren.", "Ze leidden elk jaar samen de senaat van Rome.", "Ze waren allemaal priesteres in een tempel.", "Ze deden net hetzelfde als de mannen."], 0,
       "Romeinse vrouwen konden niet stemmen en geen ambt hebben. Thuis hadden ze wel gezag, en sommige vrouwen waren rijk en machtig."),
    sorteer("Persoonlijk of bezittelijk voornaamwoord?", ["persoonlijk", "bezittelijk"],
            [["ego", "persoonlijk"], ["meus", "bezittelijk"], ["tibi", "persoonlijk"], ["tuas", "bezittelijk"], ["se", "persoonlijk"], ["suis", "bezittelijk"]],
            "Bezittelijke voornaamwoorden gaan zoals bonus en zeggen van wie iets is. Persoonlijke voornaamwoorden staan voor de persoon zelf."),
    koppel("Koppel het Latijnse woord aan een woord dat ervan komt.",
           [["femina", "feminien"], ["frater", "fraternité (Frans: broederschap)"], ["disputare", "dispuut"], ["ridere", "ridicuul"]],
           ["mens"],
           "Mens is een Germaans woord. Ridicuul (belachelijk) komt van ridere, lachen."),
    volgorde("Zet het gesprek in de juiste volgorde.",
             ["Cornelia vraagt waarom ze niet naar school gaat", "de moeder zegt dat ze thuis leert", "de moeder geeft haar eigen boeken", "Cornelia zegt dat ze ooit zal debatteren", "de moeder lacht en wil samen lezen"],
             "Volg de beurten in het gesprek: Cornelia, mater, Cornelia, mater."),
    open_("Wat verschilde er in Rome tussen het leven van jongens en meisjes? Wat is er nu anders?",
          "Jongens gingen vaker naar school en konden later in de politiek. Meisjes leerden vaak thuis, bijvoorbeeld wol spinnen, en trouwden jong. Nu gaan jongens en meisjes samen naar school en kunnen ze allebei stemmen en elk beroep kiezen.",
          "Gebruik iets uit het gesprek tussen Cornelia en haar moeder."),
]
