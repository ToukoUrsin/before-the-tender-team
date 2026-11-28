# PARTIAL: TED: a works or design notice for a new hospital, clinic or lab building

**Idea.** A buyer that tenders the construction or design of a new hospital or lab building will tender the equipment for that building next.
**Rule.** If a buyer publishes a works or design notice for a new hospital, clinic or lab building, expect a competition notice from the same buyer for medical, lab or furnishing equipment that mentions the new building within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Local TED mirror: works and design notices whose title names a new hospital, clinic, laboratory or research building

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.71 (95% interval 1.16 to 2.52) over a baseline of 15%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 0.63 (95% interval 0.48 to 0.83) over a baseline of 38%; need 1.5 with the lower end above 1.2); fails: signal really ahead of the tender (11% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%))

| | |
|---|---|
| Signals | 437 in the file, 239 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 24%: 57 of 239 (95% interval 19% to 30%) |
| Baseline 1: same organisations, random days away from the signal's own window | 15% (organisation level; after the signal: 26%; n=213) |
| Baseline 2: matched organisations without the signal | 38% (254 control organisations) |
| Same organisations, same length of time just before the signal | 17% |
| Lift over random days | 1.71 (95% interval 1.16 to 2.52) |
| Lift over matched organisations | 0.63 (95% interval 0.48 to 0.83) |
| Lead time (signal to tender) | median 235.0 days; middle half 63.0 to 466.0; 84% at least 30 days ahead (n=57) |
| Real tenders in scope | 607; caught 303 (50%); missed 304 |
| Of those in Viran's dataset | 16 in scope, 9 caught |

## What to tune: how long after the building notice we wait
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 347 | 15% (51) | 28% (168 of 607) | 1.48 |
| balanced | 730 | 239 | 24% (57) | 50% (303 of 607) | 1.71 |
| wide | 1100 | 81 | 25% (20) | 64% (386 of 607) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 239 scoreable signals (need 30)
- PASS **hit rate**: 24%, 95% interval 19% to 30% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.71 (95% interval 1.16 to 2.52) over a baseline of 15%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 0.63 (95% interval 0.48 to 0.83) over a baseline of 38%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- FAIL **signal really ahead of the tender**: 11% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 235.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-05-10: before 23% (38 of 167), after 26% (19 of 72)

## Leakage
- Signals with any linked tender: 94. Tender on or before the signal (and none after): 0. Same procedure as the signal: 11. Share not ahead: 11%.
- Hits inside 7 days: 1 (1.8%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 437.

## Out of time
- cut 2024-05-10: before 23% (38 of 167), after 26% (19 of 72). Holds.

## Organisations
- 434 organisations in the signals, 434 found as buyers in the corpus (173 exact name, 0 by name inside name, 0 by key words, 261 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-04-14: Klinikum Nürnberg, First new-build works/design notice of this buyer in the TED copy (result, 164 such notices in all): Generalplaner f. d. Neubau eines Notfallzentrums inkl. Hubschrauberlandeplatz -Klinikum Nürnberg Süd (220881-2023). [source](https://ted.europa.eu/en/notice/-/detail/220881-2023)  
  **Predicted** If a buyer publishes a works or design notice for a new hospital, clinic or lab building, expect a competition notice from the same buyer for medical, lab or furnishing equipment that mentions the new building within 730 days. Window closes 2025-04-13.  
  **Happened** 2023-12-05, 235 days later: Klinikum Nürnberg, Neubau Kinderklinikum (EKiZ) und Wirtschaftshof - Klinikum Nürnberg Süd - Personen- und Bettenaufzüg. [ted:737282-2023](https://ted.europa.eu/en/notice/-/detail/737282-2023)
- **Saw** 2023-09-18: Stadt Wien – Wiener Gesundheitsverbund, First new-build works/design notice of this buyer in the TED copy (competition, 6 such notices in all): Neubau Klinik Ottakring Gesamtentwicklung (559492-2023). [source](https://ted.europa.eu/en/notice/-/detail/559492-2023)  
  **Predicted** If a buyer publishes a works or design notice for a new hospital, clinic or lab building, expect a competition notice from the same buyer for medical, lab or furnishing equipment that mentions the new building within 730 days. Window closes 2025-09-17.  
  **Happened** 2023-11-20, 63 days later: Stadt Wien - Wiener Gesundheitsverbund, Rahmenvertrag zur Lieferung von ISO-Modulsysteme für Neubauten & Revitalisierungen in der Klinik Favoriten. [ted:704659-2023](https://ted.europa.eu/en/notice/-/detail/704659-2023)
- **Saw** 2023-11-13: Vorarlberger Krankenhaus-Betriebsgesellschaft mit beschränkter Haftung, First new-build works/design notice of this buyer in the TED copy (competition, 102 such notices in all): Medgasanlage - Zentrale Versorgung - Landeskrankenhaus Rankweil - BA1 - Neubau Erwachsenenpsychiatrie (687468-2023). [source](https://ted.europa.eu/en/notice/-/detail/687468-2023)  
  **Predicted** If a buyer publishes a works or design notice for a new hospital, clinic or lab building, expect a competition notice from the same buyer for medical, lab or furnishing equipment that mentions the new building within 730 days. Window closes 2025-11-12.  
  **Happened** 2025-02-21, 466 days later: Vorarlberger Krankenhaus-Betriebsgesellschaft mit beschränkter Haftung, Dialysezentrale und Dialysegeräte - Extramurale Dialyse, Rankweil - Vorarlberger Krankenhaus-BetriebsgesmbH. [ted:117235-2025](https://ted.europa.eu/en/notice/-/detail/117235-2025)
- **Saw** 2024-02-26: NLSH ohf., First new-build works/design notice of this buyer in the TED copy (competition, 3 such notices in all): Finishing of roofs of the new hospital building (115981-2024). [source](https://ted.europa.eu/en/notice/-/detail/115981-2024)  
  **Predicted** If a buyer publishes a works or design notice for a new hospital, clinic or lab building, expect a competition notice from the same buyer for medical, lab or furnishing equipment that mentions the new building within 730 days. Window closes 2026-02-25.  
  **Happened** 2024-03-13, 16 days later: NLSH ohf., Elevators for the new hospital main treatment building and laboratory building. [ted:151859-2024](https://ted.europa.eu/en/notice/-/detail/151859-2024)
- **Saw** 2024-09-27: HUS Kiinteistöt Oy, First new-build works/design notice of this buyer in the TED copy (planning, 2 such notices in all): Kutsu markkinavuoropuheluun: Peijaksen sairaalan leikkausosaston uudisrakennus ja peruskorjaus (582830-2024). [source](https://ted.europa.eu/en/notice/-/detail/582830-2024)  
  **Predicted** If a buyer publishes a works or design notice for a new hospital, clinic or lab building, expect a competition notice from the same buyer for medical, lab or furnishing equipment that mentions the new building within 730 days. Window closes 2026-09-27.  
  **Happened** 2026-06-16, 627 days later: HUS Kiinteistöt Oy, Osallistumisilmoitus 185202 Peijaksen sairaala Leikkausosaston laajennus ja peruskorjaus KSL Hankintaosio 2. [ted:410403-2026](https://ted.europa.eu/en/notice/-/detail/410403-2026)

Signals with no tender (false alarms): 2023-01-06 UKM Infrastruktur Management GmbH (9727-2023); 2023-11-06 Landesbetrieb Bau- und Liegenschaftsmanagement Sachsen-Anhalt (BLSA) (672927-2023); 2024-04-12 Dirección General de Gestión Económica, Contratación e Infraestructuras de la Conselleria de Sanidad (216387-2024).
Tenders with no signal (misses): [ted:826752-2026](https://ted.europa.eu/en/notice/-/detail/826752-2026) 2026-11-27; [ted:817636-2026](https://ted.europa.eu/en/notice/-/detail/817636-2026) 2026-11-25; [ted:818248-2026](https://ted.europa.eu/en/notice/-/detail/818248-2026) 2026-11-25.

## Earlier claim
- {"where": "signals_summary.csv row facility-pipeline; facility-pipeline.md", "n_signals": null, "hit_rate": null, "median_lead_days": 244, "baseline": null, "verdict": "PARTIAL", "text": "49 facilities auto-linked to 57 named equipment tenders, 29 with the works notice first (26 of 29 true by hand); imaging median 244 days (n=7), furniture 82 (n=9); back-test too small, no defensible hit rate"}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
