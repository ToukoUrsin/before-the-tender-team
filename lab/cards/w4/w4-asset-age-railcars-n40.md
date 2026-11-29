# PARTIAL: Fleet age: railcars reach age 40 at a public operator (Wikidata + dated Wikipedia revision)

**Idea.** A public operator's railcars turn 40 years old (or are already older when we first see them): expect its purchase tender for new ones.
**Rule.** If railcars of a public operator reach age 40 (or are already older, up to 60, when first seen), expect the operator's call for the purchase of new railcars (TED, main CPV a vehicle class at 8 digits, supplies only) within 36 months of that day.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Wikidata (asset, operator, year of service entry or inception) dated by the Wikipedia revision of the asset's article that already showed that year

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.18 (95% interval 0.67 to 2.10) over a baseline of 25%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 0.64 (95% interval 0.39 to 1.06) over a baseline of 45%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2017-01-01: before 30% (16 of 54), after 25% (2 of 8); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 266 in the file, 62 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 29%: 18 of 62 (95% interval 19% to 41%) |
| Baseline 1: same organisations, random days away from the signal's own window | 25% (organisation level; after the signal: 30%; n=61) |
| Baseline 2: matched organisations without the signal | 45% (101 control organisations) |
| Same organisations, same length of time just before the signal | 0% |
| Lift over random days | 1.18 (95% interval 0.67 to 2.10) |
| Lift over matched organisations | 0.64 (95% interval 0.39 to 1.06) |
| Lead time (signal to tender) | median 268.5 days; middle half 113.8 to 986.0; 94% at least 30 days ahead (n=18) |
| Real tenders in scope | 158; caught 39 (25%); missed 119 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long after the age is reached we wait
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 730 | 67 | 24% (16) | 20% (32 of 158) | 1.25 |
| balanced | 1095 | 62 | 29% (18) | 25% (39 of 158) | 1.18 |
| wide | 1825 | 59 | 44% (26) | 30% (48 of 158) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 62 scoreable signals (need 30)
- PASS **hit rate**: 29%, 95% interval 19% to 41% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.18 (95% interval 0.67 to 2.10) over a baseline of 25%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 0.64 (95% interval 0.39 to 1.06) over a baseline of 45%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 268.5 days (need 30)
- FAIL **holds after the cut date**: cut 2017-01-01: before 30% (16 of 54), after 25% (2 of 8); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 33. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 244. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2017-01-01: before 30% (16 of 54), after 25% (2 of 8); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 117 organisations in the signals, 98 found as buyers in the corpus (67 exact name, 27 by name inside name, 4 by key words, 0 by national id); 19 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2017-01-01: Slovenske železnice, Pafawag 5B/6B (rolling stock class), in service since 1962, operator Slovenske železnice. Reaches age 40 on 2002-01-01; same cohort: SŽ series 711 (1970). (Q766616-Q617055-40). [source](https://en.wikipedia.org/w/index.php?title=PKP_class_EN57&oldid=753387822)  
  **Predicted** If railcars of a public operator reach age 40 (or are already older, up to 60, when first seen), expect the operator's call for the purchase of new railcars (TED, main CPV a vehicle class at 8 digits, supplies only) within 36 months of that day. Window closes 2020-01-01.  
  **Happened** 2017-09-23, 265 days later: Slovenske železnice – Tovorni promet, družba za opravljanje prevoza blaga v notranjem in mednarodnem železniškem prometu, d.o.o., Slovenia-Ljubljana: Locomotives. [tedapi:374708-2017](https://ted.europa.eu/en/notice/-/detail/374708-2017)
- **Saw** 2017-01-01: Suomen Valtion Rautatiet, VR Class Sm2 (multiple unit class), in service since 1975, operator Suomen Valtion Rautatiet. Reaches age 40 on 2015-01-01. (Q913248-Q752013-40). [source](https://fi.wikipedia.org/w/index.php?title=Sm2&oldid=15997791)  
  **Predicted** If railcars of a public operator reach age 40 (or are already older, up to 60, when first seen), expect the operator's call for the purchase of new railcars (TED, main CPV a vehicle class at 8 digits, supplies only) within 36 months of that day. Window closes 2020-01-01.  
  **Happened** 2017-04-13, 102 days later: VR-Yhtymä Oy, Finland-Helsinki: Locomotives. [tedapi:140175-2017](https://ted.europa.eu/en/notice/-/detail/140175-2017)
- **Saw** 2017-01-01: Trenitalia S.p.A., FS Class ALe 803 (electric rail motor coach), in service since 1961, operator Trenitalia S.p.A.. Reaches age 40 on 2001-01-01; same cohort: FS low-floor railway coaches (1967). (Q286650-Q693407-40). [source](https://it.wikipedia.org/w/index.php?title=Automotrice_FS_ALe_803&oldid=83146756)  
  **Predicted** If railcars of a public operator reach age 40 (or are already older, up to 60, when first seen), expect the operator's call for the purchase of new railcars (TED, main CPV a vehicle class at 8 digits, supplies only) within 36 months of that day. Window closes 2020-01-01.  
  **Happened** 2019-01-08, 737 days later: Trenitalia S.p.A. - Direzione tecnica, Italy-Rome: Railway passenger coaches. [tedapi:8028-2019](https://ted.europa.eu/en/notice/-/detail/8028-2019)
- **Saw** 2017-01-01: České dráhy, a.s., ČD Class 460 (rolling stock class), in service since 1971, operator České dráhy, a.s.. Reaches age 40 on 2011-01-01. (Q304944-Q336940-40). [source](https://cs.wikipedia.org/w/index.php?title=Elektrická_jednotka_460&oldid=14501403)  
  **Predicted** If railcars of a public operator reach age 40 (or are already older, up to 60, when first seen), expect the operator's call for the purchase of new railcars (TED, main CPV a vehicle class at 8 digits, supplies only) within 36 months of that day. Window closes 2020-01-01.  
  **Happened** 2017-02-21, 51 days later: České dráhy, a.s., Czech Republic-Prague: Locomotives. [tedapi:65614-2017](https://ted.europa.eu/en/notice/-/detail/65614-2017)
- **Saw** 2017-01-01: Trenitalia S.p.A., FS MDVC carriages (rolling stock class), in service since 1981, operator Trenitalia S.p.A.. Reaches age 40 on 2021-01-01. (Q286650-Q3660773-40). [source](https://it.wikipedia.org/w/index.php?title=Carrozze_FS_tipo_MDVC&oldid=80525653)  
  **Predicted** If railcars of a public operator reach age 40 (or are already older, up to 60, when first seen), expect the operator's call for the purchase of new railcars (TED, main CPV a vehicle class at 8 digits, supplies only) within 36 months of that day. Window closes 2024-01-01.  
  **Happened** 2022-04-05, 1920 days later: Trenitalia S.p.A. - Direzione Acquisti, Italy-Rome: Locomotives. [tedapi:178477-2022](https://ted.europa.eu/en/notice/-/detail/178477-2022)

Signals with no tender (false alarms): 2017-01-01 Société nationale des chemins de fer français (Q13646-Q288991-40); 2017-01-01 Ferrovie dello Stato Italiane (Q83823-Q3660774-40); 2017-01-01 Vlaamse Vervoermaatschappij - De Lijn (Q614819-Q1364889-40).
Tenders with no signal (misses): [tedapi:803174-2026](https://ted.europa.eu/en/notice/-/detail/803174-2026) 2026-11-18; [tedapi:793606-2026](https://ted.europa.eu/en/notice/-/detail/793606-2026) 2026-11-16; [tedapi:617560-2026](https://ted.europa.eu/en/notice/-/detail/617560-2026) 2026-09-08.

Corpus: 4,720,359 notices (2,120,847 calls), 2016-11-29 to 2026-11-27; plus lab/corpus_extra/w4-asset-age-rail-sea-ted.jsonl (13714 tenders). Thresholds: lab/bench.py, top of file.
