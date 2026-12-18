# Protokolas: formalių nuorodų klaidų paieška galiojančiuose Lietuvos įstatymuose

**Versija 1.0-R1 (be teisininko), užšaldyta 2026-12-13 (`FREEZE.json`). Pirmas ratas daromas be teisininko (projekto vadovo sprendimas, 2026-12-13);
teisininkas – antrame rate, jei jo prireiks. Todėl nė vienas šio rato radinys nėra teisinė išvada.**
1–10 skyriai – formalios nuorodų klaidos; 11–12 skyriai – gilesnės klasės ir tikrinimas kortelėmis, išbandyti bandomajame etape ir visoje derinimo dalyje.
Po užšaldymo šis failas nebekeičiamas; vėlesni nukrypimai rašomi tik į žurnalą.
Apibrėžtys ir pavyzdžiai paimti iš oficialių e-tar.lt tekstų derinimo dalyje (351 įstatymas).
Kiekvienas pavyzdys – mašinos išvada apie oficialų tekstą, ne teisininko vertinimas.
Kaip prie šios versijos prieita – [docs/LOG.md](docs/LOG.md).

## 1. Klausimas ir ko neteigiame

**Klausimas.** Kiek galiojančių Lietuvos įstatymų suvestinėse redakcijose yra nuorodų į struktūrinius
vienetus (straipsnius, dalis, punktus), kurie neteko galios arba kurių nėra, ir kaip tokios nuorodos atsiranda?

**Neteigiame**, kad tokia nuoroda daro normą negaliojančią ar kad ji keičia kieno nors teises. Vertinama tik
teisės technika: ar tekstas atitinka aiškumo ir sistemiškumo reikalavimus (10 skyrius).

**Tikriname suvestinę redakciją**, kurią skelbia Teisės aktų registras. Ji yra oficialus informacinis tekstas,
bet rengiamas registro tvarkytojo. Todėl kiekvienam radiniui skiriama, ar trūkumas kyla iš Seimo priimto teksto,
ar tik iš suvestinės redakcijos (9 skyriaus 6 klausimas).

## 2. Sąvokos

| Sąvoka | Kaip ją supranta įrankis |
|---|---|
| Struktūrinis vienetas | Straipsnis, straipsnio dalis, punktas. Numeris gali turėti viršutinį indeksą (5¹ rašoma `5^1`) |
| Netekęs galios vienetas | Vienetas, kurio vietoje suvestinėje redakcijoje stovi žyma „Neteko galios [nuo data]“, arba vienetas skirsnyje, kuris pažymėtas netekusiu galios |
| Nesamas vienetas | Vieneto su tokiu numeriu nurodytame straipsnyje (dalyje) nėra ir žymos apie galios netekimą nėra |
| Nuoroda | Grandinė „N straipsnio M dalies K punkte“ su sąrašais („1, 3 ir 5“) ar intervalais („90–94“) |
| Rodiklis | Kas pasako, kurio akto vienetas turimas omenyje: „šio įstatymo“, „šio straipsnio“, „šios dalies“, įstatymo pavadinimas kilmininku |
| Cituojantis tekstas | Galiojanti dalis ar punktas, kuriame parašyta nuoroda |
| Redakcijų istorija | Visos e-tar skelbiamos to įstatymo suvestinės redakcijos, įskaitant jau paskelbtas būsimas |

## 3. Šaltiniai ir imtis

- **Tekstas:** tik e-tar.lt oficialus HTML (aktuali suvestinė redakcija; jei jos nėra – originalus tekstas).
  Atvirų duomenų plokščias tekstas netinka: jame dingsta viršutiniai indeksai.
- **Sąrašas:** Teisės aktų registro atviri duomenys (CC BY 4.0). Galiojantys įstatymai, konstituciniai
  įstatymai, kodeksai, statutai, Konstitucija; be keičiančių, ratifikavimo, įgyvendinimo ir panašių aktų: **908**.
- **Padalijimas:** SHA-256(dokumento id) mod 3; `dev` 351 (iš jų 62 priverstinai, nes matyti žvalgyboje),
  `test` 557. Testo dalies radinių nežiūrime iki užšaldymo.
- **Nuorodoms į kitus įstatymus** naudojama 1 336 įstatymų lygio aktų pavadinimų rodyklė (ir negaliojančių).

## 4. Radinių klasės

| Klasė | Kas tai | Gali būti „tvirtas“? |
|---|---|---|
| A1 | Nuoroda į to paties įstatymo vienetą, kuris neteko galios | taip |
| A2 | Nuoroda į to paties įstatymo vienetą, kurio nėra | taip |
| C1 | Nuoroda į kito galiojančio įstatymo vienetą, kuris neteko galios | taip |
| C2 | Nuoroda į kito galiojančio įstatymo vienetą, kurio nėra | taip |
| B | Nuoroda į įstatymą, kuris pats nebegalioja | ne – tik kandidatas |
| D | Nuoroda parašyta anksčiau, nei priimtas aktas, dabar turintis tą pavadinimą (senasis kodeksas) | ne – tik kandidatas, sprendžia teisininkas |
| G1 | Tas pats straipsnio, dalies ar punkto numeris išspausdintas du kartus | ne – tik kandidatas |
| G2 | Skylė numeracijoje be jokios žymos | ne – tik informacija |
| E1 | Neįmanoma kalendorinė data | taip |
| E2 | Tas pats žodis du kartus iš eilės | ne – tik informacija (žr. žemiau) |

### A1 – tikslas neteko galios (tas pats įstatymas)

**Yra radinys.** Administracinių bylų teisenos įstatymo 45 str. 7 d.: „…turi ir šio straipsnio 4 dalyje nurodyti
asmenys, spręsdami nušalinimo klausimą“ – 45 str. 4 d. neteko galios nuo 2024-01-01; nuoroda tekste buvo ir
anksčiau (nutrūko vėliau).
Kredito unijų įstatymo 78 str. 10 d. → 53 str.: straipsnis neteko galios nuo 2023-01-01, o nuoroda pirmą kartą
matoma redakcijoje nuo 2024-01-01 (parašyta jau į tuščią vietą).
Bankų įstatymo 70 str. 6 d. → „šio Įstatymo 88 straipsnio 1 dalyje“: visas tryliktasis skirsnis (88–94 str.)
neteko galios nuo 2015-12-03.

**Nėra radinys.** Atsinaujinančių išteklių energetikos įstatymo 67 str.: „Šio įstatymo 3, 16, 17, … 36, 39 …
straipsniai įsigalioja 2011 m. …“ – įsigaliojimo nuostata tik konstatuoja praeities faktą, nors 36 ir 39 str.
vėliau neteko galios. Politinių organizacijų įstatymo 38 str.: „netenka galios šio įstatymo 8 straipsnio
9 dalis“ – pati nuostata ir panaikina tikslą.

### A2 – tikslo nėra (tas pats įstatymas)

**Yra radinys.** Priešgaisrinės saugos įstatymo 18 str. 1 d.: „…išskyrus šio straipsnio 6, 7 ir 8 dalyse
nustatytus atvejus“ – straipsnis turi 7 dalis; 8 dalies nebuvo nė vienoje ankstesnėje redakcijoje.
Bankų įstatymo 24 str. 4 d. → „šio Įstatymo 72 straipsnio 11 dalyje“: 72 str. dabar turi 1–7, 4¹, 4² dalis;
11 dalis buvo iki 2018-06-15 ir dingo be žymos.
Finansinių priemonių rinkų įstatymo 102 str. 10¹ d. 3 p.: „šio įstatymo 152 straipsnyje nurodytą priežiūrinį
tikrinimą ir vertinimą“ – įstatymas baigiasi 114 straipsniu; 15² straipsnio antraštė „Priežiūrinis tikrinimas
ir vertinimas“. Tikėtina priežastis – pamestas viršutinis indeksas (žymima atskirai, `hint_lost_superscript`).

**Nėra radinys.** Akcizų įstatymo 19 str.: įrankis iš pradžių teigė, kad 2–7 dalių nėra, nes puslapyje jos
įdėtos į 1 dalies bloką. Tai buvo nuskaitymo klaida. Dabar: jei eilutė „N.“ ar „N)“ straipsnio tekste yra,
radinys negali būti tvirtas. Pridėtinės vertės mokesčio įstatymo 126 str.: „Šio Įstatymo 19 straipsnio 3 dalies
4, 6 ir 7 punktai įsigalioja nuo 2003 m. …“ – įsigaliojimo nuostata.

### C1 / C2 – tas pats, kai nurodomas kitas įstatymas

**Yra radinys (C2).** Lietuvos banko įstatymo 8 str. 3 d.: „…atlyginimas pagal Lietuvos Respublikos viešojo
administravimo įstatymo 15 straipsnio 5 dalį negali būti nustatomas“ – Viešojo administravimo įstatymas nuo
2020-11-01 išdėstytas nauja redakcija; 15 str. dabar turi 4 dalis ir kalba apie administracinio sprendimo klaidų
ištaisymą. Aplinkos apsaugos įstatymo 32 str. 5 d. → Saugomų teritorijų įstatymo 24¹ str. 10 ir 11 dalys:
tokio straipsnio nebėra nuo 2024-07-01.

**Reikia atsargumo.** Pensijų kaupimo įstatymo 21 str. 6 d. → Papildomo savanoriško pensijų kaupimo įstatymo
7¹ straipsnis: šiandien jo nėra, bet jis atsiranda redakcijoje nuo 2028-01-01. Istorijos išvada
`not_yet_in_force` – atskira grupė, ne paprasta klaida (9 skyriaus 4 klausimas).

### B – nuoroda į nebegaliojantį įstatymą

**Kandidatas.** Reglamentuojamų profesinių kvalifikacijų pripažinimo įstatymo 65 str. 4 d. → Elektroninio parašo
įstatymo 2 str. 5 d.; tas įstatymas negalioja nuo 2018-05-09.
**Nėra radinys.** Krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo 79 str. – panaikinamų įstatymų
sąrašas; juose minimi įstatymai ir turi būti negaliojantys.

### D – tekstas senesnis už aktą, kuris dabar turi tą pavadinimą

2002 m. amnestijos įstatymas: „tyčinį nužudymą (Baudžiamojo kodekso 104 straipsnis)“. Tekstas priimtas prieš
dabartinį Baudžiamąjį kodeksą, taigi nurodo senąjį. Pagal dabartinį kodeksą tokios nuorodos tikrinti negalima;
ar tai apskritai trūkumas – teisininko klausimas (9 skyriaus 2 klausimas). Kodeksų datos, kuriomis remiamasi:

| Kodeksas | Įsigaliojo |
|---|---|
| Civilinis kodeksas | 2001-07-01 |
| Civilinio proceso kodeksas | 2003-01-01 |
| Baudžiamasis, Baudžiamojo proceso, Bausmių vykdymo kodeksai | 2003-05-01 |
| Administracinių nusižengimų kodeksas | 2017-01-01 |
| Darbo kodeksas | 2017-07-01 |

Jei tekstas parašytas tarp kodekso priėmimo ir įsigaliojimo, neaišku, kuris kodeksas turėtas omenyje –
radinys taip pat priskiriamas D (`predecessor_window`).

### G1 / G2 – numeracijos netvarka

**G1 kandidatas.** Baudžiamojo kodekso 266¹ straipsnyje dvi dalys pažymėtos „4.“: 2025-12-11 įstatymu
Nr. XV-655 įterpta nauja 4 dalis, o prie buvusios 4 dalies yra pastaba „Straipsnio dalies numeracijos
pakeitimas“, tačiau numeris tekste liko „4.“. Odontologijos praktikos ir burnos priežiūros praktikos įstatymo
5 straipsnyje 14 dalis išspausdinta du kartus (po 3 dalies ir straipsnio gale, skirtingu tekstu).
**G2 informacija.** Administracinių bylų teisenos įstatyme po 122³ straipsnio eina 124-as be žymos apie 123-ią.
Skylė pati savaime klaida nelaikoma.

### E1 / E2 – teksto korektūra

**E1.** „…baigiama mokėti 2009 m. birželio 31 d.“ (pareigūnų ir karių valstybinės pensijos neišmokėtosios dalies
išmokėjimo įstatymo 6 str.) – birželis turi 30 dienų.
**E2 atmesta kaip radinių klasė.** Visi 13 derinimo dalies atvejų, perskaityti akimis, yra taisyklinga kalba
(„išskaičiuotą pajamų mokestį mokestį išskaičiuojantis asmuo privalo sumokėti“, „ryšiai su su turtu susietų
žetonų emitentu“, „fizinio asmens asmens kodą“) arba suplotos lentelės. Klasė palikta tik kaip informacija.

## 5. Kada radinys „tvirtas“

Tvirtas – tik jei **visos** sąlygos tenkinamos. Kitaip radinys yra „kandidatas“, o nepatenkintos sąlygos
užrašomos lauke `weak`.

| Sąlyga | Jei netenkinama, `weak` |
|---|---|
| Rodiklis parašytas pačioje nuorodoje, ne paveldėtas iš ankstesnės grandinės | `inherited_designator` |
| Šalia nėra žodžių apie redakcijos datą, galios netekimą, įsigaliojimą | `ctx_dated`, `ctx_repeal`, `ctx_entry` |
| Straipsnis nėra baigiamosios, pereinamosios ar įsigaliojimo nuostatos | `ctx_final` |
| Cituojančio įstatymo struktūra nuskaityta patikimai (du skaičiavimai sutampa, puslapis turi blokus) | `citing_structure` |
| Cituojamo įstatymo struktūra nuskaityta patikimai; taikinys vienoje numeracijos sekoje | `target_structure`, `target_multi_segment` |
| Cituojantis ir cituojamas straipsnis perskaitomi vienodai dviem būdais: pagal registro blokų medį ir be jo, vien iš pastraipų (nuo v0.4) | `citing_readings_differ`, `target_readings_differ` |
| Numeris parašytas pats, ne intervalo galas („90–94“) | `range_endpoint` |
| Dalis nurodyta skaitmeniu, ne žodžiu („antrojoje dalyje“) | `word_ordinal` |
| Straipsnyje nėra nenumeruotų dalių ar punktų, galinčių būti taikiniu | `missing_mixed`, `missing_none` |
| Taikinio numerio nėra straipsnio tekste eilutės pradžioje (nepriklausoma patikra) | `target_seen_in_text` |
| Cituojantis įstatymas nėra vienkartinis (amnestija, metinis biudžetas) ar dalinis tekstas | `citing_law_spent`, `citing_law_irregular` |
| Nurodytas numeris nėra tikėtinas pamestas viršutinis indeksas („152“, kai įstatyme nėra 152, bet yra 15²) (nuo v0.7) | `maybe_lost_superscript` |
| Istorijos patikra nerodo, kad tikslas yra tik dar neįsigaliojusioje redakcijoje (taikoma po istorijos patikros, nuo v0.7) | `target_not_yet_in_force` |
| Pavadinimas atitinka lygiai vieną galiojantį įstatymą, priimtą anksčiau nei cituojantis tekstas | kitaip – B, D klasė arba nuoroda netikrinama |

## 6. Istorijos patikra

Kiekvienas A ir C klasės radinys sekamas per visas e-tar skelbiamas abiejų įstatymų redakcijas.

| Išvada | Reikšmė | Ką tai sako apie radinį |
|---|---|---|
| `broke_later` | Nuoroda buvo tekste, kai tikslas dar galiojo | Tikslą panaikinus, nuoroda nepataisyta |
| `born_broken` | Nuoroda pirmą kartą matoma, kai tikslo jau nebuvo | Parašyta į tuščią vietą |
| `removed_without_placeholder` | Tikslas buvo, dingo be žymos | Paprastai – po išdėstymo nauja redakcija |
| `never_existed` | Tikslo nėra nė vienoje redakcijoje | Tikėtina rašybos ar numeracijos klaida |
| `not_yet_in_force` | Tikslas yra tik būsimoje redakcijoje | Atskira grupė – nuoroda „į priekį“ |
| `no_editions`, `reference_not_traced` | Istorijos nustatyti nepavyko | Radinys lieka, bet be istorijos |

Jei būsimoje cituojančio įstatymo redakcijoje nuorodos nebėra, pažymima data (`reference_gone_from`).

## 7. Kaip matuojame

1. **Apskaita.** Kiekviena rasta nuoroda – patikrinta arba nepatikrinta su priežastimi. Skelbiama visa lentelė.
   Derinimo dalyje: 21 262 nuorodų, patikrinta 18 138 (85,3 %); nepatikrintų priežastys – paleidimo `report.md`.
2. **Struktūros patikra.** Du nepriklausomi straipsnių skaičiavimai; nesutapus įstatymo radiniai netvirti.
3. **Tikslumas (testo dalis, po užšaldymo).** Visi tvirti radiniai ir atsitiktinis kandidatų mėginys pagal klases
   vertinami trijų vertintojų: du skirtingi DI modeliai ir teisininkas (aklai, nematant
   kitų vertinimų). Žymos: klaida / ne klaida / neaišku. Skelbiamas tikslumas su 95 % Wilsono intervalu ir
   vertintojų sutapimas (Koheno kapa).
   Abu DI modeliai – to paties gamintojo (sprendimas 2026-12-13, antro gamintojo modelio nenaudojame). Pagrindiniame paleidime – Claude Sonnet ir Claude Opus;
   derinimo repeticijoje antras buvo Claude Haiku, bet kortelėms, kuriose reikia patvirtinti, kad vieneto nėra, jis beveik visada atsakė „neaišku“ (`docs/LOG.md` 3.19).
   Todėl jų tarpusavio sutapimas nėra nepriklausomas patvirtinimas: tos pačios šeimos modeliai gali klysti vienodai.
   Nepriklausomas vertintojas yra teisininkas, ir tikslumas skelbiamas pagal jo vertinimą.
   **Pirmame rate teisininko nėra** (sprendimas 2026-12-13). Vertina du DI tikrintojai. Radinys laikomas jų patvirtintu tik tada, kai į klausimą `defect` **abu** atsako „taip“; trečio tikrintojo pirmame rate nėra.
   Skelbiamos trys dalys – abu „taip“, abu „ne“, kita (nesutarta arba neaišku) – ir
   „DI tikrintojų patvirtinta dalis“ su Wilsono intervalu, ne „tikslumas“: nepriklausomo vertinimo šiame rate nėra, ir tai rašoma prie kiekvieno skaičiaus.
   Teisininko vertinimas (aklas mėginys iš kiekvienos klasės, įskaitant tikrintojų atmestus radinius) – antro rato darbas.
4. **Aprėptis (apatinė riba).** Mutacijų bandymas: atsitiktiniuose įstatymuose cituojamas galiojantis vienetas
   dirbtinai pažymimas netekusiu galios arba pašalinamas; matuojama, kokią dalį tokių pakeitimų įrankis randa.
   Papildomai teisininkas perskaito kelis įstatymus ištisai (antrame rate; pirmame rate ši dalis nedaroma).
5. **Atkuriamumas.** Paleidimo manifestas: kodo, sąrašo, atsisiųstų puslapių ir radinių SHA-256.

## 8. Užšaldymas ir tikrasis paleidimas

1. Teisininkas patvirtina 4–5 skyrių apibrėžtis ir atsako į 9 skyriaus klausimus → protokolas tampa v1.0.
   Pirmame rate vietoj to galioja 9 skyriaus darbinės prielaidos; užšaldyta versija vadinama „v1.0-R1 (be teisininko)“.
2. Užfiksuojami protokolo ir kodo maišos kodai; visi testai praeina.
   Pirmame rate užšaldoma vietoje: `python -I run.py freeze write` įrašo `FREEZE.json` (protokolo, viso kodo, testų ir sąrašų SHA-256), `freeze check` prieš paleidimą
   patikrina, kad niekas nepakeista. Į saugyklą internete užšaldymo metu nekeliama (sprendimas 2026-12-13: saugykla bus vieša ir turi būti tvarkinga);
   `FREEZE.json` skelbiamas kartu su duomenimis. Riba: užšaldymo datos nepatvirtina joks išorinis liudytojas.
3. **Vienas** paleidimas ant testo dalies. Po jo taisyklės nebekeičiamos.
4. Istorijos patikra visiems A ir C radiniams; trijų vertintojų vertinimas.
5. Jei po testo paaiškėja įrankio klaida – ji aprašoma, taisoma kitoje versijoje, o šio paleidimo skaičiai
   skelbiami tokie, kokie gauti.

## 9. Klausimai teisininkui

1. Ar nuoroda į netekusią galios nuostatą baigiamosiose, pereinamosiose ar įsigaliojimo nuostatose kada nors
   laikytina trūkumu? (Dabar tokios nuorodos netvirtos.)
2. Senųjų kodeksų straipsniai senuose įstatymuose (D klasė): ar yra bendra taisyklė, kaip tokias nuorodas
   skaityti, ir ar tai apskritai laikytina trūkumu?
3. Ar nuoroda, likusi po cituojamo įstatymo išdėstymo nauja redakcija (`removed_without_placeholder`), yra
   to paties pobūdžio trūkumas kaip nuoroda į netekusią galios nuostatą?
4. Nuoroda į nuostatą, kuri įsigalios vėliau (`not_yet_in_force`): trūkumas ar priimtina technika?
5. Ar vienkartinius aktus (amnestijos, metinių biudžetų įstatymus) išvis šalinti iš imties?
6. Jei trūkumas yra tik suvestinėje redakcijoje (pamestas indeksas, dvigubas numeris), o Seimo priimtame tekste
   jo nėra – kaip tai vadinti ir kam adresuoti?
7. Ar intervalas („90–94 straipsnių“), kurio vienas narys neteko galios, laikytinas trūkumu?
8. Ar kodeksų datų lentelė (4 skyrius, D klasė) teisinga?
9. Kaip viešai vadinti radinius: „klaida“, „teisės technikos trūkumas“, „nebeaktuali nuoroda“?
10. Straipsnyje dalys nenumeruotos, bet tarp jų yra registro eilutė su numeriu („4. Neteko galios nuo …“). Ar nuoroda
    „šio straipsnio penktoji dalis“ skaičiuoja ir panaikintas dalis, ar tik likusias? (Aplinkos apsaugos įstatymo 90 ir
    91 straipsniuose pačių straipsnių nuorodos tinka vienam skaičiavimui, 37 straipsnio nuorodos – kitam; `docs/LOG.md` 3.16.)

**Pirmo rato darbinės prielaidos (teisininko nepatvirtintos).** Kol atsakymų nėra, kiekvienu klausimu taikomas atsargesnis variantas – toks,
kokį įrankis jau vykdo. Nė viena prielaida radinių nešalina: jie lieka duomenyse ir skelbiami atskira eilute.

| Kl. | Prielaida pirmame rate |
|---|---|
| 1 | Nuoroda baigiamosiose, pereinamosiose ar įsigaliojimo nuostatose tvirta netampa (`ctx_final`); skelbiama atskirai nuo tvirtų. |
| 2 | D klasė – tik kandidatai; vadinama „nuoroda į ankstesnį kodeksą“, į trūkumų skaičių neįeina. |
| 3 | `removed_without_placeholder` skaičiuojama toje pačioje klasėje kaip nuoroda į neegzistuojantį vienetą; istorijos išvada rodoma šalia. |
| 4 | `not_yet_in_force` – atskira grupė, į trūkumų skaičių neįeina. |
| 5 | Vienkartiniai aktai lieka imtyje su žyma `citing_law_spent`; jų radiniai tvirti netampa ir skelbiami atskira eilute. |
| 6 | Jei sakinio kilmės patikra randa trūkumą tik suvestinėje redakcijoje, jis vadinamas „suvestinės redakcijos netikslumu“ ir skelbiamas atskirai nuo priimto teksto trūkumų. |
| 7 | Intervalo narys tvirtu radiniu netampa (`range_endpoint`). |
| 8 | Kodeksų datų lentelė naudojama tokia, kokia surašyta iš oficialių tekstų. |
| 9 | Viešai radiniai vadinami „formaliais neatitikimais“ arba „galimais teisės technikos trūkumais“; žodis „klaida“ be teisininko vertinimo nevartojamas. |
| 10 | Straipsniuose su nenumeruotomis dalimis radinys tvirtu netampa (`word_ordinal`, `missing_mixed`). |

## 10. Teisinis pagrindas (patikrinta pagal oficialius tekstus, laukia teisininko patvirtinimo)

- Teisėkūros pagrindų įstatymas (Nr. XI-2220): 3 str. 1 d., 2 d. 6 ir 7 p. (aiškumas, sistemiškumas);
  14 str. 8 d. (rekomendacijų pagrindas).
- Teisės aktų projektų rengimo rekomendacijos (teisingumo ministro 2013-12-23 įsakymas Nr. 1R-298):
  141, 145, 159, 160, 163, 164 punktai.
- Konstitucinio Teismo 2003-05-30 ir 2004-01-26 nutarimai (teisės aktų aiškumas, neprieštaringumas).

## 11. Gilesnės klasės (v0.2 – išbandytos tik bandomajame etape)

Šios klasės ieško ne „nuoroda veda į tuščią vietą“, o „nuoroda ar tekstas formaliai tvarkingas, bet nebeatitinka to, apie ką parašytas“.
Joms galioja trys bendros taisyklės:

1. **Visi radiniai – tik kandidatai.** Mašina nustato faktą apie oficialų tekstą; ar tai trūkumas, sprendžia skaitytojas (du DI tikrintojai, vėliau teisininkas).
2. **Skaičiai skelbiami atskirai** nuo A–E klasių ir visada kartu su tikrinimo rezultatu („kiek iš jų tikrintojai patvirtino“).
3. **Kiekviena klasė turi įrašytą ribą** – ko ji nemato (lentelės paskutinis stulpelis).

| Klasė | Ką mašina nustato | Tikras pavyzdys iš derinimo dalies | Ko nemato |
|---|---|---|---|
| **B2** – įvardytas nebegaliojantis įstatymas | Tekste įstatymas paminėtas be straipsnio, o registre nėra nė vieno galiojančio akto tokiu pavadinimu | Su nekilnojamuoju turtu susijusio kredito įst. 31 str. → Įmonių grupių konsoliduotosios atskaitomybės įstatymas (negalioja nuo 2024-07-01); Elektroninių pinigų įst. 47 str. → Įmonių bankroto įstatymas (negalioja nuo 2020-01-01); Finansų įstaigų įst. 31 str. 4 d. → „Archyvų įstatymas“ (tokiu pavadinimu negalioja nuo 1995-12-30) | Sutrumpintų pavadinimų („toliau – X įstatymas“); netekusių galios aktų sąrašus ir pereinamąsias nuostatas tik pažymi (`ctx_final`, `ctx_transitional`, `ctx_dated`), nesprendžia |
| **S1** – poįstatyminio akto teisinis pagrindas | Galiojančio nutarimo preambulėje (tekstas iki „nutaria“) nurodyta įstatymo nuostata, kurios dabar nėra / kuri neteko galios, arba įstatymas, kuris nebegalioja. Papildomai: ar ta nuostata egzistavo preambulės rašymo dieną (`existed_then` – pagrindas paseno vėliau; `absent_then` – klaida jau priimant) | Lietuvos banko valdybos 2016-01-14 nutarimas Nr. 03-2 remiasi Lietuvos banko įst. 42 str. 3 d. 1 p.; dabar 3 dalis punktų neturi (vėlesni nutarimai remiasi 42 str. 4 d. 1 p.) | Pagrindo, nurodyto ne preambulėje; aktų be preambulės; ar aktas dėl to negalioja – tai teisės klausimas, ne mašinos |
| **S2** – nuoroda veikia, bet veda nebe ten | Vienetas, į kurį nuoroda veda, tą dieną, kai nuoroda atsirado, turėjo kitą tekstą; tas ankstesnis tekstas (panašumas ≥ 0,85) dabar yra kitu numeriu; dabartinis nurodyto numerio tekstas kitas (panašumas < 0,6) | Teigiamas (tikrintojų patvirtintas): Bankų įst. 75² str. 1–6 d. nurodo „67 straipsnio 3 dalyje“ nustatytas priemones; 2018-04-28 redakcijoje jos buvo 3 dalyje, dabar yra 4 dalyje, o 3 dalis nustato nurodymų pagrindus. **Neigiamas** (tikrintojų atmestas): Finansinių priemonių rinkų įst. 104 str. 1 d. → 14 str. 2 d. – ankstesnis 2 dalies tekstas (730 tūkst. eurų) panašiausias į dabartinę 4 dalį (150 tūkst. eurų), bet pagal turinį jį atitinka dabartinė 2 dalis (750 tūkst. eurų); panaši formuluotė nėra tas pats turinys | Pokyčių iki 2015-01-01; nuo v0.3: jei ankstesniame ir „perkeltame“ tekste nurodytos sumos ar terminai skiriasi (730 ir 150 tūkst. eurų), tai laikoma kita nuostata – radinys lieka faile „info“ lygmeniu su žyma `amounts_differ` ir tikrintojams nesiunčiamas; nuorodų su abejonėmis (paveldėtas įstatymo pavadinimas, pereinamosios nuostatos); atvejų, kai tekstas ne perkeltas, o perrašytas |
| **S3a** – suvestinė redakcija pasikeitė be pagrindo | Straipsnio tekstas dviejose gretimose suvestinėse redakcijose skiriasi, puslapyje neatsirado naujo keičiančio akto, o naujos formuluotės nėra nė viename pastabose nurodytame akte | (derinimo dalyje – žr. žurnalo 3 skyrių) | Etapais įsigaliojančių pakeitimų, jei akto tekstas nepasiekiamas; redakcijų iki 2015 m.; viso įstatymo naujos redakcijos (tokios poros praleidžiamos) |
| **S3b** – radinio kilmė | Kiekvienam radiniui: ar sakinys toks pat priimtame keičiančiame akte (arba pirminiame tekste). Jei ne – klaida gali būti atsiradusi rengiant suvestinę redakciją | – | Senesnių aktų, kurių pastabose nėra nuorodos į tekstą |
| **S4a / S4b** – sąvoka „kaip apibrėžta X“ | Tekstas remiasi sąvokos apibrėžimu kitame įstatyme (S4a) arba konkrečioje dalyje (S4b), o ten tarp apibrėžtų sąvokų tokios nėra | (derinimo dalyje tikrų nerasta; trys kandidatai – „nepriekaištinga reputacija, kaip ji apibrėžta …“) | Apibrėžimų ne sąvokų straipsnyje; ES teisės aktų; žodžio „apibrėžta“ laisvos vartosenos neatskiria |
| **S5** – institucija, kuri nebeveikia | Tekste minima institucija, kuri registre nepriėmė nė vieno teisės akto nuo 2021-01-01 (ir neturi veikiančios bendravardės) | Finansų rinkos priežiūros sistemos pertvarkos įst.: Vertybinių popierių komisija, Draudimo priežiūros komisija (paskutiniai aktai 2011 m.) – čia teisėtai, nes įstatymas ir reglamentuoja jų likvidavimą | Institucijų, kurios niekada nepriiminėjo teisės aktų; pervadintų institucijų; ar institucija tikrai panaikinta – sąrašas tėra kandidatų sąrašas |
| **S6a / S6b** – nuoroda ratu | S6a: vienetas nurodo pats save. S6b: du vienetai „nustatyta tvarka“ nukreipia vienas į kitą | Finansinio tvarumo įst. 59 str. 4 d. „pagal šio straipsnio 4 dalį“ | Ilgesnių nei dviejų grandžių ratų; ar abipusė nuoroda iš tikrųjų palieka spragą |

**S1 tvirtumas (nuo v0.7).** S1 radinys tvirtas tik jei tvirtas pats nuorodos radinys (5 skyrius) ir dar tenkinamos dvi sąlygos: (1) nuostata matyta įstatymo tekste preambulės rašymo dieną (`existed_then` arba `in_force_soon_after`) arba ji neteko galios vėliau nei ta diena – kitaip `basis_not_seen_then`; (2) aktas nėra skirtas vieneriems metams ar laikotarpiui (pavadinime „… 2012 metams“) – kitaip `citing_act_for_one_year`.
**S4b (nuo v0.7).** Sąvokos ieškoma ne tik nurodytame punkte, bet ir dalyje, kuriai jis priklauso, ir tekste skliaustuose: apibrėžimas „N. Sąvoka – …: 1) …; 2) …“ sąvoką įvardija dalyje, o trumpasis pavadinimas dažnai rašomas skliaustuose.

Dvi klasės iš pradinio sąrašo – „dvi nuostatos su skirtingais skaičiais ar terminais“ ir „įsakymas prieštarauja įstatymui“ – mašina netikrinamos:
jos reikalauja teisinio vertinimo ir į šį protokolą neįeina.

## 12. Tikrinimas kortelėmis

Kiekvienam radiniui (išskyrus „info“ lygmens) sudaroma **įrodymų kortelė** (`ltlaw/cards.py`): teiginys, sakinys, nurodyta vieta dabar
(ir, jei reikia, ankstesnėje redakcijoje), registro faktai, istorijos ir kilmės patikrų išvados, įrankio abejonės, nuoroda į oficialų puslapį.

- **Antrasis skaitytuvas.** Kortelės tekstą iš oficialaus puslapio iškerpa atskiras, sąmoningai paprastas kodas, nenaudojantis `parse.py`
  (pastraipos puslapio tvarka; straipsnis = eilutės nuo jo antraštės iki kitos antraštės). Jei jis sakinio ar vieneto neranda, kortelėje tai parašoma.
  Taip tikrintojas mato ne įrankio išvadą, o patį tekstą, ir kartu patikrinamas pats įrankis.
- **Du nepriklausomi tikrintojai** skaito tas pačias korteles, vienas kito atsakymų nemato ir kiekvienai kortelei atsako į du klausimus:
  `fact` – ar įrankio teiginys apie tekstą teisingas; `defect` – ar tai taisytinas trūkumas (taisyklė kiekvienai klasių grupei parašyta kortelių failo pradžioje).
  Atsakymai: `yes`, `no`, `unclear`.
- **Sutapimas** matuojamas Coheno kapa atskirai abiem klausimams. Kortelės, dėl kurių nesutarta, atiduodamos trečiam tikrintojui, kuris ankstesnių atsakymų nemato;
  galutinė žyma – dauguma iš trijų, kitaip `unclear`. Taip daryta bandomajame etape; pirmo rato pagrindiniame paleidime trečio tikrintojo nėra (7 skyrius).
- **Pataisyta kortelė.** Jei paaiškėja, kad kortelė sudaryta klaidingai (klaida kortelių kode, o ne tikrintuve), ji išleidžiama iš naujo (`cards/recheck-NN.md`),
  ankstesni balsai dėl jos nebegalioja, ir ją iš naujo skaito abu tikrintojai (jei nesutaria – trečias). Senoji kortelė ir senieji atsakymai lieka failuose.
- **Teisininkas** vėliau aklai tikrina atsitiktinę imtį iš kiekvienos klasės, įskaitant ir tikrintojų atmestus radinius (antrame rate; pirmame rate jo nėra).
- **Mėginys tikrintojams** sudaromas `ltlaw/sample.py`: visi tvirti radiniai (po istorijos patikros) ir kandidatai iš kiekvienos klasės
  **iš anksto nustatyta atsitiktine tvarka** (pradinis skaičius pagrindiniam paleidimui – `20261214`, įrašytas prieš paleidimą). Tikrintojams duodami pirmi N tos tvarkos
  kandidatų. Mėginį didinant imami tolesni tos pačios tvarkos kandidatai, todėl jį galima didinti nepažeidžiant atsitiktinumo – bet niekada pagal tikrintojų atsakymus.
  Pirmame rate N = 10 klasėms A1, A2, C1, C2, B, B2, S1, S2, G1 ir N = 5 klasėms D, S3a, S4a, S4b, S5, S6a, S6b: derinimo repeticijoje jose patvirtinta 0–2 iš maždaug 20
  (`docs/LOG.md` 3.19), o kiekvienas kortelės perskaitymas kainuoja. Tos klasės lieka duomenyse ir skelbiamos su repeticijos rezultatu.
  D ir G1 imamos iš dviejų sluoksnių (D: vienkartiniai aktai ir kiti įstatymai; G1: viena kopija – tik žyma „neteko galios“, ir abi kopijos su tekstu), kiekvienam po pusę N, apvalinant į viršų;
  S5 – po vieną paminėjimą kiekvienai institucijai, nes visi tos pačios institucijos paminėjimai kelia tą patį klausimą.
- DI tikrintojų „patvirtinta“ reiškia tik tiek: du modeliai, skaitydami oficialų tekstą, sutiko su įrankiu. Tai nėra teisinė išvada.

## 13. Pakeitimų istorija

| Versija | Data | Kas pakeista |
|---|---|---|
| 0.1 | 2026-12-11 | Pirmas juodraštis iš derinimo dalies; teisininko nepatvirtinta |
- **v0.2 (2026-12-11)** – pridėtos gilesnės klasės B2, S1–S6 ir tikrinimas kortelėmis (11–12 skyriai). Išbandyta tik bandomajame etape su finansų sektoriaus įstatymais; teisininko nepatvirtinta.
- **v0.3 (2026-12-11)** – po bandomojo etapo: S2 lygina sumas ir terminus; antrasis skaitytuvas supranta kodeksų straipsnių numerius (6.923); pataisytos kortelės tikrinamos iš naujo. Pakeitimai padaryti pamačius bandomojo etapo duomenis, todėl jų poveikis matuotinas tik naujuose įstatymuose.
- **v0.3, kodo pataisos be taisyklių pakeitimo (2026-12-11)** – S3a: nuorodos į keičiančius aktus puslapyje atpažįstamos tokiu pavidalu, koks iš tikrųjų yra oficialiuose puslapiuose (iki tol atsarginis žingsnis „aktai, naujai atsiradę puslapyje“ neveikė); numeracijos (G1) kortelėje rašomas teiginys ir rodomas kiekvienas vienetas visas. Poveikis išmatuotas ir aprašytas `docs/LOG.md` 3.11–3.12 skyriuose.
- **v0.4 (2026-12-13)** – (1) Puslapių be registro blokų medžio skaitymas pertvarkytas taisyklėmis, kurių kiekviena išmatuota derinimo dalyje prieš registro medį (293 įstatymai, 40 622 dalys): praleistų dalių 234 → 6, prigalvotų 1 303 → 28. Tokių puslapių apribojimai (`citing_structure`, `target_structure`, redakcijų lyginimas) **nepakeisti**. (2) Nauja „tvirto“ radinio sąlyga: straipsnis turi būti perskaitomas vienodai pagal medį ir be jo (`citing_readings_differ`, `target_readings_differ`). Priežastis – derinimo dalyje rastas tvirtas radinys, kuris buvo klaidingas, nes registro puslapyje dalies blokas guli už savo straipsnio bloko. (3) Blokas, prasidedantis mažąja raide ar brūkšniu („baudžiamas…“), nebelaikomas atskira nenumeruota dalimi. Pakeitimai padaryti matant derinimo dalies duomenis; nepaliestoje dalyje nieko nežiūrėta. Matavimai – `docs/LOG.md` 3.16 skyriuje.
- **v0.5 (2026-12-13)** – (1) Skaitymas be blokų medžio patikrintas su tikrais senais puslapiais: 45 derinimo dalies įstatymų paskutinė redakcija be medžio prieš pirmą vėlesnę redakciją su medžiu – ta pati sandara 2 776 iš 2 787 lyginamų straipsnių (99,6 %). (2) Keturios skaitymo pataisos iš to, kas ten rasta: redaktorių antraštė prie antros vieneto redakcijos („3 dalies redakcija nuo …:“) yra pastaba; žvaigždutė prieš numerį – redaktorių žyma; „Pastaba.“ nėra atskira dalis; „Straipsnio pakeitimai:“ atskirame bloke nėra dalis ir skaitant su medžiu. Derinimo dalies radiniai dėl to pasikeitė vienu G2. (3) Trys puslapių be medžio apribojimai **palikti**: seni puslapiai viename straipsnyje spausdina dvi redakcijas, kurių įrankis neskiria. (4) Gilesnės patikros (11 skyrius) ir redakcijų lyginimas leidžiami visai pusei ir tęsiami nutraukus; G1 radinyje pažymima, kai viena iš kopijų yra tik žyma „neteko galios“. (5) 9 skyriuje naujas 10 klausimas. (6) 7 skyrius: abu DI vertintojai – Claude modeliai, ne skirtingų gamintojų; nepriklausomu laikomas tik teisininko vertinimas. (7) Priimtų aktų, kuriuos registras nurodo Seimo bazės numeriu (`TAIS.n`), neprašoma: registras jų teksto neduoda; radinys tada lieka su žyma „keičiantis aktas neperskaitytas“. Siuntimo taisyklės nepakeistos. Žr. `docs/LOG.md` 3.17 ir 3.18.
- **v0.6 (2026-12-13)** – pirmas ratas daromas be teisininko (projekto vadovo sprendimas): 7 skyriuje vietoj trijų vertintojų – du DI tikrintojai ir trečias ginčams, skelbiama „DI tikrintojų patvirtinta dalis“, ne tikslumas; 8 skyriuje užšaldyta versija vadinama „v1.0-R1 (be teisininko)“; 9 skyriuje – darbinės prielaidos kiekvienam klausimui (atsargesnis variantas, kurį įrankis jau vykdo); 12 skyriuje aprašytas mėginio sudarymas (`ltlaw/sample.py`). Teisininko vertinimas atidėtas antram ratui. Žr. `docs/LOG.md` 3.19.
- **v0.7 (2026-12-13)** – keturios pataisos po DI tikrintojų peržiūros derinimo dalyje (281 kortelė, `docs/LOG.md` 3.19): (1) tikėtinas pamestas viršutinis indeksas – radinys lieka, bet netvirtas (`maybe_lost_superscript`); (2) S1 tvirtas tik kai nuostata matyta priėmimo dienos tekste arba neteko galios vėliau, ir aktas nėra vienų metų (`basis_not_seen_then`, `citing_act_for_one_year`); (3) S4b sąvokos ieško ir aukštesniame vienete bei skliaustuose; (4) tvirtas radinys, kurio tikslas yra tik dar neįsigaliojusioje redakcijoje, po istorijos patikros skaičiuojamas atskirai (`target_not_yet_in_force`). Nė viena iš šių keturių nešalina teisingų radinių (S4b dingo keturi klaidingi). Dar trys smulkios: (5) tas pats teiginys tame pačiame sakinyje skaičiuojamas vieną kartą (laukas `times`); (6) G1 kortelė rodo pasikartojantį straipsnio numerį ir abiejų straipsnių pradžią; (7) G1 mėginys imamas dviem sluoksniais (viena kopija – tik žyma „neteko galios“; abi kopijos su tekstu). Žr. `docs/LOG.md` 3.20.
- **v1.0-R1 (2026-12-13, užšaldyta)** – (1) pagrindinio paleidimo tikrintojai – Claude Sonnet ir Claude Opus; radinys patvirtintas tik kai abu atsako „taip“; trečio tikrintojo nėra (7 sk.); (2) užšaldoma vietoje failu `FREEZE.json`, į saugyklą internete nekeliama (8 sk.); (3) mėginys tikrintojams – iš anksto nustatytos atsitiktinės tvarkos pradžia (pradinis skaičius `20261214`), N = 10 klasėms A1, A2, C1, C2, B, B2, S1, S2, G1 ir N = 5 klasėms D, S3a, S4a, S4b, S5, S6a, S6b; mėginį galima didinti tik ta pačia tvarka (12 sk.). Žr. `docs/LOG.md` 3.21.
