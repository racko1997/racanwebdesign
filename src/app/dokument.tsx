import type { Metadata, Viewport } from "next";
import type { ReactNode } from "react";
import { Analytics } from "@vercel/analytics/next";
import "@fontsource-variable/mona-sans/wdth.css";
import "@fontsource/young-serif/400.css";
import "@fontsource/italiana/400.css";
import "@fontsource-variable/big-shoulders/index.css";
import "@fontsource-variable/unbounded/index.css";
import "./stil.css";
import { cijene, site } from "@/site.config";
import type { Tekst } from "@/sadrzaj/nas";
import { Analitika } from "@/komponente/Analitika";
import { Pokret } from "@/komponente/Pokret";
import { Stranica } from "@/komponente/Stranica";

export const viewport: Viewport = { themeColor: "#101821", width: "device-width", initialScale: 1, viewportFit: "cover" };

export function metapodaci(t: Tekst): Metadata {
  const put = t.jezik === "nas" ? "/" : "/en";
  return {
    metadataBase: new URL(site.url),
    title: t.meta.naslov, description: t.meta.opis,
    applicationName: site.puniNaziv, authors: [{ name: "Stefan Racanović", url: site.url }],
    alternates: { canonical: put, languages: { bs: "/", hr: "/", sr: "/", en: "/en", "x-default": "/en" } },
    openGraph: { type: "website", url: put, siteName: site.puniNaziv, title: t.meta.naslov, description: t.meta.opis, locale: t.jezik === "nas" ? "bs_BA" : "en_GB", images: [{ url: t.jezik === "nas" ? "/og.jpg" : "/og-en.jpg", width: 1200, height: 630 }] },
    twitter: { card: "summary_large_image" },
    icons: { icon: "/ikona.svg", apple: "/ikona-180.png" },
    verification: { ...(site.googleVerifikacija ? { google: site.googleVerifikacija } : {}), ...(site.metaVerifikacija ? { other: { "facebook-domain-verification": site.metaVerifikacija } } : {}) },
  };
}

function podaci(t: Tekst) {
  const v = t.jezik === "nas" ? "km" : "eur";
  return {
    "@context": "https://schema.org",
    "@graph": [
      {
        "@type": "ProfessionalService", "@id": `${site.url}#studio`, name: site.puniNaziv, url: site.url, description: t.meta.opis,
        telephone: site.telefonMedj, email: site.email, image: `${site.url}/og.jpg`, founder: { "@type": "Person", name: "Stefan Racanović" },
        sameAs: [site.facebook], knowsLanguage: ["bs", "sr", "hr", "en"],
        makesOffer: t.cijene.paketi.map((p) => ({ "@type": "Offer", name: p.ime, description: p.za, priceSpecification: { "@type": "PriceSpecification", minPrice: cijene[p.id as "start"][v], priceCurrency: v === "km" ? "BAM" : "EUR" } })),
      },
      { "@type": "FAQPage", mainEntity: t.pitanja.lista.map(([q, a]) => ({ "@type": "Question", name: q, acceptedAnswer: { "@type": "Answer", text: a } })) },
    ],
  };
}

/**
 * Klasa "k" uključi pokret prije prvog crtanja, da se raspored ne pomjeri i da se ne učitaju slike za mirnu verziju.
 * Ako glavna skripta ne stigne za 8 sekundi, vrati se mirna verzija sa svim sadržajem.
 */
export const RANO = `(function(d,w){if(d.querySelector&&!w.matchMedia("(prefers-reduced-motion: reduce)").matches&&w.createImageBitmap&&w.CanvasRenderingContext2D&&"roundRect" in CanvasRenderingContext2D.prototype){d.documentElement.classList.add("k");setTimeout(function(){if(!w.racanRadi)d.documentElement.classList.remove("k")},8000)}})(document,window)`;

export function Dokument({ t, children }: { t: Tekst; children: ReactNode }) {
  return (
    <html lang={t.htmlLang} suppressHydrationWarning>
      <head><script dangerouslySetInnerHTML={{ __html: RANO }} /></head>
      <body>
        {children}
        <Analitika t={t.kolacic} privatnost={t.privatnost.put} />
        <Analytics />
      </body>
    </html>
  );
}
export const Strana = ({ t }: { t: Tekst }) => (
  <>
    <link rel="preload" as="fetch" crossOrigin="anonymous" href="/film/p/00.webp" media="(max-aspect-ratio: 19/20)" /><link rel="preload" as="fetch" crossOrigin="anonymous" href="/film/l/00.webp" media="(min-aspect-ratio: 19/20)" />
    <Stranica t={t} />
    <Pokret />
    <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(podaci(t)).replace(/</g, "\\u003c") }} />
  </>
);
