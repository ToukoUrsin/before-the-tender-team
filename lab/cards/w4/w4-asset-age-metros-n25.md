# PARTIAL: Fleet age: metro series reach age 25 (transphoto.org rosters, archived copies; clean tender filter)

**Idea.** A city's metro series of 5 or more cars turns 25 (or is already older when first seen): expect the operator's call for new metro cars.
**Rule.** If a series of 5+ metro cars reaches age 25 at a city operator (or is already older, up to 60, when first seen), expect the operator's call for the purchase of new passenger rail cars (main CPV 34622200, 34622400 or 34622000, supplies; metro cars have no CPV code of their own) on TED within 36 months.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** transphoto.org vehicle rosters (every vehicle of every metro system, with year built, year of arrival and withdrawal)

**Verdict: PARTIAL.** fails: hit rate (17%, 95% interval 9.1% to 31% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 1.40 (95% interval 0.54 to 3.65) over a baseline of 12%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 1.91 (95% interval 0.61 to 5.99) over a baseline of 8.2%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2017-01-01: before 18% (8 of 45), after 0% (0 of 1); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 63 in the file, 46 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 17%: 8 of 46 (95% interval 9.1% to 31%) |
| Baseline 1: same organisations, random days away from the signal's own window | 12% (organisation level; after the signal: 17%; n=46) |
| Baseline 2: matched organisations without the signal | 8.2% (62 control organisations) |
| Same organisations, same length of time just before the signal | 15% |
| Lift over random days | 1.40 (95% interval 0.54 to 3.65) |
| Lift over matched organisations | 1.91 (95% interval 0.61 to 5.99) |
| Lead time (signal to tender) | median 738.0 days; middle half 505.0 to 935.0; 100% at least 30 days ahead (n=8) |
| Real tenders in scope | 19; caught 6 (32%); missed 13 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long after the age is reached we wait
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 730 | 49 | 14% (7) | 32% (6 of 19) | 1.42 |
| balanced | 1095 | 46 | 17% (8) | 32% (6 of 19) | 1.40 |
| wide | 1825 | 38 | 26% (10) | 47% (9 of 19) | 1.37 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 46 scoreable signals (need 30)
- FAIL **hit rate**: 17%, 95% interval 9.1% to 31% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.40 (95% interval 0.54 to 3.65) over a baseline of 12%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.91 (95% interval 0.61 to 5.99) over a baseline of 8.2%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 738.0 days (need 30)
- FAIL **holds after the cut date**: cut 2017-01-01: before 18% (8 of 45), after 0% (0 of 1); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 11. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 63. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2017-01-01: before 18% (8 of 45), after 0% (0 of 1); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 29 organisations in the signals, 29 found as buyers in the corpus (29 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2017-01-01: RATP, Paris - Versailles - Yvelines metro: 8 x Alstom MF 88 built about 1993 reach age 25 on 2018-01-01 (T3_C152-25-1993-2018-01-01). [source](https://web.archive.org/web/20160904033638/http://transphoto.ru:80/list.php?t=3&cid=152)  
  **Predicted** If a series of 5+ metro cars reaches age 25 at a city operator (or is already older, up to 60, when first seen), expect the operator's call for the purchase of new passenger rail cars (main CPV 34622200, 34622400 or 34622000, supplies; metro cars have no CPV code of their own) on TED within 36 months. Window closes 2020-12-31.  
  **Happened** 2018-06-26, 541 days later: RATP, France-Paris: Railway and tramway passenger coaches, and trolleybuses. [tedapi:274586-2018](https://ted.europa.eu/en/notice/-/detail/274586-2018)
- **Saw** 2017-01-01: Hamburger Hochbahn Aktiengesellschaft, Hamburg metro: 18 x HHA DT3.1 built about 1968 reach age 25 on 1993-01-01; also 28 x HHA DT3.2 (1969), 18 x HHA DT3.3 (1969), 30 x HHA DT4.1 (1990) (T3_C315-25-1968-2017-01-01). [source](https://web.archive.org/web/20151208144705/http://transphoto.ru:80/list.php?t=3&cid=315)  
  **Predicted** If a series of 5+ metro cars reaches age 25 at a city operator (or is already older, up to 60, when first seen), expect the operator's call for the purchase of new passenger rail cars (main CPV 34622200, 34622400 or 34622000, supplies; metro cars have no CPV code of their own) on TED within 36 months. Window closes 2020-01-01.  
  **Happened** 2018-02-02, 397 days later: Hamburger Hochbahn Aktiengesellschaft, Germany-Hamburg: Railway and tramway passenger coaches, and trolleybuses. [tedapi:49578-2018](https://ted.europa.eu/en/notice/-/detail/49578-2018)
- **Saw** 2017-01-01: Berliner Verkehrsbetriebe / Anstalt des öffentlichen Rechts, Berlin metro: 36 x BVG A3L92.1 built about 1993 reach age 25 on 2018-01-01; also 132 x Baureihe 480 (1993) (T3_C77-25-1993-2018-01-01). [source](https://web.archive.org/web/20160317034154/http://transphoto.ru/list.php?t=3&cid=77)  
  **Predicted** If a series of 5+ metro cars reaches age 25 at a city operator (or is already older, up to 60, when first seen), expect the operator's call for the purchase of new passenger rail cars (main CPV 34622200, 34622400 or 34622000, supplies; metro cars have no CPV code of their own) on TED within 36 months. Window closes 2020-12-31.  
  **Happened** 2019-07-25, 935 days later: Berliner Verkehrsbetriebe, Bereich Einkauf/ Materialwirtschaft (FEM), Germany-Berlin: Railway passenger coaches. [tedapi:350538-2019](https://ted.europa.eu/en/notice/-/detail/350538-2019)
- **Saw** 2017-01-01: Αττικό Μετρό Α.Ε., Athens metro: 5 x MAN/LEW Typ G-III built about 1983 reach age 25 on 2008-01-01 (T3_C123-25-1983-2017-01-01). [source](https://web.archive.org/web/20150325224753/http://transphoto.ru/list.php?t=3&cid=123)  
  **Predicted** If a series of 5+ metro cars reaches age 25 at a city operator (or is already older, up to 60, when first seen), expect the operator's call for the purchase of new passenger rail cars (main CPV 34622200, 34622400 or 34622000, supplies; metro cars have no CPV code of their own) on TED within 36 months. Window closes 2020-01-01.  
  **Happened** 2017-02-04, 34 days later: Αττικό Μετρό Α.Ε., Greece-Athens: Railway and tramway passenger coaches, and trolleybuses. [tedapi:44423-2017](https://ted.europa.eu/en/notice/-/detail/44423-2017)
- **Saw** 2017-01-01: Berliner Verkehrsbetriebe / Anstalt des öffentlichen Rechts, Berlin metro: 50 x BVG A3L92.2 built about 1994 reach age 25 on 2019-01-01 (T3_C77-25-1994-2019-01-01). [source](https://web.archive.org/web/20160317034154/http://transphoto.ru/list.php?t=3&cid=77)  
  **Predicted** If a series of 5+ metro cars reaches age 25 at a city operator (or is already older, up to 60, when first seen), expect the operator's call for the purchase of new passenger rail cars (main CPV 34622200, 34622400 or 34622000, supplies; metro cars have no CPV code of their own) on TED within 36 months. Window closes 2021-12-31.  
  **Happened** 2019-07-25, 935 days later: Berliner Verkehrsbetriebe, Bereich Einkauf/ Materialwirtschaft (FEM), Germany-Berlin: Railway passenger coaches. [tedapi:350538-2019](https://ted.europa.eu/en/notice/-/detail/350538-2019)

Signals with no tender (false alarms): 2017-01-01 WIENER LINIEN GmbH & Co KG (T3_C43-25-1978-2017-01-01); 2017-01-01 Hamburger Hochbahn Aktiengesellschaft (T3_C315-25-1996-2021-01-01); 2017-01-01 GVB Exploitatie B.V. (T3_C153-25-1990-2017-01-01).
Tenders with no signal (misses): [tedapi:791239-2025](https://ted.europa.eu/en/notice/-/detail/791239-2025) 2025-11-28; [tedapi:778430-2025](https://ted.europa.eu/en/notice/-/detail/778430-2025) 2025-11-24; [tedapi:740531-2025](https://ted.europa.eu/en/notice/-/detail/740531-2025) 2025-11-07.

Corpus: 4,720,359 notices (2,120,847 calls), 2008-09-17 to 2026-11-27; plus lab/corpus_extra/w4-asset-age-rail-sea-ted-2008.jsonl (17188 tenders). Thresholds: lab/bench.py, top of file.
