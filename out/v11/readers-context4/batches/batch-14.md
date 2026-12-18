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

## Lietuvos Respublikos tikslinių kompensacijų įstatymas
Citing article, whole:
11 straipsnis. Teisė į lengvojo automobilio ir (ar) jo techninio pritaikymo išlaidų kompensaciją
1. Asmenys, kuriems Asmens su negalia teisių apsaugos pagrindų įstatymo nustatyta tvarka nustatytas lengvojo automobilio ar jo techninio pritaikymo išlaidų kompensacijos poreikis ir kurie turi vairuotojo pažymėjimu patvirtintą teisę vairuoti lengvąjį automobilį, turi teisę vieną kartą per 72 mėnesius gauti 64 bazinių socialinių išmokų (toliau – BSI) dydžio lengvojo automobilio išlaidų kompensaciją ir (ar) iki 128 BSI dydžio lengvojo automobilio techninio pritaikymo išlaidų kompensaciją.
2. Teisę gauti šio straipsnio 1 dalyje nurodytą lengvojo automobilio ir (ar) jo techninio pritaikymo išlaidų kompensaciją joje numatytomis sąlygomis turi sutuoktiniai arba neįregistravę santuokos bendrą ūkį tvarkantys asmenys, artimieji giminaičiai, įtėviai (įmotės), vaiko, kuriam nustatyta nuolatinė globa (rūpyba), globėjai (rūpintojai) (toliau – šeima), auginantys vaiką (įvaikį, globotinį, rūpintinį) su negalia (toliau – vaikas su negalia), kuriam nustatytas pirmo arba antro lygio individualios pagalbos teikimo išlaidų kompensacijos poreikis (specialusis nuolatinės slaugos poreikis). Jeigu šeima augina du ar daugiau vaikų su negalia, kuriems nustatytas pirmo arba antro lygio individualios pagalbos teikimo išlaidų kompensacijos poreikis (specialusis nuolatinės slaugos poreikis), ji turi teisę šio straipsnio 1 dalyje nurodytą lengvojo automobilio ir (ar) jo techninio pritaikymo išlaidų kompensaciją gauti už kiekvieną vaiką su negalia ir įsigyti lengvąjį (-uosius) automobilį (-ius) ir (ar) jį (juos) techniškai pritaikyti pagal kiekvieno vaiko su negalia poreikius.
>>> 3. Teisę gauti šio straipsnio 1 dalyje nurodytą lengvojo automobilio ir (ar) jo techninio pritaikymo išlaidų kompensaciją joje numatytomis sąlygomis šeima turi ir tuo atveju, kai vaikui su negalia, kuriam iki pilnametystės sukakties buvo nustatytas pirmo arba antro lygio individualios pagalbos teikimo išlaidų kompensacijos poreikis (specialusis nuolatinės slaugos poreikis arba iki 2005 m. birželio 30 d. – visiška negalia) ir kuriam, sukakus pilnametystę, nepertraukiamai nustatyta visiška negalia ir (ar) specialusis nuolatinės slaugos poreikis, ir (ar) pirmo arba antro lygio individualios pagalbos teikimo išlaidų kompensacijos poreikis.
4. Laikotarpis, kurį šio straipsnio 1 ir 2 dalyse nurodyti asmenys atlieka laisvės atėmimo bausmę uždaro arba pusiau atviro tipo bausmės atlikimo vietoje, ar laikotarpis, kurį šiems asmenims taikoma Baudžiamojo kodekso 98 straipsnio 1 dalyje nustatyta priverčiamoji medicinos priemonė – stacionarinis stebėjimas specializuotose psichikos sveikatos priežiūros įstaigose, neįskaitomas į šio straipsnio 1 dalyje nustatytą 72 mėnesių laikotarpį.

### x680be0e24c0
Tool says: a time limit has passed.
Details: terminas 2005-06-30 ankstesnis už priėmimo datą 2016-06-29 | limit: 2005-06-30, adopted: 2016-06-29
Adopted / register number of the citing law: Lietuvos Respublikos tikslinių kompensacijų įstatymas

---

## Lietuvos Respublikos Konstitucija
Citing article, whole:
133 straipsnis
¶1 Valstybės kontrolės sistemą ir įgaliojimus nustato įstatymas.
¶2 Valstybės kontrolei vadovauja valstybės kontrolierius, kurį penkeriems metams Respublikos Prezidento teikimu skiria Seimas.
>>> ¶3 Valstybės kontrolierius, pradėdamas eiti pareigas, prisiekia. Priesaiką nustato įstatymas.

### 66c0c16093d6
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos valstybės kontrolierius“, kuri paskutinį teisės aktą registre priėmė 2013-09-09
Register: „Lietuvos Respublikos valstybės kontrolierius“ adopted 10 acts, the first 2002-02-21, the last 2013-09-09.
Adopted / register number of the citing law: Lietuvos Respublikos Konstitucija

---

## Lietuvos Respublikos Seimo statutas
Citing article, whole:
194 straipsnis. Vyriausybės programos pateikimas
1. Ministras Pirmininkas ne vėliau kaip per 15 dienų nuo jo paskyrimo pristato Seimui savo sudarytą ir Respublikos Prezidento patvirtintą Vyriausybę ir pateikia svarstyti šios Vyriausybės programą.
2. Seimo posėdyje, kuriame pateikiama Vyriausybės programa, turi dalyvauti naujai sudarytos Vyriausybės nariai.
>>> 3. Seimo nutarimo dėl Lietuvos Respublikos Vyriausybės programos projektas turi būti užregistruotas Seimo posėdžių sekretoriate ir paskelbtas Seimo interneto svetainėje ne vėliau kaip likus 24 valandoms iki šio straipsnio 2 dalyje nurodyto posėdžio.
4. Aiškindamas Vyriausybės programą, Ministras Pirmininkas Seimo posėdyje gali kalbėti iki 40 minučių.
5. Vyriausybės programos pateikimo metu atsakymams į klausimus iš viso skiriama pusantros valandos. Klausimai gali būti užduoti tiek Ministrui Pirmininkui, tiek bet kuriam iš ministrų.

### 35ae6bc682ce
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos Seimo posėdžių sekretoriatas“, kuri paskutinį teisės aktą registre priėmė 2012-06-15
Register: „Lietuvos Respublikos Seimo posėdžių sekretoriatas“ adopted 131 acts, the first 2008-05-28, the last 2012-06-15.
Adopted / register number of the citing law: Lietuvos Respublikos Seimo statutas

---

## Lietuvos Respublikos farmacijos įstatymas
Citing article, whole:
58 straipsnis. Vaistinių preparatų ir medicinos pagalbos priemonių įrašymas į Ligų ir kompensuojamųjų vaistinių preparatų joms gydyti, Kompensuojamųjų vaistinių preparatų bei Kompensuojamųjų medicinos pagalbos priemonių sąrašus
1. Vaistiniai preparatai ir medicinos pagalbos priemonės į Ligų ir kompensuojamųjų vaistinių preparatų joms gydyti, Kompensuojamųjų vaistinių preparatų bei Kompensuojamųjų medicinos pagalbos priemonių sąrašus įrašomi sveikatos apsaugos ministro vadovaujantis šiame straipsnyje nurodytais reikalavimais.
2. Pareiškėjas, siekdamas įrašyti vaistinį preparatą ar medicinos pagalbos priemonę į šio straipsnio 1 dalyje nurodytus sąrašus, sveikatos apsaugos ministro nustatyta tvarka pateikia paraišką sveikatos apsaugos ministro įgaliotai institucijai. Kartu su paraiška yra pateikiami sveikatos apsaugos ministro nustatyti dokumentai. Paraiškos ir dokumentų vertinimas atliekamas ir rekomendacija dėl vaistinio preparato ar medicinos pagalbos priemonės kompensavimo tikslingumo teikiama sveikatos apsaugos ministro nustatyta tvarka.
3. Už sveikatos apsaugos ministro įgaliotos institucijos atliekamą paraiškos įrašyti vaistinį preparatą ar medicinos pagalbos priemonę į šio straipsnio 1 dalyje nurodytus sąrašus ir kartu su paraiška pateiktų dokumentų vertinimą mokama nustatyto dydžio valstybės rinkliava. Jeigu sveikatos apsaugos ministro įgaliota institucija, patikrinusi paraišką ir kartu su ja pateiktus dokumentus, nustato, kad nesumokėta valstybės rinkliava, paraiškos ir dokumentų vertinimas neatliekamas.
4. Šio straipsnio 2 dalyje nurodytoms rekomendacijoms nagrinėti bei siūlymams dėl vaistinių preparatų ar medicinos pagalbos priemonių įrašymo ar neįrašymo į šio straipsnio 1 dalyje nurodytus sąrašus, taip pat dėl jų kompensavimo sąlygų nustatymo teikti sveikatos apsaugos ministras sudaro komisiją (toliau šiame straipsnyje – komisija) iš dviejų Sveikatos apsaugos ministerijos, vieno Valstybinės ligonių kasos prie Sveikatos apsaugos ministerijos, dviejų universiteto ligoninių, dviejų nevyriausybinių organizacijų, atstovaujančių pacientams, dviejų nevyriausybinių organizacijų, atstovaujančių šeimos gydytojams, ir dviejų mokslo ir studijų institucijų deleguotų atstovų ir tvirtina komisijos personalinę sudėtį. Komisijos nariu, atstovaujančiu valstybės institucijoms, skiriamas asmuo, turintis aukštąjį universitetinį arba jam prilygintą sveikatos mokslų studijų krypčių grupės arba socialinių mokslų studijų krypčių grupės išsilavinimą ir ne mažesnę kaip vienų metų patirtį sveikatos sistemos srityje. Komisijos nariu, atstovaujančiu universiteto ligoninėms, skiriamas gydytojas, kuris ne trumpiau kaip penkerius metus verčiasi medicinos praktika. Komisijos nariu, atstovaujančiu nevyriausybinėms organizacijoms, skiriamas asmuo, turintis ne mažesnę kaip vienų metų atstovavimo atitinkamai pacientų ar šeimos gydytojų interesams patirtį. Komisijos nariu, atstovaujančiu mokslo ir studijų institucijoms, skiriamas asmuo, turintis ne mažesnę kaip vienų metų mokslinio darbo sveikatos ar socialinių mokslų srityje patirtį. Komisijos nariais negali būti asmenys, tarpusavyje susiję tiesioginio pavaldumo santykiais.
5. Komisijos nariai skiriami 2 metų laikotarpiui. Pasibaigus 2 metų laikotarpiui, tas pats komisijos narys negali būti skiriamas komisijos nariu naujai kadencijai.
6. Komisijos funkcijas, darbo organizavimo ir sudarymo tvarką pagal šiame straipsnyje nustatytus reikalavimus nustato sveikatos apsaugos ministras.
7. Komisijos posėdyje, prieš priimant sprendimą siūlyti įrašyti vaistinį preparatą ar medicinos pagalbos priemonę į šio straipsnio 1 dalyje nurodytus sąrašus, nustatant jų kompensavimo sąlygas, ar jų neįrašyti, sveikatos apsaugos ministro nustatyta tvarka turi būti sudarytos galimybės dalyvauti ir pateikti savo paaiškinimus pareiškėjui. Sprendime turi būti išsamiai nurodyti tokio sprendimo priėmimo argumentai ir motyvai, sprendimo apskundimo tvarka ir terminai. Apie priimtą sprendimą pareiškėjas informuojamas raštu ne vėliau kaip per 5 darbo dienas nuo sprendimo priėmimo dienos.
>>> 8. Jeigu pareiškėjas nesutinka su komisijos priimtu sprendimu, jis per 10 darbo dienų nuo sprendimo gavimo dienos turi teisę pateikti skundą sveikatos apsaugos ministro sudarytai Apeliacinei komisijai. Apeliacinė komisija, sveikatos apsaugos ministro nustatyta tvarka išnagrinėjusi pareiškėjo skundą, gali priimti šiuos sprendimus:
>>> 1) patenkinti skundą ir siūlyti sveikatos apsaugos ministrui pavesti komisijai pakartotinai svarstyti paraišką, įvertinant Apeliacinės komisijos nurodytus trūkumus;
2) atmesti skundą.
>>> 9. Apeliacinės komisijos sudėčiai ir jos narių skyrimui taikomi šio straipsnio 4 ir 5 dalyse nustatyti reikalavimai. Apeliacinės komisijos nariu taip pat negali būti skiriamas šio straipsnio 4 dalyje nurodytos komisijos narys. Komisijos ir Apeliacinės komisijos nariai negali būti tarpusavyje susiję tiesioginio pavaldumo santykiais. Apeliacinės komisijos funkcijas, darbo organizavimo ir sudarymo tvarką pagal šiame straipsnyje nustatytus reikalavimus nustato sveikatos apsaugos ministras.
>>> 10. Komisijos ir Apeliacinės komisijos posėdžiai protokoluojami ir daromi šių posėdžių garso įrašai. Komisijos ir Apeliacinės komisijos posėdžių protokolų skelbimo ir pareiškėjų susipažinimo su komisijos ir Apeliacinės komisijos posėdžių garso įrašais tvarką nustato sveikatos apsaugos ministras.
11. Sveikatos apsaugos ministro sprendimas dėl vaistinio preparato ar medicinos pagalbos priemonės įrašymo ar neįrašymo į šio straipsnio 1 dalyje nurodytus sąrašus ir jų kompensavimo sąlygų nustatymo priimamas ne vėliau kaip per 180 dienų nuo paraiškos įregistravimo sveikatos apsaugos ministro įgaliotoje institucijoje dienos. Jeigu pareiškėjo pateiktuose dokumentuose nurodytos informacijos nepakanka paraiškos įrašyti vaistinį preparatą ar medicinos pagalbos priemonę į šio straipsnio 1 dalyje nurodytus sąrašus vertinimui atlikti ir rekomendacijai dėl vaistinio preparato ar medicinos pagalbos priemonės kompensavimo tikslingumo pateikti, sveikatos apsaugos ministro įgaliota institucija kreipiasi į pareiškėją ir nurodo, kokią papildomą informaciją, susijusią su vertinimo atlikimu, turi pateikti pareiškėjas. Laikas, per kurį pareiškėjas pateikia sveikatos apsaugos ministro įgaliotos institucijos pareikalautą papildomą informaciją, į paraiškos nagrinėjimo laiką neįskaičiuojamas.

### c21833eb877b
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Apeliacinė komisija“, kuri paskutinį teisės aktą registre priėmė 2009-08-04
Register: „Apeliacinė komisija“ adopted 18 acts, the first 2005-08-30, the last 2009-08-04.
Adopted / register number of the citing law: Lietuvos Respublikos farmacijos įstatymas

### 1e785c80d26e
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Apeliacinė komisija“, kuri paskutinį teisės aktą registre priėmė 2009-08-04
Register: „Apeliacinė komisija“ adopted 18 acts, the first 2005-08-30, the last 2009-08-04.
Adopted / register number of the citing law: Lietuvos Respublikos farmacijos įstatymas

### b370e5badd8a
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Apeliacinė komisija“, kuri paskutinį teisės aktą registre priėmė 2009-08-04
Register: „Apeliacinė komisija“ adopted 18 acts, the first 2005-08-30, the last 2009-08-04.
Adopted / register number of the citing law: Lietuvos Respublikos farmacijos įstatymas

### 00fbd2ce61b2
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Apeliacinė komisija“, kuri paskutinį teisės aktą registre priėmė 2009-08-04
Register: „Apeliacinė komisija“ adopted 18 acts, the first 2005-08-30, the last 2009-08-04.
Adopted / register number of the citing law: Lietuvos Respublikos farmacijos įstatymas

---

## Lietuvos Respublikos socialinio draudimo pensijų įstatymas
Citing article, long: the part in question whole, the rest shortened:
62 straipsnis. Kompensacijos už ypatingas darbo sąlygas
1. Šio įstatymo 3 straipsnio 1 dalies 1 punkte nurodytiems asmenims, kuriems iki 1994 m. gruodžio 31 d. nebuvo paskirta senatvės ar ištarnauto laiko pensija, Lietuvos Res […]
2. Asmenims, iki 1994 m. gruodžio 31 d. dirbusiems požeminius darbus, darbus kenksmingomis darbo sąlygomis ir karštuosiuose cechuose, nurodytus Lietuvoje galiojusiame gam […]
1) vyrams, išdirbusiems ne mažiau kaip 10 metų, o moterims – ne mažiau kaip 7,5 metų darbus, įtrauktus į sąrašą Nr. 1, kompensacija išmokama už 10 metų;
2) vyrams, išdirbusiems ne mažiau kaip 12,5 metų, o moterims – ne mažiau kaip 10 metų darbus, įtrauktus į sąrašą Nr. 2, kompensacija išmokama už 5 metus.
3. Skraidymo ir skraidymų bandymo sudėties darbuotojams: vyrams, išdirbusiems pagal galiojusį iki 1994 m. gruodžio 31 d. skraidymo ir skraidymų bandymo sudėties darbuotoj […]
4. Kompensacija išmokama už 5 metus asmenims, iki 1994 m. gruodžio 31 d. dirbusiems šiuos darbus:
1) asmenims, dirbusiems ne mažiau kaip 15 kalendorinių metų buvusios SSRS Tolimosios Šiaurės rajonuose arba ne mažiau kaip 20 metų jiems prilygintose vietovėse pagal iki  […]
2) moterims, dirbusioms ne mažiau kaip 20 metų tekstilės pramonės įmonėse darbus, nurodytus Lietuvoje galiojusiame tekstilės pramonės gamybos ir profesijų sąraše;
3) moterims, dirbusioms ne mažiau kaip 15 metų traktorininkėmis mašinistėmis žemės ūkyje, kitose ūkio šakose, taip pat statybos, kelių ir krovimo mašinų mašinistėmis paga […]
4) artistams, turintiems tam tikrą darbo stažą, teikusį teisę gauti ištarnauto laiko pensiją pagal iki 1995 m. sausio 1 d. galiojusius Ištarnauto laiko pensijų teatrų ir  […]
5) civilinės aviacijos darbuotojams: vyrams, valdžiusiems oro eismą ir turėjusiems dispečerio liudijimą ne mažiau kaip 15 metų, o moterims – ne mažiau kaip 10 metų;
6) civilinės aviacijos inžinerijos-technikos darbuotojams, dirbusiems darbą pagal iki 1994 m. gruodžio 31 d. galiojusį civilinės aviacijos inžinerijos-technikos darbuotoj […]
5. Asmenims, išdirbusiems ne mažiau kaip pusę šio straipsnio 2, 3 ir 4 dalyse nustatyto laiko kompensacijai už ypatingas darbo sąlygas gauti, išmokama kompensacijos dalis […]
6. Jei asmuo dėl šiame straipsnyje nurodytų priežasčių turi teisę į kelias kompensacijas, mokama tik didžiausioji.
7. Mėnesio kompensacijos dydis sudaro 136,4 procento bazinės pensijos. Asmenims, nurodytiems šio straipsnio 3 dalyje ir 4 dalies 4 punkte, kompensacija gali būti mokama j […]
8. Asmenims, išskyrus nurodytuosius šio straipsnio 3 dalyje ir 4 dalies 4 punkte, turintiems teisę gauti visą kompensaciją arba jos dalį, kol jiems sukaks šio įstatymo nu […]
9. Kreiptis dėl kompensacijos paskyrimo ir mokėjimo galima bet kuriuo metu iki teisės gauti kompensaciją atsiradimo dienos, nustatytos šio straipsnio 8 dalyje, arba bet k […]
10. Kompensacijos asmenims, dirbusiems ypatingomis sąlygomis ne Lietuvos Respublikoje, skiriamos ir mokamos, jei ypatingomis sąlygomis šie asmenys dirbo valstybėse, su ku […]
11. Darbo laikas kompensacijai už ypatingas darbo sąlygas gauti apskaičiuojamas pagal faktinę darbo ypatingomis sąlygomis trukmę. Darbo laiko kompensacijoms už ypatingas  […]
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
RESPUBLIKOS PREZIDENTAS ALGIRDAS BRAZAUSKAS
Lietuvos Respublikos
socialinio draudimo
pensijų įstatymo
1 priedas
ĮGYVENDINAMI EUROPOS SĄJUNGOS TEISĖS AKTAI
1. 2009 m. gegužės 25 d. Tarybos direktyva 2009/50/EB dėl trečiųjų šalių piliečių atvykimo ir apsigyvenimo sąlygų siekiant dirbti aukštos kvalifikacijos darbą (OL 2009 L  […]
2. 2011 m. gruodžio 13 d. Europos Parlamento ir Tarybos direktyva 2011/98/ES dėl vienos prašymų išduoti vieną leidimą trečiųjų šalių piliečiams gyventi ir dirbti valstybė […]
Lietuvos Respublikos
socialinio draudimo
pensijų įstatymo
2 priedas
LAIKOTARPIAI, PRILYGINAMI STAŽUI
>>> 1. Asmens stažui prilyginami iki Valstybinio socialinio draudimo įstatymo įsigaliojimo, t. y. iki 1991 m. birželio 1 d., buvę šie laikotarpiai:
1.1. visas darbininkų ir tarnautojų darbo laikas, taip pat kolūkio narių darbo kolūkyje laikas bei Socialinio draudimo pensijų skyrimo ir mokėjimo nuostatuose nurodytų ki […]
1.2. rašytojų sąjungos, dailininkų sąjungos, kompozitorių sąjungos, kinematografininkų sąjungos narių ir kitų kūrybinių darbuotojų, kurie nebuvo šių kūrybinių sąjungų nar […]
1.3. tarnybos sukarintoje apsaugoje, specialaus ryšio institucijose ir specialiose gelbėjimo dalyse laikas, neatsižvelgiant į žinybinį pavaldumą ir specialų arba karinį l […]
2. Asmens stažui prilyginami iki 1994 m. gruodžio 31 d. buvę šie laikotarpiai:
2.1. asmenų, apdraustų valstybiniu socialiniu draudimu pagal Valstybinio socialinio draudimo įstatymą, valstybinio socialinio draudimo laikotarpiai;
2.2. asmenų, savanoriškai apsidraudusių valstybiniu savanoriškuoju pensijų draudimu valstybinio socialinio draudimo įstaigose, draudimo įmokų mokėjimo laikas;
2.3. apdraustų (dirbančių) asmenų, nurodytų šio priedo 2.1 papunktyje, socialinio draudimo ligos (laikinojo nedarbingumo), motinystės (nėštumo ir gimdymo) ir vaiko prieži […]
2.4. mokymosi laikas aspirantūroje, doktorantūroje, klinikinėje ordinatūroje (rezidentūroje) ir internatūroje;
>>> 2.5. faktinis karinės, pasienio ir vidaus reikalų tarnybos laikas (išskyrus tarnybą naikintojų ir liaudies gynėjų būriuose ir batalionuose), būtinosios karinės tarnybos sovietinėje armijoje laikas, taip pat operatyvinės veiklos slaptųjų dalyvių, su kuriais buvo sudarytos rašytinės slapto bendradarbiavimo sutartys, slapto bendradarbiavimo laikotarpiai, kuriais pagal šias sutartis buvo mokamas atlygis (išskyrus bendradarbiavimą su institucijomis, kurios Lietuvos Respublikos Vyriausybės nutarimu yra pripažintos 1939–1990 metų okupacijų represinėmis struktūromis ir tarnybomis), su sąlyga, kad šie asmenys ir po 1990 m. kovo 11 d. tęsė bendradarbiavimą su Lietuvos Respublikos operatyvinės veiklos (kriminalinės žvalgybos) subjektais (remiantis tai patvirtinančiais pastarųjų subjektų (jų teisių ir pareigų perėmėjų) dokumentais ar jų pateiktais duomenimis). Į faktinį karinės, pasienio ir vidaus reikalų tarnybos laiką neįskaitomas laikas, kuriuo šie asmenys buvo aukštųjų ir (ar) specialiųjų vidaus reikalų, saugumo, karo ir kitų mokyklų kursantais, klausytojais. Tarnybos SSRS ginkluotosiose pajėgose, pasienio ir vidaus reikalų tarnybose laikas stažui prilyginamas iki 1990 m. kovo 11 d.;
2.6. perėjusių tarnauti Lietuvos Respublikai SSRS valstybės saugumo pareigūnų tarnybos laikotarpiai. Į šį tarnybos laiką neįskaitomas laikas, kuriuo šie asmenys buvo aukš […]
2.7. reabilituotų politinių kalinių ir tremtinių (gimusių tremtyje ir kartu su jais buvusių nepilnamečių vaikų) kalinimo ir tremties faktinis laikas, jei šis laikas neįsk […]
2.8. asmenų, išvežtų Antrojo pasaulinio karo metais priverstiniams darbams už buvusios SSRS teritorijos ribų, darbo laikas, taip pat buvimo getuose, koncentracijos ar kit […]
2.9. ginkluoto pasipriešinimo (rezistencijos) dalyvių – karių savanorių faktinis laikas, išbūtas laisvės kovotojų struktūrose, jei šis laikas neįskaitytas kitaip;
2.10. valstybinių socialinio draudimo invalidumo pensijų gavimo laikas;
2.11. motinoms – vaikų invalidų, nesukakusių 16 metų, auginimo ir slaugos namuose laikas;
2.12. šeimos nariams – I grupės invalido slaugos namuose laikas;
2.13. būtinosios karo tarnybos Lietuvos kariuomenėje, Lietuvos Respublikos vidaus reikalų ministerijos vidaus tarnybos daliniuose ir Valstybės sienos apsaugos tarnyboje l […]
2.14. visų tradicinių Lietuvoje bažnyčių ir religinių organizacijų dvasininkų tarnybos laikas.
3. Asmens stažui taip pat prilyginami iki šio įstatymo įsigaliojimo buvę laikotarpiai, kuriais asmuo pagal galiojusius įstatymus buvo draustas pagrindinei pensijos daliai […]
4. Šiame priede išvardyti laikotarpiai į stažą įskaitomi Socialinio draudimo pensijų skyrimo ir mokėjimo nuostatuose nustatyta tvarka ir tik tuo atveju, jei už juos asmuo […]
5. Šio įstatymo 3 straipsnio 2 dalyje ir 42 straipsnio 1 dalyje nurodytiems asmenims į stažą įskaitomi tik tie šiame priede išvardyti laikotarpiai, kuriais šie asmenys di […]
Lietuvos Respublikos
socialinio draudimo pensijų įstatymo
3 priedas
NETEKTO DALYVUMO LYGIO DAUGIKLIŲ DYDŽIAI
Netekto dalyvumo lygis, procentais
Daugiklis
45
0,500
50
0,625
55
0,750
60
0,875
65
1,000
70
1,071
75
1,143
80
1,214
85
1,286
90
1,357
95
1,429
100
1,500
_____________________
Priedo pakeitimai:
Lietuvos Respublikos
socialinio draudimo
pensijų įstatymo
4 priedas
METŲ KAUPIMO DALYVIO DAUGIKLIŲ DYDŽIAI
Metai
Draudžiamosios pajamos
Kaupimo dalyvių daugiklis
1994
334,6 Lt
1995
427 Lt
1996
538 Lt
1997
694 Lt
1998
845 Lt
1999
886 Lt
2000
886 Lt
2001
886 Lt
2002
886 Lt
2003
894 Lt
2004
931 Lt
0,7619
2005
1 037 Lt
0,6698
2006
1 148 Lt
0,5714
2007
1 344 Lt
0,4444
2008
1 445 Lt
0,4086
2009
1 488 Lt
0,7312
2010
1 488 Lt
0,7849
2011
1 488 Lt
0,7849
2012
1 488 Lt
0,8387
2013
1 488 Lt
0,7312
2014
1 488 Lt
0,7849
2015
431 Eur
0,7849
2016
445 Eur
0,7849
Lietuvos Respublikos
socialinio draudimo
pensijų įstatymo
5 priedas
BŪTINASIS STAŽAS SENATVĖS PENSIJAI
Metai
Vyrų būtinasis stažas
Moterų būtinasis stažas
1994
25
20
1995
26
21
1996
27
22
1997
28
23
1998
29
24
1999
30
25
2000
30
26
2001
30
27
2002
30
28
2003
30
29
2004
30
2005
30
2006
30
2007
30
2008
30
2009
30
2010
30
2011
30
2012
30
2013
30
2014
30
2015
30
2016
30
2017
30
2018
30,5
2019
31
2020
31,5
2021
32
2022
32,5
2023
33
2024
33,5
2025
34
2026
34,5
2027
35
Lietuvos Respublikos
socialinio draudimo
pensijų įstatymo
6 priedas
MINIMALUSIS IR BŪTINASIS STAŽAS SOCIALINIO DRAUDIMO NEGALIOS PENSIJAI
Amžius
Minimalusis stažas
Būtinasis stažas
21
2 mėn.
1 metai
22
4 mėn.
1 metai
23
6 mėn.
1 metai
24
8 mėn.
1 metai 4 mėn.
25
10 mėn.
1 metai 8 mėn.
26
1 metai
2 metai
27
1 metai 2 mėn.
2 metai 4 mėn.
28
1 metai 4 mėn.
2 metai 8 mėn.
29
1 metai 6 mėn.
3 metai
30
1 metai 8 mėn.
3 metai 6 mėn.
31
1 metai 10 mėn.
4 metai
32
2 metai
4 metai 6 mėn.
33
2 metai 2 mėn.
5 metai
34
2 metai 4 mėn.
5 metai 8 mėn.
35
2 metai 6 mėn.
6 metai 4 mėn.
36
3 metai
7 metai
37
3 metai 6 mėn.
7 metai 8 mėn.
38
4 metai
8 metai 4 mėn.
39
4 metai 6 mėn.
9 metai
40
5 metai
10 metų
41
5 metai 6 mėn.
11 metų
42
6 metai
12 metų
43
6 metai 6 mėn.
13 metų
44
7 metai
14 metų
45
7 metai 6 mėn.
15 metų
46
8 metai
16 metų
47
8 metai 6 mėn.
17 metų
48
9 metai
18 metų
49
9 metai 6 mėn.
19 metų
50
10 metų
20 metų
51
10 metų 6 mėn.
21 metai
52
11 metų
22 metai
53
11 metų 6 mėn.
23 metai
54
12 metų
24 metai
55
12 metų 6 mėn.
25 metai
56
13 metų
26 metai
57
13 metų 6 mėn.
27 metai
58
14 metų
28 metai
59
14 metų 6 mėn.
29 metai
60
15 metų
30 metų
61
15 metų
31 metai
62
15 metų
32 metai
63
15 metų
33 metai
64
15 metų
34 metai
65
15 metų
35 metai
Pakeistas priedo pavadinimas:
Lietuvos Respublikos socialinio
draudimo pensijų įstatymo
7 priedas
SENATVĖS PENSIJOS AMŽIAUS LENTELĖ
I SKYRIUS
Vyrai
Metai
Pensinis amžius
Gimimo data
2012
62 metai 8 mėn.
1949 m. liepos 1 d. – 1950 m. balandžio 30 d.
2013
62 metai 10 mėn.
1950 m. gegužės 1 d. – 1951 m. vasario 28 d.
2014
63 metai
1951 m. kovo 1 d. – 1951 m. gruodžio 31 d.
2015
63 metai 2 mėn.
1952 m. sausio 1 d. – 1952 m. spalio 31 d.
2016
63 metai 4 mėn.
1952 m. lapkričio 1 d. – 1953 m. rugpjūčio 31 d.
2017
63 metai 6 mėn.
1953 m. rugsėjo 1 d. – 1954 m. birželio 30 d.
2018
63 metai 8 mėn.
1954 m. liepos 1 d. – 1955 m. balandžio 30 d.
2019
63 metai 10 mėn.
1955 m. gegužės 1 d. – 1956 m. vasario 28 d.
2020
64 metai
1956 m. kovo 1 d. – 1956 m. gruodžio 31 d.
2021
64 metai 2 mėn.
1957 m. sausio 1 d. – 1957 m. spalio 31 d.
2022
64 metai 4 mėn.
1957 m. lapkričio 1 d. – 1958 m. rugpjūčio 31 d.
2023
64 metai 6 mėn.
1958 m. rugsėjo 1 d. – 1959 m. birželio 30 d.
2024
64 metai 8 mėn.
1959 m. liepos 1 d. – 1960 m. balandžio 30 d.
2025
64 metai 10 mėn.
1960 m. gegužės 1 d. – 1961 m. vasario 28 d.
2026
65 metai
1961 m. kovo 1 d. ir vėliau
II SKYRIUS
Moterys
Metai
Pensinis amžius
Gimimo data
2012
60 metų 4 mėn.
1952 m. sausio 1 d. – 1952 m. rugpjūčio 31 d.
2013
60 metų 8 mėn.
1952 m. rugsėjo 1 d. – 1953 m. balandžio 30 d.
2014
61 metai
1953 m. gegužės 1 d. – 1953 m. gruodžio 31 d.
2015
61 metai 4 mėn.
1954 m. sausio 1 d. – 1954 m. rugpjūčio 31 d.
2016
61 metai 8 mėn.
1954 m. rugsėjo 1 d. – 1955 m. balandžio 30 d.
2017
62 metai
1955 m. gegužės 1 d. – 1955 m. gruodžio 31 d.
2018
62 metai 4 mėn.
1956 m. sausio 1 d. – 1956 m. rugpjūčio 31 d.
2019
62 metai 8 mėn.
1956 m. rugsėjo 1 d. – 1957 m. balandžio 30 d.
2020
63 metai
1957 m. gegužės 1 d. – 1957 m. gruodžio 31 d.
2021
63 metai 4 mėn.
1958 m. sausio 1 d. – 1958 m. rugpjūčio 31 d.
2022
63 metai 8 mėn.
1958 m. rugsėjo 1 d. – 1959 m. balandžio 30 d.
2023
64 metai
1959 m. gegužės 1 d. – 1959 m. gruodžio 31 d.
2024
64 metai 4 mėn.
1960 m. sausio 1 d. – 1960 m. rugpjūčio 31 d.
2025
64 metai 8 mėn.
1960 m. rugsėjo 1 d. – 1961 m. balandžio 30 d.
2026
65 metai
1961 m. gegužės 1 d. ir vėliau“
Papildyta priedu:
Pakeitimai:
1.
Lietuvos Respublikos Seimas, Įstatymas
Nr.I-724, 94.12.21, Žin., 1994, Nr.101-2017
DĖL LIETUVOS RESPUBLIKOS VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO PAKEITIMO IR PAPILDYMO
2.
Lietuvos Respublikos Seimas, Įstatymas
Nr.I-860, 95 04 20, Žin., 1995, Nr.35-860
DĖL LIETUVOS RESPUBLIKOS VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO PAPILDYMO
3.
Lietuvos Respublikos Seimas, Įstatymas
Nr.I-1011, 95 07 04, Žin., 1995, Nr.59-1475
DĖL LIETUVOS RESPUBLIKOS VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO PAPILDYMO
4.
Lietuvos Respublikos Seimas, Įstatymas
Nr.I-1052, 95 09 28, Žin., 1995, Nr.84-1901
DĖL LIETUVOS RESPUBLIKOS VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO PAKEITIMO IR PAPILDYMO
5.
Lietuvos Respublikos Seimas, Įstatymas
LIETUVOS RESPUBLIKOS VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO 15, 38, 56 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO ĮSTATYMAS
Šis įstatymas įsigalioja nuo 1997 m. sausio 1 d.
6.
Lietuvos Respublikos Seimas, Įstatymas
LIETUVOS RESPUBLIKOS VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO 33, 34, 36, 45 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO 45(1) STRAIPSNIU ĮSTATYMAS
Šis įstatymas įsigalioja nuo 1997 m. liepos 1 d.
7.
Lietuvos Respublikos Seimas, Įstatymas
LIETUVOS RESPUBLIKOS VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO 52 STRAIPSNIO PAPILDYMO ĮSTATYMAS
Šis įstatymas įsigalioja nuo 1998 m. kovo 1 d.
8.
Lietuvos Respublikos Seimas, Įstatymas
LIETUVOS RESPUBLIKOS VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO 49 IR 52 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Šis įstatymas įsigalioja nuo 1999 m. sausio 1 d.
9.
Lietuvos Respublikos Seimas, Įstatymas
LIETUVOS RESPUBLIKOS VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO 2, 6, 8, 27, 28, 29, 30, 32, 34, 36, 40, 45, 46, 47, 52, 56 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO ĮSTATY […]
Šis įstatymas įsigalioja nuo 1999 m. sausio 1 d.
Pastaba. Iki šio įstatymo įsigaliojimo paskirtos valstybinės socialinio draudimo invalidumo, našlių ir našlaičių pensijos bei kompensacijos už ypatingas darbo sąlygas per […]
Pastaba. Tais atvejais, kai perskaičiavus valstybinę socialinio draudimo pensiją pagal šio įstatymo nuostatas jos dydis, palyginti su ankstesniu dydžiu, sumažėja, pensini […]
10.
Lietuvos Respublikos Seimas, Įstatymas
LIETUVOS RESPUBLIKOS VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO 2, 6, 8, 27, 28, 29, 30, 32, 34, 36, 40, 45, 46, 47, 52, 56 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO ĮSTATY […]
11.
Lietuvos Respublikos Seimas, Įstatymas
LIETUVOS RESPUBLIKOS VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO 2, 7, 12, 14, 17, 24, 26, 27, 28, 39, 40, 42, 43, 45, 49, 51 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO ĮSTAT […]
Šis įstatymas įsigalioja nuo 2000 m. sausio l d.
12.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO 2, 5, 6, 8, 10, 13, 14, 45, 52 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO BEI VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO 2,  […]
Šiuo įstatymu pakeisti ir papildyti Lietuvos Respublikos valstybinių socialinio draudimo pensijų įstatymo 2 straipsnio 1 dalies 3, 9, 13 punktai, 14 straipsnio 2 ir 4 dal […]
13.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO 44 STRAIPSNIO PAKEITIMO BEI 31 STRAIPSNIO PRIPAŽINIMO NETEKUSIU GALIOS ĮSTATYMAS
Šis įstatymas įsigalioja nuo 2000 m. sausio l d.
14.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO 2, 45 STRAIPSNIŲ PAPILDYMO ĮSTATYMAS
Šis įstatymas įsigalioja nuo 2000 m. birželio 1 d.
15.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO 14 STRAIPSNIO PAKEITIMO IR PAPILDYMO ĮSTATYMAS
16.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO 56 STRAIPSNIO PAKEITIMO IR PAPILDYMO ĮSTATYMAS
17.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO 2 STRAIPSNIO PAPILDYMO ĮSTATYMAS
Šis įstatymas įsigalioja nuo 2000 m. lapkričio 1 d.
18.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO 18, 55 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO ĮSTATYMAS
Šis įstatymas įsigalioja nuo 2001 m. sausio 1 d.
Iki šio įstatymo įsigaliojimo paskirtos valstybinės socialinio draudimo invalidumo, našlių ir našlaičių pensijos, kurias apskaičiuojant buvo taikytos Valstybinių socialin […]
19.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO 23 IR 32 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Šis įstatymas įsigalioja nuo 2001 m. sausio 1 d.
20.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO 23 IR 32 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Šis įstatymas įsigalioja nuo 2001 m. liepos 1 d.
21.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO 56 STRAIPSNIO PAKEITIMO ĮSTATYMAS
22.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO 2, 6, 8, 9, 13, 14, 15, 21, 54 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO ĮSTATYMAS
23.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO 36, 45(1) STRAIPSNIŲ PAKEITIMO IR PAPILDYMO ĮSTATYMAS
Šis Įstatymas įsigalioja nuo 2002 m. gegužės 1 d.
24.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO 1 STRAIPSNIO PAPILDYMO ĮSTATYMAS
25.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO 2, 10, 28, 29, 34, 35, 38, 39, 40, 45, 49, 54, 56 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO BEI ĮSTATYMO PAPILDYMO 55(1), 55(2),  […]
Šis Įstatymas, išskyrus 1 straipsnio 4 dalies nuostatas dėl Valstybinių socialinio draudimo pensijų įstatymo 2 straipsnio 1 dalies 12 punkto pakeitimo, įsigalioja nuo 200 […]
Šio Įstatymo 1 straipsnio 4 dalies nuostatos dėl Valstybinių socialinio draudimo pensijų įstatymo 2 straipsnio 1 dalies 12 punkto pakeitimo įsigalioja nuo 2004 m. sausio  […]
Šio Įstatymo atitaisymas skelbtas: Žin., 2003, Nr. 24 (2003-03-07)
26.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO, VALSTYBINIO SOCIALINIO DRAUDIMO ĮSTATYMO, LIGOS IR MOTINYSTĖS SOCIALINIO DRAUDIMO ĮSTATYMO, NELAIMINGŲ ATSITIKIMŲ DARBE  […]
Šis Įstatymas įsigalioja nuo 2003 m. sausio 1 d.
27.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO 24 STRAIPSNIO PAKEITIMO, 23 IR 32 STRAIPSNIŲ PRIPAŽINIMO NETEKUSIAIS GALIOS ĮSTATYMAS
Šio Įstatymo 3 straipsnio nuostatos taikomos nuo 2003 m. sausio 1 d.
28.
Lietuvos Respublikos Seimas, Įstatymas
PILIETYBĖS ĮSTATYMO ĮGYVENDINIMO ĮSTATYMO, VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO, ŠALPOS (SOCIALINIŲ) PENSIJŲ ĮSTATYMO, MOKSLININKŲ VALSTYBINIŲ PENSIJŲ LAIKINO […]
Šis Įstatymas, išskyrus šio Įstatymo šeštojo skirsnio 2 straipsnį, įsigalioja nuo 2003 m. kovo 1 d.
29.
Lietuvos Respublikos Seimas, Įstatymas
PENSIJŲ SISTEMOS REFORMOS ĮSTATYMO, VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO, DRAUDIMO ĮSTATYMO, PRIDĖTINĖS VERTĖS MOKESČIO ĮSTATYMO, GYVENTOJŲ PAJAMŲ MOKESČIO ĮS […]
30.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO IR VALSTYBINIO SOCIALINIO DRAUDIMO ĮSTATYMO PAKEITIMO ĮSTATYMAS
Šis Įstatymas įsigalioja nuo 2003 m. spalio 1 d.
31.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO 2, 8 IR 10 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Šis Įstatymas įsigalioja nuo 2004 m. sausio 1 d.
32.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO 3, 4, 5, 24, 39, 56 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO BEI ĮSTATYMO PAPILDYMO 21(1), 29(1), 36(1) STRAIPSNIAIS ĮSTATYMAS
Šis Įstatymas įsigalioja nuo 2004 m. liepos 1 d.
33.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO 9, 16, 28, 35, 36, 40, 43, 45, 49, 50, 54 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO BEI ĮSTATYMO PAPILDYMO 55(6) STRAIPSNIU IR VI […]
Šis Įstatymas įsigalioja nuo 2004 m. kovo 1 d.
Įsigaliojus šiam Įstatymui, valstybinės socialinio draudimo pensijos, paskirtos iki jo įsigaliojimo, perskaičiuojamos (skiriamos iš naujo) pagal šio Įstatymo nuostatas, j […]
Valstybinio socialinio draudimo fondo valdybos teritoriniai skyriai privalo pradėti mokėti pagal Valstybinių socialinio draudimo pensijų įstatymo 57–59 straipsnių nuostat […]
Institucijos, skiriančios ir mokančios Lietuvos Respublikos valstybines pensijas bei pensijų išmokas, privalo teikti Valstybinio socialinio draudimo fondo valdybai pagal  […]
34.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO 45 STRAIPSNIO PAKEITIMO ĮSTATYMAS
Šio Įstatymo 1 straipsnyje išdėstytos 45 straipsnio 4 dalies nuostatos pradedamos taikyti nuo Lietuvos Respublikos Konstitucinio Teismo 2003 m. gruodžio 3 d. nutarimo (Ži […]
35.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO, VALSTYBINIŲ ŠALPOS IŠMOKŲ ĮSTATYMO, MOKSLININKŲ VALSTYBINIŲ PENSIJŲ LAIKINOJO ĮSTATYMO, VALSTYBINIŲ PENSIJŲ ĮSTATYMO, VA […]
36.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO 52 STRAIPSNIO PAKEITIMO ĮSTATYMAS
Šis Įstatymas įsigalioja nuo 2005 m. sausio 1 d.
37.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO, VALSTYBINIŲ SOCIALINIO DRAUDIMO SENATVĖS PENSIJŲ IŠANKSTINIO MOKĖJIMO ĮSTATYMO, VALSTYBINIŲ ŠALPOS IŠMOKŲ ĮSTATYMO PAKEI […]
Šis įstatymas, išskyrus pirmojo skirsnio 5 straipsnį ir šio skirsnio 2 straipsnį, įsigalioja nuo 2005 m. sausio 1 d.
38.
Lietuvos Respublikos Seimas, Įstatymas
NELAIMINGŲ ATSITIKIMŲ DARBE IR PROFESINIŲ LIGŲ SOCIALINIO DRAUDIMO ĮSTATYMO, ŽALOS ATLYGINIMO DĖL NELAIMINGŲ ATSITIKIMŲ DARBE AR SUSIRGIMŲ PROFESINE LIGA LAIKINOJO ĮSTATY […]
Šis Įstatymas įsigalioja nuo 2005 m. sausio 1 d.
39.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO 60 STRAIPSNIO PAKEITIMO IR ĮSTATYMO PAPILDYMO 61 STRAIPSNIU ĮSTATYMAS
40.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO PAKEITIMO ĮSTATYMAS
Nauja įstatymo redakcija
Šis įstatymas įsigalioja nuo 2005 m. liepos 1 d.
Asmenims, kurie iki 2005 m. liepos 1 d. įgijo teisę gauti valstybines socialinio draudimo invalidumo pensijas, tačiau dėl jų paskyrimo kreipėsi per 12 mėnesių nuo nurodyt […]
Asmenims, kuriems vietoj valstybinės socialinio draudimo I invalidumo grupės pensijos arba valstybinės socialinio draudimo netekto darbingumo pensijos, paskirtos netekus  […]
41.
Lietuvos Respublikos Seimas, Įstatymas
DIPLOMATINĖS TARNYBOS ĮSTATYMO, VALSTYBINIO SOCIALINIO DRAUDIMO ĮSTATYMO, VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO IR NEDARBO SOCIALINIO DRAUDIMO ĮSTATYMO PAKEITI […]
Šis įstatymas įsigalioja nuo 2006 m. sausio 1 d.
42.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIO SOCIALINIO DRAUDIMO ĮSTATYMO, VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO IR NEDARBO SOCIALINIO DRAUDIMO ĮSTATYMO PAKEITIMO ĮSTATYMAS
Šis įstatymas įsigalioja nuo 2006 m. birželio 1 d.
43.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO 2, 6, 8 IR 14 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Valstybinių socialinio draudimo pensijų įstatymo 8 straipsnio 2 dalies pakeitimas įsigalioja nuo 2006 m. liepos 1 d., 2 straipsnio 1 dalies 10 punkto pakeitimas, 6 straip […]
Šio įstatymo pakeitimas:
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO 2, 6, 8 IR 14 STRAIPSNIŲ PAKEITIMO ĮSTATYMO 1, 2, 4 STRAIPSNIŲ PRIPAŽINIMO NEGALIOJANČIAIS IR 3, 5 STRAIPSNIŲ PAKEITIMO Į […]
44.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO 9, 19 IR 56 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Įstatymas įsigalioja nuo 2007 m. sausio 1 d.
45.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO IR VALSTYBINIŲ SOCIALINIO DRAUDIMO SENATVĖS PENSIJŲ IŠANKSTINIO MOKĖJIMO ĮSTATYMO PAKEITIMO IR PAPILDYMO ĮSTATYMAS
Šis įstatymas įsigalioja nuo 2007 m. sausio 1 d.
Iki šio įstatymo įsigaliojimo paskirtos valstybinės socialinio draudimo našlių pensijos (toliau – našlių pensijos) ir valstybinės socialinio draudimo našlaičių pensijos ( […]
Jeigu iki 2007 m. sausio 1 d. paskirtos našlių pensijos dydis viršija našlių pensijos bazinį dydį, ši pensija mokama 2006 m. gruodžio mėnesio dydžio, jo neindeksuojant ir […]
Jeigu asmuo įgijo teisę gauti našlių ar našlaičių pensiją iki šio įstatymo įsigaliojimo, tačiau dėl jos paskyrimo kreipėsi įstatymui įsigaliojus, bet ne vėliau kaip iki 2 […]
Našlei ar našliui, kurių sutuoktiniai mirė iki šio įstatymo įsigaliojimo ir kuriems sutuoktinio mirties dieną iki senatvės pensijos amžiaus sukakties buvo likę 5 ar mažia […]
Našlių pensijos, paskirtos iki šio įstatymo įsigaliojimo našlei ar našliui, faktiniam sutuoktiniui, asmeniui, teisės aktų nustatyta tvarka pripažintam globėju ar rūpintoj […]
Šio straipsnio 5 dalyje nurodytos našlių ir našlaičių pensijos, paskirtos iki šio įstatymo įsigaliojimo galiojusių dydžių, mokamos tol, kol baigiasi našlių pensijų mokėji […]
Našlės ar našlio, faktinio sutuoktinio, globėjo ar rūpintojo prašymu vietoj šio straipsnio 5 dalyje nurodytų kartu mokamų našlių ir našlaičių pensijų, mirusiojo vaikams ( […]
Mirusiojo posūniams ir podukroms, kuriems našlaičių pensijos paskirtos iki šio įstatymo įsigaliojimo, šios pensijos mokamos tokiomis pat sąlygomis, dydžiais ir tvarka kai […]
Jeigu našlių pensijos gavėjas, įgijęs teisę į šią pensiją iki šio įstatymo įsigaliojimo, iki 2007 m. gruodžio 31 d. pateikia papildomus duomenis apie mirusiojo valstybini […]
Valstybinių socialinio draudimo pensijų įstatymo 36 straipsnyje nurodytas valstybinės socialinio draudimo našlių pensijos bazinis dydis taikomas tik skiriant ir mokant va […]
Šio įstatymo pirmojo skirsnio 11 straipsnio nuostatos taikomos skiriant valstybines socialinio draudimo senatvės pensijas netekto darbingumo (invalidumo) pensijų gavėjams […]
46.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO 52 STRAIPSNIO PAKEITIMO IR PAPILDYMO ĮSTATYMAS
Pirmą kartą maksimalią valstybinę socialinio draudimo neperskaičiuotą pensiją Vyriausybė tvirtina, kai po šio įstatymo paskelbimo „Valstybės žiniose“ pirmą kartą tvirtina […]
47.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO 46 STRAIPSNIO PAKEITIMO ĮSTATYMAS
48.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO 5, 6, 32, 39, 42, 46, 52, 64 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO BEI ĮSTATYMO PAPILDYMO 24(1), 42(1), 53(1), 66(1) STRAIPSN […]
Šis įstatymas, išskyrus 14 straipsnį, įsigalioja nuo 2007 m. liepos 1 d.
Valstybinio socialinio draudimo fondo valdybos prie Socialinės apsaugos ir darbo ministerijos teritoriniai skyriai ir Užsienio išmokų tarnyba ne vėliau kaip iki 2007 m. g […]
Jeigu valstybinė socialinio draudimo pensija buvo paskirta pirmą kartą ar iš naujo arba perskaičiuota 2007 m. sausio 1 d. – birželio 30 d. laikotarpiu ar skiriama arba pe […]
49.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO 23, 32, 42 IR 52 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Šis įstatymas įsigalioja 2008 m. sausio 1 d.
Įsigaliojus šiam įstatymui, pagal naujas Valstybinių socialinio draudimo pensijų įstatymo 23 straipsnio, 32 straipsnio 2 dalies, 52 straipsnio 1 ir 2 dalių nuostatas padi […]
50.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO 2, 6, 8, 14, 17, 32, 34, 35, 43 IR 44 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Šis įstatymas įsigalioja 2008 m. sausio 1 d.
51.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO 5, 15, 19, 24, 28, 33, 40, 42, 53, 56, 59, 65 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO ĮSTATYMAS
Šio įstatymo 1, 5, 6, 7, 8, 9, 14 straipsniai ir 15 straipsnio 1 dalis įsigalioja 2009 m. sausio 1 d.
Šis įstatymas ir jo įsigaliojimas keistas:
51.1.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO 5, 15, 19, 24, 28, 33, 40, 42, 53, 56, 59, 65 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO ĮSTATYMO 13, 14, 15 STRAIPSNIŲ PAKEITIMO  […]
51.2.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO 5, 15, 19, 24, 28, 33, 40, 42, 53, 56, 59, 65 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO ĮSTATYMO 13, 14 IR 15 STRAIPSNIŲ PAKEITIM […]
51.3.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO 5, 15, 19, 24, 28, 33, 40, 42, 53, 56, 59, 65 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO ĮSTATYMO 13, 14, 15 STRAIPSNIŲ PAKEITIMO  […]
Šio įstatymo 10 straipsnyje išdėstyto Valstybinių socialinio draudimo pensijų įstatymo 56 straipsnio 2, 4, 5, 6 ir 7 dalių nuostatos taikomos skiriant valstybines sociali […]
51.4.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO 5, 15, 19, 24, 28, 33, 40, 42, 53, 56, 59, 65 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO ĮSTATYMO 2, 3, 4, 10, 11, 12, 14 STRAIPSN […]
52.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO 2 STRAIPSNIO PAKEITIMO ĮSTATYMAS
Šis įstatymas įsigalioja 2009 m. sausio 1 d.
53.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO 2, 6, 8, 14, 19, 56 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Šis įstatymas įsigalioja 2009 m. sausio 1 d.
54.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO 8 IR 14 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Šio įstatymo nuostatos taikomos nuo 2009 m. sausio 1 d.
55.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO 17 STRAIPSNIO PAKEITIMO ĮSTATYMAS
Šio įstatymo nuostatos taikomos nuo 2009 m. sausio 1 d.
56.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO 14, 38, 39, 40, 41, 52 IR 53 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Šis įstatymas, išskyrus 2 straipsnį ir šio straipsnio 3 dalį, įsigalioja 2010 m. sausio 1 d.
Šio įstatymo 2 straipsnis įsigalioja 2011 m. sausio 1 d.
Šio įstatymo 5 straipsnyje išdėstytos Valstybinių socialinio draudimo pensijų įstatymo 41 straipsnio 5 dalies nuostatos taikomos išmokant valstybines socialinio draudimo  […]
57.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO 14 STRAIPSNIO PAKEITIMO ĮSTATYMAS
58.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO 2, 6, 8, 14, 54, 55 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO ĮSTATYMAS
Šis įstatymas, išskyrus 8 straipsnį, įsigalioja 2010 m. rugpjūčio 1 d.
59.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO 21, 25, 33, 56, 57, 67 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO ĮSTATYMAS
Šis įstatymas, išskyrus 4 ir 7 straipsnius, įsigalioja 2012 m. sausio 1 d.
60.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO 2 STRAIPSNIO PAKEITIMO ĮSTATYMAS
Šis įstatymas įsigalioja 2011 m. rugsėjo 1 d.
61.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO 30 STRAIPSNIO PAPILDYMO ĮSTATYMAS
62.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO 38 STRAIPSNIO PAKEITIMO ĮSTATYMAS
Šis įstatymas, išskyrus šio straipsnio 2 dalį, įsigalioja po vieno mėnesio nuo paskelbimo leidinyje „Valstybės žinios“ dienos, t. y. nuo 2011-12-30.
63.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO 56 STRAIPSNIO PAKEITIMO ĮSTATYMAS
64.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO 1, 2, 8, 43, 54 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO BEI ĮSTATYMO PAPILDYMO 1(1) STRAIPSNIU IR PRIEDU ĮSTATYMAS
Šis įstatymas, išskyrus šio straipsnio 2 dalį, įsigalioja po vieno mėnesio nuo paskelbimo leidinyje „Valstybės žinios“ dienos, t. y. nuo 2012-08-11.
65.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO 2 STRAIPSNIO PAKEITIMO ĮSTATYMAS
Šis įstatymas, išskyrus šio straipsnio 2 dalį, įsigalioja 2012 m. rugsėjo 1 d.
66.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO 2 STRAIPSNIO PAKEITIMO ĮSTATYMAS
Šis įstatymas įsigalioja 2013-01-01.
67.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO 45 STRAIPSNIO PAKEITIMO ĮSTATYMAS
Šis įstatymas, išskyrus šio straipsnio 2 dalį, įsigalioja 2013 m. sausio 1 d.
68.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO 19, 24 IR 56 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Šis įstatymas įsigalioja 2013 m. sausio 1 d.
69.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO 24, 56 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO ĮSTATYMAS
Šis įstatymas įsigalioja po trijų mėnesių nuo šio įstatymo oficialaus paskelbimo dienos.
Pensijų kaupimo dalyviams, kuriems pensijos buvo paskirtos nuo 2013 m. sausio 1 d. iki šio įstatymo įsigaliojimo taikant Valstybinių socialinio draudimo pensijų įstatymo  […]
70.
Lietuvos Respublikos Seimas, Įstatymas
LIETUVOS RESPUBLIKOS VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO 1, 34, 38, 43 STRAIPSNIŲ IR PRIEDO PAKEITIMO IR PAPILDYMO ĮSTATYMAS
Šiuo įstatymu įgyvendinamas Europos Sąjungos teisės aktas, nurodytas šio įstatymo 6 straipsnyje išdėstytame Valstybinių socialinio draudimo pensijų įstatymo priedo 2 punk […]
Asmenims, kuriems iki šio įstatymo įsigaliojimo paskirtosios valstybinės socialinio draudimo našlių ar našlaičių pensijos buvo mokamos pagal Valstybinių socialinio draudi […]
Šis įstatymas, išskyrus šio straipsnio 2 dalį, įsigalioja 2014 m. sausio 1 d.
71.
Lietuvos Respublikos Seimas, Įstatymas
LIETUVOS RESPUBLIKOS VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO NR. I-549 42-1 STRAIPSNIO PAKEITIMO ĮSTATYMAS
Šis įstatymas įsigalioja 2014 m. balandžio 1 d.
Asmenims, kuriems kitos rūšies valstybinės socialinio draudimo pensijos buvo paskirtos iki šio įstatymo įsigaliojimo ir kuriems, pasirinkus gauti anksčiau mokėtą pensiją, […]
Konstitucinio Teismo nutarimai:
1.
Lietuvos Respublikos Konstitucinis Teismas, Nutarimas
2002-11-25, Žin., 2002, Nr. 113-5057 (2002-11-27)
DĖL LIETUVOS RESPUBLIKOS DIPLOMATINĖS TARNYBOS ĮSTATYMO 69 STRAIPSNIO 2 DALIES, LIETUVOS RESPUBLIKOS VALSTYBINIO SOCIALINIO DRAUDIMO ĮSTATYMO 4 STRAIPSNIO (2000 M. KOVO 1 […]
2.
Lietuvos Respublikos Konstitucinis Teismas, Nutarimas
2003-12-03, Žin., 2003, Nr. 115-5221 (2003-12-10)
DĖL LIETUVOS RESPUBLIKOS VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO, LIETUVOS RESPUBLIKOS VALSTYBINIŲ PENSIJŲ ĮSTATYMO, LIETUVOS RESPUBLIKOS ĮSTATYMO "DĖL LIETUVOS  […]
3.
Lietuvos Respublikos Konstitucinis Teismas, Nutarimas
2009-09-02, Žin., 2009, Nr. 106-4434 (2009-09-05)
DĖL LIETUVOS RESPUBLIKOS VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO 30 STRAIPSNIO (2005 M. GEGUŽĖS 19 D. REDAKCIJA), 32 STRAIPSNIO 4 DALIES (2005 M. GEGUŽĖS 19 D. R […]
Pakeitimai:
1.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos valstybinių socialinio draudimo pensijų įstatymo Nr. I-549 36, 52, 58, 59, 60 ir 61 straipsnių pakeitimo įstatymas
2.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos valstybinių socialinio draudimo pensijų įstatymo Nr. I-549 2 straipsnio pakeitimo įstatymas
3.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos valstybinių socialinio draudimo pensijų įstatymo Nr. I-549 1, 34, 43, 54 straipsnių, priedo pakeitimo ir 3 straipsnio pripažinimo netekusiu galios įs […]
4.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos valstybinių socialinio draudimo pensijų įstatymo Nr. I-549 pakeitimo įstatymas
5.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos valstybinių socialinio draudimo pensijų įstatymo Nr. I-549 pakeitimo įstatymo Nr. XII-2512 1 straipsnio pakeitimo įstatymas
6.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos valstybinių socialinio draudimo pensijų įstatymo Nr. I-549 pakeitimo įstatymo Nr. XII-2512 1 ir 3 straipsnių pakeitimo įstatymas
7.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos socialinio draudimo pensijų įstatymo Nr. I-549 11, 12, 45, 46, 47, 48, 53 ir 62 straipsnių pakeitimo įstatymas
8.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos socialinio draudimo pensijų įstatymo Nr. I-549 6, 8, 19, 33, 59 ir 60 straipsnių pakeitimo įstatymas
9.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos socialinio draudimo pensijų įstatymo Nr. I-549 10 straipsnio pakeitimo įstatymas
10.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos socialinio draudimo pensijų įstatymo Nr. I-549 2, 8 ir 40 straipsnių pakeitimo įstatymas
11.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos socialinio draudimo pensijų įstatymo Nr. I-549 8 straipsnio pakeitimo įstatymas
12.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos socialinio draudimo pensijų įstatymo Nr. I-549 38 straipsnio pakeitimo įstatymas
13.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos socialinio draudimo pensijų įstatymo Nr. I-549 10 straipsnio pakeitimo įstatymas
14.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos socialinio draudimo pensijų įstatymo Nr. I-549 23 ir 54 straipsnių pakeitimo įstatymas
15.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos socialinio draudimo pensijų įstatymo Nr. I-549 23 ir 54 straipsnių pakeitimo įstatymo Nr. XIII-3203 pakeitimo įstatymas
16.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos socialinio draudimo pensijų įstatymo Nr. I-549 22 straipsnio pakeitimo įstatymas
17.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos socialinio draudimo pensijų įstatymo Nr. I-549 8 straipsnio pakeitimo įstatymas
18.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos socialinio draudimo pensijų įstatymo Nr. I-549 8 straipsnio pakeitimo įstatymas
19.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos socialinio draudimo pensijų įstatymo Nr. I-549 47 ir 49 straipsnių pakeitimo įstatymas
20.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos socialinio draudimo pensijų įstatymo Nr. I-549 2, 8, 17, 29, 33, 45 ir 49 straipsnių pakeitimo įstatymas
21.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos socialinio draudimo pensijų įstatymo Nr. I-549 2 ir 8 straipsnių pakeitimo įstatymas
22.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos socialinio draudimo pensijų įstatymo Nr. I-549 1, 2, 5, 6, 10, 13, 20, 23, 35, 36, 38, 39, 40, 41, 58, 59 straipsnių, III skyriaus ir Įstatymo 3, 6 p […]
23.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos socialinio draudimo pensijų įstatymo Nr. I-549 58 straipsnio pakeitimo įstatymas
24.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos socialinio draudimo pensijų įstatymo Nr. I-549 11 ir 12 straipsnių pakeitimo įstatymas
25.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos socialinio draudimo pensijų įstatymo Nr. I-549 24 ir 41 straipsnių pakeitimo įstatymas

### x32382e3c565
Tool says: a time limit has passed.
Details: terminas 1991-06-01 ankstesnis už priėmimo datą 1994-07-18 | limit: 1991-06-01, adopted: 1994-07-18
Adopted / register number of the citing law: Lietuvos Respublikos socialinio draudimo pensijų įstatymas

### xf46eb018ebf
Tool says: a time limit has passed.
Details: terminas 1990-03-11 ankstesnis už priėmimo datą 1994-07-18 | limit: 1990-03-11, adopted: 1994-07-18
Adopted / register number of the citing law: Lietuvos Respublikos socialinio draudimo pensijų įstatymas

---

## Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymas
Citing article, whole:
3 straipsnis. Atsinaujinančių energijos išteklių naudojimo plėtros skatinimas
1. Atsinaujinančių energijos išteklių naudojimas skatinamas šio įstatymo ir kitų teisės aktų nustatyta tvarka ir sąlygomis.
2. Atsinaujinančių energijos išteklių naudojimas skatinamas taikant nustatytą paramos schemą, kurią sudaro viena ar kelios skatinimo priemonės. Skatinimo priemonėmis yra laikoma:
1) kainos priedas;
2) sandorio kaina;
3) energijos iš atsinaujinančių išteklių persiuntimas pirmumo teise;
>>> 4) elektros energijos gamintojų atleidimas nuo atsakomybės už pagamintos elektros energijos sukeltą disbalansą skatinimo laikotarpiu šio straipsnio [[4 dalyje]] nustatytomis sąlygomis;
5) parama žemės ūkio produkcijos – biokuro, biodegalų, biotepalų ir bioalyvų gamybos žaliavos – gamybai ir perdirbimui;
6) privalomo atsinaujinančių energijos išteklių naudojimo energijai gaminti ir (ar) privalomo energijos iš atsinaujinančių išteklių vartojimo, taip pat biodegalų naudojimo reikalavimai;
7) parama investicijoms į atsinaujinančius energijos išteklius naudojančias technologijas;
8) kitos įstatymų nustatytos lengvatos.
3. Šio straipsnio 2 dalies 3 punkte nurodyta skatinimo priemonė asmenims, išskyrus atsinaujinančių išteklių energijos bendrijas, taikoma, kai jie šio įstatymo ir jo įgyvendinamųjų teisės aktų nustatyta tvarka įgyja ir turi teisę į šio straipsnio 2 dalies 1 punkte nurodytą skatinimo priemonę. Šio straipsnio 2 dalies 3 punkte nurodyta skatinimo priemonė atsinaujinančių išteklių energijos bendrijoms taikoma Elektros energetikos įstatymo 31 straipsnio 3 dalyje ir 39 straipsnio 3 dalyje nustatyta tvarka.
4. Šio straipsnio 2 dalies 4 punkte nurodyta skatinimo priemonė taikoma elektros energijos gamintojams, kurie šio įstatymo ir jo įgyvendinamųjų teisės aktų nustatyta tvarka įgyja ir turi teisę į šio straipsnio 2 dalies 1 punkte nurodytą skatinimo priemonę ir kurių eksploatuojamos elektrinės įrengtoji galia yra mažesnė kaip:
1) 400 kW;
2) 200 kW, kai gamintojo elektrinė įrengta ir pradedama eksploatuoti po 2026 m. sausio 1 d., nepaisant teisės į šio straipsnio 2 dalies 1 punkte numatytą skatinimo priemonę įgijimo momento.
5. Dėl elektros energijos gamintojų atleidimo nuo atsakomybės už pagamintos elektros energijos sukeltą disbalansą po skatinimo laikotarpio sprendžia Lietuvos Respublikos Vyriausybė, atsižvelgdama į Reglamento (ES) 2019/943 5 straipsnio 2 dalies nuostatas, visiems gamintojams bendrai tam naudodama turimą infrastruktūrą ir įrenginius.
6. Gamintojas, kuriam taikomas fiksuotas tarifas, negali didinti turimos elektrinės įrengtosios galios skatinimo laikotarpiu, jeigu ją padidinus nėra galimybės įrengti atskiro elektros energijos apskaitos prietaiso elektros energijos kiekiui, generuojamam dėl elektrinės įrengtosios galios padidinimo, apskaičiuoti arba iš anksto iki elektrinės įrengtosios galios padidinimo su elektros tinklų operatoriumi, prie kurio valdomų tinklų yra prijungta elektrinė, Vyriausybės įgaliotos institucijos nustatyta tvarka nėra suderintas kitas technologiškai pagrįstas ir teisės aktų reikalavimus atitinkantis apskaitos būdas, leidžiantis tinklų operatoriui atskirai nustatyti elektros energijos kiekį, generuojamą dėl elektrinės įrengtosios galios padidinimo.
7. Skatinimo priemones taikančios institucijos ir įstaigos Valstybinės energetikos reguliavimo tarybos prašymu ir prašyme nustatytais terminais teikia Valstybinei energetikos reguliavimo tarybai informaciją apie atsinaujinančius išteklius naudojantiems įrenginiams, skirtiems elektros energijai savo reikmėms ir ūkio poreikiams gaminti, pritaikytas skatinimo priemones ir jų mastą.
8. Institucijos ir įstaigos, taikančios skatinimo priemones energiją iš atsinaujinančių išteklių gaminančioms technologijoms, prioritetą ir didesnį skatinimą teikia pažangioms energijos iš atsinaujinančių išteklių gamybos technologijoms.
9. Subjektas, nurodytas Energetikos įstatymo 13^1 straipsnyje, iš šio straipsnio 8 dalyje nurodytų institucijų ir įstaigų renka ir kiekvienais metais iki liepos 1 dienos viešai paskelbia informaciją, kokią dalį visų per praėjusius kalendorinius metus, pradedant 2026 metais, naujai įrengtų atsinaujinančių išteklių energijos gamybos pajėgumų sudarė pažangios energijos iš atsinaujinančių išteklių gamybos technologijos, siekiant šio įstatymo 1 straipsnio 5 dalies 5 punkte nurodyto uždavinio.
ANTRASIS SKIRSNIS
VEIKLOS ATSINAUJINANČIŲ IŠTEKLIŲ ENERGETIKOS SEKTORIUJE VALDYMAS

### 83200a533729
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 3 str. 2 d. 4 p. siunčia į 3 str. 4 d., o 3 str. 4 d. ( atsinaujinančių išteklių energetikos įstatymas) siunčia atgal į 3 str. 2 d. 4 p.
Reference: „4 dalyje“ at 3 str. 2 d. 4 p.
The other provision (3 str. 4 d.): Šio straipsnio 2 dalies 4 punkte nurodyta skatinimo priemonė taikoma elektros energijos gamintojams, kurie šio įstatymo ir jo įgyvendinamųjų teisės aktų nustatyta tvarka įgyja ir turi teisę į šio straipsnio 2 dalies 1 punkte nurodytą skatinimo priemonę ir kurių eksploatuojamos elektrinės įrengtoji galia yra mažesnė kaip:
Adopted / register number of the citing law: Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymas
