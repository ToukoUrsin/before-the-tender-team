# PARTIAL: South Africa: procurement plan lines on eTenders, lab

**Idea.** South African organs of state must publish a procurement plan on the national eTenders portal with the planned advert date of each purchase; the tender from the same body with the same rare words follows.
**Rule.** If a South African organ of state lists a lab purchase in its procurement plan, expect a tender from the same body with the same rare words within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** South Africa eTenders portal, Procurement Plans table (National Treasury)

**Verdict: PARTIAL.** fails: hit rate (13%, 95% interval 8.1% to 21% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 1.49 (95% interval 0.71 to 3.13) over a baseline of 8.7%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2025-05-25: before 14% (13 of 95), after 11% (2 of 19))

| | |
|---|---|
| Signals | 251 in the file, 114 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 13%: 15 of 114 (95% interval 8.1% to 21%) |
| Baseline 1: same organisations, random days away from the signal's own window | 8.7% (organisation level; after the signal: 13%; n=114) |
| Baseline 2: matched organisations without the signal | 1.4% (210 control organisations) |
| Same organisations, same length of time just before the signal | 26% |
| Lift over random days | 1.49 (95% interval 0.71 to 3.13) |
| Lift over matched organisations | 7.38 (95% interval 1.79 to 30.47) |
| Lead time (signal to tender) | median 51.0 days; middle half 21.5 to 139.5; 67% at least 30 days ahead (n=15) |
| Real tenders in scope | 50011; caught 33 (0.1%); missed 49978 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 174 | 9.8% (17) | 0.1% (27 of 50011) | 2.07 |
| balanced | 365 | 114 | 13% (15) | 0.1% (33 of 50011) | 1.49 |
| wide | 540 | 97 | 14% (14) | 0.1% (35 of 50011) | 1.12 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 114 scoreable signals (need 30)
- FAIL **hit rate**: 13%, 95% interval 8.1% to 21% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.49 (95% interval 0.71 to 3.13) over a baseline of 8.7%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 7.38 (95% interval 1.79 to 30.47) over a baseline of 1.4%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 51.0 days (need 30)
- FAIL **holds after the cut date**: cut 2025-05-25: before 14% (13 of 95), after 11% (2 of 19)

## Leakage
- Signals with any linked tender: 24. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 2 (13%). Signals dated by an archive copy or an estimate: 251. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-05-25: before 14% (13 of 95), after 11% (2 of 19). Does not hold.

## Organisations
- 69 organisations in the signals, 69 found as buyers in the corpus (69 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-09-08: Medical Research Council of South Africa, Triple quadrupole mass spectrometer | planned advert 11/10/2021. [source](https://web.archive.org/web/20210908044713/https://www.etenders.gov.za/Home/ProcurementPlans)  
  **Predicted** If a South African organ of state lists a lab purchase in its procurement plan, expect a tender from the same body with the same rare words within 365 days. Window closes 2022-09-08.  
  **Happened** 2022-01-14, 128 days later: Medical Research Council of South Africa, Supply, Delivery and Installation of an Ultra-High Pressure Liquid Chromatograph coupled to a Triple Quadrupole Mass Spectrometer. [etenders-za:14764](https://www.etenders.gov.za/Home/opportunities?id=1&tender=14764)
- **Saw** 2021-12-04: ESKOM, Supply & delivery of a chromatographer analyzer | planned advert 1/17/2022 . [source](https://web.archive.org/web/20211204005527/https://www.etenders.gov.za/Home/ProcurementPlans)  
  **Predicted** If a South African organ of state lists a lab purchase in its procurement plan, expect a tender from the same body with the same rare words within 365 days. Window closes 2022-12-04.  
  **Happened** 2022-01-24, 51 days later: ESKOM, THE SUPPLY AND DELIVERY OF AN ION CHROMATOGRAPHER ANALYZER FORKOEBERG OPERATING UNIT. [etenders-za:15520](https://www.etenders.gov.za/Home/opportunities?id=1&tender=15520)
- **Saw** 2022-06-10: Cape Winelands District Municipality, RENDERING OF LABORATORY TEST SERVICES FOR CIVIL ENGINEERING ROAD WORKS FOR THE PERIOD ENDING 30 JUNE 2025 | planned advert 5/27/2022 . [source](https://web.archive.org/web/20220610103735/https://www.etenders.gov.za/Home/ProcurementPlans)  
  **Predicted** If a South African organ of state lists a lab purchase in its procurement plan, expect a tender from the same body with the same rare words within 365 days. Window closes 2023-06-10.  
  **Happened** 2022-06-24, 14 days later: Cape Winelands District Municipality, RENDERING OF LABORATORY TEST SERVICES FOR CIVIL ENGINEERING ROAD WORKS FOR THE PERIOD ENDING 30 JUNE 2025. [etenders-za:24735](https://www.etenders.gov.za/Home/opportunities?id=1&tender=24735)
- **Saw** 2022-06-16: George Municipality, SUPPLY AND DELIVERY OF LABORATORY CONSUMABLES, NON-INVENTORY ITEMS AND PERSONAL PROTECTIVE EQUIPMENT (PPE) FOR A PERIOD OF THREE (3) YEARS FROM DATE OF APPOINTMENT. | planned advert 6/17/2022 . [source](https://web.archive.org/web/20220616041935/https://www.etenders.gov.za/Home/ProcurementPlans)  
  **Predicted** If a South African organ of state lists a lab purchase in its procurement plan, expect a tender from the same body with the same rare words within 365 days. Window closes 2023-06-16.  
  **Happened** 2022-06-21, 5 days later: George Municipality, SUPPLY AND DELIVERY OF LABORATORY CONSUMABLES, NON-INVENTORY ITEMS AND PERSONAL PROTECTIVE EQUIPMENT (PPE) FOR A PERIOD OF THREE (3) YEARS FROM DATE OF APPOINTMENT.. [etenders-za:24359](https://www.etenders.gov.za/Home/opportunities?id=1&tender=24359)
- **Saw** 2024-05-16: ESKOM, Supply, Installation, Commissioning, and training of benchtop ICP- Optical Emission Spectrometer for Lethabo Power Station. | planned advert 2024/01/22. [source](https://web.archive.org/web/20240516162410/https://www.etenders.gov.za/Home/ProcurementPlans)  
  **Predicted** If a South African organ of state lists a lab purchase in its procurement plan, expect a tender from the same body with the same rare words within 365 days. Window closes 2025-05-16.  
  **Happened** 2024-10-18, 155 days later: ESKOM, Regret Letter and Award Letter for Supply, Installation, Commissioning and Training of Benchtop
ICP- Optical Emission Spectrometer for Lethabo Power Station.. [etenders-za:105277](https://www.etenders.gov.za/Home/opportunities?id=1&tender=105277)

Signals with no tender (false alarms): 2021-09-08 Medical Research Council of South Africa; 2023-04-19 Free State - Education; 2025-05-25 Medical Research Council of South Africa.
Tenders with no signal (misses): [etenders-za:180244](https://www.etenders.gov.za/Home/opportunities?id=1&tender=180244) 2026-11-28; [etenders-za:180135](https://www.etenders.gov.za/Home/opportunities?id=1&tender=180135) 2026-11-27; [etenders-za:180140](https://www.etenders.gov.za/Home/opportunities?id=1&tender=180140) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-08 to 2026-11-28; plus lab/corpus_extra/w4pw-za-etenders.jsonl (156073 tenders). Thresholds: lab/bench.py, top of file.
