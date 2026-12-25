/* ====================================================================
   OVO JE JEDINI FAJL KOJI SE MIJENJA ZA NOVOG KLIJENTA.
   Tekst je na tri jezika: sr, en, de. Ako klijent ne treba jezik,
   izbrisi ga iz "jezici" i sajt ga vise ne prikazuje.
   ==================================================================== */
window.SAJT = {
  // demo: true  = kalendar je izmisljen (za pokazivanje klijentu)
  // demo: false = kalendar se cita sa Bookinga/Airbnba preko /api/kalendar
  demo: true,

  jezici: ["sr", "en", "de"],
  naziv: "Tri jove",
  kurs: 1.95583, // KM za 1 euro, fiksni kurs; na en/de se pise i iznos u eurima

  kontakt: {
    telefon: "+38766168704",
    telefonIspis: "066 168 704",
    email: "racanwebdesign@gmail.com",
    whatsapp: true,
    viber: true,
    mapa: "" // link sa Google mapa; prazno = dugme se ne prikazuje
  },

  primjer: { // traka koja kaze da je ovo primjer; za pravog klijenta: null
    sr: "Primjer sajta. Imanje, cijene i zauzetost su izmišljeni, a slike su 3D prikaz. Upit iz primjera stiže Racan Web Studiju.",
    en: "Sample website. The property, prices and availability are made up and the pictures are 3D renders. Enquiries sent from here go to Racan Web Studio.",
    de: "Beispielseite. Anwesen, Preise und Belegung sind erfunden, die Bilder sind 3D-Darstellungen. Anfragen von hier gehen an Racan Web Studio."
  },
  izrada: { naziv: "Racan Web Studio", link: "https://racan.cc" },

  naslov: { sr: "Tri kuće na rijeci. Birate koliko blizu.", en: "Three houses on the river. You choose how close.", de: "Drei Häuser am Fluss. Sie wählen, wie nah." },
  uvod: {
    sr: "Donja je palubom iznad vode, Srednja jedanaest koraka od nje, Gornja ispod same šume. Iznajmljuju se odvojeno ili sve tri zajedno.",
    en: "Donja has its deck over the water, Srednja is eleven steps away and Gornja sits right below the forest. Rent one, or all three together.",
    de: "Donja steht mit der Terrasse über dem Wasser, Srednja liegt elf Schritte entfernt, Gornja direkt am Wald. Einzeln oder alle drei zusammen zu mieten."
  },

  slike: { hero: "slike/hero.jpg", heroTelefon: "slike/hero-telefon.jpg", plan: "slike/plan.jpg", siroka: "slike/paluba.jpg" },

  // id mora biti isti kao u podesavanju na Cloudflareu: KAL_DONJA, KAL_SREDNJA...
  kuce: [
    {
      id: "donja", naziv: "Donja", slika: "slike/donja.jpg", polozaj: "58% 40%", plan: [21.5, 76],
      gostiju: 4, soba: 1, koraka: 0, ciscenje: 30, minNoci: 2,
      cijena: 180, sezone: [{ od: "06-15", do: "09-10", cijena: 230, minNoci: 3 }],
      opis: {
        sr: "Jedna velika prostorija pod krovom do zemlje, krevet na galeriji i staklo prema rijeci. Paluba je iznad vode, a čamac vezan ispod nje.",
        en: "One tall room under a roof that reaches the ground, a bed in the loft and a glass front facing the river. The deck is over the water, with the boat tied below.",
        de: "Ein hoher Raum unter einem Dach bis zum Boden, das Bett auf der Galerie, die Glasfront zum Fluss. Die Terrasse liegt über dem Wasser, das Boot ist darunter festgemacht."
      }
    },
    {
      id: "srednja", naziv: "Srednja", slika: "slike/srednja.jpg", polozaj: "50% 50%", plan: [48.3, 47.6], obala: [57.5, 75],
      gostiju: 5, soba: 2, koraka: 11, ciscenje: 30, minNoci: 2,
      cijena: 160, sezone: [{ od: "06-15", do: "09-10", cijena: 200, minNoci: 3 }],
      opis: {
        sr: "Brvnara na kamenom temelju, sa peći na drva i trijemom na kojem se ruča i kad pada kiša. Do vode vodi kamena staza.",
        en: "A log cabin on a stone base, with a wood stove and a porch where you can have lunch even in the rain. A stone path leads to the water.",
        de: "Eine Blockhütte auf Steinsockel, mit Holzofen und einer Veranda, auf der man auch bei Regen isst. Ein Steinweg führt zum Wasser."
      }
    },
    {
      id: "gornja", naziv: "Gornja", slika: "slike/gornja.jpg", polozaj: "50% 50%", plan: [78.5, 21], obala: [30.9, 67.7],
      gostiju: 8, soba: 3, koraka: 24, ciscenje: 50, minNoci: 2,
      cijena: 260, sezone: [{ od: "06-15", do: "09-10", cijena: 330, minNoci: 3 }],
      opis: {
        sr: "Najveća kuća: kameno prizemlje sa kuhinjom i dugim stolom, tri sobe na spratu i balkon sa kojeg se vidi cijela rijeka.",
        en: "The largest house: a stone ground floor with the kitchen and a long table, three bedrooms upstairs and a balcony overlooking the whole river.",
        de: "Das größte Haus: Erdgeschoss aus Stein mit Küche und langem Tisch, drei Schlafzimmer oben und ein Balkon mit Blick auf den ganzen Fluss."
      }
    }
  ],

  dobroJeZnati: [
    [{ sr: "Dolazak", en: "Check-in", de: "Anreise" }, { sr: "od 15 h", en: "from 3 pm", de: "ab 15 Uhr" }],
    [{ sr: "Odlazak", en: "Check-out", de: "Abreise" }, { sr: "do 11 h", en: "by 11 am", de: "bis 11 Uhr" }],
    [{ sr: "Parking", en: "Parking", de: "Parken" }, { sr: "uz svaku kuću, besplatan", en: "at each house, free", de: "an jedem Haus, kostenlos" }],
    [{ sr: "Grijanje", en: "Heating", de: "Heizung" }, { sr: "peć na drva i električni radijatori", en: "wood stove and electric radiators", de: "Holzofen und elektrische Heizkörper" }],
    [{ sr: "Ljubimci", en: "Pets", de: "Haustiere" }, { sr: "dobrodošli, javite unaprijed", en: "welcome, let us know in advance", de: "willkommen, bitte vorher melden" }],
    [{ sr: "Rezervacija", en: "Booking", de: "Buchung" }, { sr: "vrijedi kad domaćin potvrdi termin", en: "confirmed once the host replies", de: "gilt, sobald der Gastgeber zusagt" }]
  ]
};
