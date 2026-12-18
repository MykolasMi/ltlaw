# ltlaw – klaidos Lietuvos įstatymuose

Patikrinome visus 908 galiojančius Lietuvos įstatymus ir kodeksus ir 164 970 kitų teisės aktų nuorodas į juos.
Radome 13 488 galimas klaidas: nuorodų į panaikintus straipsnius, datų, kurių nėra kalendoriuje, viena kitai
prieštaraujančių taisyklių ir supainiotų žodžių.

- Svetainė: https://mykolasmi.github.io/ltlaw/
- Visos klaidos: https://mykolasmi.github.io/ltlaw/radiniai.html
- Metodika: https://mykolasmi.github.io/ltlaw/metodika.html

## Kiek tai patikima

| Žyma | Kiek | Ką reiškia |
|---|---:|---|
| Patikrinta | 613 | Stipresnis DI modelis sulygino vietą su oficialiu tekstu ir patvirtino klaidą |
| Tikėtina klaida | 6 543 | Dvi patikros sutaria, kad tai klaida, bet su oficialiu tekstu jos dar nelyginome |
| Reikia pažiūrėti | 6 332 | Antra patikra abejojo arba programa negalėjo nustatyti |

Teisininkai sąrašo dar neperžiūrėjo. Dalis tikėtinų klaidų ir daug vietų, kurias reikia pažiūrėti, pasirodys ne klaidos.

## Kaip ieškojome

Galimas klaidas suskirstėme į 24 rūšis. 16 iš jų tikrina programa pagal tikslias taisykles, o kitoms 8 reikia suprasti
sakinio prasmę, todėl jų ieškojo dirbtinis intelektas. Rastas vietas vertinome dar kartą ir 3 240 atmetėme.
Taisyklės surašytos failuose `PROTOCOL*.md`, o kiekvienas žingsnis ir mūsų pačių klaidos – [docs/LOG.md](docs/LOG.md).

## Kaip prisidėti

Radote klaidą, kurios nepastebėjome, arba matote, kad mūsų radinys neteisingas? Atidarykite „Issue“ ir nurodykite
įstatymą, straipsnį ir radinio numerį, jei jis yra.

## In English

ltlaw looks for drafting errors in Lithuanian law: references to repealed articles, impossible dates, contradicting rules
and mixed-up words. It covers all 908 laws in force, plus the references to them in 164,970 other legal acts, and lists
13,488 possible errors. 613 of them were compared with the official text by a stronger AI model. No lawyer has reviewed
the list yet. Code is MIT, data is CC BY 4.0.

## Kas kur yra

| Kelias | Kas tai |
|---|---|
| [PROTOCOL.md](PROTOCOL.md) | Ko ieškome, kaip tai apibrėžta, kaip matuojame, kas laikoma „tvirtu“ radiniu, klausimai teisininkui |
| [docs/LOG.md](docs/LOG.md) | Tyrimo žurnalas: kiekvienas žingsnis, matavimas, rasta klaida įrankyje ir jos taisymas |
| `ltlaw/fetch.py`, `download.py` | Mandagus (1 užklausa/s) oficialių tekstų atsisiuntimas su SHA-256 kiekvienam failui |
| `ltlaw/corpus.py` | Įstatymų sąrašas ir padalijimas į derinimo (`dev`) ir testo (`test`) dalis |
| `ltlaw/parse.py` | Puslapio HTML → straipsniai, dalys, punktai, „neteko galios“ žymos, redaktorių pastabos |
| `ltlaw/refs.py` | Nuorodų gramatika: „šio įstatymo 5 straipsnio 2 dalies 3 punkte“ → struktūra |
| `ltlaw/check.py` | Tikrinimo taisyklės ir radinių klasės |
| `ltlaw/run_check.py` | Vienas paleidimas: radiniai, apskaita, manifestas su kodo ir duomenų maišos kodais |
| `ltlaw/history.py` | Istorijos patikra per ankstesnes ir būsimas oficialias redakcijas |
| `ltlaw/report.py` | Žmogui skaitoma ataskaita (`report.md`) teisininkui |
| `ltlaw/mutate.py` | Sėtų klaidų bandymas: dirbtinai „panaikina“ cituojamą vienetą ir tikrina, ar įrankis pastebi |
| `ltlaw/serious.py` | Gilesnės patikros: B2, S1 (teisinis pagrindas), S2 (perkeltas tekstas), S4 (sąvokos), S5 (institucijos), S6 (nuoroda ratu) |
| `ltlaw/consol.py` | S3: gretimų suvestinių redakcijų palyginimas ir radinio kilmė priimtuose aktuose |
| `ltlaw/cards.py` | Įrodymų kortelės tikrintojams; tekstą iškerpa antrasis, nuo `parse.py` nepriklausomas skaitytuvas |
| `ltlaw/verify.py` | Dviejų tikrintojų atsakymų sujungimas, sutapimo matas, ginčytinos kortelės, galutinė lentelė |
| `ltlaw/review.py` | Vienas puslapis rankinei peržiūrai (`out/<paleidimas>/review.html`): visos kortelės nuo rimčiausio radinio, tikrintojų atsakymai, vieta savo vertinimui |
| `ltlaw/pilot_fetch.py` | Atsisiuntimai po pirmojo: nutarimai, redakcijos rinkiniui arba visam korpusui (1 užklausa per 2 s, sustoja po 5 klaidų iš eilės, galima kartoti) |
| `tests/test_traps.py`, `test_serious.py` | Kiekvieni spąstai, į kuriuos buvo įkliūta, užrakinti testu ant tikro oficialaus puslapio |
| [PROTOCOL-2.md](PROTOCOL-2.md), [PROTOCOL-3.md](PROTOCOL-3.md) | Taisyklės kitų teisės aktų nuorodoms į įstatymus |
| `FREEZE*.json`, `frozen/` | Užrakintų taisyklių SHA-256 ir pačios užrakintos programų versijos |
| `ops/` | Kitų teisės aktų patikra, užduotys DI (`whole_laws.py`), radinių sąrašo ir svetainės sudarymas |
| `docs/` | Svetainė: pradžia, klaidų sąrašas, metodika |
| `data/corpus.csv`, `titles.csv` | 908 tikrinami įstatymai; 1 336 įstatymų lygio aktų pavadinimai nuorodoms atpažinti |
| `ltlaw/store.py` | Kur laikomi atsisiųsti puslapiai: suspausti (`.html.gz`, apie 8 kartus mažiau), aplanke, kurį nurodo `LTLAW_PAGES` arba failas `data/pages.path`; jei nenurodyta – pačiame `data/` |
| `ltlaw/office.py` | Redakcija, kurią registras siūlo tik kaip failą (DOCX arba senasis DOC): paverčiama paprastu puslapiu; kas neperkeliama – suskaičiuojama, o toks failas atmetamas |
| `ltlaw/flatcheck.py` | Antras, nuo blokų medžio nepriklausomas skaitymas: matuoja skaitymą be medžio prieš medį, o tikrinimui pažymi straipsnius, kuriuos abu skaitymai perskaito skirtingai |
| `ltlaw/oldcheck.py` | Tikras senas puslapis be medžio, palygintas su artimiausia vėlesne to paties įstatymo redakcija, kuri medį turi (tik sandara, be radinių) |
| `ltlaw/resume.py` | Ilgų paleidimų tęsimas: kiekvienas baigtas įstatymas įrašomas, nutrauktas paleidimas ta pačia komanda tęsiamas nuo tos vietos |
| `ltlaw/sample.py` | Mėginys tikrintojams: visi tvirti radiniai ir atsitiktinis kandidatų mėginys iš kiekvienos klasės (su įrašytu pradiniu skaičiumi) |
| `ltlaw/freeze.py` | Užšaldymas: `freeze write <vardas>` įrašo protokolo, kodo, testų ir sąrašų SHA-256 į `FREEZE.json`, `freeze check` patikrina, kad niekas nepakeista |
| `data/raw/` | Oficialių puslapių metaduomenys (`.json`: redakcija, SHA-256, laikas). Patys puslapiai – puslapių aplanke, ne git saugykloje |
| `data/editions/` | Ankstesnės ir būsimos redakcijos, kurių prireikė istorijos patikrai |
| `data/secondary.csv`, `data/secondary/` | 585 galiojantys Lietuvos banko nutarimai (pusė derinimui, pusė bandymui) ir jų oficialūs tekstai |
| `data/acts/` | Priimti keičiantys aktai, kurių prireikė kilmės patikrai |
| `data/institutions_activity.csv` | Kiek ir kada teisės aktų priėmė kiekviena institucija (S5 kandidatų sąrašui) |
| `data/exploration/` | Žvalgybos etapo (prieš protokolą) įvestys – kad būtų matyti, kas jau buvo matyta |
| `out/<paleidimas>/` | `findings.jsonl`, `metrics.json`, `manifest.json`, `history.jsonl`, `report.md` |

## Kaip pakartoti

Reikia Python 3.11, `lxml`, `pytest`. Visos komandos leidžiamos iš projekto šakninio katalogo.

```
python -I run.py download data all
python -I -m pytest tests -q -p no:cacheprovider
python -I run.py run_check data dev out/dev-NN
python -I run.py history data out/dev-NN/findings.jsonl out/dev-NN/history.jsonl all
python -I run.py report out/dev-NN
python -I run.py mutate data dev out/dev-NN/mutation.json 5 1
```

Bandomasis etapas (finansų sektorius; `fin-dev` – derinimo pusė, `fin-test` – bandymo pusė):

```
python -I run.py pilot_fetch data secondary test
python -I run.py pilot_fetch data editions fin-test:110
python -I run.py run_check data pilot:fin-test out/pilot-01
python -I run.py serious data fin-test out/pilot-01 test
python -I run.py consol undeclared data fin-test out/pilot-01
python -I run.py history data out/pilot-01/findings.jsonl out/pilot-01/history.jsonl all
python -I run.py consol origin data out/pilot-01 out/pilot-01/findings.jsonl out/pilot-01/serious.jsonl
python -I run.py cards data out/pilot-01 out/pilot-01/findings.jsonl out/pilot-01/serious.jsonl out/pilot-01/consol.jsonl
python -I run.py verify merge out/pilot-01 sonnet haiku
# jei kortelė buvo sudaryta klaidingai: išleisti ją iš naujo (senieji balsai dėl jos nebegalioja) ir duoti tikrintojams
python -I run.py cards recheck data out/pilot-01 6aba93e86c7e out/pilot-01/findings.jsonl

# puslapių saugykla: perkelti į kitą diską suspaustus, pašalinti originalus (tik sutampančius), patikrinti maišos kodus
python -I run.py store copy data D:/lithuanian-law-pages
python -I run.py store drop data
python -I run.py store check data
python -I run.py store hashes data

# kitas rinkinys – tos pačios komandos su kitu vardu (rinkinys žymimas corpus.csv stulpelyje „pilot“), pvz., Baudžiamasis kodeksas:
python -I run.py pilot_fetch data editions bk-dev:80
python -I run.py run_check data pilot:bk-dev out/bk-01
python -I run.py serious data bk-dev out/bk-01

# visų įstatymų redakcijos nuo 2015 m. (tik siunčia ir įrašo, nieko netikrina; eiga – data/pilot_fetch.log)
python -I run.py pilot_fetch data editions all:20000

# redakcijos, kurių registras nerodo puslapiu: paimti iš failo, patikrinti vertimą
python -I run.py office repair data          # įstatymai, kurių saugomas tekstas pirminis, nors galioja redakcija
python -I run.py office validate data 8      # dev redakcijos su puslapiu ir failu: failo vertimas lyginamas su puslapiu
python -I run.py office crosscheck data      # kiekviena iš failo paimta redakcija – su ODT ir su pirminiu tekstu

# skaitymas be registro blokų medžio, palygintas su medžiu (kiekviena taisyklė atskirai; ~15 min, galima nutraukti ir kartoti)
python -I run.py flatcheck data dev data/flatcheck_dev.json
# tikri seni puslapiai be medžio prieš vėlesnę redakciją su medžiu (~5 min)
python -I run.py oldcheck data dev data/oldcheck_dev.json

# gilesnės patikros visai pusei (valandos; nutraukus – ta pati komanda tęsia nuo įstatymo, kuriame sustota)
python -I run.py pilot_fetch data secondary dev   # trūkstami pusės poįstatyminiai aktai (S1)
python -I run.py run_check data dev out/dev-08
python -I run.py serious data dev out/dev-08 dev
python -I run.py consol undeclared data dev out/dev-08   # keičiančius aktus siunčiasi pati; LTLAW_NO_ACTS=1 – be siuntimo
python -I run.py history data out/dev-08/findings.jsonl out/dev-08/history.jsonl all
python -I run.py consol origin data out/dev-08 out/dev-08/findings.jsonl out/dev-08/serious.jsonl
python -I run.py pilot_fetch data then out/dev-08/serious.jsonl   # senos redakcijos S1 praeities patikrai; po to dar kartą `serious`
# mėginys tikrintojams ir jo kortelės; tikrintojų atsakymai – out/dev-08-verify/verdicts/<vardas>/<paketas>.json
python -I run.py sample out/dev-08 out/dev-08-verify 20 20261213   # repeticija; nuo v1.0-R1 mėginys yra atsitiktinės tvarkos pradžia (protokolo 12 sk.)
python -I run.py cards data out/dev-08-verify out/dev-08-verify/sample.jsonl
python -I run.py verify merge out/dev-08-verify sonnet haiku

# pagrindinis paleidimas nepaliestoje pusėje (vieną kartą, po užšaldymo); kiekvieną komandą nutraukus galima paleisti iš naujo – ji tęsia
python -I run.py freeze check
python -I run.py pilot_fetch data secondary test
python -I run.py run_check data test out/main-01
python -I run.py serious data test out/main-01 test
python -I run.py consol undeclared data test out/main-01
python -I run.py history data out/main-01/findings.jsonl out/main-01/history.jsonl all
python -I run.py consol origin data out/main-01 out/main-01/findings.jsonl out/main-01/serious.jsonl
python -I run.py pilot_fetch data then out/main-01/serious.jsonl
python -I run.py serious data test out/main-01 test   # antrą kartą: S1 „tą dieną“ su ką tik parsisiųstomis redakcijomis
python -I run.py report out/main-01
python -I run.py sample out/main-01 out/main-01-verify 10 20261214
python -I run.py cards data out/main-01-verify out/main-01-verify/sample.jsonl

python -I run.py verify final out/pilot-01 sonnet haiku judge
python -I run.py review out/pilot-01 out/pilot-01/findings.jsonl out/pilot-01/serious.jsonl out/pilot-01/consol.jsonl out/pilot-01/from_tuning_half.jsonl
```

Aplinkos kintamasis `LTLAW_OFFLINE=1` draudžia siųstis trūkstamas redakcijas (tada jos suskaičiuojamos kaip nepatikrintos).

`corpus.csv` ir `titles.csv` jau yra kataloge `data/`. Jie gauti iš Teisės aktų registro atvirų duomenų
(`get.data.gov.lt/datasets/gov/lrsk/teises_aktai/Dokumentas`, CC BY 4.0) komanda
`python -I run.py corpus <meta.csv> data/exploration/hits_smoke.json data`; metaduomenų failo maišos kodas
ir eilučių skaičius užrašyti žurnale.

## Taisyklės, kurių laikomės

1. **Šaltinis – tik oficialus tekstas.** Atviri duomenys naudojami tik įstatymų sąrašui; juose dingsta
   viršutiniai indeksai (5¹ straipsnis virsta „51“), todėl tekstui jie netinka.
2. **Testo dalies radinių nežiūrime**, kol protokolas neužšaldytas. Testo įstatymai skaitomi tik kaip
   nuorodų taikiniai.
3. **Kiekviena nuoroda suskaičiuota:** arba patikrinta, arba nepatikrinta su įvardyta priežastimi.
4. **„Tvirtas“ radinys – tik kai nieko nereikėjo spėti.** Bet kokia abejonė (kontekstas, struktūra,
   paveldėtas įstatymo pavadinimas) radinį paverčia „kandidatu“ su užrašyta priežastimi.
5. **Kiekvienas įrankio pataisymas – su testu ir įrašu žurnale.** Paleidimo manifestas fiksuoja kodo,
   įstatymų sąrašo, atsisiųstų puslapių ir radinių maišos kodus.
6. **Su e-tar.lt elgiamės mandagiai:** viena užklausa per sekundę, viskas kaupiama vietoje, apsaugų neapeinama.

## Licencija

Kodas – [MIT](LICENSE). Duomenys (`data/`, `out/`, `docs/radiniai/`, `docs/tekstai/`) – [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.lt).
Teisės aktų tekstai paimti iš Teisės aktų registro (e-tar.lt ir data.gov.lt). Autorių nuotraukoms licencija netaikoma.

Autoriai: Andrius Viljamas Gontier ir Mykolas Miškinis.
