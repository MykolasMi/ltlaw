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

## Lietuvos Respublikos darbuotojų saugos ir sveikatos įstatymas
Citing article, long: the part in question whole, the rest shortened:
18^1 straipsnis. Leidimo išdavimas, galiojimo sustabdymas, galiojimo sustabdymo panaikinimas, galiojimo panaikinimas ir išdavimo sąlygų laikymosi priežiūra
1. Leidimą išduoda, leidimo galiojimą sustabdo, leidimo galiojimo sustabdymą ar leidimo galiojimą panaikina, taip pat leidimo išdavimo sąlygų laikymosi priežiūrą atlieka  […]
2. Leidimas išduodamas, jeigu darbdavys atitinka šiuos reikalavimus:
1) įsipareigoja įgyvendinti Darbuotojų apsaugos nuo asbesto keliamos rizikos nuostatuose nustatytus darbuotojų patiriamos asbesto ekspozicijos darbo vietoje mažinimo reik […]
2) pagrindžia, kad darbuotojai, patiriantys ar galintys patirti asbesto ekspoziciją, yra apmokyti, taip pat įsipareigoja tęsti darbuotojų mokymą pagal Darbuotojų apsaugos […]
3. Leidimas išduodamas arba motyvuotai atsisakoma jį išduoti ne vėliau kaip per 10 darbo dienų nuo darbdavio prašymo išduoti leidimą ir visos Leidimo išdavimo tvarkos apr […]
4. Leidimas neišduodamas bet kuriuo iš toliau nurodytų atvejų, jeigu:
1) Valstybinė darbo inspekcija, įvertinusi informaciją ir (ar) dokumentus, reikalingus leidimui išduoti, ir (ar) atlikdama patikrinimą, nustato, kad darbdavys neatitinka  […]
2) leidimo galiojimas buvo panaikintas pagal šio straipsnio 11 dalies 4 punktą ir nuo leidimo galiojimo panaikinimo dienos nepraėjo 6 mėnesiai.
5. Administracinis sprendimas dėl leidimo priimamas ir išduoto leidimo duomenys skelbiami Licencijų informacinėje sistemoje (toliau – LIS). Valstybinė darbo inspekcija ap […]
6. Siekiant informacinių technologijų priemonėmis centralizuotai pateikti informaciją apie leidimų išdavimą ir (ar) jų galiojimo būseną, LIS asmens duomenys yra viešai pr […]
7. Leidimas išduodamas neterminuotam laikui.
8. Jeigu nustatoma, kad darbdavys nesilaiko Darbuotojų apsaugos nuo asbesto keliamos rizikos nuostatuose nustatytų reikalavimų, išskyrus šio straipsnio 2 dalyje nurodytus […]
9. Leidimo galiojimas sustabdomas bet kuriuo iš toliau nurodytų atvejų, jeigu:
1) nustatoma, kad darbdavys nebeatitinka bent vieno iš šio straipsnio 2 dalyje nurodytų reikalavimų ir tokios neatitikties negalima pašalinti iš karto. Šiame punkte nurod […]
2) darbdavys buvo įspėtas apie galimą leidimo galiojimo sustabdymą pagal šio straipsnio 8 dalį, per įspėjime nurodytą terminą nepašalino nurodytų pažeidimų, raštu neprane […]
3) nustatoma, kad darbdavys antrą kartą per 12 mėnesių laikotarpį padarė tokio pat pobūdžio pažeidimus, nurodytus šio straipsnio 8 dalyje. Šiame punkte nurodytu atveju da […]
4) darbdavys pateikia prašymą sustabdyti leidimo galiojimą.
10. Leidimo galiojimo sustabdymas panaikinamas, jeigu darbdavys, kuriam išduoto leidimo galiojimas buvo sustabdytas:
1) per darbo inspektoriaus reikalavime nurodytą terminą pašalino nurodytus pažeidimus arba neatitiktį, dėl kurių buvo sustabdytas leidimo galiojimas pagal šio straipsnio  […]
2) per 6 mėnesius nuo leidimo galiojimo sustabdymo pašalino nurodytus pažeidimus ir raštu pranešė apie pažeidimų pašalinimą Valstybinei darbo inspekcijai ir kartu pateikė […]
3) per darbo inspektoriaus reikalavime nurodytą terminą pašalino nurodytus pažeidimus, dėl kurių buvo sustabdytas leidimo galiojimas pagal šio straipsnio 9 dalies 3 punkt […]
4) pateikė prašymą panaikinti leidimo galiojimo sustabdymą, jeigu leidimo galiojimas buvo sustabdytas šio straipsnio 9 dalies 4 punkte nurodytu pagrindu.
11. Leidimo galiojimas panaikinamas bet kuriuo iš toliau nurodytų atvejų, jeigu:
1) darbdavys, kuriam išduoto leidimo galiojimas buvo sustabdytas pagal šio straipsnio 9 dalies 1 punktą, per darbo inspektoriaus reikalavime nurodytą terminą nepašalino n […]
2) darbdavys, kuriam išduoto leidimo galiojimas buvo sustabdytas pagal šio straipsnio 9 dalies 2 punktą, per 6 mėnesius nuo leidimo galiojimo sustabdymo dienos nepašalino […]
3) darbdavys, kuriam išduoto leidimo galiojimas buvo sustabdytas pagal šio straipsnio 9 dalies 3 punktą, per darbo inspektoriaus reikalavime nurodytą terminą nepašalino n […]
4) darbdavys vykdo su asbesto poveikiu susijusius statybos darbus, kai yra sustabdytas leidimo galiojimas;
5) darbdavys nutraukia veiklą, kurią vykdydamas atliko su asbesto poveikiu susijusius statybos darbus;
6) darbdavys pateikia prašymą panaikinti leidimo galiojimą;
7) darbdavys juridinis asmuo pasibaigia;
8) darbdavys fizinis asmuo miršta arba paskelbiamas mirusiu.
>>> 12. Valstybinė darbo inspekcija sustabdo leidimo galiojimą, panaikina leidimo galiojimo sustabdymą ar leidimo galiojimą ir praneša apie leidimo galiojimo sustabdymą, leidimo galiojimo sustabdymo panaikinimą ar leidimo galiojimo panaikinimą darbdaviui ne vėliau kaip per 3 darbo dienas nuo šio straipsnio 9, 10 ar 11 dalyje, išskyrus šios dalies [[7 ir 8 punktus]], nurodytų aplinkybių paaiškėjimo dienos.
13. Valstybinė darbo inspekcija, nustačiusi, kad darbdavys vykdo su asbesto poveikiu susijusius statybos darbus neturėdamas leidimo arba esant sustabdytam leidimo galioji […]

Cited place: in the same article, shown above.

### 5046bafa50bc
Tool says: the cited place does not exist in the same law.
Details: „7 ir 8 punktus“ → Lietuvos Respublikos darbuotojų saugos ir sveikatos įstatymas 18^1 str. 12 d. 7 p.
Reference: „7 ir 8 punktus“ at 18^1 str. 12 d.

### c730a192b955
Tool says: the cited place does not exist in the same law.
Details: „7 ir 8 punktus“ → Lietuvos Respublikos darbuotojų saugos ir sveikatos įstatymas 18^1 str. 12 d. 8 p.
Reference: „7 ir 8 punktus“ at 18^1 str. 12 d.

---

## Lietuvos Respublikos finansinio tvarumo įstatymas
Citing article, whole:
101 straipsnis. Pertvarkymo institucijos ir priežiūros institucijos sprendimų apskundimas
1. Pertvarkymo institucijos priimtas administracinis aktas ar veiksmas (neveikimas) gali būti skundžiami Lietuvos Respublikos administracinių bylų teisenos įstatymo arba Civilinio proceso kodekso nustatyta tvarka.
2. Ieškinio ar skundo (prašymo) pateikimas teismui dėl pertvarkymo institucijos sprendimo taikyti krizių valdymo priemonę nesustabdo pertvarkymo institucijos sprendimo vykdymo.
3. Byloje, kurioje nagrinėjamas ieškinys ar skundas (prašymas) dėl pertvarkymo institucijos sprendimo taikyti krizių valdymo priemonę, negali būti taikomos Civilinio proceso kodekso 145 straipsnio 1 dalies 6, 7 ir 12 punktuose numatytos ar kitos laikinosios apsaugos priemonės, kurios ribotų su pertvarkymo priemonių taikymu susijusių veiksmų atlikimą (kai byla nagrinėjama Civilinio proceso kodekso nustatyta tvarka), arba Administracinių bylų teisenos įstatymo 70 straipsnio 3 dalyje numatytos reikalavimo užtikrinimo priemonės (kai byla nagrinėjama Administracinių bylų teisenos įstatymo nustatyta tvarka).
4. Teismas, spręsdamas dėl pertvarkymo institucijos priimto sprendimo dėl krizių valdymo priemonės taikymo ir tuo tikslu vertindamas aplinkybių visumą, taip pat turi remtis pertvarkymo institucijos atliktu ekonominiu vertinimu.
5. Teismas ieškinį ar skundą (prašymą) dėl sprendimo taikyti krizių valdymo priemones turi išnagrinėti ir sprendimą pirmosios instancijos teisme priimti ne vėliau kaip per du mėnesius nuo nutarties skirti bylą nagrinėti teismo posėdyje priėmimo dienos. Prireikus motyvuota teismo nutartimi minėtas bendras bylos nagrinėjimo terminas gali būti pratęstas, bet ne ilgiau kaip dar vienam mėnesiui.
6. Tais atvejais, kai būtina apsaugoti trečiųjų asmenų, kurie, pertvarkymo institucijai atliekant pertvarkymo veiksmus, sąžiningai įsigijo pertvarkomo subjekto nuosavybės priemonių, turto, teisių arba įsipareigojimų, interesus, pertvarkymo institucijos sprendimo pripažinimas neteisėtu nedaro įtakos vėliau priimtiems sprendimams ar sudarytiems sandoriams, kuriuos priėmė ar sudarė pertvarkymo institucija ir kurie buvo grindžiami neteisėtu pripažintu sprendimu.
7. Šio straipsnio 6 dalyje nurodytu atveju tretieji asmenys gali tik reikalauti, kad pertvarkymo institucija, priėmusi neteisėtu pripažintą sprendimą, atlygintų patirtus nuostolius, atsiradusius dėl tokio sprendimo priėmimo.
>>> 8. Priežiūros institucijos veiksmų ar neveikimo apskundimui mutatis mutandis taikomos Lietuvos banko įstatymo [[43^5 straipsnio]] nuostatos.

Cited law (Lietuvos Respublikos Lietuvos banko įstatymas): there is no heading „43^5 straipsnis“ in the law today.
Straipsnio „43^5 straipsnis“ antraštės puslapyje NĖRA. Gretimi rasti straipsniai: 42, 42^1, 43, 43^1, 43^2, 43^3, 43^4, 43^6, 43^7, 43^8, 44 (iš viso antraščių: 78).

OLDER EDITION (2018-06-15) of the cited article:
43^5 straipsnis. Lietuvos banko sprendimų, veiksmų (neveikimo) apskundimas
1. Šiame skirsnyje nurodytus Lietuvos banko sprendimus, veiksmus (neveikimą) asmenys, kurių teisės arba pagal įstatymus saugomi interesai pažeisti, turi teisę skųsti teismui Lietuvos Respublikos administracinių bylų teisenos įstatymo nustatyta tvarka.
2. Skundo padavimas teismui iki jo išnagrinėjimo nesustabdo skundžiamo sprendimo galiojimo ir sprendimo, išskyrus sprendimą skirti įstatymuose nustatytas baudas, ar veiksmo vykdymo.

Cited law (where the old text stands now), 43^6 straipsnis today:
43^6 straipsnis. Lietuvos banko sprendimų, veiksmų (neveikimo) apskundimas
1. Šiame skirsnyje nurodytus Lietuvos banko sprendimus, veiksmus (neveikimą), išskyrus šio įstatymo 43^4 straipsnyje nurodytą Lietuvos banko sprendimą atsisakyti pradėti administracinio susitarimo sudarymo procesą ar sudaryti administracinį susitarimą, taip pat sudarytą administracinį susitarimą asmenys, kurių teisės arba pagal įstatymus saugomi interesai pažeisti, turi teisę skųsti teismui Lietuvos Respublikos administracinių bylų teisenos įstatymo nustatyta tvarka.
2. Skundo padavimas teismui iki jo išnagrinėjimo nesustabdo skundžiamo sprendimo galiojimo ir sprendimo, išskyrus sprendimą skirti įstatymuose nustatytas baudas, ar veiksmo vykdymo.

OLDER EDITION (2018-06-15) of the citing provision (101 str. 8 d.):
8. Priežiūros institucijos veiksmų ar neveikimo apskundimui mutatis mutandis taikomos Lietuvos banko įstatymo 43^5 straipsnio nuostatos.

### d0a6b62f437f
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „43^5 straipsnio“ veda į  Lietuvos banko įstatymas 43^5 str., bet tekstas, kuris ten buvo 2018-06-15 redakcijoje, dabar yra 43^6 str.
Reference: „43^5 straipsnio“ at 101 str. 8 d.

---

## Lietuvos Respublikos žemės ūkio bendrovių įstatymas
Citing article, whole:
11 straipsnis. Bendrovės registravimas
>>> 1. Ne vėliau kaip per mėnesį nuo steigiamojo susirinkimo nutarimo įsteigti bendrovę priėmimo dienos bendrovės steigėjai (įgaliotiniai) vietos savivaldybei įteikia paraišką įregistruoti bendrovę Įmonių rejestro įstatymo nustatyta tvarka, o pradėjus veikti juridinių asmenų registrui, – Civilinio kodekso nustatyta tvarka.
2. Prie paraiškos pridedami šio įstatymo 6 straipsnyje nurodyti bendrovės steigimo dokumentai ir pažyma, kad sumokėtas registracijos mokestis.

### 31a1f4db12c4
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2004-01-01: Lietuvos Respublikos įmonių rejestro įstatymas
Register: the cited law is not in force since 2004-01-01.

---

## Civilinis kodeksas
Citing article, whole:
2.126 straipsnis. Pareiškimo padavimas
1. Pareiškimas dėl veiklos tyrimo paduodamas apygardos teismui pagal juridinio asmens buveinę.
2. Pareiškimas gali būti paduotas tik tuo atveju, jei prieš tai pareiškėjas kreipėsi į juridinį asmenį (juridinio asmens valdymo organą, jo narį) reikalaudamas nutraukti netinkamą veiklą ir suteikė protingumo kriterijus atitinkantį laikotarpį aplinkybėms pašalinti. Tokiu kreipimusi nelaikomas prašymas, kuriame nėra konkrečiai įvardyta netinkama veikla ar nesąžiningas pareigų vykdymas ir nenurodomi motyvai, kodėl veikla yra netinkama.
3. Rengiant kreipimąsi ir pareiškimą dėl veiklos tyrimo, būtinas advokato dalyvavimas. Advokato atstovavimas pareiškėjui būtinas teismui nagrinėjant bylą dėl veiklos tyrimo. Šios dalies nuostatos netaikomos, jei dėl veiklos tyrimo kreipiasi prokuroras, gindamas viešą interesą.
>>> 4. Teismas, gavęs pareiškimą ir išklausęs šalių paaiškinimus, priima nutartį dėl juridinio asmens veiklos tyrimo, jei yra pagrindas manyti, kad gali būti šio kodekso 2.124 straipsnyje, [[2.125 straipsnio 2 ar 3 dalyse]] nurodytos aplinkybės, arba pareiškimą atmeta.

Cited law (Civilinis kodeksas), 2.125 straipsnis today:
2.125 straipsnis. Asmenys, turintys teisę kreiptis dėl veiklos tyrimo
1. Teisę kreiptis dėl juridinio asmens veiklos tyrimo turi šie asmenys:
1) vienas ar keli akcininkai, kurių turimų ar valdomų akcijų nominali vertė yra ne mažesnė kaip 1/10 įstatinio kapitalo;
2) vienas ar keli ūkinės bendrijos dalyviai, kurių įnašai sudaro ne mažiau kaip 1/10 visų įnašų į bendriją;
3) vienas ar keli mažosios bendrijos nariai, kurių įnašai sudaro ne mažiau kaip 1/10 visų įnašų į mažąją bendriją;
4) vienas ar keli žemės ūkio bendrovės ar kooperatinės bendrovės (kooperatyvo) nariai, kurių pajai sudaro ne mažiau kaip 1/10 visų pajų;
5) juridinio asmens dalyviai, išskyrus šio kodekso 2.35 ir 2.37 straipsniuose nurodytų juridinių asmenų ir šios dalies 1, 2, 3 ir 4 punktuose nurodytų asmenų dalyvius, turintys ne mažiau kaip 1/5 visų balsų;
6) asmenys, taip pat ir juridinio asmens dalyviai, kuriems pagal steigimo dokumentus ar sudarytus su juridiniais asmenimis sandorius tokia teisė suteikta.
2. Prokuroras, gindamas viešuosius interesus, tarp jų ir kai juridinio asmens, jo valdymo organų ar jų narių veikla prieštarauja visuomenės interesams, taip pat turi teisę kreiptis dėl juridinio asmens veiklos tyrimo.

### f8dc856fd1c7
Tool says: the cited place does not exist in the same law.
Details: „2.125 straipsnio 2 ar 3 dalyse“ → Lietuvos Respublikos civilinio kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo įstatymas. Civilinis kodeksa 2.125 str. 3 d.
Reference: „2.125 straipsnio 2 ar 3 dalyse“ at 2.126 str. 4 d.

---

## Lietuvos Respublikos finansinio tvarumo įstatymas
Citing article, whole:
99 straipsnis. Informacijos apsauga
1. Informacija, gauta šio įstatymo tikslais, negali būti skelbiama viešai, kam nors perduodama ar kitokiu būdu padaroma prieinama, išskyrus šiame įstatyme nustatytus atvejus.
2. Šio straipsnio 1 dalyje nustatyto reikalavimo turi laikytis:
1) pertvarkymo institucija;
2) priežiūros institucija;
3) Finansų ministerija;
4) specialieji valdytojai arba laikinieji administratoriai;
4^1) specialieji administratoriai, paskirti pagal Pakeitimo vertybiniais popieriais ir padengtųjų obligacijų įstatymą;
5) potencialūs įsigyjantieji asmenys, su kuriais priežiūros institucija susisiekė arba kuriems pertvarkymo institucija pateikė pasiūlymą pirkti;
6) auditoriai, finansinę apskaitą tvarkantys asmenys, teisės konsultantai, vertintojai ir kiti ekspertai ar konsultantai, kuriuos tiesiogiai ar netiesiogiai pasitelkė pertvarkymo institucija, priežiūros institucija arba potencialūs įsigyjantieji asmenys, nurodyti šios dalies 5 punkte;
7) Vyriausybės paskirtas juridinis asmuo, įgyvendinantis valstybės politiką indėlių ir įsipareigojimų investuotojams draudimo srityje;
8) laikinoji įstaiga arba turto valdymo įmonė;
9) kitos institucijos, dalyvaujančios pertvarkymo procese;
10) kiti asmenys, tiesiogiai ar netiesiogiai, nuolat ar terminuotai teikiantys ar teikę paslaugas šios dalies 1−9 punktuose nurodytiems asmenims;
11) šios dalies 1−9 punktuose nurodytų asmenų vyresnioji vadovybė, valdymo organai ir darbuotojai prieš juos paskiriant į pareigas, paskyrimo metu ir jau paskyrus ir buvę (atšaukti, atleisti, nušalinti) valdymo organai, vyresnioji vadovybė ir darbuotojai.
3. Šio straipsnio 2 dalies 1, 2, 3, 7, 8, 9 punktuose nurodyti asmenys privalo nustatyti vidaus tvarkos taisykles, kuriomis būtų užtikrinta, kad su informacija, gauta atliekant šiame įstatyme nustatytas funkcijas, galėtų susipažinti tik tiesiogiai pertvarkymo procese dalyvaujantys asmenys, ir būtų nustatyti kiti tokios informacijos apsaugą užtikrinantys reikalavimai.
>>> 4. Šio straipsnio 1 dalyje nustatytas reikalavimas netaikomas, jeigu informacijos, gautos šio įstatymo tikslais, atskleidimas yra būtinas šiame įstatyme nustatytoms funkcijoms tinkamai atlikti arba jeigu atskleidžiama informacija yra apibendrinta ir neįmanoma atpažinti atskirų įstaigų arba šio įstatymo [[1 straipsnio 2 dalies 4, 4^1 ar 5 punkte]] nurodytų subjektų, arba jeigu gaunamas aiškus išankstinis informaciją pateikusios institucijos, įstaigos arba šio įstatymo 1 straipsnio 2 dalies 4, 4^1 ar 5 punkte nurodyto subjekto sutikimas.
5. Kiekvieno šio straipsnio 2 dalies 1−7 punktuose nurodyto subjekto darbuotojai ir šio subjekto pasitelkti ekspertai ar konsultantai turi teisę tarpusavyje keistis šiame straipsnyje nurodyta saugoma informacija.
6. Pertvarkymo ir priežiūros institucijos, įskaitant jų darbuotojus ir pasitelktus ekspertus ar konsultantus, vykdydamos šiame įstatyme nustatytas funkcijas, turi teisę keistis informacija, gauta šio įstatymo tikslais, tarpusavyje ir su kitomis valstybių narių pertvarkymo institucijomis ir priežiūros institucijomis, valstybių narių centrinės valdžios institucijomis, atsakingomis už valstybės narės ekonomiką, finansus ir biudžetą, centriniais bankais, indėlių draudimo sistemomis, investuotojų kompensavimo sistemomis, institucijomis, atsakingomis už bankroto procedūrą, institucijomis, atsakingomis už finansų sistemų stabilumą valstybėse narėse, taikant makrolygio rizikos ribojimo taisykles, asmenimis, atsakingais už įstatymuose numatyto finansinių ataskaitų audito atlikimą, ir institucijomis, atsakingomis už šių asmenų priežiūrą, Europos bankininkystės institucija pagal šio įstatymo 115 straipsnį, trečiųjų valstybių institucijomis, atliekančiomis analogiškas pertvarkymo institucijų funkcijas, taikant griežtesnius informacijos apsaugos reikalavimus, potencialiais įsigyjančiaisiais asmenimis, Lietuvos Respublikos Seimo laikinosiomis tyrimo komisijomis, veikiančiomis pagal Lietuvos Respublikos Seimo laikinųjų tyrimo komisijų įstatymą, jeigu informacija būtina jų funkcijoms atlikti, ir kitomis valstybės institucijomis, jeigu tokia informacija reikalinga jų funkcijoms atlikti ir būtina pertvarkymo veiksmams planuoti ar vykdyti.
7. Informacija, gauta šio įstatymo tikslais, gali būti perduota Lietuvos Respublikos baudžiamojo proceso kodekse nustatytais pagrindais, jeigu ji reikalinga ikiteisminiam tyrimui atlikti arba baudžiamajai bylai teisme nagrinėti, taip pat teismui, kai įstatymų nustatyta tvarka yra apskųstas pagal šį įstatymą priimtas priežiūros arba pertvarkymo institucijos sprendimas, arba kitais atvejais, kai tokia informacija būtina civilinei arba administracinei bylai teisme išnagrinėti.
8. Vertinant žalos, atsiradusios nesilaikant šiame straipsnyje nustatytų reikalavimų, dydį, turi būti įvertintas poveikis, kurį informacijos, gautos šio įstatymo tikslais, atskleidimas galėtų turėti su finansų, pinigų ar ekonomikos politika susijusiam viešajam interesui, fizinių ir juridinių asmenų, komerciniams interesams, tikrinimų tikslui, tyrimams ir auditui. Vertinant tokios informacijos atskleidimo poveikį turi būti įvertintas ir šio įstatymo 5, 8, 13, 15 ir 16 straipsniuose nurodyto gaivinimo ir pertvarkymo plano turinio ir bet kurio pagal šio įstatymo 7, 10, 11 ir 20 straipsnius atlikto sėkmingo pertvarkymo vertinimo rezultatų atskleidimo poveikis.

Cited law (Lietuvos Respublikos finansinio tvarumo įstatymas), 1 straipsnis today:
1 straipsnis. Įstatymo paskirtis ir taikymo sritis
1. Šio įstatymo tikslas – reglamentuoti patikimą finansų sektoriaus gaivinimo ir pertvarkymo veikimą, siekiant vykdyti šio straipsnio 2 dalyje nurodytų subjektų nemokumo prevenciją, o jeigu šie subjektai tampa nemokūs, – sumažinti neigiamas pasekmes išsaugant sistemiškai svarbias jų funkcijas ir apsaugant visuomenės interesus.
2. Šis įstatymas, išskyrus šio įstatymo V^1 skyrių, taikomas šiems finansų sektoriaus subjektams:
1) Lietuvos Respublikoje įsteigtiems bankams;
2) centrinėms kredito unijoms;
3) Lietuvos Respublikoje įsteigtoms finansų maklerio įmonėms, kurioms taikomas Lietuvos Respublikos finansinių priemonių rinkų įstatymo 14 straipsnio 2 dalyje nustatytas reikalavimas;
4) Lietuvos Respublikoje įsteigtoms finansų kontroliuojančiosioms bendrovėms, mišrios veiklos finansų kontroliuojančiosioms įmonėms ir mišrios veiklos kontroliuojančiosioms bendrovėms;
5) Lietuvos Respublikoje įsteigtoms finansų įmonėms, kurios yra šios dalies 1–4 punktuose nurodytų subjektų patronuojamosios įmonės ir kurioms taikoma patronuojančiosios įmonės jungtinė (konsoliduota) priežiūra pagal 2013 m. birželio 26 d. Europos Parlamento ir Tarybos reglamento (ES) Nr. 575/2013 dėl prudencinių reikalavimų kredito įstaigoms ir investicinėms įmonėms ir kuriuo iš dalies keičiamas Reglamentas (ES) Nr. 648/2012 (su visais pakeitimais) 6–17 straipsnius;
6) kredito įstaigų ir finansų maklerio įmonių, įsteigtų trečiosiose ne Europos ekonominės erdvės valstybėse (toliau – trečiosios valstybės), filialams, įsteigtiems Lietuvos Respublikoje.
2^1.^ Šio įstatymo V^1 ir VI skyrių nuostatos taikomos Lietuvos Respublikoje įsteigtoms pagrindinėms sandorio šalims.
2^2. Šio straipsnio 2 dalyje nurodytiems finansų sektoriaus subjektams, kuriems taip pat suteiktas veiklos leidimas pagal Reglamento (ES) Nr. 648/2012 14 straipsnį, taikomos tik šio įstatymo V^1, VI ir VII skyrių nuostatos.
3. Šiame įstatyme reglamentuojamiems santykiams kiti įstatymai taikomi tiek, kiek šis įstatymas nenustato kitaip.
4. Šiuo įstatymu įgyvendinami Įstatymo priede nurodyti Europos Sąjungos teisės aktai.
5. Šio įstatymo nuostatos, išskyrus šio įstatymo V^1 skyrių, taikomos atsižvelgiant į Reglamento (ES) Nr. 806/2014 ir jo įgyvendinamųjų teisės aktų nuostatas.

### d1aa74579048
Tool says: the cited place does not exist in the same law.
Details: „1 straipsnio 2 dalies 4, 4^1 ar 5 punkte“ → Lietuvos Respublikos finansinio tvarumo įstatymas 1 str. 2 d. 4^1 p.
Reference: „1 straipsnio 2 dalies 4, 4^1 ar 5 punkte“ at 99 str. 4 d.

### b39a59b8a00a
Tool says: the cited place does not exist in the same law.
Details: „1 straipsnio 2 dalies 4, 4^1 ar 5 punkte“ → Lietuvos Respublikos finansinio tvarumo įstatymas 1 str. 2 d. 4^1 p.
Reference: „1 straipsnio 2 dalies 4, 4^1 ar 5 punkte“ at 99 str. 4 d.

---

## Lietuvos Respublikos reglamentuojamų profesinių kvalifikacijų pripažinimo įstatymas
Citing article, whole:
59 straipsnis. Profesinių kvalifikacijų pripažinimo koordinatorius
1. Lietuvos Respublikos Vyriausybės įgaliota institucija paskiria profesinių kvalifikacijų pripažinimo koordinatorių ir praneša apie tai Europos Komisijai, taip pat kitoms valstybėms narėms.
2. Profesinių kvalifikacijų pripažinimo koordinatorius:
1) koordinuoja Lietuvos Respublikos kompetentingų institucijų veiklą įgyvendinant šio įstatymo nuostatas;
2) renka informaciją, kuri reikalinga šio įstatymo nuostatoms įgyvendinti;
3) praneša kitoms valstybėms narėms ir Europos Komisijai apie Lietuvos Respublikos kompetentingas institucijas, nurodytas šio įstatymo 58 straipsnio 6 dalyje;
>>> 3^1) teikia pasiūlymus Lietuvos Respublikos kompetentingai institucijai dėl nuostatų atitikties proporcingumo principui, kaip jis apibrėžtas Lietuvos Respublikos teisėkūros pagrindų įstatyme, peržiūros;
4) dalyvauja Europos Komisijos Profesinių kvalifikacijų pripažinimo komiteto veikloje;
5) nagrinėja pasiūlymus dėl bendrųjų profesinio pasirengimo pagrindų ir bendrųjų profesinio pasirengimo testų, kurie numatyti šio įstatymo 48 ir 49 straipsniuose;
6) keičiasi informacija ir geriausia praktika, siekdamas Lietuvos Respublikoje optimizuoti tęstinį kvalifikacijos tobulinimą asmenims, kurių turimoms profesinėms kvalifikacijoms taikomas šio įstatymo III dalies III skyrius;
7) keičiasi informacija ir geriausios praktikos pavyzdžiais taikant šio įstatymo 16 straipsnyje nurodytas kompensacines priemones;
8) teikia prašymus Europos Komisijos Profesinių kvalifikacijų pripažinimo komitetui dėl atsiradusių sunkumų konkrečioje srityje taikant šio įstatymo nuostatas;
9) identifikuoja Lietuvos Respublikoje profesijas, kurios atitinka reglamentuojamos profesijos sąvoką, kaip ji apibrėžta šio įstatymo 3 straipsnio 22 dalyje, ir jų sąrašą (toliau – Lietuvos Respublikoje reglamentuojamų profesijų sąrašas) teikia Lietuvos Respublikos kontaktiniam centrui (toliau – Kontaktinis centras);
10) informuoja Europos Komisiją apie Lietuvos Respublikoje reglamentuojamų profesijų, reglamentuojamo rengimo ir šio įstatymo 13 straipsnio 4 dalies 2 punkte nurodyto specialios struktūros rengimo sąrašų pakeitimus;
11) informuoja Europos Komisiją apie Lietuvos Respublikos asociacijas ir organizacijas, kurioms Lietuvos Respublikos teisės aktų nustatyta tvarka suteikti įgaliojimai, nurodyti šio įstatymo 4 straipsnio 5 dalyje;
12) inicijuoja įvairių klausimų dėl reglamentuojamų profesinių kvalifikacijų pripažinimo sprendimą;
13) pagal kompetenciją užtikrina vienodą šio įstatymo nuostatų taikymą;
14) teikia išvadas dėl institucijų pateiktų teisės aktų projektų proporcingumo vertinimo.
3. Profesinių kvalifikacijų pripažinimo koordinatorius turi teisę gauti informaciją iš Lietuvos Respublikos kompetentingų institucijų ir šio įstatymo 62 straipsnyje nurodyto Lietuvos Respublikos pagalbos centro šio straipsnio 2 dalyje numatytoms pareigoms atlikti.
4. Profesinių kvalifikacijų pripažinimo koordinatorius kartu su Lietuvos Respublikos kompetentingomis institucijomis:
1) tikrina, ar reikalavimai, kurie taikomi pagal Lietuvos Respublikos teisinę sistemą ir kuriais apribojama teisė pradėti dirbti pagal reglamentuojamą profesiją arba konkrečios profesinės kvalifikacijos turėtojui ribojama teisė užsiimti ta profesine veikla, įskaitant naudojimąsi profesiniu vardu ir veiklos pagal tokį profesinį vardą vykdymą (toliau šiame straipsnyje – reikalavimai), yra suderinami su toliau išvardytais principais:
a) neturi būti nei tiesiogiai, nei netiesiogiai diskriminaciniai dėl pilietybės ar gyvenamosios vietos;
b) turi būti pagrįsti svarbiomis bendrojo intereso priežastimis;
c) turi būti tinkami siekiant įgyvendinti nustatytą tikslą ir jais neturi būti reikalaujama daugiau, negu būtina tam tikslui pasiekti;
2) kas dveji metai pateikia Europos Komisijai profesinių kvalifikacijų pripažinimo sistemos taikymo ataskaitą ir priimtų sprendimų statistinę suvestinę bei pagrindinių šio įstatymo taikymo problemų sąrašą;
3) per šešis mėnesius nuo šios dalies 1 punkte nurodytų reikalavimų priėmimo dienos pateikia Europos Komisijai informaciją apie juos ir nurodo priežastis, kodėl tokie reikalavimai atitinka šios dalies 1 punkte nurodytus principus;
4) kas dvejus metus Europos Komisijai pateikia ataskaitą apie panaikintus arba mažiau ribojančius šios dalies 1 punkte nurodytus reikalavimus;
5) teikia informaciją Europos Komisijai apie šio įstatymo nuostatų įgyvendinimą.
5. Nuo 2016 m. sausio 18 d. į šio straipsnio 4 dalies 2 punkte nurodytą priimtų sprendimų statistinę suvestinę įtraukiama išsami informacija apie sprendimų, priimtų pagal šį įstatymą, skaičių ir tipus, įskaitant kompetentingų institucijų pagal šio įstatymo 6 straipsnį priimtų sprendimų dėl teisės iš dalies užsiimti profesine veikla tipus, ir pagrindinių problemų, kylančių taikant šį įstatymą, apibūdinimas.

### 7931f4777454
Tool says: a term is said to be defined in a law that does not define it.
Details: Sąvoka „dėl nuostatų atitikties proporcingumo principui“ apibrėžiama pagal  teisėkūros pagrindų įstatymas, bet tarp ten apibrėžtų sąvokų tokios nerasta

---

## Lietuvos Respublikos bankų įstatymas
Citing article, whole:
52 straipsnis. Vidinio skolinimo apribojimai
>>> 1. Skolinimas banko vadovams, su jais artimos giminystės, svainystės ryšiais susijusiems, partnerystę sudariusiems fiziniams asmenims ir juridiniams asmenims, kurių kvalifikuotąją įstatinio kapitalo ir (arba) balsavimo teisių dalį turi banko vadovai, su jais artimos giminystės, svainystės ryšiais susiję, partnerystę sudarę asmenys arba kuriems šie asmenys gali daryti reikšmingą įtaką, kaip ji apibrėžta 2023 m. rugsėjo 13 d. Komisijos reglamento (ES) 2023/1803, kuriuo pagal Europos Parlamento ir Tarybos reglamentą (EB) Nr. 1606/2002 priimami tam tikri tarptautiniai apskaitos standartai, su visais pakeitimais priedo „28-asis Tarptautinis apskaitos standartas. Investicijos į asocijuotąsias įmones ir bendrąsias įmones“ 3 dalyje, arba kuriuose šie asmenys yra vyresnioji vadovybė ar vadovai, negali viršyti banko stebėtojų tarybos nustatytų dydžių. Tokio skolinimo sąlygas ir tvarką nustato banko stebėtojų taryba.
2. Skolinimo sąlygos šio straipsnio 1 dalyje nurodytiems asmenims negali būti palankesnės, negu kitiems banko klientams nustatytos skolinimo sąlygos.

### x196378b8eae
Tool says: the date of a cited EU act differs from other citations.
Details: cituojamo akto data ar numeris nesutampa | cited: 2023-09-13, key: ['EU', 'reglament', '2023/1803'], issuer: įtaką kaip ji apibrėžta, dates: {'2023-08-13': 1, '2023-09-13': 1}

---

## Lietuvos Respublikos ūkinių bendrijų įstatymas
Citing article, whole:
7 straipsnis. Bendrosios jungtinės veiklos sutartis
1. Bendrijos steigimo ir veiklos pagrindas yra bendrosios jungtinės veiklos sutartis, kurią gali sudaryti veiksnūs fiziniai asmenys, taip pat juridiniai asmenys.
2. Jungtinės veiklos sutartyje turi būti numatyta:
1) bendrijos pavadinimas (firmos vardas);
2) bendrijos veiklos pobūdis;
3) fizinių asmenų, kurie yra bendrijos tikrieji nariai arba komanditoriai, pavardės, vardai ir adresai;
4) įmonių bei organizacijų, kurios yra bendrijos tikrieji nariai arba komanditoriai, pavadinimai, buveinės, banko sąskaitų numeriai ir kiti šių sąskaitų rekvizitai;
5) tikrųjų narių ir komanditorių teisės ir pareigos;
6) tikrųjų narių ir komanditorių dalys bendrosios nuosavybės teisėje, išreikštos trupmena arba procentais ir kiekvieno iš jų piniginių ir nepiniginių (turto ir intelektinės veiklos produktų, esančių nuosavybės teisės objektais) pradinių įnašų dydis, nepiniginių įnašų įvertinimas, įnašų įmokėjimo bei perdavimo bendrijai tvarka ir terminai;
7) tikrųjų narių darbo įvertinimo ir atsiskaitymo su jais taisyklės;
8) pinigų paėmimo asmeniniams reikalams iš bendrijos kasos tvarka;
9) pajamų ir nuostolių paskirstymo taisyklės;
10) tikrųjų narių ir komanditorių išstojimo ir pašalinimo iš bendrijos bei naujų narių priėmimo į ją sąlygos ir tvarka;
11) bendrijos valdymo, jos reikalų tvarkymo taisyklės ir jų keitimo sąlygos;
12) asmenų, įgaliotų atstovauti bendrijai, tai pat tvarkyti kitus jos reikalus, pavardės, vardai, adresai ir įgalinimai;
13) nutarimų priėmimo (balsavimo) tvarka;
14) klausimai, dėl kurių nutarimai priimami tik tada, kai sutinka (vienbalsiai) visi nariai;
15) bendrijos reorganizavimo bei likvidavimo tvarka.
2. Bendrosios jungtinės veiklos sutartyje gali būti numatomos ir kitos nuostatos, neprieštaraujančios šiam bei kitiems Lietuvos Respublikos įstatymams.
3. Bendrosios jungtinės veiklos sutartį pasirašo kiekvienas steigiamos bendrijos narys. Sutartis tvirtinama notariškai. Notariškai turi būti patvirtinta tiek sutarties egzempliorių, kiek yra bendrijos narių ir kiek reikia egzempliorių bendrijai įregistruoti.
4. Bendrija laikoma įsteigta nuo jos įregistravimo dienos.
5. Priėmus į bendriją naują tikrąjį narį vietoj pašalinto arba išstojusio iš bendrijos tikrojo nario, turi būti parengta ir notariškai patvirtinta nauja bendrosios jungtinės veiklos sutartis, o bendrija – perregistruota. Priėmus į bendriją naują komanditorių vietoj pašalintojo arba išstojusiojo iš bendrijos, bendrosios jungtinės veiklos sutartis pakeičiama. Sutarties pakeitimai turi būti notariškai patvirtinti ir įsigalioja nuo jų įregistravimo dienos.
6. Bendrosios jungtinės veiklos sutartis gali būti pripažinta negaliojančia tik teismine tvarka, jeigu yra sandorių negaliojimo pagrindai, numatyti Lietuvos Respublikos civilinio kodekso.
7. Pripažinus bendrosios jungtinės veiklos sutartį negaliojančia, sandoriai su trečiaisiais asmenimis tebegalioja, išskyrus tuos, kurie pagal Lietuvos Respublikos civilinį kodeksą laikomi negaliojančiais.

### fc2f1f175965
Tool says: two units in force carry the same number.
Details: level: part; number(s) printed twice: ['2']

---

## Lietuvos Respublikos Lietuvos valstybinio komercinio banko restruktūrizavimo įstatymas
Citing article, whole:
3 straipsnis. Lietuvos valstybinio komercinio banko restruktūrizavimas
>>> ¶1 Vyriausybė restruktūrizuoja Lietuvos valstybinį komercinį banką Vyriausybės vertybinių popierių emisijos bankams restruktūrizuoti įstatymo nustatyta tvarka, tik anuliavus pagal Komercinių bankų įstatymo 34 straipsnio 6 dalį šio banko akcinį kapitalą.

### 11c7a0f71622
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2009-08-04: Lietuvos Respublikos Vyriausybės vertybinių popierių emisijos bankams restruktūrizuoti įstatymas
Register: the cited law is not in force since 2009-08-04.

---

## Baudžiamojo proceso kodeksas
Citing article, long: the part in question whole, the rest shortened:
71^1 straipsnis. Asmens perdavimas pagal Europos arešto orderį
1. Lietuvos Respublikos pilietis ar užsienietis, Europos arešto orderį išdavusioje valstybėje įtariamas padaręs nusikalstamą veiką arba neatlikęs šioje valstybėje paskirt […]
2. Jeigu asmuo, dėl kurio išduotas Europos arešto orderis, nesupranta kalbos, kuria yra parengtas arba į kurią Europos arešto orderį išdavusios valstybės yra išverstas Europos arešto orderis, Europos arešto orderis turi būti raštu išverstas į šio asmens gimtąją kalbą arba į kitą kalbą, kurią jis moka. Asmens, dėl kurio išduotas Europos arešto orderis, sutikimu gali būti užtikrintas Europos arešto orderio vertimas žodžiu, jeigu tai neprieštarauja teisingumo interesams.
3. Asmuo Europos arešto orderį išdavusiai valstybei perduodamas šio Kodekso 72–77 straipsniuose nustatyta tvarka. Jeigu asmuo sutiko būti perduotas Europos arešto orderį  […]
>>> 4. Išimtiniais atvejais šio straipsnio [[2 dalyje]] nustatyti terminai gali būti pratęsti iki trisdešimties dienų, tačiau apie pratęsimo priežastis būtina nedelsiant pranešti Europos arešto orderį išdavusios valstybės institucijai. Jeigu ypatingais atvejais ir pratęstas terminas nėra pakankamas, apie uždelsimo priežastis turi būti pranešama Europos Sąjungos baudžiamojo persekiojimo institucijai (Eurojustui).
5. Jeigu Europos arešto orderis išduotas dėl asmens, pagal tarptautinės teisės normas turinčio imunitetą nuo baudžiamosios jurisdikcijos, arba jeigu nėra kompetentingos i […]
6. Asmuo Europos arešto orderį išdavusiai valstybei perduodamas tik dėl baudžiamojo persekiojimo už tame orderyje nurodytą nusikalstamą veiką ar paskirtos bausmės vykdymo […]
7. Jeigu užsienio valstybė po to, kai Lietuvos Respublika jai perdavė asmenį pagal Europos arešto orderį, pateikia prašymą dėl šio asmens baudžiamojo persekiojimo ar pask […]
8. Europos arešto orderį išdavusios valstybės prašymu Lietuvos Respublikos generalinė prokuratūra užtikrina daiktų ir dokumentų, turinčių reikšmės nusikalstamai veikai ti […]
9. Lietuvos Respublikos pilietis ar užsienietis, dėl kurio yra išduotas Lietuvos Respublikos baudžiamojo kodekso 9^1 straipsnio 5 dalies 4 punkte nustatytas sąlygas atiti […]
10. Lietuvos Respublikos pilietis ar užsienietis, kurį prašoma perduoti iš Lietuvos Respublikos pagal Europos arešto orderį, turi teisę prašyti, kad iki jo perdavimo iš L […]
11. Jeigu iki sprendimo dėl asmens perdavimo priėmimo Europos arešto orderį išdavusios valstybės kompetentinga institucija pateikė prašymą išklausyti asmenį, dėl kurio Eu […]
Kodeksas papildytas straipsniu:

Cited place: in the same article, shown above.

OLDER EDITION (2017-01-01) of the cited article:
71^1 straipsnis. Asmens perdavimas pagal Europos arešto orderį
1. Lietuvos Respublikos pilietis ar užsienietis, Europos arešto orderį išdavusioje valstybėje įtariamas padaręs nusikalstamą veiką arba neatlikęs šioje valstybėje paskirt […]
2. Asmuo Europos arešto orderį išdavusiai valstybei perduodamas šio Kodekso 72–77 straipsniuose nustatyta tvarka. Jeigu asmuo sutiko būti perduotas Europos arešto orderį išdavusiai valstybei, sprendimas dėl jo perdavimo turi būti priimtas ne vėliau kaip per dešimt dienų nuo jo rašytinio sutikimo dienos. Kitais atvejais sprendimas dėl asmens perdavimo turi būti priimtas ne vėliau kaip per šešiasdešimt dienų nuo jo suėmimo dienos.
3. Išimtiniais atvejais šio straipsnio 2 dalyje nustatyti terminai gali būti pratęsti iki trisdešimties dienų, tačiau apie pratęsimo priežastis būtina nedelsiant pranešti […]
4. Jeigu Europos arešto orderis išduotas dėl asmens, pagal tarptautinės teisės normas turinčio imunitetą nuo baudžiamosios jurisdikcijos, arba jeigu nėra kompetentingos i […]
5. Asmuo Europos arešto orderį išdavusiai valstybei perduodamas tik dėl baudžiamojo persekiojimo už tame orderyje nurodytą nusikalstamą veiką ar paskirtos bausmės vykdymo […]
6. Jeigu užsienio valstybė po to, kai Lietuvos Respublika jai perdavė asmenį pagal Europos arešto orderį, pateikia prašymą dėl šio asmens baudžiamojo persekiojimo ar pask […]
7. Europos arešto orderį išdavusios valstybės prašymu Lietuvos Respublikos generalinė prokuratūra užtikrina daiktų ir dokumentų, turinčių reikšmės nusikalstamai veikai ti […]
8. Lietuvos Respublikos pilietis ar užsienietis, dėl kurio yra išduotas Lietuvos Respublikos baudžiamojo kodekso 9^1 straipsnio 5 dalies 4 punkte nustatytas sąlygas atiti […]
Kodeksas papildytas straipsniu:

OLDER EDITION (2017-01-01) of the citing provision (71^1 str. 4 d.):
3. Išimtiniais atvejais šio straipsnio 2 dalyje nustatyti terminai gali būti pratęsti iki trisdešimties dienų, tačiau apie pratęsimo priežastis būtina nedelsiant pranešti Europos arešto orderį išdavusios valstybės institucijai. Jeigu ypatingais atvejais ir pratęstas terminas nėra pakankamas, apie uždelsimo priežastis turi būti pranešama Europos Sąjungos baudžiamojo persekiojimo institucijai (Eurojustui).

### f12f9f0eaa05
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „2 dalyje“ veda į  baudžiamojo proceso kodekso patvirtinimo, įsigaliojimo ir į 71^1 str. 2 d., bet tekstas, kuris ten buvo 2017-01-01 redakcijoje, dabar yra 71^1 str. 3 d.
Reference: „2 dalyje“ at 71^1 str. 4 d.

---

## Lietuvos Respublikos finansinės apskaitos įstatymas
Citing article, whole:
11 straipsnis. Apskaitos tvarkymo reikalavimai
1. Subjektai apskaitą tvarko taip, kad užtikrintų finansinių ataskaitų parengimą:
1) pagal tarptautinius finansinės atskaitomybės standartus šie subjektai:
a) finansų maklerio įmonės;
b) reguliuojamos rinkos operatorius;
c) Centrinis vertybinių popierių depozitoriumas;
d) draudimo įmonės, perdraudimo įmonės;
e) valdymo įmonės, veikiančios pagal Kolektyvinio investavimo subjektų įstatymą, Lietuvos Respublikos informuotiesiems investuotojams skirtų kolektyvinio investavimo subjektų įstatymą, Lietuvos Respublikos alternatyviųjų kolektyvinio investavimo subjektų valdytojų įstatymą ir Lietuvos Respublikos papildomo savanoriško pensijų kaupimo įstatymą;
f) kredito įstaigos, išskyrus kredito unijas;
g) valstybės valdomos įmonės, kurios pagal Lietuvos Respublikos finansinių ataskaitų audito įstatymą priskiriamos viešojo intereso įmonėms;
h) su turtu susietų žetonų, kaip jie apibrėžti 2023 m. gegužės 31 d. Europos Parlamento ir Tarybos reglamento (ES) 2023/1114 dėl kriptoturto rinkų, kuriuo iš dalies keičiami reglamentai (ES) Nr. 1093/2010 bei (ES) Nr. 1095/2010 ir direktyvos 2013/36/ES bei (ES) 2019/1937, 3 straipsnio 1 dalies 6 punkte, leidėjai;
Papildyta papunkčiu:
i) elektroninių pinigų įstaigos, leidžiančios reikšmingus elektroninių pinigų žetonus, kaip tai suprantama pagal Reglamento (ES) 2023/1114 56 ir 57 straipsnius;
Papildyta papunkčiu:
j) kriptoturto paslaugų teikėjai, kaip jie apibrėžti Reglamento (ES) 2023/1114 3 straipsnio 1 dalies 15 punkte.
Papildyta papunkčiu:
2) pagal Lietuvos finansinės atskaitomybės standartus arba tarptautinius finansinės atskaitomybės standartus šie subjektai:
a) pelno siekiantys ribotos civilinės atsakomybės juridiniai asmenys, išskyrus šio straipsnio 1 punkte nurodytus subjektus;
b) investiciniai fondai;
c) profesinių pensijų fondai, veikiantys pagal Lietuvos Respublikos profesinių pensijų kaupimo įstatymą;
>>> d) neribotos civilinės atsakomybės juridiniai asmenys, kai savo nuožiūra nusprendžia parengti finansines ataskaitas arba kai Įmonių atskaitomybės įstatymas įpareigoja jas parengti;
3) pagal Lietuvos finansinės atskaitomybės standartus šie subjektai:
a) pensijų fondai, veikiantys pagal Pensijų kaupimo įstatymą ir Papildomo savanoriško pensijų kaupimo įstatymą;
b) kredito unijos;
c) viešojo sektoriaus subjektams nepriskiriami pelno nesiekiantys juridiniai asmenys;
4) pagal viešojo sektoriaus apskaitos ir finansinės atskaitomybės standartus – viešojo sektoriaus subjektai.
2. Parengti konsoliduotąsias finansines ataskaitas privalantys subjektai, kurių vertybiniais popieriais leista prekiauti reguliuojamoje rinkoje, apskaitą tvarko taip, kad užtikrintų konsoliduotųjų finansinių ataskaitų parengimą pagal tarptautinius finansinės atskaitomybės standartus.
3. Vyriausybė arba jos įgaliota institucija nustato apskaitos tvarką, taikomą:
1) ūkininkams;
2) kitiems gyventojams, kurie vykdo individualią veiklą.
4. Religinės bendruomenės, bendrijos ir centrai apskaitą tvarko pagal Lietuvos finansinės atskaitomybės standartus arba savo kanonuose, statutuose ar kituose veiklos dokumentuose nustatyta tvarka tiek, kiek ji neprieštarauja šio įstatymo nuostatoms.

### ef61fe2e408a
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2024-07-01: Lietuvos Respublikos įmonių atskaitomybės įstatymas
Register: the cited law is not in force since 2024-07-01.

---

## Lietuvos Respublikos pridėtinės vertės mokesčio įstatymas
Citing article, whole:
88^1 straipsnis. Prekių tiekimo ir (arba) paslaugų teikimo į kitas valstybes nares ataskaita
>>> 1. PVM mokėtojai, tiekiantys į kitą valstybę narę prekes, taip pat PVM mokėtojai, įskaitant PVM mokėtojus, taikančius smulkiojo verslo schemą Lietuvoje, teikiantys paslaugas, kurių teikimo vieta remiantis kriterijais, nustatančiais paslaugų teikimo vietą, yra kita valstybė narė (pagal nuostatas, iš esmės tolygias šio Įstatymo 13 straipsnio 2 dalies 1 punkto nuostatoms), pasibaigus kalendoriniam mėnesiui iki kito kalendorinio mėnesio 25 dienos privalo pateikti vietos mokesčio administratoriui, kurio veiklos teritorijoje jie registruoti mokesčių mokėtojais, prekių tiekimo ir (arba) paslaugų teikimo į kitas valstybes nares ataskaitas. Šiose ataskaitose pateikiama informacija apie kitų valstybių narių PVM mokėtojus, kuriems buvo patiektos prekės taikant šio Įstatymo 49 straipsnio 1 ir 4 dalių nuostatas, PVM mokėtojus, kuriems kitoje valstybėje narėje buvo patiektos iš kitos valstybės narės įsigytos prekės taikant šio Įstatymo [[122 straipsnio 3 dalies]] nuostatas, ir PVM mokėtojus, kuriems kitos valstybės narės teritorijoje buvo suteiktos šio Įstatymo 13 straipsnio 2 dalies 1 punkte nurodytos paslaugos (išskyrus paslaugas, kurios toje kitoje valstybėje narėje yra neapmokestinamos PVM arba apmokestinamos taikant 0 procentų PVM tarifą), už kurias šie PVM mokėtojai privalo apskaičiuoti ir sumokėti PVM kitoje valstybėje narėje pagal nuostatas, iš esmės tolygias šio Įstatymo 95 straipsnio 2 dalies nuostatoms. Atitinkamo kalendorinio mėnesio ataskaitoje taip pat pateikiama informacija apie ankstesniais ataskaitiniais laikotarpiais įvykusio šioje dalyje nurodytų prekių tiekimo ir (arba) paslaugų teikimo apmokestinamosios vertės patikslinimus, atliktus per tą kalendorinį mėnesį dėl šio Įstatymo 15 straipsnio 19 dalyje nurodytų aplinkybių.
1^1. PVM mokėtojai, kurie išgabena prekes į kitą valstybę narę pagal prekių pristatymui, kad jos būtų patiektos pagal pareikalavimą, taikomas sąlygas, nustatytas šio Įstatymo 4^2 straipsnyje, tokį prekių išgabenimą privalo nurodyti prekių tiekimo ir (arba) paslaugų teikimo į kitas valstybes nares ataskaitoje pateikdami informaciją apie asmenų, nurodytų šio Įstatymo 4^2 straipsnio 1 dalies 3 punkte ar to paties straipsnio 2 dalyje PVM mokėtojo kodus ir informaciją apie bet kokį pateiktos informacijos pasikeitimą. Informacija pateikiama to kalendorinio mėnesio, kurį buvo išgabentos prekės arba pasikeitė informacija, prekių tiekimo ir (arba) paslaugų teikimo į kitas valstybes nares ataskaitoje.
2. Išregistruojamas iš PVM mokėtojų ar likviduojamas asmuo prekių tiekimo ir (arba) paslaugų teikimo į kitas valstybes nares ataskaitą privalo pateikti ta pačia tvarka kaip ir PVM deklaraciją ir joje nurodyti duomenis nuo atitinkamo kalendorinio mėnesio pradžios iki išregistravimo iš PVM mokėtojų ar likvidavimo.
3. Prekių tiekimo ir (arba) paslaugų teikimo į kitas valstybes nares ataskaitos formą, reikalaujamus joje pateikti duomenis, ataskaitos užpildymo ir pateikimo tvarką nustato centrinis mokesčio administratorius.
Įstatymas papildytas straipsniu:

Cited law (Lietuvos Respublikos pridėtinės vertės mokesčio įstatymas), 122 straipsnis today:
122 straipsnis. Neteko galios nuo 2008-01-01.

### a6e2eac3e64b
Tool says: the cited place of the same law has been repealed.
Details: „122 straipsnio 3 dalies“ → Lietuvos Respublikos pridėtinės vertės mokesčio įstatymas 122
Reference: „122 straipsnio 3 dalies“ at 88^1 str. 1 d.

---

## Lietuvos Respublikos investicijų įstatymas
Citing article, whole:
7 straipsnis. Investicijų apsauga atlygintino paėmimo atveju
1. Investavimo objekto atlygintinas paėmimas galimas tik Lietuvos Respublikos įstatymų nustatytais atvejais ir tvarka ir tik visuomenės poreikiams, investuotojui (investuotojams) teisingai atlyginant Vyriausybės nustatyta tvarka.
>>> 2. Atlyginimo už paimtą investavimo objektą dydis nustatomas Lietuvos Respublikos turto ir verslo vertinimo pagrindų įstatymu ir kitais teisės aktais nustatyta tvarka ir turi atitikti jo rinkos vertę, buvusią prieš pat atlygintiną paėmimą arba prieš viešą paskelbimą apie tai, atsižvelgiant, kas pirmiau įvyksta (toliau – vertinimo dieną). Atlyginimas turi būti išmokamas ne vėliau kaip per 3 mėnesius nuo investavimo objekto atlygintino paėmimo dienos Lietuvos nacionaline valiuta. Į atlyginimo sumą įskaičiuojamos palūkanos, lygios Vyriausybės vertybinių popierių, kurių trukmė iki vienerių metų, aukcionų, įvykusių praėjusį kalendorinį ketvirtį, metinės palūkanų normos aritmetiniam svertiniam vidurkiui per laikotarpį nuo investavimo objekto atlygintino paėmimo iki atlyginimo išmokėjimo dienos (toliau vėlavimo laikotarpiui).
3. Užsienio investuotojo prašymu atlyginimas jam išmokamas bet kuria užsienio valiuta, dėl kurios yra skelbiama Londono tarpbankinės rinkos skolinimosi palūkanų norma (LIBOR). Atlyginimo suma perskaičiuojama pagal Europos centrinio banko skelbtą oficialų euro ir užsienio valiutų kursą vertinimo dieną, o tais atvejais, kai orientacinio euro ir užsienio valiutų santykio Europos centrinis bankas neskelbia, – pagal Lietuvos banko skelbiamą orientacinį euro ir užsienio valiutų santykį. Ūkiniai įvykiai ir ūkinės operacijos, kurių buvimas ir atlikimas ar rezultatų įforminimas Lietuvos Respublikos teisės aktų nustatyta tvarka susijęs su užsienio valiuta, apskaitoje perskaičiuojami į eurus pagal Lietuvos banko skelbiamą orientacinį euro ir užsienio valiutų santykį, jeigu kiti teisės aktai nenustato kitaip. Lietuvos banko paskelbtas orientacinis euro ir užsienio valiutų santykis apskaitoje taikomas nuo kitos darbo dienos po jo paskelbimo.
TREČIASIS SKIRSNIS
INVESTAVIMO YPATUMAI

### a6b524859ac1
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2026-05-01: Lietuvos Respublikos turto ir verslo vertinimo pagrindų įstatymas
Register: the cited law is not in force since 2026-05-01.

---

## Lietuvos Respublikos laisvės gynėjo teisinio statuso įstatymas
Citing article, whole:
3 straipsnis. Laisvės gynėjo kario savanorio teisinio statuso pripažinimas
1. Laisvės gynėjo kario savanorio teisinis statusas pripažįstamas:
1) asmenims, kurie atitinka šio įstatymo 2 straipsnio 1 dalyje apibrėžiamą laisvės gynėjo sąvoką, prisiekę būti ištikimi Lietuvos Respublikai, vadovaudamiesi 1990 m. liepos 17 d. Lietuvos Respublikos laikinuoju krašto apsaugos įstatymu Nr. I-384 ir 1990 m. lapkričio 20 d. Lietuvos Respublikos krašto apsaugos tarnybos įstatymu Nr. I-798, tarnavo Lietuvos Respublikos Vyriausybės 1990 m. balandžio 25 d. nutarimu Nr. 125 „Dėl kai kurių departamentų prie Lietuvos Respublikos Vyriausybės“ įkurtame Krašto apsaugos departamente prie Lietuvos Respublikos Vyriausybės, Krašto apsaugos departamento struktūriniuose padaliniuose, įgyvendindami krašto apsaugos koncepciją, kūrė ir formavo krašto apsaugos sistemą, gynė krašto teritoriją, saugojo valstybės sieną, svarbius valstybinius, ūkio ir kitus civilinius objektus, taip pat štabų darbuotojams;
>>> 2) asmenims, kurie atitinka šio įstatymo 2 straipsnio 1 dalyje apibrėžiamą laisvės gynėjo sąvoką, prisiekę būti ištikimi Lietuvos Respublikai, tarnavo Savanoriškojoje krašto apsaugos tarnyboje, įkurtoje 1991 m. sausio 17 d. Lietuvos Respublikos savanoriškosios krašto apsaugos tarnybos įstatymu Nr. I-958, ir įgyvendino Savanoriškosios krašto apsaugos tarnybos tikslus: rengė krašto apsaugos specialistus; saugojo svarbius valstybinius, ūkio objektus; padėjo likviduoti ekologinių katastrofų, stichinių nelaimių padarinius; esant būtinybei, padėjo pasienio apsaugos tarnyboms saugoti pasienį, o policijai – užtikrinti viešąją tvarką, palaikyti visuomenės rimtį ir saugumą; gresiant valstybės saugumui, vykdė teritorinę krašto gynybą; pagal Lietuvos Respublikos Vyriausybės atskirus nutarimus atliko valstybines užduotis, taip pat štabų darbuotojams.
2. Laisvės gynėjo kario savanorio teisinis statusas pripažįstamas asmeniui ir po jo mirties.

### b959b3677235
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 1998-05-27: Lietuvos Respublikos savanoriškosios krašto apsaugos tarnybos įstatymas
Register: the cited law is not in force since 1998-05-27.

---

## Lietuvos Respublikos pridėtinės vertės mokesčio įstatymas
Citing article, whole:
89 straipsnis. Už mokestinį laikotarpį mokėtinos į biudžetą PVM sumos apskaičiavimas
1. Apskaičiuojant už mokestinį laikotarpį mokėtiną į biudžetą PVM sumą, iš per mokestinį laikotarpį apskaičiuotos pardavimo PVM už patiektas prekes ir (arba) suteiktas paslaugas (išskyrus PVM, kurį šio Įstatymo nustatyta tvarka privalo išskaityti ir sumokėti prekių ir (arba) paslaugų pirkėjas) sumos, taip pat iš priklausančios mokėti į biudžetą PVM sumos už įsigytas prekes ir (arba) paslaugas, jeigu PVM mokėtojas šio Įstatymo nustatyta tvarka įpareigotas šį PVM apskaičiuoti (arba išskaityti) ir sumokėti, bei iš importo PVM sumos, įskaitytos vadovaujantis šio Įstatymo 94 straipsnio nuostatomis, atimama atskaitoma pirkimo ir (arba) importo PVM suma.
2. Jeigu per mokestinį laikotarpį turėjo būti tikslinama apmokestinamoji vertė ir (arba) PVM atskaita, šio straipsnio 1 dalyje nustatyta tvarka apskaičiuota mokėtina į biudžetą PVM suma didinama arba mažinama atitinkamomis apmokestinamąją vertę ir (arba) PVM atskaitą tikslinančiomis sumomis.
3. Neteko galios nuo 2016-10-01.
>>> 4. Jeigu skaičiuojant šio straipsnio [[1–3 dalyse]] nustatyta tvarka gaunamas neigiamas skaičius, laikoma, kad PVM mokėtojui už mokestinį laikotarpį susidarė grąžintina iš biudžeto PVM suma (šiame Įstatyme vadinama PVM skirtumu).

Cited place: in the same article, shown above.

### 1252eb31a712
Tool says: the cited place of the same law has been repealed.
Details: „1–3 dalyse“ → Lietuvos Respublikos pridėtinės vertės mokesčio įstatymas 89 str. 3 d.
Reference: „1–3 dalyse“ at 89 str. 4 d.
