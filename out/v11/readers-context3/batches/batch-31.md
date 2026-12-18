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

## Lietuvos Respublikos antstolių įstatymo įsigaliojimo ir įgyvendinimo įstatymas
Citing article, whole:
1 straipsnis. Antstolių įstatymo įsigaliojimas
1. Antstolių įstatymas įsigalioja nuo 2003 m. sausio 1 d., išskyrus 2 straipsnio 2 ir 3 dalis, 4, 5, 8, 9, 17, 18, 20, 26, 41, 42, 50 straipsnius. Šie straipsniai ir dalys įsigalioja nuo Antstolių įstatymo paskelbimo ir taikomi su Antstolių įstatymo įsigaliojimo ir įgyvendinimo įstatyme numatytomis išlygomis.
2. 2003 m. sausio 1 d. netenka galios:
>>> 1) Teismo antstolių įstatymas (Žin., 2000, Nr. 92-2846);
>>> 2) Teismo antstolių įstatymo įgyvendinimo įstatymas (Žin., 2000, Nr. 92-2847).

### aea8a6078bbe
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2003-01-01: Lietuvos Respublikos teismo antstolių įstatymas
Register: the cited law is not in force since 2003-01-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos teismo antstolių įstatymas; būsena – negalioja; priimtas 2000-10-10; įsigaliojo 2000-10-31; nebegalioja nuo 2003-01-01 (https://e-tar.lt/portal/lt/legalAct/TAR.E77AC46BAB57). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos antstolių įstatymo įsigaliojimo ir įgyvendinimo įstatymas

### 429c40c35aaf
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2003-01-01: Lietuvos Respublikos teismo antstolių įstatymas
Register: the cited law is not in force since 2003-01-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos teismo antstolių įstatymas; būsena – negalioja; priimtas 2000-10-10; įsigaliojo 2000-10-31; nebegalioja nuo 2003-01-01 (https://e-tar.lt/portal/lt/legalAct/TAR.E77AC46BAB57). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos antstolių įstatymo įsigaliojimo ir įgyvendinimo įstatymas

---

## Lietuvos Respublikos įstatymas dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos dešimties metų sukaktį
Citing article, whole:
8 straipsnis. Nusikaltimai, už kuriuos nuteistiems asmenims amnestija netaikoma
>>> ¶1 Amnestija netaikoma asmenims, nuteistiems už: genocidą pagal Įstatymą „Dėl atsakomybės už Lietuvos gyventojų genocidą“ (nuteistiems iki Baudžiamojo kodekso 71 straipsnio įsigaliojimo), itin pavojingus valstybinius nusikaltimus (Baudžiamojo kodekso 62–71 straipsniai); banditizmą (Baudžiamojo kodekso 75 straipsnis); masines riaušes (Baudžiamojo kodekso 78 straipsnis); neteisėto užsieniečių gabenimo per Lietuvos Respublikos valstybės sieną arba neteisėtai valstybės sieną perėjusių užsieniečių slėpimo ar gabenimo Lietuvos Respublikoje organizavimą (Baudžiamojo kodekso 82^1 straipsnio 3 dalis); susisiekimo kelių ir transporto priemonių sugadinimą (Baudžiamojo kodekso 85 straipsnio 2 ir 3 dalys); tyčinį nužudymą (Baudžiamojo kodekso 104 straipsnis); tyčinį nužudymą sunkinančiomis aplinkybėmis (Baudžiamojo kodekso 105 straipsnis); išžaginimą (Baudžiamojo kodekso 118 straipsnio 2 ir 4 dalys); įkaitų paėmimą (Baudžiamojo kodekso 131^1 straipsnio 2 dalis); prekybą žmonėmis (Baudžiamojo kodekso 131^3 straipsnis); kėsinimąsi į policininko ar policijos rėmėjo gyvybę (Baudžiamojo kodekso 203^1 straipsnis); nusikalstamą susivienijimą (Baudžiamojo kodekso 227^1 straipsnio 2 dalis); teroro aktą (Baudžiamojo kodekso 227^3 straipsnis); neteisėtą stipriai veikiančių ar nuodingųjų medžiagų gaminimą arba realizavimą (Baudžiamojo kodekso [[232 straipsnio 2 dalis]]); neteisėtą psichotropinių ar narkotinių medžiagų gaminimą, įsigijimą, laikymą, gabenimą, siuntimą, pardavimą ar kitokį platinimą (Baudžiamojo kodekso 232^1 straipsnio 4 ir 5 dalys); psichotropinių ar narkotinių medžiagų grobimą (Baudžiamojo kodekso 232^2 straipsnio 2 ir 3 dalys); lenkimą vartoti psichotropines ar narkotines medžiagas (Baudžiamojo kodekso 232^5 straipsnio 2 ir 3 dalys); radioaktyviųjų medžiagų grobimą (Baudžiamojo kodekso 234^2 straipsnis); nusikalstamų grupių ginklavimą (Baudžiamojo kodekso 234^4 straipsnis); orlaivio nuvarymą (Baudžiamojo kodekso 249^2 straipsnis); plėšimą (Baudžiamojo kodekso 272 straipsnio 2 ir 3 dalys); turto prievartavimą (Baudžiamojo kodekso 273 straipsnio 3 dalis); kyšio priėmimą (Baudžiamojo kodekso 282 straipsnio 3 dalis); kontrabandą (Baudžiamojo kodekso 312 straipsnio 3 dalis); karo nusikaltimus (Baudžiamojo kodekso 333–339 straipsniai).

### d2166a228ea9
Tool says: the reference is older than the law that has this title today.
Details: „232 straipsnio 2 dalis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas 232 str. 2 d.
Reference: „232 straipsnio 2 dalis“ at 8 str. 1 d.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos dešimties metų sukaktį

---

## Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymas
Citing article, long: the part in question whole, the rest shortened:
20 straipsnis. Atsinaujinančių išteklių naudojimo elektros energijai gaminti skatinimas
1. Gamintojų, įgijusių teisę į šio įstatymo 3 straipsnio 2 dalies 1 punkte numatytą skatinimo priemonę, elektros energijos gamyba naudojant atsinaujinančius išteklius, ta […]
2. Prekybą elektros energija vykdant elektros energijos biržoje, elektros energijos gamyba iš atsinaujinančių išteklių skatinama Vyriausybės nustatyta tvarka gamintojui s […]
1) aukcione laimėtą kainos priedą, kai kitos paros prekybos elektros energijos biržoje Lietuvos zonoje valandinės kainos ir aukcione laimėto kainos priedo suma yra mažesn […]
2) aukcione laimėto kainos priedo dalį, kuri apskaičiuojama kaip Valstybinės energetikos reguliavimo tarybos nustatytos didžiausiosios kainos ir kitos paros prekybos elek […]
2^1. Prekybą elektros energija vykdant pagal dvišales sutartis, elektros energijos gamyba iš atsinaujinančių išteklių skatinama Vyriausybės nustatyta tvarka gamintojui su […]
1) aukcione laimėtą kainos priedą, kai sutartyje nustatyta kaina yra lygi ar mažesnė už kitos paros prekybos elektros energijos biržoje Lietuvos zonoje valandinę kainą ir […]
2) aukcione laimėto kainos priedo dalį, kuri apskaičiuojama kaip Valstybinės energetikos reguliavimo tarybos nustatytos didžiausiosios kainos ir sutartyje nustatytos elek […]
3. Vyriausybės nustatyta tvarka gamintojui aukcione laimėtas kainos priedas nemokamas už laikotarpį, kurį kitos paros prekybos elektros energijos biržoje Lietuvos zonoje  […]
4. Teisė į kainos priedą įgyjama ir elektros energijos iš atsinaujinančių išteklių gamybos kiekis asmenims, išskyrus asmenis, savarankiškai arba per kitus asmenis siekiančius tapti gaminančiais vartotojais, asmenis, kurių elektrinės dalis nuosavybės teise ar kitais teisėtais pagrindais valdoma gaminančių vartotojų, ir asmenis, planuojančius vykdyti elektros energijos gamybos iš atsinaujinančių išteklių parodomuosius projektus, siekiant šio įstatymo 13 straipsnio 2 dalyje nurodyto elektros energijos gamybos kiekio, paskirstomas aukciono būdu. Aukcionuose turi teisę dalyvauti Lietuvos Respublikos ir kitos valstybės narės (kitų valstybių narių), jeigu yra sudarytas šio įstatymo 63^1 straipsnyje nurodytas susitarimas, fiziniai ir (ar) juridiniai asmenys ir (ar) kitos organizacijos ar jų padaliniai. Aukcionai turi būti suorganizuoti ne vėliau kaip per 180 kalendorinių dienų nuo informacijos apie planuojamą organizuoti aukcioną paskelbimo Valstybinės energetikos reguliavimo tarybos interneto svetainėje dienos. Aukcionuose turi teisę dalyvauti asmenys, atitinkantys šias sąlygas:
1) neturintys leidimo plėtoti elektros energijos gamybos pajėgumų, prijungimo sąlygų, kuriomis rezervuojama elektros tinklų galia ir pralaidumai, reikalingi statyti ar įrengti elektrinę planuojančio asmens elektrinės prijungimui, ir elektrinės prijungimo prie elektros tinklų paslaugų sutarties;
2) pasirašę Elektros energetikos įstatymo 22 straipsnio 8 dalyje nurodytą ketinimų protokolą ir pateikę Elektros energetikos įstatymo 21^1 straipsnio 1 dalyje nurodytą asmens prievolių įvykdymo užtikrinimą;
3) Valstybinei energetikos reguliavimo tarybai pateikę patvirtinimą, kad statys naujas elektrines ar įrengs anksčiau neeksploatuotas elektrines, kurių statybai ar įrengimui bus naudojama anksčiau neeksploatuota elektrotechninė įranga;
4) Valstybinei energetikos reguliavimo tarybai sumokėję aukciono dalyvio mokestį, nurodytą šio straipsnio 7 dalyje;
>>> 5) juridinis asmuo, kaip jis apibrėžtas Lietuvos Respublikos juridinių asmenų nemokumo įstatyme, nėra likviduojamas dėl bankroto;
6) asmuo, vadovaujantis Juridinių asmenų nemokumo įstatymo nuostatomis, nėra įgijęs restruktūrizuojamo juridinio asmens statuso;
7) nėra priimtas teismo, kreditorių ar juridinio asmens dalyvių sprendimas likviduoti juridinį asmenį;
8) yra vykdomi įsipareigojimai, susiję su mokesčių mokėjimu;
9) yra vykdomi įsipareigojimai, susiję su socialinio draudimo įmokų mokėjimu;
10) per pastaruosius 5 metus nėra įsiteisėjęs apkaltinamasis teismo nuosprendis už nusikalstamas veikas nuosavybei, turtinėms teisėms ir turtiniams interesams, nusikaltimus ir baudžiamuosius nusižengimus intelektinei ir pramoninei nuosavybei, ekonomikai ir verslo tvarkai, finansų sistemai, nusikaltimus ir baudžiamuosius nusižengimus valstybės tarnybai ir viešiesiems interesams;
11) juridinio asmens vadovas ar valdymo organo narys (nariai) ar ūkinės bendrijos tikrasis narys (nariai) neturi neišnykusio ar nepanaikinto teistumo arba dėl juridinio asmens vadovo ar valdymo organo nario (narių) ar ūkinės bendrijos tikrojo nario (narių) per pastaruosius 5 metus nebuvo priimtas ir neįsiteisėjo apkaltinamasis teismo nuosprendis už dalyvavimą nusikalstamame susivienijime, jo organizavimą ar vadovavimą jam, kyšininkavimą, tarpininko kyšininkavimą, papirkimą, sukčiavimą, kredito, paskolos ar tikslinės paramos panaudojimą ne pagal paskirtį ar nustatytą tvarką, kreditinį sukčiavimą, mokesčių nesumokėjimą, neteisingų duomenų apie pajamas, pelną ar turtą pateikimą, deklaracijos, ataskaitos ar kito dokumento nepateikimą, nusikalstamu būdu gauto turto įgijimą ar realizavimą, nusikalstamu būdu įgytų pinigų ar turto legalizavimą;
12) nėra gauta parama, kurią Europos Komisija yra pripažinusi kaip neteisėtą ir nesuderintą su vidaus rinka.
5. Šio straipsnio 4 dalies 1, 2 ir 3 punktų nuostatos netaikomos fiziniams ir (ar) juridiniams asmenims ir (ar) kitoms organizacijoms ar jų padaliniams, planuojantiems st […]
5^1. Ketinimų protokolas, kurį pasirašo asmuo, ketinantis dalyvauti aukcione, galioja 270 kalendorinių dienų. Asmuo, laimėjęs aukcioną arba jo nelaimėjęs, tačiau Vyriausy […]
6. Valstybinė energetikos reguliavimo taryba ne vėliau kaip prieš mėnesį iki informacijos apie aukcioną paskelbimo dienos nustato ir viešai skelbia didžiausiąją kainą, į  […]
7. Valstybinė energetikos reguliavimo taryba, įvertinusi aukciono organizavimo sąnaudas, nustato aukciono dalyvio mokestį ir kartu su informacija apie planuojamą organizu […]
8. Aukciono dalyvio pasiūlyme pateiktas kainos priedas negali būti didesnis negu Valstybinės energetikos reguliavimo tarybos nustatytų didžiausiosios kainos ir atskaitinė […]
9. Valstybinė energetikos reguliavimo taryba atskaitinę kainą nustato konkrečiam aukcionui ne vėliau kaip prieš mėnesį iki informacijos apie aukcioną paskelbimo dienos. Š […]
10. Asmuo, kuris ketina dalyvauti Valstybinės energetikos reguliavimo tarybos organizuojamame aukcione ir kuriam iki tvarkaraštyje nurodytos informacijos apie planuojamą  […]
11. Aukciono laimėtoju (laimėtojais), vadovaujantis skatinimo kvotų paskirstymo aukcionų nuostatais, pripažįstamas (pripažįstami) dalyvis (dalyviai), nurodęs (nurodę) maž […]
12. Aukciono laimėtojas ne vėliau kaip per 3 mėnesius nuo aukciono laimėtojų patvirtinimo Valstybinės energetikos reguliavimo tarybos nutarimu šio įstatymo ir Elektros en […]
13. Aukciono laimėtoją išbraukus iš aukciono laimėtojų sąrašo, jam aukcione paskirtas elektros energijos gamybos kiekis ir (ar) aukciono metu likęs nepaskirstytas tvarkar […]
14. Jeigu yra sudarytas šio įstatymo 63^1 straipsnyje nurodytas susitarimas, aukcione gali dalyvauti ir kitos valstybės narės (kitų valstybių narių) fiziniai ir (ar) juri […]
1) iš valstybės narės (valstybių narių), siekiančios (siekiančių) dalyvauti aukcione, praėjusiais kalendoriniais metais importuotą elektros energijos kiekį;
2) valstybėje narėje (valstybėse narėse), siekiančioje (siekiančiose) dalyvauti aukcione, atsinaujinančių išteklių dalį elektros energijos gamyboje praėjusiais kalendorin […]
3) bendrąjį galutinį elektros energijos suvartojimą Lietuvos Respublikoje praėjusiais kalendoriniais metais;
4) aukcione planuojamą paskirstyti metinį elektros energijos gamybos kiekį, nurodytą tvarkaraštyje.
15. Šio įstatymo 3 straipsnio 2 dalies 1, 2 ir 3 punktuose numatytos skatinimo priemonės taikomos 12 metų laikotarpiu nuo leidimo gaminti elektros energiją išdavimo dieno […]
16. Gamintojas, laimėjęs aukcioną, nuo leidimo gaminti elektros energiją išdavimo dienos įsipareigoja 12 metų laikotarpiu pagaminti ir į elektros tinklus patiekti aukcion […]
1) elektrinės atjungimų elektros tinklų operatoriui vykdant elektros tinklų remonto, techninės priežiūros, eksploatavimo, rekonstravimo ar modernizavimo darbus;
2) elektrinės atjungimų elektros tinklų operatoriui įrengiant naujus elektros energetikos objektus;
3) elektrinės atjungimų elektros tinklų operatoriui atliekant naujų vartotojų ar gamintojų elektros įrenginių prijungimo prie elektros tinklų darbus;
4) elektrinės atjungimų elektros tinklų operatoriui siekiant išvengti avarijos ar gedimų elektros energetikos sistemoje ar operatoriaus elektros tinkle;
5) elektrinės atjungimų elektros tinklų operatoriui siekiant likviduoti patirtą avariją, gedimus ar sutrikimus;
6) elektrinės atjungimų pagal elektros tinklų operatoriaus iš anksto nustatytą grafiką;
7) elektros energijos gamybos įrenginių gedimų šalinimo ar nenugalimos jėgos aplinkybių.
17. Elektros tinklų operatorius, vadovaudamasis Vyriausybės nustatyta tvarka, viešuosius interesus atitinkančių paslaugų lėšų administratoriui pateikia informaciją apie g […]
18. Gamintojas, vadovaudamasis Vyriausybės nustatyta tvarka, per 30 kalendorinių dienų nuo šio straipsnio 17 dalyje nurodytos informacijos gavimo dienos viešuosius intere […]
19. Šio straipsnio 18 dalyje nurodyta suma apskaičiuojama skirtumą tarp gamintojui aukcione paskirto 3 metų elektros energijos gamybos kiekio ir faktinio 3 metų elektros  […]
20. Elektros energijos gamybos kiekį ir jo atitiktį gamintojui aukcione paskirtam kiekiui nustato viešuosius interesus atitinkančių paslaugų lėšų administratorius, atsižv […]
21. Elektros energija, pagaminta iš atsinaujinančių išteklių, taip pat elektros energija, pagaminta elektrinėse jų technologinių bandymų metu, prekiaujama pagal atsinauji […]
22. Subjektas, nurodytas Energetikos įstatymo 13^1 straipsnyje, kartu su Valstybine energetikos reguliavimo taryba, vadovaudamiesi Vyriausybės nustatyta tvarka, ne rečiau […]
22^1. Valstybinė energetikos reguliavimo taryba kiekvienais metais iki kovo 1 dienos savo interneto svetainėje viešai skelbia informaciją apie aukciono procedūras, nurody […]
23. Elektros tinklų operatorius, siekdamas įvertinti visą šalyje pagamintos ir suvartotos atsinaujinančių išteklių energijos kiekį, tvarko visos prie jo valdomų elektros  […]
24. Šio straipsnio nuostatos netaikomos asmenims, kurie įrenginiams įsigyti po 2011 m. gegužės 24 d. pasinaudojo šiais paramos šaltiniais:
1) valstybės biudžeto asignavimais;
2) Klimato kaitos programos lėšomis, kaip numatyta Lietuvos Respublikos klimato kaitos valdymo finansinių instrumentų įstatyme;
3) Europos Sąjungos paramos lėšomis;
4) savanoriškomis užsienio valstybių lėšomis, skirtomis atsinaujinančių išteklių naudojimui skatinti;
5) pajamomis, gautomis vykdant susitarimus dėl statistinių energijos perdavimų tarp Lietuvos Respublikos ir kitų valstybių narių ar bendrus projektus tarp Lietuvos Respub […]

### a70ccf8b022a
Tool says: a term is said to be defined in a law that does not define it.
Details: Sąvoka „juridinis asmuo“ apibrėžiama pagal  juridinių asmenų nemokumo įstatymas, bet tarp ten apibrėžtų sąvokų tokios nerasta
A possible definition in the cited law: ['heading', '6 str.']
Every line of the cited law that uses the term in a defining sentence: 1. Bankrutuojantis juridinis asmuo – juridinis asmuo, kuriam iškelta bankroto byla | 2^1. Esminė sutartis – juridinio asmens ir kito subjekto sudaryta sutartis, kuri būtina juridinio asmens veiklos tęstinumui užtikrinti ir kurią nutraukus juridinis asmuo nebegalėtų vykdyti ūkinės komercinės veiklos. | 5. Juridinio asmens finansiniai sunkumai (toliau – finansiniai sunkumai) – padėtis, kai juridinis asmuo yra nemokus arba yra juridinio asmens nemokumo tikimybė. | 6. Juridinio asmens gyvybingumas – juridinio asmens būsena, kai juridinis asmuo vykdo ūkinę komercinę veiklą, leisiančią jam vykdyti savo prievoles ateityje. | 7. Juridinio asmens nemokumas (toliau – nemokumas) – juridinio asmens būsena, kai juridinis asmuo laiku negali vykdyti turtinių prievolių arba juridinio asmens įsipareigojimai viršija jo turto vertę. | 7^1. Juridinio asmens nemokumo tikimybė – padėtis, kai realiai tikėtina, kad juridinis asmuo taps nemokus per artimiausius tris mėnesius.
Adopted / register number of the citing law: Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymas

---

## Lietuvos Respublikos garantijų darbuotojams jų darbdaviui tapus nemokiam ir ilgalaikio darbo išmokų įstatymas
Citing article, whole:
24 straipsnis. Įstatymo įgyvendinimas
1. Vyriausybė iki 2016 m. gruodžio 31 d. priima teisės aktus, susijusius su šio įstatymo nuostatų, reglamentuojančių Garantinio fondo, įmokų į jį ir išmokų iš jo administravimą, įgyvendinimu, o iki 2017 m. birželio 30 d. – teisės aktus, susijusius su šio įstatymo nuostatų, reglamentuojančių Ilgalaikio darbo išmokų fondo, įmokų į jį ir išmokų iš jo administravimą, įgyvendinimu.
2. Išmokos iš Garantinio fondo pagal paraiškas, pateiktas iki 2016 m. gruodžio 31 d., dėl kurių iki 2016 m. gruodžio 31 d. nėra priimti sprendimai dėl išmokų iš Garantinio fondo skyrimo, skiriamos ir mokamos laikantis nuo 2017 m. sausio 1 d. galiojančių teisės aktų nustatytos tvarkos, paraiškų nagrinėjimo terminą pradedant skaičiuoti nuo šių paraiškų perdavimo administratoriui dienos.
>>> 3. Garantinio fondo lėšos laikotarpiu nuo 2017 m. sausio 1 d. iki 2017 m. birželio 30 d. taip pat naudojamos iki paraiškos skirti lėšų iš Garantinio fondo pateikimo administratoriui dienos darbuotojams neišmokėtoms išeitinėms išmokoms, numatytoms Lietuvos Respublikos darbo kodekso 140 straipsnyje, 300 straipsnio 4 dalyje, Lietuvos Respublikos įmonių bankroto įstatymo [[19 straipsnio 2 dalyje]], neviršijančioms dviejų minimaliųjų mėnesinių algų sumos.
4. Įmokos į Garantinį fondą ir su jomis susijusios sumos (delspinigiai, palūkanos ir baudos) už laikotarpį iki 2016 m. gruodžio 31 d. mokamos iki 2016 m. gruodžio 31 d. galiojusia tvarka.
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
Respublikos Prezidentė Dalia Grybauskaitė
Lietuvos Respublikos
garantijų darbuotojams jų
darbdaviui tapus nemokiam ir
ilgalaikio darbo išmokų įstatymo
priedas
ĮGYVENDINAMI EUROPOS SĄJUNGOS TEISĖS AKTAI
1. 2008 m. spalio 22 d. Europos Parlamento ir Tarybos direktyva 2008/94/EB dėl darbuotojų apsaugos jų darbdaviui tapus nemokiam (OL 2008 L 283, p. 36).
__________________
Pakeitimai:
1.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos garantijų darbuotojams jų darbdaviui tapus nemokiam ir ilgalaikio darbo išmokų įstatymo Nr. XII-2604 5, 6, 8, 14, 17, 18, 19, 20, 22 ir 24 straipsnių pakeitimo įstatymas
2.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos garantijų darbuotojams jų darbdaviui tapus nemokiam ir ilgalaikio darbo išmokų įstatymo Nr. XII-2604 10 straipsnio pakeitimo įstatymas
3.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos garantijų darbuotojams jų darbdaviui tapus nemokiam ir ilgalaikio darbo išmokų įstatymo Nr. XII-2604 5, 10, 11 ir 14 straipsnių pakeitimo įstatymas
4.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos garantijų darbuotojams jų darbdaviui tapus nemokiam ir ilgalaikio darbo išmokų įstatymo Nr. XII-2604 15 straipsnio pakeitimo įstatymas
5.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos garantijų darbuotojams jų darbdaviui tapus nemokiam ir ilgalaikio darbo išmokų įstatymo Nr. XII-2604 2, 3, 5, 6, 7, 8, 10 ir 19 straipsnių pakeitimo įstatymas
6.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos garantijų darbuotojams jų darbdaviui tapus nemokiam ir ilgalaikio darbo išmokų įstatymo Nr. XII-2604 1, 5, 6 straipsnių, II skyriaus pavadinimo pakeitimo ir Įstatymo papildymo 3-1 straipsniu įstatymas
7.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos garantijų darbuotojams jų darbdaviui tapus nemokiam ir ilgalaikio darbo išmokų įstatymo Nr. XII-2604 1, 2, 10, 11, 12, 13, 14, 15, 19 straipsnių, III skyriaus pavadinimo pakeitimo ir Įstatymo papildymo 9-1 straipsniu įstatymas
8.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos garantijų darbuotojams jų darbdaviui tapus nemokiam ir ilgalaikio darbo išmokų įstatymo Nr. XII-2604 3, 6, 7 ir 19 straipsnių pakeitimo įstatymas
9.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos garantijų darbuotojams jų darbdaviui tapus nemokiam ir ilgalaikio darbo išmokų įstatymo Nr. XII-2604 19, 20 ir 21 straipsnių pakeitimo įstatymas
10.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos garantijų darbuotojams jų darbdaviui tapus nemokiam ir ilgalaikio darbo išmokų įstatymo Nr. XII-2604 19, 20 ir 21 straipsnių pakeitimo įstatymo Nr. XIII-3313 4 straipsnio pakeitimo įstatymas
11.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos garantijų darbuotojams jų darbdaviui tapus nemokiam ir ilgalaikio darbo išmokų įstatymo Nr. XII-2604 2, 6, 8, 10 ir 11 straipsnių pakeitimo įstatymas
12.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos garantijų darbuotojams jų darbdaviui tapus nemokiam ir ilgalaikio darbo išmokų įstatymo Nr. XII-2604 5, 7, 8, 14, 19, 20 straipsnių pakeitimo ir 6, 15, 21 straipsnių pripažinimo netekusiais galios įstatymas
13.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos garantijų darbuotojams jų darbdaviui tapus nemokiam ir ilgalaikio darbo išmokų įstatymo Nr. XII-2604 1, 3-1 straipsnių pakeitimo ir Įstatymo papildymo 9-2 straipsniu įstatymas
14.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos garantijų darbuotojams jų darbdaviui tapus nemokiam ir ilgalaikio darbo išmokų įstatymo Nr. XII-2604 1, 2, 4, 9, 10, 11, 12, 13, 19 straipsnių, III skyriaus pavadinimo pakeitimo ir 9-1 straipsnio pripažinimo netekusiu galios įstatymas
15.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos garantijų darbuotojams jų darbdaviui tapus nemokiam ir ilgalaikio darbo išmokų įstatymo Nr. XII-2604 9, 10 ir 11 straipsnių pakeitimo įstatymas

### e8abfb333038
Tool says: a law that is no longer in force is cited.
Details: „19 straipsnio 2 dalyje“ → Lietuvos Respublikos įmonių bankroto įstatymas įmonių bankroto įstatymo
Reference: „19 straipsnio 2 dalyje“ at 24 str. 3 d.
Register: the cited law is not in force since 2020-01-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos įmonių bankroto įstatymas; būsena – negalioja; priimtas 2001-03-20; įsigaliojo 2001-07-01; nebegalioja nuo 2020-01-01 (https://e-tar.lt/portal/lt/legalAct/TAR.0808D5C392B2). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos garantijų darbuotojams jų darbdaviui tapus nemokiam ir ilgalaikio darbo išmokų įstatymas

---

## Lietuvos Respublikos įstatymas dėl amnestijos akto
Citing article, whole:
5 straipsnis. Amnestija ir žalos atlyginimas
>>> 1. Asmenims (išskyrus nepilnamečius), kurie atlieka laisvės atėmimo bausmę už piktnaudžiavimą oficialiais įgaliojimais (Baudžiamojo kodekso 74^2 straipsnis); neteisėtą šaunamojo ginklo, šaudmenų, sprogmenų ir sprogstamųjų medžiagų nešiojimą, laikymą, įgijimą, gaminimą ir realizavimą (Baudžiamojo kodekso [[234 straipsnio 2 dalis]]); vagystę (Baudžiamojo kodekso [[271 straipsnio 4 dalis]]); turto pasisavinimą arba iššvaistymą (Baudžiamojo kodekso [[275 straipsnio 3 dalis]]); turto sunaikinimą arba sužalojimą tyčia (Baudžiamojo kodekso [[278 straipsnio 2 dalis]]); piktnaudžiavimą tarnyba (Baudžiamojo kodekso [[285 straipsnio 2 dalis]]); tarnybos įgaliojimų viršijimą (Baudžiamojo kodekso [[287 straipsnio 2 dalis]]); paskolos panaudojimą ne pagal paskirtį (Baudžiamojo kodekso [[314 straipsnio 2 dalis]]); mokesčių ir įmokų vengimą (Baudžiamojo kodekso [[325 straipsnio 2 ir 4 dalys]]); neteisėtą banko paskolos išdavimą (Baudžiamojo kodekso 326^1 straipsnio 2 dalis); nepateisinamai rizikingą banko operaciją (Baudžiamojo kodekso 326^2 straipsnis); netikrų pinigų ar vertybinių popierių pagaminimą, laikymą arba paleidimą apyvarton (Baudžiamojo kodekso 327 straipsnio 2 dalis); netikrų pašto ženklų, važiavimo bilietų pagaminimą (Baudžiamojo kodekso 328 straipsnio 2 dalis); netikrų banderolių prekėms ar kitų specialių ženklų gaminimą, realizavimą, laikymą ar naudojimą (Baudžiamojo kodekso 328^1 straipsnis); banko paskolos gavimą apgaule (Baudžiamojo kodekso 329^1 straipsnis); piktybinį vengimą sugrąžinti paskolą (Baudžiamojo kodekso 329^2 straipsnis), amnestija taikoma tik tuo atveju, jei jie yra atlyginę ne mažiau kaip trečdalį nusikaltimu padarytos materialinės žalos (jei nusikaltimu buvo padaryta materialinė žala), privalomos atlyginti pagal teismo nuosprendį ar sprendimą.
2. Asmenims, atlyginusiems šio straipsnio 1 dalies nustatytą materialinės žalos dydį po amnestijos įvykdymo termino, amnestija taikoma šio įstatymo nustatyta tvarka per 7 dienas nuo materialinės žalos atlyginimo patvirtinimo momento.

### e0e42565a389
Tool says: the reference is older than the law that has this title today.
Details: „234 straipsnio 2 dalis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „234 straipsnio 2 dalis“ at 5 str. 1 d.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos akto

### 5009cac3790d
Tool says: the reference is older than the law that has this title today.
Details: „271 straipsnio 4 dalis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „271 straipsnio 4 dalis“ at 5 str. 1 d.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos akto

### d20dc049cd59
Tool says: the reference is older than the law that has this title today.
Details: „275 straipsnio 3 dalis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „275 straipsnio 3 dalis“ at 5 str. 1 d.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos akto

### 65cc8031da30
Tool says: the reference is older than the law that has this title today.
Details: „278 straipsnio 2 dalis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „278 straipsnio 2 dalis“ at 5 str. 1 d.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos akto

### c2ca3c640d85
Tool says: the reference is older than the law that has this title today.
Details: „285 straipsnio 2 dalis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „285 straipsnio 2 dalis“ at 5 str. 1 d.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos akto

### b7b785123da3
Tool says: the reference is older than the law that has this title today.
Details: „287 straipsnio 2 dalis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „287 straipsnio 2 dalis“ at 5 str. 1 d.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos akto

### 4a0c641b6d51
Tool says: the reference is older than the law that has this title today.
Details: „314 straipsnio 2 dalis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „314 straipsnio 2 dalis“ at 5 str. 1 d.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos akto

### 344edcbbd059
Tool says: the reference is older than the law that has this title today.
Details: „325 straipsnio 2 ir 4 dalys“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „325 straipsnio 2 ir 4 dalys“ at 5 str. 1 d.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos akto

---

## Lietuvos Respublikos administracinių nusižengimų kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo tvarkos įstatymas. Lietuvos Respublikos administracinių nusi
Citing article, whole:
3 straipsnis. Administracinių teisės pažeidimų perkvalifikavimas ir atleidimas nuo atsakomybės
1. Jeigu asmuo iki 2017 m. sausio 1 d. padarė administracinį teisės pažeidimą, kuris atitinka Administracinių nusižengimų kodekse numatyto administracinio nusižengimo požymius, ši veika perkvalifikuojama pagal atitinkamą Administracinių nusižengimų kodekso straipsnį, kai jame nustatyta švelnesnė administracinė atsakomybė.
2. Perkvalifikuojant veiką pagal šio straipsnio 1 dalį, švelnesnė administracinė atsakomybė yra šiais atvejais:
1) Administracinių nusižengimų kodekso straipsnyje už administracinį nusižengimą nustatyta švelnesnė administracinė nuobauda negu Lietuvos Respublikos administracinių teisės pažeidimų kodekse, patvirtintame 1984 m. įstatymu Nr. X-4449 (toliau – Administracinių teisės pažeidimų kodeksas), arba švelnesnė administracinio poveikio priemonė negu Administracinių teisės pažeidimų kodekse nustatyta papildoma nuobauda, arba Administracinių nusižengimų kodekse nenustatyta administracinio poveikio priemonių, nors Administracinių teisės pažeidimų kodekse buvo nustatytos papildomos administracinės nuobaudos. Taikant šį punktą, laikoma, kad įspėjimas yra švelnesnė administracinė nuobauda negu bauda, o suteiktos specialiosios teisės atėmimas – švelnesnė administracinio poveikio priemonė (papildoma administracinė nuobauda) negu turto konfiskavimas;
2) kai pagal Administracinių teisės pažeidimų kodeksą už padarytą administracinį teisės pažeidimą buvo nustatytos administracinės nuobaudos – administracinis areštas ar nušalinimas nuo darbo (pareigų);
3) už padarytą veiką Administracinių nusižengimų kodekse nustatytų minimalios ir maksimalios baudų vidurkis yra daugiau negu dešimt eurų mažesnis, specialiosios teisės atėmimo trukmės vidurkis yra mažesnis negu Administracinių teisės pažeidimų kodekse;
4) pagal Administracinių nusižengimų kodekso straipsnį už administracinį nusižengimą gali būti paskirtas turto konfiskavimas ar specialiosios teisės atėmimas, o Administracinių teisės pažeidimų kodekse už šią veiką buvo nustatytas privalomas turto konfiskavimas ar specialiosios teisės atėmimas.
>>> 3. Administracinių teisės pažeidimų bylų teisena, kuri pradėta dėl iki 2017 m. sausio 1 d. padarytų veikų, pagal Administracinių nusižengimų kodeksą neturinčių administracinio nusižengimo požymių, nutraukiama vadovaujantis Administracinių nusižengimų kodekso [[591 straipsnio 6 punktu]].
>>> 4. Administracinių teisės pažeidimų, kuriuos iki 2017 m. sausio 1 d. padarė asmenys, kuriems iki administracinio teisės pažeidimo padarymo buvo sukakę keturiolika, bet nesukakę šešiolika metų, ir už kuriuos pagal Administracinių teisės pažeidimų kodekso 13 straipsnio 2 dalį atsako tėvai arba globėjai (rūpintojai), bylų teisena tokių asmenų tėvams ar globėjams (rūpintojams) nutraukiama vadovaujantis Administracinių nusižengimų kodekso [[591 straipsnio 1 punktu]] ir taikomos Administracinių nusižengimų kodekso 6 straipsnio 2 dalies nuostatos.
>>> 5. Kai iki 2017 m. sausio 1 d. padaryta veika atitinka Administracinių nusižengimų kodekso 12 straipsnyje nurodytų administracinių nusižengimų požymius, teismas, institucija ar pareigūnas, kurių žinioje yra šio administracinio teisės pažeidimo byla, sprendžia klausimą dėl Administracinių nusižengimų kodekso 12 straipsnio taikymo. Pritaikius Administracinių nusižengimų kodekso 12 straipsnį, padaryta veika perkvalifikuojama pagal atitinkamą Administracinių nusižengimų kodekso straipsnį ir administracinio nusižengimo teisena nutraukiama pagal Administracinių nusižengimų kodekso [[591 straipsnio 4 punktą]].
>>> 6. Iki 2017 m. sausio 1 d. padarytas veikas, kurios turi Administracinių nusižengimų kodekso 13–21 straipsniuose nurodytų požymių, teismas, institucija ar pareigūnas, kurių žinioje yra to administracinio teisės pažeidimo byla, perkvalifikuoja pagal atitinkamą Administracinių nusižengimų kodekso straipsnį ir nutraukia teiseną pagal Administracinių nusižengimų kodekso [[591 straipsnio 4 punktą]] arba pritaiko Administracinių nusižengimų kodekso 35 straipsnio 1 dalies 5 punktą.
7. Kai iki 2017 m. sausio 1 d. padarytas administracinis teisės pažeidimas, išskyrus Administracinių teisės pažeidimų kodekso 181 ir 181^1 straipsniuose numatytus pažeidimus, atitinka Administracinių nusižengimų kodekse numatyto administracinio nusižengimo, už kurį gali būti skiriamas įpareigojimas dalyvauti alkoholizmo ir narkomanijos prevencijos, ankstyvosios intervencijos, sveikatos priežiūros, resocializacijos, bendravimo su vaikais tobulinimo, smurtinio elgesio keitimo ar kitose programose (kursuose), požymius, teismas, institucija ar pareigūnas, kurių žinioje yra šio administracinio teisės pažeidimo byla, perkvalifikuoja veiką pagal atitinkamą Administracinių nusižengimų kodekso straipsnį. Šiuo atveju teismas, institucija ar pareigūnas, nagrinėsiantys bylą, turi teisę taikyti Administracinių nusižengimų kodekso 30 straipsnį, 35 straipsnio 1 dalies 10 punktą.
8. Iki 2017 m. sausio 1 d. padarytos Administracinių nusižengimų kodekse numatytų administracinių nusižengimų požymius atitinkančios veikos, už kurių padarymą Administracinių nusižengimų kodekse nustatyta tokia pati arba griežtesnė administracinė atsakomybė negu Administracinių teisės pažeidimų kodekse, pagal atitinkamą Administracinių nusižengimų kodekso straipsnį neperkvalifikuojamos ir skiriamos Administracinių teisės pažeidimų kodekse nustatytos nuobaudos.

### a8a7470ffa93
Tool says: the reference is older than the law that has this title today.
Details: „591 straipsnio 6 punktu“ → Lietuvos Respublikos administracinių nusižengimų kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo tvarkos įs 591
Reference: „591 straipsnio 6 punktu“ at 3 str. 3 d.
Register: the law that has this title today is in force since 2023-06-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos administracinių nusižengimų kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo tvarkos įstatymas. Lietuvos Respublikos administracinių nusižengimų kodeksas; būsena – galioja; priimtas 2015-06-25; įsigaliojo 2015-07-11; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/4ebe66c0262311e5bf92d6af3f6a2e8b). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos administracinių nusižengimų kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo tvarkos įstatymas. Lietuvos Respublikos administracinių nusižengimų kodeksas

### 0e5842d0a922
Tool says: the reference is older than the law that has this title today.
Details: „591 straipsnio 1 punktu“ → Lietuvos Respublikos administracinių nusižengimų kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo tvarkos įs 591
Reference: „591 straipsnio 1 punktu“ at 3 str. 4 d.
Register: the law that has this title today is in force since 2023-06-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos administracinių nusižengimų kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo tvarkos įstatymas. Lietuvos Respublikos administracinių nusižengimų kodeksas; būsena – galioja; priimtas 2015-06-25; įsigaliojo 2015-07-11; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/4ebe66c0262311e5bf92d6af3f6a2e8b). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos administracinių nusižengimų kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo tvarkos įstatymas. Lietuvos Respublikos administracinių nusižengimų kodeksas

### 18f895c357ac
Tool says: the reference is older than the law that has this title today.
Details: „591 straipsnio 4 punktą“ → Lietuvos Respublikos administracinių nusižengimų kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo tvarkos įs 591
Reference: „591 straipsnio 4 punktą“ at 3 str. 5 d.
Register: the law that has this title today is in force since 2023-06-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos administracinių nusižengimų kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo tvarkos įstatymas. Lietuvos Respublikos administracinių nusižengimų kodeksas; būsena – galioja; priimtas 2015-06-25; įsigaliojo 2015-07-11; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/4ebe66c0262311e5bf92d6af3f6a2e8b). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos administracinių nusižengimų kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo tvarkos įstatymas. Lietuvos Respublikos administracinių nusižengimų kodeksas

### 9dafa63796bc
Tool says: the reference is older than the law that has this title today.
Details: „591 straipsnio 4 punktą“ → Lietuvos Respublikos administracinių nusižengimų kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo tvarkos įs 591
Reference: „591 straipsnio 4 punktą“ at 3 str. 6 d.
Register: the law that has this title today is in force since 2023-06-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos administracinių nusižengimų kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo tvarkos įstatymas. Lietuvos Respublikos administracinių nusižengimų kodeksas; būsena – galioja; priimtas 2015-06-25; įsigaliojo 2015-07-11; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/4ebe66c0262311e5bf92d6af3f6a2e8b). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos administracinių nusižengimų kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo tvarkos įstatymas. Lietuvos Respublikos administracinių nusižengimų kodeksas

---

## Lietuvos Respublikos pensijų kaupimo įstatymas
Citing article, whole:
23 straipsnis. Paslaugų siūlymas ir reklama
1. Pensijų kaupimo bendrovei, kitiems jos įgaliotiems ar kitaip su ja susijusiems asmenims draudžiama:
1) potencialų dalyvį raginti tapti pensijų fondo dalyviu ar nenutraukti dalyvavimo pensijų fonde siūlant naudą, nesusijusią su pensijų kaupimo veikla;
2) skelbti informaciją, kuri yra neteisinga, neaiški ar gali būti klaidinanti.
2. Pensijų kaupimo bendrovė, kiti jos įgalioti ar kitaip su ja susiję asmenys gali daryti pareiškimus naudodami prognozuojamus skaičius tik priežiūros institucijos nustatyta tvarka.
3. Teikdama informaciją potencialiam ar esamam dalyviui apie galimas pensijų išmokas, pensijų kaupimo bendrovė, jos atstovai ar kitaip su pensijų kaupimo bendrove susiję asmenys turi teisę naudoti pensijų skaičiuoklę, kuri turi atitikti šiuos reikalavimus:
1) pateikiama informacija privalo būti aiški ir neklaidinanti;
2) turi būti pateikiamos prielaidos, kuriomis remiantis atliekami skaičiavimai;
3) turi būti pateikiami paaiškinimai, kaip suprasti skaičiavimo rezultatus;
4) turi būti pateikiamas taikomų apskaičiavimo metodų aprašymas;
5) turi būti parodomas socialinio draudimo senatvės pensijos sumažėjimas dalyvavusiems pensijų kaupime iki 2018 m. gruodžio 31 d., kaip tai numatyta Socialinio draudimo pensijų įstatyme;
6) šalia skaičiavimo rezultatų turi būti įspėjimas, kad pensijų kaupimo bendrovė jų negarantuoja.
4. Skelbiamoje pensijų kaupimo veiklos reklamoje pensijų kaupimo bendrovės pateikiami jos valdomo pensijų fondo finansiniai rezultatai turi būti skelbiami priežiūros institucijos nustatyta tvarka.
5. Pensijų kaupimo veiklos reklamoje gali būti naudojama tik teisinga, neklaidinanti, aiški ir tik su pensijų kaupimo veikla susijusi informacija. Reklamos tikslais pensijų kaupimo bendrovė gali parengti ir platinti sutrumpintas pensijų fondo taisykles, kuriose gali būti tik priežiūros institucijos patvirtintose standartinėse pensijų fondų taisyklėse numatyta informacija.
6. Priežiūros institucija turi uždrausti skelbti pastebėtą neteisingą, klaidinančią ar neaiškią reklamą ir įpareigoti pensijų kaupimo bendrovę paneigti, patikslinti ar papildyti jau paskelbtą tokią reklamą.
7. Pensijų kaupimo bendrovė yra atsakinga už tinkamą asmenų, teikiančių informaciją apie pensijų kaupimo veiklą ir (ar) sudarančių pensijų kaupimo sutartis, parinkimą bei apmokymą ir turi užtikrinti, kad šie asmenys turėtų atitinkamą kvalifikaciją. Priežiūros institucija turi teisę nustatyti asmenų, teikiančių informaciją apie pensijų kaupimo veiklą ir (ar) sudarančių pensijų kaupimo sutartis, kvalifikacinius reikalavimus.
>>> 8. Teikti informaciją apie pensijų kaupimo veiklą ir (ar) sudaryti pensijų kaupimo sutartis pensijų kaupimo bendrovės vardu gali tik asmenys, kurie yra nepriekaištingos reputacijos, kaip ji apibrėžta Finansinių priemonių rinkų įstatyme, ir išmano pensijų kaupimo veiklą reglamentuojančius teisės aktus.
IV SKYRIUS
PENSIJŲ KAUPIMO BENDROVIŲ VEIKLOS YPATUMAI

### bc989864c636
Tool says: a term is said to be defined in a law that does not define it.
Details: Sąvoka „asmenys kurie yra nepriekaištingos reputacijos“ apibrėžiama pagal  finansinių priemonių rinkų įstatymas, bet tarp ten apibrėžtų sąvokų tokios nerasta
A possible definition in the cited law: ['sentence', '3 str. 41 d.']
Every line of the cited law that uses the term in a defining sentence: 41. Nepriekaištingos reputacijos asmuo – fizinis ar juridinis asmuo, kurio reputacija, remiantis šio įstatymo 9 straipsnio 6 ir 7 dalių nuostatomis, abejoti nėra pagrįstos priežasties. | 7. Asmuo negali būti laikomas nepriekaištingos reputacijos, jeigu:
Adopted / register number of the citing law: Lietuvos Respublikos pensijų kaupimo įstatymas

---

## Lietuvos Respublikos civilinio proceso kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo įstatymas. Civilinio proceso kodeksas
Citing article, whole:
13 straipsnis. Teisės aktų pakeitimas ir pripažinimas netekusiais galios
1. Lietuvos Respublikos civilinio proceso kodekso pakeitimo ir papildymo įstatymo (Žin., 2001, Nr. 55-1947) 43 straipsnio 3 dalyje vietoj datos „2002 m. liepos 1 d.“ įrašyti datą „2003 m. sausio 1 d.“ ir šią dalį išdėstyti taip:
„3. Pratęsti Lietuvos Respublikos civilinio proceso kodekso, priimto 1964 m. liepos 7 d. (Žin., 1964, Nr. 19-139), su visais pakeitimais ir papildymais galiojimą iki 2003 m. sausio 1 d.“
2. Įsigaliojus Civilinio proceso kodeksui, netenka galios šie teisės aktai:
1) Lietuvos Respublikos civilinio proceso kodeksas (Žin., 1964, Nr. 19-139; 1966, Nr. 33-238; 1967, Nr. 36-349; 1968, Nr. 9-64; 1970, Nr. 6-37; 1972, Nr. 21-161, Nr. 30-241; 1973, Nr. 31-275; 1975, Nr. 9-72; 1977, Nr. 30-396; 1981, Nr. 16-183, Nr. 21-268, Nr. 28-331; 1982, Nr. 12-100, Nr. 14-128; 1984, Nr. 34-390; 1985, Nr. 7-61, Nr. 8-73; 1986, Nr. 4-32; 1987, Nr. 36-429; 1988, Nr. 4-29, Nr. 17-160; 1989, Nr. 27-330; 1991, Nr. 5-134, Nr. 33-891; 1993, Nr. 6-113, Nr. 54-1051, Nr. 62-1168; 1994, Nr. 43-776, Nr. 51-949, Nr. 58-1131, 1134, Nr. 93-1809; 1995, Nr. 19-435, Nr. 44-1079, Nr. 51-1244, Nr. 55-1353, Nr. 59-1482, Nr. 63-1580, Nr. 104-2325, Nr. 106-2351, 2354, Nr. 107-2397, 2412; 1996, Nr. 4-90, Nr. 16-413, Nr. 41-991, Nr. 67-1602, 1606, Nr. 73-1744, Nr. 110-2506; 1997, Nr. 39-952, Nr. 63-1471, Nr. 64-1496, 1510, Nr. 66-1613, Nr. 99-2503, Nr. 104-2619, 2624, Nr. 108-2730, Nr. 117-3009, Nr. 118-3044; 1998, Nr. 26-673, Nr. 38-1000, Nr. 55-1517, Nr. 66-1911, Nr. 112-3106, Nr. 115-3232; 1999, Nr. 11-242, Nr. 13-312, Nr. 23-648, Nr. 32-901, 904, Nr. 36-1065, 1069, Nr. 43-1360, Nr. 63-2059, Nr. 101-2900, Nr. 113-3287; 2000, Nr. 32-887, Nr. 54-1555, Nr. 56-1641, Nr. 64-1929, Nr. 85-2571, Nr. 89-2746, Nr. 92-2870, Nr. 113-3604; 2001, Nr. 23-763, Nr. 31-1013, Nr. 55-1947);
2) Lietuvos Respublikos hipotekos įstatymas (Žin., 1992, Nr. 31-951; 1994, Nr. 76-1419; 1996, Nr. 100-2264; 1997, Nr. 63-1468; 1998, Nr. 31-822; 1999, Nr. 101-2901; 2000, Nr. 75-2268, Nr. 85-2586; 2001, Nr. 55-1941);
>>> 3) Lietuvos Respublikos kilnojamojo turto įkeitimo įstatymas (Žin., 1997, Nr. 60-1400, Nr. 117-3008; 1998, Nr. 31-821; 1999, Nr. 99-2843; 2001, Nr. 55-1942).
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
RESPUBLIKOS PREZIDENTAS VALDAS ADAMKUS
PATVIRTINTAS
2002 m. vasario 28 d.
įstatymu Nr. IX-743
LIETUVOS RESPUBLIKOS
CIVILINIO PROCESO
KODEKSAS
I dalis
BENDROSIOS NUOSTATOS
I skyrius
Pagrindinės nuostatos

### 9b48115cad54
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2003-01-01: Lietuvos Respublikos kilnojamojo turto įkeitimo įstatymas
Register: the cited law is not in force since 2003-01-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos kilnojamojo turto įkeitimo įstatymas; būsena – negalioja; priimtas 1997-06-10; įsigaliojo 1998-04-01; nebegalioja nuo 2003-01-01 (https://e-tar.lt/portal/lt/legalAct/TAR.6E6D07011CF5). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos civilinio proceso kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo įstatymas. Civilinio proceso kodeksas
