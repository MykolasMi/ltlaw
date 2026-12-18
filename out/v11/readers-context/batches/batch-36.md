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
Citing article, long: the part in question whole, the rest shortened:
75^2 straipsnis. Privalomų nurodymų davimas ir laikinojo administratoriaus skyrimas finansinei grupei priklausančiam bankui
1. Priežiūros institucija, jeigu ji yra atsakinga už finansinės grupės jungtinę (konsoliduotą) priežiūrą, prieš taikydama bankui, kuris yra Europos Sąjungos patronuojanči […]
2. Priežiūros institucija prieš taikydama bankui, kuris yra Europos Sąjungos patronuojančiosios įmonės patronuojamoji įmonė, šio Įstatymo 67 straipsnio 3 dalyje arba 72 s […]
3. Jeigu priežiūros institucija yra atsakinga už finansinės grupės jungtinę (konsoliduotą) priežiūrą ir iš kitos Europos Sąjungos valstybės narės priežiūros institucijos  […]
4. Kai priežiūros institucija bankui, kuris yra Europos Sąjungos patronuojančioji įmonė arba Europos Sąjungos patronuojančiosios įmonės patronuojamoji įmonė, ketina taiky […]
>>> 5. Jeigu priežiūros institucijai pranešama apie kitos Europos Sąjungos valstybės narės priežiūros institucijos sprendimą taikyti šio Įstatymo 67 straipsnio 3 dalyje nustatytoms priemonėms analogiškas tos valstybės teisės aktuose numatytas priemones Europos Sąjungos patronuojančiajai įmonei arba Europos Sąjungos patronuojančiosios įmonės patronuojamajai įmonei ir priežiūros institucija nesutinka su tokiu sprendimu, arba, jeigu, kaip numatyta šio straipsnio 4 dalyje, nepriimamas bendras sprendimas, priežiūros institucija gali kreiptis į Europos bankininkystės instituciją, kad ji padėtų priežiūros institucijoms susitarti pagal Reglamento (ES) Nr. 1093/2010 19 straipsnio 3 dalies nuostatas. Tačiau toks kreipimasis galimas tik tada, jeigu ketinama taikyti vieną ar daugiau šio Įstatymo [[67 straipsnio 3 dalies 1, 3 ar 5 punktuose]] nustatytoms priemonėms alternatyvias priemones, nustatytas atitinkamos Europos Sąjungos valstybės narės teisės aktuose.
6. Jeigu priežiūros institucija pagal šio straipsnio 5 dalies nuostatas kreipiasi į Europos bankininkystės instituciją arba dėl priežiūros institucijos sprendimo taikyti  […]
7. Jeigu baigėsi šio straipsnio 4 dalyje nustatytas 5 dienų terminas arba buvo priimtas bendras sprendimas, priežiūros institucija negali kreiptis į Europos bankininkystė […]
8. Šiame straipsnyje nurodyti priežiūros institucijos sprendimai turi būti motyvuoti. Juos priimant turi būti atsižvelgiama į pareikštas kitų Europos Sąjungos valstybių n […]

Cited law (Lietuvos Respublikos bankų įstatymas), 67 straipsnis today:
67 straipsnis. Priežiūros institucijos pareigos ir teisės
1. Priežiūros institucija turi teisę:
1) jeigu banko organų priimti sprendimai kelia pavojų banko veiklos stabilumui ir patikimumui, kreiptis į teismą, kad jie, kai yra įstatymuose nustatyti pagrindai, būtų p […]
2) sudaryti sutartis su audito įmonėmis arba auditoriais, turto vertintojais ar kitais tinkamą kvalifikaciją turinčiais asmenimis dėl banko patikrinimo, kad būtų nustatyt […]
3) reikalauti, kad būtų pakeista banko finansinių ataskaitų rinkinius tikrinanti audito įmonė arba auditorius, jeigu audito įmonė ar auditorius neatitinka (nevykdo) įstat […]
4) paskirti nuolatinį priežiūros institucijos atstovą banko veiklai prižiūrėti. Nuolatinis priežiūros institucijos atstovas mutatis mutandis turi teises, nustatytas priež […]
2. Priežiūros institucija Lietuvos banko įstatymo nustatyta tvarka duoda bankui šiuos privalomus nurodymus:
1) per priežiūros institucijos nustatytą terminą pašalinti teisės aktų pažeidimus ar banko veiklos trūkumus;
2) turėti kapitalą, kuris viršytų šiame Įstatyme ir Reglamente (ES) Nr. 575/2013 nustatytus kapitalo reikalavimus, ir (arba) sudaryti tinkamus kapitalo rezervus;
3) pagerinti vidaus kontrolės ir (arba) rizikos valdymo procesus;
4) tinkamai įvertinti paskolų vertės sumažėjimą ir suformuoti papildomus specialiuosius atidėjinius ar pagerinti turto valdymo tvarką;
5) nevykdyti tam tikros veiklos, be kita ko, susijusios su indėlių priėmimo ir kitomis operacijomis, nesudaryti tam tikrų sandorių arba sumažinti apimtį tokios veiklos ar […]
6) sumažinti su banko veikla, produktais ir sistemomis, įskaitant tretiesiems asmenims perduotą veiklą, susijusias rizikas;
7) sumažinti kintamąją atlygio dalį kaip procentinę grynųjų pajamų dalį, mokamą banko vadovams ir darbuotojams, jeigu tai nesuderinama su patikimos kapitalo bazės išlaiky […]
8) naudoti banko grynąjį pelną nuosavam kapitalui stiprinti;
9) apriboti arba nutraukti dividendų mokėjimą banko akcininkams arba palūkanų mokėjimą banko išleistų ne nuosavybės vertybinių popierių, kurie įtraukiami į banko kapitalą […]
10) priežiūros institucijai pateikti papildomą informaciją arba teikti dažniau, negu nustatyta teisės aktuose, informaciją, reikalingą priežiūros funkcijoms atlikti;
11) vykdyti specialius likvidumo reikalavimus;
12) viešai atskleisti papildomą informaciją;
13) per priežiūros institucijos nustatytą terminą atlikti banko tarpinių finansinių ataskaitų rinkinio auditą;
14) parengti ir įgyvendinti per priežiūros institucijos nustatytą terminą jai priimtiną banko veiklos pakeitimo ar (ir) nustatytų pažeidimų ir (arba) trūkumų pašalinimo p […]
15) sušaukti banko visuotinį akcininkų susirinkimą arba banko stebėtojų tarybos ar valdybos posėdį ir jame svarstyti priežiūros institucijos pasiūlytus klausimus. Jeigu b […]
16) banko vadovams atvykti į priežiūros instituciją ir duoti paaiškinimus. Priežiūros institucija apie nurodymą banko vadovams atvykti į priežiūros instituciją turi teisę […]
17) atkurti iki teisės aktų pažeidimo buvusią padėtį;
18) sustabdyti vienos ar kelių finansinių paslaugų teikimą;
19) sustabdyti arba nutraukti mažmeninių ir draudimo principu pagrįstų investicinių produktų paketo platinimą arba prekybą juo;
20) nutraukti Reglamente (ES) Nr. 1286/2014 nustatytų reikalavimų neatitinkančio pagrindinės informacijos investuotojams dokumento viešą skelbimą bei teikimą investuotoja […]
21) vykdyti papildomus reikalavimus dėl banko veiklos rizikos ribojimo arba atlikti kitus veiksmus ar neatlikti tam tikrų veiksmų, kad būtų pašalinti teisės aktų pažeidim […]
22) pateikti priežiūros reikalavimų laikymosi atkūrimo planą, parengtą pagal šio Įstatymo ir Reglamento (ES) Nr. 575/2013 reikalavimus, ir nustatyti galutinį šio plano įg […]
23) reikalauti, kad bankas sumažintų riziką, kylančią trumpuoju, vidutinės trukmės ir ilguoju laikotarpiais dėl aplinkosaugos, socialinės ir valdymo rizikos veiksnių, įsk […]
24) reikalauti, kad bankas atliktų testavimą nepalankiausiomis sąlygomis arba atsparumo rizikai vertinimo scenarijų analizę, kaip jie apibrėžiami 2018 m. liepos 19 d. Eur […]
25) reikalauti, kad tais atvejais, kai dėl pozicijų pagrindinės sandorio šalies atžvilgiu kyla pernelyg didelė koncentracijos rizika, bankas sumažintų pozicijas tos pagri […]
3. Šio straipsnio 2 dalyje nustatyti privalomi nurodymai gali būti duodami, kai yra bent vienas iš šių pagrindų:
1) priežiūros institucija nustato teisės aktų, kurių laikymosi priežiūra priskirta jos kompetencijai, pažeidimų arba banko veiklos trūkumų;
2) priežiūros institucija turi įrodymų, kad per ateinančius 12 mėnesių teisės aktai, kurių laikymosi priežiūra priskirta jos kompetencijai, gali būti pažeisti;
3) kyla grėsmė banko veiklos stabilumui ir patikimumui arba visuomenės ir (ar) banko klientų interesams.
4. Priežiūros institucija, nustačiusi, kad bankas pažeidžia šio Įstatymo, Reglamento (ES) Nr. 575/2013, 2014 m. gegužės 15 d. Europos Parlamento ir Tarybos reglamento (ES […]
1) įgyvendinti vieną ar daugiau gaivinimo plane, parengtame pagal Finansinio tvarumo įstatymo 4–11 straipsnių nuostatas, nustatytų procedūrų ar priemonių arba atnaujinti  […]
2) nušalinti arba pakeisti vieną ar daugiau banko stebėtojų tarybos narių, banko valdybos narių, banko administracijos vadovų ar asmenų, priklausančių banko vyresniajai v […]
3) vadovaujantis gaivinimo planu, parengti derybų dėl skolos restruktūrizavimo su kai kuriais ar visais savo kreditoriais planą;
4) pakeisti banko verslo strategiją;
5) pakeisti banko teisinę ir organizacinę ar veiklos struktūrą.
5. Šio straipsnio 2 dalyje nustatyti nurodymai gali būti duodami kartu taikant ir poveikio priemones. Šio straipsnio 4 dalyje nustatyti nurodymai gali būti duodami kartu  […]
6. Bankas privalo įvykdyti šio straipsnio 2 ir 4 dalyse nustatytus privalomus nurodymus priežiūros institucijos nustatytais terminais ir nedelsdamas, ne vėliau kaip kitą  […]
7. Pagal šio straipsnio 2 dalies 2 ir 11 punktus nustatant tinkamą individualaus kapitalo reikalavimo dydį ar tinkamus kapitalo rezervų dydžius, taip pat specialius likvi […]
8. Šio straipsnio 2 dalies 10 punkte nustatytas privalomas nurodymas gali būti duodamas, jeigu bankas tos pačios prašomos informacijos priežiūros institucijai nėra pateik […]
9. Priežiūros institucija, nustačiusi, kad bankas atitinka šio straipsnio 4 dalyje nurodytas sąlygas, nedelsdama apie tai turi pranešti finansų sektoriaus subjektų pertva […]
10. Priežiūros institucija nuomonę dėl indėlių draudžiamojo įvykio, kaip jis apibrėžtas Indėlių ir įsipareigojimų investuotojams draudimo įstatyme, patvirtinimo raštu pat […]
11. Priežiūros institucijos nustatyta tvarka jos tarnautojai turi teisę dalyvauti banko organų ir banko komitetų darbe – dalyvauti susirinkimuose ar posėdžiuose stebėtojų […]
12. Priežiūros institucija savo nustatyta tvarka ir vadovaudamasi asmens duomenų apsaugą reglamentuojančiais teisės aktais turi teisę kaupti ir kitaip tvarkyti duomenis a […]
13. Jeigu pagal šį Įstatymą pritaikomos banko veiklą ribojančios priemonės arba iškeliama banko likvidavimo byla, kaip jos suprantamos pagal Finansinio tvarumo įstatymo 1 […]
14. Šiame straipsnyje nustatytas teises priežiūros institucija turi ir dėl šio Įstatymo nustatyta tvarka išduotą licenciją turinčio užsienio banko filialo.
15. Priežiūros institucija, spręsdama dėl privalomų nurodymų davimo pagal šio straipsnio 4 dalį, taip pat turi vadovautis taikytinais Europos Sąjungos teisės aktais.
16. Priežiūros institucija pertvarkymo instituciją informuoja apie pagal šio straipsnio 2 dalies 2 punkte nustatytus papildomo kapitalo reikalavimo dydžius.

### 9683c3fb203d
Tool says: the cited place does not exist in the same law.
Details: „67 straipsnio 3 dalies 1, 3 ar 5 punktuose“ → Lietuvos Respublikos bankų įstatymas 67 str. 3 d. 5 p.
Reference: „67 straipsnio 3 dalies 1, 3 ar 5 punktuose“ at 75^2 str. 5 d.

---

## Lietuvos Respublikos branduolinės (atominės) elektrinės įstatymas
Citing article, whole:
16 straipsnis. Kvalifikacijos reikalavimai
>>> ¶1 Užsienio valstybių fiziniai ir juridiniai asmenys turi teisę atlikti su projekto įgyvendinimu susijusius darbus, kuriems atlikti reikalingas Statybos įstatyme nustatytas atestatas ar teisės užsiimti atitinkama veikla pripažinimo dokumentas, prieš tai įgiję atestatą Statybos įstatymo nustatyta tvarka arba pripažinus jų kilmės valstybėje turimą teisę užsiimti analogiška veikla Lietuvos Respublikoje, vadovaujantis mutatis mutandis teisės aktuose įtvirtinta kvalifikacijos pripažinimo procedūra, taikoma Europos Sąjungos valstybių narių fiziniams, juridiniams asmenims ar kitoms organizacijoms, juridinio asmens ar kitos organizacijos padaliniams, išskyrus Statybos įstatymo 10 straipsnio 12 dalyje ir [[18^1 straipsnio 2 dalyje]] nustatytą reikalavimą pateikti kilmės valstybėje galiojantį dokumentą, patvirtinantį kilmės valstybėje turimos teisės pripažinimą, jeigu toks dokumentas jų kilmės valstybėje nėra išduodamas.

Cited law (Lietuvos Respublikos statybos įstatymas): there is no heading „18^1 straipsnis“ in the law today.
Straipsnio „18^1 straipsnis“ antraštės puslapyje NĖRA. Gretimi rasti straipsniai: 17, 18, 19 (iš viso antraščių: 75).

### fc35e2b525d7
Tool says: the cited place does not exist in the other law.
Details: „18^1 straipsnio 2 dalyje“ → Lietuvos Respublikos statybos įstatymas 18^1
Reference: „18^1 straipsnio 2 dalyje“ at 16 str. 1 d.

---

## Lietuvos Respublikos įstatymas dėl užsieniečių teisinės padėties
Citing article, whole:
43 straipsnis. Leidimo laikinai gyventi išdavimas užsieniečiui šeimos susijungimo atveju
1. Leidimas laikinai gyventi gali būti išduodamas užsieniečiui šeimos susijungimo atveju, kai:
1) Lietuvos Respublikoje gyvena užsieniečio tėvai arba vienas iš jų, kurie yra Lietuvos Respublikos piliečiai;
2) Lietuvos Respublikoje gyvena nepilnamečio užsieniečio tėvai ar vienas iš jų arba vieno iš jų, globojančio nepilnametį užsienietį, sutuoktinis, kuris yra Lietuvos Respublikos pilietis arba turi leidimą gyventi;
3) Lietuvos Respublikoje gyvena užsieniečio vaikas, kuris yra Lietuvos Respublikos pilietis;
4) Lietuvos Respublikoje gyvena užsieniečio vaikas, kuriam suteiktas prieglobstis Lietuvos Respublikoje ir išduotas leidimas gyventi;
5) Lietuvos Respublikoje gyvena užsieniečio sutuoktinis arba asmuo, su kuriuo sudaryta registruotos partnerystės sutartis ir kuris yra Lietuvos Respublikos pilietis arba užsienietis, turintis leidimą gyventi;
6) jis yra užsieniečio, turinčio leidimą gyventi, pirmos eilės tiesiosios aukštutinės linijos giminaitis;
7) Lietuvos Respublikoje gyvena užsieniečio tėvai, kurie yra nedarbingi dėl senatvės pensijos amžiaus arba negalios ir turi leidimą nuolat gyventi;
8) atsiranda itin sunkių aplinkybių, susijusių su santuokos ar registruotos partnerystės nutraukimu arba šeimos nario mirtimi, reglamentuotų pagal šio Įstatymo 28 straipsnio 5 dalyje nustatytą tvarką. Šiuo atveju prašymas išduoti leidimą laikinai gyventi turi būti pateiktas iki santuokos ar registruotos partnerytės sutarties nutraukimo arba šeimos nario mirties dienos, jeigu užsieniečiui dar nebuvo išduotas leidimas laikinai gyventi šeimos susijungimo atveju, arba ne vėliau kaip per 6 mėnesius nuo santuokos ar registruotos partnerytės sutarties nutraukimo arba šeimos nario mirties dienos, jeigu užsienietis iki santuokos ar registruotos partnerytės sutarties nutraukimo arba šeimos nario mirties dienos turėjo leidimą laikinai gyventi, išduotą šeimos susijungimo atveju. Leidimas laikinai gyventi pagal šį punktą gali būti išduotas vieneriems metams.
2. Neteko galios nuo 2021-03-01
>>> 3. Šio straipsnio 1 dalies 2, 4–7 punktuose numatytais atvejais užsieniečiui šeimos nariui leidimas laikinai gyventi gali būti išduodamas arba keičiamas, jeigu jis atitinka šio Įstatymo 26 straipsnio 1 dalies 2–4 punktuose nustatytas sąlygas (su šio straipsnio [[3 dalyje]] nurodyta išimtimi) arba asmuo, pas kurį atvykstama šeimos susijungimo tikslu, teisės aktų nustatyta tvarka užtikrina, kad jo šeimos narys atitinka minėtas sąlygas.
4. Jeigu leidimas laikinai gyventi užsieniečiui išduodamas pagal šio straipsnio 1 dalies 5 punktą, vidaus reikalų ministro nustatyta tvarka turi būti įvertinama, ar nėra rimto pagrindo manyti, kad sudaryta fiktyvi santuoka arba fiktyvi registruota partnerystė, o jeigu nepilnametis užsienietis buvo įvaikintas, – ar nėra rimto pagrindo manyti, kad įvaikinimas fiktyvus.
5. Užsieniečiui šeimos susijungimo atveju leidimas laikinai gyventi išduodamas tokiam pačiam laikotarpiui, kuriam leidimas laikinai gyventi išduotas užsieniečiui, pas kurį atvykstama šeimos susijungimo tikslu. Užsieniečiui, kuris šeimos susijungimo tikslu atvyksta pas užsienietį, turintį leidimą nuolat gyventi, arba pas Lietuvos Respublikos pilietį, leidimas laikinai gyventi išduodamas 2 metams, o keičiamas 4 metams.
6. Šio straipsnio 1 dalies 2, 5 ir 6 punktuose nurodytas užsienietis, kurio šeimos nariai atvyksta šeimos susijungimo tikslu, turi būti pragyvenęs Lietuvos Respublikoje pastaruosius 2 metus, turėti ne mažiau kaip vienerius metus galiojantį leidimą laikinai gyventi ir turėti pagrįstas perspektyvas įgyti teisę nuolat gyventi Lietuvos Respublikoje, reglamentuojamas pagal šio Įstatymo 28 straipsnio 5 dalyje nustatytą tvarką. Šis reikalavimas netaikomas, kai šeimos nariai atvyksta pas užsienietį:
1) kuriam suteiktas prieglobstis Lietuvos Respublikoje;
2) kuris kreipiasi dėl leidimo laikinai gyventi arba turi leidimą laikinai gyventi, išduotą šio Įstatymo 40 straipsnio 1 dalies 1, 2, 4^1, 4^2, 5^1, 13 ar 16 punkte nustatytais pagrindais;
3) kuris kreipiasi dėl leidimo laikinai gyventi arba turi leidimą laikinai gyventi, išduotą šio Įstatymo 40 straipsnio 1 dalies 14 punkte nustatytu pagrindu. Šia teise užsienietis gali pasinaudoti, jeigu šeima jau buvo sukurta toje Europos Sąjungos valstybėje narėje, kurioje užsienietis įgijo ilgalaikio gyventojo statusą;
4) kuris yra atvykęs stažuoti mokslo ir studijų institucijose pagal Lietuvos Respublikos tarptautines sutartis arba pagal Europos Sąjungos akademinių mainų su trečiosiomis valstybėmis programas;
5) kuris tiesiogiai dalyvaudamas valstybei svarbiuose projektuose yra investavęs Lietuvos Respublikoje nuosavą, skolintą ar patikėjimo teise valdomą ir naudojamą turtą;
6) kuris kreipiasi dėl leidimo laikinai gyventi arba turi leidimą laikinai gyventi, išduotą šio Įstatymo 45 straipsnio 1 dalies 1–2^2 punktuose nustatytais pagrindais.
6^1. Šio straipsnio 6 dalyje nustatyti reikalavimai netaikomi:
1) kai šeimos nariai atvyksta šeimos susijungimo tikslu pas užsienietį, nurodytą šio straipsnio 1 dalies 2 ir 5 punktuose, kuris kreipiasi dėl leidimo laikinai gyventi arba turi leidimą laikinai gyventi, išduotą šio Įstatymo 46 straipsnio 1 dalies 5 punkte nustatytu pagrindu, taip pat kai užsienietis kreipiasi dėl leidimo laikinai gyventi išdavimo šio Įstatymo 44 ar 49^4 straipsnyje nustatytu pagrindu ir yra Lietuvos Respublikoje užbaigęs magistrantūros, rezidentūros arba doktorantūros studijas arba mokslinius tyrimus ir eksperimentinės plėtros darbus;
2) jeigu dėl leidimo laikinai gyventi kreipiasi šio straipsnio 1 dalies 2 punkte nurodytas nepilnametis užsienietis, kurio abu tėvai arba vienas iš tėvų, kuriam nustatyta užsieniečio globa, arba turimas vienintelis iš tėvų (įtėvių) ar globėjas (rūpintojas) kreipiasi dėl leidimo laikinai gyventi išdavimo arba turi leidimą laikinai gyventi.
6^2. Neteko galios nuo 2022-08-01
7. Šio straipsnio 1 dalies 5 punkto nuostatos dėl šeimos susijungimo taikomos, kai abu užsieniečiai sutuoktiniai arba užsieniečiai, sudarę registruotos partnerystės sutartį, yra ne jaunesni kaip 21 metų, išskyrus atvejus, kai užsienietis, pas kurį atvyksta sutuoktinis arba asmuo, su kuriuo sudaryta registruotos partnerystės sutartis, turi leidimą laikinai gyventi, išduotą šio Įstatymo 40 straipsnio 1 dalies 14 punkte nustatytu pagrindu.
8. Teisės į šeimos susijungimą neturi užsieniečiai:
1) pateikę prašymus suteikti prieglobstį Lietuvos Respublikoje tol, kol dėl prieglobsčio suteikimo nepriimtas galutinis sprendimas;
2) kuriems suteikta laikinoji apsauga;
3) kuriems suteiktas prieglobstis Lietuvos Respublikoje, jeigu jų šeimos nariams nebūtų suteikiamas prieglobstis Lietuvos Respublikoje pagal šio Įstatymo 88 straipsnio 2 dalies 3–5 punktus arba 3 dalį.

Cited place: in the same article, shown above.

### 1de10f6c73b6
Tool says: the provision refers to itself.
Details: 43 str. 3 d. nurodo pats save: „3 dalyje“ veda į 43 str. 3 d.
Reference: „3 dalyje“ at 43 str. 3 d.

---

## Lietuvos Respublikos kredito unijų įstatymas
Citing article, whole:
78 straipsnis. Turto, teisių ir įsipareigojimų perleidimas
1. Kredito unijos turto ir teisių perleidimo šiame skirsnyje nustatyta tvarka (toliau šiame skirsnyje – turto ir teisių perleidimas) kredito įstaigos licenciją turinčiam įsigyjančiam asmeniui (toliau – įsigyjantis asmuo) taikymo galutinis tikslas – likviduoti kredito uniją taikant efektyvesnes procedūras.
2. Turto ir teisių perleidimą priežiūros institucija taiko, kai tenkinamos visos šios sąlygos:
1) visos tos pačios centrinės kredito unijos narės kredito unijos tenkina bent vieną iš šio įstatymo 74 straipsnio 1 dalyje nurodytų sąlygų ir, priežiūros institucijos nuomone, nėra pagrindo tikėtis, kad kitomis šioms kredito unijoms taikomomis privataus sektoriaus priemonėmis, įskaitant sprendimą, priimamą pagal Centrinių kredito unijų įstatymo 27 straipsnio 1 dalį, arba priežiūros veiksmais per pagrįstą laikotarpį būtų išvengta kredito unijų nemokumo, o šių kredito unijų centrinė kredito unija tenkina Finansinio tvarumo įstatymo 42 straipsnio 2 dalies 1 ir 2 punktuose nurodytas sąlygas ir pertvarkymo veiksmų centrinei kredito unijai taikymas nėra būtinas vienam ar daugiau Finansinio tvarumo įstatymo 40 straipsnyje nurodytų pertvarkymo tikslų pasiekti Finansinio tvarumo įstatymo 42 straipsnio 2 dalies 3 punkte nustatytu mastu;
2) turto ir teisių perleidimas yra būtinas siekiant išvengti didelių ekonomikos sutrikimų ar sumažinti kredito unijos turto vertės sumažėjimą, o kredito unijos likvidavimas dėl bankroto netaikant turto ir teisių perleidimo neleistų pasiekti vieno ar visų šių tikslų tokiu pačiu mastu;
3) užtikrinama, kad nuostoliai tenka kredito unijos pajininkams ir kreditoriams, kurių reikalavimai tenkinami šio įstatymo 77 straipsnio 5 dalyje nurodyta penktąja eile;
4) atrinktas įsigyjantis asmuo;
5) kai kredito unijos turto ir teisių perleidimas finansuojamas iš Indėlių draudimo fondo lėšų, toks finansavimas yra finansiškai naudingas Indėlių draudimo fondui, kaip tai nustatyta šio įstatymo 84 straipsnyje.
3. Nepažeidžiant šio straipsnio 4 dalies nuostatų, perleidžiamas gali būti visas kredito unijos turtas ar jo dalis, visos teisės (turtinės ir neturtinės) ar jų dalis, visi įsipareigojimai ar jų dalis, tačiau visais atvejais:
1) perleidžiami kredito unijos apdraustieji indėliai;
2) neperleidžiami kredito unijos įsipareigojimai kreditoriams, kurių reikalavimai tenkinami šio įstatymo 77 straipsnio 5 dalyje nurodyta penktąja eile.
4. Perleidžiant kredito unijos turtą ir teises turi būti užtikrinta, kad kredito unija turės pakankamai turto kredito unijos bankroto proceso administravimo išlaidoms apmokėti.
5. Taikant turto ir teisių perleidimą, kredito unijos pajininkai ir kreditoriai neturi patirti didesnių nuostolių negu nuostoliai, kurių būtų patirta, jeigu kredito unija būtų likviduojama dėl bankroto netaikant turto ir teisių perleidimo.
6. Jeigu priežiūros institucija siūlo perleisti ne tik apdraustuosius indėlius, bet ir kitus kredito unijos įsipareigojimus ir šiam tikslui reikalinga valstybės pagalba, priežiūros institucija gali priimti sprendimą taikyti turto ir teisių perleidimą tik gavusi Vyriausybės sprendimą suteikti valstybės pagalbą kredito unijos turto ir teisių perleidimui finansuoti.
7. Priežiūros institucijos pagrįstų išlaidų, faktiškai patirtų vykdant turto ir teisių perleidimą, susigrąžinimui, kredito unijos kontrolei, turto ir teisių perleidimo procedūrai, įsigyjančio asmens interesų apsaugai mutatis mutandis taikomos atitinkamai Finansinio tvarumo įstatymo 42 straipsnio 12 dalies 1 ir 2 punktų, 45 straipsnio, 61 straipsnio 2, 4, 5, 6 dalių ir 64 straipsnio nuostatos tiek, kiek šiame skirsnyje nenustatyta kitaip.
8. Įsigyjančio asmens atrankai mutatis mutandis taikomos Finansinio tvarumo įstatymo 63 straipsnio nuostatos. Mutatis mutandis taikant Finansinio tvarumo įstatymo 63 straipsnio 6 dalies nuostatas, vadovaujamasi turto ir teisių perleidimo tikslais, nurodytais šio straipsnio 2 dalies 2 punkte.
9. Priežiūros institucijos įsigyjančiam asmeniui taikomam reikalavimui teikti paslaugas ir leisti naudotis infrastruktūra mutatis mutandis taikomos Finansinio tvarumo įstatymo 47 straipsnio nuostatos. Priežiūros institucija taip pat turi teisę įpareigoti centrinę kredito uniją, įskaitant atvejus, kai jai yra iškelta bankroto byla, teikti visas būtinas paslaugas ar leisti naudotis visa reikiama savo infrastruktūra, kad įsigyjantis asmuo galėtų veiksmingai valdyti jam perleistų jos narių kredito unijų turtą, teises ir įsipareigojimus.
>>> 10. Taikant turto ir teisių perleidimą, priežiūros institucija turi teisę mutatis mutandis naudotis Finansinio tvarumo įstatymo 46 straipsnio 1 dalies 1, 2, 4, 12, 14, 17, 18, 19, 20 ir 21 punktuose, 3 dalyje, 51 ir 52 straipsniuose nurodytomis teisėmis ir turi šio įstatymo [[53 straipsnyje]] nustatytas garantijas, o kredito unijos darbuotojams ir sutarties šalims mutatis mutandis taikomos Finansinio tvarumo įstatymo 46 straipsnio 4 dalies nuostatos.
11. Taikant turto ir teisių perleidimą, priežiūros institucijai netaikomi šie reikalavimai:
1) gauti kitų institucijų ar asmenų, įskaitant kredito unijos pajininkus arba kreditorius, leidimą arba sutikimą, išskyrus Bankų įstatymo 77^1 straipsnyje nurodytą sutikimą;
2) pranešti kitiems asmenims, paskelbti pranešimą ar kitai institucijai pateikti dokumentą arba jį užregistruoti prieš atliekant turto ir teisių perleidimą, išskyrus šio įstatymo 82 straipsnyje nurodytą atvejį ir valstybės pagalbą reglamentuojančiuose teisės aktuose nustatytus pranešimo reikalavimus;
3) jokie kiti teisės aktuose ar sutartyse nustatyti apribojimai arba reikalavimai gauti sutikimą, susiję su konkrečių finansinių priemonių, teisių, turto ar įsipareigojimų perleidimu.
12. Priežiūros institucijos sprendimas dėl turto ir teisių perleidimo gali būti skundžiamas Lietuvos banko įstatymo 43^5 straipsnyje nustatyta tvarka. Finansinio tvarumo įstatymo 101 straipsnio 3–7 dalių nuostatos priežiūros institucijos sprendimo dėl turto ir teisių perleidimo apskundimui taikomos mutatis mutandis. Šiame skirsnyje nustatyta tvarka priimti tarpiniai sprendimai ar atlikti veiksmai (neveikimas) neskundžiami.
13. Rengiant, planuojant ir taikant turto ir teisių perleidimą, priežiūros, pertvarkymo institucijos ir už makroprudencinės politikos įgyvendinimą atsakinga institucija, Finansų ministerija, Vyriausybės paskirtas juridinis asmuo, įgyvendinantis valstybės politiką indėlių ir įsipareigojimų investuotojams draudimo srityje, laikinasis administratorius ir Finansinio tvarumo įstatymo nustatyta tvarka paskirtas specialusis valdytojas, jei jie buvo paskirti, ir kredito unija bendradarbiauja tarpusavyje, o kredito unijų vadovai teikia visą reikalingą pagalbą, kad būtų pasiekti šio straipsnio 2 dalies 2 punkte nurodyti turto ir teisių perleidimo tikslai.

Cited law (Lietuvos Respublikos kredito unijų įstatymas), 53 straipsnis today:
53 straipsnis. Neteko galios nuo 2023-01-01
¶1 Straipsnio naikinimas:
¶2 AŠTUNTASIS SKIRSNIS
¶3 KREDITO UNIJŲ PRIEŽIŪRA

### 47bc0f685e7f
Tool says: the cited place of the same law has been repealed.
Details: „53 straipsnyje“ → Lietuvos Respublikos kredito unijų įstatymas 53
Reference: „53 straipsnyje“ at 78 str. 10 d.

---

## Lietuvos Respublikos bankų įstatymas
Citing article, whole:
24 straipsnis. Banko kvalifikuotoji įstatinio kapitalo ir (arba) balsavimo teisių dalis
1. Asmuo arba kartu veikiantys asmenys (toliau – įsigyjantis asmuo), nusprendę įsigyti banko kvalifikuotąją įstatinio kapitalo ir (arba) balsavimo teisių dalį arba ją padidinti tiek, kad turima banko įstatinio kapitalo ir (arba) balsavimo teisių dalis pasiektų arba viršytų 20 procentų, 30 procentų ar 50 procentų, arba tiek, kad bankas taptų kontroliuojamas (toliau – siūlomas įsigijimas), privalo apie tai raštu pranešti priežiūros institucijai ir nurodyti ketinamos įsigyti banko kvalifikuotosios įstatinio kapitalo ir (arba) balsavimo teisių dalies dydį, taip pat pateikti dokumentus ir duomenis, nustatytus šio Įstatymo 25 straipsnio 2 dalyje nurodytame sąraše. Reikalavimo gauti priežiūros institucijos sprendimą neprieštarauti siūlomam įsigijimui nesilaikymas nedaro sandorio negaliojančio, tačiau dėl šio reikalavimo nesilaikymo atsiranda šio straipsnio 4 dalyje ir šio Įstatymo 72 ir 73 straipsniuose nustatytos pasekmės.
2. Asmuo, nusprendęs perleisti banko kvalifikuotąją įstatinio kapitalo ir (arba) balsavimo teisių dalį arba ją sumažinti tiek, kad turima banko įstatinio kapitalo ir (arba) balsavimo teisių dalis sudarytų mažiau kaip 20 procentų, 30 procentų ar 50 procentų, arba tiek, kad bankas nustotų būti jo kontroliuojamas, privalo apie tai raštu pranešti priežiūros institucijai ir nurodyti ketinamos perleisti ar sumažinti banko kvalifikuotosios įstatinio kapitalo ir (arba) balsavimo teisių dalies dydį.
3. Šiame straipsnyje ir šio Įstatymo 23 straipsnyje nurodytais tikslais nustatant kvalifikuotąją įstatinio kapitalo ir (arba) balsavimo teisių dalį, atsižvelgiama į Vertybinių popierių įstatyme nustatytą pareigą pranešti apie akcijų paketo įsigijimą ar jo netekimą ir asmens turimų balsų skaičiavimo tvarką. Be to, nustatant banko kvalifikuotąją įstatinio kapitalo ir (arba) balsavimo teisių dalį, neatsižvelgiama į balsavimo teises ar akcijas, kurias finansų maklerio įmonės ar kredito įstaigos gali turėti po teiktos finansinių priemonių pasirašymo ir (arba) platinimo įsipareigojant jas išplatinti paslaugos, jei šiomis teisėmis nesinaudojama ar jos kitaip nenaudojamos siekiant kištis į emitento valdymą ir jei jos perleidžiamos per vienus metus po įsigijimo.
>>> 4. Jei banko kvalifikuotoji įstatinio kapitalo ir (arba) balsavimo teisių dalis įsigyta ar padidinta apie tai nepranešus priežiūros institucijai pagal šio straipsnio 1 dalį arba nepasibaigus šio Įstatymo 25 straipsnio 4 dalyje nustatytam terminui (išskyrus atvejį, kai nepasibaigus šio Įstatymo 25 straipsnio 4 dalyje nustatytam terminui gautas priežiūros institucijos sprendimas neprieštarauti siūlomam įsigijimui), arba esant priežiūros institucijos prieštaravimui siūlomam įsigijimui, taip pat priežiūros institucijai pritaikius šio Įstatymo 72 straipsnio 1 dalies 7 punkte nustatytą poveikio priemonę, visa įsigyjančio asmens turima banko įstatinio kapitalo ir (arba) balsavimo teisių dalis banko visuotiniame akcininkų susirinkime praranda balsavimo teisę. Balsavimo teisė vėl įgyjama tą dieną, kurią yra gaunamas priežiūros institucijos sprendimas neprieštarauti siūlomam įsigijimui arba jei priežiūros institucija nepareiškia prieštaravimo siūlomam įsigijimui, arba kai šio Įstatymo 72 straipsnio 1 dalies 7 punkte nustatyta poveikio priemonė nustoja galioti šio Įstatymo [[72 straipsnio 11 dalyje]] nustatyta tvarka.

Cited law (Lietuvos Respublikos bankų įstatymas), 72 straipsnis today:
72 straipsnis. Poveikio priemonės
1. Priežiūros institucija taiko asmenims šias poveikio priemones:
1) viešai paskelbia apie šio Įstatymo ir kitų teisės aktų, kurių laikymosi priežiūra priskirta priežiūros institucijos kompetencijai, pažeidimą ir jį padariusį asmenį;
2) įspėja dėl šio Įstatymo ir kitų teisės aktų, kurių laikymosi priežiūra priskirta priežiūros institucijos kompetencijai, pažeidimo ir nurodo per nustatytą terminą nutra […]
3) skiria šio Įstatymo nustatytas baudas;
3^1) skiria šio Įstatymo nustatytas periodines baudas. Periodinių baudų taikymas neriboja priežiūros institucijos teisės už tą patį pažeidimą ir (arba) privalomų nurodymų […]
4) laikinai nušalina banko stebėtojų tarybos narį (narius), banko valdybos narį (narius), banko administracijos vadovą (vadovus), užsienio banko filialo vadovą (vadovus)  […]
5) panaikina licencijos teikti vieną ar kelias finansines paslaugas galiojimą;
6) laikinai ar visam laikui uždraudžia vieno ar kelių banko filialų ar kitų banko ar užsienio banko filialo padalinių veiklą. Priežiūros institucijai priėmus sprendimą la […]
7) laikinai, kol yra pagrindas, sustabdo (apriboja) banko akcininko balsavimo teisę;
8) paskiria laikinąjį administratorių;
9) paskelbia banko ar užsienio banko filialo veiklos apribojimą (moratoriumą);
10) laikinai apriboja teisę disponuoti lėšomis, esančiomis sąskaitose Lietuvos banke bei kitose kredito, mokėjimo ir elektroninių pinigų įstaigose, ir kitu turtu;
11) atšaukia išduotą licenciją ar laikinai sustabdo jos galiojimą tol, kol tam yra pagrindas. Išnykus licencijos galiojimo sustabdymo pagrindui, priežiūros institucija ne […]
2. Priežiūros institucija užsienio banko atstovybei taiko šias poveikio priemones:
1) įspėja atstovybę dėl šio Įstatymo ir kitų teisės aktų, kurių laikymosi priežiūra priskirta priežiūros institucijos kompetencijai, pažeidimo;
2) uždraudžia atstovybės veiklą Lietuvos Respublikoje. Pritaikius šią poveikio priemonę, nedelsiant turi būti priimamas sprendimas nutraukti atstovybės veiklą.
3. Europos Sąjungos valstybėje narėje licencijuotam užsienio bankui, teikiančiam finansines paslaugas Lietuvos Respublikoje neįsteigus filialo ar per Lietuvos Respublikoj […]
1) įspėja dėl šio Įstatymo ir kitų teisės aktų, reglamentuojančių finansų rinką, pažeidimo;
2) užsienio banko filialui laikinai apriboja teisę disponuoti lėšomis, esančiomis sąskaitose Lietuvos banke bei kitose kredito, mokėjimo ir elektroninių pinigų įstaigose, […]
3) laikinai ar visam laikui uždraudžia teikti finansines paslaugas Lietuvos Respublikoje;
4) skiria šio Įstatymo nustatytas baudas;
5) skiria šio Įstatymo nustatytas periodines baudas. Periodinių baudų taikymas neriboja priežiūros institucijos teisės už tą patį pažeidimą ir (arba) privalomų nurodymų n […]
4. Priežiūros institucija turi priimti sprendimą taikyti šio straipsnio 3 dalies 2, 3 punktuose nurodytas poveikio priemones Europos Sąjungos valstybėje narėje licencijuo […]
4^1. Poveikio priemonės turi būti veiksmingos, proporcingos ir atgrasančios.
4^2. Kai bankui taikomos šio straipsnio 1 dalyje nurodytos poveikio priemonės, priežiūros institucija turi teisę už šio Įstatymo, Reglamento (ES) Nr. 575/2013, jų įgyvend […]
5. Priežiūros institucija finansų kontroliuojančiosioms bendrovėms, mišrios veiklos finansų kontroliuojančiosioms įmonėms ir mišrią veiklą vykdančioms kontroliuojančiosio […]
6. Bylose, kuriose nagrinėjami skundai (prašymai) dėl Lietuvos banko sprendimo taikyti šio straipsnio 1 dalies 8–11 punktuose ir 3 dalies 2 ir 3 punktuose nustatytas pove […]
7. Teismas, išnagrinėjęs skundą (prašymą) dėl Lietuvos banko sprendimo taikyti šio straipsnio 1 dalies 8–11 punktuose ir 3 dalies 2 ir 3 punktuose nustatytas poveikio pri […]

### ef4de027b80d
Tool says: the cited place does not exist in the same law.
Details: „72 straipsnio 11 dalyje“ → Lietuvos Respublikos bankų įstatymas 72 str. 11 d.
Reference: „72 straipsnio 11 dalyje“ at 24 str. 4 d.

---

## Lietuvos Respublikos gyventojų ir būstų 2001 metų visuotinio surašymo įstatymas
Citing article, whole:
9 straipsnis. Atsakomybė už duomenų nepateikimą ar melagingų duomenų pateikimą
>>> ¶1 Surašymo metu atsisakiusieji pateikti savo asmens duomenis ar duomenis apie būstą arba pateikusieji melagingus duomenis atsako pagal Administracinių teisės pažeidimų kodekso [[173^2 straipsnį]].

### 66291df29ccf
Tool says: a law that is no longer in force is cited.
Details: „173^2 straipsnį“ → Lietuvos Respublikos administracinių teisės pažeidimų kodeksas administracinių teisės pažeidimų kodekso
Reference: „173^2 straipsnį“ at 9 str. 1 d.
Register: the cited law is not in force since 2017-01-01.

---

## Lietuvos Respublikos kompensacijų už valstybės išperkamą nekilnojamąjį turtą dydžio, šaltinių, mokėjimo terminų bei tvarkos, taip pat valstybės garantijų ir len
Citing article, whole:
5 straipsnis. Atlyginimas už valstybės išperkamus gyvenamuosius namus, jų dalis, butus, ūkinės-komercinės paskirties pastatus ir jų priklausinius
>>> ¶1 Atlyginant už valstybės išperkamus gyvenamuosius namus, jų dalis, butus, ūkinės-komercinės paskirties pastatus ir jų priklausinius, perduodamo neatlygintinai turto, mokamų pinigų suma, įskaitomos piniginės prievolės valstybei dydis yra apskaičiuojami pagal išperkamo turto rinkos vertę, nustatytą pagal Turto ir verslo vertinimo pagrindų įstatymą.

### 0e72a9080053
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2026-05-01: Lietuvos Respublikos turto ir verslo vertinimo pagrindų įstatymas
Register: the cited law is not in force since 2026-05-01.

---

## Lietuvos Respublikos vidaus tarnybos statuto patvirtinimo įstatymas
Citing article, whole:
43 straipsnis. Tarnybinių nuobaudų išnykimas
1. Pareigūnas laikomas nebaustu tarnybine nuobauda nuo tarnybinės nuobaudos paskyrimo dienos praėjus vieniems metams.
>>> 2. Tarnybinė nuobauda gali būti panaikinta ją paskyrusio asmens motyvuotu sprendimu anksčiau, negu sueis šio straipsnio [[1 dalyje]] nustatytas terminas, tačiau ne anksčiau negu po 6 mėnesių nuo jos paskyrimo dienos.

Cited place: in the same article, shown above.

OLDER EDITION (2016-01-01) of the cited article:
43 straipsnis. Darbo užmokestis
1. Pareigūnų darbo užmokestį sudaro:
1) pareiginė alga;
2) priedas už laipsnį;
3) priedas už tarnybos Lietuvos valstybei stažą;
4) priemokos;
5) apmokėjimas už darbą poilsio ir švenčių dienomis, nakties ir viršvalandinį darbą ir budėjimą.
2. Pareigūnui už dalyvavimą Europos Sąjungos, tarptautinių organizacijų, užsienio valstybių finansuojamuose paramos teikimo arba Lietuvos vystomojo bendradarbiavimo ir paramos demokratijai projektuose, kuriuose vykdoma su valstybės arba savivaldybės institucijos ar įstaigos misija ir tikslais susijusi veikla, iš Europos Sąjungos, tarptautinių organizacijų, užsienio valstybių lėšų pagal paramos teikimo projektų sutartyse nustatytas sąlygas ir įkainius gali būti mokamos vienkartinės ar periodinės išmokos, kurios nėra įskaičiuojamos į šio straipsnio 1 dalyje nurodytą pareigūno darbo užmokestį. Už laiką, kurį pareigūnas dalyvauja šioje dalyje nurodytuose paramos teikimo projektuose ir už kurį gauna išmokas iš Europos Sąjungos, tarptautinių organizacijų, užsienio valstybių lėšų, skirtų tiems projektams įgyvendinti, darbo užmokestis iš vidaus reikalų įstaigos lėšų pareigūnui nemokamas.

Cited law (where the old text stands now), 54 straipsnis today:
54 straipsnis. Darbo užmokestis ir pareigūnų darbo apmokėjimo sistema
1. Pareigūnų darbo užmokestį sudaro:
1) pareiginė alga;
2) priedas už tarnybos Lietuvos valstybei stažą (centrinės statutinės įstaigos vadovui šis priedas neskiriamas);
3) priemokos;
4) mokėjimas už darbą poilsio ir švenčių dienomis, nakties ir viršvalandinį darbą ir budėjimą.
2. Pareigūnams už dalyvavimą statutinės įstaigos, kurioje jie eina pareigas, ar tos pačios statutinių įstaigų sistemos statutinės įstaigos įgyvendinamuose su statutinės įstaigos tikslais ir uždaviniais susijusiuose Europos Sąjungos, tarptautinių organizacijų, užsienio valstybių, Lietuvos arba Lietuvos ir šioje dalyje nurodytų organizacijų bei užsienio valstybių bendrai finansuojamuose paramos teikimo ir (arba) Lietuvos vystomojo bendradarbiavimo projektuose ar veikloje, kuri atliekama pagal statutinės įstaigos sudarytas bendradarbiavimo sutartis su tarptautinėmis ar pagal Europos Sąjungos teisės aktus įsteigtomis institucijomis (toliau – veikla pagal bendradarbiavimo sutartis), mokamas atlyginimas iš Europos Sąjungos, tarptautinių organizacijų, užsienio valstybių lėšų pagal šių projektų sutartyse ar bendradarbiavimo sutartyse nustatytas sąlygas ir įkainius. Kai šios sąlygos ir įkainiai nėra nustatyti, atlyginimo už dalyvavimą šioje dalyje nurodytuose projektuose ar veikloje pagal bendradarbiavimo sutartis sąlygas ir įkainius nustato statutinės įstaigos vadovas, neviršydamas įgyvendinamam projektui ar veiklai pagal bendradarbiavimo sutartis nustatyto biudžeto. Už laiką, kurį pareigūnas dalyvauja šioje dalyje nurodytuose projektuose ar veikloje pagal bendradarbiavimo sutartis ir gauna šioje dalyje numatytą atlyginimą, šio straipsnio 1 dalyje nustatytas darbo užmokestis iš statutinės įstaigos lėšų jam nemokamas.
3. Nustatant pareigūnų darbo užmokestį vadovaujamasi centrinėje statutinėje įstaigoje ir jai pavaldžiose statutinėse įstaigose tarnaujančių pareigūnų darbo apmokėjimo sistema (toliau – pareigūnų darbo apmokėjimo sistema), kuri nustatoma šakos kolektyvinėje sutartyje. Jeigu šakos kolektyvinės sutarties nėra, pareigūnų darbo apmokėjimo sistemą nustato centrinės statutinės įstaigos vadovas. Pareigūnų darbo apmokėjimo sistemoje, vadovaujantis Statuto nuostatomis ir šio straipsnio 4 dalyje nurodytomis pareigūnų darbo apmokėjimo sistemos gairėmis, nustatomi didžiausi pareiginės algos koeficientų dydžiai, pareiginės algos koeficientų intervalai konkrečioms pareigybėms (išskyrus centrinės statutinės įstaigos vadovo pareigybę), neviršijant pareigūnų darbo apmokėjimo sistemos gairėse nustatytų didžiausių pareiginės algos koeficientų konkrečioms pareigybių grupėms, detalizuojami priemokų dydžiai ir priemokų skyrimo tvarka bei kiti su pareigūnų darbo apmokėjimu susiję klausimai. Pareigūnų darbo apmokėjimo sistemoje nustatant pareiginės algos koeficientą atsižvelgiama į pareigūno tarnybos patirtį (tarnybos stažą). Prieš centrinės statutinės įstaigos vadovui nustatant ar keičiant pareigūnų darbo apmokėjimo sistemą, turi būti Darbo kodekso nustatyta tvarka atliktos informavimo ir konsultavimosi procedūros.
4. Pareigūnų darbo apmokėjimo sistemos gaires, suderinęs su teisingumo ir finansų ministrais, tvirtina vidaus reikalų ministras. Pareigūnų darbo apmokėjimo sistemos gairėse nustatomi Statuto priede nurodytų pareigybių grupių pareiginės algos koeficientų, viršijančių Statuto priede nustatytą mažiausią pareiginės algos koeficientą, dydžio nustatymo kriterijai (tarnybos patirtis, veiklos sudėtingumas, atsakomybės lygis, kvalifikacijos, papildomų įgūdžių ar žinių, svarbių einamoms pareigoms, turėjimas ir pan.), taip pat nustatomi didžiausi pareiginės algos koeficientų dydžiai ir pareiginės algos koeficientų intervalai Statuto priede nurodytoms pareigybių grupėms, detalizuojami centrinių statutinių įstaigų vadovų pareiginės algos koeficientų intervalai, atsižvelgiant į centrinės statutinės įstaigos dydį, veiklos pobūdį, santykį su pavaldžiais ir nepavaldžiais subjektais, veiklos ir sprendimų galiojimo ribas, vadovaujantis Vyriausybės patvirtintais valstybės ir savivaldybių institucijų ir įstaigų vertinimo kriterijų įverčiais, taip pat nustatomi priemokų skyrimo pagrindai ir priemokų dydžiai, pareigūnų turimų laipsnių įtaka pareiginei algai.
5. Pagrindiniai pareigūnų darbo apmokėjimo sistemos principai:
1) aiškumo principas, kuris reiškia, kad pareigūnų darbo apmokėjimo sistemoje nustatytos taisyklės ir kriterijai turi būti logiški, nuoseklūs, glausti, suprantami, tikslūs, aiškūs ir nedviprasmiški;
2) finansinės drausmės principas, kuris reiškia, kad pareigūnų darbo apmokėjimo sistema turi būti įgyvendinama atsižvelgiant į skiriamus valstybės biudžeto asignavimus;
3) teisingumo principas, kuris reiškia, kad nustatant pareigūnui darbo užmokestį vertinami pareigūnų darbo apmokėjimo sistemos gairėse nustatyti pareiginės algos koeficientų dydžio nustatymo kriterijai bei pareigūno tarnybinės veiklos rezultatai siekiant, kad už tokį pat ar lygiavertį (vienodą vertę sukuriantį) darbą būtų nustatomas vienodas darbo užmokestis;
4) individualaus konkurencingumo principas, kuris reiškia, kad tos pačios pareigybių grupės pareigūnų pareiginės algos koeficientai diferencijuojami atsižvelgiant į pareigūnų darbo apmokėjimo sistemos gairėse nustatytus pareiginės algos koeficientų dydžio nustatymo kriterijus;
5) skaidrumo principas, kuris reiškia, kad turi būti aiškūs darbo apmokėjimo sistema siekiami tikslai, žinomi konsultavimosi procedūroje dalyvaujantys subjektai;
6) nediskriminavimo principas, kuris reiškia, kad pareigūnų darbo užmokestis nustatomas nediskriminuojant dėl pareigūno lyties, rasės, tautybės, kalbos, kilmės, socialinės padėties, tikėjimo, amžiaus, įsitikinimų ar pažiūrų, lytinės orientacijos, etninės priklausomybės, religijos ir kitų tapatybės bruožų.

### 18e762426f3f
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „1 dalyje“ veda į  vidaus tarnybos statuto patvirtinimo įstatymas 43 str. 1 d., bet tekstas, kuris ten buvo 2016-01-01 redakcijoje, dabar yra 54 str. 1 d.
Reference: „1 dalyje“ at 43 str. 2 d.

---

## Lietuvos Respublikos valstybinio socialinio draudimo fondo biudžeto 2013 metų rodiklių patvirtinimo įstatymas
Citing article, whole:
5 straipsnis. Lėšos Lietuvos Respublikos užimtumo rėmimo įstatymo nustatytoms užimtumo rėmimo priemonėms įgyvendinti ir darbo rinkos paslaugoms teikti, užimtumo rėmimo politiką įgyvendinančioms įstaigoms išlaikyti
>>> 1. Lietuvos Respublikos užimtumo rėmimo įstatymo nustatytoms užimtumo rėmimo priemonėms įgyvendinti ir darbo rinkos paslaugoms teikti 2013 metais skirti 99 283 tūkst. litų nedarbo socialinio draudimo lėšų.
2. Užimtumo rėmimo politiką įgyvendinančioms įstaigoms išlaikyti 2013 metais skirti 68 400 tūkst. litų.

### ad19042ff07a
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2017-07-01: Lietuvos Respublikos užimtumo rėmimo įstatymas
Register: the cited law is not in force since 2017-07-01.

---

## Lietuvos Respublikos atliekų tvarkymo įstatymas
Citing article, whole:
34^6 straipsnis. Individualus eksploatuoti netinkamų transporto priemonių tvarkymo organizavimas
1. Vykdydami šio Įstatymo 34^4 straipsnio 1 dalies 2, 3 ir 7 punktuose nustatytas pareigas, aplinkos ministro nustatyta tvarka užsiregistravę transporto priemonių gamintojai ir (ar) importuotojai, individualiai organizuojantys eksploatuoti netinkamų transporto priemonių, susikaupusių naudojant jų tiektas Lietuvos Respublikos vidaus rinkai verslo tikslais transporto priemones, tvarkymą:
1) privalo su eksploatuoti netinkamų transporto priemonių surinkėjais sudaryti sutartis dėl eksploatuoti netinkamų transporto priemonių surinkimo ir vežimo. Sutartyse turi būti numatyta apmokėjimo už eksploatuoti netinkamų transporto priemonių surinkimą ir vežimą tvarka, šalių teisės, pareigos ir atsakomybė už sutartinių įsipareigojimų nevykdymą, sutartinių įsipareigojimų vykdymo kontrolės tvarka, pretenzijų pateikimo, nagrinėjimo ir ginčų sprendimo tvarka, sutarties galiojimo terminas, jos keitimo ar nutraukimo sąlygos ir tvarka;
2) privalo su visais eksploatuoti netinkamų transporto priemonių tvarkytojais, vykdančiais eksploatuoti netinkamų transporto priemonių išardymą, sulaužymą, sukarpymą ar kitokį susmulkinimą, smulkinimo atliekų paruošimą naudoti ir (ar) šalinti, išardytų dalių paruošimą pakartotinai naudoti, sudaryti sutartis dėl išmontuotų iš eksploatuoti netinkamų transporto priemonių neigiamą rinkos vertę turinčių atliekų ir (ar) rinkos vertės neturinčių atliekų tvarkymo organizavimo proporcingai transporto priemonių gamintojo ir (ar) importuotojo užimamai rinkos daliai, kuri aplinkos ministro nustatyta tvarka apskaičiuojama pagal transporto priemonių gamintojo ir (ar) importuotojo deklaruotą ataskaitiniu laikotarpiu tiektą Lietuvos Respublikos vidaus rinkai verslo tikslais transporto priemonių kiekį (vienetais). Sutartyse turi būti numatyta išmontuotų iš eksploatuoti netinkamų transporto priemonių neigiamą rinkos vertę turinčių ir (ar) rinkos vertės neturinčių atliekų tvarkymo organizavimo tvarka, sutarties šalių teisės, pareigos ir atsakomybė už nevykdymą sutartinių įsipareigojimų, tai yra transporto priemonių gamintojui ir (ar) importuotojui proporcingai jo užimamai rinkos daliai organizuoti išmontuotų iš eksploatuoti netinkamų transporto priemonių neigiamą rinkos vertę turinčių ir (ar) rinkos vertės neturinčių atliekų tvarkymą ir eksploatuoti netinkamų transporto priemonių tvarkytojui, vykdančiam eksploatuoti netinkamų transporto priemonių išardymą, sulaužymą, sukarpymą ar kitokį susmulkinimą ir smulkinimo atliekų paruošimą naudoti ir (ar) šalinti, išardytų dalių paruošimą pakartotinai naudoti, sudaryti išmontuotų iš eksploatuoti netinkamų transporto priemonių neigiamą rinkos vertę turinčių ir (ar) rinkos vertės neturinčių atliekų vežimo sąlygas, teikti transporto priemonių gamintojui ir (ar) importuotojui informaciją apie išmontuotų iš eksploatuoti netinkamų transporto priemonių teigiamą rinkos vertę turinčių, neigiamą rinkos vertę turinčių ir rinkos vertės neturinčių atliekų sutvarkymą ir paruoštas pakartotinai naudoti dalis ir (ar) medžiagas, sutartinių įsipareigojimų vykdymo kontrolės tvarka, pretenzijų pateikimo, nagrinėjimo ir ginčų sprendimo tvarka, sutarties galiojimo terminas, jos keitimo ar nutraukimo sąlygos ir tvarka;
3) privalo sudaryti sutartis dėl išmontuotų iš eksploatuoti netinkamų transporto priemonių neigiamą rinkos vertę turinčių ir (ar) rinkos vertės neturinčių atliekų vežimo ir apdorojimo su tokių atliekų tvarkytojais ir (ar) eksportuotojais, kurie gali patvirtinti, kad iš tų atliekų pagamintas produktas, kaip nustatyta šio Įstatymo 34^31 straipsnio 4 dalies 2 punkte. Sutartyse turi būti numatyta apmokėjimo už išmontuotų iš eksploatuoti netinkamų transporto priemonių neigiamą rinkos vertę turinčių ir (ar) rinkos vertės neturinčių atliekų vežimą ir apdorojimą tvarka, šių atliekų sutvarkymą patvirtinančios informacijos teikimo eksploatuoti netinkamų transporto priemonių tvarkytojams, vykdantiems eksploatuoti netinkamų transporto priemonių išardymą, sulaužymą, sukarpymą ar kitokį susmulkinimą, smulkinimo atliekų paruošimą naudoti ir (ar) šalinti, išardytų dalių paruošimą pakartotinai naudoti, tvarka, šalių teisės, pareigos ir atsakomybė už sutartinių įsipareigojimų nevykdymą, sutartinių įsipareigojimų vykdymo kontrolės tvarka, pretenzijų pateikimo, nagrinėjimo ir ginčų sprendimo tvarka, sutarties galiojimo terminas, jos keitimo ar nutraukimo sąlygos ir tvarka;
4) gali su eksploatuoti netinkamų transporto priemonių eksportuotojais sudaryti sutartis dėl surinktų eksploatuoti netinkamų transporto priemonių tvarkymo. Sutartyse turi būti numatyta apmokėjimo už eksploatuoti netinkamų transporto priemonių surinkimą, vežimą, apdorojimą tvarka, šalių teisės, pareigos ir atsakomybė už sutartinių įsipareigojimų nevykdymą, sutartinių įsipareigojimų vykdymo kontrolės tvarka, pretenzijų pateikimo, nagrinėjimo ir ginčų sprendimo tvarka, sutarties galiojimo terminas, jos keitimo ar nutraukimo sąlygos ir tvarka;
5) turi aplinkos ministro nustatyta tvarka kiekvienais metais pateikti eksploatuoti netinkamų transporto priemonių tvarkymo organizavimo veiklos ataskaitą.
2. Individualiai eksploatuoti netinkamų transporto priemonių tvarkymą organizuojantys transporto priemonių gamintojai ir (ar) importuotojai šio straipsnio 1 dalies 1, 2 ir 4 punktuose nurodytas sutartis dėl eksploatuoti netinkamų transporto priemonių tvarkymo sudaro su atliekų tvarkytojais, kurie pagal šio Įstatymo 34^31 straipsnio 1 dalį turi teisę išrašyti eksploatuoti netinkamų transporto priemonių sutvarkymą įrodančius dokumentus.
3. Šio straipsnio 1 ir 2 dalių nuostatos netaikomos transporto priemones savoms reikmėms naudojantiems transporto priemonių gamintojams ir (ar) importuotojams. Tokie gamintojai ir (ar) importuotojai šio Įstatymo ir kitų teisės aktų, reglamentuojančių atliekų tvarkymą, nustatyta tvarka privalo savoms reikmėms naudotas eksploatuoti netinkamas transporto priemones tvarkyti patys arba perduoti šias atliekas tokių atliekų tvarkytojui.
AŠTUNTASIS^3 SKIRSNIS
ALYVOS ATLIEKŲ TVARKYMO YPATUMAI

### affa62476be1
Tool says: two units in force carry the same number.
Details: level: article; number(s) printed twice: 34^6

---

## Dėl Lietuvos Respublikos nekilnojamųjų kultūros vertybių apsaugos įstatymo įgyvendinimo
Citing article, whole:
10 straipsnis.
¶1 Nuo 1995 m. vasario 1 d. netenka galios:
1) Lietuvos Respublikos istorijos ir kultūros paminklų apsaugos ir naudojimo įstatymas (Žin., 1977, Nr. 36-470; 1984, Nr. 24-275; 1990, Nr. 23-563);
2) Lietuvos Respublikos Aukščiausiosios Tarybos nutarimas „Dėl Lietuvos Respublikos istorijos ir kultūros paminklų apsaugos ir naudojimo įstatymo įsigaliojimo tvarkos“ (Žin., 1977, Nr. 36-471);
>>> 3) Lietuvos Respublikos kultūros paveldo inspekcijos laikinasis įstatymas (Žin., 1990, Nr. 24-598);
4) Lietuvos Respublikos Aukščiausiosios Tarybos nutarimas „Dėl Lietuvos Respublikos kultūros paveldo inspekcijos laikinojo įstatymo įsigaliojimo“ (Žin., 1990, Nr. 23-566);
5) Lietuvos Respublikos Aukščiausiosios Tarybos nutarimas „Dėl Lietuvos Respublikos kultūros paveldo inspekcijos“ (Žin., 1990, Nr. 18-467, Nr. 23-566).
¶2 Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
¶3 RESPUBLIKOS PREZIDENTAS ALGIRDAS BRAZAUSKAS
¶4 Pakeitimai:
1.
¶5 Lietuvos Respublikos Seimas, Įstatymas
¶6 Lietuvos Respublikos įstatymo "Dėl Lietuvos Respublikos nekilnojamųjų kultūros vertybių apsaugos įstatymo įgyvendinimo" 9 straipsnio papildymo Įstatymas
2.
¶7 Lietuvos Respublikos Seimas, Įstatymas
¶8 Lietuvos Respublikos įstatymo "Dėl Lietuvos Respublikos nekilnojamųjų kultūros vertybių apsaugos įstatymo įgyvendinimo" 1 straipsnio pakeitimo ir 6 straipsnio pripažinimo netekusiu galios įstatymas

### 8ac658d7c9ed
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 1995-02-01: Lietuvos Respublikos Kultūros paveldo inspekcijos laikinasis įstatymas
Register: the cited law is not in force since 1995-02-01.
