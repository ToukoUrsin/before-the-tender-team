# DEAD: Control: a notice only mentions a new tender, and no call is out yet

**Idea.** Control for the two no-call-yet bridge files: the same restriction, but the notice only mentions a new tender without saying the contract runs until it.
**Rule.** If a modification or direct-award notice mentions a new tender and the buyer has had no call out for that object for a year, expect a new call from the same buyer for the same object within 365 days. The same object = the call's title, lots or description contain the two most distinctive words of the old contract's title, and it shares the CPV division.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED (Tenders Electronic Daily), all contract modification notices and direct-award notices 2023-01-02..2026-11-27 from the bulk packages, full-text classified in 24 languages

**Verdict: DEAD.** no better than the same organisations on a random day: lift 0.88, interval 0.75 to 1.05, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 2131 in the file, 1535 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 14%: 209 of 1535 (95% interval 12% to 15%) |
| Baseline 1: same organisations, random days away from the signal's own window | 15% (organisation level; after the signal: 14%; n=1535) |
| Baseline 2: matched organisations without the signal | 1.8% (3254 control organisations) |
| Same organisations, same length of time just before the signal | 2.9% |
| Lift over random days | 0.88 (95% interval 0.75 to 1.05) |
| Lift over matched organisations | 7.40 (95% interval 5.03 to 10.89) |
| Lead time (signal to tender) | median 119.0 days; middle half 42.0 to 243.0; 82% at least 30 days ahead (n=209) |
| Real tenders in scope | 178181; caught 544 (0.3%); missed 177637 |
| Of those in Viran's dataset | 1477 in scope, 4 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 1833 | 8.1% (149) | 0.2% (315 of 178181) | 1.03 |
| balanced | 365 | 1535 | 14% (209) | 0.3% (544 of 178181) | 0.88 |
| wide | 730 | 1017 | 21% (209) | 0.5% (914 of 178181) | 0.73 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1535 scoreable signals (need 30)
- PASS **hit rate**: 14%, 95% interval 12% to 15% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.88 (95% interval 0.75 to 1.05) over a baseline of 15%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 7.40 (95% interval 5.03 to 10.89) over a baseline of 1.8%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0.3% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 119.0 days (need 30)
- FAIL **holds after the cut date**: cut 2025-01-07: before 14% (151 of 1076), after 13% (58 of 459)

## Leakage
- Signals with any linked tender: 363. Tender on or before the signal (and none after): 0. Same procedure as the signal: 1. Share not ahead: 0.3%.
- Hits inside 7 days: 6 (2.9%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 2131.

## Out of time
- cut 2025-01-07: before 14% (151 of 1076), after 13% (58 of 459). Does not hold.

## Organisations
- 1139 organisations in the signals, 1139 found as buyers in the corpus (441 exact name, 0 by name inside name, 0 by key words, 698 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-02-01: Politechnika Warszawska, 00-661 Warszawa, Pl. Politechniki 1, Filia w Płocku, ul. Łukasiewicza 17, 09-400 Płock, Contract extended until the new tender ("nowego wykonawcy"): Sukcesywna dostawa materiałów biurowych i papieru kserograficznego dla Politechniki Warszawskiej Filii w Płocku (65183-2023). [source](https://ted.europa.eu/en/notice/-/detail/65183-2023)  
  **Predicted** If a modification or direct-award notice mentions a new tender and the buyer has had no call out for that object for a year, expect a new call from the same buyer for the same object within 365 days. The same object = the call's title, lots or description contain the two most distinctive words of the old contract's title, and it shares the CPV division. Window closes 2024-02-01.  
  **Happened** 2023-03-15, 42 days later: Politechnika Warszawska, 00-661 Warszawa, Pl. Politechniki 1, Filia w Płocku, ul. Łukasiewicza 17, 09-400 Płock, Sukcesywna dostawa materiałów biurowych i papieru kserograficznego dla Politechniki Warszawskiej Filii w Płocku. [ted:155354-2023](https://ted.europa.eu/en/notice/-/detail/155354-2023)
- **Saw** 2024-01-12: Universidad de Santiago de Compostela, Contract extended until the new tender ("nueva licitación"): Contratación de pólizas de seguros para la USC (20970-2024). [source](https://ted.europa.eu/en/notice/-/detail/20970-2024)  
  **Predicted** If a modification or direct-award notice mentions a new tender and the buyer has had no call out for that object for a year, expect a new call from the same buyer for the same object within 365 days. The same object = the call's title, lots or description contain the two most distinctive words of the old contract's title, and it shares the CPV division. Window closes 2025-01-11.  
  **Happened** 2024-01-30, 18 days later: Universidade de Santiago de Compostela, 603A-24 Contratación de póliza de seguros para daños materiales en la USC. [ted:60098-2024](https://ted.europa.eu/en/notice/-/detail/60098-2024)
- **Saw** 2024-02-02: Office of the Attorney General, Contract extended until the new tender ("new procurement competition"): The processing and publication of structured electronic legislation on-line (68367-2024). [source](https://ted.europa.eu/en/notice/-/detail/68367-2024)  
  **Predicted** If a modification or direct-award notice mentions a new tender and the buyer has had no call out for that object for a year, expect a new call from the same buyer for the same object within 365 days. The same object = the call's title, lots or description contain the two most distinctive words of the old contract's title, and it shares the CPV division. Window closes 2025-02-01.  
  **Happened** 2024-10-02, 243 days later: Office of the Attorney General_435, Electronic Legislation Publication Services for the Irish Statute Book (eISB). [ted:591446-2024](https://ted.europa.eu/en/notice/-/detail/591446-2024)
- **Saw** 2024-10-22: HOSPITAL UNIVERSITARIO INFANTA LEONOR, Contract extended until the new tender ("nueva licitación"): Adquisición de lentes intraoculares para el Hospital Universitario Infanta Leonor (6 lotes) (640580-2024). [source](https://ted.europa.eu/en/notice/-/detail/640580-2024)  
  **Predicted** If a modification or direct-award notice mentions a new tender and the buyer has had no call out for that object for a year, expect a new call from the same buyer for the same object within 365 days. The same object = the call's title, lots or description contain the two most distinctive words of the old contract's title, and it shares the CPV division. Window closes 2025-10-22.  
  **Happened** 2025-02-18, 119 days later: Hospital Universitario Infanta Leonor, Adquisición de lentes intraoculares para el Hospital Universitario Infanta Leonor (6 Lotes). [ted:109599-2025](https://ted.europa.eu/en/notice/-/detail/109599-2025)
- **Saw** 2025-01-08: Dopravný podnik mesta Košice, akciová spoločnosť, Contract extended until the new tender ("nového verejného obstarávania"): Stavebný dozor – Modernizácia údržbovej základne v Košiciach, realizácia – I. etapa (10250-2025). [source](https://ted.europa.eu/en/notice/-/detail/10250-2025)  
  **Predicted** If a modification or direct-award notice mentions a new tender and the buyer has had no call out for that object for a year, expect a new call from the same buyer for the same object within 365 days. The same object = the call's title, lots or description contain the two most distinctive words of the old contract's title, and it shares the CPV division. Window closes 2026-01-08.  
  **Happened** 2025-11-07, 303 days later: Dopravný podnik mesta Košice, akciová spoločnosť, Modernizácia údržbovej základne v Košiciach, 3.etapa - PD. [ted:741467-2025](https://ted.europa.eu/en/notice/-/detail/741467-2025)

Signals with no tender (false alarms): 2023-01-02 Delegación de Economía y Hacienda en Barcelona (2185-2023); 2023-11-28 Land Berlin, vertreten durch die Tempelhof Projekt GmbH (720797-2023); 2024-12-12 Dirección General — Osakidetza (759018-2024).
Tenders with no signal (misses): [ted:824549-2026](https://ted.europa.eu/en/notice/-/detail/824549-2026) 2026-11-27; [ted:824558-2026](https://ted.europa.eu/en/notice/-/detail/824558-2026) 2026-11-27; [ted:824560-2026](https://ted.europa.eu/en/notice/-/detail/824560-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
