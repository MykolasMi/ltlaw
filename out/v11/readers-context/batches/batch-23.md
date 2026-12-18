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

## Lietuvos Respublikos akcizų įstatymas
Citing article, whole:
1 straipsnis. Įstatymo taikymo sritis
1. Šis įstatymas nustato prekių, kurios pagal šį įstatymą yra akcizų objektas, apmokestinimą akcizais, taip pat šių prekių kontrolės ir gabenimo ypatumus.
2. Šio įstatymo nuostatos suderintos su Europos Sąjungos teisės aktais, nurodytais šio įstatymo 4 priede.
3. Apmokestinant akcizais elektros energiją, kaip ji apibrėžta šio įstatymo 3 straipsnio 12 dalyje, taikomos tik šio įstatymo 20, 21, 22 straipsnių ir II skyriaus ketvirtojo skirsnio nuostatos.
4. Apmokestinant akcizais akmens anglis, koksą, lignitą, šildymui skirtas durpes, taikomos tik šio įstatymo 20, 21, 22, 43 straipsnių ir II skyriaus penktojo skirsnio nuostatos.
5. Apmokestinant akcizais gamtines dujas, taikomos tik šio įstatymo 20, 21, 22 straipsnių, 43 straipsnio 1 ir 2 dalių ir II skyriaus šeštojo skirsnio nuostatos.
6. Apmokestinant akcizais kaitinamojo tabako produktus, kaip jie apibrėžti šio įstatymo 3 straipsnio 18^1 ir 36 dalyse, taikomos tik šio įstatymo 4, 5, 6, 11, 13 straipsnių, 14 straipsnio 1, 2, 3, 4, 5 ir 6 dalių, 17 straipsnio, 18 straipsnio 1, 2, 3 ir 4 dalių, 19 straipsnio 1, 2 ir 4 dalių, 20, 21, 22 straipsnių ir II skyriaus septintojo skirsnio nuostatos.
7. Apmokestinant akcizais elektroninių cigarečių skystį, kaip jis apibrėžtas šio įstatymo 3 straipsnio 11^2 dalyje, taikomos tik šio įstatymo 11, 13 straipsnių, 19 straipsnio 1, 2 ir 4 dalių, 20, 21, 22 straipsnių ir II skyriaus septintojo skirsnio nuostatos.
TAR pastaba. Įstatymo Nr. XV-286 pakeitimai taikomi nuo 2026-01-01 importuotiems, verslo reikmėms gautiems iš kitos valstybės narės, verslo reikmėms Lietuvos Respublikoje pagamintiems ar Lietuvos Respublikoje verslo reikmėms įsigytiems saldintiems gėrimams, išskyrus atvejus, kai saldinti gėrimai buvo importuoti, verslo reikmėms gauti iš kitos valstybės narės ar Lietuvos Respublikoje pagaminti iki 2025 m. gruodžio 31 d. ir Lietuvos Respublikoje verslo reikmėms įsigyti 2026 m. sausio 1 d. ar vėliau.
8. Apmokestinant akcizais neapdorotą tabaką, kaip jis apibrėžtas šio įstatymo 3 straipsnio 22^2 dalyje, taikomos tik šio įstatymo 11, 13, 20, 21 straipsnių, 22 straipsnio 1 dalies ir II skyriaus aštuntojo skirsnio nuostatos.
TAR pastaba. Įstatymo Nr. XV-286 pakeitimai taikomi nuo 2026-01-01 importuotiems, verslo reikmėms gautiems iš kitos valstybės narės, verslo reikmėms Lietuvos Respublikoje pagamintiems ar Lietuvos Respublikoje verslo reikmėms įsigytiems saldintiems gėrimams, išskyrus atvejus, kai saldinti gėrimai buvo importuoti, verslo reikmėms gauti iš kitos valstybės narės ar Lietuvos Respublikoje pagaminti iki 2025 m. gruodžio 31 d. ir Lietuvos Respublikoje verslo reikmėms įsigyti 2026 m. sausio 1 d. ar vėliau.
>>> 8^1. Apmokestinant akcizais nealkoholinius saldintus gėrimus, kaip jie apibrėžti šio įstatymo [[3 straipsnio 22^1 dalyje]], taikomos tik šio įstatymo 11, 13 straipsnių, 19 straipsnio 1, 2 ir 4 dalių, 20, 21, 22 straipsnių ir II skyriaus devintojo skirsnio nuostatos.
TAR pastaba. Įstatymo Nr. XV-286 pakeitimai taikomi nuo 2026-01-01 importuotiems, verslo reikmėms gautiems iš kitos valstybės narės, verslo reikmėms Lietuvos Respublikoje pagamintiems ar Lietuvos Respublikoje verslo reikmėms įsigytiems saldintiems gėrimams, išskyrus atvejus, kai saldinti gėrimai buvo importuoti, verslo reikmėms gauti iš kitos valstybės narės ar Lietuvos Respublikoje pagaminti iki 2025 m. gruodžio 31 d. ir Lietuvos Respublikoje verslo reikmėms įsigyti 2026 m. sausio 1 d. ar vėliau.
9. Šio įstatymo nuostatos, reglamentuojančios akcizais apmokestinamų prekių, kurioms taikomas akcizų mokėjimo laikino atidėjimo režimas, gamybos, perdirbimo, laikymo (įskaitant saugojimą) ir gabenimo tvarką, taip pat akcizais apmokestinamų prekių, kurioms netaikomas akcizų mokėjimo laikino atidėjimo režimas, gabenimo tvarką, netaikomos akcizais apmokestinamoms prekėms, kurių muitinis statusas yra ne Sąjungos prekės, kaip tai apibrėžta 2013 m. spalio 9 d. Europos Parlamento ir Tarybos reglamento (ES) Nr. 952/2013, kuriuo nustatomas Sąjungos muitinės kodeksas, su visais pakeitimais (toliau – Sąjungos muitinės kodeksas) 5 straipsnio 24 punkte.

Cited law (Lietuvos Respublikos akcizų įstatymas), 3 straipsnis today:
3 straipsnis. Pagrindinės šio įstatymo sąvokos
1. Akcizais apmokestinamų prekių importas – akcizais apmokestinamų prekių išleidimas į laisvą apyvartą pagal Sąjungos muitinės kodekso 201 straipsnį.
2. Akcizais apmokestinamų prekių sandėlio savininkas – asmuo, šio įstatymo ir kitų teisės aktų nustatyta tvarka įsteigęs akcizais apmokestinamų prekių sandėlį. Akcizais a […]
3. Akcizais apmokestinamų prekių sandėlio savininko, registruoto gavėjo, registruoto siuntėjo ar patvirtinto gavėjo prievolių įvykdymo užtikrinimo dokumentas – centriniam […]
4. Akcizais apmokestinamų prekių sandėlis – patalpa ir (arba) teritorija, kuriose šio įstatymo ir kitų teisės aktų nustatyta tvarka leidžiama laikyti (įskaitant saugojimą […]
5. Akcizais apmokestinamų prekių vežimo dokumentas – dokumentas, naudojamas, kai akcizais apmokestinamos prekės (jeigu tai energiniai produktai – tik šio įstatymo 2 pried […]
6. Akcizų mokėjimo laikino atidėjimo režimas – apmokestinimo režimas, kai akcizais apmokestinamos prekės gaminamos, perdirbamos, maišomos, laikomos (įskaitant saugojimą)  […]
7. Alkoholiniai gėrimai – alus, vynas iš šviežių vynuogių, kiti fermentuoti gėrimai ir tarpiniai produktai, kaip tai apibrėžta šiame straipsnyje.
8. Alus – Kombinuotosios nomenklatūros (toliau – KN) 2203 pozicijoje klasifikuojamas alkoholinis gėrimas, kurio faktinė tūrinė alkoholio koncentracija procentais yra dide […]
8^1. Anglies dioksido dedamoji (toliau – CO2 dedamoji) – eurais išreiškiama akcizų tarifo dalis, taikoma akcizais apmokestinamam energiniam produktui.
9. Apdorotas tabakas – cigaretės, cigarai ir cigarilės, rūkomasis tabakas, kaip tai apibrėžta šiame straipsnyje.
9^1. Atsisakymas išieškoti akcizus – atleidimas nuo pareigos sumokėti nesumokėtą akcizų sumą.
10. Cigarai ir cigarilės – šie produktai:
1) paruošti rūkyti tabako ritinėliai, įvynioti į išorinį apvalkalą, pagamintą iš natūralaus tabako;
2) paruošti rūkyti, užpildyti smulkinto tabako mišiniu tabako ritinėliai, kuriuos visiškai dengia įprastos cigaro spalvos išorinis apvalkalas, pagamintas iš regeneruoto t […]
11. Cigaretės – šie produktai:
1) paruošti rūkyti tabako ritinėliai, nepriskirtini prie cigarų ar cigarilių pagal šio straipsnio 10 dalies nuostatas;
2) tabako ritinėliai, kurie nepramoniniu būdu gali būti įkišti į vamzdelius, pagamintus iš cigarečių popieriaus;
3) tabako ritinėliai, kurie nepramoniniu būdu gali būti įvynioti į cigarečių popierių.
11^1. Cukrūs – kaip apibrėžta 2011 m. spalio 25 d. Europos Parlamento ir Tarybos reglamento (ES) Nr. 1169/2011 dėl informacijos apie maistą teikimo vartotojams, kuriuo iš […]
TAR pastaba. Įstatymo Nr. XV-286 pakeitimai taikomi nuo 2026-01-01 importuotiems, verslo reikmėms gautiems iš kitos valstybės narės, verslo reikmėms Lietuvos Respublikoje […]
11^2. Elektroninių cigarečių skystis – elektroninėms cigaretėms skirtas skystas gaminys, 2019 metų KN versijoje klasifikuojamas 3824 99 56 ir 3824 99 57 subpozicijose (įs […]
12. Elektros energija – KN 2716 pozicijoje klasifikuojama energija.
13. Energiniai produktai – šio įstatymo 1 priede nurodyti produktai.
14. Etilo alkoholis – visi šie produktai:
1) KN 2207 ir 2208 pozicijose klasifikuojami produktai, kurių faktinė tūrinė alkoholio koncentracija procentais yra didesnė kaip 1,2 procento, taip pat kai šie produktai  […]
2) KN 2204, 2205 ir 2206 pozicijose klasifikuojami produktai, kurių faktinė tūrinė alkoholio koncentracija procentais yra didesnė kaip 22 procentai;
3) etilo alkoholio turintys produktai, nepaisant, ar tai tirpalas (skysto pavidalo), ar ne.
15. Sąjungos muitų teritorija – teritorija, apibrėžta Sąjungos muitinės kodekso 4 straipsnyje.
16. Europos Sąjungos teritorija – valstybių narių teritorijos, kaip jos apibrėžtos šio straipsnio 33 dalyje.
17. Faktinė tūrinė alkoholio koncentracija procentais – 20 °C temperatūros gryno alkoholio tūrio dalių skaičius, tenkantis tos pačios temperatūros produkto 100 tūrio dali […]
17^1. Gėrimų koncentratai – maisto produktai, kuriuos skiedžiant vandeniu arba kitais skysčiais ruošiami nealkoholiniai saldinti gėrimai.
TAR pastaba. Įstatymo Nr. XV-286 pakeitimai taikomi nuo 2026-01-01 importuotiems, verslo reikmėms gautiems iš kitos valstybės narės, verslo reikmėms Lietuvos Respublikoje […]
18. Importo vieta – vieta, kurioje prekės yra tuo metu, kai jos išleidžiamos į laisvą apyvartą pagal Sąjungos muitinės kodekso 201 straipsnį.
18^1. Kaitinamojo tabako produktai – prie cigarų ir cigarilių, cigarečių ir rūkomojo tabako, kaip jie apibrėžti šio straipsnio 10, 11 ir 27 dalyse, nepriskiriami tabako g […]
19. Kita valstybė narė – bet kuri valstybė narė, išskyrus Lietuvos Respubliką.
20. Kiti fermentuoti gėrimai – kiti ramūs ir putojantys fermentuoti gėrimai, kaip jie apibrėžti šio straipsnio 21 ir 22 dalyse.
21. Kiti putojantys fermentuoti gėrimai – alkoholiniai gėrimai, kurie atitinka visus šiuos požymius:
1) klasifikuojami KN 2206 00 31 ir 2206 00 39, taip pat KN 2204 10, 2204 21 06, 2204 21 07, 2204 21 08, 2204 21 09, 2204 29 10 subpozicijose ir KN 2205 pozicijoje (išskyr […]
2) pateikiami išpilstyti į butelius su grybo pavidalo kamščiais, kurie pritvirtinti raiščiais arba apkaustais, arba pateikiami kitaip, jeigu jų perteklinis slėgis dėl išt […]
3) jų faktinė tūrinė alkoholio koncentracija procentais yra didesnė kaip 1,2 procento, bet ne didesnė kaip 15 procentų, o jeigu ji yra didesnė kaip 8,5 procento, ji turi  […]
22. Kiti ramūs fermentuoti gėrimai – alkoholiniai gėrimai, kurie atitinka visus šiuos požymius:
1) klasifikuojami KN 2204 ir 2205 pozicijose (išskyrus gėrimus, kurie pagal šį įstatymą laikomi vynais iš šviežių vynuogių arba kitais putojančiais fermentuotais gėrimais […]
2) jų faktinė tūrinė alkoholio koncentracija procentais yra didesnė kaip 1,2 procento, bet ne didesnė kaip 15 procentų, o jeigu ji yra didesnė kaip 5,5 procento, ji turi  […]
22^1. Nealkoholiniai saldinti gėrimai (toliau – saldinti gėrimai) – pridėtinių cukrų, kai jų kiekis 100 ml gėrimo viršija 2,5 g, ar saldiklių turintis vanduo, mineralinis vanduo ir kiti gėrimai, kurie nepriskiriami prie alkoholinių gėrimų ir etilo alkoholio. Šio įstatymo taikymo tikslais nealkoholiniais saldintais gėrimais taip pat laikomi gėrimų koncentratai, tačiau jais nelaikomi farmacijos produktai, medicinos priemonės, maisto papildai, specialiosios medicininės paskirties maisto produktai, pradinio maitinimo kūdikių mišiniai ir tolesnio maitinimo kūdikių mišiniai.
TAR pastaba. Įstatymo Nr. XV-286 pakeitimai taikomi nuo 2026-01-01 importuotiems, verslo reikmėms gautiems iš kitos valstybės narės, verslo reikmėms Lietuvos Respublikoje pagamintiems ar Lietuvos Respublikoje verslo reikmėms įsigytiems saldintiems gėrimams, išskyrus atvejus, kai saldinti gėrimai buvo importuoti, verslo reikmėms gauti iš kitos valstybės narės ar Lietuvos Respublikoje pagaminti iki 2025 m. gruodžio 31 d. ir Lietuvos Respublikoje verslo reikmėms įsigyti 2026 m. sausio 1 d. ar vėliau.
22^2. Neapdorotas tabakas – prie apdoroto tabako, kaip jis apibrėžtas šio straipsnio 9 dalyje, ir kaitinamojo tabako produktų, kaip jie apibrėžti šio straipsnio 18^1 daly […]
22^3. Neteisėtas prekių įvežimas – prekių, kurioms nebuvo įforminta išleidimo į laisvą apyvartą procedūra pagal Sąjungos muitinės kodekso 201 straipsnį ir dėl kurių atsir […]
22^4. Paskirties valstybė narė – valstybė narė, į kurią turi būti pristatytos arba kurioje turi būti naudojamos akcizais apmokestinamos prekės pagal šio įstatymo ar tolyg […]
22^5. Patvirtintas akcizais apmokestinamų prekių gavėjas (toliau – patvirtintas gavėjas) – asmuo, kuris šio įstatymo ir jo įgyvendinamųjų teisės aktų nustatyta tvarka yra […]
22^6. Patvirtintas akcizais apmokestinamų prekių siuntėjas (toliau – patvirtintas siuntėjas) – asmuo, kuris šio įstatymo ir jo įgyvendinamųjų teisės aktų nustatyta tvarka […]
22^7. Pridėtiniai cukrūs – nealkoholinių saldintų gėrimų gamybos metu pridedami cukrūs.
TAR pastaba. Įstatymo Nr. XV-286 pakeitimai taikomi nuo 2026-01-01 importuotiems, verslo reikmėms gautiems iš kitos valstybės narės, verslo reikmėms Lietuvos Respublikoje […]
23. Putojantis vynas iš šviežių vynuogių – alkoholinis gėrimas, kuris atitinka visus šiuos požymius:
1) klasifikuojamas KN 2204 10, 2204 21 06, 2204 21 07, 2204 21 08, 2204 21 09 arba 2204 29 10 subpozicijoje, arba KN 2205 pozicijoje;
2) pateikiamas išpilstytas į butelius su grybo pavidalo kamščiais, kurie pritvirtinti raiščiais arba apkaustais, arba pateikiamas kitaip, jeigu jo perteklinis slėgis dėl  […]
3) jo faktinė tūrinė alkoholio koncentracija procentais yra didesnė kaip 1,2 procento, bet ne didesnė kaip 15 procentų ir yra gauta tik fermentuojant.
24. Ramus vynas iš šviežių vynuogių – alkoholinis gėrimas, kuris atitinka abu šiuos požymius:
1) klasifikuojamas KN 2204 arba 2205 pozicijoje;
2) jo faktinė tūrinė alkoholio koncentracija procentais yra:
a) didesnė kaip 1,2 procento, bet ne didesnė kaip 15 procentų ir yra gauta tik fermentuojant, arba
b) didesnė kaip 15 procentų, bet ne didesnė kaip 18 procentų ir yra gauta tik fermentuojant, o gėrimas pagamintas nepridedant cukraus.
25. Registruotas akcizais apmokestinamų prekių gavėjas (toliau – registruotas gavėjas) – asmuo, kuris šio įstatymo ir kitų teisės aktų nustatyta tvarka yra įsiregistravęs […]
26. Registruotas akcizais apmokestinamų prekių siuntėjas (toliau – registruotas siuntėjas) – asmuo, kuris šio įstatymo ir jį įgyvendinančių teisės aktų nustatyta tvarka y […]
27. Rūkomasis tabakas – šie produktai:
1) suplėšytas, supjaustytas ar kitaip susmulkintas ir suspaustas į briketus (kubelius) arba nesuspaustas tabakas, tinkamas rūkyti jo papildomai neapdorojus pramoniniu būd […]
2) mažmeninei prekybai skirtos tabako liekanos (tabako lapų liekanos ir šalutiniai produktai, gauti apdorojant tabaką ir gaminant tabako produktus), nepriskirtinos prie š […]
27^1. Saldikliai – kaip apibrėžta 2008 m. gruodžio 16 d. Europos Parlamento ir Tarybos reglamento (EB) Nr. 1333/2008 dėl maisto priedų su visais pakeitimais I priedo 1 pu […]
TAR pastaba. Įstatymo Nr. XV-286 pakeitimai taikomi nuo 2026-01-01 importuotiems, verslo reikmėms gautiems iš kitos valstybės narės, verslo reikmėms Lietuvos Respublikoje […]
28. Neteko galios nuo 2023-02-13.
29. Supaprastintas akcizais apmokestinamų prekių vežimo dokumentas – dokumentas, kuriame yra svarbiausi akcizais apmokestinamų prekių vežimo dokumento rekvizitai, naudoja […]
30. Tarpiniai produktai – alkoholiniai gėrimai (įskaitant stiprintuosius pridėjus bet kokį kiekį etilo alkoholio), kurie atitinka visus šiuos požymius:
1) klasifikuojami KN 2204, 2205 arba 2206 pozicijose;
2) jų faktinė tūrinė alkoholio koncentracija procentais yra didesnė kaip 1,2 procento, bet ne didesnė kaip 22 procentai;
3) jie nepriskirtini prie šio straipsnio 8, 20 ar 34 dalyse nurodytų gėrimų.
31. Trečioji valstybė – bet kuri teritorija, kuri nėra Europos Sąjungos teritorija, arba trečioji teritorija, kaip tai apibrėžta atitinkamai šio straipsnio 16 ir 32 dalys […]
32. Trečiosios teritorijos – finansų ministro patvirtintame sąraše nurodytos teritorijos, kuriose netaikomos šio įstatymo nuostatos.
33. Valstybė narė arba valstybės narės teritorija – atitinkamos Europos Sąjungos valstybės narės teritorija, kaip ji apibrėžta Sutarties dėl Europos Sąjungos veikimo 349  […]
34. Vynas iš šviežių vynuogių – ramus ir putojantis vynas iš šviežių vynuogių, kaip tai apibrėžta šio straipsnio 23 ir 24 dalyse.
35. Produktai, kurių dalį sudaro kitos negu tabakas medžiagos, bet kurie pagal kitus kriterijus atitinka šio straipsnio 10 dalyje nurodytus požymius, laikomi cigarais ir  […]
36. Produktai, kurie visiškai ar iš dalies pagaminti iš kitų negu tabakas medžiagų, bet pagal kitus kriterijus atitinka šio straipsnio 11, 18^1 ar 27 dalyje nurodytus pož […]
37. Kitos šiame įstatyme vartojamos sąvokos suprantamos taip, kaip jos apibrėžtos Lietuvos Respublikos mokesčių administravimo įstatyme (toliau – Mokesčių administravimo  […]
38. Šiame įstatyme ir jo prieduose prekių kodai yra nurodyti pagal tų metų KN versiją, kuri nurodyta atitinkamoje Tarybos direktyvoje, nustatančioje atitinkamų prekių apm […]

OLDER EDITION (2025-01-01) of the cited article:
3 straipsnis. Pagrindinės šio įstatymo sąvokos
1. Akcizais apmokestinamų prekių importas – akcizais apmokestinamų prekių išleidimas į laisvą apyvartą pagal Sąjungos muitinės kodekso 201 straipsnį.
2. Akcizais apmokestinamų prekių sandėlio savininkas – asmuo, šio įstatymo ir kitų teisės aktų nustatyta tvarka įsteigęs akcizais apmokestinamų prekių sandėlį. Akcizais a […]
3. Akcizais apmokestinamų prekių sandėlio savininko, registruoto gavėjo, registruoto siuntėjo ar patvirtinto gavėjo prievolių įvykdymo užtikrinimo dokumentas – centriniam […]
4. Akcizais apmokestinamų prekių sandėlis – patalpa ir (arba) teritorija, kuriose šio įstatymo ir kitų teisės aktų nustatyta tvarka leidžiama laikyti (įskaitant saugojimą […]
5. Akcizais apmokestinamų prekių vežimo dokumentas – dokumentas, naudojamas, kai akcizais apmokestinamos prekės (jeigu tai energiniai produktai – tik šio įstatymo 2 pried […]
6. Akcizų mokėjimo laikino atidėjimo režimas – apmokestinimo režimas, kai akcizais apmokestinamos prekės gaminamos, perdirbamos, maišomos, laikomos (įskaitant saugojimą)  […]
7. Alkoholiniai gėrimai – alus, vynas iš šviežių vynuogių, kiti fermentuoti gėrimai ir tarpiniai produktai, kaip tai apibrėžta šiame straipsnyje.
8. Alus – Kombinuotosios nomenklatūros (toliau – KN) 2203 pozicijoje klasifikuojamas alkoholinis gėrimas, kurio faktinė tūrinė alkoholio koncentracija procentais yra dide […]
8^1. Anglies dioksido dedamoji (toliau – CO2 dedamoji) – eurais išreiškiama akcizų tarifo dalis, taikoma akcizais apmokestinamam energiniam produktui.
9. Apdorotas tabakas – cigaretės, cigarai ir cigarilės, rūkomasis tabakas, kaip tai apibrėžta šiame straipsnyje.
9^1. Atsisakymas išieškoti akcizus – atleidimas nuo pareigos sumokėti nesumokėtą akcizų sumą.
10. Cigarai ir cigarilės – šie produktai:
1) paruošti rūkyti tabako ritinėliai, įvynioti į išorinį apvalkalą, pagamintą iš natūralaus tabako;
2) paruošti rūkyti, užpildyti smulkinto tabako mišiniu tabako ritinėliai, kuriuos visiškai dengia įprastos cigaro spalvos išorinis apvalkalas, pagamintas iš regeneruoto t […]
11. Cigaretės – šie produktai:
1) paruošti rūkyti tabako ritinėliai, nepriskirtini prie cigarų ar cigarilių pagal šio straipsnio 10 dalies nuostatas;
2) tabako ritinėliai, kurie nepramoniniu būdu gali būti įkišti į vamzdelius, pagamintus iš cigarečių popieriaus;
3) tabako ritinėliai, kurie nepramoniniu būdu gali būti įvynioti į cigarečių popierių.
11^1. Elektroninių cigarečių skystis – elektroninėms cigaretėms skirtas skystas gaminys, 2019 metų KN versijoje klasifikuojamas 3824 99 56 ir 3824 99 57 subpozicijose (įs […]
12. Elektros energija – KN 2716 pozicijoje klasifikuojama energija.
13. Energiniai produktai – šio įstatymo 1 priede nurodyti produktai.
14. Etilo alkoholis – visi šie produktai:
1) KN 2207 ir 2208 pozicijose klasifikuojami produktai, kurių faktinė tūrinė alkoholio koncentracija procentais yra didesnė kaip 1,2 procento, taip pat kai šie produktai  […]
2) KN 2204, 2205 ir 2206 pozicijose klasifikuojami produktai, kurių faktinė tūrinė alkoholio koncentracija procentais yra didesnė kaip 22 procentai;
3) etilo alkoholio turintys produktai, nepaisant, ar tai tirpalas (skysto pavidalo), ar ne.
15. Sąjungos muitų teritorija – teritorija, apibrėžta Sąjungos muitinės kodekso 4 straipsnyje.
16. Europos Sąjungos teritorija – valstybių narių teritorijos, kaip jos apibrėžtos šio straipsnio 33 dalyje.
17. Faktinė tūrinė alkoholio koncentracija procentais – 20 °C temperatūros gryno alkoholio tūrio dalių skaičius, tenkantis tos pačios temperatūros produkto 100 tūrio dali […]
18. Importo vieta – vieta, kurioje prekės yra tuo metu, kai jos išleidžiamos į laisvą apyvartą pagal Sąjungos muitinės kodekso 201 straipsnį.
18^1. Kaitinamojo tabako produktai – prie cigarų ir cigarilių, cigarečių ir rūkomojo tabako, kaip jie apibrėžti šio straipsnio 10, 11 ir 27 dalyse, nepriskiriami tabako g […]
19. Kita valstybė narė – bet kuri valstybė narė, išskyrus Lietuvos Respubliką.
20. Kiti fermentuoti gėrimai – kiti ramūs ir putojantys fermentuoti gėrimai, kaip jie apibrėžti šio straipsnio 21 ir 22 dalyse.
21. Kiti putojantys fermentuoti gėrimai – alkoholiniai gėrimai, kurie atitinka visus šiuos požymius:
1) klasifikuojami KN 2206 00 31 ir 2206 00 39, taip pat KN 2204 10, 2204 21 06, 2204 21 07, 2204 21 08, 2204 21 09, 2204 29 10 subpozicijose ir KN 2205 pozicijoje (išskyr […]
2) pateikiami išpilstyti į butelius su grybo pavidalo kamščiais, kurie pritvirtinti raiščiais arba apkaustais, arba pateikiami kitaip, jeigu jų perteklinis slėgis dėl išt […]
3) jų faktinė tūrinė alkoholio koncentracija procentais yra didesnė kaip 1,2 procento, bet ne didesnė kaip 15 procentų, o jeigu ji yra didesnė kaip 8,5 procento, ji turi  […]
22. Kiti ramūs fermentuoti gėrimai – alkoholiniai gėrimai, kurie atitinka visus šiuos požymius:
1) klasifikuojami KN 2204 ir 2205 pozicijose (išskyrus gėrimus, kurie pagal šį įstatymą laikomi vynais iš šviežių vynuogių arba kitais putojančiais fermentuotais gėrimais […]
2) jų faktinė tūrinė alkoholio koncentracija procentais yra didesnė kaip 1,2 procento, bet ne didesnė kaip 15 procentų, o jeigu ji yra didesnė kaip 5,5 procento, ji turi  […]
22^1. Neapdorotas tabakas – prie apdoroto tabako, kaip jis apibrėžtas šio straipsnio 9 dalyje, ir kaitinamojo tabako produktų, kaip jie apibrėžti šio straipsnio 18^1 dalyje, nepriskiriami 2019 metų KN versijos KN 2401 pozicijoje klasifikuojami produktai.
22^2. Neteisėtas prekių įvežimas – prekių, kurioms nebuvo įforminta išleidimo į laisvą apyvartą procedūra pagal Sąjungos muitinės kodekso 201 straipsnį ir dėl kurių atsir […]
22^3. Paskirties valstybė narė – valstybė narė, į kurią turi būti pristatytos arba kurioje turi būti naudojamos akcizais apmokestinamos prekės pagal šio įstatymo ar tolyg […]
22^4. Patvirtintas akcizais apmokestinamų prekių gavėjas (toliau – patvirtintas gavėjas) – asmuo, kuris šio įstatymo ir jo įgyvendinamųjų teisės aktų nustatyta tvarka yra […]
22^5. Patvirtintas akcizais apmokestinamų prekių siuntėjas (toliau – patvirtintas siuntėjas) – asmuo, kuris šio įstatymo ir jo įgyvendinamųjų teisės aktų nustatyta tvarka […]
23. Putojantis vynas iš šviežių vynuogių – alkoholinis gėrimas, kuris atitinka visus šiuos požymius:
1) klasifikuojamas KN 2204 10, 2204 21 06, 2204 21 07, 2204 21 08, 2204 21 09 arba 2204 29 10 subpozicijoje, arba KN 2205 pozicijoje;
2) pateikiamas išpilstytas į butelius su grybo pavidalo kamščiais, kurie pritvirtinti raiščiais arba apkaustais, arba pateikiamas kitaip, jeigu jo perteklinis slėgis dėl  […]
3) jo faktinė tūrinė alkoholio koncentracija procentais yra didesnė kaip 1,2 procento, bet ne didesnė kaip 15 procentų ir yra gauta tik fermentuojant.
24. Ramus vynas iš šviežių vynuogių – alkoholinis gėrimas, kuris atitinka abu šiuos požymius:
1) klasifikuojamas KN 2204 arba 2205 pozicijoje;
2) jo faktinė tūrinė alkoholio koncentracija procentais yra:
a) didesnė kaip 1,2 procento, bet ne didesnė kaip 15 procentų ir yra gauta tik fermentuojant, arba
b) didesnė kaip 15 procentų, bet ne didesnė kaip 18 procentų ir yra gauta tik fermentuojant, o gėrimas pagamintas nepridedant cukraus.
25. Registruotas akcizais apmokestinamų prekių gavėjas (toliau – registruotas gavėjas) – asmuo, kuris šio įstatymo ir kitų teisės aktų nustatyta tvarka yra įsiregistravęs […]
26. Registruotas akcizais apmokestinamų prekių siuntėjas (toliau – registruotas siuntėjas) – asmuo, kuris šio įstatymo ir jį įgyvendinančių teisės aktų nustatyta tvarka y […]
27. Rūkomasis tabakas – šie produktai:
1) suplėšytas, supjaustytas ar kitaip susmulkintas ir suspaustas į briketus (kubelius) arba nesuspaustas tabakas, tinkamas rūkyti jo papildomai neapdorojus pramoniniu būd […]
2) mažmeninei prekybai skirtos tabako liekanos (tabako lapų liekanos ir šalutiniai produktai, gauti apdorojant tabaką ir gaminant tabako produktus), nepriskirtinos prie š […]
28. Neteko galios nuo 2023-02-13.
29. Supaprastintas akcizais apmokestinamų prekių vežimo dokumentas – dokumentas, kuriame yra svarbiausi akcizais apmokestinamų prekių vežimo dokumento rekvizitai, naudoja […]
30. Tarpiniai produktai – alkoholiniai gėrimai (įskaitant stiprintuosius pridėjus bet kokį kiekį etilo alkoholio), kurie atitinka visus šiuos požymius:
1) klasifikuojami KN 2204, 2205 arba 2206 pozicijose;
2) jų faktinė tūrinė alkoholio koncentracija procentais yra didesnė kaip 1,2 procento, bet ne didesnė kaip 22 procentai;
3) jie nepriskirtini prie šio straipsnio 8, 20 ar 34 dalyse nurodytų gėrimų.
31. Trečioji valstybė – bet kuri teritorija, kuri nėra Europos Sąjungos teritorija, arba trečioji teritorija, kaip tai apibrėžta atitinkamai šio straipsnio 16 ir 32 dalys […]
32. Trečiosios teritorijos – finansų ministro patvirtintame sąraše nurodytos teritorijos, kuriose netaikomos šio įstatymo nuostatos.
33. Valstybė narė arba valstybės narės teritorija – atitinkamos Europos Sąjungos valstybės narės teritorija, kaip ji apibrėžta Sutarties dėl Europos Sąjungos veikimo 349  […]
34. Vynas iš šviežių vynuogių – ramus ir putojantis vynas iš šviežių vynuogių, kaip tai apibrėžta šio straipsnio 23 ir 24 dalyse.
35. Produktai, kurių dalį sudaro kitos negu tabakas medžiagos, bet kurie pagal kitus kriterijus atitinka šio straipsnio 10 dalyje nurodytus požymius, laikomi cigarais ir  […]
36. Produktai, kurie visiškai ar iš dalies pagaminti iš kitų negu tabakas medžiagų, bet pagal kitus kriterijus atitinka šio straipsnio 11, 18^1 ar 27 dalyje nurodytus pož […]
37. Kitos šiame įstatyme vartojamos sąvokos suprantamos taip, kaip jos apibrėžtos Lietuvos Respublikos mokesčių administravimo įstatyme (toliau – Mokesčių administravimo  […]
38. Šiame įstatyme ir jo prieduose prekių kodai yra nurodyti pagal tų metų KN versiją, kuri nurodyta atitinkamoje Tarybos direktyvoje, nustatančioje atitinkamų prekių apm […]

OLDER EDITION (2025-01-01) of the citing provision (1 str. 8^1 d.):
3. Apmokestinant akcizais elektros energiją, kaip ji apibrėžta šio įstatymo 3 straipsnio 12 dalyje, taikomos tik šio įstatymo 20, 21, 22 straipsnių ir II skyriaus ketvirtojo skirsnio nuostatos.

### f889ee0b64dc
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „3 straipsnio 22^1 dalyje“ veda į  akcizų įstatymas 3 str. 22^1 d., bet tekstas, kuris ten buvo 2025-01-01 redakcijoje, dabar yra 3 str. 22^2 d.
Reference: „3 straipsnio 22^1 dalyje“ at 1 str. 8^1 d.

---

## Lietuvos Respublikos administracinių nusižengimų kodeksas
Citing article, whole:
170 straipsnis. Prekybos neapdorotu tabaku, tabako gaminiais ar susijusiais gaminiais pažeidimas
1. Prekybos ir viešojo maitinimo įmonių darbuotojų padarytas neapdoroto tabako, tabako gaminių ar susijusių gaminių pardavimo įmonėse reikalavimų pažeidimas
užtraukia baudą nuo trisdešimt iki vieno šimto eurų.
2. Šio straipsnio 1 dalyje numatytas administracinis nusižengimas, padarytas pakartotinai,
užtraukia baudą nuo vieno šimto iki trijų šimtų devyniasdešimt eurų.
3. Tabako gaminių ar susijusių gaminių, išskyrus elektronines cigaretes ir (ar) elektroninių cigarečių pildykles, pardavimas prekybos ir viešojo maitinimo įmonėse nepilnamečiams
užtraukia baudą nuo dviejų šimtų dvidešimt iki trijų šimtų dvidešimt eurų.
4. Šio straipsnio 3 dalyje numatytas administracinis nusižengimas, padarytas pakartotinai,
užtraukia baudą nuo trijų šimtų dvidešimt iki penkių šimtų aštuoniasdešimt eurų.
5. Elektroninių cigarečių ir (ar) elektroninių cigarečių pildyklių pardavimas prekybos ir viešojo maitinimo įmonėse nepilnamečiams
užtraukia baudą nuo trijų šimtų dvidešimt iki penkių šimtų aštuoniasdešimt eurų.
>>> 6. Šio straipsnio [[5 dalyje]] numatytas administracinis nusižengimas, padarytas pakartotinai,
užtraukia baudą nuo penkių šimtų aštuoniasdešimt iki aštuonių šimtų dvidešimt eurų.
7. Tabako gaminių ar susijusių gaminių pardavimas prekybos ir viešojo maitinimo įmonėse be licencijos
užtraukia baudą nuo trijų šimtų devyniasdešimt iki septynių šimtų aštuoniasdešimt eurų.
8. Šio straipsnio 7 dalyje numatytas administracinis nusižengimas, padarytas pakartotinai,
užtraukia baudą nuo septynių šimtų aštuoniasdešimt iki vieno tūkstančio devynių šimtų penkiasdešimt eurų.
9. Už šio straipsnio 1, 2 dalyse numatytus administracinius nusižengimus gali būti skiriamas tabako gaminių ar susijusių gaminių konfiskavimas. Už šio straipsnio 3, 4, 5, 6, 7, 8 dalyse numatytus administracinius nusižengimus privaloma skirti tabako gaminių ar susijusių gaminių konfiskavimą.

Cited place: in the same article, shown above.

OLDER EDITION (2024-11-15) of the cited article:
170 straipsnis. Prekybos neapdorotu tabaku, tabako gaminiais ar susijusiais gaminiais pažeidimas
1. Prekybos ir viešojo maitinimo įmonių darbuotojų padarytas neapdoroto tabako, tabako gaminių ar susijusių gaminių pardavimo įmonėse reikalavimų pažeidimas
užtraukia baudą nuo trisdešimt iki vieno šimto eurų.
2. Šio straipsnio 1 dalyje numatytas administracinis nusižengimas, padarytas pakartotinai,
užtraukia baudą nuo vieno šimto iki trijų šimtų devyniasdešimt eurų.
3. Tabako gaminių ar susijusių gaminių pardavimas prekybos ir viešojo maitinimo įmonėse nepilnamečiams
užtraukia baudą nuo dviejų šimtų dvidešimt iki trijų šimtų dvidešimt eurų.
4. Šio straipsnio 3 dalyje numatytas administracinis nusižengimas, padarytas pakartotinai,
užtraukia baudą nuo trijų šimtų dvidešimt iki penkių šimtų aštuoniasdešimt eurų.
5. Tabako gaminių ar susijusių gaminių pardavimas prekybos ir viešojo maitinimo įmonėse be licencijos
užtraukia baudą nuo trijų šimtų devyniasdešimt iki septynių šimtų aštuoniasdešimt eurų.
6. Šio straipsnio 5 dalyje numatytas administracinis nusižengimas, padarytas pakartotinai,
užtraukia baudą nuo septynių šimtų aštuoniasdešimt iki vieno tūkstančio devynių šimtų penkiasdešimt eurų.
7. Už šio straipsnio 1, 2, 3, 4 dalyse numatytus administracinius nusižengimus gali būti skiriamas tabako gaminių ar susijusių gaminių konfiskavimas. Už šio straipsnio 5, 6 dalyse numatytus administracinius nusižengimus privaloma skirti tabako gaminių ar susijusių gaminių konfiskavimą.

OLDER EDITION (2024-11-15) of the citing provision (170 str. 6 d.):
6. Šio straipsnio 5 dalyje numatytas administracinis nusižengimas, padarytas pakartotinai,
užtraukia baudą nuo septynių šimtų aštuoniasdešimt iki vieno tūkstančio devynių šimtų penkiasdešimt eurų.

### 3951b90576b3
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „5 dalyje“ veda į  administracinių nusižengimų kodekso patvirtinimo, įsigalioj 170 str. 5 d., bet tekstas, kuris ten buvo 2024-11-15 redakcijoje, dabar yra 170 str. 7 d.
Reference: „5 dalyje“ at 170 str. 6 d.

---

## Lietuvos Respublikos su nekilnojamuoju turtu susijusio kredito įstatymas
Citing article, long: the part in question whole, the rest shortened:
3 straipsnis. Pagrindinės šio įstatymo sąvokos
1. Bendra kredito gavėjo mokama suma – bendros kredito sumos ir bendros kredito kainos suma.
2. Bendra kredito kaina – kredito gavėjo išlaidos, susijusios su kreditu (palūkanos, komisinis atlyginimas, turto vertinimo išlaidos, kai toks vertinimas būtinas kreditui […]
3. Bendra kredito suma – kredito suma, kuria galima naudotis pagal kredito sutartį.
4. Bendros kredito kainos metinė norma – bendra kredito kaina, išreiškiama metine bendros kredito sumos procentine dalimi, kuri kiekvienais metais yra lygi dabartinei vis […]
5. Buveinės valstybė narė – valstybė narė, kurioje yra:
1) pagrindinę veiklos dalį sudarančios kredito tarpininko veiklos vietos adresas, kai kredito tarpininkas yra fizinis asmuo;
2) kredito davėjo arba kredito tarpininko, kai jis yra juridinis asmuo, registruota buveinė arba, jeigu pagal savo valstybės narės teisę kredito davėjas arba kredito tarp […]
6. Darbuotojas – fizinis asmuo, kuris:
1) darbo santykiais arba jų esmę atitinkančiais santykiais yra susijęs su kredito davėju, kredito tarpininku arba tarpusavio skolinimo platformos operatoriumi ir vykdydam […]
2) tiesiogiai vadovauja šios dalies 1 punkte nurodytiems asmenims arba prižiūri jų darbą.
7. Fiksuotoji kredito palūkanų norma – kredito davėjo ar paskolos davėjo ir kredito gavėjo susitarta viena kredito palūkanų norma, nustatyta visam kredito sutarties galio […]
8. Neteko galios nuo 2025-05-01
9. Konsultacinės kredito teikimo paslaugos – asmeninių rekomendacijų kredito gavėjui teikimo dėl vieno ar daugiau sandorių, susijusių su kredito sutartimis, veikla, kuri  […]
10. Kreditingumo vertinimas – galimybės vykdyti skolinius įsipareigojimus, prisiimtus sudarant kredito sutartį, vertinimas.
11. Kredito davėjas – asmuo, išskyrus fizinį asmenį ir pelno nesiekiantį juridinį asmenį, kuris verslo tikslais teikia arba įsipareigoja suteikti kreditą.
>>> 12. Kredito davėjų arba tarpusavio skolinimo platformos operatorių grupė (toliau – grupė) – kredito davėjų grupė arba tarpusavio skolinimo platformos operatorių grupė, kurių finansinės ataskaitos turi būti sujungiamos ir teikiamos kaip įmonių grupės konsoliduotųjų finansinių ataskaitų rinkinys, kaip nustatyta Lietuvos Respublikos įmonių grupių konsoliduotosios atskaitomybės įstatyme.
13. Kredito gavėjas – fizinis asmuo, kuris siekia sudaryti arba sudaro kredito sutartį asmeninėms, šeimos, namų ūkio, bet ne verslo ar profesinėms reikmėms.
14. Kredito ir kitų finansinių produktų ar paslaugų grupavimas (toliau – grupavimas) – kredito ir kitų finansinių produktų ar paslaugų sujungimas į grupę, kai kredito sut […]
15. Kredito ir kitų finansinių produktų ar paslaugų siejimas (toliau – siejimas) – kredito ir kitų finansinių produktų ar paslaugų sujungimas į grupę, kai kredito gavėjas […]
16. Kredito įstaiga – kaip tai apibrėžta 2013 m. birželio 26 d. Europos Parlamento ir Tarybos reglamento (ES) Nr. 575/2013 dėl prudencinių reikalavimų kredito įstaigoms i […]
17. Kredito palūkanų norma – metinė palūkanų norma, išreiškiama fiksuotuoju arba kintamuoju procentiniu dydžiu, taikomu išmokėtai kredito daliai.
18. Kredito sutartis – sutartis, pagal kurią kredito davėjas arba paskolos davėjas teikia arba įsipareigoja suteikti kredito gavėjui kreditą atidėtojo mokėjimo, paskolos  […]
19. Kredito tarpininkas – fizinis arba juridinis asmuo, kuris, veikdamas ne kaip kredito davėjas, tarpusavio skolinimo platformos operatorius arba notaras, kredito gavėją […]
1) pateikia arba siūlo kredito sutartį kredito gavėjui;
2) padeda kredito gavėjui atlikti kitus, negu šios dalies 1 punkte nurodyti, su kredito gavimu susijusius veiksmus prieš sudarant kredito sutartį;
3) kredito davėjo arba tarpusavio skolinimo platformos operatoriaus vardu sudaro kredito sutartį su kredito gavėju.
20. Kredito tarpininko atstovas – fizinis arba juridinis asmuo, vykdantis šio straipsnio 19 dalies 1, 2 ir 3 punktuose nurodytą veiklą ir veikiantis tik vieno kredito tar […]
21. Kredito užsienio valiuta sutartis – kredito sutartis, kai kreditas yra išreikštas kita valiuta negu:
1) valiuta, kuria kredito gavėjas gauna pajamas arba kuria išreikštas turtas, iš kurio bus grąžinamas kreditas, arba
2) valstybės narės, kurioje kredito gavėjas nuolat gyvena, valiuta.
22. Papildoma kredito teikimo paslauga – paslauga, kuri papildomai siūloma kredito gavėjui kartu su kredito sutartimi.
23. Paskolos davėjas – fizinis arba juridinis asmuo, kuris per tarpusavio skolinimo platformą teikia arba įsipareigoja suteikti kreditą kredito gavėjui.
24. Patvarioji laikmena – laikmena (kompiuterio diskelis, vienkartinio įrašymo kompaktinis diskas (CD), universalusis skaitmeninis (optinis) diskas (DVD), kredito gavėjo  […]
25. Priežiūros institucija – Lietuvos bankas, šio ir kitų finansų rinkų veiklą reglamentuojančių įstatymų nustatyta tvarka vykdantis kredito davėjų, kredito tarpininkų ir […]
26. Priimančioji valstybė narė – valstybė narė, kuri nėra buveinės valstybė narė ir kurioje kredito davėjas arba kredito tarpininkas turi filialą arba teikia paslaugas ne […]
27. Priklausomas kredito tarpininkas – kredito tarpininkas, kuris veikia:
1) vieno kredito davėjo vardu ir visiška jo atsakomybe;
2) vienos kredito davėjų grupės vardu ir visiška jos atsakomybe arba
3) kredito davėjų ar jų grupių, kurie nesudaro daugumos kredito rinkoje, vardu ir visiška jų atsakomybe.
27^1. Refinansavimas supaprastinta tvarka – procesas, kai kredito davėjas ir (arba) paskolos davėjas, laikydamiesi šio įstatymo IV^1 skyriuje nustatytų reikalavimų ir pro […]
28. Tarpusavio skolinimas – veikla, kai per tarpusavio skolinimo platformą paskolos davėjas teikia arba įsipareigoja suteikti kreditą kredito gavėjui.
29. Tarpusavio skolinimo platforma – tarpusavio skolinimo platformos operatoriaus administruojama informacinė sistema, per kurią vykdomas tarpusavio skolinimas.
30. Tarpusavio skolinimo platformos operatoriaus vadovas – tarpusavio skolinimo platformos operatoriaus teisinę formą reglamentuojančiame įstatyme ir jo steigimo dokument […]
31. Tarpusavio skolinimo platformos operatorius – juridinis asmuo, išskyrus pelno nesiekiantį juridinį asmenį, kuris administruoja tarpusavio skolinimo platformą.
32. Vadovas – kredito davėjo ar kredito tarpininko, kai jis yra juridinis asmuo, teisinę formą reglamentuojančiame įstatyme ir jo steigimo dokumentuose nurodytas juridini […]
33. Valstybė narė – Europos Sąjungos valstybė narė, taip pat Europos ekonominės erdvės valstybė.
34. Kitos šiame įstatyme vartojamos sąvokos suprantamos taip, kaip jos apibrėžiamos Lietuvos Respublikos finansų įstaigų įstatyme, Lietuvos Respublikos įmonių ir įmonių g […]
II SKYRIUS
INFORMAVIMAS PRIEŠ SUDARANT KREDITO SUTARTĮ

### 88d2b68e6715
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2024-07-01: Lietuvos Respublikos įmonių grupių konsoliduotosios atskaitomybės įstatymas
Register: the cited law is not in force since 2024-07-01.

---

## Lietuvos Respublikos mokslo ir studijų įstatymas
Citing article, long: the part in question whole, the rest shortened:
90 straipsnis. Disponavimo valstybinių aukštųjų mokyklų nuosavybės teise valdomu ir naudojamu turtu ribojimai
>>> 1. Sandoriai, kuriais remiantis kitų juridinių ir fizinių asmenų nuosavybėn perleidžiamas valstybinės aukštosios mokyklos nuosavybės teise valdomas nekilnojamasis turtas, sudaromi vadovaujantis rinkos kainomis, nustatytomis pagal Turto ir verslo vertinimo pagrindų įstatymą, gavus Vyriausybės arba jos įgaliotos institucijos sutikimą Vyriausybės nustatyta tvarka.
2. Jeigu valstybinės aukštosios mokyklos nuosavybės teise turimas nekilnojamasis turtas perleidžiamas viešo aukciono būdu, aukštoji mokykla, nesudariusi sandorio per 2 vi […]
3. Valstybinės aukštosios mokyklos neturi teisės investuoti į neribotos civilinės atsakomybės juridinius asmenis ir jų steigti. Ribotos civilinės atsakomybės juridinius a […]
1) investuojama į juridinius asmenis, kurie vykdys su valstybinės aukštosios mokyklos vykdoma studijų ar mokslinių tyrimų ir (ar) eksperimentine plėtra susijusias veiklas […]
2) valstybinės aukštosios mokyklos taryba, atsižvelgdama į valstybinės aukštosios mokyklos paskutinių kalendorinių metų finansinę būklę, veiklos rezultatus, užtikrindama  […]
4. Valstybinėms aukštosioms mokykloms draudžiama jų nuosavybės teise valdomu turtu užtikrinti trečiųjų asmenų prievoles.
5. Valstybinės aukštosios mokyklos turi teisę skolintis, tai yra pasirašyti paskolų sutartis, finansinės nuomos sutartis ir kitus įsipareigojamuosius skolos dokumentus, l […]
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
RESPUBLIKOS PREZIDENTAS VALDAS ADAMKUS
Pakeitimai:
1.
Lietuvos Respublikos Seimas, Įstatymas
MOKSLO IR STUDIJŲ ĮSTATYMO 7, 11, 21, 22, 69, 70 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO ĮSTATYMAS
Šio įstatymo 6 straipsnyje išdėstytos Lietuvos Respublikos mokslo ir studijų įstatymo 70 straipsnio 7 dalies nuostatos taikomos ir asmenims, kurių pirmosios pakopos ar vi […]
2.
Lietuvos Respublikos Seimas, Įstatymas
MOKSLO IR STUDIJŲ ĮSTATYMO 7, 10, 12, 17, 19, 20, 21, 22, 23, 43, 44, 47, 48, 51, 55, 57, 66, 69, 70, 71, 73, 75, 95 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO ĮSTATYMAS
3.
Lietuvos Respublikos Seimas, Įstatymas
LIETUVOS RESPUBLIKOS MOKSLO IR STUDIJŲ ĮSTATYMO NR. XI-242 93 STRAIPSNIO PAKEITIMO
4.
Lietuvos Respublikos Seimas, Įstatymas
LIETUVOS RESPUBLIKOS MOKSLO IR STUDIJŲ ĮSTATYMO NR. XI-242 28 STRAIPSNIO PAKEITIMO ĮSTATYMAS
5.
Lietuvos Respublikos Seimas, Įstatymas
LIETUVOS RESPUBLIKOS MOKSLO IR STUDIJŲ ĮSTATYMO NR. XI-242 65 STRAIPSNIO PAKEITIMO ĮSTATYMAS
Šis įstatymas įsigalioja 2014 m. liepos 1 d.
Konstitucinio Teismo nutarimas:
1.
Lietuvos Respublikos Konstitucinis Teismas, Nutarimas
2011-12-22, Žin., 2011, Nr. 160-7591 (2011-12-28)
DĖL LIETUVOS RESPUBLIKOS MOKSLO IR STUDIJŲ ĮSTATYMO (2009 M. BALANDŽIO 30 D. REDAKCIJA) NUOSTATŲ ATITIKTIES LIETUVOS RESPUBLIKOS KONSTITUCIJAI
Pakeitimai:
1.
Lietuvos Respublikos Konstitucinis Teismas, Nutarimas
Nr. KT48-N15/2014, 2014-11-10, paskelbta TAR 2014-11-10, i. k. 2014-16400
Dėl Lietuvos Respublikos mokslo ir studijų įstatymo 20 straipsnio 3 dalies (2012 m. balandžio 24 d. redakcija), 70 straipsnio 7 dalies (2012 m. sausio 19 d. redakcija) nu […]
2.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos mokslo ir studijų įstatymo Nr. XI-242 80 straipsnio pakeitimo įstatymas
3.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos mokslo ir studijų įstatymo Nr. XI-242 7, 42 ir 52 straipsnių pakeitimo įstatymas
4.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos mokslo ir studijų įstatymo Nr. XI-242 70 straipsnio pakeitimo ir Įstatymo papildymo 70-1 straipsniu įstatymas
5.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos mokslo ir studijų įstatymo Nr. XI-242 17 straipsnio pakeitimo įstatymas
6.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos mokslo ir studijų įstatymo Nr. XI-242 pakeitimo įstatymas
7.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos mokslo ir studijų įstatymo Nr. XI-242 pakeitimo įstatymo Nr. XII-2534 1 straipsnio pakeitimo įstatymas
8.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos mokslo ir studijų įstatymo Nr. XI-242 pakeitimo įstatymo Nr. XII-2534 2 straipsnio pakeitimo įstatymas
9.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos mokslo ir studijų įstatymo Nr. XI-242 12 straipsnio pakeitimo ir Įstatymo papildymo 72-1 straipsniu įstatymas
10.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos mokslo ir studijų įstatymo Nr. XI-242 17 straipsnio pakeitimo įstatymas
11.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos mokslo ir studijų įstatymo Nr. XI-242 75 ir 83 straipsnių pakeitimo įstatymas
12.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos mokslo ir studijų įstatymo Nr. XI-242 29 straipsnio pakeitimo įstatymas
13.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos mokslo ir studijų įstatymo Nr. XI-242 72-1 straipsnio pakeitimo įstatymas
14.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos mokslo ir studijų įstatymo Nr. XI-242 19 ir 21 straipsnių pakeitimo įstatymas
15.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos mokslo ir studijų įstatymo Nr. XI-242 48 straipsnio pakeitimo įstatymas
16.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos mokslo ir studijų įstatymo Nr. XI-242 80 ir 82 straipsnių pakeitimo įstatymas
17.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos mokslo ir studijų įstatymo Nr. XI-242 17 straipsnio pakeitimo įstatymas
18.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos mokslo ir studijų įstatymo Nr. XI-242 2, 4 ir 49 straipsnių pakeitimo įstatymas
19.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos mokslo ir studijų įstatymo Nr. XI-242 52 straipsnio pakeitimo įstatymas
20.
Lietuvos Respublikos Konstitucinis Teismas, Nutarimas
Nr. KT15-N10/2018, 2018-06-29, paskelbta TAR 2018-06-29, i. k. 2018-10929
Dėl Lietuvos Respublikos mokslo ir studijų įstatymo 27 straipsnio 2 dalies 9 punkto, 38 straipsnio 1 dalies, 39 straipsnio 1 dalies atitikties Lietuvos Respublikos Konsti […]
21.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos mokslo ir studijų įstatymo Nr. XI-242 85 straipsnio pakeitimo įstatymas
22.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos mokslo ir studijų įstatymo Nr. XI-242 17 straipsnio pakeitimo įstatymas
23.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos mokslo ir studijų įstatymo Nr. XI-242 72-1 straipsnio pakeitimo įstatymas
24.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos mokslo ir studijų įstatymo Nr. XI-242 54 ir 77 straipsnių pakeitimo įstatymas
25.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos mokslo ir studijų įstatymo Nr. XI-242 82 straipsnio pakeitimo įstatymas
26.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos mokslo ir studijų įstatymo Nr. XI-242 4, 14, 15, 21, 23, 24, 84 straipsnių pakeitimo ir 18, 25 straipsnių pripažinimo netekusiais galios įstatymas
27.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos mokslo ir studijų įstatymo Nr. XI-242 27 straipsnio pakeitimo įstatymas
28.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos mokslo ir studijų įstatymo Nr. XI-242 4, 10, 11, 48, 52, 53, 58, 59, 77, 78, 79 ir 82 straipsnių pakeitimo įstatymas
29.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos mokslo ir studijų įstatymo Nr. XI-242 82 straipsnio pakeitimo įstatymo Nr. XIII-1412 pakeitimo įstatymas
30.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos mokslo ir studijų įstatymo Nr. XI-242 82 straipsnio pakeitimo įstatymas
31.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos mokslo ir studijų įstatymo Nr. XI-242 80 ir 82 straipsnių pakeitimo įstatymas
32.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos mokslo ir studijų įstatymo Nr. XI-242 77 straipsnio pakeitimo įstatymas
33.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos mokslo ir studijų įstatymo Nr. XI-242 9, 14 ir 21 straipsnių pakeitimo įstatymas
34.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos mokslo ir studijų įstatymo Nr. XI-242 82 straipsnio pakeitimo ir Įstatymo papildymo 82-1 straipsniu įstatymas
35.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos mokslo ir studijų įstatymo Nr. XI-242 90 straipsnio pakeitimo įstatymas
36.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos mokslo ir studijų įstatymo Nr. XI-242 72-1 straipsnio pakeitimo įstatymas
37.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos mokslo ir studijų įstatymo Nr. XI-242 48, 52 ir 59 straipsnių pakeitimo įstatymas
38.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos mokslo ir studijų įstatymo Nr. XI-242 4, 20 ir 24 straipsnių pakeitimo įstatymas
39.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos mokslo ir studijų įstatymo Nr. XI-242 76 ir 82 straipsnių pakeitimo įstatymas
40.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos mokslo ir studijų įstatymo Nr. XI-242 72-1 straipsnio pakeitimo įstatymas
41.
Lietuvos Respublikos Konstitucinis Teismas, Nutarimas
Nr. KT208-N17/2020, 2020-12-07, paskelbta TAR 2021-07-01, i. k. 2021-14848
Dėl Lietuvos Respublikos mokslo ir studijų įstatymo 75 straipsnio 2, 3 dalių, Lietuvos Respublikos Vyriausybės 2017 m. kovo 1 d. nutarimo Nr. 149 „Dėl Lietuvos Respubliko […]
42.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos mokslo ir studijų įstatymo Nr. XI-242 75, 84 straipsnių pakeitimo ir Įstatymo papildymo 75-1, 75-2, 75-3 straipsniais įstatymas
43.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos mokslo ir studijų įstatymo Nr. XI-242 4 ir 17 straipsnių pakeitimo įstatymas
44.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos mokslo ir studijų įstatymo Nr. XI-242 46, 59, 74, 75, 75-1, 75-2, 75-3, 76, 77, 82, 83 straipsnių pakeitimo, 9 straipsnio pripažinimo netekusiu galio […]
45.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos mokslo ir studijų įstatymo Nr. XI-242 72-1 straipsnio pakeitimo įstatymas
46.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos mokslo ir studijų įstatymo Nr. XI-242 15, 73 straipsnių pakeitimo ir Įstatymo papildymo 24-1 straipsniu įstatymas
47.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos mokslo ir studijų įstatymo Nr. XI-242 14, 84 straipsnių pakeitimo ir Įstatymo papildymo 18-1 straipsniu įstatymas
48.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos mokslo ir studijų įstatymo Nr. XI-242 17 straipsnio pakeitimo įstatymas
49.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos mokslo ir studijų įstatymo Nr. XI-242 4, 10, 11, 15, 27, 28, 35, 38, 39, 48, 52, 53, 56, 58, 60, 65, 66, 67, 69, 71, 72, 72-1, 73, 75-3, 77, 85 strai […]
50.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos mokslo ir studijų įstatymo Nr. XI-242 14, 84 straipsnių pakeitimo ir 18-1, 20 straipsnių pripažinimo netekusiais galios įstatymas
51.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos mokslo ir studijų įstatymo Nr. XI-242 46, 59, 74, 75, 75-1, 75-2, 75-3, 76, 77, 82, 83 straipsnių pakeitimo, 9 straipsnio pripažinimo netekusiu galio […]
52.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos mokslo ir studijų įstatymo Nr. XI-242 4, 19, 52, 53, 58, 77, 82-1 straipsnių pakeitimo įstatymas
53.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos mokslo ir studijų įstatymo Nr. XI-242 46, 59, 74, 75, 75-1, 75-2, 75-3, 76, 77, 82, 83 straipsnių pakeitimo, 9 straipsnio pripažinimo netekusiu galio […]
54.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos mokslo ir studijų įstatymo Nr. XI-242 72-1 straipsnio pakeitimo įstatymas
55.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos mokslo ir studijų įstatymo Nr. XI-242 46, 59, 74, 75, 75-1, 75-2, 75-3, 76, 77, 82, 83 straipsnių pakeitimo, 9 straipsnio pripažinimo netekusiu galio […]
56.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos mokslo ir studijų įstatymo Nr. XI-242 59 straipsnio pakeitimo įstatymas
57.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos mokslo ir studijų įstatymo Nr. XI-242 4, 10, 11, 15, 27, 28, 35, 38, 39, 48, 52, 53, 56, 58, 60, 65, 66, 67, 69, 71, 72, 72-1, 73, 75-3, 77, 85 strai […]
58.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos mokslo ir studijų įstatymo Nr. XI-242 4, 10, 11, 15, 27, 28, 35, 38, 39, 48, 52, 53, 56, 58, 60, 65, 66, 67, 69, 71, 72, 72-1, 73, 75-3, 77, 85 strai […]
59.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos mokslo ir studijų įstatymo Nr. XI-242 68 straipsnio pakeitimo įstatymas
60.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos mokslo ir studijų įstatymo Nr. XI-242 4, 10, 11, 15, 27, 28, 35, 38, 39, 48, 52, 53, 56, 58, 60, 65, 66, 67, 69, 71, 72, 72-1, 73, 75-3, 77, 85 strai […]
61.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos mokslo ir studijų įstatymo Nr. XI-242 46, 59, 74, 75, 75-1, 75-2, 75-3, 76, 77, 82, 83 straipsnių pakeitimo, 9 straipsnio pripažinimo netekusiu galio […]
62.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos mokslo ir studijų įstatymo Nr. XI-242 87 straipsnio pakeitimo įstatymas
63.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos mokslo ir studijų įstatymo Nr. XI-242 4, 10, 11, 15, 27, 28, 35, 38, 39, 48, 52, 53, 56, 58, 60, 65, 66, 67, 69, 71, 72, 72-1, 73, 75-3, 77, 85 strai […]
64.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos mokslo ir studijų įstatymo Nr. XI-242 4, 10, 11, 15, 27, 28, 35, 38, 39, 48, 52, 53, 56, 58, 60, 65, 66, 67, 69, 71, 72, 72-1, 73, 75-3, 77, 85 strai […]
65.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos dėl Lietuvos Respublikos mokslo ir studijų įstatymo Nr. XI-242 46, 59, 74, 75, 75-1, 75-2, 75-3, 76, 77, 82, 83 straipsnių pakeitimo, 9 straipsnio pr […]
66.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos mokslo ir studijų įstatymo Nr. XI-242 4, 5, 15, 17, 22, 42, 43, 44, 51, 53, 72-1, 75-3, 76-2, 80, 81, 82-1, 90 straipsnių pakeitimo ir Įstatymo papil […]
67.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos mokslo ir studijų įstatymo Nr. XI-242 77 straipsnio pakeitimo įstatymas
68.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos mokslo ir studijų įstatymo Nr. XI-242 62 ir 77 straipsnių pakeitimo įstatymas
69.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos mokslo ir studijų įstatymo Nr. XI-242 67 straipsnio pakeitimo įstatymas
70.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos mokslo ir studijų įstatymo Nr. XI-242 10 straipsnio pakeitimo įstatymas
71.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos mokslo ir studijų įstatymo Nr. XI-242 72-1 straipsnio pakeitimo įstatymas
72.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos mokslo ir studijų įstatymo Nr. XI-242 72-1 straipsnio pakeitimo įstatymas
73.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos mokslo ir studijų įstatymo Nr. XI-242 4, 10, 11, 15, 27, 28, 35, 38, 39, 48, 52, 53, 56, 58, 60, 65, 66, 67, 69, 71, 72, 72-1, 73, 75-3, 77, 85 strai […]
74.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos mokslo ir studijų įstatymo Nr. XI-242 15, 17, 42, 43, 44 ir 48 straipsnių pakeitimo įstatymas
75.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos mokslo ir studijų įstatymo Nr. XI-242 72-1 straipsnio pakeitimo įstatymas
76.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos mokslo ir studijų įstatymo Nr. XI-242 4, 10, 11, 15, 27, 28, 35, 38, 39, 48, 52, 53, 56, 58, 60, 65, 66, 67, 69, 71, 72, 72-1, 73, 75-3, 77, 85 strai […]
77.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos mokslo ir studijų įstatymo Nr. XI-242 80 straipsnio pakeitimo įstatymas
78.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos mokslo ir studijų įstatymo Nr. XI-242 2, 3, 4, 8, 13, 34, 42, 44, 48, 49, 52, 53, 54, 57, 58, 59, 61, 68, 74, 76-1, 76-2, 77, 82, 83, 84, 85 ir 87 st […]

### d77087bc9290
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2026-05-01: Lietuvos Respublikos turto ir verslo vertinimo pagrindų įstatymas
Register: the cited law is not in force since 2026-05-01.

---

## Lietuvos Respublikos draudimo įstatymas
Citing article, whole:
161 straipsnis. Reikalavimai draudimo brokerių įmonei
1. Joks kitas juridinis asmuo, išskyrus draudimo brokerių įmonę ir įstatymų nustatytas išimtis, neturi teisės savo pavadinime vartoti žodžių junginių „draudimo brokerių bendrovė“, „draudimo brokeris“ ar jiems tapataus junginio. Atsižvelgiant į planuojamą veiklos teritoriją, šie žodžių junginiai gali būti vartojami ir užsienio kalba.
2. Draudimo brokerių įmonės įstatinis kapitalas negali būti mažesnis kaip 18 750 eurų, o nuosavas kapitalas – ne mažesnis kaip 4 procentai per finansinius metus draudimo brokerių įmonės gautų draudimo įmokų, kurios mokėtinos draudikams, ir ne mažesnis kaip 18 750 eurų.
3. Draudimo brokerių įmonė privalo apdrausti profesinę civilinę atsakomybę. Draudimo suma turi būti ne mažesnė kaip 1 250 000 eurų vienam draudžiamajam įvykiui ir 1 850 000 eurų visiems draudžiamiesiems įvykiams per metus. Draudimo apsauga privalo galioti visose Europos ekonominės erdvės valstybėse. Draudimo brokerių įmonė privalo turėti draudimo apsaugą visą savo veiklos laiką.
>>> 4. Draudimo brokerių įmonė neturi teisės vykdyti jokios kitos ūkinės veiklos, išskyrus draudimo, perdraudimo ir pensijų kaupimo produktų platinimo ir kitų finansinių paslaugų teikimo veiklą. Be to, draudimo brokerių įmonė gali vertinti draudžiamą turtą Lietuvos Respublikos turto ir verslo vertinimo pagrindų įstatymo nustatyta tvarka.
5. Su draudimo ir perdraudimo produktų platinimu susijusias funkcijas draudimo brokerių įmonėje gali atlikti tik joje dirbantis ar renkamas pareigas einantis draudimo brokeris.
6. Draudimo brokerių įmonė privalo atidaryti atskirą kredito įstaigos sąskaitą, į kurią pervedamos tik draudėjų, apdraustųjų, naudos gavėjų ir nukentėjusių trečiųjų asmenų lėšos ir draudikų lėšos, skirtos šiems asmenims išmokėti. Į šias lėšas negali būti nukreipiami išieškojimai pagal kitas draudimo brokerių įmonės prievoles, o draudimo brokerių įmonei bankrutavus iš šioje sąskaitoje esančių lėšų gali būti tenkinami tik draudėjų, apdraustųjų, naudos gavėjų ir nukentėjusių trečiųjų asmenų reikalavimai. Priežiūros institucija turi teisę nustatyti privalomus reikalavimus draudimo brokerių įmonėms dėl lėšų, laikomų atskiroje kredito įstaigos sąskaitoje.
7. Draudimo brokerių įmonė privalo teikti priežiūros institucijai šios institucijos nustatytos formos statistinę, finansinę ir kitokią informaciją, reikalingą draudimo brokerių įmonės veiklos priežiūrai.
8. Draudimo brokerių įmonė privalo iki draudimo sutarties sudarymo teikti priežiūros institucijos nustatytą ir šio įstatymo 93 ir 116 straipsniuose nurodytą informaciją.
9. Draudimo brokerių įmonė turi teisę vykdyti draudimo produktų platinimo veiklą tiek draudiko, tiek draudėjo, apdraustojo, naudos gavėjo ar nukentėjusio trečiojo asmens pavedimu, tačiau draudimo brokerių įmonė privalo visuomet veikti draudėjo, apdraustojo, naudos gavėjo ar nukentėjusio trečiojo asmens interesais.“
10. Draudimo brokerių įmonė privalo priežiūros institucijos nustatyta tvarka nagrinėti draudėjų, apdraustųjų, naudos gavėjų, nukentėjusių trečiųjų asmenų ir kitų suinteresuotų asmenų – interesą dėl draudimo brokerių įmonės teikiamų paslaugų ir (arba) draudimo brokerių įmonei tarpininkaujant sudarytų draudimo sutarčių turinčių asmenų (toliau šioje straipsnio dalyje – kiti suinteresuoti asmenys) skundus (prašymus). Draudimo brokerių įmonė privalo išnagrinėti rašytinius draudėjų, apdraustųjų, naudos gavėjų, nukentėjusių trečiųjų asmenų ir kitų suinteresuotų asmenų skundus ir ne vėliau kaip per 15 darbo dienų nuo skundų gavimo dienos pateikti išsamų, motyvuotą, dokumentais pagrįstą atsakymą raštu popieriuje ar naudodama kitą patvariąją laikmeną, jeigu dėl pateikimo formos susitarė draudėjas, apdraustasis, naudos gavėjas, nukentėjęs trečiasis asmuo, kitas suinteresuotas asmuo ir draudimo brokerių įmonė. Išskirtiniais atvejais, kai dėl priežasčių, kurių draudimo brokerių įmonė negali kontroliuoti, atsakymo neįmanoma pateikti per 15 darbo dienų, turi būti išsiunčiamas negalutinis atsakymas, kuriame aiškiai nurodoma atsakymo į skundą vėlavimo priežastys ir terminas, iki kurio draudėjas, apdraustasis, naudos gavėjas, nukentėjęs trečiasis asmuo ir kitas suinteresuotas asmuo gaus galutinį atsakymą. Bet kuriuo atveju galutinio atsakymo pateikimo terminas negali viršyti 35 darbo dienų nuo skundo gavimo dienos. Draudimo brokerių įmonė skundus nagrinėja neatlygintinai.

### fa19e8f4f43b
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2026-05-01: Lietuvos Respublikos turto ir verslo vertinimo pagrindų įstatymas
Register: the cited law is not in force since 2026-05-01.
