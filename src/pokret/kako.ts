import { Kadrovi, dva, pretapanje } from "./kadrovi";

const N = 57, PODLOGA = "#0d4038";
const lim = (v: number, a = 0, b = 1) => Math.min(b, Math.max(a, v));

/** Film "kako radim": skrol kroz korake gradi kuću. */
export function kako(sek: HTMLElement, put: string, signal: AbortSignal) {
  const scena = sek.querySelector<HTMLElement>("[data-kako-scena]")!, platno = scena.querySelector("canvas")!, c = platno.getContext("2d", { alpha: false })!;
  const koraci = [...sek.querySelector("ol")!.children] as HTMLElement[];
  let W = 0, H = 0, d = 1, T = -1, cilj = 0, raf = 0, prije = 0, mjesta: { y: number; h: number }[] = [], blizu = false, trazeno = false, faza = -1, pita: boolean | null = null;
  const niz = new Kadrovi((i) => `${put}kako/${dva(i)}.webp`, N, () => trazi(), 4, 8);

  function mjeri() {
    W = scena.clientWidth; H = scena.clientHeight; if (!W || !H) return;
    d = Math.min(devicePixelRatio || 1, 2, Math.sqrt(2.6e6 / (W * H)));
    const w = Math.round(W * d), h = Math.round(H * d); if (platno.width !== w || platno.height !== h) { platno.width = w; platno.height = h; }
    // na računaru scena stoji do kraja ekrana, pa posljednji korak završi dok je kuća još cijela na ekranu
    mjesta = koraci.map((k, i) => { const r = k.getBoundingClientRect(); return { y: r.top + scrollY, h: r.height - (i === koraci.length - 1 && innerWidth >= 1000 ? innerHeight * 0.5 : 0) }; });
    skrol(); trazi();
  }
  function crtaj() {
    niz.idi(T); c.setTransform(d, 0, 0, d, 0, 0); c.fillStyle = PODLOGA; c.fillRect(0, 0, W, H);
    const [a, b] = niz.oko(T); if (a < 0 && b < 0) return;
    const s = W < 700 || W / H > 1.15 ? Math.max(W, H) : Math.min(W, H) * 1.12, x = (W - s) / 2, y = (H - s) / 2 + (W / H > 1.15 ? s * 0.012 : 0);
    const crt = (i: number, al: number) => { c.globalAlpha = al; c.drawImage(niz.daj(i)!, x, y, s, s); c.globalAlpha = 1; };
    crt(a < 0 ? b : a, 1);
    if (a >= 0 && b > a && b - a < 9) { const t = pretapanje(a, b, T); if (t > 0) crt(b, t); }
  }
  function korak(t: number) {
    raf = 0; const dt = Math.min(0.05, prije ? (t - prije) / 1000 : 0.016); prije = t;
    T += (cilj - T) * (1 - Math.exp(-dt * 10)); if (Math.abs(cilj - T) < 0.02) T = cilj;
    crtaj(); if (T !== cilj) trazi(); else prije = 0;
  }
  function trazi() { if (!raf && blizu) raf = requestAnimationFrame(korak); }
  function skrol() {
    // red koji se čita: na telefonu ispod scene, na računaru sredina ekrana
    const red = scrollY + innerHeight * (innerWidth < 1000 ? 0.7 : 0.5); let f = 0;
    if (!mjesta.length) return;
    while (f < mjesta.length - 1 && red >= mjesta[f + 1].y) f++;
    const p = (f + lim((red - mjesta[f].y) / mjesta[f].h)) / mjesta.length;
    if (f !== faza) { faza = f; koraci.forEach((k, i) => k.classList.toggle("tu", i === f)); }
    const q = p < 0.165; if (q !== pita) { pita = q; sek.classList.toggle("pitaju", q); }
    cilj = Math.round(p * (N - 1)); if (T < 0) T = cilj;
    if (T !== cilj) trazi();
  }
  const io = new IntersectionObserver(([e]) => {
    blizu = e.isIntersecting; niz.budi(blizu);
    if (blizu) { if (!trazeno) { trazeno = true; void niz.sve(); } mjeri(); }
  }, { rootMargin: "160% 0px" });
  io.observe(sek);
  addEventListener("scroll", () => { if (blizu) skrol(); }, { passive: true, signal });
  signal.addEventListener("abort", () => { io.disconnect(); cancelAnimationFrame(raf); niz.kraj(); });
  return { mjeri: () => { if (blizu) mjeri(); } };
}
