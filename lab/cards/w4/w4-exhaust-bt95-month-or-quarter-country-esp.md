# PARTIAL: TED next-notice field (day, month or quarter stated), buyers in ESP

**Idea.** When a buyer writes in its own tender notice when the next call for the same thing will be published, the next call comes then.
**Rule.** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED notices 2021 to 2026: the old form field 'Estimated timing for further notices to be published' (recurrent procurement, section VI.1) and its eForms successor BT-95 (RecurringProcurementDescription)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.42 (95% interval 1.06 to 1.89) over a baseline of 20%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 483 in the file, 298 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 29%: 85 of 298 (95% interval 24% to 34%) |
| Baseline 1: same organisations, random days away from the signal's own window | 20% (organisation level; after the signal: 29%; n=298) |
| Baseline 2: matched organisations without the signal | 4.6% (488 control organisations) |
| Same organisations, same length of time just before the signal | 22% |
| Lift over random days | 1.42 (95% interval 1.06 to 1.89) |
| Lift over matched organisations | 5.98 (95% interval 3.50 to 10.22) |
| Lead time (signal to tender) | median 1123.0 days; middle half 701.0 to 1463.0; 98% at least 30 days ahead (n=85) |
| Real tenders in scope | 11234; caught 103 (0.9%); missed 11131 |
| Of those in Viran's dataset | 34 in scope, 1 caught |

## What to tune: how far from the stated date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 311 | 19% (58) | 0.6% (64 of 11234) | 1.22 |
| balanced | 90 | 298 | 29% (85) | 0.9% (103 of 11234) | 1.42 |
| wide | 270 | 241 | 46% (110) | 1.7% (196 of 11234) | 1.55 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 298 scoreable signals (need 30)
- PASS **hit rate**: 29%, 95% interval 24% to 34% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.42 (95% interval 1.06 to 1.89) over a baseline of 20%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 5.98 (95% interval 3.50 to 10.22) over a baseline of 4.6%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 1123.0 days (need 30)
- PASS **holds after the cut date**: cut 2022-08-30: before 26% (54 of 208), after 34% (31 of 90)

## Leakage
- Signals with any linked tender: 146. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (1.2%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 483.

## Out of time
- cut 2022-08-30: before 26% (54 of 208), after 34% (31 of 90). Holds.

## Organisations
- 186 organisations in the signals, 186 found as buyers in the corpus (40 exact name, 0 by name inside name, 0 by key words, 146 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-01-20: Institut Català de la Salut, Hospital Universitari Vall d'Hebron, Servicio para el traslado interior de pacientes que necesitan ambulancia del Hospital Universitari Vall d'Hebron | Estimated timing for further notices: Próxima renovación a partir de enero de 2026. | parsed window 2026-01-01..2026-01-31 (month) (27953-2021). [source](https://ted.europa.eu/en/notice/-/detail/27953-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2026-04-16.  
  **Happened** 2025-10-22, 1736 days later: Institut Català de la Salut - Hospital Universitari Vall d'Hebron, CSE/AH01/1101447679/26/PO. [ted:695351-2025](https://ted.europa.eu/en/notice/-/detail/695351-2025)
- **Saw** 2021-12-21: Consorcio Localret, Acuerdo marco para la adquisición de una solución informática para el seguimiento, control y planificación de los contratos públicos | Estimated timing for further notices: 16/12/2025 | parsed window 2025-12-16..2025-12-16 (date) (652442-2021). [source](https://ted.europa.eu/en/notice/-/detail/652442-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2026-03-16.  
  **Happened** 2025-12-23, 1463 days later: Consorci Localret, Acuerdo marco de suministro de licencias de Microsoft de volumen o grandes cuentas. [ted:859119-2025](https://ted.europa.eu/en/notice/-/detail/859119-2025)
- **Saw** 2023-03-07: Ayuntamiento de Fornells de Selva, servicio de jardineria para la conservación y mantenimiento de parques, jardines, márgenes arboles y espacios públicos de Fornells de la Selva | Estimated timing for further notices: Marzo 2026 | parsed window 2026-03-01..2026-03-31 (month) (139380-2023). [source](https://ted.europa.eu/en/notice/-/detail/139380-2023)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2026-06-14.  
  **Happened** 2026-04-03, 1123 days later: Ayuntamiento de Fornells de la Selva, Contratación del servicio de jardineria para la conservación y mantenimiento de parques, jardines, márgenes, arbolado y espacios públicos de Fornells de la Selva. [ted:232148-2026](https://ted.europa.eu/en/notice/-/detail/232148-2026)
- **Saw** 2023-03-07: Boletín Oficial de la Comunidad de Madrid, Suministro y distribución de papel para fotocopiadoras e impresoras (offset superior blanco y papel reciclado) para el Organismo Autónomo Boletín Ofic | Estimated timing for further notices: TERCER TRIMESTRE 2023 | parsed window 2023-07-01..2023-09-30 (quarter) (139440-2023). [source](https://ted.europa.eu/en/notice/-/detail/139440-2023)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2023-11-13.  
  **Happened** 2023-06-22, 107 days later: Boletín Oficial de la Comunidad de Madrid, SUMINISTRO DE PAPEL PARA FOTOCOPIADORAS Y MATERIALES DE IMPRENTA DESTINADOS A LA IMPRENTA DEL ORGANISMO AUTÓNOMO BOLETÍN OFICIAL DE LA COMUNIDAD DE MADRID. [ted:372056-2023](https://ted.europa.eu/en/notice/-/detail/372056-2023)
- **Saw** 2024-01-16: GENERALITAT DE CATALUNYA, Servicios de impresión, custodia y distribución para las pruebas de acceso a la universidad y las pruebas de aptitud personal para las convocatorias d | Estimated timing for further notices: Cuarto trimestre de 2025. | parsed window 2025-10-01..2025-12-31 (quarter) (28579-2024). [source](https://ted.europa.eu/en/notice/-/detail/28579-2024)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2026-02-13.  
  **Happened** 2025-12-17, 701 days later: Generalitat de Catalunya, Servicios de impresión, custodia y distribución para las pruebas de acceso a la universidad y las pruebas de aptitud personal para las convocatorias de 2026.. [ted:837863-2025](https://ted.europa.eu/en/notice/-/detail/837863-2025)

Signals with no tender (false alarms): 2023-01-04 Ayuntamiento de Barcelona - Districte de Nou Barris (5525-2023); 2021-04-26 Fundació del Gran Teatre del Liceu (206213-2021); 2021-11-26 AJUNTAMENT DE SANTA MARIA DE PALAUTORDERA (602820-2021).
Tenders with no signal (misses): [ted:824639-2026](https://ted.europa.eu/en/notice/-/detail/824639-2026) 2026-11-27; [ted:825334-2026](https://ted.europa.eu/en/notice/-/detail/825334-2026) 2026-11-27; [ted:826072-2026](https://ted.europa.eu/en/notice/-/detail/826072-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
