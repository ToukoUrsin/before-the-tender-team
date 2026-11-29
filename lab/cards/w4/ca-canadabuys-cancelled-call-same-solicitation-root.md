# PARTIAL: Canada (federal): cancelled call for tenders, then a new call with the same solicitation number root

**Idea.** A federal buyer cancels a call for tenders; the need is still there, and a new call comes back under the same file number, often with the next letter.
**Rule.** If a federal buyer cancels a call for tenders and no other call with the same solicitation number root is public yet, expect a new call for tenders with the same solicitation number root within 365 days.
**Kind of demand.** re-tender. **Join.** exact identifier. **Source.** CanadaBuys tender notices, open data (calls for tenders with status Cancelled)

**Verdict: PARTIAL.** fails: lead time (median 28.0 days (need 30))

| | |
|---|---|
| Signals | 2921 in the file, 2478 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 39%: 977 of 2478 (95% interval 38% to 41%) |
| Baseline 1: same organisations, random days away from the signal's own window | 66% (organisation level; after the signal: 99%; n=2474) |
| Baseline 2: matched organisations without the signal | 59% (95 control organisations) |
| Same organisations, same length of time just before the signal | 99% |
| Lift over random days | 1.49 (95% interval 1.45 to 1.53) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.66 (95% interval 1.61 to 1.72) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 42 of 1251 codes ever seen in a notice |
| Lead time (signal to tender) | median 28.0 days; middle half 6.0 to 69.0; 48% at least 30 days ahead (n=977) |
| Real tenders in scope | 84078; caught 1284 (1.5%); missed 82794 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 2803 | 32% (890) | 1.2% (1001 of 84078) | 1.60 |
| balanced | 365 | 2478 | 39% (977) | 1.5% (1284 of 84078) | 1.49 |
| wide | 540 | 2263 | 40% (908) | 1.6% (1308 of 84078) | 1.40 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 2478 scoreable signals (need 30)
- PASS **hit rate**: 39%, 95% interval 38% to 41% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 2 of 1139 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.49 (95% interval 1.45 to 1.53) over a baseline of 66%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0.1% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 28.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-01-11: before 40% (694 of 1736), after 38% (283 of 742)

## Leakage
- Signals with any linked tender: 1139. Tender on or before the signal (and none after): 1. Same procedure as the signal: 0. Share not ahead: 0.1%.
- Hits inside 7 days: 253 (26%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 1251; already in a notice on or before the signal date: 42; only ever in awards, direct awards or prior notices (no call): 112.

## Out of time
- cut 2024-01-11: before 40% (694 of 1736), after 38% (283 of 742). Holds.

## Organisations
- 186 organisations in the signals, 185 found as buyers in the corpus (185 exact name, 0 by name inside name, 0 by key words, 0 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2019-07-05: Department of National Defence, Cancelled-W8482-195799/A | call for tenders (Request for Proposal) cancelled; solicitation number W8482-195799/A, published 2019-05-27, closing date 2019-07-11 | GSIN N4420 Heat Exchangers and Steam Condensers (W8482-195799). [source](https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/pw-19-00875679)  
  **Predicted** If a federal buyer cancels a call for tenders and no other call with the same solicitation number root is public yet, expect a new call for tenders with the same solicitation number root within 365 days. Window closes 2020-07-04.  
  **Happened** 2019-11-28, 146 days later: Department of National Defence, COOLER,FLUID,INDUSTRIAL. [canadabuys:PW-19-00896879](https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/pw-19-00896879)
- **Saw** 2020-12-17: Department of National Defence, Cancelled-W8485-216258/A | call for tenders (Request for Proposal) cancelled; solicitation number W8485-216258/A, published 2020-11-18, closing date 2020-12-18 | GSIN N3040 Power Transmission Equipment, Miscellaneous (W8485-216258). [source](https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/pw-20-00934219)  
  **Predicted** If a federal buyer cancels a call for tenders and no other call with the same solicitation number root is public yet, expect a new call for tenders with the same solicitation number root within 365 days. Window closes 2021-12-17.  
  **Happened** 2021-02-24, 69 days later: Department of National Defence, Cancelled-W8485-216258/B. [canadabuys:PW-21-00947668](https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/pw-21-00947668)
- **Saw** 2022-02-01: Shared Services Canada, Cancelled-BPM015385/18149 | call for tenders (Request for Proposal) cancelled; solicitation number BPM015385/18149, published 2022-02-01, closing date 2022-02-14 | GSIN T014G3 Labels, Printed (BPM015385). [source](https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/ssc-22-00018149t)  
  **Predicted** If a federal buyer cancels a call for tenders and no other call with the same solicitation number root is public yet, expect a new call for tenders with the same solicitation number root within 365 days. Window closes 2023-02-01.  
  **Happened** 2022-02-02, 1 days later: Shared Services Canada, Purchase of LTO-6 and LTO-9 Tapes. [canadabuys:SSC-22-00018164:T](https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/ssc-22-00018164t)
- **Saw** 2022-06-30: Public Works and Government Services Canada, Cancelled-5P114-220042/A | call for tenders (Request for Proposal) cancelled; solicitation number 5P114-220042/A, published 2022-05-20, closing date 2022-06-21 | GSIN 5173C Traffic Line Marking (5P114-220042). [source](https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/pw-xaq-031-7812)  
  **Predicted** If a federal buyer cancels a call for tenders and no other call with the same solicitation number root is public yet, expect a new call for tenders with the same solicitation number root within 365 days. Window closes 2023-06-30.  
  **Happened** 2022-07-06, 6 days later: Public Works and Government Services Canada, Cancelled-5P114-220042/B. [canadabuys:PW-_XAQ-031-7831](https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/pw-xaq-031-7831)
- **Saw** 2024-09-19: Department of Public Works and Government Services (PSPC), RFP W7701-257934 Pond Liner Replacement | call for tenders (Request for Proposal) cancelled; solicitation number WS4724417766, published 2024-09-19, closing date 2024-10-07 | UNSPSC 47100000 Water and wastewater treatment supply and disposal; 47101523 Collection tanks; 47101532 Settling tanks (+1 mo (WS4724417766). [source](https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/ws4724417766-doc4791514300)  
  **Predicted** If a federal buyer cancels a call for tenders and no other call with the same solicitation number root is public yet, expect a new call for tenders with the same solicitation number root within 365 days. Window closes 2025-09-19.  
  **Happened** 2024-10-17, 28 days later: Department of Public Works and Government Services (PSPC), RFP W7701-257934-B - Pond Liner Replacement. [canadabuys:WS4724417766-Doc4836164857](https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/ws4724417766-doc4836164857)

Signals with no tender (false alarms): 2013-05-30 Public Works and Government Services Canada (EZ108-122612); 2020-01-24 Fisheries and Oceans Canada (FP802-200005); 2023-10-24 Canada Innovation Corporation (CIC20240001-001).
Tenders with no signal (misses): [canadabuys:MX-243100906764](https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/mx-243100906764) 2026-11-27; [canadabuys:WS5195525785-Doc6010822905](https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/ws5195525785-doc6010822905) 2026-11-27; [canadabuys:WS5971608661-Doc6010681790](https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/ws5971608661-doc6010681790) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2010-03-16 to 2026-11-28; plus lab/corpus_extra/ca-canadabuys-tender-notices-full-ids-cancelled-calls.jsonl (239024 tenders). Thresholds: lab/bench.py, top of file.
