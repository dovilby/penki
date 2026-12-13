"""Atvirų klausimų užuominos ir svarbiausios mintys (vaikas pažymi, ką parašė)."""
OPEN = {
"Ką svarbaus pasakojimu „Kalėdų dovanos“ norėjo pasakyti autorė?":
 ("Pagalvok: kodėl Kliukliukas taip stengėsi dėl Piliulės?", ["Paminėtas gerumas ar rūpestis draugu","Pasakyta, kad dovana padaryta su meile ar savo rankomis"]),
"Parašyk trumpą sveikinimą draugui Kalėdų proga: kreipinį, sveikinimą, linkėjimą ir kas sveikina.":
 ("Pradėk nuo kreipinio su šauktuku, pvz., Brangus Jokūbai!", ["Yra kreipinys su šauktuku","Yra sveikinimas","Yra linkėjimas","Parašyta, kas sveikina"]),
"Kaip patikrinsi, ar žodyje „rūkas“ rašyti u ar ū? Paaiškink savais žodžiais.":
 ("Kaip tariamas garsas – ilgai ar trumpai? Ar jis kirčiuotas?", ["Aiškiai ištariu žodį (rū-kas)","Garsas kirčiuotas ir ilgas","Todėl rašau ū"]),
"Sugalvok sakinį, kuriame būtų žodžiai „lyja“ ir „lijo“. Paaiškink, kodėl jie rašomi skirtingai.":
 ("Ištark abu žodžius: kuriame garsas ilgas, kuriame trumpas?", ["Sakinyje yra abu žodžiai: lyja ir lijo","Lyja – tariame ilgai, todėl y","Lijo – tariame trumpai, todėl i"]),
"Kodėl žodis „rugiagėlė“ rašomas su ia?":
 ("Iš kokių dviejų žodžių sudarytas šis žodis?", ["Tai sudurtinis žodis (rugys + gėlė)","Po minkšto priebalsio tarp sudurtinio žodžio dalių rašome ia"]),
"Kodėl „ledas“ rašome su e, o „Aliaska“ – su ia?":
 ("Kuris žodis lietuviškas, o kuris atėjęs iš kitos kalbos?", ["Ledas – lietuviškas žodis, kamiene rašome e","Aliaska – nelietuviškos kilmės žodis, rašome ia"]),
"Kas yra supanašėjimas? Pateik pavyzdį ir tikrinamąjį žodį.":
 ("Pagalvok apie žodį dirbti: ką girdime ir ką rašome?", ["Priebalsis tariamas panašiai į šalia esantį","Yra pavyzdys (pvz., dirbti – tariame [p])","Yra tikrinamasis žodis (pvz., dirba)"]),
"Kodėl žodį „pusseserė“ rašome su dviem s?":
 ("Iš kokių dalių sudarytas žodis?", ["Tai susiliejimas: pus(ė) + seserė","Tariame vieną s, bet rašome abu"]),
"Kada rašome j, nors girdime i? Pateik pavyzdį.":
 ("Prisimink sutrumpintą vietininką: pievoje → ...", ["Sutrumpinto vietininko gale","Yra pavyzdys (pievoj, kėdėj)"]),
"Kodėl „joja“ rašome be minkštumo ženklo, o „važiuoja“ – su juo?":
 ("Ar priebalsis j visada minkštas?", ["Po j minkštumo ženklo nerašome, nes j visada minkštas","Važiuoja: ž prieš uo minkštas, todėl rašome i"]),
"Kodėl žodyje „paima“ nėra dvibalsio, o žodyje „laimė“ yra?":
 ("Suskiemenuok abu žodžius.", ["Pa-i-ma: a ir i skirtinguose skiemenyse","Lai-mė: a ir i viename skiemenyje – dvibalsis ai"]),
"Kodėl „žvyrduobė“ rašoma su y, nors yr yra viename skiemenyje?":
 ("Iš kokių dviejų žodžių sudarytas šis žodis?", ["Tai sudurtinis žodis: žvyras + duobė","Toks dvigarsis išlaiko y (kaip žodyje žvyras)"]),
"Kodėl „vyras“ rašome su y, o „virti“ – su i?":
 ("Suskiemenuok abu žodžius: kur yra mišrusis dvigarsis?", ["Vy-ras: r kitame skiemenyje, girdime ilgą y","Vir-ti: ir viename skiemenyje – mišriojo dvigarsio i trumpas"]),
"Parašyk 3 sakinius angliškai apie savo vakar dieną Past Simple laiku. Panaudok went, came ir said.":
 ("Pradėk nuo Yesterday I ...", ["Parašyti 3 sakiniai","Panaudoti went, came ir said","Sakiniai prasideda didžiąja raide"]),
"What would you give to someone? Parašyk 2 sakinius angliškai: kam ir ką padovanotum.":
 ("Pradėk nuo I would give ...", ["Parašyti 2 sakiniai angliškai","Pasakyta, kam padovanotum","Pasakyta, ką padovanotum"]),
"Kodėl žmonės paprašė Mikalojaus tapti vyskupu? Atsakyk angliškai 1–2 sakiniais.":
 ("Koks žmogus buvo Mikalojus? (good, kind)", ["Atsakymas angliškai","Parašyta, kad jis buvo geras (good, kind)","Paminėta: asked him to be their bishop"]),
"Kuo panašūs ir kuo skiriasi Mindaugas ir Vytautas Didysis?":
 ("Kas buvo vainikuotas karaliumi, o kas laimėjo Žalgirio mūšį?", ["Panašumas: abu – stiprūs Lietuvos valdovai","Mindaugas vainikuotas karaliumi","Vytautas karūnos nesulaukė, bet laimėjo Žalgirio mūšį"]),
"Kodėl Vytis svarbus ir šiandien?":
 ("Kur šiandien matome Vytį?", ["Vytis – Lietuvos herbas ir šiandien","Jis primena mūsų istoriją ir valdovus"]),
"Kodėl Lietuvai buvo naudinga kviesti šių profesijų žmones?":
 ("Ką atvykę amatininkai ir pirkliai atnešė į Lietuvą?", ["Atnešė žinių ir įgūdžių","Augo miestai, amatai ir prekyba","Stiprėjo valstybė"]),
"Kodėl Gedimino laiškai ypač svarbūs Vilniaus istorijai?":
 ("Kuriais metais ir kas pirmą kartą paminėta laiškuose? Ką Gediminas padarė Vilniui?", ["1323 m. Gedimino laiške pirmą kartą paminėtas Vilnius","Gediminas paskelbė Vilnių sostine (išgarsino Europoje)"]),
"Kaip buvo sukurta Lietuvos valstybė?":
 ("Prisimink: kas? kada? kaip? kodėl?", ["Apie 1240 m. Mindaugas suvienijo lietuvių žemes","Kaip: vienus įtikino žodžiais ar dovanomis, prieš kitus kovojo","Kodėl: grėsė kalavijuočiai ir kryžiuočiai"]),
"Kodėl Mindaugui buvo svarbu tapti vainikuotu karaliumi?":
 ("Ką karūna davė valdovui ir valstybei?", ["Įtvirtinti savo valdžią","Prilygti kitiems Europos valdovams (popiežiaus parama)","Lietuva tapo pripažinta Europoje"]),
"Kodėl krikštas buvo naudingas Lietuvai? Nurodyk dvi priežastis.":
 ("Pagalvok apie kryžiuočius ir apie Vakarų Europą.", ["Kryžiuočiai nebegalėjo nevaržomai pulti krikščioniškos šalies","Sąjungininkė Lenkija arba plito raštas, mokyklos, prekyba"]),
"Kodėl Vytautas vadinamas Didžiuoju?":
 ("Kokia buvo Lietuva jo laikais? Kokį mūšį laimėjo?", ["Lietuva tapo viena didžiausių ir galingiausių Europos valstybių","Žalgirio mūšyje įveikti kryžiuočiai","Taika: augo miestai, amatai, prekyba, mokyklos"]),
"Kuo mums svarbi pergalė Žalgirio mūšyje?":
 ("Kas nutiko kryžiuočių galybei? Kada minime pergalę?", ["Sutriuškinta kryžiuočių galybė","Užkirstas kelias Lietuvos naikinimui","Pergalę minime liepos 15-ąją"]),
"Palygink Gediminą ir Vytautą Didįjį: ką kiekvienas nuveikė Lietuvai?":
 ("Gediminas – laiškai; Vytautas – mūšis.", ["Gediminas kvietė amatininkus ir pirklius","Jo laiškuose paminėtas Vilnius","Vytautas laimėjo Žalgirio mūšį, Lietuva tapo viena didžiausių Europos valstybių"]),
"Kas galėjo nutikti, jei Lietuva nebūtų pasikrikštijusi?":
 ("Kuo teisinosi kryžiuočiai, puldami Lietuvą?", ["Kryžiuočiai būtų toliau puldinėję Lietuvą","Teisindamiesi, kad puola pagonis"]),
"Paaiškink, kaip apskaičiuotum reiškinio 5 870 + d reikšmę, kai d = 2 095.":
 ("Ką įrašysi vietoj raidės d?", ["Vietoj d įrašau 2 095","Sudedu: 5 870 + 2 095","Atsakymas 7 965"]),
"Miuziklą žiūrėjo 655 mokiniai, o lėlių teatrą – a mokinių mažiau. Sugalvok triženklį skaičių a, mažesnį už 500, ir išspręsk uždavinį.":
 ("Triženklis skaičius – nuo 100 iki 999. Kuris veiksmas: „mažiau“?", ["Pasirinktas triženklis a, mažesnis už 500","Sprendimas: 655 − a","Teisingai apskaičiuota ir parašytas atsakymas"]),
"Paaiškink, kaip rasi lygties x + 14 = 61 sprendinį.":
 ("x – nežinomas dėmuo. Kaip randamas nežinomas dėmuo?", ["Iš sumos 61 atimu žinomą dėmenį 14","x = 47","Patikrinu: 47 + 14 = 61"]),
"Kuo skiriasi nežinomo turinio ir nežinomo atėminio radimas?":
 ("Turinys – iš kurio atimame. Atėminys – kurį atimame.", ["Turinį randame: skirtumas + atėminys","Atėminį randame: turinys − skirtumas"]),
"Sugalvok uždavinį, kurį sprendžiant reikia rasti nežinomą atėminį. Išspręsk jį.":
 ("Pvz., turėjai pinigų, kažką nusipirkai, kiek liko – žinai. Kiek kainavo?", ["Sugalvotas uždavinys su nežinomu atėminiu","Užrašyta lygtis (pvz., 50 − x = 18)","Teisingai rastas x ir parašytas atsakymas"]),
"Kaip patikrinsi, ar teisingai išsprendei lygtį 20 : x = 5?":
 ("Ką darome su rastu skaičiumi tikrindami?", ["Vietoj x įrašau rastą skaičių (4)","20 : 4 = 5 – lygybė teisinga"]),
"Sugalvok uždavinį, kurį galima išspręsti reiškiniu 14 + 5 · 9.":
 ("Kas kartojasi 5 kartus po 9? Kas yra 14?", ["Uždavinyje yra 14 ir 5 kartus po 9","Užduotas klausimas „kiek iš viso?“","Atsakymas 59"]),
"Sugalvok savo uždavinį, kurį sprendžiant reikia dviejų veiksmų. Užrašyk sprendimą vienu reiškiniu.":
 ("Pvz., nupirkai kelis vienodus daiktus ir dar kažką.", ["Uždavinyje reikia dviejų veiksmų","Sprendimas užrašytas vienu reiškiniu","Teisingai apskaičiuota ir parašytas atsakymas"]),
"Kodėl Gediminas laikomas išmintingu valdovu?":
 ("Ką Gediminas suprato apie valstybę? Ką jis darė?", ["Suprato, kad tautą išgelbės stipri valstybė","Taikiai sugyveno įvairių tikėjimų ir tautų žmonės","Sąjunga su Lenkija arba kvietė amatininkus ir pirklius"]),
"Kodėl Lietuvai buvo naudinga, kad ją ilgai valdė Gediminaičių dinastija?":
 ("Kuo savas valdovas geresnis už svetimą? Kaip giminė išgarsėjo?", ["Savas valdovas rūpinosi tėvyne ir žmonėmis","Giminė susigiminiavo su kitų šalių valdovais, tapo žinoma Europoje"]),
"Pažiūrėk aplinkui. Parašyk 2 sakinius apie tai, ką žmonės veikia dabar.":
 ("Ką dabar daro mama, brolis, katinas? Paklausk: ką veikia?", ["Parašyti 2 sakiniai","Veiksmažodžiai nusako, kas vyksta dabar (pvz., skaito, žiūri)","Sakiniai prasideda didžiąja raide ir baigiasi tašku"]),
"Paaiškink, kaip parašysi žodį, kuris atsako į klausimą „ką veikiame?“, jei žinai žodį „galvoja“.":
 ("Ką pridedame, kai kalbame apie save ir kitus (mes)?", ["Prie žodžio pridedu -me","Gaunu galvojame"]),
"Parašyk 3 sakinius apie tai, ką tavo šeima veikia prieš šventes. Rašyk esamuoju laiku.":
 ("Ką veikia mama, tėtis? Ką veiki tu? Ką veikiate visi kartu?", ["Parašyti 3 sakiniai","Visi veiksmažodžiai esamojo laiko (puošiame, kepa...)","Sakiniai prasideda didžiąja raide ir baigiasi tašku"]),
"Kuo skiriasi žodžiai „neša“ ir „nešė“? Paaiškink.":
 ("Kada vyksta veiksmas: dabar ar anksčiau?", ["Neša – vyksta dabar (esamasis laikas)","Nešė – vyko anksčiau"]),
"Sugalvok po sakinį su žodžiais „randa“ ir „rado“. Kuo jie skiriasi?":
 ("Pradėk: Šiandien ... randa ... Vakar ... rado ...", ["Yra sakinys su žodžiu randa","Yra sakinys su žodžiu rado","Paaiškinta: randa – dabar, rado – anksčiau"]),
}
OPEN.update({
"Kodėl augalo ląstelė, palyginti su gyvūno ląstele, yra tvirtesnė ir sunkiau pažeidžiama?":
 ("Kokią dalį turi augalo ląstelė, bet neturi gyvūno ląstelė?", ["Augalo ląstelė turi ląstelės sienelę","Sienelė saugo nuo pažeidimų ir suteikia formą","Gyvūno ląstelė sienelės neturi"]),
"Kuo panašūs ir kuo skiriasi vienaląsčiai ir daugialąsčiai organizmai?":
 ("Iš kiek ląstelių sudaryti vieni ir kiti? Kas atlieka darbus?", ["Panašumas: sudaryti iš ląstelių","Vienaląsčiai – viena ląstelė atlieka visus darbus","Daugialąsčiai – daug ląstelių, jos atlieka skirtingus darbus"]),
"Kodėl ropliai gali gyventi dykumose, o varliagyviai – ne?":
 ("Palygink jų odą ir kur jie veisiasi.", ["Roplių oda sausa, su raginiais žvynais","Ropliai veisiasi sausumoje","Varliagyvių oda drėgna, jie veisiasi tik vandenyje"]),
"Kodėl prisitaikymo prie gyvenamosios aplinkos požymiai svarbūs ne tik vienam organizmui, bet ir visai rūšiai?":
 ("Kas nutiktų rūšiai, jei organizmai neišgyventų?", ["Padeda išlikti ir susilaukti palikuonių","Rūšis neišnyksta","Požymiai perduodami iš kartos į kartą"]),
"Kaip skirtingai žiemą išgyvena šaltakraujai ir šiltakraujai gyvūnai?":
 ("Prisimink: sąstingis, riebalų sluoksnis, kailis, įmygis, migracija.", ["Šaltakraujai sustingsta (gyvybiniai procesai sulėtėja)","Šiltakraujai užsiaugina riebalų sluoksnį, sutankėja kailis ar plunksnos","Paminėtas įmygis arba paukščių migracija"]),
"Paaiškink, kodėl rudenį pasodintos tulpės puikiai ištveria žiemos šalčius.":
 ("Iš kokio krašto kilusios tulpės ir koks ten klimatas?", ["Tulpės kilusios iš Vidurinės Azijos","Ten vyrauja šaltos žiemos"]),
"Pingvinai neskraido. Kokie požymiai leidžia juos laikyti paukščiais?":
 ("Prisimink paukščių požymius: kūno danga, galūnės, kiaušiniai.", ["Kūną dengia plunksnos","Priekinės galūnės – sparnai","Deda kietu lukštu dengtus kiaušinius ir juos peri"]),
})
def apply(subj):
    OPEN.update(subj.pop("openkp",{}))
    n=0
    for t in subj["topics"]:
        for q in t["q"]+t.get("h",[]):
            if q.get("k")=="open":
                if q["q"] not in OPEN: raise SystemExit("NO KP: "+q["q"])
                q["hint"],q["kp"]=OPEN[q["q"]]; n+=1
    return n
