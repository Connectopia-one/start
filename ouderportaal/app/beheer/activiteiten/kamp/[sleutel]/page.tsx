import Link from "next/link";
import { notFound } from "next/navigation";
import { requireBeheerder } from "@/lib/auth";
import { createAdminClient } from "@/lib/supabase/admin";
import { Header } from "@/components/Header";
import {
  ACTIVITEITVELDEN,
  leeftijd,
  type Activiteit,
} from "@/lib/activiteiten";
import { groepeerKampen } from "@/lib/kampen";
import { inschrijvingenVanDag } from "@/lib/kampdagen";
import { Afdrukken } from "./Afdrukken";

export const dynamic = "force-dynamic";

/*
  Het voorblad van één kamp: één blad met de dagen, hoeveel kinderen er per
  dag komen, en welke kinderen met hun leeftijd.

  Kim op 9 december 2026: "1 blad hebben waar duidelijk opstaat welke dagen
  hoeveel en welke kinderen en leeftijd? dus geen overige info, die print ik
  met de infofiches af. maar een voorblad per kamp?"

  Dus bewust niets van de fiche: geen allergieën, geen telefoonnummers. Wie
  ingeschreven is maar nog geen fiche heeft, staat er wel op, met een sterretje,
  want dat kind komt ook.
*/

const KORT = ["zo", "ma", "di", "wo", "do", "vr", "za"];

function dagKop(datum: string) {
  const d = new Date(datum);
  return `${KORT[d.getDay()]} ${d.getDate()}/${d.getMonth() + 1}`;
}

type Rij = {
  sleutel: string;
  naam: string;
  leeftijd: string;
  zonderFiche: boolean;
  /* Per dag-id: komt (true), afwezig aangeduid (false), of niet op die dag. */
  dagen: Map<string, boolean>;
};

function plat(tekst: string) {
  return tekst.trim().toLowerCase();
}

export default async function KampVoorblad({
  params,
}: {
  params: Promise<{ sleutel: string }>;
}) {
  const { sleutel } = await params;
  const session = await requireBeheerder();
  const naam = session.profile?.full_name ?? session.email ?? "";

  const db = createAdminClient();
  const { data } = await db.from("activiteiten").select(ACTIVITEITVELDEN);
  const kamp = groepeerKampen((data ?? []) as Activiteit[]).find(
    (k) => k.sleutel === decodeURIComponent(sleutel),
  );
  if (!kamp) notFound();

  const ids = kamp.dagen.map((d) => d.id);
  const { data: deelnameData } = await db
    .from("deelnames")
    .select("activiteit_id, aanwezig, kinderen(id, naam, geboortedatum)")
    .in("activiteit_id", ids);

  const rijen = new Map<string, Rij>();
  for (const d of (deelnameData ?? []) as unknown as {
    activiteit_id: string;
    aanwezig: boolean | null;
    kinderen: { id: string; naam: string; geboortedatum: string | null } | null;
  }[]) {
    if (!d.kinderen) continue;
    const kind = d.kinderen;
    const rij = rijen.get(kind.id) ?? {
      sleutel: kind.id,
      naam: kind.naam,
      leeftijd: String(leeftijd(kind.geboortedatum) ?? ""),
      zonderFiche: false,
      dagen: new Map<string, boolean>(),
    };
    rij.dagen.set(d.activiteit_id, d.aanwezig !== false);
    rijen.set(kind.id, rij);
  }

  /* Ingeschreven maar nog zonder fiche: die komen ook. Ze staan nog niet in
     het ouderportaal, dus we nemen de naam en leeftijd van de inschrijving. */
  const perDag = await Promise.all(
    kamp.dagen.map(async (dag) => ({
      dag,
      lijst: await inschrijvingenVanDag(dag.naam, new Set()),
    })),
  );
  const kaal = (t: string) => t.replace(/\s*jaar.*$/i, "").trim();
  for (const { dag, lijst } of perDag) {
    for (const [id, jaar] of lijst.leeftijdVan) {
      const rij = rijen.get(id);
      if (rij && !rij.leeftijd) rij.leeftijd = kaal(jaar);
    }
    for (const k of lijst.zonderFiche) {
      const sleutelKind = `zonder:${plat(k.naam)}`;
      const rij = rijen.get(sleutelKind) ?? {
        sleutel: sleutelKind,
        naam: k.naam,
        leeftijd: kaal(k.leeftijd ?? ""),
        zonderFiche: true,
        dagen: new Map<string, boolean>(),
      };
      rij.dagen.set(dag.id, true);
      rijen.set(sleutelKind, rij);
    }
  }

  const lijst = [...rijen.values()].sort((a, b) =>
    a.naam.localeCompare(b.naam, "nl"),
  );
  const perDagAantal = kamp.dagen.map(
    (dag) => lijst.filter((r) => r.dagen.get(dag.id) === true).length,
  );
  const plaats = kamp.dagen.find((d) => d.plaats)?.plaats ?? null;
  const zonder = lijst.some((r) => r.zonderFiche);

  return (
    <>
      <Header
        naam={naam}
        rol="beheerder"
        terugHref={`/beheer/activiteiten?kamp=${encodeURIComponent(kamp.sleutel)}`}
        terugLabel="Kampen en lessen"
      />
      <main className="mx-auto w-full max-w-3xl flex-1 px-6 py-10">
        <div className="flex flex-wrap items-center justify-between gap-3 print:hidden">
          <Link
            href={`/beheer/activiteiten?kamp=${encodeURIComponent(kamp.sleutel)}`}
            className="text-sm text-forest-dark underline underline-offset-2"
          >
            Terug naar de dagen van dit kamp
          </Link>
          <Afdrukken />
        </div>

        <h1 className="mt-6 font-display text-3xl font-semibold text-ink print:mt-0">
          {kamp.naam}
        </h1>
        <p className="mt-1 text-ink-dim">
          {kamp.dagen.length} {kamp.dagen.length === 1 ? "dag" : "dagen"}
          {plaats && ` · ${plaats}`} · {lijst.length}{" "}
          {lijst.length === 1 ? "kind" : "kinderen"}
        </p>

        <ul className="mt-5 grid gap-2 sm:grid-cols-3 print:grid-cols-3">
          {kamp.dagen.map((dag, i) => (
            <li
              key={dag.id}
              className="rounded-lg border border-border bg-surface px-4 py-3"
            >
              <p className="text-sm text-ink-dim">
                {new Date(dag.datum!).toLocaleDateString("nl-BE", {
                  weekday: "long",
                  day: "numeric",
                  month: "long",
                })}
              </p>
              <p className="font-display text-2xl font-semibold text-ink">
                {perDagAantal[i]}{" "}
                <span className="text-base font-normal text-ink-dim">
                  {perDagAantal[i] === 1 ? "kind" : "kinderen"}
                </span>
              </p>
            </li>
          ))}
        </ul>

        <table className="mt-6 w-full border-collapse text-base">
          <thead>
            <tr className="border-b-2 border-ink/30 text-left">
              <th className="py-2 pr-3 font-semibold text-ink">Kind</th>
              <th className="py-2 pr-3 font-semibold text-ink">Leeftijd</th>
              {kamp.dagen.map((dag) => (
                <th
                  key={dag.id}
                  className="py-2 pr-3 text-center font-semibold text-ink"
                >
                  {dagKop(dag.datum!)}
                </th>
              ))}
            </tr>
          </thead>
          <tbody>
            {lijst.map((rij) => (
              <tr key={rij.sleutel} className="border-b border-border">
                <td className="py-1.5 pr-3 text-ink">
                  {rij.naam}
                  {rij.zonderFiche && " *"}
                </td>
                <td className="py-1.5 pr-3 text-ink-dim">
                  {/^\d+$/.test(rij.leeftijd) ? `${rij.leeftijd} jaar` : rij.leeftijd}
                </td>
                {kamp.dagen.map((dag) => {
                  const komt = rij.dagen.get(dag.id);
                  return (
                    <td key={dag.id} className="py-1.5 pr-3 text-center">
                      {komt === true ? "✓" : komt === false ? (
                        <span className="text-xs text-ink-dim">afwezig</span>
                      ) : ""}
                    </td>
                  );
                })}
              </tr>
            ))}
          </tbody>
          <tfoot>
            <tr className="border-t-2 border-ink/30">
              <td className="py-2 pr-3 font-semibold text-ink">Totaal</td>
              <td />
              {perDagAantal.map((n, i) => (
                <td
                  key={kamp.dagen[i].id}
                  className="py-2 pr-3 text-center font-semibold text-ink"
                >
                  {n}
                </td>
              ))}
            </tr>
          </tfoot>
        </table>

        {zonder && (
          <p className="mt-3 text-sm text-ink-dim">
            * Ingeschreven, maar nog geen fiche in het ouderportaal.
          </p>
        )}
        {lijst.length === 0 && (
          <p className="mt-6 text-sm text-ink-dim">
            Er staat nog geen kind op de dagen van dit kamp.
          </p>
        )}
      </main>
    </>
  );
}
