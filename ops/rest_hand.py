"""Reports about the other 796 laws that Claude looked at in the text and did NOT make a finding: each with the reason, so nothing disappears. Read by ops/whole_law_findings.py."""

LIKELY, DOUBT, NO = "tikėtina", "abejotina", "ne klaida"
HAND = {}


def put(kind, rows):
    for line in rows.strip().split("\n"):
        ids, why = line.split("|")
        for i in ids.split():
            assert i not in HAND, i
            HAND[i] = (kind, why.strip())


put(LIKELY, """
0f268d3dfae1 ae35aba7d247 fc5fcffd6148 01cc5164be23 70537ff99879 0a1a5d963338 3034eb5f0b24 b173991a73c5 43a101c7c366 ac338788eb6b 01b1b3429a3e a731c43e91b4 59c7ac25ec60 2832fb250de4 4a866170fbcd a71bacdb2549 7d188697b79e 8461328b6c46 e33c818b8700 bbc5c6742ef4 1746b4030a12 8a3149edd073 52a7b4c6e4dc 74344fd58e14 84b81a40f623|Tekste matyti tai, ką aprašo skaitytojas, bet be teisininko neaišku, ar tai klaida, ar sąmoningas sprendimas.
2fa17543314f|Tikėtina, kad turėjo būti cituojama Reglamento 2019/1111 47 straipsnio 1 dalis; pats reglamentas netikrintas.
f11ab16dfed2|Tekstas, atrodo, nukopijuotas iš 43 straipsnio 9 dalies.
a50fef02133b|Nuoroda netiksli, bet prasmė aiški.
7d6717cc5767|Vienur minimas pilnametis, kitur 21 metų amžius; gali būti sąmoningai.
aa5eac6d79ff 29d181193692|„Iki 50 procentų“ galima suprasti dvejopai.
12e42471515a 8de51ad5a5fc b4d2cde328e9 29ef4812a195 2e8e9102b34c 6d83ae4820c1 ab55d911b04f b4ac1144c48c c9e71c738a22|Senasis 1994 m. Akcinių bendrovių įstatymas; registras jį tebelaiko galiojančiu, nors jį pakeitė naujas. Klaida yra, bet poveikio nebėra.
d48c629d8ef4|37 straipsnio 1 dalies 36 punktas cituoja 8 ir 9 punktus, o nutarimą priima pagal 10 punktą; tikėtina, kad nuoroda paslinkusi.
3dec2b028017 98b48b57dc2c 36ed34e07529 918e4161b8a7 e8b4b5c4a45d|Straipsnis į dalis nesuskirstytas, o nuoroda mini dalį. Vieta suprantama, klaida maža.
59a983a39aa6 acfe215213e5|Tikėtina, kad praleistas žodis „ar“ prieš „šios dalies 2 punkte“.
0e379ac6f3b8|Konfiskavimo sąraše praleista 6 dalis, nors panašus 79^ straipsnis ją įtraukia; gali būti sąmoningai.
ba6793e333b5|Atrodo, kad sukeisti 1 ir 2 punktai.
9d4abba5c64c 2cbec2a39e2a 4a367a62143b 7c5b675f2775 908b94b1c518|Klaida Visagino atominės elektrinės koncesijos sutartyje, kurią patvirtino įstatymas; sutartis neįsigaliojo.
c7664deb59bf|Istorinis 1922 m. įstatymas.
2abfa5f2d470|Terminas ankstesnis už pakeitimo įstatymo datą; senas įgyvendinimo įstatymas, poveikio nebėra.
ad7d5105ed43|Skiriasi viena raidė to paties seno akto pavadinime.
6e619e7c57c2|Praleistas jungtukas „ar“; prasmė aiški.
e9c73eeb7498 e054e48ff029|Gynybos štabą nustatęs 15 straipsnis panaikintas, bet pats štabas kariuomenės struktūroje gali tebebūti; tai reikia patikrinti.
3aac8960b223|35 straipsnio 1 dalyje draudimo lošti nėra – tik žaidėjo teisė prašyti ribojimų; kuri vieta turėta omenyje, neaišku.
7781e1f0bf7b 2c3b30fa26ca b17d1f7c6527 ebd3f4e0018c ef1a5b62310b 13de32cf64ad d1763737a3d6 61c0a1ad0871|Registras paliko ir panaikinto, ir naujo straipsnio antraštę tuo pačiu numeriu; panaikintasis pažymėtas, todėl suprantama.
91762c913e4a|Nuostatą Konstitucinis Teismas pripažino prieštaraujančia Konstitucijai; 1998 m. biudžetas, poveikio nebėra.
ad8821716cb6|Pareigą Konstitucinis Teismas pripažino prieštaraujančia Konstitucijai, registro pastaba tai rodo; laikinasis 2010 m. įstatymas.
fc29e87142ce|Nepasakyta, nuo kada taikomas 1,3 procento dydis; pradžią galima suprasti iš 2 punkto pabaigos.
47477da2a7ee|Apibrėžime penki principai, o straipsnyje keturi: du sujungti į vieną.
32495d932e99 a745451744fc|Socialinio draudimo fondo biudžeto lentelėje rezervo likutis neišplaukia iš eilučių; tikėtina, kad jos neužpildytos.
cb284078565b 87050b7ab2bf 635d0101730b|Lentelės sudedamosiose eilutėse įrašyti nuliai, nors bendra suma ne nulis; tikėtina, kad eilutės neužpildytos.
9d1ddb258475|Viename priede suma 6717586, 1 straipsnyje ir kitame priede 6782586; gali būti, kad priedas apima ne viską.
3638b51cf524|Gauti ir pervesti asignavimai skiriasi (303 900 ir 290 800); gali būti skirtingų laikotarpių.
54ed742c5127|Prie skaičiaus yra išnaša (*), kuri gali skirtumą paaiškinti.
7cb409577ce4|Tikėtina, kad skaičius 4 944 priklauso ankstesnei eilutei, kurioje jo nėra.
d217b9973199|Pirmoje sakinio dalyje minimas nukentėjusysis, antroje jo vietoje – nepilnametis vaikas.
""")
put(DOUBT, """
4f0d7f598f9d fd1239bbf607 a76194ccc231 82bf7f157d9f d76e9af81cf7 a7bae3c91f5c f453f4a08813 cdf71cdd3254 5b3c4e8ec862 b5cf425fdf05 ce6cd14ebb4d 02a5be6f454e 7259a8fb4159 da4ba4b3a889 cc7ba0de3859 3dd4506dc54e bd6f05421991 976a91325c12 89b7b5d7daee 1470928ed880 3862a2441b4d c36f0dfe674e 62538c160a62 fdb0d079e995 9775f422b856 ab21574eab23 654cafbd3410 573739ffb3c3 ae45994e4e63 41800f0e223f 33f7a009b1a4 967808d454a4 b673ac897046 0f423d0205ef 92d34893596e 8d4285306815 99541ea36a73 b2ae44f1745f 569fbeba1274 a0ea1513a22c 9e97ac2c9c8f|Tekstą galima suprasti ir be prieštaravimo; reikia teisininko.
382cf49d7ffc e5c7a4ffbdb8|3 punktas („20 ir daugiau“) rodo, kad „iki“ čia reiškia „neįskaitant“.
24f97ce878a1|Skirtumą gali paaiškinti apvalinimas iki 100 eurų.
49bccb125ed3 57c7c02886dd 99273184927d|Pereinamoji nuostata cituoja ankstesnę įstatymo redakciją.
9fb0fe4b803b|Brūkšnys prieš skaičių greičiausiai yra skyrybos ženklas, ne minusas.
895222ce0740|Žodis nekartojamas: antrą kartą minimas Seimo kancleris. Bet 3 dalies sąraše Seimo kanclerio nėra.
316b4b0b2aa5|Sakinys nerangus, bet antroji dalis kalba apie filialus kitoje valstybėje narėje.
f215464ac468|Frazė kartojama, bet antroji gali reikšti dukterinių bendrovių dukterines bendroves.
ee97d3b067ff|Skiriasi registro kortelės ir paties įstatymo pavadinimas.
d1b8dea5a869|Sakinys nerangus, bet pareiga pranešti suprantama.
438d460dd2a4|Neaišku, ar „priežiūros institucija“ čia yra Lietuvos bankas.
58fc85dfb020|Depozitoriumas sprendžia tik tada, kai valdymo įmonė nebegali; 33 straipsnio tvarka gali būti taikoma panašiai.
6733f9f77018|„Lietuvos Respublikos pensija“ galėjo būti tikra senosios sistemos pensijos rūšis.
93423674a32f|2 punktas gali būti išimtis, kai pareiškėjas pats pasirenka nacionalinę instituciją.
""")
put(NO, """
fd6e71b771b8 4360313e6e12 09fbdc020318 f428544ab698 1b8c7ad09f63 99741f48253b b98f2462fffc f206b5f6549c 3a283b61fa19 9a320d272302 3fa597186a3f 94fc909d2686 7ed414b7b08f 555285c5ceb8 3a710180cee8 a0d7b4b5a008 086849c98f79 e719951e86c3 82a90caa0013 68ad6af685e8 c3eadc963a67 7811f79ce28c a2bea94c689e 7bdd622df289 1c81cc47f3f7 a4e268d7f38c 5db31d2f45c6 5fd70eac9696 b56df3dcef9b|Perskaičius visą vietą, nuostatos viena kitai neprieštarauja.
472cc880d160 20bc1422c0b9|Nurodytos aktų priėmimo datos teisingos.
fe43832fe4f6|X^2 skyrius taikomas tik ekstremaliosios situacijos metu.
28ca68afcbed|Tai sąlyga, kurią turi atitikti bankas, kaip ir ES direktyvoje.
e53fa28f50de 15d04258ef07 3b09aa418091 b1e74963debf|Įprasta įsigaliojimo nuostata; nurodyti straipsniai tada galiojo.
f5fc4b83dcb5|„Kitas asmuo“ yra tas, kuris turi kitas licencijas.
4acaad2674a8|Tai du atskiri atvejai.
2ee9d0d0f2fc|Tai atskiri sąrašo punktai.
b5dbf6d867b8|Nurodytas skirsnis yra.
009a27599f12|Specialus pereinamasis terminas.
1ff747aa7ef2|Išimtis tam atvejui, kai standarto nėra.
c4f13f3b4bb6|Viena norma apie šaunamąjį ginklą, kita – apie prievartą apskritai.
cb60d3697aaf|Viena norma apie tiesioginę žalą, kita – apie atgręžtinį reikalavimą.
7920ea5e9b0f|Preambulė pakeista 2021 m. viduryje, todėl 2021 m. kovo dokumentas joje galimas.
6ce7965fc51c|Įstatymą 2004 m. pasirašė tuometis Prezidentas; 2011 m. priimta nauja redakcija, registras palieka pirmąjį parašą.
0c4016f6d229 0fe321bf255a|Sakinys taisyklingas: „patekti“ – patekimą į karines teritorijas reglamentuojančių aktų nustatyta tvarka.
be00764f398a|Sakinys taisyklingas: deleguojama delegavimą reglamentuojančių aktų nustatytomis sąlygomis.
7c50b2fe1529|„Ši“ yra Komisija, minima ankstesniame sakinyje.
135c16ff9a4e|Sakinys taisyklingas: „ne mažiau kaip pusė komiteto narių“ tinka abiem jo dalims.
7c0947490641|Tai išimtis: perbalsuojama net ir pradėjus svarstyti kitą klausimą.
b33fee410960|Turima omenyje narys, komandiruotas vienas arba išvykęs vienas.
d033f84fdfee|Sakinys taisyklingas: terminą pratęsia teismo pirmininkas arba, kai negali tik dalis teisėjų, likę teisėjai.
b30830492fe4 febe0d648ae8|Tokia straipsnio antraštė yra įprasta.
95fe8dd13729|Programas sudaro tas pats teisingumo ministras, įvardytas sakinio pabaigoje.
5bcacdb18121|Komisiją sudaro tas pats prezidiumas, įvardytas sakinio pabaigoje.
329ff4f3e7fb|Sakinys taisyklingas.
26b1462c7a88|Sakinys ilgas, bet taisyklingas.
fb73ab8b8575|Kvota – senasis ikiteisminio tyrimo pavadinimas.
4b85ae9d9299|Perkama iš „elektros energijos iš atsinaujinančių išteklių gamintojo“ – sakinys taisyklingas.
f1c7e5ea6a99|„Kuri kurioje nors kitoje valstybėje“ – taisyklinga.
5c91820e5556|Sakinys taisyklingas.
3802f7c61168|Sakinys taisyklingas: auditorius teikia su auditu susijusius paaiškinimus.
93496cfc06f0|Sakinys taisyklingas: leidimai neišduodami upėse ir į sąrašą įrašytuose telkiniuose.
407ca447b0c9|Pažymėjimą išduoda Centras, o tvarką nustato ministras.
08a00da8526a|Kalbama apie pažymėjimus, kuriuos išdavė kitos valstybės narės.
f9e62dc2c44c|Kalbama apie į sąrašą įrašytus rinkėjus.
32062e3eac15|„Neveiksni kredito sutartis“ yra teisės terminas.
4ac0a5497660|„Dalyvumo lygis“ yra teisės terminas, pakeitęs darbingumo lygį.
920e5e68ad68|Kalbama apie išvežti skirtus metalus; jungtuko nereikia.
0f37b7840cee|Kalbama apie laivų kapitonus, išskyrus užsienio karo laivų kapitonus.
648d8bba65a0|Teismas priteisia tik žalą būtent tada, kai pirkėjas laikėsi atidėjimo taisyklių ir sutartis galioja.
2affc5a91e0f|Cituojama Baudžiamojo proceso kodekso X dalis; kodeksas taip ir suskirstytas.
330419c13afb|Kalbama apie mėlynosios kortelės turėtojo šeimos narį.
0f77dd08b108|Sąrašas – turinčiųjų teisę organizuoti lošimus; vartojamas vienodai.
8af02b272f2c|2 dalies pradžia tekste yra; ją nutraukė registro pastaba.
a1cbe3e0a29b|Tai registro žyma, ne įstatymo tekstas.
a081cc9daa7b|Ši dalis įsigalioja anksčiau už visą įstatymą, kaip ir parašyta 1 dalyje.
""")

# wording check of 2026-12-16: findings withdrawn after another look at the whole article, and strong reports that did not become findings
put(NO, """
1a4bb9356c13|1 dalis apibūdina patį narį, 2 dalis – jo narystės pabaigą; nuoroda teisinga.
dc27f84d56df|14^5 straipsnio 3 dalyje terminas yra: iki 6 mėnesių.
5376d47fd92f|72^21 straipsnio 2 dalis duomenis išvardija; nuoroda teisinga.
5abfcbddfb86|23 straipsnio 1 dalies 2 punktas kalba būtent apie trečiosios valstybės patronuojančiosios įmonės ataskaitą.
9e19fb51a77e|1949 m. data priklauso konvencijoms; toks oficialus protokolo pavadinimas.
99dd799622f0|Straipsnis galioja: Seimas jį pakeitė 2025 m. gruodžio 23 d. įstatymu Nr. XV-738.
9bd163b0339e|Tai viena tvarka: Komisija pateikia išvadą, o galutinį pritarimą duoda Vyriausybė (12 straipsnio 22 dalies 2 punktas).
977fc057e128|Sakinys taisyklingas: „su į sąrašą įtrauktais subjektais“.
31d5b0957a6a 41d98d911d9e bfbeaf412666 19e2a7b54996 2183ffb28a50 b5f66f017909 b369c743c4a0|Nurodytas straipsnis įstatyme yra; skaitytojas jo nematė, nes registro tekste sugadintas antraštės indeksas.
5b16b2d1cd74|230 straipsnio 1 dalis tuos siūlytojus nurodo.
88fbd54bba0d 78533bf9f5a7|Tai 1993 m. statuto dalis, kurioje priimti tik kai kurie straipsniai, todėl numeracijos tarpai įprasti.
""")
put(DOUBT, """
1412b050a0c5|27 straipsnis taip pat mini įgytas teises, todėl nuoroda gali būti teisinga.
39634414265e|45 straipsnio 13 dalis gali būti speciali taisyklė ne profesinės tarnybos vadams.
661f758d0ad0 95848e52ff8d|42 straipsnio medaliai į 4 straipsnio valstybės apdovanojimų sąrašą neįtraukti, todėl gali būti atskira rūšis.
d00838ec9d4f 4b7ea3316bf2 2f276982b0b2 8e0fc1e2577b db3a47c8d2e2|„Sprendimas“ gali būti bendras žodis, apimantis ir nutartį.
2d4975bbeb98|51 straipsnis – bendra taisyklė, 52 – papildoma; gali būti, kad 51 nurodytas sąmoningai, kaip ir ES direktyvoje (direktyva netikrinta).
00bf07eb4525|Sąrašas nerangus, bet suprantamas: 2–4 punktai pratęsia 1 punkto sakinį.
4b467f4fbd35 5664077e82f0|Galima suprasti, kad iš 3 metų praktikos bent 2 turi vadovauti auditorius.
94566432df30|Šaunamajam ginklui taisyklė gali būti sąmoningai griežtesnė.
52ccf8701bb9 f544f652fb1f|Skirtumas – 100 eurų; tikėtina, kad tai apvalinimas.
75479e043cd1|Skirtumą gali sudaryti kitos rezervo sumos; iš lentelės neaišku.
ada61380f7b7|„Piniginės lėšos“ nebūtinai reiškia grynuosius.
""")

put(NO, """
95f91d074b98 8e06a9b56151 2b12616ef108|Skirtumas tiksliai lygus ankstesnių metų skolai, nurodytai 5 straipsnyje: pinigų srautuose ji yra, metų pajamose – ne.
47603449c8c3 b9271f542569 414df319b0cc|34^11 straipsnis įstatyme yra; registro tekste sugadintas tik jo antraštės indeksas.
""")
put(DOUBT, """
94adb1897166 fda05822395f faf1ba1cb06e fed40e863e60 d28bc24e38d7 3a6f5aedc83e e1d4473f02fe 3cc500eeabe7 dad20e8f162b a6ca3b689eb9 3f974df8663d 66b011df5bdb 3dc522f74d63|Praėjęs vykdymo terminas; tokios nuostatos įstatymuose paprastai paliekamos, poveikis mažas.
9ff5323d685b|Registro žymoje pavartotas esamasis laikas; nuostata panaikinta.
672d442edd3d|2 dalis gali būti 1 dalies išimtis.
9bbcefd4b5ea|Kasos apyvartos lėšos ir metų pabaigos likutis gali būti skirtingi dydžiai.
""")
put(LIKELY, """
ec6150d26ccb e38a203817d5 4f8ee628a532 e5e207f1db2e 1c659b18c2f4 5c15c4c303e3 dea3e57b5db6 7fc87dc59981 22e3a2b34904 0b5ca21812b4 dc46acacebe8|Klaida Visagino atominės elektrinės koncesijos sutartyje, kurią patvirtino įstatymas; sutartis neįsigaliojo.
490d21a71ff5 66f4e6a6523a|Registras paliko ir panaikintą, ir galiojantį punktą tuo pačiu numeriu; panaikintasis pažymėtas, todėl suprantama.
7a7756cbc5dd 7d9b892cb3af 1251e54de07f|Rašybos klaida; prasmė aiški.
""")

# reports about a place that was already a numbered finding: report -> words that name the finding on the page
ON_PAGE = """1288469ac889 16c28d937709 29377b7d664a acfd19fa1142 49c284a9e824 e5ea4a0e9162 5b2cfdc05d3d 2d7a761e2acf 7bd113cd3556 bbd66e37eee8 d58c9207c70f 78a9f1ec71d6 e852fc040357 068e8a47bb76
1bd675b5429a 69cc36e0e0b6 febb76ac18f7 f9af79791115 220efdab02ae 97c47bc7a125 f34395b26cc5 4a523dc19d58 8b58efcc4da8 60f99c24a331 ae84a8cd5c6f ec3f449a0322 3fef5368eee7 af1c7489dd6e cec78989881b d83735b3df3f 800679fa853b 3a4907aaf376 d8834188e5de be673a17877d d3106242f193 cbd30468d8e0""".split()
