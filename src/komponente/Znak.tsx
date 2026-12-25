/** Logotip kao vektor, precrtan sa postojećeg znaka. Λ na 260 i 684, visina 168. */
export const SLOVA = {
  R: "M4 4H72A46.500 46.500 0 0 1 77 97.200L66 104 120 168H96L28 86H72A32 32 0 0 0 72 22H4Z",
  C: "M544.500 32.500A87 87 0 1 0 544.500 139.500L530 127A68 68 0 1 1 530 45Z",
  N: "M828 0 942 122V4H960V170L846 48V168H828Z",
};
export const lambda = (x: number) =>
  `M${x} 0L${x + 80} 168H${x + 56}L${x} 48L${x - 56} 168H${x - 80}Z`;

export function Slova() {
  return (
    <>
      <path d={SLOVA.R} /><path d={lambda(260)} /><path d={SLOVA.C} /><path d={lambda(684)} /><path d={SLOVA.N} />
    </>
  );
}
export function Znak({ className }: { className?: string }) {
  return (
    <svg className={className} viewBox="0 -2 964 174" fill="currentColor" role="img" aria-label="Racan"><Slova /></svg>
  );
}
