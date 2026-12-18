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

## Lietuvos Respublikos pinigų plovimo ir teroristų finansavimo prevencijos įstatymas
Citing article, whole:
19 straipsnis. Informacijos saugojimas
1. Finansų įstaigos ir kiti įpareigotieji subjektai privalo pildyti šio įstatymo 16 straipsnio 1 dalyje nurodytų pranešimų bei įtartinų piniginių operacijų ir sandorių registracijos žurnalą.
2. Finansų įstaigos privalo pildyti šio įstatymo 9 straipsnio 1 dalies 2–5 punktuose nurodytų kliento atliktų piniginių operacijų žurnalą, išskyrus atvejus, kai finansų įstaigos klientas yra kita finansų įstaiga arba kitos Europos Sąjungos valstybės narės finansų įstaiga.
3. Asmenys, kurie verčiasi ūkine komercine veikla, apimančia prekybą brangakmeniais, tauriaisiais metalais, kilnojamosiomis kultūros vertybėmis, antikvariniais daiktais ar kitu turtu, kurio vertė lygi 10 000 eurų ar ją atitinkančiai sumai užsienio valiuta arba ją viršija, jeigu atsiskaitoma grynaisiais pinigais, privalo pildyti šio įstatymo 9 straipsnio 3 dalyje nurodytų piniginių operacijų žurnalą.
4. Azartinius lošimus organizuojančios bendrovės privalo pildyti šio įstatymo 9 straipsnio 9 dalyje nurodytų asmenų, operacijų ir sandorių registracijos žurnalą.
5. Loterijas organizuojančios bendrovės privalo pildyti šio įstatymo 9 straipsnio 10 dalyje nurodytų asmenų, operacijų ir sandorių registracijos žurnalą.
6. Lietuvos advokatūra privalo pildyti advokatų ar advokatų padėjėjų praneštų jų klientų įtartinų sandorių registracijos žurnalą.
>>> 7. Kriptoturto paslaugų teikėjai privalo pildyti šio įstatymo [[9 straipsnio 1 dalies 2–6 punktuose]] nurodytų kliento atliktų piniginių operacijų registracijos žurnalą.
8. Finansų įstaigos ir kiti įpareigotieji subjektai, išskyrus šio straipsnio 3, 4, 5 ir 6 dalyse nurodytus subjektus, taip pat privalo pildyti šio įstatymo 20 straipsnio 1, 2 ir 3 dalyse nurodytų piniginių ir kriptoturto operacijų registracijos žurnalą.
9. Finansų įstaigos ir kiti įpareigotieji subjektai privalo pildyti klientų, su kuriais sandoriai ar dalykiniai santykiai buvo nutraukti šio įstatymo 18 straipsnyje nurodytomis aplinkybėmis ar kitomis su pinigų plovimo ir (ar) teroristų finansavimo prevencijos tvarkos pažeidimais susijusiomis aplinkybėmis, registracijos žurnalą.
10. Registracijos žurnalų duomenys popierine forma arba elektroninėje laikmenoje saugomi 8 metus nuo sandorių ar dalykinių santykių su klientu pabaigos dienos. Registracijos žurnalų pildymo taisykles nustato Finansinių nusikaltimų tyrimo tarnybos direktorius.
11. Kliento tapatybę patvirtinančių dokumentų kopijos, naudos gavėjo tapatybės duomenys, išmokos gavėjo tapatybės duomenys, tiesioginio vaizdo perdavimo (tiesioginės vaizdo transliacijos) įrašas, kiti duomenys, gauti nustatant kliento tapatybę, sąskaitų ir (ar) sutarčių dokumentai (dokumentų originalai arba elektroninės formos dokumentai, išsaugoti elektronine forma vadovaujantis Popierinių dokumentų atrankos ir jų išsaugojimo elektronine forma tvarkos aprašu) turi būti saugomi 8 metus nuo sandorių ar dalykinių santykių su klientu pabaigos dienos.
12. Dalykinių santykių su klientu korespondencija turi būti saugoma 5 metus nuo sandorių ar dalykinių santykių su klientu pabaigos dienos popierine forma arba elektroninėje laikmenoje.
13. Piniginę operaciją ar sandorį patvirtinantys dokumentai ir duomenys ar kiti juridinę galią turintys dokumentai ir duomenys, susiję su piniginių operacijų atlikimu ar sandorių sudarymu, turi būti saugomi 8 metus nuo piniginės operacijos atlikimo ar sandorio sudarymo dienos.
14. Raštai, kuriais įforminami šio įstatymo 17 straipsnyje nurodyti tyrimo rezultatai, saugomi 5 metus popierine forma arba elektroninėje laikmenoje.
15. Kriptoturto paslaugų teikėjai informaciją, pagal kurią kriptoturto adresą galima susieti su kriptoturto savininko tapatybe, privalo saugoti šio straipsnio 10 dalyje nustatytą terminą.
16. Saugojimo terminai gali būti papildomai pratęsti ne ilgiau kaip 2 metams, kai yra motyvuotas kompetentingos institucijos nurodymas.

Cited law (Lietuvos Respublikos pinigų plovimo ir teroristų finansavimo prevencijos įstatymas), 9 straipsnis today:
9 straipsnis. Kliento ir naudos gavėjo tapatybės nustatymas
1. Finansų įstaigos ir kiti įpareigotieji subjektai, išskyrus asmenis, nurodytus šio straipsnio 3 ir 4 dalyse, privalo imtis priemonių ir nustatyti bei patikrinti kliento ir naudos gavėjo tapatybę:
1) prieš pradėdami dalykinius santykius;
2) prieš atlikdami vienkartines ar kelias tarpusavyje susijusias pinigines operacijas arba sudarydami sandorius, kurių suma lygi arba viršija 15 000 eurų ar ją atitinkančią sumą užsienio valiuta, nesvarbu, ar sandoris atliekamas vienos, ar kelių susijusių operacijų metu, išskyrus atvejus, kai kliento ir naudos gavėjo tapatybė jau yra nustatyta;
3) prieš atliekant valiutos keitimo operacijas (perkant arba parduodant valiutą) grynaisiais pinigais, jeigu perkamų arba parduodamų grynųjų pinigų suma lygi arba viršija 3 000 eurų sumą ar ją atitinkančią sumą užsienio valiuta, nesvarbu, ar sandoris atliekamas vienos, ar kelių susijusių operacijų metu;
4) vykdydami pinigų perlaidų grynaisiais pinigais paslaugas, kai siunčiamų ar gaunamų pinigų suma viršija 600 eurų ar ją atitinkančią sumą užsienio valiuta;
5) vykdydami ir priimdami pinigų pervedimus – vadovaudamiesi Reglamento (ES) 2023/1113 nuostatomis;
6) Neteko galios nuo 2026-01-01
7) kai kyla abejonių dėl anksčiau gautų kliento ir naudos gavėjo tapatybės duomenų teisingumo ar autentiškumo;
8) bet kuriuo kitu atveju, kai kyla įtarimų, kad yra, buvo ar bus vykdoma pinigų plovimo ir (ar) teroristų finansavimo veika.
2. Jeigu piniginės operacijos atlikimo metu galutinė piniginės operacijos suma nėra žinoma, finansų įstaigos ir kiti įpareigotieji subjektai turi nustatyti kliento tapaty […]
3. Asmenys, kurie verčiasi ūkine komercine veikla, apimančia prekybą turtu, kurio vertė lygi arba viršija 10 000 eurų, jeigu atsiskaitoma grynaisiais pinigais, privalo nu […]
4. Jeigu elektroniniams pinigams pagal kredito įstaigų ir elektroninių pinigų įstaigų nustatytas rizikos vertinimo ir valdymo procedūras nustatoma maža pinigų plovimo ir  […]
1) elektroninių pinigų mokėjimo priemonės negalima papildyti arba, jeigu papildyti galima, jai taikoma maksimali 150 eurų dydžio mokėjimo sandorių mėnesinė riba ir elektr […]
2) didžiausia elektroninių pinigų mokėjimo priemonėje saugoma suma neviršija 150 eurų;
3) elektroninių pinigų mokėjimo priemonė yra naudojama tik prekėms ar paslaugoms pirkti;
4) mokėjimo priemonėje saugomi elektroniniai pinigai negali būti finansuojami anoniminiais elektroniniais pinigais;
5) mokėjimo priemonėje saugomi elektroniniai pinigai negali būti išperkami grynaisiais pinigais.
4^1. Lietuvos Respublikoje mokėjimai, atliekami naudojantis trečiosiose valstybėse išduotomis anoniminėmis elektroninių pinigų mokėjimo priemonėmis, vykdomi tik tais atve […]
5. Jeigu pagal finansų įstaigos nustatytas rizikos vertinimo ir valdymo procedūras nustatoma maža pinigų plovimo ir (ar) teroristų finansavimo rizika, finansų įstaigos, a […]
6. Draudimo įmonės, vykdančios gyvybės draudimo veiklą, ir draudimo brokerių įmonės, vykdančios su gyvybės draudimu susijusią draudimo tarpininkavimo veiklą, papildomai n […]
1) surenka pakankamai informacijos apie išmokų gavėjus, kurie nurodomi pagal požymius ar klasę arba kitais būdais, kad įsitikintų, jog galės nustatyti jų tapatybę išmokėd […]
2) fiksuoja konkrečiai įvardyto išmokos gavėjo – fizinio asmens vardą, pavardę, asmens kodą (arba gimimo datą, arba leidimo gyventi Lietuvos Respublikoje numerį) ir pilie […]
7. Visais šio straipsnio 6 dalyje nurodytais atvejais išmokos gavėjo tapatybė turi būti patikrinama, o jeigu nebuvo nustatyta, nustatoma, išmokant išmokas arba išmokos ga […]
8. Finansų įstaigos ir kiti įpareigotieji subjektai, nustatydami klientų – patikos ar į patiką panašios formos subjektų – tapatybę, privalo nustatyti ir patikrinti naudos […]
9. Azartinius lošimus organizuojančios bendrovės papildomai privalo nustatyti (išskyrus atvejus, kai kliento ir naudos gavėjo tapatybė jau yra nustatyta) ir patikrinti kl […]
10. Loterijas organizuojančios bendrovės papildomai privalo nustatyti ir patikrinti kliento tapatybę bei jį registruoti laimėjimo atsiėmimo atveju, kai laimėjimo vertė vi […]
11. Kelių tarpusavyje susijusių piniginių operacijų atveju kliento tapatybė turi būti nustatyta iš karto po to, kai nustatoma, kad kelios piniginės operacijos yra tarpusa […]
1) per parą atlieka kelias pinigų įmokėjimo į sąskaitas operacijas, kurių suma lygi arba viršija 15 000 eurų ar ją atitinkančią sumą užsienio valiuta;
2) per parą atlieka kelias pinigų išėmimo iš sąskaitų operacijas, kurių suma lygi arba viršija 15 000 eurų ar ją atitinkančią sumą užsienio valiuta;
3) per parą atlieka kitas pinigines operacijas arba sudaro sandorius, kurie, finansų įstaigos ar kito įpareigotojo subjekto turimais duomenimis, yra tarpusavyje susiję ir […]
4) šio straipsnio 3 dalyje nurodytu atveju per parą atlieka kelias pinigines operacijas arba sudaro sandorius, kurių suma lygi arba viršija 10 000 eurų ar ją atitinkančią […]
5) per parą atlieka kelias valiutos keitimo (perkant arba parduodant valiutą) grynaisiais pinigais operacijas, kurių suma lygi arba viršija 3 000 eurų ar ją atitinkančią  […]
6) per parą atlieka grynųjų pinigų keitimo į žetonus arba žetonų keitimo į grynuosius pinigus operacijas, kurių suma viršija 1 000 eurų arba ją atitinkančią sumą užsienio […]
7) šio straipsnio 9 dalyje nurodytais atvejais per parą įmoka sumas ar atsiima kelis laimėjimus, kurių suma viršija 1 000 eurų arba ją atitinkančią sumą užsienio valiuta;
8) šio straipsnio 10 dalyje nurodytais atvejais vienu metu atsiima kelis laimėjimus, kurių suma viršija 1 000 eurų arba ją atitinkančią sumą užsienio valiuta;
9) Neteko galios nuo 2026-01-01
10) Neteko galios nuo 2024-12-30
12. Visais atvejais, kai yra nustatoma kliento tapatybė, finansų įstaigos ir kiti įpareigotieji subjektai turi imtis visų atitinkamų, kryptingų ir proporcingų priemonių,  […]
13. Finansų įstaigos ir kiti įpareigotieji subjektai kliento ir naudos gavėjo tapatybės nustatymo metu imasi pagrįstų priemonių, kad suprastų kliento, kuris yra juridinis […]
14. Visais atvejais, kai yra nustatoma kliento ir naudos gavėjo tapatybė, finansų įstaigos ir kiti įpareigotieji subjektai privalo iš kliento gauti informaciją apie klien […]
15. Visais atvejais, kai yra nustatoma kliento ir naudos gavėjo tapatybė, finansų įstaigos ir kiti įpareigotieji subjektai privalo tikrinti kliento ir naudos gavėjo tapat […]
16. Finansų įstaigos ir kiti įpareigotieji subjektai visais atvejais privalo vykdyti nuolatinę kliento dalykinių santykių stebėseną, įskaitant sandorių, kurie buvo sudary […]
16^1. Neteko galios nuo 2024-07-25
16^2. Neteko galios nuo 2024-07-25
16^3. Neteko galios nuo 2024-07-25
17. Siekiant užtikrinti, kad kliento ir naudos gavėjo tapatybės nustatymo metu pateikti dokumentai, duomenys ar informacija yra tinkami ir aktualūs, jie finansų įstaigų i […]
18. Finansų įstaigoms ir kitiems įpareigotiesiems subjektams draudžiama vykdyti sandorius per banko sąskaitas, užmegzti ar tęsti dalykinius santykius, vykdyti sandorius,  […]
19. Šio straipsnio 18 dalis netaikoma notarams, notaro atstovams ir teisę atlikti notarinius veiksmus turintiems asmenims, auditoriams, antstoliams ir antstolio atstovams […]
20. Neteko galios nuo 2024-04-26
21. Finansų įstaigoms draudžiama išduoti anonimines indėlininkų knygeles arba nuomoti anoniminius banko seifus, atidaryti anonimines sąskaitas ar sąskaitas akivaizdžiai f […]
21^1. Kriptoturto paslaugų teikėjui draudžiama atidaryti anonimines sąskaitas ar sąskaitas akivaizdžiai fiktyviais vardais, taip pat atidaryti sąskaitas ar kitaip pradėti […]
22. Jeigu kliento tapatybės nustatymo metu finansų įstaigai ar kitam įpareigotajam subjektui kyla įtarimų, kad atliekama pinigų plovimo ir (ar) teroristų finansavimo veik […]
23. Finansų įstaigos ir kiti įpareigotieji subjektai kliento ir naudos gavėjo tapatybės nustatymo priemones privalo taikyti ne tik naujiems, bet ir esamiems klientams, at […]
24. Finansų įstaigos ir kiti įpareigotieji subjektai nėra atsakingi klientui už sutartinių įsipareigojimų nevykdymą ir žalą, padarytą dėl kliento piniginių operacijų ar s […]

### e1798eeabb4f
Tool says: the cited place of the same law has been repealed.
Details: „9 straipsnio 1 dalies 2–6 punktuose“ → Lietuvos Respublikos pinigų plovimo ir teroristų finansavimo prevencijos įstatymas 9 str. 1 d. 6 p.
Reference: „9 straipsnio 1 dalies 2–6 punktuose“ at 19 str. 7 d.

---

## Lietuvos Respublikos draudimo įstatymas
Citing article, whole:
143 straipsnis. Bankrotas
1. Draudimo ar perdraudimo įmonės bankroto procesą reglamentuoja Lietuvos Respublikos juridinių asmenų nemokumo įstatymas, jei šis įstatymas nenustato kitaip.
2. Draudimo ar perdraudimo įmonės bankroto procesas vyksta tik teismo tvarka. Pareiškimą teismui dėl bankroto bylos iškėlimo pateikia priežiūros institucija. Teismas priežiūros institucijos pareiškimą dėl bankroto bylos iškėlimo išnagrinėja per 7 dienas.
3. Jeigu Juridinių asmenų nemokumo įstatymo nustatyta tvarka pareiškimą dėl draudimo ar perdraudimo įmonės bankroto bylos iškėlimo pateikia kiti asmenys, teismas, prieš priimdamas sprendimą iškelti bankroto bylą, privalo gauti priežiūros institucijos išvadą dėl draudimo ar perdraudimo įmonės nemokumo.
4. Draudimo ar perdraudimo įmonės administratorių pateikdama pareiškimą dėl bankroto bylos iškėlimo draudimo ar perdraudimo įmonei arba teismo prašymu siūlo teismui priežiūros institucija.
>>> 5. Draudimo ar perdraudimo įmonės administratorius atrenkamas pertvarkymo institucijos nustatyta tvarka, vertinant jo kvalifikaciją (išsilavinimo lygį ir pobūdį, ryšį su draudimo ar perdraudimo įmonės veiklos pobūdžiu, žinias apie finansų rinkas, kredito įstaigos apskaitos ir valdymo ypatumus), profesinės veiklos ar darbo patirtį, taip pat ir kredito įstaigų bankroto procesų vykdymo ar panašaus pobūdžio darbo patirtį, gebėjimą užtikrinti sklandžią draudimo ar perdraudimo įmonės bankroto administravimo eigą (planuojamus pasitelkti konkrečiame bankroto procese darbuotojus, padėjėjus, paslaugų teikėjus ir kitus išteklius), nepriekaištingą reputaciją ir nešališkumą, kaip tai apibrėžta Juridinių asmenų nemokumo įstatyme, jam galiojančias poveikio priemones, atsižvelgiant į draudimo ar perdraudimo įmonės turtą, veiklos mastą ir sudėtingumą.
6. Teismas paskiria priežiūros institucijos pasiūlytą administratorių draudimo ar perdraudimo įmonės administratoriumi, jei jis vadovaujantis Juridinių asmenų nemokumo įstatymu gali būti paskirtas nemokumo administratoriumi ir teismui kartu su prašymu paskirti draudimo ar perdraudimo įmonės administratorių yra pateiktas sutikimas – deklaracija, kurio turiniui mutatis mutandis taikomi Juridinių asmenų nemokumo įstatyme nustatyti reikalavimai.
7. Teismo nutartis paskirti draudimo ar perdraudimo įmonės administratorių Lietuvos Respublikos civilinio proceso kodekso nustatyta tvarka gali būti skundžiama teismui.
8. Draudimo ar perdraudimo įmonės administratorius pirmajam kreditorių atstovų komitetui pateikia draudimo ar perdraudimo įmonės bankroto proceso planą, kuriame turi būti nurodyta:
1) numatoma draudimo ar perdraudimo įmonės bankroto proceso trukmė;
2) vykdant draudimo ar perdraudimo įmonės bankroto procesą siekiami pajamų, išlaidų, kreditorių reikalavimų dengimo rodikliai;
3) numatomos pajamos iš draudimo ar perdraudimo įmonės turto realizavimo ir turto realizavimo terminai;
4) draudimo ar perdraudimo įmonės teisminių ginčų prognozė (teisminių ginčų pabaigos terminai, teisminių ginčų kaštų ir naudos analizė);
5) draudimo ar perdraudimo įmonės bankroto procesui administruoti reikalingų išteklių (žmogiškųjų, materialinių, finansinių) prognozė;
6) kita, draudimo ar perdraudimo įmonės administratoriaus nuomone, svarbi informacija.
9. Draudimo ar perdraudimo įmonės administratorius teikia kreditorių atstovų komitetui draudimo ar perdraudimo įmonės bankroto proceso plano įgyvendinimo ataskaitas kreditorių atstovų komiteto nustatyta tvarka.
10. Draudimo ar perdraudimo įmonės bankroto proceso administravimo išlaidas sudaro visos bankroto proceso metu patiriamos išlaidos (išskyrus draudimo ar perdraudimo įmonės ūkinės komercinės veiklos išlaidas):
1) atlygis draudimo ar perdraudimo įmonės administratoriui;
2) su darbo santykiais susijusios išmokos draudimo ar perdraudimo įmonės darbuotojams (įskaitant mokesčius, apskaičiuojamus nuo susijusių su darbo santykiais išmokų), kurie dalyvauja administruojant bankroto procesą, išskyrus darbuotojus, dalyvaujančius draudimo ar perdraudimo įmonės ūkinėje komercinėje veikloje;
3) draudimo ar perdraudimo įmonės audito, turto įvertinimo atlikimo, teisinių ir kitų kreditorių atstovų komiteto patvirtintų ekspertų ar specialistų paslaugų išlaidos;
4) turto išieškojimo, saugojimo, pardavimo, perdavimo išlaidos;
5) draudimo ar perdraudimo įmonės dokumentų sutvarkymo ir saugotinų draudimo ar perdraudimo įmonės dokumentų perdavimo archyvui išlaidos;
6) bylinėjimosi išlaidos, kurias patiria draudimo ar perdraudimo įmonė ir kurias draudimo ar perdraudimo įmonė turi atlyginti kitiems byloje dalyvaujantiems asmenims;
7) organizacinės ir kitos kreditorių atstovų komiteto patvirtintos išlaidos, būtinos bankroto procesui administruoti.
11. Draudimo ar perdraudimo įmonės bankroto proceso administravimo išlaidos, įskaitant ir atlygį draudimo ar perdraudimo įmonės administratoriui, nustatomos ir apmokamos kreditorių atstovų komiteto nustatyta tvarka. Draudimo ar perdraudimo įmonės bankroto proceso administravimo išlaidų sąmata tvirtinama Juridinių asmenų nemokumo įstatyme nustatyta tvarka.
12. Draudimo ar perdraudimo įmonės administratoriaus minimali profesinės civilinės atsakomybės privalomojo draudimo suma yra 300 000 eurų vienam draudžiamajam įvykiui ir 1 000 000 eurų visiems draudžiamiesiems įvykiams per metus. Dėl draudžiamojo įvykio išmokėjus draudimo išmoką ir sumažėjus draudimo sumai, draudimo ar perdraudimo įmonės administratorius privalo per vieną mėnesį apsidrausti profesinę civilinę atsakomybę, kad būtų atkurta privalomoji minimali draudimo suma.
13. Priėmęs sprendimą iškelti bankroto bylą draudimo ar perdraudimo įmonei, teismas per 3 darbo dienas apie tai privalo raštu pranešti priežiūros institucijai.
14. Draudimo ar perdraudimo įmonės bankroto bylos nagrinėjimo metu draudėjų ir kitų kreditorių susirinkimai nešaukiami. Jų interesams atstovauja priežiūros institucijos sudarytas kreditorių atstovų komitetas. Šis komitetas sudaromas iš ne daugiau kaip 15 narių. Į kreditorių atstovų komiteto sudėtį įeina draudėjai, apdraustieji, naudos gavėjai, nukentėję tretieji asmenys (tik įsiteisėjus teismo nutarčiai likviduoti draudimo įmonę dėl bankroto), kiti kreditoriai ir priežiūros institucijos atstovai. Kreditorių atstovų komiteto reglamentą tvirtina priežiūros institucija.
15. Pirmąjį kreditorių atstovų komiteto posėdį šaukia priežiūros institucija arba priežiūros institucijos pavedimu draudimo ar perdraudimo įmonės administratorius.

### 53d3057d75ed
Tool says: a term is said to be defined in a law that does not define it.
Details: Sąvoka „eigą nepriekaištingą reputaciją ir nešališkumą“ apibrėžiama pagal  juridinių asmenų nemokumo įstatymas, bet tarp ten apibrėžtų sąvokų tokios nerasta

---

## Lietuvos Respublikos visuomenės informavimo įstatymas
Citing article, long: the part in question whole, the rest shortened:
39 straipsnis. Reklamai, komerciniams audiovizualiniams pranešimams ir pranešimams žiniasklaidai keliami reikalavimai
1. Reklama, komerciniai audiovizualiniai pranešimai turi būti padorūs, teisingi ir aiškiai atpažįstami. Paslėpta reklama, paslėpti komerciniai audiovizualiniai pranešimai […]
2. Visuomenės informavimo priemonėse draudžiami reklama ir komerciniai audiovizualiniai pranešimai, kuriuose:
1) naudojamos pasąmonę veikiančios technologijos;
2) skleidžiama klaidinanti reklama;
3) žeminamas žmogaus orumas;
4) diskriminuojama ar skatinama diskriminuoti dėl amžiaus, lyties, lytinės orientacijos, etninės priklausomybės, rasės, tautybės, pilietybės, kalbos, kilmės, socialinės p […]
5) skatinamas sveikatai ar saugai pavojingas elgesys, taip pat aplinkos apsaugai ypač žalingas elgesys;
6) reklamuojami tabako gaminiai, elektroninės cigaretės ir (ar) jų pildyklės, rūkomieji žoliniai gaminiai, kaip tai nustatyta Tabako, tabako gaminių ir su jais susijusių  […]
7) reklamuojami alkoholio produktai, kaip tai nustatyta Alkoholio kontrolės įstatyme;
8) reklamuojami tik su receptu įsigyjami vaistiniai preparatai, kaip tai nustatyta Farmacijos įstatyme, ar gydytojų skiriamo gydymo paslaugos, išskyrus specialius leidini […]
9) daromas neigiamas poveikis nepilnamečių psichikos sveikatai, fiziniam, protiniam ar doroviniam vystymuisi, kaip tai nustatyta Nepilnamečių apsaugos nuo neigiamo viešos […]
10) reklamuojami azartiniai lošimai, kaip tai nustatyta Azartinių lošimų įstatyme;
11) reklamuojamos loterijos, kaip tai nustatyta Loterijų įstatyme;
12) pažeidžiami kiti bendrieji reikalavimai reklamai, nustatyti Reklamos įstatyme.
3. Reklamos, komercinių audiovizualinių pranešimų užsakovai neturi teisės daryti įtakos viešosios informacijos turiniui, išskyrus jų pačių užsakomos reklamos, komercinio  […]
4. Asmenys, reguliariai vedantys žinių programas, negali dalyvauti nei reklamoje, nei komerciniuose audiovizualiniuose pranešimuose, nei jų įgarsinti.
5. Televizijos reklamai, anonsui, teleparduotuvei ir televitrinai keliami šie reikalavimai:
1) televizijos reklama ir teleparduotuvė turi būti padorios, neklaidinančios, aiškiai atpažįstamos ir atskirtos nuo programos turinio garsinėmis ir (ar) optinėmis, ir (ar […]
2) televizijos reklama, anonsas ar teleparduotuvė negali būti įterpiami į transliuojamas religines apeigas ir religinio pobūdžio programas;
3) televizijos reklama ir teleparduotuvė turi būti įterpiamos į programas sugrupuotos, ne mažiau kaip po dvi televizijos reklamas ir (ar) teleparduotuves viename intarpe. […]
4) televizijos reklamos, teleparduotuvės intarpams skirtas suminis laikas turi sudaryti ne daugiau kaip 20 procentų laiko per laikotarpį nuo 6 iki 18 valandos ir ne daugi […]
5) televitrinos mažiausia nepertraukiama trukmė turi būti ne trumpesnė kaip 15 minučių. Per parą gali būti transliuojamos ne daugiau kaip 8 televitrinos, o jų bendra truk […]
6) sporto ar kitų renginių, kuriuose daromos natūralios pertraukos, transliavimo metu televizijos reklamos ir (ar) teleparduotuvės intarpai turi būti rodomi tik per minėt […]
7) transliuojant televizijos filmus (išskyrus kelių serijų filmus, serialus ir dokumentinius filmus), kinematografijos kūrinius ir žinių programas, televizijos reklama ir […]
8) transliuojant programas vaikams, televizijos reklama gali būti rodoma vieną kartą per kiekvieną programoje nustatytą ne trumpesnį kaip 30 minučių laikotarpį, jeigu num […]
9) įterpti televizijos reklamą ir (ar) teleparduotuvę į retransliuojamas televizijos programas ar atskiras programas draudžiama;
10) vaistinių preparatų teleparduotuvės, taip pat gydytojų skiriamo gydymo paslaugų teleparduotuvės yra draudžiamos.
6. Televizijos reklamai taikomi ir kituose įstatymuose nustatyti reklamos ir jos skleidimo reikalavimai.
7. Kaip laikomasi šio ir kitų įstatymų nustatytų reikalavimų, taikomų reklamai ir komerciniams audiovizualiniams pranešimams, kontroliuoja Valstybinė vartotojų teisių aps […]
8. Šio įstatymo nuostatos, išskyrus šio įstatymo 37 straipsnio 5 dalyje ir šio straipsnio 5 dalies 1 ir 3 punktuose nurodytus atvejus, mutatis mutandis taikomos televizij […]
9. Audiovizualinės žiniasklaidos paslaugų teikėjai ar jų asociacijos turi priimti elgesio (etikos) kodeksus dėl netinkamų komercinių audiovizualinių pranešimų, kurie įter […]
>>> 10. Reikalavimus, keliamus politinei reklamai, jos žymėjimo ir skleidimo visuomenės informavimo priemonėse tvarką nustato Politinių kampanijų finansavimo ir finansavimo kontrolės įstatymas ir kiti teisės aktai.
11. Atsakomybės už klaidinančios ir neleidžiamos lyginamosios reklamos naudojimo ypatumus ir jos taikymo tvarką nustato Reklamos įstatymas.
12. Visuomenės informavimo priemonėje skleidžiant visą ar tik dalį parengto pranešimo žiniasklaidai turi būti laikomasi šių reikalavimų:
1) jeigu pranešimas žiniasklaidai skleidžiamas neatlygintinai, jis žymimas žodžiais „Pranešimas žiniasklaidai“;
2) jeigu pranešimas žiniasklaidai skleidžiamas atlygintinai, jis žymimas žodžiais „Reklama“ arba „Rėmimas“ (pasirinktinai);
3) visais atvejais nurodomas pranešimo žiniasklaidai rengėjas.

### 524851ab0803
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2022-09-01: Lietuvos Respublikos politinių kampanijų finansavimo ir finansavimo kontrolės įstatymas
Register: the cited law is not in force since 2022-09-01.

---

## Lietuvos Respublikos reklamos įstatymas
Citing article, whole:
18 straipsnis. Biocidinių produktų reklama
>>> ¶1 Draudžiama 2012 m. gruodžio 22 d. Europos Parlamento ir Tarybos reglamento (ES) Nr. 528/2012 dėl biocidinių produktų tiekimo rinkai ir jų naudojimo nuostatų neatitinkanti reklama.
¶2 PENKTASIS SKIRSNIS
¶3 REKLAMOS PRIEŽIŪRA

### x81f8e02b5bf
Tool says: the date of a cited EU act differs from other citations.
Details: cituojamo akto data ar numeris nesutampa | cited: 2012-12-22, key: ['EU', 'reglament', '528/2012'], issuer: draudžiama, dates: {'2012-05-22': 9, '2012-12-22': 1}

---

## Lietuvos Respublikos bausmių vykdymo kodekso patvirtinimo įstatymas. Bausmių vykdymo kodeksas
Citing article, whole:
48 straipsnis. Laisvės atėmimo bausmę atliekančių nuteistųjų teisė steigti kolektyvo tarybas
1. Nuteistieji turi teisę bausmės atlikimo vietose steigti nuteistųjų kolektyvo tarybas, kurių paskirtis – patarti laisvės atėmimo vietų įstaigos direktoriui klausimais, susijusiais su nuteistųjų resocializacija, integracija į visuomenę, užimtumu, sveikatos priežiūra ir priklausomybės ligų gydymu, kalinimo sąlygų gerinimu, buities poreikių užtikrinimu, organizacijos kultūra bei teisiniu reglamentavimu.
2. Nuteistųjų kolektyvo tarybų sudarymo tvarką nustato teisingumo ministras.
3. Nuteistųjų kolektyvo tarybų veiklai vykdyti laisvės atėmimo vietų įstaiga suteikia patalpas, sudaro galimybes nuteistųjų kolektyvų tarybų nariams organizuoti susirinkimus ir bendrauti su nuteistaisiais bei aprūpina jų veiklai vykdyti būtinomis priemonėmis.
4. Nuteistųjų kolektyvų tarybų nariai, vykdydami veiklą, privalo užtikrinti konfidencialumo principo įgyvendinimą ir neatskleisti nuteistųjų asmens ir su bausmės vykdymu susijusių duomenų kitiems asmenims be išankstinio nuteistojo sutikimo.
5. Nuteistųjų kolektyvų tarybų nariai turi teisę:
1) priimti prašymus, skundus ir pasiūlymus iš kitų nuteistųjų;
2) gauti ir rinkti informaciją apie nuteistųjų užimtumo, kalinimo ir buities sąlygas, bendrąjį ugdymą ir profesinį mokymą, maitinimą, sveikatos priežiūros paslaugas;
3) teikti siūlymus dėl nuteistųjų resocializacijos, integracijos į visuomenę, užimtumo, sveikatos priežiūros ir priklausomybės ligų gydymo organizavimo, kalinimo sąlygų gerinimo, buities poreikių užtikrinimo bei teisinio reglamentavimo tobulinimo;
4) pakviesti kitus nuteistuosius į nuteistųjų kolektyvų tarybų posėdžius.
5. Draudžiama persekioti nuteistųjų kolektyvų tarybų narius dėl jų veiklos nuteistųjų kolektyvo tarybose.
6. Nuteistųjų kolektyvų tarybų veikla turi neprieštarauti nuteistųjų resocializacijos, integracijos į visuomenę, užimtumo, tinkamų bausmės atlikimo sąlygų užtikrinimo ir saugumo interesams.

### 0c6d5871af18
Tool says: two units in force carry the same number.
Details: level: part; number(s) printed twice: ['5']

---

## Lietuvos Respublikos elektros energetikos įstatymas
Citing article, long: the part in question whole, the rest shortened:
21^1 straipsnis. Gamintojų įsipareigojimai
1. Gamintojas, pasirašęs šio įstatymo 22 straipsnio 8 dalyje nurodytą ketinimų protokolą, tinklų operatoriui privalo pateikti savo prievolių įvykdymo užtikrinimą, garantu […]
2. Nuo ketinimų protokolo pasirašymo momento tinklų operatorius Pasinaudojimo elektros tinklais tvarkos apraše nustatyta tvarka rezervuoja elektros tinklų pralaidumus, re […]
3. Jeigu gamintojas savo iniciatyva nutraukia pasirašytą ketinimų protokolą arba pasirašo ketinimų protokolą, bet per nustatytą laiką nepateikia savo prievolių įvykdymo u […]
4. Prievolių įvykdymo užtikrinimo dydis, išskyrus dydį, skirtą gamintojo įsipareigojimo įvykdymui pagal Atsinaujinančių išteklių energetikos įstatymo 22 ir (ar) 22^1 straipsnius užtikrinti, apskaičiuojamas dauginant numatytą elektrinės, įskaitant hibridinę elektrinę, leistinos generuoti galios dydį (kW) iš 25 eurų už 1 kW. Kai prie veikiančios atsinaujinančius išteklius naudojančios elektrinės papildomai numatoma įrengti kitą atsinaujinančius išteklius naudojančią elektrinę ir (ar) kaupimo įrenginį, suformuojant hibridinę elektrinę, prievolių įvykdymo užtikrinimo dydis apskaičiuojamas dauginant numatomos įrengti kitos atsinaujinančius išteklius naudojančios elektrinės ir (ar) kaupimo įrenginio numatytą įrengtosios galios dydį (kW) iš 25 eurų už 1 kW.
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
20. Tinklų operatorius pasinaudoja visu gamintojo pateikto prievolių įvykdymo užtikrinimo dydžiu, išskyrus atvejus, kai tokie įsipareigojimai neįvykdomi dėl aplinkybių, k […]
1) gamintojas per leidimo plėtoti elektros energijos gamybos pajėgumus galiojimo laikotarpį, įskaitant galimus jo pratęsimus, arba per Atsinaujinančių išteklių energetiko […]
2) gamintojas neįvykdo ketinimų protokole nustatyto įsipareigojimo pastatyti ar įrengti visas hibridinę elektrinę sudarančias elektrines ir (ar) kaupimo įrenginį ar įreng […]
3) gamintojas per leidimo plėtoti elektros energijos gamybos pajėgumus galiojimo laikotarpį, įskaitant visus galimus jo pratęsimus, pastato ar įrengia hibridinę elektrinę […]
4) leidimas plėtrai ir eksploatacijai panaikinamas Atsinaujinančių išteklių energetikos įstatymo 22 ir (ar) 22^1 straipsniuose numatytais pagrindais;
5) gamintojas atsisako leidimo plėtrai ir eksploatacijai;
6) Taryba Atsinaujinančių išteklių energetikos įstatymo 22 straipsnyje nustatyta tvarka panaikina sprendimą, kuriuo konkurso dalyvis buvo paskelbtas konkurso laimėtoju;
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
26. Tinklų operatorius pasinaudoja gamintojo pateikto prievolių įvykdymo užtikrinimo dydžiu proporcingai nepastatytai ar neįrengtai hibridinės elektrinės įrengtajai galiai, išskyrus atvejus, kai tokie įsipareigojimai neįvykdomi dėl aplinkybių, kurių šis gamintojas negalėjo kontroliuoti ir numatyti ketinimų protokolo ir (ar) elektrinės prijungimo prie elektros tinklų paslaugos sutarties sudarymo metu ir kurioms ar jų pasekmėms atsirasti negalėjo užkirsti kelio, taip pat dėl įstatymų nustatytų kitų aplinkybių, kai nėra šio gamintojo kaltės, jeigu:
1) gamintojas pastato ne visas hibridinę elektrinę sudarančias elektrines ir (ar) energijos kaupimo įrenginį ar įrenginius ir gamintojo planuojamiems įrenginiams prijungti nebuvo suteiktas aukštesnis negu šio įstatymo 31 straipsnio 2^1 dalyje arba šio įstatymo 39 straipsnio 2^1 dalyje nurodytas elektros tinklo pralaidumų prioritetas;
2) gamintojas pastato ar įrengia hibridinę elektrinę, kurios leistina generuoti galia yra mažesnė arba turi būti sumažinta, kad atitiktų šio įstatymo 20^1 straipsnio 2 dalyje nustatytą sąlygą, ir sumažinta leistina generuoti galia yra mažesnė, negu nurodyta ketinimų protokole;
>>> 3) gamintojas pastato ar įrengia mažesnės įrengtosios galios, negu nurodyta ketinimų protokole, hibridinę elektrinę sudarančią elektrinę ir (ar) energijos kaupimo įrenginį ar įrenginius, kai ketinimų protokole nurodyta hibridinės elektrinės leistina generuoti galia nesikeičia, išskyrus šio straipsnio [[4 dalies 3 punkte]] nurodytą atvejį.
27. Kai yra aplinkybių, kurių gamintojas negalėjo kontroliuoti ir numatyti ketinimų protokolo ir (ar) elektrinės prijungimo prie elektros tinklų paslaugos sutarties sudar […]
28. Pagal gamintojo pateiktą prievolių įvykdymo užtikrinimą, išskyrus atvejus, kai prievolių įvykdymo užtikrinimas pateikiamas siekiant dalyvauti Atsinaujinančių išteklių […]

Cited place: in the same article, shown above.

### 456166672434
Tool says: the cited place does not exist in the same law.
Details: „4 dalies 3 punkte“ → Lietuvos Respublikos elektros energetikos įstatymas 21^1 str. 4 d. 3 p.
Reference: „4 dalies 3 punkte“ at 21^1 str. 26 d. 3 p.

---

## Lietuvos Respublikos administracinių nusižengimų kodeksas
Citing article, whole:
517^4 straipsnis. Asmens, įrašyto į civilinio mobilizacinio personalo rezervą, funkcijų neatlikimas ar netinkamas atlikimas, judėjimo laisvės apribojimų pažeidimas mobilizacijos ar karo padėties metu
1. Asmens, įrašyto į civilinio mobilizacinio personalo rezervą, jam nustatytų išvykimo iš Lietuvos Respublikos mobilizacijos ar karo padėties metu reikalavimų nesilaikymas
užtraukia baudą nuo vieno šimto penkiasdešimt iki keturių šimtų eurų.
>>> 2. Šio straipsnio [[1 dalyje]] numatytas administracinis nusižengimas, padarytas pakartotinai,
užtraukia baudą nuo trijų šimtų iki šešių šimtų eurų.
3. Asmens, įrašyto į civilinio mobilizacinio personalo rezervą, jam nustatytų funkcijų neatlikimas ar netinkamas atlikimas mobilizacijos ar karo padėties metu, jeigu dėl to neatsirado sunkių padarinių,
užtraukia baudą asmenims nuo dviejų šimtų iki vieno tūkstančio dviejų šimtų eurų.
4. Šio straipsnio 3 dalyje numatytas administracinis nusižengimas, padarytas pakartotinai,
užtraukia baudą asmenims nuo šešių šimtų iki dviejų tūkstančių šešių šimtų eurų.

Cited place: in the same article, shown above.

OLDER EDITION (2024-05-31) of the cited article:
517^4 straipsnis. Asmens, įrašyto į civilinio mobilizacinio personalo rezervą, funkcijų neatlikimas ar netinkamas atlikimas mobilizacijos ar karo padėties metu
1. Asmens, įrašyto į civilinio mobilizacinio personalo rezervą, jam nustatytų funkcijų neatlikimas ar netinkamas atlikimas mobilizacijos ar karo padėties metu, jeigu dėl to neatsirado sunkių padarinių,
užtraukia baudą asmenims nuo dviejų šimtų iki vieno tūkstančio dviejų šimtų eurų.
2. Šio straipsnio 1 dalyje numatytas administracinis nusižengimas, padarytas pakartotinai,
užtraukia baudą asmenims nuo šešių šimtų iki dviejų tūkstančių šešių šimtų eurų.

OLDER EDITION (2024-05-31) of the citing provision (517^4 str. 2 d.):
2. Šio straipsnio 1 dalyje numatytas administracinis nusižengimas, padarytas pakartotinai,
užtraukia baudą asmenims nuo šešių šimtų iki dviejų tūkstančių šešių šimtų eurų.

### c6dd6da87eb2
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „1 dalyje“ veda į  administracinių nusižengimų kodekso patvirtinimo, įsigalioj 517^4 str. 1 d., bet tekstas, kuris ten buvo 2024-05-31 redakcijoje, dabar yra 517^4 str. 3 d.
Reference: „1 dalyje“ at 517^4 str. 2 d.

---

## Lietuvos Respublikos principinės kariuomenės struktūros 2008 metais, planuojamos principinės kariuomenės struktūros 2013 metais nustatymo ir civilinę krašto aps
Citing article, whole:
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
>>> praneša, kad nuo šio pranešimo oficialaus paskelbimo „Valstybės žiniose“ dienos iki bus paskelbtas Konstitucinio Teismo nutarimas šioje byloje sustabdomas Lietuvos Respublikos Seimo 2008 m. kovo 13 d. rezoliucijos „Dėl Lietuvos kariuomenės organizavimo principų“ (Žin., 2008, Nr. 47-1753) penktosios pastraipos nuostatos „tikslinga pereiti prie profesinės ir savanorių karo tarnybos pagrindu organizuotos Lietuvos kariuomenės“, šeštosios pastraipos nuostatos ta apimtimi, kuria numatoma išsaugoti privalomąją karo tarnybą tik mobilizacijos atveju, o privalomosios pradinės karo tarnybos poreikį persvarstyti kiekvienais metais Seimo sprendimu tvirtinant ribinius karių skaičius, aštuntosios pastraipos nuostatos ta apimtimi, kuria siūloma Vyriausybei teikti Seimui tvirtinti ribinius karių skaičius, nustatomus atsižvelgiant į perėjimo prie profesinės ir savanorių karo tarnybos pagrindu organizuojamos kariuomenės poreikius, Lietuvos Respublikos Vyriausybės 2008 m. birželio 18 d. nutarimu Nr. 620 „Dėl Naujos redakcijos Lietuvos Respublikos karo prievolės įstatymo koncepcijos patvirtinimo“ (Žin., 2008, Nr. 75-2942) patvirtintos Naujos redakcijos Lietuvos Respublikos karo prievolės įstatymo koncepcijos 18 punkto nuostatos „bus nustatytas papildomas naujas privalomosios pradinės karo tarnybos atidėjimo pagrindas, numatantis, kad privalomoji pradinė karo ir alternatyvioji krašto apsaugos tarnyba visiems šauktiniams gali būti atidedama, jeigu atitinkamų metų kariuomenės principinę struktūrą reglamentuojantis įstatymas nustato, jog ribinis privalomosios pradinės karo tarnybos karių skaičius yra 0“, Lietuvos Respublikos Seimo 2008 m. liepos 15 d. priimto Lietuvos Respublikos principinės kariuomenės struktūros 2008 metais, planuojamos principinės kariuomenės struktūros 2013 metais nustatymo ir civilinę krašto apsaugos tarnybą atliekančių statutinių valstybės tarnautojų ribinio skaičiaus patvirtinimo įstatymo (Žin., 2008, Nr. 87-3460) [[3 straipsnio 2 dalies 2 punkto]], taip pat Lietuvos Respublikos Seimo 2008 m. liepos 15 d. priimto Lietuvos Respublikos principinės kariuomenės struktūros 2009 metais, planuojamos principinės kariuomenės struktūros 2014 metais nustatymo ir civilinę krašto apsaugos tarnybą atliekančių statutinių valstybės tarnautojų ribinio skaičiaus patvirtinimo įstatymo (Žin., 2008, Nr. 87-3461) 3 straipsnio 2 dalies 2 punkto galiojimas.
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

Cited place: in the same article, shown above.

### 225dd43ea687
Tool says: the cited place does not exist in the same law.
Details: „3 straipsnio 2 dalies 2 punkto“ → Lietuvos Respublikos principinės kariuomenės struktūros 2008 metais, planuojamos principinės kariuomenės struk 3 str. 2 d. 2 p.
Reference: „3 straipsnio 2 dalies 2 punkto“ at 3 str. 3 d.

---

## Lietuvos Respublikos sveikatos draudimo įstatymo įgyvendinimo įstatymas
Citing article, whole:
2 straipsnis. Pasiūlymai Vyriausybei
¶1 Lietuvos Respublikos Vyriausybė:
1) nustato Valstybinei ir teritorinėms ligonių kasoms asmens sveikatos priežiūros įstaigų kontrolės tvarką;
2) iki 1997 m. balandžio 30 d. priima naujus teisės aktus ir priimtų teisės aktų pakeitimus bei papildymus, būtinus visiškam Sveikatos draudimo įstatymo įgyvendinimui nuo 1997 m. liepos 1 d.;
>>> 3) Sveikatos draudimo įstatymo [[20 straipsnio 3 dalies]] nuostatai įgyvendinti skiria Valstybinei ligonių kasai 10 mln.Lt materialinei bazei sukurti.
¶2 Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
¶3 RESPUBLIKOS PREZIDENTAS ALGIRDAS BRAZAUSKAS

Cited law (Lietuvos Respublikos sveikatos draudimo įstatymas), 20 straipsnis today:
20 straipsnis. Valstybinės ligonių kasos santykiai su finansų įstaigomis
¶1 Finansų įstaigą Lietuvos Respublikoje Valstybinė ligonių kasa privalo pasirinkti konkurso būdu. Konkurso sąlygas nustato Sveikatos apsaugos ministras.

### 05116c332c46
Tool says: the cited place does not exist in the other law.
Details: „20 straipsnio 3 dalies“ → Lietuvos Respublikos sveikatos draudimo įstatymas 20 str. 3 d.
Reference: „20 straipsnio 3 dalies“ at 2 str. 1 d. 3 p.

---

## Lietuvos Respublikos veterinarinių vaistų įstatymas
Citing article, long: the part in question whole, the rest shortened:
2 straipsnis. Pagrindinės šio įstatymo sąvokos
1. Aprašinis veterinarinis vaistas – veterinarijos vaistinėje pagal vaistinio preparato ar veterinarinio vaisto gamybos procesų aprašą ir (ar) farmakopėjos nuostatas gami […]
2. Didmeninė veterinarinių vaistų prekyba – sąvoka atitinka Reglamento (ES) 2019/6 4 straipsnio 36 punkte apibrėžtą sąvoką „didmeninis platinimas“.
3. Ekstemporalusis veterinarinis vaistas – aprašinis arba kartinis veterinarinis vaistas.
4. Ikiklinikinis veterinarinio vaisto tyrimas – sąvoka atitinka Reglamento (ES) 2019/6 4 straipsnio 18 punkte apibrėžtą sąvoką „ikiklinikinis tyrimas“.
5. Kartinis veterinarinis vaistas – veterinarijos vaistinėje pagal veterinarinį receptą gaminamas veterinarinis vaistas, skirtas konkrečiam gyvūnui arba nedidelei gyvūnų  […]
6. Klinikinis veterinarinio vaisto tyrimas – sąvoka atitinka Reglamento (ES) 2019/6 4 straipsnio 17 punkte apibrėžtą sąvoką „klinikinis tyrimas“.
7. Lietuvos Respublikos veterinarinių vaistų registras (toliau – Registras) – valstybės registras, kuriame registruojami veterinariniai vaistai ir tvarkomi jų duomenys.
8. Mažmeninė veterinarinių vaistų prekyba – veterinarinių vaistų pardavimas veterinarijos vaistinėje.
9. Veterinarijos paslauga – už mokestį arba neatlygintinai gyvūnų laikytojui veterinarijos paslaugų teikėjo teikiama paslauga: konsultacija gyvūnų gerovės ir sveikatos kl […]
10. Veterinarijos paslaugų teikėjas – fizinis asmuo arba juridinis asmuo, kita organizacija ar jų padalinys, turintys teisę teikti veterinarijos paslaugas.
11. Veterinarijos vaistinė – vieta, kurioje veterinarinės farmacijos ūkio subjektas vykdo mažmeninę veterinarinių vaistų prekybą ir (ar) ekstemporaliųjų veterinarinių vai […]
12. Veterinarijos vaistinių prekės – gyvūnų sveikatai stiprinti ir išsaugoti, gyvūnams prižiūrėti skirtos prekės, taip pat biocidiniai produktai ir pašarai, kuriais galim […]
13. Veterinarinės farmacijos kvalifikuotas asmuo – fizinis asmuo, turintis veterinarinės farmacijos kvalifikuoto asmens licenciją ir veterinarinių vaistų gamybos, importo […]
14. Veterinarinės farmacijos paslauga – paslauga, apimanti nereceptinių veterinarinių vaistų parinkimą ir pardavimą bei veterinarinių vaistų pagal veterinarinius receptus […]
15. Veterinarinės farmacijos specialistas – veterinarijos vaistinės veiklos licencijos arba didmeninės veterinarinių vaistų prekybos licencijos turėtojo darbuotojas, turi […]
16. Veterinarinės farmacijos ūkio subjektas – fizinis asmuo arba juridinis asmuo, kita organizacija ar jų padalinys, turintys teisę vykdyti veterinarinių vaistų gamybą, i […]
17. Veterinarinės farmacijos vadovas – fizinis asmuo, turintis veterinarinės farmacijos vadovo licenciją ir didmeninės veterinarinių vaistų prekybos ar veterinarijos vais […]
18. Veterinarinės farmacijos veikla – veikla, apimanti:
1) veterinarinių vaistų, veikliųjų medžiagų gamybą, kokybės kontrolę, importą, eksportą;
2) didmeninę veterinarinių vaistų prekybą, veikliųjų medžiagų platinimą;
3) veterinarinių vaistų lygiagrečią prekybą;
4) mažmeninę veterinarinių vaistų prekybą;
5) veterinarinės farmacijos paslaugų teikimą;
6) veterinarinės farmacijos vadovo ir veterinarinės farmacijos kvalifikuoto asmens veiklą;
7) ekstemporaliųjų veterinarinių vaistų gamybą ir kokybės kontrolę.
19. Veterinarinės farmacinės atliekos – nekokybiški, pasibaigusio tinkamumo naudoti laiko, konfiskuoti, surinkti veterinarijos vaistinėse iš gyvūnų laikytojų, falsifikuot […]
20. Veterinarinio vaisto lygiagreti prekyba – kitoje Europos Sąjungos valstybėje narėje registruoto veterinarinio vaisto, kurio kilmė yra tapati Lietuvos Respublikoje jau […]
21. Veterinarinio vaisto registracija – veterinariniam vaistui registruoti pateiktų duomenų, informacijos, dokumentų ir (ar) jų kopijų įvertinimas, sprendimo registruoti  […]
22. Veterinarinio vaisto registracijos numeris – veterinarinio vaisto atpažinimo numeris, suteikiamas įtraukiant veterinarinį vaistą į Lietuvos Respublikos veterinarinių  […]
23. Veterinarinio vaisto registruotojas – fizinis asmuo arba juridinis asmuo, kita organizacija ar jų padalinys, kurio vardu pagal teisės aktų reikalavimus registruotas v […]
24. Veterinarinių vaistų tiekimas rinkai – veterinarinių vaistų pardavimas, laikymas turint tikslą parduoti, siūlymas parduoti ar kitaip perduoti tretiesiems asmenims atl […]
>>> 25. Kitos šiame įstatyme vartojamos sąvokos suprantamos taip, kaip jos apibrėžtos Lietuvos Respublikos farmacijos įstatyme, Lietuvos Respublikos gyvūnų gerovės ir apsaugos įstatyme, Lietuvos Respublikos mokslo ir studijų įstatyme, Lietuvos Respublikos veterinarijos įstatyme, 2012 m. gegužės 22 d. Europos Parlamento ir Tarybos reglamente (ES) Nr. 528/2012 dėl biocidinių produktų tiekimo rinkai ir jų naudojimo, 2016 m. kovo 9 d. Europos Parlamento ir Tarybos reglamente (ES) 2016/429 dėl užkrečiamųjų gyvūnų ligų, kuriuo iš dalies keičiami ir panaikinami tam tikri gyvūnų sveikatos srities aktai („Gyvūnų sveikatos teisės aktas“), ir Reglamente (ES) 2019/6.
ANTRASIS SKIRSNIS
VETERINARINIŲ VAISTŲ REGISTRACIJA, TIEKIMAS RINKAI IR REKLAMA

### x8dfff2ca66c
Tool says: the date of a cited EU act differs from other citations.
Details: cituojamo akto data ar numeris nesutampa | cited: 2016-03-09, key: ['EU', 'reglament', '2016/429'], issuer: rinkai ir jų naudojimo, dates: {'2016-03-09': 1, '2016-03-29': 1}

---

## Lietuvos Respublikos vidaus reikalų, Specialiųjų tyrimų tarnybos, valstybės saugumo, krašto apsaugos, prokuratūros, Kalėjimų departamento, jam pavaldžių įstaigų
Citing article, whole:
6 straipsnis. Neišmokėtosios pensijos dalies išmokėjimo tvarka
>>> 1. Neišmokėtoji pensijos dalis pradedama mokėti 2008 m. liepos 1 d. ir baigiama mokėti 2009 m. birželio 31 d.
2. Neišmokėtoji pensijos dalis išmokama vienkartiniais mokėjimais, pervedant pinigus į jos gavėjo sąskaitą Lietuvos teritorijoje esančiame banke.
3. Neišmokėtoji pensijos dalis išmokama be atskiro prašymo, išskyrus šio straipsnio 4 dalyje nurodytus atvejus.
4. Šio įstatymo 3 straipsnio 1 dalyje nurodytiems asmenims, turintiems teisę gauti neišmokėtąją pensijos dalį ir negaunantiems jokios pareigūnų ir karių valstybinės pensijos, taip pat šio įstatymo 3 straipsnio 2 dalyje nurodytiems asmenims neišmokėtoji pensijos dalis Lietuvos Respublikos Vyriausybės nustatyta tvarka išmokama tik jiems pateikus prašymą išmokėti neišmokėtąją pensijos dalį.
5. Prašymai išmokėti neišmokėtąją pensijos dalį turi būti pateikti iki 2008 m. gegužės 1 d. neišmokėtąją pensijos dalį mokančiai institucijai, kuri nurodytu laikotarpiu mokėjo pensiją asmeniui, atitinkančiam šio įstatymo 3 straipsnio 1 dalyje nustatytas sąlygas. Jei pensiją nurodytu laikotarpiu tokiam asmeniui mokėjo kelios institucijos, prašymai išmokėti neišmokėtąją pensijos dalį turi būti pateikti visoms pensiją mokėjusioms institucijoms.
6. Jei kreipėsi keli asmenys, pagal šio įstatymo 3 straipsnio 2 dalį turintys teisę gauti mirusiam asmeniui priklausančią neišmokėtąją pensijos dalį, neišmokėtoji pensijos dalis jiems išmokama lygiomis dalimis.
7. Ginčai dėl neišmokėtosios pensijos dalies išmokėjimo asmenims, turintiems teisę ją gauti pagal šio įstatymo 3 straipsnio 2 dalį, sprendžiami įstatymų nustatyta tvarka.

### e0bb3d49c682
Tool says: impossible date.
Details: 

---

## Lietuvos Respublikos Seimo statutas
Citing article, whole:
172 straipsnis. Valstybės biudžeto projekto pateikimas
1. Valstybės biudžeto projektas rengiamas Lietuvos Respublikos biudžeto sandaros įstatymo nustatyta tvarka ir laikantis Lietuvos Respublikos fiskalinės sutarties įgyvendinimo konstituciniame įstatyme nustatytų taisyklių.
2. Vyriausybė, sudariusi kitų metų valstybės biudžeto projektą, ne vėliau kaip iki spalio 17 dienos pateikia jį Seimui su duomenimis, kuriais pagrįstas šis projektas.
3. Neteko galios nuo 2026-04-10
4. Neteko galios nuo 2024-06-14
5. Lietuvos bankas ne vėliau kaip per 15 darbo dienų nuo Lietuvos Respublikos tam tikrų metų biudžeto patvirtinimo įstatymo projekto pateikimo Seimui dienos teikia Seimui išvadas dėl valdžios sektoriaus balanso rodiklio poveikio pasitikėjimui finansų sistemos stabilumu ir kainų stabilumui. Komitetai, svarstydami valstybės biudžeto projektą, atsižvelgia į šias Lietuvos banko pateiktas išvadas.
6. Neteko galios nuo 2016-05-07
7. Artimiausiame Seimo posėdyje išklausomas Vyriausybės pranešimas apie valstybės biudžeto projektą.
8. Toliau valstybės biudžeto projektui nagrinėti komitetuose ir frakcijose skiriama ne mažiau kaip 15 dienų. Tuo metu eiliniai Seimo plenariniai posėdžiai nerengiami.
9. Po pateikimo Seimo posėdyje Biudžeto ir finansų komitetas Seimo valdybos nustatyta tvarka Seimo interneto svetainėje skelbia, iki kada Komitete iš suinteresuotų asmenų yra laukiama pasiūlymų ir pastabų dėl valstybės biudžeto projekto.
10. Neteko galios nuo 2024-06-14
>>> 11. Valstybės biudžeto projektas nesvarstomas ir nepriimamas skubos ar ypatingos skubos tvarka, išskyrus atvejus, kai tai būtina nepaprastosios padėties įvedimo tikslams pasiekti ar valstybės gynybai, kitoms gyvybiškai svarbioms valstybės funkcijoms mobilizacijos ar karo padėties metu atlikti. Seimas, priimdamas sprendimą skubos ar ypatingos skubos tvarka svarstyti ir priimti valstybės biudžeto projektą, gali nustatyti kitus, trumpesnius, negu nustatyta šio straipsnio [[3 ir 5 dalyse]], išvadų ir informacijos pateikimo terminus; kiti šiame statute nustatyti įstatymų leidybos terminai nustatomi šio statuto dvidešimt ketvirtajame skirsnyje nustatyta tvarka.
12. Jeigu tam tikrais metais Lietuvai taikoma perviršinio deficito procedūra, Vyriausybės atstovas Biudžeto ir finansų komiteto posėdyje pristato informaciją apie Lietuvos Respublikos tam tikrų metų biudžeto patvirtinimo įstatymo arba jo pakeitimo įstatymo projekte ir (arba) kartu su juo teikiamuose teisės aktų projektuose planuojamas priemones Rekomendacijai pagal SESV 126 straipsnį įgyvendinti. Nepriklausomos fiskalinės institucijos atstovai tame pačiame posėdyje pristato šios institucijos pagal Valstybės kontrolės įstatymo 8 straipsnio 7 dalies 3 punkto nuostatas parengtą ir Seimui pateiktą išvadą dėl grynųjų išlaidų augimo atitikties taisomajam grynųjų išlaidų planui ir dėl perviršinio deficito mažinimo priemonių pakankamumo. Jeigu Vyriausybei atstovaujanti Finansų ministerija, kaip nustatyta Fiskalinės valdysenos įstatymo 11 straipsnio 2 dalies 3 punkte, nesutinka su nepriklausomos fiskalinės institucijos išvada, tame pačiame Biudžeto ir finansų komiteto posėdyje išklausomas ir Vyriausybės atstovo paaiškinimas.
Lietuvos Respublikos Konstitucinis Teismas, Nutarimas
2002-07-11, Žin., 2002, Nr. 72-3080 (2002-07-17)

Cited place: in the same article, shown above.

### 215ace0c3406
Tool says: the cited place of the same law has been repealed.
Details: „3 ir 5 dalyse“ → Lietuvos Respublikos Seimo statutas 172 str. 3 d.
Reference: „3 ir 5 dalyse“ at 172 str. 11 d.
