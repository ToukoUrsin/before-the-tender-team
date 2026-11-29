# PARTIAL: Fleet age: railcars reach age 35 at a public operator (Wikidata + dated Wikipedia revision)

**Idea.** A public operator's railcars turn 35 years old (or are already older when we first see them): expect its purchase tender for new ones.
**Rule.** If railcars of a public operator reach age 35 (or are already older, up to 60, when first seen), expect the operator's call for the purchase of new railcars (TED, main CPV a vehicle class at 8 digits, supplies only) within 36 months of that day.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Wikidata (asset, operator, year of service entry or inception) dated by the Wikipedia revision of the asset's article that already showed that year

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 0.93 (95% interval 0.52 to 1.67) over a baseline of 25%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 0.52 (95% interval 0.31 to 0.89) over a baseline of 43%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 255 in the file, 70 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 23%: 16 of 70 (95% interval 15% to 34%) |
| Baseline 1: same organisations, random days away from the signal's own window | 25% (organisation level; after the signal: 23%; n=70) |
| Baseline 2: matched organisations without the signal | 43% (101 control organisations) |
| Same organisations, same length of time just before the signal | 0% |
| Lift over random days | 0.93 (95% interval 0.52 to 1.67) |
| Lift over matched organisations | 0.52 (95% interval 0.31 to 0.89) |
| Lead time (signal to tender) | median 243.0 days; middle half 100.0 to 719.0; 94% at least 30 days ahead (n=16) |
| Real tenders in scope | 158; caught 36 (23%); missed 122 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long after the age is reached we wait
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 730 | 72 | 19% (14) | 18% (29 of 158) | 1.10 |
| balanced | 1095 | 70 | 23% (16) | 23% (36 of 158) | 0.93 |
| wide | 1825 | 61 | 36% (22) | 34% (53 of 158) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 70 scoreable signals (need 30)
- PASS **hit rate**: 23%, 95% interval 15% to 34% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.93 (95% interval 0.52 to 1.67) over a baseline of 25%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 0.52 (95% interval 0.31 to 0.89) over a baseline of 43%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 243.0 days (need 30)
- PASS **holds after the cut date**: cut 2017-01-01: before 22% (13 of 60), after 30% (3 of 10)

## Leakage
- Signals with any linked tender: 34. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 233. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2017-01-01: before 22% (13 of 60), after 30% (3 of 10). Holds.

## Organisations
- 117 organisations in the signals, 98 found as buyers in the corpus (67 exact name, 27 by name inside name, 4 by key words, 0 by national id); 19 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2017-01-01: Liepājas tramvajs, Tatra T4 (tram model), in service since 1967, operator Liepājas tramvajs. Reaches age 35 on 2002-01-01. (Q1788139-Q600750-35). [source](https://en.wikipedia.org/w/index.php?title=Tatra_T4&oldid=734783853)  
  **Predicted** If railcars of a public operator reach age 35 (or are already older, up to 60, when first seen), expect the operator's call for the purchase of new railcars (TED, main CPV a vehicle class at 8 digits, supplies only) within 36 months of that day. Window closes 2020-01-01.  
  **Happened** 2017-08-10, 221 days later: SIA “Liepājas tramvajs”, Latvia-Liepāja: Tramway passenger coaches. [tedapi:315649-2017](https://ted.europa.eu/en/notice/-/detail/315649-2017)
- **Saw** 2017-01-01: DVB, Tatra T4 (tram model), in service since 1967, operator DVB. Reaches age 35 on 2002-01-01. (Q446491-Q600750-35). [source](https://de.wikipedia.org/w/index.php?title=Tatra_T4&oldid=159572473)  
  **Predicted** If railcars of a public operator reach age 35 (or are already older, up to 60, when first seen), expect the operator's call for the purchase of new railcars (TED, main CPV a vehicle class at 8 digits, supplies only) within 36 months of that day. Window closes 2020-01-01.  
  **Happened** 2017-04-05, 94 days later: Dresdner Verkehrsbetriebe AG, Germany-Dresden: Tramway passenger coaches. [tedapi:126942-2017](https://ted.europa.eu/en/notice/-/detail/126942-2017)
- **Saw** 2017-01-01: VAG, VAG Class DT1 (rolling stock class), in service since 1970, operator VAG. Reaches age 35 on 2005-01-01. (Q1557682-Q1454245-35). [source](https://de.wikipedia.org/w/index.php?title=VAG-Baureihe_DT1&oldid=159718178)  
  **Predicted** If railcars of a public operator reach age 35 (or are already older, up to 60, when first seen), expect the operator's call for the purchase of new railcars (TED, main CPV a vehicle class at 8 digits, supplies only) within 36 months of that day. Window closes 2020-01-01.  
  **Happened** 2018-12-15, 713 days later: VAG Verkehrs-Aktiengesellschaft, Germany-Nuremberg: Tramway passenger coaches. [tedapi:553543-2018](https://ted.europa.eu/en/notice/-/detail/553543-2018)
- **Saw** 2017-01-01: České dráhy, a.s., ČD Class 460 (rolling stock class), in service since 1971, operator České dráhy, a.s.. Reaches age 35 on 2006-01-01. (Q304944-Q336940-35). [source](https://cs.wikipedia.org/w/index.php?title=Elektrická_jednotka_460&oldid=14501403)  
  **Predicted** If railcars of a public operator reach age 35 (or are already older, up to 60, when first seen), expect the operator's call for the purchase of new railcars (TED, main CPV a vehicle class at 8 digits, supplies only) within 36 months of that day. Window closes 2020-01-01.  
  **Happened** 2017-02-21, 51 days later: České dráhy, a.s., Czech Republic-Prague: Locomotives. [tedapi:65614-2017](https://ted.europa.eu/en/notice/-/detail/65614-2017)
- **Saw** 2017-01-01: Trenitalia S.p.A., FS Class ALe 803 (electric rail motor coach), in service since 1961, operator Trenitalia S.p.A.. Reaches age 35 on 1996-01-01; same cohort: FS low-floor railway coaches (1967), FS MDVC carriages (1981). (Q286650-Q693407-35). [source](https://it.wikipedia.org/w/index.php?title=Automotrice_FS_ALe_803&oldid=83146756)  
  **Predicted** If railcars of a public operator reach age 35 (or are already older, up to 60, when first seen), expect the operator's call for the purchase of new railcars (TED, main CPV a vehicle class at 8 digits, supplies only) within 36 months of that day. Window closes 2020-01-01.  
  **Happened** 2019-01-08, 737 days later: Trenitalia S.p.A. - Direzione tecnica, Italy-Rome: Railway passenger coaches. [tedapi:8028-2019](https://ted.europa.eu/en/notice/-/detail/8028-2019)

Signals with no tender (false alarms): 2017-01-01 Société nationale des chemins de fer français (Q13646-Q3574423-35); 2017-01-01 MÁV Magyar Államvasutak Zártkörűen Működő Részvénytársaság (Q168082-Q293704-35); 2017-01-01 ATAC SpA (Q530087-Q3997310-35).
Tenders with no signal (misses): [tedapi:803174-2026](https://ted.europa.eu/en/notice/-/detail/803174-2026) 2026-11-18; [tedapi:793606-2026](https://ted.europa.eu/en/notice/-/detail/793606-2026) 2026-11-16; [tedapi:617560-2026](https://ted.europa.eu/en/notice/-/detail/617560-2026) 2026-09-08.

Corpus: 4,720,359 notices (2,120,847 calls), 2016-11-29 to 2026-11-27; plus lab/corpus_extra/w4-asset-age-rail-sea-ted.jsonl (13714 tenders). Thresholds: lab/bench.py, top of file.
