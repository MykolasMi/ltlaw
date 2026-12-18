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

## Lietuvos Respublikos centrinių kredito unijų įstatymas
Citing article, whole:
54 straipsnis. Poveikio priemonės
1. Priežiūros institucija taiko šias poveikio priemones:
1) viešai paskelbia apie šio įstatymo ir kitų teisės aktų, kurių laikymosi priežiūra priskirta priežiūros institucijos kompetencijai, pažeidimą ir jį padariusį asmenį;
2) įspėja dėl šio įstatymo ir kitų teisės aktų, kurių laikymosi priežiūra priskirta priežiūros institucijos kompetencijai, pažeidimo ir nurodo per nustatytą terminą nutraukti teisės akto pažeidimą ir nekartoti veiksmų, dėl kurių nustatomas teisės akto pažeidimas;
3) skiria šio įstatymo nustatytas baudas;
>>> 3^1) skiria šio įstatymo nustatytas periodines baudas. Periodinių baudų taikymas neriboja priežiūros institucijos teisės už tą patį pažeidimą ir (arba) privalomų nurodymų nevykdymą skirti kitas poveikio priemones, nurodytas šio straipsnio [[1 dalyje]].
4) laikinai nušalina centrinės kredito unijos stebėtojų tarybos narį (narius), valdybos narį (narius), centrinės kredito unijos administracijos vadovą (vadovus), vieną ar daugiau asmenų, priklausančių centrinės kredito unijos vyresniajai vadovybei, nuo pareigų arba nušalina centrinės kredito unijos stebėtojų tarybos narį (narius), valdybos narį (narius), centrinės kredito unijos administracijos vadovą (vadovus), vieną ar daugiau asmenų, priklausančių centrinės kredito unijos vyresniajai vadovybei, nuo pareigų ir reikalauja, kad jie būtų atšaukti iš pareigų ir (ar) su jais būtų nutraukta sutartis arba būtų panaikinti jų įgaliojimai;
5) sustabdo licencijos teikti vieną ar kelias finansines paslaugas galiojimą;
6) laikinai ar visam laikui uždraudžia vieno ar kelių centrinės kredito unijos filialų ar kitų padalinių veiklą. Priežiūros institucijai priėmus sprendimą laikinai uždrausti filialo ar kito padalinio veiklą, filialas ar kitas padalinys neturi teisės teikti finansinių paslaugų, o priėmus sprendimą visam laikui uždrausti filialo ar kito padalinio veiklą, centrinė kredito unija, be to, privalo nedelsdama priimti sprendimą nutraukti tokio filialo ar kito padalinio veiklą;
7) laikinai, kol yra pagrindas, sustabdo (apriboja) centrinės kredito unijos nario balsavimo teisę;
8) laikinai apriboja teisę disponuoti lėšomis, esančiomis sąskaitose Lietuvos banke ir kitose kredito, mokėjimo ir elektroninių pinigų įstaigose, ir kitu turtu;
9) atšaukia išduotą licenciją ar laikinai sustabdo jos galiojimą tol, kol egzistuoja pagrindas licenciją sustabdyti; išnykus licencijos sustabdymo pagrindui, priežiūros institucija nedelsdama, bet ne vėliau kaip per 5 darbo dienas nuo tada, kai įsitikino, kad pagrindas išnyko, atnaujina licencijos galiojimą;
10) paskiria centrinės kredito unijos laikinąjį administratorių;
11) paskelbia centrinės kredito unijos veiklos apribojimą (moratoriumą).
1^1. Poveikio priemonės turi būti veiksmingos, proporcingos ir atgrasančios
1^2. Kai centrinei kredito unijai taikomos šio straipsnio 1 dalyje nurodytos poveikio priemonės, priežiūros institucija turi teisę už šio įstatymo, Reglamento (ES) Nr. 575/2013, jų įgyvendinamųjų teisės aktų, kitų susijusių Europos Sąjungos teisės aktų, nustatančių riziką ribojančius reikalavimus kredito įstaigoms, nuostatų pažeidimą ir (arba) priežiūros institucijos pagal tas nuostatas duotų privalomų nurodymų nevykdymą taikyti poveikio priemones centrinės kredito unijos valdymo organo nariams, vyresniajai vadovybei, darbuotojams, atsakingiems už veiksmingą centrinės kredito unijos vidaus kontrolės funkcijų – rizikos valdymo, atitikties užtikrinimo ir vidaus audito – kasdienio vykdymo valdymą ir centrinės kredito unijos finansinių išteklių valdymą, finansų planavimą ir finansinę atskaitomybę (angl. key function holders), kitiems darbuotojams, kurių profesinė veikla turi reikšmingą poveikį centrinės kredito unijos rizikos pobūdžiui, priežiūros institucijos įgyvendinamųjų teisės aktų nustatyta tvarka ir kitiems fiziniams asmenims, jeigu jie yra atsakingi už šioje dalyje nurodytų pažeidimų padarymą ir (arba) privalomų nurodymų nevykdymą.
2. Priežiūros institucija finansų kontroliuojančiosioms bendrovėms, mišrios veiklos finansų kontroliuojančiosioms įmonėms už šio įstatymo nustatytų finansinės grupės jungtinės (konsoliduotos) priežiūros reikalavimų ir kitų finansinių grupių jungtinę (konsoliduotą) priežiūrą reglamentuojančių teisės aktų nuostatų pažeidimą ir (arba) priežiūros institucijos pagal tas nuostatas duotų privalomų nurodymų nevykdymą turi teisę taikyti šio straipsnio 1 dalies 1–4 punktuose nurodytas poveikio priemones. Kai finansų kontroliuojančiosioms bendrovėms, mišrios veiklos finansų kontroliuojančiosioms įmonėms taikomos šioje dalyje nurodytos poveikio priemonės, priežiūros institucija turi teisę už šioje dalyje nurodytus pažeidimus ir (arba) privalomų nurodymų nevykdymą taikyti poveikio priemones finansų kontroliuojančiosios bendrovės, mišrios veiklos finansų kontroliuojančiosios įmonės valdymo organo nariams, vyresniajai vadovybei, darbuotojams, atsakingiems už veiksmingą finansų kontroliuojančiosios bendrovės, mišrios veiklos finansų kontroliuojančiosios įmonės vidaus kontrolės funkcijų – rizikos valdymo, atitikties užtikrinimo ir vidaus audito – kasdienio vykdymo valdymą ir finansų kontroliuojančiosios bendrovės, mišrios veiklos finansų kontroliuojančiosios įmonės finansinių išteklių valdymą, finansų planavimą ir finansinę atskaitomybę (angl. key function holders), kitiems darbuotojams, kurių profesinė veikla turi reikšmingą poveikį finansų kontroliuojančiosios bendrovės, mišrios veiklos finansų kontroliuojančiosios įmonės rizikos pobūdžiui, priežiūros institucijos įgyvendinamųjų teisės aktų nustatyta tvarka ir kitiems fiziniams asmenims, jeigu jie yra atsakingi už šioje dalyje nurodytų pažeidimų padarymą ir (arba) privalomų nurodymų nevykdymą.

Cited place: in the same article, shown above.

### d5a1a9689100
Tool says: the provision refers to itself.
Details: 54 str. 1 d. 3^1 p. nurodo pats save: „1 dalyje“ veda į 54 str. 1 d. (į dalį, kurioje pats yra)
Reference: „1 dalyje“ at 54 str. 1 d. 3^1 p.
Adopted / register number of the citing law: Lietuvos Respublikos centrinių kredito unijų įstatymas

---

## Lietuvos Respublikos elektroninės atpažinties ir elektroninių operacijų patikimumo užtikrinimo paslaugų įstatymas
Citing article, whole:
21 straipsnis. Lietuvos Respublikos elektroninio parašo įstatymo Nr. VIII-1822 pripažinimas netekusiu galios
>>> Įsigaliojus šiam įstatymui, pripažinti netekusiu galios Lietuvos Respublikos elektroninio parašo įstatymą Nr. VIII-1822 su visais pakeitimais ir papildymais.
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
Respublikos Prezidentė Dalia Grybauskaitė
Lietuvos Respublikos
elektroninės atpažinties ir
elektroninių operacijų patikimumo
užtikrinimo paslaugų įstatymo
priedas
ĮGYVENDINAMI EUROPOS SĄJUNGOS TEISĖS AKTAI
1. 2014 m. liepos 23 d. Europos Parlamento ir Tarybos reglamentas (ES) Nr. 910/2014 dėl elektroninės atpažinties ir elektroninių operacijų patikimumo užtikrinimo paslaugų vidaus rinkoje, kuriuo panaikinama Direktyva 1999/93/EB.
2. 2015 m. rugsėjo 8 d. Europos Komisijos įgyvendinimo reglamentas (ES) 2015/1501 dėl sąveikumo sistemos pagal Europos Parlamento ir Tarybos reglamento (ES) Nr. 910/2014 dėl elektroninės atpažinties ir elektroninių operacijų patikimumo užtikrinimo paslaugų vidaus rinkoje 12 straipsnio 8 dalį.
3. 2015 m. rugsėjo 8 d. Europos Komisijos įgyvendinimo reglamentas (ES) 2015/1502, kuriuo pagal Europos Parlamento ir Tarybos reglamento (ES) Nr. 910/2014 dėl elektroninės atpažinties ir elektroninių operacijų patikimumo užtikrinimo paslaugų vidaus rinkoje 8 straipsnio 3 dalį nustatomos minimalios techninės specifikacijos ir procedūros dėl elektroninės atpažinties priemonių saugumo užtikrinimo lygių.
_____________________
Priedo pakeitimai:
Pakeitimai:
1.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos elektroninės atpažinties ir elektroninių operacijų patikimumo užtikrinimo paslaugų įstatymo Nr. XIII-1120 18 straipsnio pakeitimo įstatymas
2.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos elektroninės atpažinties ir elektroninių operacijų patikimumo užtikrinimo paslaugų įstatymo Nr. XIII-1120 1, 2, 3, 12, 13, 16, 17, 18 straipsnių ir priedo pakeitimo ir Įstatymo papildymo 4-1, 4-2 straipsniais, V-1, V-2 skyriais įstatymas
3.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos elektroninės atpažinties ir elektroninių operacijų patikimumo užtikrinimo paslaugų įstatymo Nr. XIII-1120 4 straipsnio pakeitimo įstatymas

### efd1aa7af0d7
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2018-05-09: Lietuvos Respublikos elektroninio parašo įstatymas
Register: the cited law is not in force since 2018-05-09.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos elektroninio parašo įstatymas; būsena – negalioja; priimtas 2000-07-11; įsigaliojo 2000-07-26; nebegalioja nuo 2018-05-09 (https://e-tar.lt/portal/lt/legalAct/TAR.382345294FBF). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos elektroninės atpažinties ir elektroninių operacijų patikimumo užtikrinimo paslaugų įstatymas

---

## Dėl Lietuvos Respublikos valstybinio arbitražo priimtų sprendimų apskundimo ir persvarstymo tvarkos
Citing article, whole:
2 straipsnis
>>> ¶1 Valstybinio arbitražo sprendimai, priimti po 1994 m. balandžio 22 d., gali būti persvarstomi teisminės priežiūros tvarka padavus protestą Lietuvos Respublikos civilinio proceso kodekso [[352 straipsnyje]] nurodytiems pareigūnams.

### aa8e7684f9ee
Tool says: the reference is older than the law that has this title today.
Details: „352 straipsnyje“ → Lietuvos Respublikos civilinio proceso kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo įstatymas. Civilinio civilinio proceso kodekso
Reference: „352 straipsnyje“ at 2 str. 1 d.
Register: the law that has this title today is in force since 2003-01-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos civilinio proceso kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo įstatymas. Civilinio proceso kodeksas; būsena – galioja; priimtas 2002-02-28; įsigaliojo 2002-04-06; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2E7C18F61454). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Dėl Lietuvos Respublikos valstybinio arbitražo priimtų sprendimų apskundimo ir persvarstymo tvarkos

---

## Lietuvos Respublikos pridėtinės vertės mokesčio įstatymas
Citing article, whole:
126 straipsnis. Įstatymo įsigaliojimas
1. Šis Įstatymas įsigalioja nuo 2002 m. liepos 1 d., išskyrus 19 straipsnio 3 dalies 2, 3, 4, 5, 6 ir 7 punktus, 130 straipsnį ir XII skyriaus ketvirtąjį skirsnį.
2. Šio Įstatymo 19 straipsnio 3 dalies 2 punktas įsigalioja nuo 2003 m. sausio 1 d. Iki 2002 m. gruodžio 31 d. knygų, laikraščių ir žurnalų, išskyrus erotinio ir smurtinio pobūdžio leidinius, kuriuos tokiais pripažino teisės aktų įgaliota institucija, spausdinimas, leidyba ir platinimas, taip pat laikraštinis popierius PVM neapmokestinami.
3. Šio Įstatymo 19 straipsnio 3 dalies 3 punktas įsigalioja nuo 2004 m. gegužės 1 d. Iki 2004 m. balandžio 30 d. vaistai bei Lietuvos Respublikos Vyriausybės patvirtintame sąraše nurodytos medicinos prekės PVM neapmokestinamos, tačiau Lietuvos Respublikos Vyriausybė turi teisę patvirtinti vaistų ir medicinos prekių, kurios apmokestinamos taikant lengvatinį 5 procentų PVM tarifą nuo šio Įstatymo įsigaliojimo dienos, sąrašą.
>>> 4. Šio Įstatymo [[19 straipsnio 3 dalies 4, 6 ir 7 punktai]] įsigalioja nuo 2003 m. sausio 1 d.
>>> 5. Šio Įstatymo [[19 straipsnio 3 dalies 5 punktas]], kuriame nustatytas lengvatinis 5 procentų PVM tarifas ekologiškai švariems maisto produktams (reikalavimus ekologiškai švariems maisto produktams nustato Lietuvos Respublikos Vyriausybė), įsigalioja nuo 2006 m. sausio 1 d.
6. Šio Įstatymo XII skyriaus ketvirtasis skirsnis įsigalioja nuo 2004 m. sausio 1 d.
7. Už 2002 m. birželio mėnesio mokestinį laikotarpį PVM deklaracijos teikiamos ir PVM į biudžetą mokamas šiame Įstatyme nustatyta tvarka bei terminais.
8. PVM už žemės ūkio produkciją, kurios tiekimas buvo įformintas nustatytais dokumentais iki šio Įstatymo įsigaliojimo, sumokamas į biudžetą per 10 dienų po to, kai pirkėjai už ją sumoka. PVM, kurio sumokėjimo terminas įsigaliojus šiam Įstatymui dar nebuvo suėjęs, už iki šio Įstatymo įsigaliojimo suteiktas paslaugas bei patiektą energiją, apmokamas Lietuvos Respublikos valstybės ar savivaldybių biudžetų, Privatizavimo fondo ir Kelių fondo lėšomis (Kelių priežiūros ir plėtros programos), taip pat lengvatinių kreditų, skiriamų iš Bendrojo ir savivaldybių gyvenamiesiems namams ir butams statyti arba pirkti fondų, lėšomis, sumokamas į biudžetą laikantis šio Įstatymo 90 straipsnio 6 dalies nuostatų.

Cited law (Lietuvos Respublikos pridėtinės vertės mokesčio įstatymas), 19 straipsnis today:
19 straipsnis. PVM tarifai
1. Prekių tiekimo bei įsigijimo iš kitos valstybės narės ir paslaugų teikimo atvejais, nenurodytais šio straipsnio 3, 4 ir 5 dalyse bei šio Įstatymo IV ir V skyriuose, taikomas standartinis PVM tarifas.
2. Importuojamoms prekėms, nenurodytoms šio straipsnio 3 ir 4 dalyse, šio straipsnio 5 dalies 2 ir 3 punktuose ir šio Įstatymo V skyriuje, taikomas standartinis PVM tarifas.
3. Lengvatinis 12 procentų PVM tarifas taikomas:
1) turizmo veiklą reglamentuojančių teisės aktų nustatyta tvarka teikiamoms apgyvendinimo paslaugoms;
2) keleivių vežimo Lietuvos Respublikos susisiekimo ministerijos ar jos įgaliotos institucijos arba savivaldybių nustatytais reguliaraus susisiekimo maršrutais paslaugoms, taip pat šiame punkte nurodytų keleivių bagažo vežimo paslaugoms;
3) visų rūšių meno ir kultūros įstaigų, meno ir kultūros renginių lankymui, kai netaikomos šio Įstatymo 23 straipsnio nuostatos.
4. Lengvatinis 5 procentų PVM tarifas taikomas:
1) vaistams, medicinos pagalbos priemonėms ir specialiosios medicininės paskirties maisto produktams, kai šių prekių įsigijimo išlaidos visiškai ar iš dalies kompensuojamos Lietuvos Respublikos sveikatos draudimo įstatymo nustatyta tvarka, taip pat nekompensuojamiesiems receptiniams vaistams, išskyrus šio straipsnio 5 dalyje nustatytus atvejus;
2) asmenų su negalia techninės pagalbos priemonėms ir jų remontui;
3) spausdintiems ir (arba) elektroniniams laikraščiams, žurnalams ir kitiems periodiniams leidiniams (net jei jie skelbiami elektroniniais ryšiais), įskaitant viešosios informacijos skleidėjų redakcijų periodiškai atnaujinamus elektroninius informacinius dokumentus ir (arba) jų rinkinius, kurių turinys iš esmės būtų sudaromas analogiškai kaip spausdintų periodinių leidinių turinys (neatsižvelgiant į tai, ar yra leidžiamos šių elektroninių dokumentų ir (arba) jų rinkinių spausdintinės versijos, ar ne). Šio punkto nuostatos netaikomos techninėms, bibliografinėms ir panašaus pobūdžio duomenų bazėms, erotinio ir (ar) smurtinio pobūdžio arba profesinės etikos nesilaikantiems leidiniams, kuriuos tokiais pripažino teisės aktų įgaliota institucija, ir leidiniams, kuriuose mokama reklama sudaro daugiau kaip 4/5 viso leidinio arba kurių visą ar didžiąją dalį sudaro muzikos ar vaizdo turinys.
4) spausdintoms ir elektroninėms knygoms bei spausdintiems ir elektroniniams neperiodiniams informaciniams leidiniams (įskaitant vadovėlius, pratybų sąsiuvinius, enciklopedijas, žodynus, žinynus, informacines brošiūras, nuotraukų ir reprodukcijų albumus, vaikiškas knygeles su paveikslėliais, piešimo ir spalvinimo knygeles, spausdintas ar rankraštines natas, žemėlapius, schemas ir brėžinius, tačiau išskyrus kalendorius, užrašų knygeles ir kitus panašaus pobūdžio spaudinius). Šio punkto nuostatos netaikomos leidiniams, kuriuose reklama sudaro daugiau kaip 4/5 viso leidinio arba kurių visą ar didžiąją dalį sudaro muzikos ar vaizdo turinys.
5. 0 procentų PVM tarifas taikomas:
1) šio Įstatymo VI skyriuje nurodytais prekių tiekimo ir paslaugų teikimo bei prekių įsigijimo iš kitos valstybės narės atvejais;
2) iki 2022 m. gruodžio 31 d. tiekiamoms vakcinoms nuo COVID-19 ligos (koronaviruso infekcijos);
3) iki 2022 m. gruodžio 31 d. tiekiamoms in vitro diagnostikos medicinos priemonėms, skirtoms COVID-19 ligos (koronaviruso infekcijos) diagnostikai.
IV SKYRIUS
ATVEJAI, KAI PREKIŲ TIEKIMAS, PASLAUGŲ TEIKIMAS IR PREKIŲ ĮSIGIJIMAS IŠ KITOS VALSTYBĖS NARĖS PVM NEAPMOKESTINAMAS
IV skyriaus pavadinimas keistas:

### 00e6b271de30
Tool says: the cited place does not exist in the same law.
Details: „19 straipsnio 3 dalies 4, 6 ir 7 punktai“ → Lietuvos Respublikos pridėtinės vertės mokesčio įstatymas 19 str. 3 d. 4 p.
Reference: „19 straipsnio 3 dalies 4, 6 ir 7 punktai“ at 126 str. 4 d.
Adopted / register number of the citing law: Lietuvos Respublikos pridėtinės vertės mokesčio įstatymas

### cbd59a614645
Tool says: the cited place does not exist in the same law.
Details: „19 straipsnio 3 dalies 4, 6 ir 7 punktai“ → Lietuvos Respublikos pridėtinės vertės mokesčio įstatymas 19 str. 3 d. 6 p.
Reference: „19 straipsnio 3 dalies 4, 6 ir 7 punktai“ at 126 str. 4 d.
Adopted / register number of the citing law: Lietuvos Respublikos pridėtinės vertės mokesčio įstatymas

### 6659c525dc52
Tool says: the cited place does not exist in the same law.
Details: „19 straipsnio 3 dalies 4, 6 ir 7 punktai“ → Lietuvos Respublikos pridėtinės vertės mokesčio įstatymas 19 str. 3 d. 7 p.
Reference: „19 straipsnio 3 dalies 4, 6 ir 7 punktai“ at 126 str. 4 d.
Adopted / register number of the citing law: Lietuvos Respublikos pridėtinės vertės mokesčio įstatymas

### 81f333ed57df
Tool says: the cited place does not exist in the same law.
Details: „19 straipsnio 3 dalies 5 punktas“ → Lietuvos Respublikos pridėtinės vertės mokesčio įstatymas 19 str. 3 d. 5 p.
Reference: „19 straipsnio 3 dalies 5 punktas“ at 126 str. 5 d.
Adopted / register number of the citing law: Lietuvos Respublikos pridėtinės vertės mokesčio įstatymas

---

## Lietuvos Respublikos įstatymas dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos dešimties metų sukaktį
Citing article, whole:
8 straipsnis. Nusikaltimai, už kuriuos nuteistiems asmenims amnestija netaikoma
>>> ¶1 Amnestija netaikoma asmenims, nuteistiems už: genocidą pagal Įstatymą „Dėl atsakomybės už Lietuvos gyventojų genocidą“ (nuteistiems iki Baudžiamojo kodekso 71 straipsnio įsigaliojimo), itin pavojingus valstybinius nusikaltimus (Baudžiamojo kodekso 62–71 straipsniai); banditizmą (Baudžiamojo kodekso 75 straipsnis); masines riaušes (Baudžiamojo kodekso 78 straipsnis); neteisėto užsieniečių gabenimo per Lietuvos Respublikos valstybės sieną arba neteisėtai valstybės sieną perėjusių užsieniečių slėpimo ar gabenimo Lietuvos Respublikoje organizavimą (Baudžiamojo kodekso 82^1 straipsnio 3 dalis); susisiekimo kelių ir transporto priemonių sugadinimą (Baudžiamojo kodekso 85 straipsnio 2 ir 3 dalys); tyčinį nužudymą (Baudžiamojo kodekso 104 straipsnis); tyčinį nužudymą sunkinančiomis aplinkybėmis (Baudžiamojo kodekso 105 straipsnis); išžaginimą (Baudžiamojo kodekso 118 straipsnio 2 ir 4 dalys); įkaitų paėmimą (Baudžiamojo kodekso [[131^1 straipsnio 2 dalis]]); prekybą žmonėmis (Baudžiamojo kodekso 131^3 straipsnis); kėsinimąsi į policininko ar policijos rėmėjo gyvybę (Baudžiamojo kodekso 203^1 straipsnis); nusikalstamą susivienijimą (Baudžiamojo kodekso 227^1 straipsnio 2 dalis); teroro aktą (Baudžiamojo kodekso 227^3 straipsnis); neteisėtą stipriai veikiančių ar nuodingųjų medžiagų gaminimą arba realizavimą (Baudžiamojo kodekso 232 straipsnio 2 dalis); neteisėtą psichotropinių ar narkotinių medžiagų gaminimą, įsigijimą, laikymą, gabenimą, siuntimą, pardavimą ar kitokį platinimą (Baudžiamojo kodekso 232^1 straipsnio 4 ir 5 dalys); psichotropinių ar narkotinių medžiagų grobimą (Baudžiamojo kodekso 232^2 straipsnio 2 ir 3 dalys); lenkimą vartoti psichotropines ar narkotines medžiagas (Baudžiamojo kodekso 232^5 straipsnio 2 ir 3 dalys); radioaktyviųjų medžiagų grobimą (Baudžiamojo kodekso 234^2 straipsnis); nusikalstamų grupių ginklavimą (Baudžiamojo kodekso 234^4 straipsnis); orlaivio nuvarymą (Baudžiamojo kodekso 249^2 straipsnis); plėšimą (Baudžiamojo kodekso 272 straipsnio 2 ir 3 dalys); turto prievartavimą (Baudžiamojo kodekso 273 straipsnio 3 dalis); kyšio priėmimą (Baudžiamojo kodekso 282 straipsnio 3 dalis); kontrabandą (Baudžiamojo kodekso 312 straipsnio 3 dalis); karo nusikaltimus (Baudžiamojo kodekso 333–339 straipsniai).

### c9e9e74b7d7f
Tool says: the reference is older than the law that has this title today.
Details: „131^1 straipsnio 2 dalis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas 131^1
Reference: „131^1 straipsnio 2 dalis“ at 8 str. 1 d.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos dešimties metų sukaktį

---

## Lietuvos Respublikos įstatymas dėl amnestijos akto
Citing article, whole:
3 straipsnis. Paskirtos laisvės atėmimo bausmės sumažinimas asmenims, nuteistiems už nusikaltimų padarymą tyčia, taip pat asmenims, nuteistiems už kai kurių nusikaltimų padarymą dėl neatsargumo
1. Paskirta bausmė sumažinama vienu trečdaliu, bet ne daugiau kaip 2 metais asmenims, nuteistiems:
1) laisvės atėmimu už tyčinius nusikaltimus (išskyrus šio straipsnio 3 dalies 2 punkte numatytus nusikaltimus) iki 7 metų imtinai;
2) laisvės atėmimu daugiau nei 5 metams už nusikaltimų padarymą dėl neatsargumo.
2. Paskirta bausmė sumažinama vienu penktadaliu, bet ne daugiau kaip:
1) pusantrų metų asmenims, nuteistiems laisvės atėmimu už tyčinius nusikaltimus (išskyrus šio straipsnio 3 dalies 2 punkte nurodytus nusikaltimus) nuo 7 metų iki 15 metų imtinai;
2) vieneriais metais asmenims, nuteistiems laisvės atėmimu už nusikaltimus, nurodytus šio straipsnio 3 dalies 2 punkte;
3) vieneriais metais nepilnamečiams, nuteistiems laisvės atėmimu už nusikaltimus, nurodytus šio įstatymo 4 straipsnio 5 punkte.
3. Šio straipsnio 1 ir 2 dalyse numatytas bausmės sumažinimas gali būti netaikomas itin pavojingiems recidyvistams, taip pat, jei taip nusprendžia Amnestijos komisija, asmenims, atliekantiems laisvės atėmimo bausmę:
>>> 1) už piktnaudžiavimą oficialiais įgaliojimais (Baudžiamojo kodekso 74^2 straipsnis); susisiekimo kelių ir transporto priemonių sugadinimą (Baudžiamojo kodekso 85 straipsnis); tyčinį nužudymą (Baudžiamojo kodekso [[104 straipsnis]]); motinos tyčinį nužudymą savo naujagimio (Baudžiamojo kodekso [[106 straipsnis]]); tyčinį sunkų kūno sužalojimą, užkrėtimą liga ar kitokį susargdinimą (Baudžiamojo kodekso [[111 straipsnis]]); išžaginimą (Baudžiamojo kodekso [[118 straipsnio 1 ir 2 dalys]]); chuliganizmą (Baudžiamojo kodekso [[225 straipsnio 2 ir 3 dalys]]); neteisėtą psichotropinių ar narkotinių medžiagų gaminimą, įsigijimą, laikymą, gabenimą, siuntimą, pardavimą ar kitokį platinimą (Baudžiamojo kodekso [[232^1 straipsnio 2 dalis]]); neteisėtą šaunamojo ginklo, šaudmenų, sprogmenų ir sprogstamųjų medžiagų nešiojimą, laikymą, įsigijimą, gaminimą ir realizavimą (Baudžiamojo kodekso [[234 straipsnio 2 dalis]]); transporto priemones vairuojančių asmenų pažeidimą eismo saugumo ar transporto priemonių eksploatavimo taisyklių (Baudžiamojo kodekso [[246 straipsnio 4 ir 5 dalys]]); vagystę (Baudžiamojo kodekso 271 straipsnio 2, 3 ir 4 dalys); plėšimą (Baudžiamojo kodekso 272 straipsnio 1 dalis); turto prievartavimą (Baudžiamojo kodekso 273 straipsnio 1 dalis); sukčiavimą (Baudžiamojo kodekso 274 straipsnio 1 dalis); tarnybos įgaliojimų viršijimą (Baudžiamojo kodekso 287 straipsnis); poveikį liudytojui, nukentėjusiajam, ekspertui, specialistui, revizoriui ar vertėjui (Baudžiamojo kodekso 297 straipsnis); kišimąsi į kvotėjo, tardytojo, prokuroro, teisėjo ar teismo antstolio veiklą (Baudžiamojo kodekso 298 straipsnio 3 dalis); kontrabandą (Baudžiamojo kodekso 312 straipsnio 1 ir 2 dalys); pinigų plovimą (Baudžiamojo kodekso 326 straipsnis); netikrų pinigų ar vertybinių popierių pagaminimą, laikymą arba paleidimą apyvarton (Baudžiamojo kodekso 327 straipsnis); operacijų su pinigais ar vertybiniais popieriais norminių aktų pažeidimą (Baudžiamojo kodekso 329 straipsnis);
2) už neteisėtą užsieniečių gabenimą per Lietuvos Respublikos valstybės sieną arba neteisėtai valstybės sieną perėjusių užsieniečių gabenimą Lietuvos Respublikos teritorijoje (Baudžiamojo kodekso 82^1 straipsnio 2 dalis); išžaginimą (Baudžiamojo kodekso 118 straipsnio 3 dalis); įkaitų paėmimą (Baudžiamojo kodekso 131^1 straipsnio 1 dalis); prekybą žmonėmis (Baudžiamojo kodekso 131^3 straipsnio 1 dalis); nusikalstamą susivienijimą (Baudžiamojo kodekso 227^1 straipsnio 1 dalis); žmogaus terorizavimą (Baudžiamojo kodekso 227^2 straipsnis); teroro aktą (Baudžiamojo kodekso 227^3 straipsnio 1 ir 2 dalys); neteisėtą psichotropinių ar narkotinių medžiagų gaminimą, įsigijimą, laikymą, gabenimą, siuntimą, pardavimą ar kitokį platinimą (Baudžiamojo kodekso 232^1 straipsnio 3 dalis); psichotropinių ar narkotinių medžiagų grobimą (Baudžiamojo kodekso 232^2 straipsnio 1 ir 2 dalys); šaunamojo ginklo, šaudmenų, sprogmenų ar sprogstamųjų medžiagų grobimą (Baudžiamojo kodekso 234^1 straipsnis); orlaivio nuvarymą (Baudžiamojo kodekso 249^2 straipsnio 1 dalis); plėšimą (Baudžiamojo kodekso 272 straipsnio 2 dalis); turto prievartavimą (Baudžiamojo kodekso 273 straipsnio 2 dalis); sukčiavimą (Baudžiamojo kodekso 274 straipsnio 2 dalis); turto pasisavinimą arba iššvaistymą (Baudžiamojo kodekso 275 straipsnio 3 dalis); turto sunaikinimą ar sužalojimą tyčia (Baudžiamojo kodekso 278 straipsnio 2 dalis); kyšio priėmimą (Baudžiamojo kodekso 282 straipsnio 1 dalis).

### d0f3dce554a5
Tool says: the reference is older than the law that has this title today.
Details: „104 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „104 straipsnis“ at 3 str. 3 d. 1 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos akto

### 57f85e157df8
Tool says: the reference is older than the law that has this title today.
Details: „106 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „106 straipsnis“ at 3 str. 3 d. 1 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos akto

### f11706616116
Tool says: the reference is older than the law that has this title today.
Details: „111 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „111 straipsnis“ at 3 str. 3 d. 1 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos akto

### 065d165c01ff
Tool says: the reference is older than the law that has this title today.
Details: „118 straipsnio 1 ir 2 dalys“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „118 straipsnio 1 ir 2 dalys“ at 3 str. 3 d. 1 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos akto

### 895fa4620223
Tool says: the reference is older than the law that has this title today.
Details: „225 straipsnio 2 ir 3 dalys“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „225 straipsnio 2 ir 3 dalys“ at 3 str. 3 d. 1 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos akto

### dba242d23a25
Tool says: the reference is older than the law that has this title today.
Details: „232^1 straipsnio 2 dalis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „232^1 straipsnio 2 dalis“ at 3 str. 3 d. 1 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos akto

### 90d950fa75dd
Tool says: the reference is older than the law that has this title today.
Details: „234 straipsnio 2 dalis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „234 straipsnio 2 dalis“ at 3 str. 3 d. 1 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos akto

### 59eba5aa6ef9
Tool says: the reference is older than the law that has this title today.
Details: „246 straipsnio 4 ir 5 dalys“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „246 straipsnio 4 ir 5 dalys“ at 3 str. 3 d. 1 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos akto

---

## Lietuvos Respublikos teismų reorganizavimo įstatymas
Citing article, whole:
3 straipsnis. Reorganizavimo sąlygos
1. Šiuo įstatymu patvirtinami:
1) Alytaus rajono apylinkės teismo, Lazdijų rajono apylinkės teismo, Prienų rajono apylinkės teismo, Druskininkų miesto apylinkės teismo ir Varėnos rajono apylinkės teismo reorganizavimo sąlygų aprašas (pridedama);
2) Kauno apylinkės teismo, Kaišiadorių rajono apylinkės teismo, Kėdainių rajono apylinkės teismo ir Jonavos rajono apylinkės teismo reorganizavimo sąlygų aprašas (pridedama);
3) Klaipėdos miesto apylinkės teismo ir Klaipėdos rajono apylinkės teismo reorganizavimo sąlygų aprašas (pridedama);
4) Marijampolės rajono apylinkės teismo, Jurbarko rajono apylinkės teismo, Šakių rajono apylinkės teismo ir Vilkaviškio rajono apylinkės teismo reorganizavimo sąlygų aprašas (pridedama);
5) Panevėžio miesto apylinkės teismo, Biržų rajono apylinkės teismo, Kupiškio rajono apylinkės teismo, Pasvalio rajono apylinkės teismo ir Rokiškio rajono apylinkės teismo reorganizavimo sąlygų aprašas (pridedama);
6) Plungės rajono apylinkės teismo, Kretingos rajono apylinkės teismo, Palangos miesto apylinkės teismo ir Skuodo rajono apylinkės teismo reorganizavimo sąlygų aprašas (pridedama);
7) Šiaulių apylinkės teismo, Joniškio rajono apylinkės teismo, Kelmės rajono apylinkės teismo, Pakruojo rajono apylinkės teismo, Radviliškio rajono apylinkės teismo ir Raseinių rajono apylinkės teismo reorganizavimo sąlygų aprašas (pridedama);
8) Tauragės rajono apylinkės teismo, Šilalės rajono apylinkės teismo ir Šilutės rajono apylinkės teismo reorganizavimo sąlygų aprašas (pridedama);
9) Telšių rajono apylinkės teismo, Mažeikių rajono apylinkės teismo ir Akmenės rajono apylinkės teismo reorganizavimo sąlygų aprašas (pridedama);
10) Utenos rajono apylinkės teismo, Anykščių rajono apylinkės teismo, Ignalinos rajono apylinkės teismo, Molėtų rajono apylinkės teismo, Visagino miesto apylinkės teismo ir Zarasų rajono apylinkės teismo reorganizavimo sąlygų aprašas (pridedama);
11) Vilniaus rajono apylinkės teismo, Švenčionių rajono apylinkės teismo, Šalčininkų rajono apylinkės teismo, Širvintų rajono apylinkės teismo, Trakų rajono apylinkės teismo ir Ukmergės rajono apylinkės teismo reorganizavimo sąlygų aprašas (pridedama);
>>> 12) Kauno apygardos administracinio teismo, Klaipėdos apygardos administracinio teismo, Panevėžio apygardos administracinio teismo ir Šiaulių apygardos administracinio teismo reorganizavimo sąlygų aprašas (pridedama).
2. Visos po reorganizavimo pasibaigusių teismų teisės ir pareigos po reorganizavimo veikiantiems teismams pereina nuo 2018 m. sausio 1 d.

### 9667f8f2e3c9
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Panevėžio apygardos administracinis teismas“, kuri paskutinį teisės aktą registre priėmė 2015-10-12
Register: „Panevėžio apygardos administracinis teismas“ adopted 19 acts, the first 2003-01-27, the last 2015-10-12.
Adopted / register number of the citing law: Lietuvos Respublikos teismų reorganizavimo įstatymas

---

## Dėl amnestijos
Citing article, whole:
6 straipsnis.
¶1 Amnestija netaikoma:
1) asmenims, nuteistiems pagal Lietuvos Respublikos įstatymą „Dėl atsakomybės už Lietuvos gyventojų genocidą“;
2) asmenims, kuriems buvo taikytas 1990 m. gegužės 8 d. Lietuvos Respublikos įstatymas „Dėl amnestijos atstačius nepriklausomą Lietuvos valstybę“ arba 1993 m. birželio 15 d. Lietuvos Respublikos įstatymas „Dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos priėmimą“, arba suteikta malonė;
3) asmenims, kuriems mirties bausmė pakeista laisvės atėmimu iki gyvos galvos, ir asmenims, padariusiems kelis nusikaltimus, jeigu bent dėl vieno iš tų nusikaltimų įstatymas amnestijos nenumato;
4) asmenims, kurie, neatlikę viso teismo paskirtojo bausmės laiko, buvo anksčiau atleisti lygtinai nuo bausmės prieš terminą arba lygtinai paleisti iš laisvės atėmimo vietų ir vėl padarė tyčinį nusikaltimą paskutiniosios neatliktosios bausmės dalies metu;
>>> 5) asmenims, nuteistiems už valstybės išdavimą (Baudžiamojo kodekso [[62 straipsnis]]); šnipinėjimą (Baudžiamojo kodekso 63 straipsnis); kėsinimąsi į Lietuvos Respublikos Prezidento, Seimo nario, Ministro Pirmininko, ministro arba kito pareigūno gyvybę (Baudžiamojo kodekso 64 straipsnis); kėsinimąsi į užsienio valstybės atstovo gyvybę (Baudžiamojo kodekso 65 straipsnis); diversiją (Baudžiamojo kodekso 66 straipsnis); kenkimą (Baudžiamojo kodekso 67 straipsnis); viešus raginimus smurtu pažeisti Lietuvos Respublikos suverenitetą (Baudžiamojo kodekso 68 straipsnis); karo kurstymą (Baudžiamojo kodekso 69 straipsnis); antivalstybinių organizacijų kūrimą ir aktyvų dalyvavimą jų veikloje (Baudžiamojo kodekso 70 straipsnis); banditizmą (Baudžiamojo kodekso 75 straipsnis); masines riaušes (Baudžiamojo kodekso 78 straipsnis); vengimą eilinio šaukimo į tikrąją krašto apsaugos tarnybą (Baudžiamojo kodekso 79 straipsnis); tyčinį nužudymą sunkinančiomis aplinkybėmis (Baudžiamojo kodekso 105 straipsnis); išžaginimą (Baudžiamojo kodekso 118 straipsnio 3 ir 4 dalys); įkaitų paėmimą (Baudžiamojo kodekso 131^1 straipsnis); kėsinimąsi į policininko ar policijos rėmėjo gyvybę (Baudžiamojo kodekso 203^1 straipsnis); nusikalstamo susivienijimo organizavimą, vadovavimą ar dalyvavimą jame (Baudžiamojo kodekso 227^1 straipsnis); asmens terorizavimą (Baudžiamojo kodekso 227^2 straipsnis); šaunamojo ginklo, šaudmenų ar sprogstamųjų medžiagų grobimą (Baudžiamojo kodekso 234^1 straipsnis); radioaktyviųjų medžiagų grobimą (Baudžiamojo kodekso 234^2 straipsnis); nusikalstamų grupių ginklavimą (Baudžiamojo kodekso 234^4 straipsnis); orlaivio nuvarymą (Baudžiamojo kodekso [[249^2 straipsnis]]); plėšimą (Baudžiamojo kodekso [[272 straipsnio 3 dalis]]); turto prievartavimą (Baudžiamojo kodekso 273 straipsnis); sukčiavimą (Baudžiamojo kodekso [[274 straipsnio 3 dalis]]); turto pasisavinimą arba iššvaistymą (Baudžiamojo kodekso [[275 straipsnio 3 dalis]]); turto sunaikinimą arba sužalojimą tyčia (Baudžiamojo kodekso [[278 straipsnio 2 dalis]]); kyšio priėmimą (Baudžiamojo kodekso [[282 straipsnis]]); operacijų su pinigais ir vertybiniais popieriais taisyklių pažeidimą (Baudžiamojo kodekso [[329 straipsnis]]) bei už nusikaltimus, padarytus laisvės atėmimo vietose.

### 7d88f6c8ddec
Tool says: the reference is older than the law that has this title today.
Details: „249^2 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „249^2 straipsnis“ at 6 str. 1 d. 5 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Dėl amnestijos

### 33906dd34b86
Tool says: the reference is older than the law that has this title today.
Details: „272 straipsnio 3 dalis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „272 straipsnio 3 dalis“ at 6 str. 1 d. 5 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Dėl amnestijos

### f7df86f99922
Tool says: the reference is older than the law that has this title today.
Details: „274 straipsnio 3 dalis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „274 straipsnio 3 dalis“ at 6 str. 1 d. 5 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Dėl amnestijos

### 64dfcb9b5def
Tool says: the reference is older than the law that has this title today.
Details: „275 straipsnio 3 dalis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „275 straipsnio 3 dalis“ at 6 str. 1 d. 5 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Dėl amnestijos

### cc5a7cad9f52
Tool says: the reference is older than the law that has this title today.
Details: „278 straipsnio 2 dalis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „278 straipsnio 2 dalis“ at 6 str. 1 d. 5 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Dėl amnestijos

### 49d1deac8664
Tool says: the reference is older than the law that has this title today.
Details: „282 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „282 straipsnis“ at 6 str. 1 d. 5 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Dėl amnestijos

### 637351283588
Tool says: the reference is older than the law that has this title today.
Details: „329 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „329 straipsnis“ at 6 str. 1 d. 5 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Dėl amnestijos

### b1e924fae6cb
Tool says: the reference is older than the law that has this title today.
Details: „62 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „62 straipsnis“ at 6 str. 1 d. 5 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Dėl amnestijos

---

## Lietuvos Respublikos investicijų įstatymas
Citing article, long: the part in question whole, the rest shortened:
15^7 straipsnis. Stambiems projektams ir laisvosios ekonominės zonos įmonėms taikomos specialios investavimo ir verslo sąlygos
1. Šiame straipsnyje, išskyrus šio straipsnio 9 dalį, nustatytos specialios investavimo ir verslo sąlygos stambiems projektams įgyvendinti taikomos tik tuo atveju, jeigu  […]
2. Sudarius stambaus projekto investicijų sutartį, stambus projektas įtraukiamas į stambių projektų sąrašą ir nuo įtraukimo į šį sąrašą dienos yra laikomas valstybei svar […]
2^1. Šio įstatymo 2 straipsnio 25 dalyje nurodytas penkerių metų terminas išimtinėmis aplinkybėmis gali būti pratęstas iki dvejų metų. Išimtinėmis aplinkybėmis, investuotojui įrodžius, jog dėl jų buvimo jis negali laikytis pagal šio įstatymo 2 straipsnio 25 dalį prisiimtų įsipareigojimų ar pagal šio įstatymo 2 straipsnio 25 dalį prisiimtų įsipareigojimų vykdymas atsiradus šioms aplinkybėms tampa sudėtingesnis, laikoma:
1) valstybės ar savivaldybės institucijų ar įstaigų nustatytų funkcijų dėl investuotojo nevykdymas laiku;
2) embargas, nepaprastosios padėties ar karo padėties įvedimas, ekstremaliosios situacijos paskelbimas;
>>> 3) kitos, negu numatytos šios dalies 1 punkte, aplinkybės, nepriklausančios nuo investuotojo valios ir atitinkančios Lietuvos Respublikos civilinio kodekso [[6.204 straipsnio 2 dalyje]] nustatytus kriterijus.
2^2. Investuotojas, atsiradus šio straipsnio 2^1 dalies 1–3 punktuose nurodytoms išimtinėms aplinkybėms, ne vėliau kaip per 30 darbo dienų nuo šių aplinkybių atsiradimo d […]
3. Viešojo administravimo subjektai stambiam projektui įgyvendinti arba laisvosios ekonominės zonos įmonei reikalingas administracines paslaugas suteikia ir administracin […]
1) visuomenės informavimo apie priimamus sprendimus ir viešinimo procedūroms;
2) patikros dėl atitikties nacionalinio saugumo interesams ir sprendimo dėl atitikties nacionalinio saugumo interesams priėmimo procedūroms;
3) stambiam projektui įgyvendinti ar laisvosios ekonominės zonos įmonei reikalingų kompleksinio ir specialiojo teritorijų planavimo dokumentų derinimo, tikrinimo ir tvirt […]
4) Lietuvos Respublikos planuojamos ūkinės veiklos poveikio aplinkai vertinimo įstatyme nustatytoms procedūroms;
5) Lietuvos Respublikos aplinkos apsaugos įstatyme nurodytų taršos integruotos prevencijos ir kontrolės leidimų ir taršos leidimų išdavimo ir pakeitimo procedūroms;
6) prašymų išduoti ar pakeisti leidimą laikinai gyventi Lietuvos Respublikoje (toliau – leidimas gyventi) nagrinėjimo terminams.
4. Stambių projektų įgyvendinimo ir laisvosios ekonominės zonos įmonių vykdomos veiklos sąlygos, susijusios su poveikio aplinkai vertinimu, taikomos Planuojamos ūkinės ve […]
5. Užsieniečiams, kurie nėra Europos Sąjungos ir Europos laisvosios prekybos asociacijos valstybių narių piliečiai, atvykstantiems į Lietuvos Respubliką dirbti pas stambų […]
6. Stambiems projektams įgyvendinti ir (ar) laisvosios ekonominės zonos įmonių veiklai laisvojoje ekonominėje zonoje vykdyti taikomos šios nuostatos, susijusios su žemės  […]
1) žemės sklypams, kurie investuotojui nepriklauso nuosavybės teise ar kitais teisėtais pagrindais nėra valdomi investuotojo arba laisvosios ekonominės zonos įmonės, serv […]
2) stambiam projektui įgyvendinti ar veiklai laisvojoje ekonominėje zonoje vykdyti reikalingos kadastrinių matavimų procedūros gali būti atliekamos pagal rengiamo teritor […]
3) stambiam projektui įgyvendinti reikalingi valstybinės žemės sklypai išnuomojami investuotojui be aukciono Žemės įstatymo nustatyta tvarka. Nutraukus stambaus projekto  […]
7. Nuostatos, susijusios su stambiems projektams įgyvendinti reikalingos kvalifikacijos ir kompetencijos specialistų rengimu:
1) nustatydama ir paskirstydama valstybės finansuojamų profesinio mokymo ir studijų vietų, taip pat studijų stipendijų skaičių, Lietuvos Respublikos švietimo, mokslo ir s […]
2) siekdama užtikrinti stambiems projektams įgyvendinti reikalingos kvalifikacijos specialistų poreikį, Švietimo, mokslo ir sporto ministerija ar jos įgaliota institucija […]
3) bedarbiams ar užimtiems asmenims iš valstybės biudžeto ir Europos Sąjungos struktūrinių fondų ir Europos prisitaikymo prie globalizacijos padarinių fondo (toliau – fon […]
8. Investuotojui pelno mokesčio lengvatos taikomos Lietuvos Respublikos pelno mokesčio įstatymo nustatyta tvarka.
9. Stambus projektas Vyriausybės nutarimu gali būti pripažintas užtikrinančiu neatidėliotinus valstybės saugumo ir gynybos poreikius. Motyvuotą siūlymą dėl stambaus proje […]
TAR pastaba. 15^7 straipsnio nuostatos taikomos nuo šio įstatymo įsigaliojimo dienos visiems stambiems projektams ir laisvosios ekonominės zonos įmonėms, neatsižvelgiant  […]

### b6aa97803758
Tool says: the reference is older than the law that has this title today.
Details: „6.204 straipsnio 2 dalyje“ → Lietuvos Respublikos civilinio kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo įstatymas. Civilinis kodeksa civilinio kodekso
Reference: „6.204 straipsnio 2 dalyje“ at 15^7 str. 2^1 d. 3 p.
Register: the law that has this title today is in force since 2001-07-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos civilinio kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo įstatymas. Civilinis kodeksas; būsena – galioja; priimtas 2000-07-18; įsigaliojo 2000-09-06; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.8A39C83848CB). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos investicijų įstatymas
