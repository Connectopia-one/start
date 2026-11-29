# -*- coding: utf-8 -*-
from _b import *

TITEL = "Woordvolgorde en de opbouw van een tekst: Androclus en de leeuw"
BRON = EIGEN + " Naar het verhaal bij Aulus Gellius, Noctes Atticae V, 14, die het zelf overnam van Apion."
INLEIDING = ("Waar gaat het over? Je leert hoe je een langere tekst stap voor stap leest: in leeseenheden, met aandacht voor de woordvolgorde en de opbouw. "
             "Het verhaal gaat over Androclus, een gevluchte slaaf, die een leeuw helpt. Jaren later ontmoeten ze elkaar opnieuw, in de arena van Rome.")
UITLEG = ("Lees in leeseenheden: groepjes woorden die bij elkaar horen, zoals in spelunca (in de grot) of magnus leo (een grote leeuw). Behoud eerst de Latijnse volgorde en zoek pas daarna de Nederlandse.\n\n"
          "Gewone volgorde: onderwerp, voorwerpen, persoonsvorm achteraan. Wijkt een schrijver daarvan af, dan wil hij iets benadrukken.\n"
          "Inversie: een woord staat vooraan om het in de kijker te zetten. Ingens leo in arenam currit: een REUSACHTIGE leeuw!\n"
          "Hyperbaton: woorden die bij elkaar horen, staan uit elkaar. Magna in arena erat turba: tussen magna en turba staat in arena. Zo voel je de grote menigte rond de arena.\n\n"
          "De opbouw van een verhaal: vaak chronologisch, met tijdswoorden als primo, deinde, postea, tum, tandem. Let op een keerpunt, zoals subito (plots) of sed (maar).\n"
          "Een tekst situeren: wie schreef het, wanneer, en waar speelt het?")
TEKST = ("Androclus servus erat. Dominus eius in Africa crudelis erat. Itaque Androclus fugit et in speluncam intravit. "
         "Subito magnus leo in speluncam venit. Leo pedem vulneratum ostendit: in pede erat magna spina. Androclus spinam e pede leonis extraxit. Postea leo Androclo cibum dabat. "
         "Post tres annos milites Androclum ceperunt et Romam duxerunt. Ibi in arenam missus est. Magna in arena erat turba. "
         "Ecce, ingens leo in arenam currit! Sed leo Androclum non necat. Idem leo erat quem Androclus in Africa curavit. Leo manus Androcli lambit. "
         "Populus clamat. Tandem imperator Androclum et leonem liberat.")
WOORDEN = Wl(
    ("crudelis", "wreed"),
    ("fugit", "vluchtte (fugere, perfectum fugi)"),
    ("speluncam", "van spelunca, de grot"),
    ("intravit", "ging binnen (intrare)"),
    ("leo", "de leeuw"),
    ("pedem", "de poot, de voet (pes, pedis)"),
    ("ostendit", "toonde (ostendere)"),
    ("spina", "de doorn"),
    ("extraxit", "trok eruit (extrahere)"),
    ("tres", "drie"),
    ("ceperunt", "namen gevangen (capere)"),
    ("duxerunt", "brachten (ducere)"),
    ("missus est", "werd gestuurd (mittere)"),
    ("ingens", "reusachtig"),
    ("quem", "die (verwijst naar leo)"),
    ("lambit", "likt (lambere)"),
    ("Populus", "het volk"),
    ("imperator", "de keizer"),
)
VRAGEN = [
    mk("Wat is een leeseenheid?", ["woorden die bij elkaar horen", "één enkel woord uit de woordenlijst", "een hele alinea van de Latijnse tekst", "de titel en de inleiding samen genomen"], 0,
       "Bijvoorbeeld in spelunca of pedem vulneratum. Zo lees je sneller en begrijp je beter wat bij wat hoort."),
    mk("Waarom staat ingens vooraan in ingens leo in arenam currit?", ["om nadruk te leggen op hoe groot de leeuw is", "omdat een bijvoeglijk naamwoord altijd vooraan staat", "omdat ingens het onderwerp van de zin is", "omdat het een vraag is"], 0,
       "Door de inversie valt het woord op. Je voelt de schrik: een reusachtige leeuw!"),
    keuze("In Magna in arena erat turba hoort magna bij [[*turba|arena|erat]]. Woorden die zo uit elkaar staan, noem je een [[*hyperbaton|inversie|AcI]].",
          "Magna en turba zijn allebei nominatief vrouwelijk enkelvoud. In arena staat ertussen: de menigte zit letterlijk rond de arena."),
    tabel("Klopt dit over woordvolgorde?",
          [("In het Latijn staat de persoonsvorm vaak achteraan.", J), ("Een woord vooraan zetten kan nadruk geven.", J), ("Bij het lezen houd je eerst de Latijnse volgorde aan.", J),
           ("In het Latijn ligt de volgorde altijd vast.", F), ("Een hyperbaton is een fout van de schrijver.", F), ("Je vertaalt altijd woord voor woord in dezelfde volgorde.", F)],
          "Omdat de naamval de functie toont, heeft het Latijn een vrije volgorde. Schrijvers gebruiken dat om iets in de verf te zetten."),
    mk("Waarom vluchtte Androclus?", ["Zijn heer was wreed.", "Hij wilde naar Rome.", "Hij zocht een leeuw.", "Hij was een soldaat."], 0,
       "Dominus eius in Africa crudelis erat. Itaque Androclus fugit: itaque geeft het gevolg."),
    mk("Wat had de leeuw in zijn poot?", ["een grote doorn", "een pijl", "een steen", "een wonde van een zwaard"], 0,
       "In pede erat magna spina: een grote doorn. Androclus trok hem eruit."),
    tabel("Klopt dit volgens de tekst?",
          [("Androclus verstopte zich in een grot.", J), ("De leeuw bracht Androclus later voedsel.", J), ("Soldaten brachten Androclus naar Rome.", J),
           ("De leeuw viel Androclus in de grot aan.", F), ("In de arena doodde de leeuw Androclus.", F), ("De keizer liet Androclus terechtstellen.", F)],
          "De leeuw toonde zijn gewonde poot. In de arena likte hij Androclus' handen, en de keizer liet beiden vrij."),
    mk("Wat is het keerpunt in het eerste deel van het verhaal?", ["Subito: plots komt er een leeuw.", "Itaque: daarom vlucht Androclus weg.", "Postea: de leeuw brengt hem voedsel.", "Tandem: de keizer laat hem eindelijk vrij."], 0,
       "Subito (plots) breekt de rust. Een keerpunt herken je vaak aan zo'n signaalwoord."),
    mk("Waarom doodt de leeuw Androclus niet in de arena?", ["Het is de leeuw die hij hielp.", "De leeuw had die dag geen honger meer.", "De keizer hield de leeuw op tijd tegen.", "Androclus vocht heel dapper terug."], 0,
       "Idem leo erat quem Androclus in Africa curavit: dezelfde leeuw. Idem betekent dezelfde."),
    volgorde("Zet het verhaal in de juiste volgorde.",
             ["Androclus vlucht van zijn wrede heer", "hij helpt een leeuw met een doorn", "soldaten nemen hem gevangen", "in de arena herkent de leeuw hem", "de keizer laat beiden vrij"],
             "Het verhaal is chronologisch: itaque, subito, postea, post tres annos, tandem."),
    sorteer("Bij welk deel van het verhaal hoort het?", ["in Afrika", "in Rome"],
            [["de grot", "in Afrika"], ["de doorn", "in Afrika"], ["de wrede heer", "in Afrika"], ["de arena", "in Rome"], ["het roepende volk", "in Rome"], ["de keizer", "in Rome"]],
            "Het verhaal heeft twee delen op twee plaatsen. De leeuw verbindt ze."),
    mk("Hoe vertaal je Leo manus Androcli lambit?", ["De leeuw likt de handen van Androclus.", "Androclus likt de poten van de leeuw.", "De leeuw bijt in de handen van Androclus.", "De handen van de leeuw likken Androclus."], 0,
       "Leo is onderwerp, manus accusatief meervoud (vierde verbuiging), Androcli genitief."),
    sleep("Vul in: Androclus spinam e [[pede]] leonis extraxit. Milites Androclum [[Romam]] duxerunt.",
          ["pedem", "Romae"],
          "E + ablatief: uit de poot. Naar Rome: Romam, een stadsnaam zonder voorzetsel."),
    mk("Wie vertelde dit verhaal in de oudheid?", ["Aulus Gellius, naar Apion", "Caesar, in zijn boek over de oorlog", "Romulus, de eerste koning van Rome", "een onbekende slaaf uit Noord-Afrika"], 0,
       "Aulus Gellius schreef in de tweede eeuw na Christus de Noctes Atticae. Hij zegt dat Apion het zelf in Rome gezien had."),
    mk("Welk woord gebruikt de verteller om de lezer bij de spanning te betrekken?", ["Ecce", "Itaque", "Postea", "Idem"], 0,
       "Ecce betekent kijk!, zie! Het is alsof je zelf in de arena zit."),
    mk("Wat betekent Ibi in arenam missus est?", ["Daar werd hij de arena in gestuurd.", "Daar stuurde hij een leeuw de arena in.", "Daar keek hij naar de arena.", "Daar wilde hij de arena in."], 0,
       "Missus est is perfectum passief van mittere: hij werd gestuurd. Slaven die gevlucht waren, kregen vaak zo'n straf."),
    mk("Wat toont dit verhaal over dankbaarheid?", ["Ook een dier vergeet een goede daad niet.", "Leeuwen zijn altijd gevaarlijke dieren.", "Slaven moesten hun heer steeds gehoorzamen.", "De keizer was de sterkste van allen."], 0,
       "De leeuw herinnert zich wat Androclus voor hem deed. Daarom is het verhaal tot vandaag bekend."),
    koppel("Koppel het Latijnse woord aan een woord dat ervan komt.",
           [["leo", "Leo (sterrenbeeld Leeuw)"], ["populus", "populair"], ["imperator", "imperium"], ["crudelis", "het Engelse cruel"]],
           ["tand"],
           "Tand is een Germaans woord. Van spelunca komt wel speleologie, grottenonderzoek, via het Grieks."),
    mk("Waarom vertaal je beter niet meteen woord voor woord in de Nederlandse volgorde?", ["Je verliest wat de schrijver benadrukt.", "Omdat Latijnse woorden geen betekenis hebben.", "Omdat het Nederlands geen woordvolgorde kent.", "Omdat je anders de naamvallen niet ziet."], 0,
       "Door eerst de Latijnse volgorde te volgen, merk je wat vooraan staat en wat de schrijver wil laten opvallen."),
    open_("Vertel het verhaal van Androclus in vijf zinnen na, in het Nederlands. Gebruik signaalwoorden zoals daarom, plots, later en ten slotte.",
          "Androclus was een slaaf met een wrede heer. Daarom vluchtte hij naar een grot. Plots kwam er een leeuw met een doorn in zijn poot, en Androclus hielp hem. Later werd Androclus gevangen en in de arena gegooid. Ten slotte herkende de leeuw hem en liet de keizer hen vrij.",
          "Volg de opbouw van de tekst."),
]
