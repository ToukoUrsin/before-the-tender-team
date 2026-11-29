# PARTIAL: Fleet age: tram series reach age 30 (transphoto.org rosters, archived copies; clean tender filter)

**Idea.** A city's tram series of 5 or more cars turns 30 (or is already older when first seen): expect the operator's call for new tram cars.
**Rule.** If a series of 5+ tram cars reaches age 30 at a city operator (or is already older, up to 60, when first seen), expect the operator's call for the purchase of new tram cars (main CPV 34622100, supplies) on TED within 36 months.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** transphoto.org vehicle rosters (every vehicle of every tram system, with year built, year of arrival and withdrawal)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.48 (95% interval 1.04 to 2.11) over a baseline of 25%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 1.27 (95% interval 0.89 to 1.82) over a baseline of 30%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2017-01-01: before 37% (53 of 145), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 216 in the file, 145 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 37%: 53 of 145 (95% interval 29% to 45%) |
| Baseline 1: same organisations, random days away from the signal's own window | 25% (organisation level; after the signal: 37%; n=145) |
| Baseline 2: matched organisations without the signal | 30% (26 control organisations) |
| Same organisations, same length of time just before the signal | 25% |
| Lift over random days | 1.48 (95% interval 1.04 to 2.11) |
| Lift over matched organisations | 1.27 (95% interval 0.89 to 1.82) |
| Lead time (signal to tender) | median 648.0 days; middle half 247.0 to 1081.0; 98% at least 30 days ahead (n=53) |
| Real tenders in scope | 263; caught 109 (41%); missed 154 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long after the age is reached we wait
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 730 | 158 | 28% (45) | 35% (91 of 263) | 1.63 |
| balanced | 1095 | 145 | 37% (53) | 41% (109 of 263) | 1.48 |
| wide | 1825 | 130 | 47% (61) | 51% (135 of 263) | 1.42 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 145 scoreable signals (need 30)
- PASS **hit rate**: 37%, 95% interval 29% to 45% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.48 (95% interval 1.04 to 2.11) over a baseline of 25%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.27 (95% interval 0.89 to 1.82) over a baseline of 30%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 648.0 days (need 30)
- FAIL **holds after the cut date**: cut 2017-01-01: before 37% (53 of 145), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 89. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 216. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2017-01-01: before 37% (53 of 145), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 117 organisations in the signals, 105 found as buyers in the corpus (105 exact name, 0 by name inside name, 0 by key words, 0 by national id); 12 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2017-01-01: Gmina - Miasto Elbląg, Elbląg tram: 15 x Konstal 805Na built about 1988 reach age 30 on 2018-01-01 (T1_C1154-30-1988-2018-01-01). [source](https://web.archive.org/web/20160401151222/http://transphoto.ru/list.php?t=1&cid=1154)  
  **Predicted** If a series of 5+ tram cars reaches age 30 at a city operator (or is already older, up to 60, when first seen), expect the operator's call for the purchase of new tram cars (main CPV 34622100, supplies) on TED within 36 months. Window closes 2020-12-31.  
  **Happened** 2018-10-11, 648 days later: Gmina – Miasto Elbląg, Poland-Elbląg: Tramway passenger coaches. [tedapi:442789-2018](https://ted.europa.eu/en/notice/-/detail/442789-2018)
- **Saw** 2017-01-01: Dopravní podnik Ostrava a.s., Ostrava tram: 5 x Tatra K2 built about 1969 reach age 30 on 1999-01-01; also 9 x Tatra T3R.P (1985), 72 x Tatra T3SUCS (1985) (T1_C286-30-1969-2017-01-01). [source](https://web.archive.org/web/20160130083351/http://transphoto.ru:80/list.php?t=1&cid=286)  
  **Predicted** If a series of 5+ tram cars reaches age 30 at a city operator (or is already older, up to 60, when first seen), expect the operator's call for the purchase of new tram cars (main CPV 34622100, supplies) on TED within 36 months. Window closes 2020-01-01.  
  **Happened** 2017-09-05, 247 days later: Dopravní podnik Ostrava a.s., Czech Republic-Ostrava: Tramway passenger coaches. [tedapi:347627-2017](https://ted.europa.eu/en/notice/-/detail/347627-2017)
- **Saw** 2017-01-01: Miejski Zakład Komunikacji w Toruniu spółka z ograniczoną odpowiedzialnością, Toruń tram: 28 x Konstal 805Na built about 1984 reach age 30 on 2014-01-01 (T1_C1064-30-1984-2017-01-01). [source](https://web.archive.org/web/20160923190115/http://transphoto.ru:80/list.php?t=1&cid=1064)  
  **Predicted** If a series of 5+ tram cars reaches age 30 at a city operator (or is already older, up to 60, when first seen), expect the operator's call for the purchase of new tram cars (main CPV 34622100, supplies) on TED within 36 months. Window closes 2020-01-01.  
  **Happened** 2019-12-18, 1081 days later: Miejski Zakład Komunikacji w Toruniu Sp. z o.o., Poland-Toruń: Tramway passenger coaches. [tedapi:601500-2019](https://ted.europa.eu/en/notice/-/detail/601500-2019)
- **Saw** 2017-01-01: Dresdner Verkehrsbetriebe AG, Dresden tram: 18 x Tatra T4D built about 1976 reach age 30 on 2006-01-01 (T1_C207-30-1976-2017-01-01). [source](https://web.archive.org/web/20160304055219/http://transphoto.ru/list.php?t=1&cid=207)  
  **Predicted** If a series of 5+ tram cars reaches age 30 at a city operator (or is already older, up to 60, when first seen), expect the operator's call for the purchase of new tram cars (main CPV 34622100, supplies) on TED within 36 months. Window closes 2020-01-01.  
  **Happened** 2017-04-05, 94 days later: Dresdner Verkehrsbetriebe AG, Germany-Dresden: Tramway passenger coaches. [tedapi:126942-2017](https://ted.europa.eu/en/notice/-/detail/126942-2017)
- **Saw** 2017-01-01: Daugavpils pilsētas pašvaldība, Daugavpils tram: 11 x 71-605A built about 1991 reach age 30 on 2021-01-01 (T1_C186-30-1991-2021-01-01). [source](https://web.archive.org/web/20161211145928/http://transphoto.ru:80/list.php?t=1&cid=186)  
  **Predicted** If a series of 5+ tram cars reaches age 30 at a city operator (or is already older, up to 60, when first seen), expect the operator's call for the purchase of new tram cars (main CPV 34622100, supplies) on TED within 36 months. Window closes 2024-01-01.  
  **Happened** 2021-04-23, 1573 days later: Daugavpils pilsētas dome, Latvia-Daugavpils: Tramway passenger coaches. [tedapi:200279-2021](https://ted.europa.eu/en/notice/-/detail/200279-2021)

Signals with no tender (false alarms): 2017-01-01 HOLDING GRAZ - KOMMUNALE DIENSTLEISTUNGEN GMBH (T1_C1044-30-1971-2017-01-01); 2017-01-01 Chemnitzer Verkehrs-AG (T1_C374-30-1988-2018-01-01); 2017-01-01 Azienda Mobilità e Trasporti S.p.A. (T1_C1002-30-1993-2023-01-01).
Tenders with no signal (misses): [tedapi:820650-2026](https://ted.europa.eu/en/notice/-/detail/820650-2026) 2026-11-26; [tedapi:814749-2026](https://ted.europa.eu/en/notice/-/detail/814749-2026) 2026-11-24; [tedapi:769893-2026](https://ted.europa.eu/en/notice/-/detail/769893-2026) 2026-11-05.

Corpus: 4,720,359 notices (2,120,847 calls), 2008-09-17 to 2026-11-27; plus lab/corpus_extra/w4-asset-age-rail-sea-ted-2008.jsonl (17188 tenders). Thresholds: lab/bench.py, top of file.
