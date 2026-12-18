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

## Lietuvos Respublikos saugomų teritorijų įstatymas
Citing article, whole:
10 straipsnis. Privačios saugomos vietovės ir veiklos jose reglamentavimas
1. Privačios saugomos vietovės gali būti nustatomos visoje Lietuvos Respublikos teritorijoje, išskyrus valstybės ar savivaldybės įsteigtas ar nustatytas konservacinės apsaugos, atkuriamosios apsaugos prioriteto ar kompleksines saugomas teritorijas, privačios žemės savininkui ir Valstybinei saugomų teritorijų tarnybai sudarius apsaugos sutartį dėl privačios saugomos vietovės. Privačios saugomos vietovės ribų planas, kuris nėra teritorijų planavimo dokumentas, yra neatskiriama apsaugos sutarties dalis.
2. Privačios saugomos vietovės nustatymo tikslai:
1) užtikrinti reikiamą Europos Bendrijos svarbos natūralių buveinių tipų, augalų ir gyvūnų rūšių ir jų buveinių apsaugą arba atkurti Europos Bendrijos svarbos natūralias buveines, augalų ir gyvūnų rūšių buveines Europos Bendrijos svarbos teritorijoje arba vietovėje, atitinkančioje paukščių apsaugai svarbios teritorijos atrankos kriterijus, ar jų dalyse, kurios nepatenka į valstybės ar savivaldybės įsteigtas ar nustatytas konservacinės apsaugos, atkuriamosios apsaugos prioriteto ar kompleksines saugomas teritorijas;
2) nustatyti Europos Bendrijos svarbos natūralių buveinių tipų, augalų ir gyvūnų rūšių ekologinius reikalavimus atitinkančias apsaugos priemones buveinių apsaugai svarbiose teritorijose;
3) apsaugoti ar atkurti saugomas gyvūnų, augalų ir grybų rūšis, įrašytas į Lietuvos Respublikos saugomų gyvūnų, augalų ir grybų rūšių sąrašą, tvirtinamą aplinkos ministro, ir jų buveines, atkurti pažeistas ekosistemas;
4) išsaugoti ar atkurti kitas 1–3 punktuose nenurodytas gamtos vertybes, kraštovaizdį, gamtos ir kultūros paveldo objektus, vietos bendruomenėms svarbias vietoves.
3. Apsaugos sutartis dėl privačios saugomos vietovės sudaroma ne trumpesniam kaip 30 metų laikotarpiui.
4. Privačiose saugomose vietovėse gamtotvarkos planų parengimas ir gamtotvarkos plane numatytų priemonių įgyvendinimas finansuojami valstybės lėšomis, nebent apsaugos sutartyse susitariama kitaip.
>>> 5. Siekiant paskatinti tikslingą privačių saugomų vietovių nustatymą prioritetiniuose plotuose, Valstybinės saugomų teritorijų tarnybos vadovas tvirtina prioritetinių plotų, kuriuose siūloma nustatyti privačias saugomas vietoves, sąrašą (toliau – prioritetinių plotų, kuriuose siūloma nustatyti privačias saugomas vietoves, sąrašas), į kurį įtrauktų žemės sklypų savininkams būtų siūlomos vienkartinės kompensacijos, apskaičiuojamos šio įstatymo [[34 straipsnyje]] nustatyta tvarka, sudarius apsaugos sutartį dėl privačios saugomos vietovės. Į prioritetinių plotų, kuriuose siūloma nustatyti privačias saugomas vietoves, sąrašą nepatekusiose vietovėse gali būti nustatomos privačios saugomos vietovės, bet kompensacijos iš valstybės biudžeto lėšų nemokamos.
6. Prioritetinių plotų, kuriuose siūloma nustatyti privačias saugomas vietoves, sąrašas ir jų ribų planas sudaromi, vadovaujantis šio straipsnio 2 dalies 1–3 punktuose išvardytais tikslais, aplinkos ministro nustatyta tvarka. Prioritetinių plotų, kuriuose siūloma nustatyti privačias saugomas vietoves, sąraše įvardijamos siekiamos išsaugoti vertybės ir jų apsaugos principai.
7. Privačios žemės savininkas gali pasiūlyti Valstybinei saugomų teritorijų tarnybai jo valdomoje žemėje nustatyti privačią saugomą vietovę arba Valstybinė saugomų teritorijų tarnyba pasiūlo privačios žemės savininkui jo valdomoje žemėje nustatyti privačią saugomą vietovę, jeigu ši žemė patenka į prioritetinių plotų, kuriuose siūloma nustatyti privačias saugomas vietoves, sąrašą.
8. Jeigu apsaugos sutartį dėl privačios žemės, patenkančios į prioritetinių plotų, kuriuose siūloma nustatyti privačias saugomas vietoves, sąrašą, sudaryti sutinka daugiau nei vienas privačios žemės savininkas, pirmenybė teikiama tiems privačios žemės savininkams, kurie sudaro sutartį ilgesniam laikotarpiui.
9. Juridinis faktas apie apsaugos sutartį dėl privačios saugomos vietovės registruojamas Nekilnojamojo turto registre, nustatyta privati saugoma vietovė registruojama Lietuvos Respublikos saugomų teritorijų valstybės kadastre. Jeigu nustatoma privati saugoma vietovė:
1) patenka į prioritetinių plotų, kuriuose siūloma nustatyti privačias saugomas vietoves, sąrašą, juridinį faktą apie apsaugos sutartį dėl privačios saugomos vietovės registruoti Nekilnojamojo turto registre teikia ir registravimo išlaidas apmoka Valstybinė saugomų teritorijų tarnyba;
2) nepatenka į prioritetinių plotų, kuriuose siūloma nustatyti privačias saugomas vietoves, sąrašą, juridinį faktą apie apsaugos sutartį dėl privačios saugomos vietovės registruoti Nekilnojamojo turto registre teikia ir registravimo išlaidas apmoka žemės savininkas.
>>> 10. Privačios žemės, kuri patenka į prioritetinių plotų, kuriuose siūloma nustatyti privačias saugomas vietoves, sąrašą, savininkams, su kuriais sudaryta apsaugos sutartis dėl privačios saugomos vietovės, išmokamos vienkartinės kompensacijos šio įstatymo [[34 straipsnyje]] nustatyta tvarka.
11. Veiklos reglamentavimas privačioje saugomoje vietovėje nustatomas apsaugos sutartimi dėl privačios saugomos vietovės.
>>> 12. Privati saugoma vietovė panaikinama nutraukus apsaugos sutartį dėl privačios saugomos vietovės arba pasibaigus apsaugos sutarties dėl privačios saugomos vietovės terminui, jeigu toks buvo nustatytas. Jeigu apsaugos sutartis dėl privačios saugomos vietovės nutraukiama žemės savininko iniciatyva, jis turi grąžinti išmokėtą vienkartinę kompensaciją, išskyrus šio įstatymo [[34 straipsnyje]] nustatytus atvejus.
13. Pasikeitus privačios saugomos vietovės žemės savininkui, teisės ir pareigos pagal apsaugos sutartį dėl privačios saugomos vietovės nustatymo pereina naujam žemės savininkui.

### 15e713d4ea60
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 10 str. 10 d. siunčia į 34 str., o 34 str. 9 d. ( saugomų teritorijų įstatymas) siunčia atgal į 10 str.
Reference: „34 straipsnyje“ at 10 str. 10 d.
The other provision (34 str. 9 d.): Privačios žemės savininkui sudarius terminuotą 30 metų apsaugos sutartį dėl privačios saugomos vietovės nustatymo prioritetiniuose plotuose, nustatytuose šio įstatymo 10 straipsnyje nustatyta tvarka, išmokama 50 procentų vienkartinės kompensacijos, apskaičiuotos vadovaujantis šio straipsnio 2 dalies nuostatomis.
Adopted / register number of the citing law: Lietuvos Respublikos saugomų teritorijų įstatymas

### 10e2259623fb
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 10 str. 12 d. siunčia į 34 str., o 34 str. 9 d. ( saugomų teritorijų įstatymas) siunčia atgal į 10 str.
Reference: „34 straipsnyje“ at 10 str. 12 d.
The other provision (34 str. 9 d.): Privačios žemės savininkui sudarius terminuotą 30 metų apsaugos sutartį dėl privačios saugomos vietovės nustatymo prioritetiniuose plotuose, nustatytuose šio įstatymo 10 straipsnyje nustatyta tvarka, išmokama 50 procentų vienkartinės kompensacijos, apskaičiuotos vadovaujantis šio straipsnio 2 dalies nuostatomis.
Adopted / register number of the citing law: Lietuvos Respublikos saugomų teritorijų įstatymas

### ac606e85a6fb
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 10 str. 5 d. siunčia į 34 str., o 34 str. 9 d. ( saugomų teritorijų įstatymas) siunčia atgal į 10 str.
Reference: „34 straipsnyje“ at 10 str. 5 d.
The other provision (34 str. 9 d.): Privačios žemės savininkui sudarius terminuotą 30 metų apsaugos sutartį dėl privačios saugomos vietovės nustatymo prioritetiniuose plotuose, nustatytuose šio įstatymo 10 straipsnyje nustatyta tvarka, išmokama 50 procentų vienkartinės kompensacijos, apskaičiuotos vadovaujantis šio straipsnio 2 dalies nuostatomis.
Adopted / register number of the citing law: Lietuvos Respublikos saugomų teritorijų įstatymas

---

## Lietuvos Respublikos finansinio tvarumo įstatymas
Citing article, long: the part in question whole, the rest shortened:
2 straipsnis. Pagrindinės šio įstatymo sąvokos
1. Akcininkai – akcininkai, kaip tai apibrėžta Lietuvos Respublikos vertybinių popierių įstatyme, arba kitų nuosavybės priemonių savininkai.
2. Ankstyvosios intervencijos priemonės – Lietuvos Respublikos bankų įstatymo 67 straipsnio 4 dalyje, Lietuvos Respublikos centrinių kredito unijų įstatymo 49 straipsnio  […]
3. Europos Sąjungos patronuojančioji įmonė (toliau – ES patronuojančioji įmonė) – Reglamento (ES) Nr. 575/2013 4 straipsnio 1 dalies 29, 31 arba 33 punkte nurodytas subje […]
4. Europos Sąjungos valstybės pagalbos sistema – sistema, nustatyta Sutarties dėl Europos Sąjungos veikimo 107, 108 bei 109 straipsniais ir Europos Sąjungos (toliau – ES) […]
5. Finansinės grupės pertvarkymo institucija (toliau – grupės pertvarkymo institucija) – finansų sektoriaus subjektų pertvarkymo institucija Europos ekonominės erdvės val […]
6. Finansinės sutartys – sutartys ar susitarimai dėl vertybinio popieriaus, vertybinių popierių grupės arba indekso pirkimo, pardavimo, skolinimo, pasirinkimo, atpirkimo  […]
7. Finansų įmonė – finansų įmonė, kaip tai apibrėžta Lietuvos Respublikos finansų įstaigų įstatyme, išskyrus finansų maklerio įmones.
8. Finansų sektoriaus subjekto pertvarkymas (toliau – pertvarkymas) – pertvarkymo priemonių taikymas ir kitų šiame įstatyme nustatytų finansų sektoriaus subjektų pertvark […]
9. Finansų sektoriaus subjektų pertvarkymo institucija (toliau – pertvarkymo institucija) – Lietuvos bankas arba Bendra pertvarkymo valdyba, atitinkamai pagal Reglamente  […]
9^1. Įsipareigojimai, kuriems gali būti taikoma gelbėjimo privačiomis lėšomis priemonė, – įstaigos ar šio įstatymo 1 straipsnio 2 dalies 4 ar 5 punkte nurodyto subjekto į […]
>>> 9^2. Įstaiga – bankas, centrinė kredito unija ar finansų maklerio įmonė, kuriai taikomas Finansinių priemonių rinkų įstatymo [[14 straipsnio 2 dalyje]] nurodytas pradinio kapitalo reikalavimas (toliau bet kuris iš jų atskirai ar visi kartu – įstaiga).
10. Ypač svarbios funkcijos – veikla, paslaugos ar operacijos, kurias nutraukus, tikėtina, vienoje ar daugiau valstybių narių dėl atitinkamos finansų įstaigos arba finans […]
10^1. Jungtinio rezervo reikalavimas ‒ viso bendro 1 lygio nuosavo kapitalo, kuris reikalingas kapitalo apsaugos rezervo reikalavimui patenkinti, dydis, pridėjus, kai tai […]
1) įstaigos specialųjį anticiklinį kapitalo rezervą;
2) pasaulinės sisteminės svarbos įstaigos rezervą;
3) kitos sisteminės svarbos įstaigos rezervą;
4) sisteminės rizikos rezervą.
10^2. Kredito įstaiga ‒ Reglamento (ES) Nr. 575/2013 4 straipsnio 1 dalies 1 punkte apibrėžta kredito įstaiga, išskyrus kredito unijas ir kitų valstybių narių teisės aktu […]
11. Krizių prevencijos priemonė – šio įstatymo 7 straipsnio 7 dalyje nustatyti priežiūros institucijos veiksmai, šio įstatymo 22, 23, 24 straipsniuose nustatyti finansų s […]
12. Krizių valdymo priemonė – finansų sektoriaus subjekto pertvarkymo veiksmai, specialiojo valdytojo paskyrimas ar asmens, nurodyto šio įstatymo 45 straipsnio 2 dalyje,  […]
12^1. Likviduojamas subjektas – Europos Sąjungoje įsteigtas juridinis asmuo, kuriam pagal finansinės grupės pertvarkymo planą arba pagal pertvarkymo planą, kai šis juridi […]
13. Nuosavybės priemonės – akcijos, finansinės priemonės, kuriomis suteikiama nuosavybės teisė arba kurias galima konvertuoti į akcijas ar kitas nuosavybės priemones, arb […]
13^1. Padengtoji obligacija – kaip apibrėžiama Lietuvos Respublikos pakeitimo vertybiniais popieriais ir padengtųjų obligacijų įstatyme arba iki 2022 m. liepos 7 d. išlei […]
14. Pagrindinės verslo dalys – verslo dalys, įskaitant susijusias paslaugas, kurios yra reikšmingi finansų įstaigos arba finansinės grupės, kuriai ji priklauso, pajamų, p […]
14^1. Papildomo kapitalo reikalavimas – pagal Lietuvos Respublikos bankų įstatymo 67 straipsnio 2 dalies 2 punktą arba pagal Lietuvos Respublikos centrinių kredito unijų  […]
14^2.^ Patronuojamoji įmonė – kaip ji apibrėžta Reglamento (ES) Nr. 575/2013 4 straipsnio 1 dalies 16 punkte. Kai šio įstatymo 8, 9, 16, 17, 22, 23‒26^6, 28, 58‒60 ir 110 […]
15. Patronuojamoji įstaiga Europos Sąjungoje (toliau – patronuojamoji įstaiga ES) –trečiosios valstybės patronuojančiosios įmonės valstybėje narėje įsteigta patronuojamoj […]
16. Pertvarkymo fondas – fondas, kuriame kaupiamos lėšos finansų sektoriaus subjekto pertvarkymo veiksmams finansuoti.
16^1. Pertvarkytina grupė:
1) pertvarkytinas finansų sektoriaus subjektas ir jo patronuojamosios įmonės, kurios pačios nėra pertvarkytini finansų sektoriaus subjektai ir nėra kitų pertvarkytinų fin […]
2) kredito įstaigos, kurias nuolat kontroliuoja centrinė įstaiga, ir pati centrinė įstaiga, jeigu bent viena iš tų kredito įstaigų arba centrinė įstaiga yra pertvarkytina […]
16^2. Pertvarkytinas finansų sektoriaus subjektas (toliau – pertvarkytinas subjektas):
1) ES įsteigtas juridinis asmuo, kurį pertvarkymo institucija pagal šio įstatymo 16 straipsnį nurodė kaip subjektą, kuriam pagal grupės pertvarkymo planą numatoma taikyti […]
2) finansinei grupei, kuriai taikoma jungtinė (konsoliduota) priežiūra, nepriklausanti įstaiga, kuriai pagal šio įstatymo 12 straipsnį parengtame pertvarkymo plane numato […]
17. Pertvarkomas finansų sektoriaus subjektas (toliau – pertvarkomas subjektas) – bankas, centrinė kredito unija, finansų maklerio įmonė, finansų įmonė, finansų kontroliu […]
18. Pirmenybinė kreditorių reikalavimų eilė – kreditorių reikalavimų eilė, nurodyta Bankų įstatymo 87 straipsnio 1−4 dalyse ir Centrinių kredito unijų įstatymo 70 straips […]
18^1. Subordinuotosios tinkamos priemonės – priemonės, atitinkančios visas Reglamento (ES) Nr. 575/2013 72a straipsnyje nurodytas sąlygas, išskyrus sąlygas, nurodytas šio […]
18^2. Teisė nutraukti sutartį – teisė nutraukti, paankstinti, užbaigti, įskaityti sutarties įsipareigojimus arba vykdyti užskaitos susitarimą arba visos panašios nuostato […]
18^3. Tinkami įsipareigojimai – šio įstatymo 25^1 straipsnio ar 26^2 straipsnio 5 dalies 1 punkto sąlygas atitinkantys įsipareigojimai, kuriems gali būti taikoma gelbėjim […]
19. Užskaitos susitarimas – susitarimas, pagal kurį keletas reikalavimų ar įsipareigojimų gali būti konvertuoti į vieną grynąjį reikalavimą, įskaitant baigiamosios užskai […]
20. Vyresnioji finansų įstaigos vadovybė (toliau – vyresnioji vadovybė) – fiziniai asmenys, atliekantys vykdomąsias funkcijas finansų įstaigoje ir atsakingi bei atskaitin […]
21. Kitos šiame įstatyme vartojamos sąvokos suprantamos taip, kaip apibrėžiamos Bankų įstatyme, Finansų įstaigų įstatyme, Lietuvos Respublikos įmonių, priklausančių finan […]
II SKYRIUS
PASIRENGIMAS PERTVARKYMUI IR PREVENCIJA
PIRMASIS SKIRSNIS
SUPAPRASTINTI REIKALAVIMAI

Cited law (Lietuvos Respublikos finansinių priemonių rinkų įstatymas), 14 straipsnis today:
14 straipsnis. Pradinio kapitalo reikalavimai
1. Finansų maklerio įmonės pradinis kapitalas sudaromas pagal Reglamento (ES) 2019/2033 9 straipsnio reikalavimus.
2. Finansų maklerio įmonės, kuri gali teikti vieną ar kelias šio įstatymo 3 straipsnio 26 dalies 3 ir 6 punktuose nurodytas investicines paslaugas ar vykdyti investicinę veiklą, pradinis kapitalas turi būti ne mažesnis kaip 750 tūkstančių eurų.
3. Finansų maklerio įmonės, kuri gali teikti vieną ar kelias šio įstatymo 3 straipsnio 26 dalies 1, 2, 4, 5 ir 7 punktuose nurodytas investicines paslaugas ar vykdyti investicinę veiklą, tačiau neturi teisės saugoti klientų pinigų ar jiems priklausančių finansinių priemonių, pradinis kapitalas turi būti ne mažesnis kaip 75 tūkstančiai eurų.
4. Finansų maklerio įmonės, išskyrus šio straipsnio 2, 3 ir 5 dalyse nurodytas įmones, pradinis kapitalas turi būti ne mažesnis kaip 150 tūkstančių eurų.
5. Finansų maklerio įmonės, kuri teikia investicines paslaugas ar vykdo šio įstatymo 3 straipsnio 26 dalies 9 punkte nurodytą veiklą ir turi teisę sudaryti sandorius savo sąskaita arba vykdo šią veiklą, pradinis kapitalas turi būti ne mažesnis kaip 750 tūkstančių eurų.

OLDER EDITION (2022-01-01) of the cited article:
14 straipsnis. Pradinio kapitalo reikalavimai
1. Finansų maklerio įmonės pradinį kapitalą sudaro vieno ar daugiau Reglamento (ES) Nr. 575/2013 26 straipsnio 1 dalies a–e punktuose nustatytų nuosavo kapitalo dalių suma.
2. Finansų maklerio įmonių, išskyrus nurodytas šio straipsnio 3, 4 ir 6 dalyse, pradinis kapitalas turi būti ne mažesnis kaip 730 tūkstančių eurų.
3. Finansų maklerio įmonių, kurios neturi teisės teikti šio įstatymo 3 straipsnio 26 dalies 3 arba 6 punkte nurodytų investicinių paslaugų, bet saugo klientų pinigus arba finansines priemones ir teikia vieną arba kelias šio įstatymo 3 straipsnio 26 dalies 1, 2, 4, 5 ir 7 punktuose nurodytas investicines paslaugas, pradinis kapitalas turi būti ne mažesnis kaip 125 tūkstančiai eurų.
4. Finansų maklerio įmonių, kurios gali teikti vieną ar kelias šio įstatymo 3 straipsnio 26 dalies 1, 4, 5 ir 7 punktuose nurodytas investicines paslaugas, tačiau neturi teisės teikti šio įstatymo 3 straipsnio 26 dalies 3 arba 6 punkte nurodytų investicinių paslaugų, taip pat neturi teisės saugoti klientų pinigų ar finansinių priemonių, pradinis kapitalas turi būti ne mažesnis kaip 50 tūkstančių eurų.
5. Pagal šio straipsnio 3 ir 4 dalis nustatant pradinio kapitalo dydį, finansinių priemonių pozicijų turėjimas, siekiant investuoti nuosavas lėšas, nelaikomas šio įstatymo 3 straipsnio 26 dalies 3 punkte nurodyta investicine paslauga.
6. Reglamento (ES) Nr. 575/2013 4 straipsnio 1 dalies 2 punkto c papunktyje nurodytos finansų maklerio įmonės turi tenkinti vieną iš šių reikalavimų:
1) turėti 50 tūkstančių eurų pradinį kapitalą;
2) turėti profesinės civilinės atsakomybės draudimą, galiojantį visą jų veiklos laikotarpį visoje Europos Sąjungos teritorijoje, ar kitą panašią atsakomybės už žalą apsaugą, siekiančią bent 1 milijoną eurų vienam draudžiamajam įvykiui ir 1,5 milijono eurų visiems draudžiamiesiems įvykiams per metus;
3) turėti pradinio kapitalo ir profesinės civilinės atsakomybės draudimo derinį, atitinkantį šios dalies 1 arba 2 punkte nurodytos apsaugos lygį.
7. Jeigu Reglamento (ES) Nr. 575/2013 4 straipsnio 1 dalies 2 punkto c papunktyje nurodyta įmonė taip pat vykdo draudimo ir perdraudimo tarpininkavimo veiklą Draudimo įstatymo nustatyta tvarka, ji, be šiai veiklai Draudimo įstatyme nustatytų reikalavimų, papildomai turi tenkinti vieną iš šių reikalavimų:
1) turėti 25 tūkstančių eurų pradinį kapitalą;
2) turėti profesinės civilinės atsakomybės draudimą, galiojantį visą jos veiklos laikotarpį visoje Europos Sąjungos teritorijoje, ar kitą panašią atsakomybės už žalą apsaugą, siekiančią bent 500 tūkstančių eurų vienam draudžiamajam įvykiui ir 750 tūkstančių eurų visiems draudžiamiesiems įvykiams per metus;
3) turėti pradinio kapitalo ir profesinės civilinės atsakomybės draudimo derinį, atitinkantį šios dalies 1 arba 2 punkte nurodytos apsaugos lygį.
8. Vietos įmonės turi turėti 50 tūkstančių eurų pradinį kapitalą, jeigu jos teikia investicines paslaugas kitose Europos Sąjungos valstybėse narėse per įsteigtą filialą arba jo neįsteigusios.

OLDER EDITION (2022-01-01) of the citing provision (2 str. 9^2 d.):
9^2. Įstaiga – bankas, centrinė kredito unija ar finansų maklerio įmonė, kuriai taikomas Finansinių priemonių rinkų įstatymo 14 straipsnio 2 dalyje nurodytas pradinio kapitalo reikalavimas (toliau bet kuris iš jų atskirai ar visi kartu – įstaiga).

### 43a697073dd2
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „14 straipsnio 2 dalyje“ veda į  finansinių priemonių rinkų įstatymas 14 str. 2 d., bet tekstas, kuris ten buvo 2022-01-01 redakcijoje, dabar yra 14 str. 4 d.
Reference: „14 straipsnio 2 dalyje“ at 2 str. 9^2 d.
Adopted / register number of the citing law: Lietuvos Respublikos finansinio tvarumo įstatymas

---

## Lietuvos Respublikos etninės kultūros valstybinės globos pagrindų įstatymas
Citing article, whole:
9 straipsnis. Etninės kultūros ugdymas
>>> 1. Švietimo ir mokslo ministerija bei jos valdymo sričiai priskirtos institucijos, norėdamos užtikrinti etninės kultūros perteikimą ir puoselėjimą formaliojo ir neformaliojo švietimo sistemoje:
1) integruoja etninę kultūrą į visų tipų ir pakopų švietimo įstaigų ugdymo programas;
2) sukuria sąlygas etninės kultūros kursui bendrojo lavinimo mokyklose įvesti;
3) skatina įvairiapusę etninės kultūros veiklą papildomo ugdymo srityje;
4) ugdo etninės kalbos savitumą švietimo įstaigose, užtikrina etnografinių regionų savitumo bei vietos tradicijų pažinimą;
5) įteisina jau esamas ir, jeigu reikia, steigia naujas specializuotas etninės kultūros švietimo įstaigas ar jų padalinius;
6) užtikrina etninės kultūros pedagogų, specialistų rengimą, rūpinasi jų kvalifikacijos kėlimu;
7) remia etninės kultūros mokymo priemonių leidybą;
8) integruoja etninę kultūrą į įvairių sričių specialistų, susijusių su etninės kultūros plėtra (kultūros darbuotojų, pedagogų, menininkų, architektų, modeliuotojų, tekstilininkų, amatininkų, maisto pramonės darbuotojų, žemės ūkio specialistų, gamtosaugininkų, sportininkų ir kt.), rengimo aukštosiose, aukštesniosiose ir profesinėse mokyklose programas.
>>> 2. Švietimo ir mokslo ministerija kartu su savivaldybėmis sudaro sąlygas pasitelkti etninės kultūros subjektus (liaudies meistrus, muzikantus, dainininkus ir kt.) etninės kultūros ugdymo ir studijų tikslams.
>>> 3. Krašto apsaugos ministerija drauge su Švietimo ir mokslo ministerija įtraukia etninę kultūrą į kariškių mokymo ir patriotinio ugdymo programas.
III skyrius
FINANSAVIMAS

### 7c75351e61f1
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos švietimo ir mokslo ministerija“, kuri paskutinį teisės aktą registre priėmė 2018-12-27
Register: „Lietuvos Respublikos švietimo ir mokslo ministerija“ adopted 5483 acts, the first 1994-08-26, the last 2018-12-27.
Adopted / register number of the citing law: Lietuvos Respublikos etninės kultūros valstybinės globos pagrindų įstatymas

### d11fc003e753
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos švietimo ir mokslo ministerija“, kuri paskutinį teisės aktą registre priėmė 2018-12-27
Register: „Lietuvos Respublikos švietimo ir mokslo ministerija“ adopted 5483 acts, the first 1994-08-26, the last 2018-12-27.
Adopted / register number of the citing law: Lietuvos Respublikos etninės kultūros valstybinės globos pagrindų įstatymas

### e201fd4defe6
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos švietimo ir mokslo ministerija“, kuri paskutinį teisės aktą registre priėmė 2018-12-27
Register: „Lietuvos Respublikos švietimo ir mokslo ministerija“ adopted 5483 acts, the first 1994-08-26, the last 2018-12-27.
Adopted / register number of the citing law: Lietuvos Respublikos etninės kultūros valstybinės globos pagrindų įstatymas

---

## Dėl Lietuvos Respublikos Aukščiausiosios Tarybos deputatų ir jos sudarytos Vyriausybės narių socialinių garantijų
Citing article, whole:
4 straipsnis.
>>> ¶1 1992 m. lapkričio 19 d. Lietuvos Respublikos įstatymas „Dėl Lietuvos Respublikos Aukščiausiosios Tarybos deputatų ir Vyriausybės narių socialinių garantijų“ ir Lietuvos Respublikos Aukščiausiosios Tarybos Prezidiumo 1992 m. lapkričio 24 d. nutarimo Nr. I-3075 2 punktas netenka galios nuo šio įstatymo įsigaliojimo.
¶2 LAIKINAI EINANTIS
¶3 RESPUBLIKOS PREZIDENTO PAREIGAS ALGIRDAS BRAZAUSKAS
¶4 ______________

### 6473d48f563c
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos Aukščiausiosios Tarybos Prezidiumas“, kuri paskutinį teisės aktą registre priėmė 1992-11-18
Register: „Lietuvos Respublikos Aukščiausiosios Tarybos Prezidiumas“ adopted 455 acts, the first 1980-09-24, the last 1992-11-18.
Adopted / register number of the citing law: Dėl Lietuvos Respublikos Aukščiausiosios Tarybos deputatų ir jos sudarytos Vyriausybės narių socialinių garantijų

---

## Lietuvos Respublikos saugaus eismo automobilių keliais įstatymas
Citing article, whole:
17 straipsnis. Dviračių vairuotojams taikomi reikalavimai ir draudimai
1. Važiuoti važiuojamąja kelio dalimi dviračiu leidžiama ne jaunesniems kaip 14 metų, o išklausiusiems Švietimo, mokslo ir sporto ministerijos nustatytą mokymo kursą ir turintiems mokyklos išduotą pažymėjimą, – ne jaunesniems kaip 12 metų asmenims. Prižiūrint suaugusiajam, važiuoti važiuojamąja kelio dalimi dviračiu leidžiama ne jaunesniems kaip 8 metų asmenims. Gyvenamojoje zonoje dviračių vairuotojų amžius neribojamas.
2. Dviračio vairuotojui leidžiama važiuoti keliu tik tvarkingą stabdį ir garso signalą turinčiu dviračiu. Dviračio gale turi būti raudonas šviesos atšvaitas arba raudonas šviesos žibintas, iš abiejų šonų – oranžiniai šviesos atšvaitai, pritvirtinti prie ratų stipinų. Važiuodamas važiuojamąja kelio dalimi, dviračio vairuotojas privalo dėvėti ryškiaspalvę liemenę su šviesą atspindinčiais elementais arba dviračio priekyje turi degti baltas šviesos žibintas, o gale – raudonas šviesos žibintas. Važiuojant keliu tamsiuoju paros metu arba kai blogas matomumas, dviračio priekyje turi degti baltas šviesos žibintas, o gale – raudonas šviesos žibintas, dviračio vairuotojas privalo dėvėti ryškiaspalvę liemenę su šviesą atspindinčiais elementais. Dviračio vairuotojai (keleiviai) iki 18 metų, važiuodami (vežami) keliu, privalo būti užsidėję ir užsisegę dviratininko šalmus. Vyresniems kaip 18 metų asmenims, dviračiu važiuojantiems keliu, rekomenduojama būti užsidėjus ir užsisegus dviratininko šalmą.
3. Dviračių taku dviračio vairuotojas privalo važiuoti kuo arčiau tako (jiems skirtos tako dalies) dešiniojo krašto. Jeigu pėsčiųjų ir dviračių eismui skirtame take ar šaligatvyje važiuojamosios dalies ženklinimo linijomis (baltu dviračio simboliu) yra paženklinta dviračių eismui skirta tako (šaligatvio) dalis, dviračio vairuotojas privalo važiuoti tik ja ir kuo arčiau jos dešiniojo krašto. Dviračių vairuotojai privalo nekelti pavojaus pėstiesiems.
4. Dviračių vairuotojams draudžiama:
1) važiuoti važiuojamąja kelio dalimi, išskyrus KET nustatytus atvejus;
2) važiuoti automagistralėmis ir greitkeliais;
3) važiuoti nelaikant bent viena ranka vairo;
4) vežti keleivius, jeigu nėra įrengtų specialių sėdėjimo vietų;
5) vežti, vilkti ar stumti krovinius, kurie trukdo vairuoti arba kelia pavojų kitiems eismo dalyviams;
6) būti velkamiems kitų transporto priemonių;
7 ) vilkti kitas transporto priemones, išskyrus tam skirtas priekabas;
8) važiuoti įsikibus į kitas transporto priemones.
4^1. Šiame straipsnyje nustatyti reikalavimai ir draudimai taip pat taikomi motorinių dviračių vairuotojams.
5. Kiti reikalavimai dviračių vairuotojams yra nustatyti KET.

### 9833cde8e9d5
Tool says: a number is skipped.
Details: 
Adopted / register number of the citing law: Lietuvos Respublikos saugaus eismo automobilių keliais įstatymas

---

## Lietuvos Respublikos Klaipėdos valstybinio jūrų uosto įstatymas
Citing article, long: the part in question whole, the rest shortened:
13 straipsnis. Teisės vykdyti veiklą laisvajame uoste įgijimas, jos sustabdymas, sustabdymo panaikinimas ir teisės vykdyti veiklą laisvajame uoste panaikinimas
1. Uosto žemės naudotojas kitą dieną po atitikties šio straipsnio 2 dalyje nurodytiems reikalavimams deklaravimo Susisiekimo ministerijai šio straipsnio 3 dalyje nustatyt […]
2. Uosto žemės naudotojas, pageidaujantis įgyti teisę vykdyti veiklą laisvajame uoste ar vykdantis veiklą laisvajame uoste, turi atitikti šiuos reikalavimus:
1) neturėti įsiskolinimų Lietuvos Respublikos valstybės biudžetui, Valstybinio socialinio draudimo fondo ir Privalomojo sveikatos draudimo fondo biudžetams, muitinei ir uosto valdytojui, išskyrus atvejus, kai mokesčių, įmokų, delspinigių, baudų mokėjimas atidėtas arba dėl šių mokesčių, įmokų, delspinigių, baudų vyksta mokestinis ginčas, kaip jis apibrėžiamas Lietuvos Respublikos mokesčių administravimo įstatyme;
2) turėti 2 paskutinių finansinių metų uosto žemės naudotojo finansinių ataskaitų audito auditoriaus ar audito įmonės išvadas, parengtas pagal Lietuvos Respublikos finansinių ataskaitų audito ir kitų užtikrinimo paslaugų įstatymo nuostatas, išskyrus atvejus, kai uosto žemės naudotojas veiklą uoste vykdo trumpiau kaip 2 metus arba yra fizinis asmuo;
>>> 3) turėti galiojantį priėmimo komisijos išduotą priėmimo aktą, išskyrus šio straipsnio [[11 dalyje]] nurodytą atvejį;
4) turėti galiojančią, su uosto valdytoju sudarytą uosto žemės sklypo, kuriame bus steigiamas laisvasis uostas, nuomos sutartį;
5) turėti galiojančią, su Muitinės departamentu ar Muitinės departamento generalinio direktoriaus įgaliota muitinės įstaiga sudarytą sutartį dėl prekių muitinės priežiūros laisvajame uoste. Pavyzdinę šios sutarties formą nustato Muitinės departamento generalinis direktorius.
3. Uosto žemės naudotojas, pageidaujantis įgyti teisę vykdyti veiklą laisvajame uoste, turi deklaruoti Susisiekimo ministerijai savo atitiktį šio straipsnio 2 dalyje nuro […]
4. Uosto žemės naudotojas laisvajame uoste gali verstis tik ta veikla, kurią deklaruoja šio straipsnio 3 dalyje nustatyta tvarka. Uosto žemės naudotojas gali keisti numat […]
5. Vyriausybės įgaliota institucija prižiūri, kaip laikomasi laisvojo uosto veiklos reikalavimų. Planinis uosto žemės naudotojo, vykdančio veiklą laisvajame uoste, patikr […]
6. Susisiekimo ministerija, gavusi Vyriausybės įgaliotos institucijos išvadas, kad uosto žemės naudotojas, vykdantis veiklą laisvajame uoste, pažeidžia šio straipsnio 1,  […]
7. Susisiekimo ministrui sustabdžius uosto žemės naudotojo teisę vykdyti veiklą laisvajame uoste, Susisiekimo ministerija kartu su pranešimu apie teisės vykdyti veiklą la […]
8. Susisiekimo ministras per 3 darbo dienas nuo šios dalies 1–5 punktuose nurodytų atvejų nustatymo momento panaikina uosto žemės naudotojo teisę vykdyti veiklą laisvajam […]
1) pateikė deklaraciją apie nutraukiamą veiklą laisvajame uoste;
2) per šio straipsnio 7 dalyje nustatytą terminą nepašalino pažeidimų, dėl kurių buvo sustabdyta jo teisė vykdyti veiklą laisvajame uoste, ir (ar) apie pažeidimų pašalini […]
3) yra likviduotas arba, jeigu uosto žemės naudotojas yra fizinis asmuo, miręs;
4) nevykdo veiklos laisvajame uoste ilgiau kaip 6 mėnesius;
5) vykdo veiklą laisvajame uoste, kai jo teisė vykdyti veiklą laisvajame uoste buvo sustabdyta ir uosto žemės naudotojas apie tai buvo informuotas, arba vykdo veiklą, kur […]
9. Panaikinus uosto žemės naudotojo teisę vykdyti veiklą laisvajame uoste šio straipsnio 8 dalyje nustatyta tvarka, uosto žemės naudotojas, pašalinęs aplinkybes, dėl kuri […]
10. Uosto žemės naudotojas, vykdantis veiklą laisvajame uoste:
1) neturi teisės įgalioti kitų asmenų ar teisės perduoti vykdyti veiklą kitiems asmenims;
2) privalo ne vėliau kaip per 5 darbo dienas nuo savo asmens ir (ar) kontaktinių duomenų pasikeitimo momento elektroninių ryšių priemonėmis pranešti Susisiekimo ministeri […]
11. Uosto žemės naudotojas, nuomos, panaudos ar kitais teisėtais pagrindais įgijęs teisę valdyti jo naudojamame žemės sklype esančius statinius, pastatytus kito (ankstesn […]
12. Šiame straipsnyje nurodyti susisiekimo ministro priimti sprendimai dėl teisės vykdyti veiklą laisvajame uoste sustabdymo, sustabdymo panaikinimo ir panaikinimo turi b […]

### 78dd79a87577
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 13 str. 2 d. 3 p. siunčia į 13 str. 11 d., o 13 str. 11 d. ( Klaipėdos valstybinio jūrų uosto įstatymas) siunčia atgal į 13 str. 2 d. 3 p.
Reference: „11 dalyje“ at 13 str. 2 d. 3 p.
The other provision (13 str. 11 d.): Uosto žemės naudotojas, nuomos, panaudos ar kitais teisėtais pagrindais įgijęs teisę valdyti jo naudojamame žemės sklype esančius statinius, pastatytus kito (ankstesnio) uosto žemės naudotojo ir skirtus veiklai laisvajame uoste vykdyti, gali deklaruoti Susisiekimo ministerijai atitiktį uosto žemės naudotojui keliamiems reikalavimams šio straipsnio 3 dalyje nustatyta tvarka, tačiau šiuo atveju šio straipsnio 2 dalies 3 punkte nurodyto priėmimo komisijos išduoto priėmimo akto kopija Susisiekimo mi
Adopted / register number of the citing law: Lietuvos Respublikos Klaipėdos valstybinio jūrų uosto įstatymas

---

## Lietuvos Respublikos religinių bendruomenių ir bendrijų nuosavybės teisės į religinės paskirties nekilnojamąjį turtą registravimo tvarkos įstatymas
Citing article, whole:
2 straipsnis. Nuosavybės teisės į Lietuvos Respublikos nekilnojamojo turto registre neįregistruotą nekilnojamąjį turtą įregistravimo religinės bendruomenės ar bendrijos vardu tvarka
1. Šio įstatymo 1 straipsnio 1 dalyje nurodyto nekilnojamojo turto, į kurį daiktinės teisės Lietuvos Respublikos nekilnojamojo turto registre neįregistruotos, nuosavybės teisės įregistravimo religinės bendruomenės ar bendrijos vardu klausimą sprendžia Lietuvos Respublikos Vyriausybė.
2. Religinės bendruomenės ir bendrijos, norėdamos įregistruoti nuosavybės teisę į šio straipsnio 1 dalyje nurodytą nekilnojamąjį turtą, Lietuvos Respublikos Vyriausybei pateikia atitinkamą prašymą ir šiuos dokumentus:
1) nekilnojamojo daikto kadastro duomenų bylą;
>>> 2) religinės bendrijos vyriausiosios vadovybės Lietuvoje išduotą pažymą, kuria patvirtinama, kad religinė bendruomenė ar bendrija nuosavybės teise valdė nekilnojamąjį daiktą iki 1948 m. birželio 19 d. ir nepertraukiamai naudojosi juo nuo 1948 m. birželio 19 d. iki pažymos surašymo dienos.
3. Teisės aktų nustatyta tvarka nustačiusi, kad nekilnojamasis daiktas yra maldos namai ar varpinės ir kad religinė bendruomenė ar bendrija juo šiuo metu naudojasi pamaldoms ar religinėms apeigoms atlikti, Lietuvos Respublikos Vyriausybė priima nutarimą dėl šio nekilnojamojo turto nuosavybės teisės.
4. Lietuvos Respublikos Vyriausybei priėmus šio straipsnio 3 dalyje nurodytą nutarimą, nuosavybės teisė į šio straipsnio 1 dalyje nurodytą nekilnojamąjį turtą įregistruojama religinės bendruomenės ar bendrijos vardu Lietuvos Respublikos nekilnojamojo turto registro nuostatuose nustatyta tvarka.

### x9e3de32f893
Tool says: a time limit has passed.
Details: terminas 1948-06-19 ankstesnis už priėmimo datą 2011-12-21 | limit: 1948-06-19, adopted: 2011-12-21
Adopted / register number of the citing law: Lietuvos Respublikos religinių bendruomenių ir bendrijų nuosavybės teisės į religinės paskirties nekilnojamąjį turtą registravimo tvarkos įstatymas

---

## LIETUVOS RESPUBLIKOS ŠALPOS PENSIJŲ ĮSTATYMO NR. I-675 7, 10, 15, 16, 17, 18 IR 20 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Citing article, whole:
3 straipsnis. 15 straipsnio pakeitimas
1. Pakeisti 15 straipsnio 20 dalį ir ją išdėstyti taip:
>>> „20. Pasibaigus šalpos išmokos skyrimo laikotarpiui, šalpos išmokos mokėjimas nutraukiamas nuo kito mėnesio pirmos dienos, išskyrus šalpos išmoką, mokamą pagal asmeniui nustatytą neįgalumo ar dalyvumo (iki 2023 m. gruodžio 31 d. – darbingumo) lygį, kurios mokėjimas nutraukiamas nuo kitos dienos, pasibaigus jos skyrimo laikotarpiui. Jeigu asmens teisė gauti šalpos išmoką išlieka, bet prašymą pratęsti šios išmokos mokėjimą asmuo pateikia po to, kai šalpos išmokos mokėjimas jau nutrauktas, šalpos išmokos mokėjimas atnaujinamas ir šalpos išmoka išmokama už praėjusį laikotarpį, bet ne daugiau kaip už 3 metus nuo tos dienos, kai buvo pateiktas prašymas pratęsti šalpos išmokos mokėjimą ir gauti visi šalpos išmokai pratęsti reikalingi dokumentai.“
2. Pakeisti 15 straipsnio 22 dalį ir ją išdėstyti taip:
„22. Dėl asmens, kuriam mokama šalpos išmoka, kaltės permokėta šalpos išmokos suma išskaičiuojama Lietuvos Respublikos valstybinio socialinio draudimo įstatymo 21 straipsnyje nustatyta tvarka. Jeigu šalpos išmoka permokama dėl šalpos išmokas mokančios įstaigos kaltės, permokėta suma iš šio asmens neišskaičiuojama. Jeigu nustatoma, kad šalpos senatvės ar šalpos negalios pensijos, paskirtos vadovaujantis šio įstatymo 7 straipsnio 5 dalimi, gavėjas turėjo teisę gauti socialinio draudimo senatvės, socialinio draudimo negalios (netekto darbingumo) ar užsienio valstybės pensiją, šalpos negalios pensijos, paskirtos vadovaujantis šio įstatymo 7 straipsnio 6 dalimi, gavėjas turėjo teisę gauti užsienio valstybės pensiją ar kitą periodinę pensinio pobūdžio išmoką, skiriamą dėl negalios, arba šalpos našlaičių pensijos, paskirtos vadovaujantis šio įstatymo 10 straipsnio 3 dalimi, gavėjas turėjo teisę gauti socialinio draudimo našlaičių pensiją ar užsienio valstybės mokamą našlaičių išmoką, šio įstatymo 7 straipsnio 5 ir 6 dalyse ar 10 straipsnio 3 dalyje nurodytu prezumpcijos taikymo laikotarpiu susidariusi šalpos pensijos permokos suma šalpos išmokas mokančios įstaigos direktoriaus arba jo įgalioto valstybės tarnautojo sprendimu:
1) išskaičiuojama iš šiam asmeniui už šio įstatymo 7 straipsnio 5 dalyje ar 10 straipsnio 3 dalyje nurodytą prezumpcijos taikymo laikotarpį apskaičiuotos jam priklausančios socialinio draudimo pensijos sumos, jeigu šio įstatymo 7 straipsnio 5 dalyje ar 10 straipsnio 3 dalyje nurodytu prezumpcijos taikymo laikotarpiu asmuo turėjo teisę gauti socialinio draudimo senatvės ar socialinio draudimo negalios (netekto darbingumo) pensiją;
2) išieškoma iš bet kurios asmens gaunamos socialinio draudimo išmokos, mokamos tam asmeniui iš Valstybinio socialinio draudimo fondo lėšų, ir (ar) bet kurios kitos išmokos, kurią mokėti pavesta Valstybinio socialinio draudimo fondo administravimo įstaigoms, jeigu šio įstatymo 7 straipsnio 5 ir 6 dalyse ar 10 straipsnio 3 dalyje nurodytu prezumpcijos taikymo laikotarpiu asmuo turėjo teisę gauti užsienio valstybės pensiją, kitą periodinę pensinio pobūdžio išmoką, skiriamą dėl negalios, ar užsienio valstybės mokamą našlaičių išmoką. Išieškomos sumos dydis per mėnesį negali viršyti 50 procentų asmeniui priklausančios socialinio draudimo išmokų ir kitų išmokų, kurias mokėti pavesta Valstybinio socialinio draudimo fondo administravimo įstaigoms, sumos.“

### x6a4477f515f
Tool says: a time limit has passed.
Details: terminas 2023-12-31 ankstesnis už priėmimo datą 2026-06-25 | limit: 2023-12-31, adopted: 2026-06-25
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS ŠALPOS PENSIJŲ ĮSTATYMO NR. I-675 7, 10, 15, 16, 17, 18 IR 20 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

---

## Lietuvos Respublikos 2015 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas
Citing article, whole:
10 straipsnis. Valstybinių aukštųjų mokyklų ir valstybinių profesinio mokymo įstaigų skolinimosi limitai
>>> ¶1 2015 metais valstybinės aukštosios mokyklos ir valstybinės profesinio mokymo įstaigos gali pasirašyti paskolų sutartis ir kitus įsipareigojamuosius skolos dokumentus, suteikiančius teisę skolintis ne daugiau kaip 10 137 000 eurų, kurie būtų skirti valstybinių aukštųjų mokyklų ir valstybinių profesinio mokymo įstaigų bendrabučių atnaujinimui pagal patvirtintas programas ir kitoms reikmėms finansuoti. 2015 metais valstybinių aukštųjų mokyklų ir valstybinių profesinio mokymo įstaigų pasiskolintų (išimtų) lėšų pagal 2015 ir ankstesniais metais pasirašytas paskolų sutartis ir kitus įsipareigojamuosius skolos dokumentus limitas – 23 170 000 eurų. Švietimo ir mokslo ministerija paskirsto šiame straipsnyje nurodytus skolinimosi limitus valstybinėms aukštosioms mokykloms ir valstybinėms profesinio mokymo įstaigoms jos nustatyta tvarka. Valstybinės aukštosios mokyklos ir valstybinės profesinio mokymo įstaigos už prisiimtus skolinius įsipareigojimus atsiskaito Švietimo ir mokslo ministerijai jos nustatyta tvarka.

### 0bbc7960915d
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos švietimo ir mokslo ministerija“, kuri paskutinį teisės aktą registre priėmė 2018-12-27
Register: „Lietuvos Respublikos švietimo ir mokslo ministerija“ adopted 5483 acts, the first 1994-08-26, the last 2018-12-27.
Adopted / register number of the citing law: Lietuvos Respublikos 2015 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas

---

## Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymas
Citing article, long: the part in question whole, the rest shortened:
2 straipsnis. Pagrindinės šio įstatymo sąvokos
1. Neteko galios 2020-07-01.
2. Neteko galios 2020-07-01.
3. Atsargos karys – karo prievolininkas, atlikęs tikrąją karo tarnybą ir teisės aktų nustatyta tvarka išleistas į atsargą.
4. Netenka galios 2019-01-01.
5. Dalinys – batalionas arba jam prilygintas (susidedantis bent iš dviejų kuopų ar joms prilygintų karinių vienetų) patvirtintos nuolatinės struktūros karinis vienetas.
6. Dimisija – tikrosios karo tarnybos ar atsargos kario atleidimas nuo karo prievolės dėl amžiaus ar sveikatos būklės.
7. Ilgalaikis plaukiojimas – 3 mėnesius ir ilgiau trunkantis karo laivo išplaukimas iš dislokacijos uosto vykdyti užduočių teritoriniuose vandenyse, išskirtinėje ekonomin […]
8. Junginys – keli daliniai ar kitokie struktūriniai kariniai vienetai, turintys bendrą operacinę paskirtį ar užduotį ir vadovaujami vieno vado.
9. Karinė operacija – kariniai veiksmai vykdant strategines, taktines ar administracines karines užduotis (misijas) ir mokymus.
10. Karinė teritorija – krašto apsaugos sistemos institucijų valdoma ar jų naudojama teritorija (lauko teritorija, pastatas ar patalpa), kitokia aptverta ar kitu supranta […]
11. Karinis atstovas – nuolatinis Lietuvos kariuomenės vado atstovas tarptautinėje organizacijoje. Karinis atstovas gali turėti pavaduotojų ir padėjėjų.
12. Karinis vienetas – bendrą užduotį turintis patvirtintos struktūros Lietuvos kariuomenės vienetas.
13. Karinių operacijų žvalgyba – Lietuvos kariuomenės veikla, apimanti informacijos, reikalingos karinėms operacijoms planuoti ir vykdyti, rinkimą, apdorojimą, vertinimą  […]
14. Kariūnas – karys, atliekantis karo tarnybą mokydamasis Lietuvos arba užsienio valstybės švietimo įstaigoje, kurią baigusiems asmenims suteikiamas karininko laipsnis ( […]
15. Karybos srities standartizacija – NATO valstybių tarptautinėmis sutartimis ir susitarimais bei NATO institucijų sprendimais nustatytų NATO standartų įdiegimas reglame […]
16. Karys – Lietuvos Respublikos pilietis, atliekantis tikrąją karo tarnybą.
17. Karys savanoris – karys, atliekantis krašto apsaugos savanorių karo tarnybą.
18. Krašto apsaugos savanorių karo tarnyba (toliau – savanorių karo tarnyba) – karo prievolininkų pagal kario savanorio sutartį atliekama savanoriška nenuolatinė karo tar […]
19. Krašto apsaugos sistema – Lietuvos Respublikos nacionalinio saugumo sistemos dalis, kurią sudaro valstybės institucijų, kurių paskirtis saugoti ir ginti valstybės suv […]
20. Laikinasis profesinės karo tarnybos personalo rezervas – profesinės karo tarnybos karių kategorija, į kurią perkeliami laikinai nevykdantys savo nuolatinių pareigų pr […]
21. Lietuvos kariuomenė (toliau – kariuomenė) – valstybės ginkluotos gynybos institucija – krašto apsaugos sistemos pagrindinė dalis, sauganti valstybės suverenitetą, jos […]
22. Neteko galios nuo 2017-07-01.
23. NATO standartai – NATO institucijų nustatytų bendrų principų, norminių dokumentų ir standartų, reglamentuojančių NATO narių karinių ir kitokių gynybos struktūrų, taip […]
24. Operacinis vadovavimas – naudojimasis vadui deleguota teise organizuoti jam paskirtas pajėgas ir per karinių vienetų vadus vadovauti šių pajėgų veiksmams taip, kaip j […]
25. Neteko galios 2020-07-01.
26. Neteko galios 2020-07-01.
27. Neteko galios 2020-07-01.
28. Profesinė karo tarnyba – Lietuvos Respublikos piliečio pagal profesinės karo tarnybos sutartį savanoriškai įsipareigota ir teisės aktų nustatytomis sąlygomis bei tvar […]
29. Savanoriška nenuolatinė karo tarnyba – pagal kario savanorio ar savanoriškos nenuolatinės karo tarnybos kario sutartį savanoriškai įsipareigojusio karo prievolininko  […]
30. Savanoriškos nenuolatinės karo tarnybos karys – karys, atliekantis savanorišką nenuolatinę karo tarnybą kariuomenėje.
31. Neteko galios 2020-07-01.
32. Neteko galios 2020-07-01.
33. Tarptautinėse operacijose ar specialiosiose misijose dalyvavusių asmenų, taip pat grįžusių iš ilgalaikio plaukiojimo karių reintegracija (toliau – reintegracija) – ps […]
34. Tikroji karo tarnyba – Lietuvos Respublikos piliečių privalomoji karo tarnyba, profesinė karo tarnyba, savanoriška nenuolatinė karo tarnyba, kariūnų tarnyba.
35. Paieškos ir gelbėjimo rajonas suprantamas taip, kaip jis apibrėžiamas Saugios laivybos įstatyme; jūros rajonas ir vidaus vandenys suprantami taip, kaip jie apibrėžiam […]
36. Žvalgybos institucija ir žvalgybos pareigūnas suprantami taip, kaip jie apibrėžiami Žvalgybos įstatyme.
37. Krizė suprantama taip, kaip ji apibrėžiama Lietuvos Respublikos krizių valdymo ir civilinės saugos įstatyme.
38. Aktyvusis kariuomenės personalo rezervas, aktyviojo kariuomenės personalo rezervo karys, tarnyba aktyviajame kariuomenės personalo rezerve, parengtasis kariuomenės pe […]
39. Viešasis transportas suprantamas taip, kaip jis apibrėžiamas Lietuvos Respublikos transporto veiklos pagrindų įstatyme.
>>> 40. Lietuvos kariuomenės veteranas – Lietuvos Respublikos pilietis, profesinėje karo tarnyboje ir (ar) savanoriškoje nenuolatinėje karo tarnyboje ištarnavęs ne mažiau kaip 20 metų arba nepertraukiamai ne mažiau kaip 30 dienų dalyvavęs tarptautinėse operacijose ar specialiosiose misijose, arba garbingai atlikdamas tarnybą paleistas iš karo tarnybos dėl sveikatos sutrikimo, kuris atsirado dėl priežasčių, susijusių su tarnybinių pareigų vykdymu, ar dėl priežasčių, susijusių su kario statusu, arba Sovietų Socialistinių Respublikų Sąjungos (toliau – SSRS) karinės agresijos laikotarpiu, 1991 m. sausio 11 d. – rugpjūčio 21 d., tarnaudamas krašto apsaugos sistemoje gynęs Lietuvos laisvę ir nepriklausomybę ir krašto apsaugos sistemoje tarnavęs iki 1993 m. rugpjūčio 31 d., iki Rusijos kariuomenės išvedimo iš Lietuvos Respublikos teritorijos. Lietuvos karo veterano vardas piliečiui suteikiamas krašto apsaugos ministro sprendimu.

### x3af535356e0
Tool says: a time limit has passed.
Details: terminas 1993-08-31 ankstesnis už priėmimo datą 1998-05-05 | limit: 1993-08-31, adopted: 1998-05-05
Adopted / register number of the citing law: Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymas

---

## Lietuvos Respublikos ginklų ir šaudmenų kontrolės įstatymas
Citing article, whole:
42 straipsnis. Ginklai, jų šaudmenys kaip paveldėto turto dalis ar dovana
1. A kategorijos ginklai, ginklų dalys ir šaudmenys, skirti tik A kategorijos ginklams, A kategorijos ginklų priedėliai, šio įstatymo 3 straipsnio 7 punkte nurodytų ginklų dėtuvės, į kurias telpa daugiau kaip 20 šovinių, ir šio įstatymo 3 straipsnio 8 punkte nurodytų ginklų dėtuvės, į kurias telpa daugiau kaip 10 šovinių, B, C, D kategorijų ginklai ir šaudmenys dovanojami ir paveldimi.
2. A kategorijos ginklai, ginklų dalys ir šaudmenys, skirti tik A kategorijos ginklams, A kategorijos priedėliai, šio įstatymo 3 straipsnio 7 punkte nurodytų ginklų dėtuvės, į kurias telpa daugiau kaip 20 šovinių, ir šio įstatymo 3 straipsnio 8 punkte nurodytų ginklų dėtuvės, į kurias telpa daugiau kaip 10 šovinių, B ir C kategorijų ginklai, jų šaudmenys gali būti dovanojami asmenims, kurie turi teisę įsigyti ir turėti atitinkamos rūšies ginklą.
3. Įpėdinis ar jo įgaliotas asmuo privalo per 6 mėnesius nuo tos dienos, kai sueina 3 mėnesiai nuo palikimo atsiradimo dienos, pateikti prašymą policijos įstaigai šio įstatymo nustatyta tvarka išduoti leidimą nešiotis ginklus ar leidimą laikyti ginklus, leidimą ginklą parduoti, perdirbti ar sunaikinti.
4. Jeigu įpėdinis nesikreipia dėl leidimo nešiotis ginklus ar leidimo laikyti ginklus ar jo negauna arba atsisako ginklą perdirbti, išduodamas leidimas ginklą parduoti. Leidimas ginklą parduoti išduodamas ir įpėdinio įgaliotam asmeniui. Leidimas ginklą parduoti galioja ne ilgiau kaip 30 kalendorinių dienų nuo šio leidimo išdavimo dienos. Ginklas ir šaudmenys realizuojami per įpėdinio ar jo įgalioto asmens pasirinktus subjektus, turinčius teisę prekiauti tos rūšies ginklais, ginklų priedėliais, šaudmenimis ir jų dalimis. A kategorijos ginklai, ginklų dalys ir šaudmenys, skirti tik A kategorijos ginklams, A kategorijos ginklų priedėliai, išskyrus šio įstatymo 3 straipsnio 2, 6–10 punktuose išvardytus A kategorijos ginklus, šaudmenis, jų dalis, taip pat išskyrus šio įstatymo 3 straipsnio 7 punkte nurodytų ginklų dėtuves, į kurias telpa daugiau kaip 20 šovinių, ir šio įstatymo 3 straipsnio 8 punkte nurodytų ginklų dėtuves, į kurias telpa daugiau kaip 10 šovinių, realizuojami per Vyriausybės įgaliotą instituciją. Per 30 kalendorinių dienų nuo ginklo ir šaudmenų atidavimo realizuoti dienos įpėdinis ar jo įgaliotas asmuo policijos įstaigai turi pateikti pažymą, kad ginklas ir šaudmenys pateikti realizuoti subjektui, turinčiam teisę prekiauti tokios rūšies ginklais, ginklų priedėliais, šaudmenimis ir jų dalimis. Leidimas ginklą parduoti suteikia teisę perduoti ginklą ir šaudmenis realizuoti per 30 kalendorinių dienų nuo šio leidimo išdavimo dienos.
5. Per 10 kalendorinių dienų nuo paveldėto ginklo, šaudmenų realizavimo šio straipsnio 4 dalyje nustatytais atvejais dienos subjektas, turintis teisę prekiauti ginklais, ginklų priedėliais, šaudmenimis, jų dalimis, ar Vyriausybės įgaliota institucija įpėdiniui ar jo įgaliotam asmeniui praneša apie realizuotą ginklą, šaudmenis ir jam išmoka šio įstatymo 41 straipsnio 5 dalyje nurodytą pinigų sumą.
6. Jeigu įpėdinis ar jo įgaliotas asmuo be objektyviai pateisinamų priežasčių per 6 mėnesius nuo tos dienos, kai sueina 3 mėnesiai nuo palikimo atsiradimo dienos, nesikreipia į policijos įstaigą dėl leidimo nešiotis ginklus ar leidimo laikyti ginklus gavimo arba leidimo ginklą parduoti ar perdirbti arba per 30 kalendorinių dienų, kai buvo gavęs leidimą ginklą parduoti, neperduoda ginklo realizuoti ir policijos įstaigai nepateikia šio straipsnio 4 dalyje nurodytos pažymos, kad ginklas, šaudmenys yra perduoti realizuoti, policijos įstaiga ginklą, šaudmenis perduoda Vyriausybės įgaliotai institucijai sunaikinti.
>>> 7. Respublikos Prezidentas, Seimo Pirmininkas, Ministras Pirmininkas, krašto apsaugos ministras, Lietuvos kariuomenės vadas, vidaus reikalų ministras ir žvalgybos institucijos vadovas turi teisę apdovanoti asmenis B ir C kategorijų trumpaisiais šaunamaisiais ginklais (pistoletais, revolveriais) bei kardais, durklais, kalavijais ir kitais šaltaisiais ginklais už pasižymėjimą kovos aplinkybėmis, už nuopelnus ar pasiaukojimą ir narsą užtikrinant asmens, visuomenės ir (ar) valstybės saugumą, kovojant su nusikalstamumu, už asmeninę drąsą atliekant tarnybines užduotis. Šioje dalyje nurodyti ginklai turi būti pažymimi nurodant apdovanoto asmens vardą, pavardę, nuopelnus, apdovanojusio asmens pareigas ir apdovanojimo datą.
8. Apdovanoti nuolatinius Lietuvos Respublikos gyventojus ginklais gali ir užsienio valstybių, vyriausybių vadovai, kiti užsienio valstybių įgalioti asmenys.
9. Tvarką, reglamentuojančią apdovanojimą ginklais, nustato Vyriausybė. Krašto apsaugos ministras nustato apdovanojimo ginklais tvarką krašto apsaugos sistemoje. Vidaus reikalų ministras, suderinęs su teisingumo ministru ir finansų ministru, nustato vidaus tarnybos sistemos pareigūnų apdovanojimo ginklais tvarką. Valstybės saugumo departamento direktorius ir krašto apsaugos ministras nustato žvalgybos pareigūnų apdovanojimo ginklais tvarką.
10. Šio straipsnio 7 dalyje nurodyti asmenys panaikina apdovanojimą ginklu, jeigu paaiškėja aplinkybės, dėl kurių asmuo negalėjo būti apdovanotas ginklu šio straipsnio 7 dalyje nustatytais pagrindais, arba asmuo negalėjo įsigyti ir turėti ginklų, jų šaudmenų dėl šio įstatymo 17 straipsnio 1 dalyje nustatytų priežasčių, arba asmens veika žemina apdovanojimą ginklu gavusio asmens vardą.
XIII SKYRIUS
GINKLŲ, ŠAUDMENŲ, JŲ DALIŲ SUNAIKINIMAS

### c0b281831ab8
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos kariuomenės vadas“, kuri paskutinį teisės aktą registre priėmė 2013-08-29
Register: „Lietuvos kariuomenės vadas“ adopted 19 acts, the first 2005-02-07, the last 2013-08-29.
Adopted / register number of the citing law: Lietuvos Respublikos ginklų ir šaudmenų kontrolės įstatymas

---

## Lietuvos Respublikos vidaus reikalų, Specialiųjų tyrimų tarnybos, valstybės saugumo, krašto apsaugos, prokuratūros, Kalėjimų departamento, jam pavaldžių įstaigų
Citing article, whole:
2 straipsnis. Pagrindinės šio įstatymo sąvokos
1. Draudžiamosios pajamos – nurodytu laikotarpiu galiojusio Lietuvos Respublikos vidaus reikalų, Specialiųjų tyrimų tarnybos, valstybės saugumo, krašto apsaugos, prokuratūros, Kalėjimų departamento, jam pavaldžių įstaigų bei valstybės įmonių pareigūnų ir karių valstybinių pensijų įstatymo 11 straipsnio 2 dalyje išvardytos asmens pajamos, dėl kurių asmeniui buvo mokama ne visa paskirtoji pensija.
2. Mokėtoji pensija – faktiškai mokėta pensija, kurios dydis pagal nurodytu laikotarpiu galiojusias Lietuvos Respublikos vidaus reikalų, Specialiųjų tyrimų tarnybos, valstybės saugumo, krašto apsaugos, prokuratūros, Kalėjimų departamento, jam pavaldžių įstaigų bei valstybės įmonių pareigūnų ir karių valstybinių pensijų įstatymo nuostatas buvo ribojamas dėl gautų draudžiamųjų pajamų.
3. Neišmokėtoji pensijos dalis – paskirtosios ir mokėtosios pensijos dydžių skirtumas.
>>> 4. Paskirtoji pensija – asmeniui paskirta ir laikotarpiu nuo 2001 m. sausio 1 d. iki 2003 m. liepos 8 d. (imtinai) (toliau – nurodytas laikotarpis) galiojusio Lietuvos Respublikos vidaus reikalų, Specialiųjų tyrimų tarnybos, valstybės saugumo, krašto apsaugos, prokuratūros, Kalėjimų departamento, jam pavaldžių įstaigų bei valstybės įmonių pareigūnų ir karių valstybinių pensijų įstatymo nustatyta tvarka apskaičiuota pensija.

### xc3700c9a396
Tool says: a time limit has passed.
Details: terminas 2003-07-08 ankstesnis už priėmimo datą 2008-01-29 | limit: 2003-07-08, adopted: 2008-01-29
Adopted / register number of the citing law: Lietuvos Respublikos vidaus reikalų, Specialiųjų tyrimų tarnybos, valstybės saugumo, krašto apsaugos, prokuratūros, Kalėjimų departamento, jam pavaldžių įstaigų bei valstybės įmonių pareigūnų ir karių
