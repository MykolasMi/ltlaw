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

## Lietuvos Respublikos Seimo statutas
Citing article, whole:
186^2 straipsnis. Seimo nutarimų dėl mobilizacijos skelbimo, nepaprastosios padėties, karo padėties įvedimo ar ginkluotųjų pajėgų panaudojimo projektų rengimas, svarstymas ir priėmimas
1. Seimo nutarimų projektus dėl mobilizacijos ar demobilizacijos skelbimo, nepaprastosios padėties, karo padėties įvedimo ar atšaukimo, ginkluotųjų pajėgų panaudojimo rengia ir Seimui teikia Vyriausybė arba Seimo Pirmininkas ar jo pareigas laikinai einantis Seimo Pirmininko pavaduotojas.
2. Šio straipsnio 1 dalyje nurodyti Seimo nutarimų projektai į Seimo posėdžių darbotvarkę Seimo valdybos arba Seimo Pirmininko siūlymu įtraukiami prioriteto tvarka ir svarstomi ir priimami ypatingos skubos tvarka.
3. Pagrindinis šio straipsnio 1 dalyje nurodytus Seimo nutarimų projektus svarstantis komitetas yra Teisės ir teisėtvarkos komitetas, papildomas – Nacionalinio saugumo ir gynybos komitetas.
4. Nacionalinio saugumo ir gynybos komitetas išvadas dėl šio straipsnio 1 dalyje nurodytų Seimo nutarimų projektų privalo pateikti likus ne mažiau kaip vienai valandai iki jų svarstymo Teisės ir teisėtvarkos komitete. Teisės ir teisėtvarkos komitetas šio straipsnio 1 dalyje nurodytus Seimo nutarimų projektus turi apsvarstyti ne vėliau kaip per 4 valandas nuo jų pateikimo Seimo posėdyje.
>>> 5. Komitetuose ir Seimo posėdyje svarstomi tik tie pasiūlymai dėl šio straipsnio 1 dalyje nurodytų Seimo nutarimų projektų, kurie Seimo posėdžių sekretoriate įregistruoti ne vėliau kaip per vieną valandą po šių projektų pateikimo Seimo posėdyje.
6. Šio straipsnio 2, 3, 4 ir 5 dalių nuostatos taikomos ir Seimo nutarimams, kuriais pagal Konstitucijos 142 straipsnio antrąją dalį ir 144 straipsnio antrąją dalį patvirtinami ar panaikinami Respublikos Prezidento sprendimai.

### 372d2c12e7c4
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos Seimo posėdžių sekretoriatas“, kuri paskutinį teisės aktą registre priėmė 2012-06-15
Register: „Lietuvos Respublikos Seimo posėdžių sekretoriatas“ adopted 131 acts, the first 2008-05-28, the last 2012-06-15.
Adopted / register number of the citing law: Lietuvos Respublikos Seimo statutas

---

## Lietuvos Respublikos vienišo asmens išmokos įstatymas
Citing article, whole:
8 straipsnis. Įstatymo įsigaliojimas, įgyvendinimas ir taikymas
1. Šis įstatymas, išskyrus šio straipsnio 2, 3 ir 4 dalis, įsigalioja 2021 m. liepos 1 d.
2. Fondo valdybos direktorius iki 2021 m. birželio 30 d. priima šio įstatymo įgyvendinamuosius teisės aktus.
3. 2022 m. sausio 1 d. įsigalioja tokia šio įstatymo 1 straipsnio 2 dalies redakcija:
>>> „2. Šis įstatymas taikomas pilnamečiams asmenims ir emancipuotiems nepilnamečiams asmenims, kuriems yra nustatytas 55 procentų ir mažesnis darbingumo lygis (iki 2005 m. liepos 1 d. pripažinti I, II ar III grupės invalidais), neįgalumo lygis arba kurie yra sukakę Lietuvos Respublikos socialinio draudimo pensijų įstatyme nustatytą socialinio draudimo senatvės pensijos amžių (toliau – senatvės pensijos amžius).“.
4. 2022 m. sausio 1 d. įsigalioja tokia šio įstatymo 3 straipsnio redakcija:
„3 straipsnis. Vienišo asmens išmokos dydis
Vienišo asmens išmokos dydis – 32 eurai.“
5. Įsigaliojus šiam įstatymui, Valstybinio socialinio draudimo fondo administravimo įstaigos:
1) nuo 2021 m. liepos 1 d. iki 2021 m. spalio 31 d. Valstybinio socialinio draudimo fondo administravimo įstaigose gautus asmenų prašymus skirti vienišo asmens išmoką išnagrinėja ir sprendimus dėl šios išmokos skyrimo priima ne vėliau kaip iki 2021 m. lapkričio 30 d., vienišo asmens išmoką paskirdamos nuo asmens teisės į vienišo asmens išmoką atsiradimo dienos. Paskirtoji vienišo asmens išmoka išmokama šia tvarka:
a) už 2021 m. liepos, rugpjūčio, rugsėjo ir spalio mėnesius – 2021 m. lapkričio mėnesį;
b) už 2021 m. lapkričio mėnesį – 2021 m. gruodžio mėnesį;
c) už 2021 m. gruodžio mėnesį – 2022 m. sausio mėnesį;
2) nuo 2021 m. lapkričio 1 d. Valstybinio socialinio draudimo fondo administravimo įstaigose gautus asmenų prašymus skirti vienišo asmens išmoką nagrinėja ir sprendimus dėl šios išmokos skyrimo priima šio įstatymo 5 straipsnio 10 dalyje nustatytais terminais.

### xe2c779bd8ec
Tool says: a time limit has passed.
Details: terminas 2005-07-01 ankstesnis už priėmimo datą 2021-05-27 | limit: 2005-07-01, adopted: 2021-05-27
Adopted / register number of the citing law: Lietuvos Respublikos vienišo asmens išmokos įstatymas

---

## LIETUVOS RESPUBLIKOS PAREIGŪNŲ IR KARIŲ VALSTYBINIŲ PENSIJŲ ĮSTATYMO NR. I-693 1, 3, 6, 7, 12 IR 16 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Citing article, whole:
3 straipsnis. 6 straipsnio pakeitimas
¶1 Pakeisti 6 straipsnio 1 dalį ir ją išdėstyti taip:
¶2 „1. Vidaus reikalų, vidaus tarnybos, valstybės saugumo, krašto apsaugos, prokuratūros, muitinės sistemų, Specialiųjų tyrimų tarnybos, Vadovybės apsaugos tarnybos, Kalėjimų departamento, jam pavaldžių įstaigų bei valstybės įmonių pareigūnams ir kariams į tarnybos laiką pensijai skirti įskaitomas:
>>> 1) tarnybos vidaus reikalų, vidaus tarnybos, krašto apsaugos, valstybės saugumo, prokuratūros sistemose, Specialiųjų tyrimų tarnyboje, Kalėjimų departamente, jam pavaldžiose įstaigose bei valstybės įmonėse, muitinės sistemoje, Vadovybės apsaugos tarnyboje laikas nuo paskyrimo į pareigūno ar kario pareigas dienos. Tarnybos laikas pensijai skirti muitinės sistemoje (išskyrus tarnybos laiką muitinės mobiliosiose grupėse ar muitinės postuose arba atliekant kriminalinę žvalgybą ir (arba) ikiteisminį tyrimą) iki 2018 m. gruodžio 31 d. įskaitomas tik tuo atveju, jeigu 2019 m. sausio 1 d. vidaus tarnybos sistemos pareigūnas tarnavo muitinės sistemoje;
2) darbo įstaigose ir organizacijose laikas, jeigu pareigūnai ar kariai dirbti jose buvo paskirti būdami įtraukti į Vidaus reikalų ministerijos, Krašto apsaugos ministerijos kadrų, Specialiųjų tyrimų tarnybos pareigūnų rezervą;
3) nuteisto pareigūno ar kario bausmės atlikimo laikas, jeigu šis pareigūnas ar karys vėliau reabilituotas;
4) tarnybos Antrajame operatyvinių tarnybų departamente prie Krašto apsaugos ministerijos laikas darbo sutarties ir Valstybės tarnybos įstatymo pagrindais, jeigu vėliau tos pareigos priskirtos statutinio tarnautojo pareigoms;
5) žvalgybos pareigūnų darbo kitose Lietuvos, užsienio valstybių ar tarptautinėse institucijose, įstaigose, įmonėse, organizacijose laikas, taip pat laikas, kai žvalgybos pareigūnai užsiėmė kita teisėta veikla ir vykdė atskiras žvalgybos institucijų tarnybines užduotis, jeigu žvalgybos pareigūnai šiuo laikotarpiu buvo įtraukti į Valstybės saugumo departamento ir Antrojo operatyvinių tarnybų departamento prie Krašto apsaugos ministerijos žvalgybos pareigūnų rezervą;
6) darbo tarptautinėse ir Europos Sąjungos institucijose ar užsienio valstybių institucijose laikas, jeigu pareigūnas į jas buvo laikinai perkeltas Lietuvos Respublikos asmenų delegavimo į tarptautines ir Europos Sąjungos institucijas ar užsienio valstybių institucijas įstatymo nustatyta tvarka.“

### x6a67bf13da4
Tool says: a time limit has passed.
Details: terminas 2018-12-31 ankstesnis už priėmimo datą 2020-05-07 | limit: 2018-12-31, adopted: 2020-05-07
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS PAREIGŪNŲ IR KARIŲ VALSTYBINIŲ PENSIJŲ ĮSTATYMO NR. I-693 1, 3, 6, 7, 12 IR 16 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

---

## Lietuvos Respublikos Seimo statutas
Citing article, whole:
177 straipsnis. Valstybės biudžeto projekto antrasis svarstymas Seime
>>> 1. Ne vėliau kaip per 15 dienų nuo valstybės biudžeto projekto pirmojo svarstymo skiriamas antrasis svarstymas. Vyriausybė ne vėliau kaip likus 48 valandoms iki Seimo posėdžio, kuriame rengiamas antrasis valstybės biudžeto projekto svarstymas, pradžios Seimo posėdžių sekretoriate užregistruoja pagal gautus pasiūlymus ir pastabas pataisytą valstybės biudžeto projektą.
2. Tais metais, kai įvyksta eiliniai Seimo rinkimai, valstybės biudžeto antrasis svarstymas išrinkto naujo Seimo posėdyje skiriamas ne vėliau kaip gruodžio 18 dieną.
3. Tais atvejais, kai įvyksta pirmalaikiai Seimo rinkimai ir išrinktas naujas Seimas susirenka pradėjus valstybės biudžeto projekto svarstymo Seime procedūrą, mutatis mutandis taikomos šio straipsnio 2 dalies nuostatos.
4. Seimo posėdyje Vyriausybės atstovas praneša, kurie komitetų, frakcijų ir paskirų Seimo narių pasiūlymai įrašyti į valstybės biudžeto projektą, kurie atmesti, motyvuoja atmetimo priežastis, atsako į Seimo narių klausimus.
5. Po diskusijos balsuojama dėl Lietuvos Respublikos tam tikrų metų biudžeto patvirtinimo įstatymo priėmimo paskyrimo viename iš artimiausių Seimo posėdžių.
6. Iki šio straipsnio 5 dalyje nurodyto posėdžio Vyriausybės atstovui nauji pasiūlymai ir pataisos pateikiami šio statuto 152 straipsnyje sustatyta tvarka.
7. Jeigu yra daug svarbių pastabų dėl valstybės biudžeto projekto, jis gali būti grąžintas Vyriausybei pataisyti. Tam skiriama ne daugiau kaip 10 dienų, po to grįžtama prie antrojo svarstymo procedūros.

### 14a37fd2e707
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos Seimo posėdžių sekretoriatas“, kuri paskutinį teisės aktą registre priėmė 2012-06-15
Register: „Lietuvos Respublikos Seimo posėdžių sekretoriatas“ adopted 131 acts, the first 2008-05-28, the last 2012-06-15.
Adopted / register number of the citing law: Lietuvos Respublikos Seimo statutas

---

## Lietuvos Respublikos sveikatos draudimo įstatymas
Citing article, whole:
13^1 straipsnis. Privalomojo sveikatos draudimo fondo ataskaitų rinkiniai
1. Privalomojo sveikatos draudimo fondo ataskaitų rinkinių sudėtį, šių rinkinių rengimo, pasirašymo, teikimo, skelbimo ir audito reikalavimus reglamentuoja Lietuvos Respublikos viešojo sektoriaus atskaitomybės įstatymas.
2. Privalomojo sveikatos draudimo fondo ataskaitų rinkinius rengia Valstybinė ligonių kasa.
>>> 3. Valstybinė ligonių kasa Privalomojo sveikatos draudimo fondo metinių ataskaitų rinkinį kartu su Privalomojo sveikatos draudimo tarybos išvada teikia Sveikatos apsaugos ministerijai.
Įstatymas papildytas straipsniu:

### 9f6455cdeb51
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Privalomojo sveikatos draudimo taryba“, kuri paskutinį teisės aktą registre priėmė 2002-04-23
Register: „Privalomojo sveikatos draudimo taryba“ adopted 36 acts, the first 1999-02-11, the last 2002-04-23.
Adopted / register number of the citing law: Lietuvos Respublikos sveikatos draudimo įstatymas

---

## Lietuvos Respublikos pridėtinės vertės mokesčio įstatymas
Citing article, long: the part in question whole, the rest shortened:
71 straipsnis. Prievolė skaičiuoti ir (arba) mokėti į biudžetą PVM ir privalomas registravimasis PVM mokėtoju
>>> 1. Prievolė registruotis PVM mokėtoju ir skaičiuoti PVM bei mokėti jį į biudžetą tenka apmokestinamiesiems asmenims, kurie šalies teritorijoje tiekia prekes arba teikia paslaugas, išskyrus atvejus, kai šalies teritorijoje tiekiamos tik tokios prekės ir (arba) teikiamos tik tokios paslaugos, už kurias prievolė apskaičiuoti ir sumokėti į biudžetą PVM pagal šio Įstatymo 95 straipsnio 2, 3 ir 4 dalių nuostatas tenka pirkėjui. Toks asmuo privalo registruotis PVM mokėtoju, neatsižvelgdamas į tai, ar jis buvo registruotas PVM mokėtoju šio Įstatymo [[71^1 straipsnio]] ar XII skyriaus penktajame, šeštajame ir septintajame skirsniuose nustatyta tvarka.
2. Neatsižvelgiant į šio straipsnio 1 dalį, Lietuvos Respublikos apmokestinamasis asmuo gali taikyti smulkiojo verslo schemą Lietuvoje – neprivalo registruotis PVM mokėto […]
TAR pastaba. Vertinant, ar einamaisiais kalendoriniais 2025 metais nėra viršytos įstatymo 71 straipsnio 2 dalyje nurodytos ribos (nenumatoma jų viršyti), bendra atlygio u […]
2^1. Neatsižvelgiant į šio straipsnio 1 dalį, apmokestinamasis asmuo, įsisteigęs kitoje valstybėje narėje, (šios dalies nuostatų taikymo tikslais apmokestinamuoju asmeniu […]
1) šio apmokestinamojo asmens bendra atlygio už vykdant ekonominę veiklą šalies teritorijoje patiektas prekes ir (arba) suteiktas paslaugas suma per praėjusius kalendorin […]
2) šio apmokestinamojo asmens bendra atlygio už vykdant ekonominę veiklą Europos Sąjungos teritorijoje patiektas prekes ir (arba) suteiktas paslaugas suma per praėjusius  […]
3) šis apmokestinamasis asmuo turi įsisteigimo valstybės narės suteiktą identifikacinį PVM numerį su žymeniu „EX“ numerio pabaigoje, suteikiantį teisę taikyti smulkiojo v […]
TAR pastaba. Vertinant, ar einamaisiais kalendoriniais 2025 metais nėra viršytos įstatymo 71 straipsnio 2^1 dalyje nurodytos ribos (nenumatoma jų viršyti), bendra atlygio […]
2^2. Vertinant, ar nebuvo viršytos šio straipsnio 2 ir 2^1 dalyse nurodytos ribos, skaičiuojant bendrą atlygio sumą neatsižvelgiama į:
1) atlygį už prekių tiekimą ir (arba) paslaugų teikimą, kuriems naudojamų prekių ir (arba) paslaugų pirkimo ir (arba) importo PVM pagal šio Įstatymo 62 straipsnio 1 dalie […]
2) atlygį už ilgalaikio turto, naudoto apmokestinamojo asmens ekonominėje veikloje, tiekimą;
3) gautus avansus;
4) atlygį už nekilnojamųjų pagal prigimtį daiktų tiekimą ir šio Įstatymo 28 straipsnyje nurodytų finansinių paslaugų teikimą, kai šių paslaugų sandoriai yra atsitiktiniai […]
3. Užsienio apmokestinamasis asmuo, įsisteigęs trečiojoje valstybėje arba turintis tik padalinį kurioje nors valstybėje narėje, PVM mokėtoju privalo registruotis per šali […]
1) tiekia prekes ir (arba) teikia paslaugas, kurios pagal šį Įstatymą neapmokestinamos PVM;
2) tiekia prekes ir (arba) teikia paslaugas, kurios pagal šį Įstatymą nėra PVM objektas;
3) tiekia prekes ir (arba) teikia paslaugas, kurios pagal šį Įstatymą būtų apmokestinamos taikant 0 procentų PVM tarifą, išskyrus šio Įstatymo 41, 49 straipsniuose, taip  […]
4. Neįsiregistravimas PVM mokėtoju neatleidžia apmokestinamojo asmens nuo prievolės skaičiuoti PVM už jo tiekiamas prekes ir (arba) teikiamas paslaugas, įsigyjamas iš kit […]
5. Užsienio apmokestinamojo asmens padalinys arba jo paskirtas fiskalinis agentas solidariai su užsienio apmokestinamuoju asmeniu atsako už šio apmokestinamojo asmens mok […]
6. Bet kas, išskyręs PVM dokumente, kuriuo įformintas prekių tiekimas ir (arba) paslaugų teikimas, už kurį (kuriuos) PVM neturėjo būti skaičiuojamas, privalo taip išskirt […]
7. Kai tas pats asmuo (vienas ar kartu su kitais asmenimis, kurie pagal šį Įstatymą laikomi su juo susijusiais) kontroliuoja keletą juridinių asmenų, visi jo kontroliuoja […]
1) nė vienas jų valdymo organas ir (arba) atskiras valdymo organo narys nėra tas pats asmuo ir
2) jų faktiškai vykdoma ekonominė veikla nėra to paties pobūdžio, ir jie neveikia vienas kito naudai ar interesais.
8. Neteko galios nuo 2021-07-01
9. Šio Įstatymo 53 straipsnyje nurodyti asmenys, privalantys skaičiuoti ir mokėti PVM, privalo jį skaičiuoti ir mokėti nepaisant to, kad jie nėra ir neprivalo būti įregis […]
10. Asmenys, kurie nėra apmokestinamieji asmenys, tačiau į kitas valstybes nares tiekia naujas transporto priemones, PVM mokėtojais neregistruojami, tačiau jie privalo ši […]
11. Apmokestinamieji asmenys, kuriems taikomos šio Įstatymo XII skyriaus penktojo ir (arba) šeštojo, ir (arba) septintojo skirsnių nuostatos, kurie šalies teritorijoje te […]
12. Valdymo įmonė, valdanti investicinį fondą, atsako už jos valdomo investicinio fondo mokestinių prievolių, susijusių su PVM, vykdymą.

### 6a023f17bf45
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 71 str. 1 d. siunčia į 71^1 str., o 71^1 str. 1 d. ( pridėtinės vertės mokesčio įstatymas) siunčia atgal į 71 str.
Reference: „71^1 straipsnio“ at 71 str. 1 d.
The other provision (71^1 str. 1 d.): Jeigu apmokestinamasis asmuo, kuris nėra įsiregistravęs PVM mokėtoju pagal šio Įstatymo 72 straipsnį ir neprivalo registruotis PVM mokėtoju pagal šio Įstatymo 71 straipsnį, taip pat juridinis asmuo, kuris nėra apmokestinamasis asmuo, įsigyja šalies teritorijoje prekių iš kitos valstybės narės, jis privalo už prekes, įsigyjamas iš kitos valstybės narės, skaičiuoti PVM ir jį mokėti į biudžetą, taip pat registruotis PVM mokėtoju prekių įsigijimo iš kitų valstybių narių tikslais, neatsižvelgdamas į 
Adopted / register number of the citing law: Lietuvos Respublikos pridėtinės vertės mokesčio įstatymas

### 92b74f8b4325
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 71 str. 1 d. siunčia į 71^1 str., o 71^1 str. 2 d. ( pridėtinės vertės mokesčio įstatymas) siunčia atgal į 71 str.
Reference: „71^1 straipsnio“ at 71 str. 1 d.
The other provision (71^1 str. 2 d.): Jeigu apmokestinamasis asmuo, kuris nėra įsiregistravęs PVM mokėtoju pagal šio Įstatymo 72 straipsnį ir neprivalo registruotis PVM mokėtoju pagal šio Įstatymo 71 straipsnį, įsigyja užsienio valstybių apmokestinamųjų asmenų šalies teritorijoje teikiamų paslaugų, už kurias jis šio Įstatymo 95 straipsnio 2 dalyje nustatyta tvarka privalo apskaičiuoti ir sumokėti PVM, taip pat šalies teritorijoje įsikūręs apmokestinamasis asmuo, kuris nėra įsiregistravęs PVM mokėtoju pagal šio Įstatymo 72 straipsnį 
Adopted / register number of the citing law: Lietuvos Respublikos pridėtinės vertės mokesčio įstatymas

### e9493e1bf5c5
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 71 str. 1 d. siunčia į 71^1 str., o 71^1 str. 8 d. ( pridėtinės vertės mokesčio įstatymas) siunčia atgal į 71 str.
Reference: „71^1 straipsnio“ at 71 str. 1 d.
The other provision (71^1 str. 8 d.): Bet kuris asmuo, kuris nėra įsiregistravęs PVM mokėtoju pagal šio Įstatymo 72 straipsnį ir neprivalo registruotis PVM mokėtoju pagal šio Įstatymo 71 straipsnį arba šio straipsnio 1 dalį, iš kitos valstybės narės įsigijęs naują transporto priemonę, taip pat bet kuris neįsiregistravęs PVM mokėtoju pagal šio Įstatymo 72 straipsnį ir neprivalantis registruotis PVM mokėtoju pagal šio Įstatymo 71 straipsnį arba šio straipsnio 1 dalį juridinis asmuo, iš kitos valstybės narės įsigijęs akcizais apmokesti
Adopted / register number of the citing law: Lietuvos Respublikos pridėtinės vertės mokesčio įstatymas

---

## Lietuvos Respublikos 2001 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas
Citing article, whole:
14 straipsnis. Švietimo ir mokslo ministerijos Švietimo aprūpinimo centro debitorinio
¶1 įsiskolinimo panaudojimas mokyklų vadovėlių leidybai
>>> ¶2 Suteikti teisę Švietimo ir mokslo ministerijai Švietimo aprūpinimo centro 1094 tūkst. litų debitorinį įsiskolinimą, perimtą iš likviduoto Bibliotekų kolektoriaus, panaudoti mokyklų vadovėlių leidybai.
¶3 Įstatymas papildytas straipsniu:

### c243bcddba71
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos švietimo ir mokslo ministerija“, kuri paskutinį teisės aktą registre priėmė 2018-12-27
Register: „Lietuvos Respublikos švietimo ir mokslo ministerija“ adopted 5483 acts, the first 1994-08-26, the last 2018-12-27.
Adopted / register number of the citing law: Lietuvos Respublikos 2001 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas

---

## Lietuvos Respublikos laisvės gynėjo teisinio statuso įstatymas
Citing article, whole:
8 straipsnis. Laisvės gynėjo Lietuvos šaulių sąjungos nario šaulio teisinio statuso pripažinimas
>>> 1. Laisvės gynėjo Lietuvos šaulių sąjungos nario šaulio teisinis statusas pripažįstamas asmenims, kurie atitinka šio įstatymo 2 straipsnio 2 dalyje apibrėžiamą laisvės gynėjo sąvoką, prisiekę būti ištikimi Lietuvos Respublikai, buvo 1919 m. birželio 27 d. įkurtos Lietuvos šaulių sąjungos ir iki 1940 m. birželio 15 d. veikusios organizacijos bei atkūrus 1990 m. kovo 11 d. Lietuvos valstybės nepriklausomybę tęsiančios veiklą organizacijos nariai, kartu su krašto apsaugos sistemos padaliniais aktyviai dalyvavo ir gynė krašto teritoriją, saugojo valstybės sieną, svarbius valstybinius, ūkio ir kitus civilinius objektus.
2. Laisvės gynėjo Lietuvos šaulių sąjungos nario šaulio teisinis statusas pripažįstamas asmeniui ir po jo mirties.

### xfac04558ec9
Tool says: a time limit has passed.
Details: terminas 1940-06-15 ankstesnis už priėmimo datą 2021-06-10 | limit: 1940-06-15, adopted: 2021-06-10
Adopted / register number of the citing law: Lietuvos Respublikos laisvės gynėjo teisinio statuso įstatymas

---

## Lietuvos Respublikos specialiųjų žemės naudojimo sąlygų įstatymas
Citing article, whole:
81 straipsnis. Specialiosios žemės naudojimo sąlygos telmologiniuose draustiniuose
1. Telmologiniuose draustiniuose draudžiama:
1) kalkinti dirvožemį, naudoti trąšas ir augalų apsaugos produktus, išskyrus jų naudojimą dirbamojoje žemėje, urbanizuotose teritorijose, taip pat augalų apsaugos produktų naudojimo invaziniams augalams naikinti atvejus, numatytus aplinkos ministro nustatyta tvarka patvirtintuose invazinių rūšių populiacijų gausos reguliavimo veiksmų planuose ar saugomų teritorijų planavimo dokumentuose, ir atvejus, kai nustatomas masinis kenkėjų išplitimas arba užkrėtimas kenksmingaisiais organizmais;
2) vykdyti plynuosius ir atvejinius pagrindinius miško kirtimus pelkėse ir jų apypelkiuose 100 metrų atstumu nuo pelkės ribos, taip pat pelkių mineralinio grunto salose;
3) neįšalus gruntui vykdyti miškų ūkio darbus, kurių metu pažeidžiama paklotė ir (ar) paviršinis dirvožemio sluoksnis, išskyrus:
a) miško atkūrimo ir (ar) įveisimo darbus;
b) sanitarinius miško kirtimus atvejais, kai nustatomas užkrėtimas kenksmingaisiais organizmais arba aplinkos ministro nustatyta tvarka nustatomas masinis miško kenkėjų išplitimas;
c) atvejus, kai atliekami ekstremaliųjų įvykių ir (ar) avarijų padarinių likvidavimo darbai;
4) lankytis nuo balandžio l d. iki rugpjūčio l d., išskyrus atvejus, kai:
a) atliekami žemės ūkio ar miškų ūkio darbai;
>>> b) vykdomi aplinkos tyrimo, aplinkos monitoringo, mokslo tiriamieji darbai ir jiems vykdyti yra gautas už telmologinio draustinio apsaugą atsakingos institucijos pritarimas šio straipsnio [[2 dalyje]] nurodyta tvarka;
c) vykdomi draustinio tvarkymo darbai ir jiems vykdyti yra gautas už telmologinio draustinio apsaugą atsakingos institucijos pritarimas šio straipsnio 2 dalyje nurodyta tvarka;
d) vykdoma aplinkos apsaugos valstybinė kontrolė, valstybinė saugomų teritorijų kontrolė;
e) lankomi ir (ar) eksploatuojami šiose teritorijose esantys statiniai, taip pat atliekami ekstremaliųjų įvykių ir (ar) avarijų padarinių likvidavimo darbai;
f) nustatytas draudimo lankytis laikotarpis aplinkos ministro įsakymu paankstintas arba pratęstas ne ilgiau kaip 30 dienų.
2. Šio straipsnio 1 dalies 4 punkto b ir c papunkčiuose nurodytą veiklą vykdyti draudžiama, aplinkos ministro nustatyta tvarka negavus už telmologinio draustinio apsaugą atsakingos institucijos pritarimo šiai veiklai. Už telmologinio draustinio apsaugą atsakinga institucija nepritaria numatomai veiklai, jeigu nurodyti darbai sunaikins ir (ar) sužalos telmologiniame draustinyje saugomas gamtos vertybes arba neleis jų atkurti, eksponuoti ar tvarkyti.
DVIDEŠIMT PIRMASIS SKIRSNIS
TALASOLOGINIUOSE DRAUSTINIUOSE TAIKOMOS SPECIALIOSIOS ŽEMĖS NAUDOJIMO SĄLYGOS

### 1a1677fd9f5a
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 81 str. 1 d. 4 p. siunčia į 81 str. 2 d., o 81 str. 2 d. ( specialiųjų žemės naudojimo sąlygų įstatymas) siunčia atgal į 81 str. 1 d. 4 p.
Reference: „2 dalyje“ at 81 str. 1 d. 4 p.
The other provision (81 str. 2 d.): Šio straipsnio 1 dalies 4 punkto b ir c papunkčiuose nurodytą veiklą vykdyti draudžiama, aplinkos ministro nustatyta tvarka negavus už telmologinio draustinio apsaugą atsakingos institucijos pritarimo šiai veiklai.
Adopted / register number of the citing law: Lietuvos Respublikos specialiųjų žemės naudojimo sąlygų įstatymas

---

## Lietuvos Respublikos įstatymo "Dėl SSRS valstybės saugumo komiteto (NKVD, NKGB, MGB, KGB) vertinimo ir šios organizacijos kadrinių darbuotojų dabartinės veiklos
Citing article, long: the part in question whole, the rest shortened:
1 straipsnis. Buvusių VSK kadrinių darbuotojų veiklos tyrimas
1. Buvę SSRS valstybės saugumo komiteto (NKVD, NKGB, MGB, KGB - toliau VSK) kadriniai darbuotojai, dirbantys įstatymo “Dėl SSRS valstybės saugumo komiteto (NKVD, NKGB, MG […]
2. Buvę VSK kadriniai darbuotojai, prašantys priimti juos dirbti įstatymo “Dėl SSRS valstybės saugumo komiteto (NKVD, NKGB, MGB, KGB) vertinimo ir šios organizacijos kadr […]
>>> 3. Darbdavys (jo įgaliotas atstovas) privalo pranešimą apie darbuotojo buvusį darbą VSK, gautą ne iš jo paties, bet kitu teisėtu būdu arba iškilus neaiškumui dėl darbuotojo priklausymo kadrinių SSRS valstybės saugumo komiteto darbuotojų kategorijai, ne vėliau kaip per 5 darbo dienas perduoti Lietuvos gyventojų genocido ir rezistencijos tyrimo centrui ir Valstybės saugumo departamentui, kad šie atliktų tyrimą ir pateiktų bendrą išvadą, ar pranešimas teisingas ir ar darbuotojui gali būti taikomos išimtys, nustatytos įstatymo „Dėl SSRS valstybės saugumo komiteto (NKVD, NKGB, MGB, KGB) vertinimo ir šios organizacijos kadrinių darbuotojų dabartinės veiklos“ 3 straipsnio 1 dalyje. Jokios išimtys netaikomos, jeigu buvęs VSK kadrinis darbuotojas eina ar pretenduoja eiti pareigas, susijusias su valstybės paslaptį sudarančia informacija. Sprendžiant klausimą dėl išimties, darbo nutraukimu nelaikomas išėjimas į pensiją arba perėjimas į kitą represinę struktūrą okupuotos Lietuvos teritorijoje. Jeigu asmuo padavė pareiškimą nutraukti darbą VSK ne vėliau kaip 1990 m. kovo 12 d., bet buvo atleistas iš darbo vėliau, laikoma, kad asmuo ne vėliau kaip kitą dieną po 1990 m. kovo 11 d. nutraukė savo darbą VSK. Lietuvos gyventojų genocido ir rezistencijos tyrimo centro ir Valstybės saugumo departamento išvadą asmuo gali apskųsti administraciniam teismui per 30 dienų nuo išvados pateikimo darbdaviui (jo įgaliotam atstovui). Jeigu administracinis teismas patenkina asmens skundą ir pripažįsta, kad išvada yra nepagrįsta, o Lietuvos gyventojų genocido ir rezistencijos tyrimo centras ar Valstybės saugumo departamentas neapskundžia tokio sprendimo, asmuo sugrąžinamas į ankstesnį darbą (pareigas) įsiteisėjus teismo sprendimui netaikant Civilinio proceso kodekso 235 straipsnio 1 dalies 3 punkto reikalavimų. Kol įsigalios Administracinių bylų teisenos įstatymas, šias bylas sprendžia Vilniaus apygardos teismas.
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

### xdeb4e2e6980
Tool says: a time limit has passed.
Details: terminas 1990-03-12 ankstesnis už priėmimo datą 1998-07-16 | limit: 1990-03-12, adopted: 1998-07-16
Adopted / register number of the citing law: Lietuvos Respublikos įstatymo "Dėl SSRS valstybės saugumo komiteto (NKVD, NKGB, MGB, KGB) vertinimo ir šios organizacijos kadrinių darbuotojų dabartinės veiklos" įgyvendinimo įstatymas

---

## LIETUVOS RESPUBLIKOS REGLAMENTUOJAMŲ PROFESINIŲ KVALIFIKACIJŲ PRIPAŽINIMO ĮSTATYMAS 2008 m. balandžio 3 d. Nr. X-1478 Vilnius
Citing article, whole:
20 straipsnis. Bendrosios rengimo nuostatos
1. Atsižvelgdama į šio įstatymo 22, 23, 26, 29, 32, 33, 36, 38, 42 ir 44 straipsniuose nurodytą rengimą, Lietuvos Respublikos Vyriausybė ar jos įgaliota institucija gali teisės aktuose numatyti nenuoseklųjį rengimą pagal nustatytus reikalavimus. Lietuvos Respublikos kompetentingos institucijos užtikrina, kad bendra tokio rengimo trukmė, lygis ir kokybė būtų ne prastesni už rengimo pagal nuolatinę studijų formą.
2. Lietuvos Respublikos kompetentingos institucijos, skatindamos tęstinį profesinį tobulinimąsi ir vadovaudamosi Lietuvos Respublikos teisės aktais, užtikrina, kad asmenys, kurių profesinėms kvalifikacijoms taikomas šio įstatymo III dalies III skyrius, galėtų atnaujinti savo žinias, įgūdžius ir kompetencijas, siekdami užsitikrinti savo praktikos saugumą ir efektyvumą ir neatsilikti nuo profesijos raidos.

### xd6dd8ff3fa9
Tool says: a time limit has passed.
Details: terminas 1972-01-01 ankstesnis už priėmimo datą 2008-04-03 | limit: 1972-01-01, adopted: 2008-04-03
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS REGLAMENTUOJAMŲ PROFESINIŲ KVALIFIKACIJŲ PRIPAŽINIMO ĮSTATYMAS 2008 m. balandžio 3 d. Nr. X-1478 Vilnius

---

## Lietuvos Respublikos kompensacijų už valstybės išperkamą nekilnojamąjį turtą dydžio, šaltinių, mokėjimo terminų bei tvarkos, taip pat valstybės garantijų ir len
Citing article, whole:
7 straipsnis. Atlyginimo už valstybės išperkamą nekilnojamąjį turtą terminai
1. Piniginės kompensacijos už išperkamus atskirus nekilnojamojo turto objektus (žemę, mišką, vandens telkinius, ūkinės komercinės paskirties pastatus ir jų priklausinius, gyvenamuosius namus, jų dalis, butus) mokamos nuo sprendimo atkurti nuosavybės teises priėmimo dienos kasmet lygiomis dalimis, kurių dydis nustatomas pagal šio straipsnio 2 dalyje nustatytus kompensacijų išmokėjimo terminus ir atsižvelgiant į tai, kokią sumą kiekvienam piliečiui liko išmokėti.
2. Piniginės kompensacijos piliečiams išmokamos šiais terminais:
1) už išperkamą žemę, mišką, vandens telkinius – iki 2009 m. sausio 1 d.;
2) už išperkamus gyvenamuosius namus, jų dalis, butus – iki 2011 m. sausio 1 d.;
>>> 3) asmenims, pripažintiems nedarbingais Neįgaliųjų socialinės integracijos įstatymo nustatyta tvarka, ar asmenims, sukakusiems senatvės pensijos amžių, kuriems teisės aktų nustatyta tvarka yra pripažintas didelių specialiųjų poreikių lygis (iki 2005 m. liepos 1 d. – I grupės invalidams), asmenims, kuriems reikalingos endoprotezavimo operacijos, 1918–1920 m. nepriklausomybės kovų kariams savanoriams, pasipriešinimo (rezistencijos) dalyviams, politiniams kaliniams, tremtiniams ir Vyčio Kryžiaus ordinu iki 1940 m. birželio 15 d. apdovanotiems asmenims kompensacijos už išperkamą žemę, mišką, vandens telkinius, gyvenamuosius namus, jų dalis, butus – iki 2007 m. sausio 1 d.;
>>> 4) asmenų, pripažintų nedarbingais Neįgaliųjų socialinės integracijos įstatymo nustatyta tvarka, ar asmenų, sukakusių senatvės pensijos amžių, kuriems teisės aktų nustatyta tvarka yra pripažintas didelių specialiųjų poreikių lygis (iki 2005 m. liepos 1 d. – I grupės invalidų), 1918–1920 m. nepriklausomybės kovų karių savanorių, pasipriešinimo (rezistencijos) dalyvių, politinių kalinių, tremtinių ir Vyčio Kryžiaus ordinu iki 1940 m. birželio 15 d. apdovanotų asmenų sutuoktiniams, tėvams (įtėviams), vaikams (įvaikiams) kompensacijos už išperkamą žemę, mišką, vandens telkinius, gyvenamuosius namus, jų dalis, butus – iki 2009 m. sausio 1 d.
3. Iš kompensacijoms mokėti numatytų valstybės biudžeto lėšų 20 procentų kasmet skiriama asmenims ir jų paveldėtojams, sergantiems sunkiomis ligomis, įrašytomis į Sveikatos apsaugos ministerijos patvirtintą sąrašą. Tuo atveju, kai lieka nepanaudotų šiam tikslui skirtų lėšų, jos išmokamos šio straipsnio 2 dalyje išvardytiems piliečiams.
>>> 4. Tuo atveju, kai sprendimas atkurti nuosavybės teises priimtas po 2009 m. sausio 1 d. ir iki 2010 m. gruodžio 31 d., piliečiams piniginė kompensacija už išperkamą žemę, mišką, vandens telkinius išmokama 2011 metais, kai po 2011 m. sausio 1 d., – kitais kalendoriniais metais po tokio sprendimo priėmimo (išskyrus piniginę kompensaciją už valstybės išperkamą žemę, kuri nustatyta tvarka buvo priskirta miestų teritorijoms iki 1995 m. birželio 1 d., kai sprendimas atkurti nuosavybės teises priimtas po 2012 m. sausio 31 d. ir iki 2014 m. gruodžio 31 d.). Tuo atveju, kai sprendimas atkurti nuosavybės teises į valstybės išperkamą žemę, kuri nustatyta tvarka buvo priskirta miestų teritorijoms iki 1995 m. birželio 1 d., priimtas po 2012 m. sausio 31 d. ir iki 2014 m. gruodžio 31 d., ir piliečiams piniginė kompensacija už šią žemę iki 2014 m. gruodžio 31 d. neišmokėta, ši piniginė kompensacija išmokama 2015 metais. Kai sprendimas atkurti nuosavybės teises priimtas po šio straipsnio 2 dalies 2 punkte nurodyto termino, piniginė kompensacija už išperkamus gyvenamuosius namus, jų dalis, butus bei ūkinės-komercinės paskirties pastatus ir jų priklausinius piliečiams išmokama kitais kalendoriniais metais po tokio sprendimo priėmimo. Kai sprendimas atkurti nuosavybės teises į išlikusį nekilnojamąjį turtą dėl asmenų, išvardytų šio straipsnio 2 dalies 3 ir 4 punktuose, priimtas po 2009 m. sausio 1 d. ir iki 2010 m. gruodžio 31 d., jiems piniginė kompensacija išmokama 2011 metais, kai po 2011 m. sausio 1 d., – kitais kalendoriniais metais po tokio sprendimo priėmimo. Jeigu pilietis, kuriam priimtas sprendimas atkurti nuosavybės teises už šioje dalyje numatytą nekilnojamąjį turtą išmokant piniginę kompensaciją, vengia ją priimti, institucija, nagrinėjanti piliečių prašymus atkurti nuosavybės teises į išlikusį nekilnojamąjį turtą, šią piniginę kompensaciją perveda į notaro depozitinę sąskaitą Vyriausybės nustatyta tvarka.
Lietuvos Respublikos Konstitucinis Teismas, Nutarimas
2005-08-23, Žin., 2005, Nr. 152-5605 (2005-12-30)
Lietuvos Respublikos Konstitucinis Teismas, Nutarimas
2013-10-10, Žin., 2013, Nr. 107-5297 (2013-10-12)

### xb550302447a
Tool says: a time limit has passed.
Details: terminas 1940-06-15 ankstesnis už priėmimo datą 1998-06-16 | limit: 1940-06-15, adopted: 1998-06-16
Adopted / register number of the citing law: Lietuvos Respublikos kompensacijų už valstybės išperkamą nekilnojamąjį turtą dydžio, šaltinių, mokėjimo terminų bei tvarkos, taip pat valstybės garantijų ir lengvatų, numatytų Piliečių nuosavybės teis

### xb03639ba253
Tool says: a time limit has passed.
Details: terminas 1940-06-15 ankstesnis už priėmimo datą 1998-06-16 | limit: 1940-06-15, adopted: 1998-06-16
Adopted / register number of the citing law: Lietuvos Respublikos kompensacijų už valstybės išperkamą nekilnojamąjį turtą dydžio, šaltinių, mokėjimo terminų bei tvarkos, taip pat valstybės garantijų ir lengvatų, numatytų Piliečių nuosavybės teis

### xa1a66b40867
Tool says: a time limit has passed.
Details: terminas 1995-06-01 ankstesnis už priėmimo datą 1998-06-16 | limit: 1995-06-01, adopted: 1998-06-16
Adopted / register number of the citing law: Lietuvos Respublikos kompensacijų už valstybės išperkamą nekilnojamąjį turtą dydžio, šaltinių, mokėjimo terminų bei tvarkos, taip pat valstybės garantijų ir lengvatų, numatytų Piliečių nuosavybės teis

### x0f56c8d0872
Tool says: a time limit has passed.
Details: terminas 1995-06-01 ankstesnis už priėmimo datą 1998-06-16 | limit: 1995-06-01, adopted: 1998-06-16
Adopted / register number of the citing law: Lietuvos Respublikos kompensacijų už valstybės išperkamą nekilnojamąjį turtą dydžio, šaltinių, mokėjimo terminų bei tvarkos, taip pat valstybės garantijų ir lengvatų, numatytų Piliečių nuosavybės teis

---

## LIETUVOS RESPUBLIKOS SVEIKATOS DRAUDIMO ĮSTATYMO NR. I-1343 2, 5, 6, 8, 9, 9^1, 10, 12, 12^1, 15, 17, 21, 22, 23, 26, 30, 43 STRAIPSNIŲ IR II SKYRIAUS PAVADINIM
Citing article, whole:
10 straipsnis. 10 straipsnio pakeitimas
Pakeisti 10 straipsnį ir jį išdėstyti taip:
„10 straipsnis. Vaistų, medicinos pagalbos priemonių ir specialiosios medicininės paskirties maisto produktų įsigijimo išlaidų kompensavimas apdraustiesiems
1. Apdraustiesiems yra kompensuojamos išlaidos kompensuojamiesiems vaistams, medicinos pagalbos priemonėms ir specialiosios medicininės paskirties maisto produktams, išrašytiems ambulatoriniam gydymui sveikatos apsaugos ministro nustatyta tvarka. Ligų ir kompensuojamųjų vaistų joms gydyti sąrašą ir Kompensuojamųjų medicinos pagalbos priemonių sąrašą tvirtina sveikatos apsaugos ministras, įvertinęs Valstybinės ligonių kasos nuomonę. Kompensuojamųjų vaistų ir kompensuojamųjų medicinos pagalbos priemonių įsigijimo išlaidų kompensavimo tvarką nustato sveikatos apsaugos ministras, įvertinęs Valstybinės ligonių kasos ir Privalomojo sveikatos draudimo tarybos nuomones. Išlaidos vaistams, medicinos pagalbos priemonėms ir specialiosios medicininės paskirties maisto produktams kompensuojamos pagal bazines kainas, apskaičiuotas Farmacijos įstatymo 57 straipsnyje nustatyta tvarka.
2. 100 procentų bazinės kompensuojamųjų vaistų, įrašytų į Ligų ir kompensuojamųjų vaistų joms gydyti sąrašą, ir medicinos pagalbos priemonių, įrašytų į Kompensuojamųjų medicinos pagalbos priemonių sąrašą, ambulatoriniam gydymui kainos kompensuojama šiems apdraustiesiems:
1) vaikams iki 18 metų;
>>> 2) asmenims, kuriems nustatytas 0–25 procentų dalyvumo lygis (iki 2023 m. gruodžio 31 d. nustatytas 0–25 procentų darbingumo lygis ar iki 2005 m. liepos 1 d. pripažintiems I grupės invalidais);
3) Lietuvos Respublikos socialinio draudimo pensijų įstatyme nustatytą senatvės pensijos amžių (toliau – senatvės pensijos amžius) sukakusiems asmenims, kuriems yra nustatytas 15 procentų dalyvumo lygis (iki 2023 m. gruodžio 31 d. – didelių specialiųjų poreikių lygis);
4) 75 metų ir vyresniems asmenims.
3. 100, 90, 80 arba 50 procentų bazinės ambulatoriniam gydymui skirtų kompensuojamųjų vaistų, įrašytų į Ligų ir kompensuojamųjų vaistų joms gydyti sąrašą, ir medicinos pagalbos priemonių, įrašytų į Kompensuojamųjų medicinos pagalbos priemonių sąrašą, kainos kompensuojama šio straipsnio 2 dalyje nenurodytiems apdraustiesiems, kuriems diagnozuotos ligos, sindromai ir būklės, įrašyti į Ligų ir kompensuojamųjų vaistų joms gydyti sąrašą arba Kompensuojamųjų medicinos pagalbos priemonių sąrašą pagal kompensavimo lygius. 100, 90, 80 arba 50 procentų bazinės ambulatoriniam gydymui skirtų specialiosios medicininės paskirties maisto produktų, įrašytų į Kompensuojamųjų medicinos pagalbos priemonių sąrašą, kainos kompensuojama apdraustiesiems, kuriems diagnozuotos ligos, sindromai ir būklės, įrašyti į Kompensuojamųjų medicinos pagalbos priemonių sąrašą pagal kompensavimo lygius.
4. 50 procentų bazinės ambulatoriniam gydymui skirtų medicinos pagalbos priemonių, įrašytų į Kompensuojamųjų medicinos pagalbos priemonių sąrašą, kainos kompensuojama šiems šio straipsnio 2 ir 3 dalyse nenurodytiems apdraustiesiems:
1) gaunantiems socialinio draudimo senatvės pensiją;
2) senatvės pensijos amžių sukakusiems asmenims, kurie gauna šalpos neįgalumo pensiją, socialinę pensiją ar šalpos kompensaciją, arba asmenims, gaunantiems šalpos senatvės pensiją;
>>> 3) asmenims, kuriems nustatytas 30–40 procentų dalyvumo lygis (iki 2023 m. gruodžio 31 d. nustatytas 30–40 procentų darbingumo lygis ar iki 2005 m. liepos 1 d. pripažintiems II grupės invalidais).
5. Vaistų ir medicinos pagalbos priemonių, naudojamų hospitalizuotiems stacionarinėse asmens sveikatos priežiūros įstaigose apdraustiesiems gydyti, išlaidos apmokamos iš Privalomojo sveikatos draudimo fondo biudžeto, išskyrus atvejus, kai apdraustasis savo iniciatyva gydančiojo gydytojo rekomendavimu pasirenka brangesnius vaistus ar medicinos pagalbos priemones, negu Lietuvos Respublikoje yra taikomi pagal nustatytas gydymo metodikas. Šiuo atveju apdraustasis privalo sveikatos priežiūros įstaigai apmokėti gydytojo skiriamų ir apdraustojo pasirenkamų vaistų ar medicinos pagalbos priemonių kainų skirtumą (šis skirtumas gali būti apmokamas ir iš papildomojo (savanoriškojo) sveikatos draudimo ar kitų lėšų).
6. Paciento priemokos už kompensuojamuosius vaistus, įrašytus į Ligų ir kompensuojamųjų vaistų joms gydyti sąrašą, ir medicinos pagalbos priemones bei specialiosios medicininės paskirties maisto produktus, įrašytus į Kompensuojamųjų medicinos pagalbos priemonių sąrašą, skiriamus senatvės pensijos amžių sukakusiems arba Lietuvos Respublikos asmens su negalia teisių apsaugos pagrindų įstatyme nurodytiems asmenims su negalia, kurių užpraeitą mėnesį gautų socialinio draudimo pensijų, išskyrus socialinio draudimo našlių pensiją (kartu su socialinio draudimo senatvės arba netekto dalyvumo (darbingumo (invalidumo) pensijų priemokomis), šalpos išmokų, valstybinių pensijų, kompensacinių išmokų profesionaliojo scenos meno įstaigų kūrybiniams darbuotojams, valstybinių signataro rentų, valstybinių signataro našlių ir našlaičių rentų, rentų buvusiems sportininkams, kompensacijų už ypatingas darbo sąlygas ir (ar) draudžiamųjų pajamų, kaip jos apibrėžtos Lietuvos Respublikos valstybinio socialinio draudimo įstatyme, suma sudaro mažiau kaip 100 procentų einamųjų metų minimalių vartojimo poreikių dydžio, apskaičiuoto Lietuvos Respublikos socialinės paramos išmokų atskaitos rodiklių ir bazinio bausmių ir nuobaudų dydžio nustatymo įstatymo nustatyta tvarka, arba 75 metų ir vyresniems asmenims, padengiamos Vyriausybės nustatyta tvarka.
7. Paciento priemokos už kompensuojamuosius vaistus, įrašytus į Ligų ir kompensuojamųjų vaistų joms gydyti sąrašą, asmenims, išskyrus šio straipsnio 6 dalyje nurodytus asmenis, padengiamos Vyriausybės nustatyta tvarka, jeigu per kalendorinius metus asmens sumokėtų paciento priemokų už vaistus suma yra didesnė negu trijų vidutinių metinių priemokų, apskaičiuotų pagal praėjusių kalendorinių metų duomenis, dydžių suma, tenkanti vienam asmeniui. Apskaičiuojant, ar asmens sumokėtų paciento priemokų už vaistus suma yra didesnė, negu nustatyta šioje dalyje, įtraukiamos ir dengiamos paciento priemokos tik už tuos vaistus, už kurių to paties bendrinio pavadinimo, stiprumo ir tos pačios farmacinės formos vaistinių preparatų dozuotę Kompensuojamųjų vaistinių preparatų kainyno grupėje bazinei kainai apskaičiuoti nustatyta paciento priemoka yra mažiausia. Vaistais, už kuriuos paciento priemoka yra mažiausia, taip pat laikomi Vyriausybės nustatytoje tvarkoje nurodyti vaistai.
8. Į Kompensuojamųjų medicinos pagalbos priemonių sąrašą įrašomi tik Valstybinės maisto ir veterinarijos tarnybos nustatyta tvarka Lietuvos Respublikos rinkoje notifikuoti specialiosios medicininės paskirties maisto produktai. Specialiosios medicininės paskirties maisto produktai apdraustiesiems kompensuojami pagal šio straipsnio 1, 3 ir 6 dalių nuostatas, taikant mutatis mutandis Farmacijos įstatyme nustatytą medicinos pagalbos priemonių kompensavimo tvarką.“

### x3ebbd61dedf
Tool says: a time limit has passed.
Details: terminas 2005-07-01 ankstesnis už priėmimo datą 2023-05-11 | limit: 2005-07-01, adopted: 2023-05-11
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS SVEIKATOS DRAUDIMO ĮSTATYMO NR. I-1343 2, 5, 6, 8, 9, 9^1, 10, 12, 12^1, 15, 17, 21, 22, 23, 26, 30, 43 STRAIPSNIŲ IR II SKYRIAUS PAVADINIMO PAKEITIMO IR ĮSTATYMO PAPILDYMO 3^1 ST

### x588b5cc7e05
Tool says: a time limit has passed.
Details: terminas 2005-07-01 ankstesnis už priėmimo datą 2023-05-11 | limit: 2005-07-01, adopted: 2023-05-11
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS SVEIKATOS DRAUDIMO ĮSTATYMO NR. I-1343 2, 5, 6, 8, 9, 9^1, 10, 12, 12^1, 15, 17, 21, 22, 23, 26, 30, 43 STRAIPSNIŲ IR II SKYRIAUS PAVADINIMO PAKEITIMO IR ĮSTATYMO PAPILDYMO 3^1 ST

---

## LIETUVOS RESPUBLIKOS ĮSTATYMO „DĖL UŽSIENIEČIŲ TEISINĖS PADĖTIES“ NR. IX-2206 PAKEITIMO ĮSTATYMAS
Citing article, whole:
27 straipsnis. 53 straipsnio pakeitimas
¶1 Pakeisti 53 straipsnio 8 dalį ir ją išdėstyti taip:
>>> ¶2 „8. Asmenims, kuriems sukako 75 metai, asmenims, kuriems nustatytas 0–25 procentų darbingumo lygis (iki 2007 m. birželio 30 d. – I grupės invalidai), ir asmenims, kuriems teisės aktų nustatyta tvarka yra nustatyti specialieji poreikiai, taip pat sunkių lėtinių psichikos ir elgesio sutrikimų turintiems asmenims, vaikams ir užsieniečiams, kurių anksčiau turėtas leidimas nuolat gyventi buvo panaikintas šio Įstatymo 54 straipsnio 1 dalies 3 ar 4 punkte nustatytais pagrindais, šio Įstatymo 53 straipsnio 6 dalies reikalavimai netaikomi.“

### x2f4c0ec6283
Tool says: a time limit has passed.
Details: terminas 2007-06-30 ankstesnis už priėmimo datą 2020-11-10 | limit: 2007-06-30, adopted: 2020-11-10
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS ĮSTATYMO „DĖL UŽSIENIEČIŲ TEISINĖS PADĖTIES“ NR. IX-2206 PAKEITIMO ĮSTATYMAS

---

## LIETUVOS RESPUBLIKOS VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO NR. I-549 PAKEITIMO ĮSTATYMO NR. XII-2512 1 IR 3 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Citing article, whole:
19 straipsnis. 1 straipsnyje išdėstyto Lietuvos Respublikos socialinio draudimo pensijų įstatymo 39 straipsnio pakeitimas
1. Pakeisti 1 straipsnyje išdėstyto Lietuvos Respublikos socialinio draudimo pensijų įstatymo 39 straipsnio 1 dalies 3 punktą ir jį išdėstyti taip:
>>> „3) mirus asmeniui (asmenį paskelbus mirusiu), kuris nebuvo sukakęs senatvės pensijos amžiaus, našlaičių pensija apskaičiuojama pagal mirusiajam (paskelbtam mirusiu) galėjusios priklausyti netekto darbingumo pensijos bendrosios ir individualiosios dalių dydžius, apskaičiuotus asmenims, netekusiems 65 procentų darbingumo (jei asmuo mirė (paskelbtas mirusiu) iki 2005 m. liepos 1 d., – II grupės invalidumo pensijos dydį);“.
2. Papildyti 1 straipsnyje išdėstyto Lietuvos Respublikos socialinio draudimo pensijų įstatymo 39 straipsnio 1 dalį 4 punktu:
>>> „4) mirus (paskelbus mirusiu) netekto darbingumo (invalidumo) pensijos gavėjui, kuris buvo pripažintas netekusiu 45–60 procentų darbingumo (iki 2005 m. liepos 1 d. – III grupės invalidu), našlaičių pensija apskaičiuojama pagal mirusiajam (paskelbtam mirusiu) galėjusios priklausyti netekto darbingumo pensijos bendrosios ir individualiosios dalių dydžius, apskaičiuotus asmenims, netekusiems 65 procentų darbingumo (II grupės invalidumo pensijos dydį).“
3. Pakeisti 1 straipsnyje išdėstyto Lietuvos Respublikos socialinio draudimo pensijų įstatymo 39 straipsnio 2 dalį ir ją išdėstyti taip:
„2. Našlaičių pensijos dydis yra 50 procentų šio straipsnio 1 dalyje nurodytų pensijų bendrosios ir individualiosios dalių dydžio. Jeigu našlaičių pensijos skiriamos dviem ir daugiau vaikų (įvaikių), kiekvienam skiriama po lygiai, bet ne daugiau kaip 100 procentų viso apskaičiuotos netekto darbingumo (invalidumo) ar senatvės pensijos bendrosios ir individualiosios dalių dydžio. Jeigu, paskyrus našlaičių pensiją, dėl jos skyrimo ar mokėjimo atnaujinimo kreipiasi kitas našlaitis (kiti našlaičiai) ir dėl to mažėja netekto darbingumo (invalidumo) ar senatvės pensijos dalis, tenkanti vienam našlaičiui, našlaičių pensija perskaičiuojama nuo mėnesio, einančio po to mėnesio, kurį gautas naujas prašymas su visais reikiamais dokumentais, pirmos dienos.“

### x6227db87f89
Tool says: a time limit has passed.
Details: terminas 2005-07-01 ankstesnis už priėmimo datą 2017-12-12 | limit: 2005-07-01, adopted: 2017-12-12
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO NR. I-549 PAKEITIMO ĮSTATYMO NR. XII-2512 1 IR 3 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

### x5e0a26e2b83
Tool says: a time limit has passed.
Details: terminas 2005-07-01 ankstesnis už priėmimo datą 2017-12-12 | limit: 2005-07-01, adopted: 2017-12-12
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO NR. I-549 PAKEITIMO ĮSTATYMO NR. XII-2512 1 IR 3 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

---

## Lietuvos Respublikos administracinių nusižengimų kodeksas
Citing article, whole:
342^5 straipsnis. Lietuvos Respublikoje neregistruotų augalų apsaugos produktų, išskyrus Reglamento (EB) 1107/2009 28 straipsnio 2 dalies a, b, c, d punktuose ir 53 straipsnyje nurodytas išimtis, augalų apsaugos produktų, netapačių Lietuvos Respublikoje registruotiems augalų apsaugos produktams, ir (ar) falsifikuotų augalų apsaugos produktų, taip pat augalų apsaugos produktų, kurių galiojimo terminas pasibaigęs ir neatlikti kiekybiniai ir kokybiniai tyrimai, ar augalų apsaugos produktų, kurių galiojimo terminas pasibaigęs ir kiekybinė ir (ar) kokybinė sudėtis neatitinka Lietuvos Respublikoje registruoto augalų apsaugos produkto sudėties, tvarkymo reikalavimų nesilaikymas
>>> 1. Valstybinės augalininkystės tarnybos prie Žemės ūkio ministerijos reikalavimo pašalinti iš rinkos Lietuvos Respublikoje neregistruotus augalų apsaugos produktus, išskyrus Reglamento (EB) Nr. 1107/2009 28 straipsnio 2 dalies a, b, c, d punktuose ir 53 straipsnyje nurodytas išimtis, augalų apsaugos produktus, netapačius Lietuvos Respublikoje registruotiems augalų apsaugos produktams, ir (ar) falsifikuotus augalų apsaugos produktus ar augalų apsaugos produktus, kurių galiojimo terminas pasibaigęs ir neatlikti kiekybiniai ir kokybiniai tyrimai, ar augalų apsaugos produktus, kurių galiojimo terminas pasibaigęs ir kiekybinė ir (ar) kokybinė sudėtis neatitinka Lietuvos Respublikoje registruoto augalų apsaugos produkto sudėties, ir Augalų apsaugos produktų saugojimo, tiekimo rinkai, naudojimo taisyklėse nustatyta tvarka bei terminais perduoti atliekų tvarkytojui, turinčiam teisę tvarkyti atitinkamas atliekas, nesilaikymas
užtraukia baudą asmenims nuo vieno tūkstančio penkių šimtų iki dviejų tūkstančių penkių šimtų eurų ir juridinių asmenų vadovams ar kitiems atsakingiems asmenims – nuo dviejų tūkstančių penkių šimtų iki trijų tūkstančių penkių šimtų eurų.
2. Šio straipsnio 1 dalyje numatytas administracinis nusižengimas, padarytas pakartotinai,
užtraukia baudą asmenims nuo dviejų tūkstančių penkių šimtų iki trijų tūkstančių penkių šimtų eurų ir juridinių asmenų vadovams ar kitiems atsakingiems asmenims – nuo trijų tūkstančių penkių šimtų eurų iki keturių tūkstančių penkių šimtų eurų.

### 9e2a6255e459
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Valstybinės augalininkystės tarnyba prie Žemės ūkio ministerijos“, kuri paskutinį teisės aktą registre priėmė 2013-12-02
Register: „Valstybinės augalininkystės tarnyba prie Žemės ūkio ministerijos“ adopted 232 acts, the first 2010-07-02, the last 2013-12-02.
Adopted / register number of the citing law: Lietuvos Respublikos administracinių nusižengimų kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo tvarkos įstatymas. Lietuvos Respublikos administracinių nusižengimų kodeksas

---

## Lietuvos Respublikos Seimo statutas
Citing article, whole:
203 straipsnis. Valstybės pareigūnų priesaika Seime
1. Prieš pradėdami eiti pareigas, Konstitucinio Teismo ir Aukščiausiojo Teismo teisėjai Seime prisiekia būti ištikimi Lietuvos Respublikai ir Konstitucijai bei vykdyti teisingumą tik pagal įstatymus.
>>> 2. Valstybės kontrolierius, Lietuvos banko valdybos pirmininkas ir kiti naujai paskirti valstybės pareigūnai Seimo posėdyje viešai prisiekia, jei tai numatyta tų valstybės institucijų veiklą reglamentuojančiuose įstatymuose.

### f7803fcddd53
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos valstybės kontrolierius“, kuri paskutinį teisės aktą registre priėmė 2013-09-09
Register: „Lietuvos Respublikos valstybės kontrolierius“ adopted 10 acts, the first 2002-02-21, the last 2013-09-09.
Adopted / register number of the citing law: Lietuvos Respublikos Seimo statutas

---

## Dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos priėmimą
Citing article, whole:
5 straipsnis. Amnestijos komisija, kurioje turi būti
¶1 pataisos darbų įstaigos arba specialiosios komendantūros
¶2 viršininkas, jų pavaduotojai auklėjamajam darbui (vyr.
¶3 instruktorius) ir režimui, teritorinės prokuratūros pareigūnas
¶4 bei Kalinių globos draugijos atstovas, sudaroma kiekvienoje
¶5 pataisos darbų įstaigoje ar specialiojoje komendantūroje.
¶6 Komisijų darbą organizuoja įstaigų viršininkai. Komisijos
¶7 posėdžiai teisėti, jeigu juose dalyvauja ne mažiau kaip keturi
¶8 nariai. Komisijos pirmininkas yra įstaigos viršininkas.
¶9 Komisija, atsižvelgusi į nuteistojo elgesį bausmės atlikimo metu,
¶10 požiūrį į darbą ir reakciją į auklėjamąsias priemones, sprendimą
¶11 dėl amnestijos taikymo priima atviru balsavimu balsų dauguma.
¶12 Balsams pasidalijus po lygiai, lemia komisijos pirmininko balsas.
¶13 Prieš priimdama sprendimą, komisija išklauso patį nuteistąjį.
¶14 Motyvuotą sprendimą netaikyti amnestijos nuteistasis per 5
¶15 dienas nuo sprendimo priėmimo gali apskųsti bausmės atlikimo
¶16 vietos teismui.
¶17 Teismas tokius skundus nagrinėja Lietuvos Respublikos
¶18 administracinių teisės pažeidimų kodekso nustatyta tvarka.

### 8966d0ccab32
Tool says: a number is skipped.
Details: 
Adopted / register number of the citing law: Dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos priėmimą

---

## LIETUVOS RESPUBLIKOS LIETUVOS GYVENTOJŲ GENOCIDO IR REZISTENCIJOS TYRIMO CENTRO ĮSTATYMO NR. VIII-238 PREAMBULĖS, 2, 4, 5, 6 STRAIPSNIŲ IR TREČIOJO SKIRSNIO PAV
Citing article, whole:
1 straipsnis. Įstatymo preambulės pakeitimas
¶1 Pakeisti Įstatymo preambulę ir ją išdėstyti taip:
¶2 „Lietuvos Respublikos Seimas,
¶3 vadovaudamasis tarptautinės bendrijos visuotinai pripažinta nuostata, kad žmonių naikinimas bet kuriuo tikslu yra nusikaltimas;
¶4 atsižvelgdamas į tai, kad Lietuvos Respublika prisijungė prie 1948 m. gruodžio 9 d. Konvencijos dėl kelio užkirtimo genocido nusikaltimui ir baudimo už jį bei 1968 m. lapkričio 26 d. Konvencijos dėl senaties termino netaikymo už karinius nusikaltimus ir nusikaltimus žmonijai;
¶5 remdamasis Europos žmogaus teisių ir pagrindinių laisvių apsaugos konvencijos ir jos protokolų nuostatomis;
>>> ¶6 konstatuodamas, kad nuo 1940 m. birželio 15 d. iki 1990 m. kovo 11 d. Lietuva buvo okupuota, o primesti okupaciniai režimai neteisėti;
¶7 konstatuodamas, kad Lietuvos gyventojų fizinis ir dvasinis genocidas bei kiti nusikaltimai žmoniškumui ir karo nusikaltimai buvo vykdomi okupacijų laikotarpiu;
¶8 konstatuodamas, kad 1940–1990 m. Lietuvoje įvairiomis formomis (karinėmis ir politinėmis) vyko pasipriešinimas (rezistencija) Sovietų Socialistinių Respublikų Sąjungos (SSRS) ir Vokietijos okupacinėms valdžioms;
¶9 konstatuodamas, kad nusikaltimai žmoniškumui ir karo nusikaltimai SSRS buvo vykdomi prieš Lietuvos gyventojus ir 1990–1991 m., atkūrus Lietuvos nepriklausomybę;
¶10 konstatuodamas, kad Lietuvos gyventojai įvairiomis formomis priešinosi agresyviems SSRS ekonominiams bei kariniams veiksmams ir atkūrus Lietuvos nepriklausomybę;
¶11 pripažindamas, kad daug Lietuvos gyventojų žuvo laisvės kovose arba tapo genocido, holokausto ar kitų nusikaltimų žmoniškumui ir karo nusikaltimų aukomis ir turi būti deramai pagerbti, o jų atminimas tinkamai įamžintas;
¶12 siekdamas sudaryti sąlygas ištirti Lietuvos piliečių pasipriešinimo okupaciniams režimams procesus, juos įvertinti ir patraukti baudžiamojon atsakomybėn genocido organizatorius bei kitų nusikaltimų žmoniškumui ir karo nusikaltimų organizatorius ir vykdytojus;
¶13 siekdamas išsaugoti, įamžinti tremties ir rezistencijos laikotarpį reprezentuojančias vietas, skirtas supažindinti su 1944–1953 m. partizaninio karo, neginkluoto pasipriešinimo ir Lietuvos gyventojų tremties istorija, ir užtikrinti aktyvią ir veiksmingą istorinės atminties sklaidą ir tinkamą visuomenės, ypač jaunimo, supažindinimą su vertinga istorine medžiaga,
¶14 priima šį įstatymą.“

### x4e6579d394c
Tool says: a time limit has passed.
Details: terminas 1990-03-11 ankstesnis už priėmimo datą 2019-07-11 | limit: 1990-03-11, adopted: 2019-07-11
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS LIETUVOS GYVENTOJŲ GENOCIDO IR REZISTENCIJOS TYRIMO CENTRO ĮSTATYMO NR. VIII-238 PREAMBULĖS, 2, 4, 5, 6 STRAIPSNIŲ IR TREČIOJO SKIRSNIO PAVADINIMO PAKEITIMO ĮSTATYMAS
