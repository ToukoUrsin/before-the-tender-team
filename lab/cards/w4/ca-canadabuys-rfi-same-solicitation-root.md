# PARTIAL: Canada (federal): request for information, then the call for tenders with the same solicitation number root

**Idea.** A federal buyer asks the market for information before it buys; the call for tenders later carries the same solicitation number with the next letter.
**Rule.** If a federal buyer publishes a request for information, expect a call for tenders with the same solicitation number root within 540 days.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** CanadaBuys tender notices, open data (notice type Request for Information; includes letters of interest and expressions of interest filed under that type)

**Verdict: PARTIAL.** fails: the code is not in tenders before the signal (218 of 1068 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.15 (95% interval 1.13 to 1.16) over a baseline of 86%; need 1.5 with the lower end above 1.2); fails: signal really ahead of the tender (10% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%))

| | |
|---|---|
| Signals | 3955 in the file, 3547 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 22%: 771 of 3547 (95% interval 20% to 23%) |
| Baseline 1: same organisations, random days away from the signal's own window | 86% (organisation level; after the signal: 99%; n=3540) |
| Baseline 2: matched organisations without the signal | 42% (81 control organisations) |
| Same organisations, same length of time just before the signal | 99% |
| Lift over random days | 1.15 (95% interval 1.13 to 1.16) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 2.37 (95% interval 2.28 to 2.47) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 872 of 1777 codes ever seen in a notice |
| Lead time (signal to tender) | median 136.0 days; middle half 71.0 to 242.5; 91% at least 30 days ahead (n=771) |
| Real tenders in scope | 89798; caught 805 (0.9%); missed 88993 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 3815 | 13% (495) | 0.5% (477 of 89798) | 1.29 |
| balanced | 540 | 3547 | 22% (771) | 0.9% (805 of 89798) | 1.15 |
| wide | 730 | 3452 | 24% (825) | 1.0% (872 of 89798) | 1.13 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 3547 scoreable signals (need 30)
- PASS **hit rate**: 22%, 95% interval 20% to 23% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 218 of 1068 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.15 (95% interval 1.13 to 1.16) over a baseline of 86%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- FAIL **signal really ahead of the tender**: 10% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 136.0 days (need 30)
- PASS **holds after the cut date**: cut 2021-05-03: before 24% (607 of 2483), after 15% (164 of 1064)

## Leakage
- Signals with any linked tender: 1068. Tender on or before the signal (and none after): 110. Same procedure as the signal: 0. Share not ahead: 10%.
- Hits inside 7 days: 9 (1.2%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 1777; already in a notice on or before the signal date: 872; only ever in awards, direct awards or prior notices (no call): 709.

## Out of time
- cut 2021-05-03: before 24% (607 of 2483), after 15% (164 of 1064). Holds.

## Organisations
- 173 organisations in the signals, 172 found as buyers in the corpus (172 exact name, 0 by name inside name, 0 by key words, 0 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2012-04-26: Public Works and Government Services Canada, Request For Information (RFI) - Mobile Large Scale Non-Intrusive Systems | request for information, solicitation number 47064-128639/B | GSIN N6665 Hazard-Detecting Instruments and Apparatus (47064-128639). [source](https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/pw-pv-924-60346)  
  **Predicted** If a federal buyer publishes a request for information, expect a call for tenders with the same solicitation number root within 540 days. Window closes 2013-10-18.  
  **Happened** 2012-06-01, 36 days later: Public Works and Government Services Canada, Mobile Large Scale Non-Intrusive Inspection Syst. [canadabuys:PW-__PV-924-60610](https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/pw-pv-924-60610)
- **Saw** 2012-11-26: Public Works and Government Services Canada, LAND OPERATIONS TEMPERATE | request for information, solicitation number W8476-113039/B | GSIN N8430 Footwear, Men's (W8476-113039). [source](https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/pw-pr-751-61610)  
  **Predicted** If a federal buyer publishes a request for information, expect a call for tenders with the same solicitation number root within 540 days. Window closes 2014-05-20.  
  **Happened** 2013-04-11, 136 days later: Public Works and Government Services Canada, LAND OPERATIONS TEMPERATE BOOTS. [canadabuys:PW-__PR-751-62564](https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/pw-pr-751-62564)
- **Saw** 2015-11-05: Public Works and Government Services Canada, AUTO FINGERPRINT ID SYSTEM SOLUTION | request for information, solicitation number M7594-153234/A | GSIN N5895 Miscellaneous Communications Equipment (M7594-153234). [source](https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/pw-zl-107-29586)  
  **Predicted** If a federal buyer publishes a request for information, expect a call for tenders with the same solicitation number root within 540 days. Window closes 2017-04-28.  
  **Happened** 2016-07-04, 242 days later: Public Works and Government Services Canada, AUTO FINGERPRINT ID SYSTEM SOLUTION. [canadabuys:PW-__ZL-107-30327](https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/pw-zl-107-30327)
- **Saw** 2016-08-25: Public Works and Government Services Canada, DISABILITY CASE MANAGEMENT SYSTEM | request for information, solicitation number M7594-164700/A | GSIN N7030 ADP Software (M7594-164700). [source](https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/pw-xl-129-30420)  
  **Predicted** If a federal buyer publishes a request for information, expect a call for tenders with the same solicitation number root within 540 days. Window closes 2018-02-16.  
  **Happened** 2017-08-24, 364 days later: Public Works and Government Services Canada, DISABILITY CASE MANAGEMENT SYSTEM. [canadabuys:PW-__XL-129-31753](https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/pw-xl-129-31753)
- **Saw** 2018-09-28: Public Works and Government Services Canada, RFI - Benefits Delivery Modernization (BDM) | request for information, solicitation number G9292-176824/C | GSIN D302A Informatics Professional Services (G9292-176824). [source](https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/pw-xe-677-33891)  
  **Predicted** If a federal buyer publishes a request for information, expect a call for tenders with the same solicitation number root within 540 days. Window closes 2020-03-21.  
  **Happened** 2018-12-07, 70 days later: Public Works and Government Services Canada, ITQ Benefits Delivery Modernization (BDM). [canadabuys:PW-__XE-677-34308](https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/pw-xe-677-34308)

Signals with no tender (false alarms): 2011-01-07 Public Works and Government Services Canada (E60PD-10SB01); 2017-02-23 Public Works and Government Services Canada (W8475-155257); 2021-03-08 Department of National Defence (W8474-21-DB08).
Tenders with no signal (misses): [canadabuys:MX-243100906764](https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/mx-243100906764) 2026-11-27; [canadabuys:WS5195525785-Doc6010822905](https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/ws5195525785-doc6010822905) 2026-11-27; [canadabuys:WS5784017105-Doc6009171943](https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/ws5784017105-doc6009171943) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2010-03-16 to 2026-11-28; plus lab/corpus_extra/ca-canadabuys-tender-notices-full-ids.jsonl (239024 tenders). Thresholds: lab/bench.py, top of file.
