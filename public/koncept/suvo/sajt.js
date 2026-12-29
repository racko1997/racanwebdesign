(() => {
  "use strict";
  const S = window.SUVO, $ = id => document.getElementById(id), svi = (s, k = document) => [...k.querySelectorAll(s)];
  const st = { jez: "sr", kvar: "dimnjak", d: 11, s: 9, n: 35, pokrov: "crijep" }, T = () => S[st.jez];
  const mirno = matchMedia("(prefers-reduced-motion:reduce)"), uspravno = matchMedia("(max-aspect-ratio:1/1)"), usko = matchMedia("(max-width:900px)");
  const el = (n, a = {}, ...dj) => {
    const e = document.createElement(n);
    for (const [k, v] of Object.entries(a)) k.startsWith("on") ? e.addEventListener(k.slice(2), v) : v != null && e.setAttribute(k, v);
    e.append(...dj.flat().filter(x => x != null)); return e;
  };
  const novac = n => String(Math.round(n)).replace(/\B(?=(\d{3})+$)/g, st.jez === "en" ? "," : ".");
  const steg = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), glatko = x => { x = steg(x); return x * x * (3 - 2 * x); };
  try {
    const j = (location.hash.match(/^#jezik=(\w\w)/) || [])[1] || localStorage.getItem("suvo-jezik") || (navigator.language || "").slice(0, 2);
    if (j === "en") st.jez = "en";
  } catch (e) { }

  /* --- slanje: Viber prima tekst preko međuspremnika, slike dodaje čovjek --- */
  let gasi;
  async function viber(poruka) {
    const j = $("javi");
    try { await navigator.clipboard.writeText(poruka); j.textContent = T().kopirano; } catch (e) { j.textContent = T().nije; }
    clearTimeout(gasi); gasi = setTimeout(() => { j.textContent = ""; }, 7000);
    location.href = `viber://chat?number=${encodeURIComponent(S.kontakt.telefon)}&draft=${encodeURIComponent(poruka)}`;
  }

  /* --- kvarovi --- */
  function crtajKvarove() {
    const t = T();
    $("ploce").replaceChildren(...S.redKvarova.map(k => {
      const m = t.kvarovi[k];
      return el("article", { class: "ploca", "data-k": k }, el("img", { src: `slike/kvar-${k}.webp`, alt: m.alt, loading: "lazy" }),
        el("h3", {}, el("button", { type: "button", "aria-controls": "n-" + k, onclick: () => otvori(k, true) }, m.ime)),
        el("div", { class: "nalaz", id: "n-" + k }, el("h4", { tabindex: "-1" }, m.naslov), el("p", {}, m.opis), el("p", {}, el("b", {}, t.dotad), m.dotad),
          el("div", { class: "cijena" }, el("p", {}, m.posao, el("strong", {}, m.cijena)), el("button", { class: "glavno", type: "button", onclick: () => viber(`${m.poruka} ${t.mjesto}`) }, t.posalji))));
    }));
    otvori(st.kvar); mjeriPloce();
  }
  function otvori(k, dodir) {
    st.kvar = k;
    for (const p of svi(".ploca")) { const da = p.dataset.k === k; p.toggleAttribute("data-on", da); p.querySelector("h3 button").setAttribute("aria-expanded", String(da)); }
    if (!dodir) return;
    const p = document.querySelector(`.ploca[data-k=${k}]`); p.querySelector("h4").focus({ preventScroll: true });
    if (usko.matches) { const y = p.getBoundingClientRect().top; if (y < 70 || y > innerHeight * .5) klizi(scrollY + y - 76); }
  }
  /* slika otvorene ploče ima stalnu širinu, pa se ne rasteže dok se ploča širi */
  function mjeriPloce() { const W = $("ploce").clientWidth - 12; $("ploce").style.setProperty("--puna", Math.ceil(W * 4.6 / 7.6) + "px"); }

  /* --- slojevi --- */
  function crtajSlojeve() {
    const t = T();
    if (!$("sprat").children.length) $("sprat").append(...[...S.redSlojeva].reverse().map(s => el("img", { src: `slike/sloj-${s}.webp`, alt: "", "data-s": s, loading: "lazy" })));
    $("imena").replaceChildren(...S.redSlojeva.map(s => el("li", { "data-s": s }, el("b", {}, t.slojevi[s][0]), el("span", {}, el("i", {}, t.slojevi[s][1])))));
  }

  /* --- kvadratura: dvije vode, streha pola metra --- */
  const racunaj = () => { const o = .5, m = 2 * (st.d + 2 * o) * ((st.s / 2 + o) / Math.cos(st.n * Math.PI / 180)), [a, b] = S.pokrovi[st.pokrov], z = x => Math.round(x / 100) * 100; return { m: Math.round(m), a: z(m * a), b: z(m * b), oluk: Math.round(2 * (st.d + 2 * o)) }; };
  function crtajMjere() {
    const t = T(), klizac = (id, ime, min, max, jed) => {
      const o = el("output", { for: "u-" + id }, st[id] + jed), boji = e => e.style.setProperty("--v", 100 * (st[id] - min) / (max - min) + "%");
      const u = el("input", { type: "range", id: "u-" + id, min, max, step: 1, value: st[id], oninput: e => { st[id] = +e.target.value; o.textContent = st[id] + jed; boji(e.target); crtajIshod(); } });
      boji(u); return el("div", {}, el("label", { for: "u-" + id }, ime, o), u);
    };
    $("mjere").replaceChildren(klizac("d", t.duzina, 5, 25, " m"), klizac("s", t.sirina, 4, 16, " m"), klizac("n", t.nagib, 15, 50, "°"),
      el("fieldset", {}, el("legend", {}, t.pokrov), el("div", { class: "par" }, ["crijep", "lim"].map(k => { const i = el("input", { type: "radio", name: "pokrov", value: k, onchange: () => { st.pokrov = k; crtajIshod(); } }); i.checked = st.pokrov === k; return el("label", {}, i, el("span", {}, t[k])); }))));
  }
  function crtajIshod() {
    const r = racunaj(), [c, n] = T().ishod(novac(r.a), novac(r.b), r.oluk);
    $("m2").textContent = r.m + "\u202Fm²"; $("iznos").textContent = c; $("napomena").textContent = n; $("p-lim").style.opacity = st.pokrov === "lim" ? 1 : 0;
  }

  /* --- jezik --- */
  function crtaj() {
    const t = T(); document.documentElement.lang = st.jez === "en" ? "en" : "sr-Latn"; document.querySelector("meta[name=description]").content = t.opis;
    svi("[data-t]").forEach(e => { e.textContent = t[e.dataset.t]; });
    svi("[data-jezik]").forEach(b => b.setAttribute("aria-pressed", String(b.dataset.jezik === st.jez)));
    $("nav").replaceChildren(...Object.entries(t.nav).map(([k, v]) => el("a", { href: "#" + k }, v)));
    $("izjava").replaceChildren(...t.izjava.split(" ").flatMap(r => [el("span", {}, r), " "]));
    $("cjenovnik").replaceChildren(...t.cjenovnik.map(([a, b]) => el("div", {}, el("dt", {}, a), el("dd", {}, b))));
    $("koraci").replaceChildren(...t.koraci.map(([a, b]) => el("li", {}, el("b", {}, a), el("span", {}, b))));
    $("wa").href = `https://wa.me/${S.kontakt.telefon.slice(1)}?text=${encodeURIComponent(t.porukaOpsta + " " + t.mjesto)}`; $("mejl").href = `mailto:${S.kontakt.email}?subject=${encodeURIComponent(t.porukaOpsta)}`;
    $("granica").setAttribute("aria-label", t.klizac);
    crtajKvarove(); crtajSlojeve(); crtajMjere(); crtajIshod(); zakazi();
  }
  svi("[data-jezik]").forEach(b => b.addEventListener("click", () => { st.jez = b.dataset.jezik; try { localStorage.setItem("suvo-jezik", st.jez); } catch (e) { } crtaj(); }));
  svi("[data-viber]").forEach(b => b.addEventListener("click", () => viber(`${T().porukaOpsta} ${T().mjesto}`)));
  $("viberMjere").addEventListener("click", () => viber(T().porukaMjere(st.d, st.s, st.n, T()[st.pokrov].toLowerCase(), racunaj().m)));

  /* --- kiša: jaka na početku, prestane dok se nebo razvedri --- */
  const pl = $("kisa"), c = pl.getContext("2d"); let kapi = [], W = 0, H = 0, raf = 0, prije = 0, jaka = 1, vidiVrh = true;
  function mjeriKisu() {
    const g = Math.min(devicePixelRatio || 1, 2); W = pl.clientWidth; H = pl.clientHeight; pl.width = W * g; pl.height = H * g; c.setTransform(g, 0, 0, g, 0, 0);
    kapi = Array.from({ length: Math.min(520, Math.round(W * H / 1900)) }, () => ({ x: Math.random() * 1.2 * W, y: Math.random() * H, z: .3 + .7 * Math.random() ** 1.6 }));
  }
  function pada(t) {
    raf = 0; const dt = Math.min(.05, (t - prije) / 1000 || .016); prije = t; c.clearRect(0, 0, W, H); c.lineCap = "round";
    if (!vidiVrh || jaka < .02) return;
    const n = kapi.length * jaka;
    for (const nivo of [.5, .75, 1]) {
      c.beginPath(); c.strokeStyle = `rgba(214,230,240,${(.08 + nivo * .2) * Math.min(1, jaka * 1.6)})`; c.lineWidth = .4 + nivo * .9;
      for (let i = 0; i < n; i++) {
        const k = kapi[i]; if (k.z > nivo || k.z <= nivo - .25) continue;
        k.y += H * (1.2 + k.z * 1.5) * dt; k.x -= H * .26 * k.z * dt; if (k.y > H + 40) { k.y = -40; k.x = Math.random() * 1.2 * W; }
        const l = 16 + 46 * k.z; c.moveTo(k.x, k.y); c.lineTo(k.x + l * .15, k.y - l);
      }
      c.stroke();
    }
    if (!mirno.matches) raf = requestAnimationFrame(pada);   // bez pokreta ostaje jedan mirni kadar kiše
  }
  const kreni = () => { if (!raf && vidiVrh && jaka > .02 && !document.hidden) raf = requestAnimationFrame(pada); };
  document.addEventListener("visibilitychange", kreni);

  /* --- sve što prati skrol --- */
  const vrh = $("vrh"), izj = $("izjava"), slo = $("slojevi"), dva = $("dva"), tr = document.querySelector(".traka"), nebo = svi(".vrh .nebo"), krov = svi(".vrh .krov"), ime = document.querySelector(".vrh .ime");
  let ceka = 0, zadnji = 0, rucno = false;
  const zakazi = () => { if (!ceka) ceka = requestAnimationFrame(prati); };
  function prati() {
    ceka = 0; const y = scrollY, h = innerHeight, m = mirno.matches;
    // traka
    const r0 = vrh.getBoundingClientRect(), pun = r0.bottom < 70; tr.toggleAttribute("data-pun", pun);
    if (Math.abs(y - zadnji) > 6) { tr.toggleAttribute("data-krije", y > zadnji && y > h * .4); zadnji = y; }
    // vrh
    vidiVrh = r0.bottom > 0; const p = m ? 0 : steg(-r0.top / Math.max(1, r0.height - h));
    if (vidiVrh) {
      const v = glatko((p - .12) / .7); jaka = 1 - glatko((p - .05) / .55); nebo[1].style.opacity = krov[1].style.opacity = v;
      nebo.forEach(e => { e.style.transform = `scale(${1 + .05 * p})`; }); krov.forEach(e => { e.style.transform = `translateY(${-1.5 * p}%) scale(${1 + .07 * p})`; });
      ime.style.transform = `translate(-50%,${-(uspravno.matches ? 5 : 17) * glatko(p / .9)}%)`; kreni();
    }
    // izjava, riječ po riječ
    const ri = izj.getBoundingClientRect();
    if (ri.top < h * 1.1 && ri.bottom > -h * .2) { const q = m ? 1 : steg((h * .82 - ri.top) / (ri.height + h * .28)), L = izj.children; for (let i = 0; i < L.length; i++) L[i].style.setProperty("--p", Math.round(100 * steg(q * (L.length + 6) - i, 0, 6) / 6)); }
    // slojevi
    const rs = slo.getBoundingClientRect();
    if (rs.top < h && rs.bottom > 0) {
      const uz = usko.matches, q = steg(-rs.top / Math.max(1, rs.height - h)), e = m ? 1 : glatko((q - .01) / .2), N = S.redSlojeva.length, w = $("sprat").clientWidth;
      const kor = Math.min(w * .155, (h * (uz ? .6 : .86) - w * .55) / (N - 1)), i0 = m ? 0 : q < .17 ? -1 : Math.min(N - 1, Math.floor((q - .17) / .8 * N));
      S.redSlojeva.forEach((s, i) => { const o = $("sprat").querySelector(`[data-s=${s}]`); o.style.transform = `translateY(${(i - (N - 1) / 2) * kor * e}px)`; o.style.translate = i === i0 ? w * (uz ? .03 : .07) + "px" : "0px"; $("imena").children[i].toggleAttribute("data-on", m && !uz || i === i0); });
    }
    // granica se sama pomjeri dok je čovjek ne uhvati
    if (!rucno) { const rd = dva.getBoundingClientRect(); if (rd.top < h && rd.bottom > 0) { const x = m ? 50 : 88 - 50 * glatko((h * .8 - rd.top) / (h * .9)); $("granica").value = x; dva.style.setProperty("--x", x + "%"); } }
  }
  $("granica").addEventListener("input", e => { rucno = true; dva.style.setProperty("--x", e.target.value + "%"); });
  addEventListener("scroll", zakazi, { passive: true });
  mirno.addEventListener("change", zakazi);
  new ResizeObserver(() => { mjeriKisu(); mjeriPloce(); zakazi(); kreni(); }).observe($("kisa"));

  /* --- glatko skrolovanje mišem; prst ostaje kakav jeste --- */
  let len = null;
  if (window.Lenis && !mirno.matches && matchMedia("(pointer:fine)").matches) { len = new Lenis({ lerp: .11 }); const f = t => { len.raf(t); requestAnimationFrame(f); }; requestAnimationFrame(f); }
  function klizi(y) { if (len) len.scrollTo(y); else scrollTo({ top: y, behavior: mirno.matches ? "auto" : "smooth" }); }
  document.addEventListener("click", e => {
    const a = e.target.closest('a[href^="#"]'); if (!a) return; const c_ = $(a.getAttribute("href").slice(1)); if (!c_) return;
    e.preventDefault(); klizi(c_.getBoundingClientRect().top + scrollY); c_.setAttribute("tabindex", "-1"); c_.focus({ preventScroll: true });
  });
  crtaj();
})();
