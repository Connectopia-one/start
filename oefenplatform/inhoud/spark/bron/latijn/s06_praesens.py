# -*- coding: utf-8 -*-
from _b import *

TITEL = "Werkwoorden in het praesens, met esse en posse: naar school in Rome"
BRON = EIGEN + " Over de Romeinse school: S. F. Bonner, Education in Ancient Rome (Londen, 1977)."
INLEIDING = ("Waar gaat het over? Je leert werkwoorden vervoegen in de tegenwoordige tijd, het praesens. Het Latijn heeft vijf vervoegingen. "
             "Je leert ook esse (zijn) en posse (kunnen). In het tekstje zitten Romeinse kinderen in de klas, in de ludus.")
UITLEG = ("De uitgang zegt wie het doet. Een ego (ik) of tu (jij) is meestal niet nodig.\n"
          "-o of -m: ik, -s: jij, -t: hij of zij, -mus: wij, -tis: jullie, -nt: zij.\n\n"
          "De vijf vervoegingen, met hun infinitief:\n"
          "amare (houden van): amo, amas, amat, amamus, amatis, amant.\n"
          "monere (waarschuwen): moneo, mones, monet, monemus, monetis, monent.\n"
          "regere (besturen): rego, regis, regit, regimus, regitis, regunt.\n"
          "capere (nemen): capio, capis, capit, capimus, capitis, capiunt.\n"
          "audire (horen): audio, audis, audit, audimus, auditis, audiunt.\n\n"
          "esse (zijn): sum, es, est, sumus, estis, sunt.\n"
          "posse (kunnen): possum, potes, potest, possumus, potestis, possunt. Na posse volgt een infinitief: dormire non potes = je kan niet slapen.")
TEKST = ("Prima luce pueri et puellae in ludum veniunt. Magister iam in ludo sedet. 'Salvete, discipuli!' inquit magister. 'Salve, magister!' respondent discipuli. "
         "Magister: 'Hodie legimus et scribimus. Quid tu facis, Marce?' Marcus: 'Ego stilum capio et in tabula scribo.' "
         "Magister: 'Et vos, puellae, quid facitis?' Puellae: 'Nos fabulam legimus.' "
         "Sed Sextus dormit. Magister clamat: 'Sexte, dormire non potes! In ludo sumus!' Sextus: 'Ignosce, magister! Nunc vigilo.'")
WOORDEN = Wl(
    ("ludum", "van ludus, de lagere school"),
    ("veniunt", "komen (venire)"),
    ("iam", "al"),
    ("sedet", "zit (sedere)"),
    ("Salvete", "goeiedag (tegen meer personen)"),
    ("discipuli", "leerlingen"),
    ("Salve", "goeiedag (tegen één persoon)"),
    ("respondent", "antwoorden (respondere)"),
    ("scribimus", "schrijven we (scribere)"),
    ("Quid", "wat"),
    ("facis", "doe je (facere)"),
    ("stilum", "van stilus, de schrijfstift"),
    ("capio", "neem ik (capere)"),
    ("tabula", "het wastafeltje om op te schrijven"),
    ("Sed", "maar"),
    ("dormit", "slaapt (dormire)"),
    ("clamat", "roept (clamare)"),
    ("Ignosce", "vergeef me"),
    ("vigilo", "ben ik wakker (vigilare)"),
)
VRAGEN = [
    koppel("Koppel de uitgang aan de persoon.",
           [["-o", "ik"], ["-s", "jij"], ["-t", "hij, zij"], ["-mus", "wij"], ["-tis", "jullie"]],
           ["het"],
           "De zesde uitgang -nt betekent zij (meervoud). Het onzijdige het heeft geen eigen uitgang: dat is ook -t."),
    mk("Wat betekent amamus?", ["wij houden van", "jullie houden van", "zij houden van", "ik hou van"], 0,
       "-mus betekent wij: amamus, wij houden van."),
    mk("Welke vorm betekent jullie horen?", ["auditis", "audiunt", "audimus", "audis"], 0,
       "-tis betekent jullie. Audiunt is zij horen."),
    tabel("Klopt deze vertaling?",
          [("regunt: zij besturen", J), ("mones: jij waarschuwt", J), ("capio: ik neem", J), ("amatis: wij houden van", F), ("audit: ik hoor", F), ("capiunt: hij neemt", F)],
          "Amatis is jullie houden van, audit is hij hoort en capiunt is zij nemen."),
    sorteer("Bij welke vervoeging hoort de vorm?", ["amare", "monere", "regere", "capere", "audire"],
            [["amant", "amare"], ["monent", "monere"], ["regunt", "regere"], ["capiunt", "capere"], ["audiunt", "audire"], ["regimus", "regere"]],
            "Regunt en capiunt lijken op elkaar, maar capere heeft een i: capiunt, net als audiunt."),
    mk("Welke vorm van esse past bij nos (wij)?", ["sumus", "estis", "sunt", "sum"], 0,
       "Sum, es, est, sumus, estis, sunt. Wij zijn: sumus. In ludo sumus: we zijn op school."),
    mk("Wat betekent potest?", ["hij kan", "jij kan", "wij kunnen", "zij kunnen"], 0,
       "Possum, potes, potest: hij of zij kan."),
    keuze("In dormire non potes is dormire een [[*infinitief|persoonsvorm|naamwoord]] en potes betekent [[*jij kan|hij kan|ik kan]].",
          "Na posse volgt een infinitief: je kan niet slapen. Dormire eindigt op -re, het teken van de infinitief."),
    mk("Hoe groet de leraar zijn leerlingen?", ["Salvete, discipuli!", "Salve, magister!", "Valete, pueri!", "Ave, Caesar!"], 0,
       "Salvete is de groet voor meer personen. De leerlingen antwoorden met Salve, magister, want dat is één persoon."),
    mk("Waarop schrijft Marcus?", ["op een wastafeltje", "op een blad papier", "op een lei met krijt", "op een stuk perkament"], 0,
       "In tabula scribo: hij schrijft met een stilus in de was van een tabula. Met de platte kant streek je de was weer glad."),
    tabel("Klopt dit volgens de tekst?",
          [("De kinderen komen bij zonsopgang naar school.", J), ("De leraar zit al in de klas.", J), ("De meisjes lezen een verhaal.", J),
           ("Marcus slaapt in de klas.", F), ("De leraar prijst Sextus.", F), ("De leerlingen zingen een lied.", F)],
          "Sextus slaapt, en de leraar roept naar hem. Lezen en schrijven staan op het programma."),
    mk("Wat zegt Sextus als de leraar roept?", ["Vergeef me, ik ben nu wakker.", "Ik ben moe, laat me slapen.", "Ik kan niet lezen en schrijven.", "Ik ga nu naar huis, meester."], 0,
       "Ignosce, magister! Nunc vigilo: vergeef me, meester, nu ben ik wakker. Vigilo is ik ben wakker, van vigilare."),
    mk("Waarom staat er ego bij capio, als de uitgang al ik betekent?", ["om ik extra nadruk te geven", "omdat capio anders hij betekent", "omdat dat altijd moet bij capere", "omdat Marcus een slaaf is"], 0,
       "Ego en tu zijn niet nodig, maar ze geven nadruk: IK neem mijn stift (en de anderen?)."),
    sleep("Vul in: Nos fabulam [[legimus]]. Tu stilum [[capis]].",
          ["legunt", "capit"],
          "Nos is wij, dus -mus. Tu is jij, dus -s."),
    mk("Welke vorm is de infinitief van capio?", ["capere", "capire", "capare", "capiere"], 0,
       "Capio hoort bij capere: een korte e, zoals regere. Audio hoort bij audire."),
    mk("Hoe vertaal je possumus legere?", ["wij kunnen lezen", "wij lezen al", "jullie kunnen lezen", "wij willen lezen"], 0,
       "Possumus is wij kunnen, legere is de infinitief lezen."),
    mk("Wat betekent respondent discipuli?", ["de leerlingen antwoorden", "de leerling antwoordt", "antwoord, leerlingen!", "de leraar antwoordt"], 0,
       "Respondent eindigt op -nt: meervoud. Discipuli is nominatief meervoud. Het werkwoord staat hier vóór het onderwerp."),
    koppel("Koppel het Latijnse werkwoord aan een woord dat ervan komt.",
           [["audire", "auditie"], ["scribere", "schrijven"], ["dormire", "dormitorium (slaapzaal)"], ["respondere", "respons"]],
           ["vinger"],
           "Vinger is een Germaans woord. Schrijven komt wel van scribere: de Romeinen brachten het schrift mee."),
    volgorde("Zet de les in de juiste volgorde.",
             ["de kinderen komen naar school", "de leraar en de leerlingen groeten elkaar", "de leraar zegt wat ze vandaag doen", "Marcus en de meisjes vertellen wat ze doen", "de leraar ziet dat Sextus slaapt"],
             "Kijk naar de woorden prima luce, hodie en sed: ze helpen je de volgorde te volgen."),
    open_("Vergelijk de school in Rome met jouw school. Noem een gelijkenis en een verschil.",
          "Gelijkenis: kinderen leren lezen en schrijven bij een leraar. Verschil: Romeinse kinderen schreven met een stilus op een wastafeltje, en niet alle kinderen gingen naar school: vaak alleen kinderen van wie de ouders konden betalen.",
          "Denk aan het schrijfgerief, de leraar en wie er naar school ging."),
]
