# PARTIAL: Fleet age: railcars reach age 30 at a public operator (Wikidata + dated Wikipedia revision)

**Idea.** A public operator's railcars turn 30 years old (or are already older when we first see them): expect its purchase tender for new ones.
**Rule.** If railcars of a public operator reach age 30 (or are already older, up to 60, when first seen), expect the operator's call for the purchase of new railcars (TED, main CPV a vehicle class at 8 digits, supplies only) within 36 months of that day.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Wikidata (asset, operator, year of service entry or inception) dated by the Wikipedia revision of the asset's article that already showed that year

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.35 (95% interval 0.73 to 2.50) over a baseline of 19%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 0.59 (95% interval 0.36 to 0.98) over a baseline of 42%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 244 in the file, 72 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 25%: 18 of 72 (95% interval 16% to 36%) |
| Baseline 1: same organisations, random days away from the signal's own window | 19% (organisation level; after the signal: 26%; n=70) |
| Baseline 2: matched organisations without the signal | 42% (101 control organisations) |
| Same organisations, same length of time just before the signal | 0% |
| Lift over random days | 1.35 (95% interval 0.73 to 2.50) |
| Lift over matched organisations | 0.59 (95% interval 0.36 to 0.98) |
| Lead time (signal to tender) | median 268.5 days; middle half 113.8 to 737.0; 94% at least 30 days ahead (n=18) |
| Real tenders in scope | 158; caught 40 (25%); missed 118 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long after the age is reached we wait
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 730 | 76 | 18% (14) | 21% (33 of 158) | 1.20 |
| balanced | 1095 | 72 | 25% (18) | 25% (40 of 158) | 1.35 |
| wide | 1825 | 66 | 36% (24) | 37% (58 of 158) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 72 scoreable signals (need 30)
- PASS **hit rate**: 25%, 95% interval 16% to 36% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.35 (95% interval 0.73 to 2.50) over a baseline of 19%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 0.59 (95% interval 0.36 to 0.98) over a baseline of 42%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 268.5 days (need 30)
- PASS **holds after the cut date**: cut 2017-01-01: before 25% (15 of 61), after 27% (3 of 11)

## Leakage
- Signals with any linked tender: 35. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 222. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2017-01-01: before 25% (15 of 61), after 27% (3 of 11). Holds.

## Organisations
- 117 organisations in the signals, 98 found as buyers in the corpus (67 exact name, 27 by name inside name, 4 by key words, 0 by national id); 19 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2017-01-01: Slovenske železnice, Pafawag 5B/6B (rolling stock class), in service since 1962, operator Slovenske železnice. Reaches age 30 on 1992-01-01; same cohort: SŽ series 711 (1970). (Q766616-Q617055-30). [source](https://en.wikipedia.org/w/index.php?title=PKP_class_EN57&oldid=753387822)  
  **Predicted** If railcars of a public operator reach age 30 (or are already older, up to 60, when first seen), expect the operator's call for the purchase of new railcars (TED, main CPV a vehicle class at 8 digits, supplies only) within 36 months of that day. Window closes 2020-01-01.  
  **Happened** 2017-09-23, 265 days later: Slovenske železnice – Tovorni promet, družba za opravljanje prevoza blaga v notranjem in mednarodnem železniškem prometu, d.o.o., Slovenia-Ljubljana: Locomotives. [tedapi:374708-2017](https://ted.europa.eu/en/notice/-/detail/374708-2017)
- **Saw** 2017-01-01: Suomen Valtion Rautatiet, VR Class Sm2 (multiple unit class), in service since 1975, operator Suomen Valtion Rautatiet. Reaches age 30 on 2005-01-01. (Q913248-Q752013-30). [source](https://fi.wikipedia.org/w/index.php?title=Sm2&oldid=15997791)  
  **Predicted** If railcars of a public operator reach age 30 (or are already older, up to 60, when first seen), expect the operator's call for the purchase of new railcars (TED, main CPV a vehicle class at 8 digits, supplies only) within 36 months of that day. Window closes 2020-01-01.  
  **Happened** 2017-04-13, 102 days later: VR-Yhtymä Oy, Finland-Helsinki: Locomotives. [tedapi:140175-2017](https://ted.europa.eu/en/notice/-/detail/140175-2017)
- **Saw** 2017-01-01: Trenitalia S.p.A., FS Class ALe 803 (electric rail motor coach), in service since 1961, operator Trenitalia S.p.A.. Reaches age 30 on 1991-01-01; same cohort: FS low-floor railway coaches (1967), FS MDVC carriages (1981), FS ALn 663 (1983), FS MDVE carriages (1983). (Q286650-Q693407-30). [source](https://it.wikipedia.org/w/index.php?title=Automotrice_FS_ALe_803&oldid=83146756)  
  **Predicted** If railcars of a public operator reach age 30 (or are already older, up to 60, when first seen), expect the operator's call for the purchase of new railcars (TED, main CPV a vehicle class at 8 digits, supplies only) within 36 months of that day. Window closes 2020-01-01.  
  **Happened** 2019-01-08, 737 days later: Trenitalia S.p.A. - Direzione tecnica, Italy-Rome: Railway passenger coaches. [tedapi:8028-2019](https://ted.europa.eu/en/notice/-/detail/8028-2019)
- **Saw** 2017-01-01: České dráhy, a.s., ČD Class 460 (rolling stock class), in service since 1971, operator České dráhy, a.s.. Reaches age 30 on 2001-01-01. (Q304944-Q336940-30). [source](https://cs.wikipedia.org/w/index.php?title=Elektrická_jednotka_460&oldid=14501403)  
  **Predicted** If railcars of a public operator reach age 30 (or are already older, up to 60, when first seen), expect the operator's call for the purchase of new railcars (TED, main CPV a vehicle class at 8 digits, supplies only) within 36 months of that day. Window closes 2020-01-01.  
  **Happened** 2017-02-21, 51 days later: České dráhy, a.s., Czech Republic-Prague: Locomotives. [tedapi:65614-2017](https://ted.europa.eu/en/notice/-/detail/65614-2017)
- **Saw** 2017-01-01: MÁV Magyar Államvasutak Zártkörűen Működő Részvénytársaság, ÖBB 5047 (rolling stock class), in service since 1987, operator MÁV Magyar Államvasutak Zártkörűen Működő Részvénytársaság. Reaches age 30 on 2017-01-01. (Q168082-Q293704-30). [source](https://hu.wikipedia.org/w/index.php?title=ÖBB_5047/5147_sorozat&oldid=17075534)  
  **Predicted** If railcars of a public operator reach age 30 (or are already older, up to 60, when first seen), expect the operator's call for the purchase of new railcars (TED, main CPV a vehicle class at 8 digits, supplies only) within 36 months of that day. Window closes 2020-01-01.  
  **Happened** 2019-07-30, 940 days later: MÁV Magyar Államvasutak Zártkörűen Működő Részvénytársaság, Hungary-Budapest: Railway carriages. [tedapi:358350-2019](https://ted.europa.eu/en/notice/-/detail/358350-2019)

Signals with no tender (false alarms): 2017-01-01 Société nationale des chemins de fer français (Q13646-Q3574423-30); 2017-01-01 Stockholms lokaltrafik (Q970452-Q844455-30); 2021-01-01 Cotral (Q2989759-Q100312607-30).
Tenders with no signal (misses): [tedapi:617560-2026](https://ted.europa.eu/en/notice/-/detail/617560-2026) 2026-09-08; [tedapi:595441-2026](https://ted.europa.eu/en/notice/-/detail/595441-2026) 2026-08-28; [tedapi:522513-2026](https://ted.europa.eu/en/notice/-/detail/522513-2026) 2026-07-28.

Corpus: 4,720,359 notices (2,120,847 calls), 2016-11-29 to 2026-11-27; plus lab/corpus_extra/w4-asset-age-rail-sea-ted.jsonl (13714 tenders). Thresholds: lab/bench.py, top of file.
