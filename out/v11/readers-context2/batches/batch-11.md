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
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos įmonių, priklausančių finansų konglomeratui, papildomos priežiūros įstatymas; būsena – galioja; priimtas 2004-07-15; įsigaliojo 2004-08-11; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2C94E75C224B). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos bankų įstatymas

---

## Lietuvos Respublikos akcinių bendrovių įstatymas
Citing article, whole:
11 straipsnis. Bendrovės likvidavimas
1. Bendrovės likvidavimo pagrindas gali būti:
1) pasibaigęs įstatuose nurodytas bendrovės veiklos terminas;
>>> 2) teismo ar kreditorių susirinkimo sprendimas likviduoti bankrutavusią bendrovę. Šiuo atveju bendrovė likviduojama Įmonių bankroto įstatymo nustatyta tvarka;
3) teismo sprendimas likviduoti bendrovę už Lietuvos Respublikos įstatymų nustatytus teisės pažeidimus;
4) visuotinio akcininkų susirinkimo nutarimas (jeigu bendrovei nekeliama bankroto byla).
2. Institucija ar valdymo organas, šio įstatymo nustatyta tvarka nutarę likviduoti bendrovę, skiria, atšaukia ar pakeičia jos likvidatorių (likviduojamos bendrovės administratorių). Jei bendrovė likviduojama šio įstatymo nustatyta tvarka, nuo likvidatoriaus paskyrimo dienos bendrovės valdymo organai, išskyrus visuotinį akcininkų susirinkimą, netenka įgaliojimų valdyti bendrovę. Visuotinį akcininkų susirinkimą turi teisę sušaukti likvidatorius, teismas ar daugiau kaip 1/2 visų balsų turintys akcininkai šio įstatymo 21 straipsnyje nustatyta tvarka.
3. Likvidatorius Įmonių rejestro įstatymo nustatyta tvarka praneša bendrovę registravusiam rejestro tvarkytojui apie bendrovės statuso pasikeitimą ir duomenis apie likvidatorių. Bendrovei įgijus likviduojamos įmonės statusą, prieš jos pavadinimą rašomas žodis „likviduojama“.
4. Likviduojama bendrovė gali sudaryti tik tuos sandorius, kurie susiję su jos likvidavimu, taip pat kitus, kurie numatyti likvidavimo nutarime.
5. Apie bendrovės likvidavimą viešai skelbiama tris kartus su ne mažesniais kaip 2 mėnesių intervalais arba kiekvienam akcininkui ir kreditoriui pranešama raštu.
6. Bendrovės turtas gali būti dalijamas akcininkams tik praėjus 2 mėnesiams nuo tos dienos, kai trečią kartą buvo viešai paskelbta apie bendrovės likvidavimą arba pranešta visiems akcininkams ir kreditoriams.
7. Jeigu kyla ginčų dėl bendrovės skolų mokėjimo, bendrovės turtas negali būti dalijamas akcininkams, kol teismas neišspręs šio ginčo ir nebus atsiskaityta su kreditoriais. Ginčai dėl bendrovės užstatyto turto nagrinėjami Lietuvos Respublikos hipotekos įstatymo nustatyta tvarka.
8. Sumokėjus mokesčius į biudžetą, įskaitant nesumokėtas į valstybinio socialinio draudimo fondo biudžetą, taip pat mokesčio administratoriaus pareigūnų ir kitų valstybės institucijų priskaičiuotas sumas, tarp jų baudas ir delspinigius, iki likviduojamos įmonės išregistravimo įstatymų nustatyta tvarka, atsiskaičius su kreditoriais ir darbuotojais, likęs likviduotos bendrovės turtas akcininkams padalijamas proporcingai jiems nuosavybės teise priklausančių akcijų nominaliai vertei. Analogiškai dalijamas ir vėliau išaiškėjęs bendrovės turtas. Jei bendrovės akcijos suteikia skirtingas teises, tai turto dalybose į tas teises turi būti atsižvelgta.
9. Priėmus sprendimą likviduoti bendrovę ir jos likvidatoriui atsiskaičius bent su vienu akcininku (paskyrus ir perdavus akcininkui likusio bendrovės turto dalį), likviduojamos bendrovės visuotinis akcininkų susirinkimas netenka teisės keisti likviduojamos įmonės statuso.

### 0433d39cd307
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2020-01-01: Lietuvos Respublikos įmonių bankroto įstatymas
Register: the cited law is not in force since 2020-01-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos įmonių bankroto įstatymas; būsena – negalioja; priimtas 2001-03-20; įsigaliojo 2001-07-01; nebegalioja nuo 2020-01-01 (https://e-tar.lt/portal/lt/legalAct/TAR.0808D5C392B2). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos akcinių bendrovių įstatymas

---

## Lietuvos Respublikos laisvės gynėjo teisinio statuso įstatymas
Citing article, whole:
>>> Lietuvos Respublikos Aukščiausioji Taryba 1991 m. sausio 12 d. nutarimu Nr. I-934 „Dėl priemonių Lietuvos Respublikai ginti“ pažymi, kad „nep

### xfa9d5419a4a
Tool says: the date or number of a cited act does not agree with the register.
Details: cituojamo akto data ar numeris nesutampa | cited: 1991-01-12, register: ['1995-06-08'], number: I-934
Adopted / register number of the citing law: Lietuvos Respublikos laisvės gynėjo teisinio statuso įstatymas

### x775c7e34c01
Tool says: the date or number of a cited act does not agree with the register.
Details: cituojamo akto data ar numeris nesutampa | cited: 1991-01-12, register: ['1995-06-08'], number: I-934
Adopted / register number of the citing law: Lietuvos Respublikos laisvės gynėjo teisinio statuso įstatymas

---

## Lietuvos Respublikos bankų įstatymas
Citing article, whole:
85^1 straipsnis. Banko administratorius
1. Banko administratorių pateikdama pareiškimą dėl bankroto bylos iškėlimo bankui arba teismo prašymu siūlo teismui pertvarkymo institucija.
>>> 2. Banko administratorius atrenkamas pertvarkymo institucijos nustatyta tvarka, vertinant jo kvalifikaciją (išsilavinimo lygį ir pobūdį, ryšį su konkretaus banko veiklos pobūdžiu, žinias apie finansų rinkas, kredito įstaigos apskaitos ir valdymo ypatumus), profesinės veiklos ar darbo patirtį, taip pat ir kredito įstaigų bankroto procesų vykdymo ar panašaus pobūdžio darbo patirtį, gebėjimą užtikrinti sklandžią banko bankroto administravimo eigą (planuojamus pasitelkti konkrečiame bankroto procese darbuotojus, padėjėjus, paslaugų teikėjus ir kitus išteklius), nepriekaištingą reputaciją ir nešališkumą, kaip tai apibrėžta Juridinių asmenų nemokumo įstatyme, jam galiojančias poveikio priemones, atsižvelgiant į banko turtą, veiklos mastą ir sudėtingumą.
3. Teismas paskiria pertvarkymo institucijos pasiūlytą administratorių banko administratoriumi, jeigu jis vadovaujantis Juridinių asmenų nemokumo įstatymu gali būti paskirtas nemokumo administratoriumi ir teismui kartu su prašymu paskirti banko administratorių yra pateiktas sutikimas – deklaracija, kurio turiniui mutatis mutandis taikomi Juridinių asmenų nemokumo įstatyme nustatyti reikalavimai.
4. Teismo nutartis paskirti banko administratorių gali būti skundžiama teismui Lietuvos Respublikos civilinio proceso kodekso nustatyta tvarka.
5. Banko administratorius pirmajam kreditorių susirinkimui pateikia banko bankroto proceso planą, kuriame turi būti nurodyta:
1) numatoma banko bankroto proceso trukmė;
2) vykdant banko bankroto procesą siekiami pajamų, išlaidų, kreditorių reikalavimų dengimo rodikliai;
3) numatomos pajamos iš banko turto realizavimo ir turto realizavimo terminai;
4) banko teisminių ginčų prognozė (teisminių ginčų pabaigos terminai, teisminių ginčų sąnaudų ir naudos analizė);
5) banko bankroto procesui administruoti reikalingų išteklių (žmogiškųjų, materialinių, finansinių) prognozė;
6) kita, banko administratoriaus nuomone, svarbi informacija.
6. Banko administratorius teikia kreditorių susirinkimui ar kreditorių komitetui banko bankroto proceso plano įgyvendinimo ataskaitas kreditorių susirinkimo ar kreditorių komiteto nustatyta tvarka.
7. Banko bankroto proceso administravimo išlaidas sudaro visos bankroto proceso metu patiriamos išlaidos (išskyrus banko ūkinės komercinės veiklos išlaidas):
1) atlygis banko administratoriui;
2) su darbo santykiais susijusios išmokos banko darbuotojams (įskaitant mokesčius, apskaičiuojamus nuo susijusių su darbo santykiais išmokų), kurie dalyvauja administruojant bankroto procesą, išskyrus darbuotojus, dalyvaujančius banko ūkinėje komercinėje veikloje;
3) banko audito, turto įvertinimo atlikimo, teisinių ir kitų kreditorių susirinkimo patvirtintų ekspertų ar specialistų paslaugų išlaidos;
4) turto išieškojimo, saugojimo, pardavimo, perdavimo išlaidos;
5) banko dokumentų sutvarkymo ir saugotinų banko dokumentų perdavimo archyvui išlaidos;
6) bylinėjimosi išlaidos, kurias patiria bankas ir kurias bankas turi atlyginti kitiems byloje dalyvaujantiems asmenims;
7) organizacinės ir kitos kreditorių susirinkimo ar kreditorių komiteto patvirtintos išlaidos, būtinos bankroto procesui administruoti.
8. Banko bankroto proceso administravimo išlaidos, įskaitant ir atlygį banko administratoriui, nustatomos ir apmokamos kreditorių susirinkimo ar kreditorių komiteto nustatyta tvarka. Banko bankroto proceso administravimo išlaidų sąmata tvirtinama Juridinių asmenų nemokumo įstatyme nustatyta tvarka.
9. Banko administratoriaus minimali profesinės civilinės atsakomybės privalomojo draudimo suma yra 300 000 eurų vienam draudžiamajam įvykiui ir 1 000 000 eurų visiems draudžiamiesiems įvykiams per metus. Dėl draudžiamojo įvykio išmokėjus draudimo išmoką ir sumažėjus draudimo sumai, banko administratorius privalo per vieną mėnesį apsidrausti profesinę civilinę atsakomybę, kad būtų atkurta privalomoji minimali draudimo suma.

### 59582c2a3700
Tool says: a term is said to be defined in a law that does not define it.
Details: Sąvoka „eigą nepriekaištingą reputaciją ir nešališkumą“ apibrėžiama pagal  juridinių asmenų nemokumo įstatymas, bet tarp ten apibrėžtų sąvokų tokios nerasta
Every line of the cited law that uses the term in a defining sentence: 1. Fizinis asmuo nelaikomas nepriekaištingos reputacijos, jeigu: | 2. Juridinis asmuo nelaikomas nepriekaištingos reputacijos, jeigu:
Adopted / register number of the citing law: Lietuvos Respublikos bankų įstatymas

---

## Lietuvos Respublikos žemės ūkio bendrovių įstatymas
Citing article, whole:
30 straipsnis. Bendrovės likvidavimas
1. Bendrovė gali būti likviduojama Lietuvos Respublikos civilinio kodekso 2.106 straipsnyje nustatytais pagrindais.
2. Bendrovės likvidavimo tvarką nustato šis ir kiti Lietuvos Respublikos įstatymai bei bendrovės įstatai. Kai sprendimą likviduoti bendrovę priima juridinių asmenų registro tvarkytojas, bendrovė likviduojama taikant Civilinio kodekso nuostatas, reglamentuojančias juridinio asmens likvidavimą juridinių asmenų registro tvarkytojo iniciatyva.
3. Bendrovės likvidavimo procedūras vykdo likvidacinė komisija ir jos pirmininkas, išskyrus atvejus, kai sprendimą likviduoti bendrovę priima juridinių asmenų registro tvarkytojas. Jeigu bendrovė likviduojama teismo arba kreditorių susirinkimo nutarimu, tai likvidacinė komisija skiriama šių institucijų sprendimu. Jeigu bendrovė likviduojama pasibaigus nustatytam bendrovės veiklos terminui arba bendrovės narių susirinkimo nutarimu, tai likvidacinės komisijos funkcijas atlieka bendrovės valdyba (administracija). Narių susirinkimas turi teisę savo nuožiūra išrinkti iš bendrovės narių kitus likvidacinės komisijos narius.
4. Paskyrus likvidacinę komisiją, bendrovė įgyja likviduojamos bendrovės statusą. Tokiu atveju prieš bendrovės pavadinimą rašomas žodis „likviduojama“. Valdyba (administracija) netenka savo įgaliojimų, jos funkcijas perima likvidacinė komisija.
5. Narių susirinkimas, priėmęs nutarimą likviduoti bendrovę, tvirtina bendrovės nuosavybės paskirstymo, bendrovės turto pardavimo tvarką bei sąlygas, nustato bendrovės likvidavimo terminus ir įpareigoja vieną iš likvidacinės komisijos narių organizuoti ir kontroliuoti pajamų bei sąnaudų apskaitą arba pasamdyti tam tikslui kvalifikuotą asmenį ar tokių paslaugų įmonę.
6. Likvidacinė komisija:
1) inventorizuoja materialines, finansines vertybes, jeigu reikia, perkainoja turtą ir surašo jo priėmimo aktą, sudaro likvidavimo laikotarpio pradžios ir pabaigos bendrovės likvidavimo balansus;
2) nustatyta tvarka paskelbia apie bendrovės likvidavimą;
3) atstovauja likviduojamai bendrovei teisme, taip pat esant santykiams su trečiaisiais asmenimis;
4) sudaro bendrovės kreditorių ir debitorių sąrašus, tenkina kreditorių reikalavimus, išieško debitorių įsiskolinimus;
5) nutraukia darbo sutartis su bendrovės darbuotojais ir su jais atsiskaito;
6) organizuoja bendrovės turto apsaugą;
7) užbaigia gamybinę ir komercinę veiklą, baigia vykdyti prievoles, įskaitant mokesčius į biudžetą ir valstybinio socialinio draudimo bei privalomojo sveikatos draudimo įmokas;
8) esant ginčytinų prievolių, iš bendrovės turto išskiria atitinkamą sumą joms vykdyti ir įmoka į notariato depozito sąskaitą;
9) likvidavimo laikotarpiu sudaro bendrovės buhalterinius balansus;
10) parduoda bendrovės turtą narių susirinkimo nustatyta turto pardavimo tvarka ir sąlygomis;
11) narių susirinkimo patvirtinta bendrovės nuosavybės paskirstymo tvarka padalija likusį turtą bendrovės nariams ir pajininkams, organizuoja šio turto atsiėmimą;
12) sudaro bendrovės narių ir pajininkų grupes, kuriems už pajus perduodami bendrovės statiniai;
13) tapus bendrovei nemokia, praneša apie tai kreditoriams ir iškelia bendrovei bankroto bylą;
14) įstatymų nustatyta tvarka sutvarko ir palaidoja gyventojams ir aplinkai pavojingas atliekas, organizuoja neparduotų pastatų, statinių ir įrengimų sunaikinimą, teritorijos sutvarkymą;
15) likvidavimo laikotarpiu teikia institucijai, priėmusiai sprendimą likviduoti bendrovę, jos nustatytais terminais savo veiklos ataskaitą, o baigusi likvidavimą, pateikia galutinę ataskaitą;
16) pateikia Įmonių rejestro tvarkytojui dokumentus, reikalingus likviduotą bendrovę išregistruoti iš Lietuvos Respublikos įmonių rejestro, o pradėjus veikti juridinių asmenų registrui, – Civilinio kodekso nustatyta tvarka;
>>> 17) likviduotos bendrovės dokumentus perduoda saugoti Archyvų įstatymo nustatyta tvarka;
18) atlieka kitas bendrovės narių susirinkimo bei įstatų nustatytas pareigas.

### df079068753e
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 1995-12-30: Lietuvos Respublikos archyvų įstatymas
Register: the cited law is not in force since 1995-12-30.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos archyvų įstatymas; būsena – negalioja; priimtas 1990-02-13; įsigaliojo 1990-09-01; nebegalioja nuo 1995-12-30 (https://e-tar.lt/portal/lt/legalAct/TAR.F079527298F9). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos žemės ūkio bendrovių įstatymas

---

## LIETUVOS RESPUBLIKOS POLITINIŲ ORGANIZACIJŲ ĮSTATYMAS
Citing article, long: the part in question whole, the rest shortened:
38 straipsnis. Įstatymo įsigaliojimas ir taikymas
1. 2026 m. balandžio 1 d. netenka galios šio įstatymo 8 straipsnio 9 dalis.
2. 2026 m. balandžio 1 d. netenka galios šio įstatymo 8 straipsnio 10 dalis.
3. 2026 m. balandžio 1 d. šis įstatymas papildomas 8^1 straipsniu:
„8^1 straipsnis. Politinių organizacijų narių registras
1. Politinių organizacijų narių registras – tai Politinių organizacijų narių registro informacinėje sistemoje tvarkomas duomenų apie politinių organizacijų narius rinkiny […]
2. Politinių organizacijų narių registro informacinės sistemos objektas – politinių organizacijų nariai. Šioje informacinėje sistemoje tvarkomi šie politinės organizacijo […]
3. Politinių organizacijų narių registro informacinės sistemos paskirtis – registruoti šio straipsnio 2 dalyje nurodytus objektus, rinkti, kaupti, apdoroti, sisteminti, s […]
4. Politinių organizacijų narių registro informacinės sistemos, jos duomenų ir šioje informacinėje sistemoje tvarkomų asmens duomenų valdytoja yra Teisingumo ministerija.
5. Politinių organizacijų narių registro informacinės sistemos tvarkytojas ir registro duomenų tvarkytojas paskiriami teisingumo ministro įsakymu, kuriuo tvirtinami Polit […]
6. Politinių organizacijų narių įregistravimo Politinių organizacijų narių registro informacinėje sistemoje ir išregistravimo iš jos tvarka nustatoma šios informacinės si […]
7. Asmuo tampa politinės organizacijos nariu nuo jo duomenų įregistravimo Politinių organizacijų narių registro informacinėje sistemoje dienos. Asmens narystė politinėje  […]
8. Politinei organizacijai įstatuose nustatyta tvarka priėmus sprendimą priimti asmenį į politinę organizaciją arba gavus politinės organizacijos nario prašymą nutraukti  […]
9. Politinės organizacijos narys narystę politinėje organizacijoje gali nutraukti politinės organizacijos įstatuose nustatyta tvarka arba pateikdamas prašymą Politinių or […]
10. Politinių organizacijų narių registro duomenų tvarkytojas gali atsisakyti įregistruoti Politinių organizacijų narių registro informacinės sistemos objektą tik šiais a […]
1) politinės organizacijos vadovas arba jo įgaliotas asmuo pateikė prašymą įregistruoti šios informacinės sistemos objektą arba pakeisti šio objekto duomenis neturėdamas  […]
2) pateiktas netinkamos formos prašymas;
3) pateiktame prašyme nurodyti ne visi šio straipsnio 2 dalyje nurodyti duomenys arba jie yra netikslūs ar klaidingi;
4) pateikti asmens duomenys įtraukti į kitos politinės organizacijos narių sąrašą;
5) asmuo neatitinka šio įstatymo 5 straipsnyje nustatytų reikalavimų;
6) asmuo pripažintas neveiksniu politinės veiklos srityje arba apribotas jo veiksnumas dalyvauti politinėje veikloje;
7) inicijuojamas politinės organizacijos likvidavimas arba politinė organizacija turi reorganizuojamos ar likviduojamos organizacijos teisinį statusą.
11. Atsisakymas įregistruoti Politinių organizacijų narių registro informacinės sistemos objektą, keisti jo duomenis ar išregistruoti šį objektą gali būti skundžiamas tei […]
12. Politinių organizacijų narių registro informacinėje sistemoje tvarkomi duomenys turi prima facie galią ir tvarkomi bei saugomi vadovaujantis šiuo įstatymu, Politinių  […]
13. Politinių organizacijų narių registro informacinės sistemos objektai įregistruojami Politinių organizacijų narių registro informacinėje sistemoje ir išregistruojami i […]
14. Politinių organizacijų narių registro informacinėje sistemoje tvarkomi duomenys, informacija, šiai informacinei sistemai pateikti dokumentai ir (ar) jų kopijos teikia […]
15. Žurnalistai Lietuvos Respublikos visuomenės informavimo įstatymo nustatytomis sąlygomis iš Politinių organizacijų narių registro informacinės sistemos turi teisę gaut […]
4. 2026 m. balandžio 1 d. įsigalioja tokia šio įstatymo 9 straipsnio 5 dalies redakcija:
„5. Jeigu politinėje organizacijoje ilgiau kaip 6 mėnesius yra mažiau narių, negu jai įsteigti būtinas steigėjų skaičius, ir šios politinės organizacijos suvažiavimas (su […]
5. Šio įstatymo 21 straipsnio 1 dalyje nustatytus kriterijus atitinkanti politinė partija, kuri iki šio įstatymo įsigaliojimo dienos, vadovaujantis Lietuvos Respublikos p […]
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
Respublikos Prezidentas Gitanas Nausėda
Pakeitimai:
1.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos politinių organizacijų įstatymo Nr. XIV-1415 38 straipsnio pakeitimo įstatymas
2.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos politinių organizacijų įstatymo Nr. XIV-1415 2, 4, 5, 6, 7, 8, 9, 10, 21, 23, 24, 26, 33, 35 ir 38 straipsnių pakeitimo įstatymas

### x019dad4dbc2
Tool says: a time limit had passed before the law was adopted.
Details: terminas 2022-08-31 ankstesnis už priėmimo datą 2022-09-15 | limit: 2022-08-31, adopted: 2022-09-15
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS POLITINIŲ ORGANIZACIJŲ ĮSTATYMAS

---

## Lietuvos Respublikos draudimo įstatymas
Citing article, whole:
143 straipsnis. Bankrotas
1. Draudimo ar perdraudimo įmonės bankroto procesą reglamentuoja Lietuvos Respublikos juridinių asmenų nemokumo įstatymas, jei šis įstatymas nenustato kitaip.
2. Draudimo ar perdraudimo įmonės bankroto procesas vyksta tik teismo tvarka. Pareiškimą teismui dėl bankroto bylos iškėlimo pateikia priežiūros institucija. Teismas priežiūros institucijos pareiškimą dėl bankroto bylos iškėlimo išnagrinėja per 7 dienas.
3. Jeigu Juridinių asmenų nemokumo įstatymo nustatyta tvarka pareiškimą dėl draudimo ar perdraudimo įmonės bankroto bylos iškėlimo pateikia kiti asmenys, teismas, prieš priimdamas sprendimą iškelti bankroto bylą, privalo gauti priežiūros institucijos išvadą dėl draudimo ar perdraudimo įmonės nemokumo.
4. Draudimo ar perdraudimo įmonės administratorių pateikdama pareiškimą dėl bankroto bylos iškėlimo draudimo ar perdraudimo įmonei arba teismo prašymu siūlo teismui priežiūros institucija.
>>> 5. Draudimo ar perdraudimo įmonės administratorius atrenkamas pertvarkymo institucijos nustatyta tvarka, vertinant jo kvalifikaciją (išsilavinimo lygį ir pobūdį, ryšį su draudimo ar perdraudimo įmonės veiklos pobūdžiu, žinias apie finansų rinkas, kredito įstaigos apskaitos ir valdymo ypatumus), profesinės veiklos ar darbo patirtį, taip pat ir kredito įstaigų bankroto procesų vykdymo ar panašaus pobūdžio darbo patirtį, gebėjimą užtikrinti sklandžią draudimo ar perdraudimo įmonės bankroto administravimo eigą (planuojamus pasitelkti konkrečiame bankroto procese darbuotojus, padėjėjus, paslaugų teikėjus ir kitus išteklius), nepriekaištingą reputaciją ir nešališkumą, kaip tai apibrėžta Juridinių asmenų nemokumo įstatyme, jam galiojančias poveikio priemones, atsižvelgiant į draudimo ar perdraudimo įmonės turtą, veiklos mastą ir sudėtingumą.
6. Teismas paskiria priežiūros institucijos pasiūlytą administratorių draudimo ar perdraudimo įmonės administratoriumi, jei jis vadovaujantis Juridinių asmenų nemokumo įstatymu gali būti paskirtas nemokumo administratoriumi ir teismui kartu su prašymu paskirti draudimo ar perdraudimo įmonės administratorių yra pateiktas sutikimas – deklaracija, kurio turiniui mutatis mutandis taikomi Juridinių asmenų nemokumo įstatyme nustatyti reikalavimai.
7. Teismo nutartis paskirti draudimo ar perdraudimo įmonės administratorių Lietuvos Respublikos civilinio proceso kodekso nustatyta tvarka gali būti skundžiama teismui.
8. Draudimo ar perdraudimo įmonės administratorius pirmajam kreditorių atstovų komitetui pateikia draudimo ar perdraudimo įmonės bankroto proceso planą, kuriame turi būti nurodyta:
1) numatoma draudimo ar perdraudimo įmonės bankroto proceso trukmė;
2) vykdant draudimo ar perdraudimo įmonės bankroto procesą siekiami pajamų, išlaidų, kreditorių reikalavimų dengimo rodikliai;
3) numatomos pajamos iš draudimo ar perdraudimo įmonės turto realizavimo ir turto realizavimo terminai;
4) draudimo ar perdraudimo įmonės teisminių ginčų prognozė (teisminių ginčų pabaigos terminai, teisminių ginčų kaštų ir naudos analizė);
5) draudimo ar perdraudimo įmonės bankroto procesui administruoti reikalingų išteklių (žmogiškųjų, materialinių, finansinių) prognozė;
6) kita, draudimo ar perdraudimo įmonės administratoriaus nuomone, svarbi informacija.
9. Draudimo ar perdraudimo įmonės administratorius teikia kreditorių atstovų komitetui draudimo ar perdraudimo įmonės bankroto proceso plano įgyvendinimo ataskaitas kreditorių atstovų komiteto nustatyta tvarka.
10. Draudimo ar perdraudimo įmonės bankroto proceso administravimo išlaidas sudaro visos bankroto proceso metu patiriamos išlaidos (išskyrus draudimo ar perdraudimo įmonės ūkinės komercinės veiklos išlaidas):
1) atlygis draudimo ar perdraudimo įmonės administratoriui;
2) su darbo santykiais susijusios išmokos draudimo ar perdraudimo įmonės darbuotojams (įskaitant mokesčius, apskaičiuojamus nuo susijusių su darbo santykiais išmokų), kurie dalyvauja administruojant bankroto procesą, išskyrus darbuotojus, dalyvaujančius draudimo ar perdraudimo įmonės ūkinėje komercinėje veikloje;
3) draudimo ar perdraudimo įmonės audito, turto įvertinimo atlikimo, teisinių ir kitų kreditorių atstovų komiteto patvirtintų ekspertų ar specialistų paslaugų išlaidos;
4) turto išieškojimo, saugojimo, pardavimo, perdavimo išlaidos;
5) draudimo ar perdraudimo įmonės dokumentų sutvarkymo ir saugotinų draudimo ar perdraudimo įmonės dokumentų perdavimo archyvui išlaidos;
6) bylinėjimosi išlaidos, kurias patiria draudimo ar perdraudimo įmonė ir kurias draudimo ar perdraudimo įmonė turi atlyginti kitiems byloje dalyvaujantiems asmenims;
7) organizacinės ir kitos kreditorių atstovų komiteto patvirtintos išlaidos, būtinos bankroto procesui administruoti.
11. Draudimo ar perdraudimo įmonės bankroto proceso administravimo išlaidos, įskaitant ir atlygį draudimo ar perdraudimo įmonės administratoriui, nustatomos ir apmokamos kreditorių atstovų komiteto nustatyta tvarka. Draudimo ar perdraudimo įmonės bankroto proceso administravimo išlaidų sąmata tvirtinama Juridinių asmenų nemokumo įstatyme nustatyta tvarka.
12. Draudimo ar perdraudimo įmonės administratoriaus minimali profesinės civilinės atsakomybės privalomojo draudimo suma yra 300 000 eurų vienam draudžiamajam įvykiui ir 1 000 000 eurų visiems draudžiamiesiems įvykiams per metus. Dėl draudžiamojo įvykio išmokėjus draudimo išmoką ir sumažėjus draudimo sumai, draudimo ar perdraudimo įmonės administratorius privalo per vieną mėnesį apsidrausti profesinę civilinę atsakomybę, kad būtų atkurta privalomoji minimali draudimo suma.
13. Priėmęs sprendimą iškelti bankroto bylą draudimo ar perdraudimo įmonei, teismas per 3 darbo dienas apie tai privalo raštu pranešti priežiūros institucijai.
14. Draudimo ar perdraudimo įmonės bankroto bylos nagrinėjimo metu draudėjų ir kitų kreditorių susirinkimai nešaukiami. Jų interesams atstovauja priežiūros institucijos sudarytas kreditorių atstovų komitetas. Šis komitetas sudaromas iš ne daugiau kaip 15 narių. Į kreditorių atstovų komiteto sudėtį įeina draudėjai, apdraustieji, naudos gavėjai, nukentėję tretieji asmenys (tik įsiteisėjus teismo nutarčiai likviduoti draudimo įmonę dėl bankroto), kiti kreditoriai ir priežiūros institucijos atstovai. Kreditorių atstovų komiteto reglamentą tvirtina priežiūros institucija.
15. Pirmąjį kreditorių atstovų komiteto posėdį šaukia priežiūros institucija arba priežiūros institucijos pavedimu draudimo ar perdraudimo įmonės administratorius.

### 53d3057d75ed
Tool says: a term is said to be defined in a law that does not define it.
Details: Sąvoka „eigą nepriekaištingą reputaciją ir nešališkumą“ apibrėžiama pagal  juridinių asmenų nemokumo įstatymas, bet tarp ten apibrėžtų sąvokų tokios nerasta
Every line of the cited law that uses the term in a defining sentence: 1. Fizinis asmuo nelaikomas nepriekaištingos reputacijos, jeigu: | 2. Juridinis asmuo nelaikomas nepriekaištingos reputacijos, jeigu:
Adopted / register number of the citing law: Lietuvos Respublikos draudimo įstatymas

---

## Lietuvos Respublikos naftos produktų ir naftos valstybės atsargų įstatymas
Citing article, whole:
2 straipsnis. Pagrindinės šio įstatymo sąvokos
1. Ataskaitiniai metai – kalendoriniai metai, kurių naftos produktų ir naftos vidaus suvartojimo arba grynojo importo duomenys naudojami apskaičiuojant kauptinų arba faktiškai kaupiamų naftos produktų ir naftos atsargų kiekį.
>>> 2. Įpareigotosios įmonės – naftos perdirbimo įmonės, naftos produktus ir (ar) naftą importuojančios įmonės ir juos įvežančios įmonės, išskyrus viešąją įstaigą Lietuvos energetikos agentūrą (toliau – Agentūra), kurios pagal šio įstatymo nuostatas kaupia ir tvarko naftos produktų ir naftos atsargas ir kurių perdirbtų ar pagamintų, importuotų ar įvežtų naftos produktų ir naftos kiekis per metus viršija 100 tonų. Nurodytas kiekis skaičiuojamas sumuojant įpareigotųjų įmonių ir su jomis susijusių asmenų, kaip tai apibrėžta Lietuvos Respublikos pridėtinės vertės mokesčio įstatyme, įmonių perdirbtų ar pagamintų, importuotų ar įvežtų naftos produktų ir naftos kiekį per metus.
3. Komercinės naftos produktų ir naftos atsargos (toliau – komercinės atsargos) – įpareigotųjų įmonių kaupiamos ir tvarkomos naftos produktų ir naftos atsargos, kurių pagal šį įstatymą kaupti neprivaloma.
4. Naftos perdirbimo įmonė – Lietuvos Respublikoje registruota įmonė ar užsienio įmonės filialas, kurie perdirbdami nuosavybės teise sau priklausančias žaliavas ar kitokiu būdu gamina naftos produktus, skirtus vartoti šalies viduje. Prie šių įmonių taip pat priskiriamos įmonės, kurios naudojasi naftos produktų gamybos paslauga ir parduoda naftos produktus, skirtus vartoti šalies viduje.
5. Naftos produktus ir (ar) naftą importuojanti įmonė – Lietuvos Respublikoje registruota įmonė ar užsienio įmonės filialas, kurie iš Europos Sąjungos muitų teritorijai nepriskirtų šalių arba teritorijų importuoja naftos produktus ir (ar) naftą, skirtus vartoti šalies viduje.
6. Naftos produktus ir (ar) naftą įvežanti įmonė – Lietuvos Respublikoje registruota įmonė ar užsienio įmonės filialas, kurie įveža iš kitos valstybės narės naftos produktus ir (ar) naftą, skirtus vartoti šalies viduje.
7. Naftos produktų ir naftos atsargos (toliau – atsargos) – energetikos produktų, nurodytų 2008 m. spalio 22 d. Europos Parlamento ir Tarybos reglamente (EB) Nr. 1099/2008 dėl energetikos statistikos, atsargos, įskaitant specialiąsias naftos produktų atsargas.
TAR pastaba. 7 dalis taikoma nuo 1974 m. lapkričio 18 d. Susitarimo dėl tarptautinės energetikos programos įsigaliojimo Lietuvos Respublikai dienos.
8. Naftos produktų ir naftos atsargų kaupimas (toliau – atsargų kaupimas) – naftos produktų ir naftos atsargų ir (ar) reikalavimo teisių į naftos produktus ir naftos atsargas įgijimas, vykdant šiame įstatyme nustatytus įpareigojimus.
9. Naftos produktų ir naftos atsargų naudojimas (toliau – atsargų naudojimas) – naftos produktų ir naftos atsargų ėmimas energijai gaminti ar kitiems tikslams, jų pardavimas laikantis šio ir kitų įstatymų nustatytos tvarkos ir apribojimų.
10. Naftos produktų ir naftos atsargų sudarymo reglamentavimas (toliau – atsargų sudarymo reglamentavimas) – naftos produktų ir naftos atsargų nomenklatūros, lėšų dydžio, atsargų kiekio, jų sukaupimo terminų, laikymo sąlygų nustatymas.
11. Naftos produktų ir naftos atsargų tvarkymas (toliau – atsargų tvarkymas) – naftos produktų ir naftos atsargų laikymas, apskaita, keitimas, nurašymas ir kiti būtini susiję veiksmai šio ir kitų įstatymų nuostatoms įgyvendinti.
12. Naftos produktų ir naftos grynasis importas (toliau – grynasis importas) – bendras energijos gamybai ir kitiems tikslams į šalį importuojamų naftos produktų ir naftos kiekis.
13. Naftos produktų ir naftos vidaus suvartojimas (toliau – vidaus suvartojimas) – bendras energijos gamybai ir kitokiems tikslams šalyje pristatytas naftos produktų ir naftos kiekis. Šis kiekis apima naftos produktų ir naftos kiekį, pristatytą energijos gamybos sektoriui ir galutiniam vartojimui pramonės, transporto ir kituose sektoriuose bei namų ūkiuose, taip pat energetikos įmonių, išskyrus naftos perdirbimo įmonių, vidaus reikmėms suvartojamus naftos produktų ir naftos kiekius.
14. Specialiosios naftos produktų atsargos (toliau – specialiosios atsargos) – valstybės lėšomis Agentūros kaupiamos naftos produktų atsargos.
15. Valstybės narės subjektas – valstybės narės pilietis ar kitas fizinis asmuo, kuris naudojasi Europos Sąjungos teisės aktuose jam suteiktomis judėjimo valstybėse narėse teisėmis, arba valstybėje narėje įsteigtas juridinis asmuo ar kita organizacija, jų padaliniai.
16. Kitos šiame įstatyme vartojamos sąvokos suprantamos taip, kaip jos apibrėžtos Lietuvos Respublikos energetikos įstatyme ir Lietuvos Respublikos krizių valdymo ir civilinės saugos įstatyme.
ANTRASIS SKIRSNIS
ATSARGŲ KAUPIMO ĮGYVENDINIMO IR PRIEŽIŪROS SUBJEKTAI

### 5e82973af3ad
Tool says: a term is said to be defined in a law that does not define it.
Details: Sąvoka „ir su jomis susijusių asmenų“ apibrėžiama pagal  pridėtinės vertės mokesčio įstatymas, bet tarp ten apibrėžtų sąvokų tokios nerasta
Every line of the cited law that uses the term in a defining sentence: 7^1. Daugiatipis kuponas – kuponas, kuris nėra vienatipis kuponas, t. y. su juo susijusių prekių tiekimo arba paslaugų teikimo vieta ir (arba) už tas prekes ar paslaugas mokėtinas PVM kupono išleidimo metu nėra žinomi. | 39^1. Vienatipis kuponas – kuponas, su kuriuo susijusių prekių tiekimo arba paslaugų teikimo vieta ir už tas prekes ar paslaugas mokėtinas PVM yra žinomi kupono išleidimo metu. | 1. Jeigu apmokestinamasis asmuo savo vykdomą ekonominę veiklą (ar jos dalį) kaip kompleksą (t. y. įsigytų ir naudotų šioje veikloje nuosavybės teisės objektų, taip pat kitų su ta veikla susijusių turtinių bei neturtinių teisių, skolų ir kitokių pareigų visumą) perduoda, įskaitant atvejus, kai veikla (ar jos dalis) kaip kompleksas perduodama kaip juridinio asmens dalyvio turtinis įnašas, kitam apmokestinamajam asmeniui, tęsiančiam perduodamą veiklą, toks veiklos (ar jos dalies) perdavimas šiame Įstatyme nelaikomas nei prekių tiekimu, nei paslaugų teikimu. | 1. Vienatipio kupono perleidimas, kurį atlieka apmokestinamasis asmuo savo vardu, laikomas su tuo kuponu susijusių prekių tiekimu arba paslaugų teikimu. Kai vienatipį kuponą perleidžia apmokestinamasis asmuo kito apmokestinamojo asmens vardu, toks perleidimas laikomas su tuo kuponu susijusių prekių tiekimu ar paslaugų teikimu, kurį atliko tas kitas apmokestinamasis asmuo. | 2) išlaidų, susijusių su prekių vežimu (įskaitant papildomas vežimo paslaugas) bei draudimu, dydį, taip pat sumokėtus ar sumokėtinus komisinius už atstovavimą ir prekių pakavimo vertę, jeigu visos nurodytosios išlaidos susijusios su prekių atgabenimu į pirmąją paskirties vietą šalies teritorijoje. Taikant šias nuostatas, pirmąja paskirties vieta šalies teritorijoje laikoma vežimo dokumentuose nurodyta prekių pristatymo vieta arba, jeigu prekių pristatymo vieta nenurodyta, pirmoji jų įvežimo į šalies teritoriją vieta; | 2. Kai apmokestinamojo asmens PVM mokėtojo ekonominė veikla (ar jos dalis) kaip kompleksas perduodama kitam apmokestinamajam asmeniui, kuris yra PVM mokėtojas, laikoma, kad su tuo susijusių nuosavybės teisės objektų perėmėjas jų (o jeigu jie buvo pasigaminti, – jiems pasigaminti sunaudotų prekių ir (arba) paslaugų) pirkimo ir (arba) importo PVM arba jo dalį įtraukė į savo PVM atskaitą ir jam tenka prievolės tikslinti PVM atskaitą šiame skyriuje nustatyta tvarka.
Adopted / register number of the citing law: Lietuvos Respublikos naftos produktų ir naftos valstybės atsargų įstatymas

---

## Lietuvos Respublikos mokėjimo įstaigų įstatymas
Citing article, whole:
41 straipsnis. Mokėjimo įstaigų bankroto proceso ypatumai
>>> 1. Mokėjimo įstaigų bankroto procedūras reglamentuoja ir Lietuvos Respublikos įmonių bankroto įstatymas, jeigu šis įstatymas ir Finansų įstaigų įstatymas nenustato kitaip.
2. Mokėjimo įstaigos bankroto procedūra vykdoma tik teismo tvarka.
3. Priežiūros institucija turi teisę pateikti teismui pareiškimą dėl bankroto bylos iškėlimo mokėjimo įstaigai. Jeigu pareiškimą teismui dėl bankroto bylos iškėlimo pateikia kiti asmenys, teismas, prieš priimdamas sprendimą dėl bankroto bylos iškėlimo mokėjimo įstaigai, privalo gauti priežiūros institucijos išvadą dėl mokėjimo įstaigos nemokumo. Priežiūros institucija šią išvadą pateikia per 5 darbo dienas nuo prašymo pateikti išvadą gavimo dienos.
4. Mokėjimo įstaigos administratorius lėšas, į kurias pagal šio įstatymo 17 straipsnį negali būti nukreipiamas išieškojimas pagal mokėjimo įstaigos prievoles, grąžina mokėjimo paslaugų vartotojams.
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
RESPUBLIKOS PREZIDENTĖ DALIA GRYBAUSKAITĖ
Lietuvos Respublikos
mokėjimo įstaigų įstatymo
priedas
ĮGYVENDINAMI EUROPOS SĄJUNGOS TEISĖS AKTAI
1. 2015 m. lapkričio 25 d. Europos Parlamento ir Tarybos direktyva (ES) 2015/2366 dėl mokėjimo paslaugų vidaus rinkoje, kuria iš dalies keičiamos direktyvos 2002/65/EB, 2009/110/EB ir 2013/36/ES bei Reglamentas (ES) Nr. 1093/2010 ir panaikinama Direktyva 2007/64/EB, su paskutiniais pakeitimais, padarytais 2024 m. kovo 13 d. Europos Parlamento ir Tarybos reglamentu (ES) 2024/886.
2. 2022 m. gruodžio 14 d. Europos Parlamento ir Tarybos direktyva (ES) 2022/2556, kuria iš dalies keičiamos direktyvos 2009/65/EB, 2009/138/EB, 2011/61/ES, 2013/36/ES, 2014/59/ES, 2014/65/ES, (ES) 2015/2366 ir (ES) 2016/2341 dėl finansų sektoriaus skaitmeninės veiklos atsparumo.
3. 2022 m. gruodžio 14 d. Europos Parlamento ir Tarybos reglamentas (ES) 2022/2554 dėl skaitmeninės veiklos atsparumo finansų sektoriuje, kuriuo iš dalies keičiami reglamentai (EB) Nr. 1060/2009, (ES) Nr. 648/2012, (ES) Nr. 600/2014, (ES) Nr. 909/2014 ir (ES) 2016/1011.
_________________
Priedo pakeitimai:
Pakeitimai:
1.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos mokėjimo įstaigų įstatymo 13 straipsnio pakeitimo įstatymas
2.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos mokėjimo įstaigų įstatymo 12, 32 ir 33 straipsnių pakeitimo įstatymas
3.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos mokėjimo įstaigų įstatymo Nr. XI-549 4, 6 ir 8 straipsnių pakeitimo įstatymas
4.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos mokėjimo įstaigų įstatymo Nr. XI-549 6, 13 ir 31 straipsnių pakeitimo įstatymas
5.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos mokėjimo įstaigų įstatymo Nr. XI-549 5 ir 19 straipsnių pakeitimo įstatymas
6.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos mokėjimo įstaigų įstatymo Nr. XI-549 21, 23, 24, 26, 29, 30, 31, 33, 34 straipsnių pakeitimo ir 22, 25 straipsnių pripažinimo netekusiais galios įstatymas
7.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos mokėjimo įstaigų įstatymo Nr. XI-549 pakeitimo įstatymas
8.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos mokėjimo įstaigų įstatymo Nr. XI-549 pakeitimo įstatymo Nr. XIII-1093 1 ir 2 straipsnių pakeitimo įstatymas
9.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos mokėjimo įstaigų įstatymo Nr. XI-549 8 straipsnio pakeitimo įstatymas
10.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos mokėjimo įstaigų įstatymo Nr. XI-549 17 straipsnio pakeitimo įstatymas
11.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos mokėjimo įstaigų įstatymo Nr. XI-549 8, 33 ir 37 straipsnių pakeitimo įstatymas
12.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos mokėjimo įstaigų įstatymo Nr. XI-549 5, 7, 18 ir 29 straipsnių pakeitimo įstatymas
13.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos mokėjimo įstaigų įstatymo Nr. XI-549 17 straipsnio ir priedo pakeitimo ir Įstatymo papildymo 21-1 straipsniu įstatymas
14.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos mokėjimo įstaigų įstatymo Nr. XI-549 2, 5, 6, 19, 22, 34 straipsnių ir priedo pakeitimo įstatymas

### 40fc865c2112
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2020-01-01: Lietuvos Respublikos įmonių bankroto įstatymas
Register: the cited law is not in force since 2020-01-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos įmonių bankroto įstatymas; būsena – negalioja; priimtas 2001-03-20; įsigaliojo 2001-07-01; nebegalioja nuo 2020-01-01 (https://e-tar.lt/portal/lt/legalAct/TAR.0808D5C392B2). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos mokėjimo įstaigų įstatymas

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
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos įmonių rejestro įstatymas; būsena – negalioja; priimtas 1990-07-31; įsigaliojo 1990-08-01; nebegalioja nuo 2004-01-01 (https://e-tar.lt/portal/lt/legalAct/TAR.4DB025875E14). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos žemės ūkio bendrovių įstatymas

---

## Lietuvos Respublikos Seimo statutas
Citing article, whole:
203 straipsnis. Po svarstymo Seimas nusprendžia, ar:
1) pritarti iniciatorių parengtam arba komiteto patobulintam
¶1 projektui arba vienam iš alternatyvių projektų ir paskirti
¶2 įstatymo priėmimo datą ne anksčiau kaip po 4 darbo dienų. Jei
¶3 reikia, pagrindiniam projektą nagrinėjančiam komitetui pavedama
¶4 pagal diskusijoje išsakytas pastabas padaryti būtinas pataisas ir
¶5 papildymus. Šiuo atveju įstatymo priėmimas rengiamas ne anksčiau
¶6 kaip po 7 dienų;
2) paskelbti projektą visuomenei svarstyti, jeigu šio
¶7 straipsnio 1 punkte nurodyti pasiūlymai yra priimti. Gautus šio
¶8 svarstymo rezultatus apibendrina pagrindinis įstatymo projektą
¶9 nagrinėjantis komitetas, o visa procedūra kartojama nuo svarstymo
¶10 šiame komitete. To paties įstatymo projektas du kartus visuomenei
¶11 svarstyti paprastai neskelbiamas;
3) grąžinti projektą pagrindiniam jį nagrinėjančiam
¶12 komitetui patobulinti. Šiuo atveju procedūra kartojama nuo
¶13 svarstymo pagrindiniame komitete. Toks sprendimas svarstant
¶14 projektą gali būti priimtas tik vieną kartą;
4) padaryti projekto svarstymo pertrauką, jeigu svarstyti
¶15 nebaigiama tame pačiame posėdyje arba jeigu paaiškėja, kad Seimo
¶16 nariams reikia papildomos informacijos įstatymui priimti, arba
>>> ¶17 šio statuto [[96 straipsnyje]] numatytais atvejais. Pertrauka negali
¶18 tęstis iki kitos sesijos;
5) grąžinti iniciatoriams projektą tobulinti iš esmės. Šiuo
¶19 atveju kartojama visa patobulinto įstatymo projekto svarstymo
¶20 procedūra;
6) atmesti projektą arba pavesti parengti naują.
¶21 Priėmęs 2 arba 3 punktuose nurodytą sprendimą, Seimas gali
¶22 pavesti pagrindiniam komitetui ar kitiems komitetams papildomai
¶23 nagrinėti projektą.
¶24 23a skirsnis. Įstatymo projekto priėmimas Seimo posėdyje

Cited law (Lietuvos Respublikos Seimo statutas): there is no heading „96 straipsnis“ in the law today.
Straipsnio „96 straipsnis“ antraštės puslapyje NĖRA. Gretimi rasti straipsniai: - (iš viso antraščių: 49).

### 2c71c81b5c5c
Tool says: the cited place does not exist in the same law.
Details: „96 straipsnyje“ → Lietuvos Respublikos Seimo statutas 96
Reference: „96 straipsnyje“ at 203 str. 4 p.
COMPLETE list of the article numbers printed on the official page of the cited law (49), read to the end; 96 is not among them: 183, 184, 186, 187, 196, 197, 198, 199, 194, 188, 189, 190, 191, 192, 195, 201, 202, 203, 208, 209, 210, 211, 212, 213, 214, 215, 219, 220, 221, 222, 223, 224, 225, 226, 227, 228, 229, 230, 231, 232, 233, 234, 235, 236, 237, 238, 239, 240, 241
Adopted / register number of the citing law: Lietuvos Respublikos Seimo statutas

---

## Lietuvos Respublikos valstybės ir savivaldybių turto privatizavimo įstatymas
Citing article, whole:
17 straipsnis. Viešas akcijų pardavimas
1. Viešas akcijų pardavimas – tai toks akcijų pardavimo būdas, kai akcijos parduodamos viešai, t.y. neribojamas nei pirkėjų, nei jų pasirašomų akcijų skaičius, o akcijų pardavimo kaina nustatoma pagal paklausos ir pasiūlos santykį.
2. Kai akcinių bendrovių akcijos parduodamos Nacionalinėje vertybinių popierių biržoje, jos parduodamos per valstybės (savivaldybės) finansinio maklerio įmonę pagal šios biržos nustatytas taisykles.
Taikant viešo akcijų pardavimo būdą, kai akcijos parduodamos ne Nacionalinėje vertybinių popierių biržoje, įmonės steigėjas privalo:
>>> 1) parengti ir išleisti privatizavimo objekto prospektą, vadovaudamasis Vertybinių popierių komisijos nustatytais reikalavimais, kurie taikomi vertybinių popierių registravimo prospektams;
2) Informaciniame privatizavimo biuletenyje ir akcijų pardavimo vietoje viešai paskelbti parduodamų akcijų nominalią ir emisijos kainą, parduodamų akcijų skaičių, jų pardavimo vietą, laiką, akcijų pardavimo pradžią ir pabaigą.

### 5477fc9be940
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos vertybinių popierių komisija“, kuri paskutinį teisės aktą registre priėmė 2011-12-22
Register: „Lietuvos Respublikos vertybinių popierių komisija“ adopted 392 acts, the first 1996-11-04, the last 2011-12-22.
Adopted / register number of the citing law: Lietuvos Respublikos valstybės ir savivaldybių turto privatizavimo įstatymas

---

## Lietuvos Respublikos akcinės bendrovės "Mažeikių nafta" akcijų įsigijimo ir disponavimo jomis įstatymas
Citing article, whole:
3 straipsnis. Disponavimas akcinės bendrovės „Mažeikių nafta“ akcijomis
1. Šio įstatymo 2 straipsnio 1 dalyje nurodytos akcijos, jeigu jas nuosavybės teise įsigyja valstybė, ir kitos valstybei nuosavybės teise priklausančios akcinės bendrovės „Mažeikių nafta“ akcijos Lietuvos Respublikos Vyriausybės sprendimu gali būti parduodamos netaikant Lietuvos Respublikos valstybės ir savivaldybių turto privatizavimo įstatymo (Žin., 1997, Nr. 107-2688). Atsižvelgdama į šio įstatymo 1 straipsnyje nustatytus tikslus, akcijų pirkėją (pirkėjus) bei pardavimo būdą derybų su vienu ar keliais pretendentais būdu parenka, pardavimo kainą ir kitas sandorio sąlygas nustato bei akcijų perleidimo sutartį, gavusi Seimo pritarimą esminėms sutarties nuostatoms, valstybės vardu sudaro Lietuvos Respublikos Vyriausybė arba jos įgaliota institucija. Valstybės pajamos, gautos pardavus akcinės bendrovės „Mažeikių nafta“ akcijas, naudojamos pasiskolintoms lėšoms grąžinti ir su jomis susijusioms išlaidoms dengti, o viršijančios pasiskolintų lėšų sumą bei išlaidas, susijusias su skolinimusi, pervedamos į Privatizavimo fondo sąskaitą.
2. (Neteko galios nuo 2008 m. gruodžio 30 d.)
>>> 3. Šio įstatymo 2 straipsnio 1 ir 2 dalyse bei 3 straipsnio 1 dalyje nurodytų akcijų perleidimo sandorių dalyviams, kai jie įgyvendina šiuos sandorius, Lietuvos Respublikos vertybinių popierių rinkos įstatymo (Žin.,1996, Nr. 16-412; 2001, Nr. 112-4074) reikalavimai pateikti privalomą oficialų pasiūlymą bei vertybinių popierių pirkimo–pardavimo sandorius sudaryti vertybinių popierių biržoje netaikomi.
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
RESPUBLIKOS PREZIDENTAS VALDAS ADAMKUS
_______________
Pakeitimai:
1.
Lietuvos Respublikos Seimas, Įstatymas
AKCINĖS BENDROVĖS „MAŽEIKIŲ NAFTA“ AKCIJŲ ĮSIGIJIMO IR DISPONAVIMO JOMIS ĮSTATYMO 3 STRAIPSNIO PAKEITIMO ĮSTATYMAS
*** Pabaiga ***
Redagavo Aušra Bodin (2008-12-30)
[email protected]

### b52a4f3f93ae
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2007-02-08: Lietuvos Respublikos vertybinių popierių rinkos įstatymas
Register: the cited law is not in force since 2007-02-08.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos vertybinių popierių rinkos įstatymas; būsena – negalioja; priimtas 1996-01-16; įsigaliojo 1996-02-21; nebegalioja nuo 2007-02-08 (https://e-tar.lt/portal/lt/legalAct/TAR.CF4B2155619D). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos akcinės bendrovės "Mažeikių nafta" akcijų įsigijimo ir disponavimo jomis įstatymas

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
Adopted / register number of the citing law: Lietuvos Respublikos valstybės ir savivaldybių turto privatizavimo įstatymas

---

## LIETUVOS RESPUBLIKOS PROFESIONALIESIEMS INVESTUOTOJAMS SKIRTŲ KOLEKTYVINIO INVESTAVIMO SUBJEKTŲ VALDYMO ĮMONIŲ ĮSTATYMAS
Citing article, whole:
61 straipsnis. Poveikio priemonių taikymo pagrindai ir tvarka
1. Šiame įstatyme nustatytas poveikio priemones priežiūros institucija taiko, jeigu yra bent vienas iš šių pagrindų:
1) verčiamasi šio įstatymo reglamentuojama veikla, jeigu neturima tam šio įstatymo nustatyta tvarka suteiktos licencijos, leidimo ar kitokio priežiūros institucijos sutikimo, kai licencija, leidimas ar sutikimas yra būtini, ar subjektui suteikta teisė verstis tam tikra veikla apribota pagal šį įstatymą arba atliekami kiti veiksmai ar veikla, kuriuos draudžia šis įstatymas;
2) šio įstatymo nustatyta licencija, leidimai ar pritarimai gauti pateikus priežiūros institucijai klaidingą informaciją arba pasinaudojus kitomis neteisėtomis priemonėmis;
3) nustatytais terminais nepateikiama šio įstatymo, kitų teisės aktų nustatyta ar priežiūros institucijos pareikalauta informacija arba pateikiama neišsami, klaidinga arba netiksli informacija;
4) valdymo įmonė nebeatitinka reikalavimų, kuriais remiantis buvo išduota licencija;
5) pažeisti Reglamente (EB) Nr. 1060/2009, Reglamente (ES) Nr. 2017/1131, Reglamente (ES) 2019/1156, Reglamente (ES) 2019/2088, Reglamento (ES) 2020/852 5, 6 ir 7 straipsniuose ir Reglamente (ES) 2022/2554 nustatyti reikalavimai;
6) valdymo įmonė nesugeba įvykdyti savo įsipareigojimų arba yra duomenų, kad nesugebės to padaryti ateityje;
7) nevykdomi arba netinkamai vykdomi priežiūros institucijos pagal šio įstatymo 58 straipsnį duoti privalomi nurodymai;
8) valdymo įmonės ir investicinės bendrovės-valdytojos vadovais, investicinius sprendimus priimančiais asmenimis išrenkami arba vadovų, investicinius sprendimus priimančių asmenų pareigas eina vienas ar keli asmenys, neatitinkantys šio įstatymo 13 straipsnio 2 dalyje nustatytų reputacijos, kvalifikacijos ir darbo patirties reikalavimų;
9) trukdoma priežiūros institucijai ar jos įgaliotiems asmenims atlikti patikrinimus;
10) padaromi kiti šio įstatymo ar kitų teisės aktų, kurių laikymosi priežiūra priskirta priežiūros institucijos kompetencijai, pažeidimai.
2. Poveikio priemonių taikymo tvarką nustato Lietuvos banko įstatymas.
3. Kolektyvinio investavimo subjekto, kurio investiciniai vienetai ar akcijos siūlomi viešai ar viešai siūloma įnešti įnašus pažeidžiant Vertybinių popierių įstatyme ir Reglamente (ES) 2017/1129 nustatytus prospekto rengimo, tvirtinimo ir paskelbimo reikalavimus (išskyrus Vertybinių popierių įstatyme ir Reglamente (ES) 2017/1129 numatytas prospektų skelbimo išimtis), valdymo įmonei poveikio priemones priežiūros institucija taiko vadovaudamasi Vertybinių popierių įstatymu ir Lietuvos banko įstatymu.

### x485dc1ba0c5
Tool says: the date of a cited EU act differs from other citations.
Details: cituojamo akto data ar numeris nesutampa | cited: 2014-05-15, key: ['EU', 'direktyv', '2014/65'], issuer: p su pakeitimais padarytais, dates: {'2014-05-14': 5, '2014-05-15': 3}
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS PROFESIONALIESIEMS INVESTUOTOJAMS SKIRTŲ KOLEKTYVINIO INVESTAVIMO SUBJEKTŲ VALDYMO ĮMONIŲ ĮSTATYMAS
