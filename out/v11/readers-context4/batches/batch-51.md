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

## LIETUVOS RESPUBLIKOS FARMACIJOS ĮSTATYMO NR. X-709 1, 2, 8, 9, 11, 12, 13, 14, 15, 17, 18, 20, 25, 27, 29, 33, 34, 35, 35^1, 36, 40, 48, 49, 51, 52, 53, 54, 55,
Citing article, whole:
27 straipsnis. 54 straipsnio pakeitimas
Pakeisti 54 straipsnį ir jį išdėstyti taip:
„54 straipsnis. Rizikos valdymo sistemos taikymas
>>> 1. Reikalavimas turėti vaistinio preparato rizikos valdymo sistemą, nurodytą šio įstatymo 53 straipsnio 2 dalies 5 punkte, netaikomas dėl vaistinių preparatų, įregistruotų iki 2012 m. liepos 21 d., išskyrus šio straipsnio 2 dalyje nustatytą atvejį.
>>> 2. Valstybinė vaistų kontrolės tarnyba turi teisę įpareigoti vaistinio preparato registruotoją turėti veikiančią konkretaus vaistinio preparato, įregistruoto iki 2012 m. liepos 21 d., rizikos valdymo sistemą, jeigu yra abejonių dėl rizikos, kuri gali turėti įtakos registruoto vaistinio preparato naudos ir rizikos santykiui. Tuo tikslu Valstybinė vaistų kontrolės tarnyba įpareigoja vaistinio preparato registruotoją pateikti išsamų rizikos valdymo sistemos, kurią jis planuoja įdiegti dėl atitinkamo vaistinio preparato, aprašą. Tokių įpareigojimų nustatymas turi būti pagrįstas, apie tai turi būti pranešama raštu, nurodant rizikos valdymo sistemos išsamaus aprašo pateikimo terminą.
3. Jeigu vaistinio preparato registruotojas nori pateikti rašytines pastabas dėl įpareigojimo turėti veikiančią konkretaus vaistinio preparato, įregistruoto iki 2012 m. liepos 21 d., rizikos valdymo sistemą, apie tai jis turi informuoti Valstybinę vaistų kontrolės tarnybą per 30 dienų nuo rašytinio pranešimo apie nustatytą įpareigojimą gavimo dienos. Valstybinė vaistų kontrolės tarnyba, gavusi tokią informaciją, turi nustatyti ne ilgesnį kaip 30 dienų laikotarpį, per kurį vaistinio preparato registruotojas turi pateikti rašytines pastabas.
4. Valstybinė vaistų kontrolės tarnyba, įvertinusi vaistinio preparato registruotojo rašytines pastabas, panaikina arba patvirtina įpareigojimą turėti veikiančią konkretaus vaistinio preparato, įregistruoto iki 2012 m. liepos 21 d., rizikos valdymo sistemą. Jeigu įpareigojimas patvirtinamas, registracijos pažymėjimo sąlygos turi būti pakeistos, įtraukiant į jas rizikos valdymo sistemoje nustatytas priemones.“

### xc8e17f5a214
Tool says: a time limit has passed.
Details: terminas 2012-07-21 ankstesnis už priėmimo datą 2014-12-18 | limit: 2012-07-21, adopted: 2014-12-18
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS FARMACIJOS ĮSTATYMO NR. X-709 1, 2, 8, 9, 11, 12, 13, 14, 15, 17, 18, 20, 25, 27, 29, 33, 34, 35, 35^1, 36, 40, 48, 49, 51, 52, 53, 54, 55, 55^1, 56, 56^1, 56^2, 57, 59^1, 61, 62,

### x83e9b391958
Tool says: a time limit has passed.
Details: terminas 2012-07-21 ankstesnis už priėmimo datą 2014-12-18 | limit: 2012-07-21, adopted: 2014-12-18
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS FARMACIJOS ĮSTATYMO NR. X-709 1, 2, 8, 9, 11, 12, 13, 14, 15, 17, 18, 20, 25, 27, 29, 33, 34, 35, 35^1, 36, 40, 48, 49, 51, 52, 53, 54, 55, 55^1, 56, 56^1, 56^2, 57, 59^1, 61, 62,

---

## LIETUVOS RESPUBLIKOS ADMINISTRACINIŲ NUSIŽENGIMŲ KODEKSO 12, 21^1, 373, 374, 375, 376, 377, 378, 380, 381, 382, 421, 484, 576, 577, 579, 581, 584, 587, 588, 589
Citing article, whole:
44 straipsnis. Įstatymo įsigaliojimas, įgyvendinimas ir taikymas
1. Šis įstatymas, išskyrus 16, 18, 19, 20, 22, 23, 26, 27, 28 straipsnius, 29 straipsnio 2 ir 3 dalis ir 42 straipsnį, įsigalioja 2023 m. birželio 1 d.
2. Šio įstatymo 16, 18, 19, 20, 22, 23, 26, 27, 28 straipsniai, 29 straipsnio 2 ir 3 dalys ir 42 straipsnis įsigalioja 2024 m. sausio 1 d.
>>> 3. Nutarimų administracinių nusižengimų bylose, priimtų iki 2015 m. liepos 1 d. pagal tuo metu galiojusį Lietuvos Respublikos administracinių teisės pažeidimų kodeksą ir tebevykdomų šio įstatymo įsigaliojimo dieną, vykdymą, vadovaudamasi šio kodekso 672 straipsnio 3 dalimi, ne vėliau kaip per vienus metus nuo šio įstatymo įsigaliojimo nutraukia institucija, priėmusi nutarimą, o jeigu nutarimą priėmė teismas, – institucija, kurios pareigūnas surašė administracinio teisės pažeidimo protokolą.
4. Vidaus reikalų ministras iki 2023 m. gruodžio 31 d. priima šio įstatymo 16, 18, 19, 20, 22, 23, 26, 27, 28 straipsnių, 29 straipsnio 2 ir 3 dalių ir 42 straipsnio įgyvendinamuosius teisės aktus.
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
Respublikos Prezidentas Gitanas Nausėda
part_f5962cee972e4d359a7b7ba747191cdd_end

### x7c51ab92ed7
Tool says: a time limit has passed.
Details: terminas 2015-07-01 ankstesnis už priėmimo datą 2023-05-11 | limit: 2015-07-01, adopted: 2023-05-11
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS ADMINISTRACINIŲ NUSIŽENGIMŲ KODEKSO 12, 21^1, 373, 374, 375, 376, 377, 378, 380, 381, 382, 421, 484, 576, 577, 579, 581, 584, 587, 588, 589, 594, 608, 609, 616, 617, 619, 620, 621

---

## Dėl Lietuvos Respublikos Aukščiausiosios Tarybos deputato statuso
Citing article, whole:
2 straipsnis. Priesaika
>>> ¶1 Lietuvos Respublikos Aukščiausiosios Tarybos deputatas, išrinktas Aukščiausiosios Tarybos Pirmininku, Aukščiausiosios Tarybos Pirmininko pavaduotoju, Aukščiausiosios Tarybos Sekretoriumi ir Aukščiausiosios Tarybos Prezidiumo nariu arba kitu Aukščiausiosios Tarybos pareigūnu, Aukščiausiosios Tarybos pirmosios sesijos posėdyje viešai ir iškilmingai prisiekia Lietuvos Respublikai šiais žodžiais:
¶2 „Aš, (vardas, pavardė), jums liudijant,
¶3 PRISIEKIU būti ištikimas Lietuvos Respublikai;
¶4 PRISIEKIU gerbti ir vykdyti Jos įstatymus, saugoti Jos žemių vientisumą;
¶5 PRISIEKIU visomis išgalėmis stiprinti Lietuvos nepriklausomybę, sąžiningai tarnauti Tėvynei, Demokratijai, Lietuvos žmonių gerovei. Tepadeda man Dievas!“
¶6 Prisiekti leidžiama ir be paskutinio sakinio.

### 81b36c4ea719
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos Aukščiausiosios Tarybos Prezidiumas“, kuri paskutinį teisės aktą registre priėmė 1992-11-18
Register: „Lietuvos Respublikos Aukščiausiosios Tarybos Prezidiumas“ adopted 455 acts, the first 1980-09-24, the last 1992-11-18.
Adopted / register number of the citing law: Dėl Lietuvos Respublikos Aukščiausiosios Tarybos deputato statuso

---

## Lietuvos Respublikos gyventojų turto deklaravimo įstatymas
Citing article, long: the part in question whole, the rest shortened:
2 straipsnis. Turtą deklaruojantys gyventojai
1. Pagal šį Įstatymą turtą deklaruoja šie gyventojai:
1) valstybės politikai ir jų šeimos nariai;
2) kandidatai į valstybės politikus;
3) Europos Parlamento nariai, išrinkti nuo Lietuvos Respublikos (toliau – Europos Parlamento nariai), ir jų šeimos nariai;
4) kandidatai į Europos Parlamento narius, renkamus nuo Lietuvos Respublikos (toliau – kandidatai į Europos Parlamento narius);
5) valstybės tarnautojai ir jų šeimos nariai, antstoliai ir jų šeimos nariai, notarai ir jų šeimos nariai;
6) Lietuvos Respublikos teismų pirmininkai, teismų pirmininkų pavaduotojai, teismų skyrių pirmininkai, teisėjai ir jų šeimos nariai;
7) Nacionalinės teismų administracijos direktorius ir jo šeimos nariai;
8) Seimo kontrolieriai ir jų šeimos nariai;
9) valstybės kontrolierius, valstybės kontrolieriaus pavaduotojai, kiti Lietuvos Respublikos valstybės kontrolės darbuotojai ir jų šeimos nariai;
10) lygių galimybių kontrolierius ir jo šeimos nariai;
11) vaiko teisių apsaugos kontrolierius ir jo šeimos nariai;
12) prokurorai ir jų šeimos nariai;
>>> 13) Lietuvos kariuomenės vadas, kariuomenės vado pavaduotojai ir jų šeimos nariai;
14) profesinės karo tarnybos karininkai ir jų šeimos nariai, žvalgybos pareigūnai ir jų šeimos nariai;
15) Lietuvos banko valdybos nariai ir jų šeimos nariai;
16) žurnalistų etikos inspektorius ir jo šeimos nariai;
17) Seimo, Seimo Pirmininko, Respublikos Prezidento ar Ministro Pirmininko paskirti institucijų ir įstaigų, finansuojamų iš valstybės biudžeto, vadovai bei pareigūnai ir  […]
18) Seimo, Respublikos Prezidento, Vyriausybės, kitų pagal specialius įstatymus paskirtų valstybinių (nuolatinių) komisijų ir tarybų pirmininkai, jų pavaduotojai bei nari […]
19) akcinių bendrovių, kurių akcininkė yra valstybė ar savivaldybė, vadovai, jų pavaduotojai ir jų šeimos nariai;
20) valstybės ir savivaldybės įmonių vadovai ir jų šeimos nariai, vadovų pavaduotojai ir jų šeimos nariai;
21) viešųjų įstaigų, kurių steigėja ar dalininkė yra valstybė ar savivaldybė, vadovai, jų pavaduotojai ir jų šeimos nariai;
22) asociacijų, kurių steigėja yra valstybė ar savivaldybė, vadovai ir jų šeimos nariai;
23) valstybinių aukštųjų mokyklų vadovai ir jų šeimos nariai;
24) gyventojai, pageidaujantys gauti piniginę socialinę paramą, ir jų šeimos nariai;
25) neteko galios nuo 2014-01-01;
26) šio Įstatymo 3 straipsnio 2 dalyje nurodytą turtą turintys sulaukę 18 metų nuolatiniai Lietuvos gyventojai, taip pat sulaukę 18 metų ir vyresni asmenys, Lietuvos Resp […]
27) turtą, nurodytą šio Įstatymo 3 straipsnio 1^1 dalyje, – savo rinkimų politinei kampanijai finansuoti aukojantys kandidatai vienmandatėse rinkimų apygardose ir referen […]
28) gyventojai, pageidaujantys gauti paramą būstui įsigyti ar išsinuomoti pagal Lietuvos Respublikos paramos būstui įsigyti ar išsinuomoti įstatymą arba finansinę paskatą […]
29) kredito įstaigų tarybų ir (ar) valdybų nariai, administracijų vadovai, administracijų vadovų pavaduotojai ir jų šeimos nariai;
30) viešosios informacijos rengėjo ir (ar) skleidėjo tarybų ir (ar) valdybų nariai, vadovai, jų pavaduotojai, vyriausieji redaktoriai, jų pavaduotojai, redaktoriai, jų pa […]
31) valstybės ar savivaldybių įstaigų, kitų biudžetinių įstaigų vadovai, jų pavaduotojai ir jų šeimos nariai;
32) valstybės ar savivaldybių įstaigų, kitų biudžetinių įstaigų padalinių vadovai, jų pavaduotojai (taikoma struktūriniam padaliniui, nesančiam kitame struktūriniame pada […]
33) nacionaliniam saugumui užtikrinti svarbių įmonių vadovai ir jų šeimos nariai, vadovų pavaduotojai ir jų šeimos nariai;
34) neteko galios 2018-01-01;
35) Lietuvos Respublikos Vyriausybės siūlymu į pareigas priimti Europos Komisijos nariai, Audito Rūmų nariai, Europos Sąjungos Teisingumo Teismo ir Bendrojo Teismo nariai […]
36) kandidatai į pareigas, nurodytas šio straipsnio 1 dalies 5 punkte (išskyrus kandidatus į valstybės tarnautojo pareigas ir jų šeimos narius), 6–23, 29–35 ir 38 punktuo […]
37) politinės organizacijos nariai, išskyrus asmenis, kurių politinės organizacijos nario mokestis per kalendorinius metus neviršija 360 eurų;
38) žvalgybos kontrolieriai ir jų šeimos nariai.
2. Šio straipsnio 1 dalies 1–23, 29–36 ir 38 punktuose nurodyti asmenys privalo deklaruoti turtą tik tuo atveju, jeigu jie yra nuolatiniai Lietuvos gyventojai. Šio straip […]
3. Nepilnamečių šeimos narių turtą deklaruoja vienas iš tėvų (įtėvių).
4. Vyriausybės įgaliota įstaiga iki kalendorinių metų vasario 1 dienos turi pateikti centriniam mokesčio administratoriui gyventojų, paskutiniais praėjusiais kalendorinia […]
5. Įmonės, įstaigos ir organizacijos, įgaliotos tvarkyti šio straipsnio 1 dalies 5–16, 23, 29, 30, 33 punktuose nurodytų gyventojų duomenis, jeigu šie duomenys nėra tvark […]
6. Savininko ar dalininko teises ir pareigas įgyvendinanti valstybės ar savivaldybės institucija turi pateikti centriniam mokesčio administratoriui gyventojų, paskutiniai […]
7. Lietuvos Respublikos Seimo kanceliarija, Respublikos Prezidento kanceliarija, Vyriausybės kanceliarija turi pateikti centriniam mokesčio administratoriui gyventojų, pa […]
8. Lietuvos Respublikos vyriausioji rinkimų komisija turi pateikti centriniam mokesčio administratoriui gyventojų, paskutiniais praėjusiais kalendoriniais metais ėjusių š […]
9. Paskutinių praėjusių kalendorinių metų šio straipsnio 4–8 dalyse nurodytų gyventojų vardiniai sąrašai pateikiami iki einamųjų kalendorinių metų vasario 1 dienos. Vardi […]

### 1332aa4bab21
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos kariuomenės vadas“, kuri paskutinį teisės aktą registre priėmė 2013-08-29
Register: „Lietuvos kariuomenės vadas“ adopted 19 acts, the first 2005-02-07, the last 2013-08-29.
Adopted / register number of the citing law: Lietuvos Respublikos gyventojų turto deklaravimo įstatymas

---

## Lietuvos Respublikos informacinės visuomenės paslaugų įstatymas
Citing article, whole:
1 straipsnis. Įstatymo paskirtis
1. Šis įstatymas reglamentuoja informacinės visuomenės paslaugų teikimą ir informacinės visuomenės paslaugų teikėjų teises, pareigas ir atsakomybę.
>>> 2. Šis įstatymas nustato Lietuvos Respublikos ryšių reguliavimo tarnybos, Valstybinės duomenų apsaugos inspekcijos, Valstybinės vartotojų teisių apsaugos tarnybos, Žurnalistų etikos inspektoriaus tarnybos (toliau – kompetentingos institucijos) įgaliojimus užtikrinti Reglamento (ES) 2022/2065 vykdymą, Ryšių reguliavimo tarnybos įgaliojimus atlikti Reglamente (ES) 2022/2065 nustatytas skaitmeninių paslaugų koordinatoriaus funkcijas ir priežiūros institucijų įgaliojimus.
3. Šis įstatymas netaikomas:
1) mokesčių, rinkliavų, kitų įmokų į valstybės ar savivaldybių biudžetus ir jų administravimo srityse;
2) su informacinės visuomenės paslaugomis susijusiems santykiams, kuriuos reglamentuoja Lietuvos Respublikos asmens duomenų teisinės apsaugos įstatymas ir Lietuvos Respublikos elektroninių ryšių įstatymo IX skyrius;
3) su draudžiamais susitarimais susijusiems santykiams, kuriuos reglamentuoja Lietuvos Respublikos konkurencijos įstatymas ir Sutartis dėl Europos Sąjungos veikimo;
4) notarų ir atskirus notarinius veiksmus atliekančių asmenų veiklai;
5) gynybai ir atstovavimui bylų procese;
6) Lietuvos Respublikos azartinių lošimų įstatymo ir Lietuvos Respublikos loterijų įstatymo reglamentuojamai veiklai.
4. Šis įstatymas skiriamas Europos Sąjungos teisės aktų, nurodytų šio įstatymo priede, įgyvendinimui užtikrinti.

### e4b19651d89e
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Žurnalistų etikos inspektorius“, kuri paskutinį teisės aktą registre priėmė 2013-12-18
Register: „Žurnalistų etikos inspektorius“ adopted 169 acts, the first 2001-03-07, the last 2013-12-18.
Adopted / register number of the citing law: Lietuvos Respublikos informacinės visuomenės paslaugų įstatymas

---

## Lietuvos Respublikos Seimo statutas
Citing article, whole:
163 straipsnis. Svarstymas ir priėmimas skubos tvarka
1. Kai įstatymo projektas svarstomas ir priimamas skubos tvarka, trumpinamas laikas tarp svarstymo stadijų (svarstymo pagrindiniame komitete, svarstymo Seimo posėdyje) ir priėmimo; be to, trumpinami ir kiti šiame statute nustatyti įstatymų leidybos terminai.
2. Šio straipsnio 1 dalyje numatyti laiko tarpai turi būti ne trumpesni kaip 24 valandos.
>>> 3. Konkrečius terminus nustato Seimas kiekvienu atveju atskirai, tačiau įstatymo projektas visuomet turi būti užregistruotas Seimo posėdžių sekretoriate ir paskelbtas Seimo interneto svetainėje ne vėliau kaip prieš 24 valandas iki posėdžio, kuriame jis bus priimamas.

### c8be7adbfdd8
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos Seimo posėdžių sekretoriatas“, kuri paskutinį teisės aktą registre priėmė 2012-06-15
Register: „Lietuvos Respublikos Seimo posėdžių sekretoriatas“ adopted 131 acts, the first 2008-05-28, the last 2012-06-15.
Adopted / register number of the citing law: Lietuvos Respublikos Seimo statutas

---

## Lietuvos Respublikos karinės jėgos naudojimo statuto patvirtinimo įstatymas
Citing article, whole:
14 straipsnis. Kovos veiksmų taisyklių rengimas, tvirtinimas ir skelbimas
1. Kovos veiksmų taisyklės rengiamos krašto apsaugos ministro nustatyta tvarka.
2. Kovos veiksmų taisykles tvirtina:
1) krašto apsaugos ministras – teikiant pagalbą kitoms valstybės ir savivaldybių institucijoms ekstremaliosios situacijos, nepaprastosios padėties atveju ar vykdant teroro išpuolio likvidavimo operaciją, taip pat Lietuvos kariuomenei reaguojant į vietinio pobūdžio ginkluotus incidentus ir valstybės sienos pažeidimus, pagal savo pobūdį neprilygstančius agresijos aktams;
>>> 2) Lietuvos kariuomenės vadas – kitų karinių operacijų.
3. Kovos veiksmų taisyklės ar jų dalis, atsižvelgiant į karinės jėgos panaudojimo tikslus ir karinės operacijos uždavinius, gali būti skelbiamos viešai. Kovos veiksmų taisyklių skelbimo ir visuomenės supažindinimo su kovos veiksmų taisyklėmis tvarką nustato krašto apsaugos ministras.
III SKYRIUS
BAIGIAMOSIOS NUOSTATOS

### 2126c2cfc305
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos kariuomenės vadas“, kuri paskutinį teisės aktą registre priėmė 2013-08-29
Register: „Lietuvos kariuomenės vadas“ adopted 19 acts, the first 2005-02-07, the last 2013-08-29.
Adopted / register number of the citing law: Lietuvos Respublikos karinės jėgos naudojimo statuto patvirtinimo įstatymas

---

## Lietuvos Respublikos įstatymas dėl Lietuvoje gyvenančių Antrojo pasaulinio karo dalyvių, kovojusių antihitlerinės koalicijos pusėje, statuso
Citing article, whole:
2 straipsnis. Antrojo pasaulinio karo dalyvio sąvoka
>>> 1. Antrojo pasaulinio karo dalyviu (toliau – dalyvis) laikomas Lietuvos Respublikos pilietis ar asmuo, nuolat gyvenantis Lietuvos Respublikoje, kuris buvo veikiančioje armijoje valstybių antihitlerinės koalicijos dalyvių ginkluotosiose pajėgose nuo 1939 m. rugsėjo 1 d. iki 1945 m. rugsėjo 2 d., partizanų būriuose ar junginiuose, žvalgybos ar kituose veikiančių armijų specialiuosiuose daliniuose arba dalyvavo pasipriešinimo kovoje prieš nacistinę Vokietiją, Japoniją ir jų sąjungininkus, neatsižvelgiant į pareigas ir laipsnį.
2. Dalyvio statusas nesuteikiamas asmenims, nusikaltusiems žmoniškumui, dalyvavusiems baudžiamuosiuose (naikinamuosiuose) būriuose ar junginiuose, vykdžiusiuose savo ar kitų tautų genocido akcijas, taip pat dalyvavusių taikių gyventojų žudynėse karo ir pokario metais.

### x8a25e005e64
Tool says: a time limit has passed.
Details: terminas 1945-09-02 ankstesnis už priėmimo datą 1996-08-20 | limit: 1945-09-02, adopted: 1996-08-20
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl Lietuvoje gyvenančių Antrojo pasaulinio karo dalyvių, kovojusių antihitlerinės koalicijos pusėje, statuso

---

## LIETUVOS RESPUBLIKOS ATSINAUJINANČIŲ IŠTEKLIŲ ENERGETIKOS ĮSTATYMO NR. XI-1375 1, 2, 3, 5, 6, 7, 11, 12, 13^1, 14, 14^1, 15^1, 16, 19, 20, 20^1, 20^2, 22, 22^1,
Citing article, whole:
30 straipsnis. 39^3 straipsnio pakeitimas
1. Pakeisti 39^3 straipsnio 2 dalį ir ją išdėstyti taip:
„2. Išmetamųjų šiltnamio efektą sukeliančių dujų, susidarančių dėl biomasės kuro naudojimo, kiekis, palyginti su išmetamųjų dujų, susidarančių dėl iškastinio kuro naudojimo, kiekiu, turi sumažėti:
1) mažiausiai 80 procentų – kai elektros energija, šilumos ir vėsumos energija pagaminta įrenginiuose, kurie pradėti eksploatuoti nuo 2023 m. lapkričio 21 d.;
>>> 2) kai elektros energija, šilumos ir vėsumos energija pagaminta įrenginiuose, kurių bendra vardinė šiluminė galia yra lygi 10 MW arba didesnė ir kurie pradėti eksploatuoti nuo 2021 m. sausio 1 d. iki 2023 m. lapkričio 20 d.:
a) mažiausiai 70 procentų – iki 2029 m. gruodžio 31 d.;
b) mažiausiai 80 procentų – nuo 2030 m. sausio 1 d.;
3) kai elektros energija, šilumos ir vėsumos energija pagaminta įrenginiuose, kurių bendra vardinė šiluminė galia yra lygi 10 MW arba mažesnė ir kurie pradėti eksploatuoti nuo 2021 m. sausio 1 d. iki 2023 m. lapkričio 20 d.:
a) mažiausiai 70 procentų – iki tol, kol jų eksploatavimo trukmė pasieks 15 metų;
b) mažiausiai 80 procentų – jų eksploatavimo trukmei pasiekus 15 metų;
4) kai elektros energija, šilumos ir vėsumos energija pagaminta įrenginiuose, kurių bendra vardinė šiluminė galia yra lygi 10 MW arba didesnė ir kurie pradėti eksploatuoti anksčiau nei 2021 m. sausio 1 d., mažiausiai 80 procentų – iki tol, kol jų eksploatavimo trukmė pasieks 15 metų, bet ne anksčiau kaip nuo 2026 m. sausio 1 d. ir ne vėliau kaip nuo 2029 m. gruodžio 31 d.;
5) kai elektros energija, šilumos ir vėsumos energija pagaminta įrenginiuose, kurių bendra vardinė šiluminė galia yra lygi 10 MW arba mažesnė ir kurie pradėti eksploatuoti anksčiau kaip 2021 m. sausio 1 d., mažiausiai 80 procentų – iki tol, kol jų eksploatavimo trukmė pasieks 15 metų, bet ne anksčiau kaip nuo 2026 m. sausio 1 d.“
2. Pakeisti 39^3 straipsnio 5 dalį ir ją išdėstyti taip:
„5. Biomasės kuras negali būti pagamintas iš žaliavų, nurodytų šio įstatymo 38 straipsnio 6, 7 ir 9 dalyse, ir privalo būti pagamintas laikantis šio įstatymo 38 straipsnio 10–14 dalyse nustatytų kriterijų.“

### xb932a38f127
Tool says: a time limit has passed.
Details: terminas 2023-11-20 ankstesnis už priėmimo datą 2025-06-25 | limit: 2023-11-20, adopted: 2025-06-25
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS ATSINAUJINANČIŲ IŠTEKLIŲ ENERGETIKOS ĮSTATYMO NR. XI-1375 1, 2, 3, 5, 6, 7, 11, 12, 13^1, 14, 14^1, 15^1, 16, 19, 20, 20^1, 20^2, 22, 22^1, 23, 28, 29, 30, 31, 37, 38, 39^1, 39^3,

---

## LIETUVOS RESPUBLIKOS ATSINAUJINANČIŲ IŠTEKLIŲ ENERGETIKOS ĮSTATYMAS
Citing article, long: the part in question whole, the rest shortened:
38 straipsnis. Atsinaujinančių išteklių kuro ir kuro iš perdirbtų neatsinaujinančių išteklių atliekų tvarumo ir išmetamųjų šiltnamio efektą sukeliančių dujų kiekio sumažėjimo kriterijai
1. Atsinaujinančių išteklių kuras ir kuras iš perdirbtų neatsinaujinančių išteklių atliekų šio įstatymo 37 straipsnio 1 dalyje nurodytais tikslais turi atitikti šio strai […]
2. Išmetamųjų šiltnamio efektą sukeliančių dujų, susidarančių dėl biodegalų ir skystųjų bioproduktų naudojimo, kiekis, palyginti su išmetamųjų dujų, susidarančių dėl iška […]
1) mažiausiai 50 procentų, jeigu biodegalai ir transporto sektoriuje naudojamos biodujos ir skystieji bioproduktai pagaminti įrenginiuose, kurie pradėti eksploatuoti iki  […]
2) mažiausiai 60 procentų, jeigu biodegalai ir transporto sektoriuje naudojamos biodujos ir skystieji bioproduktai pagaminti įrenginiuose, kurie pradėti eksploatuoti nuo  […]
3) mažiausiai 65 procentais, kai biodegalai, transporto sektoriuje naudojamos biodujos ir skystieji bioproduktai pagaminti įrenginiuose, kurie pradėti eksploatuoti nuo 20 […]
4) mažiausiai 70 procentų, kai elektros energija, šilumos ir vėsumos energija pagaminta įrenginiuose, kurie naudoja biomasės kurą ir kurie pradėti eksploatuoti nuo 2021 m […]
3. Išmetamųjų šiltnamio efektą sukeliančių dujų, susidarančių dėl iš atsinaujinančių energijos išteklių pagaminto nebiologinės kilmės kuro ir kuro iš perdirbtų neatsinauj […]
4. Laikoma, kad biodegalų, skystųjų bioproduktų, transporto sektoriuje naudojamų biodujų ir energijos iš atsinaujinančių išteklių gamybos įrenginiai yra pradėti eksploatu […]
5. Šio straipsnio 2 ir 3 dalyje nurodytas išmetamųjų šiltnamio efektą sukeliančių dujų kiekio sumažėjimas dėl biodegalų, transporto sektoriuje naudojamų biodujų, atsinauj […]
6. Biodegalai, skystieji bioproduktai ir biomasės kuras neturi būti pagaminti iš žaliavos, gautos užauginus žaliavai skirtus augalus labai didelės biologinės įvairovės že […]
1) pirmykštis miškas, sengirė ir kitos miškingos vietovės, tai yra miškas ir kitos miškingos vietovės, kuriose auga vietinės rūšys ir nėra aiškiai matomų žmogaus veiklos  […]
2) didelės biologinės įvairovės miškas ir kita medžiais apsodinta žemė, kurioje gausu rūšių ir kuri nėra nuniokota arba kuri Vyriausybės įgaliotos institucijos yra pripaž […]
3) vietovės, nustatytos pagal konkrečios valstybės teisės aktus arba Vyriausybės įgaliotos institucijos pripažintos saugomomis gamtos apsaugos tikslais, arba saugomos vie […]
4) daugiau kaip vieno hektaro didelės biologinės įvairovės natūralios pievos, tai yra pievos, kurios išliktų pievomis ir be žmogaus įsikišimo ir kuriose išlikusi natūrali […]
5) daugiau kaip vieno hektaro didelės biologinės įvairovės nenatūralios pievos, tai yra pievos, kurios neišliktų pievomis be žmogaus įsikišimo ir kurios pasižymi rūšių įv […]
6) viržynai;
7) jeigu šio straipsnio 10 dalies 6 ir 7 punktuose nustatytos sąlygos netenkinamos, šios dalies 1, 2, 4 ir 5 punktai taip pat taikomi biodegalams, skystiesiems bioprodukt […]
7. Biodegalai, skystieji bioproduktai ir biomasės kuras neturi būti pagaminti iš žaliavų, gautų iš žemės, kurioje yra didelės anglies sankaupos, tai yra iš žemės, kuriai  […]
1) šlapžemė, tai yra žemė, kuri nuolat arba didelę metų dalį yra apsemta arba permirkusi;
2) ištisai mišku apaugusi vietovė, tai yra žemė, kurioje daugiau kaip vieno hektaro plote medžiai aukštesni negu 5 metrai, o medžių lajos projekcija apima daugiau kaip 30 […]
3) žemė, kurioje daugiau kaip vieno hektaro plote medžiai aukštesni negu 5 metrai, o medžių lajos projekcija apima nuo 10 iki 30 procentų žemės ploto, arba žemė, kurioje  […]
4) jeigu šio straipsnio 10 dalies 6 ir 7 punktuose nustatytos sąlygos netenkinamos, šios dalies 1 punktas ir šio straipsnio 8 dalis taip pat taikomi biodegalams, skysties […]
8. Šio straipsnio 7 dalies nuostatos netaikomos, jeigu žaliavų gavimo laikotarpiu žemei taikytas toks pat apibūdinimas kaip ir 2008 m. sausio mėnesį.
9. Biodegalai, skystieji bioproduktai ir biomasės kuras neturi būti pagaminti iš žaliavų, užaugintų žemėje, kuri 2008 m. sausio mėnesį buvo durpynas, išskyrus atvejus, ka […]
10. Miško biomasė, naudojama kaip žaliava biodegalams, biomasės kurui ar skystiesiems bioproduktams gaminti, turi būti paruošta teritorijoje, kuriai taikomi teisės aktai  […]
1) miško kirtimų teisėtumą;
2) miško kirtaviečių atkūrimą;
3) vietovių, nustatytų pagal tarptautinius ar konkrečios valstybės teisės aktus arba Valstybinės saugomų teritorijų tarnybos prie Aplinkos ministerijos sprendimu, tarp jų […]
4) kirtimų vykdymą atsižvelgiant į dirvožemio kokybės išlaikymą ir biologinės įvairovės išsaugojimą pagal tvaraus ir subalansuoto miškų ūkio principus, nurodytus Lietuvos […]
5) kad atliekami miško kirtimai išlaikytų ar didintų miško produktyvumą;
6) kad miškai, kuriuose kertama miško biomasė, neaugtų žemėje, kuriai taikomi šio straipsnio 6 dalies 1, 2, 4, 5 ir 6 punktuose, 7 dalies 1 punkte ir 9 dalyje nurodyti ap […]
7) kad biodegalų, skystųjų bioproduktų ir biomasės kuro gamintojai, naudojantys miško biomasę, audito, atliekamo pagal šio įstatymo 37 straipsnio 7 dalį, 39^4 straipsnio  […]
11. Jeigu šio straipsnio 10 dalyje nurodytų teisės aktų ir stebėsenos sistemų nėra, teritorijose, kuriose ruošiama miško biomasė kaip žaliava biomasės kuro, biodegalų ar  […]
1) miško kirtimų teisėtumą;
2) miško kirtaviečių atkūrimą;
3) vietovių, nustatytų pagal tarptautinius ar konkrečios valstybės teisės aktus arba Valstybinės saugomų teritorijų tarnybos prie Aplinkos ministerijos sprendimu, tarp jų […]
4) kirtimų vykdymą atsižvelgiant į dirvožemio kokybės išlaikymą ir biologinės įvairovės išsaugojimą pagal tvaraus ir subalansuoto miškų ūkio principus, nurodytus Miškų įs […]
5) kad atliekami miško kirtimai išlaikytų ar didintų miško produktyvumą.
12. Miško biomasė, naudojama kaip žaliava biomasės kurui, biodegalams ar skystiesiems bioproduktams gaminti, turi būti paruošta teritorijoje ar ekonominės integracijos re […]
1) yra 2015 m. Paryžiaus susitarimo (toliau – Paryžiaus susitarimas) šalis;
2) pagal 1992 m. Jungtinių Tautų bendrąją klimato kaitos konvenciją yra pateikusi numatomus įgyvendinti nacionaliniu lygmeniu nustatomus įpareigojančius veiksmus, kurie a […]
3) pagal Paryžiaus susitarimo 5 straipsnį yra priimti nacionaliniai arba kiti biomasės paruošimą reglamentuojantys teisės aktai, kuriais saugomos ir didinamos anglies san […]
13. Nesant atitikties šio straipsnio 12 dalyje nurodytiems kriterijams, teritorijose, kuriose ruošiama miško biomasė kaip žaliava biomasės kuro, biodegalų ir skystųjų bio […]
14. Nustatant didelę netiesioginio žemės paskirties naudojimo keitimo riziką keliančias pradines žaliavas, kurių auginimo teritorija plečiama į teritorijas, kuriose yra d […]

### x46626168a79
Tool says: a time limit has passed.
Details: terminas 2008-01-23 ankstesnis už priėmimo datą 2011-05-12 | limit: 2008-01-23, adopted: 2011-05-12
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS ATSINAUJINANČIŲ IŠTEKLIŲ ENERGETIKOS ĮSTATYMAS

---

## LIETUVOS RESPUBLIKOS GELEŽINKELIŲ TRANSPORTO EISMO SAUGOS ĮSTATYMO NR. IX-1905 PAKEITIMO ĮSTATYMAS
Citing article, long: the part in question whole, the rest shortened:
2 straipsnis. Įstatymo įsigaliojimas, taikymas ir įgyvendinimas
1. Šis įstatymas, išskyrus šio straipsnio 9 dalį, įsigalioja 2021 m. sausio 1 d.
2. 2022 m. birželio 16 d. įsigalioja tokia šio įstatymo 1 straipsnyje išdėstyto Lietuvos Respublikos geležinkelių transporto eismo saugos įstatymo 4 straipsnio 5 dalies r […]
„5. Šio įstatymo 15 straipsnio 7 dalyje nustatyta tvarka paskirti geležinkelių riedmenų, naudojamų Lietuvos Respublikos geležinkelių tinkle, techniniai prižiūrėtojai, sie […]
3. 2022 m. birželio 16 d. įsigalioja tokia šio įstatymo 1 straipsnyje išdėstyto Geležinkelių transporto eismo saugos įstatymo 7 straipsnio 12 dalies 2 punkto redakcija:
„2) asmenys, pageidaujantys atlikti geležinkelių riedmenų, naudojamų 1 520 mm pločio vėžės geležinkelių tinkle, techninę priežiūrą, turi gauti geležinkelių riedmenų, naud […]
4. 2022 m. birželio 16 d. įsigalioja tokia šio įstatymo 1 straipsnyje išdėstyto Geležinkelių transporto eismo saugos įstatymo 15 straipsnio 11 dalies redakcija:
„11. Geležinkelių riedmenų, naudojamų Lietuvos Respublikos geležinkelių tinkle, techniniai prižiūrėtojai sertifikuojami šio įstatymo 17 ir 18 straipsniuose nustatyta tvar […]
5. 2021 m. birželio 16 d. įsigalioja tokia šio įstatymo 1 straipsnyje išdėstyto Geležinkelių transporto eismo saugos įstatymo 17 straipsnio 7 dalies 8 punkto redakcija:
„8) vykdyti Reglamento (ES) 2019/779 4, 5 ir 9 straipsniuose nurodytas informavimo pareigas.“
6. 2022 m. birželio 16 d. įsigalioja tokia šio įstatymo 1 straipsnyje išdėstyto Geležinkelių transporto eismo saugos įstatymo 17 straipsnio redakcija:
„17 straipsnis. Geležinkelių riedmenų, naudojamų 1 435 mm pločio vėžės Lietuvos Respublikos geležinkelių tinkle, techninių prižiūrėtojų sertifikavimas
1. Asmenys, pageidaujantys atlikti geležinkelių riedmenų, naudojamų 1 435 mm pločio vėžės Lietuvos Respublikos geležinkelių tinkle (toliau šiame straipsnyje – geležinkeli […]
2. Šio straipsnio 1 dalyje nustatytas reikalavimas įgyti ECM sertifikatą yra netaikomas geležinkelių infrastruktūros valdytojams ir geležinkelio įmonėms (vežėjams), jeigu […]
3. Jeigu prekinių vagonų techninę priežiūrą pageidauja atlikti geležinkelių infrastruktūros valdytojas ar geležinkelio įmonė (vežėjas), geležinkelių infrastruktūros valdy […]
4. Asmenys, pageidaujantys gauti ECM sertifikatą, susisiekimo ministro nustatyta tvarka pateikia eismo saugos institucijai Reglamente (ES) 2019/779 nustatytos formos praš […]
5. Eismo saugos institucija, nustačiusi, kad prašymas ir (ar) pateikti dokumentai neatitinka reikalavimų, dokumentuose yra netikslių ar klaidingų duomenų, apie tai ne vėl […]
6. Eismo saugos institucija ne vėliau kaip per 4 mėnesius nuo tinkamai įforminto prašymo ir dokumentų gavimo dienos priima sprendimą išduoti arba atsisakyti išduoti ECM s […]
7. Sprendimas atsisakyti išduoti ECM sertifikatą priimamas, kai prašymą pateikęs asmuo neįrodo, kad geležinkelių riedmenų techninės priežiūros sistema yra parengta vadova […]
8. Asmenys, įgiję ECM sertifikatą, vykdydami veiklą privalo:
1) turėti galiojantį ECM sertifikatą;
2) užtikrinti, kad techninės priežiūros sistema atitiktų šio įstatymo 4 straipsnio 5 dalyje nustatytus reikalavimus, ir taikyti techninės priežiūros sistemoje nustatytas  […]
3) prižiūrėti ir koordinuoti kitų asmenų veiksmus, jeigu jie atlieka techninės priežiūros plėtojimo, riedmenų parko techninės priežiūros valdymo ar techninės priežiūros v […]
4) savo vardu neįgalioti kitų asmenų ir neperleisti kitiems asmenims teisės vykdyti ECM sertifikate nurodytą veiklą;
5) per 5 darbo dienas nuo duomenų, nurodytų ECM sertifikate, pasikeitimo dienos pateikti eismo saugos institucijai prašymą pakeisti turimą ECM sertifikatą – nurodyti pake […]
6) su prašymu atnaujinti ECM sertifikatą kreiptis į eismo saugos instituciją likus ne mažiau kaip 6 mėnesiams iki ECM sertifikato galiojimo pabaigos;
7) pateikti eismo saugos institucijai prašymą papildyti turimą ECM sertifikatą tuo atveju, kai įgyvendinami esminiai techninės priežiūros pakeitimai ir (ar) ketinama vykd […]
8) vykdyti Reglamento (ES) 2019/779 4, 5 ir 9 straipsniuose nurodytas informavimo pareigas.
9. Eismo saugos institucija prižiūri, ar asmuo, įgijęs techninio prižiūrėtojo sertifikatą, laikosi šio straipsnio 8 dalyje nustatytų reikalavimų. Eismo saugos institucija […]
10. Atsižvelgiant į pažeidimo pobūdį, galimos ar kilusios žalos mastą, ECM sertifikato galiojimas gali būti sustabdytas, apribota jo galiojimo sritis, kai nustatyti pažei […]
11. Eismo saugos institucija, nustačiusi šio straipsnio 8 dalyje nustatytų reikalavimų laikymosi pažeidimų, per 3 darbo dienas raštu įspėja techninį prižiūrėtoją, įgijusį […]
12. Jeigu per eismo saugos institucijos nustatytą ar trūkumų šalinimo plane nurodytą terminą nepašalinami trūkumai, dėl kurių šio sertifikato turėtojas buvo įspėtas, eism […]
13. ECM sertifikato galiojimo srities laikinas apribojimas, kai nustatyti pažeidimai yra susiję tik su dalimi ECM sertifikate nurodytų techninės priežiūros funkcijų, ar k […]
14. Eismo saugos institucija ECM sertifikato galiojimo sritį apriboja, kai nustatyti pažeidimai yra susiję tik su dalimi ECM sertifikate nurodytų techninės priežiūros fun […]
15. Eismo saugos institucija panaikina ECM sertifikato galiojimą per 3 darbo dienas nuo termino, per kurį techninis prižiūrėtojas, įgijęs ECM sertifikatą, privalėjo pašal […]
1) techninis prižiūrėtojas, įgijęs ECM sertifikatą, pateikia prašymą panaikinti ECM sertifikato galiojimą;
2) paaiškėja, kad ECM sertifikatui gauti buvo pateikti melagingi (klaidingi) duomenys;
3) techninis prižiūrėtojas, įgijęs ECM sertifikatą, likviduotas ar reorganizuotas ir baigė savo veiklą kaip savarankiškas ūkio subjektas arba fizinis asmuo mirė, jeigu te […]
4) paaiškėja, kad, sustabdžius ECM sertifikato galiojimą, techninis prižiūrėtojas, informuotas apie ECM sertifikato galiojimo sustabdymą, toliau vykdė atitinkamą veiklą.
16. Techninis prižiūrėtojas, įgijęs ECM sertifikatą, likus 20 darbo dienų iki šio straipsnio 9 dalyje nurodyto patikrinimo pateikia eismo saugos institucijai ir Agentūrai […]
17. Eismo saugos institucija savo interneto svetainėje viešai skelbia asmens, kuriam išduotas ECM sertifikatas, vardą (vardus), pavardę (pavardes), jeigu jis yra fizinis  […]
7. 2022 m. birželio 16 d. įsigalioja tokia šio įstatymo 1 straipsnyje išdėstyto Geležinkelių transporto eismo saugos įstatymo 18 straipsnio redakcija:
„18 straipsnis. Geležinkelių riedmenų, naudojamų 1 520 mm pločio vėžės Lietuvos Respublikos geležinkelių tinkle, techninių prižiūrėtojų sertifikavimas
1. Asmenys, pageidaujantys atlikti geležinkelių riedmenų, naudojamų 1 520 mm pločio vėžės Lietuvos Respublikos geležinkelių tinkle, techninę priežiūrą, turi gauti elektro […]
2. Asmenys, įgiję techninio prižiūrėtojo sertifikatą, vykdydami veiklą privalo:
1) turėti galiojantį techninio prižiūrėtojo sertifikatą;
2) su prašymu atnaujinti techninio prižiūrėtojo sertifikatą kreiptis į eismo saugos instituciją likus ne mažiau kaip 6 mėnesiams iki techninio prižiūrėtojo sertifikato ga […]
3) užtikrinti, kad techninės priežiūros sistema atitiktų šio įstatymo 4 straipsnio 5 dalyje nustatytus reikalavimus, ir taikyti techninės priežiūros sistemoje nustatytas  […]
4) savo vardu neįgalioti kitų asmenų ir neperleisti kitiems asmenims teisės vykdyti techninio prižiūrėtojo sertifikate nurodytą veiklą;
5) per 5 darbo dienas nuo duomenų, nurodytų techninio prižiūrėtojo sertifikate, pasikeitimo dienos pateikti eismo saugos institucijai prašymą pakeisti turimą techninio pr […]
6) pateikti eismo saugos institucijai prašymą papildyti turimą techninio prižiūrėtojo sertifikatą tuo atveju, kai įgyvendinami esminiai techninės priežiūros pakeitimai ir […]
3. Eismo saugos institucija privalo reguliariai, bet ne rečiau kaip kas 5 metus, tikrinti, ar asmuo, įgijęs techninio prižiūrėtojo sertifikatą, laikosi šio straipsnio 2 d […]
4. Asmuo, įgijęs techninio prižiūrėtojo sertifikatą, likus 20 darbo dienų iki techninio prižiūrėtojo sertifikato galiojimo pabaigos dienos pateikia eismo saugos instituci […]
5. Techninių prižiūrėtojų sertifikatų išdavimui, sertifikato galiojimo sustabdymui, jo galiojimo srities apribojimui, galiojimo panaikinimui mutatis mutandis taikomos šio […]
8. 2022 m. birželio 16 d. įsigalioja tokia šio įstatymo 1 straipsnyje išdėstyto Geležinkelių transporto eismo saugos įstatymo 19 straipsnio redakcija:
„19 straipsnis. Savanoriškas techninių prižiūrėtojų sertifikavimas
Asmenys, kurie neprivalo būti sertifikuoti šio įstatymo 17 ir 18 straipsniuose nustatyta tvarka, gali teikti prašymą gauti ECM sertifikatą ir (ar) techninio prižiūrėtojo  […]
9. Lietuvos Respublikos Vyriausybė, Lietuvos Respublikos susisiekimo ministras, Lietuvos Respublikos sveikatos apsaugos ministras, Lietuvos Respublikos teisingumo ministr […]
10. Prekinių vagonų, naudojamų 1 435 mm pločio vėžės Lietuvos Respublikos geležinkelių tinkle, techniniams prižiūrėtojams iki šio įstatymo įsigaliojimo dienos išduoti tec […]
11. Iki šio įstatymo įsigaliojimo dienos išduoti pirmi leidimai pradėti naudoti TSS atitinkančius geležinkelių riedmenis, pirmi leidimai pradėti naudoti TSS neatitinkanči […]
12. Jeigu iki šio įstatymo įsigaliojimo dienos asmuo, įgijęs leidimą pradėti naudoti geležinkelių riedmenis, pageidauja pateikti geležinkelių riedmenis tinkluose, viename […]
>>> 13. ERTMS geležinkelio kelio, kuris turi būti pradėtas eksploatuoti nuo 2016 m. birželio 15 d. iki 2021 m. sausio 1 d., įrangos projektams taikomos teisės aktų, reglamentuojančių tokių projektų vertinimą, nuostatos, galiojančios iki šio įstatymo įsigaliojimo dienos. Tokiems projektams, dėl kurių pasiūlymų pateikimo arba sutarčių sudarymo etapas užbaigtas anksčiau negu 2021 m. sausio 1 d., netaikomas išankstinio Agentūros leidimo reikalavimas. Į sutartis, pasirašytas dėl tokių projektų iki 2016 m. birželio 15 d., įtrauktoms pasirenkamosioms galimybėms iki 2031 m. birželio 16 d. netaikomas išankstinio Agentūros leidimo pradėti naudoti ERTMS geležinkelio kelio įrangą reikalavimas, net jeigu jomis pasinaudojama po 2016 m. birželio 15 d. Eismo saugos institucija, prieš išduodama leidimus pradėti naudoti stacionariuosius posistemius, kuriuos, be kita ko, sudaro ERTMS geležinkelio kelio įranga ir kuriai netaikytas išankstinio Agentūros leidimo pradėti naudoti ERTMS geležinkelio kelio įrangą reikalavimas, bendradarbiauja su Agentūra, siekdama užtikrinti, kad techniniai sprendimai visiškai užtikrintų sąveikumą pagal 2016 m. gegužės 11 d. Europos Parlamento ir Tarybos reglamento (ES) 2016/796 dėl Europos Sąjungos geležinkelių agentūros ir kuriuo panaikinamas Reglamentas (EB) Nr. 881/2004 30 straipsnio 3 dalį ir 31 straipsnio 2 dalį.
14. Iki šio įstatymo įsigaliojimo dienos išduoti saugos sertifikatai galioja ir yra laikomi lygiaverčiais šio įstatymo 1 straipsnyje išdėstyto Geležinkelių transporto eis […]
15. Iki šio įstatymo įsigaliojimo dienos infrastruktūros valdytojams išduoti saugos įgaliojimai galioja ir yra laikomi lygiaverčiais šio įstatymo 1 straipsnyje išdėstyto  […]
16. Šio įstatymo 1 straipsnyje išdėstyto Geležinkelių transporto eismo saugos įstatymo 22 straipsnio 1 dalyje, 26 straipsnio 1 dalyje ir 27 straipsnio 1 dalyje nurodyti a […]
17. Šio įstatymo 1 straipsnyje išdėstyto Geležinkelių transporto eismo saugos įstatymo 22 straipsnio 1 dalyje ir 23 straipsnio 1 dalyje nurodyti asmenys, kurie įgijo įgal […]
18. Šio įstatymo 1 straipsnyje išdėstyto Geležinkelių transporto eismo saugos įstatymo 22 straipsnio 1 dalyje ir 26 straipsnio 1 dalyje nurodyti asmenys, kurie įgijo atit […]
19. Iki šio įstatymo įsigaliojimo dienos pateikti prašymai išduoti įgaliojimus egzaminavimo centrams, traukinio mašinistų mokymo centro pripažinimo pažymėjimus, įgaliojim […]
20. Nuo šio įstatymo įsigaliojimo dienos teisės atlikti fizinių asmenų, pageidaujančių gauti traukinio mašinisto pažymėjimą, psichologinį vertinimą netenka asmenys, kurie […]
21. Šio įstatymo 1 straipsnyje išdėstyto Geležinkelių transporto eismo saugos įstatymo 29 straipsnio 1 dalyje ir 30 straipsnio 1 dalyje nurodytos atitikties įvertinimo įs […]
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
Respublikos Prezidentas Gitanas Nausėda

### x32579e95142
Tool says: a time limit has passed.
Details: terminas 2016-06-15 ankstesnis už priėmimo datą 2020-11-10 | limit: 2016-06-15, adopted: 2020-11-10
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS GELEŽINKELIŲ TRANSPORTO EISMO SAUGOS ĮSTATYMO NR. IX-1905 PAKEITIMO ĮSTATYMAS

---

## Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymas
Citing article, long: the part in question whole, the rest shortened:
14 straipsnis. Elektrinių prijungimas prie elektros tinklų
1. Elektros tinklų operatorius privalo ne vėliau kaip per 22 mėnesius arba per laikotarpį, per kurį statyti ar įrengti elektrinę planuojantis asmuo įsipareigoja pastatyti […]
2. Elektros tinklų operatorius privalo prijungti statomą elektrinę prie elektros tinklų ir tuo atveju, kai toks prijungimas galimas tik techniškai atnaujinus elektros tin […]
3. Šio straipsnio 1 ir 2 dalyse nurodyti elektrinės prijungimo prie elektros tinklų terminai gali būti pratęsti tais atvejais, kai elektros tinklų operatorius nustatytais […]
4. Elektrinės prijungimo tašką parenka ir prijungimo sąlygose nustato elektros tinklų operatorius, prie kurio valdomų elektros tinklų jungiama elektrinė, pagal statyti ar […]
5. Asmuo, planuojantis statyti ar įrengti elektrinę, turi teisę, išskyrus atvejus, kai elektrinė statoma ar įrengiama jūrinėje teritorijoje, pasirinkti kitą technologiniu […]
>>> 6. Elektros tinklų operatorius turi teisę savo nuožiūra paskirti ir kitą elektrinės prijungimo tašką, nepaisydamas statyti ar įrengti elektrinę planuojančio asmens pasirinkto prijungimo taško, kaip nurodyta šio straipsnio 5 dalyje. Dėl šio paskyrimo atsirandančios papildomos sąnaudos padengiamos šio įstatymo [[21 straipsnio 5 dalyje]] nustatyta tvarka.
6^1. Elektros tinklų galia ir pralaidumai, reikalingi aukciono laimėtojų elektrinių prijungimui prie elektros tinklų, kai vieno aukciono laimėtojo elektrinės prijungimas  […]
7. Neteko galios nuo 2022-01-01.
8. Elektros tinklų operatorius ne vėliau kaip per 30 kalendorinių dienų nuo statyti ar įrengti elektrinę planuojančio asmens prašymo išduoti išankstines prijungimo sąlyga […]
9. Statyti ar įrengti elektrinę planuojantis asmuo turi teisę dėl šio straipsnio 8 dalyje nurodytų elektros tinklų operatoriaus išduotų išankstinių prijungimo sąlygų Vals […]
10. Statyti, įrengti elektrinę ar didinti elektrinės leistiną generuoti galią planuojantis asmuo, gavęs išankstines prijungimo sąlygas, parengia ir teikia elektros tinklų […]
11. Neteko galios nuo 2019-05-01
12. Neteko galios nuo 2019-05-01
13. Neteko galios nuo 2019-05-01
14. Neteko galios nuo 2019-05-01
15. Elektros tinklų operatorius, kai asmuo, nurodytas šio straipsnio 10 dalyje, atlieka ketinimų protokole ir elektros įrenginių prijungimą prie elektros tinklų reglament […]
16. Elektros tinklų operatorius kas mėnesį teikia Energetikos ministerijai, Valstybinei energetikos reguliavimo tarybai ir subjektui, nurodytam Energetikos įstatymo 13^1  […]
17. Elektros tinklų operatorius kas mėnesį teikia Energetikos ministerijai, Valstybinei energetikos reguliavimo tarybai ir subjektui, nurodytam Energetikos įstatymo 13^1  […]
18. Elektrinių, kuriose naudojami atsinaujinantys energijos ištekliai, prijungimo prie elektros tinklų tvarką ir sąlygas, kiek nenustatyta šiame įstatyme, reglamentuoja š […]

### 87a1adf49393
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 14 str. 6 d. siunčia į 21 str. 5 d., o 21 str. 5 d. ( atsinaujinančių išteklių energetikos įstatymas) siunčia atgal į 14 str. 6 d.
Reference: „21 straipsnio 5 dalyje“ at 14 str. 6 d.
The other provision (21 str. 5 d.): Jeigu elektros tinklų operatorius iš kelių technologiniu požiūriu lygiaverčių alternatyvų savo nuožiūra, kaip nurodyta šio įstatymo 14 straipsnio 6 dalyje, paskiria ekonomiškai mažiau palankų elektrinės prijungimo prie elektros tinklų tašką, elektros tinklų operatorius privalo padengti visas pagrįstas elektrinę statančio ar įrengiančio asmens dėl to atsirandančias papildomas sąnaudas.
Adopted / register number of the citing law: Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymas
