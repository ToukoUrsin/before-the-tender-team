# PARTIAL: Fleet age: tram series reach age 25 (transphoto.org rosters, archived copies; clean tender filter)

**Idea.** A city's tram series of 5 or more cars turns 25 (or is already older when first seen): expect the operator's call for new tram cars.
**Rule.** If a series of 5+ tram cars reaches age 25 at a city operator (or is already older, up to 60, when first seen), expect the operator's call for the purchase of new tram cars (main CPV 34622100, supplies) on TED within 36 months.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** transphoto.org vehicle rosters (every vehicle of every tram system, with year built, year of arrival and withdrawal)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.41 (95% interval 0.99 to 2.00) over a baseline of 24%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 1.03 (95% interval 0.75 to 1.41) over a baseline of 34%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2017-01-01: before 34% (54 of 161), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 240 in the file, 161 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 34%: 54 of 161 (95% interval 27% to 41%) |
| Baseline 1: same organisations, random days away from the signal's own window | 24% (organisation level; after the signal: 34%; n=161) |
| Baseline 2: matched organisations without the signal | 34% (24 control organisations) |
| Same organisations, same length of time just before the signal | 27% |
| Lift over random days | 1.41 (95% interval 0.99 to 2.00) |
| Lift over matched organisations | 1.03 (95% interval 0.75 to 1.41) |
| Lead time (signal to tender) | median 627.5 days; middle half 219.5 to 1046.0; 98% at least 30 days ahead (n=54) |
| Real tenders in scope | 264; caught 95 (36%); missed 169 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long after the age is reached we wait
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 730 | 171 | 27% (46) | 28% (74 of 264) | 1.52 |
| balanced | 1095 | 161 | 34% (54) | 36% (95 of 264) | 1.41 |
| wide | 1825 | 144 | 43% (62) | 44% (117 of 264) | 1.49 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 161 scoreable signals (need 30)
- PASS **hit rate**: 34%, 95% interval 27% to 41% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.41 (95% interval 0.99 to 2.00) over a baseline of 24%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.03 (95% interval 0.75 to 1.41) over a baseline of 34%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 627.5 days (need 30)
- FAIL **holds after the cut date**: cut 2017-01-01: before 34% (54 of 161), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 85. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 240. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2017-01-01: before 34% (54 of 161), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 131 organisations in the signals, 114 found as buyers in the corpus (114 exact name, 0 by name inside name, 0 by key words, 0 by national id); 17 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2017-01-01: Tramwaje Warszawskie sp. z o.o., Warsaw tram: 18 x Konstal 105Ne built about 1993 reach age 25 on 2018-01-01 (T1_C71-25-1993-2018-01-01). [source](https://web.archive.org/web/20160906054817/http://transphoto.ru:80/list.php?t=1&cid=71)  
  **Predicted** If a series of 5+ tram cars reaches age 25 at a city operator (or is already older, up to 60, when first seen), expect the operator's call for the purchase of new tram cars (main CPV 34622100, supplies) on TED within 36 months. Window closes 2020-12-31.  
  **Happened** 2018-09-14, 621 days later: Tramwaje Warszawskie Sp. z o.o., Poland-Warsaw: Tramway passenger coaches. [tedapi:402123-2018](https://ted.europa.eu/en/notice/-/detail/402123-2018)
- **Saw** 2017-01-01: Azienda Trasporti Milanesi S.p.A., Milan tram: 95 x ATM series 4900 built about 1976 reach age 25 on 2001-01-01 (T1_C223-25-1976-2017-01-01). [source](https://web.archive.org/web/20150317003830/http://transphoto.ru/list.php?t=1&cid=223)  
  **Predicted** If a series of 5+ tram cars reaches age 25 at a city operator (or is already older, up to 60, when first seen), expect the operator's call for the purchase of new tram cars (main CPV 34622100, supplies) on TED within 36 months. Window closes 2020-01-01.  
  **Happened** 2017-08-08, 219 days later: Azienda Trasporti Milanesi SpA, Italy-Milan: Tramway passenger coaches. [tedapi:311126-2017](https://ted.europa.eu/en/notice/-/detail/311126-2017)
- **Saw** 2017-01-01: Miejski Zakład Komunikacji spółka z ograniczoną odpowiedzialnością, Grudziądz tram: 9 x DUEWAG GT8 built about 1976 reach age 25 on 2001-01-01; also 6 x Konstal 805NaMM (1983) (T1_C327-25-1976-2017-01-01). [source](https://web.archive.org/web/20150326155636/http://transphoto.ru/list.php?t=1&cid=327)  
  **Predicted** If a series of 5+ tram cars reaches age 25 at a city operator (or is already older, up to 60, when first seen), expect the operator's call for the purchase of new tram cars (main CPV 34622100, supplies) on TED within 36 months. Window closes 2020-01-01.  
  **Happened** 2019-11-13, 1046 days later: Gmina – miasto Grudziądz, Poland-Grudziądz: Tramway passenger coaches. [tedapi:537120-2019](https://ted.europa.eu/en/notice/-/detail/537120-2019)
- **Saw** 2017-01-01: Municipiul Cluj-Napoca, Cluj-Napoca tram: 15 x Tatra KT4D built about 1980 reach age 25 on 2005-01-01; also 9 x Tatra KT4DM (1985) (T1_C1052-25-1980-2017-01-01). [source](https://web.archive.org/web/20160321232114/http://transphoto.ru/list.php?t=1&cid=1052)  
  **Predicted** If a series of 5+ tram cars reaches age 25 at a city operator (or is already older, up to 60, when first seen), expect the operator's call for the purchase of new tram cars (main CPV 34622100, supplies) on TED within 36 months. Window closes 2020-01-01.  
  **Happened** 2017-03-31, 89 days later: Compania de Transport Public Cluj-Napoca SA, Romania-Cluj-Napoca: Tramway passenger coaches. [tedapi:121626-2017](https://ted.europa.eu/en/notice/-/detail/121626-2017)
- **Saw** 2017-01-01: Rostocker Straßenbahn AG, Rostock tram: 40 x DWA 6NGTWDE built about 1995 reach age 25 on 2020-01-01 (T1_C334-25-1995-2020-01-01). [source](https://web.archive.org/web/20160303233859/http://transphoto.ru/list.php?t=1&cid=334)  
  **Predicted** If a series of 5+ tram cars reaches age 25 at a city operator (or is already older, up to 60, when first seen), expect the operator's call for the purchase of new tram cars (main CPV 34622100, supplies) on TED within 36 months. Window closes 2022-12-31.  
  **Happened** 2021-09-13, 1716 days later: Rostocker Straßenbahn AG, Germany-Rostock: Tramway passenger coaches. [tedapi:462337-2021](https://ted.europa.eu/en/notice/-/detail/462337-2021)

Signals with no tender (false alarms): 2017-01-01 HOLDING GRAZ - KOMMUNALE DIENSTLEISTUNGEN GMBH (T1_C1044-25-1971-2017-01-01); 2017-01-01 Bremer Straßenbahn AG (T1_C184-25-1996-2021-01-01); 2017-01-01 Stadtwerke München GmbH (T1_C134-25-1996-2021-01-01).
Tenders with no signal (misses): [tedapi:820650-2026](https://ted.europa.eu/en/notice/-/detail/820650-2026) 2026-11-26; [tedapi:814749-2026](https://ted.europa.eu/en/notice/-/detail/814749-2026) 2026-11-24; [tedapi:782261-2026](https://ted.europa.eu/en/notice/-/detail/782261-2026) 2026-11-10.

Corpus: 4,720,359 notices (2,120,847 calls), 2008-09-17 to 2026-11-27; plus lab/corpus_extra/w4-asset-age-rail-sea-ted-2008.jsonl (17188 tenders). Thresholds: lab/bench.py, top of file.
