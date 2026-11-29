# PARTIAL: Fleet age: vessels reach age 30 at a public operator (Wikidata + dated Wikipedia revision)

**Idea.** A public operator's vessels turn 30 years old (or are already older when we first see them): expect its purchase tender for new ones.
**Rule.** If vessels of a public operator reach age 30 (or are already older, up to 60, when first seen), expect the operator's call for the purchase of new vessels (TED, main CPV a vehicle class at 8 digits, supplies only) within 36 months of that day.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Wikidata (asset, operator, year of service entry or inception) dated by the Wikipedia revision of the asset's article that already showed that year

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 0.80 (95% interval 0.40 to 1.61) over a baseline of 36%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 0.63 (95% interval 0.33 to 1.21) over a baseline of 44%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2017-01-01: before 28% (7 of 25), after 25% (2 of 8); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 306 in the file, 33 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 27%: 9 of 33 (95% interval 15% to 44%) |
| Baseline 1: same organisations, random days away from the signal's own window | 36% (organisation level; after the signal: 28%; n=32) |
| Baseline 2: matched organisations without the signal | 44% (116 control organisations) |
| Same organisations, same length of time just before the signal | 43% |
| Lift over random days | 0.80 (95% interval 0.40 to 1.61) |
| Lift over matched organisations | 0.63 (95% interval 0.33 to 1.21) |
| Lead time (signal to tender) | median 374.0 days; middle half 328.0 to 1189.0; 100% at least 30 days ahead (n=9) |
| Real tenders in scope | 110; caught 31 (28%); missed 79 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long after the age is reached we wait
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 730 | 35 | 26% (9) | 25% (28 of 110) | 1.03 |
| balanced | 1095 | 33 | 27% (9) | 28% (31 of 110) | 0.80 |
| wide | 1825 | 25 | 36% (9) | 43% (47 of 110) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 33 scoreable signals (need 30)
- PASS **hit rate**: 27%, 95% interval 15% to 44% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.80 (95% interval 0.40 to 1.61) over a baseline of 36%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 0.63 (95% interval 0.33 to 1.21) over a baseline of 44%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 374.0 days (need 30)
- FAIL **holds after the cut date**: cut 2017-01-01: before 28% (7 of 25), after 25% (2 of 8); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 14. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 292. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2017-01-01: before 28% (7 of 25), after 25% (2 of 8); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 193 organisations in the signals, 56 found as buyers in the corpus (39 exact name, 11 by name inside name, 6 by key words, 0 by national id); 137 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2017-01-01: Jadranska Linijska Plovidba, Mate Balota (ferry), in service since 1988, operator Jadranska Linijska Plovidba. Reaches age 30 on 2018-01-01. (Q652564-Q3851706-30). [source](https://hr.wikipedia.org/w/index.php?title=M/T_Mate_Balota&oldid=4574579)  
  **Predicted** If vessels of a public operator reach age 30 (or are already older, up to 60, when first seen), expect the operator's call for the purchase of new vessels (TED, main CPV a vehicle class at 8 digits, supplies only) within 36 months of that day. Window closes 2020-12-31.  
  **Happened** 2018-01-10, 374 days later: Jadrolinija, Croatia-Rijeka: Ships and similar vessels for the transport of persons or goods. [tedapi:8827-2018](https://ted.europa.eu/en/notice/-/detail/8827-2018)
- **Saw** 2017-01-01: Ferrovie dello Stato Italiane, Iginia (ferry, train ferry), in service since 1969, operator Ferrovie dello Stato Italiane. Reaches age 30 on 1999-01-01; same cohort: Scilla (1985). (Q83823-Q3792210-30). [source](https://it.wikipedia.org/w/index.php?title=Iginia_(traghetto)&oldid=82630084)  
  **Predicted** If vessels of a public operator reach age 30 (or are already older, up to 60, when first seen), expect the operator's call for the purchase of new vessels (TED, main CPV a vehicle class at 8 digits, supplies only) within 36 months of that day. Window closes 2020-01-01.  
  **Happened** 2017-11-25, 328 days later: Rete Ferroviaria Italiana SpA — Società con Socio Unico Soggetta alla Direzione e coordinamento di Ferrovie dello Stato SpA Direzione Acquisti, Italy-Rome: Car carriers. [tedapi:473781-2017](https://ted.europa.eu/en/notice/-/detail/473781-2017)
- **Saw** 2017-01-01: Försvarets materielverk, MS «Årdal» (ship), in service since 1980, operator Försvarets materielverk. Reaches age 30 on 2010-01-01. (Q5251219-Q20111903-30). [source](https://no.wikipedia.org/w/index.php?title=MS_«Årdal»&oldid=15455042)  
  **Predicted** If vessels of a public operator reach age 30 (or are already older, up to 60, when first seen), expect the operator's call for the purchase of new vessels (TED, main CPV a vehicle class at 8 digits, supplies only) within 36 months of that day. Window closes 2020-01-01.  
  **Happened** 2017-03-03, 61 days later: FMV, Sweden-Stockholm: Rescue vessels. [tedapi:81387-2017](https://ted.europa.eu/en/notice/-/detail/81387-2017)
- **Saw** 2017-01-01: Jadranska Linijska Plovidba, HSC Adriana (ship), in service since 1992, operator Jadranska Linijska Plovidba. Reaches age 30 on 2022-01-01. (Q652564-Q3449632-30). [source](https://hr.wikipedia.org/w/index.php?title=HSC_Adriana&oldid=4683087)  
  **Predicted** If vessels of a public operator reach age 30 (or are already older, up to 60, when first seen), expect the operator's call for the purchase of new vessels (TED, main CPV a vehicle class at 8 digits, supplies only) within 36 months of that day. Window closes 2024-12-31.  
  **Happened** 2022-11-18, 2147 days later: Jadrolinija, Croatia-Rijeka: Ships and similar vessels for the transport of persons or goods. [tedapi:640461-2022](https://ted.europa.eu/en/notice/-/detail/640461-2022)
- **Saw** 2021-01-01: Sjofartsverket, HSwMS Viggen (sonobuoy vessel), in service since 1993, operator Sjofartsverket. Reaches age 30 on 2023-01-01. (Q2611680-Q81508784-30). [source](https://sv.wikipedia.org/w/index.php?title=M/S_Anders_Bure&oldid=47102941)  
  **Predicted** If vessels of a public operator reach age 30 (or are already older, up to 60, when first seen), expect the operator's call for the purchase of new vessels (TED, main CPV a vehicle class at 8 digits, supplies only) within 36 months of that day. Window closes 2025-12-31.  
  **Happened** 2024-04-04, 1189 days later: Sjöfartsverket, Sweden – Boats – Eldriven transportbåt. [tedapi:199466-2024](https://ted.europa.eu/en/notice/-/detail/199466-2024)

Signals with no tender (false alarms): 2017-01-01 Schifffahrt der Inselgemeinde Langeoog (Q2234910-Q1805141-30); 2017-01-01 Marine royale (Q217406-Q3060903-30); 2019-01-01 DSB (Q83824-Q28549013-30).
Tenders with no signal (misses): [tedapi:662995-2026](https://ted.europa.eu/en/notice/-/detail/662995-2026) 2026-09-25; [tedapi:634009-2026](https://ted.europa.eu/en/notice/-/detail/634009-2026) 2026-09-15; [tedapi:471908-2026](https://ted.europa.eu/en/notice/-/detail/471908-2026) 2026-07-08.

Corpus: 4,720,359 notices (2,120,847 calls), 2016-11-29 to 2026-11-27; plus lab/corpus_extra/w4-asset-age-rail-sea-ted.jsonl (13714 tenders). Thresholds: lab/bench.py, top of file.
