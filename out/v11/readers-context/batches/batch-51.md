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

---

## Lietuvos Respublikos labdaros ir paramos fondų įstatymas
Citing article, whole:
22 straipsnis. Neliečiamojo kapitalo valdymui keliami reikalavimai
1. Fondo valdomas neliečiamasis kapitalas visuotinio dalininkų susirinkimo sprendimu gali būti padidintas:
1) iš neliečiamojo kapitalo teikiamų pajamų, bet ne daugiau kaip 50 procentų;
2) iš paramos teikėjų neliečiamajam kapitalui perduodamų lėšų.
2. Fondo administravimo išlaidoms padengti per vienus metus gali būti panaudojama ne daugiau kaip 1/20 iš neliečiamojo kapitalo per vienus metus gautų pajamų.
3. Neliečiamąjį kapitalą sudarančios lėšos privalo būti investuojamos derinant investicijų riziką su fondo, valdančio neliečiamąjį kapitalą, siekiamais tikslais ir vadovaujantis Investicijų įstatymo nuostatomis.
4. Tais atvejais, kai neliečiamąjį kapitalą sudarančios lėšos, investuojamos ne į indėlius Lietuvos Respublikos kredito įstaigoje arba kredito įstaigoje, kurios buveinė yra Europos Sąjungos valstybėje narėje ar Europos ekonominės erdvės valstybėje, turinčioje filialą Lietuvos Respublikoje, arba Vyriausybės vertybinius popierius, į vieną investavimo objektą gali būti investuojama ne daugiau kaip 20 procentų neliečiamąjį kapitalą sudarančių lėšų.
5. Neliečiamąjį kapitalą sudarančios lėšos negali būti investuojamos į fondo dalininkų, valdymo ir kolegialių organų narių, fonde pagal darbo sutartį dirbančio asmens, paramos teikėjų ar su jais susijusių asmenų turtą. Šis apribojimas netaikomas paramos teikėjams (fiziniams asmenims), skyrusiems 2 procentus gyventojų pajamų mokesčio paramai pagal Lietuvos Respublikos gyventojų pajamų mokesčio įstatymą.
6. Šio straipsnio 5 dalyje nurodytas su fondo dalininku, valdymo ir kolegialių organų nariu, fonde pagal darbo sutartį dirbančiu asmeniu, paramos teikėju susijęs asmuo yra:
1) dalininko – fizinio asmens, valdymo ir kolegialių organų nario, fonde pagal darbo sutartį dirbančio asmens ar paramos teikėjo – fizinio asmens artimasis giminaitis, sutuoktinis (sugyventinis), sutuoktinio (sugyventinio) artimasis giminaitis;
>>> 2) fondo dalininko ar paramos teikėjo (juridinio asmens) patronuojamoji ir patronuojančioji įmonės, kaip jos apibrėžtos Lietuvos Respublikos įmonių grupių konsoliduotosios atskaitomybės įstatyme;
TAR pastaba. 22 straipsnio 6 dalies 2 punkto nuostatos taikomos rengiant 2022-01-01 ir vėliau prasidedančių ataskaitinių laikotarpių metinių finansinių ataskaitų rinkinius, metinius pranešimus ir metines ataskaitas.
3) juridinis asmuo, išskyrus nurodytus šios dalies 2 punkte, kuris turi daugiau kaip 1/3 fondo dalininko ar paramos teikėjo (juridinio asmens) organo balsų;
4) juridinis asmuo, išskyrus nurodytus šios dalies 2 punkte, kurio daugiau kaip 1/3 organo balsų turi fondo dalininkas, valdymo ir kolegialių organų narys, fonde pagal darbo sutartį dirbantis asmuo, paramos teikėjas, šios dalies 1, 2 ir 3 punktuose nurodytas asmuo ar šie asmenys kartu.

### 8fda7a307142
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2024-07-01: Lietuvos Respublikos įmonių grupių konsoliduotosios atskaitomybės įstatymas
Register: the cited law is not in force since 2024-07-01.
