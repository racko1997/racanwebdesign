"use client";
import { useEffect, useState } from "react";
import Script from "next/script";
import { site } from "@/site.config";

const KLJUC = "racan-pristanak";

/** Meta piksel se učita samo ako posjetilac klikne na pristanak. Vercel Analytics ne koristi kolačiće. */
export function Analitika({ t, privatnost }: { t: { tekst: string; ne: string; da: string; vise: string }; privatnost: string }) {
  const [s, setS] = useState<"" | "pitaj" | "da" | "ne">("");
  useEffect(() => {
    if (!site.metaPixelId) return setS("ne");
    let v: string | null = null;
    try { v = localStorage.getItem(KLJUC); } catch {}
    if (v === "da" || v === "ne") return setS(v);
    // Pitanje stoji samo uz "O meni" i česta pitanja. Radove, cijene, film i kontakte nikad ne pokriva.
    const od = document.querySelector(".omeni"), kraj = document.querySelector("#kontakt"); if (!od || !kraj) return;
    const f = () => setS((p) => {
      if (p === "da" || p === "ne") return p;
      return od.getBoundingClientRect().top < innerHeight * 0.5 && kraj.getBoundingClientRect().top > innerHeight * 0.9 ? "pitaj" : "";
    });
    addEventListener("scroll", f, { passive: true });
    return () => removeEventListener("scroll", f);
  }, []);
  // stranica o privatnosti može ponovo otvoriti izbor
  useEffect(() => { const f = () => { try { localStorage.removeItem(KLJUC); } catch {} setS("pitaj"); }; addEventListener("racan-pristanak", f); return () => removeEventListener("racan-pristanak", f); }, []);
  const odluci = (v: "da" | "ne") => { try { localStorage.setItem(KLJUC, v); } catch {} setS(v); };
  if (s === "da")
    return (
      <Script id="meta-pixel" strategy="afterInteractive">
        {`!function(f,b,e,v,n,t,s){if(f.fbq)return;n=f.fbq=function(){n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)};if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';n.queue=[];t=b.createElement(e);t.async=!0;t.src=v;s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}(window,document,'script','https://connect.facebook.net/en_US/fbevents.js');fbq('init','${site.metaPixelId}');fbq('track','PageView');`}
      </Script>
    );
  if (s !== "pitaj") return null;
  return (
    <div className="kolacic" role="region" aria-label="Cookie">
      <p>{t.tekst} <a href={privatnost}>{t.vise}</a></p>
      <div><button type="button" onClick={() => odluci("ne")}>{t.ne}</button><button type="button" onClick={() => odluci("da")}>{t.da}</button></div>
    </div>
  );
}

export function prijaviUpit() {
  const fbq = (window as unknown as { fbq?: (...a: unknown[]) => void }).fbq;
  if (fbq) fbq("track", "Lead");
}
