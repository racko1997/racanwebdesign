import type { ReactNode } from "react";
import { Dokument, metapodaci } from "@/app/dokument";
import { nas } from "@/sadrzaj/nas";
export { viewport } from "@/app/dokument";
export const metadata = metapodaci(nas);
export default function Layout({ children }: { children: ReactNode }) { return <Dokument t={nas}>{children}</Dokument>; }
