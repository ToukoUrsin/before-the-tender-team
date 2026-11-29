# PROVEN: TED prior notices with a planned date (same 8-digit CPV)

**Idea.** A prior information notice in the new TED forms can carry the planned publication date of the contract notice. Almost nobody reads that field. If buyers keep it, a supplier knows the month of the call from the day of the prior notice.
**Rule.** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 8-digit CPV within 90 days either side of that date.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TED search API, field future-notice (eForms BT-127, planned date of the future contract notice) on planning notices

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 35048 in the file, 30786 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 66%: 20279 of 30786 (95% interval 65% to 66%) |
| Baseline 1: same organisations, random days away from the signal's own window | 27% (organisation level; after the signal: 66%; n=30529) |
| Baseline 2: matched organisations without the signal | 7.0% (8120 control organisations) |
| Same organisations, same length of time just before the signal | 35% |
| Lift over random days | 2.46 (95% interval 2.41 to 2.51) |
| Lift over matched organisations | 9.34 (95% interval 8.96 to 9.74) |
| Lead time (signal to tender) | median 36.0 days; middle half 14.0 to 74.0; 57% at least 30 days ahead (n=20279) |
| Real tenders in scope | 371904; caught 41472 (11%); missed 330432 |
| Of those in Viran's dataset | 4783 in scope, 845 caught |

## What to tune: how far from the planned date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 32491 | 54% (17509) | 8.0% (29591 of 371904) | 2.64 |
| balanced | 90 | 30786 | 66% (20279) | 11% (41472 of 371904) | 2.46 |
| wide | 270 | 25575 | 75% (19275) | 15% (54170 of 371904) | 2.02 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 30786 scoreable signals (need 30)
- PASS **hit rate**: 66%, 95% interval 65% to 66% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.46 (95% interval 2.41 to 2.51) over a baseline of 27%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 9.34 (95% interval 8.96 to 9.74) over a baseline of 7.0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 36.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-08-25: before 65% (14088 of 21554), after 67% (6191 of 9232)

## Leakage
- Signals with any linked tender: 25359. Tender on or before the signal (and none after): 299. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 2984 (15%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 35048.

## Out of time
- cut 2025-08-25: before 65% (14088 of 21554), after 67% (6191 of 9232). Holds.

## Organisations
- 6448 organisations in the signals, 6446 found as buyers in the corpus (1988 exact name, 2 by name inside name, 0 by key words, 4456 by national id); 2 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-03-28: AGENCIA DE MEDIO AMBIENTE Y AGUA DE ANDALUCIA, M.P., Spain – Forestry services – APEO Y ELIMINACIÓN DE ARBOLES MUERTOS PARA LA REDUCCIÓN DE COMBUSTIBLE MOTIVADOS POR EL DECAIMIENTO FORESTAL EN MASAS DE PINAR DEL PN SIERRAS TEJEDA, ALMIJARA Y ALHAMA | planned date of the contract notice (BT-127): 2024-06-03 | notice type pin-rtl (187374-2024). [source](https://ted.europa.eu/en/notice/-/detail/187374-2024)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 8-digit CPV within 90 days either side of that date. Window closes 2024-09-01.  
  **Happened** 2024-08-01, 126 days later: AGENCIA DE MEDIO AMBIENTE Y AGUA DE ANDALUCÍA M.P., CONTR 2024 487893 SERVICIO DE MEJORAS EN EL REGENERADO Y ELIMINACIÓN DE EUCALIPTOS EN EL MONTE EL MUSTIO (HU-11012-JA), INCLUIDO EN EL (PGI) PLAN DE GESTIÓN INTEGRAL DE EL MUSTIO (HUELVA). [ted:462166-2024](https://ted.europa.eu/en/notice/-/detail/462166-2024)
- **Saw** 2024-09-27: Rīgas Stradiņa universitāte, Latvia – Screens – Audiovizuālā aprīkojuma iegāde mācību procesa modernizēšanai | planned date of the contract notice (BT-127): 2024-10-08 | notice type pin-only (580980-2024). [source](https://ted.europa.eu/en/notice/-/detail/580980-2024)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 8-digit CPV within 90 days either side of that date. Window closes 2025-01-06.  
  **Happened** 2024-10-11, 14 days later: Rīgas Stradiņa universitāte, Audiovizuālā aprīkojuma iegāde mācību procesa modernizēšanai. [ted:613815-2024](https://ted.europa.eu/en/notice/-/detail/613815-2024)
- **Saw** 2026-01-16: SERVICIO NAVARRO DE SALUD-OSASUNBIDEA, Spain – Meal-cooking services – SER 06/2026: Sº alimentación de los pacientes de la Gerencia de Salud Mental y gestión del servicio cafetería del Centro San Francisco Javier, suministro dos equipos cocina multifunción inteligentes y dos conjuntos de placa de inducción y servicio explotación máquinas (31023-2026). [source](https://ted.europa.eu/en/notice/-/detail/31023-2026)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 8-digit CPV within 90 days either side of that date. Window closes 2026-05-16.  
  **Happened** 2026-03-31, 74 days later: SERVICIO NAVARRO DE SALUD-OSASUNBIDEA, SER 06/2026: Sº alimentación de los pacientes de la Gerencia de Salud Mental y gestión del servicio cafetería del Centro San Francisco Javier, suministro dos equipos cocina multifunción inteligentes y dos conjuntos de placa de inducción y servicio explotación máquinas expendedoras del centro.. [ted:221502-2026](https://ted.europa.eu/en/notice/-/detail/221502-2026)
- **Saw** 2026-04-29: Metsähallitus, Finland – Agricultural, forestry, horticultural, aquacultural and apicultural services – Luonnonhoidon henkilötyöt | planned date of the contract notice (BT-127): 2026-06-01 | notice type pin-only (294392-2026). [source](https://ted.europa.eu/en/notice/-/detail/294392-2026)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 8-digit CPV within 90 days either side of that date. Window closes 2026-08-30.  
  **Happened** 2026-06-04, 36 days later: Metsähallitus, Luonnonhoidon henkilötyöt. [ted:383110-2026](https://ted.europa.eu/en/notice/-/detail/383110-2026)
- **Saw** 2026-06-25: Landkreis Rosenheim - Kreiseigener Hochbau, Germany – Installation of partitioning – Ersatzneubauten für den Müllabfuhrbetrieb Raubling - Bürotrennwände und Innentüren für Gebäude 2 | planned date of the contract notice (BT-127): 2026-06-26 | notice type pin-only (435024-2026). [source](https://ted.europa.eu/en/notice/-/detail/435024-2026)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 8-digit CPV within 90 days either side of that date. Window closes 2026-09-24.  
  **Happened** 2026-06-29, 4 days later: Landkreis Rosenheim - Kreiseigener Hochbau, Ersatzneubauten für den Müllabfuhrbetrieb Raubling - Bürotrennwände und Innentüren für Gebäude 2. [ted:442458-2026](https://ted.europa.eu/en/notice/-/detail/442458-2026)

Signals with no tender (false alarms): 2023-10-02 Etelä-Karjalan hyvinvointialue (593100-2023); 2024-08-21 Rijkswaterstaat Centrale Informatievoorziening (501603-2024); 2025-06-24 Radboud Universitair Medisch Centrum/Radboudumc (402406-2025).
Tenders with no signal (misses): [ted:824549-2026](https://ted.europa.eu/en/notice/-/detail/824549-2026) 2026-11-27; [ted:824558-2026](https://ted.europa.eu/en/notice/-/detail/824558-2026) 2026-11-27; [ted:824560-2026](https://ted.europa.eu/en/notice/-/detail/824560-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
