# PROVEN: TED prior notices: planned date at least 60 days ahead (same title start)

**Idea.** A prior information notice in the new TED forms can carry the planned publication date of the contract notice. Almost nobody reads that field. If buyers keep it, a supplier knows the month of the call from the day of the prior notice.
**Rule.** If a prior information notice states a planned date of the contract notice at least 60 days ahead, expect a competition notice from the same buyer with the same 4-digit CPV and the same title start within 90 days either side of that date.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TED search API, field future-notice (eForms BT-127, planned date of the future contract notice) on planning notices

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 11916 in the file, 9523 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 20%: 1948 of 9523 (95% interval 20% to 21%) |
| Baseline 1: same organisations, random days away from the signal's own window | 3.8% (organisation level; after the signal: 20%; n=9523) |
| Baseline 2: matched organisations without the signal | 0.1% (5699 control organisations) |
| Same organisations, same length of time just before the signal | 3.7% |
| Lift over random days | 5.44 (95% interval 4.88 to 6.07) |
| Lift over matched organisations | 138.19 (95% interval 81.90 to 233.16) |
| Lead time (signal to tender) | median 109.0 days; middle half 75.0 to 158.2; 95% at least 30 days ahead (n=1948) |
| Real tenders in scope | 241088; caught 3222 (1.3%); missed 237866 |
| Of those in Viran's dataset | 3551 in scope, 63 caught |

## What to tune: how far from the planned date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 10356 | 15% (1564) | 0.9% (2159 of 241088) | 5.00 |
| balanced | 90 | 9523 | 20% (1948) | 1.3% (3222 of 241088) | 5.44 |
| wide | 270 | 7991 | 26% (2043) | 1.8% (4353 of 241088) | 4.73 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 9523 scoreable signals (need 30)
- PASS **hit rate**: 20%, 95% interval 20% to 21% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 5.44 (95% interval 4.88 to 6.07) over a baseline of 3.8%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 138.19 (95% interval 81.90 to 233.16) over a baseline of 0.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 109.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-05-22: before 20% (1325 of 6687), after 22% (623 of 2836)

## Leakage
- Signals with any linked tender: 2678. Tender on or before the signal (and none after): 2. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 20 (1.0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 11916.

## Out of time
- cut 2025-05-22: before 20% (1325 of 6687), after 22% (623 of 2836). Holds.

## Organisations
- 2822 organisations in the signals, 2822 found as buyers in the corpus (1057 exact name, 0 by name inside name, 0 by key words, 1765 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-02-19: Administrador de Infraestructuras Ferroviarias, Spain – Railway signalling works – Redacción de proyecto constructivo y ejecución de las obras de "instalación del bloqueo automático de vía única (B.A.U.) Con CTC en el tramo Valchillón–Torres Cabrera–Fuente de Piedra" | planned date of the contract notice (BT-127): 2024-12-31 | notice type pin-onl (103330-2024). [source](https://ted.europa.eu/en/notice/-/detail/103330-2024)  
  **Predicted** If a prior information notice states a planned date of the contract notice at least 60 days ahead, expect a competition notice from the same buyer with the same 4-digit CPV and the same title start within 90 days either side of that date. Window closes 2025-03-31.  
  **Happened** 2024-10-09, 233 days later: Administrador de Infraestructuras Ferroviarias, Redacción de proyecto constructivo y ejecución de las obras para la supresión de bloqueo telefónico entre Ribadeo y Cudillero. [ted:606848-2024](https://ted.europa.eu/en/notice/-/detail/606848-2024)
- **Saw** 2024-05-02: Hansel Oy, Finland – Medical equipments, pharmaceuticals and personal care products – Terveydenhuollon tarvikkeet ja laitteet 2024-2028 | planned date of the contract notice (BT-127): 2024-08-01 | notice type pin-only (261852-2024). [source](https://ted.europa.eu/en/notice/-/detail/261852-2024)  
  **Predicted** If a prior information notice states a planned date of the contract notice at least 60 days ahead, expect a competition notice from the same buyer with the same 4-digit CPV and the same title start within 90 days either side of that date. Window closes 2024-10-30.  
  **Happened** 2024-06-19, 48 days later: Hansel Oy, Terveydenhuollon tarvikkeet ja laitteet 2024-2028 (DPS). [ted:363206-2024](https://ted.europa.eu/en/notice/-/detail/363206-2024)
- **Saw** 2025-06-05: GRENOBLE ALPES METROPOLE, France – Waste-treatment plant construction work – Marché de travaux pour la construction d'une Unité d'Incinération et de Valorisation Energétique (UIVE) hors process sur le site Athanor à La Tronche (Isère) | planned date of the contract notice (BT-127): 2025-09-19 | notice type pin-only (363000-2025). [source](https://ted.europa.eu/en/notice/-/detail/363000-2025)  
  **Predicted** If a prior information notice states a planned date of the contract notice at least 60 days ahead, expect a competition notice from the same buyer with the same 4-digit CPV and the same title start within 90 days either side of that date. Window closes 2025-12-18.  
  **Happened** 2025-09-22, 109 days later: GRENOBLE ALPES METROPOLE DECHETS, Marché de travaux pour la construction d'une Unité d'Incinération et de Valorisation Energétique (UIVE) hors process sur le site Athanor à La Tronche (Isère). [ted:617033-2025](https://ted.europa.eu/en/notice/-/detail/617033-2025)
- **Saw** 2025-07-02: European Parliament, INLO - Directorate-General for Infrastructure and Logistics, Belgium – Construction work – 06D20/2025/M036 - Design & Build contract for the Renovation of the SPAAK Building in Brussels | planned date of the contract notice (BT-127): 2025-09-02 | notice type pin-only (428280-2025). [source](https://ted.europa.eu/en/notice/-/detail/428280-2025)  
  **Predicted** If a prior information notice states a planned date of the contract notice at least 60 days ahead, expect a competition notice from the same buyer with the same 4-digit CPV and the same title start within 90 days either side of that date. Window closes 2025-12-01.  
  **Happened** 2025-09-15, 75 days later: European Parliament, INLO - Directorate-General for Infrastructure and Logistics, 06D20/2025/M036 -  Design & Build contract for the Renovation of the SPAAK Building in Brussels. [ted:602064-2025](https://ted.europa.eu/en/notice/-/detail/602064-2025)
- **Saw** 2026-01-15: Valsts sabiedrība ar ierobežotu atbildību "Latvijas Valsts ceļi", Latvia – Motor vehicles – Automašīnu piegāde un tehnisko apkopju veikšana | planned date of the contract notice (BT-127): 2026-06-08 | notice type pin-only (27610-2026). [source](https://ted.europa.eu/en/notice/-/detail/27610-2026)  
  **Predicted** If a prior information notice states a planned date of the contract notice at least 60 days ahead, expect a competition notice from the same buyer with the same 4-digit CPV and the same title start within 90 days either side of that date. Window closes 2026-09-06.  
  **Happened** 2026-06-22, 158 days later: Valsts sabiedrība ar ierobežotu atbildību "Latvijas Valsts ceļi", Automašīnu piegāde un tehnisko apkopju veikšana. [ted:427206-2026](https://ted.europa.eu/en/notice/-/detail/427206-2026)

Signals with no tender (false alarms): 2023-10-02 Etelä-Karjalan hyvinvointialue (593100-2023); 2024-07-18 Gemeente Amsterdam (430548-2024); 2025-04-14 SYKEHUSINNKJØP HF (241618-2025).
Tenders with no signal (misses): [ted:824549-2026](https://ted.europa.eu/en/notice/-/detail/824549-2026) 2026-11-27; [ted:824558-2026](https://ted.europa.eu/en/notice/-/detail/824558-2026) 2026-11-27; [ted:824560-2026](https://ted.europa.eu/en/notice/-/detail/824560-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
