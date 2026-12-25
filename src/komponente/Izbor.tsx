"use client";
/** Ponovo otvori pitanje o Facebook kolačiću. */
export function Izbor({ children }: { children: string }) {
  return <button type="button" className="dugme linija" onClick={() => dispatchEvent(new Event("racan-pristanak"))}><span>{children}</span></button>;
}
