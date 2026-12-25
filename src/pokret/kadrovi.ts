/**
 * Niz kadrova. Fajlovi se preuzmu jednom, a dekodiraju se u pozadini i samo oko mjesta
 * koje se upravo gleda. Zato crtanje nikad ne čeka na sliku, a telefon ne drži sve u memoriji.
 */
export class Kadrovi {
  private fajl: (Blob | null)[];
  private slike = new Map<number, ImageBitmap>();
  private radi = new Set<number>();
  private ziv = true;
  private budan = true;
  private gdje = 0;

  /** kostur: svaki koji kadar ostaje dekodiran i kad je daleko, da brz skrol uvijek ima šta pokazati. */
  constructor(private put: (i: number) => string, readonly n: number, private naKadar: (i: number) => void, private okolo = 3, private kostur = 8) {
    this.fajl = Array(n).fill(null);
  }
  async preuzmi(i: number) {
    if (this.fajl[i] || !this.ziv) return;
    try {
      const o = await fetch(this.put(i)); if (!o.ok) return;
      const b = await o.blob(); if (!this.ziv) return;
      this.fajl[i] = b; this.dekodiraj();
    } catch { /* bez ovog kadra scena i dalje radi */ }
  }
  /** Prvo rijetki kadrovi preko cijele dužine, pa gušći. */
  async sve(koraci = [8, 4, 2, 1], paralelno = 6) {
    const red: number[] = [];
    for (const k of koraci) for (let i = 0; i < this.n; i += k) if (!red.includes(i)) red.push(i);
    if (red.indexOf(this.n - 1) > 2) { red.splice(red.indexOf(this.n - 1), 1); red.splice(2, 0, this.n - 1); }
    const radnik = async () => { for (let i = red.shift(); i !== undefined && this.ziv; i = red.shift()) await this.preuzmi(i); };
    await Promise.all(Array.from({ length: paralelno }, radnik));
  }
  private zelje() {
    const i = Math.floor(this.gdje), z = [i, i + 1];
    for (let k = 1; k <= this.okolo; k++) z.push(i + 1 + k, i - k);
    if (this.kostur) { for (let j = 0; j < this.n; j += this.kostur) z.push(j); z.push(this.n - 1); }
    return z.filter((j, a) => j >= 0 && j < this.n && z.indexOf(j) === a);
  }
  private dekodiraj() {
    if (!this.budan || !this.ziv) return;
    const z = this.zelje();
    for (const [i, s] of this.slike) if (!z.includes(i) && Math.abs(i - this.gdje) > this.okolo + 3) { s.close(); this.slike.delete(i); }
    for (const i of z) {
      if (this.radi.size >= 3) break;
      const b = this.fajl[i];
      if (!b || this.slike.has(i) || this.radi.has(i)) continue;
      this.radi.add(i);
      createImageBitmap(b).then((s) => {
        this.radi.delete(i);
        if (!this.ziv || !this.budan) { s.close(); return; }
        this.slike.set(i, s);
        if (Math.abs(i - this.gdje) < 9) this.naKadar(i);
        this.dekodiraj();
      }).catch(() => { this.radi.delete(i); });
    }
  }
  idi(f: number) {
    const novo = Math.floor(f) !== Math.floor(this.gdje); this.gdje = f;
    if (novo) this.dekodiraj();
  }
  daj(i: number) { return this.slike.get(i); }
  /** Najbliži spremni kadrovi ispod i iznad mjesta f. -1 ako ga nema. */
  oko(f: number): [number, number] {
    let a = -1, b = -1;
    for (let i = Math.min(this.n - 1, Math.floor(f)); i >= 0; i--) if (this.slike.has(i)) { a = i; break; }
    for (let i = Math.max(0, Math.ceil(f)); i < this.n; i++) if (this.slike.has(i)) { b = i; break; }
    return [a, b];
  }
  /** Kad scena ode sa ekrana, slike se izbace iz memorije. Fajlovi ostaju, pa se vrate odmah. */
  budi(da: boolean) {
    if (da === this.budan) return; this.budan = da;
    if (da) this.dekodiraj(); else { this.slike.forEach((s) => s.close()); this.slike.clear(); }
  }
  kraj() { this.ziv = false; this.slike.forEach((s) => s.close()); this.slike.clear(); }
}

/** Dva susjedna kadra se pretope, i to samo u sredini puta između njih, da slika ostane oštra. */
export const pretapanje = (a: number, b: number, f: number) => {
  if (b <= a) return 0;
  const t = Math.min(1, Math.max(0, ((f - a) / (b - a) - 0.25) / 0.5));
  return t * t * (3 - 2 * t);
};
export const dva = (i: number) => String(i).padStart(2, "0");
