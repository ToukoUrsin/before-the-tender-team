# PARTIAL: EBRD: project summary document -> first works tender on ECEPP with the same project number

**Idea.** When the EBRD publishes the summary of a public-sector project, the client will tender the works on the EBRD client portal and quote the project number.
**Rule.** If the EBRD discloses a project summary document for a state-sector project, expect the first works tender notice (invitation for tenders, prequalification or proposals) quoting that EBRD project number on the ECEPP portal within 730 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** EBRD project summary documents (PSD), full export projectsData.csv

**Verdict: PARTIAL.** fails: the code is not in tenders before the signal (19 of 153 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 2.44 (95% interval 2.00 to 2.98) over a baseline of 25%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 485 in the file, 374 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 18%: 67 of 374 (95% interval 14% to 22%) |
| Baseline 1: same organisations, random days away from the signal's own window | 25% (organisation level; after the signal: 61%; n=346) |
| Baseline 2: matched organisations without the signal | 45% (478 control organisations) |
| Same organisations, same length of time just before the signal | 29% |
| Lift over random days | 2.44 (95% interval 2.00 to 2.98) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.37 (95% interval 1.18 to 1.58) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 44 of 227 codes ever seen in a notice |
| Lead time (signal to tender) | median 361.0 days; middle half 144.5 to 581.0; 97% at least 30 days ahead (n=67) |
| Real tenders in scope | 4510; caught 119 (2.6%); missed 4391 |
| Of those in Viran's dataset | 20 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 433 | 9.7% (42) | 1.2% (55 of 4510) | 2.42 |
| balanced | 730 | 374 | 18% (67) | 2.6% (119 of 4510) | 2.44 |
| wide | 1095 | 305 | 28% (85) | 4.1% (186 of 4510) | 2.31 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 374 scoreable signals (need 30)
- PASS **hit rate**: 18%, 95% interval 14% to 22% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 19 of 153 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 2.44 (95% interval 2.00 to 2.98) over a baseline of 25%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 8.5% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 361.0 days (need 30)
- PASS **holds after the cut date**: cut 2022-12-07: before 19% (50 of 262), after 15% (17 of 112)

## Leakage
- Signals with any linked tender: 153. Tender on or before the signal (and none after): 13. Same procedure as the signal: 0. Share not ahead: 8.5%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 227; already in a notice on or before the signal date: 44; only ever in awards, direct awards or prior notices (no call): 74.

## Out of time
- cut 2022-12-07: before 19% (50 of 262), after 15% (17 of 112). Holds.

## Organisations
- 421 organisations in the signals, 372 found as buyers in the corpus (239 exact name, 4 by name inside name, 129 by key words, 0 by national id); 49 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2019-02-18: RS Motorways company and FBiH Motorways company, Corridor Vc - Doboj Bypass [Transport; status Repaying; total cost ] (EBRD-50603-W). [source](https://www.ebrd.com/home/work-with-us/projects/psd/50603.html)  
  **Predicted** If the EBRD discloses a project summary document for a state-sector project, expect the first works tender notice (invitation for tenders, prequalification or proposals) quoting that EBRD project number on the ECEPP portal within 730 days. Window closes 2021-02-17.  
  **Happened** 2020-09-16, 576 days later: RS Motorways company and FBiH Motorways company, Bosnia And Herzegovina: Construction of 8 km long motorway section between the tunnel Putnikovo Brdo 2 and Medakovo Interchange. [ecepp:10948092](https://ecepp.ebrd.com/delta/viewNotice.html?displayNoticeId=10948092)
- **Saw** 2020-04-28: Zhytomyr Tram and Trolleybus Company CE, UPTF - Zhytomyr Trolleybus [Municipal Infrastructure; status Signed; total cost EUR 12,000,000.00] (EBRD-48237-W). [source](https://www.ebrd.com/home/work-with-us/projects/psd/48237.html)  
  **Predicted** If the EBRD discloses a project summary document for a state-sector project, expect the first works tender notice (invitation for tenders, prequalification or proposals) quoting that EBRD project number on the ECEPP portal within 730 days. Window closes 2022-04-28.  
  **Happened** 2020-09-01, 126 days later: Zhytomyr Tram and Trolleybus Company CE, Ukraine: Construction of a trolleybus line (construction of a catenary network and modernisation of as traction substation) in Zhytomyr, Ukraine. [ecepp:12756551](https://ecepp.ebrd.com/delta/viewNotice.html?displayNoticeId=12756551)
- **Saw** 2020-10-06: DMESCO - Dnipro Municipal Energy Saving Company, PSEEF: Dnipro Public Buildings EE [Municipal Infrastructure; status Repaying; total cost EUR 33,000,000.00] (EBRD-51563-W). [source](https://www.ebrd.com/home/work-with-us/projects/psd/51563.html)  
  **Predicted** If the EBRD discloses a project summary document for a state-sector project, expect the first works tender notice (invitation for tenders, prequalification or proposals) quoting that EBRD project number on the ECEPP portal within 730 days. Window closes 2022-10-06.  
  **Happened** 2020-12-14, 69 days later: DMESCO - Dnipro Municipal Energy Saving Company, Ukraine: Energy performance contract (implementation of energy conservation, energy saving and other measures in 98 public buildings). [ecepp:12922646](https://ecepp.ebrd.com/delta/viewNotice.html?displayNoticeId=12922646)
- **Saw** 2022-03-16: Water Authority Jordan (WAJ), Ain Ghazal Waste Water Treatment Plant [Municipal Infrastructure; status Disbursing; total cost USD 12,000,000.00] (EBRD-51888-W). [source](https://www.ebrd.com/home/work-with-us/projects/psd/51888.html)  
  **Predicted** If the EBRD discloses a project summary document for a state-sector project, expect the first works tender notice (invitation for tenders, prequalification or proposals) quoting that EBRD project number on the ECEPP portal within 730 days. Window closes 2024-03-15.  
  **Happened** 2023-03-12, 361 days later: Water Authority Jordan (WAJ), Jordan: Upgrade and expansion of the existing pre-treatment facility & Decommissioning of the redundant septic tank. [ecepp:21528845](https://ecepp.ebrd.com/delta/viewNotice.html?displayNoticeId=21528845)
- **Saw** 2022-07-06: Province of Vojvodina, Vojvodina Public Buildings [Municipal Infrastructure; status Repaying; total cost EUR 14,000,000.00] (EBRD-52862-W). [source](https://www.ebrd.com/home/work-with-us/projects/psd/52862.html)  
  **Predicted** If the EBRD discloses a project summary document for a state-sector project, expect the first works tender notice (invitation for tenders, prequalification or proposals) quoting that EBRD project number on the ECEPP portal within 730 days. Window closes 2024-07-05.  
  **Happened** 2024-05-07, 671 days later: Province of Vojvodina, Serbia: Energy Efficiency Rehabilitation of public buildings (Phase 1). [ecepp:29827933](https://ecepp.ebrd.com/delta/viewNotice.html?displayNoticeId=29827933)

Signals with no tender (false alarms): 2024-10-30 Water Resources Services (EBRD-55372-W); 2022-11-21 Water Utilities of Kadamzhai, Aidarken, Kok-Jangak and Tash-Komur (EBRD-52283-W); 2020-09-15 EBRD client, project 50601 (EBRD-50601-W).
Tenders with no signal (misses): [ted:825748-2026](https://ted.europa.eu/en/notice/-/detail/825748-2026) 2026-11-27; [ted:826730-2026](https://ted.europa.eu/en/notice/-/detail/826730-2026) 2026-11-27; [ted:826806-2026](https://ted.europa.eu/en/notice/-/detail/826806-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2015-07-27 to 2026-11-27; plus lab/corpus_extra/w4df-ecepp.jsonl (4166 tenders). Thresholds: lab/bench.py, top of file.
