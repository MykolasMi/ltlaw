# Tyrimo žurnalas

Chronologinis įrašas: kas daryta, kas išmatuota, kas nuspręsta ir kodėl. Rašomas taip, kad iš jo būtų galima
parašyti straipsnio „Duomenys ir metodai“ bei „Ribotumai“ dalis. Skaičiai imami iš paleidimų failų
(`out/<paleidimas>/metrics.json`, `manifest.json`); jei žurnalas ir failas skiriasi, teisus failas.

Sutartiniai žymėjimai: `5^1` reiškia 5¹ (straipsnis, dalis ar punktas su viršutiniu indeksu).

---

## 1. Žvalgyba (2026-12-10) – prieš bet kokį protokolą

Šis etapas **nėra** tyrimo rezultatas. Jis aprašytas tam, kad būtų aišku, kas jau buvo matyta prieš
nustatant taisykles, ir kodėl tie įstatymai negali būti testo dalyje.

1. **Idėja.** Italų projektas `dg996/dvns-law` ieško formalių klaidų Italijos teisės aktuose (daugiausia
   nuorodų į panaikintas nuostatas). Tikslas – padaryti tą patį Lietuvos įstatymams, su teisininko patikra.
2. **Šaltiniai.** `e-seimas.lrs.lt` skriptams grąžina 403 – nenaudojamas ir neapeinamas.
   Teisės aktų registro atviri duomenys (`get.data.gov.lt/datasets/gov/lrsk/teises_aktai`, CC BY 4.0) duoda
   metaduomenis ir plokščią tekstą. `e-tar.lt` duoda oficialų suformatuotą HTML.
3. **Registro metaduomenys.** Atsisiųsta 483 178 eilutės (SHA-256 `25b3f0f9…bae0b2a`, 2026-12-10).
   Įstatymų lygio aktų: Įstatymas 15 267, Statutas 171, Konstitucinis įstatymas 27, Kodeksas 12, Konstitucija 3.
4. **Greitas bandymas ant plokščio teksto.** 877 galiojančių įstatymų tekstai iš atvirų duomenų, paprastas
   detektorius (`data/exploration/smoke_detect.py`) → 261 įtartina vieta 52 įstatymuose (`data/exploration/hits_smoke.json`).
   Keli atvejai peržiūrėti ranka; iš jų – Kredito unijų įstatymo 78 str. 10 d. nuoroda į 53 str., netekusį galios.
5. **Pirmi spąstai.** Plokščiame tekste dingsta viršutiniai indeksai: Užimtumo įstatymo 5¹ straipsnis tampa
   „51 straipsniu“, o tikrasis 51 straipsnis yra netekęs galios → klaidingas radinys. Išvada: tekstui tinka tik
   oficialus HTML, kuriame indeksai yra tikros `<sup>` žymos.
6. **Kolegos teisininko pastabos** dėl Kredito unijų pavyzdžio paskatino patikrinti du dalykus:
   (a) ar netekę galios straipsniai lieka suvestinėje redakcijoje – taip, lieka kaip antraštė su žyma
   „Neteko galios nuo MMMM-MM-DD“; (b) ar nuoroda į netekusį galios straipsnį yra klaida teisine prasme.
7. **Teisinis pagrindas (patikrinta pagal oficialius tekstus).** Teisėkūros pagrindų įstatymas (Nr. XI-2220)
   3 str. 1 d. ir 2 d. 6–7 p. (aiškumo ir sistemiškumo principai), 14 str. 8 d.; Teisės aktų projektų rengimo
   rekomendacijos (teisingumo ministro įsakymas Nr. 1R-298) 141, 145, 159, 160, 163, 164 p.; Konstitucinio
   Teismo 2003-05-30 ir 2004-01-26 nutarimai. Išvada: tai teisės technikos trūkumas; pats savaime jis
   cituojančios normos negaliojančia nepadaro. Šią išvadą turi patvirtinti teisininkas (žr. protokolo klausimus).
8. **Kas buvo matyta ranka:** 13 įstatymų perskaityti atidžiai, 52 įstatymai pateko į greito bandymo
   rezultatus (3 sutampa). Visi 62 priverstinai priskirti derinimo daliai (žr. 2.2).

---

## 2. Pirmas raundas (2026-12-11): protokolas, įrankis, bandomasis paleidimas

Kolegos patvirtinimo šiame raunde nėra (naudotojo sprendimas: pirmą raundą daryti be jo). Todėl protokolas
žymimas kaip v0.1, o teisiniai klausimai surašyti atskirai.

### 2.1. Oficialaus puslapio struktūra (išmatuota, ne spėta)

Adresai: `/portal/lt/legalAct/<id>/asr` (aktuali suvestinė redakcija) → `<iframe id="legalActFrame">` →
`/rs/actualedition/<id>/<redakcijos id>/`. Jei suvestinės nėra – originalus tekstas `/rs/legalact/<id>/`.
Redakcijų sąrašas: `/portal/lt/legalActEditions/<id>`.

- Kiekvienas struktūrinis vienetas įdėtas į `<div id="part_…">`: skirsnis → straipsnis → dalis → punktas.
- Straipsnio antraštė – `<b>53 straipsnis.</b>`; netekęs galios straipsnis – antraštė ir kursyvu
  „Neteko galios nuo MMMM-MM-DD“. Visas netekęs galios skirsnis – viena eilutė („7 skirsnis. Neteko galios nuo …“)
  arba tik redaktoriaus pastaba po antrašte („VI dalis neteko galios nuo 2004-07-24:“, „TAR pastaba. Devintasis
  skirsnis neteko galios 2015-01-01.“).
- Redaktorių pastabos – ištisai kursyvu („Straipsnio pakeitimai:“, „Papildyta straipsnio dalimi:“,
  „Straipsnio dalies naikinimas:“), po jų – keitusio akto numeris, data, nuoroda.
- Viršutiniai indeksai: 321 faile 4 516 `<sup>` žymų; CSS indeksų praktiškai nėra (1 taisyklė stiliaus lape,
  3 `position:relative` atvejai, visi – tik tarpas). Taigi `<sup>` yra vienintelis indekso šaltinis.
- Apie 13 % puslapių (senos „neoficialaus teksto“ laidos) neturi jokių `part_` blokų – tik pastraipas.
- Kodeksas guli patvirtinimo įstatymo viduje po žodžiu „PATVIRTINTAS“ ir turi savo straipsnių numeraciją.

### 2.2. Įstatymų sąrašas ir padalijimas

- Imami galiojantys aktai, kurių rūšis – Įstatymas, Konstitucinis įstatymas, Kodeksas, Konstitucija, Statutas.
  Atmetami keičiantys ir panašūs aktai (pavadinime „pakeitimo“, „papildymo“, „pripažinimo netekus“,
  „ratifikavimo“, „denonsavimo“, „įgyvendinimo įstatymo“, „įsigaliojimo įstatymo“). Lieka **908** įstatymai.
- Pavadinimų rodyklė nuorodoms atpažinti: **1 336** įstatymų lygio aktai, ir galiojantys, ir negaliojantys.
- Padalijimas – gryna dokumento identifikatoriaus funkcija: SHA-256(id) mod 3 = 0 → `dev`, kitaip `test`.
  62 žvalgyboje matyti įstatymai priverstinai `dev`. Rezultatas: **dev 351, test 557**.
- Kodėl taip: naudotojas teisingai pastebėjo, kad 50 įstatymų bandymas per mažas, kad juo aklai remtumeisi.
  Derinama ant 351, o 557 lieka neliesti sąžiningam tikslumo matavimui po protokolo užšaldymo.
- Atsisiuntimas: 1 užklausa per sekundę, bendrinis `User-Agent`, kiekvienam failui – SHA-256 ir laikas.

### 2.3. Struktūros nuskaitymas (`parse.py`)

- Vienetai: straipsnis, dalis, punktas, papunktis; kiekvienam – numeris, tėvas, tekstas, žyma „neteko galios“
  (su data, jei yra), redaktorių pastabos su aktų datomis.
- **Du nepriklausomi straipsnių skaičiavimai** (pagal blokų medį ir pagal plokščias antraštes) turi sutapti
  (`structure_ok`). Jei nesutampa – joks to įstatymo radinys negali būti „tvirtas“.
- Nauja numeracijos seka (segmentas) pradedama tik tada, kai numeracija grįžta į 1 straipsnį (kodeksas
  patvirtinimo įstatyme), o ne kiekvieną kartą pasikeitus šakniniam blokui.
- Puslapiams be blokų – atskiras plokščias skaitymas; nenumeruotos dalys žymimos `implicit`.
- Viskas, ko parseris nesuprato, skaičiuojama (`anomalies`): numesti neskaitiniai indeksai, našlaitės
  numeruotos eilutės, įdėti straipsniai, sulipdytos antraštės, iš kito bloko iškeltos dalys.

### 2.4. Nuorodų gramatika (`refs.py`)

Išmatuota ant 117 derinimo įstatymų, kas stovi prieš struktūros žodį:

| Prieš žodį | skaičius | „šio/šios“ | kita |
|---|---|---|---|
| „straipsn…“ | 7 017 | 5 089 | 226 |
| „dal…“ | 8 143 (+268 žodiniai kelintiniai) | 618 | 2 075 (ne struktūrinė „dalis“) |
| „punkt…“ | 2 363 | – | 194 (raidės – ES aktai) |

Nuoroda – tai mažėjančio lygio grupių grandinė (straipsnis → dalis → punktas) su skaičių sąrašais ir
intervalais, indeksais, raidėmis (ES aktai), žodiniais kelintiniais („antrojoje dalyje“). Prieš grandinę
nustatomas **rodiklis**: šis įstatymas / šis straipsnis / ši dalis / įstatymo pavadinimas kilmininku /
Konstitucija / ES ar tarptautinis aktas / sutrumpinimas („Įstatymo“, „Kodekso“) / anafora / nieko.
Jungtyse rodiklis paveldimas („… 46 straipsnio 1 dalies 1 punkte, 3 dalyje, 51 ir 52 straipsniuose“).
Konteksto žymos: nurodyta redakcijos data, žodžiai apie galios netekimą ar įsigaliojimą, baigiamųjų
nuostatų antraštė, keičiančio įstatymo pavadinimas.

### 2.5. Tikrinimo taisyklės ir klasės (`check.py`)

Klasės ir „tvirto“ radinio sąlygos aprašytos protokole. Čia – tik kas iš ko atsirado:

- A1/A2 (tas pats įstatymas: tikslas neteko galios / tikslo nėra), C1/C2 (tas pats kitam įstatymui pagal
  pavadinimą), B (pavadinimas atitinka tik negaliojantį įstatymą), D (tekstas senesnis už įstatymą, kuris
  dabar turi tą pavadinimą), G1/G2 (pasikartojantis numeris / skylė numeracijoje), E1/E2 (neįmanoma data /
  pasikartojantis žodis).
- Kiekviena nuoroda gauna baigtį: `checked` arba įvardyta priežastis, kodėl netikrinta.
- Kodeksų įsigaliojimo datos (D klasei) surašytos ranka ir turi būti patvirtintos teisininko.

### 2.6. Derinimo paleidimai

Tarp paleidimų buvo žiūrimi derinimo dalies radiniai ir taisomas įrankis – todėl **derinimo dalies skaičiai
netinka tikslumui vertinti**. Tam skirta testo dalis.

| Paleidimas | įstatymų | nuorodų | patikrinta | tvirtų A/C | kandidatų A/C | D | kas pasikeitė prieš tai |
|---|---|---|---|---|---|---|---|
| dev-01 | 224 | 15 271 | 81,1 % | 68 | 86 | – | pirmas paleidimas (atsisiųsta tik dalis) |
| dev-02 | 282 | 17 615 | 80,8 % | 37 | 81 | 255 | taisymai 3–7 (žr. 2.7) |
| dev-03 | 351 | 21 262 | 81,4 % | 27 | 77 | 370 | visa derinimo dalis |
| dev-04 | 351 | 21 262 | 81,5 % | 27 | 77 | 370 | radinyje saugomas tikslus taikinio adresas (istorijos patikrai) |
| dev-05 | 351 | 21 262 | 82,4 % | 29 | 83 | 271 | taisymai 8–9; D klasė lyginama su priėmimo data |
| dev-06 | 351 | 21 262 | 83,2 % | 24 | 77 | 271 | taisymai 6 (antra dalis), 10; antroji teksto patikra |
| dev-07 | 351 | 21 262 | 85,3 % | 35 | 81 | 271 | taisymai 11–13; atsisiųsti visi 908 tekstai |

Tvirtų radinių skaičius krito nuo 68 iki 35 ne todėl, kad klaidų mažėjo, o todėl, kad kiekvienas
peržiūrėtas netikras radinys virto taisykle arba priežastimi laikyti radinį tik kandidatu.

### 2.7. Įrankio klaidos, rastos derinant, ir jų taisymai

| Nr. | Simptomas (kur pastebėta) | Priežastis | Taisymas | Testas |
|---|---|---|---|---|
| 1 | Du įstatymai neatitiko dviejų skaičiavimų patikros | Plokščias skaičiavimas ribojo antraštės ilgį iki 400 ženklų | Riba pašalinta | – |
| 2 | Antspaudų įstatyme 0 straipsnių | Senas puslapis be blokų; antraštė perskelta į „2“ ir „straipsnis…“ | Plokščias skaitymas, perskeltų antraščių sujungimas | `test_old_page_without_blocks_and_split_heading` |
| 3 | Dešimtys „straipsnio nėra“ dviejuose įstatymuose | Nauja numeracijos seka pradėta kiekvienam šakniniam blokui | Seka pradedama tik numeracijai grįžus į 1 str. | `test_code_inside_approval_law_is_its_own_sequence` |
| 4 | Mokesčių administravimo įst. 170 str.: keičiančių įstatymų pavadinimai palaikyti nuorodomis | „… 2, 7, 14 straipsnių pakeitimo įstatymas“ yra pavadinimas, ne nuoroda | Kontekstas `amend_title` – netikrinama (164 atvejai) | `test_names_of_amending_laws_are_not_references`, `test_title_of_amending_law_context` |
| 5 | Atliekų tvarkymo įst. 34⁶ str. „neteko galios“, nors galioja | Puslapyje du 34⁶: žyma ir galiojantis | Laimi galiojantis; dublikatas atskirai žymimas G1 | `test_duplicate_article_number_is_reported` |
| 6 | Akcizų įst. 19 str.: „2–7 dalių nėra“. Po pirmo taisymo liko 7 **tvirti** radiniai, kuriuos istorijos patikra net pavadino „gimusiais sugedusiais“ | 2–9 dalys puslapyje įdėtos į 1 dalies bloką (pirma kaip pastraipos, giliau – kaip vidiniai blokai) | Iš eilės einančios dalys iškeliamos į straipsnio lygį; **be to** – nepriklausoma antroji patikra: jei „N.“ ar „N)“ eilutės pradžioje yra straipsnio tekste, radinys netenka „tvirto“ statuso (`target_seen_in_text`) | `test_parts_kept_as_paragraphs_of_one_block` |
| 7 | 2002 m. amnestijos įstatymo nuorodos į senojo BK straipsnius įvertintos pagal dabartinį BK | Pavadinimas tas pats, kodeksas kitas | D klasė: cituojantis tekstas senesnis už dabar tą pavadinimą turintį aktą; visada tik kandidatas | – |
| 8 | „Skylės“ numeracijoje (Sveikatos sistemos įst. 88–93, Piniginės socialinės paramos įst. 28–30) | Netekęs galios skirsnis pažymėtas tik redaktoriaus pastaba | Atpažįstamos ir tokios žymos; skylė be žymos – tik informacinė (G2) | `test_repealed_section_explains_missing_articles` |
| 9 | Šimtai radinių amnestijos, metinių biudžetų įstatymuose ir senuose Seimo statuto fragmentuose | Vienkartiniai (išsisėmę) aktai ir daliniai tekstai | Žymos `citing_law_spent`, `citing_law_irregular` – tik kandidatai | – |
| 10 | Reklamos įst. 25 str. 7 d.: istorijos patikra be datos | „Neteko galios 2019-05-01.“ be žodžio „nuo“ | Datos šablonas papildytas | – |
| 11 | Tikri radiniai nustumti į kandidatus (Žemės įst. 64 str., Investicijų įst. 15¹ str.) | Baigiamųjų nuostatų antraštės taisyklė gaudė bet kurį „taikymas“, „įgyvendinimas“ | Šie žodžiai skaitomi tik kai kalbama apie patį aktą („Įstatymo taikymas“) | `test_final_heading_rule_is_narrow` |
| 12 | Galimas netikras „neteko galios“ dalies ar punkto lygiu (Bankų įst. 2 str. 10 d.) | Ta pati dublikato problema kaip Nr. 5, tik žemesniu lygiu | Laimi galiojantis vienetas | `test_live_unit_wins_over_repealed_placeholder_with_same_number` |
| 13 | 101 nuoroda „šio įstatymo … straipsnio … punktuose ir 9, 10 dalyse“ likdavo netikrinta | Paveldėtas straipsnis nebuvo naudojamas rodikliui „šis įstatymas“ | Tikrinama pagal paveldėtą straipsnį (visada tik kandidatas) | – |

Papildomai: `test_superscript_is_not_flattened` (žvalgybos spąstai), `test_seeded_error_is_found`
(mutacijos testas: dirbtinai panaikinus cituojamą straipsnį, įrankis privalo tai rasti), gramatikos testai
ant sakinių iš oficialių tekstų. Iš viso 22 testai, visi praeina.

**Pamoka iš Nr. 6.** Istorijos patikra pati savaime neapsaugo nuo nuskaitymo klaidos: ji tą pačią klaidingą
struktūrą perskaitė ir ankstesnėse redakcijose. Todėl įvesta antroji, nuo struktūros nepriklausoma patikra.

### 2.8. Istorijos patikra (`history.py`)

Problema: „tikslo nėra“ dabartinėje redakcijoje dar nereiškia klaidos – tikslas gali atsirasti būsimoje
redakcijoje arba būti dingęs be žymos. e-tar skelbia visas suvestines redakcijas (ir būsimas), todėl kiekvienas
radinys sekamas per jas:

| Išvada | Ką reiškia |
|---|---|
| `broke_later` | dieną prieš galios netekimą nuoroda jau buvo tekste – ji nutrūko vėliau |
| `born_broken` | nuoroda pirmą kartą matoma redakcijoje, kai tikslo jau nebebuvo |
| `removed_without_placeholder` | tikslas buvo ankstesnėje redakcijoje, dingo be žymos „neteko galios“ (dažniausiai įstatymą išdėsčius nauja redakcija) |
| `never_existed` | tikslo nėra nė vienoje perskaitytoje redakcijoje |
| `not_yet_in_force` | tikslas yra tik jau paskelbtoje būsimoje redakcijoje |
| `no_editions` | įstatymas neturi redakcijų sąrašo (tik originalus tekstas) |

Papildomai žymima, jei jau paskelbtoje būsimoje cituojančio įstatymo redakcijoje nuorodos nebėra
(`reference_gone_from`) – įstatymų leidėjas pats ją sutvarkė.

Pastebėti atvejai, kurie pateisina šį žingsnį:

- Pensijų kaupimo įstatymo 21 str. 6 d. (redakcija nuo 2026-01-01) nurodo Papildomo savanoriško pensijų kaupimo
  įstatymo 7¹ straipsnį, kuris atsiranda tik redakcijoje nuo 2028-01-01. Be istorijos patikros tai būtų
  „straipsnio nėra“.
- Valstybės ir savivaldybės įmonių įstatymo 10 str. 2 d. nurodo Valstybės ir savivaldybių turto valdymo,
  naudojimo ir disponavimo juo įstatymo 23¹ straipsnį, kurio nebėra nuo 2026-06-01; cituojančio įstatymo
  redakcijoje nuo 2027-01-01 nuorodos jau nebėra. Taigi trūkumas laikinas, bet šiandien tikras.
- Finansinių priemonių rinkų įstatymo 102 str. nurodo „šio įstatymo 152 straipsnyje nurodytą priežiūrinį
  tikrinimą ir vertinimą“; įstatymas baigiasi 114 straipsniu, o 15² straipsnio antraštė – „Priežiūrinis
  tikrinimas ir vertinimas“. Tai pamestas viršutinis indeksas suvestinėje redakcijoje.

### 2.9. Galutinis derinimo paleidimas

Paleidimas `out/dev-07` (2026-12-11 11:54). Visi 908 tekstai atsisiųsti 11:07–11:53, nesėkmių 0.
Manifestas (`out/dev-07/manifest.json`): atsisiųstų puslapių rinkinio SHA-256 `c18656db…7d92e3`,
radinių failo `3d1ab025…decb4e`, sąrašo `379c1354…615c58b`, kiekvieno kodo failo maišos kodas atskirai.

**Imties aprašas** (`out/corpus_description.json`; radiniai čia neskaičiuojami ir neskaitomi):

| | dev | test |
|---|---|---|
| Įstatymų | 351 | 557 |
| iš jų su suvestine redakcija / tik originalus tekstas | 242 / 109 | 372 / 185 |
| Puslapių be blokų | 39 | 49 |
| Dviejų skaičiavimų patikra sutampa | 331 | 528 |
| Be straipsnių (trumpi aktai) | 19 | 28 |
| Straipsnių (iš jų netekusių galios) | 10 277 (237) | 15 465 (285) |
| Dalių / punktų | 44 037 / 29 589 | 60 303 / 37 893 |
| Netekusių galios skirsnių | 17 | 12 |

**Nuorodų apskaita (dev).** Rasta 21 262 nuorodos; patikrinta 18 138 (85,3 %). Neatpažintų struktūros žodžių
liekana – 240. Nepatikrinta:

| Priežastis | Nuorodų |
|---|---|
| ES ar tarptautinis aktas (`foreign`) | 1 279 |
| Jokio rodiklio (`bare`) | 862 |
| Tekstas senesnis už dabartinį to pavadinimo aktą (→ D klasė) | 236 |
| Sutrumpintas pavadinimas („Statuto“, „Kodekso“) | 171 |
| Keičiančio įstatymo pavadinimas, ne nuoroda | 164 |
| Pavadinimas neatpažintas | 110 |
| Numeris su raide (ES aktų stilius) | 105 |
| Konstitucija | 77 |
| Pavadinimas dviprasmis | 70 |
| „Šio kodekso“ ne kodekse ir pan. | 15 |
| Anafora | 13 |
| Pavadinimas atitinka tik negaliojantį įstatymą (→ B klasė) | 9 |
| Kita (keistos grandinės, taikinys be straipsnių) | 13 |

Rodikliai: „šio straipsnio“ 8 217, „šio įstatymo“ 7 920, pavadinimas 2 173, ES/tarptautinis 1 380, be rodiklio
886, „šios dalies“ 425, sutrumpinimas 171, Konstitucija 77, anafora 13 (iš jų paveldėtų iš ankstesnės grandinės – 1 218).

**Radiniai (dev).**

| Klasė | tvirtas | kandidatas | informacija |
|---|---|---|---|
| A1 | 6 | 10 | |
| A2 | 11 | 52 | |
| C1 | 0 | 5 | |
| C2 | 18 | 14 | |
| B | | 9 | |
| D | | 271 | |
| G1 | | 13 | |
| G2 | | | 27 |
| E1 | 1 | | |
| E2 | | | 13 |

Tvirti A ir C radiniai: **35 (nuorodos ir taikinio poros) 20-yje įstatymų**. Visi išvardyti `out/dev-07/report.md`
su sakiniu, taikiniu ir nuorodomis į e-tar. Istorijos išvados:

| Išvada | Kiek | Pavyzdys |
|---|---|---|
| `removed_without_placeholder` | 17 | Lietuvos banko įst. 8 str. 3 d. → Viešojo administravimo įst. 15 str. 5 d. (nėra nuo 2020-11-01) |
| `never_existed` | 6 | Priešgaisrinės saugos įst. 18 str. 1 d. → „šio straipsnio … 8 dalyse“ |
| `broke_later` | 5 | Seimo statuto 172 str. 11 d. → 3 d. (neteko galios 2026-04-10) |
| `born_broken` | 4 | Investicijų įst. 15¹ str. → 15³ str. (nėra nuo 2024-12-01, nuoroda įrašyta tą pačią dieną) |
| `no_editions` | 2 | Finansų rinkos priežiūros sistemos pertvarkos įst. → Biudžetinių įstaigų įst. 15 str. 7 ir 8 d. |
| `not_yet_in_force` | 1 | Pensijų kaupimo įst. 21 str. 6 d. → PSPKĮ 7¹ str. (nuo 2028-01-01) |

Trims iš 35 tikėtina priežastis – pamestas viršutinis indeksas (152 → 15², 21 → 2¹, 22 → 2²).
Keturiems būsimoje redakcijoje (nuo 2027-01-01) nuorodos jau nebėra.

Kandidatų priežastys: `needs_lawyer` 236, `citing_law_spent` 227, `predecessor_window` 35, `ctx_final` 28,
`missing_mixed` 26, `ctx_entry` 25, `citing_structure` 21, `missing_none` 17, `inherited_designator` 15,
`ctx_repeal` 11, `range_endpoint` 10, `law_level` 9, `word_ordinal` 6, `citing_law_irregular` 5, `ctx_dated` 4,
`target_seen_in_text` 2, `target_structure` 2.

Istorijos patikra paleista ir visiems 81 A bei C klasės kandidatui (iš viso 116 radinių, klaidų 0; tam
perskaitytos 666 ankstesnės ir būsimos redakcijos iš 60 įstatymų, `data/editions/`). Kandidatų išvados:
`removed_without_placeholder` 34, `never_existed` 21, `born_broken` 11, `broke_later` 11, `not_yet_in_force` 2
(Akcinių bendrovių įst. → 26² str., nuo 2030-01-10; Aplinkos apsaugos įst. → 94 str. 2 d., nuo 2027-01-01),
`no_editions` 2.

**Sėtų klaidų bandymas** (`out/dev-07/mutation.json`; po 5 atsitiktines vidines nuorodas įstatyme, sėkla 1).
Cituojamas galiojantis straipsnis ar dalis dirbtinai pažymimas netekusiu galios; taikinys randamas tiesiogiai,
nenaudojant tikrintuvo logikos. Iš 1 105 pasėtų klaidų 259 įstatymuose: tvirtu radiniu pažymėta 886 (80,2 %),
kandidatu 218 (19,7 %), nepastebėta 1 (0,1 %; „šio kodekso“ įstatyme, kuris nėra kodeksas). Kandidatais tapo
dėl: vienkartinio akto 76, nepatikimos struktūros 65, baigiamųjų nuostatų 58, įsigaliojimo konteksto 48,
paveldėto rodiklio 40. Tai matuoja tik tikrintuvo jautrumą nuorodoms, kurias gramatika perskaito; nuorodų,
kurių gramatika nemato, ir nuorodų į kitus įstatymus šis bandymas neapima.

**Ką šie skaičiai reiškia ir ko nereiškia.** Jie aprašo įrankio elgesį derinimo dalyje, kurios radiniai buvo
žiūrimi. Tai nėra klaidų Lietuvos įstatymuose įvertis. 35 tvirti radiniai mašinos požiūriu atitinka visas
protokolo 5 skyriaus sąlygas; ar jie yra trūkumai teisine prasme – nevertinta.

### 2.10. Kas nepadaryta ir žinomi ribotumai

1. **Teisininkas nepatvirtino nė vieno radinio ir nė vienos apibrėžties.** Klausimai – protokolo 9 skyriuje.
2. **Testo dalis neliesta**, todėl tikslumo (kiek „tvirtų“ radinių yra tikri) ir aprėpties įverčių dar nėra.
3. Priedai (įstatymų priedų tekstas) neskenuojami.
4. Netikrinamos nuorodos į ES ir tarptautinius aktus, Konstituciją, nuorodos su sutrumpintu pavadinimu
   („Statuto 33 straipsnio“), nuorodos be jokio rodiklio, neatpažinti ir dviprasmiai pavadinimai.
5. Lyginama su **e-tar suvestine redakcija**, kurią rengia registro tvarkytojas. Jei suvestinėje yra redakcinė
   klaida (pvz., pamestas indeksas), ji gali būti ne Seimo priimtame tekste. Kiekvienam tokiam radiniui reikia
   atsiversti keičiančio įstatymo originalą – tai kito žingsnio darbas.
6. Istorijos patikra remiasi tuo pačiu parseriu; seni puslapiai be blokų skaitomi silpniau.
7. Dviejų skirtingų gamintojų DI patikra ir aklas teisininko mėginys (5 žingsnis) dar nedaryti.
8. Kodeksų įsigaliojimo datų lentelė surašyta ranka.
9. G1 radinyje dar nepažymima, kad viena iš dviejų kopijų yra tik žyma „neteko galios“ (tokių 5 iš 13) –
   teisininkui tai matyti tik atsivertus puslapį.
10. `report.py` formuluotė pataisyta jau po `dev-07` paleidimo, todėl jo maišos kodas manifeste senesnis.
    Radinius lemiantys failai (`parse.py`, `refs.py`, `check.py`, `run_check.py`) po paleidimo nekeisti.

### 2.11. Sąžiningumo pastabos

- Derinimo dalies radiniai buvo žiūrimi daug kartų; taisyklės keistos pagal juos. Tai leistina tik derinimo dalyje.
- Testo dalies įstatymų **radiniai nebuvo nei skaičiuojami, nei žiūrimi**. Testo įstatymų tekstai skaitomi
  tik tada, kai į juos nurodo derinimo įstatymas (manifeste – `laws_read_as_targets_only`).
- Visi skaičiai šiame žurnale – iš derinimo dalies ir aprašo įrankio būseną, ne įstatymų kokybę.

## 3. Bandomasis etapas (2026-12-11): visos klasės ir visi tikrinimo žingsniai ant vienos srities

### 3.1. Kodėl ir kokia apimtis

Pirmas raundas (2 skyrius) apėmė tik formalias nuorodų klaidas. Tikslas dabar – mažas, bet pilnas bandymas: visos klasės
(ir gilesnės), visi tikrinimo žingsniai (istorija, kilmė, kortelės, du tikrintojai, ginčų sprendimas), kad prieš didįjį
paleidimą būtų matyti, kas veikia, o kas ne. Teisininkas prie šio etapo dar neprisijungęs.

**Sritis – finansų sektorius, ne Baudžiamasis kodeksas.** BK buvo svarstytas ir atmestas dėl trijų priežasčių:
juo nesiremia poįstatyminiai aktai (nebūtų ką tikrinti S1 klasei), jame beveik nėra institucijų ir sąvokų apibrėžimų per
kitus įstatymus (S4, S5), ir jis jau buvo skaitytas ranka žvalgybos etape. Finansų sektoriaus įstatymai tankiai nurodo
vienas kitą, dažnai keičiami (daug redakcijų S2 ir S3 klasėms), turi vieną aiškų poįstatyminių aktų leidėją (Lietuvos banką)
ir dvi 2012 m. panaikintas priežiūros institucijas.

**Įstatymai.** Iš 45 įstatymų, kurių pavadinime yra finansų sričiai būdingas žodis, ranka atrinkti 29 (atmesti atsitiktiniai
sutapimai, pvz., „biudžetinių įstaigų darbuotojų darbo apmokėjimo“, „mokėjimų vėlavimo prevencijos“). Stulpelis `pilot`
faile `data/corpus.csv`: `fin-dev` – 17 įstatymų iš derinimo dalies, `fin-test` – 12 įstatymų iš testo dalies.
**Tie 12 testo įstatymų nuo šiol sunaudoti**: `run_check` parinktis `test` jų nebeįtraukia, tad neliestoje testo dalyje lieka 545 įstatymai.

**Poįstatyminiai aktai.** Visi 585 registre galiojantys Lietuvos banko (ir jo valdybos) baziniai teisės aktai
(`data/secondary.csv`), padalyti pagal SHA-256(dokumento id) mod 2: derinimui 289, bandymui 296.

### 3.2. Serverio sutrikimas ir ką jis pakeitė

12:54:44 e-tar.lt pradėjo grąžinti HTTP 520. Siuntimo programa tuo metu neturėjo stabdymo taisyklės ir per 10 sekundžių
padarė 40 nesėkmingų užklausų iš eilės – tai įrankio trūkumas. Siuntimas sustabdytas ranka; pavienės bandomosios užklausos
12:55, 12:59 ir 13:01 nepavyko, 13:03 pavyko. Naujoji programa (`pilot_fetch.py`) siunčia vieną užklausą per 2 sekundes ir
sustoja po 5 klaidų iš eilės.

Pasekmės duomenims (svarbu skaitant rezultatus):

- nutarimų atsisiųsta 247 iš 585 (derinimo pusėje 113, bandymo pusėje 134) – **registro sąrašo eilės pradžia, ne atsitiktinė imtis**;
- bandymo pusės įstatymų redakcijos siųstos pagal 110 puslapių biudžetą, pradedant nuo trumpiausių istorijų – todėl S2 ir S3a
  bandymo pusėje patikrinti tik rečiau keisti įstatymai (sąrašas – `data/pilot_editions_fin-test.json`);
- derinimo pusėje pilnas redakcijų istorijas turėjo tik Finansinių priemonių rinkų ir Finansinio tvarumo įstatymai, iš dalies Bankų įstatymas.

### 3.3. Naujos patikros ir kaip jos derintos (tik derinimo pusėje)

Apibrėžtys – protokolo 11 skyriuje. Čia – kas pasirodė pirmą kartą paleidus ir kas dėl to pakeista.
Kiekvienas pakeitimas užrakintas testu (`tests/test_serious.py`, 10 testų; iš viso 32).

| Klasė | Pirmas paleidimas (17 įstatymų) | Kas buvo negerai | Pataisa | Po pataisos |
|---|---|---|---|---|
| S5 | 68 | 58 kartus „Lietuvos banko valdyba“: registre jos aktai nuo 2014 m. užrašomi leidėjui „Lietuvos bankas“, todėl ji atrodo nutilusi | Iš sąrašo išmetami pavadinimai, kurių pirmi du žodžiai sutampa su veikiančios institucijos (išmesta 56, liko 120) | 9 – visi viename įstatyme, kuris pats reglamentuoja tų komisijų likvidavimą; pridėtos žymos `ctx_dated`, `ctx_transitional` |
| S4 | 11 | (a) antrasis įstatymas sąraše priskirtas pirmajai sąvokai; (b) apibrėžimo antraštėje „(toliau – trumpas pavadinimas)“ nukirsdavo sąvoką; (c) tarp sąvokos žodžių įsiterpę žodžiai; (d) „apibrėžiama pagal … dalį“, kai ta dalis nėra apibrėžimas | (a) sakinys kerpamas ties kita „kaip apibrėžta“; (b) abu pavadinimai laikomi sąvoka; (c) žodžiai gali būti ne greta; (d) pakanka, kad sąvokos žodžiai būtų tikslo tekste | 3 (visi – „nepriekaištinga reputacija, kaip ji apibrėžta …“) |
| B2 | – | Atsirado iš S4: nuoroda į sąvoką įstatyme, kuris nebegalioja, pasirodė esanti bendresnė klasė – bet koks nebegaliojančio įstatymo paminėjimas | Atskira patikra visiems pavadinimų paminėjimams be straipsnio (657 atpažinti, 101 neatpažintas) | 10: 5 be abejonių, 5 pažymėti kaip pereinamosios ar netekusių galios sąrašo nuostatos |
| B2 | – | Straipsnio antraštė buvo žinoma tik vienetams, kuriuose yra nuorodų, todėl netekusių galios aktų sąrašas (Bankų įst. 97 str.) nebuvo pažymėtas | Antraštė nustatoma visiems vienetams | testas `test_repeal_list_is_never_a_plain_finding` |
| S1 | 26 iš 113 nutarimų | Preambulė galėjo būti pakeista vėliau nei priimtas nutarimas, tada „senesnis už įstatymą“ išvada būtų klaidinga | Data imama iš pastabos „Preambulės pakeitimai“, jei ji yra | 26 (4 tvirti) |
| S2 | 23 | – (slenksčiai 0,6 ir 0,85 nustatyti prieš pirmą paleidimą ir po jo nekeisti) | – | 23 |
| S3a | 130 | 104 – Finansinių priemonių rinkų įstatymo 2018 m. nauja redakcija (pernumeruoti visi straipsniai, pastabos išvalytos); skyriaus lygio pastabos nepriskirtos straipsniams | Poros, kuriose pasikeitė viso įstatymo redakcijos žyma, praleidžiamos; nauji aktai renkami iš viso puslapio nuorodų | 20 (be aktų tekstų patikros, nes serveris neveikė) |
| S6a / S6b | 3 / 15 | – | – | 3 / 15 |

Preambulės atpažinimas: iš pirmų 150 atsisiųstų nutarimų tekstas iki „nutaria / nusprendžia / įsakau“ rastas 148; du likę – įsakymai su forma „nustatau“, pridėta.

### 3.4. Bandymo pusės paleidimas (`out/pilot-01/`)

Kodas užfiksuotas (`ffa7743`) prieš pirmą kartą paleidžiant bandymo pusę. Manifestas – `out/pilot-01/pilot_manifest.json`
(kodo, įvesčių ir išvesčių SHA-256, atsisiųstų puslapių skaičiai, kurie įstatymai turėjo pilną redakcijų istoriją).

**Kas tikrinta:** 12 bandymo pusės įstatymų; 134 bandymo pusės nutarimai (iš 296; likusių nespėta atsisiųsti);
redakcijų istorija nuo 2015 m. – 9 iš 12 įstatymų (be Draudimo, Centrinių kredito unijų ir Pinigų plovimo prevencijos įstatymų,
kurie turi 23, 29 ir 35 redakcijas ir netilpo į 110 puslapių biudžetą).

| Patikra | Apskaita | Radiniai |
|---|---|---|
| A–G, E (1 raundo klasės) | 2 288 nuorodos, patikrinta 2 093 (91,5 %); nepatikrinta: 137 į ES ir kitus aktus, 50 be įstatymo pavadinimo, 6 su raidėmis, 2 be straipsnio | A1 – 1 kandidatas, C2 – 4 kandidatai, G1 – 1 kandidatas; tvirtų nėra |
| B2 | 481 įstatymo paminėjimas be straipsnio: 429 atpažinti, 52 neatpažinti | 2 |
| S1 | 134 nutarimai, preambulė rasta 133, joje 277 nuorodos, patikrintos 233 | 36 (11 tvirtų, 25 kandidatai) – žr. žemiau |
| S2 | 1 393 paprastos nuorodos į bandomojo rinkinio įstatymus: 659 – tikslo tekstas tas pats; 154 – tikslo redakcija nepasikeitusi; 15 – perrašyta vietoje; 4 – tikslo tada nebuvo; 3 – per trumpas tekstas; 18 – trūksta tikslo redakcijos; 539 – nuorodos atsiradimo datos nepavyko nustatyti (daugiausia trys įstatymai be redakcijų); dar 80 nuorodų praleistos kaip nepaprastos, 38 – į įstatymus už rinkinio ribų | 1 |
| S3a | 95 redakcijos, 79 gretimų redakcijų poros (7 praleistos dėl viso įstatymo naujos redakcijos), 4 174 straipsnių palyginimai, 300 pasikeitusių: 283 su nauju aktu pastabose, 5 paaiškinti pastabose nurodytu aktu | 12 |
| S4 | 100 frazių „kaip apibrėžta“: 30 į ES teisės aktus, 8 bendros formulės, 56 sąvoka rasta, 1 nepatikrinama | 5 (S4a) |
| S5 | 120 institucijų kandidatų sąraše | 1 |
| S6 | 1 511 nuorodų, vedančių į vieną esamą vienetą; 482 su žodžiais „nustatyta tvarka“ ir pan. | S6a – 1, S6b – 8 |

**S1 pagal tai, kas buvo preambulės rašymo dieną** (36 radiniai):

| Dabar | Tada | Skaičius |
|---|---|---|
| nuostatos nėra arba ji neteko galios | tą dieną egzistavo – pagrindas paseno vėliau | 16 |
| nuostatos nėra arba ji neteko galios | tą dieną jau priimta, įsigaliojo netrukus | 4 |
| nuostatos nėra | tos dienos redakcija neįskaitoma (senas puslapis be struktūros) | 8 |
| nuostatos nėra | **tą dieną taip pat nebuvo** | 1 |
| įstatymas nebegalioja | – | 2 |
| preambulė senesnė už dabartinį to pavadinimo įstatymą | – | 5 |

**Pataisa po užfiksavimo (sąžiningumo pastaba).** Pirmą kartą paleidus bandymo pusę, „tą dieną nebuvo“ gavo 13 radinių. Peržiūrėjus
paaiškėjo dvi įrankio klaidos: (a) nutarimai remiasi nuostatomis, kurios priėmimo dieną jau buvo priimtos, bet dar neįsigaliojusios
(pvz., Vartojimo kredito įst. 21¹ str.); (b) senos redakcijos be blokų struktūros nerodo punktų, todėl „nebuvo“ nieko neįrodo.
Abi pataisytos (`in_force_soon_after`, `unreadable_then`) ir liko 1. Tai pakeitimas, padarytas pamačius bandymo pusės rezultatus –
jis nekeičia, kas laikoma radiniu, tik papildomą žymą, bet formaliai bandymo pusė dėl jo nebėra „nematyta“.

**Kilmė (S3b)** patikrinta 46 radiniams įstatymuose: 23 – sakinys toks pat priimtame keičiančiame akte, 2 – pirminiame tekste,
21 – įstatymas išdėstytas nauja redakcija ir kilmė nepatikrinta (tą redakciją priėmęs aktas nesusietas su straipsniu). Nė vieno
atvejo, kai sakinys būtų tik suvestinėje redakcijoje.

**Kortelės:** 95 (72 bandymo pusės radiniai ir 23 S2 radiniai iš derinimo pusės, nes ten buvo vienintelės pilnos dažnai keičiamų
įstatymų istorijos). Antrasis skaitytuvas sakinį savarankiškai rado 89 kortelėse iš 95.

### 3.5. Tikrinimas kortelėmis: du tikrintojai ir trečias ginčams

Tikrintojai – Claude Sonnet ir Claude Haiku agentai (ne API), kiekvienas skaitė tas pačias korteles atskirai, be interneto ir be kitų failų.
Kortelių 95, skirtingų radinių 92: trys S2 radiniai turėjo tą patį identifikatorių kaip ketvirtas (to paties punkto papunkčiai – ta pati
vieta ir tas pats teiginys), todėl sujungiant atsakymus susiliejo į vieną. Klaida pataisyta (į identifikatorių įtrauktas sakinys), bet šio
paleidimo skaičiai – 92 radiniams.

| | Faktas | Trūkumas |
|---|---|---|
| Abu tikrintojai sutarė | 82 iš 92 | 67 iš 92 |
| Coheno kapa | 0,65 | 0,56 |

29 kortelės, dėl kurių nesutarta bent vienu klausimu, atiduotos trečiam tikrintojui (Sonnet, ankstesnių atsakymų nematė).
Galutinė žyma – dauguma iš trijų (`out/pilot-01/verification.json`, skaitoma ataskaita – `out/pilot-01/pilot_report.md`).

| Klasė | Radinių | Faktas: taip / ne / neaišku | Trūkumas: taip / ne / neaišku | Pusė |
|---|---|---|---|---|
| A1 | 1 | 1 / 0 / 0 | 1 / 0 / 0 | bandymo |
| C2 | 4 | 3 / 1 / 0 | 3 / 1 / 0 | bandymo |
| G1 | 1 | 1 / 0 / 0 | 1 / 0 / 0 | bandymo |
| B2 | 2 | 2 / 0 / 0 | 2 / 0 / 0 | bandymo |
| S1 | 36 | 36 / 0 / 0 | 31 / 0 / 5 | bandymo |
| S2 | 21 | 10 / 11 / 0 | 9 / 12 / 0 | 20 derinimo, 1 bandymo (atmestas) |
| S3a | 12 | 12 / 0 / 0 | 0 / 7 / 5 | bandymo |
| S4a | 5 | 2 / 0 / 3 | 0 / 2 / 3 | bandymo |
| S5 | 1 | 1 / 0 / 0 | 0 / 1 / 0 | bandymo |
| S6a | 1 | 1 / 0 / 0 | 0 / 1 / 0 | bandymo |
| S6b | 8 | 8 / 0 / 0 | 0 / 8 / 0 | bandymo |
| **Iš viso** | **92** | 77 / 12 / 3 | **47 / 32 / 13** | |

Tikrintojų patvirtinti radiniai (visi – DI žymos, ne teisininko išvados):

- **A1** Pinigų plovimo ir teroristų finansavimo prevencijos įst. 19 str. 7 d. → to paties įstatymo 9 str. 1 d. 6 p., kuris neteko galios nuo 2026-01-01.
- **C2** Draudimo įst. 31¹ str. 1 d. → Lietuvos banko įst. 43⁷ str. 1 d. 2, 3 ir 4 p.; dabar ta dalis punktų neturi.
- **G1** Mokėjimų įst. 2 str. – dvi galiojančios dalys numeriu 65.
- **B2** Draudimo įst. 161 str. 4 d. mini Turto ir verslo vertinimo pagrindų įstatymą (negalioja nuo 2026-05-01); Mokėjimo įstaigų įst. 41 str. 1 d. – Įmonių bankroto įstatymą (negalioja nuo 2020-01-01).
- **S1** 31 nutarimo preambulės nuoroda; tipinis atvejis – Lietuvos banko įst. 42 str. 3 d. 1 p. (2012–2017 m. nutarimai), kurio dabartinėje redakcijoje nėra.
- **S2** (derinimo pusė) Bankų įst. 75² str. 1–6 d. nurodo „67 straipsnio 3 dalyje“ nustatytas priemones; 2018-04-28 redakcijoje jos buvo 3 dalyje, dabar – 4 dalyje, o 3 dalis nustato nurodymų pagrindus.
  Finansinio tvarumo įst. 46 str. 1 d. 13 p. ir 62 str. 2 d. nurodo Finansinių priemonių rinkų įst. 10 str. (akcijų įsigijimas); dabar tai 11 str., o 10 str. – apie visuotinį susirinkimą.
  Finansinių priemonių rinkų įst. 76 str. 3 d. nurodo „1 dalies 3 punkte“ (išklotinė); po 2025-07-01 tai 4 punktas.

### 3.6. Ką tikrinimas parodė apie patį įrankį

| Radinys | Ką tai reiškia |
|---|---|
| **S2: 11 iš 21 atmesta, visi vieno modelio.** Nuorodos į Finansinių priemonių rinkų įst. 14 str. 2 d.: ankstesnis tekstas („…išskyrus nurodytas 3, 4 ir 6 dalyse, … 730 tūkstančių eurų“) panašiausias į dabartinę 4 dalį („…išskyrus 2, 3 ir 5 dalyse nurodytas, … 150 tūkstančių eurų“), bet pagal turinį jį atitinka dabartinė 2 dalis (750 tūkstančių eurų) | Teksto panašumas nėra turinio tapatumas. Prieš didįjį paleidimą S2 turi lyginti ir skaičius (sumas, terminus): jei jie skiriasi, tekstas neperkeltas. Protokolo pavyzdys pakeistas į tikrintojų patvirtintą, šis paliktas kaip neigiamas |
| **S2 bandymo pusėje – 1 radinys, atmestas.** Visi 9 patvirtinti – iš derinimo pusės | S2 tikslumo neliestuose duomenyse šis etapas neišmatavo. Slenksčiai po pirmo paleidimo nekeisti, bet formaliai tai derinimo duomenys |
| **C2: 1 iš 4 – įrankio klaida.** Nuoroda į Civilinio kodekso 6.923 straipsnį patikrinta pagal kodekso patvirtinimo įstatymą, ne pagal kodeksą | Straipsnių numeriai su tašku (6.923) – nepadengtas atvejis; taisyti prieš didįjį paleidimą ir užrakinti testu |
| **S3a: 0 iš 12 patvirtinta** (7 atmesti kaip etapais įsigaliojantys pakeitimai, 5 neaiškūs) | Gretimų redakcijų palyginimas be keičiančio akto įsigaliojimo nuostatų skaitymo neatskiria klaidos nuo etapinio įsigaliojimo. Tokia, kokia yra, ši patikra į didįjį paleidimą neina |
| **S6b: 0 iš 8, S6a: 0 iš 1, S5: 0 iš 1** | Abipusės nuorodos finansų įstatymuose įprastos ir nekenksmingos. Šios klasės čia nieko nerado; ar verta jas palikti, spręsti po antros srities |
| **S4a: 0 iš 5** (2 atmesti, 3 neaiškūs); dviejose kortelėse „sąvoka“ buvo sakinio nuotrupa („eigą nepriekaištingą reputaciją ir nešališkumą“) | Sąvokos išskyrimas iš sakinio vidurio nepatikimas; S4 palikti tik formai „Sąvoka – kaip ji apibrėžta X įstatyme“ |
| **S1: 31 iš 36 patvirtinta, bet 16 iš jų pagrindas tiesiog paseno** (priėmimo dieną nuostata egzistavo), o tik 1 atveju jos nebuvo ir tada | Ar pasenęs preambulės pagrindas yra „klaida“, – teisės klausimas (klausimas teisininkui). Tikrintojai jį žymėjo „taip“ pagal kortelės taisyklę, o ne pagal teisinį vertinimą |
| **Identifikatorių sutapimas** (3 radiniai susiliejo) | Pataisyta; rasta tik todėl, kad tikrintojas pranešė apie pasikartojantį id |
| Antrasis skaitytuvas sakinio nerado 6 kortelėse iš 95 | Tose kortelėse tikrintojas matė tik įrankio ištrauką – nepriklausomumo ten nebuvo |

**Kaina.** Septyni agentai (3 Sonnet, 3 Haiku, 1 Sonnet ginčams) sunaudojo apie 0,9 mln. žetonų 92 radiniams – maždaug po 110–160 tūkst. agentui,
iš kurių didžioji dalis yra agento aplinkos, ne kortelių tekstas (kortelės – apie 55 tūkst. žetonų). Tūkstančiams radinių šis būdas per brangus;
didžiajam paleidimui reikia tiesioginių API užklausų arba Haiku pirmam skaitymui ir Sonnet tik ginčams.

### 3.7. Kas šiame etape nepadaryta

1. Teisininkas nieko netikrino. Visos žymos – dviejų kalbos modelių.
2. Istorijos patikra (`history.py`) penkiems bandymo pusės A/C kandidatams nepaleista: ji skaito daug redakcijų, o serveris tą valandą buvo nestabilus.
3. Nutarimų patikrinta 134 iš 296 bandymo pusėje, ir tai sąrašo pradžia, ne atsitiktinė imtis.
4. S2 ir S3a bandymo pusėje – tik 9 rečiau keisti įstatymai iš 12.
5. Priedai neskaityti; poįstatyminių aktų tikrinta tik preambulė, ne visas tekstas.
6. Sėtų klaidų bandymas naujoms klasėms nedarytas – kiek jos praleidžia, nežinoma.
7. Kiti leidėjai (ministerijos, Vyriausybė) nebandyti; preambulės taisyklės derintos tik Lietuvos banko nutarimams.

### 3.8. Rankinės peržiūros puslapis ir rikiavimas pagal rimtumą

`out/pilot-01/review.html` (kuria `ltlaw/review.py`) – visos 95 kortelės viename puslapyje: oficialaus teksto ištraukos, nuoroda į e-tar.lt,
tikrintojų atsakymai ir vieta savo vertinimui (faktas, trūkumas, pastaba). Puslapiui nereikia tinklo; žymos laikomos naršyklėje ir
išsaugomos į failą tokiu pat formatu, kokį skaito `verify.py`, todėl žmogaus vertinimas gali būti įskaičiuotas kaip dar vienas tikrintojas.

Kortelės surikiuotos taip: (1) tikrintojų išvada – patvirtinti, neaiškūs, atmesti; (2) grupėje – pagal tai, kiek trūkumas keičia tai,
ką sako teisės aktas; (3) tame pačiame lygyje pirmi tie, dėl kurių abu tikrintojai sutarė be trečio.

| Vieta | Lygis | Klasės | Patvirtinta kortelių |
|---|---|---|---|
| 1 | Suvestinė redakcija pasikeitė be keičiančio akto | S3a | 0 |
| 2 | Nuoroda veda į kitą turinį | S2 | 12 (visos iš derinimo pusės) |
| 3 | Nuoroda į nuostatą, kurios nėra arba kuri neteko galios | A, C | 4 |
| 4 | Du vienetai tuo pačiu numeriu | G, E | 1 |
| 5 | Sąvoka apibrėžiama per įstatymą, kuriame jos nėra | S4 | 0 |
| 6 | Įstatymas mini nebegaliojantį įstatymą | B, B2, D | 2 |
| 7 | Nutarimo teisinio pagrindo nebuvo jau priėmimo dieną | S1 | 1 |
| 8 | Nutarimo pagrindas – nebegaliojantis įstatymas arba galios netekusi nuostata | S1 | 4 |
| 9 | Nutarimo pagrindo nuostatos dabartinėje redakcijoje nebėra | S1 | 26 |
| 10 | Minima institucija, kuri nebeleidžia teisės aktų | S5 | 0 |
| 11 | Nuoroda į save arba abipusis nukreipimas | S6 | 0 |

**Ši tvarka yra autorių siūlymas, ne išmatuotas dydis.** Ji remiasi viena prielaida: blogiausia klaida ta, kurios skaitytojas nemato
(norma atrodo tvarkinga, bet reiškia kita), o mažiausia – ta, kuri matoma ir nieko nekeičia. Teisininkas gali tvarką pakeisti;
straipsnyje ji turėtų būti pateikta kaip klasifikacija, o ne kaip rezultatas.

### 3.9. Pataisos po bandomojo etapo (protokolas v0.3)

**1. S2 lygina sumas ir terminus.** Jei ankstesniame nurodytos vietos tekste ir „perkeltame“ tekste abiejuose yra sumų ar terminų
(skaičius su vienetu: eurai, tūkstančiai, procentai, dienos, mėnesiai, metai) ir jie skiriasi, tai laikoma kita nuostata: radinys lieka
faile „info“ lygmeniu su žyma `amounts_differ` ir tikrintojams nesiunčiamas. Straipsnių, dalių, punktų numeriai ir datos sumomis nelaikomi.

Tie patys duomenys perleisti su pataisytu kodu (`out/pilot-v03-dev/`, `out/pilot-v03-test/`, be tinklo):

| | Prieš | Po |
|---|---|---|
| S2 kandidatai, derinimo pusė | 23 | 14 (ir 10 „info“) |
| S2 kandidatai, bandymo pusė | 1 | 0 (ir 1 „info“) |
| Iš 11 nuleistų į „info“ – tikrintojų atmesti | | 11 |
| Iš tikrintojų patvirtintų – prarasta | | 0 |

Išlygos: taisyklė išvesta iš vieno modelio (viena nuostata, Finansinių priemonių rinkų įst. 14 str. 2 d., cituojama 11 kartų), todėl jos
nauda matuotina tik naujuose įstatymuose. Kaina: jei nuostata ir perkelta, ir jos suma pakeista, radinys nueis į „info“ – todėl „info“
radiniai netrinami ir vėliau gali būti peržiūrėti imtimi.

**2. Klaida buvo įrodymų kortelėje, ne tikrintuve (3.5–3.6 skyrių pataisa).** 3.6 skyriuje parašyta, kad nuoroda į Civilinio kodekso
6.923 straipsnį „patikrinta pagal kodekso patvirtinimo įstatymą“. Tai netiesa. Tikrintuvas nuorodą išsprendė teisingai (kodekso segmentas,
6.923 str.) ir teisingai nustatė, kad 2 dalies nėra. Suklydo kortelių **antrasis skaitytuvas**: jo straipsnio antraštės šablonas nepriėmė
numerio su tašku, todėl kortelėje buvo parašyta „Straipsnio antraštės puslapyje NĖRA (iš viso antraščių: 51)“ – 51 yra patvirtinimo
įstatymo straipsniai. Tikrintojai iš tokios kortelės pagrįstai nusprendė, kad įrankis žiūrėjo ne į tą aktą.

Oficialiame puslapyje 6.923 straipsnis nuo 2013-05-07 (įstatymas Nr. XII-239) yra vienas nenumeruotas sakinys, o Atsiskaitymų baigtinumo
mokėjimo ir vertybinių popierių atsiskaitymo sistemose įstatymo 7 str. 2 d. tebenurodo „6.923 straipsnio 2 dalyje nurodytą eiliškumą“.

Kas padaryta: antrasis skaitytuvas priima kodeksų numerius ir straipsnio antraštės nebelaiko dalimi; kai adresas yra kodekse, kortelėje
rašomas kodekso, o ne jį patvirtinusio įstatymo pavadinimas. Visos 95 kortelės sugeneruotos iš naujo laikiname aplanke – skiriasi tik ši viena.
Ji išleista iš naujo (`cards/recheck-01.md`); pagal naują protokolo taisyklę ankstesni trys balsai dėl jos nebegalioja (failuose jie palikti).
Nauji atsakymai: Sonnet – taip / taip, Haiku – neaišku / neaišku, trečias – taip / taip. Galutinė žyma: **patvirtinta**.

Pataisyta suvestinė: C2 – 4 iš 4; iš viso 92 radiniai: **48 patvirtinti, 31 atmestas, 13 neaiškių** (buvo 47 / 32 / 13); faktas neteisingas
11 kartų (buvo 12), ir visi 11 – ta pati S2 priežastis. Pamoka: atmestas radinys gali reikšti kortelės, o ne įrankio klaidą, todėl
atmestuosius taip pat reikia tikrinti imtimi (protokole tai jau numatyta teisininkui).

**3. Naujas kandidatas, tikrintojų dar neskaitytas.** Perleidus derinimo pusę atsirado vienas naujas S2 radinys, nes nuo pirmo paleidimo
diske padaugėjo redakcijų: Finansinio tvarumo įst. 101 str. 8 d. skundimui taiko „Lietuvos banko įstatymo 43⁵ straipsnio nuostatas“.
2018-06-15 redakcijoje 43⁵ straipsnis buvo „Lietuvos banko sprendimų, veiksmų (neveikimo) apskundimas“; dabar taip vadinasi 43⁶ straipsnis
(antraštes abiejose redakcijose perskaitė ir antrasis skaitytuvas). Tai dera su patvirtintu Draudimo įst. 31¹ str. radiniu (nuoroda į
43⁷ str. 1 d. punktus, kurių nebėra): Lietuvos banko įstatymo straipsniai po 43⁴ buvo pernumeruoti, o nuorodos kituose įstatymuose liko.

**4. Kas sąmoningai nekeista.** S3a, S4, S5, S6 ir S1 lieka kaip buvę. Sprendimas (projekto vadovo, 2026-12-11): iš 12–36 radinių vienoje
srityje klasių neišjungiame ir nesiauriname; pirmenybė – rasti daugiau tikrų trūkumų, net jei kartu bus daugiau klaidingų radinių,
nes juos atsijoja tikrinimo žingsnis. Kaina – daugiau kortelių tikrintojams.

**5. Kaina.** Vienos kortelės pakartotinis tikrinimas trimis agentais kainavo apie 254 tūkst. žetonų (po ~84 tūkst. agentui), beveik
viskas – agento aplinka. Agentai apsimoka tik pilnomis kortelių partijomis.

### 3.10. Puslapių saugykla (2026-12-11)

Priežastis: diske, kuriame yra projektas, liko 0,5 GB, o pilnam paleidimui reikės apie 3–8 GB nesuspaustų puslapių (vertinimas).

Kas padaryta: puslapiai laikomi atskirame aplanke kitame diske, suspausti gzip (`ltlaw/store.py`); git saugykloje, kaip ir anksčiau,
lieka tik jų SHA-256 ir redakcijų sąrašai. Maišos kodas visada skaičiuojamas nuo serverio atsiųstų baitų, ne nuo suspausto failo.
Naujas puslapis pirmiausia įrašomas laikinu vardu, perskaitomas atgal ir tik tada pervadinamas – nutrūkęs siuntimas nepalieka
failo, kuris atrodytų kaip puslapis. Jei puslapių aplanko nėra (pvz., atjungtas diskas), įrankis sustoja su klaida, o ne elgiasi
taip, lyg nieko nebūtų atsisiųsta.

| | |
|---|---|
| Perkelta puslapių | 2 014 (908 galiojančios redakcijos, 810 ankstesnių redakcijų, 247 nutarimai, 49 keičiantys aktai) |
| Dydis | 735 MB → 95 MB (7,7 karto) |
| Kiekviena kopija sulyginta su originalu prieš jį šalinant | 2 014 iš 2 014 |
| Sutampa su įrašytu SHA-256 (kur jis yra) | 1 204 iš 1 204 |
| Gilesnės patikros, bandymo pusė, skaitant iš naujos vietos | `serious.jsonl` ir metrika sutampa baitas į baitą (54 radiniai) |
| Kilmės patikra | `origin.jsonl` sutampa baitas į baitą (46 eilutės) |
| Kortelės | sutampa visos, išskyrus vieną jau žinomą (3.9 skyriaus 2 punktas) |
| Testai | 41 praeina (3 nauji – saugyklai) |

Išlyga: ankstesnių redakcijų puslapiams (810) SHA-256 iki šiol nebuvo įrašomas, todėl jų tapatumas patikrintas tik lyginant
kopiją su originalu perkėlimo metu. Prieš didįjį paleidimą reikia pradėti įrašyti ir jų maišos kodus.

### 3.11. Baudžiamasis kodeksas – vienas kodeksas per visą grandinę (2026-12-11)

Kodeksas yra derinimo pusėje, todėl jo rezultatai į tikslumo matavimą neįeina; `corpus.csv` jis pažymėtas rinkiniu `bk-dev`. Rezultatai – `out/bk-01/`.

**Siuntimas.** 69 redakcijos (paskutinė iki 2015 m. ir 68 nuo 2015 m.), iš jų 63 atsisiųstos dabar: viena užklausa per 2 s, apie 3 min.,
nė vienos klaidos. Dar 4 priimti aktai (2 – redakcijų palyginimui, 1 – kilmės patikrai, 1 – perskaitytas ranka, žr. toliau).

| Patikra | Kas tikrinta | Radiniai |
|---|---|---|
| Nuorodos (A, C, B, D), numeracija (G), korektūra (E) | 398 nuorodos, iš jų 316 patikrintos iki vieneto | 2 kandidatai |
| Perkeltas tekstas (S2) | 196 nuorodos: 192 – tas pats tekstas, 2 – perrašyta vietoje | 0 |
| Sąvokos (S4), institucijos (S5), nuorodos ratu (S6), minimi įstatymai (B2) | 4 sąvokų nuorodos, 7 pavedimo ryšiai, 24 atpažinti įstatymai | 0 |
| Redakcijų palyginimas (S3a) | 67 redakcijų poros, 26 154 straipsnių palyginimai, 446 pasikeitę straipsniai: 445 su nauju keičiančiu aktu pastabose, 1 paaiškintas perskaičius aktą | 0 |

**Du radiniai ir tikrintojų išvados.**

1. *266¹ straipsnyje dvi dalys pažymėtos numeriu 4* (G1). Pirmoji – kvalifikuota veika (laisvės atėmimas nuo septynerių iki dvylikos metų),
   antroji – „Už šiame straipsnyje numatytas veikas atsako ir juridinis asmuo“. Redakcijoje nuo 2025-10-18 dalys buvo 1, 2, 3, 4; nuo 2025-12-16 – 1, 2, 3, 4, 4.
   Tikrintojai: faktas – taip / taip, trūkumas – taip / taip. **Patvirtinta.**
   Papildomai perskaičiau priimtą įstatymą Nr. XV-655 (2025-12-11): jo 6 straipsnis papildo 266¹ straipsnį nauja 3 dalimi ir nustato
   „Buvusią 266¹ straipsnio 3 dalį laikyti 4 dalimi“; apie buvusią 4 dalį nieko nepasakyta. Tame pačiame įstatyme 260¹ straipsniui parašyta
   „Buvusias 260¹ straipsnio 5, 6 ir 7 dalis laikyti atitinkamai 6, 7 ir 8 dalimis“. Taigi dvigubas numeris atėjo iš priimto įstatymo, ne iš suvestinės
   redakcijos rengimo. Šis skaitymas atliktas ranka, kortelėje jo nėra, tikrintojai jo nematė.
2. *81 straipsnio 2 dalis nurodo „90–94 straipsnių nuostatas“, o 94 straipsnis neteko galios nuo 2012-07-01* (A1, įrankio abejonė „intervalo galas“).
   Istorijos patikra: nuoroda senesnė už panaikinimą (iki 2012-01-07 redakcijos ji buvo teisinga). Tikrintojai: faktas – taip / taip, trūkumas – neaišku / neaišku
   (intervalas tebeapima galiojančius 90–93 straipsnius). **Faktas patvirtintas, ar tai taisytina – neaišku.**

**Kortelės klaida ir pakartotinis tikrinimas.** Pirmoje G1 kortelėje nebuvo teiginio, buvo klaidinanti eilutė „Sakinio antrasis skaitytuvas NERADO“
(numeracijos radinys sakinio neturi) ir tik pirma kiekvienos dalies pastraipa – kodekse dalį sudaro dvi pastraipos (veika ir sankcija). Iš tokios kortelės
tikrintojai atsakė: faktas – taip / neaišku, trūkumas – neaišku / neaišku. Kortelių kodas pataisytas (teiginys, numerių seka, kiekvienas vienetas visas su
registro pastabomis), kortelė išleista iš naujo (`cards/recheck-01.md`), ankstesni balsai negalioja. Tai jau antras kartas (žr. 3.9), kai silpna vieta buvo
kortelė, o ne tikrintuvas; bandomojo etapo G1 kortelė (Mokėjimų įst. 2 str.) buvo sudaryta senuoju būdu ir nekeista.

**Rasta klaida įrankyje (dar nepataisyta).** `consol.py` šablonas `LINK_RE` ieško nuorodų pavidalo `legalAct/<id>`, o oficialiuose puslapiuose jos yra
`legalAct.html?documentId=<id>`: 60 atsitiktinių redakcijų puslapių – 0 pirmo pavidalo ir 7 138 antro. Todėl S3a atsarginis žingsnis „aktai, naujai atsiradę
puslapyje“ niekada neveikė, ir dalis bandomojo etapo S3a kandidatų (12: 0 patvirtintų, 5 neaiškūs, 7 atmesti) gali būti šios klaidos padarinys.
Baudžiamojo kodekso rezultatui tai įtakos neturi (nepaaiškintų pakeitimų nebuvo). Taisymas keičia S3a elgseną, todėl jo poveikį reikia išmatuoti atskirai.

**Kiti pakeitimai.** (a) Kiekvienam redakcijos puslapiui dabar įrašomas SHA-256 (`data/editions/<aktas>/sha256.json`); 873 anksčiau atsisiųstiems
puslapiams jis įrašytas pagal tai, kas saugoma dabar (ne atsisiuntimo akimirką). Visi 2 077 puslapiai sutampa su įrašytu kodu. (b) Tarpas tarp užklausų – 2 s
visur, ne tik bandomojo etapo siuntime. (c) Priimtų aktų siuntimas pagal poreikį sustoja po 5 nesėkmių iš eilės.

**Kaina.** Keturi tikrintojų paleidimai – apie 344 tūkst. žetonų dviem kortelėms (iš jų pusė – dėl pakartotinio tikrinimo). Patikrų skaičiavimas – kelios minutės.

**Ką tai sako apie visą paleidimą.** Vienas didelis, prižiūrimas kodeksas davė 2 kandidatus iš 398 nuorodų; 29 finansų sektoriaus įstatymai – 92. Iš vieno
kodekso apie kitus spręsti negalima, bet radinių tankis kodeksuose greičiausiai mažesnis nei tarpusavyje tankiai besicituojančiuose sektoriniuose įstatymuose.

### 3.12. S3a pataisa ir permatavimas; ar kodekse kas nors praleista (2026-12-11)

**Pataisa.** `consol.py` dabar atpažįsta nuorodas į keičiančius aktus tokiu pavidalu, koks yra puslapiuose (`legalAct.html?documentId=<id>`), todėl
S3a atsarginis žingsnis „ar pasikeitęs tekstas yra akte, kuris naujai atsirado šios redakcijos puslapyje“ pradėjo veikti. Pridėtas testas su abiem pavidalais.

**Permatavimas** tais pačiais duomenimis (`out/pilot-s3a/`; „prieš“ – ta pati programa su išjungtu šiuo žingsniu, „po“ – pataisyta; papildomai atsisiųsti 3 priimti aktai):

| | Prieš | Po | Dingo | Atsirado |
|---|---|---|---|---|
| Derinimo pusė (9 įstatymai, 76 redakcijų poros) | 16 | 12 | 4 | 0 |
| Bandymo pusė (12 įstatymų, 79 redakcijų poros) | 12 | 11 | 1 | 0 |

„Prieš“ rinkiniai sutampa su pirminių paleidimų rinkiniais (tie patys identifikatoriai). Visi 5 dingę kandidatai turėjo žymą „nėra akto, kurį būtų galima
patikrinti“; dabar jų naujas tekstas rastas priimtame akte. Keturi – Finansinio tvarumo įstatymo 116–119 straipsniai (redakcija nuo 2022-12-01), vienas –
Transporto priemonių valdytojų civilinės atsakomybės privalomojo draudimo įstatymo 44 straipsnis (tikrintojų žyma buvo „faktas taip, trūkumas neaišku“).

Išvada: klaida paaiškina tik nedidelę dalį klaidingų S3a radinių (5 iš 28). Iš 11 likusių bandymo pusės kandidatų tikrintojai 7 atmetė ir 4 paliko neaiškius;
patvirtinto S3a radinio vis dar nėra nė vieno. `out/pilot-01/` nekeistas: jame tebėra 12 S3a kortelių, viena iš jų su pataisytu kodu nebeatsirastų
(bendra suvestinė būtų 91 radinys: 48 / 31 / 12 vietoj 92: 48 / 31 / 13).

**Ar Baudžiamajame kodekse kas nors praleista.** (a) Nuorodų be žymens („99 straipsnis“ be „šio kodekso“) įrankis netikrina; kodekse jų 77 iš 398.
Bandymas: visas jas patikrinus kaip nuorodas į patį kodeksą, 76 patikrinamos iki vieneto ir nė viena neduoda radinio. (b) Pasėtų klaidų testas derinimo pusėje
(`out/dev-07/mutation.json`): iš 1 105 dirbtinai sugadintų nuorodų pagautos 1 104. Taigi tų rūšių klaidų, kurias tikriname, kodekse greičiausiai daugiau nėra;
turinio prieštaravimų ir nuorodų aprašomuoju būdu įrankis nemato.
(c) Su kodeksu susiję kandidatai yra kituose įstatymuose, kurie jį cituoja: derinimo pusės paleidime (`out/dev-07`) – 4 nuorodos į kodekso vienetus, kurių nėra
arba kurie neteko galios (Probacijos įstatymas, du amnestijos aktai ir kt.), ir 231 „senesnio teksto“ (D) kandidatas amnestijos aktuose. Jie netikrinti nei tikrintojų, nei teisininko.

### 3.13. Visų įstatymų redakcijų siuntimas (2026-12-11)

**Kas daroma.** Siunčiamos visų 908 įstatymų suvestinės redakcijos nuo 2015 m. ir paskutinė iki 2015 m. – tai, ko reikia redakcijų palyginimui (S2, S3a) ir
radinių istorijai. Puslapiai tik įrašomi į saugyklą: jie neskaitomi, joks tikrinimas nepaleidžiamas, radinių neatsiranda. Todėl nepaliesta bandymo pusė lieka nepaliesta.

**Įvertis prieš paleidžiant** (iš to, kas jau buvo diske). 73 įstatymų redakcijų sąrašai žinomi: jų puslapiuose minimi 1 337 keičiantys aktai nuo 2015 m.,
reikalingų redakcijų – 1 479 (santykis 1,11; koreliacija tarp įstatymų 0,96). Likusiems 835 įstatymams redakcijų skaičius įvertintas tuo pačiu santykiu:
iš viso siųsti apie 6 600 puslapių, apie 5,2 GB (suspaudus apie 0,7 GB), apie 4,6 val. po vieną užklausą per 2 s, ir dar apie 35 min. redakcijų sąrašams.
403 iš 908 įstatymų puslapiuose nėra nė vieno keičiančio akto nuo 2015 m. Didžiausias netikrumas – Administracinių nusižengimų kodeksas (minima 290 aktų, puslapis 4,4 MB).
Išmatuotas skaičiavimo greitis Baudžiamajam kodeksui (68 redakcijos, 108 MB): redakcijų palyginimas 2 min., gilesnės patikros 1 min. 50 s, pagrindinės patikros 3 s.

**Kodo pakeitimai** (taisyklės nekeistos):
- `pilot_fetch editions all:<puslapių riba>` – visas korpusas; eilė: kodeksai ir Konstitucija, tada daugiausia kartų keisti įstatymai. Kartojama be nuostolių: kas diske, nebeprašoma.
- `history.fetch_edition` – tik atsisiunčia ir įrašo (anksčiau siunčiant puslapis dar ir skaitytas). Atsakymas, kuris nesibaigia `</html>`, neįrašomas ir laikomas nesėkme.
- `history.editions` – puslapis be antraštės „Suvestinių redakcijų sąrašas“ neįrašomas kaip „redakcijų nėra“ (kitaip pakeistas atsakymas tyliai paverstų įstatymą „niekada nekeistu“).
  Pirma šios apsaugos versija dar reikalavo dokumento numerio puslapyje ir be reikalo atmetė du tikrus sąrašus (niekada nekonsoliduotų įstatymų puslapyje numerio nėra);
  pastebėta per pirmą minutę, siuntimas sustabdytas, sąlyga pataisyta, užrakinta testu.
- Suvestinė `data/pilot_editions_all.json` atskirai išvardija įstatymus, kurių visi puslapiai yra, kuriems puslapių trūksta ir kurių sąrašo gauti nepavyko.
  Anksčiau įstatymas buvo įrašomas kaip pilnas ir tada, kai kuris nors puslapis neatsisiuntė.
- Siuntimą galima nutraukti bet kada, taip pat išjungiant kompiuterį, ir paleisti iš naujo ta pačia komanda. Puslapis ir anksčiau gaudavo vardą tik po to,
  kai suspausta kopija sutikrinta su atsiųstais baitais. Redakcijų sąrašas ir maišos kodų sąrašas buvo rašomi tiesiai į failą: išjungimas rašymo viduryje
  būtų palikęs nutrauktą failą, ir kiti paleidimai ties tuo įstatymu būtų strigę. Dabar jie rašomi šalia ir pervadinami (`store.write_json`), nutrauktas failas
  laikomas nesamu (`store.read_json`: sąrašas prašomas iš naujo, maišos kodai atkuriami iš įrašytų puslapių), o paleidimo pabaigoje maišos kodas įrašomas
  kiekvienam puslapiui, kuris jo dar neturi. Tas pats pritaikyta įstatymų ir priimtų aktų lydintiesiems failams.
- 5 nauji testai (`tests/test_fetch_all.py`), iš viso 49.

**Paleista** 2026-12-11 23:46, `python -I run.py pilot_fetch data editions all:20000`; eiga – `data/pilot_fetch.log`. Du kartus stabdyta mano paties ir paleista
iš naujo su pataisytu kodu (paskutinį kartą 23:54); po abiejų stabdymų nė vieno nutraukto failo nerasta. Rezultatas bus įrašytas čia, kai siuntimas baigsis.

**Būsena 2026-12-12 00:43** (sustabdyta naudotojo prašymu, bus tęsiama ta pačia komanda): visų 908 įstatymų redakcijų sąrašai surinkti, nė vieno nepavykusio;
reikalingų puslapių 6 595 (įvertis buvo apie 6 600 siųstinų, iš tikrųjų siųsti reikėjo 5 854), diske 1 077; pilni 15 iš 617 įstatymų, turinčių redakcijų
(tarp jų Administracinių nusižengimų kodeksas, 167 redakcijos, ir Civilinis kodeksas, 70). Nesėkmių nuo paskutinio paleidimo 0; greitis apie 22 puslapiai per minutę.
Po stabdymo nutrauktų failų 0, likusių nebaigtų puslapių (`.part`) 0.

**Būsena 2026-12-12 13:40.** Tęsta 10:23 ta pačia komanda; per 3 val. 15 min atsiųsti 4 965 puslapiai be nė vienos nesėkmės (apie 25 per minutę).
13:38 serveris pradėjo grąžinti HTTP 520 („Web server is returning an unknown error“; tarpinė „Cloudflare“ tarnyba veikia, pats e-tar.lt serveris neatsako).
Po 5 nesėkmių iš eilės siuntimas sustojo pats (13:39), kaip numatyta. Patikrinta trimis pavieniais prašymais: klaidą gauna ir kito įstatymo redakcija,
ir redakcijų sąrašo puslapis, ir pradinis svetainės puslapis naršyklėje – taigi neatsako visa svetainė, o ne vienas įstatymas, ir tai ne atsakas į programos
prisistatymą. Diske 6 042 iš 6 595 reikalingų puslapių (91,6 %), trūksta 553 puslapių 274 įstatymuose (visi – po 5 ir mažiau redakcijų); pilni 343 iš 617.
Nutrauktų failų 0. Toliau: vienas prašymas kas 10 minučių, ne daugiau kaip 12 kartų; kai serveris atsakys – ta pati siuntimo komanda. Niekas neapeinama.

**Būsena 2026-12-12 15:45.** Visi 12 bandymų (13:41–15:31) gavo 520. Priežastis rasta klaidos puslapyje: svetainė skelbia, kad gruodžio 11–13 d. atliekami
Teisės aktų registro techninės priežiūros darbai ir sistema gali būti nepasiekiama. Svetainė neatsako ir iš kito tinklo (vienas prašymas per atskirą įrankį),
taigi tai ne mūsų adreso ribojimas. Dėl to pridėta apsauga: atsigaunantis serveris pranešimo puslapį gali atiduoti ir su įprasta būsena, o toks puslapis
irgi baigiasi `</html>`. Dabar redakcija įrašoma tik tada, kai atsakyme yra bent viena „Word“ eksporto žymė (`MsoNormal` arba `WordSection`); patikrinta,
kad abi žymes turi visi 6 174 saugykloje esantys redakcijų puslapiai, taigi nė vienas tikras puslapis nebūtų atmestas. Naujas testas (pranešimo puslapis
neįrašomas kaip redakcija); iš viso 50 testų, visi praeina. Paleistas laukimas: vienas prašymas kas 30 minučių, ne ilgiau kaip dvi paros; kai puslapis ateina,
paleidžiama ta pati siuntimo komanda, o jei ji vėl sustoja po 5 nesėkmių – grįžtama prie laukimo (ne daugiau kaip 6 kartus).

**Rezultatas (2026-12-12 16:35).** Svetainė grįžo 16:13 (neatsakė 13:38–16:13), likę puslapiai atsiųsti per 22 minutes. Iš viso siųsta apie 4,5 val.
(23:54–00:43, 10:23–13:39, 16:13–16:35; įvertis buvo 4,6 val. ir 35 min. sąrašams).

- Redakcijų sąrašai: 908 iš 908. Reikalingų redakcijų puslapių 6 595, diske **6 593**; pilna istorija 615 iš 617 įstatymų, turinčių redakcijų.
- `python -I run.py store check data`: 7 936 puslapiai perskaitomi, visi 7 936 sulyginti su įrašytu SHA-256, **0 nesutampančių**. Saugykla D diske – 593 MB.
- Du puslapiai neatsiųsti, nes jų nėra (HTTP 404 ir pakartojus): `8020cab2a58911ef90b5ee8931e5ce5e/zhPPleeOzx` (redakcija nuo 2026-05-01) ir
  `TAR.AA897E69B47C/TAIS_48091` (redakcija nuo 1997-12-23). Portalo puslapis šias redakcijas siūlo tik kaip failus (pirmąją – DOCX, PDF, ODT; antrąją – DOC),
  HTML rodinio nėra. Tai ne priežiūros darbų pasekmė.

**Atviras klausimas prieš užšaldant taisykles.** Tų pačių dviejų įstatymų (abu – nepaliestoje testo pusėje) „dabartinis tekstas“ saugykloje yra **pirminis
priimtas tekstas** (`kind: original`), nors galioja pakeista redakcija: `fetch_law`, neradęs suvestinės redakcijos HTML, tyliai paima pirminį tekstą.
Patikrinta visiems 908: pirminis tekstas kartu su netuščiu redakcijų sąrašu yra 3 įstatymuose; trečiasis (`7d678490760b11f1b53dfa020e517810`) teisingas,
nes abi jo redakcijos įsigalios tik 2027 m. Kitų 614 įstatymų dabartinis tekstas yra viena iš sąraše esančių redakcijų. Prieš testo paleidimą reikia nuspręsti:
šiuos du įstatymus išbraukti ir įvardyti kaip aprėpties spragą (2 iš 908) arba tekstą imti iš DOCX/DOC failo (naujas kelias, reikėtų atskiro tikrinimo).
Bet kuriuo atveju programa turi tai pasakyti pati, o ne tikrinti nebegaliojantį tekstą. Šių įstatymų radinių nežiūrėta – skaityti tik metaduomenys ir antraštė.

Sprendimas priimtas 2026-12-13: tekstą imti iš failo – žr. 3.14.

### 3.14. Redakcijos, kurių registras nerodo puslapiu (2026-12-13)

**Sprendimas (naudotojo, 2026-12-13):** dviejų įstatymų galiojančią redakciją imti iš failo, kurį siūlo registras, o ne išbraukti.

**Kas yra registre.** Šių redakcijų portalo puslapyje teksto rėmelio nėra, yra tik nuorodos į failus: `8020cab2a58911ef90b5ee8931e5ce5e/zhPPleeOzx` –
DOCX (2 665 054 B), ODT (1 804 216 B) ir PDF; `TAR.AA897E69B47C/TAIS_48091` – tik senasis DOC (36 352 B).

**Kas padaryta** (`ltlaw/office.py`):
- DOCX skaitomas kaip duomenys (ZIP su XML dalimis), biuro programa jo neatidaro. Pastraipos, kursyvas (tiesioginis ir per stilių), viršutiniai indeksai,
  lentelės ir nuorodos perkeliami į paprastą puslapį be blokų medžio, todėl toliau taikomas skaitytuvo „plokščias“ skaitymas.
- DOC skaito programa `antiword` 0.37 (ateina su „Git for Windows“). Imami du jos skaitymai: XML (tekstas kaip surinktas, su kursyvu) ir grynas tekstas
  (viena pastraipa eilutėje). XML skaitymas pameta eilutės lūžius pastraipos viduje ir sulipdo žodžius („VIII-454Vilnius“), todėl kiekviena pastraipa
  sutikrinama su savo eilutėmis ir tarpas grąžinamas ten, kur eilutė baigėsi. Nesutampanti pastraipa suskaičiuojama.
- Niekas nedingsta tyliai: suskaičiuojamas kiekvienas failo teksto ženklas – jis arba puslapyje, arba įvardytas kaip sąmoningai paliktas. Jei faile yra
  automatinė numeracija, sekami pakeitimai, teksto laukeliai, išnašos, simbolių šrifto ženklai ar neperkeltas tekstas, failas **atmetamas** ir puslapis
  neįrašomas (redakcija lieka „trūkstama“).
- `fetch_law`: jei galiojanti redakcija neturi puslapio, bet turi failą, imamas failas, o meta įraše pažymima `converted_from`; pirminis tekstas
  tyliai nebepaimamas. `fetch_edition`: gavus 404, failas imamas tik tada, kai portalas tos redakcijos puslapio nerodo (kitaip 404 laikomas serverio sutrikimu).
- Pats failas saugomas šalia iš jo padaryto puslapio; abiejų SHA-256 – `data/editions/<įstatymas>/converted.json`; `store check` tikrina ir failą.
- Ataskaita sako pati: `run_check` skaičiuoja `laws_text_from_file` ir išvardija juos (`text_from_file`); įstatymas, kurio saugomas tekstas yra pirminis,
  nors galiojo redakcija, netikrinamas ir išvardijamas (`adopted_text_but_edition_in_force`). Dabar tokių 0.

**Vertimo patikra su redakcijomis, turinčiomis ir puslapį, ir failą** (`python -I run.py office validate data 8`; 16 dev pusės redakcijų, atsitiktinės su
fiksuota sėkla: 8 naujos ir 8 senosios „TAIS“; visoms registras siūlė DOCX):
- 13 vertimų pilni. Jų tekstas su puslapio tekstu sutampa pastraipa į pastraipą: 10 – visiškai, 3 skiriasi viena pastraipa puslapio gale, kur puslapis
  redaktoriaus el. pašto adresą rodo užmaskuotą, o faile jis yra. Kursyvu parašytos pastraipos sutampa visose 16.
- 3 atmesti (simbolių šrifto ženklai 4–7 vietose, viename dar automatinė numeracija 2 vietose). Būtent tose vietose tekstas ir skirtųsi nuo puslapio
  („pirkimo-pardavimo“ brūkšnelis faile įrašytas kaip simbolis), taigi atmetimas teisingas.
- Iš patikros išmoktos dvi taisyklės: `<w:cr/>` senuose failuose reiškia naują pastraipą (puslapis rodo atskiras pastraipas; viename faile 345 prieš 60),
  o `<w:br/>` lieka pastraipos viduje. Minkštasis brūkšnelis paliekamas kaip U+00AD, kaip ir puslapiuose.
- Pirmasis bandymas parodė ir skaitytuvo spragą, žr. toliau.

**Dviejų įstatymų rezultatas** (`python -I run.py office repair data`, tada `office crosscheck`):
- `8020cab2…` (DOCX): 608 pastraipos, 37 009 ženklai, neperkelta 0. Tas pats leidimas, perskaitytas iš ODT kitu kodu: 608 iš 608 pastraipų, visas tekstas
  tapatus. Pirminio priimto teksto 444 iš 465 pastraipų rastos žodis žodin (kitos – pakeistos dalys ir priedai). Sandara: 13 straipsnių, abu skaičiavimai sutampa.
- `TAR.AA897E69B47C` (DOC): 26 pastraipos, 1 grąžintas eilutės lūžis. Visos pirminio teksto straipsnių pastraipos rastos žodis žodin (12 iš 15; likusios 3 –
  datos eilutė, „Vilnius“ ir brūkšnių linija). Sandara: 4 straipsniai (ketvirtą pridėjo pakeitimas), abu skaičiavimai sutampa.
- Abiejų saugomas dabartinis tekstas dabar yra galiojanti redakcija (`kind: suvestine`, `converted_from`). Redakcijų puslapių 6 595 iš 6 595, pilna istorija
  617 iš 617. `store check`: 7 940 puslapių, 0 nesutampančių, 2 šaltinio failai sulyginti. 11 naujų testų, iš viso 61, visi praeina.
- Šių įstatymų radinių nežiūrėta (abu testo pusėje): žiūrėta tik teksto perkėlimas ir straipsnių skaičius.

**Ribos.** (1) Abu įstatymai skaitomi kaip „plokšti“ puslapiai, todėl jiems galioja tie patys apribojimai kaip kitiems tokiems puslapiams (dalis gilesnių
tikrinimų plokščių puslapių neliečia). (2) DOC kelias patikrintas tik tuo vienu failu, kurio reikėjo: registre nerasta redakcijos, kuri turėtų ir puslapį,
ir DOC. (3) DOC kelias priklauso nuo `antiword`; perskaitytas puslapis saugomas, todėl tikrinimams pakartoti jos nereikia. (4) PDF nenaudotas ir nesaugomas.

**Šalutinis radinys – atviras klausimas prieš užšaldant taisykles.** Skaitytuvas skaito tik `<p>` pastraipas, o dalyje puslapių straipsnio antraštė yra
`<h1>`–`<h6>` žymėje. Tokios antraštės nemato nei medžio skaitymas, nei antrasis (plokščias) skaičiavimas, todėl `structure_ok` lieka teigiamas, straipsnis
dingsta, o jo tekstas prilimpa prie ankstesnio. Dabartiniuose 908 tekstuose taip yra 8 antraštėms iš 25 753 (0,03 %), 8 įstatymuose (5 dev, 3 test), po vieną;
dar 28 puslapiuose yra kito teksto ne `<p>` žymėse. Senose redakcijose to daugiau (patikros imtyje viena redakcija turėjo 4). Pataisa maža (antraščių žymes
skaityti kaip pastraipas), bet keičia dev rezultatus ne daugiau kaip 5 įstatymams, todėl ji turi būti padaryta ir permatuota prieš užšaldymą.
Minkštųjų brūkšnelių dabartiniuose tekstuose nėra (0 iš 908 puslapių).

### 3.15. Kiek klysta „plokščias“ skaitymas (2026-12-13, tik matavimas)

Klausimas: ar puslapių be blokų medžio apribojimus galima panaikinti. Pamatuota taip: 293 dev pusės įstatymai, kurių puslapis turi registro blokų medį
ir kurių sandara sutampa, perskaityti du kartus – su medžiu ir taip, lyg medžio nebūtų (blokų žymės pervadintos, kodas nekeistas).
- Straipsniai: 9 605 ir 9 605, visi tie patys.
- Dalys: iš 40 708 medžio dalių plokščias skaitymas rado 40 474 (99,4 %), nerado 234, o 1 217 dalių „rado“ papildomai (3,0 %).
- Punktai: iš 28 600 rasti 28 145 (98,4 %), nerasti 455, papildomi 342.
- Dalių rinkinys visiškai sutampa 8 968 iš 9 605 straipsnių (93,4 %), punktų – 9 395 (97,8 %); visi straipsniai sutampa 114 iš 293 įstatymų.
- Priežastys (iš 8 peržiūrėtų pavyzdžių ir skirtumų pasiskirstymo, ne iš visų atvejų): po straipsnio einančios skyriaus ar skirsnio antraštės laikomos
  jo dalimis (dažniausias atvejis – „1 dalis, plokščias prideda 2“: 147 iš 278); kursyvu parašytos „neteko galios“ eilutės išmetamos kaip pastabos,
  todėl panaikinta dalis ar punktas dingsta; ne kursyvu parašyta pastaba tampa dalimi.
- Kur tai svarbu: 90 iš 908 dabartinių tekstų (39 dev, 51 test) ir apie 4 % redakcijų puslapių – visi senieji „TAIS“ (imtyje 38 iš 900; iki 2015 m. – 38 iš 79,
  nuo 2015 m. – 0 iš 821).
Išvada: dabartinis apribojimas pagrįstas, bet didžioji klaidų dalis sisteminė ir taisoma taisyklėmis, kurių tikslumą galima matuoti tais pačiais 293 įstatymais.
Nepataisoma lieka viena: nenumeruota dalis iš kelių pastraipų be medžio neatskiriama nuo kelių dalių. Kodas nekeistas.

Tęsinys – 3.16 skyriuje: skaitymas pataisytas ir permatuotas.

### 3.16. Skaitymo be blokų medžio pataisa ir antras, nepriklausomas skaitymas (2026-12-13)

Sprendimas (2026-12-13): taisyti, su sąlyga, kad duomenys liktų tikri. **Atsisiųsti puslapiai nepakeisti** – po darbo
`store check`: 7 940 puslapių, 7 940 sulyginta su įrašyta SHA-256, 0 blogų. Keitėsi tik tai, kaip puslapis perskaitomas.
Trys puslapių be medžio apribojimai (3.15 skyriaus pradžia) **palikti kaip buvę**.

**Taisyklės** (`ltlaw/parse.py`, žodynas `OPT`; kiekvieną galima išjungti ir pamatuoti atskirai):

| Taisyklė | Ką daro |
|---|---|
| `blocks` | Pastraipa yra ne tik `<p>`, bet ir `<h1>`–`<h6>` bei `<pre>` (taip pat ir medžio blokuose) |
| `headings` | Skyriaus, skirsnio, dalies antraštė („XI SKYRIUS“, „Antrasis skirsnis“) užbaigia straipsnį |
| `caps` | Trumpa eilutė vien didžiosiomis raidėmis užbaigia straipsnį |
| `placeholders` | Kursyvu parašyta „3. Neteko galios nuo…“ lieka dalimi ar punktu, ne pastaba |
| `style` | Jei straipsnis savo dalis numeruoja, pastraipa be numerio yra ankstesnio vieneto tęsinys, o iki pirmos dalies – paties straipsnio tekstas |
| `lower` | Pastraipa, prasidedanti mažąja raide ar brūkšniu („baudžiamas…“, „a) …“), tęsia ankstesnį vienetą. Taikoma **ir medžio skaitymui** |
| `run_on` | Pastraipa po pastraipos, nesibaigiančios sakinio pabaigos ženklu, ją tęsia (seni puslapiai, kuriuose kiekviena teksto eilutė – atskira pastraipa); „Neteko galios“ eilutė – išimtis |
| `tables` | Lentelės langelių pastraipos nėra dalys (medžio skaitymas jų irgi nelaiko vienetais) |
| `signature` | Parašo eilutė („Respublikos Prezidentas…“) užbaigia įstatymą tik jei trumpa; ilga pastraipa tais pačiais žodžiais yra dalis |
| `notes` | „Straipsnio pakeitimai:“ ir po jos einančios „Nr. …“ eilutės yra pastabos ir tada, kai parašytos ne kursyvu |

Dėl `lower` medžio skaityme: dev pusės medžio puslapiuose 86 iš 3 408 nenumeruotų dalių prasidėjo mažąja raide, ir visais 86 atvejais
prieš jas einantis vienetas nesibaigė tašku (65 – Baudžiamojo kodekso „baudžiamas…“, 17 – Gyventojų pensinio aprūpinimo gerinimo įst.,
4 – įst. „Dėl amnestijos“). Registras sankciją deda į atskirą bloką, bet tai tas pats sakinys, ne antra dalis.

**Matavimas prieš registro medį** (`python -I run.py flatcheck data dev data/flatcheck_dev.json`; 293 dev įstatymai, kurių puslapis turi
medį ir sandara sutampa; medyje 9 605 straipsniai, 40 622 dalys, 28 600 punktų; „sutampa“ – tie patys dalių ir punktų numeriai ir tas pats tekstas):

| Taisyklės | Dalių rasta | praleista | prigalvota | Punktų rasta | praleista | prigalvota | Straipsnių sutampa | Įstatymų sutampa |
|---|---|---|---|---|---|---|---|---|
| nė vienos (kaip iki šiol) | 40 388 | 234 | 1 303 | 28 144 | 456 | 343 | 7 830 (81,5 %) | 96 |
| **visos** | 40 616 | 6 | 28 | 28 555 | 45 | 61 | 9 569 (99,6 %) | 265 |
| visos be `headings` | 40 616 | 6 | 53 | 28 555 | 45 | 61 | 9 465 | 248 |
| visos be `caps` | 40 616 | 6 | 187 | 28 555 | 45 | 61 | 9 489 | 243 |
| visos be `placeholders` | 40 373 | 249 | 28 | 28 435 | 165 | 61 | 9 306 | 185 |
| visos be `style` | 40 619 | 3 | 28 | 28 568 | 32 | 48 | 9 563 | 263 |
| visos be `lower` | 40 616 | 6 | 89 | 28 540 | 60 | 77 | 9 552 | 256 |
| visos be `tables` | 40 616 | 6 | 28 | 28 555 | 45 | 70 | 9 566 | 263 |
| visos be `signature` | 40 615 | 7 | 28 | 28 555 | 45 | 61 | 9 568 | 264 |
| visos be `blocks`, be `run_on` | 40 616 | 6 | 28 | 28 555 | 45 | 61 | 9 569 | 265 |
| visos be `notes` | 40 616 | 6 | 28 | 28 555 | 45 | 61 | 9 570 | 266 |

Kaip skaityti: `blocks`, `run_on` ir `notes` šiame matavime nieko neprideda, nes medį turintys puslapiai tokių vietų beveik neturi – jos
būdingos seniems puslapiams, kuriems šio matavimo padaryti negalima (nėra medžio, su kuriuo lyginti). `style` pagal numerius atrodo
nereikalinga, bet be jos tęsinio pastraipa gauna jau esamos dalies numerį – tai matyti tik stulpelyje „straipsnių sutampa“.
**Svarbi riba:** taisyklės kurtos žiūrint į tuos pačius 293 įstatymus, kuriais ir matuota, todėl skaičiai optimistiški. Nepriklausomas
matavimas įmanomas tik nepaliestoje pusėje (vien sandara, be radinių) – jį verta padaryti vieną kartą, prieš pat užšaldymą.

**Likutis: 21 straipsnis 18 įstatymų** (sąrašas – `data/flatcheck_dev.json`). Peržiūrėta dauguma, ne visi. Kas rasta:
- Bent trijuose klysta **medžio** skaitymas, ne skaitymas be medžio: Priešgaisrinės saugos įst. 18 str. 8 dalies blokas registro puslapyje guli
  šalia straipsnio bloko, ne jame; Seimo statuto 15⁴ str. 5 dalis yra straipsnio bloko pastraipa, ne atskiras blokas; Žemės ūkio, maisto ūkio ir
  kaimo plėtros įst. 4 str. 4¹ dalis įdėta į 4 dalies bloką. Visais trim atvejais medžio skaitymas dalies neturi, nors ji tekste yra.
- Dviejuose medis pastabą („Papildyta straipsniu:“, „Straipsnio pakeitimai:“) laiko dalimi.
- Skaitymas be medžio klysta ten, kur straipsnyje kabutėse cituojamas kito straipsnio tekstas su savo numeriais (Politinių organizacijų įst.
  38 str.), kur nenumeruota dalis yra iš kelių pastraipų, kur po paskutinio straipsnio eina priedo antraštė keliomis eilutėmis.

**Antras skaitymas kaip apsauga** (`flatcheck.read`, protokolas v0.4). Kadangi medžio skaitymas kartais pameta vienetą, kiekvienas medį
turintis puslapis dabar perskaitomas ir be medžio. Straipsniai, kuriuose dalys ar punktai išeina skirtingai, pažymimi, ir radinys, kuris iš tokio
straipsnio cituoja arba į jį rodo, negali būti „tvirtas“ (`citing_readings_differ`, `target_readings_differ`). Radinys neišmetamas.
Dev pusėje: 21 straipsnis 18 įstatymų; pažymėta 20 radinių (2 A1, 17 A2, 1 C2), iš jų **vienas buvo tvirtas ir yra klaidingas** – Priešgaisrinės saugos
įst. 18 str. 1 d. nuoroda „6, 7 ir 8 dalyse“ buvo laikoma nuoroda į neegzistuojančią 8 dalį. Dabar jis kandidatas. Kiti 19 jau buvo kandidatai.

**Poveikis dev pusės skaitymui** (senas skaitytuvas prieš naują, tie patys puslapiai):
- Puslapiai su medžiu (312): 309 nepakito; 3 pakito dėl `lower` (dalių 86 mažiau). Straipsnių skaičius tas pats.
- Puslapiai be medžio (39): 8 nepakito. Straipsnių 483 → 490: nė vieno neprarasta, 7 nauji (5 biudžeto įstatymuose „2 straipsnis“ buvo
  antraštės žymoje, 2 – `<pre>`). Dalių 2 612 → 996; pasikartojančių dalių numerių 41 → 1; punktų 517 → 518.
  Čia tiesos, su kuria lyginti, nėra: akimis peržiūrėti tik keli straipsniai (pvz., įst. „Dėl amnestijos pažymint Konstitucijos priėmimą“
  6 str.: buvo 4 punktai ir 18 „dalių“ iš teksto eilučių, dabar 4 punktai ir 0 dalių).

**Radiniai prieš ir po** (dev, `run_check`; lyginta be cituojančios dalies numerio, nes jis keičiasi kartu su skaitymu):
- 450 → 458. Tie patys 443. Dingo 7: penki G2 „trūksta 2 straipsnio“ (straipsnis buvo, tik antraštės žymoje – skaitytuvo klaida) ir du D, kuriuos
  pakeitė pilnesnės tos pačios nuorodos („150 straipsnio“ → „150 straipsnio 3 dalis“).
- Nauji 15, visi kandidatai: 2 A2 ir 13 D. Keturiolika – puslapiuose be medžio: nuorodos, kurios buvo perlaužtos per dvi eilutes („62 / straipsnis“)
  ir anksčiau nematomos; vienas D atsirado dėl `lower` (BK straipsnis iš vienos dalies nebeturi „2 dalies“).
- Lygmenys: A2 tvirtų 11 → 10 (minėtas klaidingas), A2 kandidatų 52 → 55, D 271 → 282, G2 27 → 22; kitos klasės nepakito. Tvirtų nepadaugėjo.
- 12 išnaudotų finansų sektoriaus testo įstatymų: tie patys 6 radiniai, niekas nepakito.

**Sėtų klaidų bandymas** (tas pats kaip 2.9 skyriuje): senas skaitytuvas – 1 105 pasėtos, tvirtų 886, kandidatų 218, nepastebėta 1; naujas – 1 106,
882, 223, 1. Keturios tvirtos tapo kandidatais dėl antro skaitymo sąlygos. Testai: 75 iš 75 (14 nauji, `tests/test_flat.py`).

**Kas nepadaryta ir kas lieka neaišku:**
- `out/pilot-01/` ir `out/bk-01/` rezultatai nauju skaitytuvu neperskaičiuoti.
- Skaitymas be medžio nepatikrintas su tikrais senais puslapiais. Galimas būdas: seną redakciją be medžio lyginti su artimiausia vėlesne to
  paties įstatymo redakcija, kuri medį turi (straipsniuose, kurių tekstas nepasikeitė). Kol to nėra, apribojimų nuimti nesiūloma.
- Trys medžio klaidų rūšys atskirai netaisytos (po vieną pavyzdį – per maža taisyklei); jas sugauna antras skaitymas.
- Antraštė „16 1 straipsnis“ (viršutinis indeksas parašytas paprastu skaitmeniu; Gyventojų pensinio aprūpinimo gerinimo įst.) neatpažįstama
  nė vienu skaitymu. Vienas atvejis dev pusėje.
- Klausimas teisininkui: kaip skaičiuoti nenumeruotas dalis, kai tarp jų yra numeruota eilutė „4. Neteko galios“. Aplinkos apsaugos įst. 90 ir
  91 str. nuorodos pačiame straipsnyje („antrojoje ir penktojoje dalyse“) atrodo skaičiuojančios tik likusias dalis, o 37 str. nuorodos
  („91 straipsnio 3, 4, 8, 9 dalyse“) – ir panaikintas. Įrankis skaičiuoja pirmuoju būdu; tokie radiniai lieka kandidatais.

### 3.17. Skaitymas be medžio prieš tikrus senus puslapius; apribojimai palikti (2026-12-13)

3.16 skyriaus matavimas slepia medį šiandienos puslapiuose. Čia – **tikri seni puslapiai**. Jei įstatymas turi ir redakcijų be medžio, ir
vėlesnių su medžiu, paskutinė redakcija be medžio perskaitoma tokia, kokia yra, ir straipsnis po straipsnio lyginama su pirma vėlesne
redakcija, kuri medį turi (`python -I run.py oldcheck data dev data/oldcheck_dev.json`; tik sandara, be radinių). Straipsnis lyginamas tik
tada, kai vėlesnė redakcija po juo nemini keičiančio akto, kurio senajame puslapyje nėra niekur – kitaip jis pakeistas tarp redakcijų.

**Kas yra diske (dev pusė):** 242 įstatymai turi redakcijų sąrašą, sąrašuose 4 490 redakcijų, diske 3 047 (iki 2015 m. siųsta tik paskutinė);
2 873 su medžiu, 174 be medžio (1994–2015 m.). Abiejų rūšių redakcijų turi **45 įstatymai** (132 redakcijos be medžio).

| | Lyginta straipsnių | Ta pati sandara | Dalių (praleista / prigalvota) | Punktų (praleista / prigalvota) |
|---|---|---|---|---|
| Paskutinis senas puslapis, 45 įstatymai – prieš šio skyriaus pataisas | 2 787 | 2 766 (99,2 %) | 10 592 (11 / 9) | 6 710 (8 / 21) |
| Tas pats – po pataisų | 2 787 | 2 776 (99,6 %) | 10 590 (5 / 3) | 6 710 (6 / 20) |
| Visi 132 seni puslapiai – po pataisų | 6 647 | 6 386 (96,1 %) | 25 542 (350 / 302) | 14 504 (374 / 527) |

Trečia eilutė blogesnė ne dėl skaitymo: kuo senesnis puslapis, tuo daugiau straipsnių pakeista iki redakcijos su medžiu, o sąlyga „nėra naujo
akto“ tokių pakeitimų nepagauna, jei aktas senajame puslapyje jau paminėtas (žr. toliau apie dvi redakcijas).

**Ką parodė seni puslapiai – keturios pataisos** (`parse.OPT`: `labels`, `asterisk`, `remarks`; `notes` išplėsta):
- Seni puslapiai spausdina **dvi vieneto redakcijas iš eilės**, kiekvieną su redaktorių antrašte: „3 dalies redakcija iki 2014-12-31:“,
  „Straipsnio redakcija nuo 2015-01-01:“, „Straipsnis papildomas 5 dalimi nuo …:“. Dev pusėje atpažinta 460 tokių antraščių 46-iose iš 174 senų
  redakcijų (šiandienos puslapiuose be medžio – 2 viename iš 39). Antraštė dabar yra pastaba, ne įstatymo tekstas ir ne dalis. **Abi redakcijos lieka straipsnyje** – kuri galiojo redakcijos dieną, įrankis neskiria.
- Žvaigždutė prieš numerį („*2. Tas, kas…“, „*189¹ straipsnis.“) yra redaktorių žyma: numeris atpažįstamas (iki šiol toks straipsnis susiliedavo su ankstesniu).
  Dev pusėje: 88 vietos 34 senose redakcijose, 2 šiandienos puslapiuose.
- „Pastaba. …“ nėra atskira dalis – tęsia ankstesnį vienetą.
- „Straipsnio pakeitimai:“ atskirame bloke (ir po jo einantys „Nr. …“ blokai) nėra dalis ir **medžio skaityme**. Dev pusės šiandienos puslapiuose
  tai pakeitė vieną straipsnį (Seimo statuto 128 str.: buvo trys „dalys“, iš jų dvi – pastaba).

**Kas liko – 11 straipsnių iš 2 787** (peržiūrėti visi, sąrašas `data/oldcheck_dev.json`):
4 – senas puslapis spausdina ir antrą, būsimą redakciją; 4 – pats senas puslapis kitoks (pirma dalis be numerio, nors antra numeruota; trūksta
dalies; dalis prilipusi prie ankstesnės pastraipos be tarpo; „(neteko galios)“ be numerio); 1 – straipsnio įvadinis sakinys su punktais, kuriam
medis nedaro dalies; 1 – klysta vėlesnės redakcijos medžio skaitymas (pastabos eilutė laikoma dalimi); 1 – nenustatyta.
Dar 5 straipsniai yra tik vienoje iš dviejų redakcijų (4 atsirado vėliau, 1 išnyko), nors naujo akto nepaminėta; ar tai pakeitimai, netikrinta.
Tekstas skiriasi dar 142 straipsniuose, kurių sandara ta pati; 98 iš jų senas puslapis turi **daugiau** teksto – tai antroji redakcija.

**Sprendimas dėl trijų apribojimų: palikti visus.** Priežastys:
- Sandara perskaitoma gerai, bet senas puslapis laiko dvi redakcijas viename straipsnyje. Redakcijų lyginimas (`consol.py`) rodytų pakeitimus, kurių nebuvo,
  o klausimas „ar vienetas tada galiojo“ (`serious.py`) gautų atsakymą „taip“ ir tada, kai jis buvo tik būsimoje redakcijoje.
- Nauda maža: dev pusėje 23 kandidatai turi priežastį `citing_structure` ar `target_structure`, ir tik 4 iš jų taptų tvirti ją nuėmus.
  Radiniai dėl apribojimų **nedingsta** – jie lieka kandidatais.
- Matavimas apima 2011–2015 m. puslapius gyvų įstatymų; 39 dev įstatymų, kurių ir šiandienos puslapis be medžio (seni vienkartiniai aktai), jis neapima.

**Poveikis radiniams** (dev, `run_check`, prieš ir po šio skyriaus pataisų): 458 → 457. Dingo vienas G2 (numeracijos spraga): Rinkimų kodekso patvirtinimo
konstitucinio įstatymo puslapyje 48 str. 10 dalis įdėta į pastabos bloką ir buvo skaitoma kaip „ne vietoje“; dabar perskaitoma įprastai. Kiti 457 – tie patys, lygmenys nepakito.
12 išnaudotų testo įstatymų: tie patys 6.

**Skaitymas be medžio prieš medį po pataisų** (3.16 lentelės tęsinys, galutinis kodas, `data/flatcheck_dev.json`; medyje dabar 40 620 dalių, nes dvi
pastabos nebelaikomos dalimis): visos taisyklės – praleistų dalių 4, prigalvotų 26; praleistų punktų 43, prigalvotų 58; straipsnių sutampa
9 574 iš 9 605 (99,7 %); įstatymų 268 iš 293; skaitymai skiriasi 18 straipsnių 16 įstatymų (buvo 21 ir 18).
Trys naujos taisyklės šiame matavime beveik nieko nekeičia (be `labels`: prigalvotų dalių 27, punktų 60; be `remarks`: 27 ir 59; be `asterisk`: tas pats) –
jų vieta yra seni puslapiai, ir jų poveikis matyti lentelėje aukščiau (11 / 9 → 5 / 3).

**Bandomasis rinkinys ir Baudžiamasis kodeksas nauju skaitytuvu** (visa grandinė, neprisijungus; `out/pilot-01` ir `out/bk-01` palikti kaip buvę):
- Baudžiamasis kodeksas: viskas tas pats (2 radiniai, gilesnių 0, redakcijų lyginime 0, istorija ta pati).
- Bandomasis rinkinys: pagrindiniai radiniai tie patys 6; gilesni – visi 54 seni ir 5 nauji S2; S3a 12 → 37.
  Skirtumą lemia **ne skaitytuvas, o duomenys**: po bandomojo etapo atsisiųstos visos redakcijos nuo 2015 m. (lyginta 175 redakcijos vietoj 95), ir
  paleista neprisijungus, todėl 24 iš 37 S3a turi žymą „keičiantis aktas neperskaitytas“. Vienas senas S3a dingo, nes tada buvo lyginamos
  ne gretimos redakcijos (tarpinių nebuvo diske). Išvada: `out/pilot-01` S3a skaičius priklausė nuo to, kas buvo atsisiųsta.

**Kiti pakeitimai tame pačiame raunde:**
- `ltlaw/resume.py`: gilesnės patikros ir redakcijų lyginimas įrašo kiekvieną baigtą įstatymą; nutrauktas paleidimas ta pačia komanda tęsiamas.
  Pasikeitus kodui ar argumentams įrašai atmetami. Paleidimo „šiandien“ lieka pirmo starto diena.
- Šios patikros priima visą pusę (`dev`, `test`, `all`), ne tik pavadintą rinkinį; įstatymų atranka – viena funkcija (`corpus.chosen`).
- G1 radinys turi lauką `copy_is_only_a_repeal_mark`: viena iš dviejų kopijų yra tik žyma „neteko galios“ (dev: 5 iš 13). Rodoma kortelėje ir ataskaitoje.
- Testai: 85 iš 85 (10 nauji).

**Nepadaryta:** dviejų redakcijų viename straipsnyje įrankis neskiria (reikėtų žinoti, kur baigiasi antroji redakcija); antraštė „16 1 straipsnis“ –
vienas atvejis, taisyklės nekurta; straipsnis, kurio pirmoji dalis be numerio, o antroji numeruota – du atvejai, taisyklės nekurta.

### 3.18. Visos patikros visoje dev pusėje (2026-12-13)

**Kas daryta.** `out/dev-08`: pagrindinės patikros, gilesnės klasės (B2, S1–S6), gretimų redakcijų palyginimas (S3a), nuorodų istorija ir
sakinio kilmė – visiems 351 dev pusės įstatymams ir visiems 289 dev pusės poįstatyminiams aktams (176 iš jų atsisiųsti šiandien).
Skaičiavimas be siuntimo truko 53 min (pagrindinės patikros 1,5 min, gilesnės klasės 15, redakcijų palyginimas 26, istorija 8,5, kilmė 1).
Testo pusėje nieko neleista.

**Priimtų aktų siuntimas buvo sustojęs per anksti – rasta ir pataisyta.** Redakcijų palyginimui ir kilmės patikrai reikia keičiančių aktų
priimto teksto; diske jų buvo 58, reikėjo iki 971. Pirmas paleidimas su siuntimu atsisiuntė 193 ir sustojo. Priežastis: dalį senų (iki 2014 m.)
aktų registro puslapiai nurodo Seimo bazės numeriu (`TAIS.n`), o pagal jį registras teksto neduoda (`/rs/legalact/TAIS.n/` – 404; akto puslapis
portale – be teksto rėmelio; patikrinta su dviem numeriais). Penki tokie atsakymai iš eilės suveikė kaip taisyklė „po 5 nesėkmių iš eilės
serverio nebespausti“, nors serveris nieko neblokavo; be to, tas pats nepavykęs aktas buvo prašomas pakartotinai kiekvienam radiniui.
Pataisa (`consol.act_text`): `TAIS.n` aktų neprašoma iš viso (radinys lieka su žyma „keičiantis aktas neperskaitytas“), nepavykęs
siuntimas tame pačiame paleidime nekartojamas, o `consol_metrics.json` laukas `acts` rašo, kas atsisiųsta, kas nepavyko ir ar siuntimas buvo
sustabdytas. Pačios taisyklės (1 užklausa per 2 s, sustoti po 5 nesėkmių iš eilės, tas pats kliento pavadinimas) nepakeistos. Pridėtas testas.
Antras paleidimas: atsisiųsti 393 aktai redakcijų palyginimui ir dar 183 kilmės patikrai, 1 atsakymas 404, neprašyta 16 ir 5 skirtingų `TAIS.n` aktų (atitinkamai), siuntimas nesustojo.
Diske dabar 827 priimti aktai; `store check`: 8 885 puslapiai, visi sutampa su įrašyta SHA-256.

**Rezultatai (dev pusė; niekas nepatvirtinta teisininko – tai kandidatai, ne klaidų skaičius).**

| Patikra | Radinių | Pastabos |
|---|---|---|
| Pagrindinės (A–G) | 457: 35 tvirti, 388 kandidatai, 34 informaciniai | tas pats kaip 3.17; įstatymų su radiniais 76 iš 351 |
| – iš jų vienkartiniuose aktuose | 238 (D 236, C2 2) 8 aktuose | žyma `citing_law_spent`; tvirtais netampa |
| B2: minimas nebegaliojantis įstatymas | 109 kandidatai 55 įstatymuose | 77 skirtingos poros „įstatymas – minimas įstatymas“, 50 skirtingų minimų įstatymų |
| S1: poįstatyminio akto teisinis pagrindas | 53 (10 tvirtų, 43 kandidatai) 42 aktuose iš 289 | 40 – nuostatos dabartinėje redakcijoje nėra; 6 – įstatymas nebegalioja; 4 – nuostata neteko galios; 3 – ankstesnis to paties pavadinimo įstatymas |
| S2: nuoroda veda nebe į tą tekstą | 75 kandidatai, 10 informacinių, 29 įstatymuose | 11 963 nuorodos patikrintos, 10 076 – tekstas tas pats |
| S3a: redakcija pasikeitė be nurodyto akto | 285 kandidatai 73 įstatymuose | žr. žemiau |
| S4: sąvokų nuorodos | 17 + 4 kandidatai | |
| S5: minima institucija be veiklos registre | 173 kandidatai 35 įstatymuose | 46 poros „įstatymas – institucija“, 19 skirtingų institucijų |
| S6a / S6b: nukreipimų grandinės | 5 / 57 kandidatai | 55 iš 57 abipusių nukreipimų – to paties įstatymo viduje |

**S3a: skaičius priklauso nuo to, ar perskaityti aktai.** Be siuntimo – 809 kandidatai (767 su žyma „keičiantis aktas neperskaitytas“);
perskaičius aktus – 285: 237 be silpninančių žymų, 32 – puslapyje nėra akto, kurį būtų galima patikrinti, 16 – aktas neperskaitytas
(`TAIS.n` arba 404). Perskaitytu aktu paaiškinti 533 pakeitimai (be siuntimo 9). Iš 232 228 straipsnių palyginimų 10 268 pasikeitę,
9 448 iš jų su nauju aktu pastabose. Bandomajame etape nė vienas S3a radinys nebuvo patvirtintas (3.6 ir 3.12: daugiausia etapais įsigaliojantys pakeitimai).
Atsitiktiniai 7 iš 237 peržiūrėti (ne teisininko): visi atrodo kaip įprasti pakeitimai – dalis pakeista žyma „Neteko galios nuo …“, punktas
pernumeruotas, pakeisti keli žodžiai; tokių pakeitimų akte pažodžiui nėra, nes aktas juos aprašo nurodymu („pripažinti netekusia galios“,
„laikyti 15 punktu“, „pakeisti žodžius“). Išvada nekeičiama: klasė lieka kandidatų klase ir nesiaurinama (3.9 sprendimas), bet jos skaičius nėra
klaidų skaičius ir be teisininko mėginio skelbti jo negalima.

**S5.** 173 vietos – tai 19 institucijų. Dalis tikrai pervadintos ar panaikintos (Švietimo ir mokslo ministerija, Ūkio ministerija, Vertybinių
popierių komisija, Draudimo priežiūros komisija), kitos veikia, tik neskelbia aktų registre savo vardu (kariuomenės vadas, generalinis
prokuroras, Konstitucinio Teismo pirmininkas, valstybės kontrolierius). Klasė nesiaurinama; siūlymas protokolui (dar nenuspręsta): vertinti po
vieną kortelę institucijai, ne po vieną vietai.

**Nuorodų istorija** (118 A1, A2, C1, C2 radinių): 15 – nuoroda klaidinga nuo priėmimo dienos, 16 – sugedo vėliau, 52 – tekstas pašalintas be
žymos, 28 – tokio vieneto niekada nebuvo, 3 – dar neįsigaliojo, 4 – nėra redakcijų. Nė vienos klaidos dėl trūkstamo puslapio.

**Sakinio kilmė** (849 radiniai įstatymų tekste): 448 – sakinys yra pirminiame priimtame tekste, 266 – atėjo su keičiančiu aktu, 90 – visas
įstatymas išdėstytas nauja redakcija ir neatsekta, 25 – pirminiame tekste nėra, 9 – nėra susieto akto, 9 – aktas neprieinamas, 2 – susietuose
aktuose nerasta. Be siuntimo 824 iš 849 buvo „aktas neprieinamas“.

**S1 praeities patikra.** 5 trūkstamos senos redakcijos atsisiųstos (`pilot_fetch then`); klaidų dėl trūkstamo puslapio nebeliko. 12 atvejų
sena redakcija yra be blokų medžio ir sąmoningai neskaitoma (`unreadable_then`, 3.17 sprendimas), 2 – redakcijos tai dienai nėra.

**Vienas kodas visiems rezultatams.** Po `consol.py` pataisos visa grandinė paleista iš naujo; `out/dev-08` failai suskaičiuoti tuo pačiu kodu.
Pagrindiniai radiniai (457, tie patys identifikatoriai), gilesnių klasių radiniai (išskyrus S1, kurių dėl 176 naujų aktų padaugėjo nuo 26 iki 53)
ir istorijos verdiktai sutampa su ankstesniu paleidimu.

**Sprendimai (projekto vadovo, 2026-12-13).** Antro gamintojo DI modelio tikrinimui nenaudojame: abu DI tikrintojai – Claude modeliai, nepriklausomu
laikomas tik teisininko vertinimas (protokolo 7 skyrius). Teisininko mėginio dydis – vėliau, bet prieš užšaldymą. Vienkartiniai aktai lieka
duomenyse su žyma ir skelbiami atskira eilute (laukia kolegos patvirtinimo, 9 skyriaus 5 klausimas).

**Nepadaryta:** teisininko vertinimo nėra; kortelės dev pusės radiniams negamintos; testo pusė neliesta; S3a neskiria etapinio įsigaliojimo.
Testai: 86 iš 86.

### 3.19. Pirmas ratas be teisininko; DI tikrintojai per dev radinių mėginį (2026-12-13)

**Sprendimas (projekto vadovo, 2026-12-13).** Pirmas ratas daromas be teisininko; jis prisijungs antrame rate, jei jo prireiks. Protokolas v0.6:
vietoj teisininko atsakymų – atsargios darbinės prielaidos (9 skyrius), vietoj „tikslumo“ skelbiama „DI tikrintojų patvirtinta dalis“.

**Kas daryta.** `ltlaw/sample.py` (naujas, su testu): visi tvirti radiniai ir iki 20 atsitiktinių kandidatų iš klasės (pradinis skaičius 20261213);
D – du sluoksniai po 10 (vienkartiniai aktai ir kiti įstatymai), S5 – po vieną paminėjimą kiekvienai iš 19 institucijų. Iš `out/dev-08` gauta
281 kortelė 13 paketų (`out/dev-08-verify`); antrasis, paprastas skaitytuvas sakinį oficialiame puslapyje rado 263 kortelėse iš 281.
Korteles nepriklausomai skaitė du tikrintojai (Claude Sonnet ir Claude Haiku, po vieną agentą paketui, vienas kito atsakymų nematė).
Trečias tikrintojas ginčams **nekviestas** (taupant žetonus), todėl galutinių žymų nėra – žemiau abiejų atsakymai atskirai.

**Sutapimas menkas:** dėl fakto sutarta 169 kortelėse iš 281 (kapa 0,32), dėl trūkumo – 149 (kapa 0,31). Priežastis – Haiku: ten, kur reikia
patvirtinti, kad vieneto *nėra* (A2, C2, S4a, dalis S1), jis beveik visada atsako „neaišku“ (A2 ir C2: 0 „taip“ iš 62). Kaip antras balsas
tokioms kortelėms jis nieko neduoda.

| Klasė, lygmuo | Kortelių | Sonnet: trūkumas taip / ne / neaišku | Haiku: taip / ne / neaišku | Abu „taip“ |
|---|---|---|---|---|
| A1 tvirti | 6 | 6 / 0 / 0 | 5 / 0 / 1 | 5 |
| A1 kandidatai | 10 | 3 / 7 / 0 | 3 / 7 / 0 | 3 |
| A2 tvirti | 10 | 9 / 1 / 0 | 0 / 0 / 10 | 0 |
| A2 kandidatai | 20 | 8 / 3 / 9 | 0 / 3 / 17 | 0 |
| C1 kandidatai | 5 | 1 / 4 / 0 | 1 / 3 / 1 | 1 |
| C2 tvirti | 18 | 14 / 2 / 2 | 0 / 0 / 18 | 0 |
| C2 kandidatai | 14 | 5 / 5 / 4 | 0 / 2 / 12 | 0 |
| E1 tvirti | 1 | 1 / 0 / 0 | 1 / 0 / 0 | 1 |
| B kandidatai | 9 | 1 / 4 / 4 | 1 / 4 / 4 | 0 |
| B2 kandidatai | 20 | 7 / 10 / 3 | 6 / 10 / 4 | 6 |
| D kandidatai | 20 | 0 / 19 / 1 | 0 / 6 / 14 | 0 |
| G1 kandidatai | 13 | 3 / 3 / 7 | 2 / 5 / 6 | 2 |
| S1 tvirti | 10 | 1 / 4 / 5 | 4 / 0 / 6 | 0 |
| S1 kandidatai | 20 | 13 / 3 / 4 | 6 / 0 / 14 | 1 |
| S2 kandidatai | 20 | 11 / 7 / 2 | 5 / 7 / 8 | 5 |
| S3a kandidatai | 20 | 0 / 1 / 19 | 1 / 11 / 8 | 0 |
| S4a kandidatai | 17 | 0 / 14 / 3 | 0 / 1 / 16 | 0 |
| S4b kandidatai | 4 | 0 / 4 / 0 | 0 / 2 / 2 | 0 |
| S5 kandidatai | 19 | 2 / 15 / 2 | 1 / 12 / 6 | 1 |
| S6a kandidatai | 5 | 2 / 3 / 0 | 1 / 3 / 1 | 1 |
| S6b kandidatai | 20 | 0 / 20 / 0 | 0 / 19 / 1 | 0 |

**Ką tai parodė apie įrankį (taisytina prieš užšaldymą).**
1. **S4b – įrankio klaida.** Visose 4 kortelėse abu tikrintojai sako, kad teiginys neteisingas: sąvoka nurodytoje vietoje yra (apibrėžimas
   yra aukštesniame vienete arba skliaustuose). Tai du atvejai, kiekvienas po dvi vietas.
2. **Pamestas viršutinis indeksas tarp tvirtų radinių.** Trijose tvirtose kortelėse (A2, C2, S1) nuorodoje parašyta „152“, „22“, „211“,
   o įstatyme yra 15², 2², 21¹. Tai registro teksto korektūros netikslumas (9 skyriaus 6 klausimas), ne nuoroda į neegzistuojantį vienetą;
   įrankis jų neskiria ir laiko tvirtais.
3. **S1 „tvirti“ nepatikimi.** Iš 10 Sonnet trūkumu pripažino 1. Keturi – kasmetinių įmokų nutarimai (vienkartiniai aktai, kuriems S1 žymos
   „vienkartinis“ neturi); kituose kortelė pati sako, kad nuostatos nebuvo ir priėmimo dieną arba kad tos dienos redakcija neperskaityta.
4. **Tvirtas radinys su istorijos išvada „dar neįsigaliojo“** (1 atvejis, C2): pagal 4 prielaidą jis neturėtų būti tarp tvirtų.

**Klasės, kuriose beveik nieko nepatvirtinta** (nesiaurinamos – 3.9 sprendimas, bet tai lemia, kiek verta leisti žetonų joms tikrinti):
S3a 0 iš 20 (Sonnet), S4a 0 iš 17, S6b 0 iš 20, D 0 iš 20 (sąmoningos nuorodos į senąjį kodeksą amnestijos aktuose), S5 1–2 iš 19;
G1 – 5 kortelės, kuriose viena kopija yra tik žyma „neteko galios“, atmestos abiejų.
**Klasės, kurios veikia:** A1 tvirti (5–6 iš 6), A2 ir C2 tvirti pagal Sonnet (9 iš 10 ir 14 iš 18), S2 (11 iš 20 pagal Sonnet, 5 – abu), B2 (6 iš 20 – abu).

**Kaina.** 24 agentų paleidimai sunaudojo apie 2,8 mln. žetonų (Sonnet 1,29 mln., Haiku 1,50 mln.) – apie 5 tūkst. vienam kortelės
perskaitymui (562 perskaitymai). Kiek iš to yra pastovi agento paleidimo dalis, neišmatuota. Tikrajam paleidimui tai reiškia: kaina maždaug
proporcinga kortelių skaičiui, taigi taupoma tik mažesniu mėginiu.

**Nepadaryta:** trečias tikrintojas nesutarimams (159 kortelės); S4b, indeksų, S1 ir „dar neįsigaliojo“ pataisos; testo pusė neliesta.

### 3.20. Keturios pataisos po tikrintojų peržiūros; skaitymo matavimas nepaliestoje pusėje (2026-12-13)

**Pataisos (protokolas v0.7).** Visos keturios kyla iš 3.19 – iš to, ką tikrintojai parašė prie atmestų kortelių. Nė viena radinių nešalina.
1. **S4b** (`serious.s4_definitions`): sąvokos ieškoma ne tik nurodytame punkte, bet ir dalyje, kuriai jis priklauso (apibrėžimas „N. Sąvoka – …: 1) …; 2) …“
   sąvoką įvardija dalyje), ir tekste skliaustuose („turėtos išlaidos (tiesioginiai nuostoliai)“ – anksčiau skliaustai buvo išmetami prieš lyginant).
2. **Pamestas viršutinis indeksas** (`check._hint`): jei nurodyto numerio nėra, bet yra toks pat su indeksu („152“ → 15²), radinys lieka, bet su priežastimi
   `maybe_lost_superscript` ir nebe tvirtas. Tai registro teksto korektūros netikslumas (9 skyriaus 6 klausimas).
3. **S1 tvirtumas** (`serious.s1_weak`): tvirtas tik jei nuostata matyta priėmimo dienos tekste arba neteko galios vėliau nei ta diena (`basis_not_seen_then`),
   ir jei aktas nėra vienų metų („… 2012 metams“, `citing_act_for_one_year`).
4. **Nuoroda „į priekį“** (`sample.settled`, `report`): tvirtas radinys, kurio istorijos išvada `not_yet_in_force`, mėginyje ir ataskaitoje skaičiuojamas atskirai
   (`target_not_yet_in_force`). Daroma po istorijos patikros, nes tik ji tai žino.
Testų po šių keturių pataisų 90 (trys nauji), visi praeina.

**Skaitymo matavimas nepaliestoje pusėje (plano 7 žingsnis; tik sandara, radiniai neskaičiuoti ir nežiūrėti).** Taisyklės darytos tik dev pusėje; čia jos
išmatuotos vieną kartą ir nebederintos.

| Matas | dev | nepaliesta pusė |
|---|---|---|
| **Medis paslėptas** (`flatcheck`): įstatymų išmatuota | 293 | 478 (51 puslapis be medžio, 28 – medžio sandara netvarkinga) |
| straipsnių, kurių visas tekstas pateko į tuos pačius vienetus | 9 574 iš 9 605 (99,68 %) | 14 892 iš 14 953 (99,59 %) |
| dalių praleista / išgalvota | 4 / 26 iš 40 620 | 37 / 61 iš 57 723 |
| punktų praleista / išgalvota | 43 / 58 iš 28 600 | 55 / 23 iš 37 030 |
| įstatymų, perskaitytų visiškai vienodai | 268 iš 293 (91,5 %) | 444 iš 478 (92,9 %) |
| **Tikri seni puslapiai** (`oldcheck`, paskutinis senas kiekvieno įstatymo puslapis): puslapių | 45 | 59 |
| straipsnių su ta pačia sandara kaip kitoje redakcijoje | 2 776 iš 2 787 (99,6 %) | 3 068 iš 3 108 (98,7 %) |
| dalių praleista / išgalvota | 5 / 3 iš 10 590 | 8 / 64 iš 10 927 |
| punktų praleista / išgalvota | 6 / 20 iš 6 710 | 50 / 123 iš 6 776 |
| puslapių, kuriuose nieko nepraleista ir neišgalvota | 35 iš 45 | 41 iš 59 |

**Išvada.** Su paslėptu medžiu skaitymas nepaliestoje pusėje toks pat kaip dev (99,6 % ir 99,7 % straipsnių). Tikruose senuose puslapiuose jis ten
prastesnis: 98,7 % straipsnių (dev 99,6 %), išgalvotų punktų 1,8 % (dev 0,3 %). Skirtumai susitelkę: trys puslapiai duoda 24 iš 64 išgalvotų dalių ir 82 iš 123
išgalvotų punktų. Tai sąžiningas apibendrinimo skaičius straipsniui; taisyklės dėl jo **nekeistos** (derinama tik dev pusėje).
Ką tai liečia: seni puslapiai naudojami tik istorijos, S2 ir S1 „tą dieną“ patikrose, o ten dalies ar punkto nebuvimas sename puslapyje be medžio jau dabar
nieko neįrodo (`unreadable_then`, 3.17). Pagrindiniai radiniai skaitomi iš dabartinių puslapių su medžiu ir nuo šio skaičiaus nepriklauso.
Failai: `data/flatcheck_test.json`, `data/oldcheck_test.json`.

**Dev pusė prieš ir po keturių pataisų** (`out/dev-08`, tie patys puslapiai; ankstesni failai – darbo kataloge, ne saugykloje).

| Kas | Prieš | Po | Kas pasikeitė |
|---|---|---|---|
| Pagrindiniai radiniai | 457 | 457 | nė vienas nedingo ir neatsirado |
| – tvirti A2 | 10 | 8 | 2 tapo kandidatais (`maybe_lost_superscript`) |
| – tvirti C2 | 18 | 17 | 1 tapo kandidatu (`maybe_lost_superscript`) |
| – tvirti iš viso (A1, A2, C2, E1) | 35 | 32 | |
| S1 tvirti | 10 | 2 | 4 tapo kandidatais dėl `basis_not_seen_then`, 4 – dėl `citing_act_for_one_year` |
| S1 iš viso | 53 | 53 | priežastis `basis_not_seen_then` pridėta dar 10 kandidatų |
| S4b | 4 | 0 | visi keturi buvo klaidingi (abu tikrintojai: sąvoka nurodytoje vietoje yra) |
| S3a, istorija | 285, 118 | 285, 118 | be pokyčių |
| Kilmės patikra | 845 | 841 | be keturių S4b |

S1 pataisa sutampa su tikrintojų vertinimu: tvirtas liko vienintelis S1 radinys, kurį Sonnet pripažino trūkumu, ir dar vienas, dėl kurio abu atsakė „neaišku“;
keturi, kuriuos Sonnet atmetė (vienų metų įmokų nutarimai), ir keturi „neaiškūs“ (nuostata nematyta priėmimo dienos tekste) tapo kandidatais.
Tvirtas C2 radinys su istorijos išvada `not_yet_in_force` faile `findings.jsonl` lieka tvirtas (istorija skaičiuojama vėliau); mėginyje ir ataskaitoje jis jau atskirai.

**Dar trys smulkios pataisos, rastos lyginant** (protokolas v0.7, testų 92):
1. **Tas pats teiginys tame pačiame sakinyje – vienas radinys** (`serious.once`). Jei įstatymas sakinyje paminėtas du kartus arba ta pati nuoroda parašyta tris kartus,
   anksčiau buvo rašomos kelios vienodos eilutės tuo pačiu `id` (dev pusėje 3 tokie atvejai, 4 perteklinės eilutės: B2 du, S2 vienas). Dabar viena eilutė su lauku `times`.
2. **G1 kortelė, kai pasikartoja straipsnio numeris** (`cards.card`): kortelėje nebuvo nei vietos, nei numerio, nei teksto („None str.“), todėl 3.19 mėginyje
   penkių tokių kortelių tikrintojai negalėjo vertinti. Dabar rodomas numeris ir abiejų straipsnių pradžia.
3. **G1 mėginys dviem sluoksniais** (`sample.stratum`): atskirai atvejai, kai viena kopija yra tik žyma „neteko galios“ (du galiojantys vienetai tuo pačiu numeriu – tik jei
   abi kopijos turi tekstą), ir atvejai, kai abi kopijos su tekstu. Radinių tai nekeičia.
Po šių pataisų dev pusė perskaičiuota dar kartą, kad `out/dev-08` atitiktų užšaldomą kodą (rezultatas – žemiau).

**Galutinis dev perskaičiavimas užšaldomu kodu** (2026-12-13, 22:49). Palyginti su ankstesniu: pagrindiniai radiniai, S3a, istorija – tie patys iki eilutės;
`serious.jsonl` 499 → 495 eilutės (3 radiniai, kurie buvo įrašyti kelis kartus, dabar po vieną su `times`), kilmės patikra 841.
Galutiniai dev skaičiai: pagrindiniai 457 (tvirti: A1 6, A2 8, C2 17, E1 1; kandidatai: A1 10, A2 57, B 9, C1 5, C2 15, D 282, G1 13; informaciniai: E2 13, G2 21), 76 įstatymuose iš 351;
gilesni: B2 107, S1 53 (2 tvirti), S2 73 ir 10 informacinių, S3a 285, S4a 17, S4b 0, S5 173, S6a 5, S6b 57. Ataskaitoje tvirtų A ir C radinių 30 (vienas C2 – nuoroda „į priekį“ – išskirtas).

### 3.21. Užšaldymas: protokolas v1.0-R1 (be teisininko) (2026-12-13)

**Sprendimai (projekto vadovo, 2026-12-13).** (1) Į saugyklą internete užšaldymo metu nekeliama: ji greičiausiai bus vieša ir turi būti tvarkinga. Užšaldoma vietoje.
(2) Tikrinimo dydis: mėginio tvarka nustatoma iš anksto, dydis – pradinis, vėliau gali būti didinamas ta pačia tvarka; tikrintojai paleidžiami tik gavus atskirą sutikimą, žinant tikslų kortelių skaičių.

**Mano klaida, kurią reikia įrašyti.** Projekto vadovui parašiau, kad 265 kortelių tikrinimas dviem tikrintojais kainuos 1,2–1,8 mln. žetonų. Skaičius buvo paremtas neišmatuota prielaida
apie pastovią agento paleidimo dalį. Išmatuota yra tik tiek: repeticijoje 562 kortelių perskaitymai = 2,8 mln., t. y. apie 5 tūkst. vienam. Pagal tai 265 kortelės – apie 2,6 mln.
Pasitaisiau tą pačią dieną; pradinis mėginys sumažintas, o taisyklė parašyta taip, kad dydį būtų galima keisti nepažeidžiant atsitiktinumo.

**Kas užšaldyta.**
- Protokolas v1.0-R1. Naujas, palyginti su v0.7: tikrintojai pagrindiniame paleidime – Sonnet ir Opus, „patvirtinta“ tik kai abu atsako „taip“, trečio tikrintojo nėra (7 sk.);
  vietinis užšaldymas failu `FREEZE.json` (8 sk.); mėginys – iš anksto nustatytos atsitiktinės tvarkos pradžia, pradinis skaičius `20261214`, N = 10 veikiančioms klasėms ir 5 silpnoms (12 sk.).
- Kodas: `ltlaw/sample.py` – tvarka vietoj vienkartinio mėginio (visa tvarka įrašoma į `sample.json`, todėl mėginį galima pratęsti); `ltlaw/freeze.py` – naujas.
  Tikrintuvo kodas (`check`, `serious`, `consol`, `history`, `parse`, `refs`) nuo galutinio dev perskaičiavimo nekeistas; `out/dev-08/manifest.json` kodo maiša skiriasi nuo užšaldytos tik dėl šių dviejų failų.
- Testai: 93, visi praeina. Puslapių saugykla: 9 052 puslapiai, visi sutampa su įrašytu SHA-256 (`store check`); tarp jų 162 nepaliestos pusės Lietuvos banko nutarimai, parsisiųsti šiandien (tik puslapiai).
- Dev pusėje šis mėginio planas duoda 148 korteles (33 tvirti radiniai, 115 kandidatų); nepaliestoje pusėje laukiama apie 170.

**Ko apie nepaliestą pusę žinota užšaldymo metu.** Tik sandara: skaitymo matavimas (3.20) ir tai, kad jos įstatymai skaitomi kaip nuorodų tikslai. Jos radiniai neskaičiuoti ir nematyti.
Išimtis – 12 finansų sektoriaus įstatymų, sunaudotų bandomajame etape (3 skyrius); jie į pagrindinį paleidimą negrįžta (`corpus.chosen`).

**Riba.** Užšaldymo laiko nepatvirtina joks išorinis liudytojas: yra tik `FREEZE.json` ir šis žurnalas tame pačiame kompiuteryje.

**Pagrindinio paleidimo pradžia.** Pirmą kartą paleista 2026-12-13 22:54 (`out/main-01/run.log`); sesija užsidarė po kelių sekundžių, nė vienas įstatymas nepatikrintas ir nė vienas
radinys neįrašytas (kataloge buvo tik `run.log`). 2026-12-14 09:06 ta pati komandų seka paleista iš naujo; prieš tai `freeze check` patvirtino, kad užšaldyti failai nepakeisti.
Tai tas pats vienintelis paleidimas, ne antras bandymas: tarp abiejų pradžių niekas nežiūrėta ir nekeista.

**Antras nutrūkimas ir ryšio sutrikimas (2026-12-14).** 09:06 paleista seka baigė `run_check` (09:07) ir `serious` (09:30), o `consol undeclared` nutrūko 09:37 po 73 įstatymų
(procesas nutrauktas iš išorės, klaidos pranešimo žurnale nėra). Tikrindamas radau rimtesnį dalyką: per tas septynias minutes neparsisiųstas nė vienas priimtas aktas, ir visi 42 tuo metu
rasti S3a radiniai (8 įstatymuose) turėjo priežastį `named_acts_not_read`. Registras tuo metu buvo nepasiekiamas; po penkių nesėkmių iš eilės įrankis, kaip ir numatyta, nustojo klausti
ir toliau dirbo be aktų. 10:17 vienas bandomasis užklausimas pavyko, o pirmo iš tų radinių aktas (XIII-201) parsisiuntė ir jame yra naujoji formuluotė – taigi tas radinys buvo tik ryšio pasekmė.

**Ką padariau, nekeisdamas užšaldyto įrankio.** (1) Iš `consol_progress.jsonl` pašalinti 8 įstatymų įrašai, kuriuose yra neperskaitytas aktas – jie skaičiuojami iš naujo; 65 įstatymų
įrašai palikti (jų rezultatas nuo aktų nepriklausė). Nutrūkusio failo kopija palikta darbo kataloge. (2) Du pagalbiniai failai šalia įrankio, ne `FREEZE.json` sąraše:
`ops/requeue.py` (prieš kiekvieną `consol undeclared` pradžią pamiršta įstatymus su neperskaitytu aktu) ir `ops/acts_ok.py` (po žingsnio tikrina, ar registras atsakė į kiekvieną užklausą;
priimtinas tik atsakymas 404 – „tokio teksto nėra“). Jei registras neatsakė, žingsnis kartojamas iki trijų kartų, kitaip seka sustoja. Tas pats taikoma `consol origin`.
Jokia taisyklė nepakeista: tai tik priverčia tą patį užšaldytą įrankį tą patį įstatymą suskaičiuoti dar kartą, kai pirmą kartą jis negavo duomenų. `freeze check` – be pokyčių.

**Riba, kurią tai parodė.** Užšaldytas kodas ryšio sutrikimo neatskiria nuo „akto nėra“: abiem atvejais radinys gauna tą pačią priežastį. Dev pusėje tai pagauta ir pataisyta (3.18),
bet kontrolinio taško atžvilgiu – ne. Todėl pagrindinio paleidimo S3a ir kilmės skaičiai skelbiami tik iš žingsnių, kuriuose `acts_ok` atsakė „taip“.

**Mano paleidimo klaida: istorijos žingsnis be tinklo (2026-12-14).** Pagrindinio paleidimo komandų sekoje visiems žingsniams buvau nustatęs `LTLAW_OFFLINE=1`. README sekoje tokio
nustatymo nėra. Istorijos žingsniui (`history`) reikia ir senesnių nei 2015 m. redakcijų, o iš anksto buvo parsiųstos tik redakcijos nuo 2015-01-01 ir paskutinė senesnė. Dev pusėje
trūkstami puslapiai buvo parsiųsti ankstesniuose paleidimuose, todėl ten klaidos nebuvo; nepaliestoje pusėje 42 iš 80 istorijos patikrų baigėsi `error` (puslapio nėra diske),
tarp jų 13 iš 25 tvirtų radinių. Kiti žingsniai nenukentėjo: `serious_metrics.json` nėra nė vieno `S2_*_edition_not_on_disk`, `consol` lygina tik redakcijas nuo 2015 m., o kilmės
žingsnis senų redakcijų neskaito. Taisymas: kai seka baigsis, `ops/redo_history_errors.py` pašalins tik `error` įrašus, `history` bus paleistas su tinklu (tas pats užšaldytas kodas,
1 užklausa per 2 s), tada iš naujo `report`. Tai įrankio darbo pabaigimas, ne taisyklių keitimas. Pastebėta peržiūrint verdiktų skaičius, dar prieš sudarant imtį.

**Pirmoji peržiūra tekste (2026-12-14, po paleidimo, taisyklės nekeistos).** Naudotojo prašymu peržiūrėjau didžiausios galimos įtakos radinius pačiame saugomame tekste.
Tai mano skaitymas, ne tikrintojų verdiktas, ir į skaičius jis neįeina. Kas paaiškėjo apie tvirtus radinius (25):
- 8 radiniai Azartinių lošimų įstatyme (nuoroda į 6 str. 1 d. 3^2 p.) yra įrankio klaida: punktas tekste yra (po 3^1 punkto su a) ir b) papunkčiais), įrankis jo neranda. Viena priežastis.
- Socialinės paramos mokiniams įst. 5 str. 4 d. → 15 str. 4 d. 4 p.: punktas yra, bet registro tekste parašytas „.4)“ (taškas prieš skaičių), todėl įrankis jo neatpažino. Tai registro teksto riktas, ne nuorodos klaida.
- ANK 256 str. 8 d. → 7 d.: puslapyje yra trys to paties straipsnio redakcijos (dabartinė ir būsimos); nuoroda iš vėlesnės redakcijos patikrinta pagal pirmąją. Įrankio riba: straipsnis su keliomis redakcijomis viename puslapyje.
- 2 radiniai Pašarų įstatyme – nuorodos į dar neįsigaliojusią dalį (`not_yet_in_force`), ataskaitoje atskirti.
- Likę 14 (UTPĮ 140^8 – 3, CK – 3, CPK 631, Architektų rūmų, Gyventojų registro, VU statutas, Muitinės, pensijų indeksavimo 2022 m. – 3) tekste atrodo tikri arba nepaneigti.
Kandidatai, kurie tekste pasitvirtino: Kelių transporto kodekso 8^1 str. 7 d. („8 straipsnio 4 dalies 4 ir 5 punktuose“, o punktai yra 2 dalyje), Viešojo administravimo įst. 34 str. 2 d. 5 p.
(„33 straipsnio 2 dalies 1 ir 2 punktuose“, o punktai yra 3 dalyje), Valstybės garantuojamos teisinės pagalbos įst. 18 str. 9 d. („4 dalyje“ vietoj „4 punkte“). S2 klasėje tikri atrodo
CK 2.131 str. 4 d. → 2.66 str. 5 d. ir Visuomenės informavimo įst. 41 str. 2 d. 10 p. → 22 str. 10 d.; ANK S2 radiniai (291, 420, 96 str.) ir Pelno mokesčio, Mokslo ir studijų, UTPĮ 44 str.
radiniai – ne klaidos: nuoroda įrašyta kartu su nauja dalimi, o įrankis nuorodos amžių nustato pagal eilutės buvimą straipsnyje. Konstitucinio Teismo įst. 29 str. 6 d. → 77 str. 3 d.
(kandidatas) – įrankio skaitymo klaida: 77 straipsnio trečia ir ketvirta pastraipos puslapyje yra, bet medyje jų nėra.
Pagal protokolo 8.5 punktą šios įrankio klaidos aprašomos ir taisomos kitoje versijoje; šio paleidimo skaičiai skelbiami tokie, kokie gauti.

### 3.22. Pagrindinis paleidimas nepaliestoje pusėje (`out/main-01`, 2026-12-14)

**Kas paleista.** Užšaldytas įrankis v1.0-R1 (`FREEZE.json`), vienas paleidimas per 545 nepaliestus įstatymus ir 296 Lietuvos banko nutarimus. `freeze check` prieš paleidimą, po kiekvieno
pratęsimo ir pabaigoje: „the working files are the frozen ones“. Puslapių saugykla pabaigoje: 9 992 puslapiai, visi sutampa su įrašytu SHA-256, 0 blogų (prieš paleidimą 9 052).

**Eiga ir nukrypimai** (išsamiau – trys pastraipos 3.21 pabaigoje ir dvi virš šio skyriaus):
- 2026-12-13 22:54 pirmoji pradžia nutrūko po kelių sekundžių (sesija užsidarė), nieko nesuskaičiuota. 2026-12-14 09:06 paleista iš naujo.
- `run_check` 09:06–09:08, `serious` 09:08–09:30. `consol undeclared` 09:30–09:37 nutrūko po 73 įstatymų, o registras tuo metu neatsakė; 8 įstatymai, įvertinti be priimtų aktų,
  suskaičiuoti iš naujo (10:19–10:58; antras praėjimas dėl 2 neatsakytų užklausų). `consol origin` 11:18–11:42 (antras praėjimas dėl 7 neatsakytų užklausų).
  Abu žingsniai užbaigti tik tada, kai `ops/acts_ok.py` atsakė „yes“. Iš viso parsiųsti 706 priimti aktai.
- `history` pirmą kartą paleistas be tinklo (mano klaida komandų sekoje): 42 iš 80 patikrų neturėjo senų redakcijų puslapių. Pakartota su tinklu per `ops/history_online.py`
  (tas pats užšaldytas `check_one`, 11:44–12:05, vieną kartą nutrūko užsidarius sesijai ir pratęsta): 0 klaidų.
- `pilot_fetch then` (64 puslapiai), antras `serious`, `report` – be nukrypimų.
- Pagalbiniai failai `ops/requeue.py`, `ops/acts_ok.py`, `ops/history_online.py` nėra užšaldyto įrankio dalis ir nekeičia nė vienos taisyklės; jie tik priverčia tą patį kodą
  suskaičiuoti įstatymą ar radinį dar kartą, kai pirmą kartą jis negavo duomenų.

**Skaičiai** (greta – dev pusė, `out/dev-08`).

| | nepaliesta pusė | dev pusė |
|---|---|---|
| įstatymų | 545 | 351 |
| nuorodų rasta / patikrinta | 22 626 / 20 449 (90,4 %) | 21 264 / 18 145 (85,3 %) |
| pagrindiniai radiniai / įstatymų su bent vienu | 160 / 67 | 457 / 76 |
| tvirti: A1, A2, C2, E1 | 7, 13, 5, 0 (25, 12 įstatymų) | 6, 8, 17, 1 (32) |
| kandidatai: A1, A2, B, C1, C2, D, G1 | 9, 37, 25, 1, 8, 22, 13 | 10, 57, 9, 5, 15, 282, 13 |
| info: E2, G2 | 17, 3 | 13, 21 |
| B2 | 180 | 107 |
| S1 (tvirti / kandidatai) | 10 / 52 | 2 / 51 |
| S2 (kandidatai / info) | 32 / 0 | 73 / 10 |
| S3a (įstatymų) | 327 (68) | 285 (73) |
| S4a, S4b | 23, 3 | 17, 0 |
| S5 (institucijų) | 238 (26) | 173 (19) |
| S6a, S6b | 6, 56 | 5, 57 |

- **Istorija** (80 A ir C klasių radinių): `never_existed` 40, `removed_without_placeholder` 17, `broke_later` 15, `no_editions` 4, `born_broken` 2, `not_yet_in_force` 2.
  Tvirtų (25): `never_existed` 11, `broke_later` 7, `no_editions` 3, `removed_without_placeholder` 2, `not_yet_in_force` 2. Ataskaitoje tvirtų 23, du „į priekį“ atskirti.
- **S1 tada:** `existed_then` 29, `unreadable_then` 17, `in_force_soon_after` 5, `absent_then` 2, netikrinta 9.
- **S3a:** 216 be silpnos priežasties, 107 `no_linked_act_to_check`, 4 `named_acts_not_read` (aktai, susieti Seimo bazės numeriu, kurių teksto registras neduoda – 9 tokie numeriai).
- **Kilmė** (665): `in_original_text` 270, `in_amending_act` 229, `whole_law_reenacted_not_traced` 131, `no_linked_act` 20, `acts_unavailable` 7, `not_in_original_text` 5, `not_in_linked_acts` 3.
- D klasės nepaliestoje pusėje tik 22 (dev – 282): čia nėra amnestijų ir kitų vienkartinių aktų, kurie dev pusėje davė beveik visus D radinius; sluoksnis `one_off_act` tuščias.

**Tikrinimo imtis** (`out/main-01-verify`, protokolo 12 skyrius, sėkla `20261214`, N = 10 / 5): **140 kortelių** 10 paketų – 33 tvirti (A1 7, A2 11, C2 5, S1 10; du A2 „į priekį“ pagal
taisyklę perkelti į kandidatus) ir 107 kandidatai (A1 9, A2 10, B 10, B2 10, C1 1, C2 8, D 3, G1 8, S1 10, S2 10, S3a 5, S4a 5, S4b 3, S5 5, S6a 5, S6b 5).
Numatoma kaina dviem tikrintojams: 140 × 2 × ~5 tūkst. ≈ 1,4 mln. žetonų; vien tvirtiems (33) ≈ 0,33 mln. Tikrintojai nepaleisti – laukiama naudotojo sprendimo.

**Ką jau žinau prieš tikrintojus** (pastraipa „Pirmoji peržiūra tekste“ aukščiau): bent 11 iš 25 tvirtų A/C radinių nėra klaidos (8 – viena įrankio klaida Azartinių lošimų įstatyme,
1 – registro teksto riktas, 1 – kelios straipsnio redakcijos viename puslapyje, 2 – „į priekį“). Dev pusėje Sonnet patvirtino 29 iš 34 tvirtų; čia dalis bus mažesnė.
Tai ir yra nepaliestos pusės paskirtis: parodyti, kiek taisyklės, derintos vienoje pusėje, tinka kitai. Skaičiai skelbiami tokie, kokie gauti (protokolo 8.5 p.).

### 3.23. Papildomos patikros už protokolo ribų: cituojamų aktų datos, pasibaigę terminai (`out/extra-01`, 2026-12-14)

**Kodėl.** Palyginus su italų projektu (jų README, 2026-12-08: v1 – 245 190 aktų, 1 647 klaidos; v2 – 116 748 valstybės pastraipos, 3 002 su klaida,
iš jų 750 – neteisinga cituojamo akto data) paaiškėjo, kad trijų jų rūšių mūsų įrankis neieško: cituojamo akto datos ar numerio, termino, pasibaigusio
dar prieš priimant aktą, ir žodžiais bei skaitmenimis parašyto skaičiaus nesutapimo. Naudotojas paprašė jas paleisti ant to, kas jau yra diske, nieko nesiunčiant.
**Mano klaida pokalbyje:** pirma pasakiau, kad neieškome ir pasikartojančių žodžių bei neįmanomų datų; tai netiesa – jos yra protokole (E2, E1).

**Kas tai yra ir kas ne.** Tai nėra užšaldyto įrankio dalis ir nėra protokolo v1.0-R1 dalis: `ops/flattext.py` (paprastas pastraipų skaitymas be redaktorių
pastabų) ir `ops/extra_checks.py` (patikros). Užšaldyti failai neliesti (`freeze check` – tie patys). Pagrindinio paleidimo skaičiai nesikeičia; šie radiniai
į juos neįeina. Jei rūšys liks, jos turi būti aprašytos kitoje protokolo versijoje.

**Eiga.** Taisyklės derintos tik derinimo pusėje (keturi leidimai: raidžių dydis ES aktų rūšyse; data turi stovėti prie pat akto pavadinimo; Lietuvos banko
valdybos pirmininko įsakymų numerio forma; ES aktų numerio metų taisyklė). Tada užfiksuotas kodas (`extra_checks.py` SHA-256 `2dd14427…ed0368`,
`flattext.py` `43438a1b…7f4c48`) ir vienu kartu paleista nematyta pusė bei visi tekstai. Po to taisyklės nekeistos. Skaityta: 908 įstatymai, 585 Lietuvos
banko nutarimai, 1 534 priimti (keičiantys) aktai – 690 689 pastraipos. Priimtų aktų pusė priskirta pagal identifikatoriaus maišos lyginumą.
Tikrosios ES aktų datos patikrintos EUR-Lex puslapiuose (11 aktų, skaityta naršyklėje, nieko nesaugota).

**Rūšys ir skaičiai (visi tekstai).**

| rūšis | kas tikrinama | rasta | po skaitymo |
|---|---|---|---|
| K2 | tas pats aktas (rūšis ir numeris) cituojamas su skirtingomis datomis; 7 543 citatos, 2 388 skirtingi aktai, 1 079 cituojami bent dviejuose dokumentuose | 9 grupės (23 citatos) | 8 grupės tikros, 1 – skirtingi leidėjai (LB valdyba ir Vertybinių popierių komisija, abiejų Nr. 4) |
| K1 | citatos data prieš lenteles diske (`titles.csv`, priimtų aktų antraštės, `secondary.csv`); patikrinta 98 + 1 098 | 12 | 1 kandidatas (Pataisos darbų kodeksas); 11 klaidingų – „I-“ numeriai kartojasi (Aukščiausioji Taryba 1990–1992 ir Seimas 1992–1996) |
| K3 | ES reglamentas cituojamas numeriu be metų | 1 | 1 tikras |
| K4 | ES akto numerio metai ir datos metai skiriasi dvejais ar daugiau; patikrinta 5 304 | 4 | 1 tikras, bet tik priimtame 2004 m. tekste; 3 klaidingi (metų taisyklė neskaito „2100/94“ ir „70/2008/EB“) |
| T1 | „iki <data>“ su pareigos veiksmažodžiu, kai data ankstesnė už akto priėmimą | 25 (T1i be veiksmažodžio – 695, neskaityta) | 2 aiškūs, 3 – terminas tik perrašytas keičiant kitą sakinio vietą, kiti – praeities aprašymas |
| N1 | skaičius skaitmenimis ir žodžiais | 45 poros, 0 nesutapimų | – |
| P1 | ta pati pastraipa du kartus iš eilės | 0 (derinimo pusėje iki sugriežtinimo – vien lentelės ir formos) | – |
| E1x | neįmanoma data visose pastraipose | 2 | 1 jau žinomas (E1, dev), 1 naujas – 1999 m. keičiančio įstatymo pereinamojoje nuostatoje, kurią registras spausdina puslapio gale |
| E2x | tas pats žodis du kartus | 32 | 1 tikras („mutandis mutandis“), 1 – registro redaktorių sąraše („įstatymas įstatymas“), kiti – taisyklinga kalba („fondų fondų“, „asmens asmens kodas“) |

**Patvirtinta tekste (galiojančios redakcijos).** Tikroji data – iš EUR-Lex.

| įstatymas | vieta | parašyta | turi būti | pusė |
|---|---|---|---|---|
| Finansinių priemonių rinkų (`TAR.AB7AFE2F35B2`) | priedo 8 p. | 2014 m. gegužės 14 d. direktyva 2014/65/ES | gegužės 15 d. | dev |
| Kibernetinio saugumo (`5468a25089ef11e4a98a9f2247652cf4`) | priedo 4.1.2 | 2013 m. birželio 26 d. reglamentas (ES) Nr. 648/2012 | 2012 m. liepos 4 d. | test |
| Krizių valdymo ir civilinės saugos (`TAR.C15592B096FA`) | priedo 4.1.2 | tas pats | 2012 m. liepos 4 d. | test |
| Pašarų (`TAR.5B55C0654B4A`) | 3 str. 2 d. | 2016 m. kovo 29 d. reglamentas (ES) 2016/429 | kovo 9 d. | test |
| Bankų (`TAR.B6B636C7384A`) | 52 str. 1 d. | 2023 m. rugsėjo 13 d. reglamentas (ES) 2023/1803 | rugpjūčio 13 d. | dev |
| ANK patvirtinimo, įsigaliojimo ir įgyvendinimo tvarkos (`4ebe66c0262311e5bf92d6af3f6a2e8b`) | kodekso priedas | 2019 m. birželio 28 d. reglamentas (ES) 2019/1243 | birželio 20 d. | test |
| Žemės ūkio, maisto ūkio ir kaimo plėtros (`TAR.80CA64E588A1`) | priedas | 2019 m. liepos 20 d. reglamentas (ES) 2019/1243 | birželio 20 d. | dev |
| Reklamos (`TAR.303FC0152D04`) | 18 str. 1 d. | 2012 m. gruodžio 22 d. reglamentas (ES) Nr. 528/2012 | gegužės 22 d. | dev |
| Koncesijų (`TAR.6A449FCC534B`) | 30 str. 1 d. | 2019 m. rugsėjo 11 d. įgyvendinimo reglamentas (ES) 2019/1780 | rugsėjo 23 d. | test |
| Įmonių ir įmonių grupių atskaitomybės (`a71c2bf036d511efbdaea558de59136c`) | priedo 2 p. | reglamentas (EB) 2023/1803 | (ES) | test |
| Akcizų (`TAR.B9E1D301256F`) | 3 str. 5 d. | reglamento (EB) Nr. 684 | Nr. 684/2009 | dev |
| BK patvirtinimo ir įsigaliojimo (`TAR.88059DE4EB75`) | 2 str. 4 d. | Pataisos darbų kodeksas, patvirtintas 1971 m. birželio 15 d. įstatymu Nr. VIII-7 | registre – 1971-07-15 (kandidatas, netikrinta kitame šaltinyje) | dev |
| Teisėkūros pagrindų (`TAR.B4FA4C56B8D5`) | 28 str. 1 d. | Vyriausybė iki 2012 m. rugsėjo 1 d. pateikia Seimui… | įstatymas priimtas 2012-09-18 | dev |
| Geležinkelių transporto eismo saugos (`TAR.C7A984833333`) | 1 str. 3 d. | mutandis mutandis | mutatis mutandis | test |

Tik priimtuose tekstuose (dabartinėje redakcijoje nerasta arba aktas ne įstatymų sąraše): Politinių organizacijų įstatymas (priimtas 2022-09-15) 38 str. 3 d. –
„Vyriausybė iki 2022 m. rugpjūčio 31 d. priima…“; Įstatymas dėl užsieniečių teisinės padėties (2004 m. tekstas) – „1990 m. spalio 29 d. Tarybos direktyva
93/96/EEB“ (tikra – 1993 m.); Socialinių išmokų perskaičiavimo ir mokėjimo laikinasis įstatymas – reglamentas 1408/71 su paskelbimo data (liepos 5 d.) vietoj
priėmimo (birželio 14 d.); direktyva 2014/65/ES su gegužės 14 d. dar keturiuose Finansinių priemonių rinkų įstatymo keitimuose; Koncesijų įstatymo keitimas su ta
pačia rugsėjo 11 d. Perrašyti pasibaigę terminai: Alternatyviųjų degalų įstatymo keitimas XV-113 (priimtas 2025-01-14, „iki 2025 m. sausio 1 d.“), Švietimo
įstatymo keitimo keitimas XIV-1263, Vandens įstatymo keitimas XIV-2311.

**Pamoka apie balsų daugumą.** K2 taisyklė žymi rečiau pasitaikančią datą. Direktyvos 2014/65/ES atveju klaidinga buvo dažnesnė (5 dokumentai prieš 3), o
reglamento 2023/1803 atveju iš atminties buvau tikras dėl rugsėjo – EUR-Lex rodo rugpjūtį. Todėl K2 radinys yra „bent viena iš datų klaidinga“, o kuri –
sprendžia tik oficialus akto tekstas.

**Žinomos šio kodo klaidos (po nematytos pusės netaisytos):** K1 nemato, kad „I-“ numeriai kartojasi; K4 metų taisyklė klysta su „2100/94“ ir sprendimų
numeriais „70/2008/EB“; K2 rakte nėra leidėjo; paprastas skaitymas nenukerpa registro sąrašo puslapio gale (iš ten „įstatymas įstatymas“ ir 1999 m. keitimo
nuostata); T1 lygina tik su pirminio priėmimo data, todėl vėlesniais keitimais įrašytų pasibaigusių terminų suvestinėje redakcijoje nemato.

**Ko nepatikrinta.** Iš 2 144 įstatymuose ir nutarimuose cituojamų aktų 1 460 cituojami tik viename dokumente (ES – 867, Vyriausybės ir kiti nutarimai – 489,
Seimo aktai – 71, kiti – 33): jų datos nėra su kuo palyginti. Tam reikia tikrųjų datų šaltinio: ES aktams – EUR-Lex, nacionaliniams – registro dokumentų
sąrašo (metaduomenų be tekstų; žvalgybos metu siųstas failas diske nebelaikomas). Nesiųsta – laukiama naudotojo sprendimo.

### 3.24. Radinių puslapis pagal poveikį (`docs/radiniai.html`, 2026-12-14)

Naudotojo prašymu visi radiniai, turintys bent kokį patvirtinimą, surašyti į vieną puslapį ir surikiuoti nuo didžiausio galimo poveikio iki mažiausio
(ne pagal tikrumą). Puslapį generuoja `ops/make_radiniai.py` (už užšaldymo ribų; skaito tik `out/dev-08`, `out/main-01`, `out/pilot-01` rezultatus ir
skaitytojų verdiktus). 98 įrašai apima 163 įrankio pažymėtas nuorodas: 11 didžiausio, 35 didelio, 32 vidutinio, 20 mažo poveikio.

**Kas čia yra vertinimas.** Poveikio lygis ir du paaiškinimo sakiniai prie kiekvieno įrašo parašyti ranka; tai autoriaus, ne teisininko, vertinimas.
Tikrumas rodomas atskiromis žymomis: „patikrinta tekste“ (pačių pažiūrėta į dabartinį tekstą, registro lentelę ar EUR-Lex) ir AI skaitytojų balsai.

**Šalutinis radinys.** Prieš rikiuojant, 40 `dev-08` kandidatų tikslai patikrinti užšaldyto įrankio medyje. `dev-08` paleistas prieš 3.20 pataisas, todėl
dalis jo radinių pasenę: 5 Aplinkos apsaugos įstatymo A2 (15 ir 37 str.) yra netikri – nurodytos dalys yra, tik sunumeruotos žodžiais; Finansinių
priemonių rinkų įstatymo „30 straipsnio 21 dalis“ greičiausiai yra 2¹ dalis. Jie į puslapį neįtraukti. Kiti 35 patikrinti tikslai pasitvirtino (vietos
nėra arba ji pažymėta netekusia galios). Derinimo pusės skaičiai skelbimui turi būti imami tik iš paleidimo su užšaldytu įrankiu, ne iš `dev-08`.

**Papildymas tą pačią dieną: šaltiniai.** Naudotojui pasakius, kad neaišku, kurios redakcijos skaitytos, prie kiekvieno įrašo pridėtas šaltinių blokas:
skaityta suvestinė redakcija (nuo–iki, iš teksto antraštės), tikslus parsiųstas adresas ir parsiuntimo data (iš `data/raw`, `data/secondary`,
`data/acts` metaduomenų), tikslo redakcija ir būsena, panaikinęs aktas, redakcijų istorijos išvada (`history.jsonl`), nuorodą įrašęs aktas
(`origin.jsonl`), S2 atveju – ankstesnė redakcija, su kuria lyginta; rankiniams K įrašams – EUR-Lex adresas. Nieko naujo nesiųsta ir neskaičiuota.

### 3.25. Registro atvirų duomenų matavimas visam aktų masyvui (2026-12-15)

Klausimas: ar galima apimti ne 908 įstatymus, o visus registro aktus (teisininko pastaba, kad teisės aktų yra šimtai tūkstančių).
Nieko nesiųsta, išskyrus mažas imtis; užšaldyti failai neliesti; pirmo etapo skaičiai nesikeičia.

Šaltinis – `get.data.gov.lt/datasets/gov/lrsk/teises_aktai` (CC BY 4.0), trys lentelės:

| Lentelė | Eilučių (`count()`) | Kas viduje | Vid. teksto dydis imtyje (60 eil.) |
|---|---|---|---|
| `Dokumentas` | 483 406 | metaduomenys ir visas plokščias tekstas (`tekstas_lt`) | 11,5 kB (mediana 3,3 kB) |
| `Suvestine` | 358 328 | suvestinės redakcijos: tekstas, `galioja_nuo`, `galioja_iki` – visa redakcijų istorija | 24,2 kB (mediana 6,6 kB) |
| `Priedas` | 127 119 | priedų tekstai | 4,4 kB (mediana 34 B) |

- Būsena „galioja“: 390 145 aktai (tarp jų ir keitimo aktai).
- 4 000 eilučių metaduomenų imtis, galiojantys (3 224): valstybės institucijų ir įstaigų aktai 53 %, savivaldybių 25 %, teismų dokumentai 21 %;
  pagal rūšį: įsakymas 31 %, sprendimas 21 %, nutartis 19 %, nutarimas 14 %, potvarkis 5 %, įstatymas 3,5 %, dekretas 3 %.
- Greitis: 60 eilučių su tekstais per 0,2–0,3 s; 4 000 metaduomenų eilučių per 0,6 s.
- Vertinimas (iš mažų imčių, pasiskirstymas su ilga uodega, todėl paklaida didelė): visi tekstai apie 15 GB (galimas intervalas 10–30 GB),
  suspaudus apie 3–7 GB; siuntimas su pauzėmis – kelios valandos.

Išvada: visą registrą su redakcijų istorija galima gauti iš oficialių atvirų duomenų per kelias valandas; e-tar puslapių po vieną siųsti nereikia.
Ribojimas: tekstas plokščias (viršutiniai indeksai, pvz. 140⁸, virsta „1408“), todėl nuorodas reikės derinti su jau turimais įstatymų medžiais iš e-tar HTML.
Tai būtų antras etapas su nauja protokolo versija; sprendimą siųsti priima naudotojas.

### 3.26. Viso registro atvirų duomenų kopija (pradėta 2026-12-15)

Naudotojo sprendimas: siųsti visą registro atvirų duomenų kopiją į jo išorinį diską (aplankas `E:\ltlaw`, prieiga suteikta per aplanko parinkimą).
Vieta: `E:\ltlaw\register-2026-12-15`. Skriptas: `ops/fetch_register.py` (ne užšaldyto įrankio dalis, jo taisyklių nekeičia).

- **Šaltinis:** `get.data.gov.lt/datasets/gov/lrsk/teises_aktai` (CC BY 4.0), lentelės `Dokumentas`, `Suvestine`, `Priedas`, visi laukai, kaip grąžina tarnyba.
- **Būdas:** viena užklausa vienu metu, eilutės rikiuojamos pagal `_id`, kita dalis prašoma nuo paskutinio gauto `_id`
  (`sort(_id)&_id>"…"&limit(n)`); dalies dydis 1 000 eilučių (`Suvestine` – 500), po klaidos mažinamas; 1 s pauzė tarp užklausų;
  po 5 klaidų iš eilės sustoja. Naudotojo agentas `research-script`, kaip ir ankstesnėse šios tarnybos užklausose.
- **Saugojimas:** kiekviena dalis – `<lentelė>/part-NNNNN.jsonl.gz` (viena eilutė = vienas JSON įrašas), `manifest.jsonl` su eilučių skaičiumi,
  pirmu ir paskutiniu `_id`, dydžiais ir SHA-256; `state.json` – kur sustota; `progress.log` – eiga.
- **Pertraukimas:** dalis rašoma į `*.tmp` ir pervadinama tik baigta, būsena keičiama atomiškai; paleidus tą pačią komandą tęsiama nuo
  paskutinės baigtos dalies. Failas `STOP` aplanke sustabdo po einamos dalies. Sustoja ir likus mažiau nei 5 GB laisvos vietos.
  Patikrinta mažoje imtyje (4 + 1 + 1 dalys, imituotas nutraukimas): eilutės be spragų ir dublikatų, SHA-256 sutampa su manifestu.
- **Žinomas netikslumas:** registras siuntimo metu gali keistis. Įrašas, atsiradęs su mažesniu `_id` jau praėjus tą vietą, nepateks;
  todėl `state.json` fiksuoja lentelės eilučių skaičių pradžioje ir pabaigoje.
- Esami puslapiai `D:\lithuanian-law-pages` nejudinti – jais remiasi užšaldyto įrankio paleidimai.

Rezultatas (eilutės, dydis, trukmė, skaičių sutapimas) bus įrašytas siuntimui pasibaigus.

**3.26 rezultatas (2026-12-15).** Siuntimas baigtas per 64 min (10:42–11:46), klaidų 0, nė vienos pakartotos užklausos.

| Lentelė | Eilučių | Tarnybos skaičius pradžioje / pabaigoje | Dalių | Tekstas | Suspausta |
|---|---|---|---|---|---|
| `Dokumentas` | 483 406 | 483 406 / 483 406 | 484 | 7,11 GB | 1,70 GB |
| `Suvestine` | 358 328 | 358 328 / 358 328 | 717 | 11,11 GB | 2,37 GB |
| `Priedas` | 127 119 | 127 119 / 127 119 | 128 | 3,53 GB | 0,35 GB |

Iš viso 21,8 GB, suspausta 4,4 GB. Patikrinta: manifestų eilučių sumos lygios lentelių skaičiams, failų dydžiai sutampa su manifestu,
`_id` tarp dalių griežtai didėja (nėra persidengimų). Dalių SHA-256 – `manifest.jsonl` failuose.

### 3.27. Registro kopijos inventorius (2026-12-15)

Skriptai: `ops/register_inventory.py` (→ `out/register-01/inventory.json`, `inventory.md`) ir `ops/register_index.py`
(→ `E:\ltlaw\register-2026-12-15\index.sqlite`, 407 MB: metaduomenys, teksto ilgis ir vieta kiekvienam aktui, redakcijai, priedui).
„Keitimo aktas“ čia nustatomas tik pagal pavadinimą (pakeitim-, papildym-, „netekus- galios“ ir pan.) – tai apytikslis požymis.

| Grupė | Galioja | Iš jų ne keitimo aktai |
|---|---|---|
| Valstybės institucijų ir įstaigų teisės aktai | 205 949 | 109 729 |
| Savivaldybių teisės aktai | 91 336 | 60 550 |
| Teismų dokumentai | 84 262 | 84 147 |
| Tarptautiniai dokumentai | 1 539 | 1 389 |
| Iš viso (su grupės neturinčiais) | 390 145 | 262 440 |

Būsenos: galioja 390 145, negalioja 92 610, neįsigaliojęs 633, sustabdytas 18. Be teksto – 37 aktai.

- **Redakcijos.** 358 328 eilutės priklauso 199 532 aktams. 144 703 aktai turi vienintelę neterminuotą „redakciją“ – tai tiesiog dabartinis
  tekstas (tokią turi ir keitimo aktai), ne istorija. Tikrą istoriją (≥ 2 redakcijos) turi 51 222 aktai: 2–5 redakcijos – 43 054,
  6–20 – 7 398, daugiau kaip 20 – 770. Tuščių redakcijų tekstų – 2 114.
- **Teismų dokumentai** – nuasmeninti sprendimai su visu tekstu, beveik visi nuo 2010 m.: LVAT nutartys 52 476 ir sprendimai 3 162,
  LAT nutartys 25 729, teismingumo nutartys 1 375, Konstitucinio Teismo nutarimai 509 ir sprendimai 168.
- **Daugiausia galiojančių ne keitimo aktų išleido:** Vyriausybė 24 369, Prezidentas 10 697, Ministras Pirmininkas 8 507,
  Vidaus reikalų ministerija 6 143, Seimas 5 247, Seimo valdyba 4 217, Aplinkos ministerija 3 355.
- **Priedai:** 127 119, iš jų 68 816 beveik be teksto (lentelės, paveikslai); priedus turi 39 513 aktų.
- **Pirmo etapo 908 įstatymai:** kopijoje yra visi; redakcijas turi 623, iš viso 10 823 redakcijos.
- Laukas `pobudis` (norminis / teisės taikymo) užpildytas tik 14 117 aktų – norminių aktų pagal jį atskirti negalima.

### 3.28. Žvalgyba: poįstatyminių aktų nuorodos į įstatymus („vertikali“ patikra), 2026-12-15

Tai žvalgyba derinimo pusėje, ne protokolinis paleidimas. Skriptas `ops/vertical_probe.py`; rezultatai `out/register-01/vertical-probe/`.
Nuorodos ištraukiamos ir tikrinamos užšaldyto įrankio funkcijomis (`refs.extract`, `check.check_ref`) pagal pirmo etapo įstatymų medžius; įrankis nekeistas.

**Imtis.** Pirmos 20 registro kopijos dalių (20 000 aktų atsitiktine `_id` tvarka) galiojantys, pagal pavadinimą ne keitimo, valstybės institucijų
arba savivaldybių aktai, ne įstatymo lygio, derinimo pusė (SHA-256(dokumento id) mod 2 = 0): **3 434 aktai** (valstybės institucijų 2 222,
savivaldybių 1 212). Dabartinė suvestinė redakcija yra 737 aktams, kitiems skaitytas pirminis tekstas. Bandymo pusė neskaityta.

**Skaičiai.** Įstatymą pavadinimu cituoja 2 058 aktai (60 %); nuorodų 5 737, patikrinta 4 751 (neatpažintas pavadinimas 262, dviprasmis 73,
be straipsnio 207, keitimo antraštės 298). Pažymėta **1 324 vietos 973 aktuose**: nuostatos nėra – 1 151 (įžangoje 908, tekste 243),
neteko galios – 19, skirsnis neteko galios – 8, įstatymas nebegalioja – 111, ankstesnis to paties pavadinimo įstatymas – 35.

**Iš ko tai susideda (žiūrėta akimis, ne tikrintojų):**
1. 673 iš 1 151 „nėra“ – Vietos savivaldos įstatymas: savivaldybių sprendimų ir įsakymų įžangos cituoja seną numeraciją
   (pvz. 16 str. 2 d. 37 p., 29 str. 8 d. 2 p.). Tai priėmimo dieną buvęs pagrindas, pasenęs įstatymą išdėsčius iš naujo – ne klaida priimant.
2. Plokščiame tekste dingsta viršutiniai indeksai: „363 straipsnis“ = 36³, „151 straipsnis“ = 15¹, „181 dalis“ = 18¹. Įrankio žyma
   `maybe_lost_superscript` – 112 vietų, bet tokių yra daugiau.
3. Didelė imties dalis – vienkartiniai, individualūs aktai (potvarkiai dėl asmenų, sprendimai dėl konkrečių įmonių), kurių nuorodos yra istorinės.
4. Mano įžangos skyriklis plokščiam tekstui netikslus: dalis „Vadovaudamasi…“ pastraipų pateko į „tekstą“.

**Susiaurinus** iki aktų su dabartine suvestine redakcija ir nuorodų ne įžangoje (nėra / neteko galios): 94 vietos 42 aktuose; atmetus
tikėtinus dingusius indeksus – 31 vieta 20 aktų. Iš 10 atsitiktinių: 1 aiški įrankio klaida („3.276-1 straipsnį“ palaikyta intervalu),
bent 4 iš tikrųjų įžangos pastraipos, 2 – 2006 m. individualus potvarkis, 1 įtikinamas atvejis, kiti nepatikrinti.

**Įtikinamas atvejis (patikrinta pagal įstatymo medį):** Vyriausybės 2014-12-23 nutarimu Nr. 1495 patvirtinti Gyventojų registro nuostatai
(redakcija nuo 2024-05-25) nurodo, kad duomenys neatlygintinai teikiami „Valstybės informacinių išteklių valdymo įstatymo 29 straipsnio
3 dalies 2 ir 3 punktuose nurodytiems subjektams“; dabartinėje įstatymo redakcijoje (nuo 2026-01-01) 29 straipsnis – „Informacinių sistemų
registravimas“, jo 3 dalis punktų neturi.

**Išvados antram etapui.** (a) Skaičiuoti reikia atskirai: gyva nuoroda norminio akto tekste; įžangos pagrindas, kurio nebuvo jau priimant;
įžangos pagrindas, kuris paseno vėliau (tik statistika). (b) Tam reikia įstatymo redakcijos, galiojusios akto priėmimo dieną – jos yra
kopijoje (10 823 redakcijos 623 įstatymams), bet plokščiu tekstu, tad reikia įstatymo struktūros skaitytuvo plokščiam tekstui; jame indeksai
dingsta abiejose pusėse vienodai, todėl lyginama nuosekliai. (c) Tikslinė aibė – norminiai aktai (turintys suvestinę redakciją arba
tvirtinantys taisykles, aprašus, nuostatus), ne visi 170 tūkst. (d) Kandidatus prieš skelbiant verta patvirtinti e-tar puslapyje, kur indeksai matomi.
Šios imties skaičiai į jokią ataskaitą neina.

### 3.29. Žvalgyba, antra dalis: nuostatos buvimas įstatymo redakcijoje akto priėmimo dieną, 2026-12-15

Vis dar žvalgyba derinimo pusėje (ta pati 3 434 aktų imtis kaip 3.28), ne protokolinis paleidimas.
Skriptai: `ops/flatlaw.py` (naujas), `ops/vertical_probe.py` (papildytas). Rezultatai: `out/register-01/vertical-probe-3/`
(`vertical-probe-2/` – tarpinis paleidimas su vėliau ištaisyta skaitytuvo klaida; jo skaičiai nenaudotini).

**Įstatymų redakcijų saugykla.** `flatlaw.py store` iš registro kopijos ištraukė visų 1 336 `data/titles.csv` įstatymų pirminius tekstus ir
suvestines redakcijas: 14 205 tekstai, `E:\ltlaw\register-2026-12-15\laws\` (583 MB).

**Plokščio teksto skaitytuvas** atsako į vieną klausimą: ar straipsnis / dalis / punktas yra duotame tekste (yra, neteko galios, nėra).
Viršutiniai indeksai abiejose pusėse suplokštinami („140^8“, „101(1)“ → „1408“, „1011“). Pakeliui ištaisytos dvi mano klaidos:
antraštė be taško („3 straipsnis“) ir senų redakcijų eilučių laužymas (numeris ir žodis „straipsnis“ skirtingose eilutėse, CR LF pastraipos viduje).

*Patikra pagal pirmo etapo medžius* (908 įstatymai, dabartinė redakcija; `out/register-01/flatlaw_validation.json`, `.txt`):

| | medyje yra → rasta | medyje neteko galios → atpažinta |
|---|---|---|
| straipsniai | 25 204 iš 25 283 (99,7 %) | 461 iš 472 |
| dalys | 91 094 iš 91 323 (99,7 %) | 908 iš 922 |
| punktai | 66 105 iš 67 058 (98,6 %) | 400 iš 415 |

Išgalvotų straipsnių (numeris už paskutinio) nepripažinta nė vieno iš 2 583; išgalvotų dalių pripažinta 14 iš 2 101.
786 iš 908 įstatymų – be nesutapimų; kiti žymimi `law_flat_reliable = false`.
*Senesnių redakcijų* tiesos neturime, tad tik sveikumo patikra (ar atpažintos beveik visos antraštės „N straipsnis. Pavadinimas“):
praeina 13 991 iš 14 205 tekstų (98,5 %); iš 214 nepraėjusių 160 – 1990-ųjų (`out/register-01/flatlaw_editions.txt`).

**Laiko ašis.** Kiekvienai užšaldyto įrankio pažymėtai vietai („nėra“ / „neteko galios“) papildomai nustatoma:
(1) ar nuostata yra dabartiniame plokščiame įstatymo tekste – jei yra, vieta atmetama kaip dingęs indeksas ar skaitymo skirtumas
(138 vietos, paliktos `dropped.jsonl`); (2) ar ji buvo redakcijoje, galiojusioje akto priėmimo dieną; (3) jei ne – ar buvo anksčiau, vėliau, ar niekada.

| Grupė | Vietų | Aktų | Ką reiškia |
|---|---|---|---|
| buvo priėmimo dieną, vėliau dingo | 986 | 792 | pagrindas ar nuoroda paseno; 927 – įžangoje, 59 – tekste |
| buvo tik anksčiau | 17 | 14 | cituota jau panaikinta ar pernumeruota nuostata – klaida priimant |
| nėra nė vienoje redakcijoje | 23 | 21 | žr. žemiau |
| buvo tik vėliau | 11 | 8 | aktas vėliau keistas arba redakcijų spraga |
| buvo anksčiau ir vėliau, bet ne tą dieną | 3 | 2 | redakcijų ar skaitytuvo spraga |

Be to, 111 vietų – įstatymas nebegalioja, 35 – ankstesnis to paties pavadinimo įstatymas (laiko ašis joms neskaičiuota).

*Kada paseno* (986 vietos): 2023 m. – 652 (Vietos savivaldos įstatymo nauja redakcija nuo 2023-04-01), 2024 m. – 108, 2026 m. – 61, 2014 m. – 30,
2017 m. – 27, 2019 m. – 19. Laiko tarp akto priėmimo ir nuostatos dingimo mediana – 4 metai.

**Gyvos nuorodos į nebesančią nuostatą aktuose, turinčiuose suvestinę redakciją: 28 vietos 12 aktų** (iš 737 tokių aktų imtyje, 1,6 %).
Tekste patikrinta: Finansų ministro 2021-06-28 įsakymas (redakcija nuo 2026-08-29) remiasi Pensijų kaupimo įstatymo 8 str. 4 dalimi, o nuo
2026-01-01 straipsnis turi 3 dalis; Vyriausybės 2014 m. nutarimas Nr. 1495 – Valstybės informacinių išteklių valdymo įstatymo 29 str. 3 d.
2–3 p. (nuo 2024-01-01 nebėra). Kiti: Vyriausybės 2003-10-09 nutarimas (Valstybės tarnybos įst. 29 str. 6 d. punktai, nuo 2019 m.),
Kultūros ministro 2014-12-18 įsakymas (Nekilnojamojo turto registro įst. 15 str.), Lietuvos banko 2017-03-02 nutarimas (ANK 196 str. 2 d.,
nuo 2026-05-01 straipsnis vienos dalies), Neringos, Kretingos r., Šilalės r., Kalvarijos, Panevėžio r., Jurbarko r. tarybų sprendimai,
vienas 2006 m. potvarkis. Tekste tikrinti tik pirmi du.

**Klaida priimant („buvo tik anksčiau“, 17 vietų).** Tekste patikrinta 8: Vilniaus miesto tarybos trys 2025 m. sprendimai remiasi
Biudžetinių įstaigų įstatymo 7 str. 6 dalimi, kuri „neteko galios nuo 2025-01-15“; Visagino tarybos 2020-08-27 sprendimas – Vietos savivaldos
įstatymo 16 str. 3 d. 9 punktu, kuris „neteko galios nuo 2019-01-01“; Kalvarijos tarybos 2024-04-26 sprendimas – Biudžetinių įstaigų įstatymo
14 str. 6 ir 7 dalimis (tą dieną straipsnis turėjo 5 dalis) ir Vietos savivaldos įstatymo 16 str. 2 d. 21 punktu (senoji numeracija).
Likę – daugiausia senoji Vietos savivaldos ir Biudžetinių įstaigų įstatymų numeracija per pirmus mėnesius po naujos redakcijos; dviejuose
kontekste minimas keitimo įstatymas, tad gali būti sąmoninga nuoroda į pereinamąją nuostatą – teisininko klausimas.

**„Nėra nė vienoje redakcijoje“ (23 vietos) – trys skirtingi dalykai:**
1. 15 vietų – supainiotas vienetas: „Vietos savivaldos įstatymo 6 straipsnio 19 dalimi“, nors 6 straipsnis turi tik punktus (13 vietų, 11 savivaldybių),
   tas pats su Geriamojo vandens tiekimo įst. 10 str. (2). Formali citavimo klaida, smulki.
2. 6 vietos – redakcijų spraga kopijoje: Valstybės ir savivaldybių turto privatizavimo įstatymo paskutinė redakcija kopijoje – 1997-12-01,
   nors aktai 2007–2012 m.; Valstybės tarnybos įstatymui 1999 m. yra tik pirminis tekstas. Tai ne radiniai.
3. 2 vietos – kitos skaitytuvo ribos: senas įstatymas su nenumeruotomis dalimis (Valstybinių pensijų įst. 5 str. „4 dalis“ = ketvirta pastraipa),
   vienas nepatikimai skaitomas įstatymas.

**Ribos.** (a) Imtis – apie 2 % visų galiojančių ne keitimo valstybės institucijų ir savivaldybių aktų; skaičiai – eilės dydžiui, ne ataskaitai.
(b) Tikslumas nematuotas: tekste patikrinta 10 vietų, visos pasitvirtino, bet jos rinktos ne atsitiktinai. (c) Akto su suvestine redakcija
tekstas lyginamas su priėmimo dienos įstatymu, nors konkreti vieta galėjo būti įrašyta vėliau („buvo tik vėliau“). (d) Registro kopijoje
įstatymų redakcijų istorija iki maždaug 2000 m. nepilna. (e) Įžangos ir teksto riba plokščiame tekste apytikslė. (f) Tikrinami tik
908 + 428 pavadinimų įstatymai; nuorodos į Vyriausybės nutarimus ir kitus poįstatyminius aktus dar netikrinamos.

**Nauji radinių tipai antram etapui** (pavadinimai darbiniai): V1 – gyva poįstatyminio akto nuoroda į nebesančią įstatymo nuostatą;
V2 – pagrindas, kurio priėmimo dieną jau nebuvo; V3 – supainiotas vienetas (dalis / punktas); V4 – vėliau pasenęs pagrindas (tik statistika,
kol teisininkas nepasakė, ar tai trūkumas).

### 3.30. Nuostatų rodyklė per visas redakcijas ir paleidimas visai derinimo pusei, 2026-12-15

**Rodyklė.** `python -I ops/flatlaw.py index <kopija>` → `E:\ltlaw\register-2026-12-15\laws.sqlite` (32 MB): 1 336 įstatymai, 14 205 tekstai,
398 192 kada nors buvusios nuostatos; kiekvienai – po vieną raidę kiekvienam tekstui (yra / neteko galios / nėra). Pertraukiama (vienas
įstatymas – viena transakcija). Patikra: 3.29 imties 1 040 vietų laiko ašis pagal rodyklę sutapo su skaitymu iš teksto visose 1 040, visos
138 atmestos vietos rodyklėje taip pat „yra“. Nuostatų sąrašo patikra pagal medžius – tie patys dydžiai kaip 3.29 lentelėje
(`out/register-01/flatlaw_validation.json` perrašytas šiuo variantu: 790 iš 908 įstatymų be nesutapimų).

**Paleidimas.** `python -I ops/vertical_run.py run <kopija> E:\ltlaw\runs\vertical-dev-01`, po to `merge`. Aibė: galiojantys, pagal pavadinimą
ne keitimo, valstybės institucijų ir savivaldybių, ne įstatymo lygio aktai, derinimo pusė – **84 533 aktai**, 1 201 darbo vienetas (viena
kopijos dalis). Bandymo pusė neskaitoma. Pertraukiamas: baigtas vienetas palieka `parts/<vienetas>.json`, pakartotinai paleidus praleidžiamas;
failas `STOP` rezultatų aplanke sustabdo po einamo vieneto. Rezultatai laikomi išoriniame diske (C: diske likę 0,5 GB).
Palyginti su 3.29: senų aktų tekste CR LF pastraipos viduje sujungiamas (kitaip nuoroda perkertama); atskirta vieta `body_basis`
(„parengta vadovaujantis…“ taisyklių tekste); „prižiūrimas“ aktas = turi bent 2 redakcijas (vien atvira redakcija dažnai tėra pirminis tekstas);
rodomos užuominos `unit_mixup`, `unnumbered_parts`. Ne protokolinis paleidimas; rezultatas – 3.31.

### 3.31. Paleidimo visai derinimo pusei rezultatas, 2026-12-15

**Eiga.** 84 533 aktai, 1 201 vienetas, 68 min., nė vienos akto ar tikrinimo klaidos; 8 aktai be teksto. Pavadintą įstatymą cituoja 51 993 aktai
(151 479 nuorodos, 123 127 patikrintos). 3 135 vietos atmestos, nes nuostata yra dabartiniame plokščiame įstatymo tekste (pamesti viršutiniai
indeksai). Bent viena pažymėta vieta – 23 412 aktų. Suvestinė – `out/register-01/vertical-dev-01/` (`summary.txt`, `summary.json`, `tally.json`);
pilni rezultatai – `E:\ltlaw\runs\vertical-dev-01`. Skirstymas į rūšis – `python -I ops/vertical_report.py <rezultatai> <summary.json> <kopija>`.

**Atsitiktinėje imtyje (sėkla 31) rasti penki klaidų šaltiniai.** Pataisyta tik `ops/` (užšaldytas įrankis neliestas); pati patikra nepakartota,
laiko ašis perskaičiuota iš dalių (`vertical_run.py merge <rezultatai> <kopija>`).

1. **Seimo nutarimai.** Aibėje – 1 782 Seimo aktai; sesijų darbų programos vardija įstatymų projektus („Aviacijos įstatymo 3, 5, … straipsnių
   pakeitimo įstatymas“), tai ne nuorodos. 572 vietos 175 aktuose atskirtos (S). Antram etapui Seimą iš aibės išimti.
2. **Keičiančio įstatymo ar jo projekto pavadinimas** kitų leidėjų aktuose (daugiausia Vyriausybės nutarimai dėl projektų) – 164 vietos 32 aktuose (A).
   Taisyklė: tarp cituoto vieneto ir žodžio „pakeitimo / papildymo / pripažinimo netekusiu galios“ stovi tik kiti vienetai.
3. **Registro kopijoje 512 iš 1 336 įstatymų „pirminis“ tekstas yra ne priimtas tekstas, o dabartinė suvestinė redakcija.** Požymis – pakeitimų
   pastabos tekste („Straipsnio pakeitimai:“, „Neteko galios nuo …“). Sutikrinta: iš 512 tokių 464 pažodžiui sutampa su viena iš suvestinių redakcijų
   (271 – su paskutine, 193 – su kita), 48 nesutampa su jokia; be pastabų – 256 skiriasi nuo visų suvestinių, 105 sutampa su pirmąja, 14 su vienintele,
   449 įstatymai suvestinių neturi. Tokiam įstatymui dienoms iki pirmos suvestinės redakcijos teksto nėra: `flatlaw.py originals` → lentelė
   `copy_orig`, laiko ašis atsako `no_text_for_day` (248 vietos). Anksčiau šios vietos klaidingai krito į „buvo tik vėliau“ ir „niekada nebuvo“.
4. **Aktas pats nurodo ankstesnę redakciją** („redakcija, galiojusi iki 2023-04-01“, „galiojusiame …“) – 32 vietos 25 aktuose (H); tai sąmoninga nuoroda.
5. **Būsena „pirmtakas“ prižiūrimuose aktuose nepatikima**: užšaldytas įrankis cituojančio teksto datą ima iš akto priėmimo, o vieta galėjo būti
   įrašyta vėliau ir reikšti naująjį įstatymą (imtyje 5 iš 6 – klaidingos, pvz., 2010 m. ministerijos nuostatai, 2025 m. redakcija, cituoja 2021 m.
   įstatymą). 952 vietos 281 akte atskirtos (X), lieka 681. Antram etapui: prižiūrimo akto cituojančio teksto data = redakcijos data.

**Rūšys po pataisų (vietos / aktai).**

| Rūšis | Vietos | Aktai | Pastaba |
|---|---|---|---|
| V1 – gyva nuoroda prižiūrimame akte (≥ 2 redakcijos, ne pagrinde) į nebesančią nuostatą | 673 | 231 | 242 vietos – viename akte |
| V1b – tas pats akte, kuris niekada nekeistas | 1 142 | 651 | mišri: dalis – vienkartiniai ar išsisėmę aktai |
| V2 – nuostatos priėmimo dieną jau nebuvo | 286 | 259 | 211 – pagrinde, nekeistame akte |
| V3 – supainiotas vienetas (dalis vietoj punkto) | 366 | 332 | 265 – Vietos savivaldos įst. 6 str. |
| V4 – pagrindas, pasenęs vėliau (statistika) | 24 204 | 19 697 | 16 806 – nuo 2023 m. (nauja VSĮ redakcija) |
| V4b – pagrinde cituota nuostata atsirado tik po priėmimo | 61 | 54 | |
| L – nuoroda į nebegaliojantį įstatymą | 2 888 | 1 759 | ne pagrinde – 817 vietų |
| P – nuoroda į pakeistą įstatymą-pirmtaką (tik nekeisti aktai ir aiškūs atvejai) | 681 | 474 | |
| S, A, H – ne nuorodos arba sąmoningos | 768 | 232 | žr. 1, 2, 4 |
| X – nepavyko pastatyti ant laiko ašies | 1 562 | – | žr. žemiau |

X: naujesnis įstatymas galbūt turėtas omenyje 952; nėra įstatymo teksto tai dienai 248; redakcijų istorijos spraga 150 (149 – Valstybės ir savivaldybių
turto privatizavimo įst.); nerasta jokioje redakcijoje 137; nenumeruotos dalys sename įstatyme 61; nepatikimai perskaityta redakcija 14.
Vietų įstatymuose, kur plokščio teksto skaitytuvas kur nors nesutapo su 1 etapo medžiu („silpnas įstatymas“): V1 – 388 iš 673 (iš jų 244 – Korupcijos
prevencijos įst.), V2 – 30, V3 – 19. Jos skirstomos taip pat, bet skaičiuojamos atskirai.

**V1 smulkiau.** Pagal leidėją (vietos / aktai): Vyriausybė 59 / 27, ministerijos 416 / 102, Lietuvos bankas 5 / 3, kitos valstybės institucijos 51 / 27,
savivaldybių tarybos 75 / 51, savivaldybių administracijos 67 / 21. Nuostatos nebėra ilgiau nei metus – 609 vietos 203 aktuose. Aktas keistas jau po
nuostatos dingimo, o nuoroda palikta – 131 vieta 78 aktuose. Vienas aktas duoda 242 vietas: finansų ministro 2008-09-16 įsakymas Nr. 1K-288
(redakcija nuo 2021-06-10) vardija veiklos sritis pagal senojo Korupcijos prevencijos įstatymo 6 str. 4 d. punktus; nuo 2022-01-01 įstatymas išdėstytas
nauja redakcija ir tų punktų nėra. 151 aktas turi po vieną vietą. Pagal įstatymą: Korupcijos prevencijos 244, Viešųjų pirkimų 55, Valstybės tarnybos 52,
Vietos savivaldos 43.

**V2 smulkiau.** Savivaldybių tarybos 166 / 152, administracijos 67 / 63, Vyriausybė 20 / 17, ministerijos 14 / 10, kitos 18 / 16, Lietuvos bankas 1 / 1.
Įstatymai: Vietos savivaldos 110 (nauja redakcija nuo 2023-04-01), Biudžetinių įstaigų 83 (7 str. 6 d. neteko galios 2025-01-15), Biudžeto sandaros 14.
Nuo nuostatos dingimo iki akto priėmimo: iki 30 d. – 83, 31–180 d. – 62, 181–365 d. – 71, 1–5 m. – 46, per 5 m. – 24.

**L smulkiau.** Pagrinde nekeistame akte 1 876 (daugiausia Vyriausiosios rinkimų komisijos sprendimai pagal Savivaldybių tarybų rinkimų įst. – 843),
tekste nekeistame akte 702, prižiūrimame akte tekste 115, pagrinde 144. Įstatymai: ATPK 269, Telekomunikacijų 220, Seimo rinkimų 195,
Užimtumo rėmimo 160, Darbo sutarties 144.

**V4 priedas.** Prižiūrimų aktų, kurie keisti jau po pagrindo nuostatos dingimo, o pagrindas liko senas – 1 508 vietos 1 273 aktuose.

**Ką pats patikrinau įstatymo tekste** (ta pati sėkla; ištraukos iš priėmimo dienos ir dabartinės redakcijos). V1 – 12 vietų: 11 pasitvirtino tekste,
1 – sąmoninga nuoroda į galiojusią redakciją (po to atsirado H taisyklė); 6 iš 12 – iš to paties 1K-288. V2 – 10: 8 pasitvirtino (6 – Vilniaus m. tarybos
2025 m. sprendimai dėl mokyklų nuostatų, BĮĮ 7 str. 6 d.; Kauno m. administracijos 2023-04-12 įsakymas – VSĮ 29 str. 8 d. 2 p. praėjus 12 dienų po naujos
redakcijos; Pagėgių taryba 2023-11-15), 2 – sąmoninga nuoroda į ankstesnę redakciją. V3 – 6 iš 6. L prižiūrimo akto tekste – 4 iš 5 (penkta – Konstitucinio
Teismo nutarimo paminėjimas). V1b (norminiu pavadinimu) – 6: 3 tikros pasenusios nuorodos, 1 – iš tikrųjų pagrindas (ribos klaida), 2 – išsisėmę aktai.
A – 3 iš 4 (po to taisyklė sugriežtinta), H – 4 iš 5. Tai ne tikslumo matavimas: imtys mažos, skaitė įrankio autorius, iš ištraukų.

**Ribos.** (a) Tikslumas nematuotas. (b) V1 vietų skaičių iškreipia vienas aktas – ataskaitoje skaičiuoti aktais. (c) V3: 21 vieta – Valstybinių pensijų
įst., kur dalys nenumeruotos („4 dalis“ = ketvirta pastraipa) – greičiausiai ne klaidos. (d) Pagrindo ir teksto riba apytikslė (V1b imtyje 1 iš 6).
(e) „Galioja“ registre nereiškia, kad aktas dar taikomas (2002 m. cukraus mokesčio deklaracijos taisyklės). (f) Taisyklės A, H, S ir „pirmtako“ pataisa
sukurtos pažiūrėjus į derinimo pusės imtis; bandymo pusė neskaityta. (g) Tikrinamos tik nuorodos į 1 336 pavadinimų įstatymus.

**Protokolui v0.2** (prieš skaitant bandymo pusę): aibė be Seimo; konteksto taisyklės A ir H – prieš patikrą; prižiūrimo akto cituojančio teksto
data – redakcijos data; „pirminis“ įstatymo tekstas su pakeitimų pastabomis nelaikomas priėmimo dienos tekstu; rūšys V1–V4, L, P su atskiru ženklu
„silpnas įstatymas“; rezultatas skaičiuojamas ir vietomis, ir aktais.

### 3.32. Radinių puslapis pagal teisininko struktūrą, 2026-12-15

`docs/radiniai.html` perdarytas (`python -I ops/make_radiniai.py`): poveikio lygis → akto rūšis (įstatymai, Vyriausybės nutarimai, ministrų įsakymai,
kitų valstybės institucijų aktai, savivaldybių tarybų sprendimai, merų ir administracijų aktai) → teisės šaka → pošakis, grupėje naujausi viršuje.
Šalia 98 ranka aprašytų 1 etapo radinių – 2 164 derinimo pusės kandidatai (kortelė = aktas ir radinio rūšis; `ops/radiniai_vertical.py` →
`page_items.json`; puslapyje jie kraunami iš `docs/radiniai-kandidatai.json`). Prie kandidato: sakinys iš akto, kas tuo adresu stovėjo įstatyme akto
priėmimo dieną (arba paskutinėje redakcijoje, kur nuostata buvo) ir kas stovi dabar, su tos redakcijos e-tar adresu iš registro.
Lygiai kandidatams priskirti taisykle, ne žmogaus: 2 – gyva nuoroda prižiūrimame akte (231), nuoroda į nebegaliojantį įstatymą prižiūrimo akto
tekste (72), norminis aktas, priimtas remiantis jau nebuvusia nuostata (179); 3 – tas pats nekeistuose aktuose (651 + 486), ne norminiai aktai
su jau nebuvusiu pagrindu (80), nuoroda į įstatymą-pirmtaką tekste (133); 4 – supainiotas vienetas (332). 1 lygiui kandidatai nepriskiriami.
Šakos ir pošakiai – `ops/branches.py`, raktažodžiai įstatymo pavadinime (registre tokio skirstymo nėra); iš 1 336 įstatymų 296 lieka „Kita“.
Ekrano nuotraukų nėra – vietoj jų tekstas kontekste ir nuoroda į tikslią redakciją. Kandidatų niekas neskaitė.

### 3.33. Protokolo 2 dalis (poįstatyminiai aktai) ir užšaldymas, 2026-12-15

Parašyta `PROTOCOL-2.md` (v2.0) – tai, kas 3.31 pabaigoje vadinta „protokolu v0.2“. `PROTOCOL.md` (v1.0-R1) ir pirmos dalies įrankis neliesti.
Viskas žemiau padaryta **prieš** skaitant bet kurį bandymo pusės aktą.

**Kas nuspręsta (mano sprendimai, be teisininko).**
1. **Bandymo pusė dalijama į dvi:** bandymo 1 (SHA-256 liekana dalijant iš 4 lygi 1; 41 231 aktas be Seimo, iš jų 7 420 prižiūrimų) – šiam protokolui;
   bandymo 2 (liekana 3) – rezervas vėlesnei versijai. Priežastis: taisyklės dar keisis (teisininko pastabos, naujos klasės), o neliestų aktų daugiau nebus.
   `ops/vertical_run.py` rezervo neskaito (`--part` priima tik `dev` ir `test1`).
2. **Aibė be Seimo** (derinimo pusėje 84 533 → 82 751).
3. **„Dabar“ = kopijos diena** (2026-12-15), ne paleidimo diena: kopijoje yra būsimų redakcijų (iki 2028 m.), tad kitą dieną tęsiamas paleidimas kitaip atsakytų.
4. **Imtis skaitytojams** – `ops/vertical_sample.py`: tvarka pagal SHA-256 su pradiniu skaičiumi `20261215`, po vieną vietą iš akto, 7 pagrindiniai ir 5 kontroliniai
   sluoksniai (kontroliniai rodo, ką išmeta atidėjimo taisyklės). Skaitytojai nepaleisti – tam reikia projekto vadovo sprendimo dėl kainos.
5. **Užšaldymas** – `ops/freeze2.py` → `FREEZE-2.json` (protokolas, `ops/` skriptai, patikimumo žemėlapis, `FREEZE.json`, kopijos `index.sqlite` ir `laws.sqlite`);
   bandymo paleidimas pats patikrina abu užšaldymus.

**Dvi taisyklės, rastos tikrinant imties korteles derinimo pusėje.** Iš 20 „pirmtako“ kortelių dvi buvo klaidingos dėl to paties:
aktas turi suvestinių redakcijų, bet atviros redakcijos tekstas registro kopijoje tuščias (arba naujausia redakcija turi pabaigos datą), todėl perskaitytas
pirmasis registro įrašas – o jis, kaip ir 512 įstatymų atveju, kartais yra vėlesnė suvestinė (2008 m. įsakymas „cituoja“ 2019 m. įstatymą).
Derinimo pusėje tokių aktų 207 iš 18 302 turinčių redakcijų (161 – tuščia atvira redakcija, 23 – galiojanti redakcija su pabaigos data, 23 – kita).
(a) Tokio akto vietos atidedamos: „X – dabartinė akto redakcija neperskaityta“ (101 vieta 77 aktuose; iš V1 išėjo 4 vietos, iš P 15, iš V4 69).
(b) „Galbūt naujesnis įstatymas“ taikoma ir aktams su viena suvestine redakcija (5 vietos). Paleidimo taisyklė, kurį tekstą skaityti, nekeista.
Išbandyta ir atmesta: konteksto taisyklė „…redakcijos X įstatymo N straipsnis“ – derinimo pusėje tik 2 vietos.

**Derinimo pusės skaičiai galutinėmis taisyklėmis** (vietos / aktai; `out/register-01/vertical-dev-01/summary.txt`): V1 669 / 228, V1b 1 142 / 651, V2 285 / 258,
V3 363 / 330, V4 24 135 / 19 637, V4b 61 / 54, L 2 884 / 1 756 (tekste prižiūrimame akte 72 aktai, nekeistame 486), P 661 / 464 (tekste 126 aktai),
A 164 / 32, H 32 / 25, X 1 663 vietos. Jie įrašyti į protokolo 7 skyrių kaip spėjimas bandymo 1 daliai (× 0,498).

**Patikros prieš užšaldymą.** Pakeistas `vertical_run.py` trijuose derinimo pusės darbo vienetuose (80 aktų, 28 vietos) davė tą patį kaip saugomas rezultatas.
Imties skriptas derinimo pusėje: 190 kortelių, be klaidų (`E:\ltlaw\runs\vertical-dev-01\sample_cards.md` – derinimo pusės kortelės, tik skriptui išbandyti).

### 3.34. Protokolo 2 dalies paleidimas bandymo 1 dalyje, 2026-12-15

**Vienas paleidimas pagal `PROTOCOL-2.md` v2.0** (`FREEZE-2.json`, `all` = `464d6024…c7760`; abu užšaldymai patikrinti paties paleidimo).
`python -I ops/vertical_run.py run <kopija> E:\ltlaw\runs\vertical-test1-01 --part test1`, tada `merge`, `vertical_report.py`, `vertical_sample.py`.
41 231 aktas, 1 201 darbo vienetas, 46 min., nė vienos akto ar tikrinimo klaidos; 1 aktas be teksto. Pavadintą įstatymą cituoja 25 470 aktų
(71 118 nuorodų, 59 958 patikrintos); 1 674 vietos atmestos, nes nuostata yra dabartiniame plokščiame įstatymo tekste. Bent viena pažymėta vieta – 11 663 aktuose.
Suvestinė – `out/register-01/vertical-test1-01/` (`summary.txt`, `summary.json`, `tally.json`, `run.json`). Bandymo 2 dalis (rezervas) neskaityta.

**Palyginimas su tuo, ko tikėtasi (protokolo 7 skyrius; aktais).** Visos aštuonios eilutės – ribose.

| Rūšis | Tikėtasi | Riba | Gauta aktų | Gauta vietų |
|---|---|---|---|---|
| V1 – gyva nuoroda prižiūrimame akte | 114 | 74–153 | **89** | 193 |
| V1b – tas pats nekeistame akte | 324 | 258–391 | **347** | 504 |
| V2 – nuostatos priėmimo dieną jau nebuvo | 129 | 87–170 | **143** | 158 |
| V3 – supainiotas vienetas | 164 | 117–212 | **172** | 196 |
| L tekste, prižiūrimas aktas | 36 | 14–58 | **36** | 74 |
| L tekste, nekeistas aktas | 242 | 185–299 | **234** | 333 |
| P tekste | 63 | 34–92 | **65** | 111 |
| V4 – pagrindas, pasenęs vėliau (statistika) | 9 784 | 9 421–10 148 | **9 794** | 12 017 |

Kita: V4b 26 vietos / 24 aktai; L iš viso 1 487 / 905 (pagrinde 1 080 vietų); P iš viso 299 / 226; atidėta – A 79 / 16, H 13 / 11,
X 772 vietos (galbūt naujesnis įstatymas 449, tai dienai nėra teksto 82, dabartinė akto redakcija neperskaityta 68, istorijos spraga 63,
nerasta jokioje redakcijoje 63, nenumeruotos dalys 40, nepatikimai perskaityta 7). Silpname įstatyme: V1 40 iš 193 vietų, V1b 127, V2 30, V3 12.

**V1.** Pagal leidėją (vietos / aktai): Vyriausybė 20 / 12, ministerijos 78 / 42, Lietuvos bankas 3 / 1, kitos valstybės institucijos 17 / 13,
savivaldybių tarybos 49 / 18, administracijos 26 / 3. Nuostatos nebėra ilgiau nei metus – 166 vietos 80 aktų. Aktas keistas jau po nuostatos dingimo,
nuoroda palikta – 53 vietos 25 aktuose. Daugiausia vietų viename akte – 23 (derinimo pusėje vienas aktas davė 242). Įstatymai: Valstybės tarnybos 43,
Vietos savivaldos 24, Statybos 16, Saugomų teritorijų 13.
**V2.** Savivaldybių tarybos 93 / 86, administracijos 27 / 26, kitos valstybės institucijos 21 / 16, ministerijos 12 / 10, Vyriausybė 3 / 3, Lietuvos bankas 2 / 2.
Įstatymai: Vietos savivaldos 52, Biudžetinių įstaigų 46. Nuo nuostatos dingimo iki akto priėmimo: iki 30 d. – 47, 31–180 d. – 26, 181–365 d. – 38, 1–5 m. – 27, per 5 m. – 20.
**V3.** 138 iš 196 vietų – Vietos savivaldos įst.; 13 – Valstybinių pensijų įst. (nenumeruotos dalys; greičiausiai ne klaidos, protokolo 10.8).
**V4.** 8 369 vietos paseno 2023 m. (nauja Vietos savivaldos įst. redakcija); prižiūrimų aktų, keistų po pagrindo nuostatos dingimo, – 751 vieta 623 aktuose.

**Ką tai reiškia ir ko nereiškia.** Skaičiai pasikartojo neliestuose aktuose taisyklėmis, užfiksuotomis iš anksto: rūšių dažnis – ne derinimo pusės atsitiktinumas.
Tai **nieko nesako apie tikslumą**: kandidatų niekas neskaitė. Imtis skaitytojams paruošta iš anksto nustatyta tvarka
(`E:\ltlaw\runs\vertical-test1-01\sample_cards.md`, 190 kortelių: po 20 iš V1, V1b, V2, V3, L-m, L-1, P ir po 10 iš V4, A, H, Xn, Xo);
skaitytojai nepaleisti – laukiama projekto vadovo sprendimo (apie 5 tūkst. žetonų vienam kortelės perskaitymui, žr. 3.19; 190 kortelių dviem skaitytojams ≈ 1,9 mln.).
Abiejose perskaitytose dalyse kartu (123 982 aktai be Seimo): V1 – 317 aktų, V2 – 401, V3 – 502, V1b – 998.

**Pastebėta sudėjus bandymo dalies kandidatus į puslapį.** Tarp V1 yra individualių aktų su dviem redakcijomis (pvz., Vyriausybės 2022-03-30 nutarimas Nr. 274
dėl atleidimo iš pareigų cituoja Valstybės tarnybos įst. 51 str., kurio nuo 2024-01-01 nebėra): „prižiūrimas“ nereiškia „norminis“. Protokolo taisyklės ir
skaičiai nekeičiami – tai parodys skaitytojų imtis; kitai versijai – V1 skirti pagal norminį pavadinimą. Puslapyje (ne protokolo dalis) 2 lygio kandidatai
be norminio pavadinimo nukelti į 3 lygį.

### 3.35. Bandymo 1 dalies imties skaitymas: pirmas skaitytojas (Claude Haiku), 2026-12-15

**Sprendimas (projekto vadovas, 2026-12-15, prieš skaitant):** skaityti pirmas 95 korteles iš anksto nustatytos tvarkos – N = 10 pagrindiniams sluoksniams
(V1, V1b, V2, V3, L-m, L-1, P) ir N = 5 kontroliniams (V4, A, H, Xn, Xo); pirmas skaitytojas – Claude Haiku („yes go ahead on haiku first“).
Protokolas (8 skyrius) reikalauja dviejų skaitytojų; kol yra vienas, skelbiama tik „vieno DI skaitytojo atsakymai“, ne patvirtinta dalis.
Žinoma rizika iš pirmos dalies (3.19): Haiku kortelėms, kur reikia patvirtinti, kad vieneto nėra, dažnai atsakydavo „neaišku“; šios kortelės rodo įstatymo tekstą
abiem datoms, todėl gali būti kitaip – tai ir bus matyti.
**Kaip.** `ops/readers2.py batches <rezultatai> 10 5` – kortelės sumaišomos nustatyta tvarka (SHA-256(„20261215|read|kortelės id“)) ir supjaustomos po 16;
kiekvienos dalies pradžioje – tos pačios taisyklės skaitytojui (protokolo 8 skyriaus klausimai `fact` ir `defect`; kontrolinėms kortelėms `fact` klausia,
ar įrankio nurodyta atidėjimo priežastis teisinga – tai mano patikslinimas, protokole to nėra). Skaitytojas mato tik kortelę, be interneto, ir kitų atsakymų nemato.

**Rezultatas (vienas skaitytojas, Claude Haiku; 95 iš 95 kortelių, nė vienos sugadintos eilutės).** Šeši agentai po ~16 kortelių, kiekvienas perskaitė savo failą
ir įrašė atsakymus; iš viso apie 653 tūkst. žetonų (~6,9 tūkst. kortelei – daugiau nei mano prieš tai sakyti ~0,5 mln.). Atsakymai –
`out/register-01/vertical-test1-01/readers/haiku-1/` (`answers.jsonl`, `summary.json`); skaičiuota `ops/readers2.py collect`.

| Sluoksnis | n | `fact` taip / ne / neaišku | `defect` taip / ne / neaišku | abu „taip“ | 95 % Wilsono intervalas |
|---|---|---|---|---|---|
| V1 | 10 | 10 / 0 / 0 | 10 / 0 / 0 | 10 | 72–100 % |
| V1b | 10 | 10 / 0 / 0 | 9 / 1 / 0 | 9 | 60–98 % |
| V2 | 10 | 9 / 0 / 1 | 9 / 0 / 1 | 9 | 60–98 % |
| V3 | 10 | 10 / 0 / 0 | 10 / 0 / 0 | 10 | 72–100 % |
| L-m | 10 | 0 / 0 / 10 | 0 / 1 / 9 | 0 | – |
| L-1 | 10 | 0 / 0 / 10 | 0 / 7 / 3 | 0 | – |
| P | 10 | 10 / 0 / 0 | 4 / 5 / 1 | 4 | 17–69 % |
| V4 (kontrolinis) | 5 | 5 / 0 / 0 | 3 / 2 / 0 | 3 | |
| A (atidėta) | 5 | 3 / 2 / 0 | 0 / 5 / 0 | 0 | |
| H (atidėta) | 5 | 4 / 0 / 1 | 0 / 4 / 1 | 0 | |
| Xn (atidėta) | 5 | 0 / 0 / 5 | 0 / 3 / 2 | 0 | |
| Xo (atidėta) | 5 | 0 / 0 / 5 | 2 / 1 / 2 | 0 | |

**Ką matau atsakymuose.**
1. **L kortelės neįvertinamos:** visoms 20 `fact` = „neaišku“, nes kortelėje nėra nieko, kas rodytų, kad įstatymas nebegalioja, – tik įrankio teiginys ir data
   (taip kortelė apibrėžta protokole; tai kortelės spraga, ne žinia apie rūšį). Įstatymo būsena – registro faktas, jo skaitytojui tikrinti nereikia; kitai versijai
   kortelėje rodyti registro įrašą. `defect` pusėje L-1: 7 iš 10 – vienkartiniai aktai (skyrimai, atleidimai), t. y. ši rūšis daugiausia triukšmas.
2. **P:** teiginys teisingas visoms 10, bet taisytina tik 4 – kitos kalba apie praeitį, yra vienkartinės arba senasis kodeksas pavadintas su „Žinių“ numeriu.
3. **Atidėjimo taisyklės A, H, Xn:** tarp 15 kortelių skaitytojas nerado nė vienos taisytinos nuorodos – aprėpties jos, atrodo, nemažina. Xo – 2 iš 5 taisytinos
   (tai, ko įrankis nemoka pastatyti ant laiko ašies, bet kas gali būti tikra).
4. **Rasta įrankio klaida (K-V2-009):** straipsnis su viena nenumeruota dalimi ir punktais; plokščio teksto skaitytuvas vienoje redakcijoje jį skaito kaip „tik punktai“,
   kitoje – kaip „viena dalis, 1 dalies nėra“, todėl „12 straipsnio 1 dalimi“ klaidingai tapo V2. Skaitytojas atsakė „neaišku“. Taisyklės nekeičiamos; kitai versijai.
5. Haiku čia nebuvo linkęs į „neaišku“ ten, kur kortelė rodo tekstą (V1, V2, V3) – priešingai nei pirmoje dalyje (3.19).

**Ribos.** Vienas skaitytojas ir pigiausias modelis; n = 10 sluoksniui, intervalai platūs; protokolas reikalauja dviejų skaitytojų, todėl tai dar ne „patvirtinta dalis“.
Skaitytojas matė tik kortelę, o įstatymo tekstą į kortelę deda tas pats plokščio teksto skaitytuvas, kuriuo remiasi ir įrankis: jei skaitytuvas redakciją perskaito
klaidingai, kortelė tą klaidą pakartoja (4 punktas – atvejis, kai tai matėsi). Nepriklausomas patikrinimas – atsidarius e-tar adresą kortelėje; to DI skaitytojas nedarė.

**Antras skaitytojas (Claude Sonnet), tos pačios 95 kortelės, 2026-12-15.** Projekto vadovo sprendimas: „measure yes run“ (po klausimo, kiek tai sunaudos limito).
Tie patys šeši failai ir tos pačios taisyklės; skaitytojas pirmojo atsakymų nematė. 95 iš 95, nė vienos sugadintos eilutės; apie 613 tūkst. žetonų (~6,5 tūkst. kortelei).
**Limito matavimas:** savaitės matuoklis „visi modeliai“ prieš paleidžiant 19 %, po 20 %; Fable matuoklis tuo pačiu metu 17 → 18 % (tai pagrindinės sesijos darbas,
jis įeina ir į bendrą matuoklį). Matuoklis rodo sveikus procentus, tad Sonnet skaitymas kainavo apie 1 procentinį punktą ar mažiau.

| Sluoksnis | n | Sonnet `fact` taip / ne / neaišku | Sonnet `defect` taip / ne / neaišku | Sonnet abu „taip“ | **Abu skaitytojai abu „taip“** | 95 % Wilsono intervalas |
|---|---|---|---|---|---|---|
| V1 | 10 | 10 / 0 / 0 | 9 / 1 / 0 | 9 | **9** | 60–98 % |
| V1b | 10 | 10 / 0 / 0 | 5 / 5 / 0 | 5 | **5** | 24–76 % |
| V2 | 10 | 9 / 0 / 1 | 9 / 0 / 1 | 9 | **9** | 60–98 % |
| V3 | 10 | 10 / 0 / 0 | 9 / 0 / 1 | 9 | **9** | 60–98 % |
| L-m | 10 | 3 / 0 / 7 | 7 / 2 / 1 | 3 | 0 (Haiku visur „neaišku“) | – |
| L-1 | 10 | 7 / 0 / 3 | 1 / 9 / 0 | 1 | 0 | 0–28 % |
| P | 10 | 10 / 0 / 0 | 1 / 9 / 0 | 1 | 0 | 0–28 % |
| V4 (kontrolinis) | 5 | 5 / 0 / 0 | 0 / 5 / 0 | 0 | 0 | |
| A (atidėta) | 5 | 5 / 0 / 0 | 0 / 5 / 0 | 0 | 0 | |
| H (atidėta) | 5 | 4 / 1 / 0 | 0 / 5 / 0 | 0 | 0 | |
| Xn (atidėta) | 5 | 5 / 0 / 0 | 0 / 3 / 2 | 0 | 0 | |
| Xo (atidėta) | 5 | 2 / 0 / 3 | 1 / 1 / 3 | 0 | 0 | |

Sutarimas tarp skaitytojų (Koheno kapa, 95 kortelės, trys atsakymai): `fact` 0,49, `defect` 0,42 – vidutinis. Didžioji nesutarimų dalis – L kortelės
(Haiku „neaišku“, Sonnet sprendžia), P ir vienkartiniai aktai; V1, V2, V3 sluoksniuose nesutarta dėl 3 kortelių iš 30.

**Ką rodo du skaitytojai kartu.**
1. **V1, V2, V3 laikosi:** po 9 iš 10 abiem skaitytojams.
2. **V1b – tik pusė:** Sonnet atmetė 4 vienkartinius aktus (bauda, vienų metų planas, atleidimas, sutikimas reorganizuoti) ir vieną kito akto pavadinimą.
   Tai patvirtina mintį kitai taisyklių versijai: V1/V1b skaičiuoti tik norminiams aktams.
3. **Nauja įrankio spraga – nuoroda kito poįstatyminio akto pavadinime.** K-V1-001 ir K-V1b-001: vieta yra kabutėse cituojamame Vyriausybės nutarimo Nr. 292
   pavadinime („Dėl … Biudžeto sandaros įstatymo 14(1) straipsnio 3 dalies įgyvendinimo“). A taisyklė atideda tik keičiančių įstatymų pavadinimus.
   Sonnet tai pagavo, Haiku – ne. Kitai versijai: atidėti vietas, esančias cituojamo akto pavadinime („Dėl …“); kiek tokių yra tarp kandidatų – suskaičiuoti.
4. **L prižiūrimuose aktuose (L-m) atrodo tikra rūšis:** Sonnet 7 iš 10 laiko taisytinomis, nors `fact` dažniausiai „neaišku“, nes kortelė neįrodo, kad įstatymas
   nebegalioja. Kortelę reikia papildyti registro įrašu ir skaityti iš naujo. **L-1 – triukšmas** (1 iš 10).
5. **P kaip klaidos rūšis nepasitvirtino:** abu „taip“ – 0 iš 10; tai nuorodos į tuo metu galiojusį ankstesnį to paties pavadinimo įstatymą.
6. **Kontrolė:** V4 – Sonnet 0 iš 5 (pagrindas galiojo priėmimo dieną; sutampa su protokolu, kur V4 tik statistika), Haiku čia buvo per dosnus (3 iš 5).
   Atidėtos A, H, Xn – nė vienos taisytinos iš 15 abiem skaitytojams; Xo – po 1–2 iš 5, bet ne tos pačios kortelės.
7. K-V2-009 (skaitytuvo klaida, žr. aukščiau) – abu skaitytojai „neaišku“.

**Ribos.** Du DI skaitytojai, abu tos pačios šeimos modeliai; n = 10 sluoksniui; kapa vidutinė; skaitytojai matė tik kortelę. Tai ne teisininko patikrinimas ir ne
visos rūšies tikslumo matas – tik pirmas ženklas, kurios rūšys vertos dėmesio (V1, V2, V3), kurias reikia siaurinti (V1b) ir kurios kaip klaidos nepasitvirtina (P, L-1).

**Failai.** Sonnet atsakymai ir sutarimo lentelė yra išoriniame diske (`E:\ltlaw\runs\vertical-test1-01\readers\sonnet-1\`, `readers\agreement-haiku-1-sonnet-1.json`).
Iškart po skaičiavimo diskas E tapo nepasiekiamas, todėl kopija į `out/register-01/vertical-test1-01/readers/` dar nepadaryta; skaičiai čia – iš `ops/readers2.py collect` ir `agree` išvesties.

### 3.36. Ką pakeistų dvi siauresnės taisyklės; L kortelės su įrodymu, 2026-12-16

Diskas E vėl prijungtas; Sonnet atsakymai ir sutarimo lentelė nukopijuoti į `out/register-01/vertical-test1-01/readers/`. Užfiksuoti failai nepakeisti (`freeze2.py check` – gerai).
Viskas žemiau – skaičiavimas jau perskaitytose dalyse (derinimo ir bandymo 1); protokolo skaičiai nekeičiami, atsarga (test2) neskaityta.

**1. Nuoroda kito akto pavadinime** (`ops/next_rules.py`, `out/register-01/next_rules.json`; skaičiuojama tik kabutėse esantis tekstas, prasidedantis „Dėl“).
V1, V1b, V2, V3 kartu – 61 vieta iš 3 510 (1,7 %): V1 26 iš 862, V1b 20 iš 1 646, V2 14 iš 443, V3 1 iš 559. Iš 61 vietos 39 – vieno ir to paties nutarimo Nr. 292 pavadinimas
(Biudžeto sandaros įstatymo 14(1) straipsnio 3 dalis). Iš rūšies visai iškristų aktų: V1 22, V1b 14, V2 14, V3 1. Imtyje tokių buvo 2 iš 40 – atsitiktinai daugiau nei visumoje.
Kitas kabutėse esantis tekstas (nauja redakcija, pvz. „5. Vadovaujantis …“) neatidedamas – ten nuorodos tikros.

**2. Norminis akto pavadinimas** (tas pats `norm_title` požymis, kurį įrankis jau saugo; aktai po 1 punkto):

| Rūšis | Norminis pavadinimas (derinimo + bandymo 1) | Kitoks pavadinimas |
|---|---|---|
| V1 | 187 + 73 = 260 | 26 + 9 = 35 |
| V1b | 267 + 138 = 405 | 379 + 200 = 579 |
| V2 | 174 + 99 = 273 | 75 + 39 = 114 |
| V3 | 231 + 122 = 353 | 98 + 50 = 148 |

Palyginta su skaitytojais (40 kortelių): V1b su norminiu pavadinimu abu patvirtino 5 iš 6, su kitokiu – 0 iš 3; bet V3 su kitokiu pavadinimu abu patvirtino 5 iš 6, V2 – 1 iš 1.
Taigi skirstyti pagal pavadinimą prasminga tik V1b, o V2 ir V3 – ne. Požymis netobulas: „2024 metų plano patvirtinimo“ jis laiko norminiu.
**Įspėjimas:** mintis kilo iš tų pačių kortelių, todėl 5 iš 6 nėra matas; tikrinti galima tik naujose kortelėse (atsarga arba kitos tos pačios tvarkos kortelės).
**Siūlymas kitai versijai:** V1b neišmesti, o skaičiuoti dviem eilutėmis (norminiai / kiti) – aprėptis nemažėja.

**3. L-m (prižiūrimas aktas, įstatymas nebegalioja).** 35 aktai (79 vietos) iš 108 – derinimo 25, bandymo 10 – turi redakciją, įsigaliojusią įstatymo netekimo galios dieną arba vėliau, ir vis tiek
mini senąjį įstatymą. Tai stipriausia šios rūšies dalis: aktas buvo keičiamas, o nuoroda liko.
`ops/l_cards.py` perdarė pirmas 20 L-m kortelių (ta pati iš anksto nustatyta tvarka): pridėtas registro įrašas apie įstatymą (būsena, įsigaliojo, nebegalioja nuo) ir ar yra kitas
galiojantis įstatymas tokiu pat pavadinimu. Visų 20 registro būsena – „negalioja“; kito tokio pat pavadinimo galiojančio įstatymo nerasta nė vienai (paieška patikrinta: kitur ji tokias poras randa).
Kortelės – `E:\ltlaw\runs\vertical-test1-01\reread-L\readers\batches\batch-01.md`. **Skaitytojai dar nepaleisti** – reikia projekto vadovo sprendimo (20 kortelių, du skaitytojai).

### 3.37. Skaitytojai: 20 perdarytų L-m kortelių ir 140 įstatymų kortelių, 2026-12-16

**Sprendimas (projekto vadovas, 2026-12-16, prieš skaitant):** „ok sure go ahead. i just dont want you missing anything, like haiku models wont expend much tokens dont have to worry about that“.
Supratau taip: (a) 20 perdarytų L-m kortelių skaito Haiku ir Sonnet; (b) dėl Haiku sąnaudų atskirai klausti nereikia, todėl Haiku dabar perskaito ir 140 pagrindinio paleidimo įstatymų
kortelių (`out/main-01-verify`, 3.22), kurios iki šiol buvo neskaitytos. Sonnet toms 140 kortelių neleidžiamas be atskiro „taip“.

**A. L-m su registro įrašu (20 kortelių, Haiku ir Sonnet).** Atsakymai – `out/register-01/vertical-test1-01/reread-L/`.

| | `fact` taip / ne / neaišku | `defect` taip / ne / neaišku | abu „taip“ |
|---|---|---|---|
| Haiku | 19 / 0 / 1 | 15 / 3 / 2 | 15 |
| Sonnet | 20 / 0 / 0 | 13 / 6 / 1 | 13 |
| **Abu skaitytojai** | | 3 kortelėse abu „ne“, 5 – skiriasi | **12 iš 20 (39–78 %)** |

Įrašas kortelę padarė įvertinamą: anksčiau Haiku visur atsakė „neaišku“. Kapa `defect` 0,46. Atmesta: vienkartiniai aktai ir sakiniai apie senas prievoles ar bylas.
**Pataisa 3.36 3 punktui:** ten rašiau, kad aktai, keisti po įstatymo netekimo galios, yra stipriausia dalis. Kortelės to nepatvirtina: iš 5 tokių abu patvirtino 2, iš kitų 15 – 10
(dalis tokių aktų senąjį įstatymą mini sąmoningai, senoms byloms). Skaičiai maži, bet teiginio atsisakau.

**B. 140 įstatymų kortelių (`out/main-01-verify`, tik Haiku).** 140 iš 140 atsakyta, blogų eilučių 0 (`ops/one_reader.py`, `verdicts/haiku/`, `verdicts/haiku-summary.json`).
Skirtumas nuo dev skaitymo (3.19): skaitytojui papildomai pasakyta, kad „antrojo skaitytuvo“ tekstas yra kortelės įrodymas, o ne įrankio teiginys. Dėl to „neaišku“ beveik išnyko
(dev pusėje A2 ir C2 – 0 „taip“ iš 62), bet su dev skaičiais tiesiogiai lyginti negalima.

| Klasė | n | `fact` t / n / ? | `defect` t / n / ? | abu „taip“ |
|---|---|---|---|---|
| A1 tvirti / kandidatai | 7 / 9 | 7/0/0; 7/0/2 | 6/0/1; 6/3/0 | 6; 6 |
| A2 tvirti / kandidatai | 11 / 10 | 3/8/0; 6/0/4 | 2/8/1; 3/2/5 | 2; 3 |
| C2 tvirti / kandidatai | 5 / 8 | 5/0/0; 8/0/0 | 1/3/1; 1/3/4 | 1; 1 |
| S1 tvirti / kandidatai | 10 / 10 | 10/0/0; 8/0/2 | 10/0/0; 8/0/2 | 10; 8 |
| B / B2 kandidatai | 10 / 10 | 10/0/0; 10/0/0 | 2/8/0; 3/6/1 | 2; 3 |
| S2 / S3a kandidatai | 10 / 5 | 10/0/0; 5/0/0 | 4/5/1; 2/2/1 | 4; 2 |
| G1 / S4b / S5 kandidatai | 8 / 3 / 5 | 3/5/0; 2/1/0; 4/0/1 | 2/5/1; 1/2/0; 3/1/1 | 2; 1; 3 |
| C1 / D / S4a / S6a / S6b kandidatai | 1 / 3 / 5 / 5 / 5 | 1/0/0; 3/0/0; 0/0/5; 4/0/1; 4/1/0 | 0/1/0; 0/2/1; 0/1/4; 0/2/3; 0/5/0 | 0 |

1. **Tvirti A ir C radiniai (23 kortelės): 9 „taip“, 11 „ne“, 3 „neaišku“.** Iš 11 „ne“ septyni – ta pati žinoma įrankio klaida (Azartinių lošimų įst. 6 str. 1 d. 3^2 p.), vienas – ANK 256 str.
   (kelios redakcijos viename puslapyje), trys – 2022 m. indeksavimo sakiniai. Tai sutampa su mano skaitymu 3.21–3.22, kurio Haiku nematė.
2. **Haiku klydo:** Socialinės paramos mokiniams įst. (81a6e30430fe) – atsakė „taip“, bet punktas yra, tik registro tekste parašytas „.4)“; to paties nemato ir antras skaitytuvas,
   todėl kortelė klaidina. Taigi iš 9 „taip“ vienas žinomai neteisingas.
3. **S1 (18 iš 20 „taip“) nelaikyti patvirtintu:** dev pusėje Sonnet tvirtus S1 patvirtino tik 1 iš 10, o poįstatyminių aktų V4 kortelėse Haiku buvo dosnus ten, kur Sonnet atsakė „ne“ (3.35).
   Be to, tai teisinis klausimas – ar vėliau išnykęs pagrindas yra trūkumas.
4. **S5:** Haiku paaiškinimai prieštarauja jo paties „taip“ (rašo, kad institucija tebėra), todėl šie 3 „taip“ nieko nereiškia.
5. S4a ir dalis A2, S6a kortelių neįvertinamos: tekstas nukirptas arba neparodytas kitas įstatymas. Kitai versijai – ilgesnės ištraukos.

**Kaina.** 7 agentai, apie 857 tūkst. žetonų (Haiku 753 tūkst., Sonnet 104 tūkst.); savaitės matuoklis „visi modeliai“ prieš 22 %, po 22 %.
**Ribos.** B dalis – vienas skaitytojas; protokolas reikalauja dviejų. Sonnet 140 kortelių dar neskaitė – reikia atskiro „taip“.

**Antras skaitytojas 140 įstatymų kortelių – Claude Sonnet.** Sprendimas (projekto vadovas, 2026-12-16, prieš skaitant): „Yes, run Sonnet“ (140 kortelių, ~0,65 mln. žetonų).
Tos pačios kortelės ir tos pačios instrukcijos kaip Haiku; Haiku atsakymų jis nemato.

**C. 140 įstatymų kortelių – abu skaitytojai (Haiku ir Sonnet).** Sonnet atsakė į 140 iš 140, blogų eilučių 0; 5 agentai, apie 582 tūkst. žetonų; savaitės matuoklis 22 → 23 %.
Failai: `out/main-01-verify/verdicts/` (`sonnet/`, `merge.json`, `haiku-sonnet-table.json`). Sutarta: `fact` 116 iš 140 (kapa 0,54), `defect` 107 iš 140 (kapa 0,63) –
gerokai daugiau nei dev pusėje (0,32 ir 0,31). Iš viso: **abu „taip“ 40, abu „trūkumo nėra“ 53, kita 47.**

| Klasė | tvirti: abu „taip“ / abu „ne“ / kita | kandidatai: abu „taip“ / abu „ne“ / kita |
|---|---|---|
| A1 | 6 / 0 / 1 iš 7 | 5 / 3 / 1 iš 9 |
| A2 | 2 / 8 / 1 iš 11 | 1 / 1 / 8 iš 10 |
| C2 | 1 / 3 / 1 iš 5 | 1 / 3 / 4 iš 8 |
| S1 | 10 / 0 / 0 iš 10 | 6 / 0 / 4 iš 10 |
| S2 | – | 4 / 4 / 2 iš 10 |
| G1 | – | 2 / 5 / 1 iš 8 |
| B2; S4b | – | 1 / 6 / 3 iš 10; 1 / 2 / 0 iš 3 |
| B; C1; D; S3a; S4a; S5; S6a; S6b | – | 0 iš 39 |

1. **Tvirti A ir C (23): abu „taip“ 9, abu „ne“ 11, kita 3.** Iš 9 vienas žinomai klaidingas (81a6e30430fe, registro riktas „.4)“) – abu skaitytojai suklydo, nes kortelė rodo tą patį nukirptą skaitymą.
   Tai įrodo, kad dviejų DI skaitytojų sutarimas nėra patvirtinimas: jie mato tą pačią kortelę.
2. **S1 – pataisa B dalies 3 punktui:** Sonnet čia nebuvo griežtesnis – patvirtino 16 iš 20 (visus 10 tvirtų). Dev pusėje jis buvo patvirtinęs 1 iš 10. Ar vėliau išnykęs pagrindas yra trūkumas,
   lieka teisininkui; mūsų dalys dabar nesutampa: pirmoje dalyje S1 skaičiuojamas radiniu, antroje (V4) – tik statistika. Straipsnyje tai turi būti viena taisyklė.
3. **Sonnet pagavo, Haiku praleido:** Statybos įst. 27^2 str. 1 d. (2 kortelės) – „šios dalies 6 ir 6^1 punktus“ reiškia 27 str. 1 d., ne 27^2 str.; įrankis nustatė ne tą taikinį. Tas pats – Alkoholio
   kontrolės įst. (cff7620ea479).
4. **Be patvirtinimų:** B, C1, D, S3a, S4a, S5, S6a, S6b (39 kortelės). Klasių neišjungiame (aprėptis svarbiau), bet jas reikia rodyti atskirai nuo radinių.

**D. Ką taisyti kitoje taisyklių versijoje (iš visų skaitymų 3.35–3.37).** Kol kas nekeista nieko.
1. Punktas su viršutiniu indeksu po papunkčių a), b) nerandamas (Azartinių lošimų įst. 3^2) – 7 iš 11 atmestų tvirtų.
2. „šios dalies N punktai“ po nuorodos į kitą straipsnį turi reikšti to kito straipsnio dalį.
3. Kelios to paties straipsnio redakcijos viename puslapyje (ANK 256 str.).
4. Taškas prieš punkto numerį („.4)“) registro tekste.
5. Straipsnis su viena nenumeruota dalimi ir punktais skaitomas nevienodai (K-V2-009).
6. Sakiniai apie vienus praėjusius metus (2022 m. indeksavimas) – atskira žyma.
7. Nuoroda kito akto pavadinime „Dėl …“ – atidėti (61 vieta).
8. V1b – dvi eilutės: norminiai ir kiti aktai.
9. S4a: ieškoti ir kitų linksnių; S3a: nelyginti skirtingų straipsnio dalių.
10. Kortelės: registro įrašas apie įstatymą; ilgesnės ištraukos (dalis A2, S6a, S4a neįvertinama dėl nukirpto teksto).
11. S1 ir V4 – viena bendra taisyklė (reikia teisininko).

## 3.38. Trečia taisyklių versija: klaidos pataisytos, vietos surūšiuotos, nieko neištrinta (2026-12-16)

Vadovo nurodymas: tęsti iki galo, bet neišmesti nieko, kas gali būti klaida ir reikalauja papildomos peržiūros.

1. **Ankstesnės versijos išsaugotos** ištisos: `frozen/rules-v1.0-R1-and-v2.0.zip` (50 failų, kopija E diske). Jų skaičiai galioja tokie, kokie paskelbti.
   Darbiniai failai nuo šiol – nauja versija: `FREEZE.json` v1.1 (41 failas), `FREEZE-3.json` v3.0 (18 failų), `PROTOCOL-3.md`; `FREEZE-2.json` lieka tik istorijai.
2. **Pataisytas skaitymas** (PROTOCOL-3.md 2 skyrius): punktas kito punkto bloke, „.4)“, kelios straipsnio redakcijos, „šios dalies“ po kitos dalies, sąvokos už sąvokų straipsnio.
3. **Iš naujo perskaityti visi 908 įstatymai** (`out/v11/`). Palyginta po vieną: dingo 23 vietos, visos A2 („punkto nėra“). Kiekvieno sakinio tekstas peržiūrėtas: visur nuostata yra, klydo įrankis.
   Iš jų viena (81a6e30430fe) buvo abiejų skaitytojų patvirtinta – klaidingai. Naujų: 3 S2 (ANK) ir 31 iš senesnės įrankio versijos skirtumo finansų rinkinyje (62 S1 ten – tos pačios kaip nematytoje pusėje).
   S4a: 33 iš 45 sąvokų apibrėžtos kitoje to paties įstatymo vietoje; vieta dabar nurodoma.
4. **Rūšiavimas** (`ops/triage.py`, `out/v11/triage-laws.jsonl`): 3 093 vietos, su S3a ir papildomomis patikromis; visos 1 772 ankstesnės yra sąraše (programa tai tikrina pati).
   Radiniai 87, reikia peržiūros 1 350, silpnas požymis 1 174, klausimas teisininkui 115, greičiausiai ne klaida 367.
5. **Taisyklės be skaitytojų pagalbos**, ant 461 kortelės, kurią skaitė abu: `tiketina_ne` – 70 kortelių, abu „taip“ 0, vienas „taip“ 2 (grąžintos į peržiūrą); `radinys` – 49, abu „ne“ 0.
   Tai tos pačios kortelės, iš kurių taisyklės kurtos, todėl tai ne tikslumo matavimas.
6. **Mano klaidos, ištaisytos prieš užšaldant:** pirmas punkto pataisymas lygino ne tą numerio dalį (3^2 liko neperkeltas); testų failai buvo paleisti kaip paprasti scenarijai ir nieko netikrino –
   paleisti per pytest (106 praėjo); buvau pridėjęs jungiklį, leidžiantį apeiti užšaldymo patikrą, – pašalintas. Rezervas iki užšaldymo neatvertas.

## 3.39. Stiprių radinių patikra skaitant visą tekstą: vieną klaidą praleido ir įrankis, ir abu skaitytojai (2026-12-16)

Rengiant puslapį perskaityti 18 stiprių radinių, kurie dar neturėjo įrašo, ir visi „tekstas persikėlė“ (S2) radiniai, kuriuos patvirtino bent vienas skaitytojas.

1. **ANK 420 str. 6 d. (a751ea687536, S2) – ne klaida**, nors abu skaitytojai atsakė „taip“. 6 dalis iš eilės nustato sankcijas už 1–5 dalis ir buvo perrašyta kartu su nauja numeracija.
   Vieta palikta sąraše „greičiausiai ne klaidos“ su priežastimi. (Pirmiau čia buvo parašyta, kad kortelėje matėsi tik vienas tos dalies sakinys. Tai netikslu: kortelė rodė sakinį iš visai kito straipsnio, žr. 3.40.)
2. **Pensijų kaupimo įst. 21 str. 6 d. (e789c9542c9c)** – nurodytas 7^1 straipsnis įsigalioja 2028-01-01; perkelta į peržiūrą.
3. **Bankų įst. 36^1 str. 1 d. (9098f7099998)** – nuoroda gali būti teisinga; išimta iš bendro įrašo, perkelta į peržiūrą.
4. Likę 16 iš 18 įrašyti į puslapį; S2 iš jų – trys (b301eae8, 08533da0, cf984a71), visų dabartinis ir persikėlęs tekstas perskaitytas.
5. **Dvi naujos pagalbinės patikros** (užšaldytų failų nekeičia, tik prideda pastabas peržiūrinčiam):
   `ops/future_targets.py` – ar „nesanti“ nuostata atsiranda vėlesnėje redakcijoje: 37 iš 164;
   antrasis skaitytuvas (`flatcheck`) dabartinėje redakcijoje randa 26 nuostatas, kurių pirmasis nerado: 25 iš jų – Aplinkos apsaugos įstatyme, kurio pastraipos nenumeruotos. Jos lieka peržiūroje su pastraipos tekstu.
   Iš 36 stiprių „nuostatos nėra“ radinių antrasis skaitytuvas nerado nė vienos – abu skaitymai sutampa.
6. `ops/s2_reenacted.py` – ar nuorodą turinti nuostata pati perrašyta tada ar vėliau, kai tekstas persikėlė (1 punkto klaidos priežastis). Rezultatas – `out/v11/s2-reenacted.json`.

## 3.40. Kortelės skaitytojams rodė per mažai, o 23 kartus – ne tą vietą (2026-12-16)

Vadovo pastaba: iš vieno sakinio nieko negalima pasakyti, skaitytojams reikia daugiau konteksto. Patikrinta, ką jie iš tikrųjų matė.

1. **Klaida kortelių programoje** (`ltlaw/cards.py`): sakinio vieta ieškota pagal pirmas 60 raidžių, imta pirma pasitaikiusi visame įstatyme, straipsnis nelygintas.
   `ops/audit_cards.py` palygino visas 516 įstatymų kortelių su radiniais: 15 kartų rodytas kitas straipsnis, 8 kartus – kitas to paties straipsnio sakinys; 34 kortelės sakinio neturi (jo ir nereikia),
   23 yra iš derinimo rinkinio, kurio radiniai čia neieškoti. Kortelių sąrašas – `out/v11/cards-audit.json`.
   Iš abiejų skaitytojų patvirtintų radinių paliesti du: ANK 420 str. (pasirodė ne klaida) ir Viešųjų pirkimų įst. 95 str. (visas tekstas perskaitytas, klaida yra).
   Poįstatyminių aktų kortelėse šios klaidos nėra: jos rodo su radiniu išsaugotą sakinį.
2. **Naujos kortelės** (`ops/context_cards.py`): visas cituojantis straipsnis, visas cituojamas straipsnis, o kai tekstas persikėlė – ir abi vietos senojoje redakcijoje; nenumeruotos pastraipos suskaičiuotos.
   Iš labai ilgo straipsnio (per 7 000 raidžių) visa rodoma reikalinga dalis, kitos eilutės sutrumpintos. Skaitytojas privalo pacituoti įstatymo žodžius, nulėmusius atsakymą; programa tikrina, ar jie tekste yra.
3. **Pirmas ratas** (`ops/context_run1.py`): 575 vietos – visi „radiniai“ ir „reikia peržiūros“ (be S1, S3a ir D), visos 23 blogai parodytos vietos ir 23 ranka patikrintos įrankio klaidos kaip paslėpta patikra.
4. **Bandymas su trimis pluoštais (45 vietos, Haiku):** visos 11 ranka patikrintų įrankio klaidų atpažintos (ankstesnis skaitymas 4 iš jų nebuvo matęs); ANK 420 str. dabar „ne klaida“ su teisinga priežastimi.
   Skaitytojas rado dar 4 įrankio klaidas Alkoholio kontrolės įst. 34 str. (punktai yra 17 str. 2 dalyje, ne 34 str.) – patikrinta įstatyme, jis teisus.
   Ar skaitytojas atpažįsta tikras klaidas, iš šio bandymo nematyti: 18 ranka patvirtintų klaidų yra kituose pluoštuose.
5. **`ops/s2_reenacted.py` rezultatas (124 „tekstas persikėlė“ vietos):** nuorodą turinti nuostata perrašyta kartu su numeracija ar vėliau – 35; nepaliesta – 30; persikėlimo redakcija nerasta – 59 (apie jas ši patikra nieko nesako).
   Iš 9 stiprių radinių perrašyta viena – ANK 420 str.; 6 nepaliestos, tad nuoroda tikrai liko sena; 2 nerastos (b301eae8, 3c0a9a4c), jų tekstai perskaityti ranka.
6. **Pirma pusė (25 pluoštai + bandymo du, 340 vietų):** iš 11 ranka patvirtintų tikrų klaidų atpažintos visos 11; iš 19 ranka rastų įrankio klaidų – 13.
   Likusios 6 – ta pati formuluotė „šios dalies N punktuose“ iškart po kitos dalies paminėjimo. Skaitytojas sako, kad taisytinas pats įstatymo sakinys. Tai pagrįsta: vietos grąžintinos į peržiūrą kaip dviprasmiška formuluotė, o ne paliktinos kaip įrankio klaida.
   Visų 340 atsakymai: klaida 143, ne klaida 116, neaišku 81. Vieno Haiku atsakymas grupės nekeičia, tik rodomas peržiūrinčiam; radinys, kurio Haiku nepatvirtino, grąžinamas į peržiūrą.
7. **Antra klaida tarp svarbiausių radinių** (7c26d93423cd, įst. dėl ES valstybių narių sprendimų baudžiamosiose bylose 9 str. 5 d.; puslapyje buvo 1 lygyje): oficialus puslapis spausdina dvi dalies redakcijas, o įrankis skaitė senąją –
   nuo 2023-01-01 ta dalis netekusi galios. Abu pirmojo rato skaitytojai buvo atsakę „taip“. `ops/printed_twice.py`: dvi redakcijas spausdina 23 įstatymai, jose stovi 2 iš 3 093 vietų; kita (d4f62766df05) lieka peržiūroje.
   Žinomas ribotumas: ta pati spausdinimo ypatybė gali pasitaikyti ir poįstatyminiuose aktuose; užšaldyta v3.0 jos neatpažįsta, tad prieš skelbiant reikia patikrinti kiekvieno akto kortelę.
8. **Visas pirmas ratas (575 vietos, 51 pluoštas, Haiku):** klaida 230, ne klaida 215, neaišku 130. Ranka patvirtintos tikros klaidos – atpažintos 18 iš 18; ranka rastos įrankio klaidos – 18 iš 24 (likusios 6 – „šios dalies“, žr. 6 p.).
   Iš stiprių radinių „ne klaida“ – 2 (a751ea687536, 7c26d93423cd, abu jau nukelti), „neaišku“ – 12, dažniausiai todėl, kad kortelė neįrodė panaikinimo ar kad straipsnio nėra.
   Atsakymai – `out/v11/readers-context/haiku-merged.json`.
9. **Antras ratas** (`ops/context_run2.py`, 130 neaiškių vietų, 12 pluoštų): pridėtas registro įrašas apie cituojamą įstatymą, visas cituojamo įstatymo straipsnių numerių sąrašas, apibrėžimų eilutės ir anksčiau sakinyje minėtas straipsnis.
10. **Antro rato rezultatas:** iš 130 neaiškių vietų klaida 45, ne klaida 14, vis dar neaišku 71. **Galutinai iš 575: klaida 275, ne klaida 229, neaišku 71** (`out/v11/haiku-context.json`). Tai vieno modelio nuomonė, ne patvirtintos klaidos.
    Iš 87 stiprių radinių patvirtinta 81. Likę 6 perskaityti ranka: 2 – ne klaidos (a751ea687536, 7c26d93423cd); 3 grąžinti į peržiūrą (8b537a964431, 5477fc9be940, 15987de52dd6);
    8471a3c04943 (Seimo statuto 8 str. mini Seimo rinkimų įst.) lieka radinys: registre jis negalioja nuo 2022-09-01, o kito įstatymo tokiu pavadinimu nėra.
    Į peržiūrą grąžintos 6 „šios dalies“ vietos; į „greičiausiai ne klaidos“ nukeltos 4 Alkoholio kontrolės įst. vietos. Niekas neištrinta.
11. **Trečias ratas** (`ops/context_run3.py`, 609 vietos, 36 pluoštai): tikrinama priešinga rizika – ar tarp „greičiausiai ne klaidos“ neliko tikrų klaidų (309 vietos), ir D klasė (300 vietų). Atsakymas „klaida“ grąžina vietą į peržiūrą.
    Silpnų požymių grupė (1 174) su visu straipsniu neskaityta; ji lieka atskirame sąraše.
12. **Trečio rato rezultatas (609 vietos):** iš 341 „greičiausiai ne klaidos“ vietos ne klaida 255, neaišku 76, **klaida 10 – grąžintos į peržiūrą**. D klasė (268 peržiūros vietos): ne klaida 105, neaišku 163, klaida 0; dažniausiai trūko cituojančio akto priėmimo datos (amnestijos aktai).
    Iš viso su visu straipsniu perskaitytos 1 184 vietos.
13. **v3.0 pakartotas paleidimas, test1 (41 231 aktas) baigtas ir sulygintas su senuoju:** 15 744 → 15 741, naujų 0, dingo 3. Visi 3 cituoja Socialinės paramos mokiniams įst. 15 str. 4 d. 4 p.; punktas yra, oficialiame tekste parašytas „.4)“ – buvo įrankio klaida. Sąrašas – `compare-old.json`.
14. **Aktų kortelės su kontekstu** (`ops/act_context.py`): visas aktas arba jo pradžia ir ±3 500 ženklų apie nuorodą, visas cituojamas straipsnis priėmimo dieną / paskutinėje redakcijoje, kurioje nuostata buvo, / dabar. Bandymas – 190 jau skaitytų test1 imties kortelių.
15. **Aktų imtis perskaityta su kontekstu (190 test1 kortelių, 35 pluoštai, Haiku):** klaida 56, ne klaida 97, neaišku 37 (`out/v3-test1/act-context-readings.json`). Pagrindinių rūšių V1, V1b, V2, V3 80 kortelių: klaida 52, ne klaida 21, neaišku 7.
    Abu kartus skaityta 40 iš jų. **Tose pačiose 40 kortelių: trumpose kortelėse Haiku sakė „klaida“ 38, Sonnet 32; su kontekstu Haiku – 29.** Vadinasi, trumpos kortelės klaidų skaičių didino. L-m: klaida 0 iš 20, neaišku 15 – senosiose kortelėse nebuvo registro įrašo; naujose jis yra.
    Kontrolinėse A, H, Xn, Xo – klaida 0 iš 40; V4 – 3 iš 10; P – 1 iš 20; L-1 – 0 iš 20. Imtis sudaryta iš v2.0 paleidimo, todėl joje dar yra vietų, kurias v3.0 jau atideda (nuoroda kito akto pavadinime, „.4)“).
16. **Skaitytojas rado įrankio klaidą (V2).** Gamtinių dujų įst. 14 str. 2003 m. redakcijoje 2–6 dalys atspausdintos ankstesnės eilutės viduje, todėl įrankis matė tik 1 ir 7 dalis ir teigė, kad 6 dalies nebebuvo. Piliečių nuosavybės teisių įst. 12 str. pirma dalis nenumeruota.
    Iš keturių tokių kortelių pirmajame rate skaitytos dvi: vieną abu skaitytojai palaikė klaida, dėl kitos abu atsakė „neaišku“. `ops/recheck.py` antrą kartą žiūri į tą pačią redakciją: test1 – **9 iš 153 V2 neteisingos; V1 0 iš 183, V1b 0 iš 248, V1bo 0 iš 243, V3 0 iš 196**.
    Pirmi du šios patikros variantai patys klydo (palaikė dalimis keičiančių įstatymų sąrašą; nepaisė „Neteko galios“) – rasta tikrinant tekstą, pataisyta, yra testai. Vietos neištrinamos: rūšis „X provision found on second look“.
    Pagal PROTOCOL-3 4 skyrių versija taisoma ir užšaldoma iš naujo (v3.1) prieš atveriant rezervą.
17. **Mano riktas:** kurdamas testus perrašiau jau buvusį `tests/test_recheck.py`; grąžintas iš `frozen/rules-v1.1-and-v3.0.zip` baitas į baitą, nauji testai – `tests/test_act_recheck.py`.
18. **Projekto vadovo pastaba:** radinių turi daugėti, ne mažėti; jie negali dingti dėl per mažo konteksto. Perskaityti visi 21 aktų radiniai, kuriems anksčiau bent vienas skaitytojas sakė „klaida“, o dabar Haiku nebe.
    8 iš jų atrodo tikros klaidos (K-V3-010, K-V3-006, K-V1-005, K-V1b-002, K-V1b-006, K-L-m-001, K-L-m-002, K-L-m-003): kortelėje trūko įrodymo (registro įrašo apie panaikintą įstatymą, nukirsto ilgo straipsnio pabaigos, įrankio nurodytos datos). Likę – įrankio klaidos („.4)“, dalis eilutės viduje), senasis to paties pavadinimo įstatymas arba jau įvykdyti aktai.
    **Skaitytojų taisyklės klaida:** „vienkartinis, jau įvykdytas aktas – ne klaida“ galiojo ir V2, V3 rūšims, nors ten nuoroda buvo neteisinga jau pasirašant. Pataisyta: tokiais atvejais „klaida“, su pastaba „one-off“. Kortelės papildytos; 57 vietos skaitomos iš naujo.
19. **Daugiau radinių:** (a) 1 174 silpni požymiai skaitomi su visu straipsniu (`ops/context_run4.py`), skaitytojas dar nurodo kitas pastebėtas klaidas; (b) bandymas – 12 atsitiktinai (SHA-256) parinktų ištisų įstatymų be jokios įrankio užuominos (`ops/whole_laws.py`).
20. **57 kortelės perskaitytos iš naujo su trūkstamais įrodymais:** visos 8 tikros klaidos (18 p.) vėl „klaida“. Iš visų 190 test1 kortelių dabar klaida 85 (buvo 56), ne klaida 98, neaišku 7 (`out/v3-test1/act-context-readings-2.json`).
    Pagrindinės rūšys (po 20): V1 16, V1b 13, V2 15, V3 18, L-m 14. Penkios L-m kortelės „ne klaida“ skaitytos dar be registro įrašo – skaityti iš naujo. Taisyklės ir kortelės tarp skaitymų keitėsi, todėl tai ne tikslumo matavimas.
21. **v3 dev paleidimas (84 533 aktų dalis be Seimo nutarimų) sulygintas su senuoju:** 32 485 → 31 931; dingo 554: 548 – Seimo nutarimai, kurių v3 šioje dalyje sąmoningai neskaito, 6 – „.4)“. Naujų 0. Seimo nutarimų radiniai išsaugoti `out/v3-dev/seimas-resolutions.jsonl` (572 eilutės, 548 skirtingi radiniai) – peržiūrėti vėliau.
22. **Antra įrankio klaida: nenumeruotos dalys (V3).** Valstybinių pensijų įst. 4 str. 2 d. 3 p. yra – antros nenumeruotos pastraipos 3 punktas; įrankis teigė, kad straipsnyje tik punktai. Pirmoji patikra to nerado, nes žiūrėjo šiandienos, ne priėmimo dienos redakciją.
    Pataisyta (`ops/recheck.py`, 6 testai). Iš viso pažymėta: dev – V2 8 iš 275, V3 24 iš 362, V1b 2 iš 623; test1 – V2 9 iš 153, V3 18 iš 196; V1 ir V1bo – 0. Vietos lieka peržiūros grupėje.
23. **12 ištisų įstatymų be užuominų (Haiku):** 53 pranešimai, iš 12 įstatymų 10-yje įrankis nebuvo radęs nieko. Patikrinta ranka, tikros bent 6: Prekybos, pramonės ir amatų rūmų įst. 12 str. („11 punktas dėl Rūmų arbitražo“ – arbitražas yra 13 punktas, 11 – force majeure pažymos);
    Privačios detektyvinės veiklos įst. 8 str. 1 d. 6 p. (cituoja 12 str. 2 d. dėl kvalifikacijos pažymėjimo, o ten – veiklos pažymėjimas); Valstybės vėliavos įst. 4 str. 4 d. ir 13 str. (ar statutinės institucijos gali turėti vėliavas);
    Ūkinių bendrijų įst. „tai pat“ ir „Bendrijos jungtinės veiklos sutartyje“ (turėtų būti „Bendrosios“); Odontologų rūmų įst. 13 str. 7 d. „patiksinti“. Likę nepatikrinti; dalis – redakcinės pastabos ar seni terminai.
    Visi 908 įstatymai – 56,3 mln. ženklų, apie 1 130 skaitymų po ~50 tūkst. ženklų.
24. **Silpni požymiai perskaityti (1 174, 51 pluoštas, Haiku):** klaida 29 – pakeltos į peržiūrą; ne klaida 986, neaišku 159 – lieka silpnų požymių sąraše. Praėję terminai (T1i, 637): klaida 1. Institucijos (S5, 387): klaida 11.
    Pakeliui skaitytojas nurodė 102 kitas galimas klaidas 82 įstatymuose (`out/v11/other-mistakes.json`); netikrintos, dalis – puslapio išdėstymo, ne įstatymo klaidos.
25. **Taisyklių tvarkos klaida:** žyma „nenumeruota dalis“ buvo įrašoma, bet V3 rūšis nustatoma anksčiau, todėl ji neveikė (V3 dev liko 329 aktai). Pastebėta iš nepasikeitusio skaičiaus, pataisyta, yra testas. Dabar V3: dev 305, test1 155 aktai.
    PROTOCOL-3 papildytas (v3.1): antras žvilgsnis, tikri dev ir test1 skaičiai, skaitymas su kontekstu. Bus užšaldyta perskaičius naują dev imtį ir prieš atveriant rezervą.
26. **19 įstatymų radinių, netekusių žymos „klaida“, perskaityti ranka.** Daugumos „ne klaida“ teisinga (pvz., generalinis prokuroras, kariuomenės vadas, notarų biurai tebėra). Viena tikra klaida buvo likusi „neaišku“: Kelių įst. 5 str. 8 d. mini 2004 m. panaikintą „Geležinkelio transporto kodeksą“ (dabar – „Geležinkelių“).
    Priežastis ta pati – kortelėje nebuvo, koks įstatymas galioja dabar. Todėl peržiūrėtos ir kitos „neaišku“ vietos apie panaikintus įstatymus: ranka patvirtintos dar 7 – „Archyvų įstatymas“ 5 įstatymuose (Akcinių bendrovių 12 str., Nekilnojamojo turto kadastro 22 str., Finansų įstaigų 31 str., Sveikatos priežiūros įstaigų 37 str., Asociacijų 17 str.; dabar „Dokumentų ir archyvų įstatymas“, tas pats Nr. I-1115),
    Viešųjų ir privačių interesų derinimo įst. 5 str. (Seimo rinkimų įst.) ir Kilnojamųjų kultūros vertybių apsaugos įst. 5 str. (Valstybės registrų įst.). Archyvų atvejais įrankis rodė ne tą įstatymą (senesnį, panaikintą 1995 m.), bet pati pasenusi nuoroda tikra.
    Būsimose kortelėse apie panaikintą įstatymą turi būti nurodyta, koks įstatymas galioja dabar.
27. **Nenumeruotos dalys įstatymuose:** iš 121 nuorodos į 2 ar vėlesnę dalį 15 rodo į straipsnius be dalių numerių (daugiausia Aplinkos apsaugos įst. 15 ir 91 str.). Visas 15 skaitytojas su visu straipsniu jau buvo pažymėjęs „ne klaida“; pagrindiniame sąraše jų nėra, lieka peržiūroje.
28. **Atidėti aktai dabar išvardijami, ne tik suskaičiuojami.** Perstačius puslapį iš v3 paleidimų L kandidatų sumažėjo nuo 828 iki 475. Niekas neištrinta: v3 rūšiavimas 445 aktus (491 vieta) atidėjo kaip greičiausiai ne klaidas – 383 vienkartiniai, jau įvykdyti aktai, 62 su nuoroda kito akto pavadinime – bet puslapis rodė tik skaičių.
    `ops/radiniai_vertical.py` (v3.1) įrašo visą sąrašą į `set_aside.json`, o puslapis rodo kiekvieną aktą su priežastimi ir nuoroda.
29. **Nauja dev imtis (125 kortelės, 33 pluoštai) skaitoma su kontekstu.** Prie panaikinto įstatymo kortelėje dabar nurodyti ir panašaus pavadinimo galiojantys įstatymai (26 p. pamoka).
30. **Nauja dev imtis perskaityta (125 kortelės, Haiku, visas kontekstas):** klaida 72, ne klaida 45, neaišku 8. Pagal rūšis (po 15): V2 15, V3 15, L-m 14, V1 13, V1b 11; V1bo 0 iš 5. V1 ir V1b „ne klaida“ atvejais įrankio faktas teisingas, bet aktas vienkartinis ir jau įvykdytas. Naujų taisyklių klaidų nerasta (`out/v3-dev/act-context-readings.json`).
    Pastaba: tai dev dalis ir vienas skaitytojas, todėl ne galutinis tikslumo matavimas.
31. **Supainiotas to paties pavadinimo įstatymas:** perskaičius visus aktų tekstus, iš 4 390 vietų apie panaikintus įstatymus įrankis parinko ne tą įstatymą 7 aktuose (Gyventojų turto ir pajamų deklaravimo – 4, Archyvų – 3): registre yra senas panaikintas ir galiojantis, vėliau pervadintas įstatymas. Pasenęs pavadinimas vis tiek tikras. Taisyklė nekeista, vietos: `out/v3-dev/wrong-law-suspects.json` (31 įtarimas; kituose minimas pakeitimo įstatymo numeris).
    Pirmas bandymas tikrinti pagal trumpas ištraukas nieko neparodė, nes jose beveik nėra „Žin.“ nuorodų; kartota su visu tekstu.
32. **v3.1 užšaldyta (2026-12-16 14:02, `FREEZE-3.json`, 22 failai, 6f8522cc…; archyvas `frozen/rules-v1.1-and-v3.1.zip`, kopija E diske).** Pirmas bandymas nepavyko: naujas testas `tests/` aplanke keitė 1 etapo užraktą, todėl perkeltas į `ops/tests/`; 1 etapo užraktas nepaliestas.
    Tada vieną kartą paleistas rezervas (test2) pagal PROTOCOL-3 4 skyrių.
33. **29 silpni požymiai, kuriuos skaitytojas pavadino klaidomis, perskaityti ranka.** 10 iš 11 pakartotų žodžių – skaitytojo klaidos, nes tai terminai greta kito žodžio („su su turtu susietų žetonų“, „fondų fondų“, „mokestį mokestį išskaičiuojantis asmuo“, „asmens asmens kodas“): perkelti prie greičiausiai ne klaidų, rodomi su priežastimi. Tikras 1: „mutandis mutandis“ (Geležinkelių transporto eismo saugos įst. 1 str.), puslapyje jau buvęs.
    (Pataisyta: iš pradžių čia klaidingai buvo parašyta, kad tikri 6.)
    Finansinių priemonių rinkų įst. 104 ir 105^1 str. nuorodos į 14 str. 2 d. greičiausiai tebėra teisingos – peržiūra teisininkui. Pasenę įstaigų pavadinimai (pvz., Maisto įst. 9 str. – Ūkio ministerija) lieka peržiūroje.
34. **Įstaigos, kurios tebėra, tik registre užrašytos kitaip:** 67 S5 vietos (generalinis prokuroras 29, valstybės kontrolierius 28, Augalininkystės tarnyba 10; sąrašas `out/v11/s5-alive.json`). Pagrindiniame sąraše jų nėra. Dvi Augalininkystės tarnybos vietos, kurias skaitytojas pavadino klaidomis, pataisytos ranka; kitoms puslapyje dar reikia pridėti šį paaiškinimą.
35. **Rezervas (test2) paleistas vieną kartą su užšaldyta v3.1:** 40 988 aktai, 2 007 s, 15 644 vietos. Visi septyni skaičiai (aktais) iš anksto užrašytose ribose: V1 97 (61–134), V1b 107 (92–177), V1bo 201 (142–244), V2 128 (83–165), V3 144 (108–199), L-m 30 (9–48), V4 9 598 (9 446–10 174). Rezultatai `out/v3-test2/`.
    Puslapiui 910 aktų; dar 137 atidėti ir išvardyti su priežastimi. 125 kortelių imtį su visu kontekstu skaito Haiku.
36. **Puslapio duomenys iš visų trijų paleidimų.** 67 vietos apie įstaigas, kurios tebėra (34 p.), perkeltos prie greičiausiai ne klaidų su paaiškinimu. Supainiotas to paties pavadinimo įstatymas (31 p.) su nauju ketvirčiu – 9 aktai (`ops/wrong_law.py`, `out/v11/wrong-law-suspects.json`); trims, kurie rodomi kortelėmis, prirašyta, kad pasenęs tik pavadinimas.
37. **Rezervo (test2) imtis perskaityta (125 kortelės, Haiku, visas kontekstas, `out/v3-test2/act-context-readings.json`):** klaida 74, ne klaida 43, neaišku 8. Penkiose pagrindinėse rūšyse 66 iš 75: V1 13, V1b 10, V2 14, V3 15, L-m 14 (po 15). V1bo 1 iš 5, V4 3 iš 5.
    Pagrindinių rūšių „ne klaida“ priežastys – vienkartinis įvykdytas aktas, praeities aprašymas arba citata; įrankio nurodytas faktas visur teisingas. Vietos, kurias skaitytojas pavadino klaidomis už pagrindinių rūšių ribų, visos yra peržiūros arba teisininko grupėje. Vienas skaitytojas – ne tikslumo matavimas.
38. **Puslapis atnaujintas ir paskelbtas (privatus, versija 1797425115-d8fd):** 115 numeruotų įrašų (6 nauji iš ištisai perskaitytų įstatymų), 8 310 išskleidžiamų eilučių. Pataisyta: rodyta „0“ perskaitytų aktų ir tuščia suvestinė lentelė (skaityta iš seno aplanko). 1 754 aktai, kurių įrankis nepajėgė įvertinti, dabar išvardyti (`ops/acts_unplaced.py`), ne tik suskaičiuoti.
39. **Visi neskaityti kandidatai perskaityti (2026-12-16, Haiku, visas kontekstas):** `ops/candidate_cards.py` → 4 212 vietų 685 rinkmenose (`E:/ltlaw/readers/candidates/`), atsakymai `out/v12/candidates/haiku/`, sąsajos su puslapio įrašais – `meta.json`. Dar 296 vietos buvo skaitytos anksčiau imtyse.
    Pirmas skaitymas: klaida 2 684, ne klaida 1 399, neaišku 129. Rankomis peržiūrėti visi iki tol buvę V1, V2 ir V3 „ne klaida“ bei „neaišku“ (113): beveik visi pagrįsti (aktas sąmoningai cituoja ankstesnę redakciją; vienkartinis įvykdytas aktas; pavyzdys taisyklėse).
    Pakartotinai skaitoma 219 vietų (`ops/candidate_again.py`, `out/v12/candidates-again/`): 129 neaiškios, 16 „įrankis klydo“, 74 „ne“ dėl abejotinos priežasties (nuoroda į „Žin.“ palaikyta sąmoningu senos redakcijos citavimu; mano pastaba apie vienodą redakcijų tekstą palaikyta prieštaravimu).
    Rasta įrankio klaida: „70-1 straipsnio“ skaitoma kaip 70 straipsnis (viršutinis indeksas su brūkšneliu). Užrakinta v3.1 taisyklė nekeičiama; tokios vietos – peržiūrai.
40. **100 įstatymų perskaityti ištisai, be įrankio užuominų:** `ops/law_parts.py` (ilgi įstatymai supjaustyti straipsnių ribomis, prie dalies pridėti joje cituojami straipsniai) → 445 dalys, atsakymai `out/v12/laws100/haiku/`. Atranka – 100 įstatymų, į kuriuos rodo daugiausia įrankio pažymėtų poįstatyminių aktų (ne visų citavimų skaičius).
    Kartu su ankstesniais 12 įstatymų – 2 027 skirtingi pranešimai 111 įstatymų (`out/v12/law-reports.json`); tik 51 atveju tas pačias vietas jau buvo pažymėjęs įrankis. Kiekvieną pranešimą antras nepriklausomas Haiku skaito su visu straipsniu ir straipsniais, į kuriuos rodoma (`ops/law_reports.py`, `out/v12/law-second/`, 286 rinkmenos).
41. **Pataisytini puslapio teiginiai (2026-12-16):** sakinys, kad didžiausią poveikį „priskiria tik žmogus“, neteisingas – lygius 115 įrašų parinko Claude, žmogus jų netikrino; 93 įrašas (data BK patvirtinimo įstatyme) nepatikrintas pagal kitą šaltinį; 13 iš 115 įrašų – Lietuvos banko nutarimai, ne įstatymai.
42. **Abu skaitymai baigti.** Įstatymų pranešimai (`ops/law_verdicts.py` → `out/v12/law-verdicts.json`, 2 027): antrasis skaitytojas – klaida 1 257, neaišku 499, ne klaida 271. Neaiškių daugiausia numeracijos pranešimuose (169), nes kortelėje nebuvo viso straipsnių sąrašo – reikia patikrinti įrankiu.
    Kandidatai po pakartotinio skaitymo (`ops/ai_verdicts.py` → `out/v12/candidate-verdicts.json`): 4 543 vietos – klaida 2 927, ne klaida 1 551, neaišku 65. Puslapio kortelėse rodomas atsakymas ir priežastis; eilė grupėje: klaida, neaišku, ne klaida.
    Svarbiausia nauja rūšis: nuoroda į vietą, kuri yra, bet kalba apie ką kita. Įrankis tokių nemato (jis tikrina, ar vieta yra). 43 stipriausi pranešimai tikrinami rankomis tekste.
43. **Pranešimai patikrinti rankomis tekste (`ops/whole_law_findings.py`):** Claude perskaitė abi vietas ir patvirtino 66 klaidas (35 – dvi to paties įstatymo nuostatos prieštarauja viena kitai, 31 – nuoroda rodo ne į tą vietą); jos apima 76 pranešimus. Dar 94 pranešimai peržiūrėti ir nepridėti: 20 – tikėtina klaida, bet turi pasakyti teisininkas; 22 – abejotina; 52 – ne klaida (iš jų 10 – straipsnio numeris sugadintas verčiant failą į tekstą).
    Pavyzdžiai: CK 1.68 str. 2 d. pasekmės sukeistos vietomis, palyginti su 3 d.; CK 6.763 str. 1 d. 1 p. „įgaliotinis panaikina įgaliojimą“ (tikėtina – įgaliotojas); CPK 296 str. 1 d. 12 p. palieka ieškinį nenagrinėtą ten, kur 95^1 str. 3 d. liepia nagrinėti; BPK 360 str. 6 d. ir 362 str. 2 d. nurodo skirtingus teismus.
    Kiekvienos citatos žodžiai programa patikrinti įstatymo tekste (80 iš 80 įrašų su citata; dar 2 KT įrašai – be citatos, su registro pastaba). Likusių ~1 860 pranešimų, išskyrus AI, niekas netikrino.
44. **Nauja rūšis KT: Konstitucinio Teismo paneigtas tekstas tebėra įstatyme.** `ops/konst_notes.py` visuose 908 įstatymuose rado 39 registro pastabas (21 įstatymas). Pastaba gali likti ir ištaisius tekstą, todėl kiekviena palyginta su dabartiniu tekstu: 16 įrašų. Neįtraukta: jau ištaisyti (Seimo statuto 208 str., ABTĮ 156 str., Socialinių išmokų 16 str. 4 d.) ir seni istoriniai aktai. Nutarimų datų ir numerių pastabose nėra – juos dar reikia surasti.
45. **Puslapis atnaujintas ir paskelbtas (privatus, versija 1797439198-9986):** 197 numeruoti įrašai (lygiai 29 / 76 / 62 / 30), 3 646 kandidatai su AI skaitytojo atsakymu ir priežastimi, visi 2 027 ištisinio skaitymo pranešimai su abiejų skaitytojų žodžiais. Lygius parinko Claude; teisininkas nieko dar netikrino.
    Įstatymų sąrašuose AI neskaitė 631 iš 2 910 vietų: 587 S3a (tekstas pakito nenurodžius keičiančio akto – reikia lyginti su keitimo aktais) ir 44 S1. Testai: 113 praeina; abu užraktai (v1.1 ir v3.1) sutampa.
46. **Likusių 796 įstatymų ištisinis skaitymas pradėtas (2026-12-16, vartotojo sutikimas „Read the rest“).** `ops/law_rest.py` → 811 rinkmenų (`E:/ltlaw/readers/laws-rest/`), iš jų 105 su keliais trumpais ištisais įstatymais; įstatymų teksto 32,2 mln. ženklų. Atsakymai – `out/v12/laws-rest/haiku/`, patikra – `python -I ops/readers_check.py laws-rest 1 811`.
    Nutrūkus darbui: trūkstamas rinkmenas vėl skaityti pagal `out/v12/laws-rest/PROMPT.md`; po to – antras skaitymas (`ops/law_reports.py`) kiekvienam naujam pranešimui.
47. **Visi 908 įstatymai perskaityti ištisai (2026-12-16).** Likusiuose 796 įstatymuose pirmasis skaitytojas (Haiku) pranešė 3 692 vietas. Kiekvieną antras nepriklausomas Haiku skaitė su visu straipsniu ir straipsniais, į kuriuos rodoma: klaida 2 578, neaišku 779, ne klaida 335. Kartu su ankstesniais 112 įstatymų – 5 719 pranešimų: klaida 3 835, neaišku 1 278, ne klaida 606.
    Kiekvieno įstatymo klaidų ieškojo tik vienas skaitytojas, todėl dalis klaidų galėjo likti nepastebėta.
48. **Patikrinta tekste (Claude, ne žmogus):** iš 3 692 pranešimų – 291 naujas numeruotas radinys 169 įstatymuose (lygiai 2 / 31 / 121 / 137), 28 pasikartojimai, 36 apie jau numeruotas vietas, 306 su pastaba (tikėtina 107, abejotina 92, ne klaida 107). Likę 3 031 rankomis netikrinti, bet visi yra puslapio sąraše su abiejų skaitytojų žodžiais.
    Iš stipriausių (antrasis skaitytojas – „klaida“ arba „neaišku“, tikrumas „high“) be atskiro sprendimo liko 189: tai teksto pranešimai, peržiūrėti tik sąraše, daugiausia paprastos rašybos klaidos.
    Nauji tipai: NG – panaikintas ar pakeistas tekstas tebespausdinamas kaip galiojantis; SK – skaičiai nesutampa; TX – iškraipyti ar praleisti žodžiai; SV – tas pats dalykas dviem vardais; K – neteisingai nurodytas ES ar kitas aktas. Failai: `ops/rest_findings.py`, `ops/rest_confirmed.py`, `ops/rest_hand.py`; juos sujungia `ops/whole_law_findings.py` (visos 373 įrašų citatos programa patikrintos įstatymo tekste).
49. **Mano paties sakinių patikra.** 260 naujų paaiškinimų dar kartą perskaitė Haiku (12 rinkmenų) ir suabejojo 112. Kiekviena abejonė patikrinta įstatymo tekste: 31 įrašas pataisytas, 13 atšaukta (7 – ne klaida, 6 – abejotina); jie liko sąraše su priežastimi. Po šios patikros pridėti dar 44 įrašai (37 + 7); jų sakinių antras skaitytojas netikrino.
    Klaidų priežastys, kurių vengti: (a) 2005 m. panaikintas straipsnis vėliau atkurtas – prieš rašant „panaikinta“, žiūrėti naujausią pakeitimą po straipsniu (Vidaus vandenų transporto kodekso 31 str. pakeistas 2025-12-23); (b) registre yra dvi 1993 m. Seimo statuto dalys, kuriose priimti tik kai kurie straipsniai, todėl numerių tarpai jose įprasti; (c) „Sodros“ biudžetuose priedo skirtumas tiksliai lygus ankstesnių metų skolai iš 5 straipsnio, tai ne klaida; (d) antraštės su sugadintu indeksu („34^11^“, „40^“) atrodo kaip trūkstami straipsniai.
50. **Puslapis atnaujintas (privatus, versija 1797446338-6577):** 488 numeruoti įrašai (lygiai 31 / 107 / 184 / 166), 3 646 kandidatai, 5 719 ištisinio skaitymo pranešimų. Lygius parinko Claude; teisininkas nieko netikrino. Testai: 113 praeina; abu užraktai (v1.1 ir v3.1) sutampa.
    Neatlikta: 587 S3a ir 44 S1 vietos (skaitytos tik įrankio), nuorodos tarp poįstatyminių aktų, Seimo nutarimai puslapyje, teismų sprendimai, KT nutarimų datos ir numeriai.
51. **Antra nepriklausoma visų 908 įstatymų paieška pradėta (2026-12-16, vartotojo sutikimas „run all“).** Priežastis: klaidų kiekviename įstatyme ieškojo tik vienas skaitytojas. `ops/law_again.py` → 1 268 rinkmenos (`E:/ltlaw/readers/laws-again/`): tie patys tekstai, taip pat supjaustyti, ta pati užduotis; apie pirmąją paiešką skaitytojui nepasakyta. Skirtumas nuo pirmosios: 457 rinkmenose (112 įstatymų) nurodymai papildyti taip, kaip vėliau buvo likusiems 796.
    Atsakymai – `out/v12/laws-again/haiku/`, patikra – `python -I ops/readers_check.py laws-again 1 1268`. Nutrūkus darbui: trūkstamas rinkmenas skaityti pagal `out/v12/laws-again/PROMPT.md`.
    Palyginimas (`ops/law_reports.py`): pranešimas laikomas jau žinomu tik tada, kai sutampa ir žodžiai, ir vieta, ir problema; visi kiti – nauji ir skaitomi antrą kartą. Iš to, kiek klaidų rado abi paieškos, bus įvertinta, kiek jų dar galėjo likti.
52. **Puslapyje – visi tekstai su pažymėta klaida (vartotojo pastaba: iš trumpų citatų neaišku, kame klaida).** `ops/fulltext.py`: prie numeruoto įrašo rodomas visas straipsnis (klaida geltonai), šalia – vieta, su kuria nesutampa arba į kurią rodoma (mėlynai), o jei tekstas panaikintas ar perkeltas ir senesnė redakcija saugoma – kas ten buvo anksčiau ir kur tas tekstas dabar.
    487 iš 488 įrašų turi visą tekstą; vienas (Politinių organizacijų įst., priimtas tekstas) – tik citatą. Ilgų sąrašų (įrankio, skaitytojų pranešimų ir poįstatyminių aktų kandidatų) tekstai laikomi atskirai (`docs/tekstai/`, įkeliami atvėrus įrašą); kandidatų aktų tekstus surenka `ops/cand_texts.py`. Sąrašuose rašoma „Vieta, kur įtariama klaida“, nes jų niekas nepatvirtino.
53. **Antra paieška baigta: visos 1 268 rinkmenos perskaitytos (908 įstatymai).** Pranešimų 5 810: 3 058 kartoja žinomus (2 735 skirtingi žinomi pranešimai rasti ir antrą kartą), 2 662 nauji (tikrumas: high 157, medium 550, low 1 955). Kiekvieną naują antras Haiku skaito su visu straipsniu ir straipsniais, į kuriuos rodoma (428 rinkmenos, `out/v12/law-second/COORD.md`).
    Patikra: iš 357 jau patvirtintų radinių, kilusių iš pirmosios paieškos, antroji savarankiškai rado 273 (76 %), su persidengiančiais žodžiais – 280 (78 %); mažiausiai – tarp prieštaravimų (64 %). Tas pats modelis abiem kartais, todėl paieškos nėra visiškai nepriklausomos ir tikroji praleistų klaidų dalis gali būti didesnė, nei rodytų šie skaičiai.
54. **Antrosios paieškos nauji pranešimai perskaityti antrą kartą ir patikrinti tekste (2026-12-16–17).** Visus 2 662 naujus pranešimus antras Haiku perskaitė su visu straipsniu ir straipsniais, į kuriuos rodoma. Stipriausius Claude patikrino įstatymo tekste. Patvirtinta 110 naujų numeruotų radinių: lygiai 2 / 3 / 4 – 15 / 53 / 42; tipai PR 42, ND 33, TX 15, SV 10, K 4, NG 3, SK 1, G1 1, E2 1. Failas `ops/again_confirmed.py`, sujungtas į `ops/whole_law_findings.py`: dabar 483 įrašai iš ištisinio skaitymo ir registro pastabų (buvo 373), visų citatos programa rastos tekste, visos „kitos vietos“ randamos.
    Kiti pažiūrėti pranešimai liko sąrašuose su priežastimi: tikėtina klaida 89, abejotina 98, ne klaida 224. Ten, kur sprendimas paimtas iš 2026-12-16 užrašų ir šįkart tekstas nepertikrintas, tai parašyta prie priežasties. Visi kiti nauji pranešimai liko sąrašuose su antrojo skaitytojo nuomone. Niekas neištrinta.
    Prieš rašant kiekvienas planuotas patvirtinimas perskaitytas tekste dar kartą. Žemės įstatymo 39 str. 5 d. (kaimo plėtros projektus tvirtina meras) ir 32 str. 3 d. 7 p. (tvirtina Nacionalinė žemės tarnyba) – patvirtintas prieštaravimas. Pirkimų (vandentvarkos ir kt.) įstatymo 72 str.: ne tik 87 str., bet ir to paties straipsnio 5 dalis rodo į 3 dalį, nors susiderinimas aprašytas 4 dalyje – tikėtina, kad dalys pernumeruotos.
55. **Sprendimai, pakeisti perskaičius tekstą.**
    – Planuota patvirtinti, bet ne klaida: PA sveikatos priežiūros įst. 6 str. 2 d. ir 11 str. 2 d. (49e77d91ae45, f0b9bc2f8612). Sakinys ilgas, bet taisyklingas: „pateikimo … dienos“ užbaigia žodžius „kitą dieną nuo deklaracijos“.
    – Planuota patvirtinti, palikta „tikėtina“: Žemės ūkio paskirties žemės įsigijimo įst. 8 str. 4 d. (812a7cbd50cd) – žodis „ir“ 3 dalyje gali reikšti, kad prašymas siunčiamas ir juridiniam asmeniui; Geležinkelių transporto kodekso 10^1 str. 7 d. 8 p. „dėl nestaigaus ir tikėto įvykio“ (ebd1f82ecca9) – sakinį galima suprasti ir pažodžiui, o palyginti nėra su kuo (kituose įstatymuose šios formuluotės nėra).
    – Planuota patvirtinti, palikta „abejotina“: TPSVPĮ 24 str. 8 d. (2a11c2b1d2a1) – į ribas „1–4 punktai“ patenka panaikintas punktas, tai įprasta.
    – Iš radinių į „abejotiną“: Šaulių sąjungos įst. 41 str. 1 d. (1fdc14d11f5f) – 9 str. 1 d. 7 p. kalba apie objektų saugojimą, nuoroda gali būti teisinga. Iš „tikėtinos“ į „ne klaida“: AIEĮ pastaba (f38db49d5adf) – dvi datos yra keičiančiojo įstatymo priėmimo ir įsigaliojimo dienos.
    – „#REF!“ 2004 m. PSDF biudžete (e7ee143ad22d) – tas pats, kas jau buvęs radinys; sujungta. Pensijų įst. 47 str. 5 d. citatoje skaitytojas parašė „dalyvusiems“ vietoj „dalyvavusiems“ – citata pataisyta pagal tekstą.
    – Lygis sumažintas iki 4: Pensijų įst. 49 str. 3 d. 3 p. („po 1994“ ir „nuo 1994“) ir Kooperatinių bendrovių įst. 16^1 str. 4 ir 8 d. – poveikis mažas.
    – Antrą kartą peržiūrėjus savo paties darbą (2026-12-17, po koordinatoriaus patikros), atšaukti dar keturi tą dieną patvirtinti radiniai: TPSVPĮ 24 str. 5 d. (967808d454a4) – ne klaida: 2 dalyje veiksmai yra (pranešti apie patikrinimą, pridėti nurodymą pateikti dokumentus ir įleisti), klaidą „rodė“ sutrumpintas 2 dalies tekstas; Radiacinės saugos įst. 15 str. 2 d. (f616e83b4336) – abejotina: „ne trumpiau kaip 5 darbo dienoms“ parašyta dviejose vietose, gali būti sąmoninga; Žemės ūkio bendrovių įst. 9 str. 3 d. (8887e55a4769) – tikėtina: „antrajam pakartotiniam“ galima suprasti kaip „antrajam, t. y. pakartotiniam“; Geriamojo vandens įst. 33 str. 8 d. 3 p. (5f5736253fe9) – abejotina: 32 str. 2 d. nurodo vadovautis 1 dalimi, kur investicijų grąža yra. Kitos šią dieną patvirtintos ND nuorodos perskaitytos dar kartą su klausimu, ar nurodytoje vietoje tikrai nėra to, ko reikia sakiniui; jos paliktos (AIEĮ 38 str. 7 d. 3 p. – skaičiavimo tvarka minima 5 dalyje, ne 6).
    – Iš 29 teksto ir sąvokų pranešimų, kuriuos 2026-12-16 užrašai siūlė „pažiūrėti“, nepatvirtintas nė vienas: 18 – ne klaida (dažniausiai skaitytojas neteisingai išnarstė ilgą sakinį, pvz., „šaukiami … atitinkantys aktyviojo rezervo kariai“; kartą – tikras įstatymo pavadinimas), 4 – tikėtina, 7 – abejotina. 69 pranešimai apie pasibaigusius pereinamuosius terminus ir 5 registro duomenų likučiai (puslapių numeriai, žymės) – ne klaida.
56. **Abiejų paieškų sutapimas ir kiek klaidų galėjo likti.** Radinys laikomas rastu abiejų paieškų, kai antroji pasakė tą patį apie tuos pačius žodžius toje pačioje vietoje (`ops/law_reports.py`, laukas „again“) arba kai kitos paieškos pranešimas sujungtas su juo kaip dublikatas. Puslapyje tokie 279 radiniai turi žymą „rado abi paieškos“ (sąrašas – `out/v12/both-searches.json`).
    Skaičiuoti tik Claude patvirtinti skaitytojų radiniai (467; dar 16 – iš registro pastabų ar įrankio). Pirmoji paieška rado 357, antroji – 389, abi – 279. Pagal pagavimo ir pakartotinio pagavimo įvertį (Chapman) tokių klaidų iš viso apie 498 (±14, 95 %), tad abi paieškos kartu galėjo praleisti apie 31. Prieštaravimų (PR): 89 / 100 / 58 → apie 153 (±15), praleista apie 22. Kitų tipų: 268 / 289 / 221 → apie 350 (±9), praleista apie 14.
    Prielaidos: paieškos nepriklausomos, ir kiekvienos klaidos tikimybė būti rastai vienoda; patvirtinimas po pranešimo vienodas abiem paieškoms. Ribos: abu kartus skaitė tas pats modelis, ta pati užduotis ir tie patys teksto gabalai, todėl lengvas klaidas randa abi, o sunkias abi praleidžia – įvertis greičiausiai per mažas, tai apatinė riba. Sutapimas nustatomas automatiškai, griežtai; nepastebėtas sutapimas įvertį didintų. Neįskaičiuotos „tikėtinos“ ir neperžiūrėtos vietos, o pirmosios ir antrosios paieškos pranešimai tikrinti ne visai vienodai. Įvertis kalba tik apie tokias klaidas, kokias šie skaitytojai apskritai pastebi; klaidų, kurioms reikia kitų įstatymų ar istorijos, jis nerodo. Puslapyje įverčio nėra.
57. **Puslapis perdarytas ir įkeltas į privatų puslapį „Radiniai pagal poveikį“ (versija 1797493562-e20c, matomas tik savininkui): 143 failai, 61 052 194 baitai, kaip ir vietoje.** 598 numeruoti įrašai (lygiai 31 / 122 / 237 / 208), 3 646 kandidatai, 8 381 ištisinio skaitymo pranešimas. Visi numeruoti įrašai, išskyrus vieną (Politinių organizacijų įst., priimtas tekstas, 38 str. 3 d. – tik citata), rodo visą straipsnį su pažymėta klaida; ilgų sąrašų tekstai – `docs/tekstai/` (141 rinkmena). Įžangoje paaiškinta žyma „rado abi paieškos“. AI skaitytojų pastabose kortelių žymės (dvigubi laužtiniai skliaustai) nebespausdinamos.
58. **Kas ką sprendė.** Visus šio etapo sprendimus (klaida, tikėtina, abejotina, ne klaida) ir poveikio lygius parinko Claude, perskaitęs tekstą arba pagal savo 2026-12-16 užrašus. Nė vieno jų dar netikrino teisininkas.

59. **2026-12-17: 200 nepatikrintų pranešimų patikrino Opus.** 38 pranešimuose tikros klaidos (39 įrašai), apie 140 – ne klaidos, kiti tikėtini arba abejotini (`out/v12/deep/result-1-*.json`). Haiku su tais pačiais 200: išlaikė 36 iš 38 tikrų klaidų, bet ir 83 netikras.
60. **Haiku įvertino 2 882 nepatikrintų pranešimų poveikį** (`out/v12/impact/ranking.json`): 24 didžiausio, 676 didelio, 990 vidutinio, 1 192 mažo. Didelio ar didžiausio poveikio ir neatmesti – 675; iš jų 88 Haiku bent kartą pavadino klaida, 280 – tikėtina, 307 – abejotina. Bandymas su 100 žinomų klaidų: 37 iš 40 rimtų atpažintos.
61. **Į puslapį įkelti 124 nauji įrašai (N1–N124)** (`out/v12/impact/new-entries.json`): 44 patikrinti tekste (39 – Opus, 5 – Claude), 80 nepatikrintų – savininko sprendimu, be Opus patikros, kad peržiūrėtų kolega. Iš 88 atmesti 3: a2b3d5dd603f (klaidingai suprastas sakinys), 8998f842f092 ir b57730fc3eda (spragos tarp procentų, kurių negali būti). Aiškinimus 87 įrašams rašė Haiku, 2 iš jų perrašė Claude.
62. **Puslapio taisymai:** nesama cituojama vieta parodoma (41 įrašas), nenumeruotos pastraipos sunumeruotos (28), aiškinime minimos dalys pažymėtos (74), 1 įrašas padalytas į 1a ir 1b, pridėtas filtras „Tik nauji“ / „Nauji nepatikrinti“. Versija 1797505091-d56a, 142 failai, 62 MB.
63. **Rasta klaida senuose įrašuose:** Nr. 21 (Pensijų kaupimo įst. 4 str. 8 d.) neteisingas: 5 punktas su svarbiomis priežastimis jau įrašytas. Dar neišimtas. Laukia ir Opus patikros, ar įstatymai galioja, rezultatai (`out/v12/in-force-check.md`): 5 įrašai iš pakeistų įstatymų (63, 239, 439–441) ir 49 iš pasibaigusių biudžetų ar vienkartinių aktų.
64. **Išimti 6 radiniai (21, 63, 239, 439–441)**, patikrinus tekste; priežastys surašytos puslapio gale, kitų numeriai nepakeisti (sąrašas `OFF` faile `ops/make_radiniai.py`). Liko 717 radinių. Pridėtas filtras „Kiti nepatikrinti“ (12 914 senesnių įrašų, kurie gali būti klaidos; greičiausiai ne klaidos į jį neįtrauktos). Versija 1797506072-855c.
65. **Haiku poveikio vertinimas parodytas senesniuose sąrašuose:** 2 794 pranešimai surikiuoti nuo didžiausio poveikio (17 didžiausio, 595 didelio, 990 vidutinio, 1 192 mažo); vertinimo niekas netikrino. Opus 2026-12-17 atmesti 141 pranešimas ir 3 Claude atmesti perkelti prie „Greičiausiai ne klaidos“ su priežastimis, 13 tikėtinų ir 10 abejotinų pažymėti. Filtre „Kiti nepatikrinti“ liko 12 771. Versija 1797519234-8996.
66. **CPK 108–109 klaida patikslinta (N2, f2650063ecf4).** 2023-12-12 įstatymas Nr. XIV-2317 (TAR 2023-25069) 2 straipsniu pakeitė CPK **108** str. 1 dalį („... ir asmenims su negalia“). Oficialioje suvestinėje redakcijoje e-tar šis tekstas įrašytas į **109** str. 1 dalį vietoj jos taisyklės, o 108 str. 1 dalis liko sena („neįgaliesiems“). Taigi klaida suvestinėje redakcijoje, ne Seimo priimtame įstatyme. Tekstas parsiųstas iš e-tar (2 užklausos) į `E:/ltlaw/check-cpk/XIV-2317.html`. Radinio N2 aprašymą puslapyje reikia pataisyti.
67. **Viešas sąrašas perdarytas: viena žyma ir viena rūšis kiekvienam įrašui.** `ops/make_radiniai.py` dabar rašo į `out/site/radiniai-full.html` ir `.json`, o `ops/build_findings.py` iš jų sudaro `docs/radiniai.html` ir `docs/radiniai/*.json`. Sprendimai nekeisti: 613 patikrinta, 6 543 tikėtina klaida, 6 332 reikia pažiūrėti, 3 240 atmesta. Palyginta su senu puslapiu: 16 728 įrašai, visos citatos ir nuorodos išliko.
