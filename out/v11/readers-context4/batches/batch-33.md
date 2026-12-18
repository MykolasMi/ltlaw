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

## Lietuvos Respublikos vidaus tarnybos statuto patvirtinimo įstatymas
Citing article, whole:
56 straipsnis. Vidaus tarnybos stažas ir priedas už tarnybos Lietuvos valstybei stažą
>>> 1. Pareigūno vidaus tarnybos stažas skaičiuojamas tarnybos pradžia laikant jo priėmimo į vidaus tarnybą datą ir į vidaus tarnybos stažą papildomai įskaitant (taip pat ir laikotarpius, buvusius iki 1990 m. kovo 11 d.):
1) faktinį tarnybos vidaus reikalų, krašto apsaugos, valstybės saugumo, prokuratūros sistemose, Lietuvos Respublikos specialiųjų tyrimų tarnyboje, Lietuvos Respublikos vadovybės apsaugos tarnyboje, Kalėjimų departamente prie Lietuvos Respublikos teisingumo ministerijos (toliau – Kalėjimų departamentas), jam pavaldžiose įstaigose ir valstybės įmonėse ir Lietuvos Respublikos muitinėje laiką nuo paskyrimo į pareigūno pareigas ar kario statuso įgijimo dienos;
2) darbo įstaigose ir organizacijose laiką, jeigu pareigūnas buvo nusiųstas dirbti į jas būdamas įtrauktas į Lietuvos Respublikos vidaus reikalų ministerijos, Valstybės saugumo departamento ar Lietuvos Respublikos krašto apsaugos ministerijos kadrų rezervą ar Specialiųjų tyrimų tarnybos personalo rezervą;
3) nuteisto pareigūno ar kario bausmės atlikimo laiką, jeigu vėliau jis išteisintas;
4) faktinį tarnybos kitų valstybių ginkluotosiose pajėgose, pasienio tarnyboje, vidaus reikalų ir kitose tarnybose (išskyrus tarnybą naikintojų būriuose ir batalionuose) laiką – Vyriausybės nustatyta tvarka;
5) darbo policijoje (milicijoje), Valstybės sienos apsaugos tarnyboje, vidaus tarnybos, valstybės saugumo, krašto apsaugos ir prokuratūros sistemose, Kalėjimų departamente ir jam pavaldžiose įstaigose ir valstybės įmonėse laiką darbo sutarties pagrindais, jeigu vėliau tos pareigos priskirtos pareigūno pareigoms;
6) darbo laiką, dirbtą profesionaliosios priešgaisrinės apsaugos padalinio vadovu, operatyviniu budėtoju, profilaktikos instruktoriumi, sargybos viršininku, skyrininku, ugniagesiu (gaisrininku), vairuotoju, dispečeriu, dujų ir dūmų apsaugos tarnybos meistru (priešdūminės ir priešdujinės tarnybos meistru) darbo sutarties pagrindais, jeigu vėliau šis darbuotojas buvo paskirtas statutiniu priešgaisrinės apsaugos pareigūnu;
>>> 7) vieną tarnybos ar darbo dieną Lietuvos Respublikos krašto apsaugos departamento struktūriniuose padaliniuose nuo 1990 m. balandžio 25 d. iki 1991 m. rugpjūčio 23 d., Valstybės saugumo departamento prie Lietuvos Respublikos Vyriausybės sistemoje nuo 1990 m. kovo 26 d. iki 1991 m. rugpjūčio 23 d. ir Lietuvos Respublikos Aukščiausiosios Tarybos Apsaugos skyriuje nuo 1990 m. birželio 8 d. iki 1991 m. rugpjūčio 23 d. – kaip tris tarnybos dienas;
>>> 8) pareigūnui, pradėjusiam tarnauti ar dirbti Lietuvos Respublikos krašto apsaugos sistemoje, ir asmeniui, pradėjusiam tarnauti ar dirbti Lietuvos Respublikos Aukščiausiosios Tarybos Apsaugos skyriuje iki 1991 m. gruodžio 31 d., taip pat Valstybės saugumo departamente prie Lietuvos Respublikos Vyriausybės nuo 1990 m. kovo 26 d. iki 1991 m. gruodžio 2 d. ir Lietuvos Respublikos nacionalinio saugumo tarnyboje nuo 1991 m. gruodžio 2 d. iki 1991 m. gruodžio 31 d., – 80 procentų iki šio laiko turėto darbo stažo;
9) mokymosi statutinėse profesinio mokymo įstaigose, aukštosiose, specialiosiose vidurinėse, aukštesniosiose Lietuvos Respublikos policijos (vidaus reikalų), saugumo ir karo mokyklose laiką; mokymosi tokiose pat kitų valstybių mokyklose laikas gali būti įskaitomas į vidaus tarnybos stažą Vyriausybės nustatyta tvarka; į vidaus tarnybos stažą taip pat įskaitoma pusė mokymosi kitose aukštosiose mokyklose laiko, jeigu jas baigę asmenys per 3 mėnesius raštu yra pareiškę valią stoti į vidaus tarnybą, pailginant šį 3 mėnesių laikotarpį ligos, nėštumo ir gimdymo bei tėvystės atostogų, taip pat būtinosios tarnybos kariuomenėje ar dalyvavimo kariniuose mokymuose trukme;
10) pareigūno laikinojo nedarbingumo laiką, kasmetinių, papildomų, nėštumo ir gimdymo, tėvystės, vaiko priežiūros, mokymosi, persikėlimo, nemokamų ir kitų atostogų laiką, priverstinės pravaikštos dėl neteisėto atleidimo iš pareigų laiką, taip pat buvimo Vidaus reikalų ministerijos personalo žinioje laiką;
11) vieną tarnybos dieną tarptautinių organizacijų misijose: Vyriausybės ar Lietuvos Respublikos asmenų delegavimo į tarptautines ir Europos Sąjungos institucijas ar užsienio valstybių institucijas įstatyme nurodytos deleguojančios institucijos siuntimu taikos įvedimo misijose – kaip 3 dienas, taikos palaikymo misijose ir patarėjų bei stebėtojų misijose – kaip 2 dienas;
12) pareigūno perkėlimo į karjeros valstybės tarnautojo pareigas tarnybinio būtinumo atveju laikotarpį;
13) Statuto 47 straipsnio 7 dalyje nurodytą laikotarpį;
14) pareigūno dalyvavimo Statuto 53 straipsnio 5 dalyje nurodytuose projektuose laiką.
2. Priedo už tarnybos Lietuvos valstybei stažą dydis yra 1 procentas pareiginės algos už kiekvienus metus, įskaičiuojamus į pagal šio straipsnio 1 dalyje nustatytą vidaus tarnybos stažą, į jį papildomai įskaitant Valstybės tarnybos įstatyme nustatytą valstybės tarnautojo tarnybos stažą. Priedas už tarnybos Lietuvos valstybei stažą negali viršyti 20 procentų pareiginės algos.

### xac46844f855
Tool says: a time limit has passed.
Details: terminas 1990-03-11 ankstesnis už priėmimo datą 2003-04-29 | limit: 1990-03-11, adopted: 2003-04-29
Adopted / register number of the citing law: Lietuvos Respublikos vidaus tarnybos statuto patvirtinimo įstatymas

### xa74846c7faa
Tool says: a time limit has passed.
Details: terminas 1991-08-23 ankstesnis už priėmimo datą 2003-04-29 | limit: 1991-08-23, adopted: 2003-04-29
Adopted / register number of the citing law: Lietuvos Respublikos vidaus tarnybos statuto patvirtinimo įstatymas

### x9c20fed061d
Tool says: a time limit has passed.
Details: terminas 1991-08-23 ankstesnis už priėmimo datą 2003-04-29 | limit: 1991-08-23, adopted: 2003-04-29
Adopted / register number of the citing law: Lietuvos Respublikos vidaus tarnybos statuto patvirtinimo įstatymas

### x327b9e41764
Tool says: a time limit has passed.
Details: terminas 1991-08-23 ankstesnis už priėmimo datą 2003-04-29 | limit: 1991-08-23, adopted: 2003-04-29
Adopted / register number of the citing law: Lietuvos Respublikos vidaus tarnybos statuto patvirtinimo įstatymas

### xc9efa242467
Tool says: a time limit has passed.
Details: terminas 1991-12-31 ankstesnis už priėmimo datą 2003-04-29 | limit: 1991-12-31, adopted: 2003-04-29
Adopted / register number of the citing law: Lietuvos Respublikos vidaus tarnybos statuto patvirtinimo įstatymas

### xbd50867c5d8
Tool says: a time limit has passed.
Details: terminas 1991-12-02 ankstesnis už priėmimo datą 2003-04-29 | limit: 1991-12-02, adopted: 2003-04-29
Adopted / register number of the citing law: Lietuvos Respublikos vidaus tarnybos statuto patvirtinimo įstatymas

### xfe39792437c
Tool says: a time limit has passed.
Details: terminas 1991-12-31 ankstesnis už priėmimo datą 2003-04-29 | limit: 1991-12-31, adopted: 2003-04-29
Adopted / register number of the citing law: Lietuvos Respublikos vidaus tarnybos statuto patvirtinimo įstatymas

---

## LIETUVOS RESPUBLIKOS VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO NR. I-549 PAKEITIMO ĮSTATYMO NR. XII-2512 1 IR 3 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Citing article, whole:
30 straipsnis. 1 straipsnyje išdėstyto Lietuvos Respublikos socialinio draudimo pensijų įstatymo 2 priedo pakeitimas
¶1 Pakeisti 1 straipsnyje išdėstyto Lietuvos Respublikos socialinio draudimo pensijų įstatymo 2 priedo 2 punktą ir jį išdėstyti taip:
>>> ¶2 „2. Asmens stažui prilyginami iki 1994 m. gruodžio 31 d. buvę šie laikotarpiai:
2.1. asmenų, apdraustų valstybiniu socialiniu draudimu pagal Valstybinio socialinio draudimo įstatymą, valstybinio socialinio draudimo laikotarpiai;
2.2. asmenų, savanoriškai apsidraudusių valstybiniu savanoriškuoju pensijų draudimu valstybinio socialinio draudimo įstaigose, draudimo įmokų mokėjimo laikas;
2.3. apdraustų (dirbančių) asmenų, nurodytų šio priedo 2.1 papunktyje, socialinio draudimo ligos (laikinojo nedarbingumo), motinystės (nėštumo ir gimdymo) ir vaiko priežiūros pašalpų gavimo laikas;
2.4. mokymosi laikas aspirantūroje, doktorantūroje, klinikinėje ordinatūroje (rezidentūroje) ir internatūroje;
>>> 2.5. faktinis karinės, pasienio ir vidaus reikalų tarnybos laikas (išskyrus tarnybą naikintojų ir liaudies gynėjų būriuose ir batalionuose), būtinosios karinės tarnybos sovietinėje armijoje laikas, taip pat operatyvinės veiklos slaptųjų dalyvių, su kuriais buvo sudarytos rašytinės slapto bendradarbiavimo sutartys, slapto bendradarbiavimo laikotarpiai, kuriais pagal šias sutartis buvo mokamas atlygis (išskyrus bendradarbiavimą su institucijomis, kurios Lietuvos Respublikos Vyriausybės nutarimu yra pripažintos 1939–1990 metų okupacijų represinėmis struktūromis ir tarnybomis), su sąlyga, kad šie asmenys ir po 1990 m. kovo 11 d. tęsė bendradarbiavimą su Lietuvos Respublikos operatyvinės veiklos (kriminalinės žvalgybos) subjektais (remiantis tai patvirtinančiais pastarųjų subjektų (jų teisių ir pareigų perėmėjų) dokumentais ar jų pateiktais duomenimis). Į faktinį karinės, pasienio ir vidaus reikalų tarnybos laiką neįskaitomas laikas, kuriuo šie asmenys buvo aukštųjų ir (ar) specialiųjų vidaus reikalų, saugumo, karo ir kitų mokyklų kursantais, klausytojais. Tarnybos SSRS ginkluotosiose pajėgose, pasienio ir vidaus reikalų tarnybose laikas stažui prilyginamas iki 1990 m. kovo 11 d.;
2.6. perėjusių tarnauti Lietuvos Respublikai SSRS valstybės saugumo pareigūnų tarnybos laikotarpiai. Į šį tarnybos laiką neįskaitomas laikas, kuriuo šie asmenys buvo aukštųjų ir (ar) specialiųjų saugumo, karo, vidaus reikalų ir kitų mokyklų kursantais, klausytojais;
2.7. reabilituotų politinių kalinių ir tremtinių (gimusių tremtyje ir kartu su jais buvusių nepilnamečių vaikų) kalinimo ir tremties faktinis laikas, jei šis laikas neįskaitytas pagal šio priedo 1 punktą;
2.8. asmenų, išvežtų Antrojo pasaulinio karo metais priverstiniams darbams už buvusios SSRS teritorijos ribų, darbo laikas, taip pat buvimo getuose, koncentracijos ar kitokio tipo prievartinėse stovyklose Antrojo pasaulinio karo metais laikas;
2.9. ginkluoto pasipriešinimo (rezistencijos) dalyvių – karių savanorių faktinis laikas, išbūtas laisvės kovotojų struktūrose, jei šis laikas neįskaitytas kitaip;
2.10. valstybinių socialinio draudimo invalidumo pensijų gavimo laikas;
2.11. motinoms – vaikų invalidų, nesukakusių 16 metų, auginimo ir slaugos namuose laikas;
2.12. šeimos nariams – I grupės invalido slaugos namuose laikas;
2.13. būtinosios karo tarnybos Lietuvos kariuomenėje, Lietuvos Respublikos vidaus reikalų ministerijos vidaus tarnybos daliniuose ir Valstybės sienos apsaugos tarnyboje laikas;
2.14. visų tradicinių Lietuvoje bažnyčių ir religinių organizacijų dvasininkų tarnybos laikas.“

### x98fa239c88b
Tool says: a time limit has passed.
Details: terminas 1994-12-31 ankstesnis už priėmimo datą 2017-12-12 | limit: 1994-12-31, adopted: 2017-12-12
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO NR. I-549 PAKEITIMO ĮSTATYMO NR. XII-2512 1 IR 3 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

### x796ba7d7154
Tool says: a time limit has passed.
Details: terminas 1990-03-11 ankstesnis už priėmimo datą 2017-12-12 | limit: 1990-03-11, adopted: 2017-12-12
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO NR. I-549 PAKEITIMO ĮSTATYMO NR. XII-2512 1 IR 3 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

---

## LIETUVOS RESPUBLIKOS VAIKO TEISIŲ APSAUGOS PAGRINDŲ ĮSTATYMO NR. I-1234 2, 3, 4, 9, 12, 14, 29, 30, 31, 32, 33, 34, 35, 36, 37, 41, 42, 43, 49, 50 STRAIPSNIŲ PA
Citing article, whole:
23 straipsnis. 41 straipsnio pakeitimas
Pakeisti 41 straipsnį ir jį išdėstyti taip:
„41 straipsnis. Atvejo vadybininkas ir jo sudaromas pagalbos planas
>>> 1. Atvejo vadybininku skiriamas fizinis asmuo, įgijęs aukštąjį socialinio darbo (profesinio bakalauro, bakalauro, magistro) kvalifikacinį laipsnį ar iki 2014 m. gruodžio 31 d. įgijęs kitą kvalifikacinį laipsnį (profesinio bakalauro, bakalauro, magistro) ir socialinio darbuotojo kvalifikaciją, ar iki 2014 m. gruodžio 31 d. įgijęs kitą kvalifikacinį laipsnį (profesinio bakalauro, bakalauro, magistro), ar įgijęs socialinės pedagogikos (bakalauro, magistro) kvalifikacinį laipsnį ir turintis ne mažesnę kaip vienų metų darbo su šeima ar vaikais ar savanorystės patirtį ir atitinkantis kituose teisės aktuose jam nustatytus reikalavimus.
2. Atvejo vadybininkas įvertina vaiko ir šeimos poreikius bei jos aplinką, telkia bendruomenės narius ir specialistus reikalingai pagalbai teikti bei koordinuoja pagalbos vaikui ir šeimai procesą. Atvejo vadybininkas padeda rasti šeimai geriausią problemų sprendimo būdą, sudaro sąlygas šeimai spręsti problemas, nuolat stebi ir koreguoja intensyvaus prevencinio ir socialinio darbo procesus.
3. Kai yra tarnybinis būtinumas, atvejo vadybininkas turi teisę neatlygintinai gauti išvadas iš sveikatos priežiūros įstaigos, kurioje yra priregistruotas vaikas, dėl vaikui suteiktų ir reikalingų suteikti sveikatos priežiūros paslaugų ir (ar) išvadas dėl vaiko atstovų pagal įstatymą sveikatos būklės iš sveikatos priežiūros įstaigos, kurioje jie yra priregistruoti, asmens sveikatos priežiūros įstaigos darbuotojams nurodant, ar jų sveikatos būklė leidžia pasirūpinti vaiku. Taip pat atvejo vadybininkas turi teisę neatlygintinai gauti informaciją iš valstybės ir savivaldybių institucijų, nevyriausybinių organizacijų ar kitų juridinių asmenų apie vaikui ar šeimai jų teikiamas socialines paslaugas arba švietimą. Kai atvejo vadybininkas renka bet kokius su vaiku ar jo šeima susijusius duomenis, vaiko tėvai ar kiti atstovai pagal įstatymą informuojami apie asmens duomenų rinkimą, išskyrus atvejus, kai toks informacijos pateikimas prieštarauja vaiko interesams arba nėra įmanomas dėl kitų objektyvių priežasčių.
4. Pagalbos planą, pasitelkiant vaiko tėvus ar kitus jo atstovus pagal įstatymą, sudaro atvejo vadybos procese dalyvaujantys specialistai ne ilgesniam kaip 12 mėnesių laikotarpiui. Atvejo vadybininkas koordinuoja ir užtikrina pagalbos plano įgyvendinimą. Pagalbos plane nustatytų institucijų specialistai privalo dalyvauti įgyvendinant pagalbos plane nurodytus veiksmus ir priemones.
5. Teikiamų paslaugų trukmę nustato atvejo vadybininkas, atsižvelgdamas į atvejo vadybos procese dalyvaujančių specialistų rekomendacijas.
6. Vaiko tėvai ar kiti jo atstovai pagal įstatymą turi teisę kreiptis į savo gyvenamosios vietos savivaldybės administracijos direktorių dėl pagalbos plano sudarymo pagrįstumo.“

### x1baabf86075
Tool says: a time limit has passed.
Details: terminas 2014-12-31 ankstesnis už priėmimo datą 2019-04-11 | limit: 2014-12-31, adopted: 2019-04-11
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS VAIKO TEISIŲ APSAUGOS PAGRINDŲ ĮSTATYMO NR. I-1234 2, 3, 4, 9, 12, 14, 29, 30, 31, 32, 33, 34, 35, 36, 37, 41, 42, 43, 49, 50 STRAIPSNIŲ PAKEITIMO, ĮSTATYMO PAPILDYMO 36^1, 36^2, 

### xeda7128f8e0
Tool says: a time limit has passed.
Details: terminas 2014-12-31 ankstesnis už priėmimo datą 2019-04-11 | limit: 2014-12-31, adopted: 2019-04-11
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS VAIKO TEISIŲ APSAUGOS PAGRINDŲ ĮSTATYMO NR. I-1234 2, 3, 4, 9, 12, 14, 29, 30, 31, 32, 33, 34, 35, 36, 37, 41, 42, 43, 49, 50 STRAIPSNIŲ PAKEITIMO, ĮSTATYMO PAPILDYMO 36^1, 36^2, 

---

## Dėl Lietuvos Respublikos 1995 metų valstybės biudžeto ir atskaitymų į savivaldybių biudžetus normatyvų bei dotacijų patvirtinimo
Citing article, whole:
8 straipsnis
¶1 Nustatyti, kad už skolintus iš Lietuvos banko kredito
>>> ¶2 išteklius, iki 1993 m. vasario 1 d. panaudotus gyvenamiesiems
¶3 namams, butams statyti lengvatinėmis sąlygomis, kredituojantys
¶4 bankai palūkanų Lietuvos bankui nemoka. Už Lietuvos banko
¶5 paskolintus kredito išteklius gyvenamiesiems namams, butams
¶6 statyti lengvatinėmis sąlygomis kredituojantiems bankams
¶7 nustatoma maržos dydžio palūkanų norma, neviršijanti 5 procentų
¶8 metinių palūkanų.

### xb7303545766
Tool says: a time limit has passed.
Details: terminas 1993-02-01 ankstesnis už priėmimo datą 1994-12-15 | limit: 1993-02-01, adopted: 1994-12-15
Adopted / register number of the citing law: Dėl Lietuvos Respublikos 1995 metų valstybės biudžeto ir atskaitymų į savivaldybių biudžetus normatyvų bei dotacijų patvirtinimo

---

## Lietuvos Respublikos aplinkos apsaugos įstatymas
Citing article, long: the part in question whole, the rest shortened:
1 straipsnis. Pagrindinės sąvokos
¶1 Šiame įstatyme:
1) aplinka – gamtoje funkcionuojanti tarpusavyje susijusių elementų (žemės paviršiaus ir gelmių, oro, vandens, dirvožemio, augalų, gyvūnų, organinių ir neorganinių medžia […]
2) aplinkos apsauga – aplinkos saugojimas nuo fizinio, cheminio, biologinio ir kitokio poveikio ar pasekmių, atsirandančių įgyvendinant planus ir programas, vykdant ūkinę […]
3) gamtos ištekliai – gyvosios ar negyvosios gamtos elementai (augalija, gyvūnija, įskaitant ir buveines, vanduo, žemė (jos paviršius ir gelmės), kuriuos žmogus naudoja a […]
4) ekosistema – funkcinė gyvųjų ir negyvųjų aplinkos elementų, kuriuos jungia tarpusavio ryšiai, medžiagų apykaitos bei energijos pasikeitimo procesai, sistema;
5) aplinkos apsaugos normatyvas – nustatyta tvarka įteisinta ūkinės ar kitos veiklos poveikio aplinkai leistinumo skaitmeninė ar loginė išraiška;
6) aplinkos apsaugos standartas – nustatyta tvarka parengtas ir patvirtintas normatyvinis dokumentas, kuriame nustatomos bendro ir daugkartinio naudojimo aplinkos apsaugo […]
7) gamtos išteklių limitavimas – gamtos išteklių naudojimo normų nustatymas atsižvelgiant į turimus duomenis apie gamtos išteklių kiekį, jų atsinaujinimą ir išsaugojimą a […]
8) kenksmingas (neigiamas) poveikis aplinkai – ekosistemos ar jos elementų natūralių funkcijų susilpnėjimas arba netekimas;
9) aplinkos stebėsena (monitoringas) – sistemingas aplinkos bei jos elementų būklės ir kitimo stebėjimas, antropogeninio poveikio įvertinimas ir prognozė;
10) neteko galios;
11) informacija apie aplinką – bet kokia rašytinė, vaizdo, garso, elektroninė ar kitokia materialia forma saugoma informacija apie: aplinkos elementų būklę, kraštovaizdį  […]
12) ūkinė veikla – ūkinė ir kitokia veikla;
13) pavojingos medžiagos – nuodingosios, kenksmingos, degiosios, sprogstamosios, koroziją sukeliančios ir kitos medžiagos, galinčios pakenkti žmogui ir aplinkoje vykstant […]
14) teršimas – medžiagų, mišinių, organizmų ir mikroorganizmų ar jų junginių (toliau – teršalų) išmetimas (išleidimas, paskleidimas) į aplinką kaip žmonių veiklos rezulta […]
15) genetiškai modifikuotas organizmas – suprantama taip, kaip apibrėžta Lietuvos Respublikos genetiškai modifikuotų organizmų įstatyme;
16) pasekmės ar poveikis aplinkai – tokios pasekmės ar poveikis (fizinis, cheminis ir kt.) aplinkai, dėl kurių įvyksta ar gali įvykti reikšmingi ekosistemos ar jos elemen […]
17) strateginis pasekmių aplinkai vertinimas – tam tikrų planų ir programų įgyvendinimo galimų pasekmių aplinkai nustatymo, apibūdinimo ir vertinimo procesas, kurio metu  […]
18) planai ir programos – planavimo dokumentai, apibrėžti Lietuvos Respublikos strateginio valdymo įstatyme, Lietuvos Respublikos teritorijų planavimo įstatyme, Lietuvos  […]
19) aplinkos atkūrimo priemonės – bet kurie veiksmai, įskaitant žalą sumažinančias bei laikinąsias priemones, kuriomis nustatyta tvarka atkuriama iki pradinės būklės paže […]
20) žalos aplinkai prevencijos priemonės – bet kurios priemonės, taikomos reaguojant į įvykį, veikimą ar neveikimą, dėl kurio iškyla neišvengiama (reali) žalos aplinkai g […]
21) žala aplinkai – tiesiogiai ar netiesiogiai atsiradęs neigiamas aplinkos ar jos elementų (žemės paviršiaus ir gelmių, oro, vandens, augalų, gyvūnų, kitų gyvųjų organiz […]
22) suinteresuota visuomenė – vienas arba daugiau fizinių ar juridinių asmenų, kuriems daro arba gali daryti poveikį sprendimai, veiksmai ar neveikimas aplinkos ir jos ap […]
23) taršos integruotos prevencijos ir kontrolės leidimas – rašytinis dokumentas, kuriame, siekiant išvengti pramoninės veiklos sukeliamos taršos, ją sumažinti ar pašalint […]
24) taršos leidimas – rašytinis dokumentas, kuriuo suteikiama teisė eksploatuoti visą įrenginį, atitinkantį aplinkos ministro patvirtintose Taršos leidimų išdavimo, pakei […]
25) aplinkos kokybės norma – teisės aktuose nustatyti reikalavimai, kuriuos konkrečiu laikotarpiu turi atitikti aplinka arba konkreti jos dalis;
26) teršalų grupė – suprantama, kaip nurodyta Lietuvos Respublikos mokesčio už aplinkos teršimą įstatyme;
27) prioritetinės medžiagos – suprantama, kaip apibrėžta Lietuvos Respublikos vandens įstatyme;
29) Neteko galios nuo 2026-01-13
30) vandens telkinių naudojimas vandeniui išgauti neturint tam teisės – vandens telkinių naudojimas neturint taršos integruotos prevencijos ir kontrolės leidimo, taršos l […]
31) atliekų surinkimas, vežimas, laikymas, apdorojimas, įvežimas, importas į Lietuvos Respublikos teritoriją, išvežimas, eksportas iš Lietuvos Respublikos teritorijos ar  […]
32) neišvengiama (reali) žalos aplinkai grėsmė – pakankama (reali) tikimybė, kad artimoje ateityje bus padaryta žala aplinkai;
33) radiologinis aplinkos monitoringas – suprantama, kaip apibrėžta Lietuvos Respublikos aplinkos monitoringo įstatyme;
34) gamtinis karkasas – vientisas gamtinio ekologinio kompensavimo teritorijų tinklas, užtikrinantis ekologinę kraštovaizdžio pusiausvyrą, gamtinius ryšius tarp saugomų t […]
35) žalioji infrastruktūra – gamtiniai, pusiau gamtiniai elementai, technologinės inžinerinės sistemos ir įrenginiai, kitos priemonės, kurių sandara ir funkcionavimas gri […]
36) ekologinis tinklas – gamtinio karkaso dalis, jungianti didžiausią bioekologinę svarbą turinčias buveines, jų aplinką bei gyvūnų ir augalų migracijos koridorius;
37) aplinkos apsaugos kontrolė – įstatymais įgaliotų viešojo administravimo subjektų veikla, kuria siekiama užtikrinti fizinių ir juridinių asmenų veiklos aplinkos apsaug […]
38) kitos šiame įstatyme vartojamos sąvokos suprantamos taip, kaip apibrėžiamos Reglamente (ES) 2023/956, Reglamente (ES) 2023/1115, Reglamente (ES) 2023/1542, Reglamente […]

### 1b093fd212fd
Tool says: a number is skipped.
Details: 
Adopted / register number of the citing law: Lietuvos Respublikos aplinkos apsaugos įstatymas

---

## LIETUVOS RESPUBLIKOS PINIGINĖS SOCIALINĖS PARAMOS NEPASITURINTIEMS GYVENTOJAMS ĮSTATYMO NR. IX-1675 2, 4, 7, 8, 10, 14, 15, 16, 17, 18, 19, 23, 25, 26 STRAIPSNI
Citing article, long: the part in question whole, the rest shortened:
5 straipsnis. 8 straipsnio pakeitimas
Pakeisti 8 straipsnį ir jį išdėstyti taip:
„8 straipsnis. Sąlygos teisei į piniginę socialinę paramą nustatyti
1. Bendrai gyvenantys asmenys arba vienas gyvenantis asmuo turi teisę į piniginę socialinę paramą, jeigu atitinka bent vieną iš šių sąlygų:
1) vyresni kaip 18 metų asmenys dirba pagal darbo sutartį arba darbo santykiams prilygintų teisinių santykių pagrindu (įskaitant laikinojo nedarbingumo, prastovų ne dėl d […]
>>> 2) asmenys yra pripažinti netekusiais 60 procentų ar daugiau dalyvumo (iki 2023 m. gruodžio 31 d. – darbingumo) ir gauna bet kokios rūšies pensiją, pensijų išmokas ir (ar) šalpos išmokas, išskyrus našlių ar našlaičių pensijas, arba yra kreipęsi dėl bet kokios rūšies pensijos, pensijų išmokų ir (ar) šalpos išmokų skyrimo, bet jos dar nėra paskirtos ar paskirtos, bet neišmokėtos, taip pat asmenims paskirta kompensacija už ypatingas darbo sąlygas;
3) asmenys yra sukakę Lietuvos Respublikos socialinio draudimo pensijų įstatyme nustatytą socialinio draudimo senatvės pensijos amžių ir gauna bet kokios rūšies pensiją,  […]
4) asmenys yra įsiregistravę Užimtumo tarnyboje prie Lietuvos Respublikos socialinės apsaugos ir darbo ministerijos (toliau – Užimtumo tarnyba) ar kitos valstybės valstyb […]
5) asmenys mokosi pagal bendrojo ugdymo programą ar pagal formaliojo profesinio mokymo programą ar jos modulį arba studijuoja aukštojoje mokykloje (išskyrus klausytojus)  […]
>>> 6) vienas iš bendrai gyvenančių asmenų arba vienas gyvenantis asmuo slaugo ar prižiūri asmenį (asmenis), savo ar kito bendrai gyvenančio asmens vaiką (įvaikį) ar vaikus (įvaikius) arba vaiką (vaikus), kuriam (kuriems) įstatymų nustatyta tvarka nustatyta globa ar rūpyba šeimoje, jeigu jiems mokama individualios pagalbos teikimo išlaidų kompensacija (iki 2023 m. gruodžio 31 d. – slaugos ar priežiūros (pagalbos) išlaidų tikslinės kompensacijos) arba jeigu jis įstatymų nustatyta tvarka paskirtas fizinio asmens (fizinių asmenų), pripažinto (pripažintų) neveiksniu (neveiksniais) tam tikroje srityje, arba vaiko (vaikų), kuriam (kuriems) įstatymų nustatyta tvarka nustatyta globa šeimoje, globėju, ar asmens (asmenų) arba vaiko (vaikų), kuriam (kuriems) įstatymų nustatyta tvarka nustatyta rūpyba šeimoje, rūpintoju;
7) asmuo ne trumpiau kaip vieną mėnesį gydosi stacionarinėje asmens sveikatos priežiūros įstaigoje, teikiančioje sveikatos priežiūros paslaugas, išskyrus atvejus, kai asm […]
8) yra nėščia moteris, kuriai likę ne daugiau kaip 70 kalendorinių dienų iki numatomos gimdymo datos;
9) vienas iš tėvų ar globėjų augina: vaiką (įvaikį) ar vaikus (įvaikius) iki 3 metų; pagal gydytojų rekomendaciją nelankantį švietimo įstaigos vaiką (įvaikį) ar vaikus (į […]
10) turimas vienintelis iš tėvų ar globėjų arba vienas iš tėvų ar globėjų, kai kitas dėl ligos, negalios, bausmės atlikimo ir kitų svarbių priežasčių negali prižiūrėti va […]
11) vaikas (įvaikis) ar vaikai (įvaikiai) nuo 16 iki 18 metų: mokosi; dirba arba yra įsiregistravęs (įsiregistravę) Užimtumo tarnyboje ar kitos valstybės valstybinėje įda […]
12) vienas iš senelių arba buvęs vienas iš vaiko tėvų nuolatinių globėjų (rūpintojų) prižiūri vaiką iki 3 metų, kurio priežiūrai suteiktos atostogos vaikui prižiūrėti;
13) atlieka privalomąją pradinę karo tarnybą arba alternatyviąją krašto apsaugos tarnybą.
2. Auginantys vaiką (įvaikį) ar vaikus (įvaikius) iki 18 metų nesudarę santuokos ar neįregistravę partnerystės asmenys ar teismo sprendimu gyvenantys skyrium sutuoktiniai […]
1) jeigu sudaryta teismo patvirtinta sutartis dėl vaiko (įvaikio) ar vaikų (įvaikių), kuriam (kuriems) pripažinta tėvystė, materialinio išlaikymo arba teismas priteisia š […]
2) mediacijos dėl tėvystės nustatymo ir (ar) vaiko (įvaikio) ar vaikų (įvaikių) išlaikymo priteisimo laikotarpiu arba tėvystės nustatymo, vaiko (įvaikio) ar vaikų (įvaiki […]
3) jeigu augina vaiką (vaikus), kuris (kurie) gimė po nusikalstamos veikos (kaip jos pasekmė), ir pateikia tai patvirtinantį ikiteisminio tyrimo įstaigos, prokuratūros ar […]
3. Jeigu šio straipsnio 2 dalyje nurodyti asmenys ar asmenys, atitinkantys šio įstatymo 6 ir (ar) 7 straipsnių (straipsnio) reikalavimus, nėra sudarę teismo patvirtintos  […]
4. Vaikai, kuriems įstatymų nustatyta tvarka nustatyta globa ar rūpyba, į bendrai gyvenančių asmenų, kurie paskirti globėjais ar rūpintojais, sudėtį neįskaitomi. Globojam […]
5. Piniginė socialinė parama vienam iš bendrai gyvenančių asmenų arba vienam gyvenančiam asmeniui neteikiama, jeigu jis:
1) gauna ilgalaikę socialinę globą socialinės globos įstaigoje;
2) yra mokinys ar studentas iki 24 metų, kuris mokosi arba studijuoja ir gyvena užsienio valstybėje;
3) atlieka su laisvės atėmimu susijusią bausmę ar administracinį areštą, yra suimtas, jam paskirtos Baudžiamajame kodekse nustatytos priverčiamosios medicinos priemonės a […]
4) yra užsienietis, neturintis Lietuvos Respublikos ilgalaikio gyventojo leidimo gyventi Europos Sąjungoje, arba Europos Sąjungos valstybės narės ar Europos ekonominei er […]
6. Jeigu viename būste gyvenamąją vietą yra deklaravę ir (arba) būstą nuomojasi bendrai gyvenantys asmenys ir vienas gyvenantis asmuo ir (arba) dvi ar daugiau bendrai gyv […]
7. Gyvenamąją vietą būste deklaravusių, tačiau būstą kitur nuomojančių bendrai gyvenančių asmenų arba vieno gyvenančio asmens teisė į kompensacijas deklaruotos gyvenamosi […]
8. Jeigu daugiabučio namo butų savininkai įgyvendino ar įgyvendina valstybės ir (ar) savivaldybės remiamą daugiabučio namo atnaujinimo (modernizavimo) projektą, jų bendra […]

### xeddf1a69295
Tool says: a time limit has passed.
Details: terminas 2023-12-31 ankstesnis už priėmimo datą 2025-12-23 | limit: 2023-12-31, adopted: 2025-12-23
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS PINIGINĖS SOCIALINĖS PARAMOS NEPASITURINTIEMS GYVENTOJAMS ĮSTATYMO NR. IX-1675 2, 4, 7, 8, 10, 14, 15, 16, 17, 18, 19, 23, 25, 26 STRAIPSNIŲ IR PRIEDO PAKEITIMO ĮSTATYMAS

### x4344a30b1fa
Tool says: a time limit has passed.
Details: terminas 2023-12-31 ankstesnis už priėmimo datą 2025-12-23 | limit: 2023-12-31, adopted: 2025-12-23
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS PINIGINĖS SOCIALINĖS PARAMOS NEPASITURINTIEMS GYVENTOJAMS ĮSTATYMO NR. IX-1675 2, 4, 7, 8, 10, 14, 15, 16, 17, 18, 19, 23, 25, 26 STRAIPSNIŲ IR PRIEDO PAKEITIMO ĮSTATYMAS

---

## LIETUVOS RESPUBLIKOS UŽIMTUMO ĮSTATYMO NR. XII-2470 5^1, 20, 25, 35, 37, 38, 41, 42, 43, 44, 47, 55 STRAIPSNIŲ PAKEITIMO IR ĮSTATYMO PAPILDYMO 48^1 STRAIPSNIU Į
Citing article, whole:
10 straipsnis. 44 straipsnio pakeitimas
1. Pakeisti 44 straipsnio 3 dalį ir ją išdėstyti taip:
„3. Paramos darbo vietoms steigti dydis vienai darbo vietai negali viršyti 31,03 Lietuvos Respublikos Vyriausybės patvirtintos minimaliosios mėnesinės algos dydžio sumos, o kai savo vykdomos ekonominės veiklos rūšį keičiantis savarankiškai dirbantis asmuo, gavęs šio įstatymo 5^1 straipsnyje nurodytą išmoką savarankiškai dirbančiam asmeniui, steigia darbo vietą sau, jam skiriamos paramos jo darbo vietai steigti dydis negali viršyti 11,5 Lietuvos Respublikos Vyriausybės patvirtintos minimaliosios mėnesinės algos dydžio sumos. Šie dydžiai taikomi tais atvejais, kai numatoma įsteigti darbo vietas ir įdarbinti šio įstatymo 45, 46 ir 47 straipsniuose nurodytus asmenis, nustatant jiems Lietuvos Respublikos darbo kodekse numatytą savaitės darbo laiko trukmę. Numatant įsteigti darbo vietas ir įdarbinti šio įstatymo 45, 46 ir 47 straipsniuose nurodytus asmenis nustatant jiems ne visą darbo dieną arba ne visą darbo savaitę, kaip tai nurodyta Lietuvos Respublikos darbo kodekse, išskyrus šio įstatymo 25 straipsnio 1, 2 ir 3 punktuose nurodytų asmenų, kurie dėl sveikatos būklės gali dirbti ne visą darbo dieną ar ne visą darbo savaitę, įdarbinimo atvejus, paramos dydis mažinamas proporcingai, atsižvelgiant į numatomą dirbti darbo laiką (valandas).“
2. Pakeisti 44 straipsnio 4 dalį ir ją išdėstyti taip:
„4. Panaikinę įsteigtą (pritaikytą) darbo vietą, subsidijos gavėjai, išskyrus sau darbo vietas įsteigusių subsidijos gavėjų mirties atvejus, turi Užimtumo tarnybai grąžinti:
1) visą subsidiją, kai darbo vieta panaikinama per 12 mėnesių laikotarpį nuo jos įsteigimo (pritaikymo) dienos;
2) 80 procentų subsidijos, kai darbo vieta panaikinama 13–24 mėnesį nuo jos įsteigimo (pritaikymo) dienos, išskyrus atvejus, kai subsidijos gavėjai buvo šio įstatymo 47 straipsnio 3 dalies 3 punkte nurodyti asmenys;
3) 50 procentų subsidijos, kai darbo vieta panaikinama 25–36 mėnesį nuo jos įsteigimo (pritaikymo) dienos, išskyrus atvejus, kai subsidijos gavėjai buvo šio įstatymo 47 straipsnio 3 dalies 3 punkte nurodyti asmenys.“
3. Pakeisti 44 straipsnio 5 dalies 1 punktą ir jį išdėstyti taip:
„1) darbo sutartis su įdarbintu asmeniu nutraukiama ir per 30 darbo dienų nuo darbo sutarties nutraukimo dienos, į šį terminą neįskaičiuojant laikotarpio, kurį Lietuvos Respublikos Vyriausybė buvo paskelbusi ekstremaliąją situaciją ir karantiną, į šią atsilaisvinusią darbo vietą nepriimamas nustatytus ar patikslintus kvalifikacinius reikalavimus atitinkantis Užimtumo tarnybos siunčiamas asmuo, išskyrus savarankiško užimtumo rėmimą;“.
4. Pakeisti 44 straipsnio 7 dalį ir ją išdėstyti taip:
„7. Subsidijos gavėjas, išskyrus šio įstatymo 47 straipsnio 3 dalies 3 punkte nurodytus subsidijos gavėjus, privalo:
>>> 1) apmokėti ne mažiau kaip 35 procentus, išskyrus atvejus, kai įdarbinami neįgalieji (už kiekvieną neįgalų darbuotoją, kuriam nustatytas sunkus neįgalumo lygis ar 25 procentų neviršijantis darbingumo lygis (iki 2005 m. liepos 1 d. – I grupės invalidą), – 20 procentų; už neįgalų darbuotoją, kuriam nustatytas vidutinis neįgalumo lygis ar 30–40 procentų darbingumo lygis (iki 2005 m. liepos 1 d. – II grupės invalidą), – 30 procentų), darbo vietų steigimo (pritaikymo) išlaidų ir įsteigtą (pritaikytą) darbo vietą išlaikyti ne mažiau kaip 36 mėnesius nuo Užimtumo tarnybos siųstų asmenų įdarbinimo. Darbdavys savo sprendimu gali nustatyti didesnę, negu nurodyta šioje dalyje, nuosavų lėšų dalį, skiriamą darbo vietų steigimo (pritaikymo) išlaidoms apmokėti;
2) iki vienos iš paramos darbo vietoms steigti priemonių įgyvendinimo sutarčių pasirašymo dienos Užimtumo tarnybai pateikti šios sutarties galiojimo užtikrinimą ne mažiau kaip 50 procentų numatytos skirti subsidijos sumos sutarties galiojimo laikotarpiu, kai yra steigiama (pritaikoma) daugiau negu viena darbo vieta, išskyrus atvejus, kai darbo vieta steigiama (pritaikoma) Lietuvos Respublikos Vyriausybės paskelbtos ekstremaliosios situacijos ir karantino laikotarpiu ir (ar) 3 mėnesius po to, kai Lietuvos Respublikos Vyriausybė atšaukia paskelbtą ekstremaliąją situaciją ar karantiną ar sueina bent vieno iš jų paskelbimo terminas;
3) valstybės ir nuosavoms lėšoms atsidaryti specialią sąskaitą Lietuvos Respublikoje ar kitoje Europos Sąjungos valstybėje narėje veikiančioje kredito, mokėjimo ir (ar) elektroninių pinigų įstaigoje, iš kurios atsiskaitymai vykdomi atliekant mokėjimo pavedimus;
4) darbo vietą įsteigti (pritaikyti) ir visiškai atsiskaityti su Užimtumo tarnyba už suteiktą subsidiją ne vėliau kaip per 10 mėnesių nuo vienos iš paramos darbo vietoms steigti priemonių įgyvendinimo sutarties pasirašymo dienos, išskyrus vietinių užimtumo iniciatyvų projektų įgyvendinimo atvejį;
5) savo lėšomis apdrausti ilgalaikį materialųjį turtą, kuriam įsigyti steigiant darbo vietą ar ją pritaikant buvo naudota subsidija, maksimaliu turto atkuriamosios vertės draudimu nuo visų galimų rizikos atvejų, nuo kurių draudžia subsidijos gavėjo pasirinkta draudimo bendrovė, ne mažiau kaip 36 mėnesius nuo darbo vietos įsteigimo dienos, naudos gavėju nurodydamas Užimtumo tarnybą, ir pateikti jai draudimą įrodančius dokumentus.“
5. Pakeisti 44^ straipsnio 8 dalį ir ją išdėstyti taip:
„8. Subsidijos gavėjas, išskyrus šio įstatymo 47 straipsnio 3 dalies 3 punkte nurodytus subsidijos gavėjus, per 36 mėnesių laikotarpį nuo darbo vietos įsteigimo (pritaikymo) dienos be Užimtumo tarnybos sutikimo neturi teisės:
1) parduoti, įkeisti, išnuomoti, dovanoti ar kitaip perleisti arba kitaip suvaržyti teises į už subsidiją darbo vietai steigti įgytą turtą;
2) išvežti už Lietuvos Respublikos teritorijos ribų ilgalaikį materialųjį turtą, kurį įsigijo steigdamas (pritaikydamas) darbo vietas;
3) keisti įdarbinto asmens darbo vietą ar darbo funkcijas, nustatyti ne visą darbo laiką arba ne visą darbo savaitę, kaip tai nurodyta Lietuvos Respublikos darbo kodekse, jeigu to nebuvo numatęs paraiškoje subsidijai darbo vietai (vietoms) steigti gauti, išskyrus šio įstatymo 25 straipsnio 1, 2 ir 3 punktuose nurodytų asmenų, kurie dėl sveikatos būklės gali dirbti ne visą darbo dieną ar ne visą darbo savaitę, įdarbinimo atvejus.“

### xb83a06a5a74
Tool says: a time limit has passed.
Details: terminas 2005-07-01 ankstesnis už priėmimo datą 2020-05-07 | limit: 2005-07-01, adopted: 2020-05-07
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS UŽIMTUMO ĮSTATYMO NR. XII-2470 5^1, 20, 25, 35, 37, 38, 41, 42, 43, 44, 47, 55 STRAIPSNIŲ PAKEITIMO IR ĮSTATYMO PAPILDYMO 48^1 STRAIPSNIU ĮSTATYMAS

### xb22708458c6
Tool says: a time limit has passed.
Details: terminas 2005-07-01 ankstesnis už priėmimo datą 2020-05-07 | limit: 2005-07-01, adopted: 2020-05-07
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS UŽIMTUMO ĮSTATYMO NR. XII-2470 5^1, 20, 25, 35, 37, 38, 41, 42, 43, 44, 47, 55 STRAIPSNIŲ PAKEITIMO IR ĮSTATYMO PAPILDYMO 48^1 STRAIPSNIU ĮSTATYMAS

---

## Lietuvos Respublikos pilietybės įstatymas
Citing article, whole:
38 straipsnis. Prašymai dėl Lietuvos Respublikos pilietybės atkūrimo
1. Prašymai dėl Lietuvos Respublikos pilietybės atkūrimo paduodami vidaus reikalų ministrui per šio įstatymo 37 straipsnio 2 dalyje nurodytas įstaigas.
2. Asmuo, kuriam Lietuvos Respublikos Vyriausybės nustatyta tvarka nėra išduotas teisę atkurti Lietuvos Respublikos pilietybę patvirtinantis dokumentas, prie prašymo dėl Lietuvos Respublikos pilietybės atkūrimo prideda šiuos dokumentus:
1) asmens tapatybę patvirtinantį dokumentą;
2) dokumentus, patvirtinančius, kad asmuo iki 1940 m. birželio 15 d. turėjo Lietuvos Respublikos pilietybę arba yra asmens, iki 1940 m. birželio 15 d. turėjusio Lietuvos pilietybę, palikuonis;
3) vardo ar pavardės keitimą patvirtinančius dokumentus, jeigu šie asmens duomenys buvo keisti;
4) dokumentą, patvirtinantį, kad asmuo nėra kitos valstybės pilietis, išskyrus atvejus, kai pagal šio įstatymo 7 straipsnio 2, 3 ir 4 punktus asmuo gali būti Lietuvos Respublikos ir kitos valstybės pilietis. Tais atvejais, kai kitos valstybės teisėje nenustatyta pilietybės atsisakymo ar netekimo įgijus kitos valstybės pilietybę procedūrų arba šios procedūros neatitinka protingumo kriterijų, pridedamas notaro patvirtintas asmens, kuris prašo atkurti Lietuvos Respublikos pilietybę, pareiškimas, kad jis atsisako kitos valstybės pilietybės;
5) dokumentus, patvirtinančius, kad yra bent viena iš šio įstatymo 7 straipsnio 2, 3 ir 4 punktuose nurodytų sąlygų, jeigu asmuo yra kitos valstybės pilietis.
3. Asmuo, kuriam Lietuvos Respublikos Vyriausybės nustatyta tvarka yra išduotas teisę atkurti Lietuvos Respublikos pilietybę patvirtinantis dokumentas, prie prašymo dėl Lietuvos Respublikos pilietybės atkūrimo prideda šiuos dokumentus:
1) asmens tapatybę patvirtinantį dokumentą;
2) teisę atkurti Lietuvos Respublikos pilietybę patvirtinantį dokumentą (šis dokumentas grąžinamas šio straipsnio 1 dalyje nurodytoms įstaigoms);
3) vardo ar pavardės keitimą patvirtinantį dokumentą, jeigu šie asmens duomenys buvo keisti po teisę atkurti Lietuvos Respublikos pilietybę patvirtinančio dokumento išdavimo asmeniui;
4) dokumentą, patvirtinantį, kad asmuo nėra kitos valstybės pilietis, išskyrus atvejus, kai pagal šio įstatymo 7 straipsnio 2, 3 ir 4 punktus asmuo gali būti Lietuvos Respublikos ir kitos valstybės pilietis. Tais atvejais, kai kitos valstybės teisėje nenustatyta pilietybės atsisakymo ar netekimo įgijus kitos valstybės pilietybę procedūrų arba šios procedūros neatitinka protingumo kriterijų, pridedamas notaro patvirtintas asmens, kuris prašo atkurti Lietuvos Respublikos pilietybę, pareiškimas, kad jis atsisako kitos valstybės pilietybės;
5) dokumentus, patvirtinančius, kad yra bent viena iš šio įstatymo 7 straipsnio 2, 3 ir 4 punktuose nurodytų sąlygų, jeigu asmuo yra kitos valstybės pilietis.
4. Dokumentai, patvirtinantys, kad asmuo iki 1940 m. birželio 15 d. turėjo Lietuvos pilietybę, yra:
1) Lietuvos Respublikos vidaus ar užsienio pasai, išduoti iki 1940 m. birželio 15 d.;
2) Lietuvos Respublikos užsienio pasai, išduoti Lietuvos Respublikos diplomatinių atstovybių ar konsulinių įstaigų po 1940 m. birželio 15 d.;
3) dokumentai, liudijantys asmens tarnybą Lietuvos kariuomenėje ar darbą valstybės tarnyboje;
4) gimimo liudijimai arba kiti dokumentai, kuriuose tiesiogiai nurodyta turėta Lietuvos Respublikos pilietybė;
5) asmens liudijimai, išduoti iki 1940 m. birželio 15 d. Lietuvoje, arba asmens liudijimai, išduoti pagal dokumentus, išduotus iki 1940 m. birželio 15 d.
5. Jeigu šio straipsnio 4 dalyje nurodytų dokumentų nėra, asmens iki 1940 m. birželio 15 d. turėtai Lietuvos Respublikos pilietybei patvirtinti gali būti pateikiami dokumentai apie mokymąsi, darbą, gyvenimą Lietuvoje iki 1940 m. birželio 15 d., taip pat užsienio valstybės pasas ir kiti dokumentai.
>>> 6. Jeigu Lietuvos Respublikos Vyriausybės įgaliota institucija konstatuoja, kad nėra pakankamai dokumentų, patvirtinančių, kad asmuo iki 1940 m. birželio 15 d. buvo Lietuvos Respublikos pilietis ar yra jo palikuonis, taip pat dokumentų, patvirtinančių, kad asmuo gali būti kartu Lietuvos Respublikos ir kitos valstybės pilietis, šie duomenys gali būti nustatomi teismo tvarka.

### x2a77e29cd20
Tool says: a time limit has passed.
Details: terminas 1940-06-15 ankstesnis už priėmimo datą 2010-12-02 | limit: 1940-06-15, adopted: 2010-12-02
Adopted / register number of the citing law: Lietuvos Respublikos pilietybės įstatymas

---

## Lietuvos Respublikos pilietybės įstatymas
Citing article, whole:
38 straipsnis. Prašymai dėl Lietuvos Respublikos pilietybės atkūrimo
1. Prašymai dėl Lietuvos Respublikos pilietybės atkūrimo paduodami vidaus reikalų ministrui per šio įstatymo 37 straipsnio 2 dalyje nurodytas įstaigas.
2. Asmuo, kuriam Lietuvos Respublikos Vyriausybės nustatyta tvarka nėra išduotas teisę atkurti Lietuvos Respublikos pilietybę patvirtinantis dokumentas, prie prašymo dėl Lietuvos Respublikos pilietybės atkūrimo prideda šiuos dokumentus:
1) asmens tapatybę patvirtinantį dokumentą;
>>> 2) dokumentus, patvirtinančius, kad asmuo iki 1940 m. birželio 15 d. turėjo Lietuvos Respublikos pilietybę arba yra asmens, iki 1940 m. birželio 15 d. turėjusio Lietuvos pilietybę, palikuonis;
3) vardo ar pavardės keitimą patvirtinančius dokumentus, jeigu šie asmens duomenys buvo keisti;
4) dokumentą, patvirtinantį, kad asmuo nėra kitos valstybės pilietis, išskyrus atvejus, kai pagal šio įstatymo 7 straipsnio 2, 3 ir 4 punktus asmuo gali būti Lietuvos Respublikos ir kitos valstybės pilietis. Tais atvejais, kai kitos valstybės teisėje nenustatyta pilietybės atsisakymo ar netekimo įgijus kitos valstybės pilietybę procedūrų arba šios procedūros neatitinka protingumo kriterijų, pridedamas notaro patvirtintas asmens, kuris prašo atkurti Lietuvos Respublikos pilietybę, pareiškimas, kad jis atsisako kitos valstybės pilietybės;
5) dokumentus, patvirtinančius, kad yra bent viena iš šio įstatymo 7 straipsnio 2, 3 ir 4 punktuose nurodytų sąlygų, jeigu asmuo yra kitos valstybės pilietis.
3. Asmuo, kuriam Lietuvos Respublikos Vyriausybės nustatyta tvarka yra išduotas teisę atkurti Lietuvos Respublikos pilietybę patvirtinantis dokumentas, prie prašymo dėl Lietuvos Respublikos pilietybės atkūrimo prideda šiuos dokumentus:
1) asmens tapatybę patvirtinantį dokumentą;
2) teisę atkurti Lietuvos Respublikos pilietybę patvirtinantį dokumentą (šis dokumentas grąžinamas šio straipsnio 1 dalyje nurodytoms įstaigoms);
3) vardo ar pavardės keitimą patvirtinantį dokumentą, jeigu šie asmens duomenys buvo keisti po teisę atkurti Lietuvos Respublikos pilietybę patvirtinančio dokumento išdavimo asmeniui;
4) dokumentą, patvirtinantį, kad asmuo nėra kitos valstybės pilietis, išskyrus atvejus, kai pagal šio įstatymo 7 straipsnio 2, 3 ir 4 punktus asmuo gali būti Lietuvos Respublikos ir kitos valstybės pilietis. Tais atvejais, kai kitos valstybės teisėje nenustatyta pilietybės atsisakymo ar netekimo įgijus kitos valstybės pilietybę procedūrų arba šios procedūros neatitinka protingumo kriterijų, pridedamas notaro patvirtintas asmens, kuris prašo atkurti Lietuvos Respublikos pilietybę, pareiškimas, kad jis atsisako kitos valstybės pilietybės;
5) dokumentus, patvirtinančius, kad yra bent viena iš šio įstatymo 7 straipsnio 2, 3 ir 4 punktuose nurodytų sąlygų, jeigu asmuo yra kitos valstybės pilietis.
>>> 4. Dokumentai, patvirtinantys, kad asmuo iki 1940 m. birželio 15 d. turėjo Lietuvos pilietybę, yra:
>>> 1) Lietuvos Respublikos vidaus ar užsienio pasai, išduoti iki 1940 m. birželio 15 d.;
2) Lietuvos Respublikos užsienio pasai, išduoti Lietuvos Respublikos diplomatinių atstovybių ar konsulinių įstaigų po 1940 m. birželio 15 d.;
3) dokumentai, liudijantys asmens tarnybą Lietuvos kariuomenėje ar darbą valstybės tarnyboje;
4) gimimo liudijimai arba kiti dokumentai, kuriuose tiesiogiai nurodyta turėta Lietuvos Respublikos pilietybė;
>>> 5) asmens liudijimai, išduoti iki 1940 m. birželio 15 d. Lietuvoje, arba asmens liudijimai, išduoti pagal dokumentus, išduotus iki 1940 m. birželio 15 d.
>>> 5. Jeigu šio straipsnio 4 dalyje nurodytų dokumentų nėra, asmens iki 1940 m. birželio 15 d. turėtai Lietuvos Respublikos pilietybei patvirtinti gali būti pateikiami dokumentai apie mokymąsi, darbą, gyvenimą Lietuvoje iki 1940 m. birželio 15 d., taip pat užsienio valstybės pasas ir kiti dokumentai.
6. Jeigu Lietuvos Respublikos Vyriausybės įgaliota institucija konstatuoja, kad nėra pakankamai dokumentų, patvirtinančių, kad asmuo iki 1940 m. birželio 15 d. buvo Lietuvos Respublikos pilietis ar yra jo palikuonis, taip pat dokumentų, patvirtinančių, kad asmuo gali būti kartu Lietuvos Respublikos ir kitos valstybės pilietis, šie duomenys gali būti nustatomi teismo tvarka.

### x0937aedf08c
Tool says: a time limit has passed.
Details: terminas 1940-06-15 ankstesnis už priėmimo datą 2010-12-02 | limit: 1940-06-15, adopted: 2010-12-02
Adopted / register number of the citing law: Lietuvos Respublikos pilietybės įstatymas

### x3bdfdc6f896
Tool says: a time limit has passed.
Details: terminas 1940-06-15 ankstesnis už priėmimo datą 2010-12-02 | limit: 1940-06-15, adopted: 2010-12-02
Adopted / register number of the citing law: Lietuvos Respublikos pilietybės įstatymas

### xfe9b1d41a19
Tool says: a time limit has passed.
Details: terminas 1940-06-15 ankstesnis už priėmimo datą 2010-12-02 | limit: 1940-06-15, adopted: 2010-12-02
Adopted / register number of the citing law: Lietuvos Respublikos pilietybės įstatymas

### x37f97767c3a
Tool says: a time limit has passed.
Details: terminas 1940-06-15 ankstesnis už priėmimo datą 2010-12-02 | limit: 1940-06-15, adopted: 2010-12-02
Adopted / register number of the citing law: Lietuvos Respublikos pilietybės įstatymas

### x1e169282317
Tool says: a time limit has passed.
Details: terminas 1940-06-15 ankstesnis už priėmimo datą 2010-12-02 | limit: 1940-06-15, adopted: 2010-12-02
Adopted / register number of the citing law: Lietuvos Respublikos pilietybės įstatymas

### x6d5fa36d557
Tool says: a time limit has passed.
Details: terminas 1940-06-15 ankstesnis už priėmimo datą 2010-12-02 | limit: 1940-06-15, adopted: 2010-12-02
Adopted / register number of the citing law: Lietuvos Respublikos pilietybės įstatymas

### xd23a384cff7
Tool says: a time limit has passed.
Details: terminas 1940-06-15 ankstesnis už priėmimo datą 2010-12-02 | limit: 1940-06-15, adopted: 2010-12-02
Adopted / register number of the citing law: Lietuvos Respublikos pilietybės įstatymas

### x532d3db32f5
Tool says: a time limit has passed.
Details: terminas 1940-06-15 ankstesnis už priėmimo datą 2010-12-02 | limit: 1940-06-15, adopted: 2010-12-02
Adopted / register number of the citing law: Lietuvos Respublikos pilietybės įstatymas

---

## Lietuvos Respublikos reglamentuojamų profesinių kvalifikacijų pripažinimo įstatymas
Citing article, whole:
37 straipsnis. Veterinarijos gydytojų įgytos teisės
>>> ¶1 Lietuvos Respublikos kompetentinga institucija, nepažeisdama šio įstatymo 21 straipsnio 6, 7 ir 8 dalių, vertindama valstybių narių piliečius, kurių veterinarijos gydytojo formalios kvalifikacijos įrodymas buvo išduotas arba kurių rengimas prasidėjo Estijoje iki 2004 m. gegužės 1 d., pripažįsta tokį veterinarijos gydytojo formalios kvalifikacijos įrodymą, jeigu kartu su juo pateikiamas pažymėjimas, patvirtinantis, kad tokie asmenys veiksmingai ir teisėtai užsiėmė atitinkama veikla Estijoje ne trumpiau kaip penkerius metus iš eilės per septynerius metus iki pažymėjimo išdavimo.
¶2 ŠEŠTASIS SKIRSNIS
¶3 AKUŠERIAI

### x78fd681b820
Tool says: a time limit has passed.
Details: terminas 2004-05-01 ankstesnis už priėmimo datą 2008-04-03 | limit: 2004-05-01, adopted: 2008-04-03
Adopted / register number of the citing law: Lietuvos Respublikos reglamentuojamų profesinių kvalifikacijų pripažinimo įstatymas

---

## Lietuvos Respublikos Seimo statutas
Citing article, whole:
253 straipsnis. Pasiūlymas atšaukti Seimo pareigūną ar
¶1 valstybės institucijos vadovą, kurį skiria Seimas, išskyrus
¶2 Konstitucijoje numatytus apkaltos proceso atvejus, turi būti
¶3 svarstomas, kai tą motyvuotu raštu pateikia Seimo valdyba,
¶4 komitetas, ar ne mažiau kaip 1/5 Seimo narių. Komitetas negali
¶5 siūlyti atšaukti kito komiteto pirmininką.
>>> ¶6 Valstybės kontrolieriaus, Lietuvos banko valdybos pirmininko
¶7 atšaukimo tvarką nustato šių valstybės institucijų veiklą
¶8 reglamentuojantys įstatymai.
¶9 Nr.4-55;

### 3c2b510608c8
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos valstybės kontrolierius“, kuri paskutinį teisės aktą registre priėmė 2013-09-09
Register: „Lietuvos Respublikos valstybės kontrolierius“ adopted 10 acts, the first 2002-02-21, the last 2013-09-09.
Adopted / register number of the citing law: Lietuvos Respublikos Seimo statutas

---

## LIETUVOS RESPUBLIKOS VIENIŠO ASMENS IŠMOKOS ĮSTATYMO NR. XIV-352 2, 3, 5 IR 8 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Citing article, whole:
1 straipsnis. 2 straipsnio pakeitimas
Pakeisti 2 straipsnį ir jį išdėstyti taip:
„2 straipsnis. Sąlygos skirti ir mokėti vienišo asmens išmoką
>>> 1. Vienišo asmens išmoką Valstybinio socialinio draudimo fondo valdybos prie Socialinės apsaugos ir darbo ministerijos (toliau – Fondo valdyba) direktoriaus įgaliota (įgaliotos) Valstybinio socialinio draudimo fondo administravimo įstaiga (įstaigos) (toliau – Valstybinio socialinio draudimo fondo administravimo įstaiga) privalo skirti ir mokėti pilnamečiams asmenims ir emancipuotiems nepilnamečiams asmenims, kuriems nustatytas 55 procentų ir mažesnis darbingumo lygis (iki 2005 m. liepos 1 d. pripažinti I, II ar III grupės invalidais), neįgalumo lygis arba kurie yra sukakę senatvės pensijos amžių ir kurie:
1) Lietuvos Respublikos gyvenamosios vietos deklaravimo įstatymo nustatyta tvarka yra deklaravę gyvenamąją vietą Lietuvos Respublikoje arba yra įtraukti į gyvenamosios vietos nedeklaravusių asmenų apskaitą ir yra
2) asmenys, Lietuvos Respublikoje ar užsienio valstybėje nesudarę santuokos, arba
3) asmenys, kurių Lietuvos Respublikoje ar užsienio valstybėje sudarytos santuokos yra pasibaigusios, arba
4) našliai (našlės):
a) kurie (kurios) neturi teisės gauti socialinio draudimo našlių pensijos, valstybinės našlių pensijos, valstybinės našlių rentos ir negauna iš užsienio valstybės periodinės pensinio pobūdžio išmokos našlystės (maitintojo netekimo) atveju arba
b) kuriems (kurioms) paskirtos (paskirtų) socialinio draudimo našlių pensijos, valstybinės našlių pensijos, valstybinės našlių rentos ir (ar) iš užsienio valstybės gaunamos periodinės pensinio pobūdžio išmokos našlystės (maitintojo netekimo) atveju mokėjimas yra sustabdytas ir kuriems (kurioms) atitinkamą kalendorinį mėnesį mokėtinos šiame papunktyje nurodytos išmokos dydis arba bendra šiame papunktyje nurodytų išmokų suma, kai našlys (našlė) turi teisę gauti daugiau negu vieną iš šiame punkte nurodytų išmokų, yra mažesnis (mažesnė) už šio įstatymo 3 straipsnyje nustatytą vienišo asmens išmokos dydį, arba
c) kurie (kurios) turi teisę gauti socialinio draudimo našlių pensiją, valstybinę našlių pensiją, socialinio draudimo našlaičių, šalpos našlaičių ir (ar) valstybinę našlaičių pensiją, tačiau yra pasirinkę gauti socialinio draudimo našlaičių, šalpos našlaičių ir (ar) valstybinę našlaičių pensiją.
2. Mirus vienišo asmens išmokos gavėjui, jį laidojusiam asmeniui, kuris pirmas kreipėsi į šio įstatymo 5 straipsnio 3 dalyje nurodytą įstaigą, išmokama mirusiam asmeniui paskirta vienišo asmens išmoka už jo mirties mėnesį, jeigu ji jam dar nebuvo išmokėta, ir dar viena viso vienišo asmens išmokos dydžio, galiojusio mirusio asmens mirties mėnesį, suma. Kitos mirusiam vienišo asmens išmokos gavėjui priklausančios vienišo asmens išmokos sumos, kurios jam nebuvo išmokėtos dėl mirties, išmokamos mirusio asmens įpėdiniams, kuriems paveldėjimo tvarka perėjo mirusio asmens turtas ir kurie pateikė paveldėjimo teisės liudijimą ar patvirtintą jo kopiją, jeigu informacijos ir (ar) duomenų apie asmenis, kuriems paveldėjimo tvarka perėjo mirusio asmens turtas, nėra valstybės registruose (kadastruose), žinybiniuose registruose, valstybės informacinėse sistemose ir kitose informacinėse sistemose, finansuojamose iš valstybės biudžeto ar savivaldybių biudžetų ir (ar) valstybės pinigų fondų.“

### xa992d3fde6d
Tool says: a time limit has passed.
Details: terminas 2005-07-01 ankstesnis už priėmimo datą 2021-11-23 | limit: 2005-07-01, adopted: 2021-11-23
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS VIENIŠO ASMENS IŠMOKOS ĮSTATYMO NR. XIV-352 2, 3, 5 IR 8 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

---

## Lietuvos Respublikos 2008 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas
Citing article, whole:
12 straipsnis. Savivaldybių skolinimosi limitai
1. Nustatyti šiuos savivaldybių skolinimosi limitus:
1) savivaldybės skola negali viršyti 35 procentų (Vilniaus miesto savivaldybės – 50 procentų, Kauno miesto savivaldybės – 50 procentų) patvirtintų tų metų savivaldybės biudžeto pajamų (neįskaitant iš valstybės biudžeto savivaldybei skiriamų specialių tikslinių dotacijų ir valstybės biudžetui grąžinamų bendrosios dotacijos kompensacijų);
2) metinio savivaldybės grynojo skolinimosi suma negali viršyti 20 procentų, iš jų metinio trumpalaikio skolinimosi suma – 10 procentų patvirtintų tų metų savivaldybės biudžeto pajamų (neįskaitant iš valstybės biudžeto savivaldybei skiriamų specialių tikslinių dotacijų ir valstybės biudžetui grąžinamų bendrosios dotacijos kompensacijų);
3) grąžintina tais kalendoriniais metais savivaldybės paskolų ir palūkanų bei su paskolų ėmimu susijusių įmokų suma negali viršyti 20 procentų patvirtintų tų metų savivaldybės biudžeto pajamų (neįskaitant iš valstybės biudžeto savivaldybei skiriamų specialių tikslinių dotacijų ir valstybės biudžetui grąžinamų bendrosios dotacijos kompensacijų);
4) savivaldybės garantijų limitas negali viršyti 5 procentų patvirtintų tų metų savivaldybės biudžeto pajamų (neįskaitant iš valstybės biudžeto savivaldybei skiriamų specialių tikslinių dotacijų ir valstybės biudžetui grąžinamų bendrosios dotacijos kompensacijų).
2. Savivaldybėms, vykdančioms projektus, finansuojamus iš Europos Sąjungos ir kitos tarptautinės finansinės paramos, šiems projektams vykdyti nustatomas papildomas 18 procentų skolos limitas, iš jų 10 procentų limitas – avansiniam šių projektų finansavimui.
3. Savivaldybėms, kurių investicijų projektai įtraukti į Valstybės investicijų 2008–2010 metų programą, Vyriausybės sprendimu gali būti nustatyti didesni skolinimosi limitai, išskyrus tas savivaldybes, kurios nemažina kreditorių įsiskolinimo.
>>> 4. Į skolinimosi limitus neįskaitomos iš valstybės biudžeto suteiktos trumpalaikės paskolos (įskaitant ir trumpalaikes beprocentes paskolas, suteiktas iki 2004 m. balandžio 1 d.) laikinam pajamų trūkumui padengti.

### x0ff79d37d03
Tool says: a time limit has passed.
Details: terminas 2004-04-01 ankstesnis už priėmimo datą 2007-12-06 | limit: 2004-04-01, adopted: 2007-12-06
Adopted / register number of the citing law: Lietuvos Respublikos 2008 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas

---

## Lietuvos Respublikos medicinos praktikos įstatymas
Citing article, long: the part in question whole, the rest shortened:
4 straipsnis. Gydytojo teisės verstis medicinos praktika įgijimas ir įgyvendinimas
1. Verstis medicinos praktika Lietuvos Respublikoje turi teisę gydytojas, turintis galiojančią medicinos praktikos licenciją (toliau – licencija).
2. Gydytojas verstis medicinos praktika gali tik sveikatos priežiūros įstaigoje, turinčioje licenciją teikti asmens sveikatos priežiūros paslaugas. Gydytojas rezidentas v […]
3. Licencija išduodama pagal įgytą gydytojo profesinę kvalifikaciją.
4. Medicinos praktikos profesinių kvalifikacijų rūšis ir gydytojo kompetenciją nustato sveikatos apsaugos ministras. Gydytojo rezidento kompetencija įgyjama baigus rezide […]
5. Licencija išduodama neterminuotam laikui, jeigu yra įvykdytos licencijos išdavimo sąlygos:
1) gydytojas yra Lietuvos Respublikos pilietis arba turi teisę gyventi ir dirbti Lietuvos Respublikoje;
2) gydytojo valstybinės kalbos mokėjimo kategorija atitinka Lietuvos Respublikos Vyriausybės nustatytus reikalavimus;
3) gydytojas yra įgijęs profesinę kvalifikaciją šio Įstatymo 3 straipsnyje nustatyta tvarka;
4) gydytojas neserga trukdančiomis verstis medicinos praktika ligomis, kurių sąrašą nustato sveikatos apsaugos ministras;
5) gydytojas sveikatos apsaugos ministro nustatyta tvarka tobulino savo profesinę kvalifikaciją, jeigu po profesinės kvalifikacijos įgijimo praėjo daugiau kaip dveji metai;
>>> 6) gydytojas įvykdė šio Įstatymo [[7 straipsnyje]] nustatytus reikalavimus, jeigu licencijos galiojimas jam buvo panaikintas.
6. Licenciją gydytojui išduoda, atsisako ją išduoti, jos galiojimą sustabdo, jos galiojimo sustabdymą panaikina, licencijos galiojimą panaikina ir licencijos duomenis tik […]
7. Jei licencijai įgyti pateikiami užsienio valstybės dokumentai, jie turi būti išversti į lietuvių kalbą ir jų vertimas patvirtintas teisės aktų nustatyta tvarka.
8. Gydytojas, siekiantis gauti licenciją, turi atitikti šio straipsnio 5 dalyje nustatytas licencijos išdavimo sąlygas. Jeigu gydytojas, siekiantis gauti licenciją, profe […]
1) ne vėliau kaip per 3 mėnesius, jeigu gydytojui taikytina kitoje valstybėje narėje įgytos profesinės kvalifikacijos pripažinimo procedūra;
2) ne vėliau kaip per 30 dienų, jeigu gydytojui netaikytina įgytos profesinės kvalifikacijos pripažinimo procedūra.
9. Neteko galios nuo 2016-01-01
10. Paraišką ir licencijai gauti reikalingus dokumentus pateikusiam gydytojui licenciją išduoti atsisakoma, kai:
1) pateikti klaidingi duomenys, netinkamai įforminti ar ne visi licencijai gauti reikalingi dokumentai ir gydytojas per Medicinos praktikos licencijavimo taisyklėse nusta […]
2) gydytojas pateikė suklastotus dokumentus licencijai gauti;
3) gydytojas neįvykdė bent vienos šio straipsnio 5 dalyje nustatytos licencijos išdavimo sąlygos.
10^1. Už licencijos išdavimą imama nustatyto dydžio valstybės rinkliava.
11. Licencijas išduodanti institucija, siekdama užtikrinti pacientų teisę į tinkamas ir kokybiškas gydytojo paslaugas ir informuoti visuomenę bei gydytojus apie išduotas, […]
12. Licencijos išduodamos ir registruojamos Sveikatos priežiūros ir farmacijos specialistų praktikos licencijų registre (toliau – registras), kurio objektai yra licencijo […]
13. Registro nuostatus tvirtina Vyriausybė. Registro valdytoja yra Sveikatos apsaugos ministerija. Registro tvarkytojus skiria Vyriausybė.
14. Neteko galios nuo 2020-01-01
15. Licencijas išduodančios institucijos sprendimai gali būti skundžiami teisės aktų nustatyta tvarka.

### 772c94c9091c
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 4 str. 5 d. 6 p. siunčia į 7 str., o 7 str. 2 d. ( medicinos praktikos įstatymas) siunčia atgal į 4 str. 5 d.
Reference: „7 straipsnyje“ at 4 str. 5 d. 6 p.
The other provision (7 str. 2 d.): Gydytojas, kurio licencijos galiojimas buvo panaikintas vadovaujantis šio Įstatymo 6 straipsnio 1 dalies 2, 5 ar 6 punktu, gali kreiptis dėl naujos licencijos išdavimo, kai išnyksta licencijos galiojimo panaikinimo pagrindas ir įvykdytos šio Įstatymo 4 straipsnio 5 dalyje nustatytos licencijos išdavimo sąlygos, Medicinos praktikos licencijavimo taisyklėse nustatyta tvarka pateikdamas paraišką ir licencijai gauti reikalingus dokumentus.
Adopted / register number of the citing law: Lietuvos Respublikos medicinos praktikos įstatymas
