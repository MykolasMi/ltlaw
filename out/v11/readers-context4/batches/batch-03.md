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
{"id": "0123456789ab", "fact": "yes", "defect": "no", "quote": "...", "why": "...", "other": "any OTHER broken reference, wrong number, contradiction or drafting mistake you notice in the text shown: article, copied words, what is wrong; empty if none", "more": ""}

---

## Lietuvos Respublikos reglamentuojamų profesinių kvalifikacijų pripažinimo įstatymas
Citing article, whole:
9 straipsnis. Išankstinė deklaracija, jeigu paslaugos teikėjas keičia buvimo vietą
1. Kai paslaugos teikėjas pirmą kartą iš valstybės narės persikelia į Lietuvos Respublikos teritoriją teikti paslaugų, jis iš anksto pateikia kompetentingai institucijai rašytinę deklaraciją, kurioje nurodomi duomenys apie bet kokį draudimą ar kitokias asmenines ar kolektyvines profesinės atsakomybės apsaugos priemones.
2. Paslaugos teikėjo deklaracija atnaujinama kartą per metus, jeigu paslaugos teikėjas per tuos metus ketina teikti paslaugas laikinai ir kartais.
3. Paslaugos teikėjas gali pateikti deklaraciją bet kokiu būdu. Deklaracijos formą tvirtina kompetentinga institucija, suderinusi su profesinių kvalifikacijų pripažinimo koordinatorių paskyrusia institucija.
4. Pradedant teikti paslaugas arba jeigu iš esmės pasikeičia anksčiau dokumentais patvirtintos aplinkybės, kartu su deklaracija turi būti pateikti tokie dokumentai:
1) paslaugos teikėjo pilietybės įrodymas;
2) pažyma, patvirtinanti, kad jos turėtojas yra teisėtai įsisteigęs valstybėje narėje užsiimti atitinkama veikla ir jam net laikinai nėra uždrausta užsiimti savo veikla;
3) profesinės kvalifikacijos įrodymai;
4) bet kokie dokumentai, įrodantys, kad paslaugos teikėjas užsiėmė tam tikra veikla ne trumpiau kaip vienus metus per pastaruosius dešimt metų, jeigu profesija arba jos rengimas yra nereglamentuojami įsisteigimo valstybėje narėje. Dešimties metų terminas yra skaičiuojamas nuo šio straipsnio 1 dalyje nurodytos deklaracijos pateikimo kompetentingai institucijai dienos;
5) apsaugos srities, sveikatos sektoriaus profesijų ir profesijų, susijusių su nepilnamečių asmenų ugdymu, įskaitant vaikų priežiūrą, ikimokyklinio ir priešmokyklinio ugdymo sritį, atstovams – pažyma, patvirtinanti, kad nebuvo nei trumpalaikį, nei ilgalaikį laikotarpį uždrausta dirbti pagal atitinkamą profesiją, ar kompetentingos institucijos ar įstaigos išduodama pažyma, patvirtinanti, kad asmuo nebuvo teistas už nusikalstamą veiką, kai tai privaloma Lietuvos Respublikos piliečiams;
6) profesijų, galinčių daryti poveikį pacientų saugumui, atstovams – Lietuvos Respublikos kompetentingos institucijos nustatytos formos deklaracija apie paslaugos teikėjo lietuvių kalbos, kurią reikia mokėti dirbant pagal atitinkamą profesiją Lietuvos Respublikoje, mokėjimą;
7) asmenims, užsiimantiems šio įstatymo 17 straipsnyje nurodyta veikla, jeigu ji reglamentuojama Lietuvos Respublikoje ir apie ją profesinių kvalifikacijų pripažinimo koordinatorius informavo Europos Komisiją, paslaugų teikėjo buveinės valstybės narės kompetentingos institucijos arba kitos įstaigos išduota pažyma apie tos veiklos pobūdį ir trukmę.
5. Pagal šio straipsnio 1 dalį paslaugos teikėjo pateikta deklaracija suteikia jam teisę teikti paslaugas arba vykdyti atitinkamą veiklą visoje Lietuvos Respublikos teritorijoje.
6. Paslauga Lietuvos Respublikoje teikiama naudojant įsisteigimo valstybės narės profesinį vardą, jeigu toks profesinis vardas toje valstybėje narėje suteikiamas atitinkamai profesinei veiklai, taip, kad nebūtų painiojama su Lietuvos Respublikos suteiktu profesiniu vardu.
7. Profesinis vardas nurodomas įsisteigimo valstybės narės oficialia kalba arba viena iš jos oficialių kalbų. Jeigu įsisteigimo valstybėje narėje tokio profesinio vardo nėra, paslaugos teikėjas nurodo savo formalią kvalifikaciją įsisteigimo valstybės narės kalba. Taikant išimtį, šio įstatymo III dalies III skyriuje nurodytais atvejais paslauga gali būti teikiama naudojant Lietuvos Respublikos suteiktą profesinį vardą.
8. Jeigu paslaugos teikiamos pirmą kartą, kai reglamentuojama profesija susijusi su visuomenės sveikata ar sauga ir nėra automatiškai pripažįstama pagal šio įstatymo III dalies II, III, IV skyrius, kompetentinga institucija gali patikrinti paslaugos teikėjo profesinę kvalifikaciją, iki jam pradeda teikti paslaugas. Toks išankstinis patikrinimas reikalingas tik tada, kai jo tikslas – išvengti galimos didelės žalos paslaugos gavėjo sveikatai ar saugai dėl paslaugos teikėjo profesinės kvalifikacijos trūkumo. Patikrinimo mastas negali būti didesnis, negu būtina šioje dalyje nurodytam tikslui pasiekti.
9. Ne vėliau kaip per vieną mėnesį nuo deklaracijos ir kartu pateikiamų dokumentų gavimo dienos, kai yra šio straipsnio 8 dalyje numatytos sąlygos, Lietuvos Respublikos kompetentinga institucija praneša paslaugos teikėjui apie priimtą sprendimą:
1) netikrinti profesinės kvalifikacijos;
2) tikrinti profesinę kvalifikaciją:
a) patikrinus reikalauti, kad asmuo atliktų profesinio tinkamumo testą, arba
b) leisti teikti paslaugas.
10. Kai yra kliūčių, dėl kurių gali būti vėluojama priimti vieną iš šio straipsnio 9 dalyje nurodytų sprendimų, Lietuvos Respublikos kompetentinga institucija per vieną mėnesį nuo deklaracijos ir kartu pateikiamų dokumentų gavimo dienos apie vėlavimo priežastį praneša paslaugos teikėjui. Kliūtys turi būti pašalintos per vieną mėnesį nuo šioje dalyje nurodyto pranešimo gavimo dienos, o sprendimas priimtas ne vėliau kaip per du mėnesius po to, kai yra pašalintos kliūtys.
11. Paslaugą galima pradėti teikti nuo šio straipsnio 9 dalies 1 punkte ir 2 punkto b papunktyje nurodytų sprendimų priėmimo dienos.
12. Jeigu kompetentinga institucija nustato esminį skirtumą tarp paslaugos teikėjo profesinės kvalifikacijos ir Lietuvos Respublikoje nustatytų rengimo reikalavimų ir to skirtumo negali kompensuoti kompetentingos institucijos tuo tikslu oficialiai patvirtinta paslaugos teikėjo profesinė patirtis arba visą gyvenimą trunkančio mokymosi metu įgytos žinios, įgūdžiai ir kompetencijos, o dėl šio skirtumo gali būti padaryta žalos visuomenės sveikatai ar saugai, paslaugos teikėjui suteikiama galimybė įrodyti profesinio tinkamumo testu, kaip nurodyta šio straipsnio 9 dalies 2 punkto a papunktyje, kad jis įgijo trūkstamų žinių, įgūdžių ar kompetencijų. Paslaugos teikėjui profesinio tinkamumo testo laikymas ir perlaikymas turi būti surengti taip, kad jis turėtų galimybę teikti paslaugas kuo anksčiau, bet ne vėliau kaip per vieną mėnesį nuo šio straipsnio 9 dalies 2 punkto a papunktyje nurodyto sprendimo priėmimo dienos. Tuo remdamasi Lietuvos Respublikos kompetentinga institucija priima sprendimą leisti arba neleisti teikti paslaugas.
13. Jeigu Lietuvos Respublikos kompetentinga institucija nepriima sprendimo arba nepraneša apie kliūtis, dėl kurių šio sprendimo priėmimas atidedamas šio straipsnio 9 ir 10 dalyse nustatytais terminais, paslaugą galima pradėti teikti.
>>> 14. Šio straipsnio 9 dalies 2 punkte nurodyti sprendimai gali būti skundžiami Apeliacinei komisijai arba administraciniam teismui Administracinių bylų teisenos įstatymo nustatyta tvarka.
15. Kai kvalifikacija patikrinama pagal šio straipsnio 8–11 dalių nuostatas, paslauga teikiama naudojant Lietuvos Respublikos suteiktą profesinį vardą.

### 3a7271bf56de
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Apeliacinė komisija“, kuri paskutinį teisės aktą registre priėmė 2009-08-04
Register: „Apeliacinė komisija“ adopted 18 acts, the first 2005-08-30, the last 2009-08-04.
Adopted / register number of the citing law: Lietuvos Respublikos reglamentuojamų profesinių kvalifikacijų pripažinimo įstatymas

---

## Lietuvos Respublikos Konstitucinio Teismo įstatymas
Citing article, whole:
60 straipsnis. Konstitucinio Teismo nutarimo, išvados ir sprendimo išsiuntimas
¶1 Konstitucinio Teismo nutarimas, išvada ir sprendimas ne vėliau kaip per 2 dienas nuo jų priėmimo dienos išsiunčiami:
1) dalyvavusiems byloje asmenims;
2) Seimui, Respublikos Prezidentui, Vyriausybei;
3) Aukščiausiojo Teismo pirmininkui, generaliniam prokurorui, teisingumo ministrui.
>>> ¶2 Konstitucinio Teismo pirmininkas gali nurodyti, kad Konstitucinio Teismo nutarimas, išvada ir sprendimas būtų išsiųsti kitoms institucijoms, pareigūnams ar piliečiams.

### f7c2c34af216
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“, kuri paskutinį teisės aktą registre priėmė 2013-12-04
Register: „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“ adopted 583 acts, the first 2003-11-10, the last 2013-12-04.
Adopted / register number of the citing law: Lietuvos Respublikos Konstitucinio Teismo įstatymas

---

## LIETUVOS RESPUBLIKOS SMURTINIAIS NUSIKALTIMAIS PADARYTOS ŽALOS KOMPENSAVIMO ĮSTATYMO NR. X-296 2, 6, 7, 8, 10, 11 IR 14 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Citing article, whole:
8 straipsnis. Įstatymo įsigaliojimas, įgyvendinimas ir taikymas
1. Šio įstatymo 1 straipsnio 1 dalis, 2 straipsnis, 3 straipsnio 3 dalis, 4, 5, 6 ir 7 straipsniai įsigalioja 2023 m. sausio 1 d.
2. Šio įstatymo 1 straipsnio 2 dalis ir 3 straipsnio 1 ir 2 dalys įsigalioja 2024 m. sausio 1 d.
3. Teisingumo ministras iki 2022 m. gruodžio 31 d. priima šio įstatymo 1 straipsnio 1 dalies, 2 straipsnio, 3 straipsnio 3 dalies, 4, 5, 6 ir 7 straipsnių įgyvendinamuosius teisės aktus.
4. Teisingumo ministras iki 2023 m. gruodžio 31 d. priima šio įstatymo 1 straipsnio 2 dalies ir 3 straipsnio 1 ir 2 dalių įgyvendinamuosius teisės aktus.
5. Šio įstatymo 1, 2, 3, 4, 5, 6 ir 7 straipsnių nuostatos taikomos kompensuojant žalą, atsiradusią dėl po šio įstatymo įsigaliojimo padarytų smurtinių nusikaltimų, išskyrus šio straipsnio 7, 8, 9 ir 10 dalyse numatytus atvejus.
6. Prašymai kompensuoti dėl iki šio įstatymo įsigaliojimo padarytų smurtinių nusikaltimų atsiradusią žalą nagrinėjami ir sprendimai dėl smurtiniais nusikaltimais padarytos žalos kompensavimo priimami pagal iki šio įstatymo įsigaliojimo nustatytą tvarką, išskyrus šio straipsnio 7, 8, 9 ir 10 dalyse numatytus atvejus.
>>> 7. Dėl nuo 2005 m. liepos 1 d. iki 2009 m. gruodžio 31 d. padarytų nesunkių smurtinių nusikaltimų atsiradusi žala pagal šį įstatymą kompensuojama nuo 2025 m. sausio 1 d., jeigu asmuo iki šio įstatymo įsigaliojimo neturėjo teisės į žalos kompensavimą.
>>> 8. Dėl nuo 2010 m. sausio 1 d. iki 2014 m. gruodžio 31 d. padarytų nesunkių smurtinių nusikaltimų atsiradusi žala pagal šį įstatymą kompensuojama nuo 2026 m. sausio 1 d., jeigu asmuo iki šio įstatymo įsigaliojimo neturėjo teisės į žalos kompensavimą.
>>> 9. Dėl nuo 2015 m. sausio 1 d. iki 2019 m. gruodžio 31 d. padarytų nesunkių smurtinių nusikaltimų atsiradusi žala pagal šį įstatymą kompensuojama nuo 2027 m. sausio 1 d., jeigu asmuo iki šio įstatymo įsigaliojimo neturėjo teisės į žalos kompensavimą.
10. Dėl nuo 2020 m. sausio 1 d. iki 2023 m. gruodžio 31 d. padarytų nesunkių smurtinių nusikaltimų atsiradusi žala pagal šį įstatymą kompensuojama nuo 2028 m. sausio 1 d., jeigu asmuo iki šio įstatymo įsigaliojimo neturėjo teisės į žalos kompensavimą.
11. Šio straipsnio 7, 8, 9 ir 10 dalyse numatytais atvejais asmenys turi teisę paduoti prašymus ne vėliau kaip per 10 metų nuo šiose dalyse nustatytų kompensavimo pradžios datų. Jeigu šioje dalyje nurodytas prašymo padavimo terminas buvo praleistas, jo atnaujinimo klausimą sprendžia teismas Lietuvos Respublikos civilinio proceso kodekso nustatyta tvarka.
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
Respublikos Prezidentas Gitanas Nausėda

### x55f78b41e01
Tool says: a time limit has passed.
Details: terminas 2009-12-31 ankstesnis už priėmimo datą 2022-12-20 | limit: 2009-12-31, adopted: 2022-12-20
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS SMURTINIAIS NUSIKALTIMAIS PADARYTOS ŽALOS KOMPENSAVIMO ĮSTATYMO NR. X-296 2, 6, 7, 8, 10, 11 IR 14 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

### x8882c959feb
Tool says: a time limit has passed.
Details: terminas 2014-12-31 ankstesnis už priėmimo datą 2022-12-20 | limit: 2014-12-31, adopted: 2022-12-20
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS SMURTINIAIS NUSIKALTIMAIS PADARYTOS ŽALOS KOMPENSAVIMO ĮSTATYMO NR. X-296 2, 6, 7, 8, 10, 11 IR 14 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

### x0e4e59bf6fa
Tool says: a time limit has passed.
Details: terminas 2019-12-31 ankstesnis už priėmimo datą 2022-12-20 | limit: 2019-12-31, adopted: 2022-12-20
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS SMURTINIAIS NUSIKALTIMAIS PADARYTOS ŽALOS KOMPENSAVIMO ĮSTATYMO NR. X-296 2, 6, 7, 8, 10, 11 IR 14 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

---

## Lietuvos Respublikos kolektyvinio investavimo subjektų įstatymas
Citing article, whole:
42 straipsnis. Kolektyvinio investavimo subjektų grynųjų aktyvų dydis
>>> 1. Kolektyvinio investavimo subjekto grynieji aktyvai, išskyrus šio straipsnio [[3 dalyje]] nurodytus atvejus, turi būti ne mažesni kaip:
1) investicinio fondo – 300 000 eurų;
2) investicinės bendrovės – 600 000 eurų.
2. Sudėtinio kolektyvinio investavimo subjekto kiekvieno subfondo grynieji aktyvai turi būti ne mažesni negu šio straipsnio 1 dalyje nustatyti grynieji aktyvai.
3. Šio straipsnio 1 dalyje nustatyti reikalavimai netaikomi:
1) 6 mėnesius nuo investicinio fondo veiklos pradžios, kaip ji nustatyta šio įstatymo 8 straipsnio 1 ar 3 dalyje;
2) 12 mėnesių nuo investicinės bendrovės-valdytojos veiklos licencijos išdavimo dienos, kaip ji nustatyta šio įstatymo 6 straipsnyje, arba investicinės bendrovės, kurios valdymas perduotas valdymo įmonei, veiklos pradžios, kaip ji nustatyta šio įstatymo 8 straipsnio 1 ar 3 dalyje.
4. Jeigu įsteigtas naujas kolektyvinio investavimo subjektas per šio straipsnio 3 dalyje nustatytą terminą nesukaupia reikalaujamo grynųjų aktyvų dydžio, jo valdymo įmonė privalo nedelsdama imtis priemonių, kad kolektyvinio investavimo subjektas būtų panaikintas arba likviduotas.
5. Jeigu investicinio fondo grynieji aktyvai tampa mažesni kaip 330 000 eurų, o investicinės bendrovės – mažesni kaip 660 000 eurų, apie tai nedelsiant, bet ne vėliau kaip per 3 darbo dienas, raštu turi būti pranešama priežiūros institucijai. Pranešime turi būti išdėstytos grynųjų aktyvų vertės sumažėjimo priežastys ir numatomos priemonės padėčiai ištaisyti.
6. Jeigu per 6 mėnesius nuo dienos, kai grynieji aktyvai tampa mažesni, negu reikalaujama, padėtis nėra ištaisoma, valdymo įmonė privalo nedelsdama imtis priemonių, kad kolektyvinio investavimo subjektas būtų panaikintas arba likviduotas.
7. Jeigu valdymo įmonė nesiima šio straipsnio 4, 5 ar 6 dalyje nurodytų veiksmų arba nepanaikina ar nelikviduoja kolektyvinio investavimo subjekto per protingą terminą, priežiūros institucija turi teisę priimti sprendimą pripažinti netekusiu galios priežiūros institucijos leidimą patvirtinti investicinės bendrovės, kurios valdymas perduotas valdymo įmonei, steigimo dokumentus ir pasirinkti depozitoriumą, panaikinti investicinį fondą arba investicinės bendrovės-valdytojos veiklos licencijos galiojimą.

### b574d89a14f8
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 42 str. 1 d. siunčia į 42 str. 3 d., o 42 str. 3 d. ( kolektyvinio investavimo subjektų įstatymas) siunčia atgal į 42 str. 1 d.
Reference: „3 dalyje“ at 42 str. 1 d.
The other provision (42 str. 3 d.): Šio straipsnio 1 dalyje nustatyti reikalavimai netaikomi:
Adopted / register number of the citing law: Lietuvos Respublikos kolektyvinio investavimo subjektų įstatymas

---

## Lietuvos Respublikos kriptoturto rinkų įstatymas
Citing article, whole:
8 straipsnis. Auditoriaus ir audito įmonės, atliekančių su turtu susietų žetonų emitento ar kriptoturto paslaugų teikėjo finansinių ataskaitų auditą, pareigos
1. Auditorius ar audito įmonė, atlikę su turtu susietų žetonų emitento ar kriptoturto paslaugų teikėjo finansinių ataskaitų auditą, privalo priežiūros institucijai ne vėliau kaip per 3 darbo dienas nuo informacijos paaiškėjimo momento raštu pranešti apie aplinkybes ar faktus, kurie gali:
1) pagrįsti galimą licencijų, leidimų išdavimo sąlygų ar bendrovių veiklos reikalavimų, nustatytų Reglamente (ES) 2023/1114 ir šiame įstatyme, pažeidimą arba
2) pakenkti bendrovei nenutrūkstamai vykdyti savo veiklą, arba
3) sudaryti pagrindą atsisakyti pareikšti nuomonę dėl finansinių ataskaitų ar formuoti sąlyginę nuomonę.
>>> 2. Auditorius ar audito įmonė taip pat privalo priežiūros institucijai pranešti apie šio straipsnio 1 dalyje nurodytus faktus ir aplinkybes, kurie paaiškėja atliekant įmonės, kurią sieja glaudūs ryšiai su su turtu susietų žetonų emitentu ar kriptoturto paslaugų teikėju, finansinių ataskaitų auditą.
3. Šio straipsnio 1 ir 2 dalyse nurodytas priežiūros institucijos informavimas nelaikomas teisės aktuose ar sutartyje numatyto draudimo atskleisti konfidencialią informaciją pažeidimu, todėl nesukelia auditoriui ar audito įmonei jokių neigiamų pasekmių.

### 46f9f108d176
Tool says: the same word twice.
Details: 
Adopted / register number of the citing law: Lietuvos Respublikos kriptoturto rinkų įstatymas

---

## Lietuvos Respublikos reglamentuojamų profesinių kvalifikacijų pripažinimo įstatymas
Citing article, whole:
22 straipsnis. Pagrindinis medicinos gydytojų rengimas
1. Į pagrindines medicinos gydytojų studijas leidžiama priimti asmenis, tik turinčius diplomą ar pažymėjimą, suteikiančius galimybę studijuoti universitete.
>>> 2. Pagrindinį medicinos gydytojų rengimą sudaro ne trumpesnės kaip penkerių metų trukmės studijos, kurios papildomai gali būti išreikštos lygiaverčiais ECTS kreditais, ir šį rengimą turi sudaryti ne mažiau kaip 5 500 valandų teorinio ir praktinio medicinos gydytojų rengimo, kurį vykdo arba prižiūri universitetas. Asmenų, kurie pradėjo studijas iki 1972 m. sausio 1 d., šioje dalyje nurodytą rengimą gali sudaryti šešių mėnesių praktinis rengimas pagal nuolatinę studijų formą universitete, prižiūrint kompetentingai institucijai.
3. Asmuo, baigęs pagrindinį medicinos gydytojų rengimą, privalo turėti tokių žinių ir įgūdžių:
1) pakankamai mokslų, kuriais grindžiama medicina, žinių ir gerai suprasti mokslinę metodiką, įskaitant biologinių funkcijų įvertinimo principus, moksliškai pagrįstų faktų įvertinimo ir duomenų analizės principus;
2) pakankamai išmanyti sveiko ir sergančio žmogaus sandarą, funkcijas ir elgseną, taip pat ryšius tarp asmens sveikatos būklės ir jo fizinės bei socialinės aplinkos;
3) pakankamai žinių apie klinikinės medicinos disciplinas ir jų praktinį panaudojimą, būti visapusiškai susipažinęs su psichikos ir somatinio pobūdžio ligomis, profilaktika, diagnostika bei gydymu ir žmonių reprodukcija;
4) atitinkamą klinikinę patirtį ligoninėse, esant tinkamai priežiūrai.

### x84e1e2faf83
Tool says: a time limit has passed.
Details: terminas 1972-01-01 ankstesnis už priėmimo datą 2008-04-03 | limit: 1972-01-01, adopted: 2008-04-03
Adopted / register number of the citing law: Lietuvos Respublikos reglamentuojamų profesinių kvalifikacijų pripažinimo įstatymas

---

## LIETUVOS RESPUBLIKOS ŠALPOS PENSIJŲ ĮSTATYMO NR. I-675 7, 10, 15, 16, 17, 18 IR 20 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Citing article, whole:
1 straipsnis. 7 straipsnio pakeitimas
1. Pakeisti 7 straipsnio 1 dalį ir ją išdėstyti taip:
„1. Šalpos negalios ir šalpos senatvės pensijos skiriamos ir mokamos asmenims, neturintiems teisės gauti socialinio draudimo pensijų (kartu su pensijos priemoka), valstybinių pensijų (kartu su pareigūnų ir karių valstybinės pensijos priedu už tarnybą), kompensacijų už ypatingas darbo sąlygas, valstybinių signataro rentų, valstybinių signataro našlių ir našlaičių rentų, rentų buvusiems sportininkams, kompensacinių išmokų profesionaliojo scenos meno įstaigų kūrybiniams darbuotojams ir kitų periodinių pensinio pobūdžio išmokų, mokamų iš Valstybinio socialinio draudimo fondo biudžeto ar valstybės biudžeto lėšų, pagal Lietuvos Respublikos pensijų kaupimo įstatymą ir Lietuvos Respublikos papildomo savanoriško pensijų kaupimo įstatymą gaunamų pensijų išmokų (išskyrus vienkartines pensijų išmokas), užsienio valstybių pensijų, Europos Sąjungos institucijų mokamų pensijų ir kitų periodinių pensinio pobūdžio išmokų (toliau – pensijos ar pensijų išmokos), kurios (jeigu asmuo turi teisę gauti daugiau negu vieną pensiją ar pensijų išmoką – bendra jų suma) yra didesnės arba tokio paties dydžio kaip šalpos negalios pensija arba šalpos senatvės pensija, išskyrus šio straipsnio 2 dalyje nustatytus atvejus.“
2. Papildyti 7 straipsnį 5 ir 6 dalimis:
>>> „5. Skiriant šalpos senatvės ar šalpos negalios pensiją pagal šio straipsnio 1 dalį asmeniui, kuris yra įgijęs stažo užsienio valstybėje, kurioje taikomos Europos Sąjungos socialinės apsaugos sistemų koordinavimo reglamentų ar Lietuvos Respublikos tarptautinių sutarčių nuostatos dėl socialinio draudimo pensijų mokėjimo, jeigu nėra duomenų apie jo teisę gauti užsienio valstybės pensiją, preziumuojama, kad laikotarpiu nuo senatvės pensijos amžiaus sukakties dienos ar nuo dalyvumo (iki 2023 m. gruodžio 31 d. – darbingumo) lygio nustatymo dienos iki dienos, kurią gauti duomenys apie asmens teisę gauti užsienio valstybės pensiją, šis asmuo neturi teisės gauti užsienio valstybės pensijos. Jeigu šis asmuo pagal Socialinio draudimo pensijų įstatymą yra įgijęs mažesnį už nustatytą minimalųjį pensijų socialinio draudimo stažą socialinio draudimo senatvės ar socialinio draudimo negalios (netekto darbingumo) pensijai gauti, iki dienos, kurią priimamas sprendimas dėl socialinio draudimo senatvės ar negalios (netekto darbingumo) pensijos skyrimo, preziumuojama, kad jis neturi teisės gauti socialinio draudimo senatvės ar socialinio draudimo negalios (netekto darbingumo) pensijos pagal Socialinio draudimo pensijų įstatymą.
6. Skiriant šalpos negalios pensiją pagal šio straipsnio 1 dalį asmeniui, kuriam nustatytas sunkaus, vidutinio arba lengvo neįgalumo lygis, jeigu nėra duomenų apie jo teisę gauti užsienio valstybės pensiją ar kitą periodinę pensinio pobūdžio išmoką, skiriamą dėl negalios, preziumuojama, kad laikotarpiu nuo neįgalumo lygio nustatymo termino pradžios dienos iki dienos, kurią gaunami duomenys apie asmens teisę gauti užsienio valstybės pensiją ar kitą periodinę pensinio pobūdžio išmoką, skiriamą dėl negalios, šis asmuo neturi teisės gauti užsienio valstybės pensijos ar kitos periodinės pensinio pobūdžio išmokos, skiriamos dėl negalios.“

### x43b26ebf9f4
Tool says: a time limit has passed.
Details: terminas 2023-12-31 ankstesnis už priėmimo datą 2026-06-25 | limit: 2023-12-31, adopted: 2026-06-25
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS ŠALPOS PENSIJŲ ĮSTATYMO NR. I-675 7, 10, 15, 16, 17, 18 IR 20 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

---

## LIETUVOS RESPUBLIKOS ATSINAUJINANČIŲ IŠTEKLIŲ ENERGETIKOS ĮSTATYMO NR. XI-1375 1, 2, 3, 4, 5, 6, 11, 13, 14, 16, 17, 20, 20^1, 22, 25, 28, 29, 35, 37, 38, 39, 4
Citing article, long: the part in question whole, the rest shortened:
22 straipsnis. 37 straipsnio pakeitimas
Pakeisti 37 straipsnį ir jį išdėstyti taip:
„37 straipsnis. Biodegalų ir skystųjų bioproduktų tvarumo sistema
1. Biodegalai ir skystieji bioproduktai turi atitikti šio įstatymo 38 straipsnyje nustatytus tvarumo ir išmetamųjų šiltnamio efektą sukeliančių dujų kiekio sumažėjimo kri […]
1) apskaičiuojant šio įstatymo 1 straipsnio 4 dalyje nustatytą energijos gamybos iš atsinaujinančių išteklių energijos dalį, palyginti su šalies bendruoju galutiniu energ […]
2) vertinant energijos gamintojų atitiktį įpareigojimams naudoti atsinaujinančių išteklių energiją;
3) teikiant finansinę paramą už biodegalų ir skystųjų bioproduktų naudojimą;
4) įmaišant juos į degalus, pagamintus iš mineralinių degalų, kaip nurodyta šio įstatymo 39 straipsnyje.
>>> 2. Apskaičiuojant šio įstatymo 1 straipsnio 4 dalyje nustatytą energijos gamybos iš atsinaujinančių išteklių energijos dalį, palyginti su šalies bendruoju galutiniu energijos suvartojimu, atliekant šio straipsnio 1 dalies 2 punkte numatytą vertinimą ir teikiant šio straipsnio 1 dalies 3 punkte numatytą finansinę paramą, privaloma atsižvelgti ir į kitus Europos Komisijos patvirtintus tvarumo kriterijus, jeigu jie yra nustatyti, bet neįtvirtinti šiame įstatyme. Šios dalies nuostatos netaikomos iki 2018 m. gruodžio 24 d. patvirtintoms paramos schemoms.
3. Vyriausybės įgaliota institucija turi teisę reikalauti, kad ūkinę veiklą vykdantys asmenys pagrįstų tiekiamų ir (ar) gaminamų biodegalų ir skystųjų bioproduktų ar jų g […]
4. Siekiant užtikrinti biodegalų ir skystųjų bioproduktų atitiktį tvarumo ir išmetamųjų šiltnamio efektą sukeliančių dujų kiekio sumažėjimo kriterijams, nurodytiems šio į […]
1) leidžia maišyti skirtingomis tvarumo ir išmetamųjų šiltnamio efektą sukeliančių dujų kiekio sumažėjimo charakteristikomis pasižyminčių žaliavų ir kuro partijas;
2) leidžia maišyti skirtingos energinės vertės žaliavų partijas, siekiant jas toliau perdirbti, jeigu žaliavų partijų dydis pakoreguojamas pagal jų energinę vertę;
3) reikalauja, kad informacija apie šios dalies 1 punkte nurodytų žaliavų ir kuro partijų tvarumo ir išmetamųjų šiltnamio efektą sukeliančių dujų kiekio sumažėjimo charak […]
4) numato, kad visų iš mišinio paimtų dalių suma turi tas pačias tvarumo charakteristikas esant tam pačiam žaliavų ir kuro partijų kiekiui, kaip visų į mišinį įmaišytų ža […]
5) užtikrina, kad į kiekvieną žaliavų ir kuro partiją būtų atsižvelgiama tik vieną kartą, apskaičiuojant bendrą galutinį energijos iš atsinaujinančių išteklių suvartojimą […]
6) užtikrina informacijos apie paramą, skirtą žaliavų ir kuro partijos gamybai, pateikimą.
5. Perdirbant žaliavų ir kuro partiją, informacija apie žaliavų ir kuro partijos tvarumo ir išmetamųjų šiltnamio efektą sukeliančių dujų kiekio sumažėjimo charakteristika […]
1) jeigu perdirbant žaliavos partiją gaunama tik vienos rūšies produkcija, skirta biodegalų ar skystųjų bioproduktų, iš atsinaujinančių išteklių pagaminto nebiologinės ki […]
2) jeigu perdirbant žaliavos partiją gaunama daugiau negu vienos rūšies produkcija, skirta biodegalų, skystųjų bioproduktų, iš atsinaujinančių išteklių pagaminto nebiolog […]
6. Ūkinę veiklą vykdantys asmenys, siekiantys gauti sertifikatą, patvirtinantį biodegalų, skystųjų bioproduktų ar žaliavų biodegalų, skystųjų bioproduktų gamybai atitiktį […]
7. Sertifikavimo įmonė atlieka ūkinę veiklą vykdančių asmenų pateiktos informacijos nepriklausomą auditą ir išduoda sertifikatą arba pateikia motyvuotą atsisakymą jį išdu […]
8. Šio straipsnio 6 ir 7 dalių nuostatos taikomos neatsižvelgiant į tai, ar biodegalai, skystieji bioproduktai, iš atsinaujinančių išteklių pagamintas nebiologinės kilmės […]
9. Ūkinę veiklą vykdantys asmenys, biodegalų, skystųjų bioproduktų tiekėjai savo interneto svetainėse skelbia aktualią informaciją apie tiekiamų biodegalų ir skystųjų bio […]
10. Vyriausybės įgaliota institucija kiekvienais metais teikia Europos Komisijai suvestinę informaciją apie tai, kaip ūkinės veiklos vykdytojai užtikrina atitiktį šio įst […]
11. Jeigu ūkinę veiklą vykdantis asmuo pateikia įrodymų ar duomenų, gautų pagal Europos Komisijos sprendimu pripažintą savanorišką schemą ar pagal Europos Sąjungos su užs […]
12. Vyriausybės ar jos įgaliotos institucijos paskirtos įstaigos prašymu sertifikavimo įmonės privalo pateikti nepriklausomo audito ataskaitą ir informaciją, kuria remian […]
13. Apskaičiuojant šio straipsnio 1 dalies 1 punkte nurodytą rodiklį, vertinant energijos gamintojų atitiktį įpareigojimams naudoti atsinaujinančių išteklių energiją ir t […]
14. Šio įstatymo 38 straipsnio 2, 4, 5, 7, 8, 9, 10, 11 ir 12 dalyse nustatyti tvarumo ir išmetamųjų šiltnamio efektą sukeliančių dujų kiekio sumažėjimo kriterijai taikom […]
15. Biodegalai ir skystieji bioproduktai, pagaminti iš atliekų ir liekanų, susidariusių ne miško žemėje, bet žemės ūkio paskirties žemėje, įvertinami apskaičiuojant šio į […]

### x295c18462a7
Tool says: a time limit has passed.
Details: terminas 2018-12-24 ankstesnis už priėmimo datą 2020-04-28 | limit: 2018-12-24, adopted: 2020-04-28
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS ATSINAUJINANČIŲ IŠTEKLIŲ ENERGETIKOS ĮSTATYMO NR. XI-1375 1, 2, 3, 4, 5, 6, 11, 13, 14, 16, 17, 20, 20^1, 22, 25, 28, 29, 35, 37, 38, 39, 46, 48, 49, 55, 58, 59, 60, 61, 62, 63, 6

---

## Lietuvos Respublikos valstybės iždo įstatymas
Citing article, whole:
1 straipsnis. Įstatymo paskirtis ir taikymas
1. Šis įstatymas nustato Lietuvos Respublikos valstybės iždo turinį, valstybės ižde esančių sąskaitų tvarkymo, šiose sąskaitose esančių lėšų naudojimo, įmokų į sąskaitas, atidarytas valstybės ižde, mokėjimo ir išmokų iš jų atlikimo tvarką, valstybės iždo paskirtį, valdymą, funkcijas ir jų įgyvendinimą, valstybės pinigų fondų steigimą, Rezervinio (stabilizavimo) fondo paskirtį, valstybės piniginių išteklių laikino naudojimo tvarką.
>>> 2. Šiuo įstatymu privalo vadovautis biudžetinės įstaigos, išskyrus biudžetines įstaigas, kurių savininkė yra savivaldybė, viešosios įstaigos, kurių savininkė arba dalininkė, turinti daugiau kaip pusę balsų visuotiniame dalininkų susirinkime, yra valstybė, valstybės įsteigtos ir valstybės valdomos finansų įstaigos, kuriose valstybė turi įstatinio kapitalo ir (ar) balsavimo teisių dalį, suteikiančią teisę kontroliuoti finansų įstaigos veiklą, kiek tai susiję su skatinamųjų finansinių priemonių ir fondų fondų lėšų valdymu, ir subjektai, kaupiantys ir (ar) naudojantys valstybės pinigų fondų lėšas (toliau kartu – įstaigos).
3. Šio įstatymo nuostatos taikomos Valstybinio socialinio draudimo fondo, Socialinio draudimo rezervinio fondo, Privalomojo sveikatos draudimo fondo ir jo rezervo, Garantinio, Ilgalaikio darbo išmokų, Pensijų anuitetų fondų lėšoms, kurios laikomos valstybės ižde atidarytose įstaigų tvarkomose sąskaitose ir (ar), kaip nustatyta šio įstatymo 3 straipsnio 4 dalyje, finansų įstaigose.
4. Šio įstatymo nuostatos netaikomos savivaldybėms, iš savivaldybių biudžetų išlaikomoms biudžetinėms įstaigoms ir savivaldybių įsteigtiems pinigų fondams, viešosioms įstaigoms, kurių savininkė arba dalininkė, turinti daugiau kaip pusę balsų visuotiniame dalininkų susirinkime, yra savivaldybė, taip pat valstybinėms aukštosioms mokykloms, tačiau šie subjektai prireikus turi teisę Lietuvos Respublikos finansų ministro nustatyta tvarka atsidaryti valstybės ižde sąskaitas, kurioms būtų taikomos šio įstatymo nuostatos, susijusios su įstaigų tvarkomomis sąskaitomis.

### c2f3d9085fba
Tool says: the same word twice.
Details: 
Adopted / register number of the citing law: Lietuvos Respublikos valstybės iždo įstatymas

---

## LIETUVOS RESPUBLIKOS IŠMOKŲ VAIKAMS ĮSTATYMO NR. I-621 2, 3, 4, 6, 9, 11, 12, 14, 16, 17, 18, 21 STRAIPSNIŲ, II SKYRIAUS PAVADINIMO IR PRIEDO PAKEITIMO ĮSTATYMA
Citing article, whole:
5 straipsnis. 6 straipsnio pakeitimas
1. Pakeisti 6 straipsnio 1 dalį ir ją išdėstyti taip:
„1. Kiekvienam vaikui nuo gimimo dienos iki 18 metų arba iki nepilnametis vaikas pripažįstamas emancipuotu ar sudaro santuoką ir emancipuotam ar susituokusiam nepilnamečiam vaikui arba vyresniam kaip 18 metų asmeniui, jeigu jie mokosi pagal bendrojo ugdymo programą (įskaitant asmenis, kurių mokymą pagal bendrojo ugdymo programą ir pagal bendrojo ugdymo programą kartu su profesinio mokymo programa vykdo profesinio mokymo teikėjai, iki šie asmenys baigs bendrojo ugdymo programą, taip pat asmenis akademinių atostogų, suteiktų dėl ligos arba nėštumo ir gimdymo ar atostogų vaikui prižiūrėti, laikotarpiu), bet ne ilgiau, iki jiems sukaks 23 metai, skiriama ir mokama 1,75 bazinės socialinės išmokos dydžio išmoka per mėnesį.“
2. Pakeisti 6 straipsnio 2 dalį ir ją išdėstyti taip:
„2. Papildomai išmoka vaikui už tą patį vaiką skiriama ir mokama tik pagal vieną iš šios dalies punktų:
1) kiekvienam bendrai gyvenančių asmenų arba globėjo (rūpintojo), išskyrus asmenis, kurie augina ir (ar) globoja tris ar daugiau vaikų, auginamam ir (ar) globojamam vaikui, kuriam globa (rūpyba) nustatyta šeimoje, jeigu vidutinės bendrai gyvenančių asmenų arba globėjo (rūpintojo) ir su juo bendrai gyvenančių asmenų pajamos, nustatytos Piniginės socialinės paramos nepasiturintiems gyventojams įstatymo 17 straipsnio 1 dalyje, vienam asmeniui per mėnesį yra mažesnės negu 2 valstybės remiamų pajamų dydžiai. Papildomai išmoka vaikui skiriama ir mokama ir tais atvejais, kai bendrai gyvenantiems asmenims paskirta socialinė parama mokiniams pagal Lietuvos Respublikos socialinės paramos mokiniams įstatymą vertinant gaunamas pajamas, jeigu vidutinės bendrai gyvenančių asmenų pajamos, nustatytos Piniginės socialinės paramos nepasiturintiems gyventojams įstatymo 17 straipsnio 1 dalyje, vienam asmeniui per mėnesį viršija 2 valstybės remiamų pajamų dydžius. Vaikui nuo gimimo dienos iki 18 metų arba iki nepilnametis vaikas pripažįstamas emancipuotu ar sudaro santuoką ir vyresniam kaip 18 metų asmeniui, jeigu jis mokosi pagal bendrojo ugdymo programą (įskaitant asmenis, kurių mokymą pagal bendrojo ugdymo programą ir pagal bendrojo ugdymo programą kartu su profesinio mokymo programa vykdo profesinio mokymo teikėjai, iki šie asmenys baigs bendrojo ugdymo programą, taip pat asmenis akademinių atostogų, suteiktų dėl ligos arba nėštumo ir gimdymo, laikotarpiu), bet ne ilgiau, iki jam sukaks 23 metai, skiriama ir mokama 1,03 bazinės socialinės išmokos dydžio išmoka per mėnesį;
2) kiekvienam bendrai gyvenančių asmenų arba globėjo (rūpintojo), kurie augina ir (ar) globoja tris ar daugiau vaikų, auginamam ir (ar) globojamam vaikui, kuriam globa (rūpyba) nustatyta šeimoje. Vaikui nuo gimimo dienos iki 18 metų arba iki nepilnametis vaikas pripažįstamas emancipuotu ar sudaro santuoką ir vyresniam kaip 18 metų asmeniui, jeigu jis mokosi pagal bendrojo ugdymo programą (įskaitant asmenis, kurių mokymą pagal bendrojo ugdymo programą ir pagal bendrojo ugdymo programą kartu su profesinio mokymo programa vykdo profesinio mokymo teikėjai, iki šie asmenys baigs bendrojo ugdymo programą, taip pat asmenis akademinių atostogų, suteiktų dėl ligos arba nėštumo ir gimdymo, laikotarpiu), bet ne ilgiau, iki jam sukaks 23 metai, skiriama ir mokama 1,03 bazinės socialinės išmokos dydžio išmoka per mėnesį;
>>> 3) kiekvienam vaikui (asmeniui) su negalia, kuriam nustatytas neįgalumo lygis arba 55 procentų ar mažesnis dalyvumo lygis (iki 2023 m. gruodžio 31 d. – darbingumo lygis). Vaikui su negalia nuo gimimo dienos iki 18 metų arba iki nepilnametis vaikas su negalia pripažįstamas emancipuotu ar sudaro santuoką ir emancipuotam ar susituokusiam nepilnamečiam vaikui arba vyresniam kaip 18 metų asmeniui su negalia, jeigu jie mokosi pagal bendrojo ugdymo programą (įskaitant asmenis, kurių mokymą pagal bendrojo ugdymo programą ir pagal bendrojo ugdymo programą kartu su profesinio mokymo programa vykdo profesinio mokymo teikėjai, iki šie asmenys baigs bendrojo ugdymo programą, taip pat asmenis akademinių atostogų, suteiktų dėl ligos arba nėštumo ir gimdymo ar atostogų vaikui prižiūrėti, laikotarpiu), nustatytam neįgalumo lygio arba 55 procentų ar mažesnio dalyvumo lygio (iki 2023 m. gruodžio 31 d. – darbingumo lygio) terminui, bet ne ilgiau, iki jiems sukaks 23 metai, skiriama ir mokama 1,03 bazinės socialinės išmokos dydžio išmoka per mėnesį.“

### x5382861705b
Tool says: a time limit has passed.
Details: terminas 2023-12-31 ankstesnis už priėmimo datą 2025-12-09 | limit: 2023-12-31, adopted: 2025-12-09
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS IŠMOKŲ VAIKAMS ĮSTATYMO NR. I-621 2, 3, 4, 6, 9, 11, 12, 14, 16, 17, 18, 21 STRAIPSNIŲ, II SKYRIAUS PAVADINIMO IR PRIEDO PAKEITIMO ĮSTATYMAS

### x85d2e81310e
Tool says: a time limit has passed.
Details: terminas 2023-12-31 ankstesnis už priėmimo datą 2025-12-09 | limit: 2023-12-31, adopted: 2025-12-09
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS IŠMOKŲ VAIKAMS ĮSTATYMO NR. I-621 2, 3, 4, 6, 9, 11, 12, 14, 16, 17, 18, 21 STRAIPSNIŲ, II SKYRIAUS PAVADINIMO IR PRIEDO PAKEITIMO ĮSTATYMAS

---

## Lietuvos Respublikos valstybinių pensijų įstatymas
Citing article, long: the part in question whole, the rest shortened:
22 straipsnis. Pirmojo ir antrojo laipsnių valstybinių pensijų, nukentėjusiųjų asmenų valstybinių pensijų, Respublikos Prezidento sutuoktinio valstybinių pensijų skyrimo ir mokėjimo terminai
>>> 1. Pirmojo ir antrojo laipsnių valstybinės pensijos, nukentėjusiųjų asmenų valstybinės pensijos, Respublikos Prezidento sutuoktinio valstybinės pensijos skiriamos ir mokamos nuo teisės į tam tikrą valstybinę pensiją atsiradimo dienos, tačiau ne daugiau kaip už 12 mėnesių iki prašymo skirti šią valstybinę pensiją ir visų reikiamų dokumentų gavimo pensijas skiriančioje ir mokančioje institucijoje ar įstaigoje dienos, išskyrus šio straipsnio [[4 dalyje]] nustatytą atvejį.
2. Teisės į pirmojo ir antrojo laipsnių valstybines pensijas, nukentėjusiųjų asmenų valstybines pensijas, Respublikos Prezidento sutuoktinio valstybines pensijas atsiradi […]
3. Dėl pirmojo ir antrojo laipsnių valstybinių pensijų, nukentėjusiųjų asmenų valstybinių pensijų, Respublikos Prezidento sutuoktinio valstybinių pensijų skyrimo asmenys  […]
4. Pirmojo ir antrojo laipsnių valstybinės pensijos, nukentėjusiųjų asmenų valstybinės pensijos, Respublikos Prezidento sutuoktinio valstybinės pensijos, laiku nepaskirto […]
5. Pirmojo ir antrojo laipsnių valstybinės pensijos, nukentėjusiųjų asmenų valstybinės pensijos, Respublikos Prezidento sutuoktinio valstybinės pensijos, išskyrus pirmojo […]
6. Šio įstatymo 13 straipsnio 6 ir 7 dalyse nustatytais atvejais, kai pasikeičia nukentėjusiųjų asmenų valstybinių pensijų gavėjų netekto dalyvumo procentai (iki 2023 m.  […]
7. Šio įstatymo 9 straipsnio 9 dalyje nustatytu atveju valstybinė našlaičių pensija perskaičiuojama nuo mėnesio, einančio po to kalendorinio mėnesio, kurį gautas naujas p […]
8. Mirus pirmojo ar antrojo laipsnio valstybinės pensijos, valstybinės našlių pensijos, valstybinės našlaičių pensijos, nukentėjusiųjų asmenų valstybinės pensijos, nukent […]
9. Jeigu paaiškėja, kad pirmojo ar antrojo laipsnio valstybinės pensijos, valstybinės našlių pensijos, valstybinės našlaičių pensijos, nukentėjusiųjų asmenų valstybinės p […]

### cdf1584c7106
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 22 str. 1 d. siunčia į 22 str. 4 d., o 22 str. 4 d. ( valstybinių pensijų įstatymas) siunčia atgal į 22 str. 1 d.
Reference: „4 dalyje“ at 22 str. 1 d.
The other provision (22 str. 4 d.): Pirmojo ir antrojo laipsnių valstybinės pensijos, nukentėjusiųjų asmenų valstybinės pensijos, Respublikos Prezidento sutuoktinio valstybinės pensijos, laiku nepaskirtos ir (ar) neišmokėtos dėl pensijas skiriančios ir mokančios valstybės institucijos ar įstaigos kaltės, asmeniui išmokamos už visą pavėluotą laikotarpį, neapsiribojant šio straipsnio 1 dalyje nustatytu terminu, jeigu šis asmuo visą šį laikotarpį turėjo teisę į šią pensiją ir atitiko jos skyrimo ir mokėjimo sąlygas.
Adopted / register number of the citing law: Lietuvos Respublikos valstybinių pensijų įstatymas

---

## Lietuvos Respublikos prokuratūros įstatymas
Citing article, whole:
4 straipsnis. Prokuratūros sąveika su kitomis valstybės institucijomis
1. Prokuratūros veiklos prioritetus nustato ir prokuratūros parlamentinę ne proceso veiklos kontrolę atlieka Lietuvos Respublikos Seimas (toliau – Seimas) Seimo statuto nustatyta tvarka.
2. Prokurorų proceso veiklą kontroliuoja aukštesnysis prokuroras ir teismas. Aukštesnysis prokuroras ir teismas nustato prokurorų padarytus proceso įstatymų pažeidimus ir panaikina neteisėtus sprendimus.
3. Už prokuratūros veiklą generalinis prokuroras atsiskaito Respublikos Prezidentui ir Seimui. Seimui atsiskaitoma teikiant metinę Prokuratūros veiklos ataskaitą, kuri taip pat skelbiama prokuratūros interneto svetainėje.
4. Lietuvos Respublikos Vyriausybė (toliau – Vyriausybė), garantuodama valstybės saugumą ir viešąją tvarką, savo veiksmus koordinuoja su generaliniu prokuroru.
>>> 5. Generalinis prokuroras apie prokuratūros ne proceso veiklą teikia informaciją Vyriausybei.
6. Generalinės prokuratūros, teritorinių prokuratūrų ūkinę ir finansinę veiklą kontroliuoja Valstybės kontrolė ir kitos įgaliotos valstybės institucijos.

### beaa54b12db2
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos generalinis prokuroras“, kuri paskutinį teisės aktą registre priėmė 2013-11-13
Register: „Lietuvos Respublikos generalinis prokuroras“ adopted 82 acts, the first 1999-12-29, the last 2013-11-13.
Adopted / register number of the citing law: Lietuvos Respublikos prokuratūros įstatymas
