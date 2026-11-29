# DEAD: Who buys: tram systems whose oldest series is 20+ years old (transphoto.org rosters, archived copies)

**Idea.** Fleet age as a shortlist, not as a date: a tram operator whose oldest series (5+ cars) is 20 or more years old publishes a call for new cars within five years far more often than an operator with a young fleet.
**Rule.** If the oldest series of a city's tram fleet is 20 or more years old on the roster date, expect the operator's call for the purchase of new tram cars (main CPV 34622100, supplies) on TED within 1,825 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** transphoto.org vehicle rosters (every vehicle of every tram system, with year built, year of arrival and withdrawal)

**Verdict: DEAD.** no better than the same organisations on a random day: lift 1.09, interval 0.85 to 1.39, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 513 in the file, 211 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 40%: 84 of 211 (95% interval 33% to 47%) |
| Baseline 1: same organisations, random days away from the signal's own window | 36% (organisation level; after the signal: 40%; n=210) |
| Baseline 2: matched organisations without the signal | 27% (10 control organisations) |
| Same organisations, same length of time just before the signal | 31% |
| Lift over random days | 1.09 (95% interval 0.85 to 1.39) |
| Lift over matched organisations | 1.06 (95% interval 0.61 to 1.84) |
| Lead time (signal to tender) | median 639.0 days; middle half 246.2 to 1173.2; 99% at least 30 days ahead (n=84) |
| Real tenders in scope | 333; caught 305 (92%); missed 28 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: minimum age of the oldest series (confidence x 100 = years)
Fewer false alarms: raise the confidence threshold: keep only the signals the source or the extraction is sure about. Fewer misses: lower the confidence threshold.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 0.3 | 166 | 40% (67) | 85% (282 of 333) | 1.06 |
| balanced | 0.2 | 211 | 40% (84) | 92% (305 of 333) | 1.09 |
| wide | 0.0 | 278 | 32% (89) | 97% (324 of 333) | 1.02 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 211 scoreable signals (need 30)
- PASS **hit rate**: 40%, 95% interval 33% to 47% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.09 (95% interval 0.85 to 1.39) over a baseline of 36%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.06 (95% interval 0.61 to 1.84) over a baseline of 27%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 639.0 days (need 30)
- PASS **holds after the cut date**: cut 2017-01-01: before 38% (63 of 166), after 47% (21 of 45)

## Leakage
- Signals with any linked tender: 136. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 513. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2017-01-01: before 38% (63 of 166), after 47% (21 of 45). Holds.

## Organisations
- 175 organisations in the signals, 139 found as buyers in the corpus (139 exact name, 0 by name inside name, 0 by key words, 0 by national id); 36 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2012-01-01: Bochum-Gelsenkirchener Straßenbahnen AG, Bochum – Gelsenkirchen tram on 2012-01-01: oldest series in service 13 x DUEWAG M6S built about 1976 (age 36); 126 cars in passenger service (T1_C1016-WHO-2012-01-01). [source](https://web.archive.org/web/20111011195053/http://transphoto.ru/list.php?t=1&cid=1016)  
  **Predicted** If the oldest series of a city's tram fleet is 20 or more years old on the roster date, expect the operator's call for the purchase of new tram cars (main CPV 34622100, supplies) on TED within 1,825 days. Window closes 2016-12-30.  
  **Happened** 2015-03-13, 1167 days later: Bochum-Gelsenkirchener Straßenbahnen AG, DE-Bochum: Tramway passenger coaches. [tedcsv:95288-2015](https://ted.europa.eu/en/notice/-/detail/95288-2015)
- **Saw** 2012-10-10: Gdańskie Autobusy i Tramwaje Sp. z o.o., Gdańsk tram on 2012-10-10: oldest series in service 5 x Konstal 105N built about 1978 (age 35); 120 cars in passenger service (T1_C240-WHO-2012-10-10). [source](https://web.archive.org/web/20121010133849/http://transphoto.ru/list.php?t=1&cid=240)  
  **Predicted** If the oldest series of a city's tram fleet is 20 or more years old on the roster date, expect the operator's call for the purchase of new tram cars (main CPV 34622100, supplies) on TED within 1,825 days. Window closes 2017-10-09.  
  **Happened** 2013-02-07, 120 days later: Zakład Komunikacji Miejskiej w Gdańsku Sp. z o.o., PL-Gdańsk: Tramway passenger coaches. [tedcsv:47448-2013](https://ted.europa.eu/en/notice/-/detail/47448-2013)
- **Saw** 2012-10-12: Ruhrbahn GmbH, Essen – Mülheim an der Ruhr tram on 2012-10-12: oldest series in service 8 x DUEWAG M6S built about 1976 (age 37); 166 cars in passenger service (T1_C399-WHO-2012-10-12). [source](https://web.archive.org/web/20121012152843/http://transphoto.ru/list.php?t=1&cid=399)  
  **Predicted** If the oldest series of a city's tram fleet is 20 or more years old on the roster date, expect the operator's call for the purchase of new tram cars (main CPV 34622100, supplies) on TED within 1,825 days. Window closes 2017-10-11.  
  **Happened** 2013-06-13, 244 days later: Via Verkehrsgesellschaft mbH, DE-Essen: Tramway passenger coaches. [tedcsv:198735-2013](https://ted.europa.eu/en/notice/-/detail/198735-2013)
- **Saw** 2017-01-01: Dopravný podnik mesta Košice, akciová spoločnosť, Košice tram on 2017-01-01: oldest series in service 34 x Tatra T3SUCS built about 1986 (age 31); 110 cars in passenger service (T1_C209-WHO-2017-01-01). [source](https://web.archive.org/web/20160330032613/http://transphoto.ru/list.php?t=1&cid=209)  
  **Predicted** If the oldest series of a city's tram fleet is 20 or more years old on the roster date, expect the operator's call for the purchase of new tram cars (main CPV 34622100, supplies) on TED within 1,825 days. Window closes 2021-12-31.  
  **Happened** 2021-02-26, 1517 days later: Dopravný podnik mesta Košice, akciová spoločnosť, Slovakia-Košice: Tramway passenger coaches. [tedapi:97717-2021](https://ted.europa.eu/en/notice/-/detail/97717-2021)
- **Saw** 2017-10-06: RATP, Paris - Versailles - Yvelines tram on 2017-10-06: oldest series in service 35 x Alsthom TFS2 built about 1995 (age 23); 233 cars in passenger service (T1_C152-WHO-2017-10-06). [source](https://web.archive.org/web/20160904045558/http://transphoto.ru:80/list.php?t=1&cid=152)  
  **Predicted** If the oldest series of a city's tram fleet is 20 or more years old on the roster date, expect the operator's call for the purchase of new tram cars (main CPV 34622100, supplies) on TED within 1,825 days. Window closes 2022-10-05.  
  **Happened** 2019-07-02, 634 days later: RATP, France-Paris: Tramway passenger coaches. [tedapi:306909-2019](https://ted.europa.eu/en/notice/-/detail/306909-2019)

Signals with no tender (false alarms): 2012-01-01 HOLDING GRAZ - KOMMUNALE DIENSTLEISTUNGEN GMBH (T1_C1044-WHO-2012-01-01); 2017-01-01 Chemnitzer Verkehrs-AG (T1_C374-WHO-2017-01-01); 2017-10-06 BKK Budapesti Közlekedési Központ Zártkörűen Működő Részvénytársaság (T1_C9-WHO-2017-10-06).
Tenders with no signal (misses): [tedapi:431079-2023](https://ted.europa.eu/en/notice/-/detail/431079-2023) 2023-07-17; [tedapi:194525-2022](https://ted.europa.eu/en/notice/-/detail/194525-2022) 2022-04-13; [tedapi:37416-2022](https://ted.europa.eu/en/notice/-/detail/37416-2022) 2022-01-24.

Corpus: 4,720,359 notices (2,120,847 calls), 2008-09-17 to 2026-11-27; plus lab/corpus_extra/w4-asset-age-rail-sea-ted-2008.jsonl (17188 tenders). Thresholds: lab/bench.py, top of file.
