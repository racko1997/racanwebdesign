import { KANONSKI } from "./domeni.mjs";

/**
 * JEDINO MJESTO ZA KONTAKT, KLJUČEVE I CIJENE.
 * Tekstovi su u src/sadrzaj/nas.ts i src/sadrzaj/en.ts, radovi u src/sadrzaj/radovi.ts.
 */
export const site = {
  naziv: "Racan",
  puniNaziv: "Racan Web Studio",
  url: KANONSKI,

  telefon: "066 168 704",
  telefonMedj: "+387 66 168 704",
  /** Isti broj bez razmaka i bez +, za Viber i WhatsApp. */
  telefonRaw: "38766168704",
  email: "racanwebdesign@gmail.com",
  facebook: "https://www.facebook.com/share/1HYsG49sD3/",

  /** Forma: web3forms.com */
  web3formsKey: "12e64632-2aec-43e0-b939-0bb18bb4f66b",
  /** Meta piksel se pali tek kad posjetilac pristane. Prazno = nema ni piksela ni trake. */
  metaPixelId: "919096797930496",
  metaVerifikacija: "6jrphc2g1l9b16bjfxhzpvjm2o50cx",
  googleVerifikacija: "",
};

/** Cijene u KM i EUR. Kalkulator, strukturirani podaci i pitanja čitaju odavde. */
export const cijene = {
  start: { km: 450, eur: 230 },
  business: { km: 790, eur: 400 },
  webshop: { km: 1290, eur: 660 },
  jezik: { km: 120, eur: 60 },
  zakazivanje: { km: 180, eur: 90 },
  google: { km: 60, eur: 30 },
  odrzavanje: { km: 30, eur: 15 },
} as const;
