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

## Lietuvos Respublikos prokuratūros įstatymas
Citing article, whole:
10 straipsnis. Generalinio prokuroro sudaromos komisijos
>>> 1. Generalinis prokuroras sudaro Prokurorų atrankos, Vyriausiųjų prokurorų atrankos, Prokurorų atestacijos, Prokurorų etikos, Pretendentų egzaminų komisijas.
2. Asmenų, pretenduojančių į bet kurias laisvas arba atsilaisvinsiančias prokuroro pareigas, išskyrus šio straipsnio 3 dalyje nurodytas pareigas, atrankai atlikti sudaroma Prokurorų atrankos komisija.
3. Asmenų, pretenduojančių į vyriausiojo prokuroro (vyriausiojo prokuroro pavaduotojo) pareigas, atrankai atlikti sudaroma Vyriausiųjų prokurorų atrankos komisija.
4. Prokurorų tarnybai, kvalifikacijai ir tinkamumui eiti pareigas vertinti sudaroma Prokurorų atestacijos komisija (toliau – Atestacijos komisija).
5. Prokurorų padarytiems įstatymų pažeidimams, tarnybiniams nusižengimams, prokuroro vardą žeminantiems poelgiams, taip pat kitiems Prokurorų etikos kodekso pažeidimams nagrinėti sudaroma Prokurorų etikos komisija (toliau – Etikos komisija).
6. Prokurorų atrankos, Vyriausiųjų prokurorų atrankos, Etikos ir Atestacijos komisijos sudaromos trejiems metams iš septynių narių. Asmuo į tas pačias pareigas šiose komisijose gali būti skiriamas ne daugiau kaip dviem kadencijoms iš eilės. Į kiekvieną iš šių komisijų du narius prokurorus pasiūlo kolegija, du narius prokurorus – generalinis prokuroras, iš kurių vienas turi būti siūlomas prokurorų profesinių sąjungų teikimu, po vieną nepriekaištingos reputacijos asmenį – Respublikos Prezidentas, Seimo Pirmininkas ir Ministras Pirmininkas.
TAR pastaba. 10 straipsnio 6 dalies nuostatos dėl Prokurorų atrankos, Vyriausiųjų prokurorų atrankos, Etikos, Atestacijos ir Egzaminų komisijų sudarymo tvarkos taikomos sudarant šias komisijas po įstatymo Nr. XIII-3029 įsigaliojimo (2020-06-20).
7. Pretendentų į prokurorus profesiniam pasirengimui įvertinti sudaroma Pretendentų egzaminų komisija (toliau – Egzaminų komisija).
8. Egzaminų komisija sudaroma trejiems metams iš septynių narių. Asmuo į tas pačias pareigas šioje komisijoje gali būti skiriamas ne daugiau kaip dviem kadencijoms iš eilės. Po du prokurorus pasiūlo generalinis prokuroras ir kolegija. Po vieną nepriekaištingos reputacijos socialinių mokslų srities teisės krypties mokslininką pasiūlo Respublikos Prezidentas, Seimo Pirmininkas ir Ministras Pirmininkas.
TAR pastaba. 10 straipsnio 8 dalies nuostatos dėl Prokurorų atrankos, Vyriausiųjų prokurorų atrankos, Etikos, Atestacijos ir Egzaminų komisijų sudarymo tvarkos taikomos sudarant šias komisijas po įstatymo Nr. XIII-3029 įsigaliojimo (2020-06-20).
9. Asmuo gali būti tik vienos iš šiame straipsnyje nurodytų komisijų narys.
10. Prokurorų atrankos, Vyriausiųjų prokurorų atrankos, Egzaminų, Etikos, Atestacijos komisijų sudėtį ir jų veiklos nuostatus įsakymu tvirtina generalinis prokuroras.
11. Šiame straipsnyje nurodytų komisijų narių darbas komisijose apmokamas Lietuvos Respublikos valstybės ir savivaldybių įstaigų darbuotojų ir komisijų narių darbo apmokėjimo įstatymo nustatyta tvarka.
trečiasIS SKIRSNIS
PROKURORŲ statusas ir kompetencija

### 21754e807c7a
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos generalinis prokuroras“, kuri paskutinį teisės aktą registre priėmė 2013-11-13
Register: „Lietuvos Respublikos generalinis prokuroras“ adopted 82 acts, the first 1999-12-29, the last 2013-11-13.
Adopted / register number of the citing law: Lietuvos Respublikos prokuratūros įstatymas

---

## Lietuvos Respublikos karinės jėgos naudojimo statuto patvirtinimo įstatymas
Citing article, whole:
15 straipsnis. Vadų ir kitų sprendimus panaudoti karinę jėgą priimančių asmenų pareigos
>>> 1. Lietuvos kariuomenės vadas užtikrina karių mokymą ir rengimą teisėtai ir tinkamai panaudoti karinę jėgą.
2. Karinių vienetų vadai ir kiti sprendimus panaudoti karinę jėgą priimantys asmenys užtikrina, kad karinė jėga būtų naudojama tinkamai ir teisėtai, ir inicijuoja tyrimus dėl galbūt neteisėto karinės jėgos panaudojimo.

### f1c0ba684d5f
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos kariuomenės vadas“, kuri paskutinį teisės aktą registre priėmė 2013-08-29
Register: „Lietuvos kariuomenės vadas“ adopted 19 acts, the first 2005-02-07, the last 2013-08-29.
Adopted / register number of the citing law: Lietuvos Respublikos karinės jėgos naudojimo statuto patvirtinimo įstatymas

---

## Lietuvos Respublikos finansinio tvarumo įstatymas
Citing article, long: the part in question whole, the rest shortened:
26^2 straipsnis. Minimalaus nuosavų lėšų ir tinkamų įsipareigojimų dydžio reikalavimo taikymas subjektams, kurie patys nėra pertvarkytini subjektai
1. Įstaigos, kurios yra pertvarkytino subjekto arba trečiosiose valstybėse įsteigto subjekto partronuojamosios įmonės, bet pačios nėra pertvarkytini subjektai, šio įstaty […]
2. Lietuvos Respublikoje licencijuota ES patronuojančioji įmonė, kuri nėra pertvarkytinas subjektas, bet yra trečiųjų valstybių subjektų patronuojamoji įmonė, šio įstatym […]
2^1. Neatsižvelgdama į šio straipsnio 1 dalies nuostatas, pertvarkymo institucija turi teisę nuspręsti, kad įstaigos, kurios yra pertvarkytino subjekto arba trečiosiose v […]
1) patronuojamoji įmonė atitinka vieną iš šių sąlygų:
a) patronuojamąją įmonę tiesiogiai valdo pertvarkytinas subjektas ir:
i) pertvarkytinas subjektas yra ES patronuojančioji finansų kontroliuojančioji bendrovė arba ES patronuojančioji mišrią veiklą vykdanti finansų kontroliuojančioji bendrov […]
ii) tiek patronuojamoji įmonė, tiek pertvarkytinas subjektas yra įsteigti toje pačioje valstybėje narėje ir priklauso tai pačiai pertvarkytinai grupei;
iii) pertvarkytinas subjektas tiesiogiai nevaldo jokios kitos patronuojamosios įmonės, kuri yra įstaiga ar šio įstatymo 1 straipsnio 2 dalies 4 ar 5 punkte nurodytas subj […]
iv) patronuojamajai įmonei atskaitymai, kuriuos reikalaujama atlikti pagal Reglamento (ES) Nr. 575/2013 72e straipsnio 5 dalį, turėtų neproporcingai didelį poveikį;
b) patronuojamajai įmonei papildomo kapitalo reikalavimas taikomas tik konsoliduotai, o šio įstatymo 25, 25^2, 25^3 straipsniuose nurodytus reikalavimus nustačius konsoli […]
2) šio įstatymo 25, 25^2, 25^3 straipsniuose nurodytų reikalavimų tenkinimas konsoliduotai užuot tenkinus individualiai nedaro reikšmingo neigiamo poveikio:
a) grupės pertvarkymo strategijos patikimumui ir įgyvendinamumui arba
b) patronuojamosios įmonės gebėjimui laikytis savo nuosavų lėšų reikalavimo, kai pertvarkymo institucija jos atžvilgiu pasinaudojo teisėmis pagal šio įstatymo 46 straipsn […]
c) atitinkamos patronuojamosios įmonės ar kitų pertvarkytinos grupės subjektų vidinio nuostolių perkėlimo ir rekapitalizavimo mechanizmo pakankamumui, įskaitant kapitalo  […]
3. Kai pertvarkytini subjektai yra šio įstatymo 2 straipsnio 16^2 dalies 2 punkte nurodytos įstaigos, tos kredito įstaigos, kurias nuolat kontroliuoja centrinė įstaiga, b […]
>>> 4. Šio straipsnio 1, 2 ir 3 dalyse nurodytiems subjektams taikomas minimalaus nuosavų lėšų ir tinkamų įsipareigojimų dydžio reikalavimas nustatomas pagal šio įstatymo [[26^3 straipsnyje]] ir, kai taikytina, 108 straipsnyje nustatytą tvarką ir remiantis šio įstatymo 25 straipsnyje nustatytais reikalavimais.
5. Šio straipsnio 1 dalyje nurodytiems subjektams taikomas šio įstatymo 25 straipsnio 1 dalyje nurodytas reikalavimas turi būti tenkinimas taikant vieną ar abi šias priem […]
1) įsipareigojimus, kurie atitinka šias sąlygas:
a) jie išleidžiami pertvarkytinam subjektui ir yra jo įsigyti tiesiogiai arba netiesiogiai per kitus subjektus, priklausančius pertvarkytinai grupei, kurie įsipareigojimu […]
b) jie tenkina tinkamumo kriterijus, nustatytus Reglamento (ES) Nr. 575/2013 72a straipsnyje, išskyrus šio reglamento 72b straipsnio 2 dalies b, c, k, l ir m punktus ir 7 […]
c) subjektui iškėlus bankroto bylą, jie būtų įvykdyti tik patenkinus reikalavimus, kylančius iš kitų įsipareigojimų, neatitinkančių šios dalies a punkto sąlygos, ir jie n […]
d) jiems taikomi nurašymo ar konvertavimo įgaliojimai pagal šio įstatymo 58, 59 ir 60 straipsnius tokiu būdu, kuris atitinka pertvarkytinos grupės pertvarkymo strategiją, […]
e) jų nuosavybės teisių įsigijimo nei tiesiogiai, nei netiesiogiai nefinansuoja subjektas, kuriam taikomas šis straipsnis;
f) juos reglamentuojančiose nuostatose nei tiesiogiai, nei netiesiogiai nenurodoma, kad subjektas, kuriam taikomas šis straipsnis, atitinkamai pareikalautų, išpirktų, atp […]
g) jų turėtojui nesuteikiama teisė paspartinti palūkanų ar pagrindinės sumos būsimų suplanuotų mokėjimų, išskyrus atvejus, kai subjektas, kuriam taikomas šis straipsnis,  […]
h) jų mokėtinų palūkanų arba dividendų sumų dydis nėra keičiamas, remiantis subjekto, kuriam taikomas šis straipsnis, arba jo patronuojančiosios įmonės kreditingumu;
2) nuosavas lėšas:
a) bendro 1 lygio nuosavą kapitalą;
b) kitas nuosavas lėšas, kurios išleidžiamos subjektams, priklausantiems tai pačiai pertvarkytinai grupei, ir yra jų įsigytos arba kurios išleidžiamos subjektams, neprikl […]
6. Kai šio straipsnio 1 dalyje nurodytas subjektas minimalaus nuosavų lėšų ir tinkamų įsipareigojimų reikalavimą tenkina konsoliduotai, į šio subjekto nuosavų lėšų ir tin […]
1) įsipareigojimai, išleisti pertvarkytinam subjektui ir jo įsigyti tiesiogiai ar netiesiogiai per kitus subjektus, kurie priklauso tai pačiai pertvarkytinai grupei ir nė […]
2) įsipareigojimai, išleisti esamam akcininkui (juridiniam arba fiziniam asmeniui), kuris nepriklauso tai pačiai pertvarkytinai grupei.
7. Šio straipsnio 6 dalies 1 ir 2 punktuose nurodyti įsipareigojimai negali viršyti sumos, nustatytos iš minimalaus nuosavų lėšų ir tinkamų įsipareigojimų reikalavimo, ta […]
1) įsipareigojimų, išleistų subjektui, konsoliduotai tenkinančiam minimalaus nuosavų lėšų ir tinkamų įsipareigojimų reikalavimą, ir jo įsigytų tiesiogiai ar netiesiogiai  […]
2) nuosavų lėšų, išleistų pagal šio straipsnio 5 dalies 2 punktą, sumą.

### 548fd0b7609c
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 26^2 str. 4 d. siunčia į 26^3 str., o 26^3 str. 3 d. ( finansinio tvarumo įstatymas) siunčia atgal į 26^2 str.
Reference: „26^3 straipsnyje“ at 26^2 str. 4 d.
The other provision (26^3 str. 3 d.): Pagal šį straipsnį priimtame bendrame sprendime gali būti nustatyta, kad, jeigu tai neprieštarauja pertvarkymo strategijai ir pertvarkytinas subjektas nėra tiesiogiai ar netiesiogiai nusipirkęs pakankamai įsipareigojimus atitinkančių priemonių pagal šio įstatymo 26^2 straipsnį, patronuojamoji įmonė turi teisę iš dalies tenkinti šio įstatymo 25^3 straipsnyje nustatytus reikalavimus subjektams, kurie nepriklauso pertvarkytinai grupei, išleistomis ir jų nupirktomis priemonėmis.
Adopted / register number of the citing law: Lietuvos Respublikos finansinio tvarumo įstatymas

### f7f7d459f546
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 26^2 str. 4 d. siunčia į 26^3 str., o 26^3 str. 9 d. ( finansinio tvarumo įstatymas) siunčia atgal į 26^2 str.
Reference: „26^3 straipsnyje“ at 26^2 str. 4 d.
The other provision (26^3 str. 9 d.): Jeigu per keturis mėnesius nuo pasiūlymo priimti bendrą sprendimą gavimo dienos nėra priimamas bendras sprendimas dėl pertvarkytinos grupės subjektui individualiu pagrindu taikomo šio įstatymo 26^2 straipsnyje nustatyto reikalavimo lygio, to subjekto pertvarkymo institucija priima sprendimą, kai tenkinamos visos šios sąlygos:
Adopted / register number of the citing law: Lietuvos Respublikos finansinio tvarumo įstatymas

---

## LIETUVOS RESPUBLIKOS UŽIMTUMO ĮSTATYMO NR. XII-2470 2, 4, 5^1, 16, 17, 20, 24, 25, 30^1, 30^2, 31, 32, 35, 38, 39^3, 40, 41, 42, 43, 44, 45, 47, 48, 48^1, 50 ST
Citing article, whole:
21 straipsnis. 43 straipsnio pakeitimas
Pakeisti 43 straipsnį ir jį išdėstyti taip:
„43 straipsnis. Subsidija darbo asistento išlaidoms
1. Darbdaviui skiriama subsidija darbo asistento išlaidoms, jeigu darbo funkcijoms atlikti nustatytas darbo asistento pagalbos poreikis:
1) asmenims, nurodytiems šio įstatymo 25 straipsnio 1, 2, 3, 11, 12 ir 13 punktuose;
>>> 2) darbingo amžiaus užimtiems asmenims, kuriems pirmą kartą nustatytas iki 55 procentų dalyvumo lygis (iki 2023 m. gruodžio 31 d. – iki 55 procentų darbingumo lygis) arba sunkaus, vidutinio ar lengvo neįgalumo lygis (iki 2023 m. gruodžio 31 d. – sunkus, vidutinis ar lengvas neįgalumo lygis);
>>> 3) darbingo amžiaus užimtiems asmenims, kuriems, pasikeitus dalyvumo lygiui (iki 2023 m. gruodžio 31 d. – darbingumo lygiui) ar neįgalumo lygiui, nustatytas mažesnis, negu buvo, dalyvumo lygis (iki 2023 m. gruodžio 31 d. – darbingumo lygis) arba neįgalumo lygis.
2. Darbo asistento pagalbos poreikį ir jo terminą nustato ir informaciją apie priimtą sprendimą nustatyti darbo asistento pagalbos poreikį Užimtumo tarnybai pateikia Asmens su negalia teisių apsaugos agentūra Asmens su negalia teisių apsaugos agentūros direktoriaus nustatyta tvarka, suderinta su Užimtumo tarnyba.
3. Vienam darbo asistentui priskiriamų šio straipsnio 1 dalyje nurodytų asmenų skaičius nustatomas Lietuvos Respublikos Vyriausybės ar jos įgaliotos institucijos nustatyta tvarka.
4. Subsidija darbo asistento išlaidoms sudaro 62 procentus subsidijos skyrimo mėnesį galiojančio Lietuvos Respublikos Vyriausybės patvirtinto minimaliojo valandinio atlygio dydžio už kiekvieną šio straipsnio 1 dalyje nurodytą asmenį, atsižvelgiant į šių asmenų faktiškai dirbtą laiką, kai darbui atlikti buvo suteikta darbo asistento pagalba. Jeigu darbo asistento pagalba tuo pačiu metu teikiama keliems asmenims, jų faktiškai dirbtos valandos, į kurias atsižvelgiant apskaičiuojamas subsidijos darbo asistento išlaidoms dydis, nėra sumuojamos.“

### x0e5054176c7
Tool says: a time limit has passed.
Details: terminas 2023-12-31 ankstesnis už priėmimo datą 2024-05-16 | limit: 2023-12-31, adopted: 2024-05-16
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS UŽIMTUMO ĮSTATYMO NR. XII-2470 2, 4, 5^1, 16, 17, 20, 24, 25, 30^1, 30^2, 31, 32, 35, 38, 39^3, 40, 41, 42, 43, 44, 45, 47, 48, 48^1, 50 STRAIPSNIŲ, IV SKYRIAUS PAKEITIMO IR ĮSTAT

### x6931e7aded9
Tool says: a time limit has passed.
Details: terminas 2023-12-31 ankstesnis už priėmimo datą 2024-05-16 | limit: 2023-12-31, adopted: 2024-05-16
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS UŽIMTUMO ĮSTATYMO NR. XII-2470 2, 4, 5^1, 16, 17, 20, 24, 25, 30^1, 30^2, 31, 32, 35, 38, 39^3, 40, 41, 42, 43, 44, 45, 47, 48, 48^1, 50 STRAIPSNIŲ, IV SKYRIAUS PAKEITIMO IR ĮSTAT

### x088cf2ce038
Tool says: a time limit has passed.
Details: terminas 2023-12-31 ankstesnis už priėmimo datą 2024-05-16 | limit: 2023-12-31, adopted: 2024-05-16
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS UŽIMTUMO ĮSTATYMO NR. XII-2470 2, 4, 5^1, 16, 17, 20, 24, 25, 30^1, 30^2, 31, 32, 35, 38, 39^3, 40, 41, 42, 43, 44, 45, 47, 48, 48^1, 50 STRAIPSNIŲ, IV SKYRIAUS PAKEITIMO IR ĮSTAT

### xa5212ece1a0
Tool says: a time limit has passed.
Details: terminas 2023-12-31 ankstesnis už priėmimo datą 2024-05-16 | limit: 2023-12-31, adopted: 2024-05-16
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS UŽIMTUMO ĮSTATYMO NR. XII-2470 2, 4, 5^1, 16, 17, 20, 24, 25, 30^1, 30^2, 31, 32, 35, 38, 39^3, 40, 41, 42, 43, 44, 45, 47, 48, 48^1, 50 STRAIPSNIŲ, IV SKYRIAUS PAKEITIMO IR ĮSTAT

---

## LIETUVOS RESPUBLIKOS VIDAUS TARNYBOS STATUTO PATVIRTINIMO ĮSTATYMAS
Citing article, whole:
37 straipsnis. Vertinimo komisija
1. Pareigūnų tarnybinei veiklai vertinti statutinių įstaigų vadovų sprendimais sudaromos pareigūnų vertinimo komisijos. Centrinei statutinei įstaigai pavaldžių statutinių įstaigų vadovų ir jų pavaduotojų, taip pat šių įstaigų vertinimo komisijų narių tarnybinę veiklą vertina centrinės statutinės įstaigos vadovo sudaryta vertinimo komisija. Centrinių statutinių įstaigų vadovų ir jų pavaduotojų, šių įstaigų vertinimo komisijų narių tarnybinę veiklą vertina ministro sudaryta vertinimo komisija.
2. Vertinimo komisija sudaroma 2 metams iš ne mažiau kaip 5 narių. Vertinimo komisiją sudariusio asmens motyvuotu sprendimu arba vertinimo komisijos nario motyvuotu prašymu vertinimo komisijos sudėtis gali būti keičiama nepraėjus 2 metams nuo vertinimo komisijos sudarymo dienos. Jeigu statutinėje įstaigoje veikia profesinė sąjunga ir pareigūnas, kurio tarnybinė veikla vertinama, yra šios profesinės sąjungos narys, vienas vertinimo komisijos narys turi būti šios profesinės sąjungos atstovas. Kitais atvejais vertinimo komisijoje stebėtojų teisėmis dalyvauja darbo tarybos atstovas.

### xe139e888dae
Tool says: a time limit has passed.
Details: terminas 1990-03-11 ankstesnis už priėmimo datą 2003-04-29 | limit: 1990-03-11, adopted: 2003-04-29
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS VIDAUS TARNYBOS STATUTO PATVIRTINIMO ĮSTATYMAS

### xddd2d5ef0dc
Tool says: a time limit has passed.
Details: terminas 1991-08-23 ankstesnis už priėmimo datą 2003-04-29 | limit: 1991-08-23, adopted: 2003-04-29
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS VIDAUS TARNYBOS STATUTO PATVIRTINIMO ĮSTATYMAS

### xef4dbfb20ab
Tool says: a time limit has passed.
Details: terminas 1991-08-23 ankstesnis už priėmimo datą 2003-04-29 | limit: 1991-08-23, adopted: 2003-04-29
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS VIDAUS TARNYBOS STATUTO PATVIRTINIMO ĮSTATYMAS

### x8ab65acf1b1
Tool says: a time limit has passed.
Details: terminas 1991-08-23 ankstesnis už priėmimo datą 2003-04-29 | limit: 1991-08-23, adopted: 2003-04-29
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS VIDAUS TARNYBOS STATUTO PATVIRTINIMO ĮSTATYMAS

### x54a1f737ff5
Tool says: a time limit has passed.
Details: terminas 1991-12-31 ankstesnis už priėmimo datą 2003-04-29 | limit: 1991-12-31, adopted: 2003-04-29
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS VIDAUS TARNYBOS STATUTO PATVIRTINIMO ĮSTATYMAS

### x771f13848af
Tool says: a time limit has passed.
Details: terminas 1991-12-02 ankstesnis už priėmimo datą 2003-04-29 | limit: 1991-12-02, adopted: 2003-04-29
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS VIDAUS TARNYBOS STATUTO PATVIRTINIMO ĮSTATYMAS

### xe6914f088d3
Tool says: a time limit has passed.
Details: terminas 1991-12-31 ankstesnis už priėmimo datą 2003-04-29 | limit: 1991-12-31, adopted: 2003-04-29
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS VIDAUS TARNYBOS STATUTO PATVIRTINIMO ĮSTATYMAS

---

## LIETUVOS RESPUBLIKOS ELEKTROS ENERGETIKOS ĮSTATYMO NR. VIII-1881 2, 42, 43, 44, 60, 67 IR 69 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Citing article, long: the part in question whole, the rest shortened:
8 straipsnis. Įstatymo įsigaliojimas, įgyvendinimas ir taikymas
1. Šis įstatymas, išskyrus 4 straipsnio 1 dalį, 6 straipsnį ir šio straipsnio 2–5 dalis, įsigalioja 2025 m. gegužės 1 d.
2. Šio įstatymo 4 straipsnio 1 dalis įsigalioja 2026 m. sausio 1 d.
3. Šio įstatymo 6 straipsnis įsigalioja 2025 m. spalio 1 d.
4. Lietuvos Respublikos Vyriausybė ir energetikos ministras iki 2025 m. balandžio 30 d. priima šio įstatymo 1 straipsnyje išdėstytos Lietuvos Respublikos elektros energet […]
5. Valstybinė energetikos reguliavimo taryba iki 2025 m. rugsėjo 30 d. priima šio įstatymo 6 straipsnyje išdėstytos Elektros energetikos įstatymo 69 straipsnio 2 dalies n […]
6. Buitiniai elektros energijos vartotojai (toliau – buitinis vartotojas), kurie iki 2025 m. balandžio 30 d. yra sudarę elektros energijos pirkimo–pardavimo ir persiuntim […]
7. Buitiniai vartotojai, kurie iki 2025 m. balandžio 30 d. yra sudarę elektros energijos pirkimo–pardavimo ir persiuntimo paslaugos teikimo sutartis su nepriklausomu tiek […]
8. Buitiniai vartotojai, kurie iki 2025 m. balandžio 30 d. yra sudarę elektros energijos pirkimo–pardavimo ir persiuntimo paslaugos teikimo sutartis su nepriklausomu tiek […]
9. Elektros energetikos įstatymo 69 straipsnio 14 ir 15 dalyse nurodyti elektros energijos vartotojai, kurie iki 2025 m. balandžio 30 d. yra sudarę elektros energijos pir […]
10. Garantinis elektros energijos tiekėjas (toliau – garantinis tiekėjas) per 20 darbo dienų nuo 2025 m. gegužės 1 d. raštu ir (ar) elektroninių ryšių priemonėmis informu […]
11. Garantinis tiekėjas ne vėliau kaip iki 2026 m. vasario 1 d. raštu ir (ar) elektroninių ryšių priemonėmis informuoja buitinius vartotojus, kuriems informavimo dieną už […]
12. Garantinis tiekėjas ne vėliau kaip iki 2027 m. vasario 1 d. raštu ir (ar) elektroninių ryšių priemonėmis informuoja buitinius vartotojus, kuriems informavimo dieną už […]
13. Garantinis tiekėjas ne vėliau kaip iki 2028 m. vasario 1 d. raštu ir (ar) elektroninių ryšių priemonėmis informuoja buitinius vartotojus, kuriems informavimo dieną už […]
14. Garantinis tiekėjas ne vėliau kaip iki 2029 m. vasario 1 d. raštu ir (ar) elektroninių ryšių priemonėmis informuoja buitinius vartotojus, kuriems informavimo dieną už […]
15. Šio straipsnio 6–14 dalyse nurodytais atvejais informaciją apie elektros energijos vartotojų duomenis, reikalingus elektros energijos pirkimo–pardavimo ir persiuntimo […]
16. Šio įstatymo 4 straipsnio 1 dalyje išdėstyto Elektros energetikos įstatymo 44 straipsnio 2 dalies 3 punkto nuostatos taikomos apskaičiuojant garantinio tiekimo kainą  […]
17. Elektros energijos vartotojas, kurio duomenys iki 2025 m. balandžio 30 d. buvo perduoti nepriklausomiems tiekėjams pagal iki 2025 m. balandžio 30 d. galiojusias Elekt […]
>>> 18. Šio įstatymo 3 straipsnyje išdėstyto Elektros energetikos įstatymo 43 straipsnio 1 dalyje nurodyti buitiniai vartotojai, kuriems 2025 m. balandžio 30 d. elektros energija tiekiama visuomeninio tiekėjo ir kurių objekto elektros įrenginiai pirmą kartą buvo prijungti prie skirstomųjų tinklų iki 2022 m. liepos 1 d., turi teisę gauti elektros energiją iš visuomeninio tiekėjo iki 2029 m. gruodžio 31 d. Ši nuostata netaikoma Elektros energetikos įstatymo 69 straipsnio 14 ir 15 dalyse nurodytiems elektros energijos vartotojams.
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
Respublikos Prezidentas Gitanas Nausėda

### x98fbb408c67
Tool says: a time limit has passed.
Details: terminas 2022-07-01 ankstesnis už priėmimo datą 2025-04-17 | limit: 2022-07-01, adopted: 2025-04-17
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS ELEKTROS ENERGETIKOS ĮSTATYMO NR. VIII-1881 2, 42, 43, 44, 60, 67 IR 69 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

---

## Lietuvos Respublikos Seimo statutas
Citing article, whole:
4 straipsnis. Seimo nario priesaikos priėmimo tvarka
1. Seimo nario priesaiką priima Lietuvos Respublikos Konstitucinio Teismo (toliau - Konstitucinio Teismo) pirmininkas, o jei jo nėra arba jei jis laikinai negali eiti šių pareigų, - laikinai einantis jo pareigas Konstitucinio Teismo teisėjas.
2. Seimo narys prisiekia stovėdamas priešais priimantį priesaiką asmenį, skaito priesaiką padėjęs ranką ant Konstitucijos.
3. Baigęs skaityti priesaiką, Seimo narys pasirašo vardinį priesaikos lapą.
4. Priesaikos tekstas netaisomas ir nekeičiamas, galima išbraukti tik paskutinįjį priesaikos sakinį. Šios nuostatos nesilaikymas, kaip ir atsisakymas pasirašyti vardinį priesaikos lapą arba pasirašymas su išlyga, reiškia, kad Seimo narys neprisiekė.
>>> 5. Vardiniai priesaikos lapai perduodami priėmusiam priesaiką Konstitucinio Teismo pirmininkui ar Konstitucinio Teismo teisėjui, kuris juos patikrina ir perskaito Seimo narių, įgijusių visas Tautos atstovo teises, pavardes.
6. Seimo narys privalo prisiekti iš naujo, jeigu po to, kai buvo nutrūkę jo įgaliojimai, pagal Konstituciją ir įstatymus jis vėl tampa Seimo nariu.
7. Seimo narys turi prisiekti pirmajame naujai išrinkto Seimo posėdyje. Seimo narys, negalintis atvykti į pirmąjį naujai išrinkto Seimo posėdį dėl ypač svarbios pateisinamos priežasties, prisiekia kitame, artimiausiame, Seimo posėdyje, kai tik išnyksta ši ypač svarbi pateisinama priežastis. Seimo narys, išrinktas vėliau, prisiekia artimiausiame Seimo posėdyje.

### c9634f60e795
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“, kuri paskutinį teisės aktą registre priėmė 2013-12-04
Register: „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“ adopted 583 acts, the first 2003-11-10, the last 2013-12-04.
Adopted / register number of the citing law: Lietuvos Respublikos Seimo statutas

---

## Lietuvos Respublikos vaikų išlaikymo išmokų įstatymas
Citing article, whole:
1 straipsnis. Įstatymo paskirtis ir taikymas
1. Šiuo įstatymu nustatomas valstybės įsipareigojimo garantuoti šio įstatymo nustatyto dydžio vaiko išlaikymą, kai yra šiame įstatyme nustatytos sąlygos, vykdymas ir valstybės mokamų išmokų, skirtų vaikams išlaikyti (toliau – išmokos), administravimo pagrindai.
>>> 2. Šis įstatymas taikomas asmenims, nesukakusiems 18 metų, taip pat vyresniems negu 18 metų asmenims, kuriems nustatytas 0–25 procentų dalyvumo lygis (iki 2023 m. gruodžio 31 d. – 0–25 procentų darbingumo lygis ar didelių specialiųjų poreikių lygis arba iki 2005 m. birželio 30 d. – I invalidumo grupė) ir kuriems iki sukankant 18 metų buvo nustatytas neįgalumo lygis (toliau – vaikas), ir vienam iš tėvų, su kuriuo teismo sprendimu arba tėvų susitarimu nustatyta vaiko gyvenamoji vieta, arba globėjui (rūpintojui), kurie kreipiasi dėl išmokų ir kurie atitinka šiame įstatyme nustatytas sąlygas, taip pat asmenims, kurie teismo sprendimu arba pagal teismo patvirtintą vaiko išlaikymo sutartį privalo mokėti vaiko išlaikymo lėšas, bet nevykdo teismo sprendimo arba nemoka visos teismo priteistos sumos.

### xbe6d01b35d7
Tool says: a time limit has passed.
Details: terminas 2005-06-30 ankstesnis už priėmimo datą 2006-12-19 | limit: 2005-06-30, adopted: 2006-12-19
Adopted / register number of the citing law: Lietuvos Respublikos vaikų išlaikymo išmokų įstatymas

---

## Lietuvos Respublikos nacionalinio plėtros banko įstatymas
Citing article, whole:
13 straipsnis. Finansavimo šaltiniai ir laikinai laisvų lėšų naudojimas
1. Šio įstatymo 6 straipsnyje nurodytų NPB funkcijų įgyvendinimas gali būti finansuojamas iš valstybės ir savivaldybių biudžetų, Europos Sąjungos, tarptautinių finansų institucijų ir (ar) kitų lėšų.
>>> 2. NPB, atsižvelgdamas į šio ir kitų įstatymų reikalavimus, turi teisę šiame įstatyme nurodytiems NPB tikslams pasiekti, uždaviniams įgyvendinti ir funkcijoms atlikti naudoti nuosavas, pasiskolintas, įgyvendinamų skatinamųjų finansinių priemonių ir valdomų fondų fondų lėšas.
>>> 3. NPB įgyvendinamų skatinamųjų finansinių priemonių ir (ar) valdomų fondų fondų laikinai laisvos lėšos finansų ministro nustatyta tvarka investuojamos ir (ar) Vyriausybės nustatyta tvarka naudojamos kitoms NPB įgyvendinamoms skatinamosioms finansinėms priemonėms įgyvendinti ir (ar) fondų fondams valdyti, užtikrinant lėšų grąžinimą į atitinkamą skatinamosios finansinės priemonės ir (ar) fondų fondo sąskaitą.
>>> 4. NPB įgyvendinamų skatinamųjų finansinių priemonių ir (ar) valdomų fondų fondų lėšos Vyriausybės sprendimu Vyriausybės nustatyta tvarka gali būti skiriamos NPB įstatiniam kapitalui didinti, jeigu tai neprieštarauja Lietuvos Respublikos ir Europos Sąjungos teisės aktams.

### b1ee6a441b25
Tool says: the same word twice.
Details: 
Adopted / register number of the citing law: Lietuvos Respublikos nacionalinio plėtros banko įstatymas

### e0d1b37101bb
Tool says: the same word twice.
Details: 
Adopted / register number of the citing law: Lietuvos Respublikos nacionalinio plėtros banko įstatymas

### 2b4a1d1f5b33
Tool says: the same word twice.
Details: 
Adopted / register number of the citing law: Lietuvos Respublikos nacionalinio plėtros banko įstatymas

---

## Lietuvos Respublikos valstybinio socialinio draudimo fondo biudžeto 2016 metų rodiklių patvirtinimo įstatymas
Citing article, long: the part in question whole, the rest shortened:
9 straipsnis. Įstatymo įsigaliojimas.
Šis įstatymas įsigalioja 2016 m. sausio 1 d.
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
Respublikos Prezidentė Dalia Grybauskaitė
Lietuvos Respublikos
valstybinio socialinio draudimo
fondo biudžeto 2016 metų rodiklių
patvirtinimo įstatymo
1 priedas
LIETUVOS RESPUBLIKOS VALSTYBINIO SOCIALINIO DRAUDIMO FONDO 2016 METŲ BIUDŽETAS
Eur
1. Pajamos
3 343 095 520
1.1. Draudėjų valstybinio socialinio draudimo įmokos
2 919 058 204
1.2. Apdraustųjų valstybinio socialinio draudimo įmokos
307 480 681
1.3. Savarankiškai dirbančių asmenų valstybinio socialinio draudimo įmokos
98 395 186
1.4. Valstybinio savanoriškojo socialinio draudimo įmokos
651 000
1.5. Delspinigiai, palūkanos ir baudos
1 723 239
1.6. Asignavimai iš Lietuvos Respublikos valstybės biudžeto
2 018 049
1.7. Atgautos į ankstesnių metų išlaidas iškeltos abejotinai atgautinos sumos
0
1.8. Veiklos pajamos ir iš įtraukto į Fondo apskaitą turto gaunamos pajamos
13 769 161
1.9. Iki 2012 m. gruodžio 31 d. sveikatos draudimo įmokos iš socialinio draudimo pašalpų
0
1.10. Lėšos už Europos Sąjungos institucijų pensijų sistemoje įgytas pensines teises
0
2. Išlaidos
3 438 964 675
2.1. Pensijų socialiniam draudimui
2 451 337 382
2.2. Ligos ir motinystės socialiniam draudimui
465 809 107
2.3. Nedarbo socialiniam draudimui
106 258 802
2.3.1. Nedarbo draudimo išmokoms
77 296 800
2.3.2. Aktyvios darbo rinkos politikos priemonėms
28 962 002
2.4. Nelaimingų atsitikimų darbe ir profesinių ligų socialiniam draudimui
19 065 973
2.5. Iki 2012 m. gruodžio 31 d. lėšos, pervedamos į Privalomojo sveikatos draudimo fondą
0
2.6. Lėšos, pervedamos į pensijų fondus
153 762 567
2.7. Neatgautinos ir abejotinai atgautinos sumos
15 000 000
2.8. Veiklos sąnaudos
227 730 844
2.8.1. Fondo administravimo įstaigų finansavimo sąnaudos
72 219 458
2.8.2. Ilgalaikio turto nusidėvėjimas ir amortizacija
4 923 540
2.8.3. Kitos Fondo veiklos sąnaudos
150 587 846
3. Einamųjų metų rezultatas
-95 869 155
____________________________
Lietuvos Respublikos
valstybinio socialinio draudimo
fondo biudžeto 2016 metų rodiklių
patvirtinimo įstatymo
2 priedas
LIETUVOS RESPUBLIKOS VALSTYBINIO SOCIALINIO DRAUDIMO FONDO BIUDŽETO 2016 METŲ PINIGŲ SRAUTAI
Eur
1. Įprastinė veikla
-123 961 095
1.1. Fondo įprastinė veikla
-123 961 095
1.1.1. Pinigų įplaukos
3 404 884 133
1.1.1.1. Draudėjų valstybinio socialinio draudimo įmokos
2 881 273 548
1.1.1.1.1. Pensijų socialiniam draudimui
2 357 054 658
1.1.1.1.2. Ligos ir motinystės socialiniam draudimui
343 304 424
1.1.1.1.3. Ligos ir motinystės socialiniam draudimui, kai draudžiama motinystės, tėvystės ir motinystės (tėvystės) pašalpoms
54 230
1.1.1.1.4. Nedarbo socialiniam draudimui
111 094 016
1.1.1.1.5. Nelaimingų atsitikimų darbe ir profesinių ligų socialiniam draudimui
20 190 630
1.1.1.1.6. Iki 2012 m. gruodžio 31 d. sveikatos draudimui
0
1.1.1.1.7. Pensijų ir nedarbo socialiniam draudimui valstybės lėšomis
47 922 750
1.1.1.1.7.1. Pensijų socialiniam draudimui valstybės lėšomis
46 030 860
1.1.1.1.7.2. Nedarbo socialiniam draudimui valstybės lėšomis
1 891 890
1.1.1.1.8. Nelaimingų atsitikimų darbe ir profesinių ligų socialiniam draudimui valstybės lėšomis
31 220
>>> 1.1.1.1.9. Pensijų, ligos ir motinystės socialiniam draudimui, iki 2012 m. gruodžio 31 d. sveikatos draudimui valstybės lėšomis
1 621 620
1.1.1.1.9.1. Pensijų socialiniam draudimui valstybės lėšomis
1 435 980
1.1.1.1.9.2. Ligos ir motinystės socialiniam draudimui valstybės lėšomis
185 640
1.1.1.1.9.3. Iki 2012 m. gruodžio 31 d. sveikatos draudimui valstybės lėšomis
0
1.1.1.2. Apdraustųjų valstybinio socialinio draudimo įmokos
303 483 432
1.1.1.2.1. Pensijų socialiniam draudimui
303 483 432
1.1.1.2.2. Iki 2012 m. gruodžio 31 d. sveikatos draudimui
0
1.1.1.3. Savarankiškai dirbančių asmenų valstybinio socialinio draudimo įmokos
97 411 236
1.1.1.3.1. Pensijos pagrindinės ir papildomos dalių draudimui
92 477 930
1.1.1.3.2. Ligos ir motinystės socialiniam draudimui, kai draudžiama motinystės, tėvystės ir motinystės (tėvystės) pašalpoms
4 933 306
1.1.1.4. Valstybinio savanoriškojo socialinio draudimo įmokos
651 000
1.1.1.5. Delspinigiai, palūkanos ir baudos
1 378 591
1.1.1.6. Asignavimai iš Lietuvos Respublikos valstybės biudžeto
107 018 049
1.1.1.7. Veiklos pajamos ir iš įtraukto į Fondo apskaitą turto gaunamos pajamų įplaukos
13 668 277
1.1.1.7.1. Fondo veiklos sąnaudų kompensavimas už surinktas ir pervestas įmokas
7 868 277
1.1.1.7.1.1. Pensijų fondai
862 223
1.1.1.7.1.2. Užimtumo fondas
118 744
1.1.1.7.1.3. Privalomojo sveikatos draudimo fondas
3 908 310
1.1.1.7.1.4. Kitos kompensavimo sumos
2 979 000
1.1.1.7.2. Kitos veiklos pajamos
5 800 000
1.1.1.8. Iki 2012 m. gruodžio 31 d. įmokų sveikatos draudimui įplaukos iš socialinio draudimo pašalpų
0
1.1.1.9. Lėšos už Europos Sąjungos institucijų pensijų sistemoje įgytas pensines teises
0
1.1.2. Pinigų išlaidos
-3 528 845 228
1.1.2.1. Pensijų socialiniam draudimui
-2 556 337 382
1.1.2.2. Ligos ir motinystės socialiniam draudimui
-472 809 107
1.1.2.3. Nedarbo socialiniam draudimui
-106 258 802
1.1.2.3.1. Nedarbo draudimo išmokoms
-77 296 800
1.1.2.3.2. Aktyvios darbo rinkos politikos priemonėms
-28 962 002
1.1.2.4. Nelaimingų atsitikimų darbe ir profesinių ligų socialiniam draudimui
-19 065 973
1.1.2.5. Iki 2012 m. gruodžio 31 d. lėšos, pervedamos į Privalomojo sveikatos draudimo fondą
0
1.1.2.6. Lėšos, pervedamos į pensijų fondus
-151 456 129
1.1.2.7. Fondo administravimo įstaigų finansavimas
-72 530 858
1.1.2.8. Kitos Fondo veiklos sąnaudos
-150 386 977
1.2. Kita Fondui pavesta veikla
0
1.2.1. Pinigų įplaukos
1 251 003 328
1.2.1.1. Lietuvos Respublikos valstybės biudžeto lėšos, skirtos išmokoms finansuoti
144 834 000
1.2.1.2. Sveikatos draudimo lėšos
968 200 995
1.2.1.3. Pensijų kaupimo dalyvių mokamos papildomos kaupiamosios pensijų įmokos
68 493 333
1.2.1.4. Iš Lietuvos Respublikos valstybės biudžeto lėšų už pensijų kaupimo dalyvį mokamos papildomos kaupiamosios pensijų įmokos
69 475 000
1.2.1.5. Kitos pinigų įplaukos
0
1.2.2. Pinigų išlaidos
-1 251 003 328
1.2.2.1. Lietuvos Respublikos valstybės biudžeto išmokos
-144 834 000
1.2.2.2. Lėšos, pervedamos į Privalomojo sveikatos draudimo fondą
-968 200 995
1.2.2.3. Pervedamos pensijų kaupimo dalyvių mokamos papildomos kaupiamosios pensijų įmokos
-68 493 333
1.2.2.4. Pervedamos iš Lietuvos Respublikos valstybės biudžeto lėšų už pensijų kaupimo dalyvį mokamos papildomos kaupiamosios įmokos
-69 475 000
1.2.2.5. Kitos pinigų išlaidos
0
2. Investicinė veikla
-7 417 811
2.1. Išlaidos nematerialiajam turtui įsigyti
-4 241 446
2.2. Įplaukos, gautos pardavus nematerialųjį turtą
0
2.3. Išlaidos ilgalaikiam materialiajam turtui įsigyti
-3 244 308
2.4. Įplaukos, gautos pardavus ilgalaikį materialųjį turtą
67 943
2.5. Išlaidos akcijoms, obligacijoms, kitiems vertybiniams popieriams įsigyti
0
2.6. Įplaukos, gautos pardavus akcijas, obligacijas, kitus vertybinius popierius
0
3. Finansinė veikla
134 087 631
3.1. Gautos trumpalaikės paskolos
0
3.2. Grąžintos trumpalaikės paskolos
-321 478 220
3.3. Gautos ilgalaikės paskolos
744 099 798
3.4. Grąžintos ilgalaikės paskolos
-288 533 947
3.5. Įsipareigojimų pagal lizingo (finansinės nuomos) sutartis padengimas
0
4. Grynųjų pinigų ir jų ekvivalentų pokytis
2 708 725
5. Grynųjų pinigų ir jų ekvivalentų cirkuliacija
5.1. Metų pradžioje
50 017 275
5.2. Pokytis
2 708 725
5.3. Metų pabaigoje
52 726 000
6. Kasos apyvartos lėšos
52 726 000
_____________________________

### xe7d53eee0b7
Tool says: a time limit has passed.
Details: terminas 2012-12-31 ankstesnis už priėmimo datą 2015-12-10 | limit: 2012-12-31, adopted: 2015-12-10
Adopted / register number of the citing law: Lietuvos Respublikos valstybinio socialinio draudimo fondo biudžeto 2016 metų rodiklių patvirtinimo įstatymas

---

## Lietuvos Respublikos įstatymo "Dėl užsieniečių teisinės padėties" įgyvendinimo įstatymas
Citing article, whole:
>>> 3 straipsnis. Užsieniečių, apsigyvenusių Lietuvos Respublikoje iki 1993 m. liepos 1 d. ir šiuo metu negyvenančių Lietuvos Respublikos teritorijoje, teisinė padėtis
¶1 Užsieniečiai, kuriems pagal Lietuvos Respublikos įstatymo „Dėl užsieniečių teisinės padėties“ įgyvendinimo įstatymo (Žin., 1998, Nr. 115-3237) 3 straipsnį buvo išsaugota teisė gauti leidimą nuolat gyventi Lietuvos Respublikoje, tačiau šio Įstatymo įsigaliojimo dieną Lietuvos Respublikos teritorijoje negyvena arba jų gyvenamoji vieta nežinoma, yra laikomi netekusiais šios teisės

### xf58fc1271af
Tool says: a time limit has passed.
Details: terminas 1993-07-01 ankstesnis už priėmimo datą 2004-04-29 | limit: 1993-07-01, adopted: 2004-04-29
Adopted / register number of the citing law: Lietuvos Respublikos įstatymo "Dėl užsieniečių teisinės padėties" įgyvendinimo įstatymas

---

## Lietuvos Respublikos fitosanitarijos įstatymas
Citing article, whole:
3 straipsnis. Augalų, augalinių produktų ir kitų objektų fitosanitarinė priežiūra
>>> ¶1 Nacionalinė augalų apsaugos organizacija Lietuvos Respublikoje yra Valstybinė augalininkystės tarnyba prie Žemės ūkio ministerijos (toliau – Tarnyba), kuri, vadovaudamasi Reglamentu (ES) 2016/2031, Reglamentu (ES) 2017/625, šiuo įstatymu, Lietuvos Respublikos viešojo administravimo įstatymu ir 2019 m. spalio 10 d. Komisijos deleguotuoju reglamentu (ES) 2019/2124, kuriuo Europos Parlamento ir Tarybos reglamentas (ES) 2017/625 papildomas taisyklėmis, kuriomis reglamentuojama tranzitu vežamų, perkraunamų ir toliau per Sąjungą vežamų gyvūnų ir prekių siuntų oficialioji kontrolė, iš dalies keičiami Komisijos reglamentai (EB) Nr. 798/2008, (EB) Nr. 1251/2008, (EB) Nr. 119/2009, (ES) Nr. 206/2010, (ES) Nr. 605/2010, (ES) Nr. 142/2011, (ES) Nr. 28/2012, Komisijos įgyvendinimo reglamentas (ES) 2016/759 ir Komisijos sprendimas 2007/777/EB, bei kitais Europos Sąjungos ir nacionaliniais augalų sveikatą reglamentuojančiais teisės aktais, įgyvendina fitosanitarinę priežiūrą ir kitą oficialią veiklą siekdama užtikrinti, kad būtų laikomasi augalų sveikatos reikalavimų bei taikomos apsaugos priemonės nuo kenkėjų fitosanitarijos srityje:
1) vykdo profesionalių veiklos vykdytojų ir kitų asmenų veiklos, susijusios su augalų, augalinių produktų ir kitų objektų sodinimu, sėja, selekcija, gamyba (įskaitant auginimą, dauginimą ir priežiūrą), įvežimu, vežimu Europos Sąjungos teritorijoje, išvežimu iš jos, rinkimu (įskaitant supirkimą), sandėliavimu, pakavimu, išsiuntimu, tiekimu rinkai (įskaitant tiekimą pagal nuotolinės prekybos sutartis) ir perdirbimu, priežiūrą;
2) kontroliuoja profesionalių veiklos vykdytojų ir kitų asmenų įvežamus, vežamus, išvežamus augalus, augalinius produktus ir kitus objektus;
3) organizuoja kenkėjų fitosanitarinę stebėseną;
4) teikia žemės ūkio ministrui siūlymus dėl oficialiosios laboratorijos paskyrimo, jeigu ji yra ne Tarnybos struktūroje;
5) nustato ir patvirtina kenkėjus ir jų buvimą augaluose bei ant augalų, augalinių produktų ir kitų objektų;
6) nustato kenkėjais užkrėstas teritorijas ir prižiūri ar organizuoja apsaugos priemonių nuo šių kenkėjų taikymą iki priimtino lygio;
7) registruoja profesionalius veiklos vykdytojus, sustabdo jų registracijos galiojimą, panaikina registracijos galiojimo sustabdymą Lietuvos Respublikos fitosanitarinio registro informacinėje sistemoje ir juos išregistruoja iš Fitosanitarinio registro informacinės sistemos;
8) žemės ūkio ministro nustatyta tvarka kontroliuoja paskirtus ir naujai steigiamus fitosanitarijos postus ir (arba) kontrolės punktus ir inicijuoja naujo fitosanitarijos posto ir (arba) kontrolės punkto skyrimą, skyrimo sustabdymą, skyrimo sustabdymo panaikinimą ir skyrimo panaikinimą;
9) teikia tvirtinti žemės ūkio ministrui nenumatytų atvejų planus dėl prioritetinių kenkėjų (toliau – nenumatytų atvejų planas);
10) Tarnybos vadovo nustatyta tvarka atlieka kenkėjų fitosanitarinės rizikos vertinimą pagal šio įstatymo reikalavimus, Jungtinių Tautų Maisto ir žemės ūkio organizacijos, Europos ir Viduržemio jūros augalų apsaugos organizacijos standartus bei metodikas. Prireikus gali organizuoti kenkėjų fitosanitarinės rizikos vertinimo atlikimą įtraukdama į šią veiklą ir kitas Lietuvos Respublikos ir (arba) Europos Sąjungos kompetentingas institucijas ir (arba) mokslo ir studijų institucijas bei švietimo įstaigas;
11) išduoda:
¶2 a) leidimus ženklinti medinę pakavimo medžiagą ir (arba) jai gaminti skirtą medieną;
¶3 b) leidimus prekių saugojimo vietose, įskaitant muitinės sandėlius, išskyrus III tipo atviruosius muitinės sandėlius, įskaitant taip pat ir prekių laikinojo saugojimo sandėlius, laisvąsias zonas, sandėliuoti augalus, augalinius produktus ir kitus objektus;
¶4 c) leidimus dėl kontrolės punkto pripažinimo tinkamu atlikti įvežamų augalų, augalinių produktų ir kitų objektų fitosanitarinį patikrinimą;
¶5 d) fitosanitarinius eksporto sertifikatus, fitosanitarinius reeksporto sertifikatus ir išankstinius eksporto sertifikatus;
¶6 e) augalų pasus ir leidimus išduoti augalų pasus;
¶7 f) leidimus karantino punktų ar izoliavimo infrastruktūros objektų veiklai vykdyti;
¶8 g) leidimus įvežti į Lietuvos Respublikos teritoriją, joje vežti draudžiamus kenkėjus, augalus, augalinius produktus ir kitus objektus;
12) paskiria tolesnio vežimo punktus;
13) inicijuoja Lietuvos Respublikos teritorijos ar dalies Lietuvos Respublikos teritorijos pripažinimą saugoma zona dėl vieno ar kelių saugomų zonų karantininių kenkėjų žemės ūkio ministro nustatyta tvarka;
14) organizuoja mokymus profesionaliems veiklos vykdytojams Europos Sąjungos teisės aktų nustatytų augalų sveikatos reikalavimų taikymo klausimais ir tikrina jų įgytas žinias;
15) teikia Europos Komisijai informaciją, susijusią su fitosanitarinės priežiūros, kitos oficialios veiklos ir fitosanitarinės stebėsenos rezultatais;
16) Lietuvos Respublikos administracinių nusižengimų kodekso nustatyta tvarka pradeda administracinių nusižengimų teiseną, atlieka administracinių nusižengimų tyrimą, surašo administracinių nusižengimų protokolus ir nagrinėja administracinių nusižengimų bylas, skiria administracines nuobaudas ir taiko kitas poveikio priemones profesionaliems veiklos vykdytojams ir kitiems asmenims už šio įstatymo ir kitų augalų sveikatą reglamentuojančių teisės aktų pažeidimus;
17) atlieka kitas šio ir kitų įstatymų bei kitų teisės aktų nustatytas funkcijas, susijusias su augalų sveikata.

### dd0f056a3b42
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Valstybinės augalininkystės tarnyba prie Žemės ūkio ministerijos“, kuri paskutinį teisės aktą registre priėmė 2013-12-02
Register: „Valstybinės augalininkystės tarnyba prie Žemės ūkio ministerijos“ adopted 232 acts, the first 2010-07-02, the last 2013-12-02.
Adopted / register number of the citing law: Lietuvos Respublikos fitosanitarijos įstatymas

---

## Dėl amnestijos
Citing article, whole:
1 straipsnis.
>>> ¶1 Atleisti nuo neatliktosios bausmės dalies asmenis, nuteistus iki 1990 m. kovo 10 d. imtinai, išskyrus nuteistus už šiuos nusikaltimus:
¶2 banditizmą (Baudžiamojo kodekso 75 straipsnis); masines riaušes (Baudžiamojo kodekso 78 straipsnis); susisiekimo kelių ir transporto priemonių sugadinimą (Baudžiamojo kodekso 85 straipsnis); tyčinį nužudymą (Baudžiamojo kodekso 104 straipsnis); tyčinį nužudymą sunkinančiomis aplinkybėmis (Baudžiamojo kodekso 105 straipsnis); tyčinį sunkų kūno sužalojimą (Baudžiamojo kodekso 111 straipsnio 2 dalis); išžaginimą (Baudžiamojo kodekso 118 straipsnio 3 ir 4 dalys); įkaitų paėmimą (Baudžiamojo kodekso 131^1 straipsnis); kėsinimąsi į policininko ar policijos rėmėjo gyvybę (Baudžiamojo kodekso 203^1 straipsnis); chuliganizmą (Baudžiamojo kodekso 225 straipsnio 3 dalis); neteisėtą narkotinių priemonių gaminimą, įsigijimą, laikymą, gabenimą, siuntimą arba realizavimą (Baudžiamojo kodekso 232^1 straipsnio 3 ir 4 dalys); narkotinių priemonių grobimą (Baudžiamojo kodekso 232^2 straipsnio 2 ir 3 dalys); neteisėtą šaunamojo ginklo, šaudmenų ir sprogstamųjų medžiagų nešiojimą, laikymą, įsigijimą, gaminimą ir realizavimą (Baudžiamojo kodekso 234 straipsnio 2 dalis); šaunamojo ginklo, šaudmenų ar sprogstamųjų medžiagų grobimą, plėšimą (Baudžiamojo kodekso 234^1 straipsnis); orlaivio nuvarymą (Baudžiamojo kodekso 249^2 straipsnis); plėšimą (Baudžiamojo kodekso 272 straipsnis); turto prievartavimą (Baudžiamojo kodekso 273 straipsnis); laisvės atėmimo įstaigų darbo dezorganizavimą (Baudžiamojo kodekso 303 straipsnis).

### x872aec042c2
Tool says: a time limit has passed.
Details: terminas 1990-03-10 ankstesnis už priėmimo datą 1995-12-21 | limit: 1990-03-10, adopted: 1995-12-21
Adopted / register number of the citing law: Dėl amnestijos

---

## LIETUVOS RESPUBLIKOS NOTARIATO ĮSTATYMO NR. I-2882 3, 4, 6, 6^2, 8, 10^1, 10^3, 10^4, 19, 20, 22, 22^1, 24, 27^1, 28, 34, 46, 60, 62 STRAIPSNIŲ PAKEITIMO, ĮSTAT
Citing article, whole:
20 straipsnis. 46 straipsnio pakeitimas
¶1 Pakeisti 46 straipsnį ir jį išdėstyti taip:
¶2 „46 straipsnis. Sandorių tvirtinimas ir registravimas
¶3 Nekilnojamųjų ar kilnojamųjų daiktų, kuriems įstatymų nustatyta privaloma teisinė registracija, perleidimo kito asmens nuosavybėn, nuomos ar perdavimo naudotis kitu būdu, įkeitimo arba kitų daiktinių teisių ar jų suvaržymo sandorius notaras tvirtina tik nustatęs, kad daiktas nuosavybės teise priklauso teisių perleidėjui.
¶4 Notaras tvirtina sandorį, susijusį su sutuoktinių bendrąja jungtine nuosavybe, jei Civilinio kodekso nustatytais atvejais sandorį sudaro abu sutuoktiniai arba vienas iš sutuoktinių turi kito sutuoktinio įgaliojimą sudaryti tokį sandorį, arba yra kito sutuoktinio rašytinis sutikimas, arba yra teismo leidimas.
>>> ¶5 Sandorį dėl nekilnojamojo daikto, kuris yra vieno sutuoktinio asmeninė nuosavybė ir priskirtas šeimos turtui, perleidimo, įkeitimo ar kitokio teisių į jį suvaržymo notaras tvirtina tik tada, kai yra kito sutuoktinio rašytinis sutikimas. Jeigu šeimoje yra nepilnamečių vaikų, sandorį dėl nekilnojamojo daikto, kuris yra šeimos turtas, notaras tvirtina tada, kai sutuoktiniai pateikia reikiamą informaciją ir ją pagrindžiančius dokumentus (dokumentus, patvirtinančius šeimos turtinę padėtį (pajamas, santaupas, kitą turtą, prievoles), duomenis apie perleidžiamą šeimos turtą, būsimo sandorio įvykdymo galimybes ir vaiko teisių apsaugos galimybes tuo atveju, jei sandoris nebus įvykdytas, ir kitus reikalingus duomenis), kad dėl tokio sandorio nepilnametis vaikas nebus paliktas be gyvenamojo būsto ir nebus pažeista jo teisė į gyvenimo sąlygas, būtinas jo fiziniam, protiniam, dvasiniam ir doroviniam vystymuisi užtikrinti. Prieš tvirtindamas sandorį dėl nekilnojamojo daikto, kuris yra šeimos turtas, kai šeimoje yra nepilnamečių vaikų, notaras Socialinės paramos šeimai informacinėje sistemoje patikrina duomenis apie nustatytus vaiko teisių pažeidimus, tėvų valdžios ribojimą bei apie tai, ar šeima iki 2018 m. birželio 30 d. buvo įtraukta į socialinės rizikos šeimų apskaitą, taip pat vaiko situacijos vertinimo rezultatus ir (ar) nepilnamečiam vaikui nustatytą globą (rūpybą). Jeigu yra nustatytas bent vienas iš šioje dalyje nurodytų atvejų, notaras kreipiasi į valstybinę vaiko teisių apsaugos instituciją ir prašo pateikti informaciją, su kokiais galimais vaiko teisių pažeidimais yra susijęs tas atvejis. Valstybinė vaiko teisių apsaugos institucija šioje dalyje nurodytą informaciją notarui pateikia ne vėliau kaip per penkias darbo dienas nuo jo kreipimosi gavimo dienos. Gavęs informaciją iš valstybinės vaiko teisių apsaugos institucijos, notaras įvertina, ar sudarius šį sandorį bus užtikrinta tinkama nepilnamečio vaiko teisių ir interesų apsauga.
>>> ¶6 Sandorius, susijusius su nepilnamečio vaiko turtu, Civilinio kodekso nustatytais atvejais notaras tvirtina tik tada, kai tėvai pateikia reikiamą informaciją ir ją pagrindžiančius dokumentus (dokumentus, patvirtinančius vaiko turtinę padėtį (pajamas, santaupas, kitą turtą, prievoles), duomenis apie vaiko turtą, dėl kurio sudaromas sandoris, būsimo sandorio įvykdymo galimybes ir vaiko teisių apsaugos galimybes tuo atveju, jei sandoris nebus įvykdytas, ir kitus reikalingus duomenis), kad toks sandoris atitinka nepilnamečio vaiko interesus. Prieš tvirtindamas Civilinio kodekso 3.188 straipsnio 1 dalyje nurodytą sandorį, notaras Socialinės paramos šeimai informacinėje sistemoje patikrina duomenis apie nustatytus vaiko teisių pažeidimus, tėvų valdžios ribojimą bei apie tai, ar šeima iki 2018 m. birželio 30 d. buvo įtraukta į socialinės rizikos šeimų apskaitą, taip pat vaiko situacijos vertinimo rezultatus ir (ar) nepilnamečiam vaikui nustatytą globą (rūpybą). Jeigu yra nustatytas bent vienas iš šioje dalyje nurodytų atvejų, notaras kreipiasi į valstybinę vaiko teisių apsaugos instituciją ir prašo pateikti informaciją, su kokiais galimais vaiko teisių pažeidimais yra susijęs tas atvejis. Valstybinė vaiko teisių apsaugos institucija šioje dalyje nurodytą informaciją notarui pateikia ne vėliau kaip per penkias darbo dienas nuo jo kreipimosi gavimo dienos. Gavęs informaciją iš valstybinės vaiko teisių apsaugos institucijos, notaras įvertina, ar sudarius šį sandorį bus užtikrinta tinkama nepilnamečio vaiko teisių ir interesų apsauga.
¶7 Notaras, nustatęs, kad sudarius šio straipsnio trečiojoje ir ketvirtojoje dalyse nurodytus sandorius nebus užtikrinta tinkama nepilnamečio vaiko teisių ir interesų apsauga, atsisako atlikti notarinį veiksmą šio įstatymo 40 straipsnyje nustatyta tvarka. Notaro atsisakymas atlikti notarinį veiksmą registruojamas Notarų rūmų informacinių technologijų platformoje. Asmuo turi teisę notaro atsisakymą atlikti notarinį veiksmą apskųsti teismui Civilinio proceso kodekso 511 straipsnyje nustatyta tvarka. Notaro atsisakymas atlikti notarinį veiksmą neatima iš asmens teisės, pasikeitus aplinkybėms, pakartotinai kreiptis į notarinį veiksmą atsisakiusį atlikti notarą dėl to paties notarinio veiksmo atlikimo.
¶8 Notaras, atsisakęs tvirtinti šio straipsnio trečiojoje ir ketvirtojoje dalyse nurodytus sandorius, Civilinio kodekso 3.185 straipsnio 3 dalyje ar 3.250 straipsnio 1 dalyje nurodytais atvejais ne vėliau kaip per penkias darbo dienas nuo atsisakymo atlikti notarinį veiksmą informuoja apie tai valstybinę vaiko teisių apsaugos instituciją.
¶9 Nuosavybės teisės į nekilnojamąjį daiktą perleidimo sutartyse, išskyrus atvejus, kai šios sutartys tvirtinamos šio įstatymo 28^1 ar 28^2 straipsnyje nustatyta tvarka, notaras nurodo sutarties sudarymo laiką (valandas ir minutes). Nuosavybės teisės į nekilnojamąjį daiktą perleidimo sutartyse taip pat nurodoma, kad nuosavybės teisė į nekilnojamąjį daiktą įgijėjui pereina nuo daikto perdavimo momento, o sutarties šalys prieš trečiuosius asmenis nuosavybės teisės į nekilnojamąjį daiktą perleidimo sutartį gali panaudoti tik tuo atveju, jei nuosavybės teisės perėjimo faktas daikto perdavimo–priėmimo akto ar kito dokumento pagrindu įstatymų nustatyta tvarka įregistruotas viešame registre. Duomenis apie patvirtintą sutartį notaras perduoda viešo registro tvarkytojui per 24 valandas nuo sutarties patvirtinimo momento teisės aktų nustatyta tvarka.
¶10 Tvirtindamas hipotekos (įkeitimo) sandorius, išskyrus atvejus, kai šie sandoriai tvirtinami šio įstatymo 28^1 ar 28^2 straipsnyje nustatyta tvarka, notaras nurodo sandorio sudarymo laiką (valandą ir minutes). Patvirtinęs hipotekos (įkeitimo) sandorį, hipotekos (įkeitimo) pabaigą, nustatęs priverstinę hipoteką (įkeitimą), notaras duomenis apie hipoteką (įkeitimą) perduoda priklausomai nuo įkeisto objekto – Nekilnojamojo turto registrui arba Sutarčių ir teisių suvaržymų registrui įregistruoti šio registro nuostatų nustatyta tvarka.“

### xbcbc22c0ed0
Tool says: a time limit has passed.
Details: terminas 2018-06-30 ankstesnis už priėmimo datą 2022-12-20 | limit: 2018-06-30, adopted: 2022-12-20
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS NOTARIATO ĮSTATYMO NR. I-2882 3, 4, 6, 6^2, 8, 10^1, 10^3, 10^4, 19, 20, 22, 22^1, 24, 27^1, 28, 34, 46, 60, 62 STRAIPSNIŲ PAKEITIMO, ĮSTATYMO PAPILDYMO 28^2 STRAIPSNIU IR VII SKY

### x6810e22e655
Tool says: a time limit has passed.
Details: terminas 2018-06-30 ankstesnis už priėmimo datą 2022-12-20 | limit: 2018-06-30, adopted: 2022-12-20
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS NOTARIATO ĮSTATYMO NR. I-2882 3, 4, 6, 6^2, 8, 10^1, 10^3, 10^4, 19, 20, 22, 22^1, 24, 27^1, 28, 34, 46, 60, 62 STRAIPSNIŲ PAKEITIMO, ĮSTATYMO PAPILDYMO 28^2 STRAIPSNIU IR VII SKY

---

## LIETUVOS RESPUBLIKOS KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO NR. VIII-723 2, 23, 28, 29, 38, 54, 61, 63^1 ir 65^1 STRAIPSNIŲ PAKEITIMO Į
Citing article, whole:
9 straipsnis. 65^1 straipsnio pakeitimas
¶1 Pakeisti 65^1 straipsnio 4 dalies nuostatą iki dvitaškio ir ją išdėstyti taip:
>>> ¶2 „4. Tikrosios karo tarnybos, atsargos ir dimisijos kariams, turintiems sveikatos sutrikimų, dėl kurių jie įgijo teisę į šio įstatymo 67 straipsnio 6–11 dalyse nustatytas garantijas šio įstatymo 67 straipsnyje nustatytomis sąlygomis, taip pat asmenims, atitinkantiems visas šias sąlygas: turintiems sveikatos sutrikimų, kurie atsirado dėl dalyvavimo ginant Lietuvos Respublikos laisvę SSRS karinės agresijos laikotarpiu, 1991 m. sausio 11 d. – rugpjūčio 21 d., tarnaujant krašto apsaugos sistemoje, kai dėl šių sveikatos sutrikimų jiems nustatytas dalyvumo (iki 2023 m. gruodžio 31 d. – darbingumo) lygis, bei pripažintiems nukentėjusiaisiais kovojant už Lietuvos Respublikos laisvę, iš Krašto apsaugos ministerijai skirtų asignavimų kompensuojamos:“.

### x1b7166749fe
Tool says: a time limit has passed.
Details: terminas 2023-12-31 ankstesnis už priėmimo datą 2024-12-19 | limit: 2023-12-31, adopted: 2024-12-19
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO NR. VIII-723 2, 23, 28, 29, 38, 54, 61, 63^1 ir 65^1 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

---

## Lietuvos Respublikos prekybinės laivybos įstatymas
Citing article, whole:
52 straipsnis. Ginčų, kylančių dėl dispašos sudarymo, nagrinėjimas
1. Klaidas dispašoje, nustatytas jau sudarius dispašą, ištaiso dispašeris savo ar suinteresuotų asmenų iniciatyva. Nustatytų klaidų ištaisymas įforminamas dispašerio surašomame dispašos priede, kuris sudaromas ta pačia tvarka kaip ir dispaša.
2. Suinteresuoti asmenys gali ginčyti dispašą teismine tvarka per 6 mėnesius nuo dispašos gavimo dienos. Šiuo atveju dispašeriui siunčiamas ieškininio pareiškimo nuorašas.
3. Dispašeris privalo dalyvauti nagrinėjant ginčą dėl dispašos ir duoti paaiškinimus, jeigu to prašo teismas, nagrinėjantis ginčą.
>>> 4. Jeigu dispaša neginčijama arba ginčijamą dispašą teismas palieka galioti, pagal ją gali būti išieškoma remiantis notarų vykdomuoju įrašu. Notarų biurui turi būti pateikta dispaša ir dispašerio pažyma, kad dispaša teismo nepanaikinta ir nepakeista.
DEVINTASIS SKIRSNIS
GELBĖJIMAS JŪROJE, LAIVŲ SUSIDŪRIMAS, NUOSTOLIŲ, ATSIRADUSIŲ SIEKIANT IŠVENGTI POVANDENINIO KABELIO AR VAMZDYNO PAŽEIDIMO, ATLYGINIMAS

### 4c7362061070
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Notarų biurai“, kuri paskutinį teisės aktą registre priėmė 2013-09-27
Register: „Notarų biurai“ adopted 184 acts, the first 2008-06-11, the last 2013-09-27.
Adopted / register number of the citing law: Lietuvos Respublikos prekybinės laivybos įstatymas

---

## Lietuvos Respublikos elektroninių pinigų ir elektroninių pinigų įstaigų įstatymas
Citing article, whole:
12 straipsnis. Elektroninių pinigų įstaigos veikla
1. Be elektroninių pinigų leidimo ir mokėjimo paslaugų teikimo, kaip nurodyta šio įstatymo 13 straipsnio 1 dalyje ar 14 straipsnio 1 dalyje, elektroninių pinigų įstaiga turi teisę:
1) teikti su mokėjimo paslaugomis, nurodytomis Mokėjimų įstatymo 5 straipsnio 4 ar 5 punkte, susijusią paskolą, laikydamasi šio straipsnio 4 dalyje nurodytų sąlygų;
2) teikti glaudžiai su elektroninių pinigų leidimu ir (arba) mokėjimo paslaugų teikimu susijusias papildomas paslaugas, tokias kaip valiutos keitimas, lėšų saugojimo veikla, duomenų kaupimas ir tvarkymas;
3) valdyti mokėjimo sistemas, laikydamasi Mokėjimų įstatymo 9 straipsnyje nustatytų reikalavimų;
>>> 4) vykdyti kitą veiklą, kuri nėra elektroninių pinigų leidimo veikla, išskyrus šio įstatymo [[13 straipsnio 8 dalyje]] ir 14 straipsnio 10 dalyje nustatytus atvejus;
5) keisti valiutą (grynaisiais pinigais);
6) leisti elektroninių pinigų žetonus, kaip jie apibrėžti Reglamento (ES) 2023/1114 3 straipsnio 1 dalies 7 punkte, Reglamento (ES) 2023/1114 IV antraštinėje dalyje nustatyta apimtimi ir tvarka;
7) teikti kriptoturto paslaugas, kaip jos apibrėžtos Reglamento (ES) 2023/1114 3 straipsnio 1 dalies 16 punkte, Reglamento (ES) 2023/1114 60 straipsnyje nustatyta apimtimi ir tvarka.
2. Elektroninių pinigų įstaigos iš elektroninių pinigų turėtojų gautos lėšos nedelsiant, kai tik tai techniškai įmanoma, turi būti iškeičiamos į elektroninius pinigus. Šios lėšos ir lėšos, gautos iš mokėjimo paslaugų vartotojų mokėjimo paslaugoms teikti, nelaikomos indėliu ar kitomis grąžintinomis lėšomis.
3. Elektroninių pinigų įstaiga, teikdama mokėjimo paslaugas, nesusijusias su elektroninių pinigų leidimu, šioms paslaugoms teikti gali turėti tik mokėjimo sąskaitas.
4. Elektroninių pinigų įstaiga gali suteikti su mokėjimo paslaugomis, nurodytomis Mokėjimų įstatymo 5 straipsnio 4 ar 5 punkte, susijusią paskolą, tik jeigu laikomasi šių sąlygų:
1) lėšos skolinamos tik kaip papildoma priemonė mokėjimo operacijai įvykdyti;
2) mokėjimo operacijai įvykdyti paskolintos lėšos, teikiant mokėjimo paslaugas pagal šio įstatymo 18 straipsnį, turi būti grąžintos per ne ilgesnį kaip 12 mėnesių laikotarpį;
3) elektroninių pinigų įstaiga negali skolinti už elektroninius pinigus ar mokėjimo operacijai įvykdyti gautų ir laikomų lėšų;
4) elektroninių pinigų įstaigos nuosavas kapitalas bet kuriuo metu atitinka šio įstatymo 24 straipsnyje nustatytus reikalavimus ir priežiūros institucijos teisės aktų nustatyta tvarka yra pakankamas.
5. Elektroninių pinigų įstaiga negali priimti indėlių ar kitų grąžintinų lėšų iš neprofesionalių rinkos dalyvių.
6. Elektroninių pinigų įstaiga gali platinti ir išpirkti, bet negali leisti elektroninių pinigų per elektroninių pinigų įstaigos vardu veikiantį tarpininką arba kitą fizinį ar juridinį asmenį.
7. Lietuvos Respublikos teismas, kitos įstatymų nustatytos institucijos ar pareigūnai, prieš priimdami sprendimus, kuriais apribojama elektroninių pinigų įstaigos galimybė disponuoti jos sąskaitose esančiomis lėšomis ar kuriais kitaip apribojama elektroninių pinigų įstaigos teisė leisti elektroninius pinigus ar teikti mokėjimo paslaugas, privalo gauti priežiūros institucijos išvadą dėl šių sprendimų įtakos elektroninių pinigų įstaigos ir visos elektroninių pinigų įstaigų sistemos stabilumui ir patikimumui, kurią priežiūros institucija pateikia per 5 darbo dienas nuo prašymo pateikti išvadą gavimo dienos.

### f95b6dca9b4e
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 12 str. 1 d. 4 p. siunčia į 13 str. 8 d., o 13 str. 8 d. ( elektroninių pinigų ir elektroninių pinigų įstaig) siunčia atgal į 12 str. 1 d. 4 p.
Reference: „13 straipsnio 8 dalyje“ at 12 str. 1 d. 4 p.
The other provision (13 str. 8 d.): Kai prašymą pateikęs juridinis asmuo ketina leisti elektroninius pinigus ir tuo pačiu metu ketina vykdyti ar vykdo kitą šio įstatymo 12 straipsnio 1 dalies 4 punkte nurodytą veiklą, priežiūros institucija turi teisę atsisakyti išduoti elektroninių pinigų įstaigos licenciją, iki bus įsteigtas atskiras juridinis asmuo elektroninių pinigų leidimo veiklai vykdyti, jeigu prašymą pateikusio juridinio asmens ketinama vykdyti ar vykdoma kita negu elektroninių pinigų leidimo veikla turi ar gali turėti ne
Adopted / register number of the citing law: Lietuvos Respublikos elektroninių pinigų ir elektroninių pinigų įstaigų įstatymas
