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

## Lietuvos Respublikos akcinių bendrovių įstatymas
Citing article, long: the part in question whole, the rest shortened:
78 straipsnis. Baigiamosios nuostatos
1. Šio Įstatymo 16 straipsnio 1 dalies 6 punkto, 20 straipsnio 1 dalies 6 punkto, 22 straipsnio 3 ir 4 dalių, 26^1, 26^2 straipsnių, 28 straipsnio 1 dalies 14 punkto, 30^ […]
2. Jeigu akcinės bendrovės išleidžiamų perleidžiamųjų vertybinių popierių ar uždarosios akcinės bendrovės obligacijų bendra pardavimo vertė yra 1 milijonas eurų ir didesn […]
3. Reguliuojamos rinkos operatorius, administruojantis reguliuojamą rinką, reguliuojamos rinkos operatoriai, administruojantys daugiašales prekybos sistemas, taip pat fin […]
4. Bendrovė, išleidusi daugiabalses akcijas ir ketinanti savo akcijas įtraukti į prekybą reguliuojamoje rinkoje, mažų ir vidutinių įmonių augimo rinkoje ar daugiašalėje p […]
1) bendrovės išleistų visų akcijų skaičių ir nurodyti akcijų, įskaitant į prekybą neįtraukiamas akcijas, klases. Taip pat turi būti nurodytos kiekvienos akcijų klasės sut […]
2) akcijų perleidimo apribojimus, taip pat bendrovei žinomus akcininkų tarpusavio susitarimus, galinčius lemti tokius apribojimus;
3) akcijų suteikiamų teisių apribojimus, taip pat bendrovei žinomus akcininkų tarpusavio susitarimus, galinčius lemti tokius apribojimus;
4) bendrovei žinomus akcininkus, kuriems priklausančios daugiabalsės akcijos suteikia daugiau kaip 5 procentus balsų visuotiniame akcininkų susirinkime, ir fizinius ar ju […]
5. Pasikeitus šio straipsnio 4 dalyje nurodytai informacijai, kuri buvo pateikta prospekte, Europos Sąjungos augimo prospekte arba informaciniame dokumente, bendrovė, kur […]
6. Finansų maklerio įmonės ir reguliuojamos rinkos operatoriai, valdantys daugiašales prekybos sistemas, privalo laikytis pagal Direktyvos (ES) 2024/2810 5 straipsnio 5 d […]
>>> 7. Uždarosios akcinės bendrovės, įsteigtos iki 2014 m. sausio 1 d., kuriose yra daugiau negu vienas akcininkas ir kurių akcininkai ar duomenys apie juos nesikeitė nuo 2014 m. sausio 1 d. iki 2014 m. liepos 1 d., šio Įstatymo [[41^1 straipsnio 2 dalies 2–6 punktuose]] nurodytus duomenis apie savo akcininkus Juridinių asmenų dalyvių informacinės sistemos tvarkytojui turi pateikti iki 2014 m. liepos 10 d.
8. Šio Įstatymo nuostatos dėl dividendų už trumpesnį negu finansiniai metai laikotarpį skyrimo netaikomos bankams, kitoms kredito ir finansų įstaigoms, elektroninių pinig […]
9. Jeigu bendrovės steigimo sutartis ar steigimo aktas sudaryti iki 2014 m. gruodžio 31 d., tačiau bendrovei įregistruoti juridinių asmenų registre reikalingus dokumentus […]
10. Jeigu visuotinio akcininkų susirinkimo sprendimas pakeisti bendrovės įstatus priimtas iki 2014 m. gruodžio 31 d., tačiau pakeisti įstatai juridinių asmenų registro tv […]
11. Bendrovių, įsteigtų iki 2014 m. gruodžio 31 d., įstatų keitimą, kai jie keičiami dėl įstatuose nurodyto įstatinio kapitalo dydžio ir akcijų nominalios vertės išraiško […]
12. Nuo 2015 m. sausio 1 d. juridinių asmenų registrui pateikiamuose bendrovių įstatuose įstatinio kapitalo dydis ir akcijų nominali vertė turi būti nurodyti eurais euro  […]
13. Šiame straipsnyje vartojamos sąvokos suprantamos taip, kaip apibrėžiamos Finansinių priemonių rinkų įstatyme, Vertybinių popierių įstatyme.

Cited law (Lietuvos Respublikos akcinių bendrovių įstatymas), 41^1 straipsnis today:
41^1 straipsnis. Juridinių asmenų dalyvių informacinės sistemos duomenys
1. Juridinių asmenų dalyvių informacinės sistemos duomenų tvarkytojui teikiami šie duomenys apie uždarosios akcinės bendrovės akcininkus:
1) duomenys apie akcininką, tapatūs duomenims, nurodytiems šio Įstatymo 7 straipsnio 2^1 dalyje;
2) akcininkui nuosavybės teise priklausančių akcijų skaičius, įskaitant akcijų skaičių pagal klases, jeigu yra skirtingų klasių akcijų, akcijos nominali vertė;
3) akcijų įgijimas, nurodant įgijimo būdą (įsteigus uždarąją akcinę bendrovę, padidinus jos įstatinį kapitalą ar įgijus iš kito asmens) ir įgijimo datą, įskaitant akcijų skaičių pagal klases, jeigu yra skirtingų klasių akcijų;
4) akcijų perleidimas, nurodant perleidimo datą, įskaitant akcijų skaičių pagal klases, jeigu yra skirtingų klasių akcijų;
5) akcijų anuliavimas, nurodant anuliavimo datą, įskaitant akcijų skaičių pagal klases, jeigu yra skirtingų klasių akcijų;
6) akcijų klasės konvertavimas, nurodant konvertavimo datą;
7) akcijų skaičiaus ir akcijos nominalios vertės keitimas nekeičiant įstatinio kapitalo dydžio, nurodant akcijų skaičiaus ir akcijos nominalios vertės keitimo datą.
2. Šio straipsnio 1 dalyje nurodyti duomenys Juridinių asmenų dalyvių informacinės sistemos duomenų tvarkytojui pateikiami Juridinių asmenų dalyvių informacinės sistemos nuostatuose nustatyta tvarka. Uždarąją akcinę bendrovę įregistravus juridinių asmenų registro informacinėje sistemoje, duomenys apie uždarosios akcinės bendrovės akcininkus, parengti steigimo akto ar steigimo sutarties pagrindu, pateikiami Juridinių asmenų dalyvių informacinės sistemos duomenų tvarkytojui ne vėliau kaip per 5 dienas nuo uždarosios akcinės bendrovės įregistravimo juridinių asmenų registro informacinėje sistemoje. Pasikeitus uždarosios akcinės bendrovės akcininkams ar jų duomenims, duomenys apie uždarosios akcinės bendrovės akcininkus Juridinių asmenų dalyvių informacinės sistemos duomenų tvarkytojui pateikiami ne vėliau kaip per 5 dienas nuo dokumentų, kurių pagrindu daromi įrašai uždarosios akcinės bendrovės akcininkų – nematerialių akcijų savininkų – asmeninių vertybinių popierių sąskaitose ar materialių akcijų savininkų registravimo žurnale, gavimo dienos.
3. Už šio straipsnio 1 dalyje nurodytų duomenų pateikimą Juridinių asmenų dalyvių informacinės sistemos duomenų tvarkytojui atsakingas bendrovės vadovas.
4. Ginčus dėl šio straipsnio 1 dalyje nurodytų duomenų ir jų pateikimo Juridinių asmenų dalyvių informacinės sistemos duomenų tvarkytojui sprendžia teismas.
5. Juridinių asmenų dalyvių informacinėje sistemoje kaupiama informacija turintiems teisę ją gauti fiziniams ir juridiniams asmenims teikiama už atlyginimą, išskyrus atvejus, kai ji:
1) teikiama uždarosios akcinės bendrovės akcininkams, kai Juridinių asmenų dalyvių informacinėje sistemoje tvarkomi duomenys apie juos, kartą per kalendorinius metus;
2) perduodama informacinėms sistemoms;
3) teikiama valstybės ir savivaldybių institucijoms ir įstaigoms teisės aktuose nustatytoms funkcijoms atlikti pagal prašymą ir (arba) sutartis;
4) teikiama žurnalistams Lietuvos Respublikos visuomenės informavimo įstatymo nustatytomis sąlygomis.
6. Atlyginimo už informacijos teikimą dydis neturi viršyti Juridinių asmenų dalyvių informacinės sistemos administravimo išlaidų kartu su pagrįsta investicijų grąža.

### 1612c851e0d9
Tool says: the cited place does not exist in the same law.
Details: „41^1 straipsnio 2 dalies 2–6 punktuose“ → Lietuvos Respublikos akcinių bendrovių įstatymas 41^1 str. 2 d. 2 p.
Reference: „41^1 straipsnio 2 dalies 2–6 punktuose“ at 78 str. 7 d.
Adopted / register number of the citing law: Lietuvos Respublikos akcinių bendrovių įstatymas

### e7a6b32df907
Tool says: the cited place does not exist in the same law.
Details: „41^1 straipsnio 2 dalies 2–6 punktuose“ → Lietuvos Respublikos akcinių bendrovių įstatymas 41^1 str. 2 d. 6 p.
Reference: „41^1 straipsnio 2 dalies 2–6 punktuose“ at 78 str. 7 d.
Adopted / register number of the citing law: Lietuvos Respublikos akcinių bendrovių įstatymas

---

## Lietuvos Respublikos civilinio proceso kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo įstatymas. Civilinio proceso kodeksas
Citing article, whole:
13 straipsnis. Teisės aktų pakeitimas ir pripažinimas netekusiais galios
1. Lietuvos Respublikos civilinio proceso kodekso pakeitimo ir papildymo įstatymo (Žin., 2001, Nr. 55-1947) 43 straipsnio 3 dalyje vietoj datos „2002 m. liepos 1 d.“ įrašyti datą „2003 m. sausio 1 d.“ ir šią dalį išdėstyti taip:
„3. Pratęsti Lietuvos Respublikos civilinio proceso kodekso, priimto 1964 m. liepos 7 d. (Žin., 1964, Nr. 19-139), su visais pakeitimais ir papildymais galiojimą iki 2003 m. sausio 1 d.“
2. Įsigaliojus Civilinio proceso kodeksui, netenka galios šie teisės aktai:
1) Lietuvos Respublikos civilinio proceso kodeksas (Žin., 1964, Nr. 19-139; 1966, Nr. 33-238; 1967, Nr. 36-349; 1968, Nr. 9-64; 1970, Nr. 6-37; 1972, Nr. 21-161, Nr. 30-241; 1973, Nr. 31-275; 1975, Nr. 9-72; 1977, Nr. 30-396; 1981, Nr. 16-183, Nr. 21-268, Nr. 28-331; 1982, Nr. 12-100, Nr. 14-128; 1984, Nr. 34-390; 1985, Nr. 7-61, Nr. 8-73; 1986, Nr. 4-32; 1987, Nr. 36-429; 1988, Nr. 4-29, Nr. 17-160; 1989, Nr. 27-330; 1991, Nr. 5-134, Nr. 33-891; 1993, Nr. 6-113, Nr. 54-1051, Nr. 62-1168; 1994, Nr. 43-776, Nr. 51-949, Nr. 58-1131, 1134, Nr. 93-1809; 1995, Nr. 19-435, Nr. 44-1079, Nr. 51-1244, Nr. 55-1353, Nr. 59-1482, Nr. 63-1580, Nr. 104-2325, Nr. 106-2351, 2354, Nr. 107-2397, 2412; 1996, Nr. 4-90, Nr. 16-413, Nr. 41-991, Nr. 67-1602, 1606, Nr. 73-1744, Nr. 110-2506; 1997, Nr. 39-952, Nr. 63-1471, Nr. 64-1496, 1510, Nr. 66-1613, Nr. 99-2503, Nr. 104-2619, 2624, Nr. 108-2730, Nr. 117-3009, Nr. 118-3044; 1998, Nr. 26-673, Nr. 38-1000, Nr. 55-1517, Nr. 66-1911, Nr. 112-3106, Nr. 115-3232; 1999, Nr. 11-242, Nr. 13-312, Nr. 23-648, Nr. 32-901, 904, Nr. 36-1065, 1069, Nr. 43-1360, Nr. 63-2059, Nr. 101-2900, Nr. 113-3287; 2000, Nr. 32-887, Nr. 54-1555, Nr. 56-1641, Nr. 64-1929, Nr. 85-2571, Nr. 89-2746, Nr. 92-2870, Nr. 113-3604; 2001, Nr. 23-763, Nr. 31-1013, Nr. 55-1947);
>>> 2) Lietuvos Respublikos hipotekos įstatymas (Žin., 1992, Nr. 31-951; 1994, Nr. 76-1419; 1996, Nr. 100-2264; 1997, Nr. 63-1468; 1998, Nr. 31-822; 1999, Nr. 101-2901; 2000, Nr. 75-2268, Nr. 85-2586; 2001, Nr. 55-1941);
3) Lietuvos Respublikos kilnojamojo turto įkeitimo įstatymas (Žin., 1997, Nr. 60-1400, Nr. 117-3008; 1998, Nr. 31-821; 1999, Nr. 99-2843; 2001, Nr. 55-1942).
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
RESPUBLIKOS PREZIDENTAS VALDAS ADAMKUS
PATVIRTINTAS
2002 m. vasario 28 d.
įstatymu Nr. IX-743
LIETUVOS RESPUBLIKOS
CIVILINIO PROCESO
KODEKSAS
I dalis
BENDROSIOS NUOSTATOS
I skyrius
Pagrindinės nuostatos

### 0e0043519c6b
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2003-01-01: Lietuvos Respublikos hipotekos įstatymas
Register: the cited law is not in force since 2003-01-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos hipotekos įstatymas; būsena – negalioja; priimtas 1992-10-06; įsigaliojo 1992-10-14; nebegalioja nuo 2003-01-01 (https://e-tar.lt/portal/lt/legalAct/TAR.4E9EEE15278B). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos civilinio proceso kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo įstatymas. Civilinio proceso kodeksas

---

## Lietuvos Respublikos valstybės apdovanojimų įstatymas
Citing article, whole:
44 straipsnis. Įstatymų pripažinimas netekusiais galios
¶1 Pripažinti netekusiais galios:
>>> 1) Lietuvos Respublikos Vyčio Kryžiaus ordino atkūrimo įstatymą (Žin., 1991, Nr. 3-73);
2) Lietuvos Respublikos ordinų, medalių ir kitų pasižymėjimo ženklų įstatymą (Žin., 1991, Nr. 29-787);
3) Lietuvos Respublikos įstatymą „Dėl Sausio 13-osios atminimo medalio įsteigimo ir Lietuvos Respublikos ordinų, medalių ir kitų pasižymėjimo ženklų įstatymo pakeitimo ir papildymo“ (Žin., 1991, Nr. 36-986);
4) Lietuvos Respublikos įstatymą „Dėl Dariaus ir Girėno medalio įsteigimo bei Lietuvos Respublikos ordinų, medalių ir kitų pasižymėjimo ženklų įstatymo pakeitimo ir papildymo“ (Žin., 1993, Nr. 28-638);
5) Lietuvos Respublikos ordinų, medalių ir kitų pasižymėjimo ženklų įstatymo 133 straipsnio papildymo įstatymą (Žin., 1997, Nr. 67-1675);
6) Lietuvos Respublikos ordinų, medalių ir kitų pasižymėjimo ženklų įstatymo 91 straipsnio papildymo įstatymą (Žin., 1998, Nr. 99-2739);
7) Lietuvos Respublikos ordinų, medalių ir kitų pasižymėjimo ženklų įstatymo 95, 96 ir 97 straipsnių pakeitimo įstatymą (Žin., 2000, Nr. 15-383).

### 178f90b40204
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2003-01-16: Lietuvos Respublikos Vyčio Kryžiaus ordino atkūrimo įstatymas
Register: the cited law is not in force since 2003-01-16.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos Vyčio Kryžiaus ordino atkūrimo įstatymas; būsena – negalioja; priimtas 1991-01-15; įsigaliojo 1991-01-15; nebegalioja nuo 2003-01-16 (https://e-tar.lt/portal/lt/legalAct/TAR.B6B2F756131B). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos valstybės apdovanojimų įstatymas

---

## Lietuvos Respublikos aplinkos apsaugos įstatymas
Citing article, whole:
53 straipsnis. Nutarimo skirti ekonominę sankciją vykdymas
¶1 Vykdydamas nutarimą dėl ekonominės sankcijos skyrimo, juridinis asmuo jame nurodytą baudą sumoka į nutarime skirti ekonominę sankciją nurodytą sąskaitą ne vėliau kaip per 3 mėnesius nuo šio nutarimo įsigaliojimo dienos.
>>> ¶2 Jeigu yra pažeidimą padariusio juridinio asmens prašymas, nutarimą skirti ekonominę sankciją priėmęs pareigūnas gali priimti nutarimą pratęsti nutarimo skirti ekonominę sankciją įvykdymo terminą iki vienų metų arba išdėstyti paskirtos baudos mokėjimą vienų metų laikotarpiui, jeigu juridinis asmuo dėl sunkios ekonominės padėties ar kitų svarbių aplinkybių paskirtos baudos negali sumokėti per šio straipsnio [[1 dalyje]] nustatytą terminą.
¶3 Nutarimas skirti ekonominę sankciją yra vykdomasis dokumentas. Jeigu juridinis asmuo, kuriam paskirta ekonominė sankcija, nesumoka baudos per šio straipsnio 1 ar 2 dalyje nustatytus terminus, nutarimas skirti ekonominę sankciją vykdomas Lietuvos Respublikos mokesčių administravimo įstatymo ir Lietuvos Respublikos civilinio proceso kodekso nustatyta tvarka.
4. Neteko galios nuo 2026-06-30

Cited place: in the same article, shown above.

### 7ff2e5ae3189
Tool says: the cited place does not exist in the same law.
Details: „1 dalyje“ → Lietuvos Respublikos aplinkos apsaugos įstatymas 53 str. 1 d.
Reference: „1 dalyje“ at 53 str. 2 d.
Adopted / register number of the citing law: Lietuvos Respublikos aplinkos apsaugos įstatymas

---

## Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymas
Citing article, long: the part in question whole, the rest shortened:
67 straipsnis. Įstatymo įsigaliojimas
1. Šis įstatymas, išskyrus 3, 16, 17, 19, 23, 24, 25, 32, 36, 39, 41, 44, 45, 48, 49 ir 50 straipsnius, įsigalioja nuo paskelbimo leidinyje „Valstybės žinios“ dienos.
>>> 2. Šio įstatymo [[3, 16, 17, 19, 23, 24, 25, 32, 36, 39, 41, 44, 48, 49 ir 50 straipsniai]] įsigalioja 2011 m. gruodžio 31 d.
3. Šio įstatymo 45 straipsnis įsigalioja 2012 m. gruodžio 31 d.
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
RESPUBLIKOS PREZIDENTĖ DALIA GRYBAUSKAITĖ
Lietuvos Respublikos
atsinaujinančių išteklių
energetikos įstatymo
priedas
ĮGYVENDINAMI EUROPOS SĄJUNGOS TEISĖS AKTAI
1. 2009 m. liepos 13 d. Europos Parlamento ir Tarybos direktyva 2009/73/EB dėl gamtinių dujų vidaus rinkos bendrųjų taisyklių, panaikinanti Direktyvą 2003/55/EB.
2. 2014 m. spalio 22 d. Europos Parlamento ir Tarybos direktyva 2014/94/ES dėl alternatyviųjų degalų infrastruktūros diegimo.
3. 2015 m. rugsėjo 9 d. Europos Parlamento ir Tarybos direktyva (ES) 2015/1513, kuria iš dalies keičiamos Direktyva 98/70/EB dėl benzino ir dyzelinių degalų (dyzelino) ko […]
4. 2018 m. gruodžio 11 d. Europos Parlamento ir Tarybos direktyva (ES) 2018/2001 dėl skatinimo naudoti atsinaujinančiųjų išteklių energiją.
5. 2019 m. birželio 5 d. Europos Parlamento ir Tarybos reglamentas (ES) 2019/943 dėl elektros energijos vidaus rinkos.
6. 2019 m. birželio 5 d. Europos Parlamento ir Tarybos direktyva (ES) 2019/944 dėl elektros energijos vidaus rinkos bendrųjų taisyklių, kuria iš dalies keičiama Direktyva […]
7. 2023 m. spalio 18 d. Europos Parlamento ir Tarybos direktyva (ES) 2023/2413, kuria iš dalies keičiami Direktyva (ES) 2018/2001, Reglamentas (ES) 2018/1999 ir Direktyva […]
8. 2024 m. birželio 13 d. Europos Parlamento ir Tarybos direktyva (ES) 2024/1711, kuria dėl Sąjungos elektros energijos rinkos modelio tobulinimo iš dalies keičiamos dire […]
Priedo pakeitimai:
Pakeitimai:
1.
Lietuvos Respublikos Seimas, Įstatymas
ATSINAUJINANČIŲ IŠTEKLIŲ ENERGETIKOS ĮSTATYMO 6, 65 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO ĮSTATYMAS
2.
Lietuvos Respublikos Seimas, Įstatymas
ATSINAUJINANČIŲ IŠTEKLIŲ ENERGETIKOS ĮSTATYMO 16 STRAIPSNIO PAKEITIMO ĮSTATYMAS
Šis įstatymas įsigalioja 2012-07-01.
3.
Lietuvos Respublikos Seimas, Įstatymas
ATSINAUJINANČIŲ IŠTEKLIŲ ENERGETIKOS ĮSTATYMO 2, 11, 13, 14, 16, 20, 21 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO ĮSTATYMAS
Šio įstatymo 5 straipsnio 2 dalis įsigalioja 2013 m. kovo 1 d.
4.
Lietuvos Respublikos Seimas, Įstatymas
ATSINAUJINANČIŲ IŠTEKLIŲ ENERGETIKOS ĮSTATYMO 20 STRAIPSNIO PAKEITIMO IR PAPILDYMO ĮSTATYMAS
Šis įstatymas, išskyrus šio straipsnio 2 dalį, įsigalioja 2013 m. liepos 1 d.
5.
Lietuvos Respublikos Seimas, Įstatymas
ATSINAUJINANČIŲ IŠTEKLIŲ ENERGETIKOS ĮSTATYMO 5, 12, 13, 36, 40, 41, 42, 57 IR 58 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Šio įstatymo 6 straipsnis įsigalioja 2014 m. sausio 1 d.
6.
Lietuvos Respublikos Seimas, Įstatymas
LIETUVOS RESPUBLIKOS ATSINAUJINANČIŲ IŠTEKLIŲ ENERGETIKOS ĮSTATYMO NR. XI-1375 49 IR 51 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Šis įstatymas, išskyrus šio straipsnio 2 dalį, įsigalioja 2014 m. liepos 1 d.
7.
Lietuvos Respublikos Seimas, Įstatymas
LIETUVOS RESPUBLIKOS ATSINAUJINANČIŲ IŠTEKLIŲ ENERGETIKOS ĮSTATYMO NR. XI-1375 49 STRAIPSNIO PAKEITIMO ĮSTATYMAS
Pakeitimai:
1.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 15 ir 49 straipsnių pakeitimo įstatymas
2.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 39 straipsnio pakeitimo įstatymas
3.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 20 straipsnio pakeitimo įstatymas
4.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 6, 13, 14, 15, 16 ir 22 straipsnių pakeitimo įstatymas
5.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 20 straipsnio pakeitimo įstatymas
6.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 2, 4, 6, 11, 20, 46 straipsnių pakeitimo ir Įstatymo papildymo 11-1 straipsniu įstatymas
7.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 1, 2, 6, 38, 58 straipsnių ir priedo pakeitimo įstatymas
8.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 2, 3, 5, 6, 11, 13, 14, 15, 17, 18, 19, 20, 21, 30, 40, 41, 42, 49, 54, 56, 58, 65 straipsn […]
9.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 2, 5, 13, 16 ir 22 straipsnių pakeitimo įstatymas
10.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 20 straipsnio pakeitimo ir Įstatymo papildymo 20-1 straipsniu įstatymas
11.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 22 ir 51 straipsnių pakeitimo įstatymas
12.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 1, 2, 3, 5, 11, 13, 14, 17, 20, 20-1, 21 straipsnių pakeitimo, Įstatymo papildymo 63-1 stra […]
13.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 5, 8, 10, 26, 28, 29, 36, 37, 39, 54, 57 straipsnių pakeitimo ir aštuntojo skirsnio pripaži […]
14.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 13, 14, 20 ir 20-1 straipsnių pakeitimo įstatymas
15.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 49 ir 51 straipsnių pakeitimo įstatymas
16.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 1, 2, 3, 4, 5, 6, 11, 13, 14, 16, 17, 20, 20-1, 22, 25, 28, 29, 35, 37, 38, 39, 46, 48, 49, […]
17.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 2, 4, 5, 6, 13, 20, 20-1, 22, 50, 51 ir 52 straipsnių pakeitimo įstatymas
18.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 20-1 straipsnio pakeitimo įstatymas
19.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 2, 4, 5, 6, 7, 9, 11, 12, 32, 35, 37, 51 straipsnių pakeitimo ir 8, 36, 39 straipsnių pripa […]
20.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 2, 3, 11, 14, 20, 20-2, 22, 52 straipsnių ir priedo pakeitimo įstatymas
21.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 1, 2, 3, 5, 11, 13, 14, 16, 18, 20, 20-1, 21, 22, 23, 26, 29, 49, 50, 55, 56, 57, 63 straip […]
22.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 1, 2, 3, 5, 11, 13, 14, 16, 18, 20, 20-1, 21, 22, 23, 26, 29, 49, 50, 55, 56, 57, 63 straip […]
23.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 2, 3, 5, 6, 11, 13, 14, 20-1, 20-2, 22, 30, 32, 48, 49, 51 straipsnių pakeitimo ir Įstatymo […]
24.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 1, 2, 3, 5, 11, 13, 14, 16, 18, 20, 20-1, 21, 22, 23, 26, 29, 49, 50, 55, 56, 57, 63 straip […]
25.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 2, 3, 5, 6, 11, 13, 14, 20-1, 20-2, 22, 30, 32, 48, 49, 51 straipsnių pakeitimo ir Įstatymo […]
26.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 5 straipsnio pakeitimo ir įstatymo papildymo 22-1 straipsniu įstatymas
27.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 2 straipsnio pakeitimo ir Įstatymo papildymo septintuoju-1 skirsniu įstatymas
28.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 1, 2, 5, 11, 13, 14, 20-1, 20-2, 22, 22-1, 26, 49, 64 straipsnių pakeitimo ir Įstatymo papi […]
29.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 2, 3, 5, 6, 11, 13, 14, 20-1, 20-2, 22, 30, 32, 48, 49, 51 straipsnių pakeitimo ir Įstatymo […]
30.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 22 straipsnio pakeitimo įstatymas
31.
Lietuvos Respublikos Konstitucinis Teismas, Nutarimas
Nr. KT7-N1/2025, 2025-01-23, paskelbta TAR 2025-01-23, i. k. 2025-00899
Dėl Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo 64 straipsnio (2023 m. gruodžio 19 d. redakcija) 8 dalies atitikties Lietuvos Respublikos Konstituc […]
32.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 3, 22 ir 22-1 straipsnių pakeitimo įstatymas
33.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 1, 2, 3, 5, 6, 7, 11, 12, 13-1, 14, 14-1, 15-1, 16, 19, 20, 20-1, 20-2, 22, 22-1, 23, 28, 2 […]
34.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 2, 3, 5, 6, 11, 13, 14, 20-1, 20-2, 22, 30, 32, 48, 49, 51 straipsnių pakeitimo ir Įstatymo […]
35.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 13-1 ir 22 straipsnių pakeitimo įstatymas
36.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 1, 2, 3, 5, 6, 7, 11, 12, 13-1, 14, 14-1, 15-1, 16, 19, 20, 20-1, 20-2, 22, 22-1, 23, 28, 2 […]
37.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 20-1 ir 20-4 straipsnių pakeitimo įstatymas
38.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 13-1 ir 20-2 straipsnių pakeitimo įstatymas

Cited law (Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymas): there is no heading „41 straipsnis“ in the law today.
Straipsnio „41 straipsnis“ antraštės puslapyje NĖRA. Gretimi rasti straipsniai: - (iš viso antraščių: 84).

### 55c1a9e4a21a
Tool says: the cited place of the same law has been repealed.
Details: „3, 16, 17, 19, 23, 24, 25, 32, 36, 39, 41, 44, 48, 49 ir 50 straipsniai“ → Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymas 41
Reference: „3, 16, 17, 19, 23, 24, 25, 32, 36, 39, 41, 44, 48, 49 ir 50 straipsniai“ at 67 str. 2 d.
COMPLETE list of the article numbers printed on the official page of the cited law (84), read to the end; 41 is not among them: 1, 1^1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 11^1, 12, 13, 13^1, 14, 14^1, 15, 15^1, 16, 17, 18, 19, 20, 20^1, 20^2, 20^3, 20^4, 21, 22, 22^1, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 39^1, 39^2, 39^3, 39^4, 39^5, 39^6, 39^7, 44, 45, 46, 47, 48, 48^1, 48^2, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 58^1, 59, 60, 61, 62, 63, 63^1, 64, 65, 66, 67
The official page marks 41 as repealed from 2019-06-01.
Adopted / register number of the citing law: Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymas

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
>>> 1) už piktnaudžiavimą oficialiais įgaliojimais (Baudžiamojo kodekso [[74^2 straipsnis]]); susisiekimo kelių ir transporto priemonių sugadinimą (Baudžiamojo kodekso [[85 straipsnis]]); tyčinį nužudymą (Baudžiamojo kodekso 104 straipsnis); motinos tyčinį nužudymą savo naujagimio (Baudžiamojo kodekso 106 straipsnis); tyčinį sunkų kūno sužalojimą, užkrėtimą liga ar kitokį susargdinimą (Baudžiamojo kodekso 111 straipsnis); išžaginimą (Baudžiamojo kodekso 118 straipsnio 1 ir 2 dalys); chuliganizmą (Baudžiamojo kodekso 225 straipsnio 2 ir 3 dalys); neteisėtą psichotropinių ar narkotinių medžiagų gaminimą, įsigijimą, laikymą, gabenimą, siuntimą, pardavimą ar kitokį platinimą (Baudžiamojo kodekso 232^1 straipsnio 2 dalis); neteisėtą šaunamojo ginklo, šaudmenų, sprogmenų ir sprogstamųjų medžiagų nešiojimą, laikymą, įsigijimą, gaminimą ir realizavimą (Baudžiamojo kodekso 234 straipsnio 2 dalis); transporto priemones vairuojančių asmenų pažeidimą eismo saugumo ar transporto priemonių eksploatavimo taisyklių (Baudžiamojo kodekso 246 straipsnio 4 ir 5 dalys); vagystę (Baudžiamojo kodekso 271 straipsnio 2, 3 ir 4 dalys); plėšimą (Baudžiamojo kodekso 272 straipsnio 1 dalis); turto prievartavimą (Baudžiamojo kodekso 273 straipsnio 1 dalis); sukčiavimą (Baudžiamojo kodekso 274 straipsnio 1 dalis); tarnybos įgaliojimų viršijimą (Baudžiamojo kodekso 287 straipsnis); poveikį liudytojui, nukentėjusiajam, ekspertui, specialistui, revizoriui ar vertėjui (Baudžiamojo kodekso 297 straipsnis); kišimąsi į kvotėjo, tardytojo, prokuroro, teisėjo ar teismo antstolio veiklą (Baudžiamojo kodekso 298 straipsnio 3 dalis); kontrabandą (Baudžiamojo kodekso 312 straipsnio 1 ir 2 dalys); pinigų plovimą (Baudžiamojo kodekso [[326 straipsnis]]); netikrų pinigų ar vertybinių popierių pagaminimą, laikymą arba paleidimą apyvarton (Baudžiamojo kodekso [[327 straipsnis]]); operacijų su pinigais ar vertybiniais popieriais norminių aktų pažeidimą (Baudžiamojo kodekso [[329 straipsnis]]);
>>> 2) už neteisėtą užsieniečių gabenimą per Lietuvos Respublikos valstybės sieną arba neteisėtai valstybės sieną perėjusių užsieniečių gabenimą Lietuvos Respublikos teritorijoje (Baudžiamojo kodekso 82^1 straipsnio 2 dalis); išžaginimą (Baudžiamojo kodekso [[118 straipsnio 3 dalis]]); įkaitų paėmimą (Baudžiamojo kodekso [[131^1 straipsnio 1 dalis]]); prekybą žmonėmis (Baudžiamojo kodekso [[131^3 straipsnio 1 dalis]]); nusikalstamą susivienijimą (Baudžiamojo kodekso 227^1 straipsnio 1 dalis); žmogaus terorizavimą (Baudžiamojo kodekso 227^2 straipsnis); teroro aktą (Baudžiamojo kodekso 227^3 straipsnio 1 ir 2 dalys); neteisėtą psichotropinių ar narkotinių medžiagų gaminimą, įsigijimą, laikymą, gabenimą, siuntimą, pardavimą ar kitokį platinimą (Baudžiamojo kodekso 232^1 straipsnio 3 dalis); psichotropinių ar narkotinių medžiagų grobimą (Baudžiamojo kodekso 232^2 straipsnio 1 ir 2 dalys); šaunamojo ginklo, šaudmenų, sprogmenų ar sprogstamųjų medžiagų grobimą (Baudžiamojo kodekso 234^1 straipsnis); orlaivio nuvarymą (Baudžiamojo kodekso 249^2 straipsnio 1 dalis); plėšimą (Baudžiamojo kodekso 272 straipsnio 2 dalis); turto prievartavimą (Baudžiamojo kodekso 273 straipsnio 2 dalis); sukčiavimą (Baudžiamojo kodekso 274 straipsnio 2 dalis); turto pasisavinimą arba iššvaistymą (Baudžiamojo kodekso 275 straipsnio 3 dalis); turto sunaikinimą ar sužalojimą tyčia (Baudžiamojo kodekso 278 straipsnio 2 dalis); kyšio priėmimą (Baudžiamojo kodekso 282 straipsnio 1 dalis).

### c6792bf4ec8f
Tool says: the reference is older than the law that has this title today.
Details: „326 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „326 straipsnis“ at 3 str. 3 d. 1 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos akto

### 6eaaff1fd494
Tool says: the reference is older than the law that has this title today.
Details: „327 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „327 straipsnis“ at 3 str. 3 d. 1 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos akto

### 518353d5fa10
Tool says: the reference is older than the law that has this title today.
Details: „329 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „329 straipsnis“ at 3 str. 3 d. 1 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos akto

### 00d5ae50cae9
Tool says: the reference is older than the law that has this title today.
Details: „74^2 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „74^2 straipsnis“ at 3 str. 3 d. 1 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos akto

### 006ba746b2f5
Tool says: the reference is older than the law that has this title today.
Details: „85 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „85 straipsnis“ at 3 str. 3 d. 1 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos akto

### 4b826606d216
Tool says: the reference is older than the law that has this title today.
Details: „118 straipsnio 3 dalis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „118 straipsnio 3 dalis“ at 3 str. 3 d. 2 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos akto

### ebc9b92bad9b
Tool says: the reference is older than the law that has this title today.
Details: „131^1 straipsnio 1 dalis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „131^1 straipsnio 1 dalis“ at 3 str. 3 d. 2 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos akto

### 70ebb3a329eb
Tool says: the reference is older than the law that has this title today.
Details: „131^3 straipsnio 1 dalis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „131^3 straipsnio 1 dalis“ at 3 str. 3 d. 2 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos akto

---

## Lietuvos Respublikos įstatymas dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos dešimties metų sukaktį
Citing article, whole:
8 straipsnis. Nusikaltimai, už kuriuos nuteistiems asmenims amnestija netaikoma
>>> ¶1 Amnestija netaikoma asmenims, nuteistiems už: genocidą pagal Įstatymą „Dėl atsakomybės už Lietuvos gyventojų genocidą“ (nuteistiems iki Baudžiamojo kodekso 71 straipsnio įsigaliojimo), itin pavojingus valstybinius nusikaltimus (Baudžiamojo kodekso 62–71 straipsniai); banditizmą (Baudžiamojo kodekso 75 straipsnis); masines riaušes (Baudžiamojo kodekso 78 straipsnis); neteisėto užsieniečių gabenimo per Lietuvos Respublikos valstybės sieną arba neteisėtai valstybės sieną perėjusių užsieniečių slėpimo ar gabenimo Lietuvos Respublikoje organizavimą (Baudžiamojo kodekso 82^1 straipsnio 3 dalis); susisiekimo kelių ir transporto priemonių sugadinimą (Baudžiamojo kodekso 85 straipsnio 2 ir 3 dalys); tyčinį nužudymą (Baudžiamojo kodekso 104 straipsnis); tyčinį nužudymą sunkinančiomis aplinkybėmis (Baudžiamojo kodekso 105 straipsnis); išžaginimą (Baudžiamojo kodekso 118 straipsnio 2 ir 4 dalys); įkaitų paėmimą (Baudžiamojo kodekso 131^1 straipsnio 2 dalis); prekybą žmonėmis (Baudžiamojo kodekso 131^3 straipsnis); kėsinimąsi į policininko ar policijos rėmėjo gyvybę (Baudžiamojo kodekso 203^1 straipsnis); nusikalstamą susivienijimą (Baudžiamojo kodekso 227^1 straipsnio 2 dalis); teroro aktą (Baudžiamojo kodekso 227^3 straipsnis); neteisėtą stipriai veikiančių ar nuodingųjų medžiagų gaminimą arba realizavimą (Baudžiamojo kodekso 232 straipsnio 2 dalis); neteisėtą psichotropinių ar narkotinių medžiagų gaminimą, įsigijimą, laikymą, gabenimą, siuntimą, pardavimą ar kitokį platinimą (Baudžiamojo kodekso 232^1 straipsnio 4 ir 5 dalys); psichotropinių ar narkotinių medžiagų grobimą (Baudžiamojo kodekso 232^2 straipsnio 2 ir 3 dalys); lenkimą vartoti psichotropines ar narkotines medžiagas (Baudžiamojo kodekso 232^5 straipsnio 2 ir 3 dalys); radioaktyviųjų medžiagų grobimą (Baudžiamojo kodekso 234^2 straipsnis); nusikalstamų grupių ginklavimą (Baudžiamojo kodekso [[234^4 straipsnis]]); orlaivio nuvarymą (Baudžiamojo kodekso 249^2 straipsnis); plėšimą (Baudžiamojo kodekso 272 straipsnio 2 ir 3 dalys); turto prievartavimą (Baudžiamojo kodekso 273 straipsnio 3 dalis); kyšio priėmimą (Baudžiamojo kodekso 282 straipsnio 3 dalis); kontrabandą (Baudžiamojo kodekso 312 straipsnio 3 dalis); karo nusikaltimus (Baudžiamojo kodekso 333–339 straipsniai).

### 399ebeb4eb43
Tool says: the reference is older than the law that has this title today.
Details: „234^4 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas 234^4
Reference: „234^4 straipsnis“ at 8 str. 1 d.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos dešimties metų sukaktį

---

## Lietuvos Respublikos architektūros įstatymas
Citing article, whole:
13 straipsnis. Architektūriniai konkursai ir teritorijų planavimo ir statinio projektavimo paslaugos
1. Architektūriniu, urbanistiniu, valstybiniu ar viešojo intereso požiūriu reikšmingų objektų planavimo ar projektavimo atvejais turi būti rengiami architektūriniai konkursai (toliau – konkursas), skirti geriausiai statinio architektūrinei idėjai, pateikiamai projektiniuose pasiūlymuose, ir (ar) urbanistinei idėjai, pateikiamai teritorijos vystymo koncepcijoje, išreikšti. Konkursai rengiami vadovaujantis šio įstatymo, Lietuvos Respublikos civilinio kodekso ir kitų įstatymų, kuriuose numatytas reikalavimas tokius konkursus rengti, nuostatomis. Konkursų tikslas – siekti šių objektų architektūros kokybės, optimalaus kokybės ir kainos santykio.
2. Šio straipsnio 1 dalyje nurodytais objektais, gavus regioninės architektūros tarybos rekomendaciją, savivaldybės tarybos sprendimu pripažįstami:
1) miestų teritorijų vystymo bendrosios kryptys;
2) miestų ir miestelių plėtrai ir savitumo išsaugojimui reikšmingų jų teritorijos dalių erdvinio vystymo kryptys;
3) statiniai (išskyrus požeminius statinius, kuriuose žmonės negyvena ir nuolat nedirba) miestų ir miestelių senamiesčiuose ar jų istorinėse dalyse, registruotuose Kultūros vertybių registre, ar centrinėse miestų dalyse, taip pat statiniai, kurių atsiradimas darys poveikį miesto ar miestelio istoriškai susiklosčiusiai urbanistinei erdvinei struktūrai ir aplinkos formavimui;
4) valstybę, savivaldybes ir miestus reprezentuojanti architektūra Lietuvoje ir užsienio šalyse (paviljonai, ekspozicijos tarptautinėse parodose, valstybės diplomatinės atstovybės ir kita);
5) restauruojami ir (ar) pritaikomi bei atkuriami nekilnojamojo kultūros paveldo objektai (statiniai) arba rekonstruojami ir statomi nauji statiniai kultūros paveldo objektų teritorijose;
6) statiniai teritorijų planavimo dokumentuose numatytais atvejais.
3. Šio straipsnio 2 dalyje nurodytiems objektams planuoti ar projektuoti Viešųjų pirkimų įstatyme apibrėžtos perkančiosios organizacijos, pirkdamos teritorijų planavimo ar statinio projektavimo paslaugas, turi vykdyti projektų konkursus, skirtus statinio architektūrinei idėjai ar urbanistinei idėjai išreikšti, vadovaudamosi Viešųjų pirkimų įstatymu.
4. Šio straipsnio 2 dalyje nurodytiems objektams projektuoti subjektai, kurie neatitinka Viešųjų pirkimų įstatyme nustatytos perkančiosios organizacijos apibrėžties, siekdami įsigyti statinio projektą, turi vykdyti konkursus, skirtus statinio architektūrinei idėjai išreikšti. Šių konkursų organizavimo tvarką nustato Lietuvos Respublikos architektų rūmai, suderinę su Lietuvos Respublikos aplinkos ministerija.
5. Šio straipsnio 4 dalyje nurodyti subjektai, vykdydami konkursus, privalo pagal Lietuvos Respublikos architektų rūmų nustatytą tvarką parengti konkurso sąlygas ir iki konkurso pradžios raštu jas suderinti su Lietuvos Respublikos architektų rūmais. Lietuvos Respublikos architektų rūmai konkurso sąlygas derina, jeigu jos suderintos su savivaldybės vyriausiuoju architektu ir neprieštarauja šio straipsnio 1 dalyje nurodytiems konkursų rengimo tikslams ir architektūros kokybės siekiui, atsižvelgdami į šio įstatymo 11 straipsnyje nurodytus architektūros kokybės kriterijus.
6. Šio straipsnio 1 dalyje nurodyti konkursai negali būti rengiami kartu su statybos rangos konkursais.
7. Šio straipsnio 3 ir 4 dalyse nurodyti subjektai, rengdami šio straipsnio 1 dalyje nurodytus konkursus, objektus turi įvertinti pagal pirkimo dokumentuose ar konkurso sąlygose nustatytus kriterijus, kurie turi remtis kainos ar sąnaudų ir kokybės santykiu, kaip tai suprantama Viešųjų pirkimų įstatyme
8. Jeigu statinio projektavimo paslaugoms pirkti rengiami šio straipsnio 1 dalyje nurodyti konkursai, numatomos lėšos šio statinio meno kūriniams sukurti ir (ar) įsigyti. Jeigu statinio statybai skiriamos valstybės biudžeto lėšos, numatoma ne mažiau kaip 1 procentas lėšų nuo statinio statybos sąmatinės vertės meno kūriniams sukurti ir (ar) įsigyti
>>> 9. Jeigu pagal statinio projektavimo paslaugų pirkimo apimtį numatoma rengti statinio projekto architektūrinę dalį, pasirenkamas statinio projektuotojas, pateikęs ekonomiškai naudingiausią pasiūlymą, kuris suprantamas taip, kaip jis apibrėžiamas Viešųjų pirkimų įstatymo [[55 straipsnio 1 dalies 1 punkte]].
TAR pastaba: 13 straipsnio 7, 8 ir 9 dalių nuostatos netaikomos konkursams, pradėtiems vykdyti iki įstatymo Nr. XIV-2416 įsigaliojimo dienos (2024-05-01).

Cited law (Lietuvos Respublikos viešųjų pirkimų įstatymas), 55 straipsnis today:
55 straipsnis. Pasiūlymų vertinimas ir palyginimas
1. Perkančioji organizacija ekonomiškai naudingiausią pasiūlymą išrenka pagal:
1) kainos ar sąnaudų ir kokybės santykį. Vertinant atsižvelgiama į kainą arba sąnaudas ir kriterijus, susijusius su pirkimo objektu, įskaitant kokybinius, aplinkosaugos ir (arba) socialinius kriterijus, pavyzdžiui:
a) techninius pranašumus, estetines ir funkcines charakteristikas, prieinamumą, tinkamumą visiems vartotojams, socialines, aplinkosaugines ir inovatyvias charakteristikas bei sąžiningos prekybos sąlygas;
Papunkčio pakeitimai:
b) pirkimo sutarčiai įvykdyti paskirtų darbuotojų organizavimą, kvalifikaciją ir patirtį, kai tai daro reikšmingą įtaką pirkimo sutarties įvykdymo kokybei;
c) garantinę priežiūrą ir techninę pagalbą, pristatymo sąlygas (pavyzdžiui, pristatymo datą, procesą, trukmę arba įvykdymo laikotarpį);
2) sąnaudas, kurios apskaičiuojamos pagal gyvavimo ciklo sąnaudų metodą, aprašytą šio įstatymo 56 straipsnyje;
3) kainą.
2. Pirkimų, kuriuos atliekant ekonomiškai naudingiausias pasiūlymas išrenkamas tik pagal kainą, vertė kiekvienais kalendoriniais metais negali sudaryti daugiau kaip 50 procentų bendros perkančiosios organizacijos pirkimų vertės, į kurią neįskaičiuojama mažos vertės pirkimų ir pagal šio įstatymo 72 straipsnio 3 dalį atliktų pirkimų vertė.
3. Pasiūlymus vertindama pagal kainos ar sąnaudų ir kokybės santykį, perkančioji organizacija pirkimo dokumentuose gali iš anksto nustatyti fiksuotą kainą arba sąnaudas. Tokiu atveju tiekėjai konkuruoja ir ekonomiškai naudingiausias pasiūlymas išrenkamas tik kokybės kriterijų pagrindu.
4. Laikoma, kad pasiūlymų vertinimo kriterijai yra susiję su pirkimo objektu, jeigu jie susiję su perkamais darbais, prekėmis ar paslaugomis bet kokiu atžvilgiu ir bet kuriame jų gyvavimo ciklo etape, įskaitant konkretaus gamybos, tiekimo, teikimo, atlikimo ar prekybos proceso arba kito gyvavimo ciklo etapo proceso veiksnius, net jeigu šie veiksniai neapima jų fizinių ypatybių.
5. Pasirinkti pasiūlymų vertinimo kriterijai neturi perkančiajai organizacijai suteikti neribotos pasirinkimo laisvės ir turi užtikrinti veiksmingą tiekėjų konkurenciją. Pasiūlymų vertinimo kriterijai turi būti suformuluoti taip, kad tiekėjų pasiūlymuose pateiktos informacijos atitiktį nustatytiems pasiūlymų vertinimo kriterijams būtų galima patikrinti. Kilus abejonių, perkančioji organizacija turi patikrinti tiekėjo pateiktos informacijos tikslumą ir įrodymus.
6. Perkančioji organizacija nurodo pirkimo dokumentuose ekonomiškai naudingiausiam pasiūlymui nustatyti pasirinkto kiekvieno kriterijaus lyginamąjį svorį, išskyrus atvejus, kai ekonomiškai naudingiausias pasiūlymas nustatomas tik pagal kainą. Kriterijų lyginamasis svoris išreiškiamas konkrečiu dydžiu arba nustatant intervalą, į kurį patenka kiekviena kriterijui priskiriama reikšmė. Kai dėl objektyvių priežasčių neįmanoma nustatyti kriterijų lyginamojo svorio, perkančioji organizacija turi nurodyti pirkimo dokumentuose taikomų kriterijų svarbos eiliškumą mažėjimo tvarka.
7. Jeigu perkančioji organizacija pasiūlymus vertina pagal kainos ar sąnaudų ir kokybės santykį ir jos pasirinktos vertinti pasiūlymo techninės charakteristikos nėra kiekybiškai vertinamos, ji privalo iš pradžių patikrinti ir įvertinti tik pasiūlymų techninius duomenis ir paskui, dalyviams pranešusi apie šio patikrinimo ir įvertinimo rezultatus, atsižvelgdama į pasiūlymo kainą, atlikti bendrą pasiūlymo vertinimą.
8. Perkančioji organizacija, norėdama priimti sprendimą dėl laimėjusio pasiūlymo, turi nedelsdama įvertinti pateiktus dalyvių pasiūlymus ir nustatyti pasiūlymų eilę (išskyrus atvejus, kai pasiūlymą pateikti kviečiamas arba pasiūlymą pateikia, arba įvertinus pasiūlymus liko tik vienas tiekėjas). Pasiūlymų eilė nustatoma ekonominio naudingumo mažėjimo tvarka. Kai kelių tiekėjų pasiūlymų ekonominis naudingumas yra vienodas, sudarant pasiūlymų eilę, pirmesnis į šią eilę įrašomas tiekėjas, kurio pasiūlymas pateiktas anksčiausiai, arba pagal pirkimo dokumentuose nustatytas pirmumo sąlygas, kai taikoma šio įstatymo 22 straipsnio 2 dalis.
9. Neteko galios nuo 2023-01-01
10. Neteko galios nuo 2023-01-01
11. Neteko galios nuo 2022-01-01
12. Perkančioji organizacija gali nustatyti socialinį pasiūlymų vertinimo kriterijų ir įvertinti, kiek tiekėjo ir subtiekėjo, jeigu jis pasitelkiamas, darbuotojams mokamo darbo užmokesčio mediana per paskutinius 12 mėnesių (arba nuo įregistravimo dienos, jeigu veikla vykdoma trumpiau kaip 12 mėnesių) viršija jo ir subtiekėjo, kurio pajėgumais remiamasi, kilmės šalyje nustatytos atitinkamos ūkio šakos 0,8 vidutinės mėnesinės algos ar vidutinio valandinio atlygio. Jeigu tiekėjas ar subtiekėjas, kurio pajėgumais remiamasi, vykdo ekonomines veiklas, kurios nėra susijusios su konkrečiu viešuoju pirkimu, į darbuotojų sąrašą darbo užmokesčiui įvertinti tiekėjas negali įtraukti tų darbuotojų, kurie pagal ekonominės veiklos rūšies sekciją nėra susiję su konkrečiu viešuoju pirkimu.

### d6e88a0af57a
Tool says: the term is defined at another place than the one cited.
Details: Sąvokos „naudingiausią pasiūlymą kuris suprantamas taip“ nuoroda veda į  viešųjų pirkimų įstatymas 55 str. 1 d. 1 p., kur šios sąvokos nėra; ji apibrėžta 2 str. 45 d. („Viešojo pirkimo pasiūlymas arba pasiūlymas“)
Reference: „55 straipsnio 1 dalies 1 punkte“ at 13 str. 9 d.
Adopted / register number of the citing law: Lietuvos Respublikos architektūros įstatymas

---

## Lietuvos Respublikos įstatymas dėl darbuotojų dalyvavimo priimant sprendimus Europos kooperatinėse bendrovėse
Citing article, whole:
11 straipsnis. Specialiojo derybų komiteto sudarymas
1. Jei steigime dalyvaujančio juridinio asmens, susijusios kontroliuojamosios bendrovės buveinė yra Lietuvos Respublikoje ar Lietuvos Respublikoje veikia susijęs padalinys arba steigime dalyvaujančio fizinio asmens nuolatinė gyvenamoji vieta yra Lietuvos Respublikoje, specialiojo derybų komiteto narį (narius) iš Lietuvos Respublikos skiria atitinkamai to juridinio ar fizinio asmens arba to padalinio darbuotojai ar jų atstovai. Jei Lietuvos Respublikoje buveinę ar nuolatinę gyvenamąją vietą turi keli steigime dalyvaujantys juridiniai ar fiziniai asmenys, susijusios kontroliuojamosios bendrovės ir (ar) veikia vienas ar keli susiję padaliniai, specialiojo derybų komiteto narys (nariai) skiriamas visų tų juridinių, fizinių asmenų ir (ar) padalinių darbuotojų ar jų atstovų balsų dauguma, jei ši dauguma atstovauja visų darbuotojų daugumai.
2. Jei Lietuvos Respublikoje buveinę ar nuolatinę gyvenamąją vietą turintys steigime dalyvaujančio juridinio asmens, fizinio asmens, susijusios kontroliuojamosios bendrovės ar joje veikiančio susijusio padalinio darbuotojų atstovai per 30 dienų nuo šio įstatymo 9 straipsnio 3 ir 7 dalyse numatytos informacijos pateikimo nepaskiria specialiojo derybų komiteto nario (narių), specialiojo derybų komiteto narys (nariai) renkamas slaptu balsavimu visuotiniame darbuotojų kolektyvo susirinkime. Jį sušaukti gali bet kuris darbuotojų atstovas. Ta pati tvarka taikoma ir tada, jei tame padalinyje, tame juridiniame asmenyje arba Europos kooperatinėje bendrovėje nėra darbuotojų atstovų, bet tokiu atveju sušaukti darbuotojų kolektyvo susirinkimą privalo atitinkamo juridinio asmens administravimo ar valdymo organas arba padalinio vadovas, arba Europos kooperatinės bendrovės centrinė vadovybė. Jei steigime dalyvauja fizinis asmuo, kuris privalo užtikrinti darbuotojų dalyvavimą šiame įstatyme nustatyta tvarka, sušaukti visuotinį darbuotojų kolektyvo susirinkimą privalo pats fizinis asmuo.
3. Jei Lietuvos Respublikoje buveinę turi keli steigime dalyvaujantys juridiniai asmenys, susijusios kontroliuojamosios bendrovės ir (ar) Lietuvos Respublikoje veikia vienas ar keli susiję padaliniai ir (ar) Lietuvos Respublikoje nuolatinę gyvenamąją vietą turi keli steigime dalyvaujantys fiziniai asmenys, ir šių juridinių asmenų, kontroliuojamųjų bendrovių ir (ar) padalinių darbuotojų atstovai ir fizinių asmenų darbuotojai tarpusavyje per 30 dienų nuo šio įstatymo 9 straipsnio 3 ir 7 dalyse numatyto informacijos pateikimo nesusitarė dėl specialiojo derybų komiteto nario (narių) iš Lietuvos Respublikos skyrimo arba jei bent viename buveinę Lietuvos Respublikoje turinčiame steigime dalyvaujančiame juridiniame asmenyje, susijusioje kontroliuojamojoje bendrovėje ar Lietuvos Respublikoje veikiančiame susijusiame padalinyje nėra darbuotojų atstovų ir (ar) Lietuvos Respublikoje nuolatinę gyvenamąją vietą turinčio steigime dalyvaujančio fizinio asmens darbuotojai nepaskyrė (neišrinko) savo atstovo, toks narys (nariai) renkamas slaptu balsavimu bendrojoje Europos kooperatinės bendrovės, jos kontroliuojamųjų bendrovių, juridinių, fizinių asmenų ir (ar) padalinių darbuotojų delegatų konferencijoje. Joje kiekvienai dešimčiai Europos kooperatinės bendrovės, jos kontroliuojamųjų bendrovių, juridinio, fizinio asmens ar padalinio darbuotojų atstovauja vienas delegatas. Jeigu Europos kooperatinės bendrovės, juridinio, fizinio asmens ar padalinio darbuotojų yra mažiau nei dešimt, taip pat atstovauja vienas delegatas. Konferenciją turi sušaukti atitinkamai Europos kooperatinės bendrovės centrinė vadovybė, steigime dalyvaujančio juridinio asmens administravimo arba valdymo organas ar padalinio, kuriame dirba didžiausias darbuotojų skaičius, apskaičiuotas šio įstatymo nustatyta tvarka, administravimo ar valdymo organas arba padalinio vadovas, arba steigime dalyvaujantis fizinis asmuo.
>>> 4. Visuotiniam darbuotojų kolektyvo susirinkimui ir bendrajai Europos kooperatinės bendrovės, juridinių, fizinių asmenų ir (ar) padalinių darbuotojų delegatų konferencijai mutatis mutandis taikomos Lietuvos Respublikos darbo kodekso [[62 straipsnio 5 dalies]] nuostatos.
5. Steigime dalyvaujantys juridiniai ir (ar) fiziniai asmenys arba Europos kooperatinė bendrovė privalo suteikti techninę pagalbą, numatytą šio įstatymo 13 straipsnio 3 dalyje, organizuojant visuotinį darbuotojų kolektyvo susirinkimą ar bendrąją Europos kooperatinės bendrovės, jos kontroliuojamųjų bendrovių, juridinių, fizinių asmenų ir (ar) padalinių darbuotojų delegatų konferenciją.
6. Specialiojo derybų komiteto nariai nuo kitose valstybėse narėse buveinę turinčios Europos kooperatinės bendrovės, jos padalinių ar jos kontroliuojamųjų bendrovių ir (ar) jų padalinių, kitose valstybėse narėse buveinę turinčių steigime dalyvaujančių juridinių asmenų, susijusių kontroliuojamųjų bendrovių ar jose veikiančių susijusių padalinių ir (ar) kitose valstybėse narėse nuolatinę gyvenamąją vietą turinčių fizinių asmenų darbuotojų yra skiriami ar renkami pagal tų valstybių narių teisės aktus ir (ar) nusistovėjusią tvarką.
7. Šiame straipsnyje nustatyta tvarka taikoma ir skiriant ar renkant naujus specialiojo derybų komiteto narius.

### 4f3138e145b9
Tool says: the reference is older than the law that has this title today.
Details: „62 straipsnio 5 dalies“ → Lietuvos Respublikos darbo kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo įstatymas darbo kodekso
Reference: „62 straipsnio 5 dalies“ at 11 str. 4 d.
Register: the law that has this title today is in force since 2017-07-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos darbo kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo įstatymas; būsena – galioja; priimtas 2016-09-14; įsigaliojo 2017-07-01; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/f6d686707e7011e6b969d7ae07280e89). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl darbuotojų dalyvavimo priimant sprendimus Europos kooperatinėse bendrovėse
