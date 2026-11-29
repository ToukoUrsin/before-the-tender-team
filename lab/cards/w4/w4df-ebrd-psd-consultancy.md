# PARTIAL: EBRD: project summary document -> first consultancy tender on ECEPP with the same project number

**Idea.** When the EBRD publishes the summary of a public-sector project, the client will tender the consultancy on the EBRD client portal and quote the project number.
**Rule.** If the EBRD discloses a project summary document for a state-sector project, expect the first consultancy tender notice (invitation for tenders, prequalification or proposals) quoting that EBRD project number on the ECEPP portal within 730 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** EBRD project summary documents (PSD), full export projectsData.csv

**Verdict: PARTIAL.** fails: the code is not in tenders before the signal (24 of 207 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 2.30 (95% interval 1.89 to 2.79) over a baseline of 27%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 485 in the file, 374 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 36%: 133 of 374 (95% interval 31% to 41%) |
| Baseline 1: same organisations, random days away from the signal's own window | 27% (organisation level; after the signal: 61%; n=346) |
| Baseline 2: matched organisations without the signal | 45% (478 control organisations) |
| Same organisations, same length of time just before the signal | 29% |
| Lift over random days | 2.30 (95% interval 1.89 to 2.79) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.37 (95% interval 1.18 to 1.58) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 44 of 249 codes ever seen in a notice |
| Lead time (signal to tender) | median 313.0 days; middle half 192.0 to 504.0; 97% at least 30 days ahead (n=133) |
| Real tenders in scope | 4510; caught 221 (4.9%); missed 4289 |
| Of those in Viran's dataset | 20 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 433 | 24% (105) | 2.9% (131 of 4510) | 2.37 |
| balanced | 730 | 374 | 36% (133) | 4.9% (221 of 4510) | 2.30 |
| wide | 1095 | 305 | 40% (123) | 6.5% (292 of 4510) | 2.29 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 374 scoreable signals (need 30)
- PASS **hit rate**: 36%, 95% interval 31% to 41% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 24 of 207 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 2.30 (95% interval 1.89 to 2.79) over a baseline of 27%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 7.7% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 313.0 days (need 30)
- PASS **holds after the cut date**: cut 2022-12-07: before 32% (85 of 262), after 43% (48 of 112)

## Leakage
- Signals with any linked tender: 207. Tender on or before the signal (and none after): 16. Same procedure as the signal: 0. Share not ahead: 7.7%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 249; already in a notice on or before the signal date: 44; only ever in awards, direct awards or prior notices (no call): 42.

## Out of time
- cut 2022-12-07: before 32% (85 of 262), after 43% (48 of 112). Holds.

## Organisations
- 421 organisations in the signals, 372 found as buyers in the corpus (239 exact name, 4 by name inside name, 129 by key words, 0 by national id); 49 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2019-07-24: Public Water Management Company (PWMC) Srbijavode, Serbian Climate Resilience & Irrigation Programme SCRIP [Municipal Infrastructure; status Implementing; total cost EUR 25 million] (EBRD-50848-C). [source](https://www.ebrd.com/home/work-with-us/projects/psd/50848.html)  
  **Predicted** If the EBRD discloses a project summary document for a state-sector project, expect the first consultancy tender notice (invitation for tenders, prequalification or proposals) quoting that EBRD project number on the ECEPP portal within 730 days. Window closes 2021-07-23.  
  **Happened** 2020-12-09, 504 days later: Public Water Management Company (PWMC) Srbijavode, Serbia: PIU Support Consultant for Srbijavode. [ecepp:10519049](https://ecepp.ebrd.com/delta/viewNotice.html?displayNoticeId=10519049)
- **Saw** 2020-11-18: Municipal Entity "Bishkekskoe Passazhirskoe Avtotransportnoe Predpriyatie", GrCF2 W2: Bishkek Buses [Municipal Infrastructure; status Repaying; total cost EUR 33,000,000.00] (EBRD-51598-C). [source](https://www.ebrd.com/home/work-with-us/projects/psd/51598.html)  
  **Predicted** If the EBRD discloses a project summary document for a state-sector project, expect the first consultancy tender notice (invitation for tenders, prequalification or proposals) quoting that EBRD project number on the ECEPP portal within 730 days. Window closes 2022-11-18.  
  **Happened** 2021-09-27, 313 days later: Municipal Entity "Bishkekskoe Passazhirskoe Avtotransportnoe Predpriyatie", Kyrgyz Republic: Procurement, Engineering and Implementation Support. [ecepp:18612652](https://ecepp.ebrd.com/delta/viewNotice.html?displayNoticeId=18612652)
- **Saw** 2023-02-24: Khmelnytskyi Communal Enterprise "Electrotrans", UPTF2 Khmelnytskyi Trolleybus [Municipal Infrastructure; status Repaying; total cost EUR 16,550,000.00] (EBRD-53100-C). [source](https://www.ebrd.com/home/work-with-us/projects/psd/53100.html)  
  **Predicted** If the EBRD discloses a project summary document for a state-sector project, expect the first consultancy tender notice (invitation for tenders, prequalification or proposals) quoting that EBRD project number on the ECEPP portal within 730 days. Window closes 2025-02-23.  
  **Happened** 2023-05-19, 84 days later: Khmelnytskyi Communal Enterprise "Electrotrans", Ukraine: Urban mobility plan. [ecepp:24973830](https://ecepp.ebrd.com/delta/viewNotice.html?displayNoticeId=24973830)
- **Saw** 2023-07-28: City of Balti, GrCF2 W2-Balti Mobility and Street Lighting [Transport; status Implementing; total cost EUR 7,000,000.00] (EBRD-53622-C). [source](https://www.ebrd.com/home/work-with-us/projects/psd/53622.html)  
  **Predicted** If the EBRD discloses a project summary document for a state-sector project, expect the first consultancy tender notice (invitation for tenders, prequalification or proposals) quoting that EBRD project number on the ECEPP portal within 730 days. Window closes 2025-07-27.  
  **Happened** 2024-02-05, 192 days later: City of Balti, Moldova: PIU Consultant for Preparations of Design, tendering and supervision of streets lighting modernisation. [ecepp:27385800](https://ecepp.ebrd.com/delta/viewNotice.html?displayNoticeId=27385800)
- **Saw** 2024-02-26: Road Department Fund of the Ministry of Territorial Administration and Infrastructure of Republic of Armenia, North-South Corridor (Sisian-Kajaran) Road Project [Transport; status Disbursing; total cost EUR 447,000,000.00] (EBRD-51293-C). [source](https://www.ebrd.com/home/work-with-us/projects/psd/51293.html)  
  **Predicted** If the EBRD discloses a project summary document for a state-sector project, expect the first consultancy tender notice (invitation for tenders, prequalification or proposals) quoting that EBRD project number on the ECEPP portal within 730 days. Window closes 2026-02-25.  
  **Happened** 2025-11-03, 616 days later: Road Department Fund of the Ministry of Territorial Administration and Infrastructure of Republic of Armenia, Armenia: Construction supervision consultant (Construction of the 24 km Southern Section of the Sisian-Kajaran Road). [ecepp:38583001](https://ecepp.ebrd.com/delta/viewNotice.html?displayNoticeId=38583001)

Signals with no tender (false alarms): 2024-10-24 Ministry of Health of Mongolia (EBRD-55677-C); 2022-09-14 EBRD client, project 53911 (EBRD-53911-C); 2020-07-02 City of Craiova (EBRD-50083-C).
Tenders with no signal (misses): [ted:825748-2026](https://ted.europa.eu/en/notice/-/detail/825748-2026) 2026-11-27; [ted:826730-2026](https://ted.europa.eu/en/notice/-/detail/826730-2026) 2026-11-27; [ted:826806-2026](https://ted.europa.eu/en/notice/-/detail/826806-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2015-07-27 to 2026-11-27; plus lab/corpus_extra/w4df-ecepp.jsonl (4166 tenders). Thresholds: lab/bench.py, top of file.
