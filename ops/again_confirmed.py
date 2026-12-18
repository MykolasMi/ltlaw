"""Findings from the second search of all 908 laws: confirmed by Claude in the text on 2026-12-16, after two AI readers. Same form as ops/rest_confirmed.py:
G: (level, report id, type, what, why, other places, {overrides}). HAND: looked at and not made a finding, with the reason. Read by ops/whole_law_findings.py."""

_RIBA = "Riba aprašyta dvejopai: lygiai tiek turinčiam galioja arba abi taisyklės, arba nė viena."
LIKELY, DOUBT, NO = "tikėtina", "abejotina", "ne klaida"

G = [
    # ---------------------------------------------------------------- PR: two rules of one law
    (2, "a60ad439f71b", "PR", "Sprendimui nesuteikti akcininkams pirmumo teisės 2 punktas (per nuorodą į 19 straipsnio 3 dalies 10 punktą) reikalauja 2/3 balsų, o 3 punktas tam pačiam sprendimui – 3/4.", "Nuo to priklauso, ar susirinkimo sprendimas priimtas teisėtai.", ["19/3/10", "~"]),
    (2, "df620b4e6c20", "PR", "6.228^7 straipsnio 7 dalis leidžia kitiems įstatymams nustatyti papildomų informavimo reikalavimų nuotolinėms sutartims, o 6.228^8 straipsnio 8 dalis tai draudžia.", "Nuo to priklauso, ką pardavėjas privalo pranešti pirkėjui internetu.", ["~"]),
    (2, "7fc962e658d9", "PR", "Informaciją darbo taryboms liepta duoti ne vėliau kaip prieš 7 darbo dienas iki konsultacijų, o konsultacijas pradėti per 5 dienas nuo informacijos gavimo. Abiejų terminų kartu laikytis neįmanoma.", "Grupės darbuotojų atleidimo tvarka; ją pažeidus atleidimas gali būti ginčijamas.", ["~"]),
    (2, "50a45153595a", "PR", "Pirmas sakinys sako, kad šio kodekso ir kitų bausmių vykdymo įstatymų kolizijos atveju taikomas kodeksas, antras – kad taikomas švelnesnis nuteistajam įstatymas.", "Kai kitas įstatymas švelnesnis, neaišku, kurį taikyti nuteistajam.", ["~"]),
    (2, "9d23293e7c46", "PR", "5 dalis leidžia atšaukti etikos kontrolierių, kai juo nepasitiki 2/3 Tarybos narių, o 6 dalies baigtiniame atleidimo pagrindų sąraše tokio pagrindo nėra.", "Nuo to priklauso, ar atleidimas prieš laiką teisėtas.", ["15/6"]),
    (2, "6e13543fe7f5", "PR", "5 dalis leidžia atleisti vidaus audito tarnybos vadovą, kai juo nepasitiki 2/3 Tarybos narių, o 6 dalies baigtiniame atleidimo pagrindų sąraše tokio pagrindo nėra.", "Nuo to priklauso, ar atleidimas prieš laiką teisėtas.", ["17/6"]),
    (2, "5e158152f7c6", "PR", "18 straipsnis apskaitos vienetus leidžia skirti tik viešų įkrovimo prieigų operatoriams, o 17 straipsnio 10 dalis juos suteikia ir vežėjams bei geležinkelio įmonėms.", "Nuo to priklauso, ar vežėjai gauna parduodamus apskaitos vienetus.", ["~"]),
    (2, "b8008cfc46f9", "PR", "Rektoriui leista panaikinti laipsnį dėl bet kokio teisės aktų pažeidimo, o 8 ir 33 straipsniai reikalauja šiurkštaus pažeidimo.", "Nuo to priklauso, kada iš žmogaus galima atimti diplomą.", ["~"]),
    (2, "838e38b42e4b", "PR", "1 dalis įstatymą taiko tik nuolatiniams Lietuvos teritorijų gyventojams, o 2 dalis statusą pripažįsta neatsižvelgiant į gyvenamąją vietą represavimo metu.", "Nuo to priklauso, kas gali gauti nukentėjusio asmens statusą.", ["8/2"]),
    (2, "a5c14d8146c4", "PR", "Panaikinus licencijos kopiją pagal 11 dalies 3 punktą, 6 dalis naują leidžia gauti po 6 mėnesių, o 13 dalis – tik po 12.", "Nuo to priklauso, kada vežėjas vėl gali dirbti su ta transporto priemone.", ["8^1/13"]),
    (2, "527f3bea80e9", "PR", "2 dalis atliekančiam karo tarnybą diplomatui garantuoja tik einamas pareigas, o 3 dalis – eitas arba lygiavertes.", "Nuo to priklauso, į kokias pareigas diplomatas turi teisę grįžti.", ["~"]),
    (3, "b7d79fe26e39", "PR", "215 straipsnis ikiteisminio tyrimo teisėjui leidžia nutraukti tyrimą, o 170 straipsnio 4 dalis tokį sprendimą palieka prokurorui ir išimtimi nurodo tik 214 straipsnį.", "Išimčių sąraše trūksta 215 straipsnio.", ["~"]),
    (3, "515a8c2056a5", "PR", "6.327 straipsnis pardavėjo atsakomybę sieja su nuosavybės teisės perėjimu, o 6.333 straipsnis – su daikto perdavimu.", "Kai šie momentai nesutampa, neaišku, kas atsako už tarp jų atsiradusį trūkumą.", ["~"]),
    (3, "a265c17484cf", "PR", "43 straipsnis leidimo nekomerciniams užsienio orlaivių skrydžiams nereikalauja niekada, o 45 straipsnis – tik jei orlaivis registruotas ICAO valstybėje.", "Nuo to priklauso, ar ne ICAO valstybės orlaiviui reikia leidimo.", ["45/1"]),
    (3, "5c3345a1b2b6", "PR", "11 dalies 6 punkto (sustabdyta akreditacija) atveju 12 dalis teisę atnaujina atnaujinus akreditaciją, o 13 dalis – baigus veiklos patikrinimą. Tikėtina, kad 13 dalyje turėtas omenyje kitas punktas.", "Neaišku, kada įmonė vėl gali tikrinti tachografus.", ["8^6/11/6", "~"]),
    (3, "718357f4c451", "PR", "2 dalis nurodo, kad keturių mėnesių terminas sustabdomas pagal 6 dalį arba pratęsiamas pagal 7 dalį, bet jį pratęsti leidžia ir 4 dalis.", "Išimčių sąraše trūksta 4 dalies.", ["11/4"]),
    (3, "860636a86e50", "PR", "Sprendimui dėl 3–4 klasės leidimo duota 90 dienų, o apie atsisakymą jį išduoti liepta pranešti per 45 dienas nuo prašymo.", "Pranešti gali tekti anksčiau, negu baigiasi sprendimo terminas.", ["10^2/3/1"]),
    (3, "0160a111dbec", "PR", "Lygiai 2,5 džaulio ginklui įstatymas netaikomas, bet 6 straipsnis tokį pneumatinį ginklą priskiria D kategorijai.", _RIBA, ["~"]),
    (4, "a48190dd0518", "PR", "Išmoka priklauso išdirbus „daugiau negu 5 metus“, o jos dydis nustatytas „nuo 5 iki 10 metų“.", _RIBA, ["~"]),
    (4, "7e39779eb833", "PR", "1 dalis konkurso nereikalauja tik išvardytais atvejais, o 9 dalis leidžia priimti be konkurso dar vienu, 1 dalyje neminimu.", "Išimčių sąraše trūksta 9 dalies.", ["72/9"]),
    (2, "49a7338720e6", "PR", "Kai nepilnametis patyrė nežymų sutrikdymą, jam tinka ir 4 punktas (40 BSI), ir 3 punktas (60 BSI), nes 3 punkto išimtyse 4 punktas nenurodytas. Ta pati klaida – 3 dalyje (50 ir 80 BSI).", "Nuo to priklauso nukentėjusiam vaikui mokamos kompensacijos riba.", ["~"], {"place": "7 str. 2 d. 3 p. ir 3 d. 3 p."}),
    (2, "1b964b1d113f", "PR", "Vienas sakinys nuomotoją įpareigoja nuomos mokestį perskaičiuoti savo lėšomis, kitas sako, kad perskaičiavimo išlaidas padengia nuomininkas.", "Nuo to priklauso, kas moka už perskaičiavimą.", ["~"]),
    (3, "ed0b4c3c26f1", "PR", "9 dalis fondo lėšas leidžia naudoti tik 4 dalyje nurodytais tikslais, o 10 dalis leidžia jas skolinti kitų valstybių sistemoms. 4 dalyje tokio tikslo nėra.", "Pažodžiui skolinti negalima, nors sąlygos tam nustatytos.", ["16/9", "16/4"]),
    (3, "c0720e0fa711", "PR", "Nepiniginiais įnašais darbai būti negali, bet 11 straipsnis liepia įstatuose nustatyti, kaip darbo sąnaudos įskaitomos į įnašus.", "Nuo to priklauso, ar sodininkas gali atidirbti vietoj mokėjimo.", ["~"]),
    (3, "abff28aee665", "PR", "10 straipsnio 8 dalis visus didelės vertės duomenų rinkinius liepia teikti nemokamai, o 16 straipsnio 4 dalis bibliotekoms, muziejams ir archyvams šio reikalavimo netaiko.", "Nuo to priklauso, ar šios įstaigos gali imti mokestį.", ["16/4"]),
    (3, "9c72721a1604", "NG", "2 punktas išspausdintas du kartus. Viename variante išimtis taikoma ir viešosioms įstaigoms, kitame – ne.", "Nuo to priklauso, ar savivaldybės viešoji įstaiga privalo pirkti per centrinę perkančiąją organizaciją.", ["~"]),
    (3, "2452954b7be9", "PR", "Pirmoje dalies pusėje kalbama apie stambų arba valstybei svarbų projektą, antroje, apie susitarimą dėl nuostolių, – tik apie stambų.", "Neaišku, su kuo tariamasi dėl nuostolių, kai projektas svarbus valstybei.", ["~"]),
    (4, "fd729303cf5f", "PR", "Gyventojų skaičiaus ribos sutampa: pavyzdžiui, lygiai 250 000 patenka ir į 2, ir į 3 punktą.", _RIBA, ["~"]),
    (4, "9ab68fe0afa6", "PR", "Pagal tą patį nutarimą Nr. 440 8 straipsnyje išvardyti penki miestai, o 12 straipsnyje – šeši (su Marijampole).", "Pereinamoji nuostata, jau įvykdyta.", ["~"]),
    (4, "8b23c964a7db", "SV", "Parašyta „Teisės aktų registro informacinėje sistemoje“; kitur šiame įstatyme – Teisės aktų informacinė sistema.", "Tai dvi skirtingos sistemos; neaišku, kur skelbti vertinimą.", ["~"]),
    (2, "1a80c58448dc", "PR", "61 straipsnis pareigūnus atleisti paveda direktoriui ir išimtį daro tik 18 straipsnio 1 ir 2 dalims, o direktoriaus pavaduotojus pagal 18 straipsnio 3 dalį atleidžia Vyriausybė.", "Pažodžiui pavaduotojus gali atleisti du skirtingi subjektai.", ["18/3"]),
    (2, "9756775be2e7", "PR", "Žemės ūkio agentūrai leista skirti baudą pagal šį įstatymą, o 12^5 straipsnis visas bylas ir baudas paveda Valstybinei maisto ir veterinarijos tarnybai be išimčių.", "Nuo to priklauso, ar agentūros paskirta bauda teisėta.", ["12^5/1"]),
    (3, "52529c2d2d3b", "PR", "9 dalis sako, kad generalinio direktoriaus įgaliojimai nutrūksta jį atleidus dėl nepasitikėjimo, o 5 dalyje tokio atleidimo pagrindo nėra.", "Neaišku, ar direktorių galima atleisti dėl nepasitikėjimo.", ["13/5"]),
    (3, "785c88b5c99e", "PR", "Galutinę kandidatų eilę sąraše čia nustato tik Vyriausioji rinkimų komisija, o pagal 171 straipsnį savivaldybių tarybų rinkimuose – savivaldybės rinkimų komisija.", "Nuo to priklauso, kieno sprendimu dalijami mandatai.", ["171/1"]),
    (3, "8790e099112f", "PR", "Skiriamas ir apylinkės teismo skyriaus pirmininkas, bet atleidžiančiųjų sąraše jo nėra.", "Nepasakyta, kas jį atleidžia iš pareigų.", ["74/3"]),
    (3, "f4b8d19749e0", "PR", "Skatinimo taisyklėje neminimi Seimo priimti valstybės tarnautojai, nors 25 straipsnis juos mini. Tas pats – 34 straipsnio 2 dalyje.", "Nepasakyta, kas juos skatina.", ["~"], {"place": "22 str. 1 d. ir 34 str. 2 d."}),
    (3, "c0d414689443", "PR", "Čia rašoma, kad per 6.751 straipsnio 2 dalies terminą sutartį gali nutraukti keliautojas, o toje dalyje terminas skirtas kelionių organizatoriui.", "Pirkėjui pateikiama klaidinga informacija, kas gali nutraukti sutartį.", ["6.751/2"]),
    (3, "47298003d7fa", "PR", "Leidimas naikinamas, jei pažeidimai nepašalinti „per nustatytą terminą“, bet 7 dalis jokio termino nustatyti neliepia.", "Neaišku, kada leidimą galima panaikinti.", ["33/7"]),
    (4, "9a0da0b25e0d", "PR", "Licencija naikinama įmonę įspėjus apie galimą sustabdymą „pagal 5 dalį“, o 5 dalyje kalbama apie įspėjimą dėl panaikinimo.", "Vienoje vietoje pavartotas ne tas žodis.", ["23/5"]),
    (4, "e6f94cd1237a", "PR", "1 dalis visą įstatymą, išskyrus 3 dalį, įsigalioja 2015 m. rugpjūčio 1 d., o 2 dalis 4 straipsniui nustato 2016 m. gegužės 1 d.", "Išimčių sąraše trūksta 2 dalies; datos jau praėjusios.", ["~"]),
    # ---- read again in the text on 2026-12-17
    (3, "2cc4bfb215ae", "PR", "39 straipsnio 5 dalis kaimo plėtros žemėtvarkos projektus tvirtinti paveda merui (ar jo įgaliotam administracijos direktoriui), o 32 straipsnio 3 dalies 7 punktas – Nacionalinei žemės tarnybai.", "Nuo to priklauso, kas teisėtai tvirtina projektą.", ["32/3/7"]),
    (3, "3c0015dbcf6d", "PR", "Ūkio subjektas, siekiantis įgyti teisę rengti jūrininkus, turi atitikti reikalavimą – būti „įgijęs teisę rengti jūrininkus“.", "Pažodžiui reikalavimo neįmanoma įvykdyti prieš sprendimą suteikti teisę.", ["~"]),
    (4, "c1a9f0be8f9f", "PR", "Koeficientas K čia apibrėžiamas „už laikotarpį po 1994 metų“, o 47 straipsnyje ir šio straipsnio 4 dalyje – „nuo 1994 metų“.", "Kalbama apie tą patį koeficientą, pagal kurį pensija mokėta 2017 m. gruodį, todėl poveikis mažas.", ["~"]),
    (4, "66bba8ac9259", "PR", "4 dalis sako, kad stebėtojų taryba funkcijas pradeda kitą dieną po išrinkimo, o 8 dalis – kai pasibaigia ją išrinkęs susirinkimas.", "Neaišku, nuo kada taryba gali priimti sprendimus; skirtumas nedidelis.", ["~"]),
    # ---------------------------------------------------------------- ND: the reference points to the wrong place
    (3, "c9c648c3dcee", "ND", "Nurodytos 5 ir 6 dalyse nustatytos pareigos, bet 5 dalyje pareigų nėra; jos nustatytos 6 ir 7 dalyse.", "Pažodžiui teismas negali skirti 7 dalyje numatytų pareigų.", ["75/5", "75/7"]),
    (3, "fb47f0a4b618", "ND", "Nurodyti 1 dalies kriterijai, bet šio straipsnio 1 dalyje jų nėra; kriterijai yra 127 straipsnio 1 dalyje.", "Nuo to priklauso, kokiu pagrindu galima skųsti bylos sustabdymą.", ["127/1"]),
    (3, "9bc23f79850b", "ND", "Skundą liepta nagrinėti 662 straipsnio tvarka, bet ji skirta tik prašymams dėl kito pagrindo (658 straipsnio 1 dalies 5 punkto).", "Neaišku, kokia tvarka nagrinėjamas šis skundas.", ["662/1"]),
    (3, "c987179285b4", "ND", "Nurodytas LIX skyriaus ketvirtasis skirsnis, o 816 straipsnis tą pačią pripažinimo tvarką nurodo LX skyriuje.", "Užsienio teismo sprendimo vykdymo sąlyga rodo ne į tą skyrių.", ["816/2"]),
    (3, "58dc64f661b5", "ND", "Parašyta „šiame straipsnyje nurodytas baudas“, bet baudos nustatytos 33^1 straipsnyje.", "Baudų skyrimo taisyklė rodo į straipsnį be baudų.", ["33^3/4"]),
    (3, "088acaf17f7f", "ND", "Galutinės ataskaitos terminas skaičiuojamas nuo 1 punkte nurodyto pranešimo, bet 1 punkte yra ankstyvasis perspėjimas, o pranešimas apie incidentą – 2 punkte.", "Nuo to priklauso, nuo kada skaičiuojamas terminas.", ["18/4/2"]),
    (3, "7fdf1527e509", "ND", "Nurodyta 3 dalyje nustatyta mažinimo tvarka, bet ji yra 4 dalyje.", "Nuo to priklauso, kaip mažinami pensijos koeficientai.", ["47/3", "47/4"], {"quote": "dalyvavusiems pensijų kaupime – sumažinti šio straipsnio 3 dalyje nustatyta tvarka"}),
    (3, "0ed1aaa2dd3a", "ND", "Parašyta „šios dalies 2–4 punktuose“, bet 2 dalis punktų neturi; sprendimai išvardyti 1 dalies 2–4 punktuose.", "Sąlyga nutraukti sutartį rodo į nesamus punktus.", ["31^1/1"]),
    (3, "886aab60f845", "ND", "Alternatyvios sankcijos nurodytos taikyti pagal 4 dalį, bet jos išvardytos 3 dalyje.", "Sankcijų skyrimo pagrindas nurodytas klaidingai.", ["112/3"]),
    (3, "8b77b514ff75", "ND", "Nurodyti 9 straipsnio 4 dalies įpareigojimai, bet joje – kainų reikalavimai; įpareigojimai didelę įtaką turintiems asmenims yra 9 dalyje. Tas pats – 11 straipsnio 8 dalyje.", "Rinkos tyrimo etapas rodo ne į tą taisyklę.", ["9/9", "9/4"], {"place": "11 str. 4 d. 4 p. ir 8 d."}),
    (3, "24d2c4698e58", "ND", "Nurodyta 26^3 straipsnio 2 dalis, bet aprašytas atvejis yra to straipsnio 4 dalyje.", "Banko pertvarkymo reikalavimo skaičiavimas rodo ne į tą dalį.", ["26^3/2", "26^3/4"]),
    (3, "fdb9477b76da", "ND", "Paviršinių nuotekų kainai nurodyta 32 straipsnio 2 dalis, bet ji apie geriamojo vandens tiekėjus; paviršinės nuotekos ir investicijų grąža yra 3 dalyje.", "Kainos skaičiavimo pagrindas nurodytas klaidingai.", ["32/2", "32/3"]),
    (3, "b9f1968ecc84", "ND", "Informaciją apie sertifikato sustabdymą nurodyta teikti pagal 37 straipsnio 1 dalį, bet ten kalbama tik apie sąrašus.", "Neaišku, kuriuo atveju sustabdomas mašinisto pažymėjimas.", ["37/1"]),
    (3, "77af483efa84", "ND", "Baudą nurodyta skirti 70 straipsnio 2 dalies tvarka, bet ten tik terminas; baudų skyrimas – 71 straipsnyje.", "Baudos skyrimo tvarka rodo ne į tą straipsnį.", ["70/2", "71/1"]),
    (3, "c4c810dc7fcb", "ND", "Dujų gavybai nurodyta priedo 4 dalis, bet gavyba yra 6 dalyje.", "Nuo to priklauso, kuri taisyklė taikoma dujų gavybai.", ["~"]),
    (3, "415a6078393b", "ND", "Dėl laimėjimo pažymos nurodyta 28 straipsnio 7 dalis, bet ji apie žaidėjo amžių; pažyma – 22 straipsnio 6 dalyje.", "Pareiga pateikti dokumentą siejama ne su tuo reikalavimu.", ["28/7", "22/6"]),
    (3, "ba28f008f17a", "ND", "Akcijų keitimo išimtims nurodyta 4 dalis, bet ji tik riboja priemoką pinigais; išimtis yra 8 dalyje. Tas pats – 2 dalies 2 punkte.", "Nuo to priklauso, kurios akcijos nekeičiamos skaidant bendrovę.", ["39/4", "39/8"], {"place": "39 str. 1 d. 2 p. ir 2 d. 2 p."}),
    (3, "fc91e93efed0", "ND", "Dėl terminų nurodyta 9 straipsnio 8 dalis, bet joje termino nėra; jie nustatyti 9 dalyje.", "Nuo to priklauso, nuo kada skaičiuojamas terminas.", ["9/8", "9/9"]),
    (3, "ab84ab034978", "ND", "Nurodytos 2 punkte nustatytos mažiausia ir didžiausia įmoka, bet 2 punkte yra tik didžiausia.", "Mažiausia įmoka už savavališkos statybos įteisinimą nenustatyta.", ["~"]),
    (3, "7418479de95e", "ND", "Nurodytos 12 straipsnio 4 dalies sąlygos, bet gyvenimo Lietuvoje sąlygos priedui gauti yra 5 dalyje.", "Nuo to priklauso, kada nutraukiamas priedo mokėjimas.", ["12/4", "12/5"]),
    (4, "93cbae2d4ceb", "ND", "Nurodytos 5 dalyje nurodytos institucijos, bet jos įvardytos 3 dalyje; kitame punkte nurodyta teisingai.", "Vieta suprantama iš kito punkto.", ["17/5", "17/2/11"]),
    (4, "63ecb42b233e", "ND", "Trūkumus taisyti nurodyta pagal 9 dalį, bet tvarka yra 7 dalyje; pati 9 dalis nurodo teisingai.", "Vieta suprantama iš 9 dalies.", ["27/9", "27/7"]),
    (4, "9bd8fc300fca", "ND", "Nurodyta 4 straipsnio 4 dalis, bet straipsnis dalių neturi; tai 4 punktas.", "Vieta suprantama.", []),
    (4, "a88434e2d85c", "ND", "Parašyta „šio straipsnio 5 punktą“, nors punktai yra 20 dalyje; turėtų būti „šios dalies“. Tas pats – 3 punkte.", "Vieta suprantama.", [], {"place": "39 str. 20 d. 3 ir 6 p."}),
    (4, "b7b33613d244", "ND", "Tarp taikomų punktų paliktas 3 punktas, kuris neteko galios 2024-04-01.", "Nuoroda į panaikintą punktą.", ["631/1/3"]),
    (4, "520b7b390cee", "ND", "Nurodyti 2–6 punktai, bet 6 punktas neteko galios 2026-01-01; 2 dalyje jau rašoma 2–5.", "Nuoroda į panaikintą punktą.", ["9/1/6", "19/2"]),
    (4, "35b1d8531390", "ND", "Parašyta „šio reglamento“, nors tai įstatymas; turėtas omenyje Reglamentas (ES) 2023/1114.", "Vieta suprantama.", []),
    # ---- read again in the text on 2026-12-17
    (3, "d8c2e93dca29", "ND", "Anglies sankaupas liepta vertinti „taikant šio straipsnio 6 dalyje nurodytą tvarką“, bet 6 dalyje jokios tvarkos nėra – ji tik išvardija didelės biologinės įvairovės žemę. Skaičiavimo tvarka minima 5 dalyje.", "Neaišku, pagal kokią tvarką vertinti anglies sankaupas.", ["38/6", "38/5"]),
    (3, "b18141f66319", "ND", "Nurodyta 15 straipsnio 1 dalyje nustatyta papildymo tvarka, bet 1 dalis kalba apie gamybos ir tyrimų koregavimą; pareiga papildyti informaciją yra 15 straipsnio 5 dalyje.", "Nuo to priklauso registracijos pažymėjimo galiojimo panaikinimo pagrindas.", ["15/1", "15/5"]),
    (3, "9981d740b1c4", "ND", "Minimalaus nuosavų lėšų ir tinkamų įsipareigojimų dydžio reikalavimai nurodyti II skyriaus trečiajame skirsnyje, bet trečiasis skirsnis – „Pertvarkymo planavimas“; šie reikalavimai yra penktajame skirsnyje.", "Kolegijos užduočių aprašas rodo ne į tą skirsnį.", []),
    (3, "e2fdc3e43f57", "ND", "Papildomą informaciją liepta teikti pagal 22 straipsnio 8 dalį ir 23 straipsnio 6 dalį, bet jose kalbama apie pirkimo dokumentų pridėjimą; papildomos informacijos taisyklės yra 22 straipsnio 9 dalyje ir 23 straipsnio 7 dalyje.", "Tiekėjui nurodomos ne tos taisyklės, pagal kurias jis gauna atsakymus.", ["22/8", "22/9", "23/7"]),
    (4, "68b80e301df3", "ND", "Nurodytos 72 straipsnio 3 ir 4 dalių nuostatos dėl pasiūlymų pateikimo termino, bet 3 dalis kalba apie paraiškų terminą; pasiūlymų terminas – 4 dalyje. 72 straipsnio 5 dalis susiderinimą irgi sieja su 3 dalimi, nors jis aprašytas 4 dalyje.", "Tikėtina, kad straipsnio dalys buvo pernumeruotos.", ["72/3", "72/4"]),
    (4, "5c6f48e4c027", "ND", "5 priedo antraštėje nurodytos 50 straipsnio 1, 2 ir 3 dalys, bet 3 dalis – apie konfidencialumą; 5 priedą mini 1, 2, 9 ir 10 dalys.", "Antraštė rodo ne į tas dalis.", ["50/3"]),
    # ---------------------------------------------------------------- K, NG, SV, TX
    (4, "a717787f1f44", "K", "Nurodytas „Aplinkos apsaugos valstybinės priežiūros įstatymas“; kitur šiame įstatyme 17 kartų rašoma „valstybinės kontrolės įstatymas“.", "Klaidingas įstatymo pavadinimas apibrėžimuose.", ["~"]),
    (4, "adc775f1b37d", "K", "Direktyva 77/249/EEB pavadinta Komisijos direktyva, nors ją priėmė Taryba.", "Klaidingai nurodyta, kas priėmė direktyvą.", []),
    (4, "b34cad429a3e", "NG", "Prieš šią dalį 4 punktas išspausdintas du kartus: senoji redakcija su nuoroda į Reglamentą Nr. 524/2013 ir naujoji be jos.", "Paliktas senasis tekstas.", ["22/3/4"]),
    (3, "dd2010faeb6b", "SV", "Draudžiama platinti, o konfiskuoti liepiama priemones, kurių ribojamas pardavimas.", "Platinimas platesnis už pardavimą; nuo to priklauso, kas konfiskuojama.", ["~"]),
    (3, "0abc9ff7cb0e", "SV", "Sprendimas turi būti suderintas su „Taryba“, bet tokio organo įstatyme nėra; minima Centro valdyba.", "Neaišku, su kuo derinti rinktinių skaičių.", ["~"]),
    (3, "3a3593306812", "SV", "Minima „darbo ginčų komisija“, bet kolektyvinius ginčus nagrinėja kitas organas – „ginčo komisija“.", "Tai du skirtingi organai; neaišku, kurio sprendimą pateikti.", ["~"]),
    (3, "53144c3e12fc", "SV", "Europos Komisijos pripažinta schema čia pavadinta nacionaline, o kitur – tarptautine.", "Nacionalinė schema yra atskira ir aprašyta 39^5 straipsnyje.", ["~"]),
    (3, "88a1ee4d0ab4", "SV", "Čia rašoma „nėra kokybiškai vertinamos“, o 32 straipsnyje tam pačiam atvejui – „nėra kiekybiškai įvertinamos“.", "Žodžių prasmė priešinga; nuo to priklauso vertinimo tvarka.", ["~"]),
    (4, "77d358493029", "SV", "Kalbant apie dalyvio pašalinimą parašyta „koncesininko“, nors koncesininko dar nėra.", "Prasmė suprantama iš 4 dalies.", ["~"]),
    (4, "3a28b7309820", "SV", "Greta kriptoturto palikta „virtualioji valiuta“, kurios įstatymas nebeapibrėžia.", "Likęs senas terminas.", ["~"]),
    (4, "597ecbb01629", "SV", "Antraštėje rašoma apie išradimus, nors straipsnis ir visas įstatymas – apie topografijas.", "Likęs kito įstatymo žodis.", ["~"]),
    (4, "febab27ade9b", "SV", "Tas pats ministro aktas vienur vadinamas darbų tvarkos aprašu, kitur – darbų sąrašu.", "Neaišku, kokį aktą ministras turi patvirtinti.", ["~"]),
    (3, "18d2da7a9092", "TX", "Parašyta „sprendimo dėl … pažeidimo padarymo įsigaliojimo dienos“; žodžiai susipynę.", "Neaišku, nuo kada skaičiuojami 2 metai pakartotiniam pažeidimui.", []),
    (3, "3850447d5e11", "TX", "Parašyta „ne mažesnis negu 1,5 iki investicijų sutarties sudarymo“; po skaičiaus trūksta žodžio „karto“.", "Nuo to priklauso, kokio atlyginimo reikia lengvatai gauti.", []),
    (3, "7fd4ab44d742", "TX", "Žodžiai „pradžią teisėtumo“ sukeisti ir į sakinį netelpa.", "Neaišku, kokiems skundams 2 metų terminas netaikomas.", []),
    (3, "512955038b4b", "TX", "Parašyta „prieš kurioms priklausančius gyvūnus“; žodžiai susipynę.", "Neaišku, kokiems gyvūnams taikomas draudimas.", []),
    (4, "50e51eb3eb4b", "TX", "Parašyta „vienodas sąlygas ir rinkodarą naudotis stočių infrastruktūra“; žodis „rinkodarą“ čia netinka.", "Neaišku, ką stotis turi užtikrinti vežėjams.", []),
    (4, "89eb643813ee", "SK", "Iš viso 1 055 742, iš jų 50 854 ir 100 488. Suma sutampa tik su 1 004 888, taigi skaičiui trūksta skaitmens.", "1999 m. biudžetas; poveikio nebėra.", []),
    (4, "b14ff70baca1", "TX", "Dvi banko sąskaitos turi po 21 ženklą, o Lietuvos sąskaita turi 20.", "Nurodytos neegzistuojančios sąskaitos.", ["~"]),
    (4, "46556ce2203c", "TX", "Kodas 5234115 turi septynis skaitmenis vietoj aštuonių; kitame punkte rašoma 45234115.", "Tokio pirkimų kodo nėra.", ["~"]),
    (4, "aab9cb0d20ff", "TX", "Kodas 794300000-7 turi devynis skaitmenis vietoj aštuonių.", "Tokio pirkimų kodo nėra.", []),
    (4, "badfb1840444", "TX", "Kodas 794300000-7 turi devynis skaitmenis vietoj aštuonių.", "Tokio pirkimų kodo nėra.", []),
    (4, "76bfd07821f3", "TX", "Parašyta „priverčiamosios medicinos prievartos priemonės“; kitur kodekse – „priverčiamosios medicinos priemonės“.", "Prasmė suprantama.", ["~"]),
    (4, "825a1c39cc9f", "TX", "Parašyta „šiame reglamente“, nors tai įstatymas.", "Prasmė suprantama.", []),
    (4, "f5972f3e44b8", "G1", "Priede yra du 39 punktai – dviem skirtingoms direktyvoms.", "Nuoroda į 39 punktą būtų dviprasmė.", ["~"]),
    # ---- read again in the text on 2026-12-17
    (4, "454f6eec825d", "K", "Reglamentas (ES) Nr. 648/2012 nurodytas kaip 2013 m. birželio 26 d. reglamentas; jis priimtas 2012 m. liepos 4 d., ir taip jis datuojamas kituose įstatymuose.", "Klaidinga ES akto data.", []),
    (4, "a4688838c94f", "K", "Direktyva 2014/65/ES nurodyta kaip 2014 m. gegužės 14 d.; ji priimta gegužės 15 d., kaip ir tame pačiame priede minimas Reglamentas Nr. 600/2014.", "Klaidinga ES akto data.", ["~"]),
    (4, "b02e4f72302c", "E2", "Sakinys „Jeigu renkami pavieniai stebėtojų tarybos nariai, jie renkami tik iki veikiančios stebėtojų tarybos kadencijos pabaigos“ yra ir 2, ir 7 dalyje.", "Tas pats pasakyta du kartus.", ["23/2~Jeigu renkami pavieniai"]),
    (4, "619338d960f7", "NG", "9 punktas išspausdintas du kartus: senasis („pateikti Juridinių asmenų registrui …“) ir naujasis („pateikti Juridinių asmenų registro tvarkytojui iki … išregistravimo …“).", "Paliktas senasis tekstas.", ["~"]),
    (4, "826c420f2d06", "TX", "Parašyta „asmuo gauti leidimą … pateikė suklastotus duomenis“; trūksta žodžio (pvz., „siekdamas“).", "Prasmė suprantama.", []),
    (4, "f38983e37af4", "TX", "Parašyta „galintys sukelti sunkius padarinius sukėlusią nepageidaujamą reakciją“; žodžiai susipynę.", "Prasmė suprantama iš konteksto.", []),
    (4, "f2cc3a062d19", "TX", "Parašyta „fotografuotinių pranešimų“; tokio žodžio nėra.", "Prasmė suprantama.", []),
    (4, "c0bba554b56c", "TX", "Parašyta „žaidimų žaidimo organizatoriams“; trūksta žodžio „automatais“, kaip kitur šiame straipsnyje.", "Prasmė suprantama.", ["~"]),
]

HAND = {}


def put(kind, rows):
    for line in rows.strip().split("\n"):
        ids, why = line.split("|")
        for i in ids.split():
            assert i not in HAND, i
            HAND[i] = (kind, why.strip())


put(LIKELY, """
f72ab9b3d9ff|Leistinus neatitikimų dydžius vienas straipsnis paveda Kadastro nuostatams, kitas – aplinkos ministrui; gali būti, kad kalbama apie skirtingus duomenis.
ef355a1593f4|Elektroninių cigarečių pardavimui nepilnamečiams tinka dvi baudos; kuri taikoma, turi pasakyti teisininkas.
3e4bcd8c1e52|Pranešti prokurorui panaudojus ginklą ir panaudojus jėgą liepta esant skirtingam sužalojimui; gali būti sąmoninga.
0acddf0b5c3b|59 straipsnis besimokančių nepilnamečių į darbą neleidžia įtraukti, o 61 straipsnis visiems besimokantiems numato bent 40 valandų per mėnesį; išimtis gali būti numanoma.
65210bf0d556|Viena dalis nurodymo termino pratęsti neleidžia, kita terminus pažeidimams pašalinti pratęsti leidžia; pirmoji gali būti speciali taisyklė.
db14bd564559|Nuslėptos taršos mokestis visas skiriamas valstybės biudžetui, o sąvartyno mokestis dalijamas su savivaldybe; kaip su nuslėptu sąvartyno mokesčiu, nepasakyta.
""")
put(DOUBT, """
a0aa49329466|9 dalis kalba apie atvejį, kai darbus organizuoja pats asmuo, o 10 dalis – kai juos atlieka operatorius.
793a4adc193c|Vieno mėnesio terminas gali būti skirtas tik pranešti, o ne sutikimui gauti.
94b889fb0145|Leidime nurodytas laikas ir bendra galiojimo trukmė gali būti taikomi kartu.
4a5c7e42c96e|Apribojimą sutartimi leidžia pats įstatymas, todėl ketvirta dalis gali būti laikoma išimtimi.
0d8bd2fcb403 db7cb74c22f0 520d96ce4b26 71f295afb92d 7c7640bfdc3f 6d71ad11225e|Žiūrėta tekste: formuluotės skiriasi, bet abi taisyklės gali galioti kartu.
""")
put(NO, """
6cd61160af16|Neteisingai perskaitytas sakinys: prašymus galima teikti tik ministerijai skyrus lėšų, o ne tik ministerijai.
3435d396e5c7|Neteisingai perskaitytas sakinys: žemės ūkio mechanizmai čia yra išimtis, ne apmokestinamas objektas.
2a6a70487ca0|Straipsnis pripažintas netekusiu galios 2009 m., bet vėliau išdėstytas iš naujo ir keistas 2018 m.
df744a4b573a 91cc93012c90 c9ed37cc4cca 558b8c540238 51bea9ac2590 e1e4ad844e44 7d10a3636028 e026c9462516 5270e4b19756 5c320fde346c 09b0cb95e590|Antra vieta yra išimtis arba kitas atvejis, ne prieštaravimas.
3ceb87fdf23e 4ea3caa04cf5|Teismo taisyklė yra bendra, o susirinkimo sprendimas numatytas bankrotui ne teismo tvarka.
eead92a67e76 c251e879579a|70–71 ir 78–79 straipsniai skirti skirtingiems patentams (išplėstiems į Lietuvą ir išduotiems pagal konvenciją).
b25794704b3c|Visuotinis susirinkimas yra pačių Rūmų organas.
ff40dec6ae5a|3 dalis tik patikslina, kurią dieną grąžinami 1 dalyje nurodyti įgaliojimai.
""")
put(LIKELY, """
8bae63fcb591|Viena nuostata liepia skelbti kandidatų pareiškinius dokumentus, kita draudžia skelbti juose esantį adresą ir dokumento numerį; kaip tai suderinti, nepasakyta.
78fb107efcdb|„Informacija apie priimtą sprendimą“ skelbiama likus 20 dienų iki planuojamo sprendimo; gali būti kalbama apie du skirtingus sprendimus.
8ecc38e689ad|1 dalis priemones daro privalomas, 2 dalis – „pasirinktinai“; gali reikšti, kad pasirenkama, kurias taikyti.
""")
put(DOUBT, """
6aa6bd58559e 1fa98a7a21b0|„Iki“ greta „ir aukštesnės“ įprastai reiškia „neįskaitant“, todėl riba suprantama.
c80b66b781bb 9d6940374334 e008f9ca7cb7|Seniau skirtos pensijos ar mokesčio pereinamoji taisyklė; bendroji nuostata jos nemini.
7090bdef690f 9da1d3d795a0 02f717598385 836b78527e0b 981d4c1cd8bf f69aa03df0ea 025fc949c9f9 a462f316a7f8 e31ed9708261 10ce16d89362 7e9bf30b40c5 d04d4a1f9d90|Žiūrėta tekste arba abiejų skaitytojų žodžiuose: taisyklės gali galioti kartu arba skirtingais atvejais.
""")
put(NO, """
18aa67990206|Sąlyga sakinio gale skirta tik kitiems tyčiniams nusikaltimams.
f329dfaa002d|Žodžiai „dar kartą susituokus“ tinka abiem sakinio pusėms: pensija neskiriama iš naujo susituokusiems.
7aa1f8dda9b5|„Pratęsti iki trisdešimt dienų“ čia reiškia ne daugiau kaip dar trisdešimčia dienų.
b4b98efb75e5 a78b84258d8f 1df5a83e33cc 09167e7441da 6b1f1979f630 39c677fd0816 5e4dac0065f7|Antra vieta yra išimtis arba kitas atvejis, ne prieštaravimas.
""")
put(LIKELY, """
f24595fdc8c7|Įžanga kalba apie Reglamento pažeidimus, o punktuose – šio įstatymo pažeidimai; gali būti, kad jie su Reglamentu susiję.
f381fc822fb5|Taisymo pareigos laikotarpis 39^4 straipsnio 1 dalyje tiesiogiai nenurodytas; gali būti ES aktuose, į kuriuos ji nukreipia.
fb75db046436|Tarp straipsnių, pagal kuriuos tikrinamas subrangovas, nėra 35 straipsnio, nors teisė verstis veikla minima.
222475fed173 601248a5bad3|Tą patį darbą du straipsniai paveda skirtingai pavadintiems subjektams; gali būti, kad tai tas pats subjektas.
514160032135|Nurodytas punktas apie darbuotojų kvalifikaciją, o ne apie vaikų globos reikalavimus; gali būti sąmoningai.
6a52e7279b20|Nurodyta 33^1 straipsnio 3 dalis; ar ji kalba apie šį atvejį, turi pasakyti teisininkas.
12e259798c0b e2411ed80800 383a0cc6071e 73d62a77d830 d0ed1b1d33fe 4b09bf8868e6 3c0904ebf4b5 82229e37d89c 1f54004324f9|Formuluotės dviejose vietose skiriasi; ar tai klaida, turi pasakyti teisininkas.
341e37b426e5 fc78e768181c 9bd4880315b4 9f779b8b8124 1f135bb20daa 76874c30bcd1 00e2898ca0f9|Klaida Visagino atominės elektrinės koncesijos sutartyje, kurią patvirtino įstatymas; sutartis neįsigaliojo.
379d9db4b8f4 368fd665bc8b c4c41a4732b6 58dc68ba0e45 bd74df72b071 1dafabb6028d 44ba4b330093 67ae9658bf39 d9bae267ee34 29d93cd3f572 70d2beb38369 c258365d3173 f5b123eb2cba|Socialinio draudimo biudžeto lentelėje prie išlaidų nėra minuso ženklo, todėl sumos nesutampa; ženklas galėjo dingti registro tekste.
3e816d52e224|Gauti ir pervesti asignavimai skiriasi (303 900 ir 290 800); gali būti skirtingų laikotarpių.
""")
put(DOUBT, """
82dad05c3440|34^39 straipsnis pats nukreipia į 34^22 straipsnį, todėl vieta randama per du žingsnius.
031a669ae900|22 straipsnio 2 dalis leidimo netaiko tiems patiems pareigūnams; ar ji tinka ir komendanto valandai, turi pasakyti teisininkas.
619231ba6193|Panaši nuoroda gali būti ir ES direktyvoje, pagal kurią rašytas straipsnis; netikrinta.
a867a8f893a1|Išperkamosios nuomos taisyklės gali būti taikomos sąmoningai („mutatis mutandis“).
727073b7bc20 fc3912095e7f 2224d8bac21b b9082bae0998 4ac4a4f0bf26 3145a28f2fd2 d3af0c5caec8 712b750b2557 69e318ca5ae7|Tekstą galima suprasti ir be klaidos; reikia teisininko.
c280909f67f4|Pasenęs pavadinimas arba praėjęs terminas; poveikis mažas.
5cc2f4c66550 e5488c1bcfc3 f33746222b9a|Registro pastaba cituoja keičiantįjį įstatymą; klaida gali būti jame.
""")
put(NO, """
04f3d4ea81ee ba9354e2881a 8c4d2f46b6c0 67ba88e7dfe0 0b63eca5434f 7ecce8b5aefb 6f79f3fb4258 c4f3b7435e78|Nurodytas straipsnis įstatyme yra; skaitytojas neatpažino jo antraštės.
f4717d765b66 755e2ff2e964 96dba234f1c8 38131bbe4223 88faaf9dc29e|Registro pastaba kalba apie keičiančiojo įstatymo straipsnį, ne apie šio.
52b2269aed75|Pasirinkus kelionės išlaidų kompensaciją, nuoma nekompensuojama; 15 dalis nustato tą patį iš kitos pusės.
618a481d981a|3 dalis lojalumo netikrina, nes jį vėliau tikrina 4 dalis.
e32f84da3fd4|Dalis kalba apie atleidžiamąjį dėl amžiaus, dėl kurio tuo metu vyksta tyrimas.
2da295810f26|3 dalis yra 15 punkto išimtis.
cc3a4a19c548|25 dalis aprašo atvejį, kuriam išimtis taikoma.
79887ac2b2b6|Perskaičius abi vietas, klaidos nematyti: 4 dalis nustato, kada aktas prieštarauja įstatymui.
86d0b3333cae 81741a570cb6|„Dalyvumo lygis“ yra teisingas naujas terminas.
af5831b2c1ef 27a2d60adf1d|„Ištuoka“ yra teisingas Civilinio kodekso terminas.
b962f2da3d71|Meksikos oficialus pavadinimas – Meksikos Jungtinės Valstijos.
e2c5e1539136 1e9dc36408d8 503001c17baa 753ab1743298 48596e892ab8 83443c04bb35 c04c8ef90ea9 d1ed5d9b36c8 e8a3d8fbdfb7 3d3eafd459b3|Sakinys taisyklingas; skaitytojas jį suprato neteisingai.
a8461e7f9b85|Antrą kartą kalbama apie kitų valstybių pinigus.
86732bce3bbf 9e8085ae7692 0d06846ed5ba e75dec37ed16 f6820eaca558 eee45895f3de|Perskaičius visą vietą, klaidos nėra.
1a3aa5d190d0 d3c1a0149a2d fb8fd2c50f57 037434572ee6 103ec6135643|Įprasta įgyvendinimo nuostata: aktai priimami prieš įstatymui įsigaliojant.
""")
# ---- 2026-12-17: decisions after reading the text again, and the decisions of the 2026-12-16 notes (marked as such in the reason)
put(LIKELY, """
8887e55a4769|„Antrajam pakartotiniam“ galima suprasti ir kaip „antrajam, t. y. pakartotiniam“ susirinkimui; tada prieštaravimo nėra. Anksčiau laikyta klaida; pakeista antrą kartą peržiūrėjus.
ebd1f82ecca9|Parašyta „dėl nestaigaus ir tikėto įvykio“. Įprasta formuluotė būtų „ne dėl staigaus ir netikėto įvykio“, bet sakinį galima suprasti ir pažodžiui (nedraudžiama lėta ir numatoma tarša); kituose įstatymuose šios formuluotės nėra. Anksčiau planuota patvirtinti.
812a7cbd50cd|3 dalyje vienintelis „prašymas“ siunčiamas liudytojams, ekspertams ir specialistams, ne juridiniam asmeniui; bet žodis „ir“ gali reikšti, kad paaiškinimų prašoma ir iš jo. Anksčiau planuota patvirtinti.
a6c83ce7616c|Sąraše prieš paskutinį narį trūksta jungtuko „ir“; prasmė aiški.
74e9a345e0c2|Tik čia rašoma „palikimo valdytojas“; kitur kodekse – „palikimo administratorius“. Poveikis mažas.
5b2a41423140|Apibrėžta „pertvarkyta bendrovė“ yra bendrovė atvykimo valstybėje, o čia tuo žodžiu vadinama Lietuvoje išregistruojama bendrovė. Prasmė suprantama.
167b5debe0d1|14 dalies 11 punkto pagrindo (praleistas poveikio aplinkai vertinimo terminas) nėra nei tarp atvejų su įspėjimu, nei tarp atvejų be įspėjimo; neaišku, kokia tvarka naikinti leidimą.
661db1e371dc 5a30194c98d5 85d902422560 7804f8ac90a7|Formuluotė tikriausiai klaidinga, bet prasmė suprantama arba poveikis mažas. Sprendimas – iš ankstesnių užrašų (tekstas skaitytas 2026-12-16), šįkart nepertikrinta.
0612df40608d 0517964cbfc3|Vartojamas senas pavadinimas „Europos Bendrija“; poveikis mažas. Sprendimas – iš ankstesnių užrašų (tekstas skaitytas 2026-12-16), šįkart nepertikrinta.
0c9b8595d4fe 912b36a099b8|Dvi nuostatos tikriausiai nesuderintos, bet gali būti taikomos skirtingais atvejais; reikia teisininko. Sprendimas – iš ankstesnių užrašų (tekstas skaitytas 2026-12-16), šįkart nepertikrinta.
f483c5309220|Dvi nuostatos tikriausiai nesuderintos, bet gali būti taikomos skirtingais atvejais; reikia teisininko. Sprendimas – iš ankstesnių užrašų (tekstas skaitytas 2026-12-16), šįkart nepertikrinta.
d989c62f679a|Nurodytas 131 straipsnis, nors tikriausiai turėtas omenyje 140 (jo 1 dalies 3 punktas sako „šio straipsnio“). Sprendimas – iš ankstesnių užrašų (tekstas skaitytas 2026-12-16), šįkart nepertikrinta.
45e55a4b15a5|Tikėtina, kad turėta omenyje 24 straipsnio 7 dalis, ne 6. Sprendimas – iš ankstesnių užrašų (tekstas skaitytas 2026-12-16), šįkart nepertikrinta.
4f83fa0a98c1|Tikėtina, kad turėta omenyje 31 straipsnio 2 dalis, ne 1. Sprendimas – iš ankstesnių užrašų (tekstas skaitytas 2026-12-16), šįkart nepertikrinta.
bcb2300b46dd|Išvardijant straipsnius tikriausiai praleistas 53 straipsnis. Sprendimas – iš ankstesnių užrašų (tekstas skaitytas 2026-12-16), šįkart nepertikrinta.
9c1416d8171b|Du skirtingi terminai (99 ir 49 metai) tam pačiam dalykui. Sprendimas – iš ankstesnių užrašų (tekstas skaitytas 2026-12-16), šįkart nepertikrinta.
98e6a5b7a71c 803e1967dbfa 73357a970b5a f12e45b1d144 5c9b56ea558f 9af06908562f 4f1f20573869 b48210d1ffd3 5b7bc8d0342f 349e36782f06|Nuoroda tikriausiai rodo ne į tą vietą, bet gali būti ir sąmoninga; reikia teisininko. Sprendimas – iš ankstesnių užrašų (tekstas skaitytas 2026-12-16), šįkart nepertikrinta.
ec3f4c471971 f04f050c8fa3 6a5ffbf1de8c c7011f3ef49e 8b94b0fcfe3f f4baf862f1ac|Dvi nuostatos tikriausiai nesuderintos, bet gali būti taikomos skirtingais atvejais; reikia teisininko. Sprendimas – iš ankstesnių užrašų (tekstas skaitytas 2026-12-16), šįkart nepertikrinta.
ec227f03c7dd 905db51c0ea8 e26915b1cf16 3cbf3b256b85 3d33dc7af850|Biudžeto lentelės sumos nesutampa; klaida gali būti ir registro lentelės kopijoje. Sprendimas – iš ankstesnių užrašų (tekstas skaitytas 2026-12-16), šįkart nepertikrinta.
d1a062b89e17|Ta pati vieta kaip jau tikėtina klaida 9d1ddb258475. Sprendimas – iš ankstesnių užrašų (tekstas skaitytas 2026-12-16), šįkart nepertikrinta.
""")
put(DOUBT, """
2a11c2b1d2a1|Į nurodytas ribas (1–4 punktai) patenka panaikintas 2 punktas; tai įprasta ir taikymui netrukdo.
f616e83b4336|„Ne trumpiau kaip 5 darbo dienoms“ parašyta dviejose vietose (ir dalyje apie licencijos ar laikinojo leidimo turėtojus), todėl tai gali būti sąmoninga mažiausia riba; kitose penkiose vietose nustatyta didžiausia („ne ilgiau kaip“). Anksčiau laikyta klaida; pakeista antrą kartą peržiūrėjus.
5f5736253fe9|32 straipsnio 2 dalis pati investicijų grąžos nemini, bet ji nurodo vadovautis 1 dalimi, kurioje investicijų grąža yra; nuoroda veikia per du žingsnius. Anksčiau laikyta klaida; pakeista antrą kartą peržiūrėjus.
f4408d60f66f|„Savo iniciatyva ir jeigu to prašo“ gali reikšti abu atvejus, ne abi sąlygas kartu.
1751c59f8f8e|Įterpti skliaustai atskiria žodžius „iki 18 metų“; tikėtina, kad jie reiškia negalią, nustatytą iki 18 metų. Reikia teisininko.
8ddef4c3f28e|„Laisvės apribojimo terminai“ čia gali būti bendras pavadinimas suėmimo terminams.
0f033bc3c39d|Registrų teisėje tvarkytojas ir valdytojas yra skirtingi vaidmenys; skirtumas gali būti sąmoningas.
19539dc987c6|Pasenęs pavadinimas („Bendrijos prekių statusas“); poveikis mažas.
77a9803ac66b|„Geros apsaugos būklės kriterijai“ ir „palanki apsaugos būklė“ gali būti skirtingi dalykai; reikia teisininko.
3d383685dd78|46 straipsniui įsigaliojimo data nenurodyta, todėl taikoma bendroji taisyklė; nuostata jau įvykdyta.
1fdc14d11f5f|9 straipsnio 1 dalies 7 punktas – objektų saugojimas, todėl nuoroda gali būti teisinga. Anksčiau laikyta klaida.
82da8fece653 8fd82529a742|Veiksmažodis sakinio gale gali tikti abiem sakinio dalims. Sprendimas – iš ankstesnių užrašų (tekstas skaitytas 2026-12-16), šįkart nepertikrinta.
6578d9d3d50f 4b2a859259b8 38055baf9ca9 19d47965b61a b7bcd18c8e4f 99d31a11c0aa c5322eaae78a bac86e2fdf5c 101f4d5ca4dc e53c7135dba4 162ff791587d b7faf16ad9ba|Tekstą galima suprasti ir be klaidos; reikia teisininko. Sprendimas – iš ankstesnių užrašų (tekstas skaitytas 2026-12-16), šįkart nepertikrinta.
ac6479d2be4c cd0bf5c7fe4e 1cbe2f309d88 535d6c7d0d1e c5cdf03b0706 834aa1535b54 cdbd6ac153b7 7c89b26cf282 b33ceee3ee5a d40b045a616e 2881f6b65179 09c413669321 8ee314dfc5b1 4175b88baff1 3f3d69154c2c 729c84b72df7 8de916708e98 c91cb536cec1 0ee65289d013 caa8ca9d0eae f9405de2f903 b93fe54cb4ed 6594671e4db2 ee44f2dcb0d9 032989775432 673f31db885b b3c8c684f5a4 6e27082e6032 cc2ee430efa2|Tekstą galima suprasti ir be klaidos; reikia teisininko. Sprendimas – iš ankstesnių užrašų (tekstas skaitytas 2026-12-16), šįkart nepertikrinta.
""")
put(NO, """
967808d454a4|2 dalyje yra veiksmai: pranešti savininkui apie numatomą patikrinimą ir pridėti privalomąjį nurodymą pateikti dokumentus bei užtikrinti patekimą į objektą. 5 dalis į juos nurodo kaip tik tuo atveju, kai patikrinimo negalima atlikti nepatenkant į sklypą, todėl nuoroda prasminga. Ankstesnį sprendimą laikyti klaida lėmė sutrumpintas 2 dalies tekstas; pakeista antrą kartą peržiūrėjus.
49e77d91ae45 f0b9bc2f8612|Sakinys ilgas, bet taisyklingas: žodžiai „pateikimo … dienos“ užbaigia pradžios žodžius „kitą dieną nuo deklaracijos“, o tarp jų įterptas šalutinis sakinys. Anksčiau planuota laikyti klaida; perskaičius visą dalį – ne klaida.
49997ded26b3|„Pusė ar daugiau kaip pusė“ reiškia „ne mažiau kaip pusė“; 3 ir 4 dalių riba („daugiau kaip pusė“) skirta kitiems veiksmams.
224e9c45fec4|Sakinys taisyklingas: pranešime nurodoma atsiliepimus pateikti nutartį priėmusiam teismui.
43cf6c98d842|Sakinys taisyklingas: draudžiama vadovo pareigas einančiam asmeniui sudaryti sandorius savo sąskaita.
12d129468b4c|Žodžių tvarka neįprasta, bet sakinys taisyklingas: perduodama prekybos vietos priežiūros institucijos prašymu.
141310858798|Tai tikras įstatymo pavadinimas – Indėlių ir įsipareigojimų investuotojams draudimo įstatymas.
58573f3ee049|Sakinys taisyklingas: šaukiami reikalavimus atitinkantys aktyviojo rezervo kariai (veiksnys sakinio gale).
848245aee3a1|Sakinys taisyklingas: sutikimas atšaukiamas, o sumokėtas mokestis grąžinamas arba įskaitomas.
f85bce8c60bc|Du „prieš“ skamba gremėzdiškai, bet prasmė aiški: veikla, už kurią atsakė per paskutinius metus iki pareigų.
5ae3e6e88bd8|Sakinys taisyklingas: kol bus įvykdytas atstovo, komiteto ar inspektoriaus reikalavimas sustabdyti darbus.
347d454c5336|Apibrėžimas suprantamas: sunykęs statinys – likusi statinio dalis, iš kurios nebegalima nustatyti kadastro duomenų.
9609383f74d0|Skaitytojas supainiojo antraštes: aerodromų apsaugos zonų skirsnis yra prieš 14 straipsnį, o prieš 50–53 straipsnius – sanitarinių apsaugos zonų skirsnis.
c402fcfce658 8c31dc290e5d|Sąmoningai atskirta: nusikaltimams – kol neišnykęs teistumas, baudžiamiesiems nusižengimams – 3 metai nuo nuosprendžio.
b286115ee00f|Skiriant bausmę asmuo dar yra kaltinamasis; žodis vartojamas teisingai.
d10200a7f5c7|Tai sąrašas: reikalavimai taikomi ir vadovams, ir 20 proc. turintiems dalyviams, kaip sako straipsnio antraštė.
44b184c0ce83|Dvi skirtingos sąvokos: 11 punktas – iki 2013 m. gegužės 1 d. išduoti žūklės ploto leidimai, 14 punktas – dabartiniai.
b7586d4591e7|Vyriausybės atstovas yra tikra institucija, prižiūrinti savivaldybių aktų teisėtumą; įgaliotinis kreipiasi į ją.
9995eda0b10e|1 dalis įveda santrumpą GMP, 7 dalis paaiškina, kaip ją skaičiuoti; dviejų reikšmių nėra.
98f58e1055fb|Teksto kopijoje susimaišė lentelės eilutės: 4 944 yra Vilniaus universiteto bibliotekos eilutė, o Vytauto Didžiojo universitetui – 37 899; sumos sutampa.
59cebefdab61|Pasibaigęs pereinamasis terminas; sakinio tarinys yra („turi teisę kreiptis“).
ff60be8e1ceb db8344971801 79d84b0e84a1 cfe8a281f7de 3db6dc51a2ef|Registro duomenų likutis (puslapio numeris ar žymė), ne įstatymo teksto klaida.
f38db49d5adf|2026-04-23 yra keičiančiojo įstatymo data, 2026-05-05 – jo įsigaliojimo diena; klaidos nėra. Anksčiau laikyta tikėtina klaida.
c5b1bef12a17 190bb15943e3 8117cf083863 98ae775418c6 5c33724e4eb2 420b72f861ac 40ad2a71be20 cad52552855f d20ea8d2ee49 82473919bddf 56fcc5148fbb|Perskaičius abi vietas, klaidos nematyti. Sprendimas – iš ankstesnių užrašų (tekstas skaitytas 2026-12-16), šįkart nepertikrinta.
09c22f0f9961|Išimtis kalba apie vartotojo kaltę, todėl prieštaravimo nėra. Sprendimas – iš ankstesnių užrašų (tekstas skaitytas 2026-12-16), šįkart nepertikrinta.
2bbef2080dfc e9d51a50daad 51de9476508f a536d45e92bd 9315f462dc0c c1ab35689559 a48e68a9e95e c456c118cb6b 4a2d8327b622 c4f1b38d8630 50419ea553dd d7121c919f54 4e60ab4d3de9 faf47896f103 64c02b53bec6 06b016f4cc8f 393fd1c144d9 2d7ca174282f 7f3922491ee0 9346d64a898b 579c9ca2a5fd 8b15d1f68093 6e66fb59a6f5 dc759d62d97e 51b787a56e7b 92be702bf4e0 8715400d8aba 8cf52620c0a7 f25cb7ba39be 063a04620d4a bd5aaa864c15 b71bafc3f0bf a945ee93b688 ecbbe3e35e00 a305fc4460b5 addb1e189703 0f1fba4765da f8971285b672 ef75fdce19bf|Perskaičius abi vietas, klaidos nematyti. Sprendimas – iš ankstesnių užrašų (tekstas skaitytas 2026-12-16), šįkart nepertikrinta.
c9132ca2aff3 b5cbd86c3410 8a558c1631c0 055351a8afbd 7df4e9951ccc d416658b1f14 31c8f6275061 c98f42f9f8b3 9772d465a92b 34537d83c23c b57a44d045a1 99f4f21f569c 78c7e55abf16 bd2a56113156 e0f378c57767 6ee308096b78 a3a1fcabc51d b931a941fcd0 3839c530f1dc 8bd11994a6b3 7381b0158818 40363f69c387 d4df6bd7ef4b 41f085bcacb7 430baff41dcb de39efc3ee32 b6d3fc05c106 a6039fa900e3 5c786bdbb0af 66413fe5f2a9 6481d2349217 3b91821a5ee7 6a9313acc753 24d9b8792535 fe406bd90d36 5503b4d05c9a 188e6eedff64 5c1c518d70e7 c74da2484708 5c60ea5d84a4 096bb6cee240 96a2b9d98cf5 8649f6590c21 4da96aeece06 1433fc82a4a1 3f580a1b8c39 83468778790b 61a9355803a3 429b96f294f3 9f13bcf7bde5 b12343bfd7d2 ed1feb859a68 825115e86668 727017c58234 f38a3c3737d2 86883304af29 802343087307 df0222e4faa1 3acc886f6455 b982d740c846 1cba69886f54 37a4a177830a 6ecc1662c00d 2de884ce75b4 58d55cd79264 2e3be74229d2 60a2db4fdafe 09aa694995ac|Pasibaigęs pereinamasis terminas arba jau praėjusi įsigaliojimo data; tai įprasta, ne klaida.
""")
SAME = {"ccd883a5d333": "088acaf17f7f", "a0426d6d7615": "7fdf1527e509", "c1126ff81ba4": "8b77b514ff75", "4387777531fa": "ba28f008f17a", "25f2b8c6e896": "a88434e2d85c", "1100a9d37ce1": "f4b8d19749e0",
        "a43b11dca7c1": "b14ff70baca1", "9b8a145cc644": "49a7338720e6", "2d582f619754": "dc792437726e", "d0536c4a9225": "7ee3f7f278ab", "9a9956aec69d": "038b9147362b", "d7995185aa86": "486bcef89bd8", "734101a5ac9d": "f05cc85aba00", "0c0c94b37098": "523747b8618f",
        "adb5f23e8bfe": "e2fdc3e43f57",
        "e7ee143ad22d": "688c3898899d"}  # the same "#REF!" (the only one in that law) is already finding 688c3898899d
