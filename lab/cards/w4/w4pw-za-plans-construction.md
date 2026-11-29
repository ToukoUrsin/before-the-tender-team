# PARTIAL: South Africa: procurement plan lines on eTenders, construction

**Idea.** South African organs of state must publish a procurement plan on the national eTenders portal with the planned advert date of each purchase; the tender from the same body with the same rare words follows.
**Rule.** If a South African organ of state lists a construction purchase in its procurement plan, expect a tender from the same body with the same rare words within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** South Africa eTenders portal, Procurement Plans table (National Treasury)

**Verdict: PARTIAL.** fails: hit rate (6.8%, 95% interval 5.9% to 7.8% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 1.38 (95% interval 1.10 to 1.73) over a baseline of 4.9%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2024-07-21: before 7.0% (127 of 1820), after 6.2% (43 of 693))

| | |
|---|---|
| Signals | 5315 in the file, 2513 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 6.8%: 170 of 2513 (95% interval 5.9% to 7.8%) |
| Baseline 1: same organisations, random days away from the signal's own window | 4.9% (organisation level; after the signal: 6.8%; n=2513) |
| Baseline 2: matched organisations without the signal | 0.3% (387 control organisations) |
| Same organisations, same length of time just before the signal | 14% |
| Lift over random days | 1.38 (95% interval 1.10 to 1.73) |
| Lift over matched organisations | 20.06 (95% interval 10.10 to 39.86) |
| Lead time (signal to tender) | median 86.5 days; middle half 25.2 to 202.5; 73% at least 30 days ahead (n=170) |
| Real tenders in scope | 81460; caught 445 (0.5%); missed 81015 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 4288 | 5.0% (213) | 0.4% (323 of 81460) | 1.81 |
| balanced | 365 | 2513 | 6.8% (170) | 0.5% (445 of 81460) | 1.38 |
| wide | 540 | 2232 | 7.5% (167) | 0.6% (514 of 81460) | 1.27 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 2513 scoreable signals (need 30)
- FAIL **hit rate**: 6.8%, 95% interval 5.9% to 7.8% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.38 (95% interval 1.10 to 1.73) over a baseline of 4.9%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 20.06 (95% interval 10.10 to 39.86) over a baseline of 0.3%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 86.5 days (need 30)
- FAIL **holds after the cut date**: cut 2024-07-21: before 7.0% (127 of 1820), after 6.2% (43 of 693)

## Leakage
- Signals with any linked tender: 369. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 24 (14%). Signals dated by an archive copy or an estimate: 5315. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-07-21: before 7.0% (127 of 1820), after 6.2% (43 of 693). Does not hold.

## Organisations
- 293 organisations in the signals, 293 found as buyers in the corpus (288 exact name, 5 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-04-19: Northern Cape - Education, Supply and delivery of high security fence | planned advert 02/00/23. [source](https://web.archive.org/web/20230419054919/https://www.etenders.gov.za/Home/ProcurementPlans)  
  **Predicted** If a South African organ of state lists a construction purchase in its procurement plan, expect a tender from the same body with the same rare words within 365 days. Window closes 2024-04-18.  
  **Happened** 2024-02-02, 289 days later: Northern Cape - Education, APPOINTMENT OF A CONTRACTOR TO SUPPLY AND INSTALL A HIGH SECURITY FENCE AT PEME OFFICE IN KIMBERLEY, FOR NORTHERN CAPE DEPARTMENT OF EDUCATION. [etenders-za:79621](https://www.etenders.gov.za/Home/opportunities?id=1&tender=79621)
- **Saw** 2024-07-21: Medical Research Council of South Africa, Provision of General Building and Maintenance in Western Cape | planned advert 2024/06/25. [source](https://web.archive.org/web/20240721004037/https://www.etenders.gov.za/Home/ProcurementPlans)  
  **Predicted** If a South African organ of state lists a construction purchase in its procurement plan, expect a tender from the same body with the same rare words within 365 days. Window closes 2025-07-21.  
  **Happened** 2024-08-15, 25 days later: Medical Research Council of South Africa, PROVISION OF GENERAL BUILDING AND MAINTENANCE SERVICES -WESTERN CAPE. [etenders-za:98550](https://www.etenders.gov.za/Home/opportunities?id=1&tender=98550)
- **Saw** 2024-07-21: Nkomazi Local Municipality, SUPPLY AND DELIVERY OF COLD ASPHALT AND ROAD MIX FOR NKOMAZI LOCAL MUNICIPALITY | planned advert 2025/01/17. [source](https://web.archive.org/web/20240721004037/https://www.etenders.gov.za/Home/ProcurementPlans)  
  **Predicted** If a South African organ of state lists a construction purchase in its procurement plan, expect a tender from the same body with the same rare words within 365 days. Window closes 2025-07-21.  
  **Happened** 2025-02-07, 201 days later: Nkomazi Local Municipality, SUPPLY AND DELIVERY OF COLD ASPHALT AND ROAD MIX FOR NKOMAZI LOCAL MUNICIPALITY AS WHEN REQUIRED FOR A PERIOD OF 36 MONTHS (3 YEARS).. [etenders-za:114092](https://www.etenders.gov.za/Home/opportunities?id=1&tender=114092)
- **Saw** 2024-09-27: Prince Albert Municipality, Upgrading of sidewalks in Prince Albert | planned advert 2024/06/03. [source](https://web.archive.org/web/20240927083320/https://www.etenders.gov.za/Home/ProcurementPlans)  
  **Predicted** If a South African organ of state lists a construction purchase in its procurement plan, expect a tender from the same body with the same rare words within 365 days. Window closes 2025-09-27.  
  **Happened** 2024-09-30, 3 days later: Prince Albert Municipality, PROVISION OF LABOUR FOR THE CONSTRUCTION OF SIDEWALKS IN CHURCH STREET, PRINCE ALBERT. [etenders-za:103272](https://www.etenders.gov.za/Home/opportunities?id=1&tender=103272)
- **Saw** 2025-07-12: Eastern Cape - Social Development, Appointment of service provider to render catering services at Enoch Sontonga Rehabilitation Centre in Buffalo City Metro for a period of three years | planned advert 7/4/2025 1. [source](https://web.archive.org/web/20250712011243/https://www.etenders.gov.za/Home/ProcurementPlans)  
  **Predicted** If a South African organ of state lists a construction purchase in its procurement plan, expect a tender from the same body with the same rare words within 365 days. Window closes 2026-07-12.  
  **Happened** 2025-10-06, 86 days later: Eastern Cape - Social Development and Special Programmes, APPOINTMENT OF SERVICE PROVIDER TO PROVIDE SECURITY SERVICES AT BHISHO CHILD AND YOUTH CARE CENTER, SILVER CROWN OLD AGE HOME, ENOCH SONTONGA REHABILITATION CENTER, BUFFALO CITY DISTRICT OFFICE, ZWELITSHA SERVICE OFFICE AND KING WILLIAMS TOWN SERVICE OFFICE SITUATED IN THE BUFFALO CITY METROPOLITAN . [etenders-za:135910](https://www.etenders.gov.za/Home/opportunities?id=1&tender=135910)

Signals with no tender (false alarms): 2021-07-27 Correctional Services; 2023-04-19 Ditsobotla Local Municipality; 2024-05-16 Free State - Health.
Tenders with no signal (misses): [etenders-za:180244](https://www.etenders.gov.za/Home/opportunities?id=1&tender=180244) 2026-11-28; [etenders-za:180426](https://www.etenders.gov.za/Home/opportunities?id=1&tender=180426) 2026-11-28; [etenders-za:179834](https://www.etenders.gov.za/Home/opportunities?id=1&tender=179834) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-08 to 2026-11-28; plus lab/corpus_extra/w4pw-za-etenders.jsonl (156073 tenders). Thresholds: lab/bench.py, top of file.
