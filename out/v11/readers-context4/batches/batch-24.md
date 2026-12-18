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

## LIETUVOS RESPUBLIKOS SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO NR. I-549 1, 2, 5, 6, 10, 13, 20, 23, 35, 36, 38, 39, 40, 41, 58, 59 STRAIPSNIŲ, III SKYRIAUS IR ĮSTAT
Citing article, whole:
10 straipsnis. 35 straipsnio pakeitimas
¶1 Pakeisti 35 straipsnio 1 dalį ir ją išdėstyti taip:
¶2 „1. Teisę gauti našlių ir našlaičių pensiją turi šio įstatymo 36 ir 38 straipsniuose nurodyti mirusio (paskelbto mirusiu) asmens sutuoktinis ir vaikai (įvaikiai), jeigu asmuo mirties (paskelbimo mirusiu) dieną atitiko šias sąlygas:
1) buvo įgijęs teisę gauti negalios, netekto darbingumo, invalidumo ar senatvės pensiją (atsižvelgiant į mirusio (paskelbto mirusiu) asmens amžių) arba gavo vieną iš šių pensijų;
>>> 2) minimalųjį stažą atitinkamos rūšies pensijai gauti miręs (paskelbtas mirusiu) asmuo įgijo dirbdamas Lietuvos, Europos Sąjungos ar Europos ekonominės erdvės susitarimą pasirašiusių valstybių narių įmonėse, įstaigose ar organizacijose (išskyrus asmenis, iki mirties (paskelbimo mirusiu) dienos gavusius negalios, netekto darbingumo, invalidumo ar senatvės pensiją, paskirtą ir (ar) mokėtą pagal Pensijų įstatymą ar pagal pensijų įstatymus, galiojusius Lietuvos Respublikoje iki 1994 m. gruodžio 31 d., bei reabilituotus politinius kalinius ir tremtinius, kurie dalį stažo įgijo kalinimo metu ar tremtyje ir kuriems sąlyga įgyti minimalųjį stažą dirbant Lietuvos, Europos Sąjungos ar Europos ekonominės erdvės susitarimą pasirašiusių valstybių narių įmonėse, įstaigose ar organizacijose netaikoma).“

### x853cbd1c3bd
Tool says: a time limit has passed.
Details: terminas 1994-12-31 ankstesnis už priėmimo datą 2023-12-14 | limit: 1994-12-31, adopted: 2023-12-14
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO NR. I-549 1, 2, 5, 6, 10, 13, 20, 23, 35, 36, 38, 39, 40, 41, 58, 59 STRAIPSNIŲ, III SKYRIAUS IR ĮSTATYMO 3, 6 PRIEDŲ PAKEITIMO ĮSTATYMAS

---

## Lietuvos Respublikos pilietybės įstatymas
Citing article, whole:
2 straipsnis. Pagrindinės šio įstatymo sąvokos
1. Asmuo be pilietybės – asmuo, kuris nėra jokios valstybės pilietis.
>>> 1^1. Asmuo, iki 1940 m. birželio 15 d. turėjęs Lietuvos Respublikos pilietybę, – asmuo, bet kuriuo metu iki 1940 m. birželio 15 d. turėjęs Lietuvos Respublikos pilietybę. Ši sąvoka neapima asmenų, kurie Lietuvos Respublikos pilietybės neteko atlikus Lietuvos Respublikos įstatymuose nustatytas privalomas procedūras ir dėl kurių yra priimti Lietuvos Respublikos įstatymuose numatyti sprendimai dėl Lietuvos Respublikos pilietybės netekimo.
>>> 2. Asmuo, ištremtas iš okupuotos Lietuvos Respublikos iki 1990 m. kovo 11 d., – iki 1940 m. birželio 15 d. Lietuvos Respublikos pilietybę turėjęs asmuo ar jo palikuonis, kurie 1940 m. birželio 15 d. – 1990 m. kovo 11 d. okupacinių režimų institucijų arba teismų sprendimais buvo prievarta iškeldinti iš Lietuvos dėl pasipriešinimo okupaciniams režimams, politinių, socialinių ar kilmės motyvų.
>>> 3. Asmuo, išvykęs iš Lietuvos iki 1990 m. kovo 11 d., – iki 1940 m. birželio 15 d. Lietuvos Respublikos pilietybę turėjęs asmuo ar jo palikuonis, iki 1990 m. kovo 11 d. išvykę iš dabartinės Lietuvos Respublikos teritorijos nuolat gyventi į kitą valstybę, jeigu 1990 m. kovo 11 d. jų nuolatinė gyvenamoji vieta buvo ne Lietuvoje. Ši sąvoka neapima asmenų, kurie po 1940 m. birželio 15 d. išvyko iš Lietuvos teritorijos į buvusią Sovietų Sąjungos teritoriją.
4. Kitos valstybės pilietis – asmuo, turintis kitos valstybės, ne Lietuvos Respublikos, pilietybę.
5. Kitos valstybės tarnyba – tarnyba, kai kitos valstybės institucijose einamos tos valstybės politiko, pareigūno ar kitos pareigos, susijusios su teisingumo ar viešojo administravimo funkcijų įgyvendinimu, ir toms pareigoms eiti reikalaujama turėti tos valstybės pilietybę ir (ar) duoti priesaiką tai valstybei. Kitos valstybės tarnyba apima karo tarnybą ir kitokią statutinę tarnybą. Kitos valstybės tarnyba neapima politiko pareigų vietos savivaldos institucijose, į kurias Lietuvos Respublikos pilietis gali būti renkamas pagal Europos Sąjungos teisę.
6. Lietuvių kilmės asmuo – asmuo, kurio tėvai ar seneliai arba vienas iš tėvų ar senelių yra ar buvo lietuviai ir kuris pats laiko save lietuviu ir deklaruoja tai rašytiniu pareiškimu.
>>> 7. Lietuvos Respublikos piliečio palikuonis – iki 1940 m. birželio 15 d. Lietuvos Respublikos pilietybę turėjusio asmens vaikas, vaikaitis ar provaikaitis.
8. Lietuvos Respublikos pilietybė – asmens nuolatinis teisinis ryšys su Lietuvos Respublika, grindžiamas abipusėmis teisėmis ir pareigomis.
9. Lietuvos Respublikos pilietis – asmuo, turintis Lietuvos Respublikos pilietybę.
10. Lietuvos Respublikos pilietybės atkūrimas – teisės atkurti Lietuvos Respublikos pilietybę įgyvendinimas šio įstatymo nustatytais pagrindais ir tvarka.
11. Lietuvos Respublikos pilietybės grąžinimas – Lietuvos Respublikos pilietybės grąžinimas asmeniui, kuris yra netekęs turėtos Lietuvos Respublikos pilietybės.
11^1. Lietuvos Respublikos pilietybės išsaugojimas – Lietuvos Respublikos pilietybės išlaikymas ypatingų nuopelnų Lietuvos valstybei turinčiam Lietuvos Respublikos piliečiui, įgijusiam kitos valstybės pilietybę.
12. Lietuvos Respublikos pilietybės suteikimas – Lietuvos Respublikos pilietybės suteikimas natūralizacijos, supaprastinta ar išimties tvarka.
13. Lietuvos Respublikos pilietybės suteikimas natūralizacijos tvarka – Lietuvos Respublikos pilietybės suteikimas asmeniui, atitinkančiam šiame įstatyme nustatytas Lietuvos Respublikos pilietybės suteikimo sąlygas.
14. Lietuvos Respublikos pilietybės suteikimas supaprastinta tvarka – Lietuvos Respublikos pilietybės suteikimas netaikant natūralizacijos sąlygų lietuvių kilmės asmeniui, kuris nėra buvęs Lietuvos Respublikos piliečiu.
15. Lietuvos Respublikos pilietybės suteikimas išimties tvarka – Lietuvos Respublikos pilietybės suteikimas ypatingų nuopelnų Lietuvos valstybei turinčiam kitos valstybės piliečiui ar asmeniui be pilietybės, kurie yra integravęsi į Lietuvos visuomenę, netaikant natūralizacijos sąlygų.
16. Prašymai dėl Lietuvos Respublikos pilietybės – prašymai dėl Lietuvos Respublikos pilietybės atkūrimo, suteikimo, atsisakymo, grąžinimo, išsaugojimo.
17. Teisė atkurti Lietuvos Respublikos pilietybę – iki 1940 m. birželio 15 d. turėjusio Lietuvos Respublikos pilietybę asmens ir jo palikuonių teisė atkurti Lietuvos Respublikos pilietybę šio įstatymo nustatyta tvarka.
18. Teisėtas nuolatinis gyvenimas Lietuvos Respublikoje – kitos valstybės piliečio ar asmens be pilietybės, turinčių įstatymų nustatytą dokumentą, suteikiantį ar patvirtinantį teisę gyventi Lietuvos Respublikoje, gyvenimas Lietuvos Respublikoje be pertraukos šiame įstatyme nustatytą laiką. Laikoma, kad asmuo gyvena Lietuvos Respublikoje be pertraukos vienus metus, jeigu jis per tuos metus yra gyvenęs Lietuvos Respublikoje ne mažiau kaip šešis mėnesius. Asmens pragyventą laikotarpį Lietuvos Respublikoje nutraukia teismo paskirtos laisvės atėmimo bausmės atlikimo laikas.

### x30d33a98e5a
Tool says: a time limit has passed.
Details: terminas 1940-06-15 ankstesnis už priėmimo datą 2010-12-02 | limit: 1940-06-15, adopted: 2010-12-02
Adopted / register number of the citing law: Lietuvos Respublikos pilietybės įstatymas

### x852f1fa46a7
Tool says: a time limit has passed.
Details: terminas 1940-06-15 ankstesnis už priėmimo datą 2010-12-02 | limit: 1940-06-15, adopted: 2010-12-02
Adopted / register number of the citing law: Lietuvos Respublikos pilietybės įstatymas

### xfebbe33d191
Tool says: a time limit has passed.
Details: terminas 1990-03-11 ankstesnis už priėmimo datą 2010-12-02 | limit: 1990-03-11, adopted: 2010-12-02
Adopted / register number of the citing law: Lietuvos Respublikos pilietybės įstatymas

### x4c74ec1f5cb
Tool says: a time limit has passed.
Details: terminas 1940-06-15 ankstesnis už priėmimo datą 2010-12-02 | limit: 1940-06-15, adopted: 2010-12-02
Adopted / register number of the citing law: Lietuvos Respublikos pilietybės įstatymas

### x3c723552f40
Tool says: a time limit has passed.
Details: terminas 1990-03-11 ankstesnis už priėmimo datą 2010-12-02 | limit: 1990-03-11, adopted: 2010-12-02
Adopted / register number of the citing law: Lietuvos Respublikos pilietybės įstatymas

### x9b368cc52be
Tool says: a time limit has passed.
Details: terminas 1940-06-15 ankstesnis už priėmimo datą 2010-12-02 | limit: 1940-06-15, adopted: 2010-12-02
Adopted / register number of the citing law: Lietuvos Respublikos pilietybės įstatymas

### x970fe9302ec
Tool says: a time limit has passed.
Details: terminas 1990-03-11 ankstesnis už priėmimo datą 2010-12-02 | limit: 1990-03-11, adopted: 2010-12-02
Adopted / register number of the citing law: Lietuvos Respublikos pilietybės įstatymas

### xc302cf45362
Tool says: a time limit has passed.
Details: terminas 1940-06-15 ankstesnis už priėmimo datą 2010-12-02 | limit: 1940-06-15, adopted: 2010-12-02
Adopted / register number of the citing law: Lietuvos Respublikos pilietybės įstatymas

---

## LIETUVOS RESPUBLIKOS SVEIKATOS DRAUDIMO ĮSTATYMO NR. I-1343 2, 6, 8, 17, 18 IR 19 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Citing article, whole:
2 straipsnis. 6 straipsnio pakeitimas
1. Pakeisti 6 straipsnio 3 dalį ir ją išdėstyti taip:
„3. Apdraustaisiais privalomuoju sveikatos draudimu (toliau – apdraustieji) laikomi:
1) šio Įstatymo 17 straipsnio 2–11 dalyse nurodyti asmenys (išskyrus draudėjus), kurių privalomasis sveikatos draudimas galioja šio Įstatymo 8 straipsnio 1 ir 2 dalyse nustatyta tvarka;
2) šio straipsnio 4 dalyje nurodyti valstybės lėšomis draudžiami asmenys, kurių privalomasis sveikatos draudimas galioja šio Įstatymo 8 straipsnio 3 dalyje nustatyta tvarka.“
2. Pakeisti 6 straipsnio 4 dalį ir ją išdėstyti taip:
„4. Apdraustaisiais, kurie draudžiami valstybės lėšomis (išskyrus asmenis, kurie privalo mokėti privalomojo sveikatos draudimo įmokas arba už kuriuos šios įmokos yra mokamos pagal šio Įstatymo 17 straipsnio 1–7 ir 9 dalis), laikomi:
1) asmenys, gaunantys Lietuvos Respublikos įstatymų nustatytą bet kurios rūšies pensiją ar šalpos kompensaciją;
2) teritorinėse darbo biržose užsiregistravę bedarbiai ir asmenys, dalyvaujantys teritorinių darbo biržų organizuojamose profesinio mokymo priemonėse, jeigu su jais nesudaromos darbo sutartys;
3) nedirbantys darbingo amžiaus asmenys, turintys įstatymų nustatytą būtinąjį valstybinio socialinio pensijų draudimo stažą valstybinei socialinio draudimo senatvės pensijai gauti;
4) moterys, kurioms įstatymų nustatyta tvarka suteiktos nėštumo ir gimdymo atostogos, ir nedirbančios moterys nėštumo laikotarpiu 70 dienų (suėjus 28 nėštumo savaitėms ir daugiau) iki gimdymo ir 56 dienas po gimdymo;
5) vienas iš tėvų (įtėvių), auginantis vaiką iki 8 metų, vienas iš globėjų, šeimoje globojantis vaiką iki 8 metų, taip pat vienas iš tėvų (įtėvių), auginantis du ir daugiau nepilnamečių vaikų, vienas iš globėjų (rūpintojų), šeimoje globojantis (besirūpinantis) du (dviem) ir daugiau nepilnamečių vaikų;
6) asmenys iki 18 metų;
7) Lietuvos Respublikos aukštųjų mokyklų studentai, studijuojantys pagal nuolatinės studijų formos studijų programas, Lietuvos Respublikos piliečiai ir kitų valstybių piliečiai bei asmenys be pilietybės, nuolat gyvenantys Lietuvos Respublikoje, studijuojantys Europos Sąjungos valstybių narių aukštosiose mokyklose pagal nuolatinės studijų formos studijų programas, mokiniai, kurie mokosi Lietuvos Respublikos mokyklose pagal bendrojo ugdymo programas grupinio mokymosi forma kasdieniu mokymo proceso organizavimo būdu (išskyrus pilnamečius asmenis, kurie mokosi pagal suaugusiųjų pradinio, pagrindinio, vidurinio ugdymo programas) ir pavienio mokymosi forma savarankišku mokymo proceso organizavimo būdu, pagal formaliojo profesinio mokymo programas grupinio mokymosi forma kasdieniu mokymo proceso organizavimo būdu ir pavienio mokymosi forma savarankišku mokymo proceso organizavimo būdu;
8) nepasiturintys gyventojai, gaunantys socialinę pašalpą;
>>> 9) vienas iš tėvų (įtėvių), globėjas ar rūpintojas, slaugantis namuose asmenį, kuriam nustatytas neįgalumo lygis (vaiką invalidą), arba asmenį, pripažintą nedarbingu (iki 2005 m. liepos 1 d. – I grupės invalidu) iki 24 metų, arba asmenį, pripažintą nedarbingu (iki 2005 m. liepos 1 d. – I grupės invalidu) iki 26 metų dėl ligų, atsiradusių iki 24 metų, arba asmenį, kuriam nustatytas specialusis nuolatinės slaugos poreikis (iki 2005 m. liepos 1 d. – visiška negalia);
10) asmenys, teisės aktų nustatyta tvarka pripažinti neįgaliaisiais;
11) asmenys, sergantys visuomenei pavojingomis užkrečiamosiomis ligomis, kurios yra įtrauktos į sveikatos apsaugos ministro patvirtintą sąrašą;
12) pasipriešinimo (rezistencijos) dalyviai – kariai savanoriai, laisvės kovų dalyviai; reabilituoti politiniai kaliniai ir jiems prilyginti asmenys, tremtiniai ir jiems prilyginti asmenys, taip pat asmenys, nukentėję 1991 m. sausio 13-osios ar kituose įvykiuose gindami Lietuvos nepriklausomybę ir valstybingumą;
13) asmenys, prisidėję prie Černobylio atominės elektrinės avarijos padarinių likvidavimo;
14) buvę geto ir buvę mažamečiai fašistinių prievartinio įkalinimo vietų kaliniai;
15) valstybės pripažįstamų tradicinių religinių bendrijų dvasininkai, dvasininkų rengimo mokyklų studentai ir vienuolijų noviciatuose atliekantys vienuolinę formaciją naujokai;
16) asmenys, kuriems įstatymų nustatyta tvarka yra pripažintas Afganistano karo dalyvių teisinis statusas;
17) nelydimi nepilnamečiai užsieniečiai;
18) nesukakęs senatvės pensijos amžiaus ir neturintis draudžiamųjų pajamų Respublikos Prezidento sutuoktinis – Respublikos Prezidento kadencijos laikotarpiu;
19) asmenys, atliekantys savanorišką praktiką Užimtumo įstatymo nustatyta tvarka.“

### x19bbc6c8d06
Tool says: a time limit has passed.
Details: terminas 2005-07-01 ankstesnis už priėmimo datą 2017-07-11 | limit: 2005-07-01, adopted: 2017-07-11
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS SVEIKATOS DRAUDIMO ĮSTATYMO NR. I-1343 2, 6, 8, 17, 18 IR 19 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

### x9dffe6e1bb9
Tool says: a time limit has passed.
Details: terminas 2005-07-01 ankstesnis už priėmimo datą 2017-07-11 | limit: 2005-07-01, adopted: 2017-07-11
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS SVEIKATOS DRAUDIMO ĮSTATYMO NR. I-1343 2, 6, 8, 17, 18 IR 19 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

### x75c88434663
Tool says: a time limit has passed.
Details: terminas 2005-07-01 ankstesnis už priėmimo datą 2017-07-11 | limit: 2005-07-01, adopted: 2017-07-11
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS SVEIKATOS DRAUDIMO ĮSTATYMO NR. I-1343 2, 6, 8, 17, 18 IR 19 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

---

## Lietuvos Respublikos valstybės skolos akcinei bendrovei "Lietuvos energija" pripažinimo ir padengimo įstatymas
Citing article, whole:
2 straipsnis. Valstybės skolos pripažinimas
1. Pripažinti, kad akcinė bendrovė „Lietuvos energija“ šilumos energiją vartotojams tiekė Vyriausybės patvirtintomis lengvatinėmis kainomis, dėl to susidarė šių kainų ir realių rinkos kainų skirtumas, kuriam kompensuoti iš valstybės biudžeto nebuvo skirta pakankamai subsidijų:
1994 m. – 172 mln. Lt;
1995 m. – 215 mln. Lt;
>>> iki 1996 m. spalio 1 d. – 389 mln. Lt.
2. Šios sumos laikytinos valstybės skola.

### xbfd0f0991ad
Tool says: a time limit has passed.
Details: terminas 1996-10-01 ankstesnis už priėmimo datą 1996-12-19 | limit: 1996-10-01, adopted: 1996-12-19
Adopted / register number of the citing law: Lietuvos Respublikos valstybės skolos akcinei bendrovei "Lietuvos energija" pripažinimo ir padengimo įstatymas

---

## LIETUVOS RESPUBLIKOS ENERGETIKOS ĮSTATYMO NR. IX-884 2, 6, 8, 13^1, 21, 22, 23, 24, 28 STRAIPSNIŲ PAKEITIMO IR ĮSTATYMO PAPILDYMO 28^1 IR 28^2 STRAIPSNIAIS ĮSTA
Citing article, whole:
12 straipsnis. Įstatymo įsigaliojimas, įgyvendinimas ir taikymas
1. Šis įstatymas, išskyrus šio straipsnio 3 dalį, šio įstatymo 1, 2, 9, 10 ir 11 straipsnius, įsigalioja 2020 m. liepos 1 d.
2. Šio įstatymo 1, 2, 9, 10 ir 11 straipsniai įsigalioja 2024 m. sausio 1 d.
3. Lietuvos Respublikos energetikos ministras ir Valstybinė energetikos reguliavimo taryba (toliau – Taryba) priima šio įstatymo įgyvendinamuosius teisės aktus:
1) dėl šio įstatymo 3, 4, 5, 6, 7 ir 8 straipsnių – iki 2020 m. birželio 30 d.;
2) dėl šio įstatymo 1, 2, 9, 10 ir 11 straipsnių, išskyrus šio įstatymo 10 straipsnyje išdėstytą Lietuvos Respublikos energetikos įstatymo 28^1 straipsnio 6 dalies 4 punktą, – iki 2020 m. gruodžio 31 d.;
3) dėl šio įstatymo 10 straipsnyje išdėstyto Lietuvos Respublikos energetikos įstatymo 28^1 straipsnio 6 dalies 4 punkto – iki 2023 m. liepos 1 d.
4. Akredituotosios įstaigos pagal Lietuvos standarto LST EN ISO/IEC 17024 „Atitikties įvertinimas. Bendrieji darbuotojų sertifikavimo įstaigoms keliami reikalavimai (ISO/IEC 17024:2012)“ nustatytus reikalavimus turi teisę pagal iki šio įstatymo 1, 2, 9, 10 ir 11 straipsnių įsigaliojimo galiojusias Lietuvos Respublikos energetikos įstatymo nuostatas energetikos darbuotojų atestavimo veiklą vykdyti iki 2024 m. gegužės 1 d. Iki 2024 m. gegužės 1 d. akredituotųjų įstaigų išduoti energetikos darbuotojų pažymėjimai galioja iki pažymėjime nurodytos datos.
>>> 5. Leidimai verstis didmenine ir (ar) mažmenine prekyba suskystintomis naftos dujomis ir nefasuotais naftos produktais, asmenims išduoti iki 2019 m. liepos 2 d. arba išduoti vadovaujantis Lietuvos Respublikos energetikos įstatymo Nr. IX-884 8, 13, 21, 23 ir 24 straipsnių pakeitimo įstatymo Nr. XIII-2085 6 straipsnio 3 dalyje nurodyta tvarka, turi būti patikslinti Tarybos Leidimų verstis prekybos naftos produktais veikla išdavimo taisyklėse nustatyta tvarka ne vėliau kaip iki 2021 m. sausio 2 d. Asmenys ne vėliau kaip iki 2020 m. lapkričio 1 d. Tarybai pateikia Tarybos nustatytos formos deklaraciją ir prašymą patikslinti leidimą (leidimus). Taryba, vertindama asmenų pateiktus prašymus ir deklaracijas patikslinti leidimą (leidimus), nevertina šių asmenų finansinio, vadybinio ir technologinio pajėgumo.
6. Jeigu asmenys šio straipsnio 5 dalyje nustatyta tvarka nepateikia Tarybai deklaracijos ir prašymo patikslinti leidimą (leidimus) verstis didmenine ir (ar) mažmenine prekyba suskystintomis naftos dujomis ir nefasuotais naftos produktais, jų leidimai netenka galios 2021 m. sausio 2 d.
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
Respublikos Prezidentas Gitanas Nausėda

### x145704edd58
Tool says: a time limit has passed.
Details: terminas 2019-07-02 ankstesnis už priėmimo datą 2020-06-25 | limit: 2019-07-02, adopted: 2020-06-25
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS ENERGETIKOS ĮSTATYMO NR. IX-884 2, 6, 8, 13^1, 21, 22, 23, 24, 28 STRAIPSNIŲ PAKEITIMO IR ĮSTATYMO PAPILDYMO 28^1 IR 28^2 STRAIPSNIAIS ĮSTATYMAS

---

## Lietuvos Respublikos dizaino įstatymas
Citing article, whole:
30 straipsnis. Dizaino išregistravimas
1. Dizainas išregistruojamas iš Lietuvos Respublikos dizaino registro, jeigu:
1) Apeliacinis skyrius šio Įstatymo 23 straipsnio nustatyta tvarka dizaino registraciją pripažino negaliojančia;
2) teismo sprendimu dizaino registracija pripažinta negaliojančia;
>>> 3) dizaino registracijos galiojimo terminas nebuvo pratęstas šio Įstatymo [[35 straipsnyje]] nustatyta tvarka;
4) dizaino savininkas prašo išregistruoti dizainą.
2. Valstybinis patentų biuras išregistruoja dizainą iš Lietuvos Respublikos dizaino registro gavęs vieną iš šių dokumentų:
1) įsiteisėjusį teismo sprendimą dizaino registraciją pripažinti negaliojančia;
2) rašytinį dizaino savininko prašymą.
3. Jeigu Apeliacinis skyrius priėmė sprendimą dizaino registraciją pripažinti negaliojančia ar šio Įstatymo 35 straipsnyje nustatyta tvarka nepratęstas dizaino registracijos galiojimas, dizainas išregistruojamas Valstybinio patentų biuro iniciatyva.
4. Apie dizaino išregistravimą skelbiama Valstybinio patentų biuro oficialiame biuletenyje.

### d71da59b8666
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 30 str. 1 d. 3 p. siunčia į 35 str., o 35 str. 6 d. ( dizaino įstatymas) siunčia atgal į 30 str.
Reference: „35 straipsnyje“ at 30 str. 1 d. 3 p.
The other provision (35 str. 6 d.): Jeigu dizaino savininkas ar jo atstovas šio straipsnio 3 ir 4 dalyse nustatytais terminais nepateikia prašymo pratęsti dizaino registracijos galiojimą, dizaino registracijos galiojimas nepratęsiamas ir šio Įstatymo 30 straipsnyje nustatyta tvarka dizainas išregistruojamas iš Lietuvos Respublikos dizaino registro.
Adopted / register number of the citing law: Lietuvos Respublikos dizaino įstatymas

---

## Lietuvos Respublikos diplomatinės tarnybos įstatymas
Citing article, long: the part in question whole, the rest shortened:
43 straipsnis. Diplomatų perkėlimas, skyrimas ir atranka į kitas pareigas, diplomatų tarnybinis kaitumas
1. Diplomatas jo rašytiniu prašymu ar sutikimu gali būti perkeliamas ar paskiriamas į kitas lygiavertes pareigas Užsienio reikalų ministerijoje, jeigu jis atitinka pareig […]
2. Diplomatas į aukštesnes pareigas gali būti perkeliamas ar paskiriamas tarnybinės veiklos vertinimo arba atrankos būdu. Diplomatas į politikos direktoriaus, generalinio […]
3. Atranką į laisvas diplomato pareigas vykdo Atestacijos komisija užsienio reikalų ministro nustatyta tvarka. Atrankos metu įvertinama kandidatų atitiktis pareigybės apr […]
4. Esant tarnybinei būtinybei ir institucijų vadovams šį klausimą suderinus, užsienio reikalų ministro įsakymu diplomatas su jo rašytiniu sutikimu gali būti laikinai perk […]
>>> 5. Diplomatas Asmenų delegavimo į tarptautines ir Europos Sąjungos institucijas ar užsienio valstybių institucijas įstatymo nustatyta tvarka gali būti laikinai perkeltas į pareigas tarptautinėje ir Europos Sąjungos institucijoje ar užsienio valstybės institucijoje. Dėl tokio perkėlimo diplomato tarnybos sutartis nenutrūksta, diplomatui paliekamas iki perkėlimo turėtas diplomatinis rangas, perkėlimo laikas įskaitomas į diplomatinės tarnybos stažą. Diplomatams, laikinai perkeltiems į tarptautines ir Europos Sąjungos institucijas ar užsienio valstybės institucijas, Asmenų delegavimo į tarptautines ir Europos Sąjungos institucijas ar užsienio valstybių institucijas įstatymo nustatyta tvarka mokamas darbo užmokestis ir kitos delegavimo išlaidos. Diplomatams darbo tarptautinėje ir Europos Sąjungos institucijoje ar užsienio valstybės institucijoje laikotarpiu taikomos tarptautinių ir Europos Sąjungos institucijų darbo sąlygas reglamentuojančios taisyklės ar užsienio valstybės darbo santykius reglamentuojantys teisės aktai. Pasibaigus laikino perkėlimo laikui, diplomatas grąžinamas į Užsienio reikalų ministeriją ir, atsižvelgus į delegavimo metu eitas pareigas, diplomato tarnybinės veiklos pobūdį, sudėtingumą, atsakomybės lygį, turimą ar šio įstatymo [[61 straipsnio 3 dalyje]] nustatyta tvarka suteiktą diplomatinį rangą, papildomų įgūdžių ar žinių, svarbių einamoms pareigoms, turėjimą, darbo užsienio ir (ar) Europos Sąjungos politikos srityje patirtį ir į jo veiklos tarptautinėje ir Europos Sąjungos institucijoje ar užsienio valstybės institucijoje, į kurią jis buvo laikinai perkeltas, vertinimą, Atestacijos komisijos siūlymu paskiriamas į pareigas, kurios yra ne žemesnės negu tos, kurias jis ėjo iki laikino perkėlimo į pareigas tarptautinėje ir Europos Sąjungos institucijoje ar užsienio valstybės institucijoje, o jeigu tokios galimybės nėra, Atestacijos komisijos siūlymu diplomatas gali būti skiriamas į žemesnes pareigas. Diplomatui nustatomas ne mažesnis, negu iki jo laikino perkėlimo į tarptautinę ir Europos Sąjungos instituciją ar užsienio valstybės instituciją jam nustatytas pareiginės algos koeficientas, bet ne didesnis, negu pareigybei, į kurią jis skiriamas, nustatytas maksimalus, ir ne mažesnis, negu tai pareigybei nustatytas minimalus pareiginės algos koeficientas. Diplomatas gali būti iš karto skiriamas į diplomatinę atstovybę ar konsulinę įstaigą, neviršijant šio įstatymo 42 straipsnio 1 dalies 2 punkte nustatytų terminų.
6. Esant tarnybinei būtinybei, diplomatas gali būti laikinai perkeltas į kitas diplomato pareigas Užsienio reikalų ministerijoje. Perkėlimo laikotarpis negali būti ilgesn […]
7. Diplomatas į Užsienio reikalų ministerijos kanclerio ar užsienio reikalų viceministro pareigas skiriamas politinio (asmeninio) pasitikėjimo pagrindu. Atleidus Užsienio […]
8. Kai yra tarnybinė būtinybė ir užsienio reikalų ministras ir kitų valstybės ar savivaldybių institucijų ir įstaigų ar kitų organizacijų vadovai suderina tokią galimybę, […]

### 089baf77f9cf
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 43 str. 5 d. siunčia į 61 str. 3 d., o 61 str. 3 d. ( diplomatinės tarnybos įstatymas) siunčia atgal į 43 str. 5 d.
Reference: „61 straipsnio 3 dalyje“ at 43 str. 5 d.
The other provision (61 str. 3 d.): Diplomatui, šio įstatymo 43 straipsnio 5 dalyje nustatyta tvarka grąžinamam į Užsienio reikalų ministeriją pasibaigus jo laikino perkėlimo į tarptautinę ir Europos Sąjungos instituciją ar užsienio valstybės instituciją laikui, atsižvelgiant į jo laikino perkėlimo laikotarpį ir į šio straipsnio 2 dalyje nustatytus diplomatinių rangų suteikimo laikotarpius, gali būti suteiktas aukštesnis negu nuosekliai aukštesnis diplomatinis rangas.
Adopted / register number of the citing law: Lietuvos Respublikos diplomatinės tarnybos įstatymas

---

## Lietuvos Respublikos laisvės gynėjo teisinio statuso įstatymas
Citing article, whole:
2 straipsnis. Laisvės gynėjas
>>> 1. Laisvės gynėjas – Lietuvos Respublikos pilietis, kuris 1990 m. kovo 11 d. – 1991 m. rugpjūčio 21 d. Sovietų Sąjungos karinės agresijos metu dalyvavo atkuriant Lietuvos valstybingumą ar šalinant grėsmę Lietuvos valstybingumui ir vientisumui, įvairiomis nesmurtinio pasipriešinimo formomis priešinosi agresyviems SSRS ekonominiams ar kariniams veiksmams, saugojo ar gynė valstybės sieną, kitus valstybinės svarbos ir ūkio objektus, kūrė krašto apsaugos struktūras, muitines, specifinėmis priemonėmis padėjo atkurti Lietuvos Respublikos valstybingumą, tarnaudamas Lietuvos Respublikos Aukščiausiosios Tarybos Apsaugos skyriuje, Krašto apsaugos departamente prie Lietuvos Respublikos Vyriausybės ir jo struktūriniuose padaliniuose, Pasienio apsaugos tarnyboje, Savanoriškojoje krašto apsaugos tarnyboje, Valstybės saugumo departamente, Lietuvos Respublikos policijoje, Lietuvos policijos akademijoje, Lietuvos Respublikos muitinėje, Lietuvos šaulių sąjungoje arba būdamas studentu (klausytoju) Lietuvos policijos akademijoje ir prisiekė Lietuvos valstybei iki 1991 m. lapkričio 23 d., priklausydamas vienai iš šio straipsnio 2 dalyje išvardytų laisvės gynėjų grupių ir šio įstatymo 3–8 straipsniuose numatytais teisiniais pagrindais.
2. Laisvės gynėjų grupės yra:
1) kariai savanoriai;
2) Lietuvos Respublikos Aukščiausiosios Tarybos Apsaugos skyriaus pareigūnai;
3) Valstybės saugumo departamento pareigūnai;
4) Muitinės departamento pareigūnai;
5) policijos pareigūnai;
6) Lietuvos policijos akademijos pareigūnai ar studentai (klausytojai);
7) šauliai.

### x81bae565197
Tool says: a time limit has passed.
Details: terminas 1991-11-23 ankstesnis už priėmimo datą 2021-06-10 | limit: 1991-11-23, adopted: 2021-06-10
Adopted / register number of the citing law: Lietuvos Respublikos laisvės gynėjo teisinio statuso įstatymas

### x41a27066760
Tool says: a time limit has passed.
Details: terminas 1991-08-21 ankstesnis už priėmimo datą 2021-06-10 | limit: 1991-08-21, adopted: 2021-06-10
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS LAISVĖS GYNĖJO TEISINIO STATUSO ĮSTATYMAS

---

## Lietuvos Respublikos pareigūnų ir karių valstybinių pensijų įstatymas
Citing article, long: the part in question whole, the rest shortened:
16 straipsnis. Įstatymo įsigaliojimas ir taikymas
1. Asmenims, nestojusiems tarnauti arba nepriimtiems į Lietuvos Respublikos vidaus reikalų, vidaus tarnybos, valstybės saugumo, krašto apsaugos, prokuratūros sistemų, Spe […]
2. Pareigūnų ir karių valstybinės našlių ir našlaičių pensijos pagal šį įstatymą skiriamos tik už asmenis, mirusius po 1995 m. sausio 1 d.
3. Asmenims, priimtiems tarnauti Lietuvos Respublikos vidaus reikalų, vidaus tarnybos, valstybės saugumo, krašto apsaugos, prokuratūros sistemose, Specialiųjų tyrimų tarn […]
>>> 1) faktinis tarnybos kitų valstybių ginkluotosiose pajėgose, pasienio tarnyboje, vidaus reikalų ir kitose tarnybose (išskyrus tarnybą naikintojų būriuose ir batalionuose) laikas iki 1990 m. kovo 11 d. ir faktinis tarnybos SSRS vidaus reikalų ministerijos vidaus kariuomenės padaliniuose, vykdžiusiuose Lietuvos Respublikos teritorijoje veikusių pataisos reikalų sistemos įstaigų apsaugą ir kontrolę, Lietuvoje veikusių SSRS karinių komisariatų pašauktų asmenų prievartinės būtinosios karinės tarnybos SSRS ginkluotosiose pajėgose, pasienio tarnyboje, vidaus reikalų ir kitose tarnybose laikas po 1990 m. kovo 11 d., jeigu asmuo už jį negauna kitos valstybės pensijos;
2) darbo policijoje (milicijoje), Valstybės sienos apsaugos tarnyboje, vidaus tarnybos, valstybės saugumo, krašto apsaugos ir prokuratūros sistemose laikas Darbo sutartie […]
3) darbo laikas, išdirbtas profesionaliosios priešgaisrinės apsaugos padalinių vadovais, gaisrininkais, gaisrininkais vairuotojais Darbo sutarties įstatymo pagrindais, je […]
4) tarnybos Lietuvos Respublikos vadovybės apsaugos tarnyboje ir Lietuvos Respublikos Aukščiausiosios Tarybos Apsaugos skyriuje laikas;
5) tarnybos Lietuvos Respublikos valstybės institucijose ar įstaigose, kuriose tarnyba organizuota statutiniais pagrindais, laikas, nenurodytas šios dalies 2 ir 3 punktuo […]
>>> 6) viena tarnybos ar darbo diena Lietuvos Respublikos krašto apsaugos departamento struktūriniuose padaliniuose nuo 1990 m. balandžio 25 d. iki 1991 m. rugpjūčio 23 d., Valstybės saugumo departamento prie Lietuvos Respublikos Vyriausybės sistemoje nuo 1990 m. kovo 26 d. iki 1991 m. rugpjūčio 23 d., Lietuvos Respublikos vadovybės apsaugos tarnyboje nuo 1990 m. balandžio 11 d. iki 1990 m. birželio 7 d. ir Lietuvos Respublikos Aukščiausiosios Tarybos Apsaugos skyriuje nuo 1990 m. birželio 8 d. iki 1991 m. rugpjūčio 23 d. – skaičiuojama kaip trys tarnybos dienos;
>>> 7) asmenims, pradėjusiems tarnauti ar dirbti Lietuvos Respublikos krašto apsaugos sistemoje, ir asmenims, pradėjusiems tarnauti ar dirbti Lietuvos Respublikos Aukščiausiosios Tarybos Apsaugos skyriuje iki 1991 m. gruodžio 31 d., taip pat Valstybės saugumo departamente prie Lietuvos Respublikos Vyriausybės nuo 1990 m. kovo 26 d. iki 1991 m. gruodžio 2 d. ir Lietuvos Respublikos nacionalinio saugumo tarnyboje nuo 1991 m. gruodžio 2 d. iki 1991 m. gruodžio 31 d., – 80 procentų iki šio laiko turėto darbo stažo;
8) mokymosi aukštosiose, specialiosiose vidurinėse, aukštesniosiose Lietuvos Respublikos policijos (vidaus reikalų), saugumo ir karo bei analogiškose kitų užsienio valsty […]
TAR pastaba. 3 dalies nuostatos taikomos pareigūnų ir karių valstybinės pensijos gavėjams, kuriems paskirtos pareigūnų ir karių valstybinės pensijos, tačiau tarnybos Liet […]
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

### x33d1c16e093
Tool says: a time limit has passed.
Details: terminas 1990-03-11 ankstesnis už priėmimo datą 1994-12-13 | limit: 1990-03-11, adopted: 1994-12-13
Adopted / register number of the citing law: Lietuvos Respublikos pareigūnų ir karių valstybinių pensijų įstatymas

### x024ca84de21
Tool says: a time limit has passed.
Details: terminas 1991-08-23 ankstesnis už priėmimo datą 1994-12-13 | limit: 1991-08-23, adopted: 1994-12-13
Adopted / register number of the citing law: Lietuvos Respublikos pareigūnų ir karių valstybinių pensijų įstatymas

### xe4344e54afd
Tool says: a time limit has passed.
Details: terminas 1991-08-23 ankstesnis už priėmimo datą 1994-12-13 | limit: 1991-08-23, adopted: 1994-12-13
Adopted / register number of the citing law: Lietuvos Respublikos pareigūnų ir karių valstybinių pensijų įstatymas

### x459b397f3e5
Tool says: a time limit has passed.
Details: terminas 1990-06-07 ankstesnis už priėmimo datą 1994-12-13 | limit: 1990-06-07, adopted: 1994-12-13
Adopted / register number of the citing law: Lietuvos Respublikos pareigūnų ir karių valstybinių pensijų įstatymas

### xd29761c83ef
Tool says: a time limit has passed.
Details: terminas 1991-08-23 ankstesnis už priėmimo datą 1994-12-13 | limit: 1991-08-23, adopted: 1994-12-13
Adopted / register number of the citing law: Lietuvos Respublikos pareigūnų ir karių valstybinių pensijų įstatymas

### xcd4f66baddf
Tool says: a time limit has passed.
Details: terminas 1991-12-31 ankstesnis už priėmimo datą 1994-12-13 | limit: 1991-12-31, adopted: 1994-12-13
Adopted / register number of the citing law: Lietuvos Respublikos pareigūnų ir karių valstybinių pensijų įstatymas

### x053b0c7f2c3
Tool says: a time limit has passed.
Details: terminas 1991-12-02 ankstesnis už priėmimo datą 1994-12-13 | limit: 1991-12-02, adopted: 1994-12-13
Adopted / register number of the citing law: Lietuvos Respublikos pareigūnų ir karių valstybinių pensijų įstatymas

### xa1780a44970
Tool says: a time limit has passed.
Details: terminas 1991-12-31 ankstesnis už priėmimo datą 1994-12-13 | limit: 1991-12-31, adopted: 1994-12-13
Adopted / register number of the citing law: Lietuvos Respublikos pareigūnų ir karių valstybinių pensijų įstatymas

---

## Lietuvos Respublikos vietos savivaldos įstatymas
Citing article, whole:
27 straipsnis. Mero įgaliojimai
1. Meras yra atskaitingas savivaldybės tarybai ir savivaldybės bendruomenei už savo ir savivaldybės veiklą.
2. Meras:
1) organizuoja savivaldybės biudžeto sudarymą ir vykdymą, teikia savivaldybės tarybai savivaldybės biudžeto projektą, biudžeto tikslinimą ir savivaldybės metinių ataskaitų rinkinį;
2) Neteko galios nuo 2024-06-20
3) Neteko galios nuo 2024-06-20
4) sudaro savivaldybės tarybos posėdžių darbotvarkių projektus ir teikia savivaldybės tarybos sprendimų projektus, šaukia savivaldybės tarybos posėdžius ir jiems pirmininkauja;
5) pasirašo savivaldybės tarybos sprendimus ir posėdžių, kuriems pirmininkavo, protokolus;
6) teikia savivaldybės tarybai tvirtinti savivaldybės biudžetinių įstaigų, išskyrus savivaldybės kontrolės ir audito tarnybą, nuostatus;
7) priima į pareigas ir atleidžia iš jų savivaldybės biudžetinių įstaigų ir viešųjų įstaigų (kurių savininkė yra savivaldybė) vadovus; įgyvendina kitas funkcijas, susijusias su savivaldybės biudžetinių įstaigų ir viešųjų įstaigų (kurių savininkė yra savivaldybė) vadovų darbo santykiais, Lietuvos Respublikos darbo kodekso ir kitų teisės aktų nustatyta tvarka;
8) kontroliuoja ir prižiūri savivaldybės viešojo administravimo institucijų, įstaigų ir įmonių vadovų veiklą, kaip jie įgyvendina įstatymus, Vyriausybės nutarimus ir savivaldybės tarybos sprendimus;
9) koordinuoja ir kontroliuoja viešąsias paslaugas teikiančių subjektų darbą, įgyvendina juridinio asmens dalyvio turtines ir neturtines teises bei pareigas ir atlieka kitas pagal įstatymus ir savivaldybės tarybos sprendimus priskirtas savivaldybės juridinių asmenų valdymo funkcijas;
10) organizuoja savivaldybės strateginio planavimo procesą, atsako už patvirtintų savivaldybės planavimo dokumentų ir jų įgyvendinimo ataskaitų viešinimą;
11) teikia tvirtinti savivaldybės tarybai savivaldybės bendrąjį planą ar savivaldybės dalių bendruosius planus;
12) tvirtina detaliuosius planus ir vietovės lygmens specialiojo teritorijų planavimo dokumentus;
13) įstatymų nustatytais atvejais tvirtina žemėtvarkos planavimo dokumentus;
14) teikia savivaldybės tarybai tvirtinti gyvenamųjų vietovių ar jų dalių suskirstymą (sugrupavimą) į seniūnaitijas (kai jos sudaromos);
15) atkuria savivaldybės valdomo išlikusio nekilnojamojo turto nuosavybės teises religinėms bendruomenėms ir bendrijoms;
16) reglamento nustatyta tvarka atstovauja pats arba įgalioja kitus asmenis atstovauti savivaldybei teisme, bendradarbiaujant su kitomis savivaldybėmis, valstybės ar užsienio šalių institucijomis, kitais juridiniais ir fiziniais asmenimis;
17) atstovauja savivaldybei regiono plėtros tarybos kolegijoje;
18) gavęs savivaldybės tarybos pritarimą, sudaro savivaldybės bendradarbiavimo su valstybės institucijomis, kitomis savivaldybėmis ar užsienio institucijomis sutartis;
19) pagal savivaldybės tarybos nustatytą tvarką atstovavimo Lietuvoje ir užsienyje išlaidoms apmokėti gali naudoti mero fondo lėšas ir atsiskaito už jų naudojimą;
20) reglamento nustatyta tvarka teikia savivaldybės tarybai vicemero (-ų) kandidatūrą (-as);
21) teikia savivaldybės tarybai siūlymus dėl mero politinio (asmeninio) pasitikėjimo valstybės tarnautojų pareigybių skaičiaus nustatymo;
22) Valstybės tarnybos įstatymo nustatyta tvarka skiria į pareigas ir atleidžia iš jų mero politinio (asmeninio) pasitikėjimo valstybės tarnautojus;
23) suteikia savivaldybės administracijos direktoriui, vicemerui ir kitiems mero politinio (asmeninio) pasitikėjimo valstybės tarnautojams atostogas, siunčia šiuos asmenis į komandiruotes;
24) reglamento nustatyta tvarka skelbia vietos gyventojų apklausą;
25) reglamento nustatyta tvarka gali siūlyti savivaldybės tarybai pavesti savivaldybės kontrolės ir audito tarnybai atlikti veiklos plane nenumatytą savivaldybės administravimo subjektų ar savivaldybės valdomų įmonių atitikties, finansinį ir veiklos auditą, priima savivaldybės kontrolės ir audito tarnybos pateiktas audito ataskaitas ir išvadas dėl atlikto atitikties, finansinio ir veiklos audito rezultatų, prireikus organizuoja šių ataskaitų ir išvadų svarstymą savivaldybės tarybos komitetų ir savivaldybės tarybos posėdžiuose;
26) savo kompetencijos klausimais gali sudaryti darbo grupes iš savivaldybės tarybos narių šių sutikimu, savivaldybės administracijos valstybės tarnautojų ir darbuotojų, dirbančių pagal darbo sutartis, kitų savivaldybės teritorijoje veikiančių asmenų ir visuomenės atstovų;
27) organizuoja savivaldybės tarybos narių, valstybės tarnautojų ir darbuotojų, dirbančių pagal darbo sutartis, kvalifikacijos tobulinimą;
28) priima sprendimus dėl žemės sklypų pagrindinės žemės naudojimo paskirties ir (ar) būdo keitimo;
29) išduoda sutikimus ir priima sprendimus dėl savivaldybės patikėjimo teise valdomos valstybinės žemės naudojimo, kurie susiję su: žemės valdytojo pritarimu Lietuvos Respublikos teritorijų planavimo įstatyme nustatytais atvejais, statytojo teisės įgyvendinimu, susisiekimo komunikacijų, inžinerinių tinklų tiesimu, veikla vandens telkiniuose ir žemės gelmių tyrimu; valstybinės žemės nuomos teisės perleidimu ar įkeitimu; teritorijų, kuriose taikomos specialiosios žemės naudojimo sąlygos, nustatymu; sandoriu ir administraciniu aktu nustatomų servitutų Lietuvos Respublikos žemės įstatyme nustatytais atvejais; bendraturčio teisių įgyvendinimu; žemės sklypo ribų paženklinimo akto ir (ar) žemės sklypo plano, žemės sklypo dalių plano pasirašymu ir (ar) tvirtinimu, pasirašo priėmimo–perdavimo aktą dėl savivaldybės patikėjimo teise valdomų valstybinės žemės sklypų perdavimo centralizuotai valdomo valstybės turto valdytojui valdyti patikėjimo teise;
291) Žemės įstatyme nustatytais atvejais ir tvarka priima sprendimą ir pasirašo sutartis dėl savivaldybei patikėjimo teise valdyti perduotų valstybinės žemės sklypų (jų dalių) nuomos ir (ar) jų perdavimo neatlygintinai naudotis ir informaciją apie priimtus sprendimus skelbia savivaldybės interneto svetainėje;
30) išduoda sutikimus laikinai naudotis žemės ūkio veiklai vykdyti žemės sklypais nesuformuotais laisvos valstybinės žemės fondo žemės plotais, patikėjimo teise valdomais savivaldybių;
30) netenka galios.
31) vykdo kitus šiame ir kituose įstatymuose nustatytus įgaliojimus.
2^1. Meras įgaliojimams vykdyti gali pasitelkti savivaldybės administraciją.
3. Meras turi nuolat bendrauti su savivaldybės nuolatiniais gyventojais. Meras reglamento nustatyta tvarka atsiskaito savivaldybės bendruomenei už savo veiklą. Ši informacija apie mero veiklos rezultatus įtraukiama į šio įstatymo 62 straipsnyje nurodytą savivaldybės metinių ataskaitų rinkinį.
4. Šio straipsnio 2 dalies 12, 13, 28, 29, 291 ir 30 punktuose nustatytas funkcijas meras, merą pavaduojantis vicemeras arba laikinai mero pareigas einantis savivaldybės tarybos narys turi teisę įgalioti atlikti savivaldybės administracijos direktorių.

### 7e10026afe6a
Tool says: a number is skipped.
Details: 
Adopted / register number of the citing law: Lietuvos Respublikos vietos savivaldos įstatymas

---

## Lietuvos Respublikos viešojo sektoriaus atskaitomybės įstatymas
Citing article, whole:
1 straipsnis. Įstatymo paskirtis ir taikymas
1. Šio įstatymo tikslas ‒ reglamentuoti viešojo sektoriaus subjektų, jų grupių, tarp jų valstybės ir savivaldybių, atskaitomybės procesą, kuris užtikrintų tinkamą sprendimų priėmimą ir visuomenės informavimą apie viešojo sektoriaus subjektų, jų grupių, tarp jų valstybės ir savivaldybių, veiklą ir veiklos rezultatus, finansinę būklę, išteklių naudojimą ir paskirstymą.
2. Šis įstatymas nustato visuomenei skelbiamų viešojo sektoriaus subjektų ataskaitų rinkinių sudėties, finansinėse, biudžeto vykdymo, veiklos ataskaitose teikiamos informacijos, ataskaitų rinkinių, tarp jų ir pagrindinių rezultatų valstybės veiklos srityse ataskaitos, bei Valstybės pažangos strategijos ataskaitos rengimo reikalavimus ir atsakomybę už jų parengimą, pateikimą ir paskelbimą.
3. Šis įstatymas taikomas viešojo sektoriaus subjektams, jų grupėms, tarp jų valstybei ir savivaldybėms.
4. Šio įstatymo 4 straipsnio 5 dalis ir 17 straipsnio 2 dalis taikomos valstybės valdomoms įmonėms, savivaldybių valdomoms įmonėms ir kitiems juridiniams asmenims, kurių dalyviai yra viešojo sektoriaus subjektai. Šio įstatymo 2 straipsnio 15 dalis, 13 straipsnio 2 dalis, 14 straipsnio 5 dalis, 15 straipsnio 2 dalis, 18 straipsnio 2 dalis ir 20 straipsnis taikomi valstybės valdomoms įmonėms, jeigu jos kitais įstatymais, kuriais įsteigti fondai, paskirtos fondų valdytojais. Šio įstatymo 17 straipsnio 5 dalies 3 punktas taikomas valstybės kontroliuojamiems pelno siekiantiems subjektams ir savivaldybės kontroliuojamiems pelno siekiantiems subjektams.
>>> 5. Išteklių fondų tvarkytojai, Lietuvos Respublikos investicijų įstatyme nurodytų fondų fondų arba finansinių priemonių, kai fondų fondas nesteigiamas, (toliau – fondų fondai) valdytojai, kurie nėra viešojo sektoriaus subjektai, tvarkydami išteklių fondo, fondų fondo apskaitą, turi tokias pačias pareigas pagal šį įstatymą kaip išteklių fondų tvarkytojai, fondų fondų valdytojai, kurie yra viešojo sektoriaus subjektai. Jeigu fondų fondų valdytojos yra tarptautinės finansų institucijos, fondų fondų valdytojų pareigas pagal šį įstatymą turi viešojo sektoriaus subjektai, iš kurių asignavimų pervedami piniginiai įnašai į fondų fondą.
6. Jeigu šiame įstatyme nenustatyta kitaip, fondų fondams šio įstatymo nuostatos mutatis mutandis taikomos kaip išteklių fondams.

### 834c338491e1
Tool says: the same word twice.
Details: 
Adopted / register number of the citing law: Lietuvos Respublikos viešojo sektoriaus atskaitomybės įstatymas

---

## Lietuvos Respublikos pridėtinės vertės mokesčio įstatymas
Citing article, whole:
4^2 straipsnis. Prekių pristatymas, kad jos būtų patiektos pagal pareikalavimą
1. Laikoma, kad prekės pristatomos, kad jos būtų patiektos pagal pareikalavimą (angl. call-of stock), kai tenkinamos visos šios sąlygos:
1) apmokestinamasis asmuo (arba jo užsakymu trečioji šalis) gabena prekes į kitą valstybę narę, siekdamas atgabentas prekes toje valstybėje narėje vėliau patiekti kitam prekes įsigyjančiam apmokestinamajam asmeniui, kuris turi teisę perimti tų prekių nuosavybę (toliau šiame straipsnyje – įsigyjantis apmokestinamasis asmuo), pagal galiojantį tarp šių abiejų apmokestinamųjų asmenų sudarytą sandorį;
2) šios dalies 1 punkte nurodytas prekes išgabenantis apmokestinamasis asmuo nėra įsikūręs (t. y. jo buveinė (jeigu tai ne fizinis asmuo) arba nuolatinė gyvenamoji vieta (jeigu tai fizinis asmuo) nėra toje valstybėje narėje arba toje valstybėje narėje neturi padalinio) valstybėje narėje, į kurią prekės atgabenamos;
3) įsigyjantis apmokestinamasis asmuo, kuriam ketinama tiekti prekes, įregistruotas PVM mokėtoju valstybėje narėje, į kurią atgabenamos prekės, o jo tapatybė ir PVM mokėtojo kodas, kurį jam priskyrė ta valstybė narė, į kurią atgabenamos prekės, žinomi šios dalies 2 punkte nurodytam apmokestinamajam asmeniui tuo momentu, kai prasideda prekių išgabenimas;
4) šios dalies 2 punkte nurodytas apmokestinamasis asmuo prekių išgabenimą užregistruoja šio Įstatymo 78 straipsnio 5^1 dalyje numatytame arba kitos valstybės narės nustatytame atitinkamame žurnale, o įsigyjančio apmokestinamojo asmens tapatybę ir valstybės narės, į kurią atgabenamos prekės, jam suteiktą PVM mokėtojo kodą nurodo prekių tiekimo ir (arba) paslaugų teikimo į kitas valstybes nares ataskaitoje, nurodytoje šio Įstatymo 88^1 straipsnio 1^1 dalyje, arba kitos valstybės narės nustatytoje atitinkamoje ataskaitoje;
5) šios dalies 2 punkte nurodytas apmokestinamasis asmuo prekes įsigyjančiam apmokestinamajam asmeniui patiekia ne vėliau kaip per 12 mėnesių nuo prekių atgabenimo į kitą valstybę narę.
>>> 2. Laikoma, kad prekės pristatomos, kad jos būtų patiektos pagal pareikalavimą, ir tuo atveju, kai per 12 mėnesių nuo prekių atgabenimo į kitą valstybę narę šio straipsnio 1 dalies 3 punkte nurodytą asmenį pakeičia kitas apmokestinamasis asmuo ir tokį keitimą šio straipsnio 1 dalies 2 punkte nurodytas apmokestinamasis asmuo užregistruoja šio Įstatymo [[78 straipsnio 5^1 dalyje]] numatytame arba kitos valstybės narės nustatytame atitinkamame žurnale, ir tenkinamos kitos šio straipsnio 1 dalyje nustatytos sąlygos.
3. Laikoma, kad prekių pristatymas, kad jos būtų patiektos pagal pareikalavimą, nebeatitinka šio straipsnio 1 ar 2 dalyje nustatytų sąlygų tuo atveju, jeigu prekės sunaikinamos arba prarandamos (įskaitant praradimą dėl vagystės).

### 1bad222ca259
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 4^2 str. 2 d. siunčia į 78 str. 5^1 d., o 78 str. 5^1 d. ( pridėtinės vertės mokesčio įstatymas) siunčia atgal į 4^2 str.
Reference: „78 straipsnio 5^1 dalyje“ at 4^2 str. 2 d.
The other provision (78 str. 5^1 d.): Apmokestinamieji asmenys, iš šalies teritorijos išgabenantys prekes, skirtas pristatyti, kad jos būtų patiektos pagal pareikalavimą, kaip nustatyta šio Įstatymo 4^2 straipsnyje, ir apmokestinamieji asmenys, šalies teritorijoje įsigyjantys prekes, skirtas pristatyti, kad jos būtų patiektos pagal pareikalavimą, kaip nustatyta šio Įstatymo 4^2 straipsnyje, privalo pildyti tų prekių žurnalą.
Adopted / register number of the citing law: Lietuvos Respublikos pridėtinės vertės mokesčio įstatymas

---

## Lietuvos bankas 2018-06-20 nutarimas Nr. 03-115: Dėl Finansų maklerių atestavimo tvarkos aprašo patvirtinimo
Citing article, whole:
>>> Egzaminatorius savo tinklalapyje taip pat skelbia informaciją apie asmenis, iki 2018 m. birželio 14 d. kvalifikacinį egzaminą išlaikiusius priežiūros institucijose.

### x703772a332c
Tool says: a time limit has passed.
Details: terminas 2018-06-14 ankstesnis už priėmimo datą 2018-06-20 | limit: 2018-06-14, adopted: 2018-06-20
Adopted / register number of the citing law: Lietuvos bankas 2018-06-20 nutarimas Nr. 03-115: Dėl Finansų maklerių atestavimo tvarkos aprašo patvirtinimo

---

## Lietuvos Respublikos 2011 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas
Citing article, whole:
4 straipsnis. Specialiosios tikslinės dotacijos valstybinėms (valstybės perduotoms savivaldybėms) funkcijoms atlikti ir mokinio krepšeliui finansuoti naudojimas
1. Savivaldybės 5 procentus mokinio krepšeliui skirtų lėšų, o Vyriausybės patvirtintoje metodikoje nustatytais atvejais – 6 procentus mokinio krepšeliui skirtų lėšų savo nustatyta tvarka naudoja Vyriausybės patvirtintoje metodikoje nustatytoms mokymo reikmėms.
2. Savivaldybės atsiskaito:
1) atitinkamoms valstybines (valstybės perduotas savivaldybėms) funkcijas kuruojančioms institucijoms už jų kuruojamų funkcijų atlikimą pagal šių institucijų patvirtintus atsiskaitymo tvarkos aprašus;
>>> 2) Švietimo ir mokslo ministerijai už mokinio krepšelio funkcijos atlikimą pagal šios ministerijos patvirtintą atsiskaitymo tvarkos aprašą.

### b8233de61837
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos švietimo ir mokslo ministerija“, kuri paskutinį teisės aktą registre priėmė 2018-12-27
Register: „Lietuvos Respublikos švietimo ir mokslo ministerija“ adopted 5483 acts, the first 1994-08-26, the last 2018-12-27.
Adopted / register number of the citing law: Lietuvos Respublikos 2011 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas

---

## Lietuvos Respublikos 2012 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas
Citing article, long: the part in question whole, the rest shortened:
13 straipsnis. Vyriausybės ir kitų institucijų teisės vykdant biudžetą
1. Suteikti Vyriausybei arba jos įgaliotai institucijai teisę:
1) paskirstyti tradicinių Lietuvos bažnyčių ir religinių organizacijų vadovybėms lėšas, numatytas Finansų ministerijos asignavimuose tradicinių Lietuvos religinių bendruo […]
2) paskirstyti pagal asignavimų valdytojus ir investicijų projektus (investicijų projektų įgyvendinimo programas) Valstybės investicijų 2012–2014 metų programoje numatyta […]
3) perskirstyti Europos Sąjungos ir kitos tarptautinės finansinės paramos programoms (priemonėms), projektams ir subsidijų schemoms numatytas Europos Sąjungos ir kitos ta […]
4) paskirstyti Privatizavimo fondo lėšų dalį, Seimo patvirtintą Vyriausybės patvirtintoms programoms įgyvendinti, Privatizavimo komisijos ir valstybės įmonės Valstybės tu […]
5) paskirstyti savivaldybėms, valstybės institucijoms ir įstaigoms Finansų ministerijos asignavimuose numatytas lėšas piliečių nuosavybės teisėms į išlikusius gyvenamuosi […]
6) paskirstyti Europos Sąjungos ir kitos finansinės paramos programų ir projektų įgyvendinimo užtikrinimo programai skirtus asignavimus pagal valstybės biudžeto asignavim […]
7) perskirstyti valstybės biudžeto asignavimus tarp asignavimų valdytojų, jų programų ir investavimo sričių pagal priimtus teisės aktus dėl biudžetinių įstaigų pertvarkym […]
8) perskirstyti Teisėjų tarybos teikimu ne dažniau kaip kartą per ketvirtį valstybės biudžeto asignavimus, numatytus šio įstatymo 3 priedėlyje, tarp teismų, atsižvelgus į […]
9) paskirstyti Lietuvos Respublikos socialinės apsaugos ir darbo ministerijos asignavimuose numatytas socialinį darbą dirbančių darbuotojų darbo užmokesčiui padidinti lėš […]
2. Suteikti valstybės institucijoms ir įstaigoms, nurodytoms šio įstatymo 4 priedėlyje, teisę:
1) paskirstyti tarp savivaldybių per 3 darbo dienas nuo šio įstatymo įsigaliojimo dienos šio įstatymo 4 priedėlyje numatytas specialiąsias tikslines dotacijas valstybinėm […]
2) perskirstyti specialiąsias tikslines dotacijas valstybinėms (valstybės perduotoms savivaldybėms) funkcijoms atlikti ir mokinio krepšeliui finansuoti tarp savivaldybių  […]
3) paskirstyti tarp savivaldybių ir tarp investicijų projektų per 3 darbo dienas nuo šio įstatymo įsigaliojimo dienos šio įstatymo 4 priedėlyje numatytas specialiąsias ti […]
4) perskirstyti specialiąsias tikslines dotacijas Valstybės investicijų 2012–2014 metų programoje numatytoms kapitalo investicijoms finansuoti tarp savivaldybių ir tarp i […]
5) Mokinio krepšelio lėšų apskaičiavimo ir paskirstymo metodikoje nustatyta tvarka sustabdyti specialiosios tikslinės dotacijos mokinio krepšeliui finansuoti pervedimą šv […]
3. Suteikti Finansų ministerijai teisę:
1) skolintis valstybės vardu esant poreikiui ir laikantis Vyriausybės grynojo skolinių įsipareigojimų pokyčio limito su valstybės skola susijusioms išlaidoms apmokėti, su […]
2) leisti įmokėtų biudžetinių įstaigų pajamų, valstybės biudžeto pajamų iš mokesčių dalies ir kitų lėšų, įstatymais ir kitais teisės aktais skiriamų programoms finansuoti […]
3) paimti į valstybės biudžetą iš savivaldybių biudžetų priklausančias pervesti, bet į valstybės biudžetą nepervestas bendrosios dotacijos kompensacijas;
4) panaudoti valstybės biudžeto apyvartos ir skolintas lėšas nenumatytoms įmokoms į Europos Sąjungos biudžetą;
5) papildyti apyvartos lėšas 2011 metais nepanaudotais valstybės biudžeto asignavimais, 2011 metų valstybės biudžeto viršplaninėmis pajamomis ir jas panaudoti (išskyrus E […]
6) kompensuoti nustatyta tvarka Lietuvos Respublikos atstovų kelionių į Europos Sąjungos Tarybos darbo organų susitikimus išlaidas iš šiam tikslui Finansų ministerijos as […]
>>> 4. Suteikti Švietimo ir mokslo ministerijai teisę:
>>> 1) paskirstyti pagal aukštąsias mokyklas Švietimo ir mokslo ministerijos asignavimuose numatytas lėšas, skirtas studentų, 2012 metais priimamų studijuoti pagal pirmosios pakopos, vientisųjų, antrosios pakopos ir laipsnio nesuteikiančių studijų programas, ir tiksliniu būdu valstybės finansuojamų studijų programų studentų studijų ir kitoms išlaidoms;
>>> 2) teikti dotacijas užsienio subjektams užsienyje gyvenančių lietuvių, jų bendruomenių ir organizacijų švietimo, kultūros ir kitai veiklai finansuoti iš Švietimo ir mokslo ministerijos asignavimuose numatytų lėšų.
5. Suteikti asignavimų valdytojams teisę, suderinus su Finansų ministerija, Europos Sąjungos finansinės paramos ir kitos tarptautinės finansinės paramos lėšų viršplanines […]
6. Suteikti Lietuvos Respublikos krašto apsaugos ministerijai teisę:
1) naudoti, suderinus su Finansų ministerija, paliekamus 3 mėnesių išlaidų dydžio pereinamuosius 2011 metų lėšų likučius, esančius tarptautinių operacijų karinio vieneto, […]
2) naudoti, suderinus su Finansų ministerija, 2011 metais planuotas, bet nepanaudotas valstybės biudžeto asignavimų sumas pagal su užsienio tiekėjais sudarytas sutartis d […]
7. Suteikti Lietuvos Respublikos aplinkos ministerijai (toliau – Aplinkos ministerija) teisę įgalioti Lietuvos Respublikos aplinkos ministerijos Aplinkos projektų valdymo […]
8. Suteikti Lietuvos Respublikos susisiekimo ministerijai (toliau – Susisiekimo ministerija) teisę:
1) įgalioti Transporto investicijų direkciją vykdyti lėšų susigrąžinimą įgyvendinant asignavimų valdytojo programas, kuriose numatytos lėšos 2000–2006 metų Sanglaudos fon […]
2) įgalioti Informacinės visuomenės plėtros komitetą prie Susisiekimo ministerijos priimti sprendimus dėl projektų finansavimo, vykdyti lėšų mokėjimą ir susigrąžinimą įgy […]

### f1b3ca866447
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos švietimo ir mokslo ministerija“, kuri paskutinį teisės aktą registre priėmė 2018-12-27
Register: „Lietuvos Respublikos švietimo ir mokslo ministerija“ adopted 5483 acts, the first 1994-08-26, the last 2018-12-27.
Adopted / register number of the citing law: Lietuvos Respublikos 2012 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas

### 80f1270ed75e
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos švietimo ir mokslo ministerija“, kuri paskutinį teisės aktą registre priėmė 2018-12-27
Register: „Lietuvos Respublikos švietimo ir mokslo ministerija“ adopted 5483 acts, the first 1994-08-26, the last 2018-12-27.
Adopted / register number of the citing law: Lietuvos Respublikos 2012 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas

### 0896fef41300
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos švietimo ir mokslo ministerija“, kuri paskutinį teisės aktą registre priėmė 2018-12-27
Register: „Lietuvos Respublikos švietimo ir mokslo ministerija“ adopted 5483 acts, the first 1994-08-26, the last 2018-12-27.
Adopted / register number of the citing law: Lietuvos Respublikos 2012 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas
