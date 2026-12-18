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
30 straipsnis. Koncesijos skelbimų, skelbimų apie koncesijos suteikimą ir skelbimų dėl koncesijos pakeitimo rengimas ir skelbimas
>>> 1. Informacija, kuri turi būti nurodyta šio įstatymo 29 straipsnio 1 dalyje nurodytuose skelbimuose, skelbimų standartinės formos, klaidų ištaisymo formos ir skelbimų reikalavimai nustatyti 2019 m. rugsėjo 11 d. Komisijos įgyvendinimo reglamente (ES) 2019/1780, kuriuo nustatomos standartinės formos, naudojamos skelbiant su viešaisiais pirkimais susijusius pranešimus, ir panaikinamas Įgyvendinimo reglamentas (EB) Nr. 2015/1986 (e. formos).
2. Sudarant tarptautinės koncesijos sutartį, koncesijos skelbimai, skelbimai apie koncesijos suteikimą ir skelbimai dėl koncesijos pakeitimo skelbiami per Europos Sąjungos leidinių biurą ir Centrinėje viešųjų pirkimų informacinėje sistemoje.
3. Sudarant supaprastintos koncesijos sutartį, koncesijos skelbimai, skelbimai apie koncesijos suteikimą ir skelbimai dėl koncesijos pakeitimo skelbiami Centrinėje viešųjų pirkimų informacinėje sistemoje.
4. Koncesijos skelbimai, skelbimai apie koncesijos suteikimą ir skelbimai dėl koncesijos pakeitimo rengiami ir teikiami elektroninėmis priemonėmis Viešųjų pirkimų tarnybos nustatyta tvarka. Visus skelbimus, kurie skelbiami Europos Sąjungos leidinių biuro ir Centrinėje viešųjų pirkimų informacinėje sistemoje, suteikiančioji institucija pateikia Viešųjų pirkimų tarnybai.
5. Viešųjų pirkimų tarnyba, gavusi suteikiančiosios institucijos pateiktus skelbimus, privalo:
1) kai sudaroma tarptautinės koncesijos sutartis, – per 3 darbo dienas nuo jų gavimo dienos Europos Komisijos nustatytu formatu išsiųsti Europos Sąjungos leidinių biurui ir po 48 valandų nuo patvirtinimo apie skelbimo gavimą Europos Sąjungos leidinių biure paskelbti juos Centrinėje viešųjų pirkimų informacinėje sistemoje. Skelbimo paskelbimo data yra laikoma Europos Sąjungos leidinių biuro suteikiančiajai institucijai atsiųstoje informacijoje nurodyta paskelbimo data;
2) kai sudaroma supaprastintos koncesijos sutartis, – per 3 darbo dienas nuo jų gavimo dienos paskelbti Centrinėje viešųjų pirkimų informacinėje sistemoje. Skelbimo paskelbimo data yra laikoma jo paskelbimo Centrinėje viešųjų pirkimų informacinėje sistemoje data.
6. Koncesijos skelbimai, skelbimai apie koncesijos suteikimą ir skelbimai dėl koncesijos pakeitimo turi būti skelbiami lietuvių kalba. Papildomai jie gali būti skelbiami ir kitomis suteikiančiosios institucijos pasirinktomis oficialiosiomis Europos Sąjungos institucijų kalbomis. Autentišku skelbimo tekstu laikomas tik suteikiančiosios institucijos parengtas skelbimų tekstas.
7. Koncesijų skelbimai, skelbimai apie koncesijos suteikimą ir skelbimai dėl koncesijos pakeitimo papildomai gali būti skelbiami suteikiančiosios institucijos interneto svetainėje, kitur internete ir (ar) leidiniuose. Kita su koncesijomis susijusi informacija, įskaitant informaciją apie galiojančius kvietimus teikti paraiškas ir pasiūlymus, planuojamas koncesijas, sudarytas koncesijos sutartis ir kitą bendrojo pobūdžio informaciją, papildomai gali būti skelbiama suteikiančiosios institucijos interneto svetainėje.
8. Kai sudaroma tarptautinės koncesijos sutartis, skelbiant koncesijų skelbimus, skelbimus apie koncesijos suteikimą ir skelbimus dėl koncesijos pakeitimo Centrinėje viešųjų pirkimų informacinėje sistemoje, suteikiančiosios institucijos interneto svetainėje, kitur internete ir (ar) leidiniuose, turi būti laikomasi šių reikalavimų:
1) prieš tai juos turi paskelbti Europos Sąjungos leidinių biuras;
2) juose turi būti nurodyta skelbimo išsiuntimo Europos Sąjungos leidinių biurui data;
3) to paties skelbimo turinys visur turi būti tapatus.
9. Sudarant supaprastintos koncesijos sutartį, koncesijos skelbimai, skelbimai apie koncesijos suteikimą ir skelbimai dėl koncesijos pakeitimo prieš skelbiant suteikiančiosios institucijos interneto svetainėje, kitur internete ir (ar) leidiniuose turi būti paskelbti Centrinėje viešųjų pirkimų informacinėje sistemoje ir to paties skelbimo turinys visur turi būti tapatus.
TREČIASIS SKIRSNIS
KONCESIJOS DOKUMENTAI IR TECHNINĖ SPECIFIKACIJA

### x47c32cda1fa
Tool says: the date of a cited EU act differs from other citations.
Details: cituojamo akto data ar numeris nesutampa | cited: 2019-09-11, key: ['EU', 'reglament', '2019/1780'], issuer: ir skelbimų reikalavimai nustatyti, dates: {'2019-09-23': 5, '2019-09-11': 2}

---

## Lietuvos Respublikos euro įvedimo Lietuvos Respublikoje įstatymas
Citing article, whole:
7 straipsnis. Litų (eurų) perskaičiavimas į eurus (litus) ir apvalinimas
1. Perskaičiuojant litus į eurus ir eurus į litus, taikomos Reglamento 4 ir 5 straipsniuose nustatytos perskaičiavimo ir apvalinimo taisyklės.
2. Kai pinigų sumos litais perskaičiuojamos į eurus ar pinigų sumos eurais perskaičiuojamos į litus, išskyrus šiame straipsnyje numatytas išimtis, taikomas perskaičiavimo kursas ir apvalinimas atliekamas pagal matematines skaičių apvalinimo taisykles: jeigu po paskutinio skaitmens, iki kurio apvalinama, skaitmuo yra 5 arba didesnis negu 5, prie paskutinio skaitmens yra pridedamas vienetas, jeigu skaitmuo po paskutinio skaitmens, iki kurio apvalinama, yra mažesnis negu 5, paskutinis skaitmuo lieka nepakitęs.
3. Tais atvejais, kai dokumentai, kurių pagrindu turi būti atliekami mokėjimai, mokėjimą atliekančiam asmeniui yra pateikti anksčiau negu šio įstatymo penktajame skirsnyje nurodyti terminai, kurių metu kainos ir mokėtinos sumos nurodomos tiek litais, tiek eurais, šioje dalyje nurodytus litų perskaičiavimo į eurus veiksmus atlieka mokėjimą atliekantis asmuo.
>>> 4. Lietuvos Respublikos administracinių teisės pažeidimų kodekso, Lietuvos Respublikos administracinių bylų teisenos įstatymo ir kitų įstatymų nustatyta tvarka paskirtos piniginės baudos ar nustatytos piniginės prievolės po litų perskaičiavimo į eurus apvalinamos vieno euro tikslumu visais atvejais paliekant perskaičiuotą skaičių eurais nepakitusį.
5. Tarifai, įkainiai, komisiniai užmokesčiai ir kiti litais (eurais) išreikšti dydžiai, kuriuos reikia perskaičiuoti į eurus (litus), perskaičiuojami ir išreiškiami eurais (litais) tiek pat skaitmenų po kablelio tikslumu, kaip jie buvo išreikšti litais (eurais). Valstybės ir savivaldybių institucijos teisės aktų nustatyta tvarka ar šalys – tarpusavio susitarimu gali taikyti tikslesnius išraiškos būdus. Apvalinama iki 2 skaitmenų po kablelio tik apskaičiavus galutinę pinigų sumą.
6. Perskaičiuojant prekių (paslaugų) vieneto kainą, vertė eurais nurodoma tokiu pačiu skaičiumi skaitmenų po kablelio kaip vieneto kaina litais.
7. Skaitmeninės reikšmės apvalinimui teisės aktuose taikomos šio straipsnio, šio įstatymo 31 ir 32 straipsnių nuostatos.

### abeaec385809
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2017-01-01: Lietuvos Respublikos administracinių teisės pažeidimų kodeksas
Register: the cited law is not in force since 2017-01-01.

---

## Lietuvos Respublikos pelno mokesčio įstatymas
Citing article, long: the part in question whole, the rest shortened:
18 straipsnis. Ilgalaikio turto nusidėvėjimo arba amortizacijos sąnaudos
1. Vienete yra nudėvimas arba amortizuojamas jo ilgalaikis turtas ir prestižas, jei šio Įstatymo nenustatyta kitaip. Ilgalaikio turto įsigijimo kaina į sąnaudas perkeliam […]
2. Ilgalaikio turto grupės ir jo nusidėvėjimo arba amortizacijos maksimalūs normatyvai (metais) nustatyti šio Įstatymo 1 priedėlyje. Ilgalaikis turtas, kuris yra registru […]
>>> 3. Vienetai, kuriuose vidutinis sąrašuose esančių darbuotojų skaičius neviršija 10 žmonių ir mokestinio laikotarpio pajamos neviršija 150 000 eurų bei kurie neatitinka šio Įstatymo [[5 straipsnio 3 dalyje]] nustatytų kriterijų, ilgalaikio turto grupėms, išskyrus naujus pastatus, naudojamus veiklai, ir pastatų, įtrauktų į Lietuvos Respublikos nekilnojamųjų kultūros vertybių registrą, rekonstravimą, jei pastatai pastatyti arba rekonstravimas atliktas nuo 2002 m. sausio 1 d., taip pat gyvenamuosius namus ir kitus pastatus, gali patys nusistatyti maksimalius nusidėvėjimo arba amortizacijos normatyvus, neatsižvelgdami į normatyvus, nustatytus šio Įstatymo 1 priedėlyje.
4. Ilgalaikio turto nusidėvėjimas arba amortizacija skaičiuojami taikant tiesiogiai proporcingą (tiesinį) (toliau – tiesinis metodas), dvigubą – mažėjančios vertės (dvigu […]
5. Taikant tiesinį metodą, metinė nusidėvėjimo arba amortizacijos suma apskaičiuojama kaip ilgalaikio turto įsigijimo kainos ir to turto likvidacinės vertės skirtumo bei  […]
6. Taikant dvigubo balanso metodą:
1) 100 procentų ir ilgalaikio turto nusidėvėjimo arba amortizacijos laiko (metais) santykį dauginant iš 2, apskaičiuojamas nusidėvėjimo arba amortizacijos koeficientas (t […]
2) apskaičiuojant mokestinio laikotarpio nusidėvėjimo arba amortizacijos sumą pirmaisiais metais, ilgalaikio turto įsigijimo kaina yra dauginama iš nusidėvėjimo koeficien […]
3) visais kitais ilgalaikio turto nusidėvėjimo arba amortizacijos metais, išskyrus paskutinius, mokestinio laikotarpio ilgalaikio turto nusidėvėjimo arba amortizacijos su […]
4) paskutiniais nudėvėjimo arba amortizacijos metais yra nudėvimas arba amortizuojamas skirtumas tarp ilgalaikio turto likutinės vertės mokestinio laikotarpio pradžioje i […]
7. Taikant produkcijos metodą, metinė nusidėvėjimo suma apskaičiuojama ilgalaikio materialiojo turto įsigijimo kainos ir to turto likvidacinės vertės skirtumą padauginus  […]
8. Jeigu vienetas ilgalaikį turtą įsigyja ir pradeda naudoti iki mokestinio laikotarpio šešto mėnesio paskutinės dienos, tai įsigytą ir pradėtą naudoti ilgalaikį turtą pr […]
9. Jei vienetas ilgalaikį turtą perduoda atlygintinai ar neatlygintinai iki mokestinio laikotarpio šešto mėnesio paskutinės dienos, tai nusidėvėjimas arba amortizacija pe […]
10. Įsigyjant kito vieneto veiklą kaip kompleksą ar jo veiklos dalį kaip teisių ir prievolių visumą, organizaciniu požiūriu sudarančią autonomišką ekonominį vienetą, vykd […]
11. Vienetas gali pasirinkti viso ilgalaikio turto nusidėvėjimą arba amortizaciją skaičiuoti nuo kito mėnesio pirmosios dienos po ilgalaikio turto naudojimo pradžios paga […]
12. Vienetai, atlikę ilgalaikio turto rekonstravimą ar remontą, kuris pailgino turto naudingo tarnavimo laiką arba pagerino jo naudingąsias savybes, pakeitę jo naudojimo  […]
13. Neatsižvelgiant į šio straipsnio nuostatas, visa ilgalaikio turto, priskirto šio Įstatymo 1 priedėlyje nurodytoms ilgalaikio turto grupėms „mašinos ir įrengimai“, „įr […]

Cited law (Lietuvos Respublikos pelno mokesčio įstatymas), 5 straipsnis today:
5 straipsnis. Mokesčio tarifai
1. Taikomi šie pelno mokesčio tarifai:
1) Lietuvos vieneto, nuolatinių buveinių apmokestinamasis pelnas apmokestinamas taikant 17 procentų mokesčio tarifą, jeigu šis Įstatymas nenustato ko kita;
2) užsienio vienetų pajamos, kurių šaltinis yra Lietuvos Respublikoje, gautos ne per jų nuolatines buveines Lietuvos Respublikoje, išvardytos šio Įstatymo 4 straipsnio 4  […]
3) pajamos iš paskirstytojo pelno apmokestinamos taikant 17 procentų mokesčio tarifą;
4) gauta parama, panaudota ne pagal Lietuvos Respublikos labdaros ir paramos įstatyme nustatytą paramos paskirtį, taip pat iš vieno paramos teikėjo per mokestinį laikotar […]
2. Vienetų, kuriuose mokestinio laikotarpio pajamos neviršija 300 000 eurų, pirmojo ir antrojo mokestinių laikotarpių apmokestinamasis pelnas apmokestinamas taikant 0 pro […]
3. Šio straipsnio 2 dalies nuostatos netaikomos, kai šioje dalyje nurodytų susijusių vienetų mokestinio laikotarpio bendros pajamos viršija 300 000 eurų:
1) vienetams (individualioms (personalinėms) įmonėms), kurių dalyvis ar jo šeimos nariai yra ir kitų vienetų (individualių (personalinių) įmonių) dalyviai;
2) vienetams (individualioms (personalinėms) įmonėms), kurių dalyvis ir (arba) jo šeimos nariai paskutinę mokestinio laikotarpio dieną valdo daugiau kaip 50 procentų akcijų (dalių, pajų) kituose vienetuose, ir vienetams, kuriuose vieneto (individualios (personalinės) įmonės) dalyvis ir (arba) jo šeimos nariai paskutinę mokestinio laikotarpio dieną valdo daugiau kaip 50 procentų akcijų (dalių, pajų);
3) vienetams, kuriuose tas pats dalyvis paskutinę mokestinio laikotarpio dieną valdo daugiau kaip 50 procentų akcijų (dalių, pajų);
4) vienetams, kuriuose tie patys dalyviai kartu paskutinę mokestinio laikotarpio dieną valdo daugiau kaip 50 procentų akcijų (dalių, pajų).
TAR pastaba. 3 dalies nuostatos taikomos apskaičiuojant ir deklaruojant 2021 metų ir vėlesnių mokestinių laikotarpių pelno mokestį.
4. Neteko galios nuo 2019-01-01
5. Neteko galios nuo 2017-12-23
6. Kooperatinių bendrovių (kooperatyvų), kurių per mokestinį laikotarpį daugiau kaip 50 procentų pajamų sudaro pajamos iš žemės ūkio veiklos, įskaitant kooperatinių bendr […]
7. Lietuvos vieneto, nuolatinių buveinių pagal šio straipsnio 9 dalyje nustatytą formulę apskaičiuota apmokestinamojo pelno iš turto naudojimo, pardavimo ar kitokio perle […]
1) pajamas iš minėto turto naudojimo, pardavimo ar kitokio perleidimo nuosavybėn gauna tik jį sukūręs Lietuvos vienetas ar nuolatinė buveinė ir tik jie dėl minėtų pajamų  […]
2) turtas yra pagal autorių teises saugoma kompiuterio programa ar patentabilumo kriterijus (naujumas, išradimo lygis, pramoninis pritaikomumas) atitinkantis išradimas, a […]
TAR pastaba. 7 dalies nuostatos taikomos apskaičiuojant ir deklaruojant 2018 metų ir vėlesnių mokestinių laikotarpių pelno mokestį.
8. Šio straipsnio 7 dalies nuostatos taikomos ir tuo atveju, kai Lietuvos vieneto arba nuolatinės buveinės sukurtas turtas yra jų naudojamas pagal išimtinę licenciją. Len […]
TAR pastaba. 8 dalies nuostatos taikomos apskaičiuojant ir deklaruojant 2018 metų ir vėlesnių mokestinių laikotarpių pelno mokestį
9. Apmokestinamojo pelno iš turto naudojimo, pardavimo ar kitokio perleidimo nuosavybėn dalis apskaičiuojama pagal šią formulę:
1) tinkamos finansuoti išlaidos – sąnaudos, patirtos mokslinių tyrimų ir eksperimentinės plėtros veikloje sukuriant turtą, priskiriamos prie mokslinių tyrimų ir eksperime […]
2) visos išlaidos – tinkamos finansuoti išlaidos, šio straipsnio 7 dalies 2 punkte nurodyto turto įsigijimo išlaidos ir kitos sąnaudos, priskiriamos prie leidžiamų atskai […]
3) pelnas iš turto naudojimo – apmokestinamasis pelnas, apskaičiuotas iš paties vieneto vykdomoje mokslinių tyrimų ir eksperimentinės plėtros veikloje sukurto turto naudo […]
TAR pastaba. 9 dalies nuostatos taikomos apskaičiuojant ir deklaruojant 2018 metų ir vėlesnių mokestinių laikotarpių pelno mokestį
10. Apmokestinamojo pelno iš turto naudojimo, pardavimo ar kitokio perleidimo nuosavybėn daliai apskaičiuoti šio straipsnio 9 dalyje nustatyta formulė taikoma atskirai ki […]
TAR pastaba. 10 dalies nuostatos taikomos apskaičiuojant ir deklaruojant 2018 metų ir vėlesnių mokestinių laikotarpių pelno mokestį

OLDER EDITION (2015-01-01) of the cited article:
5 straipsnis. Mokesčio tarifai
1. Taikomi šie pelno mokesčio tarifai:
1) Lietuvos vieneto, nuolatinių buveinių apmokestinamasis pelnas apmokestinamas taikant 15 procentų mokesčio tarifą, jeigu šis Įstatymas nenustato ko kita;
2) užsienio vienetų pajamos, kurių šaltinis yra Lietuvos Respublikoje, gautos ne per jų nuolatines buveines Lietuvos Respublikoje, išvardytos šio Įstatymo 4 straipsnio 4  […]
Pastaba. 1 dalies 2 punkto nuostatos taikomos ir žemės ūkio veiklą vykdantiems vienetams (Įstatymas Nr. XI-539).
3) pajamos iš paskirstytojo pelno apmokestinamos taikant 15 procentų mokesčio tarifą;
4) gauta parama, panaudota ne pagal Lietuvos Respublikos labdaros ir paramos įstatyme nustatytą paramos paskirtį, taip pat iš vieno paramos teikėjo per mokestinį laikotar […]
2. Vienetų (išskyrus pelno nesiekiančius), kuriuose vidutinis sąrašuose esančių darbuotojų skaičius neviršija 10 žmonių ir mokestinio laikotarpio pajamos neviršija 300 00 […]
TAR pastaba. 2 dalies nuostatos taikomos apskaičiuojant 2015 metų ir vėlesnių metų mokestinių laikotarpių pelno mokestį.
3. Šio straipsnio 2 dalies nuostatos netaikomos:
1) vienetams (individualioms (personalinėms) įmonėms), kurių dalyvis ar jo šeimos nariai yra ir kitų vienetų (individualių (personalinių) įmonių) dalyviai;
2) vienetams (individualioms (personalinėms) įmonėms), kurių dalyvis ir (arba) jo šeimos nariai paskutinę mokestinio laikotarpio dieną valdo daugiau kaip 50 procentų akcijų (dalių, pajų) kituose vienetuose, ir vienetams, kuriuose vieneto (individualios (personalinės) įmonės) dalyvis ir (arba) jo šeimos nariai paskutinę mokestinio laikotarpio dieną valdo daugiau kaip 50 procentų akcijų (dalių, pajų);
3) vienetams, kuriuose tas pats dalyvis paskutinę mokestinio laikotarpio dieną valdo daugiau kaip 50 procentų akcijų (dalių, pajų);
4) vienetams, kuriuose tie patys dalyviai kartu paskutinę mokestinio laikotarpio dieną valdo daugiau kaip 50 procentų akcijų (dalių, pajų).
4. Pelno nesiekiančių vienetų, kurių mokestinio laikotarpio pajamos iš ūkinės komercinės veiklos neviršija 300 000 eurų, apmokestinamojo pelno dalis, atitinkanti 7 250 eu […]
TAR pastaba. 4 dalies nuostatos taikomos apskaičiuojant 2015 metų ir vėlesnių metų mokestinių laikotarpių pelno mokestį.
5. Vienetų apmokestinamasis pelnas apmokestinamas taikant 0 procentų mokesčio tarifą, jeigu:
1) per mokestinį laikotarpį vieneto darbuotojų, priklausančių Lietuvos Respublikos socialinių įmonių įstatymo 4 straipsnyje nurodytoms tikslinėms asmenų grupėms, skaičius […]
2) per mokestinį laikotarpį vienetas nevykdo veiklos, įtrauktos į socialinių įmonių neremtinų veiklos rūšių sąrašą, tvirtinamą Lietuvos Respublikos Vyriausybės, arba per  […]
3) mokestinio laikotarpio paskutinę dieną vienetai turi socialinės įmonės statusą.
6. Vienetų, kurių per mokestinį laikotarpį daugiau kaip 50 procentų pajamų sudaro pajamos iš žemės ūkio veiklos, įskaitant kooperatinių bendrovių (kooperatyvų) pajamas už […]

Cited law (where the old text stands now), 30^1 straipsnis today:
30^1 straipsnis. Palūkanos
1. Iš pajamų atskaitomos palūkanų sąnaudos, neviršijančios palūkanų pajamų.
2. Jeigu vieneto palūkanų sąnaudos viršija palūkanų pajamas, iš pajamų atskaitoma palūkanų sąnaudų, viršijančių palūkanų pajamas, suma, ne didesnė kaip 30 procentų vieneto apmokestinamojo EBITDA, t. y. apmokestinamojo pelno, apskaičiuoto iš pajamų atėmus neapmokestinamąsias pajamas, leidžiamus ir ribojamų dydžių leidžiamus atskaitymus, išskyrus nusidėvėjimo ir amortizacijos sumas, mokslinių tyrimų ir eksperimentinės plėtros darbų sąnaudų padidintų atskaitymų sumą, apmokestinamųjų pajamų sumažinimo dėl filmo arba jo dalies gamybai neatlygintinai suteiktų lėšų sumą, atskaitomą suteiktos paramos sumą, praėjusių mokestinių laikotarpių nuostolių, atskaitomų iš mokestinio laikotarpio pajamų, sumą ir palūkanų sąnaudas, viršijančias palūkanų pajamas.
3. Neatsižvelgiant į šio straipsnio 2 dalies nuostatas, iš pajamų gali būti atskaitoma palūkanų sąnaudų, viršijančių palūkanų pajamas, suma, neviršijanti 3 000 000 eurų.
4. Jeigu vienetas priklauso vienetų grupei, šio straipsnio 2 ir 3 dalių nuostatos taikomos bendrai visiems tos vienetų grupės Lietuvos vienetams ir užsienio vienetų nuolatinėms buveinėms Lietuvos Respublikoje, išskyrus finansų įstaigas ir draudimo įmones. Jeigu vienetų grupės vienetų bendra palūkanų sąnaudų, viršijančių palūkanų pajamas, suma yra lygi pagal šio straipsnio 2 ar 3 dalies nuostatas apskaičiuotai maksimaliai vienetų grupei leidžiamai atskaityti palūkanų sumai arba už šią sumą mažesnė, vienetų grupės vienetai atskaito visas palūkanų sąnaudas, viršijančias palūkanų pajamas. Vieneto atskaitoma palūkanų sąnaudų, viršijančių palūkanų pajamas, dalis nuo vienetų grupei taikant šio straipsnio nuostatas leidžiamos atskaityti palūkanų sąnaudų sumos apskaičiuojama proporcingai to vieneto palūkanų sąnaudų, viršijančių palūkanų pajamas, daliai nuo vienetų grupės vienetų, kurių palūkanų sąnaudos viršija palūkanų pajamas, palūkanų pajamas viršijančios palūkanų sąnaudų sumos.
5. Vienetas, kurio finansinės ataskaitos įtrauktos į vienetų grupės konsoliduotąsias finansines ataskaitas, turi galimybę, neatsižvelgdamas į šio straipsnio 2 ir 3 dalių nuostatas, atskaityti visas palūkanų sąnaudas, viršijančias palūkanų pajamas, jeigu gali įrodyti, kad jo nuosavo kapitalo ir viso turto santykis nėra daugiau negu 2 procentiniais punktais mažesnis už atitinkamą vienetų grupės santykį, nustatomą pagal vienetų grupės konsoliduotųjų finansinių ataskaitų duomenis. Vieneto turtas ir įsipareigojimai vertinami taikant tą patį metodą kaip ir sudarant konsoliduotąsias finansines ataskaitas.
6. Šio straipsnio taikymo tikslais palūkanomis taip pat laikoma:
1) atlygis už paskolas, suteikiančias teisę dalyvauti skirstant pelną;
2) atlygis už konvertuojamąsias ir nulinės atkarpos obligacijas;
3) atlygis už finansavimą pagal islamo teisę;
4) atlygis už lizingą (finansinę nuomą);
5) į turto balansinę vertę įtrauktos kapitalizuotos palūkanos;
6) palūkanos, susietos su skolinto kapitalo grąža (pelnu, pajamomis);
7) sąlyginės išvestinių finansinių priemonių arba apsidraudimo sandorių, susijusių su vieneto paskolomis, palūkanos;
8) garantiniai mokėjimai pagal finansavimo sandorius;
9) kitas atlygis, ekonomiškai lygiavertis palūkanoms;
10) su visais šioje dalyje numatytais mokėjimais susiję administravimo mokesčiai;
11) su visais šioje dalyje numatytais mokėjimais susijusi užsienio valiutos kurso pasikeitimo suma.
7. Šio straipsnio nuostatos netaikomos:
1) paskolų, skirtų ilgalaikiams viešosios infrastruktūros projektams, kurių tikslas yra sukurti, modernizuoti, valdyti ir (arba) prižiūrėti viešiesiems interesams tenkinti skirtą turtą, finansuoti, kai projekto vykdytojas, jo turtas yra, palūkanų sąnaudos patiriamos ir pajamos gaunamos Europos Sąjungos valstybėje narėje, palūkanoms. Projektų priskyrimo prie ilgalaikių viešosios infrastruktūros projektų kriterijus ir tvarką nustato Lietuvos Respublikos Vyriausybė ar jos įgaliota institucija;
2) finansų įstaigoms ir draudimo įmonėms;
3) vienetams, neturintiems susijusių asmenų (vienetų).
8. Kai taikomas šio straipsnio 7 dalies 1 punktas, pajamos, gautos iš ilgalaikio viešosios infrastruktūros projekto, šio straipsnio taikymo tikslais apskaičiuojant apmokestinamąjį EBITDA neįtraukiamos.
9. Pagal šį straipsnį neatskaitytų palūkanų sąnaudų suma, kuri kitais šiame Įstatyme nustatytais atvejais galėtų būtų atskaitoma, gali būti perkeliama į kitus mokestinius laikotarpius neribotą laiką ir atskaitoma iš tų mokestinių laikotarpių pajamų taikant šiame straipsnyje nustatytus apribojimus.
TAR pastaba. 30^1 straipsnio nuostatos taikomos apskaičiuojant ir deklaruojant 2019 metų ir vėlesnių mokestinių laikotarpių pelno mokestį.

OLDER EDITION (2015-01-01) of the citing provision (18 str. 3 d.):
3. Vienetai, kuriuose vidutinis sąrašuose esančių darbuotojų skaičius neviršija 10 žmonių ir mokestinio laikotarpio pajamos neviršija 150 000 eurų bei kurie neatitinka šio Įstatymo 5 straipsnio 3 dalyje nustatytų kriterijų, ilgalaikio turto grupėms, išskyrus naujus pastatus, naudojamus veiklai, ir pastatų, įtrauktų į Lietuvos Respublikos nekilnojamųjų kultūros vertybių registrą, rekonstravimą, jei pastatai pastatyti arba rekonstravimas atliktas nuo 2002 m. sausio 1 d., taip pat gyvenamuosius namus ir kitus pastatus, gali patys nusistatyti maksimalius nusidėvėjimo arba amortizacijos normatyvus, neatsižvelgdami į normatyvus, nustatytus šio Įstatymo 1 priedėlyje.
TAR pastaba. 3 dalies nuostatos taikomos apskaičiuojant 2015 metų ir vėlesnių metų mokestinių laikotarpių pelno mokestį.

### ff19fc5105c6
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „5 straipsnio 3 dalyje“ veda į  pelno mokesčio įstatymas 5 str. 3 d., bet tekstas, kuris ten buvo 2015-01-01 redakcijoje, dabar yra 30^1 str. 7 d.
Reference: „5 straipsnio 3 dalyje“ at 18 str. 3 d.

---

## Lietuvos Respublikos indėlių ir įsipareigojimų investuotojams draudimo įstatymas
Citing article, whole:
33 straipsnis. Įmokos į Pertvarkymo fondą
>>> 1. Pertvarkymo fonde ne vėliau kaip 2024 m. gruodžio 31 d. turi būti sukaupta suma, lygi daliai, kurią šio straipsnio 2 dalyje nurodyti subjektai turėtų sumokėti, jeigu reikėtų sukaupti sumą, lygią vienam procentui visų įstaigų – bankų, centrinių kredito unijų ir finansų maklerio įmonių, kuriems taikomas Lietuvos Respublikos finansinių priemonių rinkų įstatymo [[14 straipsnio 2 dalyje]] nurodytas reikalavimas (toliau šiame straipsnyje – įstaigos), licencijuotų Lietuvos Respublikoje, pagrindinių apdraustųjų indėlių, o įmokas mokėtų visos Lietuvos Respublikos licencijuotos įstaigos ir trečiosiose valstybėse licencijuotų įstaigų Lietuvos Respublikoje įsteigti filialai (toliau – Pertvarkymo fondo tikslinis lygis).
2. Pertvarkymo fondas finansuojamas Lietuvos Respublikos finansinio tvarumo įstatymo 1 straipsnio 2 dalies 3 punkte nurodytų subjektų, kurie nepatenka į 2014 m. liepos 15 d. Europos Parlamento ir Tarybos reglamento (ES) Nr. 806/2014, kuriuo nustatomos kredito įstaigų ir tam tikrų investicinių įmonių pertvarkymo vienodos taisyklės ir vienoda procedūra, kiek tai susiję su bendru pertvarkymo mechanizmu ir Bendru pertvarkymo fondu, ir iš dalies keičiamas Reglamentas (ES) Nr. 1093/2010 (toliau – Reglamentas (ES) Nr. 806/2014), 2 straipsnyje nurodytą šio reglamento taikymo apimtį, ir trečiosiose valstybėse licencijuotų įstaigų filialų, įsteigtų Lietuvos Respublikoje, lėšomis (toliau – Pertvarkymo fondo dalyviai). Kiti Lietuvos Respublikos finansinio tvarumo įstatymo 1 straipsnio 2 dalyje nurodyti subjektai moka įmokas į Bendrą pertvarkymo fondą Reglamento (ES) Nr. 806/2014 ir jo įgyvendinamųjų teisės aktų nustatyta tvarka.
3. Kiekvieno Pertvarkymo fondo dalyvio įmoka nustatoma proporcingai jo įsipareigojimų, išskyrus kredito įstaigos nuosavas lėšas ir pagrindinius apdraustuosius indėlius, sumos ir bendros visų Lietuvos Respublikoje licencijuotų įstaigų įsipareigojimų, išskyrus kredito įstaigos nuosavas lėšas ir pagrindinius apdraustuosius indėlius, sumos santykiui. Šis dydis koreguojamas įvertinus Pertvarkymo fondo dalyvio rizikos pobūdį, kaip nustatyta Europos Komisijos deleguotuosiuose ir pertvarkymo institucijos teisės aktuose.
4. Pertvarkymo institucija kiekvienais metais nustato periodinių (ex ante) įmokų bendrą metinę normą ir kiekvienos įstaigos tais metais mokėtinos periodinės (ex ante) įmokos dydį.
5. Jeigu po to, kai pasiekiamas Pertvarkymo fondo tikslinis lygis, Pertvarkymo fonde turima finansavimo lėšų suma sumažėja žemiau negu šis lygis, Pertvarkymo institucija atnaujina periodinių (ex ante) įmokų rinkimą, iki vėl bus pasiektas Pertvarkymo fondo tikslinis lygis. Jeigu Pertvarkymo fonde turima suma sumažėja iki mažiau negu dviejų trečdalių Pertvarkymo fondo tikslinio lygio, įmokos nustatomos tokio dydžio, kad Pertvarkymo fondo tikslinį lygį būtų galima pasiekti ne ilgiau kaip per 6 metus.
6. Pertvarkymo institucija, nustatydama periodinių (ex ante) įmokų bendrą metinę normą pagal šio straipsnio 3 ir 4 dalis, kuo tolygiau paskirsto finansinę naštą per laikotarpį, iki bus pasiektas Pertvarkymo fondo tikslinis lygis, ir atsižvelgia į verslo ciklo stadiją ir galimą prociklinį įmokų poveikį įstaigų finansinei būklei.
7. Pertvarkymo fondo dalyviai į Pertvarkymo fondą įmokas moka pinigais (eurais). Pertvarkymo institucija gali leisti įstaigoms dalį, bet ne daugiau kaip 30 procentų, periodinės (ex ante) įmokos padengti mokėjimo įsipareigojimais – trečiųjų asmenų teisėmis nesuvaržyto mažos rizikos turto užstatu (įkaitu), įkeistu pertvarkymo institucijos naudai. Bendra visų Pertvarkymo fondo dalyvių mokėjimo įsipareigojimų suma negali viršyti 30 procentų visos Pertvarkymo fonde surinktos periodinių (ex ante) įmokų ir mokėjimo įsipareigojimų sumos. Įmokų užtikrinimo mokėjimo įsipareigojimais tvarką nustato pertvarkymo institucija, pasikonsultavusi su draudimo įmone.
8. Kai Pertvarkymo fonde esančių lėšų nepakanka reikiamiems pertvarkymo veiksmams finansuoti, trūkstamai sumai padengti pertvarkymo institucija nustato Pertvarkymo fondo dalyvių mokėtinas specialiąsias (ex post) įmokas. Kiekvienam Pertvarkymo fondo dalyviui priskirtina specialioji (ex post) įmoka apskaičiuojama vadovaujantis šio straipsnio 2 ir 3 dalių nuostatomis. Specialioji (ex post) įmoka negali daugiau negu 3 kartus viršyti tais kalendoriniais metais Pertvarkymo fondo dalyvio mokėtinos periodinės (ex ante) įmokos sumos.
9. Pertvarkymo institucija turi teisę visiškai ar iš dalies atidėti Pertvarkymo fondo dalyvio specialiosios (ex post) įmokos mokėjimą, jeigu tų įmokų mokėjimas keltų pavojų Pertvarkymo fondo dalyvio likvidumui ar mokumui. Toks atidėjimas suteikiamas ne ilgesniam kaip 6 mėnesių laikotarpiui, bet Pertvarkymo fondo dalyvio prašymu gali būti pratęstas. Atidėta įmoka sumokama, kai toks mokėjimas nebekelia pavojaus Pertvarkymo fondo dalyvio likvidumui ar mokumui.
10. Pertvarkymo fondo dalyviai privalo sumokėti įmokas per 30 kalendorinių dienų nuo pranešimo iš pertvarkymo institucijos apie mokėtiną įmoką gavimo dienos, jeigu Europos Komisijos deleguotieji teisės aktai nenustato kitaip. Jeigu Pertvarkymo fondo dalyvis per šį terminą nesumoka įmokos arba jos dalies, jam skaičiuojami Europos Komisijos deleguotuosiuose teisės aktuose nustatyti delspinigiai.
11. Kai Pertvarkymo fonde esančių lėšų nepakanka reikiamiems pertvarkymo veiksmams finansuoti, o galimybės per būtiną laikotarpį surinkti trūkstamą sumą iš specialiųjų (ex post) įmokų nėra arba galimų per šį laikotarpį surinkti specialiųjų (ex post) įmokų nepakanka, pertvarkymo institucijos sprendimu draudimo įmonė skolinasi Pertvarkymo fondui iš įstaigų, finansų įmonių ar kitų trečiųjų asmenų. Tais atvejais, kai Pertvarkymo fondui skolinamos valstybės lėšos, sprendimą dėl skolinimo priima Lietuvos Respublikos Vyriausybė.

Cited law (Lietuvos Respublikos finansinių priemonių rinkų įstatymas), 14 straipsnis today:
14 straipsnis. Pradinio kapitalo reikalavimai
1. Finansų maklerio įmonės pradinis kapitalas sudaromas pagal Reglamento (ES) 2019/2033 9 straipsnio reikalavimus.
2. Finansų maklerio įmonės, kuri gali teikti vieną ar kelias šio įstatymo 3 straipsnio 26 dalies 3 ir 6 punktuose nurodytas investicines paslaugas ar vykdyti investicinę veiklą, pradinis kapitalas turi būti ne mažesnis kaip 750 tūkstančių eurų.
3. Finansų maklerio įmonės, kuri gali teikti vieną ar kelias šio įstatymo 3 straipsnio 26 dalies 1, 2, 4, 5 ir 7 punktuose nurodytas investicines paslaugas ar vykdyti investicinę veiklą, tačiau neturi teisės saugoti klientų pinigų ar jiems priklausančių finansinių priemonių, pradinis kapitalas turi būti ne mažesnis kaip 75 tūkstančiai eurų.
4. Finansų maklerio įmonės, išskyrus šio straipsnio 2, 3 ir 5 dalyse nurodytas įmones, pradinis kapitalas turi būti ne mažesnis kaip 150 tūkstančių eurų.
5. Finansų maklerio įmonės, kuri teikia investicines paslaugas ar vykdo šio įstatymo 3 straipsnio 26 dalies 9 punkte nurodytą veiklą ir turi teisę sudaryti sandorius savo sąskaita arba vykdo šią veiklą, pradinis kapitalas turi būti ne mažesnis kaip 750 tūkstančių eurų.

OLDER EDITION (2018-06-15) of the cited article:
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

OLDER EDITION (2018-06-15) of the citing provision (33 str. 1 d.):
1. Pertvarkymo fonde ne vėliau kaip 2024 m. gruodžio 31 d. turi būti sukaupta suma, lygi daliai, kurią šio straipsnio 2 dalyje nurodyti subjektai turėtų sumokėti, jeigu reikėtų sukaupti sumą, lygią vienam procentui visų įstaigų – bankų, centrinių kredito unijų ir finansų maklerio įmonių, kuriems taikomas Lietuvos Respublikos finansinių priemonių rinkų įstatymo 14 straipsnio 2 dalyje nurodytas reikalavimas (toliau šiame straipsnyje – įstaigos), licencijuotų Lietuvos Respublikoje, pagrindinių apdraustųjų indėlių, o įmokas mokėtų visos Lietuvos Respublikos licencijuotos įstaigos ir trečiosiose valstybėse licencijuotų įstaigų Lietuvos Respublikoje įsteigti filialai (toliau – Pertvarkymo fondo tikslinis lygis).

### c1fa4c23c9cd
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „14 straipsnio 2 dalyje“ veda į  finansinių priemonių rinkų įstatymas 14 str. 2 d., bet tekstas, kuris ten buvo 2018-06-15 redakcijoje, dabar yra 14 str. 4 d.
Reference: „14 straipsnio 2 dalyje“ at 33 str. 1 d.

---

## Lietuvos Respublikos ūkio subjektų, perkančių–parduodančių žalią pieną ir prekiaujančių pieno gaminiais, nesąžiningų veiksmų draudimo įstatymas
Citing article, whole:
11 straipsnis. Ekonominės sankcijos
1. Už šio įstatymo 3 straipsnio 2 dalies 1 punkte nurodyto reikalavimo pažeidimą ūkio subjektui skiriamas įspėjimas arba bauda nuo vieno šimto iki trijų tūkstančių eurų.
>>> 2. Už šio įstatymo [[3 straipsnio 2 dalies 2 punkte]] nurodyto reikalavimo pažeidimą ūkio subjektui skiriama bauda nuo šešių šimtų iki vieno tūkstančio aštuonių šimtų eurų.
3. Už šio įstatymo 3 straipsnio 3 dalies 1 punkte nurodyto reikalavimo pažeidimą žalio pieno pirkėjui skiriama bauda nuo vieno tūkstančio penkių šimtų iki keturių tūkstančių eurų.
4. Už šio įstatymo 3 straipsnio 3 dalies 2 punkte nurodyto reikalavimo pažeidimą žalio pieno pirkėjui skiriama bauda nuo dviejų tūkstančių penkių šimtų iki šešių tūkstančių eurų.
5. Už šio įstatymo 3 straipsnio 3 dalies 3 ir 4 punktuose nurodytų reikalavimų pažeidimą žalio pieno pirkėjui skiriama bauda nuo vieno tūkstančio aštuonių šimtų iki keturių tūkstančių penkių šimtų eurų.
6. Už šio įstatymo 4 straipsnyje ir 5 straipsnio 1 dalyje nurodytų reikalavimų nevykdymą žalio pieno pirkėjui skiriama bauda nuo dviejų tūkstančių iki penkių tūkstančių eurų.
7. Už informacijos, reikalingos pareiškimui nagrinėti, nepateikimą, taip pat už neteisingos ar ne visos informacijos pateikimą ūkio subjektams ar kitiems asmenims skiriama bauda nuo vieno tūkstančio iki trijų tūkstančių eurų.
8. Už kontrolės institucijos nurodymų pateikti informaciją vykdymą ne laiku ūkio subjektams ar kitiems asmenims skiriama vieno šimto eurų bauda už kiekvieną nevykdymo dieną.
9. Už kontrolės institucijos įpareigojimų nutraukti draudžiamus nesąžiningus veiksmus, atlikti veiksmus, atkursiančius ankstesnę padėtį ar pašalinančius pažeidimo pasekmes, nevykdymą arba vykdymą ne laiku ūkio subjektams skiriama dviejų šimtų eurų bauda už kiekvieną pažeidimo vykdymo (tęsimo) dieną.
10. Skiriamos baudos dydis priklauso nuo pažeidimo pobūdžio, pažeidimo trukmės ir masto, atsakomybę lengvinančių ir sunkinančių aplinkybių.
11. Atsakomybę lengvinančiomis aplinkybėmis laikoma tai, kad ūkio subjektai, padarę pažeidimą, savo noru užkirto kelią žalingiems pažeidimo padariniams, padėjo kontrolės institucijoms tyrimo metu, atlygino nuostolius ar pašalino padarytą žalą. Atsakomybę sunkinančiomis aplinkybėmis laikoma tai, kad ūkio subjektai kliudė atlikti tyrimą, slėpė padarytą pažeidimą, tęsė pažeidimą nepaisydami kontrolės institucijų nurodymo nutraukti neteisėtus veiksmus. Kontrolės institucijos gali pripažinti atsakomybę lengvinančiomis ar sunkinančiomis aplinkybėmis ir kitas šioje dalyje nenurodytas aplinkybes.
12. Kontrolės institucijos, skirdamos baudas už šio įstatymo pažeidimus, konkretų baudos dydį nustato atsižvelgdamos į pažeidimo pobūdį ir atsakomybę lengvinančias ar sunkinančias aplinkybes. Jeigu yra atsakomybę lengvinančių aplinkybių, skiriamos baudos dydis neturi viršyti ekonominės sankcijos už padarytą pažeidimą vidurkio, o jeigu yra atsakomybę sunkinančių aplinkybių, skiriamos baudos dydis turi būti ne mažesnis kaip ekonominės sankcijos už padarytą pažeidimą vidurkis. Kai yra atsakomybę lengvinančių ir sunkinančių aplinkybių, bauda skiriama atsižvelgiant į jų kiekį ir reikšmingumą. Baudos mažinimas ar didinimas motyvuojamas kontrolės institucijos sprendime.
13. Kontrolės institucijos paskirta bauda į valstybės biudžetą turi būti sumokėta ne vėliau kaip per 3 mėnesius nuo dienos, kurią šio įstatymo pažeidėjas gavo kontrolės institucijos sprendimą dėl baudos skyrimo. Apskundus tokį kontrolės institucijos sprendimą, bauda į valstybės biudžetą turi būti sumokėta ne vėliau kaip per vieną mėnesį nuo teismo sprendimo, kuriuo skundas atmestas, įsiteisėjimo dienos.

Cited law (Lietuvos Respublikos ūkio subjektų, perkančių–parduodančių žalią pieną ir prekiaujančių pieno gaminiais, nesąžiningų vei), 3 straipsnis today:
3 straipsnis. Ūkio subjektų nesąžiningų veiksmų draudimas
1. Ūkio subjektų nesąžiningi veiksmai perkant ir parduodant žalią pieną yra draudžiami.
2. Ūkio subjektui draudžiama atlikti šiuos nesąžiningus veiksmus:
1) vienašališkai nutraukti žalio pieno pirkimo–pardavimo sutartį apie tai nepranešus kitai sutarties šaliai per sutartyje nustatytą terminą, kuris negali būti trumpesnis kaip 30 dienų;
2) pakeisti žalio pieno pirkimo–pardavimo sutarties sąlygas apie tai nepranešus kitai sutarties šaliai per sutartyje nustatytą terminą, kuris, išskyrus atvejus, kai didinama žalio pieno pirkimo kaina arba kai žalio pieno pirkėjas yra kooperatinė bendrovė (kooperatyvas), Lietuvos Respublikos žemės ūkio ministro įsakymu nustatyta tvarka pripažinta žemės ūkio kooperatine bendrove (kooperatyvu), negali būti trumpesnis kaip 30 dienų;
3) pirkti ir parduoti žalią pieną, nesudarius žalio pieno pirkimo–pardavimo sutarties.
3. Žalio pieno pirkėjui draudžiama atlikti šiuos nesąžiningus veiksmus:
1) perkant žalią pieną, atitinkantį Lietuvos Respublikos žemės ūkio ministro įsakymu nustatytus kokybės reikalavimus, iš tos pačios žalio pieno pardavėjų grupės ir jį pristatant žalio pieno pirkėjui tokiu pačiu būdu (žalias pienas pristatomas į žalio pieno supirkimo punktą, žalias pienas paimamas tiesiogiai iš ūkio, žalias pienas pristatomas tiesiogiai į žalio pieno perdirbimo įmonę), žalio pieno pirkimo–pardavimo sutartyse taikyti skirtingą žalio pieno pirkimo kainą, išskyrus atvejus, kai pienas perkamas iš žalio pieno pardavėjų, parduodančių savo gamybos pieną ir priklausančių pieno gamintojų organizacijoms, pripažintoms Lietuvos Respublikos žemės ūkio ministro įsakymu nustatyta tvarka, tačiau šiuo atveju negali būti taikoma mažesnė žalio pieno pirkimo kaina negu ji būtų nustatyta pagal žalio pieno pardavėjų grupes;
2) nesupirkti viso žalio pieno kiekio, pagal žalio pieno pirkėjo ir žalio pieno pardavėjo, parduodančio daugiau kaip 500 kg žalio pieno per dieną, sudarytas žalio pieno pirkimo–pardavimo sutartis, nukrypstant ne daugiau kaip 10 procentų nuo žalio pieno pirkimo–pardavimo sutartyse nurodyto žalio pieno kiekio;
3) nepagrįstai mažinti žalio pieno pirkimo kainą;
4) mažinti žalio pieno pirkimo kainą dažniau kaip kas du iš eilės einančius reguliariai parduodamo žalio pieno tiekimo laikotarpius, kaip nustatyta Atsiskaitymo už žemės ūkio produkciją įstatyme;
5) pirkti žalią pieną iš Lietuvos Respublikoje registruoto žalio pieno pardavėjo, parduodančio savo gamybos žalią pieną, kurio sudėtis ir kokybė nėra įvertinti Lietuvos Respublikos žemės ūkio ministro nustatyta tvarka juridiniame asmenyje – valstybės valdomoje akredituotoje laboratorijoje.

OLDER EDITION (2015-12-30) of the cited article:
3 straipsnis. Ūkio subjektų nesąžiningų veiksmų draudimas
1. Ūkio subjektų nesąžiningi veiksmai perkant–parduodant žalią pieną yra draudžiami.
2. Ūkio subjektui draudžiama atlikti šiuos nesąžiningus veiksmus:
1) vienašališkai nutraukti žalio pieno pirkimo–pardavimo sutartį apie tai nepranešus kitai sutarties šaliai per sutartyje nustatytą terminą, kuris negali būti trumpesnis kaip 30 dienų;
2) pakeisti žalio pieno pirkimo–pardavimo sutarties sąlygas apie tai nepranešus kitai sutarties šaliai per sutartyje nustatytą terminą, kuris negali būti trumpesnis kaip 30 dienų.
3. Žalio pieno pirkėjui draudžiama atlikti šiuos nesąžiningus veiksmus:
1) perkant žalią pieną, atitinkantį Lietuvos Respublikos žemės ūkio ministro įsakymu nustatytus kokybės reikalavimus, iš tos pačios žalio pieno pardavėjų grupės ir jį pristatant žalio pieno pirkėjui tokiu pačiu būdu (žalias pienas pristatomas į žalio pieno supirkimo punktą, žalias pienas paimamas tiesiogiai iš ūkio, žalias pienas pristatomas tiesiogiai į žalio pieno perdirbimo įmonę), žalio pieno pirkimo–pardavimo sutartyse taikyti skirtingą žalio pieno pirkimo kainą;
2) nesupirkti viso žalio pieno kiekio, pagal Lietuvos žalio pieno pirkėjo ir Lietuvos žalio pieno pardavėjo sudarytas žalio pieno pirkimo–pardavimo sutartis, nukrypstant ne daugiau kaip 10 procentų nuo sutartyse nurodyto žalio pieno kiekio;
3) nepagrįstai mažinti žalio pieno pirkimo kainą;
4) mažinti žalio pieno pirkimo kainą dažniau kaip kas du iš eilės einančius reguliariai parduodamo žalio pieno tiekimo laikotarpius, kaip nustatyta Atsiskaitymo už žemės ūkio produkciją įstatyme.

OLDER EDITION (2015-12-30) of the citing provision (11 str. 2 d.):
2. Už šio įstatymo 3 straipsnio 2 dalies 2 punkte nurodyto reikalavimo pažeidimą ūkio subjektui skiriama bauda nuo šešių šimtų iki vieno tūkstančio aštuonių šimtų eurų.

### 9032528b4588
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „3 straipsnio 2 dalies 2 punkte“ veda į  ūkio subjektų, perkančių–parduodančių žalią pieną ir prekia 3 str. 2 d. 2 p., bet tekstas, kuris ten buvo 2015-12-30 redakcijoje, dabar yra 3 str. 2 d. 1 p.
Reference: „3 straipsnio 2 dalies 2 punkte“ at 11 str. 2 d.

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

Cited law (Lietuvos Respublikos principinės kariuomenės struktūros 2008 metais, planuojamos principinės kariuomenės struktūros 2013), 3 straipsnis today:
3 straipsnis. Planuojama principinė kariuomenės struktūra 2013 metais
1. Nuolatinių junginių, dalinių ir jiems prilygintų karinių vienetų struktūra 2013 metais:
1) sausumos pajėgų – Mechanizuotoji pėstininkų brigada „Geležinis Vilkas“ (Karaliaus Mindaugo mechanizuotasis pėstininkų batalionas, Lietuvos didžiojo kunigaikščio Algirdo mechanizuotasis pėstininkų batalionas, Lietuvos didžiojo kunigaikščio Kęstučio mechanizuotasis pėstininkų batalionas, Didžiosios kunigaikštienės Birutės mechanizuotasis pėstininkų batalionas, Generolo Romualdo Giedraičio artilerijos batalionas, Kunigaikščio Vaidoto tiesioginės paramos logistikos batalionas), Juozo Vitkaus inžinerijos batalionas, Oro gynybos batalionas, Ryšių ir informacinių sistemų batalionas, Sausumos pajėgų mokykla, Krašto apsaugos savanorių pajėgos (penkios rinktinės);
2) karinių oro pajėgų – Aviacijos bazė, Oro erdvės stebėjimo ir kontrolės valdyba;
3) karinių jūrų pajėgų – Karo laivų flotilė, Jūros ir pakrančių stebėjimo tarnyba;
4) specialiųjų operacijų pajėgų – Vytauto Didžiojo jėgerių batalionas, Ypatingos paskirties tarnyba;
5) Logistikos valdybos – Lietuvos didžiojo kunigaikščio Vytenio bendrosios paramos logistikos batalionas, Karo medicinos tarnyba;
6) Mokymo ir personalo valdybos – Didžiojo Lietuvos etmono Jonušo Radvilos mokomasis pulkas;
7) Lietuvos didžiojo kunigaikščio Gedimino štabo batalionas, Karo policija.
2. Bendras ribinis karių skaičius, ribinis profesinės ir privalomosios pradinės karo tarnybos karių, karių savanorių ir kitų aktyviojo rezervo karių, kariūnų skaičius 2013 metais nustatomas iki 14 650. Iš to skaičiaus:
1) profesinės karo tarnybos karių – iki 8 450, iš jų generolų ir admirolų – iki 12, pulkininkų ir jūrų kapitonų – iki 45, pulkininkų leitenantų ir komandorų – iki 150, majorų ir komandorų leitenantų – iki 400;
*2) privalomosios pradinės karo tarnybos karių – 0;
3) karių savanorių ir kitų aktyviojo rezervo karių – ne mažiau kaip 6 000;
4) kariūnų – iki 200.
3. Bendras ribinis civilinę krašto apsaugos tarnybą atliekančių statutinių valstybės tarnautojų skaičius 2013 metais nustatomas iki 200.
*Pastaba. Konstitucinis Teismas, vadovaudamasis Lietuvos Respublikos Konstitucijos 106 straipsnio 4 dalimi, Lietuvos Respublikos Konstitucinio Teismo įstatymo 26 straipsnio 2 dalimi,
praneša, kad nuo šio pranešimo oficialaus paskelbimo „Valstybės žiniose“ dienos iki bus paskelbtas Konstitucinio Teismo nutarimas šioje byloje sustabdomas Lietuvos Respublikos Seimo 2008 m. kovo 13 d. rezoliucijos „Dėl Lietuvos kariuomenės organizavimo principų“ (Žin., 2008, Nr. 47-1753) penktosios pastraipos nuostatos „tikslinga pereiti prie profesinės ir savanorių karo tarnybos pagrindu organizuotos Lietuvos kariuomenės“, šeštosios pastraipos nuostatos ta apimtimi, kuria numatoma išsaugoti privalomąją karo tarnybą tik mobilizacijos atveju, o privalomosios pradinės karo tarnybos poreikį persvarstyti kiekvienais metais Seimo sprendimu tvirtinant ribinius karių skaičius, aštuntosios pastraipos nuostatos ta apimtimi, kuria siūloma Vyriausybei teikti Seimui tvirtinti ribinius karių skaičius, nustatomus atsižvelgiant į perėjimo prie profesinės ir savanorių karo tarnybos pagrindu organizuojamos kariuomenės poreikius, Lietuvos Respublikos Vyriausybės 2008 m. birželio 18 d. nutarimu Nr. 620 „Dėl Naujos redakcijos Lietuvos Respublikos karo prievolės įstatymo koncepcijos patvirtinimo“ (Žin., 2008, Nr. 75-2942) patvirtintos Naujos redakcijos Lietuvos Respublikos karo prievolės įstatymo koncepcijos 18 punkto nuostatos „bus nustatytas papildomas naujas privalomosios pradinės karo tarnybos atidėjimo pagrindas, numatantis, kad privalomoji pradinė karo ir alternatyvioji krašto apsaugos tarnyba visiems šauktiniams gali būti atidedama, jeigu atitinkamų metų kariuomenės principinę struktūrą reglamentuojantis įstatymas nustato, jog ribinis privalomosios pradinės karo tarnybos karių skaičius yra 0“, Lietuvos Respublikos Seimo 2008 m. liepos 15 d. priimto Lietuvos Respublikos principinės kariuomenės struktūros 2008 metais, planuojamos principinės kariuomenės struktūros 2013 metais nustatymo ir civilinę krašto apsaugos tarnybą atliekančių statutinių valstybės tarnautojų ribinio skaičiaus patvirtinimo įstatymo (Žin., 2008, Nr. 87-3460) 3 straipsnio 2 dalies 2 punkto, taip pat Lietuvos Respublikos Seimo 2008 m. liepos 15 d. priimto Lietuvos Respublikos principinės kariuomenės struktūros 2009 metais, planuojamos principinės kariuomenės struktūros 2014 metais nustatymo ir civilinę krašto apsaugos tarnybą atliekančių statutinių valstybės tarnautojų ribinio skaičiaus patvirtinimo įstatymo (Žin., 2008, Nr. 87-3461) 3 straipsnio 2 dalies 2 punkto galiojimas.
Lietuvos Respublikos Konstitucinis Teismas, Pranešimas
2009-04-03, Žin., 2009, Nr. 39-1479 (2009-04-07)
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
RESPUBLIKOS PREZIDENTAS VALDAS ADAMKUS
_________________
Konstitucinio Teismo pranešimas:
1.
Lietuvos Respublikos Konstitucinis Teismas, Pranešimas
2009-04-03, Žin., 2009, Nr. 39-1479 (2009-04-07)
DĖL LIETUVOS RESPUBLIKOS SEIMO 2008 M. KOVO 13 D. REZOLIUCIJOS "DĖL LIETUVOS KARIUOMENĖS ORGANIZAVIMO PRINCIPŲ" PENKTOSIOS, ŠEŠTOSIOS IR AŠTUNTOSIOS PASTRAIPŲ NUOSTATŲ, LIETUVOS RESPUBLIKOS VYRIAUSYBĖS 2008 M. BIRŽELIO 18 D. NUTARIMU NR. 620 "DĖL NAUJOS REDAKCIJOS LIETUVOS RESPUBLIKOS KARO PRIEVOLĖS ĮSTATYMO KONCEPCIJOS PATVIRTINIMO" PATVIRTINTOS NAUJOS REDAKCIJOS LIETUVOS RESPUBLIKOS KARO PRIEVOLĖS ĮSTATYMO KONCEPCIJOS 18 PUNKTO NUOSTATOS, LIETUVOS RESPUBLIKOS PRINCIPINĖS KARIUOMENĖS STRUKTŪROS 2008 METAIS, PLANUOJAMOS PRINCIPINĖS KARIUOMENĖS STRUKTŪROS 2013 METAIS NUSTATYMO IR CIVILINĘ KRAŠTO APSAUGOS TARNYBĄ ATLIEKANČIŲ STATUTINIŲ VALSTYBĖS TARNAUTOJŲ RIBINIO SKAIČIAUS PATVIRTINIMO ĮSTATYMO 3 STRAIPSNIO 2 DALIES 2 PUNKTO, LIETUVOS RESPUBLIKOS PRINCIPINĖS KARIUOMENĖS STRUKTŪROS 2009 METAIS, PLANUOJAMOS PRINCIPINĖS KARIUOMENĖS STRUKTŪROS 2014 METAIS NUSTATYMO IR CIVILINĘ KRAŠTO APSAUGOS TARNYBĄ ATLIEKANČIŲ STATUTINIŲ VALSTYBĖS TARNAUTOJŲ RIBINIO SKAIČIAUS PATVIRTINIMO ĮSTATYMO 3 STRAIPSNIO 2 DALIES 2 PUNKTO GALIOJIMO SUSTABDYMO
*** Pabaiga ***
Redagavo Aušrinė Trapinskienė (2009-04-07)
[email protected]

### 03b3f92984d6
Tool says: the cited place does not exist in the other law.
Details: „3 straipsnio 2 dalies 2 punkto“ → Lietuvos Respublikos principinės kariuomenės struktūros 2008 metais, planuojamos principinės kariuomenės struk 3 str. 2 d. 2 p.
Reference: „3 straipsnio 2 dalies 2 punkto“ at 3 str. 3 d.
