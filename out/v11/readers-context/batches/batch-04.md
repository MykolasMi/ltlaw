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

## Lietuvos Respublikos koncesijų įstatymas
Citing article, whole:
22 straipsnis. Interesų konfliktas suteikiančiojoje institucijoje
1. Suteikiančiosios institucijos koncesijose kylantiems interesų konfliktams priskiriami atvejai, kai suteikiančiosios institucijos ar įgaliotosios institucijos darbuotojai, iniciatoriai, Komisijos nariai ar ekspertai, dalyvaujantys koncesijos suteikimo procese ar galintys daryti įtaką jos rezultatams, turi tiesioginį ar netiesioginį finansinį, ekonominį ar kitokio pobūdžio asmeninį suinteresuotumą, galintį neigiamai paveikti koncesijos suteikimo proceso metu rengiamų, svarstomų ir (ar) priimamų sprendimų nešališkumą ir nepriklausomumą.
2. Suteikiančioji institucija, siekdama užkirsti kelią koncesijose kylantiems interesų konfliktams, turi:
1) reikalauti, kad kiekvienas šio straipsnio 1 dalyje nurodytas asmuo koncesijos suteikimo procese dalyvautų ar su koncesija susijusius sprendimus priimtų tik prieš tai pasirašęs konfidencialumo pasižadėjimą, Viešųjų ir privačių interesų derinimo įstatymo nustatyta tvarka deklaravęs privačius interesus, o asmenys, kuriems neprivaloma deklaruoti privačius interesus, – pasirašę Viešųjų pirkimų tarnybos kartu su Vyriausiąja tarnybinės etikos komisija nustatytos formos nešališkumo deklaraciją. Suteikiančiosios institucijos ar įgaliotosios institucijos darbuotojai, iniciatoriai, Komisijos nariai ar ekspertai, dalyvaujantys koncesijos suteikimo procese ar galintys daryti įtaką jos rezultatams, patekę į interesų konflikto situaciją, privalo nusišalinti nuo su atitinkama koncesija susijusių sprendimų rengimo, svarstymo ir priėmimo;
>>> 2) pateikti šio įstatymo 67 straipsnio 1 dalies 1 punkte nurodytoje ataskaitoje Viešųjų ir privačių interesų derinimo įstatymo [[4 straipsnio 3 dalies 8 punkte]] nurodytų asmenų vardus, pavardes.
3. Gavusi pagrįstos informacijos apie tai, kad šio straipsnio 1 dalyje nurodytas asmuo gali būti patekęs į interesų konflikto situaciją ir nenusišalino nuo su atitinkama koncesija susijusių sprendimų rengimo, svarstymo ir (ar) priėmimo, suteikiančioji institucija ar jos įgaliota institucija sustabdo nurodyto asmens dalyvavimą rengiant, svarstant ir (ar) priimant su atitinkama koncesija susijusius sprendimus ir atlieka to asmens su koncesija susijusios veiklos patikrinimą. Suteikiančioji institucija ar jos įgaliota institucija, nustačiusi, kad šio straipsnio 1 dalyje nurodytas asmuo pateko į interesų konflikto situaciją, pašalina jį iš su atitinkama koncesija susijusių sprendimų rengimo, svarstymo ir (ar) priėmimo ir įvertina, ar dėl nustatyto interesų konflikto neatsirado šio įstatymo 26 straipsnio 4 dalies 2 punkte nurodytas dalyvio pašalinimo pagrindas.

Cited law (Lietuvos Respublikos viešųjų ir privačių interesų derinimo įstatymas), 4 straipsnis today:
4 straipsnis. Privačių interesų deklaracija
1. Privatūs interesai deklaruojami Vyriausiajai tarnybinės etikos komisijai (toliau – VTEK) arba kitiems šio įstatymo 5 straipsnyje nurodytiems subjektams pateikiant privačių interesų deklaraciją (toliau – deklaracija). Už deklaracijoje pateiktų duomenų tikrumą atsako deklaruojantis asmuo.
2. Valstybės ir savivaldybių institucijų ir įstaigų, kitų viešojo sektoriaus subjektų ir šio įstatymo 2 straipsnio 5 dalyje nurodytų juridinių asmenų, kuriuose dirba deklaruojantys asmenys, (toliau visi kartu – institucijos ir įstaigos) vadovai ar jų įgalioti asmenys informuoja į pareigas renkamus, priimamus ir skiriamus asmenis ir asmenis, kuriems privaloma deklaruoti privačius interesus kitais pagrindais (deklaruojančio asmens statusą turintis asmuo), apie pareigą pateikti deklaraciją. Deklaruojantis asmuo apie šią pareigą informuojamas priėmimo, skyrimo į pareigas ar deklaruojančio asmens statuso įgijimo metu.
3. Šio įstatymo nuostatos dėl privačių interesų deklaravimo ir šio įstatymo 11 ir 13 straipsniai taip pat taikomi:
1) politinių partijų pirmininkams ir pirmininkų pavaduotojams;
2) valstybės politikų visuomeniniams konsultantams, padėjėjams, patarėjams;
3) Lietuvos Respublikos Seimo komitetų patvirtintiems ekspertams;
4) ministerijų kolegijų nariams;
5) biudžetinių įstaigų stebėtojų tarybų nariams;
6) akcinių bendrovių ir uždarųjų akcinių bendrovių, kurių akcijos, suteikiančios daugiau kaip 1/2 balsų visuotiniame akcininkų susirinkime, nuosavybės teise priklauso valstybei ar savivaldybei (savivaldybėms), šių bendrovių patronuojamųjų (dukterinių) akcinių bendrovių ar uždarųjų akcinių bendrovių stebėtojų tarybų, valdybų nariams, struktūrinių padalinių vadovams ir jų pavaduotojams;
7) valstybės ar savivaldybių įmonių valdybų nariams;
8) viešųjų įstaigų, kurių savininkė ar dalininkė yra valstybė ar savivaldybė, valdybų ar kitų kolegialių valdymo organų nariams;
9) Privalomojo sveikatos draudimo tarybos nariams, Privalomojo sveikatos draudimo tarybos visuomeniniams patarėjams, Nacionalinės sveikatos tarybos nariams, gydytojams, odontologams ir farmacijos specialistams, dirbantiems asmens sveikatos priežiūros ar vaistinės veiklos licenciją turinčiose biudžetinėse ir viešosiose įstaigose, kurių savininkė yra valstybė ar savivaldybė, valstybės ir savivaldybių įmonėse ir įmonėse, kurių valstybei ar savivaldybei nuosavybės teise priklausančių akcijų suteikiami balsai visuotiniame akcininkų susirinkime ar turimos juridinio asmens dalyvio teisės kitų teisinių formų juridiniuose asmenyse leidžia daryti lemiamą įtaką šių juridinių asmenų veiklai;
10) perkančiosios organizacijos ar perkančiojo subjekto (toliau kartu – perkantysis subjektas) vadovams, perkančiojo subjekto pirkimų komisijų nariams, perkančiojo subjekto vadovo paskirtiems atlikti supaprastintus pirkimus asmenims, perkančiojo subjekto atliekamų pirkimų procedūrose dalyvaujantiems ekspertams, viešojo pirkimo, pirkimo, atliekamo vandentvarkos, energetikos, transporto ar pašto paslaugų srities perkančiojo subjekto, koncesijos iniciatoriams (toliau – pirkimo iniciatorius);
11) institucijos ar įstaigos sprendimu sudarytų ar valstybės pareigūnų paskirtų nuolatinių komisijų ir tarybų, turinčių viešojo administravimo įgaliojimus ir priimančių privalomo pobūdžio sprendimus nepavaldiems asmenims, nariams;
12) aukštųjų mokyklų, kurių bent vienas iš steigėjų yra valstybė ar savivaldybė, valdymo organų nariams;
13) kitiems viešojo sektoriaus subjektų darbuotojams, kurių pareigų sąrašą tvirtina institucijos ar įstaigos vadovas, suderinęs su VTEK. Į šį sąrašą gali būti įtraukiamos pareigos, kurioms priskirtos funkcijos yra susijusios su valstybės ar savivaldybių biudžetų ir valstybės pinigų fondų lėšų valdymu, valstybės ir savivaldybių turto valdymu, naudojimu ir disponavimu juo, administracinių sprendimų rengimu bei priėmimu ar viešųjų paslaugų teikimu.

OLDER EDITION (2020-07-11) of the cited article:
4 straipsnis. Privačių interesų deklaracija
1. Privatūs interesai deklaruojami Vyriausiajai tarnybinės etikos komisijai (toliau – VTEK) arba kitiems šio įstatymo 5 straipsnyje nurodytiems subjektams pateikiant priv […]
2. Valstybės ir savivaldybių institucijų ir įstaigų, kitų viešojo sektoriaus subjektų ir šio įstatymo 2 straipsnio 5 dalyje nurodytų juridinių asmenų, kuriuose dirba dekl […]
3. Šio įstatymo nuostatos dėl privačių interesų deklaravimo ir šio įstatymo 11 ir 13 straipsniai taip pat taikomi:
1) politinių partijų pirmininkams ir pirmininkų pavaduotojams;
2) valstybės politikų visuomeniniams konsultantams, padėjėjams, patarėjams;
3) Lietuvos Respublikos Seimo komitetų patvirtintiems ekspertams;
4) ministerijų kolegijų nariams;
5) akcinių bendrovių ir uždarųjų akcinių bendrovių, kurių akcijos, suteikiančios daugiau kaip 1/2 balsų visuotiniame akcininkų susirinkime, nuosavybės teise priklauso valstybei ar savivaldybei (savivaldybėms), šių bendrovių patronuojamųjų (dukterinių) akcinių bendrovių ar uždarųjų akcinių bendrovių stebėtojų tarybų, valdybų nariams, struktūrinių padalinių vadovams ir jų pavaduotojams;
6) valstybės ar savivaldybių įmonių valdybų nariams;
7) Privalomojo sveikatos draudimo tarybos nariams, Privalomojo sveikatos draudimo tarybos visuomeniniams patarėjams, Nacionalinės sveikatos tarybos nariams, gydytojams, odontologams ir farmacijos specialistams, dirbantiems asmens sveikatos priežiūros ar vaistinės veiklos licenciją turinčiose biudžetinėse ir viešosiose įstaigose, kurių savininkė yra valstybė ar savivaldybė, valstybės ir savivaldybių įmonėse ir įmonėse, kurių valstybei ar savivaldybei nuosavybės teise priklausančių akcijų suteikiami balsai visuotiniame akcininkų susirinkime ar turimos juridinio asmens dalyvio teisės kitų teisinių formų juridiniuose asmenyse leidžia daryti lemiamą įtaką šių juridinių asmenų veiklai;
8) perkančiosios organizacijos ar perkančiojo subjekto (toliau kartu – perkantysis subjektas) vadovams, perkančiojo subjekto pirkimų komisijų nariams, perkančiojo subjekto vadovo paskirtiems atlikti supaprastintus pirkimus asmenims, perkančiojo subjekto atliekamų pirkimų procedūrose dalyvaujantiems ekspertams, viešojo pirkimo, pirkimo, atliekamo vandentvarkos, energetikos, transporto ar pašto paslaugų srities perkančiojo subjekto, koncesijos iniciatoriams (toliau – pirkimo iniciatorius);
9) institucijos ar įstaigos sprendimu sudarytų ar valstybės pareigūnų paskirtų nuolatinių komisijų ir tarybų, turinčių viešojo administravimo įgaliojimus ir priimančių privalomo pobūdžio sprendimus nepavaldiems asmenims, nariams;
10) aukštųjų mokyklų, kurių bent vienas iš steigėjų yra valstybė ar savivaldybė, valdymo organų nariams;
11) kitiems viešojo sektoriaus subjektų darbuotojams, kurių pareigų sąrašą tvirtina institucijos ar įstaigos vadovas, suderinęs su VTEK. Į šį sąrašą gali būti įtraukiamos pareigos, kurioms priskirtos funkcijos yra susijusios su valstybės ar savivaldybių biudžetų ir valstybės pinigų fondų lėšų valdymu, valstybės ir savivaldybių turto valdymu, naudojimu ir disponavimu juo, administracinių sprendimų rengimu bei priėmimu ar viešųjų paslaugų teikimu.

### 08533da0cb30
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „4 straipsnio 3 dalies 8 punkte“ veda į  viešųjų ir privačių interesų derinimo įstatymas 4 str. 3 d. 8 p., bet tekstas, kuris ten buvo 2020-07-11 redakcijoje, dabar yra 4 str. 3 d. 10 p.
Reference: „4 straipsnio 3 dalies 8 punkte“ at 22 str. 2 d. 2 p.

---

## Lietuvos Respublikos reglamentuojamų profesinių kvalifikacijų pripažinimo įstatymas
Citing article, long: the part in question whole, the rest shortened:
21 straipsnis. Įgytos teisės
1. Lietuvos Respublikos kompetentingos institucijos, nepažeisdamos specifinių atitinkamų profesijų įgytų teisių, kai valstybių narių formalios kvalifikacijos įrodymai, su […]
2. Šio straipsnio 1 dalyje nurodytais atvejais privaloma kartu su formalios kvalifikacijos įrodymu pateikti pažymėjimą apie profesinę patirtį, patvirtinantį, kad jo turėt […]
3. Šio straipsnio 1 ir 2 dalių nuostatos taikomos formalios kvalifikacijos įrodymui, suteikiančiam galimybę užsiimti pagrindinio rengimo medicinos gydytojo ir gydytojo sp […]
1) pagrindinio rengimo medicinos gydytojo, bendrosios praktikos slaugytojo, pagrindinio rengimo gydytojo odontologo, gydytojo odontologo specialisto, veterinarijos gydyto […]
2) gydytojo specialisto rengimas, prasidėjęs iki 1992 m. balandžio 3 d.
4. Šio straipsnio 1 dalyje nurodytas formalios kvalifikacijos įrodymas suteikia jo turėtojui teisę užsiimti profesine veikla visoje Vokietijos teritorijoje tokiomis pačio […]
5. Kad valstybių narių piliečiai Lietuvos Respublikoje galėtų užsiimti pagrindinio rengimo medicinos gydytojo, gydytojo specialisto, bendrosios praktikos slaugytojo, vete […]
6. Lietuvos Respublikos kompetentinga institucija pripažįsta valstybių narių piliečių formalios kvalifikacijos buvusioje Sovietų Socialistinių Respublikų Sąjungoje išduot […]
1) Estijoje – iki 1991 m. rugpjūčio 20 d.;
2) Latvijoje – iki 1991 m. rugpjūčio 21 d.;
3) Lietuvoje – iki 1990 m. kovo 11 d.
7. Kad valstybių narių piliečiai Lietuvos Respublikoje galėtų užsiimti pagrindinio rengimo medicinos gydytojo, gydytojo specialisto, bendrosios praktikos slaugytojo, gydy […]
>>> 8. Buvusios Sovietų Socialistinių Respublikų Sąjungos išduotų veterinarijos gydytojų formalios kvalifikacijos įrodymų atveju arba kai šie specialistai Estijoje pradėti rengti iki 1991 m. rugpjūčio 20 d., kartu su formalios kvalifikacijos įrodymu turi būti pateikiamas Estijos kompetentingų institucijų išduotas pažymėjimas apie profesinę patirtį, nurodantis, kad tokie asmenys faktiškai ir teisėtai užsiėmė atitinkama veikla jos teritorijoje ne trumpiau kaip penkerius metus iš eilės per septynerius metus iki pažymėjimo išdavimo.
>>> 9. Kad valstybių narių piliečiai Lietuvos Respublikoje galėtų užsiimti pagrindinio rengimo medicinos gydytojo, gydytojo specialisto, bendrosios praktikos slaugytojo, gydytojo odontologo, gydytojo odontologo specialisto, veterinarijos gydytojo, akušerio profesinėmis veiklomis, vaistininko profesine veikla, nurodyta šio įstatymo 43 straipsnio 2 dalyje, ir architekto profesine veikla, nurodyta šio įstatymo 46 straipsnyje, Lietuvos Respublikos kompetentinga institucija pripažįsta valstybių narių piliečių formalios kvalifikacijos įrodymą, suteikiantį galimybę užsiimti pagrindinio rengimo medicinos gydytojo ir gydytojo specialisto, bendrosios praktikos slaugytojo, gydytojo odontologo, gydytojo odontologo specialisto, veterinarijos gydytojo, akušerio, vaistininko ir architekto profesine veikla, išduotą buvusioje Jugoslavijoje, arba jeigu šie specialistai pradėti rengti Slovėnijoje iki 1991 m. birželio 25 d. ar Kroatijoje iki 1991 m. spalio 8 d., kai šių valstybių narių kompetentingos institucijos patvirtina, kad toks formalios kvalifikacijos įrodymas jų teritorijoje turi tokią pačią teisinę galią kaip ir jų išduodamas formalios kvalifikacijos įrodymas, o dėl architektų – kaip šio įstatymo 4 priedo 4 punkte toms valstybėms narėms nurodytas formalios kvalifikacijos įrodymas.
10. Šio straipsnio 5, 7, 9 dalyse nurodytas formalios kvalifikacijos įrodymas turi būti pateikiamas kartu su tų pačių kompetentingų institucijų išduotu pažymėjimu, nuroda […]
11. Lietuvos Respublikos kompetentinga institucija valstybės narės piliečiams, kurių medicinos gydytojo, bendrosios praktikos slaugytojo, gydytojo odontologo, veterinarij […]
12. Šio straipsnio 11 dalyje minimas pažymėjimas turi nurodyti, kad formalios kvalifikacijos įrodymas patvirtina sėkmingai baigtą rengimą, atitinkamai pagal šio įstatymo  […]
13. Lietuvos Respublikos kompetentinga institucija nepripažįsta Bulgarijos felčerių (фелдшер) profesinės kvalifikacijos, įgytos iki 1999 m. gruodžio 31 d. Bulgarijoje, ir […]
14. Asmenims, vykstantiems į kitas valstybes nares ir siekiantiems dirbti pagal reglamentuojamą profesiją, pripažįstamą remiantis būtiniausių rengimo reikalavimų derinimu […]
ANTRASIS SKIRSNIS
MEDICINOS GYDYTOJAI

### x68d8fa4ff72
Tool says: a time limit had passed before the law was adopted.
Details: terminas 1991-08-20 ankstesnis už priėmimo datą 2008-04-03 | limit: 1991-08-20, adopted: 2008-04-03

### x0b23f259b35
Tool says: a time limit had passed before the law was adopted.
Details: terminas 1991-10-08 ankstesnis už priėmimo datą 2008-04-03 | limit: 1991-10-08, adopted: 2008-04-03

---

## Lietuvos Respublikos valstybinio socialinio draudimo įstatymas
Citing article, long: the part in question whole, the rest shortened:
41 straipsnis. Fondo administravimo įstaigų sprendimų ir veiksmų (neveikimo) apskundimas
1. Draudėjai, apdraustieji asmenys ir kiti suinteresuoti asmenys (toliau šiame straipsnyje – suinteresuoti asmenys) turi teisę apskųsti Fondo valdybos teritorinių skyrių  […]
2. Skundai Fondo valdybai dėl Fondo valdybos teritorinių skyrių sprendimų ir veiksmų (neveikimo), įskaitant Fondo valdybos teritorinių skyrių automatizuotus veiksmus ir ( […]
3. Šio straipsnio 2 dalyje nustatytais terminais pateiktas skundas Fondo valdyboje turi būti išnagrinėtas ir sprendimas dėl jo turi būti priimtas ne vėliau kaip per 20 da […]
4. Fondo valdyba, išnagrinėjusi skundą, gali jį patenkinti visą ar iš dalies, taip pat skundą atmesti. Fondo valdybos išankstinio ginčų nagrinėjimo ne teismo tvarka priim […]
5. Fondo valdybos sprendimai ir veiksmai (neveikimas), įskaitant Fondo valdybos automatizuotus veiksmus ir (ar) automatizuotus administracinius sprendimus, (išskyrus spre […]
5^1. Į šio straipsnio 2 ir 5 dalyse nurodytus terminus skundams dėl automatizuotų Fondo valdybos teritorinių skyrių ar Fondo valdybos sprendimų paduoti neįskaitomi laikot […]
6. Draudėjų skundai dėl tikrinant papildomai priskaičiuotų socialinio draudimo įmokų sumų, paskirtų baudų ir dėl kitų Valstybinės mokesčių inspekcijos pareigūnų veiksmų n […]
7. Ginčus dėl pensijų socialinio draudimo stažo, draudžiamųjų ir joms prilyginamų pajamų nagrinėja teismas.
8. Fondo administravimo įstaigos atleidžiamos nuo žyminio mokesčio mokėjimo visais atvejais, kai jos vykdo įstatymų ir kitų teisės aktų joms priskirtas funkcijas.
LIETUVOS RESPUBLIKOS
AUKŠČIAUSIOSIOS TARYBOS
PIRMININKAS V.LANDSBERGIS
Vilnius, 1991 m. gegužės 21 d.
Nr. I-1336
Pakeitimai:
1.
Lietuvos Respublikos Aukščiausioji Taryba-Atkuriamasis Seimas, Įstatymas
DĖL LIETUVOS RESPUBLIKOS VALSTYBINIO SOCIALINIO DRAUDIMO ĮSTATYMO 25 STRAIPSNIO PAKEITIMO
2.
Lietuvos Respublikos Seimas, Įstatymas
DĖL LIETUVOS RESPUBLIKOS VALSTYBINIO SOCIALINIO DRAUDIMO ĮSTATYMO PAPILDYMO
3.
Lietuvos Respublikos Seimas, Įstatymas
DĖL LIETUVOS RESPUBLIKOS VALSTYBINIO SOCIALINIO DRAUDIMO ĮSTATYMO PAKEITIMO
Šis įstatymas įsigalioja nuo 1995 metų sausio 1 dienos.
4.
Lietuvos Respublikos Seimas, Įstatymas
DĖL LIETUVOS RESPUBLIKOS VALSTYBINIO SOCIALINIO DRAUDIMO ĮSTATYMO PAKEITIMO IR PAPILDYMO
5.
Lietuvos Respublikos Seimas, Įstatymas
DĖL LIETUVOS RESPUBLIKOS VALSTYBINIO SOCIALINIO DRAUDIMO ĮSTATYMO PAKEITIMO
6.
Lietuvos Respublikos Seimas, Įstatymas
DĖL LIETUVOS RESPUBLIKOS VALSTYBINIO SOCIALINIO DRAUDIMO ĮSTATYMO PAPILDYMO IR PAKEITIMO
7.
Lietuvos Respublikos Seimas, Įstatymas
DĖL LIETUVOS RESPUBLIKOS VALSTYBINIO SOCIALINIO DRAUDIMO ĮSTATYMO PAKEITIMO IR PAPILDYMO
8.
Lietuvos Respublikos Seimas, Įstatymas
LIETUVOS RESPUBLIKOS VALSTYBINIO SOCIALINIO DRAUDIMO ĮSTATYMO 37^(1) IR 38 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
9.
Lietuvos Respublikos Seimas, Įstatymas
LIETUVOS RESPUBLIKOS VALSTYBINIO SOCIALINIO DRAUDIMO ĮSTATYMO 3, 27, 37^(1) STRAIPSNIŲ PAKEITIMO IR 23, 24, 25 STRAIPSNIŲ PRIPAŽINIMO NETEKUSIAIS GALIOS ĮSTATYMAS
Šis įstatymas įsigalioja nuo 1997 m. sausio 1 d.
10.
Lietuvos Respublikos Seimas, Įstatymas
LIETUVOS RESPUBLIKOS VALSTYBINIO SOCIALINIO DRAUDIMO ĮSTATYMO 45 STRAIPSNIO PAKEITIMO IR PAPILDYMO ĮSTATYMAS
11.
Lietuvos Respublikos Seimas, Įstatymas
LIETUVOS RESPUBLIKOS VALSTYBINIO SOCIALINIO DRAUDIMO ĮSTATYMO 4, 38 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO ĮSTATYMAS
12.
Lietuvos Respublikos Seimas, Įstatymas
LIETUVOS RESPUBLIKOS VALSTYBINIO SOCIALINIO DRAUDIMO ĮSTATYMO 37^(1) STRAIPSNIO PAKEITIMO IR PAPILDYMO ĮSTATYMAS
13.
Lietuvos Respublikos Seimas, Įstatymas
LIETUVOS RESPUBLIKOS VALSTYBINIO SOCIALINIO DRAUDIMO ĮSTATYMO 41 STRAIPSNIO PAPILDYMO ĮSTATYMAS
14.
Lietuvos Respublikos Seimas, Įstatymas
LIETUVOS RESPUBLIKOS VALSTYBINIO SOCIALINIO DRAUDIMO ĮSTATYMO 34 STRAIPSNIO PAPILDYMO ĮSTATYMAS
15.
Lietuvos Respublikos Seimas, Įstatymas
LIETUVOS RESPUBLIKOS VALSTYBINIO SOCIALINIO DRAUDIMO ĮSTATYMO 4, 6, 22, 28, 29, 30, 36, 38, 42, 45 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO BEI PAPILDYMO 38^(1) STRAIPSNIU ĮSTAT […]
16.
Lietuvos Respublikos Seimas, Įstatymas
LIETUVOS RESPUBLIKOS VALSTYBINIO SOCIALINIO DRAUDIMO ĮSTATYMO 2, 3, 4, 7, 26, 28, 30, 31, 32, 34, 35, 36, 38, 39, 40, 41, 42 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO 28^(1) STRA […]
Įsigaliojus šiam įstatymui, ūkininkai atleidžiami nuo nesumokėtų valstybinio socialinio draudimo įmokų, delspinigių ir baudų mokėjimo už laikotarpį nuo 1995 m. sausio 1 d […]
17.
Lietuvos Respublikos Seimas, Įstatymas
LIETUVOS RESPUBLIKOS VALSTYBINIO SOCIALINIO DRAUDIMO ĮSTATYMO 34 STRAIPSNIO PAPILDYMO IR PAKEITIMO ĮSTATYMAS
Šis įstatymas įsigalioja nuo 1999 m. lapkričio 1 d.
18.
Lietuvos Respublikos Seimas, Įstatymas
LIETUVOS RESPUBLIKOS VALSTYBINIO SOCIALINIO DRAUDIMO ĮSTATYMO 45 STRAIPSNIO PAKEITIMO ĮSTATYMAS
19.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIO SOCIALINIO DRAUDIMO ĮSTATYMO 4, 7, 17, 26, 34, 35, 44 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO ĮSTATYMAS
20.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIO SOCIALINIO DRAUDIMO ĮSTATYMO 3 STRAIPSNIO PAKEITIMO IR 20, 21 STRAIPSNIŲ PRIPAŽINIMO NETEKUSIAIS GALIOS ĮSTATYMAS
Šis įstatymas neteko galios nuo 2001 m. sausio 1 d.:
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIO SOCIALINIO DRAUDIMO ĮSTATYMO 3 STRAIPSNIO PAKEITIMO IR 20, 21 STRAIPSNIŲ PRIPAŽINIMO NETEKUSIAIS GALIOS ĮSTATYMO PANAIKINIMO IR VALSTYBINIO SOCIALINIO DRAUDIM […]
Šis įstatymas įsigalioja nuo 2001 m. sausio 1 d.
21.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIO SOCIALINIO DRAUDIMO ĮSTATYMO 41 STRAIPSNIO PAKEITIMO ĮSTATYMAS
22.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIO SOCIALINIO DRAUDIMO ĮSTATYMO 34 STRAIPSNIO PAKEITIMO IR PAPILDYMO ĮSTATYMAS
23.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIO SOCIALINIO DRAUDIMO ĮSTATYMO 3 STRAIPSNIO PAKEITIMO IR 26, 27 STRAIPSNIŲ PRIPAŽINIMO NETEKUSIAIS GALIOS ĮSTATYMAS
Šis įstatymas įsigalioja nuo 2001 m. sausio 1 d.
24.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIO SOCIALINIO DRAUDIMO ĮSTATYMO 3 STRAIPSNIO PAKEITIMO IR 20, 21 STRAIPSNIŲ PRIPAŽINIMO NETEKUSIAIS GALIOS ĮSTATYMO PANAIKINIMO IR VALSTYBINIO SOCIALINIO DRAUDIM […]
Šis įstatymas įsigalioja nuo 2001 m. sausio 1 d.
25.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIO SOCIALINIO DRAUDIMO ĮSTATYMO 2, 4, 34, 36, 37(1), 38 STRAIPSNIŲ, IV SKYRIAUS PAVADINIMO PAKEITIMO IR 28, 28(1), 29, 30, 31, 32, 33, 35 STRAIPSNIŲ PRIPAŽINIMO  […]
1. Ūkininkų bei jų ūkių narių socialinio draudimo nuo 2000 m. sausio 1 d. iki 2001 m. kovo 1 d. stažas skaičiuojamas pagal į Valstybinio socialinio draudimo fondo biudžet […]
2. Į ūkininkų ūkių registrą nepersiregistravę ūkininkai atleidžiami nuo nesumokėtų valstybinio socialinio draudimo įmokų, delspinigių ir baudų mokėjimo už laikotarpį nuo  […]
3. Individualių (personalinių) įmonių savininkai, ūkininkai bei patentus įsigiję asmenys, sukakę senatvės pensijos amžių ir gaunantys šalpos (socialinę) pensiją, atleidži […]
26.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIO SOCIALINIO DRAUDIMO ĮSTATYMO 4, 34, 36, 46 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO ĮSTATYMAS
Įstatymas įsigalioja nuo 2002 m. sausio 1 d.
27.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIO SOCIALINIO DRAUDIMO ĮSTATYMO 1, 2, 34, 36, 37(1), 38, 42, 43, 44, 45, 46 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO ĮSTATYMAS
Šio įstatymo įsigaliojimas pakeistas Įstatymu Nr. IX-1229:
Šis Įstatymas, išskyrus 12 straipsnį ir šio straipsnio 2 dalyje numatytą išlygą, įsigalioja nuo 2004 m. sausio 1 d. Valstybinio socialinio draudimo įstatymo 44 straipsnio […]
Šis įstatymas neteko galios nuo 2004 m. sausio 1 d. Tai nusako įstatymas Nr. IX-1831
Pakeitimai:
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIO SOCIALINIO DRAUDIMO ĮSTATYMO 1, 2, 34, 36, 37(1), 38, 42, 43, 44, 45, 46 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO ĮSTATYMO 11, 12, 13 STRAIPSNIŲ PAKEITIMO IR PAPILDY […]
Šis įstatymas neteko galios nuo 2004 m. sausio 1 d. Tai nusako įstatymas Nr. IX-1831.
28.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIO SOCIALINIO DRAUDIMO ĮSTATYMO 42 STRAIPSNIO PAPILDYMO ĮSTATYMAS
29.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIO SOCIALINIO DRAUDIMO ĮSTATYMO 34 STRAIPSNIO PAKEITIMO IR PAPILDYMO ĮSTATYMAS
Valstybinio socialinio draudimo įstatymo 34 straipsnyje nustatyta tvarka taikoma mokant valstybinio socialinio draudimo įmokas nuo pajamų, gautų nuo 2002 m. sausio 1 d.
30.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIO SOCIALINIO DRAUDIMO ĮSTATYMO 42 STRAIPSNIO PAKEITIMO ĮSTATYMAS
31.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIO SOCIALINIO DRAUDIMO ĮSTATYMO 4 STRAIPSNIO PAKEITIMO ĮSTATYMAS
Šis Įstatymas, išskyrus 1 straipsnio 5 dalies nuostatas dėl Valstybinio socialinio draudimo įstatymo 4 straipsnio 1 dalies 12 punkto pakeitimo, įsigalioja nuo 2003 m. sau […]
Šio Įstatymo 1 straipsnio 5 dalies nuostatos dėl Valstybinio socialinio draudimo įstatymo 4 straipsnio 1 dalies 12 punkto pakeitimo įsigalioja nuo 2004 m. sausio 1 d.
32.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO, VALSTYBINIO SOCIALINIO DRAUDIMO ĮSTATYMO, LIGOS IR MOTINYSTĖS SOCIALINIO DRAUDIMO ĮSTATYMO, NELAIMINGŲ ATSITIKIMŲ DARBE  […]
Šis Įstatymas įsigalioja nuo 2003 m. sausio 1 d.
33.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIO SOCIALINIO DRAUDIMO ĮSTATYMO 37(1) STRAIPSNIO PAKEITIMO ĮSTATYMAS
34.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO IR VALSTYBINIO SOCIALINIO DRAUDIMO ĮSTATYMO PAKEITIMO ĮSTATYMAS
Šis Įstatymas įsigalioja nuo 2003 m. spalio 1 d.
35.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIO SOCIALINIO DRAUDIMO ĮSTATYMO IR VALSTYBINIO SOCIALINIO DRAUDIMO FONDO BIUDŽETO SANDAROS ĮSTATYMO PAKEITIMO ĮSTATYMAS
Šis Įstatymas įsigalioja nuo 2004 m. sausio 1 d.
36.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIO SOCIALINIO DRAUDIMO ĮSTATYMO 1, 2, 34, 36, 38, 44, 45, 46 STRAIPSNIŲ PAKEITIMO IR ĮSTATYMO PAPILDYMO 33 STRAIPSNIU ĮSTATYMAS
Šis Įstatymas, išskyrus 10 straipsnį, įsigalioja nuo 2004 m. sausio 1 d.
Iki šio Įstatymo įsigaliojimo pradėti ginčai su draudėjais dėl Valstybinio socialinio draudimo fondo valdybos ir jos teritorinių skyrių priimtų sprendimų, susijusių su va […]
37.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIO SOCIALINIO DRAUDIMO ĮSTATYMO PAKEITIMO ĮSTATYMAS
Nauja įstatymo redakcija
Šis įstatymas, išskyrus 3 straipsnį, įsigalioja nuo 2005 m. sausio 1 d.
38.
Lietuvos Respublikos Seimas, Įstatymas
LIGOS IR MOTINYSTĖS SOCIALINIO DRAUDIMO ĮSTATYMO, NELAIMINGŲ ATSITIKIMŲ DARBE IR PROFESINIŲ LIGŲ SOCIALINIO DRAUDIMO ĮSTATYMO, ŽALOS ATLYGINIMO DĖL NELAIMINGŲ ATSITIKIMŲ  […]
Šis įstatymas įsigalioja nuo 2005 m. liepos 1 d.
39.
Lietuvos Respublikos Seimas, Įstatymas
DIPLOMATINĖS TARNYBOS ĮSTATYMO, VALSTYBINIO SOCIALINIO DRAUDIMO ĮSTATYMO, VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO IR NEDARBO SOCIALINIO DRAUDIMO ĮSTATYMO PAKEITI […]
Šis įstatymas įsigalioja nuo 2006 m. sausio 1 d.
40.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIO SOCIALINIO DRAUDIMO ĮSTATYMO IR SVEIKATOS DRAUDIMO ĮSTATYMO PAKEITIMO ĮSTATYMAS
41.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIO SOCIALINIO DRAUDIMO ĮSTATYMO, NELAIMINGŲ ATSITIKIMŲ DARBE IR PROFESINIŲ LIGŲ SOCIALINIO DRAUDIMO ĮSTATYMO PAKEITIMO ĮSTATYMAS
Šis įstatymas įsigalioja nuo 2006 m. sausio 1 d.
42.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIO SOCIALINIO DRAUDIMO ĮSTATYMO, VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO IR NEDARBO SOCIALINIO DRAUDIMO ĮSTATYMO PAKEITIMO ĮSTATYMAS
Šis įstatymas įsigalioja nuo 2006 m. birželio 1 d.
43.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIO SOCIALINIO DRAUDIMO ĮSTATYMO 3, 4, 5, 6, 9 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO ĮSTATYMAS
Šio įstatymo 3 straipsnio 2 punkto bei 6 straipsnio 1 dalies pakeitimas įsigalioja nuo 2006 m. liepos 1 d. Šio įstatymo 4 straipsnio 2 ir 4 dalių papildymas ir pakeitimas […]
Šio įstatymo pakeitimas:
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIO SOCIALINIO DRAUDIMO ĮSTATYMO 3, 4, 5, 6, 9 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO ĮSTATYMO 2, 3, 5 STRAIPSNIŲ PRIPAŽINIMO NEGALIOJANČIAIS IR 6 STRAIPSNIO PAKEITIMO […]
44.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIO SOCIALINIO DRAUDIMO ĮSTATYMO 8 STRAIPSNIO PAPILDYMO ĮSTATYMAS
Šis įstatymas įsigalioja nuo 2007 m. liepos 1 d.
45.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIO SOCIALINIO DRAUDIMO ĮSTATYMO 2, 4, 5, 6, 7, 8, 9, 10, 12, 13, 16, 17, 21, 29, 31, 36, 37 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO ĮSTATYMAS
Šis įstatymas įsigalioja 2008 m. sausio 1 d.
46.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIO SOCIALINIO DRAUDIMO ĮSTATYMO 4 IR 7 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
47.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIO SOCIALINIO DRAUDIMO ĮSTATYMO 4, 5 IR 9 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Šis įstatymas įsigalioja 2009 m. sausio 1 d.
Šio įstatymo pakeitimai:
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIO SOCIALINIO DRAUDIMO ĮSTATYMO 4, 5 IR 9 STRAIPSNIŲ PAKEITIMO ĮSTATYMO 3 STRAIPSNIO PRIPAŽINIMO NETEKUSIU GALIOS ĮSTATYMAS
48.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIO SOCIALINIO DRAUDIMO ĮSTATYMO 2, 3, 4, 5, 7, 8, 9, 29, 31 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO ĮSTATYMAS
Šis įstatymas įsigalioja 2009 m. sausio 1 d.
Šio įstatymo baigiamosios nuostatos pakeistos:
48.1.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIO SOCIALINIO DRAUDIMO ĮSTATYMO 2, 3, 4, 5, 7, 8, 9, 29, 31 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO ĮSTATYMO 10 STRAIPSNIO PAKEITIMO ĮSTATYMAS
Šio įstatymo nuostatos taikomos nuo 2009 m. sausio 1 d.
48.2.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIO SOCIALINIO DRAUDIMO ĮSTATYMO 2, 3, 4, 5, 7, 8, 9, 29, 31 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO ĮSTATYMO 10 STRAIPSNIO PAKEITIMO ĮSTATYMAS
48.3.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIO SOCIALINIO DRAUDIMO ĮSTATYMO 2, 3, 4, 5, 7, 8, 9, 29, 31 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO ĮSTATYMO 10 STRAIPSNIO PAKEITIMO ĮSTATYMAS
Šis įstatymas įsigalioja 2010 m. sausio 1 d.
48.4.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIO SOCIALINIO DRAUDIMO ĮSTATYMO 2, 3, 4, 5, 7, 8, 9, 29, 31 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO ĮSTATYMO 10 STRAIPSNIO PAKEITIMO ĮSTATYMAS
49.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIO SOCIALINIO DRAUDIMO ĮSTATYMO 2, 4, 6, 7, 8, 9 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO ĮSTATYMAS
Šio įstatymo nuostatos taikomos nuo 2009 m. sausio 1 d.
50.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIO SOCIALINIO DRAUDIMO ĮSTATYMO 22 IR 33 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Šio įstatymo 1 straipsnis įsigalioja 2009 m. rugpjūčio 1 d.
Šio įstatymo 2 straipsnio 2 dalis įsigalioja 2013 m. sausio 1 d. ir galioja iki 2014 m. gruodžio 31 d.
Šio įstatymo 2 straipsnio 1 dalis įsigalioja 2015 m. sausio 1 d.
Šis įstatymas ir jo galiojimo keistas:
50.1.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIO SOCIALINIO DRAUDIMO ĮSTATYMO 22 IR 33 STRAIPSNIŲ PAKEITIMO ĮSTATYMO 2 STRAIPSNIO PAKEITIMO ĮSTATYMAS
50.2.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIO SOCIALINIO DRAUDIMO ĮSTATYMO 22 IR 33 STRAIPSNIŲ PAKEITIMO ĮSTATYMO 2 IR 3 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO ĮSTATYMAS
50.3.
Lietuvos Respublikos Seimas, Įstatymas
LIETUVOS RESPUBLIKOS VALSTYBINIO SOCIALINIO DRAUDIMO ĮSTATYMO 22 IR 33 STRAIPSNIŲ PAKEITIMO ĮSTATYMO 3 STRAIPSNIO PAKEITIMO ĮSTATYMAS
51.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIO SOCIALINIO DRAUDIMO ĮSTATYMO 2, 4, 7, 8, 9 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO ĮSTATYMAS
Šio įstatymo 2, 3, 4, 5 straipsniai įsigalioja 2010 m. sausio 1 d. ir taikomi apskaičiuojant ir mokant valstybinio socialinio draudimo įmokas už 2010 ir vėlesnius metus.
Šio įstatymo 1 straipsnis taikomas apskaičiuojant ir mokant valstybinio socialinio draudimo įmokas už 2009 ir vėlesnius metus.
Šio įstatymo pakeitimas:
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIO SOCIALINIO DRAUDIMO ĮSTATYMO 2, 4, 7, 8, 9 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO ĮSTATYMO 2, 3, 5 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO ĮSTATYMAS
52.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIO SOCIALINIO DRAUDIMO ĮSTATYMO 16 STRAIPSNIO PAKEITIMO ĮSTATYMAS
Šis įstatymas įsigalioja 2010 m. sausio 1 d.
53.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIO SOCIALINIO DRAUDIMO ĮSTATYMO 2, 4, 8, 9, 10, 16 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO ĮSTATYMAS
Šis įstatymas, išskyrus 8 straipsnį, įsigalioja 2010 m. sausio 1 d. ir taikomas apskaičiuojant ir mokant valstybinio socialinio draudimo įmokas už 2010 ir vėlesnius metus […]
54.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIO SOCIALINIO DRAUDIMO ĮSTATYMO 19, 25, 27, 28, 29 IR 30 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
55.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIO SOCIALINIO DRAUDIMO ĮSTATYMO 2, 4, 7 IR 9 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
>>> Šio įstatymo 1 straipsnio 1 dalis, 2 straipsnio 1 dalis, 3 straipsnio 3 dalis įsigalioja 2010-07-01; 1 straipsnio 2 dalis įsigalioja 2011-01-01; 2 straipsnio 2 dalis dalis įsigalioja 2010-07-01 ir galioja iki 2011-12-31; 4 straipsnio 2 dalis įsigalioja 2012-01-01.
Pastaba: Motinystės, tėvystės ir motinystės (tėvystės) socialinio draudimo pašalpos, paskirtos ir mokėtos iki 2010 m. liepos 1 d., neperskaičiuojamos.
Įstatymas ir jo įsigaliojimas keistas:
55.1.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIO SOCIALINIO DRAUDIMO ĮSTATYMO 2, 4, 7 IR 9 STRAIPSNIŲ PAKEITIMO ĮSTATYMO 1, 4 IR 5 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Šio įstatymo 3 straipsnis įsigalioja 2011 m. sausio 1 d.
55.2.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIO SOCIALINIO DRAUDIMO ĮSTATYMO 2, 4, 7 IR 9 STRAIPSNIŲ PAKEITIMO ĮSTATYMO 2, 3 IR 5 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Šis įstatymas įsigalioja 2012 m. sausio 1 d.
56.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIO SOCIALINIO DRAUDIMO ĮSTATYMO 27 IR 29 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Šis įstatymas, išskyrus 4 straipsnį, įsigalioja 2011 m. sausio 1 d.
57.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIO SOCIALINIO DRAUDIMO ĮSTATYMO 4, 5, 7, 8 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO ĮSTATYMAS
Šio įstatymo 2 straipsnio 1 dalis, 4 straipsnio 1 dalis įsigalioja 2010 m. rugpjūčio 1 d. ir galioja iki 2012 m. liepos 31 d.
Šio įstatymo 2 straipsnio 2 dalis, 4 straipsnio 2 dalis įsigalioja 2012 m. rugpjūčio 1 d.
Šio įstatymo 1 straipsnio 3 dalis ir 3 straipsnis įsigalioja 2010 m. rugpjūčio 1 d.
Pagal šį įstatymą pagal darbo sutartį įsidarbinusiais pirmą kartą asmenimis laikomi tie asmenys, kurie, įsigaliojus šio įstatymo 1 straipsnio 1 daliai, 2 straipsnio 1 dal […]
Įstatymas ir jo įsigaliojimas keistas:
57.1.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIO SOCIALINIO DRAUDIMO ĮSTATYMO 4, 5, 7, 8 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO ĮSTATYMO 1 IR 5 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Įstatymas įsigalioja 2012 m. sausio 1 d.
58.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIO SOCIALINIO DRAUDIMO ĮSTATYMO 5, 7 IR 9 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Šis įstatymas, išskyrus 5 straipsnį, įsigalioja 2011 m. sausio 1 d.
59.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIO SOCIALINIO DRAUDIMO ĮSTATYMO 2, 7, 8, 9 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO ĮSTATYMAS
Šis įstatymas įsigalioja 2011 m. sausio 1 d.
60.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIO SOCIALINIO DRAUDIMO ĮSTATYMO 12, 13 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO ĮSTATYMAS
Šis įstatymas, išskyrus šio straipsnio 2 dalį, įsigalioja 2011 m. vasario 1 d.
61.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIO SOCIALINIO DRAUDIMO ĮSTATYMO 4 STRAIPSNIO PAKEITIMO ĮSTATYMAS
Šis įstatymas įsigalioja 2011 m. rugsėjo 1 d.
62.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIO SOCIALINIO DRAUDIMO ĮSTATYMO 4, 7, 8, 16, 19 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO ĮSTATYMAS
Šis įstatymas, išskyrus šio įstatymo 1 straipsnio 2 dalį ir 7 straipsnį, įsigalioja 2012 m. sausio 1 d.
Šio įstatymo 1 straipsnio 1 dalis galioja iki 2012 m. liepos 31 d.
Šio įstatymo 1 straipsnio 2 dalis įsigalioja 2012 m. rugpjūčio 1 d.
Šio įstatymo 2 straipsnio 2 dalis galioja iki 2013 m. gruodžio 31 d.
Šio įstatymo 2 straipsnio 3 dalis įsigalioja 2015 m. sausio 1 d.
Šis įstatymas keistas:
62.1.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIO SOCIALINIO DRAUDIMO ĮSTATYMO 4, 7, 8, 16, 19 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO ĮSTATYMO 2 STRAIPSNIO PAKEITIMO ĮSTATYMAS
62.2.
Lietuvos Respublikos Seimas, Įstatymas
LIETUVOS RESPUBLIKOS VALSTYBINIO SOCIALINIO DRAUDIMO ĮSTATYMO 4, 7, 8, 16, 19 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO ĮSTATYMO 6 STRAIPSNIO PAKEITIMO ĮSTATYMAS
63.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIO SOCIALINIO DRAUDIMO ĮSTATYMO 36 STRAIPSNIO PAKEITIMO IR PAPILDYMO ĮSTATYMAS
Šis įstatymas įsigalioja 2012 m. liepos 1 d.
64.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIO SOCIALINIO DRAUDIMO ĮSTATYMO 2, 4, 7 IR 9 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Šis įstatymas, išskyrus šio straipsnio 3 dalį, įsigalioja 2012 m. rugsėjo 1 d.
Šio įstatymo 3 straipsnio 1 dalis galioja iki 2014 m. gruodžio 31 d.
Pakeitimai:
64.1.
Lietuvos Respublikos Seimas, Įstatymas
LIETUVOS RESPUBLIKOS VALSTYBINIO SOCIALINIO DRAUDIMO ĮSTATYMO 2, 4, 7 IR 9 STRAIPSNIŲ PAKEITIMO ĮSTATYMO 5 STRAIPSNIO PAKEITIMO ĮSTATYMAS
65.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIO SOCIALINIO DRAUDIMO ĮSTATYMO 2, 3, 4, 5, 16, 17, 21, 22, 25, 26, 27, 29, 31, 36 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO ĮSTATYMAS
Šis įstatymas, išskyrus 8 straipsnio 1 dalį ir šio straipsnio 4 dalį, įsigalioja 2013 m. sausio 1 d.
Šio įstatymo 8 straipsnio 1 dalis įsigalioja 2015 m. sausio 1 d.
Šio įstatymo 8 straipsnio 2 dalis galioja iki 2014 m. gruodžio 31 d.
Pakeitimai:
65.1.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIO SOCIALINIO DRAUDIMO ĮSTATYMO 2, 3, 4, 5, 16, 17, 21, 22, 25, 26, 27, 29, 31, 36 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO ĮSTATYMO 8 IR 15 STRAIPSNIŲ PAKEITIMO IR PAP […]
65.2.
Lietuvos Respublikos Seimas, Įstatymas
LIETUVOS RESPUBLIKOS VALSTYBINIO SOCIALINIO DRAUDIMO ĮSTATYMO 2, 3, 4, 5, 16, 17, 21, 22, 25, 26, 27, 29, 31, 36 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO ĮSTATYMO 15 STRAIPSNIO  […]
66.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIO SOCIALINIO DRAUDIMO ĮSTATYMO 4 STRAIPSNIO PAKEITIMO ĮSTATYMAS
Šis įstatymas įsigalioja 2013-01-01.
67.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIO SOCIALINIO DRAUDIMO ĮSTATYMO 12 IR 37 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Šis įstatymas įsigalioja 2013 m. sausio 1 d.
68.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBINIO SOCIALINIO DRAUDIMO ĮSTATYMO 19, 29, 31 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO ĮSTATYMAS
Šis įstatymas, išskyrus šio straipsnio 2 dalį, įsigalioja 2013 m. rugsėjo 1 d.
69.
Lietuvos Respublikos Seimas, Įstatymas
LIETUVOS RESPUBLIKOS VALSTYBINIO SOCIALINIO DRAUDIMO ĮSTATYMO 29 STRAIPSNIO PAKEITIMO ĮSTATYMAS
70.
Lietuvos Respublikos Seimas, Įstatymas
LIETUVOS RESPUBLIKOS VALSTYBINIO SOCIALINIO DRAUDIMO ĮSTATYMO NR. I-1336 29 STRAIPSNIO PAKEITIMO ĮSTATYMAS
Šis įstatymas įsigalioja 2014 m. spalio 1 d.
71.
Lietuvos Respublikos Seimas, Įstatymas
LIETUVOS RESPUBLIKOS VALSTYBINIO SOCIALINIO DRAUDIMO ĮSTATYMO NR. I-1336 4 STRAIPSNIO PAKEITIMO ĮSTATYMAS
Šis įstatymas, išskyrus šio straipsnio 3 dalį, įsigalioja 2014 m. rugsėjo 1 d.
Šio įstatymo nuostatos taikomos sudarant valstybinio savanoriškojo socialinio draudimo sutartis po šio įstatymo įsigaliojimo.
72.
Lietuvos Respublikos Seimas, Įstatymas
LIETUVOS RESPUBLIKOS VALSTYBINIO SOCIALINIO DRAUDIMO ĮSTATYMO NR. I-1336 4, 5 IR 9 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Šis įstatymas, išskyrus šio straipsnio 2 dalį, įsigalioja 2015 m. sausio 1 d.
Pakeitimai:
1.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos valstybinio socialinio draudimo įstatymo Nr. I-1336 2 ir 27 straipsnių pakeitimo įstatymas
2.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos valstybinio socialinio draudimo įstatymo Nr. I-1336 4, 5, 9, 29 ir 31 straipsnių pakeitimo įstatymas
3.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos valstybinio socialinio draudimo įstatymo 4, 7, 8, 16, 19 straipsnių pakeitimo ir papildymo įstatymo Nr. XI-1792 2 straipsnio pakeitimo įstatymas
4.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos valstybinio socialinio draudimo įstatymo Nr. I-1336 17, 21 ir 36 straipsnių pakeitimo įstatymas
5.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos valstybinio socialinio draudimo įstatymo Nr. I-1336 4 straipsnio pakeitimo įstatymas
6.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos valstybinio socialinio draudimo įstatymo Nr. I-1336 4, 31 ir 36 straipsnių pakeitimo įstatymas
7.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos valstybinio socialinio draudimo įstatymo Nr. I-1336 4, 31 ir 36 straipsnių pakeitimo įstatymo Nr. XII-1990 1 straipsnio pakeitimo įstatymas
8.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos valstybinio socialinio draudimo įstatymo Nr. I-1336 7 ir 8 straipsnių pakeitimo įstatymas
9.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos valstybinio socialinio draudimo įstatymo Nr. I-1336 4, 31 ir 36 straipsnių pakeitimo įstatymo Nr. XII-1990 4 straipsnio pakeitimo įstatymas
10.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos valstybinio socialinio draudimo įstatymo Nr. I-1336 pakeitimo įstatymas
11.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos valstybinio socialinio draudimo įstatymo Nr. I-1336 pakeitimo įstatymo Nr. XII-2508 1 ir 2 straipsnių pakeitimo įstatymas
12.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos valstybinio socialinio draudimo įstatymo Nr. I-1336 pakeitimo įstatymo Nr. XII-2508 1 ir 2 straipsnių pakeitimo įstatymo Nr. XIII-139 6 ir 12 straips […]
13.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos valstybinio socialinio draudimo įstatymo Nr. I-1336 4, 10 ir 11 straipsnių pakeitimo įstatymas
14.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos valstybinio socialinio draudimo įstatymo Nr. I-1336 2, 3, 8, 10, 11, 12, 13, 19, 25, 35 ir 40 straipsnių pakeitimo įstatymas
15.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos valstybinio socialinio draudimo įstatymo Nr. I-1336 15 straipsnio pakeitimo įstatymas
16.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos valstybinio socialinio draudimo įstatymo Nr. I-1336 32 ir 41 straipsnių pakeitimo įstatymas
17.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos valstybinio socialinio draudimo įstatymo Nr. I-1336 4 straipsnio pakeitimo įstatymas
18.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos valstybinio socialinio draudimo įstatymo Nr. I-1336 6 straipsnio pakeitimo įstatymas
19.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos valstybinio socialinio draudimo įstatymo Nr. I-1336 6, 27 ir 37 straipsnių pakeitimo įstatymas
20.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos valstybinio socialinio draudimo įstatymo Nr. I-1336 2, 4, 7, 8, 10, 23, 25 ir 32 straipsnių pakeitimo įstatymas
21.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos valstybinio socialinio draudimo įstatymo Nr. I-1336 4 ir 6 straipsnių pakeitimo įstatymas
22.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos valstybinio socialinio draudimo įstatymo Nr. I-1336 10, 15, 16, 32 ir 34 straipsnių pakeitimo ir Įstatymo papildymo 34-1 straipsniu įstatymas
23.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos valstybinio socialinio draudimo įstatymo Nr. I-1336 2, 3, 8, 10, 11, 12, 13, 19, 25, 35 ir 40 straipsnių pakeitimo įstatymo Nr. XIII-823 5 straipsnio […]
24.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos valstybinio socialinio draudimo įstatymo Nr. I-1336 4 straipsnio pakeitimo įstatymas
25.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos valstybinio socialinio draudimo įstatymo Nr. I-1336 6 straipsnio pakeitimo įstatymas
26.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos valstybinio socialinio draudimo įstatymo Nr. I-1336 4, 23, 32, 34-1 straipsnių pakeitimo ir Įstatymo papildymo 19-1 straipsniu įstatymas
27.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos valstybinio socialinio draudimo įstatymo Nr. I-1336 27 ir 32 straipsnių pakeitimo įstatymas
28.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos valstybinio socialinio draudimo įstatymo Nr. I-1336 2 straipsnio pakeitimo įstatymas
29.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos valstybinio socialinio draudimo įstatymo Nr. I-1336 4 straipsnio pakeitimo įstatymas
30.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos valstybinio socialinio draudimo įstatymo Nr. I-1336 4 straipsnio pakeitimo įstatymas
31.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos valstybinio socialinio draudimo įstatymo Nr. I-1336 19-1 straipsnio pakeitimo įstatymas
32.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos valstybinio socialinio draudimo įstatymo Nr. I-1336 12 ir 19 straipsnių pakeitimo įstatymas
33.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos valstybinio socialinio draudimo įstatymo Nr. I-1336 6, 10, 11, 12, 14, 15, 16, 19, 19-1, 21, 29, 30, 32, 36, 40 ir 41 straipsnių pakeitimo įstatymas
34.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos valstybinio socialinio draudimo įstatymo Nr. I-1336 12 ir 19 straipsnių pakeitimo įstatymo Nr. XIII-3011 pakeitimo įstatymas
35.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos valstybinio socialinio draudimo įstatymo Nr. I-1336 41 straipsnio pakeitimo įstatymas
36.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos valstybinio socialinio draudimo įstatymo Nr. I-1336 40 straipsnio pakeitimo įstatymas
37.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos valstybinio socialinio draudimo įstatymo Nr. I-1336 6 straipsnio pakeitimo įstatymas
38.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos valstybinio socialinio draudimo įstatymo Nr. I-1336 2, 4, 8, 9, 10, 11, 12, 14, 19, 19-1, 21, 23, 32, 33, 34, 34-1, 35 straipsnių pakeitimo ir Įstaty […]
39.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos valstybinio socialinio draudimo įstatymo Nr. I-1336 papildymo 15-1 straipsniu įstatymas
40.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos valstybinio socialinio draudimo įstatymo Nr. I-1336 31 ir 33 straipsnių pakeitimo įstatymas
41.
Lietuvos Respublikos Konstitucinis Teismas, Nutarimas
Nr. KT62-N6/2022, 2022-05-19, paskelbta TAR 2022-05-19, i. k. 2022-10567
Dėl Lietuvos Respublikos valstybinio socialinio draudimo įstatymo 19 straipsnio 2 dalies nuostatos atitikties Lietuvos Respublikos Konstitucijai
42.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos valstybinio socialinio draudimo įstatymo Nr. I-1336 6 ir 11 straipsnių pakeitimo įstatymas
43.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos valstybinio socialinio draudimo įstatymo Nr. I-1336 6 ir 12 straipsnių pakeitimo įstatymas
44.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos valstybinio socialinio draudimo įstatymo Nr. I-1336 15-1 ir 36 straipsnių pakeitimo įstatymas
45.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos valstybinio socialinio draudimo įstatymo Nr. I-1336 6 straipsnio pakeitimo įstatymas
46.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos valstybinio socialinio draudimo įstatymo Nr. I-1336 2, 12 ir 19 straipsnių pakeitimo įstatymas
47.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos valstybinio socialinio draudimo įstatymo Nr. I-1336 6 ir 11 straipsnių pakeitimo įstatymas
48.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos valstybinio socialinio draudimo įstatymo Nr. I-1336 2 straipsnio pakeitimo įstatymas
49.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos valstybinio socialinio draudimo įstatymo Nr. I-1336 11 straipsnio pakeitimo įstatymas
50.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos valstybinio socialinio draudimo įstatymo Nr. I-1336 2, 6, 8, 10, 12, 19, 22, 23 ir 34 straipsnių pakeitimo įstatymas
51.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos valstybinio socialinio draudimo įstatymo Nr. I-1336 4, 6, 10, 11, 14, 32, 34, 34-1 ir 40 straipsnių pakeitimo įstatymas
52.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos valstybinio socialinio draudimo įstatymo Nr. I-1336 6 straipsnio pakeitimo įstatymas
53.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos valstybinio socialinio draudimo įstatymo Nr. I-1336 12 ir 23 straipsnių pakeitimo įstatymas
54.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos valstybinio socialinio draudimo įstatymo Nr. I-1336 4 straipsnio pakeitimo įstatymas
55.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos valstybinio socialinio draudimo įstatymo Nr. I-1336 8, 12 ir 23 straipsnių pakeitimo įstatymas
56.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos valstybinio socialinio draudimo įstatymo Nr. I-1336 7, 15 ir 39 straipsnių pakeitimo įstatymas
57.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos valstybinio socialinio draudimo įstatymo Nr. I-1336 32, 41 straipsnių pakeitimo ir Įstatymo papildymo 40-1 straipsniu įstatymas
58.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos valstybinio socialinio draudimo įstatymo Nr. I-1336 7, 15 ir 39 straipsnių pakeitimo įstatymo Nr. XV-350 4 straipsnio pakeitimo įstatymas
59.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos valstybinio socialinio draudimo įstatymo Nr. I-1336 15 straipsnio pakeitimo įstatymas
60.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos valstybinio socialinio draudimo įstatymo Nr. I-1336 5, 10, 11 ir 12 straipsnių pakeitimo įstatymas
61.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos valstybinio socialinio draudimo įstatymo Nr. I-1336 11 straipsnio pakeitimo įstatymas
62.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos valstybinio socialinio draudimo įstatymo Nr. I-1336 32 straipsnio pakeitimo įstatymas
63.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos valstybinio socialinio draudimo įstatymo Nr. I-1336 12, 13, 14, 15, 15-1, 17, 32, 34, 40 straipsnių pakeitimo ir Įstatymo papildymo 12-1 straipsniu į […]
64.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos valstybinio socialinio draudimo įstatymo Nr. I-1336 15 straipsnio pakeitimo įstatymas

### x9756d648411
Tool says: the same word twice.
Details: pasikartojantis žodis ar neįmanoma data | word: dalis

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

### 4626941c2d4a
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2022-09-01: Lietuvos Respublikos savivaldybių tarybų rinkimų įstatymas
Register: the cited law is not in force since 2022-09-01.

---

## Dėl gyvenamųjų namų statybos kooperatyvų
Citing article, whole:
1 straipsnis
>>> ¶1 Gyvenamųjų namų statybos kooperatyvo narys, visiškai išmokėjęs pajų už (gyvenamąją patalpą), tampa buto (gyvenamosios patalpos) savininku ir nustoja būti kooperatyvo nariu. Atsižvelgiant į tai, Lietuvos Respublikos 1982 m. gruodžio 2 dienos įstatymu patvirtinto Lietuvos Respublikos butų kodekso (Žin., 1982, Nr. 34-377) 117 straipsnį papildyti tokia trečiąja dalimi:
¶2 „Gyvenamųjų namų statybos kooperatyvo narys, visiškai išmokėjęs pajų už butą (gyvenamąją patalpą), tampa buto (gyvenamosios patalpos) savininku ir nustoja būti kooperatyvo nariu“.

### e64f884f249c
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 1998-06-16: Lietuvos Respublikos butų kodeksas
Register: the cited law is not in force since 1998-06-16.

---

## Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo įgyvendinimo įstatymas
Citing article, whole:
7 straipsnis. Atlyginimų ir priedų mokėjimas profesinės karo tarnybos
kariams
1. Krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo 60 straipsnyje nustatytų atlyginimų ir priedų dydžius ir jų mokėjimo tvarką Vyriausybė nustato ne vėliau kaip iki 1998 m. spalio 31 d.
2. Iki Vyriausybė nustatys profesinės karo tarnybos karių atlyginimus ir priedus pagal Krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo 60 straipsnio 3, 4 ir 5 dalis, atlyginimai ir priedai profesinės karo tarnybos kariams mokami laikantis sąlygų ir tvarkos, galiojusių iki Krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo įsigaliojimo.
>>> 3. Iki Vyriausybė nustatys profesinės karo tarnybos karių atlyginimus ir priedus pagal Krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo 60 straipsnio 3, 4 ir 5 dalis, taikant Krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo 40 straipsnio, [[66 straipsnio 6 dalies]] ir 67 straipsnio normas, tarnybiniam atlyginimui prilyginamas kario darbo užmokestis, nustatytas iki Krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo įsigaliojimo, neįskaitant priedo už stažą.

Cited law (Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymas), 66 straipsnis today:
66 straipsnis. Karių socialinis draudimas
1. Kariai draudžiami Lietuvos Respublikos valstybinio socialinio draudimo įstatyme nurodytomis socialinio draudimo rūšimis. Draudimo tvarką ir sąlygas nustato atskiras socialinio draudimo rūšis reglamentuojantys teisės aktai.
2. Nelaimingų atsitikimų tarnyboje, nelaimingų atsitikimų pakeliui į tarnybą ar iš tarnybos tyrimo ir apskaitos tvarką nustato krašto apsaugos ministras.

### 9b2d96751d4e
Tool says: the cited place does not exist in the other law.
Details: „66 straipsnio 6 dalies“ → Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymas 66 str. 6 d.
Reference: „66 straipsnio 6 dalies“ at 7 str. 3 d.
