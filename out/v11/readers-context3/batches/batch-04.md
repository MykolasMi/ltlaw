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

## Lietuvos Respublikos augalų apsaugos įstatymas
Citing article, whole:
2 straipsnis. Pagrindinės šio įstatymo sąvokos
1. Apdorojimo augalų apsaugos produktais įranga (toliau – apdorojimo įranga) – įtaisų visuma augalams, augaliniams produktams ir (ar) jų laikymo patalpoms, žemės sklypams apdoroti, siekiant sunaikinti kenksminguosius organizmus ir (ar) daryti poveikį augalų gyvybiniams procesams.
2. Apsauginės medžiagos – kaip apibrėžta reglamento (EB) Nr. 1107/2009 2 straipsnio 3 dalies a punkte.
3. Augalų apsauga – visuma naudojamų cheminių, biologinių augalų apsaugos produktų, metodų, principų ir kitų priemonių, kuriomis siekiama apsaugoti augalus, augalinius produktus, žemės sklypus, taip pat patalpas, pastatus nuo neigiamo kenksmingųjų organizmų poveikio arba sumažinti to poveikio daromą žalą.
4. Augalų apsaugos konsultantas – kenksmingųjų organizmų naikinimo ir saugaus augalų apsaugos produktų naudojimo klausimais konsultuojantis specialistas arba komercines paslaugas teikiantis subjektas, įskaitant privačius savarankiškai dirbančius fizinius ir juridinius asmenis, viešuosius konsultavimo paslaugų teikėjus.
5. Augalų apsaugos planas – planavimo dokumentas, kuriame nustatomi augalų apsaugos tikslai, numatyti uždaviniai ir priemonės šiems tikslams pasiekti.
6. Augalų apsaugos produktai – kaip apibrėžta reglamento (EB) Nr. 1107/2009 2 straipsnio 1 dalyje.
>>> 7. Augalų apsaugos produkto naudojimo reglamentas – augalų apsaugos produkto naudojimo paskirtis ir norma, purškimų skaičius, sąlygos, laikas ir naudojimo apribojimai, kurie nurodomi Valstybinės augalininkystės tarnybos prie Žemės ūkio ministerijos (toliau – Tarnyba) direktoriaus sprendime įregistruoti augalų apsaugos produktą reglamento (EB) Nr. 1107/2009 nustatyta tvarka ir kurių privaloma laikytis.
8. Augalų apsaugos produkto priedas – kaip apibrėžta reglamento (EB) Nr. 1107/2009 2 straipsnio 3 dalies d punkte.
9. Augalų apsaugos produkto registravimas – reglamento (EB) Nr. 1107/2009 nustatyta tvarka Tarnybos atliekamas fizinio ar juridinio asmens pateiktos paraiškos ir dokumentų apie augalų apsaugos produktą ir jame esančią vieną ar kelias veikliąsias medžiagas įvertinimas ir sprendimo įregistruoti augalų apsaugos produktą ir suteikti teisę jį tiekti rinkai bei leisti naudoti priėmimas.
10. Augalų apsaugos produktų neprofesionalusis naudotojas – fizinis asmuo, įskaitant juridinio asmens darbuotoją, darbdavį, savo neprofesinėje veikloje naudojantis neprofesionaliajam naudojimui skirtus augalų apsaugos produktus.
11. Augalų apsaugos produktų operatorius – fizinis asmuo, pagal darbo sutartį dirbantis juridinio asmens darbuotojas ar civilinę sutartį sudaręs asmuo, apdorojantys augalus, augalinius produktus, pastatus ir (ar) jų patalpas, žemės sklypus ar kitas teritorijas antžemine apdorojimo augalų apsaugos produktais įranga ar augalų apsaugos produktus purškiantys iš oro.
12. Augalų apsaugos produktų platintojas – augalų apsaugos produktus rinkai tiekiantis fizinis ar juridinis asmuo: augalų apsaugos produktų didmenininkas, mažmenininkas, pardavėjas, tiekėjas.
13. Augalų apsaugos produktų profesionalusis naudotojas – fizinis asmuo, įskaitant žemės ūkyje ir kituose sektoriuose dirbančius augalų apsaugos produktų operatorius, technikus, kitus savarankiškai dirbančius asmenis ar juridinio asmens darbuotojus, darbdavius, savo profesinėje veikloje naudojantis profesionaliajam naudojimui skirtus augalų apsaugos produktus.
14. Augalų apsaugos produktų purškimas iš oro – žemės ir (ar) augalų apipurškimas augalų apsaugos produktais iš orlaivio.
15. Augalų apsaugos produktų tiekimas rinkai – kaip apibrėžta reglamento (EB) Nr. 1107/2009 3 straipsnio 9 punkte.
16. Falsifikuotas augalų apsaugos produktas – augalų apsaugos produktas, kurio:
1) etiketėje nurodyta informacija neatitinka Lietuvos Respublikoje registruoto augalų apsaugos produkto etiketėje nurodytos informacijos ir (arba)
2) kilmė ir (ar) jo veikliosios medžiagos kilmė neatitinka Lietuvos Respublikoje registruoto augalų apsaugos produkto ir (ar) jo veikliosios medžiagos kilmės, ir (arba)
3) kiekybinė ir (ar) kokybinė sudėtis neatitinka Lietuvos Respublikoje registruoto augalų apsaugos produkto sudėties. Ši sąvoka neturi prejudicinės galios nustatant intelektinės nuosavybės teisių pažeidimus.
17. Geroji augalų apsaugos produktų veiksmingumo bandymų praktika – kaip apibrėžta reglamento (EB) Nr. 1107/2009 3 straipsnio 20 punkte.
18. Integruota kenksmingųjų organizmų kontrolė – augalų apsaugos nuo kenksmingųjų organizmų tam tikrų metodų įvertinimas ir parinkimas, ekonomiškai ir ekologiškai pagrįstas augalų apsaugos produktų ir kitų priemonių naudojimas siekiant sustabdyti kenksmingųjų organizmų populiacijos vystymąsi, mažinti riziką žmonių sveikatai ir aplinkai, išauginti sveikus augalus ir kuo mažiau pažeisti ekosistemas. Pirmenybė teikiama necheminiams augalų apsaugos metodams, jei jie apsaugo nuo kenksmingųjų organizmų ir (ar) juos sunaikina.
19. Koformuliantai – kaip apibrėžta reglamento (EB) Nr. 1107/2009 2 straipsnio 3 dalies c punkte.
20. Necheminis augalų apsaugos metodas – vietoj cheminių augalų apsaugos produktų naudojamas alternatyvus augalų apsaugos ir kenksmingųjų organizmų kontrolės metodas, pagrįstas žemdirbystės technologijomis, arba fizinis, mechaninis ar biologinis kontrolės metodas.
21. Neprofesionaliajam naudojimui skirti augalų apsaugos produktai – reglamento (EB) Nr. 1107/2009 nustatyta tvarka Tarnybos direktoriaus sprendimu įregistruoti augalų apsaugos produktai, kuriuos gali naudoti augalų apsaugos produktų neprofesionalieji naudotojai. Sprendime nurodomas augalų apsaugos produkto naudojimo reglamentas.
22. Profesionaliajam naudojimui skirti augalų apsaugos produktai – reglamento (EB) Nr. 1107/2009 nustatyta tvarka Tarnybos direktoriaus sprendimu Lietuvos Respublikoje įregistruoti augalų apsaugos produktai, kuriuos savo profesinėje veikloje gali naudoti tik augalų apsaugos produktų profesionalieji naudotojai. Sprendime nurodomas augalų apsaugos produkto naudojimo reglamentas.
23. Sinergikliai – kaip apibrėžta reglamento (EB) Nr. 1107/2009 2 straipsnio 3 dalies b punkte.
24. Veikliosios medžiagos – kaip apibrėžta reglamento (EB) Nr. 1107/2009 2 straipsnio 2 dalyje.
ANTRASIS SKYRIUS
GEROSIOS AUGALŲ APSAUGOS PRODUKTŲ VEIKSMINGUMO BANDYMŲ PRAKTIKOS SERTIFIKATAS

### 2cb2d0841470
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Valstybinės augalininkystės tarnyba prie Žemės ūkio ministerijos“, kuri paskutinį teisės aktą registre priėmė 2013-12-02
Register: „Valstybinės augalininkystės tarnyba prie Žemės ūkio ministerijos“ adopted 232 acts, the first 2010-07-02, the last 2013-12-02.
Adopted / register number of the citing law: Lietuvos Respublikos augalų apsaugos įstatymas

---

## Lietuvos Respublikos rinkimų kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo konstitucinis įstatymas
Citing article, whole:
4 straipsnis. Teisės aktų pripažinimas netekusiais galios
¶1 Įsigaliojus Lietuvos Respublikos rinkimų kodeksui, pripažįstami netekusiais galios šie įstatymai:
1) Lietuvos Respublikos Seimo rinkimų įstatymas Nr. I-2721 su visais pakeitimais ir papildymais;
2) Lietuvos Respublikos Prezidento rinkimų įstatymas Nr. I-28 su visais pakeitimais ir papildymais;
3) Lietuvos Respublikos rinkimų į Europos Parlamentą įstatymas Nr. IX-1837 su visais pakeitimais ir papildymais;
4) Lietuvos Respublikos savivaldybių tarybų rinkimų įstatymas Nr. I-532 su visais pakeitimais ir papildymais;
5) Lietuvos Respublikos vyriausiosios rinkimų komisijos įstatymas Nr. IX-985 su visais pakeitimais ir papildymais;
>>> 6) Lietuvos Respublikos politinių kampanijų finansavimo ir finansavimo kontrolės įstatymas Nr. IX-2428 su visais pakeitimais ir papildymais.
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

### f2a70f44e236
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2022-09-01: Lietuvos Respublikos politinių kampanijų finansavimo ir finansavimo kontrolės įstatymas
Register: the cited law is not in force since 2022-09-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos politinių kampanijų finansavimo ir finansavimo kontrolės įstatymas; būsena – negalioja; priimtas 2004-08-23; įsigaliojo 2004-09-10; nebegalioja nuo 2022-09-01 (https://e-tar.lt/portal/lt/legalAct/TAR.CF812DA6E814). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos rinkimų kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo konstitucinis įstatymas

---

## Lietuvos Respublikos sprogmenų apyvartos kontrolės įstatymas
Citing article, whole:
5 straipsnis. Sprogmenų ženklinimas
1. Visi Lietuvos Respublikoje pagaminti, į Lietuvos Respubliką įvežami, importuojami, iš Lietuvos Respublikos išvežami, eksportuojami sprogmenys turi būti paženklinti atitikties ženklu CE.
2. Per Lietuvos Respublikos teritoriją tranzitu vežami sprogmenys turi būti paženklinti atitikties ženklu CE, jeigu jie vežami į kitą valstybę narę arba bus toliau vežami per kitos valstybės narės teritoriją. Sprogmenų gamintojas, eksportuotojas, importuotojas, įvežantysis ar išvežantysis asmuo atsako už atitikties ženklo CE naudojimo teisėtumą.
3. Sprogmenų gamintojas, prekiautojas, naudotojas, importuotojas, įvežantysis ar išvežantysis asmuo privalo užtikrinti, kad sprogmenys būtų paženklinti unikaliu atpažinties žymeniu, išskyrus:
1) sprogmenis, kurie vežami nesupakuoti arba hidrauliniuose krautuvuose ir iš karto iškraunami į sprogdinimo ertmes;
2) sprogmenis, kurie gaminami sprogdinimo vietose ir ką tik pagaminti (in situ gamyba) užtaisomi;
3) sprogdiklius, kurie yra virveliniai nedetonuojamieji uždegimo įtaisai;
4) padegamąsias virvutes, kurių šerdį sudaro smulkiagrūdžiai juodi milteliai, apsupti minkštu audiniu su vienu arba keliais apsauginiais išoriniais sluoksniais, ir kurios po uždegimo dega iš anksto nustatytu greičiu, nesukeldamos išorinio sprogstamojo poveikio;
5) kapsulinius degtuvus, kuriuos sudaro metalinė arba plastikinė kapsulė, kurioje yra mažas kiekis nuo smūgio lengvai užsidegančio pirminės sprogstamosios medžiagos mišinio, ir kurie atlieka uždegimo elementų funkciją B, C, D kategorijų ginklų šoviniuose arba šaunamųjų užtaisų padegamosiose kapsulėse.
4. Jeigu sprogmenys dar nėra galutinis produktas ir šie sprogmenys naudojami kitų sprogmenų gamybai, sprogmenų gamintojai neprivalo sprogmenų ženklinti nauju unikaliu atpažinties žymeniu, išskyrus atvejus, kai pagaminus galutinį produktą unikalaus atpažinties žymens nesimato.
5. Lietuvos Respublikoje esančioms gamybos vietoms unikalaus atpažinties žymens tris skaitmenis, žyminčius gamybos vietą, suteikia Lietuvos policijos generalinio komisaro įgaliota policijos įstaiga (toliau – policijos įstaiga).
6. Jeigu į Lietuvos Respubliką importuojamų sprogmenų gamybos vieta yra ne valstybėje narėje, tačiau sprogmenų gamintojas yra įsisteigęs valstybėje narėje, policijos įstaiga sprogmenų gamintojo prašymu suteikia šio unikalaus atpažinties žymens tris skaitmenis, žyminčius sprogmenų gamybos vietą. Jeigu sprogmenų gamintojas nėra įsisteigęs valstybėje narėje, prašymą suteikti unikalaus atpažinties žymens tris skaitmenis, žyminčius gamybos vietą, policijos įstaigai pateikia sprogmenų importuotojas.
7. Eksportuojami iš Lietuvos Respublikos sprogmenys gali būti neženklinami unikaliu atpažinties žymeniu, jeigu pagal importuojančios valstybės reikalavimus jie yra paženklinti kitokiu atpažinties žymeniu, leidžiančiu atpažinti sprogmenis ir atsekti jų judėjimą.
8. Atitikties ženklu CE ir unikaliu atpažinties žymeniu sprogmenys turi būti ženklinami tokiu būdu, kad žymenys būtų aiškiai matomi, lengvai įskaitomi ir patvarūs. Atitikties ženklu CE ženklinamas pats sprogmuo arba, jeigu tai neįmanoma, ženklinama sprogmens pakuotė ir sprogmens lydimieji dokumentai. Draudžiama ženklinti sprogmenis užrašais, kuriuos galima būtų klaidingai palaikyti atitikties ženklu CE ir unikaliu atpažinties žymeniu. Šalia atitikties ženklo CE nurodomas paskelbtosios (notifikuotos) įstaigos identifikacinis numeris, jeigu ta įstaiga dalyvauja atliekant sprogmens gamybos kontrolę. Sprogmenį paskelbtosios (notifikuotos) įstaigos identifikaciniu numeriu pažymi pati paskelbtoji (notifikuota) įstaiga arba jos pavedimu tą daro sprogmenų gamintojas ar jo įgaliotasis atstovas. Kitus žymenis ant sprogmenų galima tvirtinti tik tuo atveju, jeigu jie netrukdo pamatyti ir perskaityti atitikties ženklą CE ir unikalų atpažinties žymenį. Atitikties ženklu CE gali būti žymimi tik sprogmens lydimieji dokumentai šiais atvejais, jeigu sprogmenys:
1) gaminami savo reikmėms;
2) vežami nesupakuoti arba mobiliuose sprogmenų gamybos įrenginiuose ir iš karto iškraunami į sprogdinimo ertmes;
3) gaminami sprogdinimo vietose ir šiose sprogdinimo vietose iš karto, kai pagaminami (in situ gamyba), sunaudojami.
>>> 9. Valstybinė vartotojų teisių apsaugos tarnyba prižiūri, ar sprogmenys, tiekiami Lietuvos Respublikos rinkai, atitinka šiame straipsnyje nustatytus ženklinimo reikalavimus. Jeigu Valstybinė vartotojų teisių apsaugos tarnyba nustato, kad Lietuvos Respublikos rinkai tiekiami sprogmenys yra nesertifikuoti, nepaženklinti unikaliu atpažinties žymeniu arba atitikties ženklu CE, kad unikaliu atpažinties žymeniu arba atitikties ženklu CE sprogmenys paženklinti neteisėtai, ši institucija privalo užtikrinti tokių sprogmenų pašalinimą iš rinkos ir įpareigoti sprogmenų gamintoją (prekiautoją) per nurodytą laiką pašalinti nustatytus trūkumus. Jeigu sprogmenų gamintojas (prekiautojas) neįvykdo šių reikalavimų, sprogmenys iš sprogmenų gamintojo (prekiautojo) paimami šio įstatymo [[20 straipsnyje]] nustatyta tvarka.
TREČIASIS SKIRSNIS
SPROGMENŲ gamybos, prekybos, naudojimo LICENCIJAVIMO SĄLYGOS

### 59a80e073508
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 5 str. 9 d. siunčia į 20 str., o 20 str. 1 d. 5 p. ( sprogmenų apyvartos kontrolės įstatymas) siunčia atgal į 5 str. 9 d.
Reference: „20 straipsnyje“ at 5 str. 9 d.
The other provision (20 str. 1 d. 5 p.): 5) šio įstatymo 5 straipsnio 9 dalyje nustatytais atvejais;
Adopted / register number of the citing law: Lietuvos Respublikos sprogmenų apyvartos kontrolės įstatymas

---

## Lietuvos Respublikos referendumo konstitucinis įstatymas
Citing article, whole:
38 straipsnis. Įstatymo pripažinimas netekusiu galios
>>> ¶1 Pripažinti netekusiu galios Lietuvos Respublikos referendumo įstatymą Nr. IX-929 su visais pakeitimais ir papildymais.
¶2 Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
¶3 Respublikos Prezidentas Gitanas Nausėda
¶4 Lietuvos Respublikos
¶5 referendumo konstitucinio įstatymo
¶6 priedas
¶7 (Lietuvos Respublikos vyriausiosios rinkimų komisijos išduodamo piliečių parašų rinkimo lapo forma)
¶8 LIETUVOS RESPUBLIKOS PILIEČIŲ, REIKALAUJANČIŲ PASKELBTI REFERENDUMĄ, PARAŠŲ RINKIMO LAPAS
¶9 Aš, Lietuvos Respublikos pilietis (-ė), patvirtinu, kad remiu reikalavimą paskelbti (nurodoma referendumo rūšis) referendumą dėl (pateikiamas visas referendumui teikiamo sprendimo tekstas).
¶10 Eil. Nr.
¶11 Piliečio pavardė, vardas
¶12 Piliečio paso arba asmens tapatybės kortelės numeris
¶13 Gimimo data
¶14 Gyvenamoji vieta
¶15 Parašas
¶16 Data
¶17 Parašus surinko___________________________________________________________________
¶18 (piliečio vardas ir pavardė, paso ar asmens tapatybės kortelės numeris, parašas)
¶19 ______________________
¶20 Priedo pakeitimai:
¶21 Pakeitimai:
1.
¶22 Lietuvos Respublikos Seimas, Konstitucinis įstatymas
¶23 Lietuvos Respublikos referendumo konstitucinio įstatymo Nr. XIV-1163 12 straipsnio ir priedo pakeitimo konstitucinis įstatymas

### 776f981523fd
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2022-09-01: Lietuvos Respublikos referendumo įstatymas
Register: the cited law is not in force since 2022-09-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos referendumo įstatymas; būsena – negalioja; priimtas 2002-06-04; įsigaliojo 2003-01-01; nebegalioja nuo 2022-09-01 (https://e-tar.lt/portal/lt/legalAct/TAR.2C523B544966). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos referendumo konstitucinis įstatymas

---

## Lietuvos Respublikos juridinių asmenų nemokumo įstatymas
Citing article, whole:
162 straipsnis. Bankroto ir restruktūrizavimo administratorių atestavimo komisija
>>> 1. Fiziniai asmenys, siekiantys Įmonių restruktūrizavimo įstatymo nustatyta tvarka įgyti teisę teikti įmonių restruktūrizavimo administravimo paslaugas arba Įmonių bankroto įstatymo nustatyta tvarka įgyti teisę teikti įmonių bankroto administravimo paslaugas ar teisę dirbti administratoriaus padėjėju, prašymą leisti laikyti kvalifikacinį egzaminą ar profesinio tinkamumo testą pateikia vėliausiai iki 2019 m. spalio 1 d.
2. Bankroto ir restruktūrizavimo administratorių atestavimo komisija atlieka šio straipsnio 1 dalyje nurodytų fizinių asmenų atestavimą iki 2019 m. gruodžio 31 d.

### 0e36abe5f931
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2020-01-01: Lietuvos Respublikos įmonių bankroto įstatymas
Register: the cited law is not in force since 2020-01-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos įmonių bankroto įstatymas; būsena – negalioja; priimtas 2001-03-20; įsigaliojo 2001-07-01; nebegalioja nuo 2020-01-01 (https://e-tar.lt/portal/lt/legalAct/TAR.0808D5C392B2). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos juridinių asmenų nemokumo įstatymas

---

## Lietuvos Respublikos alkoholio kontrolės įstatymas
Citing article, long: the part in question whole, the rest shortened:
34 straipsnis. Ekonominių sankcijų už šio Įstatymo pažeidimus taikymas
1. Ekonominės sankcijos yra ekonominė piniginė sankcija (toliau – bauda) ir ekonominė nepiniginė sankcija (licencijos ar leidimo sustabdymas arba panaikinimas). Už šio Įs […]
2. Už alkoholio produktų, neatitinkančių Lietuvos Respublikoje galiojančių saugos ar kokybės reikalavimų, gaminimą ir pardavimą, žemės ūkio kilmės etilo alkoholio importą […]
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
1) įmonei, Europos juridiniam asmeniui ar jo filialui per pastaruosius vienus metus pagal šį Įstatymą buvo paskirta ekonominė sankcija už alkoholio produktų kontrabandą, alkoholinių gėrimų be banderolių neteisėtą laikymą, gabenimą ar pardavimą, taip pat falsifikuotų alkoholio produktų pardavimą, gabenimą ar laikymą. Šiuo atveju įmonė, Europos juridinis asmuo ar jo filialas kreiptis dėl naujos licencijos išdavimo gali po vienų metų nuo turimos licencijos galiojimo panaikinimo;
2) įmonei, Europos juridiniam asmeniui ar jo filialui per pastaruosius trejus metus yra priimtas ir įsiteisėjęs apkaltinamasis teismo nuosprendis pagal Baudžiamajame kodekse nustatytas nusikalstamas veikas už neteisėtą vertimąsi ūkine komercine veikla, svetimo prekių ženklo naudojimą, kai nusikalstamos veikos susijusios su falsifikuotais alkoholio produktais, alkoholio produktų kontrabandą, neteisėtą disponavimą akcizais apmokestinamomis prekėmis ar už analogiškas veikas, nustatytas kitų valstybių baudžiamuosiuose įstatymuose. Šiuo atveju įmonė, Europos juridinis asmuo ar jo filialas kreiptis dėl naujos licencijos išdavimo gali po trejų metų nuo turimos licencijos galiojimo panaikinimo;
3) įmonės, Europos juridinio asmens ar jo filialo vadovui ar šio Įstatymo 34 straipsnio 17 dalyje nurodytiems darbuotojams per pastaruosius vienus metus buvo paskirta administracinė nuobauda pagal Administracinių nusižengimų kodeksą už alkoholinių produktų kontrabandą, neteisėtą disponavimą akcizais apmokestinamomis prekėmis, neteisėtą vertimąsi ūkine komercine veikla, svetimo prekių ženklo naudojimą, kai administraciniai nusižengimai yra susiję su falsifikuotais alkoholio produktais. Šiuo atveju įmonė, Europos juridinis asmuo ar jo filialas kreiptis dėl naujos licencijos išdavimo gali po vienų metų nuo turimos licencijos galiojimo panaikinimo;
>>> 4) įmonės, Europos juridinio asmens ar jo filialo vadovui ar šio Įstatymo [[34 straipsnio 17 dalyje]] nurodytiems darbuotojams yra priimtas ir įsiteisėjęs apkaltinamasis teismo nuosprendis pagal Baudžiamajame kodekse nustatytas nusikalstamas veikas už alkoholio produktų kontrabandą, neteisėtą disponavimą akcizais apmokestinamomis prekėmis, neteisėtą vertimąsi ūkine komercine veikla, svetimo prekių ženklo naudojimą, kai nusikalstamos veikos yra susijusios su falsifikuotais alkoholio produktais, ar už analogiškas veikas, nustatytas kitų valstybių baudžiamuosiuose įstatymuose, ir už šias veikas jie neturi neišnykusio ar nepanaikinto teistumo. Šiuo atveju įmonė, Europos juridinis asmuo ar jo filialas kreiptis dėl naujos licencijos išdavimo gali išnykus teistumui ar jį panaikinus;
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

### 24a1b92d9037
Tool says: the provision refers to itself.
Details: 34 str. 17 d. 4 p. nurodo pats save: „34 straipsnio 17 dalyje“ veda į 34 str. 17 d. (į dalį, kurioje pats yra)
Reference: „34 straipsnio 17 dalyje“ at 34 str. 17 d. 4 p.
Adopted / register number of the citing law: Lietuvos Respublikos alkoholio kontrolės įstatymas

---

## Lietuvos Respublikos mokėjimų, atliekamų pagal komercines sutartis, vėlavimo prevencijos įstatymas
Citing article, whole:
2 straipsnis. Pagrindinės šio įstatymo sąvokos
1. Komercinė sutartis – ūkio subjektų arba ūkio subjektų ir viešųjų subjektų sutartis, pagal kurią už atlyginimą perduodamos prekės, teikiamos paslaugos ar atliekami darbai.
2. Lygiavertis mokėjimo reikalavimo dokumentas (toliau – lygiavertis dokumentas) – Lietuvos Respublikos buhalterinės apskaitos įstatyme nustatytus privalomus rekvizitus turintis apskaitos dokumentas (ne sąskaita faktūra), kuriame nurodomas reikalavimas sumokėti už perduotas prekes, suteiktas paslaugas ar atliktus darbus.
3. Mokėtina suma – pinigų suma ar jos dalis, kuri turi būti sumokėta per komercinėje sutartyje ar įstatymuose nustatytą mokėjimo laikotarpį, įskaitant rinkliavas ar kitus mokesčius, nurodytus sąskaitoje faktūroje arba lygiaverčiame dokumente.
4. Pavėluotas mokėjimas – mokėjimas praleidus įstatymuose ar komercinėje sutartyje nustatytą mokėjimo už perduotas prekes, suteiktas paslaugas ar atliktus darbus laikotarpį, kai kreditorius įvykdė įstatymuose ir (ar) komercinėje sutartyje jam nustatytas pareigas ir laiku negavo jam priklausančios mokėtinos sumos, išskyrus atvejus, kai skolininkas nėra atsakingas už vėlavimą sumokėti.
5. Pavėluoto mokėjimo palūkanų norma – 8 procentiniais punktais padidinta vėliausiai pagrindinei Europos centrinio banko refinansavimo operacijai taikoma fiksuotoji palūkanų norma, jeigu vėliausia pagrindinė Europos centrinio banko refinansavimo operacija buvo vykdoma fiksuotųjų palūkanų konkurso būdu, arba ribinė palūkanų norma, jeigu vėliausia pagrindinė Europos centrinio banko refinansavimo operacija buvo vykdoma kintamųjų palūkanų konkurso būdu.
6. Ūkio subjektas – asmuo, kuris įstatymų nustatyta tvarka verčiasi ūkine komercine ar profesine veikla.
>>> 7. Viešasis subjektas – perkančioji organizacija, kaip tai apibrėžta Lietuvos Respublikos viešųjų pirkimų įstatyme.

### b12c6747c53b
Tool says: a term is said to be defined in a law that does not define it.
Details: Sąvoka „Viešasis subjektas perkančioji organizacija“ apibrėžiama pagal  viešųjų pirkimų įstatymas, bet tarp ten apibrėžtų sąvokų tokios nerasta
A possible definition in the cited law: ['heading', '8 str.']
Every line of the cited law that uses the term in a defining sentence: 3. Centrinė perkančioji organizacija – perkančioji organizacija, kuri vykdo centralizuotų viešųjų pirkimų veiklą ir gali vykdyti pagalbinę viešųjų pirkimų veiklą. | 5. Centrinių valstybinio administravimo subjektų sistemai nepriklausanti perkančioji organizacija (toliau – ne centrinės valdžios perkančioji organizacija) – perkančioji organizacija, neįrašyta į Lietuvos Respublikos Vyriausybės įgaliotos institucijos patvirtintą centrinių valstybinio administravimo subjektų sistemai priklausančių perkančiųjų organizacijų sąrašą. | 6. Centrinių valstybinio administravimo subjektų sistemai priklausanti perkančioji organizacija (toliau – centrinės valdžios institucija) – perkančioji organizacija, įrašyta į Lietuvos Respublikos Vyriausybės įgaliotos institucijos patvirtintą centrinių valstybinio administravimo subjektų sistemai priklausančių perkančiųjų organizacijų sąrašą. | 15. Konfidencialumo pasižadėjimas – viešojo pirkimo komisijos nario, eksperto ar kito asmens rašytinis pasižadėjimas neteikti tretiesiems asmenims informacijos, kurios atskleidimas prieštarautų šio įstatymo reikalavimams, visuomenės interesams ar pažeistų teisėtus viešuosiuose pirkimuose dalyvaujančių tiekėjų ir (arba) perkančiosios organizacijos interesus. | 20. Netinkama viešojo pirkimo paraiška – viešojo pirkimo paraiška, kurią pateikęs viešojo pirkimo kandidatas atitinka perkančiosios organizacijos viešojo pirkimo dokumentuose nustatytą tiekėjo pašalinimo pagrindą arba neatitinka minėtuose dokumentuose nustatytų kvalifikacijos reikalavimų, kokybės vadybos sistemos ir (arba) aplinkos apsaugos vadybos sistemos standartų. | 21. Netinkamas viešojo pirkimo pasiūlymas – viešojo pirkimo pasiūlymas, kuris neatitinka viešojo pirkimo objekto ir be esminių pakeitimų negalėtų patenkinti pirkimo dokumentuose nustatytų viešojo pirkimo objektui keliamų perkančiosios organizacijos poreikių ir reikalavimų.
Adopted / register number of the citing law: Lietuvos Respublikos mokėjimų, atliekamų pagal komercines sutartis, vėlavimo prevencijos įstatymas

---

## Dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos priėmimą
Citing article, whole:
111 straipsnis); išžaginimą (Baudžiamojo kodekso 118 straipsnio 1
>>> ¶1 ir 2 dalys); įkaitų paėmimą (Baudžiamojo kodekso 131-1
¶2 straipsnis); atvirąją vagystę sunkinančiomis aplinkybėmis
¶3 (Baudžiamojo kodekso 147 straipsnio 2 ir 3 dalys); plėšimą
¶4 (Baudžiamojo kodekso 148 straipsnis); prievartavimą
¶5 sunkinančiomis aplinkybėmis (Baudžiamojo kodekso 150 straipsnio 3
¶6 dalis); pareiginių įgaliojimų perviršijimą sunkinančiomis
¶7 aplinkybėmis (Baudžiamojo kodekso 178 straipsnio 2 dalis);
¶8 vertimą duoti parodymus sunkinančiomis aplinkybėmis (Baudžiamojo
¶9 kodekso 187 straipsnio 2 dalis); kėsinimąsi į policininko ar
¶10 policijos rėmėjo gyvybę (Baudžiamojo kodekso 203-1 straipsnis);
¶11 piktybinį arba itin piktybinį chuliganizmą (Baudžiamojo kodekso
¶12 225 straipsnio 2 ir 3 dalys); asmens terorizavimą (Baudžiamojo
¶13 kodekso 227-2 straipsnis); narkotinių priemonių realizavimą arba
¶14 grobimą, turint tikslą realizuoti, neteisėtą jų gaminimą,
¶15 įsigijimą, laikymą, gabenimą arba siuntimą (Baudžiamojo kodekso
¶16 232-1 straipsnio 3 ir 4 dalys ir 232-2 straipsnis); narkotinių
¶17 priemonių grobimą sunkinančiomis aplinkybėmis (Baudžiamojo
¶18 kodekso 232-2 straipsnio 2 ir 3 dalys); neteisėtą šaunamojo
¶19 ginklo, šaudmenų ir sprogstamųjų medžiagų nešiojimą, laikymą,
¶20 įgijimą, gaminimą, realizavimą ir perdavimą sunkinančiomis
>>> ¶21 aplinkybėmis (Baudžiamojo kodekso [[234 straipsnio 2 dalis]]);
¶22 šaunamojo ginklo, šaudmenų ar sprogstamųjų medžiagų grobimą
>>> ¶23 (Baudžiamojo kodekso [[234-1 straipsnis]]); nusikalstamų grupių
>>> ¶24 ginklavimą (Baudžiamojo kodekso [[234-4 straipsnis]]); radioaktyvių
>>> ¶25 medžiagų grobimą (Baudžiamojo kodekso [[234-2 straipsnis]]);
¶26 transporto priemonę vairuojančio asmens pažeidimas eismo saugumo
>>> ¶27 taisyklių (Baudžiamojo kodekso [[246 straipsnio 4, 5 ir 6 dalys]]);
2) pažeidinėjantiems bausmės atlikimo režimą.
¶28 Šio straipsnio 1 ir 2 punktuose nurodytiems asmenims bausmės
¶29 sumažinimas, kuris numatytas šio įstatymo 3 straipsnyje,
¶30 taikomas, jei taip nusprendžia amnestijos komisija.

### 584dc1163f0f
Tool says: the reference is older than the law that has this title today.
Details: „234 straipsnio 2 dalis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „234 straipsnio 2 dalis“ at 111 str. 1 d.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos priėmimą

### bf958ae01f80
Tool says: the reference is older than the law that has this title today.
Details: „234-1 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „234-1 straipsnis“ at 111 str. 1 d.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos priėmimą

### 3ab9ab876226
Tool says: the reference is older than the law that has this title today.
Details: „234-2 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „234-2 straipsnis“ at 111 str. 1 d.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos priėmimą

### a6aac59cc758
Tool says: the reference is older than the law that has this title today.
Details: „234-4 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „234-4 straipsnis“ at 111 str. 1 d.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos priėmimą

### 9b4f4c22716b
Tool says: the reference is older than the law that has this title today.
Details: „246 straipsnio 4, 5 ir 6 dalys“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „246 straipsnio 4, 5 ir 6 dalys“ at 111 str. 1 d.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos priėmimą

### 6cfa6b7ce890
Tool says: the reference is older than the law that has this title today.
Details: „131-1
straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „131-1
straipsnis“ at 111 str.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos priėmimą

---

## Lietuvos Respublikos įstatymas dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos dešimties metų sukaktį
Citing article, whole:
7 straipsnis. Nusikaltimai, už kuriuos nuteistiems asmenims ribojamas amnestijos taikymas
>>> ¶1 Šio Įstatymo 1 straipsnio 1 dalies 2 punkte, 4 straipsnio 1 dalyje ir 5 straipsnyje nustatytais atvejais ir sąlygomis amnestija netaikoma asmenims, nuteistiems laisvės atėmimu už šiuos nusikaltimus: piktnaudžiavimą oficialiais įgaliojimais (Baudžiamojo kodekso 74^2 straipsnis); neteisėtą užsieniečių gabenimą per Lietuvos Respublikos valstybės sieną arba neteisėtai valstybės sieną perėjusių užsieniečių gabenimą Lietuvos Respublikos teritorijoje (Baudžiamojo kodekso 82^1 straipsnio 2 dalis); susisiekimo kelių ir transporto priemonių sugadinimą (Baudžiamojo kodekso 85 straipsnio 1 dalis); tyčinį sunkų kūno sužalojimą, užkrėtimą liga ar kitokį susargdinimą (Baudžiamojo kodekso 111 straipsnis); išžaginimą (Baudžiamojo kodekso 118 straipsnio 1 ir 3 dalys); tvirkinamuosius veiksmus (Baudžiamojo kodekso 121 straipsnis); įkaitų paėmimą (Baudžiamojo kodekso 131^1 straipsnio 1 dalis); chuliganizmą (Baudžiamojo kodekso 225 straipsnio 3 dalis); nusikalstamą susivienijimą (Baudžiamojo kodekso 227^1 straipsnio 1 dalis); neteisėtą psichotropinių ar narkotinių medžiagų gaminimą, įsigijimą, laikymą, gabenimą, siuntimą, pardavimą ar kitokį platinimą (Baudžiamojo kodekso 232^1 straipsnio 3 dalis); psichotropinių ar narkotinių medžiagų grobimą (Baudžiamojo kodekso 232^2 straipsnio 1 dalis); lindynių psichotropinėms ar narkotinėms medžiagoms vartoti organizavimą ar laikymą (Baudžiamojo kodekso 232^4 straipsnis); lenkimą vartoti psichotropines ar narkotines medžiagas (Baudžiamojo kodekso 232^5 straipsnio 1 dalis); šaunamojo ginklo, šaudmenų, sprogmenų ar sprogstamųjų medžiagų grobimą (Baudžiamojo kodekso [[234^1 straipsnis]]); vagystę (Baudžiamojo kodekso 271 straipsnio 4 dalis); plėšimą (Baudžiamojo kodekso 272 straipsnio 1 dalis); turto prievartavimą (Baudžiamojo kodekso 273 straipsnio 1 ir 2 dalys); sukčiavimą (Baudžiamojo kodekso 274 straipsnio 3 dalis); turto pasisavinimą arba iššvaistymą (Baudžiamojo kodekso 275 straipsnio 3 dalis); turto sunaikinimą ar sužalojimą tyčia (Baudžiamojo kodekso 278 straipsnio 2 dalis); kyšio priėmimą (Baudžiamojo kodekso 282 straipsnio 1 ir 2 dalys); kontrabandą (Baudžiamojo kodekso 312 straipsnio 2 dalis).

### 7858ab0020dc
Tool says: the reference is older than the law that has this title today.
Details: „234^1 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas 234^1
Reference: „234^1 straipsnis“ at 7 str. 1 d.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos dešimties metų sukaktį

---

## Lietuvos Respublikos įstatymas dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos dešimties metų sukaktį
Citing article, whole:
8 straipsnis. Nusikaltimai, už kuriuos nuteistiems asmenims amnestija netaikoma
>>> ¶1 Amnestija netaikoma asmenims, nuteistiems už: genocidą pagal Įstatymą „Dėl atsakomybės už Lietuvos gyventojų genocidą“ (nuteistiems iki Baudžiamojo kodekso 71 straipsnio įsigaliojimo), itin pavojingus valstybinius nusikaltimus (Baudžiamojo kodekso 62–71 straipsniai); banditizmą (Baudžiamojo kodekso 75 straipsnis); masines riaušes (Baudžiamojo kodekso 78 straipsnis); neteisėto užsieniečių gabenimo per Lietuvos Respublikos valstybės sieną arba neteisėtai valstybės sieną perėjusių užsieniečių slėpimo ar gabenimo Lietuvos Respublikoje organizavimą (Baudžiamojo kodekso 82^1 straipsnio 3 dalis); susisiekimo kelių ir transporto priemonių sugadinimą (Baudžiamojo kodekso 85 straipsnio 2 ir 3 dalys); tyčinį nužudymą (Baudžiamojo kodekso [[104 straipsnis]]); tyčinį nužudymą sunkinančiomis aplinkybėmis (Baudžiamojo kodekso 105 straipsnis); išžaginimą (Baudžiamojo kodekso 118 straipsnio 2 ir 4 dalys); įkaitų paėmimą (Baudžiamojo kodekso 131^1 straipsnio 2 dalis); prekybą žmonėmis (Baudžiamojo kodekso 131^3 straipsnis); kėsinimąsi į policininko ar policijos rėmėjo gyvybę (Baudžiamojo kodekso 203^1 straipsnis); nusikalstamą susivienijimą (Baudžiamojo kodekso 227^1 straipsnio 2 dalis); teroro aktą (Baudžiamojo kodekso 227^3 straipsnis); neteisėtą stipriai veikiančių ar nuodingųjų medžiagų gaminimą arba realizavimą (Baudžiamojo kodekso 232 straipsnio 2 dalis); neteisėtą psichotropinių ar narkotinių medžiagų gaminimą, įsigijimą, laikymą, gabenimą, siuntimą, pardavimą ar kitokį platinimą (Baudžiamojo kodekso 232^1 straipsnio 4 ir 5 dalys); psichotropinių ar narkotinių medžiagų grobimą (Baudžiamojo kodekso 232^2 straipsnio 2 ir 3 dalys); lenkimą vartoti psichotropines ar narkotines medžiagas (Baudžiamojo kodekso 232^5 straipsnio 2 ir 3 dalys); radioaktyviųjų medžiagų grobimą (Baudžiamojo kodekso 234^2 straipsnis); nusikalstamų grupių ginklavimą (Baudžiamojo kodekso 234^4 straipsnis); orlaivio nuvarymą (Baudžiamojo kodekso 249^2 straipsnis); plėšimą (Baudžiamojo kodekso 272 straipsnio 2 ir 3 dalys); turto prievartavimą (Baudžiamojo kodekso 273 straipsnio 3 dalis); kyšio priėmimą (Baudžiamojo kodekso 282 straipsnio 3 dalis); kontrabandą (Baudžiamojo kodekso 312 straipsnio 3 dalis); karo nusikaltimus (Baudžiamojo kodekso 333–339 straipsniai).

### 394fba004517
Tool says: the reference is older than the law that has this title today.
Details: „104 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas 104
Reference: „104 straipsnis“ at 8 str. 1 d.
Register: the law that has this title today is in force since 2011-03-31.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos dešimties metų sukaktį

---

## Lietuvos Respublikos juridinių asmenų nemokumo įstatymas
Citing article, whole:
153 straipsnis. Įstatymų pripažinimas netekusiais galios
¶1 Įsigaliojus šiam įstatymui, netenka galios:
1) Lietuvos Respublikos įmonių restruktūrizavimo įstatymas Nr. IX-218 su visais pakeitimais ir papildymais;
>>> 2) Lietuvos Respublikos įmonių bankroto įstatymas Nr. IX-216 su visais pakeitimais ir papildymais;
>>> 3) Lietuvos Respublikos įmonių bankroto įstatymas Nr. VIII-270 su visais pakeitimais ir papildymais;
>>> 4) Lietuvos Respublikos įmonių bankroto įstatymas Nr. I-2880 su visais pakeitimais ir papildymais.

### 31432e54036f
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2020-01-01: Lietuvos Respublikos įmonių bankroto įstatymas
Register: the cited law is not in force since 2020-01-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos įmonių bankroto įstatymas; būsena – negalioja; priimtas 2001-03-20; įsigaliojo 2001-07-01; nebegalioja nuo 2020-01-01 (https://e-tar.lt/portal/lt/legalAct/TAR.0808D5C392B2). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos juridinių asmenų nemokumo įstatymas

### 69d0ec832e57
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2020-01-01: Lietuvos Respublikos įmonių bankroto įstatymas
Register: the cited law is not in force since 2020-01-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos įmonių bankroto įstatymas; būsena – negalioja; priimtas 2001-03-20; įsigaliojo 2001-07-01; nebegalioja nuo 2020-01-01 (https://e-tar.lt/portal/lt/legalAct/TAR.0808D5C392B2). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos juridinių asmenų nemokumo įstatymas

### 540084c75aeb
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2020-01-01: Lietuvos Respublikos įmonių bankroto įstatymas
Register: the cited law is not in force since 2020-01-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos įmonių bankroto įstatymas; būsena – negalioja; priimtas 2001-03-20; įsigaliojo 2001-07-01; nebegalioja nuo 2020-01-01 (https://e-tar.lt/portal/lt/legalAct/TAR.0808D5C392B2). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos juridinių asmenų nemokumo įstatymas

---

## Lietuvos Respublikos pacientų teisių ir žalos sveikatai atlyginimo įstatymas
Citing article, long: the part in question whole, the rest shortened:
27 straipsnis. Sąskaita
1. Įmokas į sąskaitą moka visos asmens sveikatos priežiūros įstaigos:
1) tik pirminio lygio asmens sveikatos priežiūros paslaugas (išskyrus palaikomojo gydymo ir slaugos paslaugas ir paliatyviosios pagalbos paslaugas) ir (arba) tik akušerio […]
2) asmens sveikatos priežiūros įstaigos, teikiančios šios dalies 1 punkte nenurodytas asmens sveikatos priežiūros paslaugas, moka 0,2 procento nuo šio straipsnio 2 dalyje […]
2. Asmens sveikatos priežiūros įstaigos Vyriausybės įgaliotai institucijai sveikatos apsaugos ministro nustatyta tvarka teikia informaciją, reikalingą įmokos į sąskaitą d […]
3. Įmokos dydis apskaičiuojamas nuo visų toliau nurodytų praėjusių (išskyrus šio straipsnio 5 ir 7 dalyse nurodytus atvejus) kalendorinių metų lėšų (pajamos už medicinos priemonių ir (ar) jų dalių gamybą ir (arba) jų pritaikymą įtraukiamos tik asmens sveikatos priežiūros įstaigoje, kuri turi asmens sveikatos priežiūros veiklos licenciją, suteikiančią teisę jas gaminti, ir kuri jas pagamino ir (ar) pritaikė):
1) lėšų, gautų už asmens sveikatos priežiūros paslaugų teikimą iš Privalomojo sveikatos draudimo fondo biudžeto pagal sutartis su Valstybine ligonių kasa prie Sveikatos apsaugos ministerijos (toliau – Valstybinė ligonių kasa);
>>> 2) finansavimo sumų, kaip jos apibrėžtos Lietuvos Respublikos viešojo sektoriaus atskaitomybės įstatyme, arba įmonės ar įstaigos lėšų, panaudotų asmens sveikatos priežiūros paslaugoms teikti;
3) lėšų, gautų iš pacientų, draudikų, kitų fizinių ir juridinių asmenų už mokamų asmens sveikatos priežiūros paslaugų teikimą;
4) įmonės ar įstaigos lėšų, panaudotų jos darbuotojų asmens sveikatos priežiūrai;
5) lėšų, gautų už asmens sveikatos priežiūros paslaugų teikimą iš kitų šaltinių, nenurodytų šios dalies 1–4 punktuose.
4. Asmens sveikatos priežiūros įstaiga įmoką už einamuosius kalendorinius metus, apskaičiuotą šio straipsnio 1 dalyje nustatyta tvarka, moka visą iš karto arba, sveikatos […]
1) įmokos už praėjusius kalendorinius metus dydis apskaičiuojamas nuo praėjusių kalendorinių metų šio straipsnio 3 dalyje nurodytų asmens sveikatos priežiūros įstaigos lė […]
2) apskaičiuojant įmokos už einamuosius kalendorinius metus dydį asmens sveikatos priežiūros įstaigos metinių šio straipsnio 3 dalyje nurodytų lėšų dydis už praėjusius ka […]
5. Jeigu einamaisiais kalendoriniais metais panaikinama asmens sveikatos priežiūros įstaigos asmens sveikatos priežiūros veiklos licencija visoms asmens sveikatos priežiū […]
6. Asmens sveikatos priežiūros įstaiga už nesumokėtą įmoką ar jos dalį, už skirtumą tarp sumokėtos mažesnės, negu turėtų būti vadovaujantis šio straipsnio 1, 4 ir 5 dalim […]
7. Asmens sveikatos priežiūros įstaigos asmens sveikatos priežiūros veiklos licencijos sustabdymas ar panaikinimas neatleidžia nuo pareigos sumokėti visas pagal šį įstaty […]
1) yra sudariusi sutartį su Valstybine ligonių kasa, – pagal visas laikotarpio, už kurį turi būti mokama įmoka, šios įstaigos pajamas, bet ne mažiau kaip 100 eurų;
2) nėra sudariusi sutarties su Valstybine ligonių kasa, – pagal sumą, kuri apskaičiuojama laikotarpio, už kurį turi būti mokama įmoka, vidutinį įstaigos asmens sveikatos  […]
8. Sąskaitos lėšas sudaro:
1) asmens sveikatos priežiūros įstaigų įmokos;
2) kitos teisėtai įgytos lėšos.
9. Sąskaitą administruoja Vyriausybės įgaliota institucija. Vyriausybės įgaliota institucija sąskaitos lėšas laiko konkurso būdu pasirinktoje kredito įstaigoje arba inves […]
10. Vyriausybės įgaliotai institucijai priėmus sprendimą investuoti laikinai laisvas (šio straipsnio 12 dalyje nurodytoms išlaidoms apmokėti nenaudojamas) sąskaitos lėšas […]
11. Išsamią įmokų į sąskaitą apskaičiavimo, jų mokėjimo tvarką, išlaidas, priskirtinas sąskaitos administravimo išlaidoms, sąskaitos administravimo ir sąskaitos lėšų naud […]
12. Sąskaitos lėšos naudojamos tik šio įstatymo nustatyta tvarka žalai atlyginti, Komisijos (įskaitant ekspertus) veiklai finansuoti, sąskaitos administravimo išlaidoms i […]
13. Sąskaitos lėšos negali būti perduodamos į valstybės biudžetą arba naudojamos kitoms valstybės reikmėms finansuoti. Sąskaitos lėšos, nepanaudotos einamaisiais biudžeti […]
14. Sąskaitos veiklos ataskaitos skelbiamos Vyriausybės įgaliotos institucijos interneto svetainėje.
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
RESPUBLIKOS PREZIDENTAS ALGIRDAS BRAZAUSKAS
Pakeitimai:
1.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos pacientų teisių ir žalos sveikatai atlyginimo įstatymo 25 straipsnio pakeitimo įstatymas
2.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos pacientų teisių ir žalos sveikatai atlyginimo įstatymo pakeitimo įstatymas
3.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos pacientų teisių ir žalos sveikatai atlyginimo įstatymo pakeitimo įstatymas
4.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos pacientų teisių ir žalos sveikatai atlyginimo įstatymo 5 straipsnio pakeitimo įstatymas
5.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos pacientų teisių ir žalos sveikatai atlyginimo įstatymo Nr. I-1562 26 straipsnio pakeitimo įstatymas
6.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos pacientų teisių ir žalos sveikatai atlyginimo įstatymo Nr. I-1562 5 straipsnio pakeitimo įstatymas
7.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos pacientų teisių ir žalos sveikatai atlyginimo įstatymo Nr. I-1562 12 straipsnio pakeitimo įstatymas
8.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos pacientų teisių ir žalos sveikatai atlyginimo įstatymo Nr. I-1562 5, 8 ir 22 straipsnių pakeitimo įstatymas
9.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos pacientų teisių ir žalos sveikatai atlyginimo įstatymo Nr. I-1562 24 straipsnio pakeitimo įstatymas
10.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos pacientų teisių ir žalos sveikatai atlyginimo įstatymo Nr. I-1562 5 ir 7 straipsnių pakeitimo įstatymas
11.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos pacientų teisių ir žalos sveikatai atlyginimo įstatymo Nr. I-1562 2, 7, 8, 13, 20 straipsnių ir V skyriaus pakeitimo įstatymas
12.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos pacientų teisių ir žalos sveikatai atlyginimo įstatymo Nr. I-1562 17 straipsnio pakeitimo įstatymas
13.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos pacientų teisių ir žalos sveikatai atlyginimo įstatymo Nr. I-1562 2, 7, 8, 13, 20 straipsnių ir V skyriaus pakeitimo įstatymo Nr. XIII-2377 1, 4 ir 6 […]
14.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos pacientų teisių ir žalos sveikatai atlyginimo įstatymo Nr. I-1562 2 ir 24 straipsnių pakeitimo įstatymas
15.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos pacientų teisių ir žalos sveikatai atlyginimo įstatymo Nr. I-1562 2 ir 24 straipsnių pakeitimo įstatymo Nr. XIII-2761 3 straipsnio pakeitimo įstatyma […]
16.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos pacientų teisių ir žalos sveikatai atlyginimo įstatymo Nr. I-1562 papildymo 16-1 straipsniu ir 17 straipsnio pakeitimo įstatymas
17.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos pacientų teisių ir žalos sveikatai atlyginimo įstatymo Nr. I-1562 24 straipsnio pakeitimo įstatymas
18.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos pacientų teisių ir žalos sveikatai atlyginimo įstatymo Nr. I-1562 9 straipsnio pakeitimo įstatymas
19.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos pacientų teisių ir žalos sveikatai atlyginimo įstatymo Nr. I-1562 2, 24, 25, 26 ir 27 straipsnių pakeitimo įstatymas
20.
Lietuvos Respublikos Konstitucinis Teismas, Nutarimas
Nr. KT10-N1/2024, 2024-01-24, paskelbta TAR 2024-01-24, i. k. 2024-01136
Dėl Lietuvos Respublikos pacientų teisių ir žalos sveikatai atlyginimo įstatymo 13 straipsnio (2019 m. gruodžio 17 d. redakcija) atitikties Lietuvos Respublikos Konstituc […]
21.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos pacientų teisių ir žalos sveikatai atlyginimo įstatymo Nr. I-1562 9 ir 12 straipsnių pakeitimo įstatymas
22.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos pacientų teisių ir žalos sveikatai atlyginimo įstatymo Nr. I-1562 13 ir 26 straipsnių pakeitimo įstatymas
23.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos pacientų teisių ir žalos sveikatai atlyginimo įstatymo Nr. I-1562 27 straipsnio pakeitimo įstatymas

### 60e69843ec30
Tool says: a term is said to be defined in a law that does not define it.
Details: Sąvoka „finansavimo sumų“ apibrėžiama pagal  viešojo sektoriaus atskaitomybės įstatymas, bet tarp ten apibrėžtų sąvokų tokios nerasta
A possible definition in the cited law: ['sentence', '2 str. 21 d.']
Every line of the cited law that uses the term in a defining sentence: 21. Viešojo sektoriaus subjekto finansavimo sumos (toliau – finansavimo sumos) – viešojo sektoriaus subjekto iš valstybės ir savivaldybių biudžetų, išteklių fondų, Europos Sąjungos, Lietuvos ir užsienio paramos fondų ir kitų šaltinių gauti arba gautini pinigai arba kitas turtas, skirti viešojo sektoriaus subjekto įstatuose (nuostatuose) nustatytiems tikslams pasiekti ir funkcijoms atlikti, vykdomoms programoms įgyvendinti, išlaidoms dengti, tarp jų ir kaip parama gautas turtas. | 22. Viešojo sektoriaus subjekto grynasis turtas (toliau – grynasis turtas) – turto dalis, likusi iš viešojo sektoriaus subjekto turto atėmus visų jo įsipareigojimų vertę ir finansavimo sumas.
Adopted / register number of the citing law: Lietuvos Respublikos pacientų teisių ir žalos sveikatai atlyginimo įstatymas
