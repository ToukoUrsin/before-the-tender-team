# PARTIAL: Taiwan: public review of tender documents (PCC), every sector

**Idea.** A Taiwanese agency posts its draft tender documents for public review; the tender notice with the same case number follows.
**Rule.** If an agency posts its tender documents for public review, expect its tender notice with the same case number (same organisation) within 90 days of the review notice.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** Government e-Procurement System of Taiwan (PCC), daily notice lists, read through the g0v/OpenFun mirror API

**Verdict: PARTIAL.** fails: lead time (median 17.0 days (need 30))

| | |
|---|---|
| Signals | 8874 in the file, 6952 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 78%: 5443 of 6952 (95% interval 77% to 79%) |
| Baseline 1: same organisations, random days away from the signal's own window | 94% (organisation level; after the signal: 99%; n=6902) |
| Baseline 2: matched organisations without the signal | 96% (706 control organisations) |
| Same organisations, same length of time just before the signal | 98% |
| Lift over random days | 1.05 (95% interval 1.05 to 1.06) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.03 (95% interval 1.03 to 1.04) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 40 of 6964 codes ever seen in a notice |
| Lead time (signal to tender) | median 17.0 days; middle half 12.0 to 30.0; 25% at least 30 days ahead (n=5443) |
| Real tenders in scope | 548196; caught 10732 (2.0%); missed 537464 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 8056 | 60% (4857) | 1.1% (5962 of 548196) | 1.07 |
| balanced | 90 | 6952 | 78% (5443) | 2.0% (10732 of 548196) | 1.05 |
| wide | 180 | 5849 | 83% (4827) | 2.2% (11824 of 548196) | 1.04 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 6952 scoreable signals (need 30)
- PASS **hit rate**: 78%, 95% interval 77% to 79% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 2 of 6901 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.05 (95% interval 1.05 to 1.06) over a baseline of 94%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 17.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-12-09: before 80% (3886 of 4869), after 75% (1557 of 2083)

## Leakage
- Signals with any linked tender: 6901. Tender on or before the signal (and none after): 2. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 7 (0.1%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 6964; already in a notice on or before the signal date: 40; only ever in awards, direct awards or prior notices (no call): 63.

## Out of time
- cut 2025-12-09: before 80% (3886 of 4869), after 75% (1557 of 2083). Holds.

## Organisations
- 1094 organisations in the signals, 1070 found as buyers in the corpus (1069 exact name, 0 by name inside name, 1 by key words, 0 by national id); 24 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-09-25: 桃園市政府工務局, 平鎮南勢綜合行政大樓新建工程 | case number 1120922-A1 | construction | works | budget TWD 746,421,941 (3.80.11:1120922-A1). [source](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.80.11&job_number=1120922-A1&date=20230925&filename=DTG-1-70005351)  
  **Predicted** If an agency posts its tender documents for public review, expect its tender notice with the same case number (same organisation) within 90 days of the review notice. Window closes 2023-12-24.  
  **Happened** 2023-10-25, 30 days later: 桃園市政府工務局, 平鎮南勢綜合行政大樓新建工程. [pcc:TIQ-1-70344950](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.80.11&job_number=1120922-A1&date=20231025&filename=TIQ-1-70344950)
- **Saw** 2024-01-22: 高雄市政府水利局, 小港路、中鋼路、沿海路及立群路區域用戶接管工程第1期(Ⅲ) | case number C1130139 | construction | works | budget TWD 216,140,000 (3.97.25:C1130139). [source](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.97.25&job_number=C1130139&date=20240122&filename=DTG-1-70006386)  
  **Predicted** If an agency posts its tender documents for public review, expect its tender notice with the same case number (same organisation) within 90 days of the review notice. Window closes 2024-04-21.  
  **Happened** 2024-03-11, 49 days later: 高雄市政府水利局, 小港路、中鋼路、沿海路及立群路區域用戶接管工程第1期(Ⅲ). [pcc:TIQ-1-70450430](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.97.25&job_number=C1130139&date=20240311&filename=TIQ-1-70450430)
- **Saw** 2024-09-24: 臺東縣政府, 臺東極限運動公園新建工程 | case number 113190410376 | construction | works | budget TWD 72,609,087 (3.76.54:113190410376). [source](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.76.54&job_number=113190410376&date=20240924&filename=DTG-1-70008456)  
  **Predicted** If an agency posts its tender documents for public review, expect its tender notice with the same case number (same organisation) within 90 days of the review notice. Window closes 2024-12-23.  
  **Happened** 2024-10-11, 17 days later: 臺東縣政府, 臺東極限運動公園新建工程. [pcc:TIQ-1-70589356](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.76.54&job_number=113190410376&date=20241011&filename=TIQ-1-70589356)
- **Saw** 2025-04-15: 交通部公路局東區養護工程分局, 台9丁線16K+900~21K+702路面及排水改善工程 | case number 1144B045 | construction | works | budget TWD 52,563,111 (A.15.3.4:1144B045). [source](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=A.15.3.4&job_number=1144B045&date=20250415&filename=DTG-1-70009979)  
  **Predicted** If an agency posts its tender documents for public review, expect its tender notice with the same case number (same organisation) within 90 days of the review notice. Window closes 2025-07-14.  
  **Happened** 2025-04-25, 10 days later: 交通部公路局東區養護工程分局, 台9丁線16K+900~21K+702路面及排水改善工程. [pcc:TIQ-1-70745614](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=A.15.3.4&job_number=1144B045&date=20250425&filename=TIQ-1-70745614)
- **Saw** 2026-07-03: 台灣電力股份有限公司台北西區營業處, 台北西區營業處115年度乙工區配電外線工程 | case number 1171570009 | construction | works | budget TWD 80,000,000 (3.13.31.5:1171570009). [source](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.13.31.5&job_number=1171570009&date=20260703&filename=DTG-1-70014077)  
  **Predicted** If an agency posts its tender documents for public review, expect its tender notice with the same case number (same organisation) within 90 days of the review notice. Window closes 2026-10-01.  
  **Happened** 2026-07-15, 12 days later: 台灣電力股份有限公司台北西區營業處, 台北西區營業處115年度乙工區配電外線工程. [pcc:TIQ-1-71070654](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.13.31.5&job_number=1171570009&date=20260715&filename=TIQ-1-71070654)

Signals with no tender (false alarms): 2023-01-03 臺北自來水事業處 (3.79.27:11205004203); 2024-09-24 台灣自來水股份有限公司 (3.13.52:113092301); 2025-12-30 澎湖縣政府 (3.76.56:CW-11140077).
Tenders with no signal (misses): [pcc:TIQ-1-71177724](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.13.31&job_number=0081400091&date=20261127&filename=TIQ-1-71177724) 2026-11-27; [pcc:TIQ-1-71176187](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=A.19.6&job_number=TT114A02&date=20261127&filename=TIQ-1-71176187) 2026-11-27; [pcc:TIQ-1-71178132](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.76.58&job_number=115A038&date=20261127&filename=TIQ-1-71178132) 2026-11-27.

## Earlier claim
- {"where": "signals/proof/east-asia-prespec.md; card tw-public-review-of-tender-documents", "n_signals": 98, "hit_rate": 0.91, "median_lead_days": 18, "baseline": null, "verdict": "PROVEN", "text": "89 of 98 medical/lab public reviews followed by the tender with the same case number, median 18 days (IQR 12 to 33); all buyers: 130 of 152 (86%), median 20 days"}

Corpus: 4,720,359 notices (2,120,847 calls), 2023-01-03 to 2026-11-27; plus lab/corpus_extra/w4-exhaust-tw-pcc-tenders.jsonl (705875 tenders). Thresholds: lab/bench.py, top of file.
