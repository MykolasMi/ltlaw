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

## Lietuvos Respublikos rinkimų kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo konstitucinis įstatymas
Citing article, whole:
4 straipsnis. Teisės aktų pripažinimas netekusiais galios
¶1 Įsigaliojus Lietuvos Respublikos rinkimų kodeksui, pripažįstami netekusiais galios šie įstatymai:
1) Lietuvos Respublikos Seimo rinkimų įstatymas Nr. I-2721 su visais pakeitimais ir papildymais;
2) Lietuvos Respublikos Prezidento rinkimų įstatymas Nr. I-28 su visais pakeitimais ir papildymais;
3) Lietuvos Respublikos rinkimų į Europos Parlamentą įstatymas Nr. IX-1837 su visais pakeitimais ir papildymais;
4) Lietuvos Respublikos savivaldybių tarybų rinkimų įstatymas Nr. I-532 su visais pakeitimais ir papildymais;
>>> 5) Lietuvos Respublikos vyriausiosios rinkimų komisijos įstatymas Nr. IX-985 su visais pakeitimais ir papildymais;
6) Lietuvos Respublikos politinių kampanijų finansavimo ir finansavimo kontrolės įstatymas Nr. IX-2428 su visais pakeitimais ir papildymais.
¶2 Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
¶3 Respublikos Prezidentas Gitanas Nausėda
¶4 PATVIRTINTA
¶5 Lietuvos Respublikos
¶6 2022 m. liepos 19 d.
¶7 konstituciniu įstatymu Nr. XIV-1381
¶8 LIETUVOS RESPUBLIKOS
¶9 RINKIMŲ KODEKSAS
¶10 I SKYRIUS
¶11 BENDROSIOS NUOSTATOS

### 1fc33d054e5a
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2022-09-01: Lietuvos Respublikos vyriausiosios rinkimų komisijos įstatymas
Register: the cited law is not in force since 2022-09-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos vyriausiosios rinkimų komisijos įstatymas; būsena – negalioja; priimtas 2002-06-20; įsigaliojo 2002-08-01; nebegalioja nuo 2022-09-01 (https://e-tar.lt/portal/lt/legalAct/TAR.AF228880894E). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos rinkimų kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo konstitucinis įstatymas

---

## Lietuvos Respublikos pareigūnų ir karių valstybinių pensijų įstatymas
Citing article, long: the part in question whole, the rest shortened:
16 straipsnis. Įstatymo įsigaliojimas ir taikymas
1. Asmenims, nestojusiems tarnauti arba nepriimtiems į Lietuvos Respublikos vidaus reikalų, vidaus tarnybos, valstybės saugumo, krašto apsaugos, prokuratūros sistemų, Spe […]
2. Pareigūnų ir karių valstybinės našlių ir našlaičių pensijos pagal šį įstatymą skiriamos tik už asmenis, mirusius po 1995 m. sausio 1 d.
3. Asmenims, priimtiems tarnauti Lietuvos Respublikos vidaus reikalų, vidaus tarnybos, valstybės saugumo, krašto apsaugos, prokuratūros sistemose, Specialiųjų tyrimų tarnybos, Kalėjimų departamento, jam pavaldžių įstaigų bei valstybės įmonių pareigūnais ir kariais, muitinės, Vadovybės apsaugos tarnybos pareigūnais, tarnybos laikui pensijai skirti prilyginami šie laikotarpiai, buvę iki 1995 m. sausio 1 d.:
1) faktinis tarnybos kitų valstybių ginkluotosiose pajėgose, pasienio tarnyboje, vidaus reikalų ir kitose tarnybose (išskyrus tarnybą naikintojų būriuose ir batalionuose) laikas iki 1990 m. kovo 11 d. ir faktinis tarnybos SSRS vidaus reikalų ministerijos vidaus kariuomenės padaliniuose, vykdžiusiuose Lietuvos Respublikos teritorijoje veikusių pataisos reikalų sistemos įstaigų apsaugą ir kontrolę, Lietuvoje veikusių SSRS karinių komisariatų pašauktų asmenų prievartinės būtinosios karinės tarnybos SSRS ginkluotosiose pajėgose, pasienio tarnyboje, vidaus reikalų ir kitose tarnybose laikas po 1990 m. kovo 11 d., jeigu asmuo už jį negauna kitos valstybės pensijos;
>>> 2) darbo policijoje (milicijoje), Valstybės sienos apsaugos tarnyboje, vidaus tarnybos, valstybės saugumo, krašto apsaugos ir prokuratūros sistemose laikas Darbo sutarties įstatymo pagrindais, jeigu vėliau tos pareigos priskirtos pareigūno ar kario pareigoms;
>>> 3) darbo laikas, išdirbtas profesionaliosios priešgaisrinės apsaugos padalinių vadovais, gaisrininkais, gaisrininkais vairuotojais Darbo sutarties įstatymo pagrindais, jeigu vėliau šie darbuotojai buvo paskirti sukarintos priešgaisrinės apsaugos pareigūnais;
4) tarnybos Lietuvos Respublikos vadovybės apsaugos tarnyboje ir Lietuvos Respublikos Aukščiausiosios Tarybos Apsaugos skyriuje laikas;
5) tarnybos Lietuvos Respublikos valstybės institucijose ar įstaigose, kuriose tarnyba organizuota statutiniais pagrindais, laikas, nenurodytas šios dalies 2 ir 3 punktuose;
6) viena tarnybos ar darbo diena Lietuvos Respublikos krašto apsaugos departamento struktūriniuose padaliniuose nuo 1990 m. balandžio 25 d. iki 1991 m. rugpjūčio 23 d., Valstybės saugumo departamento prie Lietuvos Respublikos Vyriausybės sistemoje nuo 1990 m. kovo 26 d. iki 1991 m. rugpjūčio 23 d., Lietuvos Respublikos vadovybės apsaugos tarnyboje nuo 1990 m. balandžio 11 d. iki 1990 m. birželio 7 d. ir Lietuvos Respublikos Aukščiausiosios Tarybos Apsaugos skyriuje nuo 1990 m. birželio 8 d. iki 1991 m. rugpjūčio 23 d. – skaičiuojama kaip trys tarnybos dienos;
7) asmenims, pradėjusiems tarnauti ar dirbti Lietuvos Respublikos krašto apsaugos sistemoje, ir asmenims, pradėjusiems tarnauti ar dirbti Lietuvos Respublikos Aukščiausiosios Tarybos Apsaugos skyriuje iki 1991 m. gruodžio 31 d., taip pat Valstybės saugumo departamente prie Lietuvos Respublikos Vyriausybės nuo 1990 m. kovo 26 d. iki 1991 m. gruodžio 2 d. ir Lietuvos Respublikos nacionalinio saugumo tarnyboje nuo 1991 m. gruodžio 2 d. iki 1991 m. gruodžio 31 d., – 80 procentų iki šio laiko turėto darbo stažo;
8) mokymosi aukštosiose, specialiosiose vidurinėse, aukštesniosiose Lietuvos Respublikos policijos (vidaus reikalų), saugumo ir karo bei analogiškose kitų užsienio valstybių mokyklose laikas. Į tarnybos laiką pensijai skirti taip pat įskaitoma pusė mokymosi kitose aukštosiose, aukštesniosiose ir specialiosiose vidurinėse mokyklose laiko, jeigu tarp mokslo baigimo ir stojimo į tarnybą nepraėję 3 mėnesiai. Į 3 mėnesių terminą neįskaičiuojamas ligos, nėštumo ir gimdymo atostogų (moterims, kurios neturėjo teisės į nėštumo ir gimdymo atostogas, – laikotarpis, apimantis 70 kalendorinių dienų iki gimdymo ir 56 kalendorines dienas po gimdymo (komplikuoto gimdymo atveju arba gimus dviem ar daugiau vaikų – 70 kalendorinių dienų), taip pat iki 1995 m. sausio 1 d. prievolės būdu atliktos tikrosios krašto apsaugos tarnybos ar dalyvavimo kariniuose mokymuose laikas.
TAR pastaba. 3 dalies nuostatos taikomos pareigūnų ir karių valstybinės pensijos gavėjams, kuriems paskirtos pareigūnų ir karių valstybinės pensijos, tačiau tarnybos Lietuvos Respublikos vadovybės apsaugos tarnyboje stažas nebuvo įskaitytas kaip tarnybos laikas pensijai skirti.
4. Į Valstybės saugumo departamento sistemos pareigūnų, paskirtų į pareigas iki 2012 m. gruodžio 31 d., tarnybos laiką pensijai skirti įskaitomi laikotarpiai, iki Lietuvo […]
5. Apskaičiuojant pareigūnų ir karių valstybines pensijas už iki 1995 m. sausio 1 d. buvusius tarnybos metus, įskaitytus į tarnybos laiką pensijai skirti, šio įstatymo 7  […]
6. Neteko galios nuo 2015-01-01.
7. Pareigūnams ir kariams, kuriems iki 1995 m. sausio 1 d. buvo paskirta kurios nors rūšies pensija, išskyrus maitintojo netekimo, taikoma tokia paskirtosios pensijos per […]
1) apskaičiuojama socialinio draudimo pensija pagal Socialinio draudimo pensijų įstatymo nustatytą tvarką naujai skiriamoms pensijoms. Ši pensija apskaičiuojama perskaiči […]
2) apskaičiuojama pareigūnų ir karių valstybinė pensija pagal šį įstatymą (su šio įstatymo 15 straipsnyje nurodytu priedu);
3) jeigu šio straipsnio 7 dalies 1 ir 2 punktuose nurodytų pensijų suma didesnė už pareigūno ar kario valstybinę pensiją, gautą 1994 metų gruodžio mėnesį, arba didesnė ka […]
8. Maitintojo netekimo pensijos, paskirtos už asmenis, mirusius iki 1995 m. sausio 1 d., mokamos toliau ir indeksuojamos kartu ir tiek pat kaip valstybinė socialinio drau […]
9. Pareigūnų ir karių invalidumo pensijų gavėjai prilyginami asmenims, pripažintiems nedarbingais ar iš dalies darbingais. Jiems nuo 2005 m. liepos 1 d. iki nustatyto inv […]
1) I grupės invalidams – kaip netekusiems 75–100 procentų darbingumo;
2) II grupės invalidams – kaip netekusiems 60–70 procentų darbingumo;
3) III grupės invalidams – kaip netekusiems 45–55 procentų darbingumo.
10. Iki 2007 m. sausio 1 d. paskirtos mažesnės kaip 124,54 euro pareigūnų ir karių valstybinės pensijos už tarnybą (ištarnautus metus) arba netekto darbingumo (invalidumo […]
1) atleistiems iki 1991 m. liepos 1 d. – nuo 2007 m. sausio 1 d. 9 procentais;
2) atleistiems iki 1995 m. sausio 1 d. – nuo 2007 m. liepos 1 d. 10 procentų;
3) atleistiems iki 2007 m. sausio 1 d. – nuo 2008 m. sausio 1 d. 10 procentų.
11. Nuo 2007 m. sausio 1 d. skiriamos mažesnės kaip 124,54 euro pareigūnų ir karių valstybinės pensijos už tarnybą arba netekto darbingumo pensijos, išskyrus privalomosio […]
12. Muitinės pareigūnams, muitinės sistemoje dirbusiems muitinės mobiliosiose grupėse ar muitinės postuose arba atlikusiems kriminalinę žvalgybą ir (arba) ikiteisminį tyr […]
13. Į tarnybos laiką, nurodytą šio įstatymo 6 straipsnyje, taip pat įskaitomi šie laikotarpiai, buvę nuo 1995 m. sausio 1 d. iki 2003 m. gegužės 1 d.:
1) Lietuvos policijos akademijos ir aukštųjų mokyklų policijos fakultetų studentų bei Vidaus reikalų ministerijos aukštesniųjų policijos mokyklų klausytojų faktinis tarny […]
2) tarnybos laikas policijos rezerve, kai asmenys saugojo viešąją tvarką arba vykdė kitas pareigas, susijusias su viešosios tvarkos užtikrinimu ir palaikymu.
14. Vyriausybinių ryšių centro prie Krašto apsaugos ministerijos civiliams statutiniams valstybės tarnautojams, teisę į pareigūnų ir karių valstybinę pensiją įgijusiems i […]
15. Vidaus tarnybos pareigūnams, tarnaujantiems muitinės sistemoje, išskyrus nurodytus šio įstatymo 1 straipsnio 1 dalies 7 punkte, pareigūnų ir karių valstybinės pensijo […]
Lietuvos Respublikos Konstitucinis Teismas, Nutarimas
2013-02-22, Žin., 2013, Nr. 22-1068 (2013-02-28)

### e338abc8a6b6
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2003-01-01: Lietuvos Respublikos darbo sutarties įstatymas
Register: the cited law is not in force since 2003-01-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos darbo sutarties įstatymas; būsena – negalioja; priimtas 1991-11-28; įsigaliojo 1992-01-01; nebegalioja nuo 2003-01-01 (https://e-tar.lt/portal/lt/legalAct/TAR.2CE9084B15DA). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos pareigūnų ir karių valstybinių pensijų įstatymas

### 9ba230edc901
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2003-01-01: Lietuvos Respublikos darbo sutarties įstatymas
Register: the cited law is not in force since 2003-01-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos darbo sutarties įstatymas; būsena – negalioja; priimtas 1991-11-28; įsigaliojo 1992-01-01; nebegalioja nuo 2003-01-01 (https://e-tar.lt/portal/lt/legalAct/TAR.2CE9084B15DA). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos pareigūnų ir karių valstybinių pensijų įstatymas

---

## Lietuvos Respublikos finansinio tvarumo įstatymas
Citing article, whole:
29 straipsnis. Grupės finansinės paramos susitarimas
1. Vadovaujantis šio skirsnio nuostatomis, susitarimą dėl finansinės grupės subjektų tarpusavio finansinės paramos (toliau – grupės finansinės paramos susitarimas), kuri būtų teikiama, kai bet kuri iš susitarimo šalių tenkina ankstyvosios intervencijos sąlygas, gali sudaryti:
1) Lietuvos Respublikoje licencijuota patronuojančioji įstaiga ar šio įstatymo 1 straipsnio 2 dalies 4 ar 5 punkte nurodytas subjektas – su kitoje valstybėje narėje ar trečiojoje valstybėje licencijuota tos pačios finansinės grupės įstaiga ar finansų įmone, kuriai taikoma patronuojančiosios įmonės jungtinė (konsoliduota) priežiūra;
2) Lietuvos Respublikoje licencijuota patronuojamoji įstaiga ar patronuojamoji finansų įmonė, kuriai taikoma kitoje valstybėje narėje licencijuotos patronuojančiosios įmonės jungtinė (konsoliduota) priežiūra, – su kitoje valstybėje narėje licencijuotais tos pačios finansinės grupės patronuojančiąja įstaiga ar šio įstatymo 1 straipsnio 2 dalies 4 ar 5 punkte nurodytu subjektu.
2. Šio skirsnio reikalavimai netaikomi finansinės grupės subjektų tarpusavio finansiniams susitarimams, pagal kuriuos bet kokios formos finansinė parama teikiama kitais atvejais negu tais atvejais, kai viena iš sutarties šalių atitinka ankstyvosios intervencijos sąlygas.
3. Grupės finansinės paramos susitarimas negali būti laikomas būtina sąlyga vykdyti veiklą Lietuvos Respublikoje.
>>> 4. Priežiūros institucija gali leisti įstaigai teikti finansinę paramą tos pačios finansinės grupės bet kuriam sunkumų patiriančiam subjektui ir nesudarius grupės finansinės paramos susitarimo, jeigu konkrečiu atveju ta parama atitinka finansinės grupės politiką, nekelia grėsmės visai finansinei grupei ir mutatis mutandis tenkinamos šio įstatymo [[34 straipsnyje]] nustatytos sąlygos.
5. Grupės finansinės paramos susitarimas gali:
1) apimti vieną ar daugiau finansinės grupės patronuojamųjų įmonių ir numatyti patronuojančiosios įmonės finansinę paramą patronuojamosioms įmonėms, patronuojamųjų įmonių finansinę paramą patronuojančiajai įmonei, susitarimo šalimis esančių finansinės grupės patronuojamųjų įmonių tarpusavio finansinę paramą arba bet kokio nurodytų subjektų derinio tarpusavio finansinę paramą;
2) numatyti finansinę paramą suteikiant paskolą, garantiją, įkaito tikslais naudotiną turtą arba bet kurį nurodytų finansinės paramos formų derinį, sudaromą vienu ar keliais atskirais sandoriais, įskaitant sandorius tarp finansinės paramos gavėjo ir trečiojo asmens.
6. Grupės finansinės paramos susitarimas gali numatyti abipusės finansinės grupės subjektų finansinės paramos sąlygas, kai susitarimo šalys gali būti tiek finansinės paramos gavėjos, tiek teikėjos.
7. Grupės finansinės paramos susitarime turi būti numatyti atlyginimo už finansinę paramą apskaičiavimo principai, įskaitant reikalavimą, kad atlyginimas būtų nustatomas finansinės paramos teikimo metu. Grupės finansinės paramos susitarimas privalo atitikti šias sąlygas:
1) sudarydama susitarimą ir nustatydama atlyginimą už finansinę paramą, kiekviena susitarimo šalis turi vadovautis savo pačios interesais, kurie gali būti susiję su bet kokia tiesiogine ar netiesiogine nauda, kurią susitarimo šalis gali gauti dėl finansinės paramos teikimo;
2) prieš nustatant atlyginimą už finansinę paramą ir prieš priimant sprendimą suteikti finansinę paramą, kiekviena finansinę paramą gaunanti susitarimo šalis privalo finansinę paramą teikiančiai šaliai atskleisti visą susijusią informaciją;
3) nustatant atlyginimą už finansinę paramą, gali būti atsižvelgiama į visą informaciją, kurią turi finansinę paramą teikianti šalis dėl to, kad ji priklauso tai pačiai finansinei grupei kaip ir finansinę paramą gaunanti šalis, įskaitant ir viešai neatskleistą informaciją;
4) nustatant atlyginimo už finansinę paramą apskaičiavimo principus, nėra privaloma atsižvelgti į tikėtiną laikiną rinkos kainų pokytį, kuris susijęs su išoriniais, nuo finansinės grupės nepriklausančiais įvykiais.
8. Grupės finansinės paramos susitarimas gali būti sudaromas tik tuo atveju, jeigu rengiant siūlomą susitarimą nė viena iš siūlomo susitarimo šalių neatitinka ankstyvosios intervencijos sąlygų.
9. Iš grupės finansinės paramos susitarimo kylančių jo šalių teisėms ir pareigoms įgyvendinti negali būti pasitelkiamos trečiosios šalys.

### 743b9dcfbea4
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 29 str. 4 d. siunčia į 34 str., o 34 str. 1 d. ( finansinio tvarumo įstatymas) siunčia atgal į 29 str.
Reference: „34 straipsnyje“ at 29 str. 4 d.
The other provision (34 str. 1 d.): Grupės subjektas šio įstatymo 29 straipsnyje nustatyta tvarka gali teikti finansinę paramą tik tada, kai yra tenkinamos visos šios sąlygos:
Adopted / register number of the citing law: Lietuvos Respublikos finansinio tvarumo įstatymas

---

## Lietuvos Respublikos privalomojo turto ir verslo vertinimo įstatymas
Citing article, whole:
12 straipsnis. Įstatymo įsigaliojimas, įgyvendinimas ir taikymas
1. Šis įstatymas, išskyrus šio straipsnio 2 dalį, įsigalioja 2026 m. gegužės 1 d.
2. Lietuvos Respublikos Vyriausybė ir Tarnyba iki 2026 m. sausio 31 d. priima šio įstatymo įgyvendinamuosius teisės aktus.
3. Tarnyba nuo šio įstatymo įsigaliojimo dienos per vieną mėnesį perduoda Vertintojų rūmams vertintojų asistentų, vertintojų, vertintojų ekspertų, išlaikiusių nekilnojamojo turto, kilnojamojo turto ir verslo vertintojo kvalifikacinius egzaminus, sąrašus, turtą ir verslą vertinančių įmonių sąrašus, vertintojo kvalifikacinių egzaminų dokumentaciją.
4. Įsigaliojus šiam įstatymui:
1) kituose teisės aktuose:
a) nuorodos į Lietuvos Respublikos turto ir verslo vertinimo pagrindų įstatymą laikomos nuorodomis į Lietuvos Respublikos privalomojo turto ir verslo vertinimo įstatymą;
b) nuorodos į sąvokas „individualusis turto arba verslo vertinimas“, „turto arba verslo vertinimas“, „Turto ir verslo vertinimo pagrindų įstatyme nustatytas individualus turto vertinimo būdas“, „Turto ir verslo vertinimo pagrindų įstatyme nurodyti vertės nustatymo metodai ir nustatyta tvarka“, „Turto ir verslo vertinimo pagrindų įstatymo nustatyta tvarka“, „vertė, apskaičiuota Turto ir verslo vertinimo pagrindų įstatymo nustatyta tvarka“, „vertė, nustatoma pagal Turto ir verslo vertinimo pagrindų įstatymą“, „rinkos kaina, nustatoma pagal Turto ir verslo vertinimo pagrindų įstatymą“, „nepriklausomas turto vertinimo būdas“ laikomos nuorodomis į sąvoką „privalomasis turto arba verslo vertinimas“, nuorodos į sąvokas „išorės turto arba verslo vertintojas“, „turto vertintojas“, „nepriklausomas turto vertintojas“, „nepriklausoma turto arba verslo vertinimo įmonė“ laikomos nuorodomis į sąvoką „turto arba verslo vertintojas“;
2) nutraukiami Tarnybos ir Turto arba verslo vertintojų garbės teismo veiksmai ir procedūros, pradėti pagal Turto ir verslo vertinimo pagrindų įstatymą;
3) fiziniai asmenys, turintys nekilnojamojo, kilnojamojo turto ir (arba) verslo vertintojo kvalifikaciją ir nekilnojamojo, kilnojamojo turto ir (arba) verslo vertintojo eksperto kvalifikaciją, įgytą pagal Turto ir verslo vertinimo pagrindų įstatymą, laikomi asmenimis, turinčiais vertintojo kvalifikaciją.
>>> 5. Vertinimas, pradėtas iki šio įstatymo įsigaliojimo dienos, turi būti užbaigtas vadovaujantis iki šio įstatymo įsigaliojimo dienos galiojusiomis Turto ir verslo vertinimo pagrindų įstatymo nuostatomis.

### fba09344a19d
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2026-05-01: Lietuvos Respublikos turto ir verslo vertinimo pagrindų įstatymas
Register: the cited law is not in force since 2026-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos turto ir verslo vertinimo pagrindų įstatymas; būsena – negalioja; priimtas 1999-05-25; įsigaliojo 1999-07-01; nebegalioja nuo 2026-05-01 (https://e-tar.lt/portal/lt/legalAct/TAR.278D4FD8E838). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos privalomojo turto ir verslo vertinimo įstatymas

---

## Lietuvos Respublikos įstatymas dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos dešimties metų sukaktį
Citing article, whole:
8 straipsnis. Nusikaltimai, už kuriuos nuteistiems asmenims amnestija netaikoma
>>> ¶1 Amnestija netaikoma asmenims, nuteistiems už: genocidą pagal Įstatymą „Dėl atsakomybės už Lietuvos gyventojų genocidą“ (nuteistiems iki Baudžiamojo kodekso 71 straipsnio įsigaliojimo), itin pavojingus valstybinius nusikaltimus (Baudžiamojo kodekso 62–71 straipsniai); banditizmą (Baudžiamojo kodekso 75 straipsnis); masines riaušes (Baudžiamojo kodekso 78 straipsnis); neteisėto užsieniečių gabenimo per Lietuvos Respublikos valstybės sieną arba neteisėtai valstybės sieną perėjusių užsieniečių slėpimo ar gabenimo Lietuvos Respublikoje organizavimą (Baudžiamojo kodekso 82^1 straipsnio 3 dalis); susisiekimo kelių ir transporto priemonių sugadinimą (Baudžiamojo kodekso 85 straipsnio 2 ir 3 dalys); tyčinį nužudymą (Baudžiamojo kodekso 104 straipsnis); tyčinį nužudymą sunkinančiomis aplinkybėmis (Baudžiamojo kodekso 105 straipsnis); išžaginimą (Baudžiamojo kodekso 118 straipsnio 2 ir 4 dalys); įkaitų paėmimą (Baudžiamojo kodekso 131^1 straipsnio 2 dalis); prekybą žmonėmis (Baudžiamojo kodekso 131^3 straipsnis); kėsinimąsi į policininko ar policijos rėmėjo gyvybę (Baudžiamojo kodekso 203^1 straipsnis); nusikalstamą susivienijimą (Baudžiamojo kodekso 227^1 straipsnio 2 dalis); teroro aktą (Baudžiamojo kodekso 227^3 straipsnis); neteisėtą stipriai veikiančių ar nuodingųjų medžiagų gaminimą arba realizavimą (Baudžiamojo kodekso 232 straipsnio 2 dalis); neteisėtą psichotropinių ar narkotinių medžiagų gaminimą, įsigijimą, laikymą, gabenimą, siuntimą, pardavimą ar kitokį platinimą (Baudžiamojo kodekso 232^1 straipsnio 4 ir 5 dalys); psichotropinių ar narkotinių medžiagų grobimą (Baudžiamojo kodekso 232^2 straipsnio 2 ir 3 dalys); lenkimą vartoti psichotropines ar narkotines medžiagas (Baudžiamojo kodekso 232^5 straipsnio 2 ir 3 dalys); radioaktyviųjų medžiagų grobimą (Baudžiamojo kodekso [[234^2 straipsnis]]); nusikalstamų grupių ginklavimą (Baudžiamojo kodekso 234^4 straipsnis); orlaivio nuvarymą (Baudžiamojo kodekso 249^2 straipsnis); plėšimą (Baudžiamojo kodekso 272 straipsnio 2 ir 3 dalys); turto prievartavimą (Baudžiamojo kodekso 273 straipsnio 3 dalis); kyšio priėmimą (Baudžiamojo kodekso 282 straipsnio 3 dalis); kontrabandą (Baudžiamojo kodekso 312 straipsnio 3 dalis); karo nusikaltimus (Baudžiamojo kodekso 333–339 straipsniai).

### 9efe78aa5c1a
Tool says: the reference is older than the law that has this title today.
Details: „234^2 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas 234^2
Reference: „234^2 straipsnis“ at 8 str. 1 d.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos dešimties metų sukaktį

---

## Lietuvos Respublikos administracinių nusižengimų kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo tvarkos įstatymas. Lietuvos Respublikos administracinių nusi
Citing article, whole:
6 straipsnis. Administracinių nuobaudų vykdymo tęstinumas
1. Iki 2017 m. sausio 1 d. įsiteisėję nutarimai skirti administracines nuobaudas vykdomi, kol bus įvykdyti, išskyrus šiame įstatyme nustatytus atvejus.
2. Asmenys, kuriems už iki 2017 m. sausio 1 d. padarytus administracinius teisės pažeidimus paskirtas administracinis areštas, paleidžiami iš arešto atlikimo vietos Administracinių nusižengimų kodekso įsigaliojimo dieną, o neatlikta nuobaudos dalis keičiama į viešuosius darbus, vieną administracinio arešto dieną prilyginant trims viešųjų darbų valandoms. Asmeniui nesutikus ar vengiant atlikti viešuosius darbus, neatlikta administracinio arešto dalis keičiama į baudą, vieną administracinio arešto dieną prilyginant septyniolikai eurų baudos. Asmeniui, kuriam buvo paskirta administracinė nuobauda – administracinis areštas ir nutarimas dėl šios nuobaudos skyrimo buvo įsiteisėjęs iki 2017 m. sausio 1 d., tačiau jo vykdymas nebuvo pradėtas, administracinis areštas keičiamas į viešuosius darbus šioje dalyje nustatyta tvarka.
>>> 3. Kai asmeniui paskirta administracinė nuobauda – bauda ir nutarimas dėl šios nuobaudos skyrimo įsiteisėjo iki 2017 m. sausio 1 d., tačiau nesuėjo Administracinių teisės pažeidimų kodekso [[313 straipsnio 1 dalyje]] numatytas terminas, taip pat tais atvejais, kai asmeniui, vadovaujantis Administracinių teisės pažeidimų kodekso [[306 straipsniu]], buvo atidėtas nutarimo skirti baudą vykdymas ar Administracinių teisės pažeidimų kodekso [[313 straipsnio 3 dalyje]] nustatyta tvarka baudos mokėjimas buvo išdėstytas dalimis ir paskirta bauda viršija Administracinių nusižengimų kodekse už šį nusižengimą nustatytą maksimalią baudą, mokėtina bauda sumažinama iki Administracinių nusižengimų kodekse už šį nusižengimą nustatytos maksimalios baudos.
4. Šio straipsnio 2 ir 3 dalyse nurodytais atvejais sprendimus priima teismas ar kita nutarimus administracinių teisės pažeidimų bylose priėmusi institucija, gavusi nutarimą administracinio teisės pažeidimo byloje vykdančios institucijos teikimą.

### 2a907bbf0191
Tool says: a law that is no longer in force is cited.
Details: „306 straipsniu“ → Lietuvos Respublikos administracinių teisės pažeidimų kodeksas administracinių teisės pažeidimų kodekso
Reference: „306 straipsniu“ at 6 str. 3 d.
Register: the cited law is not in force since 2017-01-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos administracinių teisės pažeidimų kodeksas; būsena – negalioja; priimtas 1984-12-13; įsigaliojo 1985-04-01; nebegalioja nuo 2017-01-01 (https://e-tar.lt/portal/lt/legalAct/TAR.FC2B71C84492). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos administracinių nusižengimų kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo tvarkos įstatymas. Lietuvos Respublikos administracinių nusižengimų kodeksas

### a97e8d99b5db
Tool says: a law that is no longer in force is cited.
Details: „313 straipsnio 1 dalyje“ → Lietuvos Respublikos administracinių teisės pažeidimų kodeksas administracinių teisės pažeidimų kodekso
Reference: „313 straipsnio 1 dalyje“ at 6 str. 3 d.
Register: the cited law is not in force since 2017-01-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos administracinių teisės pažeidimų kodeksas; būsena – negalioja; priimtas 1984-12-13; įsigaliojo 1985-04-01; nebegalioja nuo 2017-01-01 (https://e-tar.lt/portal/lt/legalAct/TAR.FC2B71C84492). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos administracinių nusižengimų kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo tvarkos įstatymas. Lietuvos Respublikos administracinių nusižengimų kodeksas

### 5c20d4a1d05b
Tool says: a law that is no longer in force is cited.
Details: „313 straipsnio 3 dalyje“ → Lietuvos Respublikos administracinių teisės pažeidimų kodeksas administracinių teisės pažeidimų kodekso
Reference: „313 straipsnio 3 dalyje“ at 6 str. 3 d.
Register: the cited law is not in force since 2017-01-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos administracinių teisės pažeidimų kodeksas; būsena – negalioja; priimtas 1984-12-13; įsigaliojo 1985-04-01; nebegalioja nuo 2017-01-01 (https://e-tar.lt/portal/lt/legalAct/TAR.FC2B71C84492). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos administracinių nusižengimų kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo tvarkos įstatymas. Lietuvos Respublikos administracinių nusižengimų kodeksas

---

## Lietuvos Respublikos rinkimų kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo konstitucinis įstatymas
Citing article, whole:
4 straipsnis. Teisės aktų pripažinimas netekusiais galios
¶1 Įsigaliojus Lietuvos Respublikos rinkimų kodeksui, pripažįstami netekusiais galios šie įstatymai:
1) Lietuvos Respublikos Seimo rinkimų įstatymas Nr. I-2721 su visais pakeitimais ir papildymais;
>>> 2) Lietuvos Respublikos Prezidento rinkimų įstatymas Nr. I-28 su visais pakeitimais ir papildymais;
3) Lietuvos Respublikos rinkimų į Europos Parlamentą įstatymas Nr. IX-1837 su visais pakeitimais ir papildymais;
4) Lietuvos Respublikos savivaldybių tarybų rinkimų įstatymas Nr. I-532 su visais pakeitimais ir papildymais;
5) Lietuvos Respublikos vyriausiosios rinkimų komisijos įstatymas Nr. IX-985 su visais pakeitimais ir papildymais;
6) Lietuvos Respublikos politinių kampanijų finansavimo ir finansavimo kontrolės įstatymas Nr. IX-2428 su visais pakeitimais ir papildymais.
¶2 Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
¶3 Respublikos Prezidentas Gitanas Nausėda
¶4 PATVIRTINTA
¶5 Lietuvos Respublikos
¶6 2022 m. liepos 19 d.
¶7 konstituciniu įstatymu Nr. XIV-1381
¶8 LIETUVOS RESPUBLIKOS
¶9 RINKIMŲ KODEKSAS
¶10 I SKYRIUS
¶11 BENDROSIOS NUOSTATOS

### 60cb8afcbc74
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2022-09-01: Lietuvos Respublikos Prezidento rinkimų įstatymas
Register: the cited law is not in force since 2022-09-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos Prezidento rinkimų įstatymas; būsena – negalioja; priimtas 1992-12-22; įsigaliojo 1992-12-30; nebegalioja nuo 2022-09-01 (https://e-tar.lt/portal/lt/legalAct/TAR.E39827DBDE34). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos rinkimų kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo konstitucinis įstatymas

---

## Lietuvos Respublikos 2018 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas
Citing article, long: the part in question whole, the rest shortened:
15 straipsnis. Vyriausybės ir kitų institucijų teisės vykdant biudžetą
1. Vyriausybei arba jos įgaliotai institucijai suteikiama teisė:
1) paskirstyti pagal asignavimų valdytojus ir investicijų projektus (investicijų projektų įgyvendinimo programas) Valstybės investicijų 2018–2020 metų programoje numatyta […]
2) paskirstyti Finansų ministerijos vykdomai Finansų politikos formavimo ir įgyvendinimo programai skirtus asignavimus, numatytus Europos Sąjungos ir kitos tarptautinės f […]
3) perskirstyti Europos Sąjungos ir kitos tarptautinės finansinės paramos programoms (priemonėms), projektams ir fondams valstybės biudžete numatytus Europos Sąjungos ir  […]
4) perskirstyti pagal sudarytas finansinių priemonių finansavimo sutartis Europos Sąjungos struktūrinių fondų lėšomis finansuotų ar finansuojamų finansinių priemonių grįž […]
5) paskirstyti asignavimų valdytojams Finansų ministerijos šio straipsnio 3 dalies 1 punkte nustatytiems tikslams pasiskolintas lėšas;
6) perskirstyti Lietuvos Respublikos krašto apsaugos ministerijos asignavimus turtui įsigyti, išskyrus asignavimus investicijų projektams, ir juos naudoti išlaidoms, išsk […]
7) perskirstyti valstybės biudžeto asignavimus tarp asignavimų valdytojų, jų programų, investavimo sričių, valstybės funkcijų ir ekonominės klasifikacijos straipsnių paga […]
8) Teisėjų tarybos teikimu ne dažiau kaip du kartus per metus perskirstyti valstybės biudžeto asignavimus, numatytus šio įstatymo 4 priede, tarp teismų, atsižvelgiant į t […]
9) perskirstyti Lietuvos 2007–2013 metų Europos Sąjungos struktūrinės paramos panaudojimo strategiją įgyvendinančių veiksmų programų (toliau – veiksmų programos) projektų […]
2. Valstybės institucijoms ir įstaigoms, nurodytoms šio įstatymo 5 ir 6 prieduose, suteikiama teisė perskirstyti specialias tikslines dotacijas tarp savivaldybių ir tarp  […]
3. Finansų ministerijai suteikiama teisė:
1) skolintis valstybės vardu, kai yra poreikis ir kai dėl to nėra pažeidžiamos šio įstatymo 11 ir 22 straipsnių nuostatos: su valstybės skola susijusioms išlaidoms apmokė […]
2) leisti įmokėtų biudžetinių įstaigų pajamų, valstybės biudžeto pajamų iš mokesčių dalies ir kitų lėšų, įstatymais ir kitais teisės aktais skiriamų programoms finansuoti […]
3) kompensuoti nustatyta tvarka Lietuvos Respublikos atstovų kelionių į Europos Sąjungos Tarybos darbo organų susitikimus išlaidas iš šiam tikslui Finansų ministerijos as […]
4) kompensuoti nustatyta tvarka 2009–2014 metų Europos ekonominės erdvės ir Norvegijos finansinių mechanizmų programų operatorių ir kitų susijusių institucijų atstovų kom […]
5) perimti nuo 2018 m. sausio 1 d. iš Valstybinio socialinio draudimo fondo valdybos prie Lietuvos Respublikos socialinės apsaugos ir darbo ministerijos, kaip skolininkės […]
6) pasirašyti dokumentus su Valstybinio socialinio draudimo fondo valdyba prie Lietuvos Respublikos socialinės apsaugos ir darbo ministerijos, reikalingus Valstybinio soc […]
7) pervesti Vilniaus miesto savivaldybei Finansų ministerijos asignavimuose numatytus 18 600 tūkst. eurų vykdant Vilniaus apygardos administracinio teismo 2016 m. rugsėjo […]
8) paskirstyti tradicinių Lietuvos bažnyčių ir religinių organizacijų vadovybėms lėšas, numatytas Finansų ministerijos asignavimuose tradicinių Lietuvos religinių bendruo […]
4. Švietimo ir mokslo ministerijai suteikiama teisė:
>>> 1) paskirstyti pagal aukštąsias mokyklas Švietimo ir mokslo ministerijos asignavimuose numatytas lėšas, skirtas studentų, 2018 metais priimamų studijuoti pagal pirmosios pakopos, vientisųjų, antrosios pakopos ir profesinių studijų programas, studijų ir kitoms išlaidoms;
2) Vyriausybės nustatyta tvarka paskirstyti savivaldybėms Švietimo ir mokslo ministerijos asignavimuose numatytas lėšas mokinių, kurie mokosi pagal ikimokyklinio, priešmokyklinio, pradinio, pagrindinio ir vidurinio ugdymo programas, mokymo reikmėms tenkinti ir perskirstyti specialią tikslinę dotaciją mokymo reikmėms finansuoti tarp savivaldybių, taip pat tarp savivaldybių ir Švietimo ir mokslo ministerijos ir atvirkščiai;
3) paskirstyti pagal savivaldybes ir valstybines mokyklas, teikiančias bendrojo, ikimokyklinio, priešmokyklinio ir profesinio ugdymo programas, Švietimo ir mokslo ministerijos asignavimuose numatytas lėšas, skirtas išlaidoms, susijusioms su valstybinių ir savivaldybių mokyklų bendrojo, ikimokyklinio, priešmokyklinio ir profesinio ugdymo mokytojų, auklėtojų, priešmokyklinio ugdymo pedagogų skaičiaus optimizavimu, apmokėti;
4) paskirstyti neformaliajam vaikų švietimui skirtas lėšas savivaldybėms, kurias savivaldybės perskirsto neformaliojo vaikų švietimo teikėjams, išskyrus atvejus, kai neformaliojo vaikų švietimo teikėja yra mokykla, teikianti bendrąjį ugdymą;
5) paskirstyti pagal savivaldybes ir valstybines mokyklas, teikiančias bendrojo, ikimokyklinio, priešmokyklinio ir profesinio ugdymo programas, Švietimo ir mokslo ministerijos asignavimuose numatytas lėšas, skirtas pedagoginių darbuotojų darbo apmokėjimo sąlygoms gerinti;
6) paskirstyti pagal savivaldybes Švietimo ir mokslo ministerijos asignavimuose numatytas lėšas, skirtas tarpinstitucinio bendradarbiavimo koordinatorių pareigybėms išlaikyti;
7) paskirstyti pagal valstybines mokslo ir studijų institucijas Švietimo ir mokslo ministerijos asignavimuose numatytas lėšas, skirtas šių institucijų tinklo optimizavimui įgyvendinti ir kitoms priemonėms, susijusioms su mokslo ir studijų kokybės, dėstytojų, mokslo darbuotojų ir kitų tyrėjų darbo apmokėjimo sąlygų gerinimu.
5. Krašto apsaugos ministerijai, suderinus su Finansų ministerija, suteikiama teisė:
1) perskirstyti asignavimus išlaidoms ir juos naudoti turtui įsigyti ir investicijų projektams, jeigu tai būtina nacionaliniam saugumui užtikrinti ar tarptautiniams įsipa […]
2) perskirstyti asignavimus turtui įsigyti ir juos naudoti investicijų projektams, taip pat perskirstyti asignavimus investicijų projektams ir juos naudoti turtui įsigyti […]
3) naudoti paliekamus 3 mėnesių išlaidų dydžio pereinamuosius 2017 metų lėšų likučius, esančius tarptautinių operacijų karinio vieneto, dislokuoto užsienio valstybėje, są […]
4) naudoti 2017 metais planuotas, bet nepanaudotas valstybės biudžeto asignavimų sumas pagal su užsienio tiekėjais sudarytas sutartis dėl investicijų projektų, ginklų ir  […]
5) naudoti neliečiamoms atsargoms kaupti viršijant Seimo patvirtintas bendras asignavimų sumas 2017 metais nepanaudotus valstybės biudžeto asignavimus, jeigu dėl to nėra  […]
6. Lietuvos Respublikos aplinkos ministerijai suteikiama teisė įgalioti Aplinkos ministerijos Aplinkos projektų valdymo agentūrą vykdyti lėšų susigrąžinimą pagal įgyvendi […]
7. Lietuvos Respublikos susisiekimo ministerijai suteikiama teisė:
1) įgalioti Transporto investicijų direkciją vykdyti lėšų susigrąžinimą pagal įgyvendintas asignavimų valdytojo programas, kuriose buvo numatytos lėšos 2000–2006 metų San […]
2) įgalioti Informacinės visuomenės plėtros komitetą prie Susisiekimo ministerijos vykdyti pagal 2007–2013 metų Ekonomikos augimo veiksmų programos 3 prioritetą „Informac […]
3) skirti iš Kelių priežiūros ir plėtros programos finansavimo lėšų 50 000 tūkst. eurų programai „Valstybinės reikšmės žvyrkelių asfaltavimo kelių atkarpoms, jungiančioms […]
8. Lietuvos Respublikos kultūros ministerijai, Švietimo ir mokslo ministerijai ir Lietuvos Respublikos užsienio reikalų ministerijai suteikiama teisė teikti dotacijas užs […]
9. Lietuvos Respublikos ūkio ministerijai suteikiama teisė skirti lėšas investuotojams, vykdant įsipareigojimus, nustatytus investicijų sutartyse, sudarytose vadovaujanti […]
10. Užsienio reikalų ministerijai, suderinus su Finansų ministerija, suteikiama teisė naudoti paliekamus vieno mėnesio išlaidų dydžio pereinamuosius 2017 metų lėšų likuči […]
11. Asignavimų valdytojams, suderinus su Finansų ministerija, suteikiama teisė Europos Sąjungos ir kitos tarptautinės finansinės paramos lėšų viršplanines įmokas į biudže […]

### b8b22f9fe59a
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos švietimo ir mokslo ministerija“, kuri paskutinį teisės aktą registre priėmė 2018-12-27
Register: „Lietuvos Respublikos švietimo ir mokslo ministerija“ adopted 5483 acts, the first 1994-08-26, the last 2018-12-27.
Adopted / register number of the citing law: Lietuvos Respublikos 2018 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas

---

## Lietuvos Respublikos juridinių asmenų nemokumo įstatymas
Citing article, whole:
154 straipsnis. Įstatymo taikymas
¶1 Įsigaliojus šiam įstatymui, kituose teisės aktuose:
1) vartojamos sąvokos „bankroto administratorius“ ir „restruktūrizavimo administratorius“ atitinka šiame įstatyme vartojamą sąvoką „nemokumo administratorius“;
2) nurodytas juridinio asmens teisinis statusas „bankrutavęs“ atitinka šiame įstatyme nurodytą juridinio asmens teisinį statusą „likviduojamas dėl bankroto“;
>>> 3) nuorodos į Įmonių restruktūrizavimo įstatymą ar Įmonių bankroto įstatymą laikomos nuorodomis į Lietuvos Respublikos juridinių asmenų nemokumo įstatymą.

### 153d34d4ce89
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2020-01-01: Lietuvos Respublikos įmonių bankroto įstatymas
Register: the cited law is not in force since 2020-01-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos įmonių bankroto įstatymas; būsena – negalioja; priimtas 2001-03-20; įsigaliojo 2001-07-01; nebegalioja nuo 2020-01-01 (https://e-tar.lt/portal/lt/legalAct/TAR.0808D5C392B2). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos juridinių asmenų nemokumo įstatymas

---

## Lietuvos Respublikos politinių organizacijų įstatymas
Citing article, whole:
37 straipsnis. Įstatymo pripažinimas netekusiu galios
>>> ¶1 Pripažinti netekusiu galios Lietuvos Respublikos politinių partijų įstatymą Nr. I-606 su visais pakeitimais ir papildymais.

### 6bdd569f1413
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2022-09-17: Lietuvos Respublikos politinių partijų įstatymas
Register: the cited law is not in force since 2022-09-17.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos politinių partijų įstatymas; būsena – negalioja; priimtas 1990-09-25; įsigaliojo 1990-09-29; nebegalioja nuo 2022-09-17 (https://e-tar.lt/portal/lt/legalAct/TAR.8624542DCE85). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos politinių organizacijų įstatymas
