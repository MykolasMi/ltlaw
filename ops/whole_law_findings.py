"""Findings from reading all 908 laws start to finish (two AI readers for every report) and from the Constitutional Court notes in them.
The first 112 laws are below; the other 796 are in ops/rest_findings.py, ops/rest_confirmed.py and ops/rest_hand.py.
Every entry was confirmed by Claude in today's text (2026-12-16). Levels are Claude's, no person has reviewed them.
  python -I ops/whole_law_findings.py   checks that every quote stands word for word in the law and prints the counts

(level, report id or act, law, place, quote, what is wrong, why it matters, type, other places to show)"""
import collections
import contextlib
import io
import json
import os
import re
import sys

os.environ["LTLAW_OFFLINE"] = "1"
sys.path[:0] = [".", "ops"]
import again_confirmed as AC  # noqa: E402
import context_cards as X  # noqa: E402
import law_parts as L  # noqa: E402
import rest_confirmed as RC  # noqa: E402
import rest_findings as RF  # noqa: E402
import rest_hand as RH  # noqa: E402
import show_place as S  # noqa: E402

Q = "Ar tai sąmoninga, turi pasakyti teisininkas."
F = [
    # --- KT: text the Constitutional Court struck down, still printed (note of the register in the same article)
    (1, "TAR.1F58348F79F7", "Pensijų kaupimo įstatymas", "4 str. 8 d.", "Pensijų kaupimas baigiasi, kai:", "Konstitucinis Teismas pripažino, kad ši dalis prieštarauja Konstitucijai, nes nenumato kaupimo pabaigos dalyvio iniciatyva dėl svarbių priežasčių. Sąraše tokio pagrindo vis dar nėra.", "Nuo sąrašo priklauso, ar žmogus gali nutraukti kaupimą.", "KT", ["4/8"]),
    (1, "TAR.2B866DFF7D43", "Baudžiamasis kodeksas", "3 str. 3 d.", "Išimtį sudaro šio kodekso normos, nustatančios atsakomybę už genocidą (99 straipsnis)", "Konstitucinis Teismas pripažino, kad dalis prieštarauja Konstitucijai tiek, kiek leidžia teisti už socialinių ar politinių grupių genocidą, įvykdytą iki tokios atsakomybės nustatymo. Išimtis išspausdinta be šios išlygos.", "Norma apie baudžiamojo įstatymo galiojimą atgal.", "KT", []),
    (1, "TAR.EC588C321777", "Baudžiamojo proceso kodeksas", "338 str. 2 d.", "Nuosprendžio vykdymas negali būti atidėtas asmenims, nuteistiems už sunkius ir labai sunkius nusikaltimus", "Konstitucinis Teismas pripažino, kad absoliutus draudimas nėščiajai ar mažamečių vaikų turinčiam asmeniui prieštarauja Konstitucijai. Draudimas išspausdintas be išimties.", "Nuo normos priklauso, ar bausmės vykdymas gali būti atidėtas.", "KT", ["338/1/2", "338/1/3"]),
    (1, "TAR.EC588C321777", "Baudžiamojo proceso kodeksas", "452 str. 1 d.", "galima paduoti tik tol, kol nuteistasis baigs atlikti paskirtą bausmę", "Konstitucinis Teismas pripažino, kad dalis prieštarauja Konstitucijai tiek, kiek nustatant terminą neatsižvelgta į baudos bausmės vykdymo ypatumus. Terminas nepakeistas.", "Terminas prašyti atnaujinti baudžiamąją bylą.", "KT", []),
    (1, "TAR.817CC58C1A54", "Nepilnamečių apsaugos nuo neigiamo viešosios informacijos poveikio įstatymas", "4 str. 2 d. 16 p.", "kuria niekinamos šeimos vertybės, skatinama kitokia, negu Lietuvos Respublikos Konstitucijoje ir Lietuvos Respublikos civiliniame kodekse įtvirtinta, santuokos sudarymo ir šeimos kūrimo samprata", "Konstitucinis Teismas pripažino, kad visas punktas prieštarauja Konstitucijai. Punktas tebėra tekste.", "Nuo sąrašo priklauso, kokios informacijos skleidimas ribojamas.", "KT", []),
    (1, "TAR.8A39C83848CB", "Civilinis kodeksas", "3.229 str.", "nustato turtinius santykius tarp vyro ir moters, kurie, įregistravę savo partnerystę", "Konstitucinis Teismas pripažino, kad straipsnis prieštarauja Konstitucijai tiek, kiek partnerystę galima sudaryti tik tarp vyro ir moters. Tekstas nepakeistas.", "Nuo normos priklauso, kas gali sudaryti partnerystę.", "KT", []),
    (1, "TAR.8E89798D5C4E", "Teisėjų valstybinių pensijų įstatymas", "4 str. 6 p. ir 6 str. 1–3 d.", "asmuo turi pajamų, nuo kurių skaičiuojamos ir mokamos valstybinio socialinio pensijų draudimo įmokos", "Konstitucinis Teismas pripažino prieštaraujančiais Konstitucijai šį pagrindą nemokėti pensijos ir pensijos dydžio taisykles (6 str. 1–3 d.). Visos jos tebėra tekste.", "Nuo šių normų priklauso, ar pensija mokama ir kokio dydžio.", "KT", ["6/1", "6/2", "6/3"]),
    (1, "TAR.EAA93A47BAA1", "Valstybės garantuojamos teisinės pagalbos įstatymas", "11 str. 10 d.", "yra šio straipsnio 7 dalies 3, 4, 5, 11, 15–20 punktuose nustatyti antrinės teisinės pagalbos neteikimo pagrindai", "Konstitucinis Teismas pripažino, kad trūksta galimybės išimtiniais atvejais suteikti pagalbą, kai yra 7 dalies 9 punkto pagrindas. 9 punktas galioja, o šiame sąraše jo nėra.", "Nuo sąrašo priklauso, ar žmogus išimtiniu atveju gaus advokatą.", "KT", ["11/7/9"]),
    (1, "TAR.1881C195D0E2", "Žvalgybos įstatymas", "13 str. 7 ir 9 d.", "Pratęsimų skaičius neribojamas.", "Konstitucinis Teismas pripažino prieštaraujančiomis Konstitucijai 7 dalį (nėra pratęsimo kriterijų) ir 9 dalį (skundas apygardos teismo pirmininkui). Abi išspausdintos nepakeistos.", "Nuo normų priklauso slapti veiksmai prieš žmogų ir jų teisminė kontrolė.", "KT", ["13/7", "13/9"]),
    (1, "TAR.1881C195D0E2", "Žvalgybos įstatymas", "16, 17 ir 18 str.", "", "Konstitucinis Teismas pripažino prieštaraujančiais Konstitucijai 16 straipsnį (nėra informacijos peržiūros ir sunaikinimo terminų), 17 ir 18 straipsnius (nėra sąlygų, kada žvalgybos informacija naudojama baudžiamajame procese). Registro pastabos tebėra prie visų trijų.", "Nuo normų priklauso, kiek laiko saugomi ir kam perduodami duomenys apie žmogų.", "KT", []),
    (1, "TAR.83DF9659EC0D", "Įstatymas „Dėl atsakomybės už Lietuvos gyventojų genocidą“", "", "", "Konstitucinis Teismas pripažino, kad įstatymas prieštarauja Konstitucijai tiek, kiek nenustato, kad genocido aukos gali reikalauti žalos atlyginimo be jokių terminų. Registro pastaba tebėra.", "Nuo normos priklauso nukentėjusiųjų teisė į žalos atlyginimą.", "KT", []),
    (2, "TAR.791BF9249C9C", "Sporto įstatymas", "23 str. 1 d. 8 p. a pp.", "yra teistas už sunkų ir (ar) labai sunkų nusikaltimą, neatsižvelgiant į tai, ar teistumas yra išnykęs, ar panaikintas", "Konstitucinis Teismas pripažino, kad žodžiai „neatsižvelgiant į tai, ar teistumas yra išnykęs, ar panaikintas“ prieštarauja Konstitucijai. Jie tebėra tekste.", "Nuo normos priklauso, ar sporto organizacija gaus valstybės biudžeto lėšų.", "KT", []),
    (2, "TAR.D0CD0966D67F", "Vietos savivaldos įstatymas", "55 str. 3 d.", "šio įstatymo 56 straipsnyje nustatyti reikalavimai ir Konkurencijos įstatymo 4 straipsnyje nustatyti reikalavimai ir draudimai nėra taikomi", "Konstitucinis Teismas pripažino, kad šis sakinys prieštarauja Konstitucijai. Jis tebėra tekste.", "Nuo sakinio priklauso, ar savivaldybė, pavesdama teikti paslaugą, turi laikytis konkurencijos reikalavimų.", "KT", []),
    (2, "TAR.123B53F30F70", "Seimo statutas", "15^1 str. 1 d.", "to mėnesio atlyginimas mažinamas vienu trečdaliu", "Konstitucinis Teismas pripažino, kad nuolat be priežasties nedalyvaujančiam Seimo nariui taikoma vieno trečdalio riba prieštarauja Konstitucijai. Straipsnis nekeistas nuo 2005 m.", "Nuo normos priklauso, kiek mažinamas posėdžius praleidžiančio Seimo nario atlyginimas.", "KT", []),
    (2, "TAR.47BB952431DA", "Lietuvos Respublikos Konstitucija", "125 str.", "taip pat įgaliojimus ir Lietuvos banko valdybos pirmininko teisinį statusą bei jo atleidimo pagrindus nustato įstatymas", "Konstitucinis Teismas pripažino, kad 2006 m. įstatymas, kuriuo pakeistas šis straipsnis, prieštarauja Konstitucijai pagal priėmimo tvarką. Registre tebėra 2006 m. tekstas su pastaba.", "Kuris 125 straipsnio tekstas galioja, turi pasakyti teisininkas.", "KT", []),
    (3, "TAR.A92E17FDCD13", "Medžioklės įstatymas", "22 str. 7 d.", "privaloma laikytis šio Įstatymo 8 straipsnio 9, 10 ir 11 dalyse nustatytų sąlygų", "Konstitucinis Teismas pripažino, kad dalis iš dalies prieštarauja Konstitucijai. Tekstas nepakeistas.", "Pereinamojo laikotarpio taisyklė; ar ji dar taikoma, neaišku.", "KT", []),
    # --- PR: two rules of one law that cannot both hold
    (1, "f05cc85aba00", "Baudžiamojo proceso kodeksas", "360 str. 6 d. ir 362 str. 2 d.", "nuteistojo gyvenamosios vietos apylinkės teismas probacijos tarnybos teikimu", "360 straipsnio 6 dalis klausimą skiria gyvenamosios vietos teismui, o 362 straipsnio 2 dalis tą patį klausimą – bausmės atlikimo vietos teismui.", "Neaišku, kuris teismas sprendžia, ar lygtinai paleistas žmogus grąžinamas į kalėjimą.", "PR", ["362/2"]),
    (1, "d229b111a424", "Administracinių nusižengimų kodeksas", "247 str. 9, 11, 21 ir 23 d.", "Aplinkos užteršimas vieno kubinio metro ir didesniu nepavojingų atliekų, išskyrus padangų atliekas, kiekiu", "Dalys neturi viršutinės ribos, todėl tas pats kiekis patenka ir į griežtesnes 13, 15, 25 ir 27 dalis. Pvz., už 6 m³ nepavojingų atliekų tinka ir 550–1 500, ir 2 300–2 900 eurų bauda.", "Už tą patį pažeidimą – dvi skirtingos baudos. Gali gelbėti taisyklė, kad taikoma konkretesnė norma, bet šiose dalyse to neparašyta.", "PR", ["247/9", "247/13"]),
    (1, "32f96be2c5eb", "Alkoholio kontrolės įstatymas", "34 str. 3 ir 4 d.", "18 straipsnio 1, 3 dalyse, 4 dalies 1, 2 punktuose, 9 dalyje", "18 straipsnio 4 dalies 2 punkto pažeidimas (alkoholis neblaiviam asmeniui) įrašytas ir į 3 dalį (144–579 eurai), ir į 4 dalį (289–868 eurai).", "Už tą patį pažeidimą – dvi skirtingos baudos.", "PR", ["34/4", "18/4/2"]),
    (1, "1fa779e5ef25", "Baudžiamasis kodeksas", "65 str. 1 d. 2 p. b pp.", "devynioms viešųjų darbų valandoms (1:9)", "Skaičiai nesutampa. Viena arešto para = 6 MGL bauda, o 1 MGL = 2 valandos darbų, tad išeina 12 valandų. Per laisvės apribojimą taip pat išeina 12 (3 dienos po 4 valandas). Čia parašyta 9.", "Nuo skaičiaus priklauso, kiek valandų dirbs nuteistasis, kai bausmė keičiama. " + Q, "PR", ["65/1"]),
    (1, "15b49dcb0aca", "Baudžiamojo proceso kodeksas", "428 str. 3 d. ir 429 str. 3 d.", "Šio straipsnio 2 dalyje nurodyti sprendimai įrašomi į teismo posėdžio protokolą ir yra neskundžiami.", "Tarp tų sprendimų yra ir prokuroro pareiškimo atmetimas, o 429 straipsnio 3 dalis sako, kad jį galima skųsti.", "Neaišku, ar sprendimas dėl pagreitinto proceso skundžiamas.", "PR", ["428/2/3", "429/3"]),
    (1, "3570588019bb", "Civilinis kodeksas", "1.68 str. 2 d.", "Jeigu sandorio sudarymo metu buvo aišku, kad sąlygos neatsiras, tai sandoris laikomas besąlyginiu, kai ta sąlyga atidedamoji, arba niekiniu, kai ta sąlyga naikinamoji.", "Pasekmės sukeistos vietomis. Pagal to paties straipsnio 3 dalį, kai atidedamoji sąlyga neįmanoma, sandoris niekinis, o kai neįmanoma naikinamoji – besąlyginis. Čia parašyta atvirkščiai, kaip 1 dalyje.", "Nuo normos priklauso, ar sutartis galioja.", "PR", ["1.68"]),
    (2, "92c50dc924f8", "Civilinis kodeksas", "6.763 str. 1 d. 1 p.", "įgaliotinis panaikina įgaliojimą", "Tikėtina, kad turi būti „įgaliotojas“: pagal 2.146 straipsnį įgaliojimą panaikina įgaliotojas, o įgaliotinis jo tik atsisako (tai jau parašyta 2 punkte).", "Sąraše neliko pagrindinio pagrindo – kad pavedimo sutartį baigia pats įgaliotojas.", "PR", ["6.763/1/2", "2.146/1"]),
    (2, "b8f2d4e53ded", "Elektroninių ryšių įstatymas", "85 str. 3 d. 3 p. ir 89 str. 4 d.", "ne vėliau kaip likus 10 darbo dienų iki posėdžio dėl ūkio subjekto padaryto pažeidimo nagrinėjimo pradžios", "Apie vertėjo poreikį pranešti liepiama likus 10 darbo dienų, o 89 straipsnio 4 dalyje – 14 darbo dienų.", "Pavėlavęs žmogus vertėją kviečiasi pats, o terminas – du skirtingi.", "PR", ["89/4"]),
    (2, "01c2eaeac81f", "Mokslo ir studijų įstatymas", "77 str. 1^1 d. 2 p.", "stojantieji į universitetines pirmosios pakopos ir vientisąsias studijas ir pirmosios pakopos kolegines studijas – ne trumpesnę kaip 24 mėnesių praktinės veiklos patirtį", "Tame pačiame punkte tai pačiai stojančiųjų grupei reikalaujama ir 12, ir 24 mėnesių patirties. Nauja redakcija nuo 2027-07-01 tai kartoja.", "Nuo to priklauso, ar stojantysis patenka į antrąją konkursinę eilę.", "PR", []),
    (2, "ffe3a44d660f", "Profesinio mokymo įstatymas", "26 str. 2 d. 7 p. ir 40 str. 1 d.", "priima sprendimus dėl valstybei nuosavybės teise priklausančio ilgalaikio (išskyrus nekilnojamąjį turtą) ir trumpalaikio materialiojo ir nematerialiojo turto perdavimo patikėjimo teise", "Pagal 26 straipsnį dėl turto perdavimo sprendžia ministras, pagal 40 straipsnį – Vyriausybė.", "Neaišku, kas turi įgaliojimą perduoti valstybės turtą mokyklai.", "PR", ["40/1"]),
    (2, "e3318f5fda0e", "Profesinio mokymo įstatymas", "26 str. 1 d. 4 p. ir 13 str. 14 d.", "rengia profesinio mokymo, kvalifikacijos keitimo ir kvalifikacijų sistemų plėtros investicines programas, profesinius standartus", "Profesinius standartus pagal 26 straipsnį rengia ministerija, pagal 13 straipsnį – kvalifikacijų tvarkymo institucija.", "Ta pati funkcija priskirta dviem institucijoms.", "PR", ["13/14"]),
    (2, "b51c1aeebd89", "Vaiko minimalios ir vidutinės priežiūros įstatymas", "31 str. 9 p. ir 12 str. 2 d. 2 p.", "teikia prašymus savivaldybės merui dėl vaiko minimalios ar vidutinės priežiūros priemonių skyrimo", "Mokyklos vadovui leista prašyti vidutinės priežiūros, bet 12 straipsnio sąraše, kas gali to prašyti, mokyklos nėra.", "Neaišku, ar mokykla gali pradėti vidutinės priežiūros skyrimo procedūrą.", "PR", ["12/2"]),
    (2, "98a034128480", "Žuvininkystės įstatymas", "31 str. 7 d.", "Panaikinus teisę naudoti dalį žvejybos įrankių, turi būti panaikinamas verslinės žvejybos Baltijos jūros priekrantėje leidimas", "Kitas tos pačios dalies sakinys tuo pačiu atveju liepia leidimą ne panaikinti, o pakeisti.", "Nuo to priklauso, ar žvejys netenka leidimo.", "PR", []),
    (2, "6748ba554841", "Geriamojo vandens tiekimo ir nuotekų tvarkymo įstatymas", "13 str. 6 d. ir 14^1 str.", "reorganizavimą skaidymo ir (arba) jungimo būdu", "14^1 straipsnis viešuosius vandens tiekėjus leidžia reorganizuoti tik jungimo būdu.", "Savivaldybei nurodytas būdas, kurį kitas straipsnis draudžia.", "PR", ["14^1"]),
    (2, "650da7103aa3", "Geriamojo vandens tiekimo ir nuotekų tvarkymo įstatymas", "39 str. 10 d.", "raštu pranešama ne vėliau kaip prieš 10 darbo dienų iki posėdžio", "Kitas sakinys reikalauja suteikti teisę pateikti paaiškinimus bent 14 darbo dienų iki svarstymo – ilgiau, nei įmonė gali žinoti apie posėdį.", "Pranešus paskutinę leistą dieną, šios teisės užtikrinti nebeįmanoma.", "PR", []),
    (2, "13da2e665e98", "Žuvininkystės įstatymas", "71 str. 4 d. ir 72 str. 1 d.", "duoti paaiškinimus dėl sunkaus pažeidimo ne mažiau kaip per 14 darbo dienų iki bylos nagrinėjimo", "Apie nagrinėjimą galima pranešti likus 10 darbo dienų (71 str. 4 d.), tad 14 dienų paaiškinimams nebelieka.", "Teise pasiaiškinti dėl sunkaus pažeidimo gali būti neįmanoma pasinaudoti laiku.", "PR", ["71/4"]),
    (2, "f6ad5f657620", "Statybos įstatymas", "24 str. 24 ir 26 d.", "kurie galiojo statinio projektavimo darbų rangos sutarties pasirašymo dieną", "Kai projektas būtinas, o leidimas – ne, 24 dalis reikalavimus ima pagal sutarties pasirašymo dieną, o 26 dalis – pagal sutarties įsigaliojimo dieną.", "Nuo dienos priklauso, kokie reikalavimai taikomi projektui.", "PR", ["24/26"]),
    (2, "ed7472cd485e", "Žmonių užkrečiamųjų ligų profilaktikos ir kontrolės įstatymas", "21 str. 2 ir 3 d.", "Teritorijų, kuriose skelbiamas karantinas, dydį ir ribas nustato Nacionalinis visuomenės sveikatos centras.", "Kita dalis sako, kad karantino dydį ir ribas tvirtina Vyriausybė.", "Neaišku, kas turi įgaliojimą nustatyti karantino ribas.", "PR", ["21/3"]),
    (2, "71221ba262a5", "Žemės įstatymas", "32 str. 3 d. 7 p. ir 6 d. 1 p.", "vietovės lygmens žemėtvarkos schemas, žemės reformos žemėtvarkos projektus", "Vietovės lygmens žemėtvarkos schemas tvirtina ir Nacionalinė žemės tarnyba, ir meras.", "Tas pats įgaliojimas duotas dviem institucijoms.", "PR", ["32/6/1"]),
    (2, "debd782392ce", "Civilinio proceso kodeksas", "430 str. 1 ir 9 d.", "Jeigu atsakovas per dvidešimt dienų nuo preliminaraus sprendimo priėmimo teismo sprendimą įvykdo", "Prieštaravimams 20 dienų skaičiuojama nuo sprendimo įteikimo, o įvykdymui – nuo jo priėmimo, kai atsakovas apie sprendimą dar gali nežinoti.", "Nuo termino priklauso, ar atsakovas spės užbaigti bylą sumokėdamas. " + Q, "PR", ["430/1"]),
    (2, "77ed2e5257ab", "Vietos savivaldos įstatymas", "6 str. 5 p. ir 7 str. 6 p.", "savivaldybės teritorijoje gyvenančių vaikų iki 16 metų mokymosi pagal privalomojo švietimo programas užtikrinimas", "Ta pati funkcija įrašyta ir kaip savarankiška savivaldybės, ir kaip valstybės perduota.", "Dvi funkcijų rūšys turi skirtingą teisinį režimą.", "PR", ["7//6"]),
    (2, "4f9836992949", "Civilinis kodeksas", "4.192^1 str. 5 d. ir 6.410 str. 1 d.", "gali kreiptis į antstolį dėl visos įmonės pardavimo šio kodekso 6.402–6.410 straipsniuose nustatyta tvarka", "6.410 straipsnio 1 dalis sako, kad šios taisyklės netaikomos, kai parduodamas įkeistas įmonės turtas arba kai parduoda antstolis.", "Neaišku, pagal kokią tvarką parduodama įkeista įmonė.", "PR", ["6.410/1"]),
    (2, "a7d8e93f25a9", "Finansinių priemonių rinkų įstatymas", "88 str. 5 d. 1 ir 2 p.", "įrašai, tvarkomi šio įstatymo 87 straipsnio 3 dalies 2–5 punktuose ir 7 dalies 2 punkte nustatyta tvarka, užtikrina administracinį klientų atskyrimą, tačiau nėra nuosavybės teisės įrodymas", "5 punkto įrašai pagal 1 punktą yra nuosavybės įrodymas, o pagal 2 punktą (intervalas 2–5) – nėra. Tikėtina, kad turėjo būti 2–4.", "Nuo to priklauso, ar įrašas įrodo, kam priklauso vertybiniai popieriai.", "PR", ["88/5/1", "87/3/5"]),
    (3, "f1f0950c7e0f", "Civilinis kodeksas", "6.578 str. 4 d. ir 6.587 str. 2 d.", "tas asmuo yra nėščia moteris arba tas asmuo turi nepilnamečių vaikų", "Viena norma saugo nuomininkus, turinčius nepilnamečių vaikų, kita – turinčius vaikų apskritai. Abi nukreipia viena į kitą.", "Skiriasi, kam nuomotojas negali atsisakyti išnuomoti būsto.", "PR", ["6.587/2"]),
    (3, "4a4f797229ed", "Specialiųjų žemės naudojimo sąlygų įstatymas", "107 str.", "teritorijoms, kuriose aptinkamos daugiau kaip 5 smegduobės 100 hektarų plote", "I grupė prasideda nuo 5 smegduobių, o intensyvaus karsto žemė – tik nuo daugiau kaip 5.", "Kai smegduobių lygiai 5, neaišku, ar ribojimai taikomi.", "PR", []),
    (4, "ed5f49467217", "Specialiųjų žemės naudojimo sąlygų įstatymas", "42 str. 3 ir 4 d.", "kurių skersmuo yra nuo 400 milimetrų iki 1 000 mm", "Lygiai 1 000 mm vamzdis patenka ir į 3, ir į 4 dalį.", "Ribinis atvejis: dvi skirtingos apsaugos zonos.", "PR", ["42/4"]),
    (2, "5040f91263a5", "Nekilnojamojo kultūros paveldo apsaugos įstatymas", "14 str. 10 d.", "Savivaldybės tarybai priėmus sprendimą dėl teisinės apsaugos suteikimo", "Pirmas tos pačios dalies sakinys sako, kad šį sprendimą priima meras ar jo įgaliotas administracijos direktorius, o kitas – kad savivaldybės taryba.", "Neaišku, kas turi įgaliojimą suteikti vertybei teisinę apsaugą.", "PR", ["14/10"]),
    (2, "143c3ddf4dea", "Centralizuotai valdomo valstybės turto valdytojo įstatymas", "4 str. 6 d. ir 6 str. 3 d.", "gali įkeisti patikėjimo teise valdomą valstybės nekilnojamąjį turtą", "Pagal 4 straipsnį bendrovė savo prievolėms užtikrinti gali įkeisti patikėjimo teise valdomą valstybės turtą, o 6 straipsnis sako, kad iš tokio turto išieškoti negalima.", "Neaišku, ar kreditorius gali pasinaudoti įkeitimu.", "PR", ["6/3"]),
    (2, "60be965bd526", "Finansinių priemonių rinkų įstatymas", "88 str. 2 ir 3 d.", "privalo sudaryti sutartį su sąskaitų tvarkytoju arba centriniu depozitoriumu dėl finansinių priemonių sąskaitos, kurioje įrašai daromi šio įstatymo 87 straipsnio 3 dalies 1 punkte nustatyta tvarka", "Pagal 2 dalį tokią sąskaitą gali tvarkyti ir sąskaitų tvarkytojas, o pagal 3 dalį ją atidaro ir tvarko centrinis depozitoriumas.", "Neaišku, su kuo emitentas turi sudaryti sutartį.", "PR", ["88/3"]),
    (2, "9d62095f57ef", "Nekilnojamojo turto mokesčio įstatymas", "9 str. 2 d. 4 ir 5 p.", "ir kitas šios dalies 1, 2 ir 3 punktuose nenurodytas nekilnojamasis turtas", "5 punktas apima visą turtą, nenurodytą 1–3 punktuose, taigi ir tą, kuris jau nurodytas 4 punkte. Tikėtina, kad turėjo būti „1, 2, 3 ir 4 punktuose“.", "4 ir 5 punktų vertinimo taisyklės skiriasi (vietovės koeficientas), o nuo vertės priklauso mokestis.", "PR", ["9/2/4"]),
    (2, "fe387505e1af", "Valstybinės kultūros paveldo komisijos įstatymas", "4 str. 4 ir 6 d.", "Paveldo komisijos narių motyvuotu sprendimu, jeigu už jį balsavo dauguma Paveldo komisijos narių", "Pagal 4 dalį pirmininką atleidžia Seimas, o pagal 6 dalį jį gali atšaukti patys komisijos nariai.", "Neaišku, kas turi įgaliojimą atleisti pirmininką.", "PR", ["4/4"]),
    (2, "798b6b8ff768", "Švietimo įstatymas", "59 str. 15 ir 16 d.", "gali būti atšaukiamas iš pareigų švietimo įstaigos (išskyrus aukštąją mokyklą) steigimo dokumentuose nustatyta tvarka tik dėl šių priežasčių", "16 dalis leidžia atšaukti mokyklos vadovą tik dėl dviejų priežasčių, o 15 dalis leidžia jį atleisti ir dėl blogai įvertintos veiklos.", "Nuo to priklauso, dėl ko mokyklos vadovas gali netekti darbo.", "PR", ["59/15~gali priimti sprendimą atleisti", "59/16"]),
    (2, "c8bac811d836", "Mokesčių administravimo įstatymas", "61^3 str. 5 d.", "60 dienų laikotarpis pradedamas skaičiuoti nuo tos dienos, kai pardavėjui buvo pateiktas pirmasis priminimas", "Ankstesnis tos pačios dalies sakinys 60 dienų skaičiuoja nuo pirmojo įspėjimo gavimo dienos.", "Nuo termino priklauso, kada platforma turi panaikinti pardavėjo paskyrą.", "PR", ["61^3/5"]),
    (4, "c696ef6431c2", "Nekilnojamojo kultūros paveldo apsaugos įstatymas", "39 str. 4 d.", "ne mažiau kaip 2 kaimyninių užsienio valstybių, įskaitant Lietuvos Respubliką", "Lietuva įskaičiuota tarp „užsienio valstybių“.", "Formuluotės klaida; neaišku tik, ar užtenka Lietuvos ir vienos kitos valstybės.", "PR", []),
    # --- ND: the reference leads to a place that exists but says something else
    (1, "672e1243fcf3", "Civilinio proceso kodeksas", "296 str. 1 d. 12 p.", "šio Kodekso 95^1 straipsnio 3 dalyje nurodytu atveju", "Teismas čia palieka pareiškimą nenagrinėtą, o 95^1 straipsnio 3 dalis tuo pačiu atveju liepia ieškinį nagrinėti.", "Nuo to priklauso, ar ieškinys bus nagrinėjamas (nesąžiningi ieškiniai prieš visuomenės veikloje dalyvaujančius žmones).", "ND", ["95^1/3"]),
    (1, "0a20ef13f9d9", "Darbo kodeksas", "69 str. 5 d.", "Šio straipsnio 2 ir 3 dalių nuostatos netaikomos darbuotojams, nurodytiems šio kodekso 68 straipsnio 3 dalyje.", "68 straipsnio 3 dalis darbuotojų nevardija; jie išvardyti 4 dalyje.", "Nuo nuorodos priklauso, kuriems terminuotai dirbantiems darbuotojams šios garantijos netaikomos.", "ND", ["69/2", "69/3", "68/3", "68/4"]),
    (2, "b0f788340406", "Civilinio proceso kodeksas", "83 str. 1 d. 9 p.", "bankroto ar restruktūrizavimo bylose, išskyrus šio Kodekso 80 straipsnio 1 dalies 9 punkte nurodytus atvejus", "9 punktas – apie ypatingosios teisenos bylas. Mokestis už bankroto ir restruktūrizavimo pareiškimus nustatytas 10 punkte.", "Nuo nuorodos priklauso, ar už bankroto pareiškimą reikia mokėti žyminį mokestį.", "ND", ["80/1/9", "80/1/10"]),
    (2, "8f315bce990a", "Klimato kaitos valdymo įstatymas", "29 str. 1 d. 3 p.", "nutraukti bylą suėjus šio įstatymo 23 straipsnyje nustatytiems terminams", "23 straipsnyje terminų nėra; jie nustatyti 26 straipsnyje. Be to, 29 straipsnio 2 dalis mini „23 straipsnio 1 dalį“, nors straipsnis dalių neturi.", "Pagal raidę neaišku, kada sankcijos byla nutraukiama suėjus terminui.", "ND", ["23", "26"]),
    (2, "55b954c87ad0", "Energetikos įstatymas", "19^2 str. 16 d.", "šio straipsnio 1 dalies 3 sakinyje nustatyta tvarka apskaičiuotas dalinis kompensavimas", "1 dalyje yra tik du sakiniai.", "Pagal šią tvarką skaičiuojama suma, kurią elektros tiekėjas turi sumokėti valstybei.", "ND", ["19^2/1"]),
    (2, "0c3583c2dce2", "Energetikos įstatymas", "21 str. 4 d.", "o už pažeidimus, nurodytus šio straipsnio 5 dalies 7 ir 11 punktuose, – ne vėliau kaip per vieną darbo dieną", "Sakinys toliau kalba apie bankrotą, bet 5 dalies 11 punktas – apie kitką; bankrotas yra 7 dalies 11 punkte.", "Nuo nuorodos priklauso, kada licencija stabdoma per vieną dieną.", "ND", ["21/5/7", "21/5/11", "21/7/11"]),
    (2, "2c3f4b7396b6", "Nekilnojamojo kultūros paveldo apsaugos įstatymas", "34 str. 22 d.", "kai yra pateikti visi šio straipsnio 19 dalyje nurodyti dokumentai", "19 dalyje dokumentų sąrašo nėra; jis yra 20 dalyje.", "Nuo sąrašo priklauso, ar išduodamas leidimas tvarkyti paveldo pastatą.", "ND", ["34/19", "34/20"]),
    (2, "7ca89064dcac", "Visuomenės informavimo įstatymas", "47 str. 5 d. 9 p.", "yra šio straipsnio 18 dalyje numatyti pagrindai", "18 dalis – apie metinę ataskaitą Seimui, jokių pagrindų joje nėra.", "Pagal šį punktą prieš laiką nutrūksta Radijo ir televizijos komisijos nario įgaliojimai.", "ND", ["47/18", "47/9"]),
    (2, "87649159eedf", "Slaugos praktikos ir akušerijos praktikos įstatymas", "6 str. 1 d. 3 p.", "dėl nepateiktų šio įstatymo 7 straipsnio 6 dalies 2 punkte nurodytų dokumentų, patvirtinančių licencijos galiojimo sustabdymo pagrindo išnykimą", "Dokumentai, kad pagrindas išnyko, nurodyti 1 punkte, o 2 punktas – apie kitą sąlygą. 8 straipsnis tais pačiais žodžiais mini abu punktus.", "Nuo to priklauso, ar slaugytojui vėl išduodama licencija.", "ND", ["7/6/1", "7/6/2", "8/1/5"]),
    (2, "9d9ac08183cd", "Draudimo įstatymas", "131 str. 2 d.", "Draudikas, įgyvendindamas gyvybės draudimo sutarties suteikiamas teises", "Straipsnis – apie sveikatos draudimą (tai rodo jo 1 dalis), o 2 dalyje parašyta „gyvybės draudimo“.", "Draudimas didinti įmoką dėl amžiaus ar ligos pagal raidę sveikatos draudimui netaikomas.", "ND", ["131/1"]),
    (2, "fa5547694f03", "Teismų įstatymas", "101 str. 2 d.", "pasibaigs šio Įstatymo 57 straipsnio 1 dalyje nustatyta tvarka pratęsti teisėjo įgaliojimai", "57 straipsnio 1 dalis – apie apylinkės teismo teisėjo skyrimą; apie įgaliojimų pratęsimą joje nieko nėra.", "Nuo datos priklauso, kiek laiko teisėjui mokamas ankstesnis atlyginimas.", "ND", ["57/1"]),
    (3, "8a3bed131f46", "Alternatyviųjų degalų įstatymas", "18 str. 2 d. 2 p.", "mokėti šio straipsnio 9 dalyje nustatytas įmokas", "Įmokos nustatytos 10 dalyje; 9 dalis – apie duomenų tvarkymą.", "Pareiga mokėti nukreipia ne ten, bet prasmė aiški.", "ND", ["18/9", "18/10"]),
    (3, "47e37e5663ef", "Darbuotojų saugos ir sveikatos įstatymas", "20 str. 2 d.", "numatytais šio Įstatymo 19 straipsnio 2 dalyje", "Saugos užtikrinimo principai išvardyti 19 straipsnio 3 dalyje.", "Darbdaviui nurodyta vadovautis ne ta dalimi.", "ND", ["19/2", "19/3"]),
    (3, "0580629baa69", "Energetikos įstatymas", "8 str. 12 d.", "24 punkte, pavesti vykdyti Tarybos administracijos valstybės tarnautojui", "11 dalies 24 punktas neteko galios 2024-11-01.", "Leidžiama perduoti funkciją, kurios nebėra.", "ND", ["8/11/24"]),
    (3, "4c1f5a374b44", "Fitosanitarijos įstatymas", "28 str. 4 d.", "šio straipsnio 3 dalyje numatyta teise susipažinti su pažeidimo tyrimo medžiaga", "Apie šią teisę rašoma 2 dalyje; 3 dalis – apie rašytinį ir žodinį nagrinėjimą.", "Gynybos teisė nukreipta ne ten, bet prasmė suprantama.", "ND", ["28/2", "28/3"]),
    (3, "45fc31d8a617", "Fitosanitarijos įstatymas", "11 str. 5 d.", "asmens duomenis, kurie skelbiami šio įstatymo 31 straipsnio 4 dalyje nustatytais atvejais", "31 straipsnio 4 dalis nustato, kokie asmens duomenys skelbiami Licencijų informacinėje sistemoje, o ne Fitosanitariniame registre.", "Neaišku, kokius asmens duomenis registras gali skelbti.", "ND", ["31/4"]),
    (3, "ae9ac91691f8", "Klimato kaitos valdymo įstatymas", "1 priedo 7 p.", "šio įstatymo 7 straipsnio 2 dalyje nurodyto dabartinio ir kito 5 metų laikotarpio", "Penkerių metų laikotarpiai nurodyti 7 straipsnio 3 dalyje; 2 dalis – apie sąrašo projekto viešinimą.", "Nuo laikotarpio priklauso, kiek dar taikoma prekybos taršos leidimais sistema.", "ND", ["7/2", "7/3"]),
    (3, "a63b6a77b714", "Labdaros ir paramos įstatymas", "11 str. 5 d.", "netaikomi šio straipsnio 4 dalyje nustatyti reikalavimai dėl metinių ataskaitų pateikimo", "Metinių ataskaitų reikalavimai yra 1–3 dalyse; 4 dalis – apie mokesčių inspekcijos pareigą perduoti duomenis.", "Religinių bendruomenių atleidimas nuo ataskaitos nukreiptas ne ten.", "ND", ["11/1", "11/4"]),
    (3, "e28720862c18", "Piliečių nuosavybės teisių į išlikusį nekilnojamąjį turtą atkūrimo įstatymas", "10 str. 3 d.", "pagal šio įstatymo 5 straipsnio 2 dalies 2 punktą atsisako jiems perduodamo naujo žemės sklypo individualiai statybai", "Naujas sklypas numatytas 3 punkte; 2 punktas – apie jau naudojamą sklypą prie pastatų.", "Nuo nuorodos priklauso, kada už atsisakytą sklypą kompensuojama pinigais.", "ND", ["5/2/2", "5/2/3"]),
    (3, "05aa32a80703", "Specialiųjų žemės naudojimo sąlygų įstatymas", "99 str. 12 p. a pp.", "šio įstatymo 100 straipsnio 4 punkte nurodytus statinius ir (ar) įrenginius", "100 straipsnio 4 punktas – apie miško kirtimus; statiniai ir įrenginiai yra 6 punkte.", "Nuo nuorodos priklauso, aplink ką prie vandens leidžiama tverti tvorą.", "ND", ["100//4", "100//6"]),
    (3, "271d2c447fb5", "Energetikos įstatymas", "2 str. (sąvokos)", "šio įstatymo 16^1 straipsnio 2 dalyje nustatytais atvejais", "Patikros atvejai nustatyti 3 dalyje; 2 dalis – apie ataskaitų viešinimą.", "Sąvokos apibrėžimas nukreipia ne ten.", "ND", ["16^1/2", "16^1/3"]),
    (3, "0178238c3d56", "Mokslo ir studijų įstatymas", "72 str. 5 d.", "atestuojami šio straipsnio 6 dalyje nustatyta tvarka", "Atestacija nustatyta 7 dalyje; 6 dalis – apie perėjimą į kitas pareigas.", "Pensinio amžiaus dėstytojų atestacija nukreipta ne ten.", "ND", ["72/6", "72/7"]),
    (3, "24923dbf12bb", "Profesinio mokymo įstatymas", "17 str. 8 d.", "per 20 darbo dienų nuo šio straipsnio 6 dalyje nurodyto viešo paskelbimo dienos", "Apie narių atranką skelbiama pagal 7 dalį; 6 dalyje skelbiama tarybos sudėtis.", "Terminas siūlyti kandidatus pradedamas skaičiuoti nuo ne to skelbimo.", "ND", ["17/6", "17/7"]),
    (3, "95d873fbd7ff", "Teismų įstatymas", "91^1 str. 2 d. 2 p. ir 91^2 str. 3 d.", "teisėjų paskyrimo į žemesnės pakopos teismą šio Įstatymo 63 straipsnio 2 dalyje ar 64 straipsnio 4 dalyje nustatyta tvarka", "Paskyrimas į žemesnės pakopos teismą yra 63 straipsnio 3 dalyje; 2 dalis – apie perkėlimą.", "Nuoroda rodo ne į tą dalį; prasmė suprantama.", "ND", ["63/2", "63/3"]),
    (3, "6571f2fb65e4", "Vaiko minimalios ir vidutinės priežiūros įstatymas", "12 str. 4 d.", "išskyrus šio straipsnio 12 dalyje nurodytus atvejus", "Termino išimtis yra 13 dalyje (12 dalis – apie koordinuojančią instituciją). Tame pačiame sakinyje komisijos siūlymas priskirtas 10 daliai, nors jis rengiamas pagal 9 dalį.", "Terminas, kai vaiko elgesys kelia pavojų, susietas su ne ta dalimi.", "ND", ["12/12", "12/13", "12/9"]),
    (3, "80a8c06a2800", "Žemės įstatymas", "13^1 str. 4 d.", "šio straipsnio 2 dalyje nustatyta tvarka", "Įtraukimas į investicinių sklypų sąrašą nustatytas 3 dalyje; 2 dalis – apie informacijos gavimą.", "Nuoroda rodo ne į tą dalį; prasmė suprantama.", "ND", ["13^1/2", "13^1/3"]),
    (3, "15b91ddcb8f4", "Darbo kodeksas", "61 str. 5 d.", "pasibaigus šio straipsnio 4 dalyje nustatytiems laikotarpiams", "4 dalyje jokių laikotarpių nėra – tik draudimas atleisti pašauktą į tarnybą.", "Neaišku, nuo kada negrįžusį iš tarnybos darbuotoją galima atleisti.", "ND", ["61/4"]),
    (3, "541504b27467", "Atsinaujinančių išteklių energetikos įstatymas", "37 str. 1 d. 1 p.", "ir šio įstatymo 5 dalyje nustatytas", "Praleistas straipsnio numeris. Tikėtina, kad turėta omenyje 1 straipsnio 5 dalis.", "Vieta atpažįstama tik spėjant.", "ND", ["1/5"]),
    (3, "ef28296fecbb", "Administracinių nusižengimų kodeksas", "589 str. 45 ir 63 p.", "393, 394, 395, 396, 397, 398 straipsniuose", "Institucijoms priskirti nusižengimai pagal 333^1, 334 ir 395 straipsnius, kurių kodekse nėra.", "Įgaliojimai dėl nusižengimų, kurių kodekse nėra.", "ND", []),
    (4, "2fa46597b7e1", "Darbo kodekso patvirtinimo įstatymas", "6 str. 10 d.", "išskyrus Darbo kodekso 169 straipsnio 3 dalyje nurodytą atvejį", "Išimtis, kai darbo taryba nesudaroma, yra 4 dalyje; 3 dalis – apie kadenciją.", "Pareiga buvo vienkartinė, per šešis mėnesius nuo kodekso įsigaliojimo.", "ND", ["169/3", "169/4"]),
    (4, "ec4acf993204", "Akcizų įstatymas", "50 str.", "šio įstatymo 45 straipsnio 1 dalies 1, 2 ir 4 punktuose", "45 straipsnis dalių neturi – tik punktus.", "Vieta atpažįstama.", "ND", []),
    (4, "4934c5a7e7f1", "Lietuvos banko įstatymas", "3 priedo 8 p.", "2023 m. gruodžio 13 d. Europos Parlamento ir Tarybos direktyva (ES) 2023/2869", "Tas pats aktas 14, 20, 20^1 ir 24 punktuose pavadintas reglamentu.", "Aktas atpažįstamas iš numerio.", "PR", []),
]


# the same defect reported more than once: the report -> the finding that shows it
SAME = {"53056d4e3a10": "0a20ef13f9d9", "3bc5147e65b4": "d229b111a424", "cbeabaeb0751": "d229b111a424", "3ef67e06ada9": "d229b111a424", "5ed3090eee57": "f1f0950c7e0f",
        "076172cf5024": "95d873fbd7ff", "462b51599960": "6571f2fb65e4", "edb80c4783fe": "ef28296fecbb", "58840ad89ff1": "8f315bce990a", "4361e598b907": "TAR.EC588C321777"}
# reports looked at by hand that did not become findings: (what the hand check says, why). Nothing is dropped, all stay in the page's lists.
LIKELY, DOUBT, NO = "tikėtina", "abejotina", "ne klaida"
_conv = (NO, "Straipsnio numeris be viršutinio skaitmens liko verčiant failą į tekstą; pačiame įstatyme jo nėra.")
HAND = {i: _conv for i in "e8662bb99796 9e197bfe6f1a daa497e7cc41 89183ebd2cb6 5b20070202e0 cd2394198392 4a5b75f7005b 38dfd5e4d16e 40b50812d824 febac1c2827e".split()}
HAND.update({
    "3ad01aace13e": (LIKELY, "13 straipsnio 8 dalis jokio vertinimo nemini."),
    "bb97f9184a22": (LIKELY, "14 straipsnio 5 dalis apie grąžinimą nekalba; artimesnė 4 dalis."),
    "750cf9310e9b": (LIKELY, "27 straipsnio 7 dalyje skelbia registro tvarkytojas, ne likvidatorius; apie skelbimą – 6 dalis."),
    "5e32fbf2f657": (LIKELY, "426 straipsnio 5 dalis mini Karo policiją, o 6 dalyje nurodyta tvarka jos nemini."),
    "5ce80567ea4a": (LIKELY, "Panašiuose 273 ir 274 straipsniuose riba kita (4 200, ne 4 000). Ar tai sąmoninga, turi pasakyti teisininkas."),
    "5060eaa88fdf": (LIKELY, "Iš prasmės turėtų būti „neįskaitant“: kitaip gamintojas mokėtų ir už tai, ko negalėjo pagaminti ne dėl savo kaltės."),
    "6d88ebd5883c": (LIKELY, "Dvi dalys 1 procentą skaičiuoja nuo skirtingo pagrindo."),
    "db860c2e45da": (LIKELY, "Registro pastaba sako, kad dalis neteko galios 2024-01-01, bet jos tekstas tebėra."),
    "b863464026b8": (LIKELY, "Teise galima pasinaudoti per 3 mėnesius po sutarties pabaigos, o prašymą liepiama pateikti likus iki pabaigos."),
    "a7233b4b3d30": (LIKELY, "Vienur riba „daugiau kaip dvidešimt“, kitur „dvidešimt ir daugiau“ darbuotojų. Ar tai sąmoninga, turi pasakyti teisininkas."),
    "c6bad265948c": (LIKELY, "Licencijai gauti vadovui taikomi treji metai, o licencijai panaikinti – penkeri."),
    "6486a4c770a4": (LIKELY, "Panašių nutarčių skundimo terminas vienur skaičiuojamas nuo įteikimo, kitur nuo paskelbimo."),
    "db3f9048de01": (LIKELY, "„Nekompensuojamieji“ vaistai apibrėžti kaip apimantys įrašytus į Kompensuojamųjų vaistinių preparatų kainyną."),
    "4ce559c4d090": (LIKELY, "Kai gyvenamoji vieta nežinoma, vienas sakinys liepia skelbti svetainėje, kitas – siųsti paskutiniu žinomu adresu."),
    "fcb5a1fbccdc": (LIKELY, "5 dalyje parašyta „tik karjeros valstybės tarnautojai“, o 14 dalis leidžia perkelti ir politinio pasitikėjimo tarnautoją."),
    "62cec84a8182": (LIKELY, "Tas pats: 14 straipsnio 5 ir 14 dalys."),
    "3d2151903344": (LIKELY, "3 dalyje minima intelekto negalia, 4 dalyje jos nėra."),
    "c72e13a67932": (LIKELY, "Kitą socializacijos centrą pagal vieną dalį skiria meras, pagal kitą parenka ministro įgaliota institucija; gali būti du to paties veiksmo etapai."),
    "9da9c6a82328": (LIKELY, "Išskaitai iš atlyginimo – vienas mėnuo, žalai – trys. 156 straipsnis gali būti speciali norma; turi pasakyti teisininkas."),
    "ccdcdb0db9bf": (LIKELY, "Norma turėjo būti taikoma nuo 2023-12-31, o įsigaliojo tik 2024-07-01. Pereinamasis laikas jau praėjęs."),
    "e0223e8c952e": (DOUBT, "„Šiame reglamente“ gali reikšti to paties sakinio pradžioje paminėtą ES reglamentą."),
    "eb46b9ed8271": (DOUBT, "„Šio įstatymo“ gali reikšti ankstesniame sakinyje paminėtą įstatymą."),
    "8066e9ba4562": (DOUBT, "Antras sakinys greičiausiai tik patikslina, nuo kada skaičiuojamas terminas."),
    "c4c99e6aee9f": (DOUBT, "25 metų nuoma ir 5 metų atidėjimas gali būti du skirtingi privatizavimo būdai."),
    "8bf7e23e23a8": (DOUBT, "Sakinys gali reikšti, kad institucija liepia rekomendaciją pateikti globos centrui."),
})
for _i in "583097d480e9 2832f19009fb 257b8cc6dfe1 58e6feff31ee d06710ab65b1 280311ad3ec1".split():
    HAND[_i] = (DOUBT, "Nurodyta vieta silpnai susijusi, bet aiškios klaidos tekste nematyti.")
for _i in "2eb2215c1186 852eeb1c311b d9e7514ec632 226cb4925ae9 4f0b2ee9d9b0 fe97d997e8e1".split():
    HAND[_i] = (DOUBT, "Žiūrėta, bet iš teksto neišspręsta.")
for _i in "9c0a8426d924 5022fa3bd184 f0d708767049 3899658f0e5a 2a87eac5c597".split():
    HAND[_i] = (DOUBT, "Pasenęs pavadinimas arba praėjęs terminas; poveikis mažas.")
for _i in ("7341c9048b2e eb3c11679a9a bbd8c6c7faab 5bace937751e 050c31bcc512 a98f04d57dde 8b216d6a9d28 b4bcd1d1332d 18c3f3daf087 604ba787e4f7 fa8ab08c1262 cc53bb09d86d 929d483abf4a "
           "f7e894896b40 5c399723df24 be5574d12a58 50a8c40bbe49 d7664f192876 9070b6b88e67 0af867ad8546 75bfee3ba49f c2329c4a3d73 bf98e5f84a8f 482e710471fc d95891a13946 "
           "82548d29c03f 795b4744ec1c 5cddc95b2aac 1d0675dd547e 7af91ca5f962 b1ee205e54ee 7a475bbe7e9b b573be60745e b581422babeb c51331f8b798 ead7f68a2c50 5f6d0f3641c1 "
           "1d87058d8203 8e0eb773c381 a4c1cad0e297 afcf6c0095ec 5b498eec01ab").split():
    HAND[_i] = (NO, "Perskaičius abi vietas, prieštaravimo ar klaidos nematyti: normos kalba apie skirtingus atvejus arba viena yra kitos išimtis.")



def reports():
    return json.load(open("out/v12/law-verdicts.json", encoding="utf-8"))


NAMES = {  # act -> its name on the page, where the first words of the register's title do not do
    "418f26f0082b11edb4cae1b158f98ea5": "Rinkimų kodeksas", "TAR.A0A0CCC6B997": "Bausmių vykdymo kodeksas", "TAR.6EA8AC8A483B": "Geležinkelių transporto kodeksas",
    "87943b2036d411efbdaea558de59136c": "Apylinkės teismo reorganizavimo įstatymas (2024 m.)", "TAR.AA670BE7B80D": "Lietuvos vystymo banko statutas (patvirtintas įstatymu)",
    "8020cab2a58911ef90b5ee8931e5ce5e": "Tauragės ir Šilalės karinių poligonų įstatymas", "9805e872448111f180c9c618618421ed": "Kapčiamiesčio karinio poligono įstatymas",
    "TAR.143EC1A56B4B": "1992 metų valstybės biudžeto įstatymas", "TAR.C17931D8FD20": "1992 metų valstybės biudžeto asignavimų patikslinimo įstatymas",
    "TAR.A480B49F79A6": "1995 metų valstybės biudžeto įstatymas", "TAR.D2695B2FA23D": "1991 metų valstybės biudžeto įstatymas",
}


def name(r):
    t = NAMES.get(r["doc"]) or re.sub(r"\s+", " ", re.sub(r"^Lietuvos Respublikos ", "", r["law"].strip()))
    t = re.sub(r"valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo", "valstybės ir savivaldybių biudžetų", re.sub(r"Vilniaus universiteto statuto patvirtinimo įstatymas", "Vilniaus universiteto statutas", t))
    return t[:1].upper() + t[1:]


def where(t):
    """"15^1 straipsnis 2 dalis" -> "15^1 str. 2 d."."""
    for a, b in ((r",? ?straipsn(?:is|io|yje)\b,?", " str."), (r",? ?dal(?:is|ies|yje)\b,?", " d."), (r",? ?punkt(?:as|o|e)\b,?", " p."), (r"'([^']+)'", r"„\1“")):
        t = re.sub(a, b, t)
    return t.strip()


def full(R):
    """The short entries of ops/rest_confirmed.py and ops/again_confirmed.py in the form of F: law, place and quote come from the report."""
    for level, i, cls, what, why, others, o in ((*g, {})[:7] for g in RC.G + AC.G):
        r = R[i]
        yield (level, i, name(r), o.get("place") or where(r["art"]), o.get("quote", r["quote"]), what, why, o.get("cls", cls), others)


F += RF.F + list(full(reports()))
for _d in (RF.SAME, RC.SAME, AC.SAME):
    SAME.update(_d)
for _d in (RF.HAND, RH.HAND, AC.HAND):  # the later decision wins
    HAND.update(_d)
for _g in AC.G:  # a place judged doubtful in the first search and confirmed after reading it again
    HAND.pop(_g[1], None)
ON_PAGE = set(RH.ON_PAGE)  # reports about a place that already was a numbered finding


def somewhere(doc, phrase, w=260):
    """-> (article, the words around the phrase), wherever it stands in the law."""
    ws = re.findall(r"[\w^]+", re.split(r"\.\.\.|…", phrase)[0])[:14]
    p = re.compile(r"[^\w^]+".join(map(re.escape, ws)), re.I)
    for b in L.blocks(L.clean(X.raw(doc))):
        t = " / ".join(b[2])
        m = p.search(t)
        if m:
            at = b[0]
            for line in t[:m.start()].split(" / "):  # articles with a broken number (29^5^) and annexes stand inside the block of the article before them
                h = re.match(r"([\d^]*\d)\^? straipsnis", line)
                at = h.group(1) if h else "priedas" if len(line) < 90 and re.search(r"(?i)\bpried(?:as|ėlis)$", line) else at
            return at, "… " + t[max(0, m.start() - w):m.end() + w] + " …"


def norm(t):
    return re.sub(r"\s+", " ", t.replace("\xa0", " ")).strip().lower()


def around(t, phrase, w=260):
    """The text whole, or the words around the phrase."""
    i = t.find(phrase) if phrase else -1
    assert not phrase or i >= 0, phrase
    return t if i < 0 else "… " + t[max(0, i - w):i + len(phrase) + w] + " …"


def entries(missing=None):
    """-> dicts with the act and the words of the other places, taken from today's text."""
    strict, missing = missing is None, [] if missing is None else missing
    R, out = reports(), []
    K = json.load(open("out/v12/konst.json", encoding="utf-8"))  # ops/konst_notes.py
    for level, ref, law, place, quote, what, why, cls, others in F:
        doc = R[ref]["doc"] if ref in R else ref
        texts = []
        for pl in others:
            label, pl = pl if isinstance(pl, tuple) else ("", pl)
            pl, _, phrase = ("~" + pl if label else pl).partition("~")
            if not pl:
                at = somewhere(doc, phrase or R[ref]["against"])
                if not at:
                    missing.append((ref, law, place, phrase or R[ref]["against"]))
                    continue
                texts.append((label or (f"{at[0]} str." if re.match(r"\d", at[0]) else at[0]), at[1]))
                continue
            b = io.StringIO()
            with contextlib.redirect_stdout(b):
                S.show(doc, [pl], 100000 if phrase else 900)
            t = b.getvalue().split(" :: ", 1)
            assert len(t) == 2 and not re.match(r"NO (PART|POINT)", t[1]), (ref, pl, b.getvalue()[:200])
            art, p, q = (pl.split("/") + ["", ""])[:3]
            texts.append((f"{art} str." + (f" {p} d." if p else "") + (f" {q} p." if q else ""), around(re.sub(r"\s*/ TAR pastaba.*", "", t[1].strip(), flags=re.S), phrase)))
        if cls == "KT":
            arts = {a for g in re.findall(r"([\d.^]+(?:(?:, | ir )[\d.^]+)*) str", place) for a in re.split(", | ir ", g)}
            notes = [re.sub(r"^[*\s]*TAR pastaba\.\s*", "", k["note"]) for k in K if k["doc"] == doc and (not arts or k["art"].split(" ")[0] in arts)]
            assert notes, (law, place)
            texts = [("Registro pastaba", n) for n in notes] + texts
        out.append(dict(level=level, doc=doc, law=law, place=place, quote=quote, what=what, why=why, cls=cls, texts=texts, ref=ref if ref in R else None))
    assert not (strict and missing), missing
    return out


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    T, bad = {}, 0
    gone = []
    for e in entries(gone):
        if e["doc"] not in T:
            T[e["doc"]] = norm(" ".join(L.clean(X.raw(e["doc"]))))
        if norm(e["quote"]) not in T[e["doc"]]:
            bad += 1
            print("NOT IN THE TEXT:", e["law"], e["place"], "|", e["quote"][:90])
    for g in gone:
        print("OTHER PLACE NOT FOUND:", *g)
    R, f = reports(), {x[1] for x in F}
    wrong = [i for i in list(SAME) + list(HAND) + list(ON_PAGE) if i not in R] + [i for i in ON_PAGE if i in f or i in SAME or i in HAND] + [v for v in SAME.values() if v not in f] + [i for i in HAND if i in f or i in SAME]
    print("hand notes:", dict(collections.Counter(v for v, _ in HAND.values())), "| ids that do not fit:", wrong)
    print(len(F), "findings; quotes not found:", bad, "| levels", dict(sorted(collections.Counter(f[0] for f in F).items())), "| types", dict(collections.Counter(f[7] for f in F)))
