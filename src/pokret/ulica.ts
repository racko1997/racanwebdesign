import type { Izlaz } from "./hodnik";

/**
 * Ulica: ostali radovi su kuće u nizu, noću. Na telefonu se niz prevlači prstom.
 * Na računaru skrol vodi pogled niz ulicu, a svaka kuća se upali kad joj priđete.
 */
export function ulica(sek: HTMLElement, mirno: boolean, signal: AbortSignal): Izlaz {
  const o = { signal }, traka = sek.querySelector<HTMLElement>("[data-ulica-traka]")!, ul = sek.querySelector("ul")!, kuce = [...ul.children] as HTMLElement[];
  const ugasene = kuce.map((k) => k.querySelector<HTMLImageElement>("[data-ugaseno]")!);
  let put = 0, x = 0, cilj = 0, raf = 0, prije = 0, gore = 0, siroko = false, stigla = false, spremno = false;
  let mjesta: { im: HTMLImageElement; x: number; y: number; w: number; h: number }[] = [], sredine: number[] = [];

  const oznake = [...sek.querySelectorAll("[data-ulica-tacke] svg")];
  const ovdje = (k: HTMLElement | null) => { kuce.forEach((q) => q.classList.toggle("tu", q === k)); if (k) oznake.forEach((s, i) => s.classList.toggle("tu", kuce[i] === k)); };
  /** Dok je posjetilac u hodniku, na ulici je mrak. */
  const moze = () => stigla || !document.documentElement.classList.contains("k");
  const pali = (k: HTMLElement) => { if (moze()) k.classList.add("pali"); };

  function mjeri() {
    siroko = !mirno && innerWidth >= 1000 && innerWidth > innerHeight;
    sek.classList.toggle("vodi", siroko);
    if (siroko) {
      traka.style.transform = "none";
      put = Math.max(0, traka.scrollWidth - sek.clientWidth);
      sek.style.height = put ? `calc(100svh + ${put}px)` : "";
    } else { put = 0; sek.style.height = traka.style.transform = ""; }
    const s = sek.getBoundingClientRect(); gore = s.top + scrollY;
    mjesta = ugasene.map((im) => { const r = im.getBoundingClientRect(); return { im, x: r.left - s.left + ul.scrollLeft, y: r.top - s.top, w: r.width, h: r.height }; });
    sredine = mjesta.map((m) => m.x + m.w / 2);
    postavi(); skrol();
  }
  function postavi() {
    if (!siroko) return;
    traka.style.transform = `translate3d(${-x.toFixed(1)}px,0,0)`;
    if (!moze()) return;
    const W = innerWidth; let naj = -1, d0 = 1e9;
    sredine.forEach((m, i) => {
      const na = m - x; if (na < W * 0.86) pali(kuce[i]);
      const d = Math.abs(na - W * 0.56); if (d < d0) { d0 = d; naj = i; }
    });
    if (!ul.matches(":hover")) ovdje(kuce[naj]);
  }
  function korak(t: number) {
    raf = 0; const dt = Math.min(0.05, prije ? (t - prije) / 1000 : 0.016); prije = t;
    x += (cilj - x) * (1 - Math.exp(-dt * 11)); if (Math.abs(cilj - x) < 0.3) x = cilj;
    postavi();
    if (x !== cilj) raf = requestAnimationFrame(korak); else prije = 0;
  }
  function skrol() {
    if (!siroko) return;
    cilj = Math.min(put, Math.max(0, scrollY - gore));
    if (cilj !== x && !raf) raf = requestAnimationFrame(korak);
  }
  addEventListener("scroll", skrol, { passive: true, ...o });

  // telefon: upali se kuća koja dođe u sredinu
  let sredina = kuce[0];
  const oko = new IntersectionObserver((e) => { if (!siroko) e.forEach((q) => { if (q.isIntersecting) { sredina = q.target as HTMLElement; if (moze()) ovdje(sredina); pali(sredina); } }); }, { rootMargin: "0px -46% 0px -46%" });
  kuce.forEach((k) => {
    oko.observe(k);
    k.addEventListener("pointerenter", (e) => { if (e.pointerType === "mouse") { ovdje(k); pali(k); } }, o);
    k.addEventListener("focusin", () => {
      pali(k); ovdje(k); if (!siroko || !k.querySelector(":focus-visible")) return;
      scrollTo({ top: gore + Math.min(put, Math.max(0, sredine[kuce.indexOf(k)] - innerWidth / 2)), behavior: "auto" });
    }, o);
  });
  signal.addEventListener("abort", () => { oko.disconnect(); cancelAnimationFrame(raf); sek.style.height = traka.style.transform = ""; });
  if (mirno) kuce.forEach(pali);

  return {
    mjeri,
    pripremi() { if (spremno) return; spremno = true; sek.querySelectorAll("img").forEach((i) => { i.loading = "eager"; }); },
    crtaj(c, W) {
      for (const m of mjesta) if (m.x < W * 1.2 && m.im.complete && m.im.naturalWidth) c.drawImage(m.im, m.x, m.y, m.w, m.h);
    },
    stigao(da) { stigla = da; sek.classList.toggle("ceka", !da); sek.classList.toggle("stigla", da); if (!da) return; if (siroko) postavi(); else setTimeout(() => { ovdje(sredina); pali(sredina); }, 260); },
  };
}
