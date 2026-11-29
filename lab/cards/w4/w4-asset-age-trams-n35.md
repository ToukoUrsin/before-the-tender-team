# PARTIAL: Fleet age: tram series reach age 35 (transphoto.org rosters, archived copies; clean tender filter)

**Idea.** A city's tram series of 5 or more cars turns 35 (or is already older when first seen): expect the operator's call for new tram cars.
**Rule.** If a series of 5+ tram cars reaches age 35 at a city operator (or is already older, up to 60, when first seen), expect the operator's call for the purchase of new tram cars (main CPV 34622100, supplies) on TED within 36 months.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** transphoto.org vehicle rosters (every vehicle of every tram system, with year built, year of arrival and withdrawal)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.41 (95% interval 1.00 to 2.00) over a baseline of 26%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 1.13 (95% interval 0.81 to 1.58) over a baseline of 34%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2017-01-01: before 37% (52 of 140), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 197 in the file, 140 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 37%: 52 of 140 (95% interval 30% to 45%) |
| Baseline 1: same organisations, random days away from the signal's own window | 26% (organisation level; after the signal: 37%; n=140) |
| Baseline 2: matched organisations without the signal | 34% (30 control organisations) |
| Same organisations, same length of time just before the signal | 27% |
| Lift over random days | 1.41 (95% interval 1.00 to 2.00) |
| Lift over matched organisations | 1.13 (95% interval 0.81 to 1.58) |
| Lead time (signal to tender) | median 939.0 days; middle half 482.2 to 1882.8; 100% at least 30 days ahead (n=52) |
| Real tenders in scope | 255; caught 154 (60%); missed 101 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long after the age is reached we wait
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 730 | 156 | 29% (45) | 47% (119 of 255) | 1.40 |
| balanced | 1095 | 140 | 37% (52) | 60% (154 of 255) | 1.41 |
| wide | 1825 | 113 | 50% (57) | 68% (174 of 255) | 1.57 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 140 scoreable signals (need 30)
- PASS **hit rate**: 37%, 95% interval 30% to 45% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.41 (95% interval 1.00 to 2.00) over a baseline of 26%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.13 (95% interval 0.81 to 1.58) over a baseline of 34%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 939.0 days (need 30)
- FAIL **holds after the cut date**: cut 2017-01-01: before 37% (52 of 140), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 89. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 197. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2017-01-01: before 37% (52 of 140), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 104 organisations in the signals, 96 found as buyers in the corpus (96 exact name, 0 by name inside name, 0 by key words, 0 by national id); 8 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2017-01-01: Miejskie Przedsiębiorstwo Komunikacyjne – Łódź Spółka z ograniczoną odpowiedzialnością, Łódź tram: 10 x DUEWAG GT8NF built about 1962 reach age 35 on 1997-01-01; also 5 x DUEWAG GT6 (1964), 6 x DUEWAG M6S (1976) (T1_C200-35-1962-2017-01-01). [source](https://web.archive.org/web/20160708124134/http://transphoto.ru:80/list.php?t=1&cid=200)  
  **Predicted** If a series of 5+ tram cars reaches age 35 at a city operator (or is already older, up to 60, when first seen), expect the operator's call for the purchase of new tram cars (main CPV 34622100, supplies) on TED within 36 months. Window closes 2020-01-01.  
  **Happened** 2019-07-29, 939 days later: Miasto Łódź, Zarząd Inwestycji Miejskich, Poland-Łódź: Tramway passenger coaches. [tedapi:355720-2019](https://ted.europa.eu/en/notice/-/detail/355720-2019)
- **Saw** 2017-01-01: Rīgas pašvaldības SIA "Rīgas satiksme", Riga tram: 84 x Tatra T3A built about 1981 reach age 35 on 2016-01-01; also 36 x Tatra T3SU (1982) (T1_C35-35-1981-2017-01-01). [source](https://web.archive.org/web/20160326001227/http://transphoto.ru/list.php?t=1&cid=35)  
  **Predicted** If a series of 5+ tram cars reaches age 35 at a city operator (or is already older, up to 60, when first seen), expect the operator's call for the purchase of new tram cars (main CPV 34622100, supplies) on TED within 36 months. Window closes 2020-01-01.  
  **Happened** 2018-03-30, 453 days later: Rīgas pašvaldības SIA "Rīgas satiksme", Latvia-Riga: Tramway passenger coaches. [tedapi:140890-2018](https://ted.europa.eu/en/notice/-/detail/140890-2018)
- **Saw** 2017-01-01: Kasseler Verkehrs- Gesellschaft AG, Kassel tram: 6 x DUEWAG N8C built about 1986 reach age 35 on 2021-01-01 (T1_C329-35-1986-2021-01-01). [source](https://web.archive.org/web/20151228134932/http://transphoto.ru:80/list.php?t=1&cid=329)  
  **Predicted** If a series of 5+ tram cars reaches age 35 at a city operator (or is already older, up to 60, when first seen), expect the operator's call for the purchase of new tram cars (main CPV 34622100, supplies) on TED within 36 months. Window closes 2024-01-01.  
  **Happened** 2022-02-21, 1877 days later: Kasseler Verkehrs- Gesellschaft AG, Germany-Kassel: Tramway passenger coaches. [tedapi:94016-2022](https://ted.europa.eu/en/notice/-/detail/94016-2022)
- **Saw** 2017-01-01: Stadtwerke Verkehrsgesellschaft Frankfurt am Main mbH, Frankfurt am Main tram: 38 x DUEWAG P built about 1977 reach age 35 on 2012-01-01; also 7 x DUEWAG Pt (1977), 21 x DUEWAG U2 (1977), 27 x DUEWAG U3 (1980) (T1_C253-35-1977-2017-01-01). [source](https://web.archive.org/web/20160304060335/http://transphoto.ru/list.php?t=1&cid=253)  
  **Predicted** If a series of 5+ tram cars reaches age 35 at a city operator (or is already older, up to 60, when first seen), expect the operator's call for the purchase of new tram cars (main CPV 34622100, supplies) on TED within 36 months. Window closes 2020-01-01.  
  **Happened** 2017-06-24, 174 days later: Stadtwerke Verkehrsgesellschaft Frankfurt am Main mbH, Germany-Frankfurt-on-Main: Tramway passenger coaches. [tedapi:240875-2017](https://ted.europa.eu/en/notice/-/detail/240875-2017)
- **Saw** 2017-01-01: Dopravní podnik města Olomouce, a.s., Olomouc tram: 14 x Tatra T3R.P built about 1987 reach age 35 on 2022-01-01; also 11 x Tatra T3SUCS (1987) (T1_C262-35-1987-2022-01-01). [source](https://web.archive.org/web/20121007214917/http://transphoto.ru/list.php?t=1&cid=262)  
  **Predicted** If a series of 5+ tram cars reaches age 35 at a city operator (or is already older, up to 60, when first seen), expect the operator's call for the purchase of new tram cars (main CPV 34622100, supplies) on TED within 36 months. Window closes 2024-12-31.  
  **Happened** 2023-07-19, 2390 days later: Dopravní podnik města Olomouce, a.s., Czechia-Olomouc: Tramway passenger coaches. [tedapi:437592-2023](https://ted.europa.eu/en/notice/-/detail/437592-2023)

Signals with no tender (false alarms): 2017-01-01 HOLDING GRAZ - KOMMUNALE DIENSTLEISTUNGEN GMBH (T1_C1044-35-1971-2017-01-01); 2017-01-01 Stadtwerke Augsburg Holding GmbH im Namen und auf Rechnung der Stadtwerke Augsburg Verkehrs-GmbH; Dienstleistungs-Einkauf (T1_C145-35-1985-2020-01-01); 2017-01-01 Schöneicher-Rüdersdorfer Straßenbahn GmbH (T1_C211-35-1973-2017-01-01).
Tenders with no signal (misses): [tedapi:814749-2026](https://ted.europa.eu/en/notice/-/detail/814749-2026) 2026-11-24; [tedapi:769893-2026](https://ted.europa.eu/en/notice/-/detail/769893-2026) 2026-11-05; [tedapi:697351-2026](https://ted.europa.eu/en/notice/-/detail/697351-2026) 2026-10-09.

Corpus: 4,720,359 notices (2,120,847 calls), 2008-09-17 to 2026-11-27; plus lab/corpus_extra/w4-asset-age-rail-sea-ted-2008.jsonl (17188 tenders). Thresholds: lab/bench.py, top of file.
