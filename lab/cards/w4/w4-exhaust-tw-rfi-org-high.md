# PROVEN: Taiwan: public request for reference information from suppliers (PCC), organisations whose earlier requests became tenders 30% or more of the time

**Idea.** A Taiwanese agency publicly asks suppliers for reference information (specifications, prices) before it tenders; the tender notice with the same case number follows. Slice: organisations by their own past record.
**Rule.** If an agency whose earlier requests became tenders 30% or more of the time publicly asks suppliers for reference information, expect its tender notice with the same case number (same organisation) within 90 days.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** Government e-Procurement System of Taiwan (PCC), daily notice lists, read through the g0v/OpenFun mirror API

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 6308 in the file, 5033 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 55%: 2766 of 5033 (95% interval 54% to 56%) |
| Baseline 1: same organisations, random days away from the signal's own window | 98% (organisation level; after the signal: 100%; n=5033) |
| Baseline 2: matched organisations without the signal | 98% (537 control organisations) |
| Same organisations, same length of time just before the signal | 99% |
| Lift over random days | 1.02 (95% interval 1.01 to 1.02) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.02 (95% interval 1.02 to 1.03) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 69 of 4040 codes ever seen in a notice |
| Lead time (signal to tender) | median 38.0 days; middle half 22.0 to 56.8; 62% at least 30 days ahead (n=2766) |
| Real tenders in scope | 38870; caught 4694 (12%); missed 34176 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 60 | 5417 | 43% (2340) | 8.8% (3429 of 38870) | 1.02 |
| balanced | 90 | 5033 | 55% (2766) | 12% (4694 of 38870) | 1.02 |
| wide | 180 | 3965 | 66% (2604) | 15% (5812 of 38870) | 1.01 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 5033 scoreable signals (need 30)
- PASS **hit rate**: 55%, 95% interval 54% to 56% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 66 of 3756 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.02 (95% interval 1.01 to 1.02) over a baseline of 98%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0.8% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 38.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-04-24: before 56% (1981 of 3530), after 52% (785 of 1503)

## Leakage
- Signals with any linked tender: 3756. Tender on or before the signal (and none after): 29. Same procedure as the signal: 0. Share not ahead: 0.8%.
- Hits inside 7 days: 151 (5.5%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 4040; already in a notice on or before the signal date: 69; only ever in awards, direct awards or prior notices (no call): 284.

## Out of time
- cut 2026-04-24: before 56% (1981 of 3530), after 52% (785 of 1503). Holds.

## Organisations
- 145 organisations in the signals, 145 found as buyers in the corpus (145 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-07-07: 內政部國土測繪中心, 114年度圖冊燻蒸作業採購案 | case number NLSC-114-80 | other | goods (3.1.100.1:NLSC-114-80). [source](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.1.100.1&job_number=NLSC-114-80&date=20250707&filename=PPW-1-70071684)  
  **Predicted** If an agency whose earlier requests became tenders 30% or more of the time publicly asks suppliers for reference information, expect its tender notice with the same case number (same organisation) within 90 days. Window closes 2025-10-05.  
  **Happened** 2025-07-17, 10 days later: 內政部國土測繪中心, 114年度圖冊燻蒸作業採購案. [pcc:ttd-70954247](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.1.100.1&job_number=NLSC-114-80&date=20250717&filename=ttd-70954247)
- **Saw** 2025-10-09: 國立臺灣體育運動大學, 即時定量核酸反應儀 | case number 114Y1001 | other | goods (3.92.54:114Y1001). [source](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.92.54&job_number=114Y1001&date=20251009&filename=PPW-1-70081368)  
  **Predicted** If an agency whose earlier requests became tenders 30% or more of the time publicly asks suppliers for reference information, expect its tender notice with the same case number (same organisation) within 90 days. Window closes 2026-01-07.  
  **Happened** 2025-10-31, 22 days later: 國立臺灣體育運動大學, 即時定量核酸反應儀. [pcc:TIQ-11-70873414](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.92.54&job_number=114Y1001&date=20251031&filename=TIQ-11-70873414)
- **Saw** 2026-03-23: 衛生福利部彰化醫院, 磁振造影線圈開口合約採購案 | case number CHH115056 | medical | goods (A.21.100.37:CHH115056). [source](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=A.21.100.37&job_number=CHH115056&date=20260323&filename=PPW-1-70096715)  
  **Predicted** If an agency whose earlier requests became tenders 30% or more of the time publicly asks suppliers for reference information, expect its tender notice with the same case number (same organisation) within 90 days. Window closes 2026-06-21.  
  **Happened** 2026-04-30, 38 days later: 衛生福利部彰化醫院, 磁振造影線圈開口合約採購案. [pcc:TIQ-1-71013594](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=A.21.100.37&job_number=CHH115056&date=20260430&filename=TIQ-1-71013594)
- **Saw** 2026-06-22: 台灣中油股份有限公司煉製事業部桃園煉油廠, Kennametal Stellite注射器 | case number I8I15V020 | energy | goods (3.13.50.48.1:I8I15V020). [source](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.13.50.48.1&job_number=I8I15V020&date=20260622&filename=PPW-1-70106642)  
  **Predicted** If an agency whose earlier requests became tenders 30% or more of the time publicly asks suppliers for reference information, expect its tender notice with the same case number (same organisation) within 90 days. Window closes 2026-09-20.  
  **Happened** 2026-09-02, 72 days later: 台灣中油股份有限公司煉製事業部桃園煉油廠, Kennametal Stellite注射器. [pcc:TIQ-3-71105208](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.13.50.48.1&job_number=I8I15V020&date=20260902&filename=TIQ-3-71105208)
- **Saw** 2026-08-27: 台灣中油股份有限公司煉製事業部桃園煉油廠, WORTHINGTON壓縮機專用配件 | case number I8I15R068 | energy | goods (3.13.50.48.1:I8I15R068). [source](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.13.50.48.1&job_number=I8I15R068&date=20260827&filename=PPW-1-70114160)  
  **Predicted** If an agency whose earlier requests became tenders 30% or more of the time publicly asks suppliers for reference information, expect its tender notice with the same case number (same organisation) within 90 days. Window closes 2026-11-25.  
  **Happened** 2026-10-22, 56 days later: 台灣中油股份有限公司煉製事業部桃園煉油廠, WORTHINGTON壓縮機專用配件. [pcc:TIQ-3-71142273](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.13.50.48.1&job_number=I8I15R068&date=20261022&filename=TIQ-3-71142273)

Signals with no tender (false alarms): 2025-07-01 台灣中油股份有限公司煉製事業部桃園煉油廠 (3.13.50.48.1:MGD1470001); 2025-11-21 彰化縣消防局 (3.76.47.20:115-D001); 2026-04-20 台灣中油股份有限公司油品行銷事業部台中營業處 (3.13.50.41.4:D41152002).
Tenders with no signal (misses): [pcc:TIQ-1-71176187](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=A.19.6&job_number=TT114A02&date=20261127&filename=TIQ-1-71176187) 2026-11-27; [pcc:TIQ-1-71178073](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.92.54&job_number=1150528-C-03-01&date=20261127&filename=TIQ-1-71178073) 2026-11-27; [pcc:TIQ-1-71177533](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.32.80&job_number=115A2D53P&date=20261127&filename=TIQ-1-71177533) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-01-03 to 2026-11-27; plus lab/corpus_extra/w4-exhaust-tw-pcc-tenders.jsonl (705875 tenders). Thresholds: lab/bench.py, top of file.
