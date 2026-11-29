# PROVEN: Taiwan: public request for reference information from suppliers (PCC), goods (財物) by title words

**Idea.** A Taiwanese agency publicly asks suppliers for reference information (specifications, prices) before it tenders; the tender notice with the same case number follows. Slice: goods (財物).
**Rule.** If an agency publicly asks suppliers for reference information for goods, expect its tender notice with the same case number (same organisation) within 90 days.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** Government e-Procurement System of Taiwan (PCC), daily notice lists, read through the g0v/OpenFun mirror API

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 46967 in the file, 43126 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 12%: 5352 of 43126 (95% interval 12% to 13%) |
| Baseline 1: same organisations, random days away from the signal's own window | 95% (organisation level; after the signal: 98%; n=41356) |
| Baseline 2: matched organisations without the signal | 97% (804 control organisations) |
| Same organisations, same length of time just before the signal | 98% |
| Lift over random days | 1.04 (95% interval 1.04 to 1.04) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.01 (95% interval 1.01 to 1.02) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 206 of 9423 codes ever seen in a notice |
| Lead time (signal to tender) | median 35.0 days; middle half 21.0 to 54.0; 59% at least 30 days ahead (n=5352) |
| Real tenders in scope | 465271; caught 8588 (1.8%); missed 456683 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 60 | 44347 | 10% (4488) | 1.4% (6409 of 465271) | 1.04 |
| balanced | 90 | 43126 | 12% (5352) | 1.8% (8588 of 465271) | 1.04 |
| wide | 180 | 38844 | 15% (5682) | 2.3% (10786 of 465271) | 1.03 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 43126 scoreable signals (need 30)
- PASS **hit rate**: 12%, 95% interval 12% to 13% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 181 of 6871 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.04 (95% interval 1.04 to 1.04) over a baseline of 95%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 1.4% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 35.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-11-05: before 12% (3659 of 30210), after 13% (1693 of 12916)

## Leakage
- Signals with any linked tender: 6871. Tender on or before the signal (and none after): 96. Same procedure as the signal: 0. Share not ahead: 1.4%.
- Hits inside 7 days: 242 (4.5%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 9423; already in a notice on or before the signal date: 206; only ever in awards, direct awards or prior notices (no call): 2552.

## Out of time
- cut 2025-11-05: before 12% (3659 of 30210), after 13% (1693 of 12916). Holds.

## Organisations
- 1126 organisations in the signals, 1056 found as buyers in the corpus (1055 exact name, 0 by name inside name, 1 by key words, 0 by national id); 70 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-09-23: 海洋委員會海巡署, 114-115年海巡常服 | case number CGA114023 | other | goods (A.47.1:CGA114023). [source](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=A.47.1&job_number=CGA114023&date=20240923&filename=PPW-1-70050139)  
  **Predicted** If an agency publicly asks suppliers for reference information for goods, expect its tender notice with the same case number (same organisation) within 90 days. Window closes 2024-12-22.  
  **Happened** 2024-12-04, 72 days later: 海洋委員會海巡署, 114-115年海巡常服. [pcc:TIQ-1-70640202](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=A.47.1&job_number=CGA114023&date=20241204&filename=TIQ-1-70640202)
- **Saw** 2024-10-22: 內政部警政署警察廣播電臺, 114年度「火炎山發射站鐵塔鋼構及螺絲更換」採購案 | case number 114D004 | other | goods (3.1.1.40:114D004). [source](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.1.1.40&job_number=114D004&date=20241022&filename=PPW-1-70051868)  
  **Predicted** If an agency publicly asks suppliers for reference information for goods, expect its tender notice with the same case number (same organisation) within 90 days. Window closes 2025-01-20.  
  **Happened** 2024-11-12, 21 days later: 內政部警政署警察廣播電臺, 114年度「火炎山發射站鐵塔鋼構及螺絲更換」採購案. [pcc:TIQ-1-70615765](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.1.1.40&job_number=114D004&date=20241112&filename=TIQ-1-70615765)
- **Saw** 2024-11-12: 臺北市政府消防局, 114年自動給氧甦醒器採購案 | case number 652711406 | other | goods (3.79.57:652711406). [source](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.79.57&job_number=652711406&date=20241112&filename=PPW-1-70053520)  
  **Predicted** If an agency publicly asks suppliers for reference information for goods, expect its tender notice with the same case number (same organisation) within 90 days. Window closes 2025-02-10.  
  **Happened** 2024-11-22, 10 days later: 臺北市政府消防局, 114年度自動給氧甦醒器採購案. [pcc:TIQ-1-70627578](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.79.57&job_number=652711406&date=20241122&filename=TIQ-1-70627578)
- **Saw** 2025-08-20: 桃園大眾捷運股份有限公司, 安全繼電器界面盤(RIP)電源拉配線工作 | case number 1A14T430009 | other | goods (3.76.73.72:1A14T430009). [source](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.76.73.72&job_number=1A14T430009&date=20250820&filename=PPW-1-70076041)  
  **Predicted** If an agency publicly asks suppliers for reference information for goods, expect its tender notice with the same case number (same organisation) within 90 days. Window closes 2025-11-18.  
  **Happened** 2025-10-13, 54 days later: 桃園大眾捷運股份有限公司, 安全繼電器界面盤(RIP)電源拉配線工作. [pcc:TIQ-11-70856823](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.76.73.72&job_number=1A14T430009&date=20251013&filename=TIQ-11-70856823)
- **Saw** 2026-05-12: 衛生福利部中區兒童之家, 115年度計程車租車(含駕駛)案 | case number 11506001 | medical | goods (A.21.100.12:11506001). [source](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=A.21.100.12&job_number=11506001&date=20260512&filename=PPW-1-70102002)  
  **Predicted** If an agency publicly asks suppliers for reference information for goods, expect its tender notice with the same case number (same organisation) within 90 days. Window closes 2026-08-10.  
  **Happened** 2026-06-16, 35 days later: 衛生福利部中區兒童之家, 115年度公務車租車(含駕駛)案. [pcc:TIQ-11-71048545](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=A.21.100.12&job_number=11506001&date=20260616&filename=TIQ-11-71048545)

Signals with no tender (false alarms): 2023-01-03 台灣電力股份有限公司輸變電工程處 (3.13.32.16:111A002); 2024-06-26 國防部軍備局生產製造中心 (3.5.10.100:113-354); 2025-09-25 國防部海軍司令部 (3.5.48:PD15056P).
Tenders with no signal (misses): [pcc:TIQ-1-71177724](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.13.31&job_number=0081400091&date=20261127&filename=TIQ-1-71177724) 2026-11-27; [pcc:TIQ-1-71176187](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=A.19.6&job_number=TT114A02&date=20261127&filename=TIQ-1-71176187) 2026-11-27; [pcc:TIQ-1-71178152](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.5.10.100&job_number=JK15037P034&date=20261127&filename=TIQ-1-71178152) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-01-03 to 2026-11-27; plus lab/corpus_extra/w4-exhaust-tw-pcc-tenders.jsonl (705875 tenders). Thresholds: lab/bench.py, top of file.
