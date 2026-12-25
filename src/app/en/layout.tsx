import type { ReactNode } from "react";
import { Dokument, metapodaci } from "@/app/dokument";
import { en } from "@/sadrzaj/en";
export { viewport } from "@/app/dokument";
export const metadata = metapodaci(en);
export default function Layout({ children }: { children: ReactNode }) { return <Dokument t={en}>{children}</Dokument>; }
