# PROVEN: Taiwan: public request for reference information from suppliers (PCC), medical and lab objects by title words

**Idea.** A Taiwanese agency publicly asks suppliers for reference information (specifications, prices) before it tenders; the tender notice with the same case number follows. Slice: the title has a medical or lab word.
**Rule.** If an agency publicly asks suppliers for reference information on a medical or lab object, expect its tender notice with the same case number (same organisation) within 90 days.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** Government e-Procurement System of Taiwan (PCC), daily notice lists, read through the g0v/OpenFun mirror API

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 5860 in the file, 5294 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 21%: 1099 of 5294 (95% interval 20% to 22%) |
| Baseline 1: same organisations, random days away from the signal's own window | 92% (organisation level; after the signal: 98%; n=5141) |
| Baseline 2: matched organisations without the signal | 96% (793 control organisations) |
| Same organisations, same length of time just before the signal | 98% |
| Lift over random days | 1.07 (95% interval 1.06 to 1.08) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.02 (95% interval 1.02 to 1.03) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 37 of 1616 codes ever seen in a notice |
| Lead time (signal to tender) | median 35.0 days; middle half 21.0 to 53.0; 58% at least 30 days ahead (n=1099) |
| Real tenders in scope | 290621; caught 1755 (0.6%); missed 288866 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 60 | 5475 | 17% (931) | 0.4% (1318 of 290621) | 1.08 |
| balanced | 90 | 5294 | 21% (1099) | 0.6% (1755 of 290621) | 1.07 |
| wide | 180 | 4750 | 24% (1152) | 0.8% (2188 of 290621) | 1.06 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 5294 scoreable signals (need 30)
- PASS **hit rate**: 21%, 95% interval 20% to 22% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 35 of 1394 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.07 (95% interval 1.06 to 1.08) over a baseline of 92%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 1.5% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 35.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-11-11: before 22% (808 of 3708), after 18% (291 of 1586)

## Leakage
- Signals with any linked tender: 1394. Tender on or before the signal (and none after): 21. Same procedure as the signal: 0. Share not ahead: 1.5%.
- Hits inside 7 days: 25 (2.3%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 1616; already in a notice on or before the signal date: 37; only ever in awards, direct awards or prior notices (no call): 222.

## Out of time
- cut 2025-11-11: before 22% (808 of 3708), after 18% (291 of 1586). Holds.

## Organisations
- 345 organisations in the signals, 329 found as buyers in the corpus (328 exact name, 0 by name inside name, 1 by key words, 0 by national id); 16 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-02-20: 衛生福利部食品藥物管理署, 112年度「藥品用10毫升玻璃安瓿採購案」 | case number 112TFDA-DF-058 | medical | goods (A.21.2:112TFDA-DF-058). [source](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=A.21.2&job_number=112TFDA-DF-058&date=20230220&filename=PPW-1-70014147)  
  **Predicted** If an agency publicly asks suppliers for reference information on a medical or lab object, expect its tender notice with the same case number (same organisation) within 90 days. Window closes 2023-05-21.  
  **Happened** 2023-05-03, 72 days later: 衛生福利部食品藥物管理署, 112年度「藥品用10毫升玻璃安瓿採購案」. [pcc:TIQ-1-70239412](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=A.21.2&job_number=112TFDA-DF-058&date=20230503&filename=TIQ-1-70239412)
- **Saw** 2024-01-29: 台灣中油股份有限公司煉製事業部桃園煉油廠, NEO 氧氣分析儀配件 | case number I8J13N007 | lab | goods (3.13.50.48.1:I8J13N007). [source](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.13.50.48.1&job_number=I8J13N007&date=20240129&filename=PPW-1-70034734)  
  **Predicted** If an agency publicly asks suppliers for reference information on a medical or lab object, expect its tender notice with the same case number (same organisation) within 90 days. Window closes 2024-04-28.  
  **Happened** 2024-03-04, 35 days later: 台灣中油股份有限公司煉製事業部桃園煉油廠, NEO氧氣分析儀配件. [pcc:ttd-70530714](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.13.50.48.1&job_number=I8J13N007&date=20240304&filename=ttd-70530714)
- **Saw** 2025-05-20: 臺中榮民總醫院嘉義分院, 114年度醫療影像設備採購案 | case number M114072 | medical | goods (3.32.81.1:M114072). [source](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.32.81.1&job_number=M114072&date=20250520&filename=PPW-1-70067340)  
  **Predicted** If an agency publicly asks suppliers for reference information on a medical or lab object, expect its tender notice with the same case number (same organisation) within 90 days. Window closes 2025-08-18.  
  **Happened** 2025-06-03, 14 days later: 臺中榮民總醫院嘉義分院, 114年度醫療影像設備採購案. [pcc:TIQ-1-70771681](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.32.81.1&job_number=M114072&date=20250603&filename=TIQ-1-70771681)
- **Saw** 2025-12-15: 臺北大眾捷運股份有限公司, 捷運服務人員尿液檢驗工作 | case number B15A00206 | lab | services (3.79.62:B15A00206). [source](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.79.62&job_number=B15A00206&date=20251215&filename=PPW-1-70087778)  
  **Predicted** If an agency publicly asks suppliers for reference information on a medical or lab object, expect its tender notice with the same case number (same organisation) within 90 days. Window closes 2026-03-15.  
  **Happened** 2026-02-06, 53 days later: 臺北大眾捷運股份有限公司, 捷運服務人員尿液檢驗工作. [pcc:TIQ-11-70959097](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.79.62&job_number=B15A00206&date=20260206&filename=TIQ-11-70959097)
- **Saw** 2026-07-31: 衛生福利部臺中醫院, 本院(含護理之家)一般性事業廢棄物委託代清除處理採購案 | case number TH115120 | medical | services (A.21.100.36:TH115120). [source](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=A.21.100.36&job_number=TH115120&date=20260731&filename=PPW-1-70110959)  
  **Predicted** If an agency publicly asks suppliers for reference information on a medical or lab object, expect its tender notice with the same case number (same organisation) within 90 days. Window closes 2026-10-29.  
  **Happened** 2026-08-21, 21 days later: 衛生福利部臺中醫院, 本院(含護理之家)一般性事業廢棄物委託代清除處理採購案. [pcc:TIQ-1-71097536](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=A.21.100.36&job_number=TH115120&date=20260821&filename=TIQ-1-71097536)

Signals with no tender (false alarms): 2023-01-03 臺北榮民總醫院 (3.32.80:111003Q); 2024-07-24 國防部空軍司令部 (3.5.49:EM113075); 2025-10-17 國防部軍備局生產製造中心 (3.5.10.100:114-696).
Tenders with no signal (misses): [pcc:TIQ-1-71177724](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.13.31&job_number=0081400091&date=20261127&filename=TIQ-1-71177724) 2026-11-27; [pcc:TIQ-1-71178152](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.5.10.100&job_number=JK15037P034&date=20261127&filename=TIQ-1-71178152) 2026-11-27; [pcc:TIQ-1-71178073](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.92.54&job_number=1150528-C-03-01&date=20261127&filename=TIQ-1-71178073) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-01-03 to 2026-11-27; plus lab/corpus_extra/w4-exhaust-tw-pcc-tenders.jsonl (705875 tenders). Thresholds: lab/bench.py, top of file.
