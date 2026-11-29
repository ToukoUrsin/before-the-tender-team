# PROVEN: TED prior notices with a planned date: ESP

**Idea.** A prior information notice in the new TED forms can carry the planned publication date of the contract notice. Almost nobody reads that field. If buyers keep it, a supplier knows the month of the call from the day of the prior notice.
**Rule.** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TED search API, field future-notice (eForms BT-127, planned date of the future contract notice) on planning notices

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 3634 in the file, 3267 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 64%: 2080 of 3267 (95% interval 62% to 65%) |
| Baseline 1: same organisations, random days away from the signal's own window | 38% (organisation level; after the signal: 64%; n=3267) |
| Baseline 2: matched organisations without the signal | 11% (669 control organisations) |
| Same organisations, same length of time just before the signal | 42% |
| Lift over random days | 1.69 (95% interval 1.61 to 1.78) |
| Lift over matched organisations | 5.60 (95% interval 5.07 to 6.19) |
| Lead time (signal to tender) | median 63.0 days; middle half 27.0 to 115.2; 74% at least 30 days ahead (n=2080) |
| Real tenders in scope | 16620; caught 2657 (16%); missed 13963 |
| Of those in Viran's dataset | 119 in scope, 9 caught |

## What to tune: how far from the planned date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 3462 | 50% (1748) | 11% (1879 of 16620) | 1.64 |
| balanced | 90 | 3267 | 64% (2080) | 16% (2657 of 16620) | 1.69 |
| wide | 270 | 2755 | 75% (2078) | 21% (3571 of 16620) | 1.52 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 3267 scoreable signals (need 30)
- PASS **hit rate**: 64%, 95% interval 62% to 65% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 1.69 (95% interval 1.61 to 1.78) over a baseline of 38%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 5.60 (95% interval 5.07 to 6.19) over a baseline of 11%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 63.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-05-12: before 63% (1435 of 2288), after 66% (645 of 979)

## Leakage
- Signals with any linked tender: 2662. Tender on or before the signal (and none after): 25. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 100 (4.8%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 3634.

## Out of time
- cut 2025-05-12: before 63% (1435 of 2288), after 66% (645 of 979). Holds.

## Organisations
- 409 organisations in the signals, 409 found as buyers in the corpus (149 exact name, 0 by name inside name, 0 by key words, 260 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-02-28: Administrador de Infraestructuras Ferroviarias, Spain – Railway signalling works – Ejecución de la obra para la renovación de las instalaciones de seguridad de la línea 700 entre miranda de Ebro y Lodosa | planned date of the contract notice (BT-127): 2024-12-31 | notice type pin-only (121160-2024). [source](https://ted.europa.eu/en/notice/-/detail/121160-2024)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2025-03-31.  
  **Happened** 2024-10-09, 224 days later: Administrador de Infraestructuras Ferroviarias, Redacción de proyecto constructivo y ejecución de las obras para la supresión de bloqueo telefónico entre Ribadeo y Cudillero. [ted:606848-2024](https://ted.europa.eu/en/notice/-/detail/606848-2024)
- **Saw** 2024-12-02: SALUT SANT JOAN DE REUS - BAIX CAMP, Spain – Office-support services – Servicios auxiliares de control para el Hospital Universitari Sant Joan de Reus y centros de atención primaria de la EDP SSJRBC | planned date of the contract notice (BT-127): 2024-12-09 | notice type pin-only (731806-2024). [source](https://ted.europa.eu/en/notice/-/detail/731806-2024)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2025-03-09.  
  **Happened** 2025-02-03, 63 days later: SALUT SANT JOAN DE REUS - BAIX CAMP, Servicios auxiliares de control para el Hospital Universitari Sant Joan de Reus y centros de atención primaria de la EDP SSJRBC. [ted:73584-2025](https://ted.europa.eu/en/notice/-/detail/73584-2025)
- **Saw** 2025-02-11: SALUT SANT JOAN DE REUS - BAIX CAMP, Spain – Restaurant and food-serving services – Servicio de cocina y concesión de servicios de la cafetería y máquinas expendedoras del Hospital Universitario Sant Joan de Reus | planned date of the contract notice (BT-127): 2025-02-24 | notice type pin-only (91649-2025). [source](https://ted.europa.eu/en/notice/-/detail/91649-2025)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2025-05-25.  
  **Happened** 2025-02-24, 13 days later: SALUT SANT JOAN DE REUS - BAIX CAMP, Servicio de cocina y concesión de servicios de la cafetería y máquinas expendedoras del Hospital Universitario Sant Joan de Reus. [ted:122706-2025](https://ted.europa.eu/en/notice/-/detail/122706-2025)
- **Saw** 2026-02-06: Institut Català de la Salut (ICS), Spain – Artificial parts of the body – Implantes quirúrgicos de traumatología: cadera | planned date of the contract notice (BT-127): 2026-04-01 | notice type pin-rtl (87922-2026). [source](https://ted.europa.eu/en/notice/-/detail/87922-2026)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2026-06-30.  
  **Happened** 2026-03-05, 27 days later: Institut Català de la Salut, CS/CC00/1101463976/26/AMUP: subministrament agregat d'implants quirúrgics neurològics (complementari). [ted:153292-2026](https://ted.europa.eu/en/notice/-/detail/153292-2026)
- **Saw** 2026-04-24: Consejería de Economía, Hacienda y Empleo. Comunidad de Madrid, Spain – Custom software development services – Desarrollo, implantación y mantenimiento de una plataforma digital de traspaso y relevo de negocios y empresas de la Comunidad de Madrid | planned date of the contract notice (BT-127): 2026-05-28 | notice type pin-rtl (283625-2026). [source](https://ted.europa.eu/en/notice/-/detail/283625-2026)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2026-08-26.  
  **Happened** 2026-08-17, 115 days later: Consejería de Economía, Hacienda y Empleo. Comunidad de Madrid, Desarrollo, implantación y mantenimiento de una plataforma digital de traspaso y relevo de negocios en la Comunidad de Madrid. [ted:566656-2026](https://ted.europa.eu/en/notice/-/detail/566656-2026)

Signals with no tender (false alarms): 2023-11-03 Ayuntamiento de Gernika-Lumo - Ayuntamiento de Gernika-Lumo (671200-2023); 2024-05-27 Ayuntamiento de Granada (310122-2024); 2025-03-18 Ayuntamiento de Donostia/San Sebastián - Ayuntamiento de Donostia/San Sebastián (174098-2025).
Tenders with no signal (misses): [ted:824639-2026](https://ted.europa.eu/en/notice/-/detail/824639-2026) 2026-11-27; [ted:824701-2026](https://ted.europa.eu/en/notice/-/detail/824701-2026) 2026-11-27; [ted:824774-2026](https://ted.europa.eu/en/notice/-/detail/824774-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
