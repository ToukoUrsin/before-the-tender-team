# PARTIAL: TED prior notices with a planned date: IRL

**Idea.** A prior information notice in the new TED forms can carry the planned publication date of the contract notice. Almost nobody reads that field. If buyers keep it, a supplier knows the month of the call from the day of the prior notice.
**Rule.** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TED search API, field future-notice (eForms BT-127, planned date of the future contract notice) on planning notices

**Verdict: PARTIAL.** fails: holds after the cut date (cut 2026-03-06: before 49% (213 of 435), after 20% (37 of 186))

| | |
|---|---|
| Signals | 741 in the file, 621 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 40%: 250 of 621 (95% interval 36% to 44%) |
| Baseline 1: same organisations, random days away from the signal's own window | 22% (organisation level; after the signal: 40%; n=621) |
| Baseline 2: matched organisations without the signal | 9.1% (204 control organisations) |
| Same organisations, same length of time just before the signal | 29% |
| Lift over random days | 1.82 (95% interval 1.52 to 2.17) |
| Lift over matched organisations | 4.39 (95% interval 3.37 to 5.72) |
| Lead time (signal to tender) | median 52.5 days; middle half 24.2 to 105.0; 70% at least 30 days ahead (n=250) |
| Real tenders in scope | 9442; caught 534 (5.7%); missed 8908 |
| Of those in Viran's dataset | 226 in scope, 18 caught |

## What to tune: how far from the planned date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 676 | 28% (189) | 3.2% (304 of 9442) | 1.85 |
| balanced | 90 | 621 | 40% (250) | 5.7% (534 of 9442) | 1.82 |
| wide | 270 | 387 | 61% (235) | 9.5% (895 of 9442) | 1.61 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 621 scoreable signals (need 30)
- PASS **hit rate**: 40%, 95% interval 36% to 44% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 1.82 (95% interval 1.52 to 2.17) over a baseline of 22%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 4.39 (95% interval 3.37 to 5.72) over a baseline of 9.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 52.5 days (need 30)
- FAIL **holds after the cut date**: cut 2026-03-06: before 49% (213 of 435), after 20% (37 of 186)

## Leakage
- Signals with any linked tender: 341. Tender on or before the signal (and none after): 15. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 16 (6.4%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 741.

## Out of time
- cut 2026-03-06: before 49% (213 of 435), after 20% (37 of 186). Does not hold.

## Organisations
- 254 organisations in the signals, 254 found as buyers in the corpus (140 exact name, 0 by name inside name, 0 by key words, 114 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-12-18: An Garda Síochána_1192, Ireland – Cameras – Body Worn Cameras – Invitation to Tender for Body Worn Cameras Proof of Concept for An Garda Síochána | planned date of the contract notice (BT-127): 2024-01-31 | notice type pin-only (766348-2023). [source](https://ted.europa.eu/en/notice/-/detail/766348-2023)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2024-04-30.  
  **Happened** 2024-02-08, 52 days later: An Garda Síochána_1192, Request for Tenders for the provision of A Proof of Concept for a Body Worn Camera system with associated software and Services, for An Garda Síochána. [ted:83670-2024](https://ted.europa.eu/en/notice/-/detail/83670-2024)
- **Saw** 2024-01-22: Road Safety Authority (RSA), Ireland – Business organisation services – Test PIN | planned date of the contract notice (BT-127): 2024-03-29 | notice type pin-only (43358-2024). [source](https://ted.europa.eu/en/notice/-/detail/43358-2024)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2024-06-27.  
  **Happened** 2024-05-06, 105 days later: Road Safety Authority (RSA), ET2404 - Provision of External Procurement and Implementation Partner Services. [ted:265983-2024](https://ted.europa.eu/en/notice/-/detail/265983-2024)
- **Saw** 2024-05-06: Health Service Executive (HSE), Ireland – Construction work – Development and Lease of Primary Care Centre at Ballymahon Co. Longford | planned date of the contract notice (BT-127): 2024-06-07 | notice type pin-only (268248-2024). [source](https://ted.europa.eu/en/notice/-/detail/268248-2024)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2024-09-05.  
  **Happened** 2024-05-17, 11 days later: Health Service Executive (HSE), Reconfiguration of Hydrotherapy Pool at Midland Regional Hospital, Tullamore, Co. Offaly. [ted:292801-2024](https://ted.europa.eu/en/notice/-/detail/292801-2024)
- **Saw** 2025-05-19: Department of Transport, Ireland – Repair and maintenance services – Prior Information Notice – For the Provision of Various Services to the Coast Guard (IRCG) over 2025 | planned date of the contract notice (BT-127): 2025-12-31 | notice type pin-only (320755-2025). [source](https://ted.europa.eu/en/notice/-/detail/320755-2025)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2026-03-31.  
  **Happened** 2025-10-23, 157 days later: Department of Transport, Request for Tenders for the provision of Drysuit Maintenance, Repair and Certification for the Irish Coast Guard. [ted:701809-2025](https://ted.europa.eu/en/notice/-/detail/701809-2025)
- **Saw** 2026-04-03: Education Procurement Service (EPS), Ireland – Education and training services – Prior Information Notice (PIN) for the Provision of Contracted Further Education & Training (FET) Services  for the Education Training Boards (ETBs) | planned date of the contract notice (BT-127): 2026-06-30 | notice type pin-only (233364-2026). [source](https://ted.europa.eu/en/notice/-/detail/233364-2026)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2026-09-28.  
  **Happened** 2026-04-27, 24 days later: University College Cork, The provision of a Leadership Development Programme for UCC. [ted:285454-2026](https://ted.europa.eu/en/notice/-/detail/285454-2026)

Signals with no tender (false alarms): 2023-11-14 daa plc (691873-2023); 2025-08-18 Raidió Teilifís Éireann ( RTÉ ) (535841-2025); 2026-04-03 Causeway Coast and Glens Borough Council (233563-2026).
Tenders with no signal (misses): [ted:824601-2026](https://ted.europa.eu/en/notice/-/detail/824601-2026) 2026-11-27; [ted:825125-2026](https://ted.europa.eu/en/notice/-/detail/825125-2026) 2026-11-27; [ted:825429-2026](https://ted.europa.eu/en/notice/-/detail/825429-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
