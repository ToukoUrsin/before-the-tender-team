# PROVEN: Taiwan: public request for reference information from suppliers (PCC), every sector

**Idea.** A Taiwanese agency publicly asks suppliers for reference information (specifications, prices) before it tenders; the tender notice with the same case number follows.
**Rule.** If an agency publicly asks suppliers for reference information, expect its tender notice with the same case number (same organisation) within 90 days.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** Government e-Procurement System of Taiwan (PCC), daily notice lists, read through the g0v/OpenFun mirror API

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 80250 in the file, 72869 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 14%: 10421 of 72869 (95% interval 14% to 15%) |
| Baseline 1: same organisations, random days away from the signal's own window | 94% (organisation level; after the signal: 98%; n=69906) |
| Baseline 2: matched organisations without the signal | 95% (469 control organisations) |
| Same organisations, same length of time just before the signal | 97% |
| Lift over random days | 1.04 (95% interval 1.04 to 1.04) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.03 (95% interval 1.02 to 1.03) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 522 of 17739 codes ever seen in a notice |
| Lead time (signal to tender) | median 35.0 days; middle half 20.0 to 54.0; 58% at least 30 days ahead (n=10421) |
| Real tenders in scope | 548407; caught 16647 (3.0%); missed 531760 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 60 | 75214 | 12% (8737) | 2.3% (12472 of 548407) | 1.04 |
| balanced | 90 | 72869 | 14% (10421) | 3.0% (16647 of 548407) | 1.04 |
| wide | 180 | 65415 | 17% (11149) | 3.8% (21073 of 548407) | 1.03 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 72869 scoreable signals (need 30)
- PASS **hit rate**: 14%, 95% interval 14% to 15% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 475 of 13728 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.04 (95% interval 1.04 to 1.04) over a baseline of 94%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 1.9% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 35.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-11-14: before 14% (7226 of 51056), after 15% (3195 of 21813)

## Leakage
- Signals with any linked tender: 13728. Tender on or before the signal (and none after): 262. Same procedure as the signal: 0. Share not ahead: 1.9%.
- Hits inside 7 days: 575 (5.5%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 17739; already in a notice on or before the signal date: 522; only ever in awards, direct awards or prior notices (no call): 4011.

## Out of time
- cut 2025-11-14: before 14% (7226 of 51056), after 15% (3195 of 21813). Holds.

## Organisations
- 1598 organisations in the signals, 1486 found as buyers in the corpus (1485 exact name, 0 by name inside name, 1 by key words, 0 by national id); 112 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-05-29: 桃園大眾捷運股份有限公司, SURELOCK保養特殊用油等3項採購 | case number 2A12T240007 | energy | services (3.76.73.72:2A12T240007). [source](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.76.73.72&job_number=2A12T240007&date=20230529&filename=PPW-1-70019628)  
  **Predicted** If an agency publicly asks suppliers for reference information, expect its tender notice with the same case number (same organisation) within 90 days. Window closes 2023-08-27.  
  **Happened** 2023-08-09, 72 days later: 桃園大眾捷運股份有限公司, SURELOCK保養特殊用油等3項採購. [pcc:TIQ-11-70300105](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.76.73.72&job_number=2A12T240007&date=20230809&filename=TIQ-11-70300105)
- **Saw** 2024-04-03: 國防部陸軍司令部, 八堵油料分庫A20油池區擋土牆暨附屬設施整修工程 | case number 113-1141135817200110 | construction | works (3.5.47:113-1141135817200110). [source](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.5.47&job_number=113-1141135817200110&date=20240403&filename=PPW-1-70038793)  
  **Predicted** If an agency publicly asks suppliers for reference information, expect its tender notice with the same case number (same organisation) within 90 days. Window closes 2024-07-02.  
  **Happened** 2024-04-12, 9 days later: 國防部陸軍司令部, 八堵營區A20油池庫區擋土牆暨附屬設施整修工程. [pcc:TIQ-1-70473104](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.5.47&job_number=113-1141135817200110&date=20240412&filename=TIQ-1-70473104)
- **Saw** 2024-04-19: 法務部矯正署澎湖監獄, 113年7-12月份收容人副食品（水果類）一批採購 | case number 1130601-2 | other | goods (3.11.94.22:1130601-2). [source](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.11.94.22&job_number=1130601-2&date=20240419&filename=PPW-1-70039700)  
  **Predicted** If an agency publicly asks suppliers for reference information, expect its tender notice with the same case number (same organisation) within 90 days. Window closes 2024-07-18.  
  **Happened** 2024-05-09, 20 days later: 法務部矯正署澎湖監獄, 113年7-12月份收容人副食品（水果類）一批採購. [pcc:TIQ-1-70490179](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.11.94.22&job_number=1130601-2&date=20240509&filename=TIQ-1-70490179)
- **Saw** 2025-06-06: 臺中榮民總醫院, 護士呼叫系統維修開口契約 | case number 114H35202 | medical | services (3.32.81:114H35202). [source](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.32.81&job_number=114H35202&date=20250606&filename=PPW-1-70068804)  
  **Predicted** If an agency publicly asks suppliers for reference information, expect its tender notice with the same case number (same organisation) within 90 days. Window closes 2025-09-04.  
  **Happened** 2025-07-11, 35 days later: 臺中榮民總醫院, 護士呼叫系統維修開口契約. [pcc:TIQ-1-70799749](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.32.81&job_number=114H35202&date=20250711&filename=TIQ-1-70799749)
- **Saw** 2026-06-18: 國防部海軍司令部, 桃園地區設施整修統包工程 | case number 115PC51605892300220 | construction | works (3.5.48:115PC51605892300220). [source](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.5.48&job_number=115PC51605892300220&date=20260618&filename=PPW-1-70106437)  
  **Predicted** If an agency publicly asks suppliers for reference information, expect its tender notice with the same case number (same organisation) within 90 days. Window closes 2026-09-16.  
  **Happened** 2026-08-11, 54 days later: 國防部海軍司令部, 桃園地區設施整修統包工程. [pcc:TIQ-1-71090031](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.5.48&job_number=115PC51605892300220&date=20260811&filename=TIQ-1-71090031)

Signals with no tender (false alarms): 2023-01-03 台灣電力股份有限公司輸變電工程處 (3.13.32.16:111A002); 2024-07-31 國防部海軍司令部 (3.5.48:PK13199P07-03); 2025-10-09 台灣中油股份有限公司煉製事業部 (3.13.50.48:MCB1450026).
Tenders with no signal (misses): [pcc:TIQ-1-71177724](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.13.31&job_number=0081400091&date=20261127&filename=TIQ-1-71177724) 2026-11-27; [pcc:TIQ-1-71176187](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=A.19.6&job_number=TT114A02&date=20261127&filename=TIQ-1-71176187) 2026-11-27; [pcc:TIQ-1-71178132](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.76.58&job_number=115A038&date=20261127&filename=TIQ-1-71178132) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-01-03 to 2026-11-27; plus lab/corpus_extra/w4-exhaust-tw-pcc-tenders.jsonl (705875 tenders). Thresholds: lab/bench.py, top of file.
