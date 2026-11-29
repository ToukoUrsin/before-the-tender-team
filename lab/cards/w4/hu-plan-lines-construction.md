# PARTIAL: Hungary: plan lines for construction works (title key words)

**Idea.** Hungarian buyers must publish an annual procurement plan in EKR; each line names a tender before it is called.
**Rule.** If a Hungarian buyer's annual procurement plan in EKR gains a line with a procedure type that starts with a published notice, expect a call notice of the same buyer whose title shares the line's key words within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** EKR public plan search (közbeszerzési terv), PDF export of every published version

**Verdict: PARTIAL.** fails: hit rate (11%, 95% interval 8.3% to 14% (lower end must reach 10%))

| | |
|---|---|
| Signals | 435 in the file, 430 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 11%: 47 of 430 (95% interval 8.3% to 14%) |
| Baseline 1: same organisations, random days away from the signal's own window | 1.4% (organisation level; after the signal: 11%; n=430) |
| Baseline 2: matched organisations without the signal | 0% (95 control organisations) |
| Same organisations, same length of time just before the signal | 5.6% |
| Lift over random days | 7.50 (95% interval 3.31 to 16.99) |
| Lift over matched organisations | 95.00 (95% interval 5.87 to 1536.23) |
| Lead time (signal to tender) | median 119.0 days; middle half 50.5 to 226.5; 85% at least 30 days ahead (n=47) |
| Real tenders in scope | 1150; caught 55 (4.8%); missed 1095 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 433 | 6.7% (29) | 3.0% (34 of 1150) | 5.30 |
| balanced | 365 | 430 | 11% (47) | 4.8% (55 of 1150) | 7.50 |
| wide | 540 | 390 | 14% (53) | 6.7% (77 of 1150) | 6.74 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 430 scoreable signals (need 30)
- FAIL **hit rate**: 11%, 95% interval 8.3% to 14% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 7.50 (95% interval 3.31 to 16.99) over a baseline of 1.4%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 95.00 (95% interval 5.87 to 1536.23) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 119.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-03-30: before 8.8% (27 of 305), after 16% (20 of 125)

## Leakage
- Signals with any linked tender: 68. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (2.1%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-03-30: before 8.8% (27 of 305), after 16% (20 of 125). Holds.

## Organisations
- 92 organisations in the signals, 91 found as buyers in the corpus (91 exact name, 0 by name inside name, 0 by key words, 0 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-03-03: Országgyűlés Hivatala, Hivatali naptárak nyomdai kivitelezése (Nemzeti eljárásrend; Kbt. 112. § (1) bekezdés b) pont Nyílt eljárás (hirdetménnyel induló); planned start 2025. május) (HUPLAN-EKRKT_63872507-2818087B). [source](https://ekr.gov.hu/api/publikus/kozbeszerzesi-tervek/8801471395124/exportalas)  
  **Predicted** If a Hungarian buyer's annual procurement plan in EKR gains a line with a procedure type that starts with a published notice, expect a call notice of the same buyer whose title shares the line's key words within 365 days. Window closes 2026-03-03.  
  **Happened** 2025-06-30, 119 days later: Országgyűlés Hivatala, Hivatali naptárak nyomdai kivitelezése (913/2025). [ekr:EKR001080982025](https://ekr.gov.hu/portal/kozbeszerzes/eljarasok/EKR001080982025/reszletek)
- **Saw** 2025-03-13: MÁV Személyszállítási Zártkörűen Működő Részvénytársaság, DWA (20-71, 10-71, 20-70, 88-71) klímaberendezés felújítás (Uniós eljárásrend; Nyílt eljárás; planned start 2025. Második negyedév) (HUPLAN-EKRKT_54065624-3F96E0A1). [source](https://ekr.gov.hu/api/publikus/kozbeszerzesi-tervek/8801502557492/exportalas)  
  **Predicted** If a Hungarian buyer's annual procurement plan in EKR gains a line with a procedure type that starts with a published notice, expect a call notice of the same buyer whose title shares the line's key words within 365 days. Window closes 2026-03-13.  
  **Happened** 2025-10-22, 223 days later: MÁV Személyszállítási Zártkörűen Működő Részvénytársaság, DWA személykocsik klímaberendezés felújítása. [ekr:EKR001573532025](https://ekr.gov.hu/portal/kozbeszerzes/eljarasok/EKR001573532025/reszletek)
- **Saw** 2025-03-31: Müpa Budapest - Művészetek Palotája Nonprofit Korlátolt Felelősségű Társaság, Nyomdai kivitelezési szolgáltatások a Müpa részére – 2 rész (Ofszet és digitális nyomdai szolgáltatások) (Uniós eljárásrend; Nyílt eljárás; planned start 2025. Negyedik negyedév) (HUPLAN-EKRKT_35297914-309EACFF). [source](https://ekr.gov.hu/api/publikus/kozbeszerzesi-tervek/8801582740788/exportalas)  
  **Predicted** If a Hungarian buyer's annual procurement plan in EKR gains a line with a procedure type that starts with a published notice, expect a call notice of the same buyer whose title shares the line's key words within 365 days. Window closes 2026-03-31.  
  **Happened** 2025-12-22, 266 days later: Müpa Budapest - Művészetek Palotája Nonprofit Korlátolt Felelősségű Társaság, Nyomdai kivitelezési szolg. Müpa részére-2025(586). [ekr:EKR002169442025](https://ekr.gov.hu/portal/kozbeszerzes/eljarasok/EKR002169442025/reszletek)
- **Saw** 2025-05-19: Mátészalka Város Önkormányzata, Mátészalka-Ópályi közötti kerékpárút építése (Nemzeti eljárásrend; Kbt. 112. § (1) bekezdés b) pont Nyílt eljárás (hirdetménnyel induló); planned start 2025. Második negyedév) (HUPLAN-EKRKT_19054973-BE04010C). [source](https://ekr.gov.hu/api/publikus/kozbeszerzesi-tervek/8801664005428/exportalas)  
  **Predicted** If a Hungarian buyer's annual procurement plan in EKR gains a line with a procedure type that starts with a published notice, expect a call notice of the same buyer whose title shares the line's key words within 365 days. Window closes 2026-05-19.  
  **Happened** 2025-07-08, 50 days later: Mátészalka Város Önkormányzata, Mátészalka-Ópályi közötti kerékpárút építése. [ekr:EKR000355142025](https://ekr.gov.hu/portal/kozbeszerzes/eljarasok/EKR000355142025/reszletek)
- **Saw** 2025-10-18: Magyar Államkincstár, „Multispektrális szuperfelbontású űrfelvételek beszerzése 2026.” (Uniós eljárásrend; Nyílt eljárás; planned start 2025. Negyedik negyedév) (HUPLAN-EKRKT_71472276-BAE9DB9B). [source](https://ekr.gov.hu/api/publikus/kozbeszerzesi-tervek/8801872835892/exportalas)  
  **Predicted** If a Hungarian buyer's annual procurement plan in EKR gains a line with a procedure type that starts with a published notice, expect a call notice of the same buyer whose title shares the line's key words within 365 days. Window closes 2026-10-18.  
  **Happened** 2025-11-13, 26 days later: Magyar Államkincstár, Multispektrális HR+ űrfelvételek beszerzése 2026.. [ekr:EKR002047232025](https://ekr.gov.hu/portal/kozbeszerzes/eljarasok/EKR002047232025/reszletek)

Signals with no tender (false alarms): 2025-03-28 Szolnok Megyei Jogú Város Önkormányzata (HUPLAN-EKRKT_40240125-58C5160A); 2025-06-02 Északdunántúli Vízmű Zártkörűen Működő Részvénytársaság (HUPLAN-EKRKT_48011424-F1E9E3E9); 2025-03-30 Közlekedési és Beruházási Minisztérium (HUPLAN-EKRKT_97793580-DB81B32C).
Tenders with no signal (misses): [ekr:EKR002441382026](https://ekr.gov.hu/portal/kozbeszerzes/eljarasok/EKR002441382026/reszletek) 2026-11-27; [ekr:EKR002454522026](https://ekr.gov.hu/portal/kozbeszerzes/eljarasok/EKR002454522026/reszletek) 2026-11-26; [ekr:EKR002366122026](https://ekr.gov.hu/portal/kozbeszerzes/eljarasok/EKR002366122026/reszletek) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2018-05-07 to 2026-11-27; plus lab/corpus_extra/w4pe-hu-ekr-calls.jsonl (3621 tenders). Thresholds: lab/bench.py, top of file.
