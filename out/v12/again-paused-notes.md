# Second search: where the work was paused (2026-12-16)

Decisions made by Claude after reading the law text. NOT yet in `ops/again_confirmed.py`, NOT merged, NOT on the page.
The decisions on low-confidence references and contradictions made earlier are in the session summary (section 5), not here.

## Corrections to entries already in ops/again_confirmed.py
- 1fdc14d11f5f (Šaulių 41/1, now confirmed): move to doubtful. 9/1/7 is guarding objects, so the reference may be right as written.
- f38db49d5adf (AIEĮ note, now likely): not an error. 2026-04-23 is the date of the amending law, 2026-05-05 the day it took effect.
- Re-read and kept as they are: fd729303cf5f, b8008cfc46f9 (33 str. checked), c987179285b4 (the chapter is LX), 6cd61160af16, 09b0cb95e590, e1e4ad844e44, 51bea9ac2590, eead92a67e76, c251e879579a. Ids 7e9bf30b40c5 and d04d4a1f9d90 exist.
- No unknown ids in G, HAND or SAME.

## Confirm (level, type)
- ebd1f82ecca9 Geležinkelių 10^1/7/8 "nestaigaus ir tikėto įvykio" (3, TX)
- f616e83b4336 Radiacinės saugos 15/2 "ne trumpiau kaip" vs 16/4 "ne ilgiau kaip" (3, PR)
- c1a9f0be8f9f Pensijų 49/3/3 "po 1994" vs 47/3/3 "nuo 1994" (3, PR)
- 8887e55a4769 Žemės ūkio bendrovių 9/3: "antrajam pakartotiniam", only one repeat meeting is provided for (3, PR)
- 49e77d91ae45 + f0b9bc2f8612 PA sveikatos 6/2, words missing before "pateikimo" (3, TX)
- 454f6eec825d Kibernetinio 1 priedas 4.1.2: Reg. 648/2012 dated 2013-06-26; 7 of 9 citations in the laws say 2012-07-04 (4, K)
- a4688838c94f Finansinių priemonių priedas 8 p.: Dir. 2014/65 dated 14 May, should be 15 May (4, K)
- b02e4f72302c Kredito unijų 23/2 and 23/7, same sentence twice (4, E2)
- 619338d960f7 Viešųjų įstaigų 28/2, point 9 printed twice (4, NG)
- 826c420f2d06 Saugomų rūšių 10^2/13/6, word missing (4, TX)
- f38983e37af4 Farmacijos 10/2/7 (4, TX); f2cc3a062d19 "fotografuotinių" (4, TX); c0bba554b56c "žaidimų žaidimo organizatoriams" (4, TX)

## Likely
661db1e371dc, 5a30194c98d5, 85d902422560, 7804f8ac90a7, f483c5309220, 0612df40608d + 0517964cbfc3 (Europos Bendrija)

## Doubtful
82da8fece653 + 8fd82529a742 (the verb at the end may serve both halves), 6578d9d3d50f, 4b2a859259b8, 38055baf9ca9, 19d47965b61a, b7bcd18c8e4f, 99d31a11c0aa, c5322eaae78a, bac86e2fdf5c, 101f4d5ca4dc, e53c7135dba4, 162ff791587d, b7faf16ad9ba

## Not an error
c5b1bef12a17, 190bb15943e3, 8117cf083863, 98ae775418c6, 5c33724e4eb2, 420b72f861ac, 40ad2a71be20, cad52552855f, d20ea8d2ee49, 82473919bddf, 56fcc5148fbb

## Still to look at (text was cut off)
- 2cc4bfb215ae Žemės 39/5 vs 32/3/7: read the rest of 32/3/7 after "išskyrus k…"
- 812a7cbd50cd Žemės ūkio pask. žemės 8/3: which "prašymas" 8/4 means
- 49997ded26b3 CPK 441^13/2: end of the paragraph
- 967808d454a4 and 2a11c2b1d2a1 (TPSVPĮ 24): give both the same verdict

## Next steps
1. Write all of this into `ops/again_confirmed.py`, merge into `ops/whole_law_findings.py`, run its self-check.
2. Rebuild with `ops/make_radiniai.py`, check in the browser, update the private page (base version 1797451487-0bda).
3. LOG items 54+, tests, both lock checks.
