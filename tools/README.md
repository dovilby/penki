# Įrankiai naujai temai

Svetainė – statiniai HTML puslapiai. Kiekvienas dalykas = vienas HTML failas su `window.SUBJ={...}` duomenimis; juos atvaizduoja bendras `assets/engine.js`.

## Duomenų schema (`window.SUBJ`)
- `key` – unikalus raktas (pažanga saugoma `localStorage` "uzd-"+key). Pakeitus key, pažanga prasideda iš naujo.
- `grade` – "5" (mėlyna) arba "3" (violetinė); `tts` – "en-GB" tik anglų kalbai.
- `memo` – atmintinė: [{h, li:[...]}] arba {h, th:true, tb:[[...]], say:[stulpeliai įgarsinimui]}.
- `topics` – [{id, n, s, r:[taisyklės], q:[užduotys], h:[sudėtingesnės]}].
- `paper` – [{t, d}] užduotys ant lapo (atsakymai laikomi atskirai, ne svetainėje).

## Užduočių tipai (common.py)
Q (pasirink), TF (taip/ne), IN (įrašyk), MATCH (poros), ORDER (eilė), SORT (rūšiuok), OPEN (laisvas atsakymas), TAP (rask klaidą), CROSS (kryžiažodis).
Kiekviena automatiškai tikrinama užduotis turi `alt` – analogišką užduotį, rodomą suklydus.

## Darbo eiga
1. Vadovėlio nuotraukos → temų ir faktų sąrašas (tik iš nuotraukų).
2. Faktus patikrinti patikimais šaltiniais (VLE, švietimo portalai, vadovėliai).
3. Parašyti dalyko failą (pvz., `m3.py`) su common.py pagalbinėmis funkcijomis → `python3 m3.py`.
4. Patikrinti: `node check.js` (struktūra), `python3 arith.py` (aritmetika), `python3 eqcheck.py` (lygtys).
5. Įtraukti į `classpage.py` sąrašą ir `sw.js` PRE sąrašą (veikimui be interneto).
6. Įkelti failus į GitHub (Add file → Upload files) ir patikrinti telefone.
