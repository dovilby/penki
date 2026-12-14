"""Kortelės greitam kartojimui ir temų ženkliukų pavadinimai.
Kortelių turinys imamas iš atmintinės (tos pačios lentelės ir sakiniai), kad faktai visur sutaptų."""
import re

def _tb(subj, h):
    for m in subj["memo"]:
        if m["h"].startswith(h) and m.get("tb"):
            return m["tb"][1:]
    raise KeyError(h)

def _plain(s):
    return re.sub(r"<[^>]+>", "", s)

BADGE = {
    "gm5-lasteles": {"mikro": "Mikroskopo žinovas", "lastele": "Ląstelės tyrėjas", "skirt": "Gamintojų ir vartotojų žinovas", "vienal": "Mikroorganizmų žinovas", "stub": "Stuburinių žinovas", "prisit": "Prisitaikymo detektyvas", "ziema": "Žiemos žinovas", "augalai": "Augalų globėjas"},
    "hist5-iii-v2": {"datos": "Datų žinovas", "asmenybes": "Valdovų žinovas", "savokos": "Sąvokų meistras",
                     "priezastys": "Priežasčių detektyvas", "paaiskink": "Istorijos pasakotojas", "zemelapis": "Žemėlapio skaitytojas"},
    "lt5-fonetika-v2": {"balsiai": "Balsių žinovas", "eia": "e ir ia meistras", "priebalsiai": "Priebalsių žinovas",
                        "minksti": "Minkštumo meistras", "dvibalsiai": "Dvibalsių žinovas", "misrieji": "Dvigarsių meistras"},
    "mat5-trupmenos": {"sudetis": "Sudėties ir atimties meistras", "misrieji": "Mišriųjų skaičių žinovas", "daugyba": "Daugybos meistras",
                       "desniai": "Dėsnių žinovas", "pagrindai": "Trupmenų pagrindų žinovas",
                       "rtrup": "Mišriųjų skaičių pagrindų žinovas", "rprast": "Prastinimo meistras", "rlyg": "Palyginimo meistras"},
    "en5-nicholas-v2": {"zodziai": "Žodžių žinovas", "past": "Past Simple meistras", "tekstas": "Didžiųjų raidžių žinovas"},
    "en5-unit1": {"affirm": "Galūnių -s ir 's žinovas", "present": "Klausimų meistras", "plural": "Daugiskaitos žinovas", "prep": "Prielinksnių žinovas", "people": "Išvaizdos aprašytojas", "profile": "Apie save – angliškai"},
    "en3-starter": {"seima": "Šeimos žodžių žinovas", "skaiciai": "Skaičių ir spalvų žinovas", "daiktai": "This ir these meistras", "klase": "Abėcėlės žinovas", "jausmai": "Jausmų žinovas", "gebejimai": "Can ir a / an meistras"},
    "lt5-skiemuo": {"skiemuo": "Skiemenų žinovas", "kelimas": "Kėlimo meistras", "ilgi": "Ilgųjų ir trumpųjų žinovas", "kirtis": "Kirčio žinovas", "zenklai": "Kirčio ženklų žinovas", "etiketas": "Mandagaus pokalbio meistras"},
    "gm5-organizmas": {"organizmas": "Organų sistemų žinovas", "medziagos": "Maisto medžiagų žinovas", "mityba": "Sveikos mitybos žinovas", "dienotvarke": "Dienotvarkės meistras", "virskinimas": "Virškinimo kelio žinovas", "kvepavimas": "Kvėpavimo žinovas", "sirdis": "Širdies draugas", "aplinka": "Švaros sergėtojas"},
    "tikyba5-ii": {"abraomas": "Pasiaukojimo žinovas", "moze": "Mozės kelio žinovas", "evangelijos": "Evangelijų žinovas", "misios": "Mišių eigos žinovas"},
    "lt3-esamasis": {"esamasis": "Dabarties žinovas", "asmenys": "Asmenų meistras", "galunes": "Galūnių meistras", "dabar": "Laiko keitėjas", "skaitymas": "Atidus skaitytojas", "sveikinimai": "Sveikinimų meistras"},
    "mat3-reiskiniai": {"reisk": "Reiškinių žinovas", "demuo": "Dėmenų detektyvas", "turinys": "Atimties detektyvas",
                        "daug": "Daugybos ir dalybos žinovas", "uzd": "Uždavinių sprendėjas"},
}

def hist(s):
    c = []
    for d, e in _tb(s, "Svarbiausios datos"):
        c.append(["Kas įvyko " + d + "?", e[0].upper() + e[1:] + "."])
    for e, d in [("Saulės mūšis", "1236 m."), ("Mindaugo krikštas", "1251 m."), ("Mindaugo ir Mortos vainikavimas", "1253 m. liepos 6 d."),
                 ("Vilnius paminėtas Gedimino laiškuose", "1323 m."), ("Krėvos sutartis", "1385 m."), ("Lietuvos krikštas", "1387 m."),
                 ("Žalgirio mūšis", "1410 m. liepos 15 d.")]:
        c.append([e + " – kada?", d])
    for y, a in _tb(s, "Amžiai"):
        c.append([y + " m. – kuris amžius?", a])
    for v, y in _tb(s, "Valdymo metai"):
        c.append(["Kada valdė " + v + "?", y])
    c += [["Kas buvo vienintelis vainikuotas (karūnuotas) Lietuvos karalius?", "Mindaugas"],
          ["Mindaugo žmona", "Morta"],
          ["Kurie Gedimino sūnūs kartu valdė Lietuvą (vadovėlio p. 55)?", "Algirdas ir Kęstutis"],
          ["Algirdo sūnus", "Jogaila"],
          ["Kęstučio sūnus", "Vytautas Didysis"],
          ["Kuo vienas kitam buvo Jogaila ir Vytautas?", "Pusbroliai"],
          ["Iš kur valdė Algirdas? Nuo ko gynė?", "Iš Vilniaus; gynė nuo totorių ir Maskvos."],
          ["Iš kur valdė Kęstutis? Nuo ko gynė?", "Iš Trakų; gynė nuo kryžiuočių."],
          ["Jogailos žmona", "Jadvyga"],
          ["Vytauto Didžiojo žmona", "Ona"],
          ["Gedimino duktė – Lenkijos karalienė", "Aldona"],
          ["Kryžiuočių vadas, žuvęs Žalgirio mūšyje", "Ulrichas fon Jungingenas"],
          ["Paskutinis Gediminaičių dinastijos valdovas", "Žygimantas Augustas (mirė 1572 m.)"]]
    for t, m in _tb(s, "Sąvokos"):
        c.append(["Ką reiškia „" + t + "“?", m[0].upper() + m[1:] + "."])
    c += [["Vytis", "Lietuvos herbas, kuriame vaizduojamas šarvuotas raitelis su kalaviju ir skydu."],
          ["Gediminaičių stulpai", "Gediminaičių dinastijos ženklas."],
          ["Jogailaičių kryžius", "Dvigubas kryžius – Jogailos herbas, vienas iš svarbių Lietuvai simbolių."],
          ["Kokią šventę minime liepos 6 d.?", "Valstybės dieną."],
          ["Ką minime liepos 15 d.?", "Žalgirio mūšio dieną."]]
    return c

def en(s):
    c = [[w, lt] for w, lt in _tb(s, "Žodžiai iš paraštės")]
    for a, b in _tb(s, "Past Simple – netaisyklingi"):
        c.append([a + " → Past Simple?", b])
    for a, b in [("live", "lived"), ("watch", "watched"), ("love", "loved"), ("die", "died"), ("welcome", "welcomed"), ("carry", "carried")]:
        c.append([a + " → Past Simple?", b])
    return c

def lt(s):
    T = [m for m in s["memo"] if m["h"].startswith("3. Skardieji")][0]["tb"]
    sk, du = T[0][1:], T[1][1:]
    assert T[0][0] == "Skardieji" and T[1][0] == "Duslieji"
    c = [["Kurios raidės visada žymi ilguosius balsius?", "ą, ę, į, y, ų, ū, ė"],
         ["Kurios raidės visada žymi trumpuosius balsius?", "i ir u"],
         ["Kurios raidės gali žymėti ir ilgą, ir trumpą balsį?", "a, e, o"],
         ["Priešakinės eilės balsiai", "e, ę, ė, i, į, y"],
         ["Užpakalinės eilės balsiai", "a, ą, o, u, ų, ū"],
         ["Priešdėlis pri- rašomas su i ar su y?", "Visada su i: prisiminti, pridėjo."],
         ["Ką rašome lietuviško žodžio kamiene: e ar ia?", "e: medis, kelias."],
         ["Kur rašome ia?", "Po minkšto priebalsio tarp sudurtinio žodžio dalių (rugiagėlė), priesagose, prieš kurias t, d virsta č, dž (aukščiausias, posėdžiauti), tarptautinėse nepatikrinamose priesagose (transliacija), kai kuriuose nelietuviškos kilmės žodžiuose (pliažas)."],
         ["Kokius žodžius su e reikia įsiminti?", "vienetas, šešetas, keletas; bet, beje, ne, nes"],
         ["Kamiene rašome iau ar eu?", "iau: džiaugtis, paliaubos."]]
    for a, b in zip(sk, du):
        c.append(["Kokia skardžiojo priebalsio " + a + " dusli pora?", b])
    c += [["Kurie priebalsiai neturi poros?", "Pusbalsiai v, j, l, m, n, r (jie tariami skardžiai) ir f."],
          ["Kas yra supanašėjimas?", "Prieš duslųjį tariame dusliai (dirbti → [dirpti]), prieš skardųjį b, d, g, z, ž – skardžiai (lipdavo → [libdavo]). Žodžio gale g, d, ž tariame dusliai: daug [dauk], už [uš]. Prieš l, m, n, r, v, j tarimas nesikeičia."],
          ["Kas yra susiliejimas?", "Susidūrus priebalsiams s, š, z, ž, tariamas tik antrasis, bet rašome abu: užsienis [usienis], išseko [iseko]. Du vienodi priebalsiai tariami kaip vienas, bet rašome abu: perrašyti, užžėlė, iššovė, pusseserė."],
          ["Prieš kurias raides rašome minkštumo ženklą i?", "Prieš a, ą, u, ū, ų, o: siūlas."],
          ["Ar po j rašome minkštumo ženklą i?", "Ne: joja."],
          ["Ar žodžio pradžioje prieš ie rašome j?", "Ne: ieva. Išimtis: jie, jiems ir kai kurie tikriniai daiktavardžiai bei iš jų padaryti žodžiai (Jieznas, jieznietis)."],
          ["Kas yra dvibalsis?", "Du balsiai viename skiemenyje: lai-mė (bet pa-i-ma – ne dvibalsis)."],
          ["Sudėtiniai dvibalsiai", "au, ai, ei, ui – tariami kaip du garsai."],
          ["Sutaptiniai dvibalsiai", "uo, ie – tariami kaip vienas garsas."],
          ["Kas yra mišrusis dvigarsis?", "Balsis a, e, i, u + l, m, n, r viename skiemenyje: kal-ba (bet ve-ria)."],
          ["Kokie i, u mišriuosiuose dvigarsiuose?", "Visada trumpi: vilkas, šimtas, kurmis. Atsimink: antrinės kilmės dvigarsiuose sudurtiniuose žodžiuose rašome kaip žodyje, iš kurio kilo (žvyrduobė – žvyras, dūmtraukis – dūmai, bet viduržemis – vidurys)."]]
    c += [["Abejoji: i ar y, u ar ū? Kaip pasitikrinti?", "Aiškiai ištark arba rask žodį, kuriame garsas kirčiuotas: pìlį, gývas."],
          ["Abejoji: b ar p, g ar k? Kaip pasitikrinti?", "Rask žodį, kuriame po priebalsio eina balsis: dirba, bėga."],
          ["Abejoji: s ar š prieš č? Kaip pasitikrinti?", "Rask žodį su t: rūpesčiai – rūpestis."],
          ["Abejoji: ie ar ė, uo ar o? Kaip pasitikrinti?", "Suskiemenuok ir aiškiai ištark: žie-ma, duo-na."],
          ["Abejoji: i ar y, u ar ū prieš l, m, n, r? Kaip pasitikrinti?", "Jei balsis ir l, m, n, r viename skiemenyje – rašyk i, u: vil-kas. Jei ne – ištark ir rask kirčiuotą formą: vý-ras (y), pì-lį (i). Atsimink: antrinės kilmės dvigarsiai – priesagose -yn (aukštyn, žemyn), o sudurtiniuose žodžiuose rašome kaip žodyje, iš kurio jie kilo (žvyrduobė – žvyras)."]]
    return c

def m5(s):
    c = [["Taisyklingoji trupmena", "Skaitiklis mažesnis už vardiklį: {3/8}."],
         ["Netaisyklingoji trupmena", "Skaitiklis didesnis už vardiklį arba jam lygus: {7/4}, {7/7}."],
         ["Kaip netaisyklingąją trupmeną paversti mišriuoju skaičiumi?", "Skaitiklį dalijame iš vardiklio: {37/15} = {2 7/15} (37 dalijant iš 15 gaunama 2 ir liekana 7)."],
         ["Kaip mišrųjį skaičių paversti netaisyklingąja trupmena?", "Sveikoji dalis · vardiklis + skaitiklis: {3 3/8} = {27/8} (3 · 8 + 3 = 27)."],
         ["Kaip suprastinti trupmeną?", "Skaitiklį ir vardiklį dalijame iš to paties skaičiaus: {16/52} = {4/13}."],
         ["Kas yra trupmenos pertvarkymas?", "Skaitiklio ir vardiklio dauginimas iš to paties skaičiaus (ne nulio): {5/6} = {10/12}."],
         ["Kuri trupmena vadinama nesuprastinamąja?", "Kai jos skaitiklis ir vardiklis neturi kitų bendrųjų daliklių, išskyrus 1: {2/3}, {11/14}."],
         ["Kaip palyginti trupmenas su skirtingais vardikliais?", "Subendravardikliname ir lyginame skaitiklius: {3/4} = {9/12} < {10/12} = {5/6}."],
         ["Kaip palyginti mišriuosius skaičius?", "Pirmiausia lyginame sveikąsias dalis, o jei jos lygios – trupmenines: {5 3/5} > {5 1/2}."],
         ["Kas yra mažiausias bendrasis vardiklis?", "Mažiausias skaičius, kuris dalijasi iš abiejų vardiklių. MBK(4, 6) = 12."],
         ["Kaip sudėti ar atimti trupmenas su skirtingais vardikliais?", "1) Randame mažiausią bendrąjį vardiklį. 2) Subendravardikliname. 3) Sudedame arba atimame skaitiklius. 4) Suprastiname ir išskiriame sveikąją dalį."],
         ["Kaip sudėti mišriuosius skaičius?", "Atskirai sveikąsias dalis ir atskirai trupmenas: {1 1/4} + {2 1/3} = {3 7/12}."],
         ["Ką daryti, jei atimant trupmeninės dalies neužtenka?", "Vieną vienetą paverčiame trupmena: {5 3/12} = {4 15/12}."],
         ["Kaip atimti mišrųjį skaičių iš sveiko skaičiaus?", "Sveikąjį skaičių užrašome mišriuoju: 6 − {1 2/3} = {5 3/3} − {1 2/3} = {4 1/3}."],
         ["Kaip natūralųjį skaičių padauginti iš trupmenos?", "Dauginame tik iš skaitiklio, vardiklis lieka: 4 · {2/3} = {8/3} = {2 2/3}."],
         ["Kaip padauginti iš mišriojo skaičiaus?", "Pirmiausia mišrųjį paverčiame netaisyklingąja trupmena: 3 · {2 5/7} = 3 · {19/7} = {57/7} = {8 1/7}."]]
    for n, f, p in _tb(s, "Veiksmų dėsniai"):
        c.append([n + (" dėsnis" if not n.startswith("Daugyba iš") else ""), f + ". Pvz.: " + p + "."])
    return c

def m3(s):
    c = [["Kas yra raidinis reiškinys?", "Reiškinys su raide, pvz., 16 + a."],
         ["Kaip apskaičiuoti raidinio reiškinio reikšmę?", "Vietoj raidės įrašome skaičių: kai a = 2, 16 + 2 = 18."],
         ["Kas yra lygtis?", "Lygybė su nežinomuoju: x + 24 = 65."],
         ["Kas yra lygties sprendinys?", "Skaičius, kurį įrašius vietoj raidės, lygybė tampa teisinga."]]
    for n, k, p in _tb(s, "Kaip rasti nežinomąjį"):
        c.append(["Kaip rasti nežinomą " + {"dėmuo": "dėmenį", "turinys": "turinį", "atėminys": "atėminį", "daugiklis": "daugiklį", "dalinys": "dalinį", "daliklis": "daliklį"}[n] + "?", k[0].upper() + k[1:] + ". Pvz.: " + p + "."])
    for v, sk, r in _tb(s, "Veiksmų pavadinimai"):
        name, ex = v.split(": ", 1)
        c.append(["Kaip vadinasi " + name.replace("sudėtis", "sudėties").replace("atimtis", "atimties").replace("daugyba", "daugybos").replace("dalyba", "dalybos") + " rezultatas?", r[0].upper() + r[1:] + ". " + ex + ": " + sk + " = " + r + "."])
    c.append(["Kurie veiksmai atliekami pirmiausia?", "Daugyba ir dalyba, paskui – sudėtis ir atimtis: 14 + 5 · 9 = 14 + 45 = 59."])
    return c

def lt3(s):
    c = [["Kada vyksta veiksmas, kurį nusako esamojo laiko veiksmažodis?", "Dabar (šiuo metu)."],
         ["Į kokius klausimus atsako esamojo laiko veiksmažodžiai?", "ką veikiu? ką veiki? ką veikia? ką veikiame? ką veikiate?"]]
    T = [m for m in s["memo"] if m.get("tb")][0]["tb"]
    verbs = T[0][2:]
    for row in T[1:]:
        for v, f in zip(verbs, row[2:]):
            c.append([row[0] + " ... (" + v + ")", f])
    for a in ["laiko", "kelia", "žiūri"]:
        c.append([a + " + me = ?", {"laiko": "laikome", "kelia": "keliame", "žiūri": "žiūrime"}[a]])
        c.append([a + " + te = ?", {"laiko": "laikote", "kelia": "keliate", "žiūri": "žiūrite"}[a]])
    for old, new in [("rado", "randa"), ("ėmė", "ima"), ("pajuto", "pajunta"), ("troško", "trokšta"), ("buvo", "yra")]:
        c.append(["Anksčiau – " + old + ". O dabar?", new])
    return c

def gm5(s):
    c = []
    T = [m for m in s["memo"] if m["h"] == "Augalo ląstelės dalys"][0]["tb"]
    for d, w in T[1:]:
        c.append(["Ką daro ląstelės dalis „" + d.lower() + "“?", w[0].upper() + w[1:] + "."])
    S = [m for m in s["memo"] if m["h"] == "Stuburiniai gyvūnai"][0]["tb"]
    for g, kv, kd, v in S[1:]:
        c.append([g + ": kuo kvėpuoja?", kv[0].upper() + kv[1:] + "."])
        c.append([g + ": kuo dengtas kūnas?", kd[0].upper() + kd[1:] + "."])
        c.append([g + ": kaip veisiasi?", v[0].upper() + v[1:] + "."])
    c += [["Kaip apskaičiuoti, kiek kartų padidintas atvaizdas?", "Sudauginti okuliaro ir objektyvo didinimą. Pvz., 10 · 40 = 400."],
          ["Kas yra preparatas?", "Paruoštas pavyzdys, kurį apžiūrime pro mikroskopą."],
          ["Kas yra fokusavimas?", "Ryškumo reguliavimas."],
          ["Kurių dalių neturi gyvūno ląstelė?", "Sienelės, centrinės vakuolės ir chloroplastų."],
          ["Kas yra gamintojai?", "Organizmai, kurie maisto medžiagų pasigamina patys – augalai."],
          ["Kas yra vartotojai?", "Organizmai, kurie maisto medžiagų pasigaminti negali – gyvūnai ir grybai."],
          ["Kas yra mikroorganizmai?", "Tik pro mikroskopą matomi organizmai."],
          ["Pateik vienaląsčių pavyzdžių.", "Bakterijos, mielės, klumpelės, valkčiadumbliai."],
          ["Daugialąsčių sandaros lygmenys", "Ląstelė → audinys → organas → organų sistema → organizmas."],
          ["Kas yra virusai?", "Mikroorganizmai, mažesni net už bakterijas. Neturi ląstelės, dauginasi tik kitų organizmų ląstelėse."],
          ["Kas yra prisitaikymas?", "Savybė, padedanti organizmui išgyventi įprastoje aplinkoje."],
          ["Kurie gyvūnai yra šaltakraujai?", "Bestuburiai, žuvys, varliagyviai, ropliai."],
          ["Kurie gyvūnai yra šiltakraujai?", "Paukščiai ir žinduoliai."],
          ["Kas yra žiemos sąstingis?", "Būsena, kai gyvybiniai procesai labai sulėtėja ir organizmai tarsi apmiršta."],
          ["Kas yra įmygis?", "Gyvūnų gyvybingumo sumažėjimas žiemą."],
          ["Kas yra migracija?", "Aplinkos sąlygų kaitos nulemtas gyvūnų kėlimasis iš vienų vietų į kitas."],
          ["Kas yra viena pagrindinių kambarinių augalų žūties priežasčių?", "Perlaistymas."]]
    return c

def en1(s):
    c = []
    for pre in ("Būdvardžiai su prielinksniais", "Išvaizda", "Asmeninis aprašas"):
        c += [[a, b] for a, b in _tb(s, pre)]
    return c

def tik(s):
    c = [[a, b] for a, b in _tb(s, "Svarbiausios sąvokos")]
    c += [["Abraomo ir Saros sūnus", "Izaokas"], ["Kas paaukotas vietoje Izaoko?", "avinas, įstrigęs erškėčių krūme"],
          ["Kur Mozė gimė?", "Egipte"], ["Kur Viešpats apreiškė Mozei savo vardą?", "ant Horebo kalno"],
          ["Ant kurio kalno Mozė gavo Dešimt įsakymų?", "ant Sinajaus kalno"], ["Pažadėtoji žemė", "Kanaanas"],
          ["Keturi evangelistai", "Matas, Morkus, Lukas, Jonas"], ["IHS", "Iesus Hominum Salvator – Jėzus, žmonių Gelbėtojas"],
          ["„Aš esu gyvoji duona, nužengusi iš dangaus“", "Jn 6, 51"], ["Iš ko mokiniai atpažino prisikėlusį Jėzų?", "iš duonos laužymo (Lk 24, 13–35)"]]
    return c

def en3(s):
    c = []
    for m in s["memo"]:
        if m.get("tb") and m["tb"][0][0] == "English" and m["tb"][0][1] == "Lietuviškai":
            for a, b in m["tb"][1:]:
                c.append([a, b])
    c += [["This is / That is", "vienas daiktas arti / toli"], ["These are / Those are", "daug daiktų arti / toli"],
          ["Kada rašome an?", "prieš balsę: an apple, an umbrella"], ["They're = ?", "They are"], ["We're = ?", "We are"],
          ["Can he ride a bike?", "Yes, he can. / No, he can't."]]
    return c

def lt2(s):
    return [["Skiemuo", "žodžio dalis, ištariama vienu kartu"],
            ["Skiemens pagrindas (centras)", "balsis, dvibalsis arba dvigarsis (a-kis, duo-na, bal-nas)"],
            ["Kaip keliame žodžius į kitą eilutę?", "skiemenimis: va-sa-ra, ne-tin-ka-mas"],
            ["Kai susiduria kelios priebalsės…", "paskutinė būtinai keliama į kitą eilutę: gat-vė, ga-tvė"],
            ["Ko neskaidome keliant?", "dvibalsių, mišriųjų dvigarsių, dz, dž, ch"],
            ["Trumpųjų skiemenų pagrindas", "trumpieji balsiai (ras-ti, ku-ras)"],
            ["Ilgųjų skiemenų pagrindas", "ilgieji balsiai, dvibalsiai, mišrieji dvigarsiai (so-das, lai-bas, kal-nas)"],
            ["Kirtis", "vieno žodžio skiemens pabrėžimas"],
            ["Kiek kirčiuotų skiemenų žodyje?", "tik vienas"],
            ["Kirčio ženklai", "kairinis (`), dešininis (´), riestinis (˜)"],
            ["Dešininis kirčio ženklas", "tariama staigiai išsižiojant; tvirčiau – dvigarsio pradžia (láukia)"],
            ["Riestinis kirčio ženklas", "tęsiama tariant; tvirčiau – dvigarsio galas (laũkas)"],
            ["kàsa ir kasà", "kasa duobę ir plaukų pynė"],
            ["Etiketas", "elgesio taisyklės ir formos; viešoji laikysena, manieros"],
            ["Mokėti klausytis", "nepertraukti, sutelkti dėmesį, neužsiimti pašaline veikla"],
            ["Diskusija", "viešas kokio nors dalyko svarstymas, aptarimas"]]

def org(s):
    c = []
    for m in s["memo"]:
        if m.get("tb"):
            for r in m["tb"][1:]:
                c.append([r[0] + " – kam reikia?", r[1][0].upper() + r[1][1:] + "."])
    c += [["Organizmo sandaros lygmenys", "ląstelė → audinys → organas → organų sistema → organizmas"],
          ["Maisto kelias", "burna → stemplė → skrandis → plonoji žarna → storoji žarna"],
          ["Oro kelias", "nosis → trachėja → bronchai → plaučiai"],
          ["Ilgiausia virškinimo kelio dalis", "plonoji žarna (600 cm)"],
          ["Kas reguliuoja kitų sistemų veiklą?", "nervų sistema"],
          ["Kas yra dienotvarkė?", "iš anksto suplanuotas dienos laikas ir veikla"],
          ["Kiek miegoti 11–14 metų paaugliams?", "9–9,5 valandos"],
          ["1 kcal", "1000 cal"],
          ["Kapiliarai", "ploniausios kraujagyslės, pasiekiančios kiekvieną ląstelę"],
          ["Pulsas", "ritmingas kraujagyslių bangavimas (kaklas, riešas)"],
          ["Kaip apskaičiuoti pulsą per minutę?", "skaičiuok 30 s ir padaugink iš 2"],
          ["Širdies dydis", "maždaug kumščio dydžio"],
          ["Mėlynė", "iš pažeistų kapiliarų išsiliejęs kraujas, prasišviečiantis pro odą"],
          ["Mikrobiologinė tarša", "aplinkos užterštumas pavojingais mikroorganizmais"],
          ["Triukšmas", "daug vienu metu girdimų garsų"]]
    return c

MAKERS = {"en5-unit1": en1, "tikyba5-ii": tik, "gm5-organizmas": org, "lt5-skiemuo": lt2, "en3-starter": en3, "gm5-lasteles": gm5, "lt3-esamasis": lt3, "hist5-iii-v2": hist, "en5-nicholas-v2": en, "lt5-fonetika-v2": lt, "mat5-trupmenos": m5, "mat3-reiskiniai": m3}

SUM = {
    "hist5-iii-v2": [("Svarbiausios datos", None), ("Valdovai ir asmenybės", None), ("Giminės medis", None), ("Valdymo metai", 6),
                     ("Sąvokos", 9), ("Simboliai", None), ("Priežastis ir pasekmė", [0, 1]), ("Žemėlapis", [0, 1, 2, 3, 4, 6])],
    "lt5-fonetika-v2": [("1.", None), ("2.", None), ("3.", None), ("4.", None), ("5.", None), ("6.", None), ("Kaip pasitikrinti", None)],
    "mat5-trupmenos": [("Trupmenų pagrindai", None), ("Trupmenų sudėtis", None), ("Mišriųjų", None), ("Daugyba", None), ("Veiksmų dėsniai", None)],
    "en5-nicholas-v2": [("Tekstas", None), ("Žodžiai", None), ("Past Simple – taisyklingi", None), ("Past Simple – netaisyklingi", None), ("Didžiosios", None)], "mat3-reiskiniai": None, "gm5-lasteles": None, "gm5-organizmas": None, "lt5-skiemuo": None, "en3-starter": [("Šeima", [0]), ("Skaičiai", [0]), ("Mokyklos", [0]), ("Abėcėlė", [1]), ("Jausmai", [0]), ("Can", [0, 2])],
    "vis3-valstybe": [("Vartotojai", [0, 1]), ("Kaina", [0, 1, 2]), ("Gaublys", [0, 2, 3]), ("Lietuvos valstybės", [1, 2, 3]), ("Gediminas", [0, 3]), ("Lietuvos pinigai", [0, 1, 2]), ("Žalgirio", [1, 2])],
    "gam3-organai": [("Judėjimo", [0, 1, 2]), ("Kvėpavimo", [0, 1, 2]), ("Virškinimo", [0, 1]), ("Širdies", [0, 1, 2]), ("Nervų", [0, 1]), ("Pasakyk", [0, 3])],
    "mat3-kartojimas": [("Skaičiai ir veiksmai", [0, 2]), ("Dalys", [0, 2]), ("Skaičiai iki 10", [0, 1]), ("Apvalinimas", [0, 1]), ("Sudėtis ir atimtis", [0, 1]), ("Geometrija", [0, 1, 2, 3]), ("Ilgio ir laiko matai", [0, 1])],
    "vis3-laisve": [("ATR", [0, 2, 3]), ("Vasario", None), ("Laisvės", [0, 1, 2]), ("Valstybė", None), ("Valstybės simboliai", [0, 1, 2]), ("Tauta", None), ("Knygnešiai", [0, 1, 2])],
    "lt3-esamasis": [("Esamasis", None), ("Kaip keičiasi", None), ("Ką veikiame", [0, 4]), ("Dabar", None), ("Skaitome", [0]), ("Sveikinimai", [0])],
}
def summary(subj):
    cfg = SUM.get(subj["key"], None)
    if cfg is None:
        return [{k: v for k, v in m.items() if k in ("h", "li", "tb", "th")} for m in subj["memo"]]
    out = []
    for pre, sel in cfg:
        m = [x for x in subj["memo"] if x["h"].startswith(pre)]
        assert m, pre
        m = m[0]; d = {"h": m["h"]}
        if m.get("tb"):
            d["tb"] = m["tb"] if not isinstance(sel, int) else m["tb"][:sel]; d["th"] = m.get("th", False)
        if m.get("li"):
            d["li"] = m["li"] if not isinstance(sel, list) else [m["li"][i] for i in sel]
        out.append(d)
    return out

def apply(subj):
    subj["sum"] = summary(subj)
    k = subj["key"]
    if k in MAKERS:
        subj["cards"] = MAKERS[k](subj)
    elif subj.get("cardlist"):
        subj["cards"] = subj.pop("cardlist")
    b = BADGE.get(k, {})
    for t in subj["topics"]:
        if t["id"] in b:
            t["bn"] = b[t["id"]]
