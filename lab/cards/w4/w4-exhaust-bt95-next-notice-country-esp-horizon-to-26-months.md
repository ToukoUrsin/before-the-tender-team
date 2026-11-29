# PARTIAL: TED next-notice field, buyers in ESP (stated date at most 26 months ahead)

**Idea.** When a buyer writes in its own tender notice when the next call for the same thing will be published, the next call comes then.
**Rule.** If a buyer's notice states that the next call comes within 26 months, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED notices 2021 to 2026: the old form field 'Estimated timing for further notices to be published' (recurrent procurement, section VI.1) and its eForms successor BT-95 (RecurringProcurementDescription)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.36 (95% interval 1.06 to 1.75) over a baseline of 24%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 309 in the file, 309 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 33%: 102 of 309 (95% interval 28% to 38%) |
| Baseline 1: same organisations, random days away from the signal's own window | 24% (organisation level; after the signal: 33%; n=309) |
| Baseline 2: matched organisations without the signal | 8.2% (483 control organisations) |
| Same organisations, same length of time just before the signal | 29% |
| Lift over random days | 1.36 (95% interval 1.06 to 1.75) |
| Lift over matched organisations | 3.96 (95% interval 2.65 to 5.91) |
| Lead time (signal to tender) | median 656.5 days; middle half 283.2 to 726.5; 98% at least 30 days ahead (n=102) |
| Real tenders in scope | 12351; caught 215 (1.7%); missed 12136 |
| Of those in Viran's dataset | 28 in scope, 0 caught |

## What to tune: how far from the stated date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 309 | 23% (72) | 1.1% (139 of 12351) | 1.23 |
| balanced | 90 | 309 | 33% (102) | 1.7% (215 of 12351) | 1.36 |
| wide | 270 | 309 | 47% (144) | 3.1% (382 of 12351) | 1.32 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 309 scoreable signals (need 30)
- PASS **hit rate**: 33%, 95% interval 28% to 38% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.36 (95% interval 1.06 to 1.75) over a baseline of 24%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 3.96 (95% interval 2.65 to 5.91) over a baseline of 8.2%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 656.5 days (need 30)
- PASS **holds after the cut date**: cut 2023-05-26: before 31% (67 of 216), after 38% (35 of 93)

## Leakage
- Signals with any linked tender: 163. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (1.0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 309.

## Out of time
- cut 2023-05-26: before 31% (67 of 216), after 38% (35 of 93). Holds.

## Organisations
- 159 organisations in the signals, 159 found as buyers in the corpus (48 exact name, 0 by name inside name, 0 by key words, 111 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-04-12: Sociedad Andaluza para el Desarrollo de las Telecomunicaciones, S.A., SERVICIO DE LIMPIEZA PARA LAS INSTALACIONES DE SANDETEL (EXPT21-00199) | Estimated timing for further notices: Dentro de 24 meses más | parsed window 2024-01-12..2024-07-12 (relative) (192451-2022). [source](https://ted.europa.eu/en/notice/-/detail/192451-2022)  
  **Predicted** If a buyer's notice states that the next call comes within 26 months, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2024-07-11.  
  **Happened** 2024-05-23, 772 days later: Sociedad Andaluza para el Desarrollo de las Telecomunicaciones, S.A., Servicio de limpieza oficinas y centro de proceso de datos de Sandetel (EXPT24-00007). [ted:304480-2024](https://ted.europa.eu/en/notice/-/detail/304480-2024)
- **Saw** 2022-08-03: Aeroports Públics de Catalunya, SLU, Servicio de vigilancia y seguridad de los aeropuertos de Lleida-Alguaire y de Andorra-La Seu d'Urgell | Estimated timing for further notices: Julio 2024 | parsed window 2024-07-01..2024-07-31 (month) (423919-2022). [source](https://ted.europa.eu/en/notice/-/detail/423919-2022)  
  **Predicted** If a buyer's notice states that the next call comes within 26 months, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2024-10-14.  
  **Happened** 2024-07-25, 722 days later: AEROPORTS PÚBLICS DE CATALUNYA SLU, Servicio de vigilancia y seguridad de los aeropuertos de Lleida-Alguaire y de Andorra-La Seu d'Urgell. [ted:445958-2024](https://ted.europa.eu/en/notice/-/detail/445958-2024)
- **Saw** 2023-02-01: DEPARTAMENTO DE ACCIÓN CLIMÁTICA, ALIMENTACIÓN Y AGENDA RURAL DE LA GENERALIDAD DE CATALUÑA, Suministro y distribución de frutas y hortalizas y de leche líquida UHT a centros educativos de la comunidad autónoma de Cataluña durante el curso 202 | Estimated timing for further notices: Septiembre 2023 | parsed window 2023-09-01..2023-09-30 (month) (67088-2023). [source](https://ted.europa.eu/en/notice/-/detail/67088-2023)  
  **Predicted** If a buyer's notice states that the next call comes within 26 months, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2023-12-14.  
  **Happened** 2023-11-10, 282 days later: DEPARTAMENTO DE ACCIÓN CLIMÁTICA, ALIMENTACIÓN Y AGENDA RURAL DE LA GENERALIDAD DE CATALUÑA, Suministro y distribución de frutas y hortalizas y de leche líquida UHT a centros educativos de la comunidad autónoma de Cataluña, en el marco de los Programas Escolares de la Unión Europea.. [ted:681355-2023](https://ted.europa.eu/en/notice/-/detail/681355-2023)
- **Saw** 2023-07-07: HOSPITAL UNIVERSITARIO INFANTA LEONOR, Adquisición de productos de celulosa, aseo, bolsas de plástico, paños y pijamas desechables quirúrgicos para el Hospital Universitario Infanta Leonor  | Estimated timing for further notices: 24 meses. | parsed window 2025-04-07..2025-10-07 (relative) (410363-2023). [source](https://ted.europa.eu/en/notice/-/detail/410363-2023)  
  **Predicted** If a buyer's notice states that the next call comes within 26 months, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2025-10-05.  
  **Happened** 2025-04-23, 656 days later: Hospital Universitario Infanta Leonor, Adquisición de neceseres de acogida, bolsa de pertenencias de paciente y otros materiales de cuidado personal para el Hospital Universitario Infanta Leonor (10 lotes). [ted:260357-2025](https://ted.europa.eu/en/notice/-/detail/260357-2025)
- **Saw** 2023-10-11: Intendente de Rota, A.M. Mantenimiento y reparación de equipos de calentamiento de agua sanitaria y precalentamiento de aceite a bordo, instalados en buques de Armada apo | Estimated timing for further notices: 6 meses | parsed window 2024-01-11..2024-07-11 (relative) (613732-2023). [source](https://ted.europa.eu/en/notice/-/detail/613732-2023)  
  **Predicted** If a buyer's notice states that the next call comes within 26 months, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2024-07-10.  
  **Happened** 2024-01-15, 96 days later: Intendente de Rota, AM. Mantenimiento y reparación de los teleniveles instalados en los buques tipo LPD y LHD. [ted:25601-2024](https://ted.europa.eu/en/notice/-/detail/25601-2024)

Signals with no tender (false alarms): 2023-01-30 Renfe Fabricación y Mantenimiento Sociedad Mercantil Estatal S.A. - GERENCIA DE ÁREA DE APROVISIONAMIENTO, CONTRATACION Y LOGISTICA (58457-2023); 2023-11-03 BARCELONA CICLE DE L' AIGUA, S.A. (668391-2023); 2021-11-09 HOSPITAL UNIVERSITARIO JOSE GERMAIN (570737-2021).
Tenders with no signal (misses): [ted:824639-2026](https://ted.europa.eu/en/notice/-/detail/824639-2026) 2026-11-27; [ted:825803-2026](https://ted.europa.eu/en/notice/-/detail/825803-2026) 2026-11-27; [ted:826706-2026](https://ted.europa.eu/en/notice/-/detail/826706-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
