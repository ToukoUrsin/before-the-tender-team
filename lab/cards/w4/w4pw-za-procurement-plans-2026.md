# PARTIAL: South Africa: procurement plan lines on eTenders first seen in 2026 (180-day window)

**Idea.** South African organs of state must publish a procurement plan on the national eTenders portal with the planned advert date of each purchase; the tender from the same body with the same rare words follows.
**Rule.** If a South African organ of state lists a purchase in its procurement plan on eTenders, expect a tender from the same body whose text has the same two or three rarest words of the plan line within 180 days of the day we first saw the line.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** South Africa eTenders portal, Procurement Plans table (National Treasury)

**Verdict: PARTIAL.** fails: hit rate (6.1%, 95% interval 5.6% to 6.5% (lower end must reach 10%))

| | |
|---|---|
| Signals | 16681 in the file, 10857 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 6.1%: 660 of 10857 (95% interval 5.6% to 6.5%) |
| Baseline 1: same organisations, random days away from the signal's own window | 2.9% (organisation level; after the signal: 6.1%; n=10857) |
| Baseline 2: matched organisations without the signal | 0.5% (375 control organisations) |
| Same organisations, same length of time just before the signal | 4.8% |
| Lift over random days | 2.12 (95% interval 1.86 to 2.42) |
| Lift over matched organisations | 12.16 (95% interval 9.24 to 16.02) |
| Lead time (signal to tender) | median 64.5 days; middle half 25.0 to 92.5; 71% at least 30 days ahead (n=660) |
| Real tenders in scope | 14529; caught 1468 (10%); missed 13061 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 60 | 15875 | 3.5% (554) | 5.6% (816 of 14529) | 1.80 |
| balanced | 120 | 10857 | 6.1% (660) | 10% (1468 of 14529) | 2.12 |
| wide | 180 | 10857 | 8.6% (937) | 14% (2080 of 14529) | 2.26 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 10857 scoreable signals (need 30)
- FAIL **hit rate**: 6.1%, 95% interval 5.6% to 6.5% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.12 (95% interval 1.86 to 2.42) over a baseline of 2.9%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 12.16 (95% interval 9.24 to 16.02) over a baseline of 0.5%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 64.5 days (need 30)
- PASS **holds after the cut date**: cut 2026-03-08: before 5.9% (35 of 588), after 6.1% (625 of 10269)

## Leakage
- Signals with any linked tender: 1295. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 42 (6.4%). Signals dated by an archive copy or an estimate: 16681. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-03-08: before 5.9% (35 of 588), after 6.1% (625 of 10269). Holds.

## Organisations
- 352 organisations in the signals, 349 found as buyers in the corpus (348 exact name, 1 by name inside name, 0 by key words, 0 by national id); 3 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2026-03-08: Kwazulu Natal - Economic Development, Tourism and Environ Affairs, Appointment Of A Service Provider To Install, Maintain And Commission Solar Pv Mandeni Youth Centre | planned advert 2026/02/15. [source](https://web.archive.org/web/20260308140031/https://www.etenders.gov.za/Home/ProcurementPlans)  
  **Predicted** If a South African organ of state lists a purchase in its procurement plan on eTenders, expect a tender from the same body whose text has the same two or three rarest words of the plan line within 180 days of the day we first saw the line. Window closes 2026-07-06.  
  **Happened** 2026-06-08, 92 days later: Kwazulu Natal - Economic Development, Tourism and Environ Affairs, APPOINTMENT OF A SERVICE PROVIDER  TO DESIGN, SUPPLY, DELIVER , INSTALL AND COMMISSION 30KWP GRID TEID SOLAR PHOTOVOLTAIC  SYSYTEM AT MANDENI YOUTH ENTERPRISE PARK FOR A PERIOD OF 6 MONTHS.. [etenders-za:158426](https://www.etenders.gov.za/Home/opportunities?id=1&tender=158426)
- **Saw** 2026-03-08: National Youth Development Agency, THE APPOINTMENT OF IMPLEMENTING PARTNERS TO IMPLEMENT THE NATIONAL YOUTH SERVICE (NYS) PHASE V (5) UNDER THE PRESIDENTIAL YOUTH EMPLOYMENT INTERVENTION (PYEI) FOR A PERIOD OF TWELVE (12) MONTHS, WITH A POSSIBLE EXTENSION | planned advert 2026/03/10. [source](https://web.archive.org/web/20260308140031/https://www.etenders.gov.za/Home/ProcurementPlans)  
  **Predicted** If a South African organ of state lists a purchase in its procurement plan on eTenders, expect a tender from the same body whose text has the same two or three rarest words of the plan line within 180 days of the day we first saw the line. Window closes 2026-07-06.  
  **Happened** 2026-03-16, 8 days later: National Youth Development Agency, THE APPOINTMENT OF A PANEL OF IMPLEMENTING PARTNERS TO IMPLEMENT THE NATIONAL YOUTH SERVICE (NYS) PHASE V (5) UNDER THE PRESIDENTIAL YOUTH EMPLOYMENT INTERVENTION (PYEI) FOR A PERIOD OF TWELVE (12) MONTHS, WITH A POSSIBLE EXTENSION OF TWO (2) FURTHER PERIODS OF TWELVE (12) MONTHS EACH.. [etenders-za:150994](https://www.etenders.gov.za/Home/opportunities?id=1&tender=150994)
- **Saw** 2026-05-15: Free State - Public Works, PANEL OF SECURITY SERVICE PROVIDERS (GRADED SECURITY OFFICERS WILL BE CONSIDERED) ON “AS AND WHEN BASIS” FOR A PERIOD OF FIVE (5) YEARS | planned advert 2026/06/05. [source](https://web.archive.org/web/20260515111818/https://www.etenders.gov.za/Home/ProcurementPlans)  
  **Predicted** If a South African organ of state lists a purchase in its procurement plan on eTenders, expect a tender from the same body whose text has the same two or three rarest words of the plan line within 180 days of the day we first saw the line. Window closes 2026-09-12.  
  **Happened** 2026-07-18, 64 days later: Free State - Public Works, APPOINTMENT OF SUITABLY QUALIFIED, REGISTERED SECURITY COMPANIES ON A PANEL OF SECURITY SERVICE PROVIDERS (ONLY GRADED SECURITY OFFICERS WILL BE CONSIDERED) ON “AS AND WHEN BASIS” FOR A PERIOD OF THREE (03) YEARS BY THE DEPARTMENT OF PUBLIC WORKS AND INFRASTRUCTURE. [etenders-za:162783](https://www.etenders.gov.za/Home/opportunities?id=1&tender=162783)
- **Saw** 2026-05-15: Social Development, Cleaning services: 3 years | planned advert 2026/05/15. [source](https://web.archive.org/web/20260515111818/https://www.etenders.gov.za/Home/ProcurementPlans)  
  **Predicted** If a South African organ of state lists a purchase in its procurement plan on eTenders, expect a tender from the same body whose text has the same two or three rarest words of the plan line within 180 days of the day we first saw the line. Window closes 2026-09-12.  
  **Happened** 2026-06-09, 25 days later: Eastern Cape - Social Development and Special Programmes, APPOINTMENT OF SERVICE PROVIDER FOR THE PROVISION OF CLEANING AND HYGIENIC SERVICES AT ENKUSELWENI CHILD AND YOUTH CARE CENTRE IN NELSON MANDELA METRO FOR A PERIOD OF 3 YEARS. [etenders-za:158613](https://www.etenders.gov.za/Home/opportunities?id=1&tender=158613)
- **Saw** 2026-05-15: Transport, Guarding Services for a period of 3 years | planned advert 2026/03/30. [source](https://web.archive.org/web/20260515111818/https://www.etenders.gov.za/Home/ProcurementPlans)  
  **Predicted** If a South African organ of state lists a purchase in its procurement plan on eTenders, expect a tender from the same body whose text has the same two or three rarest words of the plan line within 180 days of the day we first saw the line. Window closes 2026-09-12.  
  **Happened** 2026-09-02, 110 days later: Transport, APPOINTMENT OF A SERVICE PROVIDER/CONSULTANT TO RENDER GUARDING SECURITY SERVICES FOR THE DEPARTMENT OF TRANSPORT FOR A PERIOD OF 36 MONTHS

. [etenders-za:168762](https://www.etenders.gov.za/Home/opportunities?id=1&tender=168762)

Signals with no tender (false alarms): 2026-01-12 Limpopo - Economic Development Environment & Tourism; 2026-05-15 North West - Department of Social Development; 2026-05-15 Department of Rural Development & Land Reform.
Tenders with no signal (misses): [etenders-za:180244](https://www.etenders.gov.za/Home/opportunities?id=1&tender=180244) 2026-11-28; [etenders-za:180426](https://www.etenders.gov.za/Home/opportunities?id=1&tender=180426) 2026-11-28; [etenders-za:179565](https://www.etenders.gov.za/Home/opportunities?id=1&tender=179565) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-08 to 2026-11-28; plus lab/corpus_extra/w4pw-za-etenders.jsonl (156073 tenders). Thresholds: lab/bench.py, top of file.
