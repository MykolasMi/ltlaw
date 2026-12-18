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

## Lietuvos Respublikos viešojo sektoriaus atskaitomybės įstatymas
Citing article, whole:
1 straipsnis. Įstatymo paskirtis ir taikymas
1. Šio įstatymo tikslas ‒ reglamentuoti viešojo sektoriaus subjektų, jų grupių, tarp jų valstybės ir savivaldybių, atskaitomybės procesą, kuris užtikrintų tinkamą sprendimų priėmimą ir visuomenės informavimą apie viešojo sektoriaus subjektų, jų grupių, tarp jų valstybės ir savivaldybių, veiklą ir veiklos rezultatus, finansinę būklę, išteklių naudojimą ir paskirstymą.
2. Šis įstatymas nustato visuomenei skelbiamų viešojo sektoriaus subjektų ataskaitų rinkinių sudėties, finansinėse, biudžeto vykdymo, veiklos ataskaitose teikiamos informacijos, ataskaitų rinkinių, tarp jų ir pagrindinių rezultatų valstybės veiklos srityse ataskaitos, bei Valstybės pažangos strategijos ataskaitos rengimo reikalavimus ir atsakomybę už jų parengimą, pateikimą ir paskelbimą.
3. Šis įstatymas taikomas viešojo sektoriaus subjektams, jų grupėms, tarp jų valstybei ir savivaldybėms.
4. Šio įstatymo 4 straipsnio 5 dalis ir 17 straipsnio 2 dalis taikomos valstybės valdomoms įmonėms, savivaldybių valdomoms įmonėms ir kitiems juridiniams asmenims, kurių dalyviai yra viešojo sektoriaus subjektai. Šio įstatymo 2 straipsnio 15 dalis, 13 straipsnio 2 dalis, 14 straipsnio 5 dalis, 15 straipsnio 2 dalis, 18 straipsnio 2 dalis ir 20 straipsnis taikomi valstybės valdomoms įmonėms, jeigu jos kitais įstatymais, kuriais įsteigti fondai, paskirtos fondų valdytojais. Šio įstatymo 17 straipsnio 5 dalies 3 punktas taikomas valstybės kontroliuojamiems pelno siekiantiems subjektams ir savivaldybės kontroliuojamiems pelno siekiantiems subjektams.
>>> 5. Išteklių fondų tvarkytojai, Lietuvos Respublikos investicijų įstatyme nurodytų fondų fondų arba finansinių priemonių, kai fondų fondas nesteigiamas, (toliau – fondų fondai) valdytojai, kurie nėra viešojo sektoriaus subjektai, tvarkydami išteklių fondo, fondų fondo apskaitą, turi tokias pačias pareigas pagal šį įstatymą kaip išteklių fondų tvarkytojai, fondų fondų valdytojai, kurie yra viešojo sektoriaus subjektai. Jeigu fondų fondų valdytojos yra tarptautinės finansų institucijos, fondų fondų valdytojų pareigas pagal šį įstatymą turi viešojo sektoriaus subjektai, iš kurių asignavimų pervedami piniginiai įnašai į fondų fondą.
6. Jeigu šiame įstatyme nenustatyta kitaip, fondų fondams šio įstatymo nuostatos mutatis mutandis taikomos kaip išteklių fondams.

### xb212417b213
Tool says: the same word twice.
Details: pasikartojantis žodis ar neįmanoma data | word: fondų

### xe110f66a3b4
Tool says: the same word twice.
Details: pasikartojantis žodis ar neįmanoma data | word: fondų

### xd4753d4deed
Tool says: the same word twice.
Details: pasikartojantis žodis ar neįmanoma data | word: fondų

### xb71d679980e
Tool says: the same word twice.
Details: pasikartojantis žodis ar neįmanoma data | word: fondų

---

## Lietuvos Respublikos mokesčių administravimo įstatymas
Citing article, whole:
42^2 straipsnis. Pridėtinės vertės mokesčio sąskaitų faktūrų duomenų pateikimas
>>> 1. Pridėtinės vertės mokesčio mokėtojai, kaip jie apibrėžti Pridėtinės vertės mokesčio įstatyme, mokesčių teisės aktų nustatyta tvarka privalantys tvarkyti gaunamų ir išrašomų pridėtinės vertės mokesčio sąskaitų faktūrų apskaitą, privalo pateikti Valstybinei mokesčių inspekcijai gaunamų ir išrašomų pridėtinės vertės mokesčio sąskaitų faktūrų registrų duomenis. Šių duomenų turinį nustato centrinis mokesčių administratorius.
2. Šio straipsnio 1 dalyje nurodyti duomenys pateikiami centrinio mokesčių administratoriaus nustatyta tvarka ir terminais.

### 96aa684e9421
Tool says: a term is said to be defined in a law that does not define it.
Details: Sąvoka „Pridėtinės vertės mokesčio mokėtojai“ apibrėžiama pagal  pridėtinės vertės mokesčio įstatymas, bet tarp ten apibrėžtų sąvokų tokios nerasta

---

## Lietuvos Respublikos akcinių bendrovių ir uždarųjų akcinių bendrovių obligacijų savininkų interesų gynimo įstatymas
Citing article, whole:
4 straipsnis. Obligacijų savininkų patikėtinis
1. Obligacijų savininkų patikėtinis atstovauja visiems tos pačios obligacijų emisijos obligacijų savininkams ir yra atskaitingas obligacijų savininkų susirinkimui.
2. Obligacijų savininkų patikėtinį skiria obligacijų emisiją išleidusios bendrovės vadovas. Obligacijų savininkų patikėtiniu gali būti skiriamas fizinis ar juridinis asmuo, atitinkantis šiame įstatyme nustatytus reikalavimus, taip pat šio straipsnio 5 dalyje nustatytas subjektas. Laikoma, kad juridinis asmuo atitinka šiame įstatyme nustatytus reikalavimus, kai juridinis asmuo raštu bendrovei ir, kai taikoma, obligacijų savininkams yra patvirtinęs, kad obligacijų savininkų patikėtinio – juridinio asmens vadovas, valdymo ir priežiūros organų nariai yra nepriekaištingos reputacijos ir kad šiam asmeniui teikiant obligacijų savininkų patikėtinio paslaugas atstovaujantis fizinis asmuo atitinka šiame įstatyme nustatytus reikalavimus, ir pateikęs tai patvirtinančius dokumentus, o jei obligacijų savininkų patikėtinio paslaugas teikti numatoma paskirti fizinį asmenį ar šio įstatymo 4 straipsnio 5 dalyje nustatytą subjektą, – kai atitinkamai šis fizinis asmuo ar šio įstatymo 4 straipsnio 5 dalyje nustatytas subjektas raštu bendrovei ir, kai taikoma, obligacijų savininkams yra pateikęs atitiktį šiame įstatyme nustatytiems reikalavimams patvirtinančius dokumentus. Bendrovė ir, kai taikoma, obligacijų savininkų įgaliotas asmuo, turėdami duomenų, keliančių pagrįstų abejonių dėl obligacijų savininkų patikėtinio paslaugas teikti ketinančio asmens atitikties šiame įstatyme nustatytiems reikalavimams, turi teisę motyvuotu rašytiniu prašymu kreiptis į teisėsaugos, kontrolės ir kitas institucijas, įstaigas ar įmones, kad šios pateiktų apie tokį asmenį jų turimą informaciją. Institucijos, įstaigos ir įmonės tokią informaciją turi pateikti ne vėliau kaip per 5 darbo dienas nuo prašymo pateikti tokią informaciją gavimo dienos, jeigu teisės aktuose nenustatyta kitaip.
3. Obligacijų savininkų patikėtinis – fizinis asmuo arba obligacijų savininkų patikėtiniui – juridiniam asmeniui atstovaujantis fizinis asmuo turi atitikti šiuos kvalifikacinius reikalavimus:
1) būti nepriekaištingos reputacijos;
2) turėti aukštąjį universitetinį ar jam prilygintą socialinių mokslų studijų srities teisės, ekonomikos, verslo, finansų ar vadybos studijų krypties išsilavinimą (bakalauro ir magistro kvalifikacinius laipsnius) ar teisininko profesinį kvalifikacinį laipsnį (vienpakopį teisinį universitetinį išsilavinimą);
3) turėti ne trumpesnį kaip trejų metų atestuoto auditoriaus (toliau – auditorius), finansų maklerio arba bankroto administratoriaus veiklos vykdymo (paslaugų teikimo) stažą per paskutinius penkerius metus.
4. Fizinis asmuo šio įstatymo tikslais laikomas esančiu nepriekaištingos reputacijos, jeigu jis nebuvo nuteistas už sunkų ar labai sunkų nusikaltimą, nepaisant to, ar išnyko teistumas, nebuvo nuteistas už kitą tyčinę nusikalstamą veiką, kol teistumas neišnykęs, nebuvo atleistas iš darbo, pareigų už profesinės ar tarnybinės veiklos pažeidimus ir (ar) netekęs teisės verstis atitinkama veikla už įstatymuose keliamo nepriekaištingos reputacijos reikalavimo neatitikimą ar etikos normų pažeidimą, nepiktnaudžiauja psichotropinėmis, narkotinėmis, toksinėmis medžiagomis ar alkoholiu.
5. Obligacijų savininkų patikėtiniais gali būti ir kitoje valstybėje narėje įsteigti ar besinaudojantys Europos Sąjungos teisės aktų jiems suteiktomis įsidarbinimo ar vertimosi savarankiška veikla Europos Sąjungos valstybėse narėse teisėmis subjektai, turintys teisę verstis analogiška nurodytai šiame įstatyme obligacijų savininkų patikėtinio paslaugų teikimo veikla.
6. Obligacijų emisiją išleidusi bendrovė negali būti tos obligacijų emisijos obligacijų savininkų patikėtine. Obligacijų savininkų patikėtiniu taip pat negali būti:
1) viešosios apyvartos tarpininkas, su kuriuo bendrovė yra sudariusi sutartį dėl obligacijų platinimo;
2) šią obligacijų emisiją išleidusios bendrovės dukterinė įmonė, taip pat asmuo, kai obligacijų emisiją išleidusi bendrovė yra šio asmens dukterinė įmonė;
3) obligacijų emisiją išleidusios bendrovės vienasmenio valdymo organo, kolegialaus valdymo organo ar kolegialaus priežiūros organo narys ar šių organų nario sutuoktinis, giminystės (tiesiosios aukštutinės ir tiesiosios žemutinės linijos giminaičiai, tikri ir netikri broliai ir seserys, įtėviai ir įvaikiai), svainystės ar partnerystės ryšiais su šios bendrovės vienasmenio valdymo organo, kolegialaus valdymo organo ar kolegialaus priežiūros organo nariu susijęs asmuo;
4) audito įmonė ar auditorius, su kuria (kuriuo) bendrovė yra arba per pastaruosius vienus metus buvo sudariusi sutartį dėl paslaugų teikimo;
5) finansų makleris, kuris profesinę veiklą vykdo sudaręs sutartį su šios dalies 1 punkte nurodytu juridiniu asmeniu.
7. Obligacijų savininkų patikėtinis veikia vadovaudamasis šiuo įstatymu ir civiline (paslaugų) sutartimi su bendrove (toliau – sutartis dėl obligacijų savininkų interesų gynimo). Sutartį dėl obligacijų savininkų interesų gynimo bendrovė su obligacijų savininkų patikėtiniu, atitinkančiu šiame įstatyme nustatytus kvalifikacinius reikalavimus, turi sudaryti prieš išleisdama obligacijas. Sutartį dėl obligacijų savininkų interesų gynimo su obligacijų savininkų patikėtiniu sudaro ir ją nutraukia bendrovės vadovas. Santykiai tarp obligacijų savininkų patikėtinio ir bendrovės sutartimi dėl obligacijų savininkų interesų gynimo reguliuojami tiek, kiek jų nereguliuoja šis įstatymas.
8. Sutartis dėl obligacijų savininkų interesų gynimo pasibaigia:
1) kai bendrovė tinkamai įvykdo visus įsipareigojimus obligacijų savininkų naudai;
2) kai auditorius, finansų makleris ar bankroto administratorius netenka teisės teikti atitinkamas paslaugas arba šio straipsnio 5 dalyje nurodyti subjektai netenka teisės verstis analogiška nurodytai šiame įstatyme obligacijų savininkų patikėtinio paslaugų teikimo veikla, arba obligacijų savininkų patikėtinis – juridinis asmuo įgyja bankrutuojančio ar likviduojamo juridinio asmens teisinį statusą;
3) kitais sutartyje dėl obligacijų savininkų interesų gynimo nustatytais atvejais;
>>> 4) kitais šiame įstatyme, Lietuvos Respublikos civiliniame kodekse, Lietuvos Respublikos įmonių bankroto įstatyme nustatytais atvejais.
9. Informacija apie obligacijų savininkų patikėtinį ir sutarties dėl obligacijų savininkų interesų gynimo su juo sudarymą paskelbiama bendrovės interneto svetainėje ne vėliau kaip kitą darbo dieną po šios sutarties sudarymo dienos, o jei bendrovė jos neturi, – ne vėliau kaip per 3 darbo dienas po šios sutarties sudarymo dienos Juridinių asmenų registro tvarkytojo leidžiamame elektroniniame leidinyje viešiems pranešimams skelbti.“

### 554cc865df97
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2020-01-01: Lietuvos Respublikos įmonių bankroto įstatymas
Register: the cited law is not in force since 2020-01-01.
