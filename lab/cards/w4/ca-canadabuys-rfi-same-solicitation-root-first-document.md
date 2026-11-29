# PROVEN: Canada (federal): request for information on a file that has no call yet, then the call with the same solicitation number root

**Idea.** A federal buyer asks the market for information on a file that has had no call for tenders so far; the call later carries the same solicitation number with the next letter.
**Rule.** If a federal buyer publishes a request for information on a file that has no call for tenders yet, expect a call for tenders with the same solicitation number root within 540 days.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** CanadaBuys tender notices, open data (notice type Request for Information; includes letters of interest and expressions of interest filed under that type)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 3740 in the file, 3345 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 20%: 671 of 3345 (95% interval 19% to 21%) |
| Baseline 1: same organisations, random days away from the signal's own window | 86% (organisation level; after the signal: 99%; n=3339) |
| Baseline 2: matched organisations without the signal | 42% (81 control organisations) |
| Same organisations, same length of time just before the signal | 99% |
| Lift over random days | 1.15 (95% interval 1.14 to 1.17) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 2.38 (95% interval 2.28 to 2.48) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 657 of 1562 codes ever seen in a notice |
| Lead time (signal to tender) | median 148.0 days; middle half 83.5 to 253.0; 93% at least 30 days ahead (n=671) |
| Real tenders in scope | 89778; caught 709 (0.8%); missed 89069 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 3603 | 12% (416) | 0.4% (406 of 89778) | 1.30 |
| balanced | 540 | 3345 | 20% (671) | 0.8% (709 of 89778) | 1.15 |
| wide | 730 | 3254 | 22% (724) | 0.9% (781 of 89778) | 1.13 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 3345 scoreable signals (need 30)
- PASS **hit rate**: 20%, 95% interval 19% to 21% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 3 of 853 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.15 (95% interval 1.14 to 1.17) over a baseline of 86%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0.2% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 148.0 days (need 30)
- PASS **holds after the cut date**: cut 2021-04-14: before 22% (526 of 2341), after 14% (145 of 1004)

## Leakage
- Signals with any linked tender: 853. Tender on or before the signal (and none after): 2. Same procedure as the signal: 0. Share not ahead: 0.2%.
- Hits inside 7 days: 8 (1.2%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 1562; already in a notice on or before the signal date: 657; only ever in awards, direct awards or prior notices (no call): 709.

## Out of time
- cut 2021-04-14: before 22% (526 of 2341), after 14% (145 of 1004). Holds.

## Organisations
- 170 organisations in the signals, 169 found as buyers in the corpus (169 exact name, 0 by name inside name, 0 by key words, 0 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2014-10-09: Public Works and Government Services Canada, Document Imaging Services | request for information, solicitation number EN929-142184/A | GSIN D312A Optical Scanning Services (EN929-142184). [source](https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/pw-xs-003-28046)  
  **Predicted** If a federal buyer publishes a request for information on a file that has no call for tenders yet, expect a call for tenders with the same solicitation number root within 540 days. Window closes 2016-04-01.  
  **Happened** 2015-03-06, 148 days later: Public Works and Government Services Canada, Document Imaging Services. [canadabuys:PW-__XS-003-28574](https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/pw-xs-003-28574)
- **Saw** 2015-09-17: Public Works and Government Services Canada, REQUEST FOR INFORMATION - OPERATIONAL RESEARCH AND ANALYSIS SUPPORT | request for information, solicitation number W7714-156105/A | GSIN AD917700 Military (R&D) (W7714-156105). [source](https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/pw-15-00696583)  
  **Predicted** If a federal buyer publishes a request for information on a file that has no call for tenders yet, expect a call for tenders with the same solicitation number root within 540 days. Window closes 2017-03-10.  
  **Happened** 2015-12-09, 83 days later: Public Works and Government Services Canada, REQUEST FOR PROPOSAL - OPERATIONAL RESEARCH AND ANALYSIS SUPPORT. [canadabuys:PW-15-00712130](https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/pw-15-00712130)
- **Saw** 2020-03-25: Public Works and Government Services Canada, CORRECTIONAL SERVICE CANADA (CSC) INMATE PURCHASING PLAN | request for information, solicitation number 21120-198955/C | GSIN N3405 Saws and Filing Machines; N4140CE Fans, Portable, Office Desk and Column; N5210 Measuring Tools, Craftsmen (+27 more) (21120-198955). [source](https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/pw-hn-467-78612)  
  **Predicted** If a federal buyer publishes a request for information on a file that has no call for tenders yet, expect a call for tenders with the same solicitation number root within 540 days. Window closes 2021-09-16.  
  **Happened** 2020-12-03, 253 days later: Public Works and Government Services Canada, CSC VARIOUS GOODS FOR INMATES. [canadabuys:PW-__HN-467-79396](https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/pw-hn-467-79396)
- **Saw** 2021-01-25: Public Works and Government Services Canada, RFI for Integrated Digital Combat Helmet | request for information, solicitation number W6399-21LD67/A | GSIN AD917700 Military (R&D) (W6399-21LD67). [source](https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/pw-qcl-052-18087)  
  **Predicted** If a federal buyer publishes a request for information on a file that has no call for tenders yet, expect a call for tenders with the same solicitation number root within 540 days. Window closes 2022-07-19.  
  **Happened** 2022-02-07, 378 days later: Public Works and Government Services Canada, Integrated Combat Helmet Development. [canadabuys:PW-_QCL-052-18286](https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/pw-qcl-052-18286)
- **Saw** 2024-03-08: Public Works and Government Services Canada, LTV - LOI/RFI | request for information, solicitation number W8476-246786/B | GSIN N2320 Trucks and Truck Tractors, Wheeled (W8476-246786). [source](https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/pw-bl-319-29296)  
  **Predicted** If a federal buyer publishes a request for information on a file that has no call for tenders yet, expect a call for tenders with the same solicitation number root within 540 days. Window closes 2025-08-30.  
  **Happened** 2024-04-19, 42 days later: Public Works and Government Services Canada, LTV - RFP. [canadabuys:PW-__BL-319-29341](https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/pw-bl-319-29341)

Signals with no tender (false alarms): 2011-01-07 Public Works and Government Services Canada (E60PD-10SB01); 2017-02-15 Public Works and Government Services Canada (5225-2-2017-1); 2021-01-29 Public Works and Government Services Canada (F7047-200190).
Tenders with no signal (misses): [canadabuys:MX-243100906764](https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/mx-243100906764) 2026-11-27; [canadabuys:WS5195525785-Doc6010822905](https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/ws5195525785-doc6010822905) 2026-11-27; [canadabuys:WS5784017105-Doc6009171943](https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/ws5784017105-doc6009171943) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2010-03-16 to 2026-11-28; plus lab/corpus_extra/ca-canadabuys-tender-notices-full-ids.jsonl (239024 tenders). Thresholds: lab/bench.py, top of file.
