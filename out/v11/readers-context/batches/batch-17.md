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
>>> 2) įmonė, šio straipsnio [[5 dalyje]] nurodytais būdais dalyvaujanti kitoje įmonėje;
3) įmonė, nors ir nesusijusi šio straipsnio 62 ir 63 dalyse nustatytais ryšiais su kita ar kitomis įmonėmis, tačiau valdoma bendrai remiantis su šiomis įmonėmis sudarytomis sutartimis arba steigimo sandoriuose ar įstatuose esamomis nuostatomis;
4) įmonė, nors ir nesusijusi šio straipsnio 62 ir 63 dalyse nustatytais ryšiais su kita ar kitomis įmonėmis, tačiau jos ir kitos ar kitų įmonių dauguma administravimo, valdymo ar priežiūros organų narių per finansinius metus ir iki konsoliduotųjų finansinių ataskaitų rinkinio sudarymo yra tie patys asmenys.
5. Dalyvavimas – tiesioginis ar netiesioginis 20 ar daugiau procentų visų balsavimo teisių įmonės aukščiausiojo organo susirinkime turėjimas arba 20 ar daugiau procentų įmonės akcinio (pajinio ir pan.) kapitalo valdymas, taip pat kitokia reali ilgalaikė galimybė būnant įmonės akcininku ar dalyviu arba turint kitų su akciniu (pajiniu ir pan.) kapitalu susijusių teisių daryti poveikį sprendimams dėl įmonės veiklos. Atliekant draudimo ir (ar) perdraudimo įmonių grupės priežiūrą dalyvavimu taip pat laikomas tiesioginis ar netiesioginis įmonės balsavimo teisių ar kapitalo dalies turėjimas, dėl kurio, draudimo priežiūros institucijos nuomone, tai įmonei daromas lemiamas poveikis.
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
38. Finansų įstaiga – kaip tai apibrėžta Lietuvos Respublikos finansų įstaigų įstatyme. Šiame įstatyme finansų įstaiga taip pat yra draudimo įmonė, perdraudimo įmonė, dra […]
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

Cited place: in the same article, shown above.

OLDER EDITION (2015-01-01) of the cited article:
2 straipsnis. Pagrindinės šio įstatymo sąvokos
1. Aktuaras – draudimo matematikas.
2. Apdraustasis – gyvybės ir sveikatos draudimo sutartyje nurodytas fizinis asmuo, kurio gyvenime atsitikus draudžiamajam įvykiui draudikas privalo mokėti draudimo išmoką […]
3. Būtinoji mokumo atsarga – teisės aktų nustatyta tvarka apskaičiuojamas mokumo atsargos dydis, kuris privalo atitikti draudiko veiklos apimtį ir specifiką.
4. Civilinės atsakomybės draudimas – asmens turtinių interesų, atsirandančių iš galimos civilinės atsakomybės už nukentėjusiam trečiajam asmeniui ir (ar) jo turtui padary […]
5. Dalyvaujanti įmonė yra:
1) patronuojanti įmonė;
2) įmonė, šio straipsnio 6 dalyje nurodytais būdais dalyvaujanti kitoje įmonėje;
3) įmonė, nors ir nesusijusi šio straipsnio 28 ir 53 dalyse nustatytais ryšiais su kita ar kitomis įmonėmis, tačiau valdoma bendrai remiantis su šiomis įmonėmis sudarytomis sutartimis ar steigimo sandoriuose ar įstatuose esamomis nuostatomis;
4) įmonė, nors ir nesusijusi šio straipsnio 28 ir 53 dalyse nustatytais ryšiais su kita ar kitomis įmonėmis, tačiau jos ir kitos ar kitų įmonių dauguma administravimo, valdymo ar priežiūros organų narių per finansinius metus iki konsoliduotosios finansinės atskaitomybės sudarymo yra tie patys asmenys.
6. Dalyvavimas – tiesioginis ar netiesioginis 20 procentų ar daugiau visų balsavimo teisių įmonės aukščiausiojo organo susirinkime ar 20 procentų ar daugiau įmonės akcini […]
7. Didelė draudimo rizika – draudimo rizika, atitinkanti šio įstatymo 10 straipsnyje nurodytus kriterijus.
8. Draudėjas – asmuo, kuris arba kreipėsi į draudiką dėl draudimo sutarties sudarymo, arba kuriam draudikas pasiūlė sudaryti draudimo sutartį, arba kuris sudarė draudimo  […]
9. Draudikas – asmuo, teisės aktų nustatyta tvarka turintis teisę vykdyti draudimo veiklą.
10. Draudiko pelno dalis – draudėjui ir (ar) naudos gavėjui gyvybės draudimo su kapitalo kaupimu sutartyje numatytais atvejais tenkanti draudiko pelno dalis, apskaičiuoja […]
11. Draudimo apsauga – draudiko įsipareigojimas mokėti draudimo išmoką įvykus draudžiamajam įvykiui.
12. Draudimo įmoka – draudimo sutartyje nurodyta pinigų suma, kurią draudėjas draudimo sutarties sąlygomis moka draudikui už draudimo apsaugą.
14. Draudimo interesas – nuostoliai, kurių gali patirti draudėjas, apdraustasis arba naudos gavėjas įvykus draudžiamajam įvykiui.
15. Draudimo išmoka – pinigų suma, kurią įvykus draudžiamajam įvykiui draudikas privalo išmokėti draudėjui ar kitam asmeniui, turinčiam teisę į draudimo išmoką, arba kita […]
16. Draudimo kontroliuojančioji įmonė – patronuojanti įmonė, kurios bent viena iš dukterinių įmonių yra draudimo ar perdraudimo įmonė, kitos Europos Sąjungos valstybės na […]
17. Draudimo laikotarpis – laiko tarpas nuo draudimo apsaugos pradžios iki pabaigos, kuris nebūtinai sutampa su draudimo sutarties terminu.
18. Draudimo liudijimas – draudiko išduodamas dokumentas, kuriuo patvirtinamas draudimo sutarties sudarymas.
19. Draudimo objektas – turtiniai interesai, susiję su asmens gyvybe, sveikata, turtu ar civiline atsakomybe.
20. Draudimo rizika – tikėtinas pavojus, gresiantis draudimo objektui.
21. Draudimo suma – draudimo sutartyje nurodyta arba draudimo sutartyje nustatyta tvarka apskaičiuojama pinigų suma, kurios negali viršyti draudimo išmoka, išskyrus draud […]
22. Draudimo taisyklės – draudiko parengtos draudimo sutarties standartinės sąlygos.
23. Draudimo tarpininkas – asmuo, už atlygį vykdantis draudimo tarpininkavimo veiklą.
24. Draudimo tarpininkavimas – ūkinė komercinė veikla, kai siekiama supažindinti su galimybe sudaryti draudimo sutartį, siūloma sudaryti draudimo sutartį ar atliekamas ki […]
25. Draudimo techniniai atidėjiniai – teisės aktų nustatyta tvarka apskaičiuoti draudiko įsipareigojimai, atsirandantys iš draudimo ir (ar) perdraudimo sutarčių ar susiję […]
26. Draudimo veikla – ūkinė komercinė veikla, kuria draudimo sutarties pagrindu už draudimo įmoką prisiimama kito asmens nuostolių rizika ar kitaip siekiama apsaugoti šio […]
27. Draudžiamasis įvykis – draudimo sutartyje nurodytas atsitikimas, kuriam įvykus draudikas privalo mokėti draudimo išmoką.
28. Dukterinė įmonė – įmonė, kuri atitinka bent vieną iš šių kriterijų:
1) įmonė, kurioje kita įmonė turi daugumą akcininkų ar kitų dalyvių balsų;
2) įmonė, kurioje kita įmonė, būdama pirmosios įmonės akcininkė (dalyvė), turi teisę skirti ir atšaukti daugumą šios pirmosios įmonės administravimo, valdymo ar priežiūro […]
3) įmonė, kuriai pagal jos steigimo sandorio, įstatų nuostatas ar sudarytas sutartis su kita įmone kita įmonė turi galimybę daryti lemiamą poveikį;
4) įmonė, kurioje kita įmonė, remdamasi sudarytomis su akcininkais (dalyviais) sutartimis, kontroliuoja daugumą pirmosios įmonės akcininkų (dalyvių) balsų;
5) įmonė, kuriai, kompetentingos institucijos nuomone, kita įmonė daro lemiamą poveikį;
6) įmonė, kuri pagal šios dalies 1–5 punktų kriterijus yra dukterinės įmonės dukterinė įmonė. Tokiu atveju ji laikoma patronuojančios įmonės, kurios dukterinė įmonė turi  […]
29. Europos Sąjungos valstybė narė – Lietuvos Respublika arba bet kuri kita valstybė Europos Sąjungos narė, taip pat Europos ekonominės erdvės valstybė.
30. Europos Sąjungos valstybė narė, kurioje yra draudimo rizika, – Europos Sąjungos valstybė narė, kurioje:
1) yra turtas, kai draudimo sutartis susijusi su pastatais ar su pastatais ir juose esančiu turtu, jei šis turtas draudžiamas ta pačia draudimo sutartimi;
2) yra registruota bet kurios rūšies transporto priemonė, su kuria susijusi draudimo sutartis. Transporto priemonių valdytojų civilinės atsakomybės privalomojo draudimo a […]
3) draudėjas ne ilgesniam kaip 4 mėnesių terminui sudarė draudimo nuo kelionės ar atostogų draudimo rizikų sutartį, nesvarbu, kuriai draudimo grupei priklausytų šios drau […]
4) yra draudėjo nuolatinė gyvenamoji vieta arba draudėjo buveinė, filialas ar atstovybė, su kuriais draudimo sutartis yra susijusi, tačiau tik visais kitais atvejais, nea […]
31. Europos Sąjungos valstybė narė, kurioje teikiamos draudimo paslaugos, – Europos Sąjungos valstybė narė, kurioje yra draudimo rizika, ar įsipareigojimo pagal gyvybės d […]
32. Finansinis perdraudimas – perdraudimo veikla, kai tiesioginiai didžiausi tikėtini nuostoliai (suprantami kaip didžiausia perduota ekonominė rizika, kurią lemia tiek a […]
33. Garantinis iždas – draudikų, Lietuvos Respublikoje vykdančių šio įstatymo 7 straipsnio 3 dalies 10 punkte nustatytos draudimo grupės veiklą (išskyrus vežėjų civilinės […]
34. Gyvybės draudimas – turtinių interesų, susijusių su fizinio asmens gyvybe ir (ar) kapitalo kaupimu, draudimas, kai dėl draudžiamųjų įvykių – apdraustojo mirties, drau […]
35. Glaudus ryšys – ryšys tarp asmenų, pasireiškiantis kontrole arba dalyvavimu. Jei asmuo kontroliuoja du ar daugiau asmenų, laikoma, kad pastarieji taip pat yra susiję  […]
36. Įmonių grupė – įmonių grupė, į kurią įeina patronuojanti įmonė, jos dukterinės įmonės ir įmonės, kuriose patronuojanti įmonė ar jos dukterinės įmonės dalyvauja šio st […]
37. Intervencinės priemonės – teismo ar Lietuvos banko taikomos priemonės, kurių paskirtis – išsaugoti ar atkurti draudimo įmonės ar užsienio valstybės draudimo įmonės fi […]
38. Įsipareigojimo pagal gyvybės draudimo sutartį Europos Sąjungos valstybė narė – Europos Sąjungos valstybė narė, kurioje yra nuolatinė draudėjo gyvenamoji vieta, arba,  […]
39. Išperkamoji suma – suma, kuri apskaičiuojama aktuariniais metodais, atsižvelgiant į sumokėtų draudimo įmokų dalį, skirtą kapitalui kaupti, sutarties galiojimo metu su […]
40. Kartu veikiantys asmenys – du ar daugiau asmenų, kurie, remdamiesi aiškiai sudarytu ar numanomu žodiniu ar rašytiniu susitarimu, įgyvendina ar siekia įgyvendinti savo […]
41. Kita Europos Sąjungos valstybė narė – Europos Sąjungos valstybė narė, išskyrus Lietuvos Respubliką.
42. Kitos Europos Sąjungos valstybės narės draudimo įmonė – įmonė, pagal kitos Europos Sąjungos valstybės narės teisės aktus turinti teisę vykdyti draudimo veiklą.
43. Kitos Europos Sąjungos valstybės narės perdraudimo įmonė – įmonė, pagal kitos Europos Sąjungos valstybės narės teisės aktus turinti teisę vykdyti perdraudimo veiklą.
44. Kompetentinga institucija – institucija, prižiūrinti draudimo, perdraudimo, draudimo ar perdraudimo tarpininkavimo veiklą. Lietuvos Respublikos kompetentinga instituc […]
45. Kontrolė – santykiai tarp patronuojančios įmonės ir dukterinės įmonės, atitinkantys šio straipsnio 28 ir 53 dalyse numatytus kriterijus, arba analogiški santykiai tar […]
46. Mišrios veiklos draudimo kontroliuojančioji įmonė – patronuojanti įmonė, kurios bent viena iš dukterinių įmonių yra draudimo ar perdraudimo įmonė, kitos Europos Sąjun […]
47. Mišrios veiklos finansų kontroliuojančioji įmonė – kaip ši sąvoka apibrėžta Lietuvos Respublikos įmonių, priklausančių finansų konglomeratui, papildomos priežiūros įs […]
48. Mokumo atsarga – draudiko turtas, viršijantis įsipareigojimus, atsirandančius iš draudimo ir (ar) perdraudimo sutarčių.
49. Nacionalinis draudikų biuras – pagal Jungtinių Tautų Europos ekonomikos reikalų komisijos Vidaus transporto komiteto Kelių transporto pakomitečio 1949 m. sausio 25 d. […]
50. Naudos gavėjas – draudimo sutartyje nurodytas asmuo arba draudėjo, o draudimo sutartyje nustatytais atvejais ir apdraustojo paskirtas asmuo, turintis teisę gauti drau […]
51. Neatšaukiamas naudos gavėjas – naudos gavėjas, kuris negali būti vienašališkai, be paties naudos gavėjo sutikimo, draudėjo (ar draudimo sutartyje nustatytais atvejais […]
52. Nukentėjęs trečiasis asmuo – civilinės atsakomybės draudimo atveju asmuo, kuriam draudėjas ar apdraustasis padarė žalos.
53. Pakankamas akcijų paketas – tiesiogiai ar netiesiogiai valdoma draudimo ar perdraudimo įmonės įstatinio kapitalo ar balsavimo teisių visuotiniame akcininkų susirinkim […]
54. Pakartotinis perdraudimas (retrocesija) – prisiimto ar perduoto perdraudimo perdraudimas.
55. Patronuojanti įmonė – įmonė, kuri atitinka bent vieną iš šių kriterijų:
1) įmonė turi daugumą akcininkų ar kitų dalyvių balsų kitoje įmonėje;
2) įmonė, būdama kitos įmonės akcininkė (dalyvė), turi teisę skirti ir atšaukti daugumą šios įmonės administravimo, valdymo ar priežiūros organo narių;
3) įmonė turi galimybę daryti lemiamą poveikį kitai įmonei dėl sudarytų su šia įmone sutarčių arba dėl šios įmonės steigimo sandorio ar įstatų nuostatų;
4) įmonė, kuri dėl sutarčių, sudarytų su kitos įmonės akcininkais (dalyviais), kontroliuoja daugumą šios kitos įmonės akcininkų (dalyvių) balsų;
5) įmonė, kuri, kompetentingos institucijos nuomone, daro lemiamą poveikį kitai įmonei.
56. Perdraudėjas – draudimo ar perdraudimo įmonė, perduodanti savo prisiimtos rizikos dalį kitai draudimo ar perdraudimo įmonei.
57. Perdraudikas – draudimo ar perdraudimo įmonė, perimanti tam tikrą rizikos dalį iš kitos draudimo ar perdraudimo įmonės.
58. Perdraudimo įmonė – įmonė, šio įstatymo nustatyta tvarka gavusi perdraudimo veiklos licenciją.
59. Perdraudimo tarpininkas – asmuo, už atlygį vykdantis perdraudimo tarpininkavimo veiklą.
60. Perdraudimo tarpininkavimas – ūkinė komercinė veikla, kai siekiama supažindinti su galimybe sudaryti perdraudimo sutartį, siūloma sudaryti perdraudimo sutartį ar atli […]
61. Perdraudimo veikla – ūkinė komercinė veikla, kuria prisiimama draudimo ar perdraudimo įmonės perduodama rizika. Perdraudimo veikla taip pat yra veikla, kai draudimo a […]
62. Priklausomas draudimo tarpininkas – asmuo, vykdantis draudimo tarpininkavimo veiklą vieno ar keleto draudikų vardu ir dėl jų interesų. Priklausomas draudimo tarpinink […]
63. Steigimosi teisė – teisė kitoje Europos Sąjungos valstybėje narėje steigti draudimo ar perdraudimo įmonės dukterinę draudimo ar perdraudimo įmonę ar filialą, draudimo […]
64. Suderintieji kolektyvinio investavimo subjektai – kaip tai apibrėžta Kolektyvinio investavimo subjektų įstatyme.
65. Susijusi įmonė – dukterinė įmonė arba įmonė, kurioje šio straipsnio 5 dalyje nurodytais būdais dalyvauja kita įmonė.
66. Sveikatos draudimas – turtinių interesų, susijusių su fizinio asmens sveikata, draudimas, apimantis draudimą nuo nelaimingų atsitikimų ir draudimą ligos atveju.
67. Teisė teikti draudimo ar perdraudimo, draudimo tarpininkavimo paslaugas – draudimo ar perdraudimo įmonės teisė kitoje Europos Sąjungos valstybėje narėje vykdyti draud […]
68. Turima mokumo atsarga – draudiko turimo turto, viršijančio įsipareigojimus, atsirandančius iš draudimo ir (ar) perdraudimo sutarčių, dydis, apskaičiuojamas teisės akt […]
69. Turto draudimas – asmens turtinių interesų draudimas, kai draudimo išmokos dydis priklauso nuo tam asmeniui padarytų ar jo patirtų nuostolių, asmens turėtų kitų išlai […]
70. Užsienio valstybė – valstybė ne Europos Sąjungos narė ar ne Europos ekonominės erdvės valstybė.
71. Užsienio valstybės draudimo įmonė – užsienio valstybėje registruota įmonė, kuri vykdo draudimo veiklą ir kuri pagal vykdomos veiklos pobūdį privalėtų, jeigu ji būtų r […]
72. Užsienio valstybės perdraudimo įmonė – užsienio valstybėje registruota įmonė, kuri vykdo perdraudimo veiklą ir kuri pagal vykdomos veiklos pobūdį privalėtų, jeigu ji  […]
73. Valdymo įmonė – kaip tai apibrėžta Kolektyvinio investavimo subjektų įstatyme.

### 332b4257d0e4
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „5 dalyje“ veda į  draudimo įstatymas 2 str. 5 d., bet tekstas, kuris ten buvo 2015-01-01 redakcijoje, dabar yra 2 str. 4 d.
Reference: „5 dalyje“ at 2 str. 4 d. 2 p.

---

## Lietuvos Respublikos alkoholio kontrolės įstatymas
Citing article, long: the part in question whole, the rest shortened:
34 straipsnis. Ekonominių sankcijų už šio Įstatymo pažeidimus taikymas
1. Ekonominės sankcijos yra ekonominė piniginė sankcija (toliau – bauda) ir ekonominė nepiniginė sankcija (licencijos ar leidimo sustabdymas arba panaikinimas). Už šio Įs […]
>>> 2. Už alkoholio produktų, neatitinkančių Lietuvos Respublikoje galiojančių saugos ar kokybės reikalavimų, gaminimą ir pardavimą, žemės ūkio kilmės etilo alkoholio importą, alkoholio produktų gaminimą, laikymą, gabenimą ir pardavimą neturint šiai veiklai atitinkamos licencijos, šio Įstatymo 17 straipsnio 1 dalies 2, 3, 7, 10 punktuose (jeigu tai neužtraukia baudžiamosios atsakomybės), šios dalies [[4, 5, 6, 8, 9, 11 punktuose]], 2 dalies 2, 3, 6, 8 punktuose (jeigu tai neužtraukia baudžiamosios atsakomybės), šios dalies [[4, 5, 7, 9 punktuose]], 5–11, 13 ir 15 dalyse nustatytų reikalavimų nesilaikymą, taip pat už savivaldybių tarybų nustatytų prekybos alkoholiniais gėrimais švenčių ir masinių renginių dienomis ribojimų ar draudimų pažeidimą įmonės, Europos juridiniai asmenys ir jų filialai, užsienio juridinių asmenų atstovybės Lietuvos Respublikoje baudžiami nuo dviejų šimtų aštuoniasdešimt devynių eurų iki keturiolikos tūkstančių keturių šimtų aštuoniasdešimt vieno euro bauda.
3. Už šio Įstatymo 17 straipsnio 1 dalies 1 ir 12 punktuose, 2 dalies 1, 10 ir 11 punktuose, 18 straipsnio 1, 3 dalyse, 4 dalies 1, 2 punktuose, 9 dalyje, 18^6 straipsnio […]
4. Už šio Įstatymo 18 straipsnio 4 dalies 2, 3, 4, 5 punktuose nustatytų reikalavimų nesilaikymą įmonės, Europos juridiniai asmenys ir jų filialai baudžiami nuo dviejų ši […]
TAR pastaba. 4 dalis taikoma Lietuvos Respublikos alkoholio kontrolės įstatymo 18 straipsnio 4 dalies 2, 3, 4, 5 punktų pažeidimams, padarytiems įsigaliojus įstatymui Nr. […]
5. Už šio Įstatymo 28 straipsnio reikalavimų nesilaikymą įmonės, Europos juridiniai asmenys ir jų filialai baudžiami nuo dviejų šimtų aštuoniasdešimt devynių eurų iki dvi […]
6. Už šio Įstatymo 29 straipsnio reikalavimų nesilaikymą įmonės, Europos juridiniai asmenys ir jų filialai, užsienio juridinių asmenų atstovybės Lietuvos Respublikoje bau […]
7. Konkretus skiriamos baudos dydis nustatomas atsižvelgiant į Lietuvos Respublikos viešojo administravimo įstatymo 37 straipsnio 1 dalyje nurodytas aplinkybes ir šio str […]
8. Atsakomybę lengvinančiomis aplinkybėmis laikoma tai, kad įmonės, Europos juridiniai asmenys ir jų filialai, užsienio juridinių asmenų atstovybės, padarę pažeidimą, Lie […]
9. Atsakomybę sunkinančiomis aplinkybėmis laikoma tai, kad padarę pažeidimą įmonės, Europos juridiniai asmenys ir jų filialai, užsienio juridinių asmenų atstovybės Lietuv […]
9^1. Laikoma, kad pažeidimas padarytas pakartotinai, jeigu asmuo, kuriam buvo paskirta ekonominė sankcija, per dvejus metus nuo nutarimo byloje dėl ekonominės sankcijos s […]
9^2. Kai vienas juridinis asmuo padaro du arba daugiau pažeidimų, ekonominė sankcija skiriama už kiekvieną teisės pažeidimą atskirai. Jeigu asmens vienu metu padaryta vei […]
10. Baudas už alkoholio produktų, neatitinkančių saugos ir kokybės reikalavimų, gamybą ir realizavimą, šio Įstatymo 17 straipsnio 1 dalies 1–6, 9, 11, 12 punktuose, 2 dal […]
11. Baudas už šio Įstatymo 17 straipsnio 1 dalies 2, 3, 7–12 punktuose, 2 dalies 2, 3, 6–11 punktuose, 5–11, 13 ir 15 dalyse, 18 straipsnio 1, 3, 4 ir 9 dalyse, 18^6 stra […]
12. Baudas už šio Įstatymo 17 straipsnio 1 dalies 2, 3, 7, 9–12 punktuose, 2 dalies 2, 3, 6, 8, 9, 10 punktuose, 5–11 ir 13 dalyse, 18 straipsnio 1 dalyje, 3 dalies 6, 7, […]
13. Baudas už alkoholio produktų gamybą neturint šiai veiklai reikalingos licencijos, už šio Įstatymo 17 straipsnio 1 dalies 6 punkte, 2 dalies 5 punkte ir 28 straipsnyje […]
14. Baudas už šio Įstatymo 29 straipsnyje nustatytų reikalavimų pažeidimus skiria Narkotikų, tabako ir alkoholio kontrolės departamentas ir savivaldybių administracijos ( […]
15. Baudas už žemės ūkio kilmės etilo alkoholio importą neturint šiai veiklai reikalingos licencijos skiria Lietuvos Respublikos Vyriausybės įgaliota institucija.
16. Įmonėms, turinčioms licencijas verstis alkoholio produktų gamyba ar licencijas verstis didmenine prekyba alkoholio produktais ir pažeidusioms šio Įstatymo 17 straipsn […]
17. Įmonėms, Europos juridiniams asmenims ir jų filialams licencijų galiojimas panaikinamas, jeigu nustatoma, kad:
1) įmonei, Europos juridiniam asmeniui ar jo filialui per pastaruosius vienus metus pagal šį Įstatymą buvo paskirta ekonominė sankcija už alkoholio produktų kontrabandą,  […]
2) įmonei, Europos juridiniam asmeniui ar jo filialui per pastaruosius trejus metus yra priimtas ir įsiteisėjęs apkaltinamasis teismo nuosprendis pagal Baudžiamajame kode […]
3) įmonės, Europos juridinio asmens ar jo filialo vadovui ar šio Įstatymo 34 straipsnio 17 dalyje nurodytiems darbuotojams per pastaruosius vienus metus buvo paskirta adm […]
4) įmonės, Europos juridinio asmens ar jo filialo vadovui ar šio Įstatymo 34 straipsnio 17 dalyje nurodytiems darbuotojams yra priimtas ir įsiteisėjęs apkaltinamasis teis […]
18. Licencijas verstis mažmenine prekyba alkoholiniais gėrimais turinčioms įmonėms, Europos juridiniams asmenims ir jų filialams (išskyrus turinčius vienkartines licencij […]
19. Licencijos gaminti alkoholio produktus, verstis didmenine prekyba jais ar verstis mažmenine prekyba alkoholiniais gėrimais galiojimas panaikinamas ir šiais atvejais:
1) paaiškėja, kad licencijai gauti įmonė, Europos juridinis asmuo ar jo filialas pateikė neteisingus duomenis;
2) įmonė, Europos juridinis asmuo ar jo filialas, kuriems buvo sustabdytas licencijos verstis didmenine prekyba alkoholio produktais ar mažmenine prekyba alkoholiniais gė […]
3) įmonė, Europos juridinis asmuo ar jo filialas nesilaiko šio Įstatymo 17 straipsnio 5–11 ir 15 dalyse nustatytų reikalavimų;
4) pasikeitus įmonės, Europos juridinio asmens ar jo filialo vadovui paaiškėja, kad naujam vadovui yra nustatytos šio straipsnio 17 dalies 3 ir (ar) 4 punktuose nurodytos […]
5) įmonė, Europos juridinis asmuo ar jo filialas verčiasi licencijoje nurodyta veikla arba laiko licencijoje nurodytus alkoholio produktus ne toje vietoje, kuri nurodyta  […]
6) yra gautas Valstybinės maisto ir veterinarijos tarnybos departamento pranešimas apie įmonės, Europos juridinio asmens ar jo filialo kaip maisto tvarkymo subjekto regis […]
7) įmonė, Europos juridinis asmuo ar jo filialas pateikia paraišką panaikinti licencijos galiojimą;
8) įmonė, Europos juridinis asmuo yra likviduojami ar išregistruoti iš Juridinių asmenų registro arba Europos juridinio asmens filialas baigia veiklą;
9) įmonė, Europos juridinis asmuo ar jo filialas, kurie buvo įspėti apie galimą licencijos galiojimo panaikinimą, per nustatytą terminą nepašalina nurodytų pažeidimų.
20. Leidimai pirkti ir naudoti nedenatūruotą etilo alkoholį, leidimai pirkti ir naudoti denatūruotą etilo alkoholį ir leidimai naudoti denatūruotą etilo alkoholį panaikin […]
1) nesilaiko šio Įstatymo 17 straipsnio 13 dalyje nustatyto reikalavimo;
2) neturi juridinę galią turinčių privalomų nedenatūruoto etilo alkoholio ir (ar) denatūruoto etilo alkoholio įsigijimo arba gabenimo dokumentų egzemplioriaus.
21. Licencijų ir leidimų panaikinimas neatleidžia įmonių, Europos juridinių asmenų ir jų filialų nuo šio straipsnio 2, 3, 4, 5 ir 6 dalyse nustatytų ir jiems skirtų pinig […]
22. Licencijos ir leidimo galiojimą panaikina juos išdavusi institucija.

Cited place: in the same article, shown above.

### 75be07b0ed38
Tool says: the cited place does not exist in the same law.
Details: „4, 5, 7, 9 punktuose“ → Lietuvos Respublikos alkoholio kontrolės įstatymas 34 str. 2 d. 4 p.
Reference: „4, 5, 7, 9 punktuose“ at 34 str. 2 d.

### 9432551caf7b
Tool says: the cited place does not exist in the same law.
Details: „4, 5, 7, 9 punktuose“ → Lietuvos Respublikos alkoholio kontrolės įstatymas 34 str. 2 d. 5 p.
Reference: „4, 5, 7, 9 punktuose“ at 34 str. 2 d.

### ad0a454f407a
Tool says: the cited place does not exist in the same law.
Details: „4, 5, 7, 9 punktuose“ → Lietuvos Respublikos alkoholio kontrolės įstatymas 34 str. 2 d. 7 p.
Reference: „4, 5, 7, 9 punktuose“ at 34 str. 2 d.

### 1a3ae0f82c57
Tool says: the cited place does not exist in the same law.
Details: „4, 5, 7, 9 punktuose“ → Lietuvos Respublikos alkoholio kontrolės įstatymas 34 str. 2 d. 9 p.
Reference: „4, 5, 7, 9 punktuose“ at 34 str. 2 d.

### c0f89ae9f682
Tool says: the cited place does not exist in the same law.
Details: „4, 5, 6, 8, 9, 11 punktuose“ → Lietuvos Respublikos alkoholio kontrolės įstatymas 34 str. 2 d. 4 p.
Reference: „4, 5, 6, 8, 9, 11 punktuose“ at 34 str. 2 d.

### 3c05d9b2aa2c
Tool says: the cited place does not exist in the same law.
Details: „4, 5, 6, 8, 9, 11 punktuose“ → Lietuvos Respublikos alkoholio kontrolės įstatymas 34 str. 2 d. 5 p.
Reference: „4, 5, 6, 8, 9, 11 punktuose“ at 34 str. 2 d.

### 9a342dfbca7a
Tool says: the cited place does not exist in the same law.
Details: „4, 5, 6, 8, 9, 11 punktuose“ → Lietuvos Respublikos alkoholio kontrolės įstatymas 34 str. 2 d. 6 p.
Reference: „4, 5, 6, 8, 9, 11 punktuose“ at 34 str. 2 d.

### e6ab4907e8e6
Tool says: the cited place does not exist in the same law.
Details: „4, 5, 6, 8, 9, 11 punktuose“ → Lietuvos Respublikos alkoholio kontrolės įstatymas 34 str. 2 d. 8 p.
Reference: „4, 5, 6, 8, 9, 11 punktuose“ at 34 str. 2 d.

---

## Lietuvos Respublikos viešųjų ir privačių interesų derinimo įstatymas
Citing article, whole:
5 straipsnis. Deklaracijos pateikimas
1. Deklaruojantys asmenys privalo pateikti deklaraciją VTEK nustatyta tvarka elektroninėmis priemonėmis, išskyrus šiame straipsnyje numatytas išimtis.
2. Deklaracijos pateikiamos nedelsiant, bet ne vėliau kaip per 30 kalendorinių dienų, po deklaruojančio asmens išrinkimo, priėmimo ar paskyrimo į pareigas dienos arba po deklaruojančio asmens statuso įgijimo dienos.
3. Asmenys, pretenduojantys dirbti valstybinėje tarnyboje (išskyrus šio straipsnio 4 ir 5 dalyse nurodytus asmenis), kartu su pretendento dokumentais pateikia deklaraciją institucijos ar įstaigos, kurioje pretenduoja dirbti, reikalavimu. Pateikti deklaraciją gali būti reikalaujama, jei pareigoms, į kurias asmuo pretenduoja, priskirtos funkcijos yra susijusios su valstybės ar savivaldybių biudžetų ir valstybės pinigų fondų lėšų valdymu, valstybės ir savivaldybių turto valdymu, naudojimu ir disponavimu juo, administracinių sprendimų rengimu bei priėmimu ar viešųjų paslaugų teikimu.
>>> 4. Kandidatai į Seimo narius, Respublikos Prezidentus, Europos Parlamento narius, savivaldybių tarybų narius deklaraciją pateikia atitinkamai Lietuvos Respublikos Seimo rinkimų įstatymo, Lietuvos Respublikos Prezidento rinkimų įstatymo, Lietuvos Respublikos rinkimų į Europos Parlamentą įstatymo, Lietuvos Respublikos savivaldybių tarybų rinkimų įstatymo nustatytais atvejais per Privačių interesų registrą.
5. Asmenys, kurių duomenys įstatymų nustatyta tvarka yra įslaptinti ir (arba) kurie vykdo žvalgybą, kontržvalgybą arba kriminalinę žvalgybą, arba asmenys, pretenduojantys į šias pareigas, deklaraciją pateikia institucijos ar įstaigos, kurioje eina pareigas ar į kurią pretenduoja, vadovui ar jo įgaliotam asmeniui šios institucijos ar įstaigos nustatyta tvarka ir terminais.
6. Perkančiųjų subjektų pirkimų komisijų nariai, asmenys, perkančiųjų subjektų vadovų paskirti atlikti supaprastintus pirkimus, ir perkančiųjų subjektų atliekamų pirkimų procedūrose dalyvaujantys ekspertai, pirkimo iniciatoriai deklaraciją pateikia arba patikslina iki dalyvavimo pirkimų procedūrose pradžios, joje nurodydami savo pareigas, atliekamas pirkimų procedūrose, ir pagal šio įstatymo 6 straipsnio 1 ir 2 dalis deklaruotinus duomenis. Perkančiųjų subjektų pirkimų komisijų nariai, asmenys, perkančiųjų subjektų vadovų paskirti atlikti supaprastintus pirkimus, perkančiųjų subjektų atliekamų pirkimų procedūrose dalyvaujantys ekspertai, pirkimo iniciatoriai, nepateikę deklaracijos, neturi teisės dalyvauti pirkimų procedūrose ir turi būti atšaukti iš atitinkamų pareigų.
7. Su deklaruojančio asmens pateiktomis VTEK saugomomis deklaracijomis ir Privačių interesų registre tvarkomais duomenimis turi teisę susipažinti Valstybinė mokesčių inspekcija prie Lietuvos Respublikos finansų ministerijos, teisėsaugos, audito, kontrolės institucijos ir kiti asmenys, kurie pagal įstatymus turi teisę susipažinti su tokia informacija.

### 0cc5d0860794
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2022-09-01: Lietuvos Respublikos rinkimų į Europos Parlamentą įstatymas
Register: the cited law is not in force since 2022-09-01.

---

## Lietuvos Respublikos karo padėties įstatymas
Citing article, whole:
18 straipsnis. Bendrieji laikinojo turto paėmimo ir turto rekvizicijos reikalavimai
1. Negali būti laikinai paimamas ar rekvizuojamas šis turtas:
1) turtas, turintis imunitetą pagal Lietuvos Respublikos jurisdikciją pagal tarptautinę teisę;
2) Lietuvos banko užsienio atsargos, kitas Lietuvos banko ar jam įkeistas turtas, taip pat Lietuvos banke saugomas Europos Centriniam Bankui ir Europos centrinių bankų sistemos nacionaliniams centriniams bankams priklausantis ar jiems įkeistas turtas;
3) muziejų eksponatai, archyvai, bažnyčių ir religinių bendruomenių ir bendrijų apeigoms naudojamas turtas, kultūros vertybės;
4) ginklai, ginklų priedėliai, šaudmenys ir jų dalys, kurie priklauso teisę juos laikyti turintiems asmenims, išskyrus atvejus, kai šie ginklai, ginklų priedėliai, šaudmenys ir jų dalys reikalingi ginkluotosioms pajėgoms ar yra informacijos, kad jie gali būti panaudoti nusikalstamoms veikoms daryti.
2. Asmens gyvenamasis būstas gali būti laikinai paimtas ar rekvizuotas tik užtikrinus asmens apgyvendinimą kitose patalpose. Asmens, iš kurio laikinai paimtas ar rekvizuotas gyvenamasis būstas, apgyvendinimas kitose patalpose užtikrinamas, iki laikinai paimtas asmens gyvenamasis būstas bus grąžintas tinkamos gyventi būklės arba šio straipsnio nustatyta tvarka bus atlyginta už rekvizuotą ar laikinai paimtą, tačiau neišlikusį ar tapusį netinkamos gyventi būklės, asmens gyvenamąjį būstą.
3. Turto rekvizicija taikoma tik tokiam turtui, kuris jį panaudojus neišliks (bus sunaudotas), neteks savo vertės arba kurio paskirtis bus pakeista.
4. Valstybės ar savivaldybės institucija ar įstaiga laikinai paimtu ar rekvizuotu turtu gali pradėti naudotis, o turto rekvizicijos atveju – ir nuosavybės teisė į turtą institucijai ar įstaigai pereina iš karto po to, kai surašomas turto paėmimo–perdavimo aktas.
5. Išlikęs turtas grąžinamas nedelsiant, ne vėliau kaip per 3 mėnesius nuo to laiko, kai išnyksta priežastys, dėl kurių jis buvo laikinai paimtas.
>>> 6. Už laikinai paimtą ar rekvizuotą turtą, atsižvelgiant į valstybės finansines galimybes, atlyginama Vyriausybės sprendimu iš valstybės biudžeto lėšų per kuo trumpesnį laiką nuo karo padėties atšaukimo. Atlyginama rekvizuoto, laikinai paimto, tačiau neišlikusio turto vertė, nuostoliai dėl laikinai paimto išlikusio turto sužalojimo, taip pat dėl laikinai paimto turto paruošimo, pristatymo į paėmimo vietą ir atsiėmimo turėtos išlaidos. Rekvizuoto ir laikinai paimto, tačiau neišlikusio turto vertė nustatoma vadovaujantis Lietuvos Respublikos turto ir verslo vertinimo pagrindų įstatyme nustatytais vertės nustatymo principais, atsižvelgiant į esamą tos pačios rūšies turto rinkos vertę. Nuostoliai dėl laikinai paimto išlikusio turto sužalojimo nustatomi įvertinus turto paėmimo ir grąžinimo metu nustatytus turto būklės pokyčius. Išlaidos dėl turto paruošimo, pristatymo į paėmimo vietą ir atsiėmimo nustatomos pagal savininko ar turto valdytojo pateiktus išlaidas pagrindžiančius dokumentus.
7. Laikinojo turto paėmimo ir turto rekvizicijos organizavimo ir vykdymo, laikinai paimto išlikusio turto grąžinimo, atlyginimo už rekvizuotą ir laikinai paimtą turtą tvarką ir laikinai paimto ir rekvizuoto turto apskaitos dokumentų formas nustato Vyriausybė ar jos įgaliota institucija.

### ab89ebae9da8
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2026-05-01: Lietuvos Respublikos turto ir verslo vertinimo pagrindų įstatymas
Register: the cited law is not in force since 2026-05-01.

---

## Lietuvos Respublikos piliečių nuosavybės teisių į išlikusį nekilnojamąjį turtą atkūrimo įstatymas
Citing article, long: the part in question whole, the rest shortened:
4 straipsnis. Nuosavybės teisių į kaimo vietovėje esančią žemę atkūrimo sąlygos
ir tvarka
1. Nuosavybės teisės atkuriamos į savininko turėtą žemę, bet ne didesnio kaip 150 ha ploto, įskaitant miškus ir vandens telkinius. Jeigu turėtos žemės plotas, įskaitant m […]
2. Žemė grąžinama natūra turėtoje vietoje piliečiui arba piliečiams bendrosios nuosavybės teise, išskyrus žemę, pagal šio įstatymo 12 straipsnį priskirtą valstybės išperk […]
3. Už žemę, pagal šio įstatymo 12 straipsnį priskirtą valstybės išperkamai žemei, taip pat už žemę, kurios susigrąžinti turėtoje vietoje piliečiai nepageidauja, valstybė  […]
4. Žemė grąžinama natūra. Piliečiams, kuriems teismo sprendimu atnaujinti šio įstatymo 10 straipsnio 1 ir 4 dalyse nurodyti praleisti terminai, žemė grąžinama natūra tik  […]
5. Piliečiai, kuriems žemė grąžinama natūra arba perduodamas neatlygintinai nuosavybėn lygiavertis turėtajam žemės sklypas, privalo laikytis specialiųjų žemės naudojimo s […]
6. Į piliečiui grąžinamos natūra žemės, miško plotą arba perduodamą neatlygintinai nuosavybėn lygiavertį turėtajam žemės, miško sklypui plotą įskaitomas tokio pat dydžio  […]
7. Žemė, kurioje nutiestos komunikacijos, taip pat žemė, esanti išžvalgytų naudingųjų iškasenų nenaudojamų telkinių teritorijose, saugomose teritorijose, grąžinama pilieč […]
8. Prie vienkiemių ir 1940–1990 metų ginkluoto pasipriešinimo dalyvių – karių savanorių tėviškių sunaikintų sodybų, esančių gyventojų asmeniniam ūkiui, tarnybinių dalų ir […]
9. Žemė, kurioje įveisti pramoniniai sodai, uogynai bei medelynai, grąžinama natūra piliečiams. Šios žemės naudotojai, jeigu žemės savininkas pageidauja ir atsiskaito su  […]
10. Žemė, apsodinta ir apaugusi mišku, grąžinama natūra. Jeigu pilietis atsisako imti apsodintą ir apaugusį mišku žemės sklypą, valstybė jam atlygina pagal šio įstatymo 1 […]
11. Kaimo vietovėje žemė, kuri naudojama ar nuomojama fiziniams, juridiniams asmenims ir Lietuvos Respublikoje įsteigtiems Europos Sąjungos valstybėse narėse ir kitose Eu […]
12. Žemė, kurioje įrengti tvenkiniai, neprivatizuoti pagal Lietuvos Respublikos valstybinio turto pirminio privatizavimo bei Lietuvos Respublikos valstybės ir savivaldybi […]
>>> 13. Laisvos žemės fondo žemė, kurią nuo 2004 m. rugpjūčio 7 d. naudoja žemės ūkio veiklos subjektai, atitinkantys Lietuvos Respublikos žemės ūkio paskirties žemės įsigijimo įstatymo [[2 straipsnio 1 dalies 1 punkte]] nurodytas sąlygas, gali būti perduodama nuosavybėn neatlygintinai lygiaverčio ploto turėtam žemės plotui tik šiems piliečiams.

Cited law (Lietuvos Respublikos žemės ūkio paskirties žemės įsigijimo įstatymas), 2 straipsnis today:
2 straipsnis. Įpareigojimas dėl įsigytos žemės ūkio paskirties žemės
1. Asmenys, pagal šį įstatymą įsigiję žemės ūkio paskirties žemės, išskyrus šio straipsnio 2 dalyje nustatytas išimtis, privalo ne trumpiau kaip 5 metus nuo šios žemės įsigijimo užtikrinti jos naudojimą žemės ūkio veiklai, kurios minimalų metinės veiklos mastą vienam hektarui žemės nustato žemės ūkio ministras. Šis reikalavimas galioja ir tuo atveju, kai pagal šį įstatymą įsigytas žemės ūkio paskirties žemės sklypas perleidžiamas kitiems tretiesiems asmenims, nepraėjus nustatytam 5 metų laikotarpiui, skirtam žemės naudojimo žemės ūkio veiklai užtikrinti. Šioje dalyje nustatytas reikalavimas laikomas įvykdytu, jeigu per kiekvienus metus veiklos mastas yra ne mažesnis už žemės ūkio ministro patvirtintą minimalų metinės veiklos mastą vienam hektarui žemės, padaugintas iš įsigyjamo žemės ploto hektarais.
2. Šio straipsnio 1 dalyje nustatyta pareiga užtikrinti įsigytos žemės ūkio paskirties žemės naudojimą žemės ūkio veiklai neprivaloma, kai nuosavybėn įsigyjama tiek žemės, kad sudarius žemės ūkio paskirties žemės perleidimo sandorį asmeniui priklausantis žemės ūkio paskirties žemės plotas Lietuvos Respublikos teritorijoje neviršija 10 ha kartu su jau turima tos pačios paskirties žeme; kai įsigyjami žemės ūkio paskirties žemės sklypai, naudojami nuosavybės teise turimiems ar kartu su žemės sklypu įsigyjamiems statiniams ir įrenginiams eksploatuoti; kai Žemės įstatymo nustatyta tvarka pirmumo teise perkami žemės sklypai, priskirti žemės konsolidacijos projekto teritorijai; kai pagal šį įstatymą perkami tarp nuosavybės teise valdomų žemės sklypų įsiterpę valstybinės žemės ūkio paskirties žemės plotai arba kai privatizuojama naudojama asmeninio ūkio žemė Lietuvos Respublikos žemės reformos įstatymo nustatyta tvarka, arba kai žemės ūkio paskirties žemė dovanojama Lietuvos Respublikos civilinio kodekso 3.135 straipsnyje nustatytiems artimiesiems giminaičiams (tėvams ir vaikams, seneliams ir vaikaičiams, broliams ir seserims), taip pat sutuoktiniams, įtėviams, įvaikiams, arba kai įsigyjamas žemės sklypas patenka į teritoriją, kurioje pagal savivaldybės lygmens ir vietovės lygmens bendruosius planus žemę planuojama naudoti ne žemės ūkio veiklai, arba kai žemės ūkio paskirties žemės sklypas Civilinio kodekso 4.192 straipsnyje nustatyta tvarka perduodamas kredito įstaigai pagal sudarytą hipotekos sandorį. Perduotą kredito įstaigai žemės sklypą kredito įstaiga privalo realizuoti ne vėliau kaip per 3 metus nuo žemės sklypo įsigijimo.
3. Žemės pirkimo–pardavimo sandoriai turi būti vykdomi tik bankinių atsiskaitymų būdu.

### 959445663d62
Tool says: the cited place does not exist in the other law.
Details: „2 straipsnio 1 dalies 1 punkte“ → Lietuvos Respublikos žemės ūkio paskirties žemės įsigijimo įstatymas 2 str. 1 d. 1 p.
Reference: „2 straipsnio 1 dalies 1 punkte“ at 4 str. 13 d.
