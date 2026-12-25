import { Kadrovi, dva } from "./kadrovi";

const MJESTO: Record<string, number> = { start: 0, business: 8, webshop: 16 };

/** Maketa u cijenama: kuća izraste do veličine izabranog paketa. */
export function maketa(sek: HTMLElement, put: string, mirno: boolean, signal: AbortSignal) {
  const platno = sek.querySelector<HTMLCanvasElement>("[data-maketa]")!, c = platno.getContext("2d")!, osnova = sek.querySelector<HTMLElement>("[data-maketa-osnova]")!;
  let sad = 8, cilj = 8, raf = 0, prije = 0, blizu = false, trazeno = false, nacrtan = -1;
  const niz = new Kadrovi((i) => `${put}cijene/${dva(i)}.webp`, 17, () => { nacrtan = -1; crtaj(); }, 17, 0);
  function crtaj() {
    const f = Math.round(sad); niz.idi(f);
    const [a, b] = niz.oko(f), i = a < 0 ? b : b < 0 ? a : f - a <= b - f ? a : b;
    if (i < 0 || i === nacrtan) return; nacrtan = i;
    c.clearRect(0, 0, platno.width, platno.height); c.drawImage(niz.daj(i)!, 0, 0, platno.width, platno.height);
    platno.style.visibility = "visible"; osnova.style.visibility = "hidden";
  }
  function korak(t: number) {
    raf = 0; const dt = Math.min(0.05, prije ? (t - prije) / 1000 : 0.016); prije = t;
    const v = 19 * dt; sad = Math.abs(cilj - sad) <= v ? cilj : sad + Math.sign(cilj - sad) * v; crtaj();
    if (sad !== cilj) raf = requestAnimationFrame(korak); else prije = 0;
  }
  const io = new IntersectionObserver(([e]) => {
    blizu = e.isIntersecting; niz.budi(blizu); nacrtan = -1;
    if (blizu && !trazeno) { trazeno = true; void niz.sve([8, 1], 5); } else if (blizu) crtaj();
  }, { rootMargin: "120% 0px" });
  io.observe(sek);
  signal.addEventListener("abort", () => { io.disconnect(); cancelAnimationFrame(raf); niz.kraj(); });
  return (paket: string) => { cilj = MJESTO[paket] ?? 8; if (mirno || !blizu) { sad = cilj; crtaj(); } else if (!raf) raf = requestAnimationFrame(korak); };
}
