# PARTIAL: South Africa: procurement plan lines on eTenders, transport

**Idea.** South African organs of state must publish a procurement plan on the national eTenders portal with the planned advert date of each purchase; the tender from the same body with the same rare words follows.
**Rule.** If a South African organ of state lists a transport purchase in its procurement plan, expect a tender from the same body with the same rare words within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** South Africa eTenders portal, Procurement Plans table (National Treasury)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.40 (95% interval 1.08 to 1.81) over a baseline of 9.6%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2025-05-25: before 14% (103 of 720), after 10% (22 of 213))

| | |
|---|---|
| Signals | 2119 in the file, 933 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 13%: 125 of 933 (95% interval 11% to 16%) |
| Baseline 1: same organisations, random days away from the signal's own window | 9.6% (organisation level; after the signal: 13%; n=933) |
| Baseline 2: matched organisations without the signal | 1.1% (401 control organisations) |
| Same organisations, same length of time just before the signal | 19% |
| Lift over random days | 1.40 (95% interval 1.08 to 1.81) |
| Lift over matched organisations | 11.73 (95% interval 6.32 to 21.75) |
| Lead time (signal to tender) | median 90.0 days; middle half 28.0 to 203.0; 72% at least 30 days ahead (n=125) |
| Real tenders in scope | 70757; caught 322 (0.5%); missed 70435 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 1550 | 8.9% (138) | 0.3% (231 of 70757) | 1.85 |
| balanced | 365 | 933 | 13% (125) | 0.5% (322 of 70757) | 1.40 |
| wide | 540 | 735 | 16% (118) | 0.5% (363 of 70757) | 1.42 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 933 scoreable signals (need 30)
- PASS **hit rate**: 13%, 95% interval 11% to 16% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.40 (95% interval 1.08 to 1.81) over a baseline of 9.6%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 11.73 (95% interval 6.32 to 21.75) over a baseline of 1.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 90.0 days (need 30)
- FAIL **holds after the cut date**: cut 2025-05-25: before 14% (103 of 720), after 10% (22 of 213)

## Leakage
- Signals with any linked tender: 217. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 10 (8.0%). Signals dated by an archive copy or an estimate: 2119. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-05-25: before 14% (103 of 720), after 10% (22 of 213). Does not hold.

## Organisations
- 267 organisations in the signals, 267 found as buyers in the corpus (264 exact name, 3 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-11-11: Dannhauser Local Municipality, Supply and delivery of tractor | planned advert 7/8/2021 1. [source](https://web.archive.org/web/20211111151829/https://www.etenders.gov.za/Home/ProcurementPlans)  
  **Predicted** If a South African organ of state lists a transport purchase in its procurement plan, expect a tender from the same body with the same rare words within 365 days. Window closes 2022-11-11.  
  **Happened** 2022-06-02, 203 days later: Dannhauser Local Municipality, RE-ADVERT FOR SUPPLY AND DELIVERY OF TRACTOR. [etenders-za:22961](https://www.etenders.gov.za/Home/opportunities?id=1&tender=22961)
- **Saw** 2022-06-16: Office of the Pension Funds Adjudicator, Travel management services | planned advert 9/2/2022 1. [source](https://web.archive.org/web/20220616041935/https://www.etenders.gov.za/Home/ProcurementPlans)  
  **Predicted** If a South African organ of state lists a transport purchase in its procurement plan, expect a tender from the same body with the same rare words within 365 days. Window closes 2023-06-16.  
  **Happened** 2022-09-14, 90 days later: Office of the Pension Funds Adjudicator, Travel Management services. [etenders-za:33096](https://www.etenders.gov.za/Home/opportunities?id=1&tender=33096)
- **Saw** 2023-04-19: Basic Education, Appointment of a service provider or a consortium of service providers to train Teachers, Subject Advisors, School Management Teams (SMTs), locally appointed coaches in the systemic improvement of reading and numeracy in | planned advert 28/00/23. [source](https://web.archive.org/web/20230419054919/https://www.etenders.gov.za/Home/ProcurementPlans)  
  **Predicted** If a South African organ of state lists a transport purchase in its procurement plan, expect a tender from the same body with the same rare words within 365 days. Window closes 2024-04-18.  
  **Happened** 2023-04-27, 8 days later: Basic Education, Appointment of a service provider/ consortium of service providers to train Teachers, Subject Advisors, School Management Teams (SMTs), locally appointed Coaches in Systemic Improvement of reading and numeracy in the Foundation Phase. [etenders-za:52841](https://www.etenders.gov.za/Home/opportunities?id=1&tender=52841)
- **Saw** 2025-05-28: Water and Sanitation, DWS 68: Provision of travel reservation services for a period of 36 months. | planned advert 4/21/2025 . [source](https://web.archive.org/web/20250528112722/https://www.etenders.gov.za/Home/ProcurementPlans)  
  **Predicted** If a South African organ of state lists a transport purchase in its procurement plan, expect a tender from the same body with the same rare words within 365 days. Window closes 2026-05-28.  
  **Happened** 2025-06-25, 28 days later: Water and Sanitation, APPOINTMENT OF A SERVICE PROVIDER TO RENDER TRAVEL RESERVATION SERVICES FOR THE DEPARMTMENT OF WATER AND SANITATION KWAZULU NATAL PROVINCIAL OFFICE FOR A PERIOD OF 36 MONTHS. [etenders-za:126057](https://www.etenders.gov.za/Home/opportunities?id=1&tender=126057)
- **Saw** 2025-11-12: Passenger Rail Agency of South Africa, The Design, Manufacture, Delivery, Off-Loading, Installation, Testing and Commissioning, Training and Maintenance of Rolling Stock Mobile Wheel Lathe machines for PRASA new trains over a period of 18 months | planned advert 2025/04/15. [source](https://web.archive.org/web/20251112194104/https://www.etenders.gov.za/Home/ProcurementPlans)  
  **Predicted** If a South African organ of state lists a transport purchase in its procurement plan, expect a tender from the same body with the same rare words within 365 days. Window closes 2026-11-12.  
  **Happened** 2026-08-07, 268 days later: Passenger Rail Agency of South Africa, RE-ADVERT: APPOINTMENT OF A SERVICE PROVIDER FOR THE DESIGN, MANUFACTURE, DELIVERY, OFF-LOAD, INSTALLATION, TEST AND COMMISSIONING, TRAINING AND MAINTENANCE OF THREE (3) ROLLING STOCK MOBILE WHEEL LATHE MACHINES FOR PRASA NEW TRAINS. [etenders-za:165130](https://www.etenders.gov.za/Home/opportunities?id=1&tender=165130)

Signals with no tender (false alarms): 2021-07-27 Railway Safety Regulator; 2023-03-15 Northern Cape - Roads and Public works; 2025-05-25 Free State - Public Works and Infrastructure..
Tenders with no signal (misses): [etenders-za:180244](https://www.etenders.gov.za/Home/opportunities?id=1&tender=180244) 2026-11-28; [etenders-za:180426](https://www.etenders.gov.za/Home/opportunities?id=1&tender=180426) 2026-11-28; [etenders-za:179834](https://www.etenders.gov.za/Home/opportunities?id=1&tender=179834) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-08 to 2026-11-28; plus lab/corpus_extra/w4pw-za-etenders.jsonl (156073 tenders). Thresholds: lab/bench.py, top of file.
