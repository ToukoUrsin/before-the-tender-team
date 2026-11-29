# PARTIAL: South Africa: plan lines whose planned advert date is still ahead

**Idea.** South African organs of state must publish a procurement plan on the national eTenders portal with the planned advert date of each purchase; the tender from the same body with the same rare words follows.
**Rule.** If a plan line is first seen while its planned advert date is still in the future, expect the matching tender from the same body between 60 days before and 180 days after the planned advert date.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** South Africa eTenders portal, Procurement Plans table (National Treasury)

**Verdict: PARTIAL.** fails: hit rate (10%, 95% interval 9.0% to 11% (lower end must reach 10%))

| | |
|---|---|
| Signals | 9091 in the file, 2915 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 10%: 292 of 2915 (95% interval 9.0% to 11%) |
| Baseline 1: same organisations, random days away from the signal's own window | 3.5% (organisation level; after the signal: 10%; n=2915) |
| Baseline 2: matched organisations without the signal | 0.6% (400 control organisations) |
| Same organisations, same length of time just before the signal | 4.6% |
| Lift over random days | 2.85 (95% interval 2.29 to 3.55) |
| Lift over matched organisations | 15.81 (95% interval 9.91 to 25.22) |
| Lead time (signal to tender) | median 93.0 days; middle half 42.0 to 147.0; 80% at least 30 days ahead (n=292) |
| Real tenders in scope | 52622; caught 1031 (2.0%); missed 51591 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long after the planned advert date we wait
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 6170 | 6.5% (401) | 1.5% (764 of 52622) | 2.59 |
| balanced | 180 | 2915 | 10% (292) | 2.0% (1031 of 52622) | 2.85 |
| wide | 365 | 1335 | 12% (160) | 2.1% (1119 of 52622) | 2.56 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 2915 scoreable signals (need 30)
- FAIL **hit rate**: 10%, 95% interval 9.0% to 11% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.85 (95% interval 2.29 to 3.55) over a baseline of 3.5%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 15.81 (95% interval 9.91 to 25.22) over a baseline of 0.6%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 93.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-03-08: before 9.7% (139 of 1441), after 10% (153 of 1474)

## Leakage
- Signals with any linked tender: 811. Tender on or before the signal (and none after): 48. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 13 (4.5%). Signals dated by an archive copy or an estimate: 9091. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-03-08: before 9.7% (139 of 1441), after 10% (153 of 1474). Holds.

## Organisations
- 321 organisations in the signals, 320 found as buyers in the corpus (319 exact name, 1 by name inside name, 0 by key words, 0 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-06-14: Kwazulu Natal - Human Settlements, Provision of Security at King Cetshwayo District office | planned advert 2023/07/28. [source](https://web.archive.org/web/20230614051506/https://www.etenders.gov.za/Home/ProcurementPlans)  
  **Predicted** If a plan line is first seen while its planned advert date is still in the future, expect the matching tender from the same body between 60 days before and 180 days after the planned advert date. Window closes 2024-01-24.  
  **Happened** 2023-09-15, 93 days later: Kwazulu Natal - Human Settlements, PROVISION OF 24-HOUR SECURITY GUARDING SERVICES TO THE DEPARTMENT OF HUMAN SETTLEMENTS, KING CETSHWAYO DISTRICT OFFICE, 17 TURNBULL STREET EMPANGENI, FOR A PERIOD OF THIRTY-SIX (36) MONTHS.  . [etenders-za:67460](https://www.etenders.gov.za/Home/opportunities?id=1&tender=67460)
- **Saw** 2024-07-21: Limpopo - Department of Community Safety and Transport Management, Development of Blouberg Municipality Integrated Transport Plan | planned advert 2024/07/26. [source](https://web.archive.org/web/20240721004037/https://www.etenders.gov.za/Home/ProcurementPlans)  
  **Predicted** If a plan line is first seen while its planned advert date is still in the future, expect the matching tender from the same body between 60 days before and 180 days after the planned advert date. Window closes 2025-01-22.  
  **Happened** 2024-08-06, 16 days later: Limpopo - Department of Community Safety and Transport Management, Development of Blouberg Local Municipality Integrated Transport Plan (ITP) . [etenders-za:96761](https://www.etenders.gov.za/Home/opportunities?id=1&tender=96761)
- **Saw** 2024-09-27: Swellendam Municipality, Supply, Delivery and Offloading of Electrical Cables for a three year period | planned advert 2025/03/13. [source](https://web.archive.org/web/20240927083320/https://www.etenders.gov.za/Home/ProcurementPlans)  
  **Predicted** If a plan line is first seen while its planned advert date is still in the future, expect the matching tender from the same body between 60 days before and 180 days after the planned advert date. Window closes 2025-09-09.  
  **Happened** 2025-04-03, 188 days later: Swellendam Municipality, SUPPLY, DELIVERY AND OFFLOADING OF ELECTRICAL CABLES FOR A THREE YEAR PERIOD. [etenders-za:119101](https://www.etenders.gov.za/Home/opportunities?id=1&tender=119101)
- **Saw** 2026-05-15: Public Works, RENDERING OF SECURITY SERVICES DPW OFFICES, UNIT THREE. | planned advert 2026/05/22. [source](https://web.archive.org/web/20260515111818/https://www.etenders.gov.za/Home/ProcurementPlans)  
  **Predicted** If a plan line is first seen while its planned advert date is still in the future, expect the matching tender from the same body between 60 days before and 180 days after the planned advert date. Window closes 2026-11-18.  
  **Happened** 2026-06-26, 42 days later: Public Works, PROCUREMENT OF SECURITY SERVICES FOR NDPWI MMABATHO REGIONAL OFFICE TO UNIT 3 OFFICE : 24 MONTHS PERIOD. [etenders-za:160039](https://www.etenders.gov.za/Home/opportunities?id=1&tender=160039)
- **Saw** 2026-05-15: National Development Agency, Procurement of Office Space for the Eastern Cape office | planned advert 2026/05/26. [source](https://web.archive.org/web/20260515111818/https://www.etenders.gov.za/Home/ProcurementPlans)  
  **Predicted** If a plan line is first seen while its planned advert date is still in the future, expect the matching tender from the same body between 60 days before and 180 days after the planned advert date. Window closes 2026-11-22.  
  **Happened** 2026-10-09, 147 days later: National Development Agency, The appointment of a service provider for provision of provincial office space to the National Development Agency (NDA)in Eastern Cape (East London, Berea, Beacon-bay and Vincent) over a period of 60 months . [etenders-za:173575](https://www.etenders.gov.za/Home/opportunities?id=1&tender=173575)

Signals with no tender (false alarms): 2023-06-14 Ditsobotla Local Municipality; 2024-05-16 Eastern Cape Rural Development Agency; 2026-05-15 Free State - Social Development.
Tenders with no signal (misses): [etenders-za:180244](https://www.etenders.gov.za/Home/opportunities?id=1&tender=180244) 2026-11-28; [etenders-za:180426](https://www.etenders.gov.za/Home/opportunities?id=1&tender=180426) 2026-11-28; [etenders-za:179565](https://www.etenders.gov.za/Home/opportunities?id=1&tender=179565) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-08 to 2026-11-28; plus lab/corpus_extra/w4pw-za-etenders.jsonl (156073 tenders). Thresholds: lab/bench.py, top of file.
