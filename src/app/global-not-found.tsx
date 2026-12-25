import type { Metadata } from "next";
import "@fontsource-variable/mona-sans/wdth.css";
import "./stil.css";
import { Znak, lambda } from "@/komponente/Znak";

export const metadata: Metadata = { title: "Ova vrata ne vode nikud | Racan Web Studio", robots: { index: false } };

/** Pogrešna adresa: vrata iz logotipa su zatvorena, a svjetlo se vidi samo ispod njih. */
export default function NemaStranice() {
  return (
    <html lang="bs">
      <body>
        <main className="nema">
          <a className="nema-znak" href="/" aria-label="Racan Web Studio"><Znak /></a>
          <svg viewBox="560 -10 248 200" aria-hidden="true"><path d="M684 48L740 168H628Z" fill="#17222d" /><path d={lambda(684)} fill="#f2f5f4" /><path d="M630 166.500H738L742 170H626Z" fill="#fff3d6" /><path d="M626 170H742L772 190H596Z" fill="#fff3d6" opacity=".16" /></svg>
          <h1>Ova vrata ne vode nikud.</h1>
          <p>Adresa je pogrešna ili je stranica premještena. <span lang="en">This page does not exist.</span></p>
          <div className="dugmad"><a className="dugme puno" href="/"><span>Na početak</span></a><a className="dugme linija" href="/en" lang="en"><span>English</span></a></div>
        </main>
      </body>
    </html>
  );
}
