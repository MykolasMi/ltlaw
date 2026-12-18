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
10 straipsnis. Valstybės kontrolieriaus pavaduotojų ir administracijos vadovo kompetencija
>>> 1. Valstybės kontrolieriaus pavaduotojai:
1) pavaduoja valstybės kontrolierių;
2) koordinuoja ir kontroliuoja valstybinį auditą atliekančių padalinių veiklą;
3) užtikrina valstybinio audito kokybę;
4) atlieka kitus valstybės kontrolieriaus pavedimus.
2. Valstybės kontrolė turi savo administraciją. Jai vadovauja administracijos vadovas. Administracijos vadovas yra pavaldus valstybės kontrolieriui.
3. Administracijos vadovas:
1) koordinuoja ir kontroliuoja valstybės kontrolieriaus priskirtų administravimo ir išteklių valdymo ar kitų padalinių, padedančių įgyvendinti Valstybės kontrolės uždavinius ir vykdančių vidaus administravimą, veiklą, užtikrina, kad optimaliai būtų valdomi ir panaudojami finansiniai, materialiniai, intelektiniai ir informacijos ištekliai;
2) organizuoja ir koordinuoja valstybės kontrolieriaus ir valstybės kontrolieriaus pavaduotojų pavedimų vykdymą, teisės aktų projektų rengimą ir derinimą;
3) organizuoja Valstybės kontrolės administracijos padalinių nuostatų, darbuotojų pareigybių sąrašo, kitų teisės aktų ir valstybės kontrolieriaus, valstybės kontrolieriaus pavaduotojų įsakymų projektų rengimą;
4) valstybės kontrolieriaus pavedimu įstatymų nustatyta tvarka priima į pareigas ir atleidžia iš jų Valstybės kontrolės darbuotojus;
5) atlieka kitus valstybės kontrolieriaus pavedimus.
4. Jeigu administracijos vadovo laikinai nėra, visas arba dalį jo funkcijų valstybės kontrolierius paveda atlikti vienam iš Valstybės kontrolės administracijos padalinių vadovų.
5. Administracijos vadovas, o kai jo laikinai nėra, valstybės kontrolieriaus paskirtas Valstybės kontrolės administracijos padalinio vadovas pagal savo kompetenciją priima potvarkius.

### 9f1a5bd681cd
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos valstybės kontrolierius“, kuri paskutinį teisės aktą registre priėmė 2013-09-09
Register: „Lietuvos Respublikos valstybės kontrolierius“ adopted 10 acts, the first 2002-02-21, the last 2013-09-09.
Adopted / register number of the citing law: Lietuvos Respublikos valstybės kontrolės įstatymas

---

## Lietuvos Respublikos diplomatinės tarnybos įstatymas
Citing article, whole:
65 straipsnis. Asmenys, kuriems išduodami diplomatiniai pasai
1. Užsienio reikalų ministerija diplomatinius pasus išduoda:
1) Respublikos Prezidentui;
2) Seimo nariams;
3) Vyriausybės nariams;
>>> 4) Konstitucinio Teismo pirmininkui;
5) Lietuvos Aukščiausiojo Teismo pirmininkui;
6) Lietuvos Respublikos generaliniam prokurorui;
7) valstybės pripažįstamų tradicinių Lietuvos bažnyčių ir religinių organizacijų aukščiausiesiems hierarchams (Lietuvos katalikų bažnyčios kardinolams ir vyskupams, kitų konfesijų to paties lygio dvasininkams);
8) diplomatams, užsienio reikalų viceministrams, Užsienio reikalų ministerijos kancleriui;
9) asmenims, kuriuos Respublikos Prezidentas, Vyriausybė ar užsienio reikalų ministras siunčia į užsienio valstybes su specialiąja misija;
10) diplomatiniams kurjeriams;
11) specialiesiems atašė, specialiųjų atašė pavaduotojams;
12) kariniam atstovui ir jo pavaduotojams;
13) specialiesiems patarėjams ir jų pavaduotojams;
14) Lietuvos Respublikos piliečiams, išrinktiems Europos Parlamento nariais;
15) profesinės karo tarnybos kariams ir valstybės tarnautojams ginkluotės kontrolės inspektorių funkcijoms užsienio valstybėse atlikti;
16) profesinės karo tarnybos kariams, paskirtiems atlikti karo tarnybą užsienio valstybės ar tarptautinėje karinėje arba gynybos institucijoje, kai dėl diplomatinio paso išdavimo yra pateiktas krašto apsaugos ministro prašymas;
17) buvusiems diplomatams, nutraukusiems diplomato tarnybos sutartį šio įstatymo 92 straipsnio 9 dalyje nurodytu pagrindu ir priimtiems į pareigas tarptautinėje organizacijoje, kurios narė yra Lietuvos Respublika, ar tokios organizacijos institucijoje, Europos Sąjungos institucijoje ar įstaigoje, Europos Komisijos ar Tarybos įsteigtoje institucijoje, Europos Komisijos ir Europos Sąjungos valstybių narių bendrai įsteigtoje organizacijoje (konsorciume), civilinėje tarptautinėje operacijoje ar misijoje, taip pat Lietuvos Respublikos piliečiams, einantiems vadovo ar vadovo pavaduotojo pareigas šiose organizacijose, institucijose, operacijoje ar misijoje, kai tai yra būtina jų funkcijoms atlikti, – užsienio reikalų ministro sprendimu, kai dėl diplomatinio paso išdavimo yra pateiktas tokio asmens motyvuotas prašymas;
18) Asmenų delegavimo į tarptautines ir Europos Sąjungos institucijas ar užsienio valstybių institucijas įstatymo nustatyta tvarka į tarptautines ir Europos Sąjungos institucijas ar užsienio valstybių institucijas deleguotiems asmenims, kai tai yra būtina jų funkcijoms atlikti, – užsienio reikalų ministro sprendimu, kai dėl diplomatinio paso išdavimo yra pateiktas motyvuotas deleguojančiosios institucijos vadovo prašymas;
19) kitiems karjeros valstybės tarnautojams ir statutiniams valstybės tarnautojams ar pareigūnams, buvusiems pareigūnams, šio įstatymo 17 straipsnio 1 dalies 2 ir 3 punktuose nurodytam diplomatinių atstovybių, konsulinių įstaigų ir specialiųjų misijų personalui kitais šioje dalyje nenumatytais atvejais – užsienio reikalų ministro sprendimu, kai tai būtina įgyvendinant Seimo priimtuose teisės aktuose numatytus užsienio politikos ir nacionalinio saugumo tikslus.
2. Diplomatiniai pasai išduodami Respublikos Prezidento, Seimo Pirmininko, Ministro Pirmininko, užsienio reikalų ministro, Lietuvos Respublikos piliečių, išrinktų Europos Parlamento nariais, šeimos nariams, kaip jie apibrėžiami šio įstatymo 18 straipsnio 1 dalyje. Diplomatiniai pasai taip pat išduodami Seimo nario sutuoktiniui arba partneriui ir specialiosios misijos vadovo sutuoktiniui arba partneriui, jeigu šių asmenų vykimą kartu su Seimo nariu ar specialiosios misijos vadovu į užsienį lemia tarnybinės užduoties ar misijos specifika.
3. Diplomatiniai pasai diplomatinėse atstovybėse, konsulinėse įstaigose ar specialiosiose misijose dirbančių ar laikinai perkeltų į pareigas tarptautinėse ir Europos Sąjungos institucijose ar užsienio valstybių institucijose diplomatų, specialiųjų atašė ar jų pavaduotojų, karinių atstovų ar jų pavaduotojų, specialiųjų patarėjų ar jų pavaduotojų, asmenų, kuriems diplomatinis pasas išduotas šio straipsnio 1 dalies 19 punkto pagrindu, prašymu išduodami kartu su jais gyvenantiems jų šeimos nariams, nurodytiems šio įstatymo 18 straipsnyje. Diplomatų, specialiųjų atašė ir jų pavaduotojų, karinių atstovų ir jų pavaduotojų, specialiųjų patarėjų ir jų pavaduotojų, asmenų, kuriems diplomatinis pasas išduotas šio straipsnio 1 dalies 19 punkto pagrindu, prašymu jų šeimos nariams, nevykstantiems į užsienio valstybę gyventi kartu su jais, gali būti išduodami diplomatiniai pasai kelionėms pas diplomatą, specialųjį atašė ar jo pavaduotoją, karinį atstovą ar jo pavaduotoją, specialųjį patarėją ar jo pavaduotoją, asmenį, kuriam diplomatinis pasas išduotas šio straipsnio 1 dalies 19 punkto pagrindu.
4. Diplomatinius pasus turi teisę turėti Lietuvos Nepriklausomybės Akto signatarai, kadenciją baigę Respublikos Prezidentai, buvę Seimo pirmininkai, ministrai pirmininkai, užsienio reikalų ministrai, Seimo Užsienio reikalų ir Europos reikalų komitetų pirmininkai, jeigu jie nebuvo pašalinti iš einamų pareigų arba jiems Seimo nario mandatas nebuvo panaikintas Konstitucijos 74 straipsnyje nustatyto apkaltos proceso tvarka, taip pat asmenys, turintys Respublikos Prezidento suteiktus diplomatinius rangus, kai jų diplomato tarnybos sutartys arba terminuotos diplomato tarnybos sutartys nutraukiamos vadovaujantis šio įstatymo 92 straipsnio 1 dalies 5 punktu ar 10 punktu.

### c7369b7efe7a
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“, kuri paskutinį teisės aktą registre priėmė 2013-12-04
Register: „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“ adopted 583 acts, the first 2003-11-10, the last 2013-12-04.
Adopted / register number of the citing law: Lietuvos Respublikos diplomatinės tarnybos įstatymas

---

## Lietuvos Respublikos karo policijos įstatymas
Citing article, whole:
15 straipsnis. Prievartos rūšys ir jos panaudojimo sąlygos
1. Karo policijos pareigūnas turi teisę panaudoti prievartą, kai būtina užkirsti kelią teisės pažeidimams, sulaikyti juos padariusius asmenis ir kitais atvejais saugodamas ir gindamas asmens, visuomenės, valstybės teisėtus interesus. Prievarta, galinti sukelti kūno sužalojimų ar mirtį, gali būti naudojama tik tiek, kiek to reikia tarnybinei pareigai įvykdyti, ir tik po to, kai visos įmanomos įtikinimo ar kitos priemonės nebuvo veiksmingos. Prievartos rūšį ir jos panaudojimo ribas pasirenka Karo policijos pareigūnas, atsižvelgdamas į konkrečią situaciją, teisės pažeidimo pobūdį ir individualias pažeidėjo savybes. Naudodamas prievartą, Karo policijos pareigūnas privalo stengtis išvengti sunkių pasekmių.
2. Karo policijos pareigūnas šio įstatymo numatytais atvejais ir tvarka gali panaudoti psichinę ar fizinę prievartą, šaunamąjį ginklą ir sprogstamąsias medžiagas.
3. Prieš naudodamas fizinę prievartą arba šaunamąjį ginklą, Karo policijos pareigūnas privalo įspėti asmenį apie tokį ketinimą, suteikdamas jam galimybę įvykdyti reikalavimus, išskyrus atvejus, kai delsimas kelia grėsmę Karo policijos pareigūno ar kito žmogaus gyvybei ar sveikatai arba toks įspėjimas yra neįmanomas.
4. Karo policijos pareigūnas, jeigu jis su savimi neturi specialiųjų priemonių ar šaunamojo ginklo, gali panaudoti kitas pagalbines priemones, būtinas kėsinimuisi atremti ar pavojaus šaltiniui likviduoti.
5. Karo policijos pareigūnas, panaudojęs prievartą nepažeisdamas šio įstatymo reikalavimų ir padaręs žalą įstatymų saugomoms vertybėms, atsakomybėn netraukiamas.
6. Apie Karo policijos pareigūno panaudotą prievartą, sukėlusią asmens mirtį arba sužeidimą, nedelsiant informuojamas prokuroras.
7. Kai stabdoma transporto priemonė ar joje esantys asmenys savo veiksmais kelia neišvengiamą pavojų Karo policijos pareigūnui ar kito žmogaus gyvybei ar sveikatai, Karo policijos pareigūnas turi teisę kita transporto priemone ar tam skirta specialiąja priemone stabdomą transporto priemonę taranuoti.
>>> 8. Karo policijos pareigūnai turi būti specialiai parengti ir periodiškai tikrinami, ar jie geba veikti situacijomis, susijusiomis su fizinės prievartos, šaunamojo ginklo ar sprogstamųjų medžiagų panaudojimu. Karo policijos pareigūnų rengimo ir tikrinimo tvarką bei rengimo programas nustato Lietuvos kariuomenės vadas arba jo įgaliotas asmuo.

### 5dccfac21ade
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos kariuomenės vadas“, kuri paskutinį teisės aktą registre priėmė 2013-08-29
Register: „Lietuvos kariuomenės vadas“ adopted 19 acts, the first 2005-02-07, the last 2013-08-29.
Adopted / register number of the citing law: Lietuvos Respublikos karo policijos įstatymas

---

## Lietuvos Respublikos prokuratūros įstatymas
Citing article, whole:
20 straipsnis. Kitos prokurorų pareigos ir teisės
1. Prokurorai privalo:
1) būti ištikimi Lietuvos valstybei ir Lietuvos Respublikos konstitucinei santvarkai;
2) gerbti ir ginti asmens teises ir laisves;
3) nešališkai atlikti savo funkcijas;
4) tinkamai ir laiku atlikti užduotis ar pavedimus;
5) pranešti aukštesniajam prokurorui apie neteisėtus prašymus ar pavedimus, kilusius ar galimus interesų konfliktus;
6) laikytis Prokurorų etikos kodekso;
7) saugoti įslaptintą informaciją, nesinaudoti ir neleisti kitiems asmenims naudotis tarnybine ar kita konfidencialia informacija kitaip, negu nustato įstatymai;
8) kelti savo kvalifikaciją.
2. Prokurorai turi teisę:
1) nutarimu iškelti ikiteisminio tyrimo pareigūnui drausmės bylą;
2) pranešti asmenims, kurie pagal Teismų įstatymą atlieka teismų administracinės veiklos priežiūrą, apie atvejus, kai teismas nesiima reikiamų priemonių bylai tinkamai išnagrinėti.
3. Teritorinių prokuratūrų vyriausieji prokurorai ar jų deleguoti prokurorai turi teisę dalyvauti savivaldybių institucijų posėdžiuose.
>>> 4. Generalinis prokuroras (jo pavaduotojai) turi teisę dalyvauti rengiamuose Seimo, Respublikos Prezidento ir Vyriausybės posėdžiuose.
5. Prokurorų proceso teises ir pareigas nustato proceso įstatymai ir šis Įstatymas.
6. Kitos prokurorų teisės ir pareigos bei kompetencija atliekant pavestas prokuratūros funkcijas nustatomos generalinio prokuroro (jo pavaduotojo) leidžiamuose norminiuose aktuose ir Kompetencijos nuostatuose.

### 7eee66cf4e3e
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos generalinis prokuroras“, kuri paskutinį teisės aktą registre priėmė 2013-11-13
Register: „Lietuvos Respublikos generalinis prokuroras“ adopted 82 acts, the first 1999-12-29, the last 2013-11-13.
Adopted / register number of the citing law: Lietuvos Respublikos prokuratūros įstatymas

---

## Lietuvos Respublikos finansų rinkos priežiūros sistemos pertvarkos įstatymas
Citing article, whole:
4 straipsnis. Su priežiūros institucijoms priskirtomis funkcijomis susijusios veiklos tęstinumo užtikrinimas ir atskaitymų Draudimo priežiūros komisijai mokėjimas
1. Priežiūros institucijoms atliekant joms priskirtas funkcijas, šių institucijų išduotos licencijos, leidimai, sutikimai, neprieštaravimai, pažymėjimai, priimti teisės aktai ir kiti priežiūros institucijų sprendimai galioja ir po priežiūros institucijų likvidavimo.
2. Atliekant priskirtas funkcijas iki 2011 m. gruodžio 31 d., nebaigtus nagrinėti prašymus, skundus, kreipimusis ir kitus nebaigtus priimti teisės aktuose nustatytus sprendimus ar nebaigtus atlikti veiksmus priežiūros institucijos 2011 m. gruodžio 31 d. perduoda Lietuvos bankui.
3. Lietuvos bankas nuo 2012 m. sausio 1 d. turi teisę pripažinti netekusiais galios, panaikinti, atšaukti, sustabdyti ar pakeisti priežiūros institucijų teisės aktus, išduotas licencijas ir kitus šių institucijų priimtus sprendimus.
>>> 4. 2011 m. ketvirto ketvirčio atskaitymai Draudimo priežiūros komisijai išlaikyti iki 2012 m. sausio 30 d. pervedami į likviduojamos Draudimo priežiūros komisijos sąskaitą.

### 5741bf1674af
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos draudimo priežiūros komisija“, kuri paskutinį teisės aktą registre priėmė 2011-12-28
Register: „Lietuvos Respublikos draudimo priežiūros komisija“ adopted 559 acts, the first 2004-01-08, the last 2011-12-28.
Adopted / register number of the citing law: Lietuvos Respublikos finansų rinkos priežiūros sistemos pertvarkos įstatymas

---

## Lietuvos Respublikos visuomenės informavimo įstatymas
Citing article, whole:
49 straipsnis. Žurnalistų etikos inspektorius
>>> 1. Žurnalistų etikos inspektorius (toliau – inspektorius) yra valstybės pareigūnas, kuris prižiūri, kaip įgyvendinamos šio Įstatymo nuostatos.
2. Inspektorių 5 metams skiria Seimas iš kandidatų, kuriuos pasiūlo organizacijos, kurios vienija viešosios informacijos rengėjus, skleidėjus ir žurnalistus ir kurių narių veiklai taikomos Kodekso normos. Tas pats asmuo inspektoriumi negali būti skiriamas daugiau kaip dvi kadencijas iš eilės. Paskirtas inspektoriumi asmuo eina pareigas tol, kol paskiriamas naujas inspektorius.
3. Inspektoriumi skiriamas nepriekaištingos reputacijos Lietuvos Respublikos pilietis, turintis aukštąjį universitetinį išsilavinimą ir pareigoms atlikti būtiną kompetenciją bei atitinkantis Reglamento (ES) 2016/679 53 straipsnio 2 dalies reikalavimus.
4. Inspektoriumi negali būti Seimo, Vyriausybės nariai, politinio (asmeninio) pasitikėjimo valstybės tarnautojai. Inspektorius ir jo šeimos nariai negali būti susiję darbo santykiais su viešosios informacijos rengėjais ir (ar) skleidėjais, negali turėti viešosios informacijos rengėjų ir (ar) skleidėjų akcijų. Savo kadencijos laikotarpiu inspektorius negali dalyvauti politinėje veikloje.
5. Inspektorius vadovaujasi Lietuvos Respublikos Konstitucija, šiuo ir kitais įstatymais, ratifikuotomis Lietuvos Respublikos tarptautinėmis sutartimis, Europos Sąjungos teisės aktais, Lietuvos žurnalistų ir leidėjų etikos kodeksu ir kitais teisės aktais.
6. Inspektoriaus veikla grindžiama teisėtumo, nešališkumo, nepriklausomumo, teisingumo ir viešumo principais.
7. Inspektorius negali eiti jokių kitų renkamų ar skiriamų pareigų, taip pat gauti jokio kito atlyginimo, išskyrus inspektoriaus darbo užmokestį ir užmokestį už pedagoginę ar kūrybinę veiklą, taip pat užmokestį už dalyvavimą Europos Sąjungos, tarptautinių organizacijų, užsienio valstybių finansuojamuose arba Lietuvos vystomojo bendradarbiavimo projektuose, kuriuose vykdoma su žmogaus teisių apsauga, sklaida ar ombudsmenų institucijų veiklos tobulinimu susijusi pedagoginė ar kūrybinė veikla.
8. Inspektorius atleidžiamas iš pareigų, kai:
1) pasibaigia jo įgaliojimų laikas;
2) jis atsistatydina;
3) kai nustatoma, kad jis padarė sunkų nusižengimą;
4) nebeatitinka šio straipsnio 3 ir 4 dalyse jam keliamų reikalavimų;
5) pagal sveikatos priežiūros įstaigos išvadą jis nebegali eiti šių pareigų.
>>> 8^1. Jeigu pasibaigus inspektoriaus kadencijai jis nėra paskiriamas antrai kadencijai ir per 2 mėnesių terminą nepradeda eiti valstybės pareigūno ar valstybės tarnautojo pareigų, jam išmokama 2 mėnesių jo vidutinio darbo užmokesčio dydžio išeitinė išmoka. Inspektoriui, atleidžiamam iš šių pareigų, kai jis pagal sveikatos priežiūros įstaigos išvadą nebegali eiti savo pareigų, išmokama 3 mėnesių jo vidutinio darbo užmokesčio dydžio išeitinė išmoka. Inspektoriui mirus, jo šeimos nariams išmokama 3 mėnesių jo vidutinio darbo užmokesčio dydžio išmoka. Šioje dalyje nurodytos išmokos mokamos iš Žurnalistų etikos inspektoriaus tarnybai skirtų valstybės biudžeto lėšų.
9. Inspektorius, priimdamas sprendimą, gali pasitelkti ekspertų grupes (ekspertus), kurios (kurie) teikia išvadas dėl visuomenės informavimo priemonių ir (ar) jų turinio priskyrimo erotinio, pornografinio ir (ar) smurtinio pobūdžio informacijos kategorijoms, taip pat išvadas apie tai, ar viešoji informacija skatina nesantaiką dėl amžiaus, lyties, lytinės orientacijos, etninės priklausomybės, rasės, tautybės, pilietybės, kalbos, kilmės, socialinės padėties, negalios, tikėjimo, įsitikinimų, pažiūrų ar religijos. Ekspertų grupių sudėtį ir ekspertų skaičių tvirtina inspektorius. Ekspertų grupės (ekspertai) atsako už savo išvados (išvadų) teisingumą įstatymų nustatyta tvarka. Ekspertų grupės (ekspertai) veikia pagal inspektoriaus patvirtintą darbo reglamentą. Visuomenės informavimo priemonių priskyrimo erotinio ir (ar) smurtinio pobūdžio informacijos kategorijoms tvarkos aprašą tvirtina Vyriausybės įgaliota institucija inspektoriaus teikimu.
>>> 10. Inspektoriaus veiklą užtikrina Žurnalistų etikos inspektoriaus tarnyba. Žurnalistų etikos inspektoriaus tarnyba yra biudžetinė įstaiga, kuriai vadovauja inspektorius.
>>> 11. Žurnalistų etikos inspektoriaus tarnyba yra viešasis juridinis asmuo ir turi antspaudą su Lietuvos valstybės herbu ir pavadinimu „Žurnalistų etikos inspektoriaus tarnyba“. Už antspaudo naudojimą ir saugojimą atsako inspektorius. Žurnalistų etikos inspektoriaus tarnybos buveinė yra Vilniuje. Patalpas jai suteikia Vyriausybė.
>>> 12. Inspektoriaus, Žurnalistų etikos inspektoriaus tarnybos ir prie jos veikiančių ekspertų grupių (ekspertų) veikla finansuojama iš valstybės biudžeto. Biudžete šiai veiklai skirtos lėšos nurodomos atskira eilute.
>>> 13. Žurnalistų etikos inspektoriaus tarnybos uždaviniai, funkcijos, teisės ir pareigos, darbo organizavimo tvarka nustatomi Seimo patvirtintuose Žurnalistų etikos inspektoriaus tarnybos nuostatuose.
>>> 14. Inspektorius kartą per metus atsiskaito Seimui už savo ir Žurnalistų etikos inspektoriaus tarnybos veiklą ir iki kiekvienų metų balandžio 1 dienos pateikia metinę veiklos ataskaitą. Ji viešai skelbiama Žurnalistų etikos inspektoriaus tarnybos interneto svetainėje.

### 21451ae96769
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Žurnalistų etikos inspektorius“, kuri paskutinį teisės aktą registre priėmė 2013-12-18
Register: „Žurnalistų etikos inspektorius“ adopted 169 acts, the first 2001-03-07, the last 2013-12-18.
Adopted / register number of the citing law: Lietuvos Respublikos visuomenės informavimo įstatymas

### 853a2716eb94
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Žurnalistų etikos inspektorius“, kuri paskutinį teisės aktą registre priėmė 2013-12-18
Register: „Žurnalistų etikos inspektorius“ adopted 169 acts, the first 2001-03-07, the last 2013-12-18.
Adopted / register number of the citing law: Lietuvos Respublikos visuomenės informavimo įstatymas

### fb6cbc049257
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Žurnalistų etikos inspektorius“, kuri paskutinį teisės aktą registre priėmė 2013-12-18
Register: „Žurnalistų etikos inspektorius“ adopted 169 acts, the first 2001-03-07, the last 2013-12-18.
Adopted / register number of the citing law: Lietuvos Respublikos visuomenės informavimo įstatymas

### a8b23cfdf64d
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Žurnalistų etikos inspektorius“, kuri paskutinį teisės aktą registre priėmė 2013-12-18
Register: „Žurnalistų etikos inspektorius“ adopted 169 acts, the first 2001-03-07, the last 2013-12-18.
Adopted / register number of the citing law: Lietuvos Respublikos visuomenės informavimo įstatymas

### 8fbeb026d1d1
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Žurnalistų etikos inspektorius“, kuri paskutinį teisės aktą registre priėmė 2013-12-18
Register: „Žurnalistų etikos inspektorius“ adopted 169 acts, the first 2001-03-07, the last 2013-12-18.
Adopted / register number of the citing law: Lietuvos Respublikos visuomenės informavimo įstatymas

### 747fc8c16d4b
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Žurnalistų etikos inspektorius“, kuri paskutinį teisės aktą registre priėmė 2013-12-18
Register: „Žurnalistų etikos inspektorius“ adopted 169 acts, the first 2001-03-07, the last 2013-12-18.
Adopted / register number of the citing law: Lietuvos Respublikos visuomenės informavimo įstatymas

### 18e433b8472a
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Žurnalistų etikos inspektorius“, kuri paskutinį teisės aktą registre priėmė 2013-12-18
Register: „Žurnalistų etikos inspektorius“ adopted 169 acts, the first 2001-03-07, the last 2013-12-18.
Adopted / register number of the citing law: Lietuvos Respublikos visuomenės informavimo įstatymas

---

## Lietuvos Respublikos valstybinių socialinio draudimo našlių ir našlaičių, maitintojo netekimo, ištarnauto laiko, valstybinių pensijų, kompensacijų už ypatingas 
Citing article, whole:
3 straipsnis. Kompensavimo tvarka
1. Našlių pensijos, našlaičių pensijos, maitintojo netekimo pensijos, ištarnauto laiko pensijos, kompensacijos už ypatingas darbo sąlygas, nukentėjusiųjų asmenų valstybinės pensijos, nukentėjusiųjų asmenų valstybinės našlių ir našlaičių pensijos, pirmojo ir antrojo laipsnių valstybinės pensijos, valstybinių našlių ir našlaičių pensijų, mokslininkų valstybinės pensijos kompensuojamąsias sumas, vadovaudamosi Lietuvos Respublikos apdraustųjų valstybiniu socialiniu draudimu ir valstybinio socialinio draudimo išmokų gavėjų registro duomenimis, apskaičiuoja ir šio įstatymo 2 straipsnio 2 dalyje nustatytu terminu išmoka Valstybinio socialinio draudimo fondo administravimo įstaigos, nereikalaudamos asmenų, kurie pagal šį įstatymą turi teisę gauti kompensuojamąsias sumas, prašymų, išskyrus šio straipsnio 4 dalyje nurodytus atvejus.
2. Teisėjų valstybinių pensijų, tikslinių kompensacijų, Prezidento rentos, signataro rentos kompensuojamąsias sumas, vadovaudamosi atitinkamų išmokų gavėjų duomenimis, apskaičiuoja ir šio įstatymo 2 straipsnio 2 dalyje nustatytu terminu išmoka šių išmokų mokėjimą administruojančios įstaigos, nereikalaudamos asmenų, kurie pagal šį įstatymą turi teisę gauti kompensuojamąsias sumas, prašymų, išskyrus šio straipsnio 5 dalyje nurodytus atvejus.
>>> 3. Laikinojo įstatymo galiojimo laikotarpiu pareigūnų ir karių valstybinių pensijų, pareigūnų ir karių valstybinių našlių ir našlaičių pensijų, kompensacinių išmokų, šalpos kompensacijų, sportininkų rentų mokėjimą administravusios įstaigos, vadovaudamosi atitinkamų išmokų gavėjų duomenimis, nereikalaudamos asmenų, kurie pagal šį įstatymą turi teisę gauti kompensuojamąsias sumas, prašymų, apskaičiuoja ir iki 2020 m. balandžio 1 d. Valstybinio socialinio draudimo fondo administravimo įstaigoms pateikia duomenis apie apskaičiuotas kompensuojamąsias sumas. Šioje dalyje nurodytas kompensuojamąsias sumas Valstybinio socialinio draudimo fondo administravimo įstaigos išmoka šio įstatymo 2 straipsnio 2 dalyje nustatytu terminu, nereikalaudamos asmenų, kurie pagal šį įstatymą turi teisę gauti kompensuojamąsias sumas, prašymų, išskyrus šio straipsnio [[4 dalyje]] nurodytus atvejus.
4. Asmenims, kurie pagal šį įstatymą turi teisę gauti našlių pensijos, našlaičių pensijos, maitintojo netekimo pensijos, ištarnauto laiko pensijos, kompensacijos už ypatingas darbo sąlygas, nukentėjusiųjų asmenų valstybinės pensijos, nukentėjusiųjų asmenų valstybinės našlių ir našlaičių pensijos, pirmojo ir antrojo laipsnių valstybinės pensijos, valstybinių našlių ir našlaičių pensijos, mokslininkų valstybinės pensijos, pareigūnų ir karių valstybinės pensijos, pareigūnų ir karių valstybinių našlių ir našlaičių pensijų, kompensacinių išmokų, šalpos kompensacijų, sportininkų rentų kompensuojamąją sumą, tačiau kuriems atitinkamos išmokos mokėjimas buvo nutrauktas (sustabdytas ar pasibaigęs išmokų mokėjimo laikotarpis) ir Valstybinio socialinio draudimo fondo administravimo įstaiga jiems nemoka jokios kitos pensijos ar pensinio pobūdžio išmokos, kompensuojamoji suma išmokama, jeigu jie ne vėliau kaip 2020 m. spalio 31 d. Valstybinio socialinio draudimo fondo administravimo įstaigai pateikia Valstybinio socialinio draudimo fondo valdybos prie Socialinės apsaugos ir darbo ministerijos (toliau – Valstybinio socialinio draudimo fondo valdyba) nustatytos formos prašymą dėl kompensuojamosios sumos išmokėjimo ir teisės aktų nustatytais būdais patvirtina savo tapatybę. Gavusi tokį prašymą, Valstybinio socialinio draudimo fondo administravimo įstaiga apskaičiuoja ir (ar) išmoka asmeniui priklausančią kompensuojamąją sumą iki 2020 m. gruodžio 31 d. Jeigu Laikinojo įstatymo galiojimo laikotarpiu šioje dalyje nurodytų išmokų mokėjimo administravimą vykdė ne Valstybinio socialinio draudimo fondo administravimo įstaigos, išmokų kompensuojamąsias sumas apskaičiuoja Laikinojo įstatymo galiojimo laikotarpiu šių išmokų mokėjimą administravusios įstaigos šio straipsnio 3 dalyje nustatyta tvarka ir terminais, o jas išmoka Valstybinio socialinio draudimo fondo administravimo įstaigos šioje dalyje nustatyta tvarka ir terminais.
5. Asmenims, kurie pagal šį įstatymą turi teisę gauti teisėjų valstybinių pensijų, tikslinių kompensacijų, Prezidento rentos, signataro rentos kompensuojamąsias sumas, tačiau kuriems atitinkamos išmokos mokėjimas yra nutrauktas (sustabdytas ar pasibaigęs išmokų mokėjimo laikotarpis), kompensuojamoji suma išmokama, jeigu jie ne vėliau kaip 2020 m. spalio 31 d. šios išmokos mokėjimą administruojančiai įstaigai pateikia prašymą dėl kompensuojamosios sumos išmokėjimo ir teisės aktų nustatytais būdais patvirtina savo tapatybę. Gavusi tokį prašymą, išmokos mokėjimą administruojanti įstaiga apskaičiuoja ir išmoka asmeniui priklausančią kompensuojamąją sumą iki 2020 m. gruodžio 31 d.
6. Kompensuojamosios sumos, išmokamos asmenims, kuriems paveldėjimo tvarka pereina (perėjo) įsigaliojus šiam įstatymui mirusio asmens, kuris pagal šį įstatymą buvo įgijęs teisę gauti kompensuojamąją sumą, jeigu ji dar nebuvo išmokėta, turtas, kai jie iki 2020 m. spalio 31 d. pateikia išmokos, nurodytos šio įstatymo 1 straipsnio 2 dalyje, mokėjimą administruojančiai įstaigai prašymą dėl kompensuojamosios sumos, priklausiusios mirusiajam, išmokėjimo, asmens tapatybę patvirtinantį dokumentą ar teisės aktų nustatyta tvarka patvirtintą asmens tapatybės dokumento kopiją ir paveldėjimo teisės liudijimą.
7. Kompensuojamosios sumos pristatomos išmokų, nurodytų šio įstatymo 1 straipsnio 2 dalyje, mokėjimą administruojančių įstaigų nustatyta tvarka, taikoma pristatant šias išmokas.

### 0c0012ba9640
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 3 str. 3 d. siunčia į 3 str. 4 d., o 3 str. 4 d. ( valstybinių socialinio draudimo našlių ir našlaič) siunčia atgal į 3 str. 3 d.
Reference: „4 dalyje“ at 3 str. 3 d.
The other provision (3 str. 4 d.): Jeigu Laikinojo įstatymo galiojimo laikotarpiu šioje dalyje nurodytų išmokų mokėjimo administravimą vykdė ne Valstybinio socialinio draudimo fondo administravimo įstaigos, išmokų kompensuojamąsias sumas apskaičiuoja Laikinojo įstatymo galiojimo laikotarpiu šių išmokų mokėjimą administravusios įstaigos šio straipsnio 3 dalyje nustatyta tvarka ir terminais, o jas išmoka Valstybinio socialinio draudimo fondo administravimo įstaigos šioje dalyje nustatyta tvarka ir terminais.
Adopted / register number of the citing law: Lietuvos Respublikos valstybinių socialinio draudimo našlių ir našlaičių, maitintojo netekimo, ištarnauto laiko, valstybinių pensijų, kompensacijų už ypatingas darbo sąlygas, rentų, kompensacinių išmo

---

## Lietuvos Respublikos medžioklės įstatymas
Citing article, long: the part in question whole, the rest shortened:
18 straipsnis. Medžiojamųjų gyvūnų padarytos žalos atlyginimas
1. Laisvėje gyvenančių medžiojamųjų gyvūnų padarytą žalą žemės, miško ir vandens telkinių sklypų savininkams, valdytojams ir naudotojams arba ūkinių gyvūnų savininkams ir […]
2. Laisvėje gyvenančių medžiojamųjų gyvūnų padarytą žalą pagal aplinkos ministro ir žemės ūkio ministro patvirtintą Medžiojamųjų gyvūnų padarytos žalos apskaičiavimo meto […]
3. Laisvėje gyvenančių medžiojamųjų gyvūnų padarytą žalą žemės, miško ir vandens telkinių sklypų, kuriuose nėra uždrausta medžioti, savininkams, valdytojams ir naudotojam […]
1) kai žalos pasėliams, pievoms, sumedėjusiems sodo augalams ar hidrotechniniams statiniams, melioracijos statiniams padaro kanopiniai žvėrys ar bebrai, jeigu juos medžio […]
2) kai kanopiniai žvėrys ar bebrai padaro žalos miškui, jeigu juos medžioti nėra uždrausta ištisus metus ir jeigu pagal Metodiką apskaičiuota stipriai pažeistų bei žuvusi […]
>>> 4. Šio straipsnio 3 dalyje nurodytais atvejais žala atlyginama žalą patyrusio asmens ir už žalą atsakingo asmens abipusiu susitarimu. Žalą patyręs asmuo privalo pranešti medžioklės plotų naudotojui apie pastebėtą žalą nedelsdamas, bet ne vėliau kaip per 3 darbo dienas nuo žalos pastebėjimo dienos išsiųsdamas rašytinį pranešimą apie pastebėtą žalą, kartu informuodamas, kokiu būdu atlyginti patirtą žalą jis reikalauja. Rašytinis pranešimas apie pastebėtą žalą siunčiamas už žalą atsakingam medžioklės plotų naudotojui per Biologinės įvairovės informacinę sistemą. Medžioklės plotų naudotojas nedelsdamas, bet ne vėliau kaip per 3 darbo dienas nuo rašytinio pranešimo apie žalą gavimo dienos privalo elektroniniu laišku ar telefonu informuoti žalą patyrusį asmenį apie tai, kokių priemonių jis imsis, kad žala nedidėtų, ne vėliau kaip per 5 darbo dienas nuo rašytinio pranešimo apie žalą gavimo dienos apžiūrėti žalos padarymo vietą ir su žalą patyrusiu asmeniu susitarti dėl žalos atlyginimo. Šalių susitarimas dėl žalos atlyginimo sudaromas raštu surašant žalos įvertinimo aktą, kuriame šalys nurodo konkrečią mokėtiną pinigų sumą arba kitokį žalos atlyginimo būdą, prievolės įvykdymo terminą. Jeigu žalą patyrusiam asmeniui ir už žalą atsakingam medžioklės plotų naudotojui per 5 darbo dienas nuo rašytinio pranešimo apie žalą gavimo dienos nepavyksta susitarti dėl žalos atlyginimo arba už žalą atsakingas medžioklės plotų naudotojas per 3 darbo dienas nuo rašytinio pranešimo apie žalą gavimo dienos neatsako į žalą patyrusio asmens pranešimą, žalą patyręs asmuo pranešimą dėl žalos įvertinimo ir atlyginimo pateikia savivaldybei šio straipsnio [[6 dalyje]] nustatyta tvarka.
5. Aplinkos apsaugos rėmimo programos įstatymo nustatyta tvarka valstybės vardu aplinkos ministro įgaliota institucija atlygina laisvėje gyvenančių medžiojamųjų gyvūnų pa […]
6. Žalą patyrę asmenys apie šio straipsnio 5 dalyje nurodytus žalos atvejus nedelsdami, bet ne vėliau kaip per 3 darbo dienas nuo žalos pastebėjimo dienos privalo pranešt […]
1) žalos ūkiniams gyvūnams padaro vilkai, rudieji lokiai ir lūšys ar žalos bitynams padaro rudieji lokiai. Šiuo atveju žalą šio straipsnio 2 dalyje nurodyta komisija arti […]
2) dėl žalos pobūdžio jos dydžio pagal Metodiką neįmanoma nustatyti per 7 darbo dienas. Šiuo atveju kitą konkretų žalos dydžio apskaičiavimo terminą nustato šio straipsni […]
7. Lėšos už laisvėje gyvenančių medžiojamųjų gyvūnų padarytą žalą turi būti sumokėtos per vieną mėnesį nuo žalos dydžio apskaičiavimo dienos ar per terminą, nurodytą šio  […]
8. Šio straipsnio 3 dalyje nurodytais atvejais medžioklės plotų naudotojai neprivalo atlyginti laisvėje gyvenančių medžiojamųjų gyvūnų padarytos žalos, jeigu ji padaryta  […]
9. Laisvėje gyvenančių medžiojamųjų gyvūnų padaryta žala žalą patyrusiems asmenims atlyginama, jeigu pasėlių, pievų, sumedėjusių sodo augalų, miško, bitynų savininkai, va […]

### 54a1829c8b2d
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 18 str. 4 d. siunčia į 18 str. 6 d., o 18 str. 6 d. ( medžioklės įstatymas) siunčia atgal į 18 str. 4 d.
Reference: „6 dalyje“ at 18 str. 4 d.
The other provision (18 str. 6 d.): Žalą patyrę asmenys ar už žalą atsakingi asmenys pateikia per Biologinės įvairovės informacinę sistemą rašytinį prašymą atitinkamai savivaldybės seniūnijai dėl žalos įvertinimo ir atlyginimo taip pat tais atvejais, kai žalą patyrusiam asmeniui ir už žalą atsakingam medžioklės plotų naudotojui nepavyksta susitarti dėl žalos dydžio ir jos atlyginimo šio straipsnio 4 dalyje nustatyta tvarka arba kai už žalą atsakingas medžioklės plotų naudotojas per 3 darbo dienas nuo rašytinio pranešimo apie žalą 
Adopted / register number of the citing law: Lietuvos Respublikos medžioklės įstatymas

---

## Lietuvos Respublikos asmenų, slapta bendradarbiavusių su buvusios SSRS specialiosiomis tarnybomis, registracijos, prisipažinimo, įskaitos ir prisipažinusiųjų ap
Citing article, whole:
3 straipsnis. Buvusios SSRS specialiosios tarnybos
¶1 Buvusios SSRS specialiosios tarnybos pagal šį įstatymą yra:
>>> 1) Valstybės saugumo vyriausioji valdyba (GUGB), priklausiusi SSRS vidaus reikalų liaudies komisariatui (NKVD) bei veikusi nuo 1934 m. liepos 1 d. iki 1941 m. vasario 3 d. ir nuo 1941 m. liepos 20 d. iki 1943 m. balandžio 14 d.;
>>> 2) SSRS valstybės saugumo liaudies komisariatas (NKGB), veikęs nuo 1941 m. vasario 3 d. iki 1941 m. liepos 20 d. ir nuo 1943 m. balandžio 14 d. iki 1946 m. kovo 15 d.;
>>> 3) SSRS valstybės saugumo ministerija (MGB), veikusi nuo 1946 m. kovo 15 d. iki 1953 m. kovo 15 d.;
>>> 4) SSRS vidaus reikalų ministerija (MVD), veikusi nuo 1953 m. kovo 15 d. iki 1954 m. kovo 13 d.;
>>> 5) SSRS valstybės saugumo komitetas (KGB), veikęs nuo 1954 m. kovo 13 d. iki 1992 m. sausio 1 d.;
>>> 6) Valstybės saugumo departamentas (VSD), veikęs nuo 1940 m. birželio 20 d. iki 1940 m. rugsėjo 3 d.;
7) Lietuvos SSR NKVD struktūrai priklausiusi Valstybės saugumo valdyba, veikusi nuo 1940 m. rugsėjo 3 d. iki 1941 m. balandžio 1 d.;
8) Lietuvos SSR valstybės saugumo liaudies komisariatas, veikęs nuo 1943 m. balandžio 14 d. iki 1946 m. kovo 15 d.;
9) Lietuvos SSR valstybės saugumo ministerija, veikusi nuo 1946 m. kovo mėn. iki 1953 m. balandžio mėn.;
10) Lietuvos SSR vidaus reikalų ministerija, veikusi nuo 1953 m. balandžio mėn. iki 1954 m. balandžio mėn.;
11) Valstybės saugumo komitetas prie Lietuvos SSR Ministrų Tarybos, veikęs nuo 1954 m. balandžio 1 d. iki 1978 m. rugsėjo 14 d.;
12) Lietuvos SSR valstybės saugumo komitetas, veikęs nuo 1978 m. rugsėjo 14 d. iki 1991 m. spalio 1 d.;
13) SSRS NKVD GUGB 4 skyrius, veikęs nuo 1938 m. rugsėjo 29 d. iki 1941 m. vasario 8 d.;
14) SSRS liaudies gynybos komisariato (NKO) 3 valdyba, Karinio jūrų laivyno liaudies komisariato (NKVMF) 3 valdyba ir SSRS NKVD 3 skyrius, veikę nuo 1941 m. vasario 8 d. iki 1941 m. liepos 17 d.;
15) SSRS NKVD Ypatingųjų skyrių valdyba, veikusi nuo 1941 m. liepos 17 d. iki 1943 m. balandžio 19 d.;
16) SSRS NKO Vyriausioji kontržvalgybos valdyba „Smerš“, SSRS NKVMF Kontržvalgybos valdyba „Smerš“ ir SSRS NKVD Kontržvalgybos skyrius „Smerš“, veikę nuo 1943 m. balandžio 19 d. iki 1946 m. gegužės 4 d.;
17) SSRS MGB 3 vyriausioji valdyba ir SSRS MVD Kontržvalgybos skyrius, veikę nuo 1946 m. gegužės 4 d. iki 1953 m. kovo 14 d.;
18) SSRS MVD 3 valdyba, veikusi nuo 1953 m. kovo 14 d. iki 1954 m. kovo 18 d.;
19) Informacijos komitetas prie SSRS Ministrų Tarybos, veikęs nuo 1947 m. kovo mėn. iki 1952 m. sausio mėn.;
20) Vyriausioji žvalgybos valdyba prie Sovietų armijos generalinio štabo (GRU), veikusi nuo 1918 m. spalio mėn.

### x0298dcf85bc
Tool says: a time limit has passed.
Details: terminas 1941-02-03 ankstesnis už priėmimo datą 1999-11-23 | limit: 1941-02-03, adopted: 1999-11-23
Adopted / register number of the citing law: Lietuvos Respublikos asmenų, slapta bendradarbiavusių su buvusios SSRS specialiosiomis tarnybomis, registracijos, prisipažinimo, įskaitos ir prisipažinusiųjų apsaugos įstatymas

### x5abafbc49a2
Tool says: a time limit has passed.
Details: terminas 1943-04-14 ankstesnis už priėmimo datą 1999-11-23 | limit: 1943-04-14, adopted: 1999-11-23
Adopted / register number of the citing law: Lietuvos Respublikos asmenų, slapta bendradarbiavusių su buvusios SSRS specialiosiomis tarnybomis, registracijos, prisipažinimo, įskaitos ir prisipažinusiųjų apsaugos įstatymas

### x5cc0076b9f2
Tool says: a time limit has passed.
Details: terminas 1941-07-20 ankstesnis už priėmimo datą 1999-11-23 | limit: 1941-07-20, adopted: 1999-11-23
Adopted / register number of the citing law: Lietuvos Respublikos asmenų, slapta bendradarbiavusių su buvusios SSRS specialiosiomis tarnybomis, registracijos, prisipažinimo, įskaitos ir prisipažinusiųjų apsaugos įstatymas

### x9c352dd6ef2
Tool says: a time limit has passed.
Details: terminas 1946-03-15 ankstesnis už priėmimo datą 1999-11-23 | limit: 1946-03-15, adopted: 1999-11-23
Adopted / register number of the citing law: Lietuvos Respublikos asmenų, slapta bendradarbiavusių su buvusios SSRS specialiosiomis tarnybomis, registracijos, prisipažinimo, įskaitos ir prisipažinusiųjų apsaugos įstatymas

### xb57881c1873
Tool says: a time limit has passed.
Details: terminas 1953-03-15 ankstesnis už priėmimo datą 1999-11-23 | limit: 1953-03-15, adopted: 1999-11-23
Adopted / register number of the citing law: Lietuvos Respublikos asmenų, slapta bendradarbiavusių su buvusios SSRS specialiosiomis tarnybomis, registracijos, prisipažinimo, įskaitos ir prisipažinusiųjų apsaugos įstatymas

### x950413eb6d7
Tool says: a time limit has passed.
Details: terminas 1954-03-13 ankstesnis už priėmimo datą 1999-11-23 | limit: 1954-03-13, adopted: 1999-11-23
Adopted / register number of the citing law: Lietuvos Respublikos asmenų, slapta bendradarbiavusių su buvusios SSRS specialiosiomis tarnybomis, registracijos, prisipažinimo, įskaitos ir prisipažinusiųjų apsaugos įstatymas

### xdbad4455378
Tool says: a time limit has passed.
Details: terminas 1992-01-01 ankstesnis už priėmimo datą 1999-11-23 | limit: 1992-01-01, adopted: 1999-11-23
Adopted / register number of the citing law: Lietuvos Respublikos asmenų, slapta bendradarbiavusių su buvusios SSRS specialiosiomis tarnybomis, registracijos, prisipažinimo, įskaitos ir prisipažinusiųjų apsaugos įstatymas

### x4c835f0cc19
Tool says: a time limit has passed.
Details: terminas 1940-09-03 ankstesnis už priėmimo datą 1999-11-23 | limit: 1940-09-03, adopted: 1999-11-23
Adopted / register number of the citing law: Lietuvos Respublikos asmenų, slapta bendradarbiavusių su buvusios SSRS specialiosiomis tarnybomis, registracijos, prisipažinimo, įskaitos ir prisipažinusiųjų apsaugos įstatymas

---

## Lietuvos Respublikos administracinių nusižengimų kodeksas
Citing article, whole:
550 straipsnis. Kreiptis į Saugiųjų dokumentų ir saugiųjų dokumentų blankų technologinės apsaugos nustatymo komisiją dėl Lietuvos Respublikos Vyriausybės vertybinių popierių, banderolių, keleivinio transporto bilietų, oficialiųjų žymėjimo ženklų, dokumentų blankų vertinimo ir priskyrimo technologinės apsaugos lygiui ir polygiui įpareigojančių teisės aktų pažeidimas
>>> 1. Nesikreipimas teisės aktuose nustatytais terminais į Saugiųjų dokumentų ir saugiųjų dokumentų blankų technologinės apsaugos nustatymo komisiją dėl Lietuvos Respublikos Vyriausybės vertybinių popierių, banderolių, keleivinio transporto bilietų, oficialiųjų žymėjimo ženklų, dokumentų blankų vertinimo ir priskyrimo technologinės apsaugos lygiui ir polygiui, pavedimo kreiptis teisės aktuose nustatytais terminais į Saugiųjų dokumentų ir saugiųjų dokumentų blankų technologinės apsaugos nustatymo komisiją dėl Lietuvos Respublikos Vyriausybės vertybinių popierių, banderolių, keleivinio transporto bilietų, oficialiųjų žymėjimo ženklų, dokumentų blankų vertinimo ir priskyrimo technologinės apsaugos lygiui ir polygiui nedavimas, pavedimo kreiptis teisės aktuose nustatytais terminais į Saugiųjų dokumentų ir saugiųjų dokumentų blankų technologinės apsaugos nustatymo komisiją dėl Lietuvos Respublikos Vyriausybės vertybinių popierių, banderolių, keleivinio transporto bilietų, oficialiųjų žymėjimo ženklų, dokumentų blankų vertinimo ir priskyrimo technologinės apsaugos lygiui ir polygiui nevykdymas, pakartotinis nesikreipimas Saugiųjų dokumentų ir saugiųjų dokumentų blankų technologinės apsaugos nustatymo komisijos nustatytais terminais į Saugiųjų dokumentų ir saugiųjų dokumentų blankų technologinės apsaugos nustatymo komisiją dėl atidėto sprendimo dėl Lietuvos Respublikos Vyriausybės vertybinių popierių, banderolių, keleivinio transporto bilietų, oficialiųjų žymėjimo ženklų, dokumentų blankų vertinimo ir priskyrimo technologinės apsaugos lygiui ir polygiui priėmimo
užtraukia įspėjimą arba baudą nuo devyniasdešimt iki vieno šimto keturiasdešimt eurų.
2. Šio straipsnio 1 dalyje numatytas administracinis nusižengimas, padarytas pakartotinai,
užtraukia baudą nuo vieno šimto keturiasdešimt iki trijų šimtų eurų.

### 67a138c6085d
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Saugiųjų dokumentų ir saugiųjų dokumentų blankų technologinės apsaugos nustatymo komisija“, kuri paskutinį teisės aktą registre priėmė 2013-12-19
Register: „Saugiųjų dokumentų ir saugiųjų dokumentų blankų technologinės apsaugos nustatymo komisija“ adopted 73 acts, the first 2008-01-25, the last 2013-12-19.
Adopted / register number of the citing law: Lietuvos Respublikos administracinių nusižengimų kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo tvarkos įstatymas. Lietuvos Respublikos administracinių nusižengimų kodeksas

---

## Lietuvos Respublikos saugios laivybos įstatymas
Citing article, long: the part in question whole, the rest shortened:
37 straipsnis. Reikalavimai ūkio subjektams, siekiantiems įgyti ar jau įgijusiems teisę vykdyti su saugia laivyba susijusias veiklas
1. Ūkio subjektas, siekiantis įgyti ar jau įgijęs teisę vykdyti gelbėjimosi priemonių remonto, tikrinimo ir bandymų veiklą, turi atitikti visus šiuos reikalavimus:
1) vykdyti gelbėjimosi priemonių remonto, tikrinimo ir bandymų veiklą Lietuvos Respublikoje;
2) turėti patalpas, priemones ir įrankius, skirtus atitinkamų gelbėjimosi priemonių techninei priežiūrai, remontui ir bandymams atlikti, atitinkančius tokioms patalpoms,  […]
3) turėti įdarbintų specialistų, gamintojo darbuotojų ar ne trumpesnę kaip 2 metų darbo patirtį turinčių ūkio subjekto darbuotojų, apmokytų atlikti gelbėjimosi priemonių  […]
4) užtikrinti, kad vykdant veiklą būtų vadovaujamasi atitinkamų gelbėjimosi priemonių techninės priežiūros instrukcijomis ir gamintojo patvirtintais techniniais reikalavi […]
5) būti sudaręs susitarimus su atitinkamų gelbėjimosi priemonių gamintojais ar jų įgaliotais atstovais dėl prieigos prie atitinkamų remontui, tikrinimui ir bandymams reik […]
6) turėti gamintojo patvirtintus visų gelbėjimosi priemonių remonto, tikrinimo ir bandymų, kuriuos atlieka ūkio subjektas, procedūrų aprašymus. Gelbėjimo valčių ir kateri […]
2. Ūkio subjektas, siekiantis įgyti ar jau įgijęs teisę vykdyti laivų priešgaisrinių priemonių remonto, tikrinimo ir bandymų veiklą, turi atitikti visus šiuos reikalavimu […]
1) vykdyti laivų priešgaisrinių priemonių remonto, tikrinimo ir bandymų veiklą Lietuvos Respublikoje;
2) turėti patalpas, priemones ir įrankius, skirtus atitinkamų laivų priešgaisrinių priemonių techninei priežiūrai, remontui ir bandymams atlikti, atitinkančius tokioms pa […]
3) turėti įdarbintų specialistų, gamintojo darbuotojų ar ne trumpesnę kaip 2 metų darbo patirtį turinčių ūkio subjekto darbuotojų, apmokytų atlikti atitinkamų laivų prieš […]
4) turėti atitinkamų laivų priešgaisrinių priemonių techninės priežiūros instrukcijas ir gamintojo patvirtintus techninius reikalavimus, kuriuos turi atitikti suremontuot […]
5) turėti gamintojo patvirtintus laivų priešgaisrinių priemonių remonto, tikrinimo ir bandymų, kuriuos atlieka ūkio subjektas, procedūrų aprašymus;
6) atlikti tik tų laivų, kurių techninės priežiūros instrukcijas ir gamintojo patvirtintus techninius reikalavimus jis turi, priešgaisrinių priemonių remontą, tikrinimą i […]
3. Ūkio subjektas, siekiantis įgyti ar jau įgijęs teisę vykdyti navigacinių, radionavigacinių ir radijo ryšio prietaisų remonto, tikrinimo ir bandymų veiklą, turi atitikt […]
1) vykdyti navigacinių, radionavigacinių ir radijo ryšio prietaisų remonto, tikrinimo ir bandymų veiklą Lietuvos Respublikoje;
2) turėti patalpas, priemones ir įrankius, skirtus atitinkamų navigacinių, radionavigacinių ir radijo ryšio prietaisų techninei priežiūrai, remontui ir bandymams atlikti, […]
3) turėti įdarbintų specialistų, gamintojo darbuotojų ar ne trumpesnę kaip 2 metų darbo patirtį turinčių ūkio subjekto darbuotojų, apmokytų atlikti atitinkamų navigacinių […]
4) turėti atitinkamų navigacinių, radionavigacinių ir radijo ryšio prietaisų techninės priežiūros instrukcijas ir gamintojo patvirtintus techninius reikalavimus, kuriuos  […]
5) turėti gamintojo patvirtintus visų navigacinių, radionavigacinių ir radijo ryšio prietaisų remonto, tikrinimo ir bandymų, kuriuos atlieka ūkio subjektas, procedūrų apr […]
6) atlikti tik tų navigacinių, radionavigacinių ir radijo ryšio prietaisų, kurių techninės priežiūros instrukcijas ir gamintojo patvirtintus techninius reikalavimus jis t […]
4. Ūkio subjektas, siekiantis įgyti ar jau įgijęs teisę vykdyti jūrų krovinių, išskyrus pavojinguosius ar aplinką teršiančius krovinius, krovos į laivus ir iš laivų veiklą, turi atitikti visus šiuos reikalavimus:
1) vykdyti jūrų krovinių, išskyrus pavojinguosius ar aplinką teršiančius krovinius, krovos į laivus ir iš laivų veiklą Lietuvos Respublikoje;
2) būti uosto žemės naudotoju;
3) nuosavybės teise ar kito teisėto valdymo pagrindais valdyti ir (ar) eksploatuoti ir atitinkamiems krovos darbams naudoti tik įrangą, kuri būtų techniškai tvarkinga, naudojama ir prižiūrima laikantis gamintojo nurodytų reikalavimų;
4) užtikrinti, kad visi krovos darbus vykdantys specialistai būtų apmokyti atlikti jūrų krovinių krovos darbus pagal ūkio subjekto parengtus jūrų krovinių krovos darbų reikalavimus, įskaitant mokymus pagal krovos įrangos gamintojo instrukcijas; mokymai turi būti vykdomi pagal ūkio subjekto nustatytus mokymų vykdymo planus;
5) turėti Europos Sąjungos valstybėje narėje ar Europos ekonominės erdvės valstybėje įregistruoto banko ar draudimo bendrovės išduotą bendrosios civilinės atsakomybės draudimą, kurio suma ne mažesnė kaip 200 000 eurų;
6) būti sertifikuotas pagal ISO 9001 kokybės vadybos sistemos standartą;
7) užtikrinti, kad terminalai, kuriuose vykdomi biriųjų krovinių, išskyrus grūdus, pakrovimo į sausakrūvius laivus ir iškrovimo iš jų darbai, atitiktų susisiekimo ministro tvirtinamose saugaus sausakrūvio laivo pakrovimo ir iškrovimo taisyklėse nustatytus reikalavimus;
>>> 8) užtikrinti, kad jūrų krovinių krovos darbus atliktų tik šios dalies 4 punkte nustatytus reikalavimus atitinkantys specialistai, nepriklausomai nuo to, ar jie yra įdarbinti ūkio subjekto, ar pasitelkti šio straipsnio [[7 dalyje]] nustatytomis sąlygomis.
5. Ūkio subjektas, siekiantis įgyti ar jau įgijęs teisę vykdyti pavojingųjų ar aplinką teršiančių jūrų krovinių krovos iš laivų ir į laivus veiklą, turi atitikti visus ši […]
1) atitikti reikalavimus, nustatytus šio straipsnio 4 dalyje;
2) užtikrinti, kad visi krovos darbus atliksiantys specialistai būtų supažindinti su pavojingojo ar aplinką teršiančio jūrų krovinio savybėmis ir specifika, nurodytomis š […]
3) turėti Lietuvos Respublikos atliekų tvarkymo įstatymo 4 straipsnio 1 dalyje nurodytą rašytinės formos sutartį dėl atliekų naudojimo ir (ar) šalinimo su atliekų tvarkyt […]
6. Ūkio subjektas, siekiantis įgyti ar jau įgijęs teisę vykdyti jūrininkų įdarbinimo tarpininkavimo arba jūrininkų įdarbinimo laivuose veiklą, turi atitikti visus šiuos r […]
1) vykdyti jūrininkų įdarbinimo tarpininkavimo arba jūrininkų įdarbinimo laivuose veiklą Lietuvos Respublikoje;
2) turėti bendradarbiavimo su laivybos bendrove sutartį dėl jūrininkų įdarbinimo ar kitą dokumentą, patvirtinantį ketinimą sudaryti tokią sutartį; bendradarbiavimo su lai […]
3) užtikrinti, kad vykdant veiklą būtų kaupiami ir tvarkomi duomenys apie ūkio subjekto įdarbintus jūrininkus, ir valstybės institucijų reikalavimu teikti joms šiuos duom […]
4) turėti ūkio subjekte įdarbintą (‑ų) asmenį (‑ų), išmanantį (‑ių) saugios laivybos reikalavimus, susijusius su jūrininkų rengimu, atestavimu, budėjimu laive ir jūrinink […]
5) užtikrinti 2006 m. Konvencijos dėl darbo jūrų laivyboje A1.4 standarto 5 dalies nuostatų įgyvendinimą.
7. Ūkio subjektas, įgijęs teisę vykdyti šio įstatymo 36 straipsnio 4 ir (ar) 5 punktuose nurodytas (‑ą) veiklas (‑ą), turi teisę pasitelkti kito ūkio subjekto darbuotojus […]
1) tarp ūkio subjekto, įgijusio teisę vykdyti šio įstatymo 36 straipsnio 4 ir (ar) 5 punktuose nurodytas (‑ą) veiklas (‑ą), ir kito ūkio subjekto turi būti sudaryta pasla […]
2) krovos darbus vykdantys kito ūkio subjekto specialistai turi atitikti šio straipsnio 4 dalies 4 punkte nustatytus reikalavimus arba būti apmokyti pagal ūkio subjekto,  […]
3) kitas ūkio subjektas turi atitikti šio straipsnio 4 dalies 7 punkto reikalavimus arba ūkio subjekto, įgijusio teisę vykdyti šio įstatymo 36 straipsnio 4 ir (ar) 5 punk […]
4) už kito ūkio subjekto pagal paslaugų teikimo sutartį vykdomą jūrų krovinių krovą iš laivų ir į laivus ir atitiktį šiai veiklai nustatytiems reikalavimams visais atveja […]
8. Pagal šio straipsnio 7 dalyje nustatytas sąlygas kito ūkio subjekto vykdoma jūrų krovinių krovos iš laivų ir į laivus veikla nelaikoma teisės vykdyti šio įstatymo 36 s […]
9. Pagalbiniai krovos darbai, reikalingi ūkio subjekto pagrindinei veiklai vykdyti ir apimantys tik ūkio subjekto gaminių ir (ar) žaliavų krovos darbus, nėra laikomi šio  […]

### d6bb06b4827f
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 37 str. 4 d. 8 p. siunčia į 37 str. 7 d., o 37 str. 7 d. 2 p. ( saugios laivybos įstatymas) siunčia atgal į 37 str. 4 d. 4 p.
Reference: „7 dalyje“ at 37 str. 4 d. 8 p.
The other provision (37 str. 7 d. 2 p.): 2) krovos darbus vykdantys kito ūkio subjekto specialistai turi atitikti šio straipsnio 4 dalies 4 punkte nustatytus reikalavimus arba būti apmokyti pagal ūkio subjekto, įgijusio teisę vykdyti šio įstatymo 36 straipsnio 4 ir (ar) 5 punktuose nurodytas (‑ą) veiklas (‑ą), patvirtintus jūrų krovinių krovos darbų reikalavimus, įskaitant mokymus pagal krovos įrangos gamintojo instrukcijas;
Adopted / register number of the citing law: Lietuvos Respublikos saugios laivybos įstatymas

---

## Lietuvos Respublikos pilietybės įstatymas
Citing article, whole:
7 straipsnis. Atvejai, kai Lietuvos Respublikos pilietis gali būti kartu ir kitos valstybės pilietis
¶1 Lietuvos Respublikos pilietis gali būti kartu ir kitos valstybės pilietis, jeigu jis atitinka bent vieną iš šių sąlygų:
1) Lietuvos Respublikos pilietybę ir kitos valstybės pilietybę įgijo gimdamas;
>>> 2) yra asmuo, ištremtas iš okupuotos Lietuvos Respublikos iki 1990 m. kovo 11 d.;
>>> 3) yra asmuo, išvykęs iš Lietuvos iki 1990 m. kovo 11 d.;
4) yra šio straipsnio 2 ar 3 punkte nurodyto asmens palikuonis;
5) sudarydamas santuoką su kitos valstybės piliečiu dėl to savaime (ipso facto) įgijo tos valstybės pilietybę;
6) yra asmuo, įvaikintas Lietuvos Respublikos piliečių (piliečio), iki jam sukako 18 metų, ir dėl to įgijęs Lietuvos Respublikos pilietybę pagal šio įstatymo 17 straipsnio 1 dalį;
7) yra asmuo – Lietuvos Respublikos pilietis, jeigu jį, iki jam sukako 18 metų, įvaikino kitos valstybės piliečiai (pilietis) ir dėl to jis įgijo kitos valstybės pilietybę;
8) Lietuvos Respublikos pilietybę įgijo išimties tvarka, būdamas kitos valstybės pilietis;
9) yra asmuo, kuris išsaugojo Lietuvos Respublikos pilietybę arba kuriam Lietuvos Respublikos pilietybė buvo grąžinta dėl to, kad jis turi ypatingų nuopelnų Lietuvos valstybei;
10) Lietuvos Respublikos pilietybę įgijo turėdamas pabėgėlio statusą Lietuvos Respublikoje;
11) yra asmuo, kuris gimdamas įgijo Lietuvos Respublikos pilietybę, o kitos valstybės pilietybę, iki jam sukako 18 metų, įgijo ne gimdamas.

### x14daa3bb7af
Tool says: a time limit has passed.
Details: terminas 1990-03-11 ankstesnis už priėmimo datą 2010-12-02 | limit: 1990-03-11, adopted: 2010-12-02
Adopted / register number of the citing law: Lietuvos Respublikos pilietybės įstatymas

### xc53c987460c
Tool says: a time limit has passed.
Details: terminas 1990-03-11 ankstesnis už priėmimo datą 2010-12-02 | limit: 1990-03-11, adopted: 2010-12-02
Adopted / register number of the citing law: Lietuvos Respublikos pilietybės įstatymas

---

## Lietuvos Respublikos Konstitucinio Teismo įstatymas
Citing article, whole:
4 straipsnis. Konstitucinio Teismo sudėtis ir sudarymo tvarka
¶1 Konstitucinį Teismą sudaro 9 teisėjai, skiriami devyneriems metams ir tik vienai kadencijai.
¶2 Konstitucinis Teismas kas treji metai atnaujinamas vienu trečdaliu. Konstitucinio Teismo teisėjus, taip pat ir atnaujinant Teismo sudėtį, skiria Seimas po vieną iš kandidatų, kuriuos pateikia Respublikos Prezidentas, Seimo Pirmininkas ir Aukščiausiojo Teismo pirmininkas. Teisėjų kadencijos pabaiga yra atitinkamų metų kovo mėnesio trečiasis ketvirtadienis. Valstybės pareigūnai, pagal Lietuvos Respublikos Konstituciją teikiantys Konstitucinio Teismo teisėjų kandidatūras, privalo ne vėliau kaip prieš šešis mėnesius iki teisėjų kadencijos pabaigos pateikti Seimui naujų teisėjų kandidatūras. Naujai paskirti Konstitucinio Teismo teisėjai Seime prisiekia paskutinę iki jų kadencijos pradžios darbo dieną. Nustatytu laiku nepaskyrus naujo teisėjo, jo pareigas eina kadenciją baigęs teisėjas tol, kol bus paskirtas ir prisieks naujas teisėjas.
¶3 Kai Konstitucinio Teismo teisėjo įgaliojimai nutrūksta pirma laiko, į laisvą vietą likusiam kadencijos laikui nustatyta bendra tvarka skiriamas naujas teisėjas. Jeigu toks teisėjas šias pareigas ėjo ne ilgiau kaip šešerius metus, tai jis po ne mažesnės kaip trejų metų pertraukos gali eiti Konstitucinio Teismo teisėjo pareigas dar vieną kadenciją.
>>> ¶4 Konstitucinio Teismo pirmininką iš šio teismo teisėjų skiria Seimas Respublikos Prezidento teikimu.

### 9d4cc23869e5
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“, kuri paskutinį teisės aktą registre priėmė 2013-12-04
Register: „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“ adopted 583 acts, the first 2003-11-10, the last 2013-12-04.
Adopted / register number of the citing law: Lietuvos Respublikos Konstitucinio Teismo įstatymas
