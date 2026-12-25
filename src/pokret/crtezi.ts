/** Sitni crteži koje platno koristi više puta. Pripreme se jednom, pa se samo lijepe. */
const platno = (w: number, h: number) => { const c = document.createElement("canvas"); c.width = w; c.height = h; return c; };
const gl = (a: number, b: number, x: number) => { const t = Math.min(1, Math.max(0, (x - a) / (b - a))); return t * t * (3 - 2 * t); };

function tacke(w: number, h: number, boja: [number, number, number], f: (u: number, v: number) => number) {
  const c = platno(w, h), x = c.getContext("2d")!, im = x.createImageData(w, h);
  for (let j = 0, k = 0; j < h; j++) for (let i = 0; i < w; i++, k += 4) {
    im.data[k] = boja[0]; im.data[k + 1] = boja[1]; im.data[k + 2] = boja[2];
    im.data[k + 3] = Math.max(0, Math.min(255, f((i + 0.5) / w, (j + 0.5) / h) * 255 + (Math.random() - 0.5) * 2.4));
  }
  x.putImageData(im, 0, 0);
  return c;
}
/** Svjetlo iz vrata po podu: 600 x 300 jedinica, izvor na sredini gornje ivice, širok 112. */
export const svjetlo = () => tacke(260, 200, [236, 247, 242], (u, v) => {
  const x = Math.abs(u - 0.5) * 600, y = v * 300, rub = 56 + y * 0.6, mek = 3 + y * 0.3;
  return (1 - gl(rub - mek, rub + mek * 0.6, x)) * (0.82 * Math.exp(-y / 95) + 0.15) * Math.pow(1 - v, 0.7);
});
/** Sjenka čovjeka u svjetlu: 100 x 160 jedinica. */
export const sjenka = () => tacke(64, 96, [12, 19, 27], (u, v) => {
  const x = Math.abs(u - 0.5) * 100, y = v * 160, rub = 7 + y * 0.17, mek = 1.5 + y * 0.09;
  return (1 - gl(rub - mek, rub + mek, x)) * 0.78 * Math.pow(1 - v, 1.1);
});
/** Meka sjena ispod telefona, za širi ekran. */
export const mekaSjena = () => tacke(96, 160, [0, 0, 0], (u, v) => {
  const dx = Math.max(0, Math.abs(u - 0.5) - 0.26) / 0.24, dy = Math.max(0, Math.abs(v - 0.5) - 0.32) / 0.18;
  return 0.5 * (1 - gl(0, 1, Math.hypot(dx, dy)));
});
