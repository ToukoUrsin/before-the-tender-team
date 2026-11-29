# PARTIAL: Fleet age: metro series reach age 35 (transphoto.org rosters, archived copies; clean tender filter)

**Idea.** A city's metro series of 5 or more cars turns 35 (or is already older when first seen): expect the operator's call for new metro cars.
**Rule.** If a series of 5+ metro cars reaches age 35 at a city operator (or is already older, up to 60, when first seen), expect the operator's call for the purchase of new passenger rail cars (main CPV 34622200, 34622400 or 34622000, supplies; metro cars have no CPV code of their own) on TED within 36 months.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** transphoto.org vehicle rosters (every vehicle of every metro system, with year built, year of arrival and withdrawal)

**Verdict: PARTIAL.** fails: enough signals (29 scoreable signals (need 30)); fails: hit rate (17%, 95% interval 7.6% to 35% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 1.39 (95% interval 0.42 to 4.55) over a baseline of 12%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 1.41 (95% interval 0.43 to 4.66) over a baseline of 12%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2017-01-01: before 18% (5 of 28), after 0% (0 of 1); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 47 in the file, 29 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 17%: 5 of 29 (95% interval 7.6% to 35%) |
| Baseline 1: same organisations, random days away from the signal's own window | 12% (organisation level; after the signal: 17%; n=29) |
| Baseline 2: matched organisations without the signal | 12% (63 control organisations) |
| Same organisations, same length of time just before the signal | 14% |
| Lift over random days | 1.39 (95% interval 0.42 to 4.55) |
| Lift over matched organisations | 1.41 (95% interval 0.43 to 4.66) |
| Lead time (signal to tender) | median 935.0 days; middle half 541.0 to 935.0; 100% at least 30 days ahead (n=5) |
| Real tenders in scope | 16; caught 4 (25%); missed 12 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long after the age is reached we wait
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 730 | 32 | 12% (4) | 25% (4 of 16) | 1.38 |
| balanced | 1095 | 29 | 17% (5) | 25% (4 of 16) | 1.39 |
| wide | 1825 | 24 | 25% (6) | 25% (4 of 16) | 1.51 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 29 scoreable signals (need 30)
- FAIL **hit rate**: 17%, 95% interval 7.6% to 35% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.39 (95% interval 0.42 to 4.55) over a baseline of 12%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.41 (95% interval 0.43 to 4.66) over a baseline of 12%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 935.0 days (need 30)
- FAIL **holds after the cut date**: cut 2017-01-01: before 18% (5 of 28), after 0% (0 of 1); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 7. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 47. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2017-01-01: before 18% (5 of 28), after 0% (0 of 1); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 24 organisations in the signals, 24 found as buyers in the corpus (24 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2017-01-01: Berliner Verkehrsbetriebe / Anstalt des öffentlichen Rechts, Berlin metro: 56 x BVG A3E built about 1966 reach age 35 on 2001-01-01; also 94 x BVG A3L71 (1972), 42 x BVG F74E (1974), 35 x BVG F76E (1977) (T3_C77-35-1966-2017-01-01). [source](https://web.archive.org/web/20160317034154/http://transphoto.ru/list.php?t=3&cid=77)  
  **Predicted** If a series of 5+ metro cars reaches age 35 at a city operator (or is already older, up to 60, when first seen), expect the operator's call for the purchase of new passenger rail cars (main CPV 34622200, 34622400 or 34622000, supplies; metro cars have no CPV code of their own) on TED within 36 months. Window closes 2020-01-01.  
  **Happened** 2019-07-25, 935 days later: Berliner Verkehrsbetriebe, Bereich Einkauf/ Materialwirtschaft (FEM), Germany-Berlin: Railway passenger coaches. [tedapi:350538-2019](https://ted.europa.eu/en/notice/-/detail/350538-2019)
- **Saw** 2017-01-01: RATP, Paris - Versailles - Yvelines metro: 25 x MP 59 built about 1967 reach age 35 on 2002-01-01; also 134 x MF 67 (1972), 46 x Alstom MP 73 (1974), 198 x MF 77 (1980) (T3_C152-35-1967-2017-01-01). [source](https://web.archive.org/web/20160904033638/http://transphoto.ru:80/list.php?t=3&cid=152)  
  **Predicted** If a series of 5+ metro cars reaches age 35 at a city operator (or is already older, up to 60, when first seen), expect the operator's call for the purchase of new passenger rail cars (main CPV 34622200, 34622400 or 34622000, supplies; metro cars have no CPV code of their own) on TED within 36 months. Window closes 2020-01-01.  
  **Happened** 2018-06-26, 541 days later: RATP, France-Paris: Railway and tramway passenger coaches, and trolleybuses. [tedapi:274586-2018](https://ted.europa.eu/en/notice/-/detail/274586-2018)
- **Saw** 2017-01-01: Berliner Verkehrsbetriebe / Anstalt des öffentlichen Rechts, Berlin metro: 30 x BVG F84 built about 1984 reach age 35 on 2019-01-01 (T3_C77-35-1984-2019-01-01). [source](https://web.archive.org/web/20160317034154/http://transphoto.ru/list.php?t=3&cid=77)  
  **Predicted** If a series of 5+ metro cars reaches age 35 at a city operator (or is already older, up to 60, when first seen), expect the operator's call for the purchase of new passenger rail cars (main CPV 34622200, 34622400 or 34622000, supplies; metro cars have no CPV code of their own) on TED within 36 months. Window closes 2021-12-31.  
  **Happened** 2019-07-25, 935 days later: Berliner Verkehrsbetriebe, Bereich Einkauf/ Materialwirtschaft (FEM), Germany-Berlin: Railway passenger coaches. [tedapi:350538-2019](https://ted.europa.eu/en/notice/-/detail/350538-2019)
- **Saw** 2017-01-01: Hamburger Hochbahn Aktiengesellschaft, Hamburg metro: 18 x HHA DT3.1 built about 1968 reach age 35 on 2003-01-01; also 28 x HHA DT3.2 (1969), 18 x HHA DT3.3 (1969) (T3_C315-35-1968-2017-01-01). [source](https://web.archive.org/web/20151208144705/http://transphoto.ru:80/list.php?t=3&cid=315)  
  **Predicted** If a series of 5+ metro cars reaches age 35 at a city operator (or is already older, up to 60, when first seen), expect the operator's call for the purchase of new passenger rail cars (main CPV 34622200, 34622400 or 34622000, supplies; metro cars have no CPV code of their own) on TED within 36 months. Window closes 2020-01-01.  
  **Happened** 2018-02-02, 397 days later: Hamburger Hochbahn Aktiengesellschaft, Germany-Hamburg: Railway and tramway passenger coaches, and trolleybuses. [tedapi:49578-2018](https://ted.europa.eu/en/notice/-/detail/49578-2018)
- **Saw** 2017-01-01: Azienda Trasporti Milanesi S.p.a., Milan metro: 97 x Fiat Milan motor car built about 1985 reach age 35 on 2020-01-01; also 26 x Fiat Milan trailer car (1985) (T3_C223-35-1985-2020-01-01). [source](https://web.archive.org/web/20150316073425/http://transphoto.ru/list.php?t=3&cid=223)  
  **Predicted** If a series of 5+ metro cars reaches age 35 at a city operator (or is already older, up to 60, when first seen), expect the operator's call for the purchase of new passenger rail cars (main CPV 34622200, 34622400 or 34622000, supplies; metro cars have no CPV code of their own) on TED within 36 months. Window closes 2022-12-31.  
  **Happened** 2021-09-28, 1731 days later: Azienda Trasporti Milanesi S.p.a., Italy-Milan: Railway passenger coaches. [tedapi:490149-2021](https://ted.europa.eu/en/notice/-/detail/490149-2021)

Signals with no tender (false alarms): 2017-01-01 WIENER LINIEN GmbH & Co KG (T3_C43-35-1978-2017-01-01); 2017-01-01 Berliner Verkehrsbetriebe / Anstalt des öffentlichen Rechts (T3_C77-35-1987-2022-01-01); 2017-01-01 Azienda Trasporti Milanesi S.p.a. (T3_C223-35-1971-2017-01-01).
Tenders with no signal (misses): [tedapi:791239-2025](https://ted.europa.eu/en/notice/-/detail/791239-2025) 2025-11-28; [tedapi:778430-2025](https://ted.europa.eu/en/notice/-/detail/778430-2025) 2025-11-24; [tedapi:740531-2025](https://ted.europa.eu/en/notice/-/detail/740531-2025) 2025-11-07.

Corpus: 4,720,359 notices (2,120,847 calls), 2008-09-17 to 2026-11-27; plus lab/corpus_extra/w4-asset-age-rail-sea-ted-2008.jsonl (17188 tenders). Thresholds: lab/bench.py, top of file.
