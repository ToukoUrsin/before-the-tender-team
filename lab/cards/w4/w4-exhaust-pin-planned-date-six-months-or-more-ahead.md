# PARTIAL: TED prior notices: planned date at least 180 days ahead

**Idea.** A prior information notice in the new TED forms can carry the planned publication date of the contract notice. Almost nobody reads that field. If buyers keep it, a supplier knows the month of the call from the day of the prior notice.
**Rule.** If a prior information notice states a planned date of the contract notice at least 180 days ahead, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TED search API, field future-notice (eForms BT-127, planned date of the future contract notice) on planning notices

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.34 (95% interval 1.26 to 1.42) over a baseline of 44%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 3508 in the file, 2285 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 58%: 1330 of 2285 (95% interval 56% to 60%) |
| Baseline 1: same organisations, random days away from the signal's own window | 44% (organisation level; after the signal: 58%; n=2285) |
| Baseline 2: matched organisations without the signal | 17% (2995 control organisations) |
| Same organisations, same length of time just before the signal | 48% |
| Lift over random days | 1.34 (95% interval 1.26 to 1.42) |
| Lift over matched organisations | 3.50 (95% interval 3.17 to 3.86) |
| Lead time (signal to tender) | median 230.0 days; middle half 167.0 to 280.0; 100% at least 30 days ahead (n=1330) |
| Real tenders in scope | 120652; caught 5597 (4.6%); missed 115055 |
| Of those in Viran's dataset | 2239 in scope, 187 caught |

## What to tune: how far from the planned date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 2573 | 49% (1257) | 3.5% (4184 of 120652) | 1.28 |
| balanced | 90 | 2285 | 58% (1330) | 4.6% (5597 of 120652) | 1.34 |
| wide | 270 | 1966 | 69% (1359) | 6.9% (8328 of 120652) | 1.29 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 2285 scoreable signals (need 30)
- PASS **hit rate**: 58%, 95% interval 56% to 60% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.34 (95% interval 1.26 to 1.42) over a baseline of 44%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 3.50 (95% interval 3.17 to 3.86) over a baseline of 17%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 230.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-02-11: before 60% (956 of 1600), after 55% (374 of 685)

## Leakage
- Signals with any linked tender: 1870. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 3508.

## Out of time
- cut 2025-02-11: before 60% (956 of 1600), after 55% (374 of 685). Holds.

## Organisations
- 1071 organisations in the signals, 1071 found as buyers in the corpus (395 exact name, 0 by name inside name, 0 by key words, 676 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-02-06: Ministerie van Defensie, Netherlands – Fuel pumps – Marktconsultatie Brandstofsysteem op 20FT ISO flatrack | planned date of the contract notice (BT-127): 2024-09-02 | notice type pin-only (77225-2024). [source](https://ted.europa.eu/en/notice/-/detail/77225-2024)  
  **Predicted** If a prior information notice states a planned date of the contract notice at least 180 days ahead, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2024-12-01.  
  **Happened** 2024-07-22, 167 days later: Ministerie van Defensie, Replacement of chilled water units for the Air Defence and Command Frigates. [ted:438438-2024](https://ted.europa.eu/en/notice/-/detail/438438-2024)
- **Saw** 2024-02-22: Administrador de Infraestructuras Ferroviarias, Spain – Railway construction works – Obras de ejecución del proyecto de renovación de vía del ramal de acceso al puerto interior de Ferrol | planned date of the contract notice (BT-127): 2024-12-31 | notice type pin-only (110999-2024). [source](https://ted.europa.eu/en/notice/-/detail/110999-2024)  
  **Predicted** If a prior information notice states a planned date of the contract notice at least 180 days ahead, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2025-03-31.  
  **Happened** 2024-10-09, 230 days later: Administrador de Infraestructuras Ferroviarias, Redacción de proyecto constructivo y ejecución de las obras para la supresión de bloqueo telefónico entre Ribadeo y Cudillero. [ted:606848-2024](https://ted.europa.eu/en/notice/-/detail/606848-2024)
- **Saw** 2024-03-25: Centrum Informatyki Resortu Finansów, Poland – Network equipment – Dostawa rozwiązania wirtualizacji sieci data center | planned date of the contract notice (BT-127): 2024-09-30 | notice type pin-rtl (175398-2024). [source](https://ted.europa.eu/en/notice/-/detail/175398-2024)  
  **Predicted** If a prior information notice states a planned date of the contract notice at least 180 days ahead, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2024-12-29.  
  **Happened** 2024-07-31, 128 days later: Centrum Informatyki Resortu Finansów, Dostawa rozwiązania wirtualizacji sieci data center. [ted:459049-2024](https://ted.europa.eu/en/notice/-/detail/459049-2024)
- **Saw** 2024-04-03: Region Skåne, Koncernstab inköp och ekonomistyrning, Sweden – IT services: consulting, software development, Internet and support – RFI Multidisciplinärt regionalt LIMS | planned date of the contract notice (BT-127): 2024-12-30 | notice type pin-only (194216-2024). [source](https://ted.europa.eu/en/notice/-/detail/194216-2024)  
  **Predicted** If a prior information notice states a planned date of the contract notice at least 180 days ahead, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2025-03-30.  
  **Happened** 2025-01-08, 280 days later: Region Skåne, Koncernstab inköp och ekonomistyrning, Formulärhanterare. [ted:10140-2025](https://ted.europa.eu/en/notice/-/detail/10140-2025)
- **Saw** 2024-04-09: Pohjois-Pohjanmaan hyvinvointialue, Finland – Medical equipments – TIETOPYYNTÖ, Aortan vastapulsaattori | planned date of the contract notice (BT-127): 2025-04-01 | notice type pin-only (208461-2024). [source](https://ted.europa.eu/en/notice/-/detail/208461-2024)  
  **Predicted** If a prior information notice states a planned date of the contract notice at least 180 days ahead, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2025-06-30.  
  **Happened** 2025-03-14, 339 days later: Pohjois-Pohjanmaan hyvinvointialue, Potilasvuoteet. [ted:167753-2025](https://ted.europa.eu/en/notice/-/detail/167753-2025)

Signals with no tender (false alarms): 2023-10-02 Etelä-Karjalan hyvinvointialue (593100-2023); 2024-05-31 MESTNA OBČINA NOVA GORICA (323196-2024); 2025-02-06 Vantaan kaupunki (83540-2025).
Tenders with no signal (misses): [ted:824573-2026](https://ted.europa.eu/en/notice/-/detail/824573-2026) 2026-11-27; [ted:824591-2026](https://ted.europa.eu/en/notice/-/detail/824591-2026) 2026-11-27; [ted:824604-2026](https://ted.europa.eu/en/notice/-/detail/824604-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
