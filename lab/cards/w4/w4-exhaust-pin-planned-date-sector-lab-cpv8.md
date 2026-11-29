# PROVEN: TED prior notices with a planned date: lab, same 8-digit CPV

**Idea.** A prior information notice in the new TED forms can carry the planned publication date of the contract notice. Almost nobody reads that field. If buyers keep it, a supplier knows the month of the call from the day of the prior notice.
**Rule.** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 8-digit CPV within 90 days either side of that date.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TED search API, field future-notice (eForms BT-127, planned date of the future contract notice) on planning notices

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 1051 in the file, 906 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 64%: 582 of 906 (95% interval 61% to 67%) |
| Baseline 1: same organisations, random days away from the signal's own window | 34% (organisation level; after the signal: 64%; n=906) |
| Baseline 2: matched organisations without the signal | 7.8% (1079 control organisations) |
| Same organisations, same length of time just before the signal | 43% |
| Lift over random days | 1.88 (95% interval 1.70 to 2.08) |
| Lift over matched organisations | 8.22 (95% interval 6.54 to 10.33) |
| Lead time (signal to tender) | median 32.0 days; middle half 10.0 to 68.0; 52% at least 30 days ahead (n=582) |
| Real tenders in scope | 45102; caught 1278 (2.8%); missed 43824 |
| Of those in Viran's dataset | 1103 in scope, 58 caught |

## What to tune: how far from the planned date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 969 | 52% (500) | 2.2% (972 of 45102) | 1.83 |
| balanced | 90 | 906 | 64% (582) | 2.8% (1278 of 45102) | 1.88 |
| wide | 270 | 733 | 72% (529) | 3.9% (1739 of 45102) | 1.63 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 906 scoreable signals (need 30)
- PASS **hit rate**: 64%, 95% interval 61% to 67% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 1.88 (95% interval 1.70 to 2.08) over a baseline of 34%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 8.22 (95% interval 6.54 to 10.33) over a baseline of 7.8%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 32.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-10-02: before 63% (404 of 639), after 67% (178 of 267)

## Leakage
- Signals with any linked tender: 719. Tender on or before the signal (and none after): 10. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 99 (17%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 1051.

## Out of time
- cut 2025-10-02: before 63% (404 of 639), after 67% (178 of 267). Holds.

## Organisations
- 349 organisations in the signals, 349 found as buyers in the corpus (130 exact name, 0 by name inside name, 0 by key words, 219 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-11-03: Rīgas Stradiņa universitāte, Latvia – Laboratory, optical and precision equipments (excl. glasses) – Dažādu laboratorijas iekārtu un piederumu iegāde - 3. kārta | planned date of the contract notice (BT-127): 2023-12-05 | notice type pin-rtl (671971-2023). [source](https://ted.europa.eu/en/notice/-/detail/671971-2023)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 8-digit CPV within 90 days either side of that date. Window closes 2024-03-04.  
  **Happened** 2023-12-05, 32 days later: Rīgas Stradiņa universitāte, Dažādu laboratorijas iekārtu un piederumu iegāde - 3. kārta. [ted:737212-2023](https://ted.europa.eu/en/notice/-/detail/737212-2023)
- **Saw** 2024-04-25: STATSBYGG, Norway – Laboratory, optical and precision equipments (excl. glasses) – RFI - Market dialogue - 1105601 UiO Life Science user equipment K930.01 Flowcytometer | planned date of the contract notice (BT-127): 2024-09-02 | notice type pin-only (248071-2024). [source](https://ted.europa.eu/en/notice/-/detail/248071-2024)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 8-digit CPV within 90 days either side of that date. Window closes 2024-12-01.  
  **Happened** 2024-07-02, 68 days later: STATSBYGG, 1105601 UiO Life Science user equipment K930.06.01 Risteinkubators. [ted:390869-2024](https://ted.europa.eu/en/notice/-/detail/390869-2024)
- **Saw** 2025-06-13: Rīgas Stradiņa universitāte, Latvia – Laboratory, optical and precision equipments (excl. glasses) – Laboratorijas iekārtu un aprīkojuma iegāde - 4.kārta | planned date of the contract notice (BT-127): 2025-07-21 | notice type pin-rtl (381840-2025). [source](https://ted.europa.eu/en/notice/-/detail/381840-2025)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 8-digit CPV within 90 days either side of that date. Window closes 2025-10-19.  
  **Happened** 2025-06-17, 4 days later: Rīgas Stradiņa universitāte, Laboratorijas iekārtu iegāde – 2.kārta. [ted:388483-2025](https://ted.europa.eu/en/notice/-/detail/388483-2025)
- **Saw** 2026-02-16: Generalitat de Catalunya - Departament de Justícia i Qualitat Democràtica, Spain – Laboratory, optical and precision equipments (excl. glasses) – Suministro y distribución de material médico y de laboratorio para el Institut de Medicina Legal y Ciències Forenses de Catalunya | planned date of the contract notice (BT-127): 2026-04-06 | notice type pin-rtl (110588-2026). [source](https://ted.europa.eu/en/notice/-/detail/110588-2026)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 8-digit CPV within 90 days either side of that date. Window closes 2026-07-05.  
  **Happened** 2026-05-29, 102 days later: Departament de Justícia i Qualitat Democràtica, IMLCFC - Subm.  Material médico y de laboratorio. [ted:367375-2026](https://ted.europa.eu/en/notice/-/detail/367375-2026)
- **Saw** 2026-04-03: Latvijas Universitāte, Latvia – Laboratory, optical and precision equipments (excl. glasses) – Laboratorijas iekārtas farmācijas studijām 1. kārta | planned date of the contract notice (BT-127): 2026-05-07 | notice type pin-rtl (233811-2026). [source](https://ted.europa.eu/en/notice/-/detail/233811-2026)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 8-digit CPV within 90 days either side of that date. Window closes 2026-08-05.  
  **Happened** 2026-04-13, 10 days later: Latvijas Universitāte, 3D zāļu printēšanas sistēma/3D Pharmaceutical Drug Printing System. [ted:249611-2026](https://ted.europa.eu/en/notice/-/detail/249611-2026)

Signals with no tender (false alarms): 2023-10-04 Ministerie van Infrastructuur en Waterstaat (599618-2023); 2024-10-04 Alliander N.V. (599877-2024); 2025-07-29 Latvijas Valsts mežzinātnes institūts “Silava” (494723-2025).
Tenders with no signal (misses): [ted:824549-2026](https://ted.europa.eu/en/notice/-/detail/824549-2026) 2026-11-27; [ted:824632-2026](https://ted.europa.eu/en/notice/-/detail/824632-2026) 2026-11-27; [ted:824701-2026](https://ted.europa.eu/en/notice/-/detail/824701-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
