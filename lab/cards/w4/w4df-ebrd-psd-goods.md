# PARTIAL: EBRD: project summary document -> first goods tender on ECEPP with the same project number

**Idea.** When the EBRD publishes the summary of a public-sector project, the client will tender the goods on the EBRD client portal and quote the project number.
**Rule.** If the EBRD discloses a project summary document for a state-sector project, expect the first goods tender notice (invitation for tenders, prequalification or proposals) quoting that EBRD project number on the ECEPP portal within 730 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** EBRD project summary documents (PSD), full export projectsData.csv

**Verdict: PARTIAL.** fails: the code is not in tenders before the signal (12 of 91 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 2.32 (95% interval 1.91 to 2.83) over a baseline of 26%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 485 in the file, 374 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 14%: 52 of 374 (95% interval 11% to 18%) |
| Baseline 1: same organisations, random days away from the signal's own window | 26% (organisation level; after the signal: 61%; n=346) |
| Baseline 2: matched organisations without the signal | 45% (478 control organisations) |
| Same organisations, same length of time just before the signal | 29% |
| Lift over random days | 2.32 (95% interval 1.91 to 2.83) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.37 (95% interval 1.18 to 1.58) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 33 of 177 codes ever seen in a notice |
| Lead time (signal to tender) | median 308.5 days; middle half 109.5 to 504.8; 94% at least 30 days ahead (n=52) |
| Real tenders in scope | 4510; caught 91 (2.0%); missed 4419 |
| Of those in Viran's dataset | 20 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 433 | 6.9% (30) | 1.2% (54 of 4510) | 2.38 |
| balanced | 730 | 374 | 14% (52) | 2.0% (91 of 4510) | 2.32 |
| wide | 1095 | 305 | 18% (56) | 2.8% (127 of 4510) | 2.39 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 374 scoreable signals (need 30)
- PASS **hit rate**: 14%, 95% interval 11% to 18% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 12 of 91 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 2.32 (95% interval 1.91 to 2.83) over a baseline of 26%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 7.7% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 308.5 days (need 30)
- PASS **holds after the cut date**: cut 2022-12-07: before 14% (38 of 262), after 12% (14 of 112)

## Leakage
- Signals with any linked tender: 91. Tender on or before the signal (and none after): 7. Same procedure as the signal: 0. Share not ahead: 7.7%.
- Hits inside 7 days: 1 (1.9%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 177; already in a notice on or before the signal date: 33; only ever in awards, direct awards or prior notices (no call): 86.

## Out of time
- cut 2022-12-07: before 14% (38 of 262), after 12% (14 of 112). Holds.

## Organisations
- 421 organisations in the signals, 372 found as buyers in the corpus (239 exact name, 4 by name inside name, 129 by key words, 0 by national id); 49 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2019-04-16: TAJIK AIR NAVIGATION SUE, Tajikistan Air Navigation [Transport; status Complete; total cost ] (EBRD-50216-G). [source](https://www.ebrd.com/home/work-with-us/projects/psd/50216.html)  
  **Predicted** If the EBRD discloses a project summary document for a state-sector project, expect the first goods tender notice (invitation for tenders, prequalification or proposals) quoting that EBRD project number on the ECEPP portal within 730 days. Window closes 2021-04-15.  
  **Happened** 2020-02-07, 297 days later: TAJIK AIR NAVIGATION SUE, Tajikistan: ATC system for air activity display. [ecepp:10268867](https://ecepp.ebrd.com/delta/viewNotice.html?displayNoticeId=10268867)
- **Saw** 2019-09-12: UKRAINIAN RAILWAYS PJSC, Ukraine Railway Eurobonds [Transport; status Signed; total cost USD 500,000,000.00] (EBRD-50833-G). [source](https://www.ebrd.com/home/work-with-us/projects/psd/50833.html)  
  **Predicted** If the EBRD discloses a project summary document for a state-sector project, expect the first goods tender notice (invitation for tenders, prequalification or proposals) quoting that EBRD project number on the ECEPP portal within 730 days. Window closes 2021-09-11.  
  **Happened** 2019-12-23, 102 days later: UKRAINIAN RAILWAYS PJSC, Ukraine: Railway track rehabilitation components. [ecepp:9655485](https://ecepp.ebrd.com/delta/viewNotice.html?displayNoticeId=9655485)
- **Saw** 2021-05-13: City of Fayzobod, Fayzobod water and wastewater project [Municipal Infrastructure; status Disbursing; total cost EUR 4,400,000.00] (EBRD-52574-G). [source](https://www.ebrd.com/home/work-with-us/projects/psd/52574.html)  
  **Predicted** If the EBRD discloses a project summary document for a state-sector project, expect the first goods tender notice (invitation for tenders, prequalification or proposals) quoting that EBRD project number on the ECEPP portal within 730 days. Window closes 2023-05-13.  
  **Happened** 2022-12-21, 587 days later: City of Fayzobod, Tajikistan: Operational and Maintenance Machinery. [ecepp:24079569](https://ecepp.ebrd.com/delta/viewNotice.html?displayNoticeId=24079569)
- **Saw** 2024-04-17: ZPCG, Montenegrin Railways Passenger Trains [Transport; status Disbursing; total cost EUR 30,000,000.00] (EBRD-55258-G). [source](https://www.ebrd.com/home/work-with-us/projects/psd/55258.html)  
  **Predicted** If the EBRD discloses a project summary document for a state-sector project, expect the first goods tender notice (invitation for tenders, prequalification or proposals) quoting that EBRD project number on the ECEPP portal within 730 days. Window closes 2026-04-17.  
  **Happened** 2025-09-01, 502 days later: ZPCG, Montenegro: Procurement of the new trains. [ecepp:37193501](https://ecepp.ebrd.com/delta/viewNotice.html?displayNoticeId=37193501)
- **Saw** 2024-07-01: JSC "Pavlodar Tram Management Company", Pavlodar Tram Phase II [Municipal Infrastructure; status Cancelled; total cost EUR 15,900,000.00] (EBRD-55163-G). [source](https://www.ebrd.com/home/work-with-us/projects/psd/55163.html)  
  **Predicted** If the EBRD discloses a project summary document for a state-sector project, expect the first goods tender notice (invitation for tenders, prequalification or proposals) quoting that EBRD project number on the ECEPP portal within 730 days. Window closes 2026-07-01.  
  **Happened** 2024-08-08, 38 days later: JSC "Pavlodar Tram Management Company", Kazakhstan: Procurement of up to 25 modern energy-efficient trams. [ecepp:31641866](https://ecepp.ebrd.com/delta/viewNotice.html?displayNoticeId=31641866)

Signals with no tender (false alarms): 2024-10-24 Ministry of Health of Mongolia (EBRD-55677-G); 2022-11-18 EBRD client, project 54099 (EBRD-54099-G); 2020-10-09 State Agency for Restoration and Development of Infrastructure of Ukraine (EBRD-50831-G).
Tenders with no signal (misses): [ted:825748-2026](https://ted.europa.eu/en/notice/-/detail/825748-2026) 2026-11-27; [ted:826730-2026](https://ted.europa.eu/en/notice/-/detail/826730-2026) 2026-11-27; [ted:826806-2026](https://ted.europa.eu/en/notice/-/detail/826806-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2015-07-27 to 2026-11-27; plus lab/corpus_extra/w4df-ecepp.jsonl (4166 tenders). Thresholds: lab/bench.py, top of file.
