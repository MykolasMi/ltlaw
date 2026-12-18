# Protokolas, 2 dalis: poįstatyminių aktų nuorodos į įstatymus

**Versija 2.0, užšaldyta 2026-12-15 (`FREEZE-2.json`). Teisininko nepatvirtinta: nė vienas šios dalies skaičius nėra teisinė išvada.**
Pirma dalis ([PROTOCOL.md](PROTOCOL.md), v1.0-R1) – nuorodos pačiuose įstatymuose; ji nekeičiama ir čia nekartojama.
Ši dalis parašyta pažiūrėjus tik į derinimo pusę (84 533 aktai). Kaip prie jos prieita – [docs/LOG.md](docs/LOG.md) 3.25–3.33.
Žurnale ši dalis iki užšaldymo vadinta „protokolu v0.2“.
Po užšaldymo šis failas nekeičiamas; nukrypimai rašomi tik į žurnalą.

## 1. Klausimas ir ko neteigiame

**Klausimas.** Kiek galiojančių poįstatyminių aktų (Vyriausybės nutarimų, ministrų įsakymų, kitų valstybės institucijų ir savivaldybių aktų)
nurodo įstatymo straipsnį, dalį ar punktą, kurio įstatyme nėra, arba įstatymą, kuris nebegalioja, – ir ar tos nuostatos nebuvo jau tą dieną,
kai aktas priimtas, ar ji dingo vėliau?

**Neteigiame**, kad toks aktas negalioja, yra neteisėtas ar kad jo negalima taikyti. Vertinama tik teisės technika (PROTOCOL.md 10 skyrius).
Neteigiame ir to, kad pažymėta vieta tikrai yra klaida: tai **įrankio kandidatai**, kol jų neperskaitė nepriklausomas skaitytojas (8 skyrius).

## 2. Sąvokos

- **Vieta** – vienas įstatymo vieneto ar įstatymo paminėjimas viename akto sakinyje. Skaičiuojama ir **vietomis**, ir **aktais** (aktas su bent viena vieta);
  pagrindinis matas – aktai, nes vienas aktas gali duoti šimtus vietų.
- **Akto tekstas** – suvestinė redakcija be pabaigos datos, jei tokia su tekstu yra registro kopijoje (naujausia pagal įsigaliojimo datą); kitaip – pirmasis registro įrašo tekstas.
- **Prižiūrimas aktas** – turi bent dvi suvestines redakcijas. Aktas su mažiau nei dviem redakcijomis vadinamas **nekeistu**.
- **Pagrindas** – pastraipa iki sprendžiamojo žodžio („nutaria“, „įsakau“, „nusprendžia“; ieškoma pirmuose 6 000 ženklų) arba pirmuose 6 000 ženklų
  prasidedanti „Vadovaudam…“, „Įgyvendindam…“, „Atsižvelgdam…“, „Remdam…“, „Vykdydam…“, „Pagal Lietuvos…“. **Pagrindas tekste** – pastraipa, kurios pradžioje
  „parengta vadovaujantis / pagal / įgyvendinant“ arba kuri prasideda „Vadovaujantis“. Visa kita – **tekstas**. Riba apytikslė (10 skyrius).
- **Dabar** – registro kopijos diena, 2026-12-15.
- **Silpnas įstatymas** – įstatymas, kuriame plokščio teksto skaitytuvas bent vienoje vietoje nesutapo su pirmos dalies medžiu
  (`out/register-01/flatlaw_validation.json`). Vietos tokiuose įstatymuose skirstomos taip pat, bet skaičiuojamos ir atskirai.

## 3. Šaltinis ir aibė

**Šaltinis** – Teisės aktų registro atvirų duomenų kopija, parsiųsta 2026-12-15 (`E:\ltlaw\register-2026-12-15`; aktų ir redakcijų rodyklė `index.sqlite`,
įstatymų nuostatų rodyklė per visas redakcijas `laws.sqlite`). Įstatymų pusė – 1 336 įstatymų pavadinimai iš pirmos dalies (`data/titles.csv`) ir jų 14 205 tekstai.

**Aibė** – registro įrašai, kurie: galioja; pagal pavadinimą nėra keitimo aktai; priklauso grupei „valstybės institucijų ir įstaigų teisės aktai“ arba
„savivaldybių teisės aktai“; nėra įstatymo lygio (įstatymas, kodeksas, statutas, Konstitucija, konstitucinis įstatymas); **priėmė ne Seimas**
(Seimo nutarimai – ne poįstatyminė teisėkūra; sesijų darbų programos vardija įstatymų projektus, ir tai ne nuorodos).

**Dalys** pagal SHA-256(dokumento id):

| Dalis | Taisyklė | Aktų | Kam |
|---|---|---|---|
| derinimo | liekana dalijant iš 2 lygi 0 | 82 751 (su Seimu 84 533) | taisyklėms kurti; perskaityta |
| bandymo 1 | liekana dalijant iš 4 lygi 1 | 41 231 (iš jų prižiūrimų 7 420) | **vienas šio protokolo paleidimas** |
| bandymo 2 | liekana dalijant iš 4 lygi 3 | neskaičiuota | rezervas vėlesnei versijai; šiuo protokolu neskaitoma |

Rezervas paliekamas todėl, kad taisyklės dar keisis (teisininko pastabos, naujos klasės – nuorodos į Vyriausybės nutarimus, teismų praktika),
o kiekvienai naujai versijai reikia aktų, į kuriuos niekas nežiūrėjo. `ops/vertical_run.py` rezervo neskaito.

## 4. Kaip tikrinama

1. Akto tekstas skaidomas pastraipomis; imamos bent 25 ženklų pastraipos, kuriose minimas įstatymas, kodeksas, statutas ar Konstitucija.
2. Nuorodas ištraukia ir tikrina **pirmos dalies užšaldytas įrankis** (`ltlaw.refs.extract`, `ltlaw.check.check_ref`), nekeistas; imamos tik nuorodos,
   kuriose įstatymas pavadintas. Įrankio atsakymas vietai: nuostatos nėra, neteko galios, skirsnis neteko galios, įstatymas nebegalioja, įstatymas-pirmtakas
   (tokiu pavadinimu dabar vadinamas įstatymas priimtas vėliau nei aktas).
3. **Atmetimas.** Jei įrankis sako „nėra“ ar „neteko galios“, o plokščiame dabartiniame įstatymo tekste nuostata yra, vieta atmetama (pamestas viršutinis
   indeksas ar skaitymo skirtumas) ir tik suskaičiuojama (`dropped.jsonl`).
4. **Laiko ašis.** Likusioms vietoms pagal nuostatų rodyklę nustatoma, ar nuostata buvo įstatymo redakcijoje, galiojusioje akto priėmimo dieną:
   buvo tą dieną; buvo tik anksčiau; buvo tik vėliau; anksčiau ir vėliau, bet ne tą dieną; nebuvo jokioje redakcijoje; tai dienai teksto nėra.
   Registro „pirminis“ įstatymo tekstas, kuriame yra pakeitimų pastabos („Straipsnio pakeitimai:“, „Neteko galios nuo…“), yra ne priimtas tekstas,
   o vėlesnė suvestinė (taip yra 512 iš 1 336 įstatymų); jis nelaikomas priėmimo dienos tekstu.
5. Užuominos: **supainiotas vienetas** (nurodyta dalis, o straipsnis turi tik punktus ir toks punktas yra); **nenumeruotos dalys** (senas įstatymas, kuriame dalys – pastraipos).
6. Kiekviena vieta gauna rūšį pagal 5 skyrių (`ops/vertical_report.py`, funkcija `vtype`).

## 5. Rūšys

Taisyklės taikomos **šia tvarka**; vieta gauna pirmą tinkančią rūšį.

| Nr. | Rūšis | Sąlyga | Kas tai |
|---|---|---|---|
| 1 | **A** | tarp cituoto vieneto ir žodžių „pakeitimo / papildymo / pripažinimo netekusiu galios“ stovi tik kiti vienetai, o po jų – „įstatymas“ ar „projektas“ | keičiančio įstatymo ar projekto pavadinimas, ne nuoroda |
| 2 | **H** | (ne nebegaliojantis įstatymas ir ne pirmtakas) 260 ženklų iki nuorodos ar 160 po jos yra „redakcija, galiojusi iki…“, „galiojusi…“, „iki … m. redakcija“, „(… m. redakcija)“ | aktas pats sako, kad turi omenyje ankstesnę redakciją |
| 3 | **X – dabartinė akto redakcija neperskaityta** | aktas turi suvestinių redakcijų, bet nė vienos be pabaigos datos su tekstu | perskaitytas pirmasis registro įrašas; apie dabartinį tekstą nieko teigti negalima |
| 4 | **L** | įstatymas nebegalioja | nuoroda į nebegaliojantį įstatymą |
| 5 | **X – galbūt naujesnis įstatymas** | pirmtakas, bet perskaityta suvestinė redakcija įsigaliojo ne anksčiau, nei priimtas naujasis įstatymas | vieta galėjo būti įrašyta vėliau ir reikšti naująjį įstatymą |
| 6 | **P** | pirmtakas (kiti atvejai) | akto tekstas senesnis už įstatymą, kuris dabar turi tą pavadinimą |
| 7 | **V3** | užuomina „supainiotas vienetas“ | nurodyta dalis vietoj punkto |
| 8 | **X – kitos skaitymo ribos** | nenumeruotos dalys; priėmimo dienos redakcija perskaityta nepatikimai; tai dienai nėra teksto; nuostata nerasta jokioje redakcijoje (atskirai – kai įstatymo redakcijų istorija baigiasi anksčiau nei akto priėmimo metai) | ant laiko ašies pastatyti nepavyko |
| 9 | **V2** | nuostata buvo tik anksčiau nei akto priėmimo diena | aktas priimtas remiantis ar nurodant nuostatą, kurios jau nebuvo |
| 10 | **V1** | vieta tekste, aktas prižiūrimas | gyva nuoroda prižiūrimame akte į nuostatą, kurios įstatyme nebėra |
| 11 | **V1b** | vieta tekste, aktas nekeistas | tas pats nekeistame akte; dalis tokių aktų vienkartiniai ar išsisėmę |
| 12 | **V4** | vieta pagrinde, nuostata priėmimo dieną buvo (arba buvo anksčiau ir vėliau) | pagrindas, pasenęs vėliau – **tik statistika** |
| 13 | **V4b** | vieta pagrinde, nuostata atsirado tik po priėmimo | tik statistika |

Lentelėje „vieta tekste“ – tik tekstas; „vieta pagrinde“ – pagrindas ir pagrindas tekste (2 skyrius).
**L** ir **P** skaičiuojami atskirai pagal vietą: tekste (prižiūrimame akte / nekeistame akte) ir pagrinde. Pagrinde – tik statistika: priėmimo dieną nuoroda buvo teisinga.
A, H ir X – **atidėtos** vietos: į radinius neįeina, bet lieka duomenyse ir skaičiuojamos, nes kiekviena jų gali būti ir tikra klaida.
Šio paleidimo aibėje Seimo aktų nėra, todėl derinimo pusėje naudota rūšis S čia nebepasitaiko.

## 6. Kas skelbiama

Kiekvienai rūšiai – vietos, aktai, iš jų vietos silpname įstatyme; pagal leidėjo lygį (Vyriausybė, ministerijos, Lietuvos bankas, kitos valstybės institucijos,
savivaldybių tarybos, merai, administracijos). **Pagrindiniai skaičiai** (aktais): V1, V1b, V2, V3, L tekste prižiūrimame akte, L tekste nekeistame akte, P tekste.
Papildomai: V1 – kiek aktų keisti jau po nuostatos dingimo, o nuoroda palikta; V2 – laikas nuo nuostatos dingimo iki akto priėmimo;
V4 – tik bendras skaičius ir kada paseno. Visa apskaita (aktų, cituojančių aktų, nuorodų, patikrintų, atmestų) skelbiama kartu.
Skaičiai skelbiami tokie, kokie gauti, su prierašu „įrankio kandidatai“; dalis, kurią patvirtino skaitytojai, – tik perskaičius imtį (8 skyrius).

## 7. Ko tikimės

Dalys atsitiktinės, todėl bandymo 1 dalyje tikimasi maždaug tiek pat, kiek derinimo pusėje, perskaičiavus pagal aktų skaičių (× 0,498).
Riba – tikėtinas skaičius ± 3 × √(1,5 × tikėtinas skaičius). Jei gautas skaičius už ribos, tai aprašoma kaip nesutapimas; taisyklės dėl to nekeičiamos.

| Rūšis (aktais) | Derinimo pusė | Tikimasi bandymo 1 dalyje | Riba |
|---|---|---|---|
| V1 | 228 | 114 | 74–153 |
| V1b | 651 | 324 | 258–391 |
| V2 | 258 | 129 | 87–170 |
| V3 | 330 | 164 | 117–212 |
| L tekste, prižiūrimas aktas | 72 | 36 | 14–58 |
| L tekste, nekeistas aktas | 486 | 242 | 185–299 |
| P tekste | 126 | 63 | 34–92 |
| V4 (statistika) | 19 637 | 9 784 | 9 421–10 148 |

Derinimo pusės skaičiai gauti tuo pačiu įrankiu ir tomis pačiomis taisyklėmis (`out/register-01/vertical-dev-01/summary.txt`), bet taisyklės kurtos žiūrint į ją pačią,
todėl ji – tik spėjimas, ne rezultatas.

## 8. Tikrinimas

**Imtis** sudaroma `ops/vertical_sample.py` tvarka, kuri nustatyta iki paleidimo ir nepriklauso nuo rezultatų. Sluoksniai: pagrindiniai V1, V1b, V2, V3,
L-m (L tekste, prižiūrimas aktas), L-1 (L tekste, nekeistas aktas), P (tekste); kontroliniai V4, A, H, Xn (galbūt naujesnis įstatymas), Xo (kiti X).
Sluoksnyje aktai rikiuojami pagal SHA-256(„20261215|sluoksnis|dokumento id“); iš akto imama viena vieta – su mažiausiu SHA-256(„20261215|vietos id“).
Skaitytojams duodami pirmi N kiekvieno sluoksnio aktų. N nustatomas prieš skaitant; didinti galima tik imant tolesnius tos pačios tvarkos aktus,
niekada pagal atsakymus. Numatyta: N = 20 pagrindiniams ir 10 kontroliniams sluoksniams (190 kortelių).
Kontroliniai sluoksniai rodo, ką atidėjimo taisyklės išmeta: jei tarp A, H ar X daug tikrų klaidų, tai skelbiama kaip prarasta aprėptis.

**Kortelė:** įrankio teiginys; aktas (leidėjas, data, numeris, pavadinimas, redakcija, e-tar adresas); sakinys iš akto su pažymėta nuoroda; kas tuo adresu stovėjo
įstatyme akto priėmimo dieną, paskutinėje redakcijoje, kurioje nuostata buvo, ir dabar – kiekviena su tos redakcijos e-tar adresu. P kortelėje – kas tuo adresu
stovi įstatyme, kuris dabar turi tą pavadinimą. L kortelėje įstatymo teksto nėra, tik netekimo galios data.

**Du klausimai**, atsakymai `yes` / `no` / `unclear`:
- `fact` – ar įrankio teiginys apie tekstus teisingas (sakinys tikrai nurodo tą įstatymo vietą; jos toje redakcijoje tikrai nėra arba įstatymas tikrai nebegalioja).
- `defect` – ar tai taisytina nuoroda. `yes`: sakinys, skaitomas šiandien (V2 – akto priėmimo dieną), siunčia į vietą, kurios nėra, arba į nebegaliojantį įstatymą
  kaip į galiojantį; V3 – vienetas pavadintas ne tuo vardu; P – naujajame įstatyme tuo adresu yra kas kita arba nieko. `no`: sakinys kalba apie praeitį ar pereinamąjį
  laikotarpį, sąmoningai nurodo ankstesnę redakciją, tai ne nuoroda (pavadinimas, citata), arba aktas vienkartinis ir jau įvykdytas. `unclear`: iš kortelės nematyti.

**Kas skaito.** Du skaitytojai, vienas kito atsakymų nematantys. Nepriklausomu laikomas tik teisininko skaitymas; du Claude modeliai (kaip pirmoje dalyje) –
ne nepriklausomas patvirtinimas, nes tos pačios šeimos modeliai gali klysti vienodai. Skaitytojai paleidžiami tik projekto vadovui patvirtinus kortelių skaičių ir kainą.
Skelbiama kiekvienam sluoksniui: abu „taip“, abu „ne“, kita; dalis su 95 % Wilsono intervalu; sutapimas (Koheno kapa). Kol imtis neperskaityta, tikslumas neskelbiamas.
Derinimo pusėje įrankio autorius pats peržiūrėjo mažas imtis (LOG 3.31); tai ne tikslumo matavimas.

## 9. Užšaldymas ir paleidimas

1. `python -I ops/freeze2.py write <kopija> v2.0` įrašo `FREEZE-2.json`: šio failo, `ops/` skriptų (`flatlaw.py`, `vertical_run.py`, `vertical_report.py`,
   `vertical_sample.py`, `radiniai_vertical.py`, `branches.py`, `freeze2.py`), patikimumo žemėlapio, pirmos dalies `FREEZE.json` ir kopijos failų
   `index.sqlite`, `laws.sqlite` SHA-256. Riba ta pati kaip pirmoje dalyje: užšaldymo datos nepatvirtina išorinis liudytojas.
2. **Vienas** paleidimas: `python -I ops/vertical_run.py run <kopija> <rezultatai> --part test1`, tada `merge <rezultatai>`, `vertical_report.py`, `vertical_sample.py`.
   Paleidimas pats patikrina abu užšaldymus ir nepasileidžia, jei kas nors pakeista. Jis pertraukiamas ir tęsiamas (darbo vienetas – viena kopijos dalis);
   tęsiant taisyklės tos pačios, todėl tai tas pats paleidimas.
3. Po paleidimo taisyklės nekeičiamos. Jei paaiškėja įrankio klaida, ji aprašoma žurnale ir taisoma kitoje versijoje, kuri tikrinama rezervo dalyje;
   šio paleidimo skaičiai skelbiami tokie, kokie gauti.

## 10. Žinomos ribos

1. Tikslumas nematuotas, kol neperskaityta imtis (8 skyrius).
2. Tikrinamos tik nuorodos į 1 336 pavadinimų įstatymus; nuorodos į Vyriausybės nutarimus ir kitus poįstatyminius aktus, ES aktus, teismų sprendimus – ne.
3. Plokščiame registro tekste nėra viršutinių indeksų („36³ straipsnis“ = „363 straipsnis“); abi pusės suplokštinamos vienodai, o abejotinos vietos atmetamos (4.3).
   Todėl dalis tikrų klaidų straipsniuose su indeksais nepamatoma.
4. Pagrindo ir teksto riba apytikslė: derinimo pusės imtyje 1 iš 6 V1b vietų iš tikrųjų buvo pagrindas.
5. Prižiūrimo akto vieta lyginama su įstatymu akto priėmimo dieną, nors pati vieta galėjo būti įrašyta vėliau; todėl V2 prižiūrimuose aktuose mažiau patikima,
   o „pirmtako“ atvejai atidedami (5 rūšis).
6. „Galioja“ registre nereiškia, kad aktas dar taikomas; nekeistų aktų rūšyse (V1b, L-1, P) daug vienkartinių ir išsisėmusių aktų.
7. Registro kopijoje įstatymų redakcijų istorija iki maždaug 2000 m. nepilna; 512 įstatymų neturi priimto teksto (4.4).
8. V3: senuose įstatymuose su nenumeruotomis dalimis „4 dalis“ gali reikšti ketvirtą pastraipą; užuomina pagauna ne visus tokius atvejus.
9. Taisyklės A, H, atidėjimai ir „pirmtako“ pataisa sukurtos pažiūrėjus į derinimo pusės imtis; jų poveikis bandymo dalyje matuojamas kontroliniais sluoksniais.
10. Vienas įvykis (Vietos savivaldos įstatymo nauja redakcija nuo 2023-04-01) duoda didžiąją V4 ir nemažą V2, V3 dalį; skaičiai nuo jo priklauso.

## 11. Klausimai teisininkui

1. Ar pagrindas, kuris priėmimo dieną buvo teisingas, o vėliau paseno (V4), yra trūkumas? Ar keičiant aktą privalu atnaujinti ir jo pagrindą?
2. Ar gyva nuoroda prižiūrimame akte į nebesančią nuostatą (V1) visada taisytina, ar yra atvejų, kai ji paliekama sąmoningai?
3. Kaip vertinti aktą, priimtą remiantis nuostata, kurios tą dieną jau nebuvo (V2): tik technikos klaida ar daugiau?
4. Ar nekeisti, bet galiojantys aktai su pasenusiomis nuorodomis (V1b, L-1, P) apskritai skaičiuotini, ar tik tie, kurie dar taikomi – ir kaip tai atskirti?
5. Ar nuoroda į „dalį“, kai straipsnis turi tik punktus (V3), verta skelbti?

## 12. Pakeitimų istorija

- **v2.0 (2026-12-15, užšaldyta)** – pirma šios dalies versija. Palyginti su derinimo pusės paleidimu (LOG 3.31): aibė be Seimo; bandymo pusė padalyta į dvi dalis,
  antra – rezervas; „dabar“ – kopijos diena; dvi naujos atidėjimo taisyklės (dabartinė akto redakcija neperskaityta; „galbūt naujesnis įstatymas“ taikoma
  kiekvienam aktui, kurio perskaityta suvestinė redakcija ne senesnė už naująjį įstatymą); imtis skaitytojams iš anksto nustatyta tvarka.
