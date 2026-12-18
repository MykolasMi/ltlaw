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

## Lietuvos Respublikos bankų įstatymas
Citing article, whole:
56^4 straipsnis. Priežiūros institucijų bendradarbiavimas dėl ketinamo įsigijimo vertinimo
1. Priežiūros institucija, atlikdama ketinamo įsigijimo vertinimą, konsultuojasi su institucijomis, kurios atlieka kitų atitinkamų finansų sektoriaus subjektų priežiūrą, jeigu ketinamo įsigijimo objektas yra:
1) bankas, draudimo įmonė, perdraudimo įmonė, finansų maklerio įmonė, suderintųjų kolektyvinio investavimo subjektų valdymo įmonė ar alternatyviojo kolektyvinio investavimo subjekto valdymo įmonė, gavusios licenciją kitoje Europos Sąjungos valstybėje narėje arba kitame sektoriuje negu ketinantis įsigyti asmuo;
2) banko, draudimo įmonės, perdraudimo įmonės, finansų maklerio įmonės, suderintųjų kolektyvinio investavimo subjektų valdymo įmonės ar alternatyviojo kolektyvinio investavimo subjekto valdymo įmonės patronuojančioji įmonė, gavusios licenciją kitoje Europos Sąjungos valstybėje narėje arba kitame sektoriuje negu ketinantis įsigyti asmuo;
3) juridinis asmuo, kontroliuojantis banką, draudimo įmonę, perdraudimo įmonę, finansų maklerio įmonę, suderintųjų kolektyvinio investavimo subjektų valdymo įmonę ar alternatyviojo kolektyvinio investavimo subjekto valdymo įmonę, gavusias licenciją kitoje Europos Sąjungos valstybėje narėje arba kitame sektoriuje negu tas sektorius, kuriame numatoma įvykdyti ketinamą įsigijimą.
2. Jeigu ketinantis įsigyti asmuo yra bankas, o šio Įstatymo 56^2 straipsnio 2 dalyje nurodyta įstatinio kapitalo ir (arba) balsavimo teisių dalies vertės riba viršijama tik individualiai, priežiūros institucija, vertinanti ketinamą įsigijimą, per 10 darbo dienų nuo ketinančio įsigyti asmens pranešimo gavimo dienos priežiūros institucijai, atsakingai už jungtinę (konsoliduotą) priežiūrą, praneša apie ketinamą įsigijimą, jeigu ketinantis įsigyti asmuo priklauso finansinei grupei, o priežiūros institucija yra kita institucija nei priežiūros institucija, atsakinga už jungtinę (konsoliduotą) priežiūrą. Priežiūros institucija ketinamo įsigijimo vertinimo išvadą taip pat perduoda priežiūros institucijai, atsakingai už jungtinę (konsoliduotą) priežiūrą.
>>> 3. Jeigu ketinantis įsigyti asmuo yra finansų kontroliuojančioji bendrovė arba mišrios veiklos finansų kontroliuojančioji įmonė, kurioms taikomas Įmonių, priklausančių finansų konglomeratui, papildomos priežiūros įstatymo [[12^1 straipsnio 1 dalyje]] nustatytas reikalavimas dėl įrašymo į Finansų kontroliuojančiųjų bendrovių ir mišrios veiklos finansų kontroliuojančiųjų įmonių viešąjį sąrašą, ketinamą įsigijimą vertinanti priežiūros institucija, atsakinga už jungtinę (konsoliduotą) priežiūrą, per 10 darbo dienų nuo ketinančio įsigyti asmens pranešimo gavimo dienos praneša apie jį priežiūros institucijai Europos Sąjungos valstybėje narėje, kurioje įsteigtas ketinantis įsigyti asmuo, jeigu ta priežiūros institucija yra kita institucija nei priežiūros institucija, atsakinga už jungtinę (konsoliduotą) priežiūrą. Priežiūros institucija, atsakinga už jungtinę (konsoliduotą) priežiūrą, ketinamo įsigijimo vertinimo išvadą taip pat perduoda tai priežiūros institucijai.
4. Jeigu ketinantis įsigyti asmuo yra bankas, o šio Įstatymo 56^2 straipsnio 2 dalyje nurodyta įstatinio kapitalo ir (arba) balsavimo teisių dalies vertės riba viršijama tiek individualiai, tiek konsoliduotai, priežiūros institucija ir priežiūros institucija, atsakinga už jungtinę (konsoliduotą) priežiūrą, vertinančios ketinamą įsigijimą, siekia koordinuoti savo vertinimus, ypač kiek tai susiję su konsultavimusi su šio straipsnio 1 dalyje nurodytomis atitinkamomis institucijomis.
5. Jeigu ketinamo įsigijimo vertinimą turi atlikti priežiūros institucija, atsakinga už jungtinę (konsoliduotą) priežiūrą, o ji yra kita institucija nei priežiūros institucija Europos Sąjungos valstybėje narėje, kurioje yra įsisteigęs ketinantis įsigyti asmuo, abi institucijos bendradarbiauja visapusiškai konsultuodamosi. Priežiūros institucija, atsakinga už jungtinę (konsoliduotą) priežiūrą, parengia ketinamo įsigijimo vertinimo išvadą ir perduoda ją priežiūros institucijai Europos Sąjungos valstybėje narėje, kurioje yra įsisteigęs ketinantis įsigyti asmuo. Abi institucijos turi per 2 mėnesius nuo tos vertinimo išvados gavimo dienos priimti bendrą motyvuotą sprendimą raštu. Priežiūros institucija, atsakinga už jungtinę (konsoliduotą) priežiūrą, šį sprendimą perduoda ketinančiam įsigyti asmeniui.
6. Jeigu šio straipsnio 5 dalyje nurodytas bendras sprendimas per 2 mėnesius nuo ketinamo įsigijimo vertinimo išvados gavimo dienos nepriimamas, priežiūros institucija, atsakinga už jungtinę (konsoliduotą) priežiūrą, arba priežiūros institucija Europos Sąjungos valstybėje narėje, kurioje yra įsisteigęs ketinantis įsigyti asmuo, susilaiko nuo sprendimo priėmimo ir pagal Reglamento (ES) Nr. 1093/2010 19 straipsnį perduoda klausimą nagrinėti Europos bankininkystės institucijai. Gavusios Europos bankininkystės institucijos sprendimą, šio straipsnio 5 dalyje nurodytos institucijos priima bendrą sprendimą, kuris atitinka Europos bankininkystės institucijos sprendimą.
7. Priežiūros institucija, gavusi prašymą arba savo iniciatyva, nedelsdama perduoda kitoms šiame straipsnyje nurodytoms priežiūros institucijoms ketinamo įsigijimo vertinimui atlikti svarbią informaciją.
8. Priežiūros institucija siekia ketinamo įsigijimo vertinimą koordinuoti su kitomis šiame straipsnyje nurodytomis priežiūros institucijomis ir užtikrinti savo sprendimų nuoseklumą. Kai priežiūros institucija atsakinga už ketinamo įsigijimo vertinimą, jos sprendime nurodomos visos kitų susijusių priežiūros institucijų pateiktos nuomonės ar nurodytos išlygos.

### 5eba65bb04f6
Tool says: the reference is older than the law that has this title today.
Details: „12^1 straipsnio 1 dalyje“ → Lietuvos Respublikos įmonių, priklausančių finansų konglomeratui, papildomos priežiūros įstatymas įmonių, priklausančių finansų konglomeratui, papildomos priežiūros įstatymo
Reference: „12^1 straipsnio 1 dalyje“ at 56^4 str. 3 d.
Register: the law that has this title today is in force since 2004-08-11.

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
>>> 5) nėra taikomas Koncesijų įstatymo [[21^1 straipsnio]] reikalavimas koncesijų sutartį sudaryti išimtinai tik tarp suteikiančiosios institucijos ir koncesininko;
6) nėra taikomas Koncesijų įstatymo 22 straipsnio 1 dalies 3 punktas, kuriame nustatytas maksimalus koncesijos sutarties terminas, o koncesijos terminas nustatomas projekto koncesijos sutartyje;
7) nėra taikomi Koncesijų įstatymo 22 straipsnio 1 dalies 13 ir 17 punktai, kuriuose nustatyti koncesijos sutarties turinio reikalavimai, tiek, kiek tai susiję su reikalavimu koncesininkui pateikti savo prievolių įvykdymo užtikrinimą ir suteikiančiosios institucijos teise tikrinti projekto įgyvendinimo bendrovei nuosavybės teise priklausantį turtą.

Cited law (Lietuvos Respublikos koncesijų įstatymas): there is no heading „21^1 straipsnis“ in the law today.
Straipsnio „21^1 straipsnis“ antraštės puslapyje NĖRA. Gretimi rasti straipsniai: 20, 21, 22 (iš viso antraščių: 81).

### f57c53a9b1f4
Tool says: the cited place does not exist in the other law.
Details: „21^1 straipsnio“ → Lietuvos Respublikos koncesijų įstatymas 21^1
Reference: „21^1 straipsnio“ at 10 str. 4 d. 5 p.

---

## Lietuvos Respublikos azartinių lošimų įstatymas
Citing article, whole:
29^2 straipsnis. Baudos ir jų skyrimo tvarka
1. Bendrovei už šio įstatymo 7^4 straipsnio 1 ir 10 dalių, 10 straipsnio 9, 9^1, 9^2, 9^3, 10, 19 ir 21 dalių, 10^4, 11, 13 ir 20^8 straipsnių pažeidimus Priežiūros tarnyba skiria baudą nuo 3 iki 5 procentų praėjusių kalendorinių metų bendrųjų metinių pajamų (nuo sumos, gautos iš lošėjų statomų sumų atėmus lošėjams faktiškai išmokėtų laimėjimų sumą).
2. Bendrovei, per vienus metus nuo sprendimo taikyti šio straipsnio 1 dalyje nustatytą poveikio priemonę įsiteisėjimo dienos padariusiai šio straipsnio 1 dalyje nurodytą šio įstatymo pažeidimą, Priežiūros tarnyba skiria baudą nuo 8 iki 10 procentų praėjusių kalendorinių metų bendrųjų metinių pajamų (nuo sumos, gautos iš lošėjų statomų sumų atėmus lošėjams faktiškai išmokėtų laimėjimų sumą).
>>> 3. Už šio įstatymo 10 straipsnio 3, 5, 6, 8, 10^1, 11, 13, 15 ir 17 dalių, 10^1 straipsnio 1 dalies, 10^2 straipsnio 3 dalies, 10^3 straipsnio 1 ir 3 dalių, [[12 straipsnio 2, 3, 4 ir 5 dalių]], 15–20 straipsnių, 20^1 straipsnio 1 ir 2 dalių, 20^2 straipsnio, 20^3 straipsnio 3, 4, 5, 8 ir 9 dalių, 20^5 straipsnio 1, 2 ir 3 dalių ir 25 straipsnio 1 dalies pažeidimus Priežiūros tarnyba bendrovei skiria baudą nuo 2 iki 4 procentų praėjusių kalendorinių metų bendrųjų metinių pajamų (nuo sumos, gautos iš lošėjų statomų sumų atėmus lošėjams faktiškai išmokėtų laimėjimų sumą).
4. Bendrovei, per vienus metus nuo sprendimo taikyti šio straipsnio 3 dalyje nustatytą poveikio priemonę įsiteisėjimo dienos padariusiai šio straipsnio 3 dalyje nurodytą šio įstatymo pažeidimą, Priežiūros tarnyba skiria baudą nuo 6 iki 8 procentų praėjusių kalendorinių metų bendrųjų metinių pajamų (nuo sumos, gautos iš lošėjų statomų sumų atėmus lošėjams faktiškai išmokėtų laimėjimų sumą).
5. Pagal šio straipsnio 1–4 dalyse nurodytus dydžius nustatomas bazinis baudos dydis, kuris apskaičiuojamas pagal šiose dalyse nustatytą minimalios ir maksimalios baudų vidurkį. Kai yra atsakomybę lengvinančių aplinkybių, už kiekvieną atsakomybę lengvinančią aplinkybę baudos dydis mažinamas suma, kuri lygi 0,15 procento praėjusių kalendorinių metų bendrųjų metinių pajamų, o kai yra atsakomybę sunkinančių aplinkybių, už kiekvieną atsakomybę sunkinančią aplinkybę baudos dydis didinamas suma, kuri lygi 0,15 procento praėjusių kalendorinių metų bendrųjų metinių pajamų. Kai yra atsakomybę lengvinančių ir sunkinančių aplinkybių, bauda skiriama atsižvelgiant į jų skaičių.
6. Priežiūros tarnybos direktorius, skirdamas baudą, įvertina sudarytos patariamosios komisijos (toliau – komisija) siūlymus. Komisijos sudarymo, klausimo dėl baudos skyrimo ir jos dydžio nustatymo svarstymo komisijos posėdyje ir komisijos sprendimų priėmimo tvarką nustato Priežiūros tarnyba.
7. Apie komisijos posėdį, iki jo likus ne mažiau kaip 10 darbo dienų, informuojama bendrovė, kuriai ketinama skirti baudą. Bendrovė, kuriai ketinama skirti baudą, turi teisę pateikti visus įrodymus, patvirtinančius, kad nėra šio įstatymo pažeidimo sudėties, nurodyti atsakomybę lengvinančias aplinkybes ar pateikti kitus baudos skyrimui ir jos dydžio nustatymui reikšmingus įrodymus iki komisijos posėdžio pradžios.
8. Prireikus komisijos posėdyje kviečiami dalyvauti ir savo paaiškinimus pateikti bendrovės, kuriai ketinama skirti baudą, atstovai, kiti suinteresuoti subjektai, taip pat asmenys, kurių dalyvavimas reikalingas klausimui dėl baudos skyrimo ir jos dydžio nustatymo tinkamai išnagrinėti, (liudytojai, ekspertai, specialistai ar kiti asmenys). Bendrovės, kuriai ketinama skirti baudą, atstovų ar kitų suinteresuotų subjektų neatvykimas, jeigu jiems apie posėdį buvo tinkamai pranešta, nekliudo surengti komisijos posėdžio ir svarstyti klausimo dėl baudos skyrimo ir paskirtos baudos dydžio nustatymo.
9. Bendrovė, kuriai ketinama skirti baudą ar ji paskirta, ir kiti suinteresuoti subjektai turi teisę susipažinti su Priežiūros tarnybos surinkta medžiaga, kuria grindžiamas baudos skyrimas ir jos dydžio nustatymas, išskyrus informaciją, kuri yra valstybės, tarnybos ar komercinė kitų ūkio subjektų paslaptis arba kurią atskleidus būtų pažeista fizinio asmens teisė į privataus gyvenimo neliečiamumą.
10. Pasibaigus posėdžiui komisija per 5 darbo dienas savo siūlymus dėl baudos skyrimo pateikia svarstyti Priežiūros tarnybos direktoriui, o šis ne vėliau kaip per 5 darbo dienas po komisijos pasiūlymų gavimo dienos priima galutinį sprendimą dėl baudos skyrimo ir paskirtos baudos dydžio. Priežiūros tarnybos direktoriaus sprendimas dėl baudos skyrimo ir paskirtos baudos dydžio, kuriame nurodomi sprendimo priėmimo motyvai, pagrindai ir sprendimo apskundimo tvarka, per 3 darbo dienas pateikiamas bendrovei, dėl kurios jis priimtas.

Cited law (Lietuvos Respublikos azartinių lošimų įstatymas), 12 straipsnis today:
12 straipsnis. Lošimų organizavimo vieta
1. Lošimai organizuojami:
1) automatų salonuose – B kategorijos automatais;
2) bingo salonuose;
3) lošimo namuose (kazino) – stalo lošimai ir lošimai A kategorijos automatais.
2. Lošimai B kategorijos automatais, bingas, lošimai A kategorijos automatais ir stalo lošimai, lažybos, totalizatorius gali būti organizuojami to paties lošimų organizatoriaus teisėtai valdomose tose pačiose patalpose, kurios nurodytos leidime atidaryti automatų, bingo saloną, lošimo namus (kazino), lažybų, totalizatoriaus punktą.
3. Automatų salonuose privalo būti įrengta ne mažiau kaip 10 automatų.
4. Neteko galios 2020-07-01.
5. Vienuose lošimo namuose (kazino) turi būti ne mažiau kaip 3 lošimo stalai, iš kurių bent vienas ruletės stalas, ir ne mažiau kaip 30 A kategorijos automatų.
6. Nuotolinio lošimo organizavimo vieta yra laikoma vieta, kurioje teikiamos nuotolinio lošimo paslaugos.

### dde4fe59868a
Tool says: the cited place of the same law has been repealed.
Details: „12 straipsnio 2, 3, 4 ir 5 dalių“ → Lietuvos Respublikos azartinių lošimų įstatymas 12 str. 4 d.
Reference: „12 straipsnio 2, 3, 4 ir 5 dalių“ at 29^2 str. 3 d.

---

## Lietuvos Respublikos piniginės socialinės paramos nepasiturintiems gyventojams įstatymas
Citing article, whole:
10 straipsnis. Socialinės pašalpos papildomo skyrimo ir socialinės pašalpos mažinimo pagrindai
>>> 1. Bendrai gyvenantiems asmenims arba vienam gyvenančiam asmeniui papildomai skiriama šio straipsnio [[2 dalyje]] nustatyto dydžio socialinė pašalpa, jeigu vienas gyvenantis asmuo arba bendrai gyvenantys asmenys atitinka visas šias sąlygas:
1) vienas gyvenantis asmuo arba bent vienas iš bendrai gyvenančių asmenų įsidarbina ir dirba (dirbo) pagal darbo sutartį arba darbo santykiams prilygintų teisinių santykių pagrindu Darbo kodekso 112 straipsnio 3 dalyje nustatytą darbo laiko trukmę (įskaitant laikinojo nedarbingumo, prastovų ne dėl darbuotojo kaltės, kasmetinių atostogų ir kitą dėl pateisinamų priežasčių nedirbtą laiką, už kurį mokama įstatymų nustatyta tvarka), apskaičiuotą nuo 40 valandų per savaitę, arba Darbo kodekso 40 straipsnio 5 dalyje nustatytais atvejais ne visą darbo laiką (įskaitant laikinojo nedarbingumo, prastovų ne dėl darbuotojo kaltės, kasmetinių atostogų ir kitą dėl pateisinamų priežasčių nedirbtą laiką, už kurį mokama įstatymų nustatyta tvarka) ir jam apskaičiuotas darbo užmokestis ne mažesnis už minimaliąją mėnesinę algą arba minimalųjį valandinį atlygį proporcingai faktiškai dirbtam laikui arba atliktam darbui;
2) iki įsidarbinimo šio straipsnio 1 dalies 1 punkte nurodyti asmenys buvo įsiregistravę Užimtumo tarnyboje ar kitos valstybės valstybinėje įdarbinimo tarnyboje ne trumpiau kaip 3 mėnesius iš eilės, išskyrus asmenis, nurodytus šio įstatymo 8 straipsnio 1 dalies 2, 5, 6, 8, 9, 10, 13 punktuose, ir per šį laikotarpį nedirbo arba dirbo mažiau, negu nustatyta šio straipsnio 1 dalies 1 punkte, arba dirbo užimtumo didinimo programoje numatytus darbus;
3) bendrai gyvenantys asmenys arba vienas gyvenantis asmuo buvo socialinės pašalpos gavėjai bent vieną mėnesį per paskutinius 3 mėnesius prieš įsidarbinimą;
4) prašymas-paraiška skirti papildomą socialinės pašalpos dalį įsidarbinus pateiktas ne vėliau kaip per 12 mėnesių nuo įsidarbinimo.
2. Papildomai socialinė pašalpa skiriama ir mokama už kiekvieną pagal darbo sutartį ar darbo santykiams prilygintų teisinių santykių pagrindu dirbtą mėnesį, bet ne ilgiau kaip už 12 dirbtų mėnesių nuo įsidarbinimo mėnesio, ir jos dydis bendrai gyvenantiems asmenims arba vienam gyvenančiam asmeniui sudaro:
1) 1–6 papildomai mokamos socialinės pašalpos mokėjimo mėnesį – 100 procentų socialinės pašalpos, mokėtos per praėjusius 6 mėnesius iki įsidarbinimo, vidutinio dydžio;
2) 7–12 papildomai mokamos socialinės pašalpos mokėjimo mėnesį – 50 procentų socialinės pašalpos, mokėtos per praėjusius 6 mėnesius iki įsidarbinimo, vidutinio dydžio.
>>> 3. Jeigu pasikeitė bendrai gyvenančių asmenų sudėtis ar vieno gyvenančio asmens šeiminė padėtis, šio straipsnio [[2 dalyje]] nustatyto dydžio socialinė pašalpa bendrai gyvenantiems asmenims arba vienam gyvenančiam asmeniui apskaičiuojama nustatant socialinės pašalpos, mokėtos per praėjusius 6 mėnesius iki įsidarbinimo, vidutinio dydžio dalį, tenkančią asmeniui (asmenims).
>>> 4. Papildomai skiriama šio straipsnio [[2 dalyje]] nustatyto dydžio socialinė pašalpa, pasibaigus jos mokėjimui, pakartotinai gali būti skiriama ir mokama vienam gyvenančiam asmeniui arba bendrai gyvenantiems asmenims, atitinkantiems šio straipsnio 1 dalyje nustatytas sąlygas, ne anksčiau kaip po 12 mėnesių.
5. Darbingo amžiaus darbingiems, bet nedirbantiems (taip pat savarankiškai nedirbantiems) asmenims (išskyrus šio straipsnio 6 dalyje nurodytus atvejus) socialinės pašalpos, apskaičiuotos pagal šio įstatymo 9 straipsnį, dydis mažinamas:
1) 20 procentų – kai socialinė pašalpa mokama nuo 13 mėnesių iki 24 mėnesių;
2) 30 procentų – kai socialinė pašalpa mokama nuo 25 mėnesių iki 36 mėnesių;
3) 40 procentų – kai socialinė pašalpa mokama nuo 37 mėnesių iki 48 mėnesių;
4) 50 procentų – kai socialinė pašalpa mokama nuo 49 mėnesių iki 60 mėnesių;
5) gavusiems socialinę pašalpą ilgiau kaip 60 mėnesių šios dalies 4 punkte nustatyto dydžio socialinė pašalpa skiriama nepinigine forma tol, kol šioje dalyje nurodyti asmenys nedirbs (taip pat savarankiškai nedirbs) arba nedalyvaus savivaldybės administracijos organizuojamoje visuomenei naudingoje veikloje ir (ar) savivaldybės institucijos parengtoje užimtumo didinimo programoje, nevyriausybinių organizacijų ir kitų juridinių asmenų vykdomose užimtumą skatinančiose programose ir (ar) projektuose 12 mėnesių per paskutinius 24 mėnesius.
6. Darbingo amžiaus darbingiems, bet nedirbantiems (taip pat savarankiškai nedirbantiems) asmenims socialinės pašalpos dydis nemažinamas, jeigu yra bent vienas iš šių atvejų, kai jie:
1) nedirba dėl priežasčių, nurodytų šio įstatymo 8 straipsnio 1 dalies 5–13 punktuose;
2) šio straipsnio 5 dalyje nurodytais socialinės pašalpos teikimo laikotarpiais negavo Užimtumo tarnybos ar kitos valstybės valstybinės įdarbinimo tarnybos pasiūlymo dirbti arba dalyvauti aktyvios darbo rinkos politikos priemonėse;
3) Vyriausybės ar jos įgaliotos institucijos nustatyta tvarka dalyvauja savivaldybės administracijos organizuojamoje visuomenei naudingoje veikloje ir (ar) savivaldybės institucijos parengtoje užimtumo didinimo programoje, nevyriausybinių organizacijų ir kitų juridinių asmenų vykdomose užimtumą skatinančiose programose ir (ar) projektuose.
7. Šio straipsnio 5 dalyje nustatyti socialinės pašalpos mokėjimo laikotarpiai skaičiuojami sudedant laikotarpius, kuriais darbingo amžiaus darbingiems, bet nedirbantiems (taip pat savarankiškai nedirbantiems) asmenims buvo mokama socialinė pašalpa, neskaičiuojant mėnesių, kai socialinės pašalpos dydis nebuvo mažinamas šio straipsnio 6 dalyje nurodytais atvejais.
8. Jeigu šio straipsnio 5 dalyje nurodyti asmenys dirbo (savarankiškai dirbo) arba dalyvavo savivaldybės administracijos organizuojamoje visuomenei naudingoje veikloje ir (ar) savivaldybės institucijos parengtoje užimtumo didinimo programoje, nevyriausybinių organizacijų ir kitų juridinių asmenų vykdomose užimtumą skatinančiose programose ir (ar) projektuose 12 mėnesių per paskutinius 24 mėnesius, taip pat jeigu dėl socialinės pašalpos jie kreipėsi praėjus ne mažiau kaip 12 mėnesių nuo paskutinio jos gavimo laikotarpio, šio straipsnio 5 dalyje numatyti socialinės pašalpos mokėjimo laikotarpiai pradedami skaičiuoti iš naujo nuo mėnesio, kurį šios aplinkybės atsirado, pirmos dienos.

Cited place: in the same article, shown above.

OLDER EDITION (2024-07-25) of the cited article:
10 straipsnis. Socialinės pašalpos papildomo skyrimo ir socialinės pašalpos mažinimo pagrindai
1. Bendrai gyvenantiems asmenims arba vienam gyvenančiam asmeniui papildomai skiriama šio straipsnio 1^1 dalyje nustatyto dydžio socialinė pašalpa, jeigu vienas gyvenanti […]
1) vienas gyvenantis asmuo arba bent vienas iš bendrai gyvenančių asmenų įsidarbina ir dirba (dirbo) šio įstatymo 8 straipsnio 1 dalies 1 punkte nustatytą darbo laiką ir  […]
2) iki įsidarbinimo šio straipsnio 1 dalies 1 punkte nurodyti asmenys buvo įsiregistravę Užimtumo tarnyboje ar kitos valstybės valstybinėje įdarbinimo tarnyboje ne trumpi […]
3) bendrai gyvenantys asmenys arba vienas gyvenantis asmuo buvo socialinės pašalpos gavėjai bent vieną mėnesį per paskutinius 3 mėnesius prieš įsidarbinimą;
4) prašymas-paraiška skirti papildomą socialinės pašalpos dalį įsidarbinus pateiktas ne vėliau kaip per 12 mėnesių nuo įsidarbinimo.
1^1. Papildomai socialinė pašalpa skiriama ir mokama už kiekvieną pagal darbo sutartį ar darbo santykiams prilygintų teisinių santykių pagrindu dirbtą mėnesį, bet ne ilgi […]
1) pirmą–trečią papildomai mokamos socialinės pašalpos mokėjimo mėnesį – 100 procentų socialinės pašalpos, mokėtos per praėjusius 6 mėnesius iki įsidarbinimo, vidutinio d […]
2) ketvirtą–šeštą papildomai mokamos socialinės pašalpos mokėjimo mėnesį – 80 procentų socialinės pašalpos, mokėtos per praėjusius 6 mėnesius iki įsidarbinimo, vidutinio  […]
3) šeštą–dvyliktą papildomai mokamos socialinės pašalpos mokėjimo mėnesį – 50 procentų socialinės pašalpos, mokėtos per praėjusius 6 mėnesius iki įsidarbinimo, vidutinio  […]
2. Darbingo amžiaus darbingiems, bet nedirbantiems (taip pat savarankiškai nedirbantiems) asmenims (išskyrus šio straipsnio 3 dalyje nurodytus atvejus) socialinės pašalpos, apskaičiuotos pagal šio įstatymo 9 straipsnį, dydis yra mažinamas:
1) 20 procentų – kai socialinė pašalpa mokama nuo 12 mėnesių iki 24 mėnesių;
2) 30 procentų – kai socialinė pašalpa mokama nuo 24 mėnesių iki 36 mėnesių;
3) 40 procentų – kai socialinė pašalpa mokama nuo 36 mėnesių iki 48 mėnesių;
4) 50 procentų – kai socialinė pašalpa mokama nuo 48 mėnesių iki 60 mėnesių;
5) gavusiems socialinę pašalpą ilgiau kaip 60 mėnesių šios dalies 4 punkte nustatyto dydžio socialinė pašalpa skiriama nepinigine forma tol, kol šioje dalyje nurodyti asmenys nedirbs (taip pat savarankiškai nedirbs) arba nedalyvaus savivaldybės administracijos organizuojamoje visuomenei naudingoje veikloje 12 mėnesių per paskutinius 24 mėnesius.
3. Darbingo amžiaus darbingiems, bet nedirbantiems (taip pat savarankiškai nedirbantiems) asmenims socialinės pašalpos dydis nemažinimas, jeigu yra bent vienas iš šių atv […]
1) nedirba dėl priežasčių, nurodytų šio įstatymo 8 straipsnio 1 dalies 2, 3, 5, 6, 7, 8, 9, 10 ir 11 punktuose;
2) šio straipsnio 2 dalies 1–5 punktuose nurodytu socialinės pašalpos teikimo laikotarpiu negavo Užimtumo tarnybos ar kitos valstybės valstybinės įdarbinimo tarnybos pasi […]
3) Vyriausybės ar jos įgaliotos institucijos nustatyta tvarka dalyvauja savivaldybės administracijos organizuojamoje visuomenei naudingoje veikloje ir (ar) savivaldybės a […]
4. Šio straipsnio 2 dalyje nustatyti socialinės pašalpos mokėjimo laikotarpiai skaičiuojami sudedant laikotarpius, kuriais buvo mokama socialinė pašalpa. Jeigu šio straip […]

OLDER EDITION (2024-07-25) of the citing provision (10 str. 1 d.):
1. Bendrai gyvenantiems asmenims arba vienam gyvenančiam asmeniui papildomai skiriama šio straipsnio 1^1 dalyje nustatyto dydžio socialinė pašalpa, jeigu vienas gyvenantis asmuo arba bendrai gyvenantys asmenys atitinka visas šias sąlygas:
1) vienas gyvenantis asmuo arba bent vienas iš bendrai gyvenančių asmenų įsidarbina ir dirba (dirbo) šio įstatymo 8 straipsnio 1 dalies 1 punkte nustatytą darbo laiką ir jam darbo užmokesčio apskaičiuojama ne mažiau už minimaliąją mėnesinę algą arba minimalųjį valandinį atlygį proporcingai dirbtam laikui arba atliktam darbui;
2) iki įsidarbinimo šio straipsnio 1 dalies 1 punkte nurodyti asmenys buvo įsiregistravę Užimtumo tarnyboje ar kitos valstybės valstybinėje įdarbinimo tarnyboje ne trumpiau kaip 6 mėnesius iš eilės ir per šį laikotarpį nedirbo arba dirbo mažiau, negu nustatyta šio įstatymo 8 straipsnio 1 dalies 1 punkte, arba dirbo užimtumo didinimo programoje numatytus darbus;
3) bendrai gyvenantys asmenys arba vienas gyvenantis asmuo buvo socialinės pašalpos gavėjai bent vieną mėnesį per paskutinius 3 mėnesius prieš įsidarbinimą;
4) prašymas-paraiška skirti papildomą socialinės pašalpos dalį įsidarbinus pateiktas ne vėliau kaip per 12 mėnesių nuo įsidarbinimo.

OLDER EDITION (2024-07-25) of the citing provision (10 str. 4 d.):
1. Bendrai gyvenantiems asmenims arba vienam gyvenančiam asmeniui papildomai skiriama šio straipsnio 1^1 dalyje nustatyto dydžio socialinė pašalpa, jeigu vienas gyvenantis asmuo arba bendrai gyvenantys asmenys atitinka visas šias sąlygas:
1) vienas gyvenantis asmuo arba bent vienas iš bendrai gyvenančių asmenų įsidarbina ir dirba (dirbo) šio įstatymo 8 straipsnio 1 dalies 1 punkte nustatytą darbo laiką ir jam darbo užmokesčio apskaičiuojama ne mažiau už minimaliąją mėnesinę algą arba minimalųjį valandinį atlygį proporcingai dirbtam laikui arba atliktam darbui;
2) iki įsidarbinimo šio straipsnio 1 dalies 1 punkte nurodyti asmenys buvo įsiregistravę Užimtumo tarnyboje ar kitos valstybės valstybinėje įdarbinimo tarnyboje ne trumpiau kaip 6 mėnesius iš eilės ir per šį laikotarpį nedirbo arba dirbo mažiau, negu nustatyta šio įstatymo 8 straipsnio 1 dalies 1 punkte, arba dirbo užimtumo didinimo programoje numatytus darbus;
3) bendrai gyvenantys asmenys arba vienas gyvenantis asmuo buvo socialinės pašalpos gavėjai bent vieną mėnesį per paskutinius 3 mėnesius prieš įsidarbinimą;
4) prašymas-paraiška skirti papildomą socialinės pašalpos dalį įsidarbinus pateiktas ne vėliau kaip per 12 mėnesių nuo įsidarbinimo.

### a4ab77aa41b8
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „2 dalyje“ veda į  piniginės socialinės paramos nepasiturintiems gyventojams į 10 str. 2 d., bet tekstas, kuris ten buvo 2024-07-25 redakcijoje, dabar yra 10 str. 5 d.
Reference: „2 dalyje“ at 10 str. 1 d.

### 303b6e2bf198
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „2 dalyje“ veda į  piniginės socialinės paramos nepasiturintiems gyventojams į 10 str. 2 d., bet tekstas, kuris ten buvo 2024-07-25 redakcijoje, dabar yra 10 str. 5 d.
Reference: „2 dalyje“ at 10 str. 3 d.

### bad18f0815e9
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „2 dalyje“ veda į  piniginės socialinės paramos nepasiturintiems gyventojams į 10 str. 2 d., bet tekstas, kuris ten buvo 2024-07-25 redakcijoje, dabar yra 10 str. 5 d.
Reference: „2 dalyje“ at 10 str. 4 d.

---

## Lietuvos Respublikos įstatymas dėl Europos Sąjungos valstybių narių sprendimų baudžiamosiose bylose tarpusavio pripažinimo ir vykdymo
Citing article, whole:
60 straipsnis. Europos tyrimo orderio perdavimas vykdyti kitai Europos Sąjungos valstybei narei
1. Europos tyrimo orderį išdavusi institucija jį tiesiogiai perduoda kitos Europos Sąjungos valstybės narės kompetentingai institucijai arba šios valstybės narės centrinei institucijai, jeigu ši yra paskirta. Jeigu nėra žinoma kitos Europos Sąjungos valstybės narės kompetentinga institucija, gali būti konsultuojamasi su Europos teisminio tinklo kontaktiniais asmenimis. Europos tyrimo orderis perduodamas bet kokiu būdu, leidžiančiu pateikti rašytinį dokumentą, kai kita Europos Sąjungos valstybė narė gali nustatyti dokumentų autentiškumą.
2. Neatidėliotinais atvejais Europos tyrimo orderis kitai Europos Sąjungos valstybei narei gali būti siunčiamas per Lietuvos Respublikos generalinės prokuratūros prokurorą – Lietuvos nacionalinį narį Eurojuste (Lietuvos nacionalinio nario Eurojuste pavaduotoją).
>>> 3. Jeigu siekiant papildyti ar pakeisti ankstesnį Europos tyrimo orderį buvo išduotas naujas Europos tyrimo orderis, jį tiesiogiai kitos Europos Sąjungos valstybės narės kompetentingai institucijai gali perduoti ir pareigūnai, kurie šio įstatymo [[59 straipsnio 8 dalyje]] nurodytais atvejais dalyvauja atliekant proceso veiksmus kitos Europos Sąjungos valstybės narės teritorijoje.
4. Jeigu Europos tyrimo orderis išduotas siekiant perimti elektroninių ryšių tinklais perduodamą informaciją kitoje Europos Sąjungos valstybėje narėje, kurios techninė pagalba yra reikalinga, ir galimybę suteikti visą būtiną techninę pagalbą tam pačiam elektroninių ryšių tinklais perduodamos informacijos perėmimui turi daugiau negu viena Europos Sąjungos valstybė narė, toks Europos tyrimo orderis gali būti siunčiamas tik vienai Europos Sąjungos valstybei narei. Pirmenybė visada teikiama tai Europos Sąjungos valstybei narei, kurioje yra arba bus informacijos perėmimo subjektas.
5. Europos tyrimo orderį išdavusi institucija visais su Europos tyrimo orderio vykdymu susijusiais klausimais su kitos Europos Sąjungos valstybės narės kompetentinga institucija arba centrine institucija susižino tiesiogiai.

Cited law (Lietuvos Respublikos įstatymas dėl Europos Sąjungos valstybių narių sprendimų baudžiamosiose bylose tarpusavio pripažini), 59 straipsnis today:
59 straipsnis. Europos tyrimo orderio išdavimas
1. Europos tyrimo orderis gali būti išduotas, kai reikia gauti įrodymus, kuriuos turi kitos Europos Sąjungos valstybės narės kompetentinga institucija, arba kai yra pagrindas manyti, kad įrodymai yra ar gali būti kitoje Europos Sąjungos valstybėje narėje, ir reikia atlikti Lietuvos Respublikos baudžiamojo proceso kodekso 97 straipsnyje, Lietuvos Respublikos baudžiamojo proceso kodekso XII, XIV ir XXI skyriuose ir šiame šio įstatymo skyriuje numatytus veiksmus.
2. Europos tyrimo orderį išduoda:
1) bylos nagrinėjimo teisme metu – bylą nagrinėjantis teismas (toliau šiame skyriuje – teismas);
2) ikiteisminio tyrimo metu – apygardos prokuratūra, kai Europos tyrimo orderis išduodamas apygardos prokuratūrai atliekant ikiteisminį tyrimą arba gavus ikiteisminio tyrimo įstaigos, kurios atliekamam ikiteisminiam tyrimui vadovauja apygardos prokuratūra, prašymą;
3) Lietuvos Respublikos generalinė prokuratūra, kai Europos tyrimo orderis išduodamas Lietuvos Respublikos generalinei prokuratūrai atliekant ikiteisminį tyrimą arba gavus ikiteisminio tyrimo įstaigos, kurios atliekamam ikiteisminiam tyrimui vadovauja Lietuvos Respublikos generalinė prokuratūra, prašymą, arba gavus ikiteisminiam tyrimui vadovaujančio prokuroro arba teismo prašymą tuo atveju, kai reikia laikinai perduoti suimtą arba su laisvės atėmimu susijusią bausmę atliekantį asmenį iš Lietuvos Respublikos arba į Lietuvos Respubliką;
4) Europos deleguotasis prokuroras – atliekant ikiteisminį tyrimą, kai kompetentinga institucija paskirta Europos prokuratūra.
3. Lietuvos Respublikos generalinei prokuratūrai ir apygardos prokuratūrai pateikiamas motyvuotas prašymas išduoti Europos tyrimo orderį ir prie jo pridedami:
1) Europos tyrimo orderio projektas;
2) ikiteisminio tyrimo pareigūno ar ikiteisminiam tyrimui vadovaujančio prokuroro nutarimo arba ikiteisminio tyrimo teisėjo ar teismo nutarties nuorašas, kai procesinė prievartos priemonė ar kitas proceso veiksmas gali būti atliekami tik priėmus nutarimą ar nutartį.
4. Jeigu Europos tyrimo orderiui išduoti trūksta informacijos, prokuratūra, gavusi šio straipsnio 2 dalies 2 ar 3 punkte nurodytą prašymą išduoti Europos tyrimo orderį, kreipiasi į prašymą pateikusią instituciją, kad ši per nurodytą terminą pateiktų trūkstamą informaciją ir prireikus papildytų Europos tyrimo orderio projektą. Jeigu per nurodytą terminą negaunama trūkstama informacija, prašymas išduoti Europos tyrimo orderį grąžinamas jį pateikusiai institucijai.
5. Teismas arba prokuroras, spręsdamas dėl Europos tyrimo orderio išdavimo, įvertina, ar Europos tyrimo orderio išdavimas atitinka proporcingumo principą atsižvelgiant į padarytos nusikalstamos veikos pavojingumo pobūdį ir laipsnį.
6. Europos tyrimo orderis išduodamas užpildžius Lietuvos Respublikos teisingumo ministro tvirtinamą pavyzdinę Europos tyrimo orderio formą. Europos tyrimo orderis, išduodamas gavus šio straipsnio 2 dalies 2 ar 3 punkte nurodytą prašymą, turi būti išduotas ne vėliau kaip per dešimt darbo dienų nuo visos Europos tyrimo orderiui išduoti reikalingos informacijos gavimo. Europos tyrimo orderis turi būti išverstas į kitos Europos Sąjungos valstybės narės valstybinę kalbą arba į kitą kalbą, jeigu ši valstybė narė yra nurodžiusi, kad ji pripažins vertimą į vieną ar daugiau kitų Europos Sąjungos valstybių narių oficialiųjų kalbų. Europos tyrimo orderio vertimo laikas neįskaitomas į šioje dalyje nurodytą terminą.
7. Teisėjas, prokuroras ir ikiteisminio tyrimo pareigūnas kitos Europos Sąjungos valstybės narės kompetentingos institucijos sutikimu gali dalyvauti atliekant Europos tyrimo orderyje nurodytus proceso veiksmus kitos Europos Sąjungos valstybės narės teritorijoje.

### 9e19e0d1dc4c
Tool says: the cited place does not exist in the same law.
Details: „59 straipsnio 8 dalyje“ → Lietuvos Respublikos įstatymas dėl Europos Sąjungos valstybių narių sprendimų baudžiamosiose bylose tarpusavio 59 str. 8 d.
Reference: „59 straipsnio 8 dalyje“ at 60 str. 3 d.

---

## Lietuvos Respublikos bibliotekų įstatymas
Citing article, whole:
3 straipsnis. Bibliotekų veiklos reglamentavimas
1. Bibliotekos vadovaujasi Lietuvos Respublikos Konstitucija, Civiliniu kodeksu, Lietuvos Respublikos tarptautinėmis sutartimis, šiuo ir kitais įstatymais, steigimo dokumentais bei kitais teisės aktais.
>>> 2. Apie šio įstatymo 7 straipsnio 1 dalies 3 punkte ir [[3 dalies 2, 3, 4 ir 5 punktuose]] nurodytų bibliotekų steigimą, pertvarkymą ir pasibaigimą, filialo ar struktūrinio teritorinio padalinio steigimą arba veiklos nutraukimą bibliotekos savininko teises ir pareigas įgyvendinanti arba valstybės ar savivaldybės, kaip viešosios įstaigos dalininkės (savininkės), turtines ir neturtines teises įgyvendinanti institucija ar jos valdymo organas informuoja Lietuvos Respublikos kultūros ministeriją (toliau – Kultūros ministerija).

Cited law (Lietuvos Respublikos bibliotekų įstatymas), 7 straipsnis today:
7 straipsnis. Bibliotekų sistema
1. Lietuvos bibliotekų sistemą sudaro:
1) Lietuvos nacionalinė biblioteka;
2) apskričių viešosios bibliotekos;
3) savivaldybių viešosios bibliotekos;
4) mokslo ir studijų institucijų bibliotekos;
5) mokyklų (išskyrus aukštąsias) bibliotekos;
6) specialiosios bibliotekos;
7) kitos bibliotekos.
2. Bibliotekos, kuriose sukauptas rašto ir kultūros paveldas, turi išskirtinę reikšmę mokslui, švietimui, kultūrai ir šalies ūkiui, yra valstybinės reikšmės bibliotekos. Pagal savininko teises ir pareigas įgyvendinančios institucijos patvirtintus nuostatus šios bibliotekos atlieka atitinkamos srities bibliotekų veiklos koordinavimo ir metodinės pagalbos funkcijas ir vykdo kultūrinės plėtros per mokslinius tyrimus veiklą. Valstybinės reikšmės bibliotekos statusas suteikiamas ir atšaukiamas šiuo įstatymu.
3. Valstybinės reikšmės bibliotekos yra:
1) Lietuvos audiosensorinė biblioteka;
2) Lietuvos medicinos biblioteka;
3) Lietuvos mokslų akademijos biblioteka;
4) Neteko galios nuo 2018-01-01
5) Vilniaus universiteto biblioteka.

### 0187a15a180c
Tool says: the cited place of the same law has been repealed.
Details: „3 dalies 2, 3, 4 ir 5 punktuose“ → Lietuvos Respublikos bibliotekų įstatymas 7 str. 3 d. 4 p.
Reference: „3 dalies 2, 3, 4 ir 5 punktuose“ at 3 str. 2 d.

---

## Lietuvos Respublikos valstybės garantuojamos teisinės pagalbos įstatymas
Citing article, long: the part in question whole, the rest shortened:
18 straipsnis. Antrinės teisinės pagalbos teikimo tvarka
1. Norintis gauti antrinę teisinę pagalbą asmuo pateikia tarnybai prašymą suteikti antrinę teisinę pagalbą, jo reikalavimą pagrindžiančius dokumentus, jo teisę gauti antr […]
2. Sprendimus dėl antrinės teisinės pagalbos teikimo priima tarnyba ne vėliau kaip per 7 darbo dienas nuo šio straipsnio 1 dalyje nurodytų dokumentų ir šio įstatymo 11 st […]
3. Neteko galios nuo 2015-07-01
4. Sprendime dėl antrinės teisinės pagalbos teikimo turi būti nurodyta:
1) sprendimo priėmimo data ir vieta;
2) sprendimą priėmusio asmens vardas, pavardė;
3) sprendimą priėmusios institucijos pavadinimas;
4) pareiškėjo vardas, pavardė;
5) teisinės pagalbos turinys – kokios teisinės pagalbos prašoma, teikiamos antrinės teisinės pagalbos apimtis, advokato teisės;
6) antrinės teisinės pagalbos suteikimo arba atsisakymo ją teikti pagrindai;
7) atitiktis turto ir pajamų lygiui, kai antrinė teisinė pagalba pareiškėjui teikiama šio įstatymo 11 straipsnio 2 dalies 1 punkte ir 12 straipsnio 7 punkte nurodytiems p […]
8) valstybės garantuojama ir apmokama antrinės teisinės pagalbos išlaidų dalis;
9) kai priimamas sprendimas suteikti antrinę teisinę pagalbą, – teikti antrinę teisinę pagalbą skiriamo advokato vardas, pavardė, adresas, telefono numeris, priėmimo laik […]
10) sprendimo galiojimo laikas, kai asmuo turi teisę į antrinę teisinę pagalbą pagal šio įstatymo 11 straipsnio 2 dalies 1 punktą ir 12 straipsnio 4 punktą;
11) sprendimo apskundimo tvarka ir terminas;
12) informacija apie ginčo sprendimo mediacijos būdu galimybes ir kita, tarnybos nuomone, reikšminga informacija.
5. Tarnyba, parinkdama advokatą, atsižvelgia į pareiškėjo siūlymą dėl konkretaus advokato paskyrimo, pareiškėjo gyvenamąją vietą, advokato darbo vietą, advokato darbo krū […]
6. Jeigu kartu su prašymu suteikti antrinę teisinę pagalbą buvo gautas šio įstatymo 17 straipsnio 5 dalyje nurodytas sutikimas, priimant sprendimą teikti antrinę teisinę  […]
7. Sprendimas suteikti antrinę teisinę pagalbą yra pavedimas advokatui teikti antrinę teisinę pagalbą ir advokato įgaliojimus patvirtinantis dokumentas. Pareiškėjo rašyti […]
8. Antrinę teisinę pagalbą visose proceso ikiteisminėse (neteisminėse) ir teisminėse stadijose paprastai teikia vienas (tas pats) advokatas. Tarnybos sprendimu antrinę te […]
>>> 9. Kai teikiama antrinė teisinė pagalba trunka ilgiau kaip metus, tarnyba, gavusi šio įstatymo [[4 straipsnio 4 dalyje]] nurodytą pareiškėjo deklaraciją antrinei teisinei pagalbai gauti, kasmet patikrina, ar asmuo, remiantis pateikta deklaracija antrinei teisinei pagalbai gauti, turi teisę gauti antrinę teisinę pagalbą pagal šį įstatymą, ir per šio straipsnio 2 dalyje nustatytus terminus priima naują sprendimą dėl antrinės teisinės pagalbos teikimo.
10. Antrinę teisinę pagalbą teikiantys advokatai ne vėliau kaip likus mėnesiui iki metų, praėjusių nuo sprendimo suteikti antrinę teisinę pagalbą priėmimo dienos, pabaigo […]
11. Antrinę teisinę pagalbą teikiantys advokatai privalo bendrauti su pareiškėjais šiems suprantama kalba, o jei tai neįmanoma, turi būti užtikrintas jų bendravimo vertim […]
12. Neteko galios nuo 2024-01-01
13. Neteko galios nuo 2024-01-01
14. Tarnyba turi teisę iš valstybės ir savivaldybių institucijų, taip pat valstybės registrų, kitų valstybės informacinių sistemų, kitų fizinių ar juridinių asmenų gauti  […]
15. Antrinės teisinės pagalbos organizavimui ir teikimui gali būti naudojamos informacinės technologijos, sudarančios valstybės garantuojamos teisinės pagalbos informacin […]

Cited law (Lietuvos Respublikos valstybės garantuojamos teisinės pagalbos įstatymas), 4 straipsnis today:
4 straipsnis. Pareiškėjų pareigos
¶1 Pareiškėjas privalo:
1) bendradarbiauti su institucijomis, priimančiomis sprendimus dėl valstybės garantuojamos teisinės pagalbos teikimo, taip pat su asmenimis, teikiančiais valstybės garantuojamą teisinę pagalbą;
2) teikti valstybės garantuojamai teisinei pagalbai gauti reikalingą išsamią ir teisingą informaciją;
3) nedelsdamas pranešti institucijoms, priimančioms sprendimus dėl valstybės garantuojamos teisinės pagalbos teikimo, ar teismui apie pasikeitusias aplinkybes, turinčias įtakos jo teisei gauti valstybės garantuojamą teisinę pagalbą;
4) kai antrinė teisinė pagalba teikiama ilgiau kaip metus, kasmet nuo sprendimo suteikti antrinę teisinę pagalbą priėmimo dienos pateikti šį sprendimą priėmusiai institucijai teisingumo ministro nustatytos formos metinę asmens pajamų ir asmens (šeimos) turto deklaraciją antrinei teisinei pagalbai gauti (toliau – deklaracija antrinei teisinei pagalbai gauti). Ši deklaracija turi būti pateikta iki sprendime suteikti antrinę teisinę pagalbą nurodytos datos, bet ne vėliau kaip per mėnesį nuo sprendimo galiojimo laiko pabaigos dienos;
5) laikydamasis šio ir kitų įstatymų nustatytų terminų ir tvarkos, apmokėti nustatytą antrinės teisinės pagalbos išlaidų dalį.
¶2 ANTRASIS SKIRSNIS
¶3 VALSTYBĖS GARANTUOJAMOS TEISINĖS PAGALBOS VALDYMAS

### 83a4c26696cc
Tool says: the cited place does not exist in the same law.
Details: „4 straipsnio 4 dalyje“ → Lietuvos Respublikos valstybės garantuojamos teisinės pagalbos įstatymas 4 str. 4 d.
Reference: „4 straipsnio 4 dalyje“ at 18 str. 9 d.

---

## Dėl amnestijos
Citing article, whole:
6 straipsnis.
¶1 Amnestija netaikoma:
1) asmenims, nuteistiems pagal Lietuvos Respublikos įstatymą „Dėl atsakomybės už Lietuvos gyventojų genocidą“;
2) asmenims, kuriems buvo taikytas 1990 m. gegužės 8 d. Lietuvos Respublikos įstatymas „Dėl amnestijos atstačius nepriklausomą Lietuvos valstybę“ arba 1993 m. birželio 15 d. Lietuvos Respublikos įstatymas „Dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos priėmimą“, arba suteikta malonė;
3) asmenims, kuriems mirties bausmė pakeista laisvės atėmimu iki gyvos galvos, ir asmenims, padariusiems kelis nusikaltimus, jeigu bent dėl vieno iš tų nusikaltimų įstatymas amnestijos nenumato;
4) asmenims, kurie, neatlikę viso teismo paskirtojo bausmės laiko, buvo anksčiau atleisti lygtinai nuo bausmės prieš terminą arba lygtinai paleisti iš laisvės atėmimo vietų ir vėl padarė tyčinį nusikaltimą paskutiniosios neatliktosios bausmės dalies metu;
>>> 5) asmenims, nuteistiems už valstybės išdavimą (Baudžiamojo kodekso 62 straipsnis); šnipinėjimą (Baudžiamojo kodekso 63 straipsnis); kėsinimąsi į Lietuvos Respublikos Prezidento, Seimo nario, Ministro Pirmininko, ministro arba kito pareigūno gyvybę (Baudžiamojo kodekso 64 straipsnis); kėsinimąsi į užsienio valstybės atstovo gyvybę (Baudžiamojo kodekso 65 straipsnis); diversiją (Baudžiamojo kodekso 66 straipsnis); kenkimą (Baudžiamojo kodekso 67 straipsnis); viešus raginimus smurtu pažeisti Lietuvos Respublikos suverenitetą (Baudžiamojo kodekso 68 straipsnis); karo kurstymą (Baudžiamojo kodekso 69 straipsnis); antivalstybinių organizacijų kūrimą ir aktyvų dalyvavimą jų veikloje (Baudžiamojo kodekso 70 straipsnis); banditizmą (Baudžiamojo kodekso 75 straipsnis); masines riaušes (Baudžiamojo kodekso 78 straipsnis); vengimą eilinio šaukimo į tikrąją krašto apsaugos tarnybą (Baudžiamojo kodekso 79 straipsnis); tyčinį nužudymą sunkinančiomis aplinkybėmis (Baudžiamojo kodekso 105 straipsnis); išžaginimą (Baudžiamojo kodekso [[118 straipsnio 3 ir 4 dalys]]); įkaitų paėmimą (Baudžiamojo kodekso 131^1 straipsnis); kėsinimąsi į policininko ar policijos rėmėjo gyvybę (Baudžiamojo kodekso 203^1 straipsnis); nusikalstamo susivienijimo organizavimą, vadovavimą ar dalyvavimą jame (Baudžiamojo kodekso 227^1 straipsnis); asmens terorizavimą (Baudžiamojo kodekso 227^2 straipsnis); šaunamojo ginklo, šaudmenų ar sprogstamųjų medžiagų grobimą (Baudžiamojo kodekso 234^1 straipsnis); radioaktyviųjų medžiagų grobimą (Baudžiamojo kodekso 234^2 straipsnis); nusikalstamų grupių ginklavimą (Baudžiamojo kodekso 234^4 straipsnis); orlaivio nuvarymą (Baudžiamojo kodekso 249^2 straipsnis); plėšimą (Baudžiamojo kodekso 272 straipsnio 3 dalis); turto prievartavimą (Baudžiamojo kodekso [[273 straipsnis]]); sukčiavimą (Baudžiamojo kodekso 274 straipsnio 3 dalis); turto pasisavinimą arba iššvaistymą (Baudžiamojo kodekso 275 straipsnio 3 dalis); turto sunaikinimą arba sužalojimą tyčia (Baudžiamojo kodekso 278 straipsnio 2 dalis); kyšio priėmimą (Baudžiamojo kodekso 282 straipsnis); operacijų su pinigais ir vertybiniais popieriais taisyklių pažeidimą (Baudžiamojo kodekso 329 straipsnis) bei už nusikaltimus, padarytus laisvės atėmimo vietose.

### 6f6d4a0c6272
Tool says: the reference is older than the law that has this title today.
Details: „118 straipsnio 3 ir 4 dalys“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „118 straipsnio 3 ir 4 dalys“ at 6 str. 1 d. 5 p.
Register: the law that has this title today is in force since 2003-05-01.

### 3aa2ac4c8744
Tool says: the reference is older than the law that has this title today.
Details: „273 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „273 straipsnis“ at 6 str. 1 d. 5 p.
Register: the law that has this title today is in force since 2003-05-01.

---

## Lietuvos Respublikos meno kūrėjo ir meno kūrėjų organizacijų statuso įstatymas
Citing article, whole:
9 straipsnis. Duomenų apie meno kūrėjus ir meno kūrėjų organizacijas kaupimas
1. Duomenys apie meno kūrėjus ir meno kūrėjų organizacijas kaupiami meno kūrėjų ir meno kūrėjų organizacijų kompiuterizuotoje informacinėje sistemoje, kurią tvarko Vyriausybės įgaliota institucija. Duomenis, išskyrus kultūros ministro įsakymus dėl meno kūrėjo ar meno kūrėjų organizacijos statuso suteikimo, kompiuterizuotoje informacinėje sistemoje tvarkančiai Vyriausybės įgaliotai institucijai pateikia Taryba ir meno kūrėjų organizacijos.
2. Į meno kūrėjų ir meno kūrėjų organizacijų kompiuterizuotą informacinę sistemą įrašomi šie meno kūrėjo duomenys:
1) informacinės sistemos suteiktas meno kūrėjo registravimo numeris;
2) kultūros ministro įsakymo dėl meno kūrėjo statuso suteikimo data ir įsakymo registravimo numeris;
3) meno kūrėjo vardas (vardai), pavardė (pavardės);
4) meno kūrėjo asmens kodas.
3. Į meno kūrėjų ir meno kūrėjų organizacijų kompiuterizuotą informacinę sistemą įrašomi šie meno kūrėjų organizacijos duomenys:
1) informacinės sistemos suteiktas meno kūrėjų organizacijos registravimo numeris;
2) kultūros ministro įsakymo dėl meno kūrėjų organizacijos statuso suteikimo data ir įsakymo registravimo numeris;
2) įmonės kodas;
4) pavadinimas;
5) buveinė (adresas), telefonas ir, jeigu yra, faksas, elektroninis paštas;
6) meno kūrėjų organizacijos narių vardai, pavardės ir asmens kodai.
TREČIASIS SKIRSNIS
MENO KŪRĖJO IR MENO KŪRĖJŲ ORGANIZACIJŲ TEISĖS Į VALSTYBĖS PARAMĄ

### fb32bf449ca7
Tool says: two units in force carry the same number.
Details: level: point; number(s) printed twice: ['2']

---

## Lietuvos Respublikos finansinių priemonių rinkų įstatymas
Citing article, whole:
29^1 straipsnis. Subordinuotųjų tinkamų įsipareigojimų pardavimas neprofesionaliesiems klientams
1. Pardavėjas ‒ finansų maklerio įmonė, kredito įstaiga, valdymo įmonė, turinti valdymo įmonės licenciją pagal Kolektyvinio investavimo subjektų įstatymą ir (arba) Alternatyviųjų kolektyvinio investavimo subjektų valdytojų įstatymą, kurioje numatyta šios valdymo įmonės teisė teikti investicines paslaugas, taip pat kitose valstybėse narėse įsteigtos valdymo įmonės, turinčios valdymo įmonės licenciją pagal tų valstybių teisės aktus, perkeliančius 2009 m. liepos 13 d. Europos Parlamento ir Tarybos direktyvą 2009/65/EB dėl įstatymų ir kitų teisės aktų, susijusių su kolektyvinio investavimo į perleidžiamus vertybinius popierius subjektais (KIPVPS), derinimo (su visais pakeitimais), arba pagal 2011 m. birželio 8 d. Europos Parlamento ir Tarybos direktyvą 2011/61/ES dėl alternatyvaus investavimo fondų valdytojų, kuria iš dalies keičiami direktyvos 2003/41/EB ir 2009/65/EB bei reglamentai (EB) Nr. 1060/2009 ir (ES) Nr. 1095/2010, (su visais pakeitimais), kurioje (valdymo įmonės licencijoje) numatyta teisė teikti investicines paslaugas, (toliau kartu šiame straipsnyje – pardavėjas) – turi teisę parduoti neprofesionaliajam klientui Lietuvos Respublikoje įsteigtų Finansinio tvarumo įstatymo 1 straipsnio 2 dalyje nurodytų įstaigų išleistus tinkamus įsipareigojimus, tenkinančius visas Reglamento (ES) Nr. 575/2013 72a straipsnyje nurodytas sąlygas, išskyrus 72a straipsnio 1 dalies b punkte ir šio reglamento 72b straipsnio 3–5 dalyse nurodytas sąlygas, jeigu pardavėjas užtikrina, kad pirkimo metu neprofesionaliojo kliento pradinė minimali suma, investuojama į vieną ar kelias šioje dalyje nurodytas įsipareigojimų priemones, ne mažesnė kaip 10 000 eurų.
2. Pardavėjas turi teisę parduoti kitose valstybėse narėse įsteigtų Finansinio tvarumo įstatymo 1 straipsnio 2 dalyje nurodytų įstaigų išleistus šio straipsnio 1 dalyje nurodytus įsipareigojimus neprofesionaliajam klientui, jeigu tokių įsipareigojimų minimali nominalioji vertė ne mažesnė kaip 50 000 eurų.
TAR pastaba. 29^1 straipsnio redakcija, įsigaliojanti kitą darbo dieną po Lietuvos banko pranešimo Teisės aktų registro tvarkytojui, kad Lietuvos Respublikoje įsteigtų bankų ir centrinių kredito unijų, kurioms taikomas Lietuvos Respublikos finansinio tvarumo įstatymo 26 straipsnyje nurodytas reikalavimas, bendra turto vertė viršija 50 milijardų eurų, gavimo dienos:

### 2efd2ae641df
Tool says: two units in force carry the same number.
Details: level: article; number(s) printed twice: 29^1

---

## Lietuvos Respublikos žemės paėmimo visuomenės poreikiams įgyvendinant ypatingos valstybinės svarbos projektus įstatymas
Citing article, whole:
15 straipsnis. Paimto visuomenės poreikiams žemės sklypo išpirkimas
>>> 1. Kai nuo valstybės nuosavybės teisės į visuomenės poreikiams paimtą žemės sklypą įregistravimo dienos yra praėję ne daugiau kaip 10 metų ir pagal Teritorijų planavimo įstatymo nustatyta tvarka naujai parengtus arba pakeistus teritorijų planavimo dokumentus (detaliuosius ar specialiuosius planus) žemės sklypo neplanuojama naudoti reikmėms, kurioms šis žemės sklypas paimtas, Nacionalinė žemės tarnyba privalo raštu pasiūlyti žemės savininkui, iš kurio šis žemės sklypas buvo paimtas visuomenės poreikiams, išpirkti šį žemės sklypą už kainą, nustatytą atlikus individualų turto vertinimą pagal Turto ir verslo vertinimo pagrindų įstatymą.
2. Apie sutikimą išpirkti žemės sklypą buvęs žemės savininkas Nacionalinei žemės tarnybai turi pranešti per 6 mėnesius nuo pasiūlymo gavimo dienos.
3. Žemės sklypo išpirkimas įforminamas įstatymų nustatyta tvarka sudaroma žemės sklypo pirkimo–pardavimo sutartimi.
4. Kai buvęs žemės savininkas atsisako išpirkti žemės sklypą arba per nustatytą terminą nepraneša apie sutikimą išpirkti žemės sklypą, taip pat kai nuo valstybės nuosavybės teisės į visuomenės poreikiams paimtą žemės sklypą įregistravimo dienos yra praėję daugiau kaip 10 metų, žemės sklypas valdomas, naudojamas ir juo disponuojama įstatymų nustatyta tvarka, netaikant šio įstatymo 14 straipsnyje nustatytų apribojimų.
V SKYRIUS
PRANEŠIMŲ IR INFORMACIJOS SIUNTIMO, DOKUMENTŲ PASIRAŠYMO TVARKA

### 86a52fddb25c
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2026-05-01: Lietuvos Respublikos turto ir verslo vertinimo pagrindų įstatymas
Register: the cited law is not in force since 2026-05-01.

---

## Lietuvos Respublikos patentų įstatymas
Citing article, whole:
48 straipsnis. Priverstinė abipusė licencija, kai išradimas susijęs su saugoma augalo veisle
1. Jeigu selekcininkas negali gauti augalo veislės teisinės apsaugos ar ja pasinaudoti nepažeisdamas ankstesnio patento saugomų išimtinių teisių, jis už atlyginimą gali prašyti priverstinės licencijos dėl neišimtinės teisės naudotis patento saugomu išradimu tiek, kiek tokia licencija reikalinga norint pasinaudoti saugoma augalo veisle. Išdavus tokią licenciją, patento savininkas normaliomis sąlygomis turi teisę gauti abipusę licenciją naudoti apsaugotą veislę.
2. Jeigu biotechnologinio išradimo patento savininkas negali išradimu naudotis nepažeisdamas ankstesnės augalo veislės teisinės apsaugos, jis už atlyginimą gali prašyti priverstinės licencijos dėl neišimtinės teisės naudotis saugoma augalo veisle. Išdavus tokią licenciją, augalo veislės teisinės apsaugos savininkas normaliomis sąlygomis turi teisę gauti abipusę licenciją naudoti patentuotą išradimą.
3. Pareiškėjai, siekdami gauti šio straipsnio 1 ir 2 dalyse nurodytas licencijas, privalo įrodyti, kad:
1) jie kreipėsi į biotechnologinio išradimo patento ar augalo veislės teisinės apsaugos savininką norėdami gauti sutartinę licenciją, bet jos negavo;
2) augalo veislė ar biotechnologinis išradimas, palyginti su patentuotu išradimu ar saugoma augalo veisle, reiškia didelę techninę pažangą ir turi svarią ekonominę reikšmę.
4. Sprendimą dėl šio straipsnio 1 ir 2 dalyse nurodytų priverstinių licencijų išdavimo, atlyginimo dydžio, kitų priverstinės licencijos sąlygų ir apimties priima teismas. Jeigu priverstinės licencijos išdavimo sąlygos pasikeičia ar išnyksta, biotechnologinio išradimo patento ar augalo veislės teisinės apsaugos savininko prašymu teismas gali panaikinti priverstinę licenciją arba pakeisti jos sąlygas.
5. Saugomų augalų veislių sąrašą ir Lietuvos Respublikos patentų registrą tvarkančios įstaigos yra atsakingos už šio straipsnio 1 ir 2 dalyse nurodytų priverstinių licencijų registravimą teisės aktų nustatyta tvarka.
>>> 6. Kai augalo veislės licenciją gali išduoti tik Bendrijos augalų veislių tarnyba, taikomos 1994 m. liepos 27 d. Tarybos reglamento (EB) Nr. 2100/94 dėl augalų veislių teisinės apsaugos Bendrijoje 29 straipsnio nuostatos.

### x0bd6f706dfc
Tool says: the number of a cited EU act is written the wrong way.
Details: cituojamo akto data ar numeris nesutampa | cited: 1994-07-27, number: 2100/94, number_year: 2100
