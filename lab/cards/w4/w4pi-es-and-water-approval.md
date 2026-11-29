# PARTIAL: Andalusia: regional water project approved after public display (BOJA)

**Idea.** A regional water or road project must be put on public display (project, list of affected land) and approved before its works can be tendered; the notices are in the regional gazette months to years before the works call.
**Rule.** If the BOJA publishes that the Andalusian water directorate has approved a construction project after public display, expect a works tender from the regional water bodies that names the same town(s) within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Boletín Oficial de la Junta de Andalucía (BOJA), section 5.2 (other official notices), every issue read from the public issue pages

**Verdict: PARTIAL.** fails: enough signals (18 scoreable signals (need 30)); fails: holds after the cut date (cut 2023-08-07: before 83% (10 of 12), after 17% (1 of 6); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 21 in the file, 18 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 61%: 11 of 18 (95% interval 39% to 80%) |
| Baseline 1: same organisations, random days away from the signal's own window | 7.5% (organisation level; after the signal: 61%; n=18) |
| Baseline 2: matched organisations without the signal | 1.1% (5 control organisations) |
| Same organisations, same length of time just before the signal | 11% |
| Lift over random days | 6.19 (95% interval 1.51 to 25.41) |
| Lift over matched organisations | 16.43 (95% interval 1.60 to 168.45) |
| Lead time (signal to tender) | median 311.0 days; middle half 170.0 to 346.0; 100% at least 30 days ahead (n=11) |
| Real tenders in scope | 280; caught 9 (3.2%); missed 271 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 19 | 42% (8) | 1.8% (5 of 280) | 8.85 |
| balanced | 730 | 18 | 61% (11) | 3.2% (9 of 280) | 6.19 |
| wide | 1095 | 13 | 77% (10) | 3.2% (9 of 280) | 3.71 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 18 scoreable signals (need 30)
- PASS **hit rate**: 61%, 95% interval 39% to 80% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 6.19 (95% interval 1.51 to 25.41) over a baseline of 7.5%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 16.43 (95% interval 1.60 to 168.45) over a baseline of 1.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 311.0 days (need 30)
- FAIL **holds after the cut date**: cut 2023-08-07: before 83% (10 of 12), after 17% (1 of 6); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 11. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-08-07: before 83% (10 of 12), after 17% (1 of 6); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 1 organisations in the signals, 1 found as buyers in the corpus (1 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-01-03: Junta de Andalucía: administración del agua (Dirección General de Infraestructuras del Agua y organismos de la consejería de agua), Anuncio de 24 de diciembre de 2021, de la Delegación Territorial de Agricultura, Ganadería y Pesca en Jaén, por el que se publica la Resolución de la Dirección General de Infraestructuras del Agua de 20 de diciembre de 2021, por l | Proyecto: Proyecto de Construcción de la EDAR y agrupación de verti (BOJA-2022-1-37). [source](https://www.juntadeandalucia.es/boja/2022/1/37)  
  **Predicted** If the BOJA publishes that the Andalusian water directorate has approved a construction project after public display, expect a works tender from the regional water bodies that names the same town(s) within 730 days. Window closes 2024-01-03.  
  **Happened** 2022-11-25, 326 days later: Consejería de Agricultura, Pesca, Agua y Desarrollo Rural. Dirección General de Infraestructuras del Agua., OBRAS DE DEPURACIÓN EN VARIOS MUNICIPIOS DE LA PROVINCIA DE JAÉN. [ted:655119-2022](https://ted.europa.eu/en/notice/-/detail/655119-2022)
- **Saw** 2022-08-24: Junta de Andalucía: administración del agua (Dirección General de Infraestructuras del Agua y organismos de la consejería de agua), Anuncio de 12 de agosto de 2022, de la Delegación Territorial de Agricultura, Ganadería y Pesca en Jaén, por el que se publica la Resolución de la Dirección General de Infraestructuras del Agua, de 9 de agosto de 2022, por la que  | Proyecto: proyecto de agrupación de vertidos y EDAR de Escañuela (J (BOJA-2022-162-28). [source](https://www.juntadeandalucia.es/boja/2022/162/28)  
  **Predicted** If the BOJA publishes that the Andalusian water directorate has approved a construction project after public display, expect a works tender from the regional water bodies that names the same town(s) within 730 days. Window closes 2024-08-23.  
  **Happened** 2023-01-13, 142 days later: Consejería de Agricultura, Pesca, Agua y Desarrollo Rural. Dirección General de Infraestructuras del Agua., OBRAS DE DEPURACIÓN EN LOS MUNICIPIOS DE ESCAÑUELA, MONTIZÓN Y BEGÍJAR-LUPIÓN (JAÉN). [ted:20386-2023](https://ted.europa.eu/en/notice/-/detail/20386-2023)
- **Saw** 2022-09-22: Junta de Andalucía: administración del agua (Dirección General de Infraestructuras del Agua y organismos de la consejería de agua), Anuncio de 19 de septiembre de 2022, de la Delegación Territorial de Agricultura, Pesca, Agua y Desarrollo Rural en Jaén, por el que se publica la Resolución de la Dirección General de Infraestructuras del Agua de 9 de septiembre  | Proyecto: proyecto de agrupación de vertidos y EDAR de Montizón y s (BOJA-2022-183-47). [source](https://www.juntadeandalucia.es/boja/2022/183/47)  
  **Predicted** If the BOJA publishes that the Andalusian water directorate has approved a construction project after public display, expect a works tender from the regional water bodies that names the same town(s) within 730 days. Window closes 2024-09-21.  
  **Happened** 2023-01-13, 113 days later: Consejería de Agricultura, Pesca, Agua y Desarrollo Rural. Dirección General de Infraestructuras del Agua., OBRAS DE DEPURACIÓN EN LOS MUNICIPIOS DE ESCAÑUELA, MONTIZÓN Y BEGÍJAR-LUPIÓN (JAÉN). [ted:20386-2023](https://ted.europa.eu/en/notice/-/detail/20386-2023)
- **Saw** 2023-04-18: Junta de Andalucía: administración del agua (Dirección General de Infraestructuras del Agua y organismos de la consejería de agua), Anuncio de 13 de abril de 2023, de la Delegación Territorial de Agricultura, Pesca, Agua y Desarrollo Rural en Jaén, por el que se publica la Resolución de la Dirección General de Infraestructuras del Agua de 16 de marzo de 2023,  | Proyecto: proyecto de construcción de EDAR en el municipio de Cárch (BOJA-2023-72-45). [source](https://www.juntadeandalucia.es/boja/2023/72/45)  
  **Predicted** If the BOJA publishes that the Andalusian water directorate has approved a construction project after public display, expect a works tender from the regional water bodies that names the same town(s) within 730 days. Window closes 2025-04-17.  
  **Happened** 2024-02-23, 311 days later: Junta de Andalucía: administración del agua (Dirección General de Infraestructuras del Agua y organismos de la consejería de agua), obras de depuración de cárcheles y arroyo del ojanco (jaén). [junta-and:CONTR-2023-0000491434](https://www.juntadeandalucia.es/haciendayadministracionpublica/apl/pdc_sirec/perfiles-licitaciones/detalle-licitacion.jsf?idExpediente=650517)
- **Saw** 2023-06-09: Junta de Andalucía: administración del agua (Dirección General de Infraestructuras del Agua y organismos de la consejería de agua), Anuncio de 5 de junio de 2023, de la Delegación Territorial de Agricultura, Pesca, Agua y Desarrollo Rural en Jaén, por el que se publica la Resolución de la Dirección General de Infraestructuras del Agua de 29 de mayo de 2023 por | Proyecto: proyecto de construcción de «EDAR en el municipio de Torr (BOJA-2023-109-26). [source](https://www.juntadeandalucia.es/boja/2023/109/26)  
  **Predicted** If the BOJA publishes that the Andalusian water directorate has approved a construction project after public display, expect a works tender from the regional water bodies that names the same town(s) within 730 days. Window closes 2025-06-08.  
  **Happened** 2024-08-29, 447 days later: Junta de Andalucía: administración del agua (Dirección General de Infraestructuras del Agua y organismos de la consejería de agua), obras de depuración en montejícar (granada) y torres (jaén ). [junta-and:CONTR-2023-0000896908](https://www.juntadeandalucia.es/haciendayadministracionpublica/apl/pdc_sirec/perfiles-licitaciones/detalle-licitacion.jsf?idExpediente=711596)

Signals with no tender (false alarms): 2022-01-13 Junta de Andalucía: administración del agua (Dirección General de Infraestructuras del Agua y organismos de la consejería de agua) (BOJA-2022-8-40); 2023-11-16 Junta de Andalucía: administración del agua (Dirección General de Infraestructuras del Agua y organismos de la consejería de agua) (BOJA-2023-220-46); 2023-12-18 Junta de Andalucía: administración del agua (Dirección General de Infraestructuras del Agua y organismos de la consejería de agua) (BOJA-2023-240-57).
Tenders with no signal (misses): [ted:814673-2026](https://ted.europa.eu/en/notice/-/detail/814673-2026) 2026-11-24; [junta-and:CONTR-2026-0000344225](https://www.juntadeandalucia.es/haciendayadministracionpublica/apl/pdc_sirec/perfiles-licitaciones/detalle-licitacion.jsf?idExpediente=1039175) 2026-11-24; [ted:808167-2026](https://ted.europa.eu/en/notice/-/detail/808167-2026) 2026-11-20.

Corpus: 4,720,359 notices (2,120,847 calls), 2017-04-17 to 2026-11-26; plus lab/corpus_extra/w4pi-es-and-junta-works.jsonl (696 tenders). Thresholds: lab/bench.py, top of file.
