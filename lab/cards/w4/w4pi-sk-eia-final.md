# PARTIAL: Slovakia: final EIA opinion (záverečné stanovisko) for a project of a public buyer, then its works tender for the same named scheme

**Idea.** When a Slovak public body (motorway company, railways, road administration, region, city, water company, utility) has the final opinion (záverečné stanovisko) of its project published in the national EIA register, the works tender for the same named scheme follows.
**Rule.** If a Slovak public buyer has the final opinion (záverečné stanovisko) of an EIA procedure for its project published in the EIA register, expect its call for tenders for works (CPV 45) naming the same scheme on TED within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Enviroportál, central information system EIA/SEA (Slovak Environment Agency for the Ministry of the Environment)

**Verdict: PARTIAL.** fails: enough signals (17 scoreable signals (need 30)); fails: hit rate (12%, 95% interval 3.3% to 34% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 1.05 (95% interval 0.20 to 5.35) over a baseline of 13%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 5.00 (95% interval 0.26 to 97.00) over a baseline of 0%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2023-03-29: before 0% (0 of 12), after 40% (2 of 5); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 37 in the file, 17 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 12%: 2 of 17 (95% interval 3.3% to 34%) |
| Baseline 1: same organisations, random days away from the signal's own window | 13% (organisation level; after the signal: 13%; n=15) |
| Baseline 2: matched organisations without the signal | 0% (66 control organisations) |
| Same organisations, same length of time just before the signal | 33% |
| Lift over random days | 1.05 (95% interval 0.20 to 5.35) |
| Lift over matched organisations | 5.00 (95% interval 0.26 to 97.00) |
| Lead time (signal to tender) | median 227.5 days; middle half 139.2 to 315.8; 100% at least 30 days ahead (n=2) |
| Real tenders in scope | 902; caught 29 (3.2%); missed 873 |
| Of those in Viran's dataset | 5 in scope, 0 caught |

## What to tune: how long we wait for the works tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 32 | 9.4% (3) | 2.3% (21 of 902) | 1.95 |
| balanced | 730 | 17 | 12% (2) | 3.2% (29 of 902) | 1.05 |
| wide | 1095 | 12 | 0% (0) | 3.2% (29 of 902) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 17 scoreable signals (need 30)
- FAIL **hit rate**: 12%, 95% interval 3.3% to 34% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.05 (95% interval 0.20 to 5.35) over a baseline of 13%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 5.00 (95% interval 0.26 to 97.00) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 227.5 days (need 30)
- FAIL **holds after the cut date**: cut 2023-03-29: before 0% (0 of 12), after 40% (2 of 5); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 5. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-03-29: before 0% (0 of 12), after 40% (2 of 5); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 25 organisations in the signals, 25 found as buyers in the corpus (6 exact name, 0 by name inside name, 0 by key words, 19 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-12-04: PW geoenergy a. s., Využitie geotermálnej energie na výrobu elektrickej energie v stredisku E-GEO-2 Lovča (165114). [source](https://www.enviroportal.sk/eia/detail/vyuzitie-geotermalnej-energie-na-vyrobu-elektrickej-energie-v-stredisk)  
  **Predicted** If a Slovak public buyer has the final opinion (záverečné stanovisko) of an EIA procedure for its project published in the EIA register, expect its call for tenders for works (CPV 45) naming the same scheme on TED within 730 days. Window closes 2025-12-03.  
  **Happened** 2024-01-24, 51 days later: PW geoenergy a. s., Realizácia prieskumných geotermálnych vrtov GTŽ-1 a GTŽ-2. [ted:49211-2024](https://ted.europa.eu/en/notice/-/detail/49211-2024)
- **Saw** 2023-12-15: Železnice Slovenskej republiky, Modernizácia železničnej trate Žilina - Košice, úsek trate Krompachy (mimo) - Kysak (155603). [source](https://www.enviroportal.sk/eia/detail/modernizacia-zeleznicnej-trate-zilina-kosice-usek-trate-krompachy-mimo-1)  
  **Predicted** If a Slovak public buyer has the final opinion (záverečné stanovisko) of an EIA procedure for its project published in the EIA register, expect its call for tenders for works (CPV 45) naming the same scheme on TED within 730 days. Window closes 2025-12-14.  
  **Happened** 2025-01-22, 404 days later: Železnice Slovenskej republiky, Modernizácia železničnej trate Žilina – Košice, úsek trate Poprad Tatry (mimo) – Krompachy. Časť: A.2 Vydrník (mimo) – Markušovce (mimo). [ted:43837-2025](https://ted.europa.eu/en/notice/-/detail/43837-2025)

Signals with no tender (false alarms): 2021-01-28 Slovenská elektrizačná prenosová sústava, a.s. (146749); 2021-05-20 Univerzitná nemocnica Bratislava (156471); 2022-12-15 Národná diaľničná spoločnosť, a.s. (129641).
Tenders with no signal (misses): [ted:826362-2026](https://ted.europa.eu/en/notice/-/detail/826362-2026) 2026-11-27; [ted:811279-2026](https://ted.europa.eu/en/notice/-/detail/811279-2026) 2026-11-23; [ted:808714-2026](https://ted.europa.eu/en/notice/-/detail/808714-2026) 2026-11-20.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
