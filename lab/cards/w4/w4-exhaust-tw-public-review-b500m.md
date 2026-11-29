# PARTIAL: Taiwan: public review of tender documents (PCC), budget of TWD 500 million or more

**Idea.** A Taiwanese agency posts its draft tender documents for public review; the tender notice with the same case number follows. Slice: stated budget of TWD 500 million or more.
**Rule.** If an agency posts its tender documents for public review with a budget of TWD 500 million or more, expect its tender notice with the same case number (same organisation) within 90 days of the review notice.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** Government e-Procurement System of Taiwan (PCC), daily notice lists, read through the g0v/OpenFun mirror API

**Verdict: PARTIAL.** fails: lead time (median 29.0 days (need 30))

| | |
|---|---|
| Signals | 769 in the file, 715 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 67%: 478 of 715 (95% interval 63% to 70%) |
| Baseline 1: same organisations, random days away from the signal's own window | 92% (organisation level; after the signal: 99%; n=705) |
| Baseline 2: matched organisations without the signal | 92% (556 control organisations) |
| Same organisations, same length of time just before the signal | 98% |
| Lift over random days | 1.07 (95% interval 1.05 to 1.09) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.07 (95% interval 1.05 to 1.09) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 12 of 589 codes ever seen in a notice |
| Lead time (signal to tender) | median 29.0 days; middle half 18.0 to 46.8; 48% at least 30 days ahead (n=478) |
| Real tenders in scope | 233456; caught 784 (0.3%); missed 232672 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 769 | 36% (280) | 0.1% (282 of 233456) | 1.08 |
| balanced | 90 | 715 | 67% (478) | 0.3% (784 of 233456) | 1.07 |
| wide | 180 | 647 | 73% (475) | 0.4% (1014 of 233456) | 1.06 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 715 scoreable signals (need 30)
- PASS **hit rate**: 67%, 95% interval 63% to 70% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 577 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.07 (95% interval 1.05 to 1.09) over a baseline of 92%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 29.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-09-23: before 67% (333 of 500), after 67% (145 of 215)

## Leakage
- Signals with any linked tender: 577. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 589; already in a notice on or before the signal date: 12; only ever in awards, direct awards or prior notices (no call): 12.

## Out of time
- cut 2025-09-23: before 67% (333 of 500), after 67% (145 of 215). Holds.

## Organisations
- 190 organisations in the signals, 186 found as buyers in the corpus (186 exact name, 0 by name inside name, 0 by key words, 0 by national id); 4 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-10-18: 宜蘭縣政府, 宜蘭地區水資源回收中心第二期工程 | case number WRCO112054 | construction | works | budget TWD 728,322,631 (3.76.42:WRCO112054). [source](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.76.42&job_number=WRCO112054&date=20231018&filename=DTG-1-70005521)  
  **Predicted** If an agency posts its tender documents for public review with a budget of TWD 500 million or more, expect its tender notice with the same case number (same organisation) within 90 days of the review notice. Window closes 2024-01-16.  
  **Happened** 2023-11-16, 29 days later: 宜蘭縣政府, 宜蘭地區水資源回收中心第二期工程. [pcc:TIQ-1-70364281](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.76.42&job_number=WRCO112054&date=20231116&filename=TIQ-1-70364281)
- **Saw** 2025-06-13: 桃園市政府工務局, 桃園市大園區航科國民小學新建校舍工程(第一期) | case number 1140324-A1 | construction | works | budget TWD 734,622,400 (3.80.11:1140324-A1). [source](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.80.11&job_number=1140324-A1&date=20250613&filename=DTG-1-70010383)  
  **Predicted** If an agency posts its tender documents for public review with a budget of TWD 500 million or more, expect its tender notice with the same case number (same organisation) within 90 days of the review notice. Window closes 2025-09-11.  
  **Happened** 2025-07-29, 46 days later: 桃園市政府工務局, 桃園市大園區航科國民小學新建校舍工程(第一期). [pcc:TIQ-1-70809639](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.80.11&job_number=1140324-A1&date=20250729&filename=TIQ-1-70809639)
- **Saw** 2025-07-30: 國營臺灣鐵路股份有限公司, EMU500型ATP系統設備更新案 | case number 114LC0062Q | it | goods | budget TWD 1,365,000,000 (A.15.24:114LC0062Q). [source](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=A.15.24&job_number=114LC0062Q&date=20250730&filename=DTG-1-70010809)  
  **Predicted** If an agency posts its tender documents for public review with a budget of TWD 500 million or more, expect its tender notice with the same case number (same organisation) within 90 days of the review notice. Window closes 2025-10-28.  
  **Happened** 2025-10-01, 63 days later: 國營臺灣鐵路股份有限公司, EMU500型ATP系統設備更新案. [pcc:TIQ-1-70850868](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=A.15.24&job_number=114LC0062Q&date=20251001&filename=TIQ-1-70850868)
- **Saw** 2025-12-15: 臺灣銀行股份有限公司, 冷氣機 | case number LP5-114068 | other | goods | budget TWD 3,000,000,000 (A.7.31.1:LP5-114068). [source](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=A.7.31.1&job_number=LP5-114068&date=20251215&filename=DTG-1-70012070)  
  **Predicted** If an agency posts its tender documents for public review with a budget of TWD 500 million or more, expect its tender notice with the same case number (same organisation) within 90 days of the review notice. Window closes 2026-03-15.  
  **Happened** 2026-01-02, 18 days later: 臺灣銀行股份有限公司, 冷氣機. [pcc:TIQ-1-70933981](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=A.7.31.1&job_number=LP5-114068&date=20260102&filename=TIQ-1-70933981)
- **Saw** 2026-04-17: 交通部公路局南區養護工程分局, 台9線440K+320~445K+068(雙流~丹路)拓寬改善工程(Provincial Line 9 440K+320~445K+068 (Shuangliu~Dan Road) widening and improvement project) | case number 1155010728 | construction | works | budget TWD 4,227,217,856 (A.15.3.3:1155010728). [source](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=A.15.3.3&job_number=1155010728&date=20260417&filename=DTG-1-70013069)  
  **Predicted** If an agency posts its tender documents for public review with a budget of TWD 500 million or more, expect its tender notice with the same case number (same organisation) within 90 days of the review notice. Window closes 2026-07-16.  
  **Happened** 2026-04-29, 12 days later: 交通部公路局南區養護工程分局, 台9線440K+320~445K+068(雙流~丹路)拓寬改善工程. [pcc:TIQ-1-71011822](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=A.15.3.3&job_number=1155010728&date=20260429&filename=TIQ-1-71011822)

Signals with no tender (false alarms): 2023-01-03 衛生福利部豐原醫院 (A.21.100.35:FYH1122201); 2024-06-18 台灣自來水股份有限公司北區工程處 (3.13.52.21:TWC-113-0201-01); 2025-08-04 臺北自來水事業處 (3.79.27:1140802C0102).
Tenders with no signal (misses): [pcc:TIQ-1-71177724](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.13.31&job_number=0081400091&date=20261127&filename=TIQ-1-71177724) 2026-11-27; [pcc:TIQ-1-71176187](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=A.19.6&job_number=TT114A02&date=20261127&filename=TIQ-1-71176187) 2026-11-27; [pcc:TIQ-1-71178132](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.76.58&job_number=115A038&date=20261127&filename=TIQ-1-71178132) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-01-03 to 2026-11-27; plus lab/corpus_extra/w4-exhaust-tw-pcc-tenders.jsonl (705875 tenders). Thresholds: lab/bench.py, top of file.
