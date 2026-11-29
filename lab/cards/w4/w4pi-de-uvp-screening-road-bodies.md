# PARTIAL: Germany: negative EIA screening published for a road project of a state road body, then its works tender for the same road and place

**Idea.** Variant of the screening signal restricted to state road bodies and the federal motorway company.
**Rule.** If a negative EIA screening for a road project of a German state road body is published on the states' EIA portal, expect its call for tenders for works (CPV 45) naming the same road and place on TED within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** UVP-Portal der Länder (uvp-verbund.de), joint EIA portal of the 16 German states

**Verdict: PARTIAL.** fails: hit rate (8.8%, 95% interval 5.7% to 13% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 1.43 (95% interval 0.71 to 2.89) over a baseline of 6.3%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 316 in the file, 216 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 8.8%: 19 of 216 (95% interval 5.7% to 13%) |
| Baseline 1: same organisations, random days away from the signal's own window | 6.3% (organisation level; after the signal: 9.2%; n=185) |
| Baseline 2: matched organisations without the signal | 0.3% (105 control organisations) |
| Same organisations, same length of time just before the signal | 6.6% |
| Lift over random days | 1.43 (95% interval 0.71 to 2.89) |
| Lift over matched organisations | 17.73 (95% interval 2.62 to 119.90) |
| Lead time (signal to tender) | median 309.0 days; middle half 206.0 to 495.5; 100% at least 30 days ahead (n=19) |
| Real tenders in scope | 6914; caught 29 (0.4%); missed 6885 |
| Of those in Viran's dataset | 12 in scope, 0 caught |

## What to tune: how long we wait for the works tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 262 | 4.2% (11) | 0.1% (10 of 6914) | 0.95 |
| balanced | 730 | 216 | 8.8% (19) | 0.4% (29 of 6914) | 1.43 |
| wide | 1095 | 167 | 11% (18) | 0.9% (65 of 6914) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 216 scoreable signals (need 30)
- FAIL **hit rate**: 8.8%, 95% interval 5.7% to 13% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.43 (95% interval 0.71 to 2.89) over a baseline of 6.3%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 17.73 (95% interval 2.62 to 119.90) over a baseline of 0.3%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 309.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-07-25: before 6.6% (10 of 151), after 14% (9 of 65)

## Leakage
- Signals with any linked tender: 25. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-07-25: before 6.6% (10 of 151), after 14% (9 of 65). Holds.

## Organisations
- 31 organisations in the signals, 31 found as buyers in the corpus (31 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-06-29: Niedersächsische Landesbehörde für Straßenbau und Verkehr - Geschäftsbereich Nienburg, Ersatzneubau der Leinebrücke Schwarmstedt im Zuge der B 214; Planänderung (895D41F5-E517-418F-9F13-91F296497109). [source](https://www.uvp-verbund.de/trefferanzeige?docuuid=895D41F5-E517-418F-9F13-91F296497109)  
  **Predicted** If a negative EIA screening for a road project of a German state road body is published on the states' EIA portal, expect its call for tenders for works (CPV 45) naming the same road and place on TED within 730 days. Window closes 2023-06-29.  
  **Happened** 2022-05-04, 309 days later: Niedersächsische Landesbehörde für Straßenbau und Verkehr - Geschäftsbereich Verden, B 214 Leinebrücke Bauzeitliche Umfahrung. [ted:234779-2022](https://ted.europa.eu/en/notice/-/detail/234779-2022)
- **Saw** 2023-09-25: Landesbetrieb Straßenbau und Verkehr Schleswig-Holstein, B 209 Ortsumgehung Schwarzenbek Streckenabschnitt II - 1. Planfeststellungsänderung - Kreisverkehrsplatz an der K 17 (73AA69FC-0C52-4C46-9EF2-2B681C61B67B). [source](https://www.uvp-verbund.de/trefferanzeige?docuuid=73aa69fc-0c52-4c46-9ef2-2b681c61b67b)  
  **Predicted** If a negative EIA screening for a road project of a German state road body is published on the states' EIA portal, expect its call for tenders for works (CPV 45) naming the same road and place on TED within 730 days. Window closes 2025-09-24.  
  **Happened** 2023-12-18, 84 days later: Landesbetrieb Straßenbau und Verkehr Schleswig-Holstein - Standort Lübeck, B209, Nord-Ost-Umgehung Schwarzenbek, Los 7, Externe Ausgleichsmaßnahmen. [ted:765877-2023](https://ted.europa.eu/en/notice/-/detail/765877-2023)
- **Saw** 2023-09-25: Landesbetrieb Straßenbau und Verkehr Schleswig-Holstein, Neubau der Straßenmeisterei in Grande (5BEC214F-C080-4A86-90A8-09ED40790346). [source](https://www.uvp-verbund.de/trefferanzeige?docuuid=5bec214f-c080-4a86-90a8-09ed40790346)  
  **Predicted** If a negative EIA screening for a road project of a German state road body is published on the states' EIA portal, expect its call for tenders for works (CPV 45) naming the same road and place on TED within 730 days. Window closes 2025-09-24.  
  **Happened** 2025-03-17, 539 days later: Landesbetrieb Straßenbau und Verkehr Schleswig-Holstein - Standort Rendsburg, SM414 Neubau Straßenmeisterei Grande_22-1499 – „1. BA Erschließung / Außenanlagen“. [ted:169589-2025](https://ted.europa.eu/en/notice/-/detail/169589-2025)
- **Saw** 2023-10-09: Niedersächsische Landesbehörde für Straßenbau und Verkehr - Geschäftsbereich Nienburg, Unwesentliche Änderungen zum Planfeststellungsbeschluss für den Neubau der Ortsumgehung Wunstorf im Zuge der Bundesstraße 441 (AC06D22F-5294-4C52-B3F9-F41E68A3D6F8). [source](https://www.uvp-verbund.de/trefferanzeige?docuuid=ac06d22f-5294-4c52-b3f9-f41e68a3d6f8)  
  **Predicted** If a negative EIA screening for a road project of a German state road body is published on the states' EIA portal, expect its call for tenders for works (CPV 45) naming the same road and place on TED within 730 days. Window closes 2025-10-08.  
  **Happened** 2024-04-29, 203 days later: Niedersächsische Landesbehörde für Straßenbau und Verkehr - Geschäftsbereich Nienburg, B441 OU Wunstorf Neubau Fledermausbrücke. [ted:253876-2024](https://ted.europa.eu/en/notice/-/detail/253876-2024)
- **Saw** 2024-08-16: Landesamt für Straßenbau und Verkehr, Niederlassung Meißen, 2. Planänderung zur Ersatzmaßnahme 1.3 – S 177 OU Wünschendorf/Eschdorf (B8BE3A12-0103-4701-A9F1-8F336E719F40). [source](https://www.uvp-verbund.de/trefferanzeige?docuuid=b8be3a12-0103-4701-a9f1-8f336e719f40)  
  **Predicted** If a negative EIA screening for a road project of a German state road body is published on the states' EIA portal, expect its call for tenders for works (CPV 45) naming the same road and place on TED within 730 days. Window closes 2026-08-16.  
  **Happened** 2025-12-23, 494 days later: Landesamt für Straßenbau und Verkehr, Niederlassung Meißen, S 177 OU Wünschendorf/ Eschdorf; Los 7.3 Gewässerrenaturierung und WW Rosinendörfchen. [ted:859713-2025](https://ted.europa.eu/en/notice/-/detail/859713-2025)

Signals with no tender (false alarms): 2021-01-11 Landesamt für Straßenbau und Verkehr, Niederlassung Meißen (9E7D029C-53A2-4B91-B58C-5279B47AA441); 2022-01-28 Landesbetrieb Mobilität Trier (89E875EA-BEF1-41B5-9054-B2699F9C3249); 2023-05-16 Landesbetrieb Mobilität Trier (BC2DADD5-ABDF-467E-B03B-88E4664A57BF).
Tenders with no signal (misses): [ted:824709-2026](https://ted.europa.eu/en/notice/-/detail/824709-2026) 2026-11-27; [ted:824733-2026](https://ted.europa.eu/en/notice/-/detail/824733-2026) 2026-11-27; [ted:824750-2026](https://ted.europa.eu/en/notice/-/detail/824750-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
