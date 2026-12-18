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

## Lietuvos Respublikos aplinkos apsaugos įstatymas
Citing article, whole:
32 straipsnis. Žala aplinkai, aplinkos būklės atkūrimas ir žalos aplinkai atlyginimas
¶1 Pripažįstama, kad žala aplinkai padaryta, jeigu yra tiesioginis ar netiesioginis neigiamas poveikis:
1) palaikomai ar siekiamai išlaikyti rūšių ar buveinių palankiai apsaugos būklei, taip pat biologinės įvairovės, miškų, kraštovaizdžio, saugomų teritorijų būklei;
2) paviršinio ir požeminio vandens ekologinei, cheminei, mikrobinei ir (arba) kiekybinei būklei ir (arba) ekologiniam pajėgumui (potencialui), kaip tai apibūdinta Lietuvos Respublikos vandens įstatyme, taip pat jūros aplinkos būklei, kaip tai apibūdinta Lietuvos Respublikos jūros aplinkos apsaugos įstatyme;
3) žemei, tai yra žemės užteršimas, kai teršalai pasklinda žemės paviršiuje, įterpiami į žemę ar po ja (į žemės gelmes);
4) kitiems aplinkos elementams ar kitoms jų funkcijoms.
¶2 Gamtos išteklių naudotojai ir asmenys, vykdantys ūkinę veiklą, (toliau – ūkio subjektai) privalo imtis visų būtinų priemonių, kad būtų išvengta žalos aplinkai, žmonių sveikatai ir gyvybei, kitų asmenų turtui ir interesams, o padariusieji žalos aplinkai privalo kuo skubiau imtis veiksmų, užtikrinančių teršalų ir (arba) kitokių darančių žalą aplinkai veiksnių skubią kontrolę, sulaikymą, pašalinimą ar kitokį valdymą siekiant sumažinti ar išvengti didesnės žalos aplinkai, neigiamo poveikio žmonių sveikatai ar tolesnio aplinkos elementų funkcijų pablogėjimo. Padariusieji žalos aplinkai asmenys taip pat privalo aplinkos ministro nustatytais atvejais atkurti aplinkos būklę, taikydami aplinkos atkūrimo priemones aplinkos ministro nustatyta tvarka. Tais atvejais, kai žala aplinkai šio įstatymo nustatyta tvarka pripažįstama žala, darančia reikšmingą neigiamą poveikį aplinkai (išskyrus reikšmingą neigiamą poveikį žemei), šią žalą aplinkai padarę asmenys privalo atkurti aplinkos būklę iki pirminės būklės, taikydami aplinkos atkūrimo priemones aplinkos ministro nustatyta tvarka. Tais atvejais, kai žala aplinkai šio įstatymo nustatyta tvarka pripažįstama žala, darančia reikšmingą neigiamą poveikį žemei, šią žalą žemei padarę asmenys privalo atkurti aplinkos būklę iki būklės, kai pašalinama didelė grėsmė, kad žemės užteršimas neigiamai paveiks žmonių sveikatą, taikydami aplinkos atkūrimo priemones aplinkos ministro nustatyta tvarka. Pirminė būklė nustatoma pagal turimą informaciją apie geriausią aplinkos būklę, kuri buvo žalos aplinkai padarymo metu ir kuri būtų buvusi, jeigu žala aplinkai nebūtų padaryta.
¶3 Padariusieji žalos aplinkai asmenys privalo šio įstatymo nustatyta tvarka atlyginti žalą aplinkai ir kitus susijusius nuostolius, nurodytus šio įstatymo 33 straipsnio antrojoje dalyje. Žalos aplinkai ir kitų susijusių nuostolių dydis sumažinamas asmenų savo lėšomis įgyvendintų priemonių, kuriomis buvo atkurta aplinka ar sumažinta padaryta žala, išlaidų dydžiu.
¶4 Žala aplinkai vertinama ir žalos aplinkai atlyginimo dydis apskaičiuojamas pagal aplinkos ministro patvirtintą metodiką, įvertinant pirminę aplinkos būklę (sąlygas), neigiamo poveikio aplinkai reikšmingumą, natūralaus aplinkos atsikūrimo galimybes ir laiką, atliktus veiksmus, užtikrinančius teršalų ir (arba) kitokių darančių žalą aplinkai veiksnių skubią kontrolę, sulaikymą, pašalinimą ar kitokį valdymą siekiant sumažinti ar išvengti didesnės žalos aplinkai, neigiamo poveikio žmonių sveikatai ar tolesnio aplinkos elementų funkcijų pablogėjimo, taip pat pritaikytas aplinkos atkūrimo priemones.
>>> ¶5 Žala natūralioms buveinėms ir saugomoms rūšims nelaikomas Lietuvos Respublikos saugomų teritorijų įstatymo [[24^1 straipsnio 10 ir 11 dalyse]], Lietuvos Respublikos saugomų gyvūnų, augalų ir grybų rūšių įstatymo 14, 16 straipsnių ir 17 straipsnio 2 dalyje nustatyta tvarka iki ūkinės veiklos vykdymo pradžios nustatytas ir įvertintas neigiamas aplinkos ar jos elementų pokytis, atsiradęs dėl neigiamo ūkinės veiklos poveikio, kuriam esant atsakinga institucija leido vykdyti šią ūkinę veiklą.
¶6 Tais atvejais, kai žala aplinkai pripažįstama žala, darančia reikšmingą neigiamą poveikį aplinkai, šią žalą aplinkai padaręs asmuo privalo savo išlaidomis imtis veiksmų, užtikrinančių teršalų ir (arba) kitokių darančių žalą aplinkai veiksnių skubią kontrolę, sulaikymą, pašalinimą ar kitokį valdymą siekiant sumažinti ar išvengti didesnės žalos aplinkai, neigiamo poveikio žmonių sveikatai ar tolesnio aplinkos elementų funkcijų pablogėjimo, ir (arba) aplinkos atkūrimo priemonių aplinkos ministro nustatyta tvarka nepaisant to, kad žalą aplinkai lėmė teršimas, kuris buvo leidžiamas ir atitiko leidimo sąlygas ir teisės aktuose nustatytus aplinkos apsaugos reikalavimus, taikytus teršimo metu. Tais atvejais, kai žala aplinkai nepripažįstama žala, darančia reikšmingą neigiamą poveikį aplinkai, žalos aplinkai atlyginimo dydis neskaičiuojamas ir nereikalaujama jos atlyginti, taip pat nereikalaujama imtis veiksmų, užtikrinančių teršalų ir (arba) kitokių darančių žalą aplinkai veiksnių skubią kontrolę, sulaikymą, pašalinimą ar kitokį valdymą siekiant sumažinti ar išvengti didesnės žalos aplinkai, neigiamo poveikio žmonių sveikatai ar tolesnio aplinkos elementų funkcijų pablogėjimo, ir (arba) aplinkos atkūrimo priemonių, jei žalą aplinkai lėmė teršimas, kuris buvo aiškiai leidžiamas ir visiškai atitiko leidimo sąlygas ir teisės aktuose nustatytus aplinkos apsaugos reikalavimus, taikytus teršimo metu.

Cited law (Lietuvos Respublikos saugomų teritorijų įstatymas): there is no heading „24^1 straipsnis“ in the law today.
Straipsnio „24^1 straipsnis“ antraštės puslapyje NĖRA. Gretimi rasti straipsniai: 23, 24, 25 (iš viso antraščių: 35).

### c6446e9d8b71
Tool says: the cited place does not exist in the other law.
Details: „24^1 straipsnio 10 ir 11 dalyse“ → Lietuvos Respublikos saugomų teritorijų įstatymas 24^1
Reference: „24^1 straipsnio 10 ir 11 dalyse“ at 32 str. 5 d.
COMPLETE list of the article numbers printed on the official page of the cited law (35), read to the end; 24^1 is not among them: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35
Adopted / register number of the citing law: Lietuvos Respublikos aplinkos apsaugos įstatymas

---

## Lietuvos Respublikos viešųjų ir privačių interesų derinimo įstatymas
Citing article, whole:
5 straipsnis. Deklaracijos pateikimas
1. Deklaruojantys asmenys privalo pateikti deklaraciją VTEK nustatyta tvarka elektroninėmis priemonėmis, išskyrus šiame straipsnyje numatytas išimtis.
2. Deklaracijos pateikiamos nedelsiant, bet ne vėliau kaip per 30 kalendorinių dienų, po deklaruojančio asmens išrinkimo, priėmimo ar paskyrimo į pareigas dienos arba po deklaruojančio asmens statuso įgijimo dienos.
3. Asmenys, pretenduojantys dirbti valstybinėje tarnyboje (išskyrus šio straipsnio 4 ir 5 dalyse nurodytus asmenis), kartu su pretendento dokumentais pateikia deklaraciją institucijos ar įstaigos, kurioje pretenduoja dirbti, reikalavimu. Pateikti deklaraciją gali būti reikalaujama, jei pareigoms, į kurias asmuo pretenduoja, priskirtos funkcijos yra susijusios su valstybės ar savivaldybių biudžetų ir valstybės pinigų fondų lėšų valdymu, valstybės ir savivaldybių turto valdymu, naudojimu ir disponavimu juo, administracinių sprendimų rengimu bei priėmimu ar viešųjų paslaugų teikimu.
>>> 4. Kandidatai į Seimo narius, Respublikos Prezidentus, Europos Parlamento narius, savivaldybių tarybų narius deklaraciją pateikia atitinkamai Lietuvos Respublikos Seimo rinkimų įstatymo, Lietuvos Respublikos Prezidento rinkimų įstatymo, Lietuvos Respublikos rinkimų į Europos Parlamentą įstatymo, Lietuvos Respublikos savivaldybių tarybų rinkimų įstatymo nustatytais atvejais per Privačių interesų registrą.
5. Asmenys, kurių duomenys įstatymų nustatyta tvarka yra įslaptinti ir (arba) kurie vykdo žvalgybą, kontržvalgybą arba kriminalinę žvalgybą, arba asmenys, pretenduojantys į šias pareigas, deklaraciją pateikia institucijos ar įstaigos, kurioje eina pareigas ar į kurią pretenduoja, vadovui ar jo įgaliotam asmeniui šios institucijos ar įstaigos nustatyta tvarka ir terminais.
6. Perkančiųjų subjektų pirkimų komisijų nariai, asmenys, perkančiųjų subjektų vadovų paskirti atlikti supaprastintus pirkimus, ir perkančiųjų subjektų atliekamų pirkimų procedūrose dalyvaujantys ekspertai, pirkimo iniciatoriai deklaraciją pateikia arba patikslina iki dalyvavimo pirkimų procedūrose pradžios, joje nurodydami savo pareigas, atliekamas pirkimų procedūrose, ir pagal šio įstatymo 6 straipsnio 1 ir 2 dalis deklaruotinus duomenis. Perkančiųjų subjektų pirkimų komisijų nariai, asmenys, perkančiųjų subjektų vadovų paskirti atlikti supaprastintus pirkimus, perkančiųjų subjektų atliekamų pirkimų procedūrose dalyvaujantys ekspertai, pirkimo iniciatoriai, nepateikę deklaracijos, neturi teisės dalyvauti pirkimų procedūrose ir turi būti atšaukti iš atitinkamų pareigų.
7. Su deklaruojančio asmens pateiktomis VTEK saugomomis deklaracijomis ir Privačių interesų registre tvarkomais duomenimis turi teisę susipažinti Valstybinė mokesčių inspekcija prie Lietuvos Respublikos finansų ministerijos, teisėsaugos, audito, kontrolės institucijos ir kiti asmenys, kurie pagal įstatymus turi teisę susipažinti su tokia informacija.

### 5e4f292265b0
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2022-09-01: Lietuvos Respublikos Prezidento rinkimų įstatymas
Register: the cited law is not in force since 2022-09-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos Prezidento rinkimų įstatymas; būsena – negalioja; priimtas 1992-12-22; įsigaliojo 1992-12-30; nebegalioja nuo 2022-09-01 (https://e-tar.lt/portal/lt/legalAct/TAR.E39827DBDE34). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos viešųjų ir privačių interesų derinimo įstatymas

---

## Lietuvos Respublikos visuomenės informavimo įstatymas
Citing article, long: the part in question whole, the rest shortened:
39 straipsnis. Reklamai, komerciniams audiovizualiniams pranešimams ir pranešimams žiniasklaidai keliami reikalavimai
1. Reklama, komerciniai audiovizualiniai pranešimai turi būti padorūs, teisingi ir aiškiai atpažįstami. Paslėpta reklama, paslėpti komerciniai audiovizualiniai pranešimai […]
2. Visuomenės informavimo priemonėse draudžiami reklama ir komerciniai audiovizualiniai pranešimai, kuriuose:
1) naudojamos pasąmonę veikiančios technologijos;
2) skleidžiama klaidinanti reklama;
3) žeminamas žmogaus orumas;
4) diskriminuojama ar skatinama diskriminuoti dėl amžiaus, lyties, lytinės orientacijos, etninės priklausomybės, rasės, tautybės, pilietybės, kalbos, kilmės, socialinės p […]
5) skatinamas sveikatai ar saugai pavojingas elgesys, taip pat aplinkos apsaugai ypač žalingas elgesys;
6) reklamuojami tabako gaminiai, elektroninės cigaretės ir (ar) jų pildyklės, rūkomieji žoliniai gaminiai, kaip tai nustatyta Tabako, tabako gaminių ir su jais susijusių  […]
7) reklamuojami alkoholio produktai, kaip tai nustatyta Alkoholio kontrolės įstatyme;
8) reklamuojami tik su receptu įsigyjami vaistiniai preparatai, kaip tai nustatyta Farmacijos įstatyme, ar gydytojų skiriamo gydymo paslaugos, išskyrus specialius leidini […]
9) daromas neigiamas poveikis nepilnamečių psichikos sveikatai, fiziniam, protiniam ar doroviniam vystymuisi, kaip tai nustatyta Nepilnamečių apsaugos nuo neigiamo viešos […]
10) reklamuojami azartiniai lošimai, kaip tai nustatyta Azartinių lošimų įstatyme;
11) reklamuojamos loterijos, kaip tai nustatyta Loterijų įstatyme;
12) pažeidžiami kiti bendrieji reikalavimai reklamai, nustatyti Reklamos įstatyme.
3. Reklamos, komercinių audiovizualinių pranešimų užsakovai neturi teisės daryti įtakos viešosios informacijos turiniui, išskyrus jų pačių užsakomos reklamos, komercinio  […]
4. Asmenys, reguliariai vedantys žinių programas, negali dalyvauti nei reklamoje, nei komerciniuose audiovizualiniuose pranešimuose, nei jų įgarsinti.
5. Televizijos reklamai, anonsui, teleparduotuvei ir televitrinai keliami šie reikalavimai:
1) televizijos reklama ir teleparduotuvė turi būti padorios, neklaidinančios, aiškiai atpažįstamos ir atskirtos nuo programos turinio garsinėmis ir (ar) optinėmis, ir (ar […]
2) televizijos reklama, anonsas ar teleparduotuvė negali būti įterpiami į transliuojamas religines apeigas ir religinio pobūdžio programas;
3) televizijos reklama ir teleparduotuvė turi būti įterpiamos į programas sugrupuotos, ne mažiau kaip po dvi televizijos reklamas ir (ar) teleparduotuves viename intarpe. […]
4) televizijos reklamos, teleparduotuvės intarpams skirtas suminis laikas turi sudaryti ne daugiau kaip 20 procentų laiko per laikotarpį nuo 6 iki 18 valandos ir ne daugi […]
5) televitrinos mažiausia nepertraukiama trukmė turi būti ne trumpesnė kaip 15 minučių. Per parą gali būti transliuojamos ne daugiau kaip 8 televitrinos, o jų bendra truk […]
6) sporto ar kitų renginių, kuriuose daromos natūralios pertraukos, transliavimo metu televizijos reklamos ir (ar) teleparduotuvės intarpai turi būti rodomi tik per minėt […]
7) transliuojant televizijos filmus (išskyrus kelių serijų filmus, serialus ir dokumentinius filmus), kinematografijos kūrinius ir žinių programas, televizijos reklama ir […]
8) transliuojant programas vaikams, televizijos reklama gali būti rodoma vieną kartą per kiekvieną programoje nustatytą ne trumpesnį kaip 30 minučių laikotarpį, jeigu num […]
9) įterpti televizijos reklamą ir (ar) teleparduotuvę į retransliuojamas televizijos programas ar atskiras programas draudžiama;
10) vaistinių preparatų teleparduotuvės, taip pat gydytojų skiriamo gydymo paslaugų teleparduotuvės yra draudžiamos.
6. Televizijos reklamai taikomi ir kituose įstatymuose nustatyti reklamos ir jos skleidimo reikalavimai.
7. Kaip laikomasi šio ir kitų įstatymų nustatytų reikalavimų, taikomų reklamai ir komerciniams audiovizualiniams pranešimams, kontroliuoja Valstybinė vartotojų teisių aps […]
8. Šio įstatymo nuostatos, išskyrus šio įstatymo 37 straipsnio 5 dalyje ir šio straipsnio 5 dalies 1 ir 3 punktuose nurodytus atvejus, mutatis mutandis taikomos televizij […]
9. Audiovizualinės žiniasklaidos paslaugų teikėjai ar jų asociacijos turi priimti elgesio (etikos) kodeksus dėl netinkamų komercinių audiovizualinių pranešimų, kurie įter […]
>>> 10. Reikalavimus, keliamus politinei reklamai, jos žymėjimo ir skleidimo visuomenės informavimo priemonėse tvarką nustato Politinių kampanijų finansavimo ir finansavimo kontrolės įstatymas ir kiti teisės aktai.
11. Atsakomybės už klaidinančios ir neleidžiamos lyginamosios reklamos naudojimo ypatumus ir jos taikymo tvarką nustato Reklamos įstatymas.
12. Visuomenės informavimo priemonėje skleidžiant visą ar tik dalį parengto pranešimo žiniasklaidai turi būti laikomasi šių reikalavimų:
1) jeigu pranešimas žiniasklaidai skleidžiamas neatlygintinai, jis žymimas žodžiais „Pranešimas žiniasklaidai“;
2) jeigu pranešimas žiniasklaidai skleidžiamas atlygintinai, jis žymimas žodžiais „Reklama“ arba „Rėmimas“ (pasirinktinai);
3) visais atvejais nurodomas pranešimo žiniasklaidai rengėjas.

### 524851ab0803
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2022-09-01: Lietuvos Respublikos politinių kampanijų finansavimo ir finansavimo kontrolės įstatymas
Register: the cited law is not in force since 2022-09-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos politinių kampanijų finansavimo ir finansavimo kontrolės įstatymas; būsena – negalioja; priimtas 2004-08-23; įsigaliojo 2004-09-10; nebegalioja nuo 2022-09-01 (https://e-tar.lt/portal/lt/legalAct/TAR.CF812DA6E814). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos visuomenės informavimo įstatymas

---

## Lietuvos Respublikos pinigų plovimo ir teroristų finansavimo prevencijos įstatymas
Citing article, whole:
19 straipsnis. Informacijos saugojimas
1. Finansų įstaigos ir kiti įpareigotieji subjektai privalo pildyti šio įstatymo 16 straipsnio 1 dalyje nurodytų pranešimų bei įtartinų piniginių operacijų ir sandorių registracijos žurnalą.
2. Finansų įstaigos privalo pildyti šio įstatymo 9 straipsnio 1 dalies 2–5 punktuose nurodytų kliento atliktų piniginių operacijų žurnalą, išskyrus atvejus, kai finansų įstaigos klientas yra kita finansų įstaiga arba kitos Europos Sąjungos valstybės narės finansų įstaiga.
3. Asmenys, kurie verčiasi ūkine komercine veikla, apimančia prekybą brangakmeniais, tauriaisiais metalais, kilnojamosiomis kultūros vertybėmis, antikvariniais daiktais ar kitu turtu, kurio vertė lygi 10 000 eurų ar ją atitinkančiai sumai užsienio valiuta arba ją viršija, jeigu atsiskaitoma grynaisiais pinigais, privalo pildyti šio įstatymo 9 straipsnio 3 dalyje nurodytų piniginių operacijų žurnalą.
4. Azartinius lošimus organizuojančios bendrovės privalo pildyti šio įstatymo 9 straipsnio 9 dalyje nurodytų asmenų, operacijų ir sandorių registracijos žurnalą.
5. Loterijas organizuojančios bendrovės privalo pildyti šio įstatymo 9 straipsnio 10 dalyje nurodytų asmenų, operacijų ir sandorių registracijos žurnalą.
6. Lietuvos advokatūra privalo pildyti advokatų ar advokatų padėjėjų praneštų jų klientų įtartinų sandorių registracijos žurnalą.
7. Kriptoturto paslaugų teikėjai privalo pildyti šio įstatymo 9 straipsnio 1 dalies 2–6 punktuose nurodytų kliento atliktų piniginių operacijų registracijos žurnalą.
8. Finansų įstaigos ir kiti įpareigotieji subjektai, išskyrus šio straipsnio 3, 4, 5 ir 6 dalyse nurodytus subjektus, taip pat privalo pildyti šio įstatymo 20 straipsnio 1, 2 ir 3 dalyse nurodytų piniginių ir kriptoturto operacijų registracijos žurnalą.
9. Finansų įstaigos ir kiti įpareigotieji subjektai privalo pildyti klientų, su kuriais sandoriai ar dalykiniai santykiai buvo nutraukti šio įstatymo 18 straipsnyje nurodytomis aplinkybėmis ar kitomis su pinigų plovimo ir (ar) teroristų finansavimo prevencijos tvarkos pažeidimais susijusiomis aplinkybėmis, registracijos žurnalą.
10. Registracijos žurnalų duomenys popierine forma arba elektroninėje laikmenoje saugomi 8 metus nuo sandorių ar dalykinių santykių su klientu pabaigos dienos. Registracijos žurnalų pildymo taisykles nustato Finansinių nusikaltimų tyrimo tarnybos direktorius.
11. Kliento tapatybę patvirtinančių dokumentų kopijos, naudos gavėjo tapatybės duomenys, išmokos gavėjo tapatybės duomenys, tiesioginio vaizdo perdavimo (tiesioginės vaizdo transliacijos) įrašas, kiti duomenys, gauti nustatant kliento tapatybę, sąskaitų ir (ar) sutarčių dokumentai (dokumentų originalai arba elektroninės formos dokumentai, išsaugoti elektronine forma vadovaujantis Popierinių dokumentų atrankos ir jų išsaugojimo elektronine forma tvarkos aprašu) turi būti saugomi 8 metus nuo sandorių ar dalykinių santykių su klientu pabaigos dienos.
12. Dalykinių santykių su klientu korespondencija turi būti saugoma 5 metus nuo sandorių ar dalykinių santykių su klientu pabaigos dienos popierine forma arba elektroninėje laikmenoje.
13. Piniginę operaciją ar sandorį patvirtinantys dokumentai ir duomenys ar kiti juridinę galią turintys dokumentai ir duomenys, susiję su piniginių operacijų atlikimu ar sandorių sudarymu, turi būti saugomi 8 metus nuo piniginės operacijos atlikimo ar sandorio sudarymo dienos.
14. Raštai, kuriais įforminami šio įstatymo 17 straipsnyje nurodyti tyrimo rezultatai, saugomi 5 metus popierine forma arba elektroninėje laikmenoje.
>>> 15. Kriptoturto paslaugų teikėjai informaciją, pagal kurią kriptoturto adresą galima susieti su kriptoturto savininko tapatybe, privalo saugoti šio straipsnio [[10 dalyje]] nustatytą terminą.
16. Saugojimo terminai gali būti papildomai pratęsti ne ilgiau kaip 2 metams, kai yra motyvuotas kompetentingos institucijos nurodymas.

Cited place: in the same article, shown above.

OLDER EDITION (2024-05-01) of the cited article:
19 straipsnis. Informacijos saugojimas
1. Finansų įstaigos ir kiti įpareigotieji subjektai privalo tvarkyti šio įstatymo 16 straipsnio 1 dalyje nurodytų pranešimų bei įtartinų piniginių operacijų ir sandorių r […]
2. Finansų įstaigos privalo tvarkyti šio įstatymo 9 straipsnio 1 dalies 2–5 punktuose nurodytų kliento atliktų piniginių operacijų žurnalą, išskyrus atvejus, kai finansų  […]
3. Asmenys, kurie verčiasi ūkine komercine veikla, apimančia prekybą brangakmeniais, tauriaisiais metalais, kilnojamosiomis kultūros vertybėmis, antikvariniais daiktais a […]
4. Azartinius lošimus organizuojančios bendrovės privalo tvarkyti šio įstatymo 9 straipsnio 9 dalyje nurodytų asmenų, operacijų ir sandorių registracijos žurnalą.
5. Loterijas organizuojančios bendrovės privalo tvarkyti šio įstatymo 9 straipsnio 10 dalyje nurodytų asmenų, operacijų ir sandorių registracijos žurnalą.
6. Lietuvos advokatūra privalo tvarkyti advokatų ar advokatų padėjėjų praneštų jų klientų įtartinų sandorių registracijos žurnalą.
6^1. Virtualiųjų valiutų keityklų operatoriai ir depozitinių virtualiųjų valiutų piniginių operatoriai privalo tvarkyti šio įstatymo 9 straipsnio 1 dalies 2–6 punktuose n […]
7. Finansų įstaigos ir kiti įpareigotieji subjektai, išskyrus šio straipsnio 3, 4, 5 ir 6 dalyse nurodytus subjektus, taip pat privalo tvarkyti šio įstatymo 20 straipsnio […]
8. Finansų įstaigos ir kiti įpareigotieji subjektai privalo tvarkyti klientų, su kuriais sandoriai ar dalykiniai santykiai buvo nutraukti šio įstatymo 18 straipsnyje nuro […]
9. Registracijos žurnalų duomenys popierine forma arba elektroninėje laikmenoje saugomi 8 metus nuo sandorių ar dalykinių santykių su klientu pabaigos dienos. Registracij […]
10. Kliento tapatybę patvirtinančių dokumentų kopijos, naudos gavėjo tapatybės duomenys, išmokos gavėjo tapatybės duomenys, tiesioginio vaizdo perdavimo (tiesioginės vaizdo transliacijos) įrašas, kiti duomenys, gauti kliento tapatybės nustatymo metu, sąskaitų ir (ar) sutarčių dokumentai (dokumentų originalai arba elektroninės formos dokumentai, išsaugoti elektronine forma vadovaujantis Popierinių dokumentų atrankos ir jų išsaugojimo elektronine forma tvarkos aprašu) turi būti saugomi 8 metus nuo sandorių ar dalykinių santykių su klientu pabaigos dienos.
11. Dalykinių santykių su klientu korespondencija turi būti saugoma 5 metus nuo sandorių ar dalykinių santykių su klientu pabaigos dienos popierine forma arba elektroninė […]
12. Piniginę operaciją ar sandorį patvirtinantys dokumentai ir duomenys ar kiti juridinę galią turintys dokumentai ir duomenys, susiję su piniginių operacijų atlikimu ar  […]
13. Raštai, kuriais įforminami šio įstatymo 17 straipsnyje nurodyti tyrimo rezultatai, saugomi 5 metus popierine forma arba elektroninėje laikmenoje.
13^1. Virtualiųjų valiutų keityklų operatoriai ir depozitinių virtualiųjų valiutų piniginių operatoriai informaciją, pagal kurią virtualiosios valiutos adresą galima susi […]
14. Saugojimo terminai gali būti papildomai pratęsti ne ilgiau kaip 2 metams, kai yra motyvuotas kompetentingos institucijos nurodymas.

### dc02c88d351e
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „10 dalyje“ veda į  pinigų plovimo ir teroristų finansavimo prevencijos įstatym 19 str. 10 d., bet tekstas, kuris ten buvo 2024-05-01 redakcijoje, dabar yra 19 str. 11 d.
Reference: „10 dalyje“ at 19 str. 15 d.
Adopted / register number of the citing law: Lietuvos Respublikos pinigų plovimo ir teroristų finansavimo prevencijos įstatymas

---

## Lietuvos Respublikos Lietuvos valstybinio komercinio banko restruktūrizavimo įstatymas
Citing article, whole:
3 straipsnis. Lietuvos valstybinio komercinio banko restruktūrizavimas
>>> ¶1 Vyriausybė restruktūrizuoja Lietuvos valstybinį komercinį banką Vyriausybės vertybinių popierių emisijos bankams restruktūrizuoti įstatymo nustatyta tvarka, tik anuliavus pagal Komercinių bankų įstatymo [[34 straipsnio 6 dalį]] šio banko akcinį kapitalą.

### 4acd6cbc3bd5
Tool says: a law that is no longer in force is cited.
Details: „34 straipsnio 6 dalį“ → Lietuvos Respublikos komercinių bankų įstatymas komercinių bankų įstatymo
Reference: „34 straipsnio 6 dalį“ at 3 str. 1 d.
Register: the cited law is not in force since 2004-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos komercinių bankų įstatymas; būsena – negalioja; priimtas 1994-12-21; įsigaliojo 1995-01-05; nebegalioja nuo 2004-05-01 (https://e-tar.lt/portal/lt/legalAct/TAR.A52415BA2085). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos Lietuvos valstybinio komercinio banko restruktūrizavimo įstatymas

---

## Lietuvos Respublikos Klaipėdos valstybinio jūrų uosto įstatymas
Citing article, whole:
15 straipsnis. Bendrieji uosto žemės nuomos reikalavimai
>>> 1. Uosto valdytojas uosto žemės sklypą ar jo dalį gali išnuomoti tik viešosios procedūros tvarka, išskyrus atvejus, kai uosto žemė išnuomojama uosto žemėje veiklą vykdančioms pirmos ir antros kategorijos nacionaliniam saugumui užtikrinti svarbioms įmonėms, nuosavybės teise valdančioms statinius uosto žemėje ar patikėjimo teise valdančioms valstybės ar savivaldybės joms perduotus statinius uosto žemėje, tokių statinių tiesioginei paskirčiai, ar įmonėms, valdančioms uosto žemėje esančius nacionaliniam saugumui užtikrinti svarbius įrenginius ir turtą, tokių įrenginių ir turto tiesioginei paskirčiai, kaip tai apibrėžiama Nacionaliniam saugumui užtikrinti svarbių objektų apsaugos įstatyme, taip pat jeigu vadovaujantis Koncesijų įstatymu uosto žemė išnuomojama koncesininkui, kai ji reikalinga koncesijos sutarties galiojimo laikotarpiu koncesijos sutarčiai įgyvendinti ir tai numatyta koncesijos dokumentuose.
2. Uosto žemės nuomos mokestis nustatomas atsižvelgiant į išnuomojamo žemės sklypo plotą ir suteiktos naudotis infrastruktūros parametrus.
3. Uosto žemės nuomos sutartis sudaroma raštu ne ilgesniam kaip 50 metų arba koncesijos sutarties galiojimo laikotarpiui, jeigu jis yra trumpesnis negu 50 metų, laikantis Lietuvos Respublikos civilinio kodekso, šio įstatymo, o sudarius koncesijos sutartį – ir Koncesijų įstatymo reikalavimų. Pasibaigus uosto žemės nuomos sutarties terminui, taip pat pasibaigus koncesijos sutarčiai, jeigu, vadovaujantis Koncesijų įstatymu, uosto žemė buvo išnuomota koncesininkui, kai ji buvo reikalinga koncesijos sutarties galiojimo laikotarpiu koncesijos sutarčiai įgyvendinti, ir tai buvo numatyta koncesijos dokumentuose, Civilinio kodekso 6.566 straipsnyje nustatyta pirmumo teisė sudaryti naują uosto žemės nuomos sutartį buvusiam uosto žemės naudotojui nesuteikiama.
4. Uosto žemės nuomos sutartis turi būti įregistruota Nekilnojamojo turto registro informacinėje sistemoje per 3 mėnesius nuo šios sutarties sudarymo dienos. Ši sutartis registruojama uosto žemės naudotojo lėšomis.
5. Uosto žemės nuomos mokesčio apskaičiavimo tvarkos aprašas, kuriame nustatomi ir uosto žemės nuomos mokesčio dydžiai, tvirtinamas ne trumpesniam kaip 5 metų terminui.
6. Uosto žemę subnuomoti draudžiama, išskyrus atvejus, kai ji subnuomojama uosto žemės naudotojo kontroliuojamai įmonei, taip pat kai vadovaujantis Koncesijų įstatymu tai numatyta koncesijų sutartyse ir reikalinga jose numatytai veiklai vykdyti. Kiekvienu subnuomos atveju privaloma suderinti subnuomą su uosto valdytoju, užtikrinti, kad subnuomininko veikla atitiktų uosto funkcinę paskirtį ir kad subnuomininkas atitiktų nacionalinio saugumo interesus. Subnuomininkas įgyja teisę ir pareigą naudotis uosto žeme tokiomis pačiomis sąlygomis, kokiomis naudojosi uosto žemės naudotojas.
7. Uosto žemė gali būti perduota laikinai neatlygintinai naudotis institucijoms, kurių veikla uoste privaloma, taip pat viešosios geležinkelių infrastruktūros valdytojui uoste esančiai viešajai geležinkelių infrastruktūrai eksploatuoti ir naujai viešajai geležinkelių infrastruktūrai statyti.
8. Uosto žemės naudotojams draudžiama nuomoti ar perleisti pagal panaudos sutartį kitiems juridiniams ar fiziniams asmenims uosto žemėje esantį nekilnojamąjį turtą: pastatus, statinius, infrastruktūrą ar jų dalis, išskyrus atvejus, kai toks perleidimas ar naudojimas atitinka uosto funkcinę paskirtį, kai kiti juridiniai ar fiziniai asmenys atitinka nacionalinio saugumo interesų užtikrinimo reikalavimus ir kai apie tokį perleidimą ar naudojimą yra informuotas uosto valdytojas, taip pat kai vadovaujantis Koncesijų įstatymu tai numatyta koncesijų sutartyse ir reikalinga jose numatytai veiklai vykdyti.

### b0e27a3f1c47
Tool says: a term is said to be defined in a law that does not define it.
Details: Sąvoka „įrenginių ir turto tiesioginei paskirčiai“ apibrėžiama pagal  nacionaliniam saugumui užtikrinti svarbių objektų apsaugos įstatymas, bet tarp ten apibrėžtų sąvokų tokios nerasta
Every line of the cited law that uses the term in a defining sentence: 6. Apie pradėtą patikrą Komisija ne vėliau kaip kitą darbo dieną praneša investuotojui, pareiškėjui, taip pat Vyriausybei, tais atvejais, kai atliekama tiesioginių užsienio investicijų į Europos Sąjungą patikra, – Vyriausybės paskirtai institucijai, atliekančiai Reglamente (ES) 2019/452 ir šiame įstatyme nurodytas ryšių palaikymo punkto funkcijas (toliau – Ryšių palaikymo punktas), ir patikrą inicijavusiam subjektui. Investuotojas, pareiškėjas ar šio straipsnio 4 dalyje nurodytas subjektas, teikdami Komisijos darbo tvarkos apraše nurodytus dokumentus ir informaciją, raštu gali nurodyti, kad ši […] | 2) vadovaudamasi 2019 m. kovo 19 d. Europos Parlamento ir Tarybos reglamentu (ES) 2019/452, kuriuo nustatoma tiesioginių užsienio investicijų į Sąjungą tikrinimo sistema, Europos Komisija ar Europos Sąjungos valstybė narė Reglamente (ES) 2019/452 nustatyta tvarka praneša apie ketinimą pateikti pastabų ar nuomonę dėl atliekamos patikros (toliau – pastabos ar nuomonė pagal Reglamentą (ES) 2019/452). Tokiu atveju patikra sustabdoma, iki kol bus pateiktos pastabos ar nuomonė pagal Reglamentą (ES) 2019/452 tokiais terminais, kurie yra nurodyti Reglamente (ES) 2019/452. | 1. Komisija taip pat gali atlikti bet kurio kito, negu apibrėžta šio įstatymo 2 straipsnio 2 dalyje, investuotojo patikrą, jeigu pagal Reglamentą (ES) 2019/452 Europos Sąjungos valstybė narė ar Europos Komisija pateikia informaciją apie jų planuojamos padaryti ar padarytos tiesioginės užsienio investicijos Lietuvoje poveikį viešajai tvarkai ar saugumui, kaip jos suprantamos pagal Reglamento (ES) 2019/452 nuostatas arba Europos Sąjungos svarbos projektams ar programoms dėl saugumo arba viešosios tvarkos priežasčių. | 3. Šio įstatymo 12 straipsnio 5 dalyje nurodytų subjektų iniciatyva Komisija turi teisę vertinti, ar kitoje Europos Sąjungos valstybėje narėje planuojama ar padaryta tiesioginė užsienio investicija, kaip ji suprantama pagal Reglamentą (ES) 2019/452, nepaisant to, ar ji yra tikrinama, ar netikrinama pagal tos valstybės įstatymus, gali daryti poveikį nacionaliniam saugumui ar viešajai tvarkai, taip pat Europos Sąjungos svarbos projektams ir programoms dėl saugumo arba viešosios tvarkos priežasčių. Atlikusi vertinimą Komisija gali nuspręsti pateikti pastabas ar bet kurią kitą informaciją Europos  […]
Adopted / register number of the citing law: Lietuvos Respublikos Klaipėdos valstybinio jūrų uosto įstatymas

---

## Lietuvos Respublikos tarptautinių sankcijų įstatymas
Citing article, whole:
11 straipsnis. Kompetentingos institucijos įgyvendinant tarptautines sankcijas, jų funkcijos bei veiklos sritys
1. Kompetentingos institucijos, nurodytos šio straipsnio 3, 4 ir 5 dalyse, pagal kompetenciją užtikrindamos tarptautinių sankcijų įgyvendinimą:
1) priima sprendimus, nurodytus tarptautines sankcijas nustatančiuose teisės aktuose;
2) sprendžia dėl išimčių ar leidimų netaikyti apribojimų ir įpareigojimų, nurodytų tarptautines sankcijas nustatančiuose teisės aktuose, suteikimo ir atlieka visas tuo tikslu reikalingas procedūras;
3) atsako į fizinių ir juridinių asmenų paklausimus, susijusius su šių kompetentingų institucijų veiklos sričiai priskiriamų tarptautinių sankcijų įgyvendinimu Lietuvos Respublikoje;
4) gauna ir teikia informaciją šio įstatymo 12 straipsnyje nustatyta tvarka.
2. Tarptautinių sankcijų įgyvendinimo tvarką nustato Vyriausybė.
3. Kompetentingos institucijos, užtikrinančios tarptautinių sankcijų Lietuvos Respublikoje įgyvendinimą pagal joms priskirtas veiklos sritis, inter alia, yra šios:
>>> 1) Finansinių nusikaltimų tyrimo tarnyba prie Lietuvos Respublikos vidaus reikalų ministerijos, taip pat Finansų ministerija, Muitinės departamentas prie Lietuvos Respublikos finansų ministerijos ir kitos institucijos pagal joms priskirtas veiklos sritis, užtikrinantys apribojimų disponuoti lėšomis ir ekonominiais ištekliais, mokėjimų apribojimų, kitų finansinės veiklos apribojimų (finansinių sankcijų) įgyvendinimą;
2) Migracijos departamentas prie Lietuvos Respublikos vidaus reikalų ministerijos, užtikrinantis apribojimų atvykti į Lietuvos Respubliką ar keliauti per jos teritoriją tranzitu asmenims, kuriems taikomos tarptautinės sankcijos, įgyvendinimą;
3) Lietuvos Respublikos ekonomikos ir inovacijų ministerija, Muitinės departamentas prie Lietuvos Respublikos finansų ministerijos, Užsienio reikalų ministerija, taip pat kitos institucijos pagal joms priskirtas veiklos sritis, užtikrinantys ekonominės veiklos, kuriai taikomos tarptautinės sankcijos, apribojimų, taikomų fiziniams ir juridiniams asmenims, ir subjektų, kuriems taikomos tarptautinės sankcijos, ekonominės veiklos Lietuvos Respublikoje apribojimų, civilinių, dvejopo naudojimo prekių, karinės įrangos, paslaugų ir technologijų importo, eksporto, reeksporto ir tranzito apribojimų, prekybos apribojimų (ekonominių sankcijų) įgyvendinimą;
4) Užsienio reikalų ministerija, taip pat kitos institucijos pagal joms priskirtas veiklos sritis, užtikrinančios diplomatinių santykių apribojimų ir kitų politinio ir diplomatinio poveikio priemonių įgyvendinimą;
5) Lietuvos Respublikos susisiekimo ministerija, Lietuvos transporto saugos administracija, Lietuvos Respublikos ryšių reguliavimo tarnyba, Lietuvos radijo ir televizijos komisija, taip pat kitos institucijos pagal joms priskirtas veiklos sritis, užtikrinančios ryšių ir susisiekimo apribojimų įgyvendinimą;
6) kitos institucijos pagal joms priskirtas veiklos sritis, užtikrinančios kultūrinių, mokslo, švietimo, sporto ir kitokių visuomeninių ryšių su subjektais, kuriems taikomos tarptautinės sankcijos, apribojimų įgyvendinimą.
4. Finansinių nusikaltimų tyrimo tarnyba prie Lietuvos Respublikos vidaus reikalų ministerijos koordinuoja, prižiūri ir užtikrina finansinių sankcijų (apribojimų disponuoti lėšomis ir ekonominiais ištekliais) įgyvendinimą Lietuvos Respublikoje. Užtikrindama finansinių sankcijų įgyvendinimą, Finansinių nusikaltimų tyrimo tarnyba prie Lietuvos Respublikos vidaus reikalų ministerijos atlieka šiame straipsnyje nurodytas kompetentingos institucijos funkcijas, įskaitant informacijos, kurią pagal kompetenciją yra išsiaiškinusi analizuodama fizinių ir (ar) juridinių asmenų sąsajas su subjektais, kuriems paskirtos tarptautinės sankcijos, teikimą finansines sankcijas įgyvendinantiems subjektams.
5. Jeigu tam tikrų tarptautinių sankcijų įgyvendinimas nepatenka į nė vienos institucijos veiklos sritį, Vyriausybė paskiria kompetentingą tų tarptautinių sankcijų įgyvendinimą užtikrinančią instituciją.
6. Šio straipsnio 3, 4 ir 5 dalyse nurodytos kompetentingos institucijos patvirtina tvarkos aprašus dėl tarptautinių sankcijų įgyvendinimo užtikrinimo savo veiklos srityje.
7. Lietuvos bankas ir kitos Vyriausybės nustatytos ūkio subjektų veiklos priežiūros institucijos, atlikdamos priežiūros funkciją, pagal kompetenciją prižiūri, kaip laikomasi šio įstatymo 4 straipsnio nuostatų, ir pagal kompetenciją konsultuoja šio straipsnio 3 ir 5 dalyse nurodytas kompetentingas institucijas tarptautinių sankcijų įgyvendinimo klausimais.

### cd67437d0cf2
Tool says: the text of the article changed but the notes name no amending act for it.
Details: 11 str. tekstas redakcijoje nuo 2022-05-17 skiriasi nuo ankstesnės (2022-04-27), bet pastabose nenurodytas joks naujas keičiantis aktas
Edition from 2022-04-27: sankcijų įgyvendinimo administravimas 1. Lietuvos Respublikos užsienio reikalų ministerija koordinuoja tarptautinių sankcijų įgyvendinimą Lietuvos Respublikoje ir teikia informaciją
Edition from 2022-05-17: nusikaltimų tyrimo tarnyba prie Lietuvos Respublikos vidaus reikalų ministerijos, taip pat Finansų ministerija, Muitinės departamentas prie Lietuvos Respublikos finansų ministerijos ir kitos institucijos pagal joms priskirtas veiklos sritis, užtikrinantys apribojimų disponuoti lėšomis ir ekonominiais ištekliais, mokėjimų apribojimų, kitų finansinės veiklos apribojimų (finansinių sankcijų) įgyvendinimą; 2) Migracijos departamentas prie Lietuvos Respublikos vidaus reikalų ministerijos, užtikrinantis apribojimų atvykti į Lietuvos Respubliką ar keliauti per jos teritoriją tranzitu asmenims, kuriem
Adopted / register number of the citing law: Lietuvos Respublikos tarptautinių sankcijų įstatymas

---

## Lietuvos Respublikos geležinkelių transporto kodekso patvirtinimo, įsigaliojimo ir taikymo įstatymas. Geležinkelių transporto kodeksas
Citing article, whole:
25^1 straipsnis. Vežimo geležinkelių transportu rinkos segmentų nustatymas
1. Viešosios geležinkelių infrastruktūros valdytojas, nustatydamas vežimo geležinkelių transportu rinkos segmentų, kuriuose gali būti taikomi antkainiai, sąrašą, vadovaujasi veiksmingumo, skaidrumo ir nediskriminavimo principais ir atsižvelgia į geležinkelio įmonių (vežėjų), pateikusių viešosios geležinkelių infrastruktūros valdytojo nurodytus duomenis, pasiektą produktyvumo padidėjimą.
2. Viešosios geležinkelių infrastruktūros valdytojas, vertindamas ir nustatydamas, ar atitinkamuose vežimų geležinkelių transportu rinkos segmentuose veiklą vykdančios geležinkelio įmonės (vežėjai) šiuos antkainius gali mokėti, be kitų duomenų, vertina jam pateiktus geležinkelio įmonių (vežėjų) duomenis. Šioje dalyje nurodytų geležinkelio įmonių (vežėjų) teiktinų duomenų apimtį ir tvarką nustato ir Tinklo nuostatuose nurodo viešosios geležinkelių infrastruktūros valdytojas.
3. Viešosios geležinkelių infrastruktūros valdytojas, prieš nustatydamas vežimo geležinkelių transporto rinkos segmentus, kuriuose gali būti taikomi antkainiai, turi įvertinti krovinių vežimo geležinkelių transportu paslaugų, viešųjų paslaugų ir kitų keleivių vežimo geležinkelių transportu paslaugų segmentus ir papildomai įvertinti bent jau šias vežimo geležinkelių transportu rinkos segmentų poras:
1) keleivių, bagažo ir krovinių vežimo geležinkelių transportu paslaugos;
2) pavojingųjų krovinių ir kitų krovinių vežimo geležinkelių transportu paslaugos;
3) vežimo vietiniais ir tarptautiniais maršrutais paslaugos;
4) keleivių vežimo kombinuotuoju transportu ir keleivių vežimo tiesioginiais traukiniais (keleiviniais traukiniais, kuriais į reikiamą stotį galima nuvažiuoti be persėdimų) paslaugos;
5) krovinių vežimo tiesioginiais traukiniais (traukiniais, kurie iš pradinės geležinkelio stoties į galinę stotį važiuoja neperformuoti tarpinėse geležinkelio stotyse) ir krovinių vežimo rinktiniais traukiniais (traukiniais, kurie pagal poreikį išvežioja į tarpines geležinkelio stotis ir iš jų surenka vagonus) paslaugos;
6) reguliariosios ir nereguliariosios vežimo geležinkelių transportu paslaugos.
4. Viešosios geležinkelių infrastruktūros valdytojas, atlikęs šio straipsnio 2 dalyje nurodytų vežimo geležinkelių transportu rinkos segmentų vertinimą, turi teisę vežimo geležinkelių transportu rinkos segmentus, kuriuose gali būti taikomi antkainiai, išskirti pagal vežamus krovinius ar keleivius.
5. Viešosios geležinkelių infrastruktūros valdytojas, atlikdamas vežimo geležinkelių transportu rinkos segmentų vertinimą, taip pat nustato ir apibrėžia tuos geležinkelių transporto rinkos segmentus, kuriuose geležinkelio įmonės (vežėjai) šiuo metu nevykdo veiklos, tačiau gali pradėti teikti keleivių, bagažo ir (ar) krovinių vežimo geležinkelių transportu paslaugas. Antkainiai vežimo geležinkelių transportu rinkos segmentuose, kuriuose geležinkelio įmonės (vežėjai) nevykdo veiklos, negali būti nustatyti.
6. Viešosios geležinkelių infrastruktūros valdytojas, atlikęs vežimo geležinkelių transportu rinkos segmentų vertinimą ir nustatęs vežimo geležinkelių transportu rinkos segmentus, kuriuose gali būti taikomi antkainiai, patvirtina Vežimo geležinkelių transportu rinkos segmentų, kuriuose gali būti taikomi antkainiai, sąrašą ir šį sąrašą nurodo Tinklo nuostatuose.
7. Viešosios geležinkelių infrastruktūros valdytojo nustatytų vežimo geležinkelių transportu rinkos segmentų, kuriuose gali būti taikomi antkainiai, sąraše turi būti nurodomos bent krovinių vežimo geležinkelių transportu paslaugos, viešosios paslaugos ir kitos keleivių vežimo geležinkelių transportu paslaugos, taip pat vežimo geležinkelių transportu rinkos segmentai, kuriuose geležinkelio įmonės (vežėjai) šiuo metu nevykdo veiklos.
8. Nustatytus vežimo geležinkelių transportu rinkos segmentus, kuriuose gali būti taikomi antkainiai, viešosios geležinkelių infrastruktūros valdytojas šiame straipsnyje nustatyta tvarka turi peržiūrėti ne rečiau kaip kartą per 5 metus.

### 4e7d5591966f
Tool says: two units in force carry the same number.
Details: level: article; number(s) printed twice: 25^1
Adopted / register number of the citing law: Lietuvos Respublikos geležinkelių transporto kodekso patvirtinimo, įsigaliojimo ir taikymo įstatymas. Geležinkelių transporto kodeksas

---

## LIETUVOS RESPUBLIKOS ELEKTROS ENERGETIKOS ĮSTATYMO NR. VIII-1881 43 IR 69 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Citing article, whole:
1 straipsnis. 43 straipsnio pakeitimas
1. Pakeisti 43 straipsnio 1 dalies 2 punktą ir jį išdėstyti taip:
„2) 2022 m. liepos 1 d. – visiems buitiniams vartotojams, kurių faktinis elektros energijos suvartojimas objekte laikotarpiu nuo 2020 m. birželio 1 d. iki 2021 m. gegužės 31 d. yra ne mažesnis kaip 1 000 kWh, išskyrus vartotojus, nurodytus šio įstatymo 69 straipsnio 14 ir 15 dalyse, ir pažeidžiamus vartotojus, kurie laikotarpiu nuo 2020 m. birželio 1 d. iki 2022 m. birželio 30 d. bent kartą buvo įgiję pažeidžiamo vartotojo statusą;“.
2. Pakeisti 43 straipsnio 2 dalies 1 punktą ir jį išdėstyti taip:
>>> „1) ne vėliau kaip iki 2021 m. rugpjūčio 1 d. raštu ir (ar) elektroninių ryšių priemonėmis informuoja šio straipsnio 1 dalies 2 ir 3 punktuose nurodytus vartotojus apie sutarties su visuomeniniu tiekėju nutraukimą, jų pareigą pasirinkti nepriklausomą tiekėją iki šio straipsnio 1 dalies 2 ar 3 punkte nurodytos datos, numatomą elektros energijos tiekimo visuomenine elektros energijos kaina nutraukimą vartotojams per nustatytą terminą nepasirinkus nepriklausomo tiekėjo, įskaitant informaciją apie garantinį elektros energijos tiekėją, garantinio tiekimo pradžią ir garantinio tiekimo sąlygas, numatytas šio straipsnio 12 dalyje ir šio įstatymo 44 straipsnyje, naujų sutarčių sudarymą ir ankstesnių sutarčių pasibaigimą, taip pat apie tai, kad skirstomųjų tinklų operatorius perduos jų asmens duomenis nepriklausomiems tiekėjams pasiūlymo dėl elektros energijos pirkimo–pardavimo ir persiuntimo paslaugos teikimo sutarties su vartotoju sudarymo pateikimo tikslu, nurodant, kokiais terminais ir kokie asmens duomenys bus perduoti to pageidaujantiems nepriklausomiems tiekėjams, ir apie tai, kad šie vartotojai turi teisę pranešti skirstomųjų tinklų operatoriui apie savo nesutikimą dėl jų asmens duomenų perdavimo nepriklausomiems tiekėjams;“.

### x45558989a3c
Tool says: a time limit had passed before the law was adopted.
Details: terminas 2021-08-01 ankstesnis už priėmimo datą 2021-11-04 | limit: 2021-08-01, adopted: 2021-11-04
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS ELEKTROS ENERGETIKOS ĮSTATYMO NR. VIII-1881 43 IR 69 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

---

## Lietuvos Respublikos kredito unijų įstatymas
Citing article, whole:
78 straipsnis. Turto, teisių ir įsipareigojimų perleidimas
1. Kredito unijos turto ir teisių perleidimo šiame skirsnyje nustatyta tvarka (toliau šiame skirsnyje – turto ir teisių perleidimas) kredito įstaigos licenciją turinčiam įsigyjančiam asmeniui (toliau – įsigyjantis asmuo) taikymo galutinis tikslas – likviduoti kredito uniją taikant efektyvesnes procedūras.
2. Turto ir teisių perleidimą priežiūros institucija taiko, kai tenkinamos visos šios sąlygos:
1) visos tos pačios centrinės kredito unijos narės kredito unijos tenkina bent vieną iš šio įstatymo 74 straipsnio 1 dalyje nurodytų sąlygų ir, priežiūros institucijos nuomone, nėra pagrindo tikėtis, kad kitomis šioms kredito unijoms taikomomis privataus sektoriaus priemonėmis, įskaitant sprendimą, priimamą pagal Centrinių kredito unijų įstatymo 27 straipsnio 1 dalį, arba priežiūros veiksmais per pagrįstą laikotarpį būtų išvengta kredito unijų nemokumo, o šių kredito unijų centrinė kredito unija tenkina Finansinio tvarumo įstatymo 42 straipsnio 2 dalies 1 ir 2 punktuose nurodytas sąlygas ir pertvarkymo veiksmų centrinei kredito unijai taikymas nėra būtinas vienam ar daugiau Finansinio tvarumo įstatymo 40 straipsnyje nurodytų pertvarkymo tikslų pasiekti Finansinio tvarumo įstatymo 42 straipsnio 2 dalies 3 punkte nustatytu mastu;
2) turto ir teisių perleidimas yra būtinas siekiant išvengti didelių ekonomikos sutrikimų ar sumažinti kredito unijos turto vertės sumažėjimą, o kredito unijos likvidavimas dėl bankroto netaikant turto ir teisių perleidimo neleistų pasiekti vieno ar visų šių tikslų tokiu pačiu mastu;
3) užtikrinama, kad nuostoliai tenka kredito unijos pajininkams ir kreditoriams, kurių reikalavimai tenkinami šio įstatymo 77 straipsnio 5 dalyje nurodyta penktąja eile;
4) atrinktas įsigyjantis asmuo;
5) kai kredito unijos turto ir teisių perleidimas finansuojamas iš Indėlių draudimo fondo lėšų, toks finansavimas yra finansiškai naudingas Indėlių draudimo fondui, kaip tai nustatyta šio įstatymo 84 straipsnyje.
3. Nepažeidžiant šio straipsnio 4 dalies nuostatų, perleidžiamas gali būti visas kredito unijos turtas ar jo dalis, visos teisės (turtinės ir neturtinės) ar jų dalis, visi įsipareigojimai ar jų dalis, tačiau visais atvejais:
1) perleidžiami kredito unijos apdraustieji indėliai;
2) neperleidžiami kredito unijos įsipareigojimai kreditoriams, kurių reikalavimai tenkinami šio įstatymo 77 straipsnio 5 dalyje nurodyta penktąja eile.
4. Perleidžiant kredito unijos turtą ir teises turi būti užtikrinta, kad kredito unija turės pakankamai turto kredito unijos bankroto proceso administravimo išlaidoms apmokėti.
5. Taikant turto ir teisių perleidimą, kredito unijos pajininkai ir kreditoriai neturi patirti didesnių nuostolių negu nuostoliai, kurių būtų patirta, jeigu kredito unija būtų likviduojama dėl bankroto netaikant turto ir teisių perleidimo.
6. Jeigu priežiūros institucija siūlo perleisti ne tik apdraustuosius indėlius, bet ir kitus kredito unijos įsipareigojimus ir šiam tikslui reikalinga valstybės pagalba, priežiūros institucija gali priimti sprendimą taikyti turto ir teisių perleidimą tik gavusi Vyriausybės sprendimą suteikti valstybės pagalbą kredito unijos turto ir teisių perleidimui finansuoti.
7. Priežiūros institucijos pagrįstų išlaidų, faktiškai patirtų vykdant turto ir teisių perleidimą, susigrąžinimui, kredito unijos kontrolei, turto ir teisių perleidimo procedūrai, įsigyjančio asmens interesų apsaugai mutatis mutandis taikomos atitinkamai Finansinio tvarumo įstatymo 42 straipsnio 12 dalies 1 ir 2 punktų, 45 straipsnio, 61 straipsnio 2, 4, 5, 6 dalių ir 64 straipsnio nuostatos tiek, kiek šiame skirsnyje nenustatyta kitaip.
8. Įsigyjančio asmens atrankai mutatis mutandis taikomos Finansinio tvarumo įstatymo 63 straipsnio nuostatos. Mutatis mutandis taikant Finansinio tvarumo įstatymo 63 straipsnio 6 dalies nuostatas, vadovaujamasi turto ir teisių perleidimo tikslais, nurodytais šio straipsnio 2 dalies 2 punkte.
9. Priežiūros institucijos įsigyjančiam asmeniui taikomam reikalavimui teikti paslaugas ir leisti naudotis infrastruktūra mutatis mutandis taikomos Finansinio tvarumo įstatymo 47 straipsnio nuostatos. Priežiūros institucija taip pat turi teisę įpareigoti centrinę kredito uniją, įskaitant atvejus, kai jai yra iškelta bankroto byla, teikti visas būtinas paslaugas ar leisti naudotis visa reikiama savo infrastruktūra, kad įsigyjantis asmuo galėtų veiksmingai valdyti jam perleistų jos narių kredito unijų turtą, teises ir įsipareigojimus.
>>> 10. Taikant turto ir teisių perleidimą, priežiūros institucija turi teisę mutatis mutandis naudotis Finansinio tvarumo įstatymo 46 straipsnio 1 dalies 1, 2, 4, 12, 14, 17, 18, 19, 20 ir 21 punktuose, 3 dalyje, 51 ir 52 straipsniuose nurodytomis teisėmis ir turi šio įstatymo [[53 straipsnyje]] nustatytas garantijas, o kredito unijos darbuotojams ir sutarties šalims mutatis mutandis taikomos Finansinio tvarumo įstatymo 46 straipsnio 4 dalies nuostatos.
11. Taikant turto ir teisių perleidimą, priežiūros institucijai netaikomi šie reikalavimai:
1) gauti kitų institucijų ar asmenų, įskaitant kredito unijos pajininkus arba kreditorius, leidimą arba sutikimą, išskyrus Bankų įstatymo 77^1 straipsnyje nurodytą sutikimą;
2) pranešti kitiems asmenims, paskelbti pranešimą ar kitai institucijai pateikti dokumentą arba jį užregistruoti prieš atliekant turto ir teisių perleidimą, išskyrus šio įstatymo 82 straipsnyje nurodytą atvejį ir valstybės pagalbą reglamentuojančiuose teisės aktuose nustatytus pranešimo reikalavimus;
3) jokie kiti teisės aktuose ar sutartyse nustatyti apribojimai arba reikalavimai gauti sutikimą, susiję su konkrečių finansinių priemonių, teisių, turto ar įsipareigojimų perleidimu.
12. Priežiūros institucijos sprendimas dėl turto ir teisių perleidimo gali būti skundžiamas Lietuvos banko įstatymo 43^5 straipsnyje nustatyta tvarka. Finansinio tvarumo įstatymo 101 straipsnio 3–7 dalių nuostatos priežiūros institucijos sprendimo dėl turto ir teisių perleidimo apskundimui taikomos mutatis mutandis. Šiame skirsnyje nustatyta tvarka priimti tarpiniai sprendimai ar atlikti veiksmai (neveikimas) neskundžiami.
13. Rengiant, planuojant ir taikant turto ir teisių perleidimą, priežiūros, pertvarkymo institucijos ir už makroprudencinės politikos įgyvendinimą atsakinga institucija, Finansų ministerija, Vyriausybės paskirtas juridinis asmuo, įgyvendinantis valstybės politiką indėlių ir įsipareigojimų investuotojams draudimo srityje, laikinasis administratorius ir Finansinio tvarumo įstatymo nustatyta tvarka paskirtas specialusis valdytojas, jei jie buvo paskirti, ir kredito unija bendradarbiauja tarpusavyje, o kredito unijų vadovai teikia visą reikalingą pagalbą, kad būtų pasiekti šio straipsnio 2 dalies 2 punkte nurodyti turto ir teisių perleidimo tikslai.

Cited law (Lietuvos Respublikos kredito unijų įstatymas), 53 straipsnis today:
53 straipsnis. Neteko galios nuo 2023-01-01
¶1 Straipsnio naikinimas:
¶2 AŠTUNTASIS SKIRSNIS
¶3 KREDITO UNIJŲ PRIEŽIŪRA

### 47bc0f685e7f
Tool says: the cited place of the same law has been repealed.
Details: „53 straipsnyje“ → Lietuvos Respublikos kredito unijų įstatymas 53
Reference: „53 straipsnyje“ at 78 str. 10 d.
The official page marks 53 as repealed from 2023-01-01.
Article 46 of the same law, named earlier in the sentence:
46 straipsnis. Apribojimai skolinimui kredito unijos pajiniams įnašams atlikti
¶1 Kredito unija neturi teisės skolinti įsigyjamo jos pajaus pajiniam įnašui atlikti ar pasitikėtinei (subordinuotai) paskolai jai suteikti, taip pat kredito unijos išleidžiamiems ne nuosavybės vertybiniams popieriams įsigyti.
Adopted / register number of the citing law: Lietuvos Respublikos kredito unijų įstatymas

---

## Dėl Lietuvos Respublikos Vyriausybės įstatymo įgyvendinimo
Citing article, whole:
>>> Lietuvos Respublikos 1990 m. balandžio 3 d. įstatymą Nr. I-108 „Dėl pakeitimų Lietuvos Respublikos Vyriausybės įstatyme“ (

### x47734d836a7
Tool says: the date or number of a cited act does not agree with the register.
Details: cituojamo akto data ar numeris nesutampa | cited: 1990-04-03, register: ['1993-03-25'], number: I-108
Adopted / register number of the citing law: Dėl Lietuvos Respublikos Vyriausybės įstatymo įgyvendinimo

### x6cca5d7d20c
Tool says: the date or number of a cited act does not agree with the register.
Details: cituojamo akto data ar numeris nesutampa | cited: 1990-10-23, register: ['1994-12-13'], number: I-693
Adopted / register number of the citing law: Dėl Lietuvos Respublikos Vyriausybės įstatymo įgyvendinimo

### x0e04827e89e
Tool says: the date or number of a cited act does not agree with the register.
Details: cituojamo akto data ar numeris nesutampa | cited: 1991-01-09, register: ['1995-06-06'], number: I-922
Adopted / register number of the citing law: Dėl Lietuvos Respublikos Vyriausybės įstatymo įgyvendinimo

### xb29b2cd3631
Tool says: the date or number of a cited act does not agree with the register.
Details: cituojamo akto data ar numeris nesutampa | cited: 1991-07-30, register: ['1996-11-19'], number: I-1628
Adopted / register number of the citing law: Dėl Lietuvos Respublikos Vyriausybės įstatymo įgyvendinimo

---

## Lietuvos banko valdyba 2012-07-12 nutarimas Nr. 03-153: Dėl Grynųjų aktyvų vertės skaičiavimo metodikos patvirtinimo
Citing article, whole:
>>> 2.1. Lietuvos Respublikos vertybinių popierių komisijos 2004 m. vasario 12 d. nutarimą Nr. 4 „Dėl grynųjų aktyvų vertės skaičiavimo metodikos“ (Žin., 20

### x8b1ff62af25
Tool says: the date of a cited EU act differs from other citations.
Details: cituojamo akto data ar numeris nesutampa | cited: 2004-02-12, key: ['LT', 'nutarim', '4', 2004], issuer: respublikos vertybinių popierių komisijos, dates: {'2004-01-29': 1, '2004-02-12': 1}
Adopted / register number of the citing law: Lietuvos banko valdyba 2012-07-12 nutarimas Nr. 03-153: Dėl Grynųjų aktyvų vertės skaičiavimo metodikos patvirtinimo

### x3fe2a466bba
Tool says: the date of a cited EU act differs from other citations.
Details: cituojamo akto data ar numeris nesutampa | cited: 2004-02-12, key: ['LT', 'nutarim', '4', 2004], issuer: d nutarimą nr dėl, dates: {'2004-01-29': 1, '2004-02-12': 1}
Adopted / register number of the citing law: Lietuvos banko valdyba 2012-07-12 nutarimas Nr. 03-153: Dėl Grynųjų aktyvų vertės skaičiavimo metodikos patvirtinimo

### xcfd3e9bbe5f
Tool says: the date of a cited EU act differs from other citations.
Details: cituojamo akto data ar numeris nesutampa | cited: 2004-02-12, key: ['LT', 'nutarim', '4', 2004], issuer: respublikos vertybinių popierių komisijos, dates: {'2004-01-29': 1, '2004-02-12': 1}
Adopted / register number of the citing law: Lietuvos banko valdyba 2012-07-12 nutarimas Nr. 03-153: Dėl Grynųjų aktyvų vertės skaičiavimo metodikos patvirtinimo

### xf8033f4012d
Tool says: the date of a cited EU act differs from other citations.
Details: cituojamo akto data ar numeris nesutampa | cited: 2004-02-12, key: ['LT', 'nutarim', '4', 2004], issuer: respublikos vertybinių popierių komisijos, dates: {'2004-01-29': 1, '2004-02-12': 1}
Adopted / register number of the citing law: Lietuvos banko valdyba 2012-07-12 nutarimas Nr. 03-153: Dėl Grynųjų aktyvų vertės skaičiavimo metodikos patvirtinimo

### x8445941b648
Tool says: the date of a cited EU act differs from other citations.
Details: cituojamo akto data ar numeris nesutampa | cited: 2004-02-12, key: ['LT', 'nutarim', '4', 2004], issuer: respublikos vertybinių popierių komisijos, dates: {'2004-01-29': 1, '2004-02-12': 1}
Adopted / register number of the citing law: Lietuvos banko valdyba 2012-07-12 nutarimas Nr. 03-153: Dėl Grynųjų aktyvų vertės skaičiavimo metodikos patvirtinimo

### x6a57e448f42
Tool says: the date of a cited EU act differs from other citations.
Details: cituojamo akto data ar numeris nesutampa | cited: 2004-02-12, key: ['LT', 'nutarim', '4', 2004], issuer: respublikos vertybinių popierių komisijos, dates: {'2004-01-29': 1, '2004-02-12': 1}
Adopted / register number of the citing law: Lietuvos banko valdyba 2012-07-12 nutarimas Nr. 03-153: Dėl Grynųjų aktyvų vertės skaičiavimo metodikos patvirtinimo
