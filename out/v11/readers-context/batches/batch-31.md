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

## Lietuvos Respublikos krizių valdymo ir civilinės saugos įstatymas
Citing article, long: the part in question whole, the rest shortened:
53 straipsnis. Atsakomybė už šio įstatymo reikalavimų pažeidimus
Asmenys, pažeidę šio įstatymo reikalavimus, atsako Lietuvos Respublikos administracinių nusižengimų kodekso nustatyta tvarka.
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
RESPUBLIKOS PREZIDENTAS VALDAS ADAMKUS
Lietuvos Respublikos
krizių valdymo ir
civilinės saugos įstatymo
1 priedas
SEKTORIAI, SUBSEKTORIAI IR SUBJEKTŲ KATEGORIJOS
Sektorius
Subsektorius
Subjektų kategorijos
1. Energetika
1.1. Elektra
1.1.1. Elektros energetikos įmonės, atliekančios elektros energijos tiekimo funkciją
1.1.2. Elektros energijos skirstomųjų tinklų operatorius
1.1.3. Elektros energijos perdavimo sistemos operatorius
1.1.4. Elektros energijos gamintojas
1.1.5. Paskirtieji elektros energijos rinkos operatoriai, kaip apibrėžiama 2019 m. birželio 5 d. Europos Parlamento ir Tarybos reglamento (ES) 2019/943 dėl elektros energ […]
1.1.6. Elektros energijos rinkos dalyviai, kaip apibrėžiama Reglamento (ES) 2019/943 2 straipsnio 25 punkte, teikiantys elektros energijos paklausos telkimo, energijos ka […]
1.2. Centralizuotas šilumos ir vėsumos tiekimas
1.2.1. Centralizuoto šilumos ar vėsumos energijos tiekimo operatoriai
1.3. Nafta
1.3.1. Naftotiekį valdanti įmonė
1.3.2. Naftos gamybos įmonė
Naftos perdirbimo įmonė
Naftą importuojanti įmonė, naftą įvežanti įmonė, naftos atsargas kaupianti įmonė, naftos atsargas tvarkanti įmonė
1.3.3. Centrinė naftos produktus ir naftos atsargas kaupianti ir tvarkanti organizacija
1.4. Dujos
1.4.1. Gamtinių dujų tiekimo įmonė
1.4.2. Gamtinių dujų skirstymo sistemos operatorius
1.4.3. Gamtinių dujų perdavimo sistemos operatorius
1.4.4. Gamtinių dujų laikymo sistemos operatorius
1.4.5. Suskystintų gamtinių dujų sistemos operatorius
1.4.6. Gamtinių dujų įmonė
1.4.7. Gamtinių dujų perdirbimo ir apdorojimo įrenginių operatoriai
1.5. Vandenilis
1.5.1. Vandenilio gamybos, laikymo ir perdavimo operatoriai
2. Transportas
2.1. Oro transportas
2.1.1. Oro vežėjai, kaip apibrėžiama 2008 m. kovo 11 d. Europos Parlamento ir Tarybos reglamento (EB) Nr. 300/2008 dėl civilinės aviacijos saugumo bendrųjų taisyklių ir p […]
2.1.2. Oro uostas, įskaitant 2013 m. gruodžio 11 d. Europos Parlamento ir Tarybos reglamento (ES) Nr. 1315/2013 dėl Sąjungos transeuropinio transporto tinklo plėtros gair […]
Subjektai, eksploatuojantys oro uostuose esančius pagalbinius įrenginius
2.1.3. Skrydžių valdymo operatoriai, teikiantys skrydžių valdymo paslaugas, kaip apibrėžiama 2004 m. kovo 10 d. Europos Parlamento ir Tarybos reglamento (EB) Nr. 549/2004 […]
2.2. Geležinkelių transportas
2.2.1. Geležinkelių infrastruktūros valdytojas
2.2.2. Geležinkelių įmonė (vežėjas)
2.2.3. Geležinkelių paslaugų įrenginių operatorius
2.3. Vandens transportas
2.3.1. Vidaus vandenų, jūrų ir priekrantės keleivinio ir krovininio vandens transporto bendrovės, kaip apibrėžiama jūrų transporto atžvilgiu 2004 m. kovo 31 d. Europos Pa […]
2.3.2. Uostus, įskaitant jų uosto įrenginius, kaip apibrėžiama Reglamento (EB) Nr. 725/2004 2 straipsnio 11 punkte, valdančios įmonės ir subjektai, vykdantys uostuose esa […]
2.3.3. Laivų eismo tarnybų operatoriai
2.4. Kelių transportas
2.4.1. Kelių direkcijos, kaip apibrėžiama 2014 m. gruodžio 18 d. Komisijos deleguotojo reglamento (ES) Nr. 2015/962, kuriuo papildomos Europos Parlamento ir Tarybos direk […]
2.4.2. Intelektinių transporto sistemų operatoriai
2.5. Viešasis transportas
2.5.1. Viešųjų paslaugų operatoriai, kaip apibrėžiama Europos Parlamento ir Tarybos reglamento (EB) Nr. 1370/2007 dėl keleivinio geležinkelių ir kelių transporto viešųjų  […]
3. Bankininkystė
3.1.1. Kredito įstaigos, kaip apibrėžiama 2013 m. birželio 26 d. Europos Parlamento ir Tarybos reglamento (ES) Nr. 575/2013 dėl prudencinių reikalavimų kredito įstaigoms  […]
4. Finansų rinkų infrastruktūros
4.1.1. Prekybos vietų operatoriai
>>> 4.1.2. Pagrindinės sandorio šalys, kaip apibrėžiama 2013 m. birželio 26 d. Europos Parlamento ir Tarybos reglamento (ES) Nr. 648/2012 dėl ne biržos išvestinių finansinių priemonių, pagrindinių sandorio šalių ir sandorių duomenų saugyklų 2 straipsnio 1 punkte
5. Sveikata
5.1.1. Asmens sveikatos priežiūros įstaigos
5.1.2. Europos Sąjungos etaloninės laboratorijos, nurodytos 2022 m. lapkričio 23 d. Europos Parlamento ir Tarybos reglamento (ES) 2022/2371 dėl didelių tarpvalstybinio po […]
5.1.3. Subjektai, vykdantys vaistų (vaistinių preparatų) mokslinius tyrimus ir eksperimentinę plėtrą
5.1.4. Subjektai, gaminantys pagrindinius farmacijos produktus ir farmacijos preparatus, nurodytus Ekonominės veiklos rūšių klasifikatoriaus (2 redakcija) C skirsnio 21 s […]
5.1.5. Subjektai, gaminantys medicinos priemones, kurios laikomos ypatingos svarbos ekstremaliosios visuomenės sveikatos situacijos atveju (ypatingos svarbos medicinos pr […]
5.1.6. Subjektai, turintys didmeninio platinimo licenciją
6. Geriamasis vanduo
6.1.1. Žmonėms vartoti skirto vandens tiekėjai ir skirstytojai, išskyrus skirstytojus, kuriems žmonėms vartoti skirto vandens skirstymas yra neesminė jų bendrosios kitų p […]
7. Nuotekos
7.1.1. Nuotekas renkančios, šalinančios ar valančios įmonės, išskyrus įmones, kurioms miesto nuotekų, buitinių nuotekų ar pramoninių nuotekų rinkimas, šalinimas ar valyma […]
8. Skaitmeninė infrastruktūra
8.1.1. Interneto duomenų srautų mainų taško teikėjai
8.1.2. Domenų vardų sistemos paslaugų teikėjai
8.1.3. Aukščiausio lygio domenų vardų registravimo paslaugas teikiantys subjektai
8.1.4. Debesijos paslaugų teikėjai
8.1.5. Duomenų centrų paslaugų teikėjai
8.1.6. Paskirstytojo turinio teikimo tinklo teikėjai
8.1.7. Patikimumo užtikrinimo paslaugų teikėjai
8.1.8. Viešųjų elektroninių ryšių tinklų teikėjai
8.1.9. Viešųjų elektroninių ryšių paslaugų teikėjai
9. Viešasis administravimas
9.1.1. Valstybinio administravimo subjektai
10. Kosmosas
10.1.1. Lietuvos Respublikos įsteigtos arba privatiems subjektams priklausančios, jų valdomos ir eksploatuojamos antžeminės infrastruktūros operatoriai, kurie remia kosmi […]
11. Maisto produktų gamyba, maisto perdirbimas ir platinimas
11.1.1. Maisto verslo įmonės, kaip apibrėžiama 2002 m. sausio 28 d. Europos Parlamento ir Tarybos reglamento (EB) Nr. 178/2002, nustatančio maistui skirtų teisės aktų ben […]
_______________
Papildyta priedu:
„Lietuvos Respublikos
krizių valdymo ir
civilinės saugos įstatymo
2 priedas
ĮGYVENDINAMI EUROPOS SĄJUNGOS TEISĖS AKTAI
1. 2003 m. sausio 28 d. Europos Parlamento ir Tarybos direktyva 2003/4/EB dėl visuomenės galimybės susipažinti su informacija apie aplinką ir panaikinanti Tarybos direkty […]
2. 2012 m. liepos 4 d. Europos Parlamento ir Tarybos direktyva 2012/18/ES dėl didelių, su pavojingomis cheminėmis medžiagomis susijusių avarijų pavojaus kontrolės, iš dal […]
3. 2022 m. gruodžio 14 d. Europos Parlamento ir Tarybos direktyva (ES) 2022/2557 dėl ypatingos svarbos subjektų atsparumo, kuria panaikinama Tarybos direktyva 2008/114/EB […]
_______________“.
Priedo pakeitimai:
Pakeitimai:
1.
Lietuvos Respublikos Seimas, Įstatymas
CIVILINĖS SAUGOS ĮSTATYMO 29 STRAIPSNIO PAKEITIMO ĮSTATYMAS
2.
Lietuvos Respublikos Seimas, Įstatymas
CIVILINĖS SAUGOS ĮSTATYMO 11, 23, 24 STRAIPSNIŲ PAKEITIMO IR 26 STRAIPSNIO PRIPAŽINIMO NETEKUSIU GALIOS ĮSTATYMAS
3.
Lietuvos Respublikos Seimas, Įstatymas
CIVILINĖS SAUGOS ĮSTATYMO 2, 3, 6, 7, 9, 10, 12, 13, 14, 15, 19, 20, 21, 22, 25, 28, 29, 30, 31, 32, 33, 34, 35, 38, 39 IR 42 STRAIPSNIŲ, AŠTUNTOJO SKIRSNIO PAVADINIMO PA […]
Šio Įstatymo 2 straipsnio 1 dalis, 4, 5, 11 ir 24 straipsniai įsigalioja nuo 2004 m. balandžio 1 d.
4.
Lietuvos Respublikos Seimas, Įstatymas
CIVILINĖS SAUGOS ĮSTATYMO 3, 9, 10, 12, 13, 14, 19, 22, 24, 29, 30, 31, 32, 33, 34, 37 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO BEI 11, 21 STRAIPSNIŲ PRIPAŽINIMO NETEKUSIAIS GAL […]
Šis įstatymas įsigalioja nuo 2005 m. sausio 1 d.
5.
Lietuvos Respublikos Seimas, Įstatymas
CIVILINĖS SAUGOS ĮSTATYMO 30 STRAIPSNIO PAKEITIMO ĮSTATYMAS
6.
Lietuvos Respublikos Seimas, Įstatymas
CIVILINĖS SAUGOS ĮSTATYMO PAKEITIMO ĮSTATYMAS
Nauja įstatymo redakcija
Šis įstatymas, išskyrus 2 straipsnį, įsigalioja 2010 m. sausio 1 d.
7.
Lietuvos Respublikos Seimas, Įstatymas
LIETUVOS RESPUBLIKOS CIVILINĖS SAUGOS ĮSTATYMO 2, 8, 12, 14, 15, 21, 26, 27, 28, 31 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO ĮSTATYMAS
Šis įstatymas, išskyrus šio straipsnio 2 dalį, įsigalioja 2014 m. balandžio 1 d.
Pakeitimai:
1.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos civilinės saugos įstatymo Nr. VIII-971 2, 5, 6, 12, 14, 15, 22 straipsnių ir priedo pakeitimo įstatymas
2.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos civilinės saugos įstatymo Nr. VIII-971 9 ir 30 straipsnių pakeitimo įstatymas
3.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos civilinės saugos įstatymo Nr. VIII-971 12 ir 14 straipsnių pakeitimo įstatymas
4.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos civilinės saugos įstatymo Nr. VIII-971 2, 8, 9, 11, 12, 14, 22, 27, 28 straipsnių pakeitimo ir Įstatymo papildymo 30-1 straipsniu įstatymas
5.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos civilinės saugos įstatymo Nr. VIII-971 13 straipsnio pakeitimo įstatymas
6.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos civilinės saugos įstatymo Nr. VIII-971 9 straipsnio pakeitimo įstatymas
7.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos civilinės saugos įstatymo Nr. VIII-971 13, 14, 15 straipsnių pakeitimo ir Įstatymo papildymo 14-1 straipsniu įstatymas
8.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos civilinės saugos įstatymo Nr. VIII-971 2, 9, 13, 15, 17, 18, 24, 28, 31 ir 32 straipsnių pakeitimo įstatymas
9.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos civilinės saugos įstatymo Nr. VIII-971 pakeitimo įstatymas
10.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krizių valdymo ir civilinės saugos įstatymo Nr. VIII-971 40 straipsnio pakeitimo įstatymas
11.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krizių valdymo ir civilinės saugos įstatymo Nr. VIII-971 5, 7, 34 ir 40 straipsnių pakeitimo įstatymas
12.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krizių valdymo ir civilinės saugos įstatymo Nr. VIII-971 1, 2, 7, 9, 11, 12, 13, 18, 21, 22, 23, 28, 36, 52 straipsnių, priedo pakeitimo ir Įstatymo  […]

### xda9518f91ea
Tool says: the date of a cited EU act differs from other citations.
Details: cituojamo akto data ar numeris nesutampa | cited: 2013-06-26, key: ['EU', 'reglament', '648/2012'], issuer: sandorio šalys kaip apibrėžiama, dates: {'2012-07-04': 15, '2013-06-26': 2}

---

## Lietuvos Respublikos žemės ūkio bendrovių įstatymas
Citing article, whole:
29 straipsnis. Bendrovės reorganizavimas ir pertvarkymas
1. Bendrovė gali būti reorganizuojama be likvidavimo procedūros šiais būdais:
1) jungimo;
2) skaidymo.
2. Bendrovė turi parengti reorganizavimo projektą, kuriame turi būti nurodyta:
1) reorganizavimo būdas, bendrovės, kurios baigia veiklą, ir bendrovės, tęsiančios savo veiklą;
2) kiekvienos reorganizuojamos bendrovės pavadinimas, teisinė forma, juridinio asmens kodas, registras ir buveinė;
3) kiekvienos reorganizuojamos bendrovės turto įvertinimo ir perkainojimo aktas;
4) teisių bei prievolių, įskaitant nesumokėtas į Valstybinio socialinio draudimo fondo biudžetą, taip pat mokesčio administratoriaus pareigūnų ir kitų valstybės institucijų priskaičiuotas sumas, tarp jų baudas ir delspinigius, iki reorganizavimo ir po reorganizavimo veikiančių įmonių įstatų įregistravimo įstatymų nustatyta tvarka, perėmimo tvarka ir terminai;
5) bendrovių, kurios yra reorganizuojamos, pajininkų pajų paskirstymo po reorganizavimo tvarka;
6) turtinės ir neturtinės pajininkų teisės po bendrovės reorganizavimo;
7) bendrovės valdymo organams ir revizoriams suteikiamos teisės;
8) momentas, nuo kurio baigiančios savo veiklą bendrovės teisės ir pareigos pereina po reorganizacijos tęsiančiai veiklą bendrovei.
3. Po reorganizavimo veiksiančios bendrovės turi parengti savo įmonės įstatus.
4. Apie numatomą reorganizavimą bendrovės valdyba (administracija) privalo viešai paskelbti bendrovės buveinėje ir spaudoje bei raštu informuoti kiekvieną pajininką ir kreditorių ne vėliau kaip prieš 15 dienų iki narių susirinkimo, kurio darbotvarkėje numatyta svarstyti bendrovės reorganizavimą. Kiekvienas pajininkas turi teisę susipažinti su bendrovės reorganizavimo projektu ir kitais su reorganizavimu susijusiais dokumentais, taip pat šiuos dokumentus kopijuoti ir nusirašyti.
>>> 5. Bendrovė gali būti restruktūrizuojama Įmonių restruktūrizavimo įstatymo nustatyta tvarka ir sąlygomis.
6. Bendrovės teisinė forma keičiama ją pertvarkant pagal Civilinio kodekso reikalavimus.
7. Į mažąją bendriją gali būti pertvarkoma bendrovė, kurios visi nariai ir pajininkai yra fiziniai asmenys ir jų yra ne daugiau kaip 10.

### 5563aace6a8d
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2020-01-01: Lietuvos Respublikos įmonių restruktūrizavimo įstatymas
Register: the cited law is not in force since 2020-01-01.

---

## Lietuvos Respublikos akcinės bendrovės "Lietuvos dujos" reorganizavimo įstatymas
Citing article, whole:
3 straipsnis. Reorganizavimo tvarka
1. Reorganizavimo metu akcinės bendrovės „Lietuvos dujos“ turtas vertinamas ir apskaičiuojamas pagal likutinę vertę, vadovaujantis Buhalterinės apskaitos pagrindų įstatymu bei kitais teisės aktais.
2. Akcinės bendrovės „Lietuvos dujos“ visuotinis akcininkų susirinkimas ne mažiau kaip 2/3 balsų dauguma gali priimti nutarimą reorganizuoti bendrovę ir patvirtinti akcinės bendrovės reorganizavimo projektą bei parengtus reorganizavimo metu steigiamų bendrovių įstatus.
3. Patvirtintas reorganizavimo projektas ir jį patvirtinusio visuotinio akcininkų susirinkimo protokolas turi būti perduoti Lietuvos Respublikos įmonių rejestro tvarkytojui ne vėliau kaip per 5 darbo dienas nuo reorganizavimo projektą patvirtinusio susirinkimo dienos.
4. Apie akcinės bendrovės „Lietuvos dujos“ reorganizavimą viešai skelbiama du kartus su ne mažesniu kaip 14 dienų intervalu.
5. Reorganizuojamos akcinės bendrovės „Lietuvos dujos“ visos teisės ir prievolės (įsipareigojimai) perduodami po reorganizavimo veiklą tęsiančiai akcinei bendrovei „Lietuvos dujos“ ir reorganizuojant steigiamoms naujoms akcinėms bendrovėms. Reorganizuojama akcinė bendrovė „Lietuvos dujos“ privalo papildomai užtikrinti prievolių įvykdymą kiekvienam to pareikalavusiam jos kreditoriui. Akcinė bendrovė „Lietuvos dujos“ gali prievolių įvykdymo papildomai neužtikrinti, jei jos įsipareigojimų kreditoriui įvykdymas yra pakankamai užtikrintas neabejotino patikimumo apsaugos priemonėmis – įkeitimu, laidavimu ar garantija.
>>> 6. Akcinės bendrovės „Lietuvos dujos“ reorganizavimo metu steigiamos bendrovės ir jų įstatai registruojami po steigiamųjų akcininkų susirinkimų, vadovaujantis Įmonių rejestro įstatymu. Reorganizavimo metu steigiamos bendrovės vietoj steigimo sutarties pateikia akcinės bendrovės „Lietuvos dujos“ visuotinio akcininkų susirinkimo, patvirtinusio reorganizavimo projektą, protokolą.
7. Valstybės garantijos bankams dėl suteiktų paskolų akcinei bendrovei „Lietuvos dujos“ galioja ir po reorganizavimo veiksiančioms bendrovėms, perėmusioms prievoles pagal šias paskolas.
8. Akcinės bendrovės „Lietuvos dujos“ reorganizavimo projekte, suderinus su Finansų ministerija, turi būti apibrėžtas akcinės bendrovės „Lietuvos dujos“ prievolių pagal valstybės vardu ar su valstybės garantija gautas paskolas perėmimas.
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
RESPUBLIKOS PREZIDENTAS VALDAS ADAMKUS
______________

### 4e767216f6a8
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2004-01-01: Lietuvos Respublikos įmonių rejestro įstatymas
Register: the cited law is not in force since 2004-01-01.

---

## Lietuvos Respublikos laisvės gynėjo teisinio statuso įstatymas
Citing article, whole:
>>> Lietuvos Respublikos Aukščiausioji Taryba 1991 m. sausio 12 d. nutarimu Nr. I-934 „Dėl priemonių Lietuvos Respublikai ginti“ pažymi, kad „nep

### xfa9d5419a4a
Tool says: the date or number of a cited act does not agree with the register.
Details: cituojamo akto data ar numeris nesutampa | cited: 1991-01-12, register: ['1995-06-08'], number: I-934

### x775c7e34c01
Tool says: the date or number of a cited act does not agree with the register.
Details: cituojamo akto data ar numeris nesutampa | cited: 1991-01-12, register: ['1995-06-08'], number: I-934

---

## Lietuvos Respublikos Seimo statutas
Citing article, whole:
136 straipsnis. Lietuvos radijas ir televizija reguliariai
¶1 rengia reportažus apie atvirus Seimo posėdžius. Seimui nutarus,
¶2 atskiri posėdžiai transliuojami per radiją ar televiziją ištisai
¶3 Lietuvos radijui ir televizijai priimtinu laiku. Ginčytinais
¶4 atvejais, reikalaujant frakcijoms, klausimą sprendžia Seimas.
¶5 Apie posėdžių darbotvarkę radijo ir televizijos atstovus
¶6 informuoja Seimo kancleris.
>>> ¶7 Darbui reikalingais dokumentais akredituotus žurnalistus
¶8 aprūpina Seimo informacijos ir analizės tarnybos.

### f2dee45ee167
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos Seimo informacija“, kuri paskutinį teisės aktą registre priėmė 2013-12-21
Register: „Lietuvos Respublikos Seimo informacija“ adopted 217 acts, the first 1993-07-28, the last 2013-12-21.

---

## Lietuvos Respublikos valstybės gynybos fondo įstatymas
Citing article, whole:
2 straipsnis. Pagrindinės šio įstatymo sąvokos
>>> ¶1 Šiame įstatyme vartojamos sąvokos suprantamos taip, kaip apibrėžiamos arba suprantamos Lietuvos Respublikos akcizų įstatyme, Lietuvos Respublikos gyventojų pajamų mokesčio įstatyme, Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatyme, Lietuvos Respublikos krizių valdymo ir civilinės saugos įstatyme, Lietuvos Respublikos laikinojo solidarumo įnašo įstatyme, Lietuvos Respublikos mobilizacijos ir priimančiosios šalies paramos įstatyme, Lietuvos Respublikos mokėjimų įstatyme, Lietuvos Respublikos nekilnojamojo turto mokesčio įstatyme, Lietuvos Respublikos pelno mokesčio įstatyme, Lietuvos Respublikos saugumo įnašo įstatyme ir Lietuvos Respublikos valstybės iždo įstatyme.

### b90cda0906bd
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2026-06-17: Lietuvos Respublikos laikinojo solidarumo įnašo įstatymas
Register: the cited law is not in force since 2026-06-17.

---

## Dėl Lietuvos Respublikos vietos savivaldos įstatymo įgyvendinimo
Citing article, whole:
2 straipsnis. Žemesniosios pakopos savivaldybių tarybų
¶1 įgaliojimai pasibaigia savivaldybių tarybų rinkimų dieną.
¶2 Savivaldybių tarybų pareigūnų, išrinktų ar paskirtų pagal
>>> ¶3 Lietuvos Respublikos vietos savivaldos pagrindų įstatymo 8
¶4 straipsnį (tarybų pirmininkų, jų pavaduotojų), 12 straipsnį
¶5 (merų, viršaičių, jų pavaduotojų), 17 straipsnį (merų, valdytojų,
¶6 jų pavaduotojų, valdybų sekretorių), įgaliojimai pasibaigia tą
¶7 dieną, kurią šaukiamas naujai išrinktos savivaldybės tarybos
¶8 pirmasis posėdis.

### 831c4be636ea
Tool says: a law that is no longer in force is cited.
Details: „8
straipsnį“ → Lietuvos Respublikos vietos savivaldos pagrindų įstatymas vietos savivaldos pagrindų įstatymo
Reference: „8
straipsnį“ at 2 str. 1 d.
Register: the cited law is not in force since 1995-03-26.

---

## Lietuvos Respublikos valstybinio socialinio draudimo fondo biudžeto 2015 metų rodiklių patvirtinimo įstatymas
Citing article, whole:
5 straipsnis. Lėšos Lietuvos Respublikos užimtumo rėmimo įstatymo nustatytoms aktyvios darbo rinkos politikos priemonėms įgyvendinti
>>> ¶1 Lietuvos Respublikos užimtumo rėmimo įstatymo nustatytoms aktyvios darbo rinkos politikos priemonėms įgyvendinti 2015 metais skirti 28 962 002 eurus nedarbo draudimo lėšų.

### 5881d41fa391
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2017-07-01: Lietuvos Respublikos užimtumo rėmimo įstatymas
Register: the cited law is not in force since 2017-07-01.

---

## Lietuvos Respublikos įstatymas dėl užsieniečių teisinės padėties
Citing article, whole:
140^25 straipsnis. Skundo padavimas ir skundo padavimo terminas
1. Skundas dėl sprendimų, nurodytų šio Įstatymo 77 straipsnio 1 dalyje, 86 straipsnio 3 dalyje, 87 straipsnio 3 dalyje, 125, 126 ir 133 straipsniuose, gali būti paduotas Regionų administraciniam teismui per 7 dienas nuo sprendimo įteikimo dienos.
>>> 2. Teismo sprendimas, priimtas dėl šio straipsnio [[1 dalyje]] nurodyto sprendimo, gali būti skundžiamas Lietuvos vyriausiajam administraciniam teismui per 14 dienų nuo sprendimo paskelbimo Administracinių bylų teisenos įstatymo nustatyta tvarka.

Cited place: in the same article, shown above.

OLDER EDITION (2022-04-01) of the cited article:
140^25 straipsnis. Apskųsto sprendimo vykdymo sustabdymas
1. Apskųsto sprendimo vykdymas sustabdomas šio Įstatymo 139 straipsnio 1 dalies 1, 4 ir 5 punktuose nurodytais atvejais.
2. Šio straipsnio 1 dalyje nenustatytu atveju apskųsto sprendimo vykdymas gali būti sustabdomas atitinkamo administracinio teismo nutartimi dėl reikalavimo užtikrinimo priemonių. Teismas nutartį dėl reikalavimo užtikrinimo priemonių priima ne vėliau kaip per 2 dienas nuo prašymo taikyti tokias priemones gavimo dienos, o jeigu toks prašymas pateikiamas kartu su skundu, – nuo skundo gavimo dienos.

Cited law (where the old text stands now), 140^26 straipsnis today:
140^26 straipsnis. Apskųsto sprendimo vykdymo sustabdymas
1. Apskųsto sprendimo vykdymas sustabdomas šio Įstatymo 139 straipsnio 1 dalies 4 ir 5 punktuose nurodytais atvejais.
2. Šio straipsnio 1 dalyje nenustatytu atveju apskųsto sprendimo vykdymas gali būti sustabdomas Regionų administracinio teismo nutartimi dėl reikalavimo užtikrinimo priemonių. Teismas nutartį dėl reikalavimo užtikrinimo priemonių priima ne vėliau kaip per 2 dienas nuo prašymo taikyti tokias priemones gavimo dienos, o jeigu toks prašymas pateikiamas kartu su skundu, – nuo skundo gavimo dienos.

### 2ea3f97c7605
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „1 dalyje“ veda į  įstatymas dėl užsieniečių teisinės padėties 140^25 str. 1 d., bet tekstas, kuris ten buvo 2022-04-01 redakcijoje, dabar yra 140^26 str. 1 d.
Reference: „1 dalyje“ at 140^25 str. 2 d.

---

## Lietuvos Respublikos pašarų įstatymas
Citing article, whole:
3 straipsnis. Pagrindinės šio įstatymo sąvokos
1. Genetiškai modifikuotas pašaras – kaip apibrėžta Reglamento (EB) Nr. 1829/2003 2 straipsnio 7 punkte.
2. Gyvūnas – kaip apibrėžta 2016 m. kovo 29 d. Europos Parlamento ir Tarybos reglamento (ES) 2016/429 dėl užkrečiamųjų gyvūnų ligų, kuriuo iš dalies keičiami ir panaikinami tam tikri gyvūnų sveikatos srities aktai („Gyvūnų sveikatos teisės aktas“), 4 straipsnio 1 punkte.
3. Kombinuotasis pašaras – kaip apibrėžta Reglamento (EB) Nr. 767/2009 3 straipsnio 2 dalies h punkte.
4. Nepageidaujama medžiaga pašare – pašarams skirtame produkte ar ant jo esanti medžiaga, išskyrus patogenines medžiagas, kelianti potencialią grėsmę gyvūnų ir (ar) žmonių sveikatai arba aplinkai ir galinti turėti neigiamą poveikį gyvulininkystės produkcijai.
5. Nesąžininga pašarų ūkio subjekto veikla – pašarų ūkio subjekto pašarų tvarkymą, įvežimą į Lietuvos Respubliką ar eksportą reglamentuojančių teisės aktų pažeidimas, kuriuo siekiama ekonominės naudos ir apgaunamas pašarų pirkėjas.
6. Pašaras – kaip apibrėžta Reglamento (EB) Nr. 178/2002 3 straipsnio 4 punkte.
7. Pašarinės žaliavos – kaip apibrėžta Reglamento (EB) Nr. 767/2009 3 straipsnio 2 dalies g punkte.
8. Pašaro papildas – kaip apibrėžta Reglamento (EB) Nr. 767/2009 3 straipsnio 2 dalies j punkte.
9. Pašaro priedas – kaip apibrėžta Reglamento (EB) Nr. 1831/2003 2 straipsnio 2 dalies a punkte.
10. Pašarų atsekamumas – kaip apibrėžta Reglamento (EB) Nr. 178/2002 3 straipsnio 15 punkte.
11. Pašarų įvežimas į Lietuvos Respubliką – pašarų įvežimas į Lietuvos Respublikos teritoriją iš teritorijų, nenurodytų Reglamento (ES) 2017/625 I priede, siekiant juos tiekti rinkai arba vežti per Europos Sąjungos teritoriją tranzitu.
12. Pašarų tiekimas mažais kiekiais vietinei rinkai – pirmine pašarų gamyba užsiimančių pašarų ūkio subjektų, kurių žemės ūkio naudmenos neviršija 3 ha, pagamintų pašarų tiekimas iš savo ūkio tiesiogiai vietinių ūkių reikmėms.
13. Pašarų tiekimas rinkai – kaip apibrėžta Reglamento (EB) Nr. 178/2002 3 straipsnio 8 punkte.
14. Pašarų tvarkymas – veiksmai su pašaru ar atskiromis jo sudedamosiomis dalimis (įskaitant pašaro gaminimą, ruošimą, perdirbimą, pakavimą, laikymą, saugojimą, gabenimą, paskirstymą, tiekimą, pateikimą parduoti, pardavimą), galintys daryti poveikį pašaro saugai, kokybei ir mitybos vertei, taip pat pašarų naudojimas.
15. Pašarų ūkio subjektas – ši sąvoka atitinka sąvoką „pašarų verslo operatorius“ ir vartojama ta pačia reikšme, kaip apibrėžta Reglamento (EB) Nr. 178/2002 3 straipsnio 6 punkte.
>>> 16. Pašarų ūkio subjekto patvirtinimas – teisės vykdyti veiklą, nurodytą šio įstatymo [[5 straipsnio 4 dalyje]], suteikimas pašarų ūkio subjektui ir jo įtraukimas į Lietuvos Respublikos pašarų ūkio subjektų registrą.
>>> 17. Pašarų ūkio subjekto registravimas – teisės vykdyti kitą negu šio įstatymo [[5 straipsnio 4 dalyje]] nurodytą pašarų tvarkymo veiklą suteikimas pašarų ūkio subjektui ir jo įtraukimas į Pašarų ūkio subjektų registrą.
18. Pirminė pašarų gamyba – kaip apibrėžta Reglamento (EB) Nr. 183/2005 3 straipsnio f punkte.
19. Premiksas – kaip apibrėžta Reglamento (EB) Nr. 1831/2003 2 straipsnio 2 dalies e punkte.
20. Saugus pašaras – pašaras, kuris naudojamas įprastomis gamintojo nustatytomis ar galimomis iš anksto pagrįstai numatyti naudojimo sąlygomis, įskaitant ir kitokį gamintojo nurodytą naudojimą, nesukelia jokios rizikos arba gali kelti gyvūnų ir žmonių, turinčių sąlytį su pašarais, gyvybei ir sveikatai ne didesnę riziką negu ta, kuri teisės aktų nustatyta kaip leidžiama ir laikoma atitinkančia tinkamą šių gyvūnų ir žmonių, turinčių sąlytį su pašarais, apsaugą, kai įvertinta:
1) pašaro sudėtis, pakuotė, ženklinimas, gamybos ir naudojimo tvarka, priežiūra naudojant;
2) poveikis kitiems pašarams, jeigu jie bus naudojami kartu;
3) pašaro pateikimas naudotojui, naudojimo instrukcija ir kita gamintojo pateikta informacija;
4) poveikis jautriems gyvūnams, kuriems tas pašaras gali būti kenksmingas;
5) pašaro tinkamumo naudoti terminas ir laikymo sąlygos.
21. Savikontrolės sistema – pašarų ūkio subjekto vykdoma kontrolės sistema, kuria jis užtikrina savo tvarkomų pašarų saugą.
22. Specialusis pašaras – kaip apibrėžta Reglamento (EB) Nr. 767/2009 3 straipsnio 2 dalies o punkte.
23. Tarpinis produktas – kaip apibrėžta Reglamento (ES) 2019/4 3 straipsnio 2 dalies b punkte.
24. Vaistinis pašaras – kaip apibrėžta Reglamento (ES) 2019/4 3 straipsnio 2 dalies a punkte.
25. Valstybinė pašarų priežiūra – Valstybinės maisto ir veterinarijos tarnybos veikla, apimanti metodinės pagalbos pašarų ūkio subjektams teikimą, prižiūrėjimą, kaip šie subjektai laikosi pašarų sritį reglamentuojančiuose teisės aktuose, įskaitant Reglamentą (ES) 2017/625, nustatytų reikalavimų, kontroliavimą, ar tinkamai tuos reikalavimus vykdo, ir kitų priemonių, kuriomis užtikrinamas tinkamas pašarų sritį reglamentuojančių teisės aktų reikalavimų laikymasis, įgyvendinimą.
26. Kitos šiame įstatyme vartojamos sąvokos atitinka sąvokas, nurodytas Reglamento (ES) 2017/625 3 straipsnyje, Lietuvos Respublikos veterinarijos įstatyme, Lietuvos Respublikos pluoštinių kanapių įstatyme, Lietuvos Respublikos reklamos įstatyme, Lietuvos Respublikos nesąžiningos komercinės veiklos vartotojams draudimo įstatyme.
II SKYRIUS
VALSTYBĖS INSTITUCIJŲ KOMPETENCIJA

Cited law (Lietuvos Respublikos pašarų įstatymas), 5 straipsnis today:
5 straipsnis. Pašarų ūkio subjektų registras
1. Lietuvos Respublikos Vyriausybė steigia Pašarų ūkio subjektų registrą, tvirtina jo nuostatus ir paskiria tvarkytojus. Pašarų ūkio subjektų registro valdytoja – Žemės ūkio ministerija.
2. Pašarų ūkio subjektų registro objektas – pašarų ūkio subjektai, išskyrus nurodytus šio įstatymo 6 straipsnio 3 dalyje.
3. Pašarų ūkio subjektai patvirtinami ir (arba) registruojami, jų patvirtinimas ir (arba) registravimas sustabdomas, pakeičiamas arba atšaukiamas Reglamente (EB) Nr. 183/2005 ir Ūkio subjektų, kurie verčiasi su pašarais susijusia veikla, patvirtinimo taisyklėse arba Ūkio subjektų, kurie verčiasi su pašarais susijusia veikla, registravimo taisyklėse nustatyta tvarka.

### fc90014e4212
Tool says: the cited place does not exist in the same law.
Details: „5 straipsnio 4 dalyje“ → Lietuvos Respublikos pašarų įstatymas 5 str. 4 d.
Reference: „5 straipsnio 4 dalyje“ at 3 str. 16 d.

### fc6b97847ea0
Tool says: the cited place does not exist in the same law.
Details: „5 straipsnio 4 dalyje“ → Lietuvos Respublikos pašarų įstatymas 5 str. 4 d.
Reference: „5 straipsnio 4 dalyje“ at 3 str. 17 d.

---

## Lietuvos Respublikos statybos įstatymas
Citing article, long: the part in question whole, the rest shortened:
27^2 straipsnis. Pranešimas apie statybos pradžią
>>> 1. Statytojas (užsakovas) privalo Lietuvos Respublikos statybos leidimų ir statybos valstybinės priežiūros informacinėje sistemoje „Infostatyba“ pranešti apie statybos pradžią, kai šio įstatymo 27 straipsnio 1 dalyje, išskyrus šios dalies [[6 ir 6^1 punktus]], nurodytais atvejais privalomas statybą leidžiantis dokumentas arba šio įstatymo 27 straipsnio 1^1 dalyje nurodytais atvejais.
2. Statytojas (užsakovas) gali pradėti statybos darbus, kai pranešant apie statybos pradžią jo pateikti šio straipsnio 5 dalyje nurodyti dokumentai aplinkos ministro nust […]
3. Kai išduodant statybą leidžiantį dokumentą projektinius pasiūlymus patikrina Kultūros ministerijos įgaliota institucija ar įstaiga pagal šio įstatymo 27^1 straipsnio 3 […]
4. Kai šio straipsnio 1 dalyje nurodytais atvejais privaloma pranešti apie statybos pradžią, statybos darbus galima vykdyti tik pagal statinio projekto, užregistruoto Lie […]
5. Pranešimą apie statybos pradžią sudaro šie dokumentai:
1) statybą leidžiantis dokumentas (kai jis privalomas pagal šio įstatymo 27 straipsnio 1 dalį). Jeigu statybą leidžiantis dokumentas neprivalomas, turi būti pateikti šio  […]
2) projektiniai pasiūlymai, pagal kuriuos išduotas statybą leidžiantis dokumentas, parengti aplinkos ministro nustatyta tvarka ir sąlygomis. Jeigu statybą leidžiantis dok […]
3) techninis darbo projektas, pagal kurį bus vykdomi statybos darbai, parengtas aplinkos ministro nustatyta tvarka ir sąlygomis. Techninis darbo projektas gali būti patei […]
4) techninio darbo projekto ekspertizės aktas ir dokumentas, patvirtinantis, kad statinio projekto (jo dalies) ekspertizės rangovas yra apsidraudęs šio įstatymo 45 straip […]
5) susisiekimo komunikacijų ir inžinerinių tinklų, kuriems statyti privalomas statybą leidžiantis dokumentas, savininkų, valdytojų ar naudotojų išvada, kad techninio darb […]
6) statinio projekto priėmimo–perdavimo aktas, kuriuo statinio projektuotojas perdavė statinio projektą statytojui (užsakovui);
7) informacija apie pasirašytą savivaldybės infrastruktūros plėtros sutartį ar sumokėtą savivaldybės infrastruktūros plėtros įmoką, kai tai privaloma vadovaujantis Saviva […]
8) dokumentas, patvirtinantis atlyginimo už teisę statyti valstybinėje žemėje sumokėjimą į valstybės biudžetą, kaip nustatyta Žemės įstatymo 10 straipsnyje;
9) dokumentas, patvirtinantis šio įstatymo 1 priede nurodytos įmokos už savavališkos statybos įteisinimą sumokėjimą, ir dokumentai, pagrindžiantys šios įmokos apskaičiavi […]
10) dokumentas, patvirtinantis šio įstatymo 1 priede nurodytos įmokos už nepranešimą apie statybos pradžią sumokėjimą, jeigu dėl tokios įmokos Teritorijų planavimo ir sta […]
11) informacija apie paskirtą statinio projekto vykdymo priežiūros vadovą, statinio statybos techninį prižiūrėtoją, statinio statybos vadovą, rangovą (generalinį rangovą) […]
12) informacija apie statybos organizavimo būdą: rangos, ūkio ar mišrųjį (dalį darbų atliekant rangos, dalį – ūkio būdu).
13) kai suprojektuoti statiniai patenka į teritorijas, kuriose taikomos specialiosios žemės naudojimo sąlygos, Specialiųjų žemės naudojimo sąlygų įstatyme nurodytų asmenų […]
5^1. Šio įstatymo 27 straipsnio 1^1 dalies 8 punkte nurodytais atvejais pranešimą apie statybos pradžią sudaro:
1) techninis darbo projektas, pagal kurį bus vykdomi statybos darbai, parengtas aplinkos ministro nustatyta tvarka ir sąlygomis, ir dokumentas, patvirtinantis, kad statin […]
2) techninio darbo projekto ekspertizės aktas ir dokumentas, patvirtinantis, kad statinio projekto (jo dalies) ekspertizės rangovas yra apsidraudęs šio įstatymo 45 straip […]
3) informacija apie paskirtą statinio projekto vykdymo priežiūros vadovą, statinio statybos techninį prižiūrėtoją, statinio statybos vadovą, rangovą (generalinį rangovą)  […]
4) galiojanti atrankos dėl poveikio aplinkai vertinimo išvada, kad poveikio aplinkai vertinimas neprivalomas, arba galiojantis sprendimas dėl planuojamos ūkinės veiklos p […]
5) informacija apie pasirašytą savivaldybės infrastruktūros plėtros sutartį ar sumokėtą savivaldybės infrastruktūros plėtros įmoką, kai tai privaloma vadovaujantis Saviva […]
6) dokumentas, patvirtinantis atlyginimo už teisę statyti valstybinėje žemėje sumokėjimą į valstybės biudžetą, kaip nustatyta Žemės įstatymo 10 straipsnyje;
7) susisiekimo komunikacijų ir inžinerinių tinklų, kuriems statyti privalomas statybą leidžiantis dokumentas, savininkų, valdytojų ar naudotojų išvada, kad techninio darb […]
8) žemės sklypo bendraturčių rašytinis sutikimas, jeigu žemės sklypas jiems priklauso bendrosios nuosavybės teise;
9) kai žemės sklype (teritorijoje), kurio nuosavybės teise ar kita valdymo ir naudojimo teise nevaldo statytojas (užsakovas), numatoma vykdyti statybos darbus ir šio įsta […]
10) statinio (jo dalies) bendraturčių rašytinis sutikimas, jeigu statinys (jo dalis) jiems priklauso bendrosios nuosavybės teise;
11) jeigu suprojektuotus statinius numatoma statyti mažesniais negu norminiai atstumais iki kitų statinių, – tų statinių savininkų, kai yra atitinkamas savininko įgalioji […]
12) statinio kadastro duomenų byla, išskyrus statant naują statinį;
13) žemės sklypo savininko, valstybinės ar savivaldybės žemės patikėtinio sutikimas dėl Specialiųjų žemės naudojimo sąlygų įstatyme nurodytų teritorijų, kuriose taikomos  […]
14) kai suprojektuoti statiniai patenka į teritorijas, kuriose taikomos specialiosios žemės naudojimo sąlygos, Specialiųjų žemės naudojimo sąlygų įstatyme nurodytų asmenų […]
15) visuomenės informavimo apie numatomą statinių projektavimą dokumentai.
6. Už šio straipsnio 5 ir 5^1 dalyse nurodytų dokumentų tikrumą atsako statytojas (užsakovas).
7. Apie pradedamus statybos darbus, siekiant sukurti galimybes visuomenei ginti teisę gyventi sveikatai ir gerovei tinkamoje aplinkoje, visuomenė informuojama per TPS „Va […]

Cited place: in the same article, shown above.

### 19d85dd49435
Tool says: the cited place does not exist in the same law.
Details: „6 ir 6^1 punktus“ → Lietuvos Respublikos statybos įstatymas 27^2 str. 1 d. 6 p.
Reference: „6 ir 6^1 punktus“ at 27^2 str. 1 d.

### 6b6057e9d83c
Tool says: the cited place does not exist in the same law.
Details: „6 ir 6^1 punktus“ → Lietuvos Respublikos statybos įstatymas 27^2 str. 1 d. 6^1 p.
Reference: „6 ir 6^1 punktus“ at 27^2 str. 1 d.

---

## Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymas
Citing article, long: the part in question whole, the rest shortened:
37 straipsnis. Atsinaujinančių išteklių kuro ir kuro iš perdirbtų neatsinaujinančių išteklių atliekų tvarumo sistema
1. Atsinaujinančių išteklių kuras ir kuras iš perdirbtų neatsinaujinančių išteklių atliekų turi atitikti šio įstatymo 38 straipsnyje nustatytus tvarumo ir išmetamųjų šiltnamio efektą sukeliančių dujų kiekio sumažėjimo kriterijus, nepaisant to, kurioje pasaulio šalyje užauginta (gauta) žaliava jiems gaminti:
1) apskaičiuojant šio įstatymo 1 straipsnio 4 dalyje nustatytą energijos gamybos iš atsinaujinančių išteklių energijos dalį ir šio įstatymo 5 dalyje nustatytas atsinaujinančių išteklių energijos, elektros energijos, centralizuotai ir ne centralizuotai tiekiamos šilumos energijos, iš atsinaujinančių energijos išteklių pagaminto nebiologinės kilmės kuro ir pažangių energijos iš atsinaujinančių energijos išteklių gamybos technologijų dalis;
2) vertinant energijos gamintojų atitiktį įpareigojimams naudoti atsinaujinančių išteklių energiją;
3) teikiant finansinę paramą už biodegalų ir skystųjų bioproduktų naudojimą;
4) įmaišant biodegalus į benziną ar dyzeliną, kaip nurodyta Alternatyviųjų degalų įstatyme.
2. Apskaičiuojant šio įstatymo 1 straipsnio 4 dalyje nustatytą energijos gamybos iš atsinaujinančių išteklių energijos dalį, palyginti su šalies bendruoju galutiniu energ […]
3. Vyriausybės įgaliota institucija turi teisę reikalauti, kad ūkinę veiklą vykdantys asmenys pagrįstų tiekiamų ir (ar) gaminamų biodegalų, atsinaujinančių išteklių kuro  […]
4. Siekiant užtikrinti biodegalų, atsinaujinančių išteklių kuro ir kuro iš perdirbtų neatsinaujinančių išteklių atliekų atitiktį tvarumo ir išmetamųjų šiltnamio efektą su […]
1) leidžia maišyti skirtingomis tvarumo ir išmetamųjų šiltnamio efektą sukeliančių dujų kiekio sumažėjimo charakteristikomis pasižyminčių žaliavų ir kuro partijas;
2) leidžia maišyti skirtingos energinės vertės žaliavų partijas, siekiant jas toliau perdirbti, jeigu žaliavų partijų dydis pakoreguojamas pagal jų energinę vertę;
3) reikalauja, kad informacija apie šios dalies 1 punkte nurodytų žaliavų ir kuro partijų tvarumo ir išmetamųjų šiltnamio efektą sukeliančių dujų kiekio sumažėjimo charak […]
4) numato, kad visų iš mišinio paimtų dalių suma turi tas pačias tvarumo charakteristikas esant tam pačiam žaliavų ir kuro partijų kiekiui, kaip visų į mišinį įmaišytų ža […]
5) užtikrina, kad į kiekvieną žaliavų ir kuro partiją būtų atsižvelgiama tik vieną kartą, apskaičiuojant bendrą galutinį energijos iš atsinaujinančių išteklių suvartojimą […]
6) užtikrina informacijos apie paramą, skirtą žaliavų ir kuro partijos gamybai, pateikimą.
5. Perdirbant žaliavų ir kuro partiją, informacija apie žaliavų ir kuro partijos tvarumo ir išmetamųjų šiltnamio efektą sukeliančių dujų kiekio sumažėjimo charakteristika […]
1) jeigu perdirbant žaliavos partiją gaunama tik vienos rūšies produkcija, skirta biodegalų, skystųjų bioproduktų, biomasės kuro, iš atsinaujinančių energijos išteklių pa […]
2) jeigu perdirbant žaliavos partiją gaunama daugiau negu vienos rūšies produkcija, skirta biodegalų, skystųjų bioproduktų, biomasės kuro, iš atsinaujinančių energijos iš […]
6. Ūkinę veiklą vykdantys asmenys, siekiantys gauti sertifikatą, patvirtinantį atsinaujinančių išteklių kuro ir kuro iš perdirbtų neatsinaujinančių išteklių atliekų atiti […]
7. Sertifikavimo įmonė atlieka ūkinę veiklą vykdančių asmenų pateiktos informacijos nepriklausomą auditą ir išduoda sertifikatą arba pateikia motyvuotą atsisakymą jį išdu […]
8. Šio straipsnio 6 ir 7 dalių nuostatos taikomos neatsižvelgiant į tai, ar atsinaujinančių išteklių kuras ir kuras iš perdirbtų neatsinaujinančių išteklių atliekų gamina […]
9. Ūkinę veiklą vykdantys asmenys, biodegalų, skystųjų bioproduktų tiekėjai savo interneto svetainėse skelbia aktualią informaciją apie tiekiamų biodegalų ir skystųjų bio […]
10. Vyriausybės įgaliota institucija kiekvienais metais teikia Europos Komisijai suvestinę informaciją apie tai, kaip ūkinės veiklos vykdytojai užtikrina atitiktį šio įst […]
11. Jeigu ūkinę veiklą vykdantis asmuo pateikia įrodymų ar duomenų, gautų pagal Europos Komisijos sprendimu pripažintą savanorišką schemą ar pagal Europos Sąjungos su užs […]
12. Subjekto, nurodyto Energetikos įstatymo 13^1 straipsnyje, prašymu sertifikavimo įmonės privalo pateikti nepriklausomo audito ataskaitą ir informaciją, kuria remiantis […]
>>> 13. Apskaičiuojant šio straipsnio [[1 dalies 1 punkte]] nurodytą rodiklį, vertinant energijos gamintojų atitiktį įpareigojimams naudoti atsinaujinančių išteklių energiją ir teikiant finansinę paramą už biomasės kuro, biodegalų ir skystųjų bioproduktų naudojimą, įskaitomi biomasės kuras, biodegalai ir skystieji bioproduktai, pagaminti naudojant atliekas ir liekanas, išskyrus žemės ūkio, akvakultūros, žuvininkystės ir miško kirtimo liekanas, atitinkantys tik šio įstatymo 38 straipsnio 2 dalyje nustatytus išmetamųjų šiltnamio efektą sukeliančių dujų kiekio sumažėjimo kriterijus. Atliekos ir liekanos, perdirbamos į produktą, iš kurio gaminami biodegalai ir skystieji bioproduktai, taip pat privalo atitikti šio įstatymo 38 straipsnio 2 dalyje nustatytus išmetamųjų šiltnamio efektą sukeliančių dujų kiekio mažėjimo kriterijus.
14. Šio įstatymo 38 straipsnio 2, 3, 6, 7, 9, 10, 11, 12, 13 ir 14 dalyse nustatyti tvarumo ir išmetamųjų šiltnamio efektą sukeliančių dujų kiekio sumažėjimo kriterijai t […]
15. Biodegalai ir skystieji bioproduktai, taip pat biomasės kuras, pagaminti iš atliekų ir liekanų, susidariusių ne miško žemėje, bet žemės ūkio paskirties žemėje, įverti […]

Cited place: in the same article, shown above.

OLDER EDITION (2025-06-01) of the cited article:
37 straipsnis. Biodegalų ir skystųjų bioproduktų tvarumo sistema
1. Biodegalai ir skystieji bioproduktai turi atitikti šio įstatymo 38 straipsnyje nustatytus tvarumo ir išmetamųjų šiltnamio efektą sukeliančių dujų kiekio sumažėjimo kriterijus, nepaisant to, kurioje pasaulio šalyje užauginta (gauta) žaliava jiems gaminti:
1) apskaičiuojant šio įstatymo 1 straipsnio 4 dalyje nustatytą energijos gamybos iš atsinaujinančių išteklių energijos dalį, palyginti su šalies bendruoju galutiniu energijos suvartojimu;
2) vertinant energijos gamintojų atitiktį įpareigojimams naudoti atsinaujinančių išteklių energiją;
3) teikiant finansinę paramą už biodegalų ir skystųjų bioproduktų naudojimą;
4) įmaišant juos į mineralinius degalus, kaip nurodyta Alternatyviųjų degalų įstatyme.
2. Apskaičiuojant šio įstatymo 1 straipsnio 4 dalyje nustatytą energijos gamybos iš atsinaujinančių išteklių energijos dalį, palyginti su šalies bendruoju galutiniu energ […]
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
12. Viešosios įstaigos Lietuvos energetikos agentūros prašymu sertifikavimo įmonės privalo pateikti nepriklausomo audito ataskaitą ir informaciją, kuria remiantis ūkinę v […]
13. Apskaičiuojant šio straipsnio 1 dalies 1 punkte nurodytą rodiklį, vertinant energijos gamintojų atitiktį įpareigojimams naudoti atsinaujinančių išteklių energiją ir t […]
14. Šio įstatymo 38 straipsnio 2, 4, 5, 7, 8, 9, 10, 11 ir 12 dalyse nustatyti tvarumo ir išmetamųjų šiltnamio efektą sukeliančių dujų kiekio sumažėjimo kriterijai taikom […]
15. Biodegalai ir skystieji bioproduktai, pagaminti iš atliekų ir liekanų, susidariusių ne miško žemėje, bet žemės ūkio paskirties žemėje, įvertinami apskaičiuojant šio į […]

Cited law (where the old text stands now), 39^1 straipsnis today:
39^1 straipsnis. Tvarus biomasės kuro naudojimas elektros energijos, šilumos ir (ar) vėsumos energijos gamyboje
1. Energijos išteklių rinkos dalyviai privalo naudoti tik šio įstatymo 39^3 straipsnyje nustatytus tvarumo ir išmetamųjų šiltnamio efektą sukeliančių dujų kiekio sumažėjimo kriterijus atitinkantį biomasės kurą šiais atvejais:
1) elektros energijos, šilumos ir (ar) vėsumos energijos gamybos įrenginiuose, kurių bendroji vardinė šiluminė galia yra 7,5 MW ar daugiau, kai naudojamas kietasis biomasės kuras;
2) elektros energijos, šilumos ir (ar) vėsumos energijos gamybos įrenginiuose, kurių bendroji vardinė šiluminė galia yra 2 MW ar daugiau, kai naudojamas iš biomasės pagamintas dujinis kuras;
3) įrenginiuose, gaminančiuose dujinį biomasės kurą, kuriuose vidutinis biometano srautas yra:
a) didesnis kaip 200 kubinių metrų metano per valandą, matuojant standartinėmis temperatūros ir slėgio sąlygomis, tai yra esant 0 ℃ temperatūrai ir 1 baro atmosferos slėgiui;
b) jeigu biodujas sudaro metano ir kitų nedegių dujų mišinys, metano srautui taikoma šio punkto a papunktyje nustatyta ribinė vertė, proporcingai perskaičiuota metano tūrio daliai mišinyje.
2. Šio straipsnio 1 dalyje nurodytų asmenų naudojant šio įstatymo 39^3 straipsnyje nustatytus kriterijus atitinkantį biomasės kurą pagaminta elektros energija, šilumos ir (ar) vėsumos energija įskaitoma šiais atvejais:
1) apskaičiuojant šio įstatymo 1 straipsnio 4 dalyje nustatytą energijos gamybos iš atsinaujinančių išteklių energijos dalį, palyginti su šalies bendruoju galutiniu energijos suvartojimu;
2) vertinant energijos išteklių rinkos dalyvių atitiktį įpareigojimams naudoti atsinaujinančių išteklių energiją;
3) teikiant finansinę paramą už biomasės kuro naudojimą.
3. Iš biomasės kuro pagaminta elektros energija įskaitoma šio straipsnio 2 dalyje nustatytais atvejais, jeigu ji pagaminta laikantis bent vieno iš šių kriterijų:
1) įrenginiuose, kurių bendroji vardinė šiluminė galia yra mažesnė kaip 50 MW;
2) įrenginiuose, kurių bendroji vardinė šiluminė galia yra nuo 50 MW iki 100 MW, taikant didelio naudingumo kogeneracijos būdą, arba įrenginiuose, kuriuose gaminama tik elektros energija, laikantis su geriausiais prieinamais gamybos būdais siejamo energijos vartojimo efektyvumo lygio, kaip apibrėžta 2017 m. liepos 31 d. Komisijos įgyvendinimo sprendime (ES) 2017/1442, kuriame pagal Europos Parlamento ir Tarybos direktyvą 2010/75/ES dėl pramoninių išmetamų teršalų pateikiamos geriausių prieinamų gamybos būdų (GPGB) išvados dėl didelių kurą deginančių įrenginių;
3) įrenginiuose, kurių bendroji vardinė šiluminė galia viršija 100 MW, taikant didelio naudingumo kogeneracijos būdą, arba įrenginiuose, kuriuose gaminama tik elektros energija, pasiekiant ne mažiau kaip 36 procentų grynąjį elektros energijos įrenginių efektyvumą;
4) taikant biomasės CO2 surinkimo ir saugojimo technologiją.
4. Šio straipsnio 3 dalyje nurodyti kriterijai, kurių laikantis iš biomasės kuro pagaminta elektros energija gali būti vertinama šio straipsnio 2 dalyje nustatytais atvejais, taikomi įrenginiams:
1) kuriuose elektros energijai gaminti kaip pagrindinis kuras nenaudojamas iškastinis kuras ir juose nėra ekonomiškai efektyvios galimybės taikyti didelio naudingumo kogeneracijos būdo;
2) kurie pradėti eksploatuoti arba pritaikyti naudoti biomasės kurą po 2021 m. gruodžio 25 d.
5. Šio straipsnio 3 dalyje nurodyti kriterijai, kurių laikantis iš biomasės kuro pagaminta elektros energija gali būti vertinama šio straipsnio 2 dalyje nustatytais atvejais, netaikomi įrenginiams, apie kuriuos privaloma pranešti Europos Komisijai, vadovaujantis tinkamai pagrįsta elektros energijos tiekimo saugumo rizika.

OLDER EDITION (2025-06-01) of the citing provision (37 str. 13 d.):
13. Apskaičiuojant šio straipsnio 1 dalies 1 punkte nurodytą rodiklį, vertinant energijos gamintojų atitiktį įpareigojimams naudoti atsinaujinančių išteklių energiją ir teikiant finansinę paramą už biodegalų ir skystųjų bioproduktų naudojimą, įskaitomi biodegalai ir skystieji bioproduktai, pagaminti naudojant atliekas ir liekanas, išskyrus žemės ūkio, akvakultūros, žuvininkystės ir miškininkystės liekanas, atitinkantys tik šio įstatymo 38 straipsnio 2 dalyje nustatytus išmetamųjų šiltnamio efektą sukeliančių dujų kiekio sumažėjimo kriterijus. Atliekos ir liekanos, perdirbamos į produktą, iš kurio gaminami biodegalai ir skystieji bioproduktai, taip pat privalo atitikti šio įstatymo 38 straipsnio 2 dalyje nustatytus išmetamųjų šiltnamio efektą sukeliančių dujų kiekio mažėjimo kriterijus.

### 854e738afe43
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „1 dalies 1 punkte“ veda į  atsinaujinančių išteklių energetikos įstatymas 37 str. 1 d. 1 p., bet tekstas, kuris ten buvo 2025-06-01 redakcijoje, dabar yra 39^1 str. 2 d. 1 p.
Reference: „1 dalies 1 punkte“ at 37 str. 13 d.
