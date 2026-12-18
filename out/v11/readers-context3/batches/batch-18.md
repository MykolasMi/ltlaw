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

## Lietuvos Respublikos užimtumo įstatymas
Citing article, whole:
38 straipsnis. Įdarbinimas pagal pameistrystės darbo sutartį
>>> 1. Įdarbinimas pagal pameistrystės darbo sutartį gali būti organizuojamas asmenims, kurie taikant pameistrystės formą dalyvauja profesinio mokymo priemonėse šio įstatymo 37 straipsnyje nustatyta tvarka, neformaliojo suaugusiųjų švietimo priemonėse šio įstatymo 39^2 straipsnyje nustatyta tvarka arba aukštą pridėtinę vertę kuriančių kvalifikacijų ir kompetencijų įgijimo priemonėse šio įstatymo [[39^3 straipsnyje]] nustatyta tvarka. Mokymo stipendija nemokama, kai asmeniui, atsižvelgiant į jo dirbtas valandas, mokamas darbo užmokestis pagal pameistrystės darbo sutartį.
2. Darbdaviams, kurie vykdo profesinį mokymą pagal pameistrystės formą, kurie pagal pameistrystės darbo sutartį įdarbino Užimtumo tarnybos siųstus asmenis ir kurie pateikė paraišką, kompensuojama:
1) 50 procentų pagal pameistrystės darbo sutartį įdarbintam asmeniui darbdavio apskaičiuotų draudžiamųjų pajamų, nuo kurių Valstybinio socialinio draudimo įstatymo nustatyta tvarka apskaičiuotos ir privalo būti sumokėtos valstybinio socialinio draudimo įmokos ir kurios įrašytos Lietuvos Respublikos apdraustųjų valstybiniu socialiniu draudimu ir valstybinio socialinio draudimo išmokų gavėjų registre, dalies, neviršijančios 1,5 Lietuvos Respublikos Vyriausybės patvirtintos minimaliosios mėnesinės algos dydžio. Kompensacija padidinama:
a) labai mažoms ir mažoms įmonėms, kaip jos apibrėžtos Lietuvos Respublikos smulkiojo ir vidutinio verslo plėtros įstatyme, – 20 procentinių punktų;
b) vidutinėms įmonėms, kaip jos apibrėžtos Lietuvos Respublikos smulkiojo ir vidutinio verslo plėtros įstatyme, – 10 procentinių punktų ir papildomai 10 procentinių punktų, jeigu pagal pameistrystės darbo sutartį įdarbinami šio įstatymo 25 straipsnyje nurodyti asmenys;
c) juridiniams asmenims, neatitinkantiems labai mažos, mažos arba vidutinės įmonės apibrėžties, nustatytos Lietuvos Respublikos smulkiojo ir vidutinio verslo plėtros įstatyme, – 10 procentinių punktų, jeigu pagal pameistrystės darbo sutartį įdarbinami šio įstatymo 25 straipsnyje nurodyti asmenys;
2) paskirto profesijos meistro (meistrų), atsakingo (atsakingų) už pameistrio darbinės veiklos ir praktinio mokymo organizavimą ir koordinavimą, darbo užmokesčio už valandas, kurias jis (jie) dalyvavo mokant šio straipsnio 1 dalyje nurodytą (nurodytus) asmenį (asmenis) ir (ar) jį (juos) mokė, išlaidos, kurių dydis apskaičiuojamas pagal profesijos meistro (meistrų) faktiškai dirbtą laiką, kurį jis (jie) dalyvavo mokant šį (šiuos) asmenį (asmenis) ir (ar) jį (juos) mokė, už vieną valandą mokant Lietuvos Respublikos Vyriausybės patvirtintą minimalųjį valandinį atlygį, ir nuo šio atlygio apskaičiuota draudėjo privalomojo valstybinio socialinio draudimo įmokų dalis, ne didesnė kaip 20 procentų profesijos meistrui (meistrams) apskaičiuoto darbo užmokesčio.
2^1. Šio straipsnio 2 dalyje nurodytiems darbdaviams, kurie vykdė profesinį mokymą pameistrystės forma iki Lietuvos Respublikos Vyriausybės paskelbtos ekstremaliosios situacijos ir (ar) karantino paskelbimo dienos, Lietuvos Respublikos Vyriausybės paskelbtos ekstremaliosios situacijos ir (ar) karantino metu, kai darbdavys asmenims, įdarbintiems pagal pameistrystės darbo sutartį, paskelbia prastovą Lietuvos Respublikos darbo kodekso 47 straipsnio 1 dalies 2 punkte nustatytu atveju, subsidijos darbo užmokesčiui šio straipsnio 2 dalyje nurodyta tvarka mokėjimas sustabdomas ir nuo prastovos paskelbimo dienos pradedama mokėti subsidija darbo užmokesčiui šio įstatymo 41 straipsnio 3 dalyje nurodyta tvarka.
3. Pameistrystės darbo sutarties sudarymo tvarką ir ypatumus nustato Lietuvos Respublikos darbo kodeksas ir Lietuvos Respublikos profesinio mokymo įstatymas bei jo įgyvendinamieji teisės aktai.

### f0757513e282
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 38 str. 1 d. siunčia į 39^3 str., o 39^3 str. 1 d. ( užimtumo įstatymas) siunčia atgal į 38 str.
Reference: „39^3 straipsnyje“ at 38 str. 1 d.
The other provision (39^3 str. 1 d.): Bedarbiai ir užimti asmenys, siekiantys įgyti aukštą pridėtinę vertę kuriančių kvalifikacijų ir kompetencijų, dalyvauja profesinio mokymo priemonėse šio įstatymo 37 straipsnyje nustatyta tvarka, įdarbinimo pagal pameistrystės darbo sutartį priemonėse šio įstatymo 38 straipsnyje nustatyta tvarka ir neformaliojo suaugusiųjų švietimo priemonėse šio įstatymo 39^2 straipsnyje nustatyta tvarka.
Adopted / register number of the citing law: Lietuvos Respublikos užimtumo įstatymas

---

## Lietuvos Respublikos bankų įstatymas
Citing article, whole:
2 straipsnis. Pagrindinės šio Įstatymo sąvokos
1. Bankas – Lietuvos Respublikoje įsteigta kredito įstaiga, kuri turi licenciją verstis ir verčiasi indėlių ar kitų grąžintinų lėšų priėmimu iš neprofesionaliųjų rinkos dalyvių ir jų skolinimu ir prisiima su tuo susijusią riziką bei atsakomybę. Šiame Įstatyme sąvoka „bankas“ apima ir sąvoką „specializuotas bankas“.
2. Banko licencija (toliau – licencija) – šio Įstatymo nustatyta tvarka išduotas leidimas teikti licencines finansines paslaugas.
3. Europos bankininkystės institucija – 2010 m. lapkričio 24 d. Europos Parlamento ir Tarybos reglamentu (ES) Nr. 1093/2010, kuriuo įsteigiama Europos priežiūros institucija (Europos bankininkystės institucija), iš dalies keičiamas Sprendimas Nr. 716/2009/EB ir panaikinamas Komisijos sprendimas 2009/78/EB (su visais pakeitimais), įsteigta institucija.
4. Europos sisteminės rizikos valdyba – 2010 m. lapkričio 24 d. Europos Parlamento ir Tarybos reglamentu (ES) Nr. 1092/2010 dėl Europos Sąjungos finansų sistemos makrolygio rizikos ribojimo priežiūros ir Europos sisteminės rizikos valdybos įsteigimo įsteigta institucija.
5. Neteko galios nuo 2015-05-01
6. Finansinės paslaugos – paslaugos, nurodytos Lietuvos Respublikos finansų įstaigų įstatymo 3 straipsnio 1 dalyje.
7. Juridinio asmens vadovai – juridinio asmens organų, išskyrus dalyvių susirinkimą, nariai.
8. Kartu veikiantys asmenys – du ar daugiau asmenų, kurie remdamiesi savo aiškiai sudarytu ar numanomu žodiniu ar rašytiniu susitarimu įgyvendina ar siekia įgyvendinti savo teises, turimas pagal banko kvalifikuotąją įstatinio kapitalo ir (arba) balsavimo teisių dalį.
9. Licencinės finansinės paslaugos – tai:
1) indėlių ar kitų grąžintinų lėšų priėmimas iš neprofesionaliųjų rinkos dalyvių;
2) Mokėjimų įstatymo 5 straipsnyje nustatytos mokėjimo paslaugos;
3) elektroninių pinigų leidimas;
4) kitos finansinės paslaugos, kurių teikimu galima verstis tik turint pagal kitus Lietuvos Respublikos įstatymus išduotą licenciją.
9^1. Mažmeninių ir draudimo principu pagrįstų investicinių produktų paketas – kaip tai apibrėžta Reglamente (ES) Nr. 1286/2014.
9^3. Periodinė bauda – piniginė poveikio priemonė, skiriama fiziniam ar juridiniam asmeniui už šio Įstatymo, 2013 m. birželio 26 d. Europos Parlamento ir Tarybos reglamento (ES) Nr. 575/2013 dėl riziką ribojančių reikalavimų kredito įstaigoms, kuriuo iš dalies keičiamas Reglamentas (ES) Nr. 648/2012, su visais pakeitimais, jų įgyvendinamųjų teisės aktų, kitų susijusių Europos Sąjungos teisės aktų, nustatančių riziką ribojančius reikalavimus kredito įstaigoms, nuostatų pažeidimus ir (arba) priežiūros institucijos pagal tas nuostatas duotų privalomų nurodymų nevykdymą, kurią taikant pakartotinai per tam tikrus laikotarpius siekiama nutraukti tuos pažeidimus ir (arba) tų nurodymų nevykdymą ir priversti fizinį arba juridinį asmenį vėl laikytis tų nuostatų ir (arba) nurodymų, kuriuos jis buvo pažeidęs ir (arba) kurių nevykdė.
10. Neteko galios nuo 2015-05-01
10. Specializuotas bankas – Lietuvos Respublikoje įsteigta kredito įstaiga, kuri turi licenciją verstis ir verčiasi indėlių ar kitų grąžintinų lėšų priėmimu iš neprofesionaliųjų rinkos dalyvių ir jų skolinimu ir prisiima su tuo susijusią riziką bei atsakomybę ir kuri turi teisę teikti tik šio Įstatymo 4 straipsnio 5 dalyje nurodytas kitas finansines paslaugas.
11. Užsienio bankas – užsienio valstybėje įsteigta kredito įstaiga, kuri turi užsienio valstybės priežiūros institucijos išduotą leidimą ar licenciją verstis ir verčiasi indėlių ar kitų grąžintinų lėšų priėmimu iš neprofesionaliųjų rinkos dalyvių ir jų skolinimu.
11^1. Vyresnioji vadovybė – už kasdienį banko valdymą atsakingi fiziniai asmenys, kurie banke atlieka vykdomąsias funkcijas, yra tiesiogiai atskaitingi valdymo organui, bet patys nėra jo nariai.
12. Kitos šiame Įstatyme vartojamos sąvokos suprantamos taip, kaip apibrėžiamos arba vartojamos 2012 m. liepos 4 d. Europos Parlamento ir Tarybos reglamente (ES) Nr. 648/2012 dėl ne biržos išvestinių finansinių priemonių, pagrindinių sandorio šalių ir sandorių duomenų saugyklų su visais pakeitimais, Reglamente (ES) Nr. 575/2013, Reglamente (ES) Nr. 2022/2554, Lietuvos Respublikos finansinės apskaitos įstatyme, Lietuvos Respublikos finansinio tvarumo įstatyme, Lietuvos Respublikos finansinių priemonių rinkų įstatyme, Finansų įstaigų įstatyme, Lietuvos Respublikos įmonių, priklausančių finansų konglomeratui, papildomos priežiūros įstatyme, Lietuvos Respublikos pinigų plovimo ir teroristų finansavimo prevencijos įstatyme, Lietuvos Respublikos vertybinių popierių įstatyme.
13. Siekiant užtikrinti, kad šiame Įstatyme, Reglamente (ES) Nr. 575/2013, jų įgyvendinamuosiuose teisės aktuose, kituose susijusiuose Europos Sąjungos teisės aktuose, nustatančiuose riziką ribojančius reikalavimus kredito įstaigoms, nustatyti reikalavimai būtų taikomi arba priežiūros įgaliojimais būtų naudojamasi konsoliduotai arba iš dalies konsoliduotai, sąvokos „bankas“, „įstaiga“, „patronuojančioji įstaiga valstybėje narėje“, „Europos Sąjungos patronuojančioji įstaiga“ ir „patronuojančioji įmonė“ mutatis mutandis apima:
1) finansų kontroliuojančiąsias bendroves ir mišrios veiklos finansų kontroliuojančiąsias įmones, kurios įrašytos į Finansų kontroliuojančiųjų bendrovių ir mišrios veiklos finansų kontroliuojančiųjų įmonių viešąjį sąrašą, nurodytą Įmonių, priklausančių finansų konglomeratui, papildomos priežiūros įstatymo 12^1 straipsnio 1 dalyje;
2) subjektus, paskirtus atsakingus už finansinei grupei taikomų riziką ribojančių reikalavimų konsoliduoto laikymosi užtikrinimą ir turinčius visas būtinas priemones ir įgaliojimus, kad reikalavimų būtų laikomasi, nurodytus Įmonių, priklausančių finansų konglomeratui, papildomos priežiūros įstatymo 12^1 straipsnio 1 dalyje, kontroliuojamus Europos Sąjungos patronuojančiosios finansų kontroliuojančiosios bendrovės, Europos Sąjungos patronuojančiosios mišrios veiklos finansų kontroliuojančiosios įmonės, patronuojančiosios finansų kontroliuojančiosios bendrovės Europos Sąjungos valstybėje narėje arba patronuojančiosios mišrios veiklos finansų kontroliuojančiosios įmonės Europos Sąjungos valstybėje narėje, tais atvejais, kai atitinkamam šiame punkte nurodytam patronuojančiajam subjektui netaikomas įrašymo į Finansų kontroliuojančiųjų bendrovių ir mišrios veiklos finansų kontroliuojančiųjų įmonių viešąjį sąrašą, nurodytą Įmonių, priklausančių finansų konglomeratui, papildomos priežiūros įstatymo 12^1 straipsnio 1 dalyje, reikalavimas, atsižvelgiant į Įmonių, priklausančių finansų konglomeratui, papildomos priežiūros įstatymo 12^1 straipsnio 8 dalyje nurodytas sąlygas;
3) finansų kontroliuojančiąsias bendroves, mišrios veiklos finansų kontroliuojančiąsias įmones arba kredito įstaigas, paskirtas pagal Įmonių, priklausančių finansų konglomeratui, papildomos priežiūros įstatymo 12^1 straipsnio 13 dalies 4 punktą.

### fa6d8496fab0
Tool says: two units in force carry the same number.
Details: level: part; number(s) printed twice: ['10']
Adopted / register number of the citing law: Lietuvos Respublikos bankų įstatymas

---

## Lietuvos Respublikos rinkliavų įstatymas
Citing article, whole:
18 straipsnis. Įstatymo įsigaliojimas
1. Šis įstatymas įsigalioja nuo 2001 m. sausio 1 d., išskyrus 17 straipsnį.
2. Įsigaliojus šiam įstatymui, netenka galios:
1) Lietuvos Respublikos žyminio mokesčio įstatymas (Žin., 1994, Nr.51-950, Nr.89-1712; 1995, Nr.47-1135; 1996, Nr.18-462, Nr.46-1112, Nr.116-2691; 1997, Nr.33-810, Nr.97-2443; 1998, Nr.98-2714);
>>> 2) Lietuvos Respublikos vietinių rinkliavų įstatymas (Žin., 1996, Nr.57-1339; 1997, Nr.58-1329; 1998, Nr.38-998).

### f09a75f77bc1
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2001-01-01: Lietuvos Respublikos vietinių rinkliavų įstatymas
Register: the cited law is not in force since 2001-01-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos vietinių rinkliavų įstatymas; būsena – negalioja; priimtas 1996-06-06; įsigaliojo 1996-06-19; nebegalioja nuo 2001-01-01 (https://e-tar.lt/portal/lt/legalAct/TAR.8A9D7D4A1BC8). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos rinkliavų įstatymas

---

## Lietuvos Respublikos šalpos pensijų įstatymas
Citing article, whole:
20 straipsnis. Pensijos priemokų skyrimas ir mokėjimas
1. Pensijos priemoką be atskiro asmens prašymo skiria ir moka Valstybinio socialinio draudimo fondo valdybos prie Socialinės apsaugos ir darbo ministerijos įgaliota Valstybinio socialinio draudimo fondo administravimo įstaiga, mokanti asmeniui socialinio draudimo pensiją (toliau – įgaliota įstaiga).
>>> 2. Asmenų, kurie gauna užsienio valstybės pensiją, Europos Sąjungos institucijų mokamą pensiją, teisė gauti pensijos priemoką nustatoma ir pensijos priemoka skiriama, mokama asmeniui pateikus duomenis apie gaunamos užsienio valstybės pensijos, Europos Sąjungos institucijų mokamos pensijos dydį, jeigu įgaliota įstaiga neturi šių duomenų, išskyrus šio straipsnio [[3 dalyje]] nustatytą atvejį. Gavusi duomenis apie asmens gaunamos užsienio valstybės pensijos, Europos Sąjungos institucijų mokamos pensijos dydį, įgaliota įstaiga turinčiam teisę gauti pensijos priemoką asmeniui paskiria pensijos priemoką nuo teisės gauti pensijos priemoką atsiradimo dienos, bet ne daugiau kaip už 12 mėnesių nuo duomenų apie užsienio valstybės pensijos, Europos Sąjungos institucijų mokamos pensijos dydį gavimo įgaliotoje įstaigoje dienos, išmoka pensijos priemokos nepriemoką ir tokio dydžio pensijos priemoką moka iki naujų duomenų gavimo dienos, bet ne ilgiau kaip 12 mėnesių. Įgaliota įstaiga, gavusi naujus duomenis apie užsienio valstybės, Europos Sąjungos institucijų mokamos pensijos dydį, iš naujo nustato šio asmens teisę gauti pensijos priemoką ir naujo dydžio pensijos priemoką pradeda mokėti arba pensijos priemokos mokėjimą nutraukia nuo kito mėnesio pirmos dienos po to, kai nurodyti duomenys buvo gauti, arba nuo ankstesnio mėnesio pirmos dienos, jeigu pensijos priemoka už tą mėnesį dar neišmokėta, bet ne daugiau kaip už 12 mėnesių nuo duomenų apie užsienio valstybės, Europos Sąjungos institucijų mokamos pensijos dydį gavimo įgaliotoje įstaigoje dienos.
3. Jeigu asmuo, kuris gauna užsienio valstybės pensiją, patvirtina, kad negali šio straipsnio 2 dalyje nustatyta tvarka pateikti duomenų apie gaunamos užsienio valstybės pensijos dydį ir įgaliota įstaiga šių duomenų negali gauti iš kompetentingų užsienio valstybių institucijų, o iš Užsienio reikalų ministerijos gauta informacija, kad užsienio valstybę ištiko humanitarinė krizė ir duomenų apie užsienio valstybės pensijos dydį negalima gauti diplomatiniais kanalais, pensijos priemoka šiam asmeniui skiriama ir mokama nereikalaujant duomenų apie užsienio valstybės pensijos dydį ir laikant, kad jo gaunamos užsienio valstybės pensijos dydis yra 0 eurų. Įgaliota įstaiga, iš šio asmens, kompetentingų užsienio valstybių institucijų ir (ar) Užsienio reikalų ministerijos gavusi duomenis apie asmens gaunamos užsienio valstybės pensijos dydį, iš naujo nustato šio asmens teisę gauti pensijos priemoką ir naujo dydžio pensijos priemoką pradeda mokėti arba pensijos priemokos mokėjimą nutraukia nuo kito mėnesio, einančio po mėnesio, kurį nurodyta informacija ir (ar) duomenys buvo gauti, pirmos dienos.
4. Pensijos priemoka mokama už einamąjį mėnesį, atsižvelgiant į už tą mėnesį, jeigu pensija mokama už einamąjį mėnesį, arba už praėjusį mėnesį, jeigu pensija mokama už praėjusį mėnesį, priskaičiuotų pensijų sumą ir einamąjį mėnesį galiojantį MVPD.
5. Jeigu mokant pensijos priemoką paaiškėja, kad už tą laikotarpį, už kurį ši priemoka išmokėta, jos gavėjas turėjo teisę gauti (gavo) kitas pensijas arba didesnę socialinio draudimo senatvės, negalios, netekto darbingumo arba invalidumo pensiją, įgaliota įstaiga iš naujo nustato šio asmens teisę gauti pensijos priemoką ir naujo dydžio pensijos priemoką pradeda mokėti arba pensijos priemokos mokėjimą nutraukia nuo kito mėnesio, einančio po mėnesio, kurį paaiškėjo, kad pensijos priemokos gavėjas turėjo teisę gauti (gavo) kitas pensijas arba didesnę socialinio draudimo senatvės, negalios, netekto darbingumo arba invalidumo pensiją, pirmos dienos. Šiuo atveju susidariusi pensijos priemokos permoka nenustatoma ir neišskaičiuojama, išskyrus atvejį, kai pensijos priemoka permokama dėl pensijos priemokos gavėjo kaltės, o permokėta pensijos priemokos suma išskaičiuojama Valstybinio socialinio draudimo įstatymo 21 straipsnyje nustatyta tvarka.
6. Pensijos priemokoms taip pat taikomos šio įstatymo 15 straipsnio 12, 13, 21, 24 ir 26 dalių nuostatos. Šiame įstatyme nenustatytais pensijos priemokų skyrimo ir mokėjimo atvejais taikoma Socialinio draudimo pensijų įstatyme ir socialinės apsaugos ir darbo ministro tvirtinamuose socialinio draudimo pensijų skyrimo ir mokėjimo nuostatuose nustatyta socialinio draudimo pensijų skyrimo ir mokėjimo tvarka.
VII SKYRIUS
BAIGIAMOSIOS NUOSTATOS

### 94fce32f643e
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 20 str. 2 d. siunčia į 20 str. 3 d., o 20 str. 3 d. ( šalpos pensijų įstatymas) siunčia atgal į 20 str. 2 d.
Reference: „3 dalyje“ at 20 str. 2 d.
The other provision (20 str. 3 d.): Jeigu asmuo, kuris gauna užsienio valstybės pensiją, patvirtina, kad negali šio straipsnio 2 dalyje nustatyta tvarka pateikti duomenų apie gaunamos užsienio valstybės pensijos dydį ir įgaliota įstaiga šių duomenų negali gauti iš kompetentingų užsienio valstybių institucijų, o iš Užsienio reikalų ministerijos gauta informacija, kad užsienio valstybę ištiko humanitarinė krizė ir duomenų apie užsienio valstybės pensijos dydį negalima gauti diplomatiniais kanalais, pensijos priemoka šiam asmeniui sk
Adopted / register number of the citing law: Lietuvos Respublikos šalpos pensijų įstatymas

---

## Lietuvos Respublikos įstatymas dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos dešimties metų sukaktį
Citing article, whole:
8 straipsnis. Nusikaltimai, už kuriuos nuteistiems asmenims amnestija netaikoma
>>> ¶1 Amnestija netaikoma asmenims, nuteistiems už: genocidą pagal Įstatymą „Dėl atsakomybės už Lietuvos gyventojų genocidą“ (nuteistiems iki Baudžiamojo kodekso 71 straipsnio įsigaliojimo), itin pavojingus valstybinius nusikaltimus (Baudžiamojo kodekso 62–71 straipsniai); banditizmą (Baudžiamojo kodekso 75 straipsnis); masines riaušes (Baudžiamojo kodekso 78 straipsnis); neteisėto užsieniečių gabenimo per Lietuvos Respublikos valstybės sieną arba neteisėtai valstybės sieną perėjusių užsieniečių slėpimo ar gabenimo Lietuvos Respublikoje organizavimą (Baudžiamojo kodekso 82^1 straipsnio 3 dalis); susisiekimo kelių ir transporto priemonių sugadinimą (Baudžiamojo kodekso 85 straipsnio 2 ir 3 dalys); tyčinį nužudymą (Baudžiamojo kodekso 104 straipsnis); tyčinį nužudymą sunkinančiomis aplinkybėmis (Baudžiamojo kodekso 105 straipsnis); išžaginimą (Baudžiamojo kodekso 118 straipsnio 2 ir 4 dalys); įkaitų paėmimą (Baudžiamojo kodekso 131^1 straipsnio 2 dalis); prekybą žmonėmis (Baudžiamojo kodekso 131^3 straipsnis); kėsinimąsi į policininko ar policijos rėmėjo gyvybę (Baudžiamojo kodekso 203^1 straipsnis); nusikalstamą susivienijimą (Baudžiamojo kodekso 227^1 straipsnio 2 dalis); teroro aktą (Baudžiamojo kodekso [[227^3 straipsnis]]); neteisėtą stipriai veikiančių ar nuodingųjų medžiagų gaminimą arba realizavimą (Baudžiamojo kodekso 232 straipsnio 2 dalis); neteisėtą psichotropinių ar narkotinių medžiagų gaminimą, įsigijimą, laikymą, gabenimą, siuntimą, pardavimą ar kitokį platinimą (Baudžiamojo kodekso 232^1 straipsnio 4 ir 5 dalys); psichotropinių ar narkotinių medžiagų grobimą (Baudžiamojo kodekso 232^2 straipsnio 2 ir 3 dalys); lenkimą vartoti psichotropines ar narkotines medžiagas (Baudžiamojo kodekso 232^5 straipsnio 2 ir 3 dalys); radioaktyviųjų medžiagų grobimą (Baudžiamojo kodekso 234^2 straipsnis); nusikalstamų grupių ginklavimą (Baudžiamojo kodekso 234^4 straipsnis); orlaivio nuvarymą (Baudžiamojo kodekso 249^2 straipsnis); plėšimą (Baudžiamojo kodekso 272 straipsnio 2 ir 3 dalys); turto prievartavimą (Baudžiamojo kodekso 273 straipsnio 3 dalis); kyšio priėmimą (Baudžiamojo kodekso 282 straipsnio 3 dalis); kontrabandą (Baudžiamojo kodekso 312 straipsnio 3 dalis); karo nusikaltimus (Baudžiamojo kodekso 333–339 straipsniai).

### f15ed13af49c
Tool says: the reference is older than the law that has this title today.
Details: „227^3 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas 227^3
Reference: „227^3 straipsnis“ at 8 str. 1 d.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos dešimties metų sukaktį

---

## Lietuvos Respublikos advokatūros įstatymo įsigaliojimo ir įgyvendinimo įstatymas
Citing article, whole:
1 straipsnis. Lietuvos Respublikos advokatūros įstatymo įsigaliojimas
1. Lietuvos Respublikos advokatūros įstatymas (toliau – Advokatūros įstatymas) įsigalioja nuo paskelbimo „Valstybės žiniose“ dienos, išskyrus šiame Įstatyme numatytas išimtis.
>>> 2. Advokatūros įstatymo [[7 straipsnio 1 punkto]] ir [[35 straipsnio 1 dalies 1 punkto]] nuostatos dėl galimybės Europos Sąjungos valstybės narės piliečiui tapti advokatu ar advokato padėjėju, taip pat Advokatūros įstatymo dvyliktasis ir tryliktasis skirsniai įsigalioja nuo Lietuvos Respublikos įstojimo į Europos Sąjungą dienos.
>>> 3. Advokatūros įstatymo [[20 straipsnis]] įsigalioja nuo 2005 m. sausio 1 d. Iki Advokatūros įstatymo [[20 straipsnio]] įsigaliojimo verstis advokato praktika turi teisę advokatai, apsidraudę profesinę civilinę atsakomybę ne mažiau kaip penkiasdešimt tūkstančių litų.
>>> 4. Advokatūros įstatymo [[25 straipsnio 5 dalis]] įsigalioja nuo 2004 m. liepos 1 d.

### e2a8525eb4e1
Tool says: the reference is older than the law that has this title today.
Details: „35 straipsnio 1 dalies 1 punkto“ → Lietuvos Respublikos advokatūros įstatymas advokatūros įstatymo
Reference: „35 straipsnio 1 dalies 1 punkto“ at 1 str. 2 d.
Register: the law that has this title today is in force since 2004-04-06.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos advokatūros įstatymas; būsena – galioja; priimtas 2004-03-18; įsigaliojo 2004-04-06; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.9F4371AB03A3). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos advokatūros įstatymo įsigaliojimo ir įgyvendinimo įstatymas

### 391ab89be7db
Tool says: the reference is older than the law that has this title today.
Details: „7 straipsnio 1 punkto“ → Lietuvos Respublikos advokatūros įstatymas advokatūros įstatymo
Reference: „7 straipsnio 1 punkto“ at 1 str. 2 d.
Register: the law that has this title today is in force since 2004-04-06.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos advokatūros įstatymas; būsena – galioja; priimtas 2004-03-18; įsigaliojo 2004-04-06; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.9F4371AB03A3). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos advokatūros įstatymo įsigaliojimo ir įgyvendinimo įstatymas

### 443844d51440
Tool says: the reference is older than the law that has this title today.
Details: „20 straipsnio“ → Lietuvos Respublikos advokatūros įstatymas advokatūros įstatymo
Reference: „20 straipsnio“ at 1 str. 3 d.
Register: the law that has this title today is in force since 2004-04-06.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos advokatūros įstatymas; būsena – galioja; priimtas 2004-03-18; įsigaliojo 2004-04-06; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.9F4371AB03A3). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos advokatūros įstatymo įsigaliojimo ir įgyvendinimo įstatymas

### 5f83a8a84562
Tool says: the reference is older than the law that has this title today.
Details: „20 straipsnis“ → Lietuvos Respublikos advokatūros įstatymas advokatūros įstatymo
Reference: „20 straipsnis“ at 1 str. 3 d.
Register: the law that has this title today is in force since 2004-04-06.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos advokatūros įstatymas; būsena – galioja; priimtas 2004-03-18; įsigaliojo 2004-04-06; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.9F4371AB03A3). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos advokatūros įstatymo įsigaliojimo ir įgyvendinimo įstatymas

### 34d401e6a9ca
Tool says: the reference is older than the law that has this title today.
Details: „25 straipsnio 5 dalis“ → Lietuvos Respublikos advokatūros įstatymas advokatūros įstatymo
Reference: „25 straipsnio 5 dalis“ at 1 str. 4 d.
Register: the law that has this title today is in force since 2004-04-06.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos advokatūros įstatymas; būsena – galioja; priimtas 2004-03-18; įsigaliojo 2004-04-06; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.9F4371AB03A3). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos advokatūros įstatymo įsigaliojimo ir įgyvendinimo įstatymas

---

## Lietuvos Respublikos aplinkos oro apsaugos įstatymas
Citing article, whole:
24 straipsnis. Teisės aktų pripažinimas netekusiais galios
Pripažįstami netekusiais galios:
>>> 1) Atmosferos oro apsaugos įstatymas (Žin., 1981, Nr. 17-216);
2) Aukščiausiosios Tarybos Prezidiumo 1984 m. lapkričio 28 d. įsako Nr. X-4418 „Dėl pakeitimų ir papildymų kai kuriuose Lietuvos TSR įstatymų aktuose“ (Žin., 1984, Nr. 34-391) 8 punktas;
3) Lietuvos Respublikos teritorijoje galiojančių įstatymų, priimtų iki 1990 m. kovo 11 d., galiojimo laikino pratęsimo įstatymo (Žin., 1997, Nr. 118-3046; 1998, Nr. 59-1657) 1 straipsnio 9 punktas.
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
RESPUBLIKOS PREZIDENTAS VALDAS ADAMKUS
Lietuvos Respublikos
aplinkos oro apsaugos įstatymo
priedas
ĮGYVENDINAMI EUROPOS SĄJUNGOS TEISĖS AKTAI
1. 2008 m. gegužės 21 d. Europos Parlamento ir Tarybos direktyva 2008/50/EB dėl aplinkos oro kokybės ir švaresnio oro Europoje (OL 2008 L 152, p. 1).
2. 2016 m. gruodžio 14 d. Europos Parlamento ir Tarybos direktyva (ES) 2016/2284 dėl tam tikrų valstybėse narėse į atmosferą išmetamų teršalų kiekio mažinimo, kuria iš dalies keičiama Direktyva 2003/35/EB ir panaikinama Direktyva 2001/81/EB (OL 2016 L 344, p. 1).
Papildyta priedu:
Pakeitimai:
1.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos aplinkos oro apsaugos įstatymo 13 straipsnio pakeitimo įstatymas
2.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos aplinkos oro apsaugos įstatymo 2, 4, 5, 7, 9, 10, 11, 18, 19, 21 ir 22 straipsnių pakeitimo ir papildymo įstatymas
3.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos aplinkos oro apsaugos įstatymo 4 ir 7 straipsnių pakeitimo įstatymas
4.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos aplinkos oro apsaugos įstatymo Nr. VIII-1392 2 ir 20 straipsnių pakeitimo įstatymas
5.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos aplinkos oro apsaugos įstatymo Nr. VIII-1392 1 ir 2 straipsnių pakeitimo ir Įstatymo papildymo priedu įstatymas
6.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos aplinkos oro apsaugos įstatymo Nr. VIII-1392 2, 3, 4, 10 straipsnių ir priedo pakeitimo įstatymas
7.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos aplinkos oro apsaugos įstatymo Nr. VIII-1392 2 straipsnio pakeitimo ir 12 straipsnio pripažinimo netekusiu galios įstatymas
8.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos aplinkos oro apsaugos įstatymo Nr. VIII-1392 10 straipsnio pakeitimo įstatymas
9.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos aplinkos oro apsaugos įstatymo Nr. VIII-1392 2, 4, 5, 7, 9, 10, 13 ir 17 straipsnių pakeitimo ir Įstatymo papildymo 5-1 straipsniu įstatymas

### 43ec65daeae9
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 1999-11-19: Lietuvos Respublikos atmosferos oro apsaugos įstatymas
Register: the cited law is not in force since 1999-11-19.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos atmosferos oro apsaugos įstatymas; būsena – negalioja; priimtas 1981-06-19; įsigaliojo None; nebegalioja nuo 1999-11-19 (https://e-tar.lt/portal/lt/legalAct/TAR.12075AF907AF). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos aplinkos oro apsaugos įstatymas

---

## Lietuvos Respublikos alternatyviųjų kolektyvinio investavimo subjektų valdytojų įstatymas
Citing article, whole:
36 straipsnis. Disponavimo į biržos prekybos sąrašus neįtrauktų kontroliuojamų bendrovių ar emitentų turtu apribojimai
1. Įgijus bendrovės kontrolę pagal šio įstatymo 35 straipsnio 1 dalį, 24 mėnesius nuo bendrovės kontrolės įgijimo fakto valdymo įmonei yra draudžiama:
>>> 1) palankesnėmis sąlygomis paskirstyti bendrovės turtą, mažinti kapitalą, išpirkti akcijas ir (arba) įsigyti bendrovės savas akcijas, taip pat skatinti panašią veiklą ar nurodyti imtis šių veiksmų, kaip nurodyta šio straipsnio [[3 dalyje]];
2) balsuoti už turto paskirstymą, kapitalo mažinimą, akcijų išpirkimą ir (arba) bendrovės savų akcijų įsigijimą, kaip nurodyta šio straipsnio 3 dalyje, jeigu valdymo įmonė turi teisę kolektyvinio investavimo subjekto vardu balsuoti bendrovės organuose;
3) tiesiogiai ar netiesiogiai veikti siekiant paskirstyti bendrovės turtą ar mažinti bendrovės kapitalą, ar išpirkti akcijas ir (arba) įsigyti bendrovės savas akcijas, kaip nurodyta šio straipsnio 3 dalyje. Valdymo įmonė turi bet kuriomis aplinkybėmis dėti visas įmanomas pastangas, siekdama užkirsti kelią tokiems veiksmams.
2. Šio straipsnio nuostatos dėl kapitalo mažinimo nesiejamos su kapitalo mažinimu, kurio tikslas – padengti susidariusius nuostolius arba įtraukti lėšas į nepaskirstytą rezervą su sąlyga, kad tai atlikus rezervo suma neviršys 10 procentų sumažinto kapitalo sumos.
3. Šio straipsnio 1 dalyje nustatyti reikalavimai taikomi:
1) kai turtas paskirstomas akcininkams (įskaitant dividendų, su akcijomis susietų palūkanų mokėjimus, bet jais neapsiribojant), kai nuosavas kapitalas, remiantis bendrovės metinių finansinių ataskaitų rinkiniu, paskutinę paskutinių finansinių metų dieną yra arba paskirsčius šį turtą tampa mažesnis už pasirašytojo kapitalo ir rezervų, kurie negali būti paskirstyti vadovaujantis Akcinių bendrovių įstatymu ir bendrovės įstatais, sumą, tuo atveju, jeigu į balanse nurodytą turtą neapmokėta pasirašytojo kapitalo dalis neįtraukiama, šią dalį atitinkančia suma sumažinamas pasirašytojo kapitalo dydis;
2) kai turtas paskirstomas akcininkams (įskaitant dividendų, su akcijomis susietų palūkanų mokėjimus, bet jais neapsiribojant), jeigu paskirstoma suma viršytų paskutinių finansinių metų pabaigoje esantį pelną, pridėjus bet kokį perkeltą pelną ir iš rezervo pervestas tam tikslui naudotinas sumas ir atėmus bet kokius perkeltus nuostolius bei į rezervą įrašytas sumas, kaip nustatyta pagal teisės aktus ar bendrovės įstatus;
3) jeigu leidžiama įsigyti savų akcijų, – savų akcijų įsigijimui, įskaitant bendrovės anksčiau įsigytas ir turimas savas akcijas, taip pat asmens, veikiančio savo vardu, tačiau bendrovės naudai, įsigytas akcijas, dėl kurių nuosavo kapitalo vertė sumažėtų iki sumos, nesiekiančios šios dalies 1 punkte nurodytos sumos.
4. Šio straipsnio 3 dalies 3 punkte nustatytu atveju taikomi Akcinių bendrovių įstatyme nustatyti savų akcijų įsigijimui taikomi reikalavimai.
5. Priežiūros institucija turi teisę priimti teisės aktus, kuriuose išsamiai apibrėžiamos šiame straipsnyje nustatytos valdymo įmonių ir kitų asmenų pareigos, jų turinys ir vykdymo tvarka.
ANTRASIS SKIRSNIS
Į BIRŽOS PREKYBOS SĄRAŠUS NEĮTRAUKTŲ BENDROVIŲ
KAPITALO ĮGIJIMAS

### 3fcfa678d8d2
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 36 str. 1 d. 1 p. siunčia į 36 str. 3 d., o 36 str. 3 d. ( alternatyviųjų kolektyvinio investavimo subjektų ) siunčia atgal į 36 str. 1 d.
Reference: „3 dalyje“ at 36 str. 1 d. 1 p.
The other provision (36 str. 3 d.): Šio straipsnio 1 dalyje nustatyti reikalavimai taikomi:
Adopted / register number of the citing law: Lietuvos Respublikos alternatyviųjų kolektyvinio investavimo subjektų valdytojų įstatymas

---

## Lietuvos Respublikos akcinių bendrovių įstatymas
Citing article, whole:
34 straipsnis. Valdybos kompetencija
1. Valdyba svarsto ir tvirtina:
1) neteko galios nuo 2017-11-29;
2) vadovybės ataskaitą;
3) Neteko galios nuo 2024-07-01
4) bendrovės valdymo struktūrą ir darbuotojų pareigybes;
5) pareigybes, į kurias darbuotojai priimami konkurso tvarka;
6) bendrovės filialų ir atstovybių nuostatus;
7) dalyvavimo ir balsavimo visuotiniame akcininkų susirinkime elektroninių ryšių priemonėmis tvarkos aprašą.
2. Valdyba renka ir atšaukia bendrovės vadovą, nustato jo atlygį, kitas darbo sutarties sąlygas, tvirtina pareiginius nuostatus, skatina jį ir skiria nuobaudas.
2^1. Akcinės bendrovės, kurios akcijomis leista prekiauti reguliuojamoje rinkoje, valdyba, nustatydama bendrovės vadovo atlygį, vadovaujasi atlygio politika, kaip nustatyta šio Įstatymo 37^3 straipsnyje.
3. Valdyba nustato informaciją, kuri laikoma bendrovės komercine (gamybine) paslaptimi ir konfidencialia informacija. Komercine (gamybine) paslaptimi ir konfidencialia informacija negali būti laikoma informacija, kuri pagal šį ir kitus įstatymus turi būti vieša.
3^1. Valdybai patvirtinus vadovybės ataskaitą, visuotinis akcininkų susirinkimas turi teisę priimti sprendimą pritarti informacijai apie atlygį. Visuotinio akcininkų susirinkimo pritarimas nepanaikina valdybos atsakomybės už priimtą sprendimą. Jeigu visuotinis akcininkų susirinkimas priima sprendimą nepritarti informacijai apie atlygį, valdyba, tvirtindama kitų metų informaciją apie atlygį, joje nurodo, kaip buvo atsižvelgta į visuotinio akcininkų susirinkimo nepritarimo argumentus.
4. Valdyba priima:
1) sprendimus bendrovei tapti kitų juridinių asmenų steigėja, dalyve;
2) sprendimus steigti bendrovės filialus ir atstovybes;
3) sprendimus dėl ilgalaikio turto, kurio balansinė vertė didesnė kaip 1/20 bendrovės įstatinio kapitalo, investavimo, perleidimo, nuomos (skaičiuojama atskirai kiekvienai sandorio rūšiai), jeigu įstatuose nenurodyta kitokia vertė;
4) sprendimus dėl ilgalaikio turto, kurio balansinė vertė didesnė kaip 1/20 bendrovės įstatinio kapitalo, įkeitimo ir hipotekos (skaičiuojama bendra sandorių suma), jeigu įstatuose nenurodyta kitokia vertė;
5) sprendimus dėl kitų asmenų prievolių, kurių suma didesnė kaip 1/20 bendrovės įstatinio kapitalo, įvykdymo laidavimo ar garantavimo, jeigu įstatuose nenurodyta kitokia suma;
6) sprendimus įsigyti ilgalaikio turto už kainą, didesnę kaip 1/20 bendrovės įstatinio kapitalo, jeigu įstatuose nenurodyta kitokia kaina;
7) neteko galios nuo 2014-06-17;
8) kitus šiame Įstatyme, bendrovės įstatuose ar visuotinio akcininkų susirinkimo sprendimuose valdybos kompetencijai priskirtus sprendimus.
5. Įstatuose gali būti numatyta, kad valdyba, prieš priimdama šio straipsnio 4 dalies 3, 4, 5 ir 6 punktuose nurodytus sprendimus, turi gauti visuotinio akcininkų susirinkimo ar stebėtojų tarybos pritarimą. Visuotinio akcininkų susirinkimo ar stebėtojų tarybos pritarimas nepanaikina valdybos atsakomybės už priimtus sprendimus.
6. Valdyba, prieš priimdama sprendimą investuoti lėšas ar kitą turtą į kitą juridinį asmenį, turi apie tai pranešti kreditoriams, su kuriais bendrovė yra neatsiskaičiusi per nustatytą terminą, jeigu bendra įsiskolinimo suma šiems kreditoriams yra didesnė kaip 1/20 bendrovės įstatinio kapitalo.
7. Valdyba analizuoja ir vertina bendrovės vadovo pateiktą medžiagą apie:
1) neteko galios nuo 2017-11-29;
2) bendrovės veiklos organizavimą;
3) bendrovės finansinę būklę;
4) ūkinės veiklos rezultatus.
8. Bendrovės, kurioje sudaroma stebėtojų taryba, valdyba analizuoja, vertina bendrovės vadovo pateiktą veiklos strategijos projektą ir informaciją apie bendrovės veiklos strategijos įgyvendinimą ir juos kartu su atsiliepimais ir pasiūlymais dėl jų teikia stebėtojų tarybai, o bendrovės, kurioje nesudaroma stebėtojų taryba, valdyba atlieka šio Įstatymo 32 straipsnio 1 dalies 1 punkte nustatytą funkciją.
9. Valdyba analizuoja, vertina bendrovės metinių finansinių ataskaitų rinkinį, pelno (nuostolių) paskirstymo projektą ir kartu su atsiliepimais ir pasiūlymais dėl jų bei vadovybės ataskaita teikia stebėtojų tarybai ir visuotiniam akcininkų susirinkimui.
9^1. Valdyba analizuoja, vertina Akcijų suteikimo taisyklių projektą, kurį kartu su atsiliepimais ir pasiūlymais dėl jo teikia stebėtojų tarybai ir visuotiniam akcininkų susirinkimui.
9^2. Valdyba analizuoja ir vertina akcinių bendrovių, kurių akcijomis leista prekiauti reguliuojamoje rinkoje, atlygio politikos projektą ir jį kartu su atsiliepimais ir pasiūlymais dėl jo teikia stebėtojų tarybai ir visuotiniam akcininkų susirinkimui.
10. Valdyba analizuoja, vertina sprendimo dėl dividendų už trumpesnį negu finansiniai metai laikotarpį skyrimo projektą ir jam priimti parengtą tarpinių finansinių ataskaitų rinkinį, o kai sprendimą priima visuotinis akcininkų susirinkimas, juos kartu su atsiliepimais ir pasiūlymais dėl jų teikia stebėtojų tarybai ir visuotiniam akcininkų susirinkimui.
11. Bendrovės, kurioje stebėtojų taryba nesudaroma, įstatuose gali būti nustatyta, kad valdyba atlieka visas šias priežiūros funkcijas:
>>> 1) priima sprendimus dėl sandorių su susijusiomis šalimis, kaip nustatyta šio Įstatymo [[37^2 straipsnyje]];
2) tvirtina sandorių su susijusiomis šalimis, kurie sudaromi įprastinėmis rinkos sąlygomis verčiantis įprasta ūkine veikla, kaip nustatyta šio Įstatymo 37^2 straipsnio 11 dalyje, vertinimo tvarkos ir sąlygų aprašą;
3) prižiūri bendrovės vadovo veiklą, pateikia visuotiniam akcininkų susirinkimui atsiliepimus ir pasiūlymus dėl bendrovės vadovo veiklos;
4) svarsto, ar bendrovės vadovas tinka eiti pareigas, jeigu bendrovė dirba nuostolingai;
5) teikia siūlymus bendrovės vadovui atšaukti jo sprendimus, kurie prieštarauja įstatymams ir kitiems teisės aktams, bendrovės įstatams, visuotinio akcininkų susirinkimo ar valdybos sprendimams;
6) sprendžia kitus bendrovės įstatuose, taip pat visuotinio akcininkų susirinkimo sprendimuose valdybos kompetencijai priskirtus bendrovės ir bendrovės vadovo veiklos priežiūros klausimus.
12. Neteko galios 2020-01-01.
13. Valdyba atsako už visuotinių akcininkų susirinkimų sušaukimą ir rengimą laiku.
14. Valdyba privalo pateikti stebėtojų tarybai jos prašomus su bendrovės veikla susijusius dokumentus, duomenis ir kitą informaciją.
15. Valdybos nariai privalo saugoti bendrovės komercines (gamybines) paslaptis, konfidencialią informaciją, kurias sužinojo būdami valdybos nariais.
16. Valdybos darbo tvarką nustato jos priimtas valdybos darbo reglamentas.

### bfb147102cf1
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 34 str. 11 d. 1 p. siunčia į 37^2 str., o 37^2 str. 11 d. ( akcinių bendrovių įstatymas) siunčia atgal į 34 str. 11 d.
Reference: „37^2 straipsnyje“ at 34 str. 11 d. 1 p.
The other provision (37^2 str. 11 d.): Sandoriai dėl turto investavimo, įsigijimo, perleidimo, nuomos, įkeitimo ir hipotekos, prievolių įvykdymo laidavimo ar garantavimo, kai sandorio arba bendra tokių sandorių suma per finansinius metus viršija 1/10 akcinės bendrovės, kurios akcijomis leista prekiauti reguliuojamoje rinkoje, vėliausiai parengtame balanse nurodytos turto vertės, su susijusia šalimi sudaromi įprastinėmis rinkos sąlygomis verčiantis įprasta ūkine veikla ir periodiškai vertinami dėl atitikties šioms sąlygoms, vadovaujan
Adopted / register number of the citing law: Lietuvos Respublikos akcinių bendrovių įstatymas

---

## Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo įgyvendinimo įstatymas
Citing article, whole:
9 straipsnis. Civilinės krašto apsaugos tarnybos sąlygų taikymas
1. Krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo 71-77 straipsniuose nustatytos civilinės krašto apsaugos tarnybos sąlygos taikomos Vyriausybei patvirtinus 75 straipsnyje numatytus atlyginimų priedus, bet ne vėliau kaip nuo 1998 m. spalio 31 d.
>>> 2. Krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo [[76 straipsnyje]] numatytas civilių aprūpinimas uniformomis įgyvendinamas Vyriausybei patvirtinus aprūpinimo uniformomis sąlygas bei tvarką, bet ne vėliau kaip nuo 1999 m. sausio 1 d.

Cited law (Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymas): there is no heading „76 straipsnis“ in the law today.
Straipsnio „76 straipsnis“ antraštės puslapyje NĖRA. Gretimi rasti straipsniai: - (iš viso antraščių: 84).

### ebebc6cb733f
Tool says: the cited place of another law has been repealed.
Details: „76 straipsnyje“ → Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymas 76
Reference: „76 straipsnyje“ at 9 str. 2 d.
COMPLETE list of the article numbers printed on the official page of the cited law (84), read to the end; 76 is not among them: 1, 2, 3, 4, 5, 5^1, 6, 7, 8, 9, 10, 10^1, 10^2, 11, 12, 13, 14, 15, 16, 17, 18, 18^1, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 32^1, 32^2, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 46^1, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 61^1, 61^2, 62, 63, 63^1, 64, 65, 65^1, 66, 67, 68, 69, 70, 78, 78^1, 79
The official page marks 76 as repealed from 2019-01-01.
Adopted / register number of the citing law: Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo įgyvendinimo įstatymas

---

## Lietuvos Respublikos privalomojo turto ir verslo vertinimo įstatymas
Citing article, whole:
13 straipsnis. Įstatymo pripažinimas netekusiu galios
>>> ¶1 Įsigaliojus šiam įstatymui, netenka galios Turto ir verslo vertinimo pagrindų įstatymas Nr. VIII-1202 su visais pakeitimais ir papildymais.

### faac3a584c3b
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2026-05-01: Lietuvos Respublikos turto ir verslo vertinimo pagrindų įstatymas
Register: the cited law is not in force since 2026-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos turto ir verslo vertinimo pagrindų įstatymas; būsena – negalioja; priimtas 1999-05-25; įsigaliojo 1999-07-01; nebegalioja nuo 2026-05-01 (https://e-tar.lt/portal/lt/legalAct/TAR.278D4FD8E838). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos privalomojo turto ir verslo vertinimo įstatymas

---

## Lietuvos Respublikos įstatymas dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos dešimties metų sukaktį
Citing article, whole:
7 straipsnis. Nusikaltimai, už kuriuos nuteistiems asmenims ribojamas amnestijos taikymas
>>> ¶1 Šio Įstatymo 1 straipsnio 1 dalies 2 punkte, 4 straipsnio 1 dalyje ir 5 straipsnyje nustatytais atvejais ir sąlygomis amnestija netaikoma asmenims, nuteistiems laisvės atėmimu už šiuos nusikaltimus: piktnaudžiavimą oficialiais įgaliojimais (Baudžiamojo kodekso 74^2 straipsnis); neteisėtą užsieniečių gabenimą per Lietuvos Respublikos valstybės sieną arba neteisėtai valstybės sieną perėjusių užsieniečių gabenimą Lietuvos Respublikos teritorijoje (Baudžiamojo kodekso 82^1 straipsnio 2 dalis); susisiekimo kelių ir transporto priemonių sugadinimą (Baudžiamojo kodekso 85 straipsnio 1 dalis); tyčinį sunkų kūno sužalojimą, užkrėtimą liga ar kitokį susargdinimą (Baudžiamojo kodekso 111 straipsnis); išžaginimą (Baudžiamojo kodekso 118 straipsnio 1 ir 3 dalys); tvirkinamuosius veiksmus (Baudžiamojo kodekso 121 straipsnis); įkaitų paėmimą (Baudžiamojo kodekso 131^1 straipsnio 1 dalis); chuliganizmą (Baudžiamojo kodekso 225 straipsnio 3 dalis); nusikalstamą susivienijimą (Baudžiamojo kodekso [[227^1 straipsnio 1 dalis]]); neteisėtą psichotropinių ar narkotinių medžiagų gaminimą, įsigijimą, laikymą, gabenimą, siuntimą, pardavimą ar kitokį platinimą (Baudžiamojo kodekso 232^1 straipsnio 3 dalis); psichotropinių ar narkotinių medžiagų grobimą (Baudžiamojo kodekso 232^2 straipsnio 1 dalis); lindynių psichotropinėms ar narkotinėms medžiagoms vartoti organizavimą ar laikymą (Baudžiamojo kodekso 232^4 straipsnis); lenkimą vartoti psichotropines ar narkotines medžiagas (Baudžiamojo kodekso 232^5 straipsnio 1 dalis); šaunamojo ginklo, šaudmenų, sprogmenų ar sprogstamųjų medžiagų grobimą (Baudžiamojo kodekso 234^1 straipsnis); vagystę (Baudžiamojo kodekso 271 straipsnio 4 dalis); plėšimą (Baudžiamojo kodekso 272 straipsnio 1 dalis); turto prievartavimą (Baudžiamojo kodekso 273 straipsnio 1 ir 2 dalys); sukčiavimą (Baudžiamojo kodekso 274 straipsnio 3 dalis); turto pasisavinimą arba iššvaistymą (Baudžiamojo kodekso 275 straipsnio 3 dalis); turto sunaikinimą ar sužalojimą tyčia (Baudžiamojo kodekso 278 straipsnio 2 dalis); kyšio priėmimą (Baudžiamojo kodekso 282 straipsnio 1 ir 2 dalys); kontrabandą (Baudžiamojo kodekso 312 straipsnio 2 dalis).

### fbefd55f41f8
Tool says: the reference is older than the law that has this title today.
Details: „227^1 straipsnio 1 dalis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas 227^1
Reference: „227^1 straipsnio 1 dalis“ at 7 str. 1 d.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos dešimties metų sukaktį

---

## Lietuvos Respublikos politinių organizacijų įstatymas
Citing article, long: the part in question whole, the rest shortened:
38 straipsnis. Įstatymo įsigaliojimas ir taikymas
1. 2026 m. balandžio 1 d. netenka galios šio įstatymo 8 straipsnio 9 dalis.
2. 2026 m. balandžio 1 d. netenka galios šio įstatymo 8 straipsnio 10 dalis.
3. 2026 m. balandžio 1 d. šis įstatymas papildomas 8^1 straipsniu:
„8^1 straipsnis. Politinių organizacijų narių registras
1. Politinių organizacijų narių registras – tai Politinių organizacijų narių registro informacinėje sistemoje tvarkomas duomenų apie politinių organizacijų narius rinkiny […]
2. Politinių organizacijų narių registro informacinės sistemos objektas – politinių organizacijų nariai. Šioje informacinėje sistemoje tvarkomi šie politinės organizacijo […]
3. Politinių organizacijų narių registro informacinės sistemos paskirtis – registruoti šio straipsnio 2 dalyje nurodytus objektus, rinkti, kaupti, apdoroti, sisteminti, s […]
4. Politinių organizacijų narių registro informacinės sistemos, jos duomenų ir šioje informacinėje sistemoje tvarkomų asmens duomenų valdytoja yra Teisingumo ministerija.
5. Politinių organizacijų narių registro informacinės sistemos tvarkytojas ir registro duomenų tvarkytojas paskiriami teisingumo ministro įsakymu, kuriuo tvirtinami Politinių organizacijų narių registro informacinės sistemos nuostatai.
6. Politinių organizacijų narių įregistravimo Politinių organizacijų narių registro informacinėje sistemoje ir išregistravimo iš jos tvarka nustatoma šios informacinės si […]
7. Asmuo tampa politinės organizacijos nariu nuo jo duomenų įregistravimo Politinių organizacijų narių registro informacinėje sistemoje dienos. Asmens narystė politinėje  […]
8. Politinei organizacijai įstatuose nustatyta tvarka priėmus sprendimą priimti asmenį į politinę organizaciją arba gavus politinės organizacijos nario prašymą nutraukti  […]
9. Politinės organizacijos narys narystę politinėje organizacijoje gali nutraukti politinės organizacijos įstatuose nustatyta tvarka arba pateikdamas prašymą Politinių or […]
10. Politinių organizacijų narių registro duomenų tvarkytojas gali atsisakyti įregistruoti Politinių organizacijų narių registro informacinės sistemos objektą tik šiais a […]
1) politinės organizacijos vadovas arba jo įgaliotas asmuo pateikė prašymą įregistruoti šios informacinės sistemos objektą arba pakeisti šio objekto duomenis neturėdamas  […]
2) pateiktas netinkamos formos prašymas;
3) pateiktame prašyme nurodyti ne visi šio straipsnio 2 dalyje nurodyti duomenys arba jie yra netikslūs ar klaidingi;
4) pateikti asmens duomenys įtraukti į kitos politinės organizacijos narių sąrašą;
5) asmuo neatitinka šio įstatymo 5 straipsnyje nustatytų reikalavimų;
6) asmuo pripažintas neveiksniu politinės veiklos srityje arba apribotas jo veiksnumas dalyvauti politinėje veikloje;
7) inicijuojamas politinės organizacijos likvidavimas arba politinė organizacija turi reorganizuojamos ar likviduojamos organizacijos teisinį statusą.
11. Atsisakymas įregistruoti Politinių organizacijų narių registro informacinės sistemos objektą, keisti jo duomenis ar išregistruoti šį objektą gali būti skundžiamas tei […]
12. Politinių organizacijų narių registro informacinėje sistemoje tvarkomi duomenys turi prima facie galią ir tvarkomi bei saugomi vadovaujantis šiuo įstatymu, Politinių  […]
13. Politinių organizacijų narių registro informacinės sistemos objektai įregistruojami Politinių organizacijų narių registro informacinėje sistemoje ir išregistruojami i […]
14. Politinių organizacijų narių registro informacinėje sistemoje tvarkomi duomenys, informacija, šiai informacinei sistemai pateikti dokumentai ir (ar) jų kopijos teikia […]
15. Žurnalistai Lietuvos Respublikos visuomenės informavimo įstatymo nustatytomis sąlygomis iš Politinių organizacijų narių registro informacinės sistemos turi teisę gaut […]
4. 2026 m. balandžio 1 d. įsigalioja tokia šio įstatymo 9 straipsnio 5 dalies redakcija:
„5. Jeigu politinėje organizacijoje ilgiau kaip 6 mėnesius yra mažiau narių, negu jai įsteigti būtinas steigėjų skaičius, ir šios politinės organizacijos suvažiavimas (su […]
>>> 5. Šio įstatymo 21 straipsnio 1 dalyje nustatytus kriterijus atitinkanti politinė partija, kuri iki šio įstatymo įsigaliojimo dienos, vadovaujantis Lietuvos Respublikos politinių partijų įstatymu, buvo parlamentinė partija, įregistruota po 2020 metų Lietuvos Respublikos Seimo rinkimų, ir turėjo teisę gauti valstybės biudžeto asignavimus, teisę į šiuos asignavimus turi iki pirmų po šio įstatymo įsigaliojimo dienos vyksiančių eilinių Seimo rinkimų rezultatų oficialaus paskelbimo dienos, bet ne ilgiau kaip iki 2025 m. sausio 1 d., jeigu ji neįgyja teisės gauti valstybės biudžeto asignavimų pagal šį įstatymą. Valstybės biudžeto asignavimai perskaičiuojami po kiekvienų rinkimų ir jų dydis lygus mažiausiems politinei partijai, turinčiai frakciją Seime, praėjusiais kalendoriniais metais skirtiems valstybės biudžeto asignavimams, padaugintiems iš politinės partijos, kuri įsteigta po 2020 metų Seimo rinkimų, ir mažiausiai finansuojamos politinės partijos, turinčios frakciją Seime, frakcijų narių skaičiaus santykio. Valstybės biudžeto asignavimų mokėjimas nutraukiamas, jeigu juos gaunanti politinė partija tais pačiais kalendoriniais metais, kuriais jai buvo skirti valstybės biudžeto asignavimai, yra reorganizuojama susijungimo su kita politine partija, kuriai valstybės biudžeto asignavimai yra skiriami šio įstatymo 21 straipsnio 1–5 dalyse nustatyta tvarka, būdu.
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
Respublikos Prezidentas Gitanas Nausėda
Pakeitimai:
1.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos politinių organizacijų įstatymo Nr. XIV-1415 38 straipsnio pakeitimo įstatymas
2.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos politinių organizacijų įstatymo Nr. XIV-1415 2, 4, 5, 6, 7, 8, 9, 10, 21, 23, 24, 26, 33, 35 ir 38 straipsnių pakeitimo įstatymas

### 14c06bfcdf7f
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2022-09-17: Lietuvos Respublikos politinių partijų įstatymas
Register: the cited law is not in force since 2022-09-17.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos politinių partijų įstatymas; būsena – negalioja; priimtas 1990-09-25; įsigaliojo 1990-09-29; nebegalioja nuo 2022-09-17 (https://e-tar.lt/portal/lt/legalAct/TAR.8624542DCE85). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos politinių organizacijų įstatymas
