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

## Lietuvos Respublikos statybos įstatymas
Citing article, long: the part in question whole, the rest shortened:
27 straipsnis. Statybą leidžiantys dokumentai
1. Statybą leidžiantys dokumentai yra:
1) leidimas statyti naują statinį:
a) naujo ypatingojo ir neypatingojo statinio statybai;
b) naujo nesudėtingojo gyvenamosios paskirties statinio statybai;
c) naujo nesudėtingojo II grupės statinio statybai mieste;
d) naujo nesudėtingojo II grupės statinio statybai konservacinės apsaugos prioriteto ar kompleksinėje saugomoje teritorijoje, gamtos paveldo objekto, valstybinio parko, v […]
e) naujo nesudėtingojo II grupės statinio statybai Pasaulio paveldo sąraše įrašytų kultūros ir gamtos paveldo objektų ar vietovių teritorijoje;
f) naujo nesudėtingojo II grupės statinio statybai kultūros paveldo objekto teritorijoje ar kultūros paveldo vietovėje;
2) leidimas rekonstruoti statinį:
a) ypatingajam ar neypatingajam statiniui rekonstruoti;
b) nesudėtingajam gyvenamosios paskirties statiniui rekonstruoti;
c) nesudėtingajam II grupės statiniui rekonstruoti mieste;
d) nesudėtingajam II grupės statiniui rekonstruoti konservacinės apsaugos prioriteto ar kompleksinėje saugomoje teritorijoje, gamtos paveldo objekto, valstybinio parko, v […]
e) nesudėtingajam II grupės statiniui rekonstruoti Pasaulio paveldo sąraše įrašytų kultūros ir gamtos paveldo objektų ar vietovių teritorijoje;
f) nesudėtingajam II grupės statiniui rekonstruoti kultūros paveldo objekto teritorijoje ar kultūros paveldo vietovėje;
g) rekonstruojant nesudėtingąjį statinį į neypatingąjį ar ypatingąjį statinį;
3) leidimas atnaujinti (modernizuoti) ypatingąjį ar neypatingąjį statinį, kai atliekamas esminis statinio išvaizdos keitimas (esminiu statinio išvaizdos keitimu laikomi p […]
4) leidimas atlikti statinio kapitalinį remontą:
a) ypatingajam ar neypatingajam statiniui konservacinės apsaugos prioriteto ar kompleksinėje saugomoje teritorijoje, kai atliekamas esminis statinio išvaizdos keitimas (e […]
b) kultūros paveldo statiniui;
c) ypatingajam ar neypatingajam statiniui kultūros paveldo objekto teritorijoje ar kultūros paveldo vietovėje, kai atliekamas esminis statinio išvaizdos keitimas;
d) atliekant nesudėtingojo statinio kapitalinį remontą, kai keičiama statinio kategorija į neypatingąjį ar ypatingąjį statinį;
5) leidimas atlikti statinio paprastąjį remontą:
a) ypatingajam ar neypatingajam statiniui konservacinės apsaugos prioriteto ar kompleksinėje saugomoje teritorijoje, kai atliekamas esminis statinio išvaizdos keitimas;
b) Neteko galios nuo 2026-11-01
Papunkčio naikinimas:
c) ypatingajam ar neypatingajam statiniui kultūros paveldo objekto teritorijoje ar kultūros paveldo vietovėje, kai atliekamas esminis statinio išvaizdos keitimas;
d) valstybei svarbaus kultūrinio objekto statiniui, patvirtintam Vyriausybės nutarimu;
e) branduolinės energetikos objekto statiniui;
f) atliekant nesudėtingojo statinio paprastąjį remontą, kai keičiama statinio kategorija į neypatingąjį ar ypatingąjį statinį;
6) leidimas pakeisti statinio arba jo dalies paskirtį, kai dėl to keičiasi statinio ar jo dalies priskyrimas atitinkamai statinių ar patalpų paskirties grupei;
6^1) leidimas formuoti nekilnojamojo turto kadastro objektus:
>>> a) atliekant šio įstatymo [[28 straipsnyje]] nustatyta tvarka užbaigto pastato padalijimą, atidalijimą, sujungimą, perdalijimą (amalgamaciją);
b) šio įstatymo 28 straipsnyje nustatyta tvarka užbaigtame statinyje atskirais nekilnojamojo turto kadastro objektais formuojant naujas patalpas, atliekant atskirais neki […]
7) leidimas nugriauti statinį:
a) ypatingąjį statinį;
b) neypatingąjį statinį, pastatytą anksčiau kaip prieš 50 metų arba patenkantį į kultūros paveldo objekto teritoriją ar kultūros paveldo vietovę;
27 straipsnio 1 dalies 7 punkto redakcija, įsigaliojanti 2027-01-01:
7) leidimas nugriauti statinį – ypatingojo ar neypatingojo statinio griovimui, išskyrus atvejus, kai statinys griaunamas vykdant teismo sprendimą ar Valstybinės teritorij […]
27 straipsnio 1 dalies 7 punkto redakcija, įsigaliojanti 2027-01-02:
7) leidimas nugriauti ypatingąjį statinį;
8) leidimas tęsti sustabdytą statybą, išskyrus atvejus, kai statyba tęsiama pašalinus savavališkos statybos padarinius.“.
1^1. Nereikia gauti statybą leidžiančio dokumento, bet privaloma pranešti apie statybos pradžią, pateikiant šio įstatymo 27^2 straipsnio 5 ar 5^1 dalyse išvardytus dokume […]
1) daugiabučio namo, viešojo pastato kapitaliniam remontui, išskyrus šio straipsnio 1 dalies 4 punkte nurodytus atvejus (kai privalomas statybą leidžiantis dokumentas);
2) daugiabučiame name ar viešajame pastate įrengiant, pertvarkant, išmontuojant pastato dujų, šildymo, aprūpinimo karštu vandeniu ar elektros bendrąsias inžinerines siste […]
3) statant naują nesudėtingąjį II grupės statinį kultūros paveldo objekto ar kultūros paveldo vietovės apsaugos zonoje;
4) statant naują nesudėtingąjį II grupės statinį magistralinio dujotiekio vietovės klasių teritorijoje;
5) rekonstruojant nesudėtingąjį II grupės statinį kultūros paveldo objekto ar kultūros paveldo vietovės apsaugos zonoje;
6) rekonstruojant nesudėtingąjį II grupės statinį magistralinio dujotiekio vietovės klasių teritorijoje;
7) griaunant neypatingąjį statinį, pastatytą ne anksčiau kaip prieš 50 metų arba nepatenkantį į kultūros paveldo objekto teritoriją ar kultūros paveldo vietovę;
8) statant naują statinį, rekonstruojant statinį, kuris skirtas Investicijų įstatyme nurodytiems stambiems projektams, išskyrus stambius projektus, Vyriausybės nutarimu p […]
9) atnaujinant (modernizuojant) ypatingąjį ar neypatingąjį statinį, išskyrus šio straipsnio 1 dalies 3 punkte nurodytus atvejus (kai privalomas statybą leidžiantis dokume […]
1^2. Šio įstatymo nustatyta tvarka nereikia gauti statybą leidžiančio dokumento ir (ar) pranešti apie statybos pradžią:
1) kai statyba vykdoma krašto apsaugos tikslams skirtose teritorijose;
2) kai statomas statinys, kuris skirtas Investicijų įstatyme nurodytiems stambiems projektams, Vyriausybės nutarimu pripažintiems užtikrinančiais neatidėliotinus valstybė […]
3) kai įgyvendinami gynybos ir saugumo pramonės projektai;
4) kai būtina skubiai atlikti statybos darbus, reikalingus avarijos grėsmei ar jos padariniams pašalinti.
2. Statybą leidžiančius dokumentus, išskyrus šio straipsnio 3 dalyje ir kituose Lietuvos Respublikos įstatymuose nurodytus dokumentus, išduoda savivaldybės meras ar jo įg […]
3. Statybą leidžiančius dokumentus Lietuvos Respublikos teritoriniuose vandenyse, išskirtinėje ekonominėje zonoje ir kontinentiniame šelfe (įskaitant atvejus, kai projekt […]
3^1. Naujų ypatingųjų ir neypatingųjų statinių statybai pajūrio juostos sausumos dalyje (nuo Latvijos Respublikos valstybės sienos iki Klaipėdos valstybinio jūrų uosto ši […]
4. Jeigu statinys statomas kelių savivaldybių teritorijoje, kiekvienos savivaldybės meras ar jo įgaliotas savivaldybės administracijos valstybės tarnautojas išduoda stati […]
5. Statybą leidžiančiam dokumentui, išskyrus šio straipsnio 1 dalies 8 punkte nurodytą dokumentą, gauti pateikiami šie dokumentai:
1) prašymas;
2) šio įstatymo 24 straipsnio 1 dalyje nurodytas atitinkamas statinio projektas (statinio projekto rengimo pirmuoju etapu rengiamas dokumentas – projektiniai pasiūlymai), […]
3) nekilnojamojo kultūros paveldo vertinimo tarybos, sudaromos Nekilnojamojo kultūros paveldo apsaugos įstatymo nustatyta tvarka, išvada arba regioninės architektūros tar […]
4) žemės sklypo bendraturčių rašytinis sutikimas, jeigu žemės sklypas jiems priklauso bendrosios nuosavybės teise, išskyrus atvejį, kai žemės sklypas bendrosios dalinės n […]
5) statytojo (užsakovo) įgaliojimas raštu pateikti prašymą – jeigu prašymą teikia įgaliotas asmuo;
6) kai žemės sklype (teritorijoje), kurio nuosavybės teise ar kita valdymo ir naudojimo teise nevaldo statytojas (užsakovas), numatoma vykdyti statybos darbus ir šio įsta […]
7) statinio (jo dalies) bendraturčių rašytinis sutikimas ar butų ir kitų patalpų savininkų protokolinio sprendimo dėl šio straipsnio 1 dalyje nurodytų statybos darbų atli […]
8) statybos techniniuose reglamentuose nurodytų subjektų rašytiniai pritarimai projektiniams pasiūlymams statybos techniniuose reglamentuose nustatytais atvejais;
9) statinio kadastro duomenų byla, išskyrus šio straipsnio 1 dalies 1 punkte nurodytą atvejį;
10) šio straipsnio 18 ir 19 dalyse nustatytais atvejais dokumentas, patvirtinantis šio įstatymo 1 priede nurodytos įmokos už savavališkos statybos įteisinimą sumokėjimą,  […]
11) statinio projekto pakeitimų pagal gautus motyvuotus nepritarimo statinio projektui argumentus aprašymas (pakartotinio prašymo teikimo atveju);
12) statinio projektuotojo civilinės atsakomybės privalomojo draudimo dokumento kopija (kai toks draudimas privalomas). Kai statytojas (užsakovas) sudaro sutartis su skir […]
13) Neteko galios nuo 2024-11-01
14) žemės sklypo savininko, valstybinės ar savivaldybės žemės patikėtinio sutikimas dėl Specialiųjų žemės naudojimo sąlygų įstatyme nurodytų teritorijų, kuriose taikomos  […]
15) visuomenės informavimo apie numatomą statinių projektavimą dokumentai;
16) kai valstybinės žemės patikėtinis yra statybą leidžiantį dokumentą išduodanti institucija, statytojo prašymas pritarti statinių valstybinėje žemėje statybai, jeigu ši […]
17) Vyriausybės įgaliotos institucijos išduota pažyma dėl pajamų iš žemės ūkio veiklos, kai prašoma statybą leidžiančio dokumento ūkininko sodybos statybai pagal Ūkininko […]
6. Neteko galios 2019-01-01.
7. Leidimui tęsti sustabdytą statybą gauti pateikiami dokumentai, patvirtinantys, kad statybos sustabdymo priežastys pašalintos.
8. Jeigu pateikti ne visi statybą leidžiančiam dokumentui išduoti privalomi dokumentai ir (ar) prašantis išduoti statybą leidžiantį dokumentą asmuo negali įgyvendinti sta […]
9. Šio įstatymo 24 straipsnio 1 dalyje nurodytų statinio projektų (statinio projekto rengimo pirmuoju etapu rengiamo dokumento – projektinių pasiūlymų) sprendinių atitikt […]
9^1. Jeigu savivaldybės vyriausiasis architektas, prieš priimdamas sprendimą pritarti ar nepritarti projektiniams pasiūlymams, padaro išvadą, kad statinio architektūros s […]
10. Savivaldybių administracijos paveldosaugos padaliniai tikrina statinio projektų atitiktį nekilnojamojo kultūros paveldo apsaugą ir tvarkybą reglamentuojantiems teisės […]
11. Kai šio įstatymo nustatytais atvejais statybą leidžiančius dokumentus išduoda Valstybinė teritorijų planavimo ir statybos inspekcija prie Aplinkos ministerijos, staty […]
12. Projektiniams pasiūlymams patikrinti, skaičiuojant nuo juos privalančių patikrinti subjektų paskelbimo Lietuvos Respublikos statybos leidimų ir statybos valstybinės p […]
1) 20 darbo dienų – ypatingojo statinio statybos ir rekonstravimo atveju;
2) 10 darbo dienų – kitais, negu nurodyti šios dalies 1 punkte, atvejais.
12^1. Šio straipsnio 9^1 dalyje nurodytu atveju, kai savivaldybės vyriausiasis architektas kreipiasi į regioninę architektūros tarybą, šio straipsnio 12 dalyje nurodytas  […]
13. Šio straipsnio 1 dalies 1–7 punktuose nurodyti statybą leidžiantys dokumentai išduodami, savivaldybės administracijos valstybės tarnautojui statybą leidžiančių dokume […]
14. Kai statybą leidžiančius dokumentus šio įstatymo nustatytais atvejais išduoda Valstybinė teritorijų planavimo ir statybos inspekcija prie Aplinkos ministerijos, šio s […]
15. Laikoma, kad statybą leidžiantis dokumentas yra išduotas ir galiojantis, jeigu jo duomenys įregistruoti ir apie jo išdavimą visuomenė informuota paskelbiant šio strai […]
15^1. Apie statybą leidžiančio dokumento išdavimą, išskyrus Valstybės ir tarnybos paslapčių įstatymo nustatyta tvarka įslaptintus statinio projekto dokumentus ir informac […]
15^2. Šio straipsnio 15^1 dalyje nurodytų duomenų (dokumentų) skelbimas Lietuvos Respublikos statybos leidimų ir statybos valstybinės priežiūros informacinėje sistemoje „ […]
16. Šiame straipsnyje nurodytos statybą leidžiančio dokumento išdavimo procedūros neatliekamos ir statybą leidžiantis dokumentas neišduodamas, jeigu:
1) iš Valstybinės teritorijų planavimo ir statybos inspekcijos prie Aplinkos ministerijos gauta informacija, kad žemės sklype (ar žemės sklypo dalyje, jeigu žemės sklypą  […]
2) prašantis išduoti statybą leidžiantį dokumentą asmuo neturi teisės būti statytoju pagal šio įstatymo 3 straipsnio 2 dalies 1 ir 3 punktuose nustatytus reikalavimus;
3) kai nepateiktas žemės sklypo savininko, valstybinės ar savivaldybės žemės patikėtinio sutikimas dėl Specialiųjų žemės naudojimo sąlygų įstatyme nurodytų teritorijų, ku […]
17. Neteko galios nuo 2023-05-01.
18. Savivaldybės meras ar jo įgaliotas išduoti statybą leidžiantį dokumentą savivaldybės administracijos valstybės tarnautojas, nagrinėdamas prašymą dėl statybą leidžianč […]
19. Jeigu asmuo, siekiantis gauti statybą leidžiantį dokumentą, prašyme ar su prašymu pateiktuose dokumentuose nurodo, kad atliko savavališkus statybos darbus, statybą le […]
20. Prašymų išduoti statybą leidžiantį dokumentą turinį, prašant išduoti statybą leidžiantį dokumentą pateikiamo statinio projekto apimtį, esminių statinio architektūros  […]
21. Statybą leidžiančių dokumentų apskaitą ir statistines ataskaitas tvarko šiuos dokumentus išduodančios institucijos. Leidimų statyti, rekonstruoti, atlikti kapitalinį  […]
22. Statyba be galiojančio statybą leidžiančio dokumento (kai jis privalomas) ir (ar) nepranešus apie statybos pradžią (kai tai privaloma) draudžiama.
23. Statybą leidžiančio dokumento galiojimas panaikinamas:
1) įsiteisėjusiu teismo sprendimu;
2) viešojo administravimo subjekto, išdavusio šio straipsnio 1 dalies 1–7 punktuose nurodytus statybą leidžiančius dokumentus, sprendimu šiais atvejais: jeigu, pakeitus e […]
3) Valstybinės teritorijų planavimo ir statybos inspekcijos prie Aplinkos ministerijos sprendimu – leidimo tęsti sustabdytą statybą, jeigu statinio statyba po šio statybą […]
4) Neteko galios nuo 2024-11-01
24. Kreiptis į teismą dėl statybą leidžiančio dokumento galiojimo panaikinimo turi teisę asmenys, kurių teisės ir teisėti interesai pažeidžiami, šių asmenų skundų pagrind […]
25. Statytojas (užsakovas) turi teisę teikti prašymus išduoti statybą leidžiančius dokumentus per Lietuvos Respublikos statybos leidimų ir statybos valstybinės priežiūros […]
26. Už statybą leidžiančių dokumentų išdavimo tvarkos pažeidimus pagal kompetenciją atsako asmenys, privalantys patikrinti ar tikrinę projektinius pasiūlymus ir įgalioti  […]
27. Sprendimą neišduoti statybą leidžiantį dokumentą statytojas (užsakovas) turi teisę apskųsti teismui. Atsakovais šiose bylose laikomi asmenys, nepritarę statybą leidži […]
28. Statybą leidžiančio dokumento išdavimo proceso metu iki statybą leidžiančio dokumento išdavimo neteisėtai priimtus administracinius sprendimus administracine tvarka p […]
29. Leidimas statyti, rekonstruoti, atlikti kapitalinį remontą ar griauti branduolinės energetikos objekto statinius išduodamas Lietuvos Respublikos branduolinės energijo […]
30. Statybą leidžiantis dokumentas kultūros paveldo statinio statybos darbams atlikti išduodamas šio įstatymo ir Nekilnojamojo kultūros paveldo apsaugos įstatymo nustatyt […]
31. Laikinųjų statinių naudojimo terminas gali būti pratęstas suinteresuotųjų asmenų prašymu. Laikinųjų statinių naudojimo termino pratęsimo tvarką nustato aplinkos minis […]
32. Statybą leidžiantis dokumentas išduodamas visų statytojų (užsakovų) vardu.
33. Jeigu, išdavus statybą leidžiantį dokumentą, keičiasi esminiai statinio projekto sprendiniai, norint tęsti statybą, šio įstatymo 37 straipsnyje nustatyta tvarka apie  […]
1) keičiama inžinerinių tinklų ar susisiekimo komunikacijų trasos (jos dalies) vieta ar ilgis;
2) iki 2 m keičiama statinio, išskyrus inžinerinius tinklus ir susisiekimo komunikacijas, vieta žemės sklype (teritorijoje) (paslinkto statinio išorės kontūras negali būt […]
3) iki 2 m didinami arba neribotai mažinami statinio, išskyrus inžinerinius tinklus ir susisiekimo komunikacijas, išorės matmenys ir nedidinamas statinio aukštų skaičius, […]
4) keičiamos statinio laikančiosios konstrukcijos ar jų išdėstymas;
5) neatliekamas esminis statinio išvaizdos keitimas;
6) mažinamas pastatų ir (ar) patalpų nekilnojamojo turto kadastro objektų kiekis;
7) statinio kategorija keičiama į žemesnę (iš ypatingojo statinio į neypatingąjį ar nesudėtingąjį statinį arba iš neypatingojo statinio į nesudėtingąjį statinį).
33^1. Kai statybą leidžiantis dokumentas neišduodamas, bet privaloma pranešti apie statybos pradžią šio įstatymo 27 straipsnio 1^1 dalyje nurodytais atvejais, jeigu po pr […]
33^2. Pakeitus statinio projekto sprendinius (įskaitant atvejus, kai dėl sprendinių pakeitimo neprivaloma gauti naujo statybą leidžiančio dokumento ir (ar) iš naujo prane […]
34. Neturint statybą leidžiančio dokumento gali būti pradėti statyti statiniai, kurie, priėmus sprendimą Lietuvos Respublikoje įvesti nepaprastąją padėtį, Vyriausybės spr […]

### a3f9859a2294
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 27 str. 1 d. 6^1 p. siunčia į 28 str., o 28 str. 3 d. ( statybos įstatymas) siunčia atgal į 27 str. 1 d. 5 p.
Reference: „28 straipsnyje“ at 27 str. 1 d. 6^1 p.
The other provision (28 str. 3 d.): Deklaracija apie statybos užbaigimą surašoma, statinio projekto (jo dalies) ekspertizės rangovas arba statinio (jo dalies) ekspertizės rangovas tvirtina deklaraciją apie statybos užbaigimą ir ši deklaracija Lietuvos Respublikos statybos leidimų ir statybos valstybinės priežiūros informacinėje sistemoje „Infostatyba“ registruojama užbaigus kitus, negu nurodyti šio straipsnio 2 dalyje, statybos darbus, kuriems buvo išduoti šio įstatymo 27 straipsnio 1 dalies 1–7 punktuose nurodyti statybą leidžian
Adopted / register number of the citing law: Lietuvos Respublikos statybos įstatymas

---

## Lietuvos Respublikos iš valstybės ir savivaldybių biudžetų išlaikomų įstaigų ir akcinės bendrovės "Lietuvos energija" skolų pripažinimo valstybės vidaus skola i
Citing article, whole:
1 straipsnis. Įstatymo paskirtis
>>> ¶1 Šio įstatymo paskirtis - iš valstybės ir savivaldybių biudžetų išlaikomų įstaigų skolas, susidariusias iki 1997 m. sausio 1 d., ir akcinės bendrovės “Lietuvos energija” skolas, susidariusias 1996 m. ketvirtame ketvirtyje, pripažinti valstybės vidaus skola ir nustatyti šios skolos padengimo tvarką.

### xf626e82b3fd
Tool says: a time limit has passed.
Details: terminas 1997-01-01 ankstesnis už priėmimo datą 1997-05-20 | limit: 1997-01-01, adopted: 1997-05-20
Adopted / register number of the citing law: Lietuvos Respublikos iš valstybės ir savivaldybių biudžetų išlaikomų įstaigų ir akcinės bendrovės "Lietuvos energija" skolų pripažinimo valstybės vidaus skola ir šios skolos padengimo įstatymas

---

## Lietuvos Respublikos Konstitucinio Teismo įstatymas
Citing article, whole:
15 straipsnis. Konstitucinio Teismo teisėjų teisė dalyvauti valstybės institucijų posėdžiuose
>>> ¶1 Konstitucinio Teismo pirmininkas ir teisėjai turi teisę dalyvauti Lietuvos Respublikos Seimo, jo komitetų ir komisijų posėdžiuose, Vyriausybės, Visuotinio teisėjų susirinkimo, prokuratūros bei kitų teisinių institucijų posėdžiuose.

### da720674f7a1
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“, kuri paskutinį teisės aktą registre priėmė 2013-12-04
Register: „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“ adopted 583 acts, the first 2003-11-10, the last 2013-12-04.
Adopted / register number of the citing law: Lietuvos Respublikos Konstitucinio Teismo įstatymas

---

## Lietuvos Respublikos Konstitucinio Teismo įstatymas
Citing article, whole:
14 straipsnis. Konstitucinio Teismo pirmininko pavadavimas
>>> ¶1 Nutrūkus Konstitucinio Teismo teisėjo – šio teismo pirmininko įgaliojimams šio įstatymo 11 straipsnio pirmosios dalies 1, 3 ir 4 punktuose nurodytais pagrindais arba kai Konstitucinio Teismo pirmininkas laikinai negali eiti savo pareigų, Konstitucinio Teismo pirmininko pareigas laikinai eina Konstitucinio Teismo pirmininko paskirtas Konstitucinio Teismo teisėjas.
>>> ¶2 Kai nėra Konstitucinio Teismo pirmininko ar jo paskirto eiti šias pareigas teisėjo, Konstitucinio Teismo pirmininko pareigas laikinai eina vyriausias pagal amžių Konstitucinio Teismo teisėjas.
>>> ¶3 Laikinai eiti Konstitucinio Teismo pirmininko pareigas gali Konstitucinio Teismo teisėjas, ne mažiau kaip 3 metus einantis Konstitucinio Teismo teisėjo pareigas.

### 80fd8bf3fe2e
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“, kuri paskutinį teisės aktą registre priėmė 2013-12-04
Register: „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“ adopted 583 acts, the first 2003-11-10, the last 2013-12-04.
Adopted / register number of the citing law: Lietuvos Respublikos Konstitucinio Teismo įstatymas

### 4aa0efc43b05
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“, kuri paskutinį teisės aktą registre priėmė 2013-12-04
Register: „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“ adopted 583 acts, the first 2003-11-10, the last 2013-12-04.
Adopted / register number of the citing law: Lietuvos Respublikos Konstitucinio Teismo įstatymas

### dba2ac9c7272
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“, kuri paskutinį teisės aktą registre priėmė 2013-12-04
Register: „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“ adopted 583 acts, the first 2003-11-10, the last 2013-12-04.
Adopted / register number of the citing law: Lietuvos Respublikos Konstitucinio Teismo įstatymas

---

## Lietuvos Respublikos Konstitucinio Teismo įstatymas
Citing article, whole:
45 straipsnis. Teisminio posėdžio pirmininkas
>>> ¶1 Teisminiame posėdyje pirmininkauja Konstitucinio Teismo pirmininkas, o jei jo nėra, jo pareigas laikinai einantis Konstitucinio Teismo teisėjas, o jei ir jų nėra - Konstitucinio Teismo išrinktas teisėjas, tačiau ne teisėjas pranešėjas.
¶2 Posėdžio pirmininkas vadovauja posėdžiui, imasi priemonių visoms bylos aplinkybėms visapusiškai, iki galo ir objektyviai ištirti; šalina iš proceso visa tai, kas nesusiję su nagrinėjamu klausimu; nutraukia proceso dalyvius, jeigu jie kalba apie klausimus, nesusijusius su nagrinėjama byla arba nežinybingus Konstituciniam Teismui; atima iš kalbėtojų žodį, kai jie savavališkai pradeda kalbėti, kai neįvykdo posėdžio pirmininko reikalavimų, kai kalba šiurkščiai ar įžeidžiančiai arba kai rodo nepagarbą Konstitucijai ar valstybės konstitucinei santvarkai.
¶3 Posėdžio pirmininkas turi teisę pašalinti iš posėdžių salės kiekvieną, kas pažeidžia tvarką arba neklauso jo reikalavimų. Dalyvaujantį byloje asmenį galima pašalinti Teismo sprendimu, kai jo nepaveikia posėdžio pirmininko įspėjimas.
¶4 Posėdžio pirmininkas įspėja esančius posėdžių salėje asmenis, jeigu jų elgesys trukdo vesti posėdį, kad pakartotinai pažeidus tvarką jie gali būti pašalinti iš salės.
¶5 Posėdžio pirmininkas skelbia posėdžio pertrauką, kai jos reikia poilsiui, kai dalyvaujantiems byloje asmenims būtina pasirengti baigiamajai kalbai, kai pasibaigia darbo laikas, kai kliudoma normaliai dirbti ir kitais atvejais.

### 6ada3bcc36ff
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“, kuri paskutinį teisės aktą registre priėmė 2013-12-04
Register: „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“ adopted 583 acts, the first 2003-11-10, the last 2013-12-04.
Adopted / register number of the citing law: Lietuvos Respublikos Konstitucinio Teismo įstatymas

---

## LIETUVOS RESPUBLIKOS REGLAMENTUOJAMŲ PROFESINIŲ KVALIFIKACIJŲ PRIPAŽINIMO ĮSTATYMAS 2008 m. balandžio 3 d. Nr. X-1478 Vilnius
Citing article, whole:
23 straipsnis. Gydytojų specialistų rengimas
1. Į gydytojų specialistų studijas leidžiama priimti asmenis, baigusius šio įstatymo 22 straipsnio 2 dalyje nurodytą pagrindinį medicinos gydytojų rengimą, kurio metu rengiamas asmuo įgijo atitinkamų pagrindinių medicinos žinių, ir turinčius dokumentą, patvirtinantį jo baigimą.
2. Gydytojų specialistų rengimą sudaro teorinis ir praktinis rengimas universitete arba medicinos mokomojoje ligoninėje, arba sveikatos priežiūros įstaigoje, kurią tokiam rengimui patvirtina kompetentinga institucija.
3. Gydytojų specialistų studijų programų trukmė turi būti ne trumpesnė, negu nurodyta šio įstatymo 3 priedo 3.1.3 papunktyje.
4. Gydytojų specialistų rengimą turi prižiūrėti kompetentingos institucijos. Į gydytojų specialistų rengimą įeina rengiamo gydytojo specialisto asmeninis dalyvavimas atitinkamos institucijos veikloje ir atsakomybė už suteiktas paslaugas.
5. Gydytojai specialistai turi būti rengiami pagal nuolatinę studijų formą specializuotose įstaigose, kurias pripažįsta kompetentingos institucijos. Šio straipsnio 2 dalyje nurodytos įstaigos padalinys, kuriame rengiami gydytojai specialistai, turi dalyvauti visų rūšių medicinos veikloje, įskaitant darbą pagal iškvietimą (budėjimą), o visa rengiamo specialisto profesinė veikla nustatyta tvarka turi būti skirta mokytis praktiškai ir teoriškai visą darbo savaitę ir visus metus. Už tokį darbą turi būti tinkamai atlyginama.
>>> 6. Lietuvos Respublikos kompetentinga institucija gali leisti iš dalies netaikyti reikalavimo baigti tam tikras gydytojų specialistų studijų programas, nurodytas šio įstatymo 3 priedo 3.1.3 papunktyje, kiekvieną atvejį įvertinusi atskirai, su sąlyga, kad ta studijų programos dalis buvo užbaigta pagal kitą gydytojų specialistų studijų programą, nurodytą šio įstatymo 3 priedo 3.1.3 papunktyje, kurią užbaigęs tas asmuo jau įgijo profesinę kvalifikaciją toje valstybėje narėje. Lietuvos Respublikos kompetentinga institucija, priimdama atitinkamus teisės aktus, užtikrina, kad taikoma išimtis sudarytų ne daugiau kaip pusę gydytojų specialistų studijų programos būtiniausios trukmės.
7. Lietuvos Respublikos kompetentinga institucija, taikydama šio straipsnio 6 dalį, turi pranešti Europos Komisijai ir kitoms valstybėms narėms apie atitinkamus šio straipsnio 6 dalyje nurodytus teisės aktus ir tokios dalinės išimties taikymo priežastis.
8. Gydytojus specialistus rengiančios institucijos išduoda gydytojo specialisto formalios kvalifikacijos įrodymą tik tokiu atveju, jeigu turimas šio įstatymo 3 priedo 3.1.1 papunktyje nurodytas pagrindinių medicinos studijų formalios kvalifikacijos įrodymas.

### x6e7c6e19254
Tool says: a time limit has passed.
Details: terminas 1983-12-31 ankstesnis už priėmimo datą 2008-04-03 | limit: 1983-12-31, adopted: 2008-04-03
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS REGLAMENTUOJAMŲ PROFESINIŲ KVALIFIKACIJŲ PRIPAŽINIMO ĮSTATYMAS 2008 m. balandžio 3 d. Nr. X-1478 Vilnius

### x8a9beab1b94
Tool says: a time limit has passed.
Details: terminas 1995-01-01 ankstesnis už priėmimo datą 2008-04-03 | limit: 1995-01-01, adopted: 2008-04-03
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS REGLAMENTUOJAMŲ PROFESINIŲ KVALIFIKACIJŲ PRIPAŽINIMO ĮSTATYMAS 2008 m. balandžio 3 d. Nr. X-1478 Vilnius

---

## Lietuvos Respublikos dimisijos karių laipsnių suteikimo ginkluoto pasipriešinimo (rezistencijos) dalyviams-kariams savanoriams ir prieškario Lietuvos kariuomenė
Citing article, whole:
2 straipsnis. Karių laipsnių suteikimas kariams savanoriams
1. Kariams savanoriams, kuriems ginkluoto pasipriešinimo (rezistencijos) kovų metu nebuvo suteikti jų ginkluoto pasipriešinimo struktūrose eitas pareigas atitinkantys karių ar partizanų laipsniai, suteikiami jų eitas pareigas atitinkantys Lietuvos Respublikos sausumos ir karinių oro pajėgų dimisijos karių laipsniai.
2. Karių savanorių laisvės kovotojų struktūrose eitos pareigos prilyginamos šiems Lietuvos Respublikos sausumos ir karinių oro pajėgų dimisijos karių laipsniams:
Laisvės kovotojų struktūrose Sausumos ir karinių oro
nustatytos pareigos pajėgų karių laipsniai
partizanas eilinis
grandininkas grandinis
skyrininkas, grupės vadas seržantas
būrio vado pavaduotojas, būrininkas,
skyriaus vadas vyresnysis seržantas
būrio vadas viršila
kuopos vado pavaduotojas,
kuopos vadas, rinktinės adjutantas leitenantas
rinktinės štabo skyriaus viršininkas,
tėvūnijos štabo viršininkas vyresnysis leitenantas
tėvūnijos vadas,
atskirojo būrio vadas,
apygardos adjutantas,
rinktinės vado pavaduotojas,
rinktinės štabo viršininkas kapitonas
apygardos štabo skyriaus viršininkas,
apygardos gydytojas,
apygardos kapelionas,
rinktinės vadas majoras
apygardos vado pavaduotojas,
apygardos štabo viršininkas,
srities štabo viršininkas,
politinės dalies viršininkas pulkininkas leitenantas
apygardos vadas, srities vadas pulkininkas
gynybos pajėgų vadas brigados generolas.
>>> 3. Kariams savanoriams, iki 1940 m. spalio 28 d. tarnavusiems Lietuvos kariuomenėje ar baigusiems karo mokymo įstaigas, turėjusiems kario laipsnį ir laisvės kovotojų struktūrose ėjusiems aukštesnį kario laipsnį atitinkančias pareigas, suteikiamas aukštesnis eitas pareigas atitinkantis kario laipsnis.
4. Kariams savanoriams, žuvusiems kovoje, nužudytiems ar mirusiems tardymo metu arba kalėjime (lageryje), suteikiamas ne dimisijos kario, bet kario laipsnis.
5. Laisvės kovotojų struktūrose eitas pareigas atitinkantis kario laipsnis kariams savanoriams suteikiamas neatsižvelgiant į pareigų ėjimo trukmę.
Straipsnio pakeitimas:

### x03e84b3ca5e
Tool says: a time limit has passed.
Details: terminas 1940-10-28 ankstesnis už priėmimo datą 1998-04-07 | limit: 1940-10-28, adopted: 1998-04-07
Adopted / register number of the citing law: Lietuvos Respublikos dimisijos karių laipsnių suteikimo ginkluoto pasipriešinimo (rezistencijos) dalyviams-kariams savanoriams ir prieškario Lietuvos kariuomenės kariams įstatymas

---

## Lietuvos Respublikos administracinių nusižengimų kodeksas
Citing article, whole:
68^1 straipsnis. Teisės aktų, reglamentuojančių ligų, vaistinių preparatų ir medicinos pagalbos priemonių įrašymą į Ligų ir kompensuojamųjų vaistinių preparatų joms gydyti, Kompensuojamųjų vaistinių preparatų ir Kompensuojamųjų medicinos pagalbos priemonių sąrašus, pažeidimas
¶1 Teisės aktų, reglamentuojančių ligų, vaistinių preparatų ir medicinos pagalbos priemonių įrašymą į Ligų ir kompensuojamųjų vaistinių preparatų joms gydyti, Kompensuojamųjų vaistinių preparatų ir Kompensuojamųjų medicinos pagalbos priemonių sąrašus, pažeidimas
>>> ¶2 užtraukia įspėjimą arba baudą nuolatinės komisijos, nagrinėjančios paraiškas ir dokumentus ir teikiančios siūlymus sveikatos apsaugos ministrui dėl ligų, vaistinių preparatų ar medicinos pagalbos priemonių įrašymo ar neįrašymo atitinkamai į Ligų ir kompensuojamųjų vaistinių preparatų joms gydyti, Kompensuojamųjų vaistinių preparatų ir Kompensuojamųjų medicinos pagalbos priemonių sąrašus, ir Apeliacinės komisijos, nagrinėjančios skundus dėl nuolatinės komisijos priimtų sprendimų, nariams nuo vieno šimto septyniasdešimt iki septynių šimtų eurų.

### 41c222d22b08
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Apeliacinė komisija“, kuri paskutinį teisės aktą registre priėmė 2009-08-04
Register: „Apeliacinė komisija“ adopted 18 acts, the first 2005-08-30, the last 2009-08-04.
Adopted / register number of the citing law: Lietuvos Respublikos administracinių nusižengimų kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo tvarkos įstatymas. Lietuvos Respublikos administracinių nusižengimų kodeksas

---

## Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymas
Citing article, long: the part in question whole, the rest shortened:
63 straipsnis. Karių, aprūpinimas apranga, maistu, tarnybiniais butais ir kitomis gyvenamosiomis patalpomis ir krašto apsaugos sistemos darbuotojų, vykdančių žmonių paieškos ir gelbėjimo darbus, aprūpinimas maistu
1. Karių aprūpinimo apranga sąlygas ir normas nustato Vyriausybė arba jos įgaliota institucija.
2. Privalomosios pradinės karo tarnybos kariai aprūpinami gyvenamąja patalpa kareivinėse. Aprūpinimo gyvenamąja patalpa kareivinėse tvarką nustato krašto apsaugos ministr […]
3. Kariai savanoriai ir kiti savanoriškos nenuolatinės karo tarnybos kariai, taip pat aktyviojo kariuomenės personalo rezervo kariai ir rezervo kariai, pašaukti į pratyba […]
4. Profesinės karo tarnybos kariai, jeigu jie yra perkelti iš vienos tarnybos vietovės į kitą ir toje vietovėje jie patys ar jų šeimos nariai neturi nuosavybės teise prik […]
5. Profesinės karo tarnybos kariai, kurie neturi teisės būti aprūpinti tarnybiniais butais arba kurių nėra galimybės tarnybos vietovėje apgyvendinti tarnybiniuose butuose […]
6. Neteko galios nuo 2016-07-01
7. Privalomosios pradinės karo tarnybos kariai aprūpinami maistu pagal Vyriausybės arba jos įgaliotos institucijos nustatytas fiziologines mitybos normas. Tais atvejais,  […]
8. Profesinės karo tarnybos kariai aprūpinami arba iš dalies aprūpinami maistu pagal Vyriausybės arba jos įgaliotos institucijos nustatytas fiziologines mitybos normas ar […]
9. Kariai savanoriai ir kiti savanoriškos nenuolatinės karo tarnybos kariai, taip pat aktyviojo kariuomenės personalo rezervo kariai ir rezervo kariai pratybų, mokymų ar  […]
9^1. Maitinimosi išlaidų piniginės kompensacijos dydį nustato Vyriausybė. Karių aprūpinimo maistu sąlygas, atvejus ir tvarką, taip pat maitinimosi išlaidų piniginės kompe […]
10. Krašto apsaugos sistemos darbuotojai, dirbantys pagal darbo sutartis, vykdantys žmonių paieškos ir gelbėjimo darbus paieškos ir gelbėjimo rajone, teršimo incidentų li […]
11. Profesinės karo tarnybos kariams, turintiems žvalgybos pareigūno statusą, šio straipsnio 4 ir 5 dalių nuostatos netaikomos.
>>> 12. Asmenys, kurie karo tarnybą krašto apsaugos sistemoje pradėjo iki 1991 m. rugpjūčio 23 d. ir su kuriais tarnybinių gyvenamųjų patalpų nuomos sutartys buvo sudarytos iki 2001 m. liepos 1 d., gali būti iškeldinti iš tarnybinių gyvenamųjų patalpų tik suteikus jiems kitas gyvenamąsias patalpas, atitinkančias techninius ir higienos reikalavimus, toje pačioje apskrityje.

### x25eedf39099
Tool says: a time limit has passed.
Details: terminas 1991-08-23 ankstesnis už priėmimo datą 1998-05-05 | limit: 1991-08-23, adopted: 1998-05-05
Adopted / register number of the citing law: Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymas

---

## Lietuvos bankas 2021-11-25 nutarimas Nr. 03-201: Dėl Kredito unijų pajinių įnašų grąžinimo ir pajinio kapitalo mažinimo tvarkos aprašo patvirtinimo
Citing article, whole:
>>> Aprašas taikomas kredito unijoms centrinių kredito unijų narėms ir kredito unijoms, kurios pagal Lietuvos Respublikos kredito unijų įstatymo (KUĮ) 71 straipsnį iki 2018 m. sausio 1 d. yra gavusios Lietuvos banko sutikimą vykdyti pertvarkymą į specializuotą banką.

### x5a55acafd50
Tool says: a time limit has passed.
Details: terminas 2018-01-01 ankstesnis už priėmimo datą 2021-11-25 | limit: 2018-01-01, adopted: 2021-11-25
Adopted / register number of the citing law: Lietuvos bankas 2021-11-25 nutarimas Nr. 03-201: Dėl Kredito unijų pajinių įnašų grąžinimo ir pajinio kapitalo mažinimo tvarkos aprašo patvirtinimo

---

## Lietuvos Respublikos kompensacijų asmenims, 1990–1991 m. atsisakiusiems prievartinės tarnybos sovietų armijoje ir dėl to nukentėjusiems nuo sovietų armijos veik
Citing article, whole:
2 straipsnis. Teisė į kompensaciją
¶1 Teisę į kompensaciją turi Lietuvos Respublikos piliečiai, kurie nuo 1990 m. kovo 11 d. atsisakė tarnybos sovietų armijoje ir buvo:
1) prievarta paimti į sovietų armijos dalinius;
2) nuteisti laisvės atėmimu už pasitraukimą iš sovietų armijos arba šaukimo tarnauti joje boikotavimą;
>>> 3) priversti grįžti tęsti (išvykti atlikti) tarnybą sovietų armijos daliniuose iki 1991 m. rugsėjo 7 d.

### xee1867f5d97
Tool says: a time limit has passed.
Details: terminas 1991-09-07 ankstesnis už priėmimo datą 2012-05-10 | limit: 1991-09-07, adopted: 2012-05-10
Adopted / register number of the citing law: Lietuvos Respublikos kompensacijų asmenims, 1990–1991 m. atsisakiusiems prievartinės tarnybos sovietų armijoje ir dėl to nukentėjusiems nuo sovietų armijos veiksmų, įstatymas

---

## Lietuvos Respublikos Konstitucinio Teismo įstatymas
Citing article, whole:
48 straipsnis. Konstitucinio Teismo teisėjo nusišalinimas ir nušalinimas
¶1 Konstitucinio Teismo teisėjas nusišalina ar gali būti nušalintas nuo bylos nagrinėjimo, jeigu:
1) jis yra dalyvaujančių byloje asmenų giminaitis, kai svarstomi paklausimai personaliniais klausimais;
2) jis yra viešai pareiškęs, kaip turi būti išspręsta Teisme nagrinėjama byla;
3) yra kitų aplinkybių, keliančių pagrįstų abejonių teisėjo nešališkumu.
¶2 Jei yra aplinkybių, nurodytų šio straipsnio pirmojoje dalyje, prieš bylos nagrinėjimo pradžią teisėjas privalo raštu apie tai pareikšti ir prašyti Konstitucinio Teismo spręsti jo nušalinimo klausimą. Tais pačiais pagrindais ir tvarka motyvuotai nušalinimą gali pareikšti dalyvaujantys byloje asmenys.
>>> ¶3 Jeigu šio straipsnio pirmojoje dalyje nurodytos aplinkybės paaiškėja atliekant gauto prašymo ar paklausimo išankstinį tyrimą, išankstinį tyrimą atliekantis teisėjas privalo raštu apie tai pareikšti ir prašyti Konstitucinio Teismo pirmininko spręsti jo nusišalinimo klausimą. Teisėjo nusišalinimo nuo prašymo ar paklausimo išankstinio tyrimo klausimą Konstitucinio Teismo pirmininko teikimu sprendžia Konstitucinis Teismas.
¶4 Jeigu yra pareikštas nušalinimas, Konstitucinis Teismas turi išklausyti dalyvaujančių byloje asmenų nuomones. Nusišalinimo ar nušalinimo klausimą Teismas išsprendžia pasitarimų kambaryje.
¶5 TAR pastaba. 48 straipsnio 3 dalis tampa 4 dalimi.

### c6871529f17c
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“, kuri paskutinį teisės aktą registre priėmė 2013-12-04
Register: „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“ adopted 583 acts, the first 2003-11-10, the last 2013-12-04.
Adopted / register number of the citing law: Lietuvos Respublikos Konstitucinio Teismo įstatymas

---

## Lietuvos Respublikos gyventojų ir būstų 2001 metų visuotinio surašymo įstatymas
Citing article, whole:
3 straipsnis. Surašymo organizavimas
>>> 1. Surašymą organizuoja Statistikos departamentas prie Lietuvos Respublikos Vyriausybės ir Vyriausybės sudaryta Vyriausioji gyventojų surašymo komisija.
2. Ministerijos, Vyriausybės įstaigos ir kitos valstybės institucijos, apskričių viršininkų administracijos bei savivaldybės atlieka surašymo užduotis, numatytas Vyriausybės ir Vyriausiosios gyventojų surašymo komisijos sprendimais.
3. Surašymo darbams organizuoti ir atlikti sudaromos savivaldybių gyventojų surašymo komisijos.

### 0387c6a9879a
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Statistikos departamentas prie Lietuvos Respublikos Vyriausybės“, kuri paskutinį teisės aktą registre priėmė 2011-09-08
Register: „Statistikos departamentas prie Lietuvos Respublikos Vyriausybės“ adopted 1088 acts, the first 1991-12-09, the last 2011-09-08.
Adopted / register number of the citing law: Lietuvos Respublikos gyventojų ir būstų 2001 metų visuotinio surašymo įstatymas

### 7baacd1293ca
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Statistikos departamentas“, kuri paskutinį teisės aktą registre priėmė 2011-05-13
Register: „Statistikos departamentas“ adopted 63 acts, the first 2010-09-03, the last 2011-05-13.
Adopted / register number of the citing law: Lietuvos Respublikos gyventojų ir būstų 2001 metų visuotinio surašymo įstatymas

---

## Lietuvos Respublikos pašto įstatymas
Citing article, whole:
25 straipsnis. Ekonominės sankcijos ir įspėjimas
>>> 1. Pašto paslaugos teikėjui, kuris nesilaikė ar nesilaiko Reglamento (ES) 2018/644, šio įstatymo, Ryšių reguliavimo tarnybos tarybos tvirtinamų pašto paslaugos teikimo taisyklių ar kitų šio įstatymo įgyvendinamųjų teisės aktų reikalavimų, Ryšių reguliavimo tarnyba skiria, išskyrus šio straipsnio [[4 dalyje]] nurodytą atvejį, ekonominę piniginę sankciją iki 3 procentų bendrųjų metinių pajamų iš pašto paslaugos teikimo veiklos, o jeigu tokios veiklos mastą apskaičiuoti sunku arba neįmanoma, – iki 100 000 eurų.
2. Pašto paslaugos teikėjui, per metus nuo ekonominės piniginės sankcijos paskyrimo dienos padariusiam tą patį šio straipsnio 1 dalyje numatytą pažeidimą, Ryšių reguliavimo tarnyba skiria, išskyrus šio straipsnio 4 dalyje nurodytą atvejį, ekonominę piniginę sankciją iki 5 procentų bendrųjų metinių pajamų iš pašto paslaugos teikimo veiklos, o jeigu tokios veiklos mastą apskaičiuoti sunku arba neįmanoma, – iki 150 000 eurų.
3. Už šiurkštų ar sistemingą šio straipsnio 1 dalyje numatytą pažeidimą Ryšių reguliavimo tarnyba taip pat turi teisę uždrausti teikti pašto paslaugą iki vienų metų. Šiurkščiu pažeidimu laikomas šio straipsnio 1 dalyje numatytas pažeidimas, dėl kurio kiti pašto paslaugos teikėjai patyrė didelių finansinių nuostolių ar pašto paslaugos teikimo apribojimų. Sistemingu pažeidimu laikomas šio straipsnio 1 dalyje numatytas tas pats pažeidimas, padarytas tris ar daugiau kartų per vienus metus.
4. Jeigu pažeidimo nagrinėjimo metu Ryšių reguliavimo tarnyba nustato, kad pašto paslaugos teikėjo padarytas šio straipsnio 1 dalyje numatytas pažeidimas yra mažareikšmis, tai yra pašto paslaugos teikėjas nepadarė esminės žalos naudotojų ar kitų pašto paslaugos teikėjų interesams, nutraukė pažeidimą, pašalino pažeidimo padarinius, o teisės aktų reikalavimų laikymasis, atsižvelgiant į pažeidimo faktines aplinkybes ir vadovaujantis teisingumo bei protingumo principais, gali būti užtikrintas ne skiriant ekonominę piniginę sankciją, o kitais būdais ir (ar) priemonėmis, Ryšių reguliavimo tarnyba skiria pašto paslaugos teikėjui įspėjimą.

### a81eef5502df
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 25 str. 1 d. siunčia į 25 str. 4 d., o 25 str. 4 d. ( pašto įstatymas) siunčia atgal į 25 str. 1 d.
Reference: „4 dalyje“ at 25 str. 1 d.
The other provision (25 str. 4 d.): Jeigu pažeidimo nagrinėjimo metu Ryšių reguliavimo tarnyba nustato, kad pašto paslaugos teikėjo padarytas šio straipsnio 1 dalyje numatytas pažeidimas yra mažareikšmis, tai yra pašto paslaugos teikėjas nepadarė esminės žalos naudotojų ar kitų pašto paslaugos teikėjų interesams, nutraukė pažeidimą, pašalino pažeidimo padarinius, o teisės aktų reikalavimų laikymasis, atsižvelgiant į pažeidimo faktines aplinkybes ir vadovaujantis teisingumo bei protingumo principais, gali būti užtikrintas ne skiria
Adopted / register number of the citing law: Lietuvos Respublikos pašto įstatymas

---

## Lietuvos Respublikos visuomenės informavimo įstatymas
Citing article, long: the part in question whole, the rest shortened:
22 straipsnis. Viešosios informacijos rengėjai, skleidėjai ir jų dalyviai
1. Viešosios informacijos rengėjų, skleidėjų ir jų dalyvių santykius reglamentuoja šis ir kiti įstatymai, teisės aktai ir šalių susitarimai.
2. Lietuvos Respublikoje rengti ir (ar) skleisti informaciją gali visi asmenys, išskyrus šiame ir kituose Lietuvos Respublikos įstatymuose nustatytus atvejus. Lietuvos Re […]
3. Neteko galios nuo 2021-02-01
4. Jeigu keičiasi transliavimo ir (ar) retransliuojamo turinio licencijos turėtoją kontroliuojantis asmuo, akcijas (dalis, pajus) ir (ar) kitaip kontrolę (valdymą) ketina […]
5. Komisija privalo atsisakyti duoti sutikimą dėl transliuotojo ir (ar) retransliuotojo akcijų (dalių, pajų) ir (ar) kontrolės (valdymo) perleidimo, jeigu yra nors viena  […]
1) licencijos turėtojo akcijas (dalis, pajus) ir (ar) kontrolę (valdymą) ketinantiems įsigyti asmenims įstatymų nustatytais atvejais draudžiama būti viešosios informacijo […]
2) perleidžiant ir (ar) įsigyjant licencijos turėtojo akcijas (dalis, pajus) ir (ar) kontrolę (valdymą), vyksta koncentracija ir nėra gautas Konkurencijos tarybos leidima […]
3) licencijos turėtojo akcijas (dalis, pajus) ir (ar) kontrolę (valdymą) ketinantis įsigyti asmuo arba asmuo, galintis tiesiogiai ar netiesiogiai kontroliuoti šį asmenį,  […]
4) Lietuvos Respublikos nacionaliniam saugumui užtikrinti svarbių objektų apsaugos įstatymo nustatyta tvarka gaunama informacija, kad licencijos turėtojo akcijas (dalis,  […]
5) Lietuvos Respublikos nacionaliniam saugumui užtikrinti svarbių objektų apsaugos įstatymo nustatyta tvarka gaunama informacija, kad licencijos turėtojo akcijas (dalis,  […]
6. Tais atvejais, kai transliavimo ir (ar) retransliuojamo turinio licencijos turėtojo akcijas (dalis, pajus) ir (ar) kontrolę (valdymą) ketinantys perleisti ir (ar) įsig […]
7. Komisijos sprendimas, kuriuo atsisakoma duoti sutikimą dėl transliavimo ir (ar) retransliuojamo turinio licencijos turėtojo akcijų (dalių, pajų) ir (ar) kontrolės (val […]
8. Viešosios informacijos rengėjais ir (ar) jų dalyviais negali būti, taip pat negali įgaliojimo pagrindu jų valdyti:
1) valstybės institucijos ir įstaigos (išskyrus mokslo ir studijų institucijas bei švietimo įstaigas), taip pat juridiniai asmenys, kurių steigėjas, dalininkas ar akcinin […]
2) savivaldybių institucijos ir įstaigos (išskyrus mokslo ir studijų institucijas bei švietimo įstaigas), taip pat juridiniai asmenys, kurių steigėjas, dalininkas ar akci […]
3) bankai ir jų įsteigti ir (ar) valdomi juridiniai asmenys;
4) politinės partijos.
9. Šio straipsnio 8 dalyje nurodyti subjektai gali leisti neperiodinius informacinio pobūdžio leidinius, turėti informacinės visuomenės informavimo priemonių, skirtų visu […]
10. Kiekvienas viešosios informacijos rengėjas ar jo dalyvis turi paskirti asmenį (vyriausiąjį redaktorių, redaktorių, programos vedėją ar kitą asmenį), kuris atsako už v […]
11. Viešosios informacijos rengėjai ir (ar) skleidėjai:
1) skleisdami informaciją visuomenei, neturi iškraipyti teisingos, nešališkos informacijos bei nuomonių ir panaudoti tai savanaudiškiems tikslams. Viešoji informacija yra nesuderinama su žurnalistinėmis kampanijomis, rengiamomis pagal išankstinius nusistatymus ar tenkinant grupinius, politinius interesus;
2) privalo būti objektyvūs ir nešališki, pateikti kuo daugiau nuomonių ginčytinais politikos, ekonomikos ir kitais visuomenės gyvenimo klausimais;
3) fiksuodami įvairias viešas visuomenės akcijas – mitingus, eitynes, streikus, piketus ir kt. – neturi skatinti imtis neteisėtų ar desperatiškų veiksmų;
4) neturi skelbti nepagrįstų, nepatikrintų, faktais neparemtų kaltinimų;
5) privalo saugoti ir gerbti žmogaus teisę į privatumą mirties ar ligos atveju, neminėti asmens duomenų skelbdami žinias apie savižudybes ar bandymus nusižudyti;
6) neturi propaguoti ar patraukliai vaizduoti rūkymo, girtavimo ar narkotikų vartojimo. Rūkymo, girtavimo, narkomanijos vaizdavimas pateisinamas tik kaip kontekstas, siekiant tikroviškumo;
7) neturi skleisti tendencingos ir šališkos informacijos apie religiją, neturi diskriminuoti kitų religijų;
8) turi aiškiai pristatyti religines organizacijas ir jų pažiūras, kad žmonės nebūtų klaidinami;
9) neturi propaguoti žmonių ar jų grupių antgamtinių, nerealių savybių, paranormalių reiškinių, išskyrus atvejus, kai tokia informacija pateikiama pramogai arba kaip tyrimo objektas. Neturi sudaryti įspūdžio, kad astrologai, chiromantai, ekstrasensai, bioenergetikai gali teikti patarimus dėl ateities, sveikatos, pinigų ir panašiai;
10) skelbdami žinias apie savižudybes ar bandymus nusižudyti, neturi skelbti savižudybės ar bandymo nusižudyti motyvų, priemonių ir būdų, traktuoti savižudybės kaip tinkamo kokios nors problemos sprendimo būdo ar kaip savaime suprantamo, kasdienio fakto, vartoti savižudybes romantizuojančių apibūdinimų, rodyti savižudybės proceso ar bandančio nusižudyti, nusižudžiusio žmogaus. Informacijoje apie savižudybes ar bandymus nusižudyti privalu pranešti apie esamas emocinės ir psichologinės pagalbos galimybes bei pagalbos sau grupes nusižudžiusiųjų artimiesiems;
>>> 11) privalo savo valdomoje visuomenės informavimo priemonėje ar savo interneto svetainėje paskelbti informaciją apie Žurnalistų etikos inspektoriaus tarnybą ir Komisiją, į kurias galima kreiptis dėl šio įstatymo nuostatų pažeidimų, taip pat informaciją apie Visuomenės informavimo etikos komisiją, į kurią galima kreiptis dėl Kodekso nuostatų pažeidimo.

### 7b5835c1c237
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Žurnalistų etikos inspektorius“, kuri paskutinį teisės aktą registre priėmė 2013-12-18
Register: „Žurnalistų etikos inspektorius“ adopted 169 acts, the first 2001-03-07, the last 2013-12-18.
Adopted / register number of the citing law: Lietuvos Respublikos visuomenės informavimo įstatymas

---

## Lietuvos Respublikos Seimo statutas
Citing article, whole:
100 straipsnis. Seimo posėdžio pirmininkas
1. Seimo posėdžiams pirmininkauja Seimo Pirmininkas arba jo pavaduotojas.
2. Seimo posėdžio pirmininkas:
1) žodžiu ir plaktuko smūgiu skelbia posėdžio pradžią ir pabaigą, prireikus gali paskelbti darbotvarkėje nenumatytą posėdžio pertrauką;
>>> 2) rūpinasi Seimo posėdžių darbo tvarka, stebi, kad juose būtų laikomasi šio statuto, kontroliuoja, kaip savo pareigas atlieka Balsų skaičiavimo grupė ir Seimo posėdžių sekretoriatas;
3) nedalyvauja diskusijose ir negali kitaip daryti Seimo nariams įtakos dėl priimamų sprendimų;
4) suteikia Seimo nariams žodį, vadovauja svarstymams, gali Seimo narių paklausti, patikslindamas pasiūlymų esmę;
5) stebi kalbų trukmę; jeigu ji viršijama, įspėja kalbėtoją, o po antrojo įspėjimo gali kalbėtoją nutraukti;
6) jeigu Seimas neprieštarauja, kalbėjimo laiką gali pratęsti;
7) jeigu kalbėtojas nukrypsta nuo svarstomo klausimo esmės, gali jį įspėti, o po antrojo įspėjimo gali kalbėtoją nutraukti;
8) jeigu Seimas neprieštarauja, gali suteikti žodį ir kitiems asmenims;
9) remdamasis svarstymų rezultatais, formuluoja klausimus balsuoti, vadovaudamasis šiuo statutu, nustato balsavimo tvarką, skelbia balsavimo pradžią ir pagal balsų skaičiavimo grupės ar elektroninės sistemos pateiktus duomenis skelbia balsavimo rezultatus;
10) įspėja Seimo narius, jeigu šie nesilaiko statuto, triukšmauja salėje, viešai įžeidžia Respublikos Prezidentą, Seimą, jo Pirmininką, Seimo narius, Vyriausybę, Ministrą Pirmininką ar ministrus, ir gali teikti pasiūlymus dėl įspėjimo įrašymo į protokolą, apsvarstymo Etikos ir procedūrų komisijoje arba Seimo nario pašalinimo iš salės;
11) priima sprendimą pašalinti iš posėdžių salės kviestus asmenis ar akredituotus žurnalistus, jeigu šie trukdo posėdžiui;
12) priimdamas sprendimus, Seimo narių reikalavimu paskelbia, kokiu statuto straipsniu remiasi;
13) pasirašo Seimo posėdžio protokolą, taip pat vizuoja posėdyje priimtus įstatymus ir kitus aktus.

### a6a3929244d9
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos Seimo posėdžių sekretoriatas“, kuri paskutinį teisės aktą registre priėmė 2012-06-15
Register: „Lietuvos Respublikos Seimo posėdžių sekretoriatas“ adopted 131 acts, the first 2008-05-28, the last 2012-06-15.
Adopted / register number of the citing law: Lietuvos Respublikos Seimo statutas

---

## Lietuvos Respublikos 2011 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas
Citing article, long: the part in question whole, the rest shortened:
13 straipsnis. Vyriausybės ir kitų institucijų teisės vykdant biudžetą
1. Suteikti Vyriausybei arba jos įgaliotai institucijai teisę:
1) paskirstyti tradicinių Lietuvos bažnyčių ir religinių organizacijų vadovybėms lėšas, numatytas Finansų ministerijos asignavimuose tradicinių Lietuvos religinių bendruo […]
2) paskirstyti pagal asignavimų valdytojus ir investicijų projektus (investicijų projektų įgyvendinimo programas) Valstybės investicijų 2011–2013 metų programoje numatyta […]
3) perskirstyti Europos Sąjungos ir kitos tarptautinės finansinės paramos programoms (priemonėms) ir projektams numatytas Europos Sąjungos ir kitos tarptautinės finansinė […]
4) paskirstyti Privatizavimo fondo lėšų dalį, Seimo patvirtintą Vyriausybės patvirtintoms programoms įgyvendinti, Privatizavimo komisijos ir valstybės įmonės Valstybės tu […]
5) paskirstyti savivaldybėms, valstybės institucijoms ir įstaigoms Finansų ministerijos asignavimuose numatytas lėšas piliečių nuosavybės teisėms į išlikusius gyvenamuosi […]
6) perskirstyti specialiąsias tikslines dotacijas, skirtas socialinėms išmokoms ir kompensacijoms skaičiuoti ir mokėti, socialinei paramai mokiniams teikti, socialinėms p […]
7) dalį nepanaudotų specialiųjų tikslinių dotacijų, skirtų socialinėms išmokoms ir kompensacijoms skaičiuoti ir mokėti, skirti kitai socialinei paramai finansuoti;
8) perskirstyti tarp savivaldybių specialiąją tikslinę dotaciją mokinio krepšeliui finansuoti;
9) paimti ketvirtajame ketvirtyje į valstybės biudžetą nepanaudotą specialiąją tikslinę dotaciją mokinio krepšeliui, dėl sumažėjusio mokinių skaičiaus nuo 2011 m. rugsėjo […]
10) perskirstyti asignavimus tarp asignavimų valdytojų, jų programų ir investavimo sričių pagal priimtus teisės aktus dėl biudžetinių įstaigų pertvarkymo, reorganizavimo, […]
11) paskirstyti valstybės biudžeto asignavimų valdytojams valstybės biudžete Finansų ministerijos asignavimuose numatytas lėšas valstybės pareigūnams ir valstybės tarnaut […]
2. Suteikti Finansų ministerijai teisę:
1) laikantis Vyriausybės grynojo skolinių įsipareigojimų pokyčio limito ir esant poreikiui, išleisti Vyriausybės vertybinius popierius ir imti paskolas valstybės vardu ap […]
2) leisti įmokėtų biudžetinių įstaigų pajamų, valstybės biudžeto pajamų iš mokesčių dalies ir kitų lėšų, įstatymais ir kitais teisės aktais skiriamų programoms finansuoti […]
3) paimti į valstybės biudžetą iš savivaldybių biudžetų priklausančias pervesti, bet nepervestas valstybės biudžetui bendrosios dotacijos kompensacijas;
4) panaudoti valstybės biudžeto apyvartos ir skolintas lėšas nenumatytoms įmokoms į Europos Sąjungos biudžetą;
5) papildyti apyvartos lėšas 2010 metais nepanaudotais valstybės biudžeto asignavimais, 2010 metų valstybės biudžeto viršplaninėmis pajamomis ir jas panaudoti (išskyrus E […]
6) kompensuoti nustatyta tvarka Lietuvos Respublikos atstovų kelionių į Europos Sąjungos Tarybos darbo organų susitikimus išlaidas iš šiam tikslui Finansų ministerijos as […]
7) paskirstyti 2010 metais nepanaudotus Europos Sąjungos ir kitos finansinės paramos programų ir projektų įgyvendinimo užtikrinimo programai skirtus asignavimus pagal val […]
>>> 3. Suteikti Švietimo ir mokslo ministerijai teisę:
>>> 1) paskirstyti pagal aukštąsias mokyklas Švietimo ir mokslo ministerijos asignavimuose numatytas lėšas, skirtas studentų, 2011 metais priimamų studijuoti pagal pirmosios pakopos, vientisųjų, antrosios pakopos ir laipsnio nesuteikiančių studijų programas, studijų ir kitoms išlaidoms;
>>> 2) teikti dotacijas užsienio subjektams užsienyje gyvenančių lietuvių, jų bendruomenių ir organizacijų švietimo, kultūros ir kitai veiklai finansuoti iš Švietimo ir mokslo ministerijos asignavimuose numatytų lėšų.
4. Suteikti asignavimų valdytojams teisę, suderinus su Finansų ministerija, perkelti 2010 metais nepanaudotą programų asignavimų dalį, kurią sudaro Europos Sąjungos finan […]
5. Suteikti asignavimų valdytojams teisę, suderinus su Finansų ministerija, perkelti 2010 metais nepanaudotą programų asignavimų dalį, kurią sudaro įmokėtos, bet nepanaud […]
6. Suteikti Aplinkos ministerijai teisę įgalioti Aplinkos projektų valdymo agentūrą ir Susisiekimo ministerijai teisę įgalioti Transporto investicijų direkciją vykdyti lė […]

### 8594ec99dd40
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos švietimo ir mokslo ministerija“, kuri paskutinį teisės aktą registre priėmė 2018-12-27
Register: „Lietuvos Respublikos švietimo ir mokslo ministerija“ adopted 5483 acts, the first 1994-08-26, the last 2018-12-27.
Adopted / register number of the citing law: Lietuvos Respublikos 2011 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas

### e0e5772801b9
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos švietimo ir mokslo ministerija“, kuri paskutinį teisės aktą registre priėmė 2018-12-27
Register: „Lietuvos Respublikos švietimo ir mokslo ministerija“ adopted 5483 acts, the first 1994-08-26, the last 2018-12-27.
Adopted / register number of the citing law: Lietuvos Respublikos 2011 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas

### 7425e808ae23
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos švietimo ir mokslo ministerija“, kuri paskutinį teisės aktą registre priėmė 2018-12-27
Register: „Lietuvos Respublikos švietimo ir mokslo ministerija“ adopted 5483 acts, the first 1994-08-26, the last 2018-12-27.
Adopted / register number of the citing law: Lietuvos Respublikos 2011 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas

---

## Lietuvos Respublikos 2012 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas
Citing article, whole:
3 straipsnis. Mokinio krepšelio dydis ir jam patvirtintų asignavimų perskirstymas
1. Mokinio krepšelis – mokymo lėšos, skirtos vienam sutartiniam mokiniui, apskaičiuojamos ir paskirstomos pagal Lietuvos Respublikos Vyriausybės (toliau – Vyriausybė) patvirtintą metodiką.
2. Mokinio krepšelio dydis 2012 metais – 3 310 litų.
3. Iš mokymui patvirtintų asignavimų tarpusavyje suderintas sumas:
1) perveda atitinkamos savivaldybės viena kitai, kai mokiniai pereina iš vienos savivaldybės finansuojamų mokyklų į kitos savivaldybės finansuojamas mokyklas, ne vėliau kaip iki liepos 1 dienos ir ne vėliau kaip iki gruodžio 1 dienos;
>>> 2) perskirsto Lietuvos Respublikos švietimo ir mokslo ministerija (toliau – Švietimo ir mokslo ministerija) atitinkamoms savivaldybėms ir mokykloms, kurių savininko teises ir pareigas įgyvendina Švietimo ir mokslo ministerija, kai mokiniai pereina iš savivaldybės finansuojamų mokyklų į mokyklas, kurių savininko teises ir pareigas įgyvendina Švietimo ir mokslo ministerija ar atvirkščiai.
4. Mokyklų steigėjai gali perskirstyti mokinio krepšelio lėšas tarp mokyklų dėl pasikeitusio sutartinių mokinių skaičiaus pagal rugsėjo 1 dienos duomenis, įvertinę lėšų pokytį mokyklose dėl mokinių perėjimo į kito steigėjo finansuojamas mokyklas ir išmokas, susijusias su darbo santykiais.

### 67b005ebb1ae
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos švietimo ir mokslo ministerija“, kuri paskutinį teisės aktą registre priėmė 2018-12-27
Register: „Lietuvos Respublikos švietimo ir mokslo ministerija“ adopted 5483 acts, the first 1994-08-26, the last 2018-12-27.
Adopted / register number of the citing law: Lietuvos Respublikos 2012 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas
