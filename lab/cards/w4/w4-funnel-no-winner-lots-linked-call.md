# PARTIAL: TED tender with some lots left without a winner, then a call that names it or carries the same buyer reference number

**Idea.** A buyer publishes a tender with some lots left without a winner on TED; the call that follows from the same buyer formally names that notice or carries the same buyer reference number (TED field BT-22).
**Rule.** If a TED result notice leaves at least one lot but not all lots without a winner, expect a call on TED from the same buyer, in another procedure, that formally names that notice or carries the same buyer reference number (TED field BT-22) within 365 days.
**Kind of demand.** re-tender. **Join.** exact identifier. **Source.** TED (Official Journal S), all notices

**Verdict: PARTIAL.** fails: hit rate (1.6%, 95% interval 1.5% to 1.8% (lower end must reach 10%))

| | |
|---|---|
| Signals | 41855 in the file, 24059 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 1.6%: 385 of 24059 (95% interval 1.5% to 1.8%) |
| Baseline 1: same organisations, random days away from the signal's own window | 91% (organisation level; after the signal: 96%; n=21990) |
| Baseline 2: matched organisations without the signal | 74% (9662 control organisations) |
| Same organisations, same length of time just before the signal | 97% |
| Lift over random days | 1.06 (95% interval 1.05 to 1.06) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.30 (95% interval 1.29 to 1.31) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 0 of 560 codes ever seen in a notice |
| Lead time (signal to tender) | median 34.0 days; middle half 13.0 to 98.0; 54% at least 30 days ahead (n=385) |
| Real tenders in scope | 579040; caught 744 (0.1%); missed 578296 |
| Of those in Viran's dataset | 6656 in scope, 10 caught |

## What to tune: how long we wait for the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 37618 | 1.1% (401) | 0.1% (538 of 579040) | 1.08 |
| balanced | 365 | 24059 | 1.6% (385) | 0.1% (744 of 579040) | 1.06 |
| wide | 540 | 15965 | 1.7% (268) | 0.1% (758 of 579040) | 1.05 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 24059 scoreable signals (need 30)
- FAIL **hit rate**: 1.6%, 95% interval 1.5% to 1.8% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 560 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.06 (95% interval 1.05 to 1.06) over a baseline of 91%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 34.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-06-26: before 1.6% (274 of 16867), after 1.5% (111 of 7192)

## Leakage
- Signals with any linked tender: 560. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 50 (13%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 41855.
- Codes seen in any notice: 560; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2025-06-26: before 1.6% (274 of 16867), after 1.5% (111 of 7192). Holds.

## Organisations
- 13592 organisations in the signals, 13592 found as buyers in the corpus (3525 exact name, 0 by name inside name, 0 by key words, 10067 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-10-22: Hrvatska agencija za poljoprivredu i hranu, Usluge čišćenja poslovnih prostorija (639489-2024). [source](https://ted.europa.eu/en/notice/-/detail/639489-2024)  
  **Predicted** If a TED result notice leaves at least one lot but not all lots without a winner, expect a call on TED from the same buyer, in another procedure, that formally names that notice or carries the same buyer reference number (TED field BT-22) within 365 days. Window closes 2025-10-22.  
  **Happened** 2024-11-04, 13 days later: Hrvatska agencija za poljoprivredu i hranu, Usluge čišćenja poslovnih prostorija. [ted:667480-2024](https://ted.europa.eu/en/notice/-/detail/667480-2024)
- **Saw** 2025-02-18: ORASUL HATEG, Achizitie infrastructura informatica de digitalizare a Primariei orasului Hateg   in cadrul proiectului ,,Digitalizarea Orasului Hateg, prin dezvoltarea infrast (109162-2025). [source](https://ted.europa.eu/en/notice/-/detail/109162-2025)  
  **Predicted** If a TED result notice leaves at least one lot but not all lots without a winner, expect a call on TED from the same buyer, in another procedure, that formally names that notice or carries the same buyer reference number (TED field BT-22) within 365 days. Window closes 2026-02-18.  
  **Happened** 2025-03-24, 34 days later: ORASUL HATEG, Achizitie infrastructura informatica de digitalizare a Primariei orasului Hateg   in cadrul proiectului ,,Digitalizarea Orasului Hateg, prin dezvoltarea infrastructurii ITS/alte infrastructuri TIC”. [ted:186174-2025](https://ted.europa.eu/en/notice/-/detail/186174-2025)
- **Saw** 2025-07-15: Klinički bolnički centar Zagreb, Nabava medicinskog potrošnog materijala i hemokultura za potrebe mikrobiologije (462427-2025). [source](https://ted.europa.eu/en/notice/-/detail/462427-2025)  
  **Predicted** If a TED result notice leaves at least one lot but not all lots without a winner, expect a call on TED from the same buyer, in another procedure, that formally names that notice or carries the same buyer reference number (TED field BT-22) within 365 days. Window closes 2026-07-15.  
  **Happened** 2025-10-21, 98 days later: Klinički bolnički centar Zagreb, Nabava medicinskog potrošnog materijala i hemokultura za potrebe mikrobiologije. [ted:692064-2025](https://ted.europa.eu/en/notice/-/detail/692064-2025)
- **Saw** 2025-09-12: Banca Nationala a Romaniei, Servicii de întreținere, reparare și servicii conexe a autovehiculelor și a echipamentelor conexe pentru autovehiculele proprietatea BNR (598541-2025). [source](https://ted.europa.eu/en/notice/-/detail/598541-2025)  
  **Predicted** If a TED result notice leaves at least one lot but not all lots without a winner, expect a call on TED from the same buyer, in another procedure, that formally names that notice or carries the same buyer reference number (TED field BT-22) within 365 days. Window closes 2026-09-12.  
  **Happened** 2025-09-18, 6 days later: Banca Nationala a Romaniei, Servicii de întreținere, reparare și servicii conexe a autovehiculelor și a echipamentelor conexe pentru autovehiculele proprietatea BNR (lot 1, 9 si 10). [ted:611065-2025](https://ted.europa.eu/en/notice/-/detail/611065-2025)
- **Saw** 2025-10-20: Direcția Generală de Protecție Internă, ,,Laborator de evaluare a produselor software/hardware,, finantat din Sistem de alertă timpurie -SAT (Early warning system), în cadrul Planului Național de Redr (689399-2025). [source](https://ted.europa.eu/en/notice/-/detail/689399-2025)  
  **Predicted** If a TED result notice leaves at least one lot but not all lots without a winner, expect a call on TED from the same buyer, in another procedure, that formally names that notice or carries the same buyer reference number (TED field BT-22) within 365 days. Window closes 2026-10-20.  
  **Happened** 2026-04-16, 178 days later: Direcția Generală de Protecție Internă, Reluare procedura de atribuire  ,,Laborator de evaluare a produselor software/hardware,, Lotul nr. 3 si Lotul nr. 9 finantat din Sistem de alertă timpurie -SAT (Early warning system), în cadrul Planului Național de Redresare și Reziliență, Componenta 7 - Transformare digitală. [ted:259909-2026](https://ted.europa.eu/en/notice/-/detail/259909-2026)

Signals with no tender (false alarms): 2024-09-17 Spitalul de Boli Infectioase si Tropicale "Dr. Victor Babes" (557582-2024); 2024-07-12 INSPECTORATUL GENERAL AL POLITIEI ROMANE (419207-2024); 2025-10-08 SPITALUL DE PSIHIATRIE SI PENTRU MASURI DE SIGURANTA PADURENI GRAJDURI (660973-2025).
Tenders with no signal (misses): [ted:824546-2026](https://ted.europa.eu/en/notice/-/detail/824546-2026) 2026-11-27; [ted:824547-2026](https://ted.europa.eu/en/notice/-/detail/824547-2026) 2026-11-27; [ted:824549-2026](https://ted.europa.eu/en/notice/-/detail/824549-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27; plus lab/corpus_extra/w4-funnel-ted-named-or-same-reference.jsonl (52539 tenders). Thresholds: lab/bench.py, top of file.
