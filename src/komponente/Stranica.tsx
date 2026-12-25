import type { ReactNode } from "react";
import { cijene, site } from "@/site.config";
import { jos, sobe, sviRadovi, type Rad } from "@/sadrzaj/radovi";
import type { Tekst } from "@/sadrzaj/nas";
import { SLOVA, Slova, Znak, lambda } from "./Znak";
import { ProbaEkran } from "./ProbaEkran";

const tel = `tel:+${site.telefonRaw}`;
const viber = `viber://chat?number=%2B${site.telefonRaw}`;

function Dugme({ href, children, tip = "puno", ...o }: { href: string; children: ReactNode; tip?: string } & Record<string, unknown>) {
  return <a className={`dugme ${tip}`} href={href} {...o}><span>{children}</span></a>;
}

/** Slika koja se meko stopi u podlogu: AVIF gdje ga pretraživač zna, inače WebP. */
function Meko({ ime, w, h, ...o }: { ime: string; w: number; h: number; className?: string } & Record<`data-${string}`, string>) {
  return <picture><source type="image/avif" srcSet={`${ime}.avif`} /><img src={`${ime}.webp`} alt="" width={w} height={h} loading="lazy" decoding="async" {...o} /></picture>;
}

export function Stranica({ t }: { t: Tekst }) {
  const J = t.jezik;
  const novac = (k: keyof typeof cijene) => (J === "nas" ? cijene[k].km : cijene[k].eur);
  const cijena = (n: number) => (J === "nas" ? `${n.toLocaleString("de-DE")} KM` : `€${n.toLocaleString("en-GB")}`);
  const broj = J === "nas" ? site.telefon : site.telefonMedj;

  const teme = Object.keys(t.proba.teme) as (keyof typeof t.proba.teme)[];

  const podaci = sviRadovi.map((r) => ({
    slug: r.slug, naziv: r.naziv[J], vrsta: r.vrsta[J], status: t.sobe.status[r.status], opis: r.opis[J], sadrzi: r.sadrzi[J],
    link: r.link, ugradi: r.ugradi, slika: J === "en" && r.slikaEn ? r.slikaEn : r.slika, telefon: !!r.telefon, galerija: r.galerija, boja: r.boja, tekst: r.tekst,
  }));

  return (
    <>
      <a className="preskoci" href="#jos">{t.preskoci}</a>

      <header className="vrh" data-vrh data-boja="svijetlo">
        <a className="vrh-znak" href="#vrh" aria-label={site.puniNaziv}><Znak /><span aria-hidden="true">Web Studio</span></a>
        <nav aria-label={J === "nas" ? "Glavni meni" : "Main menu"}>
          {t.meni.map(([ime, h]) => <a key={h} href={h}>{ime}</a>)}
        </nav>
        <a className="jezik" href={t.drugi.href} hrefLang={t.drugi.hreflang} aria-label={t.drugi.opis} data-jezik>{t.drugi.oznaka}</a>
        <a className="vrh-cta" href="#kontakt">{t.cta}</a>
      </header>

      <main id="vrh">
        <section className="hodnik" data-hodnik aria-label={t.sobe.naslov}>
          <div className="scena">
            <canvas className="platno" data-platno aria-hidden="true" />
            <div className="soba s-ulaz" data-soba="ulaz" data-ton="svijetlo">
              {/* ime sa kućom u slovu, samo kad je pokret isključen */}
              <noscript data-mirni dangerouslySetInnerHTML={{ __html: MIRNI }} />
              <div className="ulaz-tekst" data-ulaz-tekst>
                <h1>{t.ulaz.h1}</h1>
                <div className="ulaz-dolje">
                  <p>{t.ulaz.p}</p>
                  <div className="dugmad">
                    <Dugme href="#kontakt">{t.cta}</Dugme>
                    <Dugme href="#radovi" tip="linija">{t.ulaz.dalje}</Dugme>
                  </div>
                </div>
              </div>
            </div>

            {sobe.map((r) => <Soba key={r.slug} r={r} t={t} />)}

            <div className="soba s-izlaz" data-soba="izlaz" data-ton="svijetlo" aria-hidden="true" />

            <nav className="tacke" data-tacke aria-label={t.sobe.naslov}>
              {sobe.map((r) => (
                <button key={r.slug} type="button" aria-label={r.naziv[J]}><svg viewBox="600 -4 168 176" aria-hidden="true"><path d={lambda(684)} /></svg></button>
              ))}
              <a href="#jos">{t.sobe.preskoci}</a>
            </nav>
          </div>
        </section>

        <section className="ulica" id="jos" data-ton="svijetlo" data-ulica aria-labelledby="jos-h2">
          <div className="ulica-prozor">
            <div className="ulica-traka" data-ulica-traka>
              <div className="ulica-glava"><h2 id="jos-h2">{t.jos.h2}</h2><p>{t.jos.p}</p></div>
              <ul>
                {jos.map((r) => (
                  <li key={r.slug}>
                    <button type="button" data-otvori={r.slug} aria-label={`${r.naziv[J]}. ${r.vrsta[J]}. ${t.sobe.status[r.status]}.`}>
                      <span className={r.zgrada ? "kuca sa-tablom" : "kuca"}>
                        <Meko ime={`/ulica/${r.zgrada ?? r.slika}-off`} w={480} h={815} data-ugaseno="" />
                        <Meko ime={`/ulica/${r.zgrada ?? r.slika}-on`} w={960} h={1629} className="upaljeno" />
                        <span className="izlog"><img src={`/radovi/${J === "en" && r.slikaEn ? r.slikaEn : r.slika}-k.webp`} alt="" width={480} height={1300} loading="lazy" decoding="async" /></span>
                        {r.zgrada && <span className="kuca-ime">{r.naziv[J]}</span>}
                      </span>
                      <span className="kuca-opis"><b>{r.vrsta[J]}</b><span>{t.sobe.status[r.status]}</span></span>
                    </button>
                  </li>
                ))}
              </ul>
              <div className="ulica-tacke" data-ulica-tacke aria-hidden="true">{jos.map((r, i) => <svg key={r.slug} className={i ? undefined : "tu"} viewBox="600 -4 168 176"><path d={lambda(684)} /></svg>)}</div>
            </div>
          </div>
        </section>

        <section className="proba" id="proba" data-ton="svijetlo" data-proba data-tema="restoran">
          <div className="proba-unos">
            <h2>{t.proba.h2}</h2>
            <p>{t.proba.p}</p>
            <div className="proba-polje">
              <label htmlFor="proba-ime">{t.proba.ime}</label>
              <input id="proba-ime" type="text" maxLength={26} placeholder={t.proba.primjer} autoComplete="organization" enterKeyHint="done" />
            </div>
            <fieldset>
              <legend>{t.proba.cime}</legend>
              {teme.map((k, i) => (
                <label key={k} className="cip"><input type="radio" name="proba-tema" id={`proba-${k}`} value={k} defaultChecked={i === 0} /><span>{t.proba.teme[k]}</span></label>
              ))}
            </fieldset>
          </div>
          <div className="mjesto" data-vidi>
            <div className="proba-pod" aria-hidden="true">{teme.map((k, i) => <span key={k} data-kuca={k} className={i ? undefined : "tu"} />)}</div>
            <div className="vasa">
              {teme.map((k, i) => <Meko key={k} ime={`/ulica/${k}-off`} w={480} h={815} data-kuca={k} className={i ? undefined : "tu"} />)}
              {teme.map((k, i) => <Meko key={k} ime={`/ulica/${k}-on`} w={960} h={1629} data-kuca={k} className={i ? "upaljeno" : "upaljeno tu"} />)}
              <p className="tabla" aria-hidden="true"><span data-tabla>{t.proba.ekran.restoran.ime}</span></p>
              <div className="ekran" data-proba-glavni aria-live="polite"><ProbaEkran t={t} /></div>
            </div>
          </div>
          <div className="proba-dalje">
            <Dugme href="#kontakt" data-odmah="" data-proba-hocu="">{t.proba.dugme}</Dugme>
            <p className="sitno">{t.proba.biljeska}</p>
          </div>
        </section>

        <section className="cijene" id="cijene" data-ton="tamno" data-cijene data-valuta={t.valuta} data-paket="business">
          <div className="cijene-glava"><h2>{t.cijene.h2}</h2><p>{t.cijene.p}</p></div>
          <div className="gradnja">
            <div className="maketa" aria-hidden="true">
              <img data-maketa-osnova src="/cijene/08.webp" alt="" width={1080} height={840} loading="lazy" decoding="async" />
              <canvas data-maketa width={1080} height={840} />
              {t.cijene.dodatak.map((d) => <img key={d.id} className={`dodatak-slika ds-${d.id}`} src={`/cijene/${d.id}.webp`} alt="" width={1080} height={840} loading="lazy" decoding="async" />)}
            </div>
            <div className="ukupno" aria-live="polite">
              <p className="ukupno-sta"><b data-u-paket>Business</b>, {t.cijene.od}</p>
              <p className="ukupno-iznos"><output data-u-iznos>{cijena(novac("business"))}</output></p>
              <p className="ukupno-mj" data-u-mj hidden />
            </div>
          </div>
          <div className="izbor">
            <fieldset className="paketi">
              <legend>{t.cijene.osnova}</legend>
              {t.cijene.paketi.map((p, i) => (
                <label key={p.id} className="paket">
                  <input type="radio" name="paket" id={`paket-${p.id}`} value={p.id} defaultChecked={i === 1} data-ime={p.ime} data-rok={p.rok} data-iznos={novac(p.id as "start")} />
                  <span className="paket-red"><b>{p.ime}</b><span className="paket-cijena">{t.cijene.od} {cijena(novac(p.id as "start"))}</span></span>
                  <span className="paket-za">{p.za}</span>
                  <span className="paket-stavke"><ul>{p.stavke.map((s) => <li key={s}>{s}</li>)}</ul></span>
                </label>
              ))}
            </fieldset>
            <fieldset className="dodaci">
              <legend>{t.cijene.dodaci}</legend>
              {t.cijene.dodatak.map((d) => (
                <label key={d.id} className="dodatak">
                  <input type="checkbox" id={`dodatak-${d.id}`} value={d.id} data-ime={d.ime} data-iznos={novac(d.id as "jezik")} data-mjesecno={d.mjesecno ? "1" : undefined} />
                  <span className="kvaka" aria-hidden="true" />
                  <span>{d.ime}</span>
                  <span className="dodatak-cijena">+{cijena(novac(d.id as "jezik"))}{d.mjesecno ? <small> {t.cijene.mjesecno}</small> : null}</span>
                </label>
              ))}
            </fieldset>
            <div className="izbor-kraj">
              <p>{t.cijene.rok}: <b data-u-rok>{t.cijene.paketi[1].rok}</b></p>
              <Dugme href="#kontakt" data-odmah="" data-cijene-posalji="">{t.cijene.dugme}</Dugme>
              <p className="sitno">{t.cijene.napomena}</p>
            </div>
          </div>
        </section>

        <section className="kako" data-ton="svijetlo" data-kako>
          <h2>{t.kako.h2}</h2>
          <div className="kako-scena" data-kako-scena aria-hidden="true">
            <canvas className="kako-platno" />
            <p className="balon b-pitanje">{t.kako.rijeci.pitanje}</p>
            <p className="balon b-odgovor">{t.kako.rijeci.odgovor}</p>
          </div>
          <ol>{t.kako.koraci.map(([kad, sta], i) => (
            <li key={kad}><img className="korak-slika" src={`/kako/${["03", "22", "38", "52"][i]}.webp`} alt="" width={1080} height={1080} loading="lazy" decoding="async" /><div><h3>{kad}</h3><p>{sta}</p></div></li>
          ))}</ol>
        </section>

        <section className="omeni" id="o-meni" data-ton="svijetlo">
          <h2>{t.omeni.h2}</h2>
          <a className="broj" href={tel}>{broj}</a>
          <div>{t.omeni.p.map((p) => <p key={p}>{p}</p>)}</div>
        </section>

        <section className="pitanja" data-ton="svijetlo">
          <h2>{t.pitanja.h2}</h2>
          <div>
            {t.pitanja.lista.map(([q, a]) => (
              <details key={q} name="pitanja"><summary>{q}<svg viewBox="600 -4 168 176" aria-hidden="true"><path d={lambda(684)} /></svg></summary><p>{a}</p></details>
            ))}
          </div>
        </section>

        <section className="kontakt" id="kontakt" data-ton="svijetlo">
          <div className="prag" data-vidi>
            <div className="prag-tekst"><h2>{t.kontakt.h2}</h2><p>{t.kontakt.p}</p></div>
            <Meko ime="/kontakt" w={1200} h={1150} className="prag-slika" />
          </div>
          <div className="svjetlost" data-javi>
            <ul className="javi">
              <li><a href={viber}><b>Viber</b><span>{broj}</span></a></li>
              <li><a href={`https://wa.me/${site.telefonRaw}`} data-wa target="_blank" rel="noopener"><b>WhatsApp</b><span>{broj}</span></a></li>
              <li><a href={tel}><b>{t.kontakt.pozovite}</b><span>{broj}</span></a></li>
              <li><a href={`mailto:${site.email}`}><b>Email</b><span>{site.email}</span></a></li>
            </ul>
            <form data-forma data-kljuc={site.web3formsKey} data-wa={site.telefonRaw} data-salje={t.kontakt.salje}>
              <input type="checkbox" name="botcheck" id="botcheck" tabIndex={-1} autoComplete="off" className="zamka" aria-hidden="true" />
              <p className="direktno">{t.kontakt.pisite}</p>
              <div><label htmlFor="ime">{t.kontakt.ime}</label><input id="ime" name="ime" required autoComplete="name" /></div>
              <div><label htmlFor="veza">{t.kontakt.veza}</label><input id="veza" name="kontakt" required autoComplete="tel" /></div>
              <div><label htmlFor="firma">{t.kontakt.firma}</label><input id="firma" name="firma" required autoComplete="organization" /></div>
              <div><label htmlFor="poruka">{t.kontakt.poruka} <small>{t.kontakt.neobavezno}</small></label><textarea id="poruka" name="poruka" rows={3} /></div>
              <button className="dugme puno" type="submit"><span data-posalji>{t.kontakt.posalji}</span></button>
              <p className="greska" data-greska hidden role="alert">{t.kontakt.greska} <a href={`https://wa.me/${site.telefonRaw}`} target="_blank" rel="noopener">{t.kontakt.greskaLink}</a></p>
            </form>
            <div className="hvala" data-hvala hidden tabIndex={-1}><p>{t.kontakt.hvala}</p><p>{t.kontakt.hvala2} <a href={tel}>{broj}</a></p></div>
          </div>
        </section>
      </main>

      <footer className="dno" data-ton="svijetlo">
        <svg className="dno-znak" viewBox="-10 -4 984 330" role="img" aria-label="Racan" data-dno>
          <defs><linearGradient id="g-svj" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#f3faf6" stopOpacity=".95" /><stop offset=".35" stopColor="#d9ebe5" stopOpacity=".5" /><stop offset="1" stopColor="#d9ebe5" stopOpacity="0" /></linearGradient></defs>
          <g className="dno-svjetlo">
            {[260, 684].map((x) => [0, 1, 2, 3].map((i) => <path key={`${x}${i}`} d={`M${x - 56 - i} 168H${x + 56 + i}L${x + 120 + i * 14} 330H${x - 120 - i * 14}Z`} fill="url(#g-svj)" opacity={0.3} />))}
            <path d="M260 48L316 168H204Z" /><path d="M684 48L740 168H628Z" />
          </g>
          <g fill="currentColor"><Slova /></g>
        </svg>
        <div className="dno-red">
          <p>© {new Date().getFullYear()} {site.puniNaziv}. {t.podnozje}</p>
          <p><a href={site.facebook} target="_blank" rel="noopener">Facebook</a><a href={t.privatnost.put}>{t.privatnost.ime}</a><a href={t.drugi.href} hrefLang={t.drugi.hreflang} data-jezik>{t.drugi.oznaka === "EN" ? "English" : t.drugi.oznaka}</a></p>
        </div>
      </footer>

      <nav className="traka" data-traka aria-label={t.brzo}><a href={viber}>Viber</a><a href="#kontakt">{t.cta}</a></nav>

      <dialog className="preglednik" data-preglednik aria-labelledby="pr-ime">
        <div className="pr-glava">
          <h2 id="pr-ime" data-pr-ime />
          <div className="pr-izbor" role="group" data-pr-izbor>
            <button type="button" data-pr-v="d" aria-pressed="false">{t.preglednik.racunar}</button>
            <button type="button" data-pr-v="m" aria-pressed="false">{t.preglednik.telefon}</button>
          </div>
          <div className="pr-listaj">
            {([[-1, t.preglednik.prosli], [1, t.preglednik.sljedeci]] as const).map(([k, ime]) => (
              <button key={k} type="button" data-pr-listaj={k} aria-label={ime} title={ime}><svg viewBox="600 -4 168 176" aria-hidden="true"><path d={lambda(684)} /></svg></button>
            ))}
          </div>
          <button type="button" className="pr-zatvori" data-pr-zatvori autoFocus>{t.preglednik.zatvori}</button>
        </div>
        <div className="pr-tijelo">
          <div className="pr-tekst">
            <button type="button" className="pr-vrsta" data-pr-vise aria-expanded="false" aria-controls="pr-detalji"><span data-pr-vrsta /><svg viewBox="600 -4 168 176" aria-hidden="true"><path d={lambda(684)} /></svg></button>
            <div className="pr-detalji" id="pr-detalji"><div><p data-pr-opis /><h3>{t.preglednik.sadrzi}</h3><ul data-pr-sadrzi /></div></div>
            <div className="dugmad">
              <a className="dugme puno" data-pr-link target="_blank" rel="noopener" href="#"><span>{t.preglednik.uzivo}</span></a>
              <a className="dugme linija" data-odmah data-pr-hocu href="#kontakt"><span>{t.preglednik.hocu}</span></a>
            </div>
          </div>
          <div className="pr-okvir" data-pr-okvir tabIndex={0} />
        </div>
      </dialog>
      <div className="zavjesa" data-zavjesa aria-hidden="true" />
      <script type="application/json" id="podaci" dangerouslySetInnerHTML={{ __html: JSON.stringify(podaci).replace(/</g, "\\u003c") }} />
    </>
  );
}

const MIRNI = `<svg class="mirni" viewBox="0 -2 964 174" aria-hidden="true"><defs><clipPath id="c-vrata"><path d="M684 48L740 168H628Z"/></clipPath></defs><image href="/film/l/00.webp" x="556" y="30" width="256" height="144" clip-path="url(#c-vrata)"/><g fill="#f2f5f4">${[SLOVA.R, lambda(260), SLOVA.C, lambda(684), SLOVA.N].map((d) => `<path d="${d}"/>`).join("")}</g></svg>`;

function Soba({ r, t }: { r: Rad; t: Tekst }) {
  const J = t.jezik;
  const svijetlo = r.tekst.startsWith("#e") || r.tekst.startsWith("#f");
  return (
    <article className={`soba s-${r.slika}`} data-soba={r.slug} data-slika={r.slika} data-znak={r.znak} data-ton={svijetlo ? "svijetlo" : "tamno"} style={{ ["--b" as string]: r.boja, ["--t" as string]: r.tekst }} {...(r.slug === "vidra" ? { id: "radovi" } : {})}>
      {/* vidi se samo kad je pokret isključen */}
      <picture>
        {r.slug !== "vidra" && <source media="(max-width: 999px)" srcSet={`/radovi/${r.slika}-mp.webp`} />}
        <img className="mirna-slika" src={r.slug === "vidra" ? "/radovi/vidra-dnevni.webp" : `/radovi/${r.slika}-dp.webp`} alt="" loading="lazy" decoding="async" />
      </picture>
      <div className="opis" data-opis>
        <h2>{r.slika === "magnet" ? r.naziv[J].split(" ").map((w, i) => <span key={w}>{i ? ` ${w}` : w}</span>) : r.naziv[J]}</h2>
        <p className="meta">{r.vrsta[J]}<br /><i>{t.sobe.status[r.status]}</i></p>
        <p className="sta">{r.opis[J]}</p>
        <button type="button" className="dugme puno" data-otvori={r.slug}><span>{t.sobe.udji}</span></button>
      </div>
    </article>
  );
}
