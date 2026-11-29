# -*- coding: utf-8 -*-
from _b import *

TITEL = "Essen und Trinken: eten, drinken en bestellen"
BRON = EIGEN
INLEIDING = ("Waar gaat het over? Je leert woorden voor eten en drinken, zeggen wat je lekker vindt en iets bestellen in een café. "
             "Lees eerst de tekst, tik op een onderstreept woord voor de betekenis.")
UITLEG = ("Eten en drinken. das Brot (brood), das Brötchen (broodje), der Käse (kaas), die Wurst (worst), der Apfel (appel), die Banane, das Ei (ei), "
          "die Pommes (frieten), das Wasser, die Milch, der Saft (sap), der Kakao (chocomelk), das Eis (ijsje).\n\n"
          "Wat vind je lekker? Ich mag Pizza: ik hou van pizza. Ich esse gern Nudeln: ik eet graag pasta. Ich trinke nicht gern Milch: ik drink niet graag melk. "
          "Lecker betekent lekker. Ich habe Hunger: ik heb honger. Ich habe Durst: ik heb dorst.\n\n"
          "Bestellen. Ich möchte ...: ik wil graag ... Ich möchte einen Kakao, bitte. Was kostet das? Hoeveel kost dat? "
          "Bitte is alsjeblieft, danke is dank je. Die Rechnung, bitte: de rekening, alsjeblieft.")
TEKST = ("Lena und Jonas sind im Café. Der Kellner fragt: Was möchtet ihr? "
         "Lena sagt: Ich möchte einen Apfelsaft und ein Stück Kuchen, bitte. Jonas hat großen Hunger. Er möchte Pommes mit Ketchup und ein Wasser. "
         "Jonas mag keinen Kuchen, aber er isst gern Eis. Das Essen ist lecker. Am Ende fragt Lena: Was kostet das? Der Kellner sagt: Zwölf Euro, bitte.")
WOORDEN = Wl(
    ("Kellner", "ober"),
    ("fragt", "vraagt"),
    ("möchtet", "willen graag (ihr möchtet: jullie willen graag)"),
    ("Apfelsaft", "appelsap"),
    ("Stück", "stuk"),
    ("Kuchen", "taart, cake"),
    ("großen Hunger", "veel honger"),
    ("Pommes", "frieten"),
    ("isst gern", "eet graag"),
    ("Eis", "ijs"),
    ("lecker", "lekker"),
    ("kostet", "kost"),
)
VRAGEN = [
    mk("Wat bestelt Lena?", ["appelsap en taart", "water en frieten met ketchup", "chocomelk en een ijsje", "appelsap en frieten"], 0,
       "Ich möchte einen Apfelsaft und ein Stück Kuchen."),
    tabel("Klopt dit volgens de tekst?",
          [("Lena en Jonas zitten in een café.", J), ("Jonas heeft veel honger.", J), ("Jonas drinkt cola.", F),
           ("Jonas eet graag ijs.", J), ("Jonas houdt van taart.", F), ("Ze betalen tien euro.", F)],
          "Jonas drinkt ein Wasser en mag keinen Kuchen. Ze betalen zwölf Euro, twaalf euro."),
    mk("Wat betekent der Kellner?", ["de ober", "de kelder", "de kok", "de klant"], 0,
       "Der Kellner brengt het eten in een café of restaurant: de ober."),
    koppel("Koppel het eten aan de vertaling.",
           [["das Brot", "het brood"], ["der Käse", "de kaas"], ["die Wurst", "de worst"], ["das Ei", "het ei"]],
           ["de appel"],
           "De appel is der Apfel."),
    inv("Typ het Duitse woord voor water (zonder lidwoord).", ["Wasser"],
        "Das Wasser: het water."),
    mk("Hoe zeg je beleefd: ik wil graag een chocomelk?", ["Ich möchte einen Kakao, bitte.", "Ich bin einen Kakao, bitte.", "Ich mag einen Kakao, danke.", "Ich habe Kakao gern, bitte."], 0,
       "Ich möchte ... bitte: ik wil graag ... alsjeblieft."),
    mk("Wat betekent Ich habe Durst?", ["Ik heb dorst.", "Ik heb honger.", "Ik ben moe.", "Ik durf niet."], 0,
       "Durst is dorst, Hunger is honger."),
    inv("Vul aan: Ich habe ___. (ik heb honger)", ["Hunger"],
        "Ich habe Hunger: ik heb honger. Hunger krijgt een hoofdletter, het is een zelfstandig naamwoord."),
    keuze("Vul aan: Ich esse [[*gern|lecker|möchte]] Nudeln.",
          "Gern zet je na het werkwoord om te zeggen dat je iets graag doet: ich esse gern."),
    keuze("Vul aan: Jonas mag [[*keinen|kein|keine]] Kuchen.",
          "Kuchen is een der-woord. Na mögen wordt kein dan keinen, net zoals einen."),
    mk("Wat vraag je om te weten hoeveel iets kost?", ["Was kostet das?", "Wie spät ist es?", "Was möchtest du?", "Wo ist das?"], 0,
       "Was kostet das? Hoeveel kost dat?"),
    tabel("Is dit juist?",
          [("Lecker betekent lekker.", J), ("Die Milch is de melk.", J), ("Der Saft is het sap.", J),
           ("Das Eis is het ei.", F), ("Die Pommes zijn appels.", F), ("Bitte betekent dank je.", F)],
          "Das Eis is ijs, het ei is das Ei. Die Pommes zijn frieten. Bitte is alsjeblieft, danke is dank je."),
    mk("Wat betekent Ich trinke nicht gern Milch?", ["Ik drink niet graag melk.", "Ik drink graag melk.", "Ik drink geen melk meer.", "Ik wil melk drinken."], 0,
       "Nicht gern: niet graag."),
    inv("Vul aan: Die ___, bitte! (de rekening, alsjeblieft)", ["Rechnung"],
        "Die Rechnung: de rekening."),
    mk("Hoeveel moeten Lena en Jonas betalen?", ["12 euro", "20 euro", "2 euro", "10 euro"], 0,
       "Zwölf Euro: twaalf euro."),
    keuze("Vul aan: Was [[*möchtest|möchte|möchten]] du?",
          "Bij du hoort möchtest: Was möchtest du? Wat wil jij graag?"),
    mk("Wat zeg je als iemand je iets geeft?", ["Danke!", "Bitte schlafen!", "Tschüss!", "Hunger!"], 0,
       "Danke of danke schön: dank je."),
    mk("Wat is ein Brötchen?", ["een broodje", "een brood", "een broer", "een koekje"], 0,
       "Das Brötchen is een klein broodje, zoals een pistolet."),
    inv("Typ het Duitse woord voor lekker.", ["lecker"],
        "Lecker: lekker. Das ist lecker! Dat is lekker!"),
    mk("Wat eet Jonas in het café?", ["frieten met ketchup", "een stuk taart", "een broodje kaas", "soep"], 0,
       "Er möchte Pommes mit Ketchup: hij wil frieten met ketchup."),
]
