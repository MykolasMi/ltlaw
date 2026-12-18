# Protokolas, 3 versija: pataisytos taisyklės ir rūšiavimas

**Versija 3.1, užšaldyta 2026-12-16 (`FREEZE-3.json`), prieš atveriant rezervą; pakeista tik tai, kas pažymėta „3.1“. Versija 3.0 – `frozen/rules-v1.1-and-v3.0.zip`.**
**Teisininko nepatvirtinta: nė vienas skaičius nėra teisinė išvada.**
Ji papildo [PROTOCOL.md](PROTOCOL.md) (įstatymai) ir [PROTOCOL-2.md](PROTOCOL-2.md) (poįstatyminiai aktai): kas čia neparašyta, lieka kaip ten.
Ankstesnės užšaldytos versijos (v1.0-R1, v2.0) ištisos guli `frozen/rules-v1.0-R1-and-v2.0.zip`; jų skaičiai nekeičiami.
Kodėl taisoma – [docs/LOG.md](docs/LOG.md) 3.35–3.38. Po užšaldymo šis failas nekeičiamas.

## 1. Pagrindinė taisyklė

**Nė viena vieta netrinama.** Kiekviena gauna grupę ir priežastį žodžiais. Abejonė visada reiškia peržiūrą, o ne atmetimą.

| Grupė | Kas tai |
|---|---|
| `radinys` | rūšis, kurią skaitytojai patvirtino; rodoma pirma |
| `perziureti` | gali būti klaida, turi pažiūrėti žmogus (numatytoji grupė) |
| `silpna` | gali būti klaida, bet šios rūšies skaitytojai beveik nepatvirtino; žiūrima paskutinė |
| `teisininkui` | viską lemia vienas teisės klausimas: ar vėliau dingęs akto pagrindas yra trūkumas (S1 ir V4 – ta pati taisyklė) |
| `tiketina_ne` | greičiausiai ne klaida – visada su priežastimi; lieka sąraše |

Programa `ops/triage.py` sustoja, jei bent viena ankstesnio paleidimo vieta naujame sąraše nerandama.

## 2. Kas pataisyta skaityme

1. Punktas, registro puslapyje įdėtas į ankstesnio punkto bloką (Azartinių lošimų įst. 6 str. 1 d. 3^2 p.), priskiriamas daliai. Sąrašas, punkte prasidedantis nuo 1, lieka to punkto.
2. Taškas prieš punkto numerį („.4)“) netrukdo jo perskaityti.
3. Kelios to paties straipsnio redakcijos viename puslapyje (ANK 256 str.): „šio straipsnio“ ieškoma toje redakcijoje, kurioje stovi sakinys.
4. „27 straipsnio 1 dalyje, išskyrus šios dalies 6 punktą“: jei cituojančioje dalyje punkto nėra, o ką tik paminėtoje yra, reiškia ją. Jei nėra nė vienoje, vieta lieka kandidatu.
5. Sąvoka (S4a): ieškoma tikrojo termino, ne pagalbinių žodžių, ir visame įstatyme (antraštėse, „laikoma“, „yra“), ne vien sąvokų straipsnyje. Radus kitur, vieta nežymima klaida, bet nurodoma, kur.
6. Straipsnis, kurio pirma dalis nenumeruota: tokios vietos eina į `perziureti`.
7. (3.1) Po sujungimo `ops/recheck.py` antrą kartą žiūri į tą pačią įstatymo redakciją (V2, V3 – priėmimo dienos, kitoms – šiandienos). Nuostata laikoma esančia, kai dalis atspausdinta eilutės viduje (`inline`),
   kai cituojama 1 dalis, o pirma pastraipa nenumeruota (`first`), arba kai visos dalys nenumeruotos ir cituojamas punktas stovi atitinkamoje pastraipoje (`unnumbered`). „Neteko galios“ reiškia, kad nuostatos nėra.
   Tokia vieta gauna rūšį Xo („X provision found on second look“) ir lieka `perziureti`. Klaidą rado skaitytojas, perskaitęs visą straipsnį; dev ir test1 pažymėta 61 vieta (dev 34, test1 27).
8. (3.1) Aktai, kuriuos taisyklės atideda kaip greičiausiai ne klaidas, ne tik suskaičiuojami, bet ir visi išvardijami su priežastimi (`set_aside.json`).

## 3. Rūšiavimas

**Įstatymai.** A1, A2, C1, C2: baigiamoji, pereinamoji, keičianti nuostata arba sakinys vien apie praėjusius metus – `tiketina_ne`; tvirta – `radinys`; kita – `perziureti`.
B, B2, D: pereinamosiose ir baigiamosiose nuostatose – `tiketina_ne`, kitur – `perziureti`. S1 – `teisininkui`. S2, S4b, S3a, G1 – `perziureti`. S4a – `perziureti` arba, jei sąvoka apibrėžta kitur, `tiketina_ne`.
S5, S6a, S6b, G2, E1, E2 ir terminai be pareigos (T1i) – `silpna`. Papildomos patikros (K1–K4, T1, E1x, E2x) – `perziureti`.
Skaitytojų atsakymai apie pačią vietą yra viršesni: abu „taip“ – `radinys`, abu „ne“ – `tiketina_ne`, nesutaria – ne žemiau nei `perziureti`.

**Poįstatyminiai aktai.** `radinys`: V1, V2, V3 ir L-m (prižiūrimos taisyklės, aprašai, nuostatai, kurių tekste – nebegaliojantis įstatymas).
`perziureti`: V1b (nekeistos taisyklės), V1bo (kiti nekeisti aktai), L-mo, Xo, taip pat L-1 ir P, kai akto pavadinimas rodo taisykles.
`silpna`: Xn, kiti L-1 ir P. `tiketina_ne`: A, H, nuoroda kito akto pavadinime „Dėl …“ (T), L-1 ir P, kai iš pavadinimo matyti vienkartinis aktas. `teisininkui`: V4, V4b ir pasenę pagrindai.

## 4. Bandymas rezerve

Rezervas (SHA-256(dokumento id) mod 4 = 3) iki užšaldymo neskaitytas. **Vienas** paleidimas:
`vertical_run.py run <kopija> <rezultatai> --part test2`, tada `merge`, (3.1) `recheck.py`, `vertical_report.py`, `triage.py acts`, `vertical_sample.py`. Paleidimas pats tikrina `FREEZE-3.json`.
Prieš tai ta pačia užšaldyta versija perskaitomos jau matytos dalys (dev, test1). Jei ten randama klaida, versija taisoma ir užšaldoma iš naujo **prieš** atveriant rezervą.

Tikimasi (aktais) – trečdalis dev ir test1 sumos; riba ± 3 × √(1,5 × tikėtinas):

| Rūšis | dev | test1 | tikimasi | riba |
|---|---|---|---|---|
| V1 | 212 | 80 | 97 | 61–134 |
| V1b | 265 | 138 | 134 | 92–177 |
| V1bo | 379 | 200 | 193 | 142–244 |
| V2 | 241 | 130 | 124 | 83–165 |
| V3 | 305 | 155 | 153 | 108–199 |
| L-m | 60 | 26 | 29 | 9–48 |
| V4 (statistika) | 19 636 | 9 793 | 9 810 | 9 446–10 174 |

(3.1) Dev ir test1 skaičiai – tikri v3 paleidimo skaičiai; ankstesnė lentelė buvo įvertis iš senojo paleidimo.

## 5. Imtis

Ta pati iš anksto nustatyta tvarka (sėkla „20261215“). Pagrindiniai sluoksniai V1, V1b, V2, V3, L-m – po 15 kortelių; kontroliniai V1bo, L-mo, L-1, P, T, V4, A, H, Xn, Xo – po 5:
iš viso iki 125. Kontroliniai matuoja, ar atidėjimo taisyklės nepaslepia tikrų klaidų. Skaito du Claude modeliai (Haiku, Sonnet), vienas kito nematydami; tai ne nepriklausomas patvirtinimas.
Skelbiama: abu „taip“, abu „ne“, kita, 95 % Wilsono intervalas, kapa. Kortelėse ilgesnės ištraukos, o prie nebegaliojančio įstatymo – registro įrašas.
(3.1) Skaitoma su kontekstu (`ops/act_context.py`): visas aktas arba ±3 500 ženklų apie nuorodą, visas cituojamas straipsnis kiekvienoje svarbioje redakcijoje. V2 ir V3 klaida buvo jau pasirašant, todėl vienkartinis aktas jos nepanaikina.
Sonnet skaito tik projekto vadovui sutikus; be jo skelbiamas vieno skaitytojo (Haiku) rezultatas ir tai pasakoma. Skaitytojo „ne“ vietos iš sąrašo nepašalina.

## 6. Ribos

Viskas, kas PROTOCOL.md ir PROTOCOL-2.md 10 skyriuje. Papildomai: rūšiavimo taisyklės sukurtos iš mažų imčių (po 3–20 kortelių rūšiai);
ant tų pačių 461 įstatymų kortelių, kurias skaitė abu modeliai, vien taisyklės į `tiketina_ne` nukėlė 70: abu „taip“ – 0, vienas „taip“ – 2 (grąžintos į peržiūrą); tai ne nepriklausomas matavimas;
įstatymams rezervo nėra (visi 908 jau perskaityti), todėl įstatymų rūšiavimas nepriklausomoje dalyje neišbandytas.
