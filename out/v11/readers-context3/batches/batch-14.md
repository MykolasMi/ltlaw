# Reader instructions

A tool looked for formal errors in Lithuanian laws. Below are articles of laws; under each, one or more places ("### id") where
the tool thinks something is wrong. You decide whether it is right. The tool is often wrong. Use only the text given here; no web, no other files.

How the text is given: the citing article comes first, whole (of a very long article, the part in question is whole and the other lines
are shortened, marked […]). The line in question is marked ">>>" and the reference [[like this]]. Then comes the article that is cited,
whole, as it stands today. For moved text you also get both places as they stood in the older edition. "Neteko galios" = repealed.
Paragraphs may be unnumbered: then "the third part" is the third paragraph. We have put a counter (¶1, ¶2 ...) in front of such paragraphs;
the counter is ours, not the law's, and can be off by one where a paragraph is split.

READ THE WHOLE ARTICLE BEFORE YOU ANSWER. In particular:
- Is the reference one item of a list that goes through parts 1, 2, 3, 4 ... in order? Then compare every item with the part it names: if the
  other items fit today's numbering, this one fits too.
- Does what stands at the cited place today make sense in the citing sentence? If yes, the reference may be right even if the numbering changed.
- Was the citing provision itself rewritten after the numbering changed? Then its author probably used the new numbers.
- Is the old or repealed law named on purpose (past periods, transition, "until", "adopted under", a title of an act)?

For every place answer:
fact   - yes / no / unclear: is what the tool says about the text true?
defect - yes / no / unclear: is it an error that should be corrected in the law?
quote  - the words of the law (at most 15, copied exactly, in Lithuanian) that decided it. No quote, no "yes".
why    - at most 25 words in English.
more   - what text you would still need to be sure, or "" if nothing.
Say "unclear" when the text does not settle it. A wrong "yes" and a wrong "no" are equally bad.

Output: one JSON object per line, one line per place, in order, nothing else in the file:
{"id": "0123456789ab", "fact": "yes", "defect": "no", "quote": "...", "why": "...", "more": ""}

---

## Lietuvos Respublikos 2019 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas
Citing article, long: the part in question whole, the rest shortened:
13 straipsnis. Vyriausybės ir kitų institucijų teisės vykdant biudžetą
1. Vyriausybei arba jos įgaliotai institucijai suteikiama teisė:
1) paskirstyti pagal asignavimų valdytojus ir investicijų projektus (investicijų projektų įgyvendinimo programas) Valstybės investicijų 2019–2021 metų programoje numatyta […]
2) paskirstyti Finansų ministerijos vykdomai Finansų politikos formavimo ir įgyvendinimo programai skirtus asignavimus, numatytus Europos Sąjungos ir kitos tarptautinės f […]
3) perskirstyti Europos Sąjungos ir kitos tarptautinės finansinės paramos programoms (priemonėms), projektams ir fondams valstybės biudžete numatytus Europos Sąjungos ir  […]
4) perskirstyti pagal sudarytas finansinių priemonių finansavimo sutartis Europos Sąjungos struktūrinių fondų lėšomis finansuotų ar finansuojamų finansinių priemonių grįž […]
5) paskirstyti asignavimų valdytojams Finansų ministerijos šio straipsnio 3 dalies 1 punkte nustatytiems tikslams pasiskolintas lėšas;
6) perskirstyti Lietuvos Respublikos krašto apsaugos ministerijos asignavimus turtui įsigyti, išskyrus asignavimus investicijų projektams, ir juos naudoti išlaidoms, išsk […]
7) perskirstyti valstybės biudžeto asignavimus tarp asignavimų valdytojų, jų programų, investavimo sričių, valstybės funkcijų ir ekonominės klasifikacijos straipsnių paga […]
8) Teisėjų tarybos teikimu vieną kartą per metus perskirstyti valstybės biudžeto asignavimus, numatytus šio įstatymo 4 priede, tarp teismų, atsižvelgiant į teismų program […]
9) perskirstyti Lietuvos 2007–2013 metų Europos Sąjungos struktūrinės paramos panaudojimo strategiją įgyvendinančių veiksmų programų (toliau – veiksmų programos) projektų […]
2. Valstybės institucijoms ir įstaigoms, nurodytoms šio įstatymo 5 priede, suteikiama teisė perskirstyti specialias tikslines dotacijas tarp savivaldybių ir tarp speciali […]
3. Finansų ministerijai suteikiama teisė:
1) skolintis valstybės vardu, kai yra poreikis ir kai dėl to nėra pažeidžiamos šio įstatymo 10 ir 20 straipsnių nuostatos: su valstybės skola susijusioms išlaidoms apmokė […]
2) leisti įmokėtų biudžetinių įstaigų pajamų, valstybės biudžeto pajamų iš mokesčių dalies ir kitų lėšų, įstatymais ir kitais teisės aktais skiriamų programoms finansuoti […]
3) savivaldybių grąžintas (nepanaudotas) valstybės biudžeto dotacijų sumas, kurios buvo išmokėtos savivaldybėms nuosavų lėšų indėliui ar jo daliai finansuoti iš lėšų, ski […]
4) kompensuoti nustatyta tvarka Lietuvos Respublikos atstovų kelionių į Europos Sąjungos Tarybos darbo organų susitikimus išlaidas iš šiam tikslui Finansų ministerijos as […]
5) kompensuoti nustatyta tvarka 2014–2021 metų Europos ekonominės erdvės ir Norvegijos finansinių mechanizmų programų partnerių, programų operatorių ir kitų susijusių ins […]
6) paskirstyti tradicinių Lietuvos bažnyčių ir religinių organizacijų vadovybėms lėšas, numatytas Finansų ministerijos asignavimuose tradicinių Lietuvos religinių bendruo […]
4. Švietimo, mokslo ir sporto ministerijai suteikiama teisė:
1) paskirstyti pagal aukštąsias mokyklas Švietimo, mokslo ir sporto ministerijos asignavimuose numatytas lėšas, skirtas studentų, 2019 metais priimamų studijuoti pagal pi […]
2) paskirstyti pagal savivaldybes ir valstybines mokyklas, vykdančias ikimokyklinio, priešmokyklinio, bendrojo ugdymo ir profesinio mokymo programas, Švietimo, mokslo ir  […]
3) paskirstyti savivaldybėms neformaliajam vaikų švietimui skirtas lėšas, kurias savivaldybės perskirsto neformaliojo vaikų švietimo teikėjams, išskyrus atvejus, kai nefo […]
4) paskirstyti pagal savivaldybes Švietimo, mokslo ir sporto ministerijos asignavimuose numatytas lėšas, skirtas tarpinstitucinio bendradarbiavimo koordinatorių pareigybė […]
5) paskirstyti pagal valstybines mokslo ir studijų institucijas Švietimo, mokslo ir sporto ministerijos asignavimuose numatytas lėšas, skirtas šių institucijų tinklo opti […]
5. Krašto apsaugos ministerijai, suderinus su Finansų ministerija, suteikiama teisė:
1) perskirstyti asignavimus išlaidoms ir juos naudoti turtui įsigyti ir investicijų projektams, jeigu tai būtina nacionaliniam saugumui užtikrinti ar tarptautiniams įsipa […]
2) perskirstyti asignavimus turtui įsigyti ir juos naudoti investicijų projektams, taip pat perskirstyti asignavimus investicijų projektams ir juos naudoti turtui įsigyti […]
3) naudoti paliekamus 3 mėnesių išlaidų dydžio pereinamuosius 2018 metų lėšų likučius, esančius tarptautinių operacijų karinio vieneto, dislokuoto užsienio valstybėje, są […]
4) naudoti 2018 metais planuotas, bet nepanaudotas valstybės biudžeto asignavimų sumas pagal su užsienio tiekėjais sudarytas sutartis dėl investicijų projektų, ginklų ir  […]
5) naudoti neliečiamosioms atsargoms kaupti viršijant Seimo patvirtintas bendras asignavimų sumas 2018 metais nepanaudotus valstybės biudžeto asignavimus, jeigu dėl to nė […]
6. Lietuvos Respublikos aplinkos ministerijai suteikiama teisė įgalioti Aplinkos ministerijos Aplinkos projektų valdymo agentūrą vykdyti lėšų susigrąžinimą pagal įgyvendi […]
7. Lietuvos Respublikos susisiekimo ministerijai suteikiama teisė skirti iš Kelių priežiūros ir plėtros programos finansavimo lėšų 80 000 tūkst. eurų valstybinės reikšmės […]
8. Lietuvos Respublikos kultūros ministerijai, Švietimo, mokslo ir sporto ministerijai ir Lietuvos Respublikos užsienio reikalų ministerijai suteikiama teisė teikti dotac […]
9. Kultūros ministerijai suteikiama teisė skirti 500 tūkst. eurų tikslinę dotaciją Kauno miesto savivaldybei programai „Europos kultūros sostinė 2022“ finansuoti iš Kultū […]
10. Lietuvos Respublikos ekonomikos ir inovacijų ministerijai suteikiama teisė:
1) skirti lėšas investuotojams, vykdant įsipareigojimus, nustatytus investicijų sutartyse, sudarytose vadovaujantis Lietuvos Respublikos investicijų įstatymo 13 straipsni […]
2) įgalioti Informacinės visuomenės plėtros komitetą prie Ekonomikos ir inovacijų ministerijos vykdyti pagal 2007–2013 metų Ekonomikos augimo veiksmų programos 3 priorite […]
>>> 11. Kūno kultūros ir sporto departamentui prie Lietuvos Respublikos Vyriausybės suteikiama teisė vykdyti likusius įsipareigojimus pagal Lietuvos Respublikos Vyriausybės 1999 m. balandžio 28 d. nutarimą Nr. 482 „Dėl lėšų skyrimo“ iš Kūno kultūros ir sporto departamento prie Lietuvos Respublikos Vyriausybės asignavimuose tam tikslui numatytų lėšų.
12. Užsienio reikalų ministerijai, suderinus su Finansų ministerija, suteikiama teisė naudoti paliekamus vieno mėnesio išlaidų dydžio pereinamuosius 2018 metų lėšų likuči […]
13. Asignavimų valdytojams, suderinus su Finansų ministerija, suteikiama teisė Europos Sąjungos ir kitos tarptautinės finansinės paramos lėšų viršplanines įmokas į biudže […]

### 87b162b088f3
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Kūno kultūros ir sporto departamentas prie Lietuvos Respublikos Vyriausybės“, kuri paskutinį teisės aktą registre priėmė 2019-09-19
Register: „Kūno kultūros ir sporto departamentas prie Lietuvos Respublikos Vyriausybės“ adopted 240 acts, the first 1996-06-12, the last 2019-09-19.
Adopted / register number of the citing law: Lietuvos Respublikos 2019 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas

---

## Lietuvos Respublikos įstatymo "Dėl SSRS valstybės saugumo komiteto (NKVD, NKGB, MGB, KGB) vertinimo ir šios organizacijos kadrinių darbuotojų dabartinės veiklos
Citing article, long: the part in question whole, the rest shortened:
1 straipsnis. Buvusių VSK kadrinių darbuotojų veiklos tyrimas
1. Buvę SSRS valstybės saugumo komiteto (NKVD, NKGB, MGB, KGB - toliau VSK) kadriniai darbuotojai, dirbantys įstatymo “Dėl SSRS valstybės saugumo komiteto (NKVD, NKGB, MG […]
2. Buvę VSK kadriniai darbuotojai, prašantys priimti juos dirbti įstatymo “Dėl SSRS valstybės saugumo komiteto (NKVD, NKGB, MGB, KGB) vertinimo ir šios organizacijos kadr […]
>>> 3. Darbdavys (jo įgaliotas atstovas) privalo pranešimą apie darbuotojo buvusį darbą VSK, gautą ne iš jo paties, bet kitu teisėtu būdu arba iškilus neaiškumui dėl darbuotojo priklausymo kadrinių SSRS valstybės saugumo komiteto darbuotojų kategorijai, ne vėliau kaip per 5 darbo dienas perduoti Lietuvos gyventojų genocido ir rezistencijos tyrimo centrui ir Valstybės saugumo departamentui, kad šie atliktų tyrimą ir pateiktų bendrą išvadą, ar pranešimas teisingas ir ar darbuotojui gali būti taikomos išimtys, nustatytos įstatymo „Dėl SSRS valstybės saugumo komiteto (NKVD, NKGB, MGB, KGB) vertinimo ir šios organizacijos kadrinių darbuotojų dabartinės veiklos“ 3 straipsnio 1 dalyje. Jokios išimtys netaikomos, jeigu buvęs VSK kadrinis darbuotojas eina ar pretenduoja eiti pareigas, susijusias su valstybės paslaptį sudarančia informacija. Sprendžiant klausimą dėl išimties, darbo nutraukimu nelaikomas išėjimas į pensiją arba perėjimas į kitą represinę struktūrą okupuotos Lietuvos teritorijoje. Jeigu asmuo padavė pareiškimą nutraukti darbą VSK ne vėliau kaip 1990 m. kovo 12 d., bet buvo atleistas iš darbo vėliau, laikoma, kad asmuo ne vėliau kaip kitą dieną po 1990 m. kovo 11 d. nutraukė savo darbą VSK. Lietuvos gyventojų genocido ir rezistencijos tyrimo centro ir Valstybės saugumo departamento išvadą asmuo gali apskųsti administraciniam teismui per 30 dienų nuo išvados pateikimo darbdaviui (jo įgaliotam atstovui). Jeigu administracinis teismas patenkina asmens skundą ir pripažįsta, kad išvada yra nepagrįsta, o Lietuvos gyventojų genocido ir rezistencijos tyrimo centras ar Valstybės saugumo departamentas neapskundžia tokio sprendimo, asmuo sugrąžinamas į ankstesnį darbą (pareigas) įsiteisėjus teismo sprendimui netaikant Civilinio proceso kodekso [[235 straipsnio 1 dalies 3 punkto]] reikalavimų. Kol įsigalios Administracinių bylų teisenos įstatymas, šias bylas sprendžia Vilniaus apygardos teismas.
4. Lietuvos gyventojų genocido ir rezistencijos tyrimo centras ir Valstybės saugumo departamentas privalo pateikti darbdaviui šio straipsnio 3 dalyje nurodytą bendrą išva […]
5. Jeigu Lietuvos gyventojų genocido ir rezistencijos tyrimo centras ir Valstybės saugumo departamentas pateikia bendrą išvadą, kad asmuo negali dirbti įstatymo “Dėl SSRS […]
6. Jeigu per šio straipsnio 4 dalyje nurodytą laiką Lietuvos gyventojų genocido ir rezistencijos tyrimo centras ir Valstybės saugumo departamentas negali pateikti bendros […]
7. Nušalintam nuo darbo (pareigų) darbuotojui sustabdomas darbo užmokesčio mokėjimas. Jeigu per darbuotojo nušalinimo nuo darbo (pareigų) laiką darbdaviui nepateikiama ši […]
8. Jeigu asmuo, kuris buvo VSK darbuotoju, ne vėliau kaip per 20 dienų nuo šio įstatymo įsigaliojimo dienos praneša darbdaviui, kad jis buvo VSK kadriniu darbuotoju ir dė […]
9. Advokatas, kuris buvo VSK kadriniu darbuotoju, apie tai per 20 dienų nuo įstatymo įsigaliojimo turi raštu pranešti Lietuvos advokatų tarybai ir teisingumo ministrui.
10. Lietuvos advokatų taryba, gavusi iš advokato informaciją apie jo darbą VSK ir atitinkamą informaciją iš Lietuvos gyventojų genocido ir rezistencijos tyrimo centro bei […]
11. Jeigu informacija apie advokato darbą VSK yra gauta ne iš paties advokato, o kitu teisėtu būdu ir ją patvirtina Lietuvos gyventojų genocido ir rezistencijos tyrimo ce […]
12. Pagal įstatymą “Dėl SSRS valstybės saugumo komiteto (NKVD, NKGB, MGB, KGB) vertinimo ir šios organizacijos kadrinių darbuotojų dabartinės veiklos” VSK kadriniu darbuo […]
13. Vertinant, ar buvę VSK kadriniai darbuotojai tyrė tik kriminalines bylas, kriminalinėmis nelaikomos bylos, kai politiškai persekiojamiems asmenims apgaulingai buvo ta […]

### 8926d29c1b1c
Tool says: the reference is older than the law that has this title today.
Details: „235 straipsnio 1 dalies 3 punkto“ → Lietuvos Respublikos civilinio proceso kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo įstatymas. Civilinio civilinio proceso kodekso
Reference: „235 straipsnio 1 dalies 3 punkto“ at 1 str. 3 d.
Register: the law that has this title today is in force since 2003-01-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos civilinio proceso kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo įstatymas. Civilinio proceso kodeksas; būsena – galioja; priimtas 2002-02-28; įsigaliojo 2002-04-06; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2E7C18F61454). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymo "Dėl SSRS valstybės saugumo komiteto (NKVD, NKGB, MGB, KGB) vertinimo ir šios organizacijos kadrinių darbuotojų dabartinės veiklos" įgyvendinimo įstatymas

---

## Lietuvos Respublikos valstybės įmonės Ignalinos atominės elektrinės darbuotojų papildomų užimtumo ir socialinių garantijų įstatymas
Citing article, whole:
2 straipsnis. Pagrindinės Įstatymo sąvokos
>>> 1. Atleidžiami iš darbo darbuotojai – Ignalinos AE darbuotojai, kurie yra įspėti apie darbo sutarties nutraukimą Darbo kodekso [[57 straipsnio 1 dalies 1 punkte]] nustatytu pagrindu dėl Ignalinos AE pirmojo ir antrojo blokų eksploatavimo užbaigimo.
2. Atleidžiamo ar atleisto iš darbo darbuotojo šeimos narys – atleidžiamo ar atleisto iš darbo darbuotojo sutuoktinis, vaikai (įvaikiai) iki 18 metų bei vyresni nedirbantys mokymo įstaigų dieninių skyrių nesusituokę moksleiviai ir studentai, kol jiems sukaks 24 metai, taip pat kartu gyvenantys darbuotojo ir jo sutuoktinio tėvai (įtėviai).
>>> 3. Atleisti iš darbo darbuotojai – Ignalinos AE darbuotojai, su kuriais yra nutrauktos darbo sutartys Darbo kodekso [[57 straipsnio 1 dalies 1 punkte]] nustatytu pagrindu dėl Ignalinos AE pirmojo ir antrojo blokų eksploatavimo užbaigimo.
4. Ignalinos AE eksploatavimo nutraukimas – teisinių, organizacinių ir techninių priemonių įgyvendinimas, siekiant saugiai dezaktyvuoti ir išmontuoti Ignalinos AE, sutvarkyti eksploatavimo nutraukimo atliekas ir liekanas, kai nusprendžiama, kad Ignalinos AE niekada nebebus naudojama pagal pagrindinę paskirtį.
5. Ignalinos AE pirmojo ir antrojo blokų eksploatavimo užbaigimas – procesas, kurio pradžia yra Vyriausybės sprendimo dėl Ignalinos AE pirmojo bloko sustabdymo datos įsigaliojimas, o pabaiga – Valstybinės atominės energetikos saugos inspekcijos išduotos licencijos eksploatuoti Ignalinos AE antrąjį bloką galiojimo panaikinimo data.
6. Kompensuojamosios darbo vietos – darbo vietos, pirmiausiai Ignalinos AE regione, atleistiems iš darbo darbuotojams įdarbinti, atitinkančios jų išsilavinimą ir kvalifikaciją.
7. Papildomos užimtumo ir socialinės garantijos – šio Įstatymo nustatytos užimtumo ir socialinės garantijos, kurios nėra nustatytos užimtumą, darbo santykius bei socialines garantijas reglamentuojančiuose įstatymuose ir kituose teisės aktuose.
ANTRASIS SKIRSNIS
UŽimtumo garantijos

### 65d0d20f3180
Tool says: the reference is older than the law that has this title today.
Details: „57 straipsnio 1 dalies 1 punkte“ → Lietuvos Respublikos darbo kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo įstatymas darbo kodekso
Reference: „57 straipsnio 1 dalies 1 punkte“ at 2 str. 1 d.
Register: the law that has this title today is in force since 2017-07-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos darbo kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo įstatymas; būsena – galioja; priimtas 2016-09-14; įsigaliojo 2017-07-01; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/f6d686707e7011e6b969d7ae07280e89). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos valstybės įmonės Ignalinos atominės elektrinės darbuotojų papildomų užimtumo ir socialinių garantijų įstatymas

### 5c399e74021b
Tool says: the reference is older than the law that has this title today.
Details: „57 straipsnio 1 dalies 1 punkte“ → Lietuvos Respublikos darbo kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo įstatymas darbo kodekso
Reference: „57 straipsnio 1 dalies 1 punkte“ at 2 str. 3 d.
Register: the law that has this title today is in force since 2017-07-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos darbo kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo įstatymas; būsena – galioja; priimtas 2016-09-14; įsigaliojo 2017-07-01; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/f6d686707e7011e6b969d7ae07280e89). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos valstybės įmonės Ignalinos atominės elektrinės darbuotojų papildomų užimtumo ir socialinių garantijų įstatymas

---

## Lietuvos Respublikos įstatymas dėl amnestijos akto
Citing article, whole:
4 straipsnis. Nuteistieji, kuriems netaikoma amnestija
¶1 Šio įstatymo 1 straipsnyje, 3 straipsnio 1 dalyje ir 2 dalies 1, 2 punktuose numatytais atvejais amnestija netaikoma:
1) asmenims, nuteistiems už genocidą pagal Įstatymą „Dėl atsakomybės už Lietuvos gyventojų genocidą“;
2) asmenims, kuriems paskirta laisvės atėmimo iki gyvos galvos bausmė arba mirties bausmė pakeista laisvės atėmimu iki gyvos galvos;
3) asmenims, už tyčinius nusikaltimus nuteistiems laisvės atėmimu daugiau nei 15 metų;
4) asmenims, padariusiems kelis nusikaltimus, jeigu bent dėl vieno iš tų nusikaltimų šis įstatymas amnestijos nenumato;
>>> 5) asmenims, nuteistiems už itin pavojingus valstybinius nusikaltimus (Baudžiamojo kodekso 62–71 straipsniai); banditizmą (Baudžiamojo kodekso 75 straipsnis); masines riaušes (Baudžiamojo kodekso 78 straipsnis); neteisėto užsieniečių gabenimo per Lietuvos Respublikos valstybės sieną arba neteisėtai valstybės sieną perėjusių užsieniečių slėpimo ar gabenimo Lietuvos Respublikoje organizavimą (Baudžiamojo kodekso 82^1 straipsnio 3 dalis); tyčinį nužudymą sunkinančiomis aplinkybėmis (Baudžiamojo kodekso [[105 straipsnis]]); išžaginimą (Baudžiamojo kodekso [[118 straipsnio 4 dalis]]); įkaitų paėmimą (Baudžiamojo kodekso [[131^1 straipsnio 2 dalis]]); prekybą žmonėmis (Baudžiamojo kodekso [[131^3 straipsnio 2 dalis]]); kėsinimąsi į policininko ar policijos rėmėjo gyvybę (Baudžiamojo kodekso [[203^1 straipsnis]]); nusikalstamą susivienijimą (Baudžiamojo kodekso [[227^1 straipsnio 2 dalis]]); teroro aktą (Baudžiamojo kodekso [[227^3 straipsnio 3 dalis]]); neteisėtą psichotropinių ar narkotinių medžiagų gaminimą, įsigijimą, laikymą, gabenimą, siuntimą, pardavimą ar kitokį platinimą (Baudžiamojo kodekso [[232^1 straipsnio 4 ir 5 dalys]]); psichotropinių ar narkotinių medžiagų grobimą (Baudžiamojo kodekso 232^2 straipsnio 3 dalis); radioaktyviųjų medžiagų grobimą (Baudžiamojo kodekso 234^2 straipsnis); nusikalstamų grupių ginklavimą (Baudžiamojo kodekso 234^4 straipsnis); orlaivio nuvarymą (Baudžiamojo kodekso 249^2 straipsnio 2 ir 3 dalys); plėšimą (Baudžiamojo kodekso 272 straipsnio 3 dalis); turto prievartavimą (Baudžiamojo kodekso 273 straipsnio 3 dalis); sukčiavimą (Baudžiamojo kodekso 274 straipsnio 3 dalis); kyšio priėmimą (Baudžiamojo kodekso 282 straipsnio 2 dalis); kontrabandą (Baudžiamojo kodekso 312 straipsnio 3 dalis); karo nusikaltimus (Baudžiamojo kodekso 333–339 straipsniai);
6) asmenims, nuteistiems už nusikaltimus, padarytus laisvės atėmimo vietose.

### 24321a0262a8
Tool says: the reference is older than the law that has this title today.
Details: „105 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „105 straipsnis“ at 4 str. 1 d. 5 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos akto

### 257a5f251045
Tool says: the reference is older than the law that has this title today.
Details: „118 straipsnio 4 dalis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „118 straipsnio 4 dalis“ at 4 str. 1 d. 5 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos akto

### 10d3ec223c92
Tool says: the reference is older than the law that has this title today.
Details: „131^1 straipsnio 2 dalis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „131^1 straipsnio 2 dalis“ at 4 str. 1 d. 5 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos akto

### fdc33cf3957d
Tool says: the reference is older than the law that has this title today.
Details: „131^3 straipsnio 2 dalis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „131^3 straipsnio 2 dalis“ at 4 str. 1 d. 5 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos akto

### e508b199cede
Tool says: the reference is older than the law that has this title today.
Details: „203^1 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „203^1 straipsnis“ at 4 str. 1 d. 5 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos akto

### 076542910b6a
Tool says: the reference is older than the law that has this title today.
Details: „227^1 straipsnio 2 dalis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „227^1 straipsnio 2 dalis“ at 4 str. 1 d. 5 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos akto

### d5be8a01eb66
Tool says: the reference is older than the law that has this title today.
Details: „227^3 straipsnio 3 dalis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „227^3 straipsnio 3 dalis“ at 4 str. 1 d. 5 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos akto

### a2edb8c5a6ed
Tool says: the reference is older than the law that has this title today.
Details: „232^1 straipsnio 4 ir 5 dalys“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „232^1 straipsnio 4 ir 5 dalys“ at 4 str. 1 d. 5 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos akto

---

## Lietuvos Respublikos paveldimo turto mokesčio įstatymas
Citing article, whole:
14 straipsnis. Įstatymo įsigaliojimas
1. Šis Įstatymas įsigalioja nuo 2003 m. sausio 1 d.
2. Nuo 2003 m. sausio 1 d. pripažįstami netekusiais galios:
>>> 1) Lietuvos Respublikos paveldimo ar dovanojamo turto mokesčio įstatymas (Žin., 1995, Nr. 52-1277);
2) Lietuvos Respublikos paveldimo ar dovanojamo turto mokesčio įstatymo 8 straipsnio pakeitimo įstatymas (Žin., 1996, Nr. 46-1115);
3) Lietuvos Respublikos paveldimo ar dovanojamo turto mokesčio įstatymo 11 straipsnio pakeitimo įstatymas (Žin., 1996, Nr. 62-1462);
4) Lietuvos Respublikos paveldimo ar dovanojamo turto mokesčio įstatymo 6, 7, 8 straipsnių pakeitimo ir papildymo įstatymas (Žin., 1997, Nr. 94-2357).
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
RESPUBLIKOS PREZIDENTAS VALDAS ADAMKUS
Pakeitimai:
1.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos paveldimo turto mokesčio įstatymo Nr. IX-1239 6 ir 7 straipsnių pakeitimo įstatymas

### 7189fa62b780
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2003-01-01: Lietuvos Respublikos paveldimo ar dovanojamo turto mokesčio įstatymas
Register: the cited law is not in force since 2003-01-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos paveldimo ar dovanojamo turto mokesčio įstatymas; būsena – negalioja; priimtas 1995-06-13; įsigaliojo 1995-06-23; nebegalioja nuo 2003-01-01 (https://e-tar.lt/portal/lt/legalAct/TAR.5D30795710C9). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos paveldimo turto mokesčio įstatymas

---

## Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymas
Citing article, long: the part in question whole, the rest shortened:
79 straipsnis. Netekę galios įstatymai
Įsigaliojus šiam įstatymui, pripažinti netekusiais galios:
>>> 1) Lietuvos Respublikos savanoriškosios krašto apsaugos tarnybos įstatymas (Žin., 1991, Nr.4-106);
2) Lietuvos Respublikos krašto apsaugos tarnybos įstatymas (Žin., 1996, Nr. 101-2302);
3) Lietuvos Respublikos krašto apsaugos tarnybos įstatymo 6 straipsnio pakeitimo įstatymas (Žin., 1997, Nr.30-705);
4) Lietuvos Respublikos krašto apsaugos tarnybos įstatymo 40 straipsnio įgyvendinimo įstatymas (Žin., 1997, Nr.41-990).
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
RESPUBLIKOS PREZIDENTAS VALDAS ADAMKUS
Lietuvos Respublikos
krašto apsaugos sistemos organizavimo
ir karo tarnybos įstatymo
1 priedas
profesinės karo tarnybos karių tarnybiniO atlyginimO KOEFICIENTAI
Eil. Nr.
Karių laipsniai
Koeficientas (pareiginės algos (atlyginimo) baziniais dydžiais)
tarnybos metai pagal laipsnį
1-ieji
2-ieji
3-ieji
4-ieji
5-ieji ir tolesni
1.
Generolas, admirolas
3,72
3,72
3,72
3,72
3,72
2.
Generolas leitenantas, viceadmirolas
3,48
3,51
3,51
3,51
3,51
3.
Generolas majoras, kontradmirolas
3,16
3,19
3,19
3,19
3,19
4.
Brigados generolas, flotilės admirolas
2,86
2,89
2,89
2,89
2,89
5.
Pulkininkas, jūrų kapitonas
2,49
2,52
2,55
2,58
2,58
6.
Pulkininkas leitenantas, komandoras
2,13
2,16
2,19
2,22
2,25
7.
Majoras, komandoras leitenantas
1,87
1,90
1,93
1,96
1,99
8.
Kapitonas, kapitonas leitenantas
1,63
1,65
1,67
1,69
1,69
9.
Vyresnysis leitenantas
1,46
1,48
1,50
1,50
1,50
10.
Leitenantas
1,22
1,24
1,24
1,24
1,24
11.
Seržantas majoras, vyresnysis laivūnas
1,81
1,84
1,87
1,87
1,87
12.
Viršila, laivūnas
1,52
1,54
1,56
1,56
1,56
13.
Štabo seržantas, štabo laivūnas, štabo seržantas specialistas, štabo laivūnas specialistas
1,36
1,38
1,40
1,40
1,40
14.
Vyresnysis seržantas, vyresnysis seržantas specialistas
1,25
1,27
1,29
1,29
1,29
15.
Seržantas, seržantas specialistas
1,12
1,14
1,14
1,14
1,14
16.
Grandinis
1,06
1,08
1,08
1,08
1,08
17.
Vyresnysis eilinis, vyresnysis jūreivis
0,97
0,97
0,97
0,97
0,97
18.
Eilinis, jūreivis
0,89
0,89
0,89
0,89
0,89
19.
Jaunesnysis eilinis, jaunesnysis jūreivis
0,87
0,87
0,87
0,87
0,87
_______________________
Priedo pakeitimai:
Lietuvos Respublikos
krašto apsaugos sistemos organizavimo
ir karo tarnybos įstatymo
2 priedas
PROFESINĖS KARO TARNYBOS KARIŲ TIESIOGIAI VYKDOMOS PAREIGOS, SUSIJUSIOS SU YPATINGA SPECIFIKA, UŽDUOTYS, KURIOMS ATLIKTI REIKIA YPATINGOS PSICHOLOGINĖS IR FIZINĖS IŠTVERM […]
1. Profesinės karo tarnybos karių tiesiogiai vykdomos pareigos, susijusios su ypatinga specifika
Koeficientas (pareiginės algos (atlyginimo) baziniais dydžiais)
1.1. Specialiosios operacijos ir karinis rengimasis joms
0,27– 0,57
1.2. Specialiosios žvalgybos ir karinis rengimasis joms
0,27–0,32
1.3. Skrydžiai orlaivio įgulos sudėtyje
0,11–0,21
1.4. Pratybos ir kovinis budėjimas kartu su laivo įgula
0,11–0,21
1.5. Nardymas ir kiti veiksmai po vandeniu
0,11–0,21
1.6. Išminavimo ir sprogdinimo darbai
0,11–0,21
1.7. Šuoliai parašiutu
0,11–0,21
1.8. Nusileidimas iš sraigtasparnių virve
0,11–0,21
1.9. Nusileidimas virve nuo aukštų objektų / kopimas virve į juos
0,11–0,21
1.10. Laivų šturmas (iš vandens)
0,11–0,21
1.11. Persikėlimas per gilias (nuo 2 m) vandens kliūtis
0,11–0,21
1.12. Tiesioginis Lietuvos Respublikos oro erdvės stebėjimas, ginkluotės valdymas ir kontroliavimas kovinio budėjimo metu
0,11–0,21
2. Užduotys, kurioms atlikti reikia ypatingos psichologinės ir fizinės ištvermės
Koeficientas
(pareiginės algos (atlyginimo) baziniais dydžiais)
2.1. Lauko pratybos kareivinių režimu
0,8
2.2. Pagalba kitoms valstybės ir savivaldybių institucijoms
0,32
2.3. Tarnyba kareivinių režimu aukštesniu negu įprastiniu budrumo lygiu
0,27
2.4. Budėjimas greitojo reagavimo pajėgose
0,11
2.5. Budėjimas taikos meto užduočių vykdymo pajėgose
0,11
2.6. Tarnybinių užduočių vykdymas ne trumpiau nei 5 tarnybos dienas kitoje tarnybos vietovėje Lietuvos Respublikoje
0,11
_______________________
Papildyta priedu:
Priedo pakeitimai:
Lietuvos Respublikos
krašto apsaugos sistemos organizavimo
ir karo tarnybos įstatymo
3 priedas
PROFESINĖS KARO TARNYBOS KARIŲ, KARIŲ SAVANORIŲ AR KITŲ SAVANORIŠKOS NENUOLATINĖS KARO TARNYBOS KARIŲ KIEKVIENŲ
5 METŲ TARNYBOS IŠMOKŲ DYDŽIAI
Eil.
Nr.
Ištarnauta metų pagal profesinės karo tarnybos arba kario savanorio ir kitą savanoriškos nenuolatinės karo tarnybos sutartį
Paskutinių 5 metų profesinės karo tarnybos karių, karių savanorių ar kitų savanoriškos nenuolatinės karo tarnybos karių išmokų koeficientai (baziniais dydžiais), priklaus […]
profesinės karo tarnybos karių išmokų dydžiai
karių savanorių ir kitų savanoriškos nenuolatinės karo tarnybos karių išmokų dydžiai
puikiai
labai gerai
gerai
puikiai
labai gerai
gerai
1.
5 metai
3,13
2,09
1,05
0,63
0,42
0,21
2.
10 metų
3,34
2,30
1,26
0,84
0,63
0,42
3.
15 metų
3,55
2,51
1,46
1,05
0,84
0,63
4.
20 metų
3,76
2,71
1,67
1,26
1,05
0,84
5.
25 metai
3,96
2,92
1,88
1,46
1,26
1,05
6.
30 metų
4,17
3,13
2,09
1,67
1,46
1,26
7.
35 metai
4,38
3,34
2,30
1,88
1,67
1,46
8.
40 metų
4,59
3,55
2,51
2,09
1,88
1,67
____________________
Papildyta priedu:
Priedo pakeitimai:
Pakeitimai:
1.
Lietuvos Respublikos Seimas, Įstatymas
LIETUVOS RESPUBLIKOS KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 14, 36, 55 STRAIPSNIŲ PAPILDYMO ĮSTATYMAS
2.
Lietuvos Respublikos Seimas, Įstatymas
LIETUVOS RESPUBLIKOS KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 2, 3, 10, 11, 13, 25, 26, 28, 31, 34, 38, 39, 40, 43, 45, 46, 48, 50, 53, 54, 55, 56, […]
3.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 11, 20, 21, 25, 36, 38, 39, 40, 42, 63, 71, 72, 73, 74, 75, 77(1) STRAIPSNIŲ PAKEITIMO IR PAPILDYMO ĮSTATY […]
4.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 3, 14 IR 18 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Šis įstatymas įsigalioja nuo 2000 m. lapkričio 1 d.
5.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 38 STRAIPSNIO PAKEITIMO ĮSTATYMAS
6.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 9 STRAIPSNIO PAPILDYMO ĮSTATYMAS
7.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 2, 5, 7, 9, 10, 18, 31, 42, 48, 59, 60, 61, 68, 72 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
8.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 66 IR 67 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Šis Įstatymas įsigalioja kartu su Lietuvos Respublikos baudžiamuoju kodeksu (Žin., 2000, Nr. 89-2741) ir Lietuvos Respublikos baudžiamojo proceso kodeksu (Žin., 2002, Nr. […]
9.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 10, 13, 25, 55, 60, 71, 72, 73, 74, 75, 77(1) STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
10.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 2 STRAIPSNIO PAKEITIMO ĮSTATYMAS
11.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBĖS TARNYBOS ĮSTATYMO, VIDAUS TARNYBOS STATUTO, BIUDŽETINIŲ ĮSTAIGŲ ĮSTATYMO, DIPLOMATINĖS TARNYBOS ĮSTATYMO, KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS […]
Šis įstatymas įsigalioja nuo 2005 m. sausio 1 d.
12.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 2, 3, 5, 7, 9, 10, 11, 12, 13, 14, 16, 20, 21, 28, 34, 36, 38, 39, 42, 44, 45, 49, 52, 53, 54, 55, 62, 67, […]
13.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 68 STRAIPSNIO PAKEITIMO ĮSTATYMAS
Šis įstatymas įsigalioja nuo 2005 m. kovo 1 d.
Jeigu profesinės karo tarnybos kariams, esantiems vaiko priežiūros, kol jam sueis vieni metai, atostogose, pagal šio įstatymo nuostatas apskaičiuota 70 procentų vidutinio […]
14.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 59 STRAIPSNIO PAKEITIMO IR PAPILDYMO ĮSTATYMAS
15.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 13, 23 IR 24 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
16.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 77(1) STRAIPSNIO PAKEITIMO ĮSTATYMAS
17.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 2, 7, 10, 16, 18, 21, 24, 28, 36, 46, 49, 50, 52, 53, 56, 59, 65, 67, 68, 77(1) STRAIPSNIŲ, PENKTOJO SKIRS […]
Šis įstatymas įsigalioja nuo 2006 m. liepos 1 d., išskyrus šio straipsnio 2 dalyje nurodytas nuostatas.
Šio įstatymo 5 straipsnis įsigalioja nuo 2006 m. spalio 1 d.
Įsigaliojus šiam įstatymui, profesinės karo tarnybos kariams, esantiems vaiko priežiūros, kol jam sueis vieni metai, atostogose, apskaičiuotos sumos perskaičiuojamos vado […]
18.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 77(1) STRAIPSNIO PAKEITIMO ĮSTATYMAS
19.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 22, 72 IR 73 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO ĮSTATYMAS
20.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 68 STRAIPSNIO PAKEITIMO IR PAPILDYMO ĮSTATYMAS
Šis įstatymas įsigalioja 2008 m. sausio 1 d.
Įsigaliojus šiam įstatymui, profesinės karo tarnybos kariams iki tol mokama išmoka pagal Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstat […]
Profesinės karo tarnybos kariams, esantiems vaiko priežiūros atostogose (nepaisant to, ar vaiko priežiūros atostogos tęsiamos, ar suteikiamos iš naujo), kuriems išmokos m […]
21.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 28, 34 IR 41 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
22.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 9, 10, 11, 13, 14, 15, 16, 52, 54 IR 57 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
23.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 2, 5, 12, 18 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO BEI ĮSTATYMO PAPILDYMO 18(1) STRAIPSNIU ĮSTATYMAS
Šis įstatymas įsigalioja 2009 m. sausio 1 d.
24.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 68 STRAIPSNIO PAKEITIMO ĮSTATYMAS
Šis įstatymas įsigalioja 2008 m. liepos 1 d.
Profesinės karo tarnybos kariams, kuriems išmokų mokėjimas vaiko priežiūros atostogų laikotarpiu buvo nutrauktas dėl to, kad jiems buvo paskirta tokia išmoka už kitą vaik […]
25.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 7, 9, 10 IR 15 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Šis įstatymas įsigalioja 2009 m. liepos 1 d.
26.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 3, 9, 14 IR 42 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Šis įstatymas įsigalioja 2010 m sausio 1 d.
28.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 18 STRAIPSNIO PAKEITIMO ĮSTATYMAS
Šis įstatymas įsigalioja 2010 m. liepos 1 d.
29.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 2, 3, 10, 11, 16, 17, 18, 21, 22, 28, 29, 31, 32, 33, 34, 36, 38, 42, 44, 45, 50, 52, 53, 54, 55, 59, 62,  […]
Šio įstatymo 12, 14, 20, 22, 23, 24 straipsniai, 25 straipsnio 1 dalis, 34 ir 35 straipsniai įsigalioja 2011 m. sausio 1 d.
Šio įstatymo 31 straipsnis įsigalioja 2012 m. sausio 1 d.
30.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 68 STRAIPSNIO PAKEITIMO ĮSTATYMAS
Šio įstatymo nuostatos dėl nėštumo ir gimdymo atostogų, tėvystės atostogų ir vaiko priežiūros atostogų laikotarpiais pareigūnams mokamų išmokų įsigalioja 2011 m. liepos 1 […]
Šio įstatymo nuostatos dėl laikinojo nedarbingumo laikotarpiu pareigūnams mokamų išmokų įsigalioja 2010 m. rugpjūčio 1 d.
Šio įstatymo nuostatos taikomos po šio įstatymo įsigaliojimo skiriamoms išmokoms.
31.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 48 STRAIPSNIO PAKEITIMO ĮSTATYMAS
32.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 9, 10, 13, 14, 54, 57 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO IR 15 STRAIPSNIO PRIPAŽINIMO NETEKUSIU GALIOS ĮSTA […]
33.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 9 STRAIPSNIO PAKEITIMO ĮSTATYMAS
Šis įstatymas įsigalioja 2011 m. liepos 1 d.
34.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 2, 10, 11, 13, 17, 21, 22, 23, 28, 29, 30, 31, 32, 34, 36, 37, 38, 44, 47, 48, 49, 50, 54, 55, 59, 60, 62, […]
Šis įstatymas, išskyrus 38 straipsnį, įsigalioja 2011 m. rugsėjo 1 d.
35.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 38 IR 43 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
36.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 68 STRAIPSNIO PAKEITIMO ĮSTATYMAS
Šio įstatymo nuostatos taikomos apskaičiuojant ligos pašalpas nuo 2012 m. sausio 1 d.
37.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 2, 3, 9, 10, 25, 60, 63, 72, 73, 74 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO BEI 77(1) STRAIPSNIO PRIPAŽINIMO NET […]
Šio įstatymas įsigalioja 2013 m. sausio 1 d.
38.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 2, 9, 20, 36, 50, 55, 59, 60, 63, 64, 65, 68, 71, 72, 77, 77(2) STRAIPSNIŲ PAKEITIMO IR PAPILDYMO IR ĮSTAT […]
Šis įstatymas, išskyrus 19 straipsnio 3 ir 4 dalis, įsigalioja 2013 m. sausio 1 d.
Šio įstatymo 19 straipsnio 3 dalis įsigalioja įsigaliojus šio įstatymo 19 straipsnio 4 dalyje numatytam (numatytiems) įstatymui (įstatymams).
39.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 68 STRAIPSNIO PAKEITIMO ĮSTATYMAS
40.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 36 STRAIPSNIO PAKEITIMO ĮSTATYMAS
Profesinės karo tarnybos kariai, kuriems iki šio įstatymo įsigaliojimo, vadovaujantis Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo […]
41.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 42 IR 43 STRAIPSNIŲ PAPILDYMO IR PAKEITIMO ĮSTATYMAS
42.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 69 STRAIPSNIO PAKEITIMO IR PAPILDYMO ĮSTATYMAS
Šis įstatymas, išskyrus 3 straipsnį, įsigalioja 2014 m. sausio 1 d.
43.
Lietuvos Respublikos Seimas, Įstatymas
LIETUVOS RESPUBLIKOS KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO NR. VIII-723 8 STRAIPSNIO PAKEITIMO ĮSTATYMAS
*** Pabaiga ***
Konstitucinio Teismo nutarimai:
1.
Lietuvos Respublikos Konstitucinis Teismas, Nutarimas
2002-07-02, Žin., 2002, Nr. 69-2832 (2002-07-05)
DĖL LIETUVOS RESPUBLIKOS KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 48 STRAIPSNIO 2 DALIES ATITIKTIES LIETUVOS RESPUBLIKOS KONSTITUCIJAI
Pakeitimai:
1.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 38, 45, 70 ir 73 straipsnių pakeitimo įstatymas
2.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 67 straipsnio pakeitimo įstatymas
3.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 3 ir 14 straipsnių pakeitimo įstatymas
4.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 10, 18 ir 25 straipsnių pakeitimo įstatymas
5.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 73, 74 ir 75 straipsnių pakeitimo ir 77 straipsnio pripažinimo netekusiu […]
6.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 67 straipsnio pakeitimo įstatymas
7.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 64 ir 68 straipsnių pakeitimo įstatymas
8.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 46 straipsnio pakeitimo įstatymas
9.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 26 ir 72 straipsnių pakeitimo įstatymas
10.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 13, 18, 20, 28, 29, 31, 35, 38, 54, 56, 59, 60, 61, 62, 63, 65, 65-1, 67 […]
11.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 65 ir 65-1 straipsnių pakeitimo įstatymas
12.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 56 straipsnio pakeitimo įstatymas
13.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 42 straipsnio pakeitimo įstatymas
14.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 2, 35, 42, 44, 49, 59, 60, 61, 62, 63, 64, 65-1, 69 straipsnių pakeitimo […]
15.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 10-1, 11 ir 59 straipsnių pakeitimo įstatymas
16.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 65, 66, 67, 68, 70 ir 72 straipsnių pakeitimo įstatymas
17.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 2, 12, 13, 18, 20, 21, 28, 29, 44, 53, 55, 59, 62, 65, 65-1, 67, 68 ir 7 […]
18.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 65, 66, 67, 68, 70 ir 72 straipsnių pakeitimo įstatymo Nr. XII-2510 7 st […]
19.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 2, 31, 32, 32-1, 35, 36, 45, 47, 53, 54, 60, 63-1, 64 straipsnių pakeiti […]
20.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 3, 9, 10, 11, 13, 14, 54 ir 57 straipsnių pakeitimo įstatymas
21.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 10 straipsnio pakeitimo įstatymas
22.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 3 straipsnio pakeitimo įstatymas
23.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 1, 10, 42, 58, 59, 60, 61, 63, 65, 65-1, 67, 68, 69, 70, 72, 77-2 straip […]
24.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 63 straipsnio pakeitimo įstatymas
25.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 1, 10, 42, 58, 59, 60, 61, 63, 65, 65-1, 67, 68, 69, 70, 72, 77-2 straip […]
26.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 60, 61-1 ir 67 straipsnių pakeitimo įstatymas
27.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 1, 2, 5, 9, 10, 25, 60, 61-1, 63, 65, 65-1 straipsnių ir šeštojo skirsni […]
28.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 42 straipsnio pakeitimo įstatymas
29.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 2 ir 18 straipsnių pakeitimo įstatymas
30.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 10, 10-1 ir 11 straipsnių pakeitimo įstatymas
31.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 2, 8, 10, 10-1, 13, 21, 22, 23, 28, 29, 32-1, 34, 35, 36, 37, 38, 43, 44 […]
32.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr.VIII-723 3, 14 ir 18 straipsnių pakeitimo įstatymas
33.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 papildymo 5-1 straipsniu ir 65 straipsnio pakeitimo įstatymas
34.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 3, 9, 59, 60 ir 69 straipsnių pakeitimo ir Įstatymo papildymo 10-2 strai […]
35.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 3, 12, 13, 14, 17, 21, 23 ir 67 straipsnių pakeitimo įstatymas
36.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 40 ir 48 straipsnių pakeitimo įstatymas
37.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 3 ir 12 straipsnių pakeitimo įstatymas
38.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 2, 9, 20, 35, 43, 51, 63, 63-1, 64, 67 ir 68 straipsnių pakeitimo įstaty […]
39.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 18 straipsnio pakeitimo įstatymas
40.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 2, 10, 21 ir 22 straipsnių pakeitimo įstatymas
41.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 20 straipsnio pakeitimo įstatymas
42.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 61 straipsnio pakeitimo įstatymas
43.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 pakeitimo įstatymas
44.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 42 straipsnio pakeitimo įstatymas
45.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 2, 18 ir 42 straipsnių pakeitimo įstatymas
46.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 13, 52, 54 straipsnių ir 1 priedo pakeitimo įstatymas
47.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 pakeitimo įstatymo Nr. XIV-1179 28 ir 29 straipsnių pakeitimo įstatymas
48.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 pakeitimo įstatymas
49.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 pakeitimo įstatymo Nr. XIV-1179 19, 28, 29, 31 ir 32 straipsnių pakeitim […]
50.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 32 ir 47 straipsnių pakeitimo įstatymas
51.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 2, 10, 10-1, 11, 13, 21, 36, 47, 60, 63, 64, 65 ir 68 straipsnių pakeiti […]
52.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 pakeitimo įstatymo Nr. XIV-2368 36 straipsnio pakeitimo įstatymas
53.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 2, 23, 28, 29, 38, 54, 61, 63-1 ir 65-1 straipsnių pakeitimo įstatymas
54.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 61 straipsnio pakeitimo įstatymas
55.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 10, 10-1, 20, 38, 47, 54, 60 straipsnių ir 1, 2 priedų pakeitimo ir Įsta […]
56.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 61 straipsnio pakeitimo įstatymas

### e6c5ce8d71fc
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 1998-05-27: Lietuvos Respublikos savanoriškosios krašto apsaugos tarnybos įstatymas
Register: the cited law is not in force since 1998-05-27.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos savanoriškosios krašto apsaugos tarnybos įstatymas; būsena – negalioja; priimtas 1991-01-17; įsigaliojo 1991-01-17; nebegalioja nuo 1998-05-27 (https://e-tar.lt/portal/lt/legalAct/TAR.62297C88717F). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymas

---

## Lietuvos Respublikos bankų įstatymas
Citing article, whole:
56^6 straipsnis. Pranešimas apie reikšmingą turto ir (arba) įsipareigojimų perleidimą
>>> 1. Bankas, finansų kontroliuojančioji bendrovė ar mišrios veiklos finansų kontroliuojančioji įmonė, kurioms taikomas Įmonių, priklausančių finansų konglomeratui, papildomos priežiūros įstatymo [[12^1 straipsnio 1 dalyje]] nustatytas reikalavimas dėl įrašymo į Finansų kontroliuojančiųjų bendrovių ir mišrios veiklos finansų kontroliuojančiųjų įmonių viešąjį sąrašą, turi pareigą iš anksto priežiūros institucijai raštu pranešti apie reikšmingą turto ir (arba) įsipareigojimų perleidimą, kurį jie ketina atlikti sudarydami pardavimo arba bet kokį kitą sandorį (toliau šiame skirsnyje – sandoris). Pareiga pranešti taip pat taikoma atskirai kiekvienam šioje dalyje nurodytam subjektui, kai sandoris sudaromas tos pačios finansinės grupės viduje. Pareiga pranešti taikoma atskirai kiekvienam šioje dalyje nurodytam subjektui, dalyvaujančiam tame pačiame sandoryje. Priežiūros institucija nedelsdama, ne vėliau kaip per 10 darbo dienų nuo pranešimo gavimo dienos raštu patvirtina pranešimo gavimą.
2. Sandoris laikomas reikšmingu, jeigu sandorio vertė lygi bent 10 procentų subjekto, nurodyto šio straipsnio 1 dalyje, viso turto arba įsipareigojimų vertės. Jeigu sandoris vykdomas tarp tos pačios finansinės grupės subjektų, nurodytų šio straipsnio 1 dalyje, jis laikomas reikšmingu, jeigu sandorio vertė lygi bent 15 procentų subjekto, nurodyto šio straipsnio 1 dalyje, viso turto arba įsipareigojimų vertės.
3. Patronuojančiajai finansų kontroliuojančiajai bendrovei ir patronuojančiajai mišrios veiklos finansų kontroliuojančiajai įmonei sandorio vertės procentinė dalis taikoma konsoliduotai.
4. Apskaičiuojant šio straipsnio 2 dalyje nurodytą procentinį dydį neatsižvelgiama į:
1) neveiksnių pozicijų perleidimą;
2) turto, skirto įtraukti į užtikrinamojo turto grupę, kaip ji apibrėžta Lietuvos Respublikos pakeitimo vertybiniais popieriais ir padengtųjų obligacijų įstatymo 3 straipsnio 19 dalyje, perleidimą;
3) turto, kuris turi būti pakeistas vertybiniais popieriais, perleidimą;
4) turto ir (arba) įsipareigojimų perleidimą, kai jis atliekamas taikant pertvarkymo priemones, įgaliojimus ir mechanizmus, numatytus pagal Finansinio tvarumo įstatymą.
Papildyta skirsniu:
SEPTINTASIS^3 SKIRSNIS
ĮMONIŲ JUNGIMAS IR SKAIDYMAS

### 2c1af7b34e1a
Tool says: the reference is older than the law that has this title today.
Details: „12^1 straipsnio 1 dalyje“ → Lietuvos Respublikos įmonių, priklausančių finansų konglomeratui, papildomos priežiūros įstatymas įmonių, priklausančių finansų konglomeratui, papildomos priežiūros įstatymo
Reference: „12^1 straipsnio 1 dalyje“ at 56^6 str. 1 d.
Register: the law that has this title today is in force since 2004-08-11.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos įmonių, priklausančių finansų konglomeratui, papildomos priežiūros įstatymas; būsena – galioja; priimtas 2004-07-15; įsigaliojo 2004-08-11; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2C94E75C224B). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos bankų įstatymas
