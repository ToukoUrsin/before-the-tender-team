# PROVEN: Spain: Carlos III Health Institute equipment and infrastructure file numbers (IFEQ, IFCS)

**Idea.** Equipment grants only: every funded IFEQ or IFCS file number names one instrument a hospital research institute must now buy.
**Rule.** If the Carlos III Health Institute funds an equipment file number (IFEQ or IFCS) in a final award resolution, expect a tender notice quoting that file number within 1095 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** Instituto de Salud Carlos III: notice board of the electronic office, final award resolutions with annexes

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 126 in the file, 126 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 21%: 26 of 126 (95% interval 14% to 29%) |
| Baseline 1: same organisations, random days away from the signal's own window | 61% (organisation level; after the signal: 81%; n=37) |
| Baseline 2: matched organisations without the signal | 66% (98 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | 1.32 (95% interval 0.98 to 1.78) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.27 (95% interval 1.06 to 1.53) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 0 of 29 codes ever seen in a notice |
| Lead time (signal to tender) | median 283.0 days; middle half 147.5 to 366.0; 100% at least 30 days ahead (n=26) |
| Real tenders in scope | 127361; caught 24 (0.0%); missed 127337 |
| Of those in Viran's dataset | 435 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 126 | 15% (19) | 0.0% (17 of 127361) | 1.34 |
| balanced | 730 | 126 | 21% (26) | 0.0% (24 of 127361) | 1.32 |
| wide | 1095 | 126 | 21% (26) | 0.0% (24 of 127361) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 126 scoreable signals (need 30)
- PASS **hit rate**: 21%, 95% interval 14% to 29% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 26 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.32 (95% interval 0.98 to 1.78) over a baseline of 61%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 283.0 days (need 30)
- PASS **holds after the cut date**: cut 2021-12-22: before 12% (8 of 65), after 30% (18 of 61)

## Leakage
- Signals with any linked tender: 26. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 29; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 3.

## Out of time
- cut 2021-12-22: before 12% (8 of 65), after 30% (18 of 61). Holds.

## Organisations
- 50 organisations in the signals, 26 found as buyers in the corpus (24 exact name, 0 by name inside name, 2 by key words, 0 by national id); 24 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-12-22: Fundación para la Investigación Biomédica del Hospital Gregorio Marañón, IFEQ 2021: scientific equipment grant funded (307.200,00 EUR) (IFEQ21/00045). [source](https://sede.isciii.gob.es/serviciosecontroller?action=downloadPub&idDocumento=22/12/2021-f325fe90cf&idPublicacion=51076)  
  **Predicted** If the Carlos III Health Institute funds an equipment file number (IFEQ or IFCS) in a final award resolution, expect a tender notice quoting that file number within 1095 days. Window closes 2023-12-22.  
  **Happened** 2022-09-23, 275 days later: Fundación para la Investigación Biomédica del Hospital Gregorio Marañón, CONTRATO DE SUMINISTRO DE SISTEMA DE IMAGEN NUCLEAR SPECT, A ADJUDICAR POR LA FUNDACIÓN PARA LA INVESTIGACIÓN BIOMÉDICA DEL HOSPITAL GREGORIO MARAÑÓN, MEDIANTE PROCEDIMIENTO ABIERTO CON PLURALIDAD DE. [ted:518259-2022](https://ted.europa.eu/en/notice/-/detail/518259-2022)
- **Saw** 2021-12-22: FUNDACIÓN PARA LA INVESTIGACION BIOMÉDICA DEL HOSPITAL UNIVERSITARIO 12 DE OCTUBRE, IFEQ 2021: scientific equipment grant funded (400.000,00 EUR) (IFEQ21/00012). [source](https://sede.isciii.gob.es/serviciosecontroller?action=downloadPub&idDocumento=22/12/2021-f325fe90cf&idPublicacion=51076)  
  **Predicted** If the Carlos III Health Institute funds an equipment file number (IFEQ or IFCS) in a final award resolution, expect a tender notice quoting that file number within 1095 days. Window closes 2023-12-22.  
  **Happened** 2023-03-14, 447 days later: FUNDACIÓN PARA LA INVESTIGACION BIOMÉDICA DEL HOSPITAL UNIVERSITARIO 12 DE OCTUBRE, SUMINISTRO DE MICROSCOPIO DE FLUORESCENCIA CON ESCANEO DE FIBRA ÓPTICA GALVANOMÉTRICA Y SEPARACIÓN ESPECTRAL HOLOGRÁFICA QUE INTEGRE MÓDULO CONFOCAL Y SUPERRESOLUCIÓN. [ted:153114-2023](https://ted.europa.eu/en/notice/-/detail/153114-2023)
- **Saw** 2022-12-22: FUNDACION PUBLICA ANDALUZA PARA LA INVESTIGACIÓN DE MALAGA EN BIOMEDICINA Y SALUD (FIMABIS), IFEQ 2022: scientific equipment grant funded (280.000,00 EUR) (IFEQ22/00032). [source](https://sede.isciii.gob.es/serviciosecontroller?action=downloadPub&idDocumento=22/12/2022-9a53268bd6&idPublicacion=51189)  
  **Predicted** If the Carlos III Health Institute funds an equipment file number (IFEQ or IFCS) in a final award resolution, expect a tender notice quoting that file number within 1095 days. Window closes 2024-12-21.  
  **Happened** 2023-05-03, 132 days later: FUNDACION PUBLICA ANDALUZA PARA LA INVESTIGACIÓN DE MALAGA EN BIOMEDICINA Y SALUD (FIMABIS), CONTRATO DE SUMINISTRO DE EQUIPAMIENTO PARA LA MEJORA DE LA ESTRUCTURA COMÚN DE APOYO A LA INVESTIGACIÓN (ECAI) DE GENÓMICA DE IBIMA-PLATAFORMA BIONAND. [ted:264785-2023](https://ted.europa.eu/en/notice/-/detail/264785-2023)
- **Saw** 2022-12-22: Institut de Recerca Biomèdica de Lleida, Fundació Dr. Pifarré, IFEQ 2022: scientific equipment grant funded (430.000,00 EUR) (IFEQ22/00099). [source](https://sede.isciii.gob.es/serviciosecontroller?action=downloadPub&idDocumento=22/12/2022-9a53268bd6&idPublicacion=51189)  
  **Predicted** If the Carlos III Health Institute funds an equipment file number (IFEQ or IFCS) in a final award resolution, expect a tender notice quoting that file number within 1095 days. Window closes 2024-12-21.  
  **Happened** 2023-12-05, 348 days later: Institut de Recerca Biomèdica de Lleida, Fundació Dr. Pifarré, SUMINISTRO, INSTALACIÓN Y PUESTA EN CONDICIONES DE USO DE UN MICROSCOPIO CONFOCAL DE ESCANEO PARA EL SERVICIO DE MICROSCOPIA DEL IRBLLEIDA. [ted:736472-2023](https://ted.europa.eu/en/notice/-/detail/736472-2023)
- **Saw** 2022-12-22: FUNDACIÓN PARA LA INVESTIGACIÓN BIOMÉDICA HOSPITAL UNIVERSITARIO LA PAZ, IFEQ 2022: scientific equipment grant funded (100.000,00 EUR) (IFEQ22/00003). [source](https://sede.isciii.gob.es/serviciosecontroller?action=downloadPub&idDocumento=22/12/2022-9a53268bd6&idPublicacion=51189)  
  **Predicted** If the Carlos III Health Institute funds an equipment file number (IFEQ or IFCS) in a final award resolution, expect a tender notice quoting that file number within 1095 days. Window closes 2024-12-21.  
  **Happened** 2023-03-08, 76 days later: FUNDACIÓN PARA LA INVESTIGACIÓN BIOMÉDICA HOSPITAL UNIVERSITARIO LA PAZ, CONTRATO DE SUMINISTRO DE EQUIPAMIENTO DE INVESTIGACIÓN BIOMEDICA EN BIOLOGÍA MOLECULAR A ADJUDICAR POR PROCEDIMIENTO ABIERTO MEDIANTE CRITERIO ÚNICO. [ted:141649-2023](https://ted.europa.eu/en/notice/-/detail/141649-2023)

Signals with no tender (false alarms): 2021-12-22 FUNDACIÓN PARA LA INVESTIGACIÓN BIOMÉDICA HOSPITAL UNIVERSITARIO LA PAZ (IFCS21/00009); 2021-12-22 Fundación Biomédica Galicia Sur (IFEQ21/00157); 2022-12-22 FUNDACION INSTITUTO DE INVESTIGACIÓN DEL HOSPITAL DE LA SANTA CRUZ Y SAN PABLO (IFEQ22/00060).
Tenders with no signal (misses): [ted:824608-2026](https://ted.europa.eu/en/notice/-/detail/824608-2026) 2026-11-27; [ted:824622-2026](https://ted.europa.eu/en/notice/-/detail/824622-2026) 2026-11-27; [ted:824626-2026](https://ted.europa.eu/en/notice/-/detail/824626-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
