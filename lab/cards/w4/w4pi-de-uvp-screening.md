# DEAD: Germany: negative EIA screening published for a project of a public developer, then its works tender for the same named scheme

**Idea.** When an authority publishes that a public developer's project needs no environmental impact assessment (negative screening), the project is close to its permit, and the works tender for the same named scheme follows.
**Rule.** If a negative EIA screening (Negative Vorprüfung) for a project of a German public developer is published on the states' EIA portal, expect its call for tenders for works (CPV 45) naming the same scheme on TED within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** UVP-Portal der Länder (uvp-verbund.de), joint EIA portal of the 16 German states

**Verdict: DEAD.** almost never followed by a tender: 2.7% of 1392, interval tops out at 3.6%

| | |
|---|---|
| Signals | 2270 in the file, 1392 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 2.7%: 37 of 1392 (95% interval 1.9% to 3.6%) |
| Baseline 1: same organisations, random days away from the signal's own window | 1.7% (organisation level; after the signal: 2.6%; n=1153) |
| Baseline 2: matched organisations without the signal | 0.1% (880 control organisations) |
| Same organisations, same length of time just before the signal | 1.4% |
| Lift over random days | 1.51 (95% interval 0.87 to 2.64) |
| Lift over matched organisations | 28.85 (95% interval 5.03 to 165.50) |
| Lead time (signal to tender) | median 221.0 days; middle half 181.0 to 407.0; 97% at least 30 days ahead (n=37) |
| Real tenders in scope | 48960; caught 135 (0.3%); missed 48825 |
| Of those in Viran's dataset | 36 in scope, 0 caught |

## What to tune: how long we wait for the works tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 1824 | 1.8% (32) | 0.2% (89 of 48960) | 1.62 |
| balanced | 730 | 1392 | 2.7% (37) | 0.3% (135 of 48960) | 1.51 |
| wide | 1095 | 1051 | 3.1% (33) | 0.4% (175 of 48960) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1392 scoreable signals (need 30)
- FAIL **hit rate**: 2.7%, 95% interval 1.9% to 3.6% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.51 (95% interval 0.87 to 2.64) over a baseline of 1.7%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 28.85 (95% interval 5.03 to 165.50) over a baseline of 0.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 221.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-09-11: before 2.3% (22 of 975), after 3.6% (15 of 417)

## Leakage
- Signals with any linked tender: 60. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-09-11: before 2.3% (22 of 975), after 3.6% (15 of 417). Holds.

## Organisations
- 997 organisations in the signals, 997 found as buyers in the corpus (993 exact name, 4 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-08-02: Deutsches Zentrum für Luft- und Raumfahrt e. V., Bekanntmachung gemäß § 5 Abs. 2 des Gesetzes über die Umweltverträglichkeitsprüfung; Nichterforderlichkeit einer Umweltverträglichkeitsprüfung für den Forschungswindpark in Krummendeich (291C2FF4-D56D-4825-911F-A404A74D9685). [source](https://www.uvp-verbund.de/trefferanzeige?docuuid=291C2FF4-D56D-4825-911F-A404A74D9685)  
  **Predicted** If a negative EIA screening (Negative Vorprüfung) for a project of a German public developer is published on the states' EIA portal, expect its call for tenders for works (CPV 45) naming the same scheme on TED within 730 days. Window closes 2023-08-02.  
  **Happened** 2022-03-11, 221 days later: Deutsches Zentrum für Luft- und Raumfahrt e.V. - Baumanagement, DLR Braunschweig: Forschungswindpark Krummendeich, 30 119 54, Leitwarte (22-017_STD). [ted:126314-2022](https://ted.europa.eu/en/notice/-/detail/126314-2022)
- **Saw** 2023-02-06: Leipziger Verkehrsbetriebe (LVB) GmbH, Bereich Einkauf und Logistik, Waldstraße zwischen Leutzscher Allee und Primavesistraße (E0CBC76A-DB06-44B8-9B94-78324E8B99BD). [source](https://www.uvp-verbund.de/trefferanzeige?docuuid=e0cbc76a-db06-44b8-9b94-78324e8b99bd)  
  **Predicted** If a negative EIA screening (Negative Vorprüfung) for a project of a German public developer is published on the states' EIA portal, expect its call for tenders for works (CPV 45) naming the same scheme on TED within 730 days. Window closes 2025-02-05.  
  **Happened** 2023-04-18, 71 days later: Leipziger Verkehrsbetriebe (LVB) GmbH Bereich Einkauf und Logistik, Waldstraße zwischen Leutzscher Allee und Primavesistraße, VE 01. [ted:228144-2023](https://ted.europa.eu/en/notice/-/detail/228144-2023)
- **Saw** 2023-09-25: Landesbetrieb Straßenbau und Verkehr Schleswig-Holstein, Neubau der Straßenmeisterei in Grande (5BEC214F-C080-4A86-90A8-09ED40790346). [source](https://www.uvp-verbund.de/trefferanzeige?docuuid=5bec214f-c080-4a86-90a8-09ed40790346)  
  **Predicted** If a negative EIA screening (Negative Vorprüfung) for a project of a German public developer is published on the states' EIA portal, expect its call for tenders for works (CPV 45) naming the same scheme on TED within 730 days. Window closes 2025-09-24.  
  **Happened** 2025-03-17, 539 days later: Landesbetrieb Straßenbau und Verkehr Schleswig-Holstein - Standort Rendsburg, SM414 Neubau Straßenmeisterei Grande_22-1499 – „1. BA Erschließung / Außenanlagen“. [ted:169589-2025](https://ted.europa.eu/en/notice/-/detail/169589-2025)
- **Saw** 2024-11-08: ENNI Energie & Umwelt Niederrhein GmbH, Bekanntmachung gem. § 5 Abs. 2 UVPG für ein Vorhaben der ENNI Energie & Umwelt Niederrhein GmbH -Windpark Neukirchen-Vluyn WEA 1- (02E5E74A-1633-4668-83AF-C2CD18933CEA). [source](https://www.uvp-verbund.de/trefferanzeige?docuuid=02e5e74a-1633-4668-83af-c2cd18933cea)  
  **Predicted** If a negative EIA screening (Negative Vorprüfung) for a project of a German public developer is published on the states' EIA portal, expect its call for tenders for works (CPV 45) naming the same scheme on TED within 730 days. Window closes 2026-11-08.  
  **Happened** 2025-05-08, 181 days later: ENNI Energie & Umwelt Niederrhein GmbH, Großbatteriespeicher (BESS) - Projekt UA Neukirchen. [ted:294771-2025](https://ted.europa.eu/en/notice/-/detail/294771-2025)
- **Saw** 2024-11-11: Landesamt für Straßenbau und Verkehr, Niederlassung Meißen, 1. Planänderung Nebenbestimmung 2.3.6 - S 177 OU Wünschendorf/Eschdorf (F43538E7-9905-485A-826A-A7CD3895ADBC). [source](https://www.uvp-verbund.de/trefferanzeige?docuuid=f43538e7-9905-485a-826a-a7cd3895adbc)  
  **Predicted** If a negative EIA screening (Negative Vorprüfung) for a project of a German public developer is published on the states' EIA portal, expect its call for tenders for works (CPV 45) naming the same scheme on TED within 730 days. Window closes 2026-11-11.  
  **Happened** 2025-12-23, 407 days later: Landesamt für Straßenbau und Verkehr, Niederlassung Meißen, S 177 OU Wünschendorf/ Eschdorf; Los 7.3 Gewässerrenaturierung und WW Rosinendörfchen. [ted:859713-2025](https://ted.europa.eu/en/notice/-/detail/859713-2025)

Signals with no tender (false alarms): 2021-01-04 Gemeinde Gilching (461D7DA4-3BDC-4811-92EF-ECD119AD3784); 2022-04-07 Wismut GmbH (1DDE370F-A820-4FA0-AE30-94D85AC87C42); 2023-07-19 Stadtwerke Andernach GmbH (04B3CC8A-C83D-4591-BE0A-0DCD036ACB02).
Tenders with no signal (misses): [ted:824709-2026](https://ted.europa.eu/en/notice/-/detail/824709-2026) 2026-11-27; [ted:824733-2026](https://ted.europa.eu/en/notice/-/detail/824733-2026) 2026-11-27; [ted:824750-2026](https://ted.europa.eu/en/notice/-/detail/824750-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
