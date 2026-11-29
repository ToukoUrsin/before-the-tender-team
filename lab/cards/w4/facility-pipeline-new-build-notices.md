# DEAD: TED: a works or design notice for a new hospital, clinic or lab building

**Idea.** A buyer that tenders the construction or design of a new hospital or lab building will tender the equipment for that building next.
**Rule.** If a buyer publishes a works or design notice for a new hospital, clinic or lab building, expect a competition notice from the same buyer for medical, lab or furnishing equipment that mentions the new building within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TED works and design notices whose title names a new hospital, clinic, laboratory or research building, January 2021 to November 2026 (local TED mirror from 2023, lab corpus for 2021 and 2022)

**Verdict: DEAD.** no better than the same organisations on a random day: lift 1.09, interval 0.82 to 1.44, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 692 in the file, 509 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 17%: 88 of 509 (95% interval 14% to 21%) |
| Baseline 1: same organisations, random days away from the signal's own window | 16% (organisation level; after the signal: 18%; n=467) |
| Baseline 2: matched organisations without the signal | 38% (264 control organisations) |
| Same organisations, same length of time just before the signal | 15% |
| Lift over random days | 1.09 (95% interval 0.82 to 1.44) |
| Lift over matched organisations | 0.46 (95% interval 0.37 to 0.57) |
| Lead time (signal to tender) | median 204.5 days; middle half 77.8 to 463.5; 85% at least 30 days ahead (n=88) |
| Real tenders in scope | 925; caught 387 (42%); missed 538 |
| Of those in Viran's dataset | 18 in scope, 10 caught |

## What to tune: how long after the building notice we wait
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 609 | 12% (71) | 20% (187 of 925) | 1.18 |
| balanced | 730 | 509 | 17% (88) | 42% (387 of 925) | 1.09 |
| wide | 1100 | 387 | 21% (83) | 60% (551 of 925) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 509 scoreable signals (need 30)
- PASS **hit rate**: 17%, 95% interval 14% to 21% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.09 (95% interval 0.82 to 1.44) over a baseline of 16%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 0.46 (95% interval 0.37 to 0.57) over a baseline of 38%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 5.6% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 204.5 days (need 30)
- PASS **holds after the cut date**: cut 2023-02-28: before 16% (58 of 356), after 20% (30 of 153)

## Leakage
- Signals with any linked tender: 162. Tender on or before the signal (and none after): 0. Same procedure as the signal: 10. Share not ahead: 5.6%.
- Hits inside 7 days: 2 (2.3%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 692.

## Out of time
- cut 2023-02-28: before 16% (58 of 356), after 20% (30 of 153). Holds.

## Organisations
- 687 organisations in the signals, 687 found as buyers in the corpus (428 exact name, 0 by name inside name, 0 by key words, 259 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-02-05: kbo-Inn-Salzach-Klinikum gGmbH, First new-build works/design notice of this buyer in the TED copy (result, 23 such notices in all): Neubau kbo-Inn-Salzach-Klinikum und RoMed Klinik Wasserburg - 107-5011-01 Geräteaufbereitung und Desinfektion / Nassarbeitstischanlagen BT B+E, BT F (57886-2021). [source](https://ted.europa.eu/en/notice/-/detail/57886-2021)  
  **Predicted** If a buyer publishes a works or design notice for a new hospital, clinic or lab building, expect a competition notice from the same buyer for medical, lab or furnishing equipment that mentions the new building within 730 days. Window closes 2023-02-05.  
  **Happened** 2021-04-23, 77 days later: kbo-Inn-Salzach-Klinikum gGmbH, Neubau kbo-Inn-Salzach-Klinikum und RoMed Klinik Wasserburg – 107-2015-01 lose Möbel Patienten BT B+E. [ted:200657-2021](https://ted.europa.eu/en/notice/-/detail/200657-2021)
- **Saw** 2023-12-08: Bezirkskliniken Mittelfranken, First new-build works/design notice of this buyer in the TED copy (competition, 60 such notices in all): BKA_PSOTreu - Neubau einer Fachklinik für Psychosomatik in Treuchtlingen - Gewerk 3030-002 Sanitär (747300-2023). [source](https://ted.europa.eu/en/notice/-/detail/747300-2023)  
  **Predicted** If a buyer publishes a works or design notice for a new hospital, clinic or lab building, expect a competition notice from the same buyer for medical, lab or furnishing equipment that mentions the new building within 730 days. Window closes 2025-12-07.  
  **Happened** 2025-08-20, 621 days later: Bezirkskliniken Mittelfranken, 415 – BKA_PSOTreu – Neubau einer Fachklinik für psychosomatische Medizin und Psychotherapie in Treuchtlingen, Gewerk 5011 medizintechnische Festeinbauten. [ted:542362-2025](https://ted.europa.eu/en/notice/-/detail/542362-2025)
- **Saw** 2023-12-26: Stadt Wien - Wiener Gesundheitsverbund (vertreten durch Wiener Gesundheitsverbund Projektentwicklungs- und Baumanagement GmbH), First new-build works/design notice of this buyer in the TED copy (competition, 12 such notices in all): Klinik Ottakring (KOR_DNB) - Fördertechnik – Baufeld D, Neubau für Verwaltung und Garage (787471-2023). [source](https://ted.europa.eu/en/notice/-/detail/787471-2023)  
  **Predicted** If a buyer publishes a works or design notice for a new hospital, clinic or lab building, expect a competition notice from the same buyer for medical, lab or furnishing equipment that mentions the new building within 730 days. Window closes 2025-12-25.  
  **Happened** 2024-01-09, 14 days later: Stadt Wien - Wiener Gesundheitsverbund, Rahmenvertrag zur Realisierung von Rohrpostanlagen für Neubauten & Revitalisierungen in der Klinik Favoriten. [ted:13960-2024](https://ted.europa.eu/en/notice/-/detail/13960-2024)
- **Saw** 2024-08-22: kbo-Inn-Salzach Klinikum gemeinnützige GmbH, First new-build works/design notice of this buyer in the TED copy (planning, 2 such notices in all): Neubau kbo-Inn-Salzach-Klinikum - Errichtung Pflegegebäude Bauteile C und D (503208-2024). [source](https://ted.europa.eu/en/notice/-/detail/503208-2024)  
  **Predicted** If a buyer publishes a works or design notice for a new hospital, clinic or lab building, expect a competition notice from the same buyer for medical, lab or furnishing equipment that mentions the new building within 730 days. Window closes 2026-08-22.  
  **Happened** 2025-11-27, 462 days later: kbo-Inn-Salzach Klinikum gGmbH, Neubau kbo-Inn-Salzach-Klinikum - Errichtung Pflegegebäude BT C + D - 107_3-4610 Aufzüge. [ted:787679-2025](https://ted.europa.eu/en/notice/-/detail/787679-2025)
- **Saw** 2024-08-26: Gottfried Wilhelm Leibniz Universität Hannover, First new-build works/design notice of this buyer in the TED copy (competition, 2 such notices in all): Neubau Forschungsbau SPHINQS Leibniz Universität Hannover // Generalplanung (511201-2024). [source](https://ted.europa.eu/en/notice/-/detail/511201-2024)  
  **Predicted** If a buyer publishes a works or design notice for a new hospital, clinic or lab building, expect a competition notice from the same buyer for medical, lab or furnishing equipment that mentions the new building within 730 days. Window closes 2026-08-26.  
  **Happened** 2025-03-18, 204 days later: Gottfried Wilhelm Leibniz Universität Hannover Stiftung Öffentlichen Rechts/ Dezernat 3, Gebäudemanagement Sachgebiet 36 Vergabe- und Vertragswesen, Geb. 1150 und 1146 Neubau Forum Wissenschaftsreflexion - VE330 Tischlerarbeiten - Teeküchen. [ted:175158-2025](https://ted.europa.eu/en/notice/-/detail/175158-2025)

Signals with no tender (false alarms): 2021-01-04 Administração Regional de Saúde do Alentejo, I. P. (163-2021); 2021-07-27 Azienda USL della Romagna (380572-2021); 2022-11-15 Samodzielny Publiczny Szpital Kliniczny im. Prof. A. Grucy CMKP (632666-2022).
Tenders with no signal (misses): [ted:817636-2026](https://ted.europa.eu/en/notice/-/detail/817636-2026) 2026-11-25; [ted:818248-2026](https://ted.europa.eu/en/notice/-/detail/818248-2026) 2026-11-25; [ted:801847-2026](https://ted.europa.eu/en/notice/-/detail/801847-2026) 2026-11-18.

## Earlier claim
- {"where": "lab/cards/facility-pipeline-new-build-notices.md (2023-2026 only)", "n_signals": 239, "hit_rate": 0.2385, "median_lead_days": 235.0, "baseline": 0.1527, "verdict": "PARTIAL", "text": "57 of 239 (24%), random days 15%, lift 1.71 (1.16 to 2.52), matched organisations lift 0.63"}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
