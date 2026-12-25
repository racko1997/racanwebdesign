(function () {
  const S = window.SAJT, K = window.Kalendar, $ = id => document.getElementById(id);
  const el = (tag, o = {}, ...djeca) => { const e = document.createElement(tag); for (const [k, v] of Object.entries(o)) { if (v == null || v === false) continue; if (k === "class") e.className = v; else if (k.startsWith("on")) e.addEventListener(k.slice(2), v); else e.setAttribute(k, v === true ? "" : v); } e.append(...djeca.flat().filter(d => d != null && d !== false)); return e; };
  const mn = (n, a, b, c) => { const j = n % 10, s = n % 100; return j === 1 && s !== 11 ? a : j >= 2 && j <= 4 && !(s >= 12 && s <= 14) ? b : c; };

  const T = {
    sr: {
      kuce: "Kuće", plan: "Plan imanja", termini: "Slobodni termini", kontakt: "Kontakt", provjeri: "Provjeri termin", prviVikend: "Prvi slobodan vikend", izaberi: "Uzmi ovaj termin",
      kadDolazite: "Kad dolazite?", slobodno: "slobodno", zauzeto: "zauzeto", smjena: "slobodno od podne ili do podne", dobroZnati: "Dobro je znati", javiteSe: "Zovite ili pišite domaćinu",
      sveKuce: n => n === 2 ? "Obje kuće" : n === 3 ? "Sve tri" : "Sve kuće", vidiTermine: "Pogledaj slobodne termine", gostiju: "Gostiju", soba: "Spavaćih soba", doVode: "Do vode", odCijene: "Noćenje od", najmanje: "Najmanji boravak", odVodeDoSume: "Od vode do šume", mapa: "Otvori na mapi",
      koraka: n => n ? `${n} ${mn(n, "korak", "koraka", "koraka")}` : "iznad vode", noci: n => `${n} ${mn(n, "noć", "noći", "noći")}`, gosti: n => `${n} ${mn(n, "gost", "gosta", "gostiju")}`, doGostiju: n => `do ${n} ${mn(n, "gosta", "gosta", "gostiju")}`,
      izDolazak: "Izaberite dan dolaska u kalendaru.", izOdlazak: d => `Dolazak ${d}. Sad izaberite dan odlaska.`, brGostiju: "Broj gostiju", nocenja: (n, c) => `${n} × ${c} KM`, ciscenje: "Završno čišćenje", ukupno: "Ukupno",
      kratko: n => `U tom periodu najmanji boravak je ${n}. Izaberite kasniji odlazak.`, zauz: "Između ta dva datuma neko je već rezervisao. Izaberite kraći boravak ili druge datume.",
      porukaNaslov: "Poruka za domaćina, možete je promijeniti", poruka: p => `Dobar dan, zanima me ${p.sve ? "smještaj " + (p.broj === 2 ? "u obje kuće" : p.broj === 3 ? "u sve tri kuće" : "u svim kućama") : "kuća " + p.kuca} (${p.imanje}) od ${p.od} do ${p.do} (${p.noci}, ${p.gosti}). Na sajtu piše ukupno ${p.cijena} KM. Da li je termin slobodan?`,
      viber: "Pošalji na Viber", whatsapp: "Pošalji na WhatsApp", mejl: "Pošalji mejlom", kopirano: t => `Poruka je kopirana. Zalijepite je u Viber razgovor sa brojem ${t}.`, nijeKopirano: t => `Označite poruku iznad, kopirajte je i pošaljite na ${t}.`, vazi: "Termin je vaš kad ga domaćin potvrdi.",
      demo: "Kalendar u primjeru je izmišljen. Na pravom sajtu se čita iz Bookinga i Airbnba.", ucitava: "Učitavam zauzete datume…", ocitano: v => `Zauzetost pročitana iz Bookinga i Airbnba u ${v}.`, nemoze: "Zauzetost se trenutno ne može provjeriti. Pošaljite upit pa će vam domaćin javiti da li je slobodno.", izrada: "Izrada:",
      mjeseci: ["januar", "februar", "mart", "april", "maj", "jun", "jul", "avgust", "septembar", "oktobar", "novembar", "decembar"], dani: ["pon", "uto", "sri", "čet", "pet", "sub", "ned"],
      datum: (d, t) => `${t.dani[d.sed]} ${d.d}. ${t.mjeseci[d.m]}`, mjesec: (d, t) => `${t.mjeseci[d.m]} ${d.g}.`
    },
    en: {
      kuce: "Houses", plan: "The property", termini: "Availability", kontakt: "Contact", provjeri: "Check dates", prviVikend: "First free weekend", izaberi: "Pick these dates",
      kadDolazite: "When are you coming?", slobodno: "free", zauzeto: "booked", smjena: "free from or until midday", dobroZnati: "Good to know", javiteSe: "Call or message the host",
      sveKuce: n => n === 2 ? "Both houses" : n === 3 ? "All three" : "All houses", vidiTermine: "See free dates", gostiju: "Guests", soba: "Bedrooms", doVode: "To the water", odCijene: "Per night from", najmanje: "Minimum stay", odVodeDoSume: "From the water to the forest", mapa: "Open the map",
      koraka: n => n ? `${n} steps` : "over the water", noci: n => `${n} ${n === 1 ? "night" : "nights"}`, gosti: n => `${n} ${n === 1 ? "guest" : "guests"}`, doGostiju: n => `up to ${n} guests`,
      izDolazak: "Pick your arrival day in the calendar.", izOdlazak: d => `Arriving ${d}. Now pick the day you leave.`, brGostiju: "Guests", nocenja: (n, c) => `${n} × ${c} KM`, ciscenje: "Final cleaning", ukupno: "Total",
      kratko: n => `The minimum stay in that period is ${n}. Pick a later departure.`, zauz: "Someone has already booked between those two dates. Pick a shorter stay or other dates.",
      porukaNaslov: "Message to the host, feel free to edit it", poruka: p => `Hello, I'm interested in ${p.sve ? (p.broj === 2 ? "both houses" : p.broj === 3 ? "all three houses" : "all the houses") : p.kuca} (${p.imanje}) from ${p.od} to ${p.do} (${p.noci}, ${p.gosti}). The website says ${p.cijena} KM (about €${p.euro}) in total. Is it available?`,
      viber: "Send on Viber", whatsapp: "Send on WhatsApp", mejl: "Send by email", kopirano: t => `Message copied. Paste it into a Viber chat with ${t}.`, nijeKopirano: t => `Select the message above, copy it and send it to ${t}.`, vazi: "The dates are yours once the host confirms.",
      demo: "The calendar in this sample is made up. On a real site it is read from Booking and Airbnb.", ucitava: "Loading booked dates…", ocitano: v => `Bookings read from Booking and Airbnb at ${v}.`, nemoze: "Availability can't be checked right now. Send an enquiry and the host will tell you whether it's free.", izrada: "Made by",
      mjeseci: ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"], dani: ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"],
      datum: (d, t) => `${t.dani[d.sed]} ${d.d} ${t.mjeseci[d.m]}`, mjesec: (d, t) => `${t.mjeseci[d.m]} ${d.g}`
    },
    de: {
      kuce: "Häuser", plan: "Das Anwesen", termini: "Freie Termine", kontakt: "Kontakt", provjeri: "Termin prüfen", prviVikend: "Erstes freies Wochenende", izaberi: "Diesen Termin nehmen",
      kadDolazite: "Wann kommen Sie?", slobodno: "frei", zauzeto: "belegt", smjena: "ab oder bis mittags frei", dobroZnati: "Gut zu wissen", javiteSe: "Rufen oder schreiben Sie dem Gastgeber",
      sveKuce: n => n === 2 ? "Beide Häuser" : n === 3 ? "Alle drei" : "Alle Häuser", vidiTermine: "Freie Termine ansehen", gostiju: "Gäste", soba: "Schlafzimmer", doVode: "Zum Wasser", odCijene: "Pro Nacht ab", najmanje: "Mindestaufenthalt", odVodeDoSume: "Vom Wasser bis zum Wald", mapa: "Karte öffnen",
      koraka: n => n ? `${n} Schritte` : "über dem Wasser", noci: n => `${n} ${n === 1 ? "Nacht" : "Nächte"}`, gosti: n => `${n} ${n === 1 ? "Gast" : "Gäste"}`, doGostiju: n => `bis ${n} Gäste`,
      izDolazak: "Wählen Sie im Kalender den Anreisetag.", izOdlazak: d => `Anreise ${d}. Wählen Sie jetzt den Abreisetag.`, brGostiju: "Gäste", nocenja: (n, c) => `${n} × ${c} KM`, ciscenje: "Endreinigung", ukupno: "Gesamt",
      kratko: n => `In dieser Zeit beträgt der Mindestaufenthalt ${n}. Wählen Sie eine spätere Abreise.`, zauz: "Zwischen diesen Tagen ist bereits gebucht. Wählen Sie einen kürzeren Aufenthalt oder andere Tage.",
      porukaNaslov: "Nachricht an den Gastgeber, gern anpassen", poruka: p => `Guten Tag, ich interessiere mich für ${p.sve ? (p.broj === 2 ? "beide Häuser" : p.broj === 3 ? "alle drei Häuser" : "alle Häuser") : "das Haus " + p.kuca} (${p.imanje}) vom ${p.od} bis ${p.do} (${p.noci}, ${p.gosti}). Laut Website kostet es insgesamt ${p.cijena} KM (etwa ${p.euro} €). Ist der Termin frei?`,
      viber: "Per Viber senden", whatsapp: "Per WhatsApp senden", mejl: "Per E-Mail senden", kopirano: t => `Nachricht kopiert. Fügen Sie sie in einen Viber-Chat mit ${t} ein.`, nijeKopirano: t => `Markieren und kopieren Sie die Nachricht oben und senden Sie sie an ${t}.`, vazi: "Der Termin gilt, sobald der Gastgeber zusagt.",
      demo: "Der Kalender in diesem Beispiel ist erfunden. Auf einer echten Seite kommt er von Booking und Airbnb.", ucitava: "Belegte Tage werden geladen…", ocitano: v => `Belegung um ${v} von Booking und Airbnb gelesen.`, nemoze: "Die Belegung lässt sich gerade nicht prüfen. Senden Sie eine Anfrage, der Gastgeber sagt Ihnen, ob frei ist.", izrada: "Umsetzung:",
      mjeseci: ["Januar", "Februar", "März", "April", "Mai", "Juni", "Juli", "August", "September", "Oktober", "November", "Dezember"], dani: ["Mo", "Di", "Mi", "Do", "Fr", "Sa", "So"],
      datum: (d, t) => `${t.dani[d.sed]} ${d.d}. ${t.mjeseci[d.m]}`, mjesec: (d, t) => `${t.mjeseci[d.m]} ${d.g}`
    }
  };

  const sad = K.danas(), KRAJ = sad + 365, vise = S.kuce.length > 1;
  const st = { jez: S.jezici[0], kuca: S.kuce[0].id, od: null, do: null, gosti: 2, mj: 0, zauzeto: {}, stanje: S.demo ? "demo" : "ucitava", vrijeme: "", poruka: null, javi: "" };
  try { const j = (location.hash.match(/^#jezik=(\w\w)/) || [])[1] || localStorage.getItem("jezik") || (navigator.language || "").slice(0, 2); if (S.jezici.includes(j)) st.jez = j; } catch (e) { }
  const t = () => T[st.jez], tx = o => typeof o === "string" ? o : o[st.jez] || o[S.jezici[0]];
  const novac = n => String(Math.round(n)).replace(/\B(?=(\d{3})+$)/g, st.jez === "en" ? "," : ".");
  const euro = n => novac(n / S.kurs), kratak = d => { const x = K.dio(d); return st.jez === "en" ? `${x.d} ${t().mjeseci[x.m]} ${x.g}` : `${x.d}.${x.m + 1}.${x.g}.`.replace(/\.$/, st.jez === "sr" ? "." : ""); }, dat = (d, god) => t().datum(K.dio(d), t()) + (god ? " " + K.dio(d).g + (st.jez === "sr" ? "." : "") : "");

  const sve = { id: "sve", sve: true, gostiju: S.kuce.reduce((a, k) => a + k.gostiju, 0) };
  const kuca = () => S.kuce.find(k => k.id === st.kuca) || sve, clanovi = k => k.sve ? S.kuce : [k], ime = k => k.sve ? t().sveKuce(S.kuce.length) : k.naziv;
  const zauz = k => clanovi(k).flatMap(c => st.zauzeto[c.id] || []);
  const nepoznato = k => clanovi(k).some(c => !st.zauzeto[c.id]);
  const minN = (k, a) => Math.max(...clanovi(k).map(c => K.minNoci(c, a)));
  const provjeri = (k, a, b) => { const g = clanovi(k).map(c => K.provjeri(c, st.zauzeto[c.id] || [], a, b, sad)).filter(Boolean); return g.includes("zauzeto") ? "zauzeto" : g[0] || null; };
  const obracun = (k, a, b) => { const o = clanovi(k).map(c => K.obracun(c, a, b)); return { noci: b - a, stavke: o.flatMap((x, i) => x.stavke.map(s => ({ ...s, kuca: k.sve ? S.kuce[i].naziv : null }))), ciscenje: o.reduce((x, y) => x + y.ciscenje, 0), ukupno: o.reduce((x, y) => x + y.ukupno, 0) }; };

  function izaberiKucu(id) { st.kuca = id; const k = kuca(); st.gosti = Math.min(st.gosti, k.gostiju); if (st.od != null && (K.nocZauzeta(zauz(k), st.od) || (st.do != null && !K.slobodno(zauz(k), st.od, st.do)))) st.od = st.do = null; st.poruka = null; crtaj(); }

  function stalno() {
    document.documentElement.lang = st.jez === "sr" ? "sr-Latn" : st.jez;
    document.querySelectorAll("[data-t]").forEach(e => { e.textContent = t()[e.dataset.t]; });
    document.querySelectorAll("[data-naziv]").forEach(e => { e.textContent = S.naziv; });
    $("naslov").textContent = tx(S.naslov); $("uvod").textContent = tx(S.uvod);
    $("primjer").hidden = !S.primjer; if (S.primjer) $("primjer").textContent = tx(S.primjer);
    $("jezici").replaceChildren(...(S.jezici.length > 1 ? S.jezici : []).map(j => el("button", { "aria-pressed": String(j === st.jez), lang: j, onclick: () => { st.jez = j; st.poruka = null; try { localStorage.setItem("jezik", j); } catch (e) { } stalno(); crtaj(); } }, j.toUpperCase())));
    $("znati").replaceChildren(...S.dobroJeZnati.flatMap(([a, b]) => [el("dt", {}, tx(a)), el("dd", {}, tx(b))]));
    const c = S.kontakt, b = $("broj"); b.textContent = c.telefonIspis; b.href = "tel:" + c.telefon;
    $("ostalo").replaceChildren(...[c.email && el("a", { href: "mailto:" + c.email }, c.email), c.whatsapp && el("a", { href: "https://wa.me/" + c.telefon.slice(1) }, "WhatsApp"), c.mapa && el("a", { href: c.mapa }, t().mapa)].filter(Boolean));
    $("sitno").replaceChildren(...[S.primjer && tx(S.primjer) + " ", t().izrada + " ", el("a", { href: S.izrada.link }, S.izrada.naziv)].filter(Boolean));
  }

  function kuce() {
    const p = $("paneli");
    if (!p.children.length) p.append(...S.kuce.map(k => el("button", { class: "panel", "data-id": k.id, onclick: () => { izaberiKucu(k.id); if (matchMedia("(max-width:720px)").matches) $("opis").scrollIntoView({ block: "center" }); } }, el("img", { src: k.slika, alt: "", style: `object-position:${k.polozaj}` }), el("span", {}, el("b", {}, k.naziv, el("i", { class: "blaza" })), el("span", { class: "red" })))));
    for (const b of p.children) { const k = S.kuce.find(x => x.id === b.dataset.id); b.setAttribute("aria-pressed", String(k.id === st.kuca)); b.querySelector(".red").textContent = `${t().koraka(k.koraka)}, ${t().doGostiju(k.gostiju)}`; }
    const k = kuca().sve ? S.kuce[0] : kuca(), red = (a, b) => [el("dt", {}, a), el("dd", {}, b)], naj = Math.min(k.cijena, ...(k.sezone || []).map(s => s.cijena));
    $("opis").replaceChildren(el("div", {}, el("p", {}, tx(k.opis)), el("a", { class: "glavno", href: "#termini" }, `${k.naziv}: ${t().vidiTermine.toLowerCase()}`)),
      el("dl", {}, ...red(t().gostiju, k.gostiju), ...red(t().soba, k.soba), ...red(t().doVode, t().koraka(k.koraka)), ...red(t().odCijene, `${naj} KM` + (st.jez === "sr" ? "" : ` (€${euro(naj)})`)), ...red(t().najmanje, t().noci(k.minNoci))));
  }

  function plan() {
    if (!S.slike.plan) { $("plan").hidden = true; return; }
    $("plan-slika").replaceChildren(el("img", { src: S.slike.plan, alt: "" }),
      ...S.kuce.filter(k => k.obala).map(k => el("div", { class: "mjera", style: `left:${k.plan[0]}%;top:${k.obala[0]}%;height:${k.obala[1] - k.obala[0]}%` }, el("span", {}, t().koraka(k.koraka)))),
      ...S.kuce.map(k => el("button", { class: "pin", "aria-pressed": String(k.id === st.kuca), style: `left:${k.plan[0]}%;top:${k.plan[1]}%`, onclick: () => izaberiKucu(k.id) }, el("i", { class: "blaza" }), k.naziv)));
  }

  function mjesec(pomak) {
    const s = K.dio(sad), prvi = Date.UTC(s.g, s.m + pomak, 1) / 864e5, iduci = Date.UTC(s.g, s.m + pomak + 1, 1) / 864e5, k = kuca(), z = zauz(k), n = nepoznato(k);
    const dani = el("div", { class: "dani" }, t().dani.map(d => el("small", {}, d)));
    for (let d = prvi; d < iduci; d++) {
      const noc = !n && K.nocZauzeta(z, d), prije = !n && K.nocZauzeta(z, d - 1), bira = st.od != null && st.do == null;
      const proslo = d < sad || d > KRAJ, moze = !proslo && (bira && d > st.od ? K.slobodno(z, st.od, d) || !noc : !noc);
      const kl = ["dan", proslo ? "proslo" : noc && prije ? "puno" : noc ? "dolazi" : prije ? "odlazi" : ""];
      if (st.od === d) kl.push("kraj", st.do == null ? "sam" : "od"); else if (st.do === d) kl.push("kraj", "do"); else if (st.od != null && st.do != null && d > st.od && d < st.do) kl.push("izmedju");
      const b = el("button", { class: kl.join(" ").trim(), disabled: !moze, "data-d": d, "aria-label": `${dat(d, true)}, ${noc ? t().zauzeto : t().slobodno}`, "aria-pressed": String(st.od === d || st.do === d), onclick: () => klik(d) }, String(K.dio(d).d));
      if (d === prvi) b.style.gridColumnStart = K.dio(d).sed + 1; dani.append(b);
    }
    return el("div", { class: "mjesec" }, el("h3", {}, t().mjesec(K.dio(prvi), t())), dani);
  }
  function klik(d) {
    st.poruka = null; st.javi = "";
    if (st.od == null || st.do != null || d <= st.od) { st.od = d; st.do = null; }
    else if (K.slobodno(zauz(kuca()), st.od, d)) st.do = d;
    else { st.od = d; st.do = null; st.javi = t().zauz; }
    crtaj(); const f = document.querySelector(`[data-d="${d}"]`); if (f) f.focus({ preventScroll: true });
  }
  $("mjeseci").addEventListener("keydown", e => {
    const p = { ArrowRight: 1, ArrowLeft: -1, ArrowDown: 7, ArrowUp: -7 }[e.key], d = +(e.target.dataset || {}).d; if (!p || !d) return; e.preventDefault();
    for (let n = d + p, i = 0; i < 60; i++, n += p) { const b = document.querySelector(`[data-d="${n}"]`); if (!b) break; if (!b.disabled) { b.focus(); break; } }
  });

  function termini() {
    $("tabovi").replaceChildren(...[...S.kuce, ...(vise ? [sve] : [])].map(k => el("button", { "aria-pressed": String(k.id === kuca().id), onclick: () => izaberiKucu(k.id) }, ime(k))));
    $("mjeseci").replaceChildren(mjesec(st.mj), mjesec(st.mj + 1)); $("nazad").disabled = st.mj <= 0; $("naprijed").disabled = st.mj >= 11;
    const p = $("stanje"), lose = st.stanje === "gotovo" && nepoznato(kuca()) || st.stanje === "greska"; p.classList.toggle("lose", !!lose);
    p.textContent = lose ? t().nemoze : st.stanje === "demo" ? t().demo : st.stanje === "ucitava" ? t().ucitava : t().ocitano(st.vrijeme);
  }

  function upit() {
    const k = kuca(), u = $("upit"), g = st.od != null && st.do != null ? provjeri(k, st.od, st.do) : null, ok = st.do != null && !g;
    const sta = st.javi || (st.od == null ? t().izDolazak : st.do == null ? t().izOdlazak(dat(st.od)) : g === "kratko" ? t().kratko(t().noci(minN(k, st.od))) : g ? t().zauz : `${dat(st.od)} – ${dat(st.do)}, ${t().noci(st.do - st.od)}`);
    const dio = [el("h3", {}, ime(k)), el("p", { class: "sta", role: "status" }, sta),
      el("div", { class: "gosti" }, el("span", {}, t().brGostiju), el("div", {}, el("button", { "aria-label": "−1", disabled: st.gosti <= 1, onclick: () => { st.gosti--; st.poruka = null; upit(); } }, "−"), el("output", {}, String(st.gosti)), el("button", { "aria-label": "+1", disabled: st.gosti >= k.gostiju, onclick: () => { st.gosti++; st.poruka = null; upit(); } }, "+")))];
    if (ok) {
      const o = obracun(k, st.od, st.do), c = S.kontakt;
      if (st.poruka == null) st.poruka = t().poruka({ sve: k.sve, broj: S.kuce.length, kuca: k.naziv, imanje: S.naziv, od: kratak(st.od), do: kratak(st.do), noci: t().noci(o.noci), gosti: t().gosti(st.gosti), cijena: novac(o.ukupno), euro: euro(o.ukupno) });
      const polje = el("textarea", { id: "poruka", oninput: e => { st.poruka = e.target.value; } }); polje.value = st.poruka;
      const javi = el("p", { role: "status" }, t().vazi), q = () => encodeURIComponent(st.poruka);
      dio.push(el("dl", { class: "racun" }, ...o.stavke.flatMap(s => [el("dt", {}, (s.kuca ? s.kuca + ", " : "") + t().nocenja(t().noci(s.noci), s.cijena)), el("dd", {}, novac(s.noci * s.cijena) + " KM")]), o.ciscenje ? el("dt", {}, t().ciscenje) : null, o.ciscenje ? el("dd", {}, o.ciscenje + " KM") : null, el("dt", { class: "zbir" }, t().ukupno), el("dd", { class: "zbir" }, novac(o.ukupno) + " KM"), st.jez !== "sr" ? el("dd", { class: "euro" }, `≈ €${euro(o.ukupno)}`) : null),
        el("label", { for: "poruka" }, t().porukaNaslov), polje,
        el("div", { class: "slanje", style: "margin-top:10px" },
          c.viber && el("a", { class: "glavno", href: "viber://chat?number=" + encodeURIComponent(c.telefon), onclick: async e => { e.currentTarget.href = `viber://chat?number=${encodeURIComponent(c.telefon)}&draft=${q()}`; try { await navigator.clipboard.writeText(st.poruka); javi.textContent = t().kopirano(c.telefonIspis); } catch (x) { javi.textContent = t().nijeKopirano(c.telefonIspis); } } }, t().viber),
          c.whatsapp && el("a", { class: "glavno drugo", href: "#", target: "_blank", rel: "noopener", onclick: e => { e.currentTarget.href = `https://wa.me/${c.telefon.slice(1)}?text=${q()}`; } }, t().whatsapp),
          c.email && el("a", { class: "glavno drugo", href: "#", onclick: e => { e.currentTarget.href = `mailto:${c.email}?subject=${encodeURIComponent(S.naziv + ", " + ime(k) + ", " + kratak(st.od))}&body=${q()}`; } }, t().mejl), javi));
    }
    u.replaceChildren(...dio);
    $("traka-tekst").textContent = ok ? `${ime(k)}, ${novac(obracun(k, st.od, st.do).ukupno)} KM` : ime(k);
  }

  function vikend() {
    const v = K.prviVikend(S.kuce, st.zauzeto, sad, 365), b = document.querySelector(".hero-termin"); b.style.visibility = v ? "" : "hidden"; if (!v) return;
    $("vikend").textContent = `${v.kuca.naziv}, ${dat(v.od)} – ${dat(v.do)}`;
    $("vikend-dugme").onclick = () => { st.kuca = v.kuca.id; st.od = v.od; st.do = v.do; st.gosti = Math.min(st.gosti, v.kuca.gostiju); st.poruka = null; st.javi = ""; const a = K.dio(sad), c = K.dio(v.od); st.mj = (c.g - a.g) * 12 + c.m - a.m; crtaj(); $("termini").scrollIntoView(); };
  }
  function crtaj() { kuce(); plan(); termini(); upit(); vikend(); }

  $("nazad").onclick = () => { st.mj--; termini(); }; $("naprijed").onclick = () => { st.mj++; termini(); };
  $("hero-tel").srcset = S.slike.heroTelefon; $("hero-slika").src = S.slike.hero; $("siroka").src = S.slike.siroka;
  if (S.demo) S.kuce.forEach(k => { st.zauzeto[k.id] = K.demoZauzeto(k.id, sad); });
  else fetch("api/kalendar").then(o => { if (!o.ok) throw 0; return o.json(); }).then(p => {
    for (const k of S.kuce) { const x = p.kuce[k.id]; if (x && !x.greska) st.zauzeto[k.id] = x.zauzeto.map(z => z.map(K.izIso)); }
    const v = new Date(p.azurirano); st.vrijeme = String(v.getHours()).padStart(2, "0") + ":" + String(v.getMinutes()).padStart(2, "0"); st.stanje = "gotovo"; crtaj();
  }).catch(() => { st.stanje = "greska"; crtaj(); });
  stalno(); crtaj();
  const tr = $("traka"); new IntersectionObserver(u => u.forEach(x => { x.target._v = x.isIntersecting; tr.classList.toggle("vidi", !document.querySelector(".hero")._v && !$("termini")._v && !$("kontakt")._v); }), { threshold: .02 }).observe(document.querySelector(".hero"));
  const io = new IntersectionObserver(u => { u.forEach(x => { x.target._v = x.isIntersecting; }); tr.classList.toggle("vidi", !document.querySelector(".hero")._v && !$("termini")._v && !$("kontakt")._v); }); io.observe($("termini")); io.observe($("kontakt"));
})();
