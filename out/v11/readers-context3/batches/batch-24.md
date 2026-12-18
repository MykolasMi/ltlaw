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

## Lietuvos Respublikos piniginės socialinės paramos nepasiturintiems gyventojams įstatymas
Citing article, whole:
2 straipsnis. Pagrindinės šio įstatymo sąvokos
1. Artimieji giminaičiai – kaip apibrėžiama Lietuvos Respublikos civiliniame kodekse.
2. Bendrai gyvenantys asmenys – sutuoktiniai, asmenys, įregistravę partnerystę įstatymų nustatyta tvarka, ir jų vaikai (įvaikiai) iki 18 metų; susituokęs asmuo, su kuriuo teismo sprendimu dėl sutuoktinių gyvenimo skyrium yra likę gyventi jų nepilnamečiai vaikai (įvaikiai), arba vienas iš tėvų (įskaitant santuoką, įregistruotą partnerystę nutraukusius asmenis) ir jo vaikai (įvaikiai) iki 18 metų; nesudarę santuokos ar neįregistravę partnerystės ir bendrą ūkį tvarkantys pilnamečiai ar veiksniais pripažinti nepilnamečiai asmenys ir jų vaikai (įvaikiai) iki 18 metų. Bendrai gyvenančiais asmenimis taip pat laikomi dirbantys (taip pat savarankiškai dirbantys), jeigu per mėnesį jų gaunamos pajamos yra mažesnės kaip 1,1 valstybės remiamų pajamų dydžio, arba nedirbantys (taip pat savarankiškai nedirbantys) nesudarę santuokos ar neįregistravę partnerystės ir savo vaikų (įvaikių) neauginantys pilnamečiai vaikai (įvaikiai) iki 24 metų, kurie mokosi pagal bendrojo ugdymo programą ar pagal formaliojo profesinio mokymo programą ar jos modulį arba studijuoja aukštojoje mokykloje (išskyrus klausytojus) (įskaitant asmenis akademinių atostogų, suteiktų dėl ligos ar nėštumo ir gimdymo arba atlikti privalomąją pradinę karo tarnybą, laikotarpiu), taip pat pilnamečiai vaikai (įvaikiai) nuo bendrojo ugdymo programos baigimo dienos iki tų pačių metų rugsėjo 1 dienos, o kai nustatoma vėlesnė mokslo ar studijų metų pradžia negu rugsėjo 1 diena, pilnamečiai vaikai (įvaikiai), tais pačiais kalendoriniais metais baigę bendrojo ugdymo programą ir įstoję mokytis pagal formaliojo profesinio mokymo programą ar jos modulį arba studijuoti į aukštąją mokyklą (išskyrus klausytojus), bendrai gyvenančiais asmenimis laikomi ir laikotarpiu nuo rugsėjo 1 dienos iki mokslo ar studijų metų pradžios dienos.
3. Bendrojo naudojimo objektų valdytojas – kaip ši sąvoka apibrėžta Lietuvos Respublikos valstybės paramos daugiabučiams namams atnaujinti (modernizuoti) įstatyme.
4. Būstas – vienbutis gyvenamasis namas, butas ar kitos gyvenamosios patalpos arba jų dalys, tinkamos vienam asmeniui ar bendrai gyvenantiems asmenims gyventi ir atitinkančios esminius statinio (higienos, gaisrinės saugos ir kitus) reikalavimus.
5. Būsto šildymo išlaidos – pagal Valstybinės energetikos reguliavimo tarybos rekomenduojamus ar su ja suderintus vartotojų siūlomus šilumos paskirstymo metodus būstui šildyti priskirtų centralizuotai tiekiamos šilumos sąnaudų arba pagal Valstybinės energetikos reguliavimo tarybos patvirtintą metodiką būstui šildyti nustatytų kitų energijos rūšių ar kuro sąnaudų, padaugintų iš jų kainos, suma, įskaitant pridėtinės vertės mokestį.
6. Geriamojo vandens išlaidos – geriamojo vandens ir nuotekų kiekių, padaugintų iš jų kainų bei pardavimo veiklos sąnaudų (išlaidų), suma, įskaitant pridėtinės vertės mokestį.
7. Karšto vandens išlaidos – kai karštas vanduo ar šiluma karštam vandeniui ruošti tiekiama centralizuotai, – pateikto apmokėti karšto vandens kiekio, padauginto iš jo kainos, arba pateiktų apmokėti geriamojo vandens karštam vandeniui ruošti kiekio ir šilumos šiam vandeniui pašildyti kiekio, padaugintų iš geriamojo vandens ir šilumos geriamajam vandeniui pašildyti kainų, arba, kai vanduo šildomas naudojant kitas energijos rūšis ar kurą, – kitų energijos rūšių ar kuro geriamajam vandeniui pašildyti kiekių, apskaičiuotų pagal Valstybinės energetikos reguliavimo tarybos patvirtintą metodiką, padaugintų iš jų kainų, bei pateiktos apmokėti centralizuotai tiekiamos šilumos kiekio arba pagal Valstybinės energetikos reguliavimo tarybos patvirtintą metodiką apskaičiuotų kitų energijos rūšių ar kuro kiekių karšto vandens temperatūrai palaikyti (cirkuliacijai), padaugintų iš jų kainų, suma, įskaitant pridėtinės vertės mokestį.
8. Naudingasis būsto plotas – bendras gyvenamųjų kambarių ir kitų būsto patalpų (virtuvių, sanitarinių mazgų, koridorių, įstatytų spintų, šildomų lodžijų ir kitų šiltų pagalbinių patalpų) grindų plotas. Į naudingąjį būsto plotą neįskaitomas balkonų, terasų, rūsių, nešildomų lodžijų grindų plotas.
9. Nepasiturintys gyventojai – bendrai gyvenantys asmenys arba vienas gyvenantis asmuo, kurie, įvertinus jų turimą turtą ir pajamas, šio įstatymo nustatyta tvarka turi teisę gauti piniginę socialinę paramą.
10. Pajamų šaltinio pasikeitimas – įvairios prigimties pajamų, gautų iš fizinių ar juridinių asmenų, įgijimas ir (ar) netekimas.
11. Piniginė socialinė parama nepasiturintiems gyventojams (toliau – piniginė socialinė parama) – pinigine ar nepinigine formomis teikiama parama nepasiturintiems gyventojams šio įstatymo nustatyta tvarka.
>>> 12. Savarankiškai dirbantys asmenys – kaip ši sąvoka apibrėžta Lietuvos Respublikos valstybinio socialinio draudimo įstatyme.
13. Socialinė kortelė – dokumentas, kuriuo nepasiturintiems gyventojams suteikiama teisė pirkti maisto produktus ir kitas būtinas prekes, išskyrus alkoholinius gėrimus, tabako gaminius, loterijos bilietus.
14. Socialinė rizika – kaip apibrėžiama Lietuvos Respublikos socialinių paslaugų įstatyme.
15. Vienas gyvenantis asmuo – vienas gyvenantis vyresnis kaip 18 metų asmuo arba veiksniu pripažintas nepilnametis, kurie nėra sudarę santuokos ar įregistravę partnerystės įstatymų nustatyta tvarka, taip pat susituokę, tačiau teismo sprendimu arba notaro patvirtinta sutartimi gyvenantys skyrium ir neturintys vaikų (įvaikių) arba jų turintys, tačiau teismo sprendimu vaikai (įvaikiai) likę gyventi su kitu sutuoktiniu, nutraukus įregistruotą partnerystę, – su kitu partneriu.
16. Kitos šiame įstatyme vartojamos sąvokos suprantamos taip, kaip apibrėžiamos Lietuvos Respublikos asmens su negalia teisių apsaugos pagrindų įstatyme, Civiliniame kodekse, Lietuvos Respublikos darbo kodekse, Lietuvos Respublikos įstatyme „Dėl užsieniečių teisinės padėties“, Lietuvos Respublikos mokslo ir studijų įstatyme, Lietuvos Respublikos nevyriausybinių organizacijų plėtros įstatyme, Lietuvos Respublikos švietimo įstatyme, Lietuvos Respublikos užimtumo įstatyme, Lietuvos Respublikos vaiko teisių apsaugos pagrindų įstatyme, Valstybės paramos daugiabučiams namams atnaujinti (modernizuoti) įstatyme.

### 04534fbfb1c3
Tool says: a term is said to be defined in a law that does not define it.
Details: Sąvoka „Savarankiškai dirbantys asmenys“ apibrėžiama pagal  valstybinio socialinio draudimo įstatymas, bet tarp ten apibrėžtų sąvokų tokios nerasta
A possible definition in the cited law: ['heading', '5 str.']
Every line of the cited law that uses the term in a defining sentence: 2. Savarankiškai dirbančių asmenų, nurodytų šio įstatymo 5 straipsnio 2 ir 3 dalyse, socialinio draudimo stažas nustatomas pagal sumokėtas socialinio draudimo įmokas. Asmenų, kurie gauna pajamas iš sporto ar atlikėjo veiklos, pagal autorines sutartis, nesiversdami atitinkama individualia veikla, ar asmenų, gaunančių tantjemas arba atlygį už jų veiklą stebėtojų taryboje ar valdyboje, paskolų komitete, mokamą vietoj tantjemų arba kartu su tantjemomis, mažųjų bendrijų vadovų, kurie pagal Mažųjų bendrijų įstatymą nėra tų mažųjų bendrijų nariai, ar šio įstatymo 4 straipsnio 6 dalyje nurodytų asmenų […] | 2. Savarankiškai dirbantys asmenys, išskyrus šeimynų dalyvius ir asmenis, gaunančius pajamas pagal autorines sutartis arba pajamas iš sporto ar atlikėjo veiklos, socialinio draudimo įmokų gali nemokėti (tas laikotarpis neįskaitomas į socialinio draudimo stažą ir tuo laikotarpiu jie nėra laikomi apdraustais socialiniu draudimu), jeigu šie asmenys: | 3. Individualių įmonių savininkai, mažųjų bendrijų nariai, tikrųjų ūkinių bendrijų ir komanditinių ūkinių bendrijų tikrieji nariai, ūkininkai ir asmenys, vykdantys individualią veiklą, kaip ji apibrėžiama Gyventojų pajamų mokesčio įstatyme, vienus metus nuo pirmosios veiklos pradžios socialinio draudimo įmokų gali nemokėti. Pirmosios veiklos pradžia laikoma diena, kurią po 2018 m. sausio 1 d. asmuo pirmą kartą tampa savarankiškai dirbančiu asmeniu. Šios dalies nuostata taikoma ir asmenims, kurie po 2018 m. sausio 1 d. per ne trumpesnį kaip dešimties metų laikotarpį nebuvo savarankiškai dirbanč […] | 4. Šio įstatymo 5 straipsnio 2 ir 3 dalyse nurodytų asmenų socialinio draudimo įmokos mokamos taip: individualios įmonės moka įmokas už šių įmonių savininkus, mažosios bendrijos – už jų narius, tikrosios ūkinės bendrijos ir komanditinės ūkinės bendrijos – už jų tikruosius narius, šeimynos – už šeimynos dalyvius nuo individualios įmonės, mažosios bendrijos, bendrijos ar šeimynos įregistravimo Juridinių asmenų registre dienos, kiti savarankiškai dirbantys asmenys jiems priklausančias mokėti socialinio draudimo įmokas moka į Fondo lėšų sąskaitą nuo veiklos vykdymo pradžios iki veiklos pabaigos. V […] | 3) pagal įsigytą verslo liudijimą savarankiškai dirbančiam asmeniui, nurodytam šio įstatymo 5 straipsnio 3 dalyje, suformuotame kode – požymis, kad kodas suformuotas savarankiškai dirbančiam asmeniui, kuris verčiasi individualia veikla pagal verslo liudijimą, jo vardas, pavardė, draudėjo kodas; | 4) pagal individualios veiklos pažymą savarankiškai dirbančiam asmeniui, nurodytam šio įstatymo 5 straipsnio 2 dalyje (išskyrus šeimynos dalyvius), suformuotame kode – požymis, kad kodas suformuotas savarankiškai dirbančiam asmeniui, kuris verčiasi individualia veikla pagal individualios veiklos pažymą, jo vardas, pavardė, draudėjo kodas;
Adopted / register number of the citing law: Lietuvos Respublikos piniginės socialinės paramos nepasiturintiems gyventojams įstatymas

---

## Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo įgyvendinimo įstatymas
Citing article, whole:
9 straipsnis. Civilinės krašto apsaugos tarnybos sąlygų taikymas
>>> 1. Krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo [[71-77 straipsniuose]] nustatytos civilinės krašto apsaugos tarnybos sąlygos taikomos Vyriausybei patvirtinus 75 straipsnyje numatytus atlyginimų priedus, bet ne vėliau kaip nuo 1998 m. spalio 31 d.
2. Krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo 76 straipsnyje numatytas civilių aprūpinimas uniformomis įgyvendinamas Vyriausybei patvirtinus aprūpinimo uniformomis sąlygas bei tvarką, bet ne vėliau kaip nuo 1999 m. sausio 1 d.

Cited law (Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymas): there is no heading „77 straipsnis“ in the law today.
Straipsnio „77 straipsnis“ antraštės puslapyje NĖRA. Gretimi rasti straipsniai: 78, 78^1 (iš viso antraščių: 84).

### fc946086c849
Tool says: the cited place of another law has been repealed.
Details: „71-77 straipsniuose“ → Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymas 77
Reference: „71-77 straipsniuose“ at 9 str. 1 d.
COMPLETE list of the article numbers printed on the official page of the cited law (84), read to the end; 77 is not among them: 1, 2, 3, 4, 5, 5^1, 6, 7, 8, 9, 10, 10^1, 10^2, 11, 12, 13, 14, 15, 16, 17, 18, 18^1, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 32^1, 32^2, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 46^1, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 61^1, 61^2, 62, 63, 63^1, 64, 65, 65^1, 66, 67, 68, 69, 70, 78, 78^1, 79
The official page marks 77 as repealed from 2019-01-01.
Adopted / register number of the citing law: Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo įgyvendinimo įstatymas

---

## Lietuvos Respublikos įstatymas dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos dešimties metų sukaktį
Citing article, whole:
8 straipsnis. Nusikaltimai, už kuriuos nuteistiems asmenims amnestija netaikoma
>>> ¶1 Amnestija netaikoma asmenims, nuteistiems už: genocidą pagal Įstatymą „Dėl atsakomybės už Lietuvos gyventojų genocidą“ (nuteistiems iki Baudžiamojo kodekso 71 straipsnio įsigaliojimo), itin pavojingus valstybinius nusikaltimus (Baudžiamojo kodekso 62–71 straipsniai); banditizmą (Baudžiamojo kodekso 75 straipsnis); masines riaušes (Baudžiamojo kodekso 78 straipsnis); neteisėto užsieniečių gabenimo per Lietuvos Respublikos valstybės sieną arba neteisėtai valstybės sieną perėjusių užsieniečių slėpimo ar gabenimo Lietuvos Respublikoje organizavimą (Baudžiamojo kodekso 82^1 straipsnio 3 dalis); susisiekimo kelių ir transporto priemonių sugadinimą (Baudžiamojo kodekso 85 straipsnio 2 ir 3 dalys); tyčinį nužudymą (Baudžiamojo kodekso 104 straipsnis); tyčinį nužudymą sunkinančiomis aplinkybėmis (Baudžiamojo kodekso 105 straipsnis); išžaginimą (Baudžiamojo kodekso 118 straipsnio 2 ir 4 dalys); įkaitų paėmimą (Baudžiamojo kodekso 131^1 straipsnio 2 dalis); prekybą žmonėmis (Baudžiamojo kodekso 131^3 straipsnis); kėsinimąsi į policininko ar policijos rėmėjo gyvybę (Baudžiamojo kodekso 203^1 straipsnis); nusikalstamą susivienijimą (Baudžiamojo kodekso 227^1 straipsnio 2 dalis); teroro aktą (Baudžiamojo kodekso 227^3 straipsnis); neteisėtą stipriai veikiančių ar nuodingųjų medžiagų gaminimą arba realizavimą (Baudžiamojo kodekso 232 straipsnio 2 dalis); neteisėtą psichotropinių ar narkotinių medžiagų gaminimą, įsigijimą, laikymą, gabenimą, siuntimą, pardavimą ar kitokį platinimą (Baudžiamojo kodekso 232^1 straipsnio 4 ir 5 dalys); psichotropinių ar narkotinių medžiagų grobimą (Baudžiamojo kodekso 232^2 straipsnio 2 ir 3 dalys); lenkimą vartoti psichotropines ar narkotines medžiagas (Baudžiamojo kodekso 232^5 straipsnio 2 ir 3 dalys); radioaktyviųjų medžiagų grobimą (Baudžiamojo kodekso 234^2 straipsnis); nusikalstamų grupių ginklavimą (Baudžiamojo kodekso 234^4 straipsnis); orlaivio nuvarymą (Baudžiamojo kodekso [[249^2 straipsnis]]); plėšimą (Baudžiamojo kodekso 272 straipsnio 2 ir 3 dalys); turto prievartavimą (Baudžiamojo kodekso 273 straipsnio 3 dalis); kyšio priėmimą (Baudžiamojo kodekso 282 straipsnio 3 dalis); kontrabandą (Baudžiamojo kodekso 312 straipsnio 3 dalis); karo nusikaltimus (Baudžiamojo kodekso 333–339 straipsniai).

### 7aaf9655bae3
Tool says: the reference is older than the law that has this title today.
Details: „249^2 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas 249^2
Reference: „249^2 straipsnis“ at 8 str. 1 d.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos dešimties metų sukaktį

---

## Lietuvos Respublikos kraujo donorystės įstatymas
Citing article, whole:
18 straipsnis. Įstatymo įsigaliojimas
1. Šis įstatymas įsigalioja nuo 1997 m. sausio 1 d.
>>> 2. Šio įstatymo 3 straipsnis, 5 straipsnio 3 dalis, 7 straipsnio 1 dalies 7 punktas, [[9, 12 ir 14 straipsniai]] įsigalioja, o 7^1 straipsnis netenka galios nuo 1997 m. liepos 1 d.

Cited law (Lietuvos Respublikos kraujo donorystės įstatymas), 14 straipsnis today:
14 straipsnis. Neteko galios nuo 2004-03-01
¶1 Straipsnio naikinimas:

### e5804fff4b3b
Tool says: the cited place of the same law has been repealed.
Details: „9, 12 ir 14 straipsniai“ → Lietuvos Respublikos kraujo donorystės įstatymas 14
Reference: „9, 12 ir 14 straipsniai“ at 18 str. 2 d.
The official page marks 14 as repealed from 2004-03-01.
Article 5 of the same law, named earlier in the sentence:
5 straipsnis. Kraujo paėmimo iš donorų tvarka
1. Kraujo ar kraujo sudėtinių dalių paėmimo iš donoro tvarką, davimo dozes ir dažnumą nustato Sveikatos apsaugos ministerija.
2. Imti iš donoro kraują ar kraujo sudėtines dalis galima kraujo donorystės įstaigoje arba jos išvažiuojamuosiuose padaliniuose.
3. Imti iš donoro kraują ar kraujo sudėtines dalis turi teisę tik sertifikatą turintys asmens sveikatos priežiūros specialistai. Sertifikato kraujui imti išdavimo tvarką nustato kiti įstatymai ir teisės aktai.
Adopted / register number of the citing law: Lietuvos Respublikos kraujo donorystės įstatymas

---

## Lietuvos Respublikos draudimo įstatymas
Citing article, long: the part in question whole, the rest shortened:
2 straipsnis. Pagrindinės šio įstatymo sąvokos
1. Apdraustasis – gyvybės ir sveikatos draudimo sutartyje nurodytas fizinis asmuo, kurio gyvenime atsitikus draudžiamajam įvykiui draudikas privalo mokėti draudimo išmoką […]
1^1. Atlygis už draudimo produktų platinimo veiklą (toliau – atlygis) – už draudimo produktų platinimo veiklą siūlomi ar mokami komisiniai, mokėjimai ar kitoks atlygis, į […]
2. Buveinės valstybė:
1) teikiant ne gyvybės draudimo paslaugas – Europos ekonominės erdvės valstybė, kurioje yra riziką draudžiančios draudimo įmonės pagrindinė buveinė;
2) teikiant gyvybės draudimo paslaugas – Europos ekonominės erdvės valstybė, kurioje yra prisiėmusios įsipareigojimus draudimo įmonės pagrindinė buveinė;
3) teikiant perdraudimo paslaugas – Europos ekonominės erdvės valstybė, kurioje yra pagrindinė perdraudimo įmonės buveinė;
4) teikiant draudimo ar perdraudimo produktų platinimo paslaugas – Europos ekonominės erdvės valstybė, kurioje yra draudimo ar perdraudimo tarpininko registruotoji arba p […]
3. Civilinės atsakomybės draudimas – asmens turtinių interesų, atsirandančių iš galimos civilinės atsakomybės už nukentėjusiam trečiajam asmeniui ir (ar) jo turtui padary […]
4. Dalyvaujanti įmonė:
1) patronuojančioji įmonė;
2) įmonė, šio straipsnio 5 dalyje nurodytais būdais dalyvaujanti kitoje įmonėje;
3) įmonė, nors ir nesusijusi šio straipsnio 62 ir 63 dalyse nustatytais ryšiais su kita ar kitomis įmonėmis, tačiau valdoma bendrai remiantis su šiomis įmonėmis sudarytom […]
4) įmonė, nors ir nesusijusi šio straipsnio 62 ir 63 dalyse nustatytais ryšiais su kita ar kitomis įmonėmis, tačiau jos ir kitos ar kitų įmonių dauguma administravimo, va […]
5. Dalyvavimas – tiesioginis ar netiesioginis 20 ar daugiau procentų visų balsavimo teisių įmonės aukščiausiojo organo susirinkime turėjimas arba 20 ar daugiau procentų į […]
6. Didelė draudimo rizika – draudimo rizika, atitinkanti šio įstatymo 10 straipsnyje nurodytus kriterijus.
7. Draudėjas – asmuo, kuris arba kreipėsi į draudiką dėl draudimo sutarties sudarymo, arba kuriam draudikas pasiūlė sudaryti draudimo sutartį, arba kuris sudarė draudimo  […]
8. Draudikas – draudimo sutartį sudarantis ar sudaręs asmuo, teisės aktų nustatyta tvarka turintis teisę vykdyti draudimo veiklą.
9. Draudiko pelno dalis – draudėjui ir (ar) naudos gavėjui gyvybės draudimo su kapitalo kaupimu sutartyje numatytais atvejais tenkanti draudiko pelno dalis, apskaičiuojam […]
10. Draudimo apsauga – draudiko įsipareigojimas mokėti draudimo išmoką įvykus draudžiamajam įvykiui.
11. Draudimo ar perdraudimo įmonės filialas – pasinaudojant įsisteigimo teise įsteigtas struktūrinis draudimo ar perdraudimo įmonės padalinys arba atstovybė, esantys Euro […]
11^1. Draudimo ar perdraudimo tarpininko įmonės filialas – pasinaudojant įsisteigimo teise įsteigtas struktūrinis draudimo ar perdraudimo tarpininko įmonės padalinys arba […]
12. Draudimo įmoka – draudimo sutartyje nurodyta pinigų suma, kurią draudėjas draudimo sutarties sąlygomis moka draudikui už draudimo apsaugą.
13. Draudimo įmonė – įmonė, šio įstatymo nustatyta tvarka gavusi draudimo veiklos licenciją.
14. Draudimo interesas – nuostoliai, kurių gali patirti draudėjas, apdraustasis arba naudos gavėjas įvykus draudžiamajam įvykiui.
15. Draudimo ir (ar) perdraudimo įmonių grupė – grupė, kurią sudaro dalyvaujanti įmonė, jos patronuojamosios įmonės ir įmonės, kuriose dalyvaujanti įmonė ar jos patronuoj […]
1) viena iš įmonių, centralizuotai koordinuodama veiklą, daro lemiamą poveikį kitų grupę sudarančių įmonių priimamiems sprendimams, įskaitant finansinius sprendimus (cent […]
2) ryšių užmezgimas ir nutraukimas siekiant šio įstatymo II skyriaus ketvirtajame skirsnyje nustatytų tikslų iš anksto patvirtinamas draudimo ir (ar) perdraudimo įmonių g […]
16. Draudimo ir (ar) perdraudimo įmonių grupės įmonių tarpusavio sandoris – sandoris draudimo ir (ar) perdraudimo įmonių grupės viduje, kai draudimo ar perdraudimo įmonė, […]
17. Draudimo ir (ar) perdraudimo įmonių grupės priežiūros institucija – pagal šio įstatymo 63 straipsnyje nustatytas taisykles skiriama priežiūros institucija, atsakinga  […]
18. Draudimo ir (ar) perdraudimo techniniai atidėjiniai – teisės aktų nustatyta tvarka apskaičiuoti draudiko ar perdraudiko įsipareigojimai, atsirandantys iš draudimo ir  […]
19. Draudimo išmoka – pinigų suma, kurią įvykus draudžiamajam įvykiui draudikas privalo išmokėti draudėjui ar kitam asmeniui, turinčiam teisę į draudimo išmoką, arba kita […]
20. Draudimo kontroliuojančioji įmonė – patronuojančioji įmonė, kuri nėra mišrios veiklos finansų kontroliuojančioji įmonė ir kurios pagrindinis tikslas yra įsigyti ir tu […]
21. Draudimo laikotarpis – laiko tarpas nuo draudimo apsaugos pradžios iki pabaigos, kuris nebūtinai sutampa su draudimo sutarties terminu.
22. Draudimo liudijimas – draudiko išduodamas draudėjo pasirinkimu atspausdintas arba elektroninis dokumentas, kuriuo patvirtinamas draudimo sutarties sudarymas.
23. Draudimo objektas – turtiniai interesai, susiję su asmens gyvybe, sveikata, turtu ar civiline atsakomybe.
24. Draudimo priežiūros institucija – institucija, prižiūrinti draudimo, perdraudimo, draudimo ar perdraudimo produktų platinimo veiklą. Lietuvos Respublikoje šią veiklą  […]
25. Draudimo priežiūros institucijų kolegija – iš Europos ekonominės erdvės valstybių draudimo priežiūros institucijų sudarytas nuolatinis kintančios sudėties organas, ku […]
25^1. Draudimo principu pagrįstas investicinis produktas – kaip tai apibrėžta 2014 m. lapkričio 26 d. Europos Parlamento ir Tarybos reglamente (ES) Nr. 1286/2014 dėl mažm […]
1) šio įstatymo 7 straipsnio 3 dalyje nurodytoms draudimo grupėms priskirtinų ne gyvybės draudimo produktų;
2) gyvybės draudimo sutarčių, kai draudimo išmokos pagal sutartį išmokamos tik dėl mirties arba darbingumo netekimo dėl sužalojimo, ligos ar negalios;
3) pensijų produktų, kurių pirminė paskirtis pagal Lietuvos Respublikos teisės aktus yra užtikrinti investuotojui pajamas išėjus į pensiją ir kurie suteikia investuotojui […]
4) profesinių pensijų produktų, kuriems taikomas Lietuvos Respublikos profesinių pensijų kaupimo įstatymas;
5) tam tikrų pensijų produktų, kai pagal Lietuvos Respublikos teisės aktus reikalaujama, kad darbdavys už juos mokėtų įmokas, ir nei darbdavys, nei darbuotojas negali pas […]
25^2. Draudimo produktų platinimas – ūkinė veikla, kai konsultuojama dėl galimybės sudaryti draudimo sutartis, siūloma sudaryti draudimo sutartis ar atliekamas kitas su d […]
1) nenuolatinis informacijos draudimo klausimais teikimas vykdant kitokią profesinę veiklą, kai informacija teikiama neturint tikslo padėti informacijos gavėjui sudaryti  […]
2) vien tik draudžiamųjų įvykių administravimas, žalos (nuostolių) ir reikalavimo išmokėti draudimo išmoką dydžio nustatymas bei ekspertinis reikalavimų išmokėti draudimo […]
3) vien duomenų ir informacijos apie potencialius draudėjus teikimas draudimo tarpininkams, draudimo įmonėms, kai informacijos teikėjas nesiima jokių papildomų veiksmų si […]
25^3. Draudimo produktų platintojas – draudimo tarpininkas, papildomos draudimo veiklos tarpininkas arba draudikas.
25^4. Draudimo produktų platintojo rekomendacija (toliau – rekomendacija) – draudimo produktų platintojo asmeninis pasiūlymas dėl draudimo sutarties, teikiamas draudėjui  […]
26. Draudimo rizika – tikėtinas pavojus, gresiantis draudimo objektui.
27. Draudimo suma – draudimo sutartyje nurodyta arba draudimo sutartyje nustatyta tvarka apskaičiuojama pinigų suma, kurios negali viršyti draudimo išmoka, išskyrus draud […]
28. Draudimo taisyklės – draudiko parengtos draudimo sutarties standartinės sąlygos.
29. Draudimo tarpininkas – asmuo, už atlygį vykdantis draudimo produktų platinimo veiklą, išskyrus draudimo ar perdraudimo įmonę ar jos darbuotojus ir papildomos draudimo […]
30. Neteko galios 2018-10-01.
31. Draudimo veikla – ūkinė veikla, kuria draudimo sutarties pagrindu už draudimo įmoką prisiimama kito asmens nuostolių rizika ar kitaip siekiama apsaugoti šio asmens tu […]
32. Draudimo veiklos rizika – nuostolių rizika arba rizika, susijusi su nepalankiais draudimo įsipareigojimų vertės pokyčiais, kurių priežastis – netinkamos kainų nustaty […]
33. Draudžiamasis įvykis – draudimo sutartyje nurodytas atsitikimas, kuriam įvykus draudikas privalo mokėti draudimo išmoką.
34. Europos ekonominės erdvės valstybė – Europos Sąjungos valstybė narė, Islandijos Respublika, Norvegijos Karalystė, Lichtenšteino Kunigaikštystė.
35. Europos ekonominės erdvės valstybė, kurioje yra draudimo rizika, – Europos ekonominės erdvės valstybė, kurioje:
1) yra turtas, kai draudimo sutartis sudaroma dėl pastatų ar pastatų ir juose esančio turto, jei šis turtas draudžiamas ta pačia draudimo sutartimi;
2) yra registruota bet kurios rūšies transporto priemonė, dėl kurios sudaryta draudimo sutartis. Teikiant transporto priemonių valdytojų civilinės atsakomybės privalomojo […]
3) draudėjas ne ilgesniam kaip 4 mėnesių terminui sudarė draudimo sutartį dėl kelionės ar atostogų draudimo rizikų, nesvarbu, kuriai draudimo grupei priklausytų šios drau […]
4) yra draudėjo įprastinė gyvenamoji vieta arba draudėjo buveinė, filialas ar atstovybė, dėl kurių sudaryta draudimo sutartis, tačiau tik visais kitais atvejais, neaptart […]
36. Europos ekonominės erdvės valstybė, kurioje teikiamos paslaugos, – teikiant draudimo paslaugas – Europos ekonominės erdvės valstybė, kurioje yra draudimo rizika, ar į […]
37. Finansinė draudimo ir perdraudimo įmonių priežiūra – draudimo ir perdraudimo įmonių veiklos, jų mokumo, techninių atidėjinių skaičiavimo, draudimo ir perdraudimo įmon […]
>>> 38. Finansų įstaiga – kaip tai apibrėžta Lietuvos Respublikos finansų įstaigų įstatyme. Šiame įstatyme finansų įstaiga taip pat yra draudimo įmonė, perdraudimo įmonė, draudimo kontroliuojančioji įmonė ir mišrios veiklos finansų kontroliuojančioji įmonė.
39. Garantinis iždas – draudikų, Lietuvos Respublikoje vykdančių šio įstatymo 7 straipsnio 3 dalies 10 punkte nustatytos draudimo grupės veiklą (išskyrus vežėjų civilinės […]
40. Gyvybės draudimas – turtinių interesų, susijusių su fizinio asmens gyvybe ir (ar) kapitalo kaupimu, draudimas, kai dėl apdraustojo mirties, kitokio draudžiamojo įvyki […]
41. Glaudus ryšys – ryšys tarp asmenų, pasireiškiantis kontrole arba dalyvavimu. Jei asmuo kontroliuoja du ar daugiau fizinių ar juridinių asmenų, laikoma, kad pastarieji […]
42. Intervencinės priemonės – teismo ar Lietuvos banko taikomos priemonės, kurių paskirtis – išsaugoti ar atkurti draudimo įmonės ar trečiosios valstybės draudimo įmonės  […]
42^1. Investavimo krypties valdymas – sprendimų dėl investicinių priemonių, kurios atitinka investavimo kryptį, priėmimas ir kita tiesiogiai su tokių sprendimų priėmimu s […]
42^2. Investavimo kryptis – visuma investicinių priemonių, kurias draudiko siūlymu pasirenka draudėjas, sudarantis gyvybės draudimo, susijusio su investiciniais fondais,  […]
43. Įsipareigojimo pagal gyvybės draudimo sutartį Europos ekonominės erdvės valstybė – Europos ekonominės erdvės valstybė, kurioje yra įprastinė draudėjo, sudariusio gyvy […]
44. Įsisteigimo teisė – teisė kitoje Europos ekonominės erdvės valstybėje steigti draudimo ar perdraudimo įmonės filialą, draudimo ar perdraudimo tarpininkų, papildomos d […]
45. Išperkamoji suma – suma, kuri apskaičiuojama aktuariniais metodais, atsižvelgiant į sumokėtų draudimo įmokų dalį, skirtą kapitalui kaupti, sutarties galiojimo metu su […]
46. Kartu veikiantys asmenys – du ar daugiau asmenų, kurie, remdamiesi aiškiai sudarytu ar numanomu žodiniu ar rašytiniu susitarimu, įgyvendina ar siekia įgyvendinti savo […]
47. Kita Europos ekonominės erdvės valstybė – Europos ekonominės erdvės valstybė, išskyrus Lietuvos Respubliką.
48. Kitos Europos ekonominės erdvės valstybės draudimo įmonė – įmonė, pagal kitos Europos ekonominės erdvės valstybės teisės aktus turinti teisę vykdyti draudimo veiklą.
49. Kitos Europos ekonominės erdvės valstybės perdraudimo įmonė – įmonė, pagal kitos Europos ekonominės erdvės valstybės teisės aktus turinti teisę vykdyti perdraudimo ve […]
50. Kontrolė – patronuojančiosios ir patronuojamosios įmonės santykiai, atitinkantys šio straipsnio 62 ir 63 dalyse nustatytus kriterijus, arba analogiški fizinio ar juri […]
51. Kredito rizika – nuostolių arba nepalankių finansinės padėties pokyčių rizika dėl vertybinių popierių emitentų, sandorio šalių ir visų skolininkų, darančių poveikį dr […]
52. Likvidumo rizika – rizika, kad draudimo ar perdraudimo įmonė nesugebės susigrąžinti investuotų lėšų ir realizuoti turto, kad įvykdytų savo finansinius įsipareigojimus […]
53. Mišrios veiklos draudimo kontroliuojančioji įmonė – patronuojančioji įmonė, kurios bent viena iš patronuojamųjų įmonių yra draudimo ar perdraudimo įmonė arba kitos Eu […]
54. Mišrios veiklos finansų kontroliuojančioji įmonė – kaip tai apibrėžta Lietuvos Respublikos įmonių, priklausančių finansų konglomeratui, papildomos priežiūros įstatyme […]
55. Nacionalinis draudikų biuras – pagal Jungtinių Tautų Europos ekonomikos reikalų komisijos Vidaus transporto komiteto Kelių transporto pakomitečio 1949 m. sausio 25 d. […]
56. Naudos gavėjas – draudimo sutartyje nurodytas asmuo arba draudėjo, o draudimo sutartyje nustatytais atvejais ir apdraustojo paskirtas asmuo, turintis teisę gauti drau […]
57. Neatšaukiamas naudos gavėjas – naudos gavėjas, kuris negali būti vienašališkai, be paties naudos gavėjo sutikimo, draudėjo (ar draudimo sutartyje nustatytais atvejais […]
58. Nukentėjęs trečiasis asmuo – teikiant civilinės atsakomybės draudimo paslaugas – asmuo, kuriam draudėjas ar apdraustasis padarė žalos.
59. Operacinė rizika – nuostolių rizika dėl darbuotojų, sistemų, netinkamų ar nepavykusių vidaus procesų arba išorės įvykių poveikio.
60. Pakankamas draudimo ar perdraudimo įmonės akcijų paketas – tiesiogiai ar netiesiogiai valdoma draudimo ar perdraudimo įmonės įstatinio kapitalo ar balsavimo teisių vi […]
61. Pakartotinis perdraudimas (retrocesija) – prisiimto ar perduoto perdraudimo perdraudimas.
61^1. Papildomos draudimo veiklos tarpininkas – asmuo, išskyrus kredito įstaigą ar investicinę įmonę, kurios apibrėžtos 2013 m. birželio 26 d. Europos Parlamento ir Taryb […]
62. Patronuojamoji (dukterinė) įmonė – įmonė, kuri atitinka bent vieną iš šių kriterijų:
1) įmonė, kurioje kita įmonė turi daugumą akcininkų ar kitų dalyvių balsų;
2) įmonė, kurioje kita įmonė, būdama pirmosios įmonės akcininkė ar dalyvė, turi teisę skirti ir atšaukti daugumą šios pirmosios įmonės administravimo, valdymo ar priežiūr […]
3) įmonė, kuriai pagal jos steigimo sandorio, įstatų nuostatas ar su kita įmone sudarytas sutartis ta kita įmonė turi galimybę daryti lemiamą poveikį;
4) įmonė, kurioje kita įmonė, remdamasi sudarytomis su akcininkais ar dalyviais sutartimis, kontroliuoja daugumą pirmosios įmonės akcininkų ar dalyvių balsų;
5) įmonė, kuriai, draudimo priežiūros institucijos nuomone, kita įmonė daro lemiamą poveikį;
6) įmonė, kuri pagal šios dalies 1–5 punktų kriterijus yra patronuojamosios įmonės patronuojamoji įmonė. Šiuo atveju ji laikoma patronuojančiosios įmonės, kurios patronuo […]
63. Patronuojančioji įmonė – įmonė, kuri atitinka bent vieną iš šių kriterijų:
1) įmonė turi daugumą akcininkų ar kitų dalyvių balsų kitoje įmonėje;
2) įmonė, būdama kitos įmonės akcininkė ar dalyvė, turi teisę skirti ir atšaukti daugumą šios įmonės administravimo, valdymo ar priežiūros organo narių;
3) įmonė turi galimybę daryti lemiamą poveikį kitai įmonei dėl sudarytų su šia įmone sutarčių arba dėl šios įmonės steigimo sandorio ar įstatų nuostatų;
4) įmonė, kuri dėl sutarčių, sudarytų su kitos įmonės akcininkais ar dalyviais, kontroliuoja daugumą šios kitos įmonės akcininkų ar dalyvių balsų;
5) atliekant draudimo ir (ar) perdraudimo įmonių grupės priežiūrą – įmonė, kuri, draudimo priežiūros institucijos nuomone, daro lemiamą poveikį kitai įmonei.
63^1. Patvarioji laikmena – priemonė, kuria sudaroma galimybė draudėjui, apdraustajam, naudos gavėjui ar nukentėjusiam trečiajam asmeniui saugoti asmeniškai jam skirtą in […]
64. Perdraudėjas – draudimo ar perdraudimo įmonė, perduodanti savo prisiimtos rizikos dalį kitai draudimo ar perdraudimo įmonei.
65. Perdraudikas – draudimo ar perdraudimo įmonė, perimanti tam tikrą rizikos dalį iš kitos draudimo ar perdraudimo įmonės.
66. Perdraudimo įmonė – įmonė, šio įstatymo nustatyta tvarka gavusi perdraudimo veiklos licenciją.
66^1. Perdraudimo produktų platinimas – ūkinė veikla, įskaitant veiklą, kurią perdraudimo įmonė vykdo be perdraudimo tarpininko pagalbos, kai konsultuojama dėl galimybės  […]
1) nenuolatinis informacijos teikimas vykdant kitokią profesinę veiklą, jei informacija teikiama neturint tikslo padėti informacijos gavėjui sudaryti ar vykdyti perdraudi […]
2) vien tik perdraudžiamųjų įvykių administravimas, žalos (nuostolių) ir reikalavimo išmokėti perdraudimo išmoką dydžio nustatymas bei ekspertinis reikalavimų išmokėti pe […]
3) vien duomenų ir informacijos apie potencialius draudėjus teikimas perdraudimo tarpininkams, perdraudimo įmonėms, kai informacijos teikėjas nesiima jokių papildomų veik […]
66^2. Perdraudimo produktų platintojas – asmuo, už atlygį vykdantis perdraudimo produktų platinimo veiklą.
67. Perdraudimo tarpininkas – asmuo, už atlygį vykdantis perdraudimo produktų platinimo veiklą, išskyrus perdraudimo įmonę ar jos darbuotojus. Lietuvos Respublikoje perdr […]
68. Neteko galios 2018-10-01.
69. Perdraudimo veikla:
1) ūkinė veikla, kuria prisiimama draudiko ar perdraudiko perduodama rizika;
2) veikla, kai draudimo ar perdraudimo įmonė, išskyrus „Lloyd’s“ draudikų asociaciją, prisiima riziką, perduodamą bet kurio „Lloyd’s“ nario;
3) veikla, kai draudimo paslaugas perdraudikas teikia subjektui, pagal Lietuvos Respublikos profesinių pensijų kaupimo įstatymą turinčiam teisę vykdyti profesinių pensijų […]
70. Priklausoma draudimo ar perdraudimo įmonė – draudimo ar perdraudimo įmonė, kurios tikslas – teikti draudimo ar perdraudimo paslaugas išimtinai patronuojančiajai įmone […]
71. Neteko galios 2018-10-01.
72. Reguliuojama rinka:
1) Lietuvos Respublikoje veikianti rinka, įtraukta į Lietuvos Respublikos reguliuojamų rinkų sąrašą;
2) kitoje Europos Sąjungos valstybėje narėje veikianti rinka, įtraukta į tos Europos Sąjungos valstybės narės reguliuojamų rinkų sąrašą;
3) trečiojoje valstybėje veikianti rinka, pripažinta draudimo įmonės buveinės valstybės narės ir atitinkanti reikalavimus, lygiaverčius nustatytiems Lietuvos Respublikos  […]
73. Ribotas perdraudimas – perdraudimas, kai tiesioginiai didžiausi tikėtini nuostoliai (suprantami kaip didžiausia perduota ekonominė rizika, kurią lemia tiek apdraustos […]
74. Rinkos rizika – nuostolių arba nepalankių finansinės padėties pokyčių rizika, atsirandanti tiesiogiai ar netiesiogiai dėl turto, įsipareigojimų ir finansinių priemoni […]
75. Rizikos koncentracija – rizikos susitelkimas, dėl kurio galimi nuostoliai, keliantys grėsmę draudimo ar perdraudimo įmonės mokumui ir finansinei būklei.
76. Rizikos mažinimo priemonės – priemonės, kuriomis naudodamasi draudimo ar perdraudimo įmonė gali perduoti visą riziką ar jos dalį kitai šaliai.
77. Specialioji įmonė – įmonė, kuri perima draudimo ar perdraudimo įmonių riziką ir kuri siekia užsitikrinti prisiimtų įsipareigojimų įvykdymą pajamomis, gautomis išleidu […]
78. Suderintieji kolektyvinio investavimo subjektai – kaip tai apibrėžta Lietuvos Respublikos kolektyvinio investavimo subjektų įstatyme.
79. Susijusi įmonė – patronuojamoji įmonė arba įmonė, kurioje šio straipsnio 4 dalyje nurodytais būdais dalyvauja kita įmonė.
80. Sveikatos draudimas – turtinių interesų, susijusių su fizinio asmens sveikata, draudimas, apimantis draudimą nuo nelaimingų atsitikimų ir draudimą nuo ligų.
81. Teisė teikti draudimo ar perdraudimo, draudimo ar perdraudimo produktų platinimo paslaugas – draudimo ar perdraudimo įmonės teisė kitoje Europos ekonominės erdvės val […]
82. Trečioji valstybė – valstybė, nepriklausanti Europos ekonominei erdvei.
83. Trečiosios valstybės draudimo įmonė – trečiojoje valstybėje registruota įmonė, kuri vykdo draudimo veiklą ir kuri, jeigu būtų registruota Lietuvos Respublikoje ar kit […]
84. Trečiosios valstybės perdraudimo įmonė – trečiojoje valstybėje registruota įmonė, kuri vykdo perdraudimo veiklą ir kuri, jeigu būtų registruota Lietuvos Respublikoje  […]
85. Turto draudimas – asmens turtinių interesų draudimas, kai draudimo išmokos dydis priklauso nuo tam asmeniui padarytų ar jo patirtų nuostolių, asmens turėtų kitų išlai […]
86. Veiklos ranga (angl. outsourcing) – pagal draudimo ar perdraudimo įmonės ir prižiūrimo ar neprižiūrimo paslaugų teikėjo susitarimą vykdoma veikla (draudimo ar perdrau […]

### 9a8e56866dbb
Tool says: a term is said to be defined in a law that does not define it.
Details: Sąvoka „Finansų įstaiga“ apibrėžiama pagal  finansų įstaigų įstatymas, bet tarp ten apibrėžtų sąvokų tokios nerasta
A possible definition in the cited law: ['heading', '4 str.']
Every line of the cited law that uses the term in a defining sentence: 1. Šis Įstatymas nustato, kokios paslaugos yra laikomos finansinėmis paslaugomis, reikalavimus finansų įmonių ir kredito įstaigų, kurios verčiasi finansinių paslaugų teikimu, steigėjams, dalyviams bei vadovams, šių teises ir pareigas, finansų įstaigų steigimo, veiklos, jos pabaigos ir pertvarkymo sąlygas, tvarką bei ypatumus, taip pat finansų įstaigų, teikiančių licencines finansines paslaugas, veiklos priežiūros sąlygas, tvarką bei ypatumus. | 2. Šis Įstatymas taikomas visoms finansų įstaigoms – Lietuvos Respublikos juridiniams asmenims ir užsienio valstybių finansų įstaigų padaliniams, kurie veikia Lietuvos Respublikoje ir verčiasi finansinių paslaugų, nustatytų šio Įstatymo 3 straipsnyje, teikimu Lietuvos Respublikoje, jeigu Lietuvos Respublikos tarptautinės sutartys nenustato ko kita. | 4. Balansinis finansinis turtas – grynieji pinigai kasoje, pinigai sąskaitose bankuose ir kitose kredito įstaigose, reikalavimo teisės į finansų įstaigai mokėtinas pinigų sumas arba pagal paskolų sutartis grąžintiną kitokį turtą, įsigytus skolos vertybinius popierius, kitus finansų įstaigos kliento įsipareigojimus mokėti, grąžinti arba perleisti finansinį turtą, nuosavybės vertybiniai popieriai arba kitokios teisės. | 5. Bendrieji atidėjiniai (atidėjimai) – tam tikros sukauptos piniginės lėšos, sudaromos ir skirtos galimiems finansų įstaigos veiklos nuostoliams sumažinti (padengti). | 6. Finansinė garantija – finansų įstaigos įstatymų nustatyta tvarka suteikta garantija, kuria neatšaukiamai įsipareigojama išmokėti garantijoje nustatytą pinigų sumą, jeigu bus įvykdytos visos garantijoje nurodytos sąlygos. | 7. Finansų įmonė – Lietuvos Respublikos įmonė arba užsienio valstybės įmonės padalinys, kurie veikia Lietuvos Respublikoje įstatymų ar Europos Sąjungos teisės aktų, reglamentuojančių finansinių paslaugų teikimą ir finansų įstaigų veiklą, nustatyta tvarka ir kurių pagrindinę veiklos dalį sudaro vienos arba daugiau šio Įstatymo 3 straipsnio 1 dalyje, išskyrus 1 punktą, nurodytų finansinių paslaugų teikimas.
Adopted / register number of the citing law: Lietuvos Respublikos draudimo įstatymas

---

## Lietuvos Respublikos elektroninės atpažinties ir elektroninių operacijų patikimumo užtikrinimo paslaugų įstatymas
Citing article, whole:
20 straipsnis. Įstatymo įgyvendinimas ir taikymas
1. Kvalifikuoti patikimumo užtikrinimo paslaugų teikėjai per 3 mėnesius nuo šio įstatymo įsigaliojimo dienos privalo priežiūros įstaigai pateikti dokumentus, kuriais patvirtinama, kad kvalifikuotas patikimumo užtikrinimo paslaugų teikėjas yra apdraudęs savo civilinę atsakomybę pagal šio įstatymo 10 straipsnio 2 dalies reikalavimus. Kvalifikuotam patikimumo užtikrinimo paslaugų teikėjui nepateikus šioje dalyje nurodytų dokumentų per nustatytą terminą, priežiūros įstaiga Reglamento (ES) Nr. 910/2014 nustatyta tvarka inicijuoja kvalifikuoto patikimumo užtikrinimo paslaugos teikėjo statuso panaikinimą.
2. Kituose Lietuvos Respublikos teisės aktuose vartojamos sąvokos „saugus elektroninis parašas“, „elektroninio parašo priežiūros institucija“, „saugus elektroninis parašas, sukurtas saugia parašo formavimo įranga ir patvirtintas galiojančiu kvalifikuotu sertifikatu“, „kvalifikuotas sertifikatas“ ir šio įstatymo sąvokos „pažangusis elektroninis parašas“, „patikimumo užtikrinimo paslaugų priežiūros įstaiga“, „kvalifikuotas elektroninis parašas“, „kvalifikuotas elektroninio parašo sertifikatas“ yra tapačios.
>>> 3. Kituose Lietuvos Respublikos teisės aktuose pateiktos nuorodos į Lietuvos Respublikos elektroninio parašo įstatymą yra laikomos nuorodomis į Reglamentą (ES) Nr. 910/2014 ir šį įstatymą.

### ac6fbcef03a9
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2018-05-09: Lietuvos Respublikos elektroninio parašo įstatymas
Register: the cited law is not in force since 2018-05-09.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos elektroninio parašo įstatymas; būsena – negalioja; priimtas 2000-07-11; įsigaliojo 2000-07-26; nebegalioja nuo 2018-05-09 (https://e-tar.lt/portal/lt/legalAct/TAR.382345294FBF). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos elektroninės atpažinties ir elektroninių operacijų patikimumo užtikrinimo paslaugų įstatymas

---

## Lietuvos Respublikos akcinių bendrovių įstatymas
Citing article, whole:
47^1 straipsnis. Akcijų suteikimas
1. Akcijos gali būti suteikiamos bendrovės, patronuojančios ar dukterinės bendrovės darbuotojams, įskaitant bendrovės, patronuojančios ar dukterinės bendrovės vadovą, bendrovės, patronuojančios ar dukterinės bendrovės stebėtojų tarybos nariams, valdybos nariams, kurie šias akcijas įgyja neatlygintinai arba iš dalies atlygintinai, šiame straipsnyje nustatyta tvarka. Akcijos gali būti suteikiamos tik fiziniams asmenims. Akcijos negali būti suteikiamos asmeniui, kuris yra bendrovės, patronuojančios ar dukterinės bendrovės akcininkas ir kuriam nuosavybės teise priklausančios akcijos suteikia 1/20 ar daugiau visų balsų. Kai akcijas suteikia bankas ar finansų maklerio įmonė, nustatant galimybę akcininkui šiame straipsnyje nustatyta tvarka suteikti akcijų ir tuo tikslu skaičiuojant akcininkui nuosavybės teise priklausančių akcijų suteikiamų balsų dydį, neįtraukiamos tos jam nuosavybės teise priklausančios akcijos, kurios skirtos kaip išmoka už veiklos rezultatus jam kaip darbuotojui, kurio profesinė veikla ir (ar) priimami sprendimai gali turėti reikšmingą įtaką prisiimamai rizikai.
2. Akcijos suteikiamos išleidžiant naują akcijų (paprastųjų akcijų, privilegijuotųjų akcijų ar darbuotojų akcijų statusą turinčių paprastųjų akcijų) emisiją arba perleidžiant bendrovės turimas savas akcijas.
3. Suteikti akcijas bendrovė gali šiais atvejais:
1) bendrovėje yra sudarytas rezervas akcijoms suteikti, kai akcijos suteikiamos išleidžiant naują akcijų emisiją. Rezervo akcijoms suteikti dydis turi būti ne mažesnis už suteikiamų akcijų emisijos kainų sumą, kai akcijos suteikiamos neatlygintinai, ir (ar) suteikiamų akcijų emisijos kainų sumos ir sumų, kurias už akcijas moka jas įgyjantys asmenys, skirtumą, kai akcijos suteikiamos iš dalies atlygintinai;
>>> 2) bendrovė turi įsigijusi savų akcijų šio Įstatymo [[54 straipsnyje]] nustatyta tvarka, kai akcijos suteikiamos perleidžiant bendrovės savas akcijas.
4. Akcijos suteikiamos vadovaujantis Akcijų suteikimo taisyklėmis. Akcijų suteikimo taisyklių rengimo iniciatyvos teisę turi bendrovės akcininkai, kuriems priklausančios akcijos suteikia ne mažiau kaip 1/20 visų balsų, bendrovės darbuotojų grupė, kuri sudaro ne mažiau kaip 1/3 visų bendrovės darbuotojų, taip pat bendrovės vadovas, valdyba, stebėtojų taryba. Akcijų suteikimo taisyklių rengimo iniciatoriai, išskyrus bendrovės vadovą, bendrovės vadovui pateikia paraišką, kurioje turi būti pagrindžiamas akcijų suteikimo darbuotojams ir (ar) organų nariams tikslingumas ir pateikiami pasiūlymai dėl Akcijų suteikimo taisyklių turinio. Bendrovės vadovas Akcijų suteikimo taisyklių projektą parengia ne vėliau kaip per 30 dienų nuo paraiškos gavimo bendrovėje dienos ir pateikia jį svarstyti valdybos, jeigu valdyba nesudaryta, – stebėtojų tarybos posėdyje, o jeigu nesudaryta ir stebėtojų taryba, – inicijuoja visuotinio akcininkų susirinkimo sušaukimą. Visuotinio akcininkų susirinkimo sprendimas dėl Akcijų suteikimo taisyklių patvirtinimo turi būti priimtas ne vėliau kaip per 6 mėnesius nuo paraiškos gavimo bendrovėje dienos arba nuo Akcijų suteikimo taisyklių projekto parengimo dienos, kai Akcijų suteikimo taisyklių rengimo iniciatorius yra bendrovės vadovas.
5. Akcijų suteikimo taisyklėse turi būti nustatyta:
1) suteikiamų akcijų klasė, nominali vertė;
2) asmenų grupės, kurioms suteikiamos akcijos;
3) būdas, kuriuo suteikiamos akcijos (neatlygintinai ir (ar) iš dalies atlygintinai) (toliau šiame straipsnyje – akcijų suteikimo būdas);
4) bendrovės organas (organai), kuris (kurie) priima sprendimą dėl akcijų suteikimo;
5) tvarka, kuria privalo vadovautis bendrovės organas, priimdamas sprendimą dėl akcijų suteikimo;
6) informacijos apie šių taisyklių taikymą pateikimo visuotiniam akcininkų susirinkimui tvarka;
7) susipažinimo su šiomis taisyklėmis tvarka, jeigu šios taisyklės nėra skelbiamos bendrovės interneto svetainėje.
6. Akcijų suteikimo taisyklėse gali būti nustatyta maksimali įstatinio kapitalo dalis, kurią gali sudaryti suteikiamos akcijos, akcijų suteikimo šaltinis (nauja akcijų emisija ir (ar) savų akcijų perleidimas), taip pat šio Įstatymo 15 straipsnio 1 dalies 2, 3 ir 6 punktuose nustatytų turtinių teisių apribojimai ir disponavimo suteiktomis akcijomis sąlygos (suvaržymai) bei šių apribojimų ir sąlygų (suvaržymų) taikymo terminai.
7. Akcijų suteikimo taisyklės gali būti nuolatinio pobūdžio arba jų taikymas gali būti apibrėžtas konkrečiu laikotarpiu ar įvykiu, kuris nurodomas Akcijų suteikimo taisyklėse.
8. Kai Akcijų suteikimo taisyklėse nurodoma, kad akcijos gali būti suteikiamos iš dalies atlygintinai, Akcijų suteikimo taisyklėse papildomai nurodoma apmokėjimo už akcijas tvarka, nurodant, kokią akcijos nominalios vertės dalį (sumą) turi apmokėti ją įgyjantis asmuo, arba nustatoma šios dalies (sumos) apskaičiavimo tvarka.
9. Kai Akcijų suteikimo taisyklėse nurodoma, kad akcijos gali būti suteikiamos neatlygintinai arba iš dalies atlygintinai, Akcijų suteikimo taisyklėse turi būti nustatyta akcijų suteikimo būdo pasirinkimo tvarka.
10. Jeigu Akcijų suteikimo taisyklėse nurodytos kelios asmenų grupės, kurioms suteikiamos akcijos ir atitinkamai keli bendrovės organai, kurie turi teisę priimti sprendimą dėl akcijų suteikimo, šiose taisyklėse turi būti aiškiai atskirta šių bendrovės organų kompetencija.
11. Sprendimo dėl akcijų suteikimo negali priimti bendrovės organas, kurio nariams akcijos suteikiamos.
12. Akcijų suteikimo taisyklės skelbiamos bendrovės interneto svetainėje arba sudaroma galimybė bendrovės akcininkams, darbuotojams ir (ar) organų nariams ir, jeigu taip nustatyta šiose taisyklėse, kitiems asmenims su jomis susipažinti bendrovės buveinėje. Kai Akcijų suteikimo taisyklėse nustatomos disponavimo suteiktomis akcijomis sąlygos (suvaržymai), šių sąlygų (suvaržymų) faktą patvirtinantis dokumentas pateikiamas juridinių asmenų registro duomenų tvarkytojui per 10 darbo dienų nuo visuotinio akcininkų susirinkimo sprendimo dėl Akcijų suteikimo taisyklių patvirtinimo dienos.
13. Šio straipsnio nuostatos netaikomos bendrovėms, kurių akcijos ar dalis akcijų, suteikiančių daugiau kaip 1/2 visų balsų šių bendrovių visuotiniame akcininkų susirinkime, priklauso valstybei ar savivaldybei nuosavybės teise, taip pat šių bendrovių dukterinėms bendrovėms.

### 3a378fcf8d34
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 47^1 str. 3 d. 2 p. siunčia į 54 str., o 54 str. 2 d. 5 p. ( akcinių bendrovių įstatymas) siunčia atgal į 47^1 str.
Reference: „54 straipsnyje“ at 47^1 str. 3 d. 2 p.
The other provision (54 str. 2 d. 5 p.): 5) savų akcijų pardavimo tvarka ir minimali pardavimo kaina, išskyrus atvejus, kai akcijos įsigyjamos siekiant suteikti bendrovės akcijų bendrovės, patronuojančios ar dukterinės bendrovės darbuotojams, įskaitant bendrovės, patronuojančios ar dukterinės bendrovės vadovą, stebėtojų tarybos nariams, valdybos nariams šio Įstatymo 47^1 straipsnyje nustatyta tvarka, skirti bendrovės akcijų kaip išmoką už veiklos rezultatus darbuotojams, kurių profesinė veikla ir (ar) priimami sprendimai gali turėti re
Adopted / register number of the citing law: Lietuvos Respublikos akcinių bendrovių įstatymas

### 850273dcf721
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 47^1 str. 3 d. 2 p. siunčia į 54 str., o 54 str. 11 d. ( akcinių bendrovių įstatymas) siunčia atgal į 47^1 str.
Reference: „54 straipsnyje“ at 47^1 str. 3 d. 2 p.
The other provision (54 str. 11 d.): Bendrovės akcijos, įgytos šio straipsnio 2^1 dalyje nurodyto bendrovės valdymo organo sprendimu, turi būti perleistos (suteiktos) bendrovės, patronuojančios ar dukterinės bendrovės darbuotojų nuosavybėn šio Įstatymo 47^1 straipsnyje nustatyta tvarka ne vėliau kaip per 12 mėnesių nuo jų įgijimo.
Adopted / register number of the citing law: Lietuvos Respublikos akcinių bendrovių įstatymas

---

## Dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos priėmimą
Citing article, whole:
4 straipsnis. Asmenims, atliekantiems laisvės atėmimo
¶1 bausmę:
1) už valstybinio ar visuomeninio turto grobimą atvirosios
¶2 vagystės būdu sunkinančiomis aplinkybėmis (Baudžiamojo kodeko 91
¶3 straipsnio 2, 3 ir 4 dalys); plėšimą, turint tikslą užvaldyti
>>> ¶4 valstybinį ar visuomeninį turtą (Baudžiamojo kodekso 92
¶5 straipsnis); prievartavimą valstybinio ar visuomeninio turto
>>> ¶6 sunkinančiomis aplinkybėmis (Baudžiamojo kodekso [[96 straipsnis]]);
>>> ¶7 tyčinį nužudymą (Baudžiamojo kodekso [[104 straipsnis]]); motinos
>>> ¶8 tyčinį nužudymą savo naujagimio (Baudžiamojo kodekso 106
>>> ¶9 straipsnis); nužudymą dėl neatsargumo (Baudžiamojo kodekso 109
¶10 straipsnis); tyčinį sunkų kūno sužalojimą (Baudžiamojo kodekso

### c854470ecef3
Tool says: the reference is older than the law that has this title today.
Details: „104 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „104 straipsnis“ at 4 str. 1 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos priėmimą

### 7db81633af84
Tool says: the reference is older than the law that has this title today.
Details: „106
straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „106
straipsnis“ at 4 str. 1 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos priėmimą

### f335d74746cf
Tool says: the reference is older than the law that has this title today.
Details: „109
straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „109
straipsnis“ at 4 str. 1 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos priėmimą

### 0b9ff239679b
Tool says: the reference is older than the law that has this title today.
Details: „92
straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „92
straipsnis“ at 4 str. 1 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos priėmimą

### 3d368ce33650
Tool says: the reference is older than the law that has this title today.
Details: „96 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „96 straipsnis“ at 4 str. 1 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos priėmimą

---

## Lietuvos Respublikos labdaros ir paramos fondų įstatymas
Citing article, whole:
16 straipsnis. Paramos dalykų perdavimas sutartimi, testamentu
1. Paramos teikėjas paramos dalykus fondui gali perduoti paramos sutartimi ar testamentu.
2. Paramos sutartyje ar testamente privalo būti nurodytas paramos dydis.
3. Paramos sutartyje ar testamente gali būti nurodyti:
1) paramos dalykų panaudojimo tikslai, neprieštaraujantys fondo įstatuose nustatytiems visuomenei naudingiems tikslams;
2) paramos teikėjo arba testamento vykdytojo, įpėdinio ar teismo paskirto palikimo administratoriaus informavimo apie perduotų paramos dalykų valdymą ir jo pabaigą tvarka;
3) fondo prievolė šiame įstatyme nustatytais atvejais grąžinti paramos teikėjui perduotus paramos dalykus ir šios prievolės įgyvendinimo tvarka;
4) paramos teikėjo teisė kreiptis į teismą dėl fondo veiklos, valdant perduotus paramos dalykus, tyrimo;
5) paramos teikėjo reikalavimas, kad jo suteikta parama ar iš jos gautos pajamos būtų perduotos neliečiamajam kapitalui;
6) paramos teikėjo reikalavimas, kad jo perduota parama būtų apskaitoma atskirai nuo kito labdaros ir paramos fondo turto;
7) kitos sąlygos, neprieštaraujančios imperatyvioms įstatymų nuostatoms, fondo įstatams.
>>> 4. Jeigu testamente, kuriuo fondui perduodami paramos dalykai, nurodyti paramos dalykų panaudojimo tikslai ar kitos testamento nuostatos prieštarauja šio įstatymo ir fondo įstatų nuostatoms, visuotinis dalininkų susirinkimas per Civilinio kodekso [[5.60 straipsnyje]] nustatytą terminą išsprendžia fondo įstatų pakeitimo ar atsisakymo priimti palikimą klausimą.

### 5fb52f662dba
Tool says: the reference is older than the law that has this title today.
Details: „5.60 straipsnyje“ → Lietuvos Respublikos civilinio kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo įstatymas. Civilinis kodeksa civilinio kodekso
Reference: „5.60 straipsnyje“ at 16 str. 4 d.
Register: the law that has this title today is in force since 2001-07-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos civilinio kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo įstatymas. Civilinis kodeksas; būsena – galioja; priimtas 2000-07-18; įsigaliojo 2000-09-06; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.8A39C83848CB). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos labdaros ir paramos fondų įstatymas
