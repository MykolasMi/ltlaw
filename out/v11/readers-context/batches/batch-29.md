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

## Geležinkelių transporto kodeksas
Citing article, long: the part in question whole, the rest shortened:
7^1 straipsnis. Geležinkelių transporto rinkos reguliavimo pagrindai
1. Rinkos reguliuotojo funkcijos yra šios:
1) savo iniciatyva ar pagal pareiškėjų skundus privaloma išankstine ne teismo tvarka nagrinėti viešosios geležinkelių infrastruktūros valdytojo, geležinkelių paslaugų įre […]
2) vykdyti viešosios geležinkelių infrastruktūros valdytojo, prireikus geležinkelio įmonių (vežėjų) ir geležinkelių paslaugų įrenginių operatorių apskaitos atskyrimo, vie […]
3) atlikti Lietuvos geležinkelių transporto paslaugų rinkos stebėseną ir, vadovaujantis Reglamentu (ES) Nr. 2015/1100, teikti Europos Komisijai geležinkelių transporto pa […]
4) bendradarbiauti su Lietuvos Respublikos institucijomis, Europos Sąjungos valstybių narių rinkos reguliuotojais, pagal kompetenciją dalyvauti tarptautinių organizacijų  […]
5) vykdyti vežimo geležinkelių transportu rinkos segmentų nustatymo priežiūrą;
6) šio Kodekso pagrindu priimti teisės aktus, atlikti kitas šiame Kodekse ir kituose teisės aktuose, reglamentuojančiuose geležinkelių transporto veiklą, geležinkelių tra […]
7) vykdyti šio Kodekso 25^2 straipsnio 3 dalyje nustatyta tvarka viešosios geležinkelių infrastruktūros valdytojo nustatytų kriterijų, kuriais remiantis yra nustatoma, ka […]
8) rinkos reguliuotojas vykdo iš viešosios geležinkelių infrastruktūros valdymo veiklos gautų pajamų, įskaitant valstybės biudžeto lėšas, finansinius srautus, vertikalios […]
9) šio Kodekso aštuntajame skirsnyje nustatyta tvarka skirti sankcijas (įspėjimą arba baudą) už tiesiogiai taikomų Europos Sąjungos teisės aktų, reglamentuojančių geležin […]
2. Rinkos reguliuotojas, nagrinėdamas pareiškėjų skundus, ne vėliau kaip per 42 dienas nuo dienos, kurią buvo gauta visa atitinkamam skundui nagrinėti reikalinga medžiaga […]
3. Rinkos reguliuotojo sprendimai ar jų nepriėmimas per nustatytą terminą gali būti skundžiami teismui. Skundo dėl rinkos reguliuotojo sprendimo padavimas teismui nesusta […]
4. Rinkos reguliuotojo teisės:
1) rinkos reguliuotojas turi teisę gauti iš viešosios geležinkelių infrastruktūros valdytojo, geležinkelių paslaugų įrenginių operatorių, geležinkelio įmonių (vežėjų), in […]
2) rinkos reguliuotojas, vykdydamas specialiųjų viešosios geležinkelių infrastruktūros valdytojo, prireikus paslaugų įrenginių operatorių ir geležinkelio įmonių (vežėjų)  […]
3) stebėtojo teisėmis dalyvauti viešosios geležinkelių infrastruktūros valdytojo ir pareiškėjų konsultacijose ir Europos Sąjungos valstybių narių geležinkelių infrastrukt […]
5. Rinkos reguliuotojo pareigos:
1) rinkos reguliuotojas privalo ne rečiau kaip kartą per dvejus metus konsultuotis su keleivių, bagažo ir (ar) krovinių vežimo geležinkelių transportu paslaugų naudotojų  […]
2) rinkos reguliuotojas privalo savo interneto svetainėje paskelbti savo inicijuoto ir (arba) atlikto viešosios geležinkelių infrastruktūros valdytojo, geležinkelių pasla […]
3) rinkos reguliuotojas privalo saugoti atliekant šiame straipsnyje nustatytas funkcijas sužinotas komercines ir profesines paslaptis ir gali jas naudoti tik tiems tiksla […]
4) jeigu vykdydamas specialiųjų viešosios geležinkelių infrastruktūros valdytojo, prireikus paslaugų įrenginių operatorių ir geležinkelio įmonių (vežėjų) apskaitos atskyr […]
6. Ūkio subjektų komercinių ir profesinių paslapčių apsaugos principai:
1) ūkio subjektai, norėdami, kad jų komercinės ar profesinės paslaptys nebūtų paviešintos arba nebūtų pateiktos tretiesiems asmenims, teikdami dokumentus ar kitą informac […]
2) jeigu ūkio subjektas pateikia prašymą, bet nenurodo, kuri konkreti informacija turi būti laikoma ūkio subjekto komercine ar profesine paslaptimi, rinkos reguliuotojas  […]
3) jeigu ūkio subjektas nepateikia prašymo, laikoma, kad rinkos reguliuotojo apie ūkio subjektą turima informacija nėra komercinę paslaptį sudaranti informacija;
4) viešinamas ir tretiesiems asmenims gali būti pateikiamas rinkos reguliuotojo parengtas išrašas be ūkio subjekto komercinę ir profesinę paslaptį sudarančios informacijo […]
5) už ūkio subjektų komercinių ar profesinių paslapčių atskleidimą rinkos reguliuotojas atsako Civilinio kodekso ir Lietuvos Respublikos baudžiamojo kodekso nustatyta tva […]
7. Rinkos reguliuotojo bendradarbiavimo principai:
1) rinkos reguliuotojas bendradarbiauja su atitinkamos Europos Sąjungos valstybės narės rinkos reguliuotoju priimant bendrus sprendimus dėl teisės naudotis geležinkelių i […]
2) rinkos reguliuotojas, suderinęs su geležinkelių transporto eismo saugos institucija, patvirtina rinkos reguliuotojo bendradarbiavimo su Lietuvos Respublikos ir kitų Eu […]
3) rinkos reguliuotojas privalo pateikti Europos Komisijai, kitų Europos Sąjungos valstybių narių rinkos reguliuotojams informaciją, jeigu šie pagrįstai jos pareikalauja;
4) rinkos reguliuotojas keičiasi su kitų Europos Sąjungos valstybių narių rinkos reguliuotojais informacija apie savo darbą, sprendimų priėmimo principus ir praktiką, atl […]
5) rinkos reguliuotojas kartu su kitų Europos Sąjungos valstybių narių rinkos reguliuotojais dalyvauja nustatant bendrus sprendimų, kai nagrinėjamas skundas dėl teisės na […]
8. Rinkos reguliuotojo funkcijų finansavimo tvarka:
1) rinkos reguliuotojo funkcijos finansuojamos iš geležinkelio įmonių (vežėjų) mokamų įmokų ir valstybės biudžeto lėšų; geležinkelio įmonės (vežėjo) įmoka apskaičiuojama pagal šios geležinkelio įmonės (vežėjo) praėjusių metų faktinę darbo Lietuvos Respublikos geležinkelių tinkle apimtį bruto tonkilometriais; šios įmokos dydis yra 14 eurų už vieną milijoną bruto tonkilometrių; šios įmokos dydis indeksuojamas kiekvienais metais, pasibaigus mokestiniam laikotarpiui, taikant indeksavimo koeficientą, kuris nustatomas Valstybės duomenų agentūros apskaičiuotą ir Oficialiosios statistikos portale paskelbtą mokestinių metų vartotojų kainų indeksą dalijant iš šimto. Mokestinių metų vartotojų kainų indeksas nustatomas kiekvienų mokestinių metų gruodžio mėnesio kainas palyginus su praėjusių metų gruodžio mėnesio kainomis;
>>> 2) geležinkelio įmonės (vežėjai) iki kiekvienų metų kovo 10 dienos apskaičiuoja ir pateikia rinkos reguliuotojui duomenis apie praėjusių metų faktinę darbo Lietuvos Respublikos geležinkelių tinkle apimtį bruto tonkilometriais ir planuojamą einamųjų metų darbo Lietuvos Respublikos geležinkelių tinkle apimtį bruto tonkilometriais; remdamasis šiais duomenimis, rinkos reguliuotojas apskaičiuoja šios dalies [[1 punkte]] nurodytas įmokas ir iki kiekvienų metų kovo 31 dienos informuoja geležinkelio įmones (vežėjus) apie jų kiekvieną ketvirtį mokėtiną įmokų sumą; jeigu informavus geležinkelio įmones (vežėjus) apie jų kiekvieną ketvirtį mokėtinas įmokų sumas duomenys apie faktinę darbo Lietuvos Respublikos geležinkelių tinkle apimtį bruto tonkilometriais pasikeičia, įmokų dydžiai perskaičiuojami ir apie perskaičiuotų įmokų dydžius, susidariusias įmokų permokas ar nepriemokas geležinkelio įmonės (vežėjai) informuojamos (informuojami) ne vėliau kaip per 15 darbo dienų nuo patikslintų duomenų apie faktinę darbo Lietuvos Respublikos geležinkelių tinkle apimtį bruto tonkilometriais gavimo dienos;
>>> 3) geležinkelio įmonės (vežėjai) privalo pervesti po ketvirtadalį šios dalies [[2 punkte]] nurodytos einamųjų metų įmokos sumos į rinkos reguliuotojo sąskaitą kiekvieną einamųjų metų ketvirtį, bet ne vėliau kaip iki kito ketvirčio pirmojo mėnesio paskutinės dienos; perskaičiavus įmokas, įmokų permokos ir nepriemokos įskaičiuojamos į kitą ketvirtį mokėtinas įmokas;
>>> 4) geležinkelio įmonėms (vežėjams), laiku nesumokėjusioms (nesumokėjusiems) šios dalies [[1 punkte]] nurodytos įmokos, skaičiuojami 0,05 procento dydžio delspinigiai už kiekvieną mokėjimo termino praleidimo dieną; geležinkelio įmonės (vežėjai), sumokėjusios (sumokėję) delspinigius, neatleidžiamos (neatleidžiami) nuo pareigos sumokėti visą laiku nesumokėtą įmokų sumą;
5) rinkos reguliuotojas pagal šią dalį gautas įmokas privalo įmokėti į valstybės biudžetą ir jas tvarkyti Lietuvos Respublikos biudžeto sandaros įstatyme nustatyta tvarka;
6) geležinkelio įmonių (vežėjų) sumokėtos įmokos naudojamos tik rinkos reguliuotojo funkcijoms finansuoti.
TAR pastaba. 7^1 straipsnio 10 dalies 1 punkto nuostatos taikomos finansuojant geležinkelių transporto rinkos reguliuotojo veiklą 2026 metais ir vėlesniais kalendoriniais metais.

Cited place: in the same article, shown above.

OLDER EDITION (2025-06-01) of the cited article:
7^1 straipsnis. Geležinkelių transporto rinkos reguliavimo pagrindai
1. Rinkos reguliuotojo funkcijos yra šios:
1) savo iniciatyva ar pagal pareiškėjų skundus privaloma išankstine ne teismo tvarka nagrinėti viešosios geležinkelių infrastruktūros valdytojo, geležinkelių paslaugų įre […]
2) vykdyti viešosios geležinkelių infrastruktūros valdytojo, prireikus geležinkelio įmonių (vežėjų) ir geležinkelių paslaugų įrenginių operatorių apskaitos atskyrimo, vie […]
3) atlikti Lietuvos geležinkelių transporto paslaugų rinkos stebėseną ir, vadovaujantis Reglamentu (ES) Nr. 2015/1100, teikti Europos Komisijai geležinkelių transporto pa […]
4) bendradarbiauti su Lietuvos Respublikos institucijomis, Europos Sąjungos valstybių narių rinkos reguliuotojais, pagal kompetenciją dalyvauti tarptautinių organizacijų  […]
5) vykdyti vežimo geležinkelių transportu rinkos segmentų nustatymo priežiūrą;
6) šio Kodekso pagrindu priimti teisės aktus, atlikti kitas šiame Kodekse ir kituose teisės aktuose, reglamentuojančiuose geležinkelių transporto veiklą, geležinkelių tra […]
7) vykdyti šio Kodekso 25^2 straipsnio 3 dalyje nustatyta tvarka viešosios geležinkelių infrastruktūros valdytojo nustatytų kriterijų, kuriais remiantis yra nustatoma, ka […]
8) rinkos reguliuotojas vykdo iš viešosios geležinkelių infrastruktūros valdymo veiklos gautų pajamų, įskaitant valstybės biudžeto lėšas, finansinius srautus, vertikalios […]
2. Rinkos reguliuotojas, nagrinėdamas pareiškėjų skundus, ne vėliau kaip per 42 dienas nuo dienos, kurią buvo gauta visa atitinkamam skundui nagrinėti reikalinga medžiaga […]
3. Sankcijų skyrimo ūkio subjektams principai:
1) rinkos reguliuotojas ūkio subjektui turi teisę skirti iki 15 000 eurų baudą, o jeigu toks pažeidimas yra trunkamasis arba tęstinis, – iki 1 500 eurų baudą už kiekvieną […]
2) jeigu šio straipsnio 3 dalies 1 punkte nurodytas pažeidimas yra mažareikšmis, rinkos reguliuotojas turi teisę ūkio subjektui skirti įspėjimą;
3) skiriant ūkio subjektui sankciją, atsižvelgiama į pažeidimu padarytos žalos dydį, pažeidimo trukmę, ūkio subjekto atsakomybę lengvinančias ir (ar) sunkinančias aplinky […]
4) atsakomybę lengvinančiomis aplinkybėmis laikoma tai, kad ūkio subjektas, padaręs pažeidimą, savo noru užkirto kelią žalingoms pažeidimo pasekmėms arba padėjo rinkos re […]
5) atsakomybę sunkinančiomis aplinkybėmis laikoma tai, kad ūkio subjektas trukdė rinkos reguliuotojo įgaliotiems pareigūnams atlikti pareigas arba slėpė padarytą pažeidim […]
6) už tą patį pažeidimą gali būti skiriama tik viena sankcija; sankcijos skyrimas neatleidžia ūkio subjekto, kuriam paskirta sankcija, nuo rinkos reguliuotojo sprendimo,  […]
7) už pažeidimą, nuo kurio padarymo dienos praėjo daugiau kaip penkeri metai, sankcija negali būti skiriama;
8) sankcijų dydžio nustatymo ir skyrimo tvarką nustato Vyriausybė.
4. Ūkio subjektui paskirtos sankcijos vykdymas:
1) ūkio subjektas rinkos reguliuotojo paskirtą baudą privalo sumokėti į valstybės biudžetą ne vėliau kaip per tris mėnesius nuo rinkos reguliuotojo sprendimo skirti ūkio  […]
2) jeigu yra rašytinis ūkio subjekto prašymas pratęsti baudos mokėjimo terminą, kadangi jis dėl objektyvių priežasčių negali sumokėti baudos, rinkos reguliuotojas turi te […]
3) ūkio subjekto nesumokėta bauda išieškoma į valstybės biudžetą; rinkos reguliuotojo sprendimas priverstinai išieškoti baudą yra vykdomasis dokumentas, kuris pateikiamas […]
5. Rinkos reguliuotojo sprendimai ar jų nepriėmimas per nustatytą terminą gali būti skundžiami teismui. Skundo dėl rinkos reguliuotojo sprendimo padavimas teismui nesusta […]
6. Rinkos reguliuotojo teisės:
1) rinkos reguliuotojas turi teisę gauti iš viešosios geležinkelių infrastruktūros valdytojo, geležinkelių paslaugų įrenginių operatorių, geležinkelio įmonių (vežėjų), in […]
2) rinkos reguliuotojas, vykdydamas specialiųjų viešosios geležinkelių infrastruktūros valdytojo, prireikus paslaugų įrenginių operatorių ir geležinkelio įmonių (vežėjų)  […]
3) stebėtojo teisėmis dalyvauti viešosios geležinkelių infrastruktūros valdytojo ir pareiškėjų konsultacijose ir Europos Sąjungos valstybių narių geležinkelių infrastrukt […]
7. Rinkos reguliuotojo pareigos:
1) rinkos reguliuotojas privalo ne rečiau kaip kartą per dvejus metus konsultuotis su keleivių, bagažo ir (ar) krovinių vežimo geležinkelių transportu paslaugų naudotojų  […]
2) rinkos reguliuotojas privalo savo interneto svetainėje paskelbti savo inicijuoto ir (arba) atlikto viešosios geležinkelių infrastruktūros valdytojo, geležinkelių pasla […]
3) rinkos reguliuotojas privalo saugoti atliekant šiame straipsnyje nustatytas funkcijas sužinotas komercines ir profesines paslaptis ir gali jas naudoti tik tiems tiksla […]
4) jeigu vykdydamas specialiųjų viešosios geležinkelių infrastruktūros valdytojo, prireikus paslaugų įrenginių operatorių ir geležinkelio įmonių (vežėjų) apskaitos atskyr […]
8. Ūkio subjektų komercinių ir profesinių paslapčių apsaugos principai:
1) ūkio subjektai, norėdami, kad jų komercinės ar profesinės paslaptys nebūtų paviešintos arba nebūtų pateiktos tretiesiems asmenims, teikdami dokumentus ar kitą informaciją rinkos reguliuotojui ar sužinoję, kad rinkos reguliuotojas turi dokumentų ar kitos informacijos, sudarančios jų komercinę ar profesinę paslaptį, turi pateikti rinkos reguliuotojui prašymą dėl jų komercinių ar profesinių paslapčių apsaugos (toliau šioje dalyje – prašymas). Prašyme turi būti nurodyta, kurią informaciją rinkos reguliuotojas turėtų laikyti ūkio subjekto komercine ar profesine paslaptimi. Rinkos reguliuotojas ne vėliau kaip per 10 dienų nuo prašymo gavimo dienos priima sprendimą dėl prašymo arba paprašo patikslinti prašymą pagal šio straipsnio 8 dalies 2 punktą ir apie tai praneša ūkio subjektui;
2) jeigu ūkio subjektas pateikia prašymą, bet nenurodo, kuri konkreti informacija turi būti laikoma ūkio subjekto komercine ar profesine paslaptimi, rinkos reguliuotojas gali įpareigoti prašymą pateikusį ūkio subjektą ne vėliau kaip per 30 dienų patikslinti prašymą nurodant šią informaciją. Rinkos reguliuotojas ne vėliau kaip per 10 dienų nuo patikslinto prašymo gavimo dienos priima sprendimą dėl prašymo. Jeigu per rinkos reguliuotojo nurodytą terminą ūkio subjektas nenurodo, kuri konkreti informacija turi būti laikoma komercine ar profesine paslaptimi, laikoma, kad ūkio subjektas nėra pateikęs prašymo;
3) jeigu ūkio subjektas nepateikia prašymo, laikoma, kad rinkos reguliuotojo apie ūkio subjektą turima informacija nėra komercinę paslaptį sudaranti informacija;
4) viešinamas ir tretiesiems asmenims gali būti pateikiamas rinkos reguliuotojo parengtas išrašas be ūkio subjekto komercinę ir profesinę paslaptį sudarančios informacijos;
5) už ūkio subjektų komercinių ar profesinių paslapčių atskleidimą rinkos reguliuotojas atsako Civilinio kodekso ir Lietuvos Respublikos baudžiamojo kodekso nustatyta tvarka.
9. Rinkos reguliuotojo bendradarbiavimo principai:
1) rinkos reguliuotojas bendradarbiauja su atitinkamos Europos Sąjungos valstybės narės rinkos reguliuotoju priimant bendrus sprendimus dėl teisės naudotis geležinkelių i […]
2) rinkos reguliuotojas, suderinęs su geležinkelių transporto eismo saugos institucija, patvirtina rinkos reguliuotojo bendradarbiavimo su Lietuvos Respublikos ir kitų Eu […]
3) rinkos reguliuotojas privalo pateikti Europos Komisijai, kitų Europos Sąjungos valstybių narių rinkos reguliuotojams informaciją, jeigu šie pagrįstai jos pareikalauja;
4) rinkos reguliuotojas keičiasi su kitų Europos Sąjungos valstybių narių rinkos reguliuotojais informacija apie savo darbą, sprendimų priėmimo principus ir praktiką, atl […]
5) rinkos reguliuotojas kartu su kitų Europos Sąjungos valstybių narių rinkos reguliuotojais dalyvauja nustatant bendrus sprendimų, kai nagrinėjamas skundas dėl teisės na […]
10. Rinkos reguliuotojo funkcijų finansavimo tvarka:
1) rinkos reguliuotojo funkcijos finansuojamos iš geležinkelio įmonių (vežėjų) mokamų įmokų; geležinkelio įmonės (vežėjo) įmoka apskaičiuojama pagal šios įmonės (vežėjo)  […]
2) geležinkelio įmonės (vežėjai) iki kiekvienų metų kovo 10 dienos apskaičiuoja ir pateikia rinkos reguliuotojui duomenis apie praėjusių metų faktinę darbo Lietuvos Respu […]
3) geležinkelio įmonės (vežėjai) privalo pervesti po ketvirtadalį šios dalies 2 punkte nurodytos einamųjų metų įmokos sumos į rinkos reguliuotojo sąskaitą kiekvieną einam […]
4) geležinkelio įmonėms (vežėjams), laiku nesumokėjusioms (nesumokėjusiems) šios dalies 1 punkte nurodytos įmokos, skaičiuojami 0,05 procento dydžio delspinigiai už kiekv […]
5) rinkos reguliuotojas pagal šią dalį gautas įmokas privalo įmokėti į valstybės biudžetą ir jas tvarkyti Lietuvos Respublikos biudžeto sandaros įstatyme nustatyta tvarka […]
6) geležinkelio įmonių (vežėjų) sumokėtos įmokos naudojamos tik rinkos reguliuotojo funkcijoms finansuoti.
TAR pastaba. 7^1 straipsnio 10 dalies nuostatos yra taikomos apskaičiuojant ir mokant 2017 metų ir vėlesnių metų geležinkelio įmonių (vežėjų) įmokas.

OLDER EDITION (2025-06-01) of the citing provision (7^1 str. 8 d. 2 p.):
10. Rinkos reguliuotojo funkcijų finansavimo tvarka:
1) rinkos reguliuotojo funkcijos finansuojamos iš geležinkelio įmonių (vežėjų) mokamų įmokų; geležinkelio įmonės (vežėjo) įmoka apskaičiuojama pagal šios įmonės (vežėjo) praėjusių metų faktinę darbo Lietuvos Respublikos geležinkelių tinkle apimtį bruto tonkilometriais; šios įmokos dydis yra 10 eurų už vieną milijoną bruto tonkilometrių;
2) geležinkelio įmonės (vežėjai) iki kiekvienų metų kovo 10 dienos apskaičiuoja ir pateikia rinkos reguliuotojui duomenis apie praėjusių metų faktinę darbo Lietuvos Respublikos geležinkelių tinkle apimtį bruto tonkilometriais; remdamasis šiais duomenimis, rinkos reguliuotojas apskaičiuoja šios dalies 1 punkte nurodytas įmokas ir iki kiekvienų metų kovo 31 dienos informuoja geležinkelio įmones (vežėjus) apie jų kiekvieną ketvirtį mokėtiną įmokų sumą; jeigu informavus geležinkelio įmones (vežėjus) apie jų kiekvieną ketvirtį mokėtinas įmokų sumas duomenys apie faktinę darbo Lietuvos Respublikos geležinkelių tinkle apimtį bruto tonkilometriais pasikeičia, įmokų dydžiai perskaičiuojami ir apie perskaičiuotų įmokų dydžius, susidariusias įmokų permokas ar nepriemokas geležinkelio įmonės (vežėjai) informuojamos (informuojami) ne vėliau kaip per 15 darbo dienų nuo patikslintų duomenų apie faktinę darbo Lietuvos Respublikos geležinkelių tinkle apimtį bruto tonkilometriais gavimo dienos;
3) geležinkelio įmonės (vežėjai) privalo pervesti po ketvirtadalį šios dalies 2 punkte nurodytos einamųjų metų įmokos sumos į rinkos reguliuotojo sąskaitą kiekvieną einamųjų metų ketvirtį, bet ne vėliau kaip iki kito ketvirčio pirmojo mėnesio paskutinės dienos; perskaičiavus įmokas, įmokų permokos ir nepriemokos įskaičiuojamos į kitą ketvirtį mokėtinas įmokas;
4) geležinkelio įmonėms (vežėjams), laiku nesumokėjusioms (nesumokėjusiems) šios dalies 1 punkte nurodytos įmokos, skaičiuojami 0,05 procento dydžio delspinigiai už kiekvieną mokėjimo termino praleidimo dieną; geležinkelio įmonės (vežėjai), sumokėjusios (sumokėję) delspinigius, neatleidžiamos (neatleidžiami) nuo pareigos sumokėti visą laiku nesumokėtą įmokų sumą;
5) rinkos reguliuotojas pagal šią dalį gautas įmokas privalo įmokėti į valstybės biudžetą ir jas tvarkyti Lietuvos Respublikos biudžeto sandaros įstatyme nustatyta tvarka;
6) geležinkelio įmonių (vežėjų) sumokėtos įmokos naudojamos tik rinkos reguliuotojo funkcijoms finansuoti.
TAR pastaba. 7^1 straipsnio 10 dalies nuostatos yra taikomos apskaičiuojant ir mokant 2017 metų ir vėlesnių metų geležinkelio įmonių (vežėjų) įmokas.

OLDER EDITION (2025-06-01) of the citing provision (7^1 str. 8 d. 3 p.):
10. Rinkos reguliuotojo funkcijų finansavimo tvarka:
1) rinkos reguliuotojo funkcijos finansuojamos iš geležinkelio įmonių (vežėjų) mokamų įmokų; geležinkelio įmonės (vežėjo) įmoka apskaičiuojama pagal šios įmonės (vežėjo) praėjusių metų faktinę darbo Lietuvos Respublikos geležinkelių tinkle apimtį bruto tonkilometriais; šios įmokos dydis yra 10 eurų už vieną milijoną bruto tonkilometrių;
2) geležinkelio įmonės (vežėjai) iki kiekvienų metų kovo 10 dienos apskaičiuoja ir pateikia rinkos reguliuotojui duomenis apie praėjusių metų faktinę darbo Lietuvos Respublikos geležinkelių tinkle apimtį bruto tonkilometriais; remdamasis šiais duomenimis, rinkos reguliuotojas apskaičiuoja šios dalies 1 punkte nurodytas įmokas ir iki kiekvienų metų kovo 31 dienos informuoja geležinkelio įmones (vežėjus) apie jų kiekvieną ketvirtį mokėtiną įmokų sumą; jeigu informavus geležinkelio įmones (vežėjus) apie jų kiekvieną ketvirtį mokėtinas įmokų sumas duomenys apie faktinę darbo Lietuvos Respublikos geležinkelių tinkle apimtį bruto tonkilometriais pasikeičia, įmokų dydžiai perskaičiuojami ir apie perskaičiuotų įmokų dydžius, susidariusias įmokų permokas ar nepriemokas geležinkelio įmonės (vežėjai) informuojamos (informuojami) ne vėliau kaip per 15 darbo dienų nuo patikslintų duomenų apie faktinę darbo Lietuvos Respublikos geležinkelių tinkle apimtį bruto tonkilometriais gavimo dienos;
3) geležinkelio įmonės (vežėjai) privalo pervesti po ketvirtadalį šios dalies 2 punkte nurodytos einamųjų metų įmokos sumos į rinkos reguliuotojo sąskaitą kiekvieną einamųjų metų ketvirtį, bet ne vėliau kaip iki kito ketvirčio pirmojo mėnesio paskutinės dienos; perskaičiavus įmokas, įmokų permokos ir nepriemokos įskaičiuojamos į kitą ketvirtį mokėtinas įmokas;
4) geležinkelio įmonėms (vežėjams), laiku nesumokėjusioms (nesumokėjusiems) šios dalies 1 punkte nurodytos įmokos, skaičiuojami 0,05 procento dydžio delspinigiai už kiekvieną mokėjimo termino praleidimo dieną; geležinkelio įmonės (vežėjai), sumokėjusios (sumokėję) delspinigius, neatleidžiamos (neatleidžiami) nuo pareigos sumokėti visą laiku nesumokėtą įmokų sumą;
5) rinkos reguliuotojas pagal šią dalį gautas įmokas privalo įmokėti į valstybės biudžetą ir jas tvarkyti Lietuvos Respublikos biudžeto sandaros įstatyme nustatyta tvarka;
6) geležinkelio įmonių (vežėjų) sumokėtos įmokos naudojamos tik rinkos reguliuotojo funkcijoms finansuoti.
TAR pastaba. 7^1 straipsnio 10 dalies nuostatos yra taikomos apskaičiuojant ir mokant 2017 metų ir vėlesnių metų geležinkelio įmonių (vežėjų) įmokas.

OLDER EDITION (2025-06-01) of the citing provision (7^1 str. 8 d. 4 p.):
10. Rinkos reguliuotojo funkcijų finansavimo tvarka:
1) rinkos reguliuotojo funkcijos finansuojamos iš geležinkelio įmonių (vežėjų) mokamų įmokų; geležinkelio įmonės (vežėjo) įmoka apskaičiuojama pagal šios įmonės (vežėjo) praėjusių metų faktinę darbo Lietuvos Respublikos geležinkelių tinkle apimtį bruto tonkilometriais; šios įmokos dydis yra 10 eurų už vieną milijoną bruto tonkilometrių;
2) geležinkelio įmonės (vežėjai) iki kiekvienų metų kovo 10 dienos apskaičiuoja ir pateikia rinkos reguliuotojui duomenis apie praėjusių metų faktinę darbo Lietuvos Respublikos geležinkelių tinkle apimtį bruto tonkilometriais; remdamasis šiais duomenimis, rinkos reguliuotojas apskaičiuoja šios dalies 1 punkte nurodytas įmokas ir iki kiekvienų metų kovo 31 dienos informuoja geležinkelio įmones (vežėjus) apie jų kiekvieną ketvirtį mokėtiną įmokų sumą; jeigu informavus geležinkelio įmones (vežėjus) apie jų kiekvieną ketvirtį mokėtinas įmokų sumas duomenys apie faktinę darbo Lietuvos Respublikos geležinkelių tinkle apimtį bruto tonkilometriais pasikeičia, įmokų dydžiai perskaičiuojami ir apie perskaičiuotų įmokų dydžius, susidariusias įmokų permokas ar nepriemokas geležinkelio įmonės (vežėjai) informuojamos (informuojami) ne vėliau kaip per 15 darbo dienų nuo patikslintų duomenų apie faktinę darbo Lietuvos Respublikos geležinkelių tinkle apimtį bruto tonkilometriais gavimo dienos;
3) geležinkelio įmonės (vežėjai) privalo pervesti po ketvirtadalį šios dalies 2 punkte nurodytos einamųjų metų įmokos sumos į rinkos reguliuotojo sąskaitą kiekvieną einamųjų metų ketvirtį, bet ne vėliau kaip iki kito ketvirčio pirmojo mėnesio paskutinės dienos; perskaičiavus įmokas, įmokų permokos ir nepriemokos įskaičiuojamos į kitą ketvirtį mokėtinas įmokas;
4) geležinkelio įmonėms (vežėjams), laiku nesumokėjusioms (nesumokėjusiems) šios dalies 1 punkte nurodytos įmokos, skaičiuojami 0,05 procento dydžio delspinigiai už kiekvieną mokėjimo termino praleidimo dieną; geležinkelio įmonės (vežėjai), sumokėjusios (sumokėję) delspinigius, neatleidžiamos (neatleidžiami) nuo pareigos sumokėti visą laiku nesumokėtą įmokų sumą;
5) rinkos reguliuotojas pagal šią dalį gautas įmokas privalo įmokėti į valstybės biudžetą ir jas tvarkyti Lietuvos Respublikos biudžeto sandaros įstatyme nustatyta tvarka;
6) geležinkelio įmonių (vežėjų) sumokėtos įmokos naudojamos tik rinkos reguliuotojo funkcijoms finansuoti.
TAR pastaba. 7^1 straipsnio 10 dalies nuostatos yra taikomos apskaičiuojant ir mokant 2017 metų ir vėlesnių metų geležinkelio įmonių (vežėjų) įmokas.

### be91fda4426d
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „1 punkte“ veda į  geležinkelių transporto kodekso patvirtinimo, įsigaliojimo  7^1 str. 8 d. 1 p., bet tekstas, kuris ten buvo 2025-06-01 redakcijoje, dabar yra 7^1 str. 6 d. 1 p.
Reference: „1 punkte“ at 7^1 str. 8 d. 2 p.

### 551eb90d8f47
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „2 punkte“ veda į  geležinkelių transporto kodekso patvirtinimo, įsigaliojimo  7^1 str. 8 d. 2 p., bet tekstas, kuris ten buvo 2025-06-01 redakcijoje, dabar yra 7^1 str. 6 d. 2 p.
Reference: „2 punkte“ at 7^1 str. 8 d. 3 p.

### a02ec34a7e39
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „1 punkte“ veda į  geležinkelių transporto kodekso patvirtinimo, įsigaliojimo  7^1 str. 8 d. 1 p., bet tekstas, kuris ten buvo 2025-06-01 redakcijoje, dabar yra 7^1 str. 6 d. 1 p.
Reference: „1 punkte“ at 7^1 str. 8 d. 4 p.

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

---

## Lietuvos Respublikos žemės ūkio, maisto ūkio ir kaimo plėtros įstatymas
Citing article, whole:
4 straipsnis. Žemės ūkio, maisto ūkio ir kaimo plėtros politikos įgyvendinimas
1. Žemės ūkio, maisto ūkio ir kaimo plėtros politiką formuoja Lietuvos Respublikos žemės ūkio ministerija, o įgyvendina kitos įstatymų ir kitų teisės aktų įgaliotos valstybės institucijos ir įstaigos, įstatymų įgaliotos valstybės valdomos įmonės ir įstatymų ir (ar) Vyriausybės nutarimų įgaliotos viešosios įstaigos, taip pat savivaldybių institucijos pagal įstatymų ir kitų teisės aktų nustatytą kompetenciją. Savivaldybių institucijos žemės ūkio ministro nustatyta tvarka teikia Žemės ūkio ministerijai informaciją apie joms įstatymų priskirtų funkcijų įgyvendinimą žemės ūkio, maisto ūkio ir kaimo plėtros srityse.
2. Valstybės institucijos, įstaigos, valstybės valdomos įmonės, viešosios įstaigos ir savivaldybių institucijos, įgyvendindamos žemės ūkio, maisto ūkio ir kaimo plėtros politiką, bendradarbiauja su žemės ūkio produktų ir maisto gamintojų, supirkėjų, perdirbėjų ir kitomis asociacijomis bei institucijomis, įstaigomis ar organizacijomis, kurių veikla susijusi su konsultavimu, moksliniais tyrimais, formaliuoju ir neformaliuoju švietimu.
3. Žemės ūkio ministerija ar žemės ūkio ministro įgaliota institucija yra kompetentinga institucija dėl apdorojimo augalų apsaugos produktais įrangos techninės apžiūros sistemos plėtros. Vykdydama apdorojimo augalų apsaugos produktais įrangos techninės apžiūros sistemos plėtros darbus, Žemės ūkio ministerija ar žemės ūkio ministro įgaliota institucija žemės ūkio ministro nustatyta tvarka įvertina technines apžiūras vykdančių ūkio subjektų pasirengimą užsiimti šia veikla, koordinuoja šią veiklą ir atlieka jos priežiūrą.
3^1. Reglamento (ES) Nr. 167/2013 5 straipsnio 1 dalies nuostatas įgyvendina Lietuvos transporto saugos administracija.
3^2. Vytauto Didžiojo universitetas vykdo žemės ūkio naudmenų dirvožemio agrocheminių savybių tyrimus žemės ūkio ministro nustatyta tvarka ir užtikrina informacijos perdavimą į Žemės išteklių stebėsenos informacinę sistemą.
4. Žemės ūkio ministro įgaliota institucija:
1) Neteko galios nuo 2024-01-01
2) administruoja 2013 m. gruodžio 17 d. Europos Parlamento ir Tarybos reglamente (ES) Nr. 1308/2013, kuriuo nustatomas bendras žemės ūkio produktų rinkų organizavimas ir panaikinami Tarybos reglamentai (EEB) Nr. 922/72, (EEB) Nr. 234/79, (EB) Nr. 1037/2001 ir (EB) Nr. 1234/2007, su paskutiniais pakeitimais, padarytais 2017 m. balandžio 20 d. Komisijos deleguotuoju reglamentu (ES) 2017/1183, (toliau – Reglamentas (ES) Nr. 1308/2013) nustatytą žemės ūkio produktų eksporto ir importo licencijų sistemą ir žemės ūkio produktų importo tarifines kvotas, skirstomas pagal licencijas;
3) administruoja pagalbos programas, kurios nustatytos Reglamente (ES) Nr. 1308/2013 ir kuriomis siekiama skatinti žemės ūkio produktų ir maisto produktų vartojimą, ir kitas Reglamente (ES) Nr. 1308/2013 nustatytais atvejais priimtas programas ar priemones, kurios apima žemės ūkio produktų pašalinimą iš rinkos arba nemokamą paskirstymą ir kuriomis siekiama stabilizuoti reikiamą žemės ūkio ir maisto sektorių;
4) administruoja informavimo apie žemės ūkio ir maisto produktus ir jų pardavimo skatinimo priemones, nustatytas 2014 m. spalio 22 d. Europos Parlamento ir Tarybos reglamente (ES) Nr. 1144/2014 dėl informacijos apie žemės ūkio produktus teikimo ir jų pardavimo skatinimo priemonių, įgyvendinamų vidaus rinkoje ir trečiosiose šalyse, kuriuo panaikinamas Tarybos reglamentas (EB) Nr. 3/2008;
5) Neteko galios nuo 2024-01-01
6) organizuoja ir koordinuoja trumpų maisto ir mišrių (maisto ir ne maisto) produktų tiekimo grandinių diegimą ir plėtrą, konsultuoja ir teikia metodinę pagalbą gamintojų grupėms ir kooperatinėms bendrovėms (kooperatyvams) šioje srityje;
7) kuria žemės ūkio, kaimo plėtros ir žuvininkystės srities šviečiamąsias programas ir koordinuoja jų įgyvendinimą;
8) organizuoja ir vykdo žemės ūkio veiklos subjektų ir ūkio subjektų, veikiančių kaimo plėtros srityje, kvalifikacijos tobulinimą;
4^1. Vyriausybės įgaliota įstaiga:
1) organizuoja ir administruoja žemės ūkio ir maisto produktų eksporto skatinimo priemones ir programas;
2) administruoja Reglamento (ES) Nr. 1308/2013 8–21 straipsniuose nustatytas valstybės intervencijos ir paramos privačiajam sandėliavimui priemones.
9) vykdo asmenų, siekiančių tapti nepriklausomais žemės ūkio konsultantais, atitikties žemės ūkio ministro nustatytiems kriterijams vertinimą, sudaro nepriklausomų žemės ūkio konsultantų sąrašą ir priima sprendimą dėl šių konsultantų šalinimo iš šio sąrašo žemės ūkio ministro nustatyta tvarka.
>>> 5. Įstatymų ar Vyriausybės įgaliotų įstaigų veikla atliekant šio straipsnio [[3^2 ir 4^1 dalyse]], šio įstatymo 13 straipsnio 2 dalyje, Lietuvos Respublikos augalų apsaugos įstatyme nurodytas funkcijas ir valstybės įmonės Žemės ūkio duomenų centro veikla atliekant šio įstatymo 8 straipsnio 1 dalyje, 10 straipsnyje ir 13 straipsnio 2 dalyje, Lietuvos Respublikos žemės ūkio ir miškininkystės paslaugų teikimo pagal paslaugų kvitą įstatymo 2 straipsnio 1 dalyje nurodytas funkcijas finansuojama iš Žemės ūkio ministerijai skirtų Lietuvos Respublikos valstybės biudžeto asignavimų ir (arba) kitų lėšų.

Cited place: in the same article, shown above.

### f7437ee7ae6c
Tool says: the cited place does not exist in the same law.
Details: „3^2 ir 4^1 dalyse“ → Lietuvos Respublikos žemės ūkio, maisto ūkio ir kaimo plėtros įstatymas 4 str. 4^1 d.
Reference: „3^2 ir 4^1 dalyse“ at 4 str. 5 d.

---

## Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymas
Citing article, long: the part in question whole, the rest shortened:
67 straipsnis. Vienkartinės kompensacijos kario žūties (mirties) ar sveikatos sutrikimo atveju
1. Kariui žuvus (mirus) ar sutrikus jo sveikatai dėl priežasčių, susijusių su tarnybinių pareigų vykdymu, arba kai karys nužudytas ar jo sveikata sutrikdyta dėl priežasči […]
>>> 2. Kariui žuvus (mirus) dėl priežasčių, susijusių su kario statusu, išskyrus šio straipsnio 1 dalyje nustatytus atvejus, iš Krašto apsaugos ministerijai skirtų asignavimų išmokama šiame straipsnyje nustatytomis sąlygomis ir tvarka šio straipsnio [[14 dalyje]] nustatyto dydžio vienkartinė kompensacija, kuri mažinama priklausančios išmokėti Nelaimingų atsitikimų darbe ir profesinių ligų socialinio draudimo įstatyme nustatytos vienkartinės socialinio draudimo išmokos apdraustajam mirus dydžiu.
3. Šiame straipsnyje nustatytos vienkartinės kompensacijos nemokamos, jeigu karys žuvo (mirė) ar jo sveikata sutriko darant nusikalstamą veiką, nevykdant teisėto įsakymo, […]
4. Kario sveikatos sutrikimo sunkumo laipsnį nustato Lietuvos kariuomenės Karinės medicinos ekspertizės komisija, sudaroma ir veikianti Vyriausybės nustatyta tvarka. Kari […]
5. Kario žūties (mirties) ar sveikatos sutrikimo priežastinis ryšys su tarnybinių pareigų vykdymu ar kario statusu nustatomas, jeigu nuo kario mirties fakto ar sveikatos  […]
6. Dėl sveikatos sutrikimo netekusiam 75–100 procentų dalyvumo (iki 2023 m. gruodžio 31 d. – darbingumo) kariui mokama 46,55 sveikatos sutrikimo dieną turėto atitinkamo k […]
7. Dėl sveikatos sutrikimo netekusiam 60–70 procentų dalyvumo (iki 2023 m. gruodžio 31 d. – darbingumo) kariui mokama 37,24 sveikatos sutrikimo dieną turėto atitinkamo ka […]
8. Dėl sveikatos sutrikimo netekusiam 45–55 procentų dalyvumo (iki 2023 m. gruodžio 31 d. – darbingumo) kariui mokama 27,93 sveikatos sutrikimo dieną turėto atitinkamo ka […]
9. Jeigu sunkaus sveikatos sutrikimo atveju karys po gydymo (pasibaigus laikinojo nedarbingumo terminui) nėra pripažintas asmeniu su negalia, tačiau liko liekamųjų reiški […]
TAR pastaba: Kariams, kuriems iki įstatymo Nr. XIV-2368 įsigaliojimo (2024-01-01) dėl sveikatos sutrikimo nustatytas iki 40 procentų netektas darbingumas, iki šio įstatym […]
10. Jeigu apysunkio sveikatos sutrikimo atveju karys po gydymo (pasibaigus laikinojo nedarbingumo terminui) nėra pripažintas asmeniu su negalia, tačiau liko liekamųjų rei […]
11. Jeigu lengvo sveikatos sutrikimo atveju karys po gydymo (pasibaigus laikinojo nedarbingumo terminui) nėra pripažintas asmeniu su negalia, tačiau liko liekamųjų reiški […]
12. Jeigu sunkaus, apysunkio ar lengvo sveikatos sutrikimo atveju kariui po gydymo ir laikinojo nedarbingumo termino pabaigos neliko liekamųjų reiškinių (nėra motorinių i […]
13. Kariui žuvus (mirus) dėl priežasčių, susijusių su tarnybinių pareigų vykdymu, ar kai karys nužudytas dėl priežasčių, susijusių su kario statusu, mokama 93,1 atitinkam […]
14. Kariui žuvus (mirus) dėl priežasčių, susijusių su kario statusu, išskyrus šio straipsnio 1 dalyje numatytus atvejus, mokama 9,31 atitinkamo kario laipsnio profesinės karo tarnybos kariui pirmaisiais tarnybos metais nustatyto dydžio tarnybinio atlyginimo vienkartinė kompensacija. Kariūnui žuvus (mirus) dėl priežasčių, susijusių su kario statusu, išskyrus šio straipsnio 1 dalyje numatytus atvejus, mokama 9,31 profesinės karo tarnybos eiliniui pirmaisiais tarnybos metais nustatyto dydžio tarnybinių atlyginimų vienkartinė kompensacija. Vienkartinė kompensacija krašto apsaugos ministro sprendimu gali būti išmokama dalimis, bet ne ilgiau kaip per 12 mėnesių nuo sprendimo dėl vienkartinės kompensacijos išmokėjimo priėmimo dienos.
15. Pagal šio straipsnio 13 ir 14 dalis vienkartinė kompensacija lygiomis dalimis išmokama žuvusiojo (mirusiojo) sutuoktiniui, tėvui, motinai ir kiekvienam kario išlaikyt […]
16. Krašto apsaugos ministerija gali drausti savo civilinę atsakomybę kario žūties (mirties) ir sveikatos sutrikimo atvejais.
17. Šiame straipsnyje nurodytų vienkartinių kompensacijų išmokėjimo tvarką nustato Vyriausybė arba jos įgaliota institucija.
18. Šiame straipsnyje nustatytos vienkartinių kompensacijų išmokėjimo sąlygos karo padėties ar ginkluotos gynybos nuo agresijos (karo) metu negalioja.

Cited place: in the same article, shown above.

OLDER EDITION (2023-07-01) of the cited article:
67 straipsnis. Vienkartinės kompensacijos kario žūties (mirties) ar sveikatos sutrikimo atveju
1. Kariui žuvus (mirus) ar sutrikus jo sveikatai dėl priežasčių, susijusių su tarnybinių pareigų vykdymu, arba kai karys nužudytas ar jo sveikata sutrikdyta dėl priežasči […]
2. Kariui žuvus (mirus) dėl priežasčių, susijusių su kario statusu, išskyrus šio straipsnio 1 dalyje nustatytus atvejus, iš Krašto apsaugos ministerijai skirtų asignavimų […]
3. Šiame straipsnyje nustatytos vienkartinės kompensacijos nemokamos, jeigu karys žuvo (mirė) ar jo sveikata sutriko darant nusikalstamą veiką, nevykdant teisėto įsakymo, […]
4. Kario sveikatos sutrikimo sunkumo laipsnį nustato Lietuvos kariuomenės Karinės medicinos ekspertizės komisija, sudaroma ir veikianti Vyriausybės nustatyta tvarka. Kari […]
5. Kario žūties (mirties) ar sveikatos sutrikimo priežastinis ryšys su tarnybinių pareigų vykdymu ar kario statusu nustatomas, jeigu nuo kario mirties fakto ar sveikatos  […]
6. Dėl sveikatos sutrikimo netekusiam 75–100 procentų darbingumo kariui mokama 46,55 atitinkamo kario laipsnio profesinės karo tarnybos kariui pirmaisiais tarnybos metais […]
7. Dėl sveikatos sutrikimo netekusiam 60–70 procentų darbingumo kariui mokama 37,24 atitinkamo kario laipsnio profesinės karo tarnybos kariui pirmaisiais tarnybos metais  […]
8. Dėl sveikatos sutrikimo netekusiam 45–55 procentų darbingumo kariui mokama 27,93 atitinkamo kario laipsnio profesinės karo tarnybos kariui pirmaisiais tarnybos metais  […]
9. Dėl sveikatos sutrikimo netekusiam iki 40 procentų darbingumo kariui mokama 23,28 atitinkamo kario laipsnio profesinės karo tarnybos kariui pirmaisiais tarnybos metais […]
10. Jeigu sunkaus sveikatos sutrikimo atveju karys po gydymo (pasibaigus laikinojo nedarbingumo terminui) netapo neįgalus, tačiau liko liekamųjų reiškinių (sutriko motori […]
11. Jeigu apysunkio sveikatos sutrikimo atveju karys po gydymo (pasibaigus laikinojo nedarbingumo terminui) netapo neįgalus, tačiau liko liekamųjų reiškinių (sutriko moto […]
12. Jeigu lengvo sveikatos sutrikimo atveju karys po gydymo netapo neįgalus, tačiau liko liekamųjų reiškinių (sutriko motorinės ir (ar) sensorinės, ir (ar) psichinės, ir  […]
13. Jeigu sunkaus, apysunkio ar lengvo sveikatos sutrikimo atveju kariui po gydymo ir laikinojo nedarbingumo termino pabaigos neliko liekamųjų reiškinių (nėra motorinių i […]
14. Kariui žuvus (mirus) dėl priežasčių, susijusių su tarnybinių pareigų vykdymu, ar kai karys nužudytas dėl priežasčių, susijusių su kario statusu, mokama 93,1 atitinkamo kario laipsnio profesinės karo tarnybos kariui pirmaisiais tarnybos metais nustatyto dydžio tarnybinių atlyginimų vienkartinė kompensacija, bet ne mažiau kaip po 77,58 Vyriausybės nustatytų minimaliųjų mėnesinių algų kiekvienam kario išlaikytiniui. Kariūnui žuvus (mirus) dėl priežasčių, susijusių su tarnybinių pareigų vykdymu, ar kai kariūnas nužudytas dėl priežasčių, susijusių su kario statusu, mokama 93,1 profesinės karo tarnybos eiliniui pirmaisiais tarnybos metais nustatyto dydžio tarnybinių atlyginimų vienkartinė kompensacija, bet ne mažiau kaip po 77,58 Vyriausybės nustatytų minimaliųjų mėnesinių algų kiekvienam kariūno išlaikytiniui. Vienkartinė kompensacija krašto apsaugos ministro sprendimu gali būti išmokama dalimis, bet ne ilgiau kaip per 12 mėnesių nuo sprendimo dėl vienkartinės kompensacijos išmokėjimo priėmimo dienos.
15. Kariui žuvus (mirus) dėl priežasčių, susijusių su kario statusu, išskyrus šio straipsnio 1 dalyje numatytus atvejus, mokama 9,31 atitinkamo kario laipsnio profesinės  […]
16. Pagal šio straipsnio 14 ir 15 dalis vienkartinė kompensacija lygiomis dalimis išmokama žuvusiojo (mirusiojo) sutuoktiniui, tėvui, motinai ir kiekvienam kario išlaikyt […]
17. Krašto apsaugos ministerija gali drausti savo civilinę atsakomybę kario žūties (mirties) ir sveikatos sutrikimo atvejais.
18. Šiame straipsnyje nurodytų vienkartinių kompensacijų išmokėjimo tvarką nustato Vyriausybė arba jos įgaliota institucija.
19. Šiame straipsnyje nustatytos vienkartinių kompensacijų išmokėjimo sąlygos karo padėties ar ginkluotos gynybos nuo agresijos (karo) metu negalioja.

OLDER EDITION (2023-07-01) of the citing provision (67 str. 2 d.):
2. Kariui žuvus (mirus) dėl priežasčių, susijusių su kario statusu, išskyrus šio straipsnio 1 dalyje nustatytus atvejus, iš Krašto apsaugos ministerijai skirtų asignavimų išmokama šio straipsnio nustatytomis sąlygomis ir tvarka šio straipsnio 15 dalyje nustatyto dydžio vienkartinė kompensacija, kuri mažinama priklausančios išmokėti Nelaimingų atsitikimų darbe ir profesinių ligų socialinio draudimo įstatyme nustatytos vienkartinės socialinio draudimo išmokos apdraustajam mirus dydžiu.

### 8b4fc6b9d0eb
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „14 dalyje“ veda į  krašto apsaugos sistemos organizavimo ir karo tarnybos įsta 67 str. 14 d., bet tekstas, kuris ten buvo 2023-07-01 redakcijoje, dabar yra 67 str. 13 d.
Reference: „14 dalyje“ at 67 str. 2 d.

---

## LIETUVOS RESPUBLIKOS VIEŠOJO SEKTORIAUS ATSKAITOMYBĖS ĮSTATYMO NR. X-1212 1, 2, 16, 19, 20, 22, 23, 30, 31, 32, 33 IR 35 STRAIPSNIŲ, SEPTINTOJO SKIRSNIO PAVADIN
Citing article, whole:
2 straipsnis. 2 straipsnio pakeitimas
1. Papildyti 2 straipsnį 8^1 dalimi:
„8^1. Centralizuotos apskaitos įstaiga – viešojo sektoriaus subjektas, kuriam pagal Lietuvos Respublikos buhalterinės apskaitos įstatymą pavesta centralizuotai tvarkyti viešojo sektoriaus subjektų apskaitą.“
2. Papildyti 2 straipsnį 10^1 dalimi:
„10^1. Kontroliuojantysis viešojo sektoriaus subjektas – viešojo sektoriaus subjektas, kuriam pavaldūs ar atskaitingi kiti viešojo sektoriaus subjektai arba kuris daro kitiems subjektams lemiamą poveikį.“
3. Papildyti 2 straipsnį 10^2 dalimi:
„10^2. Lemiamas poveikis – poveikis kitam subjektui, atsirandantis, kai viešojo sektoriaus subjektas:
1) įgyvendina valstybės ir savivaldybės valdomose įmonėse savininko (akcijų valdytojo) ir pelno nesiekiančiuose juridiniuose asmenyse savininko teises ir pareigas arba
2) turi daugiau kaip pusę kito subjekto dalyvių balsavimo teisių, arba
3) pagal susitarimus su kitais subjekto dalyviais gali spręsti, kaip panaudoti daugiau kaip pusę to subjekto dalyvių balsų, arba
4) turi teisę rinkti (skirti) arba atšaukti (atleisti) subjekto vadovą, daugumą subjekto valdymo ar priežiūros organo narių, arba
5) turi teisę priimti sprendimą likviduoti subjektą ir gauti didžiąją paskirstomo grynojo turto ar nuosavo kapitalo dalį.“
4. Pakeisti 2 straipsnio 12 dalį ir ją išdėstyti taip:
„12. Nacionalinis finansinių ataskaitų rinkinys – finansinių ataskaitų rinkinys, kurį sudaro visų savivaldybių, Valstybinio socialinio draudimo fondo, Privalomojo sveikatos draudimo fondo, kitų valstybės išteklių fondų ir valstybės konsoliduotųjų finansinių ataskaitų rinkiniai, teikiami kaip vieno viešojo sektoriaus subjekto finansinių ataskaitų rinkinys.“
5. Pakeisti 2 straipsnio 20 dalį ir ją išdėstyti taip:
>>> „20. Valstybės konsoliduotųjų ataskaitų rinkinys – biudžetinių įstaigų, mokesčių fondų, valstybės iždo, fondų fondų, licencijuotų sandėlių kompensavimo fondo ir kitų valstybės kontroliuojamų viešojo sektoriaus subjektų, išskyrus Valstybinio socialinio draudimo fondą, Privalomojo sveikatos draudimo fondą, šių fondų administravimo įstaigas ir jų kontroliuojamus viešojo sektoriaus subjektus bei kitus valstybės išteklių fondus, finansinių ataskaitų rinkinys, parengtas kaip vieno viešojo sektoriaus subjekto finansinių ataskaitų rinkinys, ir valstybės biudžeto vykdymo ataskaitų rinkinys, kuriame pateikiami valstybės biudžeto vykdymo duomenys.“
6. Pakeisti 2 straipsnio 22 dalį ir ją išdėstyti taip:
„22. Viešojo sektoriaus subjektai:
1) valstybė;
2) savivaldybės;
3) biudžetinės įstaigos;
4) pelno nesiekiantys juridiniai asmenys, kuriems vienas ar keli (kartu) šios dalies 1, 2 ir 3 punktuose nurodyti subjektai daro lemiamą poveikį;
5) pelno nesiekiantys juridiniai asmenys, kuriems vienas ar keli (kartu) šios dalies 4 punkte nurodyti pelno nesiekiantys juridiniai asmenys daro lemiamą poveikį;
6) išteklių fondai;
7) mokesčių fondai;
8) fondų fondai.“
7. Pakeisti 2 straipsnio 29 dalį ir ją išdėstyti taip:
„29. Viešojo sektoriaus subjektų grupė – grupė, sudaryta šio įstatymo 23 straipsnio 2 ir 3 dalyse nustatyta tvarka.“
8. Papildyti 2 straipsnį 31^1 dalimi:
„31^1. Viešojo sektoriaus subjektų grupės metinė veiklos ataskaita (toliau – grupės veiklos ataskaita) – kaip viena veiklos ataskaita teikiamos sujungtos viešojo sektoriaus subjektų grupę sudarančių subjektų veiklos ataskaitos.“
9. Pakeisti 2 straipsnio 34 dalį ir ją išdėstyti taip:
„34. Viešojo sektoriaus subjekto kontroliuojamas viešojo sektoriaus subjektas (toliau – kontroliuojamas viešojo sektoriaus subjektas) – viešojo sektoriaus subjektas, kuris pavaldus ar atskaitingas kitam viešojo sektoriaus subjektui arba kuriam lemiamą poveikį daro kitas viešojo sektoriaus subjektas.“
10. Papildyti 2 straipsnį 34^1 dalimi:
„34^1. Viešojo sektoriaus subjekto metinė veiklos ataskaita (toliau – veiklos ataskaita) – viešojo sektoriaus subjekto nefinansinė ataskaita, kurioje pateikiama informacija apie metinius veiklos rezultatus, atsižvelgiant į veiklos tikslų pasiekimą.“
11. Pakeisti 2 straipsnio 37 dalį ir ją išdėstyti taip:
„37. Viešojo sektoriaus subjekto veiklos rezultatų ataskaita – finansinė ataskaita, kurioje nurodomos visos viešojo sektoriaus subjekto ataskaitinio laikotarpio pajamos, sąnaudos ir veiklos rezultatai – perviršis (pelnas) arba deficitas (nuostoliai).“
12. Pakeisti 2 straipsnio 40 dalį ir ją išdėstyti taip:
„40. Kitos šiame įstatyme vartojamos sąvokos suprantamos taip, kaip jos apibrėžtos Buhalterinės apskaitos įstatyme, Lietuvos Respublikos valstybės iždo įstatyme, Lietuvos Respublikos biudžeto sandaros įstatyme, Lietuvos Respublikos valstybinio socialinio draudimo įstatyme, Lietuvos Respublikos valstybinio socialinio draudimo fondo biudžeto sandaros įstatyme, Lietuvos Respublikos sveikatos draudimo įstatyme, Lietuvos Respublikos valstybės kontrolės įstatyme, Investicijų įstatyme, Lietuvos Respublikos valstybės ir savivaldybių turto valdymo, naudojimo ir disponavimo juo įstatyme, Lietuvos Respublikos vietos savivaldos įstatyme ir Lietuvos Respublikos finansinių ataskaitų audito įstatyme.“
13. Papildyti 2 straipsnį 42 dalimi:
„42. Sąvoka „viešojo sektoriaus subjekto grynasis turtas“ atitinka pelno nesiekiančių juridinių asmenų, nurodytų šio straipsnio 22 dalies 4 ir 5 punktuose, nuosavą kapitalą.“

### x1902e999d37
Tool says: the same word twice.
Details: pasikartojantis žodis ar neįmanoma data | word: fondų
