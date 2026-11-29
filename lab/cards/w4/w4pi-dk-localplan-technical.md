# DEAD: Denmark: local plan for a technical plant goes on display

**Idea.** Local plans for technical plants (heat, water, power) and the municipal works tender after them.
**Rule.** If a Danish municipality publishes a local-plan proposal for a technical plant, expect its works or plant tender (CPV 45, 42, 44, 09, 31, 65) naming the same place within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Plandata.dk local-plan register (open WFS)

**Verdict: DEAD.** almost never followed by a tender: 1.4% of 278, interval tops out at 3.6%

| | |
|---|---|
| Signals | 377 in the file, 278 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 1.4%: 4 of 278 (95% interval 0.6% to 3.6%) |
| Baseline 1: same organisations, random days away from the signal's own window | 2.1% (organisation level; after the signal: 1.4%; n=278) |
| Baseline 2: matched organisations without the signal | 0.1% (45 control organisations) |
| Same organisations, same length of time just before the signal | 2.5% |
| Lift over random days | 0.70 (95% interval 0.21 to 2.30) |
| Lift over matched organisations | 5.00 (95% interval 0.52 to 47.78) |
| Lead time (signal to tender) | median 256.5 days; middle half 138.2 to 364.8; 75% at least 30 days ahead (n=4) |
| Real tenders in scope | 851; caught 6 (0.7%); missed 845 |
| Of those in Viran's dataset | 16 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 308 | 1.0% (3) | 0.5% (4 of 851) | 0.71 |
| balanced | 540 | 278 | 1.4% (4) | 0.7% (6 of 851) | 0.70 |
| wide | 730 | 238 | 1.7% (4) | 0.9% (8 of 851) | 0.76 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 278 scoreable signals (need 30)
- FAIL **hit rate**: 1.4%, 95% interval 0.6% to 3.6% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.70 (95% interval 0.21 to 2.30) over a baseline of 2.1%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 5.00 (95% interval 0.52 to 47.78) over a baseline of 0.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 256.5 days (need 30)
- FAIL **holds after the cut date**: cut 2024-01-31: before 1.0% (2 of 194), after 2.4% (2 of 84)

## Leakage
- Signals with any linked tender: 9. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-01-31: before 1.0% (2 of 194), after 2.4% (2 of 84). Does not hold.

## Organisations
- 80 organisations in the signals, 80 found as buyers in the corpus (80 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-11-09: Faaborg-Midtfyn Kommune, Solcelleanlæg, Ringe Nord (10851304). [source](https://geoserver.plandata.dk/geoserver/wfs?service=WFS&version=2.0.0&request=GetFeature&typeNames=pdk:theme_pdk_lokalplan_vedtaget&outputFormat=application/json&CQL_FILTER=planid=10851304)  
  **Predicted** If a Danish municipality publishes a local-plan proposal for a technical plant, expect its works or plant tender (CPV 45, 42, 44, 09, 31, 65) naming the same place within 730 days. Window closes 2023-05-03.  
  **Happened** 2022-10-12, 337 days later: Slagelse Kommune, Køb og transport af GTL diesel og marinegasolie. [ted:558588-2022](https://ted.europa.eu/en/notice/-/detail/558588-2022)
- **Saw** 2022-07-19: Kolding Kommune, Pumpe-sluse ved Kolding Å - et område til teknisk anlæg (11156030). [source](https://geoserver.plandata.dk/geoserver/wfs?service=WFS&version=2.0.0&request=GetFeature&typeNames=pdk:theme_pdk_lokalplan_vedtaget&outputFormat=application/json&CQL_FILTER=planid=11156030)  
  **Predicted** If a Danish municipality publishes a local-plan proposal for a technical plant, expect its works or plant tender (CPV 45, 42, 44, 09, 31, 65) naming the same place within 730 days. Window closes 2024-01-10.  
  **Happened** 2023-01-11, 176 days later: Kolding Kommune, By- og Udviklingsforvaltningen, Klimatilpasningsprojekt Kolding Å pumpe og sluse - Snekkepumper (Entreprise B). [ted:18002-2023](https://ted.europa.eu/en/notice/-/detail/18002-2023)
- **Saw** 2024-05-27: Lejre Kommune, for et solcelleanlæg nord for Kirke Hyllinge (11282107). [source](https://geoserver.plandata.dk/geoserver/wfs?service=WFS&version=2.0.0&request=GetFeature&typeNames=pdk:theme_pdk_lokalplan_vedtaget&outputFormat=application/json&CQL_FILTER=planid=11282107)  
  **Predicted** If a Danish municipality publishes a local-plan proposal for a technical plant, expect its works or plant tender (CPV 45, 42, 44, 09, 31, 65) naming the same place within 730 days. Window closes 2025-11-18.  
  **Happened** 2024-06-21, 25 days later: Lejre Kommune, EU-udbud vedr.  Kirke Hyllinge Aktivitetscenter. [ted:368558-2024](https://ted.europa.eu/en/notice/-/detail/368558-2024)
- **Saw** 2025-02-04: Horsens Kommune, Ringvej Syd og klimatilpasning af midtbyen (11426158). [source](https://geoserver.plandata.dk/geoserver/wfs?service=WFS&version=2.0.0&request=GetFeature&typeNames=pdk:theme_pdk_lokalplan_vedtaget&outputFormat=application/json&CQL_FILTER=planid=11426158)  
  **Predicted** If a Danish municipality publishes a local-plan proposal for a technical plant, expect its works or plant tender (CPV 45, 42, 44, 09, 31, 65) naming the same place within 730 days. Window closes 2026-07-29.  
  **Happened** 2026-04-28, 448 days later: Horsens Kommune, Ringvej Syd, etape 2 og 3 - klimaentreprise. [ted:288211-2026](https://ted.europa.eu/en/notice/-/detail/288211-2026)

Signals with no tender (false alarms): 2022-08-31 Syddjurs Kommune (9732240); 2022-12-19 Slagelse Kommune (11194055); 2024-04-12 Middelfart Kommune (11309238).
Tenders with no signal (misses): [ted:824870-2026](https://ted.europa.eu/en/notice/-/detail/824870-2026) 2026-11-27; [ted:821294-2026](https://ted.europa.eu/en/notice/-/detail/821294-2026) 2026-11-26; [ted:813464-2026](https://ted.europa.eu/en/notice/-/detail/813464-2026) 2026-11-23.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
