# PARTIAL: South Africa: procurement plan lines on eTenders, medical

**Idea.** South African organs of state must publish a procurement plan on the national eTenders portal with the planned advert date of each purchase; the tender from the same body with the same rare words follows.
**Rule.** If a South African organ of state lists a medical purchase in its procurement plan, expect a tender from the same body with the same rare words within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** South Africa eTenders portal, Procurement Plans table (National Treasury)

**Verdict: PARTIAL.** fails: hit rate (9.5%, 95% interval 6.7% to 13% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 1.36 (95% interval 0.79 to 2.34) over a baseline of 7.0%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 513 in the file, 294 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 9.5%: 28 of 294 (95% interval 6.7% to 13%) |
| Baseline 1: same organisations, random days away from the signal's own window | 7.0% (organisation level; after the signal: 9.5%; n=294) |
| Baseline 2: matched organisations without the signal | 0.1% (258 control organisations) |
| Same organisations, same length of time just before the signal | 15% |
| Lift over random days | 1.36 (95% interval 0.79 to 2.34) |
| Lift over matched organisations | 40.71 (95% interval 3.82 to 433.69) |
| Lead time (signal to tender) | median 131.5 days; middle half 24.5 to 190.2; 71% at least 30 days ahead (n=28) |
| Real tenders in scope | 43404; caught 58 (0.1%); missed 43346 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 455 | 7.2% (33) | 0.1% (43 of 43404) | 1.69 |
| balanced | 365 | 294 | 9.5% (28) | 0.1% (58 of 43404) | 1.36 |
| wide | 540 | 281 | 12% (35) | 0.1% (67 of 43404) | 1.21 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 294 scoreable signals (need 30)
- FAIL **hit rate**: 9.5%, 95% interval 6.7% to 13% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.36 (95% interval 0.79 to 2.34) over a baseline of 7.0%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 40.71 (95% interval 3.82 to 433.69) over a baseline of 0.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 131.5 days (need 30)
- PASS **holds after the cut date**: cut 2024-05-16: before 7.5% (16 of 213), after 15% (12 of 81)

## Leakage
- Signals with any linked tender: 59. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (3.6%). Signals dated by an archive copy or an estimate: 513. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-05-16: before 7.5% (16 of 213), after 15% (12 of 81). Holds.

## Organisations
- 84 organisations in the signals, 83 found as buyers in the corpus (82 exact name, 1 by name inside name, 0 by key words, 0 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-09-08: Medical Research Council of South Africa, Good Clinical Practice (GCP) | planned advert 11/10/2021. [source](https://web.archive.org/web/20210908044713/https://www.etenders.gov.za/Home/ProcurementPlans)  
  **Predicted** If a South African organ of state lists a medical purchase in its procurement plan, expect a tender from the same body with the same rare words within 365 days. Window closes 2022-09-08.  
  **Happened** 2022-01-17, 131 days later: Medical Research Council of South Africa, PROVISION OF GOOD CLINICAL PRACTICE TRAINING SERVICES  . [etenders-za:14848](https://www.etenders.gov.za/Home/opportunities?id=1&tender=14848)
- **Saw** 2023-04-25: South African Revenue Service, Provision of Medical Surveillance, Immunization and related services | planned advert 11/00/23. [source](https://web.archive.org/web/20230425080500/https://www.etenders.gov.za/Home/ProcurementPlans)  
  **Predicted** If a South African organ of state lists a medical purchase in its procurement plan, expect a tender from the same body with the same rare words within 365 days. Window closes 2024-04-24.  
  **Happened** 2023-12-14, 233 days later: South African Revenue Service, Provision of Medical Surveillance, Immunization and related services. [etenders-za:77481](https://www.etenders.gov.za/Home/opportunities?id=1&tender=77481)
- **Saw** 2024-05-16: Free State - Health, Placement (Hiring) of infusion and syringe pumps. | planned advert 2024/09/20. [source](https://web.archive.org/web/20240516162410/https://www.etenders.gov.za/Home/ProcurementPlans)  
  **Predicted** If a South African organ of state lists a medical purchase in its procurement plan, expect a tender from the same body with the same rare words within 365 days. Window closes 2025-05-16.  
  **Happened** 2024-11-22, 190 days later: Free State - Health, THE PLACEMENT OF VOLUMETRIC INFUSION PUMPS AND SYRINGE DRIVERS WHICH INCLUDES THE SUPPLY, DELIVERY, TESTING, DEMONSTRATION, TRAINING, COMMISSIONING, A FULLY COMPREHENSIVE MAINTENANCE CONTRACT AND SUPPLY AND DELIVERY OF CONSUMABLES FOR UNIVERSITAS ACADEMIC HOSPITAL(UAH) IN THE FREE STATE DEPARTMENT O. [etenders-za:109102](https://www.etenders.gov.za/Home/opportunities?id=1&tender=109102)
- **Saw** 2024-07-21: Tygerburg Hospital, TBH 203/2024 – FOR THE SUPPLY, DELIVERY, INSTALLATION, DEMONSTRATION AND COMMISSIONING ENT NAVIGATION SYSTEM FOR USE IN THE ENT THEATRE (B1 I/J) AT TYGERBERG HOSPITAL. | planned advert 2024/07/23. [source](https://web.archive.org/web/20240721004037/https://www.etenders.gov.za/Home/ProcurementPlans)  
  **Predicted** If a South African organ of state lists a medical purchase in its procurement plan, expect a tender from the same body with the same rare words within 365 days. Window closes 2025-07-21.  
  **Happened** 2024-07-31, 10 days later: Tygerburg Hospital, TBH 203/2024: FOR THE SUPPLY, DELIVERY, INSTALLATION, DEMONSTRATION AND COMMISSIONING OF AN ENT NAVIGATION SYSTEM FOR USE IN THE ENT THEATRE (B1 I/J) AT TYGERBERG HOSPITAL. [etenders-za:97046](https://www.etenders.gov.za/Home/opportunities?id=1&tender=97046)
- **Saw** 2025-11-12: Limpopo - Sport Arts and culture, 3-year Term Contract-Emergency Medical Services | planned advert 2025/10/24. [source](https://web.archive.org/web/20251112194104/https://www.etenders.gov.za/Home/ProcurementPlans)  
  **Predicted** If a South African organ of state lists a medical purchase in its procurement plan, expect a tender from the same body with the same rare words within 365 days. Window closes 2026-11-12.  
  **Happened** 2025-12-02, 20 days later: Limpopo - Sport Arts and culture, ADDENDUM : THE APPOINTMENT OF THE SERVICE PROVIDERS TO PROVIDE THE SERVICES FOR EMERGENCY MEDICAL SERVICES TO LIMPOPO DEPARTMENT OF SPORT, ARTS AND CULTURE AS AND WHEN REQUIRED FOR A PERIOD OF THREE YEARS.. [etenders-za:142408](https://www.etenders.gov.za/Home/opportunities?id=1&tender=142408)

Signals with no tender (false alarms): 2021-07-27 Ditsobotla Local Municipality; 2023-03-15 Eastern Cape - Health; 2024-05-16 North West - Department of Health.
Tenders with no signal (misses): [etenders-za:180244](https://www.etenders.gov.za/Home/opportunities?id=1&tender=180244) 2026-11-28; [etenders-za:180426](https://www.etenders.gov.za/Home/opportunities?id=1&tender=180426) 2026-11-28; [etenders-za:179565](https://www.etenders.gov.za/Home/opportunities?id=1&tender=179565) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-08 to 2026-11-28; plus lab/corpus_extra/w4pw-za-etenders.jsonl (156073 tenders). Thresholds: lab/bench.py, top of file.
