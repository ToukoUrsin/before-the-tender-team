# PARTIAL: Fleet age: vessels reach age 40 at a public operator (Wikidata + dated Wikipedia revision)

**Idea.** A public operator's vessels turn 40 years old (or are already older when we first see them): expect its purchase tender for new ones.
**Rule.** If vessels of a public operator reach age 40 (or are already older, up to 60, when first seen), expect the operator's call for the purchase of new vessels (TED, main CPV a vehicle class at 8 digits, supplies only) within 36 months of that day.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Wikidata (asset, operator, year of service entry or inception) dated by the Wikipedia revision of the asset's article that already showed that year

**Verdict: PARTIAL.** fails: enough signals (23 scoreable signals (need 30)); fails: beats the same organisations on random days (lift 0.89 (95% interval 0.37 to 2.19) over a baseline of 29%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 0.67 (95% interval 0.30 to 1.52) over a baseline of 40%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2017-01-01: before 26% (5 of 19), after 25% (1 of 4); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 334 in the file, 23 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 26%: 6 of 23 (95% interval 13% to 46%) |
| Baseline 1: same organisations, random days away from the signal's own window | 29% (organisation level; after the signal: 26%; n=23) |
| Baseline 2: matched organisations without the signal | 40% (116 control organisations) |
| Same organisations, same length of time just before the signal | 33% |
| Lift over random days | 0.89 (95% interval 0.37 to 2.19) |
| Lift over matched organisations | 0.67 (95% interval 0.30 to 1.52) |
| Lead time (signal to tender) | median 781.0 days; middle half 339.5 to 1468.5; 100% at least 30 days ahead (n=6) |
| Real tenders in scope | 110; caught 19 (17%); missed 91 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long after the age is reached we wait
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 730 | 25 | 24% (6) | 11% (12 of 110) | 0.97 |
| balanced | 1095 | 23 | 26% (6) | 17% (19 of 110) | 0.89 |
| wide | 1825 | 22 | 36% (8) | 37% (41 of 110) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 23 scoreable signals (need 30)
- PASS **hit rate**: 26%, 95% interval 13% to 46% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.89 (95% interval 0.37 to 2.19) over a baseline of 29%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 0.67 (95% interval 0.30 to 1.52) over a baseline of 40%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 781.0 days (need 30)
- FAIL **holds after the cut date**: cut 2017-01-01: before 26% (5 of 19), after 25% (1 of 4); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 10. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 320. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2017-01-01: before 26% (5 of 19), after 25% (1 of 4); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 193 organisations in the signals, 56 found as buyers in the corpus (39 exact name, 11 by name inside name, 6 by key words, 0 by national id); 137 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2017-01-01: Jadranska Linijska Plovidba, MF Liburnija (ferry), in service since 1965, operator Jadranska Linijska Plovidba. Reaches age 40 on 2005-01-01; same cohort: MF Lastovo (1970), MS Marko Polo (1973), MS Sis (1974). (Q652564-Q3831856-40). [source](https://hr.wikipedia.org/w/index.php?title=M/T_Liburnija&oldid=4575910)  
  **Predicted** If vessels of a public operator reach age 40 (or are already older, up to 60, when first seen), expect the operator's call for the purchase of new vessels (TED, main CPV a vehicle class at 8 digits, supplies only) within 36 months of that day. Window closes 2020-01-01.  
  **Happened** 2018-01-10, 374 days later: Jadrolinija, Croatia-Rijeka: Ships and similar vessels for the transport of persons or goods. [tedapi:8827-2018](https://ted.europa.eu/en/notice/-/detail/8827-2018)
- **Saw** 2017-01-01: Ferrovie dello Stato Italiane, Iginia (ferry, train ferry), in service since 1969, operator Ferrovie dello Stato Italiane. Reaches age 40 on 2009-01-01. (Q83823-Q3792210-40). [source](https://it.wikipedia.org/w/index.php?title=Iginia_(traghetto)&oldid=82630084)  
  **Predicted** If vessels of a public operator reach age 40 (or are already older, up to 60, when first seen), expect the operator's call for the purchase of new vessels (TED, main CPV a vehicle class at 8 digits, supplies only) within 36 months of that day. Window closes 2020-01-01.  
  **Happened** 2017-11-25, 328 days later: Rete Ferroviaria Italiana SpA — Società con Socio Unico Soggetta alla Direzione e coordinamento di Ferrovie dello Stato SpA Direzione Acquisti, Italy-Rome: Car carriers. [tedapi:473781-2017](https://ted.europa.eu/en/notice/-/detail/473781-2017)
- **Saw** 2017-01-01: KBV, KBV 282 (ship), in service since 1980, operator KBV. Reaches age 40 on 2020-01-01. (Q3266836-Q10542211-40). [source](https://sv.wikipedia.org/w/index.php?title=KBV_282&oldid=30019861)  
  **Predicted** If vessels of a public operator reach age 40 (or are already older, up to 60, when first seen), expect the operator's call for the purchase of new vessels (TED, main CPV a vehicle class at 8 digits, supplies only) within 36 months of that day. Window closes 2022-12-31.  
  **Happened** 2020-04-03, 1188 days later: Kustbevakningen, Sweden-Karlskrona: Pollution-control vessels. [tedapi:158846-2020](https://ted.europa.eu/en/notice/-/detail/158846-2020)
- **Saw** 2017-01-01: Jadranska Linijska Plovidba, Q3715788 (ferry), in service since 1979, operator Jadranska Linijska Plovidba. Reaches age 40 on 2019-01-01. (Q652564-Q3715788-40). [source](https://hr.wikipedia.org/w/index.php?title=M/T_Dubrovnik&oldid=4569005)  
  **Predicted** If vessels of a public operator reach age 40 (or are already older, up to 60, when first seen), expect the operator's call for the purchase of new vessels (TED, main CPV a vehicle class at 8 digits, supplies only) within 36 months of that day. Window closes 2021-12-31.  
  **Happened** 2021-04-12, 1562 days later: Jadrolinija, Croatia-Rijeka: Ships and similar vessels for the transport of persons or goods. [tedapi:177849-2021](https://ted.europa.eu/en/notice/-/detail/177849-2021)
- **Saw** 2021-01-01: Jadranska Linijska Plovidba, Postira (ship), in service since 1963, operator Jadranska Linijska Plovidba. Reaches age 40 on 2003-01-01. (Q652564-Q83645466-40). [source](https://hr.wikipedia.org/w/index.php?title=M/B_Postira&oldid=5547384)  
  **Predicted** If vessels of a public operator reach age 40 (or are already older, up to 60, when first seen), expect the operator's call for the purchase of new vessels (TED, main CPV a vehicle class at 8 digits, supplies only) within 36 months of that day. Window closes 2024-01-01.  
  **Happened** 2021-04-12, 101 days later: Jadrolinija, Croatia-Rijeka: Ships and similar vessels for the transport of persons or goods. [tedapi:177849-2021](https://ted.europa.eu/en/notice/-/detail/177849-2021)

Signals with no tender (false alarms): 2017-01-01 Schifffahrt der Inselgemeinde Langeoog (Q2234910-Q1805141-40); 2017-01-01 Stiftung Hamburg Maritim (Q2348997-Q883560-40); 2019-01-01 DSB (Q83824-Q28549013-40).
Tenders with no signal (misses): [tedapi:662995-2026](https://ted.europa.eu/en/notice/-/detail/662995-2026) 2026-09-25; [tedapi:634009-2026](https://ted.europa.eu/en/notice/-/detail/634009-2026) 2026-09-15; [tedapi:471908-2026](https://ted.europa.eu/en/notice/-/detail/471908-2026) 2026-07-08.

Corpus: 4,720,359 notices (2,120,847 calls), 2016-11-29 to 2026-11-27; plus lab/corpus_extra/w4-asset-age-rail-sea-ted.jsonl (13714 tenders). Thresholds: lab/bench.py, top of file.
