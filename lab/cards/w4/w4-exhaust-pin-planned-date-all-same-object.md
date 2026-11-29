# PROVEN: TED prior notices with a planned date (same title start)

**Idea.** A prior information notice in the new TED forms can carry the planned publication date of the contract notice. Almost nobody reads that field. If buyers keep it, a supplier knows the month of the call from the day of the prior notice.
**Rule.** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV and the same title start within 90 days either side of that date.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TED search API, field future-notice (eForms BT-127, planned date of the future contract notice) on planning notices

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 34384 in the file, 30213 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 41%: 12523 of 30213 (95% interval 41% to 42%) |
| Baseline 1: same organisations, random days away from the signal's own window | 4.3% (organisation level; after the signal: 41%; n=29946) |
| Baseline 2: matched organisations without the signal | 0.4% (8080 control organisations) |
| Same organisations, same length of time just before the signal | 5.9% |
| Lift over random days | 9.64 (95% interval 9.12 to 10.18) |
| Lift over matched organisations | 116.25 (95% interval 96.23 to 140.44) |
| Lead time (signal to tender) | median 36.0 days; middle half 16.0 to 67.0; 57% at least 30 days ahead (n=12523) |
| Real tenders in scope | 367987; caught 19430 (5.3%); missed 348557 |
| Of those in Viran's dataset | 4752 in scope, 244 caught |

## What to tune: how far from the planned date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 31884 | 33% (10439) | 3.6% (13177 of 367987) | 11.88 |
| balanced | 90 | 30213 | 41% (12523) | 5.3% (19430 of 367987) | 9.64 |
| wide | 270 | 25095 | 46% (11636) | 6.3% (23323 of 367987) | 5.73 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 30213 scoreable signals (need 30)
- PASS **hit rate**: 41%, 95% interval 41% to 42% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 9.64 (95% interval 9.12 to 10.18) over a baseline of 4.3%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 116.25 (95% interval 96.23 to 140.44) over a baseline of 0.4%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 36.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-08-26: before 40% (8395 of 21171), after 46% (4128 of 9042)

## Leakage
- Signals with any linked tender: 15180. Tender on or before the signal (and none after): 127. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1603 (13%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 34384.

## Out of time
- cut 2025-08-26: before 40% (8395 of 21171), after 46% (4128 of 9042). Holds.

## Organisations
- 6345 organisations in the signals, 6343 found as buyers in the corpus (1957 exact name, 2 by name inside name, 0 by key words, 4384 by national id); 2 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-12-08: Region Midtjylland, Denmark – Haemodialysis devices – Maskiner og forbrugsvarer til hæmodialyse | planned date of the contract notice (BT-127): 2023-12-22 | notice type pin-only (746041-2023). [source](https://ted.europa.eu/en/notice/-/detail/746041-2023)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV and the same title start within 90 days either side of that date. Window closes 2024-03-21.  
  **Happened** 2024-02-13, 67 days later: Region Midtjylland, Maskiner og forbrugsvarer til hæmodialyse. [ted:90246-2024](https://ted.europa.eu/en/notice/-/detail/90246-2024)
- **Saw** 2025-04-02: SIA “Daugavpils reģionālā slimnīca”, Latvia – Fuels – Degvielas iegāde | planned date of the contract notice (BT-127): 2025-04-17 | notice type pin-only (211712-2025). [source](https://ted.europa.eu/en/notice/-/detail/211712-2025)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV and the same title start within 90 days either side of that date. Window closes 2025-07-16.  
  **Happened** 2025-04-18, 16 days later: SIA “Daugavpils reģionālā slimnīca”, Degvielas iegāde. [ted:255744-2025](https://ted.europa.eu/en/notice/-/detail/255744-2025)
- **Saw** 2025-07-22: Valmieras novada pašvaldība, Latvia – Hire of buses and coaches with driver – Neregulārie transporta pakalpojumi Valmieras novada pašvaldības iestāžu vajadzībām | planned date of the contract notice (BT-127): 2025-08-25 | notice type pin-rtl (476911-2025). [source](https://ted.europa.eu/en/notice/-/detail/476911-2025)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV and the same title start within 90 days either side of that date. Window closes 2025-11-23.  
  **Happened** 2025-11-06, 107 days later: Valmieras novada pašvaldība, Neregulārie transporta pakalpojumi Valmieras novada pašvaldības iestāžu vajadzībām. [ted:734340-2025](https://ted.europa.eu/en/notice/-/detail/734340-2025)
- **Saw** 2026-02-13: Valsts aizsardzības militāro objektu un iepirkumu centrs, Latvia – Sewage, refuse, cleaning and environmental services – Kanalizācijas sistēmu skalošana, tīrīšana, utilizācija un asenizācija | planned date of the contract notice (BT-127): 2026-02-16 | notice type pin-only (104523-2026). [source](https://ted.europa.eu/en/notice/-/detail/104523-2026)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV and the same title start within 90 days either side of that date. Window closes 2026-05-17.  
  **Happened** 2026-02-18, 5 days later: Valsts aizsardzības militāro objektu un iepirkumu centrs, Kanalizācijas sistēmu skalošana, tīrīšana, utilizācija un asenizācija. [ted:115555-2026](https://ted.europa.eu/en/notice/-/detail/115555-2026)
- **Saw** 2026-06-24: Stadt Offenburg, Fachbereich Bauservice, Zentrale Vergabestelle, Germany – Siteworks – Heizzentrale Schulcampus Zell-Weierbach, Baustelleneinrichtung | planned date of the contract notice (BT-127): 2026-07-28 | notice type pin-rtl (430889-2026). [source](https://ted.europa.eu/en/notice/-/detail/430889-2026)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV and the same title start within 90 days either side of that date. Window closes 2026-10-26.  
  **Happened** 2026-07-30, 36 days later: Stadt Offenburg, Fachbereich Bauservice, Zentrale Vergabestelle, Heizzentrale Schulcampus Zell-Weierbach, Baustelleneinrichtung. [ted:527014-2026](https://ted.europa.eu/en/notice/-/detail/527014-2026)

Signals with no tender (false alarms): 2023-10-02 Etelä-Karjalan hyvinvointialue (593100-2023); 2024-08-27 Land Tirol (513452-2024); 2025-06-13 Landkreis Wunsiedel i. Fichtelgebirge (383369-2025).
Tenders with no signal (misses): [ted:824549-2026](https://ted.europa.eu/en/notice/-/detail/824549-2026) 2026-11-27; [ted:824558-2026](https://ted.europa.eu/en/notice/-/detail/824558-2026) 2026-11-27; [ted:824560-2026](https://ted.europa.eu/en/notice/-/detail/824560-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
