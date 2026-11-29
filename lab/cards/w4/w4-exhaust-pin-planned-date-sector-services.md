# PROVEN: TED prior notices with a planned date: services

**Idea.** A prior information notice in the new TED forms can carry the planned publication date of the contract notice. Almost nobody reads that field. If buyers keep it, a supplier knows the month of the call from the day of the prior notice.
**Rule.** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TED search API, field future-notice (eForms BT-127, planned date of the future contract notice) on planning notices

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 9572 in the file, 8374 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 68%: 5662 of 8374 (95% interval 67% to 69%) |
| Baseline 1: same organisations, random days away from the signal's own window | 22% (organisation level; after the signal: 68%; n=8374) |
| Baseline 2: matched organisations without the signal | 5.2% (5230 control organisations) |
| Same organisations, same length of time just before the signal | 27% |
| Lift over random days | 3.05 (95% interval 2.93 to 3.19) |
| Lift over matched organisations | 12.90 (95% interval 11.76 to 14.14) |
| Lead time (signal to tender) | median 41.0 days; middle half 20.0 to 77.0; 63% at least 30 days ahead (n=5662) |
| Real tenders in scope | 193189; caught 10223 (5.3%); missed 182966 |
| Of those in Viran's dataset | 3227 in scope, 142 caught |

## What to tune: how far from the planned date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 8893 | 55% (4847) | 3.6% (7052 of 193189) | 3.59 |
| balanced | 90 | 8374 | 68% (5662) | 5.3% (10223 of 193189) | 3.05 |
| wide | 270 | 7019 | 78% (5465) | 6.9% (13230 of 193189) | 2.12 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 8374 scoreable signals (need 30)
- PASS **hit rate**: 68%, 95% interval 67% to 69% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 3.05 (95% interval 2.93 to 3.19) over a baseline of 22%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 12.90 (95% interval 11.76 to 14.14) over a baseline of 5.2%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 41.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-09-01: before 67% (3950 of 5864), after 68% (1712 of 2510)

## Leakage
- Signals with any linked tender: 7149. Tender on or before the signal (and none after): 68. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 563 (9.9%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 9572.

## Out of time
- cut 2025-09-01: before 67% (3950 of 5864), after 68% (1712 of 2510). Holds.

## Organisations
- 2805 organisations in the signals, 2804 found as buyers in the corpus (862 exact name, 1 by name inside name, 0 by key words, 1941 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-12-21: Ogres novada pašvaldība, Latvia – Design and execution of research and development – Ogres pilsētas mobilitātes plāna izstrāde | planned date of the contract notice (BT-127): 2023-12-27 | notice type pin-only (774510-2023). [source](https://ted.europa.eu/en/notice/-/detail/774510-2023)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2024-03-26.  
  **Happened** 2023-12-28, 7 days later: Ogres novada pašvaldība, Ogres pilsētas mobilitātes plāna izstrāde. [ted:792758-2023](https://ted.europa.eu/en/notice/-/detail/792758-2023)
- **Saw** 2024-10-01: Viborg kommune, Denmark – Sewage, refuse, cleaning and environmental services – EU-udbud på neddeling af træaffald, trykimprægneret træaffald og stort brændbart (høring) | planned date of the contract notice (BT-127): 2024-11-07 | notice type pin-only (590868-2024). [source](https://ted.europa.eu/en/notice/-/detail/590868-2024)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2025-02-05.  
  **Happened** 2024-11-11, 41 days later: Viborg kommune, EU-udbud på neddeling af træaffald, trykimprægneret træaffald og stort brændbart. [ted:684934-2024](https://ted.europa.eu/en/notice/-/detail/684934-2024)
- **Saw** 2025-09-10: Gemeente Berg en Dal, Netherlands – Gully cleaning and emptying services – Het reinigen van kolken en lijngoten in de openbare ruimte voor de jaren 2026-2027-2028-2029 | planned date of the contract notice (BT-127): 2025-09-29 | notice type pin-only (590322-2025). [source](https://ted.europa.eu/en/notice/-/detail/590322-2025)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2025-12-28.  
  **Happened** 2025-09-30, 20 days later: Gemeente Berg en Dal, Het reinigen van kolken en lijngoten in de openbare ruimte voor de jaren 2026-2027-2028-2029. [ted:637879-2025](https://ted.europa.eu/en/notice/-/detail/637879-2025)
- **Saw** 2026-01-30: Akciju sabiedrība "Latvijas valsts meži", Latvia – Afforestation services – Mašinizēta meža stādīšana 2027. – 2029. gadā | planned date of the contract notice (BT-127): 2026-02-20 | notice type pin-only (70757-2026). [source](https://ted.europa.eu/en/notice/-/detail/70757-2026)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2026-05-21.  
  **Happened** 2026-04-17, 77 days later: Akciju sabiedrība "Latvijas valsts meži", Mašinizēta meža stādīšana 2027. – 2029. gadā. [ted:264008-2026](https://ted.europa.eu/en/notice/-/detail/264008-2026)
- **Saw** 2026-05-22: Digitaliseringsdirektoratet, Norway – Design consultancy services – Prior information notice - Stimulab project - 2025 | planned date of the contract notice (BT-127): 2026-08-13 | notice type pin-rtl (352232-2026). [source](https://ted.europa.eu/en/notice/-/detail/352232-2026)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2026-11-11.  
  **Happened** 2026-09-24, 125 days later: Digitaliseringsdirektoratet, 2026/9359 - Konkurranse - Bistand til vurdering av sourcingmodeller og rammebetingelser for eIDAS2. [v:mercell:NO:1284448123](https://app.mercell.com/tender/1284448123) (in Viran's dataset)

Signals with no tender (false alarms): 2023-10-02 Tuomi Logistiikka Oy (593134-2023); 2024-08-22 Valsts aizsardzības loģistikas un iepirkumu centrs (503151-2024); 2025-07-02 FORSVARSMATERIELL (426842-2025).
Tenders with no signal (misses): [ted:824549-2026](https://ted.europa.eu/en/notice/-/detail/824549-2026) 2026-11-27; [ted:824569-2026](https://ted.europa.eu/en/notice/-/detail/824569-2026) 2026-11-27; [ted:824573-2026](https://ted.europa.eu/en/notice/-/detail/824573-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
