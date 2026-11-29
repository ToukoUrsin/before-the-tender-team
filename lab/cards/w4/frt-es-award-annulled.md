# DEAD: Spain: appeal against the award or an exclusion upheld (control class)

**Idea.** Control: the tribunal sends the file back for a new evaluation; no new call is needed.
**Rule.** If a Spanish review tribunal upholds an appeal against an award or an exclusion, the buyer re-evaluates; a new call for the same object 30 to 365 days later is not required (control).
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** Spanish regional procurement review tribunals: TARCJA (Andalusia), TACP (Community of Madrid), TCCSP (Catalonia): published resolutions

**Verdict: DEAD.** no better than the same organisations on a random day: lift 0.61, interval 0.41 to 0.91, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 796 in the file, 550 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 6.6%: 36 of 550 (95% interval 4.8% to 8.9%) |
| Baseline 1: same organisations, random days away from the signal's own window | 11% (organisation level; after the signal: 6.6%; n=550) |
| Baseline 2: matched organisations without the signal | 0.1% (693 control organisations) |
| Same organisations, same length of time just before the signal | 34% |
| Lift over random days | 0.61 (95% interval 0.41 to 0.91) |
| Lift over matched organisations | 40.56 (95% interval 5.03 to 327.23) |
| Lead time (signal to tender) | median 172.5 days; middle half 80.2 to 237.8; 100% at least 30 days ahead (n=36) |
| Real tenders in scope | 24497; caught 50 (0.2%); missed 24447 |
| Of those in Viran's dataset | 86 in scope, 0 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 624 | 3.7% (23) | 0.1% (31 of 24497) | 0.66 |
| balanced | 365 | 550 | 6.6% (36) | 0.2% (50 of 24497) | 0.61 |
| wide | 540 | 491 | 8.6% (42) | 0.3% (66 of 24497) | 0.57 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 550 scoreable signals (need 30)
- FAIL **hit rate**: 6.6%, 95% interval 4.8% to 8.9% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.61 (95% interval 0.41 to 0.91) over a baseline of 11%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 40.56 (95% interval 5.03 to 327.23) over a baseline of 0.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 172.5 days (need 30)
- FAIL **holds after the cut date**: cut 2024-08-09: before 8.1% (31 of 385), after 3.0% (5 of 165)

## Leakage
- Signals with any linked tender: 68. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-08-09: before 8.1% (31 of 385), after 3.0% (5 of 165). Does not hold.

## Organisations
- 563 organisations in the signals, 482 found as buyers in the corpus (58 exact name, 142 by name inside name, 51 by key words, 231 by national id); 81 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-02-12: Gerencia Provincial de Huelva de la Agencia Pública Andaluza de Educación adscrita a la Consejería antes citada, appeal against the award or an exclusion upheld (re-evaluation): Servicio de apoyo y asistencia escolar para alumnado con necesidades educativas especiales en los centros docentes públicos de la provincia de Huelva dependientes de la Consejería de Educación de la Junta de Andaluc (TARCJA 37/2021). [source](https://www.juntadeandalucia.es/sites/default/files/2021-03/Resolucion37.pdf)  
  **Predicted** If a Spanish review tribunal upholds an appeal against an award or an exclusion, the buyer re-evaluates; a new call for the same object 30 to 365 days later is not required (control). Window closes 2022-02-12.  
  **Happened** 2021-10-05, 235 days later: AGENCIA PÚBLICA ANDALUZA DE EDUCACIÓN, SERVICIO DE APOYO Y ASISTENCIA ESCOLAR PARA ALUMNADO CON NECESIDADES EDUCATIVAS ESPECIALES EN CENTROS DOCENTES PÚBLICOS DE PROVINCIA DE MÁLAGA DEPENDIENTES DE  CONSEJERÍA DE EDUCACION 148/ISE/2021/MA. [ted:502980-2021](https://ted.europa.eu/en/notice/-/detail/502980-2021)
- **Saw** 2021-05-27: INSTITUT MUNICIPAL D’HISENDA DE BARCELONA, appeal against the award or an exclusion upheld (re-evaluation): servei de recollida, dipòsit, admissió, classificació, tractament, transport, distribució i lliurament a domicili de les trameses de correu ordinari i notificacions administratives, amb mesures de contractació públi (TCCSP 162/2021). [source](https://contractacio.gencat.cat/ca/contacte/tccsp/cercador-resolucions/resolucio/Resolucio-num.-162-2021-de-27-de-maig)  
  **Predicted** If a Spanish review tribunal upholds an appeal against an award or an exclusion, the buyer re-evaluates; a new call for the same object 30 to 365 days later is not required (control). Window closes 2022-05-27.  
  **Happened** 2021-08-04, 69 days later: Institut Municipal d'Hisenda de Barcelona, Recogida, depósito, admisión, clasificación, tratamiento, transporte, distribución y entrega a domicilio de los envíos de correo ordinario y notificaciones administrativas del Institut. [ted:397294-2021](https://ted.europa.eu/en/notice/-/detail/397294-2021)
- **Saw** 2024-02-08: AJUNTAMENT DE MONTGAT, appeal against the award or an exclusion upheld (re-evaluation): serveis de conservació i manteniment general dels espais verds i de les àrees de joc infantils i esportives de l’espai públic (TCCSP 47/2024). [source](https://contractacio.gencat.cat/ca/contacte/tccsp/cercador-resolucions/resolucio/Resolucio-num.-047-2024-de-08-de-febrer)  
  **Predicted** If a Spanish review tribunal upholds an appeal against an award or an exclusion, the buyer re-evaluates; a new call for the same object 30 to 365 days later is not required (control). Window closes 2025-02-07.  
  **Happened** 2024-07-29, 172 days later: AJUNTAMENT DE MONTGAT, Conservación y mantenimiento general de los espacios verdes y de las areas de juego infantil y deportivas del espacio público. [ted:454362-2024](https://ted.europa.eu/en/notice/-/detail/454362-2024)
- **Saw** 2024-04-10: INSTITUT CATALÀ DE LA SALUT, appeal against the award or an exclusion upheld (re-evaluation): amb únic proveïdor de material per a manometria, flux sanguini, PH, reeducació i biofeedback (complementari) (TCCSP 139/2024). [source](https://contractacio.gencat.cat/ca/contacte/tccsp/cercador-resolucions/resolucio/Resolucio-num.-139-2024-de-10-dabril)  
  **Predicted** If a Spanish review tribunal upholds an appeal against an award or an exclusion, the buyer re-evaluates; a new call for the same object 30 to 365 days later is not required (control). Window closes 2025-04-10.  
  **Happened** 2024-05-29, 49 days later: Institut Català de la Salut, Suministro agregado de material para manometría, flujo sanguíneo, ph, reeducación y biofeedback (complementario_2) para los centros del Institut Català de la Salut (ICS). [ted:315613-2024](https://ted.europa.eu/en/notice/-/detail/315613-2024)
- **Saw** 2024-08-02: Agencia Pública Andaluza de Educación, appeal against the award or an exclusion upheld (re-evaluation): Suministro de material específico para CC.FF de la familia de transporte y mantenimiento en Centros educativos dependientes de la Consejería de Desarrollo Educativo y Formación profesional, con origen de financiació (TARCJA 304/2024). [source](https://www.juntadeandalucia.es/sites/default/files/2024-08/Resolucion_304_24_Recurso_279_24.pdf)  
  **Predicted** If a Spanish review tribunal upholds an appeal against an award or an exclusion, the buyer re-evaluates; a new call for the same object 30 to 365 days later is not required (control). Window closes 2025-08-02.  
  **Happened** 2025-06-11, 313 days later: AGENCIA PÚBLICA ANDALUZA DE EDUCACIÓN, 63/ISE/2025/GR SERVICIO TRANSPORTE ESCOLAR CON VEHÍCULOS DE MAS DE 9 PLAZAS EN LOS CENTROS DOCENTES PÚBLICOS DE LA PROVINCIA DE GRANADA DEPENDIENTES DE LA CONSEJERÍA DE DESARROLLO EDUCATIVO Y FORMACIÓN PROFESIONAL DE LA JUNTA DE ANDALUCÍA (CON ORIGEN DE FINANCIACIÓN EN FONDOS EUROPEOS). [ted:376634-2025](https://ted.europa.eu/en/notice/-/detail/376634-2025)

Signals with no tender (false alarms): 2021-01-14 Empresa Provincial de Residuos y Medio Ambiente, S.A (TARCJA 3/2021); 2023-01-25 AJUNTAMENT DE BARCELONA (TCCSP 46/2023); 2024-06-06 Servicio Madrileño de Salud (SERMAS) (TACP MADRID 230/2024).
Tenders with no signal (misses): [ted:824608-2026](https://ted.europa.eu/en/notice/-/detail/824608-2026) 2026-11-27; [ted:824639-2026](https://ted.europa.eu/en/notice/-/detail/824639-2026) 2026-11-27; [ted:824697-2026](https://ted.europa.eu/en/notice/-/detail/824697-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
