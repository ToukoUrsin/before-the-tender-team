# PARTIAL: TED next-notice field, buyers in DEU

**Idea.** When a buyer writes in its own tender notice when the next call for the same thing will be published, the next call comes then.
**Rule.** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED notices 2021 to 2026: the old form field 'Estimated timing for further notices to be published' (recurrent procurement, section VI.1) and its eForms successor BT-95 (RecurringProcurementDescription)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.30 (95% interval 1.20 to 1.42) over a baseline of 26%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 3892 in the file, 2568 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 34%: 874 of 2568 (95% interval 32% to 36%) |
| Baseline 1: same organisations, random days away from the signal's own window | 26% (organisation level; after the signal: 34%; n=2568) |
| Baseline 2: matched organisations without the signal | 5.1% (1472 control organisations) |
| Same organisations, same length of time just before the signal | 29% |
| Lift over random days | 1.30 (95% interval 1.20 to 1.42) |
| Lift over matched organisations | 6.64 (95% interval 5.57 to 7.91) |
| Lead time (signal to tender) | median 919.5 days; middle half 419.2 to 1406.8; 98% at least 30 days ahead (n=874) |
| Real tenders in scope | 103392; caught 1574 (1.5%); missed 101818 |
| Of those in Viran's dataset | 156 in scope, 2 caught |

## What to tune: how far from the stated date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 2632 | 26% (682) | 1.1% (1099 of 103392) | 1.28 |
| balanced | 90 | 2568 | 34% (874) | 1.5% (1574 of 103392) | 1.30 |
| wide | 270 | 1946 | 46% (893) | 2.4% (2428 of 103392) | 1.16 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 2568 scoreable signals (need 30)
- PASS **hit rate**: 34%, 95% interval 32% to 36% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.30 (95% interval 1.20 to 1.42) over a baseline of 26%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 6.64 (95% interval 5.57 to 7.91) over a baseline of 5.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 919.5 days (need 30)
- PASS **holds after the cut date**: cut 2022-09-14: before 33% (592 of 1799), after 37% (282 of 769)

## Leakage
- Signals with any linked tender: 1234. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 12 (1.4%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 3892.

## Out of time
- cut 2022-09-14: before 33% (592 of 1799), after 37% (282 of 769). Holds.

## Organisations
- 1280 organisations in the signals, 1280 found as buyers in the corpus (1144 exact name, 3 by name inside name, 0 by key words, 133 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-07-09: Landeshauptstadt Stuttgart, Haupt- und Personalamt, Abt. Allgemeiner Service, Zentraler Einkauf, Reinigungsdienstleistungen für Sporthallen und Sportanlagen | Estimated timing for further notices: Voraussichtlich 2025 | parsed window 2025-01-01..2025-12-31 (year) (347168-2021). [source](https://ted.europa.eu/en/notice/-/detail/347168-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2025-09-30.  
  **Happened** 2025-05-15, 1406 days later: Landeshauptstadt Stuttgart, Haupt- und Personalamt, Abt. Allgemeiner Service, Zentraler Einkauf, Reinigungsdienstleistungen Sportbad NeckarPark. [ted:311866-2025](https://ted.europa.eu/en/notice/-/detail/311866-2025)
- **Saw** 2022-04-26: LVR-Dezernat Gebäude- und Liegenschaftsmanagement, Umwelt, Energie, Bauen für Menschen GmbH, Lieferung von Elektromaterialien | Estimated timing for further notices: 2026 | parsed window 2026-01-01..2026-12-31 (year) (217415-2022). [source](https://ted.europa.eu/en/notice/-/detail/217415-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2026-09-30.  
  **Happened** 2026-05-18, 1483 days later: LVR-Dezernat Gebäude- und Liegenschaftsmanagement, Umwelt, Energie, Bauen für Menschen GmbH, Lieferung von Elektromaterialien einschließlich Leuchten und Leuchtmittel. [ted:339687-2026](https://ted.europa.eu/en/notice/-/detail/339687-2026)
- **Saw** 2022-06-17: Landeshauptstadt München, Baureferat, Einsatz von Reinigungsmaschinen zur Beseitigung von Ölspuren und vergleichbaren Betriebsstoffen | Estimated timing for further notices: 2.Quartal 2023 | parsed window 2023-04-01..2023-06-30 (quarter) (325991-2022). [source](https://ted.europa.eu/en/notice/-/detail/325991-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2023-08-14.  
  **Happened** 2023-03-13, 269 days later: Landeshauptstadt München, Baureferat, Lieferung und Vorhalten der Baustelleneinrichtung. [ted:151281-2023](https://ted.europa.eu/en/notice/-/detail/151281-2023)
- **Saw** 2023-02-17: Abfallwirtschaftsbetrieb München (AWM) - Vergabestelle 7, Annahme, Verwiegung, Behandlung und ordnungsgemäße Verwertung von Edelstahlspülen, Buntmetallen und Aluminium aus den städtischen Wertstoffhöfen | Estimated timing for further notices: 2024 | parsed window 2024-01-01..2024-12-31 (year) (101298-2023). [source](https://ted.europa.eu/en/notice/-/detail/101298-2023)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2024-09-29.  
  **Happened** 2024-04-11, 419 days later: Abfallwirtschaftsbetrieb München (AWM) - Vergabestelle 7, Annahme, Verwiegung, Behandlung und ordnungsgemäße Verwertung von Edelstahl, Buntmetallen und Aluminium aus den städtischen Wertstoffhöfen. [ted:215152-2024](https://ted.europa.eu/en/notice/-/detail/215152-2024)
- **Saw** 2023-02-28: Universitätsstadt Tübingen - Zentrale Vergabestelle, Miete von 9 Winterdienstfahrzeugen | Estimated timing for further notices: im Jahr 2025 | parsed window 2025-01-01..2025-12-31 (year) (123988-2023). [source](https://ted.europa.eu/en/notice/-/detail/123988-2023)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2025-09-30.  
  **Happened** 2025-09-04, 919 days later: Universitätsstadt Tübingen - Zentrale Vergabestelle, Drucksysteme Stadt Tübingen. [ted:576552-2025](https://ted.europa.eu/en/notice/-/detail/576552-2025)

Signals with no tender (false alarms): 2023-01-09 Hessen Mobil Straßen- und Verkehrsmanagement Darmstadt (14646-2023); 2021-04-21 Deutsche Gesetzliche Unfallversicherung e.V. (DGUV) (197600-2021); 2022-01-31 Bundesanstalt für Starßenwesen (52341-2022).
Tenders with no signal (misses): [ted:824567-2026](https://ted.europa.eu/en/notice/-/detail/824567-2026) 2026-11-27; [ted:824603-2026](https://ted.europa.eu/en/notice/-/detail/824603-2026) 2026-11-27; [ted:824687-2026](https://ted.europa.eu/en/notice/-/detail/824687-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
