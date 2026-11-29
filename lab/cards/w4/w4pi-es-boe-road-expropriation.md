# PARTIAL: Spain: expropriation notices for a state road project (project key)

**Idea.** When land for a state road project is being expropriated (owners called to sign the occupation records), the works tender quoting the same key is close or already out.
**Rule.** If a BOE section V-B notice calls the owners for expropriation (actas previas a la ocupación, relación de bienes y derechos) for a state road project and prints its project key (Clave), expect a tender quoting the same key within 365 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** Boletín Oficial del Estado, section V-B (open data API, daily summaries)

**Verdict: PARTIAL.** fails: the code is not in tenders before the signal (53 of 98 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.00 (95% interval 0.99 to 1.01) over a baseline of 100%; need 1.5 with the lower end above 1.2); fails: signal really ahead of the tender (43% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%))

| | |
|---|---|
| Signals | 171 in the file, 147 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 33%: 48 of 147 (95% interval 26% to 41%) |
| Baseline 1: same organisations, random days away from the signal's own window | 100% (organisation level; after the signal: 100%; n=147) |
| Baseline 2: matched organisations without the signal | 98% (5 control organisations) |
| Same organisations, same length of time just before the signal | 100% |
| Lift over random days | 1.00 (95% interval 0.99 to 1.01) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.02 (95% interval 0.99 to 1.04) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 55 of 103 codes ever seen in a notice |
| Lead time (signal to tender) | median 45.0 days; middle half 29.5 to 115.5; 75% at least 30 days ahead (n=48) |
| Real tenders in scope | 2036; caught 101 (5.0%); missed 1935 |
| Of those in Viran's dataset | 2 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 160 | 27% (43) | 4.0% (82 of 2036) | 1.00 |
| balanced | 365 | 147 | 33% (48) | 5.0% (101 of 2036) | 1.00 |
| wide | 730 | 117 | 37% (43) | 5.5% (111 of 2036) | 1.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 147 scoreable signals (need 30)
- PASS **hit rate**: 33%, 95% interval 26% to 41% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 53 of 98 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.00 (95% interval 0.99 to 1.01) over a baseline of 100%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- FAIL **signal really ahead of the tender**: 43% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 45.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-04-18: before 33% (34 of 103), after 32% (14 of 44)

## Leakage
- Signals with any linked tender: 98. Tender on or before the signal (and none after): 42. Same procedure as the signal: 0. Share not ahead: 43%.
- Hits inside 7 days: 3 (6.2%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 103; already in a notice on or before the signal date: 55; only ever in awards, direct awards or prior notices (no call): 5.

## Out of time
- cut 2024-04-18: before 33% (34 of 103), after 32% (14 of 44). Holds.

## Organisations
- 18 organisations in the signals, 18 found as buyers in the corpus (0 exact name, 0 by name inside name, 0 by key words, 18 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-04-09: Dirección General de Carreteras, Resolución de la Demarcación de Carreteras del Estado en Andalucía Oriental, relativa al expediente de expropiación forzosa de los bienes y derechos afectados por las obras del Proyecto de Trazado: "Actuaciones de Mejora en los Enlaces AP-46 con MA-20 y AP-46 con MA-3404", en los (15-MA-4950). [source](https://www.boe.es/diario_boe/txt.php?id=BOE-B-2021-16966)  
  **Predicted** If a BOE section V-B notice calls the owners for expropriation (actas previas a la ocupación, relación de bienes y derechos) for a state road project and prints its project key (Clave), expect a tender quoting the same key within 365 days. Window closes 2022-04-09.  
  **Happened** 2021-07-30, 112 days later: Dirección General de Carreteras, 30.339/21-6; AT-MA-4950 — Inspección y control durante la ejecución de las obras en régimen de concesión: 15-MA-4950 — Actuaciones de mejora en los enlaces AP-46 con MA-20 y AP-46 con MA-3404. Provincia de Málaga. [ted:387435-2021](https://ted.europa.eu/en/notice/-/detail/387435-2021)
- **Saw** 2021-04-20: Dirección General de Carreteras, Anuncio de la Demarcación de Carreteras del Estado en Cantabria por el que se publica la Información Pública previa a la declaración de urgente ocupación de los bienes y derechos afectados por la ejecución del proyecto de construcción "Mejora de la Plataforma y tratamiento ambien (20-S-5930.A). [source](https://www.boe.es/diario_boe/txt.php?id=BOE-B-2021-19134)  
  **Predicted** If a BOE section V-B notice calls the owners for expropriation (actas previas a la ocupación, relación de bienes y derechos) for a state road project and prints its project key (Clave), expect a tender quoting the same key within 365 days. Window closes 2022-04-20.  
  **Happened** 2021-04-28, 8 days later: Dirección General de Carreteras, 20-S-5930.A; 54.93/21 — Mejora de la plataforma y tratamiento ambiental de N-621 de León a Santander por Potes. Tramo: Castro-Cillórigo-Panes. Desfiladero de la Hermida, provincias Cantabria y Asturias. [ted:210266-2021](https://ted.europa.eu/en/notice/-/detail/210266-2021)
- **Saw** 2021-06-28: Dirección General de Carreteras, Resolución de la Demarcación de Carreteras del Estado en Andalucía Oriental relativa al expediente de expropiación forzosa de los bienes y derechos afectados por las obras de ejecución del proyecto de construcción "Remodelación del Enlace entre la Autovía del Mediterráneo (E-15/A (15-AL-3340). [source](https://www.boe.es/diario_boe/txt.php?id=BOE-B-2021-31327)  
  **Predicted** If a BOE section V-B notice calls the owners for expropriation (actas previas a la ocupación, relación de bienes y derechos) for a state road project and prints its project key (Clave), expect a tender quoting the same key within 365 days. Window closes 2022-06-28.  
  **Happened** 2022-01-04, 190 days later: Dirección General de Carreteras, 30.1024/21-6; AT-AL-3340 Control y vigilancia de las obras clave: 15-AL-3340. Remodelación del enlace entre la Autovía del Mediterráneo E-15/A-7 y la Autovía A-92 en Viator. Provincia de Almería.. [ted:3228-2022](https://ted.europa.eu/en/notice/-/detail/3228-2022)
- **Saw** 2022-08-29: Dirección General de Carreteras, Anuncio de la Demarcación de Carreteras del Estado en Extremadura, relativo a la información pública sobre la convocatoria para el levantamiento de actas previas a la ocupación en el expediente de expropiación forzosa de los bienes y derechos afectados por las obras del proyecto: (33-BA-3600). [source](https://www.boe.es/diario_boe/txt.php?id=BOE-B-2022-26037)  
  **Predicted** If a BOE section V-B notice calls the owners for expropriation (actas previas a la ocupación, relación de bienes y derechos) for a state road project and prints its project key (Clave), expect a tender quoting the same key within 365 days. Window closes 2023-08-29.  
  **Happened** 2022-10-12, 44 days later: Dirección General de Carreteras, 33-BA-3600; 54.787/22 Acondicionamiento. Reordenación y mejora en accesos N-432, de Badajoz a Granada. Tramo: Acceso Sur a Badajoz. PP.KK. 1+500 al 10+500. Provincia de Badajoz. Plan de Recuperación, Transformación y Resiliencia. FINANCIADO POR LA UNIÓN EUROPEA NEXT GENERATION EU.. [ted:557903-2022](https://ted.europa.eu/en/notice/-/detail/557903-2022)
- **Saw** 2022-09-27: Dirección General de Carreteras, Anuncio de la Demarcación de Carreteras del Estado en Cataluña sobre sometimiento a información pública, a los efectos de expropiaciones, de la aprobación del Proyecto de Construcción "Mejora de la seguridad vial de las intersecciones existentes en la carretera N-II entre el p.k. (33-GI-4160). [source](https://www.boe.es/diario_boe/txt.php?id=BOE-B-2022-29356)  
  **Predicted** If a BOE section V-B notice calls the owners for expropriation (actas previas a la ocupación, relación de bienes y derechos) for a state road project and prints its project key (Clave), expect a tender quoting the same key within 365 days. Window closes 2023-09-27.  
  **Happened** 2022-10-25, 28 days later: Dirección General de Carreteras, 33-GI-4160; 54.762/22 Acondicionamiento. Mejora de la seguridad vial de las intersecciones existentes en la carretera N-II entre el p.k. 745+000 y p.k. 751+000 en el tramo: Borrassà, Garrigàs, Vilamalla y el Far D'Empordà. Provincia de Girona. Expediente: 254221741600.. [boe:BOE-B-2022-32879](https://www.boe.es/diario_boe/txt.php?id=BOE-B-2022-32879)

Signals with no tender (false alarms): 2021-01-26 Dirección General de Carreteras (12-V-7050.A); 2022-09-30 Dirección General de Carreteras (33-HU-6540); 2024-02-20 Dirección General de Carreteras (12-VA-3910.M1).
Tenders with no signal (misses): [ted:820739-2026](https://ted.europa.eu/en/notice/-/detail/820739-2026) 2026-11-26; [boe:BOE-B-2026-38158](https://www.boe.es/diario_boe/txt.php?id=BOE-B-2026-38158) 2026-11-20; [ted:801582-2026](https://ted.europa.eu/en/notice/-/detail/801582-2026) 2026-11-18.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27; plus lab/corpus_extra/w4pi-es-boe-va-infra.jsonl (16372 tenders). Thresholds: lab/bench.py, top of file.
