# PARTIAL: TED prior notices with a planned date: energy

**Idea.** A prior information notice in the new TED forms can carry the planned publication date of the contract notice. Almost nobody reads that field. If buyers keep it, a supplier knows the month of the call from the day of the prior notice.
**Rule.** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TED search API, field future-notice (eForms BT-127, planned date of the future contract notice) on planning notices

**Verdict: PARTIAL.** fails: lead time (median 27.0 days (need 30))

| | |
|---|---|
| Signals | 694 in the file, 633 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 69%: 439 of 633 (95% interval 66% to 73%) |
| Baseline 1: same organisations, random days away from the signal's own window | 15% (organisation level; after the signal: 69%; n=633) |
| Baseline 2: matched organisations without the signal | 2.7% (1023 control organisations) |
| Same organisations, same length of time just before the signal | 12% |
| Lift over random days | 4.56 (95% interval 3.77 to 5.52) |
| Lift over matched organisations | 25.11 (95% interval 15.78 to 39.98) |
| Lead time (signal to tender) | median 27.0 days; middle half 9.0 to 57.0; 48% at least 30 days ahead (n=439) |
| Real tenders in scope | 40487; caught 647 (1.6%); missed 39840 |
| Of those in Viran's dataset | 547 in scope, 13 caught |

## What to tune: how far from the planned date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 663 | 59% (388) | 1.2% (471 of 40487) | 7.37 |
| balanced | 90 | 633 | 69% (439) | 1.6% (647 of 40487) | 4.56 |
| wide | 270 | 518 | 77% (400) | 1.8% (741 of 40487) | 2.30 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 633 scoreable signals (need 30)
- PASS **hit rate**: 69%, 95% interval 66% to 73% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 4.56 (95% interval 3.77 to 5.52) over a baseline of 15%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 25.11 (95% interval 15.78 to 39.98) over a baseline of 2.7%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 27.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-08-25: before 70% (309 of 444), after 69% (130 of 189)

## Leakage
- Signals with any linked tender: 521. Tender on or before the signal (and none after): 4. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 76 (17%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 694.

## Out of time
- cut 2025-08-25: before 70% (309 of 444), after 69% (130 of 189). Holds.

## Organisations
- 357 organisations in the signals, 357 found as buyers in the corpus (79 exact name, 0 by name inside name, 0 by key words, 278 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-04-09: Jelgavas novada pašvaldība, Latvia – Electricity – Elektroenerģijas iegāde Jelgavas novada pašvaldībai | planned date of the contract notice (BT-127): 2024-04-15 | notice type pin-only (206716-2024). [source](https://ted.europa.eu/en/notice/-/detail/206716-2024)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2024-07-14.  
  **Happened** 2024-04-18, 9 days later: Jelgavas novada pašvaldība, Elektroenerģijas piegāde Jelgavas novada pašvaldībai. [ted:229972-2024](https://ted.europa.eu/en/notice/-/detail/229972-2024)
- **Saw** 2024-07-23: Siguldas novada pašvaldība, Latvia – Wood fuels – Kokskaidu granulu piegāde Siguldas novada pašvaldības iestādēm | planned date of the contract notice (BT-127): 2024-08-26 | notice type pin-rtl (440735-2024). [source](https://ted.europa.eu/en/notice/-/detail/440735-2024)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2024-11-24.  
  **Happened** 2024-11-05, 105 days later: Siguldas novada pašvaldība, Kokskaidu granulu piegāde Siguldas novada pašvaldības iestādēm. [ted:672573-2024](https://ted.europa.eu/en/notice/-/detail/672573-2024)
- **Saw** 2024-10-24: European Commission, DG SANTE - Health and Food Safety, Ireland – Heating oil – Supply and delivery of 400,000 litres of Marked Gas Oil (MGO) for the European Commission at its premises at Grange, Dunsany, Co. Meath, Ireland | planned date of the contract notice (BT-127): 2024-10-29 | notice type pin-only (646381-2024). [source](https://ted.europa.eu/en/notice/-/detail/646381-2024)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2025-01-27.  
  **Happened** 2024-12-20, 57 days later: European Commission, DG SANTE - Health and Food Safety, Supply and delivery of Marked Gas Oil (MGO) for the European Commission at its premises at Grange, Dunsany, Co. Meath, Ireland. [ted:782157-2024](https://ted.europa.eu/en/notice/-/detail/782157-2024)
- **Saw** 2025-01-16: Gt-service Dienstleistungsgesellschaft mbH des Gemeindetags Baden-Württemberg, Germany – Electricity – Dynamisches Beschaffungssystem für Stromlieferungen ab 2025 für öffentliche Auftraggeber in Baden-Württemberg | planned date of the contract notice (BT-127): 2025-05-06 | notice type pin-only (30724-2025). [source](https://ted.europa.eu/en/notice/-/detail/30724-2025)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2025-08-04.  
  **Happened** 2025-02-12, 27 days later: Gt-service Dienstleistungsgesellschaft mbH des Gemeindetags Baden-Württemberg, Dynamisches Beschaffungssystem für Stromlieferungen ab 2025 für öffentliche Auftraggeber in Baden-Württemberg. [ted:93843-2025](https://ted.europa.eu/en/notice/-/detail/93843-2025)
- **Saw** 2025-11-21: Dobeles novada pašvaldība, Latvia – Petroleum products, fuel, electricity and other sources of energy – Degvielas iegāde Dobeles novada pašvaldības un tās iestāžu vajadzībām | planned date of the contract notice (BT-127): 2025-11-26 | notice type pin-only (775753-2025). [source](https://ted.europa.eu/en/notice/-/detail/775753-2025)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2026-02-24.  
  **Happened** 2025-11-25, 4 days later: Dobeles novada pašvaldība, Degvielas iegāde Dobeles novada pašvaldības un tās iestāžu vajadzībām. [ted:781872-2025](https://ted.europa.eu/en/notice/-/detail/781872-2025)

Signals with no tender (false alarms): 2023-11-02 Landratsamt Calw (665829-2023); 2024-09-30 Møre og Romsdal Fylkeskommune (586515-2024); 2025-07-24 SIA "Ludzas medicīnas centrs" (485678-2025).
Tenders with no signal (misses): [ted:824549-2026](https://ted.europa.eu/en/notice/-/detail/824549-2026) 2026-11-27; [ted:824576-2026](https://ted.europa.eu/en/notice/-/detail/824576-2026) 2026-11-27; [ted:824625-2026](https://ted.europa.eu/en/notice/-/detail/824625-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
