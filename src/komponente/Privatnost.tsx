import { site } from "@/site.config";
import type { Tekst } from "@/sadrzaj/nas";
import { Izbor } from "./Izbor";
import { Znak } from "./Znak";

export function Privatnost({ t }: { t: Tekst }) {
  const p = t.privatnost, dom = t.jezik === "nas" ? "/" : "/en";
  return (
    <main className="papir">
      <header><a href={dom} aria-label={site.puniNaziv}><Znak /></a><a href={p.drugi}>{t.drugi.oznaka}</a></header>
      <h1>{p.h1}</h1>
      <p className="papir-uvod">{p.uvod}</p>
      {p.dijelovi.map(([h, x]) => <section key={h}><h2>{h}</h2><p>{x}</p></section>)}
      <div className="dugmad"><Izbor>{p.promijeni}</Izbor><a className="dugme puno" href={dom}><span>{p.nazad}</span></a></div>
      <p className="sitno">{site.puniNaziv}, Stefan Racanović, Gradiška. <a href={`mailto:${site.email}`}>{site.email}</a>, <a href={`tel:+${site.telefonRaw}`}>{site.telefonMedj}</a></p>
    </main>
  );
}
