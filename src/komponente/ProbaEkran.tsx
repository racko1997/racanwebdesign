import type { Tekst } from "@/sadrzaj/nas";

/** Pet malih sajtova. Ime firme upisuje posjetilac, a izgled zavisi od djelatnosti. */
export function ProbaEkran({ t }: { t: Tekst }) {
  const E = t.proba.ekran;
  const v = (n: string) => (/^\d+$/.test(n) ? (t.jezik === "nas" ? `${n} KM` : `€${n}`) : /^(od|from) \d+$/.test(n) ? (t.jezik === "nas" ? `${n} KM` : n.replace(/(\d+)/, "€$1")) : n);
  return (
    <>
      {(Object.keys(E) as (keyof typeof E)[]).map((k, i) => {
        const e = E[k];
        return (
          <div key={k} className={`mini m-${k}`} data-mini={k} data-primjer={e.ime} hidden={i > 0}>
            <div className="mini-nav"><b data-ime>{e.ime}</b><span>{e.nav.map((n) => <i key={n}>{n}</i>)}</span></div>
            <div className="mini-hero">
              <img className="mini-sl" src={k === "smjestaj" ? "/radovi/vidra-jesen.webp" : `/mini/${k}.webp`} alt="" loading="lazy" decoding="async" />
              <p className="mini-ime" data-ime>{e.ime}</p>
              <p className="mini-h">{e.h}</p>
              <span className="mini-cta">{e.cta}</span>
            </div>
            <div className="mini-dno"><p>{e.a}</p><ul>{e.s.map(([a, b]) => <li key={a}><span>{a}</span><span>{v(b)}</span></li>)}</ul></div>
          </div>
        );
      })}
    </>
  );
}
