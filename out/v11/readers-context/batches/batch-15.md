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

## Lietuvos Respublikos pirkimų, atliekamų vandentvarkos, energetikos, transporto ar pašto paslaugų srities perkančiųjų subjektų, įstatymas
Citing article, whole:
19 straipsnis. Vidaus sandoriai
1. Šio įstatymo reikalavimai netaikomi vidaus sandoriams, kuriuos perkantysis subjektas, kuris yra perkančioji organizacija, sudaro su kitu perkančiuoju subjektu ar perkančiąja organizacija, kai yra visos šios sąlygos kartu:
1) perkantysis subjektas, kuris yra perkančioji organizacija, kitą perkantįjį subjektą ar perkančiąją organizaciją kontroliuoja kaip savo paties tarnybą ar struktūrinį padalinį, darydamas lemiamą įtaką jo (jos) strateginiams tikslams ir reikšmingiems sprendimams, įskaitant sprendimus dėl: ilgalaikio turto investavimo, perleidimo, nuomos, įkeitimo, hipotekos; kitų ūkio subjektų akcijų įsigijimo arba perleidimo; teisės valdyti ūkio subjekto (subjektų) skyrius perdavimo. Tokią kontrolę gali atlikti ir kitas juridinis asmuo, kurį patį tokiu pačiu būdu kontroliuoja perkantysis subjektas, kuris yra perkančioji organizacija;
2) per paskutinius 3 finansinius metus daugiau kaip 80 procentų kontroliuojamo perkančiojo subjekto ar perkančiosios organizacijos gautų vidutinių pajamų iš pirkimo–pardavimo sutarčių sudaro pajamos, gautos iš sutarčių, sudarytų su kontroliuojančiu perkančiuoju subjektu, kuris yra perkančioji organizacija, ar su juridiniais asmenimis, kuriuos kontroliuoja tas perkantysis subjektas, ir skirtų jo (jų) poreikiams tenkinti ar funkcijoms atlikti. Jeigu kontroliuojamas perkantysis subjektas ar perkančioji organizacija vykdė veiklą mažiau kaip 3 finansinius metus, tai atitinkami rezultatai turi būti numatyti pagal jo (jos) veiklos planus;
3) kontroliuojamame perkančiajame subjekte ar perkančiojoje organizacijoje nėra tiesioginio privataus kapitalo dalyvavimo.
2. Vidaus sandoris gali būti sudaromas tik išimtiniu atveju, kai tenkinamos šio straipsnio 1 dalyje išdėstytos sąlygos ir kai:
1) perkant pagal šį įstatymą būtų neįmanoma užtikrinti paslaugos teikimo nepertraukiamumo, geros kokybės ir prieinamumo arba
2) įsigyjamos viešosios paslaugos, administruojamos vadovaujantis Lietuvos Respublikos vietos savivaldos įstatymo 9 straipsnio 2 dalimi arba
2 dalies 2 punkto redakcija, įsigaliojanti 2023-04-01:
>>> 2) įsigyjamos viešosios paslaugos, administruojamos vadovaujantis Lietuvos Respublikos vietos savivaldos įstatymo [[55 straipsnio 2 dalimi]] arba
3) vidaus administravimui reikalingas paslaugas įsigyja perkantysis subjektas (kuris yra perkančioji organizacija), kuris yra valstybės įmonė, akcinė bendrovė ir uždaroji akcinė bendrovė, kuriose valstybei nuosavybės teise priklausančios akcijos suteikia daugiau kaip 1/2 balsų visuotiniame akcininkų susirinkime.
3. Siekdamas sukurti sąlygas vidaus sandorių sudarymo priežiūrai, perkantysis subjektas, kuris yra perkančioji organizacija:
1) tvirtindamas šio įstatymo 38 straipsnio 1 dalyje nurodytus einamaisiais kalendoriniais metais planuojamų atlikti pirkimų planus, juose pateikia informaciją apie planuojamus atlikti šiame straipsnyje nurodytus pirkimus;
2) reikalauja iš tiekėjo, kad vykdant vidaus sandorius sąskaitos už įsigyjamas prekes, paslaugas ir darbus (toliau – sąskaitos faktūros) būtų teikiamos šio įstatymo 34 straipsnio 3 dalyje nustatyta tvarka;
3) per 15 dienų nuo vidaus sandorio sudarymo ar nuo kiekvieno jo pakeitimo, bet ne vėliau kaip iki pirmojo mokėjimo pagal juos pradžios, Centrinėje viešųjų pirkimų informacinėje sistemoje Viešųjų pirkimų tarnybos nustatyta tvarka paskelbia sudarytą sutartį ir visus jos pakeitimus;
4) per 30 dienų nuo ataskaitinių kalendorinių metų pabaigos Viešųjų pirkimų tarnybai jos nustatyta tvarka pateikia visų per kalendorinius metus atliktų šiame straipsnyje nurodytų pirkimų ataskaitą.
4. Šiame straipsnyje nustatyti reikalavimai taikomi visu vidaus sandorio galiojimo laikotarpiu.
5. Šio straipsnio nuostatos taikomos ir tuo atveju, kai kontroliuojamasis perkantysis subjektas, kuris yra perkančioji organizacija, sudaro sutartį su jį kontroliuojančiu perkančiuoju subjektu, kuris yra perkančioji organizacija, ar kitu to perkančiojo subjekto kontroliuojamu perkančiuoju subjektu, kuris yra perkančioji organizacija. Perkančiajame subjekte, su kuriuo sudaroma sutartis, neturi būti tiesioginio privataus kapitalo dalyvavimo.
6. Šio straipsnio 2 dalyje nurodytas vidaus administravimas turi būti suprantamas kaip veikla, kuria užtikrinamas perkančiojo subjekto, kuris yra perkančioji organizacija, savarankiškas funkcionavimas (struktūros tvarkymas, teisinės paslaugos, dokumentų, personalo, turimų materialinių ir finansinių išteklių valdymas).

Cited law (Lietuvos Respublikos vietos savivaldos įstatymas), 55 straipsnis today:
55 straipsnis. Viešųjų paslaugų teikimo administravimas
1. Savivaldybė administruoja ir užtikrina viešųjų paslaugų teikimą gyventojams, nustatydama šių paslaugų teikimo būdą, taisykles ir režimą, steigdama biudžetines ir viešąsias įstaigas, savivaldybės įmones, akcines bendroves, įstatymų ir kitų teisės aktų nustatyta tvarka parinkdama viešųjų paslaugų teikėjus ir įgyvendindama viešųjų paslaugų teikimo priežiūrą ir kontrolę.
2. Savivaldybė gali steigti naujus viešųjų paslaugų teikėjus ir (ar) Lietuvos Respublikos viešųjų pirkimų įstatymo arba Lietuvos Respublikos pirkimų, atliekamų vandentvarkos, energetikos, transporto ar pašto paslaugų srities perkančiųjų subjektų, įstatymo, arba Lietuvos Respublikos koncesijų įstatymo nustatyta tvarka pavesti viešųjų paslaugų teikimą jau įsteigtam viešųjų paslaugų teikėjui, kai:
1) teikiamos vandens tiekimo, nuotekų valymo, šilumos tiekimo, atliekų tvarkymo, keleivių vežimo, teritorijų ir gatvių priežiūros ir tvarkymo, maitinimo švietimo, socialinės globos arba sveikatos priežiūros įstaigose paslaugos arba
2) teikiant viešąsias paslaugas turi būti valdomas ir naudojamas savivaldybių ar savivaldybių juridinių asmenų nekilnojamasis turtas ir kitas ūkio subjektas tokios paslaugos negalėtų teikti savo patalpose, arba
3) pagal šio įstatymo 56 straipsnį steigiant naują juridinį asmenį ar pavedant vykdyti šios viešosios paslaugos teikimą, kai šios paslaugos teikimas yra ūkinė veikla, jau veikiančiai savivaldybės valdomai įmonei buvo gautas Lietuvos Respublikos konkurencijos tarybos sutikimas, arba
4) savivaldybių nekilnojamasis turtas: koncertų salės, muziejai, parodų rūmai, bibliotekos, kultūros namai, teatrai, sporto salės, maniežai, stadionai, baseinai, naudojamas viešosioms paslaugoms teikti švietimo, kultūros, sporto srityse ir su jomis susijusiai ūkinei veiklai vykdyti, jeigu toks objektas yra vienintelis savivaldybės teritorijoje ar seniūnijoje.
3. Kai viešosios paslaugos teikimas yra ūkinė veikla, kaip ji apibrėžiama Lietuvos Respublikos konkurencijos įstatyme, turi būti įgyvendinti šio įstatymo 56 straipsnyje nustatyti reikalavimai. Šio straipsnio 2 dalies 1, 2 ir 4 punktuose nurodytais atvejais šio įstatymo 56 straipsnyje nustatyti reikalavimai ir Konkurencijos įstatymo 4 straipsnyje nustatyti reikalavimai ir draudimai nėra taikomi.
TAR pastaba. Pripažinti, kad Lietuvos Respublikos vietos savivaldos įstatymo 55 straipsnio 3 dalies (2023 m. birželio 29 d. redakcija, TAR, 2023-07-05, Nr. 14000) nuostata „[Š]io straipsnio 2 dalies 1, 2 ir 4 punktuose nurodytais atvejais šio įstatymo 56 straipsnyje nustatyti reikalavimai ir Konkurencijos įstatymo 4 straipsnyje nustatyti reikalavimai ir draudimai nėra taikomi“ prieštarauja Lietuvos Respublikos Konstitucijos 46 straipsnio 1, 3, 4 dalims, 120 straipsnio 2 daliai, konstituciniam teisinės valstybės principui.
Nr. KT80-N11/2024, 2024-10-10, paskelbta TAR 2024-10-10, i. k. 2024-17806
4. Jeigu seniūnija, vadovaudamasi šio įstatymo 54 straipsnio 2 dalyje numatytu savivaldybės tarybos sprendimu, pati teikia viešąsias paslaugas, šioms paslaugoms administruoti paskiriamas savivaldybės administracijos struktūrinis padalinys.

OLDER EDITION (2023-01-01) of the cited article:
55 straipsnis. Savivaldybių veiklos priežiūra
1. Kaip savivaldybės laikosi įstatymų, kaip vykdo Vyriausybės sprendimus, Savivaldybių administracinės priežiūros įstatymo nustatyta tvarka prižiūri Vyriausybės skiriami valstybės pareigūnai – Vyriausybės atstovai.
2. Gyventojų skundus dėl savivaldybės pareigūnų piktnaudžiavimo ar biurokratizmo tiria Seimo kontrolieriai; jų įgaliojimai nustatyti Seimo kontrolierių įstatyme.
3. Savivaldybės institucijų ir valstybės tarnautojų aktai ar veiksmai, pažeidžiantys gyventojų, institucijų, įstaigų, įmonių ir organizacijų teises, gali būti skundžiami Administracinių bylų teisenos įstatymo nustatyta tvarka.
4. Savivaldybių funkcijos ir teisių apribojimai, kai skelbiama karo ir (ar) nepaprastoji padėtis, nustatoma specialiuose įstatymuose.
TRYLIKTASIS SKIRSNIS
SAVIVALDYBIŲ ATRIBUTIKA IR RAŠTVEDYBA

Cited law (where the old text stands now), 70 straipsnis today:
70 straipsnis. Savivaldybių veiklos priežiūra
1. Ar savivaldybės laikosi Konstitucijos ir įstatymų, ar vykdo Vyriausybės sprendimus, Lietuvos Respublikos savivaldybių administracinės priežiūros įstatymo nustatyta tvarka prižiūri Vyriausybės skiriami valstybės pareigūnai – Vyriausybės atstovai.
2. Gyventojų skundus dėl savivaldybės pareigūnų piktnaudžiavimo ar biurokratizmo tiria Seimo kontrolieriai; jų įgaliojimai nustatyti Lietuvos Respublikos Seimo kontrolierių įstatyme.
3. Savivaldybės institucijų ir valstybės tarnautojų aktai ar veiksmai, pažeidžiantys gyventojų, institucijų, įstaigų, įmonių ir organizacijų teises, gali būti skundžiami Administracinių bylų teisenos įstatymo nustatyta tvarka.
4. Savivaldybių funkcijos ir teisių apribojimai, kai įvedama karo ir (ar) nepaprastoji padėtis, nustatomi įstatymuose.

OLDER EDITION (2023-01-01) of the citing provision (19 str. 2 d. 2 p.):
2. Vidaus sandoris gali būti sudaromas tik išimtiniu atveju, kai tenkinamos šio straipsnio 1 dalyje išdėstytos sąlygos ir kai:
1) perkant pagal šį įstatymą būtų neįmanoma užtikrinti paslaugos teikimo nepertraukiamumo, geros kokybės ir prieinamumo arba
2) įsigyjamos viešosios paslaugos, administruojamos vadovaujantis Lietuvos Respublikos vietos savivaldos įstatymo 9 straipsnio 2 dalimi arba
2 dalies 2 punkto redakcija, įsigaliojanti 2023-04-01:
2) įsigyjamos viešosios paslaugos, administruojamos vadovaujantis Lietuvos Respublikos vietos savivaldos įstatymo 55 straipsnio 2 dalimi arba
3) vidaus administravimui reikalingas paslaugas įsigyja perkantysis subjektas (kuris yra perkančioji organizacija), kuris yra valstybės įmonė, akcinė bendrovė ir uždaroji akcinė bendrovė, kuriose valstybei nuosavybės teise priklausančios akcijos suteikia daugiau kaip 1/2 balsų visuotiniame akcininkų susirinkime.

### 37bbdc834904
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „55 straipsnio 2 dalimi“ veda į  vietos savivaldos įstatymas 55 str. 2 d., bet tekstas, kuris ten buvo 2023-01-01 redakcijoje, dabar yra 70 str. 2 d.
Reference: „55 straipsnio 2 dalimi“ at 19 str. 2 d. 2 p.

---

## Lietuvos Respublikos miškų įstatymas
Citing article, whole:
4^1 straipsnis. Pirmumo teisė įsigyti privačią miškų ūkio paskirties žemę
1. Pirmumo teisę įsigyti privačią miškų ūkio paskirties žemę už tokią pat kainą ir kitomis tokiomis pat sąlygomis, išskyrus atvejus, kai ši žemė parduodama iš viešųjų varžytynių, pagal šią eilės tvarką turi:
1) žemės sklypo bendraturčiai – Lietuvos Respublikos civilinio kodekso (toliau – Civilinis kodeksas) 4.79 straipsnyje nustatyta tvarka;
2) asmuo, nuosavybės teise turintis miškų ūkio paskirties žemės sklypą, kuris ribojasi su parduodamu miškų ūkio paskirties žemės sklypu.
>>> 2. Pirmumo teisę (išskyrus atvejus, kai pirmumo teise pasinaudoja žemės sklypo bendraturčiai Civilinio kodekso 4.79 straipsnyje nustatyta tvarka) įsigyti privačią miškų ūkio paskirties žemę, kuri yra valstybinių parkų konservacinio, ekologinės apsaugos ir rekreacinio prioriteto zonose, valstybiniuose draustiniuose ir kitose saugomose teritorijose, kurioms suteiktas Natura 2000 statusas, arba kuri ribojasi su valstybinės reikšmės mišku, už tokią pat kainą ir kitomis tokiomis pat sąlygomis turi valstybė. Kaina, kurią valstybė gali mokėti už perkamus privačios žemės sklypus, negali viršyti šių žemės sklypų vidutinės rinkos vertės, apskaičiuotos atliekant vertinimą masiniu būdu Vyriausybės įgaliotos institucijos nustatyta tvarka, arba rinkos vertės, apskaičiuotos taikant Lietuvos Respublikos turto ir verslo vertinimo pagrindų įstatyme nustatytą individualų turto vertinimą, jeigu pastaroji vertė yra didesnė.
3. Miškų ūkio paskirties žemės sklypo savininkas apie sprendimą parduoti miškų ūkio paskirties žemės sklypą praneša pasirinktam notarui arba Nacionalinės žemės tarnybos teritoriniam padaliniui pagal parduodamo miškų ūkio paskirties žemės sklypo buvimo vietą. Pranešime apie sprendimą parduoti miškų ūkio paskirties žemės sklypą žemės savininkas privalo nurodyti pardavimo sąlygas. Miškų ūkio paskirties žemės sklypo savininkui draudžiama nustatyti žemės sklypo pardavimo sąlygą, numatančią, kad šio straipsnio 1 ar 2 dalyje nurodytas pirmumo teisę turintis asmuo gali pirmumo teise įsigyti parduodamą miškų ūkio paskirties žemės sklypą tik su kitais parduodamais miškų ūkio paskirties žemės sklypais, išskyrus atvejus, kai parduodami miškų ūkio paskirties žemės sklypai ribojasi. Jeigu miškų ūkio paskirties žemės sklypo savininko pranešimas apie sprendimą parduoti miškų ūkio paskirties žemės sklypą pateikiamas notarui, šis ne vėliau kaip per 2 darbo dienas nuo jo gavimo dienos pranešimą perduoda Nacionalinės žemės tarnybos teritoriniam padaliniui pagal parduodamo žemės sklypo buvimo vietą. Kai parduodama bendrosios nuosavybės teise valdoma žemės sklypo dalis, pranešimas apie sprendimą parduoti miškų ūkio paskirties žemės sklypo dalį Nacionalinės žemės tarnybos teritoriniam padaliniui teikiamas, kai Civilinio kodekso 4.79 straipsnyje nustatyta tvarka pirmumo teise pirkti žemės sklypą nepasinaudoja to žemės sklypo bendraturtis.
4. Kai pirmumo teisę įsigyti parduodamą miškų ūkio paskirties žemės sklypą turi valstybė, sprendimą pirkti šį žemės sklypą ar atsisakyti jį pirkti valstybės vardu turi priimti Nacionalinės žemės tarnybos vadovas per 30 dienų nuo šio straipsnio 3 dalyje nurodyto pranešimo gavimo dienos. Kitu atveju Nacionalinės žemės tarnybos teritorinis padalinys apie parduodamą miškų ūkio paskirties žemės sklypą, pardavimo sąlygas ir sąlygas, kuriomis asmenys gali pasinaudoti pirmumo teise įsigyti parduodamą žemę, ne vėliau kaip per 5 darbo dienas nuo šio straipsnio 3 dalyje nurodyto žemės sklypo savininko pranešimo gavimo dienos raštu praneša asmenims, kurių nuosavybės teise turimi žemės sklypai ribojasi su parduodamu miškų ūkio paskirties žemės sklypu. Šie asmenys sutikimą pirkti miškų ūkio paskirties žemės sklypą ar atsisakymą jį pirkti turi pateikti Nacionalinės žemės tarnybos teritoriniam padaliniui ne vėliau kaip per 15 darbo dienų nuo pranešimo gavimo dienos.
5. Nacionalinės žemės tarnybos teritorinis padalinys, gavęs šio straipsnio 4 dalyje nurodytą rašytinį sutikimą pirkti žemės sklypą, ne vėliau kaip per 5 darbo dienas nuo termino, per kurį asmenys, pageidaujantys pasinaudoti pirmumo teise pirkti miškų ūkio paskirties žemės sklypą, galėjo pateikti sutikimą jį pirkti, pabaigos dienos išduoda pažymą, kad šis žemės sklypas parduodamas šio straipsnio nustatyta tvarka pirmumo teise turinčiam jį pirkti asmeniui. Kai pirkti parduodamą miškų ūkio paskirties žemės sklypą pirmumo teise pageidauja keli vienodą pirmumo teisę turintys asmenys, šioje pažymoje išvardijami visi vienodą pirmumo teisę turintys asmenys ir žemės savininkas nusprendžia, kuriam asmeniui arba asmenims, kai parduodama keliems asmenims bendrosios nuosavybės teise, pasiūlytomis sąlygomis parduoti miškų ūkio paskirties žemės sklypą.
6. Kai turintys pirmumo teisę asmenys atsisako pirkti miškų ūkio paskirties žemės sklypą arba per nustatytą terminą nepateikia sutikimo pirkti miškų ūkio paskirties žemės sklypą, Nacionalinės žemės tarnybos teritorinis padalinys ne vėliau kaip per 5 darbo dienas nuo termino, per kurį asmenys, pageidaujantys pasinaudoti pirmumo teise pirkti miškų ūkio paskirties žemės sklypą, galėjo pateikti sutikimą jį pirkti, pabaigos dienos išduoda pažymą, kad siūlomo parduoti miškų ūkio paskirties žemės sklypo nepageidavo pirkti asmenys, turintys pirmumo teisę jį pirkti pagal šio straipsnio nuostatas, ir žemės savininkas šį žemės sklypą gali perleisti kitiems asmenims. Kai miškų ūkio paskirties žemės sklypas parduodamas kitiems asmenims už mažesnę kainą ir (ar) kitomis sąlygomis, negu buvo nurodyta pirminiame žemės savininko pranešime, šio straipsnio 3 dalyje nustatyta tvarka turi būti teikiamas pakartotinis pranešimas.
7. Jeigu žemės sklypas parduotas pažeidžiant pirmumo teisę jį pirkti, šio straipsnio 1 ir 2 dalyse nurodytas suinteresuotas asmuo per 3 mėnesius nuo sužinojimo apie miškų ūkio paskirties žemės sklypo pardavimą dienos arba nuo momento, kai galėjo apie tai sužinoti, turi teisę per teismą reikalauti, kad jam būtų perkeltos pirkėjo teisės ir pareigos.

### b391ec7510d2
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2026-05-01: Lietuvos Respublikos turto ir verslo vertinimo pagrindų įstatymas
Register: the cited law is not in force since 2026-05-01.

---

## Lietuvos Respublikos branduolinės (atominės) elektrinės įstatymas
Citing article, whole:
10 straipsnis. Koncesijos suteikimas
1. Koncesija projektui suteikiama projekto įgyvendinimo bendrovei (kaip koncesininkei) Koncesijų įstatyme ir šiame įstatyme nustatyta tvarka.
2. Koncesijos sutartis sudaroma raštu tarp suteikiančiosios institucijos, veikiančios Lietuvos Respublikos vardu, projekto įgyvendinimo bendrovės (koncesininkės) ir strateginio investuotojo (kuris nėra koncesininkas) Koncesijų įstatyme nustatyta tvarka, atsižvelgiant į šio įstatymo išimtis. Koncesijos sutartyje nustatomos suteikiančiosios institucijos, koncesininko ir strateginio investuotojo teisės ir pareigos, susijusios su koncesija ir projektu.
3. Koncesijos suteikimas suteikia teisę projekto įgyvendinimo bendrovei su strateginiu investuotoju ir (arba) su juo susijusiu (susijusiais) asmeniu (asmenimis) sudaryti su projektu susijusias sutartis dėl projektavimo, tiekimo ir statybos paslaugų, eksploatavimo ir priežiūros pagalbinių paslaugų, branduolinio kuro tiekimo paslaugų ir susijusių paslaugų. Nurodytos su projektu susijusios sutartys gali būti sudarytos kartu su koncesijos sutartimi arba bet kada vėliau.
4. Koncesijos suteikimui ir koncesijos sutarčiai:
1) nėra taikomos Koncesijų įstatymo 3 straipsnio 3–6 dalys tiek, kiek tai susiję su draudimu perduoti valstybei ir (arba) valstybės kontroliuojamam asmeniui priklausantį projekto įgyvendinimui reikalingą turtą koncesininko nuosavybėn arba draudimu įnešti šį turtą į projekto įgyvendinimo bendrovės kapitalą;
2) nėra taikomos Koncesijų įstatymo 3 straipsnio 7, 8 ir 9 dalys, kuriose nustatyti valstybei ir (arba) valstybės kontroliuojamam asmeniui priklausančio turto, kurį perėmė koncesininkas, draudimo, valdymo ir (arba) naudojimo ir grąžinimo reikalavimai;
3) nėra taikomas Koncesijų įstatymo 16 straipsnis, kuriuo įpareigojama sudaryti koncesijos sutartį tik su konkurso dalyviu; koncesijos sutartis sudaroma tarp šio straipsnio 2 dalyje nurodytų asmenų;
4) nėra taikomas Koncesijų įstatymo 17 straipsnio 4 punkte nustatytas 6 mėnesių terminas priimti sprendimą dėl koncesijos suteikimo;
5) nėra taikomas Koncesijų įstatymo 21^1 straipsnio reikalavimas koncesijų sutartį sudaryti išimtinai tik tarp suteikiančiosios institucijos ir koncesininko;
>>> 6) nėra taikomas Koncesijų įstatymo [[22 straipsnio 1 dalies 3 punktas]], kuriame nustatytas maksimalus koncesijos sutarties terminas, o koncesijos terminas nustatomas projekto koncesijos sutartyje;
>>> 7) nėra taikomi Koncesijų įstatymo [[22 straipsnio 1 dalies 13 ir 17 punktai]], kuriuose nustatyti koncesijos sutarties turinio reikalavimai, tiek, kiek tai susiję su reikalavimu koncesininkui pateikti savo prievolių įvykdymo užtikrinimą ir suteikiančiosios institucijos teise tikrinti projekto įgyvendinimo bendrovei nuosavybės teise priklausantį turtą.

Cited law (Lietuvos Respublikos koncesijų įstatymas), 22 straipsnis today:
22 straipsnis. Interesų konfliktas suteikiančiojoje institucijoje
1. Suteikiančiosios institucijos koncesijose kylantiems interesų konfliktams priskiriami atvejai, kai suteikiančiosios institucijos ar įgaliotosios institucijos darbuotojai, iniciatoriai, Komisijos nariai ar ekspertai, dalyvaujantys koncesijos suteikimo procese ar galintys daryti įtaką jos rezultatams, turi tiesioginį ar netiesioginį finansinį, ekonominį ar kitokio pobūdžio asmeninį suinteresuotumą, galintį neigiamai paveikti koncesijos suteikimo proceso metu rengiamų, svarstomų ir (ar) priimamų sprendimų nešališkumą ir nepriklausomumą.
2. Suteikiančioji institucija, siekdama užkirsti kelią koncesijose kylantiems interesų konfliktams, turi:
1) reikalauti, kad kiekvienas šio straipsnio 1 dalyje nurodytas asmuo koncesijos suteikimo procese dalyvautų ar su koncesija susijusius sprendimus priimtų tik prieš tai pasirašęs konfidencialumo pasižadėjimą, Viešųjų ir privačių interesų derinimo įstatymo nustatyta tvarka deklaravęs privačius interesus, o asmenys, kuriems neprivaloma deklaruoti privačius interesus, – pasirašę Viešųjų pirkimų tarnybos kartu su Vyriausiąja tarnybinės etikos komisija nustatytos formos nešališkumo deklaraciją. Suteikiančiosios institucijos ar įgaliotosios institucijos darbuotojai, iniciatoriai, Komisijos nariai ar ekspertai, dalyvaujantys koncesijos suteikimo procese ar galintys daryti įtaką jos rezultatams, patekę į interesų konflikto situaciją, privalo nusišalinti nuo su atitinkama koncesija susijusių sprendimų rengimo, svarstymo ir priėmimo;
2) pateikti šio įstatymo 67 straipsnio 1 dalies 1 punkte nurodytoje ataskaitoje Viešųjų ir privačių interesų derinimo įstatymo 4 straipsnio 3 dalies 8 punkte nurodytų asmenų vardus, pavardes.
3. Gavusi pagrįstos informacijos apie tai, kad šio straipsnio 1 dalyje nurodytas asmuo gali būti patekęs į interesų konflikto situaciją ir nenusišalino nuo su atitinkama koncesija susijusių sprendimų rengimo, svarstymo ir (ar) priėmimo, suteikiančioji institucija ar jos įgaliota institucija sustabdo nurodyto asmens dalyvavimą rengiant, svarstant ir (ar) priimant su atitinkama koncesija susijusius sprendimus ir atlieka to asmens su koncesija susijusios veiklos patikrinimą. Suteikiančioji institucija ar jos įgaliota institucija, nustačiusi, kad šio straipsnio 1 dalyje nurodytas asmuo pateko į interesų konflikto situaciją, pašalina jį iš su atitinkama koncesija susijusių sprendimų rengimo, svarstymo ir (ar) priėmimo ir įvertina, ar dėl nustatyto interesų konflikto neatsirado šio įstatymo 26 straipsnio 4 dalies 2 punkte nurodytas dalyvio pašalinimo pagrindas.

### 52ce4be14929
Tool says: the cited place does not exist in the other law.
Details: „22 straipsnio 1 dalies 3 punktas“ → Lietuvos Respublikos koncesijų įstatymas 22 str. 1 d. 3 p.
Reference: „22 straipsnio 1 dalies 3 punktas“ at 10 str. 4 d. 6 p.

### e8bc4d9a8c6c
Tool says: the cited place does not exist in the other law.
Details: „22 straipsnio 1 dalies 13 ir 17 punktai“ → Lietuvos Respublikos koncesijų įstatymas 22 str. 1 d. 13 p.
Reference: „22 straipsnio 1 dalies 13 ir 17 punktai“ at 10 str. 4 d. 7 p.

### 4df28d939195
Tool says: the cited place does not exist in the other law.
Details: „22 straipsnio 1 dalies 13 ir 17 punktai“ → Lietuvos Respublikos koncesijų įstatymas 22 str. 1 d. 17 p.
Reference: „22 straipsnio 1 dalies 13 ir 17 punktai“ at 10 str. 4 d. 7 p.

---

## Lietuvos Respublikos įstatymas dėl užsieniečių teisinės padėties
Citing article, long: the part in question whole, the rest shortened:
140^8 straipsnis. Užsieniečių atvykimas į Lietuvos Respubliką ir laikinas jų apgyvendinimas
1. Užsieniečių buvimas tranzito zonose nelaikomas atvykimu į Lietuvos Respublikos teritoriją. Užsieniečių, pateikusių prašymą suteikti prieglobstį pasienio kontrolės punk […]
2. Jeigu užsienietis, būdamas pasienio kontrolės punkte, tranzito zonoje arba Lietuvos Respublikos teritorijoje, kai jis į ją pateko neteisėtai kirtęs Lietuvos Respubliko […]
3. Migracijos departamentas, nustatęs, kad yra šio Įstatymo 76 straipsnio 4 dalyje arba 77 straipsnio 1 dalyje nurodytų aplinkybių ir nėra individualių aplinkybių, susiju […]
4. Valstybės sienos apsaugos tarnybai nustačius, kad yra šio Įstatymo 113 straipsnio 5 dalyje nurodytos aplinkybės, Valstybės sienos apsaugos tarnybos sprendimu užsieniet […]
5. Skundas dėl šio straipsnio 3 ir 4 dalyse nurodytų sprendimų apgyvendinti užsienietį šio straipsnio 3 dalyje nurodytose laikino apgyvendinimo vietose, nesuteikiant jam  […]
6. Jeigu šio straipsnio 3 ir 4 dalyse nurodytiems prieglobsčio prašytojams ir užsieniečiams laikino apgyvendinimo vietose neteikiamos medicinos, socialinės, švietimo, mai […]
7. Šio straipsnio 3 ir 4 dalyse nurodytų prieglobsčio prašytojų ir užsieniečių laikino apgyvendinimo šio straipsnio 3 dalyje nurodytose laikino apgyvendinimo vietose sąly […]
8. Jeigu per įvestos karo padėties, nepaprastosios padėties, taip pat paskelbtos ekstremaliosios situacijos dėl masinio užsieniečių antplūdžio laikotarpį ir 28 dienas jam […]
9. Kai pagal šio straipsnio 2 ar 8 dalį priimamas sprendimas įleisti prieglobsčio prašytoją į Lietuvos Respubliką ir yra šio Įstatymo 113 straipsnio 4 dalyje nurodytas be […]
>>> 10. Šio Įstatymo [[5 straipsnio 2, 3, 3^1, 3^2, 4, 6, 7, 8 ir 9 dalių]] nuostatos dėl užsieniečių atvykimo į Lietuvos Respubliką ir laikino jų apgyvendinimo netaikomos.

Cited law (Lietuvos Respublikos įstatymas dėl užsieniečių teisinės padėties), 5 straipsnis today:
5 straipsnis. Užsieniečių atvykimas į Lietuvos Respubliką ir laikinas jų apgyvendinimas
1. Užsieniečiams, atvykstantiems į Lietuvos Respubliką ir išvykstantiems iš jos, taikomos Reglamento (ES) 2016/399 (toliau – Šengeno sienų kodeksas) nuostatos.
2. Užsieniečių buvimas Lietuvos Respublikos tarptautinių oro uostų tranzito zonose (toliau – tranzito zonos) nelaikomas atvykimu į Lietuvos Respublikos teritoriją. Užsien […]
3. Jeigu užsienietis, būdamas pasienio kontrolės punkte, tranzito zonoje ar netrukus po neteisėto Lietuvos Respublikos valstybės sienos kirtimo pateikia prašymą suteikti  […]
3^1. Jeigu Migracijos departamentas nustato, kad yra šio Įstatymo 76 straipsnio 4 dalyje arba 77 straipsnio 1 dalyje nurodytų aplinkybių ir nėra su prieglobsčio prašytojo […]
3^2. Skundas dėl šio straipsnio 3^1 dalyje nurodyto Migracijos departamento sprendimo laikinai apgyvendinti prieglobsčio prašytoją šio straipsnio 6 dalyje nurodytose laik […]
4. Užsieniečiai, išskyrus prašymą suteikti prieglobstį pasienio kontrolės punktuose, tranzito zonose ar netrukus po neteisėto Lietuvos Respublikos valstybės sienos kirtim […]
4^1. Šio straipsnio 4 dalyje nurodytam užsieniečiui teisė likti Lietuvos Respublikos teritorijoje nesuteikiama, jeigu užsienietis pateikia paskesnį prašymą suteikti prieg […]
5. Šio straipsnio 4 dalies nuostatos netaikomos tuo atveju, kai užsieniečio, išskyrus prieglobsčio prašytoją, buvimas Lietuvos Respublikoje kelia grėsmę valstybės saugumu […]
6. Prieglobsčio prašytojai, pateikę prašymus suteikti prieglobstį pasienio kontrolės punktuose, tranzito zonose ar netrukus po neteisėto Lietuvos Respublikos valstybės si […]
7. Neteko galios nuo 2025-01-01
8. Jeigu per 28 dienas nuo prieglobsčio prašytojo, laikinai apgyvendinto šio straipsnio 6 dalyje nurodytose laikino apgyvendinimo vietose, prašymo suteikti prieglobstį pa […]
9. Kai pagal šio straipsnio 3 ar 8 dalį priimamas sprendimas įleisti prieglobsčio prašytoją į Lietuvos Respubliką ir yra šio Įstatymo 113 straipsnio 4 dalyje nurodytas be […]
10. Užsienietis, kuriam buvo išduotas leidimas laikinai gyventi šio Įstatymo 40 straipsnio 1 dalies 4^1 punkte nustatytu pagrindu, ir jo šeimos nariai, kuriems buvo išduo […]
11. Užsienietis, kuriam buvo išduotas leidimas laikinai gyventi šio Įstatymo 40 straipsnio 1 dalies 4^2 punkte nustatytu pagrindu, išskyrus leidimą laikinai gyventi, išdu […]
12. Užsienietis, kuriam buvo išduotas leidimas laikinai gyventi šio Įstatymo 40 straipsnio 1 dalies 6 ar 13 punkte nustatytu pagrindu, ir jo šeimos nariai, kuriems buvo i […]

### 209d2e9b492d
Tool says: the cited place of the same law has been repealed.
Details: „5 straipsnio 2, 3, 3^1, 3^2, 4, 6, 7, 8 ir 9 dalių“ → Lietuvos Respublikos įstatymas dėl užsieniečių teisinės padėties 5 str. 7 d.
Reference: „5 straipsnio 2, 3, 3^1, 3^2, 4, 6, 7, 8 ir 9 dalių“ at 140^8 str. 10 d.

---

## Lietuvos Respublikos valstybės ir savivaldybių turto privatizavimo įstatymas
Citing article, whole:
4 straipsnis. Privatizavimo komisijos paskirtis, jos įsteigimas ir kompetencija
1. Privatizavimo komisija yra laikina valstybės valdymo institucija, veikianti pagal šį įstatymą bei Lietuvos Respublikos Vyriausybės patvirtintus nuostatus, suformuota tik šio įstatymo uždaviniams įgyvendinti. Įgyvendinus šiuos uždavinius, privatizavimo komisijos veikla Lietuvos Respublikos Vyriausybės nutarimu gali būti nutraukta ar ši komisija pertvarkyta. Lietuvos Respublikos Vyriausybė gali priimti nutarimus, reglamentuojančius atskiras privatizavimo komisijos veiklos sritis tik šio ar kitų įstatymų numatytais atvejais. Privatizavimo komisija yra atskaitinga Lietuvos Respublikos Vyriausybei.
2. Privatizavimo komisiją sudaro 13 narių – 11 narių teikia Ministras Pirmininkas ir 2 narius teikia Lietuvos savivaldybių asociacija. Į narių sąrašą įeina Finansų, Teisingumo ministerijų ir ministerijų, kurios vykdo įmonės steigėjo funkcijas, atstovai, Privatizavimo agentūros direktorius ar kiti įgalioti valstybės valdžios ir valdymo institucijų valdininkai. Privatizavimo komisijos pirmininką bei jos narius skiria ir atleidžia Lietuvos Respublikos Seimas Ministro Pirmininko teikimu.
3. Privatizavimo komisija turi teisę:
1) tvirtinti arba netvirtinti Privatizavimo agentūros parengtų privatizavimo programų ir kontroliuoti jų vykdymą;
2) tvirtinti arba netvirtinti privatizavimo sandorių;
>>> 3) atlikti Centrinės privatizavimo komisijos funkcijas, nustatytas VTPPĮ.
Privatizavimo komisija neigiamą sprendimą šio straipsnio nurodytais atvejais gali priimti tik tada, jei atitinkamų sprendimų projektai yra parengti pažeidžiant šį ir kitus Lietuvos Respublikos įstatymus bei Vyriausybės nutarimus arba sprendimų projektai parengti turint žinomai priešingą visuomenės interesams tikslą.
4. Privatizavimo komisijos sprendimai priimami paprasta visų komisijos narių balsų dauguma. Komisijos narys neturi teisės balsuoti dėl svarstomo klausimo, jei jis ar jo šeimos nariai yra suinteresuoti sprendimo rezultatais.

### 89512dddffc4
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Centrinė privatizavimo komisija“, kuri paskutinį teisės aktą registre priėmė 2013-12-20
Register: „Centrinė privatizavimo komisija“ adopted 76 acts, the first 1991-06-21, the last 2013-12-20.

---

## Lietuvos Respublikos finansinio tvarumo įstatymas
Citing article, long: the part in question whole, the rest shortened:
46 straipsnis. Pertvarkymo institucijos teisės ir pareigos
1. Pertvarkymo institucija turi teisę:
1) reikalauti, kad bet kuris asmuo pateiktų informaciją, reikalingą, kad pertvarkymo institucija galėtų spręsti dėl pertvarkymo veiksmo ir jam pasirengti, įskaitant informaciją, būtiną pertvarkymo planams papildyti ir atnaujinti. Ši teisė apima ir teisę reikalauti informacijos atliekant patikrinimus vietoje;
2) perimti pertvarkomo subjekto kontrolę ir naudotis visomis teisėmis ir įgaliojimais, suteiktais pertvarkomo subjekto akcininkams, kitiems savininkams ir valdymo organui;
3) perduoti pertvarkomo subjekto išleistas nuosavybės priemones;
4) kitam subjektui jo sutikimu perduoti pertvarkomo subjekto teises, turtą ar įsipareigojimus;
5) sumažinti, įskaitant sumažinimą iki nulio, pertvarkomo subjekto įsipareigojimų, kuriems gali būti taikoma gelbėjimo privačiomis lėšomis priemonė, pagrindinę sumą arba negrąžintą mokėtiną sumą;
6) pertvarkomo subjekto įsipareigojimus, kuriems gali būti taikoma gelbėjimo privačiomis lėšomis priemonė, konvertuoti į to subjekto, jo patronuojančiosios įmonės arba laikinosios įstaigos, kuriai perduodamas įstaigos ar šio įstatymo 1 straipsnio 2 dalies 4 ar 5 punkte nurodyto subjekto turtas, teisės ar įsipareigojimai, nuosavybės priemones;
7) panaikinti pertvarkomo subjekto išleistas skolos priemones – obligacijas ar kitų formų perduodamą skolą, finansines priemones, kuriomis sukuriama ar pripažįstama skola arba kuriomis suteikiamos teisės įsigyti skolos priemonių (toliau bet kuri (kurios) iš jų atskirai ar visos kartu – skolos priemonės), išskyrus šio įstatymo 77 straipsnio 1 dalyje nurodytus atvejus;
8) sumažinti, įskaitant sumažinimą iki nulio, pertvarkomo subjekto nuosavybės priemonių nominaliąją vertę ir panaikinti tokias nuosavybės priemones;
9) reikalauti, kad pertvarkomas subjektas arba jo patronuojančioji įmonė išleistų naujų nuosavybės priemonių arba kitų kapitalo priemonių;
10) koreguoti ar keisti pertvarkomo subjekto išleistų skolos priemonių ir kitų įsipareigojimų, kuriems gali būti taikoma gelbėjimo privačiomis lėšomis priemonė, terminą arba koreguoti tokių priemonių ir kitų įsipareigojimų, kuriems gali būti taikoma gelbėjimo privačiomis lėšomis priemonė, mokėtinų palūkanų sumą arba datą, kurią pradedamos mokėti palūkanos, be kita ko, laikinai sustabdydama mokėjimą, išskyrus šio įstatymo 77 straipsnio 1 dalyje nurodytus atvejus;
11) užbaigti ir nutraukti finansines sutartis arba sutartis dėl išvestinių finansinių priemonių šio įstatymo 81 straipsnio taikymo tikslais;
12) nušalinti arba pakeisti pertvarkomo subjekto valdymo organus ir vyresniąją vadovybę;
>>> 13) prašyti, kad priežiūros institucija per trumpesnius negu Bankų įstatymo 25 straipsnyje ir Finansinių priemonių rinkų įstatymo [[10 straipsnyje]] nustatytus terminus įvertintų kvalifikuotąją akcijų paketo dalį įsigyjantįjį asmenį;
14) nustatyti, kad finansinių priemonių, teisių, turto ar įsipareigojimų perdavimas vykdomas netaikant jokių kitų suvaržymų dėl perduodamų finansinių priemonių, teisių, turto ar įsipareigojimų, negu nustatyti šiame įstatyme;
15) panaikinti teisę įsigyti papildomų nuosavybės priemonių;
16) prašyti, kad priežiūros institucija nutrauktų ar sustabdytų finansinės priemonės įtraukimą į prekybą reguliuojamoje rinkoje ar viešą siūlymą pagal Vertybinių popierių įstatymą;
17) nustatyti, kad gavėjas perimtų pertvarkomo subjekto teises ir pareigas, įskaitant atsirandančias dėl pertvarkomo subjekto dalyvavimo rinkų infrastruktūroje, kai taikomos verslo perleidimo ar laikinosios įstaigos priemonės;
18) įpareigoti pertvarkomą subjektą arba gavėją teikti vienas kitam informaciją ir pagalbą;
19) panaikinti arba pakeisti sutarties, kurios šalis yra pertvarkomas subjektas, sąlygas arba vietoj pertvarkomo subjekto kaip sutarties šalį nustatyti gavėją;
20) prašyti teismo sustabdyti visų teismo bylų, kurių šalis yra pertvarkomas subjektas ar kurių šalimi jis taptų, nagrinėjimą;
21) sudaryti sutartis su audito įmonėmis, turto vertintojais ar kitais tinkamą kvalifikaciją turinčiais asmenimis dėl šio įstatymo 1 straipsnio 2 dalyje nurodytų finansų sektoriaus subjektų patikrinimo, kad būtų nustatyta jų turto vertė, finansinė būklė ar patikrintos kitos jų veiklos sritys. Šių asmenų darbą ir kitas su tuo susijusias išlaidas apmoka atitinkamas finansų sektoriaus subjektas;
22) atlikti kitus teisės aktuose nustatytus veiksmus.
2. Atliekant pertvarkymo veiksmus, pertvarkymo institucijai netaikomi šie reikalavimai:
1) gauti kitų institucijų ar asmenų, įskaitant pertvarkomo subjekto akcininkus arba kreditorius, leidimą arba sutikimą, išskyrus šio straipsnio 5 dalyje nurodytą reikalav […]
2) pranešti kitiems asmenims, paskelbti pranešimą ar prospektą arba kitai institucijai pateikti dokumentą arba jį užregistruoti prieš atliekant pertvarkymo veiksmus, išsk […]
3) jokie kiti teisės aktuose ar sutartyse nustatyti apribojimai arba reikalavimai gauti sutikimą, susiję su konkrečių finansinių priemonių, teisių, turto ar įsipareigojim […]
3. Pertvarkymo institucija gali numatyti pertvarkomo subjekto veiklos tęstinumo užtikrinimo priemones, būtinas siekiant užtikrinti pertvarkymo veiksmų efektyvumą ir prire […]
1) pertvarkomo subjekto sudarytų sutarčių tęstinumas, kad gavėjas perimtų jo teises ir įsipareigojimus, susijusius su visomis perduotomis finansinėmis priemonėmis, teisėm […]
2) pertvarkomo subjekto procesinių teisių perleidimas gavėjui visuose teisiniuose procesuose, kiek tai susiję su perduotomis finansinėmis priemonėmis, teisėmis, turtu ar  […]
4. Teisės, nurodytos šio straipsnio 1 dalies 17 punkte ir 3 dalies 2 punkte, nedaro poveikio:
1) pertvarkomo subjekto darbuotojų teisei nutraukti darbo sutartį;
2) sutarties šalies teisei pasinaudoti sutartyje numatytomis teisėmis, įskaitant teisę nutraukti sutartį, kai tokia teisė atsiranda pagal sutarties sąlygas dėl pertvarkom […]
5. Prieš atlikdama veiksmus, kurie turėtų tiesioginį fiskalinį poveikį ar sukeltų sisteminius padarinius valstybei, pertvarkymo institucija privalo gauti Finansų minister […]
6. Bendrai pertvarkymo valdybai vadovaujantis Reglamentu (ES) Nr. 806/2014 priėmus sprendimą skirti baudą Lietuvos Respublikoje licencijuotam finansų sektoriaus subjektui […]
7. Lietuvos banko ir (arba) Bendros pertvarkymo valdybos pateiktus prašymus patikrinti Bendros pertvarkymo valdybos sprendimo skirti baudą autentiškumą nagrinėja Lietuvos […]

Cited law (Lietuvos Respublikos finansinių priemonių rinkų įstatymas), 10 straipsnis today:
10 straipsnis. Informavimo apie šaukiamą finansų maklerio įmonės neeilinį visuotinį akcininkų susirinkimą ypatumai
1. Finansų maklerio įmonės, kuriai taikomas šio įstatymo 14 straipsnio 2 dalyje nurodytas reikalavimas, visuotinis akcininkų susirinkimas ne mažesne kaip 2/3 visų susirinkime dalyvaujančių akcininkų akcijų suteikiamų balsų dauguma gali nuspręsti, kad, jeigu pagal šio įstatymo 104^ straipsnį yra paskiriamas laikinasis administratorius arba, priežiūros institucijos vertinimu, yra tenkinamos šio įstatymo 102 straipsnio 7 dalyje nurodytos sąlygos ir būtina padidinti įstatinį kapitalą, siekiant išvengti Finansinio tvarumo įstatymo 42 straipsnyje nustatytų pertvarkymo sąlygų, apie šaukiamą neeilinį visuotinį akcininkų susirinkimą dėl įstatinio kapitalo didinimo būtų pranešama per trumpesnį laikotarpį, negu nustatyta Akcinių bendrovių įstatymo 26 straipsnio 4, 5 ir 6 dalyse ar 26^1 straipsnio 3, 4 ir 5 dalyse, arba priimti sprendimą dėl įstatų keitimo, numatant tokio trumpesnio pranešimo laikotarpio galimybę. Pranešimas apie šaukiamą neeilinį visuotinį akcininkų susirinkimą bet kokiu atveju turi būti paskelbtas likus ne mažiau kaip 10 dienų iki susirinkimo.
2. Šio straipsnio 1 dalyje nurodytu atveju sutrumpintais terminais šaukiant visuotinį akcininkų susirinkimą netaikoma: Akcinių bendrovių įstatymo 21 straipsnio 1 dalies nuostatos dėl visuotinio akcininkų susirinkimo apskaitos dienos; Akcinių bendrovių įstatymo 25 straipsnio 3 dalyje nustatytas terminas pateikti siūlymą papildyti visuotinio akcininkų susirinkimo darbotvarkę ir 5 dalyje nustatyta pareiga ne vėliau kaip likus 10 dienų iki visuotinio akcininkų susirinkimo pranešti akcininkams apie visuotinio akcininkų susirinkimo darbotvarkės papildymus; Akcinių bendrovių įstatymo 26 straipsnio 7 dalyje nustatytas reikalavimas gauti visų akcininkų rašytinį sutikimą norint sušaukti visuotinį akcininkų susirinkimą nesilaikant Akcinių bendrovių įstatymo 26 straipsnio 4, 5 ir 6 dalyse nustatytų terminų.

OLDER EDITION (2015-12-03) of the cited article:
10 straipsnis. Finansų maklerio įmonės akcijų įsigijimas ir perleidimas
1. Fizinis ar juridinis asmuo arba kartu veikiantys asmenys, nusprendę tiesiogiai ar netiesiogiai įsigyti arba tiesiogiai ar netiesiogiai padidinti turimą finansų makleri […]
2. Nustatant, ar tenkinami finansų maklerio įmonės akcijų paketui pagal šį straipsnį taikomi kriterijai, neatsižvelgiama į balsavimo teises ar akcijas, kurias finansų mak […]
3. Įsigyjantis asmuo privalo pateikti priežiūros institucijai rašytinį pranešimą apie siūlomą įsigijimą, nurodydamas ketinamo įsigyti finansų maklerio įmonės akcijų paket […]
4. Asmuo, nusprendęs tiesiogiai ar netiesiogiai perleisti arba sumažinti jam priklausantį finansų maklerio įmonės akcijų paketą, jeigu dėl planuojamo įmonės akcijų neteki […]
5. Priežiūros institucija nustato kartu su pranešimu apie siūlomą įsigijimą pateikiamų dokumentų ir duomenų, būtinų įsigyjančio asmens ir siūlomo įsigijimo vertinimui atl […]
6. Priežiūros institucija, gavusi pranešimą apie siūlomą įsigijimą, taip pat vėliau gavusi šio straipsnio 8 dalyje nurodytus dokumentus ir duomenis, nedelsdama, ne vėliau […]
7. Priežiūros institucija ne vėliau kaip per 60 darbo dienų nuo rašytinio patvirtinimo, kad gauti pranešimas ir visi dokumentai bei duomenys, nurodyti šio straipsnio 5 da […]
8. Vertinimo laikotarpiu priežiūros institucija prireikus, ne vėliau kaip penkiasdešimtą vertinimo laikotarpio darbo dieną, gali prašyti papildomų vertinimui užbaigti rei […]
9. Šio straipsnio 8 dalyje nurodytą vertinimo laikotarpio trukmės skaičiavimo sustabdymą priežiūros institucija gali pratęsti ne ilgiau kaip 30 darbo dienų tokiu atveju,  […]
10. Nagrinėdama šio straipsnio 3 dalyje nurodytą pranešimą apie siūlomą įsigijimą ir dokumentus bei duomenis, būtinus įsigyjančio asmens ir siūlomo įsigijimo vertinimui a […]
1) įsigyjančio asmens nepriekaištingą reputaciją;
2) asmens, kuris po siūlomo įsigijimo bus finansų maklerio įmonės vadovas, nepriekaištingą reputaciją ir patirtį. Vertindama asmens, kuris po siūlomo įsigijimo bus finans […]
3) įsigyjančio asmens finansinį patikimumą, ypač pagal finansų maklerio įmonės, kurios akcijų paketą siūloma įsigyti ar padidinti, vykdomos ar numatomos vykdyti veiklos r […]
4) ar finansų maklerio įmonė galės nuolat laikytis riziką ribojančių reikalavimų, ar grupės, kurios dalimi finansų maklerio įmonė taps po siūlomo įsigijimo, struktūra sud […]
5) ar yra pagrindas įtarti, kad, siekiant įgyvendinti siūlomą įsigijimą, vykdoma ar įvykdyta arba buvo bandyta įvykdyti pinigų plovimo ar teroristų finansavimo veikla, ka […]
11. Priežiūros institucija neturi teisės nustatyti jokių išankstinių sąlygų dėl privalomo įsigyti finansų maklerio įmonės akcijų paketo dydžio ir nenagrinėja siūlomo įsig […]
12. Priežiūros institucija turi teisę prieštarauti siūlomam įsigijimui tik remdamasi šio straipsnio 10 dalyje nurodytais kriterijais arba tuo atveju, jeigu įsigyjantis as […]
13. Priežiūros institucija, prieš priimdama sprendimą dėl siūlomo įsigijimo, konsultuojasi su kitų valstybių narių priežiūros institucijomis, jeigu įsigyjantis asmuo yra  […]
14. Priežiūros institucija, konsultuodamasi pagal šio straipsnio 13 dalį, kitų priežiūros institucijų prašo pateikti visą įsigyjančio asmens tinkamumui ir siūlomo įsigiji […]
15. Jeigu priežiūros institucija per šio straipsnio 7 dalyje nurodytą vertinimo laikotarpį nepriima sprendimo prieštarauti siūlomam įsigijimui, laikoma, kad priežiūros in […]
16. Jeigu priežiūros institucija priima sprendimą neprieštarauti siūlomam įsigijimui, ji gali nustatyti ir prireikus pratęsti asmens ketinimo įsigyti arba padidinti finan […]
17. Jeigu baigusi vertinimą priežiūros institucija priima sprendimą prieštarauti siūlomam įsigijimui, ji per 2 darbo dienas nuo sprendimo priėmimo ir neviršydama vertinim […]
18. Priežiūros institucijos sprendime dėl siūlomo įsigijimo nurodomos visos po konsultacijų pagal šio straipsnio 13 ir 14 dalis gautos kitų priežiūros institucijų nuomonė […]
19. Jeigu priežiūros institucija gauna daugiau negu vieną pranešimą apie siūlomą įsigijimą toje pačioje finansų maklerio įmonėje, visi pranešimai nagrinėjami tokia pačia  […]
20. Jeigu finansų maklerio įmonei tampa žinoma apie jos akcijų įgijimą ar netekimą, dėl kurio įmonės akcininkų turimi akcijų paketai peržengia šio straipsnio 1 dalyje nus […]
21. Finansų maklerio įmonė privalo ne rečiau kaip kartą per metus pateikti priežiūros institucijai pranešimą, kuriame nurodomi įmonės akcininkai, valdantys įmonės akcijų  […]
22. Jeigu asmenų, nurodytų šio straipsnio 1 dalyje, daroma įtaka kelia grėsmę patikimam ir skaidriam finansų maklerio įmonės valdymui, priežiūros institucija privalo imti […]
23. Asmens, įsigijusio finansų maklerio įmonės akcijų paketą arba padidinusio akcijų paketą peržengiant šiame straipsnyje numatytas ribas negavus priežiūros institucijos  […]

Cited law (where the old text stands now), 11 straipsnis today:
11 straipsnis. Finansų maklerio įmonės akcijų įsigijimas ir perleidimas
1. Įsigyjantysis asmuo turi gauti priežiūros institucijos sprendimą neprieštarauti siūlomajam įsigijimui. Tokio reikalavimo nesilaikymas nepadaro sandorio negaliojančio,  […]
2. Nustatant, ar tenkinami finansų maklerio įmonės kvalifikuotajai įstatinio kapitalo ir (arba) balsavimo teisių daliai pagal šį straipsnį taikomi kriterijai, neatsižvelg […]
3. Įsigyjantysis asmuo privalo pateikti priežiūros institucijai rašytinį pranešimą apie siūlomąjį įsigijimą, nurodydamas ketinamo įsigyti finansų maklerio įmonės kvalifik […]
4. Asmuo, nusprendęs tiesiogiai ar netiesiogiai perleisti arba sumažinti jam priklausančią finansų maklerio įmonės kvalifikuotąją įstatinio kapitalo ir (arba) balsavimo t […]
5. Priežiūros institucija nustato kartu su pranešimu apie siūlomąjį įsigijimą pateikiamų dokumentų ir duomenų, būtinų įsigyjančiojo asmens ir siūlomojo įsigijimo vertinim […]
6. Priežiūros institucija, gavusi pranešimą apie siūlomąjį įsigijimą, taip pat vėliau gavusi šio straipsnio 8 dalyje nurodytus dokumentus ir duomenis, nedelsdama, bet ne  […]
7. Priežiūros institucija ne vėliau kaip per 60 darbo dienų nuo rašytinio patvirtinimo, kad gauti pranešimas ir visi dokumentai bei duomenys, nurodyti šio straipsnio 5 da […]
8. Vertinimo laikotarpiu priežiūros institucija prireikus, bet ne vėliau kaip penkiasdešimtą vertinimo laikotarpio darbo dieną, gali prašyti papildomų vertinimui užbaigti […]
9. Šio straipsnio 8 dalyje nurodytą vertinimo laikotarpio trukmės skaičiavimo sustabdymą priežiūros institucija gali pratęsti ne ilgiau kaip 30 darbo dienų tuo atveju, ka […]
10. Nagrinėdama šio straipsnio 3 dalyje nurodytą pranešimą apie siūlomąjį įsigijimą ir dokumentus bei duomenis, būtinus įsigyjančiojo asmens ir siūlomojo įsigijimo vertin […]
1) įsigyjančiojo asmens nepriekaištingą reputaciją;
2) asmens, kuris įvykus siūlomajam įsigijimui bus finansų maklerio įmonės vadovas, nepriekaištingą reputaciją ir patirtį. Tai vertindama priežiūros institucija vadovaujas […]
3) įsigyjančiojo asmens finansinį patikimumą, visais atvejais vertindama ir finansų maklerio įmonės, kurios kvalifikuotąją įstatinio kapitalo ir (arba) balsavimo teisių d […]
4) ar finansų maklerio įmonė galės nuolat laikytis riziką ribojančių reikalavimų, ar grupės, kurios dalimi finansų maklerio įmonė taps įvykus siūlomajam įsigijimui, struk […]
5) ar yra pagrindas įtarti, kad, siekiant įgyvendinti siūlomąjį įsigijimą, vykdoma ar įvykdyta arba buvo bandyta įvykdyti pinigų plovimo ar teroristų finansavimo veikla,  […]
11. Priežiūros institucija neturi teisės nustatyti jokių išankstinių sąlygų dėl privalomo įsigyti finansų maklerio įmonės kvalifikuotosios įstatinio kapitalo ir (arba) ba […]
12. Priežiūros institucija turi teisę prieštarauti siūlomajam įsigijimui tik remdamasi šio straipsnio 10 dalyje nurodytais kriterijais arba tuo atveju, jeigu įsigyjantysi […]
13. Priežiūros institucija, prieš priimdama sprendimą dėl siūlomojo įsigijimo, konsultuojasi su kitų valstybių narių priežiūros institucijomis, jeigu įsigyjantysis asmuo  […]
14. Priežiūros institucija, konsultuodamasi pagal šio straipsnio 13 dalį, kitų priežiūros institucijų prašo pateikti visą įsigyjančiojo asmens tinkamumui ir siūlomojo įsi […]
15. Jeigu priežiūros institucija per vertinimo laikotarpį nepriima sprendimo prieštarauti siūlomajam įsigijimui, laikoma, kad ji siūlomajam įsigijimui neprieštarauja. Jei […]
16. Jeigu priežiūros institucija priima sprendimą neprieštarauti siūlomajam įsigijimui, ji gali nustatyti ir prireikus pratęsti asmens ketinimo įsigyti arba padidinti fin […]
17. Jeigu baigusi vertinimą priežiūros institucija priima sprendimą prieštarauti siūlomajam įsigijimui, ji per 2 darbo dienas nuo sprendimo priėmimo ir neviršydama vertin […]
18. Priežiūros institucijos sprendime dėl siūlomojo įsigijimo nurodomos visos po konsultacijų pagal šio straipsnio 13 ir 14 dalis gautos kitų priežiūros institucijų nuomo […]
19. Jeigu priežiūros institucija gauna daugiau negu vieną pranešimą apie siūlomąjį įsigijimą iš tos pačios finansų maklerio įmonės, visi pranešimai nagrinėjami tokia pači […]
20. Jeigu finansų maklerio įmonei tampa žinoma apie jos akcijų įgijimą ar netekimą, dėl kurio įmonės akcininkų turimos kvalifikuotosios įstatinio kapitalo ir (arba) balsa […]
21. Finansų maklerio įmonė privalo ne rečiau kaip kartą per metus pateikti priežiūros institucijai pranešimą, kuriame nurodomi įmonės akcininkai, valdantys įmonės kvalifi […]
22. Jeigu įsigyjančiųjų asmenų daroma įtaka kelia grėsmę patikimam ir skaidriam finansų maklerio įmonės valdymui, priežiūros institucija turi teisę duoti privalomus nurod […]
23. Asmens, įsigijusio finansų maklerio įmonės kvalifikuotąją įstatinio kapitalo ir (arba) balsavimo teisių dalį arba padidinusio kvalifikuotąją įstatinio kapitalo ir (ar […]

OLDER EDITION (2015-12-03) of the citing provision (46 str. 1 d. 13 p.):
1. Pertvarkymo institucija turi teisę:
1) reikalauti, kad bet kuris asmuo pateiktų informaciją, reikalingą, kad pertvarkymo institucija galėtų spręsti dėl pertvarkymo veiksmo ir jam pasirengti, įskaitant informaciją, būtiną pertvarkymo planams papildyti ir atnaujinti. Ši teisė apima ir teisę reikalauti informacijos atliekant patikrinimus vietoje;
2) perimti pertvarkomo subjekto kontrolę ir naudotis visomis teisėmis ir įgaliojimais, suteiktais pertvarkomo subjekto akcininkams, kitiems savininkams ir valdymo organui;
3) perduoti pertvarkomo subjekto išleistas nuosavybės priemones;
4) kitam subjektui jo sutikimu perduoti pertvarkomo subjekto teises, turtą ar įsipareigojimus;
5) sumažinti, įskaitant sumažinimą iki nulio, tinkamų pertvarkomo subjekto įsipareigojimų pagrindinę sumą arba negrąžintą mokėtiną sumą;
6) tinkamus pertvarkomo subjekto įsipareigojimus konvertuoti į to subjekto, jo patronuojančiosios įmonės arba laikinosios įstaigos, kuriai perduodamas įstaigos ar šio įstatymo 1 straipsnio 2 dalies 4 ar 5 punkte nurodyto subjekto turtas, teisės ar įsipareigojimai, nuosavybės priemones;
7) panaikinti pertvarkomo subjekto išleistas skolos priemones – obligacijas ar kitų formų perduodamą skolą, finansines priemones, kuriomis sukuriama ar pripažįstama skola arba kuriomis suteikiamos teisės įsigyti skolos priemonių (toliau bet kuri (kurios) iš jų atskirai ar visos kartu – skolos priemonės), išskyrus šio įstatymo 77 straipsnio 1 dalyje nurodytus atvejus;
8) sumažinti, įskaitant sumažinimą iki nulio, pertvarkomo subjekto nuosavybės priemonių nominaliąją vertę ir panaikinti tokias nuosavybės priemones;
9) reikalauti, kad pertvarkomas subjektas arba jo patronuojančioji įmonė išleistų naujų nuosavybės priemonių arba kitų kapitalo priemonių;
10) koreguoti ar keisti pertvarkomo subjekto išleistų skolos priemonių ir kitų tinkamų įsipareigojimų terminą arba koreguoti tokių priemonių ir kitų tinkamų įsipareigojimų mokėtinų palūkanų sumą arba datą, kurią pradedamos mokėti palūkanos, be kita ko, laikinai sustabdydama mokėjimą, išskyrus šio įstatymo 77 straipsnio 1 dalyje nurodytus atvejus;
11) užbaigti ir nutraukti finansines sutartis arba sutartis dėl išvestinių finansinių priemonių šio įstatymo 81 straipsnio taikymo tikslais;
12) nušalinti arba pakeisti pertvarkomo subjekto valdymo organus ir vyresniąją vadovybę;
13) prašyti, kad priežiūros institucija per trumpesnius negu Bankų įstatymo 25 straipsnyje ir Finansinių priemonių rinkų įstatymo 10 straipsnyje nustatytus terminus įvertintų kvalifikuotąją akcijų paketo dalį įsigyjantįjį asmenį;
14) nustatyti, kad finansinių priemonių, teisių, turto ar įsipareigojimų perdavimas vykdomas netaikant jokių kitų suvaržymų dėl perduodamų finansinių priemonių, teisių, turto ar įsipareigojimų, negu nustatyti šiame įstatyme;
15) panaikinti teisę įsigyti papildomų nuosavybės priemonių;
16) prašyti, kad priežiūros institucija nutrauktų ar sustabdytų finansinės priemonės įtraukimą į prekybą reguliuojamoje rinkoje ar viešą siūlymą pagal Vertybinių popierių įstatymą;
17) nustatyti, kad gavėjas perimtų pertvarkomo subjekto teises ir pareigas, įskaitant atsirandančias dėl pertvarkomo subjekto dalyvavimo rinkų infrastruktūroje, kai taikomos verslo perleidimo ar laikinosios įstaigos priemonės;
18) įpareigoti pertvarkomą subjektą arba gavėją teikti vienas kitam informaciją ir pagalbą;
19) panaikinti arba pakeisti sutarties, kurios šalis yra pertvarkomas subjektas, sąlygas arba vietoj pertvarkomo subjekto kaip sutarties šalį  […]

### 3c0a9a4c69e9
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „10 straipsnyje“ veda į  finansinių priemonių rinkų įstatymas 10 str., bet tekstas, kuris ten buvo 2015-12-03 redakcijoje, dabar yra 11 str.
Reference: „10 straipsnyje“ at 46 str. 1 d. 13 p.

---

## Lietuvos Respublikos patentų įstatymas
Citing article, whole:
35 straipsnis. Patento savininko teisės
1. Kai patento objektas yra gaminys, patento savininkas turi išimtinę teisę drausti kitiems asmenims be jo leidimo gaminti, naudoti, siūlyti parduoti, parduoti, importuoti ar eksportuoti tą gaminį.
2. Kai patento objektas yra gaminio gamybos būdas, patento savininkas turi išimtinę teisę drausti kitiems asmenims be jo leidimo naudoti tą būdą ir naudoti, siūlyti parduoti, parduoti, importuoti ar eksportuoti tiesiogiai tuo būdu gautą gaminį.
3. Patento savininkas neturi teisės trukdyti kitiems asmenims atlikti šio straipsnio 1 ir 2 dalyse nurodytų veiksmų, jeigu jie:
1) atliekami savo poreikiams tenkinti ir neprieštarauja ekonominiams patento savininko interesams;
2) atliekami eksperimentiniams arba mokslinių tyrimų tikslams ir tai netrukdo normaliai naudoti patentą ir nepagrįstai nepažeidžia teisėtų patento savininko interesų;
3) atliekami vienkartiniam vaistų gaminimui vaistinėje pagal receptą arba jeigu nurodyta, kaip naudotis taip pagamintais vaistais;
4) susiję su gaminiais, kurie paties patento savininko arba jo sutikimu yra pateikti rinkai Europos ekonominės erdvės valstybėse.
4. Patento savininkas turi teisę uždrausti kitiems asmenims tiekti arba siūlyti tiekti pagrindinius patentuoto išradimo elementus, išskyrus tuos, kurie plačiai žinomi ūkinėje veikloje, jeigu jų tiekimas arba siūlymas tiekti reikalingas šio straipsnio 1 ir 2 dalyse nurodytiems veiksmams atlikti.
>>> 5. Kai patento savininkas leidžia arba pats parduoda ar kitokiu komerciniu būdu perduoda ūkininkui augalų veisimo medžiagą naudoti žemės ūkyje, laikoma, kad jis suteikia ūkininkui teisę naudoti savo derliaus produktus veisimui ar dauginimui to ūkininko ūkyje. Šios išimties taikymo ribos ir sąlygos nustatytos 1994 m. liepos 27 d. Tarybos reglamento (EB) Nr. 2100/94 dėl augalų veislių teisinės apsaugos Bendrijoje 14 straipsnyje.
6. Kai patento savininkas leidžia arba pats parduoda ar kitokiu komerciniu būdu perduoda ūkininkui veislinius gyvulius ar kitokią gyvūnų dauginimo medžiagą, laikoma, kad jis suteikia ūkininkui teisę naudoti teisinę apsaugą turinčius naminius gyvulius žemės ūkio tikslais. Be to, tai reiškia, kad patento savininkas perduoda gyvūnus ar kitą gyvūnų veisimo medžiagą naudoti žemės ūkyje, bet ne pardavimui ar parduoti komerciniam veisimui.
7. Šio straipsnio 6 dalyje numatytos išimties taikymo ribos ir sąlygos gali būti nustatytos įstatymuose.
8. Teisės į patento paraišką ir patentą yra paveldimos.

### x30d2149730d
Tool says: the number of a cited EU act is written the wrong way.
Details: cituojamo akto data ar numeris nesutampa | cited: 1994-07-27, number: 2100/94, number_year: 2100
