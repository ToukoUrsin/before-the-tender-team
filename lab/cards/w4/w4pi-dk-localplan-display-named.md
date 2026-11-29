# PARTIAL: Denmark: local plan naming a school, care home, hall or plant goes on display

**Idea.** Same as the display signal, only plans whose name carries a building type.
**Rule.** If a Danish municipality publishes a local-plan proposal whose name carries a public building type, expect its works tender (CPV 45) naming the same place and building type within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Plandata.dk local-plan register (open WFS)

**Verdict: PARTIAL.** fails: hit rate (9.1%, 95% interval 5.9% to 14% (lower end must reach 10%))

| | |
|---|---|
| Signals | 266 in the file, 208 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 9.1%: 19 of 208 (95% interval 5.9% to 14%) |
| Baseline 1: same organisations, random days away from the signal's own window | 2.0% (organisation level; after the signal: 9.1%; n=208) |
| Baseline 2: matched organisations without the signal | 0.1% (31 control organisations) |
| Same organisations, same length of time just before the signal | 4.0% |
| Lift over random days | 4.27 (95% interval 1.57 to 11.61) |
| Lift over matched organisations | 27.86 (95% interval 2.59 to 299.97) |
| Lead time (signal to tender) | median 205.0 days; middle half 108.0 to 273.0; 100% at least 30 days ahead (n=19) |
| Real tenders in scope | 646; caught 34 (5.3%); missed 612 |
| Of those in Viran's dataset | 14 in scope, 4 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 225 | 7.6% (17) | 4.0% (26 of 646) | 3.71 |
| balanced | 540 | 208 | 9.1% (19) | 5.3% (34 of 646) | 4.27 |
| wide | 730 | 176 | 10% (18) | 6.0% (39 of 646) | 3.34 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 208 scoreable signals (need 30)
- FAIL **hit rate**: 9.1%, 95% interval 5.9% to 14% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 4.27 (95% interval 1.57 to 11.61) over a baseline of 2.0%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 27.86 (95% interval 2.59 to 299.97) over a baseline of 0.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 205.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-12-05: before 8.3% (12 of 145), after 11% (7 of 63)

## Leakage
- Signals with any linked tender: 28. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-12-05: before 8.3% (12 of 145), after 11% (7 of 63). Holds.

## Organisations
- 84 organisations in the signals, 84 found as buyers in the corpus (84 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-01-25: Egedal Kommune, Område til erhverv og daginstitution på Kildedal Bakke (11200824). [source](https://geoserver.plandata.dk/geoserver/wfs?service=WFS&version=2.0.0&request=GetFeature&typeNames=pdk:theme_pdk_lokalplan_vedtaget&outputFormat=application/json&CQL_FILTER=planid=11200824)  
  **Predicted** If a Danish municipality publishes a local-plan proposal whose name carries a public building type, expect its works tender (CPV 45) naming the same place and building type within 730 days. Window closes 2024-07-18.  
  **Happened** 2023-10-18, 266 days later: Egedal Kommune, Opførelse af daginstitutionen Alpegården. [ted:632569-2023](https://ted.europa.eu/en/notice/-/detail/632569-2023)
- **Saw** 2023-03-06: Syddjurs Kommune, Lokalplan nr. 449 - Hal og skole ved Stadionvej i Hornslet (11234690). [source](https://geoserver.plandata.dk/geoserver/wfs?service=WFS&version=2.0.0&request=GetFeature&typeNames=pdk:theme_pdk_lokalplan_vedtaget&outputFormat=application/json&CQL_FILTER=planid=11234690)  
  **Predicted** If a Danish municipality publishes a local-plan proposal whose name carries a public building type, expect its works tender (CPV 45) naming the same place and building type within 730 days. Window closes 2024-08-27.  
  **Happened** 2023-06-12, 98 days later: Syddjurs Kommune, Udbud af hovedentreprise for udbygningen af Hornslet skole.. [ted:346990-2023](https://ted.europa.eu/en/notice/-/detail/346990-2023)
- **Saw** 2023-06-22: Lyngby-Taarbæk Kommune, for udbygning af Engelsborgskolen ved Chr. X. Alle (11253160). [source](https://geoserver.plandata.dk/geoserver/wfs?service=WFS&version=2.0.0&request=GetFeature&typeNames=pdk:theme_pdk_lokalplan_vedtaget&outputFormat=application/json&CQL_FILTER=planid=11253160)  
  **Predicted** If a Danish municipality publishes a local-plan proposal whose name carries a public building type, expect its works tender (CPV 45) naming the same place and building type within 730 days. Window closes 2024-12-13.  
  **Happened** 2024-07-15, 389 days later: Lyngby-Taarbæk Kommune, Totalentreprise vedrørende Engelsborgskolen - Bygning Z. [ted:421098-2024](https://ted.europa.eu/en/notice/-/detail/421098-2024)
- **Saw** 2024-01-30: Viborg Kommune, Område til skole- og fritidsformål ved Søndergade i Stoholm (11300202). [source](https://geoserver.plandata.dk/geoserver/wfs?service=WFS&version=2.0.0&request=GetFeature&typeNames=pdk:theme_pdk_lokalplan_vedtaget&outputFormat=application/json&CQL_FILTER=planid=11300202)  
  **Predicted** If a Danish municipality publishes a local-plan proposal whose name carries a public building type, expect its works tender (CPV 45) naming the same place and building type within 730 days. Window closes 2025-07-23.  
  **Happened** 2024-03-18, 48 days later: Viborg kommune, Udbud af storentreprise for udførelse af ny Stoholm skole.. [ted:161481-2024](https://ted.europa.eu/en/notice/-/detail/161481-2024)
- **Saw** 2025-05-27: Viborg Kommune, Domkirkekvarteret i Viborg (12086798). [source](https://geoserver.plandata.dk/geoserver/wfs?service=WFS&version=2.0.0&request=GetFeature&typeNames=pdk:theme_pdk_lokalplan_vedtaget&outputFormat=application/json&CQL_FILTER=planid=12086798)  
  **Predicted** If a Danish municipality publishes a local-plan proposal whose name carries a public building type, expect its works tender (CPV 45) naming the same place and building type within 730 days. Window closes 2026-11-18.  
  **Happened** 2025-12-18, 205 days later: Viborg Kommune, Prækvalifikation: Domkirkekvarteret i Viborg - Byrum - Hovedentreprise. [ted:844874-2025](https://ted.europa.eu/en/notice/-/detail/844874-2025)

Signals with no tender (false alarms): 2021-01-26 Rødovre Kommune (9675170); 2022-03-16 Kolding Kommune (10986852); 2023-10-30 Slagelse Kommune (11280099).
Tenders with no signal (misses): [ted:824870-2026](https://ted.europa.eu/en/notice/-/detail/824870-2026) 2026-11-27; [ted:821294-2026](https://ted.europa.eu/en/notice/-/detail/821294-2026) 2026-11-26; [ted:817733-2026](https://ted.europa.eu/en/notice/-/detail/817733-2026) 2026-11-25.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
