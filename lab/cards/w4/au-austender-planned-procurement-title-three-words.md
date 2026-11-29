# PROVEN: Australia (federal): planned procurement, then an approach to market from the same agency with three of its distinctive title words

**Idea.** Australian federal agencies list planned procurements on AusTender; the approach to market of the same agency later repeats the distinctive words of the plan line.
**Rule.** If an Australian federal agency lists a planned procurement, expect an approach to market from the same agency whose title or text carries three of the distinctive title words of the plan line within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** AusTender planned procurements (annual procurement plans), weekly exports

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 390 in the file, 201 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 37%: 75 of 201 (95% interval 31% to 44%) |
| Baseline 1: same organisations, random days away from the signal's own window | 8.0% (organisation level; after the signal: 37%; n=201) |
| Baseline 2: matched organisations without the signal | 0.1% (51 control organisations) |
| Same organisations, same length of time just before the signal | 11% |
| Lift over random days | 4.53 (95% interval 2.77 to 7.42) |
| Lift over matched organisations | 107.86 (95% interval 10.33 to 1125.74) |
| Lead time (signal to tender) | median 122.0 days; middle half 56.5 to 158.0; 85% at least 30 days ahead (n=75) |
| Real tenders in scope | 956; caught 142 (15%); missed 814 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the approach to market
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 362 | 15% (53) | 6.1% (58 of 956) | 4.36 |
| balanced | 365 | 201 | 37% (75) | 15% (142 of 956) | 4.53 |
| wide | 450 | 136 | 35% (47) | 15% (144 of 956) | 3.40 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 201 scoreable signals (need 30)
- PASS **hit rate**: 37%, 95% interval 31% to 44% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 4.53 (95% interval 2.77 to 7.42) over a baseline of 8.0%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 107.86 (95% interval 10.33 to 1125.74) over a baseline of 0.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 122.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-09-05: before 32% (46 of 142), after 49% (29 of 59)

## Leakage
- Signals with any linked tender: 149. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 4 (5.3%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-09-05: before 32% (46 of 142), after 49% (29 of 59). Holds.

## Organisations
- 45 organisations in the signals, 45 found as buyers in the corpus (44 exact name, 1 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-06-04: CSIRO, Myall Vale Greenhouse Design and Construction | planned procurement CSIRORFT2025022 | estimated approach to market: Quarter 4 2024/2025 | status at last sight: As Published | category: Building construction and support and maintenance and repair services | date = earliest Last Updated date seen in t (CSIRORFT2025022). [source](https://www.tenders.gov.au/Search/PpAdvancedSearch?AgencyRefId=CSIRORFT2025022)  
  **Predicted** If an Australian federal agency lists a planned procurement, expect an approach to market from the same agency whose title or text carries three of the distinctive title words of the plan line within 365 days. Window closes 2026-06-04.  
  **Happened** 2025-07-30, 56 days later: CSIRO, Greenhouse Design and Construct - Myall Vale - Narrabri NSW 2390. [austender-atm:9d20adb3-304f-493b-a77a-91b72ca0ec47](https://www.tenders.gov.au/Atm/Show/9d20adb3-304f-493b-a77a-91b72ca0ec47)
- **Saw** 2025-07-29: Department of Defence, Design Services Consultant EST10003 RAAF Base Tindal Renewable Energy Project | planned procurement DCET-EST10003-DSC | estimated approach to market: Quarter 4 2025/2026 | status at last sight: As Published | category: Building construction and support and maintenance and repair services | date = ea (DCET-EST10003-DSC). [source](https://www.tenders.gov.au/Search/PpAdvancedSearch?AgencyRefId=DCET-EST10003-DSC)  
  **Predicted** If an Australian federal agency lists a planned procurement, expect an approach to market from the same agency whose title or text carries three of the distinctive title words of the plan line within 365 days. Window closes 2026-07-29.  
  **Happened** 2025-11-28, 122 days later: Department of Defence - DSRG, EST10003 – RAAF Base Tindal Renewable Energy Microgrid Project Market Sounding. [austender-atm:aeeb949f-1c1c-48de-97f4-d259235a7d5d](https://www.tenders.gov.au/Atm/Show/aeeb949f-1c1c-48de-97f4-d259235a7d5d)
- **Saw** 2025-10-21: Department of Home Affairs, Replace the Australian Border Force (ABF) fumigant detection and identification (FDI) equipment | planned procurement HOMEAFFAIRS/2199/APP | estimated approach to market: Quarter 3 2025/2026 | status at last sight: As Published | category: Measuring and observing and testing instruments | date = ear (HOMEAFFAIRS/2199/APP). [source](https://www.tenders.gov.au/Search/PpAdvancedSearch?AgencyRefId=HOMEAFFAIRS/2199/APP)  
  **Predicted** If an Australian federal agency lists a planned procurement, expect an approach to market from the same agency whose title or text carries three of the distinctive title words of the plan line within 365 days. Window closes 2026-10-21.  
  **Happened** 2026-03-26, 156 days later: Department of Home Affairs, FOR ACQUISITION OF AND SUSTAINMENT OF NEW FUMIGANT DETECTION AND IDENTIFICATION EQUIPMENT. [austender-atm:86f2e3c0-943b-4e95-8e55-b233f01f13d4](https://www.tenders.gov.au/Atm/Show/86f2e3c0-943b-4e95-8e55-b233f01f13d4)
- **Saw** 2025-10-22: Sydney Harbour Federation Trust, Expressions of Interest - Lead Design Consultant/Team for the Cockatoo Island Kayak Slipway and Swimming Area project | planned procurement SHFT25005 | estimated approach to market: Quarter 2 2025/2026 | status at last sight: As Published | category: Architectural services | date = earliest Last Upd (SHFT25005). [source](https://www.tenders.gov.au/Search/PpAdvancedSearch?AgencyRefId=SHFT25005)  
  **Predicted** If an Australian federal agency lists a planned procurement, expect an approach to market from the same agency whose title or text carries three of the distinctive title words of the plan line within 365 days. Window closes 2026-10-22.  
  **Happened** 2025-11-10, 19 days later: Sydney Harbour Federation Trust, Lead Design Services Consultant - Cockatoo Island Kayak Slipway and Swimming Area project. [austender-atm:967855b8-7cc5-4c40-9b96-3ceddb3e1572](https://www.tenders.gov.au/Atm/Show/967855b8-7cc5-4c40-9b96-3ceddb3e1572)
- **Saw** 2025-11-14: Department of Health, Disability and Ageing, Continued delivery of the National Cancer Screening Register (NCSR) | planned procurement Health/2526/12575 | estimated approach to market: Quarter 4 2025/2026 | status at last sight: As Published | category: Comprehensive health services | date = earliest Last Updated date seen in the weekly export (HEALTH/2526/12575). [source](https://www.tenders.gov.au/Search/PpAdvancedSearch?AgencyRefId=Health/2526/12575)  
  **Predicted** If an Australian federal agency lists a planned procurement, expect an approach to market from the same agency whose title or text carries three of the distinctive title words of the plan line within 365 days. Window closes 2026-11-14.  
  **Happened** 2026-06-29, 227 days later: Department of Health, Disability and Ageing, Delivery of the National Cancer Screening Register. [austender-atm:f839a57d-8916-4bc5-9c37-2a9b43651a4d](https://www.tenders.gov.au/Atm/Show/f839a57d-8916-4bc5-9c37-2a9b43651a4d)

Signals with no tender (false alarms): 2025-06-03 Department of Industry, Science and Resources (048 - COMM - 2024/25); 2025-07-22 Department of Defence (64622/2025); 2025-08-11 National Archives of Australia (NAA 2025-26-1).
Tenders with no signal (misses): [austender-atm:47fa91f6-0ab5-4e84-aeb5-3e9f2b2be08d](https://www.tenders.gov.au/Atm/Show/47fa91f6-0ab5-4e84-aeb5-3e9f2b2be08d) 2026-11-27; [austender-atm:96205ca2-0cae-4dfe-bc31-893d498aa5d1](https://www.tenders.gov.au/Atm/Show/96205ca2-0cae-4dfe-bc31-893d498aa5d1) 2026-11-27; [austender-atm:1904dc8f-61b0-405d-8f15-bc43cc898132](https://www.tenders.gov.au/Atm/Show/1904dc8f-61b0-405d-8f15-bc43cc898132) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-01-01 to 2026-11-27; plus lab/corpus_extra/au-austender-atm.jsonl (3295 tenders). Thresholds: lab/bench.py, top of file.
