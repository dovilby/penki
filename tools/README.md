# Įrankiai naujai temai

Svetainė – statiniai puslapiai. Kiekvienas dalykas = `5-klase/<dalykas>.html` + duomenys `5-klase/data/<dalykas>.js`
(ir atsakymai tėvams `5-klase/data/<dalykas>-ats.js`). Viską atvaizduoja `assets/core.js` ir `assets/engine.js`.

## Duomenų schema
- `key` – unikalus raktas (pažanga saugoma naršyklėje pagal jį). Pakeitus raktą, pažanga prasideda iš naujo.
- `title`, `book` (pvz., „Matematikos vadovėlis“), `tts: "en-GB"` – tik anglų kalbai.
- `memo` – atmintinė: `[{h, li:[...]}]` arba lentelė `{h, th:true, tb:[[...]], say:[stulpeliai įgarsinimui]}`.
- `topics` – `[{id, n, s, r:[taisyklės], ref:{m: atmintinės nr., p: "p. 88–93"}, q:[užduotys], h:[sudėtingesnės]}]`.
- `paper` – užduotys ant lapo `[{t, d, ans}]` (atsakymai keliami į atskirą failą tėvams).
- `links` – naudingos nuorodos `[{t, u, d}]`.
- `cards` – kortelės greitam kartojimui `[[priekis, atgalinė pusė], ...]` (kuriamos `cards.py` iš atmintinės).
- `topics[].bn` – temos ženkliuko pavadinimas (pvz., „Datų žinovas“), žr. `cards.py`.
- Trupmenos tekste rašomos `{3/4}` arba `{2 1/3}`.

## Užduočių tipai (common.py)
Q / G (pasirink), TF (taip/ne), IN (įrašyk), FR (trupmena), MATCH (poros), ORDER (eilė), SORT (rūšiuok),
TAP (rask klaidą), LINE (laiko juosta), CROSS (kryžiažodis), OPEN (laisvas atsakymas).
Kiekviena automatiškai tikrinama užduotis turi `alt` – panašią užduotį, rodomą suklydus.

## Kontrolinių kalendorius
`assets/core.js` → `TESTS` (data, dalykas, kas tikrinama).

## Darbo eiga
1. Iš vadovėlio temų sudaryti užduotis; faktus patikrinti patikimais šaltiniais.
2. Parašyti dalyko failą su common.py funkcijomis ir paleisti.
3. Patikrinti: `node check.js`.
4. Įtraukti į `TESTS` ir `sw.js`.
5. Įkelti failus į GitHub (Add file → Upload files) ir patikrinti telefone.
