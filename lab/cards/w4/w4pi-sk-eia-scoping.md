# PARTIAL: Slovakia: scope of assessment (rozsah hodnotenia) set in an EIA procedure for a project of a public buyer, then its works tender for the same named scheme

**Idea.** When a Slovak public body (motorway company, railways, road administration, region, city, water company, utility) has the scope of assessment (rozsah hodnotenia) of its project published in the national EIA register, the works tender for the same named scheme follows.
**Rule.** If a Slovak public buyer has the scope of assessment (rozsah hodnotenia) of an EIA procedure for its project published in the EIA register, expect its call for tenders for works (CPV 45) naming the same scheme on TED within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Enviroportál, central information system EIA/SEA (Slovak Environment Agency for the Ministry of the Environment)

**Verdict: PARTIAL.** fails: enough signals (29 scoreable signals (need 30)); fails: hit rate (3.5%, 95% interval 0.6% to 17% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 0.11 (95% interval 0.01 to 1.98) over a baseline of 17%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 2.14 (95% interval 0.13 to 34.94) over a baseline of 0.7%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2023-11-13: before 5.3% (1 of 19), after 0% (0 of 10))

| | |
|---|---|
| Signals | 44 in the file, 29 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 3.5%: 1 of 29 (95% interval 0.6% to 17%) |
| Baseline 1: same organisations, random days away from the signal's own window | 17% (organisation level; after the signal: 0%; n=23) |
| Baseline 2: matched organisations without the signal | 0.7% (46 control organisations) |
| Same organisations, same length of time just before the signal | 5.6% |
| Lift over random days | 0.11 (95% interval 0.01 to 1.98) |
| Lift over matched organisations | 2.14 (95% interval 0.13 to 34.94) |
| Lead time (signal to tender) | median 320.0 days; middle half 320.0 to 320.0; 100% at least 30 days ahead (n=1) |
| Real tenders in scope | 858; caught 3 (0.4%); missed 855 |
| Of those in Viran's dataset | 6 in scope, 0 caught |

## What to tune: how long we wait for the works tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 35 | 2.9% (1) | 0.1% (1 of 858) | 0.91 |
| balanced | 730 | 29 | 3.5% (1) | 0.4% (3 of 858) | 0.11 |
| wide | 1095 | 20 | 5.0% (1) | 0.4% (3 of 858) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 29 scoreable signals (need 30)
- FAIL **hit rate**: 3.5%, 95% interval 0.6% to 17% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.11 (95% interval 0.01 to 1.98) over a baseline of 17%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 2.14 (95% interval 0.13 to 34.94) over a baseline of 0.7%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 320.0 days (need 30)
- FAIL **holds after the cut date**: cut 2023-11-13: before 5.3% (1 of 19), after 0% (0 of 10)

## Leakage
- Signals with any linked tender: 4. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-11-13: before 5.3% (1 of 19), after 0% (0 of 10). Does not hold.

## Organisations
- 24 organisations in the signals, 24 found as buyers in the corpus (8 exact name, 0 by name inside name, 0 by key words, 16 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-12-21: PW geoenergy a. s., Využitie geotermálnej energie na výrobu elektrickej energie v stredisku E-GEO-2 Lovča (165114). [source](https://www.enviroportal.sk/eia/detail/vyuzitie-geotermalnej-energie-na-vyrobu-elektrickej-energie-v-stredisk)  
  **Predicted** If a Slovak public buyer has the scope of assessment (rozsah hodnotenia) of an EIA procedure for its project published in the EIA register, expect its call for tenders for works (CPV 45) naming the same scheme on TED within 730 days. Window closes 2024-12-20.  
  **Happened** 2023-11-06, 320 days later: PW geoenergy a. s., Realizácia prieskumných geotermálnych vrtov GTŽ-1 a GTŽ-2. [ted:673285-2023](https://ted.europa.eu/en/notice/-/detail/673285-2023)

Signals with no tender (false alarms): 2021-01-07 Národná diaľničná spoločnosť, a.s. (155391); 2022-12-21 Železnice Slovenskej republiky (166226); 2023-11-21 Slovenský plynárenský priemysel, akciová spoločnosť (167643).
Tenders with no signal (misses): [ted:826362-2026](https://ted.europa.eu/en/notice/-/detail/826362-2026) 2026-11-27; [ted:811279-2026](https://ted.europa.eu/en/notice/-/detail/811279-2026) 2026-11-23; [ted:808714-2026](https://ted.europa.eu/en/notice/-/detail/808714-2026) 2026-11-20.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
