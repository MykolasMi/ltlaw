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

## Lietuvos Respublikos nacionaliniam saugumui užtikrinti svarbių objektų apsaugos įstatymas
Citing article, whole:
16 straipsnis. Nacionaliniam saugumui užtikrinti svarbių įmonių likvidavimas, bankroto procesas ir turto realizavimas
1. Sprendimas likviduoti nacionaliniam saugumui užtikrinti svarbią įmonę gali būti priimtas tik po to, kai Lietuvos valstybė, atstovaujama Vyriausybės, atsisako pirmumo teise įsigyti nacionaliniam saugumui užtikrinti svarbią įmonę pagal įmonės pirkimo–pardavimo sutartį, šios įmonės 2/3 ar daugiau balsų visuotiniame akcininkų susirinkime suteikiančių akcijų, nekilnojamąjį turtą ir (arba) jai priklausančius nacionaliniam saugumui užtikrinti svarbius įrenginius ir turtą.
2. Nacionaliniam saugumui užtikrinti svarbių įmonių nekilnojamasis turtas ir (arba) joms priklausantys nacionaliniam saugumui užtikrinti svarbūs įrenginiai ir turtas bankroto proceso metu gali būti realizuojami tik po to, kai, vadovaujantis šio straipsnio 7 dalyje nurodytu Vyriausybės patvirtintu tvarkos aprašu, šiame apraše nurodytas subjektas pateikia pasiūlymą Lietuvos valstybei, atstovaujamai Vyriausybės, pirmumo teise įsigyti šioje dalyje nurodytą turtą ir kai Lietuvos valstybė, atstovaujama Vyriausybės, atsisako šiame pasiūlyme nurodytomis sąlygomis įsigyti šioje dalyje nurodytą turtą.
3. Vyriausybė gali pavesti akcinės bendrovės ar uždarosios akcinės bendrovės valstybei priklausančių akcijų valdytojui arba valstybės įmonės savininko teises ir pareigas įgyvendinančiai institucijai užtikrinti, kad tokio valdytojo arba institucijos valdoma įmonė šio straipsnio 1 dalyje nurodytu atveju įsigytų nacionaliniam saugumui užtikrinti svarbią įmonę pagal įmonės pirkimo–pardavimo sutartį, šios įmonės 2/3 ar daugiau balsų visuotiniame akcininkų susirinkime suteikiančių akcijų, nekilnojamąjį turtą ir (arba) jai priklausančius nacionaliniam saugumui užtikrinti svarbius įrenginius ir turtą arba šio straipsnio 2 dalyje nurodytu atveju – nekilnojamąjį turtą ir (arba) nacionaliniam saugumui užtikrinti svarbius įrenginius ir turtą.
4. Pasiūlymas valstybei, atstovaujamai Vyriausybės, šio straipsnio 1 ir 2 dalyse nurodytais atvejais įsigyti nacionaliniam saugumui užtikrinti svarbią įmonę pagal įmonės pirkimo–pardavimo sutartį, šios įmonės 2/3 ar daugiau balsų visuotiniame akcininkų susirinkime suteikiančių akcijų, nekilnojamąjį turtą ir (arba) jai priklausančius nacionaliniam saugumui užtikrinti svarbius įrenginius ir turtą (toliau – pasiūlymas), pateikiamas Vyriausybės kanceliarijai, kuri per 5 darbo dienas nuo pasiūlymo gavimo, pateikdama pasiūlymą ir šio straipsnio 7 dalyje nurodytame Vyriausybės patvirtintame tvarkos apraše nurodytus dokumentus (jeigu tokius dokumentus reikia pateikti kartu su pasiūlymu), kreipiasi į Komisiją dėl išvados, kuria Komisija įvertintų pasiūlymą.
5. Vertindama pasiūlymą Komisija įvertina nacionaliniam saugumui užtikrinti svarbių įmonių, taip pat joms priklausančių ar jų valdomų nacionaliniam saugumui užtikrinti svarbių įrenginių veikimo užtikrinimo reikalingumą ar perleidimo kitai nacionaliniam saugumui užtikrinti svarbiai įmonei galimumą ir galimas grėsmes nacionalinio saugumo interesams, jeigu nebūtų atlikti šie veiksmai. Išvadą dėl pasiūlymo Komisija priima ir Vyriausybei pateikia ne vėliau kaip per 15 darbo dienų nuo kreipimosi ir pasiūlymo gavimo iš Vyriausybės.
6. Vyriausybė, papildomai įvertinusi pasiūlyme nurodytų nacionaliniam saugumui užtikrinti svarbių įmonių, taip pat joms priklausančių ar jų valdomų nacionaliniam saugumui užtikrinti svarbių įrenginių veikimo užtikrinimo reikalingumą ar perleidimo kitai nacionaliniam saugumui užtikrinti svarbiai įmonei galimumą ir galimas grėsmes nacionalinio saugumo interesams, jeigu nebūtų atlikti šie veiksmai, taip pat įvertinusi šio straipsnio 5 dalyje nurodytą Komisijos išvadą, sprendimą dėl nacionaliniam saugumui užtikrinti svarbios įmonės pagal įmonės pirkimo–pardavimo sutartį, šios įmonės 2/3 ar daugiau balsų visuotiniame akcininkų susirinkime suteikiančių akcijų, nekilnojamojo turto ir (arba) jai priklausančių nacionaliniam saugumui užtikrinti svarbių įrenginių ir turto įsigijimo priima ne vėliau kaip per 20 darbo dienų nuo šio straipsnio 4 dalyje nurodytos Komisijos išvados gavimo dienos. Siekiant nustatyti įsigyjamo turto vertę, šioje dalyje nurodytas terminas Vyriausybės sprendimu gali būti pratęstas 10 darbo dienų.
>>> 7. Šio straipsnio 1 ir 2 dalyse nurodytais atvejais šiose dalyse nurodytos pirmumo teisės įgyvendinimo, pasiūlymo ir su pasiūlymu pateiktinų dokumentų pateikimo (nurodant, kokius dokumentus reikia pateikti), pasiūlyme įsigyti siūlomo turto vertės nustatymo atlikimo arba neatlikimo atvejų ir pagrindų, įsigijimo ir atsisakymo įsigyti nacionaliniam saugumui užtikrinti svarbią įmonę pagal pirkimo–pardavimo sutartį, nacionaliniam saugumui užtikrinti svarbioje įmonėje 2/3 ar daugiau balsų visuotiniame akcininkų susirinkime suteikiančių akcijų, šios nacionaliniam saugumui užtikrinti svarbios įmonės nekilnojamąjį turtą arba jai priklausančius nacionaliniam saugumui užtikrinti svarbius įrenginius ir turtą (nurodant sprendimo įsigyti arba atsisakymo įsigyti atvejus), kiek to nereglamentuoja Lietuvos Respublikos turto ir verslo vertinimo pagrindų įstatymas, tvarką nustato Vyriausybė.
8. Šio straipsnio 1 ir 2 dalies nuostatos netaikomos pirmos kategorijos nacionaliniam saugumui užtikrinti svarbių įmonių, kurių teisinė forma yra valstybės įmonė arba savivaldybės įmonė, likvidavimui ir bankrotui bei jų turto realizavimui.

### 20e5dd6b22c8
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2026-05-01: Lietuvos Respublikos turto ir verslo vertinimo pagrindų įstatymas
Register: the cited law is not in force since 2026-05-01.

---

## Lietuvos Respublikos su nekilnojamuoju turtu susijusio kredito įstatymas
Citing article, whole:
34 straipsnis. Kredito davėjo finansinių ataskaitų rinkiniai
>>> 1. Jeigu pagal Įmonių atskaitomybės įstatymą kredito davėjas privalo sudaryti metinius finansinių ataskaitų rinkinius, jie turi būti audituoti.
2. Metinių finansinių ataskaitų rinkinio sudarymui, finansiniam auditui ir jo atlikimo tvarkai mutatis mutandis taip pat taikomi Lietuvos Respublikos audito įstatyme ir Finansų įstaigų įstatyme nustatyti reikalavimai.

### 36ef5d50ffd7
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2024-07-01: Lietuvos Respublikos įmonių atskaitomybės įstatymas
Register: the cited law is not in force since 2024-07-01.

---

## Civilinio proceso kodeksas
Citing article, whole:
631 straipsnis. Vykdomųjų dokumentų grąžinimas
1. Vykdomasis dokumentas, pagal kurį išieškojimas nebuvo vykdomas arba buvo nevisiškai įvykdytas, yra grąžinamas išieškotojui:
1) išieškotojo prašymu;
2) jeigu skolininkas neturi turto ar pajamų, iš kurių gali būti išieškoma, išskyrus šio Kodekso 629 straipsnio 1 dalies 11 punkte nurodytą atvejį;
3) Neteko galios nuo 2024-04-01
4) jeigu nėra skolininko turto ir išieškotojo nurodytu adresu skolininkas negyvena ar nedirba, išskyrus šio Kodekso 620 straipsnio 1 dalyje numatytus atvejus, arba jeigu nežinoma juridinio asmens buveinė;
5) jeigu išieškotojas savo veiksmais sprendimo įvykdymą padaro neįmanomą;
6) jeigu skolininkas neturi kito turto, išskyrus paskutinį būstą, kuriame gyvena, ir išieškoti iš šio būsto draudžiama pagal šio Kodekso 663 straipsnio 3 dalies nuostatas;
7) jeigu antstolis nusišalino ar buvo nušalintas;
8) jeigu vykdymo veiksmai turi būti atliekami kito antstolio veiklos teritorijoje (šio Kodekso 590 straipsnio 5 dalis);
9) nustačius, kad skolininkas Lietuvos Respublikos teritorijoje negyvena, nedirba ir neturi turto ar pajamų.
>>> 2. Šio straipsnio [[1 dalies 2, 3, 4 ir 5 punktuose]] nurodytais atvejais antstolis surašo Sprendimų vykdymo instrukcijoje nustatytos formos aktą.
3. Vykdomojo dokumento grąžinimas išieškotojui per įstatymų nustatytą terminą netrukdo iš naujo pateikti šį dokumentą vykdyti.
4. Grąžindamas vykdomąjį dokumentą, išskyrus šio straipsnio 1 dalies 7 ir 8 punktuose nurodytus atvejus, antstolis panaikina visas priemones, kurių buvo imtasi išieškojimui įvykdyti.
5. Jeigu yra šiame Kodekse numatyti pagrindai grąžinti vykdomąjį dokumentą išieškotojui, tačiau nežinoma jo buvimo vieta, vykdomasis dokumentas grąžinamas jį išdavusiai institucijai.
6. Įvykdyti vykdomieji dokumentai grąžinami juos išdavusiai institucijai.
7. Rašytinis vykdomasis dokumentas grąžinamas pasirašytinai arba registruotąja pašto siunta.

Cited place: in the same article, shown above.

### e5377b8be3c6
Tool says: the cited place of the same law has been repealed.
Details: „1 dalies 2, 3, 4 ir 5 punktuose“ → Lietuvos Respublikos civilinio proceso kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo įstatymas. Civilinio 631 str. 1 d. 3 p.
Reference: „1 dalies 2, 3, 4 ir 5 punktuose“ at 631 str. 2 d.

---

## Lietuvos Respublikos akcinių bendrovių "Būtingės nafta", "Mažeikių nafta" ir "Naftotiekis" reorganizavimo įstatymas
Citing article, whole:
**4 straipsnis. Reikalavimai akcijų paketų savininkams
¶1 *1. Valstybė turi pirmumo teisę įsigyti kitų akcininkų, kuriems nuosavybės teise priklauso ne mažiau kaip 1 procentas po reorganizavimo tęsiančios veiklą akcinės bendrovės „Mažeikių nafta“ akcijų, parduodamas ar kitaip perleidžiamas šios bendrovės akcijas. Vyriausybė turi teisę nustatyti tokią pat pirmumo teisę ir strateginiam investuotojui. Laikotarpis, kurio metu valstybė turi teisę pirmumo teise įsigyti akcinės bendrovės „Mažeikių nafta“ akcijų iš strateginio investuotojo, ir tokios teisės įgyvendinimo tvarka nustatoma Vyriausybės ir strateginio investuotojo sutartyje. Sutartyje su Vyriausybe nustatyta tvarka strateginis investuotojas turi teisę perleisti jam nuosavybės teise priklausančias akcinės bendrovės „Mažeikių nafta“ akcijas įmonėms, kurių visos akcijos ir (ar) kapitalas nuosavybės teise (tiesiogiai ar netiesiogiai) priklauso strateginiam investuotojui.
¶2 ***2. Vyriausybės ir strateginio investuotojo sutartyse, kurių šalimi taip pat gali būti asmuo, įsigysiantis akcinės bendrovės „Mažeikių nafta“ akcijų pagal šio įstatymo 3 straipsnio 2 dalį, gali būti nustatyta tokia tvarka, pagal kurią tokių sutarčių šalys ir (ar) jų teisių perėmėjai pagal įstatymus ir (ar) sutartis, įskaitant bet kurį ir visus paskesnius teisių perėmėjus, perleis joms nuosavybės teise priklausančias akcinės bendrovės „Mažeikių nafta“ akcijas ar jų įsigis, įsigis naujai išleidžiamų akcinės bendrovės „Mažeikių nafta“ akcijų arba įgyvendins pirmumo teisę įsigyti valstybei nuosavybės teise priklausančių akcinės bendrovės „Mažeikių nafta“ akcijų. Sudarant šias sutartis ir įgyvendinant jų nuostatas, Valstybės ir savivaldybių turto privatizavimo įstatymas bei Vertybinių popierių rinkos įstatymo 19 straipsnio nuostatos netaikomos.
¶3 *Pastaba. Pripažinti, kad Lietuvos Respublikos akcinių bendrovių “Būtingės nafta”, “Mažeikių nafta” ir “Naftotiekis” reorganizavimo įstatymo **4 straipsnio 2 dalies nuostata, kad valstybė, o Lietuvos Respublikos Vyriausybės sprendimu - ir strateginis investuotojas turi pirmumo teisę įsigyti kitų akcininkų, kuriems nuosavybės teise priklauso ne mažiau kaip 1 procentas po reorganizavimo tęsiančios veiklą akcinės bendrovės “Mažeikių nafta” akcijų, parduodamas ar kitaip perleidžiamas šios bendrovės akcijas, ta apimtimi, kuria ribojama akcininkų teisė kitaip perleisti akcijas, prieštarauja Lietuvos Respublikos Konstitucijos 23 straipsniui.
¶4 Lietuvos Respublikos Konstitucinis Teismas, Nutarimas
2000.10.18, Žin., 2000, Nr. 88-2724 (2000.10.20)
¶5 **Pastaba. 2001 m. rugpjūčio 2 d. Įstatymas Nr. IX-480 4 straipsnio 1 dalį pripažino netekusia galios, buvusias 4 straipsnio 2 ir 3 dalis laiko atitinkamai 1 ir 2 dalimis.
>>> ¶6 ***Pastaba. Pripažinti, kad Lietuvos Respublikos akcinių bendrovių „Būtingės nafta“, „Mažeikių nafta“ ir „Naftotiekis“ reorganizavimo įstatymo [[4 straipsnio 2 dalis]] (2002 m. birželio 4 d. redakcija) ta apimtimi, kuria nėra nustatyta kitų priemonių smulkiųjų akcininkų nuosavybės teisėms apsaugoti, turinčių kompensuoti praradimus, kuriuos jie gali patirti dėl to, kad sudarant ir įgyvendinant šioje dalyje nurodytas sutartis netaikomos Lietuvos Respublikos vertybinių popierių rinkos įstatymo 19 straipsnio nuostatos, prieštarauja Lietuvos Respublikos Konstitucijos 23 straipsnio 2 daliai, konstituciniam teisinės valstybės principui.
¶7 Lietuvos Respublikos Konstitucinis Teismas, Nutarimas
¶8 2005-12-12, Žin., 2005, Nr. 146-5332 (2005-12-15)
¶9 Lietuvos Respublikos Konstitucinis Teismas, Nutarimas
2000.10.18, Žin., 2000, Nr.88-2724 (2000.10.20)
¶10 Lietuvos Respublikos Konstitucinis Teismas, Nutarimas
¶11 2005-12-12, Žin., 2005, Nr. 146-5332 (2005-12-15)

Cited place: in the same article, shown above.

### 81253c2e516c
Tool says: the provision refers to itself.
Details: 4 str. 2 d. nurodo pats save: „4 straipsnio 2 dalis“ veda į 4 str. 2 d.
Reference: „4 straipsnio 2 dalis“ at 4 str. 2 d.

---

## Lietuvos Respublikos valstybės ir savivaldybių turto privatizavimo įstatymas
Citing article, whole:
1 straipsnis. Pagrindinės sąvokos
¶1 Šiame įstatyme vartojamos sąvokos:
¶2 privatizavimas – valstybės ir savivaldybių turto (akcijų, akcijų paketų ar kitokio turto) perleidimas privatizavimo subjektų nuosavybėn pagal šiame įstatyme nustatyta tvarka sudarytus privatizavimo sandorius, taip pat valstybės (savivaldybės) kontroliuojamų įmonių kontrolės perdavimas didinant šių įmonių įstatinį kapitalą papildomais akcininkų arba kitų fizinių ar juridinių asmenų įnašais;
¶3 privatizavimo objektas – akcijos ar kitas turtas, kuris viešosios nuosavybės teise priklauso valstybei ar savivaldybei ir kurį Lietuvos Respublikos Vyriausybė ar savivaldybės taryba nusprendžia privatizuoti. Privatizavimo objektu negali būti savivaldybių gyvenamosios patalpos;
¶4 privatizavimo subjektas – Lietuvos ar užsienio fiziniai bei juridiniai asmenys pagal šį įstatymą įsigyjantys privatizavimo objektą. Privatizavimo subjektu negali būti Lietuvos valstybės ir savivaldybių įmonės, iš Lietuvos valstybės ir savivaldybių biudžetų išlaikomos įstaigos ir organizacijos, taip pat akcinės ir uždarosios akcinės bendrovės, bankai bei draudimo įstaigos, kuriose daugiau kaip 50 procentų akcijų priklauso Lietuvos valstybei ar savivaldybei;
>>> ¶5 privatizavimo sandoris – pagal šį įstatymą sudaryta sutartis, pagal kurią valstybės ar savivaldybės įgaliota privatizavimo institucija, kaip valstybės ar savivaldybių turto pardavėja, įsipareigoja perleisti privatizavimo objektą privatizavimo subjekto nuosavybėn, o privatizavimo subjektas įsipareigoja sumokėti sutartyje nustatytą pinigų sumą ir(ar) įvykdyti kitokius įsipareigojimus Lietuvos Respublikos ar savivaldybės naudai;
¶6 pirminis privatizavimas – valstybės ir savivaldybių turto perleidimas pagal Valstybinio turto pirminio privatizavimo įstatymą (toliau – VTPPĮ);
¶7 įmonė – kiekvienas juridinis asmuo, įsteigtas ir įregistruotas Lietuvos Respublikos įstatymų nustatyta tvarka;
¶8 valstybės (savivaldybės) kontroliuojama įmonė – įmonė, kurioje daugiau kaip 50 procentų akcijų, suteikiančių teisę balsuoti visuotiniame akcininkų susirinkime, priklauso valstybei ar savivaldybei;
¶9 privatizuojama valstybės (savivaldybės) kontroliuojama įmonė – valstybės (savivaldybės) kontroliuojama įmonė, kuri šio įstatymo nustatyta tvarka yra įtraukta į privatizavimo programą;
¶10 įmonės steigėjas – Lietuvos Respublikos valstybės ar vietinės valdžios bei valdymo institucijos arba kitos valstybinės institucijos, kurios valdo valstybės (savivaldybės) turtą ar bent vieną akciją akcinėje arba uždarojoje akcinėje bendrovėje.
¶11 Šios sąvokos tokia prasme yra vartojamos šiame įstatyme, jei jos tekste išryškintos.

### f5fbc2338c82
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 1997-12-01: Lietuvos Respublikos valstybinio turto pirminio privatizavimo įstatymas
Register: the cited law is not in force since 1997-12-01.

---

## Lietuvos Respublikos įstatymas dėl darbuotojų dalyvavimo priimant sprendimus Europos kooperatinėse bendrovėse
Citing article, whole:
20 straipsnis. Darbuotojų teisė dalyvauti visuotiniame narių susirinkime ir (ar) struktūrinio padalinio arba struktūrinių padalinių susirinkime
1. Europos kooperatinės bendrovės darbuotojai ir (ar) jų atstovai turi teisę dalyvauti visuotiniame narių susirinkime ir (ar) struktūrinio padalinio arba struktūrinių padalinių susirinkime su balsavimo teise, kai:
1) dėl to susitariama susitarime dėl darbuotojų dalyvavimo priimant sprendimus Europos kooperatinėje bendrovėje; arba
2) Europos kooperatinė bendrovė steigiama pertvarkymo būdu ir pertvarkomos kooperatinės bendrovės (kooperatyvo) darbuotojai ir (ar) jų atstovai turi tokią teisę. Tokiu atveju taip pat turi būti laikomasi šio įstatymo 19 straipsnio 4 dalyje numatyto reikalavimo; arba
3) Europos kooperatinė bendrovė steigiama kitu nei šio straipsnio 1 dalies 2 punkte numatytu būdu, ir steigime dalyvaujančios kooperatinės bendrovės (kooperatyvo) darbuotojai ir (ar) jų atstovai turi tokią teisę.
2. Šio straipsnio 1 dalies 3 punkte numatyta darbuotojų teisė gali būti įgyvendinama tik jeigu:
1) iki šio įstatymo 17 straipsnyje numatyto derybų termino pabaigos nebuvo sudarytas susitarimas dėl darbuotojų dalyvavimo priimant sprendimus Europos kooperatinėje bendrovėje, o kiekvienos steigime dalyvaujančios kooperatinės bendrovės (kooperatyvo) kompetentingas organas nusprendžia taikyti šio įstatymo ketvirtajame skirsnyje nustatytas taisykles. Tokiu atveju specialusis derybų komitetas nepriima šio įstatymo 15 straipsnio 1 dalyje numatyto sprendimo nepradėti derybų arba nutraukti pradėtas derybas; ir
2) taikomas šio įstatymo 33 straipsnis, išskyrus jo nuostatas, susijusias su Europos kooperatinės bendrovės steigimu jungimo būdu;
>>> 3) steigime dalyvaujančios kooperatinės bendrovės (kooperatyvo) darbuotojai ir (ar) jų atstovai turi tokią teisę ir iki Europos kooperatinės bendrovės įsteigimo turi didžiausią įtaką dalyvavimui, kaip apibrėžta šio įstatymo [[3 straipsnio 2 dalyje]].
3. Perkėlus Europos kooperatinės bendrovės buveinę į valstybę narę, kurios įstatymai nenumato tokio dalyvavimo, vadovaujantis 2003 m. liepos 22 d. Tarybos reglamento (EB) Nr. 1435/2003 dėl Europos kooperatinės bendrovės (SCE) statuto 59 straipsnio 4 dalimi, šios balsavimo teisės netenka galios.

Cited law (Lietuvos Respublikos įstatymas dėl darbuotojų dalyvavimo priimant sprendimus Europos kooperatinėse bendrovėse), 3 straipsnis today:
3 straipsnis. Pagrindinės šio įstatymo sąvokos
1. Centrinė vadovybė – kompetentingas Europos kooperatinės bendrovės administravimo arba valdymo organas.
2. Dalyvaujančio juridinio asmens ar Europos kooperatinės bendrovės kontroliuojamoji bendrovė – juridinis asmuo, kuriam dalyvaujantis juridinis asmuo ar Europos kooperatinė bendrovė gali daryti lemiamą įtaką, kaip tai apibrėžta Lietuvos Respublikos Europos darbo tarybų įstatymo 4 straipsnyje.
3. Dalyvavimas – darbuotojų atstovų įtaka Europos kooperatinės bendrovės ir kitų Europos kooperatinės bendrovės steigime dalyvaujančių juridinių asmenų valdymui, kuri įgyvendinama per teisę rinkti, skirti Europos kooperatinės bendrovės, taip pat kitų steigime dalyvaujančių juridinių asmenų administravimo ar priežiūros organo narius, siūlyti juos skirti ir (ar) nepritarti jų paskyrimui.
4. Darbuotojų atstovai – Europos kooperatinės bendrovės, steigime dalyvaujančio juridinio asmens arba susijusios kontroliuojamosios bendrovės ar susijusio padalinio, taip pat steigime dalyvaujančio fizinio asmens darbuotojų atstovai; Lietuvos Respublikoje buveinę turinčio juridinio asmens ar padalinio, veikiančio Lietuvos Respublikoje, arba Lietuvos Respublikoje nuolatinę gyvenamąją vietą turinčio steigime dalyvaujančio fizinio asmens darbuotojų atstovai – kaip reglamentuota Lietuvos Respublikos darbo kodekso 19 straipsnyje. Kitoje valstybėje narėje buveinę turinčių juridinių asmenų, taip pat kitoje valstybėje narėje veikiančių susijusių padalinių, kitoje valstybėje narėje nuolatinę gyvenamąją vietą turinčių steigime dalyvaujančių fizinių asmenų darbuotojų atstovai – kaip jie apibūdinti pagal tų valstybių narių teisės aktus ir (ar) nusistovėjusią tvarką. Šiame įstatyme numatytais atvejais darbuotojų atstovu laikomas ir šio įstatymo nustatyta tvarka sudaryta Europos kooperatinės bendrovės darbo taryba, Europos kooperatinės bendrovės darbo tarybos komitetas ar specialusis derybų komitetas.
5. Darbuotojų dalyvavimas priimant sprendimus – bet koks būdas, įskaitant informavimą, konsultavimą ir dalyvavimą, kuriuo darbuotojų atstovai gali paveikti jos kontroliuojamosiose bendrovėse, susijusiose kontroliuojamosiose bendrovėse ar susijusiuose padaliniuose priimamus sprendimus.
6. Europos kooperatinė bendrovė – pagal 2003 m. liepos 22 d. Tarybos reglamentą (EB) Nr. 1435/2003 dėl Europos kooperatinės bendrovės (SCE) statuto įsteigtas juridinis asmuo.
7. Europos kooperatinės bendrovės darbo taryba – šio įstatymo nustatyta tvarka sudarytas darbuotojams atstovaujantis organas, per kurį įgyvendinama Europos kooperatinės bendrovės, jos kontroliuojamųjų bendrovių ar padalinių darbuotojų teisė į informavimą, konsultavimą ir dalyvavimą. Pagal šį įstatymą Europos kooperatinės bendrovės darbo taryba taip pat laikoma ir remiantis kitos valstybės narės teisės aktais įsteigtas atstovaujamasis organas, per kurį įgyvendinama kitoje valstybėje narėje įsteigtos Europos kooperatinės bendrovės, jos kontroliuojamųjų bendrovių ar padalinių darbuotojų teisė į informavimą, konsultavimą ir dalyvavimą.
8. Informavimas – informacijos (duomenų) perdavimas klausimais, susijusiais su pačia Europos kooperatine bendrove ir (ar) kuria nors iš jos kontroliuojamųjų bendrovių, padalinių, esančių kitoje valstybėje narėje, arba klausimais, kurie viršija sprendimus priimančių organų įgaliojimus vienoje valstybėje narėje, Europos kooperatinės bendrovės darbo tarybai, Europos kooperatinės bendrovės darbo tarybos komitetui ir (ar) darbuotojų atstovams, siekiant supažindinti juos su reikalo esme.
9. Kito lygmens vadovybė – Europos kooperatinės bendrovės kontroliuojamosios bendrovės administravimo ar valdymo organas arba Europos kooperatinės bendrovės padalinio ar Europos kooperatinės bendrovės kontroliuojamosios bendrovės padalinio vadovas.
10. Kompetentingas steigime dalyvaujančių asmenų organas – steigime dalyvaujančių juridinių asmenų administravimo ar valdymo organų bei steigime dalyvaujančių fizinių asmenų susitarimu sudarytas organas deryboms su specialiuoju derybų komitetu dėl darbuotojų dalyvavimo priimant sprendimus.
11. Konsultavimas – pasikeitimas nuomonėmis ir dialogo tarp Europos kooperatinės bendrovės darbo tarybos, Europos kooperatinės bendrovės darbo tarybos komiteto ir (ar) darbuotojų atstovų ir centrinės vadovybės ar kito lygmens vadovybės užmezgimas bei plėtojimas.
12. Specialusis derybų komitetas – pagal šio įstatymo nuostatas sudarytas organas deryboms su kompetentingu steigime dalyvaujančių asmenų organu arba įregistruotos Europos kooperatinės bendrovės centrine vadovybe dėl darbuotojų dalyvavimo priimant sprendimus Europos kooperatinėje bendrovėje.
13. Steigime dalyvaujantis fizinis asmuo – fizinis asmuo, tiesiogiai dalyvaujantis Europos kooperatinės bendrovės steigime.
14. Steigime dalyvaujantis juridinis asmuo – kooperatinė bendrovė (kooperatyvas) ar kitas juridinis asmuo, tiesiogiai dalyvaujantis Europos kooperatinės bendrovės steigime.
15. Susijusi kontroliuojamoji bendrovė ar susijęs padalinys – steigime dalyvaujančio juridinio asmens kontroliuojamoji bendrovė arba padalinys, kurie taps steigiamos Europos kooperatinės bendrovės kontroliuojamąja bendrove ar padaliniu.
16. Valstybė narė – Europos Sąjungos valstybė narė, taip pat prie Europos ekonominės erdvės susitarimo prisijungusi valstybė.
ANTRASIS SKIRSNIS
DARBUOTOJŲ DALYVAVIMO PRIIMANT SPRENDIMUS EUROPOS KOOPERATINĖJE BENDROVĖJE PAGRINDAI

### 86b8d3173804
Tool says: the term is defined at another place than the one cited.
Details: Sąvokos „įsteigimo turi didžiausią įtaką dalyvavimui“ nuoroda veda į  įstatymas dėl darbuotojų dalyvavimo priimant sprendimus Eur 3 str. 2 d., kur šios sąvokos nėra; ji apibrėžta 3 str. 3 d. („Dalyvavimas“)
Reference: „3 straipsnio 2 dalyje“ at 20 str. 2 d. 3 p.

---

## Lietuvos Respublikos žemės įstatymas
Citing article, whole:
14 straipsnis. Savivaldybėms nuosavybės teise priklausanti žemė
1. Savivaldybėms nuosavybės teise priklauso:
>>> 1) žemė, valstybės perduota savivaldybių nuosavybėn neatlygintinai pagal Lietuvos Respublikos savivaldybių funkcijoms vykdyti reikalingų žemės sklypų įsigijimo ir perleidimo įstatymą ir šį įstatymą;
2) žemė, pagal sandorius įgyta savivaldybių nuosavybėn;
3) pagal testamentą savivaldybės paveldėta žemė;
4) žemė, kaip bešeimininkis turtas teismo sprendimu perduota savivaldybės nuosavybėn.
2. Savivaldybei nuosavybės teise priklausančios žemės savininko teises įgyvendina savivaldybės taryba.
3. Savivaldybėms nuosavybės teise priklausančia žeme disponuojama ją perduodant valstybės nuosavybėn neatlygintinai, perduodant ją valdyti patikėjimo teise, parduodant, išnuomojant ar perduodant neatlygintinai naudotis, sudarant sandorius dėl žemės konsolidacijos, žemės servitutų Civilinio kodekso, šio ir kitų įstatymų nustatyta tvarka. Kiti sandoriai dėl savivaldybių žemės negali būti sudaromi.

### 11635834cbe1
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2004-02-21: Lietuvos Respublikos savivaldybių funkcijoms vykdyti reikalingų žemės sklypų įsigijimo ir perleidimo įstatymas
Register: the cited law is not in force since 2004-02-21.

---

## Lietuvos Respublikos su nekilnojamuoju turtu susijusio kredito įstatymas
Citing article, long: the part in question whole, the rest shortened:
31 straipsnis. Reikalavimai kredito davėjo ir kredito tarpininko vadovams bei kredito davėjo dalyviams
>>> 1. Vadovu, fiziniu arba juridiniu asmeniu ar kartu veikiančiu asmeniu, kuriam priklausančių balsavimo teisių arba įstatinio kapitalo dalis yra lygi arba viršija 20 procentų arba kuris gali daryti tiesioginį ir (arba) netiesioginį lemiamą poveikį, kaip tai apibrėžta Įmonių grupių konsoliduotosios atskaitomybės įstatyme, kredito davėjo veiklai, negali būti asmuo, atitinkantis bent vieną iš šių sąlygų:
1) fizinis asmuo yra pripažintas kaltu padaręs, sunkų, labai sunkų nusikaltimą arba nusikaltimą ar baudžiamąjį nusižengimą nuosavybei, turtinėms teisėms ir turtiniams interesams, ekonomikai ir verslo tvarkai, finansų sistemai, visuomenės saugumui, valstybės tarnybai ir viešiesiems interesams ar juos atitinkančias nusikalstamas veikas pagal kitų valstybių baudžiamuosius įstatymus, jeigu jo teistumas už pirmiau nurodytus nusikaltimus nėra išnykęs ar panaikintas arba nepraėjo 3 metai nuo teismo nuosprendžio, kuriuo fizinis asmuo yra pripažintas kaltu dėl šiame punkte nurodytų baudžiamųjų nusižengimų padarymo, įsiteisėjimo;
2) juridiniam asmeniui yra įsiteisėjęs apkaltinamasis teismo nuosprendis už šios dalies 1 punkte nurodytas nusikalstamas veikas ir nepraėjo 3 metai nuo teismo nuosprendžio įsiteisėjimo;
3) jam už šiurkštų įstatymo ar kito teisės akto, reglamentuojančio finansinių paslaugų teikimą arba finansų įstaigų veiklą, reikalavimo pažeidimą, Lietuvos Respublikos pinigų plovimo ir teroristų finansavimo prevencijos įstatymo pažeidimą pritaikyta administracinė nuobauda arba kita įstatymuose nustatyta poveikio priemonė, jeigu nuo sprendimo taikyti administracinę nuobaudą arba kitą įstatymuose nustatytą poveikio priemonę įsigaliojimo dienos nepraėjo 3 metai;
4) jis tiesiogiai ar netiesiogiai valdo arba valdė kvalifikuotąją įstatinio kapitalo ir (arba) balsavimo teisių dalį arba dalį, leidžiančią daryti tiesioginį ir (arba) netiesioginį lemiamą poveikį juridiniam asmeniui, arba yra ar buvo vadovu juridinio asmens, kuriam buvo panaikinta teisė verstis finansinių paslaugų teikimu arba už šiurkštų įstatymo ar kito teisės akto, reglamentuojančio finansinių paslaugų teikimą arba finansų įstaigų veiklą, reikalavimo pažeidimą buvo pritaikyta kita poveikio priemonė, jeigu nepraėjo 3 metai nuo sprendimo taikyti poveikio priemonę įsigaliojimo dienos, arba tam juridiniam asmeniui yra įsiteisėjęs apkaltinamasis teismo nuosprendis už šios dalies 1 punkte nurodytas nusikalstamas veikas ir nepraėjo 3 metai nuo teismo nuosprendžio įsiteisėjimo.
2. Šio straipsnio 1 dalyje nurodytais kartu veikiančiais asmenimis laikomi du arba daugiau asmenų, kurie, remdamiesi aiškiai sudarytu ar numanomu žodiniu arba rašytiniu s […]
2^1.^ Jeigu kredito davėjo kvalifikuotąją įstatinio kapitalo ir (arba) balsavimo teisių dalį turi juridinis asmuo, šio juridinio asmens organų, išskyrus dalyvių susirinki […]
3. Juridinio asmens vadovas ir valdymo organo nariai turi turėti kvalifikaciją ir patirtį, užtikrinančią tinkamą šiame įstatyme nustatytų pareigų vykdymą. Juridinio asmen […]
4. Fizinis arba juridinis asmuo ar kartu veikiantys asmenys, nusprendę įsigyti kredito davėjo balsavimo teisių ir (arba) įstatinio kapitalo dalį, lygią arba viršijančią 2 […]
4^1. Kredito davėjas ir kredito tarpininkas privalo pranešti priežiūros institucijai apie būsimą kredito davėjo ar kredito tarpininko vadovo pasikeitimą ir pateikti infor […]
5. Priežiūros institucija privalo priimti sprendimą pritarti arba atsisakyti pritarti vadovo kandidatūrai arba įsigijimo sandoriui per 30 darbo dienų nuo prašymo pateikim […]
6. Jeigu pateikti ne visi dokumentai, duomenys ir (arba) informacija ar pateikti dokumentai, duomenys ir (arba) informacija yra neišsamūs ir netikslūs, priežiūros institu […]
7. Priežiūros institucija atsisako pritarti vadovo kandidatūrai arba įsigijimo sandoriui, jeigu asmuo:
1) neatitinka šio straipsnio 1 ir 3 dalyse nustatytų reikalavimų;
2) priežiūros institucijai paprašius pateikti trūkstamus ar patikslintus dokumentus, duomenis ir (arba) informaciją, reikalingus sprendimui priimti, per priežiūros instit […]
8. Jeigu priežiūros institucija per 30 darbo dienų nuo pranešimo apie numatomus vadovų pasikeitimus ir visos reikalaujamos informacijos gavimo dienos nepareiškia prieštar […]
9. Šio straipsnio 4–7 dalių nuostatos netaikomos skiriant priklausomų kredito tarpininkų, veikiančių vieno kredito davėjo vardu, vadovus.
10. Šio straipsnio nuostatos netaikomos kredito davėjų, turinčių priežiūros institucijos arba kitos valstybės narės priežiūros institucijos išduotą kredito įstaigos veikl […]
11. Šio straipsnio nuostatos mutatis mutandis taikomos fiziniams asmenims, vykdantiems kredito tarpininko veiklą.
12. Priežiūros institucija teisės aktuose, reglamentuojančiuose asmens duomenų apsaugą, nustatyta tvarka tvarko vadovų ir dalyvių asmens duomenis, įskaitant ypatingus asm […]
13. Priežiūros institucija nustato šiame straipsnyje nurodytų reikalavimų vadovams ir kredito davėjo dalyviams įgyvendinimo tvarką.

### 3fd0c55a0191
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2024-07-01: Lietuvos Respublikos įmonių grupių konsoliduotosios atskaitomybės įstatymas
Register: the cited law is not in force since 2024-07-01.

---

## Lietuvos Respublikos valstybei ir savivaldybėms priklausančių akcijų privatizavimo įstatymas
Citing article, whole:
9 straipsnis. Privatizavimo objekto vertinimas ir pradinės kainos nustatymas
>>> 1. Privatizavimo objektas vertinamas Lietuvos Respublikos turto ir verslo vertinimo pagrindų įstatyme nurodytais vertės nustatymo metodais ir nustatyta tvarka, išskyrus atvejus, kai šiame įstatyme nustatyta kitaip.
>>> 2. Privatizavimo objektą vertina viešuosius pirkimus reglamentuojančių teisės aktų nustatyta tvarka parinkti turto vertintojai, atitinkantys Turto ir verslo vertinimo pagrindų įstatyme nepriklausomiems turto vertintojams nustatytus reikalavimus.
3. Turto vertintojai teisės aktų ir sutartyje dėl turto įvertinimo nustatyta tvarka atsako už atlikto vertinimo teisingumą, jo atlikimo terminus, taip pat atlygina privatizavimo objekto valdytojui žalą, atsiradusią dėl netinkamai įvykdytų įsipareigojimų.
>>> 4. Turto ir verslo vertinimo pagrindų įstatyme nurodyti vertės nustatymo metodai privatizavimo institucijos sprendimu gali būti netaikomi viešo akcijų pardavimo ar viešo aukciono būdu parduodamų akcijų vertei nustatyti tais atvejais, kai valstybei (savivaldybei) nuosavybės teise priklauso mažiau kaip 1/3 akcinės bendrovės akcijų ir šios akcinės bendrovės akcijomis yra prekiaujama reguliuojamoje rinkoje. Šiuo atveju akcijos vertė yra akcijos rinkos kaina, nustatyta vadovaujantis vertybinių popierių rinką reglamentuojančiais teisės aktais.
5. Šio straipsnio 1 ir 2 dalyse nustatyti reikalavimai dėl privatizavimo objekto vertinimo privatizavimo institucijų sprendimu gali būti netaikomi, jeigu tam pritaria Privatizavimo komisija ir (ar) savivaldybės privatizavimo komisija, kai yra viena iš šių sąlygų:
1) į privatizavimo objektų sąrašą įtrauktų valstybei nuosavybės teise priklausančių įmonės akcijų nominaliųjų verčių suma yra mažesnė negu 10 000 eurų;
2) į valstybei perduotų akcijų privatizavimo sąrašą įtrauktų valstybei nuosavybės teise priklausančių įmonės akcijų nominaliųjų verčių suma yra mažesnė negu 10 000 eurų;
3) bendra privatizuojamų akcijų paketą sudarančių įmonės akcijų nominaliųjų verčių suma yra mažesnė negu 10 000 eurų, kai į privatizavimo objektų sąrašą įtrauktos valstybei nuosavybės teise priklausančios akcijos privatizuojamos kartu su į valstybei perduotų akcijų privatizavimo sąrašą įtrauktomis tos įmonės akcijomis;
4) į privatizavimo objektų sąrašą įtrauktų vienai ar kelioms savivaldybėms nuosavybės teise priklausančių įmonės akcijų nominaliųjų verčių suma yra mažesnė negu 10 000 eurų;
5) bendra privatizuojamų akcijų paketą sudarančių įmonės akcijų nominaliųjų verčių suma yra mažesnė negu 10 000 eurų, kai valstybei nuosavybės teise priklausančios akcijos privatizuojamos kartu su vienai ar kelioms savivaldybėms ar kitiems akcininkams nuosavybės teise priklausančiomis tos įmonės akcijomis;
6) bendra privatizuojamų akcijų paketą sudarančių įmonės akcijų nominaliųjų verčių suma yra mažesnė negu 10 000 eurų, kai vienai ar kelioms savivaldybėms nuosavybės teise priklausančios akcijos privatizuojamos kartu su kitiems akcininkams nuosavybės teise priklausančiomis tos įmonės akcijomis.
6. Šio straipsnio 5 dalyje nustatytais atvejais pradinė privatizavimo objekto kaina apskaičiuojama Vyriausybės nustatyta tvarka.

### abaf860849cd
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2026-05-01: Lietuvos Respublikos turto ir verslo vertinimo pagrindų įstatymas
Register: the cited law is not in force since 2026-05-01.

### 27c6d0ef8606
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2026-05-01: Lietuvos Respublikos turto ir verslo vertinimo pagrindų įstatymas
Register: the cited law is not in force since 2026-05-01.

### 660a5de968db
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2026-05-01: Lietuvos Respublikos turto ir verslo vertinimo pagrindų įstatymas
Register: the cited law is not in force since 2026-05-01.

---

## LIETUVOS RESPUBLIKOS FARMACIJOS ĮSTATYMO NR. X-709 1, 2, 8, 9, 11, 12, 13, 14, 15, 17, 18, 20, 25, 27, 29, 33, 34, 35, 35^1, 36, 40, 48, 49, 51, 52, 53, 54, 55,
Citing article, whole:
27 straipsnis. 54 straipsnio pakeitimas
Pakeisti 54 straipsnį ir jį išdėstyti taip:
„54 straipsnis. Rizikos valdymo sistemos taikymas
1. Reikalavimas turėti vaistinio preparato rizikos valdymo sistemą, nurodytą šio įstatymo 53 straipsnio 2 dalies 5 punkte, netaikomas dėl vaistinių preparatų, įregistruotų iki 2012 m. liepos 21 d., išskyrus šio straipsnio 2 dalyje nustatytą atvejį.
2. Valstybinė vaistų kontrolės tarnyba turi teisę įpareigoti vaistinio preparato registruotoją turėti veikiančią konkretaus vaistinio preparato, įregistruoto iki 2012 m. liepos 21 d., rizikos valdymo sistemą, jeigu yra abejonių dėl rizikos, kuri gali turėti įtakos registruoto vaistinio preparato naudos ir rizikos santykiui. Tuo tikslu Valstybinė vaistų kontrolės tarnyba įpareigoja vaistinio preparato registruotoją pateikti išsamų rizikos valdymo sistemos, kurią jis planuoja įdiegti dėl atitinkamo vaistinio preparato, aprašą. Tokių įpareigojimų nustatymas turi būti pagrįstas, apie tai turi būti pranešama raštu, nurodant rizikos valdymo sistemos išsamaus aprašo pateikimo terminą.
>>> 3. Jeigu vaistinio preparato registruotojas nori pateikti rašytines pastabas dėl įpareigojimo turėti veikiančią konkretaus vaistinio preparato, įregistruoto iki 2012 m. liepos 21 d., rizikos valdymo sistemą, apie tai jis turi informuoti Valstybinę vaistų kontrolės tarnybą per 30 dienų nuo rašytinio pranešimo apie nustatytą įpareigojimą gavimo dienos. Valstybinė vaistų kontrolės tarnyba, gavusi tokią informaciją, turi nustatyti ne ilgesnį kaip 30 dienų laikotarpį, per kurį vaistinio preparato registruotojas turi pateikti rašytines pastabas.
>>> 4. Valstybinė vaistų kontrolės tarnyba, įvertinusi vaistinio preparato registruotojo rašytines pastabas, panaikina arba patvirtina įpareigojimą turėti veikiančią konkretaus vaistinio preparato, įregistruoto iki 2012 m. liepos 21 d., rizikos valdymo sistemą. Jeigu įpareigojimas patvirtinamas, registracijos pažymėjimo sąlygos turi būti pakeistos, įtraukiant į jas rizikos valdymo sistemoje nustatytas priemones.“

### x5b8a0644e74
Tool says: a time limit had passed before the law was adopted.
Details: terminas 2012-07-21 ankstesnis už priėmimo datą 2014-12-18 | limit: 2012-07-21, adopted: 2014-12-18

### x4b3b3c35199
Tool says: a time limit had passed before the law was adopted.
Details: terminas 2012-07-21 ankstesnis už priėmimo datą 2014-12-18 | limit: 2012-07-21, adopted: 2014-12-18

---

## Lietuvos Respublikos laisvės gynėjo teisinio statuso įstatymas
Citing article, whole:
4 straipsnis. Laisvės gynėjo Lietuvos Respublikos Aukščiausiosios Tarybos Apsaugos skyriaus pareigūno teisinio statuso pripažinimas
1. Laisvės gynėjo Lietuvos Respublikos Aukščiausiosios Tarybos Apsaugos skyriaus pareigūno teisinis statusas pripažįstamas:
1) asmenims, kurie atitinka šio įstatymo 2 straipsnio 1 dalyje apibrėžiamą laisvės gynėjo sąvoką, prisiekę būti ištikimi Lietuvos Respublikai, nuo 1990 m. kovo 11 d. buvo Lietuvos Respublikos Aukščiausiosios Tarybos pirmininko ir pirmininko pavaduotojų asmens sargybiniai;
>>> 2) asmenims, kurie atitinka šio įstatymo 2 straipsnio 1 dalyje apibrėžiamą laisvės gynėjo sąvoką, prisiekę būti ištikimi Lietuvos Respublikai, tarnavo Lietuvos Respublikos Aukščiausiosios Tarybos Apsaugos skyriuje, įsteigtame Lietuvos Respublikos Aukščiausiosios Tarybos Prezidiumo 1990 m. balandžio 11 d. nutarimu Nr. I-132 „Dėl Lietuvos Respublikos vadovybės apsaugos tarnybos, jos struktūros, pagrindinių funkcijų ir nuostatų“, Lietuvos Respublikos Aukščiausiosios Tarybos 1990 m. birželio 5 d. nutarimu Nr. I-267 „Dėl Lietuvos Respublikos Aukščiausiąją Tarybą aptarnaujančių padalinių struktūros papildymo“ ir Lietuvos Respublikos Aukščiausiosios Tarybos Prezidiumo 1990 m. birželio 8 d. nutarimu Nr. I-276 „Dėl Lietuvos Respublikos Aukščiausiosios Tarybos Apsaugos skyriaus“, asmens sargybiniais, taip pat saugojo svarbius valstybinius objektus ir vykdė kitas specialias užduotis.
2. Laisvės gynėjo Lietuvos Respublikos Aukščiausiosios Tarybos Apsaugos skyriaus pareigūno teisinis statusas pripažįstamas asmeniui ir po jo mirties.

### x1ff96f70259
Tool says: the date or number of a cited act does not agree with the register.
Details: cituojamo akto data ar numeris nesutampa | cited: 1990-06-08, register: ['1993-10-14'], number: I-276

---

## Lietuvos banko valdyba 2012-07-12 nutarimas Nr. 03-153: Dėl Grynųjų aktyvų vertės skaičiavimo metodikos patvirtinimo
Citing article, whole:
>>> 2.1. Lietuvos Respublikos vertybinių popierių komisijos 2004 m. vasario 12 d. nutarimą Nr. 4 „Dėl grynųjų aktyvų vertės skaičiavimo metodikos“ (Žin., 20

### x8b1ff62af25
Tool says: the date of a cited EU act differs from other citations.
Details: cituojamo akto data ar numeris nesutampa | cited: 2004-02-12, key: ['LT', 'nutarim', '4', 2004], issuer: respublikos vertybinių popierių komisijos, dates: {'2004-01-29': 1, '2004-02-12': 1}

### x3fe2a466bba
Tool says: the date of a cited EU act differs from other citations.
Details: cituojamo akto data ar numeris nesutampa | cited: 2004-02-12, key: ['LT', 'nutarim', '4', 2004], issuer: d nutarimą nr dėl, dates: {'2004-01-29': 1, '2004-02-12': 1}

### xcfd3e9bbe5f
Tool says: the date of a cited EU act differs from other citations.
Details: cituojamo akto data ar numeris nesutampa | cited: 2004-02-12, key: ['LT', 'nutarim', '4', 2004], issuer: respublikos vertybinių popierių komisijos, dates: {'2004-01-29': 1, '2004-02-12': 1}

### xf8033f4012d
Tool says: the date of a cited EU act differs from other citations.
Details: cituojamo akto data ar numeris nesutampa | cited: 2004-02-12, key: ['LT', 'nutarim', '4', 2004], issuer: respublikos vertybinių popierių komisijos, dates: {'2004-01-29': 1, '2004-02-12': 1}

### x8445941b648
Tool says: the date of a cited EU act differs from other citations.
Details: cituojamo akto data ar numeris nesutampa | cited: 2004-02-12, key: ['LT', 'nutarim', '4', 2004], issuer: respublikos vertybinių popierių komisijos, dates: {'2004-01-29': 1, '2004-02-12': 1}

### x6a57e448f42
Tool says: the date of a cited EU act differs from other citations.
Details: cituojamo akto data ar numeris nesutampa | cited: 2004-02-12, key: ['LT', 'nutarim', '4', 2004], issuer: respublikos vertybinių popierių komisijos, dates: {'2004-01-29': 1, '2004-02-12': 1}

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
>>> 12. Bendrovė, kuriai iškelta bankroto byla arba kuriai taikoma neteisminė bankroto procedūra, gali būti reorganizuojama Lietuvos Respublikos įmonių bankroto įstatymo nustatyta tvarka.
13. Apie bendrovės reorganizavimą viešai skelbiama tris kartus su ne mažesniu kaip 2 mėnesių intervalu arba kiekvienam akcininkui ir kreditoriui pranešama raštu. Bendrovė privalo suteikti papildomas savo prievolių įvykdymo garantijas kiekvienam to pareikalavusiam kreditoriui.
14. Po reorganizavimo veikiančių bendrovių įstatai registruojami po pirmojo visuotinio akcininkų susirinkimo. Reorganizuojamų įmonių registravimą reglamentuoja Įmonių rejestro įstatymas. Bendrovės ar jos įstatų registravimui po reorganizavimo vietoj steigimo sutarties pateikiamas visuotinio akcininkų susirinkimo, patvirtinusio reorganizavimo projektą, protokolas.

### 2d89437bc760
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2020-01-01: Lietuvos Respublikos įmonių bankroto įstatymas
Register: the cited law is not in force since 2020-01-01.

---

## Lietuvos Respublikos socialinės paramos mokiniams įstatymas
Citing article, whole:
5 straipsnis. Mokinių teisė į socialinę paramą
1. Mokiniai turi teisę į nemokamus pietus, maitinimą mokyklų organizuojamose vasaros poilsio stovyklose ir paramą mokinio reikmenims įsigyti, jeigu vidutinės pajamos vienam iš bendrai gyvenančių asmenų ar vienam gyvenančiam asmeniui (toliau – vidutinės pajamos vienam asmeniui) per mėnesį yra mažesnės kaip 1,5 valstybės remiamų pajamų dydžio.
2. Mokiniai turi teisę į nemokamus pietus, maitinimą mokyklų organizuojamose vasaros poilsio stovyklose ir paramą mokinio reikmenims įsigyti, jeigu vidutinės pajamos vienam asmeniui per mėnesį yra mažesnės kaip 2 valstybės remiamų pajamų dydžiai, atsižvelgiant į bendrai gyvenančių asmenų ar vieno gyvenančio asmens gyvenimo sąlygas šiais atvejais: ligos, nelaimingo atsitikimo, netekus maitintojo, kai motina ar tėvas vieni augina vaiką (vaikus), kai bendrai gyvenantys asmenys augina tris ir daugiau vaikų ar bent vienas iš bendrai gyvenančių asmenų ar vienas gyvenantis asmuo yra asmuo su negalia.
3. Mokiniams, kurie mokosi pagal priešmokyklinio ugdymo programą ar pagal pradinio ugdymo programą pirmoje ar antroje klasėje, mokykla organizuoja nemokamus pietus, kurie skiriami šio įstatymo 10 straipsnio 1 dalyje nustatyta tvarka nevertinant gaunamų pajamų.
>>> 4. Mokiniai turi teisę į nemokamus pusryčius, pietus, pavakarius, maitinimą mokyklų organizuojamose vasaros poilsio stovyklose ir paramą mokinio reikmenims įsigyti pagal šio įstatymo [[15 straipsnio 4 dalies 4 punktą]].

Cited law (Lietuvos Respublikos socialinės paramos mokiniams įstatymas), 15 straipsnis today:
15 straipsnis. Socialinę paramą mokiniams administruojančių ir organizuojančių subjektų pareigos ir teisės
1. Švietimo, mokslo ir sporto ministras:
1) skirsto šiam įstatymui įgyvendinti gautas valstybės biudžeto lėšas;
2) mokinių nemokamo maitinimo valstybinėse mokyklose tvarkos apraše turi teisę numatyti atvejus, kuriais iš savo biudžeto lėšų gali skirti socialinę paramą mokiniams ir kitais, šio įstatymo nenustatytais, atvejais;
3) atsako už valstybės biudžeto lėšų, skiriamų šiam įstatymui įgyvendinti, tikslingą panaudojimą.
2. Savivaldybių tarybos:
1) skirsto šiam įstatymui įgyvendinti gautas valstybės ir savivaldybės biudžeto lėšas;
2) mokinių nemokamo maitinimo savivaldybės ir nevalstybinėse mokyklose tvarkos apraše turi teisę numatyti atvejus, kuriais iš savivaldybės biudžeto lėšų gali skirti socialinę paramą mokiniams ir kitais, šio įstatymo nenustatytais, atvejais.
3. Savivaldybių administracijos ir Švietimo, mokslo ir sporto ministerija:
1) nustato produktams įsigyti skiriamų lėšų dydį, vadovaudamosi šio įstatymo 7 straipsniu;
2) teikia Lietuvos Respublikos socialinės apsaugos ir darbo ministerijai duomenis apie pagrįstą valstybės biudžeto lėšų, reikalingų šiam įstatymui įgyvendinti, poreikį, vadovaudamosi socialinės apsaugos ir darbo ministro patvirtintu Duomenų apie valstybės biudžeto lėšų poreikį socialinei paramai mokiniams teikimo tvarkos aprašu;
3) renka ir kaupia duomenis apie suteiktą socialinę paramą mokiniams, vadovaudamosi socialinės apsaugos ir darbo ministro patvirtintu Duomenų apie suteiktą socialinę paramą mokiniams teikimo tvarkos aprašu, analizuoja duomenis apie remiamus mokinius ir lėšų panaudojimą mokyklose, laiku apskaičiuoja papildomai reikalingas ar numatomas nepanaudoti einamaisiais metais lėšas;
4) teikia Socialinės apsaugos ir darbo ministerijai duomenis apie suteiktą socialinę paramą mokiniams, vadovaudamosi socialinės apsaugos ir darbo ministro patvirtintu Duomenų apie suteiktą socialinę paramą mokiniams teikimo tvarkos aprašu. Savivaldybių ir mokyklų, kuriose savivaldybės administruoja mokinių nemokamą maitinimą, administracijos stebėsenos ir analizės tikslais duomenis apie socialinės paramos mokiniams gavėjų skaičių ir jiems suteiktą socialinę paramą mokiniams teikia Socialinės paramos šeimai informacinėje sistemoje (SPIS);
5) gavusios informaciją apie pasikeitusias aplinkybes, turinčias įtakos skiriant socialinę paramą mokiniams, ar kilus įtarimui, kad pateikta neteisinga informacija arba ji yra nuslėpta, apie tai praneša savivaldybės, kurioje priimamas sprendimas dėl socialinės paramos mokiniams skyrimo, administracijai.
4. Savivaldybių administracijos:
1) tikrina pareiškėjo pateiktą informaciją, turinčią įtakos teisei į socialinę paramą mokiniams;
2) jeigu yra šio įstatymo 5 straipsnio 2 dalyje ar 10 straipsnio 7 dalyje nustatytos aplinkybės ar kyla įtarimas, kad pateikta neteisinga informacija ar pareiškėjas nevykdo šio įstatymo 17 straipsnio 4 punkte nustatytų pareigų, tikrina bendrai gyvenančių asmenų ar vieno gyvenančio asmens gyvenimo sąlygas ir surašo buities ir gyvenimo sąlygų patikrinimo aktą. Tokiais atvejais šis aktas yra vienas iš dokumentų teisei į socialinę paramą mokiniams nustatyti;
3) sudaro mokinio reikmenų rinkinius, vadovaudamosi šio įstatymo 8 straipsniu;
.4) turi teisę savivaldybės tarybos nustatyta tvarka, patikrinus bendrai gyvenančių asmenų ar vieno gyvenančio asmens gyvenimo sąlygas ir surašius buities ir gyvenimo sąlygų patikrinimo aktą, mokiniams skirti nemokamą maitinimą ir (ar) paramą mokinio reikmenims įsigyti išimties atvejais (ligos, nelaimingo atsitikimo, netekus maitintojo, kai motina ar tėvas vieni augina vaiką (vaikus), kai bendrai gyvenantys asmenys augina tris ir daugiau vaikų ar bent vienas iš bendrai gyvenančių asmenų ar vienas gyvenantis asmuo yra asmuo su negalia, kai mokinys patiria socialinę riziką arba mokinį augina bendrai gyvenantys asmenys, patiriantys socialinę riziką), jeigu vidutinės pajamos vienam asmeniui per mėnesį yra mažesnės kaip 2,5 valstybės remiamų pajamų dydžio. Tam tikslui gali būti panaudota iki 6 procentų šio įstatymo 4 straipsnio 2 dalies 1, 2 ir 4 punktuose numatytoms išlaidoms finansuoti skirtų valstybės biudžeto lėšų dydžio suma.
5. Mokyklų administracijos privalo užtikrinti nemokamų pietų teikimą šio įstatymo 5 straipsnio 3 dalyje nurodytiems mokiniams.
6. Nevalstybinių mokyklų administracijos:
1) atsako už valstybės biudžeto lėšų, skiriamų šiam įstatymui įgyvendinti, tikslingą panaudojimą;
2) teikia savivaldybės, kurios teritorijoje veikia mokykla, administracijai duomenis, reikalingus valstybės biudžeto lėšų poreikiui apskaičiuoti, vadovaudamosi socialinės apsaugos ir darbo ministro patvirtintu Duomenų apie valstybės biudžeto lėšų poreikį socialinei paramai mokiniams teikimo tvarkos aprašu;
3) teikia savivaldybės, kurios teritorijoje veikia mokykla, administracijai duomenis apie suteiktą socialinę paramą mokiniams, vadovaudamosi socialinės apsaugos ir darbo ministro patvirtintu Duomenų apie suteiktą socialinę paramą mokiniams teikimo tvarkos aprašu.
7. Savivaldybių merai atsako už valstybės ir savivaldybės biudžeto lėšų, skiriamų šiam įstatymui įgyvendinti, tikslingą naudojimą.

### 81a6e30430fe
Tool says: the cited place does not exist in the same law.
Details: „15 straipsnio 4 dalies 4 punktą“ → Lietuvos Respublikos socialinės paramos mokiniams įstatymas 15 str. 4 d. 4 p.
Reference: „15 straipsnio 4 dalies 4 punktą“ at 5 str. 4 d.

---

## Lietuvos Respublikos administracinių bylų teisenos įstatymas
Citing article, whole:
45 straipsnis. Pareikšto nušalinimo išsprendimo tvarka
1. Kai šio įstatymo 44 straipsnio 1 ir 2 dalyse nurodytais pagrindais nušalinimą teisėjui (teisėjams) pareiškia proceso dalyvis, nušalinimo klausimą sprendžia to teismo pirmininkas, teismo pirmininko pavaduotojas arba jų paskirtas teisėjas, išskyrus šio straipsnio 2 dalyje nurodytus atvejus.
2. Kai bylai nagrinėti yra sudaryta teisėjų kolegija ir nušalinimas pareiškiamas ne visiems teisėjų kolegijos nariams, nušalinimo klausimą sprendžia teisėjai (teisėjas), kuriems (kuriam) nušalinimas nėra pareikštas. Jeigu balsų už ir prieš nušalinimą yra po lygiai, teisėjas laikomas nušalintu. Pareiškus pakartotinį nušalinimą, grindžiamą tais pačiais argumentais, kuriais grįstas nušalinimas buvo atmestas, nušalinimo klausimą nedelsdamas išsprendžia bylą nagrinėjantis teisėjas ar teisėjų kolegija.
3. Kai nušalinimas pareiškiamas teismo pirmininkui, nušalinimo klausimą sprendžia didžiausią teisėjo darbo stažą turintis to teismo teisėjas.
4. Neteko galios nuo 2024-01-01.
5. Nušalinimo klausimas turi būti sprendžiamas nedelsiant. Jeigu, bylą nagrinėjant teisėjų kolegijai, žodinio bylos nagrinėjimo metu nušalinimas pareiškiamas ne visiems teisėjų kolegijos nariams, nušalinimo klausimas paprastai išsprendžiamas tame pačiame teismo posėdyje, išklausius proceso dalyvių nuomones. Visais kitais atvejais nušalinimo klausimas išsprendžiamas ne vėliau kaip per tris darbo dienas rašytinio proceso tvarka, susipažinus su žodiniais ar rašytiniais asmens, pareiškusio nušalinimą, ir asmens, kuriam pareikštas nušalinimas, paaiškinimais, jeigu šie pateikti.
6. Eksperto, specialisto, vertėjo ir teismo posėdžio sekretoriaus nušalinimo klausimą sprendžia bylą nagrinėjantis teismas.
>>> 7. Nukentėjusio nuo piktnaudžiavimo nušalinimo teise asmens motyvuotu prašymu visa ar dalis baudos, skirtos nušalinimo teise piktnaudžiaujančiam asmeniui, gali būti skiriama nukentėjusio nuo piktnaudžiavimo nušalinimo teise asmens naudai. Teisę skirti baudą nušalinimo teise piktnaudžiaujančiam asmeniui turi ir šio straipsnio [[4 dalyje]] nurodyti asmenys, spręsdami nušalinimo klausimą.
VIII SKYRIUS
ADMINISTRACINĖS BYLOS PROCESO DALYVIAI

Cited place: in the same article, shown above.

### a16f51b0df6f
Tool says: the cited place of the same law has been repealed.
Details: „4 dalyje“ → Lietuvos Respublikos administracinių bylų teisenos įstatymas 45 str. 4 d.
Reference: „4 dalyje“ at 45 str. 7 d.
