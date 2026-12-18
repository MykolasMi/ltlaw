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

## Lietuvos Respublikos 2017 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas
Citing article, long: the part in question whole, the rest shortened:
14 straipsnis. Vyriausybės ir kitų institucijų teisės vykdant biudžetą
1. Vyriausybei arba jos įgaliotai institucijai suteikiama teisė:
1) paskirstyti tradicinių Lietuvos bažnyčių ir religinių organizacijų vadovybėms lėšas, numatytas Finansų ministerijos asignavimuose tradicinių Lietuvos religinių bendruo […]
2) paskirstyti pagal asignavimų valdytojus ir investicijų projektus (investicijų projektų įgyvendinimo programas) Valstybės investicijų 2017–2019 metų programoje 2017 met […]
3) paskirstyti savivaldybėms Finansų ministerijos asignavimuose numatytas lėšas 2016 metais savivaldybių negautoms pajamoms padengti;
4) paskirstyti Europos Sąjungos ir kitos tarptautinės finansinės paramos programų ir projektų įgyvendinimo užtikrinimo programai skirtus asignavimus pagal valstybės biudž […]
5) perskirstyti Europos Sąjungos ir kitos tarptautinės finansinės paramos programoms (priemonėms), projektams ir subsidijų schemoms valstybės biudžete numatytus Europos S […]
6) perskirstyti Europos Sąjungos struktūrinių fondų lėšomis finansuotų finansų inžinerijos priemonių arba finansinių instrumentų grįžusias lėšas, grąžintas asignavimų val […]
7) Teisėjų tarybos teikimu ne dažniau kaip kartą per ketvirtį perskirstyti valstybės biudžeto asignavimus, numatytus šio įstatymo 4 priede, tarp teismų, atsižvelgiant į t […]
8) paskirstyti asignavimų valdytojams Finansų ministerijos šio straipsnio 3 dalies 1 punkte nustatytiems tikslams pasiskolintas lėšas;
9) perskirstyti Lietuvos Respublikos krašto apsaugos ministerijos (toliau – Krašto apsaugos ministerija) asignavimus turtui įsigyti, išskyrus asignavimus investicijų proj […]
10) paskirstyti asignavimų valdytojams ir savivaldybėms Finansų ministerijos asignavimuose numatytas lėšas Lietuvos Respublikos valstybės ir savivaldybių įstaigų darbuoto […]
11) perskirstyti valstybės biudžeto asignavimus tarp asignavimų valdytojų, jų programų, investavimo sričių, valstybės funkcijų ir ekonominės klasifikacijos straipsnių pag […]
2. Valstybės institucijoms ir įstaigoms, nurodytoms šio įstatymo 5 ir 6 prieduose, suteikiama teisė perskirstyti specialias tikslines dotacijas tarp savivaldybių ir tarp  […]
3. Finansų ministerijai suteikiama teisė:
1) skolintis valstybės vardu, kai yra poreikis ir kai dėl to nėra pažeidžiamos šio įstatymo 11 ir 21 straipsnių nuostatos: su valstybės skola susijusioms išlaidoms apmokė […]
2) leisti įmokėtų biudžetinių įstaigų pajamų, valstybės biudžeto pajamų iš mokesčių dalies ir kitų lėšų, įstatymais ir kitais teisės aktais skiriamų programoms finansuoti […]
3) kompensuoti nustatyta tvarka Lietuvos Respublikos atstovų kelionių į Europos Sąjungos Tarybos darbo organų susitikimus išlaidas iš šiam tikslui Finansų ministerijos as […]
4) kompensuoti nustatyta tvarka 2009–2014 metų Europos ekonominės erdvės ir Norvegijos finansinių mechanizmų programų operatorių ir kitų susijusių institucijų atstovų kom […]
5) pervesti Vilniaus miesto savivaldybei Finansų ministerijos asignavimuose numatytus 18 600 tūkst. eurų vykdant Vilniaus apygardos administracinio teismo 2016 m. rugsėjo […]
>>> 4. Švietimo ir mokslo ministerijai suteikiama teisė:
>>> 1) paskirstyti pagal aukštąsias mokyklas Švietimo ir mokslo ministerijos asignavimuose numatytas lėšas, skirtas studentų, 2017 metais priimamų studijuoti pagal pirmosios pakopos, vientisųjų, antrosios pakopos ir laipsnio nesuteikiančių studijų programas, ir tiksliniu būdu valstybės finansuojamų studijų programų studentų studijų ir kitoms išlaidoms;
>>> 2) Vyriausybės nustatyta tvarka perskirstyti specialią tikslinę dotaciją mokinio (klasės, grupės) krepšeliui finansuoti tarp savivaldybių, taip pat tarp savivaldybių ir Švietimo ir mokslo ministerijos ir atvirkščiai;
>>> 3) paskirstyti pagal savivaldybes ir valstybines mokyklas, teikiančias bendrojo, ikimokyklinio, priešmokyklinio ir profesinio ugdymo programas, Švietimo ir mokslo ministerijos asignavimuose numatytas lėšas, skirtas išlaidoms, susijusioms su valstybinių ir savivaldybių mokyklų bendrojo, ikimokyklinio, priešmokyklinio ir profesinio ugdymo mokytojų, auklėtojų, priešmokyklinio ugdymo pedagogų skaičiaus optimizavimu, apmokėti;
4) paskirstyti neformaliajam vaikų švietimui skirtas lėšas savivaldybėms, kurias savivaldybės perskirsto neformaliojo vaikų švietimo teikėjams, išskyrus atvejus, kai neformaliojo vaikų švietimo teikėja yra mokykla, teikianti bendrąjį ugdymą;
>>> 5) paskirstyti pagal savivaldybes ir valstybines mokyklas, teikiančias bendrojo, ikimokyklinio, priešmokyklinio ir profesinio ugdymo programas, Švietimo ir mokslo ministerijos asignavimuose numatytas lėšas, skirtas pedagoginių darbuotojų darbo apmokėjimo sąlygoms gerinti.
5. Krašto apsaugos ministerijai, suderinus su Finansų ministerija, suteikiama teisė:
1) perskirstyti asignavimus išlaidoms ir juos naudoti turtui įsigyti ir investicijų projektams, jeigu tai būtina nacionaliniam saugumui užtikrinti ar tarptautiniams įsipa […]
2) perskirstyti asignavimus turtui įsigyti ir juos naudoti investicijų projektams, taip pat perskirstyti asignavimus investicijų projektams ir juos naudoti turtui įsigyti […]
3) naudoti paliekamus 3 mėnesių išlaidų dydžio pereinamuosius 2016 metų lėšų likučius, esančius tarptautinių operacijų karinio vieneto, dislokuoto užsienio valstybėje, są […]
4) naudoti 2016 metais planuotas, bet nepanaudotas valstybės biudžeto asignavimų sumas pagal su užsienio tiekėjais sudarytas sutartis dėl investicijų projektų, ginklų ir  […]
6. Lietuvos Respublikos aplinkos ministerijai (toliau – Aplinkos ministerija) suteikiama teisė įgalioti Lietuvos Respublikos aplinkos ministerijos Aplinkos projektų valdy […]
7. Lietuvos Respublikos susisiekimo ministerijai (toliau – Susisiekimo ministerija) suteikiama teisė:
1) įgalioti Transporto investicijų direkciją vykdyti lėšų susigrąžinimą pagal įgyvendintas asignavimų valdytojo programas, kuriose buvo numatytos lėšos 2000–2006 metų San […]
2) įgalioti Informacinės visuomenės plėtros komitetą prie Susisiekimo ministerijos vykdyti pagal 2007–2013 metų Ekonomikos augimo veiksmų programos 3 prioritetą „Informac […]
3) skirti iš Kelių priežiūros ir plėtros programos finansavimo lėšų 50 000 tūkst. eurų programai „Valstybinės reikšmės žvyrkelių asfaltavimo kelių atkarpoms, jungiančioms […]
>>> 8. Lietuvos Respublikos kultūros ministerijai (toliau – Kultūros ministerija), Švietimo ir mokslo ministerijai ir Lietuvos Respublikos užsienio reikalų ministerijai (toliau – Užsienio reikalų ministerija) suteikiama teisė teikti dotacijas užsienio subjektams užsienio lietuvių, jų bendruomenių, organizacijų ir įstaigų kultūros, švietimo veiklai finansuoti, tautiniam tapatumui išsaugoti, lietuvių kultūrai puoselėti ir pristatyti pasauliui, bendruomeniškumui stiprinti, prisidėti užtikrinant lietuvių kultūrai reikšmingo paveldo užsienyje priežiūrą, įsitraukimo į Lietuvos politinį, visuomeninį, ekonominį, kultūrinį gyvenimą ir kitai veiklai finansuoti iš Kultūros ministerijos, Švietimo ir mokslo ministerijos ir Užsienio reikalų ministerijos asignavimuose numatytų lėšų.
9. Lietuvos Respublikos ūkio ministerijai (toliau – Ūkio ministerija) suteikiama teisė skirti lėšas investuotojams, vykdant įsipareigojimus, nustatytus investicijų sutart […]
10. Užsienio reikalų ministerijai, suderinus su Finansų ministerija, suteikiama teisė naudoti paliekamus vieno mėnesio išlaidų dydžio pereinamuosius 2016 metų lėšų likuči […]
11. Asignavimų valdytojams, suderinus su Finansų ministerija, suteikiama teisė Europos Sąjungos ir kitos tarptautinės finansinės paramos lėšų viršplanines įmokas į biudže […]

### 14b229d7b8bf
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos švietimo ir mokslo ministerija“, kuri paskutinį teisės aktą registre priėmė 2018-12-27
Register: „Lietuvos Respublikos švietimo ir mokslo ministerija“ adopted 5483 acts, the first 1994-08-26, the last 2018-12-27.
Adopted / register number of the citing law: Lietuvos Respublikos 2017 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas

### d49925e1e9a4
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos švietimo ir mokslo ministerija“, kuri paskutinį teisės aktą registre priėmė 2018-12-27
Register: „Lietuvos Respublikos švietimo ir mokslo ministerija“ adopted 5483 acts, the first 1994-08-26, the last 2018-12-27.
Adopted / register number of the citing law: Lietuvos Respublikos 2017 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas

### 79b2afffeb84
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos švietimo ir mokslo ministerija“, kuri paskutinį teisės aktą registre priėmė 2018-12-27
Register: „Lietuvos Respublikos švietimo ir mokslo ministerija“ adopted 5483 acts, the first 1994-08-26, the last 2018-12-27.
Adopted / register number of the citing law: Lietuvos Respublikos 2017 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas

### 42565aeeb472
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos švietimo ir mokslo ministerija“, kuri paskutinį teisės aktą registre priėmė 2018-12-27
Register: „Lietuvos Respublikos švietimo ir mokslo ministerija“ adopted 5483 acts, the first 1994-08-26, the last 2018-12-27.
Adopted / register number of the citing law: Lietuvos Respublikos 2017 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas

### 108e42a3b9d8
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos švietimo ir mokslo ministerija“, kuri paskutinį teisės aktą registre priėmė 2018-12-27
Register: „Lietuvos Respublikos švietimo ir mokslo ministerija“ adopted 5483 acts, the first 1994-08-26, the last 2018-12-27.
Adopted / register number of the citing law: Lietuvos Respublikos 2017 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas

### 44b05511f5e9
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos švietimo ir mokslo ministerija“, kuri paskutinį teisės aktą registre priėmė 2018-12-27
Register: „Lietuvos Respublikos švietimo ir mokslo ministerija“ adopted 5483 acts, the first 1994-08-26, the last 2018-12-27.
Adopted / register number of the citing law: Lietuvos Respublikos 2017 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas

---

## LIETUVOS RESPUBLIKOS VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO NR. I-549 PAKEITIMO ĮSTATYMO NR. XII-2512 1 IR 3 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Citing article, whole:
26 straipsnis. 1 straipsnyje išdėstyto Lietuvos Respublikos socialinio draudimo pensijų įstatymo 58 straipsnio pakeitimas
¶1 Pakeisti 1 straipsnyje išdėstyto Lietuvos Respublikos socialinio draudimo pensijų įstatymo 58 straipsnio 1 dalį ir ją išdėstyti taip:
¶2 „1. Šio įstatymo nustatyta tvarka, kol pasibaigs jų mokėjimo terminas arba kol vietoj jų bus paskirtos senatvės, netekto darbingumo pensijos pagal šį įstatymą, toliau mokamos ir indeksuojamos šio įstatymo nustatyta tvarka:
>>> 1) maitintojo netekimo pensijos, paskirtos už mirusius iki 1994 m. gruodžio 31 d. asmenis buvusia iki 1994 m. gruodžio 31 d. tvarka (toliau – maitintojo netekimo pensijos);
>>> 2) ištarnauto laiko pensijos, paskirtos iki 1994 m. gruodžio 31 d.;
>>> 3) invalidumo pensijos, paskirtos iki 2005 m. liepos 1 d.“

### x1be2734bb55
Tool says: a time limit has passed.
Details: terminas 1994-12-31 ankstesnis už priėmimo datą 2017-12-12 | limit: 1994-12-31, adopted: 2017-12-12
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO NR. I-549 PAKEITIMO ĮSTATYMO NR. XII-2512 1 IR 3 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

### x891961eea88
Tool says: a time limit has passed.
Details: terminas 1994-12-31 ankstesnis už priėmimo datą 2017-12-12 | limit: 1994-12-31, adopted: 2017-12-12
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO NR. I-549 PAKEITIMO ĮSTATYMO NR. XII-2512 1 IR 3 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

### x1e16341a5e1
Tool says: a time limit has passed.
Details: terminas 1994-12-31 ankstesnis už priėmimo datą 2017-12-12 | limit: 1994-12-31, adopted: 2017-12-12
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO NR. I-549 PAKEITIMO ĮSTATYMO NR. XII-2512 1 IR 3 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

### x4cb224a708a
Tool says: a time limit has passed.
Details: terminas 2005-07-01 ankstesnis už priėmimo datą 2017-12-12 | limit: 2005-07-01, adopted: 2017-12-12
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO NR. I-549 PAKEITIMO ĮSTATYMO NR. XII-2512 1 IR 3 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

---

## LIETUVOS RESPUBLIKOS VERTYBINIŲ POPIERIŲ Į S T A T Y M A S
Citing article, whole:
>>> Šio įstatymo 37 straipsnio nuostatos netaikomos tais atvejais, kai sprendimai dėl privalomo akcijų pardavimo ar pirkimo yra priimti ir pradėti įgyvendinti iki 2006 m. liepos 14 d.

### xbbb05c9cc34
Tool says: a time limit has passed.
Details: terminas 2006-07-14 ankstesnis už priėmimo datą 2007-01-18 | limit: 2006-07-14, adopted: 2007-01-18
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS VERTYBINIŲ POPIERIŲ Į S T A T Y M A S

### x25b31fd8781
Tool says: a time limit has passed.
Details: terminas 2005-07-12 ankstesnis už priėmimo datą 2007-01-18 | limit: 2005-07-12, adopted: 2007-01-18
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS VERTYBINIŲ POPIERIŲ Į S T A T Y M A S

---

## LIETUVOS RESPUBLIKOS IŠMOKŲ VAIKAMS ĮSTATYMO NR. I-621 2, 3, 4, 6, 9, 11, 12, 14, 16, 17, 18, 21 STRAIPSNIŲ, II SKYRIAUS PAVADINIMO IR PRIEDO PAKEITIMO ĮSTATYMA
Citing article, long: the part in question whole, the rest shortened:
13 straipsnis. 18 straipsnio pakeitimas
Pakeisti 18 straipsnį ir jį išdėstyti taip:
„18 straipsnis. Išmokų skyrimo ir mokėjimo terminai
1. Vienkartinė išmoka vaikui, vienkartinė išmoka nėščiai moteriai, vaiko laikinosios priežiūros išmoka ir vienkartinė išmoka įsikurti skiriamos, jeigu dėl jų kreipiamasi  […]
2. Išmoka vaikui, išmoka gimus vienu metu daugiau kaip vienam vaikui, išmoka privalomosios pradinės karo tarnybos kario vaikui, išmoka besimokančio ar studijuojančio asme […]
>>> 3. Išmoka vaikui, nustatyta šio įstatymo 6 straipsnio 1 dalyje, ir papildomai skiriama išmoka vaikui, nustatyta šio įstatymo 6 straipsnio 2 dalies 2 punkte, skiriama ir mokama, iki vaikui sukaks 18 metų. Pasibaigus paskirtos išmokos vaikui mokėjimo laikotarpiui arba jeigu nepilnametis vaikas pripažįstamas emancipuotu, arba vaikas (asmuo) sudaro santuoką ir jeigu šie asmenys arba vyresnis kaip 18 metų asmuo ir toliau mokosi pagal bendrojo ugdymo programą (įskaitant asmenis, kurių mokymą pagal bendrojo ugdymo programą ir pagal bendrojo ugdymo programą kartu su profesinio mokymo programa vykdo profesinio mokymo teikėjai, taip pat asmenis akademinių atostogų, suteiktų dėl ligos arba nėštumo ir gimdymo ar atostogų vaikui prižiūrėti, laikotarpiu), dėl tolesnio išmokos vaikui skyrimo asmuo turi teisę kreiptis ir pateikti būtinus dokumentus išmokai gauti, iki pilnametis asmuo, emancipuotas asmuo arba susituokęs vaikas (asmuo) baigs bendrojo ugdymo programą (įskaitant asmenis, kurių mokymą pagal bendrojo ugdymo programą ir pagal bendrojo ugdymo programą kartu su profesinio mokymo programa vykdo profesinio mokymo teikėjai, taip pat asmenis akademinių atostogų, suteiktų dėl ligos arba nėštumo ir gimdymo ar atostogų vaikui prižiūrėti, laikotarpiu), bet ne ilgiau, iki jam sukaks 23 metai.
4. Papildomai išmoka vaikui, nustatyta šio įstatymo 6 straipsnio 2 dalies 1 punkte, bendrai gyvenančių asmenų arba globėjo (rūpintojo) auginamam ir (ar) globojamam vaikui […]
>>> 5. Papildomai išmoka vaikui, nustatyta šio įstatymo 6 straipsnio 2 dalies 3 punkte, vaikui su negalia skiriama ir mokama iki nustatyto neįgalumo lygio termino pabaigos, bet ne ilgiau, iki jam sukaks 18 metų. Jeigu neįgalumo lygis nustatomas ne pirmą kartą, išmokos mokėjimas vaikui su negalia, iki jam sukaks 18 metų, bet ne ilgiau negu iki nustatyto neįgalumo lygio termino pabaigos, pratęsiamas be atskiro prašymo skirti išmoką. Pasibaigus paskirtos išmokos vaikui mokėjimo laikotarpiui arba jeigu nepilnametis vaikas pripažįstamas emancipuotu, arba vaikas (asmuo) sudaro santuoką ir jeigu šie asmenys arba vyresni kaip 18 metų asmenys, kuriems nustatytas 55 procentų ar mažesnis dalyvumo lygis (iki 2023 m. gruodžio 31 d. – darbingumo lygis), ir toliau mokosi pagal bendrojo ugdymo programą (įskaitant asmenis, kurių mokymą pagal bendrojo ugdymo programą ir pagal bendrojo ugdymo programą kartu su profesinio mokymo programa vykdo profesinio mokymo teikėjai, taip pat asmenis akademinių atostogų, suteiktų dėl ligos arba nėštumo ir gimdymo ar atostogų vaikui prižiūrėti, laikotarpiu), dėl tolesnio išmokos vaikui skyrimo nustatytam 55 procentų ar mažesnio dalyvumo lygio (iki 2023 m. gruodžio 31 d. – darbingumo lygio) terminui asmuo turi teisę kreiptis ir pateikti būtinus dokumentus išmokai gauti, iki pilnametis asmuo, emancipuotas asmuo arba susituokęs vaikas (asmuo) baigs bendrojo ugdymo programą (įskaitant asmenis, kurių mokymą pagal bendrojo ugdymo programą ir pagal bendrojo ugdymo programą kartu su profesinio mokymo programa vykdo profesinio mokymo teikėjai, taip pat asmenis akademinių atostogų, suteiktų dėl ligos arba nėštumo ir gimdymo ar atostogų vaikui prižiūrėti, laikotarpiu), bet ne ilgiau, iki jiems sukaks 23 metai.
6. Išmoka vaikui emancipuotam ar susituokusiam nepilnamečiam vaikui arba vyresniam kaip 18 metų asmeniui, kuris mokosi pagal bendrojo ugdymo programą (įskaitant asmenis,  […]
7. Globos (rūpybos) išmoka, nustatyta šio įstatymo 11 straipsnio 1 dalyje, skiriama ir mokama vaiko globos (rūpybos) laikotarpiu, bet ne ilgiau, iki globojamam (rūpinamam […]
8. Globos (rūpybos) išmoka emancipuotam ar susituokusiam nepilnamečiam vaikui arba vyresniam kaip 18 metų asmeniui, kuris mokosi pagal bendrojo ugdymo programą, baigiamai […]
9. Globos (rūpybos) išmokos tikslinis priedas, nustatytas šio įstatymo 12 straipsnio 1–3 dalyse, vaiko globėjui (rūpintojui) skiriamas ir mokamas vaiko globos (rūpybos) l […]
10. Globos (rūpybos) išmokos tikslinis priedas buvusiam vaiko globėjui (rūpintojui) – šeimai, šeimynai ar globos centrui, kai asmuo, nurodytas šio įstatymo 12 straipsnio  […]
11. Vienkartinė išmoka įsikurti išmokos gavėjo turi būti panaudota per 24 mėnesius nuo savivaldybės administracijos sprendimo skirti išmoką priėmimo dienos.
12. Kai švietimo įstaigose nustatoma vėlesnė mokslo ar studijų metų pradžia negu rugsėjo 1 diena, asmenys, tais pačiais kalendoriniais metais baigę bendrojo ugdymo progra […]

### x8b1d44e0286
Tool says: a time limit has passed.
Details: terminas 2023-12-31 ankstesnis už priėmimo datą 2025-12-09 | limit: 2023-12-31, adopted: 2025-12-09
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS IŠMOKŲ VAIKAMS ĮSTATYMO NR. I-621 2, 3, 4, 6, 9, 11, 12, 14, 16, 17, 18, 21 STRAIPSNIŲ, II SKYRIAUS PAVADINIMO IR PRIEDO PAKEITIMO ĮSTATYMAS

### x21128953d4e
Tool says: a time limit has passed.
Details: terminas 2023-12-31 ankstesnis už priėmimo datą 2025-12-09 | limit: 2023-12-31, adopted: 2025-12-09
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS IŠMOKŲ VAIKAMS ĮSTATYMO NR. I-621 2, 3, 4, 6, 9, 11, 12, 14, 16, 17, 18, 21 STRAIPSNIŲ, II SKYRIAUS PAVADINIMO IR PRIEDO PAKEITIMO ĮSTATYMAS

---

## LIETUVOS RESPUBLIKOS ATSINAUJINANČIŲ IŠTEKLIŲ ENERGETIKOS ĮSTATYMO NR. XI-1375 2, 3, 5, 6, 11, 13, 14, 15, 17, 18, 19, 20, 21, 30, 40, 41, 42, 49, 54, 56, 58, 6
Citing article, whole:
6 straipsnis. 13 straipsnio pakeitimas
1. Pakeisti 13 straipsnio 3 dalies 1 punktą ir jį išdėstyti taip:
„1) vėjo elektrinių, prijungtų prie elektros tinklų, kurioms šio įstatymo 20 straipsnyje nustatyta tvarka ir sąlygomis taikomas atsinaujinančių energijos išteklių naudojimo elektros energijai gaminti skatinimas, įrengtąją suminę galią padidinti iki 500 MW;“.
2. Pakeisti 13 straipsnio 3 dalies 2 punktą ir jį išdėstyti taip:
>>> „2) saulės šviesos energijos elektrinių, prijungtų prie elektros tinklų, įrengtąją suminę galią padidinti iki 10 MW, neįskaitant mažųjų elektrinių, kurių įrengtoji galia ne didesnė kaip 30 kW, kurioms leidimai plėtoti elektros energijos gamybos pajėgumus išduoti pagal prašymus, pateiktus iki 2012 m. gruodžio 31 d.;“.
3. Pakeisti 13 straipsnio 3 dalies 3 punktą ir jį išdėstyti taip:
„3) hidroelektrinių, prijungtų prie elektros tinklų, įrengtąją suminę galią padidinti iki 128 MW;“.
4. Pakeisti 13 straipsnio 4 dalį ir ją išdėstyti taip:
„4. Kai elektrinių įrengtoji suminė galia bent vienai iš numatytų rūšių elektrinių pasiekia šio straipsnio 3 dalyje nurodytų įrengtųjų galių dydžius, pradėtas ir nebaigtas skatinimo kvotų paskirstymas šiame įstatyme ir jo įgyvendinamuosiuose teisės aktuose numatytais būdais tos rūšies elektrinėms nutraukiamas. Energetikos ministerija ne vėliau kaip per mėnesį apie tai informuoja Vyriausybę ir, atsižvelgdama į Nacionalinės energetinės nepriklausomybės strategijos nuostatas, pateikia pasiūlymus dėl tolesnio tos rūšies atsinaujinančių energijos išteklių naudojimo elektros energijai gaminti.“
5. Pakeisti 13 straipsnio 5 dalį ir ją išdėstyti taip:
„5. Elektrinių, išskyrus elektros energiją gaminančių vartotojų elektrines, įrengtoji suminė galia apskaičiuojama kaip elektrinėms, kurioms šio įstatymo 20 straipsnyje nustatyta tvarka ir sąlygomis taikomas atsinaujinančių energijos išteklių naudojimo elektros energijai gaminti skatinimas, priskirtos įrengtosios suminės galios, nurodytos iki šio įstatymo įsigaliojimo ir vėliau šio įstatymo ir Elektros energetikos įstatymo nustatyta tvarka išduotuose galiojančiuose leidimuose plėtoti elektros energijos gamybos pajėgumus iš atsinaujinančių energijos išteklių ir leidimuose gaminti elektros energiją, suma. Valstybinės energetikos inspekcijos prie Energetikos ministerijos interneto svetainėje viešai skelbiama ir nuolat atnaujinama informacija apie priskirtas įrengtąsias sumines galias ir esamas laisvas skatinimo kvotas.“
6. Pakeisti 13 straipsnio 6 dalį ir ją išdėstyti taip:
„6. Elektros energiją gaminančių vartotojų saulės šviesos, vėjo ir biomasės energijos išteklius naudojančių elektrinių įrengtoji suminė galia apskaičiuojama kaip šių elektrinių įrengtųjų galių, nurodytų galiojančiuose leidimuose plėtoti elektros energijos gamybos pajėgumus, leidimuose gaminti elektros energiją ir prijungimo sąlygose, išduotose elektros energiją gaminantiems vartotojams, numatantiems plėsti (įrengti) atsinaujinančius energijos išteklius naudojančias elektrines, kurioms Elektros energetikos įstatymo 16 straipsnio 14 dalyje nustatyta tvarka leidimas plėtoti elektros energijos gamybos pajėgumus nereikalingas, suma. Valstybinė energetikos inspekcija prie Energetikos ministerijos skelbia ir nuolat atnaujina informaciją apie elektros energiją gaminančių vartotojų elektrinių įrengtąją suminę galią savo interneto svetainėje.“

### xafd2d76c7ef
Tool says: a time limit has passed.
Details: terminas 2012-12-31 ankstesnis už priėmimo datą 2017-07-04 | limit: 2012-12-31, adopted: 2017-07-04
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS ATSINAUJINANČIŲ IŠTEKLIŲ ENERGETIKOS ĮSTATYMO NR. XI-1375 2, 3, 5, 6, 11, 13, 14, 15, 17, 18, 19, 20, 21, 30, 40, 41, 42, 49, 54, 56, 58, 65 STRAIPSNIŲ PAKEITIMO, AŠTUNTOJO SKIRSN

---

## LIETUVOS RESPUBLIKOS VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO NR. I-549 PAKEITIMO ĮSTATYMO NR. XII-2512 1 IR 3 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Citing article, whole:
10 straipsnis. 1 straipsnyje išdėstyto Lietuvos Respublikos socialinio draudimo pensijų įstatymo 20 straipsnio pakeitimas
¶1 Pakeisti 1 straipsnyje išdėstyto Lietuvos Respublikos socialinio draudimo pensijų įstatymo 20 straipsnio 1 dalies 3 punktą ir jį išdėstyti taip:
>>> ¶2 „3) negauna kitų socialinio draudimo, valstybinių, šalpos pensijų (išskyrus šalpos pensijas už invalidų slaugą namuose, paskirtas iki 2004 m. balandžio 1 d., ir pensijų išmokas, mokamas pagal Pensijų kaupimo ir Lietuvos Respublikos profesinių pensijų kaupimo įstatymus), užsienio valstybės pensijų (išskyrus ankstyvą senatvės išmoką arba senatvės išmoką, paskirtas vadovaujantis Europos Sąjungos socialinės apsaugos sistemų koordinavimo reglamentų ar Lietuvos Respublikos tarptautinių sutarčių nuostatomis dėl pensijų mokėjimo), nuolatinių pensinio pobūdžio išmokų už asmens darbo pobūdį (valstybinės signataro rentos, artistų rentos arba kompensacinės išmokos teatrų ir koncertinių įstaigų kūrybiniams darbuotojams (profesionaliojo scenos meno įstaigų kūrybiniams darbuotojams), kompensacijos už ypatingas darbo sąlygas ir pan.), mokamų iš valstybės biudžeto ar Valstybinio socialinio draudimo fondo biudžeto, netekto darbingumo periodinės kompensacijos, šalpos kompensacijos, nedarbo socialinio draudimo, dalinio darbo ar priešpensinės bedarbio išmokos;“.

### xee4126f2853
Tool says: a time limit has passed.
Details: terminas 2004-04-01 ankstesnis už priėmimo datą 2017-12-12 | limit: 2004-04-01, adopted: 2017-12-12
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO NR. I-549 PAKEITIMO ĮSTATYMO NR. XII-2512 1 IR 3 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

---

## Lietuvos Respublikos vienišo asmens išmokos įstatymas
Citing article, whole:
1 straipsnis. Įstatymo paskirtis ir taikymas
1. Šis įstatymas nustato vienišo asmens išmokos, kurios tikslas – suteikti papildomą valstybės finansinę paramą vienišiems asmenims, dydį, finansavimo šaltinį, skyrimo ir mokėjimo sąlygas.
>>> 2. Šis įstatymas taikomas pilnamečiams asmenims ir emancipuotiems nepilnamečiams asmenims, kuriems yra nustatytas 55 procentų ir mažesnis darbingumo lygis (iki 2005 m. liepos 1 d. pripažinti I, II ar III grupės invalidais), neįgalumo lygis arba kurie yra sukakę Lietuvos Respublikos socialinio draudimo pensijų įstatyme nustatytą socialinio draudimo senatvės pensijos amžių (toliau – senatvės pensijos amžius).
3. Šiame įstatyme vartojamos sąvokos suprantamos taip, kaip jos apibrėžtos Lietuvos Respublikos neįgaliųjų socialinės integracijos įstatyme, Socialinio draudimo pensijų įstatyme ir Šalpos pensijų įstatyme.

### x43c40734f64
Tool says: a time limit has passed.
Details: terminas 2005-07-01 ankstesnis už priėmimo datą 2021-05-27 | limit: 2005-07-01, adopted: 2021-05-27
Adopted / register number of the citing law: Lietuvos Respublikos vienišo asmens išmokos įstatymas

---

## Lietuvos Respublikos prokuratūros įstatymas
Citing article, whole:
48 straipsnis. Grąžinimas į tarnybą
1. Asmuo, supažindintas su generalinio prokuroro įsakymu dėl atleidimo iš tarnybos, gali šį įsakymą apskųsti teismui per vieną mėnesį nuo atleidimo dienos. Ginčai dėl prokurorų atleidimo iš tarnybos sprendžiami Administracinių bylų teisenos įstatymo nustatyta tvarka.
2. Jei teismas prokuroro atleidimą iš tarnybos pripažino neteisėtu ir prokurorą grąžino į eitas pareigas, prokurorui sumokamas jo vidutinis mėnesinis darbo užmokestis už priverstinės pravaikštos laiką nuo neteisėto atleidimo iš tarnybos dienos iki teismo sprendimo įvykdymo dienos.
3. Jei teismas prokuroro atleidimą iš tarnybos pripažino neteisėtu ir nustatė, kad į eitas pareigas jis negali būti grąžintas dėl prokuratūros darbo organizavimo pakeitimų arba dėl kitų svarbių priežasčių, prokurorui priteisiama šio Įstatymo 47 straipsnyje nustatyto dydžio išeitinė išmoka ir vidutinis mėnesinis darbo užmokestis už priverstinės pravaikštos laiką nuo neteisėto atleidimo iš tarnybos dienos iki teismo sprendimo įsigaliojimo dienos. Šiuo atveju laikoma, kad prokuroras iš tarnybos atleistas pagal šio Įstatymo 44 straipsnio 1 dalies 1 punktą kaip atsistatydinęs savo prašymu nuo teismo sprendimo įsigaliojimo dienos.
>>> 4. Generalinis prokuroras, remdamasis šio straipsnio 2 ir 3 dalyse nurodytais teismo sprendimais, privalo panaikinti neteisėtą įsakymą dėl prokuroro atleidimo iš tarnybos ir šio įsakymo pagrindus.
Devintasis skirsnis
PROKURORŲ SOCIALINĖS GARANTIJOS

### 00f46bc1328f
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos generalinis prokuroras“, kuri paskutinį teisės aktą registre priėmė 2013-11-13
Register: „Lietuvos Respublikos generalinis prokuroras“ adopted 82 acts, the first 1999-12-29, the last 2013-11-13.
Adopted / register number of the citing law: Lietuvos Respublikos prokuratūros įstatymas

---

## LIETUVOS RESPUBLIKOS VYRIAUSIOSIOS TARNYBINĖS ETIKOS KOMISIJOS ĮSTATYMO NR. X-1666 5, 6, 12, 13, 15, 16, 18, 20, 23, 24^1 IR 25 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Citing article, whole:
5 straipsnis. 15 straipsnio pakeitimas
Pakeisti 15 straipsnį ir jį išdėstyti taip:
„15 straipsnis. VTEK narių darbo apmokėjimas, socialinės garantijos ir garantijos atleidus iš pareigų
1. Ne visą darbo dieną VTEK dirbančiam VTEK nariui už darbą atliekant VTEK nario pareigas apmokama atsižvelgiant į jo faktiškai dirbtą darbo laiką.
>>> 2. VTEK nariui, kurio kadencija pasibaigia (jeigu jis nepaskiriamas antrai kadencijai) arba įgaliojimai nutrūksta šio įstatymo 14 straipsnio 1 dalies 3 punkte nustatytu pagrindu, išmokama trijų mėnesių jo vidutinio darbo užmokesčio dydžio išeitinė išmoka. VTEK nariui mirus jo šeimos nariams (sutuoktiniui, partneriui, sugyventiniui, jeigu jis nurodytas VTEK nario privačių interesų deklaracijoje, nepilnamečiams vaikams (įvaikiams), iki jiems sukaks 18 metų, taip pat vaikams (įvaikiams), jeigu jie mokosi pagal bendrojo ugdymo programą, pagal formaliojo profesinio mokymo programą pirmajai kvalifikacijai įgyti ar studijuoja aukštojoje mokykloje pagal nuolatinės studijų formos programą (įskaitant ir akademinių atostogų laikotarpį), iki jiems sukaks 24 metai, mirusiojo vaikams (įvaikiams), vyresniems kaip 18 metų, jeigu jie pripažinti neįgaliaisiais (iki 2005 m. liepos 1 d. – invalidais) iki 18 metų, mirusiojo vaikams, gimusiems po jo mirties, tėvui (įtėviui), motinai (įmotei)) išmokama lygiomis dalimis VTEK nario trijų mėnesių vidutinio darbo užmokesčio dydžio kompensacija.
3. VTEK narys turi teisę Lietuvos Respublikos valstybės tarnybos įstatymo nustatyta tvarka atkurti valstybės tarnautojo statusą, išskyrus atvejus, kai VTEK nario įgaliojimai nutrūksta šio įstatymo 14 straipsnio 1 dalies 5–8 punktuose nustatytais pagrindais.“

### x4ced89338e7
Tool says: a time limit has passed.
Details: terminas 2005-07-01 ankstesnis už priėmimo datą 2023-09-19 | limit: 2005-07-01, adopted: 2023-09-19
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS VYRIAUSIOSIOS TARNYBINĖS ETIKOS KOMISIJOS ĮSTATYMO NR. X-1666 5, 6, 12, 13, 15, 16, 18, 20, 23, 24^1 IR 25 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

---

## LIETUVOS RESPUBLIKOS APLINKOS APSAUGOS ĮSTATYMO NR. I-2223 15, 19, 19^1, 19^2, 19^3, 37, 47, 55, 56, 81, 89 STRAIPSNIŲ IR PRIEDO PAKEITIMO IR ĮSTATYMO PAPILDYMO
Citing article, long: the part in question whole, the rest shortened:
4 straipsnis. 19^2 straipsnio pakeitimas
1. Pakeisti 19^2 straipsnio 5 dalies 3 punktą ir jį išdėstyti taip:
„3) yra įsiteisėjęs teismo sprendimas, panaikinantis atrankos išvadą dėl poveikio aplinkai vertinimo arba sprendimą dėl planuojamos ūkinės veiklos poveikio aplinkai, paga […]
2. Pakeisti 19^2 straipsnio 5 dalies 4 punktą ir jį išdėstyti taip:
„4) nėra atrankos išvados dėl poveikio aplinkai vertinimo arba sprendimo dėl planuojamos ūkinės veiklos poveikio aplinkai, pagal kurį planuojama ūkinė veikla atitinka tei […]
3. Pakeisti 19^2 straipsnio 7 dalies 2 punktą ir jį išdėstyti taip:
„2) po sprendimo priimti paraišką taršos leidimui gauti ar pakeisti priėmimo yra įsiteisėjęs teismo sprendimas, panaikinantis atrankos išvadą dėl poveikio aplinkai vertin […]
4. Pakeisti 19^2 straipsnio 7 dalies 3 punktą ir jį išdėstyti taip:
„3) nebegalioja atrankos išvada dėl poveikio aplinkai vertinimo arba sprendimas dėl planuojamos ūkinės veiklos poveikio aplinkai, pagal kurį planuojama ūkinė veikla atiti […]
5. Pakeisti 19^2 straipsnio 9 dalies 1 punktą ir jį išdėstyti taip:
„1) fizinio ar juridinio asmens prašymu, jeigu dėl ūkinės veiklos pakeitimo atsiranda prievolė arba nelieka prievolės turėti atitinkamą taršos leidimo specialiąją dalį (d […]
6. Pakeisti 19^2 straipsnio 9 dalies 4 punktą ir jį išdėstyti taip:
„4) NVS centras, vykdydamas Visuomenės sveikatos priežiūros įstatymo priskirtas funkcijas kvapų valdymo srityje, per 12 mėnesių 2 kartus nustato, kad fizinis ar juridinis […]
7. Pakeisti 19^2 straipsnio 9 dalies 5 punktą ir jį išdėstyti taip:
„5) fiziniam ar juridiniam asmeniui per 12 mėnesių 2 kartus pažeidus taršos leidimo sąlygas, susijusias su neleistinu teršalų išmetimu, atliekų susidarymu, laikymu ar apd […]
8. Pakeisti 19^2 straipsnio 11 dalies 8 punktą ir jį išdėstyti taip:
„8) yra įsiteisėjęs teismo sprendimas, panaikinantis atrankos išvadą dėl poveikio aplinkai vertinimo arba sprendimą dėl planuojamos ūkinės veiklos poveikio aplinkai, paga […]
9. Pakeisti 19^2 straipsnio 11 dalies 9 punktą ir jį išdėstyti taip:
„9) Aplinkos apsaugos departamentas prie Aplinkos ministerijos, vykdydamas Aplinkos apsaugos valstybinės kontrolės įstatyme nustatytas funkcijas, per 12 mėnesių 3 kartus  […]
10. Papildyti 19^2 straipsnio 11 dalį 11 ir 12 punktais:
„11) taršos leidimo turėtojas nebeturi teisės valdyti ar naudoti taršos leidime nurodytai ūkinei veiklai naudojamą nekilnojamąjį turtą ar jo dalį ir (ar) įrenginį ar jo d […]
>>> 12) neįvykdytas aplinkos ministro įgaliotos institucijos reikalavimas šios institucijos vadovo nustatyta tvarka per 20 darbo dienų nuo reikalavimo pateikimo dienos pateikti informaciją, reikalingą Aplinkos apsaugos įstatymo Nr. I-2223 1, 6, 19, 19^1, 19^2, 55 straipsnių ir priedo pakeitimo ir Įstatymo papildymo 19^3 straipsniu įstatymo Nr. XIII-704 9 straipsnio 4 dalyje nustatytos prievolės Aplinkos apsaugos įstatymo 19^2 straipsnio antrojoje dalyje nurodyto įrenginio (jo dalies, kelių įrenginių ar jų dalių) eksploatavimui iki 2014 m. liepos 1 d. išduotus taršos integruotos prevencijos ir kontrolės leidimus pakeisti Taršos leidimų taisyklių reikalavimus atitinkančiu taršos leidimu, turinčiu atitinkamas specialiąsias dalis. Šio punkto nuostatos netaikomos, jeigu šiuo pagrindu priimtas sprendimas panaikinti taršos leidimo galiojimą galėtų sukelti visuomenės interesams didesnę žalą (sutrikdyti viešąjį vandens tiekimą, nuotekų tvarkymą, centralizuotą šilumos ar elektros energijos tiekimą, mišrių komunalinių atliekų tvarkymą), negu tęsiamos ūkinės veiklos daromas poveikis.“
11. Pakeisti 19^2 straipsnio 12 dalį ir ją išdėstyti taip:
„Aplinkos ministro nustatyta tvarka nustačius šio straipsnio vienuoliktosios dalies 2, 3, 4, 6, 7, 8, 10, 11 ir 12 punktuose nurodytas aplinkybes, fizinis ar juridinis as […]

### x33bf79e1394
Tool says: a time limit has passed.
Details: terminas 2014-07-01 ankstesnis už priėmimo datą 2022-06-30 | limit: 2014-07-01, adopted: 2022-06-30
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS APLINKOS APSAUGOS ĮSTATYMO NR. I-2223 15, 19, 19^1, 19^2, 19^3, 37, 47, 55, 56, 81, 89 STRAIPSNIŲ IR PRIEDO PAKEITIMO IR ĮSTATYMO PAPILDYMO 20^1, 58^1 sTRAIPSNIAIS ĮSTATYMAS

---

## Lietuvos Respublikos 2018 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas
Citing article, whole:
12 straipsnis. Valstybinių aukštųjų mokyklų ir valstybinių profesinio mokymo įstaigų skolinimosi limitai
>>> ¶1 2018 metais valstybinės aukštosios mokyklos ir valstybinės profesinio mokymo įstaigos gali pasirašyti paskolų sutartis ir kitus įsipareigojamuosius skolos dokumentus, suteikiančius teisę skolintis ne daugiau kaip 33 000 tūkst. eurų. 2018 metais valstybinių aukštųjų mokyklų ir valstybinių profesinio mokymo įstaigų pasiskolintų (išimtų) lėšų pagal 2018 ir ankstesniais metais pasirašytas paskolų sutartis ir kitus įsipareigojamuosius skolos dokumentus limitas – 18 000 tūkst. eurų. Švietimo ir mokslo ministerija paskirsto šiame straipsnyje nurodytus skolinimosi limitus valstybinėms aukštosioms mokykloms ir valstybinėms profesinio mokymo įstaigoms savo nustatyta tvarka. Valstybinės aukštosios mokyklos ir valstybinės profesinio mokymo įstaigos už prisiimtus skolinius įsipareigojimus atsiskaito Švietimo ir mokslo ministerijai jos nustatyta tvarka.

### ed8983e99933
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos švietimo ir mokslo ministerija“, kuri paskutinį teisės aktą registre priėmė 2018-12-27
Register: „Lietuvos Respublikos švietimo ir mokslo ministerija“ adopted 5483 acts, the first 1994-08-26, the last 2018-12-27.
Adopted / register number of the citing law: Lietuvos Respublikos 2018 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas

---

## Lietuvos Respublikos valstybės kontrolės įstatymas
Citing article, whole:
21 straipsnis. Valstybės kontrolieriaus pavaduotojų skyrimo ir atleidimo tvarka
>>> 1. Valstybės kontrolieriaus pavaduotojus 5 metų kadencijai valstybės kontrolieriaus teikimu skiria ir šio straipsnio 6 dalyje nustatytais pagrindais prieš terminą iš pareigų atleidžia Respublikos Prezidentas.
2. Tas pats asmuo valstybės kontrolieriaus pavaduotoju gali būti skiriamas ne daugiau kaip dviem kadencijoms iš eilės.
>>> 3. Valstybės kontrolieriaus pavaduotoju gali būti skiriamas nepriekaištingos reputacijos Lietuvos Respublikos pilietis, turintis aukštąjį universitetinį ar jam prilygintą išsilavinimą, mokantis valstybinę lietuvių kalbą, turintis ne mažesnę kaip 3 metų vadovaujamojo darbo patirtį ir ne mažesnį kaip 5 metų audito, teisinio, ekonominio, viešojo administravimo, vadybos ir (ar) finansinio ar šių sričių pedagoginio darbo stažą.
>>> 4. Valstybės kontrolieriaus pavaduotojai, prieš pradėdami eiti pareigas, prisiekia Lietuvos Respublikai. Valstybės kontrolieriaus pavaduotojo priesaiką priima Respublikos Prezidentas.
>>> 5. Valstybės kontrolieriaus pavaduotojo įgaliojimai nutrūksta, kai:
1) pasibaigia kadencija;
2) valstybės kontrolieriaus pavaduotojas miršta;
3) valstybės kontrolieriaus pavaduotojas į kitas pareigas paskiriamas Seimo ar Respublikos Prezidento arba Seimo pritarimu ar Respublikos Prezidento pritarimu.
>>> 6. Valstybės kontrolieriaus pavaduotojas atleidžiamas iš pareigų, kai:
1) atsistatydina, išskyrus šio straipsnio 7 dalyje numatytą išimtį;
2) dėl sveikatos būklės nebegali eiti pareigų;
3) įsiteisėja apkaltinamasis teismo nuosprendis;
4) Pilietybės įstatymo nustatyta tvarka praranda Lietuvos Respublikos pilietybę;
5) sulaužo priesaiką.
>>> 7. Valstybės kontrolieriaus pavaduotojas atsistatydinimo pareiškimą įteikia valstybės kontrolieriui. Sprendimas dėl valstybės kontrolieriaus pavaduotojo atsistatydinimo pareiškimo priimamas per 30 kalendorinių dienų nuo atsistatydinimo pareiškimo įteikimo dienos. Per šį laiką nepriėmus sprendimo patenkinti valstybės kontrolieriaus pavaduotojo atsistatydinimo pareiškimą arba per šį laiką priėmus sprendimą nepriimti valstybės kontrolieriaus pavaduotojo atsistatydinimo pareiškimo, valstybės kontrolieriaus pavaduotojas toliau eina pareigas, jeigu per 15 kalendorinių dienų nuo nepriimto sprendimo termino pabaigos arba nuo priimto sprendimo nepriimti atsistatydinimo neįteikia pakartotinio atsistatydinimo pareiškimo. Įteikus pakartotinį atsistatydinimo pareiškimą, valstybės kontrolieriaus pavaduotojo įgaliojimai laikomi pasibaigusiais nuo dienos, einančios po pakartotinio atsistatydinimo pareiškimo įteikimo dienos.
8. Atleisti valstybės kontrolieriaus pavaduotoją iš pareigų šio straipsnio 6 dalies 2 punkte nustatytu pagrindu gali Respublikos Prezidentas valstybės kontrolieriaus teikimu.
9. Atleisti valstybės kontrolieriaus pavaduotoją iš pareigų dėl sveikatos būklės Respublikos Prezidentas gali tik šio įstatymo 20 straipsnio 8 dalyje nurodytomis sąlygomis.
10. Pasibaigus valstybės kontrolieriaus pavaduotojo kadencijai arba jam atsistatydinus, jeigu valstybės kontrolieriaus pavaduotojo pareigas jis ėjo ne daugiau kaip 4 metus, valstybės kontrolieriaus pavaduotojui išmokama dviejų mėnesių jo vidutinio darbo užmokesčio dydžio išeitinė išmoka, o jeigu valstybės kontrolieriaus pavaduotojo pareigas jis ėjo ne mažiau kaip 4 metus, – keturių mėnesių jo vidutinio darbo užmokesčio dydžio išeitinė išmoka.
11. Iš pareigų atleistam šio straipsnio 6 dalies 2 punkte nustatytu pagrindu valstybės kontrolieriaus pavaduotojui išmokama keturių mėnesių jo vidutinio darbo užmokesčio dydžio išeitinė išmoka. Ši išmoka išmokama ne vėliau kaip per vieną mėnesį nuo valstybės kontrolieriaus pavaduotojo atleidimo dienos.
12. Šio straipsnio 10 dalyje nustatyta išeitinė išmoka pradedama mokėti praėjus mėnesiui nuo valstybės kontrolieriaus pavaduotojo kadencijos pabaigos arba jo atsistatydinimo dienos ir mokama kas mėnesį lygiomis dalimis. Šios išmokos mokėjimas nutraukiamas, jeigu asmuo pradeda eiti valstybės politiko, valstybės pareigūno arba valstybės tarnautojo pareigas arba priimamas į darbą valstybės ar savivaldybės įstaigoje, išlaikomoje iš valstybės ar savivaldybės biudžeto, Valstybinio socialinio draudimo fondo biudžeto ar iš kitų valstybės įsteigtų fondų lėšų, valstybės ar savivaldybės įmonėje, viešojoje įstaigoje, kurių savininkė yra valstybė arba savivaldybė, ar Lietuvos banke. Jeigu asmuo pradeda eiti šioje dalyje nurodytas pareigas ne pirmą mėnesio dieną, išeitinė išmoka mokama tik už to mėnesio dienas iki priėmimo į valstybės politiko, valstybės pareigūno arba valstybės tarnautojo pareigas ar priėmimo į darbą valstybės ar savivaldybės įstaigoje, išlaikomoje iš valstybės ar savivaldybės biudžeto, Valstybinio socialinio draudimo fondo biudžeto ar iš kitų valstybės įsteigtų fondų lėšų, valstybės ar savivaldybės įmonėje, viešojoje įstaigoje, kurių savininkė yra valstybė arba savivaldybė, ar Lietuvos banke dienos. Asmeniui mirus, iki jo mirties dienos neišmokėta išeitinės išmokos dalis, priklausanti asmeniui už tą mėnesį, kurį jis mirė, išmokama įpėdiniui, pateikusiam paveldėjimo dokumentus.

### fcb05ddbcbbd
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos valstybės kontrolierius“, kuri paskutinį teisės aktą registre priėmė 2013-09-09
Register: „Lietuvos Respublikos valstybės kontrolierius“ adopted 10 acts, the first 2002-02-21, the last 2013-09-09.
Adopted / register number of the citing law: Lietuvos Respublikos valstybės kontrolės įstatymas

### 6e93ca7dc330
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos valstybės kontrolierius“, kuri paskutinį teisės aktą registre priėmė 2013-09-09
Register: „Lietuvos Respublikos valstybės kontrolierius“ adopted 10 acts, the first 2002-02-21, the last 2013-09-09.
Adopted / register number of the citing law: Lietuvos Respublikos valstybės kontrolės įstatymas

### df2be1dcf807
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos valstybės kontrolierius“, kuri paskutinį teisės aktą registre priėmė 2013-09-09
Register: „Lietuvos Respublikos valstybės kontrolierius“ adopted 10 acts, the first 2002-02-21, the last 2013-09-09.
Adopted / register number of the citing law: Lietuvos Respublikos valstybės kontrolės įstatymas

### 8322485f6f73
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos valstybės kontrolierius“, kuri paskutinį teisės aktą registre priėmė 2013-09-09
Register: „Lietuvos Respublikos valstybės kontrolierius“ adopted 10 acts, the first 2002-02-21, the last 2013-09-09.
Adopted / register number of the citing law: Lietuvos Respublikos valstybės kontrolės įstatymas

### 6b3d55aadff1
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos valstybės kontrolierius“, kuri paskutinį teisės aktą registre priėmė 2013-09-09
Register: „Lietuvos Respublikos valstybės kontrolierius“ adopted 10 acts, the first 2002-02-21, the last 2013-09-09.
Adopted / register number of the citing law: Lietuvos Respublikos valstybės kontrolės įstatymas

### 66e6d3d1b833
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos valstybės kontrolierius“, kuri paskutinį teisės aktą registre priėmė 2013-09-09
Register: „Lietuvos Respublikos valstybės kontrolierius“ adopted 10 acts, the first 2002-02-21, the last 2013-09-09.
Adopted / register number of the citing law: Lietuvos Respublikos valstybės kontrolės įstatymas

---

## LIETUVOS RESPUBLIKOS APLINKOS APSAUGOS ĮSTATYMO NR. I-2223 1, 37, 40^1, 47, 51, 87, 95^2, 109^1, 110, 122^4 STRAIPSNIŲ IR PRIEDO PAKEITIMO, ĮSTATYMO PAPILDYMO 1
Citing article, whole:
22 straipsnis. Įstatymo įsigaliojimas, įgyvendinimas ir taikymas
1. Šis įstatymas, išskyrus 2, 4, 5, 9, 14, 17 ir 21 straipsnius, įsigalioja 2026 m. sausio 13 d.
2. Šio įstatymo 2, 9 ir 21 straipsniai įsigalioja 2026 m. gegužės 21 d.
3. Šio įstatymo 4, 14 ir 17 straipsniai įsigalioja 2026 m. rugpjūčio 1 d.
4. Šio įstatymo 5 straipsnis įsigalioja 2026 m. lapkričio 1 d.
5. Lietuvos Respublikos Vyriausybė iki 2026 m. spalio 31 d. priima šio įstatymo 5 straipsnio įgyvendinamąjį teisės aktą.
6. Iki 2026 m. liepos 31 d. pradėtos atsakomybės už Lietuvos Respublikos aplinkos apsaugos įstatymo 110^2 straipsnyje nustatytus pažeidimus taikymo procedūros ir pažeidimų nagrinėjimo ir nuobaudų skyrimo procedūros baigiamos vadovaujantis iki 2026 m. liepos 31 d. galiojusiomis Aplinkos apsaugos įstatymo teisinio reguliavimo nuostatomis.
7. Iki 2026 m. spalio 31 d. pradėtos atsakomybės už Aplinkos apsaugos įstatymo 109^1 straipsnio aštuntojoje dalyje nustatytus pažeidimus taikymo procedūros ir pažeidimų nagrinėjimo ir nuobaudų skyrimo procedūros baigiamos vadovaujantis iki 2026 m. spalio 31 d. galiojusiomis Aplinkos apsaugos įstatymo teisinio reguliavimo nuostatomis.
>>> 8. Šio įstatymo 3, 6, 7 ir 17 straipsniai veiklos vykdytojams, kurie ne vėliau kaip 2020 m. gruodžio 31 d. pagal atitinkamai 2013 m. birželio 26 d. Europos Parlamento ir Tarybos direktyvos 2013/34/ES dėl tam tikrų rūšių įmonių metinių finansinių ataskaitų, konsoliduotųjų finansinių ataskaitų ir susijusių pranešimų, kuria iš dalies keičiama Europos Parlamento ir Tarybos direktyva 2006/43/EB ir panaikinamos Tarybos direktyvos 78/660/EEB ir 83/349/EEB, 3 straipsnio 1 ar 2 dalį buvo įsisteigę kaip labai mažos ir mažosios įmonės ir atitiko 2013 m. birželio 26 d. Europos Parlamento ir Tarybos direktyvos 2013/34/ES 3 straipsnio 1 ir 2 dalyse nurodytus kriterijus, taikomi nuo 2026 m. birželio 30 d., išskyrus atvejus, kai tai susiję su produktais, kuriems taikomas 2010 m. spalio 20 d. Europos Parlamento ir Tarybos reglamento (ES) Nr. 995/2010, kuriuo nustatomos veiklos vykdytojų, pateikiančių rinkai medieną ir medienos produktus, priedas.
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
Respublikos Prezidentas Gitanas Nausėda

### xdbf4ed97423
Tool says: a time limit has passed.
Details: terminas 2020-12-31 ankstesnis už priėmimo datą 2025-12-23 | limit: 2020-12-31, adopted: 2025-12-23
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS APLINKOS APSAUGOS ĮSTATYMO NR. I-2223 1, 37, 40^1, 47, 51, 87, 95^2, 109^1, 110, 122^4 STRAIPSNIŲ IR PRIEDO PAKEITIMO, ĮSTATYMO PAPILDYMO 110^2, 110^3, 110^4, 118^2, 125^1 STRAIPS

---

## Lietuvos Respublikos krizių valdymo ir civilinės saugos įstatymas
Citing article, whole:
30 straipsnis. Valstybės institucijų ir įstaigų valstybės tarnautojų, darbuotojų, profesinės karo tarnybos karių, žvalgybos pareigūnų ir kitų asmenų pasitelkimas
1. Kai reikia specialių žinių, Nacionalinis krizių valdymo centras jam nustatytoms funkcijoms atlikti turi teisę laikinai, bet ne ilgiau kaip vienų metų laikotarpiui pasitelkti reikiamas kompetencijas turinčių valstybės institucijų ar įstaigų valstybės tarnautojų ir (ar) darbuotojų, profesinės karo tarnybos karių ir žvalgybos pareigūnų.
>>> 2. Gavęs Nacionalinio krizių valdymo centro vadovo rašytinį prašymą, kuriame nurodyta informacija apie Nacionalinio krizių valdymo centro poreikį pasitelkti reikiamas kompetencijas turinčių valstybės institucijos ar įstaigos valstybės tarnautojų ir (ar) darbuotojų, profesinės karo tarnybos karių ar žvalgybos pareigūnų ir jų pasitelkimo laikotarpį ir kai yra šio straipsnio [[3 dalyje]] nustatytos sąlygos, valstybės institucijos ar įstaigos, kurioje numatomi pasitelkti valstybės tarnautojai ir (ar) darbuotojai, profesinės karo tarnybos kariai ar žvalgybos pareigūnai eina pareigas (tarnauja, dirba), vadovas ne vėliau kaip per 5 darbo dienas nuo šio prašymo gavimo dienos:
1) atleidžia valstybės tarnautojus nuo pareigos atlikti pareigybės aprašyme nustatytas funkcijas ir paveda vykdyti Nacionalinio krizių valdymo centro vadovo arba jo įgalioto asmens pavestas užduotis;
2) atleidžia darbuotojus nuo pareigos dirbti ir paveda vykdyti Nacionalinio krizių valdymo centro vadovo arba jo įgalioto asmens pavestas užduotis;
3) atleidžia profesinės karo tarnybos karius ir žvalgybos pareigūnus nuo tarnybos (funkcijų) vykdymo ir paveda profesinės karo tarnybos kariams vykdyti Nacionalinio krizių valdymo centro vadovo arba jo įgalioto asmens pavestas užduotis, o žvalgybos pareigūnams – Nacionalinio krizių valdymo centro vadovo ar jo įgalioto asmens su žvalgybos institucijos, kurioje žvalgybos pareigūnas atlieka tarnybą, vadovu suderintas ir jų pavestas užduotis.
3. Šio straipsnio 2 dalyje nustatytais atvejais valstybės tarnautojai, darbuotojai, profesinės karo tarnybos kariai ir žvalgybos pareigūnai pasitelkiami tik šiomis sąlygomis:
1) yra valstybės tarnautojų, darbuotojų, profesinės karo tarnybos karių ir žvalgybos pareigūnų rašytinis sutikimas būti pasitelktiems (šio sutikimo nereikia, kai gresia ar susidaro krizė ar ekstremalioji situacija, taip pat paskelbiama ekstremalioji situacija);
2) gresiant ar susidarius krizei ar ekstremaliajai situacijai, taip pat paskelbus ekstremaliąją situaciją valstybės tarnautojai, darbuotojai, profesinės karo tarnybos kariai ir žvalgybos pareigūnai pasitelkiami be jų rašytinio sutikimo ne ilgiau, negu trunka krizė ar ekstremalioji situacija;
3) Nacionalinio krizių valdymo centro vadovas valstybės tarnautojų, darbuotojų, profesinės karo tarnybos karių ir žvalgybos pareigūnų pasitelkimo klausimą suderina su valstybės institucijų ir įstaigų vadovais.
4. Šio straipsnio 2 dalyje nustatyta tvarka pavedus valstybės tarnautojams, darbuotojams, profesinės karo tarnybos kariams, žvalgybos pareigūnams vykdyti užduotis, šių asmenų pasitelkimas įforminamas Vyriausybės kanclerio įsakymu, kuriame nurodomas ir šių asmenų pasitelkimo laikotarpis. Pasitelktiems valstybės tarnautojams, darbuotojams, profesinės karo tarnybos kariams, žvalgybos pareigūnams garantuojamos einamos pareigos, ne mažesnis, negu iki pasitelkimo jiems nustatytas, darbo užmokestis ir ne mažesnės, negu iki pasitelkimo priklausiusios, socialinės garantijos.
5. Pasitelkti valstybės tarnautojai, darbuotojai, profesinės karo tarnybos kariai pasitelkimo laikotarpiu yra pavaldūs ir atskaitingi Nacionalinio krizių valdymo centro vadovui arba jo įgaliotam asmeniui ir pagal kompetenciją atlieka Nacionalinio krizių valdymo centro vadovo arba jo įgalioto asmens pavestas užduotis. Žvalgybos pareigūnai pasitelkimo laikotarpiu yra pavaldūs ir atskaitingi žvalgybos institucijos, kurioje atlieka tarnybą, vadovui ir Nacionalinio krizių valdymo centro vadovui arba jo įgaliotam asmeniui ir pagal kompetenciją atlieka Nacionalinio krizių valdymo centro vadovo ar jo įgalioto asmens su žvalgybos institucijos, kurioje žvalgybos pareigūnas atlieka tarnybą, vadovu suderintas ir jų pavestas užduotis.
6. Pasitelkimo laikotarpiu pasitelktų valstybės tarnautojų, darbuotojų, profesinės karo tarnybos karių, žvalgybos pareigūnų darbo laiko apskaitą tvarko Vyriausybės kanceliarija. Pasitelktiems valstybės tarnautojams, darbuotojams, profesinės karo tarnybos kariams, žvalgybos pareigūnams ne mažesnį, negu iki pasitelkimo jiems nustatytą, darbo užmokestį moka ir kitas, ne mažesnes, negu iki pasitelkimo jiems priklausiusias, socialines garantijas užtikrina valstybės institucija ar įstaiga, iš kurios buvo pasitelkti valstybės tarnautojai, darbuotojai, profesinės karo tarnybos kariai ir žvalgybos pareigūnai, vadovaudamasi valstybės tarnautojų, darbuotojų, profesinės karo tarnybos karių, žvalgybos pareigūnų tarnybą (darbą) ir socialines garantijas reglamentuojančiais teisės aktais.
7. Bendradarbiavimo sutartyse nustatytomis sąlygomis ir tvarka mokslo ir studijų institucijų atstovai, kiti reikalingas kompetencijas turintys asmenys, verslą vienijančios organizacijos ar jų nariai gali būti pasitelkiami padėti krizių valdymo ir civilinės saugos sistemos subjektams atlikti funkcijas, susijusias su krizių, ekstremaliųjų įvykių ir ekstremaliųjų situacijų prevencija, valdymu ir jų padarinių šalinimu.

### cabf4c5d1d8e
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 30 str. 2 d. siunčia į 30 str. 3 d., o 30 str. 3 d. ( krizių valdymo ir civilinės saugos įstatymas) siunčia atgal į 30 str. 2 d.
Reference: „3 dalyje“ at 30 str. 2 d.
The other provision (30 str. 3 d.): Šio straipsnio 2 dalyje nustatytais atvejais valstybės tarnautojai, darbuotojai, profesinės karo tarnybos kariai ir žvalgybos pareigūnai pasitelkiami tik šiomis sąlygomis:
Adopted / register number of the citing law: Lietuvos Respublikos krizių valdymo ir civilinės saugos įstatymas

---

## Lietuvos Respublikos energetikos įstatymas
Citing article, whole:
19 straipsnis. Energijos kainos
1. Energetikos sektoriuje kainos yra sutartinės ir valstybės reguliuojamos. Kainos reguliuojamos tvirtinant paslaugų ar energijos kainas, nustatant jų viršutines ribas ar kainų reguliavimo tvarką. Valstybės reguliuojamų kainų reguliavimo principai nustatomi šiame įstatyme ir atskirus energetikos sektorius reglamentuojančiuose įstatymuose.
2. Nustatant valstybės reguliuojamas kainas, turi būti numatytos būtinos energijos išteklių gavybos, energijos gamybos, pirkimo, perdavimo, skirstymo, tiekimo ir šio įstatymo 8 straipsnio 18 dalyje numatytos išlaidos, įvertinta protingumo kriterijus atitinkanti investicijų grąža ir (ar) nuosavybės grąža, taip pat gali būti atsižvelgiama į energetikos sektoriaus plėtrą ir energijos efektyvumą, viešuosius interesus atitinkančių paslaugų teikimą. Energetikos įmonėms, diegiant energetikos inovacijas, su šia veikla susijusios išlaidos pripažįstamos pagrįstomis, vadovaujantis Tarybos nustatyta tvarka, atsižvelgiant į vartotojų interesus, kad inovacijomis būtų siekiama energetikos sektoriaus efektyvumo, lankstumo ir tvarumo.
>>> 3. Valstybės reguliuojamos kainos turi būti skelbiamos viešai ne vėliau kaip prieš mėnesį iki jų taikymo pradžios ir taikomos nuo mėnesio pirmos dienos, išskyrus šio įstatymo [[19^1 straipsnio 3 dalies 4 punkte]] ir kituose įstatymuose nurodytus atvejus.
3^1. Energetikos įmonės prie su energetikos inovacijų plėtojimu susijusių išlaidų ne mažesne dalimi, negu skyrė Taryba šio straipsnio 2 dalyje nustatyta tvarka, turi prisidėti ir iš nuosavų lėšų.

### 4cf204dff4a8
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 19 str. 3 d. siunčia į 19^1 str. 3 d. 4 p., o 19^1 str. 3 d. 3 p. ( energetikos įstatymas) siunčia atgal į 19 str. 3 d.
Reference: „19^1 straipsnio 3 dalies 4 punkte“ at 19 str. 3 d.
The other provision (19^1 str. 3 d. 3 p.): Energetikos įmonės patvirtintas kainas skelbia šio įstatymo 19 straipsnio 3 dalyje nustatyta tvarka;
Adopted / register number of the citing law: Lietuvos Respublikos energetikos įstatymas
