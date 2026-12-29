(() => {
  "use strict";
  const S = window.SUVO, M = window.MJESTA, $ = id => document.getElementById(id), T = () => S[st.jez];
  const st = { jez: "sr", mrlja: null, d: 11, s: 9, n: 35, pokrov: "crijep" };
  const mirno = matchMedia("(prefers-reduced-motion:reduce)"), siroko = matchMedia("(min-width:900px) and (min-aspect-ratio:27/20)");
  const el = (n, a = {}, ...dj) => {
    const e = document.createElement(n);
    for (const [k, v] of Object.entries(a)) k.startsWith("on") ? e.addEventListener(k.slice(2), v) : v != null && e.setAttribute(k, v);
    e.append(...dj.flat().filter(x => x != null)); return e;
  };
  const NS = "http://www.w3.org/2000/svg", sv = (n, a) => { const e = document.createElementNS(NS, n); for (const k in a) e.setAttribute(k, a[k]); return e; };
  const novac = n => String(Math.round(n)).replace(/\B(?=(\d{3})+$)/g, st.jez === "en" ? "," : ".");
  try {
    const j = (location.hash.match(/^#jezik=(\w\w)/) || [])[1] || localStorage.getItem("suvo-jezik") || (navigator.language || "").slice(0, 2);
    if (j === "en") st.jez = "en";
  } catch (e) { }

  /* --- slanje: Viber prima tekst preko međuspremnika, slike dodaje čovjek --- */
  let gasi;
  async function viber(poruka) {
    const br = encodeURIComponent(S.kontakt.telefon), j = $("javi");
    try { await navigator.clipboard.writeText(poruka); j.textContent = T().kopirano; } catch (e) { j.textContent = T().nije; }
    clearTimeout(gasi); gasi = setTimeout(() => { j.textContent = ""; }, 7000);
    location.href = `viber://chat?number=${br}&draft=${encodeURIComponent(poruka)}`;
  }
  const wa = p => `https://wa.me/${S.kontakt.telefon.slice(1)}?text=${encodeURIComponent(p)}`;
  const dugmad = (natpis, poruka) => [el("button", { class: "glavno", type: "button", onclick: () => viber(poruka()) }, natpis), el("a", { href: wa(poruka()), target: "_blank", rel: "noopener", onclick: e => { e.currentTarget.href = wa(poruka()); } }, T().whatsapp)];

  /* --- mrlje i put vode --- */
  const mjesta = () => M[siroko.matches ? "siroko" : "telefon"];
  function izaberi(k, fokus) {
    st.mrlja = k; crtajVodu(); crtajIzbor();
    if (fokus) (k ? $("izbor").querySelector("h2") : $("izbor").querySelector("li button")).focus({ preventScroll: true });
    if (k && !siroko.matches) {
      const r = $("izbor").getBoundingClientRect(), fali = Math.min(r.top + Math.min(r.height, innerHeight * .5) - innerHeight, r.top - innerHeight * .4, $("scena").querySelector(".oznaka").getBoundingClientRect().top - 14);
      if (fali > 0) scrollBy({ top: fali, behavior: mirno.matches ? "auto" : "smooth" });
    }
  }
  function crtajTacke() {
    const m = mjesta();
    $("tacke").replaceChildren(...S.redMrlja.map(k => el("button", { class: "tacka", type: "button", "data-k": k, "aria-label": T().mrlje[k].ime, "aria-pressed": String(st.mrlja === k), style: `left:${m.mjesta[k].t[0]}%;top:${m.mjesta[k].t[1]}%`, onclick: () => izaberi(k) }, el("i"))));
  }
  /* glatka linija kroz tačke */
  const linija = p => p.slice(1).reduce((d, b, i) => {
    const a = p[i], z = p[i - 1] || a, c = p[i + 2] || b, q = .16;
    return d + `C${a[0] + (b[0] - z[0]) * q} ${a[1] + (b[1] - z[1]) * q} ${b[0] - (c[0] - a[0]) * q} ${b[1] - (c[1] - a[1]) * q} ${b[0]} ${b[1]}`;
  }, `M${p[0][0]} ${p[0][1]}`);
  function crtajVodu() {
    const v = $("voda"), sc = $("scena"); v.replaceChildren(); sc.querySelectorAll(".oznaka").forEach(o => o.remove());
    document.querySelectorAll(".tacka").forEach(b => b.setAttribute("aria-pressed", String(b.dataset.k === st.mrlja)));
    $("vrh").classList.toggle("ima", !!st.mrlja); if (!st.mrlja) return;
    const W = sc.clientWidth, H = sc.clientHeight, p = mjesta().mjesta[st.mrlja].p, d = linija(p.map(([x, y]) => [x * W / 100, y * H / 100]));
    v.setAttribute("viewBox", `0 0 ${W} ${H}`);
    v.append(sv("path", { d, class: "sjena", pathLength: 1 }), sv("path", { d, class: "tok", pathLength: 1 }));
    sc.append(el("span", { class: "oznaka", style: `left:${p[0][0]}%;top:${p[0][1]}%` }, T().ulaz));
  }
  function crtajIzbor() {
    const t = T(), k = st.mrlja, z = $("izbor");
    if (!k) { z.replaceChildren(el("p", { class: "dodirni" }, t.dodirni), el("ul", {}, S.redMrlja.map(m => el("li", {}, el("button", { type: "button", onclick: () => izaberi(m, true) }, t.mrlje[m].ime))))); return; }
    const m = t.mrlje[k], poruka = () => `${m.poruka} ${t.mjesto}`;
    z.replaceChildren(el("div", { class: "nalaz" }, el("p", { class: "gdje" }, m.ime), el("h2", { tabindex: "-1", style: "outline:0" }, m.naslov), el("p", {}, m.opis),
      el("dl", {}, el("dt", {}, t.dotad), el("dd", {}, m.dotad), el("dt", {}, t.posao), el("dd", {}, m.posao)),
      el("div", { class: "slanje" }, el("button", { class: "glavno", type: "button", onclick: () => viber(poruka()) }, t.viber), el("button", { type: "button", onclick: () => izaberi(null, true) }, t.druge))));
  }

  /* --- kiša: pada svuda osim u sobama, a u kantu kaplje --- */
  const pl = $("kisa"), c = pl.getContext("2d"); let kapi = [], W = 0, H = 0, raf = 0, vidi = true, prije = 0;
  function mjeriKisu() {
    const g = Math.min(devicePixelRatio || 1, 2); W = pl.clientWidth; H = pl.clientHeight; pl.width = W * g; pl.height = H * g; c.setTransform(g, 0, 0, g, 0, 0);
    kapi = Array.from({ length: Math.min(420, Math.round(W * H / 2600)) }, () => ({ x: Math.random() * 1.15 * W, y: Math.random() * H, z: .35 + Math.random() * .65 }));
  }
  function kisa(t) {
    raf = 0; const dt = Math.min(.05, (t - prije) / 1000 || .016); prije = t; c.clearRect(0, 0, W, H);
    const m = mjesta(); c.save(); c.beginPath(); c.rect(0, 0, W, H); m.unutra.forEach(([x, y], i) => c[i ? "lineTo" : "moveTo"](x * W / 100, y * H / 100)); c.closePath(); c.clip("evenodd");
    c.lineCap = "round";
    for (const nivo of [.5, .75, 1]) {
      c.beginPath(); c.strokeStyle = `rgba(196,224,240,${.1 + nivo * .24})`; c.lineWidth = .5 + nivo;
      for (const k of kapi) if (k.z <= nivo && k.z > nivo - .26) {
        k.y += H * (1.1 + k.z * 1.1) * dt; k.x -= H * .2 * k.z * dt; if (k.y > H) { k.y = -30; k.x = Math.random() * 1.15 * W; }
        const l = 13 + 22 * k.z; c.moveTo(k.x, k.y); c.lineTo(k.x + l * .13, k.y - l);
      }
      c.stroke();
    }
    c.restore();
    const [a, b] = m.kap.map(([x, y]) => [x * W / 100, y * H / 100]), f = (t / 1500) % 1, r = Math.max(2, W / 520);
    if (f < .55) { const p = (f / .55) ** 2; c.fillStyle = "#d5f1ff"; c.beginPath(); c.ellipse(a[0] + (b[0] - a[0]) * p, a[1] + (b[1] - a[1]) * p, r, r * 1.7, 0, 0, 7); c.fill(); }
    else { const p = (f - .55) / .45; c.strokeStyle = `rgba(213,241,255,${1 - p})`; c.lineWidth = 1.5; c.beginPath(); c.ellipse(b[0], b[1], r * (1 + p * 5), r * (.4 + p * 1.7), 0, 0, 7); c.stroke(); }
    kreni();
  }
  function kreni() { if (!raf && vidi && !mirno.matches && !document.hidden) raf = requestAnimationFrame(kisa); }
  new IntersectionObserver(u => { vidi = u[0].isIntersecting; if (vidi) kreni(); else { cancelAnimationFrame(raf); raf = 0; } }).observe($("scena"));
  document.addEventListener("visibilitychange", kreni);
  const novaMjera = new ResizeObserver(() => { mjeriKisu(); crtajTacke(); crtajVodu(); kreni(); }); novaMjera.observe($("scena"));

  /* --- kvadratura krova --- */
  const racun = () => { const o = .5, kosina = (st.s / 2 + o) / Math.cos(st.n * Math.PI / 180), m = 2 * (st.d + 2 * o) * kosina, [a, b] = S.pokrovi[st.pokrov], z = x => Math.round(x / 100) * 100; return { m: Math.round(m), a: z(m * a), b: z(m * b), oluk: Math.round(2 * (st.d + 2 * o)) }; };
  const porukaMjere = () => T().porukaMjere(st.d, st.s, st.n, T()[st.pokrov].toLowerCase(), racun().m);
  function crtajMjere() {
    const t = T(), klizac = (id, ime, min, max, jed) => { const o = el("output", { for: id }, st[id] + jed); return el("div", { class: "red" }, el("label", { for: id }, ime, o), el("input", { type: "range", id, min, max, step: 1, value: st[id], oninput: e => { st[id] = +e.target.value; o.textContent = st[id] + jed; crtajIshod(); } })); };
    $("mjere").replaceChildren(klizac("d", t.duzina, 5, 25, " m"), klizac("s", t.sirina, 4, 16, " m"), klizac("n", t.nagib, 15, 50, "°"),
      el("fieldset", { class: "red" }, el("legend", {}, t.pokrov), el("div", { class: "par" }, ["crijep", "lim"].map(k => { const i = el("input", { type: "radio", name: "pokrov", value: k, onchange: () => { st.pokrov = k; crtajIshod(); } }); i.checked = st.pokrov === k; return el("label", {}, i, el("span", {}, t[k])); }))));
  }
  function crtajIshod() {
    const t = T(), r = racun(), [v, cij, nap] = t.ishod(novac(r.m), novac(r.a), novac(r.b), r.oluk);
    $("ishod").replaceChildren(el("strong", {}, v), el("p", {}, cij), el("p", {}, nap));
    // kosi pogled na kuću u stvarnom odnosu mjera
    const o = .5, hz = 2.6, w = st.s / 2, tg = Math.tan(st.n * Math.PI / 180), vrh = hz + w * tg, str = hz - o * tg, L = st.d;
    const iz = (x, y, z) => [x * .94 + y * .5, -z + x * .2 - y * .34], sve = [[-w - o, -o, str], [w + o, -o, str], [w + o, L + o, str], [-w - o, L + o, str], [0, L + o, vrh], [0, -o, vrh], [-w, 0, 0], [w, 0, 0], [w, L, 0]].map(p => iz(...p));
    const xs = sve.map(p => p[0]), ys = sve.map(p => p[1]), x0 = Math.min(...xs), x1 = Math.max(...xs), y0 = Math.min(...ys), y1 = Math.max(...ys), k = Math.min(600 / (x1 - x0), 370 / (y1 - y0), 30), dx = 320 - k * (x0 + x1) / 2, dy = 392 - k * y1;
    const P = (...p) => { const q = iz(...p); return `${(q[0] * k + dx).toFixed(1)} ${(q[1] * k + dy).toFixed(1)}`; }, lik = (f, ...p) => sv("path", { d: `M${p.map(q => P(...q)).join("L")}Z`, fill: f }), crta = (a, b, b_, d) => sv("path", { d: `M${P(...a)}L${P(...b)}`, stroke: b_, "stroke-width": d, "stroke-linecap": "round" });
    const c1 = st.pokrov === "crijep" ? ["#c4533a", "#8f321d", "#a63d25"] : ["#8a99a3", "#56656f", "#6d7c86"], z = $("crtez"), linije = [];
    const n = st.pokrov === "crijep" ? Math.round(w * 2.4) : Math.round((L + 1) / .8);
    for (let i = 1; i < n; i++) { const q = i / n; linije.push(st.pokrov === "crijep" ? crta([(w + o) * q, -o, vrh - (vrh - str) * q], [(w + o) * q, L + o, vrh - (vrh - str) * q], c1[2], 2) : crta([0, -o + (L + 1) * q, vrh], [w + o, -o + (L + 1) * q, str], c1[2], 2)); }
    z.replaceChildren(lik("#dbe2e6", [w, 0, 0], [w, L, 0], [w, L, hz], [w, 0, hz]), lik("#fff", [-w, 0, 0], [w, 0, 0], [w, 0, hz], [0, 0, vrh - .02], [-w, 0, hz]), lik("#14222c", [-w * .35, 0, 0], [w * .05, 0, 0], [w * .05, 0, 2], [-w * .35, 0, 2]),
      lik(c1[1], [-w - o, -o, str], [0, -o, vrh], [0, L + o, vrh], [-w - o, L + o, str]), lik("#fff", [-w, 0, 0], [w, 0, 0], [w, 0, hz], [0, 0, vrh - .25], [-w, 0, hz]), ...[-.55, .2].map(q => lik("#1a57c2", [w * q, 0, .9], [w * (q + .35), 0, .9], [w * (q + .35), 0, 2.1], [w * q, 0, 2.1])),
      lik(c1[0], [0, -o, vrh], [w + o, -o, str], [w + o, L + o, str], [0, L + o, vrh]), ...linije, crta([-w - o, -o, str], [0, -o, vrh], "#14222c", 5), crta([0, -o, vrh], [w + o, -o, str], "#14222c", 5));
    z.setAttribute("aria-label", t.crtez);
  }

  /* --- ostalo --- */
  function stalno() {
    const t = T(), k = S.kontakt; document.documentElement.lang = st.jez === "en" ? "en" : "sr-Latn";
    document.querySelectorAll("[data-t]").forEach(e => { e.textContent = t[e.dataset.t]; });
    $("naslov").textContent = t.naslov; $("kuca").alt = t.alt; $("primjer").textContent = t.primjer;
    $("jezici").replaceChildren(...S.jezici.map(j => el("button", { type: "button", lang: j, "aria-pressed": String(j === st.jez), onclick: () => { st.jez = j; try { localStorage.setItem("suvo-jezik", j); } catch (e) { } sve(); } }, j.toUpperCase())));
    $("lista").replaceChildren(...t.slojevi.map(([a, b]) => el("li", {}, el("b", {}, a), b)));
    $("koraci").replaceChildren(...t.koraci.map(([a, b]) => el("li", {}, el("h3", {}, a), el("p", {}, b))));
    $("cjenovnik").replaceChildren(...t.cjenovnik.map(([a, b]) => el("div", {}, el("dt", {}, a), el("dd", {}, b))));
    const b = $("broj"); b.textContent = k.ispis; b.href = "tel:" + k.telefon;
    const opsta = () => `${t.porukaOpsta} ${t.mjesto}`;
    $("kraj-slanje").replaceChildren(...dugmad(t.viberOpsti, opsta), el("a", { href: `mailto:${k.email}` }, k.email));
    $("racun-slanje").replaceChildren(...dugmad(t.viberMjere, porukaMjere));
    $("traka-tel").textContent = `${t.zovi} ${k.ispis}`; $("traka-tel").href = "tel:" + k.telefon; $("traka-viber").textContent = "Viber"; $("traka-viber").onclick = () => viber(opsta());
    $("potpis").replaceChildren(t.primjer + " " + t.izradio + " ", el("a", { href: S.izrada.link, target: "_top" }, S.izrada.naziv));
  }
  function sve() { stalno(); crtajTacke(); crtajVodu(); crtajIzbor(); crtajMjere(); crtajIshod(); }
  $("pinovi").replaceChildren(...M.pin.map(([x, y], i) => el("span", { class: "pin", style: `left:${x}%;top:${y}%` }, String(i + 1))));
  const uz = { h: true, k: false }, tr = new IntersectionObserver(u => { u.forEach(x => { uz[x.target.id === "vrh" ? "h" : "k"] = x.isIntersecting; }); $("traka").classList.toggle("vidi", !uz.h && !uz.k); });
  tr.observe($("vrh")); tr.observe($("kontakt"));
  sve();
})();
