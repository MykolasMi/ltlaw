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

## Lietuvos Respublikos sveikatos draudimo įstatymas
Citing article, long: the part in question whole, the rest shortened:
28 straipsnis. Privalomojo sveikatos draudimo taryba
1. Privalomojo sveikatos draudimo taryba yra trišalio atstovavimo pagrindu sudaryta kolegiali patariamoji institucija. Privalomojo sveikatos draudimo tarybą sudaro, jos s […]
2. Privalomojo sveikatos draudimo taryba atlieka šias funkcijas:
1) svarsto perspektyvinius ir einamuosius privalomojo sveikatos draudimo uždavinius;
2) teikia siūlymus sveikatos apsaugos ministrui dėl asmens sveikatos priežiūros paslaugų, apmokamų iš Privalomojo sveikatos draudimo fondo biudžeto, sąrašo;
3) teikia išvadą dėl Privalomojo sveikatos draudimo fondo biudžeto projekto, Privalomojo sveikatos draudimo fondo metinių ataskaitų rinkinio;
4) teikia siūlymus sveikatos apsaugos ministrui dėl privalomąjį sveikatos draudimą reglamentuojančių teisės aktų;
5) teikia siūlymus sveikatos apsaugos ministrui dėl Valstybinės ligonių kasos ir asmens sveikatos priežiūros įstaigų sutarčių, Valstybinės ligonių kasos ir vaistinių ar V […]
6) nagrinėja Valstybinės ligonių kasos finansinę ir ekonominę veiklą;
7) nagrinėja kitus privalomojo sveikatos draudimo klausimus.
3. Privalomojo sveikatos draudimo tarybą sudaro 15 narių. Privalomojo sveikatos draudimo taryba sudaroma taip, kad būtų vienodai ir lygiateisiškai atstovaujama valstybės  […]
1) penki valstybės institucijų atstovai – po vieną Sveikatos apsaugos ministerijos, Socialinės apsaugos ir darbo ministerijos, Finansų ministerijos, Vyriausybės kanceliar […]
2) penki draudėjų (darbdavių) atstovai, iš kurių:
a) du darbdavių organizacijų atstovai, kurie deleguojami bendru Lietuvos pramonininkų konfederacijos, Lietuvos darbdavių konfederacijos, Lietuvos verslo konfederacijos, L […]
Papunkčio pakeitimai:
b) vienas Lietuvos savivaldybių asociacijos deleguotas atstovas;
c) vienas asmens sveikatos priežiūros įstaigų organizacijų atstovas, kuris deleguojamas bendru Lietuvos gydytojų vadovų sąjungos, Lietuvos ligoninių asociacijos, Lietuvos […]
Papunkčio pakeitimai:
d) vienas asmens sveikatos priežiūros įstaigų darbuotojų atstovas, kuris deleguojamas bendru Lietuvos gydytojų sąjungos, Jaunųjų gydytojų asociacijos, Lietuvos slaugos sp […]
3) penki apdraustųjų atstovai, iš kurių:
a) vienas pacientų interesus ginančių organizacijų atstovas, atrenkamas šio straipsnio 4 dalyje nustatyta tvarka;
b) vienas sveiką gyvenseną propaguojančių organizacijų atstovas, atrenkamas šio straipsnio 4 dalyje nustatyta tvarka;
c) vienas vyresnio amžiaus žmonių ir asmenų su negalia interesus ginančių organizacijų atstovas, deleguojamas bendru Vyresnio amžiaus žmonių reikalų tarybos ir Asmens su  […]
Papunkčio pakeitimai:
d) vienas Lietuvos jaunimo organizacijų tarybos deleguotas atstovas;
e) vienas Lietuvos profesinių sąjungų konfederacijos deleguotas atstovas.
4. Likus ne mažiau kaip 40 dienų iki Privalomojo sveikatos draudimo tarybos kadencijos pabaigos, sveikatos apsaugos ministras kreipiasi į šio straipsnio 3 dalies 1, 2 pun […]
5. Privalomojo sveikatos draudimo taryba sudaroma dvejų metų kadencijai. Privalomojo sveikatos draudimo tarybos nariu asmuo gali būti ne ilgiau kaip dvi kadencijas iš eil […]
6. Privalomojo sveikatos draudimo tarybos darbui vadovauja pirmininkas. Sveikatos apsaugos ministrui patvirtinus Privalomojo sveikatos draudimo tarybos sudėtį, ne vėliau  […]
7. Privalomojo sveikatos draudimo tarybos nariu gali būti tvirtinamas tik nepriekaištingos reputacijos, turintis aukštąjį universitetinį arba jam prilygintą išsilavinimą  […]
8. Privalomojo sveikatos draudimo tarybos nariais negali būti:
1) įstaigų, įmonių ir organizacijų, kurios verčiasi farmacine veikla, išskyrus asmens sveikatos priežiūros įstaigas, kuriose veikia ligoninės vaistinės, ortopedijos įmoni […]
2) asmenys, pagal pareigas susiję tarpusavyje tiesioginio pavaldumo santykiais.
9. Privalomojo sveikatos draudimo taryba gali turėti visuomeninių patarėjų. Jų skaičius, funkcijos, kompetencija ir skyrimo (atrankos) tvarka nustatyta Tarybos nuostatuos […]
10. Privalomojo sveikatos draudimo tarybos nariai ir visuomeniniai patarėjai privalo deklaruoti privačius interesus Lietuvos Respublikos viešųjų ir privačių interesų deri […]
11. Privalomojo sveikatos draudimo tarybos posėdžiai yra teisėti, jeigu juose dalyvauja ne mažiau kaip 1/2 Privalomojo sveikatos draudimo tarybos narių. Privalomojo sveik […]
12. Privalomojo sveikatos draudimo tarybos nario įgaliojimai nutrūksta, kai:
1) pasibaigia Privalomojo sveikatos draudimo tarybos kadencijos laikas ir sveikatos apsaugos ministras patvirtina naują Privalomojo sveikatos draudimo tarybos sudėtį;
2) jis miršta;
3) jis atsistatydina ir sveikatos apsaugos ministras Tarybos nuostatuose nustatyta tvarka išbraukia jį iš Privalomojo sveikatos draudimo tarybos;
4) jį atšaukia deleguojanti institucija ar organizacija ir sveikatos apsaugos ministras Tarybos nuostatuose nustatyta tvarka išbraukia jį iš Privalomojo sveikatos draudim […]
5) teismas pripažįsta jį neveiksniu;
6) jis neatitinka šio straipsnio 7, 8 ir 10 dalyse nustatytų reikalavimų ir sveikatos apsaugos ministras Tarybos nuostatuose nustatyta tvarka išbraukia jį iš Privalomojo  […]
13. Privalomojo sveikatos draudimo tarybos nario įgaliojimams nutrūkus šio straipsnio 12 dalies 2–6 punktuose nurodytais pagrindais, likusiam Privalomojo sveikatos draudi […]
>>> 14. Tarybos nuostatuose nustatyta tvarka Privalomojo sveikatos draudimo tarybos nario įgaliojimai stabdomi, jeigu jam įstatymų nustatyta tvarka yra pradėtas ikiteisminis tyrimas dėl sunkaus ar labai sunkaus nusikaltimo padarymo, dėl nusikaltimo ar baudžiamojo nusižengimo valstybės tarnybai ir viešiesiems interesams, korupcinio pobūdžio nusikaltimo ar baudžiamojo nusižengimo padarymo ar dėl nusikaltimų, kuriais padaryta turtinė žala valstybei.

### 7160a8332a9c
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Privalomojo sveikatos draudimo taryba“, kuri paskutinį teisės aktą registre priėmė 2002-04-23
Register: „Privalomojo sveikatos draudimo taryba“ adopted 36 acts, the first 1999-02-11, the last 2002-04-23.

---

## Lietuvos Respublikos sveikatos sistemos įstatymas
Citing article, long: the part in question whole, the rest shortened:
59^5 straipsnis. Medicinos priemonių rinkos subjektų pareigos ir teisės
1. Medicinos priemonės gamintojas (arba medicinos priemonės gamintojo įgaliotas atstovas), procedūrinius rinkinius ir (arba) sistemas surenkantis ir (arba) sterilizuojantis asmuo privalo:
1) pateikti rinkai tik šio įstatymo 59^1 straipsnio 1 dalyje nurodytus reikalavimus atitinkančias medicinos priemones;
2) sveikatos apsaugos ministro įgaliotai institucijai, vykdančiai medicinos priemonių valstybinę priežiūrą, pareikalavus, pateikti Lietuvos Respublikos valstybine kalba p […]
3) užtikrinti, kad medicinos priemonės būtų gaminamos, gabenamos ir laikomos šią veiklą reglamentuojančių teisės aktų nustatyta tvarka;
4) sužinoję, kad medicinos priemonės neatitinka Reglamente (ES) 2017/745 arba Reglamente (ES) 2017/746 nustatytų reikalavimų, nedelsdami nutraukti jų pateikimą rinkai, at […]
5) neatlygintinai pateikti sveikatos apsaugos ministro įgaliotai institucijai medicinos priemonių pavyzdžius, kai šiai institucijai reikia patikrinti jų atitiktį šio įsta […]
6) ne vėliau kaip per mėnesį nuo medicinos priemonės bandymo, kurio metu pagal sveikatos apsaugos ministro įgaliotos institucijos prašymą kompetentingi subjektai įvertina […]
7) sudaryti sveikatos apsaugos ministro įgaliotos institucijos darbuotojams sąlygas patikrinti medicinos priemonių projektavimo, gamybos, surinkimo, sandėliavimo, laikymo […]
8) Reglamento (ES) 2017/745 arba Reglamento (ES) 2017/746, sveikatos apsaugos ministro ar jo įgaliotos institucijos nustatyta tvarka pranešti apie incidentus;
9) Reglamento (ES) 2017/745 arba Reglamento (ES) 2017/746, sveikatos apsaugos ministro ar jo įgaliotos institucijos nustatyta tvarka pranešti apie klinikinių tyrimų arba  […]
>>> 10) teikti sveikatos apsaugos ministro įgaliotai institucijai šio įstatymo 59^1 straipsnio 3, 4 dalyse nurodytą informaciją ir registruotis šio įstatymo [[59^1 straipsnio 10 dalyje]] nustatyta tvarka;
11) teikti sveikatos apsaugos ministro įgaliotai institucijai informaciją apie šio įstatymo 59^1 straipsnio 3 dalyje nurodytų duomenų pasikeitimą ir šio įstatymo 59^1 str […]
12) prie pateikiamos rinkai medicinos priemonės pridėti Reglamente (ES) 2017/745 arba Reglamente (ES) 2017/746 nurodytą informaciją apie medicinos priemonės tinkamą naudo […]
13) Reglamento (ES) 2017/745 arba Reglamento (ES) 2017/746 nustatyta tvarka teikti naudotojams vietos saugos pranešimus, parengtus Lietuvos Respublikos valstybine kalba;
14) sveikatos apsaugos ministro įgaliotai institucijai, vykdančiai medicinos priemonių valstybinę priežiūrą, pareikalavus, teikti Reglamente (ES) 2017/745 arba Reglamente […]
15) sveikatos apsaugos ministro įgaliotai institucijai, vykdančiai medicinos priemonių valstybinę priežiūrą, pareikalavus, teikti duomenis apie už atitiktį reglamentuojam […]
16) vykdyti kitas šio straipsnio 4 dalyje nurodytas pareigas.
2. Medicinos priemonės importuotojas ir platintojas privalo:
1) tiekti ar importuoti tik šio įstatymo 59^1 straipsnio 1 dalyje nurodytus reikalavimus atitinkančias medicinos priemones;
2) turėti tiekiamų ar importuojamų medicinos priemonių gamintojo arba medicinos priemonės gamintojo įgalioto atstovo, arba procedūrinius rinkinius ir (arba) sistemas sure […]
3) užtikrinti, kad medicinos priemonės būtų gabenamos, laikomos, tiekiamos ir importuojamos vadovaujantis medicinos priemonių gamintojų reikalavimais ir šią veiklą reglam […]
4) sužinoję, kad medicinos priemonės neatitinka Reglamente (ES) 2017/745 arba Reglamente (ES) 2017/746 nustatytų reikalavimų, nedelsdami nutraukti jų tiekimą, importą, at […]
5) neatlygintinai pateikti sveikatos apsaugos ministro įgaliotai institucijai medicinos priemonių pavyzdžius, kai šiai institucijai reikia patikrinti jų atitiktį šio įsta […]
6) ne vėliau kaip per mėnesį nuo medicinos priemonės bandymo, kurio metu pagal sveikatos apsaugos ministro įgaliotos institucijos prašymą kompetentingi subjektai įvertina […]
7) sužinoję apie incidentus, pranešti šių medicinos priemonių gamintojams arba jų įgaliotiems atstovams;
8) sudaryti sveikatos apsaugos ministro įgaliotos institucijos darbuotojams sąlygas patikrinti medicinos priemonių sandėliavimo, laikymo, tarnybines patalpas, paimti medi […]
9) kartu su tiekiama ar importuojama medicinos priemone teikti visą medicinos priemonės gamintojo numatytą informaciją apie medicinos priemonės tinkamą naudojimą, priežiū […]
10) registruotis šio įstatymo 59^1 straipsnio 10 dalyje nustatyta tvarka;
11) sveikatos apsaugos ministro įgaliotai institucijai, vykdančiai medicinos priemonių valstybinę priežiūrą, pareikalavus, teikti Reglamente (ES) 2017/745 arba Reglamente […]
12) vykdyti kitas šio straipsnio 4 dalyje nurodytas pareigas.
3. Sveikatos priežiūros įstaiga privalo:
1) užtikrinti, kad medicinos priemonės būtų laikomos, naudojamos ir prižiūrimos vadovaujantis medicinos priemonių gamintojų reikalavimais ir šią veiklą reglamentuojančių  […]
2) sužinojusi, kad medicinos priemonės neatitinka Reglamente (ES) 2017/745 arba Reglamente (ES) 2017/746 nustatytų reikalavimų, nedelsdama nutraukti jų naudojimą, informu […]
3) sudaryti sveikatos apsaugos ministro įgaliotos institucijos darbuotojams sąlygas patikrinti medicinos priemonių laikymo, naudojimo, tarnybines patalpas, paimti medicin […]
4) neatlygintinai pateikti sveikatos apsaugos ministro įgaliotai institucijai medicinos priemonių pavyzdžius, kai reikia patikrinti jų atitiktį šio įstatymo, Reglamento ( […]
5) Reglamento (ES) 2017/745 arba Reglamento (ES) 2017/746, sveikatos apsaugos ministro ar jo įgaliotos institucijos nustatyta tvarka pranešti apie incidentus;
6) vykdyti kitas šio straipsnio 4 dalyje nurodytas pareigas.
4. Visi medicinos priemonių rinkos subjektai privalo:
1) vykdyti sveikatos apsaugos ministro įgaliotos institucijos teisėtus reikalavimus, nurodymus ir sprendimus;
2) teikti teisingą ir neklaidinančią informaciją apie medicinos priemones;
3) bendradarbiauti su sveikatos apsaugos ministro įgaliota institucija siekiant išvengti nesaugių medicinos priemonių keliamo pavojaus, jį sumažinti arba pašalinti;
4) sveikatos apsaugos ministro įgaliotai institucijai, vykdančiai medicinos priemonių valstybinę priežiūrą, pareikalavus, pateikti rinkai tiekiamų dalių ir komponentų sau […]
5) vykdyti kitas Reglamente (ES) 2017/745 arba Reglamente (ES) 2017/746 nustatytas pareigas.
5. Medicinos priemonių rinkos subjektai turi teisę apskųsti sveikatos apsaugos ministro įgaliotos institucijos sprendimus Lietuvos Respublikos administracinių bylų teisen […]
6. Medicinos priemonių rinkos subjektai turi teisę gauti iš sveikatos apsaugos ministro įgaliotos institucijos informaciją apie jų medicinos priemonių įregistravimą, reik […]
TAR pastaba. 59^5 straipsnis įsigalioja po 6 mėnesių nuo Europos Komisijos pranešimo, kad Europos medicinos priemonių duomenų bazė EUDAMED visiškai atlieka savo funkcijas […]

Cited law (Lietuvos Respublikos sveikatos sistemos įstatymas): there is no heading „59^1 straipsnis“ in the law today.
Straipsnio „59^1 straipsnis“ antraštės puslapyje NĖRA. Gretimi rasti straipsniai: 58, 59, 59^2, 59^3, 59^4, 59^5, 59^6, 60 (iš viso antraščių: 101).

OLDER EDITION (2024-02-01) of the cited article:
59^1 straipsnis. Medicinos priemonių pateikimas rinkai ir tiekimas
1. Lietuvos Respublikos rinkai gali būti pateikiamos ir tiekiamos tik Reglamento (ES) 2017/745 arba Reglamento (ES) 2017/746 reikalavimus atitinkančios medicinos priemonė […]
2. Medicinos priemonių pateikimo rinkai ir tiekimo reikalavimus nustato Reglamentas (ES) 2017/745 arba Reglamentas (ES) 2017/746, šis įstatymas ir sveikatos apsaugos mini […]
3. Medicinos priemonių gamintojai, procedūrinius rinkinius ir (arba) sistemas surenkantys ir (arba) sterilizuojantys asmenys, turintys buveinę Lietuvos Respublikoje, prie […]
4. Šio straipsnio 3 dalyje nurodyti medicinos priemonių rinkos subjektai sveikatos apsaugos ministro įgaliotai institucijai turi pateikti duomenis apie Reglamente (ES) 20 […]
1) pagal užsakymą gaminamas medicinos priemones;
2) gaminamas in vitro diagnostikos medicinos priemones;
3) gaminamas medicinos priemones, skirtas veikimui įvertinti;
4) gaminamas I klasės medicinos priemones;
5) sistemas ir (arba) procedūrinius rinkinius;
6) sterilizuojamas sistemas ir (arba) procedūrinius rinkinius.
5. Jeigu medicinos priemonės gamintojas neturi buveinės Europos ekonominės erdvės valstybėje, duomenis pagal šio straipsnio 3 dalį turi pateikti medicinos priemonės gamin […]
6. Šio straipsnio 3 ir (arba) 5 dalyse nurodyti asmenys gali pateikti rinkai šio straipsnio 4 dalyje nurodytas medicinos priemones tik jas įregistravę šio straipsnio 3 da […]
7. Sveikatos apsaugos ministro įgaliota institucija neįregistruoja šio straipsnio 4 dalyje nurodytų pateikiamų medicinos priemonių, jeigu:
1) pateikti ne visi reikalaujami dokumentai ir asmuo per 30 dienų nuo pranešimo apie trūkumus gavimo dienos nepašalina nurodytų trūkumų;
2) pateikti dokumentai netinkamai įforminti ir asmuo per 30 dienų nuo pranešimo apie trūkumus gavimo dienos nepašalina nurodytų trūkumų;
3) pateikti suklastoti dokumentai;
4) medicinos priemonės neatitinka Reglamento (ES) 2017/745 arba Reglamento (ES) 2017/746 reikalavimų ir asmuo per 30 dienų nuo pranešimo apie trūkumus gavimo dienos nepaš […]
8. Sveikatos apsaugos ministro įgaliota institucija priima sprendimą sustabdyti šio straipsnio 3 dalyje nurodytą medicinos priemonių registracijos galiojimą 90 dienų term […]
1) yra gautas šio straipsnio 3 ir (arba) 5 dalyse nurodyto asmens prašymas arba, sveikatos apsaugos ministro įgaliotai institucijai, vykdančiai medicinos priemonių valsty […]
2) nustatoma, kad įregistruotos medicinos priemonės neatitinka Reglamento (ES) 2017/745 arba Reglamento (ES) 2017/746 reikalavimų ir asmuo per 30 dienų nuo pranešimo apie […]
3) šio straipsnio 3 ir (arba) 5 dalyse nurodyti asmenys nesilaiko šio įstatymo ir Reglamento (ES) 2017/745 arba Reglamento (ES) 2017/746 reikalavimų ir šie asmenys per 30 […]
9. Sprendimas panaikinti šio straipsnio 3 dalyje nurodytų medicinos priemonių registracijos galiojimo sustabdymą priimamas, kai šio straipsnio 3 ir (arba) 5 dalyse nurody […]
10. Draudžiama pateikti rinkai medicinos priemones jų registracijos galiojimo sustabdymo laikotarpiu.
11. Medicinos priemonių gamintojai, medicinos priemonių gamintojų įgaliotieji atstovai, medicinos priemonių importuotojai ir medicinos priemonių platintojai, pateikiantys […]
12. Sveikatos apsaugos ministro įgaliota institucija panaikina šio straipsnio 3 dalyje nurodytų medicinos priemonių registracijos galiojimą, jeigu:
1) yra šio straipsnio 3 ir (arba) 5 dalyse nurodyto asmens prašymas;
2) nustatoma, kad šio straipsnio 3 ir (arba) 5 dalyse nurodytas juridinis asmuo yra likviduotas, fizinis asmuo – miręs;
3) nustatoma, kad šio straipsnio 3 ir (arba) 5 dalyse nurodytas asmuo pateikė suklastotus dokumentus;
4) per šio straipsnio 9 dalyje nustatytą terminą nepašalinami trūkumai, dėl kurių buvo sustabdytas medicinos priemonių registracijos galiojimas, ir subjektas nesikreipė d […]
5) per šio straipsnio 9 dalyje nustatytą terminą asmuo nesikreipė dėl medicinos priemonių registracijos galiojimo sustabdymo panaikinimo, kai medicinos priemonių registra […]
13. Draudžiama ne prekybos patalpose medicinos priemones pateikti rinkai ir (arba) tiekti medicinos priemonių naudotojams. Šis draudimas netaikomas medicinos priemonių pa […]
14. Sustabdžius medicinos priemonių registracijos galiojimą šio straipsnio 8 dalies 2 ar 3 punkte nurodytais pagrindais arba panaikinus medicinos priemonių registracijos  […]
TAR pastaba. 59^1 straipsnio žemiau išdėstyta redakcija pagal įstatymą Nr. XIV-1060.

OLDER EDITION (2024-02-01) of the citing provision (59^5 str. 1 d. 10 p.):
1. Medicinos priemonės gamintojas (arba medicinos priemonės gamintojo įgaliotas atstovas), procedūrinius rinkinius ir (arba) sistemas surenkantis ir (arba) sterilizuojantis asmuo privalo:
1) pateikti rinkai tik šio įstatymo 59^1 straipsnio 1 dalyje nurodytus reikalavimus atitinkančias medicinos priemones;
2) sveikatos apsaugos ministro įgaliotai institucijai, vykdančiai medicinos priemonių valstybinę priežiūrą, pareikalavus, pateikti Lietuvos Respublikos valstybine kalba parengtus dokumentus, įrodančius medicinos priemonių atitiktį Reglamento (ES) 2017/745 arba Reglamento (ES) 2017/746 reikalavimams, ir medicinos priemonių techninių dokumentų kopijas, patvirtintas įstatymų nustatyta tvarka;
3) užtikrinti, kad medicinos priemonės būtų gaminamos, gabenamos ir laikomos šią veiklą reglamentuojančių teisės aktų nustatyta tvarka;
4) sužinoję, kad medicinos priemonės neatitinka Reglamente (ES) 2017/745 arba Reglamente (ES) 2017/746 nustatytų reikalavimų, nedelsdami nutraukti jų pateikimą rinkai, atšaukti ir (arba) pašalinti jas iš rinkos, informuoti apie tai sveikatos apsaugos ministro įgaliotą instituciją, galimus šių medicinos priemonių naudotojus bei susijusius medicinos priemonių rinkos subjektus ir imtis kitų reikiamų veiksmų keliamam pavojui pašalinti;
5) neatlygintinai pateikti sveikatos apsaugos ministro įgaliotai institucijai medicinos priemonių pavyzdžius, kai šiai institucijai reikia patikrinti jų atitiktį šio įstatymo, Reglamento (ES) 2017/745 arba Reglamento (ES) 2017/746 ir kitų teisės aktų, reglamentuojančių medicinos priemonių pateikimą rinkai, reikalavimams;
6) ne vėliau kaip per mėnesį nuo medicinos priemonės bandymo, kurio metu pagal sveikatos apsaugos ministro įgaliotos institucijos prašymą kompetentingi subjektai įvertina medicinos priemonės techninių charakteristikų atitiktį nustatytiems reikalavimams, išvadų gavimo dienos kompensuoti sveikatos apsaugos ministro įgaliotai institucijai bandymo išlaidas, jeigu atliekant bandymą buvo nustatyta, kad medicinos priemonė neatitinka šio įstatymo, Reglamento (ES) 2017/745 arba Reglamento (ES) 2017/746 ir kitų teisės aktų, reglamentuojančių medicinos priemonių pateikimą rinkai, reikalavimų, arba jeigu medicinos priemonių rinkos subjektas pageidavo papildomo ar pakartotinio bandymo, o šio bandymo išvados sutampa su pirminio bandymo išvadomis;
7) sudaryti sveikatos apsaugos ministro įgaliotos institucijos darbuotojams sąlygas patikrinti medicinos priemonių projektavimo, gamybos, surinkimo, sandėliavimo, laikymo, tarnybines patalpas, paimti medicinos priemonių pavyzdžius (arba suteikti prieigą prie jų), juos tirti ir bandyti;
8) Reglamento (ES) 2017/745 arba Reglamento (ES) 2017/746, sveikatos apsaugos ministro ar jo įgaliotos institucijos nustatyta tvarka pranešti apie incidentus;
9) Reglamento (ES) 2017/745 arba Reglamento (ES) 2017/746, sveikatos apsaugos ministro ar jo įgaliotos institucijos nustatyta tvarka pranešti apie klinikinių tyrimų arba veiksmingumo tyrimų metu įvykusius nepageidaujamus įvykius, jeigu jie yra atsakingi už klinikinių tyrimų arba veiksmingumo tyrimų organizavimą ir įgyvendinimą (užsakovai); šiame punkte nustatyta tvarka apie nepageidaujamus įvykius turi pranešti ir kiti, medicinos priemonės gamintojo paskirti, asmenys;
10) teikti sveikatos apsaugos ministro įgaliotai institucijai šio įstatymo 59^1 straipsnio 3, 4 dalyse nurodytą informaciją ir registruotis šio įstatymo 59^1 straipsnio 10 dalyje nustatyta tvarka;
11) teikti sveikatos apsaugos ministro įgaliot […]

### 0c1f5d944c7f
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „59^1 straipsnio 10 dalyje“ veda į  sveikatos sistemos įstatymas 59^1 str. 10 d., bet tekstas, kuris ten buvo 2024-02-01 redakcijoje, dabar yra 59^1 str. 9 d.
Reference: „59^1 straipsnio 10 dalyje“ at 59^5 str. 1 d. 10 p.

---

## Lietuvos Respublikos viešųjų pirkimų įstatymas
Citing article, whole:
10 straipsnis. Vidaus sandoriai
1. Šio įstatymo reikalavimai netaikomi vidaus sandoriams, kuriuos perkančioji organizacija sudaro su kita perkančiąja organizacija, kai yra visos šios sąlygos kartu:
1) perkančioji organizacija kitą perkančiąją organizaciją kontroliuoja kaip savo pačios tarnybą ar struktūrinį padalinį, darydama lemiamą įtaką jos strateginiams tikslams ir reikšmingiems sprendimams, įskaitant sprendimus dėl: ilgalaikio turto investavimo, perleidimo, nuomos, įkeitimo, hipotekos; kitų ūkio subjektų akcijų įsigijimo arba perleidimo; teisės valdyti ūkio subjekto (subjektų) skyrius perdavimo. Tokią kontrolę gali atlikti ir kitas juridinis asmuo, kurį patį tokiu pačiu būdu kontroliuoja perkančioji organizacija;
2) per paskutinius 3 finansinius metus daugiau kaip 80 procentų kontroliuojamos perkančiosios organizacijos gautų vidutinių pajamų iš pirkimo–pardavimo sutarčių sudaro pajamos, gautos iš sutarčių, sudarytų su kontroliuojančia perkančiąja organizacija ar su juridiniais asmenimis, kuriuos kontroliuoja ta perkančioji organizacija, ir skirtų jos (jų) poreikiams tenkinti ar funkcijoms atlikti. Jeigu kontroliuojama perkančioji organizacija vykdė veiklą trumpiau kaip 3 finansinius metus, tai atitinkami rezultatai turi būti numatyti pagal jos veiklos planus;
3) kontroliuojamoje perkančiojoje organizacijoje nėra tiesioginio privataus kapitalo dalyvavimo.
2. Vidaus sandoris gali būti sudaromas tik išimtiniu atveju, kai tenkinamos šio straipsnio 1 dalyje išdėstytos sąlygos ir kai:
1) perkant viešojo pirkimo būdu būtų neįmanoma užtikrinti paslaugos teikimo nepertraukiamumo, geros kokybės ir prieinamumo arba
2) įsigyjamos viešosios paslaugos, administruojamos vadovaujantis Lietuvos Respublikos vietos savivaldos įstatymo 9 straipsnio 2 dalimi arba
2 dalies 2 punkto redakcija nuo 2023-04-01:
>>> 2) įsigyjamos viešosios paslaugos, administruojamos vadovaujantis Lietuvos Respublikos vietos savivaldos įstatymo [[55 straipsnio 2 dalimi]] arba
3) vidaus administravimui reikalingas paslaugas įsigyja perkančiosios organizacijos, kurios yra valstybės įmonės, akcinės bendrovės ir uždarosios akcinės bendrovės, kuriose valstybei nuosavybės teise priklausančios akcijos suteikia daugiau kaip 1/2 balsų visuotiniame akcininkų susirinkime.
3. Siekdama sukurti sąlygas vidaus sandorių sudarymo priežiūrai, perkančioji organizacija:
1) tvirtindama šio įstatymo 26 straipsnio 1 dalyje nurodytus einamaisiais kalendoriniais metais planuojamų atlikti pirkimų planus, juose pateikia informaciją apie planuojamus atlikti šiame straipsnyje nurodytus pirkimus;
2) reikalauja iš tiekėjo, kad vykdant vidaus sandorius sąskaitos už įsigyjamas prekes, paslaugas ir darbus (toliau – sąskaitos faktūros) būtų teikiamos šio įstatymo 22 straipsnio 3 dalyje nustatyta tvarka;
3) per 15 dienų nuo vidaus sandorio sudarymo ar nuo kiekvieno jo pakeitimo, bet ne vėliau kaip iki pirmojo mokėjimo pagal juos pradžios, Centrinėje viešųjų pirkimų informacinėje sistemoje Viešųjų pirkimų tarnybos nustatyta tvarka paskelbia sudarytą sutartį ir visus jos pakeitimus;
4) per 30 dienų nuo ataskaitinių kalendorinių metų pabaigos Viešųjų pirkimų tarnybai jos nustatyta tvarka pateikia visų per kalendorinius metus atliktų šiame straipsnyje nurodytų pirkimų ataskaitą.
4. Šiame straipsnyje nustatyti reikalavimai taikomi visu vidaus sandorio galiojimo laikotarpiu.
5. Šio straipsnio nuostatos taikomos ir tuo atveju, kai kontroliuojamoji perkančioji organizacija sudaro sutartį su ją kontroliuojančia perkančiąja organizacija ar kita tos perkančiosios organizacijos kontroliuojamąja perkančiąja organizacija, jeigu perkančiojoje organizacijoje, su kuria sudaroma sutartis, nėra tiesioginio privataus kapitalo dalyvavimo.
6. Šio straipsnio 2 dalyje nurodytas vidaus administravimas turi būti suprantamas kaip veikla, kuria užtikrinamas perkančiosios organizacijos savarankiškas funkcionavimas (struktūros tvarkymas, teisinės paslaugos, dokumentų, personalo, turimų materialinių ir finansinių išteklių valdymas).
10^1^ straipsnis. Bendradarbiavimo sutartys
1. Šio įstatymo reikalavimai netaikomi bendradarbiavimo sutartims, kurias sudaro dvi ar daugiau perkančiųjų organizacijų, kai yra visos šios sąlygos kartu:
1) sutartimi nustatomas ar įgyvendinamas dalyvaujančių perkančiųjų organizacijų bendradarbiavimas, siekiant užtikrinti, kad, teikiant viešąsias paslaugas, būtų siekiama Vyriausybės patvirtintų bendrų jų tikslų;
2) bendradarbiavimas įgyvendinamas vadovaujantis vien su viešuoju interesu susijusiais motyvais;
3) dalyvaujančios perkančiosios organizacijos rinkoje vykdo mažiau kaip 20 procentų tos veiklos, kurią apima bendradarbiavimas. Vertinant, ar perkančioji organizacija atitinka šią sąlygą, atsižvelgiama į 3 metų iki sutarties sudarymo duomenis apie šios perkančiosios organizacijos vidutinę bendrąją apyvartą iš tos veiklos arba į kitą perkančiosios organizacijos ta veikla grindžiamą rodiklį. Jeigu bendradarbiavimo sutartį sudaranti perkančioji organizacija veiklą vykdo trumpiau kaip 3 finansinius metus ar dėl jos reorganizavimo šioje dalyje nurodyti duomenys yra nebeaktualūs, vertinant, ar ji atitinka šią sąlygą, gali būti remiamasi jos veiklos planais.
2. Šio straipsnio 1 dalies 1 punkte numatytas reikalavimas Vyriausybei patvirtinti bendrus tikslus netaikomas bendradarbiavimo sutartims, kurias sudaro dvi ar daugiau perkančiųjų organizacijų, kai toks bendradarbiavimas skirtas ypatingos svarbos infrastruktūros viešosios paslaugos nepertraukiamumo užtikrinimui avarijų, sutrikimų, gedimų ir (ar) ekstremaliųjų įvykių atveju.
KETVIRTASIS SKIRSNIS
PIRKIMŲ YPATUMAI

Cited law (Lietuvos Respublikos vietos savivaldos įstatymas), 55 straipsnis today:
55 straipsnis. Viešųjų paslaugų teikimo administravimas
1. Savivaldybė administruoja ir užtikrina viešųjų paslaugų teikimą gyventojams, nustatydama šių paslaugų teikimo būdą, taisykles ir režimą, steigdama biudžetines ir viešąsias įstaigas, savivaldybės įmones, akcines bendroves, įstatymų ir kitų teisės aktų nustatyta tvarka parinkdama viešųjų paslaugų teikėjus ir įgyvendindama viešųjų paslaugų teikimo priežiūrą ir kontrolę.
2. Savivaldybė gali steigti naujus viešųjų paslaugų teikėjus ir (ar) Lietuvos Respublikos viešųjų pirkimų įstatymo arba Lietuvos Respublikos pirkimų, atliekamų vandentvarkos, energetikos, transporto ar pašto paslaugų srities perkančiųjų subjektų, įstatymo, arba Lietuvos Respublikos koncesijų įstatymo nustatyta tvarka pavesti viešųjų paslaugų teikimą jau įsteigtam viešųjų paslaugų teikėjui, kai:
1) teikiamos vandens tiekimo, nuotekų valymo, šilumos tiekimo, atliekų tvarkymo, keleivių vežimo, teritorijų ir gatvių priežiūros ir tvarkymo, maitinimo švietimo, socialinės globos arba sveikatos priežiūros įstaigose paslaugos arba
2) teikiant viešąsias paslaugas turi būti valdomas ir naudojamas savivaldybių ar savivaldybių juridinių asmenų nekilnojamasis turtas ir kitas ūkio subjektas tokios paslaugos negalėtų teikti savo patalpose, arba
3) pagal šio įstatymo 56 straipsnį steigiant naują juridinį asmenį ar pavedant vykdyti šios viešosios paslaugos teikimą, kai šios paslaugos teikimas yra ūkinė veikla, jau veikiančiai savivaldybės valdomai įmonei buvo gautas Lietuvos Respublikos konkurencijos tarybos sutikimas, arba
4) savivaldybių nekilnojamasis turtas: koncertų salės, muziejai, parodų rūmai, bibliotekos, kultūros namai, teatrai, sporto salės, maniežai, stadionai, baseinai, naudojamas viešosioms paslaugoms teikti švietimo, kultūros, sporto srityse ir su jomis susijusiai ūkinei veiklai vykdyti, jeigu toks objektas yra vienintelis savivaldybės teritorijoje ar seniūnijoje.
3. Kai viešosios paslaugos teikimas yra ūkinė veikla, kaip ji apibrėžiama Lietuvos Respublikos konkurencijos įstatyme, turi būti įgyvendinti šio įstatymo 56 straipsnyje nustatyti reikalavimai. Šio straipsnio 2 dalies 1, 2 ir 4 punktuose nurodytais atvejais šio įstatymo 56 straipsnyje nustatyti reikalavimai ir Konkurencijos įstatymo 4 straipsnyje nustatyti reikalavimai ir draudimai nėra taikomi.
TAR pastaba. Pripažinti, kad Lietuvos Respublikos vietos savivaldos įstatymo 55 straipsnio 3 dalies (2023 m. birželio 29 d. redakcija, TAR, 2023-07-05, Nr. 14000) nuostata „[Š]io straipsnio 2 dalies 1, 2 ir 4 punktuose nurodytais atvejais šio įstatymo 56 straipsnyje nustatyti reikalavimai ir Konkurencijos įstatymo 4 straipsnyje nustatyti reikalavimai ir draudimai nėra taikomi“ prieštarauja Lietuvos Respublikos Konstitucijos 46 straipsnio 1, 3, 4 dalims, 120 straipsnio 2 daliai, konstituciniam teisinės valstybės principui.
Nr. KT80-N11/2024, 2024-10-10, paskelbta TAR 2024-10-10, i. k. 2024-17806
4. Jeigu seniūnija, vadovaudamasi šio įstatymo 54 straipsnio 2 dalyje numatytu savivaldybės tarybos sprendimu, pati teikia viešąsias paslaugas, šioms paslaugoms administruoti paskiriamas savivaldybės administracijos struktūrinis padalinys.

OLDER EDITION (2023-01-01) of the cited article:
55 straipsnis. Savivaldybių veiklos priežiūra
1. Kaip savivaldybės laikosi įstatymų, kaip vykdo Vyriausybės sprendimus, Savivaldybių administracinės priežiūros įstatymo nustatyta tvarka prižiūri Vyriausybės skiriami valstybės pareigūnai – Vyriausybės atstovai.
2. Gyventojų skundus dėl savivaldybės pareigūnų piktnaudžiavimo ar biurokratizmo tiria Seimo kontrolieriai; jų įgaliojimai nustatyti Seimo kontrolierių įstatyme.
3. Savivaldybės institucijų ir valstybės tarnautojų aktai ar veiksmai, pažeidžiantys gyventojų, institucijų, įstaigų, įmonių ir organizacijų teises, gali būti skundžiami Administracinių bylų teisenos įstatymo nustatyta tvarka.
4. Savivaldybių funkcijos ir teisių apribojimai, kai skelbiama karo ir (ar) nepaprastoji padėtis, nustatoma specialiuose įstatymuose.
TRYLIKTASIS SKIRSNIS
SAVIVALDYBIŲ ATRIBUTIKA IR RAŠTVEDYBA

Cited law (where the old text stands now), 70 straipsnis today:
70 straipsnis. Savivaldybių veiklos priežiūra
1. Ar savivaldybės laikosi Konstitucijos ir įstatymų, ar vykdo Vyriausybės sprendimus, Lietuvos Respublikos savivaldybių administracinės priežiūros įstatymo nustatyta tvarka prižiūri Vyriausybės skiriami valstybės pareigūnai – Vyriausybės atstovai.
2. Gyventojų skundus dėl savivaldybės pareigūnų piktnaudžiavimo ar biurokratizmo tiria Seimo kontrolieriai; jų įgaliojimai nustatyti Lietuvos Respublikos Seimo kontrolierių įstatyme.
3. Savivaldybės institucijų ir valstybės tarnautojų aktai ar veiksmai, pažeidžiantys gyventojų, institucijų, įstaigų, įmonių ir organizacijų teises, gali būti skundžiami Administracinių bylų teisenos įstatymo nustatyta tvarka.
4. Savivaldybių funkcijos ir teisių apribojimai, kai įvedama karo ir (ar) nepaprastoji padėtis, nustatomi įstatymuose.

OLDER EDITION (2023-01-01) of the citing provision (10 str. 2 d. 2 p.):
2. Vidaus sandoris gali būti sudaromas tik išimtiniu atveju, kai tenkinamos šio straipsnio 1 dalyje išdėstytos sąlygos ir kai:
1) perkant viešojo pirkimo būdu būtų neįmanoma užtikrinti paslaugos teikimo nepertraukiamumo, geros kokybės ir prieinamumo arba
2) įsigyjamos viešosios paslaugos, administruojamos vadovaujantis Lietuvos Respublikos vietos savivaldos įstatymo 9 straipsnio 2 dalimi arba
2 dalies 2 punkto redakcija nuo 2023-04-01:
2) įsigyjamos viešosios paslaugos, administruojamos vadovaujantis Lietuvos Respublikos vietos savivaldos įstatymo 55 straipsnio 2 dalimi arba
3) vidaus administravimui reikalingas paslaugas įsigyja perkančiosios organizacijos, kurios yra valstybės įmonės, akcinės bendrovės ir uždarosios akcinės bendrovės, kuriose valstybei nuosavybės teise priklausančios akcijos suteikia daugiau kaip 1/2 balsų visuotiniame akcininkų susirinkime.

### 71f7ee8a0fa8
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „55 straipsnio 2 dalimi“ veda į  vietos savivaldos įstatymas 55 str. 2 d., bet tekstas, kuris ten buvo 2023-01-01 redakcijoje, dabar yra 70 str. 2 d.
Reference: „55 straipsnio 2 dalimi“ at 10 str. 2 d. 2 p.

---

## Lietuvos Respublikos įstatymas dėl užsieniečių teisinės padėties
Citing article, whole:
118 straipsnis. Sprendimo sulaikyti užsienietį pakartotinis svarstymas
1. Išnykus užsieniečio sulaikymo pagrindams, užsienietis turi teisę, o Valstybės sienos apsaugos tarnyba nedelsdama privalo kreiptis į apylinkės teismą pagal užsieniečio buvimo vietą su prašymu pakartotinai svarstyti sprendimą sulaikyti užsienietį, išskyrus atvejus, kai užsienietis iš sulaikymo vietos paleidžiamas šio straipsnio 5 dalyje nurodytu pagrindu. Jeigu užsienietis, kuris yra sulaikytas šio Įstatymo 113 straipsnio 1 ir 2 dalyse nurodytais pagrindais, pateikia prašymą suteikti prieglobstį, Valstybės sienos apsaugos tarnyba nedelsdama privalo kreiptis į apylinkės teismą su prašymu pakartotinai svarstyti sprendimą sulaikyti prieglobsčio prašytoją.
2. Teismas, gavęs užsieniečio ar Valstybės sienos apsaugos tarnybos prašymą pakartotinai svarstyti sprendimą dėl užsieniečio sulaikymo, ne vėliau kaip per 10 dienų nuo prašymo priėmimo dienos pakartotinai svarsto sprendimą sulaikyti užsienietį ir priima vieną iš šių sprendimų:
1) palikti galioti sprendimą sulaikyti užsienietį;
2) pakeisti sprendimą sulaikyti užsienietį;
3) panaikinti sprendimą sulaikyti užsienietį.
>>> 3. Šio straipsnio [[3 dalyje]] išvardyti apylinkės teismo sprendimai įsigalioja jų priėmimo dieną.
4. Teismo sprendimas gali būti skundžiamas šio Įstatymo 117 straipsnio 1 dalyje nustatyta tvarka.
5. Jeigu dėl teisinių ar kitų objektyvių priežasčių nebėra pagrįstos tikimybės užsienietį išsiųsti iš Lietuvos Respublikos, Valstybės sienos apsaugos tarnyba nedelsdama priima sprendimą paleisti užsienietį iš sulaikymo vietos ir apie tai informuoja sprendimą sulaikyti užsienietį priėmusį teismą.

Cited place: in the same article, shown above.

### 2dddbe9c20cb
Tool says: the provision refers to itself.
Details: 118 str. 3 d. nurodo pats save: „3 dalyje“ veda į 118 str. 3 d.
Reference: „3 dalyje“ at 118 str. 3 d.

---

## Lietuvos Respublikos individualių (personalinių) įmonių ir ūkinių bendrijų atleidimo nuo nesumokėtų privalomojo sveikatos draudimo įmokų, baudų ir delspinigių į
Citing article, whole:
2 straipsnis. Atleidimas nuo nesumokėtų privalomojo sveikatos draudimo įmokų ir baudų bei delspinigių
1. Individualios (personalinės) įmonės ir ūkinės bendrijos, nevykdžiusios komercinės ūkinės veiklos ir dėl šios priežasties negavusios bet kurios rūšies pajamų laikotarpiu nuo 2000 m. sausio 1 d. iki 2000 m. spalio 31 d., ir tai deklaravusios teisės aktų nustatyta tvarka, atleidžiamos nuo nesumokėtų privalomojo sveikatos draudimo įmokų už šių įmonių savininkus bei ūkinių bendrijų narius ir baudų bei delspinigių už laikotarpį nuo 2000 m. sausio 1 d. iki 2000 m. spalio 31 d.
>>> 2. Atleidimo nuo nesumokėtų privalomojo sveikatos draudimo įmokų, baudų ir delspinigių, nurodytų šio straipsnio 1 dalyje už laikotarpį nuo 2000 m. sausio 1 d. iki 2000 m. spalio 31 d., tvarką nustato Vyriausybė.
3. Iki šio Įstatymo įsigaliojimo sumokėtos privalomojo sveikatos draudimo įmokų, delspinigių ir baudų sumos negrąžinamos.
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
RESPUBLIKOS PREZIDENTAS VALDAS ADAMKUS
______________

### x07edd25379e
Tool says: a time limit had passed before the law was adopted.
Details: terminas 2000-10-31 ankstesnis už priėmimo datą 2002-09-24 | limit: 2000-10-31, adopted: 2002-09-24

---

## Lietuvos Respublikos akcinių bendrovių įstatymas
Citing article, whole:
12 straipsnis. Likvidatoriaus įgaliojimai
1. Likvidatorius turi bendrovės valdybos teises ir pareigas. Jis atstovauja likviduojamai bendrovei teisme, santykiuose su valstybinėmis valdžios ir valdymo institucijomis, kitais juridiniais ir fiziniais asmenimis.
2. Bendrovės likvidatorius:
1) atlieka materialinių, finansinių vertybių inventorizaciją ir surašo jų priėmimo aktą, sudaro likvidavimo laikotarpio pradžios bendrovės finansinę atskaitomybę (likvidavimo balansą);
2) baigia vykdyti prievoles pagal anksčiau sudarytus sandorius ir sudaro naujus sandorius pagal savo kompetenciją;
3) baigia sandorius su bendrovės kreditoriais ir debitoriais;
4) paskirsto akcininkams likusį bendrovės turtą;
5) sudaro bendrovės likvidavimo aktą;
6) kreipiasi į Vertybinių popierių komisiją, kad ši išregistruotų akcijas (panaikintų akcijų įregistravimą), jei akcinė bendrovė likviduojama
>>> 7) perduoda likviduotos bendrovės dokumentus saugoti Archyvų įstatymo nustatyta tvarka
8) pateikia Lietuvos Respublikos įmonių rejestro tvarkytojui dokumentus, reikalingus likviduotą bendrovę išregistruoti iš Lietuvos Respublikos įmonių rejestro.
3. Jei bendrovės likvidavimas trunka keletą metų, po kiekvienų ūkinių metų pabaigos per 3 mėnesius likvidatorius sudaro metinę finansinę atskaitomybę ir likvidavimo ataskaitą. Su šiais dokumentais turi teisę susipažinti visi akcininkai ir tiesiogiai suinteresuoti tretieji asmenys.
4. Likvidatorius yra atsakingas bendrovei ir tretiesiems asmenims už nuostolius, kurie susidarė dėl jo kaltės.
5. Akcininkai, turintys akcijų, kurių nominali vertė sudaro ne mažiau kaip 1/10 įstatinio kapitalo, turi teisę kreiptis į teismą pakeisti likvidatorių.
III SKIRSNIS
BENDROVĖS BEI AKCININKŲ TEISĖS IR PAREIGOS

### 880fd024d903
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 1995-12-30: Lietuvos Respublikos archyvų įstatymas
Register: the cited law is not in force since 1995-12-30.

---

## Lietuvos Respublikos akcinių bendrovių įstatymas
Citing article, whole:
44 straipsnis. Įstatinio kapitalo didinimas iš bendrovės lėšų
1. Įstatinis kapitalas gali būti didinamas visuotinio susirinkimo nutarimu iš nepaskirstytojo rezultato, akcijų priedų ar rezervų išleidžiant naujas akcijas, kurios nemokamai perduodamos akcininkams, arba padidinant anksčiau išleistų akcijų nominalias vertes.
2. Padidinti įstatinį kapitalą visuotinis susirinkimas nutaria vadovaudamasis bendrovės finansine atskaitomybe, sudaryta ne anksčiau kaip prieš 30 dienų.
3. Iš nepaskirstytojo pelno, akcijų priedų ar rezervų draudžiama didinti bendrovės įstatinį kapitalą, kol nepadengti finansinėje atskaitomybėje apskaityti bendrovės nuostoliai.
>>> 4. Padidinus įstatinį kapitalą iš bendrovės lėšų, bendrovės įstatų pakeitimai registruojami Įmonių rejestro įstatymo nustatyta tvarka. Kartu su kitais dokumentais įmonių rejestro tvarkytojui pateikiama ir bendrovės finansinė atskaitomybė (balansas).
5. Kai bendrovė iš nepaskirstytojo pelno, akcijų priedų ar rezervų didina įstatinį kapitalą, akcininkai turi teisę nemokamai gauti naujų akcijų, kurių skaičius būtų proporcingas jiems nuosavybės teise priklausančių akcijų nominaliai vertei, išskyrus šio įstatymo 35 straipsnio antrojoje dalyje ir šio straipsnio šeštojoje dalyje numatytus atvejus. Akcijos skiriamos pagal susirinkimo dienos bendrovės akcininkų sąrašą ir tą dieną nuosavybės teise priklausančių akcijų nominalią vertę.
6. Kai bendrovė iš nepaskirstytojo pelno, akcijų priedų (nominalios vertės perviršijimo) ar rezervų didina įstatinį kapitalą, vykdydama visuotinio akcininkų susirinkimo ar teismo sprendimą ištaisyti įstatinio kapitalo formavimo ar didinimo metu padarytus pažeidimus, proporcingai nuosavybės teise priklausiusioms akcijoms naujų akcijų nemokamai pirmiausia gauna akcininkai, kurių turtinės teisės buvo pažeistos. Visuotinis akcininkų susirinkimas gali priimti sprendimą perskirstant akcijas ištaisyti įstatinio kapitalo formavimo ar didinimo metu padarytus pažeidimus, jei akcininkams, kuriems po padaryto pažeidimo nuosavybės teise priklausė daugiau ar didesnės nominalios vertės akcijų nei turėjo priklausyti, visuotinio akcininkų susirinkimo dieną (kai priimamas sprendimas ištaisyti pažeidimą) nuosavybės teise priklauso ne mažiau ar ne mažesnės nominalios vertės akcijų nei reikia pažeidimams ištaisyti ir jei šie akcininkai raštiškai su tokiu sprendimu sutinka.
7. Įregistravusi padidėjusį įstatinį kapitalą, valdyba įstatuose nustatyta tvarka praneša akcininkams apie naujų akcijų įsigijimo tvarką. Jeigu per 6 mėnesius nuo pranešimo dienos akcininkai nepareikalauja akcijų, tai bendrovė turi teisę realizuoti jas visuotinio akcininkų susirinkimo nustatyta tvarka. Jei akcijos nematerialios, tai naujos akcijos įrašomos į vertybinių popierių sąskaitas jas kredituojant.
8. Naujos akcijos suteikia akcininkams lygias teises su kitais tos pačios klasės akcijas turinčiais akcininkais gauti dividendą už tuos ūkinius metus, kuriais buvo išleistos naujos akcijos.

### 16f6128d04ea
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2004-01-01: Lietuvos Respublikos įmonių rejestro įstatymas
Register: the cited law is not in force since 2004-01-01.

---

## Lietuvos Respublikos aplinkos apsaugos įstatymas
Citing article, whole:
37 straipsnis. Pareigūnai, turintys teisę tirti juridinių asmenų padarytus pažeidimus, surašyti juridinių asmenų padarytų pažeidimų protokolus ir nagrinėti bylas dėl ekonominių sankcijų skyrimo
¶1 Juridinių asmenų padarytus pažeidimus tiria, juridinių asmenų padarytų pažeidimų protokolus surašo ir bylas dėl ekonominių sankcijų skyrimo nagrinėja:
1) vyriausieji valstybiniai aplinkos apsaugos inspektoriai – dėl šio įstatymo 55–58 straipsniuose, 58^1 straipsnyje (dėl dažų, lakų, transporto priemonių pakartotinės apdailos produktų naudojimo Lietuvos Respublikos teritorijoje), 59–109 straipsniuose, 109^1 straipsnio pirmojoje, antrojoje, trečiojoje, ketvirtojoje, penktojoje, šeštojoje, septintojoje, devintojoje dalyse, 110, 110^1 straipsniuose, 110^3 straipsnio pirmojoje dalyje, 110^4–128 straipsniuose numatytų pažeidimų;
2) neteko galios nuo 2021-07-01;
3) neteko galios nuo 2021-07-01;
4) Lietuvos geologijos tarnybos prie Aplinkos ministerijos įgalioti valstybės tarnautojai – dėl šio įstatymo 113 ir 115^ straipsniuose numatytų pažeidimų;
>>> 5) Lietuvos transporto saugos administracijos įgalioti pareigūnai, kitų valstybinę kelių transporto kontrolę atliekančių viešojo administravimo subjektų įgalioti pareigūnai – dėl šio įstatymo [[90 straipsnio 1, 2, 5, 6 dalyse]], 91 straipsnio 1, 2, 6, 7 dalyse numatytų pažeidimų, padarytų keliuose ir kelių apsaugos zonose;
6) Muitinės departamento prie Lietuvos Respublikos finansų ministerijos įgalioti muitinės pareigūnai – dėl šio įstatymo 58^1 straipsnyje (dėl dažų, lakų, transporto priemonių pakartotinės apdailos produktų tiekimo Lietuvos Respublikos rinkai), 78 straipsnio pirmojoje, antrojoje, trečiojoje, ketvirtojoje, penktojoje, šeštojoje, septintojoje, aštuntojoje, devintojoje dalyse (dėl atliekų įvežimo, importo į Lietuvos Respublikos teritoriją, išvežimo ar eksporto iš Lietuvos Respublikos teritorijos ar vežimo tranzitu per Lietuvos Respublikos teritoriją), 79 straipsnio pirmojoje, antrojoje, trečiojoje, ketvirtojoje, šeštojoje, septintojoje, aštuntojoje dalyse (dėl atliekų įvežimo, importo į Lietuvos Respublikos teritoriją, išvežimo ar eksporto iš Lietuvos Respublikos teritorijos ar vežimo tranzitu per Lietuvos Respublikos teritoriją), 87 straipsnyje, 95 straipsnyje (dėl įvežimo į Lietuvos Respublikos teritoriją), 98 straipsnyje (dėl įvežimo į Lietuvos Respublikos teritoriją), 100 straipsnyje (dėl įvežimo į Lietuvos Respublikos teritoriją), 101 straipsnyje (dėl įvežimo į Lietuvos Respublikos teritoriją), 109 straipsnio aštuntojoje dalyje, 109^1 straipsnio pirmojoje, antrojoje, devintojoje dalyse, 110 straipsnio ketvirtojoje, aštuntojoje, devintojoje dalyse, 110^1 straipsnio septintojoje, vienuoliktojoje, dvyliktojoje dalyse, 110^3 straipsnio antrojoje dalyje, 122^1 straipsnio pirmojoje, antrojoje dalyse, 122^2 straipsnio pirmojoje, antrojoje dalyse, 122^3 straipsnio pirmojoje, antrojoje dalyse, 122^4 straipsnio trečiojoje, ketvirtojoje dalyse, 122^6 straipsnio pirmojoje, antrojoje dalyse numatytų pažeidimų;
7) Valstybinės vartotojų teisių apsaugos tarnybos įgalioti pareigūnai – dėl šio įstatymo 58^1, 97, 98, 100 straipsniuose, 109 straipsnio pirmojoje, vienuoliktojoje, dvyliktojoje, keturioliktojoje, septynioliktojoje, dvidešimt pirmojoje dalyse, 110 straipsnio ketvirtojoje, aštuntojoje, devintojoje dalyse, 110^1 straipsnio septintojoje ir devintojoje dalyse, 118^2 straipsnyje, 128^1 straipsnyje numatytų pažeidimų;
8) Valstybinės darbo inspekcijos prie Socialinės apsaugos ir darbo ministerijos įgalioti pareigūnai – dėl šio įstatymo 109^ straipsnio 1, 13, 19 dalyse numatytų pažeidimų.
9. Valstybinės maisto ir veterinarijos tarnybos įgalioti pareigūnai – dėl šio Įstatymo 118^2 straipsnyje numatytų pažeidimų;
10) NVS centras – dėl šio įstatymo 109^1 straipsnio aštuntojoje dalyje numatytų pažeidimų.
¶2 Teisę tirti juridinių asmenų padarytus pažeidimus, surašyti juridinių asmenų padarytų pažeidimų protokolus ir perduoti bylą dėl ekonominės sankcijos skyrimo nagrinėti šio straipsnio 1 dalies 1 punkte nurodytiems pareigūnams turi:
1) neteko galios nuo 2021-07-01;
2) neteko galios nuo 2021-07-01;
>>> 3) Lietuvos transporto saugos administracijos įgalioti pareigūnai, kitų valstybinę kelių transporto kontrolę atliekančių viešojo administravimo subjektų įgalioti pareigūnai – dėl šio įstatymo [[90 straipsnio 3, 7 dalyse]], 91 straipsnio 3, 4, 8, 9 dalyse numatytų pažeidimų, padarytų keliuose ir kelių apsaugos zonose;
4) Muitinės departamento prie Lietuvos Respublikos finansų ministerijos nustatyta tvarka įgalioti muitinės pareigūnai – dėl šio įstatymo 78 straipsnio 10 dalyje (dėl atliekų įvežimo, importo į Lietuvos Respublikos teritoriją, išvežimo ar eksporto iš Lietuvos Respublikos teritorijos ar vežimo tranzitu per Lietuvos Respublikos teritoriją), 79 straipsnio 5, 9, 10 dalyse (dėl atliekų įvežimo, importo į Lietuvos Respublikos teritoriją, išvežimo ar eksporto iš Lietuvos Respublikos teritorijos ar vežimo tranzitu per Lietuvos Respublikos teritoriją), 109^1 straipsnio 3, 4, 7 dalyse numatytų pažeidimų;
5) Valstybinės darbo inspekcijos prie Socialinės apsaugos ir darbo ministerijos įgalioti pareigūnai – dėl šio įstatymo 109 straipsnio 22, 23, 24, 25 dalyse, 109^1 straipsnio 5, 6, 7 dalyse numatytų pažeidimų;
6) Valstybinės vartotojų teisių apsaugos tarnybos įgalioti pareigūnai – dėl šio įstatymo 109 straipsnio 2, 18, 23, 24, 25 dalyse, 109^1 straipsnio 4 dalyje (dėl gyvsidabrio savo sudėtyje turinčių produktų, nurodytų Reglamento (ES) 2017/852 II priede, importo į Lietuvos Respublikos teritoriją) ir 7 dalyje (dėl naujų produktų, kurių sudėtyje yra gyvsidabrio, tiekimo rinkai) numatytų pažeidimų;
7) vyresnieji valstybiniai aplinkos apsaugos inspektoriai ir valstybiniai aplinkos apsaugos inspektoriai – dėl šio Įstatymo 55–58 straipsniuose, 58^1 straipsnyje (dėl dažų, lakų, transporto priemonių pakartotinės apdailos produktų naudojimo Lietuvos Respublikos teritorijoje), 59–109 straipsniuose, 109^1 straipsnio pirmojoje, antrojoje, trečiojoje, ketvirtojoje, penktojoje, šeštojoje, septintojoje, devintojoje dalyse, 110, 110^1 straipsniuose, 110^3 straipsnio pirmojoje dalyje, 110^4–128 straipsniuose numatytų pažeidimų;
8) Valstybinės augalininkystės tarnybos prie Žemės ūkio ministerijos pareigūnai – dėl šio įstatymo 109^1 straipsnio 4 dalyje (dėl augalų apsaugos produktų importo į Lietuvos Respublikos teritoriją) ir 7 dalyje (dėl augalų apsaugos produktų tiekimo rinkai) numatytų pažeidimų;
9) viešosios įstaigos Lietuvos prabavimo rūmų įgalioti pareigūnai – dėl šio įstatymo 109 straipsnio 23 dalyje numatytų pažeidimų.

Cited law (Lietuvos Respublikos aplinkos apsaugos įstatymas): there is no heading „90 straipsnis“ in the law today.
Straipsnio „90 straipsnis“ antraštės puslapyje NĖRA. Gretimi rasti straipsniai: 89, 91 (iš viso antraščių: 139).

### bb860e40b959
Tool says: the cited place does not exist in the same law.
Details: „90 straipsnio 1, 2, 5, 6 dalyse“ → Lietuvos Respublikos aplinkos apsaugos įstatymas 90 str. 1 d.
Reference: „90 straipsnio 1, 2, 5, 6 dalyse“ at 37 str. 1 d. 5 p.

### de398e8f8857
Tool says: the cited place does not exist in the same law.
Details: „90 straipsnio 1, 2, 5, 6 dalyse“ → Lietuvos Respublikos aplinkos apsaugos įstatymas 90 str. 2 d.
Reference: „90 straipsnio 1, 2, 5, 6 dalyse“ at 37 str. 1 d. 5 p.

### d0a1d20a397e
Tool says: the cited place does not exist in the same law.
Details: „90 straipsnio 1, 2, 5, 6 dalyse“ → Lietuvos Respublikos aplinkos apsaugos įstatymas 90 str. 5 d.
Reference: „90 straipsnio 1, 2, 5, 6 dalyse“ at 37 str. 1 d. 5 p.

### 4a4e2c464c51
Tool says: the cited place does not exist in the same law.
Details: „90 straipsnio 1, 2, 5, 6 dalyse“ → Lietuvos Respublikos aplinkos apsaugos įstatymas 90 str. 6 d.
Reference: „90 straipsnio 1, 2, 5, 6 dalyse“ at 37 str. 1 d. 5 p.

### b82f130557e0
Tool says: the cited place does not exist in the same law.
Details: „90 straipsnio 3, 7 dalyse“ → Lietuvos Respublikos aplinkos apsaugos įstatymas 90 str. 3 d.
Reference: „90 straipsnio 3, 7 dalyse“ at 37 str. 2 d. 3 p.

### a7031f0ad3bb
Tool says: the cited place does not exist in the same law.
Details: „90 straipsnio 3, 7 dalyse“ → Lietuvos Respublikos aplinkos apsaugos įstatymas 90 str. 7 d.
Reference: „90 straipsnio 3, 7 dalyse“ at 37 str. 2 d. 3 p.

---

## Lietuvos Respublikos valstybės ir savivaldybės įmonių įstatymas
Citing article, whole:
10 straipsnis. Valdyba
1. Įmonės valdyba sudaroma, jeigu tai nustatyta įmonės įstatuose. Valdyba sudaroma 4 metams iš ne mažiau kaip 5 narių. Valdybai vadovauja valdybos pirmininkas, kurį iš savo narių renka valdyba.
TAR pastaba. 10 straipsnio 1 dalies nuostatos taikomos valstybės ir savivaldybės įmonėse sudarant naują valdybą. Iki įstatymo Nr. XII-2465 įsigaliojimo (2017-01-01) sudaryta valdyba atlieka savo funkcijas iki kadencijos, kuriai ji buvo sudaryta, pabaigos arba iki bus sudaryta nauja valdyba.
2. Valdybos nariais turi būti skiriami:
>>> 1) valstybės tarnautojai, atitinkantys Lietuvos Respublikos valstybės ir savivaldybių turto valdymo, naudojimo ir disponavimo juo įstatymo [[23^1 straipsnio 5 dalyje]] nurodytus bendruosius reikalavimus ir įmonės savininko teises ir pareigas įgyvendinančios institucijos nustatytus specialiuosius reikalavimus;
>>> 2) kiti fiziniai asmenys (nepriklausomi nariai), kurių skaičius įmonėje turi sudaryti ne mažiau kaip 1/2 įmonės įstatuose nurodyto valdybos narių skaičiaus ir kurie mutatis mutandis atitinka Valstybės ir savivaldybių turto valdymo, naudojimo ir disponavimo juo įstatymo [[23^1 straipsnio 5 ir 7 dalyse]] nurodytus bendruosius ir nepriklausomumo reikalavimus, taip pat įmonės savininko teises ir pareigas įgyvendinančios institucijos nustatytus specialiuosius reikalavimus;
>>> 3) darbuotojų atstovai, kurių skaičius įmonėje turi sudaryti ne mažiau kaip 1/5 įmonės įstatuose nurodyto valdybos narių skaičiaus, bet kurių turi būti ne mažiau kaip vienas ir kurie atitinka Valstybės ir savivaldybių turto valdymo, naudojimo ir disponavimo juo įstatymo [[23^1 straipsnio 5 dalyje]] nurodytus bendruosius reikalavimus ir įmonės savininko teises ir pareigas įgyvendinančios institucijos nustatytus specialiuosius reikalavimus.
3. Valdybos nariu gali būti skiriamas ir įmonės vadovas.
4. Neteko galios nuo 2022-12-22
5. Neteko galios nuo 2022-12-22
6. Specialiuosius reikalavimus valdybos nariams nustato įmonės savininko teises ir pareigas įgyvendinanti institucija.
7. Neteko galios nuo 2022-12-22
8. Neteko galios nuo 2022-12-22
9. Įmonės savininko teises ir pareigas įgyvendinanti institucija, turėdama duomenų, keliančių pagrįstų abejonių dėl kandidato į valdybos narius ar valdybos nario atitikties šiame Įstatyme ir kituose teisės aktuose nustatytiems reikalavimams, turi teisę motyvuotu rašytiniu prašymu kreiptis į teisėsaugos, kontrolės ir kitas institucijas, įstaigas ar įmones, kad šios pateiktų apie tokį asmenį jų turimą informaciją. Institucijos, įstaigos ir įmonės tokią informaciją turi pateikti ne vėliau kaip per 5 darbo dienas nuo prašymo pateikti tokią informaciją gavimo dienos, jeigu teisės aktuose nenustatyta kitaip.
10. Įmonės savininko teises ir pareigas įgyvendinanti institucija gali atšaukti visus ar pavienius valdybos narius nepasibaigus laikotarpiui, kuriam valdyba buvo sudaryta. Jeigu atšaukiami ar atsistatydina pavieniai valdybos nariai, pavieniai valdybos nariai skiriami į valdybą iki veikiančios valdybos laikotarpio, kuriam ji buvo sudaryta, pabaigos.
11. Paaiškėjus, kad valdybos narys neatitinka bendrųjų, specialiųjų ir (ar) nepriklausomumo reikalavimų, jis turi būti atšauktas iš valdybos.
12. Valdyba:
1) nustato įmonės struktūrą;
2) teikia įmonės savininko teises ir pareigas įgyvendinančiai institucijai išvadas dėl įmonės veiklos strategijos projekto, dėl įmonės paskirstytinojo pelno (nuostolių) paskirstymo projekto, dėl įmonės metinių pajamų ir išlaidų sąmatų, metinių turto įsigijimo ir skolinimosi planų, taip pat dėl ataskaitinių finansinių metų įmonės vadovybės ataskaitos;
3) tvirtina įmonės darbuotojų apmokėjimo ir skatinimo taisykles;
4) nustato įmonės veiklos rodiklius, jeigu šiuos rodiklius nustatyti įstatuose nėra priskirta įmonės savininko teises ir pareigas įgyvendinančios institucijos kompetencijai;
5) priima sprendimus dėl įmonės filialų ir atstovybių steigimo ir jų veiklos nutraukimo;
6) atlieka kitas šiame Įstatyme ir įmonės įstatuose valdybos kompetencijai priskirtas funkcijas.
13. Valdybos nariai veiklą pradeda nuo sprendime dėl jų paskyrimo nurodytos dienos.
14. Jeigu valdyba nesudaroma, šio straipsnio 12 dalies 1, 4 ir 5 punktų nuostatos priskiriamos įmonės savininko teises ir pareigas įgyvendinančios institucijos kompetencijai. Kitas valdybos kompetencijai priskirtas funkcijas, išskyrus šio straipsnio 12 dalies 2 punkte nustatytą funkciją, atlieka įmonės vadovas.
15. Valdyba gali priimti sprendimus ir jos posėdis laikomas įvykusiu, kai posėdyje dalyvauja daugiau kaip pusė valdybos narių. Valdybos narys už ar prieš sprendimą gali balsuoti iš anksto raštu įmonės įstatuose nustatyta tvarka. Iš anksto raštu balsavę valdybos nariai laikomi dalyvaujančiais posėdyje svarstant klausimus, dėl kurių šie valdybos nariai balsavo raštu. Valdybos sprendimas yra priimtas, jeigu už jį balsavo 2/3 ar daugiau posėdyje dalyvavusių valdybos narių.
16. Valdyba veikia pagal jos patvirtintą darbo reglamentą.
17. Už veiklą valdyboje jos nariams atlyginama įmonės lėšomis Vyriausybės nustatyta tvarka. Valdybos nariui išmokama suma per mėnesį negali būti didesnė kaip 1/5 įmonės vadovo vidutinio mėnesinio darbo užmokesčio.
18. Valdybos nariai privalo saugoti įmonės komercines (gamybines) paslaptis, konfidencialią informaciją, kurią sužinojo būdami valdybos nariais ir kuri buvo nurodyta kaip konfidenciali informacija.

Cited law (Lietuvos Respublikos valstybės ir savivaldybių turto valdymo, naudojimo ir disponavimo juo įstatymas): there is no heading „23^1 straipsnis“ in the law today.
Straipsnio „23^1 straipsnis“ antraštės puslapyje NĖRA. Gretimi rasti straipsniai: 22, 23, 24 (iš viso antraščių: 27).

### f43443328305
Tool says: the cited place does not exist in the other law.
Details: „23^1 straipsnio 5 dalyje“ → Lietuvos Respublikos valstybės ir savivaldybių turto valdymo, naudojimo ir disponavimo juo įstatymas 23^1
Reference: „23^1 straipsnio 5 dalyje“ at 10 str. 2 d. 1 p.

### 46bd9a4eaa07
Tool says: the cited place does not exist in the other law.
Details: „23^1 straipsnio 5 ir 7 dalyse“ → Lietuvos Respublikos valstybės ir savivaldybių turto valdymo, naudojimo ir disponavimo juo įstatymas 23^1
Reference: „23^1 straipsnio 5 ir 7 dalyse“ at 10 str. 2 d. 2 p.

### 79534f287bf5
Tool says: the cited place does not exist in the other law.
Details: „23^1 straipsnio 5 dalyje“ → Lietuvos Respublikos valstybės ir savivaldybių turto valdymo, naudojimo ir disponavimo juo įstatymas 23^1
Reference: „23^1 straipsnio 5 dalyje“ at 10 str. 2 d. 3 p.
