# PARTIAL: Taiwan: public review of tender documents (PCC), medical and lab keywords

**Idea.** A Taiwanese agency posts its draft tender documents for public review; the tender notice with the same case number follows.
**Rule.** If an agency posts tender documents for public review, expect its tender notice with the same case number within 90 days of the first review day.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** Government e-Procurement System (PCC), public review of tender documents

**Verdict: PARTIAL.** fails: complete tender list (only matched tenders exist for this source: no baseline); fails: lead time (median 17.5 days (need 30))

| | |
|---|---|
| Signals | 168 in the file, 125 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 82%: 102 of 125 (95% interval 74% to 87%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | n/a (0 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | n/a |
| Placebo: the code in a notice on or before the signal date | 12 of 140 codes ever seen in a notice |
| Lead time (signal to tender) | median 17.5 days; middle half 12.0 to 34.8; 31% at least 30 days ahead (n=102) |
| Real tenders in scope | 313; caught 222 (71%); missed 91 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 153 | 58% (88) | 31% (98 of 313) | n/a |
| balanced | 90 | 125 | 82% (102) | 71% (222 of 313) | n/a |
| wide | 180 | 96 | 94% (90) | 79% (247 of 313) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- FAIL **complete tender list**: only matched tenders exist for this source: no baseline
- PASS **enough signals**: 125 scoreable signals (need 30)
- PASS **hit rate**: 82%, 95% interval 74% to 87% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 12 of 140 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 17.5 days (need 30)
- PASS **holds after the cut date**: cut 2026-03-18: before 86% (75 of 87), after 71% (27 of 38)

## Leakage
- Signals with any linked tender: 140. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 2 (2.0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 140; already in a notice on or before the signal date: 12; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2026-03-18: before 86% (75 of 87), after 71% (27 of 38). Holds.

## Organisations
- 72 organisations in the signals, 62 found as buyers in the corpus (61 exact name, 0 by name inside name, 1 by key words, 0 by national id); 10 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-07-19: 衛生福利部豐原醫院, 檢驗試劑(含系統整合)採購案 | review period 112/07/19 ─ 112/07/24 (FYH1124002). [source](https://web.pcc.gov.tw/prkms/urlSelector/common/tpRead?pk=NzAwMDQ3NjU=)  
  **Predicted** If an agency posts tender documents for public review, expect its tender notice with the same case number within 90 days of the first review day. Window closes 2023-10-17.  
  **Happened** 2023-09-12, 55 days later: 衛生福利部豐原醫院, 檢驗試劑(含系統整合)採購案. [PCC-NzAzNDEzODU=](https://web.pcc.gov.tw/prkms/urlSelector/common/tpam?pk=NzAzNDEzODU=)
- **Saw** 2023-08-22: 臺北榮民總醫院, 核醫部「奇異(GE)貴重醫療儀器設備6台保養維護案」 | review period 112/08/22 ─ 112/08/28 (11224125). [source](https://web.pcc.gov.tw/prkms/urlSelector/common/tpRead?pk=NzAwMDUwMDU=)  
  **Predicted** If an agency posts tender documents for public review, expect its tender notice with the same case number within 90 days of the first review day. Window closes 2023-11-20.  
  **Happened** 2023-09-25, 34 days later: 臺北榮民總醫院, 核醫部「奇異(GE)貴重醫療儀器設備6台保養維護案」. [PCC-NzAzNjQ1MTk=](https://web.pcc.gov.tw/prkms/urlSelector/common/tpam?pk=NzAzNjQ1MTk=)
- **Saw** 2025-03-13: 國家環境研究院, 閉路式溫室氣體通量監測儀器 | review period 114/03/13 ─ 114/03/17 (114FC014). [source](https://web.pcc.gov.tw/prkms/urlSelector/common/tpRead?pk=NzAwMDk3MzM=)  
  **Predicted** If an agency posts tender documents for public review, expect its tender notice with the same case number within 90 days of the first review day. Window closes 2025-06-11.  
  **Happened** 2025-03-25, 12 days later: 國家環境研究院, 閉路式溫室氣體通量監測儀器. [PCC-NzA4NTE1NjE=](https://web.pcc.gov.tw/prkms/urlSelector/common/tpam?pk=NzA4NTE1NjE=)
- **Saw** 2025-05-23: 臺北榮民總醫院, 手術包五年單價開口契約 | review period 114/05/23 ─ 114/05/29 (M11416H). [source](https://web.pcc.gov.tw/prkms/urlSelector/common/tpRead?pk=NzAwMTAyNjY=)  
  **Predicted** If an agency posts tender documents for public review, expect its tender notice with the same case number within 90 days of the first review day. Window closes 2025-08-21.  
  **Happened** 2025-06-09, 17 days later: 臺北榮民總醫院, 手術包五年單價開口契約. [PCC-NzA5MTEzNzY=](https://web.pcc.gov.tw/prkms/urlSelector/common/tpam?pk=NzA5MTEzNzY=)
- **Saw** 2026-07-20: 國立臺灣大學醫學院附設醫院新竹臺大分院, 115年新竹臺大全院區骨科部暨外科部Ziehm移動式X光機維護保養合約2年期 | review period 115/07/20 ─ 115/07/24 (FQ2509091). [source](https://web.pcc.gov.tw/prkms/urlSelector/common/tpRead?pk=NzAwMTQyMTc=)  
  **Predicted** If an agency posts tender documents for public review, expect its tender notice with the same case number within 90 days of the first review day. Window closes 2026-10-18.  
  **Happened** 2026-07-29, 9 days later: 國立臺灣大學醫學院附設醫院新竹臺大分院, 115年新竹臺大全院區骨科部暨外科部Ziehm移動式X光機維護保養合約2年期. [PCC-NzEyNzg2MTM=](https://web.pcc.gov.tw/prkms/urlSelector/common/tpam?pk=NzEyNzg2MTM=)

Signals with no tender (false alarms): 2023-02-23 台灣自來水股份有限公司 (WR11200000011); 2025-04-24 衛生福利部食品藥物管理署 (114TFDA-AC-130); 2026-06-02 衛生福利部南投醫院 (116PET-CT).
Tenders with no signal (misses): [PCC-NzEzOTkxNDg=](https://web.pcc.gov.tw/prkms/urlSelector/common/tpam?pk=NzEzOTkxNDg=) 2026-11-25; [PCC-NzEzMzg1MTY=](https://web.pcc.gov.tw/prkms/urlSelector/common/tpam?pk=NzEzMzg1MTY=) 2026-11-23; [PCC-NzEyOTU2NDg=](https://web.pcc.gov.tw/prkms/urlSelector/common/tpam?pk=NzEyOTU2NDg=) 2026-11-23.

## Earlier claim
- {"where": "signals/proof/east-asia-prespec.md; signals_summary.csv row east-asia-prespec", "n_signals": 98, "hit_rate": 0.91, "median_lead_days": 18, "baseline": null, "verdict": "PROVEN", "text": "89 of 98 medical/lab public reviews followed by the tender with the same case number, median 18 days (IQR 12 to 33); all buyers: 130 of 152 (86%), median 20 days"}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27; plus lab/corpus_extra/tw-pcc-tenders-matched.jsonl (632 tenders). Thresholds: lab/bench.py, top of file.
