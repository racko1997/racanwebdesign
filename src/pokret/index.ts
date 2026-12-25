import { hodnik } from "./hodnik";
import { kako } from "./kako";
import { maketa } from "./maketa";
import { ulica } from "./ulica";

/**
 * Sav pokret i sve kontrole na stranici. Radi direktno sa HTML-om,
 * pa stranica ima sav sadržaj i bez JavaScripta.
 */
type Opcije = { put?: string; naUpit?: () => void; pregled?: boolean };
type Podatak = { slug: string; naziv: string; vrsta: string; status: string; opis: string; sadrzi: string[]; link?: string; ugradi?: string; slika: string; telefon: boolean; galerija?: string[]; boja: string; tekst: string };

export function pokreni({ put = "/", naUpit, pregled = false }: Opcije = {}) {
  const kap = new AbortController(), o = { signal: kap.signal };
  const d = document, $ = <T extends Element = HTMLElement>(q: string, r: ParentNode = d) => r.querySelector<T>(q);
  const $$ = <T extends Element = HTMLElement>(q: string, r: ParentNode = d) => [...r.querySelectorAll<T>(q)];
  const mirno = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const vrh = $("[data-vrh]")!, traka = $("[data-traka]")!, hod = $("[data-hodnik]")!;
  const meta = $<HTMLMetaElement>("meta[name=theme-color]");
  const boja = (ton: string, b: string, uvod = false) => { vrh.dataset.boja = ton; vrh.style.setProperty("--vb", b); vrh.toggleAttribute("data-uvod", uvod); if (meta && !b.startsWith("var")) meta.content = b; };

  /* hodnik, a iz njega se izađe na ulicu */
  const uls = $("[data-ulica]")!, ul = ulica(uls, mirno, kap.signal);
  let H: ReturnType<typeof hodnik> | null = null;
  if (!mirno && typeof createImageBitmap === "function" && "roundRect" in CanvasRenderingContext2D.prototype) {
    d.documentElement.classList.add("k");
    H = hodnik(hod, put, boja, ul);
  }
  else { // mirna verzija: ime sa kućom u slovu stoji u noscript bloku
    d.documentElement.classList.remove("k");
    const n = $("[data-mirni]"); if (n && !$(".mirni")) n.insertAdjacentHTML("afterend", (n.textContent!.includes("<svg") ? n.textContent! : n.innerHTML).replace('href="/film', `href="${put}film`));
  }
  (window as unknown as { racanRadi: boolean }).racanRadi = true;
  ul.mjeri();

  /* boja zaglavlja i skrivanje pri skrolu nadole. Položaji se mjere samo kad se promijeni veličina, ne u skrolu. */
  const gradnja = $(".gradnja")!;
  const sek = $$("main > section:not(.hodnik), footer.dno");
  let mj: { y: number; ton: string; b: string }[] = [], dn = 0, kraju = 0, kon = 0, gy = 0, zy = scrollY, zad = -1;
  const izmjeri = () => {
    mj = sek.map((e) => ({ y: e.getBoundingClientRect().top + scrollY, ton: e.dataset.ton!, b: getComputedStyle(e).backgroundColor }));
    dn = uls.getBoundingClientRect().top + scrollY; kraju = dn + uls.offsetHeight; kon = $("#kontakt")!.getBoundingClientRect().top + scrollY; zad = -1;
    gy = $(".izbor")!.getBoundingClientRect().top + scrollY - gradnja.offsetHeight;
  };
  const prati = () => {
    const y = scrollY;
    if (y > dn - 38) {
      let i = 0; while (i + 1 < mj.length && mj[i + 1].y <= y + 38) i++;
      if (i !== zad) { zad = i; boja(mj[i].ton, mj[i].b === "rgba(0, 0, 0, 0)" ? "#0f1720" : mj[i].b); }
    } else { if (zad >= 0 && H) H.boja(); zad = -1; if (!H) boja("svijetlo", "var(--ink)", y < innerHeight * 0.3); }
    if (Math.abs(y - zy) > 5) { const krij = y > zy && y > 60; vrh.classList.toggle("skriveno", krij); d.documentElement.classList.toggle("glava", !krij); zy = y; }
    gradnja.classList.toggle("gore", y >= gy - 64);
    vrh.classList.toggle("puno", y > innerHeight * 0.12);
    traka.classList.toggle("vidi", y > kraju - innerHeight * 0.35 && y < kon - innerHeight * 0.75);
  };
  izmjeri(); prati();
  addEventListener("scroll", prati, { passive: true, ...o });

  /* scene se upale kad dođu na ekran */
  const vid = new IntersectionObserver((e) => e.forEach((x) => { if (x.isIntersecting && (x.intersectionRatio > 0.24 || x.boundingClientRect.top < 0)) { x.target.classList.add("u"); vid.unobserve(x.target); } }), { threshold: [0, 0.05, 0.25] });
  $$("[data-vidi]").forEach((e) => vid.observe(e));

  /* kako radim */
  const film = H ? kako($("[data-kako]")!, put, kap.signal) : null;
  const ro = new ResizeObserver(() => { ul.mjeri(); film?.mjeri(); izmjeri(); prati(); }); ro.observe(d.body);
  kap.signal.addEventListener("abort", () => { ro.disconnect(); vid.disconnect(); });

  /* linkovi unutar stranice */
  d.addEventListener("click", (e) => {
    const a = (e.target as Element).closest?.("a[href^='#']") as HTMLAnchorElement | null;
    if (!a) return;
    const h = a.getAttribute("href")!;
    if (H?.idi(h)) { e.preventDefault(); return; }
    const cilj = h === "#vrh" ? d.body : a.hasAttribute("data-odmah") ? $("[data-javi]") : $(h);
    if (!cilj) return;
    e.preventDefault();
    const top = h === "#vrh" ? 0 : cilj.getBoundingClientRect().top + scrollY;
    scrollTo({ top, behavior: mirno || Math.abs(top - scrollY) > innerHeight * 4 ? "auto" : "smooth" });
  }, o);
  if (location.hash && H) requestAnimationFrame(() => H!.idi(location.hash));

  /* preglednik radova. Svaki rad ima svoju adresu (#slug), a "nazad" na telefonu ga zatvori. */
  const pr = $<HTMLDialogElement>("[data-preglednik]")!, svi: Podatak[] = JSON.parse($("#podaci")!.textContent!), okv = $("[data-pr-okvir]", pr)!, vise = $("[data-pr-vise]", pr)!;
  let otvoren: Podatak | null = null, vracaj: HTMLElement | null = null, uIstoriji = false;
  const usko = () => innerWidth < 1000;
  const slika = (n: string) => { const i = new Image(); i.src = `${put}radovi/${n}.webp`; i.alt = ""; i.decoding = "async"; return i; };
  const pogled = (v: string) => {
    if (!otvoren) return;
    const p = otvoren; okv.replaceChildren(); okv.dataset.v = v;
    $$("[data-pr-v]", pr).forEach((b) => b.setAttribute("aria-pressed", String((b as HTMLElement).dataset.prV === v)));
    if (p.ugradi) { const f = d.createElement("iframe"); f.src = (put === "/" ? p.ugradi : put + p.ugradi.slice(1)) + `#jezik=${d.documentElement.lang === "en" ? "en" : "sr"}`; f.title = p.naziv; okv.append(f); }
    else if (p.galerija) p.galerija.forEach((g) => okv.append(slika(g)));
    else okv.append(slika(`${p.slika}-${v === "m" && !p.telefon ? "k" : v}`));
    okv.scrollTop = 0;
  };
  const prikazi = (p: Podatak) => {
    otvoren = p; vise.setAttribute("aria-expanded", "false");
    pr.style.setProperty("--b", p.boja); pr.style.setProperty("--t", p.tekst);
    $("[data-pr-ime]", pr)!.textContent = p.naziv;
    $("[data-pr-vrsta]", pr)!.textContent = `${p.vrsta}. ${p.status}.`;
    $("[data-pr-opis]", pr)!.textContent = p.opis;
    $("[data-pr-sadrzi]", pr)!.replaceChildren(...p.sadrzi.map((s) => { const l = d.createElement("li"); l.textContent = s; return l; }));
    const l = $<HTMLAnchorElement>("[data-pr-link]", pr)!; l.hidden = !p.link; if (p.link) l.href = p.link;
    ($("[data-pr-izbor]", pr) as HTMLElement).hidden = !p.telefon;
    pogled(usko() && !p.ugradi ? "m" : "d");
  };
  const istorija = (nova: boolean, slug: string) => { try { history[nova ? "pushState" : "replaceState"](history.state, "", `#${slug}`); if (nova) uIstoriji = true; } catch { /* u okviru bez istorije radi i ovako */ } };
  const otvori = (slug: string, iz: HTMLElement | null) => {
    const p = svi.find((q) => q.slug === slug); if (!p) return;
    vracaj = iz; prikazi(p); if (!pr.open) pr.showModal(); d.documentElement.style.overflow = "hidden";
    if (location.hash !== `#${slug}`) istorija(true, slug);
  };
  $$("[data-otvori]").forEach((b) => b.addEventListener("click", () => otvori(b.dataset.otvori!, b), o));
  $$("[data-pr-v]", pr).forEach((b) => b.addEventListener("click", () => pogled(b.dataset.prV!), o));
  $$("[data-pr-listaj]", pr).forEach((b) => b.addEventListener("click", () => {
    const p = svi[(svi.indexOf(otvoren!) + +b.dataset.prListaj! + svi.length) % svi.length]; prikazi(p); istorija(false, p.slug);
  }, o));
  vise.addEventListener("click", () => vise.setAttribute("aria-expanded", String(vise.getAttribute("aria-expanded") !== "true")), o);
  $("[data-pr-zatvori]", pr)!.addEventListener("click", () => pr.close(), o);
  pr.addEventListener("close", () => {
    d.documentElement.style.overflow = ""; okv.replaceChildren(); vracaj?.focus({ preventScroll: true });
    if (uIstoriji) { uIstoriji = false; history.back(); } else if (otvoren && location.hash === `#${otvoren.slug}`) try { history.replaceState(history.state, "", location.pathname + location.search); } catch { /* isto */ }
    otvoren = null;
  }, o);
  addEventListener("popstate", () => { if (pr.open) { uIstoriji = false; pr.close(); } }, o);
  if (svi.some((q) => `#${q.slug}` === location.hash)) otvori(location.hash.slice(1), null);

  /* forma se dopuni onim što je posjetilac već izabrao */
  const por = $<HTMLTextAreaElement>("#poruka")!, fir = $<HTMLInputElement>("#firma")!;
  const wa = $<HTMLAnchorElement>("[data-wa]", $(".javi")!)!, waPut = wa.href;
  const zaWa = () => { const v = por.value.trim(); wa.href = v ? `${waPut}?text=${encodeURIComponent(v)}` : waPut; };
  por.addEventListener("input", zaWa, o);
  const dopisi = (red: string) => { if (!por.value.includes(red)) por.value = por.value ? `${por.value.trim()}\n${red}` : red; zaWa(); };
  $("[data-pr-hocu]", pr)!.addEventListener("click", (e) => {
    e.preventDefault(); e.stopPropagation();
    if (otvoren) dopisi(`${$("[data-pr-hocu]", pr)!.textContent!.trim()}: ${otvoren.naziv}`);
    vracaj = null; pr.close();
    // tek kad se istorija vrati na mjesto, da je povratak skrola ne poništi
    setTimeout(() => scrollTo({ top: $("[data-javi]")!.getBoundingClientRect().top + scrollY, behavior: "auto" }), 60);
  }, o);

  /* probajte svoj */
  const proba = $("[data-proba]")!, unos = $<HTMLInputElement>("#proba-ime")!;
  const tema = () => $<HTMLInputElement>("input[name=proba-tema]:checked", proba)!;
  const natpis = $("[data-tabla]", proba)!;
  /** Duže ime se smanji taman toliko da stane na tablu. */
  const stane = () => { const tb = natpis.parentElement!; tb.style.setProperty("--s", "1"); const naj = tb.clientWidth * 0.92, w = Math.max(natpis.offsetWidth, natpis.scrollWidth); if (w > naj) tb.style.setProperty("--s", (naj / w).toFixed(3)); };
  const osvjezi = () => {
    const k = tema().value, ime = unos.value.trim();
    proba.dataset.tema = k; $$("[data-kuca]", proba).forEach((e) => e.classList.toggle("tu", e.dataset.kuca === k));
    $$("[data-mini]", proba).forEach((m) => {
      m.hidden = m.dataset.mini !== k;
      const n = ime || m.dataset.primjer!, naj = Math.max(...n.split(/\s+/).map((r) => r.length));
      m.style.setProperty("--m", String(Math.min(1, 7.5 / naj, n.length > 16 ? 0.82 : 1)));
      $$("[data-ime]", m).forEach((e) => { e.textContent = n; });
      if (!m.hidden) { natpis.textContent = n; stane(); }
    });
  };
  d.fonts?.ready.then(stane); d.fonts?.addEventListener("loadingdone", stane, o);
  proba.addEventListener("input", osvjezi, o); osvjezi();
  unos.addEventListener("keydown", (e) => {
    if (e.key !== "Enter") return;
    unos.blur(); if (innerWidth < 1000) $("[data-proba-glavni]", proba)!.scrollIntoView({ block: "center", behavior: mirno ? "auto" : "smooth" });
  }, o);
  $("[data-proba-hocu]", proba)!.addEventListener("click", () => {
    const v = tema().parentElement!.textContent!.trim(); fir.value = unos.value.trim() ? `${unos.value.trim()}, ${v.toLowerCase()}` : v;
  }, o);

  /* cijene */
  const rasti = maketa($("[data-cijene]")!, put, mirno, kap.signal);
  const cij = $("[data-cijene]")!, km = cij.dataset.valuta === "KM";
  const nov = (n: number) => (km ? `${n.toLocaleString("de-DE")} KM` : `€${n.toLocaleString("en-GB")}`);
  const izn = $("[data-u-iznos]", cij)!;
  let sad = 0, ranim = 0;
  const racunaj = () => {
    const p = $<HTMLInputElement>("input[name=paket]:checked", cij)!;
    let zb = +p.dataset.iznos!, mj = 0;
    $$<HTMLInputElement>(".dodatak input:checked", cij).forEach((i) => { if (i.dataset.mjesecno) mj += +i.dataset.iznos!; else zb += +i.dataset.iznos!; });
    $("[data-u-paket]", cij)!.textContent = p.dataset.ime!; $("[data-u-rok]", cij)!.textContent = p.dataset.rok!;
    const m = $("[data-u-mj]", cij)!; m.hidden = !mj; m.textContent = mj ? `+ ${nov(mj)} ${$(".dodatak small", cij)!.textContent!.trim().split(",")[0]}` : "";
    cij.dataset.paket = p.value; rasti(p.value); $$<HTMLInputElement>(".dodatak input", cij).forEach((i) => cij.classList.toggle(`d-${i.value}`, i.checked));
    cancelAnimationFrame(ranim);
    if (!sad || mirno) { sad = zb; izn.textContent = nov(zb); return; }
    const od = sad, t0 = performance.now();
    const f = (t: number) => { const u = Math.min(1, (t - t0) / 420), e = 1 - Math.pow(1 - u, 3); sad = Math.round(od + (zb - od) * e); izn.textContent = nov(sad); if (u < 1) ranim = requestAnimationFrame(f); };
    ranim = requestAnimationFrame(f);
  };
  cij.addEventListener("change", racunaj, o); racunaj();
  $("[data-cijene-posalji]", cij)!.addEventListener("click", () => {
    const p = $<HTMLInputElement>("input[name=paket]:checked", cij)!;
    const dod = $$<HTMLInputElement>(".dodatak input:checked", cij).map((i) => i.dataset.ime);
    por.value = por.value.split("\n").filter((r) => !/^(Start|Business|Webshop|Online shop)( \+|$)/.test(r)).join("\n").trim();
    dopisi([p.dataset.ime, ...dod].join(" + "));
  }, o);

  /* forma */
  const forma = $<HTMLFormElement>("[data-forma]")!;
  forma.addEventListener("submit", async (e) => {
    e.preventDefault();
    const b = $("[data-posalji]", forma)!, tek = b.textContent, gr = $("[data-greska]", forma)!;
    const p = new FormData(forma);
    gr.hidden = true; b.textContent = forma.dataset.salje!;
    ($("button", forma) as HTMLButtonElement).disabled = true;
    try {
      if (pregled) throw 0;
      p.append("access_key", forma.dataset.kljuc!); p.append("subject", "Novi upit sa racan.cc"); p.append("from_name", "racan.cc"); p.append("jezik", d.documentElement.lang);
      const r = await fetch("https://api.web3forms.com/submit", { method: "POST", body: p });
      if (!(await r.json()).success) throw 0;
      forma.hidden = true; const h = $("[data-hvala]")!; h.hidden = false; h.focus(); naUpit?.();
    } catch {
      const t = ["ime", "firma", "poruka", "kontakt"].map((k) => p.get(k)).filter(Boolean).join("\n");
      $<HTMLAnchorElement>("a", gr)!.href = `https://wa.me/${forma.dataset.wa}?text=${encodeURIComponent(t)}`;
      if (pregled) gr.textContent = d.documentElement.lang === "en" ? "This is a preview, so nothing was sent. On racan.cc the message goes through." : "Ovo je pregled, pa upit nije poslan. Na racan.cc poruka stiže na mail.";
      gr.hidden = false;
    }
    b.textContent = tek; ($("button", forma) as HTMLButtonElement).disabled = false;
  }, o);

  /* promjena jezika: zavjesa u obliku slova Λ */
  $$<HTMLAnchorElement>("[data-jezik]").forEach((a) => a.addEventListener("click", (e) => {
    if (mirno || e.metaKey || e.ctrlKey || pregled) return;
    e.preventDefault(); $("[data-zavjesa]")!.classList.add("ide");
    setTimeout(() => { location.href = a.href; }, 520);
  }, o));
  addEventListener("pageshow", () => $("[data-zavjesa]")?.classList.remove("ide"), o);

  return () => { kap.abort(); H?.kraj(); d.documentElement.classList.remove("k"); };
}
