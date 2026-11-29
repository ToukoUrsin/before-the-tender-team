# PARTIAL: Taiwan: public review of tender documents (PCC), goods (財物)

**Idea.** A Taiwanese agency posts its draft tender documents for public review; the tender notice with the same case number follows. Slice: goods (財物).
**Rule.** If an agency posts tender documents for goods for public review, expect its tender notice with the same case number (same organisation) within 90 days of the review notice.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** Government e-Procurement System of Taiwan (PCC), daily notice lists, read through the g0v/OpenFun mirror API

**Verdict: PARTIAL.** fails: lead time (median 21.0 days (need 30))

| | |
|---|---|
| Signals | 1174 in the file, 972 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 82%: 795 of 972 (95% interval 79% to 84%) |
| Baseline 1: same organisations, random days away from the signal's own window | 96% (organisation level; after the signal: 100%; n=966) |
| Baseline 2: matched organisations without the signal | 97% (746 control organisations) |
| Same organisations, same length of time just before the signal | 99% |
| Lift over random days | 1.04 (95% interval 1.02 to 1.05) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.03 (95% interval 1.02 to 1.05) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 13 of 937 codes ever seen in a notice |
| Lead time (signal to tender) | median 21.0 days; middle half 14.0 to 34.0; 31% at least 30 days ahead (n=795) |
| Real tenders in scope | 316912; caught 1406 (0.4%); missed 315506 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 1103 | 57% (628) | 0.2% (709 of 316912) | 1.05 |
| balanced | 90 | 972 | 82% (795) | 0.4% (1406 of 316912) | 1.04 |
| wide | 180 | 801 | 84% (674) | 0.5% (1537 of 316912) | 1.03 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 972 scoreable signals (need 30)
- PASS **hit rate**: 82%, 95% interval 79% to 84% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 921 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.04 (95% interval 1.02 to 1.05) over a baseline of 96%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 21.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-02-06: before 83% (566 of 681), after 79% (229 of 291)

## Leakage
- Signals with any linked tender: 921. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (0.1%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 937; already in a notice on or before the signal date: 13; only ever in awards, direct awards or prior notices (no call): 16.

## Out of time
- cut 2026-02-06: before 83% (566 of 681), after 79% (229 of 291). Holds.

## Organisations
- 325 organisations in the signals, 318 found as buyers in the corpus (317 exact name, 0 by name inside name, 1 by key words, 0 by national id); 7 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-06-30: 臺灣銀行股份有限公司, 飲水機 | case number LP5-112027 | other | goods | budget TWD 220,000,000 (A.7.31.1:LP5-112027). [source](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=A.7.31.1&job_number=LP5-112027&date=20230630&filename=DTG-1-70004600)  
  **Predicted** If an agency posts tender documents for goods for public review, expect its tender notice with the same case number (same organisation) within 90 days of the review notice. Window closes 2023-09-28.  
  **Happened** 2023-07-14, 14 days later: 臺灣銀行股份有限公司, 飲水機. [pcc:TIQ-1-70286260](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=A.7.31.1&job_number=LP5-112027&date=20230714&filename=TIQ-1-70286260)
- **Saw** 2024-01-03: 中華郵政股份有限公司, 113年汰換整合郵務窗口系統設備 | case number 113-A004 | it | goods | budget TWD 210,755,768 (3.15.83:113-A004). [source](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.15.83&job_number=113-A004&date=20240103&filename=DTG-1-70006242)  
  **Predicted** If an agency posts tender documents for goods for public review, expect its tender notice with the same case number (same organisation) within 90 days of the review notice. Window closes 2024-04-02.  
  **Happened** 2024-01-24, 21 days later: 中華郵政股份有限公司, 113年汰換整合郵務窗口系統設備. [pcc:TIQ-1-70420714](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.15.83&job_number=113-A004&date=20240124&filename=TIQ-1-70420714)
- **Saw** 2024-05-10: 公務人員保障暨培訓委員會, 玉衡樓網路佈線及網路交換器採購案 | case number 1130504 | it | goods (6.4:1130504). [source](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=6.4&job_number=1130504&date=20240510&filename=DTG-1-70007307)  
  **Predicted** If an agency posts tender documents for goods for public review, expect its tender notice with the same case number (same organisation) within 90 days of the review notice. Window closes 2024-08-08.  
  **Happened** 2024-06-13, 34 days later: 公務人員保障暨培訓委員會, 玉衡樓網路佈線及網路交換器採購案. [pcc:TIQ-1-70515389](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=6.4&job_number=1130504&date=20240613&filename=TIQ-1-70515389)
- **Saw** 2024-10-11: 臺灣菸酒股份有限公司, 0.5公升罐裝啤酒鋁罐83,000仟套 | case number 113-6006-4-003 | other | goods (3.7.74:113-6006-4-003). [source](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.7.74&job_number=113-6006-4-003&date=20241011&filename=DTG-1-70008552)  
  **Predicted** If an agency posts tender documents for goods for public review, expect its tender notice with the same case number (same organisation) within 90 days of the review notice. Window closes 2025-01-09.  
  **Happened** 2024-10-22, 11 days later: 臺灣菸酒股份有限公司, 0.5公升罐裝啤酒鋁罐83,000仟套. [pcc:TIQ-1-70597716](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.7.74&job_number=113-6006-4-003&date=20241022&filename=TIQ-1-70597716)
- **Saw** 2026-01-09: 內政部警政署航空警察局, 第三航廈爆裂物偵檢儀設備30部採購案 | case number HKT-115S005 | transport | goods | budget TWD 64,480,000 (3.1.1.3:HKT-115S005). [source](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.1.1.3&job_number=HKT-115S005&date=20260109&filename=DTG-1-70012239)  
  **Predicted** If an agency posts tender documents for goods for public review, expect its tender notice with the same case number (same organisation) within 90 days of the review notice. Window closes 2026-04-09.  
  **Happened** 2026-03-03, 53 days later: 內政部警政署航空警察局, 第三航廈爆裂物偵檢儀設備30部採購案. [pcc:TIQ-1-70969608](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.1.1.3&job_number=HKT-115S005&date=20260303&filename=TIQ-1-70969608)

Signals with no tender (false alarms): 2023-01-03 衛生福利部豐原醫院 (A.21.100.35:FYH1122201); 2025-02-07 財團法人中華民國對外貿易發展協會 (03702716:2024NV000902); 2026-03-03 衛生福利部桃園醫院 (A.21.100.33:YY1150015).
Tenders with no signal (misses): [pcc:TIQ-1-71177724](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.13.31&job_number=0081400091&date=20261127&filename=TIQ-1-71177724) 2026-11-27; [pcc:TIQ-1-71176187](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=A.19.6&job_number=TT114A02&date=20261127&filename=TIQ-1-71176187) 2026-11-27; [pcc:TIQ-1-71178132](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.76.58&job_number=115A038&date=20261127&filename=TIQ-1-71178132) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-01-03 to 2026-11-27; plus lab/corpus_extra/w4-exhaust-tw-pcc-tenders.jsonl (705875 tenders). Thresholds: lab/bench.py, top of file.
