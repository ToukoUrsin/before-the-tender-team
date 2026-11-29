# PROVEN: Taiwan: public review of tender documents (PCC), budget of TWD 1 billion or more

**Idea.** A Taiwanese agency posts its draft tender documents for public review; the tender notice with the same case number follows. Slice: stated budget of TWD 1 billion or more.
**Rule.** If an agency posts its tender documents for public review with a budget of TWD 1 billion or more, expect its tender notice with the same case number (same organisation) within 90 days of the review notice.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** Government e-Procurement System of Taiwan (PCC), daily notice lists, read through the g0v/OpenFun mirror API

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 455 in the file, 427 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 62%: 266 of 427 (95% interval 58% to 67%) |
| Baseline 1: same organisations, random days away from the signal's own window | 93% (organisation level; after the signal: 99%; n=418) |
| Baseline 2: matched organisations without the signal | 93% (403 control organisations) |
| Same organisations, same length of time just before the signal | 98% |
| Lift over random days | 1.07 (95% interval 1.04 to 1.10) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.06 (95% interval 1.03 to 1.09) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 6 of 341 codes ever seen in a notice |
| Lead time (signal to tender) | median 32.0 days; middle half 21.0 to 49.0; 53% at least 30 days ahead (n=266) |
| Real tenders in scope | 188864; caught 415 (0.2%); missed 188449 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 455 | 30% (137) | 0.1% (138 of 188864) | 1.07 |
| balanced | 90 | 427 | 62% (266) | 0.2% (415 of 188864) | 1.07 |
| wide | 180 | 388 | 69% (269) | 0.3% (567 of 188864) | 1.07 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 427 scoreable signals (need 30)
- PASS **hit rate**: 62%, 95% interval 58% to 67% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 333 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.07 (95% interval 1.04 to 1.10) over a baseline of 93%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 32.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-09-23: before 62% (185 of 299), after 63% (81 of 128)

## Leakage
- Signals with any linked tender: 333. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 341; already in a notice on or before the signal date: 6; only ever in awards, direct awards or prior notices (no call): 8.

## Out of time
- cut 2025-09-23: before 62% (185 of 299), after 63% (81 of 128). Holds.

## Organisations
- 132 organisations in the signals, 129 found as buyers in the corpus (129 exact name, 0 by name inside name, 0 by key words, 0 by national id); 3 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-02-21: 臺灣銀行股份有限公司, 警用應勤裝備 | case number LP5-112013 | other | goods | budget TWD 1,438,780,000 (A.7.31.1:LP5-112013). [source](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=A.7.31.1&job_number=LP5-112013&date=20230221&filename=DTG-1-70003236)  
  **Predicted** If an agency posts its tender documents for public review with a budget of TWD 1 billion or more, expect its tender notice with the same case number (same organisation) within 90 days of the review notice. Window closes 2023-05-22.  
  **Happened** 2023-03-25, 32 days later: 臺灣銀行股份有限公司, 警用應勤裝備. [pcc:TIQ-1-70218165](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=A.7.31.1&job_number=LP5-112013&date=20230325&filename=TIQ-1-70218165)
- **Saw** 2024-05-01: 中華郵政股份有限公司, 國外第3期委任投資公開評選受託投資機構 | case number 113-7B-9 | other | goods | budget TWD 1,064,976,070 (3.15.83:113-7B-9). [source](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.15.83&job_number=113-7B-9&date=20240501&filename=DTG-1-70007234)  
  **Predicted** If an agency posts its tender documents for public review with a budget of TWD 1 billion or more, expect its tender notice with the same case number (same organisation) within 90 days of the review notice. Window closes 2024-07-30.  
  **Happened** 2024-06-19, 49 days later: 中華郵政股份有限公司, 國外第3期委任投資公開評選受託投資機構. [pcc:TIQ-3-70518749](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.15.83&job_number=113-7B-9&date=20240619&filename=TIQ-3-70518749)
- **Saw** 2024-08-01: 臺灣菸酒股份有限公司, 大麥芽64,000公噸(淨重) | case number 113-6006-4-002 | other | goods | budget TWD 1,488,448,000 (3.7.74:113-6006-4-002). [source](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.7.74&job_number=113-6006-4-002&date=20240801&filename=DTG-1-70007996)  
  **Predicted** If an agency posts its tender documents for public review with a budget of TWD 1 billion or more, expect its tender notice with the same case number (same organisation) within 90 days of the review notice. Window closes 2024-10-30.  
  **Happened** 2024-08-16, 15 days later: 臺灣菸酒股份有限公司, 大麥芽64,000公噸(淨重). [pcc:TIQ-1-70556329](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.7.74&job_number=113-6006-4-002&date=20240816&filename=TIQ-1-70556329)
- **Saw** 2024-09-20: 臺灣銀行股份有限公司, 警衛勤務 | case number LP5-113022 | other | services | budget TWD 8,900,000,000 (A.7.31.1:LP5-113022). [source](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=A.7.31.1&job_number=LP5-113022&date=20240920&filename=DTG-1-70008380)  
  **Predicted** If an agency posts its tender documents for public review with a budget of TWD 1 billion or more, expect its tender notice with the same case number (same organisation) within 90 days of the review notice. Window closes 2024-12-19.  
  **Happened** 2024-10-11, 21 days later: 臺灣銀行股份有限公司, 警衛勤務. [pcc:TIQ-1-70589189](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=A.7.31.1&job_number=LP5-113022&date=20241011&filename=TIQ-1-70589189)
- **Saw** 2026-08-14: 臺灣銀行股份有限公司, 警衛勤務 | case number LP5-115031 | other | services | budget TWD 12,000,000,000 (A.7.31.1:LP5-115031). [source](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=A.7.31.1&job_number=LP5-115031&date=20260814&filename=DTG-1-70014879)  
  **Predicted** If an agency posts its tender documents for public review with a budget of TWD 1 billion or more, expect its tender notice with the same case number (same organisation) within 90 days of the review notice. Window closes 2026-11-12.  
  **Happened** 2026-10-13, 60 days later: 臺灣銀行股份有限公司, 警衛勤務. [pcc:TIQ-1-71134272](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=A.7.31.1&job_number=LP5-115031&date=20261013&filename=TIQ-1-71134272)

Signals with no tender (false alarms): 2023-01-03 衛生福利部豐原醫院 (A.21.100.35:FYH1122201); 2024-06-05 交通部民用航空局 (3.15.6:CAA113AEDTB01); 2025-07-30 交通部高速公路局 (3.15.28:114A041P001).
Tenders with no signal (misses): [pcc:TIQ-1-71177724](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.13.31&job_number=0081400091&date=20261127&filename=TIQ-1-71177724) 2026-11-27; [pcc:TIQ-1-71176187](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=A.19.6&job_number=TT114A02&date=20261127&filename=TIQ-1-71176187) 2026-11-27; [pcc:TIQ-1-71178152](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.5.10.100&job_number=JK15037P034&date=20261127&filename=TIQ-1-71178152) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-01-03 to 2026-11-27; plus lab/corpus_extra/w4-exhaust-tw-pcc-tenders.jsonl (705875 tenders). Thresholds: lab/bench.py, top of file.
