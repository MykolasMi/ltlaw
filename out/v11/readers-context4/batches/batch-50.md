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

## Lietuvos Respublikos užimtumo įstatymas
Citing article, long: the part in question whole, the rest shortened:
22 straipsnis. Bedarbiai, kiti darbo ieškantys asmenys ir darbo rinkai besirengiantys asmenys
1. Bedarbis yra asmuo, kuris atitinka visas šias sąlygas:
1) nedirba pagal darbo sutartį ar nėra darbo santykiams prilygintų teisinių santykių subjektas;
2) nėra savarankiškai dirbantis asmuo, išskyrus asmenį, vykdantį šio įstatymo 5 straipsnio 3 punkte nurodytą veiklą pagal paslaugų kvitus teikiant žemės ūkio ir miškinink […]
3) yra asmuo nuo 16 metų iki Lietuvos Respublikos socialinio draudimo pensijų įstatyme nustatyto senatvės pensijos amžiaus;
4) yra asmuo, pagal Lietuvos Respublikos darbo kodeksą galintis būti darbuotoju;
5) nesimoko pagal bendrojo ugdymo programas, išskyrus asmenis, kurie mokosi pagal suaugusiųjų pradinio, pagrindinio, vidurinio ugdymo programas;
6) tiek savarankiškai, tiek naudodamasis Užimtumo tarnybos teikiamomis darbo rinkos paslaugomis ieško darbo Lietuvos Respublikos Vyriausybės ar jos įgaliotos institucijos […]
7) nėra deklaravęs išvykimo iš Lietuvos Respublikos, išskyrus Europos Sąjungos reglamentuose dėl socialinės apsaugos sistemų koordinavimo numatytus atvejus, kai asmuo tur […]
2. Asmuo, kuris užsiima neatlygintinio užimtumo veikla, tačiau atitinka šio straipsnio 1 dalyje nustatytas sąlygas, turi teisę įgyti bedarbio statusą.
3. Asmuo, kuris atitinka šio straipsnio 1 ir 2 dalyse nustatytas sąlygas, bedarbio statusą įgyja nuo jo įsiregistravimo Užimtumo tarnyboje Lietuvos Respublikos Vyriausybė […]
>>> 4. Darbo ieškantis asmuo, kuris neatitinka šio straipsnio 1 ir 2 dalyse nustatytų sąlygų arba kurio bedarbio statusas buvo panaikintas dėl šio įstatymo 24 straipsnio 4 dalies 5–9 punktuose nurodytų aplinkybių, arba nedirbantis asmuo (išskyrus šio straipsnio [[5 dalyje]] nurodytą nedirbantį asmenį), kurį Užimtumo tarnyba, vadovaudamasi šio straipsnio 7 dalimi, Lietuvos Respublikos Vyriausybės ar jos įgaliotos institucijos nustatyta tvarka pripažįsta darbo rinkai besirengiančiu asmeniu, Užimtumo tarnyboje Lietuvos Respublikos Vyriausybės ar jos įgaliotos institucijos nustatyta tvarka gali būti registruotas vienu iš šių statusų:
1) užimto asmens;
2) pensinio amžiaus asmens;
3) besimokančio asmens;
4) asmens, praradusio bedarbio statusą;
5) darbo rinkai besirengiančio asmens.
5. Asmenų, kurių bedarbio statusas panaikintas dėl šio įstatymo 24 straipsnio 4 dalies 5–9 punktuose nurodytų aplinkybių, registracija Užimtumo tarnyboje gali būti tęsiam […]
TAR pastaba. 22 straipsnio 5 dalies nuostata dėl registracijos Užimtumo tarnyboje tęsimo asmens prašymu, kuris pateikiamas ne vėliau kaip per 3 darbo dienas nuo bedarbio  […]
6. Asmenų, nurodytų šio straipsnio 4 dalies 1–4 punktuose, ilgiau kaip 3 mėnesius nesinaudojančių darbo rinkos paslaugomis, registracija Užimtumo tarnyboje nutraukiama.
7. Darbo rinkai besirengiančio asmens statusas suteikiamas nedirbančiam asmeniui (išskyrus šio straipsnio 5 dalyje nurodytą nedirbantį asmenį), kurio įsidarbinimą riboja  […]
1) stokoja socialinių įgūdžių ir (ar) motyvacijos dirbti;
2) turi prižiūrėti ir (ar) slaugyti šeimos narį ar kartu gyvenantį asmenį;
3) apribotas disponavimas piniginėmis lėšomis, esančiomis kredito įstaigos (įstaigų), mokėjimo ir (ar) elektroninių pinigų įstaigos sąskaitoje (sąskaitose), ir (ar) antst […]
4) neturi galimybių atvykti iš nuolatinės gyvenamosios vietos į darbo vietą;
5) turi priklausomybę nuo alkoholio, narkotinių, psichotropinių ir kitų psichiką veikiančių medžiagų, azartinių žaidimų.
8. Užimtumo tarnybai šio straipsnio 4 dalyje nustatyta tvarka pripažinus nedirbantį asmenį darbo rinkai besirengiančiu asmeniu, jeigu asmeniui buvo suteiktas bedarbio sta […]
9. Darbo rinkai besirengiančiam asmeniui suteikiamas bedarbio statusas, jeigu jis atitinka šio straipsnio 1 ir 2 dalyse nustatytas sąlygas ir atsiranda bent viena iš šių  […]
1) darbo rinkai besirengiantis asmuo yra pasirengęs šio straipsnio 1 dalies 6 punkte nustatyta tvarka ieškoti darbo ar vykdyti savarankišką veiklą;
2) iš dalies ar visiškai pašalintos šio straipsnio 7 dalyje nurodytos įsidarbinimą ribojančios aplinkybės arba jos išnykusios;
3) darbo rinkai besirengiantis asmuo nedalyvauja teikiant siūlomas paslaugas ir (ar) taikant užimtumo didinimo programas ir (ar) pateikia prašymą suteikti jam bedarbio st […]
10. Jeigu Užimtumo tarnyba, vadovaudamasi šio straipsnio 9 dalimi, Lietuvos Respublikos Vyriausybės ar jos įgaliotos institucijos nustatyta tvarka darbo rinkai besirengia […]
11. Darbo rinkai besirengiančio asmens statusas sustabdomas esant šio įstatymo 24 straipsnio 1 dalies 2 punkte nurodytoms aplinkybėms jų buvimo laikotarpiu, kuriam pasiba […]
12. Darbo rinkai besirengiančio asmens statusas panaikinamas ir registracija Užimtumo tarnyboje nutraukiama, atsiradus bent vienai šio įstatymo 24 straipsnio 4 dalies 1–4 […]

### d487f64129d9
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 22 str. 4 d. siunčia į 22 str. 5 d., o 22 str. 5 d. ( užimtumo įstatymas) siunčia atgal į 22 str. 4 d. 4 p.
Reference: „5 dalyje“ at 22 str. 4 d.
The other provision (22 str. 5 d.): Asmenų, kurių bedarbio statusas panaikintas dėl šio įstatymo 24 straipsnio 4 dalies 5–9 punktuose nurodytų aplinkybių, registracija Užimtumo tarnyboje gali būti tęsiama asmens prašymu, jeigu asmens prašymas Lietuvos Respublikos Vyriausybės ar jos įgaliotos institucijos nustatyta tvarka pateikiamas ne vėliau kaip per 3 darbo dienas nuo bedarbio statuso panaikinimo dienos, ir jiems gali būti priskiriamas šio straipsnio 4 dalies 4 punkte nurodytas statusas, o bedarbio statusas pakartotinai jiems ga
Adopted / register number of the citing law: Lietuvos Respublikos užimtumo įstatymas

---

## Lietuvos Respublikos Seimo statutas
Citing article, whole:
142 straipsnis. Piliečių teikiami projektai
>>> ¶1 Piliečių teikiamas įstatymo projektas turi būti pateiktas artimiausiame eilinės Seimo sesijos posėdyje, bet ne anksčiau kaip po 10 darbo dienų nuo jo įregistravimo Seimo posėdžių sekretoriate dienos. Šį projektą pateikia vienas iš piliečių įstatymų leidybos iniciatyvinės grupės koordinatorių arba kitas šios iniciatyvinės grupės įgaliotas asmuo. Piliečių teikiamą įstatymo projektą Seimas privalo svarstyti.

### d3b9ef9198b2
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos Seimo posėdžių sekretoriatas“, kuri paskutinį teisės aktą registre priėmė 2012-06-15
Register: „Lietuvos Respublikos Seimo posėdžių sekretoriatas“ adopted 131 acts, the first 2008-05-28, the last 2012-06-15.
Adopted / register number of the citing law: Lietuvos Respublikos Seimo statutas

---

## LIETUVOS RESPUBLIKOS GYVENTOJŲ PAJAMŲ MOKESČIO Į S T A T Y M A S
Citing article, long: the part in question whole, the rest shortened:
17 straipsnis. Neapmokestinamosios pajamos
1. Neapmokestinamosios pajamos yra šios:
1) pašalpos, kurias, gyventojui mirus, asmuo, su kuriuo gyventojas buvo susijęs darbo santykiais arba jų esmę atitinkančiais santykiais, išmoka jo sutuoktiniui arba vaika […]
2) pašalpos, mokamos iš valstybės ir savivaldybių biudžetų, taip pat Valstybinio socialinio draudimo fondo administravimo įstaigų mokamos nepensinės išmokos, išskyrus lig […]
3) pelno nesiekiančių vienetų pašalpos savo nariams, išmokėtos iš lėšų, sukauptų iš nario mokesčio, išskyrus pašalpas, kurias gauna gyventojai, susiję su šiais vienetais  […]
4) pašalpos stichinių nelaimių atvejais, jeigu jos išmokamos remiantis valstybės arba savivaldybių institucijų sprendimais;
5) Lietuvos Respublikos įstatymuose arba kituose teisės aktuose nustatyto dydžio kompensacijos, įskaitant teisės aktuose nustatytas tiesiogines išmokas pajamų lygiui pala […]
6) kompensacijos, mokamos už žalą ar nuostolius, patirtus dėl karo veiksmų arba buvusio politinio persekiojimo;
7) ne gyvybės draudimo išmokos išlaidoms, nuostoliams ar žalai visiškai ar iš dalies kompensuoti, taip pat nutraukus ne gyvybės draudimo sutartį gyventojui grąžinamos dra […]
8) išmokos pagal gyvybės draudimo sutartis, kurių terminas ne trumpesnis kaip 10 metų ir kurios sudarytos iki 2003 m. sausio 1 d., taip pat nutraukus tokias gyvybės draud […]
9) pasibaigus draudimo sutarties galiojimo terminui gauta gyvybės draudimo išmoka pagal gyvybės draudimo sutartį, kuri sudaryta nuo 2003 m. sausio 1 d. iki 2012 m. gruodž […]
9^1) pasibaigus draudimo sutarties galiojimo terminui gauta gyvybės draudimo išmoka pagal gyvybės draudimo sutartį, kuri sudaryta nuo 2013 m. sausio 1 d. ir kurioje numat […]
10) pasibaigus draudimo sutarties galiojimo terminui gauta gyvybės draudimo išmoka pagal gyvybės draudimo sutartį, sudarytą nuo 2003 m. sausio 1 d., kurioje numatyta, kad […]
11) pasibaigus draudimo sutarties galiojimo terminui gauta gyvybės draudimo išmokų dalis, viršijanti gyvybės draudimo įmokas, sumokėtas pagal gyvybės draudimo sutartį, su […]
12) pasibaigus gyvybės draudimo sutarties, sudarytos nuo 2003 m. sausio 1 d., galiojimo terminui gautos gyvybės draudimo išmokos dalis, lygi pagal šią sutartį sumokėtoms  […]
13) išmokos pagal gyvybės draudimo sutartis, mokamos apdraustojo mirties, sveikatos sužalojimo ar ligos atveju;
14) darbuotojo naudai darbdavio mokamų gyvybės draudimo įmokų pagal gyvybės draudimo sutartį, sudarytą iki 2012 m. gruodžio 31 d., kai draudimo sutarties terminas ne trum […]
14^1) darbuotojo naudai darbdavio mokamų gyvybės draudimo įmokų pagal gyvybės draudimo sutartį, sudarytą nuo 2013 m. sausio 1 d., kai draudimo sutarties terminas ne trump […]
15) gyventojo naudai kitų gyventojų mokamos gyvybės draudimo įmokos pagal gyvybės draudimo sutartis ir pensijų įmokos į pensijų sąskaitą pensijų fonde;
16) pagal iki 2012 m. gruodžio 31 d. sudarytą pensijų kaupimo sutartį iš pensijų fondo gauta pensijų išmoka, jeigu pensijų kaupimo sutarties terminas yra ne trumpesnis ka […]
16^1) iš pensijų fondo gauta pensijų išmoka, jeigu pagal nuo 2013 m. sausio 1 d. sudarytą pensijų kaupimo sutartį šios sutarties terminas yra ne trumpesnis kaip 5 metai i […]
17) pensijos ir rentos, gautos iš Lietuvos Respublikos valstybės, savivaldybių ir Valstybinio socialinio draudimo fondo biudžetų, taip pat iš tarptautinių organizacijų ir […]
18) iš gyvybės draudimą vykdančios draudimo įmonės ar kito pensijų anuitetų mokėjimą reglamentuojančiuose įstatymuose nustatyto pensijų anuitetų mokėtojo gauti pensijų an […]
19) neteko galios nuo 2013-07-13;
20) palūkanų už ne nuosavybės vertybinius popierius (išskyrus asmens, susijusio su gyventoju darbo santykiais ar jų esmę atitinkančiais santykiais, išleistus ne nuosavybė […]
20^1) palūkanos už ne nuosavybės vertybinius popierius (išskyrus asmens, susijusio su gyventoju darbo santykiais ar jų esmę atitinkančiais santykiais, išleistus ne nuosav […]
20^2) palūkanų už vartojimo kreditą, suteiktą per tarpusavio skolinimo platformą Lietuvos Respublikos vartojimo kredito įstatyme ar atitinkamame Europos ekonominės erdvės […]
21) palūkanos už Europos ekonominės erdvės valstybių vyriausybių, taip pat Europos ekonominės erdvės valstybių politinių ar teritorijos administracinių padalinių vertybin […]
22) Europos ekonominės erdvės valstybėse gautos palūkanos už jų bankuose ir kitose kredito įstaigose laikomus indėlius, sutartys dėl kurių sudarytos iki 2013 m. gruodžio  […]
23) pajamos iš žemės ūkio veiklos, jeigu šias pajamas gaunantis gyventojas mokestiniu laikotarpiu neprivalo registruotis ir nėra įregistruotas pridėtinės vertės mokesčio  […]
24) gyventojų pajamos už parduodamas pačių surinktas miško gėrybes (grybus, uogas, riešutus, vaistažoles), neviršijančios 3 000 eurų per mokestinį laikotarpį;
25) pajamos, gautos kaip labdara arba parama Lietuvos Respublikos labdaros ir paramos įstatymo (toliau – Labdaros ir paramos įstatymas) nustatyta tvarka;
26) paveldėjimo būdu gautos pajamos, kurios yra mokesčio objektas pagal Lietuvos Respublikos paveldimo turto mokestį reglamentuojančius teisės aktus; dovanojimo būdu gaut […]
27) ne individualios veiklos turto pardavimo ar kitokio perleidimo nuosavybėn pajamų, gautų pardavus ar kitaip perleidus nuosavybėn šios dalies 28, 30, 53 ir 54 punktuose […]
28) ne individualios veiklos turto pardavimo ar kitokio perleidimo nuosavybėn pajamos, gautos pardavus ar kitaip perleidus nuosavybėn kilnojamąjį daiktą (įskaitant kilnoj […]
29) neteko galios nuo 2013-07-13;
30) pajamų iš finansinių priemonių pardavimo ar kitokio perleidimo nuosavybėn ar išvestinių finansinių priemonių realizavimo, išskyrus tikslinėse teritorijose įsteigtų vi […]
31) sumos turtinei žalai, išskyrus negautas pajamas, atlyginti, teismų priteistos sumos neturtinei žalai atlyginti, taip pat išlaidų, susijusių su socialine, medicinine i […]
32) teismo priteistas arba pagal sutartį gautas išlaikymas;
33) mokyklų studentų ir mokinių stipendijos ir pašalpos, kurioms mokėti naudojamos Lietuvos Respublikos valstybės biudžeto ir savivaldybių biudžetų lėšos; vienetų (išskyr […]
34) mokyklų studentų ir mokinių stipendijos, kurioms mokėti naudojamos Lietuvos Respublikos ir užsienio valstybių įstatymų nustatyta tvarka įsteigtų pelno nesiekiančių vi […]
35) valstybės stipendija ir savivaldybių stipendijos;
36) premijos, skirtos konkurso tvarka iš Lietuvos Respublikos valstybės ar savivaldybių biudžetų, iš užsienio valstybės, jos politinio ar teritorijos administracinio pada […]
TAR pastaba. Įstatymo 17 straipsnio 36 p. nuostatos taikomos apskaičiuojant ir deklaruojant 2025 metų ar vėlesnių mokestinių laikotarpių pajamas.
37) aukšto meistriškumo sporto varžybų prizas, jeigu šį prizą įsteigia ir skiria olimpiniam, paralimpiniam, regos, klausos, judėjimo ar intelekto negalią turinčių asmenų  […]
TAR pastaba. Įstatymo 17 straipsnio 37 p. nuostatos taikomos apskaičiuojant ir deklaruojant 2025 metų ar vėlesnių mokestinių laikotarpių pajamas.
38) loterijų laimėjimai, jeigu juos išmoka Europos ekonominės erdvės valstybių vienetai, kurie šių valstybių teisės aktų nustatyta tvarka moka mokestį nuo loterijų apyvar […]
39) iš asmens, susijusio su gyventoju darbo santykiais ar jų esmę atitinkančiais santykiais, per mokestinį laikotarpį gautų prizų ir dovanų vertė, neviršijanti 200 eurų,  […]
40) šios dalies 37 ir 38 punktuose nenurodyti 200 eurų vertės neviršijantys aukšto meistriškumo sporto varžybų, sporto renginių ir kiti prizai ir laimėjimai, jeigu jie iš […]
TAR pastaba. Įstatymo 17 straipsnio 40 p. nuostatos taikomos apskaičiuojant ir deklaruojant 2025 metų ar vėlesnių mokestinių laikotarpių pajamas.
41) Lietuvos Respublikos teisės aktų nustatyta tvarka politinės kampanijos metu gautos ir šiai kampanijai panaudotos aukos ir dovanos;
42) religinių bendruomenių, bendrijų ir centrų (aukštesniųjų valdymo institucijų) dvasininkų, religinių apeigų patarnautojų ir aptarnaujančio personalo (išskyrus asmenis, […]
43) pavėluoto mokėjimo palūkanos, numatytos atsiskaitymą už žemės ūkio produkciją reglamentuojančiuose Lietuvos Respublikos teisės aktuose;
44) (neteko galios nuo 2009-08-04);
45) jūrininkų už darbą laivo, įregistruoto Europos ekonominės erdvės valstybės jūrų laivų registre, reiso metu gautos pajamos, kaip jos apibrėžtos šio Įstatymo 14 straips […]
46) iš pensijų kaupimo bendrovės gauta pensijų išmoka ar išmoka iš pensijų fondo dalyvio vardu pensijų fonde sukaupto pensijų turto pagal Pensijų kaupimo įstatymą arba ki […]
46^1) pajamos, gautos iš pensijų kaupimo bendrovės pagal Lietuvos Respublikos pensijų kaupimo įstatymo Nr. IX-1691 1, 3, 4, 5, 6, 7, 8, 10, 12, 13, 15, 22, 24, 28, 29, 30 […]
47) iš Europos Bendrijų lėšų gautos su darbo santykiais ar jų esmę atitinkančiais santykiais susijusios pajamos, kurios buvo apmokestintos mokesčiu Europos Bendrijų nauda […]
48) asmenų, Lietuvos Respublikoje išrinktų ar Lietuvos Respublikos valstybės institucijų sprendimu komandiruotų, perkeltų ar kitaip išsiųstų į tarptautines tarpvyriausybi […]
49) įstatymų nustatyto dydžio delspinigiai už išmokų, susijusių su darbo santykiais, pavėluotą mokėjimą;
50) vieneto likvidavimo atveju vieneto dalyvio (gyventojo) turtas (pinigai), kurio šaltinis yra kompensacijos, gautos pagal Europos Sąjungos finansinės paramos Lietuvos R […]
51) pajamas iš žemės ūkio veiklos gaunančių gyventojų gaunamos išmokos, mokamos kooperatinės bendrovės (kooperatyvo) dalyviams (nariams) skirstant šios (šio) kooperatinės […]
52) premijos, kurias inicijuoja pelno nesiekiančios organizacijos, veikiančios Labdaros ir paramos įstatyme nurodytais visuomenei naudingais tikslais, ir kurios yra skiri […]
53) pajamos, gautos pardavus ar kitaip perleidus nuosavybėn Europos ekonominės erdvės valstybėje esantį gyvenamąjį būstą (įskaitant priskirtą žemę), jeigu jame pastaruosi […]
54) pardavus ar kitaip perleidus nuosavybėn Europos ekonominės erdvės valstybėje esantį gyvenamąjį būstą (įskaitant priskirtą žemę), kuriame gyventojo gyvenamoji vieta, d […]
55) 1/4 metinio neapmokestinamojo pajamų dydžio, nurodyto šio įstatymo 20 straipsnio 1 dalies 1 punkte, per mokestinį laikotarpį neviršijančios pajamos, gautos kaip atlyg […]
56) pajamos, gautos už suteiktą pagalbą slaptai bendradarbiaujant su kriminalinės žvalgybos subjektais ar žvalgybos institucijomis;
57) atlyginimas už kompetentingai institucijai Lietuvos Respublikos pranešėjų apsaugos įstatymo nustatyta tvarka pateiktą vertingą informaciją apie pažeidimą;
58) darbuotojo pagal pasirinkimo sandorius iš darbdavio ar su juo susijusio asmens nauda, gauta įsigijus akcijų neatlygintinai ar už lengvatinę kainą, jeigu akcijos įsigy […]
TAR pastaba. 58 punkto nuostatos taikomos pajamoms pagal pasirinkimo sandorius, kurie sudaryti nuo 2020 m. vasario 1 d.
59) pagal tarptautinę teisę specialų statusą turinčio subjekto ar kito subjekto, su kuriuo Lietuvos Respublikos tarptautinis bendradarbiavimas atitinka Lietuvos Respublik […]
TAR pastaba. 17 straipsnio 1 dalies 59 punkto nuostatos taikomos nuo 2022-07-01.
60) atlyginimas už visuomenės poreikiams paimamą žemę ir (ar) kitą turtą, įskaitant visas Lietuvos Respublikos įstatymuose numatytas atlygintinas sumas, susijusias su šio […]
TAR pastaba. 60 punkto nuostatos taikomos pajamoms, gautoms 2026 m. gegužės 1 d. ar vėliau.
61) atlyginimas už valstybei parduodamą žemę ir (ar) kitą turtą, įskaitant Lietuvos Respublikos įstatymuose numatytas visas atlygintinas sumas, susijusias su šio turto pa […]
TAR pastaba. 61 punkto nuostatos taikomos pajamoms, gautoms 2026 m. gegužės 1 d. ar vėliau
2. Šio straipsnio 1 dalies 7, 8, 9, 9^1, 10, 11, 12, 13, 14, 14^1, 15, 16, 16^1, 17, 18, 20, 20^1, 20^2, 23, 24, 27, 28, 30, 32, 33, 34, 36, 39, 40, 42, 46 ir 53 punktuos […]
3. Šio straipsnio 1 dalies 14 punkto lengvata taikoma, kai įmokos mokamos pagal iki 2004 m. balandžio 30 d. sudarytas sutartis, kai įmokų gavėjas nėra tikslinėse teritori […]
4. Šio straipsnio 1 dalies 14^1 punkte nustatyta lengvata taikoma, kai įmokų gavėjas yra vienetas, įregistruotas ar kitaip organizuotas Europos ekonominės erdvės valstybė […]
5. Šio straipsnio 1 dalies 20 ir 20^2 punktuose nustatytos lengvatos nenuolatiniam Lietuvos gyventojui gali būti taikomos tik mokestiniam laikotarpiui pasibaigus, teikian […]
6. Šio straipsnio 1 dalies 9, 9^1 ir 10 punktuose nustatytos lengvatos taikomos, jeigu draudimo sutartyje numatytas naudos gavėjas nesikeitė nuo draudimo sutarties sudary […]
7. Šio straipsnio 1 dalies 20, 20^1, 20^2,^ 21 ir 30 punktų nuostatos netaikomos, jeigu šiuose punktuose nurodytos pajamos gaunamos per investicinę sąskaitą.

### xd9655086e2d
Tool says: a time limit has passed.
Details: terminas 1999-01-01 ankstesnis už priėmimo datą 2002-07-02 | limit: 1999-01-01, adopted: 2002-07-02
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS GYVENTOJŲ PAJAMŲ MOKESČIO Į S T A T Y M A S

---

## Lietuvos Respublikos Konstitucinio Teismo įstatymas
Citing article, whole:
81 straipsnis. Paklausimo sugrąžinimas pareiškėjui
>>> ¶1 Konstitucinio Teismo pirmininkas savo iniciatyva arba teisėjo siūlymu grąžina paklausimą pareiškėjui, jeigu paklausimas arba jo priedai neatitinka šio įstatymo 76 straipsnyje nustatytų reikalavimų.
¶2 Paklausimo grąžinimas neatima teisės kreiptis į Konstitucinį Teismą bendra tvarka, kai bus pašalinti buvę trūkumai.

### f186fb3f0bbd
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“, kuri paskutinį teisės aktą registre priėmė 2013-12-04
Register: „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“ adopted 583 acts, the first 2003-11-10, the last 2013-12-04.
Adopted / register number of the citing law: Lietuvos Respublikos Konstitucinio Teismo įstatymas

---

## Lietuvos Respublikos 2018 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas
Citing article, whole:
5 straipsnis. Valstybės biudžeto asignavimų perskirstymas, asmeniui keičiant studijų programą
1. Asmeniui, kurio studijos yra valstybės finansuojamos, Lietuvos Respublikos mokslo ir studijų įstatymo ir studijų programos keitimo tvarką reglamentuojančių kitų teisės aktų nustatyta tvarka keičiant studijų programą, valstybės biudžeto asignavimų sumos perskirstomos tarp valstybės biudžeto asignavimų valdytojų.
2. Lietuvos Respublikos finansų ministerija valstybės biudžeto asignavimų sumas perskirsto tarp:
1) valstybinių universitetų, kai asmuo pereina iš vieno valstybinio universiteto į kitą;
2) valstybinių universitetų ir Lietuvos Respublikos švietimo ir mokslo ministerijos, kai asmuo pereina iš valstybinio universiteto į nevalstybinę aukštąją mokyklą ar atvirkščiai.
>>> 3. Švietimo ir mokslo ministerija asignavimų sumas perskirsto tarp kolegijų, kai asmuo pereina iš vienos kolegijos į kitą.

### 6cf215be581f
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos švietimo ir mokslo ministerija“, kuri paskutinį teisės aktą registre priėmė 2018-12-27
Register: „Lietuvos Respublikos švietimo ir mokslo ministerija“ adopted 5483 acts, the first 1994-08-26, the last 2018-12-27.
Adopted / register number of the citing law: Lietuvos Respublikos 2018 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas

---

## LIETUVOS RESPUBLIKOS VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO NR. I-549 PAKEITIMO ĮSTATYMO NR. XII-2512 1 IR 3 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Citing article, whole:
5 straipsnis. 1 straipsnyje išdėstyto Lietuvos Respublikos socialinio draudimo pensijų įstatymo 10 straipsnio pakeitimas
Pakeisti 1 straipsnyje išdėstyto Lietuvos Respublikos socialinio draudimo pensijų įstatymo 10 straipsnį ir jį išdėstyti taip:
„10 straipsnis. Laikotarpių įskaitymas į stažą
1. Nuo šio įstatymo įsigaliojimo į stažą įskaitomi visi kalendoriniai metai, jeigu tais metais priskaičiuota pensijų socialinio draudimo įmokų suma (įskaitant kaupiamąją pensijų įmokų dalies sumą) yra ne mažesnė, negu per tuos kalendorinius metus turėjo būti priskaičiuota asmens pensijų socialinio draudimo įmokų suma (įskaitant kaupiamąją pensijų įmokų dalies sumą) nuo tais metais galiojančios minimaliosios mėnesinės algos dirbant pagal darbo sutartį per visus mėnesius sumos. Jeigu yra nustatyti skirtingi šios algos dydžiai, stažui apskaičiuoti taikoma mažiausia pagal dydį minimalioji mėnesinė alga. Jeigu šia tvarka priskaičiuota pensijų socialinio draudimo įmokų suma yra mažesnė, įskaitoma proporcingai mažesnė stažo dalis. Jeigu teisės aktų nustatyta tvarka asmenys mokėjo (už juos turėjo būti mokamos) sumažinto tarifo pensijų socialinio draudimo įmokas, apskaičiuojant stažą už tuos metus, laikoma, kad buvo skaičiuojamos viso patvirtinto tarifo pensijų socialinio draudimo įmokos.
2. Išėjimo į pensiją metais į asmens stažą įskaitomi visi mėnesiai iki išėjimo į pensiją mėnesio, jeigu priskaičiuotų pensijų socialinio draudimo įmokų suma yra ne mažesnė, negu per tuos kalendorinius mėnesius turėjo būti priskaičiuota asmens pensijų socialinio draudimo įmokų suma nuo tais mėnesiais galiojusios minimaliosios mėnesinės algos dirbant pagal darbo sutartį. Priešingu atveju išėjimo į pensiją metų stažas laikomas proporcingai mažesniu.
3. Į stažą taip pat įskaitomas laikas, per kurį asmenys gavo:
1) ligos (įskaitant mokamas darbdavio), motinystės, tėvystės, vaiko priežiūros ar profesinės reabilitacijos socialinio draudimo išmokas, mokamas pagal Lietuvos Respublikos ligos ir motinystės socialinio draudimo įstatymą;
2) ligos dėl nelaimingo atsitikimo darbe arba profesinės ligos socialinio draudimo išmokas, mokamas pagal Lietuvos Respublikos nelaimingų atsitikimų darbe ir profesinių ligų socialinio draudimo įstatymą;
3) nedarbo socialinio draudimo ir dalinio darbo išmokas, mokamas pagal Lietuvos Respublikos nedarbo socialinio draudimo įstatymą.
>>> 4. Šio straipsnio 3 dalyje nurodytų išmokų gavimo laikas į stažą įskaitomas tik įstatymų nustatyta tvarka privalomai draustiems ligos ir motinystės socialiniu draudimu, nelaimingų atsitikimų darbe ir profesinių ligų socialiniu draudimu bei nedarbo socialiniu draudimu (iki 2005 m. sausio 1 d. – socialiniu draudimu nuo nedarbo) asmenims. Įskaitant į stažą šio straipsnio 3 dalyje nurodytus laikotarpius, laikoma, kad nuo šių išmokų buvo skaičiuojamos pensijų socialinio draudimo įmokos pagal pensijų socialinio draudimo įmokų tarifą (įskaitant kaupiamąją pensijų įmoką). Įgyto stažo trukmė apskaičiuojama pagal šio straipsnio 1 dalies nuostatas.
>>> 5. Į stažą, skiriant senatvės pensiją ar netekto darbingumo pensiją pagal šio įstatymo nuostatas, kalendorine trukme, bet ne ilgiau, negu asmuo sukako senatvės pensijos amžių, įskaitomi pagal Lietuvos Respublikos valstybinių socialinio draudimo pensijų įstatymą (toliau – Pensijų įstatymas) ar pagal pensijų įstatymus, galiojusius Lietuvos Respublikoje iki 1994 m. gruodžio 31 d., paskirtų netekto darbingumo (invalidumo) pensijų gavimo metai (ar jų dalis, jeigu pensiją asmuo gavo ne visus metus).
6. Nuo Pensijų įstatymo įsigaliojimo, tai yra nuo 1995 m. sausio 1 d., iki šio įstatymo įsigaliojimo įgytas stažas nustatomas ir apskaičiuojamas pagal teisės aktų nuostatas, galiojusias iki 2017 m. gruodžio 31 d.
>>> 7. Laikotarpiai, buvę iki Pensijų įstatymo įsigaliojimo, tai yra iki 1994 m. gruodžio 31 d., kurie yra prilyginami stažui, skiriant senatvės pensiją ar netekto darbingumo pensiją pagal šio įstatymo nuostatas ir tikslinant iki šio įstatymo įsigaliojimo paskirtų senatvės ir netekto darbingumo (invalidumo) pensijų dydžius (šio įstatymo 50 straipsnis), nurodyti šio įstatymo 2 priede. Šie laikotarpiai į stažą įskaitomi kalendorine trukme.
8. Stažu, įgytu dirbant Lietuvos įmonėse, laikomi šio straipsnio 1, 4, 5, 6 dalyse nurodyti laikotarpiai, šio įstatymo 2 priedo 1.1, 1.3, 2.1, 2.2, 2.3, 2.5, 2.6, 2.9, 2.13, 2.14 papunkčiuose nurodyti draudimo, darbo, tarnybos ir (ar) bendradarbiavimo Lietuvos teritorijoje laikotarpiai, 1.2 papunktyje nurodytų kūrybinių sąjungų narių kūrybinės veiklos laikotarpiai, 2.4 papunktyje nurodyti mokymosi laikotarpiai, 2.10 papunktyje nurodytų pensijų gavimo laikotarpiai, 2.11, 2.12 papunkčiuose nurodyti slaugos laikotarpiai ir būtinosios karinės tarnybos sovietinėje armijoje laikotarpis.
9. Per kalendorinius metus įgytu stažu laikomas šio straipsnio 1, 2, 4, 5, 6 ir 7 dalyse nustatyta tvarka apskaičiuotas stažas. Per kalendorinius metus negali būti įskaityti daugiau kaip vieni stažo metai.
10. Per visus kalendorinius metus įgytas stažas sudedamas. Jis išreiškiamas metais ir skaičiuojamas keturių skaitmenų po kablelio tikslumu.“

### x818b3bc4ccb
Tool says: a time limit has passed.
Details: terminas 2005-01-01 ankstesnis už priėmimo datą 2017-12-12 | limit: 2005-01-01, adopted: 2017-12-12
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO NR. I-549 PAKEITIMO ĮSTATYMO NR. XII-2512 1 IR 3 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

### x0b775e7eafc
Tool says: a time limit has passed.
Details: terminas 1994-12-31 ankstesnis už priėmimo datą 2017-12-12 | limit: 1994-12-31, adopted: 2017-12-12
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO NR. I-549 PAKEITIMO ĮSTATYMO NR. XII-2512 1 IR 3 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

### xbc1caf263c4
Tool says: a time limit has passed.
Details: terminas 1994-12-31 ankstesnis už priėmimo datą 2017-12-12 | limit: 1994-12-31, adopted: 2017-12-12
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO NR. I-549 PAKEITIMO ĮSTATYMO NR. XII-2512 1 IR 3 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

---

## Lietuvos Respublikos aplinkos apsaugos įstatymas
Citing article, whole:
73 straipsnis. Juridinių asmenų atsakomybė už pavojingųjų atliekų šalinimą į jūrą
¶1 Pavojingųjų atliekų šalinimas į jūrą, kai šalinamas mažesnis kaip 0,1 kubinio metro pavojingųjų atliekų kiekis, užtraukia baudą nuo vieno tūkstančio septynių šimtų iki trijų tūkstančių eurų.
¶2 Pavojingųjų atliekų šalinimas į jūrą, kai šalinamas 0,1 kubinio metro ir didesnis, bet mažesnis kaip 1 kubinio metro pavojingųjų atliekų kiekis, užtraukia baudą nuo trijų tūkstančių iki šešių tūkstančių eurų.
¶3 Pavojingųjų atliekų šalinimas į jūrą, kai šalinamas 1 kubinio metro ir didesnis, bet mažesnis kaip 5 kubinių metrų pavojingųjų atliekų kiekis, užtraukia baudą nuo aštuonių tūkstančių iki septyniolikos tūkstančių eurų.
¶4 Pavojingųjų atliekų šalinimas į jūrą, kai šalinamas 5 kubinių metrų ir didesnis, bet mažesnis kaip 7 kubinių metrų pavojingųjų atliekų kiekis, užtraukia baudą nuo dvidešimt keturių tūkstančių iki keturiasdešimt dviejų tūkstančių eurų.
5. Neteko galios nuo 2024-01-01
¶5 Pavojingųjų atliekų šalinimas į jūrą, padarytas pakartotinai, kai šalinamas mažesnis kaip 0,1 kubinio metro pavojingųjų atliekų kiekis, užtraukia baudą nuo trijų tūkstančių iki šešių tūkstančių eurų.
¶6 Pavojingųjų atliekų šalinimas į jūrą, padarytas pakartotinai, kai šalinamas 0,1 kubinio metro ir didesnis, bet mažesnis kaip 1 kubinio metro pavojingųjų atliekų kiekis, užtraukia baudą nuo šešių tūkstančių iki dešimt tūkstančių eurų.
¶7 Pavojingųjų atliekų šalinimas į jūrą, padarytas pakartotinai, kai šalinamas 1 kubinio metro ir didesnis, bet mažesnis kaip 5 kubinių metrų pavojingųjų atliekų kiekis, užtraukia baudą nuo keturiolikos tūkstančių iki trisdešimt tūkstančių eurų.
¶8 Pavojingųjų atliekų šalinimas į jūrą, padarytas pakartotinai, kai šalinamas 5 kubinių metrų ir didesnis, bet mažesnis kaip 7 kubinių metrų pavojingųjų atliekų kiekis, užtraukia baudą nuo keturiasdešimt dviejų tūkstančių iki septyniasdešimt septynių tūkstančių eurų.
10. Neteko galios nuo 2024-01-01
¶9 Už šio straipsnio ketvirtojoje ir devintojoje dalyse numatytus pažeidimus gali būti skiriamas pažeidimo padarymo įrankio ir priemonės, iš kurios ar kuria pavojingos atliekos pašalintos į jūrą, konfiskavimas.
¶10 74^ straipsnis. Juridinių asmenų atsakomybė už neturėjimą su Vyriausybės įgaliotomis institucijomis suderinto teršimo incidentų likvidavimo lokalinio plano
¶11 Neturėjimas su Vyriausybės įgaliotomis institucijomis suderinto teršimo incidentų likvidavimo lokalinio plano, kai pagal Lietuvos Respublikos jūros aplinkos apsaugos įstatymą ir kitus teisės aktus šis planas yra reikalingas, arba šiame plane numatytų aplinkos apsaugos priemonių nevykdymas ar netinkamas vykdymas užtraukia baudą nuo šešių tūkstančių iki dešimt tūkstančių eurų.
¶12 Šio straipsnio 1 dalyje numatytas pažeidimas, padarytas pakartotinai, užtraukia baudą nuo dešimt tūkstančių iki dvidešimt trijų tūkstančių eurų.

### 2a20a6c18edc
Tool says: a number is skipped.
Details: 
Adopted / register number of the citing law: Lietuvos Respublikos aplinkos apsaugos įstatymas

---

## LIETUVOS RESPUBLIKOS ŽEMĖS ĮSTATYMO NR. I-446 13 IR 32 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Citing article, long: the part in question whole, the rest shortened:
1 straipsnis. 13 straipsnio pakeitimas
1. Papildyti 13 straipsnį nauja 3 dalimi:
>>> „3. Sutikimus laikinai naudotis žemės ūkio veiklai vykdyti asmens, pageidaujančio laikinai naudoti žemę, prašymu vieniems metams arba iki sprendimo perleisti juos nuosavybėn, perduoti neatlygintinai naudotis ar išnuomoti priėmimo dienos, tačiau ne ilgiau kaip iki 2026 m. gruodžio 31 d., žemės sklypais nesuformuotais laisvos valstybinės žemės fondo žemės plotais išduoda Nacionalinė žemės tarnyba ir (ar) savivaldybė asmenims, naudojusiems šį laisvos valstybinės žemės fondo žemės plotą iki 2023 m. gruodžio 31 d. pagal Nacionalinės žemės tarnybos išduotame leidime laikinai naudotis valstybine žeme žemės ūkio veiklai vykdyti nurodytas sąlygas. Nacionalinės žemės tarnybos sprendimą dėl pirmiau nurodyto sutikimo išdavimo priima Nacionalinės žemės tarnybos vadovas arba jo įgaliotas viešojo administravimo funkcijas vykdančiame Nacionalinės žemės tarnybos padalinyje vadovaujamas pareigas einantis valstybės tarnautojas. Šiems asmenims atsisakius ar nepareiškus noro laikinai naudoti šią žemę, teisę ją naudoti pirmiau nurodytomis sąlygomis įgyja fiziniai asmenys, įregistravę ūkininko ūkį Ūkininko ūkio įstatymo nustatyta tvarka arba turintys Vyriausybės įgaliotos institucijos nustatytą profesinį pasirengimą ūkininkauti, ir juridiniai asmenys – žemės ūkio produkcijos gamintojai, kurių metinės įplaukos iš prekinės žemės ūkio produkcijos realizavimo sudaro daugiau kaip 50 procentų visų gaunamų pajamų.“
2. Papildyti 13 straipsnį 4 dalimi:
>>> „4. Asmuo, pageidaujantis laikinai naudotis žemės ūkio veiklai vykdyti žemės sklypais nesuformuotu laisvos valstybinės žemės fondo žemės plotu, prašymą leisti laikinai naudotis šiuo žemės plotu pateikia valstybinės žemės patikėtiniui pagal žemės buvimo vietą. Prie prašymo leisti laikinai naudotis žemės sklypais nesuformuotu valstybinės žemės plotu asmuo prideda šios laisvos valstybinės žemės fondo žemės ploto su posūkio taškų koordinatėmis schemą, pasirašytą jos sudarytojo. Jei prašymą teikia asmuo, naudojęs šį laisvos valstybinės žemės fondo žemės plotą iki 2023 m. gruodžio 31 d. pagal Nacionalinės žemės tarnybos išduotą leidimą laikinai naudotis valstybine žeme žemės ūkio veiklai vykdyti, prie prašymo leisti laikinai naudotis žemės sklypais nesuformuotu valstybinės žemės plotu asmuo prideda iki 2023 m. gruodžio 31 d. galiojusio Nacionalinės žemės tarnybos įgalioto asmens patvirtinto įsakymo dėl leidimo laikinai naudotis šiuo plotu kopiją. Sutikimas laikinai naudotis žemės sklypais nesuformuotu valstybinės žemės plotu išduodamas per 10 darbo dienų nuo prašymo gavimo dienos ir per 2 darbo dienas nuo jo išdavimo dienos paskelbiamas sutikimą išdavusio valstybinės žemės patikėtinio interneto svetainėje kartu su suteiktos laikinai naudotis valstybinės žemės schema.“
3. Papildyti 13 straipsnį 5 dalimi:
„5. Jeigu keli vienodą pirmumo teisę turintys asmenys pageidauja laikinai naudotis tuo pačiu laisvos valstybinės žemės fondo žemės plotu, kuriame nesuformuoti žemės sklyp […]
4. Papildyti 13 straipsnį 6 dalimi:
„6. Ekologiniu, archeologiniu ir rekreaciniu požiūriu ypač vertingose teritorijose, esančiose valstybiniuose parkuose ir valstybiniuose draustiniuose, kurių ribas nustato […]
5. Papildyti 13 straipsnį 7 dalimi:
„7. Prie sutikimo laikinai naudotis žemės sklypais nesuformuotu laisvos valstybinės žemės plotu žemės ūkio veiklai vykdyti privalo būti pridedama laisvos valstybinės žemė […]
6. Papildyti 13 straipsnį 8 dalimi:
„8. Mokestis už sutikimu suteiktą laikinai naudoti laisvos valstybinės žemės fondo žemės plotą, kuriame nesuformuoti žemės sklypai, žemės ūkio veiklai vykdyti apskaičiuoj […]
7. Papildyti 13 straipsnį 9 dalimi:
„9. Valstybinės žemės naudotojai privalo naudoti laisvos valstybinės žemės fondo žemės plotą, kuriame nesuformuoti žemės sklypai, žemės ūkio veiklai vykdyti laikydamiesi  […]
8. Papildyti 13 straipsnį 10 dalimi:
„10. Asmuo, kuriam suteikta teisė laikinai naudotis laisvos valstybinės žemės fondo žemės plotu, kuriame nesuformuoti žemės sklypai, žemės ūkio veiklai vykdyti, šios teis […]
1) jis laisvos valstybinės žemės fondo žemės ploto pats nenaudoja arba jį naudoja ne žemės ūkio veiklai;
2) jis nesilaiko sutikime nurodytų specialiųjų žemės naudojimo sąlygų ar kitų apribojimų;
3) jis už naudojimąsi laisvos valstybinės žemės fondo žemės plotu, kuriame nesuformuoti žemės sklypai, žemės ūkio veiklai vykdyti nemoka žemės nuomos mokesčio Vyriausybės […]
4) priimamas valstybinės žemės patikėtinio sprendimas laisvos valstybinės žemės fondo žemės plote suformuoti žemės sklypus ir juos perleisti nuosavybėn, perduoti neatlygi […]
5) nustatoma, kad sutikimas priimtas pažeidžiant teisės aktų nuostatas.“
9. Papildyti 13 straipsnį 11 dalimi:
„11. Sutikimas laikinai naudotis laisvos valstybinės žemės fondo žemės plotu, kuriame nesuformuoti žemės sklypai, žemės ūkio veiklai vykdyti neišduodamas, jeigu valstybin […]
10. Papildyti 13 straipsnį 12 dalimi:
„12. Sutikimų laikinai naudotis laisvos valstybinės žemės fondo žemės plotu, kuriame nesuformuoti žemės sklypai, žemės ūkio veiklai vykdyti sąlygų vykdymą prižiūri ir kon […]
11. Papildyti 13 straipsnį 13 dalimi:
„13. Sutikimas laikinai naudotis laisvos valstybinės žemės fondo žemės plotu, kuriame nesuformuoti žemės sklypai, žemės ūkio veiklai vykdyti, valstybinės žemės patikėtini […]
12. Buvusią 13 straipsnio 3 dalį laikyti 14 dalimi.

### xc67105f3e18
Tool says: a time limit has passed.
Details: terminas 2023-12-31 ankstesnis už priėmimo datą 2024-04-18 | limit: 2023-12-31, adopted: 2024-04-18
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS ŽEMĖS ĮSTATYMO NR. I-446 13 IR 32 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

### x7f9e44ec886
Tool says: a time limit has passed.
Details: terminas 2023-12-31 ankstesnis už priėmimo datą 2024-04-18 | limit: 2023-12-31, adopted: 2024-04-18
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS ŽEMĖS ĮSTATYMO NR. I-446 13 IR 32 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

### xf88a31f1794
Tool says: a time limit has passed.
Details: terminas 2023-12-31 ankstesnis už priėmimo datą 2024-04-18 | limit: 2023-12-31, adopted: 2024-04-18
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS ŽEMĖS ĮSTATYMO NR. I-446 13 IR 32 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

---

## LIETUVOS RESPUBLIKOS SAUGOMŲ TERITORIJŲ ĮSTATYMO NR. I-301 1, 2, 5, 7, 9, 13, 16, 18, 20, 23, 24^1, 25, 27, 29, 30, 31, 32 STRAIPSNIŲ IR PRIEDO PAKEITIMO IR ĮST
Citing article, long: the part in question whole, the rest shortened:
6 straipsnis. 13 straipsnio pakeitimas
Pakeisti 13 straipsnį ir jį išdėstyti taip:
„13 straipsnis. Veiklos valstybiniuose parkuose reglamentavimas
1. Valstybinių parkų apsaugos ir tvarkymo ypatumus nustato šis Įstatymas, Vyriausybės patvirtinti nacionalinių ir regioninių parkų nuostatai, kiti šio Įstatymo 5 straipsn […]
2. Valstybiniuose parkuose draudžiama arba ribojama veikla, galinti pakenkti jų kraštovaizdžiui, gamtos ir nekilnojamosioms kultūros vertybėms, taip pat gamtiniams rekrea […]
1) įrengti sąvartynus;
2) naikinti ir žaloti reljefo formas, hidrografinio tinklo natūralius elementus, istoriškai susiformavusio kultūrinio kraštovaizdžio pobūdžio, urbanistinių ir architektūr […]
3) įrengti naujus gręžinius naftos ir dujų žvalgybai bei gavybai naudingųjų iškasenų šachtas, karjerus, išskyrus atvejus, kai valstybinio parko žemės ūkio funkcinio prior […]
4) sausinti naujus nemelioruotus žemės plotus, ardyti pelkių augalinę dangą, keisti pelkes ir kitas šlapynes ir smėlynus į kitas žemės naudmenas, rekultivuoti baigtus eks […]
5) tvenkti ir reguliuoti upes, keisti, gilinti jų vagas, keisti upių ir ežerų krantų liniją, natūralų upių nuotėkį ir natūralų ežerų vandens lygį, išskyrus atvejus, kai r […]
6) sodinti želdinius, užstojančius istorinę, kultūrinę bei estetinę vertę turinčias panoramas;
7) auginti ir dauginti genetiškai modifikuotus organizmus, augalus ir jų sėklas;
8) naudoti saugomų rūšių individus neturint teisės aktuose nustatyto leidimo ar juos tyčia naikinti arba trikdyti tokiomis formomis, kurios gali sutrukdyti užtikrinti sau […]
9) įrengti saulės šviesos energijos elektrines, išskyrus atvejus, numatytus šio straipsnio 3 dalyje, tiesti antžeminius tranzitinius inžinerinius tinklus, įrengti išorinę […]
3. Statybų valstybiniuose parkuose reglamentavimas:
1) leidžiama statyti naujus statinius, susijusius su valstybinio parko steigimo tikslais, ir kitus statinius, būtinus vykdant veiklą, kurios išimtys nustatytos šio straip […]
2) leidžiama statyti naujus ir rekonstruoti esamus sodybos pastatus ir inžinerinius statinius sodybose. Sodyboje gali būti tik vienas gyvenamosios paskirties pastatas (na […]
3) leidžiama atkurti kultūros paveldo objektus pagal Nekilnojamojo kultūros paveldo apsaugos įstatymą;
4) leidžiama atstatyti identiškus buvusių sodybų pastatus ir jų inžinerinius statinius pirminėse jų stovėjimo vietose pagal išlikusius archyvinius dokumentus: vietovės pl […]
5) leidžiama naujus sodybos pastatus ir inžinerinius statinius statyti buvusios sodybos vietoje, atsižvelgiant į etnografinių regionų architektūros reikalavimus. Jei neįm […]
6) leidžiama remontuoti, rekonstruoti esamus statinius, statyti naujus statinius valstybinio parko planavimo schemoje (ribų ir tvarkymo planuose) ir (ar) savivaldybės ar  […]
>>> 7) draudžiama statyti naujus pastatus statesniuose kaip 15 laipsnių natūraliuose šlaituose, taip pat arčiau kaip 50 metrų nuo šių šlaitų viršutinės ir apatinės briaunos, išskyrus šios dalies 3 ir 4 punktuose nurodytus atvejus arba kai naujų pastatų statybos vieta yra įsiterpusi tarp sodybų, namų valdų, kurių pastatai mažesniais atstumais yra pastatyti iki 1993 m. lapkričio 24 d. Statesniuose kaip 15 laipsnių natūraliuose šlaituose, taip pat arčiau kaip 50 metrų nuo šių šlaitų viršutinės ir apatinės briaunos draudžiama didinti esamų pastatų tūrius, išskyrus atvejus, kai pastatai rekonstruojami taikant etnografiniam regionui būdingus tūrius, formas, kai statomi nauji gyvenamosios paskirties pastato (namo) priklausiniai sukuriant būdingą sodybos planinę struktūrą arba kai valstybinio parko planavimo schemoje (ribų ir tvarkymo planuose) numatyta galimybė padidinti pastatų tūrius;
8) sodybų pastatai statomi laikantis etnografinio regiono architektūros ir sodybų planavimo tradicijų pagal valstybinių parkų planavimo schemose (ribų ir tvarkymo planuos […]
9) buvusios sodybos atstatymo teisė šioje dalyje nustatyta tvarka įgyvendinama taip, kad vietoj vienos buvusios sodybos gali būti atstatoma tik viena sodyba. Sprendimų dė […]
10) leidžiama statyti naujus statinius ir įrenginius, rekonstruoti esamus statinius, siekiant užtikrinti valstybės sienos apsaugą;
11) draudžiama statyti kitus naujus ūkinės veiklos objektus su įrenginiais, kuriems reikalingi taršos integruotos prevencijos ir kontrolės leidimai ar taršos leidimai (iš […]
12) leidžiama įrengti saulės šviesos energijos elektrines, saulės šilumos energijos kolektorius tik ant pastatų stogų ir (ar) pastatų fasadų, kurie nėra matomi nuo gamtos […]
4. Atsižvelgiant į etnografinio regiono architektūros tradicijas, valstybinio parko miestelių ir kaimų architektūros, kraštovaizdžio ypatumus, paveldo objektų, kraštovaiz […]
5. Šioje dalyje nurodytą veiklą vykdyti valstybinio parko ekologinės apsaugos, rekreacinio, gyvenamojo, ūkinio (žemės, miškų ar vandens ūkio) ar kito funkcinio prioriteto […]
1) tiesioginis žemės gelmių geologinis tyrimas tik bendro gelmių pažinimo, kartografavimo ar stebėsenos (monitoringo) tikslais;
2) vienos, ne aukštesnės kaip 25 metrai (matuojant iki aukščiausio konstrukcijų taško), vėjo elektrinės sodyboje ar prie esamų ūkinių pastatų statyba;
3) upių ir ežerų krantų, natūralaus upių nuotėkio ar natūralaus ežerų vandens lygio keitimas, kuris galimas tik neįrengiant užtvankų ir tik įgyvendinant stichinių nelaimi […]
4) miško plotų, nenumatytų savivaldybių teritorijų miškų išdėstymo žemėtvarkos schemose, ir didesnių kaip vieno hektaro ploto sodų ar plantacinių želdinių įveisimas.
6. Valstybiniuose parkuose skatinama veikla, išsauganti ir išryškinanti kraštovaizdį, gamtos ir nekilnojamąsias kultūros vertybes bei atkurianti tradicinius gamtinės ar k […]

### x4d89467c396
Tool says: a time limit has passed.
Details: terminas 1993-11-24 ankstesnis už priėmimo datą 2016-10-18 | limit: 1993-11-24, adopted: 2016-10-18
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS SAUGOMŲ TERITORIJŲ ĮSTATYMO NR. I-301 1, 2, 5, 7, 9, 13, 16, 18, 20, 23, 24^1, 25, 27, 29, 30, 31, 32 STRAIPSNIŲ IR PRIEDO PAKEITIMO IR ĮSTATYMO PAPILDYMO 32^1 STRAIPSNIU ĮSTATYMA

---

## Lietuvos Respublikos įstatymas dėl amnestijos akto
Citing article, whole:
6 straipsnis. Amnestijos taikymo sąlygos asmenims, kuriems šio įstatymo įsigaliojimo dieną dar nėra įsiteisėjęs apkaltinamasis nuosprendis
>>> ¶1 Asmenims, kuriems šio įstatymo įsigaliojimo dieną dar nėra įsiteisėjęs apkaltinamasis nuosprendis, amnestija taikoma, jei nusikaltimas yra padarytas iki 2000 m. vasario 29 d. imtinai. Asmenims, padariusiems trunkamuosius ar tęstinius nusikaltimus, amnestija taikoma tik tada, jei šie nusikaltimai buvo baigti iki 2000 m. vasario 29 d. imtinai.

### x43c87cfc182
Tool says: a time limit has passed.
Details: terminas 2000-02-29 ankstesnis už priėmimo datą 2000-04-11 | limit: 2000-02-29, adopted: 2000-04-11
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos akto

### xdc383b7c5f6
Tool says: a time limit has passed.
Details: terminas 2000-02-29 ankstesnis už priėmimo datą 2000-04-11 | limit: 2000-02-29, adopted: 2000-04-11
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos akto

---

## Lietuvos Respublikos specialiųjų žemės naudojimo sąlygų įstatymas
Citing article, whole:
78 straipsnis. Specialiosios žemės naudojimo sąlygos teriologiniuose, herpetologiniuose ir entomologiniuose draustiniuose
1. Teriologiniuose, herpetologiniuose ir entomologiniuose draustiniuose draudžiama:
1) apsodinti mišku miško laukymes ir aikštes;
2) įrengti automobilių stovėjimo aikšteles;
3) lankytis nuo balandžio 1 d. iki rugpjūčio 1 d., išskyrus atvejus, kai:
a) atliekami žemės ar miškų ūkio darbai;
>>> b) vykdomi draustinio tvarkymo darbai ir jiems vykdyti yra gautas už teriologinio, herpetologinio ar entomologinio draustinio apsaugą atsakingos institucijos pritarimas šio straipsnio [[2 dalyje]] nurodyta tvarka;
c) vykdomi aplinkos tyrimo, aplinkos monitoringo, mokslo tiriamieji darbai ir jiems vykdyti yra gautas už teriologinio, herpetologinio ar entomologinio draustinio apsaugą atsakingos institucijos pritarimas šio straipsnio 2 dalyje nurodyta tvarka;
d) vykdoma aplinkos apsaugos valstybinė kontrolė, saugomų teritorijų kontrolė;
e) lankomi ir (ar) eksploatuojami šiose teritorijose esantys statiniai, taip pat atliekami ekstremaliųjų įvykių ir (ar) avarijų padarinių likvidavimo darbai;
f) nustatytas draudimo lankytis laikotarpis aplinkos ministro įsakymu paankstintas arba pratęstas ne ilgiau kaip 30 dienų;
4) vykdyti entomologiniuose draustiniuose sanitarinius miško kirtimus, išskyrus atvejus, kai jie privalomi pagal aplinkos ministro patvirtintas Miško sanitarinės apsaugos taisykles;
5) įrengti šėryklas kanopiniams žvėrims;
6) įrengti viliojimo vietas kanopiniams žvėrims šio straipsnio 2 dalyje nurodyta tvarka negavus už teriologinio, herpetologinio ar entomologinio draustinio apsaugą atsakingos institucijos pritarimo.
2. Šio straipsnio 1 dalies 3 punkto b, c papunkčiuose ir 6 punkte nurodytą veiklą vykdyti draudžiama, aplinkos ministro nustatyta tvarka negavus už teriologinio, herpetologinio ar entomologinio draustinio apsaugą atsakingos institucijos pritarimo šiai veiklai. Už teriologinio, herpetologinio ar entomologinio draustinio apsaugą atsakinga institucija nepritaria numatomai veiklai, jeigu nurodyti darbai sunaikins ir (ar) sužalos teriologiniame, herpetologiniame ar entomologiniame draustinyje saugomas gamtos vertybes arba neleis jų atkurti, eksponuoti ar tvarkyti.
AŠTUONIOLIKTASIS SKIRSNIS
BOTANINIUOSE-ZOOLOGINIUOSE DRAUSTINIUOSE TAIKOMOS SPECIALIOSIOS ŽEMĖS NAUDOJIMO SĄLYGOS

### 5612c218b908
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 78 str. 1 d. 3 p. siunčia į 78 str. 2 d., o 78 str. 2 d. ( specialiųjų žemės naudojimo sąlygų įstatymas) siunčia atgal į 78 str. 1 d. 3 p.
Reference: „2 dalyje“ at 78 str. 1 d. 3 p.
The other provision (78 str. 2 d.): Šio straipsnio 1 dalies 3 punkto b, c papunkčiuose ir 6 punkte nurodytą veiklą vykdyti draudžiama, aplinkos ministro nustatyta tvarka negavus už teriologinio, herpetologinio ar entomologinio draustinio apsaugą atsakingos institucijos pritarimo šiai veiklai.
Adopted / register number of the citing law: Lietuvos Respublikos specialiųjų žemės naudojimo sąlygų įstatymas

---

## Dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos priėmimą
Citing article, whole:
12 straipsnis. Šis įstatymas taikomas asmenims,
¶1 atliekantiems bausmę Lietuvos Respublikoje ir nuteistiems už
>>> ¶2 nusikaltimus, padarytus iki 1993 m. kovo 11 dienos imtinai, taip
¶3 pat asmenims, kuriuos nuteisė Lietuvos Respublikos teismai už
>>> ¶4 nusikaltimus, padarytus iki 1993 m. kovo 11 d. imtinai.
¶5 Padariusiems trunkamuosius ar tęstinius nusikaltimus asmenims
¶6 amnestija taikoma tik tada, kai jie buvo baigti iki 1993 metų
¶7 kovo 11 dienos imtinai.

### x385829598b8
Tool says: a time limit has passed.
Details: terminas 1993-03-11 ankstesnis už priėmimo datą 1993-06-15 | limit: 1993-03-11, adopted: 1993-06-15
Adopted / register number of the citing law: Dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos priėmimą

### x8447076508b
Tool says: a time limit has passed.
Details: terminas 1993-03-11 ankstesnis už priėmimo datą 1993-06-15 | limit: 1993-03-11, adopted: 1993-06-15
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS Į S T A T Y M A S DĖL AMNESTIJOS PAŽYMINT LIETUVOS RESPUBLIKOS KONSTITUCIJOS PRIĖMIMĄ

---

## LIETUVOS RESPUBLIKOS VALSTYBĖS IR SAVIVALDYBIŲ ĮSTAIGŲ DARBUOTOJŲ DARBO APMOKĖJIMO ĮSTATYMAS
Citing article, whole:
>>> mokamas iki 2016 m. gruodžio 31 d. jiems nustatytas darbo užmokestis (tarnybinis atlyginimas su priedais).

### x6aca8b4a229
Tool says: a time limit has passed.
Details: terminas 2016-12-31 ankstesnis už priėmimo datą 2017-01-17 | limit: 2016-12-31, adopted: 2017-01-17
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS VALSTYBĖS IR SAVIVALDYBIŲ ĮSTAIGŲ DARBUOTOJŲ DARBO APMOKĖJIMO ĮSTATYMAS

### xddf2dd0df8b
Tool says: a time limit has passed.
Details: terminas 2016-12-31 ankstesnis už priėmimo datą 2017-01-17 | limit: 2016-12-31, adopted: 2017-01-17
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS VALSTYBĖS IR SAVIVALDYBIŲ ĮSTAIGŲ DARBUOTOJŲ DARBO APMOKĖJIMO ĮSTATYMAS

---

## Lietuvos Respublikos pelno mokesčio įstatymas
Citing article, long: the part in question whole, the rest shortened:
58 straipsnis. Perėjimo nuo vieneto pelno arba pajamų apskaičiavimo ir
apmokestinimo pagal Juridinių asmenų pelno mokesčio įstatymą bei
Fizinių asmenų pajamų mokesčio laikinojo įstatymo IV skyrių tvarka
1. Jokioms Lietuvos Respublikos juridinių asmenų pelno mokesčio įstatyme bei Lietuvos Respublikos fizinių asmenų pajamų mokesčio laikinajame įstatyme nustatytoms lengvato […]
2. Mokesčio mokėtojams, kuriems iki šio Įstatymo įsigaliojimo dienos buvo taikomos Lietuvos Respublikos juridinių asmenų pelno mokesčio įstatymo 8 straipsnyje ir Lietuvos […]
3. Jeigu po šio Įstatymo įsigaliojimo dienos ilgalaikis materialusis turtas arba kompiuterių programos, kuriems buvo taikoma investicijos lengvata, nustatyta Lietuvos Res […]
4. Ilgalaikio materialiojo turto arba kompiuterių programų, kuriems buvo taikoma investicijos lengvata, nustatyta Lietuvos Respublikos juridinių asmenų pelno mokesčio įst […]
5. Nuo 2002 metų prasidėjusiu mokestiniu laikotarpiu gauti dividendai apmokestinami taikant šiuos pelno mokesčio tarifus:
1) Lietuvos vienetų gaunami dividendai iš kitų Lietuvos ir užsienio vienetų apmokestinami taikant 29 procentų pelno mokesčio tarifą ir šiems dividendams netaikomos šio Įs […]
2) užsienio vienetų iš Lietuvos vienetų gaunami dividendai apmokestinami taikant 29 procentų pelno mokesčio tarifą ir šiems dividendams netaikomos šio Įstatymo 33 straips […]
>>> 6. Jei beviltiškomis laikomų skolų suma susidarė iki šio Įstatymo įsigaliojimo dienos, šio Įstatymo 25 straipsnio 1 dalies nuostatos taikomos tik toms skoloms, kurios buvo įtrauktos į mokesčio mokėtojo realizavimo pajamas, arba jei šių skolų atsiradimas buvo užfiksuotas mokesčio mokėtojo apskaitos dokumentuose ne anksčiau kaip 1996 metais. Tačiau jei beviltiškų skolų suma buvo įtraukta į mokesčio mokėtojo realizavimo pajamas arba šių skolų atsiradimas buvo užfiksuotas mokesčio mokėtojo apskaitos dokumentuose nuo 1996 m. sausio 1 d. iki 1999 m. gruodžio 31 d., beviltiškų skolų suma arba beviltiškoms skoloms tenkanti sąnaudų dalis į vieneto leidžiamus ribojamų dydžių atskaitymus įtraukiama lygiomis dalimis per 5 metus, pradedant 2000 metais prasidėjusiu mokestiniu laikotarpiu.
7. Iš draudimo įmonių (draudikų) gautos draudimo išmokos neapmokestinamos pagal draudimo sutartis, sudarytas iki 2002 m. sausio 1 d.
8. 2002 metais prasidėjusiu mokestiniu laikotarpiu avansinis pelno mokestis, kurį mokesčio mokėtojas privalo sumokėti pagal pateiktą avansinio pelno mokesčio deklaraciją, […]
1) avansinis pelno mokestis už pirmuosius 4 mokestinio laikotarpio mėnesius apskaičiuojamas pagal faktiškai apskaičiuotą pelno (pajamų) mokesčio sumą už mokestinį laikota […]
2) vienetas, kuris įrodo, kad mokestiniu laikotarpiu, prasidėjusiu 2002 metais, jo pajamos yra 25 procentais ir daugiau mažesnės už 2001 metais prasidėjusio mokestinio la […]
3) vienetas gali pasirinkti pelno avansinį mokestį mokėti pagal apskaičiuotą 2002 metais prasidėjusio mokestinio laikotarpio kiekvieno mėnesio pelno mokesčio sumą;
4) mokesčio mokėtojas turi teisę atsižvelgti į pasikeitusį pelno mokesčio tarifą.
9. Avansinio pelno mokesčio deklaracija už pirmuosius keturis 2002 metais prasidėjusio mokestinio laikotarpio mėnesius pateikiama iki mokestinio laikotarpio pirmojo mėnes […]
10. Už 2001 metais prasidėjusį mokestinį laikotarpį pajamų deklaracija arba pelno mokesčio apyskaita kartu su Lietuvos Respublikos buhalterinės apskaitos įstatyme nustaty […]
11. Šio Įstatymo 1 priedėlyje nustatyti nusidėvėjimo arba amortizacijos normatyvai taikomi po šio Įstatymo įsigaliojimo dienos įsigytam ilgalaikiam materialiajam ir nemat […]
12. Vienetai, kurie iki 2002 m. sausio 1 d. pajamas pripažindavo faktišku įplaukų gavimo momentu, tačiau pagal šio Įstatymo nuostatas nebeatitinka pinigų apskaitos princi […]
13. Pagal šio Įstatymo 4 straipsnio nuostatas apmokestinamos palūkanos už Lietuvos vieneto obligacijas, jei jos išleistos po šio Įstatymo įsigaliojimo dienos. Pagal šio Į […]
14. Pagal šio Įstatymo 4 straipsnio nuostatas apmokestinamos palūkanos už Lietuvos Respublikos Vyriausybės ir savivaldybių bei tarptautinių finansų organizacijų, kurių na […]
15. Iki 2003 m. sausio 1 d. neapmokestinamos:
1) palūkanos už Lietuvos Respublikos Vyriausybės ir savivaldybių bei tarptautinių finansų organizacijų, kurių narė yra Lietuvos Respublika ir kurių steigimo sutartys yra  […]
2) pajamos iš Lietuvos Respublikos Vyriausybės ir savivaldybių bei tarptautinių finansinių organizacijų, kurių narė yra Lietuvos Respublika ir kurių steigimo sutartys yra […]
16. Iki atskiro Lietuvos Respublikos Seimo sprendimo laisvųjų ekonominių zonų įmonių, juridinių asmenų, kuriuose dirba riboto darbingumo asmenys, apmokestinamasis pelnas  […]
1) laisvosios ekonominės zonos įmonė, kurioje kapitalo investicijos pasiekė ne mažesnę kaip 1 milijono eurų sumą, 10 mokestinių laikotarpių, pradedant tuo mokestiniu laik […]
2) laisvosios ekonominės zonos įmonė, kurios vidutinis darbuotojų skaičius mokestiniais metais ne mažesnis kaip 20 ir kurioje kapitalo investicijos pasiekė ne mažesnę kai […]
3) juridiniai asmenys, kurių pajamos už pačių pagamintą produkciją sudaro daugiau kaip 50 procentų visų gautų pajamų ir kuriuose dirba riboto darbingumo asmenys, mažina a […]
Riboto darbingumo asmenų dalis tarp visų dirbančių asmenų
Apskaičiuoto pelno mokesčio sumažinimas
Daugiau kaip 50 %
100 %
40–50 %
75 %
30–40 %
50 %
20–30 %
25 %
Asmenų, kuriems taikomas riboto darbingumo asmenų statusas, kategorijas, šių asmenų dalies tarp visų dirbančių asmenų apskaičiavimo metodiką ir šios lengvatos taikymo tva […]
TAR pastaba. 16 dalies nuostatos taikomos po 2017 m. gruodžio 31 d. įregistruotoms laisvosios ekonominės zonos įmonėms. Iki 2018 m. sausio 1 d. įregistruotoms laisvosios  […]
16^1. Šio straipsnio 16 dalies 1 ir 2 punktuose nustatytos mokesčių lengvatos taikomos tokia pačia tvarka ir sąlygomis ir investuotojams, kurie atitinka šio straipsnio 16 […]
TAR pastaba. 16^1 dalies nuostatos taikomos apskaičiuojant 2018 metų ir vėlesnių metų mokestinių laikotarpių pelno mokestį
16^2. Juridinis asmuo, kuris įgyvendina stambų projektą pagal galiojančią iki 2035 m. gruodžio 31 d. sudarytą stambaus projekto investicijų sutartį ir kuris mokestiniais  […]
TAR pastaba. 16^2 dalis taikoma apskaičiuojant ir deklaruojant 2026 metų ir vėlesnių mokestinių laikotarpių pelno mokestį.
16^3. Juridinis asmuo, kuris įgyvendina stambų projektą pagal galiojančią iki 2035 m. gruodžio 31 d. sudarytą stambaus projekto investicijų sutartį ir kuris mokestiniais  […]
TAR pastaba. 16^3 dalis taikoma apskaičiuojant ir deklaruojant 2026 metų ir vėlesnių mokestinių laikotarpių pelno mokestį
17. Vieneto turto arba turtinio komplekso perdavimas pagal nuomos sandorį šio Įstatymo 38 straipsnio numatytais atvejais apskaičiuojant pelno mokestį apmokestinamas kaip  […]
18. Individualių (personalinių) įmonių ir ūkinių bendrijų 2002 metais sumokėtas avansinis pelno mokestis bei išskaičiuotas (ir sumokėtas) prie šaltinio pelno mokestis įsk […]
19. Bankai, kurių nuo 1997 metais prasidėjusio mokestinio laikotarpio pradžios iki 2002 metais prasidėjusio mokestinio laikotarpio pradžios sudaryti specialieji atidėjima […]

### xac978736d58
Tool says: a time limit has passed.
Details: terminas 1999-12-31 ankstesnis už priėmimo datą 2001-12-20 | limit: 1999-12-31, adopted: 2001-12-20
Adopted / register number of the citing law: Lietuvos Respublikos pelno mokesčio įstatymas
