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

## Lietuvos Respublikos administracinių nusižengimų kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo tvarkos įstatymas. Lietuvos Respublikos administracinių nusi
Citing article, long: the part in question whole, the rest shortened:
693 straipsnis. Administracinio poveikio priemonės – draudimo vairuoti transporto priemones, kuriose neįrengti antialkoholiniai variklio užraktai, vykdymas
1. Administracinio poveikio priemonė – draudimas vairuoti transporto priemones, kuriose neįrengti antialkoholiniai variklio užraktai, vykdoma šio kodekso ir Lietuvos Resp […]
2. Draudimo vairuoti transporto priemones, kuriose neįrengti antialkoholiniai variklio užraktai, terminai pradedami skaičiuoti pasibaigus teisės vairuoti transporto priem […]
3. Draudimą vairuoti transporto priemones, kuriose neįrengti antialkoholiniai variklio užraktai, vykdo teisę vairuoti transporto priemones suteikianti institucija.
Lietuvos Respublikos
administracinių nusižengimų kodekso
priedas
ĮGYVENDINAMI EUROPOS SĄJUNGOS TEISĖS AKTAI
1. 1995 m. liepos 26 d. Konvencija dėl Europos Bendrijų finansinių interesų apsaugos, parengta vadovaujantis Europos Sąjungos sutarties K.3 straipsniu.
1^1. 1996 m. gruodžio 9 d. Tarybos reglamentas (EB) Nr. 338/97 dėl laukinės faunos ir floros rūšių apsaugos kontroliuojant jų prekybą.
2. 1998 m. birželio 18 d. Tarybos direktyva 98/41/EB dėl įplaukiančiuose į ir išplaukiančiuose iš Bendrijos valstybių narių uostų keleiviniuose laivuose esančių asmenų re […]
3. 2001 m. kovo 12 d. Europos Parlamento ir Tarybos direktyva 2001/18/EB dėl genetiškai modifikuotų organizmų apgalvoto išleidimo į aplinką ir panaikinanti Tarybos direkt […]
4. 2001 m. lapkričio 6 d. Europos Parlamento ir Tarybos direktyva 2001/83/EB dėl Bendrijos kodekso, reglamentuojančio žmonėms skirtus vaistus, su paskutiniais pakeitimais […]
>>> 5. 2002 m. birželio 27 d. Europos Parlamento ir Tarybos direktyva 2002/59/EB, įdiegianti Bendrijos laivų eismo stebėsenos ir informacijos sistemą ir panaikinanti Tarybos direktyvą 93/75/EEB, su paskutiniais pakeitimais, padarytais 2019 m. birželio 28 d. Europos Parlamento ir Tarybos reglamentu (ES) 2019/1243.
6. 2002 m. lapkričio 28 d. Tarybos direktyva 2002/90/EB, apibrėžianti padėjimą neteisėtai atvykti, vykti tranzitu ir apsigyventi.
7. 2003 m. liepos 15 d. Europos Parlamento ir Tarybos reglamentas (EB) Nr. 1946/2003 dėl genetiškai modifikuotų organizmų tarpvalstybinio judėjimo.
8. 2003 m. rugsėjo 22 d. Europos Parlamento ir Tarybos reglamentas (EB) Nr. 1829/2003 dėl genetiškai modifikuoto maisto ir pašarų su paskutiniais pakeitimais, padarytais  […]
9. 2003 m. rugsėjo 22 d. Europos Parlamento ir Tarybos reglamentas (EB) Nr. 1830/2003 dėl genetiškai modifikuotų organizmų ir iš jų pagamintų maisto produktų ir pašarų su […]
10. 2003 m. spalio 13 d. Europos Parlamento ir Tarybos direktyva 2003/87/EB, nustatanti šiltnamio efektą sukeliančių dujų emisijos leidimų sistemą Bendrijoje ir iš dalies […]
11. 2004 m. vasario 11 d. Europos Parlamento ir Tarybos reglamentas (EB) Nr. 261/2004, nustatantis bendras kompensavimo ir pagalbos keleiviams taisykles atsisakymo vežti  […]
12. 2004 m. vasario 11 d. Europos Parlamento ir Tarybos reglamentas (EB) Nr. 273/2004 dėl narkotinių medžiagų pirmtakų (prekursorių) su paskutiniais pakeitimais, padaryta […]
13. 2004 m. kovo 31 d. Europos Parlamento ir Tarybos direktyva 2004/23/EB, nustatanti žmogaus audinių ir ląstelių donorystės, įsigijimo, ištyrimo, apdorojimo, konservavim […]
13^1. 2004 m. kovo 31 d. Europos Parlamento ir Tarybos reglamentas (EB) Nr. 648/2004 dėl ploviklių su paskutiniais pakeitimais, padarytais 2012 m. kovo 14 d. Europos Parl […]
14. 2004 m. balandžio 21 d. Europos Parlamento ir Tarybos direktyva 2004/42/EB dėl lakiųjų organinių junginių, susidarančių naudojant organinius tirpiklius tam tikruose d […]
15. 2004 m. balandžio 21 d. Europos Parlamento ir Tarybos reglamentas (EB) Nr. 785/2004 dėl draudimo reikalavimų oro vežėjams ir orlaivių naudotojams su paskutiniais pake […]
16. 2004 m. balandžio 29 d. Europos Parlamento ir Tarybos direktyva 2004/48/EB dėl intelektinės nuosavybės teisių gynimo.
17. 2004 m. gruodžio 6 d. Tarybos reglamentas (EB) Nr. 2182/2004 dėl į euro monetas panašių medalių ir žetonų su paskutiniais pakeitimais, padarytais 2008 m. gruodžio 18  […]
18. 2004 m. gruodžio 6 d. Tarybos reglamentas (EB) Nr. 2183/2004, išplečiantis Reglamento (EB) Nr. 2182/2004 dėl į euro monetas panašių medalių ir žetonų taikymą nedalyva […]
19. 2004 m. gruodžio 22 d. Tarybos reglamentas (EB) Nr. 111/2005, nustatantis prekybos narkotinių ir psichotropinių medžiagų pirmtakais (prekursoriais) tarp Bendrijos ir  […]
20. 2005 m. rugsėjo 7 d. Europos Parlamento ir Tarybos direktyva 2005/35/EB dėl taršos iš laivų ir sankcijų už pažeidimus įvedimo su paskutiniais pakeitimais, padarytais  […]
21. 2005 m. gruodžio 14 d. Europos Parlamento ir Tarybos reglamentas (EB) Nr. 2111/2005 dėl oro vežėjų, kuriems taikomas draudimas vykdyti veiklą Bendrijoje, Bendrijos są […]
22. 2005 m. gruodžio 20 d. Tarybos reglamentas (EB) Nr. 2173/2005 dėl FLEGT licencijavimo schemos medienos importui į Europos bendriją sukūrimo su paskutiniais pakeitimai […]
23. 2006 m. kovo 15 d. Europos Parlamento ir Tarybos reglamentas (EB) Nr. 561/2006 dėl tam tikrų su kelių transportu susijusių socialinių teisės aktų suderinimo ir iš dal […]
24. Neteko galios nuo 2026-05-21
Punkto naikinimas:
25. 2006 m. liepos 5 d. Europos Parlamento ir Tarybos reglamentas (EB) Nr. 1107/2006 dėl neįgalių asmenų ir ribotos judėsenos asmenų teisių keliaujant oru.
26. Neteko galios nuo 2025-10-07
Punkto naikinimas:
27. 2006 m. gruodžio 12 d. Europos Parlamento ir Tarybos reglamentas (EB) Nr. 1901/2006 dėl pediatrijoje vartojamų vaistinių preparatų, iš dalies keičiantis Reglamentą (E […]
28. 2006 m. gruodžio 18 d. Europos Parlamento ir Tarybos reglamentas (EB) Nr. 1907/2006 dėl cheminių medžiagų registracijos, įvertinimo, autorizacijos ir apribojimų (REAC […]
29. 2006 m. gruodžio 20 d. Europos Parlamento ir Tarybos reglamentas (EB) Nr. 1931/2006, nustatantis vietinio eismo per valstybių narių išorines sausumos sienas taisykles […]
30. 2006 m. gruodžio 22 d. Komisijos reglamentas (EB) Nr. 2023/2006 dėl medžiagų ir gaminių, skirtų liestis su maistu, geros gamybos praktikos su paskutiniais pakeitimais […]
31. Neteko galios nuo 2025-07-03
Punkto naikinimas:
32. 2008 m. gegužės 21 d. Europos Parlamento ir Tarybos direktyva 2008/50/EB dėl aplinkos oro kokybės ir švaresnio oro Europoje su paskutiniais pakeitimais, padarytais 20 […]
33. 2008 m. liepos 9 d. Europos Parlamento ir Tarybos reglamentas (EB) Nr. 765/2008, nustatantis su gaminių prekyba susijusius akreditavimo ir rinkos priežiūros reikalavi […]
34. 2008 m. rugsėjo 24 d. Europos Parlamento ir Tarybos reglamentas (EB) Nr. 1008/2008 dėl oro susisiekimo paslaugų teikimo Bendrijoje bendrųjų taisyklių su paskutiniais  […]
35. 2008 m. rugsėjo 29 d. Tarybos reglamentas (EB) Nr. 1005/2008, nustatantis Bendrijos sistemą, kuria siekiama užkirsti kelią neteisėtai, nedeklaruojamai ir nereglamentu […]
36. 2008 m. lapkričio 19 d. Europos Parlamento ir Tarybos direktyva 2008/98/EB dėl atliekų ir panaikinanti kai kurias direktyvas su paskutiniais pakeitimais, padarytais 2 […]
37. 2008 m. lapkričio 19 d. Europos Parlamento ir Tarybos direktyva 2008/104/EB dėl darbo per laikinojo įdarbinimo įmones.
38. 2008 m. gruodžio 16 d. Europos Parlamento ir Tarybos reglamentas (EB) Nr. 1272/2008 dėl cheminių medžiagų ir mišinių klasifikavimo, ženklinimo ir pakavimo, iš dalies  […]
39. 2008 m. gruodžio 18 d. Tarybos reglamentas (EB) Nr. 44/2009, iš dalies keičiantis Reglamentą (EB) Nr. 1338/2001, nustatantį priemones, būtinas euro apsaugai nuo padir […]
40. 2009 m. balandžio 23 d. Europos Parlamento ir Tarybos direktyva 2009/16/EB dėl uosto valstybės kontrolės su paskutiniais pakeitimais, padarytais 2017 m. lapkričio 15  […]
41. 2009 m. balandžio 23 d. Europos Parlamento ir Tarybos direktyva 2009/18/EB, nustatanti pagrindinius principus, taikomus avarijų jūrų transporto sektoriuje tyrimui, ir […]
42. Neteko galios nuo 2026-01-13
Punkto naikinimas:
43. 2009 m. balandžio 23 d. Europos Parlamento ir Tarybos direktyva 2009/31/EB dėl anglies dioksido geologinio saugojimo, iš dalies keičianti Tarybos direktyvą 85/337/EEB […]
44. 2009 m. gegužės 6 d. Parlamento ir Tarybos direktyva 2009/41/EB dėl riboto genetiškai modifikuotų mikroorganizmų naudojimo.
44^1. 2009 m. birželio 18 d. Europos Parlamento ir Tarybos direktyva 2009/52/EB, kuria numatomi sankcijų ir priemonių nelegaliai esančių trečiųjų šalių piliečių darbdavia […]
45. Neteko galios nuo 2026-01-13
Punkto naikinimas:
46. 2009 m. spalio 21 d. Europos Parlamento ir Tarybos direktyva 2009/126/EB dėl II pakopos benzino garų grąžinimo degalinėse variklinių transporto priemonių bakus pildan […]
47. 2009 m. spalio 21 d. Europos Parlamento ir Tarybos reglamentas (EB) Nr. 1107/2009 dėl augalų apsaugos produktų pateikimo į rinką ir panaikinantis Tarybos direktyvas 7 […]
48. 2009 m. spalio 21 d. Europos Parlamento ir Tarybos direktyva 2009/128/EB, nustatanti Bendrijos veiksmų pagrindus siekiant tausiojo pesticidų naudojimo, su paskutiniai […]
49. 2009 m. lapkričio 20 d. Tarybos reglamentas (EB) Nr. 1224/2009, nustatantis Bendrijos kontrolės sistemą, kuria užtikrinamas bendrosios žuvininkystės politikos taisykl […]
50. 2009 m. lapkričio 25 d. Europos Parlamento ir Tarybos reglamentas (EB) Nr. 1221/2009 dėl organizacijų savanoriško Bendrijos aplinkosaugos vadybos ir audito sistemos ( […]
51. 2009 m. lapkričio 25 d. Europos Parlamento ir Tarybos reglamentas (EB) Nr. 66/2010 dėl ES ekologinio ženklo su paskutiniais pakeitimais, padarytais 2017 m. spalio 24  […]
52. 2009 m. lapkričio 30 d. Europos Parlamento ir Tarybos reglamentas (EB) Nr. 1223/2009 dėl kosmetikos gaminių su paskutiniais pakeitimais, padarytais 2019 m. lapkričio  […]
53. 2010 m. kovo 25 d. Komisijos reglamentas (ES) Nr. 255/2010, kuriuo nustatomos bendrosios oro eismo srautų valdymo taisyklės, su paskutiniais pakeitimais, padarytais 2 […]
54. 2010 m. spalio 20 d. Europos Parlamento ir Tarybos reglamentas (ES) Nr. 995/2010, kuriuo nustatomos veiklos vykdytojų, pateikiančių rinkai medieną ir medienos produkt […]
55. 2010 m. spalio 20 d. Europos Parlamento ir Tarybos reglamentas (ES) Nr. 996/2010 dėl civilinės aviacijos avarijų ir incidentų tyrimo ir prevencijos, kuriuo panaikinam […]
56. 2010 m. lapkričio 24 d. Europos Parlamento ir Tarybos direktyva 2010/75/ES dėl pramoninių išmetamų teršalų (taršos integruotos prevencijos ir kontrolės).
57. 2010 m. lapkričio 24 d. Europos Parlamento ir Tarybos reglamentas (ES) Nr. 1177/2010 dėl jūrų ir vidaus vandenų keliais vykstančių keleivių teisių, kuriuo iš dalies k […]
57^1. 2011 m. vasario 15 d. Tarybos direktyva 2011/16/ES dėl administracinio bendradarbiavimo apmokestinimo srityje ir panaikinanti Direktyvą 77/799/EEB su paskutiniais p […]
58. 2011 m. vasario 16 d. Europos Parlamento ir Tarybos reglamentas (ES) Nr. 181/2011 dėl miesto ir tolimojo susisiekimo autobusų transporto keleivių teisių, kuriuo iš da […]
59. 2011 m. kovo 9 d. Europos Parlamento ir Tarybos reglamentas (ES) Nr. 305/2011, kuriuo nustatomos suderintos statybos produktų rinkodaros sąlygos ir panaikinama Tarybo […]
60. Neteko galios nuo 2026-01-10
Punkto naikinimas:
61. 2011 m. lapkričio 3 d. Komisijos reglamentas (ES) Nr. 1178/2011, kuriuo pagal Europos Parlamento ir Tarybos reglamentą (EB) Nr. 216/2008 nustatomi su civilinės aviaci […]
62. 2011 m. gruodžio 13 d. Europos Parlamento ir Tarybos direktyva 2011/92/ES dėl tam tikrų valstybės ir privačių projektų poveikio aplinkai vertinimo su paskutiniais pak […]
63. 2011 m. gruodžio 13 d. Europos Parlamento ir Tarybos direktyva 2011/93/ES dėl kovos su seksualine prievarta prieš vaikus, jų seksualiniu išnaudojimu ir vaikų pornogra […]
64. 2012 m. gegužės 22 d. Europos Parlamento ir Tarybos reglamentas (ES) Nr. 528/2012 dėl biocidinių produktų tiekimo rinkai ir jų naudojimo su paskutiniais pakeitimais,  […]
65. 2012 m. birželio 21 d. Komisijos reglamentas (ES) Nr. 601/2012 dėl išmetamųjų šiltnamio efektą sukeliančių dujų kiekio stebėsenos ir ataskaitų teikimo pagal Europos P […]
66. 2012 m. liepos 4 d. Europos Parlamento ir Tarybos direktyva 2012/18/ES dėl didelių, su pavojingomis cheminėmis medžiagomis susijusių avarijų pavojaus kontrolės, iš da […]
67. 2012 m. liepos 4 d. Europos Parlamento ir Tarybos direktyva 2012/19/ES dėl elektros ir elektroninės įrangos atliekų su paskutiniais pakeitimais, padarytais 2018 m. ge […]
68. 2012 m. liepos 4 d. Europos Parlamento ir Tarybos reglamentas (ES) Nr. 649/2012 dėl pavojingų cheminių medžiagų eksporto ir importo su paskutiniais pakeitimais, padar […]
69. 2012 m. spalio 5 d. Komisijos reglamentas (ES) Nr. 965/2012, kuriuo pagal Europos Parlamento ir Tarybos reglamentą (EB) Nr. 216/2008 nustatomi su orlaivių naudojimu s […]
70. 2013 m. sausio 15 d. Europos Parlamento ir Tarybos reglamentas (ES) Nr. 168/2013 dėl dviračių ir triračių transporto priemonių bei keturračių patvirtinimo ir rinkos p […]
71. 2013 m. balandžio 17 d. Europos Parlamento ir Tarybos reglamentas (ES) Nr. 345/2013 dėl Europos rizikos kapitalo fondų su paskutiniais pakeitimais, padarytais 2017 m. […]
72. 2013 m. balandžio 17 d. Europos Parlamento ir Tarybos reglamentas (ES) Nr. 346/2013 dėl Europos socialinio verslumo fondų su paskutiniais pakeitimais, padarytais 2017 […]
73. 2013 m. gegužės 2 d. Komisijos reglamentas (ES) Nr. 389/2013, kuriuo pagal Europos Parlamento ir Tarybos direktyvą 2003/87/EB ir Europos Parlamento ir Tarybos sprendi […]
74. 2013 m. birželio 12 d. Europos Parlamento ir Tarybos direktyva 2013/29/ES dėl valstybių narių įstatymų, susijusių su pirotechnikos gaminių tiekimu rinkai, suderinimo  […]
75. 2013 m. birželio 26 d. Europos Parlamento ir Tarybos direktyva 2013/34/ES dėl tam tikrų rūšių įmonių metinių finansinių ataskaitų, konsoliduotųjų finansinių ataskaitų […]
76. 2013 m. lapkričio 20 d. Europos Parlamento ir Tarybos reglamentas (ES) Nr. 1257/2013 dėl laivų perdirbimo, kuriuo iš dalies keičiami Reglamentas (EB) Nr. 1013/2006 ir […]
77. 2013 m. gruodžio 11 d. Europos Parlamento ir Tarybos reglamentas (ES) Nr. 1379/2013 dėl bendro žvejybos ir akvakultūros produktų rinkų organizavimo, kuriuo iš dalies  […]
78. 2013 m. gruodžio 11 d. Europos Parlamento ir Tarybos reglamentas (ES) Nr. 1380/2013 dėl bendros žuvininkystės politikos, kuriuo iš dalies keičiami Tarybos reglamentai […]
79. 2014 m. vasario 4 d. Europos Parlamento ir Tarybos reglamentas (ES) Nr. 165/2014 dėl kelių transporto priemonėse naudojamų tachografų, kuriuo panaikinamas Tarybos reg […]
80. 2014 m. vasario 26 d. Europos Parlamento ir Tarybos direktyva 2014/30/ES dėl valstybių narių įstatymų, susijusių su elektromagnetiniu suderinamumu, suderinimo (nauja  […]
81. 2014 m. balandžio 3 d. Europos Parlamento ir Tarybos direktyva 2014/47/ES dėl Sąjungoje važinėjančių komercinių transporto priemonių techninio patikrinimo kelyje, kur […]
82. 2014 m. balandžio 16 d. Europos Parlamento ir Tarybos direktyva 2014/53/ES dėl valstybių narių įstatymų, susijusių su radijo įrenginių tiekimu rinkai, suderinimo, kur […]
83. 2014 m. balandžio 16 d. Europos Parlamento ir Tarybos reglamentas (ES) Nr. 511/2014 dėl Nagojos protokolo dėl galimybės naudotis genetiniais ištekliais ir sąžiningo b […]
84. Neteko galios nuo 2024-07-02
Punkto naikinimas:
84^1. 2014 m. balandžio 16 d. Europos Parlamento ir Tarybos reglamentas (ES) Nr. 536/2014 dėl žmonėms skirtų vaistų klinikinių tyrimų, kuriuo panaikinama Direktyva 2001/2 […]
85. 2014 m. gegužės 15 d. Europos Parlamento ir Tarybos direktyva 2014/66/ES dėl bendrovės viduje perkeliamų trečiųjų šalių piliečių atvykimo ir apsigyvenimo sąlygų.
86. 2014 m. liepos 23 d. Europos Parlamento ir Tarybos reglamentas (ES) Nr. 910/2014 dėl elektroninės atpažinties ir elektroninių operacijų patikimumo užtikrinimo paslaug […]
87. 2014 m. spalio 22 d. Europos Parlamento ir Tarybos reglamentas (ES) Nr. 1143/2014 dėl invazinių svetimų rūšių introdukcijos ir plitimo prevencijos ir valdymo su pasku […]
88. 2014 m. lapkričio 26 d. Komisijos reglamentas (ES) Nr. 1321/2014 dėl orlaivių nepertraukiamojo tinkamumo skraidyti ir aviacijos produktų, dalių bei prietaisų tinkamum […]
89. 2015 m. vasario 20 d. Komisijos reglamentas (ES) 2015/340, kuriuo pagal Europos Parlamento ir Tarybos reglamentą (EB) Nr. 216/2008 nustatomi su skrydžių vadovų licenc […]
90. 2015 m. balandžio 20 d. Tarybos direktyva (ES) 2015/652, kuria nustatomi skaičiavimo metodai ir atskaitomybės reikalavimai pagal Europos Parlamento ir Tarybos direkty […]
91. 2015 m. balandžio 29 d. Europos Parlamento ir Tarybos reglamentas (ES) 2015/757 dėl jūrų transporto išmetamo anglies dioksido kiekio stebėsenos, ataskaitų teikimo ir  […]
92. 2015 m. gegužės 20 d. Europos Parlamento ir Tarybos direktyva (ES) 2015/849 dėl finansų sistemos naudojimo pinigų plovimui ar teroristų finansavimui prevencijos, kuri […]
92^1. 2015 m. rugsėjo 8 d. Europos Komisijos įgyvendinimo reglamentas (ES) 2015/1501 dėl sąveikumo sistemos pagal Europos Parlamento ir Tarybos reglamento (ES) Nr. 910/20 […]
92^2. 2015 m. rugsėjo 8 d. Europos Komisijos įgyvendinimo reglamentas (ES) 2015/1502, kuriuo pagal Europos Parlamento ir Tarybos reglamento (ES) Nr. 910/2014 dėl elektron […]
93. 2015 m. rugsėjo 9 d. Europos Parlamento ir Tarybos reglamentas (ES) Nr. 2015/1525, kuriuo iš dalies keičiamas Tarybos reglamentas (EB) Nr. 515/97 dėl valstybių narių  […]
94. 2016 m. gegužės 11 d. Europos Parlamento ir Tarybos direktyva (ES) 2016/798 dėl geležinkelių saugos su paskutiniais pakeitimais, padarytais 2020 m. spalio 21 d. Europ […]
95. 2016 m. gegužės 11 d. Europos Parlamento ir Tarybos direktyva (ES) 2016/801 dėl trečiųjų šalių piliečių atvykimo ir gyvenimo mokslinių tyrimų, studijų, stažavimosi, s […]
96. 2016 m. gegužės 11 d. Europos Parlamento ir Tarybos direktyva (ES) 2016/802 dėl sieros kiekio sumažinimo tam tikrose skystojo kuro rūšyse.
97. 2016 m. birželio 8 d. Europos Parlamento ir Tarybos reglamentas (ES) 2016/1012 dėl zootechninių ir genealoginių reikalavimų, taikomų grynaveislių veislinių gyvūnų ir  […]
98. Neteko galios nuo 2024-10-18
Punkto naikinimas:
99. 2016 m. rugsėjo 14 d. Europos Parlamento ir Tarybos reglamentas (ES) 2016/1628 dėl reikalavimų, susijusių su ne keliais judančių mechanizmų vidaus degimo variklių duj […]
100. 2017 m. kovo 15 d. Europos Parlamento ir Tarybos reglamentas (ES) 2017/625 dėl oficialios kontrolės ir kitos oficialios veiklos, kuri vykdoma siekiant užtikrinti mai […]
101. 2017 m. gegužės 17 d. Europos Parlamento ir Tarybos reglamentas (ES) 2017/821, kuriuo nustatomos alavo, tantalo, volframo, jų rūdų ir aukso iš konfliktinių ir didelė […]
102. 2017 m. gegužės 17 d. Europos Parlamento ir Tarybos reglamentas (ES) 2017/852 dėl gyvsidabrio, kuriuo panaikinamas Reglamentas (EB) Nr. 1102/2008, su paskutiniais pa […]
103. 2017 m. gegužės 17 d. Europos Parlamento ir Tarybos direktyva (ES) 2017/828, kuria iš dalies keičiamos Direktyvos 2007/36/EB nuostatos, susijusios su akcininkų ilgal […]
104. 2017 m. birželio 14 d. Europos Parlamento ir Tarybos direktyva (ES) 2017/1132 dėl tam tikrų bendrovių teisės aspektų.
105. 2017 m. lapkričio 15 d. Europos Parlamento ir Tarybos direktyva (ES) 2017/2110 dėl inspektavimo, kuriuo užtikrinamas saugus reguliariąsias paslaugas teikiančių ro-ro […]
105^1. 2017 m. gruodžio 12 d. Europos Parlamento ir Tarybos direktyva (ES) 2017/2397 dėl vidaus vandenų laivybos srities profesinių kvalifikacijų pripažinimo, kuria panai […]
106. 2018 m. gegužės 30 d. Europos Parlamento ir Tarybos reglamentas (ES) 2018/858 dėl motorinių transporto priemonių ir jų priekabų bei tokioms transporto priemonėms ski […]
107. 2018 m. liepos 4 d. Europos Parlamento ir Tarybos reglamentas (ES) 2018/1139 dėl bendrųjų civilinės aviacijos taisyklių ir kuriuo įsteigiama Europos Sąjungos aviacij […]
108. 2018 m. spalio 23 d. Europos Parlamento ir Tarybos reglamentas (ES) 2018/1672 dėl į Sąjungą įvežamų arba iš jos išvežamų grynųjų pinigų kontrolės, kuriuo panaikinama […]
109. 2018 m. gruodžio 11 d. Europos Parlamento ir Tarybos direktyva (ES) 2018/1972, kuria nustatomas Europos elektroninių ryšių kodeksas (nauja redakcija).
109^1. 2018 m. gruodžio 11 d. Europos Parlamento ir Tarybos reglamentas (ES) 2019/6 dėl veterinarinių vaistų, kuriuo panaikinama Direktyva 2001/82/EB.
110. 2018 m. gruodžio 19 d. Komisijos įgyvendinimo reglamentas (ES) 2018/2067 dėl duomenų patikros ir tikrintojų akreditavimo pagal Europos Parlamento ir Tarybos direktyv […]
110^1. 2019 m. kovo 12 d. Komisijos deleguotasis reglamentas (ES) 2019/945 dėl bepiločių orlaivių sistemų ir trečiųjų valstybių bepiločių orlaivių sistemų naudotojų su pa […]
111. 2019 m. balandžio 17 d. Europos Parlamento ir Tarybos reglamentas (ES) 2019/788 dėl Europos piliečių iniciatyvos su pakeitimais, padarytais 2019 m. liepos 23 d. Komi […]
112. 2019 m. balandžio 17 d. Europos Parlamento ir Tarybos reglamentas (ES) 2019/880 dėl kultūros vertybių įvežimo ir importo.
113. 2019 m. balandžio 17 d. Europos Parlamento ir Tarybos reglamentas (ES) 2019/881 dėl ENISA (Europos Sąjungos kibernetinio saugumo agentūros) ir informacinių ir ryšių  […]
114. 2019 m. birželio 5 d. Europos Parlamento ir Tarybos direktyva (ES) 2019/904 dėl tam tikrų plastikinių gaminių poveikio aplinkai mažinimo.
115. 2019 m. birželio 20 d. Europos Parlamento ir Tarybos reglamentas (ES) 2019/1021 dėl patvariųjų organinių teršalų su paskutiniais pakeitimais, padarytais 2020 m. bala […]
116. 2019 m. birželio 20 d. Europos Parlamento ir Tarybos reglamentas (ES) 2019/1148 dėl prekybos sprogstamųjų medžiagų pirmtakais ir jų naudojimo, kuriuo iš dalies keiči […]
116^1. 2020 m. liepos 15 d. Europos Parlamento ir Tarybos direktyva (ES) 2020/1057, kuria nustatomos konkrečios su Direktyva 96/71/EB ir Direktyva 2014/67/ES susijusios k […]
117. 2020 m. gruodžio 17 d. Komisijos įgyvendinimo reglamentas (ES) 2020/2151, kuriuo nustatomos Europos Parlamento ir Tarybos direktyvos (ES) 2019/904 dėl tam tikrų plas […]
117^1. 2021 m. balandžio 29 d. Europos Parlamento ir Tarybos reglamentas (ES) 2021/782 dėl geležinkelių keleivių teisių ir pareigų.
117^2. 2022 m. spalio 19 d. Europos Parlamento ir Tarybos direktyva (ES) 2022/2041 dėl deramo minimaliojo darbo užmokesčio Europos Sąjungoje.
118. 2022 m. gruodžio 15 d. Tarybos direktyva (ES) 2022/2523 dėl visuotinio minimalaus tarptautinių įmonių grupių ir didelių vietos subjektų grupių apmokestinimo lygio už […]
118^1. 2023 m. gegužės 10 d. Europos Parlamento ir Tarybos reglamentas (ES) 2023/956, kuriuo nustatomas pasienio anglies dioksido korekcinis mechanizmas, su paskutiniais  […]
118^2. 2023 m. gegužės 10 d. Europos Parlamento ir Tarybos direktyva (ES) 2023/970, kuria, nustatant darbo užmokesčio skaidrumo ir vykdymo užtikrinimo mechanizmus, griežč […]
118^3. 2023 m. liepos 12 d. Europos Parlamento ir Tarybos reglamentas (ES) 2023/1542 dėl baterijų ir baterijų atliekų, kuriuo iš dalies keičiama Direktyva 2008/98/EB bei  […]
118^4. 2023 m. gegužės 31 d. Europos Parlamento ir Tarybos reglamentas (ES) Nr. 2023/1115 dėl tam tikrų su miškų naikinimu ir alinimu siejamų biržos prekių ir produktų ti […]
118^5. 2023 m. rugpjūčio 17 d. Komisijos įgyvendinimo reglamentas (ES) 2023/1773, kuriuo nustatomos Europos Parlamento ir Tarybos reglamento (ES) 2023/956 taikymo taisykl […]
119. 2024 m. vasario 7 d. Europos Parlamento ir Tarybos reglamentas (ES) 2024/573 dėl fluorintų šiltnamio efektą sukeliančių dujų, kuriuo iš dalies keičiama Direktyva (ES […]
119^1. 2024 m. vasario 7 d. Europos Parlamento ir Tarybos reglamentas (ES) 2024/590 dėl ozono sluoksnį ardančių medžiagų, kuriuo panaikinamas Reglamentas (EB) Nr. 1005/20 […]
119^2. 2024 m. balandžio 11 d. Europos Parlamento ir Tarybos reglamentas (ES) 2024/1157 dėl atliekų vežimo, kuriuo iš dalies keičiami reglamentai (ES) Nr. 1257/2013 ir (E […]
119^3. 2024 m. gruodžio 19 d. Europos Parlamento ir Tarybos reglamentas (ES) Nr. 2024/3234, kuriuo iš dalies keičiamas Reglamentas (ES) 2023/1115, kiek tai susiję su nuos […]
120. 2022 m. gruodžio 14 d. Europos Parlamento ir Tarybos direktyva (ES) 2022/2555 dėl priemonių aukštam bendram kibernetinio saugumo lygiui visoje Sąjungoje užtikrinti,  […]
121. 2022 m. gruodžio 14 d. Europos Parlamento ir Tarybos direktyva (ES) 2022/2557 dėl ypatingos svarbos subjektų atsparumo, kuria panaikinama Tarybos direktyva 2008/114/ […]
122. 2024 m. balandžio 24 d. Europos Parlamento ir Tarybos direktyva (ES) 2024/1226 dėl nusikalstamų veikų apibrėžties ir sankcijų už Sąjungos ribojamųjų priemonių pažeid […]
122^1. 2023 m. lapkričio 22 d. Europos Parlamento ir Tarybos reglamentas (ES) 2023/2842, kuriuo iš dalies keičiamas Tarybos reglamentas (EB) Nr. 1224/2009 ir, kiek tai su […]
123. 2024 m. balandžio 29 d. Europos Parlamento ir Tarybos reglamentas (ES) 2024/1309 dėl priemonių gigabitinių elektroninių ryšių tinklų diegimo sąnaudoms mažinti, kuriu […]
Priedo pakeitimai:
Pakeitimai:
1.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso papildymo 68-1, 357-1 straipsniais ir 29, 33, 59, 65, 71, 73, 74, 168, 182, 183, 184, 191, 209, 243, 247, 254, 26 […]
2.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo tvarkos įstatymo Nr. XII-1869 2, 3, 4, 5, 6 ir 8 straipsnių pakeitimo  […]
3.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso papildymo 217-1 straipsniu, 120, 395, 589 straipsnių ir priedo pakeitimo įstatymas
4.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 234, 506 ir 589 straipsnių pakeitimo įstatymas
5.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 12, 79, 124, 146, 477 ir 548 straipsnių pakeitimo įstatymas
6.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 235, 356, 357, 360, 361, 362, 363, 364, 589 straipsnių pakeitimo ir Kodekso papildymo 356-1, 356-2, 364-1 straips […]
7.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 12, 28, 29, 291, 294, 295, 297, 299, 301, 302, 589, 681, 684, 686 straipsnių ir priedo pakeitimo įstatymas
8.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 66 straipsnio pakeitimo įstatymas
9.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 467 straipsnio ir priedo pakeitimo įstatymas
10.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 415 straipsnio pakeitimo įstatymas
11.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 29, 71, 401, 589 straipsnių ir priedo pakeitimo ir Kodekso papildymo 234-1, 234-2, 270-1 straipsniais įstatymas
12.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 202 straipsnio pakeitimo įstatymas
13.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 590, 637, 646 ir 650 straipsnių pakeitimo įstatymas
14.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 12, 609 ir 616 straipsnių pakeitimo įstatymas
15.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo tvarkos įstatymo Nr. XII-1869 papildymo 3-1 straipsniu įstatymas
16.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 197 straipsnio pripažinimo netekusiu galios ir 589 straipsnio pakeitimo įstatymas
17.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 321 straipsnio pakeitimo įstatymas
18.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 184 straipsnio pakeitimo įstatymas
19.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 187 straipsnio pakeitimo įstatymas
20.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 542, 589 straipsnių ir priedo pakeitimo įstatymas
21.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 488 straipsnio pakeitimo įstatymas
22.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 29 ir 393 straipsnių pakeitimo įstatymas
23.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 505 ir 589 straipsnių pakeitimo įstatymas
24.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 200 straipsnio pakeitimo įstatymas
25.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 100, 101, 106 ir 133 straipsnių pakeitimo įstatymas
26.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 589 straipsnio pakeitimo įstatymas
27.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 250, 268, 303, 312, 589 straipsnių ir priedo pakeitimo ir Kodekso papildymo 236-1, 243-1, 304-1, 304-2 straipsnia […]
28.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 589 straipsnio pakeitimo įstatymas
29.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 172 straipsnio pakeitimo įstatymas
30.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 184 straipsnio pakeitimo įstatymas
31.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 536 ir 589 straipsnių pakeitimo įstatymas
32.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso papildymo 226-1 straipsniu ir 570, 589, 633 straipsnių pakeitimo įstatymas
33.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 130, 131 ir 506 straipsnių pakeitimo įstatymas
34.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 589 straipsnio pakeitimo ir Kodekso papildymo 79-1 straipsniu įstatymas
35.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 417 ir 420 straipsnių pakeitimo įstatymas
36.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 464 straipsnio pakeitimo įstatymas
37.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 187 straipsnio pakeitimo įstatymas
38.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 28, 29, 115, 227, 376, 379, 393, 396, 401, 403, 415, 426, 427, 428, 440, 464, 481, 482, 483, 484, 485, 488, 494,  […]
39.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 76, 168, 484, 485, 491, 589 straipsnių pakeitimo ir Kodekso papildymo 484-1 straipsniu įstatymas
40.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 496 ir 589 straipsnių pakeitimo įstatymas
41.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 479, 480 ir 589 straipsnių pakeitimo įstatymas
42.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 76, 168, 484, 485, 491, 589 straipsnių pakeitimo ir Kodekso papildymo 484-1 straipsniu įstatymo Nr. XIII-731 3 ir […]
43.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 276, 415, 589 ir 611 straipsnių pakeitimo įstatymas
44.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 308, 589 straipsnių ir priedo pakeitimo, Kodekso papildymo 308-1 straipsniu įstatymas
45.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 147 straipsnio ir priedo pakeitimo įstatymas
46.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 356, 459, 589 straipsnių ir priedo pakeitimo įstatymas
47.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 356, 459, 589 straipsnių ir priedo pakeitimo įstatymo Nr. XIII-694 3 ir 4 straipsnių pakeitimo įstatymas
48.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso XV skyriaus pavadinimo, 221, 222 ir 589 straipsnių pakeitimo įstatymas
49.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 50 ir 589 straipsnių pakeitimo įstatymas
50.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 200, 201, 202, 203 straipsnių pripažinimo netekusiais galios ir 589 straipsnio pakeitimo įstatymas
51.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 185, 223 ir 589 straipsnių pakeitimo įstatymas
52.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 6, 75 ir 589 straipsnių pakeitimo įstatymas
53.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 29, 265, 393, 542, 589 straipsnių ir priedo pakeitimo ir Kodekso papildymo 557-1 straipsniu įstatymas
54.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 79, 479, 480, 589 straipsnių pakeitimo ir 82 straipsnio pripažinimo netekusiu galios įstatymas
55.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 90 straipsnio pakeitimo įstatymas
56.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 589 straipsnio pakeitimo įstatymas
57.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 573 straipsnio pakeitimo įstatymas
58.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso papildymo 510-1 straipsniu ir 589 straipsnio pakeitimo įstatymas
59.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso papildymo 510-1 straipsniu ir 589 straipsnio pakeitimo įstatymo Nr. XIII-1162 2 straipsnio pakeitimo įstatymas
60.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 345 straipsnio ir priedo pakeitimo įstatymas
61.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 589 straipsnio pakeitimo ir kodekso papildymo 98-1 ir 494-1 straipsniais įstatymas
62.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 385 ir 589 straipsnių pakeitimo įstatymas
63.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 589 straipsnio pakeitimo įstatymas
64.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 12, 29, 33, 64, 99, 108, 109, 127, 132, 137, 143, 150, 151, 158, 159, 160, 161, 162, 163, 164, 165, 166, 167, 168 […]
65.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso IV skyriaus pavadinimo, 569, 581, 589 straipsnių pakeitimo ir Kodekso papildymo 21-1, 555-1 straipsniais įstatyma […]
66.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 33, 38, 417, 424, 569, 573, 575, 589, 590, 595, 602, 610, 611, 612, 669, 682 ir 686 straipsnių pakeitimo įstatyma […]
67.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 541, 542 ir 589 straipsnių pakeitimo įstatymas
68.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 415 ir 589 straipsnių pakeitimo įstatymas
69.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 134 straipsnio pakeitimo įstatymas
70.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 332 straipsnio pakeitimo įstatymas
71.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 369 ir 589 straipsnių pakeitimo įstatymas
72.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 328, 329, 589 ir 610 straipsnių pakeitimo įstatymas
73.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 128 ir 589 straipsnių pakeitimo įstatymas
74.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 28, 71, 420, 422, 423, 424, 427, 602 ir 603 straipsnių pakeitimo įstatymas
75.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 589 straipsnio pakeitimo įstatymas
76.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 75 straipsnio pakeitimo įstatymas
77.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 123 straipsnio pakeitimo įstatymas
78.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 57 ir 58 straipsnių pakeitimo įstatymas
79.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 541, 542 ir 589 straipsnių pakeitimo įstatymo Nr. XIII-1868 3 straipsnio pakeitimo įstatymas
80.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso papildymo 119-1 straipsniu ir 590, 614 straipsnių ir priedo pakeitimo įstatymas
81.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso papildymo 188-1 straipsniu ir 190, 589 straipsnių pakeitimo įstatymas
82.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso papildymo 370-1 straipsniu ir 370-1, 589 straipsnių ir priedo pakeitimo įstatymas
83.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 658, 659, 660 ir 663 straipsnių pakeitimo įstatymas
84.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 542 straipsnio pakeitimo įstatymas
85.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 459 straipsnio pakeitimo įstatymas
86.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 589 straipsnio pakeitimo įstatymas
87.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 27, 34, 420, 422, 423, 424 straipsnių pakeitimo ir Kodekso papildymo 31-1 ir 693 straipsniais įstatymas
88.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 53, 247, 256, 305, 385 ir 589 straipsnių pakeitimo įstatymas
89.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 426, 449, 454, 455, 589 straipsnių pakeitimo ir Kodekso papildymo 449-1 straipsniu įstatymas
90.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 589 straipsnio pakeitimo įstatymas
91.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 93, 544 ir 589 straipsnių pakeitimo įstatymas
92.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 533 straipsnio pakeitimo įstatymas
93.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 12, 29, 40, 72, 226, 417, 431, 573, 575, 589, 592, 603, 608, 613, 620, 621, 629, 640, 642, 644, 651 ir 653 straip […]
94.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 28, 393, 595, 602, 681, 683 straipsnių ir priedo pakeitimo įstatymas
95.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 248, 589 straipsnių ir priedo pakeitimo ir Kodekso papildymo 251-1 straipsniu įstatymas
96.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 49, 244, 308, 589 straipsnių ir priedo pakeitimo įstatymas
97.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 45, 46, 96, 506, 526, 589 ir 608 straipsnių pakeitimo įstatymas
98.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso papildymo 47-1 straipsniu ir 589 straipsnio pakeitimo įstatymas
99.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 140 straipsnio pakeitimo įstatymas
100.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 96 ir 98 straipsnių pakeitimo įstatymas
101.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso papildymo 47-1 straipsniu ir 589 straipsnio pakeitimo įstatymo Nr. XIII-2476 2 straipsnio pakeitimo įstatymas
102.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 59 straipsnio pakeitimo įstatymas
103.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 59 straipsnio pakeitimo įstatymo Nr. XIII-2805 2 straipsnio pakeitimo įstatymas
104.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 589 straipsnio pakeitimo įstatymas
105.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 558 straipsnio pakeitimo įstatymas
106.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 506, 514, 589 ir 597 straipsnių pakeitimo įstatymas
107.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 512 straipsnio pakeitimo įstatymas
108.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso papildymo 188-1 straipsniu ir 190, 589 straipsnių pakeitimo įstatymo Nr. XIII-2354 3 straipsnio pakeitimo įstatym […]
109.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 343, 344 straipsnių ir priedo pakeitimo įstatymas
110.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 111 straipsnio pripažinimo netekusiu galios ir 241, 258, 262, 263, 264, 265, 267, 268, 269, 589 straipsnių pakeit […]
111.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 589 straipsnio pakeitimo įstatymas
112.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 589 straipsnio pakeitimo ir Kodekso papildymo 198-1 straipsniu įstatymas
113.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 589 straipsnio pakeitimo įstatymas
114.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 107 ir 589 straipsnių pakeitimo įstatymas
115.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 12 straipsnio pakeitimo įstatymas
116.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso papildymo 141-1 straipsniu ir 589 straipsnio ir priedo pakeitimo įstatymas
117.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 505, 517, 589 straipsnių pakeitimo ir Kodekso papildymo 188-2, 505-1, 505-2, 517-1, 517-2, 517-3, 517-4, 560-1 st […]
118.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 48 straipsnio pakeitimo įstatymas
119.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 589 straipsnio pakeitimo įstatymas
120.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 379 ir 381 straipsnių pakeitimo įstatymas
121.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 492 ir 590 straipsnių pakeitimo įstatymas
122.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 426 ir 589 straipsnių pakeitimo įstatymas
123.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 12, 79, 124, 136, 146, 477, 502 ir 548 straipsnių pakeitimo įstatymas
124.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 313 straipsnio ir priedo pakeitimo įstatymas
125.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 589 ir 611 straipsnių pakeitimo įstatymas
126.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 70, 77, 132, 170, 209-1, 212, 234-1, 234-2 straipsnių ir priedo pakeitimo įstatymas
127.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 346 straipsnio pakeitimo įstatymas
128.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 585 straipsnio pakeitimo įstatymas
129.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 589 straipsnio ir priedo pakeitimo ir Kodekso papildymo 480-1 straipsniu įstatymas
130.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 290, 426, 589 ir 604 straipsnių pakeitimo įstatymas
131.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 510 straipsnio pripažinimo netekusiu galios ir 589 straipsnio pakeitimo įstatymas
132.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 455 straipsnio pakeitimo įstatymas
133.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 589 straipsnio pakeitimo įstatymas
134.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 12, 29, 33, 43, 89, 110, 112, 573, 607, 608, 609, 610, 611, 613, 614, 627, 631, 632, 635, 640, 642, 661, 673 stra […]
135.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 422 straipsnio pakeitimo įstatymas
136.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 281 straipsnio pakeitimo įstatymas
137.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 65 straipsnio pakeitimo įstatymas
138.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 342, 589 straipsnių ir priedo pakeitimo ir Kodekso papildymo 342-1, 342-2, 342-3, 342-4, 342-5, 342-6, 342-7 stra […]
139.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 96, 98, 99, 100, 101 ir 150 straipsnių pakeitimo įstatymas
140.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 178, 589 straipsnių pakeitimo ir 179 straipsnio pripažinimo netekusiu galios įstatymas
141.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 247, 589, 608 straipsnių ir priedo pakeitimo ir Kodekso papildymo 248-1, 248-2, 248-3 straipsniais įstatymas
142.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 589 straipsnio ir priedo pakeitimo ir Kodekso papildymo 314-1 straipsniu įstatymas
143.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 367 straipsnio pakeitimo įstatymas
144.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 268 straipsnio pakeitimo įstatymas
145.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 589 straipsnio ir priedo pakeitimo ir Kodekso papildymo 476-1 straipsniu įstatymas
146.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 29 ir 247 straipsnių pakeitimo įstatymas
147.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 185 ir 589 straipsnių pakeitimo įstatymas
148.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 603 straipsnio pakeitimo įstatymas
149.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 33, 414, 610 ir 611 straipsnių pakeitimo įstatymas
150.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 573, 574, 577, 579, 585, 609, 616, 620, 622, 624, 637, 646 ir 647 straipsnių pakeitimo įstatymas
151.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 589 straipsnio pakeitimo ir Kodekso papildymo 96-1, 362-1 straipsniais įstatymas
152.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 33, 414, 610 ir 611 straipsnių pakeitimo įstatymo Nr. XIV-266 4 straipsnio pakeitimo įstatymas
153.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 12, 33, 223, 321, 325, 327, 401, 413-1, 558, 560, 569, 578, 579, 589, 608, 609, 610, 611, 617, 618, 620, 621, 644 […]
154.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 573 ir 589 straipsnių pakeitimo įstatymas
155.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 602, 683 straipsnių ir priedo pakeitimo įstatymas
156.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso papildymo 362-1 straipsniu ir 589 straipsnio pakeitimo įstatymo Nr. XIV-464 pakeitimo įstatymas
157.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 247 straipsnio pakeitimo įstatymas
158.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 96 ir 98 straipsnių pakeitimo įstatymas
159.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 132 ir 170 straipsnių pakeitimo įstatymas
160.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 99, 148, 205 ir 589 straipsnių pakeitimo įstatymas
161.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 463 straipsnio pakeitimo įstatymas
162.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 589 straipsnio pakeitimo įstatymas
163.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 524 straipsnio pakeitimo įstatymas
164.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 627 straipsnio pakeitimo ir Kodekso papildymo 630-1 straipsniu įstatymas
165.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 307, 589 straipsnių pakeitimo ir 306 straipsnio pripažinimo netekusiu galios įstatymas
166.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 425 straipsnio pakeitimo įstatymas
167.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 666 straipsnio pakeitimo įstatymas
168.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 416 straipsnio pakeitimo įstatymas
169.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 59 straipsnio pakeitimo įstatymas
170.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 12, 29, 66, 508, 589 straipsnių ir priedo pakeitimo ir Kodekso papildymo 66-1, 131-1 straipsniais įstatymas
171.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 589 straipsnio pakeitimo įstatymas
172.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 589 straipsnio pakeitimo ir Kodekso papildymo 247-1 straipsniu įstatymas
173.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 101, 393, 448, 450, 451, 452, 453, 454, 456, 459, 463, 589, 611 straipsnių ir priedo pakeitimo įstatymas
174.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 12, 85, 86, 88, 90, 92, 93, 94, 223, 544, 545 straipsnių, XI skyriaus pavadinimo pakeitimo ir Kodekso papildymo 8 […]
175.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 343, 589 straipsnių ir priedo pakeitimo ir Kodekso papildymo 343-1 straipsniu įstatymas
176.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 589 straipsnio pakeitimo ir Kodekso papildymo 342-8, 342-9 straipsniais įstatymas
177.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 589 straipsnio pakeitimo ir Kodekso papildymo 207-1 straipsniu įstatymas
178.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 185 ir 589 straipsnių pakeitimo įstatymo Nr. XIII-3318 3 straipsnio pakeitimo įstatymas
179.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 226, 589 ir 597 straipsnių pakeitimo įstatymas
180.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 589 straipsnio pakeitimo įstatymas
181.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 489 straipsnio pakeitimo įstatymas
182.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 221, 222 ir 589 straipsnių pakeitimo įstatymas
183.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 343, 589 straipsnių ir priedo pakeitimo ir Kodekso papildymo 343-1 straipsniu įstatymo Nr. XIV-1091 3 straipsnio  […]
184.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 28, 29, 71, 415, 416, 417, 420, 422, 423, 424, 426, 427, 428, 431, 589, 602, 603, 608, 611 ir 686 straipsnių pake […]
185.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 247, 589, 608 straipsnių ir priedo pakeitimo ir Kodekso papildymo 248-1, 248-2, 248-3 straipsniais įstatymo Nr. X […]
186.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 589 straipsnio pakeitimo ir Kodekso papildymo 57-1 straipsniu įstatymas
187.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 248 straipsnio pakeitimo įstatymas
188.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 417, 589 ir 603 straipsnių pakeitimo įstatymas
189.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 29 ir 134 straipsnių pakeitimo įstatymas
190.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 572, 624, 627, 630, 632, 647, 661 ir 662 straipsnių pakeitimo įstatymas
191.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 526, 589 straipsnių pakeitimo ir Kodekso papildymo 526-1 straipsniu įstatymas
192.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 12, 29, 208, 210, 211, 589, 611 straipsnių ir priedo pakeitimo ir Kodekso papildymo 188-3, 217-2 straipsniais įst […]
193.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 346 ir 589 straipsnių pakeitimo įstatymas įstatymas
194.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 589 straipsnio pakeitimo įstatymas
195.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 29, 515 ir 589 straipsnių pakeitimo įstatymas
196.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 281, 356 ir 589 straipsnių pakeitimo įstatymas
197.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 12, 29, 208, 210, 211, 589, 611 straipsnių ir priedo pakeitimo ir Kodekso papildymo 188-3, 217-2 straipsniais įst […]
198.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 29, 212, 589 straipsnių pakeitimo ir Kodekso papildymo 188-4 straipsniu įstatymas
199.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 108, 115, 122, 125, 137, 187, 205, 589 straipsnių pakeitimo ir Kodekso papildymo 113-1, 187-1, 474-1 straipsniais […]
200.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 12, 21-1, 373, 374, 375, 376, 377, 378, 380, 381, 382, 421, 484, 576, 577, 579, 581, 584, 587, 588, 589, 594, 608 […]
201.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 223 ir 589 straipsnių pakeitimo įstatymas
202.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 611 straipsnio pakeitimo įstatymas
203.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 488 straipsnio pakeitimo įstatymas
204.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 122 ir 589 straipsnių pakeitimo įstatymas
205.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 122 ir 589 straipsnių pakeitimo įstatymo Nr. XIV-2026 1 straipsnio pakeitimo įstatymas
206.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 589 straipsnio pakeitimo ir Kodekso papildymo 507-1 straipsniu įstatymas
207.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 428 straipsnio pakeitimo įstatymas
208.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 589 straipsnio ir priedo pakeitimo ir Kodekso papildymo 147-1 straipsniu įstatymas
209.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 589 straipsnio pakeitimo ir Kodekso papildymo 333-1 straipsniu įstatymas
210.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 464 straipsnio pakeitimo įstatymas
211.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 247 straipsnio pakeitimo įstatymas
212.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 29, 212, 589 straipsnių pakeitimo ir Kodekso papildymo 188-4 straipsniu įstatymo Nr. XIV-1949 4 straipsnio pakeit […]
213.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 12, 33, 223, 321, 325, 327, 401, 413-1, 558, 560, 569, 578, 579, 589, 608, 609, 610, 611, 617, 618, 620, 621, 644 […]
214.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 12, 85, 86, 88, 90, 92, 93, 94, 223, 544, 545 straipsnių, XI skyriaus pavadinimo pakeitimo ir Kodekso papildymo 8 […]
215.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 247, 589, 608 straipsnių ir priedo pakeitimo ir Kodekso papildymo 248-1, 248-2, 248-3 straipsniais įstatymo Nr. X […]
216.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 12, 21-1, 373, 374, 375, 376, 377, 378, 380, 381, 382, 421, 484, 576, 577, 579, 581, 584, 587, 588, 589, 594, 608 […]
217.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 186 straipsnio pakeitimo įstatymas
218.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 305 straipsnio pakeitimo įstatymas
219.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 557-1 ir 589 straipsnių pakeitimo įstatymas
220.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 77, 170 ir 589 straipsnių pakeitimo ir Kodekso papildymo 170-1 straipsniu įstatymas
221.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 29, 385, 386, 387, 393, 394, 395, 396, 443 ir 589 straipsnių pakeitimo įstatymas
222.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 66 ir 67 straipsnių pakeitimo įstatymas
223.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 349 straipsnio pakeitimo įstatymas
224.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 290 straipsnio pakeitimo įstatymas
225.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 589 straipsnio pakeitimo ir Kodekso papildymo 207-2 straipsniu įstatymas
226.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 218 straipsnio pakeitimo įstatymas
227.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 196 ir 589 straipsnių pakeitimo ir Kodekso papildymo 196-1 straipsniu įstatymas
228.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 351, 352, 353, 354, 355, 357, 358, 359 straipsnių pakeitimo įstatymas
229.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 242, 268, 286 ir 589 straipsnių pakeitimo įstatymas
230.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 307 straipsnio pakeitimo įstatymas
231.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 95, 362-1, 589 straipsnių, priedo pakeitimo ir 96-1 straipsnio pripažinimo netekusiu galios įstatymas
232.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 12, 33, 223, 321, 325, 327, 401, 413-1, 558, 560, 569, 578, 579, 589, 608, 609, 610, 611, 617, 618, 620, 621, 644 […]
233.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 12, 33, 223, 321, 325, 327, 401, 413-1, 558, 560, 569, 578, 579, 589, 608, 609, 610, 611, 617, 618, 620, 621, 644 […]
234.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 119-1 ir 223 straipsnių pakeitimo įstatymas
235.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 589 straipsnio, priedo pakeitimo ir Kodekso papildymo 188-5 straipsniu įstatymas
236.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 12, 29, 235, 236, 239, 242, 247, 260, 262, 271, 276, 281, 284, 285, 291, 293, 295, 296, 303, 304-2, 309, 356, 440 […]
237.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 56, 57, 58 ir 589 straipsnių pakeitimo įstatymas
238.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 589 straipsnio pakeitimo ir 180 straipsnio pripažinimo netekusiu galios įstatymas
239.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 88 straipsnio pakeitimo įstatymas
240.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 242, 268, 286 ir 589 straipsnių pakeitimo įstatymo Nr. XIV-2662 1, 2, 3, 7 ir 8 straipsnių pakeitimo įstatymas
241.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 479, 480, 589 straipsnių ir priedo pakeitimo įstatymas
242.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 96 straipsnio ir priedo pakeitimo įstatymas
243.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 47-1 ir 96 straipsnių pakeitimo įstatymas
244.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 281 straipsnio pakeitimo įstatymas
245.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 72 ir 589 straipsnių pakeitimo įstatymas
246.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 72 ir 589 straipsnių pakeitimo įstatymo Nr. XIV-2916 2 straipsnio pakeitimo įstatymas
247.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 12, 526, 589 straipsnių ir priedo pakeitimo įstatymas
248.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 186 straipsnio pakeitimo įstatymas
249.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 77, 170, 170-1, 492 ir 590 straipsnių pakeitimo įstatymas
250.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 12, 85, 86, 88, 90, 92, 93, 94, 223, 544, 545 straipsnių, XI skyriaus pavadinimo pakeitimo ir Kodekso papildymo 8 […]
251.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 98-1 straipsnio pakeitimo įstatymas
252.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 376, 396, 396-1, 401, 413-1 ir 589 straipsnių pakeitimo ir Kodekso papildymo 376-1, 401-1 ir 413-2 straipsniais į […]
253.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 589 straipsnio pakeitimo įstatymas
254.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 223 straipsnio pakeitimo įstatymas
255.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 589 straipsnio pakeitimo ir Kodekso papildymo 207-2 straipsniu įstatymo Nr. XIV-2518 2 straipsnio pakeitimo įstat […]
256.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 248 straipsnio pakeitimo įstatymas
257.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 373 ir 377 straipsnių pakeitimo įstatymas
258.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 188-4 ir 589 straipsnių pakeitimo įstatymas
259.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 517-4, 560, 560-1 ir 589 straipsnių pakeitimo įstatymas
260.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 196 ir 589 straipsnių pakeitimo ir Kodekso papildymo 196-1 straipsniu įstatymo Nr. XIV-2576 4 straipsnio pakeitim […]
261.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 589 straipsnio pakeitimo įstatymas
262.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 672 ir 676 straipsnių pakeitimo įstatymas
263.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 394 straipsnio pakeitimo įstatymas
264.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 486 straipsnio pakeitimo įstatymas
265.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso priedo pakeitimo įstatymas
266.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 112, 113, 113-1, 351 ir 589 straipsnių pakeitimo įstatymas
267.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 72 straipsnio pakeitimo įstatymas
268.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 12, 294, 295, 301, 302, 589 straipsnių ir priedo pakeitimo įstatymas
269.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 137 straipsnio pakeitimo įstatymas
270.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 383, 589 straipsnių ir priedo pakeitimo, 384 straipsnio pripažinimo netekusiu galios įstatymas
271.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 207, 589, 673 straipsnių, priedo pakeitimo ir Kodekso papildymo 188-6 ir 188-7 straipsniais įstatymas
272.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 241, 247, 248, 248-1, 248-2, 248-3, 249, 250, 252, 255, 255-1, 589, 608 straipsnių ir priedo pakeitimo įstatymas
273.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 464 straipsnio pakeitimo įstatymas
274.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 251-1, 317, 318, 426, 505, 589, 604 straipsnių pakeitimo ir Kodekso papildymo 521-1 straipsniu įstatymas
275.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 291 straipsnio pakeitimo įstatymas
276.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 77 straipsnio pakeitimo įstatymas
277.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 33, 419, 589, 610 ir 611 straipsnių pakeitimo ir Kodekso papildymo 419-1 straipsniu įstatymas
278.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 29, 321, 557, 557-1, 589 straipsnių pakeitimo ir Kodekso papildymo 514-1 straipsniu įstatymas
279.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 12, 29, 243-1, 251, 304-2, 308-1, 310, 589 straipsnių ir priedo pakeitimo, Kodekso papildymo 243-2, 270-2 straips […]
280.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 195 straipsnio pakeitimo įstatymas
281.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 547 straipsnio pakeitimo įstatymas
282.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 314 ir 589 straipsnių pakeitimo įstatymas
283.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 283, 589 straipsnių pakeitimo ir 112, 113-1 straipsnių pripažinimo netekusiais galios įstatymas
284.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 476 straipsnio ir priedo pakeitimo įstatymas
285.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 99, 589 straipsnių ir priedo pakeitimo įstatymas
286.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 120 straipsnio pakeitimo įstatymas
287.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 314 ir 589 straipsnių pakeitimo įstatymo Nr. XV-549 2 straipsnio pakeitimo įstatymas
288.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 12, 53, 113, 256, 276, 334, 357-1, 364, 589 straipsnių pakeitimo ir Kodekso papildymo 334-1, 369-1 straipsniais į […]
289.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 252, 255-1, 589, 608 straipsnių pakeitimo ir Kodekso papildymo 252-1 straipsniu įstatymas
290.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos administracinių nusižengimų kodekso 12, 29, 243-1, 251, 304-2, 308-1, 310, 589 straipsnių ir priedo pakeitimo, Kodekso papildymo 243-2, 270-2 straips […]

### x35fa84a7491
Tool says: the date of a cited EU act differs from other citations.
Details: cituojamo akto data ar numeris nesutampa | cited: 2019-06-28, key: ['EU', 'reglament', '2019/1243'], issuer: su paskutiniais pakeitimais padarytais, dates: {'2019-06-20': 9, '2019-06-28': 1, '2019-07-20': 1}
Adopted / register number of the citing law: Lietuvos Respublikos administracinių nusižengimų kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo tvarkos įstatymas. Lietuvos Respublikos administracinių nusižengimų kodeksas
