# PROVEN: Taiwan: public request for reference information from suppliers (PCC), organisations whose earlier requests became tenders 10% to under 30% of the time

**Idea.** A Taiwanese agency publicly asks suppliers for reference information (specifications, prices) before it tenders; the tender notice with the same case number follows. Slice: organisations by their own past record.
**Rule.** If an agency whose earlier requests became tenders 10% to under 30% of the time publicly asks suppliers for reference information, expect its tender notice with the same case number (same organisation) within 90 days.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** Government e-Procurement System of Taiwan (PCC), daily notice lists, read through the g0v/OpenFun mirror API

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 3033 in the file, 2505 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 21%: 534 of 2505 (95% interval 20% to 23%) |
| Baseline 1: same organisations, random days away from the signal's own window | 95% (organisation level; after the signal: 99%; n=2505) |
| Baseline 2: matched organisations without the signal | 95% (276 control organisations) |
| Same organisations, same length of time just before the signal | 99% |
| Lift over random days | 1.04 (95% interval 1.03 to 1.05) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.05 (95% interval 1.04 to 1.06) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 12 of 901 codes ever seen in a notice |
| Lead time (signal to tender) | median 45.0 days; middle half 28.0 to 65.0; 74% at least 30 days ahead (n=534) |
| Real tenders in scope | 23352; caught 850 (3.6%); missed 22502 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 60 | 2661 | 15% (400) | 2.3% (534 of 23352) | 1.04 |
| balanced | 90 | 2505 | 21% (534) | 3.6% (850 of 23352) | 1.04 |
| wide | 180 | 1995 | 28% (553) | 5.1% (1196 of 23352) | 1.03 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 2505 scoreable signals (need 30)
- PASS **hit rate**: 21%, 95% interval 20% to 23% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 11 of 764 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.04 (95% interval 1.03 to 1.05) over a baseline of 95%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0.5% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 45.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-04-23: before 21% (367 of 1759), after 22% (167 of 746)

## Leakage
- Signals with any linked tender: 764. Tender on or before the signal (and none after): 4. Same procedure as the signal: 0. Share not ahead: 0.5%.
- Hits inside 7 days: 10 (1.9%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 901; already in a notice on or before the signal date: 12; only ever in awards, direct awards or prior notices (no call): 137.

## Out of time
- cut 2026-04-23: before 21% (367 of 1759), after 22% (167 of 746). Holds.

## Organisations
- 59 organisations in the signals, 59 found as buyers in the corpus (59 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-08-18: 台灣中油股份有限公司天然氣事業部北區營業處, 桃園供氣中心轄區等五站保全系統服務 | case number LHF1430011 | it | services (3.13.50.49.5:LHF1430011). [source](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.13.50.49.5&job_number=LHF1430011&date=20250818&filename=PPW-1-70075760)  
  **Predicted** If an agency whose earlier requests became tenders 10% to under 30% of the time publicly asks suppliers for reference information, expect its tender notice with the same case number (same organisation) within 90 days. Window closes 2025-11-16.  
  **Happened** 2025-11-05, 79 days later: 台灣中油股份有限公司天然氣事業部北區營業處, 桃園供氣中心轄區等5站保全系統服務. [pcc:TIQ-11-70874246](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.13.50.49.5&job_number=LHF1430011&date=20251105&filename=TIQ-11-70874246)
- **Saw** 2025-11-11: 內政部建築研究所, 煙毒性試驗設備採樣加熱管線系統 | case number 11515d2001 | construction | goods (3.1.7:11515D2001). [source](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.1.7&job_number=11515d2001&date=20251111&filename=PPW-1-70084618)  
  **Predicted** If an agency whose earlier requests became tenders 10% to under 30% of the time publicly asks suppliers for reference information, expect its tender notice with the same case number (same organisation) within 90 days. Window closes 2026-02-09.  
  **Happened** 2025-11-28, 17 days later: 內政部建築研究所, 煙毒性試驗設備採樣加熱管線系統. [pcc:TIQ-1-70900557](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.1.7&job_number=11515d2001&date=20251128&filename=TIQ-1-70900557)
- **Saw** 2026-01-27: 經濟部標準檢驗局高雄分局, 公務客貨車租賃(含駕駛服務) | case number 115BSMIKB14 | transport | services (3.13.15.5:115BSMIKB14). [source](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.13.15.5&job_number=115BSMIKB14&date=20260127&filename=PPW-1-70091901)  
  **Predicted** If an agency whose earlier requests became tenders 10% to under 30% of the time publicly asks suppliers for reference information, expect its tender notice with the same case number (same organisation) within 90 days. Window closes 2026-04-27.  
  **Happened** 2026-03-13, 45 days later: 經濟部標準檢驗局高雄分局, 115年加油站汽、柴油品質查驗勞務委外壹式. [pcc:ttd-71168456](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.13.15.5&job_number=115BSMIKB14&date=20260313&filename=ttd-71168456)
- **Saw** 2026-02-10: 桃園大眾捷運股份有限公司, 機場捷運線汙水坑水位計建置 | case number 2B15T520005 | transport | goods (3.76.73.72:2B15T520005). [source](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.76.73.72&job_number=2B15T520005&date=20260210&filename=PPW-1-70093360)  
  **Predicted** If an agency whose earlier requests became tenders 10% to under 30% of the time publicly asks suppliers for reference information, expect its tender notice with the same case number (same organisation) within 90 days. Window closes 2026-05-11.  
  **Happened** 2026-04-16, 65 days later: 桃園大眾捷運股份有限公司, 機場捷運線汙水坑水位計採購(含安裝). [pcc:TIQ-1-71003481](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.76.73.72&job_number=2B15T520005&date=20260416&filename=TIQ-1-71003481)
- **Saw** 2026-06-09: 花蓮縣壽豐鄉壽豐國民小學, 文康中心規劃為中區藝文中心設施設備改善工程設計勞務採購 | case number SFOPS11506 | construction | works (3.76.55.97.24:SFOPS11506). [source](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.76.55.97.24&job_number=SFOPS11506&date=20260609&filename=PPW-1-70105419)  
  **Predicted** If an agency whose earlier requests became tenders 10% to under 30% of the time publicly asks suppliers for reference information, expect its tender notice with the same case number (same organisation) within 90 days. Window closes 2026-09-07.  
  **Happened** 2026-07-07, 28 days later: 花蓮縣壽豐鄉壽豐國民小學, 文康中心規劃為中區藝文中心設施設備改善工程委託規劃設計技術服務案. [pcc:TIQ-3-71064778](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.76.55.97.24&job_number=SFOPS11506&date=20260707&filename=TIQ-3-71064778)

Signals with no tender (false alarms): 2025-07-01 台灣電力股份有限公司 (3.13.31:0081140630); 2025-11-19 台灣中油股份有限公司探採研究所 (3.13.50.23:1141118); 2026-04-08 桃園大眾捷運股份有限公司 (3.76.73.72:2A15T410001).
Tenders with no signal (misses): [pcc:TIQ-1-71177724](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.13.31&job_number=0081400091&date=20261127&filename=TIQ-1-71177724) 2026-11-27; [pcc:TIQ-1-71178330](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.13.52&job_number=SL-114-1201-0007&date=20261127&filename=TIQ-1-71178330) 2026-11-27; [pcc:TIQ-1-71178539](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.13.50&job_number=U8F15I009&date=20261127&filename=TIQ-1-71178539) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-01-03 to 2026-11-27; plus lab/corpus_extra/w4-exhaust-tw-pcc-tenders.jsonl (705875 tenders). Thresholds: lab/bench.py, top of file.
