# PROVEN: Hungary: annual plan lines with a notice-based procedure (EKR)

**Idea.** Hungarian buyers must publish an annual procurement plan in EKR; each line names a tender before it is called.
**Rule.** If a Hungarian buyer's annual procurement plan in EKR gains a line with a procedure type that starts with a published notice, expect a call notice of the same buyer whose title shares the line's key words within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** EKR public plan search (közbeszerzési terv), PDF export of every published version

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 2662 in the file, 2582 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 19%: 488 of 2582 (95% interval 17% to 20%) |
| Baseline 1: same organisations, random days away from the signal's own window | 2.1% (organisation level; after the signal: 19%; n=2582) |
| Baseline 2: matched organisations without the signal | 0% (37 control organisations) |
| Same organisations, same length of time just before the signal | 8.0% |
| Lift over random days | 8.98 (95% interval 6.82 to 11.82) |
| Lift over matched organisations | 977.00 (95% interval 61.05 to 15634.37) |
| Lead time (signal to tender) | median 126.0 days; middle half 53.5 to 234.2; 85% at least 30 days ahead (n=488) |
| Real tenders in scope | 1608; caught 475 (30%); missed 1133 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 2605 | 12% (316) | 19% (302 of 1608) | 6.62 |
| balanced | 365 | 2582 | 19% (488) | 30% (475 of 1608) | 8.98 |
| wide | 540 | 2280 | 22% (501) | 39% (624 of 1608) | 8.35 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 2582 scoreable signals (need 30)
- PASS **hit rate**: 19%, 95% interval 17% to 20% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 8.98 (95% interval 6.82 to 11.82) over a baseline of 2.1%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 977.00 (95% interval 61.05 to 15634.37) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 126.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-03-31: before 18% (390 of 2110), after 21% (98 of 472)

## Leakage
- Signals with any linked tender: 602. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 13 (2.7%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-03-31: before 18% (390 of 2110), after 21% (98 of 472). Holds.

## Organisations
- 251 organisations in the signals, 239 found as buyers in the corpus (239 exact name, 0 by name inside name, 0 by key words, 0 by national id); 12 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-01-13: Bábolna Nemzeti Ménesbirtok, 2025. tavaszi növényvédő-szer beszerzése (Uniós eljárásrend; Nyílt eljárás; planned start 2025. Első negyedév) (HUPLAN-EKRKT_56187126-464639BA). [source](https://ekr.gov.hu/api/publikus/kozbeszerzesi-tervek/8801373025588/exportalas)  
  **Predicted** If a Hungarian buyer's annual procurement plan in EKR gains a line with a procedure type that starts with a published notice, expect a call notice of the same buyer whose title shares the line's key words within 365 days. Window closes 2026-01-13.  
  **Happened** 2025-03-06, 52 days later: Bábolna Nemzeti Ménesbirtok, BNM 2025. évi tavaszi növényvédő-szer beszerzése. [ekr:EKR000259242025](https://ekr.gov.hu/portal/kozbeszerzes/eljarasok/EKR000259242025/reszletek)
- **Saw** 2025-03-07: MÁV Pályaműködtetési Zártkörűen Működő Részvénytársaság, Működtetéshez szükséges vasúti járműpark fejlesztése (Uniós eljárásrend; Nyílt eljárás; planned start 2025. Első negyedév) (HUPLAN-EKRKT_61495791-D65F870F). [source](https://ekr.gov.hu/api/publikus/kozbeszerzesi-tervek/8801500034356/exportalas)  
  **Predicted** If a Hungarian buyer's annual procurement plan in EKR gains a line with a procedure type that starts with a published notice, expect a call notice of the same buyer whose title shares the line's key words within 365 days. Window closes 2026-03-07.  
  **Happened** 2025-12-16, 284 days later: MÁV Pályaműködtetési Zártkörűen Működő Részvénytársaság, Vasúti gépek és járművek bérlése. [ekr:EKR001240612025](https://ekr.gov.hu/portal/kozbeszerzes/eljarasok/EKR001240612025/reszletek)
- **Saw** 2025-03-13: MÁV Személyszállítási Zártkörűen Működő Részvénytársaság, Motorhűtők beszerzése (Uniós eljárásrend; Nyílt eljárás; planned start 2025. Negyedik negyedév) (HUPLAN-EKRKT_54065624-F2097CF9). [source](https://ekr.gov.hu/api/publikus/kozbeszerzesi-tervek/8801502557492/exportalas)  
  **Predicted** If a Hungarian buyer's annual procurement plan in EKR gains a line with a procedure type that starts with a published notice, expect a call notice of the same buyer whose title shares the line's key words within 365 days. Window closes 2026-03-13.  
  **Happened** 2025-07-17, 126 days later: MÁV Személyszállítási Zártkörűen Működő Részvénytársaság, BEHR motorhűtő alkatrészeinek beszerzése. [ekr:EKR000898502025](https://ekr.gov.hu/portal/kozbeszerzes/eljarasok/EKR000898502025/reszletek)
- **Saw** 2025-03-31: Magyar Államkincstár, VHR szuperfelbontású űrfelvétel beszerzés a Nemzeti Kifizető Ügynökség számára (Uniós eljárásrend; Nyílt eljárás; planned start 2025. Második negyedév) (HUPLAN-EKRKT_71472276-335F3713). [source](https://ekr.gov.hu/api/publikus/kozbeszerzesi-tervek/8801563866420/exportalas)  
  **Predicted** If a Hungarian buyer's annual procurement plan in EKR gains a line with a procedure type that starts with a published notice, expect a call notice of the same buyer whose title shares the line's key words within 365 days. Window closes 2026-03-31.  
  **Happened** 2025-11-20, 234 days later: Magyar Államkincstár, Multispektrális szuperfelbontású űrfelvételek 2026. [ekr:EKR002076232025](https://ekr.gov.hu/portal/kozbeszerzes/eljarasok/EKR002076232025/reszletek)
- **Saw** 2025-10-03: Nemzeti Sportügynökség Nonprofit Zártkörűen Működő Részvénytársaság, Gyepnapoztató solar lámpák beszerzése (Uniós eljárásrend; Nyílt eljárás; planned start 2025. szeptember) (HUPLAN-EKRKT_12060070-4525F792). [source](https://ekr.gov.hu/api/publikus/kozbeszerzesi-tervek/8801865790772/exportalas)  
  **Predicted** If a Hungarian buyer's annual procurement plan in EKR gains a line with a procedure type that starts with a published notice, expect a call notice of the same buyer whose title shares the line's key words within 365 days. Window closes 2026-10-03.  
  **Happened** 2025-10-23, 20 days later: Nemzeti Sportügynökség Nonprofit Zártkörűen Működő Részvénytársaság, Gyepnapoztató solar lámpák beszerzése. [ekr:EKR001893142025](https://ekr.gov.hu/portal/kozbeszerzes/eljarasok/EKR001893142025/reszletek)

Signals with no tender (false alarms): 2025-03-28 Szolnok Megyei Jogú Város Önkormányzata (HUPLAN-EKRKT_40240125-58C5160A); 2025-03-07 MÁV Pályaműködtetési Zártkörűen Működő Részvénytársaság (HUPLAN-EKRKT_61495791-4CD5F4E9); 2025-03-12 NYÍRVV Nyíregyházi Városüzemeltető és Vagyonkezelő Nonprofit Kft. (HUPLAN-EKRKT_44170686-8B6E16E1).
Tenders with no signal (misses): [ekr:EKR002441382026](https://ekr.gov.hu/portal/kozbeszerzes/eljarasok/EKR002441382026/reszletek) 2026-11-27; [ekr:EKR002454522026](https://ekr.gov.hu/portal/kozbeszerzes/eljarasok/EKR002454522026/reszletek) 2026-11-26; [ekr:EKR002366122026](https://ekr.gov.hu/portal/kozbeszerzes/eljarasok/EKR002366122026/reszletek) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2018-05-07 to 2026-11-27; plus lab/corpus_extra/w4pe-hu-ekr-calls.jsonl (3621 tenders). Thresholds: lab/bench.py, top of file.
