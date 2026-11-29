# PROVEN: South Africa: procurement plan lines on eTenders, energy

**Idea.** South African organs of state must publish a procurement plan on the national eTenders portal with the planned advert date of each purchase; the tender from the same body with the same rare words follows.
**Rule.** If a South African organ of state lists a energy purchase in its procurement plan, expect a tender from the same body with the same rare words within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** South Africa eTenders portal, Procurement Plans table (National Treasury)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 1692 in the file, 892 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 24%: 214 of 892 (95% interval 21% to 27%) |
| Baseline 1: same organisations, random days away from the signal's own window | 13% (organisation level; after the signal: 24%; n=892) |
| Baseline 2: matched organisations without the signal | 1.5% (382 control organisations) |
| Same organisations, same length of time just before the signal | 34% |
| Lift over random days | 1.85 (95% interval 1.51 to 2.28) |
| Lift over matched organisations | 15.43 (95% interval 9.04 to 26.34) |
| Lead time (signal to tender) | median 107.0 days; middle half 22.2 to 222.2; 71% at least 30 days ahead (n=214) |
| Real tenders in scope | 62954; caught 616 (1.0%); missed 62338 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 1308 | 13% (167) | 0.6% (399 of 62954) | 1.87 |
| balanced | 365 | 892 | 24% (214) | 1.0% (616 of 62954) | 1.85 |
| wide | 540 | 749 | 26% (197) | 1.2% (730 of 62954) | 1.77 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 892 scoreable signals (need 30)
- PASS **hit rate**: 24%, 95% interval 21% to 27% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 1.85 (95% interval 1.51 to 2.28) over a baseline of 13%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 15.43 (95% interval 9.04 to 26.34) over a baseline of 1.5%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 107.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-05-21: before 24% (152 of 624), after 23% (62 of 268)

## Leakage
- Signals with any linked tender: 311. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 22 (10%). Signals dated by an archive copy or an estimate: 1692. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-05-21: before 24% (152 of 624), after 23% (62 of 268). Holds.

## Organisations
- 182 organisations in the signals, 182 found as buyers in the corpus (177 exact name, 5 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-05-12: ESKOM, Supply and delivery of various Valves to Medupi Power Station | planned advert 5/10/2022 . [source](https://web.archive.org/web/20220512100601/https://www.etenders.gov.za/Home/ProcurementPlans)  
  **Predicted** If a South African organ of state lists a energy purchase in its procurement plan, expect a tender from the same body with the same rare words within 365 days. Window closes 2023-05-12.  
  **Happened** 2022-08-25, 105 days later: ESKOM, PROVISION OF INSITU MACHINING AND WELDING OF VALVES TO MEDUPI POWER STATION AS AND WHEN REQUIRED OVER A PERIOD OF 5 YEARS. . [etenders-za:30820](https://www.etenders.gov.za/Home/opportunities?id=1&tender=30820)
- **Saw** 2023-03-15: Nkangala District Municipality, UPS and generator maintenance | planned advert 30/00/22. [source](https://web.archive.org/web/20230315013822/https://www.etenders.gov.za/Home/ProcurementPlans)  
  **Predicted** If a South African organ of state lists a energy purchase in its procurement plan, expect a tender from the same body with the same rare words within 365 days. Window closes 2024-03-14.  
  **Happened** 2023-03-21, 6 days later: Nkangala District Municipality, Appointment  of panel of service providers for the servicing and maintenance of UPS and standby generators for Nkangala District Municipality buildings for the period of thirty-six (36) months (as and when required). [etenders-za:49761](https://www.etenders.gov.za/Home/opportunities?id=1&tender=49761)
- **Saw** 2024-05-16: North West - Department of Health, Service, repair and maintenance of standby generator within various Health facilities in Dr Kenneth Kaunda districts of NWDOH for the period of 3 years | planned advert 2023/08/14. [source](https://web.archive.org/web/20240516162410/https://www.etenders.gov.za/Home/ProcurementPlans)  
  **Predicted** If a South African organ of state lists a energy purchase in its procurement plan, expect a tender from the same body with the same rare words within 365 days. Window closes 2025-05-16.  
  **Happened** 2024-06-07, 22 days later: North West - Department of Health, REFURBISHMENT AND MAINTENANCE OF TWO BOILERS AT WIRTAND HOSPITAL SITUATED IN JB MARKS LOCAL MUNICIPALITY WITHIN THE KENNETH KAUNDA DISTRICT, NORTH WEST PROVINCE. CIDB GRADING 6ME OR HIGHER. [etenders-za:92307](https://www.etenders.gov.za/Home/opportunities?id=1&tender=92307)
- **Saw** 2024-05-16: SALDANHA BAY MUNICIPALITY, SBM 26/23/24: TESTING, REPAIRS AND INSTALLATION OF SUBSTATION PROTECTION INSTALLATIONS FOR SALDANHA BAY MUNICIPALITY FOR THE PERIOD 01 JULY 2024 TO 30 JUNE 2027. | planned advert 2024/04/20. [source](https://web.archive.org/web/20240516162410/https://www.etenders.gov.za/Home/ProcurementPlans)  
  **Predicted** If a South African organ of state lists a energy purchase in its procurement plan, expect a tender from the same body with the same rare words within 365 days. Window closes 2025-05-16.  
  **Happened** 2025-03-11, 299 days later: SALDANHA BAY MUNICIPALITY, THE APPOINTMENT OF A SERVICE PROVIDER FOR ARMED RESPONSE, INSTALLATION AND MONITORING OF ALARM SYSTEMS AND SUPPLY AND DELIVERY OF PERSONAL PANIC PENDANTS [PURCHASING OF] AND MONTHLY SUBSCRIPTION FOR ARMED RESPONSE AND MONITORING FOR SALDANHA BAY MUNICIPALITY FOR THE PERIOD 01 JULY 2025 TO 30 JUNE 20. [etenders-za:117255](https://www.etenders.gov.za/Home/opportunities?id=1&tender=117255)
- **Saw** 2025-11-12: Passenger Rail Agency of South Africa, Supply and deliver Fuel East London Station 36 Months | planned advert 2025/04/14. [source](https://web.archive.org/web/20251112194104/https://www.etenders.gov.za/Home/ProcurementPlans)  
  **Predicted** If a South African organ of state lists a energy purchase in its procurement plan, expect a tender from the same body with the same rare words within 365 days. Window closes 2026-11-12.  
  **Happened** 2026-06-17, 217 days later: Passenger Rail Agency of South Africa, REQUEST FOR PROPOSAL (RFQ) APPOINTMENT OF SERVICES PROVIDER FOR SUPPLY AND DELIVERY OF FUEL FOR DIESEL ELECTRIC LOCOMOTIVES FOR EAST LONDON CORRIDOR AND POERT ELIZABETH CORRIDOR FOR A PERIOD OF 12 MONTHS ON AS AND WHEN REQUIRED BASIS. [etenders-za:159309](https://www.etenders.gov.za/Home/opportunities?id=1&tender=159309)

Signals with no tender (false alarms): 2021-09-08 Medical Research Council of South Africa; 2023-03-15 Newcastle Local Municipality; 2024-05-16 Eastern Cape - Rural Development and Agrarian Reform.
Tenders with no signal (misses): [etenders-za:180244](https://www.etenders.gov.za/Home/opportunities?id=1&tender=180244) 2026-11-28; [etenders-za:180426](https://www.etenders.gov.za/Home/opportunities?id=1&tender=180426) 2026-11-28; [etenders-za:180135](https://www.etenders.gov.za/Home/opportunities?id=1&tender=180135) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-08 to 2026-11-28; plus lab/corpus_extra/w4pw-za-etenders.jsonl (156073 tenders). Thresholds: lab/bench.py, top of file.
