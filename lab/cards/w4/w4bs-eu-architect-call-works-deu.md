# DEAD: Germany: architect call for a named building, then the works call

**Idea.** Same rule, one country.
**Rule.** If a buyer in Germany publishes a call for architectural design services naming a building, expect a works call from the same buyer naming the same building within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TED notices (design contest notices; architectural service notices, CPV 712)

**Verdict: DEAD.** no better than the same organisations on a random day: lift 0.90, interval 0.79 to 1.02, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 6595 in the file, 4240 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 11%: 451 of 4240 (95% interval 9.7% to 12%) |
| Baseline 1: same organisations, random days away from the signal's own window | 12% (organisation level; after the signal: 11%; n=3488) |
| Baseline 2: matched organisations without the signal | 0.2% (878 control organisations) |
| Same organisations, same length of time just before the signal | 9.6% |
| Lift over random days | 0.90 (95% interval 0.79 to 1.02) |
| Lift over matched organisations | 41.42 (95% interval 22.75 to 75.42) |
| Lead time (signal to tender) | median 427.0 days; middle half 193.0 to 604.5; 91% at least 30 days ahead (n=451) |
| Real tenders in scope | 96635; caught 2953 (3.1%); missed 93682 |
| Of those in Viran's dataset | 66 in scope, 0 caught |

## What to tune: how long we wait for the works call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 5397 | 5.5% (298) | 1.5% (1429 of 96635) | 0.65 |
| balanced | 730 | 4240 | 11% (451) | 3.1% (2953 of 96635) | 0.90 |
| wide | 1095 | 2977 | 16% (466) | 5.0% (4798 of 96635) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 4240 scoreable signals (need 30)
- FAIL **hit rate**: 11%, 95% interval 9.7% to 12% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.90 (95% interval 0.79 to 1.02) over a baseline of 12%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 41.42 (95% interval 22.75 to 75.42) over a baseline of 0.2%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0.3% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 427.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-11-24: before 7.2% (213 of 2968), after 19% (238 of 1272)

## Leakage
- Signals with any linked tender: 1288. Tender on or before the signal (and none after): 0. Same procedure as the signal: 4. Share not ahead: 0.3%.
- Hits inside 7 days: 14 (3.1%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 6593.

## Out of time
- cut 2023-11-24: before 7.2% (213 of 2968), after 19% (238 of 1272). Holds.

## Organisations
- 2820 organisations in the signals, 2820 found as buyers in the corpus (2820 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-07-05: Stadt Münster, Zentrales Vergabemanagement, Wettbewerbsmanagement städtebaulicher Wettbewerb "Hiltrup - nördlich Osttor". [source](https://ted.europa.eu/en/notice/-/detail/361672-2022)  
  **Predicted** If a buyer in Germany publishes a call for architectural design services naming a building, expect a works call from the same buyer naming the same building within 730 days. Window closes 2024-07-04.  
  **Happened** 2024-02-29, 604 days later: Stadt Münster, Elektrotechnik/ Nachrichtentechnik - Umsetzung Digitalpakt Paket 7 in 3 Losen. [ted:126044-2024](https://ted.europa.eu/en/notice/-/detail/126044-2024)
- **Saw** 2023-11-20: Landesbetrieb für Hochwasserschutz und Wasserwirtschaft Sachsen-Anhalt, 2023/06 HWSB Elbdeich Dornburg-Hauptstr.. [source](https://ted.europa.eu/en/notice/-/detail/704731-2023)  
  **Predicted** If a buyer in Germany publishes a call for architectural design services naming a building, expect a works call from the same buyer naming the same building within 730 days. Window closes 2025-11-19.  
  **Happened** 2024-05-31, 193 days later: Landesbetrieb für Hochwasserschutz und Wasserwirtschaft Sachsen-Anhalt, HWSB Elbdeich li. km 11,825 - 12,83 
LOS 2 - Unterstützungsleistung archäologische Untersuchung. [ted:322150-2024](https://ted.europa.eu/en/notice/-/detail/322150-2024)
- **Saw** 2023-12-13: SWM Services GmbH, SV-CMÜ-231211-003 - TW - Sanierung Olympiazeltdach, Objekt- und Tragwerksplanung / Sanierungsplanung. [source](https://ted.europa.eu/en/notice/-/detail/755870-2023)  
  **Predicted** If a buyer in Germany publishes a call for architectural design services naming a building, expect a works call from the same buyer naming the same building within 730 days. Window closes 2025-12-12.  
  **Happened** 2025-10-21, 678 days later: SWM Services GmbH, Baulogistik Zeltdachsanierung Olympiapark. [ted:691153-2025](https://ted.europa.eu/en/notice/-/detail/691153-2025)
- **Saw** 2023-12-26: DB Netz AG (Bukr 16), Planung LST/VA/OLA/50Hz/TK Lph 1-4 Zusätzl. Infrastruktur Pasing-Starnberg, Str. 5540/5504. [source](https://ted.europa.eu/en/notice/-/detail/789074-2023)  
  **Predicted** If a buyer in Germany publishes a call for architectural design services naming a building, expect a works call from the same buyer naming the same building within 730 days. Window closes 2025-12-25.  
  **Happened** 2024-01-31, 36 days later: DB Netz AG (Bukr 16), ABS Hanau-Gelnhausen - KRBF Lieblos Bautechnik VA + VST. [ted:64569-2024](https://ted.europa.eu/en/notice/-/detail/64569-2024)
- **Saw** 2024-03-11: Landesbetrieb für Hochwasserschutz und Wasserwirtschaft Sachsen-Anhalt, Baumkataster Flussbereich Halberstadt: Ersterfassung und Regelkontrollen_Ilse - Ilsenburg bis Hoppenstedt. [source](https://ted.europa.eu/en/notice/-/detail/145891-2024)  
  **Predicted** If a buyer in Germany publishes a call for architectural design services naming a building, expect a works call from the same buyer naming the same building within 730 days. Window closes 2026-03-11.  
  **Happened** 2025-05-12, 427 days later: Landesbetrieb für Hochwasserschutz und Wasserwirtschaft Sachsen-Anhalt, HWSB Herrenkrugdeiche km 0,0-3,4  -  Ausgleichs- & Ersatzpflanzungen. [ted:300092-2025](https://ted.europa.eu/en/notice/-/detail/300092-2025)

Signals with no tender (false alarms): 2021-01-08 Zweckverband Staatliche weiterführende Schulen im Süden des Landkreises München; 2022-04-06 Stadt Bad Neuenahr-Ahrweiler - Eigenbetrieb Abwasser; 2023-08-31 SBH | Schulbau Hamburg.
Tenders with no signal (misses): [ted:824597-2026](https://ted.europa.eu/en/notice/-/detail/824597-2026) 2026-11-27; [ted:824659-2026](https://ted.europa.eu/en/notice/-/detail/824659-2026) 2026-11-27; [ted:824733-2026](https://ted.europa.eu/en/notice/-/detail/824733-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
