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

## Lietuvos Respublikos valstybės kontrolės įstatymas
Citing article, whole:
20 straipsnis. Valstybės kontrolieriaus skyrimo ir atleidimo tvarka
>>> 1. Valstybės kontrolierių 5 metų kadencijai Respublikos Prezidento teikimu skiria ir šio straipsnio 6 dalyje nustatytais pagrindais iš pareigų atleidžia Seimas.
2. Tas pats asmuo valstybės kontrolieriumi gali būti skiriamas ne daugiau kaip dviem kadencijoms iš eilės.
>>> 3. Valstybės kontrolieriumi gali būti skiriamas nepriekaištingos reputacijos Lietuvos Respublikos pilietis, turintis aukštąjį universitetinį ar jam prilygintą išsilavinimą, mokantis valstybinę lietuvių kalbą, turintis ne mažesnę kaip 5 metų vadovaujamojo darbo patirtį ir ne mažesnį kaip 10 metų audito, teisinio, ekonominio, viešojo administravimo, vadybos ir (ar) finansinio ar šių sričių pedagoginio darbo stažą.
>>> 4. Valstybės kontrolierius pradeda eiti pareigas tik po to, kai Seimo posėdyje prisiekia Lietuvos Respublikai.
>>> 5. Valstybės kontrolieriaus įgaliojimai nutrūksta, kai:
1) pasibaigia kadencija;
2) valstybės kontrolierius miršta;
3) valstybės kontrolierius Seimo ar Seimo pritarimu paskiriamas į kitas pareigas.
>>> 6. Valstybės kontrolierius iš pareigų Seimo atleidžiamas, kai:
1) atsistatydina, išskyrus šio straipsnio 7 dalyje numatytą išimtį;
2) dėl sveikatos būklės nebegali eiti pareigų;
3) įsiteisėja apkaltinamasis teismo nuosprendis;
4) Lietuvos Respublikos pilietybės įstatymo nustatyta tvarka praranda Lietuvos Respublikos pilietybę;
5) sulaužo priesaiką.
>>> 7. Valstybės kontrolierius atsistatydinimo pareiškimą įteikia Respublikos Prezidentui. Sprendimas dėl valstybės kontrolieriaus atsistatydinimo pareiškimo priimamas per 30 kalendorinių dienų nuo atsistatydinimo pareiškimo įteikimo dienos. Per šį laiką nepriėmus sprendimo patenkinti valstybės kontrolieriaus atsistatydinimo pareiškimą arba per šį laiką priėmus sprendimą nepriimti valstybės kontrolieriaus atsistatydinimo pareiškimo, valstybės kontrolierius toliau eina pareigas, jeigu per 15 kalendorinių dienų nuo nepriimto sprendimo termino pabaigos arba nuo priimto sprendimo nepriimti atsistatydinimo valstybės kontrolierius neįteikia pakartotinio atsistatydinimo pareiškimo. Įteikus pakartotinį atsistatydinimo pareiškimą, valstybės kontrolieriaus įgaliojimai laikomi pasibaigusiais nuo dienos, einančios po pakartotinio atsistatydinimo pareiškimo įteikimo dienos.
>>> 8. Valstybės kontrolierius iš pareigų atleidžiamas dėl sveikatos būklės Respublikos Prezidento teikimu ir tik pagal Lietuvos Respublikos sveikatos apsaugos ministro sudarytos gydytojų komisijos išvadą, kad dėl sveikatos būklės valstybės kontrolierius negali eiti pareigų.
9. Pasibaigus valstybės kontrolieriaus kadencijai arba jam atsistatydinus, jeigu valstybės kontrolieriaus pareigas jis ėjo ne daugiau kaip 4 metus, valstybės kontrolieriui išmokama dviejų mėnesių jo vidutinio darbo užmokesčio dydžio išeitinė išmoka, o jeigu valstybės kontrolieriaus pareigas jis ėjo ne mažiau kaip 4 metus, – keturių mėnesių jo vidutinio darbo užmokesčio dydžio išeitinė išmoka.
10. Iš pareigų atleistam šio straipsnio 6 dalies 2 punkte nustatytu pagrindu valstybės kontrolieriui išmokama keturių mėnesių jo vidutinio darbo užmokesčio dydžio išeitinė išmoka. Ši išmoka išmokama ne vėliau kaip per vieną mėnesį nuo valstybės kontrolieriaus atleidimo dienos.
11. Šio straipsnio 9 dalyje nustatyta išeitinė išmoka pradedama mokėti praėjus mėnesiui nuo valstybės kontrolieriaus kadencijos pabaigos arba jo atsistatydinimo dienos ir mokama kas mėnesį lygiomis dalimis. Šios išmokos mokėjimas nutraukiamas, jeigu asmuo pradeda eiti valstybės politiko, valstybės pareigūno arba valstybės tarnautojo pareigas arba priimamas į darbą valstybės ar savivaldybės įstaigoje, išlaikomoje iš valstybės ar savivaldybės biudžeto, Valstybinio socialinio draudimo fondo biudžeto ar iš kitų valstybės įsteigtų fondų lėšų, valstybės ar savivaldybės įmonėje, viešojoje įstaigoje, kurių savininkė yra valstybė arba savivaldybė, ar Lietuvos banke. Jeigu asmuo šioje dalyje nurodytas pareigas pradeda eiti ne pirmą mėnesio dieną, išeitinė išmoka mokama tik už to mėnesio dienas iki priėmimo į valstybės politiko, valstybės pareigūno arba valstybės tarnautojo pareigas ar priėmimo į darbą valstybės ar savivaldybės įstaigoje, išlaikomoje iš valstybės ar savivaldybės biudžeto, Valstybinio socialinio draudimo fondo biudžeto ar iš kitų valstybės įsteigtų fondų lėšų, valstybės ar savivaldybės įmonėje, viešojoje įstaigoje, kurių savininkė yra valstybė arba savivaldybė, ar Lietuvos banke dienos. Asmeniui mirus, iki jo mirties neišmokėta išeitinės išmokos dalis, priklausanti asmeniui už tą mėnesį, kurį jis mirė, išmokama įpėdiniui, pateikusiam paveldėjimo dokumentus.

### 21fb7e6558b1
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos valstybės kontrolierius“, kuri paskutinį teisės aktą registre priėmė 2013-09-09
Register: „Lietuvos Respublikos valstybės kontrolierius“ adopted 10 acts, the first 2002-02-21, the last 2013-09-09.
Adopted / register number of the citing law: Lietuvos Respublikos valstybės kontrolės įstatymas

### 07d7af8c47d3
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos valstybės kontrolierius“, kuri paskutinį teisės aktą registre priėmė 2013-09-09
Register: „Lietuvos Respublikos valstybės kontrolierius“ adopted 10 acts, the first 2002-02-21, the last 2013-09-09.
Adopted / register number of the citing law: Lietuvos Respublikos valstybės kontrolės įstatymas

### 4b0a2ecf1513
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos valstybės kontrolierius“, kuri paskutinį teisės aktą registre priėmė 2013-09-09
Register: „Lietuvos Respublikos valstybės kontrolierius“ adopted 10 acts, the first 2002-02-21, the last 2013-09-09.
Adopted / register number of the citing law: Lietuvos Respublikos valstybės kontrolės įstatymas

### cb5763202eff
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos valstybės kontrolierius“, kuri paskutinį teisės aktą registre priėmė 2013-09-09
Register: „Lietuvos Respublikos valstybės kontrolierius“ adopted 10 acts, the first 2002-02-21, the last 2013-09-09.
Adopted / register number of the citing law: Lietuvos Respublikos valstybės kontrolės įstatymas

### 9e5e2fefd4bd
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos valstybės kontrolierius“, kuri paskutinį teisės aktą registre priėmė 2013-09-09
Register: „Lietuvos Respublikos valstybės kontrolierius“ adopted 10 acts, the first 2002-02-21, the last 2013-09-09.
Adopted / register number of the citing law: Lietuvos Respublikos valstybės kontrolės įstatymas

### ff3d0bd7c327
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos valstybės kontrolierius“, kuri paskutinį teisės aktą registre priėmė 2013-09-09
Register: „Lietuvos Respublikos valstybės kontrolierius“ adopted 10 acts, the first 2002-02-21, the last 2013-09-09.
Adopted / register number of the citing law: Lietuvos Respublikos valstybės kontrolės įstatymas

### 6e4e36a85614
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos valstybės kontrolierius“, kuri paskutinį teisės aktą registre priėmė 2013-09-09
Register: „Lietuvos Respublikos valstybės kontrolierius“ adopted 10 acts, the first 2002-02-21, the last 2013-09-09.
Adopted / register number of the citing law: Lietuvos Respublikos valstybės kontrolės įstatymas

---

## Lietuvos Respublikos valstybės kontrolės įstatymas
Citing article, whole:
9 straipsnis. Valstybės kontrolieriaus kompetencija
>>> 1. Valstybės kontrolierius:
1) vadovauja institucijai;
2) atstovauja pats ar įgalioja kitą asmenį atstovauti Valstybės kontrolei valstybės ir savivaldybių institucijose ir įstaigose, teisme ir tarptautinėse organizacijose;
3) tvirtina institucijos tarybos narių personalinę sudėtį ir darbo reglamentą;
4) nustato Valstybės kontrolės struktūrą, valstybės kontrolieriaus pavaduotojų kompetenciją, nenumatytą šio įstatymo 10 straipsnyje, darbuotojų pareigybių skaičių, pareigybių sąrašą, struktūrinių padalinių nuostatus;
5) teisės aktų nustatyta tvarka priima į pareigas ir atleidžia iš pareigų Valstybės kontrolės darbuotojus, išskyrus valstybės kontrolieriaus pavaduotojus;
6) teikia Respublikos Prezidentui valstybės kontrolieriaus pavaduotojų kandidatūras ir šio įstatymo nustatytais atvejais siūlymus atleisti valstybės kontrolieriaus pavaduotojus iš pareigų;
7) teikia Seimui Valstybės kontrolės metinių ataskaitų rinkinį su auditoriaus išvada;
8) teikia Seimui šio įstatymo 8 straipsnio 2 dalyje nurodytas valstybinio audito ataskaitas ir išvadas;
9) turi teisę dalyvauti Seimo posėdžiuose ir pareikšti savo nuomonę, kai svarstomi su Valstybės kontrolės veikla susiję klausimai;
10) turi teisę teikti siūlymus Seimui, Respublikos Prezidentui arba Vyriausybei dėl teisės aktų tobulinimo, kiek tai susiję su Valstybės kontrolės veiklos reglamentavimu ar (ir) veiklos rezultatais;
11) turi teisę pats dalyvauti ar įgalioti kitą asmenį dalyvauti Vyriausybės posėdžiuose;
12) turi teisę pareikšti atskirąją nuomonę dėl Vyriausybės nutarimų, kiek tai susiję su institucijos veiklos rezultatais. Apie šią nuomonę jis per 3 darbo dienas po Vyriausybės posėdžio raštu praneša Seimui ir Vyriausybei;
13) nustato asmenų prašymų ir skundų nagrinėjimo Valstybės kontrolėje tvarką;
14) turi teisę spręsti su juo pačiu susijusius einamuosius vidaus administravimo klausimus.
2. Kai valstybės kontrolieriaus nėra, įskaitant šio įstatymo 20 straipsnio 5 ir 6 dalyse nustatytus atvejus, valstybės kontrolieriaus pavedimu jį pavaduoja vienas iš valstybės kontrolieriaus pavaduotojų, tačiau jis neturi šio straipsnio 1 dalies 6 punkte nustatytų įgaliojimų. Kai nėra valstybės kontrolieriaus pavedimo, jį pavaduoja vyriausias pagal amžių valstybės kontrolieriaus pavaduotojas.

### 544b44743afb
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos valstybės kontrolierius“, kuri paskutinį teisės aktą registre priėmė 2013-09-09
Register: „Lietuvos Respublikos valstybės kontrolierius“ adopted 10 acts, the first 2002-02-21, the last 2013-09-09.
Adopted / register number of the citing law: Lietuvos Respublikos valstybės kontrolės įstatymas

---

## Lietuvos Respublikos visuomenės informavimo įstatymas
Citing article, long: the part in question whole, the rest shortened:
50 straipsnis. Inspektoriaus kompetencija
1. Inspektorius atlieka šias funkcijas:
1) nagrinėja suinteresuotų asmenų skundus (pareiškimus) dėl visuomenės informavimo priemonėse pažeistos jų garbės ir orumo;
2) nagrinėja suinteresuotų asmenų skundus (pareiškimus) dėl jų teisės į privataus gyvenimo apsaugą pažeidimo visuomenės informavimo priemonėse;
3) nagrinėja duomenų subjektų pagal Reglamento (ES) 2016/679 77 straipsnio 1 dalį pateiktus skundus Asmens duomenų teisinės apsaugos įstatymo nustatyta tvarka. Nagrinėjan […]
4) pagal savo kompetenciją prižiūri, kaip įgyvendinamos Nepilnamečių apsaugos nuo neigiamo viešosios informacijos poveikio įstatymo nuostatos;
5) vertina, kaip informuojant visuomenę laikomasi šiame ir kituose visuomenės informavimą reglamentuojančiuose įstatymuose bei teisės aktuose nustatytų visuomenės informa […]
6) teikia Seimui ir kitoms valstybės institucijoms siūlymus dėl šio ir kitų visuomenės informavimą reglamentuojančių įstatymų bei teisės aktų tobulinimo ir įgyvendinimo;
7) vadovaudamasis ekspertų grupių (ekspertų) išvadomis, priskiria visuomenės informavimo priemones ir (ar) jų turinį erotinio, pornografinio ir (ar) smurtinio pobūdžio in […]
8) vadovaudamasis ekspertų grupių (ekspertų) išvadomis, nustato, ar visuomenės informavimo priemonėse paskelbta viešoji informacija skatina nesantaiką dėl amžiaus, lyties […]
9) bendradarbiauja su Europos Sąjungos ir kitų šalių analogiškomis institucijomis, pagal savo kompetenciją atstovauja Lietuvos Respublikai tarptautinėse organizacijose;
10) kas dveji metai rengia ir skelbia analitinę apžvalgą – visuomenės informavimo demokratinės kultūros plėtros gaires;
11) atlieka viešosios informacijos stebėseną visuomenės informavimo priemonėse, išskyrus radijo ir televizijos programų stebėseną;
12) įgyvendina 1981 m. sausio 28 d. Strasbūre sudarytos Konvencijos dėl asmenų apsaugos ryšium su asmens duomenų automatizuotu tvarkymu (ETS Nr. 108) ir jos protokolų nuo […]
2. Atlikdamas šio straipsnio 1 dalyje nurodytas funkcijas, inspektorius turi teisę:
1) savo iniciatyva pradėti tyrimą arba perduoti surinktą tyrimo medžiagą ištirti kitoms kompetentingoms valstybės institucijoms;
2) šio įstatymo nustatyta tvarka nemokamai gauti iš viešosios informacijos rengėjų, skleidėjų informaciją, įskaitant jų valdomose visuomenės informavimo priemonėse paskel […]
3) nemokamai gauti iš valstybės ir savivaldybių institucijų bei įstaigų informaciją, dokumentus ir kitą medžiagą, būtiną savo funkcijoms atlikti;
4) įstatymų nustatyta tvarka, tačiau tik tokia apimtimi, kiek reikia jo funkcijoms atlikti, susipažinti su valstybės, tarnybos, komercinę ar banko paslaptį sudarančiais d […]
5) nepažeisdamas asmenų teisių ir teisėtų interesų, filmuoti, fotografuoti, daryti garso ir vaizdo įrašus, naudoti kitas technines priemones tyrimų metu įstatymų nustatyt […]
6) dalyvauti Seimo, Vyriausybės, kitų valstybės įstaigų organizuojamuose posėdžiuose, pasitarimuose, jų sudarytų komisijų ir darbo grupių veikloje, taip pat viešosios inf […]
7) sudaryti darbo grupes, komisijas teisės aktams ir pasiūlymams rengti, renginiams organizuoti ir kitiems aktualiems klausimams nagrinėti;
8) šiame ir kituose įstatymuose nustatytoms funkcijoms atlikti pasitelkti ekspertų grupes (ekspertus), nustatyti jų darbo reglamentus ir apmokėjimo tvarką.
3. Atlikdamas šio straipsnio 1 dalyje nurodytas funkcijas, inspektorius gali priimti sprendimą:
1) įspėti viešosios informacijos rengėjus ir skleidėjus, už visuomenės informavimo priemonių turinį atsakingus (fizinius) asmenis apie pastebėtus šio Įstatymo ir kitų vis […]
2) reikalauti, kad viešosios informacijos rengėjas ar skleidėjas nustatyta tvarka paneigtų paskelbtą tikrovės neatitinkančią informaciją, žeminančią asmens garbę ir orumą […]
3) kreiptis į kompetentingas valstybės institucijas ir Asociaciją dėl pastebėtų šio įstatymo ir kitų visuomenės informavimą reglamentuojančių teisės aktų pažeidimų;
4) Administracinių nusižengimų kodekso nustatytais atvejais pradėti administracinio nusižengimo teiseną;
5) Administracinių nusižengimų kodekso nustatytais atvejais nagrinėti administracinių nusižengimų bylas ir skirti administracines nuobaudas;
6) skundą (pareiškimą) pripažinti nepagrįstu;
7) tyrimą, pradėtą savo iniciatyva, baigti, jeigu pažeidimai ar aplinkybės, dėl kurių buvo pradėtas tyrimas, nepasitvirtina;
8) atsisakyti nagrinėti skundą (pareiškimą);
9) skundo (pareiškimo) nagrinėjimą nutraukti;
10) Lietuvos Respublikos elektroninių ryšių įstatymo 98 straipsnyje nustatyta tvarka duoti privalomus nurodymus pašalinti informaciją, nurodytą šio įstatymo 19 straipsnio […]
4. Inspektoriui teikiamame skunde (pareiškime) turi būti nurodyta:
1) skundą (pareiškimą) pateikusio asmens (pareiškėjo) vardas, pavardė ir adresas;
2) konkreti visuomenės informavimo priemonė ir publikacija ar laida, kuriose buvo paskleista informacija, žeminanti skundą (pareiškimą) pateikusio asmens (pareiškėjo) gar […]
3) kokia paskleista informacija neatitinka tikrovės, kaip yra pažeista teisė į privatumą, kaip pakenkta nepilnamečių interesams;
4) prašymo inspektoriui turinys;
5) skundo (pareiškimo) surašymo data ir skundą (pareiškimą) pateikusio asmens (pareiškėjo) parašas.
5. Skundas (pareiškimas), kuriame nėra bent vieno iš reikalavimų, numatytų šio straipsnio 4 dalyje, nenagrinėjamas, jei inspektorius nenusprendžia kitaip. Tuo atveju, kai […]
6. Šio straipsnio 1 dalies 1 ir 2 punktuose nustatytais atvejais inspektorius nagrinėja tik tų asmenų, kurių teisės visuomenės informavimo priemonėse yra pažeistos, arba  […]
7. Šio straipsnio 1 dalies 4 punkte nustatytu atveju inspektorius nagrinėja ne tik tų asmenų, kurių teisės buvo pažeistos visuomenės informavimo priemonėse, arba jų atsto […]
8. Skundais (pareiškimais) nelaikomi suinteresuotų asmenų (pareiškėjų) rašytiniai ar žodiniai kreipimaisi, prašymai ir pranešimai, kuriuose ne skundžiami viešosios inform […]
9. Inspektorius atsisako nagrinėti skundą (pareiškimą) ir jį grąžina skundą (pareiškimą) pateikusiam asmeniui (pareiškėjui), jeigu:
1) skunde (pareiškime) nurodytų aplinkybių tyrimas nepriklauso inspektoriaus kompetencijai. Šiuo atveju skundas (pareiškimas) ne vėliau kaip per 5 darbo dienas perduodama […]
2) pradėjus nagrinėti skundą (pareiškimą) paaiškėja, kad skundą (pareiškimą) tuo pačiu klausimu nagrinėja ir teismas. Šiuo atveju skundo (pareiškimo) nagrinėjimas sustabd […]
3) teismas ar inspektorius jau yra priėmęs sprendimą tuo pačiu klausimu ir asmuo (pareiškėjas) nepateikia naujų faktinių duomenų, leidžiančių ginčyti sprendimą. Šiuo atve […]
4) neįmanoma pradėti skundo (pareiškimo) tyrimo dėl duomenų trūkumo, o skundą (pareiškimą) pateikęs asmuo (pareiškėjas) prašomas nepateikia būtinų skundo (pareiškimo) tyr […]
5) dėl skunde (pareiškime) keliamo klausimo (skundo (pareiškimo) dalyko) yra priimtas procesinis sprendimas iškelti baudžiamąją bylą;
6) asmuo (pareiškėjas) atsisako skundo (pareiškimo) ir apie tai praneša inspektoriui raštu;
7) nuo skunde (pareiškime) nurodytos informacijos paskelbimo ar kitų aplinkybių atsiradimo iki skundo (pareiškimo) pateikimo dienos praėjo daugiau kaip 2 metai, kiek tai  […]
10. Šio straipsnio 9 dalies 6 punkte nustatytu atveju asmeniui (pareiškėjui) atsisakius dalies skundo (pareiškimo) reikalavimų, nagrinėjama tik ta skundo (pareiškimo) dal […]
11. Tuo atveju, kai priimamas sprendimas atsisakyti nagrinėti skundą (pareiškimą), skundą (pareiškimą) pateikusiam asmeniui (pareiškėjui) turi būti nurodyti atsisakymo jį […]
12. Skundo (pareiškimo) tyrimas nutraukiamas, jei tyrimo metu paaiškėja šio straipsnio 9 dalyje nurodytos aplinkybės.
13. Inspektorius gautą skundą (pareiškimą) išnagrinėja per tris mėnesius nuo skundo (pareiškimo) gavimo dienos.
14. Sprendimas dėl poveikio priemonių, nustatytų šio straipsnio 3 dalies 1–5 punktuose, taikymo gali būti priimtas, jeigu praėjo ne daugiau kaip 2 metai, nuo informacijos […]
15. Jei skundas (pareiškimas) yra pagrįstas, inspektorius gali priimti vieną iš šio straipsnio 3 dalyje numatytų sprendimų. Su juo inspektorius supažindina skundą (pareiš […]
16. Tais atvejais, kai skundas (pareiškimas) pripažįstamas nepagrįstu, inspektorius privalo raštu motyvuotai atsakyti skundą (pareiškimą) pateikusiam asmeniui (pareiškėju […]
>>> 17. Inspektoriaus sprendimai, išskyrus šio straipsnio 18 dalyje nustatytus atvejus, skelbiami Žurnalistų etikos inspektoriaus tarnybos interneto svetainėje. Šiais atvejais rezoliucinė inspektoriaus sprendimo dalis turi būti nedelsiant paskelbta toje visuomenės informavimo priemonėje, kurioje inspektorius nustatė pažeidimą.
18. Tais atvejais, kai viešai paskelbus inspektoriaus sprendimą gali būti pažeistos asmens teisės ir (ar) teisėti interesai arba kai sprendimo paskelbti neprašo skundą (p […]
19. Inspektoriaus sprendimai gali būti skundžiami teismui per 30 dienų nuo jų paskelbimo arba, jeigu sprendimas neskelbiamas viešai, nuo pranešimo apie jo priėmimą gavimo […]
20. Inspektoriaus teisėtų reikalavimų, priimtų sprendimų nevykdymas ar kitoks trukdymas inspektoriui įgyvendinti šio Įstatymo jam suteiktas teises ar įgaliojimus užtrauki […]
VI SKYRIUS
ATSAKOMYBĖ UŽ VISUOMENĖS INFORMAVIMĄ REGLAMENTUOJANČIŲ
TEISĖS AKTŲ PAŽEIDIMUS IR JOS ĮGYVENDINIMO TVARKA

### 15fb305e3306
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Žurnalistų etikos inspektorius“, kuri paskutinį teisės aktą registre priėmė 2013-12-18
Register: „Žurnalistų etikos inspektorius“ adopted 169 acts, the first 2001-03-07, the last 2013-12-18.
Adopted / register number of the citing law: Lietuvos Respublikos visuomenės informavimo įstatymas

---

## Lietuvos Respublikos įstatymas dėl amnestijos akto
Citing article, whole:
9 straipsnis. Amnestijos taikymas
>>> 1. Asmenims, kuriems šio įstatymo įsigaliojimo dieną dar nėra įsiteisėjęs apkaltinamasis nuosprendis, amnestija taikoma, jei nusikaltimas yra padarytas iki 2018 m. spalio 1 d. Asmenims, padariusiems trunkamuosius ar tęstinius nusikaltimus, amnestija taikoma tik tuo atveju, jei šie nusikaltimai buvo baigti iki 2018 m. spalio 1 d.
2. Nuteistiesiems, atliekantiems laisvės atėmimo bausmę, nustatoma šio įstatymo įsigaliojimo dieną neatlikta bausmės dalis, kuri sumažinama taikant amnestiją.
3. Šį įstatymą taiko:
1) amnestijos komisijos – asmenims, pagal įsiteisėjusį teismo nuosprendį atliekantiems laisvės atėmimo ar arešto bausmę;
2) teismai – šio straipsnio 1 dalyje nurodytais atvejais, taip pat kai byla nagrinėjama kasacine tvarka.

### x9aedc2846e7
Tool says: a time limit has passed.
Details: terminas 2018-10-01 ankstesnis už priėmimo datą 2018-11-15 | limit: 2018-10-01, adopted: 2018-11-15
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos akto

### xc4fff04e6ed
Tool says: a time limit has passed.
Details: terminas 2018-10-01 ankstesnis už priėmimo datą 2018-11-15 | limit: 2018-10-01, adopted: 2018-11-15
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos akto

---

## Lietuvos Respublikos viešųjų pirkimų įstatymas
Citing article, whole:
30 straipsnis. Išankstinis informacinis skelbimas
1. Perkančioji organizacija, norėdama iš anksto pranešti apie planuojamus pirkimus, gali paskelbti išankstinį informacinį skelbimą.
2. Laikotarpis, kuriam skelbiamas išankstinis informacinis skelbimas, negali būti ilgesnis kaip 12 mėnesių nuo jo išsiuntimo paskelbti dienos.
3. Perkančioji organizacija, atlikdama šio įstatymo 2 priede nurodytų socialinių ir kitų specialių paslaugų pirkimus ar supaprastintus pirkimus, o ne centrinės valdžios perkančioji organizacija – visais atvejais gali išankstiniu informaciniu skelbimu pakviesti tiekėjus dalyvauti ribotame konkurse ar skelbiamose derybose, jeigu toks skelbimas atitinka šiuos reikalavimus:
1) jame nurodytos prekės, paslaugos ar darbai, dėl kurių numatyta sudaryti pirkimo sutartį;
2) jame nurodyta, kad bus vykdomas ribotas konkursas ar skelbiamos derybos papildomai neskelbiant skelbimo apie pirkimą, o suinteresuoti tiekėjai bus kviečiami išreikšti susidomėjimą pirkimu;
3) jame pateikta visa informacija pagal šio įstatymo 34 straipsnio 2 dalyje nustatytus reikalavimus;
4) jis išsiųstas paskelbti likus ne mažiau kaip 35 dienoms (supaprastintų pirkimų atveju – likus ne mažiau kaip 15 dienų) ir ne daugiau kaip 12 mėnesių iki kvietimo patvirtinti susidomėjimą išsiuntimo dienos.
>>> 4. Paskelbusi išankstinį informacinį skelbimą apie atvirą konkursą, ribotą konkursą, skelbiamas derybas, perkančioji organizacija gali sutrumpinti pasiūlymų pateikimo terminus, kaip nustatyta šio įstatymo [[60 straipsnio 2 dalyje]], 62 straipsnio 4 dalyje, jeigu šis skelbimas paskelbtas ne mažiau kaip prieš 35 dienas (supaprastintų pirkimų atveju – likus ne mažiau kaip 15 dienų) ir ne daugiau kaip prieš 12 mėnesių iki skelbimo apie pirkimą išsiuntimo iš Viešųjų pirkimų tarnybos dienos ir jame pateikta informacija apie pirkimą, kuri buvo žinoma paskelbimo metu, pagal šio įstatymo 34 straipsnio 2 dalyje nustatytus reikalavimus. Šios dalies nuostatos taikomos tik tais atvejais, kai išankstiniu informaciniu skelbimu nebuvo kviečiama dalyvauti pirkime, kaip nustatyta šio straipsnio 3 dalyje.

### 14424571db70
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 30 str. 4 d. siunčia į 60 str. 2 d., o 60 str. 2 d. ( viešųjų pirkimų įstatymas) siunčia atgal į 30 str. 4 d.
Reference: „60 straipsnio 2 dalyje“ at 30 str. 4 d.
The other provision (60 str. 2 d.): Jeigu perkančioji organizacija paskelbė išankstinį informacinį skelbimą, kaip nustatyta šio įstatymo 30 straipsnio 4 dalyje, šio straipsnio 1 dalies 1 punkte nurodytas terminas gali būti sutrumpintas iki 15 dienų, šio straipsnio 1 dalies 2 punkte nurodytas terminas – iki 7 dienų.
Adopted / register number of the citing law: Lietuvos Respublikos viešųjų pirkimų įstatymas

---

## Lietuvos Respublikos prokuratūros įstatymas
Citing article, whole:
17 straipsnis. Ikiteisminio tyrimo veiksmų koordinavimas
>>> 1. Generalinis prokuroras (jo pavaduotojai) ir teritorinių prokuratūrų vyriausieji prokurorai (jų pavaduotojai) pagal kompetenciją koordinuoja ikiteisminio tyrimo įstaigų veiksmus tiriant nusikalstamas veikas.
>>> 2. Generalinis prokuroras (jo pavaduotojai) gali duoti ikiteisminio tyrimo įstaigų vadovams privalomus nurodymus dėl ikiteisminio tyrimo įstaigų veiksmų koordinavimo tiriant nusikalstamas veikas.

### c85bfcbb387d
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos generalinis prokuroras“, kuri paskutinį teisės aktą registre priėmė 2013-11-13
Register: „Lietuvos Respublikos generalinis prokuroras“ adopted 82 acts, the first 1999-12-29, the last 2013-11-13.
Adopted / register number of the citing law: Lietuvos Respublikos prokuratūros įstatymas

### f11b5139c5aa
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos generalinis prokuroras“, kuri paskutinį teisės aktą registre priėmė 2013-11-13
Register: „Lietuvos Respublikos generalinis prokuroras“ adopted 82 acts, the first 1999-12-29, the last 2013-11-13.
Adopted / register number of the citing law: Lietuvos Respublikos prokuratūros įstatymas

---

## Lietuvos Respublikos laisvės gynėjo teisinio statuso įstatymas
Citing article, whole:
4 straipsnis. Laisvės gynėjo Lietuvos Respublikos Aukščiausiosios Tarybos Apsaugos skyriaus pareigūno teisinio statuso pripažinimas
1. Laisvės gynėjo Lietuvos Respublikos Aukščiausiosios Tarybos Apsaugos skyriaus pareigūno teisinis statusas pripažįstamas:
1) asmenims, kurie atitinka šio įstatymo 2 straipsnio 1 dalyje apibrėžiamą laisvės gynėjo sąvoką, prisiekę būti ištikimi Lietuvos Respublikai, nuo 1990 m. kovo 11 d. buvo Lietuvos Respublikos Aukščiausiosios Tarybos pirmininko ir pirmininko pavaduotojų asmens sargybiniai;
>>> 2) asmenims, kurie atitinka šio įstatymo 2 straipsnio 1 dalyje apibrėžiamą laisvės gynėjo sąvoką, prisiekę būti ištikimi Lietuvos Respublikai, tarnavo Lietuvos Respublikos Aukščiausiosios Tarybos Apsaugos skyriuje, įsteigtame Lietuvos Respublikos Aukščiausiosios Tarybos Prezidiumo 1990 m. balandžio 11 d. nutarimu Nr. I-132 „Dėl Lietuvos Respublikos vadovybės apsaugos tarnybos, jos struktūros, pagrindinių funkcijų ir nuostatų“, Lietuvos Respublikos Aukščiausiosios Tarybos 1990 m. birželio 5 d. nutarimu Nr. I-267 „Dėl Lietuvos Respublikos Aukščiausiąją Tarybą aptarnaujančių padalinių struktūros papildymo“ ir Lietuvos Respublikos Aukščiausiosios Tarybos Prezidiumo 1990 m. birželio 8 d. nutarimu Nr. I-276 „Dėl Lietuvos Respublikos Aukščiausiosios Tarybos Apsaugos skyriaus“, asmens sargybiniais, taip pat saugojo svarbius valstybinius objektus ir vykdė kitas specialias užduotis.
2. Laisvės gynėjo Lietuvos Respublikos Aukščiausiosios Tarybos Apsaugos skyriaus pareigūno teisinis statusas pripažįstamas asmeniui ir po jo mirties.

### 3d08dcbc7c6a
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos Aukščiausiosios Tarybos Prezidiumas“, kuri paskutinį teisės aktą registre priėmė 1992-11-18
Register: „Lietuvos Respublikos Aukščiausiosios Tarybos Prezidiumas“ adopted 455 acts, the first 1980-09-24, the last 1992-11-18.
Adopted / register number of the citing law: Lietuvos Respublikos laisvės gynėjo teisinio statuso įstatymas

---

## Lietuvos Respublikos gyventojų pajamų mokesčio įstatymas
Citing article, whole:
16 straipsnis. Apmokestinamųjų pajamų apskaičiavimo tvarka
1. Jeigu šiame straipsnyje nenustatyta kitaip, apskaičiuojant apmokestinamąsias pajamas, iš pajamų šio Įstatymo nustatyta tvarka atimama:
1) šio Įstatymo 17 straipsnyje nurodytos neapmokestinamosios pajamos;
2) pajamos, apmokestintos įsigijus verslo liudijimą;
3) leidžiami atskaitymai, susiję su individualios veiklos pajamų gavimu arba uždirbimu, – šio Įstatymo 18 straipsnyje nustatyta tvarka;
4) per mokestinį laikotarpį parduoto ar kitaip perleisto nuosavybėn ne individualios veiklos turto, išskyrus finansinius produktus, įsigytus iš investicinės sąskaitos lėšų, ir individualios veiklos turtui priskirto nekilnojamojo pagal prigimtį daikto įsigijimo kaina ir su to turto ar daikto pardavimu ar kitokiu perleidimu nuosavybėn susijusios išlaidos – šio Įstatymo 19 straipsnyje nustatyta tvarka;
5) neapmokestinamasis pajamų dydis, apskaičiuojant mokestinio laikotarpio vieno mėnesio apmokestinamąsias pajamas, arba metinis neapmokestinamasis pajamų dydis, apskaičiuojant mokestinio laikotarpio apmokestinamąsias pajamas, arba jo dalis (šio Įstatymo 29 straipsnyje nustatytais atvejais) – šio Įstatymo nustatyta tvarka;
>>> 6) nuolatinio Lietuvos gyventojo patirtos išlaidos (apskaičiuojant mokestinio laikotarpio apmokestinamąsias pajamas, kurioms taikomi šio Įstatymo 6 straipsnio 1, 2, 6, 8 ir 9 dalyse nustatyti pajamų mokesčio tarifai) – šio Įstatymo [[21 straipsnyje]] nustatyta tvarka.
2. Apskaičiuojant nenuolatinio Lietuvos gyventojo individualios veiklos per nuolatinę bazę apmokestinamąsias pajamas, iš visų per nuolatinę bazę gautų arba uždirbtų pajamų atimama:
1) neapmokestinamos individualios veiklos, vykdomos per tą nuolatinę bazę, pajamos ir (arba)
2) leidžiami atskaitymai, susiję su tų individualios veiklos, vykdomos per tą nuolatinę bazę, pajamų gavimu arba uždirbimu.
3. Gyventojas turi teisę nuspręsti iš pajamų neatimti šio straipsnio 1 dalies 4 punkte nurodytų išlaidų.
4. Per investicinę sąskaitą gautos apmokestinamosios pajamos apskaičiuojamos šio Įstatymo 12^1 straipsnyje nustatyta tvarka.

### 4d3e46cc079f
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 16 str. 1 d. 6 p. siunčia į 21 str., o 21 str. 3 d. ( gyventojų pajamų mokesčio įstatymas) siunčia atgal į 16 str. 1 d.
Reference: „21 straipsnyje“ at 16 str. 1 d. 6 p.
The other provision (21 str. 3 d.): Bendra atimamų išlaidų, nurodytų šio straipsnio 1 dalyje, suma negali viršyti 25 procentų apmokestinamųjų pajamų, kurioms taikomi šio Įstatymo 6 straipsnio 1, 2, 6, 8 ir 9 dalyse nustatyti pajamų mokesčio tarifai, sumos, apskaičiuotos šio Įstatymo 16 straipsnio 1 dalyje nustatyta tvarka, atėmus šio Įstatymo 16 straipsnio 1 dalies 1–5 punktuose nurodytas sumas.
Adopted / register number of the citing law: Lietuvos Respublikos gyventojų pajamų mokesčio įstatymas

---

## LIETUVOS RESPUBLIKOS PINIGINĖS SOCIALINĖS PARAMOS NEPASITURINTIEMS GYVENTOJAMS ĮSTATYMO NR. IX-1675 2, 4, 7, 8, 10, 14, 15, 16, 17, 18, 19, 23, 25, 26 STRAIPSNI
Citing article, long: the part in question whole, the rest shortened:
10 straipsnis. 17 straipsnio pakeitimas
1. Pakeisti 17 straipsnio 1 dalies 3 punktą ir jį išdėstyti taip:
>>> „3) pensijos, išskyrus socialinio draudimo našlių pensijas, socialinio draudimo senatvės, negalios, netekto darbingumo arba invalidumo pensijų priemokos (toliau – pensijos priemoka) ir (ar) pensijų išmokos (įskaitant pensijų anuitetą, vienkartinę pensijų išmoką, periodines pensijų išmokas), išskyrus Pensijų kaupimo įstatymo 4 straipsnio 8 dalies 5 punkte nustatytais pagrindais išmokėtą pensijų fonde sukauptą pensijų turtą, šalpos išmokos, išskyrus šalpos negalios pensiją, mokamą asmenims, kuriems nustatytas sunkus, vidutinis ar lengvas neįgalumo lygis, ir asmenims, pripažintiems netekusiais 45 procentų ir daugiau dalyvumo (iki 2023 m. gruodžio 31 d. – darbingumo), jeigu pirmą kartą jie tokiais pripažinti iki dienos (įskaitytinai), kurią jiems sukanka 24 metai, kai jie mokosi pagal bendrojo ugdymo programą ir laikotarpiu nuo bendrojo ugdymo programos baigimo dienos iki tų pačių metų rugsėjo 1 dienos;“.
2. Pakeisti 17 straipsnio 1 dalies 8 punktą ir jį išdėstyti taip:
„8) pajamos iš žemės ūkio veiklos (išskyrus pajamas iš žemės ūkio naudmenų, kurių bendras plotas neviršija 3 hektarų) ir pajamų dalis, gauta teikiant žemės ūkio ir miškin […]
3. Pakeisti 17 straipsnio 1 dalies 12 punktą ir jį išdėstyti taip:
>>> „12) socialinio pobūdžio pajamos (išskyrus vienkartines išmokas ir (ar) pašalpas, mokamas iš valstybės, Valstybinio socialinio draudimo fondo ar savivaldybių biudžetų, socialinę paramą, skiriamą kitais šiame įstatyme nenumatytais atvejais ir mokamą iš savivaldybių biudžetų, išmokas, mokamas pagal Užimtumo įstatymą ir (ar) iš Europos prisitaikymo prie globalizacijos padarinių fondo, darbdavio mokamas vienkartines išmokas ir (ar) pašalpas bei kas mėnesį gaunamas socialinio pobūdžio pajamas: vienišo asmens išmoką, mokamą pagal Lietuvos Respublikos vienišo asmens išmokos įstatymą; transporto išlaidų kompensacijas asmenims su negalia; kompensacijas donorams; pagalbos pinigus, mokamus pagal Socialinių paslaugų įstatymą; išmoką vaikui, globos (rūpybos) išmokos tikslinį priedą, vaiko laikinosios priežiūros išmoką, mokamus pagal Lietuvos Respublikos išmokų vaikams įstatymą; būsto nuomos ar išperkamosios būsto nuomos mokesčio dalies kompensaciją, mokamą pagal Lietuvos Respublikos paramos būstui įsigyti ar išsinuomoti įstatymą; individualios pagalbos teikimo išlaidų kompensaciją (iki 2023 m. gruodžio 31 d. – slaugos ar priežiūros (pagalbos) išlaidų tikslinės kompensacijos), lengvojo automobilio ir (ar) jo techninio pritaikymo išlaidų kompensaciją, šuns pagalbininko parengimo išlaidų kompensaciją ir tikslinį priedą, mokamus pagal Lietuvos Respublikos tikslinių kompensacijų įstatymą);“.
4. Pakeisti 17 straipsnio 1 dalies 13 punktą ir jį išdėstyti taip:
„13) išeitinė išmoka, išmokama nutraukus darbo sutartį arba pasibaigus darbo santykiams prilygintiems teisiniams santykiams;“.
5. Pripažinti netekusiu galios 17 straipsnio 1 dalies 14 punktą.
6. Pakeisti 17 straipsnio 1 dalies 16 punktą ir jį išdėstyti taip:
>>> „16) turtinės ar neturtinės žalos atlyginimas (įskaitant vienkartinę ar periodinę netekto dalyvumo kompensaciją (iki 2023 m. gruodžio 31 d. – vienkartinę ar periodinę netekto darbingumo kompensaciją), išskyrus draudimo išmokas, mokamas pagal turto draudimo, civilinės atsakomybės draudimo, taip pat sveikatos draudimo sutartis patirtiems nuostoliams atlyginti;“.
7. Pakeisti 17 straipsnio 1 dalies 20 punktą ir jį išdėstyti taip:
„20) visų rūšių stipendijos (išskyrus stipendijas ir kitą materialinę paramą, teikiamą aukštųjų mokyklų trumposios, pirmosios, antrosios, trečiosios pakopų, vientisųjų ir […]
8. Pakeisti 17 straipsnio 1 dalies 22 punktą ir jį išdėstyti taip:
„22) gautos dovanų, paveldėtos arba kitos faktiškai gaunamos piniginės lėšos (išskyrus piniginių lėšų dalį, gautą per laikotarpį, už kurį pajamos apskaičiuojamos, nevirši […]
9. Pakeisti 17 straipsnio 1 dalies 23 punktą ir jį išdėstyti taip:
„23) nedarbo socialinio draudimo išmoka, dalinio darbo išmoka, mokamos pagal Lietuvos Respublikos nedarbo socialinio draudimo įstatymą;“.
10. Papildyti 17 straipsnio 1 dalį 24 ir 25 punktais:
„24) ilgalaikio darbo išmoka, išmokos iš Garantinio fondo, mokamos pagal Lietuvos Respublikos garantijų darbuotojams jų darbdaviui tapus nemokiam ir ilgalaikio darbo išmo […]
25) išmokos, mokamos pagal Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymą.“
11. Pakeisti 17 straipsnio 2 dalies nuostatą iki dvitaškio ir ją išdėstyti taip:
„2. Apskaičiuojant šio straipsnio 1 dalyje nurodytas vidutines mėnesio pajamas, į bendrai gyvenančių asmenų arba vieno gyvenančio asmens pajamas neįskaitoma šio straipsni […]
12. Pakeisti 17 straipsnio 3 dalį ir ją išdėstyti taip:
„3. Nustatant šio straipsnio 1 dalies 1, 7, 7^1, 13, 23 ir 24 punktuose nurodytų neįskaitomų pajamų dalį, vyresni kaip 18 metų vaikai (įvaikiai) įskaitomi į bendrai gyven […]
13. Pakeisti 17 straipsnio 8 dalį ir ją išdėstyti taip:
„8. Darbo užmokestis, užmokestis už prastovas ne dėl darbuotojo kaltės, užmokestis už kasmetines atostogas, pensijos, pensijos priemokos, pensijų išmokos, šalpos išmokos, […]
14. Pakeisti 17 straipsnio 9 dalį ir ją išdėstyti taip:
„9. Darbo užmokestis, užmokestis už prastovas ne dėl darbuotojo kaltės, užmokestis už kasmetines atostogas, pensijos, pensijos priemokos, pensijų išmokos, šalpos išmokos, […]

### xdec8928947a
Tool says: a time limit has passed.
Details: terminas 2023-12-31 ankstesnis už priėmimo datą 2025-12-23 | limit: 2023-12-31, adopted: 2025-12-23
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS PINIGINĖS SOCIALINĖS PARAMOS NEPASITURINTIEMS GYVENTOJAMS ĮSTATYMO NR. IX-1675 2, 4, 7, 8, 10, 14, 15, 16, 17, 18, 19, 23, 25, 26 STRAIPSNIŲ IR PRIEDO PAKEITIMO ĮSTATYMAS

### x190c2130f4c
Tool says: a time limit has passed.
Details: terminas 2023-12-31 ankstesnis už priėmimo datą 2025-12-23 | limit: 2023-12-31, adopted: 2025-12-23
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS PINIGINĖS SOCIALINĖS PARAMOS NEPASITURINTIEMS GYVENTOJAMS ĮSTATYMO NR. IX-1675 2, 4, 7, 8, 10, 14, 15, 16, 17, 18, 19, 23, 25, 26 STRAIPSNIŲ IR PRIEDO PAKEITIMO ĮSTATYMAS

### x4d4bee44225
Tool says: a time limit has passed.
Details: terminas 2023-12-31 ankstesnis už priėmimo datą 2025-12-23 | limit: 2023-12-31, adopted: 2025-12-23
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS PINIGINĖS SOCIALINĖS PARAMOS NEPASITURINTIEMS GYVENTOJAMS ĮSTATYMO NR. IX-1675 2, 4, 7, 8, 10, 14, 15, 16, 17, 18, 19, 23, 25, 26 STRAIPSNIŲ IR PRIEDO PAKEITIMO ĮSTATYMAS

---

## Lietuvos Respublikos paramos būstui įsigyti ar išsinuomoti įstatymas
Citing article, whole:
31 straipsnis. Įstatymo taikymas
1. Asmenims ir šeimoms, iki 2002 m. gruodžio 31 d. išsinuomojusiems savivaldybės gyvenamąsias patalpas pagal Lietuvos Respublikos gyventojų apsirūpinimo gyvenamosiomis patalpomis įstatymą, šiame įstatyme nustatyti socialinio būsto naudingojo ploto normatyvai bei šio būsto nuomos sąlygos nekeičiami ir dėl to galiojanti nuomos sutartis nekeičiama, išskyrus Civiliniame kodekse nustatytus atvejus arba atvejus, kai, esant asmenų ar šeimų, nuomojančių šias patalpas, prašymui, galiojančios sutartys keičiamos į socialinio būsto nuomos sutartis, jeigu šie asmenys ir šeimos atitinka šio įstatymo 9 straipsnio 1 dalyje nustatytus reikalavimus.
2. Asmenims ir šeimoms, iki 2002 m. gruodžio 31 d. lengvatinėmis sąlygomis gavusiems kreditus pagal Gyventojų apsirūpinimo gyvenamosiomis patalpomis įstatymą, apmokama 20 procentų kredito likučio sumos, jeigu asmeniui ar šeimos nariui po 2003 m. sausio 1 d. yra nustatyta I ar II invalidumo grupė arba Lietuvos Respublikos neįgaliųjų socialinės integracijos įstatyme nustatyta tvarka jam yra nustatytas 0–40 procentų darbingumo lygis, arba jis sukako senatvės pensijos amžių ir jam nustatyta specialiųjų poreikių tenkinimo reikmė, arba šeimos narys yra pripažintas vaiku invalidu, arba Neįgaliųjų socialinės integracijos įstatyme nustatyta tvarka jam yra nustatytas neįgalumo lygis.
3. Asmenims ir šeimoms, iki 2002 m. gruodžio 31 d. lengvatinėmis sąlygomis gavusiems kreditus pagal Gyventojų apsirūpinimo gyvenamosiomis patalpomis įstatymą, jeigu asmuo ar šeimos narys po 2003 m. sausio 1 d. susirgo sunkia lėtinės ligos, įrašytos į Vyriausybės ar jos įgaliotos institucijos patvirtintą sąrašą, forma, ir šeimoms, kuriose po 2003 m. sausio 1 d. gimė arba buvo įvaikintas ketvirtas ar daugiau vaikų, apmokama 10 procentų kredito likučio sumos.
4. Asmenims ir šeimoms, iki 2002 m. gruodžio 31 d. lengvatinėmis sąlygomis gavusiems kreditus pagal Gyventojų apsirūpinimo gyvenamosiomis patalpomis įstatymą, jeigu jame nurodyta tvarka nustatytos papildomos lengvatos nebuvo suteiktos ir jeigu asmeniui ar šeimos nariui iki 2002 m. gruodžio 31 d. yra nustatyta I ar II invalidumo grupė arba šeimos narys yra pripažintas vaiku invalidu, apmokama 20 procentų kredito likučio sumos.
5. Asmenims ir šeimoms, iki 2002 m. gruodžio 31 d. lengvatinėmis sąlygomis gavusiems kreditus pagal Gyventojų apsirūpinimo gyvenamosiomis patalpomis įstatymą, jeigu jame nurodyta tvarka nustatytos papildomos lengvatos nebuvo suteiktos ir jeigu asmuo ar šeimos narys iki 2002 m. gruodžio 31 d. susirgo sunkia lėtinės ligos, įrašytos į Vyriausybės ar jos įgaliotos institucijos patvirtintą sąrašą, forma arba jeigu šeimoje iki 2002 m. gruodžio 31 d. gimė arba buvo įvaikintas ketvirtas ar daugiau vaikų, apmokama 10 procentų kredito likučio sumos.
6. Šio straipsnio 3, 4 ir 5 dalyse numatytais atvejais nurodyto dydžio kredito likučio suma apmokama, jeigu šia teise asmenys ir šeimos nepasinaudojo pagal Lietuvos Respublikos valstybės paramos būstui įsigyti ar išsinuomoti ir daugiabučiams namams atnaujinti (modernizuoti) įstatymo įgyvendinimo įstatymą.
>>> 7. Asmenims ir šeimoms, nenurodytiems šio straipsnio 2, 3, 4 ir 5 dalyse, iki 2002 m. gruodžio 31 d. lengvatinėmis sąlygomis gavusiems kreditus pagal Gyventojų apsirūpinimo gyvenamosiomis patalpomis įstatymą, šio įstatymo 13 straipsnyje numatytos subsidijos neteikiamos.
8. Asmenims ir šeimoms, kuriems parama būstui išsinuomoti teikiama nuo 2003 m. sausio 1 d., ji teikiama šiame įstatyme nustatytomis sąlygomis ir tvarka.
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
Respublikos Prezidentė Dalia Grybauskaitė
Lietuvos Respublikos
paramos būstui įsigyti ar
išsinuomoti įstatymo
priedas
ĮGYVENDINAMI EUROPOS SĄJUNGOS TEISĖS AKTAI
1. 2001 m. liepos 20 d. Tarybos direktyva 2001/55/EB dėl minimalių normų suteikiant perkeltiesiems asmenims laikiną apsaugą esant masiniam jų srautui ir dėl priemonių, skatinančių valstybių narių tarpusavio pastangų priimant tokius asmenis ir atsakant už tokio veiksmo padarinius pusiausvyrą.
Papildyta priedu:
Pakeitimai:
1.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos paramos būstui įsigyti ar išsinuomoti įstatymo Nr. XII-1215 8, 9, 11, 16, 18, 19, 20, 22 ir 26 straipsnių pakeitimo įstatymas
2.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos paramos būstui įsigyti ar išsinuomoti įstatymo Nr. XII-1215 20 straipsnio pakeitimo įstatymas
3.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos paramos būstui įsigyti ar išsinuomoti įstatymo Nr. XII-1215 pakeitimo įstatymas
4.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos paramos būstui įsigyti ar išsinuomoti įstatymo Nr. XII-1215 14 straipsnio pakeitimo įstatymas
5.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos paramos būstui įsigyti ar išsinuomoti įstatymo Nr. XII-1215 2, 5, 10, 12, 14, 16, 17, 18 ir 29 straipsnių pakeitimo įstatymas
6.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos paramos būstui įsigyti ar išsinuomoti įstatymo Nr. XII-1215 25 straipsnio pakeitimo įstatymas
7.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos paramos būstui įsigyti ar išsinuomoti įstatymo Nr. XII-1215 5 straipsnio pakeitimo įstatymas
8.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos paramos būstui įsigyti ar išsinuomoti įstatymo Nr. XII-1215 8, 9, 10, 11, 12, 13, 14, 16, 18, 20, 21 ir 25 straipsnių pakeitimo įstatymas
9.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos paramos būstui įsigyti ar išsinuomoti įstatymo Nr. XII-1215 1 straipsnio pakeitimo ir Įstatymo papildymo priedu įstatymas
10.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos paramos būstui įsigyti ar išsinuomoti įstatymo Nr. XII-1215 2, 5, 10, 12, 14, 16, 17, 18 ir 29 straipsnių pakeitimo įstatymo Nr. XIII-2885 3, 6 ir 8 straipsnių pakeitimo įstatymas
11.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos paramos būstui įsigyti ar išsinuomoti įstatymo Nr. XII-1215 10, 17, 18 ir 19 straipsnių pakeitimo įstatymas
12.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos paramos būstui įsigyti ar išsinuomoti įstatymo Nr. XII-1215 10, 17 ir 18 straipsnių pakeitimo įstatymas
13.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos paramos būstui įsigyti ar išsinuomoti įstatymo Nr. XII-1215 12, 13 ir 16 straipsnių pakeitimo įstatymas
14.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos paramos būstui įsigyti ar išsinuomoti įstatymo Nr. XII-1215 12 ir 13 straipsnių pakeitimo įstatymas

### xa38106ec3f3
Tool says: a time limit has passed.
Details: terminas 2002-12-31 ankstesnis už priėmimo datą 2014-10-09 | limit: 2002-12-31, adopted: 2014-10-09
Adopted / register number of the citing law: Lietuvos Respublikos paramos būstui įsigyti ar išsinuomoti įstatymas

---

## Lietuvos Respublikos Seimo statutas
Citing article, whole:
152 straipsnis. Pataisų dėl įstatymo projekto pateikimas ir priėmimas svarstymo Seimo
posėdyje metu
1. Visas siūlomas įstatymo projekto pataisas, išbraukimus bei papildymus Respublikos Prezidentas, Vyriausybė ar Seimo narys turi įteikti Posėdžių sekretoriatui ne vėliau kaip prieš 48 valandas iki posėdžio darbotvarkėje numatyto laiko įstatymo projektą pradėti svarstyti.
>>> 2. Seimo posėdžių sekretoriatas pataisas dėl įstatymo projekto užregistruoja ir paskelbia Seimo interneto svetainėje. Taip pat užregistruojamos ir Seimo interneto svetainėje paskelbiamos ir pagrindinio komiteto išvados, kuriose turi būti nurodyta, kokios kitos įstatymų leidybos iniciatyvos teisę turinčių asmenų pataisos ar papildymai buvo pateikti projekto svarstymo pagrindiniame komitete metu ir kokioms iš šių pataisų ar papildymų svarstymo komitete metu nebuvo pritarta.
3. Jeigu šio straipsnio 1 dalyje nustatyta tvarka yra gauta naujų pataisų, papildymų bei išbraukimų, kurių pagrindinis komitetas iki tol nebuvo svarstęs, iki įstatymo projekto svarstymo Seimo posėdyje turi būti surengtas pagrindinio komiteto posėdis, kuriame turi būti apsvarstyti gauti pasiūlymai.
4. Projekto svarstymo Seimo posėdyje metu naujos pataisos, papildymai ar išbraukimai negali būti pateikiami ir priimami, išskyrus redakcines pataisas, kurios nesvarstomos ir dėl jų nebalsuojama, o tik raštu pateikiamos pagrindiniam įstatymo projektą nagrinėjančiam komitetui.
5. Seimo narių pataisos ir papildymai, pateikti šio straipsnio 1 dalyje nustatyta tvarka, posėdžio pirmininko nėra teikiami svarstyti ir balsuoti, jeigu posėdžio metu posėdžio pirmininkui šiuos paskelbus, juos paremia mažiau kaip 10 Seimo narių.
6. Pataisų ir papildymų svarstymo Seimo posėdyje metu leidžiama kalbėti tik pataisų ir papildymų autoriams (iki 2 minučių dėl kiekvieno pasiūlymo, išskyrus šio straipsnio 5 dalyje minimus pasiūlymus), pranešėjui ir dėl balsavimo motyvų, pranešėjas neklausinėjamas.
7. Kalbėjęs dėl pataisos ar papildymo jų autorius nebegali kalbėti dėl balsavimo motyvų.
8. Pataisos dėl atskiro įstatymo straipsnio svarstomos ir priimamos tokia tvarka:
1) pranešėjas paskelbia gautus raštu pasiūlymus pakeisti visą straipsnį, pakeisti kai kuriuos straipsnio teiginius, papildyti straipsnį, išbraukti kai kuriuos straipsnio teiginius; taip pat kiekvieną iš jų gali trumpai pakomentuoti (iki 2 minučių);
2) sprendimai dėl pateiktų pasiūlymų priimami balsuojant. Kai dėl to paties straipsnio yra keletas pasiūlymų, balsuojama pagal šios dalies 1 punkte nurodytų pasiūlymų eilę, o nurodytoje eilėje - pagal pasiūlymų pateikimo tvarką. Dėl pataisos papildymų ar pataisymų balsuojama anksčiau negu dėl pačios pataisos;
3) pateikėjas prieš balsavimą gali savo pasiūlymą atšaukti;
4) pasiūlymų, prieštaraujančių anksčiau priimtiesiems, posėdžio pirmininkas neteikia balsuoti;
5) kai pranešėjas paskelbia, kad pagrindinis komitetas yra apsvarstęs pasiūlymą ir jį priima, dėl jo galima nebalsuoti, jeigu dėl to nėra prieštaraujančių Seimo narių;
6) balsuojama dėl viso straipsnio.
9. Pateikti papildomi įstatymo projekto straipsniai svarstomi ir priimami tokia pat tvarka kaip visos kitos pataisos ar papildymai dėl įstatymo projekto.

### 4c13736dd59b
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos Seimo posėdžių sekretoriatas“, kuri paskutinį teisės aktą registre priėmė 2012-06-15
Register: „Lietuvos Respublikos Seimo posėdžių sekretoriatas“ adopted 131 acts, the first 2008-05-28, the last 2012-06-15.
Adopted / register number of the citing law: Lietuvos Respublikos Seimo statutas

---

## Lietuvos Respublikos reglamentuojamų profesinių kvalifikacijų pripažinimo įstatymas
Citing article, long: the part in question whole, the rest shortened:
21 straipsnis. Įgytos teisės
1. Lietuvos Respublikos kompetentingos institucijos, nepažeisdamos specifinių atitinkamų profesijų įgytų teisių, kai valstybių narių formalios kvalifikacijos įrodymai, su […]
2. Šio straipsnio 1 dalyje nurodytais atvejais privaloma kartu su formalios kvalifikacijos įrodymu pateikti pažymėjimą apie profesinę patirtį, patvirtinantį, kad jo turėt […]
3. Šio straipsnio 1 ir 2 dalių nuostatos taikomos formalios kvalifikacijos įrodymui, suteikiančiam galimybę užsiimti pagrindinio rengimo medicinos gydytojo ir gydytojo sp […]
>>> 1) pagrindinio rengimo medicinos gydytojo, bendrosios praktikos slaugytojo, pagrindinio rengimo gydytojo odontologo, gydytojo odontologo specialisto, veterinarijos gydytojo, akušerio ir vaistininko rengimas, prasidėjęs iki 1990 m. spalio 3 d.;
>>> 2) gydytojo specialisto rengimas, prasidėjęs iki 1992 m. balandžio 3 d.
4. Šio straipsnio 1 dalyje nurodytas formalios kvalifikacijos įrodymas suteikia jo turėtojui teisę užsiimti profesine veikla visoje Vokietijos teritorijoje tokiomis pačio […]
>>> 5. Kad valstybių narių piliečiai Lietuvos Respublikoje galėtų užsiimti pagrindinio rengimo medicinos gydytojo, gydytojo specialisto, bendrosios praktikos slaugytojo, veterinarijos gydytojo, akušerio profesinėmis veiklomis, vaistininko profesine veikla, nurodyta šio įstatymo 43 straipsnio 2 dalyje, ir architekto profesine veikla, nurodyta šio įstatymo 46 straipsnyje, Lietuvos Respublikos kompetentinga institucija, nepažeisdama šio įstatymo 35 straipsnio 1 dalies nuostatų, pripažįsta valstybių narių piliečių formalios kvalifikacijos įrodymą, suteikiantį galimybę užsiimti pagrindinio rengimo medicinos gydytojo ir gydytojo specialisto, bendrosios praktikos slaugytojo, veterinarijos gydytojo, akušerio, vaistininko ir architekto profesine veikla, išduotą buvusioje Čekoslovakijoje, arba jeigu šie specialistai pradėti rengti iki 1993 m. sausio 1 d. Čekijoje ir Slovakijoje, kai jų kompetentingos institucijos patvirtina, kad toks formalios kvalifikacijos įrodymas jų teritorijoje turi tokią pačią teisinę galią kaip ir jų išduodamas formalios kvalifikacijos įrodymas, o dėl architektų – kaip šio įstatymo 4 priedo 4 punkte toms valstybėms narėms nurodytas formalios kvalifikacijos įrodymas.
6. Lietuvos Respublikos kompetentinga institucija pripažįsta valstybių narių piliečių formalios kvalifikacijos buvusioje Sovietų Socialistinių Respublikų Sąjungoje išduot […]
>>> 1) Estijoje – iki 1991 m. rugpjūčio 20 d.;
>>> 2) Latvijoje – iki 1991 m. rugpjūčio 21 d.;
>>> 3) Lietuvoje – iki 1990 m. kovo 11 d.
>>> 7. Kad valstybių narių piliečiai Lietuvos Respublikoje galėtų užsiimti pagrindinio rengimo medicinos gydytojo, gydytojo specialisto, bendrosios praktikos slaugytojo, gydytojo odontologo, gydytojo odontologo specialisto, veterinarijos gydytojo, akušerio profesinėmis veiklomis, vaistininko profesine veikla, nurodyta šio įstatymo 43 straipsnio 2 dalyje, ir architekto profesine veikla, nurodyta šio įstatymo 46 straipsnyje, Lietuvos Respublikos kompetentinga institucija pripažįsta formalios kvalifikacijos įrodymą, jeigu šio straipsnio 6 dalies 1, 2 ir 3 punktuose nurodytų valstybių narių kompetentingos institucijos patvirtina, kad toks įrodymas turi tokią pačią teisinę galią kaip ir jų išduodamas formalios kvalifikacijos įrodymas, o dėl architektų – kaip šio įstatymo 4 priedo 4 punkte toms valstybėms narėms nurodytas formalios kvalifikacijos įrodymas.
8. Buvusios Sovietų Socialistinių Respublikų Sąjungos išduotų veterinarijos gydytojų formalios kvalifikacijos įrodymų atveju arba kai šie specialistai Estijoje pradėti re […]
9. Kad valstybių narių piliečiai Lietuvos Respublikoje galėtų užsiimti pagrindinio rengimo medicinos gydytojo, gydytojo specialisto, bendrosios praktikos slaugytojo, gydy […]
10. Šio straipsnio 5, 7, 9 dalyse nurodytas formalios kvalifikacijos įrodymas turi būti pateikiamas kartu su tų pačių kompetentingų institucijų išduotu pažymėjimu, nuroda […]
11. Lietuvos Respublikos kompetentinga institucija valstybės narės piliečiams, kurių medicinos gydytojo, bendrosios praktikos slaugytojo, gydytojo odontologo, veterinarij […]
12. Šio straipsnio 11 dalyje minimas pažymėjimas turi nurodyti, kad formalios kvalifikacijos įrodymas patvirtina sėkmingai baigtą rengimą, atitinkamai pagal šio įstatymo  […]
>>> 13. Lietuvos Respublikos kompetentinga institucija nepripažįsta Bulgarijos felčerių (фелдшер) profesinės kvalifikacijos, įgytos iki 1999 m. gruodžio 31 d. Bulgarijoje, ir dirbusiųjų 2000 m. sausio 1 d. pagal šią profesiją pagal Bulgarijos socialinės apsaugos sistemą kaip medicinos gydytojų ar bendrosios praktikos slaugytojų profesinės kvalifikacijos pagal šio įstatymo nuostatas.
14. Asmenims, vykstantiems į kitas valstybes nares ir siekiantiems dirbti pagal reglamentuojamą profesiją, pripažįstamą remiantis būtiniausių rengimo reikalavimų derinimu […]
ANTRASIS SKIRSNIS
MEDICINOS GYDYTOJAI

### x64891df3065
Tool says: a time limit has passed.
Details: terminas 1990-10-03 ankstesnis už priėmimo datą 2008-04-03 | limit: 1990-10-03, adopted: 2008-04-03
Adopted / register number of the citing law: Lietuvos Respublikos reglamentuojamų profesinių kvalifikacijų pripažinimo įstatymas

### x450033f3fe0
Tool says: a time limit has passed.
Details: terminas 1992-04-03 ankstesnis už priėmimo datą 2008-04-03 | limit: 1992-04-03, adopted: 2008-04-03
Adopted / register number of the citing law: Lietuvos Respublikos reglamentuojamų profesinių kvalifikacijų pripažinimo įstatymas

### x858a85fba2a
Tool says: a time limit has passed.
Details: terminas 1993-01-01 ankstesnis už priėmimo datą 2008-04-03 | limit: 1993-01-01, adopted: 2008-04-03
Adopted / register number of the citing law: Lietuvos Respublikos reglamentuojamų profesinių kvalifikacijų pripažinimo įstatymas

### xd858a9faeb6
Tool says: a time limit has passed.
Details: terminas 1991-08-20 ankstesnis už priėmimo datą 2008-04-03 | limit: 1991-08-20, adopted: 2008-04-03
Adopted / register number of the citing law: Lietuvos Respublikos reglamentuojamų profesinių kvalifikacijų pripažinimo įstatymas

### x69b77e94b06
Tool says: a time limit has passed.
Details: terminas 1991-08-21 ankstesnis už priėmimo datą 2008-04-03 | limit: 1991-08-21, adopted: 2008-04-03
Adopted / register number of the citing law: Lietuvos Respublikos reglamentuojamų profesinių kvalifikacijų pripažinimo įstatymas

### xf4307e0712e
Tool says: a time limit has passed.
Details: terminas 1990-03-11 ankstesnis už priėmimo datą 2008-04-03 | limit: 1990-03-11, adopted: 2008-04-03
Adopted / register number of the citing law: Lietuvos Respublikos reglamentuojamų profesinių kvalifikacijų pripažinimo įstatymas

### x50638764fda
Tool says: a time limit has passed.
Details: terminas 1991-06-25 ankstesnis už priėmimo datą 2008-04-03 | limit: 1991-06-25, adopted: 2008-04-03
Adopted / register number of the citing law: Lietuvos Respublikos reglamentuojamų profesinių kvalifikacijų pripažinimo įstatymas

### xe559d779006
Tool says: a time limit has passed.
Details: terminas 1999-12-31 ankstesnis už priėmimo datą 2008-04-03 | limit: 1999-12-31, adopted: 2008-04-03
Adopted / register number of the citing law: Lietuvos Respublikos reglamentuojamų profesinių kvalifikacijų pripažinimo įstatymas

---

## Lietuvos Respublikos valstybės kontrolės įstatymas
Citing article, whole:
24 straipsnis. Valstybės kontrolieriaus, valstybės kontrolieriaus pavaduotojų ir valstybinių auditorių priesaika
>>> 1. Valstybės kontrolierius, valstybės kontrolieriaus pavaduotojai ir valstybiniai auditoriai prisiekia Lietuvos Respublikai. Nustatomas toks priesaikos tekstas:
„Aš, (vardas, pavardė),
prisiekiu būti ištikimas (ištikima) Lietuvos Respublikai;
gerbti ir vykdyti jos Konstituciją ir įstatymus;
visomis išgalėmis stiprinti Lietuvos nepriklausomybę;
saugoti valstybės turtą;
sąžiningai tarnauti Tėvynei, demokratijai, Lietuvos žmonių gerovei.
Tepadeda man Dievas.“
2. Prisiekiantis asmuo turi teisę pasirinkti ir gali prisiekti ir be paskutiniojo sakinio.
3. Prisiekęs asmuo po priesaikos tekstu pasirašo. Pasirašytas priesaikos tekstas saugomas asmens byloje.
4. Priesaikos teksto nepasirašymas arba pasirašymas su išlyga reiškia, kad asmuo neprisiekė ir dėl to negali eiti pareigų.

### 82abff27370a
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos valstybės kontrolierius“, kuri paskutinį teisės aktą registre priėmė 2013-09-09
Register: „Lietuvos Respublikos valstybės kontrolierius“ adopted 10 acts, the first 2002-02-21, the last 2013-09-09.
Adopted / register number of the citing law: Lietuvos Respublikos valstybės kontrolės įstatymas
