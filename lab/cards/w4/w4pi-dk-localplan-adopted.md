# PARTIAL: Denmark: local plan for a public building is adopted

**Idea.** The same plans, counted from final adoption instead of display.
**Rule.** If a Danish municipality adopts a local plan for public purposes, expect its works tender (CPV 45) naming the same place or building within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Plandata.dk local-plan register (open WFS)

**Verdict: PARTIAL.** fails: hit rate (5.6%, 95% interval 3.8% to 8.1% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 2.01 (95% interval 1.04 to 3.90) over a baseline of 2.7%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 596 in the file, 446 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 5.6%: 25 of 446 (95% interval 3.8% to 8.1%) |
| Baseline 1: same organisations, random days away from the signal's own window | 2.7% (organisation level; after the signal: 5.6%; n=444) |
| Baseline 2: matched organisations without the signal | 0.2% (23 control organisations) |
| Same organisations, same length of time just before the signal | 5.7% |
| Lift over random days | 2.01 (95% interval 1.04 to 3.90) |
| Lift over matched organisations | 17.00 (95% interval 3.29 to 87.77) |
| Lead time (signal to tender) | median 202.0 days; middle half 104.0 to 392.0; 92% at least 30 days ahead (n=25) |
| Real tenders in scope | 703; caught 48 (6.8%); missed 655 |
| Of those in Viran's dataset | 16 in scope, 6 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 485 | 4.1% (20) | 5.0% (35 of 703) | 1.94 |
| balanced | 540 | 446 | 5.6% (25) | 6.8% (48 of 703) | 2.01 |
| wide | 730 | 384 | 7.0% (27) | 8.4% (59 of 703) | 1.41 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 446 scoreable signals (need 30)
- FAIL **hit rate**: 5.6%, 95% interval 3.8% to 8.1% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 2.01 (95% interval 1.04 to 3.90) over a baseline of 2.7%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 17.00 (95% interval 3.29 to 87.77) over a baseline of 0.2%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 202.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-02-26: before 5.7% (18 of 317), after 5.4% (7 of 129)

## Leakage
- Signals with any linked tender: 41. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-02-26: before 5.7% (18 of 317), after 5.4% (7 of 129). Holds.

## Organisations
- 95 organisations in the signals, 95 found as buyers in the corpus (95 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-06-25: Aalborg Kommune, Plejehjem, Gandrup (10694641). [source](https://geoserver.plandata.dk/geoserver/wfs?service=WFS&version=2.0.0&request=GetFeature&typeNames=pdk:theme_pdk_lokalplan_vedtaget&outputFormat=application/json&CQL_FILTER=planid=10694641)  
  **Predicted** If a Danish municipality adopts a local plan for public purposes, expect its works tender (CPV 45) naming the same place or building within 730 days. Window closes 2022-12-17.  
  **Happened** 2021-08-13, 49 days later: Sundby-Hvorup Boligselskab, afd. 65, Nyt plejehjem i Gandrup. [ted:410822-2021](https://ted.europa.eu/en/notice/-/detail/410822-2021)
- **Saw** 2023-05-12: Silkeborg Kommune, Offentligt område ved Granmosevej i Kjellerup (11192271). [source](https://geoserver.plandata.dk/geoserver/wfs?service=WFS&version=2.0.0&request=GetFeature&typeNames=pdk:theme_pdk_lokalplan_vedtaget&outputFormat=application/json&CQL_FILTER=planid=11192271)  
  **Predicted** If a Danish municipality adopts a local plan for public purposes, expect its works tender (CPV 45) naming the same place or building within 730 days. Window closes 2024-11-02.  
  **Happened** 2024-06-07, 392 days later: Silkeborg Kommune, Nyt Bo- og dagtilbud til handicappede, Granmosevej i Kjellerup for Silkeborg Kommune - Udbud af fagentrepriser. [ted:336882-2024](https://ted.europa.eu/en/notice/-/detail/336882-2024)
- **Saw** 2023-07-06: Egedal Kommune, Område til erhverv og daginstitution på Kildedal Bakke (11200824). [source](https://geoserver.plandata.dk/geoserver/wfs?service=WFS&version=2.0.0&request=GetFeature&typeNames=pdk:theme_pdk_lokalplan_vedtaget&outputFormat=application/json&CQL_FILTER=planid=11200824)  
  **Predicted** If a Danish municipality adopts a local plan for public purposes, expect its works tender (CPV 45) naming the same place or building within 730 days. Window closes 2024-12-27.  
  **Happened** 2023-10-18, 104 days later: Egedal Kommune, Opførelse af daginstitutionen Alpegården. [ted:632569-2023](https://ted.europa.eu/en/notice/-/detail/632569-2023)
- **Saw** 2024-02-01: Herning Kommune, Nyt plejecenter ved Studsgårdvej i Snejbjerg (11276649). [source](https://geoserver.plandata.dk/geoserver/wfs?service=WFS&version=2.0.0&request=GetFeature&typeNames=pdk:theme_pdk_lokalplan_vedtaget&outputFormat=application/json&CQL_FILTER=planid=11276649)  
  **Predicted** If a Danish municipality adopts a local plan for public purposes, expect its works tender (CPV 45) naming the same place or building within 730 days. Window closes 2025-07-25.  
  **Happened** 2024-08-21, 202 days later: Herning Kommune, EU-Udbud vedr. Nyt plejecenter i Snejbjerg. [ted:500197-2024](https://ted.europa.eu/en/notice/-/detail/500197-2024)
- **Saw** 2025-05-06: Favrskov Kommune, Skole, daginstitution og boligområde i Foldby-Norring (11479807). [source](https://geoserver.plandata.dk/geoserver/wfs?service=WFS&version=2.0.0&request=GetFeature&typeNames=pdk:theme_pdk_lokalplan_vedtaget&outputFormat=application/json&CQL_FILTER=planid=11479807)  
  **Predicted** If a Danish municipality adopts a local plan for public purposes, expect its works tender (CPV 45) naming the same place or building within 730 days. Window closes 2026-10-28.  
  **Happened** 2026-09-14, 496 days later: Favrskov Kommune, Ny Korsholm Skole- og Børneunivers. [ted:629872-2026](https://ted.europa.eu/en/notice/-/detail/629872-2026) (in Viran's dataset)

Signals with no tender (false alarms): 2023-06-12 Hvidovre Kommune (2702968); 2022-12-22 Holbæk Kommune (10967555); 2024-01-26 Lyngby-Taarbæk Kommune (11255062).
Tenders with no signal (misses): [ted:824870-2026](https://ted.europa.eu/en/notice/-/detail/824870-2026) 2026-11-27; [ted:821294-2026](https://ted.europa.eu/en/notice/-/detail/821294-2026) 2026-11-26; [ted:817733-2026](https://ted.europa.eu/en/notice/-/detail/817733-2026) 2026-11-25.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
