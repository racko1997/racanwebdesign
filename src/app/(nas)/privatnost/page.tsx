import type { Metadata } from "next";
import { Privatnost } from "@/komponente/Privatnost";
import { nas } from "@/sadrzaj/nas";
const p = nas.privatnost;
export const metadata: Metadata = { title: `${p.h1} | Racan Web Studio`, description: p.uvod, alternates: { canonical: p.put, languages: { bs: "/privatnost", en: "/en/privacy" } }, robots: { index: false, follow: true } };
export default function Page() { return <Privatnost t={nas} />; }
