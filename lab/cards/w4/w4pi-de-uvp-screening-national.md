# PARTIAL: Germany: negative EIA screening published for a project of a public developer, then its works tender for the same named scheme (TED plus national notices)

**Idea.** When an authority publishes that a public developer's project needs no environmental impact assessment (negative screening), the project is close to its permit, and the works tender for the same named scheme follows.
**Rule.** If a negative EIA screening (Negative Vorprüfung) for a project of a German public developer is published on the states' EIA portal, expect its call for tenders for works (CPV 45) naming the same scheme on TED or the national notice service within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** UVP-Portal der Länder (uvp-verbund.de), joint EIA portal of the 16 German states

**Verdict: PARTIAL.** fails: hit rate (6.1%, 95% interval 4.5% to 8.2% (lower end must reach 10%)); fails: beats the same organisations on random days (no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window))

| | |
|---|---|
| Signals | 2270 in the file, 673 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 6.1%: 41 of 673 (95% interval 4.5% to 8.2%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | 0.0% (1105 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | 59.29 (95% interval 5.60 to 627.83) |
| Lead time (signal to tender) | median 203.0 days; middle half 128.0 to 278.0; 95% at least 30 days ahead (n=41) |
| Real tenders in scope | 115012; caught 254 (0.2%); missed 114758 |
| Of those in Viran's dataset | 36 in scope, 0 caught |

## What to tune: how long we wait for the works tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 1105 | 4.2% (46) | 0.1% (153 of 115012) | 1.41 |
| balanced | 730 | 673 | 6.1% (41) | 0.2% (254 of 115012) | n/a |
| wide | 1095 | 332 | 8.4% (28) | 0.3% (350 of 115012) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 673 scoreable signals (need 30)
- FAIL **hit rate**: 6.1%, 95% interval 4.5% to 8.2% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **beats matched organisations without the signal**: lift 59.29 (95% interval 5.60 to 627.83) over a baseline of 0.0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 203.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-04-30: before 5.5% (26 of 471), after 7.4% (15 of 202)

## Leakage
- Signals with any linked tender: 128. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-04-30: before 5.5% (26 of 471), after 7.4% (15 of 202). Holds.

## Organisations
- 997 organisations in the signals, 997 found as buyers in the corpus (994 exact name, 3 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-03-02: Niedersächsische Landesbehörde für Straßenbau und Verkehr - Geschäftsbereich Nienburg, Ersatzneubau der Schloßbrücke Ritterhude im Verlauf der Landesstraße L 151 (EF668317-2659-44C0-9D53-93B2AE583077). [source](https://www.uvp-verbund.de/trefferanzeige?docuuid=ef668317-2659-44c0-9d53-93b2ae583077)  
  **Predicted** If a negative EIA screening (Negative Vorprüfung) for a project of a German public developer is published on the states' EIA portal, expect its call for tenders for works (CPV 45) naming the same scheme on TED or the national notice service within 730 days. Window closes 2025-03-01.  
  **Happened** 2023-12-05, 278 days later: Niedersächsische Landesbehörde für Straßenbau und Verkehr - Geschäftsbereich Stade, ENB Schlossbrücke Ritterhude, Brücke über die Hamme im Zuge der L151. [ted:738102-2023](https://ted.europa.eu/en/notice/-/detail/738102-2023)
- **Saw** 2023-08-16: Emschergenossenschaft, Erweiterung der Kläranlage Dortmund-Deusen (Emschergenossenschaft) um ein zusätzliches Vorklärbecken sowie die Erneuerung der Feinrechenanlage und der Niederspannungsverteilung Mechanik (38921576-041E-4D8C-8514-DDF403200C39). [source](https://www.uvp-verbund.de/trefferanzeige?docuuid=38921576-041e-4d8c-8514-ddf403200c39)  
  **Predicted** If a negative EIA screening (Negative Vorprüfung) for a project of a German public developer is published on the states' EIA portal, expect its call for tenders for works (CPV 45) naming the same scheme on TED or the national notice service within 730 days. Window closes 2025-08-15.  
  **Happened** 2023-12-22, 128 days later: Emschergenossenschaft, Optimierung der Biologie - Maschinentechnik und HKL Technik. [ted:783673-2023](https://ted.europa.eu/en/notice/-/detail/783673-2023)
- **Saw** 2023-09-25: Landesbetrieb Straßenbau und Verkehr Schleswig-Holstein, B 209 Ortsumgehung Schwarzenbek Streckenabschnitt II - 1. Planfeststellungsänderung - Kreisverkehrsplatz an der K 17 (73AA69FC-0C52-4C46-9EF2-2B681C61B67B). [source](https://www.uvp-verbund.de/trefferanzeige?docuuid=73aa69fc-0c52-4c46-9ef2-2b681c61b67b)  
  **Predicted** If a negative EIA screening (Negative Vorprüfung) for a project of a German public developer is published on the states' EIA portal, expect its call for tenders for works (CPV 45) naming the same scheme on TED or the national notice service within 730 days. Window closes 2025-09-24.  
  **Happened** 2023-12-18, 84 days later: Landesbetrieb Straßenbau und Verkehr Schleswig-Holstein - Standort Lübeck, B209, Nord-Ost-Umgehung Schwarzenbek, Los 7, Externe Ausgleichsmaßnahmen. [ted:765877-2023](https://ted.europa.eu/en/notice/-/detail/765877-2023)
- **Saw** 2023-09-25: Landesbetrieb Straßenbau und Verkehr Schleswig-Holstein, Neubau der Straßenmeisterei in Grande (5BEC214F-C080-4A86-90A8-09ED40790346). [source](https://www.uvp-verbund.de/trefferanzeige?docuuid=5bec214f-c080-4a86-90a8-09ed40790346)  
  **Predicted** If a negative EIA screening (Negative Vorprüfung) for a project of a German public developer is published on the states' EIA portal, expect its call for tenders for works (CPV 45) naming the same scheme on TED or the national notice service within 730 days. Window closes 2025-09-24.  
  **Happened** 2025-03-17, 539 days later: Landesbetrieb Straßenbau und Verkehr Schleswig-Holstein - Standort Rendsburg, SM414 Neubau Straßenmeisterei Grande_22-1499 – „1. BA Erschließung / Außenanlagen“. [ted:169589-2025](https://ted.europa.eu/en/notice/-/detail/169589-2025)
- **Saw** 2023-10-09: Niedersächsische Landesbehörde für Straßenbau und Verkehr - Geschäftsbereich Nienburg, Unwesentliche Änderungen zum Planfeststellungsbeschluss für den Neubau der Ortsumgehung Wunstorf im Zuge der Bundesstraße 441 (AC06D22F-5294-4C52-B3F9-F41E68A3D6F8). [source](https://www.uvp-verbund.de/trefferanzeige?docuuid=ac06d22f-5294-4c52-b3f9-f41e68a3d6f8)  
  **Predicted** If a negative EIA screening (Negative Vorprüfung) for a project of a German public developer is published on the states' EIA portal, expect its call for tenders for works (CPV 45) naming the same scheme on TED or the national notice service within 730 days. Window closes 2025-10-08.  
  **Happened** 2024-04-29, 203 days later: Niedersächsische Landesbehörde für Straßenbau und Verkehr - Geschäftsbereich Nienburg, B441 OU Wunstorf Neubau Fledermausbrücke. [ted:253876-2024](https://ted.europa.eu/en/notice/-/detail/253876-2024)

Signals with no tender (false alarms): 2022-12-13 Landesbetrieb Mobilität Trier (0B2BB560-7A7C-4C79-8C94-8E34517A928E); 2023-08-04 Landkreis Grafschaft Bentheim (B886DFC0-86A8-4517-AFEA-C665FD4B99C6); 2024-03-26 Landesbetrieb Mobilität Trier (41E9D557-15B2-47C6-854A-1C77F4935AC0).
Tenders with no signal (misses): [ted:824709-2026](https://ted.europa.eu/en/notice/-/detail/824709-2026) 2026-11-27; [ted:824733-2026](https://ted.europa.eu/en/notice/-/detail/824733-2026) 2026-11-27; [ted:824750-2026](https://ted.europa.eu/en/notice/-/detail/824750-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-12-13 to 2026-11-27; plus lab/corpus_extra/w4pi-de-oev-works.jsonl (256040 tenders). Thresholds: lab/bench.py, top of file.
