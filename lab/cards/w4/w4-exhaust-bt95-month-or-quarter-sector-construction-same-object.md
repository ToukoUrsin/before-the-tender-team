# PARTIAL: TED next-notice field (day, month or quarter stated), sector construction (same title start)

**Idea.** When a buyer writes in its own tender notice when the next call for the same thing will be published, the next call comes then.
**Rule.** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV and the same title start within 90 days either side of the stated date.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED notices 2021 to 2026: the old form field 'Estimated timing for further notices to be published' (recurrent procurement, section VI.1) and its eForms successor BT-95 (RecurringProcurementDescription)

**Verdict: PARTIAL.** fails: hit rate (11%, 95% interval 8.5% to 13% (lower end must reach 10%))

| | |
|---|---|
| Signals | 1129 in the file, 659 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 11%: 70 of 659 (95% interval 8.5% to 13%) |
| Baseline 1: same organisations, random days away from the signal's own window | 5.0% (organisation level; after the signal: 11%; n=659) |
| Baseline 2: matched organisations without the signal | 0.1% (1559 control organisations) |
| Same organisations, same length of time just before the signal | 8.8% |
| Lift over random days | 2.11 (95% interval 1.42 to 3.13) |
| Lift over matched organisations | 54.23 (95% interval 9.60 to 306.34) |
| Lead time (signal to tender) | median 1265.0 days; middle half 388.2 to 1448.8; 100% at least 30 days ahead (n=70) |
| Real tenders in scope | 90967; caught 85 (0.1%); missed 90882 |
| Of those in Viran's dataset | 312 in scope, 0 caught |

## What to tune: how far from the stated date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 704 | 7.7% (54) | 0.1% (64 of 90967) | 2.25 |
| balanced | 90 | 659 | 11% (70) | 0.1% (85 of 90967) | 2.11 |
| wide | 270 | 528 | 17% (91) | 0.1% (140 of 90967) | 2.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 659 scoreable signals (need 30)
- FAIL **hit rate**: 11%, 95% interval 8.5% to 13% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.11 (95% interval 1.42 to 3.13) over a baseline of 5.0%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 54.23 (95% interval 9.60 to 306.34) over a baseline of 0.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 1265.0 days (need 30)
- PASS **holds after the cut date**: cut 2022-07-01: before 11% (50 of 462), after 10% (20 of 197)

## Leakage
- Signals with any linked tender: 130. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 1129.

## Out of time
- cut 2022-07-01: before 11% (50 of 462), after 10% (20 of 197). Holds.

## Organisations
- 649 organisations in the signals, 649 found as buyers in the corpus (442 exact name, 0 by name inside name, 0 by key words, 207 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-04-13: ville de Clamart, assistance à maîtrise d'ouvrage en matière d'ingénierie financière pour la réalisation de projets d'investissement publics locaux | Estimated timing for further notices: aapc avril 2026 | parsed window 2026-04-01..2026-04-30 (month) (195814-2022). [source](https://ted.europa.eu/en/notice/-/detail/195814-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV and the same title start within 90 days either side of the stated date. Window closes 2026-07-14.  
  **Happened** 2026-06-01, 1510 days later: Ville de Clamart, Prestations d'assistance à maitrise d'ouvrage sur les installations de sûreté des bâtiments communaux de la Ville de Clamart. [ted:372767-2026](https://ted.europa.eu/en/notice/-/detail/372767-2026)
- **Saw** 2022-06-03: etab public amenagement euromediterra, mission de diagnostics amiante, plomb, termites et insectes xylophages avant travaux sur l'ensemble du périmètre de l'epa Euroméditerranée | Estimated timing for further notices: mai 2026 | parsed window 2026-05-01..2026-05-31 (month) (299301-2022). [source](https://ted.europa.eu/en/notice/-/detail/299301-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV and the same title start within 90 days either side of the stated date. Window closes 2026-08-14.  
  **Happened** 2026-05-21, 1448 days later: ETAB PUBLIC AMENAGEMENT EUROMEDITERRANEE, Mission de diagnostics amiante, plomb, termites et insectes xylophages avant travaux. [ted:350035-2026](https://ted.europa.eu/en/notice/-/detail/350035-2026)
- **Saw** 2022-07-01: département de Mayotte, travaux D'Electrification rurale pour le compte du conseil departemental de mayotte | Estimated timing for further notices: janvier 2026 | parsed window 2026-01-01..2026-01-31 (month) (351696-2022). [source](https://ted.europa.eu/en/notice/-/detail/351696-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV and the same title start within 90 days either side of the stated date. Window closes 2026-04-16.  
  **Happened** 2025-10-27, 1214 days later: Département de Mayotte, TRAVAUX D'ELECTRIFICATION RURALE_RELANCE. [ted:708713-2025](https://ted.europa.eu/en/notice/-/detail/708713-2025)
- **Saw** 2023-09-18: Lesy hl. m. Prahy, Zajištění přípravných a zemních prací, pásové rypadlo nad 17 tun | Estimated timing for further notices: prosinec 2024 | parsed window 2024-12-01..2024-12-31 (month) (560395-2023). [source](https://ted.europa.eu/en/notice/-/detail/560395-2023)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV and the same title start within 90 days either side of the stated date. Window closes 2025-03-16.  
  **Happened** 2024-09-30, 378 days later: Lesy hl. m. Prahy, Rámcová dohoda o zajištění přípravných a zemních prací stavebními stroji do 3,5 tun s obsluhou. [ted:587183-2024](https://ted.europa.eu/en/notice/-/detail/587183-2024)
- **Saw** 2023-09-18: TenneT TSO GmbH, SuedLink: Archäologische Baubegleitung Kabeltiefbau Trasse A4 | Estimated timing for further notices: Q1 oder Q2 2024 | parsed window 2024-04-01..2024-06-30 (quarter) (561404-2023). [source](https://ted.europa.eu/en/notice/-/detail/561404-2023)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV and the same title start within 90 days either side of the stated date. Window closes 2024-08-14.  
  **Happened** 2024-04-23, 218 days later: TenneT TSO GmbH, SuedLink: Archäologische Baubegleitung Trassenbau PFA A4 und B2 (ABB). [ted:241730-2024](https://ted.europa.eu/en/notice/-/detail/241730-2024)

Signals with no tender (false alarms): 2023-01-20 communauté de Communes flandre lys (40538-2023); 2021-05-19 Transport Infrastructure Ireland (TII) (250163-2021); 2022-02-14 ville de Senlis (79680-2022).
Tenders with no signal (misses): [ted:824546-2026](https://ted.europa.eu/en/notice/-/detail/824546-2026) 2026-11-27; [ted:824710-2026](https://ted.europa.eu/en/notice/-/detail/824710-2026) 2026-11-27; [ted:824803-2026](https://ted.europa.eu/en/notice/-/detail/824803-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
