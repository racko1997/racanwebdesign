# Racan Web Studio

Sajt racan.cc. Next.js, dva jezika: `/` (naš jezik) i `/en` (engleski).

## Pokretanje

```
npm install
npm run dev
```

Otvorite http://localhost:3000

## Šta se gdje mijenja

| Šta | Gdje |
| --- | --- |
| Cijene, telefon, email, Facebook, ključ za formu, Meta piksel | `src/site.config.ts` |
| Radovi | `src/sadrzaj/radovi.ts` |
| Svi tekstovi na našem jeziku | `src/sadrzaj/nas.ts` |
| Svi tekstovi na engleskom | `src/sadrzaj/en.ts` |
| Adresa sajta i preusmjerenje sa www | `src/domeni.mjs` |
| Boje, slova, raspored | `src/app/stil.css` |
| Ulazak kroz slovo i prelazi između radova | `src/pokret/hodnik.ts` |
| Film kroz kuću na početku | `src/pokret/film.ts`, kadrovi u `public/film` |
| Ulica sa kućama | `src/pokret/ulica.ts`, slike u `public/ulica` |
| Maketa koja raste u cijenama | `src/pokret/maketa.ts`, kadrovi u `public/cijene` |
| Film "kako radim" | `src/pokret/kako.ts`, kadrovi u `public/kako` |
| Izvor svih 3D slika (Blender, Python) | `alati/3d` |

Cijena se upisuje samo na jednom mjestu, u `site.config.ts`. Odatle ide u paket, u česta pitanja, u opis za Google i u računanje na stranici.

## Novi rad

1. U `public/radovi` stavite tri slike: `ime-d.webp` (cijela stranica na računaru, 1200 px široka), `ime-m.webp` (cijela stranica na telefonu, 420 px) i `ime-k.webp` (početak stranice na telefonu, 480 x 1300 px, stoji u izlogu kuće).
2. U `src/sadrzaj/radovi.ts` kopirajte jedan rad iz liste `jos` i promijenite podatke.
3. Dodajte mu `zgrada: "restoran"` (ili `salon`, `smjestaj`, `servis`, `prodavnica`). To su gotove kuće sa praznom tablom, a ime rada se na tablu ispiše samo. Kuća sa svojim svijetlećim natpisom, kao kod Rokovnika, pravi se u `alati/3d/kuce.py`.

Status `klijent` stavite samo kad je sajt stvarno naručen. Za ostalo postoje `koncept` i `moje`.

## Objava

Projekat ide na Vercel kao i do sada: pošaljete izmjene na GitHub i Vercel ih objavi. Podešavanja ne treba mijenjati.

Prije objave na racan.cc napravite granu (`git checkout -b novi-sajt`), pošaljite je i pogledajte adresu za pregled koju Vercel napravi. Kad je sve dobro, spojite granu u glavnu.
