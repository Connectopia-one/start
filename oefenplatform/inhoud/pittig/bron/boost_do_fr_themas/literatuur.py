"""Literaire teksten analyseren: genres en stijlfiguren — pittig (🚀 Boost doorstroom, Frans).

Eigen gedichten en tekstjes, strikt binnen fr_literatuur: genres, bouwstenen
van een verhaal, stijlfiguren, rijm (rimes plates, croisées, embrassées) en
de zinsdelen. 'Le vieux vin vient de Vienne' is een eigen klankzin."""
from .vormen import J, F, mk, inv, tabel, keuze, volgorde, koppel, sorteer, sleep, open_, casus

GEDICHT = ("Lisez le poème.\n\n"
           "La mer\n\n"
           "La mer chante doucement le soir,\n"
           "elle berce les bateaux du port.\n"
           "Ses vagues sont comme des miroirs\n"
           "qui gardent la lumière d'or.\n\n"
           "Mais quand le vent se met en colère,\n"
           "la mer devient un loup qui gronde.\n"
           "Elle avale les cris de la terre\n"
           "et fait trembler le bout du monde.")

VERHAAL = ("Lisez le texte.\n\n"
           "Léa regardait la vieille maison. Quand elle était petite, elle y passait tous ses étés avec sa grand-mère. "
           "Aujourd'hui, les volets étaient fermés et le jardin était sauvage. Elle poussa la porte. "
           "Sur la table de la cuisine, une lettre l'attendait, avec son nom écrit à la main.")

STROFE = ("Lisez la strophe.\n\n"
          "Dans la forêt, sous les grands arbres,\n"
          "le silence a posé ses mains,\n"
          "et les vieux troncs, comme du marbre,\n"
          "regardent passer les chemins.")

VRAGEN = [
    casus(GEDICHT, [
        keuze("Le poème compte [[*deux|trois|quatre]] strophes.", "Twee strofen van vier verzen."),
        keuze("Het rijmschema is [[*abab|aabb|abba]]: rimes croisées.", "Soir en miroirs, port en or: de rijmen wisselen af."),
        sorteer("Welke stijlfiguur zit in dit stukje?", ["personificatie", "vergelijking", "metafoor", "overdrijving"],
                [("La mer chante doucement le soir", "personificatie"), ("comme des miroirs", "vergelijking"),
                 ("la mer devient un loup qui gronde", "metafoor"), ("fait trembler le bout du monde", "overdrijving"),
                 ("quand le vent se met en colère", "personificatie")],
                "Met 'comme' is het een vergelijking, zonder 'comme' een metafoor."),
        mk("Welk contrast bouwt het gedicht op?",
           ["een rustige en een woeste zee", "een arme en een rijke visser", "de lente en de herfst", "een drukke grote stad en een stil dorp"], 0,
           "Strofe 1 is zacht, strofe 2 is wild."),
        open_("Leg uit waarom de dichter de zee een wolf noemt.",
              "Bij storm wordt de zee gevaarlijk en wild, zoals een wolf die gromt. De metafoor maakt de zee dreigend."),
    ]),
    sorteer("Proza, poëzie of drama?", ["proza", "poëzie", "drama"],
            [("un roman", "proza"), ("une nouvelle", "proza"), ("un conte", "proza"), ("un sonnet", "poëzie"),
             ("un haïku", "poëzie"), ("une tragédie", "drama"), ("une comédie", "drama")],
            "Drama is toneel, poëzie staat in verzen."),
    koppel("Koppel het Franse begrip aan de betekenis.",
           [("le personnage principal", "hoofdpersonage"), ("le narrateur", "verteller"), ("le cadre", "tijd en ruimte"), ("le thème", "waar het om draait")],
           ["refrein"], "Bouwstenen van een verhaal."),
    casus(VERHAAL, [
        keuze("« Quand elle était petite, elle y passait tous ses étés » is een [[*flashback|flashforward|refrein]].",
              "Het verhaal gaat terug naar haar kindertijd."),
        keuze("Het verhaal wordt verteld door een [[*zij-verteller|ik-verteller|jij-verteller]].", "'Elle', niet 'je'."),
        mk("Welke spanning brengt het slot?",
           ["een brief met haar naam wacht op haar", "de grootmoeder doet de deur open",
            "Léa verkoopt meteen het huis", "de tuin blijkt al die jaren netjes onderhouden"], 0,
           "Wie schreef de brief? De lezer wil verder lezen."),
        tabel("Klopt dit over het verhaal van Léa?",
              [("Het verhaal gaat even terug naar het verleden.", J), ("Het huis is goed onderhouden.", F), ("Le cadre is een oud huis met een tuin.", J)],
              "Gesloten luiken en een wilde tuin: het huis is verlaten."),
    ]),
    sorteer("Welke stijlfiguur is dit?", ["metafoor", "vergelijking", "eufemisme", "overdrijving"],
            [("Il est doux comme un agneau.", "vergelijking"), ("Cet homme est un ours.", "metafoor"),
             ("Il est parti pour un monde meilleur.", "eufemisme"), ("Je meurs de faim !", "overdrijving"),
             ("Elle est belle comme le jour.", "vergelijking")],
            "'Comme' wijst op een vergelijking."),
    tabel("Klopt dit over deze Franse stijlfiguren?",
          [("« Les feuilles dansent dans le vent » is een personificatie.", J),
           ("Bij een vergelijking staat er een woord als « comme ».", J),
           ("« Il est un peu fort » in plaats van « hij is dik » is een overdrijving.", F),
           ("Assonantie herhaalt een medeklinker.", F)],
          "« Un peu fort » verzacht: een eufemisme. Assonantie herhaalt een klinker."),
    keuze("« Le vieux vin vient de Vienne » is een voorbeeld van [[*alliteratie|assonantie|eufemisme]].", "De v keert telkens terug."),
    casus(STROFE, [
        keuze("Het rijm in deze strofe zijn [[*rimes croisées|rimes plates|rimes embrassées]].", "Arbres en marbre, mains en chemins: abab."),
        tabel("Klopt dit over de strofe in het bos?",
              [("« le silence a posé ses mains » is een personificatie.", J), ("« comme du marbre » is een metafoor.", F),
               ("Arbres en marbre vormen eindrijm.", J)],
              "Met 'comme' is het een vergelijking."),
        mk("Welke sfeer roept de strofe op?", ["rust en stilte", "drukte en lawaai", "vrolijkheid en feest", "angst en geweld"], 0,
           "Stilte, grote bomen en trage beelden."),
    ]),
    tabel("Rimes plates, croisées of embrassées?",
          [("aabb", "plates"), ("abab", "croisées"), ("abba", "embrassées")],
          "Gepaard, gekruist en omarmend rijm.", ["plates", "croisées", "embrassées"]),
    sorteer("Welke functie heeft het deel tussen haakjes?",
            ["sujet", "COD", "COI", "attribut du sujet", "complément circonstanciel"],
            [("[Mon frère] joue au foot.", "sujet"), ("Il mange [une pomme].", "COD"), ("Elle écrit [à son amie].", "COI"),
             ("Tu sembles [fatigué].", "attribut du sujet"), ("Nous partons [ce soir].", "complément circonstanciel")],
            "Wie doet het, wat, aan wie, hoe is het onderwerp, en wanneer of waar."),
    mk("« Je lui donne un cadeau. » Welke functie heeft « lui »?", ["COI", "COD", "sujet", "attribut du sujet"], 0,
       "Ik geef aan hem: lui is een COI. Un cadeau is het COD."),
    keuze("« Aïe ! Ça fait mal ! » « Aïe » is une [[*interjection|préposition|conjonction]].", "Een tussenwerpsel drukt een gevoel uit."),
    open_("Schrijf in het Frans een zin met een vergelijking over je school.",
          "Mon école est grande comme une petite ville."),
    mk("Waarom zegt iemand « elle n'est plus toute jeune » in plaats van « elle est vieille »?",
       ["om het beleefder en zachter te zeggen", "om het grappiger en harder te maken",
        "omdat 'vieille' geen Frans woord is", "om een rijm te maken met het woord 'jeune'"], 0,
       "Een eufemisme verzacht een onaangename boodschap."),
    sleep("Une [[tragédie]] finit mal, une [[comédie]] fait rire, et une [[fable]] donne une leçon avec des animaux.",
          ["sonnet", "nouvelle"], "Drie genres met elk een eigen herkenningsteken."),
    tabel("Klopt dit over haïku, sonnet en strofe?",
          [("Un haïku telt drie korte regels.", J), ("Un sonnet telt twaalf verzen.", F),
           ("Une strophe is een groep verzen.", J), ("Un refrain komt maar één keer voor.", F)],
          "Een sonnet telt veertien verzen; een refrein keert terug."),
    mk("Een schrijver laat een detectiveverhaal vertellen door « je ». Wat is het effect?",
       ["je weet niet meer dan de verteller", "je kent alle gedachten van iedereen",
        "het verhaal heeft geen hoofdpersonage", "de lezer kent het einde al"], 0,
       "Een ik-verteller laat je mee raden."),
    koppel("Koppel de stijlfiguur aan de uitleg.",
           [("métaphore", "beeld zonder comme"), ("comparaison", "beeld met comme"), ("euphémisme", "iets zachter zeggen"), ("hyperbole", "iets overdrijven")],
           ["rijm binnen één vers"], "Vier stijlfiguren met hun Franse naam."),
    volgorde("Zet de delen van een verhaal in de juiste volgorde.",
             ["la situation initiale", "l'élément perturbateur", "les péripéties", "le dénouement"],
             "Begin, een probleem, gebeurtenissen en wendingen, en de afloop."),
    keuze("Een groep van vier verzen in een gedicht noem je une [[*strophe|rime|scène]].", "Une strophe."),
    open_("Leg in het Nederlands uit wat een enjambement is en waarom een dichter het gebruikt.",
          "De zin loopt door over het einde van het vers naar het volgende. Zo trekt de dichter je verder of zet hij een woord in de verf."),
]
