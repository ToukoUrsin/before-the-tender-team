# PARTIAL: Taiwan: public review of tender documents (PCC), medical and lab buyers or objects

**Idea.** A Taiwanese hospital, health agency, university or research institute posts its draft tender documents for public review, or any agency does so for a medical or lab object; the tender notice with the same case number follows.
**Rule.** If a medical, health, university or research buyer (or any agency buying a medical or lab object) posts its tender documents for public review, expect its tender notice with the same case number (same organisation) within 90 days of the review notice.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** Government e-Procurement System of Taiwan (PCC), daily notice lists, read through the g0v/OpenFun mirror API

**Verdict: PARTIAL.** fails: lead time (median 16.0 days (need 30))

| | |
|---|---|
| Signals | 818 in the file, 628 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 84%: 528 of 628 (95% interval 81% to 87%) |
| Baseline 1: same organisations, random days away from the signal's own window | 95% (organisation level; after the signal: 99%; n=622) |
| Baseline 2: matched organisations without the signal | 96% (552 control organisations) |
| Same organisations, same length of time just before the signal | 98% |
| Lift over random days | 1.05 (95% interval 1.03 to 1.07) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.03 (95% interval 1.01 to 1.05) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 2 of 696 codes ever seen in a notice |
| Lead time (signal to tender) | median 16.0 days; middle half 12.0 to 27.0; 21% at least 30 days ahead (n=528) |
| Real tenders in scope | 205482; caught 1158 (0.6%); missed 204324 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 745 | 68% (506) | 0.3% (593 of 205482) | 1.06 |
| balanced | 90 | 628 | 84% (528) | 0.6% (1158 of 205482) | 1.05 |
| wide | 180 | 518 | 88% (458) | 0.6% (1293 of 205482) | 1.04 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 628 scoreable signals (need 30)
- PASS **hit rate**: 84%, 95% interval 81% to 87% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 688 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.05 (95% interval 1.03 to 1.07) over a baseline of 95%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 16.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-01-23: before 85% (374 of 440), after 82% (154 of 188)

## Leakage
- Signals with any linked tender: 688. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (0.2%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 696; already in a notice on or before the signal date: 2; only ever in awards, direct awards or prior notices (no call): 8.

## Out of time
- cut 2026-01-23: before 85% (374 of 440), after 82% (154 of 188). Holds.

## Organisations
- 195 organisations in the signals, 192 found as buyers in the corpus (192 exact name, 0 by name inside name, 0 by key words, 0 by national id); 3 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-05-21: 國家環境研究院, 頂空氣相層析質譜儀一套 | case number 113FC018 | lab | goods | budget TWD 4,739,000 (A.23.5:113FC018). [source](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=A.23.5&job_number=113FC018&date=20240521&filename=DTG-1-70007403)  
  **Predicted** If a medical, health, university or research buyer (or any agency buying a medical or lab object) posts its tender documents for public review, expect its tender notice with the same case number (same organisation) within 90 days of the review notice. Window closes 2024-08-19.  
  **Happened** 2024-05-31, 10 days later: 國家環境研究院, 頂空氣相層析質譜儀一套. [pcc:TIQ-1-70506948](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=A.23.5&job_number=113FC018&date=20240531&filename=TIQ-1-70506948)
- **Saw** 2024-09-05: 國立嘉義大學, 蘭潭校區學生宿舍五、六舍耐震補強工程 | case number 113Q0701-1 | construction | works | budget TWD 90,585,418 (3.10.35:113Q0701-1). [source](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.10.35&job_number=113Q0701-1&date=20240905&filename=DTG-1-70008237)  
  **Predicted** If a medical, health, university or research buyer (or any agency buying a medical or lab object) posts its tender documents for public review, expect its tender notice with the same case number (same organisation) within 90 days of the review notice. Window closes 2024-12-04.  
  **Happened** 2024-10-18, 43 days later: 國立嘉義大學, 蘭潭校區學生宿舍五、六舍耐震補強工程. [pcc:TIQ-1-70596102](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.10.35&job_number=113Q0701-1&date=20241018&filename=TIQ-1-70596102)
- **Saw** 2025-07-25: 高雄榮民總醫院臺南分院, 114年第七區照顧服務員勞務承攬案 | case number 114SNU029 | medical | services | budget TWD 792,727,650 (3.32.82.2:114SNU029). [source](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.32.82.2&job_number=114SNU029&date=20250725&filename=DTG-1-70010774)  
  **Predicted** If a medical, health, university or research buyer (or any agency buying a medical or lab object) posts its tender documents for public review, expect its tender notice with the same case number (same organisation) within 90 days of the review notice. Window closes 2025-10-23.  
  **Happened** 2025-08-06, 12 days later: 高雄榮民總醫院臺南分院, 114年第七區照顧服務員勞務承攬案. [pcc:TIQ-3-70815006](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.32.82.2&job_number=114SNU029&date=20250806&filename=TIQ-3-70815006)
- **Saw** 2025-09-23: 衛生福利部花蓮醫院, 慈愛(慢性病)大樓及美人館宿舍耐震補強工程 | case number 1140910EP | construction | works (A.21.100.47:1140910EP). [source](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=A.21.100.47&job_number=1140910EP&date=20250923&filename=DTG-1-70011309)  
  **Predicted** If a medical, health, university or research buyer (or any agency buying a medical or lab object) posts its tender documents for public review, expect its tender notice with the same case number (same organisation) within 90 days of the review notice. Window closes 2025-12-22.  
  **Happened** 2025-10-09, 16 days later: 衛生福利部花蓮醫院, 慈愛(慢性病)大樓及美人館宿舍耐震補強工程. [pcc:TIQ-1-70856590](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=A.21.100.47&job_number=1140910EP&date=20251009&filename=TIQ-1-70856590)
- **Saw** 2026-07-22: 苗栗縣政府, 苗栗縣銅鑼鄉衛生所中平衛生室新建工程 | case number 115175 | construction | works | budget TWD 56,317,397 (3.76.45:115175). [source](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.76.45&job_number=115175&date=20260722&filename=DTG-1-70014450)  
  **Predicted** If a medical, health, university or research buyer (or any agency buying a medical or lab object) posts its tender documents for public review, expect its tender notice with the same case number (same organisation) within 90 days of the review notice. Window closes 2026-10-20.  
  **Happened** 2026-08-18, 27 days later: 苗栗縣政府, 苗栗縣銅鑼鄉衛生所中平衛生室新建工程. [pcc:TIQ-1-71095111](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.76.45&job_number=115175&date=20260818&filename=TIQ-1-71095111)

Signals with no tender (false alarms): 2023-01-03 衛生福利部豐原醫院 (A.21.100.35:FYH1122201); 2024-09-09 新北市政府新建工程處 (3.82.11.4:1130902); 2026-01-30 臺北市立聯合醫院 (3.79.14.14:1150603C0068).
Tenders with no signal (misses): [pcc:TIQ-1-71177724](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.13.31&job_number=0081400091&date=20261127&filename=TIQ-1-71177724) 2026-11-27; [pcc:TIQ-1-71178330](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.13.52&job_number=SL-114-1201-0007&date=20261127&filename=TIQ-1-71178330) 2026-11-27; [pcc:TIQ-7-71178766](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.9.26.3&job_number=S115-K25&date=20261127&filename=TIQ-7-71178766) 2026-11-27.

## Earlier claim
- {"where": "signals/proof/east-asia-prespec.md; card tw-public-review-of-tender-documents", "n_signals": 98, "hit_rate": 0.91, "median_lead_days": 18, "baseline": null, "verdict": "PROVEN", "text": "89 of 98 medical/lab public reviews followed by the tender with the same case number, median 18 days (IQR 12 to 33); all buyers: 130 of 152 (86%), median 20 days"}

Corpus: 4,720,359 notices (2,120,847 calls), 2023-01-03 to 2026-11-27; plus lab/corpus_extra/w4-exhaust-tw-pcc-tenders.jsonl (705875 tenders). Thresholds: lab/bench.py, top of file.
