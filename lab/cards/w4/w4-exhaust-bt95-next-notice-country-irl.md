# DEAD: TED next-notice field, buyers in IRL

**Idea.** When a buyer writes in its own tender notice when the next call for the same thing will be published, the next call comes then.
**Rule.** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED notices 2021 to 2026: the old form field 'Estimated timing for further notices to be published' (recurrent procurement, section VI.1) and its eForms successor BT-95 (RecurringProcurementDescription)

**Verdict: DEAD.** no better than the same organisations on a random day: lift 1.20, interval 0.98 to 1.47, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 702 in the file, 429 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 34%: 144 of 429 (95% interval 29% to 38%) |
| Baseline 1: same organisations, random days away from the signal's own window | 28% (organisation level; after the signal: 34%; n=429) |
| Baseline 2: matched organisations without the signal | 11% (153 control organisations) |
| Same organisations, same length of time just before the signal | 30% |
| Lift over random days | 1.20 (95% interval 0.98 to 1.47) |
| Lift over matched organisations | 2.99 (95% interval 2.22 to 4.03) |
| Lead time (signal to tender) | median 1148.5 days; middle half 755.0 to 1448.2; 99% at least 30 days ahead (n=144) |
| Real tenders in scope | 12627; caught 397 (3.1%); missed 12230 |
| Of those in Viran's dataset | 223 in scope, 14 caught |

## What to tune: how far from the stated date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 452 | 28% (127) | 2.3% (292 of 12627) | 1.29 |
| balanced | 90 | 429 | 34% (144) | 3.1% (397 of 12627) | 1.20 |
| wide | 270 | 319 | 46% (148) | 5.0% (634 of 12627) | 1.15 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 429 scoreable signals (need 30)
- PASS **hit rate**: 34%, 95% interval 29% to 38% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.20 (95% interval 0.98 to 1.47) over a baseline of 28%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 2.99 (95% interval 2.22 to 4.03) over a baseline of 11%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 1148.5 days (need 30)
- PASS **holds after the cut date**: cut 2022-08-03: before 35% (105 of 301), after 30% (39 of 128)

## Leakage
- Signals with any linked tender: 224. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 702.

## Out of time
- cut 2022-08-03: before 35% (105 of 301), after 30% (39 of 128). Holds.

## Organisations
- 158 organisations in the signals, 158 found as buyers in the corpus (129 exact name, 0 by name inside name, 0 by key words, 29 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-02-01: Iarnród Eireann-Irish Rail, Supply and Installation of TERs and Retrofit Roofs for Signal Electrical and Telecommunications (SET) | Estimated timing for further notices: January 2025 | parsed window 2025-01-01..2025-01-31 (month) (51122-2021). [source](https://ted.europa.eu/en/notice/-/detail/51122-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2025-04-16.  
  **Happened** 2025-01-16, 1445 days later: Iarnród Eireann-Irish Rail, 9091 TER Design, Supply, Integration, and Repair Services. [ted:32535-2025](https://ted.europa.eu/en/notice/-/detail/32535-2025)
- **Saw** 2021-03-31: The Office of Government Procurement, FW for Bulk Liquid Fuels (SFGO) for OGP | Estimated timing for further notices: 26 March 2023. | parsed window 2023-03-01..2023-03-31 (month) (159406-2021). [source](https://ted.europa.eu/en/notice/-/detail/159406-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2023-06-14.  
  **Happened** 2023-04-25, 755 days later: The Office of Government Procurement, Single Supplier Framework for the Supply of Liquefied Petroleum Gas (LPG) in bulk and cylinder format. [ted:246069-2023](https://ted.europa.eu/en/notice/-/detail/246069-2023)
- **Saw** 2022-02-23: Dublin City Council, INVITATION TO TENDER FOR EVENT PROGRAMMING, PRODUCTION & PROMOTION SERVICES FOR THE BRAM STOKER FESTIVAL 2022 – 2025 | Estimated timing for further notices: 4 years | parsed window 2025-11-23..2026-05-23 (relative) (98516-2022). [source](https://ted.europa.eu/en/notice/-/detail/98516-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2026-05-22.  
  **Happened** 2026-04-24, 1521 days later: Dublin City Council, DCC Panel for the provision of Event Management Services for Seasonal Arts and Cultural Family Friendly Activations on behalf of the North East Inner City Initiative with less than 5,000 attendees. [ted:282571-2026](https://ted.europa.eu/en/notice/-/detail/282571-2026)
- **Saw** 2023-06-28: Food Safety Authority of Ireland, Provision of temporary and, as required, permanent staff services. | Estimated timing for further notices: 36 Months | parsed window 2026-03-28..2026-09-28 (relative) (385812-2023). [source](https://ted.europa.eu/en/notice/-/detail/385812-2023)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2026-09-26.  
  **Happened** 2026-08-17, 1146 days later: Food Safety Authority of Ireland, Provision of agency, temporary and permanent staff services. [ted:566571-2026](https://ted.europa.eu/en/notice/-/detail/566571-2026)
- **Saw** 2023-07-04: Tusla Child and Family Agency, Tender for the provision of Childcare Legal Services for Separated Children seeking International Protection to The Child and Family Agency | Estimated timing for further notices: The Contracting Authority reserves the right to extend the Term for a period or periods of up to twelve (12) months with (400115-2023). [source](https://ted.europa.eu/en/notice/-/detail/400115-2023)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2024-10-02.  
  **Happened** 2024-07-09, 371 days later: Tusla Child and Family Agency, Legal Services Contract Management and Administration Services. [ted:407835-2024](https://ted.europa.eu/en/notice/-/detail/407835-2024)

Signals with no tender (false alarms): 2023-01-20 Iarnród Eireann-Irish Rail (41068-2023); 2021-05-28 Environmental Protection Agency (268104-2021); 2022-03-04 Iarnród Eireann-Irish Rail (117723-2022).
Tenders with no signal (misses): [ted:825125-2026](https://ted.europa.eu/en/notice/-/detail/825125-2026) 2026-11-27; [ted:825511-2026](https://ted.europa.eu/en/notice/-/detail/825511-2026) 2026-11-27; [ted:825956-2026](https://ted.europa.eu/en/notice/-/detail/825956-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
