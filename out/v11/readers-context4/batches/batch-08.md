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

## LIETUVOS RESPUBLIKOS SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO NR. I-549 2, 8, 17, 29, 33, 45 IR 49 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Citing article, whole:
8 straipsnis. Įstatymo įsigaliojimas ir taikymas
1. Šis įstatymas įsigalioja 2022 m. sausio 1 d.
2. Įsigaliojus šiam įstatymui:
>>> 1) iki 2017 m. gruodžio 31 d. asmenims paskirtų netekto darbingumo (invalidumo) pensijų, kurių bendroji dalis pagal Lietuvos Respublikos socialinio draudimo pensijų įstatymo 45 straipsnio 5 dalies nuostatas yra lygi 2017 m. gruodžio mėnesį asmeniui mokėtos pagrindinės pensijos dalies ir priedo už stažo metus (jeigu šis priedas buvo mokėtas) sumai, taip pat pensijų, asmenims paskirtų iki 2017 m. gruodžio 31 d. ir mokamų pagal Socialinio draudimo pensijų įstatymo 49 straipsnio 7 dalies ir 53 straipsnio 5 dalies nuostatas, iki 2017 m. gruodžio 31 d. mokėta pagrindinė pensijos dalis nuo šio įstatymo įsigaliojimo apskaičiuojama taip:
>>> a) asmenų, netekusių 75–100 procentų darbingumo (iki 2005 m. liepos 1 d. pripažintų I grupės invalidais), pagrindinė netekto darbingumo pensijos dalis yra 150 procentų 2017 m. gruodžio mėnesį galiojusios valstybinės socialinio draudimo bazinės pensijos; asmenų, netekusių 60–70 procentų darbingumo (iki 2005 m. liepos 1 d. pripažintų II grupės invalidais), – 110 procentų 2017 m. gruodžio mėnesį galiojusios valstybinės socialinio draudimo bazinės pensijos; asmenų, netekusių 45–55 procentų darbingumo (iki 2005 m. liepos 1 d. pripažintų III grupės invalidais), – 55 procentai 2017 m. gruodžio mėnesį galiojusios valstybinės socialinio draudimo bazinės pensijos;
>>> b) mokėtinos pagrindinės pensijos dalies dydis asmenims, kuriems mokamos iki 2017 m. gruodžio 31 d. paskirtos netekto darbingumo (invalidumo) pensijos, apskaičiuojamas pagal šios dalies 1 punkto a papunktį perskaičiuotos naujo dydžio pagrindinės netekto darbingumo pensijos dalies ir priedo už stažo metus (jeigu šis priedas buvo mokėtas) sumą indeksuojant pagal socialinio draudimo pensijoms 2018–2022 metams nustatytus indeksavimo koeficientus (toliau – IK). Jeigu atitinkamais kalendoriniais metais socialinio draudimo pensijos bendrajai ir individualiajai dalims buvo nustatyti skirtingi IK, pagal šios dalies 1 punkto a papunktį perskaičiuotam naujam pagrindinės pensijos dalies dydžiui taikomas bendrajai pensijos daliai nustatytas IK;
2) iki šio įstatymo įsigaliojimo paskirtos socialinio draudimo našlaičių pensijos, kurių dydis apskaičiuotas pagal mirusiajam priklausiusios ar galėjusios priklausyti senatvės, senatvės pensijos neįgaliajam ar netekto darbingumo (invalidumo) pensijos, paskirtos turint minimalųjį pensijų draudimo stažą, bet neturint būtinojo pensijų draudimo stažo atitinkamos rūšies pensijai skirti, dydį, perskaičiuojamos nustatant naują mirusiajam galėjusios priklausyti atitinkamos rūšies pensijos dydį pagal šio įstatymo nuostatas;
3) pagal šio įstatymo 3, 4 ir 6 straipsnius bei šios dalies 1 ir 2 punktus nuo 2022 m. sausio 1 d. perskaičiuotos socialinio draudimo senatvės, senatvės pensijos neįgaliajam, netekto darbingumo (invalidumo) ir našlaičių pensijos jų gavėjams pradedamos mokėti ne vėliau kaip 2022 m. birželio 30 d., kartu su naujo dydžio socialinio draudimo senatvės, netekto darbingumo (invalidumo) ar našlaičių pensijomis išmokant jų nepriemoką, susidariusią perskaičiavus atitinkamos rūšies pensiją nuo 2022 m. sausio 1 d.
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
Respublikos Prezidentas Gitanas Nausėda

### xe2b2310009a
Tool says: a time limit has passed.
Details: terminas 2017-12-31 ankstesnis už priėmimo datą 2021-11-23 | limit: 2017-12-31, adopted: 2021-11-23
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO NR. I-549 2, 8, 17, 29, 33, 45 IR 49 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

### x2fffc8c6fd8
Tool says: a time limit has passed.
Details: terminas 2017-12-31 ankstesnis už priėmimo datą 2021-11-23 | limit: 2017-12-31, adopted: 2021-11-23
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO NR. I-549 2, 8, 17, 29, 33, 45 IR 49 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

### xf36226ac27e
Tool says: a time limit has passed.
Details: terminas 2017-12-31 ankstesnis už priėmimo datą 2021-11-23 | limit: 2017-12-31, adopted: 2021-11-23
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO NR. I-549 2, 8, 17, 29, 33, 45 IR 49 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

### x83d76434f49
Tool says: a time limit has passed.
Details: terminas 2005-07-01 ankstesnis už priėmimo datą 2021-11-23 | limit: 2005-07-01, adopted: 2021-11-23
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO NR. I-549 2, 8, 17, 29, 33, 45 IR 49 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

### x7ec7bc72f81
Tool says: a time limit has passed.
Details: terminas 2005-07-01 ankstesnis už priėmimo datą 2021-11-23 | limit: 2005-07-01, adopted: 2021-11-23
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO NR. I-549 2, 8, 17, 29, 33, 45 IR 49 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

### x29dd932cd47
Tool says: a time limit has passed.
Details: terminas 2005-07-01 ankstesnis už priėmimo datą 2021-11-23 | limit: 2005-07-01, adopted: 2021-11-23
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO NR. I-549 2, 8, 17, 29, 33, 45 IR 49 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

### xf206007f22b
Tool says: a time limit has passed.
Details: terminas 2017-12-31 ankstesnis už priėmimo datą 2021-11-23 | limit: 2017-12-31, adopted: 2021-11-23
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO NR. I-549 2, 8, 17, 29, 33, 45 IR 49 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

---

## LIETUVOS RESPUBLIKOS SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO NR. I-549 11, 12, 45, 46, 47, 48, 53 IR 62 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Citing article, whole:
2 straipsnis. 12 straipsnio pakeitimas
Pakeisti 12 straipsnį ir jį išdėstyti taip:
„12 straipsnis. Apskaitos vienetų sumos apskaičiavimas
1. Apskaitos vienetų skaičius, asmens įgytas per kalendorinius metus ar per kalendorinių metų dalį (pensijos skyrimo metais – iki pensijos skyrimo mėnesio), nustatomas padalijus asmens sumokėtų ir (ar) už jį priskaičiuotų pensijų socialinio draudimo įmokų sumą (iki 2018 m. gruodžio 31 d. – neįskaitant kaupiamosios pensijų įmokų dalies sumos, išskyrus šio įstatymo numatytus atvejus) iš pensijų socialinio draudimo įmokų sumos, kurią per tuos kalendorinius metus pagal teisės aktų nustatytą pensijų socialinio draudimo įmokų tarifą apdraustasis ir jo draudėjas privalo sumokėti nuo vidutinio šalies darbo užmokesčio, taikomo apdraustųjų asmenų atitinkamų metų valstybinio socialinio draudimo įmokų bazei skaičiuoti (toliau – vidutinis darbo užmokestis). Tais atvejais, kai pagal Lietuvos Respublikos tarptautinių sutarčių nuostatas ar Europos Sąjungos socialinės apsaugos sistemų koordinavimo reglamentų nuostatas pensija Lietuvoje turi būti skiriama pagal kitoje valstybėje įgytą stažą, laikoma, kad asmuo per kalendorinius metus įgijo vieną apskaitos vienetą, o už kalendorinių metų dalį – proporcingai mažesnę apskaitos vieneto dalį.
2. Jeigu asmuo kalendoriniais metais gavo socialinio draudimo išmokas, nurodytas šio įstatymo 10 straipsnio 3 dalyje, laikoma, kad nuo šių išmokų buvo skaičiuojamos pensijų socialinio draudimo įmokos pagal pensijų socialinio draudimo įmokų tarifą (iki 2018 m. gruodžio 31 d. įskaitant kaupiamosios pensijų įmokos dalį). Įmokų sumai apskaičiuoti taikoma šio įstatymo 10 straipsnio 3 dalyje nurodytų socialinio draudimo išmokų, apskaičiuotų už laikotarpį nuo 2019 m. sausio 1 d., suma didinama 1,289 karto. Šioje dalyje nustatyta tvarka apskaičiuota įmokų suma sudedama su šio straipsnio 1 dalyje nurodyta įmokų suma, pagal kurią nustatomas įgytas apskaitos vienetų skaičius.
>>> 3. Jeigu iki 2018 m. gruodžio 31 d. pensijų kaupime dalyvavęs ir pensijos išmokos sutarties nesudaręs ar išmokos iš pensijų kaupimo bendrovės negavęs asmuo Lietuvos Respublikos pensijų kaupimo įstatymo pakeitimo įstatymo 2 straipsnyje nustatyta tvarka nutraukia dalyvavimą pensijų kaupime, jo pensijų sąskaitoje sukauptos lėšos pervedamos į Valstybinio socialinio draudimo fondo biudžetą ir įskaitomos kaip Valstybinio socialinio draudimo fondo biudžeto gautos asmens pensijų socialinio draudimo įmokos individualiajai pensijos daliai. Dalyvavimą pensijų kaupime nutraukusio asmens iki 2017 m. gruodžio 31 d. įgytų apskaitos vienetų skaičius apskaičiuojamas šio įstatymo nustatyta tvarka kaip pensijų kaupime nedalyvavusiam asmeniui. Nuo 2018 m. sausio 1 d. iki 2018 m. gruodžio 31 d. asmens įgytų apskaitos vienetų skaičius apskaičiuojamas šio straipsnio 1 dalyje nustatyta tvarka įskaitant šiuo laikotarpiu į pensijų fondą pervestą kaupiamosios pensijų įmokos sumą. Pervedamų lėšų suma (įskaitant dalyvio lėšomis sumokėtas pensijų įmokas, jei dalyvis jas mokėjo, ir už dalyvį iš valstybės biudžeto sumokėtas įmokas), viršijanti iš Valstybinio socialinio draudimo fondo biudžeto už asmenį pervestų kaupiamųjų pensijos įmokų sumą, įskaitoma kaip pervedimo metais Valstybinio socialinio draudimo fondo biudžeto gautos asmens pensijų socialinio draudimo įmokos individualiajai pensijos daliai. Už šią sumą apskaitos vienetai apskaičiuojami šio straipsnio 1 dalyje nustatyta tvarka, netaikant 5 apskaitos vienetų per metus apribojimo.
4. Apskaitos vienetai sumuojami už visus metus, kai asmuo buvo draustas pensijų socialiniu draudimu ar gavo šio įstatymo 10 straipsnio 3 dalyje nurodytas išmokas.“

### x5b6c85ac57f
Tool says: a time limit has passed.
Details: terminas 2017-12-31 ankstesnis už priėmimo datą 2018-06-28 | limit: 2017-12-31, adopted: 2018-06-28
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO NR. I-549 11, 12, 45, 46, 47, 48, 53 IR 62 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

---

## Lietuvos Respublikos akcinių bendrovių įstatymas
Citing article, whole:
40 straipsnis. Akcijų pasirašymas
1. Akcijų pasirašymas yra sutartis tarp bendrovės ir fizinio ar juridinio asmens, kuria viena šalis įsipareigoja pateikti tam tikrą skaičių naujų akcijų, o kita šalis – apmokėti visą pasirašytų akcijų emisijos kainą. Steigiamos uždarosios akcinės bendrovės akcijų pasirašymo ir bendrovės steigimo sutartis gali būti vienas dokumentas.
2. Bendrovės akcijų pasirašymo sutartyje turi būti nurodyta:
1) bendrovės pavadinimas;
2) steigiamos bendrovės įstatinio kapitalo dydis ar įstatinio kapitalo padidinimo suma;
3) visuotinio akcininkų susirinkimo, priėmusio nutarimą padidinti įstatinį kapitalą, data;
4) akcinės bendrovės akcijų emisijos ir įstatų įregistravimo datos bei registracijos numeriai;
5) akcijų nominalios vertės ir emisijos kainos, išleidžiamų kiekvienos klasės akcijų skaičius ir jų suteikiamos teisės;
6) akcijų pasirašymo terminai;
7) akcijų apmokėjimo tvarka;
8) akcijų skirstymo jas pasirašiusiesiems tvarka, jeigu akcijų pasirašyta daugiau negu numatyta išleisti;
9) pasirašančiojo akciją pavardė, vardas (juridinio asmens pavadinimas) ir adresas (buveinė);
10) pasirašomų akcijų skaičius pagal klases.
Akcijų pasirašymo sutarties projektą rengia, skelbia ir už duomenų teisingumą atsako steigėjas, o kai bendrovė įregistruota – valdyba. Jeigu asmuo, pasirašęs akciją, nurodė netikslius ar ne visus 9 ir 10 punktuose nurodytus duomenis, akcinė bendrovė gali vienašališkai nutraukti akcijų pasirašymo sutartį ir grąžinti įnašus.
3. Kai akciją pasirašęs asmuo reikalauja, bendrovė (kai bendrovė steigiama – jos steigėjai) per 15 dienų nuo raštiško pareikalavimo dienos privalo sugrąžinti jo įnašus be jokių atskaitymų, jeigu:
1) bendrovė buvo steigiama pažeidžiant Lietuvos Respublikos įstatymus;
2) įstatinis kapitalas padidintas pažeidžiant šį įstatymą;
3) akcijų pasirašymo sutartyje buvo pateikti neteisingi ar ne visi duomenys, nustatyti šio straipsnio antrosios dalies 1–8 punktuose.
4. Asmuo, pasirašęs akciją, negali atsisakyti savo mokestinių įsipareigojimų bendrovei, o bendrovė negali asmens pasirašymą akcijoms skelbti negaliojančiu po to, kai bendrovė buvo įregistruota arba padidino įstatinį kapitalą.
>>> 5. Akcininko pirmumo teisė įsigyti bendrovės naujų akcijų suteikia jam galimybę pasirašyti akcijas, kurių nominali vertė proporcinga jo turimų akcijų nominaliai vertei. Terminas, per kurį akcininkai gali įgyvendinti šią teisę, negali būti trumpesnis kaip 30 dienų. Akcinių bendrovių akcininkai turi teisę Vertybinių popierių komisijos nustatyta tvarka perleisti kitiems asmenims pirmumo teisę įsigyti bendrovės naujų akcijų. Uždarųjų akcinių bendrovių akcininkai turi teisę perleisti pirmumo teisę įsigyti bendrovės naujų akcijų pagal šio įstatymo 34 straipsnio septintosios dalies reikalavimus.

### e959d88a721c
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos vertybinių popierių komisija“, kuri paskutinį teisės aktą registre priėmė 2011-12-22
Register: „Lietuvos Respublikos vertybinių popierių komisija“ adopted 392 acts, the first 1996-11-04, the last 2011-12-22.
Adopted / register number of the citing law: Lietuvos Respublikos akcinių bendrovių įstatymas

---

## LIETUVOS RESPUBLIKOS STATYBOS ĮSTATYMO NR. I-1240 1, 2, 3, 4, 5, 6, 11^1, 12, 14, 15, 17, 18, 22, 24, 26, 27, 27^1, 28, 34, 37, 39, 47, 49, 51, 52^1, 53, 55, 56
Citing article, whole:
12 straipsnis. 37 straipsnio pakeitimas
Pakeisti 37 straipsnį ir jį išdėstyti taip:
„37 straipsnis. Įstatymo įsigaliojimas, įgyvendinimas ir taikymas
1. Šis įstatymas, išskyrus šio straipsnio 2, 3, 4, 5 dalyse nurodytus šio įstatymo straipsnius ir šio straipsnio 6, 7, 8, 9, 11, 12 dalis, įsigalioja 2024 m. lapkričio 1 d.
2. Šio įstatymo 2 straipsnio 6, 18, 19 dalys, 6 straipsnis, 7 straipsnio 1, 2, 3, 6 dalys, 9 straipsnio 1, 7, 9 dalys, 10 straipsnio 3 dalis, 13 straipsnio 1, 2, 3, 4 dalys, 14 straipsnio 10 dalis, 18 straipsnio 9 dalis, 19 straipsnis, 28 straipsnio 3, 5 dalys, 29 straipsnis įsigalioja 2024 m. sausio 1 d.
3. Šio įstatymo 18 straipsnio 2 dalis įsigalioja 2027 m. sausio 2 d.
4. Šio įstatymo 26 straipsnio 2 ir 3 dalys įsigalioja 2024 m. sausio 2 d.
5. Šio įstatymo 2 straipsnio 5, 9, 14 dalys, 3 straipsnio 1 dalis, 4 ir 5 straipsniai, 7 straipsnio 7 dalis, 9 straipsnio 2, 3, 4, 5, 6, 8 dalys, 12 straipsnio 6, 9 dalys, 13 straipsnio 6, 7, 8, 9 dalys, 14 straipsnio 3, 6, 9 dalys, 15 straipsnio 3 dalis, 18 straipsnio 15 dalis, 22 straipsnio 1, 2 dalys, 24 straipsnis, 25 straipsnio 2 dalis, 27 straipsnio 3, 4 dalys, 28 straipsnio 1, 2, 4 dalys, 30 straipsnio 3 dalis, 31, 32, 33 ir 34 straipsniai įsigalioja 2024 m. gegužės 1 d.
6. Šio įstatymo 13 straipsnio 7, 8, 9 dalių ir 33 straipsnio nuostatos taikomos, kai statybą leidžiantis dokumentas išduodamas po 2024 m. gegužės 1 d. Šio įstatymo 13 straipsnio 7, 8, 9 dalių ir 33 straipsnio nuostatos taikomos statinių, kuriems nereikia gauti statybą leidžiančio dokumento, statybai, kuri pradedama po 2024 m. gegužės 1 d.
>>> 7. Šio įstatymo 26 straipsnio 2 ir 3 dalių nuostatos taikomos, kai statybą leidžiantis dokumentas išduodamas po 2024 m. sausio 2 d. Kai prašymas, pagal kurį statybą leidžiantis dokumentas išduotas po 2024 m. sausio 2 d., yra priimtas iki 2024 m. sausio 2 d., galioja iki 2024 m. sausio 2 d. galiojusios Lietuvos Respublikos statybos įstatymo 47 straipsnio 2, 3 dalių nuostatos. Asmuo, siekiantis pasinaudoti šia nuostata, turi įrodyti, kad prašymas dėl statybą leidžiančio dokumento išdavimo yra priimtas iki 2024 m. sausio 2 d.
8. Lietuvos Respublikos Vyriausybė ar jos įgaliota institucija ir aplinkos ministras iki 2024 m. rugpjūčio 31 d. priima šio įstatymo įgyvendinamuosius teisės aktus, išskyrus šio straipsnio 5 dalyje nurodytiems straipsniams įgyvendinti reikalingus teisės aktus.
9. Vyriausybė ar jos įgaliota institucija ir aplinkos ministras iki 2024 m. balandžio 30 d. priima šio straipsnio 5 dalyje nurodytiems straipsniams įgyvendinti reikalingus teisės aktus.
10. Iki 2024 m. lapkričio 1 d. pradėtos statybą leidžiančių dokumentų išdavimo procedūros baigiamos vykdyti pagal šių procedūrų vykdymo pradžios (prašymo gauti statybą leidžiantį dokumentą užregistravimo dienos) metu galiojusius teisės aktus. Kitos to paties objekto statybos procedūros atliekamos pagal šių procedūrų vykdymo pradžios (prašymo užregistravimo dienos) metu galiojusius teisės aktus.
11. Taikant šio įstatymo nuostatas, kai statinio projektavimas pradėtas iki 2024 m. lapkričio 1 d. ir:
1) kai statytojas (užsakovas) ir statinio projektuotojas yra pasirašę techninio projekto arba techninio darbo projekto rengimo sutartį ir yra atliktos visuomenės informavimo ir dalyvavimo procedūros (kai jos privalomos), teikiant prašymą išduoti statybą leidžiantį dokumentą, vietoj projektinių pasiūlymų gali būti pateikiamas techninis projektas arba techninis darbo projektas;
2) kai siekiant gauti statybą leidžiantį dokumentą buvo pateiktas techninis projektas, pranešant apie statybos pradžią vietoj techninio darbo projekto gali būti pateikiamas darbo projektas, techninio projekto ir darbo projekto ekspertizės (kai jos privalomos);
3) kai savivaldybei pateiktas prašymas patvirtinti projektinių pasiūlymų užduotį, visuomenės informavimo ir dalyvavimo procedūros (kai jos privalomos) gali būti baigiamos iki 2024 m. lapkričio 1 d. galiojusia tvarka. Tokiu atveju procedūrų pabaiga laikoma visuomenės informavimo ir dalyvavimo procedūrų ataskaitos parengimas ir paviešinimas.
12. Iki 2024 m. gegužės 1 d. į teismo ekspertų sąrašą įrašyti statybos techninės veiklos pagrindinių sričių vadovai (išskyrus statinio projekto ekspertizės, statinio projekto dalies ekspertizės, statinio ekspertizės ar statinio dalies ekspertizės vadovų pareigas galinčius eiti asmenis) per 5 metus nuo šio įstatymo 9 straipsnio 8 dalies įsigaliojimo turi įgyti teisę eiti statinių projekto ekspertizės vadovo, projekto dalies ekspertizės vadovo, statinio ekspertizės vadovo, statinio dalies ekspertizės vadovo pareigas. Neįvykdę šio reikalavimo, šie asmenys išbraukiami iš teismo ekspertų sąrašo.
13. Įsigaliojus šio įstatymo 2 straipsnio 9 dalyje keičiamai sąvokai „savavališka statyba“, jos apibrėžtis taikoma visai savavališkai statybai, taip pat ir pradėtai iki šios sąvokos apibrėžties įsigaliojimo.“
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
Respublikos Prezidentas Gitanas Nausėda

### x2a8ddba9c15
Tool says: a time limit has passed.
Details: terminas 2024-01-02 ankstesnis už priėmimo datą 2024-03-28 | limit: 2024-01-02, adopted: 2024-03-28
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS STATYBOS ĮSTATYMO NR. I-1240 1, 2, 3, 4, 5, 6, 11^1, 12, 14, 15, 17, 18, 22, 24, 26, 27, 27^1, 28, 34, 37, 39, 47, 49, 51, 52^1, 53, 55, 56, 57, 59 STRAIPSNIŲ, ŠEŠTOJO SKIRSNIO PA

### xfc650d42e5d
Tool says: a time limit has passed.
Details: terminas 2024-01-02 ankstesnis už priėmimo datą 2024-03-28 | limit: 2024-01-02, adopted: 2024-03-28
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS STATYBOS ĮSTATYMO NR. I-1240 1, 2, 3, 4, 5, 6, 11^1, 12, 14, 15, 17, 18, 22, 24, 26, 27, 27^1, 28, 34, 37, 39, 47, 49, 51, 52^1, 53, 55, 56, 57, 59 STRAIPSNIŲ, ŠEŠTOJO SKIRSNIO PA

### x0800e79689d
Tool says: a time limit has passed.
Details: terminas 2024-01-02 ankstesnis už priėmimo datą 2024-03-28 | limit: 2024-01-02, adopted: 2024-03-28
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS STATYBOS ĮSTATYMO NR. I-1240 1, 2, 3, 4, 5, 6, 11^1, 12, 14, 15, 17, 18, 22, 24, 26, 27, 27^1, 28, 34, 37, 39, 47, 49, 51, 52^1, 53, 55, 56, 57, 59 STRAIPSNIŲ, ŠEŠTOJO SKIRSNIO PA

---

## LIETUVOS RESPUBLIKOS VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO NR. I-549 PAKEITIMO ĮSTATYMO NR. XII-2512 1 IR 3 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Citing article, whole:
24 straipsnis. 1 straipsnyje išdėstyto Lietuvos Respublikos socialinio draudimo pensijų įstatymo 51 straipsnio pakeitimas
1. Pakeisti 1 straipsnyje išdėstyto Lietuvos Respublikos socialinio draudimo pensijų įstatymo 51 straipsnio pavadinimą ir jį išdėstyti taip:
„51 straipsnis. Asmens, kuris teisę gauti pensiją įgyja nuo 2018 m. sausio 1 d., apskaitos vienetų skaičiaus nustatymas“.
2. Pakeisti 1 straipsnyje išdėstyto Lietuvos Respublikos socialinio draudimo pensijų įstatymo 51 straipsnio 1 dalį ir ją išdėstyti taip:
>>> „1. Asmens, kuris teisę gauti pensiją įgyja nuo 2018 m. sausio 1 d. ir yra įgijęs stažo iki 1994 m. sausio 1 d. ir laikotarpiu nuo 1994 m. sausio 1 d. iki 2017 m. gruodžio 31 d., apskaitos vienetų, įgytų iki 2017 m. gruodžio 31 d., skaičius apskaičiuojamas pagal formulę AV1 + (AV1 : S1) S2, kurioje:
1) AV1 – dydis, gautas sudėjus laikotarpiu nuo 1994 m. sausio 1 d. iki 2017 m. gruodžio 31 d. Valstybinio socialinio draudimo fondo informacinėje sistemoje fiksuotas kiekvienų kalendorinių metų asmens draudžiamąsias pajamas (įskaitant ir pakaitines pajamas, apskaičiuotas pagal netekto darbingumo pensijos byloje fiksuotą asmens draudžiamųjų pajamų koeficientą), padalintas iš 12 atitinkamų metų draudžiamųjų pajamų dydžių (iki 2002 m. – 12 vidutinių tų metų mėnesinių draudžiamųjų pajamų dydžių);
2) S1 – metų skaičius, per 1994–2017 metų laikotarpį asmeniui įskaitomas į stažą;
>>> 3) S2 – metų skaičius iki 1994 m. sausio 1 d., įskaitomas asmeniui į stažą.“
3. Papildyti 1 straipsnyje išdėstyto Lietuvos Respublikos socialinio draudimo pensijų įstatymo 51 straipsnį nauja 2 dalimi:
>>> „2. Kai visas asmens stažas yra įgytas iki 1994 m. sausio 1 d., jo įgytų apskaitos vienetų skaičiumi laikomas dydis S2, suapvalintas iki dviejų skaitmenų po kablelio. Kai, apskaičiuojant apskaitos vienetų skaičių pagal šio straipsnio 1 ir 3 dalis, sandauga (AV1 : S1) S2 yra mažesnė už dydį S2, suapvalintą dviejų skaitmenų po kablelio tikslumu, asmens įgytų apskaitos vienetų skaičius apskaičiuojamas pagal formulę AV1 + S2 (pensijų kaupimo dalyviams – pagal formulę AV2 + S2).“
4. Buvusias 1 straipsnyje išdėstyto Lietuvos Respublikos socialinio draudimo pensijų įstatymo 51 straipsnio 2, 3, 4, 5 dalis laikyti atitinkamai 3, 4, 5, 6 dalimis.

### xe834a14a574
Tool says: a time limit has passed.
Details: terminas 1994-01-01 ankstesnis už priėmimo datą 2017-12-12 | limit: 1994-01-01, adopted: 2017-12-12
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO NR. I-549 PAKEITIMO ĮSTATYMO NR. XII-2512 1 IR 3 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

### x80c960817b5
Tool says: a time limit has passed.
Details: terminas 1994-01-01 ankstesnis už priėmimo datą 2017-12-12 | limit: 1994-01-01, adopted: 2017-12-12
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO NR. I-549 PAKEITIMO ĮSTATYMO NR. XII-2512 1 IR 3 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

### xe264c756012
Tool says: a time limit has passed.
Details: terminas 1994-01-01 ankstesnis už priėmimo datą 2017-12-12 | limit: 1994-01-01, adopted: 2017-12-12
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO NR. I-549 PAKEITIMO ĮSTATYMO NR. XII-2512 1 IR 3 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

---

## Lietuvos Respublikos dėl COVID-19 (koronaviruso infekcijos) paskelbto karantino sukeltų pasekmių poveikio vartojimo sutarčių dėl renginių organizavimo paslaugų 
Citing article, whole:
1 straipsnis. Įstatymo paskirtis ir taikymas
1. Šis įstatymas reguliuoja vartojimo sutarčių dėl sporto, kultūros, pramogų ar kitų renginių (toliau – renginiai) organizavimo paslaugų teikimo vykdymą, kai tai tapo neįmanoma ar teikti tokias paslaugas tapo gerokai sunkiau dėl COVID-19 (koronaviruso infekcijos) Lietuvos Respublikos teritorijoje paskelbto karantino (toliau – karantinas) metu nustatytų asmens teisių ir laisvių draudimų ir (ar) ribojimų, įskaitant draudimą atvirose ir uždarose erdvėse organizuoti renginius ir susibūrimus (toliau – draudimai, dėl kurių organizuoti renginius tapo neįmanoma ar gerokai sunkiau).
>>> 2. Šis įstatymas taikomas vartojimo sutartims dėl renginių organizavimo paslaugų teikimo, sudarytoms iki 2020 m. kovo 15 d., vykdyti, kai renginio data yra:
1) karantino metu nustatytų draudimų, dėl kurių organizuoti renginius tapo neįmanoma ar gerokai sunkiau, laikotarpiu;
2) 3 mėnesių laikotarpiu nuo karantino metu nustatytų draudimų, dėl kurių organizuoti renginius tapo neįmanoma ar gerokai sunkiau, panaikinimo.
3. Šis įstatymas netaikomas vartojimo sutartims, sudarytoms dėl renginių organizavimo paslaugų, kurios yra nutrauktos Lietuvos Respublikos civiliniame kodekse ar paslaugų teikėjo patvirtintose paslaugų teikimo taisyklėse nustatyta tvarka, teikimo.

### x1ddb12ba628
Tool says: a time limit has passed.
Details: terminas 2020-03-15 ankstesnis už priėmimo datą 2020-04-30 | limit: 2020-03-15, adopted: 2020-04-30
Adopted / register number of the citing law: Lietuvos Respublikos dėl COVID-19 (koronaviruso infekcijos) paskelbto karantino sukeltų pasekmių poveikio vartojimo sutarčių dėl renginių organizavimo paslaugų teikimo vykdymui įstatymas

---

## Lietuvos Respublikos įstatymo "Dėl užsieniečių teisinės padėties" įgyvendinimo įstatymas
Citing article, whole:
>>> 2 straipsnis. Užsieniečių, apsigyvenusių Lietuvos Respublikoje iki 1993 m. liepos 1 d. ir šiuo metu faktiškai joje gyvenančių, teisė gauti leidimą nuolat gyventi Lietuvos Respublikoje
>>> 1. Užsieniečiams, kurie gyveno Lietuvos Respublikoje iki 1993 m. liepos 1 d. ir šiuo metu gyvena Lietuvos Respublikoje, tačiau neturi leidimo nuolat gyventi Lietuvos Respublikoje, išsaugoma teisė įgyti leidimą nuolat gyventi Lietuvos Respublikoje iki 2004 m. gruodžio 31 d., jeigu duomenys apie jų gyvenamąją vietą Lietuvos Respublikoje įrašyti gyvenamosios vietos apskaitos dokumentuose.
>>> 2. Užsieniečiai, kurie gyveno Lietuvos Respublikoje iki 1993 m. liepos 1 d. ir šiuo metu gyvena Lietuvos Respublikoje, tačiau duomenys apie jų gyvenamąją vietą Lietuvos Respublikoje nėra įrašyti gyvenamosios vietos apskaitos dokumentuose, privalo teismo tvarka nustatyti juridinį faktą apie gyvenimą Lietuvos Respublikoje iki nurodyto laikotarpio ir kad šiuo metu gyvena Lietuvos Respublikos teritorijoje. Teisme užsienietis privalo įrodyti, kad jis:
1) turi teisėtą pragyvenimo šaltinį Lietuvos Respublikoje ir
2) moka pajamų ir kitus Lietuvos Respublikos įstatymų ir kitų teisės aktų nustatytus mokesčius ar įmokas, ir
3) turi gyvenamąją patalpą Lietuvos Respublikoje.

### xabf53938c2f
Tool says: a time limit has passed.
Details: terminas 1993-07-01 ankstesnis už priėmimo datą 2004-04-29 | limit: 1993-07-01, adopted: 2004-04-29
Adopted / register number of the citing law: Lietuvos Respublikos įstatymo "Dėl užsieniečių teisinės padėties" įgyvendinimo įstatymas

### x56e69a6593d
Tool says: a time limit has passed.
Details: terminas 1993-07-01 ankstesnis už priėmimo datą 2004-04-29 | limit: 1993-07-01, adopted: 2004-04-29
Adopted / register number of the citing law: Lietuvos Respublikos įstatymo "Dėl užsieniečių teisinės padėties" įgyvendinimo įstatymas

### xbd47626ef49
Tool says: a time limit has passed.
Details: terminas 1993-07-01 ankstesnis už priėmimo datą 2004-04-29 | limit: 1993-07-01, adopted: 2004-04-29
Adopted / register number of the citing law: Lietuvos Respublikos įstatymo "Dėl užsieniečių teisinės padėties" įgyvendinimo įstatymas

---

## Lietuvos Respublikos radiacinės saugos įstatymas
Citing article, whole:
26 straipsnis. Radiacinės ir fizinės saugos mokymas ir instruktavimas
1. Radiacinės saugos turi būti mokomi:
1) asmenys, atsakingi už radiacinę saugą, ir asmenys, atsakingi už fizinę saugą;
2) darbuotojai, išskyrus branduolinės energetikos srities veiklos su jonizuojančiosios spinduliuotės šaltiniais vykdytojų darbuotojus;
3) branduolinės energetikos srities veiklos su jonizuojančiosios spinduliuotės šaltiniais vykdytojų darbuotojai;
4) avarijų valdymo srityje dirbantys valstybės ir savivaldybių institucijų ir įstaigų valstybės tarnautojai ir darbuotojai, dirbantys pagal darbo sutartis;
5) veiklos vykdytojo paskirti avariją likviduojantys darbuotojai, išskyrus darbuotojus, nurodytus šios dalies 1, 2 ir 3 punktuose;
6) civilinės saugos sistemos pajėgų (priešgaisrinių gelbėjimo pajėgų, policijos pajėgų, greitosios medicinos pagalbos įstaigų) pareigūnai ir darbuotojai, dirbantys pagal darbo sutartis, kurie pirmieji reaguoja įvykus avarijai, taip pat pareigūnai, darbuotojai, dirbantys pagal darbo sutartis, įmonių, įstaigų, organizacijų vadovai ar jų įgalioti asmenys ir kiti asmenys, kurių darbas susijęs su paliktųjų radioaktyviųjų šaltinių ir radioaktyviosiomis medžiagomis užterštų objektų aptikimu.
2. Fizinės saugos turi būti mokomi darbuotojai, dirbantys su I, II, III pavojingumo kategorijų radioaktyviaisiais šaltiniais, ir asmenys, atsakingi už fizinę saugą, išskyrus darbuotojus ir asmenis, atsakingus už fizinę saugą, dirbančius pas veiklos vykdytojus, vykdančius branduolinės energetikos srities veiklą su jonizuojančiosios spinduliuotės šaltiniais.
3. Darbdaviai privalo savo lėšomis organizuoti šio straipsnio 1 dalies 1, 2, 3, 5 ir 6 punktuose nurodytų asmenų radiacinės saugos mokymą bei šio straipsnio 2 dalyje nurodytų asmenų fizinės saugos mokymą. Šio straipsnio 1 dalies 1 punkte nurodytų asmenų (išskyrus asmenis, dirbančius pas veiklos vykdytojus, vykdančius branduolinės energetikos srities veiklą su jonizuojančiosios spinduliuotės šaltiniais), šio straipsnio 1 dalies 2, 5 ir 6 punktuose nurodytų asmenų radiacinės saugos mokymas ir šio straipsnio 2 dalyje nurodytų asmenų fizinės saugos mokymas vykdomas sveikatos apsaugos ministro nustatyta tvarka. Šio straipsnio 1 dalies 1 punkte nurodytų asmenų, dirbančių pas veiklos vykdytojus, vykdančius branduolinės energetikos srities veiklą su jonizuojančiosios spinduliuotės šaltiniais, ir šio straipsnio 1 dalies 3 punkte nurodytų asmenų radiacinės saugos mokymas vykdomas Valstybinės atominės energetikos saugos inspekcijos nustatyta tvarka. Šio straipsnio 1 dalies 4 punkte nurodytų asmenų radiacinės saugos mokymas vykdomas Vyriausybės nustatyta tvarka.
4. Darbdaviai privalo užtikrinti, kad šio straipsnio 1 dalies 1 punkte nurodyti asmenys (išskyrus asmenis, dirbančius pas veiklos vykdytojus, vykdančius branduolinės energetikos srities veiklą su jonizuojančiosios spinduliuotės šaltiniais) ir šio straipsnio 1 dalies 2, 5 ir 6 punktuose nurodyti asmenys būtų instruktuoti radiacinės saugos klausimais, o darbuotojai, dirbantys su I, II, III ir IV pavojingumo kategorijų radioaktyviaisiais šaltiniais, ir asmenys, atsakingi už fizinę saugą, išskyrus darbuotojus ir asmenis, atsakingus už fizinę saugą, dirbančius pas veiklos vykdytojus, vykdančius branduolinės energetikos srities veiklą su jonizuojančiosios spinduliuotės šaltiniais, būtų instruktuoti fizinės saugos klausimais sveikatos apsaugos ministro nustatyta tvarka. Darbdaviai privalo užtikrinti, kad šio straipsnio 1 dalies 1 punkte nurodyti asmenys, dirbantys pas veiklos vykdytojus, vykdančius branduolinės energetikos srities veiklą su jonizuojančiosios spinduliuotės šaltiniais, ir šio straipsnio 1 dalies 3 punkte nurodyti asmenys būtų instruktuoti radiacinės ir fizinės saugos klausimais Valstybinės atominės energetikos saugos inspekcijos nustatyta tvarka.
5. Darbdaviams draudžiama pavesti dirbti asmenims, nurodytiems šio straipsnio 1 dalies 1, 2, 3, 5 ir 6 punktuose, kurie nėra išklausę radiacinės saugos mokymo ir neinstruktuoti radiacinės saugos klausimais. Taip pat darbdaviams draudžiama pavesti dirbti asmenims, nurodytiems šio straipsnio 2 dalyje, kurie nėra išklausę fizinės saugos mokymo ir neinstruktuoti fizinės saugos klausimais.
6. Asmenys, vykdantys radiacinės ir (ar) fizinės saugos mokymą, privalo užtikrinti, kad:
1) šio straipsnio 1 dalies 1, 2, 3, 5 ir 6 punktuose nurodyti asmenys radiacinės saugos būtų mokomi tik fizinių asmenų, turinčių galiojantį asmens, turinčio teisę mokyti radiacinės saugos, atestavimo pažymėjimą (toliau – radiacinės saugos atestavimo pažymėjimas), arba kitos valstybės narės kompetentingos institucijos išduotą dokumentą, įrodantį, kad jie turi teisę mokyti radiacinės saugos šio straipsnio 1 dalies 1, 2, 3, 5 ir 6 punktuose nurodytus asmenis pagal galiojančias radiacinės saugos mokymo programas;
2) šio straipsnio 2 dalyje nurodyti asmenys fizinės saugos būtų mokomi tik fizinių asmenų, turinčių galiojantį asmens, turinčio teisę mokyti fizinės saugos, atestavimo pažymėjimą (toliau – fizinės saugos atestavimo pažymėjimas) arba kitos valstybės narės kompetentingos institucijos išduotą dokumentą, įrodantį, kad jie turi teisę mokyti fizinės saugos šio straipsnio 2 dalyje nurodytus asmenis pagal galiojančias fizinės saugos mokymo programas.
7. Radiacinės saugos centras prižiūri, kaip laikomasi šio straipsnio 1 dalies 1 punkte nurodytų asmenų (išskyrus asmenis, dirbančius pas veiklos vykdytojus, vykdančius branduolinės energetikos srities veiklą su jonizuojančiosios spinduliuotės šaltiniais) ir šio straipsnio 1 dalies 2, 5 ir 6 punktuose nurodytų asmenų bei šio straipsnio 2 dalyje nurodytų asmenų radiacinės ir fizinės saugos mokymo ir instruktavimo reikalavimų. Valstybinė atominės energetikos saugos inspekcija prižiūri, kaip laikomasi šio straipsnio 1 dalies 1 punkte nurodytų asmenų, dirbančių pas veiklos vykdytojus, vykdančius branduolinės energetikos srities veiklą su jonizuojančiosios spinduliuotės šaltiniais, ir šio straipsnio 1 dalies 3 punkte nurodytų asmenų radiacinės saugos mokymo ir instruktavimo bei fizinės saugos instruktavimo reikalavimų.
8. Radiacinės saugos centras ar Valstybinė atominės energetikos saugos inspekcija, vykdydami asmenų, vykdančių radiacinės ir (ar) fizinės saugos mokymą, priežiūrą, teikia šiems asmenims privalomus vykdyti nurodymus pašalinti nustatytus teisės aktų, reglamentuojančių radiacinės ir (ar) fizinės saugos mokymą, pažeidimus.
>>> 9. Fizinių asmenų, kurie pagal įgytą profesiją turės su radiacine sauga susijusių pareigų, mokymo programų, taip pat kitų priemonių (mokymo metodikų, mokomosios literatūros, lektorių kvalifikacijos pripažinimo), skirtų radiacinės saugos mokymui įgyvendinti, rengimą bei įgyvendinimą turi koordinuoti ir organizuoti Lietuvos Respublikos švietimo ir mokslo ministerija. Švietimo ir mokslo ministerija, rengdama medicinos, odontologijos ir medicinos technologijos studijų krypčių aprašus, turi konsultuotis su Sveikatos apsaugos ministerija dėl radiacinės saugos mokymo.
XI SKYRIUS
ASMENŲ ATESTAVIMAS IR PRIPAŽINIMAS

### 85f314f25cd9
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos švietimo ir mokslo ministerija“, kuri paskutinį teisės aktą registre priėmė 2018-12-27
Register: „Lietuvos Respublikos švietimo ir mokslo ministerija“ adopted 5483 acts, the first 1994-08-26, the last 2018-12-27.
Adopted / register number of the citing law: Lietuvos Respublikos radiacinės saugos įstatymas

---

## Lietuvos Respublikos informacinės visuomenės paslaugų įstatymas
Citing article, whole:
25 straipsnis. Kitų kompetentingų institucijų teisės ir pareigos
1. Valstybinė duomenų apsaugos inspekcija turi šio įstatymo 24 straipsnio 2–4 dalyse ir 5 dalies 1–3 ir 6 punktuose nustatytus vykdymo užtikrinimo įgaliojimus dėl Reglamento (ES) 2022/2065 26 straipsnio 1 dalies d punkto ir 3 dalies, 27 straipsnio, 28 straipsnio 2 ir 3 dalių įgyvendinimo. Valstybinei duomenų apsaugos inspekcijai nėra taikomos šio įstatymo IX ir X skyriaus nuostatos, išskyrus šio įstatymo 29 straipsnio 3 dalį, 31 straipsnį, 34 straipsnio 1 dalį, 38 straipsnį. Valstybinės duomenų apsaugos inspekcijos skundų nagrinėjimo ir tyrimų vykdymo tvarką nustato Asmens duomenų teisinės apsaugos įstatymas.
2. Valstybinė vartotojų teisių apsaugos tarnyba turi šio įstatymo 24 straipsnio 2–4 dalyse ir 5 dalies 1, 3 ir 6 punktuose nustatytus vykdymo užtikrinimo įgaliojimus dėl Reglamento (ES) 2022/2065 25 straipsnio (kai paslaugos gavėjai yra fiziniai asmenys), 26 straipsnio 1 dalies a–c punktų ir 2 dalies, 30–32 straipsnių įgyvendinimo.
>>> 3. Žurnalistų etikos inspektoriaus tarnyba turi šio įstatymo 24 straipsnio 2–4 dalyse ir 5 dalies 1, 3 ir 6 punktuose nustatytus vykdymo užtikrinimo įgaliojimus dėl Reglamento (ES) 2022/2065 14 straipsnio 3 dalies, 28 straipsnio 1 dalies.

### a64f95117772
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Žurnalistų etikos inspektorius“, kuri paskutinį teisės aktą registre priėmė 2013-12-18
Register: „Žurnalistų etikos inspektorius“ adopted 169 acts, the first 2001-03-07, the last 2013-12-18.
Adopted / register number of the citing law: Lietuvos Respublikos informacinės visuomenės paslaugų įstatymas

---

## Lietuvos Respublikos akcizų įstatymas
Citing article, whole:


### 664a203615c9
Tool says: a number is skipped.
Details: 
Adopted / register number of the citing law: Lietuvos Respublikos akcizų įstatymas

---

## Lietuvos Respublikos reglamentuojamų profesinių kvalifikacijų pripažinimo įstatymas
Citing article, whole:
51 straipsnis. Profesinės kvalifikacijos pripažinimo procedūra
1. Lietuvos Respublikos kompetentinga institucija patvirtina paraiškos gavimą per vieną mėnesį nuo jos gavimo dienos ir praneša asmeniui apie bet kokį trūkstamą dokumentą.
2. Lietuvos Respublikos kompetentinga institucija turi priimti tinkamai pagrįstą sprendimą kuo greičiau ir ne vėliau kaip per tris mėnesius nuo dienos, kurią buvo pateiktas visas asmens dokumentų rinkinys. Šio įstatymo III dalies I ir II skyriuose nurodytais atvejais šis terminas gali būti pratęstas ne ilgiau nei vieną mėnesį.
>>> 3. Sprendimas dėl asmens profesinės kvalifikacijos pripažinimo arba jo nebuvimas gali būti skundžiami Apeliacinei komisijai arba administraciniam teismui Administracinių bylų teisenos įstatymo nustatyta tvarka.

### c9d1d52acdb1
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Apeliacinė komisija“, kuri paskutinį teisės aktą registre priėmė 2009-08-04
Register: „Apeliacinė komisija“ adopted 18 acts, the first 2005-08-30, the last 2009-08-04.
Adopted / register number of the citing law: Lietuvos Respublikos reglamentuojamų profesinių kvalifikacijų pripažinimo įstatymas

---

## Lietuvos Respublikos aplinkos apsaugos įstatymas
Citing article, whole:
91 straipsnis. Juridinių asmenų atsakomybė už pavojingųjų atliekų išmetimą į aplinką
¶1 Pavojingųjų atliekų išmetimas į aplinką, kai išmestas mažesnis kaip 0,1 kubinio metro pavojingųjų atliekų kiekis, užtraukia baudą nuo aštuonių šimtų penkiasdešimt iki vieno tūkstančio keturių šimtų eurų.
¶2 Pavojingųjų atliekų išmetimas į aplinką, kai išmestas 0,1 kubinio metro ir didesnis, bet mažesnis kaip 1 kubinio metro pavojingųjų atliekų kiekis, užtraukia baudą nuo vieno tūkstančio keturių šimtų iki trijų tūkstančių eurų.
¶3 Pavojingųjų atliekų išmetimas į aplinką, kai išmestas 1 kubinio metro ir didesnis, bet mažesnis kaip 5 kubinių metrų pavojingųjų atliekų kiekis, užtraukia baudą nuo penkių tūkstančių iki aštuonių tūkstančių eurų.
¶4 Pavojingųjų atliekų išmetimas į aplinką, kai išmestas 5 kubinių metrų ir didesnis, bet mažesnis kaip 7 kubinių metrų pavojingųjų atliekų kiekis, užtraukia baudą nuo dvidešimt dviejų tūkstančių iki trisdešimt devynių tūkstančių eurų.
5. Neteko galios nuo 2024-01-01
¶5 Pavojingųjų atliekų išmetimas į aplinką, padarytas pakartotinai, kai išmestas mažesnis kaip 0,1 kubinio metro pavojingųjų atliekų kiekis, užtraukia baudą nuo vieno tūkstančio keturių šimtų iki trijų tūkstančių eurų.
¶6 Pavojingųjų atliekų išmetimas į aplinką, padarytas pakartotinai, kai išmestas 0,1 kubinio metro ir didesnis, bet mažesnis kaip 1 kubinio metro pavojingųjų atliekų kiekis, užtraukia baudą nuo trijų tūkstančių iki šešių tūkstančių eurų.
¶7 Pavojingųjų atliekų išmetimas į aplinką, padarytas pakartotinai, kai išmestas 1 kubinio metro ir didesnis, bet mažesnis kaip 5 kubinių metrų pavojingųjų atliekų kiekis, užtraukia baudą nuo šešių tūkstančių iki keturiolikos tūkstančių eurų.
¶8 Pavojingųjų atliekų išmetimas į aplinką, padarytas pakartotinai, kai išmestas 5 kubinių metrų ir didesnis, bet mažesnis kaip 7 kubinių metrų pavojingųjų atliekų kiekis, užtraukia baudą nuo trisdešimt devynių tūkstančių iki aštuoniasdešimt keturių tūkstančių eurų.
10. Neteko galios nuo 2024-01-01
¶9 Už šio straipsnio antrojoje ir šeštojoje dalyse numatytus pažeidimus gali būti skiriamas transporto priemonės, iš kurios ar kuria pavojingos atliekos išmestos į aplinką, konfiskavimas. Už šio straipsnio trečiojoje, ketvirtojoje, septintojoje, aštuntojoje ir devintojoje dalyse numatytus pažeidimus privaloma skirti transporto priemonės, iš kurios ar kuria pavojingos atliekos išmestos į aplinką, konfiskavimą.
¶10 92^ straipsnis. Juridinių asmenų atsakomybė už nepagrįstą gaminių ir (ar) pakuočių atliekų sutvarkymą įrodančio dokumento išdavimą
¶11 Nepagrįstas gaminių ir (ar) pakuočių atliekų sutvarkymą įrodančio dokumento išdavimas, kai šiuo dokumentu patvirtinamas mažesnio kaip 0,5 tonos kiekio gaminių ir (ar) pakuočių atliekų sutvarkymas, užtraukia baudą nuo vieno tūkstančio keturių šimtų iki trijų tūkstančių eurų.
¶12 Nepagrįstas gaminių ir (ar) pakuočių atliekų sutvarkymą įrodančio dokumento išdavimas, kai šiuo dokumentu patvirtinamas 0,5 tonos ir didesnio, bet mažesnio kaip 5 tonų kiekio gaminių ar pakuočių atliekų sutvarkymas, užtraukia baudą nuo trijų tūkstančių iki šešių tūkstančių eurų.
¶13 Nepagrįstas gaminių ir (ar) pakuočių atliekų sutvarkymą įrodančio dokumento išdavimas, kai šiuo dokumentu patvirtinamas 5 tonų ir didesnio, bet mažesnio kaip 15 tonų kiekio gaminių ar pakuočių atliekų sutvarkymas, užtraukia baudą nuo šešių tūkstančių iki keturiolikos tūkstančių eurų.
¶14 Nepagrįstas gaminių ir (ar) pakuočių atliekų sutvarkymą įrodančio dokumento išdavimas, kai šiuo dokumentu patvirtinamas 15 tonų ir didesnio, bet mažesnio kaip 25 tonų kiekio gaminių ar pakuočių atliekų sutvarkymas, užtraukia baudą nuo keturiolikos tūkstančių iki trisdešimt tūkstančių eurų.
¶15 Nepagrįstas gaminių ir (ar) pakuočių atliekų sutvarkymą įrodančio dokumento išdavimas, kai šiuo dokumentu patvirtinamas 25 tonų ir didesnio kiekio gaminių ar pakuočių atliekų sutvarkymas, užtraukia baudą nuo trisdešimt tūkstančių iki penkiasdešimt penkių tūkstančių eurų.
¶16 Nepagrįstas gaminių ir (ar) pakuočių atliekų sutvarkymą įrodančio dokumento išdavimas, padarytas pakartotinai, kai šiuo dokumentu patvirtinamas mažesnio kaip 0,5 tonos kiekio gaminių ir (ar) pakuočių atliekų sutvarkymas, užtraukia baudą nuo dviejų tūkstančių iki penkių tūkstančių eurų.
¶17 Nepagrįstas gaminių ir (ar) pakuočių atliekų sutvarkymą įrodančio dokumento išdavimas, padarytas pakartotinai, kai šiuo dokumentu patvirtinamas 0,5 tonos ir didesnio, bet mažesnio kaip 5 tonų kiekio gaminių ar pakuočių atliekų sutvarkymas, užtraukia baudą nuo penkių tūkstančių iki aštuonių tūkstančių eurų.
¶18 Nepagrįstas gaminių ir (ar) pakuočių atliekų sutvarkymą įrodančio dokumento išdavimas, padarytas pakartotinai, kai šiuo dokumentu patvirtinamas 5 tonų ir didesnio, bet mažesnio kaip 15 tonų kiekio gaminių ar pakuočių atliekų sutvarkymas, užtraukia baudą nuo aštuonių tūkstančių iki dvidešimt tūkstančių eurų.
¶19 Nepagrįstas gaminių ir (ar) pakuočių atliekų sutvarkymą įrodančio dokumento išdavimas, padarytas pakartotinai, kai šiuo dokumentu patvirtinamas 15 tonų ir didesnio, bet mažesnio kaip 25 tonų kiekio gaminių ar pakuočių atliekų sutvarkymas, užtraukia baudą nuo dvidešimt tūkstančių iki keturiasdešimt tūkstančių eurų.
¶20 Nepagrįstas gaminių ir (ar) pakuočių atliekų sutvarkymą įrodančio dokumento išdavimas, padarytas pakartotinai, kai šiuo dokumentu patvirtinamas 25 tonų ir didesnio kiekio gaminių ar pakuočių atliekų sutvarkymas, užtraukia baudą nuo keturiasdešimt tūkstančių iki vieno šimto tūkstančių eurų.
¶21 93^ straipsnis. Juridinių asmenų atsakomybė už atliekų susidarymo ir (ar) tvarkymo apskaitos vykdymo, atliekų susidarymo ir (ar) tvarkymo apskaitos ataskaitų teikimo reikalavimų nevykdymą
¶22 Atliekų susidarymo ir (ar) tvarkymo apskaitos vykdymas nesilaikant teisės aktuose nustatytų reikalavimų po to, kai juridinis asmuo apie pažeidimą buvo įspėtas raštu, užtraukia baudą nuo vieno šimto penkiasdešimt iki trijų šimtų eurų.
¶23 Šio straipsnio 1 dalyje numatytas pažeidimas, padarytas pakartotinai, užtraukia baudą nuo trijų šimtų iki šešių šimtų eurų.
¶24 Akivaizdžiai neteisingų ar suklastotų duomenų atliekų susidarymo ir (ar) tvarkymo apskaitos dokumentuose ir (ar) atliekų susidarymo ir (ar) tvarkymo apskaitos ataskaitose pateikimas užtraukia baudą nuo dviejų šimtų penkiasdešimt iki šešių šimtų eurų.
¶25 Atliekų susidarymo ir (ar) tvarkymo apskaitos ataskaitų nepateikimas po to, kai raštu buvo įspėta apie šių dokumentų pateikimo terminus, užtraukia baudą nuo dviejų šimtų penkiasdešimt iki keturių šimtų penkiasdešimt eurų.
¶26 Atliekų susidarymo ir (ar) tvarkymo apskaitos nevykdymas užtraukia baudą nuo septynių šimtų iki vieno tūkstančio keturių šimtų eurų.

### 15d36357c4b2
Tool says: a number is skipped.
Details: 
Adopted / register number of the citing law: Lietuvos Respublikos aplinkos apsaugos įstatymas

---

## Lietuvos Respublikos Seimo statutas
Citing article, whole:
88 straipsnis. Seimo posėdžių sekretoriatas
>>> 1. Seimo posėdžių sekretoriatas yra Seimo kanceliarijos padalinys, kuris yra tiesiogiai pavaldus Seimo kancleriui ir atskaitingas Seimo Pirmininkui ir kurio uždavinys – padėti užtikrinti, kad Seimo ir Seimo seniūnų sueigos posėdžiai vyktų šio statuto ir kitų teisės aktų nustatyta tvarka, taip pat pagal kompetenciją užtikrinti sklandaus teisėkūros proceso Seimo posėdžiuose sąlygas.
>>> 2. Įgyvendindamas šio straipsnio 1 dalyje nustatytą uždavinį, Seimo posėdžių sekretoriatas:
1) pagal kompetenciją konsultuoja Seimo Pirmininką, jo pavaduotojus ir Seimo narius šio statuto klausimais ir padeda Seimo posėdžio pirmininkui užtikrinti, kad Seimo posėdis vyktų pagal šio statuto ir kitų teisės aktų reikalavimus;
2) rengia Seimo Pirmininko ir jo pavaduotojų sudaromų Seimo sesijos darbų programos, savaitės ir dienos Seimo posėdžių, Seniūnų sueigos posėdžių darbotvarkių projektus, taip pat rengia Seimo Pirmininkui ir jo pavaduotojams visų Seimo posėdžiuose svarstomų teisės aktų projektų medžiagą;
3) pagal kompetenciją Seimo Pirmininko ir (ar) jo pavaduotojų pavedimu rengia teisės aktų projektus;
4) rengia medžiagą dėl Seimo frakcijų proporcinio atstovavimo normų;
5) registruoja įstatymų ir kitų Seimo priimamų teisės aktų projektus ir jų lydimuosius dokumentus, taip pat pasiūlymus ir išvadas dėl šių teisės aktų projektų;
6) registruoja Seimo narių klausimus ir paklausimus, juos persiunčia atitinkamam pareigūnui;
7) prižiūri Seimo, Seimo Pirmininko ir Seimo valdybos prašomų Vyriausybės ar kitų institucijų išvadų dėl įstatymų projektų teikimo vykdymą;
8) skelbia visuomenei ir teikia Seimo nariams, Seimo komitetams, frakcijoms, Respublikos Prezidentui, Vyriausybei, Seimo kanceliarijos padaliniams informaciją apie posėdžius;
9) vykdo kitus Seimo Pirmininko, jo pavaduotojų ir Seimo kanclerio pavedimus;
10) atlieka kitas šiame statute, savo nuostatuose ir kituose teisės aktuose nustatytas funkcijas.
PENKIOLIKTASIS SKIRSNIS
SESIJOS DARBŲ PROGRAMA IR POSĖDŽIŲ DARBOTVARKĖ

### ae7c38c96578
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos Seimo posėdžių sekretoriatas“, kuri paskutinį teisės aktą registre priėmė 2012-06-15
Register: „Lietuvos Respublikos Seimo posėdžių sekretoriatas“ adopted 131 acts, the first 2008-05-28, the last 2012-06-15.
Adopted / register number of the citing law: Lietuvos Respublikos Seimo statutas

### 5505ddb88978
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos Seimo posėdžių sekretoriatas“, kuri paskutinį teisės aktą registre priėmė 2012-06-15
Register: „Lietuvos Respublikos Seimo posėdžių sekretoriatas“ adopted 131 acts, the first 2008-05-28, the last 2012-06-15.
Adopted / register number of the citing law: Lietuvos Respublikos Seimo statutas

---

## LIETUVOS RESPUBLIKOS SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO NR. I-549 2, 8, 17, 29, 33, 45 IR 49 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Citing article, whole:
3 straipsnis. 17 straipsnio pakeitimas
¶1 Pakeisti 17 straipsnį ir jį išdėstyti taip:
¶2 „17 straipsnis. Senatvės pensijos bendrosios dalies dydis
¶3 Senatvės pensijos bendrosios dalies dydis nustatomas pagal bazinės pensijos dydį, atsižvelgiant į asmens įgyto stažo ir būtinojo stažo santykį, ir apskaičiuojamas euro cento tikslumu pagal formulę β · B, kurioje:
>>> 1) β – asmens įgyto stažo ir būtinojo stažo, galiojančio teisės gauti senatvės pensiją atsiradimo metais, santykis (šio įstatymo 57 straipsnis), išreiškiamas keturių skaitmenų po kablelio tikslumu. Jeigu asmens įgyto stažo ir būtinojo stažo, galiojančio teisės gauti senatvės pensiją atsiradimo metais, santykis yra mažesnis už vienetą, laikoma, kad jis lygus vienetui. Jeigu teisė gauti senatvės pensiją atsirado iki 2017 m. gruodžio 31 d., β lygus asmens turimo stažo ir 30 metų santykiui, bet negali būti mažesnis už vienetą. Jeigu taikant Lietuvos Respublikos tarptautinių sutarčių nuostatas teisė į senatvės pensiją Lietuvoje nustatoma atsižvelgiant į kitoje valstybėje įgytą stažą, β lygus asmens turimo stažo, už kurį skiriama senatvės pensija Lietuvoje, ir minimaliojo stažo senatvės pensijai (šio įstatymo 16 straipsnio 1 dalis) santykiui;
2) B – tą mėnesį, už kurį mokama pensija, galiojantis bazinės pensijos dydis.“

### xdfab7ff1a95
Tool says: a time limit has passed.
Details: terminas 2017-12-31 ankstesnis už priėmimo datą 2021-11-23 | limit: 2017-12-31, adopted: 2021-11-23
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO NR. I-549 2, 8, 17, 29, 33, 45 IR 49 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

---

## LIETUVOS RESPUBLIKOS SAUGOMŲ TERITORIJŲ ĮSTATYMO NR. I-301 1, 2, 5, 7, 9, 13, 16, 18, 20, 23, 24^1, 25, 27, 29, 30, 31, 32 STRAIPSNIŲ IR PRIEDO PAKEITIMO IR ĮST
Citing article, long: the part in question whole, the rest shortened:
5 straipsnis. 9 straipsnio pakeitimas
Pakeisti 9 straipsnį ir jį išdėstyti taip:
„9 straipsnis. Veiklos draustiniuose reglamentavimas
1. Draustinių apsaugą ir tvarkymą nustato šis Įstatymas, Vyriausybės patvirtinti bendri gamtinių ir kompleksinių draustinių nuostatai, atskirų draustinių nuostatai, tvirt […]
2. Siekiant išsaugoti kraštovaizdį, gamtos ir nekilnojamąsias kultūros vertybes, gamtiniuose ir kompleksiniuose draustiniuose draudžiama:
1) naikinti ar žaloti reljefo formas;
2) pradėti durpių kasybą ir kitų naudingųjų iškasenų naudojimą (gavybą), vykdyti naudingųjų iškasenų naudojimui (gavybai) skirtus tiesioginius žemės gelmių geologinius ty […]
3) rengti naujus naudingųjų iškasenų karjerus ir šachtas, taip pat naujus gręžinius naftos ir dujų žvalgybai bei gavybai, įrengti sąvartynus;
4) tiesti naujus antžeminius tranzitinius inžinerinius tinklus, išskyrus tinklus, tiesiamus įgyvendinant ypatingos valstybinės svarbos projektus arba tiesiamus esamų keli […]
5) rinkti, perkelti į kitą vietą už sklypo ribų, sprogdinti, pjaustyti ar kitaip naikinti didesnius kaip 0,5 kubinio metro natūraliai juose esančius akmenis, riedulynuose […]
6) tvenkti ir reguliuoti upes, keisti, gilinti jų vagas, keisti upių ir ežerų krantų liniją, natūralų upių nuotėkį ir natūralų ežerų vandens lygį, išskyrus atvejus, kai r […]
7) įrengti naujus su draustinio paskirtimi nesusijusius vandens telkinius potvynių užliejamose teritorijose, o potvynių neužliejamose teritorijose viename žemės sklype įr […]
8) sausinti naujus nemelioruotus žemės plotus, keisti pelkes, kitas šlapynes, smėlynus į kitas žemės naudmenas, rekultivuoti eksploatuotus durpynus į kitas, negu pelkė, ž […]
9) sodinti želdinius, užstojančius istorinę, kultūrinę ir estetinę vertę turinčias panoramas;
10) auginti ir dauginti genetiškai modifikuotus organizmus, augalus ir jų sėklas;
11) naudoti saugomų rūšių individus neturint teisės aktuose nustatyto leidimo ar juos tyčia naikinti arba trikdyti tokiomis formomis, kurios gali sutrukdyti užtikrinti sa […]
12) įrengti saulės šviesos energijos elektrines, išskyrus atvejus, numatytus šio Įstatymo 9 straipsnio 3 dalyje, išorinę reklamą, kuri nesuderinta su priskirta saugomų te […]
3. Statybų gamtiniuose ir kompleksiniuose draustiniuose reglamentavimas:
1) leidžiama statyti naujus statinius, susijusius su draustinio steigimo tikslais, ir kitus statinius, būtinus vykdant veiklą, kuriai taikomos išimtys pagal šio straipsni […]
2) leidžiama statyti naujus statinius draustinių tvarkymo planuose ir (ar) savivaldybių ar jų dalių bendruosiuose planuose numatytose vietose, taip pat rekonstruoti esamu […]
3) leidžiama statyti naujus sodybos pastatus ir inžinerinius statinius sodybose. Sodyboje gali būti tik vienas gyvenamosios paskirties pastatas (namas), kuris gali būti v […]
4) leidžiama atkurti kultūros paveldo objektus pagal Nekilnojamojo kultūros paveldo apsaugos įstatymą;
5) leidžiama atstatyti identiškus buvusių sodybų pastatus ir jų inžinerinius statinius pirminėse jų stovėjimo vietose pagal išlikusius archyvinius dokumentus: vietovės pl […]
6) leidžiama naujus sodybos pastatus ir inžinerinius statinius statyti buvusios sodybos vietoje, atsižvelgiant į etnografinių regionų architektūros reikalavimus. Jei neįm […]
>>> 7) draudžiama statyti naujus pastatus statesniuose kaip 15 laipsnių natūraliuose šlaituose, taip pat arčiau kaip 50 metrų nuo šių šlaitų viršutinės ir apatinės briaunos, išskyrus atvejus, nurodytus šios dalies 4 ir 5 punktuose, arba kai naujų pastatų statybos vieta yra įsiterpusi tarp sodybų, kurių pastatai mažesniais atstumais yra pastatyti iki 1993 m. lapkričio 24 d., tais atvejais, kai atkuriama sunykusi urbanistinė struktūra. Statesniuose kaip 15 laipsnių natūraliuose šlaituose, taip pat arčiau kaip 50 metrų nuo šių šlaitų viršutinės ir apatinės briaunos draudžiama didinti esamų pastatų tūrius, išskyrus atvejus, kai pastatai rekonstruojami taikant etnografiniam regionui būdingus tūrius, formas, įrengiant šlaitinius stogus, kai statomi nauji gyvenamosios paskirties pastato (namo) priklausiniai, sukuriant būdingą sodybos planinę struktūrą, arba kai draustinio tvarkymo plane numatyta galimybė padidinti pastatų tūrius;
8) buvusios sodybos atstatymo teisė šioje dalyje nustatyta tvarka įgyvendinama taip, kad vietoj vienos buvusios sodybos gali būti atstatoma tik viena sodyba. Sprendimų dė […]
9) leidžiama statyti naujus statinius ir įrenginius, rekonstruoti esamus statinius, siekiant užtikrinti valstybės sienos apsaugą;
10) draudžiama statyti naujus ūkinės veiklos objektus su įrenginiais, kuriems reikalingi taršos integruotos prevencijos ir kontrolės leidimai arba taršos leidimai (išskyr […]
11) leidžiama įrengti saulės šviesos energijos elektrines, saulės šilumos energijos kolektorius tik ant pastatų stogų ir (ar) pastatų fasadų, kurie nėra matomi nuo gamtos […]
4. Kultūriniuose draustiniuose draudžiama:
1) naikinti ar žaloti kultūros paveldo vertybes, naikinti jų autentiškumą;
2) iš esmės pakeisti kultūros paveldo aplinką, mažinant kultūros paveldo objektų vertę.
5. Šioje dalyje nurodytą veiklą vykdyti draustinyje leidžiama, jeigu, atlikus vertinimą Planuojamos ūkinės veiklos poveikio aplinkai vertinimo įstatymo nustatyta tvarka a […]
1) tiesioginis žemės gelmių geologinis tyrimas tik bendro gelmių pažinimo, kartografavimo ar stebėsenos (monitoringo) tikslais;
2) vienos ne aukštesnės kaip 25 metrai (matuojant iki aukščiausio konstrukcijų taško) vėjo elektrinės sodyboje ar prie ūkinių pastatų statyba;
3) upių ir ežerų krantų, natūralaus upių nuotėkio ar natūralaus ežerų vandens lygio keitimas, kuris galimas tik neįrengiant užtvankų ir tik įgyvendinant stichinių nelaimi […]
4) miško plotų, nenumatytų savivaldybių teritorijų miškų išdėstymo žemėtvarkos schemose, ir didesnių kaip vieno hektaro ploto sodų ar plantacinių želdinių įveisimas.
6. Draustiniuose skatinama veikla, išsauganti, palaikanti ir išryškinanti kraštovaizdį, gamtos ir nekilnojamąsias kultūros vertybes, atkurianti tradicinius gamtinės ar ku […]
7. Valstybiniams ir savivaldybių draustiniams, taip pat valstybiniuose parkuose ir biosferos stebėsenos (monitoringo) teritorijose esantiems draustiniams taikomas šiame s […]

### x422a2d7c77b
Tool says: a time limit has passed.
Details: terminas 1993-11-24 ankstesnis už priėmimo datą 2016-10-18 | limit: 1993-11-24, adopted: 2016-10-18
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS SAUGOMŲ TERITORIJŲ ĮSTATYMO NR. I-301 1, 2, 5, 7, 9, 13, 16, 18, 20, 23, 24^1, 25, 27, 29, 30, 31, 32 STRAIPSNIŲ IR PRIEDO PAKEITIMO IR ĮSTATYMO PAPILDYMO 32^1 STRAIPSNIU ĮSTATYMA
