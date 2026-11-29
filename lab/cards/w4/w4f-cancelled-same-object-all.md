# PARTIAL: A tender ends with no winner, and the same object comes back: every such notice since October 2023

**Idea.** A tender that ends without a winner (cancelled, no offers, all offers rejected, budget too small) leaves the need in place, so the buyer comes back with a new call.
**Rule.** If a buyer's result notice reports no winner in any lot, expect a new call from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED result notices (eForms) in which no lot got a winner

**Verdict: PARTIAL.** fails: lead time (median 25.0 days (need 30))

| | |
|---|---|
| Signals | 107121 in the file, 89604 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 29%: 25969 of 89604 (95% interval 29% to 29%) |
| Baseline 1: same organisations, random days away from the signal's own window | 9.0% (organisation level; after the signal: 29%; n=88573) |
| Baseline 2: matched organisations without the signal | 0.2% (10292 control organisations) |
| Same organisations, same length of time just before the signal | 27% |
| Lift over random days | 3.21 (95% interval 3.13 to 3.28) |
| Lift over matched organisations | 161.00 (95% interval 137.95 to 187.91) |
| Lead time (signal to tender) | median 25.0 days; middle half 8.0 to 65.0; 45% at least 30 days ahead (n=25969) |
| Real tenders in scope | 1017909; caught 49316 (4.8%); missed 968593 |
| Of those in Viran's dataset | 9263 in scope, 515 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 98321 | 24% (23741) | 3.8% (38157 of 1017909) | 4.12 |
| balanced | 180 | 89604 | 29% (25969) | 4.8% (49316 of 1017909) | 3.21 |
| wide | 365 | 72741 | 34% (24398) | 6.0% (61304 of 1017909) | 2.41 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 89604 scoreable signals (need 30)
- PASS **hit rate**: 29%, 95% interval 29% to 29% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 3.21 (95% interval 3.13 to 3.28) over a baseline of 9.0%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 161.00 (95% interval 137.95 to 187.91) over a baseline of 0.2%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 1.0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 25.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-08-08: before 28% (17522 of 62793), after 32% (8447 of 26811)

## Leakage
- Signals with any linked tender: 35687. Tender on or before the signal (and none after): 0. Same procedure as the signal: 484. Share not ahead: 1.0%.
- Hits inside 7 days: 5240 (20%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 107121.

## Out of time
- cut 2025-08-08: before 28% (17522 of 62793), after 32% (8447 of 26811). Holds.

## Organisations
- 27445 organisations in the signals, 27445 found as buyers in the corpus (27445 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-01-14: Szpital Wojewódzki im. Kardynała Stefana Wyszyńskiego w Łomży, Result notice with no winner: Dostawa endoprotez, implantów i innego asortymentu do zabiegów ortopedycznych dla Szpitala Wojewódzkiego im. Kardynała Stefana Wyszyńskiego w Łomży. [source](https://ted.europa.eu/en/notice/-/detail/24064-2025)  
  **Predicted** If a buyer's result notice reports no winner in any lot, expect a new call from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days. Window closes 2025-07-13.  
  **Happened** 2025-01-17, 3 days later: Szpital Wojewódzki im. Kardynała Stefana Wyszyńskiego w Łomży, Dostawa endoprotez, implantów i innego asortymentu do zabiegów ortopedycznych dla Szpitala Wojewódzkiego im. Kardynała Stefana Wyszyńskiego w Łomży. [ted:32832-2025](https://ted.europa.eu/en/notice/-/detail/32832-2025)
- **Saw** 2025-06-02: Všeobecná fakultní nemocnice v Praze, Result notice with no winner: Optika pro hysteroskop – 2 ks - Opakovaná. [source](https://ted.europa.eu/en/notice/-/detail/354122-2025)  
  **Predicted** If a buyer's result notice reports no winner in any lot, expect a new call from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days. Window closes 2025-11-29.  
  **Happened** 2025-06-10, 8 days later: Všeobecná fakultní nemocnice v Praze, Optika pro hysteroskop – 2 ks – Opakovaná II. [ted:372293-2025](https://ted.europa.eu/en/notice/-/detail/372293-2025)
- **Saw** 2025-07-30: Miasto Zamość, Result notice with no winner: Dostawa sprzętu komputerowego oraz oprogramowania dla szkół ponadpodstawowych Miasta Zamość w ramach projektu „Rozwój kształcenia zawodowego szkół
Miasta Zamość II”. [source](https://ted.europa.eu/en/notice/-/detail/498058-2025)  
  **Predicted** If a buyer's result notice reports no winner in any lot, expect a new call from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days. Window closes 2026-01-26.  
  **Happened** 2025-10-03, 65 days later: Miasto Zamość, Dostawa sprzętu komputerowego oraz oprogramowania dla szkół ponadpodstawowych Miasta Zamość w ramach projektu „Rozwój kształcenia zawodowego szkół
Miasta Zamość II”. [ted:646975-2025](https://ted.europa.eu/en/notice/-/detail/646975-2025)
- **Saw** 2025-08-08: Pohjois-Karjalan hankintatoimi, Result notice with no winner: Kontiolahden itsepalveluaseman tietojärjestelmä ja automaatiourakka, Puhas Oy. [source](https://ted.europa.eu/en/notice/-/detail/520035-2025)  
  **Predicted** If a buyer's result notice reports no winner in any lot, expect a new call from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days. Window closes 2026-02-04.  
  **Happened** 2025-09-02, 25 days later: Pohjois-Karjalan hankintatoimi, Kontiolahden itsepalveluaseman tietojärjestelmä ja automaatiourakka, Puhas Oy, uudelleenkilpailutus. [ted:570196-2025](https://ted.europa.eu/en/notice/-/detail/570196-2025)
- **Saw** 2026-02-26: Toerisme Vlaanderen, Result notice with no winner: Slopen van bovengrondse hospitaalvleugel en asbestverwijdering. [source](https://ted.europa.eu/en/notice/-/detail/136406-2026)  
  **Predicted** If a buyer's result notice reports no winner in any lot, expect a new call from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days. Window closes 2026-08-25.  
  **Happened** 2026-06-24, 118 days later: Toerisme Vlaanderen, Slopen van bovengrondse hospitaalvleugel en asbestverwijdering. [ted:428303-2026](https://ted.europa.eu/en/notice/-/detail/428303-2026)

Signals with no tender (false alarms): 2023-10-02 Onderwijsstichting Zelfstandige Gymnasia; 2024-08-16 SAKO Brno SOLAR a.s.; 2025-06-24 Komenda Wojewódzka Państwowej Straży Pożarnej w Rzeszowie.
Tenders with no signal (misses): [ted:824546-2026](https://ted.europa.eu/en/notice/-/detail/824546-2026) 2026-11-27; [ted:824549-2026](https://ted.europa.eu/en/notice/-/detail/824549-2026) 2026-11-27; [ted:824552-2026](https://ted.europa.eu/en/notice/-/detail/824552-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
