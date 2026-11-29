# DEAD: Fleet age: tram series reach age 30 (transphoto.org rosters, archived copies; clean tender filter) - back-test from 2012

**Idea.** A city's tram series of 5 or more cars turns 30 (or is already older when first seen): expect the operator's call for new tram cars.
**Rule.** If a series of 5+ tram cars reaches age 30 at a city operator (or is already older, up to 60, when first seen), expect the operator's call for the purchase of new tram cars (main CPV 34622100, supplies) on TED within 36 months.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** transphoto.org vehicle rosters (every vehicle of every tram system, with year built, year of arrival and withdrawal)

**Verdict: DEAD.** no better than the same organisations on a random day: lift 1.02, interval 0.77 to 1.36, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 288 in the file, 215 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 30%: 65 of 215 (95% interval 24% to 37%) |
| Baseline 1: same organisations, random days away from the signal's own window | 30% (organisation level; after the signal: 30%; n=215) |
| Baseline 2: matched organisations without the signal | 13% (25 control organisations) |
| Same organisations, same length of time just before the signal | 21% |
| Lift over random days | 1.02 (95% interval 0.77 to 1.36) |
| Lift over matched organisations | 2.52 (95% interval 1.46 to 4.34) |
| Lead time (signal to tender) | median 1865.0 days; middle half 674.0 to 2485.0; 98% at least 30 days ahead (n=65) |
| Real tenders in scope | 315; caught 115 (37%); missed 200 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long after the age is reached we wait
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 730 | 227 | 22% (49) | 27% (84 of 315) | 1.05 |
| balanced | 1095 | 215 | 30% (65) | 37% (115 of 315) | 1.02 |
| wide | 1825 | 201 | 43% (87) | 48% (150 of 315) | 1.03 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 215 scoreable signals (need 30)
- PASS **hit rate**: 30%, 95% interval 24% to 37% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.02 (95% interval 0.77 to 1.36) over a baseline of 30%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 2.52 (95% interval 1.46 to 4.34) over a baseline of 13%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 1865.0 days (need 30)
- PASS **holds after the cut date**: cut 2012-10-06: before 25% (42 of 165), after 46% (23 of 50)

## Leakage
- Signals with any linked tender: 128. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 288. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2012-10-06: before 25% (42 of 165), after 46% (23 of 50). Holds.

## Organisations
- 120 organisations in the signals, 107 found as buyers in the corpus (107 exact name, 0 by name inside name, 0 by key words, 0 by national id); 13 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2012-01-01: Duisburger Verkehrsgesellschaft AG, Duisburg tram: 40 x DUEWAG GT8NC-DU built about 1987 reach age 30 on 2017-01-01 (T1_C375-30-1987-2017-01-01). [source](https://web.archive.org/web/20111012092530/http://transphoto.ru/list.php?t=1&cid=375)  
  **Predicted** If a series of 5+ tram cars reaches age 30 at a city operator (or is already older, up to 60, when first seen), expect the operator's call for the purchase of new tram cars (main CPV 34622100, supplies) on TED within 36 months. Window closes 2020-01-01.  
  **Happened** 2017-02-08, 1865 days later: Duisburger Verkehrsgesellschaft AG, Germany-Duisburg: Tramway passenger coaches. [tedapi:48244-2017](https://ted.europa.eu/en/notice/-/detail/48244-2017)
- **Saw** 2012-01-01: Dopravní podnik Ostrava a.s., Ostrava tram: 7 x Tatra K2 built about 1969 reach age 30 on 1999-01-01 (T1_C286-30-1969-2012-01-01). [source](https://web.archive.org/web/20111012185715/http://transphoto.ru/list.php?t=1&cid=286)  
  **Predicted** If a series of 5+ tram cars reaches age 30 at a city operator (or is already older, up to 60, when first seen), expect the operator's call for the purchase of new tram cars (main CPV 34622100, supplies) on TED within 36 months. Window closes 2014-12-31.  
  **Happened** 2013-11-05, 674 days later: Dopravní podnik Ostrava a.s., CZ-Ostrava-Moravská Ostrava: Tramway passenger coaches. [tedcsv:376635-2013](https://ted.europa.eu/en/notice/-/detail/376635-2013)
- **Saw** 2012-01-01: Plzeňské městské dopravní podniky, a.s., Plzeň tram: 12 x Tatra KT8D5R.N2P built about 1989 reach age 30 on 2019-01-01 (T1_C150-30-1989-2019-01-01). [source](https://web.archive.org/web/20111011122225/http://transphoto.ru/list.php?t=1&cid=150)  
  **Predicted** If a series of 5+ tram cars reaches age 30 at a city operator (or is already older, up to 60, when first seen), expect the operator's call for the purchase of new tram cars (main CPV 34622100, supplies) on TED within 36 months. Window closes 2021-12-31.  
  **Happened** 2021-03-26, 3372 days later: Plzeňské městské dopravní podniky, a.s., Czechia-Plzeň: Tramway passenger coaches. [tedapi:152756-2021](https://ted.europa.eu/en/notice/-/detail/152756-2021)
- **Saw** 2012-10-08: Miejskie Przedsiębiorstwo Komunikacyjne – Łódź Spółka z ograniczoną odpowiedzialnością, Łódź tram: 6 x Konstal 805N Elin built about 1989 reach age 30 on 2019-01-01 (T1_C200-30-1989-2019-01-01). [source](https://web.archive.org/web/20121008165032/http://transphoto.ru/list.php?t=1&cid=200)  
  **Predicted** If a series of 5+ tram cars reaches age 30 at a city operator (or is already older, up to 60, when first seen), expect the operator's call for the purchase of new tram cars (main CPV 34622100, supplies) on TED within 36 months. Window closes 2021-12-31.  
  **Happened** 2019-07-29, 2485 days later: Miasto Łódź, Zarząd Inwestycji Miejskich, Poland-Łódź: Tramway passenger coaches. [tedapi:355720-2019](https://ted.europa.eu/en/notice/-/detail/355720-2019)
- **Saw** 2012-10-12: Ruhrbahn GmbH, Essen – Mülheim an der Ruhr tram: 8 x DUEWAG M6S built about 1976 reach age 30 on 2006-01-01; also 7 x DUEWAG M8S (1976), 24 x DUEWAG B80C (1978), 55 x DUEWAG M8C (1982) (T1_C399-30-1976-2012-10-12). [source](https://web.archive.org/web/20121012152843/http://transphoto.ru/list.php?t=1&cid=399)  
  **Predicted** If a series of 5+ tram cars reaches age 30 at a city operator (or is already older, up to 60, when first seen), expect the operator's call for the purchase of new tram cars (main CPV 34622100, supplies) on TED within 36 months. Window closes 2015-10-12.  
  **Happened** 2013-06-13, 244 days later: Via Verkehrsgesellschaft mbH, DE-Essen: Tramway passenger coaches. [tedcsv:198735-2013](https://ted.europa.eu/en/notice/-/detail/198735-2013)

Signals with no tender (false alarms): 2012-01-01 HOLDING GRAZ - KOMMUNALE DIENSTLEISTUNGEN GMBH (T1_C1044-30-1963-2012-01-01); 2012-10-06 Bremer Straßenbahn AG (T1_C184-30-1976-2012-10-06); 2012-01-01 Gruppo Torinese Trasporti S.p.A. (T1_C224-30-1982-2012-01-01).
Tenders with no signal (misses): [tedapi:820650-2026](https://ted.europa.eu/en/notice/-/detail/820650-2026) 2026-11-26; [tedapi:814749-2026](https://ted.europa.eu/en/notice/-/detail/814749-2026) 2026-11-24; [tedapi:769893-2026](https://ted.europa.eu/en/notice/-/detail/769893-2026) 2026-11-05.

Corpus: 4,720,359 notices (2,120,847 calls), 2008-09-17 to 2026-11-27; plus lab/corpus_extra/w4-asset-age-rail-sea-ted-2008.jsonl (17188 tenders). Thresholds: lab/bench.py, top of file.
