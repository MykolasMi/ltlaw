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

## Lietuvos Respublikos pirkimų, atliekamų vandentvarkos, energetikos, transporto ar pašto paslaugų srities perkančiųjų subjektų, įstatymas
Citing article, whole:
19 straipsnis. Vidaus sandoriai
1. Šio įstatymo reikalavimai netaikomi vidaus sandoriams, kuriuos perkantysis subjektas, kuris yra perkančioji organizacija, sudaro su kitu perkančiuoju subjektu ar perkančiąja organizacija, kai yra visos šios sąlygos kartu:
1) perkantysis subjektas, kuris yra perkančioji organizacija, kitą perkantįjį subjektą ar perkančiąją organizaciją kontroliuoja kaip savo paties tarnybą ar struktūrinį padalinį, darydamas lemiamą įtaką jo (jos) strateginiams tikslams ir reikšmingiems sprendimams, įskaitant sprendimus dėl: ilgalaikio turto investavimo, perleidimo, nuomos, įkeitimo, hipotekos; kitų ūkio subjektų akcijų įsigijimo arba perleidimo; teisės valdyti ūkio subjekto (subjektų) skyrius perdavimo. Tokią kontrolę gali atlikti ir kitas juridinis asmuo, kurį patį tokiu pačiu būdu kontroliuoja perkantysis subjektas, kuris yra perkančioji organizacija;
2) per paskutinius 3 finansinius metus daugiau kaip 80 procentų kontroliuojamo perkančiojo subjekto ar perkančiosios organizacijos gautų vidutinių pajamų iš pirkimo–pardavimo sutarčių sudaro pajamos, gautos iš sutarčių, sudarytų su kontroliuojančiu perkančiuoju subjektu, kuris yra perkančioji organizacija, ar su juridiniais asmenimis, kuriuos kontroliuoja tas perkantysis subjektas, ir skirtų jo (jų) poreikiams tenkinti ar funkcijoms atlikti. Jeigu kontroliuojamas perkantysis subjektas ar perkančioji organizacija vykdė veiklą mažiau kaip 3 finansinius metus, tai atitinkami rezultatai turi būti numatyti pagal jo (jos) veiklos planus;
3) kontroliuojamame perkančiajame subjekte ar perkančiojoje organizacijoje nėra tiesioginio privataus kapitalo dalyvavimo.
2. Vidaus sandoris gali būti sudaromas tik išimtiniu atveju, kai tenkinamos šio straipsnio 1 dalyje išdėstytos sąlygos ir kai:
1) perkant pagal šį įstatymą būtų neįmanoma užtikrinti paslaugos teikimo nepertraukiamumo, geros kokybės ir prieinamumo arba
>>> 2) įsigyjamos viešosios paslaugos, administruojamos vadovaujantis Lietuvos Respublikos vietos savivaldos įstatymo [[9 straipsnio 2 dalimi]] arba
2 dalies 2 punkto redakcija, įsigaliojanti 2023-04-01:
2) įsigyjamos viešosios paslaugos, administruojamos vadovaujantis Lietuvos Respublikos vietos savivaldos įstatymo 55 straipsnio 2 dalimi arba
3) vidaus administravimui reikalingas paslaugas įsigyja perkantysis subjektas (kuris yra perkančioji organizacija), kuris yra valstybės įmonė, akcinė bendrovė ir uždaroji akcinė bendrovė, kuriose valstybei nuosavybės teise priklausančios akcijos suteikia daugiau kaip 1/2 balsų visuotiniame akcininkų susirinkime.
3. Siekdamas sukurti sąlygas vidaus sandorių sudarymo priežiūrai, perkantysis subjektas, kuris yra perkančioji organizacija:
1) tvirtindamas šio įstatymo 38 straipsnio 1 dalyje nurodytus einamaisiais kalendoriniais metais planuojamų atlikti pirkimų planus, juose pateikia informaciją apie planuojamus atlikti šiame straipsnyje nurodytus pirkimus;
2) reikalauja iš tiekėjo, kad vykdant vidaus sandorius sąskaitos už įsigyjamas prekes, paslaugas ir darbus (toliau – sąskaitos faktūros) būtų teikiamos šio įstatymo 34 straipsnio 3 dalyje nustatyta tvarka;
3) per 15 dienų nuo vidaus sandorio sudarymo ar nuo kiekvieno jo pakeitimo, bet ne vėliau kaip iki pirmojo mokėjimo pagal juos pradžios, Centrinėje viešųjų pirkimų informacinėje sistemoje Viešųjų pirkimų tarnybos nustatyta tvarka paskelbia sudarytą sutartį ir visus jos pakeitimus;
4) per 30 dienų nuo ataskaitinių kalendorinių metų pabaigos Viešųjų pirkimų tarnybai jos nustatyta tvarka pateikia visų per kalendorinius metus atliktų šiame straipsnyje nurodytų pirkimų ataskaitą.
4. Šiame straipsnyje nustatyti reikalavimai taikomi visu vidaus sandorio galiojimo laikotarpiu.
5. Šio straipsnio nuostatos taikomos ir tuo atveju, kai kontroliuojamasis perkantysis subjektas, kuris yra perkančioji organizacija, sudaro sutartį su jį kontroliuojančiu perkančiuoju subjektu, kuris yra perkančioji organizacija, ar kitu to perkančiojo subjekto kontroliuojamu perkančiuoju subjektu, kuris yra perkančioji organizacija. Perkančiajame subjekte, su kuriuo sudaroma sutartis, neturi būti tiesioginio privataus kapitalo dalyvavimo.
6. Šio straipsnio 2 dalyje nurodytas vidaus administravimas turi būti suprantamas kaip veikla, kuria užtikrinamas perkančiojo subjekto, kuris yra perkančioji organizacija, savarankiškas funkcionavimas (struktūros tvarkymas, teisinės paslaugos, dokumentų, personalo, turimų materialinių ir finansinių išteklių valdymas).

Cited law (Lietuvos Respublikos vietos savivaldos įstatymas), 9 straipsnis today:
9 straipsnis. Savivaldybės tarybos nario teisės
1. Savivaldybės tarybos narys turi teisę:
1) šio įstatymo nustatyta tvarka rinkti ir būti išrinktas į pareigas savivaldybės tarybos struktūriniuose padaliniuose;
2) savivaldybės tarybos reglamento (toliau – reglamentas) nustatyta tvarka siūlyti savivaldybės tarybai svarstyti klausimus, rengti savivaldybės tarybos sprendimų projektus, dalyvauti diskusijose svarstomais klausimais, raštu ir žodžiu pateikti pastabas dėl savivaldybės tarybos sprendimų projektų, dėl savivaldybės tarybos darbo tvarkos ir kitais klausimais, savivaldybės tarybos posėdžio metu užduoti klausimų pranešėjams, kalbėti dėl posėdžio vedimo tvarkos, kreiptis su paklausimais į savivaldybės institucijų, savivaldybės administracijos, kitų savivaldybės įstaigų, įmonių ir organizacijų, taip pat valstybės institucijų, kurios veikia savivaldybės teritorijoje, vadovus ir valstybės tarnautojus;
3) dalyvauti ir kalbėti komitetų ir komisijų posėdžiuose, kuriuose svarstomi jo pateikti arba su jo elgesiu susiję klausimai;
4) jungtis į savivaldybės tarybos narių frakcijas ir grupes reglamento nustatyta tvarka;
5) gauti iš savivaldybės administracijos darbo vietą posėdžiui ir pagalbą savivaldybės tarybos nario įgaliojimams vykdyti;
6) gauti iš mero, vicemero, savivaldybės administracijos direktoriaus, savivaldybės administracijos ar kitų savivaldybės įstaigų, savivaldybės valdomų įmonių informaciją, įskaitant dokumentus ir kitą medžiagą, kuri būtina tarybos nario funkcijoms atlikti. Ši informacija pateikiama susipažinti tarybos nariui laikantis įstatymų nustatytos tvarkos, taikomos susipažinimui su valstybės, tarnybos, komercinę paslaptį sudarančia, su asmens duomenimis, kurių viešinimas neatitiktų Reglamento (ES) 2016/679 reikalavimų, susijusia informacija. Ši informacija tarybos nariui gali būti suteikiama duodant prieigą prie savivaldybės elektroninės dokumentų valdymo sistemos;
7) savo įgaliojimų laikotarpiu turėti visuomeninių padėjėjų, kurie tarybos nario prašymu teikia jam konsultacijas, pasiūlymus, išvadas ir kitą informaciją. Savivaldybės tarybos nario visuomeniniu padėjėju gali būti pilnametis asmuo, kuris nėra tos savivaldybės administracijos valstybės tarnautojas ar darbuotojas, dirbantis pagal darbo sutartį. Savivaldybės tarybos nario visuomeniniu padėjėju negali būti asmuo, įstatymų nustatyta tvarka pripažintas kaltu dėl sunkaus ar labai sunkaus nusikaltimo padarymo ir turintis neišnykusį ar nepanaikintą teistumą, taip pat įstatymų nustatyta tvarka uždraustos organizacijos narys. Savivaldybės tarybos nario visuomeninių padėjėjų skaičius negali viršyti savivaldybėje įsteigtų seniūnijų skaičiaus, o kai seniūnijos neįsteigtos, – negali viršyti trijų. Siekiant užtikrinti viešumą ir skaidrumą, informacija apie asmenį, savivaldybės tarybos nario paskirtą jo visuomeniniu padėjėju (asmens vardas, pavardė, paskyrimo data), nedelsiant paskelbiama savivaldybės interneto svetainėje ir joje skelbiama tol, kol asmuo eina savivaldybės tarybos nario visuomeninio padėjėjo pareigas.
2. Savivaldybės tarybos nariui netaikomos Lietuvos Respublikos darbo kodekso nuostatos, išskyrus nuostatas, reglamentuojančias žalos atlyginimą ir darbuotojų saugą ir sveikatą.

OLDER EDITION (2022-04-08) of the cited article:
9 straipsnis. Viešųjų paslaugų teikimo administravimas
1. Savivaldybė administruoja ir užtikrina viešųjų paslaugų teikimą gyventojams, nustatydama šių paslaugų teikimo būdą, taisykles ir režimą, steigdama biudžetines ir viešąsias įstaigas, savivaldybės įmones, akcines bendroves, įstatymų ir kitų teisės aktų nustatyta tvarka parinkdama viešųjų paslaugų teikėjus ir įgyvendindama viešųjų paslaugų teikimo priežiūrą ir kontrolę.
2. Savivaldybė gali steigti naujus viešųjų paslaugų teikėjus ir (ar) Lietuvos Respublikos viešųjų pirkimų įstatymo arba Lietuvos Respublikos pirkimų, atliekamų vandentvarkos, energetikos, transporto ar pašto paslaugų srities perkančiųjų subjektų, įstatymo, arba Lietuvos Respublikos koncesijų įstatymo nustatyta tvarka pavesti viešosios paslaugos teikimą jau įsteigtam viešųjų paslaugų teikėjui, kai:
1) teikiamos vandens tiekimo, nuotekų valymo, šilumos tiekimo, atliekų tvarkymo, keleivių vežimo, teritorijų ir gatvių priežiūros ir tvarkymo, maitinimo švietimo, socialinės globos arba sveikatos priežiūros įstaigose paslaugos arba
2) teikiant viešąsias paslaugas turi būti valdomas ir naudojamas savivaldybių ar savivaldybių juridinių asmenų nekilnojamasis turtas ir kitas ūkio subjektas tokios paslaugos negalėtų teikti savo patalpose, arba
3) pagal šio įstatymo 9^1 straipsnį steigiant naują juridinį asmenį ar pavedant vykdyti šios viešosios paslaugos teikimą, kuris yra ūkinė veikla, jau veikiančiai savivaldybės valdomai įmonei buvo gautas Lietuvos Respublikos konkurencijos tarybos sutikimas.“
3. Kai viešosios paslaugos teikimas yra ūkinė veikla, kaip ji apibrėžta Lietuvos Respublikos konkurencijos įstatyme, turi būti įgyvendinti šio įstatymo 9^1 straipsnyje nustatyti reikalavimai. Šio straipsnio 2 dalies 1 ir 2 punktuose nurodytais atvejais šio įstatymo 9^1 straipsnyje nustatyti reikalavimai yra netaikomi.
4. Jeigu seniūnija, vadovaudamasi šio įstatymo 8 straipsnio 2 dalimi, pati teikia viešąsias paslaugas, šioms paslaugoms administruoti paskiriamas savivaldybės administracijos padalinys.

Cited law (where the old text stands now), 55 straipsnis today:
55 straipsnis. Viešųjų paslaugų teikimo administravimas
1. Savivaldybė administruoja ir užtikrina viešųjų paslaugų teikimą gyventojams, nustatydama šių paslaugų teikimo būdą, taisykles ir režimą, steigdama biudžetines ir viešąsias įstaigas, savivaldybės įmones, akcines bendroves, įstatymų ir kitų teisės aktų nustatyta tvarka parinkdama viešųjų paslaugų teikėjus ir įgyvendindama viešųjų paslaugų teikimo priežiūrą ir kontrolę.
2. Savivaldybė gali steigti naujus viešųjų paslaugų teikėjus ir (ar) Lietuvos Respublikos viešųjų pirkimų įstatymo arba Lietuvos Respublikos pirkimų, atliekamų vandentvarkos, energetikos, transporto ar pašto paslaugų srities perkančiųjų subjektų, įstatymo, arba Lietuvos Respublikos koncesijų įstatymo nustatyta tvarka pavesti viešųjų paslaugų teikimą jau įsteigtam viešųjų paslaugų teikėjui, kai:
1) teikiamos vandens tiekimo, nuotekų valymo, šilumos tiekimo, atliekų tvarkymo, keleivių vežimo, teritorijų ir gatvių priežiūros ir tvarkymo, maitinimo švietimo, socialinės globos arba sveikatos priežiūros įstaigose paslaugos arba
2) teikiant viešąsias paslaugas turi būti valdomas ir naudojamas savivaldybių ar savivaldybių juridinių asmenų nekilnojamasis turtas ir kitas ūkio subjektas tokios paslaugos negalėtų teikti savo patalpose, arba
3) pagal šio įstatymo 56 straipsnį steigiant naują juridinį asmenį ar pavedant vykdyti šios viešosios paslaugos teikimą, kai šios paslaugos teikimas yra ūkinė veikla, jau veikiančiai savivaldybės valdomai įmonei buvo gautas Lietuvos Respublikos konkurencijos tarybos sutikimas, arba
4) savivaldybių nekilnojamasis turtas: koncertų salės, muziejai, parodų rūmai, bibliotekos, kultūros namai, teatrai, sporto salės, maniežai, stadionai, baseinai, naudojamas viešosioms paslaugoms teikti švietimo, kultūros, sporto srityse ir su jomis susijusiai ūkinei veiklai vykdyti, jeigu toks objektas yra vienintelis savivaldybės teritorijoje ar seniūnijoje.
3. Kai viešosios paslaugos teikimas yra ūkinė veikla, kaip ji apibrėžiama Lietuvos Respublikos konkurencijos įstatyme, turi būti įgyvendinti šio įstatymo 56 straipsnyje nustatyti reikalavimai. Šio straipsnio 2 dalies 1, 2 ir 4 punktuose nurodytais atvejais šio įstatymo 56 straipsnyje nustatyti reikalavimai ir Konkurencijos įstatymo 4 straipsnyje nustatyti reikalavimai ir draudimai nėra taikomi.
TAR pastaba. Pripažinti, kad Lietuvos Respublikos vietos savivaldos įstatymo 55 straipsnio 3 dalies (2023 m. birželio 29 d. redakcija, TAR, 2023-07-05, Nr. 14000) nuostata „[Š]io straipsnio 2 dalies 1, 2 ir 4 punktuose nurodytais atvejais šio įstatymo 56 straipsnyje nustatyti reikalavimai ir Konkurencijos įstatymo 4 straipsnyje nustatyti reikalavimai ir draudimai nėra taikomi“ prieštarauja Lietuvos Respublikos Konstitucijos 46 straipsnio 1, 3, 4 dalims, 120 straipsnio 2 daliai, konstituciniam teisinės valstybės principui.
Nr. KT80-N11/2024, 2024-10-10, paskelbta TAR 2024-10-10, i. k. 2024-17806
4. Jeigu seniūnija, vadovaudamasi šio įstatymo 54 straipsnio 2 dalyje numatytu savivaldybės tarybos sprendimu, pati teikia viešąsias paslaugas, šioms paslaugoms administruoti paskiriamas savivaldybės administracijos struktūrinis padalinys.

OLDER EDITION (2022-04-01) of the citing provision (19 str. 2 d. 2 p.):
2. Vidaus sandoris gali būti sudaromas tik išimtiniu atveju, kai tenkinamos šio straipsnio 1 dalyje išdėstytos sąlygos ir kai:
1) perkant pagal šį įstatymą būtų neįmanoma užtikrinti paslaugos teikimo nepertraukiamumo, geros kokybės ir prieinamumo arba
2) įsigyjamos viešosios paslaugos, administruojamos vadovaujantis Lietuvos Respublikos vietos savivaldos įstatymo 9 straipsnio 2 dalimi.

### e5f21656f029
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „9 straipsnio 2 dalimi“ veda į  vietos savivaldos įstatymas 9 str. 2 d., bet tekstas, kuris ten buvo 2022-04-08 redakcijoje, dabar yra 55 str. 2 d.
Reference: „9 straipsnio 2 dalimi“ at 19 str. 2 d. 2 p.

---

## Lietuvos Respublikos aplinkos apsaugos įstatymas
Citing article, whole:
>>> Šio straipsnio [[2 dalyje]] numatytas pažeidimas, padarytas pakartotinai, užtraukia baudą nuo vieno tūkstančio aštuonių šimtų iki trijų tūkstančių keturių šimtų eurų.

Cited place: in the same article, shown above.

### 9e4588eee2ee
Tool says: the cited place does not exist in the same law.
Details: „2 dalyje“ → Lietuvos Respublikos aplinkos apsaugos įstatymas 94 str. 2 d.
Reference: „2 dalyje“ at 94 str. 3 d.

---

## LIETUVOS RESPUBLIKOS ALTERNATYVIŲJŲ DEGALŲ ĮSTATYMO NR. XIV-196 2, 5, 9, 12, 15, 18, 22, 23, 24, 25, 26, 27, 28, 29, 31, 34, 35 STRAIPSNIŲ IR PRIEDO PAKEITIMO Į
Citing article, whole:
17 straipsnis. 35 straipsnio pakeitimas
1. Pakeisti 35 straipsnio 6 dalį ir ją išdėstyti taip:
„6. Savivaldybių tarybos arba jų įgaliota institucija ne vėliau kaip iki 2025 m. kovo 1 d. šio įstatymo 23 straipsnio 13 dalyje nustatyta tvarka patvirtina arba atnaujina savivaldybės teritorijoje esančiuose vietinės reikšmės keliuose iki 2030 metų numatomų įrengti viešai prieinamų įkrovimo prieigų planus.“
2. Pakeisti 35 straipsnio 7 dalį ir ją išdėstyti taip:
>>> „7. Savivaldybių tarybos ne vėliau kaip iki 2025 m. sausio 1 d. nustato šio įstatymo 23 straipsnio 17 dalyje nustatyta tvarka mažos taršos zonas miestuose.“
3. Pripažinti netekusia galios 35 straipsnio 8 dalį.
4. Pakeisti 35 straipsnio 9 dalį ir ją išdėstyti taip:
„9. Nuo 2023 m. sausio 1 d. įrengiamos naujos įkrovimo prieigos turi būti pritaikytos teikti viešai prieinamų įkrovimo prieigų dinaminius duomenis.“
5. Pakeisti 35 straipsnio 12 dalį ir ją išdėstyti taip:
„12. 2026 m. sausio 1 d. įsigalioja tokia Lietuvos Respublikos alternatyviųjų degalų įstatymo 2 straipsnio 16 dalies redakcija:
„16. Netarši transporto priemonė – M1, M2 arba N1 kategorijos transporto priemonė, kurios išmetamo anglies dioksido (CO2) kiekis yra lygus 0 g/km, arba M3, N2 arba N3 kategorijos transporto priemonė, naudojanti alternatyviuosius degalus, išskyrus skystųjų biodegalų ir degalų mišinius.“.“
6. Pripažinti netekusia galios 35 straipsnio 15 dalį.

### x9e6c955c40d
Tool says: a time limit had passed before the law was adopted.
Details: terminas 2025-01-01 ankstesnis už priėmimo datą 2025-01-14 | limit: 2025-01-01, adopted: 2025-01-14

---

## Lietuvos Respublikos įstatymas dėl amnestijos akto
Citing article, whole:
7 straipsnis. Nusikaltimai ir baudžiamieji nusižengimai, už kuriuos nuteistiems asmenims amnestija netaikoma
1. Amnestija netaikoma asmenims, nuteistiems už šiuos Lietuvos Respublikos baudžiamajame kodekse, įsigaliojusiame 2003 m. gegužės 1 d. (toliau – Baudžiamasis kodeksas), numatytus nusikaltimus ir baudžiamuosius nusižengimus:
1) nusikaltimus žmoniškumui ir karo nusikaltimus, nurodytus Baudžiamojo kodekso XV skyriuje;
2) nusikaltimus Lietuvos valstybės nepriklausomybei, teritorijos vientisumui ir konstitucinei santvarkai, nurodytus Baudžiamojo kodekso XVI skyriuje;
3) nusikaltimus žmogaus gyvybei, nurodytus Baudžiamojo kodekso 129 ir 131 straipsniuose;
4) nusikaltimus žmogaus sveikatai, nurodytus Baudžiamojo kodekso 135 straipsnyje ir 138 straipsnio 2 dalyje;
5) nusikaltimus, pavojingus žmogaus sveikatai ir gyvybei, nurodytus Baudžiamojo kodekso 145 straipsnio 2 dalyje;
>>> 6) nusikaltimus žmogaus laisvei, nurodytus Baudžiamojo kodekso [[146 straipsnio 2 ir 3 dalyse]], 147 ir 147^1 straipsniuose;
7) nusikaltimus ir baudžiamuosius nusižengimus žmogaus seksualinio apsisprendimo laisvei ir neliečiamumui, nurodytus Baudžiamojo kodekso 149, 150 straipsniuose, 151 straipsnio 2 dalyje, 151^1 ir 153 straipsniuose;
8) nusikaltimus ir baudžiamuosius nusižengimus vaikui ir šeimai, nurodytus Baudžiamojo kodekso 156 straipsnio 1 dalyje, 157, 159, 160, 162 ir 163 straipsniuose;
9) nusikaltimus ir baudžiamuosius nusižengimus asmens lygiateisiškumui ir sąžinės laisvei, nurodytus Baudžiamojo kodekso 170 straipsnio 3 dalyje, 170^1 ir 170^2 straipsniuose;
10) nusikaltimus ir baudžiamuosius nusižengimus nuosavybei, turtinėms teisėms ir turtiniams interesams, nurodytus Baudžiamojo kodekso 178 straipsnio 3 dalyje, 180 straipsnio 2 ir 3 dalyse, 181 straipsnyje, 182 straipsnio 2 dalyje, 183 straipsnio 2 dalyje, 184 straipsnio 2 dalyje, 187 straipsnio 2 dalyje ir 189^1 straipsnyje;
11) nusikaltimus elektroninių duomenų ir informacinių sistemų saugumui, nurodytus Baudžiamojo kodekso 196 straipsnio 2 dalyje, 197 straipsnio 2 dalyje, 198 straipsnio 2 dalyje ir 198^1 straipsnio 2 dalyje;
12) nusikaltimus ir baudžiamuosius nusižengimus ekonomikai ir verslo tvarkai, nurodytus Baudžiamojo kodekso 199, 199^1, 199^2 ir 200 straipsniuose;
13) nusikaltimus ir baudžiamuosius nusižengimus finansų sistemai, nurodytus Baudžiamojo kodekso 213 straipsnio 2 dalyje, 214, 215, 216 straipsniuose, 220 straipsnio 2 dalyje ir 221 straipsnio 2 dalyje;
14) nusikaltimus ir baudžiamuosius nusižengimus valstybės tarnybai ir viešiesiems interesams, nurodytus Baudžiamojo kodekso 225 straipsnio 1, 2 ir 3 dalyse, 226 straipsnio 1, 2, 3 ir 4 dalyse, 227 straipsnio 1, 2 ir 3 dalyse ir 228 straipsnyje;
15) nusikaltimus ir baudžiamuosius nusižengimus teisingumui, nurodytus Baudžiamojo kodekso 233 straipsnio 3 dalyje, 239, 240 straipsniuose, 241 straipsnio 2 dalyje, 242 straipsnyje ir 246 straipsnio 2 dalyje;
16) nusikaltimus visuomenės saugumui, nurodytus Baudžiamojo kodekso XXXV skyriuje;
17) nusikaltimus ir baudžiamuosius nusižengimus, susijusius su disponavimu ginklais, šaudmenimis, sprogmenimis, sprogstamosiomis ar radioaktyviosiomis medžiagomis arba karine įranga, nurodytus Baudžiamojo kodekso 253 straipsnio 2 dalyje, 253^1, 254, 256, 256^1, 257 ir 257^1 straipsniuose;
18) nusikaltimus ir baudžiamuosius nusižengimus, susijusius su disponavimu narkotinėmis ar psichotropinėmis, nuodingomis ar stipriai veikiančiomis medžiagomis, nurodytus Baudžiamojo kodekso 260, 261, 262, 263, 264, 266, 267 ir 267^1 straipsniuose;
19) nusikaltimus ir baudžiamuosius nusižengimus aplinkai ir žmonių sveikatai, nurodytus Baudžiamojo kodekso 270 straipsnyje, 271 straipsnio 1 dalyje, 271^1 straipsnyje, 275 straipsnio 2 dalyje, 276 straipsnio 2 dalyje, 276^1 ir 276^2 straipsniuose;
20) nusikaltimus ir baudžiamuosius nusižengimus transporto eismo saugumui, nurodytus Baudžiamojo kodekso 278 straipsnio 2 dalyje, 280 straipsnio 2 dalyje ir 281 straipsnio 6 dalyje;
21) nusikaltimus ir baudžiamuosius nusižengimus viešajai tvarkai, nurodytus Baudžiamojo kodekso 283 straipsnyje;
22) nusikaltimus ir baudžiamuosius nusižengimus valdymo tvarkai, nurodytus Baudžiamojo kodekso 293 straipsnyje ir 294 straipsnio 2 dalyje;
23) nusikaltimus ir baudžiamuosius nusižengimus dorovei, nurodytus Baudžiamojo kodekso 307 straipsnio 3 dalyje, 308 straipsnio 3 dalyje ir 309 straipsnio 2 ir 3 dalyse.
2. Amnestija taip pat netaikoma asmenims, nuteistiems už analogiškus nusikaltimus, nustatytus 1961 m. birželio 26 d. įstatymu patvirtintame Baudžiamajame kodekse.

Cited law (Baudžiamasis kodeksas), 146 straipsnis today:
146 straipsnis. Neteisėtas laisvės atėmimas
1. Tas, kas neteisėtai atėmė žmogui laisvę, jeigu nebuvo žmogaus pagrobimo kaip įkaito požymių,
baudžiamas viešaisiais darbais arba bauda, arba laisvės apribojimu, arba areštu, arba laisvės atėmimu iki trejų metų.
2. Tas, kas padarė šio straipsnio 1 dalyje numatytą veiką panaudodamas smurtą arba sukeldamas pavojų nukentėjusio asmens gyvybei ar sveikatai, arba laikydamas nukentėjusį asmenį nelaisvėje ilgiau nei 48 valandas,
baudžiamas laisvės apribojimu arba areštu, arba laisvės atėmimu iki ketverių metų.

### 7a859b368521
Tool says: the cited place does not exist in the other law.
Details: „146 straipsnio 2 ir 3 dalyse“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas 146 str. 3 d.
Reference: „146 straipsnio 2 ir 3 dalyse“ at 7 str. 1 d. 6 p.

---

## Lietuvos Respublikos 2024 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas
Citing article, long: the part in question whole, the rest shortened:
13 straipsnis. Vyriausybės ir kitų institucijų teisės vykdant biudžetą
1. Vyriausybei arba jos įgaliotai institucijai suteikiamos teisės:
1) paskirstyti pagal asignavimų valdytojus ir investicijų projektus (investicijų projektų įgyvendinimo programas) (toliau šiame punkte – projektai) Valstybės investicijų 2024–2025 metų programoje numatytas valstybės kapitalo investicijoms skirtas lėšas, esant papildomam lėšų poreikiui ir (ar) sutaupytoms lėšoms, perskirstyti Valstybės investicijų 2024–2025 metų programoje valstybės kapitalo investicijoms skirtas lėšas projektams įgyvendinti tarp investavimo sričių, prireikus tarp valstybės veiklos sričių, asignavimų valdytojų, jų programų ir projektų pagal Valstybės investicijų 2024–2025 metų programoje numatytą paskirtį, prireikus panaudoti valstybės biudžete numatytas pažangos lėšas į Valstybės investicijų 2024–2025 metų programą įtrauktiems projektams sparčiau įgyvendinti;
2) paskirstyti Finansų ministerijos asignavimuose iš Europos Sąjungos ir kitos tarptautinės finansinės paramos lėšų finansuojamoms tęstinės veiklos priemonėms įgyvendinti numatytas lėšas valstybės biudžeto asignavimų valdytojams ir (arba) savivaldybėms;
3) perskirstyti 2024 metų pažangos lėšas, numatytas Finansų ministerijos asignavimuose 2021–2030 metų nacionalinio pažangos plano plėtros programų pažangos priemonėms įgyvendinti, kai pažangos priemonės yra patvirtintos asignavimų valdytojų, taip pat iš Europos Sąjungos ir kitos tarptautinės finansinės paramos lėšų finansuojamoms tęstinės veiklos priemonėms įgyvendinti valstybės biudžete numatytus Europos Sąjungos ir kitos tarptautinės finansinės paramos, bendrojo finansavimo lėšų ir valstybės biudžeto lėšų asignavimus tarp asignavimų valdytojų, jų programų, investavimo sričių, atsižvelgiant į programų, projektų ir fondų įgyvendinimo duomenis;
4) perskirstyti Europos Sąjungos ir kitos tarptautinės finansinės paramos lėšas, bendrojo finansavimo lėšas ir valstybės biudžeto lėšas, skirtas bendrai finansuojamų iš Europos Sąjungos lėšų projektų netinkamam finansuoti Europos Sąjungos lėšomis pirkimo ir (arba) importo pridėtinės vertės mokesčiui apmokėti, tarp pažangos ir tęstinės veiklos priemonių bei asignavimų valdytojų Europos Sąjungos ir kitos tarptautinės finansinės paramos lėšomis finansuojamiems tęstinės veiklos projektams užbaigti;
5) perskirstyti pagal sudarytas finansinių priemonių finansavimo sutartis Europos Sąjungos struktūrinių fondų lėšomis finansuotų ar finansuojamų finansinių priemonių grįžusias ir (ar) grįšiančias lėšas, įvertinus atitinkamo asignavimų valdytojo pateiktą siūlymą dėl grįžusių ir (ar) grįšiančių lėšų panaudojimo ir atsižvelgiant į tai, kad grįžusios ir (ar) grįšiančios lėšos turi būti naudojamos pagal tas pačias arba kitas finansines priemones, vadovaujantis konkrečiais Europos Sąjungos teisės aktų, reglamentuojančių Europos Sąjungos struktūrinių fondų lėšų administravimą, reikalavimais;
>>> 6) perskirstyti asignavimus, naudojamus Lietuvos Respublikos laikinojo solidarumo įnašo įstatyme nustatytam laikinojo solidarumo įnašo lėšų panaudojimo tikslui pasiekti, tarp Lietuvos Respublikos krašto apsaugos ministerijos ir Lietuvos Respublikos susisiekimo ministerijos;
7) perskirstyti valstybės biudžeto asignavimus tarp asignavimų valdytojų, jų programų, investavimo sričių, valstybės funkcijų ir ekonominės klasifikacijos straipsnių, tarp valstybės biudžeto asignavimų valdytojų ir savivaldybių pagal priimtus teisės aktus dėl įstaigų pertvarkymo, reorganizavimo, likvidavimo, funkcijų konsolidavimo, funkcijų perdavimo arba biudžetinės ar kitos įstaigos savininko teisių ir pareigų perdavimo, naujų asignavimų valdytojų atsiradimo;
8) Teisėjų tarybos teikimu 2 kartus per metus perskirstyti šio įstatymo 2 priede teismams (išskyrus Lietuvos Respublikos Konstitucinį Teismą) numatytus valstybės biudžeto asignavimus tarp teismų (išskyrus Konstitucinį Teismą), atsižvelgiant į teismų programų įgyvendinimo duomenis;
9) skirti iš Kelių priežiūros ir plėtros programos finansavimo lėšų 40 000 tūkst. eurų magistralinio kelio A14 Vilnius–Utena rekonstravimo, kapitalinio remonto darbams finansuoti, netaikant Lietuvos Respublikos kelių priežiūros ir plėtros programos finansavimo įstatymo 9 straipsnio 5 ir 6 dalyse nustatytų procentinių dydžių.
2. Šio įstatymo 4 priede nurodytoms įstaigoms, kurių vadovai yra asignavimų valdytojai, suteikiama teisė perskirstyti specialias tikslines dotacijas tarp savivaldybių ir  […]
3. Finansų ministerijai suteikiamos teisės:
1) skolintis valstybės vardu, kai yra poreikis ir kai dėl to nėra pažeidžiamos šio įstatymo 11 ir 18 straipsnių nuostatos, šiems tikslams: su valstybės skola susijusioms  […]
2) leisti įmokėtų biudžetinių įstaigų pajamų, gautos Europos Sąjungos ir kitos tarptautinės finansinės paramos laikinai laisvas lėšas grąžintinai naudoti valstybės biudže […]
3) kompensuoti Lietuvos Respublikos atstovų kelionių į Europos Sąjungos Tarybos darbo organų susitikimus išlaidas iš Finansų ministerijos asignavimuose numatytų lėšų ir į […]
4) kompensuoti 2014–2021 metų Europos ekonominės erdvės ir Norvegijos finansinių mechanizmų programų partnerių, programų operatorių ir kitų susijusių institucijų atstovų  […]
5) paskirstyti tradicinių Lietuvos bažnyčių ir religinių organizacijų vadovybėms lėšas, numatytas Finansų ministerijos asignavimuose tradicinių Lietuvos religinių bendruo […]
6) asignavimų valdytojams patvirtinus pažangos priemones, paskirstyti šio įstatymo 9 priede numatytas pažangos lėšas pažangos priemonėms įgyvendinti šio įstatymo 9 priede […]
4. Švietimo, mokslo ir sporto ministerijai suteikiamos teisės:
1) paskirstyti pagal aukštąsias mokyklas Švietimo, mokslo ir sporto ministerijos asignavimuose numatytas lėšas, skirtas studentų, 2024 metais priimamų studijuoti pagal tr […]
2) paskirstyti pagal savivaldybes ir valstybines mokyklas, vykdančias ikimokyklinio, priešmokyklinio, bendrojo ugdymo ir profesinio mokymo programas, Švietimo, mokslo ir  […]
3) paskirstyti savivaldybėms Švietimo, mokslo ir sporto ministerijos asignavimuose profesiniam orientavimui, taip pat neformaliajam vaikų švietimui numatytas lėšas, kuria […]
4) paskirstyti pagal valstybines mokslo ir studijų institucijas Švietimo, mokslo ir sporto ministerijos asignavimuose numatytas lėšas, skirtas šių institucijų tinklui opt […]
5) paskirstyti pagal savivaldybes Švietimo, mokslo ir sporto ministerijos asignavimuose numatytas lėšas, skirtas socialinę riziką patiriančių vaikų ikimokykliniam ugdymui […]
5. Krašto apsaugos ministerijai, suderinus su Finansų ministerija, suteikiamos teisės:
1) perskirstyti asignavimus tarp Krašto apsaugos ministerijos tęstinės veiklos priemonių, skirtų turtui įsigyti, mažinant asignavimus į Valstybės investicijų 2024–2025 me […]
2) naudoti strateginėms ir neliečiamosioms atsargoms kaupti viršijant Seimo patvirtintas bendras asignavimų sumas 2023 metais nepanaudotus valstybės biudžeto asignavimus, […]
3) paskirstyti savivaldybėms Krašto apsaugos ministerijos asignavimuose numatytas lėšas, skirtas privažiuojamiesiems prie krašto apsaugos objektų vietinės reikšmės keliam […]
6. Lietuvos Respublikos kultūros ministerijai, Švietimo, mokslo ir sporto ministerijai ir Lietuvos Respublikos užsienio reikalų ministerijai suteikiama teisė teikti dotac […]
7. Kultūros ministerijai suteikiama teisė paskirstyti Kultūros ministerijos asignavimuose numatytas lėšas savivaldybių viešosioms bibliotekoms knygoms ir kitiems dokument […]
8. Lietuvos Respublikos ekonomikos ir inovacijų ministerijai suteikiamos teisės:
1) skirti lėšas investuotojams, vykdant įsipareigojimus, nustatytus investicijų sutartyse, sudarytose vadovaujantis Lietuvos Respublikos investicijų įstatymo 13 straipsni […]
2) įgalioti Informacinės visuomenės plėtros komitetą vykdyti pagal 2007–2013 metų Ekonomikos augimo veiksmų programos 3 prioritetą „Informacinė visuomenė visiems“ įgyvend […]
9. Asignavimų valdytojams suteikiama teisė, suderinus su Finansų ministerija, naudoti Europos Sąjungos ir kitos tarptautinės finansinės paramos lėšų viršplanines įmokas į […]

### f82372ab7d36
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2026-06-17: Lietuvos Respublikos laikinojo solidarumo įnašo įstatymas
Register: the cited law is not in force since 2026-06-17.

---

## Lietuvos Respublikos paramos būstui įsigyti ar išsinuomoti įstatymas
Citing article, whole:
25 straipsnis. Savivaldybės būsto ir pagalbinio ūkio paskirties pastatų pardavimo atvejai
1. Savivaldybei nuosavybės teise priklausantis būstas savivaldybės tarybos sprendimu parduodamas kaina, kuri nustatoma pagal rinkos vertę, apskaičiuotą Lietuvos Respublikos turto ir verslo vertinimo pagrindų įstatymo nustatyta tvarka, ir kuri mažinama remiantis pardavimo metu Lietuvos statistikos departamento apskaičiuotu gyvenamųjų pastatų statybos sąnaudų elementų kainų pokyčiu, palyginti su 1998 m. liepos 1 d. gyvenamųjų pastatų statybos sąnaudų elementų kainomis. Šioje dalyje nustatyta tvarka apskaičiuota kaina papildomai mažinama 50 procentų. Savivaldybei nuosavybės teise priklausantis būstas parduodamas šiais atvejais:“
>>> 1) kai būstą perka nuomininkai, kuriems Butų privatizavimo įstatyme nustatyta tvarka Lietuvos Respublikos Seimo sudaryta Butų privatizavimo komisija iki 1998 m. liepos 1 d. buvo išdavusi leidimus privatizuoti nuomojamus būstus pagal Butų privatizavimo įstatymą;
>>> 2) kai būstą perka nuomininkai, kuriems teismo sprendimu pripažinta teisė privatizuoti jų nuomojamus būstus pagal Butų privatizavimo įstatymą;
>>> 3) kai būstą perka nuomininkai, kurie yra iškeldinti arba dėl kurių yra priimtas sprendimas iškeldinti juos iš avarinių būstų ir patalpų, įrašytų į griaunamų namų sąrašą pagal miesto (miestelio) plėtros planą arba į visuomenės poreikiams paimamų pastatų, kurių dėl to nebuvo galima privatizuoti pagal Butų privatizavimo įstatymą, sąrašą;
>>> 4) kai patalpų savininkai perka pagal Butų privatizavimo įstatymą privatizuotų būstų papildomą naudingąjį plotą, atsiradusį atlikus privatizuoto buto inventorizaciją, taip pat plotą, atsiradusį savivaldybės tarybos sutikimu išplėtus privatizuoto buto naudingąjį plotą arba sumažinus gyvenamojo namo bendrojo naudojimo patalpų plotą (bendrabučių privatizavimo ir pertvarkymo į butus atvejais);
5) kai Vyriausybės ar jos įgaliotos institucijos nustatyta tvarka parduodami nuomos pagrindais suteikti būstai grįžusiems į Lietuvos Respubliką reabilituotiems politiniams kaliniams, tremtiniams ar jų našlėms (našliams) ir jų vaikams;
6) kai būstą perka nuomininkai, gyvenantys būstuose, kurie negrąžinti religinėms bendruomenėms ar bendrijoms, taip pat nuomininkai, kuriems suteikti kiti būstai, iškeldinus juos iš religinėms bendruomenėms ar bendrijoms grąžintų būstų;
7) atvejais, kurie yra nustatyti Lietuvos Respublikos piliečių nuosavybės teisių į išlikusį nekilnojamąjį turtą atkūrimo įstatyme ir (arba) kituose teisės aktuose, susijusiuose su jo įgyvendinimu.
2. Už rinkos vertę, apskaičiuotą pagal Turto ir verslo vertinimo pagrindų įstatymą, Civiliniame kodekse nustatyta tvarka įvertinus parduodamo objekto vertę pakeitusias nuomininko investicijas, savivaldybės tarybos sprendimu gali būti parduodami šie savivaldybei nuosavybės teise priklausantys būstai ir pagalbinio ūkio paskirties pastatai bei jų dalys:
1) kambariai ir butai, kuriuos sudaro tik viena patalpa su bendro naudojimo patalpų dalimi (ir jų priklausiniai), esantys iš dalies parduodamame bute ar gyvenamajame name, teikiant pirmenybę šio buto ar gyvenamojo namo bendraturčiams, taip pat patuštinti bendrabučių kambariai, kurie savivaldybės administracijos sprendimu gali būti priskirti greta esančių parduotų būstų savininkams, kad būtų sudarytos sąlygos bendrabučio kambarius pertvarkyti į butus;
2) būstų savininkų teisėtai naudojami pagalbinio ūkio paskirties pastatai, jų dalys (išskyrus laikinus pastatus), kitos pagalbinio ūkio paskirties patalpos, inžineriniai statiniai, teikiant pirmenybę šių būstų savininkams (bendraturčiams);
3) gyvenamųjų namų valdose esantys pagalbinio ūkio paskirties pastatai, jų dalys, teisėtai naudojami inžineriniai statiniai, šių namų savininkams teikiant pirmenybę pagal šio straipsnio 3 dalį;
4) būstų ir pagalbinio ūkio paskirties pastatų bendrosios dalinės nuosavybės dalis, tenkanti savivaldybės būstams ir pagalbinio ūkio paskirties pastatams, ar jos dalis pagal Civilinio kodekso 4.82 straipsnio 2 dalyje nustatytas sąlygas – bendraturčiams arba tretiesiems asmenims, kai ši bendrosios nuosavybės dalis ar jos dalis savivaldybės butų ir kitų patalpų valdytojo ar savininko pagal Valstybės ir savivaldybių turto valdymo, naudojimo ir disponavimo juo įstatymą priimtu sprendimu yra pripažinta nereikalinga arba netinkama (negalima) naudoti reikmėms, susijusioms su valstybės ar savivaldybės butų ar kitų patalpų naudojimu. Parduodant bendrosios nuosavybės dalį, taikomos Civilinio kodekso 4.79 straipsnio nuostatos;
5) savivaldybės būstai, kurie nuomojami ne socialinio būsto nuomos sąlygomis ir kuriuose nuomininkai yra išgyvenę ne trumpiau kaip 5 metus nuo būsto nuomos sutarties sudarymo dienos, neatsižvelgiant į taikytas būsto nuomos sąlygas.
3. Jeigu ketinama pirkti pagalbinio ūkio paskirties pastatus, jų dalis, inžinerinius statinius, kurių pardavimas numatytas šio straipsnio 2 dalies 3 punkte, tų pastatų valdytojas privalo raštu tai pranešti gyvenamojo namo savininkams ir pasiūlyti juos įsigyti pagal šį įstatymą. Jeigu gyvenamojo namo savininkai per vieną mėnesį nuo pasiūlymo įsigyti pagalbinio ūkio paskirties pastatus, jų dalis, inžinerinius statinius pateikimo dienos raštu nepareiškia pageidavimo juos įsigyti pagal šį įstatymą, jie gali būti parduodami pagal Valstybės ir savivaldybių turto valdymo, naudojimo ir disponavimo juo įstatymą.
4. Asmenys ir šeimos, įsigiję savivaldybės būstą ir pagalbinio ūkio paskirties pastatus šiame straipsnyje numatytais atvejais, parama būstui įsigyti ar išsinuomoti gali pasinaudoti tik praėjus 5 metams nuo savivaldybės būsto ir pagalbinio ūkio paskirties pastatų nuosavybės teisės perėjimo dienos, išskyrus asmenis ir šeimas, netekusius nusipirkto savivaldybės būsto ir pagalbinio ūkio paskirties pastatų dėl gaisrų, potvynių, stiprių vėjų ar kitų nuo žmogaus valios nepriklausančių aplinkybių.
5. Savivaldybės taryba tvirtina parduodamų savivaldybės būstų ir pagalbinio ūkio paskirties pastatų sąrašą, kurį skelbia savivaldybės interneto svetainėje.

### ee609fb2deb3
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2001-01-01: Butų privatizavimo įstatymas
Register: the cited law is not in force since 2001-01-01.

### 1d9333a24f2b
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2001-01-01: Butų privatizavimo įstatymas
Register: the cited law is not in force since 2001-01-01.

### b2f19c1c9ea4
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2001-01-01: Butų privatizavimo įstatymas
Register: the cited law is not in force since 2001-01-01.

### 8917a838b914
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2001-01-01: Butų privatizavimo įstatymas
Register: the cited law is not in force since 2001-01-01.

---

## Lietuvos Respublikos 2009 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas
Citing article, whole:
7 straipsnis. Valstybės garantijų ir garantijų institucijų prisiimtų įsipareigojimų su valstybės garantija limitai
1. Nustatyti, kad 2009 metais naujos valstybės garantijos nebus teikiamos, išskyrus atvejus, kai valstybės garantijos teikiamos pagal atskirą Lietuvos Respublikos Seimo priimtą įstatymą dėl bankų gaunamų paskolų ar kitaip prisiimamų finansinių įsipareigojimų siekiant stiprinti bankų sistemos Lietuvoje finansinį stabilumą ir patikimumą, suteiktoms paskoloms su valstybės garantija grąžinti ir šio straipsnio 3 ir 5 dalyse nurodytiems prisiimamiems įsipareigojimams užtikrinti.
2. Nustatyti, kad suteiktų garantijų pagal atskirą Lietuvos Respublikos Seimo priimtą įstatymą dėl bankų gaunamų paskolų ar kitaip prisiimamų finansinių įsipareigojimų siekiant stiprinti bankų sistemos Lietuvoje finansinį stabilumą ir patikimumą suma negali viršyti 3 000 000 tūkst. litų.
>>> 3. Nustatyti, kad garantijų institucijų prisiimtų įsipareigojimų, kuriems suteikta valstybės garantija, suma negali viršyti 1 188 000 tūkst. litų, iš kurių 100 000 tūkst. litų limitas nustatomas garantijų institucijos (institucijų) išduodamoms garantijoms pagal Valstybės specialiųjų garantijų dėl eksporto kredito draudimo įstatymą.
4. Nustatyti, kad į garantijų institucijų prisiimtų įsipareigojimų su valstybės garantija limitą neįtraukiama garantijų institucijų įsipareigojimų dalis, kuri yra pergarantuota finansinių institucijų, turinčių aukščiausią kredito reitingą (AAA), suteiktą tarptautinių reitingų agentūrų Moody’s ir (arba) Standard & Poor’s.
5. Nustatyti, kad valstybės prisiimtų garantinių įsipareigojimų dėl studentams teikiamų paskolų suma negali viršyti 100 000 tūkst. litų.

### dfe955457352
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2013-01-01: Lietuvos Respublikos valstybės specialiųjų garantijų dėl eksporto kredito draudimo įstatymas
Register: the cited law is not in force since 2013-01-01.

---

## Lietuvos Respublikos miškų įstatymas
Citing article, whole:
9 straipsnis. Miško valdytojų, savininkų ir naudotojų pareigos
1. Miškai turi būti tvarkomi pagal nepertraukiamo naudojimo principą, kad mediena bei kiti miško ištekliai būtų nuolat tiekiami ir būtų išlaikyta metinė ar periodinė pusiausvyra tarp medienos prieaugio ir jos naudojimo masto.
2. Miško valdytojai, savininkai ir naudotojai privalo saugoti miškus nuo gaisrų, kenkėjų, ligų ir kitų neigiamų veiksnių, laiku ir tinkamai atkurti iškirstą mišką, mišką naudoti tokiais būdais, kurie padėtų mažinti neigiamą poveikį aplinkai, racionaliai ūkininkauti miško žemėje (miške), palaikyti dirvožemio našumą, saugoti biologinę įvairovę, laikytis įstatymų ir kitų teisės aktų nustatytų reikalavimų.
3. Miško naudotojai privalo sutvarkyti naudojant mišką sudarkytus miško plotus taip, kad jie tiktų naudoti pagal paskirtį, tausoti miško kelius, sausinimo sistemas ir kitus technologinius įrenginius, nepažeisti miško valdytojų, savininkų ir kitų naudotojų teisių bei teisėtų interesų.
4. Miško valdytojai ir naudotojai valstybiniuose miškuose privalo laikytis Nenukirsto valstybinio miško skyrimo ir pardavimo taisyklių. Šias taisykles tvirtina Vyriausybė. Valstybiniuose miškuose medienos ruošėjai per miško naudojimo leidime nustatytus terminus, įskaitant pratęstus terminus, privalo iškirsti mišką ir išvežti pagamintą medieną. Miško kirtimo ir pagamintos medienos išvežimo terminai, jeigu medienos ruošėjai pageidauja, pratęsiami iki 6 mėnesių. Per nustatytą terminą, įskaitant ir pratęstąjį, neiškirstas miškas ir neišvežta žaliavinė mediena neatlygintinai pereina miško valdytojui. Miško kirtimo ir pagamintos medienos išvežimo terminų nustatymą reglamentuoja Nenukirsto valstybinio miško skyrimo ir pardavimo taisyklės.
5. Miško savininkai privalo laikytis šio įstatymo, Privačių miškų tvarkymo ir naudojimo nuostatų bei kitų teisės aktų, taip pat privalomų vykdyti miškotvarkos projekto dalių – pagrindinių kirtimų dešimtmečio normos, miško atkūrimo bei aplinkosaugos reikalavimų.
6. Draudžiama atlikti kirtimus ir naudoti kitus miško išteklius negavus nustatyta tvarka išduoto leidimo, kai pagal galiojančius teisės aktus toks leidimas reikalingas.
7. Draudžiama ištraukti ar išvežti savavališkai iškirstus medžius ir krūmus, augusius miško žemėje, ir pagamintą apvaliąją medieną, jei tai pažeidžia aplinkos ministro nustatytą savavališkai iškirstų medžių ir krūmų, augusių miško žemėje, ir pagamintos apvaliosios medienos ištraukimo arba išvežimo tvarką.
>>> 8. Privačių miškų savininkai Aplinkos ministerijos ir Statistikos departamento nustatyta tvarka teikia informaciją ir statistikos duomenis apie miškų ūkio veiklą savo valdose.
9. Apvaliosios medienos ir nenukirsto miško matavimo ir tūrio nustatymo, apvaliosios medienos apskaitos, klasifikavimo ir ženklinimo tvarką nustato Aplinkos ministerija.

### 388cab808be7
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Statistikos departamentas“, kuri paskutinį teisės aktą registre priėmė 2011-05-13
Register: „Statistikos departamentas“ adopted 63 acts, the first 2010-09-03, the last 2011-05-13.

---

## LIETUVOS RESPUBLIKOS CIVILINIO KODEKSO 2.46, 2.47, 2.54, 2. 57, 2.62, 2.63, 2.64, 2.66, 2.68, 2.70, 2.110 IR 2.184 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Citing article, whole:
14 straipsnis. Įstatymo įsigaliojimas ir įgyvendinimas
1. Šis įstatymas, išskyrus 1, 6, 7, 9 ir 10 straipsnius ir šio straipsnio 3 dalį, įsigalioja 2024 m. rugsėjo 1 d.
2. Šio įstatymo 1, 6, 7, 9 ir 10 straipsniai įsigalioja 2025 m. sausio 15 d.
3. Lietuvos Respublikos Vyriausybė iki 2024 m. rugpjūčio 31 d. priima šio įstatymo įgyvendinamuosius teisės aktus.
4. Valstybės ar savivaldybių institucijų teisės aktai, kuriais patvirtinti viešųjų juridinių asmenų steigimo dokumentai ir kurie iki šio įstatymo įsigaliojimo dienos nebuvo paskelbti Teisės aktų registre, taip pat Lietuvos Respublikos civilinio kodekso 2.46 straipsnio 3 dalyje nurodyti teisės aktai, kurie iki šio įstatymo įsigaliojimo dienos nebuvo paskelbti Teisės aktų registre, turi būti paskelbti Teisės aktų registre ir šių teisės aktų identifikaciniai kodai Teisės aktų registre turi būti pateikti Juridinių asmenų registro tvarkytojui ne vėliau kaip iki 2025 m. gruodžio 31 d.
5. Šio straipsnio 4 dalyje nurodytų teisės aktų, kurie iki šio įstatymo įsigaliojimo dienos buvo paskelbti Teisės aktų registre, identifikaciniai kodai Teisės aktų registre turi būti pateikti Juridinių asmenų registro tvarkytojui pirmą kartą po šio įstatymo įsigaliojimo dienos keičiant viešojo juridinio asmens steigimo dokumentus, bet ne vėliau kaip iki 2025 m. gruodžio 31 d.
6. Valstybės ar savivaldybių institucijų teisės aktai, kuriais patvirtinti daugiau negu vieno viešojo juridinio asmens steigimo dokumentai, turi būti pripažinti netekusiais galios ir vietoj jų priimti nauji teisės aktai, atitinkantys šio įstatymo 1 straipsniu pakeisto Civilinio kodekso 2.46 straipsnio 7 dalyje nustatytą reikalavimą. Šių teisės aktų identifikaciniai kodai Teisės aktų registre turi būti pateikti Juridinių asmenų registro tvarkytojui ne vėliau kaip iki 2025 m. gruodžio 31 d.
7. Juridiniai asmenys, iki šio įstatymo įsigaliojimo dienos įgiję juridinio asmens, kuriam inicijuojamas likvidavimas, statusą, šį statusą gali atšaukti šio įstatymo 11 straipsniu pakeistoje Civilinio kodekso 2.70 straipsnio 5 dalyje nustatyta tvarka Juridinių asmenų registro tvarkytojui pateikę joje nurodytus dokumentus.
8. Jeigu iki šio įstatymo įsigaliojimo dienos Civilinio kodekso 2.70 straipsnio 5 dalyje nustatyta tvarka į teismą su prašymu atšaukti inicijuojamą juridinio asmens likvidavimą yra kreipęsis juridinio asmens dalyvis ar valdymo organo narys ir teismas šį prašymą yra priėmęs, prašymas baigiamas nagrinėti iki šio įstatymo įsigaliojimo dienos galiojusia tvarka.
>>> 9. Juridinių asmenų registro tvarkytojas ne vėliau kaip iki 2025 m. sausio 1 d. atlieka Juridinių asmenų registro nuostatuose nustatytus veiksmus, reikalingus juridiniams asmenims, iki 2023 m. rugsėjo 1 d. įgijusiems likviduojamo juridinio asmens statusą, išregistruoti.
10. Jeigu juridinis asmuo likviduojamo juridinio asmens statusą yra įgijęs nuo 2023 m. rugsėjo 1 d. iki 2024 m. rugsėjo 1 d., juridinis asmuo turi būti likviduotas ne vėliau kaip iki 2025 m. rugsėjo 1 d. Jeigu iki 2025 m. rugsėjo 1 d. juridinio asmens likvidavimo procedūros neužbaigiamos ir juridinis asmuo iš Juridinių asmenų registro neišregistruojamas, Juridinių asmenų registro nuostatuose nustatytus veiksmus, reikalingus likviduojamam juridiniam asmeniui išregistruoti, atlieka Juridinių asmenų registro tvarkytojas.
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
Respublikos Prezidentas Gitanas Nausėda

### x3691150997b
Tool says: a time limit had passed before the law was adopted.
Details: terminas 2023-09-01 ankstesnis už priėmimo datą 2024-05-16 | limit: 2023-09-01, adopted: 2024-05-16

---

## Lietuvos Respublikos įmonių ir įmonių grupių atskaitomybės įstatymas
Citing article, whole:
42 straipsnis. Įstatymų pripažinimas netekusiais galios
Įsigaliojus šiam įstatymui, netenka galios:
1) Lietuvos Respublikos įmonių atskaitomybės įstatymas Nr. IX-575 su visais pakeitimais ir papildymais;
2) Lietuvos Respublikos įmonių grupių konsoliduotosios atskaitomybės įstatymas Nr. IX-576 su visais pakeitimais ir papildymais.
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
Respublikos Prezidentas Gitanas Nausėda
Lietuvos Respublikos
įmonių ir įmonių grupių
atskaitomybės įstatymo
priedas
ĮGYVENDINAMI EUROPOS SĄJUNGOS TEISĖS AKTAI
1. 2002 m. liepos 19 d. Europos Parlamento ir Tarybos reglamentas (EB) Nr. 1606/2002 dėl tarptautinių apskaitos standartų taikymo.
>>> 2. 2023 m. rugpjūčio 13 d. Komisijos reglamentas (EB) 2023/1803, kuriuo pagal Europos Parlamento ir Tarybos reglamentą (EB) Nr. 1606/2002 priimami tam tikri tarptautiniai apskaitos standartai.
3. 2013 m. birželio 26 d. Europos Parlamento ir Tarybos direktyva 2013/34/ES dėl tam tikrų rūšių įmonių metinių finansinių ataskaitų, konsoliduotųjų finansinių ataskaitų ir susijusių pranešimų, kuria iš dalies keičiama Europos Parlamento ir Tarybos direktyva 2006/43/EB ir panaikinamos Tarybos direktyvos 78/660/EEB ir 83/349/EEB, su paskutiniais pakeitimais, padarytais 2021 m. lapkričio 24 d. Europos Parlamento ir Tarybos direktyva (ES) 2021/2101 ir 2022 m. gruodžio 14 d. Europos Parlamento ir Tarybos direktyva (ES) 2022/2464, kuria iš dalies keičiamas Reglamentas (ES) Nr. 537/2014, Direktyva 2004/109/EB, Direktyva 2006/43/EB ir Direktyva 2013/34/ES dėl įmonių informacijos apie tvarumą teikimo.
4. 2017 m. gegužės 17 d. Europos Parlamento ir Tarybos direktyva (ES) 2017/828, kuria iš dalies keičiamos Direktyvos 2007/36/EB nuostatos, susijusios su akcininkų ilgalaikio dalyvavimo skatinimu.
5. 2023 m. spalio 17 d. Komisijos deleguotoji direktyva (ES) 2023/2775, kuria dėl labai mažų, mažųjų, vidutinių ir didžiųjų įmonių ar grupių dydžio kriterijų koregavimo iš dalies keičiama Europos Parlamento ir Tarybos direktyva 2013/34/ES.
6. 2022 m. lapkričio 23 d. Europos Parlamento ir Tarybos direktyva (ES) 2022/2381 dėl biržinių bendrovių direktorių pareigas einančių asmenų lyčių pusiausvyros gerinimo ir susijusių priemonių.
7. 2025 m. balandžio 14 d. Europos Parlamento ir Tarybos direktyva (ES) 2025/794, kuria iš dalies keičiamos direktyvos (ES) 2022/2464 ir (ES) 2024/1760, kiek tai susiję su datomis, nuo kurių valstybės narės turi taikyti tam tikrus įmonių informacijos apie tvarumą teikimo ir įmonių tvarumo išsamaus patikrinimo reikalavimus.
8. 2026 m. vasario 24 d. Europos Parlamento ir Tarybos direktyva (ES) 2026/470, kuria iš dalies keičiamos direktyvos 2006/43/EB, 2013/34/ES, (ES) 2022/2464 ir (ES) 2024/1760, kiek tai susiję su tam tikrais įmonių tvarumo atskaitomybės reikalavimais ir tam tikrais įmonių tvarumo išsamaus patikrinimo reikalavimais.
_____________________
Pakeitimai:
1.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos įmonių ir įmonių grupių atskaitomybės įstatymo Nr. XIV-2811 3, 24 straipsnių ir priedo pakeitimo įstatymas
2.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos įmonių ir įmonių grupių atskaitomybės įstatymo Nr. XIV-2811 1, 2, 3, 4, 16, 17, 19, 20, 23, 31, 32, 35, 36, 37, 40, 41 straipsnių ir priedo pakeitimo įstatymas
3.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos įmonių ir įmonių grupių atskaitomybės įstatymo Nr. XIV-2811 41 straipsnio ir priedo pakeitimo įstatymas

### x1fbba16578f
Tool says: the date of a cited EU act differs from other citations.
Details: cituojamo akto data ar numeris nesutampa | cited: 2023-08-13, key: ['EU', 'reglament', '2023/1803'], dates: {'2023-08-13': 1, '2023-09-13': 1}

---

## Lietuvos Respublikos akcinių bendrovių įstatymas
Citing article, whole:
50 straipsnis.
>>> 1. Akcinės bendrovės ir uždarosios akcinės bendrovės turi pataisyti savo įstatus pagal šį įstatymą ir įregistruoti juos per 9 mėnesius nuo šio įstatymo įsigaliojimo Įmonių rejestro įstatymo nustatyta tvarka. Per šį laiką neperregistravusios įstatų bendrovės likviduojamos Lietuvos Respublikos Vyriausybės nustatyta tvarka.
2. Akcinės bendrovės ir uždarosios akcinės bendrovės, kurių įstatinis kapitalas mažesnis už šio įstatymo nustatytą minimalų dydį, per 2 metus nuo įstatymo paskelbimo turi atitinkamai padidinti bendrovės įstatinį kapitalą. Bendrovės, neįvykdžiusios šio reikalavimo, turi būti reorganizuotos arba likviduotos Lietuvos Respublikos įstatymų nustatyta tvarka.
3. Valstybinės ir valstybinės akcinės įmonės, išskyrus valstybines įmones, kurių Lietuvos Respublikos Vyriausybė nenumato iki 2000 metų nei akcionuoti, nei privatizuoti, taip pat individualios (personalinės) įmonės, kurioms suteiktos juridinio asmens teisės, turi būti reorganizuotos į bendroves Lietuvos Respublikos Vyriausybės nustatyta tvarka ir per 9 mėnesius nuo šio įstatymo įsigaliojimo įregistruotos Lietuvos Respublikos įmonių rejestre. Nurodytas laikas įmonėms, tęsiančioms privatizavimą pagal Valstybinio turto pirminio privatizavimo įstatymą, skaičiuojamas nuo jų privatizavimo termino pabaigos. Lietuvos Respublikos Vyriausybė turi parengti ir iki 1994 m. lapkričio 1 d. pateikti Seimui tvirtinti tokių įmonių sąrašą (nurodydama įstatinį kapitalą) ir Lietuvos Respublikos valstybės ir savivaldybių įmonių įstatymo projektą.
4. Lietuvos Respublikoje įregistruoto komercinio (akcinio) banko akcijų bendra vertė kitose bendrovėse, išskyrus komercinius (akcinius) bankus ir tiesiogiai bankus aptarnaujančias bendroves, negali būti didesnė kaip 10 procentų banko pagrindinio kapitalo, įregistruoto Lietuvos banke.
5. Lietuvos Respublikos akcinių bendrovių įstatymą (Žin., 1990, Nr. 24-594; 1993, Nr. 52-996, Nr. 62-1169) pripažinti netekusiu galios.
6. Neteko galios 1994-12-31.
6. Lietuvos Respublikos valstybinių įmonių įstatymas (Žin., 1990, Nr. 30-709; 1991, Nr. 4-107; 1992, Nr. 30-914; 1993, Nr. 31-710, Nr. 32-730, Nr. 49-963, Nr. 52-995, Nr. 62-1169) galioja tik valstybinėms įmonėms, kurios įrašytos šio straipsnio trečiojoje dalyje nustatytame įmonių sąraše.
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
RESPUBLIKOS PREZIDENTAS ALGIRDAS BRAZAUSKAS
Pakeitimai:
1.
Lietuvos Respublikos Seimas, Įstatymas
Dėl Lietuvos Respublikos akcinių bendrovių įstatymo pakeitimo
2.
Lietuvos Respublikos Seimas, Įstatymas
Dėl Lietuvos Respublikos akcinių bendrovių įstatymo papildymo
3.
Lietuvos Respublikos Seimas, Įstatymas
Dėl Lietuvos Respublikos akcinių bendrovių įstatymo 50 straipsnio pakeitimo ir papildymo
4.
Lietuvos Respublikos Seimas, Įstatymas
Dėl Lietuvos Respublikos akcinių bendrovių įstatymo pakeitimo ir papildymo
5.
Lietuvos Respublikos Seimas, Įstatymas
Dėl Lietuvos Respublikos akcinių bendrovių įstatymo 45 straipsnio laikino papildymo
6.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos akcinių bendrovių įstatymo 20, 45 straipsnių pakeitimo ir papildymo laikinasis įstatymas
7.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos akcinių bendrovių įstatymo 20 ir 27 straipsnių pakeitimo ir papildymo įstatymas
8.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos akcinių bendrovių įstatymo 43 straipsnio papildymo įstatymas
9.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos akcinių bendrovių įstatymo 10 ir 11 straipsnių papildymo įstatymas
10.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos akcinių bendrovių įstatymo pakeitimo ir papildymo įstatymas
11.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos akcinių bendrovių įstatymo 13 straipsnio papildymo įstatymas
12.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos akcinių bendrovių įstatymo 13 straipsnio pakeitimo įstatymas
13.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos akcinių bendrovių įstatymo 43 ir 45 straipsnių pakeitimo įstatymas
14.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos akcinių bendrovių įstatymo 24 ir 26 straipsnių papildymo įstatymas
15.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos akcinių bendrovių įstatymo 10, 20, 37, 37(1), 43, 45 straipsnių pakeitimo ir papildymo įstatymas

### e45da62d1116
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2004-01-01: Lietuvos Respublikos įmonių rejestro įstatymas
Register: the cited law is not in force since 2004-01-01.

---

## LIETUVOS RESPUBLIKOS REGLAMENTUOJAMŲ PROFESINIŲ KVALIFIKACIJŲ PRIPAŽINIMO ĮSTATYMAS 2008 m. balandžio 3 d. Nr. X-1478 Vilnius
Citing article, whole:
19 straipsnis. Pranešimo (notifikavimo) procedūra
1. Lietuvos Respublika praneša (notifikuoja) Europos Komisijai apie savo priimtus įstatymus ir kitus teisės aktus dėl formalios kvalifikacijos įrodymų išdavimo šio įstatymo III dalies III skyriuje nurodytoms profesijoms.
2. Lietuvos Respublika taip pat praneša (notifikuoja) kitoms valstybėms narėms dėl šio skyriaus 8 skirsnyje nurodytų formalios kvalifikacijos įrodymų.
3. Lietuvos Respublikos Vyriausybė paskiria institucijas šio straipsnio 1 ir 2 dalyse numatytoms funkcijoms atlikti.
4. Į šio straipsnio 1 dalyje nurodytą pranešimą įtraukiama informacija apie studijų programų trukmę ir turinį.
5. Šio straipsnio 1 dalyje nurodytas pranešimas perduodamas per IMI.

### x310f8511c27
Tool says: a time limit had passed before the law was adopted.
Details: terminas 1991-08-20 ankstesnis už priėmimo datą 2008-04-03 | limit: 1991-08-20, adopted: 2008-04-03

### x62a104f6428
Tool says: a time limit had passed before the law was adopted.
Details: terminas 1991-06-25 ankstesnis už priėmimo datą 2008-04-03 | limit: 1991-06-25, adopted: 2008-04-03
