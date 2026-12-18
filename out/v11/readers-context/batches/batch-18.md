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

## Lietuvos Respublikos administracinių nusižengimų kodeksas
Citing article, whole:
492 straipsnis. Lietuvos Respublikos tabako, tabako gaminių ir su jais susijusių gaminių kontrolės įstatyme nustatytas tabako gaminių ar susijusių gaminių vartojimo ar jų turėjimo ribojimo pažeidimas, pastatų (butų) arba patalpų savininkams ar kitų daiktinių teisių turėtojams nustatytų reikalavimų nevykdymas
1. Lietuvos Respublikos tabako, tabako gaminių ir su jais susijusių gaminių kontrolės įstatyme nustatyto tabako gaminių ar susijusių gaminių vartojimo ribojimo pažeidimas, išskyrus šio straipsnio 3, 4, 5, 6 dalyse numatytus pažeidimus,
užtraukia įspėjimą arba baudą nuo dvidešimt iki penkiasdešimt eurų.
2. Šio straipsnio 1 dalyje numatytas administracinis nusižengimas, padarytas pakartotinai,
užtraukia baudą nuo penkiasdešimt iki devyniasdešimt eurų.
3. Tabako, tabako gaminių ir (ar) su jais susijusių gaminių, išskyrus elektronines cigaretes ir (ar) elektroninių cigarečių pildykles, vartojimas ar turėjimas, kai tai daro ne jaunesni negu šešiolikos, bet jaunesni negu aštuoniolikos metų asmenys,
užtraukia baudą nuo dvidešimt iki penkiasdešimt eurų.
>>> 4. Šio straipsnio [[3 dalyje]] numatytas administracinis nusižengimas, padarytas pakartotinai,
užtraukia baudą nuo penkiasdešimt iki vieno šimto eurų.
5. Elektroninių cigarečių ir (ar) elektroninių cigarečių pildyklių vartojimas ar turėjimas, kai tai daro ne jaunesni negu šešiolikos, bet jaunesni negu aštuoniolikos metų asmenys,
užtraukia baudą nuo penkiasdešimt iki vieno šimto eurų.
6. Šio straipsnio 5 dalyje numatytas administracinis nusižengimas, padarytas pakartotinai,
užtraukia baudą nuo vieno šimto iki dviejų šimtų eurų.
7. Pastatų (butų) arba patalpų savininkams ar kitų daiktinių teisių turėtojams Lietuvos Respublikos tabako, tabako gaminių ir su jais susijusių gaminių kontrolės įstatyme nustatytų reikalavimų nevykdymas
užtraukia baudą nuo trisdešimt iki šešiasdešimt eurų.
8. Šio straipsnio 5 dalyje numatytas administracinis nusižengimas, padarytas pakartotinai,
užtraukia baudą nuo šešiasdešimt iki vieno šimto dvidešimt eurų.
9. Už šio straipsnio 3, 4, 5, 6 dalyse numatytus administracinius nusižengimus gali būti taikoma administracinio poveikio priemonė – įpareigojimas dalyvauti alkoholizmo ir narkomanijos prevencijos, ankstyvosios intervencijos, sveikatos priežiūros, resocializacijos, bendravimo su vaikais tobulinimo, smurtinio elgesio keitimo ar kitose programose (kursuose).
10. Už šio straipsnio 1, 2, 3, 4, 5, 6 dalyse numatytus administracinius nusižengimus privaloma skirti tabako gaminių ar susijusių gaminių konfiskavimą.

Cited place: in the same article, shown above.

OLDER EDITION (2024-11-15) of the cited article:
492 straipsnis. Lietuvos Respublikos tabako, tabako gaminių ir su jais susijusių gaminių kontrolės įstatyme nustatytas tabako gaminių ar susijusių gaminių vartojimo ar jų turėjimo ribojimo pažeidimas, pastatų (butų) arba patalpų savininkams ar kitų daiktinių teisių turėtojams nustatytų reikalavimų nevykdymas
1. Lietuvos Respublikos tabako, tabako gaminių ir su jais susijusių gaminių kontrolės įstatyme nustatytas tabako gaminių ar susijusių gaminių vartojimo ar jų turėjimo ribojimo pažeidimas
užtraukia įspėjimą arba baudą nuo dvidešimt iki penkiasdešimt eurų.
2. Šio straipsnio 1 dalyje numatytas administracinis nusižengimas, padarytas pakartotinai,
užtraukia baudą nuo penkiasdešimt iki devyniasdešimt eurų.
3. Pastatų (butų) arba patalpų savininkams ar kitų daiktinių teisių turėtojams Lietuvos Respublikos tabako, tabako gaminių ir su jais susijusių gaminių kontrolės įstatyme nustatytų reikalavimų nevykdymas
užtraukia baudą nuo trisdešimt iki šešiasdešimt eurų.
4. Šio straipsnio 3 dalyje numatytas administracinis nusižengimas, padarytas pakartotinai,
užtraukia baudą nuo šešiasdešimt iki vieno šimto dvidešimt eurų.
5. Už šio straipsnio 1, 2 dalyse numatytus administracinius nusižengimus privaloma skirti tabako gaminių ar susijusių gaminių konfiskavimą.

OLDER EDITION (2024-11-15) of the citing provision (492 str. 4 d.):
4. Šio straipsnio 3 dalyje numatytas administracinis nusižengimas, padarytas pakartotinai,
užtraukia baudą nuo šešiasdešimt iki vieno šimto dvidešimt eurų.

### 45cfd57bc611
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „3 dalyje“ veda į  administracinių nusižengimų kodekso patvirtinimo, įsigalioj 492 str. 3 d., bet tekstas, kuris ten buvo 2024-11-15 redakcijoje, dabar yra 492 str. 7 d.
Reference: „3 dalyje“ at 492 str. 4 d.

---

## Lietuvos Respublikos karo padėties įstatymas
Citing article, whole:
9 straipsnis. Karo komendantas
>>> 1. Lietuvos kariuomenės vadas, siekdamas užtikrinti sąveiką tarp ginkluotųjų pajėgų ir savivaldybės institucijų ir įstaigų bei joms pavaldžių institucijų ir įstaigų, skiria ir atleidžia karo komendantus, taip pat nustato savivaldybę, kurioje konkretus karo komendantas veiks. Karo komendantu skiriamas asmuo, turintis karininko laipsnį. Lietuvos kariuomenė rengia Lietuvos kariuomenės vado ar jo įgalioto asmens atrinktus karininko laipsnį turinčius asmenis vykdyti šiame įstatyme nustatytas karo komendanto funkcijas konkrečioje savivaldybėje. Karo komendantų rengimo tvarką ir reikalavimus nustato Lietuvos kariuomenės vadas.
2. Karo komendantas:
1) teikia savivaldybės administracijos direktoriui informaciją apie ginkluotųjų pajėgų aprūpinimo ar kitos paramos poreikius, kuriuos savivaldybės administracijos direktorius įgyvendina atlikdamas šio įstatymo 10 straipsnio 1 dalyje nurodytas funkcijas;
2) įveda ir atšaukia komendanto valandą, užtikrina komendanto valandos metu taikomų reikalavimų įgyvendinimą;
3) teikia savivaldybės administracijos direktoriui ginkluotųjų pajėgų turimą informaciją apie teritorijas, į kurias vykti nerekomenduojama dėl karinės jėgos naudojimo arba jos naudojimo grėsmės.
3. Karo komendantas, atlikdamas šio straipsnio 2 dalyje nurodytas funkcijas, turi teisę:
1) gauti iš savivaldybės institucijų ir įstaigų, ginkluotųjų pajėgų dokumentus ir informaciją, būtiną karo komendanto funkcijoms atlikti;
2) dalyvauti svarstant klausimus, susijusius su šio įstatymo 10 straipsnio 1 dalyje nurodytų funkcijų atlikimu;
3) nustatęs, kad savivaldybės administracijos direktorius šio įstatymo 10 straipsnio 1 dalyje nurodytų funkcijų neatlieka ar atlieka neatsižvelgdamas į ginkluotųjų pajėgų poreikius, teikti ginkluotųjų pajėgų vadui siūlymą atleisti savivaldybės administracijos direktorių iš pareigų, jeigu ginkluotųjų pajėgų vadas įgaliotas tokį siūlymą teikti savivaldybės administracijos direktorių į pareigas priimančiam subjektui, jeigu ne, tai suderinus su ginkluotųjų pajėgų vadu, – Vyriausybei.
4. Karo komendantas, atlikdamas šio straipsnio 2 dalyje nurodytas funkcijas ir įgyvendindamas šio straipsnio 3 dalyje nurodytas teises, duoda savivaldybės administracijos direktoriui privalomus vykdyti nurodymus.
5. Nustatęs, kad dėl savivaldybės administracijos direktoriaus priimto sprendimo, atliekant šio įstatymo 10 straipsnio 1 dalyje nurodytas funkcijas, netinkamai įgyvendinami ginkluotųjų pajėgų nario ar karo komendanto duoti privalomi vykdyti nurodymai arba sprendimai iš viso nėra priimami, karo komendantas:
1) savivaldybės administracijos direktoriui pateikia reikalavimą nedelsiant tinkamai įgyvendinti ginkluotųjų pajėgų nario ar karo komendanto privalomus vykdyti nurodymus ar priimti sprendimus. Karo komendanto reikalavimą savivaldybės administracijos direktorius turi apsvarstyti ir priimti sprendimą nedelsdamas, ne vėliau kaip per vieną kalendorinę dieną nuo reikalavimo gavimo dienos. Apie priimtą sprendimą karo komendantui turi būti pranešta tą pačią dieną, kai priimtas sprendimas;
2) gavęs pranešimą apie atsisakymą vykdyti šio straipsnio 4 dalyje nurodytą reikalavimą, gali šio straipsnio 3 dalies 3 punkte nustatyta tvarka teikti siūlymą dėl savivaldybės administracijos direktoriaus atleidimo.
6. Karo komendanto priimti teisės aktai registruojami ir skelbiami mutatis mutandis vadovaujantis šio įstatymo 10 straipsnio 4 dalyje nustatyta tvarka.
7. Karo komendanto aprūpinimą darbui skirtomis patalpomis ir kitomis jam nurodytoms funkcijoms atlikti būtinomis priemonėmis užtikrina savivaldybės, kurioje jis atlieka funkcijas, administracija, o aprūpinimą ryšio ir informacinėmis sistemomis, reikalingomis sąveikai su ginkluotosiomis pajėgomis užtikrinti, – Lietuvos kariuomenė.
8. Karo komendanto funkcijoms užtikrinti teikiama ginkluotųjų pajėgų parama, taip pat Lietuvos šaulių sąjungos įstatymo nustatyta tvarka gali būti pasitelkta šaulių.
9. Karo komendanto veiklą kontroliuoja ir koordinuoja ginkluotųjų pajėgų vadas arba jo įgaliotas asmuo.

### 7a93a9672fcb
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos kariuomenės vadas“, kuri paskutinį teisės aktą registre priėmė 2013-08-29
Register: „Lietuvos kariuomenės vadas“ adopted 19 acts, the first 2005-02-07, the last 2013-08-29.

---

## Lietuvos Respublikos bankų įstatymas
Citing article, whole:
70 straipsnis. Europos Sąjungos valstybėse narėse licencijuotų užsienio bankų, teikiančių paslaugas Lietuvos Respublikoje neįsteigus filialo, ir Europos Sąjungos valstybėse narėse licencijuotų užsienio bankų Lietuvos Respublikoje įsteigtų filialų priežiūra
1. Europos Sąjungos valstybėse narėse licencijuotų užsienio bankų, teikiančių paslaugas Lietuvos Respublikoje neįsteigus filialo, ir Europos Sąjungos valstybėse narėse licencijuotų užsienio bankų Lietuvos Respublikoje įsteigtų filialų priežiūrą atlieka Europos Sąjungos valstybės narės, kurios jurisdikcijai priklauso užsienio bankas, priežiūros institucija. Tačiau tai neriboja Lietuvos priežiūros institucijos teisės reikalauti, kad Europos Sąjungos valstybėse narėse licencijuoti užsienio bankai, turintys filialų Lietuvos Respublikoje, periodiškai teiktų informaciją apie savo veiklą Lietuvos Respublikoje, reikalingą šio Įstatymo 70^1 straipsnio 1 dalyje nustatytų sąlygų vertinimui arba priežiūrai, atsižvelgiant į šio Įstatymo nuostatas, atlikti, taip pat atlikti Europos Sąjungos valstybėse narėse licencijuotų užsienio bankų, teikiančių paslaugas Lietuvos Respublikoje neįsteigus filialo, Europos Sąjungos valstybėse narėse licencijuotų užsienio bankų Lietuvos Respublikoje įsteigtų filialų priežiūrą atsižvelgiant į šio straipsnio nuostatas.
2. Priežiūros institucija inspektuoja (tikrina) Europos Sąjungos valstybėse narėse licencijuotų užsienio bankų filialus, įsteigtus Lietuvos Respublikoje, ir prašo, kad jie priežiūros tikslais pateiktų informaciją apie savo veiklą ir teisės aktais nustatytų reikalavimų laikymąsi, kai, priežiūros institucijos nuomone, tai svarbu Lietuvos finansų sistemos stabilumui ir patikimumui. Prieš atlikdama Europos Sąjungos valstybėse narėse licencijuotų užsienio bankų filialų, įsteigtų Lietuvos Respublikoje, patikrinimus, priežiūros institucija konsultuojasi su Europos Sąjungos valstybių narių, kurių jurisdikcijai priklauso bankų filialus įsteigę užsienio bankai, priežiūros institucijomis, o atlikusi patikrinimus perduoda joms gautą informaciją ir išvadas, kurios yra svarbios užsienio banko rizikos vertinimui ar Lietuvos finansų sistemos stabilumui ir patikimumui.
3. Jei priežiūros institucija, vadovaudamasi gauta informacija nustato, kad Europos Sąjungos valstybėse narėse licencijuoti užsienio bankai, teikiantys paslaugas Lietuvos Respublikoje neįsteigus filialo, Europos Sąjungos valstybėse narėse licencijuotų užsienio bankų Lietuvos Respublikoje įsteigti filialai nesilaiko arba yra pagrindas manyti, kad nesilaikys šio Įstatymo, priežiūros institucijos teisės aktų ar kitų teisės aktų, reglamentuojančių finansinių paslaugų teikimą, priežiūros institucija informuoja apie tai užsienio valstybės, kurios jurisdikcijai priklauso šis bankas ar šio banko Lietuvos Respublikoje įsteigtas filialas, priežiūros instituciją, prašydama imtis visų galimų veiksmų daromiems ar galimiems pažeidimams pašalinti.
4. Jei Europos Sąjungos valstybės narės, kurios jurisdikcijai priklauso užsienio bankas arba užsienio banko Lietuvos Respublikoje įsteigtas filialas, priežiūros institucija nesiima veiksmų arba, Lietuvos priežiūros institucijos nuomone, veiksmai yra nepakankami, kad būtų pašalinti šio straipsnio 3 dalyje nurodyti pažeidimai, Lietuvos priežiūros institucija gali perduoti šį klausimą nagrinėti Europos bankininkystės institucijai.
5. Jei, nepaisydamas užsienio valstybės priežiūros institucijos veiksmų, užsienio bankas ar užsienio banko Lietuvos Respublikoje įsteigtas filialas toliau nevykdo šio straipsnio 3 dalyje nurodytų Lietuvos Respublikos teisės aktų reikalavimų, priežiūros institucija, iš anksto apie tai informavusi užsienio valstybės priežiūros instituciją ir Europos bankininkystės instituciją, turi teisę taikyti šio Įstatymo nustatytas poveikio priemones.
>>> 6. Neatidėliotinais atvejais, kai kyla rimta grėsmė kolektyviniams indėlininkų ir kitų kreditorių interesams, priežiūros institucija turi teisę taikyti poveikio priemones ir neatsižvelgdama į šio straipsnio 3–5 dalių nuostatas. Šios poveikio priemonės turi būti proporcingos jų tikslui užtikrinti finansų sistemos stabilumą ir patikimumą. Apie šių poveikio priemonių taikymą priežiūros institucija nedelsdama praneša Europos Komisijai, Europos bankininkystės institucijai ir atitinkamai užsienio valstybės priežiūros institucijai. Priežiūros institucija nebetaiko poveikio priemonių, jei atitinkamų Europos Sąjungos valstybių narių institucijos pradeda taikyti priemones, nustatytas šio Įstatymo [[88 straipsnio 1 dalyje]].

Cited law (Lietuvos Respublikos bankų įstatymas): there is no heading „88 straipsnis“ in the law today.
Straipsnio „88 straipsnis“ antraštės puslapyje NĖRA. Gretimi rasti straipsniai: 87 (iš viso antraščių: 110).

### 97b401afebb2
Tool says: the cited place of the same law has been repealed.
Details: „88 straipsnio 1 dalyje“ → Lietuvos Respublikos bankų įstatymas 88
Reference: „88 straipsnio 1 dalyje“ at 70 str. 6 d.

---

## Lietuvos Respublikos kelių transporto kodeksas
Citing article, whole:
29 straipsnis. Važtaraštis
1. Važtaraštis – krovinio vežimo sutartį patvirtinantis dokumentas. Krovinio vežimo sutartis taip pat laikoma galiojančia, jei važtaraštis surašytas ir neteisingai.
2. Važtaraštyje siuntėjas nurodo:
1) važtaraščio surašymo vietą ir datą;
2) siuntėjo-juridinio asmens pavadinimą arba fizinio asmens vardą ir pavardę; adresą;
3) gavėjo-juridinio asmens pavadinimą arba fizinio asmens vardą ir pavardę; adresą;
4) vežėjo pavadinimą ir adresą;
5) vežėjo pateiktos transporto priemonės markę ir valstybinį numerį;
6) krovinio pavadinimą;
7) krovinio svorį ar kiekį;
8) krovinio pakrovimo vietą ir laiką;
9) krovinio iškrovimo vietą;
10) mokestį už vežimą ir suteiktas paslaugas;
11) vežant pavojingą krovinį – jo klasę ir nustatytą numerį;
12) važtaraščio seriją ir numerį arba tik numerį, leidžiančius identifikuoti važtaraštį.
3. Važtaraštyje gali būti įrašyti ir kiti duomenys, susiję su krovinio pristatymo terminu, jo įvertinimu, pakuote ar kitomis vežimo sąlygomis.
4. Neteko galios 2005-04-12.
5. Važtaraštis gali būti spausdintas (surašytas) popieriuje ir (arba) elektroninės formos. Elektroniniu važtaraščiu laikomas važtaraštis, kuriame nurodyti nustatyti važtaraščio duomenys ir kuris išrašytas ir gautas elektroniniu būdu. Elektroninis važtaraštis gali būti naudojamas tik tuo atveju, kai yra išankstinis vežėjo ir gavėjo sutikimas. Siuntėjas ir (arba) vežėjas, įformindami važtaraštį, turi užtikrinti važtaraščio kilmės autentiškumą, turinio vientisumą ir įskaitomumą. Važtaraščio kilmės autentiškumu laikomas siuntėjo ir (arba) vežėjo tapatybės tikrumas, važtaraščio turinio vientisumu – važtaraščio duomenų keitimo (išskyrus techninių klaidų taisymą) nebuvimas. Važtaraščio įskaitomumas reiškia, kad važtaraštis yra įskaitomas (perskaitomas) ir pateiktas taip, kad visą jo turinį galima aiškiai įskaityti popieriuje arba ekrane, kad nereikėtų papildomo interpretavimo ar nagrinėjimo. Elektroninio važtaraščio kilmės autentiškumas ir turinio vientisumas užtikrinami bent vienu iš šių būdų:
>>> 1) naudojant saugų elektroninį parašą, kaip nustatyta Lietuvos Respublikos elektroninio parašo įstatyme;
2) naudojantis Valstybinės mokesčių inspekcijos prie Lietuvos Respublikos finansų ministerijos teikiamomis elektroninių važtaraščių išrašymo, perdavimo, gavimo paslaugomis;
3) bet kokiomis verslo kontrolės priemonėmis (bet kokia atsakingų asmenų (vadovų, savininkų, darbuotojų) nustatyta ir įgyvendinama tvarka, kuri yra skirta užtikrinti tinkamą šioje dalyje nurodytų elektroniniam važtaraščiui taikomų reikalavimų laikymąsi).

### aa44a6a0e8cb
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2018-05-09: Lietuvos Respublikos elektroninio parašo įstatymas
Register: the cited law is not in force since 2018-05-09.

---

## Lietuvos Respublikos energetikos įstatymas
Citing article, whole:
23 straipsnis. Leidimai verstis prekyba suskystintomis naftos dujomis
1. Leidimai verstis prekyba suskystintomis naftos dujomis yra šių rūšių:
1) leidimas verstis didmenine prekyba suskystintomis naftos dujomis;
2) leidimas verstis mažmenine prekyba suskystintomis naftos dujomis.
2. Leidimai verstis mažmenine prekyba suskystintomis naftos dujomis išduodami fiziniams asmenims, turintiems teisę gyventi Lietuvos Respublikoje, arba Lietuvos Respublikoje įsteigtiems juridiniams asmenims, kitų valstybių narių juridinių asmenų ar kitų organizacijų padaliniams, įsteigtiems Lietuvos Respublikoje. Leidimuose verstis mažmenine prekyba suskystintomis naftos dujomis nurodoma konkreti prekybos vieta (ar vietos).
3. Leidimai verstis didmenine prekyba suskystintomis naftos dujomis išduodami šio įstatymo 2 straipsnio 1 dalyje nurodytiems asmenims.
4. Leidimuose verstis prekyba suskystintomis naftos dujomis įrašytų duomenų keitimo atvejai ir tvarka nustatomi Energetikos ministerijos patvirtintose Leidimų verstis prekybos naftos produktais veikla išdavimo taisyklėse.
5. Leidimai verstis prekyba suskystintomis naftos dujomis išduodami šio straipsnio 2 ir 3 dalyse nurodytiems asmenims, jeigu jie atitinka šiuos reikalavimus:
1) turi Leidimų verstis prekybos naftos produktais veikla išdavimo taisyklėse nustatytus technologinius, finansinius ir vadybinius pajėgumus, leidžiančius įvykdyti šios veiklos sąlygas;
2) turi avarinę tarnybą arba sutartį su energetikos įmone, teisės aktų nustatyta tvarka turinčia teisę atlikti avarijų (sutrikimų) lokalizavimo ir likvidavimo darbus;
3) fizinis asmuo, siekiantis gauti leidimą, ar juridinio asmens, siekiančio gauti leidimą, vadovas, savininkas ir (ar) juridinio asmens dalyvis – fizinis asmuo, turintis ne mažiau kaip 10 procentų akcijų, pajų, dalininkų įnašų, neturi neišnykusio ar nepanaikinto teistumo arba dėl juridinio asmens, turinčio leidimą, ar dėl šio juridinio asmens dalyvio – juridinio asmens, turinčio ne mažiau kaip 10 procentų akcijų, pajų, dalininkų įnašų, per pastaruosius penkerius metus nebuvo priimtas ir įsiteisėjęs apkaltinamasis teismo nuosprendis už šias nusikalstamas veikas: dalyvavimą nusikalstamame susivienijime, nusikalstamo susivienijimo organizavimą arba vadovavimą jam, kyšininkavimą, prekybą poveikiu, papirkimą, sukčiavimą, turto pasisavinimą, turto iššvaistymą, kreditinį sukčiavimą, nusikalstamu būdu įgytų pinigų ar turto legalizavimą, neteisėtą vertimąsi ūkine, komercine, finansine ar profesine veikla, nusikalstamą bankrotą, mokesčių nesumokėjimą, neteisingų duomenų apie pajamas, pelną ar turtą pateikimą, deklaracijos, ataskaitos ar kito dokumento nepateikimą, apgaulingą apskaitos tvarkymą ar šias veikas atitinkančias nusikalstamas veikas pagal užsienio valstybių baudžiamuosius įstatymus.
6. Leidimą verstis prekyba suskystintomis naftos dujomis turinti energetikos įmonė privalo laikytis šių sąlygų:
1) negali parduoti, laikyti arba vežti suskystintų naftos dujų, kurių įsigijimas nepatvirtintas juridinę galią turinčiais dokumentais;
2) negali parduoti privalomųjų ir aplinkosauginių kokybės rodiklių neatitinkančių, taip pat be kokybę patvirtinančio dokumento suskystintų naftos dujų, skirtų realizuoti vidaus rinkoje;
3) naudoti suskystintų naftos dujų prekybai balionus ir kitus slėginius įrenginius, atitinkančius teisės aktų nustatytus reikalavimus;
4) teikti Tarybai informaciją, reikalingą įstatymų ir kitų teisės aktų nustatytoms pareigoms vykdyti;
5) neturi teisės įgalioti kitas įmones verstis leidime nurodyta reguliuojamąja veikla arba perduoti šią teisę pagal sutartį ar kitaip pavesti vykdyti šią veiklą;
6) teikti avarijų (sutrikimų) lokalizavimo ir likvidavimo paslaugas vartotojams;
7) nediskriminuoti vartotojų ar vartotojų grupių, teikti informaciją vartotojams ir juos konsultuoti teisės aktų nustatyta tvarka;
>>> 8) centralizuotai tiekti suskystintas naftos dujas kainomis, nustatytomis vadovaujantis šio įstatymo [[191 straipsnio 3 dalimi]];
9) tvarkyti atskirą nuo kitų veiklos rūšių centralizuotai tiekiamų suskystintų naftos dujų tiekimo pajamų ir sąnaudų apskaitą, rengti reguliuojamosios veiklos ataskaitas ir vadovaujantis šio įstatymo 16^1 straipsnio nuostatomis užtikrinti, kad būtų atlikta reguliuojamosios veiklos ataskaitų patikra dėl šių ataskaitų atitikties Tarybos patvirtintiems reguliavimo apskaitos sistemos reikalavimams;
10) užtikrinti, kad būtų laikomasi kitų šiame ir kituose įstatymuose nustatytų pareigų ir teisės aktuose nustatytų reikalavimų;
11) užtikrinti, kad pasibaigus kiekvieniems finansiniams metams per keturis mėnesius būtų atliktas leidimą verstis prekyba suskystintomis naftos dujomis turinčios energetikos įmonės finansinių ataskaitų auditas ir jo išvados pateiktos Tarybai.
7. Šio straipsnio 1 dalyje nurodytus leidimus verstis prekyba suskystintomis naftos dujomis išduoda, jų galiojimą sustabdo, galiojimo sustabdymą panaikina, panaikina leidimų galiojimą, leidimus keičia ir šią reguliuojamąją veiklą kontroliuoja Taryba Leidimų verstis prekybos naftos produktais veikla išdavimo taisyklėse nustatyta tvarka ir sąlygomis.
8. Prekybos suskystintomis naftos dujomis tvarka ir sąlygos, vadovaujantis šiame įstatyme nustatytais bendraisiais reikalavimais, nustatytos Energetikos ministerijos patvirtintose Prekybos naftos produktais taisyklėse.
9. Asmenims, vykdantiems prekybos suskystintomis naftos dujomis veiklą, neturint leidimo verstis prekyba suskystintomis naftos dujomis, skiriama piniginė bauda iki 10 procentų prekybos suskystintomis naftos dujomis veiklą vykdančio ūkio subjekto pajamų, gautų praėjusiais finansiniais metais ar per trumpesnį laikotarpį, jei asmuo vykdo veiklą trumpiau negu vienerius metus. Sprendimą skirti baudą priima Taryba.
10. Ūkio subjektams, vykdantiems mažmeninę prekybą suskystintomis naftos dujomis, neprivaloma įsigyti leidimo, nurodyto šio straipsnio 1 dalies 2 punkte, kai jų vykdoma veikla atitinka visas šias sąlygas:
1) ūkio subjektas, kuris neturi šio straipsnio 1 dalies 2 punkte nurodyto leidimo, ir asmuo, kuris turi šio straipsnio 1 dalies 2 punkte nurodytą leidimą, yra sudarę suskystintų naftos dujų pirkimo–pardavimo sutartį;
2) ūkio subjektas, kuris neturi šio straipsnio 1 dalies 2 punkte nurodyto leidimo, ir ūkio subjektas (galutinis pirkėjas) yra sudarę suskystintų naftos dujų pirkimo–pardavimo sutartį;
3) ūkio subjektui (galutiniam pirkėjui) suskystintas naftos dujas fiziškai perduoda (patiekia) prekybos vietoje (degalinėje) asmuo, kuris turi šio straipsnio 1 dalies 2 punkte nurodytą leidimą.
11. Jeigu ūkio subjekto veikla, nurodyta šio straipsnio 10 dalyje, apima mokėjimo priemonių išleidimą (įskaitant riboto naudojimo mokėjimo priemones), tokiam ūkio subjektui taikomas Lietuvos Respublikos mokėjimų įstatymas, įskaitant šiame įstatyme nustatytas išimtis.

Cited law (Lietuvos Respublikos energetikos įstatymas): there is no heading „191 straipsnis“ in the law today.
Straipsnio „191 straipsnis“ antraštės puslapyje NĖRA. Gretimi rasti straipsniai: - (iš viso antraščių: 51).

### 45bfac2c2def
Tool says: the cited place does not exist in the same law.
Details: „191 straipsnio 3 dalimi“ → Lietuvos Respublikos energetikos įstatymas 191
Reference: „191 straipsnio 3 dalimi“ at 23 str. 6 d. 8 p.

---

## Lietuvos Respublikos gyvūnų gerovės ir apsaugos įstatymas
Citing article, whole:
20 straipsnis. Asmenų teisės ir pareigos
1. Asmuo privalo pasirūpinti arba pranešti kompetentingoms institucijoms, gyvūnų globėjams apie sužeistus, sergančius, bešeimininkius, bepriežiūrius gyvūnus, taip pat pranešti kompetentingoms institucijoms apie jam žinomus žiauraus elgesio su gyvūnais ar jų kankinimo atvejus.
2. Gyvūnų laikytojai privalo:
1) nuolat rūpintis gyvūnų gerove ir apsauga;
2) laikytis šio įstatymo ir kitų teisės aktų, reglamentuojančių gyvūnų gerovę ir apsaugą, reikalavimų;
3) užtikrinti, kad jų laikomi gyvūnai nekeltų grėsmės žmonių, kitų gyvūnų gyvybei, sveikatai ar turtui;
>>> 4) šio įstatymo vykdymą kontroliuojančių institucijų pareigūnams pareikalavus leisti tikrinti gyvūnus ir jų laikymo sąlygas, patalpas, teritoriją, įrangą, kurioje jie laikomi, transporto priemones, naudojamas gyvūnams vežti, su gyvūnų laikymu susijusius dokumentus ir informacines sistemas, taip pat leisti atlikti šio įstatymo [[21 straipsnio 3 dalies 3 punkte]] nustatytus veiksmus;
5) vykdyti kontroliuojančių institucijų pareigūnų nurodymus gyvūnų gerovės ir apsaugos srityje;
6) nepažeisti kitų asmenų teisių ir teisėtų interesų.
3. Gyvūnų globėjai turi teisę:
1) gauti su gyvūnų gerovės ir apsaugos užtikrinimu susijusią informaciją iš valstybės ir savivaldybių institucijų;
2) įtarę gyvūnų gerovės ir apsaugos reikalavimų pažeidimus, reikalauti iš kompetentingų valstybės ar savivaldybių institucijų atlikti patikrinimus ir juose dalyvauti;
3) bendradarbiauti su valstybės ir savivaldybių institucijomis sprendžiant gyvūnų gerovės ir apsaugos, žiauraus elgesio su gyvūnais prevencijos klausimus.
4. Gyvūnų savininkai ar laikytojai pagal teisės aktų reikalavimus privalo užtikrinti kačių, šunų, šeškų ir kitų pasiutligei imlių gyvūnų vakcinaciją nuo pasiutligės.
5. Gyvūno savininkas, laikytojas ar nukentėjęs asmuo nedelsdami turi pranešti Sveikatos apsaugos ministerijos įgaliotai institucijai ar Valstybinei maisto ir veterinarijos tarnybai, jeigu šuo, katė ar kitas pasiutligei imlus gyvūnas apkandžiojo, apdraskė ar kitaip sužeidė žmones.
6. Kai gyvūno augintinio savininkas nebegali daugiau suteikti gyvūnui augintiniui reikiamos priežiūros, jis privalo perduoti gyvūną augintinį naujam savininkui (įskaitant perdavimą gyvūnų globėjui), kuris privalės prižiūrėti gyvūną augintinį pagal šio įstatymo ir kitų teisės aktų reikalavimus. Gyvūno augintinio savininkas, nebegalintis suteikti gyvūnui augintiniui reikiamos priežiūros ir išnaudojęs visas galimybes perduoti gyvūną augintinį kitam savininkui ir išsaugoti jo gyvybę, gali kreiptis į veterinarijos gydytoją dėl nugaišinimo.
7. Draudžiama laikyti gyvūnus asmenims, įstatymų nustatyta tvarka pripažintiems neveiksniais šioje srityje. Asmenys, kurių veiksnumas šioje srityje apribotas, gali įsigyti, laikyti gyvūnus tik turėdami rūpintojo sutikimą.

Cited law (Lietuvos Respublikos gyvūnų gerovės ir apsaugos įstatymas), 21 straipsnis today:
21 straipsnis. Įstatymo vykdymo priežiūra ir atsakomybė už jo pažeidimus
1. Šio įstatymo reikalavimus pažeidę asmenys atsako Lietuvos Respublikos įstatymų nustatyta tvarka.
2. Šio įstatymo 3 straipsnio 9 dalies 13 punkte nustatyta valstybinė veterinarinė priežiūra gyvūnų gerovės srityje tiek, kiek ji nenustatyta Reglamente (ES) 2017/625, vyk […]
3. Šio įstatymo vykdymą kontroliuojančių institucijų pareigūnai turi teisę:
1) įeiti į gyvenamuosius ar negyvenamuosius pastatus ar kitas teritorijas, kuriuose yra laikomi gyvūnai, gavę to pastato ar teritorijos savininko sutikimą, ir atlikti tikrinimus, gauti ar paimti visą su tikrinimu susijusią informaciją ar įrodymus. Savininko ar šios dalies 2 punkte nurodyto teismo leidimo nereikia, kai, esant pakankamai duomenų, kad gyvenamajame, negyvenamajame pastate ar kitoje teritorijoje gyvūnui gresia suluošinimas ar žūtis, siekiama apsaugoti šį gyvūną nuo galimo suluošinimo ar žūties ir šio tikslo neįmanoma pasiekti kitomis priemonėmis;
2) patekti į gyvenamuosius ar negyvenamuosius pastatus ar kitas teritorijas, kur yra laikomi gyvūnai, ir atlikti tikrinimus, gauti ar paimti visą su tikrinimu susijusią informaciją ar įrodymus, su teismo leidimu, išduotu vadovaujantis šio straipsnio 4 dalimi, jeigu gyvūnų laikytojas, savininkas trukdo ar vengia, kad jo veikla būtų tikrinama, ir yra pagrindo manyti, kad jis pažeidžia šio įstatymo ir kitų teisės aktų, reglamentuojančių gyvūnų gerovę ir apsaugą, reikalavimus;
3) atlikti kontrolinius patikrinimus, ar asmenys, kurie pagal šio įstatymo 6 straipsnio 2 dalies nuostatas negali būti gyvūnų laikytojais, nepažeidžia draudimo laikyti gyvūnus;
4) nepažeisdami teisės aktų, reglamentuojančių asmens duomenų tvarkymą ir fizinių asmenų privataus gyvenimo neliečiamumą, fotografuoti, daryti garso ir vaizdo įrašus, imti dokumentus ar daryti jų kopijas, reikalingus jiems pavestoms funkcijoms atlikti;
5) teikti pranešimus, pareiškimus teisėsaugos institucijoms, kad asmenys būtų patraukti baudžiamojon atsakomybėn už šiame įstatyme ir kituose teisės aktuose nustatytų reikalavimų pažeidimus;
6) vykdydami šiuo įstatymu jiems pavestas funkcijas, pasitelkti kitų valstybės ir savivaldybės institucijų ir įstaigų pareigūnų pagalbą;
7) teisės aktuose nustatyta tvarka taikyti administracines nuobaudas, administracinio poveikio priemones ir priimti administracinius sprendimus;
8) perduoti bešeimininkius ar bepriežiūrius gyvūnus laikinajai globai ar gyvūnus, paimtus iš gyvūnų savininkų, laikytojų pagal šio įstatymo 4 straipsnio 5 dalį, gyvūnų globėjams ar kitiems gyvūnų laikytojams;
9) įstatyme nustatytais atvejais organizuoti iš gyvūnų savininkų, laikytojų paimtų gyvūnų nugaišinimo procedūrą.
4. Prašymas išduoti leidimą atlikti šio straipsnio 3 dalies 2 punkte nurodytus veiksmus pateikiamas apygardos administraciniam teismui. Apygardos administracinis teismas  […]
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
RESPUBLIKOS PREZIDENTAS ALGIRDAS BRAZAUSKAS
Lietuvos Respublikos
gyvūnų gerovės ir apsaugos įstatymo
priedas
ĮGYVENDINAMI EUROPOS SĄJUNGOS TEISĖS AKTAI
1. 2009 m. rugsėjo 24 d. Tarybos reglamentas (EB) Nr. 1099/2009 dėl žudomų gyvūnų apsaugos.
2. 2017 m. kovo 15 d. Europos Parlamento ir Tarybos reglamentas (ES) 2017/625 dėl oficialios kontrolės ir kitos oficialios veiklos, kuri vykdoma siekiant užtikrinti maist […]
Priedo pakeitimai:
Pakeitimai:
1.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos gyvūnų globos, laikymo ir naudojimo įstatymo 7, 9, 10, 12, 13, 14 straipsnių pakeitimo įstatymas
2.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos gyvūnų globos, laikymo ir naudojimo įstatymo 1, 2, 5, 7 straipsnių pakeitimo bei papildymo ir įstatymo papildymo 6(1) straipsniu įstatymas
3.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos gyvūnų globos, laikymo ir naudojimo įstatymo 2, 6-1 straipsnių pakeitimo ir papildymo įstatymas
4.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos gyvūnų globos, laikymo ir naudojimo įstatymo 2, 6(1) straipsnių pakeitimo ir papildymo įstatymas
5.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos gyvūnų globos, laikymo ir naudojimo įstatymo pakeitimo įstatymas
6.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos gyvūnų gerovės ir apsaugos įstatymo Nr. VIII-500 1, 2, 5 ir 17 straipsnių pakeitimo ir Įstatymo papildymo priedu įstatymas
7.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos gyvūnų gerovės ir apsaugos įstatymo Nr. VIII-500 4, 5 ir 20 straipsnių pakeitimo įstatymas
8.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos gyvūnų gerovės ir apsaugos įstatymo Nr. VIII-500 7 straipsnio pakeitimo įstatymas
9.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos gyvūnų gerovės ir apsaugos įstatymo Nr. VIII-500 2, 3, 4, 8, 20, 21 straipsnių ir priedo pakeitimo įstatymas
10.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos gyvūnų gerovės ir apsaugos įstatymo Nr. VIII-500 2 ir 3 straipsnių pakeitimo įstatymas
11.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos gyvūnų gerovės ir apsaugos įstatymo Nr. VIII-500 2, 4, 7, 9, 10 ir 12 straipsnių pakeitimo įstatymas
12.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos gyvūnų gerovės ir apsaugos įstatymo Nr. VIII-500 3 ir 7 straipsnių pakeitimo įstatymas
13.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos gyvūnų gerovės ir apsaugos įstatymo Nr. VIII-500 6 ir 21 straipsnių pakeitimo įstatymas
14.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos gyvūnų gerovės ir apsaugos įstatymo Nr. VIII-500 7 straipsnio pakeitimo įstatymas
15.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos gyvūnų gerovės ir apsaugos įstatymo Nr. VIII-500 1, 3 ir 21 straipsnių pakeitimo įstatymas
16.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos gyvūnų gerovės ir apsaugos įstatymo Nr. VIII-500 3 straipsnio pakeitimo įstatymas
17.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos gyvūnų gerovės ir apsaugos įstatymo Nr. VIII-500 4, 10, 12 ir 19 straipsnių pakeitimo įstatymas

OLDER EDITION (2020-07-10) of the cited article:
21 straipsnis. Įstatymo vykdymo priežiūra ir atsakomybė už jo pažeidimus
1. Šio įstatymo reikalavimus pažeidę asmenys atsako Lietuvos Respublikos įstatymų nustatyta tvarka.
2. Šio įstatymo 3 straipsnio 9 dalies 14 punkte nustatyta valstybinė veterinarinė priežiūra gyvūnų gerovės srityje tiek, kiek ji nenustatyta Reglamente (ES) 2017/625, vyk […]
3. Šio įstatymo vykdymą kontroliuojančių institucijų pareigūnai turi teisę:
1) įeiti į gyvenamuosius ar negyvenamuosius pastatus ar kitas teritorijas, kuriuose yra laikomi gyvūnai, gavę to pastato ar teritorijos savininko sutikimą, ir atlikti tikrinimus, gauti ar paimti visą su tikrinimu susijusią informaciją ar įrodymus;
2) patekti į gyvenamuosius ar negyvenamuosius pastatus ar kitas teritorijas, kur yra laikomi gyvūnai, ir atlikti tikrinimus, gauti ar paimti visą su tikrinimu susijusią informaciją ar įrodymus, su teismo leidimu, išduotu vadovaujantis šio straipsnio 4 dalimi, jeigu gyvūnų laikytojas, savininkas trukdo ar vengia, kad jo veikla būtų tikrinama, ir yra pagrindo manyti, kad jis pažeidžia šio įstatymo ir kitų teisės aktų, reglamentuojančių gyvūnų gerovę ir apsaugą, reikalavimus;
3) nepažeisdami teisės aktų, reglamentuojančių asmens duomenų tvarkymą ir fizinių asmenų privataus gyvenimo neliečiamumą, fotografuoti, daryti garso ir vaizdo įrašus, imti dokumentus ar daryti jų kopijas, reikalingus jiems pavestoms funkcijoms atlikti;
4) teikti pranešimus, pareiškimus teisėsaugos institucijoms, kad asmenys būtų patraukti baudžiamojon atsakomybėn už šiame įstatyme ir kituose teisės aktuose nustatytų reikalavimų pažeidimus;
5) vykdydami šiuo įstatymu jiems pavestas funkcijas, pasitelkti kitų valstybės ir savivaldybės institucijų ir įstaigų pareigūnų pagalbą;
6) teisės aktuose nustatyta tvarka taikyti administracines nuobaudas, administracinio poveikio priemones ir priimti administracinius sprendimus;
7) perduoti bešeimininkius ar bepriežiūrius gyvūnus laikinajai globai ar gyvūnus, paimtus iš gyvūnų savininkų, laikytojų pagal šio įstatymo 4 straipsnio 5 dalį, gyvūnų globėjams ar kitiems gyvūnų laikytojams;
8) įstatyme nustatytais atvejais organizuoti iš gyvūnų savininkų, laikytojų paimtų gyvūnų nugaišinimo procedūrą.
4. Prašymas išduoti leidimą atlikti šio straipsnio 3 dalies 2 punkte nurodytus veiksmus pateikiamas apygardos administraciniam teismui. Apygardos administracinis teismas  […]
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
RESPUBLIKOS PREZIDENTAS ALGIRDAS BRAZAUSKAS
Lietuvos Respublikos
gyvūnų gerovės ir apsaugos įstatymo
priedas
ĮGYVENDINAMI EUROPOS SĄJUNGOS TEISĖS AKTAI
1. 2009 m. rugsėjo 24 d. Tarybos reglamentas (EB) Nr. 1099/2009 dėl žudomų gyvūnų apsaugos.
2. 2017 m. kovo 15 d. Europos Parlamento ir Tarybos reglamentas (ES) 2017/625 dėl oficialios kontrolės ir kitos oficialios veiklos, kuri vykdoma siekiant užtikrinti maist […]
Priedo pakeitimai:
Pakeitimai:
1.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos gyvūnų globos, laikymo ir naudojimo įstatymo 7, 9, 10, 12, 13, 14 straipsnių pakeitimo įstatymas
2.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos gyvūnų globos, laikymo ir naudojimo įstatymo 1, 2, 5, 7 straipsnių pakeitimo bei papildymo ir įstatymo papildymo 6(1) straipsniu įstatymas
3.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos gyvūnų globos, laikymo ir naudojimo įstatymo 2, 6-1 straipsnių pakeitimo ir papildymo įstatymas
4.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos gyvūnų globos, laikymo ir naudojimo įstatymo 2, 6(1) straipsnių pakeitimo ir papildymo įstatymas
5.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos gyvūnų globos, laikymo ir naudojimo įstatymo pakeitimo įstatymas
6.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos gyvūnų gerovės ir apsaugos įstatymo Nr. VIII-500 1, 2, 5 ir 17 straipsnių pakeitimo ir Įstatymo papildymo priedu įstatymas
7.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos gyvūnų gerovės ir apsaugos įstatymo Nr. VIII-500 4, 5 ir 20 straipsnių pakeitimo įstatymas
8.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos gyvūnų gerovės ir apsaugos įstatymo Nr. VIII-500 7 straipsnio pakeitimo įstatymas
9.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos gyvūnų gerovės ir apsaugos įstatymo Nr. VIII-500 2, 3, 4, 8, 20, 21 straipsnių ir priedo pakeitimo įstatymas

OLDER EDITION (2020-07-10) of the citing provision (20 str. 2 d. 4 p.):
2. Gyvūnų laikytojai privalo:
1) nuolat rūpintis gyvūnų gerove ir apsauga;
2) laikytis šio įstatymo ir kitų teisės aktų, reglamentuojančių gyvūnų gerovę ir apsaugą, reikalavimų;
3) užtikrinti, kad jų laikomi gyvūnai nekeltų grėsmės žmonių, kitų gyvūnų gyvybei, sveikatai ar turtui;
4) šio įstatymo vykdymą kontroliuojančių institucijų pareigūnams pareikalavus leisti tikrinti gyvūnus ir jų laikymo sąlygas, patalpas, teritoriją, įrangą, kurioje jie laikomi, transporto priemones, naudojamas gyvūnams vežti, su gyvūnų laikymu susijusius dokumentus ir informacines sistemas, taip pat leisti atlikti šio įstatymo 21 straipsnio 3 dalies 3 punkte nustatytus veiksmus;
5) vykdyti kontroliuojančių institucijų pareigūnų nurodymus gyvūnų gerovės ir apsaugos srityje;
6) nepažeisti kitų asmenų teisių ir teisėtų interesų.

### fb678c4a43f5
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „21 straipsnio 3 dalies 3 punkte“ veda į  gyvūnų gerovės ir apsaugos įstatymas 21 str. 3 d. 3 p., bet tekstas, kuris ten buvo 2020-07-10 redakcijoje, dabar yra 21 str. 3 d. 4 p.
Reference: „21 straipsnio 3 dalies 3 punkte“ at 20 str. 2 d. 4 p.

---

## Lietuvos Respublikos branduolinės energijos įstatymas
Citing article, long: the part in question whole, the rest shortened:
23 straipsnis. Valstybinės atominės energetikos saugos inspekcijos viršininkas ir jo pavaduotojai
1. Valstybinei atominės energetikos saugos inspekcijai vadovauja viršininkas. Valstybinės atominės energetikos saugos inspekcijos viršininką šešeriems metams skiria ir iš […]
2. Kai Valstybinės atominės energetikos saugos inspekcijos viršininkas nepaskirtas arba kai jis laikinai (dėl laikinojo nedarbingumo, tarnybinės komandiruotės, atostogų a […]
3. Valstybinės atominės energetikos saugos inspekcijos viršininko pavaduotojų įgaliojimų trukmė yra susieta su Valstybinės atominės energetikos saugos inspekcijos viršini […]
4. Į Valstybinės atominės energetikos saugos inspekcijos viršininko ar viršininko pavaduotojų pareigas skiriami asmenys turi būti Lietuvos Respublikos piliečiai, turėti a […]
5. Valstybinės atominės energetikos saugos inspekcijos viršininko atlyginimas lygus keturiems, o viršininko pavaduotojų – trims ūkio subjektų, vykdančių branduolinės ener […]
6. Valstybinės atominės energetikos saugos inspekcijos viršininkui ir jo pavaduotojams tarnybinės nuobaudos skiriamos, jie skatinami, kasmetinės atostogos suteikiamos mut […]
7. Valstybinės atominės energetikos saugos inspekcijos viršininkas Ministro Pirmininko sprendimu, o viršininko pavaduotojai Valstybinės atominės energetikos saugos inspek […]
8. Valstybinės atominės energetikos saugos inspekcijos viršininkas ir viršininko pavaduotojai, eidami pareigas, privalo veikti nepriklausomai nuo branduolinės energetikos […]
9. Valstybinės atominės energetikos saugos inspekcijos viršininko įgaliojimai nutrūksta be atskiro Prezidento sprendimo, kai:
1) pasibaigia jo kadencija ir jis neskiriamas kitai kadencijai;
2) jis išrenkamas ar Seimo, Prezidento, Vyriausybės ar jų pritarimu paskiriamas į kitas pareigas;
3) jis miršta.
10. Valstybinės atominės energetikos saugos inspekcijos viršininką iš einamų pareigų Prezidentas Ministro Pirmininko teikimu atleidžia, kai:
1) jis atsistatydina;
2) jis netenka Lietuvos Respublikos pilietybės;
3) Vyriausybė nepritaria metinei Valstybinės atominės energetikos saugos inspekcijos veiklos ataskaitai;
4) jam įsiteisėja apkaltinamasis teismo nuosprendis ir paskiriama bausmė už baudžiamąjį nusižengimą nuosavybei, turtinėms teisėms ir turtiniams interesams, ekonomikai ir verslo tvarkai ar finansų sistemai arba bausmė, dėl kurios jis negali eiti savo pareigų;
5) paaiškėja, kad skiriant į pareigas jis pateikė suklastotus dokumentus arba nuslėpė ar pateikė tikrovės neatitinkančius duomenis, dėl kurių negalėjo būti skiriamas į pareigas;
6) jis padarė šiurkštų tarnybinį nusižengimą, nustatytą Valstybės tarnybos įstatyme ar šio straipsnio 8 dalyje;
7) jis nebeatitinka nepriekaištingos reputacijos reikalavimų;
8) paaiškėja bent viena iš aplinkybių, nurodytų šio įstatymo 50 straipsnio 3 dalyje;
9) jam panaikinamas leidimas dirbti ar susipažinti su įslaptinta informacija Valstybės ir tarnybos paslapčių įstatymo nustatyta tvarka;
10) jis dėl sveikatos būklės nebegali eiti savo pareigų.
11. Valstybinės atominės energetikos saugos inspekcijos viršininko pavaduotojo įgaliojimai nutrūksta be atskiro Ministro Pirmininko sprendimo, kai:
1) jis paskiriamas į kitas pareigas;
2) jis miršta.
>>> 12. Ministras Pirmininkas Valstybinės atominės energetikos saugos inspekcijos viršininko teikimu Valstybinės atominės energetikos saugos inspekcijos viršininko pavaduotojus atleidžia iš pareigų mutatis mutandis šio straipsnio [[10 dalyje]], išskyrus jos 3 punktą, nurodytais atvejais, taip pat pasikeitus Valstybinės atominės energetikos saugos inspekcijos viršininkui.
13. Šio straipsnio 10 dalies 10 punkte numatytu atveju klausimą dėl Valstybinės atominės energetikos saugos inspekcijos viršininko ar jo pavaduotojo atleidimo iš pareigų  […]
14. Valstybinės atominės energetikos saugos inspekcijos viršininko įgaliojimams nutrūkus šio straipsnio 9 dalies 1 punkte nustatytais pagrindais, o Valstybinės atominės e […]

Cited place: in the same article, shown above.

OLDER EDITION (2023-01-01) of the cited article:
23 straipsnis. Valstybinės atominės energetikos saugos inspekcijos valdymas
1. Valstybinei atominės energetikos saugos inspekcijai vadovauja viršininkas. Valstybinės atominės energetikos saugos inspekcijos viršininką šešeriems metams skiria Prezi […]
2. Valstybinės atominės energetikos saugos inspekcijos viršininko nesant, viršininko funkcijas laikinai atlieka Valstybinės atominės energetikos saugos inspekcijos viršin […]
3. Į Valstybinės atominės energetikos saugos inspekcijos viršininko ar viršininko pavaduotojų pareigas skiriami asmenys turi atitikti bendruosius reikalavimus, keliamus a […]
4. Valstybinės atominės energetikos saugos inspekcijos viršininko atlyginimas lygus keturiems, o viršininko pavaduotojų – trims ūkio subjektų, įstatymų nustatyta tvarka i […]
TAR pastaba. 2019 metais Valstybinės atominės energetikos saugos inspekcijos viršininko atlyginimas ir viršininko pavaduotojų atlyginimai, nustatyti 23 straipsnio 4 dalyj […]
5. Sprendimus dėl Valstybinės atominės energetikos saugos inspekcijos viršininko ir viršininko pavaduotojų atostogų ir komandiruočių priima Valstybinės atominės energetik […]
6. Valstybinės atominės energetikos saugos inspekcijos viršininkui drausminės nuobaudos (išskyrus drausminę nuobaudą – atleidimą iš pareigų) gali būti skiriamos Ministro  […]
7. Valstybinės atominės energetikos saugos inspekcijos viršininkas Ministro Pirmininko sprendimu, o viršininko pavaduotojai Valstybinės atominės energetikos saugos inspek […]
8. Valstybinės atominės energetikos saugos inspekcijos viršininkas teisės aktų nustatyta tvarka atsako už Valstybinės atominės energetikos saugos inspekcijos veiklos teis […]
1) atstovauja ir (ar) įgalioja atstovauti Valstybinei atominės energetikos saugos inspekcijai Lietuvos Respublikoje ir užsienyje;
2) tvirtina Valstybinės atominės energetikos saugos inspekcijos struktūrą, valstybės tarnautojų ir darbuotojų, dirbančių pagal darbo sutartis, (toliau kartu vadinami darb […]
3) tvirtina Valstybinės atominės energetikos saugos inspekcijos pareigybių, į kurias priimami (perkeliami) fiziniai asmenys privalo būti patikrinti dėl atitikties šio įst […]
4) priima į pareigas ir atleidžia iš pareigų Valstybinės atominės energetikos saugos inspekcijos darbuotojus, juos skatina ir skiria jiems nuobaudas;
5) tvirtina Valstybinės atominės energetikos saugos inspekcijos strateginį ir metinį veiklos planus;
6) tvirtina metinę Valstybinės atominės energetikos saugos inspekcijos veiklos ataskaitą ir finansinių ataskaitų rinkinį ir ne vėliau kaip iki kiekvienų metų gegužės 1 di […]
7) leidžia įsakymus ir tikrina, kaip jie vykdomi;
8) užtikrina, kad Valstybinės atominės energetikos saugos inspekcijos veikla vyktų pagal įstatymus ir kitus teisės aktus;
9) vykdo kitus šio įstatymo ir kitų teisės aktų jam suteiktus įgaliojimus.
9. Valstybinės atominės energetikos saugos inspekcijos viršininko ir viršininko pavaduotojų statusą reglamentuoja šis įstatymas. Lietuvos Respublikos valstybės tarnybos į […]
10. Valstybinės atominės energetikos saugos inspekcijos viršininkas ir viršininko pavaduotojai, eidami pareigas, privalo veikti nepriklausomai nuo branduolinės energetikos sektoriuje veikiančių asmenų, taip pat kitų institucijų, įstaigų ar organizacijų, užsiimančių branduolinės energetikos plėtra ar branduolinės energijos panaudojimu, įskaitant elektros energijos gamybą. Veiklos nepriklausomumas reiškia draudimą eiti juridinio asmens organo nario pareigas, eiti kitas apmokamas ar visuomenines pareigas, teikti paslaugas ar konsultacijas, išskyrus atliekant tiesiogines savo pareigas Valstybinėje atominės energetikos saugos inspekcijoje, ar kitą veiklą, dėl kurios atitinkamas branduolinės energetikos sektoriuje veikiantis asmuo, kita institucija, įstaiga ar organizacija įgytų ar galėtų įgyti nepagrįstą konkurencinį pranašumą prieš kitus atitinkamą veiklą vykdančius asmenis. Šio reikalavimo pažeidimas laikomas šiurkščiu pareigų pažeidimu.
11. Prezidentas Ministro Pirmininko teikimu Valstybinės atominės energetikos saugos inspekcijos viršininką atleidžia iš pareigų šiais atvejais:
1) atsistatydinus savo noru;
2) netekus Lietuvos Respublikos pilietybės;
3) pasibaigus kadencijai ir šio straipsnio 1 dalyje nustatyta tvarka paskyrus į pareigas naują Valstybinės atominės energetikos saugos inspekcijos viršininką arba pasibai […]
4) dalyvaujant su jo pareigomis nesuderinamoje veikloje, kaip tai nustatyta Valstybės tarnybos įstatyme;
5) jeigu Vyriausybė nepritaria metinei Valstybinės atominės energetikos saugos inspekcijos veiklos ataskaitai;
6) įsiteisėjus teismo nuosprendžiui, kuriuo jam paskirta bausmė už sunkų ar labai sunkų nusikaltimą, nusikalstamą veiką valstybės tarnybai ir viešiesiems interesams ar ko […]
7) paaiškėjus, kad skiriant į pareigas jis pateikė suklastotus dokumentus arba nuslėpė ar pateikė tikrovės neatitinkančius duomenis, dėl kurių negalėjo būti skiriamas į p […]
8) jeigu jis šiurkščiai pažeidžia savo pareigas. Šiurkščiu pažeidimu laikomas toks Valstybinės atominės energetikos saugos inspekcijos viršininko ar viršininko pavaduotoj […]
9) įstatymų nustatyta tvarka atėmus specialiąją teisę ar teises, susijusias su jo tiesioginėmis pareigomis.
12. Prezidentas Ministro Pirmininko teikimu gali atleisti Valstybinės atominės energetikos saugos inspekcijos viršininką iš pareigų, jeigu dėl laikinojo nedarbingumo jis  […]
13. Ministras Pirmininkas Valstybinės atominės energetikos saugos inspekcijos viršininko teikimu Valstybinės atominės energetikos saugos inspekcijos viršininko pavaduotoj […]
14. Valstybinės atominės energetikos saugos inspekcijos vidaus darbo tvarką nustato Valstybinės atominės energetikos saugos inspekcijos viršininko tvirtinami Valstybinės  […]

OLDER EDITION (2023-01-01) of the citing provision (23 str. 12 d.):
13. Ministras Pirmininkas Valstybinės atominės energetikos saugos inspekcijos viršininko teikimu Valstybinės atominės energetikos saugos inspekcijos viršininko pavaduotojus atleidžia iš pareigų šio straipsnio 11 dalies 1, 2, 4, 6, 7, 8 ir 9 punktuose nurodytais atvejais, pasibaigus kadencijai ir į šias pareigas paskyrus naują Valstybinės atominės energetikos saugos inspekcijos viršininko pavaduotoją arba pasibaigus kadencijai ir nepaskyrus į pareigas naujo Valstybinės atominės energetikos saugos inspekcijos viršininko pavaduotojo per šio straipsnio 2 dalyje nustatytą terminą, taip pat gali atleisti iš pareigų šio straipsnio 12 dalyje nurodytu atveju ir pagrindais.

### f429ef71a85e
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „10 dalyje“ veda į  branduolinės energijos įstatymas 23 str. 10 d., bet tekstas, kuris ten buvo 2023-01-01 redakcijoje, dabar yra 23 str. 8 d.
Reference: „10 dalyje“ at 23 str. 12 d.

---

## Lietuvos Respublikos pašarų įstatymas
Citing article, whole:
3 straipsnis. Pagrindinės šio įstatymo sąvokos
1. Genetiškai modifikuotas pašaras – kaip apibrėžta Reglamento (EB) Nr. 1829/2003 2 straipsnio 7 punkte.
>>> 2. Gyvūnas – kaip apibrėžta 2016 m. kovo 29 d. Europos Parlamento ir Tarybos reglamento (ES) 2016/429 dėl užkrečiamųjų gyvūnų ligų, kuriuo iš dalies keičiami ir panaikinami tam tikri gyvūnų sveikatos srities aktai („Gyvūnų sveikatos teisės aktas“), 4 straipsnio 1 punkte.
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
16. Pašarų ūkio subjekto patvirtinimas – teisės vykdyti veiklą, nurodytą šio įstatymo 5 straipsnio 4 dalyje, suteikimas pašarų ūkio subjektui ir jo įtraukimas į Lietuvos Respublikos pašarų ūkio subjektų registrą.
17. Pašarų ūkio subjekto registravimas – teisės vykdyti kitą negu šio įstatymo 5 straipsnio 4 dalyje nurodytą pašarų tvarkymo veiklą suteikimas pašarų ūkio subjektui ir jo įtraukimas į Pašarų ūkio subjektų registrą.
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

### x55cedc9718c
Tool says: the date of a cited EU act differs from other citations.
Details: cituojamo akto data ar numeris nesutampa | cited: 2016-03-29, key: ['EU', 'reglament', '2016/429'], issuer: gyvūnas kaip apibrėžta, dates: {'2016-03-09': 1, '2016-03-29': 1}
