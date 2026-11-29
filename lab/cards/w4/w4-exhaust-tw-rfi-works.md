# PROVEN: Taiwan: public request for reference information from suppliers (PCC), works (工程) by title words

**Idea.** A Taiwanese agency publicly asks suppliers for reference information (specifications, prices) before it tenders; the tender notice with the same case number follows. Slice: works (工程).
**Rule.** If an agency publicly asks suppliers for reference information for works, expect its tender notice with the same case number (same organisation) within 90 days.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** Government e-Procurement System of Taiwan (PCC), daily notice lists, read through the g0v/OpenFun mirror API

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 7404 in the file, 6693 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 19%: 1298 of 6693 (95% interval 18% to 20%) |
| Baseline 1: same organisations, random days away from the signal's own window | 93% (organisation level; after the signal: 95%; n=6424) |
| Baseline 2: matched organisations without the signal | 93% (996 control organisations) |
| Same organisations, same length of time just before the signal | 95% |
| Lift over random days | 1.03 (95% interval 1.02 to 1.04) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.02 (95% interval 1.01 to 1.03) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 114 of 2036 codes ever seen in a notice |
| Lead time (signal to tender) | median 31.0 days; middle half 16.0 to 51.0; 52% at least 30 days ahead (n=1298) |
| Real tenders in scope | 334386; caught 2305 (0.7%); missed 332081 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 60 | 6909 | 16% (1113) | 0.5% (1761 of 334386) | 1.03 |
| balanced | 90 | 6693 | 19% (1298) | 0.7% (2305 of 334386) | 1.03 |
| wide | 180 | 5949 | 23% (1355) | 0.9% (2940 of 334386) | 1.02 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 6693 scoreable signals (need 30)
- PASS **hit rate**: 19%, 95% interval 18% to 20% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 109 of 1750 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.03 (95% interval 1.02 to 1.04) over a baseline of 93%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 2.8% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 31.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-12-12: before 19% (871 of 4685), after 21% (427 of 2008)

## Leakage
- Signals with any linked tender: 1750. Tender on or before the signal (and none after): 49. Same procedure as the signal: 0. Share not ahead: 2.8%.
- Hits inside 7 days: 79 (6.1%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 2036; already in a notice on or before the signal date: 114; only ever in awards, direct awards or prior notices (no call): 286.

## Out of time
- cut 2025-12-12: before 19% (871 of 4685), after 21% (427 of 2008). Holds.

## Organisations
- 694 organisations in the signals, 631 found as buyers in the corpus (630 exact name, 0 by name inside name, 1 by key words, 0 by national id); 63 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-07-03: 國防部軍備局生產製造中心, 34案、精五廠房屋頂防(漏)水暨地下柴油庫整修工程 | case number 112-1131122021020 | construction | works (3.5.10.100:112-1131122021020). [source](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.5.10.100&job_number=112-1131122021020&date=20230703&filename=PPW-1-70021571)  
  **Predicted** If an agency publicly asks suppliers for reference information for works, expect its tender notice with the same case number (same organisation) within 90 days. Window closes 2023-10-01.  
  **Happened** 2023-07-12, 9 days later: 國防部軍備局生產製造中心, 34案、精五廠房屋頂防(漏)水暨地下柴油庫整修工程. [pcc:TIQ-1-70283839](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.5.10.100&job_number=112-1131122021020&date=20230712&filename=TIQ-1-70283839)
- **Saw** 2023-07-27: 國防部空軍司令部, 營區阻絕設施整修 | case number EV13028P | construction | works (3.5.49:EV13028P). [source](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.5.49&job_number=EV13028P&date=20230727&filename=PPW-1-70023145)  
  **Predicted** If an agency publicly asks suppliers for reference information for works, expect its tender notice with the same case number (same organisation) within 90 days. Window closes 2023-10-25.  
  **Happened** 2023-10-06, 71 days later: 國防部空軍司令部, 028等3處電力改善. [pcc:TIQ-1-70333847](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.5.49&job_number=EV13028P&date=20231006&filename=TIQ-1-70333847)
- **Saw** 2024-10-15: 花蓮縣壽豐鄉壽豐國民小學, 壽豐國小風雨教室設施設備改善工程 | case number SFOPS11311 | construction | works (3.76.55.97.24:SFOPS11311). [source](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.76.55.97.24&job_number=SFOPS11311&date=20241015&filename=PPW-1-70051448)  
  **Predicted** If an agency publicly asks suppliers for reference information for works, expect its tender notice with the same case number (same organisation) within 90 days. Window closes 2025-01-13.  
  **Happened** 2024-12-05, 51 days later: 花蓮縣壽豐鄉壽豐國民小學, 壽豐國小風雨教室設施設備改善工程. [pcc:TIQ-1-70641004](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.76.55.97.24&job_number=SFOPS11311&date=20241205&filename=TIQ-1-70641004)
- **Saw** 2025-09-08: 台灣電力股份有限公司高屏供電區營運處, 161kV南火四維電纜汰換工程 | case number 4901470041 | construction | works (3.13.31.98:4901470041). [source](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.13.31.98&job_number=4901470041&date=20250908&filename=PPW-1-70077821)  
  **Predicted** If an agency publicly asks suppliers for reference information for works, expect its tender notice with the same case number (same organisation) within 90 days. Window closes 2025-12-07.  
  **Happened** 2025-10-09, 31 days later: 台灣電力股份有限公司高屏供電區營運處, 161kV 南火~四維電纜汰換工程. [pcc:TIQ-1-70856507](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.13.31.98&job_number=4901470041&date=20251009&filename=TIQ-1-70856507)
- **Saw** 2026-05-13: 國防部軍備局, 新北市土城區房建物拆除清運工程(A23彈藥庫) | case number 115KB05000561300180 | construction | works (3.5.10:115KB05000561300180). [source](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.5.10&job_number=115KB05000561300180&date=20260513&filename=PPW-1-70102295)  
  **Predicted** If an agency publicly asks suppliers for reference information for works, expect its tender notice with the same case number (same organisation) within 90 days. Window closes 2026-08-11.  
  **Happened** 2026-05-29, 16 days later: 國防部軍備局, 新北市土城區房建物拆除清運工程(A23彈藥庫). [pcc:TIQ-1-71035664](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.5.10&job_number=115KB05000561300180&date=20260529&filename=TIQ-1-71035664)

Signals with no tender (false alarms): 2023-01-03 臺北市政府環境保護局北投垃圾焚化廠 (3.79.15.5:1120101S0003); 2024-10-21 臺北市政府環境保護局北投垃圾焚化廠 (3.79.15.5:1130723S0085A114); 2025-11-06 台灣電力股份有限公司台中發電廠 (3.13.31.45:C20253711141031).
Tenders with no signal (misses): [pcc:TIQ-1-71177724](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.13.31&job_number=0081400091&date=20261127&filename=TIQ-1-71177724) 2026-11-27; [pcc:TIQ-1-71176187](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=A.19.6&job_number=TT114A02&date=20261127&filename=TIQ-1-71176187) 2026-11-27; [pcc:TIQ-1-71178152](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.5.10.100&job_number=JK15037P034&date=20261127&filename=TIQ-1-71178152) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-01-03 to 2026-11-27; plus lab/corpus_extra/w4-exhaust-tw-pcc-tenders.jsonl (705875 tenders). Thresholds: lab/bench.py, top of file.
