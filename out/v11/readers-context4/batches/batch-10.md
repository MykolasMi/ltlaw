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

## LIETUVOS RESPUBLIKOS SAUGAUS EISMO AUTOMOBILIŲ KELIAIS ĮSTATYMO NR. VIII-2043 10, 25, 27 IR 28 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Citing article, whole:
2 straipsnis. 25 straipsnio pakeitimas
Pakeisti 25 straipsnį ir jį išdėstyti taip:
„25 straipsnis. Bendrieji reikalavimai motorinėms transporto priemonėms ir priekaboms
1. Lietuvos Respublikoje viešajame eisme leidžiama dalyvauti tik techniškai tvarkingoms motorinėms transporto priemonėms ir (ar) priekaboms, išskyrus KET numatytus atvejus. Vieną parą dalyvauti viešajame eisme nustatyta tvarka ir tik Lietuvos Respublikos teritorijoje leidžiama laikinaisiais valstybinio registracijos numerio ženklais paženklintoms motorinėms transporto priemonėms ir (ar) priekaboms, kurių savininkai (valdytojai) yra apsidraudę transporto priemonių valdytojų civilinės atsakomybės privalomuoju draudimu ir sumokėję valstybės nustatytus su transporto priemone ar su jos dalyvavimu viešajame eisme susijusius mokesčius.
2. Dalyvauti viešajame eisme Lietuvos Respublikoje leidžiama nustatyta tvarka įregistruotoms motorinėms transporto priemonėms ir (ar) priekaboms, kurių privalomoji techninė apžiūra atlikta ir galioja (įskaitant transporto priemones, turinčias leidimą nuvykti į transporto priemonių techninės apžiūros įmonę privalomosios techninės apžiūros atlikti) ir kurių valdytojai yra apsidraudę transporto priemonių valdytojų civilinės atsakomybės privalomuoju draudimu ir sumokėję valstybės nustatytus su transporto priemone ar su jos dalyvavimu viešajame eisme susijusius mokesčius.
3. Viešajame eisme dalyvaujančių motorinių transporto priemonių ir (ar) priekabų reikiamą techninę būklę, registravimą ir transporto priemonių valdytojų civilinės atsakomybės privalomąjį draudimą užtikrina transporto priemonės valdytojas.
4. Draudžiama dalyvauti viešajame eisme motorinėms transporto priemonėms, kurios pritaikytos eismui kairiąja kelio puse ir (ar) turi vairą dešinėje pusėje, taip pat priekaboms, kurios pritaikytos eismui kairiąja kelio puse, išskyrus motorines transporto priemones, kurios:
>>> 1) buvo įregistruotos Lietuvos Respublikoje iki 1993 m. gegužės 1 d.;
2) pripažintos istorinėmis motorinėmis transporto priemonėmis;
3) pagal konstrukciją ir įrangą yra skirtos specialioms darbo funkcijoms atlikti;
4) turi pagal susisiekimo ministro ar jo įgaliotos institucijos nustatytus reikalavimus numatytoje vietoje įrengtą netiesioginio matymo įrangą, skirtą vairuotojo priekiniam matomumui pagerinti, – periskopinius priekinio vaizdo veidrodžius, taip pat kamerą su monitoriumi, kurie galėtų filmuoti ir rodyti eismą šviesiuoju ir tamsiuoju paros metu ir kai blogas matomumas. Šios transporto priemonės taip pat privalo turėti šias eismo saugumą užtikrinančias priemones: eismui dešiniąja kelio puse pritaikytus šviesos prietaisus ir šoninius galinio vaizdo veidrodžius. Keleivius vežančių autobusų bent vienos keleiviams laipinti skirtos durys privalo būti dešinėje pusėje. Krovininiai automobiliai, kurių didžiausioji leidžiamoji masė didesnė kaip 7 500 kg ir kurie skirti ir suprojektuoti vežti ne daugiau kaip aštuonis keleivius, neįskaitant vairuotojo, privalo tam numatytose vietose turėti įrengtą papildomą netiesioginio matymo įrangą, skirtą vairuotojo matomumui pagerinti, – eismui dešiniąja kelio puse pritaikytus plataus stebėjimo kampo ar (ir) artimo vaizdo veidrodžius.
5. Dalyvauti viešajame eisme leidžiama laikinai (iki 90 dienų per vienus metus) Lietuvos Respublikoje esančioms užsienio valstybėje įregistruotoms motorinėms transporto priemonėms, kurios pritaikytos eismui kairiąja kelio puse ir (ar) turi vairą dešinėje pusėje, taip pat priekaboms, kurios pritaikytos eismui kairiąja kelio puse.
6. Motorinėms transporto priemonėms ir (ar) priekaboms, sugadintoms eismo ar kitokio įvykio metu, kai motorinės transporto priemonės neatitinka techninių reikalavimų (deformuotas statramstis ar lonžeronas, ar rėmas, vairo ar stabdžių sistemos, ar pakaba ir (ar) kai suveikė oro pagalvių sistema), o priekabos negali būti tempiamos, nustatyta tvarka panaikinamas privalomosios techninės apžiūros dokumentų galiojimas. Po atkuriamojo motorinės transporto priemonės ir (ar) priekabos remonto patvirtinus, kad transporto priemonė yra tinkamai suremontuota ir yra žmonių sveikatai bei saugumui nepavojinga, ji vėl gali dalyvauti viešajame eisme tik nustatyta tvarka panaikinus draudimą dalyvauti viešajame eisme.
7. Panaikinti motorinių transporto priemonių ir (ar) priekabų privalomosios techninės apžiūros dokumentų galiojimą turi teisę:
1) policijos pareigūnai;
2) Valstybinės kelių transporto inspekcijos prie Susisiekimo ministerijos pareigūnai – motorinių transporto priemonių ir (ar) priekabų, kurių didžiausioji leidžiamoji masė didesnė kaip 3 500 kg, arba motorinių transporto priemonių, kurios skirtos ir suprojektuotos vežti daugiau kaip aštuonis keleivius, neįskaitant vairuotojo;
3) muitinės įstaigų pareigūnai – motorinių transporto priemonių ir (ar) priekabų, kurios pritaikytos neteisėtam prekių (daiktų) gabenimui.
8. Transporto priemonėje draudžiama įrengti greitį matuoti trukdančias priemones ir daiktus.
9. Pradedantiesiems vairuotojams draudžiama vairuoti motorines transporto priemones, kurios pritaikytos eismui kairiąja kelio puse ir (ar) turi vairą dešinėje pusėje.“

### xfc75b4306a4
Tool says: a time limit has passed.
Details: terminas 1993-05-01 ankstesnis už priėmimo datą 2016-12-15 | limit: 1993-05-01, adopted: 2016-12-15
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS SAUGAUS EISMO AUTOMOBILIŲ KELIAIS ĮSTATYMO NR. VIII-2043 10, 25, 27 IR 28 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

---

## Lietuvos Respublikos reglamentuojamų profesinių kvalifikacijų pripažinimo įstatymas
Citing article, whole:
31 straipsnis. Bendrosios praktikos slaugytojų įgytos teisės
1. Taikant bendrąsias įgytų teisių taisykles bendrosios praktikos slaugytojams, šio įstatymo 21 straipsnyje nurodyta veikla turi apimti visišką atsakomybę už paciento slaugymo planavimą, organizavimą ir administravimą.
2. Lietuvos Respublikos kompetentinga institucija pripažįsta slaugos formalios kvalifikacijos įrodymą, kuris:
1) buvo išduotas Lenkijoje slaugytojams, kurie anksčiau nei 2004 m. gegužės 1 d. baigė rengimą, neatitinkantį šio įstatymo 29 straipsnio 3 dalyje nustatytų būtiniausių rengimo reikalavimų, ir
2) yra patvirtintas bakalauro diplomu, kuris buvo gautas pagal specialią tobulinimo programą, nurodytą:
a) 2004 m. balandžio 20 d. Akto, kuriuo iš dalies keičiamas „Aktas „Dėl slaugytojo ir akušerio profesijų ir kitų teisės aktų“ dalinio pakeitimo“, 11 straipsnyje (2004 m. Lenkijos Respublikos oficialusis leidinys Nr. 92, 885 pozicija, 2007 m. Lenkijos Respublikos oficialusis leidinys Nr. 176, 1237 pozicija) ir 2004 m. gegužės 11 d. Sveikatos apsaugos ministro reglamente „Dėl slaugytojų ir akušerių, turinčių vidurinės mokyklos baigimo pažymėjimą (brandos egzaminai – matura) ir baigusių medicinos licėjų ir medicinos profesines mokyklas, kuriuose mokoma slaugytojo ir akušerio profesijų, išsamių studijų reikalavimų“ (2004 m. Lenkijos Respublikos oficialusis leidinys Nr. 110, 1170 pozicija, ir 2010 m. Lenkijos Respublikos oficialusis leidinys Nr. 65, 420 pozicija) arba
b) 2011 m. liepos 15 d. Įstatymo „Dėl slaugytojo ir akušerio profesijų“ 52 straipsnio 3 dalyje (2011 m. Lenkijos Respublikos oficialusis leidinys Nr. 174, 1039 pozicija) ir 2012 m. birželio 14 d. Sveikatos apsaugos ministro reglamente „Dėl slaugytojų ir akušerių, turinčių vidurinės mokyklos baigimo pažymėjimą (brandos egzaminai – matura) ir baigusių medicinos vidurinius arba aukštesniuosius mokymus, kuriuose mokoma slaugytojo ir akušerio profesijų, išsamių aukštojo mokymo kursų reikalavimų“ (2012 m. Lenkijos Respublikos oficialusis leidinys, 770 pozicija), siekiant patikrinti, ar atitinkamo slaugytojo žinios ir kompetencijos prilygsta slaugytojų, turinčių kvalifikaciją, kuri Lenkijai išvardyta šio įstatymo 3 priedo 3.2.2 papunktyje, žinioms ir kompetencijoms.
3. Rumunijos bendrosios praktikos slaugytojų kvalifikacijai taikomos tik šio straipsnio 4 dalies nuostatos dėl įgytų teisių.
4. Lietuvos Respublikos kompetentinga institucija kaip pakankamą įrodymą pripažįsta valstybių narių piliečių, kurie dalyvavo bendrosios praktikos slaugytojų rengimuose Rumunijoje ir kurių rengimas neatitinka šio įstatymo 29 straipsnio 3 dalyje nustatytų būtiniausių rengimo reikalavimų, toliau nurodytus bendrosios praktikos slaugytojo formalios kvalifikacijos įrodymus:
1) bet kurį iš toliau nurodytų bendrosios praktikos slaugytojo formalios kvalifikacijos įrodymų su sąlyga, kad kartu su tuo įrodymu pateikiamas pažymėjimas, kuriame nurodyta, jog tos valstybės narės piliečiai bent trejus metus iš eilės per penkerius metus iki tokio pažymėjimo išdavimo dienos faktiškai ir teisėtai užsiėmė bendrosios praktikos slaugytojo veikla Rumunijoje, įskaitant visiškos atsakomybės už pacientų slaugymo veiklos planavimą, organizavimą ir vykdymą, prisiėmimą:
>>> a) „Certificat de competențe profesionale de asistent medical generalist“ pažymėjimą, kuris įgytas „școală postliceală“ po vidurinio ugdymo, patvirtinant, kad rengimas prasidėjo iki 2007 m. sausio 1 d.;
>>> b) „Diplomă de absolvire de asistent medical generalist“ su trumpalaikėmis aukštojo mokslo studijomis, patvirtinant, kad rengimas prasidėjo iki 2003 m. spalio 1 d.;
>>> c) „Diplomă de licență de asistent medical generalist“ su ilgalaikėmis aukštojo mokslo studijomis, patvirtinant, kad rengimas prasidėjo iki 2003 m. spalio 1 d.;
>>> 2) bet kurį iš šios dalies 1 punkto b ir c papunkčiuose nurodytų bendrosios praktikos slaugytojo formalios kvalifikacijos įrodymų su sąlyga, kad kartu su tuo įrodymu pateikiamas šis formalios kvalifikacijos, įgytos pagal specialią tobulinimo programą, įrodymas: „Diplomă de licență“, nurodytas nacionalinio švietimo ministro ir sveikatos apsaugos ministro 2014 m. rugpjūčio 11 d. bendrojo įsakymo Nr. 4317/943/2014 dėl specialiosios pirminio rengimo tobulinimo programos, skirtos bendrosios praktikos slaugytojams (po vidurinio ugdymo ir aukštojo mokslo absolventams), įgijusiems kvalifikaciją iki 2007 m. sausio 1 d., patvirtinimo (2014 m. rugpjūčio 26 d. Rumunijos oficialusis leidinys Nr. 624) 3 straipsnio 2 dalyje, kartu su diplomo priedu, kuriame nurodyta, kad studentas užbaigė specialią tobulinimo programą;
>>> 3) bet kurį iš formalios kvalifikacijos po vidurinio ugdymo įrodymų, nurodytų nacionalinio švietimo ministro įsakymo Nr. 5114/2014 dėl specialiosios pirminio rengimo tobulinimo programos, skirtos bendrosios praktikos slaugytojams (po vidurinio ugdymo absolventams), įgijusiems kvalifikaciją iki 2007 m. sausio 1 d., organizavimo, vykdymo ir užbaigimo metodikos patvirtinimo (2015 m. sausio 6 d. Rumunijos oficialusis leidinys Nr. 5) 4 straipsnyje, jeigu kartu su tuo įrodymu pateikiamas šis formalios kvalifikacijos, įgytos pagal specialią tobulinimo programą, įrodymas: „Certificat de revalorizare a competenţelor profesionale“, nurodytas nacionalinio švietimo ministro ir sveikatos apsaugos ministro 2014 m. rugpjūčio 11 d. bendrojo įsakymo Nr. 4317/943/2014 3 straipsnio 1 dalyje ir 3 priede bei nacionalinio švietimo ministro įsakymo Nr. 5114/2014 16 straipsnyje.
KETVIRTASIS SKIRSNIS
GYDYTOJAI ODONTOLOGAI

### x5be41271e8e
Tool says: a time limit has passed.
Details: terminas 2007-01-01 ankstesnis už priėmimo datą 2008-04-03 | limit: 2007-01-01, adopted: 2008-04-03
Adopted / register number of the citing law: Lietuvos Respublikos reglamentuojamų profesinių kvalifikacijų pripažinimo įstatymas

### x4a289ef7a06
Tool says: a time limit has passed.
Details: terminas 2003-10-01 ankstesnis už priėmimo datą 2008-04-03 | limit: 2003-10-01, adopted: 2008-04-03
Adopted / register number of the citing law: Lietuvos Respublikos reglamentuojamų profesinių kvalifikacijų pripažinimo įstatymas

### x0cecc5b68bc
Tool says: a time limit has passed.
Details: terminas 2003-10-01 ankstesnis už priėmimo datą 2008-04-03 | limit: 2003-10-01, adopted: 2008-04-03
Adopted / register number of the citing law: Lietuvos Respublikos reglamentuojamų profesinių kvalifikacijų pripažinimo įstatymas

### x16e838907f1
Tool says: a time limit has passed.
Details: terminas 2007-01-01 ankstesnis už priėmimo datą 2008-04-03 | limit: 2007-01-01, adopted: 2008-04-03
Adopted / register number of the citing law: Lietuvos Respublikos reglamentuojamų profesinių kvalifikacijų pripažinimo įstatymas

### xccce5223e09
Tool says: a time limit has passed.
Details: terminas 2007-01-01 ankstesnis už priėmimo datą 2008-04-03 | limit: 2007-01-01, adopted: 2008-04-03
Adopted / register number of the citing law: Lietuvos Respublikos reglamentuojamų profesinių kvalifikacijų pripažinimo įstatymas

---

## Lietuvos bankas 2015-04-23 nutarimas Nr. 03-63: Dėl Draudimo ir perdraudimo įmonių nuosavų lėšų skaičiavimo nuostatų patvirtinimo
Citing article, whole:
>>> išleisti iki 2015 m. sausio 18 d.;

### xbf81c6aa74d
Tool says: a time limit has passed.
Details: terminas 2015-01-18 ankstesnis už priėmimo datą 2015-04-23 | limit: 2015-01-18, adopted: 2015-04-23
Adopted / register number of the citing law: Lietuvos bankas 2015-04-23 nutarimas Nr. 03-63: Dėl Draudimo ir perdraudimo įmonių nuosavų lėšų skaičiavimo nuostatų patvirtinimo

---

## Lietuvos Respublikos mokesčio už aplinkos teršimą įstatymas
Citing article, long: the part in question whole, the rest shortened:
9 straipsnis. Mokesčio apskaičiavimas, deklaravimas ir sumokėjimas
1. Mokesčio mokėtojai aplinkos ministro nustatyta tvarka vykdo iš stacionariųjų taršos šaltinių išmestų į aplinką teršalų, mobiliuosiuose taršos šaltiniuose Lietuvos Resp […]
2. Mokestis už aplinkos teršimą ir nuslėptą taršą apskaičiuojamas aplinkos ministro nustatyta tvarka.
3. Mokestis už aplinkos teršimą apskaičiuojamas:
1) iš stacionariųjų taršos šaltinių išmestą į aplinką teršalų kiekį, kuris nustatomas pagal instrumentinio matavimo, kai jį privaloma atlikti vadovaujantis teisės aktuose […]
TAR pastaba. 9 straipsnio 3 dalies 1 punkto nuostatos taikomos apskaičiuojant ir deklaruojant 2023 metų ir vėlesnių metų mokestinio laikotarpio mokestį už aplinkos teršim […]
2) iš stacionariųjų taršos šaltinių išmestą į aplinką leidime nustatytą taršos normatyvą viršijantį teršalo kiekį dauginant iš mokesčio tarifo, nurodyto šio įstatymo 2 pr […]
3) mobiliųjų taršos šaltinių, išskyrus oro transporto priemones, skirtas keleiviams ir kroviniams vežti, ir žemės ūkio veiklai naudojamus ne keliais judančius mechanizmus […]
4) oro transporto priemonių, skirtų keleiviams ir kroviniams vežti, atliktų kilimo ir tūpimo ciklų skaičių dauginant iš tarifo, nurodyto šio įstatymo 5 priede, ir indeksa […]
5) Lietuvos Respublikos vidaus rinkai tiektą gaminių kiekį, kuris mažinamas proporcingai įvykdytai gaminių atliekų naudojimo ir (ar) perdirbimo užduoties daliai, dauginan […]
6) Lietuvos Respublikos vidaus rinkai tiektą pripildytų pakuočių kiekį, kuris mažinamas proporcingai įvykdytai pakuočių, išskyrus kombinuotas, plastikines ir PET pakuotes […]
TAR pastaba: 9 straipsnio 3 dalies 6 punkto nuostatos taikomos apskaičiuojant ir deklaruojant 2025 metų ir vėlesnių mokestinių laikotarpių mokestį už aplinkos teršimą.
7) Lietuvos Respublikos vidaus rinkai tiektą ir nesusigrąžintą pripildytų daugkartinių pakuočių kiekį, kai neįvykdoma visa aplinkos ministro nustatyta surinkimo ir daugka […]
8) sąvartyne šalintų atliekų kiekį dauginant iš tarifo, nurodyto šio įstatymo 8 priede, ir indeksavimo koeficiento.
4. Mokestis už aplinkos teršimą, išskyrus mokestį už aplinkos teršimą iš žemės ūkio veiklai naudojamų ne keliais judančių mechanizmų, sumokamas ir mokesčio už aplinkos te […]
5. Mokestis už aplinkos teršimą iš žemės ūkio veiklai naudojamų ne keliais judančių mechanizmų apskaičiuojamas ir sumokamas šia tvarka:
1) mokestis už aplinkos teršimą iš žemės ūkio veiklai naudojamų ne keliais judančių mechanizmų apskaičiuojamas šio įstatymo 6 priede nustatytą tarifą dauginant iš tarifo  […]
2) registruojant žemės ūkio veiklai naudojamus ne keliais judančius mechanizmus mokestis už aplinkos teršimą iš žemės ūkio veiklai naudojamų ne keliais judančių mechanizm […]
3) keičiantis žemės ūkio veiklai naudojamo ne keliais judančio mechanizmo valdytojui, išskyrus atvejus, kai keičiamas žemės ūkio veiklai naudojamo ne keliais judančio mec […]
4) mokestis už aplinkos teršimą iš žemės ūkio veiklai naudojamų ne keliais judančių mechanizmų sumokamas į Valstybinės mokesčių inspekcijos surenkamąją sąskaitą;
5) nesumokėjus mokesčio už aplinkos teršimą iš žemės ūkio veiklai naudojamų ne keliais judančių mechanizmų, jie neregistruojami Registre ir nekeičiami Registro duomenys;
6) mokesčio už aplinkos teršimą iš žemės ūkio veiklai naudojamų ne keliais judančių mechanizmų apskaičiavimo ir sumokėjimo fakto patikrinimą vykdo valstybės įmonė Žemės ū […]
7) valstybės įmonė Žemės ūkio duomenų centras teikia Valstybinei mokesčių inspekcijai mokesčiui už aplinkos teršimą administruoti reikalingą informaciją.
8) Neteko galios nuo 2025-07-01
6. Aplinkos ministras ir Valstybinės mokesčių inspekcijos viršininkas tvirtina mokesčio už aplinkos teršimą, išskyrus mokestį už žemės ūkio veiklai naudojamus ne keliais  […]
7. Nesumokėtas mokestis už aplinkos teršimą sumokamas arba išieškomas, delspinigiai skaičiuojami, permokėta mokesčio suma grąžinama Mokesčių administravimo įstatymo nusta […]
8. Mokestis už nuslėptą taršą apskaičiuojamas:
1) mokesčio mokėtojui, kuris netvarkė privalomos teršalų išmetimo į aplinką apskaitos, – išmestą į aplinką teršalo kiekį, kuris nustatomas leidime nustatytą teršalo kiekį […]
2) mokesčio mokėtojui, kuris nuslėpė faktinį iš stacionariųjų taršos šaltinių į aplinką išmestą teršalo kiekį, – nuslėptą teršalo kiekį, bet ne didesnį už leidime nustaty […]
3) mokesčio mokėtojui, kuris nuslėpė leidime nustatytą metinį normatyvą ir (ar) didžiausią leidžiamą momentinę ar paros vidutinę teršalo koncentraciją ir (ar) vienkartinį […]
5) mokesčio mokėtojui, kuris nuslėpė degalų kiekį, sunaudotą mobiliųjų taršos šaltinių, išskyrus žemės ūkio veiklai naudojamus ne keliais judančius mechanizmus, eksploatu […]
6) mokesčio mokėtojui, kuris nuslėpė oro transporto priemonių kilimo ir tūpimo ciklų skaičių, – nuslėptą kilimo ir tūpimo ciklų skaičių dauginant iš tarifo, nurodyto šio  […]
7) mokesčio mokėtojui, kuris nuslėpė sąvartyne šalintų atliekų kiekį, – nuslėptą sąvartyne šalintų atliekų kiekį dauginant iš tarifo, nurodyto šio įstatymo 8 priede, iš i […]
8) mokesčio mokėtojui, kuris nuslėpė Lietuvos Respublikos vidaus rinkai tiektų gaminių ir (ar) pripildytų pakuočių kiekį, kai mokesčio mokėtojas aplinkos ministro nustaty […]
9) mokesčio mokėtojui, kuris nuslėpė Lietuvos Respublikos vidaus rinkai tiektų gaminių ir (ar) pripildytų pakuočių kiekį, kai mokesčio mokėtojas nevykdė gaminių ir (ar) p […]
10) mokesčio mokėtojui, kuris nurodė fiktyvų (neegzistuojantį) atliekų tvarkytojo ir (ar) gamintojų ir importuotojų organizacijos tariamai išrašytą gaminių ir (ar) pakuoč […]

### 2659df35d999
Tool says: a number is skipped.
Details: 
Adopted / register number of the citing law: Lietuvos Respublikos mokesčio už aplinkos teršimą įstatymas

---

## Lietuvos Respublikos sveikatos draudimo įstatymas
Citing article, whole:
12 straipsnis. Centralizuotai apmokamų vaistų ir medicinos pagalbos priemonių išlaidų kompensavimas iš Privalomojo sveikatos draudimo fondo biudžeto
>>> ¶1 Centralizuotai apmokamų vaistų ir medicinos pagalbos priemonių sąrašą tvirtina sveikatos apsaugos ministras, įvertinęs Valstybinės ligonių kasos nuomonę. Centralizuotai apmokamų vaistų ir medicinos pagalbos priemonių išlaidų kompensavimo tvarką nustato sveikatos apsaugos ministras, įvertinęs Valstybinės ligonių kasos ir Privalomojo sveikatos draudimo tarybos nuomones.

### e1e5b0d6a28e
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Privalomojo sveikatos draudimo taryba“, kuri paskutinį teisės aktą registre priėmė 2002-04-23
Register: „Privalomojo sveikatos draudimo taryba“ adopted 36 acts, the first 1999-02-11, the last 2002-04-23.
Adopted / register number of the citing law: Lietuvos Respublikos sveikatos draudimo įstatymas

---

## Lietuvos Respublikos Konstitucinio Teismo įstatymas
Citing article, whole:
25 straipsnis. Pranešimas apie išankstinio tyrimo rezultatus
¶1 Atlikęs išankstinį tyrimą ir reikalingus parengiamuosius veiksmus, teisėjas surašo pažymą su pasiūlymais ir praneša apie ją:
>>> 1) Konstitucinio Teismo pirmininkui, siūlydamas priimti prašymą ar paklausimą ir pradėti rengti bylą Konstitucinio Teismo posėdžiui šio įstatymo 27 straipsnio nustatyta tvarka, jeigu prašymas ar paklausimas yra žinybingas Konstituciniam Teismui ir atitinka kitus šio įstatymo reikalavimus;
>>> 2) Konstitucinio Teismo pirmininkui, siūlydamas sugrąžinti prašymą ar paklausimą pareiškėjui, jeigu medžiaga atitinka šio įstatymo 70 ir 81 straipsniuose nurodytas sąlygas;
3) Konstitucinio Teismo tvarkomajam posėdžiui, siūlydamas priimti sprendimą atsisakyti nagrinėti prašymą ar paklausimą, jeigu medžiaga atitinka šio įstatymo 69 ir 80 straipsniuose nurodytas sąlygas.
>>> ¶2 Spręsdamas šio straipsnio pirmosios dalies 1 ir 2 punktuose nurodytus klausimus, Konstitucinio Teismo pirmininkas priima potvarkius. Jei dėl minėtų klausimų tarp teisėjo ir Konstitucinio Teismo pirmininko kyla nesutarimų, tokie klausimai perduodami svarstyti ir spręsti Konstitucinio Teismo tvarkomajam posėdžiui.

### 64ca8c91ed62
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“, kuri paskutinį teisės aktą registre priėmė 2013-12-04
Register: „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“ adopted 583 acts, the first 2003-11-10, the last 2013-12-04.
Adopted / register number of the citing law: Lietuvos Respublikos Konstitucinio Teismo įstatymas

### 2cfcdb4d42ff
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“, kuri paskutinį teisės aktą registre priėmė 2013-12-04
Register: „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“ adopted 583 acts, the first 2003-11-10, the last 2013-12-04.
Adopted / register number of the citing law: Lietuvos Respublikos Konstitucinio Teismo įstatymas

### b2f8680424db
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“, kuri paskutinį teisės aktą registre priėmė 2013-12-04
Register: „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“ adopted 583 acts, the first 2003-11-10, the last 2013-12-04.
Adopted / register number of the citing law: Lietuvos Respublikos Konstitucinio Teismo įstatymas

---

## Lietuvos Respublikos diplomatinės tarnybos įstatymo įgyvendinimo įstatymas
Citing article, whole:
3 straipsnis. Lietuvos Respublikos Aukščiausiosios Tarybos Prezidiumo suteikti diplomatiniai rangai
>>> ¶1 Lietuvos Respublikos Aukščiausiosios Tarybos Prezidiumo suteikti diplomatiniai rangai prilyginami Respublikos Prezidento suteikiamiems diplomatiniams rangams.

### 89aa31e29c58
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos Aukščiausiosios Tarybos Prezidiumas“, kuri paskutinį teisės aktą registre priėmė 1992-11-18
Register: „Lietuvos Respublikos Aukščiausiosios Tarybos Prezidiumas“ adopted 455 acts, the first 1980-09-24, the last 1992-11-18.
Adopted / register number of the citing law: Lietuvos Respublikos diplomatinės tarnybos įstatymo įgyvendinimo įstatymas

---

## Lietuvos Respublikos Seimo statutas
Citing article, whole:
136 straipsnis. Įstatymo projekto registravimas ir veiksmai jį užregistravus
>>> 1. Visi Seimui teikiami įstatymų projektai ir pasiūlymai, projekto lydimieji dokumentai registruojami Seimo posėdžių sekretoriate ir skelbiami Seimo interneto svetainėje.
2. Dėl užregistruoto įstatymo projekto Seimo kanceliarijos Teisės departamentas ne vėliau kaip per 7 darbo dienas nuo gavimo dienos pateikia išvadas, ar tas projektas atitinka Konstituciją, įstatymus, teisėkūros principus ir teisės technikos taisykles, taip pat ar kartu pateikti dokumentai atitinka šio statuto reikalavimus. Jeigu įstatymo projektas didelis, Seimo kanceliarijos Teisės departamento direktorius gali kreiptis į Seniūnų sueigą dėl išvadų pateikimo termino pratęsimo.
3. Įstatymo projektas, kurį teikia Seimo nariai, Respublikos Prezidentas ar piliečiai, siunčiamas Teisingumo ministerijai, kad ši pateiktų išvadas, ar tas projektas atitinka Europos Sąjungos teisę. Teisingumo ministerija turi pateikti savo išvadas ne vėliau kaip per 10 darbo dienų nuo projekto gavimo dienos.
>>> 4. Visos Seime svarstant įstatymo projektą parengtos naujos projekto redakcijos, dėl įstatymo projekto gautos išvados ir pasiūlymai pateikiami Seimo posėdžių sekretoriatui, šis juos registruoja ir pažymi, kas pateikė.

### 629db773fc01
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos Seimo posėdžių sekretoriatas“, kuri paskutinį teisės aktą registre priėmė 2012-06-15
Register: „Lietuvos Respublikos Seimo posėdžių sekretoriatas“ adopted 131 acts, the first 2008-05-28, the last 2012-06-15.
Adopted / register number of the citing law: Lietuvos Respublikos Seimo statutas

### f685104b9c0c
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos Seimo posėdžių sekretoriatas“, kuri paskutinį teisės aktą registre priėmė 2012-06-15
Register: „Lietuvos Respublikos Seimo posėdžių sekretoriatas“ adopted 131 acts, the first 2008-05-28, the last 2012-06-15.
Adopted / register number of the citing law: Lietuvos Respublikos Seimo statutas

---

## LIETUVOS RESPUBLIKOS PAREIGŪNŲ IR KARIŲ VALSTYBINIŲ PENSIJŲ ĮSTATYMO NR. I-693 1, 3, 6, 7, 12 IR 16 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Citing article, whole:
6 straipsnis. 16 straipsnio pakeitimas
1. Pakeisti 16 straipsnio 1 dalį ir ją išdėstyti taip:
„1. Asmenims, nestojusiems tarnauti arba nepriimtiems į Lietuvos Respublikos vidaus reikalų, vidaus tarnybos, valstybės saugumo, krašto apsaugos, prokuratūros sistemų, Specialiųjų tyrimų tarnybos, Kalėjimų departamento ar jam pavaldžių įstaigų bei valstybės įmonių pareigūnus ir karius, muitinės, Vadovybės apsaugos tarnybos pareigūnus, pareigūnų ir karių valstybinės pensijos šio įstatymo nustatyta tvarka neskiriamos.“
2. Pakeisti 16 straipsnio 3 dalį ir ją išdėstyti taip:
„3. Asmenims, priimtiems tarnauti Lietuvos Respublikos vidaus reikalų, vidaus tarnybos, valstybės saugumo, krašto apsaugos, prokuratūros sistemose, Specialiųjų tyrimų tarnybos, Kalėjimų departamento, jam pavaldžių įstaigų bei valstybės įmonių pareigūnais ir kariais, muitinės, Vadovybės apsaugos tarnybos pareigūnais, tarnybos laikui pensijai skirti prilyginami šie laikotarpiai, buvę iki 1995 m. sausio 1 d.:
1) faktinis tarnybos kitų valstybių ginkluotosiose pajėgose, pasienio tarnyboje, vidaus reikalų ir kitose tarnybose (išskyrus tarnybą naikintojų būriuose ir batalionuose) laikas iki 1990 m. kovo 11 d. ir faktinis tarnybos SSRS vidaus reikalų ministerijos vidaus kariuomenės padaliniuose, vykdžiusiuose Lietuvos Respublikos teritorijoje veikusių pataisos reikalų sistemos įstaigų apsaugą ir kontrolę, Lietuvoje veikusių SSRS karinių komisariatų pašauktų asmenų prievartinės būtinosios karinės tarnybos SSRS ginkluotosiose pajėgose, pasienio tarnyboje, vidaus reikalų ir kitose tarnybose laikas po 1990 m. kovo 11 d., jeigu asmuo už jį negauna kitos valstybės pensijos;
2) darbo policijoje (milicijoje), Valstybės sienos apsaugos tarnyboje, vidaus tarnybos, valstybės saugumo, krašto apsaugos ir prokuratūros sistemose laikas Darbo sutarties įstatymo pagrindais, jeigu vėliau tos pareigos priskirtos pareigūno ar kario pareigoms;
3) darbo laikas, išdirbtas profesionaliosios priešgaisrinės apsaugos padalinių vadovais, gaisrininkais, gaisrininkais vairuotojais Darbo sutarties įstatymo pagrindais, jeigu vėliau šie darbuotojai buvo paskirti sukarintos priešgaisrinės apsaugos pareigūnais;
4) tarnybos Lietuvos Respublikos vadovybės apsaugos tarnyboje ir Lietuvos Respublikos Aukščiausiosios Tarybos Apsaugos skyriuje laikas;
5) tarnybos Lietuvos Respublikos valstybės institucijose ar įstaigose, kuriose tarnyba organizuota statutiniais pagrindais, laikas, nenurodytas šios dalies 2 ir 3 punktuose;
6) viena tarnybos ar darbo diena Lietuvos Respublikos krašto apsaugos departamento struktūriniuose padaliniuose nuo 1990 m. balandžio 25 d. iki 1991 m. rugpjūčio 23 d., Valstybės saugumo departamento prie Lietuvos Respublikos Vyriausybės sistemoje nuo 1990 m. kovo 26 d. iki 1991 m. rugpjūčio 23 d., Lietuvos Respublikos vadovybės apsaugos tarnyboje nuo 1990 m. balandžio 11 d. iki 1990 m. birželio 7 d. ir Lietuvos Respublikos Aukščiausiosios Tarybos Apsaugos skyriuje nuo 1990 m. birželio 8 d. iki 1991 m. rugpjūčio 23 d. – skaičiuojama kaip trys tarnybos dienos;
>>> 7) asmenims, pradėjusiems tarnauti ar dirbti Lietuvos Respublikos krašto apsaugos sistemoje, ir asmenims, pradėjusiems tarnauti ar dirbti Lietuvos Respublikos Aukščiausiosios Tarybos Apsaugos skyriuje iki 1991 m. gruodžio 31 d., taip pat Valstybės saugumo departamente prie Lietuvos Respublikos Vyriausybės nuo 1990 m. kovo 26 d. iki 1991 m. gruodžio 2 d. ir Lietuvos Respublikos nacionalinio saugumo tarnyboje nuo 1991 m. gruodžio 2 d. iki 1991 m. gruodžio 31 d., – 80 procentų iki šio laiko turėto darbo stažo;
>>> 8) mokymosi aukštosiose, specialiosiose vidurinėse, aukštesniosiose Lietuvos Respublikos policijos (vidaus reikalų), saugumo ir karo bei analogiškose kitų užsienio valstybių mokyklose laikas. Į tarnybos laiką pensijai skirti taip pat įskaitoma pusė mokymosi kitose aukštosiose, aukštesniosiose ir specialiosiose vidurinėse mokyklose laiko, jeigu tarp mokslo baigimo ir stojimo į tarnybą nepraėję 3 mėnesiai. Į 3 mėnesių terminą neįskaičiuojamas ligos, nėštumo ir gimdymo atostogų (moterims, kurios neturėjo teisės į nėštumo ir gimdymo atostogas, – laikotarpis, apimantis 70 kalendorinių dienų iki gimdymo ir 56 kalendorines dienas po gimdymo (komplikuoto gimdymo atveju arba gimus dviem ar daugiau vaikų – 70 kalendorinių dienų), taip pat iki 1995 m. sausio 1 d. prievolės būdu atliktos tikrosios krašto apsaugos tarnybos ar dalyvavimo kariniuose mokymuose laikas.“

### x9646e38a3d7
Tool says: a time limit has passed.
Details: terminas 1991-12-31 ankstesnis už priėmimo datą 2020-05-07 | limit: 1991-12-31, adopted: 2020-05-07
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS PAREIGŪNŲ IR KARIŲ VALSTYBINIŲ PENSIJŲ ĮSTATYMO NR. I-693 1, 3, 6, 7, 12 IR 16 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

### x710687cfed8
Tool says: a time limit has passed.
Details: terminas 1995-01-01 ankstesnis už priėmimo datą 2020-05-07 | limit: 1995-01-01, adopted: 2020-05-07
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS PAREIGŪNŲ IR KARIŲ VALSTYBINIŲ PENSIJŲ ĮSTATYMO NR. I-693 1, 3, 6, 7, 12 IR 16 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

---

## Lietuvos Respublikos prokuratūros įstatymas
Citing article, whole:
50 straipsnis. Prokurorų atostogos
1. Prokurorui suteikiamos 20 darbo dienų kasmetinės atostogos. Prokurorui, vienam auginančiam vaiką iki keturiolikos metų arba neįgalų vaiką iki aštuoniolikos metų, taip pat prokurorui, kuris pripažintas neįgaliuoju, suteikiamos 25 darbo dienų kasmetinės atostogos.
2. Prokurorui, turinčiam daugiau kaip penkerių metų tarnybos prokuroru stažą, už kiekvienus paskesnius tarnybos prokuroru metus suteikiama 1 darbo diena papildomų atostogų, tačiau bendra kasmetinių atostogų ir papildomų atostogų už tarnybos prokuroru stažą trukmė negali būti ilgesnė kaip 40 darbo dienų.
3. Prokurorams kasmetinės atostogos suteikiamos šio Įstatymo ir Darbo kodekso nustatyta tvarka.
4. Neteko galios nuo 2023-01-01.
5. Tarnybinio būtinumo atvejais atšaukti prokurorą jo sutikimu iš kasmetinių ir papildomų atostogų gali generalinis prokuroras (jo pavaduotojas). Nepanaudotos atostogos prokurorui suteikiamos kitu laiku Darbo kodekso nustatyta tvarka.
6. Prokurorui gali būti suteikiamos šios tikslinės atostogos:
1) nėštumo ir gimdymo;
2) tėvystės;
3) vaikui prižiūrėti;
4) kūrybinės;
5) nemokamos;
6) persikėlimo.
7. Prokuroro prašymu dėl šeiminių ar kitų svarbių priežasčių per vienerius metus gali būti suteikiamos ne ilgesnės kaip vieno mėnesio nemokamos atostogos.
8. Nėštumo ir gimdymo atostogos, tėvystės atostogos, atostogos vaikui prižiūrėti, kūrybinės atostogos suteikiamos Darbo kodekso nustatyta tvarka.
9. Prokurorui, kuris po pirmo teigiamo tarnybos įvertinimo yra ištarnavęs dvejus metus, vieną kartą per penkerius metus generalinis prokuroras gali suteikti ne ilgesnes kaip vienerių metų kūrybines atostogas. Kūrybinių atostogų metu prokurorui paliekamos eitos pareigos, tačiau darbo užmokestis nemokamas.
10. Prokurorui, keičiančiam gyvenamąją vietą dėl perkėlimo į kitas pareigas kitoje vietovėje, skiriama iki 5 darbo dienų persikėlimo atostogų ir už šį laikotarpį mokamas darbo užmokestis. Jei prokuroras perkeltas į kitas pareigas dėl tarnybinio būtinumo, jo ir jo šeimos turėtos persikėlimo išlaidos kompensuojamos Vyriausybės nustatyta tvarka.
>>> 11. Generaliniam prokurorui atostogas suteikia Respublikos Prezidentas.

### bd6bb91c3adb
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos generalinis prokuroras“, kuri paskutinį teisės aktą registre priėmė 2013-11-13
Register: „Lietuvos Respublikos generalinis prokuroras“ adopted 82 acts, the first 1999-12-29, the last 2013-11-13.
Adopted / register number of the citing law: Lietuvos Respublikos prokuratūros įstatymas

---

## Lietuvos Respublikos Konstitucinio Teismo įstatymas
Citing article, whole:
84 straipsnis. Konstitucinio Teismo aktų ir Konstitucinio Teismo pirmininko pranešimų paskelbimas ir įsigaliojimas
>>> ¶1 Konstitucinio Teismo nutarimai, sprendimai dėl Konstitucinio Teismo nutarimo išaiškinimo, taip pat Konstitucinio Teismo pirmininko pranešimai dėl ginčijamo akto galiojimo sustabdymo ir dėl sustabdyto akto galiojimo atnaujinimo oficialiai skelbiami Teisės aktų registre Teisėkūros pagrindų įstatymo nustatyta tvarka.
>>> ¶2 Šio straipsnio pirmojoje dalyje nurodyti Konstitucinio Teismo aktai ir Konstitucinio Teismo pirmininko pranešimai įsigalioja jų oficialaus paskelbimo Teisės aktų registre dieną.
¶3 Atsižvelgdamas į konkrečias bylos aplinkybes, Konstitucinis Teismas gali nustatyti kitą, vėlesnę, Konstitucinio Teismo nutarimo, kuriuo tam tikras teisės aktas (jo dalis) pripažintas prieštaraujančiu Konstitucijai ar įstatymams, paskelbimo datą.
¶4 Konstitucinio Teismo išvados ir kiti Konstitucinio Teismo aktai skelbiami Konstitucinio Teismo interneto svetainėje ir įsigalioja jų paskelbimo Konstitucinio Teismo interneto svetainėje dieną.
¶5 Prireikus Konstitucinis Teismas leidžia savo nutarimų, išvadų ir sprendimų rinkinius, kitus leidinius.
>>> ¶6 Konstitucinio Teismo pirmininkas kiekvienais metais ne vėliau kaip iki kovo 31 dienos paskelbia praėjusių metų Konstitucinio Teismo veiklos pranešimą, kuriame apžvelgiamos išnagrinėtos bylos, gautų prašymų priimtinumo praktika, tarptautinio bendradarbiavimo ir kitos veiklos aktualijos.

### 998523353124
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“, kuri paskutinį teisės aktą registre priėmė 2013-12-04
Register: „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“ adopted 583 acts, the first 2003-11-10, the last 2013-12-04.
Adopted / register number of the citing law: Lietuvos Respublikos Konstitucinio Teismo įstatymas

### 81eb359a98d4
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“, kuri paskutinį teisės aktą registre priėmė 2013-12-04
Register: „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“ adopted 583 acts, the first 2003-11-10, the last 2013-12-04.
Adopted / register number of the citing law: Lietuvos Respublikos Konstitucinio Teismo įstatymas

### 23154cd65379
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“, kuri paskutinį teisės aktą registre priėmė 2013-12-04
Register: „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“ adopted 583 acts, the first 2003-11-10, the last 2013-12-04.
Adopted / register number of the citing law: Lietuvos Respublikos Konstitucinio Teismo įstatymas

---

## Lietuvos Respublikos valstybės kontrolės įstatymas
Citing article, whole:
28 straipsnis. Darbo užmokestis
1. Valstybės kontrolės darbuotojų darbo užmokestį, apmokėjimo tvarką ir sąlygas nustato šis ir kiti įstatymai. Valstybės kontrolės darbuotojams Lietuvos Respublikos valstybės ir savivaldybių įstaigų darbuotojų darbo apmokėjimo ir komisijų narių atlygio už darbą įstatymas netaikomas.
>>> 2. Valstybės kontrolierius nustato Valstybės kontrolės darbuotojų darbo apmokėjimo sistemą.
>>> 3. Valstybės kontrolieriaus ir valstybės kontrolieriaus pavaduotojų darbo užmokesčio dydžiai nustatyti Lietuvos Respublikos valstybės pareigūnų darbo užmokesčio įstatyme.
4. Valstybės kontrolės darbuotojo, išskyrus šio straipsnio 3 dalyje nurodytus darbuotojus, pareiginė alga nustatoma taikant ne mažesnį kaip šio straipsnio 6 dalyje nurodytai pareigybei nustatytą pareiginės algos koeficientą arba iš šio straipsnio 7 dalyje nurodytų pareigybių grupei darbo apmokėjimo sistemoje nustatyto pareiginės algos pastoviosios dalies koeficientų intervalo. Valstybės kontrolės darbuotojų pareiginės algos pastovioji dalis negali viršyti valstybės kontrolieriui nustatyto darbo užmokesčio.
5. Pareiginės algos koeficiento vienetas yra Lietuvos Respublikos pareiginės algos (atlyginimo) bazinio dydžio nustatymo ir asignavimų darbo užmokesčiui perskaičiavimo įstatyme nustatytas pareiginės algos (atlyginimo) bazinis dydis (toliau – bazinis dydis). Pareiginė alga ar jos pastovioji dalis apskaičiuojama pareiginės algos ar jos pastoviosios dalies koeficientą dauginant iš bazinio dydžio.
6. Administracijos vadovo pareiginė alga nustatoma taikant pareiginės algos koeficientą – ne mažesnį kaip 2,3.
7. Valstybės kontrolės darbuotojų, kurie eina struktūrinio padalinio vadovo ar jo pavaduotojo, ar kito darbuotojo, kuris turi tiesiogiai pavaldžių asmenų, pareigas, pareiginės algos pastoviosios dalies koeficientas negali būti mažesnis kaip 1,42. Valstybės kontrolės darbuotojų, išskyrus Valstybės kontrolės darbuotojus, kurie atlieka ūkinio ir (ar) techninio pobūdžio funkcijas, pareiginės algos pastoviosios dalies koeficientas negali būti mažesnis kaip 0,53. Valstybės kontrolės darbuotojų, kurie atlieka ūkinio ir (ar) techninio pobūdžio funkcijas, pareiginės algos pastoviosios dalies koeficientas negali būti mažesnis kaip 0,49. Šioje dalyje nurodytiems Valstybės kontrolės darbuotojams konkrečius pareiginės algos pastoviosios dalies dydžius nustato valstybės kontrolierius darbo apmokėjimo sistemoje iš konkrečiai pareigybei nustatyto pareiginės algos pastoviosios dalies koeficientų intervalo. Darbo apmokėjimo sistemoje detalizuojami pareiginės algos pastoviosios dalies nustatymo kriterijai (žinojimo ir žinių sudėtingumas, problemų sprendimas, veiklos sudėtingumas, darbo krūvis, atsakomybės lygis, papildomų įgūdžių ar svarbių einamoms pareigoms gebėjimų turėjimas ir pan.).
8. Pareiginės algos kintamosios dalies mokėjimo tvarka ir sąlygos nustatomos Valstybės kontrolės darbuotojų darbo apmokėjimo sistemoje. Pareiginės algos kintamoji dalis negali būti mažesnė kaip 10 procentų ir didesnė kaip 80 procentų pareiginės algos pastoviosios dalies. Pareiginės algos kintamąją dalį sudaro priemokos: už darbą, kai raštu pavedama laikinai atlikti ir kito Valstybės kontrolės darbuotojo darbo funkcijas, arba už darbą, kai yra nukrypimų nuo normalių darbo sąlygų, arba už darbą, kai yra padidėjęs darbų mastas atliekant nustatytas darbo funkcijas neviršijant nustatytos darbo laiko trukmės.
9. Administracijos vadovui pareiginės algos kintamoji dalis nenustatoma.
10. Valstybės kontrolės darbuotojams, išskyrus valstybės kontrolierių, už didelio masto sudėtingus ir reikšmingus valstybei ir visuomenei valstybinius auditus ar už kitus Valstybės kontrolės veiklai reikšmingus rezultatus gali būti skiriama vienkartinė piniginė išmoka. Vienkartinė piniginė išmoka negali viršyti Valstybės kontrolės darbuotojo pareiginės algos, o šio straipsnio 7 dalyje nurodytas pareigas einančių darbuotojų – jiems nustatytos pareiginės algos pastoviosios dalies, ir mokama neviršijant darbo užmokesčiui skirtų lėšų valstybės kontrolieriaus nustatyta tvarka.
11. Valstybės kontrolės darbuotojams už dalyvavimą Europos Sąjungos, tarptautinių organizacijų, užsienio valstybių finansuojamuose paramos teikimo arba Lietuvos vystomojo bendradarbiavimo ir paramos demokratijai projektuose, kuriuose vykdoma su Valstybės kontrolės uždaviniais susijusi veikla, iš Europos Sąjungos, tarptautinių organizacijų, užsienio valstybių lėšų pagal paramos teikimo projektų sutartyse nustatytas sąlygas ir įkainius gali būti mokamos vienkartinės ar periodinės išmokos, neįskaičiuojamos į šio straipsnio 3, 6, 7 ir 8 dalyse nustatytą Valstybės kontrolės darbuotojų darbo užmokestį. Už laiką, kurį Valstybės kontrolės darbuotojas dalyvauja šioje dalyje nurodytuose paramos teikimo arba Lietuvos vystomojo bendradarbiavimo ir paramos demokratijai projektuose ir už kurį gauna išmokas iš Europos Sąjungos, tarptautinių organizacijų, užsienio valstybių lėšų, skirtų paramos teikimo projektams įgyvendinti, darbo užmokestis iš Valstybės kontrolei skirtų valstybės biudžeto asignavimų Valstybės kontrolės darbuotojui nemokamas.
12. Duomenys apie Valstybės kontrolės darbuotojų darbo užmokestį yra vieši. Šie duomenys teikiami Lietuvos Respublikos teisės gauti informaciją ir duomenų pakartotinio naudojimo įstatymo nustatyta tvarka.

### 6304d9a1de98
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos valstybės kontrolierius“, kuri paskutinį teisės aktą registre priėmė 2013-09-09
Register: „Lietuvos Respublikos valstybės kontrolierius“ adopted 10 acts, the first 2002-02-21, the last 2013-09-09.
Adopted / register number of the citing law: Lietuvos Respublikos valstybės kontrolės įstatymas

### 3e396ef8e069
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos valstybės kontrolierius“, kuri paskutinį teisės aktą registre priėmė 2013-09-09
Register: „Lietuvos Respublikos valstybės kontrolierius“ adopted 10 acts, the first 2002-02-21, the last 2013-09-09.
Adopted / register number of the citing law: Lietuvos Respublikos valstybės kontrolės įstatymas

---

## LIETUVOS RESPUBLIKOS SAUGAUS EISMO AUTOMOBILIŲ KELIAIS ĮSTATYMO NR. VIII-2043 22 STRAIPSNIO PAKEITIMO ĮSTATYMAS
Citing article, whole:
1 straipsnis. 22 straipsnio pakeitimas
1. Papildyti 22 straipsnį nauja 7 dalimi:
>>> „7. Asmenims, iki 2004 m. balandžio 30 d. įgijusiems teisę vairuoti C, D kategorijų transporto priemones, suteikiama teisė Lietuvos Respublikos teritorijoje vairuoti B kategorijos transporto priemones.“
2. Papildyti 22 straipsnį nauja 8 dalimi:
„8. Turintiems teisę vairuoti B, C arba D kategorijų transporto priemones vairuotojams suteikiama teisė vairuoti A kategorijos transporto priemones tik po to, kai jie išlaiko egzaminą.“
3. Buvusias 22 straipsnio 7, 8 ir 9 dalis laikyti atitinkamai 9, 10 ir 11 dalimis.

### x58f7c4f4b08
Tool says: a time limit has passed.
Details: terminas 2004-04-30 ankstesnis už priėmimo datą 2015-12-15 | limit: 2004-04-30, adopted: 2015-12-15
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS SAUGAUS EISMO AUTOMOBILIŲ KELIAIS ĮSTATYMO NR. VIII-2043 22 STRAIPSNIO PAKEITIMO ĮSTATYMAS

---

## Lietuvos Respublikos Seimo statutas
Citing article, whole:
35 straipsnis. Seimo seniūnų sueigos posėdžiai
1. Seimo seniūnų sueigos (toliau – Seniūnų sueiga) posėdžiai sesijos metu vyksta reguliariai specialiai tam paskirtu laiku.
2. Neeiliniai Seniūnų sueigos posėdžiai šaukiami Seimo Pirmininko, Seimo valdybos, Seniūnų sueigos seniūno arba ne mažiau kaip 1/3 Seniūnų sueigos narių reikalavimu. Apie neeilinių posėdžių laiką ir jų darbotvarkę Seniūnų sueigos nariams turi būti pranešta ne vėliau kaip prieš 6 valandas iki Seniūnų sueigos posėdžio pradžios. Šis reikalavimas netaikomas, kai neeiliniai Seniūnų sueigos posėdžiai šaukiami per Seimo posėdžių pertraukas. Šiuo atveju apie šaukiamą neeilinį Seniūnų sueigos posėdį pranešama Seimo posėdyje.
3. Seniūnų sueigos posėdžiams vadovauja seniūnas, kurio pareigas pagal Seniūnų sueigos patvirtintą grafiką kas savaitę pasikeisdami eina frakcijų seniūnai. Pirmosios sesijos pirmajam Seniūnų sueigos posėdžiui vadovauja vyriausias pagal amžių frakcijos seniūnas.
>>> 4. Kai Seniūnų sueigos narys Seimo posėdžių sekretoriatui pateikia prašymą dalyvauti Seniūnų sueigos posėdyje nuotoliniu būdu, Seniūnų sueigos posėdis organizuojamas nuotoliniu būdu. Apie tai nedelsiant elektroninių ryšių priemonėmis turi būti pranešta Seniūnų sueigos nariams ir kitiems posėdžio dalyviams. Šiame nuotoliniu būdu organizuojamame Seniūnų sueigos posėdyje kiti Seniūnų sueigos nariai ir kiti posėdžio dalyviai savo pasirinkimu gali dalyvauti nuotoliniu būdu arba atvykę į Seniūnų sueigos posėdžių salę. Seniūnų sueigos posėdis nuotoliniu būdu organizuojamas mutatis mutandis laikantis šio statuto 186^13 straipsnio 3 dalyje ir 186^14 straipsnyje nustatytų reikalavimų. Šiuo atveju taikomos 186^15 straipsnio nuostatos dėl ginčų nagrinėjimo ypatumų.
5. Šio straipsnio 4 dalyje nurodytas prašymas gali būti pateiktas ne vėliau kaip prieš 24 valandas iki Seniūnų sueigos posėdžio pradžios, o prašymas nuotoliniu būdu organizuoti neeilinį Seniūnų sueigos posėdį – ne vėliau kaip prieš 4 valandas iki neeilinio Seniūnų sueigos posėdžio pradžios.
6. Seniūnų sueigai svarstyti jos kompetencijai priskirtus klausimus gali pasiūlyti ir pateikti Seimo Pirmininkui ar jo įgaliotam Seimo Pirmininko pavaduotojui Seniūnų sueigos nariai, Vyriausybė, taip pat kiti Seimo nariai, teikiantys įstatymų projektus. Pagal šiuos pasiūlymus Seniūnų sueigos posėdžio darbotvarkės projektą sudaro Seimo Pirmininkas ar jo įgaliotas Seimo Pirmininko pavaduotojas. Seniūnų sueigos posėdžių darbotvarkės skelbiamos Seimo interneto svetainėje.
7. Stebėtojų teisėmis Seniūnų sueigos posėdžiuose gali dalyvauti kiti Seimo nariai, Respublikos Prezidento ir Vyriausybės nuolatiniai atstovai. Į Seniūnų sueigos posėdžius gali būti kviečiami ir kiti asmenys.
8. Seniūnų sueigos posėdžiai yra atviri visuomenės informavimo priemonių atstovams. Seniūnų sueigos posėdžiai yra transliuojami Seimo interneto svetainėje, o Seniūnų sueigos posėdžių vaizdo įrašai skelbiami viešai Seimo valdybos nustatyta tvarka. Seniūnų sueigos posėdžio metu daromas garso įrašas. Seniūnų sueigos posėdžių garso įrašai įrašomi į kompiuterines laikmenas ir teisės aktų nustatyta tvarka perduodami į Seimo archyvą.

### bb350b27ea50
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos Seimo posėdžių sekretoriatas“, kuri paskutinį teisės aktą registre priėmė 2012-06-15
Register: „Lietuvos Respublikos Seimo posėdžių sekretoriatas“ adopted 131 acts, the first 2008-05-28, the last 2012-06-15.
Adopted / register number of the citing law: Lietuvos Respublikos Seimo statutas

---

## LIETUVOS RESPUBLIKOS ATSINAUJINANČIŲ IŠTEKLIŲ ENERGETIKOS ĮSTATYMO NR. XI-1375 1, 2, 3, 5, 6, 7, 11, 12, 13^1, 14, 14^1, 15^1, 16, 19, 20, 20^1, 20^2, 22, 22^1,
Citing article, long: the part in question whole, the rest shortened:
28 straipsnis. 38 straipsnio pakeitimas
Pakeisti 38 straipsnį ir jį išdėstyti taip:
„38 straipsnis. Atsinaujinančių išteklių kuro ir kuro iš perdirbtų neatsinaujinančių išteklių atliekų tvarumo ir išmetamųjų šiltnamio efektą sukeliančių dujų kiekio sumaž […]
1. Atsinaujinančių išteklių kuras ir kuras iš perdirbtų neatsinaujinančių išteklių atliekų šio įstatymo 37 straipsnio 1 dalyje nurodytais tikslais turi atitikti šio strai […]
2. Išmetamųjų šiltnamio efektą sukeliančių dujų, susidarančių dėl biodegalų ir skystųjų bioproduktų naudojimo, kiekis, palyginti su išmetamųjų dujų, susidarančių dėl iška […]
>>> 1) mažiausiai 50 procentų, jeigu biodegalai ir transporto sektoriuje naudojamos biodujos ir skystieji bioproduktai pagaminti įrenginiuose, kurie pradėti eksploatuoti iki 2015 m. spalio 5 d.;
>>> 2) mažiausiai 60 procentų, jeigu biodegalai ir transporto sektoriuje naudojamos biodujos ir skystieji bioproduktai pagaminti įrenginiuose, kurie pradėti eksploatuoti nuo 2015 m. spalio 6 d. iki 2020 m. gruodžio 31 d.;
3) mažiausiai 65 procentais, kai biodegalai, transporto sektoriuje naudojamos biodujos ir skystieji bioproduktai pagaminti įrenginiuose, kurie pradėti eksploatuoti nuo 20 […]
4) mažiausiai 70 procentų, kai elektros energija, šilumos ir vėsumos energija pagaminta įrenginiuose, kurie naudoja biomasės kurą ir kurie pradėti eksploatuoti nuo 2021 m […]
3. Išmetamųjų šiltnamio efektą sukeliančių dujų, susidarančių dėl iš atsinaujinančių energijos išteklių pagaminto nebiologinės kilmės kuro ir kuro iš perdirbtų neatsinauj […]
4. Laikoma, kad biodegalų, skystųjų bioproduktų, transporto sektoriuje naudojamų biodujų ir energijos iš atsinaujinančių išteklių gamybos įrenginiai yra pradėti eksploatu […]
5. Šio straipsnio 2 ir 3 dalyje nurodytas išmetamųjų šiltnamio efektą sukeliančių dujų kiekio sumažėjimas dėl biodegalų, transporto sektoriuje naudojamų biodujų, atsinauj […]
6. Biodegalai, skystieji bioproduktai ir biomasės kuras neturi būti pagaminti iš žaliavos, gautos užauginus žaliavai skirtus augalus labai didelės biologinės įvairovės že […]
1) pirmykštis miškas, sengirė ir kitos miškingos vietovės, tai yra miškas ir kitos miškingos vietovės, kuriose auga vietinės rūšys ir nėra aiškiai matomų žmogaus veiklos  […]
2) didelės biologinės įvairovės miškas ir kita medžiais apsodinta žemė, kurioje gausu rūšių ir kuri nėra nuniokota arba kuri Vyriausybės įgaliotos institucijos yra pripaž […]
3) vietovės, nustatytos pagal konkrečios valstybės teisės aktus arba Vyriausybės įgaliotos institucijos pripažintos saugomomis gamtos apsaugos tikslais, arba saugomos vie […]
4) daugiau kaip vieno hektaro didelės biologinės įvairovės natūralios pievos, tai yra pievos, kurios išliktų pievomis ir be žmogaus įsikišimo ir kuriose išlikusi natūrali […]
5) daugiau kaip vieno hektaro didelės biologinės įvairovės nenatūralios pievos, tai yra pievos, kurios neišliktų pievomis be žmogaus įsikišimo ir kurios pasižymi rūšių įv […]
6) viržynai;
7) jeigu šio straipsnio 10 dalies 6 ir 7 punktuose nustatytos sąlygos netenkinamos, šios dalies 1, 2, 4 ir 5 punktai taip pat taikomi biodegalams, skystiesiems bioprodukt […]
7. Biodegalai, skystieji bioproduktai ir biomasės kuras neturi būti pagaminti iš žaliavų, gautų iš žemės, kurioje yra didelės anglies sankaupos, tai yra iš žemės, kuriai  […]
1) šlapžemė, tai yra žemė, kuri nuolat arba didelę metų dalį yra apsemta arba permirkusi;
2) ištisai mišku apaugusi vietovė, tai yra žemė, kurioje daugiau kaip vieno hektaro plote medžiai aukštesni negu 5 metrai, o medžių lajos projekcija apima daugiau kaip 30 […]
3) žemė, kurioje daugiau kaip vieno hektaro plote medžiai aukštesni negu 5 metrai, o medžių lajos projekcija apima nuo 10 iki 30 procentų žemės ploto, arba žemė, kurioje  […]
4) jeigu šio straipsnio 10 dalies 6 ir 7 punktuose nustatytos sąlygos netenkinamos, šios dalies 1 punktas ir šio straipsnio 8 dalis taip pat taikomi biodegalams, skysties […]
8. Šio straipsnio 7 dalies nuostatos netaikomos, jeigu žaliavų gavimo laikotarpiu žemei taikytas toks pat apibūdinimas kaip ir 2008 m. sausio mėnesį.
9. Biodegalai, skystieji bioproduktai ir biomasės kuras neturi būti pagaminti iš žaliavų, užaugintų žemėje, kuri 2008 m. sausio mėnesį buvo durpynas, išskyrus atvejus, ka […]
10. Miško biomasė, naudojama kaip žaliava biodegalams, biomasės kurui ar skystiesiems bioproduktams gaminti, turi būti paruošta teritorijoje, kuriai taikomi teisės aktai  […]
1) miško kirtimų teisėtumą;
2) miško kirtaviečių atkūrimą;
3) vietovių, nustatytų pagal tarptautinius ar konkrečios valstybės teisės aktus arba Valstybinės saugomų teritorijų tarnybos prie Aplinkos ministerijos sprendimu, tarp jų […]
4) kirtimų vykdymą atsižvelgiant į dirvožemio kokybės išlaikymą ir biologinės įvairovės išsaugojimą pagal tvaraus ir subalansuoto miškų ūkio principus, nurodytus Lietuvos […]
5) kad atliekami miško kirtimai išlaikytų ar didintų miško produktyvumą;
6) kad miškai, kuriuose kertama miško biomasė, neaugtų žemėje, kuriai taikomi šio straipsnio 6 dalies 1, 2, 4, 5 ir 6 punktuose, 7 dalies 1 punkte ir 9 dalyje nurodyti ap […]
7) kad biodegalų, skystųjų bioproduktų ir biomasės kuro gamintojai, naudojantys miško biomasę, audito, atliekamo pagal šio įstatymo 37 straipsnio 7 dalį, 39^4 straipsnio  […]
11. Jeigu šio straipsnio 10 dalyje nurodytų teisės aktų ir stebėsenos sistemų nėra, teritorijose, kuriose ruošiama miško biomasė kaip žaliava biomasės kuro, biodegalų ar  […]
1) miško kirtimų teisėtumą;
2) miško kirtaviečių atkūrimą;
3) vietovių, nustatytų pagal tarptautinius ar konkrečios valstybės teisės aktus arba Valstybinės saugomų teritorijų tarnybos prie Aplinkos ministerijos sprendimu, tarp jų […]
4) kirtimų vykdymą atsižvelgiant į dirvožemio kokybės išlaikymą ir biologinės įvairovės išsaugojimą pagal tvaraus ir subalansuoto miškų ūkio principus, nurodytus Miškų įs […]
5) kad atliekami miško kirtimai išlaikytų ar didintų miško produktyvumą.
12. Miško biomasė, naudojama kaip žaliava biomasės kurui, biodegalams ar skystiesiems bioproduktams gaminti, turi būti paruošta teritorijoje ar ekonominės integracijos re […]
1) yra 2015 m. Paryžiaus susitarimo (toliau – Paryžiaus susitarimas) šalis;
2) pagal 1992 m. Jungtinių Tautų bendrąją klimato kaitos konvenciją yra pateikusi numatomus įgyvendinti nacionaliniu lygmeniu nustatomus įpareigojančius veiksmus, kurie a […]
3) pagal Paryžiaus susitarimo 5 straipsnį yra priimti nacionaliniai arba kiti biomasės paruošimą reglamentuojantys teisės aktai, kuriais saugomos ir didinamos anglies san […]
13. Nesant atitikties šio straipsnio 12 dalyje nurodytiems kriterijams, teritorijose, kuriose ruošiama miško biomasė kaip žaliava biomasės kuro, biodegalų ir skystųjų bio […]
14. Nustatant didelę netiesioginio žemės paskirties naudojimo keitimo riziką keliančias pradines žaliavas, kurių auginimo teritorija plečiama į teritorijas, kuriose yra d […]

### x782fb8c9bf2
Tool says: a time limit has passed.
Details: terminas 2015-10-05 ankstesnis už priėmimo datą 2025-06-25 | limit: 2015-10-05, adopted: 2025-06-25
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS ATSINAUJINANČIŲ IŠTEKLIŲ ENERGETIKOS ĮSTATYMO NR. XI-1375 1, 2, 3, 5, 6, 7, 11, 12, 13^1, 14, 14^1, 15^1, 16, 19, 20, 20^1, 20^2, 22, 22^1, 23, 28, 29, 30, 31, 37, 38, 39^1, 39^3,

### xca5f13806e4
Tool says: a time limit has passed.
Details: terminas 2020-12-31 ankstesnis už priėmimo datą 2025-06-25 | limit: 2020-12-31, adopted: 2025-06-25
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS ATSINAUJINANČIŲ IŠTEKLIŲ ENERGETIKOS ĮSTATYMO NR. XI-1375 1, 2, 3, 5, 6, 7, 11, 12, 13^1, 14, 14^1, 15^1, 16, 19, 20, 20^1, 20^2, 22, 22^1, 23, 28, 29, 30, 31, 37, 38, 39^1, 39^3,

---

## Lietuvos Respublikos vaiko teisių apsaugos pagrindų įstatymas
Citing article, whole:


### 3d3c00e67893
Tool says: a number is skipped.
Details: 
Adopted / register number of the citing law: Lietuvos Respublikos vaiko teisių apsaugos pagrindų įstatymas
