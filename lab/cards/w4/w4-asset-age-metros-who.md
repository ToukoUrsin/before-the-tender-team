# PARTIAL: Who buys: metro systems whose oldest series is 20+ years old (transphoto.org rosters, archived copies)

**Idea.** Fleet age as a shortlist, not as a date: a metro operator whose oldest series (5+ cars) is 20 or more years old publishes a call for new cars within five years far more often than an operator with a young fleet.
**Rule.** If the oldest series of a city's metro fleet is 20 or more years old on the roster date, expect the operator's call for the purchase of new passenger rail cars (main CPV 34622200, 34622400 or 34622000, supplies) on TED within 1,825 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** transphoto.org vehicle rosters (every vehicle of every metro system, with year built, year of arrival and withdrawal)

**Verdict: PARTIAL.** fails: hit rate (16%, 95% interval 8.3% to 29% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 1.35 (95% interval 0.52 to 3.51) over a baseline of 12%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 0.55 (95% interval 0.25 to 1.22) over a baseline of 28%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 96 in the file, 50 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 16%: 8 of 50 (95% interval 8.3% to 29%) |
| Baseline 1: same organisations, random days away from the signal's own window | 12% (organisation level; after the signal: 16%; n=50) |
| Baseline 2: matched organisations without the signal | 28% (62 control organisations) |
| Same organisations, same length of time just before the signal | 24% |
| Lift over random days | 1.35 (95% interval 0.52 to 3.51) |
| Lift over matched organisations | 0.55 (95% interval 0.25 to 1.22) |
| Lead time (signal to tender) | median 637.5 days; middle half 276.2 to 1262.2; 100% at least 30 days ahead (n=8) |
| Real tenders in scope | 25; caught 20 (80%); missed 5 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: minimum age of the oldest series (confidence x 100 = years)
Fewer false alarms: raise the confidence threshold: keep only the signals the source or the extraction is sure about. Fewer misses: lower the confidence threshold.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 0.3 | 37 | 16% (6) | 60% (15 of 25) | 1.33 |
| balanced | 0.2 | 50 | 16% (8) | 80% (20 of 25) | 1.35 |
| wide | 0.0 | 63 | 17% (11) | 96% (24 of 25) | 1.40 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 50 scoreable signals (need 30)
- FAIL **hit rate**: 16%, 95% interval 8.3% to 29% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.35 (95% interval 0.52 to 3.51) over a baseline of 12%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 0.55 (95% interval 0.25 to 1.22) over a baseline of 28%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 637.5 days (need 30)
- PASS **holds after the cut date**: cut 2018-08-19: before 16% (6 of 37), after 15% (2 of 13)

## Leakage
- Signals with any linked tender: 13. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 96. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2018-08-19: before 16% (6 of 37), after 15% (2 of 13). Holds.

## Organisations
- 33 organisations in the signals, 32 found as buyers in the corpus (32 exact name, 0 by name inside name, 0 by key words, 0 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2013-08-19: Αττικό Μετρό Α.Ε., Athens metro on 2013-08-19: oldest series in service 5 x MAN/LEW Typ G-III built about 1983 (age 31); 8 cars in passenger service (T3_C123-WHO-2013-08-19). [source](https://web.archive.org/web/20130819153302/http://transphoto.ru/list.php?t=3&cid=123)  
  **Predicted** If the oldest series of a city's metro fleet is 20 or more years old on the roster date, expect the operator's call for the purchase of new passenger rail cars (main CPV 34622200, 34622400 or 34622000, supplies) on TED within 1,825 days. Window closes 2018-08-18.  
  **Happened** 2013-11-12, 85 days later: Αττικό Μετρό Α.Ε., GR-Αθήνα: Railway and tramway passenger coaches, and trolleybuses. [tedcsv:395652-2013](https://ted.europa.eu/en/notice/-/detail/395652-2013)
- **Saw** 2013-08-19: Berliner Verkehrsbetriebe / Anstalt des öffentlichen Rechts, Berlin metro on 2013-08-19: oldest series in service 56 x BVG A3E built about 1966 (age 48); 2129 cars in passenger service (T3_C77-WHO-2013-08-19). [source](https://web.archive.org/web/20130819123410/http://transphoto.ru/list.php?t=3&cid=77)  
  **Predicted** If the oldest series of a city's metro fleet is 20 or more years old on the roster date, expect the operator's call for the purchase of new passenger rail cars (main CPV 34622200, 34622400 or 34622000, supplies) on TED within 1,825 days. Window closes 2018-08-18.  
  **Happened** 2016-12-15, 1214 days later: Berliner Verkehrsbetriebe / Anstalt des öffentlichen Rechts, Germany-Berlin: Railway and tramway passenger coaches, and trolleybuses. [tedapi:441852-2016](https://ted.europa.eu/en/notice/-/detail/441852-2016)
- **Saw** 2014-03-28: Hamburger Hochbahn Aktiengesellschaft, Hamburg metro on 2014-03-28: oldest series in service 15 x HHA DT2.5 built about 1966 (age 49); 235 cars in passenger service (T3_C315-WHO-2014-03-28). [source](https://web.archive.org/web/20140328043941/http://transphoto.ru/list.php?t=3&cid=315)  
  **Predicted** If the oldest series of a city's metro fleet is 20 or more years old on the roster date, expect the operator's call for the purchase of new passenger rail cars (main CPV 34622200, 34622400 or 34622000, supplies) on TED within 1,825 days. Window closes 2019-03-27.  
  **Happened** 2018-02-02, 1407 days later: Hamburger Hochbahn Aktiengesellschaft, Germany-Hamburg: Railway and tramway passenger coaches, and trolleybuses. [tedapi:49578-2018](https://ted.europa.eu/en/notice/-/detail/49578-2018)
- **Saw** 2018-08-18: Metropolitano de Lisboa, E. P. E., Lisbon metropolitan area metro on 2018-08-18: oldest series in service 57 x ML90 built about 1995 (age 24); 339 cars in passenger service (T3_C214-WHO-2018-08-18). [source](https://web.archive.org/web/20160328080020/http://transphoto.ru/list.php?t=3&cid=214)  
  **Predicted** If the oldest series of a city's metro fleet is 20 or more years old on the roster date, expect the operator's call for the purchase of new passenger rail cars (main CPV 34622200, 34622400 or 34622000, supplies) on TED within 1,825 days. Window closes 2023-08-17.  
  **Happened** 2018-09-28, 41 days later: Metropolitano de Lisboa, E. P. E., Portugal-Lisbon: Railway passenger coaches. [tedapi:423468-2018](https://ted.europa.eu/en/notice/-/detail/423468-2018)
- **Saw** 2020-03-16: Azienda Trasporti Milanesi S.p.a., Milan metro on 2020-03-16: oldest series in service 42 x Fiat Milan motor car built about 1974 (age 47); 374 cars in passenger service (T3_C223-WHO-2020-03-16). [source](https://web.archive.org/web/20150316073425/http://transphoto.ru/list.php?t=3&cid=223)  
  **Predicted** If the oldest series of a city's metro fleet is 20 or more years old on the roster date, expect the operator's call for the purchase of new passenger rail cars (main CPV 34622200, 34622400 or 34622000, supplies) on TED within 1,825 days. Window closes 2025-03-15.  
  **Happened** 2021-09-28, 561 days later: Azienda Trasporti Milanesi S.p.a., Italy-Milan: Railway passenger coaches. [tedapi:490149-2021](https://ted.europa.eu/en/notice/-/detail/490149-2021)

Signals with no tender (false alarms): 2014-07-02 WIENER LINIEN GmbH & Co KG (T3_C43-WHO-2014-07-02); 2018-08-14 RATP (T3_C152-WHO-2018-08-14); 2020-03-26 GVB Exploitatie B.V. (T3_C153-WHO-2020-03-26).
Tenders with no signal (misses): [tedcsv:276963-2015](https://ted.europa.eu/en/notice/-/detail/276963-2015) 2015-08-03.

Corpus: 4,720,359 notices (2,120,847 calls), 2008-09-17 to 2026-11-27; plus lab/corpus_extra/w4-asset-age-rail-sea-ted-2008.jsonl (17188 tenders). Thresholds: lab/bench.py, top of file.
