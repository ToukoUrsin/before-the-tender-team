# PARTIAL: Germany (NRW): hospitals named in the Landtag list of approved KHZG grants

**Idea.** The state parliament printed every hospital operator with an approved Krankenhauszukunftsfonds grant; each must contract the funded digital services before the 31 Dec 2024 deduction deadline, so a KHZG tender follows.
**Rule.** If a hospital operator is named in the NRW list of approved KHZG grants (public 4 Apr 2023), expect its call for a KHZG digital service on TED within 637 days, i.e. before the 31 Dec 2024 commissioning deadline.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Landtag Nordrhein-Westfalen, Drucksache 18/3846 (answer of the state government, annex: Übersicht der bewilligten Fördermittel im Rahmen des Krankenhauszukunftsfonds nach § 14a KHG)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.43 (95% interval 0.87 to 2.35) over a baseline of 17%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 0.29 (95% interval 0.21 to 0.39) over a baseline of 82%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2023-04-04: before 23% (31 of 133), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 242 in the file, 133 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 23%: 31 of 133 (95% interval 17% to 31%) |
| Baseline 1: same organisations, random days away from the signal's own window | 17% (organisation level; after the signal: 24%; n=126) |
| Baseline 2: matched organisations without the signal | 82% (65 control organisations) |
| Same organisations, same length of time just before the signal | 21% |
| Lift over random days | 1.43 (95% interval 0.87 to 2.35) |
| Lift over matched organisations | 0.29 (95% interval 0.21 to 0.39) |
| Lead time (signal to tender) | median 169.0 days; middle half 67.5 to 382.0; 94% at least 30 days ahead (n=31) |
| Real tenders in scope | 113; caught 92 (81%); missed 21 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait after the list (365 = one year, 637 = to the deadline, 1002 = to the end of 2025)
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 133 | 17% (23) | 34% (38 of 113) | 2.07 |
| balanced | 637 | 133 | 23% (31) | 81% (92 of 113) | 1.43 |
| wide | 1002 | 133 | 25% (33) | 100% (113 of 113) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 133 scoreable signals (need 30)
- PASS **hit rate**: 23%, 95% interval 17% to 31% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.43 (95% interval 0.87 to 2.35) over a baseline of 17%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 0.29 (95% interval 0.21 to 0.39) over a baseline of 82%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 169.0 days (need 30)
- FAIL **holds after the cut date**: cut 2023-04-04: before 23% (31 of 133), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 33. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-04-04: before 23% (31 of 133), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 242 organisations in the signals, 133 found as buyers in the corpus (59 exact name, 15 by name inside name, 20 by key words, 39 by national id); 109 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-04-04: Karl-Hansen-Klinik GmbH, 5 KHZG grant(s), EUR 1,810,645 approved (Landtag NRW Drucksache 18/3846, Übersicht der bewilligten Fördermittel § 14a KHG). [source](https://www.landtag.nrw.de/portal/WWW/dokumentenarchiv/Dokument/MMD18-3846.pdf)  
  **Predicted** If a hospital operator is named in the NRW list of approved KHZG grants (public 4 Apr 2023), expect its call for a KHZG digital service on TED within 637 days, i.e. before the 31 Dec 2024 commissioning deadline. Window closes 2024-12-31.  
  **Happened** 2023-09-20, 169 days later: Karl-Hansen-Klinik gGmbH, PDMS. [ted:566982-2023](https://ted.europa.eu/en/notice/-/detail/566982-2023)
- **Saw** 2023-04-04: Stiftung Mathias-Spital Rheine, 5 KHZG grant(s), EUR 8,433,996 approved (Landtag NRW Drucksache 18/3846, Übersicht der bewilligten Fördermittel § 14a KHG). [source](https://www.landtag.nrw.de/portal/WWW/dokumentenarchiv/Dokument/MMD18-3846.pdf)  
  **Predicted** If a hospital operator is named in the NRW list of approved KHZG grants (public 4 Apr 2023), expect its call for a KHZG digital service on TED within 637 days, i.e. before the 31 Dec 2024 commissioning deadline. Window closes 2024-12-31.  
  **Happened** 2023-05-26, 52 days later: Stiftung Mathias-Spital Rheine, Generalplanung für die Umstrukturierung/den Umbau der Station J1 im Mathias-Spital Rheine. [ted:316926-2023](https://ted.europa.eu/en/notice/-/detail/316926-2023)
- **Saw** 2023-04-04: Kliniken der Stadt Köln gGmbH, 4 KHZG grant(s), EUR 11,997,761 approved (Landtag NRW Drucksache 18/3846, Übersicht der bewilligten Fördermittel § 14a KHG). [source](https://www.landtag.nrw.de/portal/WWW/dokumentenarchiv/Dokument/MMD18-3846.pdf)  
  **Predicted** If a hospital operator is named in the NRW list of approved KHZG grants (public 4 Apr 2023), expect its call for a KHZG digital service on TED within 637 days, i.e. before the 31 Dec 2024 commissioning deadline. Window closes 2024-12-31.  
  **Happened** 2024-04-02, 364 days later: Kliniken der Stadt Köln gGmbH, Digitales Pflege- und Behandlungsdokumentationssystem für die Kliniken der Stadt Köln gGmbH. [ted:191695-2024](https://ted.europa.eu/en/notice/-/detail/191695-2024)
- **Saw** 2023-04-04: Universitätsklinikum Düsseldorf AöR, 4 KHZG grant(s), EUR 14,875,037 approved (Landtag NRW Drucksache 18/3846, Übersicht der bewilligten Fördermittel § 14a KHG). [source](https://www.landtag.nrw.de/portal/WWW/dokumentenarchiv/Dokument/MMD18-3846.pdf)  
  **Predicted** If a hospital operator is named in the NRW list of approved KHZG grants (public 4 Apr 2023), expect its call for a KHZG digital service on TED within 637 days, i.e. before the 31 Dec 2024 commissioning deadline. Window closes 2024-12-31.  
  **Happened** 2023-05-22, 48 days later: Universitätsklinikum Düsseldorf, Unit Dose System. [ted:302414-2023](https://ted.europa.eu/en/notice/-/detail/302414-2023)
- **Saw** 2023-04-04: Klinikum Lippe GmbH, 5 KHZG grant(s), EUR 9,817,043 approved (Landtag NRW Drucksache 18/3846, Übersicht der bewilligten Fördermittel § 14a KHG). [source](https://www.landtag.nrw.de/portal/WWW/dokumentenarchiv/Dokument/MMD18-3846.pdf)  
  **Predicted** If a hospital operator is named in the NRW list of approved KHZG grants (public 4 Apr 2023), expect its call for a KHZG digital service on TED within 637 days, i.e. before the 31 Dec 2024 commissioning deadline. Window closes 2024-12-31.  
  **Happened** 2024-07-24, 477 days later: Klinikum Lippe GmbH, Patientenportal. [ted:444841-2024](https://ted.europa.eu/en/notice/-/detail/444841-2024)

Signals with no tender (false alarms): 2023-04-04 AGAPLESION Allgemeines Krankenhaus Hagen gGmbH; 2023-04-04 Kath. Kliniken Emscher-Lippe GmbH - KKEL -; 2023-04-04 Schön Klinik SE Co. KG.
Tenders with no signal (misses): [ted:735160-2025](https://ted.europa.eu/en/notice/-/detail/735160-2025) 2025-11-06; [ted:634907-2025](https://ted.europa.eu/en/notice/-/detail/634907-2025) 2025-09-29; [ted:599678-2025](https://ted.europa.eu/en/notice/-/detail/599678-2025) 2025-09-15.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
