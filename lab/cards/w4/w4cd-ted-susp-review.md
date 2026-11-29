# DEAD: A running tender is suspended because of a complaint to the review body

**Idea.** A complaint that stops a running tender can end in a cancellation and a new call.
**Rule.** If a buyer publishes a change notice saying the running call is suspended for a review, expect a NEW call (a different procedure) from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED change notices (eForms) with change reason 'suspended due to a complaint, appeal or any other action for review'

**Verdict: DEAD.** not ahead of the tender: 51% of linked signals have the tender on or before the signal or in the same procedure

| | |
|---|---|
| Signals | 381 in the file, 381 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 21%: 79 of 381 (95% interval 17% to 25%) |
| Baseline 1: same organisations, random days away from the signal's own window | 5.4% (organisation level; after the signal: 21%; n=381) |
| Baseline 2: matched organisations without the signal | 1.1% (1156 control organisations) |
| Same organisations, same length of time just before the signal | 10.0% |
| Lift over random days | 3.79 (95% interval 2.39 to 6.00) |
| Lift over matched organisations | 17.67 (95% interval 6.91 to 45.19) |
| Lead time (signal to tender) | median 37.0 days; middle half 11.5 to 76.5; 60% at least 30 days ahead (n=79) |
| Real tenders in scope | 25499; caught 162 (0.6%); missed 25337 |
| Of those in Viran's dataset | 360 in scope, 0 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 381 | 16% (62) | 0.3% (87 of 25499) | 4.11 |
| balanced | 180 | 381 | 21% (79) | 0.6% (162 of 25499) | 3.79 |
| wide | 365 | 244 | 27% (66) | 1.1% (280 of 25499) | 3.27 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 381 scoreable signals (need 30)
- PASS **hit rate**: 21%, 95% interval 17% to 25% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 3.79 (95% interval 2.39 to 6.00) over a baseline of 5.4%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 17.67 (95% interval 6.91 to 45.19) over a baseline of 1.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- FAIL **signal really ahead of the tender**: 51% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 37.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-01-05: before 20% (54 of 267), after 22% (25 of 114)

## Leakage
- Signals with any linked tender: 217. Tender on or before the signal (and none after): 0. Same procedure as the signal: 143. Share not ahead: 51%.
- Hits inside 7 days: 15 (19%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 381.

## Out of time
- cut 2026-01-05: before 20% (54 of 267), after 22% (25 of 114). Holds.

## Organisations
- 319 organisations in the signals, 319 found as buyers in the corpus (319 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-12-10: Veiligheidsregio Limburg-Noord, Change notice: procedure suspended for a review (complaint): flexibele inhuur van personeel tbv het proces infectieziekten bestrijding GGD. [source](https://ted.europa.eu/en/notice/-/detail/755013-2024)  
  **Predicted** If a buyer publishes a change notice saying the running call is suspended for a review, expect a NEW call (a different procedure) from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days. Window closes 2025-06-08.  
  **Happened** 2025-04-02, 113 days later: Veiligheidsregio Limburg-Noord, flexibele inhuur van personeel tbv het proces infectieziekten bestrijding GGD. [ted:211743-2025](https://ted.europa.eu/en/notice/-/detail/211743-2025)
- **Saw** 2024-12-27: Gemeente Texel, Change notice: procedure suspended for a review (complaint): Raamovereenkomst inventaris tijdelijke huisvestinglocaties. [source](https://ted.europa.eu/en/notice/-/detail/795706-2024)  
  **Predicted** If a buyer publishes a change notice saying the running call is suspended for a review, expect a NEW call (a different procedure) from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days. Window closes 2025-06-25.  
  **Happened** 2024-12-30, 3 days later: Gemeente Texel, Raamovereenkomst inventaris tijdelijke huisvestinglocaties. [ted:798139-2024](https://ted.europa.eu/en/notice/-/detail/798139-2024)
- **Saw** 2025-04-15: Gemeente Hilversum, Change notice: procedure suspended for a review (complaint): Concessieovereenkomst Warmtesysteem Stationsgebied Hilversum. [source](https://ted.europa.eu/en/notice/-/detail/245581-2025)  
  **Predicted** If a buyer publishes a change notice saying the running call is suspended for a review, expect a NEW call (a different procedure) from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days. Window closes 2025-10-12.  
  **Happened** 2025-05-22, 37 days later: Gemeente Hilversum, Concessie Warmtesysteem Stationsgebied Hilversum. [ted:331167-2025](https://ted.europa.eu/en/notice/-/detail/331167-2025)
- **Saw** 2025-09-15: Stichting Lentiz Onderwijsgroep, Change notice: procedure suspended for a review (complaint): Brandverzekering Lentiz Onderwijsgroep. [source](https://ted.europa.eu/en/notice/-/detail/600851-2025)  
  **Predicted** If a buyer publishes a change notice saying the running call is suspended for a review, expect a NEW call (a different procedure) from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days. Window closes 2026-03-14.  
  **Happened** 2025-09-26, 11 days later: Stichting Lentiz Onderwijsgroep, Brandverzekering Lentiz Onderwijsgroep. [ted:631733-2025](https://ted.europa.eu/en/notice/-/detail/631733-2025)
- **Saw** 2026-05-26: Verbandsgemeindeverwaltung Wonnegau, Change notice: procedure suspended for a review (complaint): Neubau einer fünfzügigen Grundschule mit Zweifeldsporthalle in 67574 Osthofen - Tischlerarbeiten. [source](https://ted.europa.eu/en/notice/-/detail/353747-2026)  
  **Predicted** If a buyer publishes a change notice saying the running call is suspended for a review, expect a NEW call (a different procedure) from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days. Window closes 2026-11-22.  
  **Happened** 2026-08-10, 76 days later: Verbandsgemeindeverwaltung Wonnegau, Neubau einer fünfzügigen Grundschule mit Zweifeldsporthalle in 67574 Osthofen - Garten- und Landschaftsbauarbeiten. [ted:552122-2026](https://ted.europa.eu/en/notice/-/detail/552122-2026)

Signals with no tender (false alarms): 2024-09-16 ΔΗΜΟΣ ΚΗΦΙΣΙΑΣ; 2025-06-17 HŽ INFRASTRUKTURA d.o.o.; 2025-12-12 ASL VCO.
Tenders with no signal (misses): [ted:824636-2026](https://ted.europa.eu/en/notice/-/detail/824636-2026) 2026-11-27; [ted:824699-2026](https://ted.europa.eu/en/notice/-/detail/824699-2026) 2026-11-27; [ted:824701-2026](https://ted.europa.eu/en/notice/-/detail/824701-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
