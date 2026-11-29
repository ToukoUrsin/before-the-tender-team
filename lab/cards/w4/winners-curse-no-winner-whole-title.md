# PARTIAL: TED: a lot closes with no winner -> same buyer relaunches the same object (stricter: first 80 characters of the title must match)

**Idea.** When a buyer's result notice says a lot got no winner, the same buyer publishes a new call for the same object within 90 days.
**Rule.** If a TED result notice reports a lot with no winner, expect a new competition notice from the same buyer in the same CPV group (3 digits) whose text contains the first 80 characters of the earlier notice's title within 90 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED result notices (eForms), all of TED: lot result BT-142 = no winner (clos-nw) or still open (open-nw)

**Verdict: PARTIAL.** fails: lead time (median 20.0 days (need 30))

| | |
|---|---|
| Signals | 20000 in the file, 18152 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 16%: 2870 of 18152 (95% interval 15% to 16%) |
| Baseline 1: same organisations, random days away from the signal's own window | 4.9% (organisation level; after the signal: 16%; n=18152) |
| Baseline 2: matched organisations without the signal | 0.2% (9978 control organisations) |
| Same organisations, same length of time just before the signal | 11% |
| Lift over random days | 3.25 (95% interval 3.03 to 3.50) |
| Lift over matched organisations | 82.25 (95% interval 58.94 to 114.77) |
| Lead time (signal to tender) | median 20.0 days; middle half 7.0 to 43.0; 36% at least 30 days ahead (n=2870) |
| Real tenders in scope | 682801; caught 5654 (0.8%); missed 677147 |
| Of those in Viran's dataset | 6829 in scope, 42 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 19365 | 10% (1982) | 0.4% (2796 of 682801) | 4.50 |
| balanced | 90 | 18152 | 16% (2870) | 0.8% (5654 of 682801) | 3.25 |
| wide | 180 | 16358 | 20% (3204) | 1.2% (8257 of 682801) | 2.48 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 18152 scoreable signals (need 30)
- PASS **hit rate**: 16%, 95% interval 15% to 16% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 3.25 (95% interval 3.03 to 3.50) over a baseline of 4.9%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 82.25 (95% interval 58.94 to 114.77) over a baseline of 0.2%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 1.5% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 20.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-12-01: before 16% (2061 of 12713), after 15% (809 of 5439)

## Leakage
- Signals with any linked tender: 4203. Tender on or before the signal (and none after): 0. Same procedure as the signal: 74. Share not ahead: 1.5%.
- Hits inside 7 days: 650 (23%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 20000.

## Out of time
- cut 2025-12-01: before 16% (2061 of 12713), after 15% (809 of 5439). Holds.

## Organisations
- 9716 organisations in the signals, 9716 found as buyers in the corpus (2269 exact name, 1 by name inside name, 0 by key words, 7446 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-03-12: Pleno del Ayuntamiento de Arnedo, Servicio de Ayuda a Domicilio | lot result codes: clos-nw | reason (BT-144): other (148954-2024). [source](https://ted.europa.eu/en/notice/-/detail/148954-2024)  
  **Predicted** If a TED result notice reports a lot with no winner, expect a new competition notice from the same buyer in the same CPV group (3 digits) whose text contains the first 80 characters of the earlier notice's title within 90 days. Window closes 2024-06-10.  
  **Happened** 2024-03-15, 3 days later: Pleno del Ayuntamiento de Arnedo, Servicio de Ayuda a Domicilio. [ted:159069-2024](https://ted.europa.eu/en/notice/-/detail/159069-2024)
- **Saw** 2024-03-13: Umeå universitet, Profilprodukter | lot result codes: clos-nw | reason (BT-144): all-rej (150578-2024). [source](https://ted.europa.eu/en/notice/-/detail/150578-2024)  
  **Predicted** If a TED result notice reports a lot with no winner, expect a new competition notice from the same buyer in the same CPV group (3 digits) whose text contains the first 80 characters of the earlier notice's title within 90 days. Window closes 2024-06-11.  
  **Happened** 2024-04-25, 43 days later: Mittuniversitetet, Profilprodukter. [ted:245704-2024](https://ted.europa.eu/en/notice/-/detail/245704-2024)
- **Saw** 2024-06-19: Stadt Bocholt, Grünzug Fildeken-Rosenberg: Garten- und Landschaftsbauarbeiten | lot result codes: clos-nw | reason (BT-144): all-rej (361042-2024). [source](https://ted.europa.eu/en/notice/-/detail/361042-2024)  
  **Predicted** If a TED result notice reports a lot with no winner, expect a new competition notice from the same buyer in the same CPV group (3 digits) whose text contains the first 80 characters of the earlier notice's title within 90 days. Window closes 2024-09-17.  
  **Happened** 2024-08-26, 68 days later: Stadt Bocholt, Grünzug Fildeken-Rosenberg: Garten- und Landschaftsbauarbeiten. [ted:510629-2024](https://ted.europa.eu/en/notice/-/detail/510629-2024)
- **Saw** 2024-09-04: Landeswohlfahrtsverband Hessen - Zentrale Vergabestelle, Schülerbeförderung am Schulstandort Friedberg | lot result codes: clos-nw | reason (BT-144): no-rece (530422-2024). [source](https://ted.europa.eu/en/notice/-/detail/530422-2024)  
  **Predicted** If a TED result notice reports a lot with no winner, expect a new competition notice from the same buyer in the same CPV group (3 digits) whose text contains the first 80 characters of the earlier notice's title within 90 days. Window closes 2024-12-03.  
  **Happened** 2024-09-24, 20 days later: Landeswohlfahrtsverband Hessen - Zentrale Vergabestelle, Schülerbeförderung am Schulstandort Friedberg. [ted:572825-2024](https://ted.europa.eu/en/notice/-/detail/572825-2024)
- **Saw** 2025-08-01: ANDRAGOŠKI CENTER REPUBLIKE SLOVENIJE, Zakup oglasnega prostora v medijih za projekt »Ozaveščanje, obveščanje različnih javnosti in spodbujanje k večji vključenosti v vseživljenjsko učenje« | lot result codes: clos-nw | reason (BT-144): other (504860-2025). [source](https://ted.europa.eu/en/notice/-/detail/504860-2025)  
  **Predicted** If a TED result notice reports a lot with no winner, expect a new competition notice from the same buyer in the same CPV group (3 digits) whose text contains the first 80 characters of the earlier notice's title within 90 days. Window closes 2025-10-30.  
  **Happened** 2025-08-08, 7 days later: ANDRAGOŠKI CENTER REPUBLIKE SLOVENIJE, Zakup oglasnega prostora v medijih za projekt »Ozaveščanje, obveščanje različnih javnosti in spodbujanje k večji vključenosti v vseživljenjsko učenje«. [ted:522653-2025](https://ted.europa.eu/en/notice/-/detail/522653-2025)

Signals with no tender (false alarms): 2024-01-03 Cēsu novada Priekuļu apvienības pārvalde (3567-2024); 2024-12-20 Akademiska Hus Aktiebolag (783525-2024); 2025-11-04 Synd. Mixte Collecte des déchets ValDem (729706-2025).
Tenders with no signal (misses): [ted:824546-2026](https://ted.europa.eu/en/notice/-/detail/824546-2026) 2026-11-27; [ted:824547-2026](https://ted.europa.eu/en/notice/-/detail/824547-2026) 2026-11-27; [ted:824549-2026](https://ted.europa.eu/en/notice/-/detail/824549-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
