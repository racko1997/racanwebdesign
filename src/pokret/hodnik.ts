import { Film } from "./film";
import { mekaSjena, sjenka, svjetlo } from "./crtezi";

/** Mjere slova Λ iz logotipa. Tačka oko koje se kamera kreće je sredina vrata. */
const GORE = 82, DOLE = 38, POLA = 56, SPOLJA = 80, VRH = 130, NAGIB = POLA / 120;
const lim = (v: number, a = 0, b = 1) => Math.min(b, Math.max(a, v));
const mix = (a: number, b: number, t: number) => a + (b - a) * t;
const glatko = (t: number) => t * t * (3 - 2 * t);

const lambda = "M0 0L80 168H56L0 48L-56 168H-80Z";
const SLOVA = {
  R: ["M4 4H72A46.500 46.500 0 0 1 77 97.200L66 104 120 168H96L28 86H72A32 32 0 0 0 72 22H4Z", 62, 116],
  A: [lambda, 0, 160],
  C: ["M544.500 32.500A87 87 0 1 0 544.500 139.500L530 127A68 68 0 1 1 530 45Z", 457, 184],
  N: ["M828 0 942 122V4H960V170L846 48V168H828Z", 894, 132],
} as const;

type Soba = { el: HTMLElement; opis: HTMLElement | null; ime: string; ton: string; b: string; znak: string; list?: ImageBitmap; tel?: ImageBitmap; trazeno?: boolean; zt: number };

/**
 * Hodnik kroz radove. Sve što se kreće crta se na jednom platnu,
 * a tekst i dugmad ostaju običan HTML iznad njega.
 */
export type Izlaz = {
  /** Pozove se dok je izlaz još daleko, da se slike učitaju na vrijeme. */
  pripremi: () => void;
  /** Kuće iz ulice koja dolazi, na mjestu na kojem će stajati. */
  crtaj: (c: CanvasRenderingContext2D, W: number, H: number) => void;
  /** Posjetilac je izašao na ulicu (true) ili se vratio u hodnik (false). */
  stigao: (da: boolean) => void;
  mjeri: () => void;
};

export function hodnik(sekcija: HTMLElement, put: string, zaglavlje: (ton: string, boja: string, uvod: boolean) => void, izlaz: Izlaz) {
  const $ = <T extends Element>(q: string, r: ParentNode = sekcija) => r.querySelector<T>(q)!;
  const scena = $<HTMLElement>(".scena"), platno = $<HTMLCanvasElement>("[data-platno]"), c = platno.getContext("2d", { alpha: false })!;
  const tekst = $<HTMLElement>("[data-ulaz-tekst]"), tacke = $<HTMLElement>("[data-tacke]"), dugmad = [...tacke.querySelectorAll("button")];
  const sobe: Soba[] = [...sekcija.querySelectorAll<HTMLElement>("[data-soba]")].map((el) => ({
    el, opis: el.querySelector<HTMLElement>("[data-opis]"), ime: el.dataset.soba!, ton: el.dataset.ton!, b: getComputedStyle(el).getPropertyValue("--b").trim(), znak: el.dataset.znak || "#f2f5f4", zt: 0,
  }));
  const N = sobe.length, film = new Film(put + "film");
  const slova = Object.fromEntries(Object.entries(SLOVA).map(([k, v]) => [k, new Path2D(v[0])])) as Record<keyof typeof SLOVA, Path2D>;
  const svj = svjetlo(), sje = sjenka(), meka = mekaSjena();
  let figura: ImageBitmap | null = null;
  fetch(`${put}film/covjek.webp`).then((r) => r.blob()).then((b) => createImageBitmap(b)).then((b) => { figura = b; staro = ""; trazi(); }).catch(() => {});
  const kap = new AbortController(), o = { signal: kap.signal };
  const tis = matchMedia("(pointer: coarse)").matches;

  let W = 0, H = 0, puni = 1, dpr = 1, uzak = false, vh = 0;
  // oštrina dok se skroluje: 1 je puna. Ako telefon ne stiže, spusti se, a čim skrol stane slika je opet oštra.
  let brzina = 1, spori = 0, slika = 0, zbir = 0;
  let ZUM = 1.3, OD = 1.05, DO = 2.85, PRVA = 3, KORAK = 1.45, KAPIJA = 0.75, KRAJ = 8;
  let k0 = 1, x0 = 0, y0 = 0, k1 = 10, cx = 0, cy = 0, v0 = 0.3, fs = 1, fx = 0, fy = 0;
  let red: { p: Path2D; c: number; o: number; r: number }[] = [];
  let nebo: CanvasGradient, pod: CanvasGradient, odraz: CanvasGradient;
  let T = -1, cilj = 0, otvor = 0, raf = 0, prije = 0, pocetak = 0, staro = "", ostalo = false, vidljivo = true, prozor = "";

  function ostrina(q: number, silom = false) {
    const d = puni * q; if (!silom && d === dpr) return;
    dpr = d; platno.width = Math.round(W * d); platno.height = Math.round(H * d); staro = "";
  }
  function mjere() {
    const w = scena.clientWidth, h = scena.clientHeight;
    if (w === W && Math.abs(h - H) < 2) return;
    W = w; H = h; uzak = W < 760 || W / H < 0.9;
    puni = Math.min(devicePixelRatio || 1, 2, Math.sqrt((uzak ? 1.7e6 : 3.6e6) / (W * H)));
    ostrina(1, true);
    if (uzak) { ZUM = 1.1; OD = 0.92; DO = 2.75; PRVA = 2.95; KORAK = 1.3; KAPIJA = 0.68; }
    else { ZUM = 1.3; OD = 1.05; DO = 2.85; PRVA = 3; KORAK = 1.45; KAPIJA = 0.75; }
    KRAJ = PRVA + (N - 3) * KORAK + KAPIJA + 0.06;
    const g = Math.max(20, Math.min(56, W * 0.034)), podY = H * (uzak ? 0.6 : 0.68);
    const L = (p: keyof typeof SLOVA, os: number, r: number) => ({ p: slova[p], c: SLOVA[p][1], o: os, r });
    if (uzak) {
      // cijelo ime stane u širinu telefona, a vrata su viša od ostalih slova
      const r = 0.47, d = 160 / r, raz = [20, 16, 12, 24];
      const uk = 116 + 160 + 184 + d + 132 + raz.reduce((a, b) => a + b), ks = (W - 2 * g) / uk;
      k0 = ks / r;
      const sr = 116 + raz[0] + 160 + raz[1] + 184 + raz[2] + d / 2;
      x0 = g + sr * ks;
      red = [L("R", (58 - sr) * r, r), L("A", (116 + raz[0] + 80 - sr) * r, r), L("C", (116 + raz[0] + 160 + raz[1] + 92 - sr) * r, r), L("N", (d / 2 + raz[3] + 66) * r, r)];
    } else {
      k0 = Math.min((H * 0.3) / 168, (W - 2 * g) / 964);
      x0 = (W - 964 * k0) / 2 + 684 * k0;
      red = [L("R", 62 - 684, 1), L("A", 260 - 684, 1), L("C", 457 - 684, 1), L("N", 894 - 684, 1)];
    }
    y0 = podY - DOLE * k0;
    cx = W / 2; cy = H * 0.56;
    k1 = Math.max((W / 2 / NAGIB + cy) / GORE, (H - cy) / DOLE) * 1.04;
    vh = H; sekcija.style.height = (KRAJ + 1) * H + "px";
    film.postavi(W / H < 0.95);
    const { w: fw, h: fh } = film.d;
    fs = Math.max(W / fw, H / fh); fx = (W - fw * fs) / 2; fy = (H - fh * fs) / 2;
    // kuća iz filma stane tačno ispod slova Λ
    const vrhKuce = fh > fw ? 290 : 95, sred = (cy - fy) / fs;
    v0 = Math.max((0.86 * GORE * k0) / ((sred - vrhKuce) * fs), (DOLE * k0 * 1.05) / ((fh - sred) * fs), (POLA * k0 * 1.05) / ((fw / 2) * fs));
    nebo = c.createLinearGradient(0, 0, 0, H); nebo.addColorStop(0, "#0b1219"); nebo.addColorStop(0.68, "#15202c");
    pod = c.createLinearGradient(0, 0, 0, 560); pod.addColorStop(0, "#1f2d3b"); pod.addColorStop(1, "#0f1720");
    odraz = c.createLinearGradient(0, 168, 0, 70); odraz.addColorStop(0, "#ffffff30"); odraz.addColorStop(1, "#ffffff00");
    sobe.forEach((s) => { s.zt = s.opis ? s.opis.offsetTop : H; });
    izlaz.mjeri(); staro = "";
  }

  /* slike soba se učitaju malo prije nego što zatrebaju */
  function sobaSlike(i: number) {
    const s = sobe[i]; if (!s || i < 2 || i > N - 2 || s.trazeno) return;
    s.trazeno = true;
    const uzmi = async (v: string) => createImageBitmap(await (await fetch(`${put}radovi/${s.el.dataset.slika}-${v}.webp`)).blob());
    if (s.ime !== "magicni-magnet") uzmi(uzak ? "s" : "dp").then((b) => { s.list = b; staro = ""; trazi(); }).catch(() => {});
    if (s.ime !== "fuga") uzmi(uzak ? "t" : "mp").then((b) => { s.tel = b; staro = ""; trazi(); }).catch(() => {});
  }

  function pustiSobu(i: number) {
    const s = sobe[i]; if (!s.trazeno) return;
    s.list?.close(); s.tel?.close(); s.list = s.tel = undefined; s.trazeno = false;
  }

  /** List: dio duge slike stranice, u datom položaju. p pomjera sadržaj. */
  function list(im: ImageBitmap | undefined, x: number, y: number, w: number, h: number, ugao: number, kosi: number, p: number, od = 0, dokle = 1) {
    if (!im) return;
    const sh = Math.min(im.height, (h / w) * im.width), sy = mix(od, dokle, p) * (im.height - sh);
    c.save(); c.translate(x, y); c.rotate(ugao); if (kosi) c.transform(1, 0, kosi, 1, 0, 0);
    c.drawImage(im, 0, sy, im.width, sh, 0, 0, w, h); c.restore();
  }
  /** Slika koja pokrije cijelo polje, uz blago primicanje. */
  function pokrij(im: ImageBitmap | undefined, x: number, y: number, w: number, h: number, fx_: number, fy_: number, zum: number) {
    if (!im) return;
    const m = Math.max(w / im.width, h / im.height) * zum, sw = w / m, sh = h / m;
    c.drawImage(im, (im.width - sw) * fx_, (im.height - sh) * fy_, sw, sh, x, y, w, h);
  }
  function telefon(im: ImageBitmap | undefined, sx: number, y: number, w: number, ugao: number, p: number, dokle = 0.8, sjen = !uzak) {
    if (!im) return;
    const b = Math.max(4, w * 0.026), r = w * 0.105, h = (w - 2 * b) * 2.02 + 2 * b, u = w - 2 * b, v = h - 2 * b, sh = Math.min(im.height, (v / u) * im.width);
    c.save(); c.translate(sx, y + h / 2); c.rotate(ugao);
    if (sjen) { c.globalAlpha = 0.5; c.drawImage(meka, -w * 0.78, -h * 0.6, w * 1.5, h * 1.26); c.globalAlpha = 1; }
    // prvo puno kućište, pa ekran izrezan po zaobljenim ćoškovima
    c.fillStyle = "#0b0f14"; c.beginPath(); c.roundRect(-w / 2, -h / 2, w, h, r); c.fill();
    c.beginPath(); c.roundRect(-u / 2, -v / 2, u, v, r - b); c.clip();
    c.drawImage(im, 0, p * dokle * (im.height - sh), im.width, sh, -u / 2, -v / 2, u, v);
    c.restore();
  }
  /** Boja sobe se penje preko dna slike, pa natpis uvijek stoji na čistoj podlozi. */
  function podloga(boja: string, y: number) {
    const g = c.createLinearGradient(0, y - 76, 0, y - 6);
    g.addColorStop(0, boja + "00"); g.addColorStop(1, boja);
    c.fillStyle = g; c.fillRect(-W, y - 76, W * 3, 72); c.fillStyle = boja; c.fillRect(-W, y - 6, W * 3, H * 2);
  }

  function soba(i: number, p: number) {
    const s = sobe[i], z = s.zt;
    c.fillStyle = s.b; c.fillRect(-W, -H, W * 3, H * 3);
    if (s.ime === "nutricionista-marija-dereh") {
      if (uzak) { list(s.list, W * 0.27, -z * 0.12, W * 1.12, z * 1.5, 0.24, 0, p, 0.12, 0.6); telefon(s.tel, W * 0.6, z * 0.16, Math.min(W * 0.54, z * 0.62), 0.07, p); }
      else { list(s.list, W * 0.64, -H * 0.16, W * 0.6, H * 1.4, 0.2, 0, p, 0, 0.75); telefon(s.tel, W * 0.8, H * 0.3, H * 0.36, 0.07, p); }
    } else if (s.ime === "magicni-magnet") {
      if (uzak) telefon(s.tel, W / 2, 34, Math.min(W * 0.66, z * 0.72), (p - 0.5) * -0.1, p, 0.7);
      else telefon(s.tel, W / 2, H * 0.06, H * 0.43, (p - 0.5) * -0.12, p);
    } else if (s.ime === "stanica") {
      if (uzak) { // tri stupca iste stranice, svaki klizi u svoju stranu
        const im = s.list, cw = W * 0.47, r = W * 0.026, h = z * 1.42;
        if (im) {
          const sw = im.width / 3, sh = Math.min(im.height, (h / cw) * sw);
          c.save(); c.translate(W * 0.56, z * 0.5); c.rotate(-0.12);
          ([[-1.5, 2, 1 - p], [-0.5, 0, p], [0.5, 1, 1 - p], [1.5, 2, p]] as const).forEach(([m, k, q]) => {
            c.drawImage(im, k * sw, mix(0.02, 0.98, q) * (im.height - sh), sw, sh, m * (cw + r) - cw / 2, -h / 2, cw, h);
          });
          c.restore();
        }
      } else {
        list(s.list, W * 0.39, -H * 0.1, W * 0.37, H * 1.5, -0.157, 0, p, 0.05, 0.85);
        list(s.tel, W * 0.79, -H * 0.1, W * 0.19, H * 1.5, -0.157, 0, 1 - p, 0.05, 0.85);
      }
    } else if (s.ime === "kazamat") {
      if (uzak) list(s.list, -W * 0.03, 0, W * 1.62, Math.max(z, 10), 0, 0, p, 0, 0.62);
      else {
        list(s.list, W * 0.3, 0, W * 0.7, H, 0, 0, p, 0, 0.7);
        const g = c.createLinearGradient(W * 0.3, 0, W * 0.56, 0); g.addColorStop(0, s.b); g.addColorStop(1, s.b + "00"); c.fillStyle = g; c.fillRect(W * 0.3 - 1, 0, W * 0.27, H);
        telefon(s.tel, W * 0.83, H * 0.12, H * 0.37, 0.05, p);
      }
    } else if (s.ime === "valmera") {
      // telefon prelista tri ekrana: šetnja, zgrada, tlocrt. Na svakom malo zastane.
      const im = s.list, e = 0.484 * (glatko(lim((p - 0.44) / 0.12)) + glatko(lim((p - 0.7) / 0.12)));
      if (uzak) { pokrij(im, 0, 0, W, Math.max(z, 10), 0.5, 0.4, 1.08 - p * 0.08); telefon(s.tel, W * 0.73, z * 0.36, Math.min(W * 0.4, z * 0.44), 0.05, e, 1); }
      else {
        pokrij(im, 0, 0, W, H, 0.6, 0.5, 1.07 - p * 0.07);
        const g = c.createLinearGradient(0, H * 0.25, 0, H); g.addColorStop(0, s.b + "00"); g.addColorStop(1, s.b + "f2"); c.fillStyle = g; c.fillRect(0, 0, W, H);
        telefon(s.tel, W * 0.84, H * 0.2, H * 0.34, 0.05, e, 1);
      }
    } else if (s.ime === "fuga") {
      // četiri iste kuhinje u četiri boje: nova prelazi preko stare, a između njih je fuga
      const im = s.list, x0 = uzak ? 0 : W * 0.26, w = W - x0, h = uzak ? Math.max(z, 10) : H;
      if (im) {
        const v = im.height / 4, m = Math.max(w / im.width, h / v), sw = w / m, sh = h / m, sx = (im.width - sw) * 0.5, sy = (v - sh) * 0.5, q = lim((p - 0.34) / 0.6) * 3, n = Math.min(2, Math.floor(q)), t = glatko(lim((q - n - 0.2) / 0.6));
        const boja = (k: number, od: number, do_: number) => { if (do_ > od) c.drawImage(im, sx + sw * od, k * v + sy, sw * (do_ - od), sh, x0 + w * od, 0, w * (do_ - od), h); };
        boja(n + 1, 0, t); boja(n, t, 1);
        if (t > 0 && t < 1) { c.fillStyle = s.b; c.fillRect(x0 + w * t - 2, 0, 4, h); }
      }
      if (!uzak) { const g = c.createLinearGradient(x0, 0, W * 0.5, 0); g.addColorStop(0, s.b); g.addColorStop(1, s.b + "00"); c.fillStyle = g; c.fillRect(x0 - 1, 0, W * 0.25, H); }
    } else izlaz.crtaj(c, W, H);
    if (uzak && i > 1 && i < N - 1) podloga(s.b, z);
  }

  function vidra(f: number, z: number, ax: number, ay: number, natpis: number) {
    c.fillStyle = "#c9d6da"; c.fillRect(0, 0, W, H);
    film.crtaj(c, f, fs * z, ax - (cx - fx) * z, ay - (cy - fy) * z);
    if (natpis > 0) {
      const y = uzak ? H * 0.34 : H * 0.3, g = c.createLinearGradient(0, y, 0, H * 0.94);
      g.addColorStop(0, "#0a151200"); g.addColorStop(1, `rgba(10,21,18,${0.93 * natpis})`); c.fillStyle = g; c.fillRect(0, y, W, H - y);
    }
  }
  const trougao = (x: number, y: number, k: number) => { c.beginPath(); c.moveTo(x, y - GORE * k); c.lineTo(x + POLA * k, y + DOLE * k); c.lineTo(x - POLA * k, y + DOLE * k); c.closePath(); };
  function okvir(x: number, y: number, k: number, boja: string) {
    c.fillStyle = boja; c.beginPath(); c.moveTo(x, y - VRH * k); c.lineTo(x + SPOLJA * k, y + DOLE * k); c.lineTo(x + POLA * k, y + DOLE * k); c.lineTo(x, y - GORE * k); c.lineTo(x - POLA * k, y + DOLE * k); c.lineTo(x - SPOLJA * k, y + DOLE * k); c.closePath(); c.fill();
  }

  function hol(z: number, F: number) {
    const e = Math.pow(z, 1.5), k = k0 * Math.pow(k1 / k0, e), q = Math.pow(1 - e, 2.2), x = mix(cx, x0, q), y = mix(cy, y0, q), tlo = y + DOLE * k;
    const ot = 1 - Math.pow(1 - otvor, 3);
    c.fillStyle = nebo; c.fillRect(0, 0, W, H);
    if (tlo < H) { c.save(); c.translate(0, tlo); c.fillStyle = pod; c.fillRect(0, 0, W, H - tlo); c.restore(); }
    const slovo = (p: Path2D, sr: number, os: number, r: number, gore: boolean) => {
      const px = x + os * k; if (px < -W || px > 2 * W) return;
      c.save(); c.translate(px, tlo); c.scale(k * r, k * r * (gore ? 1 : -1)); c.translate(-sr, -168); c.fill(p); c.restore();
    };
    if (z < 0.8) { c.fillStyle = odraz; red.forEach((s) => slovo(s.p, s.c, s.o, s.r, false)); slovo(slova.A, 0, 0, 1, false); }
    c.globalAlpha = ot; c.drawImage(svj, x - 300 * k, tlo, 600 * k, 300 * k); c.globalAlpha = 1;
    // neko krene prema vratima, uđe, pa kamera pođe za njim
    const h = lim(z / 0.5), do_ = lim(h / 0.6), un = lim((h - 0.6) / 0.4), stop = mix(mix(15, 0, do_), -17, un), vel = mix(mix(1.06, 0.92, do_), 0.42, un), al = figura ? ot * (1 - lim((un - 0.8) / 0.2)) : 0;
    const mx = x, my = tlo + stop * k;
    if (al > 0 && un < 1) { c.globalAlpha = al * (1 - un); c.drawImage(sje, mx - 50 * k, my - 2 * k, 100 * k, 160 * k); c.globalAlpha = 1; }
    // vrata
    c.save(); trougao(x, y, k); c.clip();
    if (ot < 1 || !film.spreman) { c.fillStyle = "#e6f0ec"; c.globalAlpha = Math.max(0.12, ot); c.fillRect(x - POLA * k, y - GORE * k, 2 * POLA * k, 120 * k); c.globalAlpha = 1; }
    if (film.spreman) {
      const treba = Math.max(Math.min(GORE * k, y) / (cy - fy), Math.min(DOLE * k, H - y) / (H - cy - fy), Math.min(POLA * k, W / 2) / (W / 2 - fx)), v = Math.max(treba, Math.min(1, v0 * Math.pow(k / k0, 0.94)));
      film.crtaj(c, F, fs * v, x - (cx - fx) * v, y - (cy - fy) * v);
      if (ot < 1) { c.globalAlpha = 1 - ot; c.fillStyle = "#e6f0ec"; c.fillRect(x - POLA * k, y - GORE * k, 2 * POLA * k, 120 * k); c.globalAlpha = 1; }
    }
    c.restore();
    c.fillStyle = "#f2f5f4"; c.globalAlpha = 0.4 + 0.6 * ot; red.forEach((s) => slovo(s.p, s.c, s.o, s.r, true)); c.globalAlpha = 1;
    okvir(x, y, k, "#f2f5f4");
    if (al > 0 && figura) { // 8 kadrova hoda, stopala su na 277. redu od 300
      const v = (60 / 258) * k * vel, i = Math.floor(1 + h * 34) % 8;
      c.globalAlpha = al; c.imageSmoothingQuality = "medium"; c.drawImage(figura, i * 160, 0, 160, 300, mx - 80 * v, my - 277 * v, 160 * v, 300 * v); c.globalAlpha = 1;
    }
  }

  const stil = new Map<HTMLElement, string>();
  function pokazi(el: HTMLElement | null, al: number, dy = 0) {
    if (!el) return;
    const s = al <= 0.004 ? "x" : `${al.toFixed(3)}|${dy.toFixed(1)}`;
    if (stil.get(el) === s) return; stil.set(el, s);
    el.classList.toggle("sk", s === "x");
    if (s === "x") { el.style.opacity = el.style.transform = ""; return; }
    el.style.opacity = al.toFixed(3); el.style.transform = dy ? `translate3d(0,${dy.toFixed(1)}px,0)` : "none";
  }

  function crtaj() {
    const z = lim(T / ZUM), q = lim((T - OD) / (DO - OD)), F = film.kadar(1 - Math.pow(1 - q, 1.18));
    const kljuc = `${T.toFixed(4)}|${F.toFixed(3)}|${otvor.toFixed(3)}`;
    if (kljuc === staro) return; staro = kljuc;
    const gi = T < PRVA ? 1 : Math.min(N - 1, 2 + Math.floor((T - PRVA) / KORAK));
    const g = T < PRVA ? 0 : lim((T - PRVA - (gi - 2) * KORAK) / KAPIJA);
    const sada = z < 1 ? 0 : g > 0 && g < 1 ? gi - 1 : T < PRVA ? 1 : gi, sljed = z < 1 ? 1 : g > 0 && g < 1 ? gi : -1;
    const napredak = (i: number) => lim((T - (PRVA + (i - 2) * KORAK + KAPIJA * 0.35)) / (KORAK + KAPIJA * 0.3));
    const natpis = lim((T - DO + 0.55) / 0.4);
    const al = sobe.map(() => 0); let pomak = 0;
    c.setTransform(dpr, 0, 0, dpr, 0, 0); c.imageSmoothingQuality = "low";
    if (z < 1) hol(z, F);
    else {
      const crt = (i: number) => (i === 1 ? vidra(F, 1, cx, cy, natpis) : soba(i, napredak(i)));
      const oko = (s: number, f: () => void) => { c.save(); c.translate(cx, cy); c.scale(s, s); c.translate(-cx, -cy); f(); c.restore(); };
      if (sljed > 1) {
        const ks = (H * (uzak ? 0.24 : 0.27)) / 120, r = glatko(lim(g / 0.22)), d = lim((g - 0.12) / 0.88), k = ks * (0.02 + 0.98 * r) * Math.pow((k1 * 1.02) / ks, Math.pow(d, 1.7)), y = mix(H * 0.62, cy, d);
        oko(1 + 0.3 * d * d, () => crt(sada));
        c.save(); trougao(cx, y, k); c.clip(); oko(mix(0.8, 1, glatko(d)), () => crt(sljed)); c.restore();
        okvir(cx, y, k, sobe[sljed].znak);
        al[sada] = 1 - lim(g / 0.16); al[sljed] = lim((d - 0.62) / 0.3); pomak = (1 - al[sljed]) * 18;
      } else { crt(sada); al[sada] = 1; }
      if (sada === 1) al[1] *= natpis;
    }
    sobe.forEach((s, i) => { if (i) pokazi(s.opis, al[i], i === sljed ? pomak : i === 1 ? (1 - natpis) * 30 : 0); });
    const t = 1 - lim((z - 0.05) / 0.2); pokazi(tekst, t, (1 - t) * -26);
    const glavna = sljed > 0 && (z < 1 ? z > 0.93 : g > 0.8) ? sljed : sada;
    const p = `${glavna}|${z < 0.3}`;
    if (p !== prozor) {
      prozor = p; const s = sobe[glavna];
      if (vidljivo) zaglavlje(s.ton, s.b, z < 0.3);
      tacke.dataset.boja = s.ton;
      dugmad.forEach((b, i) => b.setAttribute("aria-current", String(i === glavna - 1)));
    }
    tacke.classList.toggle("vidi", T > DO - 0.5 && glavna < N - 1);
  }

  function korak(t: number) {
    raf = 0;
    const pravo = prije ? t - prije : 0, dt = Math.min(0.05, prije ? pravo / 1000 : 0.016); prije = t;
    if (pravo && Math.abs(cilj - T) > 0.002) {
      zbir += pravo;
      if (++slika === 10) { if (zbir > 230 && brzina > 0.5) { if (++spori > 1) { brzina *= 0.76; spori = 0; } } else spori = 0; slika = zbir = 0; }
      ostrina(brzina);
    }
    T += (cilj - T) * (1 - Math.exp(-dt * (tis ? 13 : 9)));
    if (Math.abs(cilj - T) < 0.0003) T = cilj;
    if (!pocetak) pocetak = t;
    if (otvor < 1 && (film.spreman || t - pocetak > 4000)) otvor = Math.min(1, otvor + dt / 0.9);
    if (T > 0.01 && !ostalo) { ostalo = true; void film.ostatak(); }
    for (let i = 2; i < N - 1; i++) { const d = (T - PRVA) / KORAK - (i - 2); if (d > -1.7 && d < 2.6) sobaSlike(i); else if (d < -2.6 || d > 3.4) pustiSobu(i); }
    film.budi(T < PRVA + KORAK * 1.5);
    if (T > KRAJ - KORAK * 3) izlaz.pripremi();
    crtaj(); stigao();
    if (T !== cilj || otvor < 1) trazi();
    else { prije = slika = zbir = 0; if (dpr !== puni) { ostrina(1); trazi(); } }
  }
  let vani = false;
  const stigao = () => { const da = cilj >= KRAJ - 0.03; if (da !== vani) { vani = da; izlaz.stigao(da); } };
  const trazi = () => { if (!raf && vidljivo) raf = requestAnimationFrame(korak); };
  let gore = 0;
  function skrol() {
    const y = scrollY - gore;
    cilj = lim(y / vh, 0, KRAJ);
    const v = y < KRAJ * vh + 2; if (vidljivo && !v) { T = cilj; staro = ""; crtaj(); film.budi(false); for (let i = 2; i < N - 1; i++) pustiSobu(i); }
    vidljivo = v; stigao();
    if (T < 0) T = cilj;
    trazi();
  }
  film.naKadar = () => { staro = ""; trazi(); };
  const sve = () => { mjere(); gore = sekcija.offsetTop; skrol(); };
  izlaz.stigao(false); sve();
  document.fonts?.ready.then(() => { W = 0; sve(); });
  addEventListener("scroll", skrol, { passive: true, ...o });
  addEventListener("resize", sve, o);
  const cekaj = setTimeout(() => { if (!ostalo) { ostalo = true; void film.ostatak(); } }, 1200);

  const doT = (t: number, blago = true) => scrollTo({ top: gore + t * vh + 1, behavior: blago && Math.abs(cilj - t) < 3 ? "smooth" : "auto" });
  const meta = (i: number) => (i === 1 ? DO : PRVA + (i - 2) * KORAK + KAPIJA + 0.12);
  // prsten oko dugmeta koje je u fokusu ne vrijedi ako se dugme ne vidi: tastatura dovede i scenu
  sobe.forEach((s, i) => { if (i) s.opis?.addEventListener("focusin", (e) => { if ((e.target as Element).matches(":focus-visible") && Math.abs(cilj - meta(i)) > 0.5) doT(meta(i), false); }, o); });
  dugmad.forEach((d, i) => d.addEventListener("click", () => doT(meta(i + 1)), o));

  return {
    /** Zaglavlje ponovo uzme boju sobe kad se posjetilac vrati gore. */
    boja: () => { prozor = ""; staro = ""; trazi(); },
    idi(hash: string) {
      if (hash === "#radovi") doT(DO, false); else if (hash === "#jos") doT(KRAJ, false); else return false;
      return true;
    },
    kraj() { sobe.forEach((s) => s.opis?.classList.remove("sk")); tekst.classList.remove("sk"); kap.abort(); clearTimeout(cekaj); cancelAnimationFrame(raf); film.kraj(); sekcija.style.height = ""; },
  };
}
