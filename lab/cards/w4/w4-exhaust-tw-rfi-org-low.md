# PARTIAL: Taiwan: public request for reference information from suppliers (PCC), organisations whose earlier requests became tenders under 10% of the time

**Idea.** A Taiwanese agency publicly asks suppliers for reference information (specifications, prices) before it tenders; the tender notice with the same case number follows. Slice: organisations by their own past record.
**Rule.** If an agency whose earlier requests became tenders under 10% of the time publicly asks suppliers for reference information, expect its tender notice with the same case number (same organisation) within 90 days.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** Government e-Procurement System of Taiwan (PCC), daily notice lists, read through the g0v/OpenFun mirror API

**Verdict: PARTIAL.** fails: hit rate (2.8%, 95% interval 2.6% to 3.0% (lower end must reach 10%))

| | |
|---|---|
| Signals | 24433 in the file, 20163 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 2.8%: 562 of 20163 (95% interval 2.6% to 3.0%) |
| Baseline 1: same organisations, random days away from the signal's own window | 97% (organisation level; after the signal: 98%; n=19259) |
| Baseline 2: matched organisations without the signal | 98% (532 control organisations) |
| Same organisations, same length of time just before the signal | 98% |
| Lift over random days | 1.01 (95% interval 1.01 to 1.02) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.00 (95% interval 1.00 to 1.01) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 72 of 2057 codes ever seen in a notice |
| Lead time (signal to tender) | median 31.0 days; middle half 18.0 to 50.0; 52% at least 30 days ahead (n=562) |
| Real tenders in scope | 46233; caught 1146 (2.5%); missed 45087 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 60 | 21514 | 2.4% (517) | 1.9% (894 of 46233) | 1.01 |
| balanced | 90 | 20163 | 2.8% (562) | 2.5% (1146 of 46233) | 1.01 |
| wide | 180 | 15401 | 3.1% (473) | 3.0% (1403 of 46233) | 1.01 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 20163 scoreable signals (need 30)
- FAIL **hit rate**: 2.8%, 95% interval 2.6% to 3.0% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 69 of 807 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.01 (95% interval 1.01 to 1.02) over a baseline of 97%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 4.6% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 31.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-05-07: before 2.6% (370 of 14136), after 3.2% (192 of 6027)

## Leakage
- Signals with any linked tender: 807. Tender on or before the signal (and none after): 37. Same procedure as the signal: 0. Share not ahead: 4.6%.
- Hits inside 7 days: 32 (5.7%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 2057; already in a notice on or before the signal date: 72; only ever in awards, direct awards or prior notices (no call): 1250.

## Out of time
- cut 2026-05-07: before 2.6% (370 of 14136), after 3.2% (192 of 6027). Holds.

## Organisations
- 171 organisations in the signals, 147 found as buyers in the corpus (146 exact name, 0 by name inside name, 1 by key words, 0 by national id); 24 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-08-26: 基隆市信義區中興國民小學, 活動中心老舊廁所整修工程設計監造 | case number JSES114C0025 | construction | services (3.76.57.97.8:JSES114C0025). [source](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.76.57.97.8&job_number=JSES114C0025&date=20250826&filename=PPW-1-70076593)  
  **Predicted** If an agency whose earlier requests became tenders under 10% of the time publicly asks suppliers for reference information, expect its tender notice with the same case number (same organisation) within 90 days. Window closes 2025-11-24.  
  **Happened** 2025-09-04, 9 days later: 基隆市信義區中興國民小學, 活動中心老舊廁所(後側女廁)整修工程-委託規劃、設計及監造勞務採購案. [pcc:ttd-70991229](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.76.57.97.8&job_number=JSES114C0025&date=20250904&filename=ttd-70991229)
- **Saw** 2025-10-08: 國防部海軍司令部, 115年度東海營區高低壓設備檢驗 | case number 115-5160002699530530 | lab | services (3.5.48:115-5160002699530530). [source](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.5.48&job_number=115-5160002699530530&date=20251008&filename=PPW-1-70081134)  
  **Predicted** If an agency whose earlier requests became tenders under 10% of the time publicly asks suppliers for reference information, expect its tender notice with the same case number (same organisation) within 90 days. Window closes 2026-01-06.  
  **Happened** 2025-11-27, 50 days later: 國防部海軍司令部, 115年度東海營區高低壓設備檢驗. [pcc:TIQ-11-70900148](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.5.48&job_number=115-5160002699530530&date=20251127&filename=TIQ-11-70900148)
- **Saw** 2026-01-20: 國立東華大學附設實驗國民小學, 校區教學大樓屋頂防水工程委託規劃設計暨監造技術服務案 | case number 115-C3 | construction | services (3.9.38.1:115-C3). [source](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.9.38.1&job_number=115-C3&date=20260120&filename=PPW-1-70091085)  
  **Predicted** If an agency whose earlier requests became tenders under 10% of the time publicly asks suppliers for reference information, expect its tender notice with the same case number (same organisation) within 90 days. Window closes 2026-04-20.  
  **Happened** 2026-03-27, 66 days later: 國立東華大學附設實驗國民小學, 校舍屋頂防水工程委託設計監造技術服務採購案. [pcc:TIQ-11-70989402](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.9.38.1&job_number=115-C3&date=20260327&filename=TIQ-11-70989402)
- **Saw** 2026-03-10: 國防部軍醫局, 冷卻水塔設備汰換採購 | case number NM15016P016 | other | goods (3.5.11:NM15016P016). [source](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.5.11&job_number=NM15016P016&date=20260310&filename=PPW-1-70095228)  
  **Predicted** If an agency whose earlier requests became tenders under 10% of the time publicly asks suppliers for reference information, expect its tender notice with the same case number (same organisation) within 90 days. Window closes 2026-06-08.  
  **Happened** 2026-04-10, 31 days later: 國防部軍醫局, 冷卻水塔設備汰換採購. [pcc:TIQ-1-70998909](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.5.11&job_number=NM15016P016&date=20260410&filename=TIQ-1-70998909)
- **Saw** 2026-03-13: 國防部海軍司令部, 港灣岸勤及能源管理等設施維護 | case number 115PD51607440922130 | transport | services (3.5.48:115PD51607440922130). [source](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.5.48&job_number=115PD51607440922130&date=20260313&filename=PPW-1-70095785)  
  **Predicted** If an agency whose earlier requests became tenders under 10% of the time publicly asks suppliers for reference information, expect its tender notice with the same case number (same organisation) within 90 days. Window closes 2026-06-11.  
  **Happened** 2026-03-31, 18 days later: 國防部海軍司令部, 港灣岸勤及能源管理等設施維護. [pcc:TIQ-1-70991369](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.5.48&job_number=115PD51607440922130&date=20260331&filename=TIQ-1-70991369)

Signals with no tender (false alarms): 2025-07-01 國家原子能科技研究院 (02717206:202506300823); 2025-11-21 國防部軍備局生產製造中心 (3.5.10.100:115AO202XXXXXX007200); 2026-04-23 國防部空軍司令部 (3.5.49:20260422).
Tenders with no signal (misses): [pcc:TIQ-1-71178152](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.5.10.100&job_number=JK15037P034&date=20261127&filename=TIQ-1-71178152) 2026-11-27; [pcc:TIQ-1-71177773](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.5.47&job_number=115FB33307311900310&date=20261127&filename=TIQ-1-71177773) 2026-11-27; [pcc:TIQ-1-71177636](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.5.48&job_number=116PD51600100200131&date=20261127&filename=TIQ-1-71177636) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-01-03 to 2026-11-27; plus lab/corpus_extra/w4-exhaust-tw-pcc-tenders.jsonl (705875 tenders). Thresholds: lab/bench.py, top of file.
