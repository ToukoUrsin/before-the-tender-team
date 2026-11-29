# PARTIAL: TED prior notices with a planned date: lab

**Idea.** A prior information notice in the new TED forms can carry the planned publication date of the contract notice. Almost nobody reads that field. If buyers keep it, a supplier knows the month of the call from the day of the prior notice.
**Rule.** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TED search API, field future-notice (eForms BT-127, planned date of the future contract notice) on planning notices

**Verdict: PARTIAL.** fails: lead time (median 29.0 days (need 30))

| | |
|---|---|
| Signals | 1051 in the file, 906 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 68%: 615 of 906 (95% interval 65% to 71%) |
| Baseline 1: same organisations, random days away from the signal's own window | 38% (organisation level; after the signal: 68%; n=906) |
| Baseline 2: matched organisations without the signal | 8.8% (1079 control organisations) |
| Same organisations, same length of time just before the signal | 49% |
| Lift over random days | 1.78 (95% interval 1.62 to 1.96) |
| Lift over matched organisations | 7.70 (95% interval 6.22 to 9.54) |
| Lead time (signal to tender) | median 29.0 days; middle half 10.0 to 62.5; 50% at least 30 days ahead (n=615) |
| Real tenders in scope | 45102; caught 1357 (3.0%); missed 43745 |
| Of those in Viran's dataset | 1103 in scope, 62 caught |

## What to tune: how far from the planned date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 969 | 56% (543) | 2.3% (1043 of 45102) | 1.82 |
| balanced | 90 | 906 | 68% (615) | 3.0% (1357 of 45102) | 1.78 |
| wide | 270 | 733 | 76% (560) | 4.1% (1845 of 45102) | 1.49 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 906 scoreable signals (need 30)
- PASS **hit rate**: 68%, 95% interval 65% to 71% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 1.78 (95% interval 1.62 to 1.96) over a baseline of 38%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 7.70 (95% interval 6.22 to 9.54) over a baseline of 8.8%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 29.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-10-02: before 67% (431 of 639), after 69% (184 of 267)

## Leakage
- Signals with any linked tender: 771. Tender on or before the signal (and none after): 17. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 106 (17%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 1051.

## Out of time
- cut 2025-10-02: before 67% (431 of 639), after 69% (184 of 267). Holds.

## Organisations
- 349 organisations in the signals, 349 found as buyers in the corpus (130 exact name, 0 by name inside name, 0 by key words, 219 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-01-27: CANAL DE ISABEL II, S.A., M.P., Spain – Electronic meters – SUMINISTRO DE CONTADORES ELECTRÓNICOS DE AGUA (CALIBRES 15, 20, 32 Y 40 MM) | planned date of the contract notice (BT-127): 2025-06-30 | notice type pin-only (53605-2025). [source](https://ted.europa.eu/en/notice/-/detail/53605-2025)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2025-09-28.  
  **Happened** 2025-05-13, 106 days later: CANAL DE ISABEL II, S.A., M.P., SUMINISTRO DE EQUIPOS DE MEDIDA DE CAUDAL Y VOLUMEN SUMINISTRADO A SECTORES DE LA RED DE DISTRIBUCIÓN DE AGUA POTABLE DE DIÁMETROS ENTRE 40 Y 300 MM. [ted:302497-2025](https://ted.europa.eu/en/notice/-/detail/302497-2025)
- **Saw** 2025-06-13: Rīgas Stradiņa universitāte, Latvia – Laboratory, optical and precision equipments (excl. glasses) – Dažādu laboratorijas aprīkojuma un ierīču iegāde - 2. kārta | planned date of the contract notice (BT-127): 2025-07-21 | notice type pin-rtl (381543-2025). [source](https://ted.europa.eu/en/notice/-/detail/381543-2025)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2025-10-19.  
  **Happened** 2025-06-17, 4 days later: Rīgas Stradiņa universitāte, Laboratorijas iekārtu iegāde – 2.kārta. [ted:388483-2025](https://ted.europa.eu/en/notice/-/detail/388483-2025)
- **Saw** 2025-10-27: SYKEHUSINNKJØP HF, Norway – Laboratory, optical and precision equipments (excl. glasses) – Market dialogue - Eye Simulator for Eye surgery at St. Olavs Hospital HF (case number 2025/56862) | planned date of the contract notice (BT-127): 2025-12-08 | notice type pin-only (707860-2025). [source](https://ted.europa.eu/en/notice/-/detail/707860-2025)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2026-03-08.  
  **Happened** 2025-11-06, 10 days later: SYKEHUSINNKJØP HF, 3rd notice: General consumables for pathology by the health companies in Helse Vest RHF. [ted:736235-2025](https://ted.europa.eu/en/notice/-/detail/736235-2025)
- **Saw** 2026-02-05: Universidade de Santiago de Compostela, Spain – Transmission electron microscope – Subministración e instalación dun equipamento de microscopía electrónica de transmisión de alta resolución na Área de Infraestruturas de Investigación da USC | planned date of the contract notice (BT-127): 2026-03-11 | notice type pin-only (84511-2026). [source](https://ted.europa.eu/en/notice/-/detail/84511-2026)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2026-06-09.  
  **Happened** 2026-03-06, 29 days later: Universidade de Santiago de Compostela, Subministración e instalación dun equipamento de microscopía electrónica de transmisión de alta resolución na Área de Infraestruturas de Investigación da USC. [ted:159127-2026](https://ted.europa.eu/en/notice/-/detail/159127-2026)
- **Saw** 2026-04-23: Agenția de Mediu, Moldova – Laboratory, optical and precision equipments (excl. glasses) – Laborator mobil pentru analiza apei | planned date of the contract notice (BT-127): 2026-04-30 | notice type pin-only (278456-2026). [source](https://ted.europa.eu/en/notice/-/detail/278456-2026)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2026-07-29.  
  **Happened** 2026-06-24, 62 days later: Agenția de Mediu, Laborator mobil pentru calitatea apei. [ted:431523-2026](https://ted.europa.eu/en/notice/-/detail/431523-2026)

Signals with no tender (false alarms): 2023-10-04 Ministerie van Infrastructuur en Waterstaat (599618-2023); 2024-10-14 Università degli Studi di Padova (618221-2024); 2025-08-12 Deutsches Zentrum für Luft- und Raumfahrt e.V. (DLR) (526169-2025).
Tenders with no signal (misses): [ted:824549-2026](https://ted.europa.eu/en/notice/-/detail/824549-2026) 2026-11-27; [ted:824632-2026](https://ted.europa.eu/en/notice/-/detail/824632-2026) 2026-11-27; [ted:824701-2026](https://ted.europa.eu/en/notice/-/detail/824701-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
