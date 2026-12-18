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

## Lietuvos Respublikos akcinių bendrovių įstatymas
Citing article, whole:
10 straipsnis. Bendrovės reorganizavimas
1. Reorganizavimas – tai bendrovės kaip juridinio asmens pertvarkymas be likvidavimo procedūros. Reorganizuotų bendrovių visų teisių ir prievolių perėmėjai yra reorganizuojant įsteigtos naujos ir po reorganizavimo tęsiančios veiklą bendrovės.
2. Bendrovės gali būti reorganizuojamos šiais būdais:
1) jungiant bendroves;
2) skaidant bendroves;
3) keičiant bendrovės rūšį ar statusą.
3. Reorganizavimas bendrovių jungimo būdu galimas:
1) prie bendrovės, kuri tęsia veiklą, prijungiant kitas (vieną ar kelias) bendroves, kurios kaip juridiniai asmenys baigia veiklą;
2) iš bendrovių, kurios kaip juridiniai asmenys baigia veiklą, įsteigiant naują bendrovę.
4. Reorganizavimas bendrovių skaidymo būdu galimas:
1) bendrovę, kuri baigia veiklą, išdalijant kitoms bendrovėms, kurios tęsia veiklą;
2) iš bendrovės, kuri baigia veiklą, steigiant naujas bendroves;
3) Neteko galios nuo 1998-04-17
5. Kai keičiama bendrovės rūšis, ji gali būti reorganizuojama:
1) iš uždarosios akcinės bendrovės į akcinę bendrovę – įregistruojant akcijas Vertybinių popierių komisijoje;
2) iš akcinės bendrovės į uždarąją akcinę bendrovę - panaikinant akcijų emisijos įregistravimą Vertybinių popierių komisijoje.
6. Reorganizavimas keičiant bendrovės statusą – tai bendrovės specialios paskirties statuso panaikinimas keičiant jos įstatus.
7. Reorganizuojamos bendrovės turi parengti reorganizavimo projektą, kuriame turi būti nurodyta:
1) kiekvienos reorganizuojamos bendrovės pavadinimas, rūšis, buveinė;
2) kiekvienos reorganizuojamos bendrovės turto įvertinimas, atliktas Vyriausybės nustatyta tvarka;
3) prievolių, įskaitant nesumokėtas į valstybinio socialinio draudimo fondo biudžetą, taip pat mokesčio administratoriaus pareigūnų ir kitų valstybės institucijų priskaičiuotas sumas, tarp jų baudas ir delspinigius, iki reorganizuojamos įmonės išregistravimo įstatymų nustatyta tvarka, perėmimas ir perėmimo terminai;
4) bendrovių, kurios susijusios su reorganizavimu, akcininkų ir jų akcijų skirstymo po reorganizavimo veiksiančioms bendrovėms kriterijai ir taisyklės. Jeigu akcininkų akcijos skirstomos veiksiančioms po reorganizavimo bendrovėms neproporcingai jų įstatiniam kapitalui, projekte turi būti nustatyta tvarka, sudaranti galimybę kiekvienam akcininkui pasirinkti bendroves, kuriose jis nori turėti akcijų. Jei iki bendrovės reorganizavimo valstybei ar savivaldybei nuosavybės teise priklausė akcijų, suteikiančių 2/3 visų balsų arba daugiau kaip 1/2 ar 1/3 visų balsų, tai bendrovę reorganizavus šio straipsnio ketvirtosios dalies 2 punkte nurodytu būdu, visose naujai įsteigtose bendrovėse valstybei ar savivaldybei nuosavybės teise turi priklausyti akcijų, suteikiančių atitinkamai ne mažiau kaip 2/3 visų balsų ar daugiau kaip 1/2 ar 1/3 visų balsų;
5) turimų akcijų keitimo į naujas, atkreipiant dėmesį į jų kainos skirtumą, santykis, naujų akcijų skaičius pagal klases bei jų nominali vertė;
6) akcininkų turimų ir gaunamų po reorganizavimo akcijų kainos skirtumas, išmokamas pinigais. Išmokos pinigais negali būti didesnės kaip 10 procentų akcijų nominalios vertės;
7) naujų akcijų išdavimo tvarka ir terminai;
8) turtinės ir neturtinės akcininkų ir kitų vertybinių popierių savininkų teisės po bendrovės reorganizavimo, jų įgijimo terminai;
9) po reorganizavimo veiksiančių bendrovių laukiami ūkinės veiklos rodikliai;
10) teisės, reorganizavimo laikotarpiu suteikiamos bendrovių valdymo organams, revizoriams ir ekspertams.
8. Kartu su reorganizavimo projektu turi būti parengti kiekvienos po reorganizavimo veiksiančios bendrovės įstatai.
9. Kiekvienos reorganizuojamos bendrovės valdyba parašo išsamų reorganizavimo projekto vertinimą, taip pat skiria vieną ar daugiau ekspertų reorganizavimo projektų ekspertizei. Ekspertai turi teisę gauti iš reorganizuojamų bendrovių bet kokią su tuo susijusią informaciją. Ekspertizės aktą, kuriame privalo būti išvados dėl turto įvertinimo, kreditavimo sąlygų ir akcijų kainos pasikeitimo, ekspertai pateikia valdybai raštu iki visuotinio akcininkų susirinkimo paskelbimo. Bendrovę reorganizuojant šio straipsnio antrosios dalies 3 punkte nurodytu būdu, turto įvertinimas reorganizavimo projekte ir projekto ekspertizė nėra privalomi, jeigu to nereikalauja akcininkai paprasta balsų dauguma.
9. Apie numatomą reorganizavimą kiekviena bendrovė privalo viešai paskelbti ir kiekvienam kreditoriui pranešti raštu ne vėliau kaip prieš 30 dienų iki visuotinio akcininkų susirinkimo, kurio darbotvarkėje numatyta svarstyti jos reorganizavimą. Kiekvienas akcininkas turi teisę per tą laikotarpį susipažinti su reorganizavimo projektu, jo vertinimais, reorganizuojamų įmonių veiklos rodikliais ir ekspertizės aktais bei kopijuoti šiuos dokumentus.
11. Priimti nutarimą reorganizuoti bendrovę ir kartu patvirtinti reorganizavimo projektą bei parengtus įstatus gali dalyvaujantys visuotiniame akcininkų susirinkime akcininkai ne mažiau kaip 2/3 kiekvienos klasės akcijų balsų. Patvirtintas reorganizavimo projektas ir jį patvirtinusio visuotinio akcininkų susirinkimo protokolas turi būti perduoti Lietuvos Respublikos įmonių rejestro tvarkytojui ne vėliau kaip per 15 dienų nuo susirinkimo, patvirtinusio projektą, dienos. Gavusių paskolas, laidavimus ar garantijas bendrovių, išskyrus bankus, visuotiniai akcininkų susirinkimai neturi teisės priimti sprendimų dėl bendrovių reorganizavimo, jei nėra gauti visų paskolas, laidavimus ar garantijas suteikusių subjektų ar jų įgaliotų atstovų raštiški sutikimai. Paskolą, laidavimą ar garantiją suteikęs ūkio subjektas sutikimą ar prieštaravimą dėl bendrovės reorganizavimo turi pateikti ne vėliau kaip per 30 dienų nuo pranešimo apie bendrovės reorganizavimą gavimo.
12. Bendrovė, kuriai iškelta bankroto byla arba kuriai taikoma neteisminė bankroto procedūra, gali būti reorganizuojama Lietuvos Respublikos įmonių bankroto įstatymo nustatyta tvarka.
13. Apie bendrovės reorganizavimą viešai skelbiama tris kartus su ne mažesniu kaip 2 mėnesių intervalu arba kiekvienam akcininkui ir kreditoriui pranešama raštu. Bendrovė privalo suteikti papildomas savo prievolių įvykdymo garantijas kiekvienam to pareikalavusiam kreditoriui.
>>> 14. Po reorganizavimo veikiančių bendrovių įstatai registruojami po pirmojo visuotinio akcininkų susirinkimo. Reorganizuojamų įmonių registravimą reglamentuoja Įmonių rejestro įstatymas. Bendrovės ar jos įstatų registravimui po reorganizavimo vietoj steigimo sutarties pateikiamas visuotinio akcininkų susirinkimo, patvirtinusio reorganizavimo projektą, protokolas.

### 9058d711508f
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2004-01-01: Lietuvos Respublikos įmonių rejestro įstatymas
Register: the cited law is not in force since 2004-01-01.

---

## Lietuvos Respublikos specialiųjų žemės naudojimo sąlygų įstatymas
Citing article, whole:
13 straipsnis. Kompensacijos dėl specialiųjų žemės naudojimo sąlygų taikymo nustatytose šiame įstatyme nurodytose teritorijose
1. Kompensacijos dėl specialiųjų žemės naudojimo sąlygų taikymo šiame įstatyme nurodytose teritorijose, nustatytose tenkinant viešąjį interesą, kai žemės savininko, valstybinės ar savivaldybės žemės patikėtinio sutikimas neprivalomas (toliau – kompensacijos), apskaičiuojamos ir išmokamos Vyriausybės nustatyta tvarka vadovaujantis šio straipsnio 4 dalimi. Kompensacijos išmokamos vieną kartą arba mokamos kiekvienais metais ne ilgiau kaip 3 metus, išskyrus atvejus, kai kituose įstatymuose nustatyta kitaip.
2. Kompensacijas turi teisę gauti žemės sklypo ar teritorijos, kurioje nesuformuoti žemės sklypai, patenkančių į nustatytas šiame įstatyme nurodytas teritorijas, savininkas, valstybinės ar savivaldybės žemės patikėtinis, taip pat asmuo, kurio teisė į žemės sklypą įregistruota Nekilnojamojo turto registre ir (ar) nustatytoje šiame įstatyme nurodytoje teritorijoje esančių Nekilnojamojo turto registre įregistruotų nekilnojamųjų daiktų savininkai pagal kiekvieno jų atskirai patiriamų nuostolių dydį.
3. Asmuo, turintis teisę į kompensaciją (ar šio asmens teisių ir pareigų perėmėjas), Vyriausybės nustatyta tvarka dėl jos kreipiasi į asmenį, suinteresuotą ūkinės ir (ar) kitokios veiklos, dėl kurios tenkinant viešąjį interesą nustatyta šiame įstatyme nurodyta teritorija, vykdymu, ar į šio asmens teisių ir pareigų perėmėją, o kai tokio nėra, – į instituciją, nustačiusią šią teritoriją.
>>> 4. Kompensacijos dydis apskaičiuojamas Vyriausybės nustatyta tvarka įvertinus žemės sklype ar teritorijoje, kurioje nesuformuoti žemės sklypai, patenkančiuose į nustatytas šiame įstatyme nurodytas teritorijas, taikomų specialiųjų žemės naudojimo sąlygų visumą: nuostolius, patiriamus dėl vykdomos veiklos, suplanuotos veiklos (kai buvo pradėtos vykdyti procedūros, reikalingos šiai veiklai) ir (ar) galimybės valdyti, naudoti ir (ar) disponuoti Nekilnojamojo turto registre įregistruotu nekilnojamuoju daiktu sumažėjimo, galimybės naudoti žemės sklypą pagal pagrindinę žemės naudojimo paskirtį, žemės sklypo naudojimo būdą (būdus) praradimo, kitus nuostolius. Kai viena ar abi šalys nesutinka su apskaičiuotu kompensacijos dydžiu ir (ar) kai dėl specialiųjų žemės naudojimo sąlygų taikymo turi būti kompensuojama valstybinės žemės patikėtiniui teritorijose, kuriose nesuformuoti žemės sklypai, nuostolių dydis apskaičiuojamas taikant Turto ir verslo vertinimo pagrindų įstatyme nustatytą individualų turto ir (ar) verslo vertinimą (turto vertinimo metodas parenkamas atsižvelgiant į Vyriausybės nustatytus kriterijus), kurį užsako ir už vertinimo darbus sumoka šiuo vertinimu suinteresuota šalis. Tais atvejais, kai kompensacijos apskaičiuojamos teritorijose, kuriose nesuformuoti žemės sklypai, individualų turto ir (ar) verslo vertinimą užsako ir už vertinimo darbus sumoka asmuo, suinteresuotas ūkinės ir (ar) kitokios veiklos, dėl kurios nustatytos šiame įstatyme nurodytos teritorijos, vykdymu, ar šio asmens teisių ir pareigų perėmėjas, o kai tokio nėra, – institucija, nustačiusi šią teritoriją.
5. Kompensacijos nemokamos, kai:
1) dėl tų pačių ar skirtingų apribojimų taikymo buvo atlyginta, jeigu teritorija (jos dalis), dėl kurios nustatymo atsiradusių apribojimų taikymo buvo atlyginta, sutampa su naujai nustatyta šiame įstatyme nurodyta teritorija (jos dalimi);
2) kitais įstatymų nustatytais atvejais.
III SKYRIUS
INŽINERINĖ INFRASTRUKTŪRA
PIRMASIS SKIRSNIS
AERODROMO APSAUGOS ZONOS ir jose TAIKOMOS SPECIALIOSIOS ŽEMĖS NAUDOJIMO SĄLYGOS

### 835f9a1a44c9
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2026-05-01: Lietuvos Respublikos turto ir verslo vertinimo pagrindų įstatymas
Register: the cited law is not in force since 2026-05-01.

---

## Lietuvos Respublikos akcinių bendrovių įstatymas
Citing article, whole:
8 straipsnis. Įstatų ir bendrovės registravimas
>>> 1. Akcinės bendrovės iki akcijų platinimo turi įregistruoti įstatus Įmonių rejestro įstatymo nustatyta tvarka.
2. Jeigu visuotinis akcininkų susirinkimas pakeičia ar papildo bendrovės įstatus, šie įstatų pakeitimai turi būti įregistruoti. Įstatų pakeitimai galioja tik juos įregistravus.
3. Bendrovė turi būti įregistruota Lietuvos Respublikos įmonių rejestre per 6 mėnesius nuo steigimo sutarties sudarymo dienos. Jei per šį laiką bendrovė nebuvo įregistruota, tai ji laikoma neįsteigta ir asmenų įnašai į bendrovės kapitalą be jokių atskaitymų turi būti sugrąžinti per 15 dienų nuo registravimui skirto laiko pasibaigimo dienos.
Jei bendrovė nebuvo įregistruota dėl priežasčių, nesusijusių su bendrovės steigėjų ar akcininkų veikla, įmonių rejestro tvarkytojo veiksmai gali būti bendrovės steigėjų apskųsti teismui.
>>> 4. Bendrovė įregistruojama Įmonių rejestro įstatymo nustatyta tvarka po to, kai pasirašytos akcijos, surinkti pradiniai įnašai ir įvyko steigiamasis akcininkų susirinkimas. Surinktų pradinių įnašų suma turi būti ne mažesnė už šio įstatymo 2 straipsnyje nustatytą minimalų įstatinį kapitalą, tarp jų pinigais – ne mažesnė kaip 1/4 šio dydžio dalis.
5. Nuo įregistravimo dienos bendrovė įgyja juridinio asmens teises.

### bd2e20bac536
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2004-01-01: Lietuvos Respublikos įmonių rejestro įstatymas
Register: the cited law is not in force since 2004-01-01.

### 142556d3331c
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2004-01-01: Lietuvos Respublikos įmonių rejestro įstatymas
Register: the cited law is not in force since 2004-01-01.

---

## Lietuvos Respublikos saugios laivybos įstatymas
Citing article, long: the part in question whole, the rest shortened:
37 straipsnis. Reikalavimai ūkio subjektams, siekiantiems įgyti ar jau įgijusiems teisę vykdyti su saugia laivyba susijusias veiklas
1. Ūkio subjektas, siekiantis įgyti ar jau įgijęs teisę vykdyti gelbėjimosi priemonių remonto, tikrinimo ir bandymų veiklą, turi atitikti visus šiuos reikalavimus:
1) vykdyti gelbėjimosi priemonių remonto, tikrinimo ir bandymų veiklą Lietuvos Respublikoje;
2) turėti patalpas, priemones ir įrankius, skirtus atitinkamų gelbėjimosi priemonių techninei priežiūrai, remontui ir bandymams atlikti, atitinkančius tokioms patalpoms,  […]
3) turėti įdarbintų specialistų, gamintojo darbuotojų ar ne trumpesnę kaip 2 metų darbo patirtį turinčių ūkio subjekto darbuotojų, apmokytų atlikti gelbėjimosi priemonių  […]
4) užtikrinti, kad vykdant veiklą būtų vadovaujamasi atitinkamų gelbėjimosi priemonių techninės priežiūros instrukcijomis ir gamintojo patvirtintais techniniais reikalavi […]
5) būti sudaręs susitarimus su atitinkamų gelbėjimosi priemonių gamintojais ar jų įgaliotais atstovais dėl prieigos prie atitinkamų remontui, tikrinimui ir bandymams reik […]
6) turėti gamintojo patvirtintus visų gelbėjimosi priemonių remonto, tikrinimo ir bandymų, kuriuos atlieka ūkio subjektas, procedūrų aprašymus. Gelbėjimo valčių ir kateri […]
2. Ūkio subjektas, siekiantis įgyti ar jau įgijęs teisę vykdyti laivų priešgaisrinių priemonių remonto, tikrinimo ir bandymų veiklą, turi atitikti visus šiuos reikalavimu […]
1) vykdyti laivų priešgaisrinių priemonių remonto, tikrinimo ir bandymų veiklą Lietuvos Respublikoje;
2) turėti patalpas, priemones ir įrankius, skirtus atitinkamų laivų priešgaisrinių priemonių techninei priežiūrai, remontui ir bandymams atlikti, atitinkančius tokioms pa […]
3) turėti įdarbintų specialistų, gamintojo darbuotojų ar ne trumpesnę kaip 2 metų darbo patirtį turinčių ūkio subjekto darbuotojų, apmokytų atlikti atitinkamų laivų prieš […]
4) turėti atitinkamų laivų priešgaisrinių priemonių techninės priežiūros instrukcijas ir gamintojo patvirtintus techninius reikalavimus, kuriuos turi atitikti suremontuot […]
5) turėti gamintojo patvirtintus laivų priešgaisrinių priemonių remonto, tikrinimo ir bandymų, kuriuos atlieka ūkio subjektas, procedūrų aprašymus;
6) atlikti tik tų laivų, kurių techninės priežiūros instrukcijas ir gamintojo patvirtintus techninius reikalavimus jis turi, priešgaisrinių priemonių remontą, tikrinimą i […]
3. Ūkio subjektas, siekiantis įgyti ar jau įgijęs teisę vykdyti navigacinių, radionavigacinių ir radijo ryšio prietaisų remonto, tikrinimo ir bandymų veiklą, turi atitikt […]
1) vykdyti navigacinių, radionavigacinių ir radijo ryšio prietaisų remonto, tikrinimo ir bandymų veiklą Lietuvos Respublikoje;
2) turėti patalpas, priemones ir įrankius, skirtus atitinkamų navigacinių, radionavigacinių ir radijo ryšio prietaisų techninei priežiūrai, remontui ir bandymams atlikti, […]
3) turėti įdarbintų specialistų, gamintojo darbuotojų ar ne trumpesnę kaip 2 metų darbo patirtį turinčių ūkio subjekto darbuotojų, apmokytų atlikti atitinkamų navigacinių […]
4) turėti atitinkamų navigacinių, radionavigacinių ir radijo ryšio prietaisų techninės priežiūros instrukcijas ir gamintojo patvirtintus techninius reikalavimus, kuriuos  […]
5) turėti gamintojo patvirtintus visų navigacinių, radionavigacinių ir radijo ryšio prietaisų remonto, tikrinimo ir bandymų, kuriuos atlieka ūkio subjektas, procedūrų apr […]
6) atlikti tik tų navigacinių, radionavigacinių ir radijo ryšio prietaisų, kurių techninės priežiūros instrukcijas ir gamintojo patvirtintus techninius reikalavimus jis t […]
4. Ūkio subjektas, siekiantis įgyti ar jau įgijęs teisę vykdyti jūrų krovinių, išskyrus pavojinguosius ar aplinką teršiančius krovinius, krovos į laivus ir iš laivų veiklą, turi atitikti visus šiuos reikalavimus:
1) vykdyti jūrų krovinių, išskyrus pavojinguosius ar aplinką teršiančius krovinius, krovos į laivus ir iš laivų veiklą Lietuvos Respublikoje;
2) būti uosto žemės naudotoju;
3) nuosavybės teise ar kito teisėto valdymo pagrindais valdyti ir (ar) eksploatuoti ir atitinkamiems krovos darbams naudoti tik įrangą, kuri būtų techniškai tvarkinga, naudojama ir prižiūrima laikantis gamintojo nurodytų reikalavimų;
4) užtikrinti, kad visi krovos darbus vykdantys specialistai būtų apmokyti atlikti jūrų krovinių krovos darbus pagal ūkio subjekto parengtus jūrų krovinių krovos darbų reikalavimus, įskaitant mokymus pagal krovos įrangos gamintojo instrukcijas; mokymai turi būti vykdomi pagal ūkio subjekto nustatytus mokymų vykdymo planus;
5) turėti Europos Sąjungos valstybėje narėje ar Europos ekonominės erdvės valstybėje įregistruoto banko ar draudimo bendrovės išduotą bendrosios civilinės atsakomybės draudimą, kurio suma ne mažesnė kaip 200 000 eurų;
6) būti sertifikuotas pagal ISO 9001 kokybės vadybos sistemos standartą;
7) užtikrinti, kad terminalai, kuriuose vykdomi biriųjų krovinių, išskyrus grūdus, pakrovimo į sausakrūvius laivus ir iškrovimo iš jų darbai, atitiktų susisiekimo ministro tvirtinamose saugaus sausakrūvio laivo pakrovimo ir iškrovimo taisyklėse nustatytus reikalavimus;
>>> 8) užtikrinti, kad jūrų krovinių krovos darbus atliktų tik šios dalies [[4 punkte]] nustatytus reikalavimus atitinkantys specialistai, nepriklausomai nuo to, ar jie yra įdarbinti ūkio subjekto, ar pasitelkti šio straipsnio 7 dalyje nustatytomis sąlygomis.
5. Ūkio subjektas, siekiantis įgyti ar jau įgijęs teisę vykdyti pavojingųjų ar aplinką teršiančių jūrų krovinių krovos iš laivų ir į laivus veiklą, turi atitikti visus ši […]
1) atitikti reikalavimus, nustatytus šio straipsnio 4 dalyje;
2) užtikrinti, kad visi krovos darbus atliksiantys specialistai būtų supažindinti su pavojingojo ar aplinką teršiančio jūrų krovinio savybėmis ir specifika, nurodytomis š […]
3) turėti Lietuvos Respublikos atliekų tvarkymo įstatymo 4 straipsnio 1 dalyje nurodytą rašytinės formos sutartį dėl atliekų naudojimo ir (ar) šalinimo su atliekų tvarkyt […]
6. Ūkio subjektas, siekiantis įgyti ar jau įgijęs teisę vykdyti jūrininkų įdarbinimo tarpininkavimo arba jūrininkų įdarbinimo laivuose veiklą, turi atitikti visus šiuos r […]
1) vykdyti jūrininkų įdarbinimo tarpininkavimo arba jūrininkų įdarbinimo laivuose veiklą Lietuvos Respublikoje;
2) turėti bendradarbiavimo su laivybos bendrove sutartį dėl jūrininkų įdarbinimo ar kitą dokumentą, patvirtinantį ketinimą sudaryti tokią sutartį; bendradarbiavimo su lai […]
3) užtikrinti, kad vykdant veiklą būtų kaupiami ir tvarkomi duomenys apie ūkio subjekto įdarbintus jūrininkus, ir valstybės institucijų reikalavimu teikti joms šiuos duom […]
4) turėti ūkio subjekte įdarbintą (‑ų) asmenį (‑ų), išmanantį (‑ių) saugios laivybos reikalavimus, susijusius su jūrininkų rengimu, atestavimu, budėjimu laive ir jūrinink […]
5) užtikrinti 2006 m. Konvencijos dėl darbo jūrų laivyboje A1.4 standarto 5 dalies nuostatų įgyvendinimą.
7. Ūkio subjektas, įgijęs teisę vykdyti šio įstatymo 36 straipsnio 4 ir (ar) 5 punktuose nurodytas (‑ą) veiklas (‑ą), turi teisę pasitelkti kito ūkio subjekto darbuotojus […]
1) tarp ūkio subjekto, įgijusio teisę vykdyti šio įstatymo 36 straipsnio 4 ir (ar) 5 punktuose nurodytas (‑ą) veiklas (‑ą), ir kito ūkio subjekto turi būti sudaryta pasla […]
2) krovos darbus vykdantys kito ūkio subjekto specialistai turi atitikti šio straipsnio 4 dalies 4 punkte nustatytus reikalavimus arba būti apmokyti pagal ūkio subjekto,  […]
3) kitas ūkio subjektas turi atitikti šio straipsnio 4 dalies 7 punkto reikalavimus arba ūkio subjekto, įgijusio teisę vykdyti šio įstatymo 36 straipsnio 4 ir (ar) 5 punk […]
4) už kito ūkio subjekto pagal paslaugų teikimo sutartį vykdomą jūrų krovinių krovą iš laivų ir į laivus ir atitiktį šiai veiklai nustatytiems reikalavimams visais atveja […]
8. Pagal šio straipsnio 7 dalyje nustatytas sąlygas kito ūkio subjekto vykdoma jūrų krovinių krovos iš laivų ir į laivus veikla nelaikoma teisės vykdyti šio įstatymo 36 s […]
9. Pagalbiniai krovos darbai, reikalingi ūkio subjekto pagrindinei veiklai vykdyti ir apimantys tik ūkio subjekto gaminių ir (ar) žaliavų krovos darbus, nėra laikomi šio  […]

Cited place: in the same article, shown above.

OLDER EDITION (2023-05-01) of the cited article:
37 straipsnis. Reikalavimai ūkio subjektams, siekiantiems įgyti ar jau įgijusiems teisę vykdyti su saugia laivyba susijusias veiklas
1. Ūkio subjektai, siekiantys įgyti ar jau įgiję teisę vykdyti gelbėjimosi priemonių remonto, tikrinimo ir bandymų veiklą, turi atitikti visus šiuos reikalavimus:
1) vykdyti gelbėjimosi priemonių remonto, tikrinimo ir bandymų veiklą Lietuvos Respublikoje;
2) turėti patalpas, priemones ir įrankius, skirtus atitinkamų gelbėjimosi priemonių techninei priežiūrai, remontui ir bandymams atlikti, atitinkančius tokioms patalpoms,  […]
3) turėti įdarbintų specialistų, gamintojo darbuotojų ar ne trumpesnę kaip 2 metų darbo patirtį turinčių ūkio subjekto darbuotojų, apmokytų atlikti gelbėjimosi priemonių  […]
4) užtikrinti, kad vykdant veiklą būtų vadovaujamasi atitinkamų gelbėjimosi priemonių techninės priežiūros instrukcijomis ir gamintojo patvirtintais techniniais reikalavi […]
5) turėti susitarimus su atitinkamų gelbėjimosi priemonių gamintojais ar jų įgaliotais atstovais dėl prieigos prie atitinkamų remontui, tikrinimui ir bandymams reikalingų […]
6) turėti aprašytas visų gelbėjimosi priemonių remonto, tikrinimo ir bandymų, kuriuos atlieka ūkio subjektas, procedūras. Gelbėjimo valčių ir katerių, jų nuleidimo mechan […]
2. Ūkio subjektai, siekiantys įgyti ar jau įgiję teisę vykdyti laivų priešgaisrinių priemonių remonto, tikrinimo ir bandymų veiklą, turi atitikti visus šiuos reikalavimus […]
1) vykdyti laivų priešgaisrinių priemonių remonto, tikrinimo ir bandymų veiklą Lietuvos Respublikoje;
2) turėti patalpas, priemones ir įrankius, skirtus atitinkamų laivų priešgaisrinių priemonių techninei priežiūrai, remontui ir bandymams atlikti, atitinkančius tokioms pa […]
3) turėti įdarbintų specialistų, gamintojo darbuotojų ar ne trumpesnę kaip 2 metų darbo patirtį turinčių ūkio subjekto darbuotojų, apmokytų atlikti atitinkamų laivų prieš […]
4) turėti atitinkamų laivų priešgaisrinių priemonių techninės priežiūros instrukcijas ir gamintojo patvirtintus techninius reikalavimus, kuriuos turi atitikti suremontuot […]
5) turėti aprašytas laivų priešgaisrinių priemonių remonto, tikrinimo ir bandymų, kuriuos atlieka ūkio subjektas, procedūras;
6) atlikti tik tų laivų priešgaisrinių priemonių remontą, tikrinimą ir bandymus, kurių techninės priežiūros instrukcijas ir gamintojo patvirtintus techninius reikalavimus […]
3. Ūkio subjektai, siekiantys įgyti ar jau įgiję teisę vykdyti navigacinių, radionavigacinių ir radijo ryšio prietaisų remonto, tikrinimo ir bandymų veiklą, turi atitikti […]
1) vykdyti navigacinių, radionavigacinių ir radijo ryšio prietaisų remonto, tikrinimo ir bandymų veiklą Lietuvos Respublikoje;
2) turėti patalpas, priemones ir įrankius, skirtus atitinkamų navigacinių, radionavigacinių ir radijo ryšio prietaisų techninei priežiūrai, remontui ir bandymams atlikti, […]
3) turėti įdarbintų specialistų, gamintojo darbuotojų ar ne trumpesnę kaip 2 metų darbo patirtį turinčių ūkio subjekto darbuotojų, apmokytų atlikti atitinkamų navigacinių […]
4) turėti atitinkamų navigacinių, radionavigacinių ir radijo ryšio prietaisų techninės priežiūros instrukcijas ir gamintojo patvirtintus techninius reikalavimus, kuriuos  […]
5) turėti aprašytas visų navigacinių, radionavigacinių ir radijo ryšio prietaisų remonto, tikrinimo ir bandymų, kuriuos atlieka ūkio subjektas, procedūras;
6) atlikti tik tų navigacinių, radionavigacinių ir radijo ryšio prietaisų remontą, tikrinimą ir bandymus, kurių techninės priežiūros instrukcijas ir gamintojo patvirtintu […]
4. Ūkio subjektai, siekiantys vykdyti ar vykdantys locmanų veiklą, turi atitikti visus šiuos reikalavimus:
1) vykdyti locmanų veiklą Lietuvos Respublikos išskirtinėje ekonominėje zonoje, teritorinėje jūroje ir uostuose;
2) turėti įdarbintų asmenų, turinčių galiojantį locmano liudijimą;
3) turėti įrengtas patalpas, aprūpintas ryšio priemonėmis ryšiui su uosto tarnybomis ir uosto naudotojais palaikyti;
4) turėti ūkio subjekto valdymo schemą, kurioje nustatyti ūkio subjekto ryšiai su uosto laivų eismo tarnyba ir uosto naudotojais;
5) turėti su uostą valdančia įmone sudarytą sutartį dėl uosto laivų eismo reguliavimo sistemų naudojimo.
5. Ūkio subjektai, siekiantys įgyti ar jau įgiję teisę vykdyti jūrų krovinių, išskyrus pavojinguosius ar aplinką teršiančius krovinius, krovos veiklą, turi atitikti visus […]
1) vykdyti jūrų krovinių, išskyrus pavojinguosius ar aplinką teršiančius krovinius, krovos veiklą Lietuvos Respublikoje;
2) turėti uostą valdančios įmonės leidimą naudotis prie nuomojamo uosto žemės sklypo esančiais hidrotechniniais statiniais – krantinėmis, prieplaukomis, plūdriaisiais įre […]
3) turėti atitinkamiems krovos darbams atlikti reikalingą gamintojo sertifikuotą (jeigu gamintojas privalo išduoti sertifikatą) įrangą, kuri būtų techniškai tvarkinga, na […]
4) turėti įdarbintų specialistų, apmokytų atlikti jūrų krovinių krovos darbus pagal ūkio subjekto parengtus reikalavimus, ir mokymų, įskaitant mokymus pagal krovos įrango […]
5) turėti nustatytus jūrų krovinių krovos darbų reikalavimus ir šiuos darbus atliekančių darbuotojų mokymų vykdymo planus;
6) turėti bendrosios civilinės atsakomybės draudimą;
7) būti sertifikuoti pagal ISO 9001 kokybės vadybos sistemos standartą;
8) užtikrinti, kad terminalai, kuriuose vykdomi biriųjų krovinių, išskyrus grūdus, pakrovimo į sausakrūvius laivus ir iškrovimo iš jų darbai, atitiktų susisiekimo ministr […]
9) užtikrinti, kad jūrų krovinių krovos darbus atliktų šios dalies 4 punkte nurodyti specialistai.
6. Ūkio subjektai, siekiantys įgyti ar jau įgiję teisę vykdyti pavojingųjų ar aplinką teršiančių jūrų krovinių krovos veiklą, turi atitikti visus šiuos reikalavimus:
1) atitikti reikalavimus, nustatytus šio straipsnio 5 dalyje;
2) visi krovos darbus atliksiantys darbuotojai turi būti supažindinti su pavojingojo ar aplinką teršiančio jūrų krovinio savybėmis ir specifika, nurodytomis šio įstatymo  […]
3) turėti Lietuvos Respublikos atliekų tvarkymo įstatymo 4 straipsnio 1 dalyje nurodytą rašytinės formos sutartį dėl atliekų naudojimo ir (ar) šalinimo su atliekų tvarkyt […]
7. Ūkio subjektai, siekiantys įgyti ar jau įgiję teisę vykdyti jūrininkų įdarbinimo tarpininkavimo arba jūrininkų įdarbinimo laivuose veiklą, turi atitikti visus šiuos re […]
1) vykdyti jūrininkų įdarbinimo tarpininkavimo arba jūrininkų įdarbinimo laivuose veiklą Lietuvos Respublikoje;
2) turėti bendradarbiavimo su laivybos bendrove sutartį dėl jūrininkų įdarbinimo ar kitą dokumentą, patvirtinantį ketinimą sudaryti tokią sutartį; bendradarbiavimo su lai […]
3) užtikrinti, kad vykdant veiklą būtų kaupiami ir tvarkomi duomenys apie ūkio subjekto įdarbintus jūrininkus, ir valstybės institucijų reikalavimu teikti joms šiuos duom […]
4) turėti ūkio subjekte įdarbintą (-ų) asmenį (-ų), išmanantį (-čių) saugios laivybos reikalavimus, susijusius su jūrininkų rengimu, atestavimu, budėjimu laive ir jūrinin […]
5) užtikrinti 2006 m. Konvencijos dėl darbo jūrų laivyboje A1.4 standarto 5 dalies nuostatų įgyvendinimą.

Cited law (where the old text stands now), 39 straipsnis today:
39 straipsnis. Reikalavimai ūkio subjektams, teikiantiems locmano paslaugas ir (ar) vykdantiems povandeninius techninius darbus uostuose ir jūroje
1. Locmano paslaugas teikiantis ūkio subjektas turi atitikti visus šiuos reikalavimus:
1) vykdyti locmanų veiklą Lietuvos Respublikos išskirtinėje ekonominėje zonoje, teritorinėje jūroje ir uostuose;
2) turėti įdarbintų asmenų, turinčių galiojantį locmano liudijimą;
3) teisėtu pagrindu valdyti įrengtas patalpas, aprūpintas ryšio priemonėmis ryšiui su uosto tarnybomis ir uosto naudotojais palaikyti;
4) turėti ūkio subjekto valdymo schemą, kurioje nustatyti ūkio subjekto ryšiai su uosto laivų eismo tarnyba ir uosto naudotojais;
5) turėti su uostą valdančia įmone sudarytą sutartį dėl uosto laivų eismo reguliavimo sistemų naudojimo.
2. Ūkio subjektas, vykdantis povandeninius techninius darbus uostuose ir jūroje, turi turėti:
1) ūkio subjekto vadovo patvirtintas narų darbų saugos taisykles, kuriose turi būti nustatyta narų darbų planavimo, vykdymo ir vadovavimo jiems tvarka, įrangos techninės priežiūros kontrolės, darbuotojų saugos ir sveikatos reikalavimų užtikrinimo, darbuotojų instruktavimo, mokymo ir žinių tikrinimo tvarka, veiksmų nenumatytomis, avarinėmis situacijomis ir pagalbos suteikimo tvarka;
2) narų komandą (‑as) arba narų stotį (‑is), aprūpintą (-as) reikalinga įranga narų darbams saugiai atlikti; narai povandeninių techninių darbų kvalifikaciją turi būti įgiję bet kurioje Europos Sąjungos valstybėje narėje ar kitoje Europos ekonominės erdvės valstybėje.
3. Povandeninius techninius darbus uostuose ir jūroje draudžiama atlikti narams mėgėjams.
4. Ūkio subjektui vykdyti povandeninius techninius darbus uostuose ir jūroje uždraudžiama, jeigu ūkio subjektas neatitinka šio straipsnio 2 dalyje nustatytų reikalavimų. Apie priimtą sprendimą uždrausti vykdyti povandeninius techninius darbus uostuose ir jūroje, taip pat tokio sprendimo panaikinimą ūkio subjektas informuojamas ne vėliau kaip kitą darbo dieną nuo sprendimo priėmimo Viešojo administravimo įstatymo nustatyta tvarka dienos.
5. Sprendimas panaikinti ūkio subjektui draudimą vykdyti povandeninius techninius darbus uostuose ir jūroje priimamas ne vėliau kaip per 5 darbo dienas nuo dokumentų, kuriais ūkio subjektas įrodo, kad atitinka šio straipsnio 2 dalyje nustatytus reikalavimus, pateikimo dienos.
X SKYRIUS
BENDROJO NAUDOJIMO VANDENS KELIAI, NAVIGACIJOS ĮRENGINIAI

### 31128ebca37c
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „4 punkte“ veda į  saugios laivybos įstatymas 37 str. 4 d. 4 p., bet tekstas, kuris ten buvo 2023-05-01 redakcijoje, dabar yra 39 str. 1 d. 4 p.
Reference: „4 punkte“ at 37 str. 4 d. 8 p.

---

## Civilinis kodeksas
Citing article, whole:
2.55 straipsnis. Filialų reglamentavimas
1. Filialams ir jų veiklai taikomos šios knygos II dalies normos tiek, kiek jos neprieštarauja filialo esmei, ir atsižvelgiant į šiam straipsnyje numatytus ypatumus.
>>> 2. Filialo dokumentuose, nurodytuose šio kodekso 2.44 straipsnyje, turi būti pateikiama analogiška informacija ir apie juridinį asmenį, išskyrus informaciją, nurodytą šio kodekso [[2.44 straipsnio 3 dalyje]], jei filialo steigėjas yra užsienio juridinis asmuo ar kita organizacija.
3. Užsienio juridinis asmuo ar kita organizacija, įregistravę filialą, privalo informuoti juridinių asmenų registrą apie pateiktų registrui juridinio asmens ar kitos organizacijos dokumentų ir duomenų pasikeitimus ir apie juridinio asmens ar kitos organizacijos teisinį statusą, pateikti juridinio asmens, kitos organizacijos ar filialo metinių finansinių ataskaitų rinkinį, jeigu užsienio juridinio asmens ar kitos organizacijos metinių finansinių ataskaitų rinkinys sudaromas vadovaujantis skirtingais, negu taikomi Europos Sąjungoje, reikalavimais ir finansinė atskaitomybė būtina pagal Lietuvos Respublikos įstatymus, taikomus užsienio juridiniam asmeniui ar kitai organizacijai.

Cited law (Civilinis kodeksas), 2.44 straipsnis today:
2.44 straipsnis. Juridinio asmens dokumentuose nurodoma informacija
1. Juridinio asmens dokumentuose, kuriuos jis naudoja turėdamas santykių su kitais subjektais, (raštuose, sąskaitose, prekybos dokumentuose ir t. t.) privalo būti nurodyta:
1) juridinio asmens pavadinimas;
2) juridinio asmens teisinė forma;
3) juridinio asmens buveinė;
4) juridinio asmens Nacionalinės elektroninių siuntų pristatymo naudojant pašto tinklą informacinės sistemos elektroninio pristatymo dėžutės (toliau – elektroninio pristatymo dėžutė) adresas;
5) juridinio asmens kodas;
6) registras, kuriame kaupiami ir saugomi duomenys apie tą juridinį asmenį.
2. Jeigu juridinis asmuo yra bankrutuojantis ar likviduojamas, apie tai taip pat turi būti pažymima šio straipsnio 1 dalyje nurodytuose dokumentuose.
3. Neteko galios nuo 2012-04-14
4. Jei šio straipsnio 1 dalyje nurodytuose dokumentuose yra minimas juridinio asmens kapitalas, tai turi būti nurodomas įstatinis kapitalas ir apmokėto įstatinio kapitalo dydis.
5. Dokumentas privalo būti patvirtintas juridinio asmens antspaudu tik tais atvejais, kai pareiga turėti antspaudą nustatyta juridinio asmens steigimo dokumentuose arba įstatymuose.

### ba2538054dca
Tool says: the cited place of the same law has been repealed.
Details: „2.44 straipsnio 3 dalyje“ → Lietuvos Respublikos civilinio kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo įstatymas. Civilinis kodeksa 2.44 str. 3 d.
Reference: „2.44 straipsnio 3 dalyje“ at 2.55 str. 2 d.

---

## Lietuvos Respublikos žemės įstatymas
Citing article, long: the part in question whole, the rest shortened:
40 straipsnis. Žemės sklypų formavimo ir pertvarkymo projektai
1. Žemės sklypų formavimo ir pertvarkymo projektai rengiami, kai:
1) pagal detaliajame plane (arba vietovės lygmens bendrajame plane, kuriame nustatytas detaliųjų planų teritorijos naudojimo reglamentas), numatančiame tik žemės sklypų f […]
2) keičiama pagrindinė žemės sklypo naudojimo paskirtis ir (ar) būdas, jeigu tai neprieštarauja savivaldybės ar jos dalies bendrajam planui, išskyrus įstatymų nustatytus  […]
3) formuojami žemės sklypai esamiems statiniams ir įrenginiams eksploatuoti pagal Nekilnojamojo turto kadastro informacinėje sistemoje įrašytą jų tiesioginę paskirtį;
4) žemės sklypai padalijami, atidalijami, sujungiami ar perdalijami, išskyrus atvejus, kai tai draudžia įstatymai ar kiti teisės aktai, ir šio straipsnio 11 ir 15 dalyse  […]
5) formuojami valstybinės žemės sklypai esamoms susisiekimo komunikacijoms, aikštėms ir kitoms viešosioms erdvėms, kapinėms, paplūdimiams, parkams, skverams ir kitiems že […]
6) įsiterpęs valstybinės žemės plotas Vyriausybės nustatyta tvarka ir atvejais sujungiamas su besiribojančiu žemės sklypu, jeigu laisvoje valstybinėje žemėje negalima suf […]
7) suformuojami nauji valstybinės žemės sklypai, išskyrus atvejus, kai sklypai formuojami Žemės reformos įstatyme nustatyta tvarka rengiant žemės reformos žemėtvarkos pro […]
8) nustatomi servitutai keičiant ar nustatant papildomus žemės sklypo formavimo ir pertvarkymo projekto sprendinius arba žemės sklypuose, suformuotuose pagal kitus žemės  […]
2. Žemės sklypų formavimo ir pertvarkymo projektų rengimą organizuoja savivaldybės administracijos direktorius.
>>> 3. Teisę inicijuoti žemės sklypų formavimo ir pertvarkymo projektų rengimą turi valstybinės žemės patikėtiniai, Nacionalinė žemės tarnyba šio įstatymo 22 straipsnio 2 dalies 8 punkte nustatytu atveju, ypatingos valstybinės svarbos projektą įgyvendinanti institucija ar jos įgaliotas Žemės paėmimo visuomenės poreikiams įgyvendinant ypatingos valstybinės svarbos projektus įstatymo 3 straipsnio 3 dalyje nurodytas subjektas Žemės paėmimo visuomenės poreikiams įgyvendinant ypatingos valstybinės svarbos projektus įstatymo [[4 straipsnio 22 dalyje]] nustatytu atveju, statinių, prie kurių formuojami žemės sklypai, savininkai, pastatų bendrojo naudojimo objektų valdytojai, privačios žemės savininkai arba valstybinės žemės naudotojai, valstybės ar savivaldybių institucijos ir kiti asmenys, pageidaujantys ir turintys teisę įsigyti nuosavybėn ar nuomoti valstybinės žemės sklypus be aukciono arba juos valdyti patikėjimo teise.
4. Asmenys, turintys teisę inicijuoti žemės sklypų formavimo ir pertvarkymo projektų rengimą, prašymus leisti rengti žemės sklypų formavimo ir pertvarkymo projektus patei […]
5. Jeigu per žemės sklypų formavimo ir pertvarkymo projektų rengimą ir įgyvendinimą reglamentuojančiuose teisės aktuose nustatytus terminus žemės sklypų formavimo ir pert […]
6. Žemės sklypų formavimo ir pertvarkymo projekto suderinimai galioja nuo sprendimo pradėti rengti žemės sklypų formavimo ir pertvarkymo projektą priėmimo dienos, viso pr […]
7. Žemės sklypų formavimo ir pertvarkymo projektų finansavimo, rengimo, derinimo, visuomenės informavimo ir šių projektų tikrinimo ir tvirtinimo, keitimo ir koregavimo tv […]
8. Formuojant arba pertvarkant žemės sklypus, laikomasi šių reikalavimų:
1) prie statinio ar įrenginio formuojamas tik vienas žemės sklypas, reikalingas statiniui ar įrenginiui eksploatuoti pagal Nekilnojamojo turto kadastro informacinėje sist […]
2) kaip atskiras žemės sklypas neformuojami žemės plotai, kuriuos užima elektros linijų stulpai ir kiti inžinerinės infrastruktūros objektai, kuriems aptarnauti reikaling […]
3) žemės sklypai perdalijami, kai keičiant bendrą ribą tarp gretimų žemės sklypų negalima formuoti racionalaus dydžio atidalijamo žemės sklypo.
9. Žemės sklypų formavimo ar pertvarkymo projektas svarstomas ir tvirtinamas šia tvarka:
1) parengtam projektui turi raštu pritarti projekto rengimą inicijavę asmenys, žemės sklypo savininkai;
2) apie projekto rengimą visuomenė informuojama Žemės sklypų formavimo ir pertvarkymo projektų rengimo taisyklėse nustatyta tvarka;
3) projektas turi būti suderintas Žemės sklypų formavimo ir pertvarkymo projektų rengimo taisyklėse nustatyta tvarka;
4) suderintus ir Nacionalinės žemės tarnybos patikrintus žemės sklypų formavimo ir pertvarkymo projektus tvirtina meras ar jo įgaliotas savivaldybės administracijos direk […]
10. Patvirtinus žemės sklypų formavimo ir pertvarkymo projektą, Nekilnojamojo turto kadastro įstatyme nustatyta tvarka atliekami kadastriniai matavimai.
11. Du bendrą ribą turintys žemės sklypai gali būti perdalijami nerengiant žemės sklypų formavimo ir pertvarkymo projekto, kai tai neprieštarauja teritorijų planavimo dok […]
12. Pagal žemės sklypų formavimo ir pertvarkymo projektą suformuoti žemės sklypai, daiktinės teisės į juos, šių teisių suvaržymai ir įstatymų nustatyti juridiniai faktai  […]
13. Žemės sklypų formavimo ir pertvarkymo projektai keičiami, kai projekto iniciatorius (-iai) pageidauja pakeisti projekto sprendinius visoje pagal projektą suplanuotoje […]
14. Žemės sklypų formavimo ir pertvarkymo projektai gali būti koreguojami keičiant ir (ar) nustatant papildomus sprendinius pagal šiuos projektus suplanuotų teritorijų da […]
15. Žemės sklypų formavimo ir pertvarkymo projektai nerengiami:
1) teritorijoms (išskyrus laisvųjų ekonominių zonų ar pramonės parkų teritorijas), kurios patenka į detaliaisiais planais (arba vietovės lygmens bendraisiais planais, kur […]
2) siekiant padalyti, atidalyti ar perdalyti žemės sklypus naujų statinių statybai, kai Teritorijų planavimo įstatyme nustatytais atvejais turi būti rengiami detalieji pl […]

Cited law (Lietuvos Respublikos žemės paėmimo visuomenės poreikiams įgyvendinant ypatingos valstybinės svarbos projektus įstatymas), 4 straipsnis today:
4 straipsnis. Žemės paėmimo visuomenės poreikiams inicijavimas
1. Kai ketinama žemę paimti visuomenės poreikiams šio įstatymo 3 straipsnio 1 dalies 1 punkte nustatytu atveju, projektą įgyvendinanti institucija kreipiasi į Vyriausybę  […]
2. Vyriausybė išnagrinėja prašymą bei pateiktus dokumentus ir nustato, ar prašymas atitinka šio įstatymo reikalavimus. Jeigu prašymas atitinka šio įstatymo reikalavimus,  […]
1) žemės sklypo (sklypų) savininkas (savininkai) neturi teisės perleisti, įkeisti ar kitaip suvaržyti daiktinių teisių į specialiajame plane nurodytą (nurodytus) žemės sk […]
2) specialiajame plane nurodytame (nurodytuose) žemės sklype (sklypuose) gali būti atliekami statybiniai tyrimai. Žemės savininkas (savininkai) ir (ar) kitas naudotojas ( […]
2^1. Įsigaliojus Vyriausybės nutarimui patvirtinti specialųjį planą ir (ar) pradėti žemės paėmimo visuomenės poreikiams procedūrą, žemės sklypo (sklypų) savininkas (savin […]
2^2. Įsigaliojus Vyriausybės nutarimui patvirtinti specialųjį planą ir (ar) pradėti žemės paėmimo visuomenės poreikiams procedūrą, projektą įgyvendinanti institucija ar j […]
3. Kai įgyvendinamas karinės infrastruktūros pritaikymo ir (ar) sukūrimo ypatingos valstybinės svarbos projektas, žemės paėmimo visuomenės poreikiams procedūros pradžia y […]
4. Įsigaliojus Vyriausybės nutarimui patvirtinti specialųjį planą ir pradėti žemės paėmimo visuomenės poreikiams procedūrą ar Vyriausybės nutarimui dėl karinės infrastruk […]
5. Projektą įgyvendinanti institucija apie įsigaliojusį Vyriausybės nutarimą pradėti žemės paėmimo visuomenės poreikiams procedūrą arba Vyriausybės nutarimą dėl karinės i […]
5^1. Iki žemės paėmimo visuomenės poreikiams projekto patvirtinimo dienos projektą įgyvendinanti institucija inicijuoja kadastrinius matavimus tų planuojamų paimti visuom […]
6. Nuo to momento, kai žemės savininkui ir (ar) kitam naudotojui šio straipsnio 4 dalyje nustatyta tvarka yra pranešta apie Vyriausybės nutarimo pradėti žemės paėmimo vis […]
7. Šio straipsnio 1 dalyje nurodytas specialusis planas gali būti keičiamas arba koreguojamas Teritorijų planavimo įstatyme, specialiojo teritorijų planavimo dokumentų re […]

### 14c3f3bb1d86
Tool says: the cited place does not exist in the other law.
Details: „4 straipsnio 22 dalyje“ → Lietuvos Respublikos žemės paėmimo visuomenės poreikiams įgyvendinant ypatingos valstybinės svarbos projektus  4 str. 22 d.
Reference: „4 straipsnio 22 dalyje“ at 40 str. 3 d.
