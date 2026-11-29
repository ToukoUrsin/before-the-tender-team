# PROVEN: TED prior notices with a planned date: DEU

**Idea.** A prior information notice in the new TED forms can carry the planned publication date of the contract notice. Almost nobody reads that field. If buyers keep it, a supplier knows the month of the call from the day of the prior notice.
**Rule.** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TED search API, field future-notice (eForms BT-127, planned date of the future contract notice) on planning notices

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 3284 in the file, 2804 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 60%: 1695 of 2804 (95% interval 59% to 62%) |
| Baseline 1: same organisations, random days away from the signal's own window | 27% (organisation level; after the signal: 60%; n=2804) |
| Baseline 2: matched organisations without the signal | 12% (1405 control organisations) |
| Same organisations, same length of time just before the signal | 39% |
| Lift over random days | 2.24 (95% interval 2.09 to 2.39) |
| Lift over matched organisations | 5.24 (95% interval 4.71 to 5.83) |
| Lead time (signal to tender) | median 38.0 days; middle half 15.0 to 74.0; 61% at least 30 days ahead (n=1695) |
| Real tenders in scope | 93776; caught 7584 (8.1%); missed 86192 |
| Of those in Viran's dataset | 234 in scope, 26 caught |

## What to tune: how far from the planned date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 2992 | 51% (1512) | 6.1% (5714 of 93776) | 2.45 |
| balanced | 90 | 2804 | 60% (1695) | 8.1% (7584 of 93776) | 2.24 |
| wide | 270 | 2350 | 69% (1626) | 11% (10647 of 93776) | 1.90 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 2804 scoreable signals (need 30)
- PASS **hit rate**: 60%, 95% interval 59% to 62% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.24 (95% interval 2.09 to 2.39) over a baseline of 27%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 5.24 (95% interval 4.71 to 5.83) over a baseline of 12%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 38.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-07-28: before 63% (1241 of 1965), after 54% (454 of 839)

## Leakage
- Signals with any linked tender: 2156. Tender on or before the signal (and none after): 46. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 249 (15%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 3284.

## Out of time
- cut 2025-07-28: before 63% (1241 of 1965), after 54% (454 of 839). Holds.

## Organisations
- 1259 organisations in the signals, 1259 found as buyers in the corpus (359 exact name, 0 by name inside name, 0 by key words, 900 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-02-26: Rheinisch-Bergischer Kreis, Der Landrat, Germany – Natural gas – Gaslieferverträge für Liegenschaften des Kreises | planned date of the contract notice (BT-127): 2024-04-02 | notice type pin-only (115678-2024). [source](https://ted.europa.eu/en/notice/-/detail/115678-2024)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2024-07-01.  
  **Happened** 2024-04-04, 38 days later: Rheinisch-Bergischer Kreis, Der Landrat, Ausschreibung aller Gaslieferverträge. [ted:199676-2024](https://ted.europa.eu/en/notice/-/detail/199676-2024)
- **Saw** 2024-05-28: Die Autobahn GmbH des Bundes, NL Nordwest, Germany – Construction work – Rahmenvertrag Instandsetzung von Fahrzeugrückhaltesystemen | planned date of the contract notice (BT-127): 2024-08-07 | notice type pin-rtl (313967-2024). [source](https://ted.europa.eu/en/notice/-/detail/313967-2024)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2024-11-05.  
  **Happened** 2024-06-12, 15 days later: Die Autobahn GmbH des Bundes - NL Nordwest, FRS im Mittelstreifen. [ted:345968-2024](https://ted.europa.eu/en/notice/-/detail/345968-2024)
- **Saw** 2024-12-05: Landratsamt Hohenlohekreis, Germany – Cleaning services – Gebäudereinigung Schulen | planned date of the contract notice (BT-127): 2025-01-15 | notice type pin-rtl (745198-2024). [source](https://ted.europa.eu/en/notice/-/detail/745198-2024)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2025-04-15.  
  **Happened** 2025-02-17, 74 days later: Landratsamt Hohenlohekreis, Gebäudereinigung 2025 - 2027. [ted:105344-2025](https://ted.europa.eu/en/notice/-/detail/105344-2025)
- **Saw** 2025-01-16: Stadt Nürnberg Hochbauamt, Germany – Construction work for buildings relating to leisure, sports, culture, lodging and restaurants – Zeppelinstraße, Lern- und Begegnungsort Zeppelinfeld und Zeppelintribüne | planned date of the contract notice (BT-127): 2025-02-19 | notice type pin-only (31070-2025). [source](https://ted.europa.eu/en/notice/-/detail/31070-2025)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2025-05-20.  
  **Happened** 2025-01-20, 4 days later: Stadt Nürnberg Hochbauamt, Rollnerstraße 15 - Generalsanierung - VGV Tragwerksplanung. [ted:36397-2025](https://ted.europa.eu/en/notice/-/detail/36397-2025)
- **Saw** 2025-12-03: Landkreis Berchtesgadener Land, Germany – Construction work – Wiederaufbau Kunsteisbahn Königssee | planned date of the contract notice (BT-127): 2026-01-08 | notice type pin-rtl (800496-2025). [source](https://ted.europa.eu/en/notice/-/detail/800496-2025)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2026-04-08.  
  **Happened** 2026-04-02, 120 days later: Landkreis Berchtesgadener Land, 300-02_1-Objektschutz Steinschlag II. [ted:228368-2026](https://ted.europa.eu/en/notice/-/detail/228368-2026)

Signals with no tender (false alarms): 2023-10-26 GEWOFAG Wohnen GmbH (650428-2023); 2024-09-09 Havelland Kliniken GmbH (538075-2024); 2025-08-08 Stadt Freiburg (520783-2025).
Tenders with no signal (misses): [ted:824558-2026](https://ted.europa.eu/en/notice/-/detail/824558-2026) 2026-11-27; [ted:824573-2026](https://ted.europa.eu/en/notice/-/detail/824573-2026) 2026-11-27; [ted:824640-2026](https://ted.europa.eu/en/notice/-/detail/824640-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
