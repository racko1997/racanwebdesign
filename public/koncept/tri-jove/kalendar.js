/* Racunanje sa datumima, zauzetoscu i cijenom. Bez crtanja, da se moze testirati.
   Datum je broj dana (UTC), pa ljetno/zimsko vrijeme ne moze pomjeriti dan. */
(function (g) {
  const DAN = 864e5;
  const izIso = s => Date.UTC(+s.slice(0, 4), +s.slice(5, 7) - 1, +s.slice(8, 10)) / DAN;
  const uIso = d => new Date(d * DAN).toISOString().slice(0, 10);
  const danas = () => { const n = new Date(); return Date.UTC(n.getFullYear(), n.getMonth(), n.getDate()) / DAN; };
  const dio = d => { const x = new Date(d * DAN); return { g: x.getUTCFullYear(), m: x.getUTCMonth(), d: x.getUTCDate(), sed: (x.getUTCDay() + 6) % 7 }; }; // sed: 0 = ponedjeljak

  // zauzeto: lista [od, do) gdje je "do" dan odlaska, znaci ta noc je slobodna
  const nocZauzeta = (z, d) => z.some(([a, b]) => d >= a && d < b);
  const slobodno = (z, a, b) => !z.some(([x, y]) => a < y && b > x);

  function sezona(kuca, d) {
    const { m, d: dd } = dio(d), k = String(m + 1).padStart(2, "0") + "-" + String(dd).padStart(2, "0");
    return (kuca.sezone || []).find(s => s.od <= s.do ? k >= s.od && k <= s.do : k >= s.od || k <= s.do) || null;
  }
  const minNoci = (kuca, a) => { const s = sezona(kuca, a); return (s && s.minNoci) || kuca.minNoci || 1; };

  function obracun(kuca, a, b) {
    const stavke = [];
    for (let d = a; d < b; d++) {
      const s = sezona(kuca, d), c = s ? s.cijena : kuca.cijena, z = stavke[stavke.length - 1];
      if (z && z.cijena === c) z.noci++; else stavke.push({ noci: 1, cijena: c });
    }
    const nocenje = stavke.reduce((t, s) => t + s.noci * s.cijena, 0), ciscenje = kuca.ciscenje || 0;
    return { noci: b - a, stavke, ciscenje, ukupno: nocenje + ciscenje };
  }

  // greska: null | "proslost" | "zauzeto" | "kratko"
  function provjeri(kuca, z, a, b, sad) {
    if (a < sad) return "proslost";
    if (b <= a) return "kratko";
    if (!slobodno(z, a, b)) return "zauzeto";
    if (b - a < minNoci(kuca, a)) return "kratko";
    return null;
  }

  function prviVikend(kuce, zauzeto, sad, najdalje) {
    let pet = sad + ((4 - dio(sad).sed + 7) % 7);
    for (; pet < sad + (najdalje || 365); pet += 7)
      for (const k of kuce) if (zauzeto[k.id] && !provjeri(k, zauzeto[k.id], pet, pet + 2, sad)) return { kuca: k, od: pet, do: pet + 2 };
    return null;
  }

  // izmisljena zauzetost za primjer: uvijek ista za isti datum, ljeti i vikendom gusca
  function demoZauzeto(id, sad) {
    let s = 0; for (const c of id) s = (s * 31 + c.charCodeAt(0)) >>> 0;
    const r = n => { let t = (s ^ (n * 2654435761)) >>> 0; t = Math.imul(t ^ t >>> 15, 2246822519) >>> 0; t = Math.imul(t ^ t >>> 13, 3266489917) >>> 0; return ((t ^ t >>> 16) >>> 0) / 4294967296; };
    const z = [];
    for (let n = Math.floor((sad + 3) / 7) - 1; n < Math.floor(sad / 7) + 54; n++) {
      const pet = n * 7 + 1, m = dio(pet).m, ljeto = m >= 5 && m <= 8; // dan 1 (2.1.1970) je petak
      if (r(n) < (ljeto ? .8 : .42)) { const a = pet - (r(n + 9e4) < .3 ? 1 : 0), b = pet + (ljeto ? 3 + Math.floor(r(n + 5e4) * 4) : 2); if (!z.length || a >= z[z.length - 1][1]) z.push([a, b]); }
    }
    return z;
  }

  g.Kalendar = { izIso, uIso, danas, dio, nocZauzeta, slobodno, sezona, minNoci, obracun, provjeri, prviVikend, demoZauzeto };
})(typeof window !== "undefined" ? window : globalThis);
