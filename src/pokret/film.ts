import { film } from "./film-podaci";
import { Kadrovi, dva, pretapanje } from "./kadrovi";

type M = { k: number; x: number; y: number };

/** Uvodni film. Između dva kadra slika se uveća tačno onoliko koliko se kamera pomjerila. */
export class Film {
  private v: "l" | "p" | "" = "";
  private niz: Kadrovi | null = null;
  spreman = false;
  naKadar: () => void = () => {};
  constructor(private put: string) {}

  get d() { return film[this.v || "l"]; }

  postavi(uspravno: boolean) {
    const v = uspravno ? "p" : "l";
    if (v === this.v) return;
    this.niz?.kraj(); this.v = v; this.spreman = false;
    this.niz = new Kadrovi((i) => `${this.put}/${v}/${dva(i)}.webp`, film[v].n, (i) => { if (!i) this.spreman = true; this.naKadar(); });
    void this.niz.preuzmi(0);
  }
  ostatak() { return this.niz?.sve(); }
  budi(da: boolean) { this.niz?.budi(da); }

  /** Napredak 0 do 1 u broj kadra, tako da brzina kretanja ostane jednaka. */
  kadar(q: number) {
    const g = this.d.g as readonly number[];
    let i = 0; while (i < g.length - 2 && g[i + 1] < q) i++;
    return i + Math.min(1, Math.max(0, (q - g[i]) / (g[i + 1] - g[i] || 1)));
  }
  /** Pomak slike od kadra a do trenutka f. Radi u oba smjera. */
  private pomak(a: number, f: number): M {
    const { w, h, p } = this.d, m: M = { k: 1, x: 0, y: 0 };
    const dodaj = (i: number, u: number) => {
      const [s, tx, ty] = p[i], fx = (tx * w) / (1 - s), fy = (ty * h) / (1 - s), k = Math.pow(s, u);
      m.x = k * m.x + fx * (1 - k); m.y = k * m.y + fy * (1 - k); m.k *= k;
    };
    if (f >= a) { let i = a; while (i + 1 <= f) dodaj(i++, 1); if (f > i) dodaj(i, f - i); }
    else { let i = a; while (i - 1 >= f) dodaj(--i, -1); if (f < i) dodaj(i - 1, f - i); }
    return m;
  }
  /** s, ox, oy: gdje na platnu stoji kadar. */
  crtaj(c: CanvasRenderingContext2D, f: number, s: number, ox: number, oy: number) {
    const { w, h } = this.d, niz = this.niz;
    if (!niz) return false;
    niz.idi(f);
    const [a, b] = niz.oko(f);
    if (a < 0) return false;
    const crt = (i: number, al: number) => {
      const m = this.pomak(i, f);
      c.globalAlpha = al;
      c.drawImage(niz.daj(i)!, ox + s * m.x, oy + s * m.y, s * w * m.k, s * h * m.k);
    };
    crt(a, 1);
    if (b > a && b - a < 9) { const t = pretapanje(a, b, f); if (t > 0) crt(b, t); }
    c.globalAlpha = 1;
    return true;
  }
  kraj() { this.niz?.kraj(); this.niz = null; this.v = ""; }
}
