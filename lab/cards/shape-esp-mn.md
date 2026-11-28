# PARTIAL: ESP: codes of prefix MN- (shape AA-AA-99-9999) seen in a non-call notice, then quoted in a call

**Idea.** A code of this family shows up in a prior notice, an award or a contract change before a call quotes it, so whoever issues the code knows about the purchase before the call.
**Rule.** If a code of this shape is seen in a non-call notice, expect a call quoting the same code within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** Signal Lab tender corpus (TED and national portal notices), code-shaped tokens of ESP, prefix MN- (shape AA-AA-99-9999)

**Verdict: PARTIAL.** fails: holds after the cut date (cut 2021-02-17: before 100% (49 of 49), after 0% (0 of 3); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 52 in the file, 52 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 94%: 49 of 52 (95% interval 84% to 98%) |
| Baseline 1: same organisations, random days | 14% (organisation level; after the signal: 3.9%; n=52) |
| Baseline 2: matched organisations without the signal | 18% (20 control organisations) |
| Same organisations, same length of time just before the signal | 100% |
| Lift over random days | 0.32 (95% interval 0.08 to 1.25) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 0.25 (95% interval 0.07 to 0.94) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 1 of 50 codes ever seen in a notice |
| Lead time (signal to tender) | median 219.0 days; middle half 219.0 to 219.0; 100% at least 30 days ahead (n=49) |
| Real tenders in scope | 23; caught 1 (4.3%); missed 22 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 52 | 0% (0) | 0% (0 of 23) | 0.68 |
| balanced | 365 | 52 | 94% (49) | 4.3% (1 of 23) | 0.32 |
| wide | 730 | 52 | 94% (49) | 4.3% (1 of 23) | 2.59 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 52 scoreable signals (need 30)
- PASS **hit rate**: 94%, 95% interval 84% to 98% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 1 of 50 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 0.32 (95% interval 0.08 to 1.25) over a baseline of 14%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 2.0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 219.0 days (need 30)
- FAIL **holds after the cut date**: cut 2021-02-17: before 100% (49 of 49), after 0% (0 of 3); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 50. Tender on or before the signal (and none after): 1. Same procedure as the signal: 0. Share not ahead: 2.0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 52.
- Codes seen in any notice: 50; already in a notice on or before the signal date: 1; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2021-02-17: before 100% (49 of 49), after 0% (0 of 3); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 9 organisations in the signals, 9 found as buyers in the corpus (9 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-02-17: Delegación Territorial de Empleo, Formación, Trabajo Autónomo, Transformación Económica, Industria, Conocimiento y Universidades en Jaén, Servicio para la impartición de acciones formativas específicas de formación profesional para el empleo, dirigidas a personas jóvenes trabajadoras desempleadas menores de treinta años, Jaén (MN-JA-05-2021). [source](https://ted.europa.eu/en/notice/-/detail/82331-2021)  
  **Predicted** If a code of this shape is seen in a non-call notice, expect a call quoting the same code within 365 days. Window closes 2022-02-17.  
  **Happened** 2021-09-24, 219 days later: Secretaría General Técnica de la Consejería de Empleo, Formación y Trabajo Autónomo, IMPARTICIÓN DE ACCIONES FORMATIVAS ESPECÍFICAS DE FORMACIÓN PROFESIONAL PARA EL EMPLEO DIRIGIDAS PREFERENTEMENTE A PERSONAS JÓVENES DESEMPLEADAS MENORES DE 30 AÑOS, MODALIDAD PRESENCIAL.. [ted:483028-2021](https://ted.europa.eu/en/notice/-/detail/483028-2021)
- **Saw** 2021-02-17: Delegación Territorial de Empleo, Formación, Trabajo Autónomo, Transformación Económica, Industria, Conocimiento y Universidad en Córdoba, Servicio para la impartición de acciones formativas específicas de formación profesional para el empleo, dirigidas a personas jóvenes trabajadoras desempleadas menores de 30 años. Córdoba (MN-CO-03-2021). [source](https://ted.europa.eu/en/notice/-/detail/82326-2021)  
  **Predicted** If a code of this shape is seen in a non-call notice, expect a call quoting the same code within 365 days. Window closes 2022-02-17.  
  **Happened** 2021-09-24, 219 days later: Secretaría General Técnica de la Consejería de Empleo, Formación y Trabajo Autónomo, IMPARTICIÓN DE ACCIONES FORMATIVAS ESPECÍFICAS DE FORMACIÓN PROFESIONAL PARA EL EMPLEO DIRIGIDAS PREFERENTEMENTE A PERSONAS JÓVENES DESEMPLEADAS MENORES DE 30 AÑOS, MODALIDAD PRESENCIAL.. [ted:483028-2021](https://ted.europa.eu/en/notice/-/detail/483028-2021)
- **Saw** 2021-02-17: Delegación Territorial de Empleo, Formación, Trabajo Autónomo, Transformación Económica, Industria, Conocimiento y Universidades en Sevilla, Servicio para la impartición de acciones formativas específicas de formación profesional para el empleo, dirigidas a personas jóvenes trabajadoras desempleadas menores de treinta años. Sevilla (MN-SE-01-2021). [source](https://ted.europa.eu/en/notice/-/detail/82333-2021)  
  **Predicted** If a code of this shape is seen in a non-call notice, expect a call quoting the same code within 365 days. Window closes 2022-02-17.  
  **Happened** 2021-09-24, 219 days later: Secretaría General Técnica de la Consejería de Empleo, Formación y Trabajo Autónomo, IMPARTICIÓN DE ACCIONES FORMATIVAS ESPECÍFICAS DE FORMACIÓN PROFESIONAL PARA EL EMPLEO DIRIGIDAS PREFERENTEMENTE A PERSONAS JÓVENES DESEMPLEADAS MENORES DE 30 AÑOS, MODALIDAD PRESENCIAL.. [ted:483028-2021](https://ted.europa.eu/en/notice/-/detail/483028-2021)
- **Saw** 2021-02-17: Delegación Territorial de Empleo, Formación, Trabajo Autónomo, Transformación Económica, Industria, Conocimiento y Universidad en Cádiz, Servicio para la impartición de acciones formativas específicas de formación profesional para el empleo, dirigidas a personas jóvenes trabajadoras desempleadas menores de 30 años. Cádiz (MN-CA-01-2021). [source](https://ted.europa.eu/en/notice/-/detail/82325-2021)  
  **Predicted** If a code of this shape is seen in a non-call notice, expect a call quoting the same code within 365 days. Window closes 2022-02-17.  
  **Happened** 2021-09-24, 219 days later: Secretaría General Técnica de la Consejería de Empleo, Formación y Trabajo Autónomo, IMPARTICIÓN DE ACCIONES FORMATIVAS ESPECÍFICAS DE FORMACIÓN PROFESIONAL PARA EL EMPLEO DIRIGIDAS PREFERENTEMENTE A PERSONAS JÓVENES DESEMPLEADAS MENORES DE 30 AÑOS, MODALIDAD PRESENCIAL.. [ted:483028-2021](https://ted.europa.eu/en/notice/-/detail/483028-2021)
- **Saw** 2021-02-17: Delegación Territorial de Empleo, Formación, Trabajo Autónomo, Transformación Económica, Industria, Conocimiento y Universidades en Sevilla, Servicio para la impartición de acciones formativas específicas de formación profesional para el empleo, dirigidas a personas jóvenes trabajadoras desempleadas menores de treinta años. Sevilla (MN-SE-08-2021). [source](https://ted.europa.eu/en/notice/-/detail/82333-2021)  
  **Predicted** If a code of this shape is seen in a non-call notice, expect a call quoting the same code within 365 days. Window closes 2022-02-17.  
  **Happened** 2021-09-24, 219 days later: Secretaría General Técnica de la Consejería de Empleo, Formación y Trabajo Autónomo, IMPARTICIÓN DE ACCIONES FORMATIVAS ESPECÍFICAS DE FORMACIÓN PROFESIONAL PARA EL EMPLEO DIRIGIDAS PREFERENTEMENTE A PERSONAS JÓVENES DESEMPLEADAS MENORES DE 30 AÑOS, MODALIDAD PRESENCIAL.. [ted:483028-2021](https://ted.europa.eu/en/notice/-/detail/483028-2021)

Signals with no tender (false alarms): 2022-07-11 Secretaría General Técnica de la Consejería de Empleo, Formación y Trabajo Autónomo (MN-JA-06-2021); 2024-07-10 Secretaría General Técnica de la Consejería de Empleo, Formación y Trabajo Autónomo (MN-MA-10-21); 2024-07-10 Secretaría General Técnica de la Consejería de Empleo, Formación y Trabajo Autónomo (MN-SE-09-21).
Tenders with no signal (misses): [ted:369266-2024](https://ted.europa.eu/en/notice/-/detail/369266-2024) 2024-06-21; [ted:369751-2022](https://ted.europa.eu/en/notice/-/detail/369751-2022) 2022-07-08; [ted:177740-2022](https://ted.europa.eu/en/notice/-/detail/177740-2022) 2022-04-05.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
