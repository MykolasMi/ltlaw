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

## Lietuvos Respublikos valstybės apdovanojimų įstatymas
Citing article, whole:
44 straipsnis. Įstatymų pripažinimas netekusiais galios
¶1 Pripažinti netekusiais galios:
1) Lietuvos Respublikos Vyčio Kryžiaus ordino atkūrimo įstatymą (Žin., 1991, Nr. 3-73);
>>> 2) Lietuvos Respublikos ordinų, medalių ir kitų pasižymėjimo ženklų įstatymą (Žin., 1991, Nr. 29-787);
>>> 3) Lietuvos Respublikos įstatymą „Dėl Sausio 13-osios atminimo medalio įsteigimo ir Lietuvos Respublikos ordinų, medalių ir kitų pasižymėjimo ženklų įstatymo pakeitimo ir papildymo“ (Žin., 1991, Nr. 36-986);
>>> 4) Lietuvos Respublikos įstatymą „Dėl Dariaus ir Girėno medalio įsteigimo bei Lietuvos Respublikos ordinų, medalių ir kitų pasižymėjimo ženklų įstatymo pakeitimo ir papildymo“ (Žin., 1993, Nr. 28-638);
5) Lietuvos Respublikos ordinų, medalių ir kitų pasižymėjimo ženklų įstatymo 133 straipsnio papildymo įstatymą (Žin., 1997, Nr. 67-1675);
6) Lietuvos Respublikos ordinų, medalių ir kitų pasižymėjimo ženklų įstatymo 91 straipsnio papildymo įstatymą (Žin., 1998, Nr. 99-2739);
7) Lietuvos Respublikos ordinų, medalių ir kitų pasižymėjimo ženklų įstatymo 95, 96 ir 97 straipsnių pakeitimo įstatymą (Žin., 2000, Nr. 15-383).

### 1608d8f6618e
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2003-01-16: Lietuvos Respublikos ordinų, medalių ir kitų pasižymėjimo ženklų įstatymas
Register: the cited law is not in force since 2003-01-16.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos ordinų, medalių ir kitų pasižymėjimo ženklų įstatymas; būsena – negalioja; priimtas 1991-09-12; įsigaliojo 1991-09-12; nebegalioja nuo 2003-01-16 (https://e-tar.lt/portal/lt/legalAct/TAR.8E4050F57F92). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos valstybės apdovanojimų įstatymas

### 2950dff8b13b
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2003-01-16: Lietuvos Respublikos ordinų, medalių ir kitų pasižymėjimo ženklų įstatymas
Register: the cited law is not in force since 2003-01-16.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos ordinų, medalių ir kitų pasižymėjimo ženklų įstatymas; būsena – negalioja; priimtas 1991-09-12; įsigaliojo 1991-09-12; nebegalioja nuo 2003-01-16 (https://e-tar.lt/portal/lt/legalAct/TAR.8E4050F57F92). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos valstybės apdovanojimų įstatymas

### ac4a5fc82a29
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2003-01-16: Lietuvos Respublikos ordinų, medalių ir kitų pasižymėjimo ženklų įstatymas
Register: the cited law is not in force since 2003-01-16.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos ordinų, medalių ir kitų pasižymėjimo ženklų įstatymas; būsena – negalioja; priimtas 1991-09-12; įsigaliojo 1991-09-12; nebegalioja nuo 2003-01-16 (https://e-tar.lt/portal/lt/legalAct/TAR.8E4050F57F92). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos valstybės apdovanojimų įstatymas

---

## Lietuvos Respublikos elektros energetikos įstatymas
Citing article, long: the part in question whole, the rest shortened:
15 straipsnis. Licencijuojama veikla elektros energetikos sektoriuje, licencijuojamos veiklos sąlygos ir bendrieji principai
1. Elektros energetikos sektoriuje licencijuojama ši veikla:
1) elektros energijos perdavimo;
2) elektros energijos skirstymo;
3) elektros energijos visuomeninio tiekimo.
2. Veiklos elektros energetikos sektoriuje licencijavimo taisykles (toliau – Licencijavimo taisyklės) tvirtina Vyriausybė.
3. Asmenims, siekiantiems verstis elektros energetikos licencijuojama veikla, licencijos išduodamos vadovaujantis veiklos saugumo, patikimumo ir nediskriminavimo principa […]
4. Elektros energijos perdavimo, skirstymo ir visuomeninio tiekimo veiklos licencijose nurodoma teritorija, kurioje asmenys turi išskirtines licencijoje nurodytos veiklos […]
5. Licencijos išduodamos asmenims, turintiems pakankamus technologinius, finansinius ir vadybinius pajėgumus, leidžiančius tinkamai vykdyti licencijuojamos veiklos sąlyga […]
1) tinklų operatoriai privalo nuosavybės teise, kaip nurodyta šiame įstatyme, ar kitais teisėtais pagrindais valdyti elektros energijos perdavimo ar skirstomuosius tinklu […]
2) pareiškėjo licencijai gauti finansinis pajėgumas įvertinamas pagal jo dvejų paskutinių ataskaitinių finansinių metų balanso ir pelno (nuostolių) ataskaitų duomenis, ku […]
3) pareiškėjas licencijai gauti privalo turėti darbuotojus licencijuojamai veiklai vykdyti ir ataskaitoms rengti, atskirai licencijuojamos veiklos apskaitai tvarkyti, var […]
4) pareiškėjas licencijai gauti privalo atitikti kitus šiame straipsnyje nustatytus reikalavimus, keliamus pareiškėjo technologiniams, finansiniams ar vadybiniams pajėgum […]
6. Elektros energijos perdavimo, skirstymo ir visuomeninio tiekimo veiklos licencijos išduodamos Lietuvos Respublikoje įsteigtam juridiniam asmeniui arba kitos valstybės  […]
7. Asmenys, kurie siekia verstis elektros energijos perdavimo ar skirstymo veikla, privalo turėti teisės aktų nustatyta tvarka išduodamą atestatą ar kitą dokumentą, sutei […]
8. Elektros energijos perdavimo veiklos licencija išduodama asmeniui, atitinkančiam šio straipsnio 5, 6 ir 7 dalyse nustatytus reikalavimus ir nuosavybės teise, kaip nuro […]
>>> 9. Siekiant užtikrinti elektros energijos perdavimo veiklos tęstinumą ir nenutrūkstamumą, iki Tarybos galutinio sprendimo dėl perdavimo sistemos operatoriaus paskyrimo šio įstatymo [[25 straipsnyje]] nustatyta tvarka asmeniui, atitinkančiam šio straipsnio 8 dalyje nustatytus reikalavimus, Taryba išduoda terminuotą elektros energijos perdavimo veiklos licenciją ne ilgesniam kaip 12 mėnesių laikotarpiui. Kai Taryba paskiria perdavimo sistemos operatorių, jam išduodama neterminuota elektros energijos perdavimo veiklos licencija. Išdavus neterminuotą elektros energijos perdavimo veiklos licenciją, šioje dalyje numatyta terminuota veiklos licencija laikoma netekusia galios.
10. Elektros energijos skirstymo veiklos licencija išduodama asmeniui, atitinkančiam šio straipsnio 5, 6 ir 7 dalyse nustatytus reikalavimus ir nuosavybės teise ar kitais […]
11. Asmenys, kurie verčiasi viena iš šio straipsnio 1 dalyje nurodytų licencijuojamos veiklos rūšių, neturi teisės įgalioti kitų asmenų verstis licencijoje nurodyta veikl […]
1) Licencijavimo taisyklėse nustatyta tvarka teikti kompetentingoms valstybės institucijoms ir įstaigoms informaciją, reikalingą įstatymų ir kitų teisės aktų nustatytoms  […]
2) teisės aktų nustatyta tvarka teikti viešuosius interesus atitinkančias paslaugas;
3) užtikrinti vienodas ir nediskriminacines sąlygas visiems vartotojams, tinklų naudotojams ir kitiems rinkos dalyviams;
4) informuoti ir konsultuoti vartotojus ir tinklų naudotojus teisės aktų nustatyta tvarka;
5) užtikrinti, kad būtų atliekamos kitos šiame įstatyme ir kituose teisės aktuose nustatytos pareigos ir būtų laikomasi elektros energetikos sektoriuje vykdomai veiklai k […]
12. Elektros energijos perdavimo ir skirstymo veiklos licencijos turėtojas, be šio straipsnio 11 dalyje nustatytų sąlygų, privalo vykdyti atitinkamai šio įstatymo 31 ir 3 […]
1) derinti su licenciją išdavusia institucija valdomo turto priežiūros ir eksploatavimo, taip pat investicijų į valdomą turtą planus;
2) užtikrinti perdavimo ir skirstymo veiklos nepriklausomumą nuo kitų veiklos rūšių elektros energetikos sektoriuje šiame įstatyme nustatyta tvarka ir sąlygomis, rengti r […]
13. Elektros energijos visuomeninio tiekimo veiklos licencijos turėtojas, be šio straipsnio 11 dalyje nustatytų sąlygų, privalo vykdyti šio įstatymo 43 straipsnyje nustat […]
1) tiekti elektros energiją visuomeninėmis elektros energijos kainomis;
2) tvarkyti atskirą nuo kitų veiklos rūšių elektros energijos visuomeninio tiekimo pajamų ir sąnaudų apskaitą, rengti reguliuojamosios veiklos ataskaitas, užtikrinti, kad […]
3) nepirkti elektros energijos importui į Lietuvos Respubliką, prekybai ar tiekimui vartotojams iš asmenų, prekiaujančių elektros energija, pagaminta trečiojoje šalyje, k […]
14. Šio straipsnio 1 dalyje nurodytos veiklos licencijas išduoda, sustabdo jų galiojimą, panaikina galiojimo sustabdymą, panaikina licencijų galiojimą, keičia, tikslina i […]

### 6e697f45ee1b
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 15 str. 9 d. siunčia į 25 str., o 25 str. 2 d. ( elektros energetikos įstatymas) siunčia atgal į 15 str. 9 d.
Reference: „25 straipsnyje“ at 15 str. 9 d.
The other provision (25 str. 2 d.): Iki perdavimo sistemos operatoriaus paskyrimo šiame straipsnyje nustatyta tvarka ir sąlygomis gali būti išduodama terminuota elektros energijos perdavimo veiklos licencija, kaip nurodyta šio įstatymo 15 straipsnio 9 dalyje.
Adopted / register number of the citing law: Lietuvos Respublikos elektros energetikos įstatymas

---

## Lietuvos Respublikos baudžiamojo kodekso, patvirtinto 2000 m. rugsėjo 26 d. įstatymu Nr. VIII-1968, Baudžiamojo proceso kodekso, patvirtinto 2002 m. kovo 14 d. 
Citing article, whole:
24 straipsnis. Lygtinio paleidimo iš laisvės atėmimo vietų taikymas
>>> 1. Asmenims, lygtinai paleistiems iš laisvės atėmimo vietų pagal senojo Baudžiamojo kodekso [[54^2 ar 54^3 straipsnį]], nustatyti įpareigojimai, pareigos ir draudimai vykdomi ir po Bausmių vykdymo kodekso įsigaliojimo, kol pasibaigs paskirtos bausmės laikas.
2. Jeigu asmuo, lygtinai paleistas iš laisvės atėmimo vietos pagal senojo Baudžiamojo kodekso 54^3 straipsnį, per paskirtos bausmės laiką po naujojo Baudžiamojo kodekso ir Bausmių vykdymo kodekso įsigaliojimo neatlygina likusios nusikaltimu padarytos materialinės žalos dalies, teismas šį asmenį pasiunčia atlikti likusią laisvės atėmimo bausmės dalį.
3. Jeigu asmuo, lygtinai paleistas iš laisvės atėmimo vietos pagal senojo Baudžiamojo kodekso 54^2 ar 54^3 straipsnį, per neatliktos bausmės dalies laiką po naujojo Baudžiamojo kodekso ir Bausmių vykdymo kodekso įsigaliojimo padaro naują nusikalstamą veiką, teismas šiam asmeniui bausmę skiria vadovaudamasis naujojo Baudžiamojo kodekso 64 straipsnio taisyklėmis.

### 30b9effda4e2
Tool says: the reference is older than the law that has this title today.
Details: „54^2 ar 54^3 straipsnį“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas 54^2
Reference: „54^2 ar 54^3 straipsnį“ at 24 str. 1 d.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos baudžiamojo kodekso, patvirtinto 2000 m. rugsėjo 26 d. įstatymu Nr. VIII-1968, Baudžiamojo proceso kodekso, patvirtinto 2002 m. kovo 14 d. įstatymu Nr. IX-785, ir Bausmių vykdymo 

---

## Lietuvos Respublikos žvalgybos kontrolierių įstatymas
Citing article, whole:
6 straipsnis. Žvalgybos kontrolieriui keliami reikalavimai
>>> ¶1 Žvalgybos kontrolieriumi skiriamas nepriekaištingos reputacijos, kaip tai apibrėžta Lietuvos Respublikos valstybės tarnybos įstatyme, Lietuvos Respublikos pilietis, įgijęs magistro kvalifikacinį laipsnį arba kvalifikaciją, įgyjamą baigus vientisąsias studijas, ne mažesnę kaip 10 metų patirtį vykdant veiklą, susijusią su nacionaliniu saugumu ir gynyba ir (arba) žmogaus teisių ir laisvių apsauga, ir atitinkantis teisės aktuose nustatytus reikalavimus, būtinus išduodant leidimą dirbti ar susipažinti su įslaptinta informacija, žymima slaptumo žyma „Visiškai slaptai“. Žvalgybos kontrolieriumi skiriamas asmuo, kuris iki jo kandidatūros pateikimo Seime dienos pastaruosius 5 metus nebuvo valstybės politiku.

### e5f9df95d0e0
Tool says: a term is said to be defined in a law that does not define it.
Details: Sąvoka „Žvalgybos kontrolieriumi skiriamas nepriekaištingos reputacijos“ apibrėžiama pagal  valstybės tarnybos įstatymas, bet tarp ten apibrėžtų sąvokų tokios nerasta
A possible definition in the cited law: ['heading', '5 str.']
Every line of the cited law that uses the term in a defining sentence: 4. Lietuvos Respublikos Seimo, Respublikos Prezidento ar Lietuvos Respublikos Vyriausybės paskirtiems valstybės institucijų ir įstaigų vadovams – valstybės pareigūnams, kitiems Seimo, Respublikos Prezidento, Vyriausybės ar Lietuvos Respublikos Ministro Pirmininko paskirtiems valstybės pareigūnams, valstybinių (nuolatinių) komisijų ir tarybų pirmininkams, jų pavaduotojams ir nariams, taip pat pagal specialiuosius įstatymus įsteigtų komisijų, tarybų, fondų valdybų pirmininkams ir nariams mutatis mutandis taikomi šio įstatymo 5 straipsnis (tiek, kiek jų nepriekaištingos reputacijos nereglamentuoj […] | 2. Valstybės tarnautojas arba asmuo, pretenduojantis tapti valstybės tarnautoju, nelaikomas nepriekaištingos reputacijos, jeigu jis: | 3. Įstaigų vadovams ar asmenims, pretenduojantiems tapti įstaigų vadovais, taikomi griežtesni nepriekaištingos reputacijos reikalavimai – šio straipsnio 2 dalyje nustatyti terminai pailginami vienais metais. | 1) jeigu iš Lietuvos Respublikos korupcijos prevencijos įstatymo nustatytais atvejais ir tvarka pateiktos informacijos, iš Viešojo sektoriaus darbuotojų registro informacinės sistemos gautos informacijos apie asmenis, atleistus iš valstybės tarnautojo pareigų už šiurkštų tarnybinį nusižengimą ar pripažintus padariusiais tarnybinį nusižengimą, už kurį jiems turėtų būti skirta tarnybinė nuobauda – atleidimas iš pareigų, iš asmens, siekiančio tapti valstybės tarnautoju, užpildytos deklaracijos ar kitų duomenų, gautų šio įstatymo 5 straipsnio 5 dalyje nustatyta tvarka, paaiškėja, kad jis neatitink […] | 1. Už nepriekaištingą tarnybinių pareigų atlikimą valstybės tarnautojus į pareigas priimantis asmuo, o kai valstybės tarnautoją į pareigas priima Vyriausybė arba savivaldybės taryba, – atitinkamai Ministras Pirmininkas arba savivaldybės taryba gali skatinti šio įstatymo ir kitų teisės aktų nustatyta tvarka. | 18) iš Korupcijos prevencijos įstatymo nustatytais atvejais ir tvarka pateiktos informacijos, iš Viešojo sektoriaus darbuotojų registro informacinės sistemos gautos informacijos apie asmenis, atleistus iš valstybės tarnautojo pareigų už šiurkštų tarnybinį nusižengimą ar pripažintus padariusiais tarnybinį nusižengimą, už kurį jiems turėtų būti skirta tarnybinė nuobauda – atleidimas iš pareigų, iš kitų duomenų, gautų šio įstatymo 5 straipsnio 5 dalyje nustatyta tvarka, paaiškėja, kad valstybės tarnautojas neatitinka nepriekaištingos reputacijos reikalavimų;
Adopted / register number of the citing law: Lietuvos Respublikos žvalgybos kontrolierių įstatymas

---

## Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymas
Citing article, long: the part in question whole, the rest shortened:
79 straipsnis. Netekę galios įstatymai
Įsigaliojus šiam įstatymui, pripažinti netekusiais galios:
1) Lietuvos Respublikos savanoriškosios krašto apsaugos tarnybos įstatymas (Žin., 1991, Nr.4-106);
2) Lietuvos Respublikos krašto apsaugos tarnybos įstatymas (Žin., 1996, Nr. 101-2302);
3) Lietuvos Respublikos krašto apsaugos tarnybos įstatymo 6 straipsnio pakeitimo įstatymas (Žin., 1997, Nr.30-705);
>>> 4) Lietuvos Respublikos krašto apsaugos tarnybos įstatymo 40 straipsnio įgyvendinimo įstatymas (Žin., 1997, Nr.41-990).
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
RESPUBLIKOS PREZIDENTAS VALDAS ADAMKUS
Lietuvos Respublikos
krašto apsaugos sistemos organizavimo
ir karo tarnybos įstatymo
1 priedas
profesinės karo tarnybos karių tarnybiniO atlyginimO KOEFICIENTAI
Eil. Nr.
Karių laipsniai
Koeficientas (pareiginės algos (atlyginimo) baziniais dydžiais)
tarnybos metai pagal laipsnį
1-ieji
2-ieji
3-ieji
4-ieji
5-ieji ir tolesni
1.
Generolas, admirolas
3,72
3,72
3,72
3,72
3,72
2.
Generolas leitenantas, viceadmirolas
3,48
3,51
3,51
3,51
3,51
3.
Generolas majoras, kontradmirolas
3,16
3,19
3,19
3,19
3,19
4.
Brigados generolas, flotilės admirolas
2,86
2,89
2,89
2,89
2,89
5.
Pulkininkas, jūrų kapitonas
2,49
2,52
2,55
2,58
2,58
6.
Pulkininkas leitenantas, komandoras
2,13
2,16
2,19
2,22
2,25
7.
Majoras, komandoras leitenantas
1,87
1,90
1,93
1,96
1,99
8.
Kapitonas, kapitonas leitenantas
1,63
1,65
1,67
1,69
1,69
9.
Vyresnysis leitenantas
1,46
1,48
1,50
1,50
1,50
10.
Leitenantas
1,22
1,24
1,24
1,24
1,24
11.
Seržantas majoras, vyresnysis laivūnas
1,81
1,84
1,87
1,87
1,87
12.
Viršila, laivūnas
1,52
1,54
1,56
1,56
1,56
13.
Štabo seržantas, štabo laivūnas, štabo seržantas specialistas, štabo laivūnas specialistas
1,36
1,38
1,40
1,40
1,40
14.
Vyresnysis seržantas, vyresnysis seržantas specialistas
1,25
1,27
1,29
1,29
1,29
15.
Seržantas, seržantas specialistas
1,12
1,14
1,14
1,14
1,14
16.
Grandinis
1,06
1,08
1,08
1,08
1,08
17.
Vyresnysis eilinis, vyresnysis jūreivis
0,97
0,97
0,97
0,97
0,97
18.
Eilinis, jūreivis
0,89
0,89
0,89
0,89
0,89
19.
Jaunesnysis eilinis, jaunesnysis jūreivis
0,87
0,87
0,87
0,87
0,87
_______________________
Priedo pakeitimai:
Lietuvos Respublikos
krašto apsaugos sistemos organizavimo
ir karo tarnybos įstatymo
2 priedas
PROFESINĖS KARO TARNYBOS KARIŲ TIESIOGIAI VYKDOMOS PAREIGOS, SUSIJUSIOS SU YPATINGA SPECIFIKA, UŽDUOTYS, KURIOMS ATLIKTI REIKIA YPATINGOS PSICHOLOGINĖS IR FIZINĖS IŠTVERM […]
1. Profesinės karo tarnybos karių tiesiogiai vykdomos pareigos, susijusios su ypatinga specifika
Koeficientas (pareiginės algos (atlyginimo) baziniais dydžiais)
1.1. Specialiosios operacijos ir karinis rengimasis joms
0,27– 0,57
1.2. Specialiosios žvalgybos ir karinis rengimasis joms
0,27–0,32
1.3. Skrydžiai orlaivio įgulos sudėtyje
0,11–0,21
1.4. Pratybos ir kovinis budėjimas kartu su laivo įgula
0,11–0,21
1.5. Nardymas ir kiti veiksmai po vandeniu
0,11–0,21
1.6. Išminavimo ir sprogdinimo darbai
0,11–0,21
1.7. Šuoliai parašiutu
0,11–0,21
1.8. Nusileidimas iš sraigtasparnių virve
0,11–0,21
1.9. Nusileidimas virve nuo aukštų objektų / kopimas virve į juos
0,11–0,21
1.10. Laivų šturmas (iš vandens)
0,11–0,21
1.11. Persikėlimas per gilias (nuo 2 m) vandens kliūtis
0,11–0,21
1.12. Tiesioginis Lietuvos Respublikos oro erdvės stebėjimas, ginkluotės valdymas ir kontroliavimas kovinio budėjimo metu
0,11–0,21
2. Užduotys, kurioms atlikti reikia ypatingos psichologinės ir fizinės ištvermės
Koeficientas
(pareiginės algos (atlyginimo) baziniais dydžiais)
2.1. Lauko pratybos kareivinių režimu
0,8
2.2. Pagalba kitoms valstybės ir savivaldybių institucijoms
0,32
2.3. Tarnyba kareivinių režimu aukštesniu negu įprastiniu budrumo lygiu
0,27
2.4. Budėjimas greitojo reagavimo pajėgose
0,11
2.5. Budėjimas taikos meto užduočių vykdymo pajėgose
0,11
2.6. Tarnybinių užduočių vykdymas ne trumpiau nei 5 tarnybos dienas kitoje tarnybos vietovėje Lietuvos Respublikoje
0,11
_______________________
Papildyta priedu:
Priedo pakeitimai:
Lietuvos Respublikos
krašto apsaugos sistemos organizavimo
ir karo tarnybos įstatymo
3 priedas
PROFESINĖS KARO TARNYBOS KARIŲ, KARIŲ SAVANORIŲ AR KITŲ SAVANORIŠKOS NENUOLATINĖS KARO TARNYBOS KARIŲ KIEKVIENŲ
5 METŲ TARNYBOS IŠMOKŲ DYDŽIAI
Eil.
Nr.
Ištarnauta metų pagal profesinės karo tarnybos arba kario savanorio ir kitą savanoriškos nenuolatinės karo tarnybos sutartį
Paskutinių 5 metų profesinės karo tarnybos karių, karių savanorių ar kitų savanoriškos nenuolatinės karo tarnybos karių išmokų koeficientai (baziniais dydžiais), priklaus […]
profesinės karo tarnybos karių išmokų dydžiai
karių savanorių ir kitų savanoriškos nenuolatinės karo tarnybos karių išmokų dydžiai
puikiai
labai gerai
gerai
puikiai
labai gerai
gerai
1.
5 metai
3,13
2,09
1,05
0,63
0,42
0,21
2.
10 metų
3,34
2,30
1,26
0,84
0,63
0,42
3.
15 metų
3,55
2,51
1,46
1,05
0,84
0,63
4.
20 metų
3,76
2,71
1,67
1,26
1,05
0,84
5.
25 metai
3,96
2,92
1,88
1,46
1,26
1,05
6.
30 metų
4,17
3,13
2,09
1,67
1,46
1,26
7.
35 metai
4,38
3,34
2,30
1,88
1,67
1,46
8.
40 metų
4,59
3,55
2,51
2,09
1,88
1,67
____________________
Papildyta priedu:
Priedo pakeitimai:
Pakeitimai:
1.
Lietuvos Respublikos Seimas, Įstatymas
LIETUVOS RESPUBLIKOS KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 14, 36, 55 STRAIPSNIŲ PAPILDYMO ĮSTATYMAS
2.
Lietuvos Respublikos Seimas, Įstatymas
LIETUVOS RESPUBLIKOS KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 2, 3, 10, 11, 13, 25, 26, 28, 31, 34, 38, 39, 40, 43, 45, 46, 48, 50, 53, 54, 55, 56, […]
3.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 11, 20, 21, 25, 36, 38, 39, 40, 42, 63, 71, 72, 73, 74, 75, 77(1) STRAIPSNIŲ PAKEITIMO IR PAPILDYMO ĮSTATY […]
4.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 3, 14 IR 18 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Šis įstatymas įsigalioja nuo 2000 m. lapkričio 1 d.
5.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 38 STRAIPSNIO PAKEITIMO ĮSTATYMAS
6.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 9 STRAIPSNIO PAPILDYMO ĮSTATYMAS
7.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 2, 5, 7, 9, 10, 18, 31, 42, 48, 59, 60, 61, 68, 72 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
8.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 66 IR 67 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Šis Įstatymas įsigalioja kartu su Lietuvos Respublikos baudžiamuoju kodeksu (Žin., 2000, Nr. 89-2741) ir Lietuvos Respublikos baudžiamojo proceso kodeksu (Žin., 2002, Nr. […]
9.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 10, 13, 25, 55, 60, 71, 72, 73, 74, 75, 77(1) STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
10.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 2 STRAIPSNIO PAKEITIMO ĮSTATYMAS
11.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBĖS TARNYBOS ĮSTATYMO, VIDAUS TARNYBOS STATUTO, BIUDŽETINIŲ ĮSTAIGŲ ĮSTATYMO, DIPLOMATINĖS TARNYBOS ĮSTATYMO, KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS […]
Šis įstatymas įsigalioja nuo 2005 m. sausio 1 d.
12.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 2, 3, 5, 7, 9, 10, 11, 12, 13, 14, 16, 20, 21, 28, 34, 36, 38, 39, 42, 44, 45, 49, 52, 53, 54, 55, 62, 67, […]
13.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 68 STRAIPSNIO PAKEITIMO ĮSTATYMAS
Šis įstatymas įsigalioja nuo 2005 m. kovo 1 d.
Jeigu profesinės karo tarnybos kariams, esantiems vaiko priežiūros, kol jam sueis vieni metai, atostogose, pagal šio įstatymo nuostatas apskaičiuota 70 procentų vidutinio […]
14.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 59 STRAIPSNIO PAKEITIMO IR PAPILDYMO ĮSTATYMAS
15.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 13, 23 IR 24 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
16.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 77(1) STRAIPSNIO PAKEITIMO ĮSTATYMAS
17.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 2, 7, 10, 16, 18, 21, 24, 28, 36, 46, 49, 50, 52, 53, 56, 59, 65, 67, 68, 77(1) STRAIPSNIŲ, PENKTOJO SKIRS […]
Šis įstatymas įsigalioja nuo 2006 m. liepos 1 d., išskyrus šio straipsnio 2 dalyje nurodytas nuostatas.
Šio įstatymo 5 straipsnis įsigalioja nuo 2006 m. spalio 1 d.
Įsigaliojus šiam įstatymui, profesinės karo tarnybos kariams, esantiems vaiko priežiūros, kol jam sueis vieni metai, atostogose, apskaičiuotos sumos perskaičiuojamos vado […]
18.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 77(1) STRAIPSNIO PAKEITIMO ĮSTATYMAS
19.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 22, 72 IR 73 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO ĮSTATYMAS
20.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 68 STRAIPSNIO PAKEITIMO IR PAPILDYMO ĮSTATYMAS
Šis įstatymas įsigalioja 2008 m. sausio 1 d.
Įsigaliojus šiam įstatymui, profesinės karo tarnybos kariams iki tol mokama išmoka pagal Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstat […]
Profesinės karo tarnybos kariams, esantiems vaiko priežiūros atostogose (nepaisant to, ar vaiko priežiūros atostogos tęsiamos, ar suteikiamos iš naujo), kuriems išmokos m […]
21.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 28, 34 IR 41 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
22.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 9, 10, 11, 13, 14, 15, 16, 52, 54 IR 57 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
23.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 2, 5, 12, 18 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO BEI ĮSTATYMO PAPILDYMO 18(1) STRAIPSNIU ĮSTATYMAS
Šis įstatymas įsigalioja 2009 m. sausio 1 d.
24.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 68 STRAIPSNIO PAKEITIMO ĮSTATYMAS
Šis įstatymas įsigalioja 2008 m. liepos 1 d.
Profesinės karo tarnybos kariams, kuriems išmokų mokėjimas vaiko priežiūros atostogų laikotarpiu buvo nutrauktas dėl to, kad jiems buvo paskirta tokia išmoka už kitą vaik […]
25.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 7, 9, 10 IR 15 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Šis įstatymas įsigalioja 2009 m. liepos 1 d.
26.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 3, 9, 14 IR 42 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Šis įstatymas įsigalioja 2010 m sausio 1 d.
28.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 18 STRAIPSNIO PAKEITIMO ĮSTATYMAS
Šis įstatymas įsigalioja 2010 m. liepos 1 d.
29.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 2, 3, 10, 11, 16, 17, 18, 21, 22, 28, 29, 31, 32, 33, 34, 36, 38, 42, 44, 45, 50, 52, 53, 54, 55, 59, 62,  […]
Šio įstatymo 12, 14, 20, 22, 23, 24 straipsniai, 25 straipsnio 1 dalis, 34 ir 35 straipsniai įsigalioja 2011 m. sausio 1 d.
Šio įstatymo 31 straipsnis įsigalioja 2012 m. sausio 1 d.
30.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 68 STRAIPSNIO PAKEITIMO ĮSTATYMAS
Šio įstatymo nuostatos dėl nėštumo ir gimdymo atostogų, tėvystės atostogų ir vaiko priežiūros atostogų laikotarpiais pareigūnams mokamų išmokų įsigalioja 2011 m. liepos 1 […]
Šio įstatymo nuostatos dėl laikinojo nedarbingumo laikotarpiu pareigūnams mokamų išmokų įsigalioja 2010 m. rugpjūčio 1 d.
Šio įstatymo nuostatos taikomos po šio įstatymo įsigaliojimo skiriamoms išmokoms.
31.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 48 STRAIPSNIO PAKEITIMO ĮSTATYMAS
32.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 9, 10, 13, 14, 54, 57 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO IR 15 STRAIPSNIO PRIPAŽINIMO NETEKUSIU GALIOS ĮSTA […]
33.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 9 STRAIPSNIO PAKEITIMO ĮSTATYMAS
Šis įstatymas įsigalioja 2011 m. liepos 1 d.
34.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 2, 10, 11, 13, 17, 21, 22, 23, 28, 29, 30, 31, 32, 34, 36, 37, 38, 44, 47, 48, 49, 50, 54, 55, 59, 60, 62, […]
Šis įstatymas, išskyrus 38 straipsnį, įsigalioja 2011 m. rugsėjo 1 d.
35.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 38 IR 43 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
36.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 68 STRAIPSNIO PAKEITIMO ĮSTATYMAS
Šio įstatymo nuostatos taikomos apskaičiuojant ligos pašalpas nuo 2012 m. sausio 1 d.
37.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 2, 3, 9, 10, 25, 60, 63, 72, 73, 74 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO BEI 77(1) STRAIPSNIO PRIPAŽINIMO NET […]
Šio įstatymas įsigalioja 2013 m. sausio 1 d.
38.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 2, 9, 20, 36, 50, 55, 59, 60, 63, 64, 65, 68, 71, 72, 77, 77(2) STRAIPSNIŲ PAKEITIMO IR PAPILDYMO IR ĮSTAT […]
Šis įstatymas, išskyrus 19 straipsnio 3 ir 4 dalis, įsigalioja 2013 m. sausio 1 d.
Šio įstatymo 19 straipsnio 3 dalis įsigalioja įsigaliojus šio įstatymo 19 straipsnio 4 dalyje numatytam (numatytiems) įstatymui (įstatymams).
39.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 68 STRAIPSNIO PAKEITIMO ĮSTATYMAS
40.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 36 STRAIPSNIO PAKEITIMO ĮSTATYMAS
Profesinės karo tarnybos kariai, kuriems iki šio įstatymo įsigaliojimo, vadovaujantis Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo […]
41.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 42 IR 43 STRAIPSNIŲ PAPILDYMO IR PAKEITIMO ĮSTATYMAS
42.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 69 STRAIPSNIO PAKEITIMO IR PAPILDYMO ĮSTATYMAS
Šis įstatymas, išskyrus 3 straipsnį, įsigalioja 2014 m. sausio 1 d.
43.
Lietuvos Respublikos Seimas, Įstatymas
LIETUVOS RESPUBLIKOS KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO NR. VIII-723 8 STRAIPSNIO PAKEITIMO ĮSTATYMAS
*** Pabaiga ***
Konstitucinio Teismo nutarimai:
1.
Lietuvos Respublikos Konstitucinis Teismas, Nutarimas
2002-07-02, Žin., 2002, Nr. 69-2832 (2002-07-05)
DĖL LIETUVOS RESPUBLIKOS KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 48 STRAIPSNIO 2 DALIES ATITIKTIES LIETUVOS RESPUBLIKOS KONSTITUCIJAI
Pakeitimai:
1.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 38, 45, 70 ir 73 straipsnių pakeitimo įstatymas
2.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 67 straipsnio pakeitimo įstatymas
3.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 3 ir 14 straipsnių pakeitimo įstatymas
4.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 10, 18 ir 25 straipsnių pakeitimo įstatymas
5.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 73, 74 ir 75 straipsnių pakeitimo ir 77 straipsnio pripažinimo netekusiu […]
6.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 67 straipsnio pakeitimo įstatymas
7.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 64 ir 68 straipsnių pakeitimo įstatymas
8.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 46 straipsnio pakeitimo įstatymas
9.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 26 ir 72 straipsnių pakeitimo įstatymas
10.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 13, 18, 20, 28, 29, 31, 35, 38, 54, 56, 59, 60, 61, 62, 63, 65, 65-1, 67 […]
11.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 65 ir 65-1 straipsnių pakeitimo įstatymas
12.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 56 straipsnio pakeitimo įstatymas
13.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 42 straipsnio pakeitimo įstatymas
14.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 2, 35, 42, 44, 49, 59, 60, 61, 62, 63, 64, 65-1, 69 straipsnių pakeitimo […]
15.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 10-1, 11 ir 59 straipsnių pakeitimo įstatymas
16.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 65, 66, 67, 68, 70 ir 72 straipsnių pakeitimo įstatymas
17.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 2, 12, 13, 18, 20, 21, 28, 29, 44, 53, 55, 59, 62, 65, 65-1, 67, 68 ir 7 […]
18.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 65, 66, 67, 68, 70 ir 72 straipsnių pakeitimo įstatymo Nr. XII-2510 7 st […]
19.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 2, 31, 32, 32-1, 35, 36, 45, 47, 53, 54, 60, 63-1, 64 straipsnių pakeiti […]
20.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 3, 9, 10, 11, 13, 14, 54 ir 57 straipsnių pakeitimo įstatymas
21.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 10 straipsnio pakeitimo įstatymas
22.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 3 straipsnio pakeitimo įstatymas
23.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 1, 10, 42, 58, 59, 60, 61, 63, 65, 65-1, 67, 68, 69, 70, 72, 77-2 straip […]
24.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 63 straipsnio pakeitimo įstatymas
25.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 1, 10, 42, 58, 59, 60, 61, 63, 65, 65-1, 67, 68, 69, 70, 72, 77-2 straip […]
26.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 60, 61-1 ir 67 straipsnių pakeitimo įstatymas
27.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 1, 2, 5, 9, 10, 25, 60, 61-1, 63, 65, 65-1 straipsnių ir šeštojo skirsni […]
28.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 42 straipsnio pakeitimo įstatymas
29.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 2 ir 18 straipsnių pakeitimo įstatymas
30.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 10, 10-1 ir 11 straipsnių pakeitimo įstatymas
31.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 2, 8, 10, 10-1, 13, 21, 22, 23, 28, 29, 32-1, 34, 35, 36, 37, 38, 43, 44 […]
32.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr.VIII-723 3, 14 ir 18 straipsnių pakeitimo įstatymas
33.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 papildymo 5-1 straipsniu ir 65 straipsnio pakeitimo įstatymas
34.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 3, 9, 59, 60 ir 69 straipsnių pakeitimo ir Įstatymo papildymo 10-2 strai […]
35.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 3, 12, 13, 14, 17, 21, 23 ir 67 straipsnių pakeitimo įstatymas
36.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 40 ir 48 straipsnių pakeitimo įstatymas
37.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 3 ir 12 straipsnių pakeitimo įstatymas
38.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 2, 9, 20, 35, 43, 51, 63, 63-1, 64, 67 ir 68 straipsnių pakeitimo įstaty […]
39.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 18 straipsnio pakeitimo įstatymas
40.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 2, 10, 21 ir 22 straipsnių pakeitimo įstatymas
41.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 20 straipsnio pakeitimo įstatymas
42.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 61 straipsnio pakeitimo įstatymas
43.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 pakeitimo įstatymas
44.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 42 straipsnio pakeitimo įstatymas
45.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 2, 18 ir 42 straipsnių pakeitimo įstatymas
46.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 13, 52, 54 straipsnių ir 1 priedo pakeitimo įstatymas
47.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 pakeitimo įstatymo Nr. XIV-1179 28 ir 29 straipsnių pakeitimo įstatymas
48.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 pakeitimo įstatymas
49.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 pakeitimo įstatymo Nr. XIV-1179 19, 28, 29, 31 ir 32 straipsnių pakeitim […]
50.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 32 ir 47 straipsnių pakeitimo įstatymas
51.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 2, 10, 10-1, 11, 13, 21, 36, 47, 60, 63, 64, 65 ir 68 straipsnių pakeiti […]
52.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 pakeitimo įstatymo Nr. XIV-2368 36 straipsnio pakeitimo įstatymas
53.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 2, 23, 28, 29, 38, 54, 61, 63-1 ir 65-1 straipsnių pakeitimo įstatymas
54.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 61 straipsnio pakeitimo įstatymas
55.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 10, 10-1, 20, 38, 47, 54, 60 straipsnių ir 1, 2 priedų pakeitimo ir Įsta […]
56.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 61 straipsnio pakeitimo įstatymas

### 37dd7f7c5b9f
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 1998-05-27: Lietuvos Respublikos krašto apsaugos tarnybos įstatymo 40 straipsnio įgyvendinimo įstatymas
Register: the cited law is not in force since 1998-05-27.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos krašto apsaugos tarnybos įstatymo 40 straipsnio įgyvendinimo įstatymas; būsena – negalioja; priimtas 1997-04-29; įsigaliojo 1997-05-14; nebegalioja nuo 1998-05-27 (https://e-tar.lt/portal/lt/legalAct/TAR.E602DFD80267). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymas

---

## Lietuvos Respublikos asociacijų įstatymas
Citing article, whole:
18 straipsnis. Įstatymo įsigaliojimas ir taikymas
1. Asociacijų ir visuomeninių organizacijų, įsteigtų iki šio Įstatymo įsigaliojimo, įstatai galioja tiek, kiek jie neprieštarauja Civiliniam kodeksui, šiam ir kitiems įstatymams.
2. Iki šio Įstatymo įsigaliojimo įregistruotos asociacijos ir visuomeninės organizacijos yra laikomos juridiniais asmenimis, kurių teisinė forma yra asociacija, be atskiro perregistravimo.
3. Visuomeninių organizacijų padaliniai, iki šio Įstatymo įsigaliojimo įsteigti kaip juridiniai asmenys, nuo šio Įstatymo įsigaliojimo yra laikomi juridiniais asmenimis, kurių teisinė forma yra asociacija, be atskiro perregistravimo. Šių asociacijų įstatai galioja tiek, kiek jie neprieštarauja Civiliniam kodeksui, šiam ir kitiems įstatymams. Jeigu šio Įstatymo įsigaliojimo dieną tokios asociacijos narių yra mažiau negu trys, Civilinio kodekso 2.106 straipsnio 6 punkte nustatytas terminas yra skaičiuojamas nuo šio Įstatymo įsigaliojimo dienos.
4. Šio Įstatymo 16 straipsnio 2 dalies 9 punktas netaikomas asociacijoms ar visuomeninėms organizacijoms, įsteigusioms juridinį asmenį, kurio civilinė atsakomybė už juridinio asmens prievoles yra neribota, arba tapusioms jo dalyviu iki šio Įstatymo įsigaliojimo.
>>> 5. Asociacijas ir visuomenines organizacijas, taip pat jų duomenų ir dokumentų pakeitimus, dėl kurių registravimo pareiškimai registro tvarkytojui buvo pateikti atitinkamai Asociacijų įstatymo (Žin., 1996, Nr. 32-786) ar Visuomeninių organizacijų įstatymo (Žin., 1995, Nr. 18-400) nustatyta tvarka iki šio Įstatymo įsigaliojimo ir kurių registravimo procedūra nebaigta, registruoja valstybės įmonė Registrų centras pagal iki šio Įstatymo įsigaliojimo galiojusią tvarką.

### 4c414ae6a9a4
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2004-02-14: Lietuvos Respublikos visuomeninių organizacijų įstatymas
Register: the cited law is not in force since 2004-02-14.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos visuomeninių organizacijų įstatymas; būsena – negalioja; priimtas 1995-02-02; įsigaliojo 1995-03-01; nebegalioja nuo 2004-02-14 (https://e-tar.lt/portal/lt/legalAct/TAR.D65FBAE9B378). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos asociacijų įstatymas

---

## Lietuvos Respublikos principinės kariuomenės struktūros 2009 metais, planuojamos principinės kariuomenės struktūros 2014 metais nustatymo ir civilinę krašto aps
Citing article, whole:
3 straipsnis. Planuojama principinė kariuomenės struktūra 2014 metais
1. Nuolatinių junginių, dalinių ir jiems prilygintų karinių vienetų struktūra 2014 metais:
1) sausumos pajėgų – Mechanizuotoji pėstininkų brigada „Geležinis Vilkas“ (Karaliaus Mindaugo mechanizuotasis pėstininkų batalionas, Lietuvos didžiojo kunigaikščio Algirdo mechanizuotasis pėstininkų batalionas, Lietuvos didžiojo kunigaikščio Kęstučio mechanizuotasis pėstininkų batalionas, Didžiosios kunigaikštienės Birutės mechanizuotasis pėstininkų batalionas, Generolo Romualdo Giedraičio artilerijos batalionas, Kunigaikščio Vaidoto tiesioginės paramos logistikos batalionas), Juozo Vitkaus inžinerijos batalionas, Oro gynybos batalionas, Ryšių ir informacinių sistemų batalionas, Sausumos pajėgų mokykla, Krašto apsaugos savanorių pajėgos (penkios rinktinės);
2) karinių oro pajėgų – Aviacijos bazė, Oro erdvės stebėjimo ir kontrolės valdyba;
3) karinių jūrų pajėgų – Karo laivų flotilė, Jūros ir pakrančių stebėjimo tarnyba;
4) specialiųjų operacijų pajėgų – Vytauto Didžiojo jėgerių batalionas, Ypatingos paskirties tarnyba;
5) Logistikos valdybos – Lietuvos didžiojo kunigaikščio Vytenio bendrosios paramos logistikos batalionas, Karo medicinos tarnyba;
6) Mokymo ir personalo valdybos – Didžiojo Lietuvos etmono Jonušo Radvilos mokomasis pulkas;
7) Lietuvos didžiojo kunigaikščio Gedimino štabo batalionas, Karo policija.
2. Bendras ribinis karių skaičius, ribinis profesinės ir privalomosios pradinės karo tarnybos karių, karių savanorių ir kitų aktyviojo rezervo karių, kariūnų skaičius 2014 metais nustatomas iki 14 700. Iš to skaičiaus:
1) profesinės karo tarnybos karių – iki 8 450, iš jų generolų ir admirolų – iki 12, pulkininkų ir jūrų kapitonų – iki 45, pulkininkų leitenantų ir komandorų – iki 150, majorų ir komandorų leitenantų – iki 400;
*2) privalomosios pradinės karo tarnybos karių – 0;
3) karių savanorių ir kitų aktyviojo rezervo karių – ne mažiau kaip 6 000;
4) kariūnų – iki 250.
3. Bendras ribinis civilinę krašto apsaugos tarnybą atliekančių statutinių valstybės tarnautojų skaičius 2014 metais nustatomas iki 200.
*Pastaba. Konstitucinis Teismas, vadovaudamasis Lietuvos Respublikos Konstitucijos 106 straipsnio 4 dalimi, Lietuvos Respublikos Konstitucinio Teismo įstatymo 26 straipsnio 2 dalimi,
>>> praneša, kad nuo šio pranešimo oficialaus paskelbimo „Valstybės žiniose“ dienos iki bus paskelbtas Konstitucinio Teismo nutarimas šioje byloje sustabdomas Lietuvos Respublikos Seimo 2008 m. kovo 13 d. rezoliucijos „Dėl Lietuvos kariuomenės organizavimo principų“ (Žin., 2008, Nr. 47-1753) penktosios pastraipos nuostatos „tikslinga pereiti prie profesinės ir savanorių karo tarnybos pagrindu organizuotos Lietuvos kariuomenės“, šeštosios pastraipos nuostatos ta apimtimi, kuria numatoma išsaugoti privalomąją karo tarnybą tik mobilizacijos atveju, o privalomosios pradinės karo tarnybos poreikį persvarstyti kiekvienais metais Seimo sprendimu tvirtinant ribinius karių skaičius, aštuntosios pastraipos nuostatos ta apimtimi, kuria siūloma Vyriausybei teikti Seimui tvirtinti ribinius karių skaičius, nustatomus atsižvelgiant į perėjimo prie profesinės ir savanorių karo tarnybos pagrindu organizuojamos kariuomenės poreikius, Lietuvos Respublikos Vyriausybės 2008 m. birželio 18 d. nutarimu Nr. 620 „Dėl Naujos redakcijos Lietuvos Respublikos karo prievolės įstatymo koncepcijos patvirtinimo“ (Žin., 2008, Nr. 75-2942) patvirtintos Naujos redakcijos Lietuvos Respublikos karo prievolės įstatymo koncepcijos 18 punkto nuostatos „bus nustatytas papildomas naujas privalomosios pradinės karo tarnybos atidėjimo pagrindas, numatantis, kad privalomoji pradinė karo ir alternatyvioji krašto apsaugos tarnyba visiems šauktiniams gali būti atidedama, jeigu atitinkamų metų kariuomenės principinę struktūrą reglamentuojantis įstatymas nustato, jog ribinis privalomosios pradinės karo tarnybos karių skaičius yra 0“, Lietuvos Respublikos Seimo 2008 m. liepos 15 d. priimto Lietuvos Respublikos principinės kariuomenės struktūros 2008 metais, planuojamos principinės kariuomenės struktūros 2013 metais nustatymo ir civilinę krašto apsaugos tarnybą atliekančių statutinių valstybės tarnautojų ribinio skaičiaus patvirtinimo įstatymo (Žin., 2008, Nr. 87-3460) [[3 straipsnio 2 dalies 2 punkto]], taip pat Lietuvos Respublikos Seimo 2008 m. liepos 15 d. priimto Lietuvos Respublikos principinės kariuomenės struktūros 2009 metais, planuojamos principinės kariuomenės struktūros 2014 metais nustatymo ir civilinę krašto apsaugos tarnybą atliekančių statutinių valstybės tarnautojų ribinio skaičiaus patvirtinimo įstatymo (Žin., 2008, Nr. 87-3461) 3 straipsnio 2 dalies 2 punkto galiojimas.
Lietuvos Respublikos Konstitucinis Teismas, Pranešimas
2009-04-03, Žin., 2009, Nr. 39-1479 (2009-04-07)
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
RESPUBLIKOS PREZIDENTAS VALDAS ADAMKUS
_____________
Konstitucinio Teismo pranešimas:
1.
Lietuvos Respublikos Konstitucinis Teismas, Pranešimas
2009-04-03, Žin., 2009, Nr. 39-1479 (2009-04-07)
DĖL LIETUVOS RESPUBLIKOS SEIMO 2008 M. KOVO 13 D. REZOLIUCIJOS "DĖL LIETUVOS KARIUOMENĖS ORGANIZAVIMO PRINCIPŲ" PENKTOSIOS, ŠEŠTOSIOS IR AŠTUNTOSIOS PASTRAIPŲ NUOSTATŲ, LIETUVOS RESPUBLIKOS VYRIAUSYBĖS 2008 M. BIRŽELIO 18 D. NUTARIMU NR. 620 "DĖL NAUJOS REDAKCIJOS LIETUVOS RESPUBLIKOS KARO PRIEVOLĖS ĮSTATYMO KONCEPCIJOS PATVIRTINIMO" PATVIRTINTOS NAUJOS REDAKCIJOS LIETUVOS RESPUBLIKOS KARO PRIEVOLĖS ĮSTATYMO KONCEPCIJOS 18 PUNKTO NUOSTATOS, LIETUVOS RESPUBLIKOS PRINCIPINĖS KARIUOMENĖS STRUKTŪROS 2008 METAIS, PLANUOJAMOS PRINCIPINĖS KARIUOMENĖS STRUKTŪROS 2013 METAIS NUSTATYMO IR CIVILINĘ KRAŠTO APSAUGOS TARNYBĄ ATLIEKANČIŲ STATUTINIŲ VALSTYBĖS TARNAUTOJŲ RIBINIO SKAIČIAUS PATVIRTINIMO ĮSTATYMO 3 STRAIPSNIO 2 DALIES 2 PUNKTO, LIETUVOS RESPUBLIKOS PRINCIPINĖS KARIUOMENĖS STRUKTŪROS 2009 METAIS, PLANUOJAMOS PRINCIPINĖS KARIUOMENĖS STRUKTŪROS 2014 METAIS NUSTATYMO IR CIVILINĘ KRAŠTO APSAUGOS TARNYBĄ ATLIEKANČIŲ STATUTINIŲ VALSTYBĖS TARNAUTOJŲ RIBINIO SKAIČIAUS PATVIRTINIMO ĮSTATYMO 3 STRAIPSNIO 2 DALIES 2 PUNKTO GALIOJIMO SUSTABDYMO
*** Pabaiga ***
Redagavo Aušrinė Trapinskienė (2009-04-08)
[email protected]

Cited place: in the same article, shown above.

### 70d438f2a0a8
Tool says: the cited place does not exist in the same law.
Details: „3 straipsnio 2 dalies 2 punkto“ → Lietuvos Respublikos principinės kariuomenės struktūros 2009 metais, planuojamos principinės kariuomenės struk 3 str. 2 d. 2 p.
Reference: „3 straipsnio 2 dalies 2 punkto“ at 3 str. 3 d.
Adopted / register number of the citing law: Lietuvos Respublikos principinės kariuomenės struktūros 2009 metais, planuojamos principinės kariuomenės struktūros 2014 metais nustatymo ir civilinę krašto apsaugos tarnybą atliekančių statutinių val

---

## Lietuvos Respublikos įstatymas dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos dešimties metų sukaktį
Citing article, whole:
7 straipsnis. Nusikaltimai, už kuriuos nuteistiems asmenims ribojamas amnestijos taikymas
>>> ¶1 Šio Įstatymo 1 straipsnio 1 dalies 2 punkte, 4 straipsnio 1 dalyje ir 5 straipsnyje nustatytais atvejais ir sąlygomis amnestija netaikoma asmenims, nuteistiems laisvės atėmimu už šiuos nusikaltimus: piktnaudžiavimą oficialiais įgaliojimais (Baudžiamojo kodekso 74^2 straipsnis); neteisėtą užsieniečių gabenimą per Lietuvos Respublikos valstybės sieną arba neteisėtai valstybės sieną perėjusių užsieniečių gabenimą Lietuvos Respublikos teritorijoje (Baudžiamojo kodekso [[82^1 straipsnio 2 dalis]]); susisiekimo kelių ir transporto priemonių sugadinimą (Baudžiamojo kodekso 85 straipsnio 1 dalis); tyčinį sunkų kūno sužalojimą, užkrėtimą liga ar kitokį susargdinimą (Baudžiamojo kodekso 111 straipsnis); išžaginimą (Baudžiamojo kodekso 118 straipsnio 1 ir 3 dalys); tvirkinamuosius veiksmus (Baudžiamojo kodekso 121 straipsnis); įkaitų paėmimą (Baudžiamojo kodekso 131^1 straipsnio 1 dalis); chuliganizmą (Baudžiamojo kodekso 225 straipsnio 3 dalis); nusikalstamą susivienijimą (Baudžiamojo kodekso 227^1 straipsnio 1 dalis); neteisėtą psichotropinių ar narkotinių medžiagų gaminimą, įsigijimą, laikymą, gabenimą, siuntimą, pardavimą ar kitokį platinimą (Baudžiamojo kodekso 232^1 straipsnio 3 dalis); psichotropinių ar narkotinių medžiagų grobimą (Baudžiamojo kodekso 232^2 straipsnio 1 dalis); lindynių psichotropinėms ar narkotinėms medžiagoms vartoti organizavimą ar laikymą (Baudžiamojo kodekso 232^4 straipsnis); lenkimą vartoti psichotropines ar narkotines medžiagas (Baudžiamojo kodekso 232^5 straipsnio 1 dalis); šaunamojo ginklo, šaudmenų, sprogmenų ar sprogstamųjų medžiagų grobimą (Baudžiamojo kodekso 234^1 straipsnis); vagystę (Baudžiamojo kodekso 271 straipsnio 4 dalis); plėšimą (Baudžiamojo kodekso 272 straipsnio 1 dalis); turto prievartavimą (Baudžiamojo kodekso 273 straipsnio 1 ir 2 dalys); sukčiavimą (Baudžiamojo kodekso 274 straipsnio 3 dalis); turto pasisavinimą arba iššvaistymą (Baudžiamojo kodekso 275 straipsnio 3 dalis); turto sunaikinimą ar sužalojimą tyčia (Baudžiamojo kodekso 278 straipsnio 2 dalis); kyšio priėmimą (Baudžiamojo kodekso 282 straipsnio 1 ir 2 dalys); kontrabandą (Baudžiamojo kodekso 312 straipsnio 2 dalis).

### b67850b29bf0
Tool says: the reference is older than the law that has this title today.
Details: „82^1 straipsnio 2 dalis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas 82^1
Reference: „82^1 straipsnio 2 dalis“ at 7 str. 1 d.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos dešimties metų sukaktį

---

## Lietuvos Respublikos įstatymo "Dėl SSRS valstybės saugumo komiteto (NKVD, NKGB, MGB, KGB) vertinimo ir šios organizacijos kadrinių darbuotojų dabartinės veiklos
Citing article, whole:
2 straipsnis. Baigiamosios nuostatos
1. Vyriausybė per 10 dienų nuo šio įstatymo įsigaliojimo:
1) patvirtina strateginių objektų, kuriuose negali dirbti buvę VSK kadriniai darbuotojai, sąrašą;
2) patvirtina šio įstatymo 1 straipsnio 9 dalyje nurodytą VSK pareigybių ir padalinių (struktūrų), kurias ėję ar kuriuose dirbę asmenys yra laikomi VSK kadriniais darbuotojais, sąrašą;
3) suderina Vyriausybės priimtus teisės aktus su šio įstatymo nuostatomis;
>>> 4) pateikia Seimui Administracinių teisės pažeidimų kodekso ir Baudžiamojo kodekso papildymų projektą, kuriame numatoma atsakomybė už buvusio VSK kadrinio darbuotojo neatleidimą iš darbo (pareigų), jeigu yra įstatymo “Dėl SSRS valstybės saugumo komiteto (NKVD, NKGB, MGB, KGB) vertinimo ir šios organizacijos kadrinių darbuotojų dabartinės veiklos“ numatytos sąlygos;
5) nustato šio įstatymo 1 straipsnio 7 dalyje nurodytą išlaidų kompensavimo iš Lietuvos Respublikos valstybės biudžeto tvarką.
2. Lietuvos gyventojų genocido ir rezistencijos tyrimo centras ir Valstybės saugumo departamentas per 10 dienų nuo šio įstatymo įsigaliojimo patvirtina pranešimų apie asmenų darbą VSK tyrimo tvarką ir bendros išvados formą bei jos išdavimo tvarką.
3. Valstybės saugumo departamentas per 10 dienų nuo šio įstatymo įsigaliojimo patvirtina įstatymo “Dėl SSRS valstybės saugumo komiteto (NKVD, NKGB, MGB, KGB) vertinimo ir šios organizacijos kadrinių darbuotojų dabartinės veiklos“ 3 straipsnio 2 dalyje numatyto buvusių VSK kadrinių darbuotojų žinių apie buvusį darbą VSK ir dabartinių ryšių su buvusiais VSK darbuotojais bei agentais pateikimo formą.

### 84452f6daa4c
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2017-01-01: Lietuvos Respublikos administracinių teisės pažeidimų kodeksas
Register: the cited law is not in force since 2017-01-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos administracinių teisės pažeidimų kodeksas; būsena – negalioja; priimtas 1984-12-13; įsigaliojo 1985-04-01; nebegalioja nuo 2017-01-01 (https://e-tar.lt/portal/lt/legalAct/TAR.FC2B71C84492). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymo "Dėl SSRS valstybės saugumo komiteto (NKVD, NKGB, MGB, KGB) vertinimo ir šios organizacijos kadrinių darbuotojų dabartinės veiklos" įgyvendinimo įstatymas
