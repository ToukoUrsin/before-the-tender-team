# PARTIAL: Denmark: local plan for a public building on display, any named tender

**Idea.** Works, design or fit-out tender naming the planned building after the plan goes on display.
**Rule.** If a Danish municipality publishes a local-plan proposal for public purposes, expect a works, design or equipment tender (CPV 45, 71, 39, 33, 37, 30, 32, 44, 42, 51) naming the same place or building within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Plandata.dk local-plan register (open WFS)

**Verdict: PARTIAL.** fails: hit rate (9.6%, 95% interval 7.4% to 12% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 1.46 (95% interval 0.96 to 2.21) over a baseline of 6.6%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 678 in the file, 519 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 9.6%: 50 of 519 (95% interval 7.4% to 12%) |
| Baseline 1: same organisations, random days away from the signal's own window | 6.6% (organisation level; after the signal: 9.6%; n=519) |
| Baseline 2: matched organisations without the signal | 0.9% (26 control organisations) |
| Same organisations, same length of time just before the signal | 9.3% |
| Lift over random days | 1.46 (95% interval 0.96 to 2.21) |
| Lift over matched organisations | 9.53 (95% interval 3.93 to 23.12) |
| Lead time (signal to tender) | median 182.5 days; middle half 78.5 to 276.5; 84% at least 30 days ahead (n=50) |
| Real tenders in scope | 2069; caught 91 (4.4%); missed 1978 |
| Of those in Viran's dataset | 33 in scope, 4 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 569 | 7.6% (43) | 3.2% (66 of 2069) | 1.44 |
| balanced | 540 | 519 | 9.6% (50) | 4.4% (91 of 2069) | 1.46 |
| wide | 730 | 459 | 11% (52) | 5.5% (114 of 2069) | 1.24 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 519 scoreable signals (need 30)
- FAIL **hit rate**: 9.6%, 95% interval 7.4% to 12% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.46 (95% interval 0.96 to 2.21) over a baseline of 6.6%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 9.53 (95% interval 3.93 to 23.12) over a baseline of 0.9%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 182.5 days (need 30)
- PASS **holds after the cut date**: cut 2023-11-27: before 10% (38 of 364), after 7.7% (12 of 155)

## Leakage
- Signals with any linked tender: 82. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (2.0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-11-27: before 10% (38 of 364), after 7.7% (12 of 155). Holds.

## Organisations
- 97 organisations in the signals, 97 found as buyers in the corpus (97 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-02-24: Ballerup Kommune, Ny bydel på Baltorpplænen (10642721). [source](https://geoserver.plandata.dk/geoserver/wfs?service=WFS&version=2.0.0&request=GetFeature&typeNames=pdk:theme_pdk_lokalplan_vedtaget&outputFormat=application/json&CQL_FILTER=planid=10642721)  
  **Predicted** If a Danish municipality publishes a local-plan proposal for public purposes, expect a works, design or equipment tender (CPV 45, 71, 39, 33, 37, 30, 32, 44, 42, 51) naming the same place or building within 730 days. Window closes 2022-08-18.  
  **Happened** 2022-04-15, 415 days later: Ballerup Kommune, EU-udbud vedrørende totalrådgivning Klimapark, Baltorpplænen.. [ted:201665-2022](https://ted.europa.eu/en/notice/-/detail/201665-2022)
- **Saw** 2022-04-20: Aarhus Kommune, Udvidelse af plejehjemmet Hørgården i Risskov (11021396). [source](https://geoserver.plandata.dk/geoserver/wfs?service=WFS&version=2.0.0&request=GetFeature&typeNames=pdk:theme_pdk_lokalplan_vedtaget&outputFormat=application/json&CQL_FILTER=planid=11021396)  
  **Predicted** If a Danish municipality publishes a local-plan proposal for public purposes, expect a works, design or equipment tender (CPV 45, 71, 39, 33, 37, 30, 32, 44, 42, 51) naming the same place or building within 730 days. Window closes 2023-10-12.  
  **Happened** 2022-07-05, 76 days later: Aarhus Kommune, Bygningsafdelingen, Sundhed og Omsorg, Aarhus Kommune - Hørgården Plejecenter - Totalentrepriseudbud.. [ted:360278-2022](https://ted.europa.eu/en/notice/-/detail/360278-2022)
- **Saw** 2022-06-22: Silkeborg Kommune, Område til offentlige formål ved Sejlgård i Funder (11131476). [source](https://geoserver.plandata.dk/geoserver/wfs?service=WFS&version=2.0.0&request=GetFeature&typeNames=pdk:theme_pdk_lokalplan_vedtaget&outputFormat=application/json&CQL_FILTER=planid=11131476)  
  **Predicted** If a Danish municipality publishes a local-plan proposal for public purposes, expect a works, design or equipment tender (CPV 45, 71, 39, 33, 37, 30, 32, 44, 42, 51) naming the same place or building within 730 days. Window closes 2023-12-14.  
  **Happened** 2022-12-09, 170 days later: Silkeborg Kommune, Børnehuset Damgårdsvej. [ted:686169-2022](https://ted.europa.eu/en/notice/-/detail/686169-2022)
- **Saw** 2023-01-25: Egedal Kommune, Område til erhverv og daginstitution på Kildedal Bakke (11200824). [source](https://geoserver.plandata.dk/geoserver/wfs?service=WFS&version=2.0.0&request=GetFeature&typeNames=pdk:theme_pdk_lokalplan_vedtaget&outputFormat=application/json&CQL_FILTER=planid=11200824)  
  **Predicted** If a Danish municipality publishes a local-plan proposal for public purposes, expect a works, design or equipment tender (CPV 45, 71, 39, 33, 37, 30, 32, 44, 42, 51) naming the same place or building within 730 days. Window closes 2024-07-18.  
  **Happened** 2023-10-18, 266 days later: Egedal Kommune, Opførelse af daginstitutionen Alpegården. [ted:632569-2023](https://ted.europa.eu/en/notice/-/detail/632569-2023)
- **Saw** 2023-04-28: Favrskov Kommune, Lokalplan nr. 426 for Kildebakken i Hadsten (11247154). [source](https://geoserver.plandata.dk/geoserver/wfs?service=WFS&version=2.0.0&request=GetFeature&typeNames=pdk:theme_pdk_lokalplan_vedtaget&outputFormat=application/json&CQL_FILTER=planid=11247154)  
  **Predicted** If a Danish municipality publishes a local-plan proposal for public purposes, expect a works, design or equipment tender (CPV 45, 71, 39, 33, 37, 30, 32, 44, 42, 51) naming the same place or building within 730 days. Window closes 2024-10-19.  
  **Happened** 2023-05-19, 21 days later: Favrskov Kommune, Hadsten – Nyt Plejecenter - Plejeboliger med tilhørende servicearealer og kommunale fællesarealer - Totalentreprise. [ted:299019-2023](https://ted.europa.eu/en/notice/-/detail/299019-2023)

Signals with no tender (false alarms): 2022-11-29 Hvidovre Kommune (2702968); 2022-04-06 Roskilde Kommune (11020262); 2024-05-28 Horsens Kommune (11286470).
Tenders with no signal (misses): [ted:824870-2026](https://ted.europa.eu/en/notice/-/detail/824870-2026) 2026-11-27; [ted:826500-2026](https://ted.europa.eu/en/notice/-/detail/826500-2026) 2026-11-27; [ted:821294-2026](https://ted.europa.eu/en/notice/-/detail/821294-2026) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
