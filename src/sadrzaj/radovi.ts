/**
 * RADOVI
 * status "klijent" SAMO za sajt koji je stvarno naručen. Sve ostalo je "koncept" ili "moje".
 * Slike: public/radovi/{slika}-d.webp (računar) i {slika}-m.webp (telefon).
 * Ako rad ima manju verziju za scenu, to su -dp i -mp.
 */
export type Dva = { nas: string; en: string };
export type Rad = {
  slug: string;
  naziv: Dva;
  vrsta: Dva;
  status: "klijent" | "koncept" | "moje";
  opis: Dva;
  sadrzi: { nas: string[]; en: string[] };
  link?: string;
  /** Radni primjer koji živi na ovom sajtu i otvara se u pregledniku. */
  ugradi?: string;
  slika: string;
  slikaEn?: string;
  /** Ima li snimak telefona. */
  telefon?: boolean;
  /** Umjesto snimka stranice: niz slika. */
  galerija?: string[];
  /** Kuća u ulici. Bez ovoga se traži public/ulica/{slika}-on.webp. Novi rad može uzeti gotovu kuću sa praznom tablom. */
  zgrada?: "restoran" | "salon" | "smjestaj" | "servis" | "prodavnica";
  boja: string;
  tekst: string;
  znak: string;
};

export const sobe: Rad[] = [
  {
    slug: "vidra",
    naziv: { nas: "Vidra, kuća na viru", en: "Vidra, a house on the water" },
    vrsta: { nas: "Izdavanje kuće za odmor", en: "Holiday home rental" },
    status: "koncept",
    opis: {
      nas: "Ova kuća ne postoji. Sajt za nju postoji: skrolom uđete kroz vrata, obiđete sobe i izaberete datume.",
      en: "This house does not exist. Its website does: you scroll in through the door, walk the rooms and pick your dates.",
    },
    sadrzi: {
      nas: ["Film kroz kuću koji vodite skrolom", "Kuća rastavljena po spratovima", "Četiri godišnja doba", "Kalendar slobodnih datuma", "Dva jezika"],
      en: ["A film through the house, driven by scroll", "The house taken apart floor by floor", "Four seasons", "Calendar of free dates", "Two languages"],
    },
    link: "https://vidra-black.vercel.app/",
    slika: "vidra",
    galerija: ["vidra-hero", "vidra-dnevni", "vidra-proljece", "vidra-ljeto", "vidra-jesen", "vidra-zima", "vidra-noc"],
    boja: "#0d4038", tekst: "#ffffff", znak: "#e9f1ee",
  },
  {
    slug: "valmera",
    naziv: { nas: "Valmera", en: "Valmera" },
    vrsta: { nas: "Prodaja stanova", en: "Apartments for sale" },
    status: "koncept",
    opis: {
      nas: "Izmišljena zgrada na moru. Kupac izabere stan na fasadi, otvori tlocrt i prošeta kroz njega u 3D, prije nego što je zgrada gotova.",
      en: "A made-up building by the sea. Buyers pick a flat on the facade, open the floor plan and walk through it in 3D before the building is finished.",
    },
    sadrzi: {
      nas: ["3D šetnja kroz četiri stana", "Zgrada koju okrećete prstom", "Izbor stana na fasadi", "Tlocrti sa kvadraturom", "Slobodno, rezervisano, prodato"],
      en: ["3D walk through four flats", "A building you turn with your finger", "Pick a flat on the facade", "Floor plans with areas", "Available, reserved, sold"],
    },
    link: "https://valmera-ten.vercel.app/",
    slika: "valmera", telefon: true,
    boja: "#0c1c22", tekst: "#f6efe4", znak: "#e8b476",
  },
  {
    slug: "nutricionista-marija-dereh",
    naziv: { nas: "Nutricionista Marija Dereh", en: "Marija Dereh, nutritionist" },
    vrsta: { nas: "Ordinacija sa zakazivanjem", en: "Practice with online booking" },
    status: "klijent",
    opis: {
      nas: "Sajt privatne ordinacije. Pacijent vidi usluge i prostor, izabere termin i zakaže ga sam, bez poziva.",
      en: "Website for a private practice. Patients see the services and the space, choose a slot and book it themselves, no call needed.",
    },
    sadrzi: {
      nas: ["Zakazivanje termina na sajtu", "Usluge i način rada", "Galerija ordinacije", "Kontakt i lokacija"],
      en: ["Booking on the site", "Services and approach", "Gallery of the practice", "Contact and location"],
    },
    link: "https://nutricionistamarijadereh.com/",
    slika: "nutricionista", telefon: true,
    boja: "#0a5c43", tekst: "#e6fbf0", znak: "#7fe3b6",
  },
  {
    slug: "fuga",
    naziv: { nas: "Fuga", en: "Fuga" },
    vrsta: { nas: "Kuhinje po mjeri", en: "Made-to-measure kitchens" },
    status: "koncept",
    opis: {
      nas: "Izmišljena radionica kuhinja. Na skrol se kuhinja sastavi pred vama, a onda izaberete boju, unesete dužinu zida i vidite okvirnu cijenu.",
      en: "A made-up kitchen workshop. Scroll and the kitchen builds itself, then you pick a colour, set your wall length and see a rough price.",
    },
    sadrzi: {
      nas: ["Film sastavljanja kuhinje na skrol", "Šest boja, dan i veče", "Crtanje kuhinje po dužini zida", "Okvirna cijena odmah", "Upit sa mjerama"],
      en: ["Kitchen assembly film, driven by scroll", "Six colours, day and evening", "Kitchen drawn to your wall length", "Rough price on the spot", "Enquiry with your measurements"],
    },
    link: "https://fuga-eight.vercel.app/",
    slika: "fuga", telefon: true,
    boja: "#4a0f19", tekst: "#f7e4dc", znak: "#f7e4dc",
  },
  {
    slug: "magicni-magnet",
    naziv: { nas: "Magični Magnet", en: "Magični Magnet" },
    vrsta: { nas: "Webshop", en: "Online shop" },
    status: "klijent",
    opis: {
      nas: "Prodaja magneta sa vašom slikom i pjesmom. Kupac pošalje fotografiju, izabere količinu i naruči. Narudžba stiže na mail.",
      en: "A shop for magnets with your photo and song. The buyer uploads a picture, picks a quantity and orders. The order lands in the inbox.",
    },
    sadrzi: {
      nas: ["Narudžba sa slanjem fotografije", "Količinski popusti", "Video proizvoda", "Plaćanje pouzećem"],
      en: ["Ordering with photo upload", "Quantity discounts", "Product video", "Cash on delivery"],
    },
    link: "https://magicnimagnet.com/",
    slika: "magnet", telefon: true,
    boja: "#d91a42", tekst: "#ffffff", znak: "#7a0a26",
  },
  {
    slug: "stanica",
    naziv: { nas: "Stanica", en: "Stanica" },
    vrsta: { nas: "Restoran i apartmani", en: "Restaurant and rooms" },
    status: "koncept",
    opis: {
      nas: "Restoran i prenoćište na istom sajtu. Gladan gost i umoran gost idu svako svojim putem, svako do svoje rezervacije.",
      en: "A restaurant and rooms on one site. The hungry guest and the tired guest each take their own path to a booking.",
    },
    sadrzi: {
      nas: ["Restoran i sobe odvojeno", "Ponuda kuhinje", "Galerija soba", "Poziv u jedan dodir", "Lokacija i radno vrijeme"],
      en: ["Restaurant and rooms kept apart", "What the kitchen serves", "Room gallery", "One-tap call", "Location and hours"],
    },
    slika: "stanica", telefon: true,
    boja: "#dbe64c", tekst: "#14302b", znak: "#14302b",
  },
  {
    slug: "kazamat",
    naziv: { nas: "Kazamat", en: "Kazamat" },
    vrsta: { nas: "Restoran u tvrđavi", en: "Restaurant in a fortress" },
    status: "koncept",
    opis: {
      nas: "Prijedlog novog sajta za restoran u Kastelu. Atmosferu nose fotografije, a jelovnik i rezervacija su stalno na dohvat ruke.",
      en: "A proposed new site for a restaurant inside the Kastel fortress. Photography carries the mood; menu and booking stay within reach.",
    },
    sadrzi: {
      nas: ["Jelovnik i vinska karta", "Rezervacija stola", "Galerija prostora i jela", "Priča o mjestu"],
      en: ["Menu and wine list", "Table booking", "Gallery of rooms and dishes", "Story of the place"],
    },
    link: "https://restoran-kazamat.vercel.app/",
    slika: "kazamat", telefon: true,
    boja: "#1b1410", tekst: "#f6ead7", znak: "#d9a441",
  },
];

export const jos: Rad[] = [
  {
    slug: "rokovnik",
    naziv: { nas: "Rokovnik", en: "Rokovnik" },
    vrsta: { nas: "Aplikacija za salone", en: "App for salons" },
    status: "moje",
    opis: {
      nas: "Kalendar, smjene i online zakazivanje za frizerske i kozmetičke salone. Klijent zakaže preko linka, a termin se odmah vidi u kalendaru.",
      en: "Calendar, shifts and online booking for hair and beauty salons. Clients book through a link and the slot shows up in the calendar at once.",
    },
    sadrzi: {
      nas: ["Kalendar za cijeli salon", "Online zakazivanje preko linka", "Automatski odgovori klijentima", "Izvještaji o prometu", "Radi kao aplikacija na telefonu"],
      en: ["Calendar for the whole salon", "Online booking through a link", "Automatic replies to clients", "Revenue reports", "Installs as a phone app"],
    },
    link: "https://rokovnikapp.com/",
    slika: "rokovnik", boja: "#b0194e", tekst: "#ffffff", znak: "#ffffff",
  },
  {
    slug: "tri-jove",
    naziv: { nas: "Tri jove", en: "Tri jove" },
    vrsta: { nas: "Izdavanje tri kuće", en: "Three rental houses" },
    status: "koncept",
    opis: {
      nas: "Primjer sajta za kuće na rijeci. Imanje je izmišljeno, a sajt radi: probajte kalendar, plan imanja i jezike.",
      en: "A sample site for houses on a river. The property is made up, the site works: try the calendar, the site plan and the languages.",
    },
    sadrzi: {
      nas: ["Kalendar po kućama", "Plan imanja iz zraka", "Upit sa izabranim datumima", "Tri jezika"],
      en: ["Calendar for each house", "Site plan from above", "Enquiry with your dates filled in", "Three languages"],
    },
    ugradi: "/koncept/tri-jove/index.html",
    slika: "jove", slikaEn: "jove-en", telefon: true, boja: "#0f2a22", tekst: "#ffffff", znak: "#c8202c",
  },
  {
    slug: "zlatibor",
    naziv: { nas: "Zlatibor", en: "Zlatibor" },
    vrsta: { nas: "Restoran sa jelovnikom", en: "Restaurant with full menu" },
    status: "koncept",
    opis: {
      nas: "Cijeli jelovnik sa cijenama, čitljiv na telefonu. Bez PDF-a koji se mora zumirati.",
      en: "The whole menu with prices, readable on a phone. No PDF to pinch and zoom.",
    },
    sadrzi: {
      nas: ["Kompletan jelovnik sa cijenama", "Karta pića", "Muzika uživo i najave", "Dostava", "Mapa i kontakt"],
      en: ["Full menu with prices", "Drinks list", "Live music and events", "Delivery", "Map and contact"],
    },
    link: "https://restoran-zlatibor.vercel.app/",
    slika: "zlatibor", zgrada: "restoran", telefon: true,
    boja: "#dcc791", tekst: "#1d1707", znak: "#1d1707",
  },
  {
    slug: "useljivo",
    naziv: { nas: "Useljivo", en: "Useljivo" },
    vrsta: { nas: "Portal za nekretnine", en: "Property portal" },
    status: "moje",
    opis: {
      nas: "Pretraga nekretnina svojim riječima. Napišete šta tražite, a sistem prati ponudu i javi kad se nešto poklopi. U razvoju.",
      en: "Property search in your own words. You write what you need, the system watches the listings and tells you when something fits. In development.",
    },
    sadrzi: {
      nas: ["Pretraga opisom i filterima", "Podudaranje sa objašnjenjem", "Cijena po kvadratu", "Nalozi za agencije"],
      en: ["Search by description or filters", "Matches with reasons", "Price per square metre", "Agency accounts"],
    },
    slika: "useljivo", telefon: true, boja: "#134a2e", tekst: "#ffffff", znak: "#ffffff",
  },
  {
    slug: "stari-hrast",
    naziv: { nas: "Stari Hrast", en: "Stari Hrast" },
    vrsta: { nas: "Restoran, bašta i sobe", en: "Restaurant, garden and rooms" },
    status: "koncept",
    opis: {
      nas: "Prijedlog sajta za restoran sa baštom ispod starog hrasta: jelovnik po kategorijama, galerija i smještaj na istoj adresi.",
      en: "A proposed site for a restaurant with a garden under an old oak: menu by category, gallery and rooms at the same address.",
    },
    sadrzi: {
      nas: ["Jelovnik po kategorijama", "Galerija prostora", "Bašta i proslave", "Sobe i apartmani"],
      en: ["Menu by category", "Gallery", "Garden and celebrations", "Rooms and apartments"],
    },
    link: "https://stari-hrast.vercel.app/",
    slika: "hrast", boja: "#1c2616", tekst: "#f3ecda", znak: "#c6962d",
  },
  {
    slug: "domacinstvo-jelkici",
    naziv: { nas: "Domaćinstvo Jelkići", en: "Jelkići homestead" },
    vrsta: { nas: "Seoski turizam", en: "Rural stay" },
    status: "koncept",
    opis: {
      nas: "Prijedlog redizajna za kuću sa bazenom i pogledom. Glavna poruka je na prvom ekranu: cijelo imanje je vaše.",
      en: "A redesign proposal for a house with a pool and a view. The main point is on the first screen: the whole place is yours.",
    },
    sadrzi: {
      nas: ["Upit sa datumima i brojem gostiju", "Galerija kuće i dvorišta", "Poziv i Viber u jedan dodir"],
      en: ["Enquiry with dates and guest count", "Gallery of house and yard", "One-tap call and Viber"],
    },
    link: "https://jelkici-domacinstvo.vercel.app/",
    slika: "jelkici", telefon: true, boja: "#1f5647", tekst: "#ffffff", znak: "#ffffff",
  },
  {
    slug: "m-fizio",
    naziv: { nas: "M Fizio", en: "M Fizio" },
    vrsta: { nas: "Masaža i fizioterapija", en: "Massage and physiotherapy" },
    status: "koncept",
    opis: {
      nas: "Posjetilac pokaže gdje ga boli, a sajt mu predloži tretman. Zakazuje se porukom.",
      en: "Visitors point to where it hurts and the site suggests a treatment. Booking goes by message.",
    },
    sadrzi: {
      nas: ["Izbor tretmana po dijelu tijela", "Usluge sa trajanjem", "Kako izgleda prvi termin"],
      en: ["Treatment by body part", "Services with duration", "What a first visit looks like"],
    },
    slika: "fizio", telefon: true, boja: "#33201a", tekst: "#f7eee4", znak: "#b8794c",
  },
];
export const sviRadovi = [...sobe, ...jos];
