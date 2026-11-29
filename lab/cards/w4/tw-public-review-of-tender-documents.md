# PARTIAL: Taiwan: public review of tender documents (PCC), medical and lab keywords

**Idea.** A Taiwanese agency posts its draft tender documents for public review; the tender notice with the same case number follows.
**Rule.** If an agency posts tender documents for public review, expect its tender notice with the same case number within 90 days of the first review day.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** Government e-Procurement System (PCC), public review of tender documents

**Verdict: PARTIAL.** fails: lead time (median 17.0 days (need 30))

| | |
|---|---|
| Signals | 168 in the file, 125 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 91%: 114 of 125 (95% interval 85% to 95%) |
| Baseline 1: same organisations, random days away from the signal's own window | 91% (organisation level; after the signal: 100%; n=125) |
| Baseline 2: matched organisations without the signal | 97% (250 control organisations) |
| Same organisations, same length of time just before the signal | 97% |
| Lift over random days | 1.10 (95% interval 1.04 to 1.16) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.03 (95% interval 1.00 to 1.07) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 0 of 152 codes ever seen in a notice |
| Lead time (signal to tender) | median 17.0 days; middle half 12.0 to 31.2; 25% at least 30 days ahead (n=114) |
| Real tenders in scope | 139359; caught 273 (0.2%); missed 139086 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 153 | 71% (108) | 0.1% (123 of 139359) | 1.13 |
| balanced | 90 | 125 | 91% (114) | 0.2% (273 of 139359) | 1.10 |
| wide | 180 | 96 | 99% (95) | 0.2% (299 of 139359) | 1.10 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 125 scoreable signals (need 30)
- PASS **hit rate**: 91%, 95% interval 85% to 95% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 152 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.10 (95% interval 1.04 to 1.16) over a baseline of 91%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 17.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-03-18: before 97% (84 of 87), after 79% (30 of 38)

## Leakage
- Signals with any linked tender: 152. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 152; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2026-03-18: before 97% (84 of 87), after 79% (30 of 38). Holds.

## Organisations
- 72 organisations in the signals, 72 found as buyers in the corpus (72 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-09-19: 財團法人船舶暨海洋產業研發中心, 國家船模實驗室新建工程採購案 | review period 112/09/19 ─ 112/09/23 (SOIC2023-04). [source](https://web.pcc.gov.tw/prkms/urlSelector/common/tpRead?pk=NzAwMDUyNzE=)  
  **Predicted** If an agency posts tender documents for public review, expect its tender notice with the same case number within 90 days of the first review day. Window closes 2023-12-18.  
  **Happened** 2023-10-06, 17 days later: 財團法人船舶暨海洋產業研發中心, 國家船模實驗室新建工程採購案. [pcc:TIQ-1-70334350](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=20742353&job_number=SOIC2023-04&date=20231006&filename=TIQ-1-70334350)
- **Saw** 2024-05-21: 國家環境研究院, 頂空氣相層析質譜儀一套 | review period 113/05/21 ─ 113/05/27 (113FC018). [source](https://web.pcc.gov.tw/prkms/urlSelector/common/tpRead?pk=NzAwMDc0MDM=)  
  **Predicted** If an agency posts tender documents for public review, expect its tender notice with the same case number within 90 days of the first review day. Window closes 2024-08-19.  
  **Happened** 2024-05-31, 10 days later: 國家環境研究院, 頂空氣相層析質譜儀一套. [pcc:TIQ-1-70506948](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=A.23.5&job_number=113FC018&date=20240531&filename=TIQ-1-70506948)
- **Saw** 2025-03-13: 國家環境研究院, 閉路式溫室氣體通量監測儀器 | review period 114/03/13 ─ 114/03/17 (114FC014). [source](https://web.pcc.gov.tw/prkms/urlSelector/common/tpRead?pk=NzAwMDk3MzM=)  
  **Predicted** If an agency posts tender documents for public review, expect its tender notice with the same case number within 90 days of the first review day. Window closes 2025-06-11.  
  **Happened** 2025-03-25, 12 days later: 國家環境研究院, 閉路式溫室氣體通量監測儀器. [pcc:TIQ-1-70722490](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=A.23.5&job_number=114FC014&date=20250325&filename=TIQ-1-70722490)
- **Saw** 2026-01-23: 臺北榮民總醫院, 單孔手術系統組(單醫師主控台)租賃 | review period 115/01/23 ─ 115/01/29 (M11471V). [source](https://web.pcc.gov.tw/prkms/urlSelector/common/tpRead?pk=NzAwMTIzNTQ=)  
  **Predicted** If an agency posts tender documents for public review, expect its tender notice with the same case number within 90 days of the first review day. Window closes 2026-04-23.  
  **Happened** 2026-03-20, 56 days later: 臺北榮民總醫院, 單孔手術系統組(單醫師主控台)租賃. [pcc:TIQ-1-70985227](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.32.80&job_number=M11471V&date=20260320&filename=TIQ-1-70985227)
- **Saw** 2026-08-18: 衛生福利部疾病管制署, 「115年度擴大A型流感病毒分型檢測委託檢驗計畫」採購案 | review period 115/08/18 ─ 115/08/24 (KA115067). [source](https://web.pcc.gov.tw/prkms/urlSelector/common/tpRead?pk=NzAwMTQ5NjY=)  
  **Predicted** If an agency posts tender documents for public review, expect its tender notice with the same case number within 90 days of the first review day. Window closes 2026-11-16.  
  **Happened** 2026-09-16, 29 days later: 衛生福利部疾病管制署, 「115年度擴大A型流感病毒分型檢測委託檢驗計畫」採購案. [pcc:TIQ-3-71116024](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=A.21.1&job_number=KA115067&date=20260916&filename=TIQ-3-71116024)

Signals with no tender (false alarms): 2023-03-07 內政部營建署 (108-C303-01-08-6510-111-0); 2026-03-20 臺北榮民總醫院 (M11470V); 2026-07-08 立法院 (1150800113).
Tenders with no signal (misses): [pcc:TIQ-1-71170188](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=A.5.24&job_number=HE16063P003&date=20261127&filename=TIQ-1-71170188) 2026-11-27; [pcc:TIQ-1-71170376](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.5.11&job_number=NF16049P024&date=20261127&filename=TIQ-1-71170376) 2026-11-27; [pcc:TIQ-1-71170461](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.5.11&job_number=NF16043P023&date=20261127&filename=TIQ-1-71170461) 2026-11-27.

## Earlier claim
- {"where": "signals/proof/east-asia-prespec.md; signals_summary.csv row east-asia-prespec", "n_signals": 98, "hit_rate": 0.91, "median_lead_days": 18, "baseline": null, "verdict": "PROVEN", "text": "89 of 98 medical/lab public reviews followed by the tender with the same case number, median 18 days (IQR 12 to 33); all buyers: 130 of 152 (86%), median 20 days"}

Corpus: 4,720,359 notices (2,120,847 calls), 2023-01-03 to 2026-11-27; plus lab/corpus_extra/tw-pcc-tenders-full.jsonl (1137880 tenders). Thresholds: lab/bench.py, top of file.
