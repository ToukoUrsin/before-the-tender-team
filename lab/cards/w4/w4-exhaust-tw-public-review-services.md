# PARTIAL: Taiwan: public review of tender documents (PCC), services (勞務)

**Idea.** A Taiwanese agency posts its draft tender documents for public review; the tender notice with the same case number follows. Slice: services (勞務).
**Rule.** If an agency posts tender documents for services for public review, expect its tender notice with the same case number (same organisation) within 90 days of the review notice.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** Government e-Procurement System of Taiwan (PCC), daily notice lists, read through the g0v/OpenFun mirror API

**Verdict: PARTIAL.** fails: lead time (median 17.0 days (need 30))

| | |
|---|---|
| Signals | 2645 in the file, 1369 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 76%: 1042 of 1369 (95% interval 74% to 78%) |
| Baseline 1: same organisations, random days away from the signal's own window | 94% (organisation level; after the signal: 99%; n=1344) |
| Baseline 2: matched organisations without the signal | 93% (877 control organisations) |
| Same organisations, same length of time just before the signal | 97% |
| Lift over random days | 1.05 (95% interval 1.04 to 1.07) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.06 (95% interval 1.05 to 1.08) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 15 of 1933 codes ever seen in a notice |
| Lead time (signal to tender) | median 17.0 days; middle half 12.0 to 30.0; 26% at least 30 days ahead (n=1042) |
| Real tenders in scope | 403431; caught 2325 (0.6%); missed 401106 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 2068 | 62% (1279) | 0.4% (1577 of 403431) | 1.08 |
| balanced | 90 | 1369 | 76% (1042) | 0.6% (2325 of 403431) | 1.05 |
| wide | 180 | 835 | 82% (683) | 0.6% (2410 of 403431) | 1.04 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1369 scoreable signals (need 30)
- PASS **hit rate**: 76%, 95% interval 74% to 78% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 2 of 1913 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.05 (95% interval 1.04 to 1.07) over a baseline of 94%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0.1% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 17.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-07-02: before 76% (736 of 964), after 76% (306 of 405)

## Leakage
- Signals with any linked tender: 1913. Tender on or before the signal (and none after): 2. Same procedure as the signal: 0. Share not ahead: 0.1%.
- Hits inside 7 days: 4 (0.4%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 1933; already in a notice on or before the signal date: 15; only ever in awards, direct awards or prior notices (no call): 20.

## Out of time
- cut 2026-07-02: before 76% (736 of 964), after 76% (306 of 405). Holds.

## Organisations
- 605 organisations in the signals, 590 found as buyers in the corpus (589 exact name, 0 by name inside name, 1 by key words, 0 by national id); 15 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-09-21: 台灣電力股份有限公司, 金門區營業處配電暨材料大樓新建工程委託設計監造技術服務工作 | case number 0171200025 | construction | services | budget TWD 61,165,796 (3.13.31:0171200025). [source](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.13.31&job_number=0171200025&date=20230921&filename=DTG-1-70005325)  
  **Predicted** If an agency posts tender documents for services for public review, expect its tender notice with the same case number (same organisation) within 90 days of the review notice. Window closes 2023-12-20.  
  **Happened** 2023-11-07, 47 days later: 台灣電力股份有限公司, 金門區營業處配電暨材料大樓新建工程委託設計監造技術服務工作. [pcc:TIQ-3-70355337](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.13.31&job_number=0171200025&date=20231107&filename=TIQ-3-70355337)
- **Saw** 2026-05-22: 嘉義縣政府, 嘉義縣政府115-116年度「老宅延壽機能復新計畫地方服務團」委託專業服務案 | case number 115QM289 | other | services | budget TWD 12,000,000 (3.76.50:115QM289). [source](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.76.50&job_number=115QM289&date=20260522&filename=DTG-1-70013464)  
  **Predicted** If an agency posts tender documents for services for public review, expect its tender notice with the same case number (same organisation) within 90 days of the review notice. Window closes 2026-08-20.  
  **Happened** 2026-06-08, 17 days later: 嘉義縣政府, 嘉義縣政府115-116年度「老宅延壽機能復新計畫地方服務團」委託專業服務案. [pcc:TIQ-3-71042368](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.76.50&job_number=115QM289&date=20260608&filename=TIQ-3-71042368)
- **Saw** 2026-07-01: 桃園國際機場股份有限公司, 116至118年焚化爐操作維護暨廢棄物清運契約 | case number P1162000010 | other | services | budget TWD 614,821,940 (3.15.85:P1162000010). [source](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.15.85&job_number=P1162000010&date=20260701&filename=DTG-1-70014024)  
  **Predicted** If an agency posts tender documents for services for public review, expect its tender notice with the same case number (same organisation) within 90 days of the review notice. Window closes 2026-09-29.  
  **Happened** 2026-07-31, 30 days later: 桃園國際機場股份有限公司, 116至118年焚化爐操作維護暨廢棄物清運契約. [pcc:TIQ-3-71084239](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.15.85&job_number=P1162000010&date=20260731&filename=TIQ-3-71084239)
- **Saw** 2026-08-07: 臺南市政府工務局, 115年度工務局資訊系統機房維護暨機房資訊設備更新及擴充案 | case number 21150801 | it | services | budget TWD 4,290,000 (3.95.11:21150801). [source](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.95.11&job_number=21150801&date=20260807&filename=DTG-1-70014779)  
  **Predicted** If an agency posts tender documents for services for public review, expect its tender notice with the same case number (same organisation) within 90 days of the review notice. Window closes 2026-11-05.  
  **Happened** 2026-08-17, 10 days later: 臺南市政府工務局, 115年度工務局資訊系統機房維護暨機房資訊設備更新及擴充案. [pcc:TIQ-3-71094491](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.95.11&job_number=21150801&date=20260817&filename=TIQ-3-71094491)
- **Saw** 2026-08-12: 中華郵政股份有限公司桃園郵局, 承攬桃園快捷股、八德大湳、大園、大溪郵局投遞前郵件分揀 | case number E115015 | other | services | budget TWD 15,722,025 (3.15.83.7:E115015). [source](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.15.83.7&job_number=E115015&date=20260812&filename=DTG-1-70014854)  
  **Predicted** If an agency posts tender documents for services for public review, expect its tender notice with the same case number (same organisation) within 90 days of the review notice. Window closes 2026-11-10.  
  **Happened** 2026-08-24, 12 days later: 中華郵政股份有限公司桃園郵局, 承攬桃園快捷股、八德大湳、大園、大溪郵局投遞前郵件分揀. [pcc:TIQ-1-71098691](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.15.83.7&job_number=E115015&date=20260824&filename=TIQ-1-71098691)

Signals with no tender (false alarms): 2023-01-18 新北市政府水利局 (3.82.25:1120074047); 2025-08-14 新竹縣政府文化局 (3.76.44.29:C114061); 2026-06-30 台灣中油股份有限公司石化事業部 (3.13.50.47:UCA158C007).
Tenders with no signal (misses): [pcc:TIQ-1-71177724](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.13.31&job_number=0081400091&date=20261127&filename=TIQ-1-71177724) 2026-11-27; [pcc:TIQ-1-71176187](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=A.19.6&job_number=TT114A02&date=20261127&filename=TIQ-1-71176187) 2026-11-27; [pcc:TIQ-1-71178132](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.76.58&job_number=115A038&date=20261127&filename=TIQ-1-71178132) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-01-03 to 2026-11-27; plus lab/corpus_extra/w4-exhaust-tw-pcc-tenders.jsonl (705875 tenders). Thresholds: lab/bench.py, top of file.
