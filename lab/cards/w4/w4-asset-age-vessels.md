# PARTIAL: Fleet age: vessels reach age 35 at a public operator (Wikidata + dated Wikipedia revision)

**Idea.** A public operator's vessels turn 35 years old (or are already older when we first see them): expect its purchase tender for new ones.
**Rule.** If vessels of a public operator reach age 35 (or are already older, up to 60, when first seen), expect the operator's call for the purchase of new vessels (TED, main CPV a vehicle class at 8 digits, supplies only) within 36 months of that day.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Wikidata (asset, operator, year of service entry or inception) dated by the Wikipedia revision of the asset's article that already showed that year

**Verdict: PARTIAL.** fails: enough signals (26 scoreable signals (need 30)); fails: beats the same organisations on random days (lift 0.86 (95% interval 0.38 to 1.95) over a baseline of 32%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 0.66 (95% interval 0.31 to 1.41) over a baseline of 42%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2017-01-01: before 29% (6 of 21), after 20% (1 of 5); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 322 in the file, 26 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 27%: 7 of 26 (95% interval 14% to 46%) |
| Baseline 1: same organisations, random days away from the signal's own window | 32% (organisation level; after the signal: 27%; n=26) |
| Baseline 2: matched organisations without the signal | 42% (116 control organisations) |
| Same organisations, same length of time just before the signal | 50% |
| Lift over random days | 0.86 (95% interval 0.38 to 1.95) |
| Lift over matched organisations | 0.66 (95% interval 0.31 to 1.41) |
| Lead time (signal to tender) | median 374.0 days; middle half 214.5 to 1322.0; 100% at least 30 days ahead (n=7) |
| Real tenders in scope | 110; caught 33 (30%); missed 77 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long after the age is reached we wait
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 730 | 26 | 27% (7) | 25% (27 of 110) | 0.90 |
| balanced | 1095 | 26 | 27% (7) | 30% (33 of 110) | 0.86 |
| wide | 1825 | 22 | 41% (9) | 35% (38 of 110) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 26 scoreable signals (need 30)
- PASS **hit rate**: 27%, 95% interval 14% to 46% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.86 (95% interval 0.38 to 1.95) over a baseline of 32%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 0.66 (95% interval 0.31 to 1.41) over a baseline of 42%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 374.0 days (need 30)
- FAIL **holds after the cut date**: cut 2017-01-01: before 29% (6 of 21), after 20% (1 of 5); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 11. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 308. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2017-01-01: before 29% (6 of 21), after 20% (1 of 5); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 193 organisations in the signals, 56 found as buyers in the corpus (39 exact name, 11 by name inside name, 6 by key words, 0 by national id); 137 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2017-01-01: Jadranska Linijska Plovidba, MF Liburnija (ferry), in service since 1965, operator Jadranska Linijska Plovidba. Reaches age 35 on 2000-01-01; same cohort: MF Lastovo (1970), MS Marko Polo (1973), MS Sis (1974), Q3715788 (1979). (Q652564-Q3831856-35). [source](https://hr.wikipedia.org/w/index.php?title=M/T_Liburnija&oldid=4575910)  
  **Predicted** If vessels of a public operator reach age 35 (or are already older, up to 60, when first seen), expect the operator's call for the purchase of new vessels (TED, main CPV a vehicle class at 8 digits, supplies only) within 36 months of that day. Window closes 2020-01-01.  
  **Happened** 2018-01-10, 374 days later: Jadrolinija, Croatia-Rijeka: Ships and similar vessels for the transport of persons or goods. [tedapi:8827-2018](https://ted.europa.eu/en/notice/-/detail/8827-2018)
- **Saw** 2017-01-01: Salvamento Maritimo, Q6092976 (ship), in service since 1984, operator Salvamento Maritimo. Reaches age 35 on 2019-01-01. (Q2017801-Q6092976-35). [source](https://es.wikipedia.org/w/index.php?title=Punta_Mayor_(BS-31)&oldid=90394910)  
  **Predicted** If vessels of a public operator reach age 35 (or are already older, up to 60, when first seen), expect the operator's call for the purchase of new vessels (TED, main CPV a vehicle class at 8 digits, supplies only) within 36 months of that day. Window closes 2021-12-31.  
  **Happened** 2019-04-03, 822 days later: Dirección de la Sociedad de Salvamento y Seguridad Marítima, Spain-Madrid: Rescue vessels. [tedapi:153695-2019](https://ted.europa.eu/en/notice/-/detail/153695-2019)
- **Saw** 2017-01-01: Försvarets materielverk, MS «Årdal» (ship), in service since 1980, operator Försvarets materielverk. Reaches age 35 on 2015-01-01. (Q5251219-Q20111903-35). [source](https://no.wikipedia.org/w/index.php?title=MS_«Årdal»&oldid=15455042)  
  **Predicted** If vessels of a public operator reach age 35 (or are already older, up to 60, when first seen), expect the operator's call for the purchase of new vessels (TED, main CPV a vehicle class at 8 digits, supplies only) within 36 months of that day. Window closes 2020-01-01.  
  **Happened** 2017-03-03, 61 days later: FMV, Sweden-Stockholm: Rescue vessels. [tedapi:81387-2017](https://ted.europa.eu/en/notice/-/detail/81387-2017)
- **Saw** 2017-01-01: Ferrovie dello Stato Italiane, Scilla (ferry, train ferry), in service since 1985, operator Ferrovie dello Stato Italiane. Reaches age 35 on 2020-01-01. (Q83823-Q3952346-35). [source](https://it.wikipedia.org/w/index.php?title=Scilla_(traghetto)&oldid=77941586)  
  **Predicted** If vessels of a public operator reach age 35 (or are already older, up to 60, when first seen), expect the operator's call for the purchase of new vessels (TED, main CPV a vehicle class at 8 digits, supplies only) within 36 months of that day. Window closes 2022-12-31.  
  **Happened** 2021-12-28, 1822 days later: Rete Ferroviaria Italiana — società con socio unico soggetta alla direzione e coordinamento di Ferrovie dello Stato Italiane SpA a norma dell’art. 2497 sexies del codice civile e del D.Lgs. 112/2015 — Direzione Acquisti — sede di Roma, Italy-Rome: Ships and similar vessels for the transport of persons or goods. [tedapi:671677-2021](https://ted.europa.eu/en/notice/-/detail/671677-2021)
- **Saw** 2021-01-01: Jadranska Linijska Plovidba, Postira (ship), in service since 1963, operator Jadranska Linijska Plovidba. Reaches age 35 on 1998-01-01. (Q652564-Q83645466-35). [source](https://hr.wikipedia.org/w/index.php?title=M/B_Postira&oldid=5547384)  
  **Predicted** If vessels of a public operator reach age 35 (or are already older, up to 60, when first seen), expect the operator's call for the purchase of new vessels (TED, main CPV a vehicle class at 8 digits, supplies only) within 36 months of that day. Window closes 2024-01-01.  
  **Happened** 2021-04-12, 101 days later: Jadrolinija, Croatia-Rijeka: Ships and similar vessels for the transport of persons or goods. [tedapi:177849-2021](https://ted.europa.eu/en/notice/-/detail/177849-2021)

Signals with no tender (false alarms): 2017-01-01 Schifffahrt der Inselgemeinde Langeoog (Q2234910-Q1805141-35); 2017-01-01 Bundesbauminister (Q491637-Q1720264-35); 2017-01-01 DSB (Q83824-Q15804548-35).
Tenders with no signal (misses): [tedapi:662995-2026](https://ted.europa.eu/en/notice/-/detail/662995-2026) 2026-09-25; [tedapi:634009-2026](https://ted.europa.eu/en/notice/-/detail/634009-2026) 2026-09-15; [tedapi:471908-2026](https://ted.europa.eu/en/notice/-/detail/471908-2026) 2026-07-08.

Corpus: 4,720,359 notices (2,120,847 calls), 2016-11-29 to 2026-11-27; plus lab/corpus_extra/w4-asset-age-rail-sea-ted.jsonl (13714 tenders). Thresholds: lab/bench.py, top of file.
