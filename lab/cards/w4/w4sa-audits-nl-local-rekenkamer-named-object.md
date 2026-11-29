# PARTIAL: Netherlands: local audit office report about a named municipal building to be built, replaced or renovated

**Idea.** Dutch municipalities and provinces each have an audit office (rekenkamer). When it reports on a named building project, the municipality should tender that building.
**Rule.** If a Dutch local audit office (rekenkamer of a municipality or province) publishes a report about a named building or facility of its municipality that is to be built, replaced or renovated, that municipality publishes a tender naming the same object within 730 days.
**Kind of demand.** not stated. **Join.** same organisation plus the rule. **Source.** Library of the association of Dutch audit offices (rekenkamers.nl): all 1,442 local audit reports with a publication date from 2021-01-01 to 2026-11-26 (2,776 in the library in all), read through the site's public interface

**Verdict: PARTIAL.** fails: enough signals (5 scoreable signals (need 30)); fails: beats the same organisations on random days (lift 1.67 (95% interval 0.38 to 7.29) over a baseline of 33%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 3.57 (95% interval 0.33 to 39.24) over a baseline of 4.0%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2023-04-05: before 33% (1 of 3), after 50% (1 of 2); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 9 in the file, 5 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 40%: 2 of 5 (95% interval 12% to 77%) |
| Baseline 1: same organisations, random days away from the signal's own window | 33% (organisation level; after the signal: 67%; n=3) |
| Baseline 2: matched organisations without the signal | 4.0% (45 control organisations) |
| Same organisations, same length of time just before the signal | 0% |
| Lift over random days | 1.67 (95% interval 0.38 to 7.29) |
| Lift over matched organisations | 3.57 (95% interval 0.33 to 39.24) |
| Lead time (signal to tender) | median 253.5 days; middle half 192.8 to 314.2; 100% at least 30 days ahead (n=2) |
| Real tenders in scope | 636; caught 3 (0.5%); missed 633 |
| Of those in Viran's dataset | 2 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 9 | 11% (1) | 0.3% (2 of 636) | 1.02 |
| balanced | 730 | 5 | 40% (2) | 0.5% (3 of 636) | 1.67 |
| wide | 1095 | 4 | 50% (2) | 0.5% (3 of 636) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 5 scoreable signals (need 30)
- PASS **hit rate**: 40%, 95% interval 12% to 77% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.67 (95% interval 0.38 to 7.29) over a baseline of 33%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 3.57 (95% interval 0.33 to 39.24) over a baseline of 4.0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 253.5 days (need 30)
- FAIL **holds after the cut date**: cut 2023-04-05: before 33% (1 of 3), after 50% (1 of 2); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 2. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-04-05: before 33% (1 of 3), after 50% (1 of 2); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 9 organisations in the signals, 9 found as buyers in the corpus (9 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-10-21: Gemeente Coevorden, New build or renovation of the secondary school De Nieuwe Veste | Rekenkamerbrief nieuwbouw/renovatie van scholengemeenschap De Nieuwe Veste te Coevorden en grote projecten (NLL-COEVORDEN). [source](https://www.rekenkamers.nl/rapport/rekenkamerbrief-nieuwbouw-renovatie-van-scholengemeenschap-de-nieuwe-veste-te-coevorden-en-grote-projecten/)  
  **Predicted** If a Dutch local audit office (rekenkamer of a municipality or province) publishes a report about a named building or facility of its municipality that is to be built, replaced or renovated, that municipality publishes a tender naming the same object within 730 days. Window closes 2023-10-21.  
  **Happened** 2022-10-31, 375 days later: Gemeente Coevorden, Architecten dienstverlening en Installatieadvies. [ted:603282-2022](https://ted.europa.eu/en/notice/-/detail/603282-2022)
- **Saw** 2023-09-28: Gemeente Oldambt, New town hall Oldambt (Poort van Winschoten) | Rapport nieuwbouw gemeentehuis Oldambt (NLL-OLDAMBT). [source](https://www.rekenkamers.nl/rapport/rapport-nieuwbouw-gemeentehuis-oldambt/)  
  **Predicted** If a Dutch local audit office (rekenkamer of a municipality or province) publishes a report about a named building or facility of its municipality that is to be built, replaced or renovated, that municipality publishes a tender naming the same object within 730 days. Window closes 2025-09-27.  
  **Happened** 2024-02-07, 132 days later: Gemeente Oldambt, Europees niet-openbare aanbesteding - Bouw gemeentehuis Oldambt inclusief installaties. [ted:81237-2024](https://ted.europa.eu/en/notice/-/detail/81237-2024)

Signals with no tender (false alarms): 2023-04-05 Gemeente Kapelle (NLL-KAPELLE); 2024-08-26 Gemeente 's-Hertogenbosch (NLL-DENBOSCH); 2022-12-20 Gemeente Son en Breugel (NLL-SON).
Tenders with no signal (misses): [ted:827410-2026](https://ted.europa.eu/en/notice/-/detail/827410-2026) 2026-11-27; [ted:824339-2026](https://ted.europa.eu/en/notice/-/detail/824339-2026) 2026-11-26; [ted:810303-2026](https://ted.europa.eu/en/notice/-/detail/810303-2026) 2026-11-20.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
