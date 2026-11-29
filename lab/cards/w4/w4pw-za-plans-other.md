# PROVEN: South Africa: procurement plan lines on eTenders, other

**Idea.** South African organs of state must publish a procurement plan on the national eTenders portal with the planned advert date of each purchase; the tender from the same body with the same rare words follows.
**Rule.** If a South African organ of state lists a other purchase in its procurement plan, expect a tender from the same body with the same rare words within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** South Africa eTenders portal, Procurement Plans table (National Treasury)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 17120 in the file, 7412 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 15%: 1126 of 7412 (95% interval 14% to 16%) |
| Baseline 1: same organisations, random days away from the signal's own window | 9.1% (organisation level; after the signal: 15%; n=7268) |
| Baseline 2: matched organisations without the signal | 1.6% (352 control organisations) |
| Same organisations, same length of time just before the signal | 20% |
| Lift over random days | 1.66 (95% interval 1.51 to 1.81) |
| Lift over matched organisations | 9.52 (95% interval 7.90 to 11.48) |
| Lead time (signal to tender) | median 87.0 days; middle half 29.0 to 174.8; 74% at least 30 days ahead (n=1126) |
| Real tenders in scope | 91976; caught 4221 (4.6%); missed 87755 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 13992 | 11% (1530) | 3.5% (3266 of 91976) | 2.15 |
| balanced | 365 | 7412 | 15% (1126) | 4.6% (4221 of 91976) | 1.66 |
| wide | 540 | 6487 | 17% (1106) | 5.1% (4731 of 91976) | 1.55 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 7412 scoreable signals (need 30)
- PASS **hit rate**: 15%, 95% interval 14% to 16% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 1.66 (95% interval 1.51 to 1.81) over a baseline of 9.1%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 9.52 (95% interval 7.90 to 11.48) over a baseline of 1.6%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 87.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-09-27: before 16% (844 of 5207), after 13% (282 of 2205)

## Leakage
- Signals with any linked tender: 2237. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 110 (9.8%). Signals dated by an archive copy or an estimate: 17120. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-09-27: before 16% (844 of 5207), after 13% (282 of 2205). Holds.

## Organisations
- 401 organisations in the signals, 398 found as buyers in the corpus (393 exact name, 5 by name inside name, 0 by key words, 0 by national id); 3 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-03-01: George Municipality, DPD020/2021 -TENDER FOR THE LEASING OF BEACH HAWKER STANDS AT THE BEACH FRONTS IN THE GEORGE MUNICIPAL AREA: HEROLDS BAY, VICTORIA BAY AND LEENTJIESKLIP FOR A PEROID OF 3 YEARS, FROM DATE OF APPOINTMENT. | planned advert 3/3/2022 1. [source](https://web.archive.org/web/20220301233151/https://www.etenders.gov.za/Home/ProcurementPlans)  
  **Predicted** If a South African organ of state lists a other purchase in its procurement plan, expect a tender from the same body with the same rare words within 365 days. Window closes 2023-03-01.  
  **Happened** 2022-03-30, 29 days later: George Municipality, DPD020/2022 – TENDER FOR THE LEASING OF BEACH HAWKER STANDS AT THE BEACH FRONTS IN THE GEORGE MUNICIPAL AREA: HEROLDS BAY, VICTORIA BAY AND LEENTJIESKLIP FOR A PEROID OF THREE (3) YEARS, FROM DATE OF APPOINTMENT. [etenders-za:19820](https://www.etenders.gov.za/Home/opportunities?id=1&tender=19820)
- **Saw** 2022-06-10: National Youth Development Agency, Physical security services for NYDA Branches and Districts for a period of 3 years | planned advert 6/6/2022 1. [source](https://web.archive.org/web/20220610103735/https://www.etenders.gov.za/Home/ProcurementPlans)  
  **Predicted** If a South African organ of state lists a other purchase in its procurement plan, expect a tender from the same body with the same rare words within 365 days. Window closes 2023-06-10.  
  **Happened** 2022-06-17, 7 days later: National Youth Development Agency, APPOINTMENT OF PHYSICAL SECURITY SERVICES FOR NYDA BRANCHES AND DISTRICS OVER A PERIOD OF THREE (3) YEARS (36 MONTHS). [etenders-za:23971](https://www.etenders.gov.za/Home/opportunities?id=1&tender=23971)
- **Saw** 2022-07-23: Solplaatje Local Municipality, Replacement of damaged street light poles | planned advert 7/20/2022 . [source](https://web.archive.org/web/20220723013546/https://www.etenders.gov.za/Home/ProcurementPlans)  
  **Predicted** If a South African organ of state lists a other purchase in its procurement plan, expect a tender from the same body with the same rare words within 365 days. Window closes 2023-07-23.  
  **Happened** 2023-04-21, 272 days later: Solplaatje Local Municipality, REPLACEMENT OF DAMAGED STREET LIGHT POLES.. [etenders-za:52391](https://www.etenders.gov.za/Home/opportunities?id=1&tender=52391)
- **Saw** 2023-06-14: Justice & Constitutional Development, Appointment of a service provider for Cash- In- Transit (CIT) at various offices for Office of the Chief Justice (OCJ) and the Department of Justice and Constitutional Development (DOJ & CD) for a period of 36 months | planned advert 2023/06/30. [source](https://web.archive.org/web/20230614051506/https://www.etenders.gov.za/Home/ProcurementPlans)  
  **Predicted** If a South African organ of state lists a other purchase in its procurement plan, expect a tender from the same body with the same rare words within 365 days. Window closes 2024-06-13.  
  **Happened** 2023-12-05, 174 days later: Justice & Constitutional Development, APPOINTMENT OF A SERVICE PROVIDER FOR THE DEPARTMENT OF JUSTICE AND CONSTITUTIONAL DEVELOPMENT AND THE OFFICE OF THE CHIEF JUSTICE WITH COMPRHENSIVE CASH IN TRANSIT SECURITY SERVICE (ON DEMAND) FOR A PERIOD OF 36 MONTHS FROM DATE OF AWARD THEREOF.. [etenders-za:76448](https://www.etenders.gov.za/Home/opportunities?id=1&tender=76448)
- **Saw** 2023-07-08: National Youth Development Agency, ADVERTISEMENT OF THE APPOINTMENT OF A SHORT-TERM INSURANCE COMPANY FOR THE NYDA FOR A 
PERIOD OF THREE (3) YEARS. | planned advert 2023/06/15. [source](https://web.archive.org/web/20230708130522/https://www.etenders.gov.za/Home/ProcurementPlans)  
  **Predicted** If a South African organ of state lists a other purchase in its procurement plan, expect a tender from the same body with the same rare words within 365 days. Window closes 2024-07-07.  
  **Happened** 2023-10-03, 87 days later: National Youth Development Agency, RE-ADVERTISEMENT OF THE APPOINTMENT OF A SHORT-TERM INSURANCE COMPANY FOR THE NYDA FOR A
PERIOD OF THREE (3) YEARS.. [etenders-za:69066](https://www.etenders.gov.za/Home/opportunities?id=1&tender=69066)

Signals with no tender (false alarms): 2021-07-27 Correctional Services; 2023-03-15 George Municipality; 2024-07-21 Umhlabuyalingana Local Municipality.
Tenders with no signal (misses): [etenders-za:180426](https://www.etenders.gov.za/Home/opportunities?id=1&tender=180426) 2026-11-28; [etenders-za:179565](https://www.etenders.gov.za/Home/opportunities?id=1&tender=179565) 2026-11-27; [etenders-za:179575](https://www.etenders.gov.za/Home/opportunities?id=1&tender=179575) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-08 to 2026-11-28; plus lab/corpus_extra/w4pw-za-etenders.jsonl (156073 tenders). Thresholds: lab/bench.py, top of file.
