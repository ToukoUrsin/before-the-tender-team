# PROVEN: South Africa: procurement plan lines on eTenders (all sectors, first seen 2021 to 2025)

**Idea.** South African organs of state must publish a procurement plan on the national eTenders portal with the planned advert date of each purchase; the tender from the same body with the same rare words follows.
**Rule.** If a South African organ of state lists a purchase in its procurement plan on eTenders, expect a tender from the same body whose text has the same two or three rarest words of the plan line within 365 days of the day we first saw the line.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** South Africa eTenders portal, Procurement Plans table (National Treasury)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 13317 in the file, 13315 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 13%: 1788 of 13315 (95% interval 13% to 14%) |
| Baseline 1: same organisations, random days away from the signal's own window | 8.0% (organisation level; after the signal: 13%; n=13250) |
| Baseline 2: matched organisations without the signal | 1.3% (439 control organisations) |
| Same organisations, same length of time just before the signal | 19% |
| Lift over random days | 1.68 (95% interval 1.56 to 1.80) |
| Lift over matched organisations | 10.04 (95% interval 8.63 to 11.69) |
| Lead time (signal to tender) | median 90.0 days; middle half 27.0 to 189.0; 73% at least 30 days ahead (n=1788) |
| Real tenders in scope | 54395; caught 3392 (6.2%); missed 51003 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 13315 | 9.8% (1310) | 3.9% (2096 of 54395) | 1.99 |
| balanced | 365 | 13315 | 13% (1788) | 6.2% (3392 of 54395) | 1.68 |
| wide | 540 | 11619 | 15% (1751) | 7.7% (4177 of 54395) | 1.53 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 13315 scoreable signals (need 30)
- PASS **hit rate**: 13%, 95% interval 13% to 14% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 1.68 (95% interval 1.56 to 1.80) over a baseline of 8.0%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 10.04 (95% interval 8.63 to 11.69) over a baseline of 1.3%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 90.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-09-27: before 14% (1353 of 9529), after 11% (435 of 3786)

## Leakage
- Signals with any linked tender: 2150. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 183 (10%). Signals dated by an archive copy or an estimate: 13317. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-09-27: before 14% (1353 of 9529), after 11% (435 of 3786). Holds.

## Organisations
- 215 organisations in the signals, 214 found as buyers in the corpus (209 exact name, 5 by name inside name, 0 by key words, 0 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-03-15: Nkangala District Municipality, UPS and generator maintenance | planned advert 30/00/22. [source](https://web.archive.org/web/20230315013822/https://www.etenders.gov.za/Home/ProcurementPlans)  
  **Predicted** If a South African organ of state lists a purchase in its procurement plan on eTenders, expect a tender from the same body whose text has the same two or three rarest words of the plan line within 365 days of the day we first saw the line. Window closes 2024-03-14.  
  **Happened** 2023-03-21, 6 days later: Nkangala District Municipality, Appointment  of panel of service providers for the servicing and maintenance of UPS and standby generators for Nkangala District Municipality buildings for the period of thirty-six (36) months (as and when required). [etenders-za:49761](https://www.etenders.gov.za/Home/opportunities?id=1&tender=49761)
- **Saw** 2023-06-14: ESKOM, Unblocking of drains | planned advert 2023/04/26. [source](https://web.archive.org/web/20230614051506/https://www.etenders.gov.za/Home/ProcurementPlans)  
  **Predicted** If a South African organ of state lists a purchase in its procurement plan on eTenders, expect a tender from the same body whose text has the same two or three rarest words of the plan line within 365 days of the day we first saw the line. Window closes 2024-06-13.  
  **Happened** 2023-09-12, 90 days later: ESKOM, THE PROVISION FOR THE UNBLOCKING OF BOILER DRAINS AT KENDAL POWER STATION FOR A PERIOD OF THIRTY-SIX (36) MONTHS. [etenders-za:66782](https://www.etenders.gov.za/Home/opportunities?id=1&tender=66782)
- **Saw** 2024-05-16: BRAND RSA, PR Agency for a period of three years | planned advert 2024/05/24. [source](https://web.archive.org/web/20240516162410/https://www.etenders.gov.za/Home/ProcurementPlans)  
  **Predicted** If a South African organ of state lists a purchase in its procurement plan on eTenders, expect a tender from the same body whose text has the same two or three rarest words of the plan line within 365 days of the day we first saw the line. Window closes 2025-05-16.  
  **Happened** 2024-11-21, 189 days later: BRAND RSA, APPOINTMENT OF A DIGITAL MARKETING AGENCY FOR A PERIOD OF THREE YEARS.. [etenders-za:109035](https://www.etenders.gov.za/Home/opportunities?id=1&tender=109035)
- **Saw** 2024-09-27: ESKOM, Design, Supply, Installation, Operation and Maintenance of Wind Measurements Units at Camden, Grootvlei, Hendrina and Tutuka Power Stations. | planned advert 2024/08/05. [source](https://web.archive.org/web/20240927083320/https://www.etenders.gov.za/Home/ProcurementPlans)  
  **Predicted** If a South African organ of state lists a purchase in its procurement plan on eTenders, expect a tender from the same body whose text has the same two or three rarest words of the plan line within 365 days of the day we first saw the line. Window closes 2025-09-27.  
  **Happened** 2024-10-24, 27 days later: ESKOM, DESIGN, SUPPLY, INSTALLATION, OPERATION AND MAINTENANCE OF WIND MEASUREMENTS UNITS AT ARNOT, CAMDEN, GROOTVLEI, HENDRINA AND TUTUKA POWER STATIONS.. [etenders-za:105901](https://www.etenders.gov.za/Home/opportunities?id=1&tender=105901)
- **Saw** 2025-11-12: Passenger Rail Agency of South Africa, Marketing and Advertising | planned advert 2025/04/11. [source](https://web.archive.org/web/20251112194104/https://www.etenders.gov.za/Home/ProcurementPlans)  
  **Predicted** If a South African organ of state lists a purchase in its procurement plan on eTenders, expect a tender from the same body whose text has the same two or three rarest words of the plan line within 365 days of the day we first saw the line. Window closes 2026-11-12.  
  **Happened** 2026-08-21, 282 days later: Passenger Rail Agency of South Africa, REQUEST FOR QUOTATION (RFQ) FOR APPOINTMENT OF A SERVICE PROVIDER FOR PROCUREMENT OF MARKETING (DIGITAL MARKETING, DESIGN AND PRINT, PRINT MEDIA AND ONLINE ADVERTISING AND PROMOTIONAL MATERIALS) ON AS AND WHEN REQUIRED BASIS FOR A PERIOD OF SIX (6) MONTHS.. [etenders-za:166479](https://www.etenders.gov.za/Home/opportunities?id=1&tender=166479)

Signals with no tender (false alarms): 2021-07-27 Correctional Services; 2023-03-15 Ditsobotla Local Municipality; 2024-07-21 Newcastle Local Municipality.
Tenders with no signal (misses): [etenders-za:180244](https://www.etenders.gov.za/Home/opportunities?id=1&tender=180244) 2026-11-28; [etenders-za:179834](https://www.etenders.gov.za/Home/opportunities?id=1&tender=179834) 2026-11-27; [etenders-za:180135](https://www.etenders.gov.za/Home/opportunities?id=1&tender=180135) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-08 to 2026-11-28; plus lab/corpus_extra/w4pw-za-etenders.jsonl (156073 tenders). Thresholds: lab/bench.py, top of file.
