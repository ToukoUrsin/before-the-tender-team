# PARTIAL: Denmark: local plan for a public building goes on display

**Idea.** When a municipality puts a local plan for a public building on public display, its works tender for that named building follows.
**Rule.** If a Danish municipality publishes a local-plan proposal for public purposes, expect its works tender (CPV 45) naming the same place or building within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Plandata.dk local-plan register (open WFS)

**Verdict: PARTIAL.** fails: hit rate (6.0%, 95% interval 4.2% to 8.3% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 2.09 (95% interval 1.14 to 3.81) over a baseline of 2.8%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 678 in the file, 519 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 6.0%: 31 of 519 (95% interval 4.2% to 8.3%) |
| Baseline 1: same organisations, random days away from the signal's own window | 2.8% (organisation level; after the signal: 6.0%; n=519) |
| Baseline 2: matched organisations without the signal | 0.2% (22 control organisations) |
| Same organisations, same length of time just before the signal | 2.9% |
| Lift over random days | 2.09 (95% interval 1.14 to 3.81) |
| Lift over matched organisations | 18.53 (95% interval 3.98 to 86.30) |
| Lead time (signal to tender) | median 209.0 days; middle half 115.5 to 305.5; 94% at least 30 days ahead (n=31) |
| Real tenders in scope | 711; caught 52 (7.3%); missed 659 |
| Of those in Viran's dataset | 16 in scope, 4 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 569 | 4.6% (26) | 5.6% (40 of 711) | 1.88 |
| balanced | 540 | 519 | 6.0% (31) | 7.3% (52 of 711) | 2.09 |
| wide | 730 | 459 | 7.4% (34) | 9.4% (67 of 711) | 1.73 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 519 scoreable signals (need 30)
- FAIL **hit rate**: 6.0%, 95% interval 4.2% to 8.3% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 2.09 (95% interval 1.14 to 3.81) over a baseline of 2.8%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 18.53 (95% interval 3.98 to 86.30) over a baseline of 0.2%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 209.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-11-27: before 6.0% (22 of 364), after 5.8% (9 of 155)

## Leakage
- Signals with any linked tender: 52. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-11-27: before 6.0% (22 of 364), after 5.8% (9 of 155). Holds.

## Organisations
- 97 organisations in the signals, 97 found as buyers in the corpus (97 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-06-24: Hillerød Kommune, Lokalplan for erhvervsområdet i Favrholm (10822473). [source](https://geoserver.plandata.dk/geoserver/wfs?service=WFS&version=2.0.0&request=GetFeature&typeNames=pdk:theme_pdk_lokalplan_vedtaget&outputFormat=application/json&CQL_FILTER=planid=10822473)  
  **Predicted** If a Danish municipality publishes a local-plan proposal for public purposes, expect its works tender (CPV 45) naming the same place or building within 730 days. Window closes 2022-12-16.  
  **Happened** 2022-01-19, 209 days later: Hillerød Kommune, Favrholm, Smørkildefinger - landskab og stamvej. [ted:28192-2022](https://ted.europa.eu/en/notice/-/detail/28192-2022)
- **Saw** 2021-07-20: Skanderborg Kommune, Boliger og Institution ved Horsegaard i Galten (10840048). [source](https://geoserver.plandata.dk/geoserver/wfs?service=WFS&version=2.0.0&request=GetFeature&typeNames=pdk:theme_pdk_lokalplan_vedtaget&outputFormat=application/json&CQL_FILTER=planid=10840048)  
  **Predicted** If a Danish municipality publishes a local-plan proposal for public purposes, expect its works tender (CPV 45) naming the same place or building within 730 days. Window closes 2023-01-11.  
  **Happened** 2022-05-11, 295 days later: Skanderborg Kommune, Galten Plejecenter - Plejeboliger med tilhørende servicearealer og kommunale fællesarealer - Totalentreprise. [ted:249331-2022](https://ted.europa.eu/en/notice/-/detail/249331-2022)
- **Saw** 2021-10-18: Viborg Kommune, Bolig- og centerformål ved Skalmavej i Skals (”Skalmagrunden”) (10907160). [source](https://geoserver.plandata.dk/geoserver/wfs?service=WFS&version=2.0.0&request=GetFeature&typeNames=pdk:theme_pdk_lokalplan_vedtaget&outputFormat=application/json&CQL_FILTER=planid=10907160)  
  **Predicted** If a Danish municipality publishes a local-plan proposal for public purposes, expect its works tender (CPV 45) naming the same place or building within 730 days. Window closes 2023-04-11.  
  **Happened** 2022-02-08, 113 days later: Viborg Kommune, EU-udbud på vandløbsvedligeholdelse. [ted:69004-2022](https://ted.europa.eu/en/notice/-/detail/69004-2022)
- **Saw** 2023-06-22: Lyngby-Taarbæk Kommune, for udbygning af Engelsborgskolen ved Chr. X. Alle (11253160). [source](https://geoserver.plandata.dk/geoserver/wfs?service=WFS&version=2.0.0&request=GetFeature&typeNames=pdk:theme_pdk_lokalplan_vedtaget&outputFormat=application/json&CQL_FILTER=planid=11253160)  
  **Predicted** If a Danish municipality publishes a local-plan proposal for public purposes, expect its works tender (CPV 45) naming the same place or building within 730 days. Window closes 2024-12-13.  
  **Happened** 2024-07-15, 389 days later: Lyngby-Taarbæk Kommune, Totalentreprise vedrørende Engelsborgskolen - Bygning Z. [ted:421098-2024](https://ted.europa.eu/en/notice/-/detail/421098-2024)
- **Saw** 2024-01-30: Viborg Kommune, Område til skole- og fritidsformål ved Søndergade i Stoholm (11300202). [source](https://geoserver.plandata.dk/geoserver/wfs?service=WFS&version=2.0.0&request=GetFeature&typeNames=pdk:theme_pdk_lokalplan_vedtaget&outputFormat=application/json&CQL_FILTER=planid=11300202)  
  **Predicted** If a Danish municipality publishes a local-plan proposal for public purposes, expect its works tender (CPV 45) naming the same place or building within 730 days. Window closes 2025-07-23.  
  **Happened** 2024-03-18, 48 days later: Viborg kommune, Udbud af storentreprise for udførelse af ny Stoholm skole.. [ted:161481-2024](https://ted.europa.eu/en/notice/-/detail/161481-2024)

Signals with no tender (false alarms): 2022-11-29 Hvidovre Kommune (2702968); 2022-04-01 Kalundborg Kommune (11019854); 2024-03-20 Rebild Kommune (11285404).
Tenders with no signal (misses): [ted:824870-2026](https://ted.europa.eu/en/notice/-/detail/824870-2026) 2026-11-27; [ted:821294-2026](https://ted.europa.eu/en/notice/-/detail/821294-2026) 2026-11-26; [ted:817733-2026](https://ted.europa.eu/en/notice/-/detail/817733-2026) 2026-11-25.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
