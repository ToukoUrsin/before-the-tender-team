# PARTIAL: South Africa: procurement plan lines on eTenders, it

**Idea.** South African organs of state must publish a procurement plan on the national eTenders portal with the planned advert date of each purchase; the tender from the same body with the same rare words follows.
**Rule.** If a South African organ of state lists a it purchase in its procurement plan, expect a tender from the same body with the same rare words within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** South Africa eTenders portal, Procurement Plans table (National Treasury)

**Verdict: PARTIAL.** fails: hit rate (9.5%, 95% interval 8.0% to 11% (lower end must reach 10%))

| | |
|---|---|
| Signals | 2988 in the file, 1157 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 9.5%: 110 of 1157 (95% interval 8.0% to 11%) |
| Baseline 1: same organisations, random days away from the signal's own window | 4.9% (organisation level; after the signal: 9.5%; n=1157) |
| Baseline 2: matched organisations without the signal | 1.3% (370 control organisations) |
| Same organisations, same length of time just before the signal | 12% |
| Lift over random days | 1.94 (95% interval 1.43 to 2.65) |
| Lift over matched organisations | 7.04 (95% interval 4.17 to 11.87) |
| Lead time (signal to tender) | median 93.0 days; middle half 26.2 to 204.0; 73% at least 30 days ahead (n=110) |
| Real tenders in scope | 80387; caught 310 (0.4%); missed 80077 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 2405 | 6.2% (149) | 0.3% (227 of 80387) | 2.44 |
| balanced | 365 | 1157 | 9.5% (110) | 0.4% (310 of 80387) | 1.94 |
| wide | 540 | 1038 | 11% (114) | 0.4% (337 of 80387) | 1.77 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1157 scoreable signals (need 30)
- FAIL **hit rate**: 9.5%, 95% interval 8.0% to 11% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 1.94 (95% interval 1.43 to 2.65) over a baseline of 4.9%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 7.04 (95% interval 4.17 to 11.87) over a baseline of 1.3%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 93.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-07-21: before 10% (88 of 843), after 7.0% (22 of 314)

## Leakage
- Signals with any linked tender: 228. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 14 (13%). Signals dated by an archive copy or an estimate: 2988. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-07-21: before 10% (88 of 843), after 7.0% (22 of 314). Holds.

## Organisations
- 329 organisations in the signals, 328 found as buyers in the corpus (325 exact name, 3 by name inside name, 0 by key words, 0 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-05-12: Oudtshoorn Municipality, RE- ADVERTISED RFQ 02/04/2022: REQUEST FOR QUOTATION FOR PROVISION OF SERVICE PROVIDER FOR LEARNER LICENCE FOR 100 YOUTH FROM ALL AREAS OF THE GREATER OUDTSHOORN MUNICIPAL AREA | planned advert 5/9/2022 1. [source](https://web.archive.org/web/20220512100601/https://www.etenders.gov.za/Home/ProcurementPlans)  
  **Predicted** If a South African organ of state lists a it purchase in its procurement plan, expect a tender from the same body with the same rare words within 365 days. Window closes 2023-05-12.  
  **Happened** 2022-05-17, 5 days later: Oudtshoorn Municipality, RE- ADVERTISED RFQ 02/04/2022: REQUEST FOR QUOTATION FOR PROVISION OF SERVICE PROVIDER FOR LEARNER LICENCE FOR 100 YOUTH FROM ALL AREAS OF THE GREATER OUDTSHOORN MUNICIPAL AREA. [etenders-za:21787](https://www.etenders.gov.za/Home/opportunities?id=1&tender=21787)
- **Saw** 2022-05-12: Financial Intelligence Centre, New Laptops | planned advert 6/15/2022 . [source](https://web.archive.org/web/20220512100601/https://www.etenders.gov.za/Home/ProcurementPlans)  
  **Predicted** If a South African organ of state lists a it purchase in its procurement plan, expect a tender from the same body with the same rare words within 365 days. Window closes 2023-05-12.  
  **Happened** 2023-03-02, 294 days later: Financial Intelligence Centre, THE FINANCIAL INTELLIGENCE CENTRE INTENDS TO APPOINT A SERVICE PROVIDER TO SUPPLY, MAINTAIN AND REPAIR LAPTOPS FOR A PERIOD OF THIRTY-SIX (36) MONTHS.. [etenders-za:47885](https://www.etenders.gov.za/Home/opportunities?id=1&tender=47885)
- **Saw** 2023-03-15: Limpopo - Economic Development Environment & Tourism, Repair and maintenance of Air Quality Monitoring Networks | planned advert 13/00/22. [source](https://web.archive.org/web/20230315013822/https://www.etenders.gov.za/Home/ProcurementPlans)  
  **Predicted** If a South African organ of state lists a it purchase in its procurement plan, expect a tender from the same body with the same rare words within 365 days. Window closes 2024-03-14.  
  **Happened** 2023-06-15, 92 days later: Limpopo - Economic Development Environment & Tourism, Appointment of a Service Provider to conduct Macro-and Micro -scale siting of stations and to develop a strategy for optimization of Provincial Ambient Air Quality Monitoring Network for a Period of Six (6) Months . [etenders-za:57798](https://www.etenders.gov.za/Home/opportunities?id=1&tender=57798)
- **Saw** 2023-04-19: Public Protector South Africa, Procurement of Enterprise Resource Planning System (ERP) system including three (3) years maintenance plan | planned advert 15/00/23. [source](https://web.archive.org/web/20230419054919/https://www.etenders.gov.za/Home/ProcurementPlans)  
  **Predicted** If a South African organ of state lists a it purchase in its procurement plan, expect a tender from the same body with the same rare words within 365 days. Window closes 2024-04-18.  
  **Happened** 2023-11-09, 204 days later: Public Protector South Africa, Appointment of the service provider for the provision, customisation, and implementation of an Enterprise Resource Planning (ERP) system that will assist Finance, Human Resource Management (HRM), Payroll, Supply Chain Management (SCM) and Assets Management with a single view to manage all the daily . [etenders-za:73402](https://www.etenders.gov.za/Home/opportunities?id=1&tender=73402)
- **Saw** 2024-09-27: Nkangala District Municipality, Comprehensive Procurement of ICT Software Solutions | planned advert 2024/08/30. [source](https://web.archive.org/web/20240927083320/https://www.etenders.gov.za/Home/ProcurementPlans)  
  **Predicted** If a South African organ of state lists a it purchase in its procurement plan, expect a tender from the same body with the same rare words within 365 days. Window closes 2025-09-27.  
  **Happened** 2024-10-23, 26 days later: Nkangala District Municipality, APPOINTMENT OF SUITABLE SERVICE PROVIDERS FOR THE COMPREHENSIVE PROCUREMENT OF ICT SOFTWARE SOLUTIONS FOR NKANGALA DISTRICT MUNICIPALITY FOR A PERIOD OF THREE (03) YEARS (AS AND WHEN REQUIRED). [etenders-za:105807](https://www.etenders.gov.za/Home/opportunities?id=1&tender=105807)

Signals with no tender (false alarms): 2021-07-27 Stellenbosch Municipality; 2023-03-15 Trans-Caledon Tunnel Authority; 2024-05-16 Education, Training and Development Practices SETA.
Tenders with no signal (misses): [etenders-za:180244](https://www.etenders.gov.za/Home/opportunities?id=1&tender=180244) 2026-11-28; [etenders-za:180426](https://www.etenders.gov.za/Home/opportunities?id=1&tender=180426) 2026-11-28; [etenders-za:179565](https://www.etenders.gov.za/Home/opportunities?id=1&tender=179565) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-08 to 2026-11-28; plus lab/corpus_extra/w4pw-za-etenders.jsonl (156073 tenders). Thresholds: lab/bench.py, top of file.
