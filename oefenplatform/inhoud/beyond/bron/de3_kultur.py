# -*- coding: utf-8 -*-
"""De cultuur van de Duitstalige landen en literaire teksten.

Uit de vakfiche Duits van de 3de graad doorstroom (moderne talen),
onderdeel "Lezen en luisteren":
  * "Je illustreert aspecten van maatschappijen en culturen waarin Duits
    gesproken wordt": het dagelijkse leven, gewoontes, sociale verhoudingen,
    waarden en normen en sociale conventies. De vakfiche noemt zelf het
    schoolsysteem in Duitsland en de beleefdheidsvorm die in evolutie is.
  * "Je verwoordt schriftelijk in het Duits je eigen beleving en
    interpretatie bij het lezen van een literaire tekst": waarom een tekst je
    aanspreekt, of je je met een personage identificeert, welk gevoel de
    tekst oproept, en een einde verzinnen.

Alle teksten zijn eigen teksten.

Deel 1: het leven in de Duitstalige landen, gelezen in korte teksten.
Deel 2: literaire teksten lezen en je beleving verwoorden.
"""
from de3_hulp import M, W, I

SCHULE = ("In Deutschland gehen Kinder meistens vier Jahre in die Grundschule. Danach wechseln sie auf "
          "eine weiterführende Schule, zum Beispiel aufs Gymnasium oder auf die Realschule. Das Gymnasium "
          "endet mit dem Abitur. Mit dem Abitur darf man an einer Universität studieren. Die Noten gehen "
          "von 1 bis 6: Eine 1 ist die beste Note, eine 6 die schlechteste.")
DUZEN = ("Früher hat man in Deutschland fast alle Erwachsenen gesiezt. Heute duzen sich in vielen Firmen "
         "auch Kollegen, die sich kaum kennen. Manche Geschäfte und Apps sprechen ihre Kunden ebenfalls "
         "mit du an. Bei Ärzten, Behörden oder in einem Bewerbungsschreiben bleibt Sie aber die sichere Wahl.")
OSTBELGIEN = ("Nicht nur in Deutschland, Österreich und der Schweiz spricht man Deutsch. Auch in Belgien ist "
              "Deutsch eine Amtssprache. Im Osten des Landes, rund um Eupen und Sankt Vith, leben etwa "
              "80 000 Menschen in der Deutschsprachigen Gemeinschaft. Sie hat ein eigenes Parlament.")
PFAND = ("Wer in Deutschland eine Flasche Wasser kauft, zahlt oft 25 Cent Pfand extra. Bringt man die "
         "leere Flasche in den Supermarkt zurück, bekommt man das Geld wieder. Auch den Müll trennen "
         "die Deutschen sehr genau: Papier, Glas, Verpackungen und Biomüll kommen in verschiedene Tonnen.")
SONNTAG = ("Am Sonntag sind in Deutschland die meisten Geschäfte geschlossen. Viele Familien treffen sich "
           "am Nachmittag zu Kaffee und Kuchen. Abends essen sie oft nur Brot mit Käse oder Wurst, das "
           "sogenannte Abendbrot. Die warme Mahlzeit gibt es meistens mittags.")

GEDICHT = ("Mein Zimmer\n\nVier Wände, ein Fenster, ein Bett,\nmein Zimmer ist klein, doch es ist nett.\n"
           "Hier darf ich laut sein, hier darf ich leise,\nhier träume ich von einer langen Reise.\n"
           "Und wenn die Welt mir zu groß wird und schwer,\ndann schließe ich die Tür und brauche nichts mehr.")
GESCHICHTE = ("Der letzte Bus\n\nEs war schon dunkel, als Mia an der Haltestelle ankam. Der letzte Bus war "
              "gerade weggefahren. Ihr Handy hatte keinen Akku mehr. Sie setzte sich auf die Bank und wartete. "
              "Nach zehn Minuten hielt ein altes Auto vor ihr. Eine Frau öffnete das Fenster und lächelte: "
              "„Brauchst du Hilfe?“ Mia zögerte.")
LIED = ("Refrain eines Liedes:\nWir sind jung, die Welt gehört uns,\nwir haben keine Angst vor morgen.\n"
        "Wir tanzen durch die ganze Nacht,\nvergessen alle unsre Sorgen.")

DEEL1 = [
    M(f"{SCHULE}\n\nWelke uitspraken over het Duitse schoolsysteem kloppen? Duid alles aan wat klopt.",
      ["de lagere school duurt meestal vier jaar", "het Gymnasium eindigt met het Abitur",
       "met het Abitur mag je aan een universiteit studeren", "iedereen gaat na de lagere school naar het Gymnasium"], [0, 1, 2],
      "Na de Grundschule kies je een weiterführende Schule, bijvoorbeeld Gymnasium of Realschule. Niet iedereen gaat dus naar het Gymnasium."),
    W(f"{SCHULE}\n\nEen Duitse leerling die een 1 haalt, is heel tevreden.", True,
      "Eine 1 ist die beste Note. In Duitsland is het omgekeerd van wat je gewend bent: hoe lager, hoe beter."),
    I(f"{SCHULE}\n\nHoe heet het diploma waarmee het Gymnasium eindigt?", ["Abitur", "das Abitur"],
      "Das Gymnasium endet mit dem Abitur. In de volksmond zegt men ook das Abi."),
    W(f"{SCHULE}\n\nEen 6 is in Duitsland het beste cijfer.", False,
      "Eine 6 ist die schlechteste Note: het slechtste cijfer."),
    M(f"{DUZEN}\n\nWat is de hoofdgedachte van de tekst?",
      ["vandaag zegt men vaker du dan vroeger, maar Sie blijft soms nodig",
       "in Duitsland is het altijd onbeleefd om een volwassene met du aan te spreken",
       "Duitse bedrijven verbieden hun werknemers om elkaar te tutoyeren",
       "jongeren mogen hun leerkrachten voortaan altijd met du aanspreken"], 0,
      "De beleefdheidsvorm is in evolutie: in veel bedrijven en apps duzt men, maar bij artsen, overheid en sollicitaties blijft Sie de veilige keuze."),
    M(f"{DUZEN}\n\nWaar gebruik je volgens de tekst best Sie? Duid alles aan wat klopt.",
      ["bij de dokter", "bij een overheidsdienst", "in een sollicitatiebrief", "tegen een klasgenoot"], [0, 1, 2],
      "Bei Ärzten, Behörden oder in einem Bewerbungsschreiben bleibt Sie die sichere Wahl. Een klasgenoot duz je."),
    W(f"{DUZEN}\n\nSommige winkels en apps spreken hun klanten met du aan.", True,
      "Manche Geschäfte und Apps sprechen ihre Kunden ebenfalls mit du an."),
    I("Hoe heet het Duitse werkwoord voor iemand met du aanspreken?", ["duzen"],
      "Duzen is iemand met du aanspreken, siezen met Sie. In het Nederlands: tutoyeren en vousvoyeren."),
    M(f"{OSTBELGIEN}\n\nWat leer je hierboven over de Duitstalige Gemeenschap in België?",
      ["ze ligt in het oosten van België en heeft een eigen parlement",
       "ze ligt aan de kust en hoort officieel bij het buurland Duitsland",
       "er wonen meer mensen dan in heel Vlaanderen samen",
       "Duits is er geen officiële taal maar enkel een thuistaal"], 0,
      "Im Osten des Landes, rund um Eupen und Sankt Vith ... Sie hat ein eigenes Parlament."),
    I(f"{OSTBELGIEN}\n\nNoem een stad in de Duitstalige Gemeenschap die in de tekst staat.", ["Eupen", "Sankt Vith", "Sint-Vith", "St. Vith"],
      "Rund um Eupen und Sankt Vith."),
    W(f"{OSTBELGIEN}\n\nDuits is in België een officiële taal.", True,
      "Auch in Belgien ist Deutsch eine Amtssprache, naast het Nederlands en het Frans."),
    M(f"{PFAND}\n\nWat is Pfand?",
      ["statiegeld dat je terugkrijgt als je de lege fles terugbrengt",
       "een belasting op flessen water die je nooit meer terugziet",
       "een korting voor wie veel flessen tegelijk koopt in de supermarkt",
       "een boete voor wie zijn afval niet sorteert"], 0,
      "Bringt man die leere Flasche zurück, bekommt man das Geld wieder: dat is statiegeld."),
    W(f"{PFAND}\n\nVolgens de tekst gooien Duitsers al hun afval in één container.", False,
      "Papier, Glas, Verpackungen und Biomüll kommen in verschiedene Tonnen: ze sorteren heel nauwkeurig."),
    M(f"{SONNTAG}\n\nWelke gewoontes beschrijft de tekst? Duid alles aan wat klopt.",
      ["op zondag zijn de meeste winkels dicht", "'s namiddags koffie met taart", "'s avonds vaak brood met kaas of worst",
       "de warme maaltijd meestal 's avonds"], [0, 1, 2],
      "Die warme Mahlzeit gibt es meistens mittags: 's middags, niet 's avonds."),
    I(f"{SONNTAG}\n\nHoe heet de eenvoudige avondmaaltijd met brood in het Duits?", ["Abendbrot", "das Abendbrot"],
      "Das sogenannte Abendbrot: brood met kaas of worst."),
    W(f"{SONNTAG}\n\nOp zondag kan je in Duitsland in de meeste winkels gewoon boodschappen doen.", False,
      "Am Sonntag sind die meisten Geschäfte geschlossen."),
    M("In Oostenrijk en Zuid-Duitsland hoor je vaak een andere begroeting dan Guten Tag. Welke?",
      ["Grüß Gott", "Moin", "Tschüss", "Gute Nacht"], 0,
      "Grüß Gott is een begroeting in Oostenrijk en Beieren. Moin hoor je in het noorden, Tschüss is een afscheid."),
    M("Een Oostenrijker schrijft: Ich komme im Jänner. Wanneer komt hij?",
      ["in januari", "in juni", "in juli", "in het voorjaar"], 0,
      "Jänner is het Oostenrijkse woord voor Januar."),
    W("In het Zwitserse Duits schrijft men geen ß maar ss, bijvoorbeeld Strasse.", True,
      "In Zwitserland bestaat de ß niet: Strasse in plaats van Straße."),
    M("Je bent uitgenodigd bij een Duitse familie om 15 uur. Wat is gebruikelijk?",
      ["op tijd komen en iedereen een hand geven", "een uur later komen omdat dat beleefder is",
       "zonder groeten meteen aan tafel gaan zitten", "iedereen drie zoenen geven, ook wie je niet kent"], 0,
      "Stiptheid telt in Duitsland, en een handdruk is een gewone begroeting."),
]

DEEL2 = [
    M(f"{GEDICHT}\n\nWelk gevoel roept het gedicht vooral op?",
      ["geborgenheid: de kamer is een veilige plek", "angst voor een lange en gevaarlijke reis",
       "boosheid omdat de kamer veel te klein is", "verveling omdat er niets te doen is"], 0,
      "Mein Zimmer ist klein, doch es ist nett ... dann schließe ich die Tür und brauche nichts mehr: de kamer geeft rust en veiligheid."),
    W(f"{GEDICHT}\n\nDe ik-figuur vindt de kamer te klein en wil er weg.", False,
      "Klein, doch es ist nett: klein, maar gezellig. Van een reis droomt de ik-figuur enkel."),
    I(f"{GEDICHT}\n\nWelk Duits woord rijmt hierboven op leise?", ["Reise"],
      "Hier darf ich leise / hier träume ich von einer langen Reise."),
    M(f"{GEDICHT}\n\nWat doet de ik-figuur als de wereld te zwaar wordt?",
      ["de deur van de kamer sluiten", "een lange reis maken naar het buitenland",
       "luid muziek spelen met vrienden", "het raam openzetten en naar buiten roepen"], 0,
      "Dann schließe ich die Tür: dan sluit ik de deur."),
    M("Welke zinnen kan je gebruiken om je beleving bij een gedicht te verwoorden? Duid alles aan wat klopt.",
      ["Das Gedicht gefällt mir, weil ...", "Der Text macht mich nachdenklich.",
       "Ich kann mich gut mit dem Ich identifizieren.", "Das Gedicht hat genau 42 Wörter."], [0, 1, 2],
      "Je beleving gaat over wat de tekst met jou doet. Het aantal woorden tellen is geen beleving."),
    M(f"{GESCHICHTE}\n\nIn welke situatie zit Mia?",
      ["ze heeft de laatste bus gemist en kan niemand bellen",
       "ze is verdwaald in een stad die ze helemaal niet kent",
       "ze wacht op haar moeder die haar met de auto komt halen",
       "ze heeft haar gsm verloren op de bus"], 0,
      "Der letzte Bus war gerade weggefahren. Ihr Handy hatte keinen Akku mehr."),
    W(f"{GESCHICHTE}\n\nMia kent de vrouw in de auto.", False,
      "Niets wijst daarop: Mia zögerte, ze aarzelde. Een onbekende biedt hulp aan."),
    I(f"{GESCHICHTE}\n\nWelk Duits werkwoord in de tekst betekent aarzelen? Schrijf de vorm uit de tekst.", ["zögerte"],
      "Mia zögerte: Mia aarzelde. De infinitief is zögern."),
    M(f"{GESCHICHTE}\n\nIn welke tijd is het verhaal geschreven?",
      ["in het Präteritum", "in het Präsens", "in het Futur", "in de Imperativ"], 0,
      "Kam an, war, hatte, setzte, wartete, hielt: verhalen schrijf je vaak in het Präteritum."),
    M(f"{GESCHICHTE}\n\nWelk einde past bij het verhaal en is in correct Duits geschreven? Duid alles aan wat klopt.",
      ["Mia stieg ein, und die Frau brachte sie nach Hause.",
       "Mia sagte „Nein, danke“ und lief zu Fuß nach Hause.",
       "Mia fragte die Frau, ob sie kurz ihr Handy benutzen durfte.",
       "Mia stiegen ein, und die Frau bringt sie nach Hause gestern."], [0, 1, 2],
      "Een einde verzinnen mag vrij, zolang het past en correct is. In het laatste einde klopt de werkwoordsvorm niet (Mia stiegen) en gestern past niet bij bringt."),
    W(f"{GESCHICHTE}\n\nHet verhaal heeft een open einde.", True,
      "Mia zögerte: we weten niet wat ze beslist. De lezer mag zelf een einde bedenken."),
    M(f"{LIED}\n\nWat is de boodschap van het refrein?",
      ["jong zijn en zorgeloos genieten", "angst voor de toekomst", "heimwee naar vroeger", "spijt over een ruzie"], 0,
      "Wir haben keine Angst vor morgen ... vergessen alle unsre Sorgen."),
    I(f"{LIED}\n\nWelk Duits woord in het refrein betekent zorgen?", ["Sorgen"],
      "Die Sorge, mv. die Sorgen. Unsre is een verkorte vorm van unsere, typisch in liedjes."),
    W(f"{LIED}\n\nIn het refrein spreken de zangers over zichzelf met wir.", True,
      "Wir sind jung, wir tanzen: de ik-figuur spreekt voor een hele groep."),
    M("Een leerling schrijft: Ich finde das Ende traurig, weil der Junge seinen Hund verliert. Wat doet de leerling?",
      ["hij verwoordt zijn eigen beleving en geeft een reden", "hij vat de hele tekst objectief samen",
       "hij geeft een instructie aan de lezer", "hij verbetert de spelling van de tekst"], 0,
      "Ich finde ... weil ...: een persoonlijk gevoel met een reden erbij."),
    M("Welke vragen helpen je om over een personage te schrijven? Duid alles aan wat klopt.",
      ["Würde ich genauso handeln?", "Habe ich so etwas auch schon erlebt?",
       "Warum handelt die Figur so?", "Auf welcher Seite steht das Impressum?"], [0, 1, 2],
      "Je beleving gaat over het personage, jezelf en de keuzes in het verhaal. Het impressum heeft daar niets mee te maken."),
    W("Een strip of een cartoon kan ook een literaire tekst zijn.", True,
      "Een lied, een gedicht, een cartoon, een strip, een kortverhaal of een romanfragment zijn allemaal literaire teksten."),
    M("Vul aan om te zeggen dat je je in een personage herkent: Ich kann mich gut in die Hauptfigur ...",
      ["hineinversetzen", "hineinsetzen", "versetzen hinein", "hineingesetzt"], 0,
      "Sich in jemanden hineinversetzen: zich in iemand inleven. Na können volgt de infinitief achteraan."),
    I("Vul het ontbrekende woord in: Der Stil des Gedichts ... mir, weil es so einfach ist. (bevalt)", ["gefällt"],
      "Gefallen: Das gefällt mir, het bevalt me."),
    W("Wie zijn beleving bij een literaire tekst verwoordt, moet altijd de mening van de schrijver herhalen.", False,
      "Je beleving is persoonlijk: wat spreekt jou aan, welk gevoel roept de tekst bij jou op."),
]
