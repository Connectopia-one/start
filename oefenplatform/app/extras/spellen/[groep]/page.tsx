import { SpellenPagina } from "@/components/extras/SpellenPagina";
import { spelGroepen } from "@/inhoud/extras";

export function generateStaticParams() {
  return spelGroepen.map((g) => ({ groep: g.slug }));
}

export async function generateMetadata({ params }: { params: Promise<{ groep: string }> }) {
  const slug = (await params).groep;
  const groep = spelGroepen.find((g) => g.slug === slug);
  return { title: `${groep?.titel ?? "Educatieve spellen"} — Oefenplatform Connectopia` };
}

export default async function Page({ params }: { params: Promise<{ groep: string }> }) {
  return <SpellenPagina groep={(await params).groep} />;
}
