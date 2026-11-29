# PARTIAL: A tender for construction materials or machinery ends with no winner, and comes back

**Idea.** A supply tender for construction materials or construction machinery that ends without a winner comes back as a new call.
**Rule.** If a buyer's result notice for construction materials or machinery (CPV 44, 43) reports no winner in any lot, expect a new call from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED result notices (eForms), construction materials (CPV 44) and construction machinery (CPV 43), no lot got a winner

**Verdict: PARTIAL.** fails: lead time (median 24.0 days (need 30))

| | |
|---|---|
| Signals | 1308 in the file, 1308 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 29%: 380 of 1308 (95% interval 27% to 32%) |
| Baseline 1: same organisations, random days away from the signal's own window | 5.4% (organisation level; after the signal: 29%; n=1308) |
| Baseline 2: matched organisations without the signal | 0.1% (3294 control organisations) |
| Same organisations, same length of time just before the signal | 18% |
| Lift over random days | 5.39 (95% interval 4.23 to 6.87) |
| Lift over matched organisations | 345.91 (95% interval 53.32 to 2244.17) |
| Lead time (signal to tender) | median 24.0 days; middle half 7.8 to 62.0; 46% at least 30 days ahead (n=380) |
| Real tenders in scope | 123775; caught 519 (0.4%); missed 123256 |
| Of those in Viran's dataset | 1515 in scope, 3 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 1308 | 25% (324) | 0.3% (407 of 123775) | 7.34 |
| balanced | 180 | 1308 | 29% (380) | 0.4% (519 of 123775) | 5.39 |
| wide | 365 | 1049 | 33% (346) | 0.5% (649 of 123775) | 3.60 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1308 scoreable signals (need 30)
- PASS **hit rate**: 29%, 95% interval 27% to 32% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 5.39 (95% interval 4.23 to 6.87) over a baseline of 5.4%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 345.91 (95% interval 53.32 to 2244.17) over a baseline of 0.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0.7% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 24.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-09-15: before 28% (256 of 915), after 32% (124 of 393)

## Leakage
- Signals with any linked tender: 447. Tender on or before the signal (and none after): 0. Same procedure as the signal: 3. Share not ahead: 0.7%.
- Hits inside 7 days: 83 (22%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 1308.

## Out of time
- cut 2025-09-15: before 28% (256 of 915), after 32% (124 of 393). Holds.

## Organisations
- 913 organisations in the signals, 913 found as buyers in the corpus (913 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-07-26: Trollhättans kommun, Result notice, no winner in any lot (other reason): Ramavtal Uthyrningsmaterial för bygg, anläggning. [source](https://ted.europa.eu/en/notice/-/detail/451003-2024)  
  **Predicted** If a buyer's result notice for construction materials or machinery (CPV 44, 43) reports no winner in any lot, expect a new call from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days. Window closes 2025-01-22.  
  **Happened** 2024-09-26, 62 days later: Trollhättans kommun, Ramavtal Uthyrningsmaterial för bygg, anläggning 2025. [ted:580084-2024](https://ted.europa.eu/en/notice/-/detail/580084-2024)
- **Saw** 2025-05-23: Česká zemědělská univerzita v Praze, Result notice, no winner in any lot (several reasons): Dodávka modulového objektu Envicentra Chodov -III.. [source](https://ted.europa.eu/en/notice/-/detail/333823-2025)  
  **Predicted** If a buyer's result notice for construction materials or machinery (CPV 44, 43) reports no winner in any lot, expect a new call from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days. Window closes 2025-11-19.  
  **Happened** 2025-05-26, 3 days later: Česká zemědělská univerzita v Praze, Dodávka modulového objektu Envicentra Chodov – IV.. [ted:337888-2025](https://ted.europa.eu/en/notice/-/detail/337888-2025)
- **Saw** 2026-03-27: Pohjois-Pohjanmaan hyvinvointialue, Result notice, no winner in any lot (technical or procedural error): Lukko- ja oviautomatiikkatarvikkeet ja niihin liittyvät palvelut. [source](https://ted.europa.eu/en/notice/-/detail/214007-2026)  
  **Predicted** If a buyer's result notice for construction materials or machinery (CPV 44, 43) reports no winner in any lot, expect a new call from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days. Window closes 2026-09-23.  
  **Happened** 2026-07-21, 116 days later: Pohjois-Pohjanmaan hyvinvointialue, Lukko- ja oviautomatiikkatarvikkeet ja niihin liittyvät palvelut. [ted:504210-2026](https://ted.europa.eu/en/notice/-/detail/504210-2026)
- **Saw** 2026-04-13: Landkreis Schaumburg - Vergabestelle, Result notice, no winner in any lot (change of needs): Modernisierung Gymnasium Adolfinum -  Herstellung einer Interimsschule. [source](https://ted.europa.eu/en/notice/-/detail/249685-2026)  
  **Predicted** If a buyer's result notice for construction materials or machinery (CPV 44, 43) reports no winner in any lot, expect a new call from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days. Window closes 2026-10-10.  
  **Happened** 2026-05-06, 23 days later: Landkreis Schaumburg - Vergabestelle, Modernisierung Gymnasium Adolfinum - Herstellung einer Interimsschule. [ted:310865-2026](https://ted.europa.eu/en/notice/-/detail/310865-2026)
- **Saw** 2026-05-19: Västra Götalandsregionen, Result notice, no winner in any lot (other reason): VF- SERVICEAVTAL FÖR DRIFT OCH UNDERHÅLL AV PORTAR, OMR BUS. [source](https://ted.europa.eu/en/notice/-/detail/342733-2026)  
  **Predicted** If a buyer's result notice for construction materials or machinery (CPV 44, 43) reports no winner in any lot, expect a new call from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days. Window closes 2026-11-15.  
  **Happened** 2026-05-26, 7 days later: Västra Götalandsregionen, VF- SERVICEAVTAL FÖR DRIFT OCH UNDERHÅLL AV PORTAR, OMR GBG. [ted:354710-2026](https://ted.europa.eu/en/notice/-/detail/354710-2026)

Signals with no tender (false alarms): 2024-01-08 Wismut GmbH; 2024-10-23 Transports publics de la région lausannoise sa; 2025-08-04 Deutsches Zentrum für Luft- und Raumfahrt e.V. (DLR) - Lampoldshausen.
Tenders with no signal (misses): [ted:824578-2026](https://ted.europa.eu/en/notice/-/detail/824578-2026) 2026-11-27; [ted:824604-2026](https://ted.europa.eu/en/notice/-/detail/824604-2026) 2026-11-27; [ted:824612-2026](https://ted.europa.eu/en/notice/-/detail/824612-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
