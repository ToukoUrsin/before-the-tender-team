# PROVEN: Peru: investment code (CUI) declared viable, then a SEACE procedure under the same CUI

**Idea.** Every public investment in Peru gets a CUI when it is approved; SEACE procedures carry the CUI as their budget project.
**Rule.** If an investment is declared viable or approved in the MEF investment bank under a CUI, expect a SEACE procedure carrying that CUI as its budget project within 730 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** MEF Peru, Banco de Inversiones open data (DETALLE_INVERSIONES.csv)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 94027 in the file, 46525 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 29%: 13379 of 46525 (95% interval 28% to 29%) |
| Baseline 1: same organisations, random days away from the signal's own window | 55% (organisation level; after the signal: 99%; n=41753) |
| Baseline 2: matched organisations without the signal | 97% (220 control organisations) |
| Same organisations, same length of time just before the signal | 94% |
| Lift over random days | 1.79 (95% interval 1.77 to 1.80) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.02 (95% interval 1.02 to 1.02) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 34 of 23570 codes ever seen in a notice |
| Lead time (signal to tender) | median 247.0 days; middle half 127.0 to 438.0; 98% at least 30 days ahead (n=13379) |
| Real tenders in scope | 132125; caught 38590 (29%); missed 93535 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 66691 | 19% (12823) | 17% (23031 of 132125) | 1.83 |
| balanced | 730 | 46525 | 29% (13379) | 29% (38590 of 132125) | 1.79 |
| wide | 1000 | 32006 | 32% (10357) | 34% (44766 of 132125) | 1.68 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 46525 scoreable signals (need 30)
- PASS **hit rate**: 29%, 95% interval 28% to 29% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 34 of 23570 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.79 (95% interval 1.77 to 1.80) over a baseline of 55%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 94027 of 94027 dates are estimates; scored 7 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0.1% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 247.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-01-23: before 28% (9253 of 32569), after 30% (4126 of 13956)

## Leakage
- Signals with any linked tender: 23570. Tender on or before the signal (and none after): 24. Same procedure as the signal: 0. Share not ahead: 0.1%.
- Hits inside 7 days: 25 (0.2%). Signals dated by an archive copy or an estimate: 94027. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 23570; already in a notice on or before the signal date: 34; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2024-01-23: before 28% (9253 of 32569), after 30% (4126 of 13956). Holds.

## Organisations
- 1980 organisations in the signals, 1900 found as buyers in the corpus (1506 exact name, 251 by name inside name, 143 by key words, 0 by national id); 80 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-07-28: MUNICIPALIDAD DISTRITAL DE EL PORVENIR, REPARACION DE PISTA EN EL(LA) CALLE SANTA CLARA TRAMO DESDE AVENIDA SÁNCHEZ CARRIÓN HASTA LA AVENIDA REVOLUCION, DISTRITO DE EL PORVENIR, PROVINCIA TRUJILLO, DEPARTAMENTO LA LIBERTAD (PE-CUI-2557627). [source](https://fs.datosabiertos.mef.gob.pe/datastorefiles/DETALLE_INVERSIONES.csv)  
  **Predicted** If an investment is declared viable or approved in the MEF investment bank under a CUI, expect a SEACE procedure carrying that CUI as its budget project within 730 days. Window closes 2024-07-27.  
  **Happened** 2022-10-03, 67 days later: MUNICIPALIDAD DISTRITAL DE EL PORVENIR - TRUJILLO, AS-SM-12-2022-MDEP/CS-OBRAS-1. [ocds-dgv273-seacev3-2022-1192-43](https://contratacionesabiertas.oece.gob.pe/proceso/ocds-dgv273-seacev3-2022-1192-43)
- **Saw** 2022-08-25: MUNICIPALIDAD DISTRITAL DE JANGAS, MEJORAMIENTO DEL SERVICIO DE AGUA A NIVEL PARCELARIO CON UN SISTEMA DE RIEGO TECNIFICADO EN EL SECTOR JUPEPAMPA DEL CASERIO CAHUISH DEL DISTRITO DE JANGAS - PROVINCIA DE HUARAZ - DEPARTAMENTO DE ANCAS (PE-CUI-2558551). [source](https://fs.datosabiertos.mef.gob.pe/datastorefiles/DETALLE_INVERSIONES.csv)  
  **Predicted** If an investment is declared viable or approved in the MEF investment bank under a CUI, expect a SEACE procedure carrying that CUI as its budget project within 730 days. Window closes 2024-08-24.  
  **Happened** 2023-11-06, 438 days later: MUNICIPALIDAD DISTRITAL DE JANGAS, AS-SM-6-2023-MDJ-CS-1. [ocds-dgv273-seacev3-978150](https://contratacionesabiertas.oece.gob.pe/proceso/ocds-dgv273-seacev3-978150)
- **Saw** 2023-08-15: GOBIERNO REGIONAL CAJAMARCA, CREACION DEL SERVICIO DE TRANSITABILIDAD VIAL INTERURBANA EN EL PUENTE VEHICULAR EN LA VÍA CA-710 (EMP. CA-709 DAMIANA BAJA) DISTRITO DE SANTA ROSA DE LA PROVINCIA DE JAEN Y DISTRITO DE HUARANGO DE LA (PE-CUI-2606489). [source](https://fs.datosabiertos.mef.gob.pe/datastorefiles/DETALLE_INVERSIONES.csv)  
  **Predicted** If an investment is declared viable or approved in the MEF investment bank under a CUI, expect a SEACE procedure carrying that CUI as its budget project within 730 days. Window closes 2025-08-14.  
  **Happened** 2025-03-28, 591 days later: GOBIERNO REGIONAL DE CAJAMARCA - GERENCIA SUB REGIONAL JAEN, AS-SM-1-2025-GR.CAJ-GSRJ-1. [ocds-dgv273-seacev3-2025-10433-1](https://contratacionesabiertas.oece.gob.pe/proceso/ocds-dgv273-seacev3-2025-10433-1)
- **Saw** 2024-03-25: MUNICIPALIDAD DISTRITAL DE ICHUÑA, RENOVACION DE PUENTE EN EL(LA) CAMINO VECINAL S/C (PUENTE CHAJE), TRAYECTORIA: EMP. MO-546 (CHAJE) - EMP. R ¿ 180201 (CUTURI) EN LA LOCALIDAD DE CHAJE DISTRITO DE ICHUÑA, PROVINCIA GENERAL SANCHEZ CER (PE-CUI-2640958). [source](https://fs.datosabiertos.mef.gob.pe/datastorefiles/DETALLE_INVERSIONES.csv)  
  **Predicted** If an investment is declared viable or approved in the MEF investment bank under a CUI, expect a SEACE procedure carrying that CUI as its budget project within 730 days. Window closes 2026-03-25.  
  **Happened** 2024-11-27, 247 days later: MUNICIPALIDAD DISTRITAL DE ICHUÑA, AS-SM-8-2024-MDI/CS-1. [ocds-dgv273-seacev3-2024-1545-14](https://contratacionesabiertas.oece.gob.pe/proceso/ocds-dgv273-seacev3-2024-1545-14)
- **Saw** 2024-06-24: GOBIERNO REGIONAL LA LIBERTAD, ADQUISICION DE AMBULANCIA RURAL EN EL(LA) EL SAUCO EN EL CENTRO POBLADO EL SAUCO, DISTRITO DE QUIRUVILCA, PROVINCIA SANTIAGO DE CHUCO, DEPARTAMENTO LA LIBERTAD (PE-CUI-2645765). [source](https://fs.datosabiertos.mef.gob.pe/datastorefiles/DETALLE_INVERSIONES.csv)  
  **Predicted** If an investment is declared viable or approved in the MEF investment bank under a CUI, expect a SEACE procedure carrying that CUI as its budget project within 730 days. Window closes 2026-06-24.  
  **Happened** 2024-10-29, 127 days later: GOBIERNO REGIONAL DE LA LIBERTAD - DIRECCIÓN REGIONAL DE SALUD LA LIBERTAD, LP-SM-18-2024-GERESA/LL-1. [ocds-dgv273-seacev3-2024-10502-133](https://contratacionesabiertas.oece.gob.pe/proceso/ocds-dgv273-seacev3-2024-10502-133)

Signals with no tender (false alarms): 2022-01-11 SEGURO SOCIAL DE SALUD DEL PERÚ - ESSALUD (PE-CUI-2539568); 2023-05-23 MUNICIPALIDAD DISTRITAL DE ACORA (PE-CUI-2594228); 2024-01-02 MUNICIPALIDAD DISTRITAL DE GREGORIO PITA (PE-CUI-2599362).
Tenders with no signal (misses): [ocds-dgv273-seacev3-1249728](https://contratacionesabiertas.oece.gob.pe/proceso/ocds-dgv273-seacev3-1249728) 2026-10-02; [ocds-dgv273-seacev3-1254158](https://contratacionesabiertas.oece.gob.pe/proceso/ocds-dgv273-seacev3-1254158) 2026-10-02; [ocds-dgv273-seacev3-1254218](https://contratacionesabiertas.oece.gob.pe/proceso/ocds-dgv273-seacev3-1254218) 2026-10-02.

Corpus: 4,720,359 notices (2,120,847 calls), 2015-06-25 to 2026-10-02; plus lab/corpus_extra/w4ca-pe-cui.jsonl (162156 tenders). Thresholds: lab/bench.py, top of file.
