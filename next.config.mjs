import { KANONSKI, SPOREDNI } from "./src/domeni.mjs";

const kanonskiHost = new URL(KANONSKI).host;

/** @type {import('next').NextConfig} */
const nextConfig = {
  reactStrictMode: true,
  // jedna stranica 404 za oba jezika: src/app/global-not-found.tsx
  experimental: { globalNotFound: true },

  /** Slike i kadrovi: dan bez pitanja, poslije toga se nova verzija povuče u pozadini. */
  async headers() {
    const dan = [{ key: "Cache-Control", value: "public, max-age=86400, stale-while-revalidate=2592000" }];
    return [
      ...["film", "kako", "ulica", "cijene", "mini", "radovi"].map((d) => ({ source: `/${d}/:put*`, headers: dan })),
      { source: "/:put*", headers: [{ key: "X-Content-Type-Options", value: "nosniff" }, { key: "Referrer-Policy", value: "strict-origin-when-cross-origin" }] },
    ];
  },

  /**
   * Trajno preusmjerenje sa sporednih domena na kanonski.
   * Vercel ovo obično odradi i sam ako je racan.cc postavljen kao
   * produkcijski domen — ovo je sigurnosna mreža ako se tamo nešto
   * pomjeri. `permanent: true` šalje 308, što Google tretira isto
   * kao 301: sav rejting se prenosi na novu adresu.
   */
  async redirects() {
    return SPOREDNI.filter((host) => host && host !== kanonskiHost).map(
      (host) => ({
        source: "/:staza*",
        has: [{ type: "host", value: host }],
        destination: `${KANONSKI}/:staza*`,
        permanent: true,
      }),
    );
  },
};

export default nextConfig;
