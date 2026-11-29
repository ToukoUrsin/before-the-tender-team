# PARTIAL: EBRD: project summary document -> first works or goods tender on ECEPP with the same project number

**Idea.** When the EBRD publishes the summary of a public-sector project, the client will tender the works or goods on the EBRD client portal and quote the project number.
**Rule.** If the EBRD discloses a project summary document for a state-sector project, expect the first works or goods tender notice (invitation for tenders, prequalification or proposals) quoting that EBRD project number on the ECEPP portal within 730 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** EBRD project summary documents (PSD), full export projectsData.csv

**Verdict: PARTIAL.** fails: the code is not in tenders before the signal (28 of 201 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 3.13 (95% interval 2.48 to 3.95) over a baseline of 25%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 485 in the file, 374 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 29%: 108 of 374 (95% interval 25% to 34%) |
| Baseline 1: same organisations, random days away from the signal's own window | 25% (organisation level; after the signal: 80%; n=225) |
| Baseline 2: matched organisations without the signal | 46% (468 control organisations) |
| Same organisations, same length of time just before the signal | 30% |
| Lift over random days | 3.13 (95% interval 2.48 to 3.95) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.73 (95% interval 1.48 to 2.02) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 54 of 269 codes ever seen in a notice |
| Lead time (signal to tender) | median 337.0 days; middle half 107.8 to 537.0; 95% at least 30 days ahead (n=108) |
| Real tenders in scope | 4409; caught 198 (4.5%); missed 4211 |
| Of those in Viran's dataset | 20 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 433 | 16% (68) | 2.3% (103 of 4409) | 2.71 |
| balanced | 730 | 374 | 29% (108) | 4.5% (198 of 4409) | 3.13 |
| wide | 1095 | 305 | 39% (119) | 6.8% (299 of 4409) | 3.34 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 374 scoreable signals (need 30)
- PASS **hit rate**: 29%, 95% interval 25% to 34% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 28 of 201 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 3.13 (95% interval 2.48 to 3.95) over a baseline of 25%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 9.0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 337.0 days (need 30)
- PASS **holds after the cut date**: cut 2022-12-07: before 30% (79 of 262), after 26% (29 of 112)

## Leakage
- Signals with any linked tender: 201. Tender on or before the signal (and none after): 18. Same procedure as the signal: 0. Share not ahead: 9.0%.
- Hits inside 7 days: 1 (0.9%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 269; already in a notice on or before the signal date: 54; only ever in awards, direct awards or prior notices (no call): 68.

## Out of time
- cut 2022-12-07: before 30% (79 of 262), after 26% (29 of 112). Holds.

## Organisations
- 335 organisations in the signals, 249 found as buyers in the corpus (225 exact name, 5 by name inside name, 19 by key words, 0 by national id); 86 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2019-04-08: Jalal-Abad Municipal Enterprise Vodokanal, KR Water Framework:Jalal-Abad Water II Sub-Project [Municipal Infrastructure; status Repaying; total cost ] (EBRD-47896-WG). [source](https://www.ebrd.com/home/work-with-us/projects/psd/47896.html)  
  **Predicted** If the EBRD discloses a project summary document for a state-sector project, expect the first works or goods tender notice (invitation for tenders, prequalification or proposals) quoting that EBRD project number on the ECEPP portal within 730 days. Window closes 2021-04-07.  
  **Happened** 2020-09-25, 536 days later: Simple, Jalal-Abad Municipal Enterprise Vodokanal, Kyrgyz Republic: Procurement of water meters and other equipment. [ecepp:12120119](https://ecepp.ebrd.com/delta/viewNotice.html?displayNoticeId=12120119)
- **Saw** 2019-09-10: Minskavtodorcentre RUE, Regional Bridges and M3 Road Rehabilitation [Transport; status Disbursing; total cost EUR 326,529,984.00] (EBRD-51090-WG). [source](https://www.ebrd.com/home/work-with-us/projects/psd/51090.html)  
  **Predicted** If the EBRD discloses a project summary document for a state-sector project, expect the first works or goods tender notice (invitation for tenders, prequalification or proposals) quoting that EBRD project number on the ECEPP portal within 730 days. Window closes 2021-09-09.  
  **Happened** 2020-08-05, 330 days later: Minskavtodorcentre RUE, Belarus: Rehabilitation of regional bridges (Tender 1). [ecepp:10832389](https://ecepp.ebrd.com/delta/viewNotice.html?displayNoticeId=10832389)
- **Saw** 2022-07-15: JSC Almaty Power Plants, GrCF2 W2 Almaty CHP Modernisation [Energy; status Repaying; total cost KZT 324,118,371,968.00] (EBRD-52821-WG). [source](https://www.ebrd.com/home/work-with-us/projects/psd/52821.html)  
  **Predicted** If the EBRD discloses a project summary document for a state-sector project, expect the first works or goods tender notice (invitation for tenders, prequalification or proposals) quoting that EBRD project number on the ECEPP portal within 730 days. Window closes 2024-07-14.  
  **Happened** 2022-10-27, 104 days later: JSC Almaty Power Plants, Kazakhstan: Modernisation of the Combined Heat and Power Plant 2 (CHP-2) in Almaty with conversion from coal to gas. [ecepp:22589464](https://ecepp.ebrd.com/delta/viewNotice.html?displayNoticeId=22589464)
- **Saw** 2024-02-26: Road Department Fund of the Ministry of Territorial Administration and Infrastructure of Republic of Armenia, North-South Corridor (Sisian-Kajaran) Road Project [Transport; status Disbursing; total cost EUR 447,000,000.00] (EBRD-51293-WG). [source](https://www.ebrd.com/home/work-with-us/projects/psd/51293.html)  
  **Predicted** If the EBRD discloses a project summary document for a state-sector project, expect the first works or goods tender notice (invitation for tenders, prequalification or proposals) quoting that EBRD project number on the ECEPP portal within 730 days. Window closes 2026-02-25.  
  **Happened** 2025-12-23, 666 days later: Road Department Fund of the Ministry of Territorial Administration and Infrastructure of Republic of Armenia, Armenia: Construction of 24-km Southern section of Sisian - Kajaran road. [ecepp:40303855](https://ecepp.ebrd.com/delta/viewNotice.html?displayNoticeId=40303855)
- **Saw** 2024-07-01: JSC "Pavlodar Tram Management Company", Pavlodar Tram Phase II [Municipal Infrastructure; status Cancelled; total cost EUR 15,900,000.00] (EBRD-55163-WG). [source](https://www.ebrd.com/home/work-with-us/projects/psd/55163.html)  
  **Predicted** If the EBRD discloses a project summary document for a state-sector project, expect the first works or goods tender notice (invitation for tenders, prequalification or proposals) quoting that EBRD project number on the ECEPP portal within 730 days. Window closes 2026-07-01.  
  **Happened** 2024-08-08, 38 days later: JSC "Pavlodar Tram Management Company", Kazakhstan: Procurement of up to 25 modern energy-efficient trams. [ecepp:31641866](https://ecepp.ebrd.com/delta/viewNotice.html?displayNoticeId=31641866)

Signals with no tender (false alarms): 2024-10-24 Ministry of Health of Mongolia (EBRD-55677-WG); 2022-11-22 Environmental and Social Information (EBRD-53923-WG); 2020-10-09 WATER AND SEWAGE COMPANY OF THE CITY OF BURGAS (EBRD-52115-WG).
Tenders with no signal (misses): [ted:825748-2026](https://ted.europa.eu/en/notice/-/detail/825748-2026) 2026-11-27; [ted:826730-2026](https://ted.europa.eu/en/notice/-/detail/826730-2026) 2026-11-27; [ted:826806-2026](https://ted.europa.eu/en/notice/-/detail/826806-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2015-07-27 to 2026-11-27; plus lab/corpus_extra/w4df-ecepp.jsonl (4166 tenders). Thresholds: lab/bench.py, top of file.
