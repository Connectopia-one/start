import "server-only";
import { createAdminClient } from "@/lib/supabase/admin";
import {
  gaatOverEenKind,
  maakGroepen,
  vindWaarde,
  type Aanvraag,
} from "@/lib/aanvraaglijsten";
import {
  datumUitNaam,
  plaatsUitNaam,
  zoekGezin,
  zoekKind,
} from "@/lib/kindzoeken";
import { portaalGezinnen, portaalKinderen } from "@/lib/portaalkinderen";

/*
  De kampdagen voor het team, rechtstreeks uit de inschrijvingen.

  Kim op 8 december 2026: "mijn geleiders kunnen de lijsten van de kampen en
  de aanwezigheden niet bekijken en aanduiden vanuit hun account." Een
  kampdag kwam pas bij /team/aanwezigheden als Kim eerst in Beheer op "Zet
  alle kampdagen bij Kampen en lessen" klikte. Vergat ze dat, dan zag het
  team een lege of halve lijst.

  Daarom twee dingen hier:

  1. nieuweKampdagenAanmaken: elke kampdag uit de inschrijvingen die vandaag
     of later valt en nog nergens staat, komt er vanzelf bij, met de
     kinderen die al een fiche hebben. Een dag die er al staat (ook in het
     archief) blijft onaangeroerd: wie Kim van een lijst haalde, komt er zo
     niet stilletjes terug op.

  2. inschrijvingenVanDag: voor één dag, wie ingeschreven is maar nog niet op
     de lijst staat, en wie nog geen fiche heeft. Het team ziet die namen en
     kan ze er zelf op zetten.

  Dit gebruikt de sleutel van de beheerder, maar enkel na requireStaff in de
  pagina, en het team krijgt nooit de aanvragen zelf te zien: geen bedragen,
  geen betaalstatus, geen mailadressen.
*/

const VELDEN = "id, onderwerp, soort, gegevens, gezien, afgehandeld, created_at";

async function kampdagGroepen() {
  const db = createAdminClient();
  const { data } = await db
    .from("aanvragen")
    .select(VELDEN)
    .order("created_at", { ascending: false })
    .limit(1000);
  return maakGroepen(((data ?? []) as Aanvraag[]).filter(gaatOverEenKind)).filter(
    (g) => datumUitNaam(g.naam) !== null,
  );
}

export async function nieuweKampdagenAanmaken(): Promise<number> {
  const db = createAdminClient();
  const vandaag = new Date().toISOString().slice(0, 10);
  const [groepen, { data: bestaandData }] = await Promise.all([
    kampdagGroepen(),
    db.from("activiteiten").select("naam"),
  ]);
  const bestaand = new Set(
    ((bestaandData ?? []) as { naam: string }[]).map((a) => a.naam),
  );
  const nieuw = groepen.filter(
    (g) => !bestaand.has(g.naam) && (datumUitNaam(g.naam) ?? "") >= vandaag,
  );
  if (nieuw.length === 0) return 0;

  const portaal = await portaalKinderen();
  for (const groep of nieuw) {
    const { data: gemaakt, error } = await db
      .from("activiteiten")
      .insert({
        naam: groep.naam,
        soort: "kamp",
        datum: datumUitNaam(groep.naam),
        plaats: plaatsUitNaam(groep.naam),
      })
      .select("id")
      .single();
    if (error || !gemaakt) continue;
    const ids = new Set<string>();
    for (const rij of groep.rijen) {
      const kind = zoekKind(
        rij.kind,
        {
          gsm: vindWaarde(rij.aanvraag.gegevens, "gsm"),
          mail: vindWaarde(rij.aanvraag.gegevens, "mail"),
        },
        portaal,
      );
      if (kind) ids.add(kind.id);
    }
    if (ids.size) {
      await db.from("deelnames").upsert(
        [...ids].map((kind_id) => ({
          activiteit_id: (gemaakt as { id: string }).id,
          kind_id,
        })),
        { onConflict: "activiteit_id,kind_id" },
      );
    }
  }
  return nieuw.length;
}

export type NogNietErop = { naam: string; kindId: string };
export type ZonderFiche = {
  naam: string;
  leeftijd: string | null;
  ouder: string | null;
  gsm: string | null;
  /* Het gezin, als het al een account heeft in het ouderportaal. */
  gezinId: string | null;
};

export async function inschrijvingenVanDag(
  naam: string,
  opDeLijst: Set<string>,
): Promise<{
  nogNietErop: NogNietErop[];
  zonderFiche: ZonderFiche[];
  /* De leeftijd zoals de ouder ze op de inschrijving zette, per kind met een
     fiche: handig waar de fiche nog geen geboortedatum heeft. */
  leeftijdVan: Map<string, string>;
}> {
  const leeftijdVan = new Map<string, string>();
  const groep = (await kampdagGroepen()).find((g) => g.naam === naam);
  if (!groep) return { nogNietErop: [], zonderFiche: [], leeftijdVan };

  const [portaal, gezinnen] = await Promise.all([
    portaalKinderen(),
    portaalGezinnen(),
  ]);
  const nogNietErop: NogNietErop[] = [];
  const zonderFiche: ZonderFiche[] = [];
  const gezien = new Set<string>();
  for (const rij of groep.rijen) {
    const gsm = vindWaarde(rij.aanvraag.gegevens, "gsm");
    const mail = vindWaarde(rij.aanvraag.gegevens, "mail");
    const kind = zoekKind(rij.kind, { gsm, mail }, portaal);
    if (kind) {
      if (rij.leeftijd) leeftijdVan.set(kind.id, rij.leeftijd);
      if (!opDeLijst.has(kind.id) && !gezien.has(kind.id)) {
        gezien.add(kind.id);
        nogNietErop.push({ naam: kind.naam, kindId: kind.id });
      }
    } else {
      zonderFiche.push({
        naam: rij.kind,
        leeftijd: rij.leeftijd,
        ouder: vindWaarde(rij.aanvraag.gegevens, "ouder"),
        gsm,
        gezinId: zoekGezin({ gsm, mail }, gezinnen)?.id ?? null,
      });
    }
  }
  return { nogNietErop, zonderFiche, leeftijdVan };
}
