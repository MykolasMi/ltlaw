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

## Lietuvos Respublikos asociacijų įstatymas
Citing article, whole:
19 straipsnis. Įstatymų pripažinimas netekusiais galios
¶1 Įsigaliojus šiam Įstatymui, netenka galios:
>>> 1) Lietuvos Respublikos visuomeninių organizacijų įstatymas (Žin., 1995, Nr. 18-400);
>>> 2) Lietuvos Respublikos įstatymas „Dėl Lietuvos Respublikos visuomeninių organizacijų įstatymo įgyvendinimo“ (Žin., 1995, Nr. 18-401);
3) Lietuvos Respublikos asociacijų įstatymas (Žin., 1996, Nr. 32-786);
>>> 4) Lietuvos Respublikos įstatymo „Dėl Lietuvos Respublikos visuomeninių organizacijų įstatymo įgyvendinimo“ 1 ir 3 straipsnių pakeitimo įstatymas (Žin., 1996, Nr. 53-1251);
5) Lietuvos Respublikos visuomeninių organizacijų įstatymo 17 straipsnio pakeitimo įstatymas (Žin., 1997, Nr. 65-1545);
>>> 6) Lietuvos Respublikos visuomeninių organizacijų įstatymo pakeitimo įstatymas (Žin., 1998, Nr. 59-1653);
7) Lietuvos Respublikos asociacijų įstatymo 15 straipsnio pakeitimo ir papildymo įstatymas (Žin., 2001, Nr. 52-1815).
¶2 Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
¶3 RESPUBLIKOS PREZIDENTAS ROLANDAS PAKSAS
¶4 Pakeitimai:
1.
¶5 Lietuvos Respublikos Seimas, Įstatymas
¶6 Lietuvos Respublikos asociacijų įstatymo 5, 6, 12 straipsnių pakeitimo ir papildymo įstatymas
2.
¶7 Lietuvos Respublikos Seimas, Įstatymas
¶8 Lietuvos Respublikos asociacijų įstatymo 8 straipsnio pakeitimo įstatymas
3.
¶9 Lietuvos Respublikos Seimas, Įstatymas
¶10 Lietuvos Respublikos asociacijų įstatymo Nr. IX-1969 8, 9 ir 10 straipsnių pakeitimo įstatymas
4.
¶11 Lietuvos Respublikos Seimas, Įstatymas
¶12 Lietuvos Respublikos asociacijų įstatymo Nr. IX-1969 10 straipsnio pakeitimo įstatymas
5.
¶13 Lietuvos Respublikos Seimas, Įstatymas
¶14 Lietuvos Respublikos asociacijų įstatymo Nr. IX-1969 8, 9, 10, 16 ir 17 straipsnių pakeitimo ir Įstatymo papildymo 10-1 straipsniu įstatymas
6.
¶15 Lietuvos Respublikos Seimas, Įstatymas
¶16 Lietuvos Respublikos asociacijų įstatymo Nr. IX-1969 8 straipsnio pakeitimo įstatymas
7.
¶17 Lietuvos Respublikos Seimas, Įstatymas
¶18 Lietuvos Respublikos asociacijų įstatymo Nr. IX-1969 10 straipsnio pakeitimo įstatymas
8.
¶19 Lietuvos Respublikos Seimas, Įstatymas
¶20 Lietuvos Respublikos asociacijų įstatymo Nr. IX-1969 1, 8, 9, 10, 10-1 ir 17 straipsnių pakeitimo įstatymas
9.
¶21 Lietuvos Respublikos Seimas, Įstatymas
¶22 Lietuvos Respublikos asociacijų įstatymo Nr. IX-1969 2, 8, 9, 10, 12, 13, 15 ir 16 straipsnių pakeitimo įstatymas
10.
¶23 Lietuvos Respublikos Seimas, Įstatymas
¶24 Lietuvos Respublikos asociacijų įstatymo Nr. IX-1969 6 ir 12 straipsnių pakeitimo įstatymas
11.
¶25 Lietuvos Respublikos Seimas, Įstatymas
¶26 Lietuvos Respublikos asociacijų įstatymo Nr. IX-1969 1, 8, 9, 10, 10-1 ir 17 straipsnių pakeitimo ir Įstatymo papildymo 10-2 straipsniu įstatymas
12.
¶27 Lietuvos Respublikos Seimas, Įstatymas
¶28 Lietuvos Respublikos asociacijų įstatymo Nr. IX-1969 14 straipsnio pakeitimo įstatymas

### 84aa6d210c13
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2004-02-14: Lietuvos Respublikos visuomeninių organizacijų įstatymas
Register: the cited law is not in force since 2004-02-14.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos visuomeninių organizacijų įstatymas; būsena – negalioja; priimtas 1995-02-02; įsigaliojo 1995-03-01; nebegalioja nuo 2004-02-14 (https://e-tar.lt/portal/lt/legalAct/TAR.D65FBAE9B378). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos asociacijų įstatymas

### 1569481bbd9f
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2004-02-14: Lietuvos Respublikos visuomeninių organizacijų įstatymas
Register: the cited law is not in force since 2004-02-14.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos visuomeninių organizacijų įstatymas; būsena – negalioja; priimtas 1995-02-02; įsigaliojo 1995-03-01; nebegalioja nuo 2004-02-14 (https://e-tar.lt/portal/lt/legalAct/TAR.D65FBAE9B378). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos asociacijų įstatymas

### ea5c6aa602fe
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2004-02-14: Lietuvos Respublikos visuomeninių organizacijų įstatymas
Register: the cited law is not in force since 2004-02-14.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos visuomeninių organizacijų įstatymas; būsena – negalioja; priimtas 1995-02-02; įsigaliojo 1995-03-01; nebegalioja nuo 2004-02-14 (https://e-tar.lt/portal/lt/legalAct/TAR.D65FBAE9B378). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos asociacijų įstatymas

### 589207c59968
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2004-02-14: Lietuvos Respublikos visuomeninių organizacijų įstatymas
Register: the cited law is not in force since 2004-02-14.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos visuomeninių organizacijų įstatymas; būsena – negalioja; priimtas 1995-02-02; įsigaliojo 1995-03-01; nebegalioja nuo 2004-02-14 (https://e-tar.lt/portal/lt/legalAct/TAR.D65FBAE9B378). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos asociacijų įstatymas

---

## Lietuvos Respublikos alternatyviųjų kolektyvinio investavimo subjektų valdytojų įstatymas
Citing article, long: the part in question whole, the rest shortened:
24 straipsnis. Pareiga perduoti turtą depozitoriumui ir depozitoriumo veikla
1. Kolektyvinio investavimo subjekto valdymo įmonė privalo užtikrinti, kad jos valdomo kolektyvinio investavimo subjekto turtą saugotų vienas depozitoriumas, kurio paskyr […]
2. Kolektyvinio investavimo subjekto depozitoriumu gali būti:
1) licencijuota kredito įstaiga, turinti teisę Lietuvos Respublikoje ar kitoje valstybėje narėje teikti investicines paslaugas, arba šios įstaigos filialas, įsteigtas Lie […]
2) licencijuota finansų maklerio įmonė, kuri turi teisę Lietuvos Respublikoje ar kitoje valstybėje narėje teikti papildomas finansinių priemonių saugojimo ir administravi […]
>>> 3. Kolektyvinio investavimo subjekto, kuris atitinka šio straipsnio 4 dalyje nustatytas sąlygas, depozitoriumu taip pat gali būti juridinis asmuo, šio įstatymo [[25 straipsnyje]] nustatyta tvarka įtrauktas į Kolektyvinio investavimo subjektų, kurie investuoja į kitą turtą negu finansinės priemonės, depozitoriumų sąrašą (toliau – Sąrašas) ir turintis teisę verstis depozitoriumo veikla (toliau – kolektyvinio investavimo subjektų, kurie investuoja į kitą turtą negu finansinės priemonės, depozitoriumas). Kolektyvinio investavimo subjektų, kurie investuoja į kitą turtą negu finansinės priemonės, depozitoriumams mutatis mutandis taikomos šio įstatymo nuostatos, reglamentuojančios depozitoriumams taikomus reikalavimus, jų teises ir pareigas, veiklą ir jiems tenkančią atsakomybę.
4. Šio straipsnio 3 dalis taikoma, jeigu kolektyvinio investavimo subjektas atitinka šias abi sąlygas:
1) kolektyvinio investavimo subjekto dalyviai mažiausiai 5 metus nuo kolektyvinio investavimo subjekto steigimo neturi teisės kreiptis dėl savo įgytų investicinių vienetų […]
2) kolektyvinio investavimo subjekto turtas nėra investuojamas į finansines priemones, išskyrus atvejus, kai investuojama į emitentų išleistus vertybinius popierius arba  […]
5. Valdymo įmonė negali būti kolektyvinio investavimo subjekto depozitoriumu.
6. Lietuvos Respublikoje ar kitoje valstybėje narėje įsteigto kolektyvinio investavimo subjekto depozitoriumas turi būti įsteigtas toje pačioje valstybėje narėje, kurioje […]
7. Trečiojoje valstybėje įsteigto kolektyvinio investavimo subjekto depozitoriumas gali būti įsteigtas:
1) trečiojoje valstybėje, kurioje įsteigtas kolektyvinio investavimo subjektas;
2) Lietuvos Respublikoje, jeigu trečiojoje valstybėje įsteigtą kolektyvinio investavimo subjektą valdo Lietuvos Respublikoje licenciją gavusi valdymo įmonė;
3) kitoje valstybėje narėje, kuri yra trečiojoje valstybėje įsteigtos valdymo įmonės referencinė valstybė narė.
8. Trečiojoje valstybėje įsteigto kolektyvinio investavimo subjekto depozitoriumas gali būti įsteigtas trečiojoje valstybėje, kai tenkinamos visos šios sąlygos:
1) depozitoriumo įsteigimo vieta atitinka šio straipsnio 7 dalyje nustatytus reikalavimus;
2) depozitoriumui taikomi rizikos ribojimo reikalavimai, įskaitant minimalaus kapitalo reikalavimus;
3) depozitoriumo priežiūros institucijos vykdoma priežiūra ir poveikio priemonės yra tokios pat griežtos, kaip nustatytos Lietuvos Respublikoje, ar griežtesnės, o jų įgyv […]
4) priežiūros institucija yra pasirašiusi susitarimus dėl bendradarbiavimo ir keitimosi informacija su depozitoriumo priežiūros institucija;
5) Lietuvos Respublika, kurioje yra registruota trečiojoje valstybėje įsteigto kolektyvinio investavimo subjekto valdymo įmonė, ir kitos valstybės narės, kuriose ketinama […]
6) trečioji valstybė, kurioje įsteigtas kolektyvinio investavimo subjekto depozitoriumas, nėra įtraukta į Finansinių veiksmų darbo grupės (FVDG) (angl. Financial Action T […]
7) trečiojoje valstybėje įsteigto kolektyvinio investavimo subjekto depozitoriumo atsakomybės taikymo sąlygos yra ne mažesnės, negu nurodyta šio įstatymo 31 straipsnyje,  […]
9. Be kitų šiame straipsnyje nurodytų funkcijų, depozitoriumas:
1) užtikrina, kad kolektyvinio investavimo subjekto investicinių vienetų ar akcijų pardavimas, išleidimas, atpirkimas, išpirkimas ir panaikinimas būtų vykdomi pagal taiky […]
2) užtikrina, kad kolektyvinio investavimo subjekto investiciniam vienetui ar akcijai tenkanti grynųjų aktyvų vertė būtų apskaičiuojama pagal Reglamentą (ES) Nr. 231/2013 […]
3) vykdo valdymo įmonės nurodymus, nebent jie prieštarautų Reglamentui (ES) Nr. 231/2013, taikytinai nacionalinei teisei ar steigimo dokumentams;
4) užtikrina, kad vykdant sandorius, susijusius su kolektyvinio investavimo subjekto turtu, kiekviena kolektyvinio investavimo subjektui priklausanti suma būtų pervedama  […]
5) užtikrina, kad kolektyvinio investavimo subjekto pajamos būtų naudojamos vadovaujantis taikytina nacionaline teise ir steigimo dokumentais.
10. Vykdydamas pavestas funkcijas, depozitoriumas veikia nešališkai, sąžiningai ir geriausiais kolektyvinio investavimo subjekto ir jo investuotojų interesais, privalo ve […]
11. Depozitoriumas nevykdo su kolektyvinio investavimo subjektu arba jo valdymo įmone susijusios veiklos, kuri gali sukelti kolektyvinio investavimo subjekto, kolektyvini […]
12. Jeigu priežiūros institucija nesutinka su kitos valstybės narės priežiūros institucijos atliktais vertinimais dėl kolektyvinio investavimo subjekto depozitoriumo įsis […]
13. Depozitoriumas užtikrina tinkamą kolektyvinio investavimo subjekto pinigų srautų priežiūrą, ypač užtikrindamas, kad būtų gauti visi investuotojų arba jų vardu atlieka […]

### 0c7a83fc03e9
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 24 str. 3 d. siunčia į 25 str., o 25 str. 1 d. ( alternatyviųjų kolektyvinio investavimo subjektų ) siunčia atgal į 24 str. 3 d.
Reference: „25 straipsnyje“ at 24 str. 3 d.
The other provision (25 str. 1 d.): Teisę verstis kolektyvinio investavimo subjektų, kurie investuoja į kitą turtą negu finansinės priemonės, depozitoriumo veikla, kai ši teisė įgyjama vadovaujantis šio įstatymo 24 straipsnio 3 dalimi, asmuo įgyja nuo dienos, kai priežiūros institucija priima sprendimą įrašyti jį į Sąrašą.
Adopted / register number of the citing law: Lietuvos Respublikos alternatyviųjų kolektyvinio investavimo subjektų valdytojų įstatymas

---

## Lietuvos Respublikos vienkartinio gyventojų turto deklaravimo įstatymas
Citing article, whole:
6 straipsnis. Įstatymų pripažinimas netekusiais galios
¶1 Įsigaliojus šiam Įstatymui, pripažįstami netekusiais galios:
1) Lietuvos Respublikos įstatymas „Dėl brangų turtą įsigijusių arba įsigyjančių Lietuvos Respublikos gyventojų pajamų deklaravimo“ (Žin., 1993, Nr. 70-1304);
2) Lietuvos Respublikos įstatymas „Dėl Lietuvos Respublikos įstatymo „Dėl brangų turtą įsigijusių arba įsigyjančių Lietuvos Respublikos gyventojų pajamų deklaravimo“ pakeitimo ir papildymo“ (Žin., 1995, Nr. 44-1075);
3) Lietuvos Respublikos įstatymo „Dėl Lietuvos Respublikos gyventojų pajamų brangiam turtui įsigyti arba kitų įsigytų bei perleidžiamų lėšų deklaravimo“ 12^(2) straipsnio pakeitimo ir papildymo įstatymas (Žin., 1996, Nr. 30-734);
4) Lietuvos Respublikos įstatymo „Dėl Lietuvos Respublikos gyventojų pajamų brangiam turtui įsigyti arba kitų įsigytų bei perleidžiamų lėšų deklaravimo“ 3 ir 12^(2) straipsnių pakeitimo įstatymas (Žin., 1997, Nr. 28-663);
5) Lietuvos Respublikos įstatymo „Dėl Lietuvos Respublikos gyventojų pajamų brangiam turtui įsigyti arba kitų įsigytų bei perleidžiamų lėšų deklaravimo“ 3, 8, 10 straipsnių pakeitimo ir papildymo įstatymas (Žin., 2000, Nr. 85-2582);
>>> 6) Lietuvos Respublikos azartinių lošimų įstatymo, Darbo sutarties įstatymo, Įstatymo „Dėl Lietuvos Respublikos gyventojų pajamų brangiam turtui įsigyti arba kitų įsigytų bei perleidžiamų lėšų deklaravimo“, Gyventojų turto ir pajamų deklaravimo įstatymo pakeitimo įstatymo trečiasis skirsnis (Žin., 2002, Nr. 116-5191).
¶2 Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
¶3 RESPUBLIKOS PREZIDENTAS ROLANDAS PAKSAS
¶4 _________________
¶5 Pakeitimai:
1.
¶6 Lietuvos Respublikos Seimas, Įstatymas
¶7 VIENKARTINIO GYVENTOJŲ TURTO DEKLARAVIMO ĮSTATYMO PAPILDYMO 4(1) STRAIPSNIU ĮSTATYMAS
¶8 *** Pabaiga ***
¶9 Redagavo: Aušrinė Trapinskienė (2004-03-30)
¶10 [email protected]

### e5d73213d78c
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 1996-05-29: Lietuvos Respublikos gyventojų turto ir pajamų deklaravimo įstatymas
Register: the cited law is not in force since 1996-05-29.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos gyventojų turto ir pajamų deklaravimo įstatymas; būsena – negalioja; priimtas 1994-12-22; įsigaliojo 1995-01-01; nebegalioja nuo 1996-05-29 (https://e-tar.lt/portal/lt/legalAct/TAR.57C3DC07BF71). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos vienkartinio gyventojų turto deklaravimo įstatymas

---

## Lietuvos Respublikos įmonių ir įmonių grupių atskaitomybės įstatymas
Citing article, long: the part in question whole, the rest shortened:
41 straipsnis. Įstatymo įsigaliojimas, įgyvendinimas ir taikymas
1. Šis įstatymas, išskyrus šio straipsnio 2 dalį, įsigalioja 2024 m. liepos 1 d.
2. Vyriausybė ir finansų ministras iki 2024 m. birželio 30 d. priima šio įstatymo įgyvendinamuosius teisės aktus, išskyrus šio straipsnio 5 dalyje nurodytus įgyvendinamuo […]
3. 2025 m. liepos 1 d. įsigalioja tokia šio įstatymo 13 straipsnio 2 dalies redakcija:
„2. Metines (konsoliduotąsias) finansines ataskaitas įmonės (įmonių grupės) parengia pasibaigus jų finansiniams metams pagal finansinių metų ir jų paskutinės dienos duome […]
4. 2025 m. liepos 1 d. įsigalioja tokia šio įstatymo 15 straipsnio redakcija:
„15 straipsnis. Reorganizuojamų arba likviduojamų įmonių papildomi atskaitomybės reikalavimai
1. Likviduojamos įmonės nerengia vadovybės ataskaitos.
2. Jeigu įmonė yra reorganizuojama, ji turi parengti reorganizavimo pabaigos finansinę ataskaitą pagal paskutinės įmonės veiklos dienos iki reorganizavimo pabaigos dienos […]
3. Jeigu nuo finansinių metų pabaigos iki paskutinės įmonės veiklos dienos iki likvidavimo pabaigos dienos praėjo ne daugiau negu 3 mėnesiai, paskutinių iki likvidavimo p […]
4. Reorganizavimo pabaigos finansinės ataskaitos ir likvidavimo pabaigos finansinės ataskaitos turinys detalizuojamas Lietuvos finansinės atskaitomybės standartuose.
5. Šio straipsnio nuostatos dėl reorganizavimo pabaigos finansinės ataskaitos ir likvidavimo pabaigos finansinės ataskaitos rengimo netaikomos įmonėms, tvarkančioms finan […]
5. Vyriausybė ir finansų ministras iki 2025 m. kovo 31 d. priima šio straipsnio 4 dalyje išdėstyto Įmonių ir įmonių grupių atskaitomybės įstatymo 15 straipsnio įgyvendina […]
6. 2026 m. sausio 1 d. šio įstatymo 36 straipsnis papildomas 9 dalimi:
„9. Juridinių asmenų registro duomenų tvarkytojas nepriima įmonės (įmonių grupės) pateikto metinių (konsoliduotųjų) finansinių ataskaitų rinkinio be auditoriaus išvados,  […]
7. 2023 m. gruodžio 31 d. pasibaigusių finansinių metų ataskaitų kokybės stebėsenai taikomas iki šio įstatymo įsigaliojimo dienos galiojęs teisinis reguliavimas.
8. Jeigu sprendimas dėl įmonės reorganizavimo ar likvidavimo priimamas iki 2025 m. birželio 30 d., rengiant įmonės reorganizavimo ataskaitą ar likvidavimo ataskaitą ir te […]
9. Šio įstatymo 4 ir 5 straipsniuose nurodyti įmonių ir įmonių grupių piniginių dydžių kriterijai, pagal kuriuos nustatoma įmonės kategorija, taikomi rengiant ataskaitas  […]
10. Šio įstatymo nuostatos taikomos rengiant 2024 m. birželio 22 d. ar vėliau prasidedančių ataskaitinių laikotarpių pelno mokesčio informacijos ataskaitas.
11. Finansinių ataskaitų audito ir kitų užtikrinimo paslaugų įstatymo 2 straipsnio 39 dalies 1–3 punktuose nurodytos didelės viešojo intereso įmonės, kurių vidutinis meti […]
11^1. Šio straipsnio 11 dalyje nurodytos didelės viešojo intereso įmonės ir didelės įmonių grupės patronuojančiosios įmonės, kurių per ataskaitinius finansinius metus pas […]
11^2. Šio straipsnio 11^1 dalyje numatyta galimybė šio straipsnio 11^1 dalyje nurodytoms įmonėms neteikti informacijos tvarumo klausimais (konsoliduotosiose) vadovybės at […]
12. Kitos didelės įmonės, negu nurodyta šio straipsnio 11 dalyje, ir kitos didelės įmonių grupės, negu nurodyta šio straipsnio 11 dalyje, patronuojančiosios įmonės (konso […]
13. Mažos ir vidutinės įmonės, kurių vertybiniais popieriais leista prekiauti reguliuojamoje rinkoje, informaciją tvarumo klausimais (konsoliduotojoje) vadovybės ataskait […]
14. Kai (konsoliduotąją) informaciją tvarumo klausimais (konsoliduotojoje) vadovybės ataskaitoje pradėjusi teikti (patronuojančioji) įmonė pirmuosius 3 metus neturi visos […]
15. Mažos ir vidutinės įmonės, kurių vertybiniais popieriais leista prekiauti reguliuojamoje rinkoje, mažos ir nesudėtingos įstaigos, apibrėžtos Reglamento (ES) Nr. 575/2 […]
16. Jeigu patronuojančioji įmonė, kuri yra trečiosios valstybės įmonė, ataskaitiniais laikotarpiais, prasidėjusiais iki 2030 metų, nerengia trečiosios valstybės įmonės ko […]
17. Šio straipsnio 16 dalyje nurodytu atveju patronuojamoji įmonė konsoliduotojoje tvarumo ataskaitoje pateikia Taksonomijos reglamento 8 straipsnyje nurodytą atskleistin […]
18. Šio straipsnio 16 dalyje nurodytą konsoliduotąją tvarumo ataskaitą rengia Lietuvos Respublikoje įsteigta patronuojamoji įmonė, kai ji yra viena iš įmonių grupės Europ […]
19. Lietuvos Respublikoje įsteigta patronuojamoji įmonė, pagal šio straipsnio 16 dalyje nustatytus reikalavimus parengusi konsoliduotąją tvarumo ataskaitą, ją skelbia šio […]
20. Šio straipsnio 16 dalyje nurodyta konsoliduotoji tvarumo ataskaita laikoma atitinkančia patronuojančiosios trečiosios valstybės įmonės konsoliduotąją tvarumo ataskait […]
21. Šio įstatymo 26 straipsnyje nustatyti reikalavimai dėl trečiųjų valstybių įmonių tvarumo ataskaitų prieinamumo visuomenei užtikrinimo taikomi 2028 m. sausio 1 d. ar v […]
22. Įsigaliojus šiam įstatymui:
>>> 1) kituose teisės aktuose nuorodos į Lietuvos Respublikos įmonių atskaitomybės įstatymą ir Lietuvos Respublikos įmonių grupių konsoliduotosios atskaitomybės įstatymą laikomos nuorodomis į Lietuvos Respublikos įmonių ir įmonių grupių atskaitomybės įstatymą;
2) kituose teisės aktuose, reglamentuojančiuose juridinių asmenų, kuriems taikomas šis įstatymas, veiklą, sąvokos „metinis pranešimas“, „veiklos ataskaita“ atitinka sąvoką „vadovybės ataskaita“.

### 49ba37357cb7
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2024-07-01: Lietuvos Respublikos įmonių grupių konsoliduotosios atskaitomybės įstatymas
Register: the cited law is not in force since 2024-07-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos įmonių grupių konsoliduotosios atskaitomybės įstatymas; būsena – negalioja; priimtas 2001-11-06; įsigaliojo 2004-01-01; nebegalioja nuo 2024-07-01 (https://e-tar.lt/portal/lt/legalAct/TAR.AB44F084071E). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įmonių ir įmonių grupių atskaitomybės įstatymas

---

## Lietuvos Respublikos papildomo socialinio draudimo pensijų ir valstybinių pensijų indeksavimo 2022 metais įstatymas
Citing article, whole:
1 straipsnis. Įstatymo paskirtis ir taikymas
1. Šio įstatymo paskirtis – siekiant mažinti dėl infliacijos kilusius neigiamus ekonominius ir socialinius padarinius, nustatyti papildomą socialinio draudimo pensijų ir valstybinių pensijų indeksavimą 2022 metais, papildomai indeksuotų šio straipsnio 2 dalyje nurodytų pensijų mokėjimo tvarką ir papildomo indeksavimo finansavimo šaltinius.
2. Šis įstatymas taikomas papildomai indeksuojant:
1) socialinio draudimo pensijas ir kompensacijas, nurodytas Lietuvos Respublikos socialinio draudimo pensijų įstatymo 5 straipsnio 1, 2 ir 4 punktuose, 58 straipsnio 1 dalyje ir 62 straipsnyje (toliau kartu – pensijos);
>>> 2) valstybines pensijas, nurodytas Lietuvos Respublikos valstybinių pensijų įstatymo [[1 straipsnio 1 dalies 1–5 punktuose]], pareigūnų ir karių valstybinės pensijos priedą už tarnybą, nurodytą Lietuvos Respublikos pareigūnų ir karių valstybinių pensijų įstatymo 15 straipsnyje (toliau – pareigūnų ir karių valstybinės pensijos priedas).
3. Šiame įstatyme vartojamos sąvokos suprantamos taip, kaip jos apibrėžtos Socialinio draudimo pensijų įstatyme ir Valstybinių pensijų įstatyme.

Cited law (Lietuvos Respublikos valstybinių pensijų įstatymas), 1 straipsnis today:
1 straipsnis. Įstatymo paskirtis
1. Šis įstatymas nustato:
1) Lietuvos Respublikos pirmojo ir antrojo laipsnių valstybinių pensijų, nukentėjusiųjų asmenų valstybinių pensijų, Lietuvos Respublikos Prezidento (toliau – Respublikos Prezidentas) sutuoktinio valstybinių pensijų rūšis ir jų skyrimo, apskaičiavimo, mokėjimo sąlygas, tvarką bei dydžio matą;
2) mokslininkų valstybinių pensijų, skiriamų pagal Lietuvos Respublikos mokslininkų valstybinių pensijų laikinąjį įstatymą, (toliau – mokslininkų valstybinės pensijos) dydžio matą;
3) pareigūnų ir karių valstybinių pensijų, skiriamų pagal Lietuvos Respublikos pareigūnų ir karių valstybinių pensijų įstatymą, (toliau – pareigūnų ir karių valstybinės pensijos), mokslininkų valstybinių pensijų ir teisėjų valstybinių pensijų, skiriamų pagal Lietuvos Respublikos teisėjų valstybinių pensijų įstatymą, (toliau – teisėjų valstybinės pensijos) indeksavimą ir šių valstybinių pensijų mokėjimo su kita valstybine pensija tvarką;
4) pirmojo ir antrojo laipsnių valstybinių pensijų, nukentėjusiųjų asmenų valstybinių pensijų, Respublikos Prezidento sutuoktinio valstybinių pensijų, pareigūnų ir karių valstybinių pensijų ir mokslininkų valstybinių pensijų dydžio ribojimą.
2. Šiame įstatyme vartojamos sąvokos suprantamos taip, kaip apibrėžiamos Lietuvos Respublikos valstybinio socialinio draudimo įstatyme, Lietuvos Respublikos socialinio draudimo pensijų įstatyme, Lietuvos Respublikos asmens su negalia teisių apsaugos pagrindų įstatyme ir Lietuvos Respublikos socialinių paslaugų įstatyme.

### 63c87f445c7f
Tool says: the cited place does not exist in the other law.
Details: „1 straipsnio 1 dalies 1–5 punktuose“ → Lietuvos Respublikos valstybinių pensijų įstatymas 1 str. 1 d. 5 p.
Reference: „1 straipsnio 1 dalies 1–5 punktuose“ at 1 str. 2 d. 2 p.
Adopted / register number of the citing law: Lietuvos Respublikos papildomo socialinio draudimo pensijų ir valstybinių pensijų indeksavimo 2022 metais įstatymas

---

## Lietuvos Respublikos Lietuvos kultūros tarybos įstatymas
Citing article, whole:
10 straipsnis. Tarybos ekspertai
1. Taryba, vadovaudamasi kultūros ir meno sričių bei teritorijų atstovavimo įvairovės principu, viešojo konkurso būdu atrenka ekspertus, kurie teikia Tarybos narių susirinkimo sprendimams priimti būtinas išvadas. Ekspertai skiriami ne ilgesnei kaip 2 metų kadencijai. Tas pats asmuo Tarybos ekspertu gali būti skiriamas ne daugiau kaip dvi kadencijas iš eilės. Personalinės Tarybos ekspertų darbo grupių sudėtys viešinamos Tarybos nustatyta tvarka.
2. Taryba prireikus gali kviesti papildomus Lietuvos ir užsienio ekspertus teikti konsultacijas ir išvadas.
3. Sprendimus dėl lėšų skyrimo Tarybos narių susirinkimas priima tik įvertinęs ekspertų išvadas. Tarybos narių susirinkimas turi teisę po diskusijos su išvadą rengusiais ekspertais priimti kitokį negu ekspertų rekomenduotą sprendimą. Šiuo atveju sprendimo pagrindimas fiksuojamas Tarybos narių susirinkimo posėdžio protokole.
>>> 4. Ekspertu gali būti tik nepriekaištingos reputacijos, kaip ji apibrėžta Valstybės tarnybos įstatyme, asmuo, turintis specialiųjų žinių, įgūdžių, kompetencijos ir patirties, reikalingų jam pavedamoms užduotims spręsti.
TAR pastaba. 10 straipsnio 4 dalis netaikoma Lietuvos kultūros tarybos ekspertams, atrinktiems iki įstatymo Nr. XIV-697 įsigaliojimo dienos (2022-01-01), jeigu Valstybės tarnybos įstatyme numatytos sąlygos, dėl kurių Lietuvos kultūros tarybos ekspertai nėra laikomi nepriekaištingos reputacijos, atsirado iki įstatymo Nr. XIV-697 įsigaliojimo dienos (2022-01-01).
5. Ekspertai Tarybai teikia išvadas dėl kiekvieno vertinamo projekto. Prieš pradėdami vertinti jiems pateiktus dokumentus, ekspertai užpildo Tarybos nustatytos formos nešališkumo deklaraciją ir konfidencialumo pasižadėjimą.
6. Atliekant dokumentų, kuriais grindžiamas finansavimo suteikimo prašymas, ekspertizę, su šiais dokumentais dirba ne mažiau kaip 2 nepriklausomi ekspertai, kurių kiekvienas Tarybai pateikia savo išvadas.
7. Ekspertų darbas apmokamas Valstybės ir savivaldybių įstaigų darbuotojų darbo apmokėjimo ir komisijų narių atlygio už darbą įstatyme nustatyta tvarka.

### ba12592083ac
Tool says: a term is said to be defined in a law that does not define it.
Details: Sąvoka „gali būti tik nepriekaištingos reputacijos“ apibrėžiama pagal  valstybės tarnybos įstatymas, bet tarp ten apibrėžtų sąvokų tokios nerasta
A possible definition in the cited law: ['heading', '5 str.']
Every line of the cited law that uses the term in a defining sentence: 4. Lietuvos Respublikos Seimo, Respublikos Prezidento ar Lietuvos Respublikos Vyriausybės paskirtiems valstybės institucijų ir įstaigų vadovams – valstybės pareigūnams, kitiems Seimo, Respublikos Prezidento, Vyriausybės ar Lietuvos Respublikos Ministro Pirmininko paskirtiems valstybės pareigūnams, valstybinių (nuolatinių) komisijų ir tarybų pirmininkams, jų pavaduotojams ir nariams, taip pat pagal specialiuosius įstatymus įsteigtų komisijų, tarybų, fondų valdybų pirmininkams ir nariams mutatis mutandis taikomi šio įstatymo 5 straipsnis (tiek, kiek jų nepriekaištingos reputacijos nereglamentuoj […] | 2. Valstybės tarnautojas arba asmuo, pretenduojantis tapti valstybės tarnautoju, nelaikomas nepriekaištingos reputacijos, jeigu jis: | 3. Įstaigų vadovams ar asmenims, pretenduojantiems tapti įstaigų vadovais, taikomi griežtesni nepriekaištingos reputacijos reikalavimai – šio straipsnio 2 dalyje nustatyti terminai pailginami vienais metais. | 1) jeigu iš Lietuvos Respublikos korupcijos prevencijos įstatymo nustatytais atvejais ir tvarka pateiktos informacijos, iš Viešojo sektoriaus darbuotojų registro informacinės sistemos gautos informacijos apie asmenis, atleistus iš valstybės tarnautojo pareigų už šiurkštų tarnybinį nusižengimą ar pripažintus padariusiais tarnybinį nusižengimą, už kurį jiems turėtų būti skirta tarnybinė nuobauda – atleidimas iš pareigų, iš asmens, siekiančio tapti valstybės tarnautoju, užpildytos deklaracijos ar kitų duomenų, gautų šio įstatymo 5 straipsnio 5 dalyje nustatyta tvarka, paaiškėja, kad jis neatitink […] | 1. Už nepriekaištingą tarnybinių pareigų atlikimą valstybės tarnautojus į pareigas priimantis asmuo, o kai valstybės tarnautoją į pareigas priima Vyriausybė arba savivaldybės taryba, – atitinkamai Ministras Pirmininkas arba savivaldybės taryba gali skatinti šio įstatymo ir kitų teisės aktų nustatyta tvarka. | 18) iš Korupcijos prevencijos įstatymo nustatytais atvejais ir tvarka pateiktos informacijos, iš Viešojo sektoriaus darbuotojų registro informacinės sistemos gautos informacijos apie asmenis, atleistus iš valstybės tarnautojo pareigų už šiurkštų tarnybinį nusižengimą ar pripažintus padariusiais tarnybinį nusižengimą, už kurį jiems turėtų būti skirta tarnybinė nuobauda – atleidimas iš pareigų, iš kitų duomenų, gautų šio įstatymo 5 straipsnio 5 dalyje nustatyta tvarka, paaiškėja, kad valstybės tarnautojas neatitinka nepriekaištingos reputacijos reikalavimų;
Adopted / register number of the citing law: Lietuvos Respublikos Lietuvos kultūros tarybos įstatymas

---

## Lietuvos Respublikos mokesčių administravimo įstatymo 29 straipsnio 7 dalies 4 punkto įgyvendinimo įstatymas
Citing article, whole:
1 straipsnis. Savivaldybių mokestinių pajamų išlyginimas
>>> 1. Savivaldybių mokestinių pajamų dalį, negautą dėl mokestinės nepriemokos pripažinimo beviltiška pagal Mokesčių administravimo įstatymo [[29 straipsnio 7 dalies 4 punktą]] ir priklausiusią pervesti į valstybės iždo sąskaitą, teritorinė valstybinė mokesčių inspekcija perveda į šią sąskaitą iš savivaldybės, kurios asignavimų valdytojo finansinių prievolių suma ar jos dalis buvo padengtos pripažinus šią mokestinę nepriemoką beviltiška, biudžetui priklausančios pajamų dalies. Ši mokestinių pajamų dalis pervedama į valstybės iždo sąskaitą proporcingai kiekvieną mėnesį lygiomis dalimis per trejus metus.
2. Pervesta mokestinių pajamų dalis iš iždo sąskaitos vadovaujantis tų metų Lietuvos Respublikos valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymu paskirstoma kitų savivaldybių biudžetams.

### 054212471c90
Tool says: the reference is older than the law that has this title today.
Details: „29 straipsnio 7 dalies 4 punktą“ → Lietuvos Respublikos mokesčių administravimo įstatymas mokesčių administravimo įstatymo
Reference: „29 straipsnio 7 dalies 4 punktą“ at 1 str. 1 d.
Register: the law that has this title today is in force since 2004-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos mokesčių administravimo įstatymas; būsena – galioja; priimtas 2004-04-13; įsigaliojo 2004-05-01; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.3EB34933E485). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos mokesčių administravimo įstatymo 29 straipsnio 7 dalies 4 punkto įgyvendinimo įstatymas

---

## Lietuvos Respublikos įstatymas dėl dalinės amnestijos akto
Citing article, whole:
4 straipsnis. Nuteistieji, kuriems netaikoma amnestija
1. Amnestija pagal šio įstatymo 1 ir 2 straipsnius netaikoma:
1) asmenims, kuriems paskirtas laisvės atėmimas iki gyvos galvos arba mirties bausmė pakeista laisvės atėmimu iki gyvos galvos;
2) asmenims, nuteistiems už genocidą pagal įstatymą „Dėl atsakomybės už Lietuvos gyventojų genocidą“;
3) nusikaltimų, padarytų grupės asmenų, grupės iš anksto susitarusių asmenų bei organizuotos grupės, organizatoriams;
4) asmenims, pripažintiems itin pavojingais recidyvistais;
5) asmenims, kuriems pagal Baudžiamojo kodekso 47^1 straipsnį bausmės vykdymas yra atidėtas;
>>> 6) asmenims, nuteistiems už itin pavojingus valstybinius nusikaltimus (Baudžiamojo kodekso 62-71 straipsniai), banditizmą (Baudžiamojo kodekso 75 straipsnis), masines riaušes (Baudžiamojo kodekso 78 straipsnis), nelegalų asmenų gabenimą į Lietuvos Respublikos teritoriją, joje arba iš jos ar jų slėpimą sunkinančiomis aplinkybėmis (Baudžiamojo kodekso [[82^1 straipsnio 2 dalis]]), tyčinį nužudymą sunkinančiomis aplinkybėmis (Baudžiamojo kodekso 105 straipsnis), išžaginimą itin sunkinančiomis aplinkybėmis (Baudžiamojo kodekso 118 straipsnio 4 dalis), įkaitų paėmimą (Baudžiamojo kodekso 131^1 straipsnis), itin piktybinį chuliganizmą (Baudžiamojo kodekso 225 straipsnio 3 dalis), nusikalstamą susivienijimą (Baudžiamojo kodekso 227^1 straipsnis), asmens terorizavimą (Baudžiamojo kodekso 227^2 straipsnis), teroro aktą (Baudžiamojo kodekso 227^3 straipsnis), plėšimą (Baudžiamojo kodekso 272 straipsnis), turto prievartavimą (Baudžiamojo kodekso 273 straipsnis), turto pasisavinimą arba iššvaistymą stambiu mastu (Baudžiamojo kodekso 275 straipsnio 3 dalis), kontrabandą stambiu mastu (Baudžiamojo kodekso 312 straipsnio 3 dalis), karo nusikaltimus (Baudžiamojo kodekso 333-344 straipsniai).
>>> 2. Amnestija pagal šio įstatymo 3 straipsnį netaikoma asmenims, išvardytiems šio straipsnio 1 dalies 1-5 punktuose, taip pat asmenims, nuteistiems už sunkių nusikaltimų padarymą (nusikaltimų, kurie jų padarymo metu buvo įtraukti į Baudžiamojo kodekso [[8^1 straipsnį]]).

### 824b398a0150
Tool says: the reference is older than the law that has this title today.
Details: „82^1 straipsnio 2 dalis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „82^1 straipsnio 2 dalis“ at 4 str. 1 d. 6 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl dalinės amnestijos akto

### 2311f007c22e
Tool says: the reference is older than the law that has this title today.
Details: „8^1 straipsnį“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „8^1 straipsnį“ at 4 str. 2 d.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl dalinės amnestijos akto

---

## Lietuvos Respublikos pinigų plovimo ir teroristų finansavimo prevencijos įstatymas
Citing article, long: the part in question whole, the rest shortened:
2 straipsnis. Pagrindinės šio įstatymo sąvokos
1. Artimas pagalbininkas:
1) fizinis asmuo, kuris su šio straipsnio 18 dalyje nurodytas pareigas einančiu ar ėjusiu asmeniu yra to paties juridinio asmens ar juridinio asmens statuso neturinčios o […]
2) fizinis asmuo, kuris yra vienintelis juridinio asmens ar juridinio asmens statuso neturinčios organizacijos, įsteigtos ar veikiančios de facto siekiant turtinės ar kit […]
2. Artimieji šeimos nariai – sutuoktinis, asmuo, su kuriuo registruota partnerystė (toliau – sugyventinis), tėvai, broliai, seserys, vaikai ir vaikų sutuoktiniai, vaikų s […]
3. Dalykiniai santykiai – verslo, profesiniai arba komerciniai kliento ir finansų įstaigų ar kitų įpareigotųjų subjektų santykiai, susiję su jų profesine veikla, kuriuos  […]
3^1. Neteko galios nuo 2026-01-01
3^2. Neteko galios nuo 2026-01-01
3^3. Elektroniniai pinigai – kaip apibrėžta Lietuvos Respublikos elektroninių pinigų ir elektroninių pinigų įstaigų įstatymo 2 straipsnio 1 dalyje. Prie elektroninių pini […]
4. Europos priežiūros institucijos – Europos bankininkystės institucija, įsteigta 2010 m. lapkričio 24 d. Europos Parlamento ir Tarybos reglamentu (ES) Nr. 1093/2010, kur […]
5. Europos Sąjungos valstybė narė – valstybė Europos Sąjungos narė ir Europos ekonominės erdvės valstybė.
6. Fiktyvus bankas – finansų įstaiga arba įstaiga, vykdanti finansų įstaigai lygiavertę veiklą, įsteigta pagal jurisdikciją, pagal kurią ši įstaiga faktiškai neegzistuoja […]
6^1. Finansinė informacija – Finansinių nusikaltimų tyrimo tarnybos prie Lietuvos Respublikos vidaus reikalų ministerijos (toliau – Finansinių nusikaltimų tyrimo tarnyba) […]
6^2. Finansinės analizės informacija – Finansinių nusikaltimų tyrimo tarnybos pagal šio įstatymo 5 straipsnio 1 dalies 2 ir 3 punktus atliktos analizės rezultatai.
7. Finansų įstaigos – Lietuvos Respublikos finansų įstaigų įstatyme apibrėžtos kredito įstaigos ir finansų įmonės, Lietuvos Respublikos mokėjimo įstaigų įstatyme apibrėžt […]
8. Netenka galios 2021-06-03.
9. Įtartina piniginė operacija ar sandoris – piniginė operacija arba sandoris, susiję su turtu, kuris, kaip įtariama, yra tiesiogiai arba netiesiogiai gautas iš nusikalst […]
10. Kiti įpareigotieji subjektai:
1) auditoriai, kurie audito veikla verčiasi savarankiškai, ar audito įmonės (toliau – auditoriai);
2) antstoliai ir antstolio atstovai;
3) finansinės apskaitos ar mokesčių konsultavimo paslaugas teikiantys juridiniai asmenys ir šias paslaugas savarankiškai teikiantys asmenys, taip pat asmenys, kurie, vykd […]
4) notarai, notaro atstovai ir teisę atlikti notarinius veiksmus turintys asmenys, taip pat advokatai ir advokatų padėjėjai, tiek veikiantys kliento vardu ir jo naudai, t […]
5) patikos ar bendrovių steigimo ar administravimo paslaugų teikėjai, nenurodyti šios dalies 1, 3 ir 4 punktuose;
6) asmenys, kurie verčiasi ūkine komercine veikla, apimančia prekybą brangakmeniais, tauriaisiais metalais, kilnojamosiomis kultūros vertybėmis, antikvariniais daiktais a […]
7) azartinius lošimus ir loterijas organizuojančios bendrovės;
8) uždaro tipo investicinės bendrovės;
9) nekilnojamojo turto agentai (brokeriai), tiek veikiantys kliento vardu ir jo naudai, tiek ir padedantys klientui atlikti nekilnojamojo turto pirkimo ar pardavimo sando […]
10) Neteko galios nuo 2026-01-01
11) Neteko galios nuo 2026-01-01
12) asmenys, kurie verčiasi ūkine komercine veikla, apimančia prekybą meno kūriniais ir (ar) tarpininkavimo veiklą prekybos meno kūriniais srityje (įskaitant galerijas ir […]
13) laisvosios zonos, nustatytos atsižvelgiant į 2013 m. spalio 9 d. Europos Parlamento ir Tarybos reglamentą (ES) Nr. 952/2013, kuriuo nustatomas Sąjungos muitinės kodek […]
11. Klientas – fizinis ar juridinis asmuo arba kolektyvinio investavimo subjektas, atliekantys pinigines operacijas arba sudarantys sandorius su finansų įstaiga ar kitu į […]
12. Korespondentiniai santykiai:
1) vieno banko (korespondento) kitam bankui (respondentui) teikiamos banko paslaugos, įskaitant einamosios arba kitų įsipareigojimų sąskaitos ir susijusių paslaugų, pavyz […]
2) finansų įstaigų tarpusavio santykiai, įskaitant atvejus, kai korespondento įstaiga teikia panašias paslaugas respondento įstaigai, ir santykius, užmegztus vertybinių p […]
12^1. Kriptoturtas – kaip apibrėžta 2023 m. gegužės 31 d. Europos Parlamento ir Tarybos reglamento (ES) 2023/1114 dėl kriptoturto rinkų, kuriuo iš dalies keičiami reglame […]
12^2. Kriptoturto adresas – viešuoju raktu iš raidžių, skaitmenų ir (ar) simbolių blokų grandinėje sugeneruojamas adresas (sąskaita), pagal kurį blokų grandinė priskiria  […]
12^3. Kriptoturto paslaugų teikėjas – Reglamento (ES) 2023/1114 3 straipsnio 1 dalies 15 punkte apibrėžtas subjektas, teikiantis vieną ar daugiau kriptoturto paslaugų, ka […]
13. Nacionalinis pinigų plovimo ir teroristų finansavimo rizikos vertinimas – šiame įstatyme nustatytų institucijų, atsakingų už pinigų plovimo ir (ar) teroristų finansav […]
14. Naudos gavėjas – fizinis asmuo, kuris yra kliento (juridinio asmens ar užsienio valstybės įmonės) savininkas arba kontroliuoja klientą, ir (arba) fizinis asmuo, kurio […]
1) juridiniame asmenyje:
a) fizinis asmuo, kuriam priklauso juridinis asmuo ar kuris jį valdo tiesiogiai ar netiesiogiai, turėdamas pakankamą procentinę dalį to juridinio asmens akcijų arba balsa […]
Papunkčio pakeitimai:
b) juridiniame asmenyje, kurio tapatybė nustatoma, vyresniojo vadovo pareigas einantis fizinis asmuo, jeigu šios dalies a papunktyje nurodytas asmuo nenustatytas arba jei […]
Papunkčio pakeitimai:
2) patikos fonduose – visi šie asmenys:
a) patikėtojas (patikėtojai);
b) patikėtinis (patikėtiniai);
c) saugotojas (saugotojai), jeigu tokių esama;
d) fiziniai asmenys, gaunantys naudą iš juridinio asmens ar juridinio asmens statuso neturinčio subjekto, arba, jeigu šie asmenys dar nenustatyti, asmenys, kurių interesa […]
e) bet koks kitas fizinis asmuo, faktiškai kontroliuojantis patikos fondą turima tiesiogine arba netiesiogine nuosavybe arba kitomis priemonėmis;
3) administruojančiame ir lėšas skirstančiame juridiniame asmenyje, į patiką panašios formos subjekte – fizinis asmuo, einantis šios dalies 2 punkte nurodytoms pareigoms  […]
15. Patikos ar bendrovių steigimo ir administravimo paslaugų teikėjas – bet koks fizinis ar juridinis asmuo, kuris verslo tikslais bet kurias iš toliau išvardytų paslaugų […]
1) steigia bendroves ar kitokius juridinius asmenis;
2) eina bendrovės vadovo ar kitas vadovaujamas pareigas, partnerystės subjekto partnerio ar pagal kompetenciją panašias pareigas kitame juridiniame asmenyje (fizinis asmu […]
3) suteikia registruotą biurą, buveinę (adresą), korespondencijos ar administracinį adresą ar kitas su tuo susijusias paslaugas bendrovei, partnerystės subjektui arba kit […]
4) veikia kaip patikėtinis ar tokią veiklą vykdančio asmens patikėtinis arba organizuoja, kad kitas asmuo vykdytų tokią veiklą;
5) veikia kaip formalus akcininkas, veikiantis už kitą asmenį, jeigu tai nėra bendrovė, kurios vertybiniais popieriais prekiaujama reguliuojamoje rinkoje, kuriai taikomi  […]
16. Piniginė operacija – bet koks pinigų mokėjimas, perdavimas ar gavimas.
17. Pinigų plovimas:
1) turto teisinės padėties pakeitimas arba turto perdavimas, žinant, kad šis turtas yra gautas iš nusikalstamos veikos arba dalyvaujant tokioje veikoje, siekiant nuslėpti […]
2) turto tikrojo pobūdžio, tikrosios kilmės, šaltinio, vietos, disponavimo, judėjimo, nuosavybės ar kitų su nuosavybe susijusių teisių nuslėpimas arba užmaskavimas, žinan […]
3) turto įgijimas, valdymas ar naudojimas, įgijimo (perdavimo) metu žinant, kad šis turtas gautas iš nusikalstamos veikos arba dalyvaujant tokioje veikoje;
4) rengimasis, pasikėsinimas padaryti, bendrininkavimas darant bet kurią iš šios dalies 1, 2 ir 3 punktuose nurodytų veikų.
17^1. Neteko galios nuo 2024-07-25
18. Politiškai pažeidžiami (paveikiami) asmenys – fiziniai asmenys, kuriems yra arba buvo patikėtos svarbios viešosios pareigos, ir jų artimieji šeimos nariai arba artimi […]
18^1. Saviprieglobis adresas – kaip apibrėžta Reglamento (ES) 2023/1113 3 straipsnio 20 punkte.
19. Svarbios viešosios pareigos – pareigos Lietuvos Respublikoje, Europos Sąjungoje, tarptautinėse ar užsienio valstybių institucijose:
1) valstybės vadovas, vyriausybės vadovas, ministras, viceministras arba ministro pavaduotojas, valstybės sekretorius, parlamento, vyriausybės arba ministerijos kancleris;
2) parlamento narys;
3) aukščiausiųjų teismų, konstitucinių teismų ar kitų aukščiausiųjų teisminių institucijų, kurių sprendimai negali būti skundžiami, narys;
4) savivaldybės meras, savivaldybės administracijos direktorius;
5) aukščiausiosios valstybių audito ir kontrolės institucijos valdymo organo narys ar centrinio banko valdybos pirmininkas, jo pavaduotojas ar valdybos narys;
>>> 6) ambasadorius, laikinasis reikalų patikėtinis, Lietuvos kariuomenės vadas, kariuomenės pajėgų ir junginių vadai, Gynybos štabo viršininkas ar užsienio valstybių aukšto rango ginkluotųjų pajėgų karininkas;
7) valstybės įmonės, akcinės bendrovės, uždarosios akcinės bendrovės, kurių akcijos ar dalis akcijų, suteikiančių daugiau kaip 1/2 visų balsų šių bendrovių visuotiniame akcininkų susirinkime, priklauso valstybei nuosavybės teise, valdymo ar priežiūros organo narys;
8) savivaldybės įmonės, akcinės bendrovės, uždarosios akcinės bendrovės, kurių akcijos ar dalis akcijų, suteikiančių daugiau kaip 1/2 visų balsų šių bendrovių visuotiniame akcininkų susirinkime, priklauso savivaldybei nuosavybės teise ir kurios laikomos didelėmis įmonėmis pagal Lietuvos Respublikos įmonių ir įmonių grupių atskaitomybės įstatymą, valdymo ar priežiūros organo narys;
9) tarptautinės tarpvyriausybinės organizacijos vadovas, jo pavaduotojas, valdymo ar priežiūros organo narys;
10) politinės partijos vadovas, jo pavaduotojas, valdymo organo narys.
20. Teroristų finansavimas – veika, kuri laikoma nusikaltimu pagal 1999 m. gruodžio 9 d. Tarptautinės konvencijos dėl kovos su terorizmo finansavimu 2 straipsnį.
21. Trečioji šalis – kompetentingų institucijų prižiūrima finansų įstaiga, kitas įpareigotasis subjektas arba kitoje Europos Sąjungos valstybėje narėje ar valstybėje, kur […]
1) jiems yra taikomas įstatymų nustatytas privalomas profesinis registravimas;
2) jie registruoti Europos Sąjungos valstybėje narėje arba trečiojoje valstybėje, kuri taiko Europos Sąjungos nustatytiems klientų ir naudos gavėjų tapatybės nustatymo re […]
22. Turtas – daiktai, pinigai, vertybiniai popieriai, kitos finansinės priemonės, kitas turtas bei turtinės teisės, intelektinės veiklos rezultatai, informacija, veiksmai […]
22^1. Neteko galios nuo 2026-01-01
22^2. Neteko galios nuo 2026-01-01
22^3. Neteko galios nuo 2026-01-01
22^4. Neteko galios nuo 2026-01-01
23. Vyresnysis vadovas – pakankamai aukštas pareigas einantis pareigūnas arba darbuotojas, turintis pakankamai žinių apie įstaigai ar įmonei kylančią pinigų plovimo ir (a […]
ANTRASIS SKIRSNIS
UŽ PINIGŲ PLOVIMO IR (ar) TERORISTŲ FINANSAVIMO PREVENCIJĄ ATSAKINGOS INSTITUCIJOS

### 5096b2da7912
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos kariuomenės vadas“, kuri paskutinį teisės aktą registre priėmė 2013-08-29
Register: „Lietuvos kariuomenės vadas“ adopted 19 acts, the first 2005-02-07, the last 2013-08-29.
Adopted / register number of the citing law: Lietuvos Respublikos pinigų plovimo ir teroristų finansavimo prevencijos įstatymas

---

## Lietuvos Respublikos elektros energetikos įstatymas
Citing article, long: the part in question whole, the rest shortened:
21^1 straipsnis. Gamintojų įsipareigojimai
1. Gamintojas, pasirašęs šio įstatymo 22 straipsnio 8 dalyje nurodytą ketinimų protokolą, tinklų operatoriui privalo pateikti savo prievolių įvykdymo užtikrinimą, garantu […]
2. Nuo ketinimų protokolo pasirašymo momento tinklų operatorius Pasinaudojimo elektros tinklais tvarkos apraše nustatyta tvarka rezervuoja elektros tinklų pralaidumus, re […]
3. Jeigu gamintojas savo iniciatyva nutraukia pasirašytą ketinimų protokolą arba pasirašo ketinimų protokolą, bet per nustatytą laiką nepateikia savo prievolių įvykdymo u […]
4. Prievolių įvykdymo užtikrinimo dydis, išskyrus dydį, skirtą gamintojo įsipareigojimo įvykdymui pagal Atsinaujinančių išteklių energetikos įstatymo 22 ir (ar) 22^1 stra […]
5. Prievolių įvykdymo užtikrinimo dydis, skirtas gamintojo įsipareigojimo įvykdymui pagal Atsinaujinančių išteklių energetikos įstatymo 22 ir (ar) 22^1 straipsnius užtikr […]
6. Gamintojas, laimėjęs skatinimo kvotų paskirstymo aukcioną arba jo nelaimėjęs, tačiau Vyriausybės nustatyta tvarka ketinantis toliau tęsti veiklą ir pratęsęs ketinimų p […]
7. Norint pratęsti leidimo plėtoti elektros energijos gamybos pajėgumus galiojimo terminą, kaip tai nustatyta šio įstatymo 16 straipsnio 6 dalyje, prievolių įvykdymo užti […]
1) dauginant numatomą elektrinės, įskaitant hibridinę elektrinę, leistinos generuoti galios dydį (kW) arba įrengtosios galios dydį (kW), kai prie veikiančios atsinaujinan […]
2) dauginant nepastatytos hibridinės elektrinės dalies įrengtosios galios dydį (kW) iš 25 eurų už 1 kW ir laikotarpio, kuriam norima pratęsti šio leidimo galiojimo termin […]
8. Norint pratęsti leidimo plėtoti elektros energijos gamybos pajėgumus galiojimo terminą, kaip tai nustatyta šio įstatymo 16 straipsnio 6^1 dalyje, prievolių įvykdymo už […]
9. Šio straipsnio 7 dalies nuostatos dėl papildomo prievolių įvykdymo užtikrinimo pateikimo pagal įrengtąją galią netaikomos, kai ši galia didinama taip, kaip nurodyta ši […]
10. Kai gamintojui leidimas gaminti elektros energiją išduodamas taikant šio įstatymo 16 straipsnio 9 dalies 2 punkto a ar b papunktyje nurodytas išimtis dėl elektros ene […]
11. Šio straipsnio 1 dalyje nurodytas gamintojo prievolių įvykdymo užtikrinimo dydis gali būti sumažintas energetikos ministro nustatyta tvarka ir sąlygomis, atsižvelgian […]
12. Gamintojas turi teisę nepasibaigus ketinimo protokolo galiojimo terminui kreiptis į tinklų operatorių, siekdamas sumažinti ketinimų protokole nurodytą elektrinės ar h […]
13. Tinklų operatorius, gavęs gamintojo prašymą, atsisako savo teisių pagal gamintojo prievolių įvykdymo užtikrinimą ir grąžina prievolių įvykdymo užtikrinimą šiam gamint […]
1) gamintojas užbaigia ketinimų protokole numatytos leistinos generuoti galios elektrinės arba hibridinės elektrinės statybą arba, kai prie veikiančios atsinaujinančius i […]
2) gamintojas, dalyvaujantis Atsinaujinančių išteklių energetikos įstatymo 20 straipsnio 4 dalyje nurodytame skatinimo kvotų paskirstymo aukcione ar Atsinaujinančių ištek […]
14. Perdavimo sistemos operatorius, gavęs tinklų naudotojo prašymą, atsisako savo teisių pagal tinklų naudotojo prievolių įvykdymo užtikrinimą ir grąžina pateiktą prievol […]
15. Pagal šio straipsnio 14 dalyje nurodytą susitarimą tinklų naudotojas įsipareigoja per ne ilgesnį kaip 48 mėnesių terminą nuo susitarimo pasirašymo dienos pagal tinklų […]
1) tokios pat leistinos generuoti galios elektrinė ar energijos kaupimo įrenginys, prijungiami prie perdavimo tinklo. Kai šioje dalyje nurodytu susitarimu tinklų naudotoj […]
2) prie perdavimo ar skirstomojo tinklo prijungiamas elektros energijos vartojimo įrenginys (-iai), kurio (-ių) leistina naudoti galia apskaičiuojama taikant taisyklę, ka […]
16. Tinklų naudotojas, sudaręs šio straipsnio 14 dalyje nurodytą susitarimą, elektros energijos gamybos, energijos kaupimo ar vartojimo objekto (-ų) statybą (įrengimą) vy […]
17. Perdavimo sistemos operatorius, gavęs tinklų naudotojo prašymą, atsisako savo teisių pagal tinklų naudotojo prievolių įvykdymo užtikrinimą, pateiktą sudarius šio stra […]
1) yra įvykdęs šio straipsnio 14 dalyje nurodytame susitarime numatytą įsipareigojimą sudaryti su perdavimo tinklų operatoriumi naują ketinimų protokolą ir pagal jį prie  […]
2) yra pateikęs perdavimo tinklų operatoriui įrodymus, patvirtinančius, kad tinklų naudotojas prie skirstomojo tinklo yra prijungęs elektros energijos vartojimo įrenginiu […]
18. Tinklų operatorius pasinaudoja visu tinklų naudotojo pateikto prievolių įvykdymo užtikrinimo dydžiu, jeigu tinklų naudotojas:
1) savo iniciatyva nutraukia šio straipsnio 14 dalyje numatytą susitarimą;
2) neįvykdo šio straipsnio 14 dalyje nurodytu susitarimu prisiimto įsipareigojimo sudaryti su perdavimo tinklų operatoriumi naują ketinimų protokolą ar nepateikia įrodymų […]
3) neįvykdo šio straipsnio 14 dalyje nurodytame susitarime numatyto naujo ketinimo protokolo įsipareigojimų visa apimtimi arba savo iniciatyva ketinimų protokolą nutrauki […]
19. Tinklų operatorius pasinaudoja tinklų naudotojo pagal šio straipsnio 14 dalyje nurodytą susitarimą pateikto prievolių įvykdymo užtikrinimo dydžiu proporcingai nepriju […]
20. Tinklų operatorius pasinaudoja visu gamintojo pateikto prievolių įvykdymo užtikrinimo dydžiu, išskyrus atvejus, kai tokie įsipareigojimai neįvykdomi dėl aplinkybių, kurių gamintojas negalėjo kontroliuoti ir numatyti ketinimų protokolo ir (ar) elektrinės prijungimo prie elektros tinklų paslaugos sutarties sudarymo metu ir kurioms ar jų pasekmėms atsirasti negalėjo užkirsti kelio, taip pat dėl įstatymų nustatytų kitų aplinkybių, kai nėra šio gamintojo kaltės, jeigu:
1) gamintojas per leidimo plėtoti elektros energijos gamybos pajėgumus galiojimo laikotarpį, įskaitant galimus jo pratęsimus, arba per Atsinaujinančių išteklių energetikos įstatyme numatytą terminą nuo leidimo plėtrai ir eksploatacijai gavimo dienos, įskaitant galimus jo galiojimo pratęsimus, neįvykdo ketinimų protokole nustatyto įsipareigojimo pastatyti ar įrengti ketinimų protokole nurodytos leistinos generuoti galios elektrinę, įskaitant hibridinę elektrinę, arba nurodytos įrengtosios galios elektrinę ir (ar) kaupimo įrenginį ar įrenginius, kai juos numatoma įrengti prie veikiančios atsinaujinančius išteklius naudojančios elektrinės, suformuojant hibridinę elektrinę;
2) gamintojas neįvykdo ketinimų protokole nustatyto įsipareigojimo pastatyti ar įrengti visas hibridinę elektrinę sudarančias elektrines ir (ar) kaupimo įrenginį ar įrenginius, kai gamintojo planuojamiems įrenginiams prijungti buvo suteiktas aukštesnis negu šio įstatymo 31 straipsnio 2^1 dalyje arba šio įstatymo 39 straipsnio 2^1 dalyje nurodytas elektros tinklo pralaidumų prioritetas;
3) gamintojas per leidimo plėtoti elektros energijos gamybos pajėgumus galiojimo laikotarpį, įskaitant visus galimus jo pratęsimus, pastato ar įrengia hibridinę elektrinę, kuriai, vadovaujantis tinklų operatoriaus Pasinaudojimo elektros tinklais tvarkos aprašu, suteikiamas žemesnis negu šio įstatymo 31 straipsnio 2^1 dalyje arba šio įstatymo 39 straipsnio 2^1 dalyje nurodytas elektros tinklo pralaidumų prioritetas;
4) leidimas plėtrai ir eksploatacijai panaikinamas Atsinaujinančių išteklių energetikos įstatymo 22 ir (ar) 22^1 straipsniuose numatytais pagrindais;
5) gamintojas atsisako leidimo plėtrai ir eksploatacijai;
>>> 6) Taryba Atsinaujinančių išteklių energetikos įstatymo [[22 straipsnyje]] nustatyta tvarka panaikina sprendimą, kuriuo konkurso dalyvis buvo paskelbtas konkurso laimėtoju;
7) gamintojas energetikos sritį reglamentuojančių teisės aktų nustatyta tvarka negauna leidimo plėtoti elektros energijos gamybos pajėgumus.
21. Tinklų operatorius pasinaudoja visu gamintojo pateikto prievolių įvykdymo užtikrinimo dydžiu, jeigu:
1) gamintojas nutraukia ketinimų protokolą, skirtą gamintojo įsipareigojimo įvykdymui pagal Atsinaujinančių išteklių energetikos įstatymo 22 ir (ar) 22^1 straipsnius užti […]
2) ketinimų protokolas tinklų operatoriaus nutraukiamas, kai gamintojas neįvykdo šio įstatymo 22 straipsnio 9 dalies 5 ir 6 punktuose nustatytų esminių ketinimų protokolo […]
3) gamintojas per šio įstatymo 16 straipsnio 9 dalies 2 punkto a ar b papunktyje nurodytą terminą neįvykdo įsipareigojimo atitikti tinklų operatoriaus Pasinaudojimo elekt […]
22. Tinklų operatorius, išskyrus atvejus, kai šioje dalyje nurodyti veiksmai įvykdomi dėl aplinkybių, kurių gamintojas negalėjo kontroliuoti ir numatyti ketinimų protokol […]
1) gamintojas nutraukia ketinimų protokolą;
2) gamintojas atsisako leidimo plėtoti elektros energijos gamybos pajėgumus;
3) baigiasi šio įstatymo 22 straipsnio 9 dalies 3 punkte nurodytas terminas;
4) gamintojas pateikia prašymą sumažinti elektrinės leistiną generuoti galią ar hibridinės elektrinės leistiną generuoti galią ar įrengtąją galią, kai nesikeičia gamintoj […]
5) priimamas šio įstatymo 73^2 straipsnyje nurodytas sprendimas, kad šis asmuo neatitinka nacionalinio saugumo interesų.
23. Šio straipsnio 22 dalies nuostatos netaikomos, kai ketinimų protokolas pasirašomas siekiant užtikrinti gamintojo įsipareigojimo įvykdymą pagal Atsinaujinančių ištekli […]
24. Kai tinklų operatorius pasinaudoja gamintojo, siekiančio sumažinti elektrinės leistiną generuoti galią ar hibridinės elektrinės leistiną generuoti galią ar įrengtąją  […]
25. Tinklų operatorius pasinaudoja gamintojo pateikto prievolių įvykdymo užtikrinimo dydžio dalimi proporcingai elektrinės leistinos generuoti galios sumažinimo dydžiui,  […]
26. Tinklų operatorius pasinaudoja gamintojo pateikto prievolių įvykdymo užtikrinimo dydžiu proporcingai nepastatytai ar neįrengtai hibridinės elektrinės įrengtajai galia […]
1) gamintojas pastato ne visas hibridinę elektrinę sudarančias elektrines ir (ar) energijos kaupimo įrenginį ar įrenginius ir gamintojo planuojamiems įrenginiams prijungt […]
2) gamintojas pastato ar įrengia hibridinę elektrinę, kurios leistina generuoti galia yra mažesnė arba turi būti sumažinta, kad atitiktų šio įstatymo 20^1 straipsnio 2 da […]
3) gamintojas pastato ar įrengia mažesnės įrengtosios galios, negu nurodyta ketinimų protokole, hibridinę elektrinę sudarančią elektrinę ir (ar) energijos kaupimo įrengin […]
27. Kai yra aplinkybių, kurių gamintojas negalėjo kontroliuoti ir numatyti ketinimų protokolo ir (ar) elektrinės prijungimo prie elektros tinklų paslaugos sutarties sudar […]
28. Pagal gamintojo pateiktą prievolių įvykdymo užtikrinimą, išskyrus atvejus, kai prievolių įvykdymo užtikrinimas pateikiamas siekiant dalyvauti Atsinaujinančių išteklių […]

### 4922883244b3
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 21^1 str. 20 d. 6 p. siunčia į 22 str., o 22 str. 37 d. ( atsinaujinančių išteklių energetikos įstatymas) siunčia atgal į 21^1 str.
Reference: „22 straipsnyje“ at 21^1 str. 20 d. 6 p.
The other provision (22 str. 37 d.): Kai perdavimo sistemos operatorius Elektros energetikos įstatymo 21^1 straipsnyje nustatyta tvarka ir sąlygomis pasinaudoja konkurso dalyvio pateiktu prievolių įvykdymo užtikrinimu, gautas lėšas perdavimo sistemos operatorius Vyriausybės nustatyta tvarka perveda į šio straipsnio 39 dalyje nurodytą sąskaitą.
Adopted / register number of the citing law: Lietuvos Respublikos elektros energetikos įstatymas
