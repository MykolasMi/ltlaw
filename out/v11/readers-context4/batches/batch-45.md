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

## Lietuvos Respublikos saugiųjų dokumentų ir saugiųjų dokumentų blankų gamybos įstatymas
Citing article, whole:
9 straipsnis. Vyriausybės vertybinių popierių, banderolių, keleivinio transporto bilietų, oficialiųjų žymėjimo ženklų, dokumentų blankų privalomosios formos rengimas ir tvirtinimas
1. Vyriausybės vertybinių popierių, banderolių, keleivinio transporto bilietų, oficialiųjų žymėjimo ženklų, dokumentų blankų privalomąją formą rengia ir tvirtina tvirtinanti įstaiga. Rengiamoje privalomojoje formoje serija žymima raide (raidėmis) „X“, o numeris žymimas skaitmeniu (skaitmenimis) „0“.
2. Vyriausybės vertybinių popierių, banderolių, keleivinio transporto bilietų, oficialiųjų žymėjimo ženklų, dokumentų blankų tekstas ir rekvizitai turi atitikti bendrinės lietuvių kalbos normas ir raštvedybos reikalavimus.
>>> 3. Vyriausybės vertybinių popierių, banderolių, keleivinio transporto bilietų, oficialiųjų žymėjimo ženklų, dokumentų blankų tekstas ir rekvizitai turi būti suderinti su Lietuvos archyvų departamentu prie Lietuvos Respublikos Vyriausybės.
4. Už Vyriausybės vertybinių popierių, banderolių, keleivinio transporto bilietų, oficialiųjų žymėjimo ženklų, dokumentų blankų privalomojoje formoje įrašytą tekstą atsakinga tvirtinanti įstaiga.
5. Patvirtinusi Vyriausybės vertybinių popierių, banderolių, keleivinio transporto bilietų, oficialiųjų žymėjimo ženklų, dokumentų blankų privalomąją formą, po privalomosios formos patvirtinančio teisės akto paskelbimo, jei toks skelbimas teisės aktu yra numatytas, tvirtinanti įstaiga per 30 dienų privalo kreiptis į Komisiją dėl Vyriausybės vertybinių popierių, banderolių, keleivinio transporto bilietų, oficialiųjų žymėjimo ženklų, dokumentų blankų vertinimo ir priskyrimo technologinės apsaugos lygiui ir polygiui. Jei Vyriausybės vertybinių popierių, banderolių, keleivinio transporto bilietų, oficialiųjų žymėjimo ženklų, dokumentų blankų privalomosios formos skelbimas teisės aktu nenumatytas, tvirtinanti įstaiga per 30 dienų po privalomosios formos patvirtinimo privalo kreiptis į Komisiją. Komisija ne vėliau kaip per vieną mėnesį nuo tvirtinančios įstaigos kreipimosi į Komisiją dienos privalo įvertinti ir priskirti Vyriausybės vertybinius popierius, banderoles, keleivinio transporto bilietus, oficialiuosius žymėjimo ženklus, dokumentų blankus technologinės apsaugos lygiui ir polygiui.
6. Jeigu Vyriausybės vertybinių popierių, banderolių, keleivinio transporto bilietų, oficialiųjų žymėjimo ženklų, dokumentų blankų privalomąją formą tvirtina Lietuvos Respublikos Vyriausybė, į Komisiją privalo kreiptis tos valdymo srities ministerija
7. Tvirtinanti įstaiga vadovo įsakymu privalo paskirti asmenį, atsakingą už kreipimąsi į Komisiją šio įstatymo nustatyta tvarka.

### 9135bf642af6
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos archyvų departamentas prie Lietuvos Respublikos Vyriausybės“, kuri paskutinį teisės aktą registre priėmė 2010-11-17
Register: „Lietuvos archyvų departamentas prie Lietuvos Respublikos Vyriausybės“ adopted 173 acts, the first 1996-02-22, the last 2010-11-17.
Adopted / register number of the citing law: Lietuvos Respublikos saugiųjų dokumentų ir saugiųjų dokumentų blankų gamybos įstatymas

---

## Lietuvos Respublikos finansinių priemonių rinkų įstatymas
Citing article, whole:
106 straipsnis. Finansų maklerio įmonės bankrotas
1. Finansų maklerio įmonės bankroto procedūra vykdoma tik teismo tvarka.
2. Priežiūros institucija turi teisę pateikti teismui pareiškimą dėl bankroto bylos iškėlimo finansų maklerio įmonei.
3. Teismas, gavęs pareiškimą dėl bankroto bylos iškėlimo, privalo tą pačią dieną uždrausti įmonei disponuoti banko sąskaitomis ir finansinėmis priemonėmis.
4. Teismas ne vėliau kaip per 15 dienų nuo pareiškimo gavimo dienos priima nutartį iškelti bankroto bylą ar atsisakyti ją iškelti.
5. Finansų maklerio įmonės administratorius grąžina įmonės klientams priklausančias lėšas, esančias įmonėje arba finansų maklerio įmonės valdomose klientų sąskaitose kredito įstaigoje, ir įmonės klientų asmeninių finansinių priemonių sąskaitų tvarkymą perduoda kliento nurodytam sąskaitų tvarkytojui.
>>> 6. Finansų maklerio įmonės, kuriai taikomas šio įstatymo [[14 straipsnio 2 dalyje]] nurodytas reikalavimas, kreditorių reikalavimų tenkinimui mutatis mutandis taikoma Bankų įstatymo 87 straipsnyje nustatyta kreditorių reikalavimų tenkinimo eilė.
TAR pastaba. 106 straipsnio 6 dalyje nustatyta kreditorių reikalavimų tenkinimo eilė taikoma bankroto procedūroms, pradėtoms po įstatymo Nr. XIII-2024 įsigaliojimo dienos (2019-04-04), išskyrus šiuos kreditorių reikalavimus:
kreditorių reikalavimai, atsiradę dėl Lietuvos Respublikos bankų įstatymo 87 straipsnio 6 dalyje nurodytų ir toje dalyje nustatytus reikalavimus atitinkančių skolos priemonių, kurias finansų maklerio įmonė, kuriai taikomas Finansinių priemonių rinkų įstatymo 14 straipsnio 2 dalyje nurodytas reikalavimas, išleido iki įstatymo Nr. XIII-2024 įsigaliojimo dienos (2019-04-04), mutatis mutandis tenkinami Bankų įstatymo 87 straipsnio 5 dalyje nustatyta eile.

Cited law (Lietuvos Respublikos finansinių priemonių rinkų įstatymas), 14 straipsnis today:
14 straipsnis. Pradinio kapitalo reikalavimai
1. Finansų maklerio įmonės pradinis kapitalas sudaromas pagal Reglamento (ES) 2019/2033 9 straipsnio reikalavimus.
2. Finansų maklerio įmonės, kuri gali teikti vieną ar kelias šio įstatymo 3 straipsnio 26 dalies 3 ir 6 punktuose nurodytas investicines paslaugas ar vykdyti investicinę veiklą, pradinis kapitalas turi būti ne mažesnis kaip 750 tūkstančių eurų.
3. Finansų maklerio įmonės, kuri gali teikti vieną ar kelias šio įstatymo 3 straipsnio 26 dalies 1, 2, 4, 5 ir 7 punktuose nurodytas investicines paslaugas ar vykdyti investicinę veiklą, tačiau neturi teisės saugoti klientų pinigų ar jiems priklausančių finansinių priemonių, pradinis kapitalas turi būti ne mažesnis kaip 75 tūkstančiai eurų.
4. Finansų maklerio įmonės, išskyrus šio straipsnio 2, 3 ir 5 dalyse nurodytas įmones, pradinis kapitalas turi būti ne mažesnis kaip 150 tūkstančių eurų.
5. Finansų maklerio įmonės, kuri teikia investicines paslaugas ar vykdo šio įstatymo 3 straipsnio 26 dalies 9 punkte nurodytą veiklą ir turi teisę sudaryti sandorius savo sąskaita arba vykdo šią veiklą, pradinis kapitalas turi būti ne mažesnis kaip 750 tūkstančių eurų.

OLDER EDITION (2019-04-04) of the cited article:
14 straipsnis. Pradinio kapitalo reikalavimai
1. Finansų maklerio įmonės pradinį kapitalą sudaro vieno ar daugiau Reglamento (ES) Nr. 575/2013 26 straipsnio 1 dalies a–e punktuose nustatytų nuosavo kapitalo dalių suma.
2. Finansų maklerio įmonių, išskyrus nurodytas šio straipsnio 3, 4 ir 6 dalyse, pradinis kapitalas turi būti ne mažesnis kaip 730 tūkstančių eurų.
3. Finansų maklerio įmonių, kurios neturi teisės teikti šio įstatymo 3 straipsnio 26 dalies 3 arba 6 punkte nurodytų investicinių paslaugų, bet saugo klientų pinigus arba finansines priemones ir teikia vieną arba kelias šio įstatymo 3 straipsnio 26 dalies 1, 2, 4, 5 ir 7 punktuose nurodytas investicines paslaugas, pradinis kapitalas turi būti ne mažesnis kaip 125 tūkstančiai eurų.
4. Finansų maklerio įmonių, kurios gali teikti vieną ar kelias šio įstatymo 3 straipsnio 26 dalies 1, 4, 5 ir 7 punktuose nurodytas investicines paslaugas, tačiau neturi teisės teikti šio įstatymo 3 straipsnio 26 dalies 3 arba 6 punkte nurodytų investicinių paslaugų, taip pat neturi teisės saugoti klientų pinigų ar finansinių priemonių, pradinis kapitalas turi būti ne mažesnis kaip 50 tūkstančių eurų.
5. Pagal šio straipsnio 3 ir 4 dalis nustatant pradinio kapitalo dydį, finansinių priemonių pozicijų turėjimas, siekiant investuoti nuosavas lėšas, nelaikomas šio įstatymo 3 straipsnio 26 dalies 3 punkte nurodyta investicine paslauga.
6. Reglamento (ES) Nr. 575/2013 4 straipsnio 1 dalies 2 punkto c papunktyje nurodytos finansų maklerio įmonės turi tenkinti vieną iš šių reikalavimų:
1) turėti 50 tūkstančių eurų pradinį kapitalą;
2) turėti profesinės civilinės atsakomybės draudimą, galiojantį visą jų veiklos laikotarpį visoje Europos Sąjungos teritorijoje, ar kitą panašią atsakomybės už žalą apsaugą, siekiančią bent 1 milijoną eurų vienam draudžiamajam įvykiui ir 1,5 milijono eurų visiems draudžiamiesiems įvykiams per metus;
3) turėti pradinio kapitalo ir profesinės civilinės atsakomybės draudimo derinį, atitinkantį šios dalies 1 arba 2 punkte nurodytos apsaugos lygį.
7. Jeigu Reglamento (ES) Nr. 575/2013 4 straipsnio 1 dalies 2 punkto c papunktyje nurodyta įmonė taip pat vykdo draudimo ir perdraudimo tarpininkavimo veiklą Draudimo įstatymo nustatyta tvarka, ji, be šiai veiklai Draudimo įstatyme nustatytų reikalavimų, papildomai turi tenkinti vieną iš šių reikalavimų:
1) turėti 25 tūkstančių eurų pradinį kapitalą;
2) turėti profesinės civilinės atsakomybės draudimą, galiojantį visą jos veiklos laikotarpį visoje Europos Sąjungos teritorijoje, ar kitą panašią atsakomybės už žalą apsaugą, siekiančią bent 500 tūkstančių eurų vienam draudžiamajam įvykiui ir 750 tūkstančių eurų visiems draudžiamiesiems įvykiams per metus;
3) turėti pradinio kapitalo ir profesinės civilinės atsakomybės draudimo derinį, atitinkantį šios dalies 1 arba 2 punkte nurodytos apsaugos lygį.
8. Vietos įmonės turi turėti 50 tūkstančių eurų pradinį kapitalą, jeigu jos teikia investicines paslaugas kitose Europos Sąjungos valstybėse narėse per įsteigtą filialą arba jo neįsteigusios.

OLDER EDITION (2019-04-04) of the citing provision (106 str. 6 d.):
6. Finansų maklerio įmonės, kuriai taikomas šio įstatymo 14 straipsnio 2 dalyje nurodytas reikalavimas, kreditorių reikalavimų tenkinimui mutatis mutandis taikoma Bankų įstatymo 87 straipsnyje nustatyta kreditorių reikalavimų tenkinimo eilė.
TAR pastaba. 106 straipsnio 6 dalyje nustatyta kreditorių reikalavimų tenkinimo eilė taikoma bankroto procedūroms, pradėtoms po įstatymo Nr. XIII-2024 įsigaliojimo dienos (2019-04-04), išskyrus šiuos kreditorių reikalavimus:
kreditorių reikalavimai, atsiradę dėl Lietuvos Respublikos bankų įstatymo 87 straipsnio 6 dalyje nurodytų ir toje dalyje nustatytus reikalavimus atitinkančių skolos priemonių, kurias finansų maklerio įmonė, kuriai taikomas Finansinių priemonių rinkų įstatymo 14 straipsnio 2 dalyje nurodytas reikalavimas, išleido iki įstatymo Nr. XIII-2024 įsigaliojimo dienos (2019-04-04), mutatis mutandis tenkinami Bankų įstatymo 87 straipsnio 5 dalyje nustatyta eile.

### f3c2e21cab7c
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „14 straipsnio 2 dalyje“ veda į  finansinių priemonių rinkų įstatymas 14 str. 2 d., bet tekstas, kuris ten buvo 2019-04-04 redakcijoje, dabar yra 14 str. 4 d.
Reference: „14 straipsnio 2 dalyje“ at 106 str. 6 d.
Adopted / register number of the citing law: Lietuvos Respublikos finansinių priemonių rinkų įstatymas

---

## Lietuvos Respublikos prokuratūros įstatymas
Citing article, whole:
53 straipsnis. Prokurorų sveikatos patikrinimas
1. Prokurorai turi kas penkeri metai generalinio prokuroro, sveikatos apsaugos ministro ir vidaus reikalų ministro kartu nustatyta tvarka nemokamai pasitikrinti sveikatą medicinos komisijoje.
>>> 2. Generalinis prokuroras, remdamasis tarnybinio patikrinimo, Atestacijos komisijos ar Etikos komisijos išvadomis, gali nurodyti prokurorui pasitikrinti sveikatą ir pateikti medicinos komisijos išvadą dėl tinkamumo eiti prokuroro pareigas.

### db971e8f4339
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos generalinis prokuroras“, kuri paskutinį teisės aktą registre priėmė 2013-11-13
Register: „Lietuvos Respublikos generalinis prokuroras“ adopted 82 acts, the first 1999-12-29, the last 2013-11-13.
Adopted / register number of the citing law: Lietuvos Respublikos prokuratūros įstatymas

---

## LIETUVOS RESPUBLIKOS SOCIALINIŲ PASLAUGŲ ĮSTATYMO 2, 9, 10, 11, 13, 19, 26, 30, 34, 36, 38, 39 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO IR 12 STRAIPSNIO PRIPAŽINIMO NE
Citing article, whole:
12 straipsnis. 38 straipsnio 3, 4 dalių pakeitimas ir straipsnio papildymas 5 dalimi
1. 38 straipsnio 3 dalyje vietoj žodžių „šias paslaugas“ įrašyti žodžius „socialinę globą“, žodį „tuos“ išbraukti ir šią dalį išdėstyti taip:
>>> „3. Šio įstatymo septintojo skirsnio nuostatos, susijusios su mokėjimu už socialines paslaugas asmenims, pradėjusiems gauti socialinę globą iki šio įstatymo įsigaliojimo, netaikomos, išskyrus atvejus, kai mokėjimo už socialines paslaugas dydis asmeniui pagal teisės aktus, galiojusius iki 2006 m. liepos 1 d., buvo didesnis, negu nustatytas šiame įstatyme.“
2. 38 straipsnio 4 dalyje vietoj žodžių „šio įstatymo įsigaliojimo“ įrašyti datą „2007 m. sausio 1 d.“, po žodžio „finansuojama“ įrašyti žodžius „iš valstybės biudžeto lėšų“ ir šią dalį išdėstyti taip:
>>> „4. Ilgalaikė socialinė globa senyvo amžiaus asmenims, suaugusiems asmenims su negalia, vaikams su negalia, likusiems be tėvų globos vaikams, iki 2007 m. sausio 1 d. pradėjusiems ją gauti apskričių viršininkų socialinių paslaugų įstaigose, finansuojama iš valstybės biudžeto lėšų, netaikant šio įstatymo aštuntojo skirsnio nuostatų.“
3. Papildyti 38 straipsnį 5 dalimi:
>>> „5. Socialinės paslaugos asmenims, iki 2007 m. sausio 1 d. pradėjusiems jas gauti apskrities viršininko socialinių paslaugų įstaigose, kurių savininko teisės ir pareigos yra perduotos savivaldybėms, 2011 m. ir 2012 m. finansuojamos iš valstybės biudžeto specialiųjų tikslinių dotacijų savivaldybių biudžetams, netaikant šio įstatymo aštuntojo skirsnio nuostatų.“

### xbaedf12c63f
Tool says: a time limit has passed.
Details: terminas 2006-07-01 ankstesnis už priėmimo datą 2010-04-22 | limit: 2006-07-01, adopted: 2010-04-22
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS SOCIALINIŲ PASLAUGŲ ĮSTATYMO 2, 9, 10, 11, 13, 19, 26, 30, 34, 36, 38, 39 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO IR 12 STRAIPSNIO PRIPAŽINIMO NETEKUSIU GALIOS ĮSTATYMAS 2010 m. balandž

### xc085c694438
Tool says: a time limit has passed.
Details: terminas 2007-01-01 ankstesnis už priėmimo datą 2010-04-22 | limit: 2007-01-01, adopted: 2010-04-22
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS SOCIALINIŲ PASLAUGŲ ĮSTATYMO 2, 9, 10, 11, 13, 19, 26, 30, 34, 36, 38, 39 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO IR 12 STRAIPSNIO PRIPAŽINIMO NETEKUSIU GALIOS ĮSTATYMAS 2010 m. balandž

### x1d09570b7f6
Tool says: a time limit has passed.
Details: terminas 2007-01-01 ankstesnis už priėmimo datą 2010-04-22 | limit: 2007-01-01, adopted: 2010-04-22
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS SOCIALINIŲ PASLAUGŲ ĮSTATYMO 2, 9, 10, 11, 13, 19, 26, 30, 34, 36, 38, 39 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO IR 12 STRAIPSNIO PRIPAŽINIMO NETEKUSIU GALIOS ĮSTATYMAS 2010 m. balandž

---

## Lietuvos Respublikos valstybinių pensijų įstatymas
Citing article, whole:
20 straipsnis. Pirmojo ir antrojo laipsnių valstybinių pensijų, nukentėjusiųjų asmenų valstybinių pensijų, Respublikos Prezidento sutuoktinio valstybinių pensijų skyrimo ir mokėjimo sąlygos
1. Už nusikaltimų padarymą nuteistiems asmenims, kol išnyksta ar panaikinamas jų teistumas (išskyrus atvejus, nurodytus šio įstatymo 6 straipsnio 1 dalyje, šio straipsnio 2 dalyje), pirmojo ir antrojo laipsnių valstybinės pensijos, nukentėjusiųjų asmenų valstybinės pensijos, Respublikos Prezidento sutuoktinio valstybinės pensijos neskiriamos. Sprendimas dėl šių pensijų skyrimo asmeniui, kuris yra įtariamasis arba kaltinamasis baudžiamajame procese, taip pat sprendimas dėl antrojo laipsnio valstybinės pensijos skyrimo daugiavaikiams motinai arba tėvui, kurio vaikas (įvaikis) yra įtariamasis arba kaltinamasis baudžiamajame procese, priimamas nutraukus ikiteisminį tyrimą, baudžiamąją bylą arba įsiteisėjus teismo nuosprendžiui. Nutraukus ikiteisminį tyrimą, baudžiamąją bylą arba įsiteisėjus teismo išteisinamajam nuosprendžiui, pirmojo ir antrojo laipsnių valstybinės pensijos, nukentėjusiųjų asmenų valstybinės pensijos, Respublikos Prezidento sutuoktinio valstybinės pensijos skiriamos už visą laikotarpį nuo teisės į tam tikrą valstybinę pensiją atsiradimo dienos.
2. Valstybinės našlių ir našlaičių pensijos, nukentėjusiųjų asmenų valstybinės našlių ir našlaičių pensijos, Respublikos Prezidento sutuoktinio valstybinės našlaičių pensijos neskiriamos, o paskirtų nurodytų valstybinių pensijų mokėjimas nutraukiamas asmenims, teismo nuosprendžiu pripažintiems kaltais už tyčinį asmens, už kurį ši valstybinė pensija skiriama ir mokama, gyvybės atėmimą.
>>> 3. Asmeniui, kuriam paskirta Respublikos Prezidento sutuoktinio valstybinė pensija, pirmojo laipsnio valstybinė pensija kaip asmeniui, ėjusiam Seimo Pirmininko, Ministro Pirmininko, Konstitucinio Teismo pirmininko, Lietuvos Aukščiausiojo Teismo pirmininko pareigas, po jos paskyrimo vėl pradėjus atlikti valstybiniame ir (ar) diplomatiniame protokole nustatytas Respublikos Prezidento sutuoktinio funkcijas arba eiti nurodytas pareigas, už kurias jam jau paskirta šioje dalyje nurodyta valstybinė pensija, paskirtos valstybinės pensijos mokėjimas sustabdomas ir atnaujinamas pagal šio įstatymo 23 straipsnio 4 ir 5 dalis.

### 5bcbfac92efa
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“, kuri paskutinį teisės aktą registre priėmė 2013-12-04
Register: „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“ adopted 583 acts, the first 2003-11-10, the last 2013-12-04.
Adopted / register number of the citing law: Lietuvos Respublikos valstybinių pensijų įstatymas

---

## Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymas
Citing article, whole:
52 straipsnis. Karių laipsniai
1. Krašto apsaugos sistemos karių tarpusavio santykiams reguliuoti, jų tarnybos patirčiai ir kvalifikacijai žymėti nustatomi karių laipsniai. Karių laipsnius gali turėti tik krašto apsaugos sistemos tikrosios karo tarnybos ir krašto apsaugos sistemos įskaitoje esantys atsargos kariai, taip pat dimisijos kariai.
2. Kariai pagal turimus laipsnius yra:
1) kareiviai, jūreiviai;
2) puskarininkiai;
3) jaunesnieji karininkai;
4) vyresnieji karininkai;
5) generolai, admirolai.
3. Nustatomi šie karių laipsniai:
Sausumos, specialiųjų operacijų Karinių jūrų pajėgų karių
ir karinių oro pajėgų karių
1) kareivių ir jūreivių
jaunesnysis eilinis jaunesnysis jūreivis
eilinis jūreivis
vyresnysis eilinis vyresnysis jūreivis
>>> 2) puskarininkių
grandinis grandinis
>>> seržantas, seržantas specialistas seržantas, seržantas specialistas
vyresnysis seržantas, vyresnysis seržantas vyresnysis seržantas, vyresnysis
specialistas seržantas specialistas
štabo seržantas, štabo seržantas štabo laivūnas, štabo laivūnas
specialistas specialistas
viršila laivūnas
seržantas majoras vyresnysis laivūnas
>>> 3) jaunesniųjų karininkų
leitenantas leitenantas
vyresnysis leitenantas vyresnysis leitenantas
kapitonas kapitonas leitenantas
4) vyresniųjų karininkų
majoras komandoras leitenantas
pulkininkas leitenantas komandoras
pulkininkas jūrų kapitonas
5) generolų ir admirolų
brigados generolas flotilės admirolas
generolas majoras kontradmirolas
generolas leitenantas viceadmirolas
generolas admirolas.

### b9ddd8ba6e87
Tool says: the same word twice.
Details: 
Adopted / register number of the citing law: Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymas

### 8e568ededd6c
Tool says: the same word twice.
Details: 
Adopted / register number of the citing law: Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymas

### ea2939514436
Tool says: the same word twice.
Details: 
Adopted / register number of the citing law: Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymas

### e411fcc308a2
Tool says: the same word twice.
Details: 
Adopted / register number of the citing law: Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymas

---

## Lietuvos Respublikos 2015 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas
Citing article, whole:
5 straipsnis. Valstybės biudžeto asignavimų perskirstymas, asmeniui keičiant studijų programą
1. Asmeniui, kurio studijos yra valstybės finansuojamos, Lietuvos Respublikos mokslo ir studijų įstatymo (toliau – Mokslo ir studijų įstatymas) ir kitų teisės aktų nustatyta tvarka keičiant studijų programą, valstybės biudžeto asignavimų sumos perskirstomos tarp valstybės biudžeto asignavimų valdytojų aukštosioms mokykloms suderinus tarpusavyje.
2. Finansų ministerija valstybės biudžeto asignavimų sumas perskirsto tarp:
1) valstybinių universitetų, kai asmuo pereina iš vieno valstybinio universiteto į kitą;
>>> 2) valstybinių universitetų ir Lietuvos Respublikos švietimo ir mokslo ministerijos (toliau – Švietimo ir mokslo ministerija), kai asmuo pereina iš valstybinio universiteto į nevalstybinę aukštąją mokyklą ar atvirkščiai.
>>> 3. Švietimo ir mokslo ministerija asignavimų sumas perskirsto tarp:
1) kolegijų, kai asmuo pereina iš vienos kolegijos į kitą;
2) nevalstybinių aukštųjų mokyklų, kai asmuo pereina iš vienos nevalstybinės aukštosios mokyklos į kitą.

### c87d2608bb69
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos švietimo ir mokslo ministerija“, kuri paskutinį teisės aktą registre priėmė 2018-12-27
Register: „Lietuvos Respublikos švietimo ir mokslo ministerija“ adopted 5483 acts, the first 1994-08-26, the last 2018-12-27.
Adopted / register number of the citing law: Lietuvos Respublikos 2015 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas

### d8df47e007e8
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos švietimo ir mokslo ministerija“, kuri paskutinį teisės aktą registre priėmė 2018-12-27
Register: „Lietuvos Respublikos švietimo ir mokslo ministerija“ adopted 5483 acts, the first 1994-08-26, the last 2018-12-27.
Adopted / register number of the citing law: Lietuvos Respublikos 2015 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas

---

## Lietuvos Respublikos reglamentuojamų profesinių kvalifikacijų pripažinimo įstatymas
Citing article, long: the part in question whole, the rest shortened:
6^1 straipsnis. Profesinių kvalifikacijų, įgytų trečiosiose valstybėse, pripažinimas Lietuvos Respublikoje
1. Valstybių narių piliečių ir trečiųjų valstybių piliečių profesinių kvalifikacijų, įgytų trečiosiose valstybėse, pripažinimo procedūras atlieka Lietuvos Respublikos kom […]
2. Lietuvos Respublikos kompetentingos institucijos ar Lietuvos Respublikos Vyriausybės įgaliotos institucijos nustato profesinių kvalifikacijų, įgytų trečiosiose valstyb […]
3. Lietuvos Respublikos kompetentingos institucijos, išnagrinėjusios valstybės narės piliečio ar trečiosios valstybės piliečio prašymą pripažinti jo profesinę kvalifikaci […]
1) sprendimą pripažinti profesinę kvalifikaciją;
2) sprendimą nepripažinti profesinės kvalifikacijos;
3) sprendimą skirti kompensacinę priemonę – profesinio tinkamumo testą ar profesinės adaptacijos laikotarpį;
4) sprendimą atmesti prašymą.
4. Šio straipsnio 3 dalies 1 punkte nurodytas sprendimas priimamas, jeigu tenkinamos šios sąlygos:
1) rengimo kurso, dėl kurio asmuo pateikia trečiojoje valstybėje įgytos formalios kvalifikacijos įrodymą, trukmė ir rengimo dalykai bei atitinkamai kiekvieno dalyko mokym […]
2) įgyta profesinė patirtis trečiojoje valstybėje, jeigu ji būtina atitinkamai profesinei kvalifikacijai Lietuvos Respublikoje įgyti.
TAR pastaba. 6^1 straipsnio 4 dalies 2 punkte, 5 dalies 3 punkte ir 12 dalies 3 punkte nustatytas reikalavimas turėti atitinkamą profesinę patirtį, jeigu ji būtina atitin […]
5. Šio straipsnio 3 dalies 2 punkte nurodytas sprendimas priimamas, jeigu yra tenkinama bent viena iš šių sąlygų:
1) rengimo kurso, dėl kurio asmuo pateikia trečiojoje valstybėje įgytos formalios kvalifikacijos įrodymą, trukmė daugiau kaip vienais metais trumpesnė už Lietuvos Respubl […]
2) baigtas rengimo kursas apima mažiau kaip 2/3 rengimo dalykų ir atitinkamai kiekvieno dalyko mokymosi ar studijų kreditų (jeigu rengimą galima išreikšti mokymosi ar stu […]
3) neįgyta profesinė patirtis trečiojoje valstybėje, jeigu ji būtina atitinkamai profesinei kvalifikacijai Lietuvos Respublikoje įgyti arba jos trukmė daugiau negu vienai […]
TAR pastaba. 6^1 straipsnio 4 dalies 2 punkte, 5 dalies 3 punkte ir 12 dalies 3 punkte nustatytas reikalavimas turėti atitinkamą profesinę patirtį, jeigu ji būtina atitin […]
6. Šio straipsnio 3 dalies 4 punkte nurodytas sprendimas priimamas, jeigu yra tenkinama bent viena iš šių sąlygų:
1) per šio straipsnio 8 dalyje nurodytą terminą nėra pateikti trūkstami ir (arba) papildomi dokumentai (įskaitant jų vertimus į lietuvių kalbą), būtini profesinei kvalifi […]
2) negautas atsakymas į šio straipsnio 10 dalyje nurodytą pakartotinį prašymą pateikti informaciją arba gauta informacija yra nepakankama asmens profesinei kvalifikacijai […]
7. Lietuvos Respublikos kompetentinga institucija šio straipsnio 3 dalyje nurodytus tinkamai pagrįstus sprendimus priima ir apie tai raštu informuoja prašymą pateikusį as […]
8. Lietuvos Respublikos kompetentingos institucijos, ne vėliau kaip per vieną mėnesį nuo prašymo gavimo dienos, įvertinusios, ar prašymas užpildytas tinkamai ir pateikti  […]
9. Lietuvos Respublikos kompetentingos institucijos turi teisę kreiptis į kitas Lietuvos Respublikos institucijas, trečiųjų valstybių ar valstybių narių institucijas dėl  […]
10. Jeigu Lietuvos Respublikos kompetentinga institucija per šio straipsnio 9 dalyje nurodytą terminą negauna iš Lietuvos Respublikos institucijų, trečiųjų valstybių ir v […]
11. Lietuvos Respublikos kompetentingos institucijos užtikrina jų gaunamos informacijos, susijusios su valstybių narių piliečių, trečiųjų valstybių piliečių profesinių kv […]
12. Šio straipsnio 3 dalies 3 punkte nurodytas sprendimas priimamas, jeigu tenkinama bent viena iš šių sąlygų:
1) rengimo kurso, dėl kurio prašymą pateikęs asmuo pateikia trečiojoje valstybėje įgytos formalios kvalifikacijos įrodymą, trukmė ne daugiau kaip vienais metais trumpesnė […]
2) baigtas rengimo kursas neatitinka privalomų reikalavimų, taikomų Lietuvos Respublikoje, tačiau apima ne mažiau kaip 2/3 rengimo dalykų ir atitinkamai kiekvieno dalyko  […]
3) profesinės patirties, įgytos trečiojoje valstybėje, trukmė ne daugiau kaip vienais metais trumpesnė už Lietuvos Respublikoje privalomą profesinės patirties trukmę.
TAR pastaba. 6^1 straipsnio 4 dalies 2 punkte, 5 dalies 3 punkte ir 12 dalies 3 punkte nustatytas reikalavimas turėti atitinkamą profesinę patirtį, jeigu ji būtina atitin […]
13. Jeigu Lietuvos Respublikos kompetentingos institucijos priima šio straipsnio 3 dalies 3 punkte nurodytą sprendimą, šiame sprendime turi būti pateikiamas siūlymas praš […]
1) profesinės adaptacijos laikotarpį, trunkantį iki trejų metų;
2) profesinio tinkamumo testą.
14. Jeigu dirbant pagal reglamentuojamą profesiją reikia gerai išmanyti Lietuvos Respublikos teisę, o konsultavimas ir (arba) pagalba Lietuvos Respublikos teisės klausima […]
15. Lietuvos Respublikos kompetentingos institucijos, organizuodamos kompensacinių priemonių vykdymą, privalo atsižvelgti į tai, kad valstybės narės pilietis, trečiosios  […]
16. Profesinio tinkamumo testo laikymo ir vertinimo taisykles nustato Lietuvos Respublikos kompetentingos institucijos. Profesinio tinkamumo testų laikymas turi būti orga […]
17. Lietuvos Respublikos kompetentingos institucijos sudaro profesinio tinkamumo testu tikrinamų dalykų sąrašą. Jis parengiamas palyginus atitinkamos Lietuvos Respublikoj […]
18. Jeigu prašymą pateikęs asmuo pageidauja ar privalo laikyti profesinio tinkamumo testą, Lietuvos Respublikos kompetentingos institucijos raštu jį informuoja ne vėliau  […]
1) profesinio tinkamumo testo laikymą organizuojančią instituciją ir jos adresą;
2) profesinio tinkamumo testo laikymo formą ir vertinimą;
3) profesinio tinkamumo testo organizavimo išlaidų padengimo tvarką;
4) profesinio tinkamumo testu tikrinamų dalykų sąrašą;
5) kitą su profesinio tinkamumo testo laikymu susijusią informaciją.
19. Lietuvos Respublikos kompetentingos institucijos privalo ne vėliau kaip per vieną mėnesį nuo profesinio tinkamumo testo laikymo dienos apie profesinio tinkamumo testo […]
20. Profesinio tinkamumo testo neišlaikęs asmuo gali laikyti šį testą pakartotinai.
21. Profesinės adaptacijos laikotarpio organizavimo, profesinės adaptacijos atlikimo ir profesinės adaptacijos laikotarpio rezultatų vertinimo taisykles nustato Lietuvos  […]
22. Lietuvos Respublikos kompetentingos institucijos privalo ne vėliau kaip per vieną mėnesį nuo profesinės adaptacijos laikotarpio pabaigos dienos apie profesinės adapta […]
23. Išlaikęs profesinio tinkamumo testą ar baigęs profesinės adaptacijos laikotarpį ir gavęs teigiamą rezultatų įvertinimą asmuo per vieną mėnesį nuo profesinio tinkamumo […]
24. Lietuvos Respublikos kompetentingos institucijos, įvertinusios pakartotinai pateiktą prašymą pripažinti profesinę kvalifikaciją, priima sprendimą pripažinti profesinę […]
25. Pripažįstant valstybių narių piliečių, trečiųjų valstybių piliečių profesinę kvalifikaciją, įgytą trečiosiose valstybėse, turi būti laikomasi būtiniausių atitinkamų p […]
26. Valstybių narių piliečiai ir trečiųjų valstybių piliečiai, kurių profesinės kvalifikacijos yra įgytos trečiosiose valstybėse ir yra pripažintos, vadovaujantis šio įst […]
>>> 27. Šio straipsnio 3 dalyje nurodyti sprendimai arba jų nepriėmimas gali būti skundžiami Reglamentuojamų profesinių kvalifikacijų pripažinimo apeliacinei komisijai (toliau – Apeliacinė komisija) arba administraciniam teismui Lietuvos Respublikos administracinių bylų teisenos įstatymo nustatyta tvarka.
II DALIS
KVALIFIKACIJOS PRIPAŽINIMAS, KAI SIEKIAMA TEIKTI PASLAUGAS LAIKINAI IR KARTAIS

### 4a8cc445a9dc
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Apeliacinė komisija“, kuri paskutinį teisės aktą registre priėmė 2009-08-04
Register: „Apeliacinė komisija“ adopted 18 acts, the first 2005-08-30, the last 2009-08-04.
Adopted / register number of the citing law: Lietuvos Respublikos reglamentuojamų profesinių kvalifikacijų pripažinimo įstatymas

---

## Lietuvos Respublikos administracinių nusižengimų kodeksas
Citing article, whole:
33 straipsnis. Administracinių nuobaudų ir administracinio poveikio priemonių skyrimas surašant administracinį nurodymą
1. Šio kodekso 610 straipsnyje nustatytais pagrindais surašant administracinį nurodymą:
1) asmeniui siūloma sumokėti pusę minimalios baudos, nustatytos šio kodekso specialiosios dalies straipsnyje (straipsnio dalyje), kuriame (kurioje) nustatyta atsakomybė už asmens padarytą administracinį nusižengimą, o jei asmuo padarė pakartotinį administracinį nusižengimą, numatytą šio kodekso 223 straipsnio 2 dalyje, 414 straipsnio 1 dalyje, 415 straipsnio 1, 2 ir 6 dalyse, 416 straipsnio 2, 3, 4 ir 5 dalyse, 417 straipsnyje, 418 straipsnio 1 dalyje, 419 straipsnio 1 dalyje, 419^1 straipsnio 1 dalyje, 420 straipsnio 1 dalyje, 421 straipsnyje, 432 straipsnio 1 dalyje, 459 straipsnio 1, 4 ir 5 dalyse, 463 straipsnyje, – minimalią baudą, nustatytą šio kodekso specialiosios dalies straipsnyje (straipsnio dalyje), kuriame (kurioje) nustatyta atsakomybė už asmens padarytą administracinį nusižengimą;
2) viešieji darbai asmeniui nesiūlomi;
3) asmeniui nustatomas specialiosios teisės atėmimo terminas lygus minimaliam specialiosios teisės atėmimo terminui, nustatytam už asmens padarytą administracinį nusižengimą, jei straipsnyje už šį nusižengimą numatytas privalomas asmeniui suteiktos specialiosios teisės atėmimas. Surašant administracinį nurodymą (išskyrus šio kodekso nustatytus atvejus, kai administracinis nurodymas surašomas už asmens padarytą pakartotinį administracinį nusižengimą) už administracinius nusižengimus, už kuriuos pagal šio kodekso specialiąją dalį gali būti skiriamas asmeniui suteiktos specialiosios teisės atėmimas, ši administracinio poveikio priemonė nesiūloma. Jei asmuo padarė pakartotinį administracinį nusižengimą, už kurį gali būti surašomas administracinis nurodymas ir pagal šio kodekso specialiąją dalį gali būti skiriamas asmeniui suteiktos specialiosios teisės atėmimas, į administracinio nusižengimo protokolą gali būti įrašomas pasiūlymas sutikti su specialiosios teisės atėmimu minimaliam specialiosios teisės atėmimo terminui;
>>> 4) kai administracinio nusižengimo byloje iš asmens paimtas turtas, kuris išimtas iš civilinės apyvartos, arba turtas, kurio civilinė apyvarta yra apribota, o asmuo traukiamas administracinėn atsakomybėn už neteisėtą šio turto valdymą, naudojimą ar disponavimą juo, taip pat kai administracinio nusižengimo byloje iš asmens paimtas turtas, kurį pagal šio kodekso specialiosios dalies straipsnį privaloma konfiskuoti (išskyrus šio kodekso 610 straipsnio 2 dalies 5 punkte nurodytą atvejį), asmeniui nustatyta tvarka įvykdžius administracinį nurodymą, pareigūnas, surašęs administracinį nurodymą, ar kitas šios institucijos įgaliotas pareigūnas per dešimt darbo dienų nuo šio kodekso [[610 straipsnio 1 dalyje]] nurodytų terminų pabaigos priima nutarimą konfiskuoti turtą. Surašant administracinį nurodymą už administracinius nusižengimus, už kuriuos pagal šio kodekso specialiąją dalį gali būti skiriamas turto konfiskavimas, ši administracinio poveikio priemonė nesiūloma;
5) įpareigojimas dalyvauti alkoholizmo ir narkomanijos prevencijos, ankstyvosios intervencijos, sveikatos priežiūros, resocializacijos, bendravimo su vaikais tobulinimo, smurtinio elgesio keitimo ar kitose programose (kursuose) nesiūlomas;
6) draudimas lankytis viešosiose vietose vykstančiuose renginiuose nesiūlomas.
2. Šio kodekso 612 straipsnyje numatytais atvejais administraciniu nurodymu siūlomos baudos dydis lygus pusei didžiausios minimalios baudos, o kai asmuo padarė pakartotinį administracinį nusižengimą, numatytą šio kodekso 223 straipsnio 2 dalyje, 414 straipsnio 1 dalyje, 415 straipsnio 1, 2 ir 6 dalyse, 416 straipsnio 2, 3, 4 ir 5 dalyse, 417 straipsnyje, 418 straipsnio 1 dalyje, 419 straipsnio 1 dalyje, 419^1 straipsnio 1 dalyje, 420 straipsnio 1 dalyje, 421 straipsnyje, 432 straipsnio 1 dalyje, 459 straipsnio 1, 4 ir 5 dalyse, 463 straipsnyje, – didžiausia minimali bauda, nustatyta šio kodekso straipsniuose, pagal kuriuos kvalifikuojama asmens veika. Jeigu šio kodekso straipsniuose, pagal kuriuos kvalifikuojama asmens veika, numatyta administracinio poveikio priemonė – privalomas asmeniui suteiktos specialiosios teisės atėmimas, specialiosios teisės atėmimo trukmė lygi ilgiausiam šiuose straipsniuose nustatytam minimaliam skiriamo specialiosios teisės atėmimo terminui.

### 477af9aa7366
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 33 str. 1 d. 4 p. siunčia į 610 str. 1 d., o 610 str. 1 d. ( administracinių nusižengimų kodekso patvirtinimo,) siunčia atgal į 33 str. 1 d. 3 p.
Reference: „610 straipsnio 1 dalyje“ at 33 str. 1 d. 4 p.
The other provision (610 str. 1 d.): Kai šio kodekso specialiosios dalies straipsnyje, kuriame nustatyta atsakomybė už asmens padarytą administracinį nusižengimą, nustatytas privalomas asmeniui suteiktos teisės vairuoti transporto priemones atėmimas, į administracinio nusižengimo protokolą įrašomas pasiūlymas sutikti su teisės vairuoti transporto priemones atėmimu šio kodekso 33 straipsnio 1 dalies 3 punkte nustatytam terminui.
Adopted / register number of the citing law: Lietuvos Respublikos administracinių nusižengimų kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo tvarkos įstatymas. Lietuvos Respublikos administracinių nusižengimų kodeksas

---

## Lietuvos Respublikos Konstitucija
Citing article, whole:
84 straipsnis
¶1 Respublikos Prezidentas:
1) sprendžia pagrindinius užsienio politikos klausimus ir kartu su Vyriausybe vykdo užsienio politiką;
2) pasirašo Lietuvos Respublikos tarptautines sutartis ir teikia jas Seimui ratifikuoti;
3) Vyriausybės teikimu skiria ir atšaukia Lietuvos Respublikos diplomatinius atstovus užsienio valstybėse ir prie tarptautinių organizacijų; priima užsienio valstybių diplomatinių atstovų įgaliojamuosius ir atšaukiamuosius raštus; teikia aukščiausius diplomatinius rangus ir specialius vardus;
4) Seimo pritarimu skiria Ministrą Pirmininką, paveda jam sudaryti Vyriausybę ir tvirtina jos sudėtį;
5) Seimo pritarimu atleidžia Ministrą Pirmininką;
6) priima Vyriausybės grąžinamus įgaliojimus išrinkus naują Seimą ir paveda jai eiti pareigas, kol bus sudaryta nauja Vyriausybė;
7) priima Vyriausybės atsistatydinimą ir prireikus paveda jai toliau eiti pareigas arba paveda vienam iš ministrų eiti Ministro Pirmininko pareigas, kol bus sudaryta nauja Vyriausybė; priima ministrų atsistatydinimą ir gali pavesti jiems eiti pareigas, kol bus paskirtas naujas ministras;
8) Vyriausybei atsistatydinus ar Vyriausybei grąžinus įgaliojimus, ne vėliau kaip per 15 dienų teikia Seimui svarstyti Ministro Pirmininko kandidatūrą;
9) Ministro Pirmininko teikimu skiria ir atleidžia ministrus;
10) nustatyta tvarka skiria ir atleidžia įstatymų numatytus valstybės pareigūnus;
11) teikia Seimui Aukščiausiojo Teismo teisėjų kandidatūras, o paskyrus visus Aukščiausiojo Teismo teisėjus, iš jų teikia Seimui skirti Aukščiausiojo Teismo pirmininką; skiria Apeliacinio teismo teisėjus, o iš jų – Apeliacinio teismo pirmininką, jeigu jų kandidatūroms pritaria Seimas; skiria apygardų ir apylinkių teismų teisėjus ir pirmininkus, keičia jų darbo vietas; įstatymo numatytais atvejais teikia Seimui atleisti teisėjus; Seimo pritarimu skiria ir atleidžia Lietuvos Respublikos generalinį prokurorą;
>>> 12) teikia Seimui trijų Konstitucinio Teismo teisėjų kandidatūras, o paskyrus visus Konstitucinio Teismo teisėjus, iš jų teikia Seimui skirti Konstitucinio Teismo pirmininko kandidatūrą;
13) teikia Seimui valstybės kontrolieriaus, Lietuvos banko valdybos pirmininko kandidatūrą; gali teikti Seimui pareikšti nepasitikėjimą jais;
14) Seimo pritarimu skiria ir atleidžia kariuomenės vadą ir saugumo tarnybos vadovą;
15) suteikia aukščiausius karinius laipsnius;
16) ginkluoto užpuolimo, gresiančio valstybės suverenumui ar teritorijos vientisumui, atveju priima sprendimus dėl gynybos nuo ginkluotos agresijos, karo padėties įvedimo, taip pat dėl mobilizacijos ir pateikia šiuos sprendimus tvirtinti artimiausiam Seimo posėdžiui;
17) įstatymo nustatyta tvarka ir atvejais skelbia nepaprastąją padėtį ir pateikia šį sprendimą tvirtinti artimiausiam Seimo posėdžiui;
18) daro Seime metinius pranešimus apie padėtį Lietuvoje, Lietuvos Respublikos vidaus ir užsienio politiką;
19) Konstitucijoje numatytais atvejais šaukia neeilinę Seimo sesiją;
20) skelbia eilinius Seimo rinkimus, o Konstitucijos 58 straipsnio antrojoje dalyje numatytais atvejais – pirmalaikius Seimo rinkimus;
21) įstatymo nustatyta tvarka teikia Lietuvos Respublikos pilietybę;
22) skiria valstybinius apdovanojimus;
23) teikia malonę nuteistiesiems;
24) pasirašo ir skelbia Seimo priimtus įstatymus arba grąžina juos Seimui Konstitucijos 71 straipsnyje nustatyta tvarka.

### b4f436dbc8fd
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“, kuri paskutinį teisės aktą registre priėmė 2013-12-04
Register: „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“ adopted 583 acts, the first 2003-11-10, the last 2013-12-04.
Adopted / register number of the citing law: Lietuvos Respublikos Konstitucija

---

## Lietuvos Respublikos statybos įstatymas
Citing article, long: the part in question whole, the rest shortened:
27^1 straipsnis. Projektinius pasiūlymus tikrinančių subjektų kompetencija
1. Savivaldybių administracijos tikrina projektinius pasiūlymus. Sprendimą pritarti ar nepritarti projektiniams pasiūlymams priima savivaldybės vyriausiasis architektas.  […]
1) ar prašyme išduoti statybą leidžiantį dokumentą nurodytas statytojas atitinka šio įstatymo 3 straipsnyje nustatytus reikalavimus statytojui (užsakovui) (kai statybą le […]
2) ar nėra juridinių faktų, kurie ribotų statybos galimybes ir pažeistų trečiųjų asmenų interesus;
3) ar pateikti visi privalomi dokumentai (kai statybą leidžiantį dokumentą išduoda savivaldybės meras ar jo įgaliotas savivaldybės administracijos valstybės tarnautojas);
4) ar pateikti projektiniai pasiūlymai atitinka aplinkos ministro nustatytus reikalavimus (kai statybą leidžiantį dokumentą išduoda savivaldybės meras ar jo įgaliotas sav […]
5) ar statinio projekto vadovas ir statinio projekto dalių vadovai turėjo teisę rengti projektinius pasiūlymus;
6) ar statinio projektuotojas yra apsidraudęs šio įstatymo 42 straipsnyje nurodytu civilinės atsakomybės privalomuoju draudimu;
7) ar atliktas šio įstatymo 37 straipsnyje numatytas visuomenės informavimas apie numatomą statinių projektavimą ir ar jis atitinka teisės aktų reikalavimus;
8) ar projektinių pasiūlymų sprendiniai neprieštarauja teritorijų planavimo dokumentų sprendiniams, ar projektinių pasiūlymų sprendiniai atitinka valstybinės žemės nuomos […]
9) ar statinio architektūra atitinka architektūros kokybės kriterijus ir ar projektiniai pasiūlymai atitinka nustatytus specialiuosius architektūros reikalavimus (jeigu j […]
10) ar projektinių pasiūlymų sprendiniai, susiję su teisės aktuose nustatytais norminiais atstumais tarp statinių, tarp statinių ir sklypų (teritorijų) ribų, atitinka tei […]
11) ar projektinių pasiūlymų sprendiniai atitinka Specialiųjų žemės naudojimo sąlygų įstatyme nustatytas specialiąsias žemės naudojimo sąlygas, išskyrus tas, kurias pagal […]
12) ar projektinių pasiūlymų sprendiniai atitinka nurodytą statybos rūšį, statinio paskirtį ir kategoriją;
13) ar Lietuvos Respublikos ryšių reguliavimo tarnybos direktoriaus nustatyta tvarka paskelbta informacija apie ketinamus vykdyti elektroninių ryšių infrastruktūros ir (a […]
14) ar nustatytos ir projektiniuose pasiūlymuose pažymėtos dėl statytojo (užsakovo) žemės sklype numatomos vykdyti ar vykdomos ūkinės veiklos statinio projekte suprojektu […]
15) ar projektinių pasiūlymų, kuriuose numatyta keisti patalpų ar statinių paskirtį, sprendiniai atitinka aplinkos ministro nustatytus reikalavimus;
16) ar projektinių pasiūlymų, kuriuose planuojamas naujų nekilnojamojo turto kadastro objektų formavimas ar esamų pertvarkymas (padalijimas, atidalijimas, sujungimas, per […]
17) kaip vietinio reikšmingumo lygmens ar savivaldybės saugomais paskelbtų kultūros paveldo statinio, taip pat statinio, suprojektuoto savivaldybės saugomu paskelbto kult […]
18) Neteko galios nuo 2025-06-20
2. Aplinkos ministerijos įgaliota institucija ar įstaiga tikrina:
1) statinių, suprojektuotų valstybiniuose parkuose, saugomų teritorijų direkcijoms priskirtuose valstybiniuose draustiniuose, valstybiniuose rezervatuose, biosferos rezer […]
a) saugomos teritorijos teritorijų planavimo dokumentuose (statinio paskirties atitiktis žemės sklypo pagrindinei naudojimo paskirčiai, naudojimo būdui);
b) valstybinių parkų nuostatuose (statinių išdėstymo žemės sklype, leistinų žemės sklypo užstatymo rodiklių, statinių formų, tūrių, panaudotų medžiagų);
c) kituose veiklą saugomose teritorijose reglamentuojančiuose teisės aktuose;
2) atliekų tvarkymo objektų, kuriuose kaip kuras energijai gaminti gali būti naudojamos po rūšiavimo likusios ir perdirbti netinkamos energinę vertę turinčios atliekos ar […]
3) projektinius pasiūlymus, kai statinio statyba arba statiniuose planuojama vykdyti ūkinė veikla patenka į Planuojamos ūkinės veiklos poveikio aplinkai vertinimo įstatym […]
a) ar atlikta atranka dėl poveikio aplinkai vertinimo ar poveikio aplinkai vertinimas ir ar yra galiojanti atrankos dėl poveikio aplinkai vertinimo išvada, kad poveikio a […]
b) kai planuojamai ūkinei veiklai atlikta atranka dėl poveikio aplinkai vertinimo, ar projektiniai pasiūlymai atitinka atrankos išvadoje nurodytą ūkinės veiklos mastą, fi […]
c) kai planuojamai ūkinei veiklai atliktas poveikio aplinkai vertinimas, ar projektiniai pasiūlymai atitinka sprendime nurodytą ūkinės veiklos mastą, fizines ir technines […]
3. Kultūros ministerijos įgaliota institucija ar įstaiga tikrina, kaip kultūros paveldo statinių, taip pat statinių, suprojektuotų kultūros paveldo objektų teritorijose,  […]
4. Lietuvos Respublikos sveikatos apsaugos ministerijos įgaliota institucija ar įstaiga tikrina:
1) ypatingųjų ir neypatingųjų statinių projektinių pasiūlymų, rengiant šio įstatymo 24 straipsnio 1 dalies 1, 2, 4, 12, 13 punktuose nurodytus statinių projektus, atitikt […]
2) statinių projektinius pasiūlymus, kai statiniuose numatyta gaminti, naudoti (ir pakartotinai naudoti), saugoti (išskyrus jonizuojančiosios spinduliuotės generatorius,  […]
5. Lietuvos Respublikos susisiekimo ministerijos įgaliota institucija, įstaiga ar valstybės valdoma įmonė tikrina:
1) projektinius pasiūlymus, kuriuose suprojektuota geležinkelių, valstybinės reikšmės kelių infrastruktūra, statinys geležinkelio kelių ir jų įrenginių, geležinkelių želd […]
2) projektinius pasiūlymus, kai jiems parengti išduotos prisijungimo prie valstybinės reikšmės kelio sąlygos arba kai projektiniuose pasiūlymuose suprojektuoti statiniai, […]
3) pagal Lietuvos Respublikos aviacijos įstatymo 13 straipsnį jos kompetencijai priskirtų statinių projektinius pasiūlymus;
4) Klaipėdos valstybiniame jūrų uoste esančių statinių projektinius pasiūlymus pagal Lietuvos Respublikos Klaipėdos valstybinio jūrų uosto įstatymo nuostatas.
6. Valstybinė energetikos reguliavimo taryba tikrina statomų naujų ar rekonstruojamų energetikos objektų (statinių) projektinius pasiūlymus (projektinių pasiūlymų sprendi […]
7. Susisiekimo komunikacijų savininkai, valdytojai ar naudotojai tikrina projektinius pasiūlymus, kai jie rengiami kelių juostose ar kelių apsaugos zonose.
>>> 8. Lietuvos kariuomenės vadas tikrina pagal Aviacijos įstatymo 13 straipsnį jo kompetencijai priskirtų statinių projektinius pasiūlymus.
9. Lietuvos Respublikos vidaus reikalų ministerijos įgaliota institucija ar įstaiga tikrina pagal Aviacijos įstatymo 13 straipsnį jos kompetencijai priskirtų statinių pro […]
10. Lietuvos Respublikos energetikos ministerijos įgaliota institucija ar įstaiga tikrina:
1) projektinius pasiūlymus objektų, kuriuose planuojama įrengti šilumos gamybos ir (arba) šilumos ir elektros energijos gamybos (kogeneracinius) įrenginius, tiekiančius š […]
2) projektinius pasiūlymus statinių, kuriuose suprojektuotas naujas centrinio šilumos ar vėsumos perdavimo tinklas ir (ar) statinyje įrengiami nauji ir (ar) atnaujinami š […]
11. Lietuvos Respublikos krašto apsaugos ministerija ar jos įgaliota institucija, ar įstaiga tikrina krašto apsaugos objektų apsaugos zonose projektuojamų statinių statyb […]
12. Lietuvos Respublikos vadovybės apsaugos tarnyba tikrina projektinius pasiūlymus statinių, kurie patenka į Vadovybės apsaugos tarnybos saugomų objektų apsaugos zonas,  […]
13. Magistralinio dujotiekio savininkas arba jo įgaliojimą turintis magistralinio dujotiekio valdytojas ar naudotojas tikrina projektinius pasiūlymus statinių, kurie pate […]

### 9611154a8cfc
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos kariuomenės vadas“, kuri paskutinį teisės aktą registre priėmė 2013-08-29
Register: „Lietuvos kariuomenės vadas“ adopted 19 acts, the first 2005-02-07, the last 2013-08-29.
Adopted / register number of the citing law: Lietuvos Respublikos statybos įstatymas

---

## Lietuvos Respublikos asmens duomenų teisinės apsaugos įstatymas
Citing article, whole:
7 straipsnis. Reglamento (ES) 2016/679 ir šio įstatymo taikymo priežiūra
1. Valstybinė duomenų apsaugos inspekcija stebi, kaip taikomas Reglamentas (ES) 2016/679 ir šis įstatymas, ir užtikrina, kad šie teisės aktai būtų taikomi, išskyrus šio įstatymo straipsnius, kurių taikymas pagal šio straipsnio 2 dalį yra žurnalistų etikos inspektoriaus kompetencija.
>>> 2. Žurnalistų etikos inspektorius stebi, kaip taikomas Reglamentas (ES) 2016/679 ir šis įstatymas, ir užtikrina, kad šie teisės aktai būtų taikomi, kai asmens duomenys tvarkomi žurnalistikos tikslais ir akademinės, meninės ar literatūrinės saviraiškos tikslais. Žurnalistų etikos inspektorius atlieka Reglamente (ES) 2016/679 nustatytas priežiūros institucijos užduotis ir turi Reglamente (ES) 2016/679 nustatytus priežiūros institucijos įgaliojimus. Žurnalistų etikos inspektoriui netaikomi Reglamento (ES) 2016/679 57 straipsnio 1 dalies j–l ir n–t punktai, 58 straipsnio 1 dalies b ir c punktai, 2 dalies e, g, h ir j punktai, 3 dalies a, c ir e–j punktai.
3. Valstybinė duomenų apsaugos inspekcija atstovauja Reglamento (ES) 2016/679 taikymo priežiūros institucijoms pagal Reglamentą (ES) 2016/679 įsteigtoje Europos duomenų apsaugos valdyboje.
4. Siekdamos užtikrinti, kad būtų laikomasi Reglamento (ES) 2016/679 63 straipsnyje nurodyto nuoseklumo užtikrinimo mechanizmo, priežiūros institucijos bendradarbiauja tarpusavyje, kai sprendžiami pagal šio straipsnio 2 dalį žurnalistų etikos inspektoriaus kompetencijai priklausantys klausimai.

### 180f415cf6ec
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Žurnalistų etikos inspektorius“, kuri paskutinį teisės aktą registre priėmė 2013-12-18
Register: „Žurnalistų etikos inspektorius“ adopted 169 acts, the first 2001-03-07, the last 2013-12-18.
Adopted / register number of the citing law: Lietuvos Respublikos asmens duomenų teisinės apsaugos įstatymas

---

## LIETUVOS RESPUBLIKOS STATYBOS ĮSTATYMO NR. I-1240 2, 11^1, 12, 14, 18, 22, 24, 27, 27^1, 27^2, 28, 31, 32, 38, 39, 47, 49, 54, 55, 56, 57, 63, 64, 67 STRAIPSNIŲ
Citing article, long: the part in question whole, the rest shortened:
7 straipsnis. 24 straipsnio pakeitimas
1. Pakeisti 24 straipsnio 2^2 dalį ir ją išdėstyti taip:
>>> „2^2. Nekilnojamojo turto registrų informacinėje sistemoje registruotiems statiniams (jų dalims), kurie, turint statybą leidžiantį dokumentą, pradėti statyti iki 2010 m. sausio 1 d. ir neužbaigti ir kurių statybą leidžiantis dokumentas nebegalioja, leidžiama parengti statinių (jų dalių) rekonstravimo arba remonto projektus, aprašus ir pagal juos gauti statybą leidžiančius dokumentus. Statinių (jų dalių), kurie pradėti statyti iki 2010 m. sausio 1 d., statybos pradžia nustatoma vadovaujantis aplinkos ministro nustatyta tvarka.“
2. Pakeisti 24 straipsnio 5 dalį ir ją išdėstyti taip:
„5. Jeigu pateikti ne visi specialiesiems reikalavimams išduoti privalomi pateikti dokumentai ar prašantis išduoti specialiuosius reikalavimus asmuo negali įgyvendinti st […]
3. Pakeisti 24 straipsnio 7 dalį ir ją išdėstyti taip:
„7. Specialieji paveldosaugos reikalavimai ir specialieji saugomos teritorijos tvarkymo ir apsaugos reikalavimai parengiami per 7 darbo dienas gavus savivaldybės administ […]
4. Pakeisti 24 straipsnio 11^1 dalį ir ją išdėstyti taip:
„11^1. Specialieji architektūros reikalavimai, taikomi statinio projektui, privalomi šio įstatymo 37 straipsnio 1 dalyje nustatytais atvejais, kai privaloma informuoti vi […]
5. Pakeisti 24 straipsnio 19 dalį ir ją išdėstyti taip:
„19. Statinio projektą pasirašo statinio projektuotojas ar jo įgaliotas asmuo, statinio projekto vadovas, statinio projekto dalių vadovai, statinio architektai ir statini […]
6. Pakeisti 24 straipsnio 21 dalies 2 punktą ir jį išdėstyti taip:
„2) šiame įstatyme nurodyti projektinius pasiūlymus tikrinantys subjektai, kai pagal šio įstatymo 27^1 straipsnyje nurodytą kompetenciją jie privalėjo tikrinti projektini […]
7. Pakeisti 24 straipsnio 23 dalį ir ją išdėstyti taip:
„23. Specialieji reikalavimai ir prisijungimo sąlygos galioja 5 metus nuo jų išdavimo dienos, jeigu statybą leidžiantis dokumentas negautas arba statybos darbai nepradėti […]
8. Papildyti 24 straipsnį 23^1 dalimi:
„23^1. Kai rengiant statinio projektą buvo išduotos prisijungimo prie susisiekimo komunikacijų ir (ar) inžinerinių tinklų, kuriems statyti privalomas statybą leidžiantis  […]
9. Pakeisti 24 straipsnio 24 dalį ir ją išdėstyti taip:
„24. Šio straipsnio 1 dalyje nurodytų statinių projektų sprendiniai turi atitikti Lietuvos Respublikos įstatymų, kitų teisės aktų, normatyvinių statybos techninių dokumen […]
1) statinio projektui taikomų specialiųjų reikalavimų išdavimo dieną;
2) jeigu specialieji reikalavimai neišduoti arba nebegalioja, statytojo (užsakovo) iniciatyva statinio projektavimo sutarties užregistravimo Lietuvos Respublikos statybos […]
3) jeigu specialieji reikalavimai neišduoti arba nebegalioja, o statinio projektavimo sutartis neužregistruota Lietuvos Respublikos statybos leidimų ir statybos valstybin […]
10. Papildyti 24 straipsnį 25 ir 26 dalimis:
„25. Kai išdavus statybą leidžiantį dokumentą keičiami esminiai statinio projekto sprendiniai, kuriems privaloma gauti naują statybą leidžiantį dokumentą, pakeisto statin […]
26. Kai teisės aktų numatytais atvejais yra privaloma parengti statinio projektą, tačiau nėra privaloma gauti statybą leidžiantį dokumentą, statinio projekto sprendiniai  […]
11. Papildyti 24 straipsnį 27 dalimi:
„27. Statytojo (užsakovo) pageidavimu (jeigu tai numatyta statinio projektavimo sutartyje ir nurodyta statinio projekte) aplinkos ministro nustatyta tvarka statinio proje […]

### xed2096d29b1
Tool says: a time limit has passed.
Details: terminas 2010-01-01 ankstesnis už priėmimo datą 2026-07-07 | limit: 2010-01-01, adopted: 2026-07-07
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS STATYBOS ĮSTATYMO NR. I-1240 2, 11^1, 12, 14, 18, 22, 24, 27, 27^1, 27^2, 28, 31, 32, 38, 39, 47, 49, 54, 55, 56, 57, 63, 64, 67 STRAIPSNIŲ IR 1 PRIEDO PAKEITIMO ĮSTATYMAS

### xc7128902c84
Tool says: a time limit has passed.
Details: terminas 2010-01-01 ankstesnis už priėmimo datą 2026-07-07 | limit: 2010-01-01, adopted: 2026-07-07
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS STATYBOS ĮSTATYMO NR. I-1240 2, 11^1, 12, 14, 18, 22, 24, 27, 27^1, 27^2, 28, 31, 32, 38, 39, 47, 49, 54, 55, 56, 57, 63, 64, 67 STRAIPSNIŲ IR 1 PRIEDO PAKEITIMO ĮSTATYMAS

---

## LIETUVOS RESPUBLIKOS VIENIŠO ASMENS IŠMOKOS ĮSTATYMO NR. XIV-352 2, 3, 5 IR 8 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Citing article, whole:
4 straipsnis. 8 straipsnio pakeitimas
1. Pakeisti 8 straipsnio 3 dalį ir ją išdėstyti taip:
„3. 2022 m. sausio 1 d. įsigalioja tokia šio įstatymo 1 straipsnio 2 dalies redakcija:
>>> „2. Šis įstatymas taikomas pilnamečiams asmenims ir emancipuotiems nepilnamečiams asmenims, kuriems yra nustatytas 55 procentų ir mažesnis darbingumo lygis (iki 2005 m. liepos 1 d. pripažinti I, II ar III grupės invalidais), neįgalumo lygis arba kurie yra sukakę Lietuvos Respublikos socialinio draudimo pensijų įstatyme nustatytą socialinio draudimo senatvės pensijos amžių (toliau – senatvės pensijos amžius).“.“
2. Pakeisti 8 straipsnio 5 dalį ir ją išdėstyti taip:
„5. Įsigaliojus šiam įstatymui, Valstybinio socialinio draudimo fondo administravimo įstaigos:
>>> 1) nuo 2021 m. liepos 1 d. iki 2021 m. spalio 31 d. Valstybinio socialinio draudimo fondo administravimo įstaigose gautus asmenų prašymus skirti vienišo asmens išmoką išnagrinėja ir sprendimus dėl šios išmokos skyrimo priima ne vėliau kaip iki 2021 m. lapkričio 30 d., vienišo asmens išmoką paskirdamos nuo asmens teisės į vienišo asmens išmoką atsiradimo dienos. Paskirtoji vienišo asmens išmoka išmokama šia tvarka:
a) už 2021 m. liepos, rugpjūčio, rugsėjo ir spalio mėnesius – 2021 m. lapkričio mėnesį;
b) už 2021 m. lapkričio mėnesį – 2021 m. gruodžio mėnesį;
c) už 2021 m. gruodžio mėnesį – 2022 m. sausio mėnesį;
2) nuo 2021 m. lapkričio 1 d. Valstybinio socialinio draudimo fondo administravimo įstaigose gautus asmenų prašymus skirti vienišo asmens išmoką nagrinėja ir sprendimus dėl šios išmokos skyrimo priima šio įstatymo 5 straipsnio 10 dalyje nustatytais terminais.“

### xbbcc1a10da2
Tool says: a time limit has passed.
Details: terminas 2005-07-01 ankstesnis už priėmimo datą 2021-11-23 | limit: 2005-07-01, adopted: 2021-11-23
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS VIENIŠO ASMENS IŠMOKOS ĮSTATYMO NR. XIV-352 2, 3, 5 IR 8 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

### xf0dd0a406e7
Tool says: a time limit has passed.
Details: terminas 2021-10-31 ankstesnis už priėmimo datą 2021-11-23 | limit: 2021-10-31, adopted: 2021-11-23
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS VIENIŠO ASMENS IŠMOKOS ĮSTATYMO NR. XIV-352 2, 3, 5 IR 8 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

---

## LIETUVOS RESPUBLIKOS TABAKO, TABAKO GAMINIŲ IR SU JAIS SUSIJUSIŲ GAMINIŲ KONTROLĖS ĮSTATYMO NR. I-1143 1, 2, 4, 4^1, 6, 8, 8^1, 8^2, 8^3, 8^4, 8^7, 9, 13, 15, 1
Citing article, whole:
9^3 straipsnis. Pranešimas apie elektroninių cigarečių ir elektroninių cigarečių pildyklių pateikimą rinkai
>>> 1. Elektroninių cigarečių ir elektroninių cigarečių pildyklių gamintojai ir importuotojai pateikia Narkotikų, tabako ir alkoholio kontrolės departamentui Lietuvos Respublikos Vyriausybės nustatyta tvarka pranešimą apie elektronines cigaretes ir elektroninių cigarečių pildykles, kurias ketina pateikti rinkai. Pranešimas pateikiamas elektronine forma prieš šešis mėnesius iki numatyto kiekvieno prekių ženklo ir kiekvienos rūšies elektroninės cigaretės ar elektroninių cigarečių pildyklės pirmojo pateikimo rinkai. Pranešimas apie elektronines cigaretes ir elektroninių cigarečių pildykles, jau pateiktas rinkai iki 2016 m. gegužės 20 d., pateikiamas per šešis mėnesius nuo 2016 m. gegužės 20 d. Naujas pranešimas pateikiamas kiekvieną kartą, kai elektroninė cigaretė ar elektroninių cigarečių pildyklė iš esmės pakeičiama.
2. Pranešime, atsižvelgiant į tai, ar gaminys yra elektroninė cigaretė, ar elektroninių cigarečių pildyklė, pateikiama ši informacija:
1) gamintojo, atsakingo juridinio ar fizinio asmens Europos Sąjungoje ir, jeigu taikoma, importuotojo į Europos Sąjungą pavadinimas arba vardas, pavardė ir kontaktiniai duomenys;
2) visų gaminio (pagal gaminio prekių ženklą ir rūšį) sudedamųjų dalių ir jį vartojant išsiskiriančių medžiagų, nurodant jų kiekį, sąrašas;
3) su tomis gaminio sudedamosiomis dalimis ir jį vartojant išsiskiriančiomis medžiagomis susiję toksikologiniai duomenys, be kita ko, tokių gaminio sudedamųjų dalių kaitinimo metu, visų pirma nurodant poveikį vartotojų sveikatai jų įkvėpus ir atsižvelgiant inter alia į priklausomybę sukeliantį poveikį;
4) informacija apie nikotino dozavimą ir įsisavinimą vartojant jį įprastu ar pagrįstai nuspėjamu būdu;
5) gaminio sudedamųjų dalių, įskaitant elektroninių cigarečių ir elektroninių cigarečių pildyklių atidarymo ir pripildymo mechanizmą, kai jis taikomas, aprašymas;
6) gamybos proceso aprašymas, įskaitant informaciją apie tai, ar naudojama serijinė gamyba, ir pareiškimas, kad gamybos procese užtikrintas šio Įstatymo reikalavimų laikymasis;
7) pareiškimas, kad gamintojas ir importuotojas prisiima visą atsakomybę už gaminio kokybę ir saugą jį pateikus rinkai ir jį vartojant įprastu ar pagrįstai nuspėjamu būdu.
3. Tuo atveju, kai Narkotikų, tabako ir alkoholio kontrolės departamentas mano, kad pateikta informacija nėra išsami, jis turi teisę prašyti papildyti pateiktą informaciją.
4. Pagal šį straipsnį gauta informacija yra viešai prieinama Narkotikų, tabako ir alkoholio kontrolės departamento interneto svetainėje. Skelbiant šią informaciją, turi būti tinkamai atsižvelgta į būtinybę saugoti komercinę paslaptį.

### xc11dff7437a
Tool says: a time limit has passed.
Details: terminas 2016-05-20 ankstesnis už priėmimo datą 2016-06-09 | limit: 2016-05-20, adopted: 2016-06-09
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS TABAKO, TABAKO GAMINIŲ IR SU JAIS SUSIJUSIŲ GAMINIŲ KONTROLĖS ĮSTATYMO NR. I-1143 1, 2, 4, 4^1, 6, 8, 8^1, 8^2, 8^3, 8^4, 8^7, 9, 13, 15, 16^1, 16^2, 17, 17^1, 19, 26 STRAIPSNIŲ, 
