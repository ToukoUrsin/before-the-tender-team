# PARTIAL: TED next-notice field, sector it (stated date at most 26 months ahead)

**Idea.** When a buyer writes in its own tender notice when the next call for the same thing will be published, the next call comes then.
**Rule.** If a buyer's notice states that the next call comes within 26 months, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED notices 2021 to 2026: the old form field 'Estimated timing for further notices to be published' (recurrent procurement, section VI.1) and its eForms successor BT-95 (RecurringProcurementDescription)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.39 (95% interval 1.09 to 1.77) over a baseline of 29%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 271 in the file, 265 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 40%: 106 of 265 (95% interval 34% to 46%) |
| Baseline 1: same organisations, random days away from the signal's own window | 29% (organisation level; after the signal: 40%; n=265) |
| Baseline 2: matched organisations without the signal | 7.1% (767 control organisations) |
| Same organisations, same length of time just before the signal | 30% |
| Lift over random days | 1.39 (95% interval 1.09 to 1.77) |
| Lift over matched organisations | 5.52 (95% interval 3.50 to 8.69) |
| Lead time (signal to tender) | median 399.0 days; middle half 296.2 to 678.8; 98% at least 30 days ahead (n=106) |
| Real tenders in scope | 35305; caught 218 (0.6%); missed 35087 |
| Of those in Viran's dataset | 96 in scope, 0 caught |

## What to tune: how far from the stated date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 265 | 30% (80) | 0.4% (159 of 35305) | 1.34 |
| balanced | 90 | 265 | 40% (106) | 0.6% (218 of 35305) | 1.39 |
| wide | 270 | 262 | 51% (134) | 1.1% (384 of 35305) | 1.19 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 265 scoreable signals (need 30)
- PASS **hit rate**: 40%, 95% interval 34% to 46% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.39 (95% interval 1.09 to 1.77) over a baseline of 29%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 5.52 (95% interval 3.50 to 8.69) over a baseline of 7.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 399.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-04-26: before 39% (73 of 185), after 41% (33 of 80)

## Leakage
- Signals with any linked tender: 145. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (0.9%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 271.

## Out of time
- cut 2023-04-26: before 39% (73 of 185), after 41% (33 of 80). Holds.

## Organisations
- 189 organisations in the signals, 189 found as buyers in the corpus (114 exact name, 2 by name inside name, 0 by key words, 73 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-09-29: c.n.r.s. - Délégation Midi-Pyrénées, tma spat | Estimated timing for further notices: 6 à 12 mois avant la fin de l'exécution du marché objet de la consultation | parsed window 2022-06-29..2022-12-29 (relative) (491868-2021). [source](https://ted.europa.eu/en/notice/-/detail/491868-2021)  
  **Predicted** If a buyer's notice states that the next call comes within 26 months, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2022-12-27.  
  **Happened** 2022-07-22, 296 days later: c.n.r.s. - Délégation Midi-Pyrénées, ie bfc Sirhus. [ted:399127-2022](https://ted.europa.eu/en/notice/-/detail/399127-2022)
- **Saw** 2021-10-15: Valstybės įmonė 'REGITRA', Saugos programinės įrangos gamintojo palaikymo paslaugų pirkimas | Estimated timing for further notices: Po 24 mėn. | parsed window 2023-07-15..2024-01-15 (relative) (524360-2021). [source](https://ted.europa.eu/en/notice/-/detail/524360-2021)  
  **Predicted** If a buyer's notice states that the next call comes within 26 months, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2024-01-13.  
  **Happened** 2023-10-23, 738 days later: Valstybės įmonė 'REGITRA', 2023_Saugos programinės įrangos gamintojo palaikymo paslaugos. [ted:641261-2023](https://ted.europa.eu/en/notice/-/detail/641261-2023)
- **Saw** 2022-09-30: Deutsche Gesetzliche Unfallversicherung e.V., Adobe Creative Cloud | Estimated timing for further notices: 2024 | parsed window 2024-01-01..2024-12-31 (year) (534499-2022). [source](https://ted.europa.eu/en/notice/-/detail/534499-2022)  
  **Predicted** If a buyer's notice states that the next call comes within 26 months, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2024-09-29.  
  **Happened** 2024-08-02, 672 days later: Deutsche Gesetzliche Unfallversicherung e.V., Journals - Los 1 - Onlineportal. [ted:465789-2024](https://ted.europa.eu/en/notice/-/detail/465789-2024)
- **Saw** 2022-12-16: VšĮ Lietuvos nacionalinis radijas ir televizija, Tarnybinių stočių (Fujitsu Primergy) techninio palaikymo ir priežiūros paslaugų pirkimas | Estimated timing for further notices: Anksčiausiai 2023 | parsed window 2023-01-01..2023-12-31 (year) (698329-2022). [source](https://ted.europa.eu/en/notice/-/detail/698329-2022)  
  **Predicted** If a buyer's notice states that the next call comes within 26 months, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2023-09-30.  
  **Happened** 2023-04-28, 133 days later: VšĮ Lietuvos nacionalinis radijas ir televizija, Duomenų masyvų Bull Optima 2600 ir 1600 techninės priežiūros paslaugos. [ted:256874-2023](https://ted.europa.eu/en/notice/-/detail/256874-2023)
- **Saw** 2023-10-04: Berliner Wasserbetriebe, Pflege Service Manager Lizenzen | Estimated timing for further notices: Q4 2024 | parsed window 2024-10-01..2024-12-31 (quarter) (597628-2023). [source](https://ted.europa.eu/en/notice/-/detail/597628-2023)  
  **Predicted** If a buyer's notice states that the next call comes within 26 months, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2025-02-13.  
  **Happened** 2024-11-06, 399 days later: Berliner Wasserbetriebe, 160366/57610 div.Klärwerke (RV Systemprüfung PCS7). [ted:674552-2024](https://ted.europa.eu/en/notice/-/detail/674552-2024)

Signals with no tender (false alarms): 2023-01-20 Technisches Finanzamt Berlin (41176-2023); 2023-12-01 dsi de Pôle emploi (730091-2023); 2022-02-16 SOREGIES SAEML (85881-2022).
Tenders with no signal (misses): [ted:824687-2026](https://ted.europa.eu/en/notice/-/detail/824687-2026) 2026-11-27; [ted:824834-2026](https://ted.europa.eu/en/notice/-/detail/824834-2026) 2026-11-27; [ted:824868-2026](https://ted.europa.eu/en/notice/-/detail/824868-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
