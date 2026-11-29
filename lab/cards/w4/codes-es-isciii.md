# PARTIAL: Spain: Carlos III Health Institute file numbers (ICI, PMP, PMPTA, IFEQ, IFCS)

**Idea.** When the Carlos III Health Institute publishes the final award list of a call, every funded file number is public; hospital research foundations then quote that number in the tenders they pay from the grant.
**Rule.** If the Carlos III Health Institute lists a file number in a final award resolution, expect a tender notice quoting that file number within 1095 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** Instituto de Salud Carlos III: notice board of the electronic office, final award resolutions with annexes

**Verdict: PARTIAL.** fails: hit rate (12%, 95% interval 8.9% to 16% (lower end must reach 10%)); fails: holds after the cut date (cut 2022-12-22: before 15% (40 of 268), after 1.3% (1 of 76))

| | |
|---|---|
| Signals | 418 in the file, 344 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 12%: 41 of 344 (95% interval 8.9% to 16%) |
| Baseline 1: same organisations, random days away from the signal's own window | 73% (organisation level; after the signal: 79%; n=109) |
| Baseline 2: matched organisations without the signal | 69% (102 control organisations) |
| Same organisations, same length of time just before the signal | 94% |
| Lift over random days | 1.09 (95% interval 0.93 to 1.26) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.22 (95% interval 1.10 to 1.36) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 0 of 60 codes ever seen in a notice |
| Lead time (signal to tender) | median 344.0 days; middle half 194.0 to 447.0; 100% at least 30 days ahead (n=41) |
| Real tenders in scope | 145965; caught 47 (0.0%); missed 145918 |
| Of those in Viran's dataset | 436 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 363 | 6.6% (24) | 0.0% (28 of 145965) | 1.26 |
| balanced | 730 | 344 | 12% (41) | 0.0% (47 of 145965) | 1.09 |
| wide | 1095 | 302 | 14% (43) | 0.0% (52 of 145965) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 344 scoreable signals (need 30)
- FAIL **hit rate**: 12%, 95% interval 8.9% to 16% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 51 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.09 (95% interval 0.93 to 1.26) over a baseline of 73%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 344.0 days (need 30)
- FAIL **holds after the cut date**: cut 2022-12-22: before 15% (40 of 268), after 1.3% (1 of 76)

## Leakage
- Signals with any linked tender: 51. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 60; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 9.

## Out of time
- cut 2022-12-22: before 15% (40 of 268), after 1.3% (1 of 76). Does not hold.

## Organisations
- 85 organisations in the signals, 28 found as buyers in the corpus (26 exact name, 0 by name inside name, 2 by key words, 0 by national id); 57 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-12-16: FUNDACIÓN PARA LA INVESTIGACION BIOMÉDICA DEL HOSPITAL UNIVERSITARIO 12 DE OCTUBRE, ICI 2021: independent clinical research project funded (1.183.050,00 EUR) (ICI21/00119). [source](https://sede.isciii.gob.es/serviciosecontroller?action=downloadPub&idDocumento=16/12/2021-d3aa84e35b&idPublicacion=51079)  
  **Predicted** If the Carlos III Health Institute lists a file number in a final award resolution, expect a tender notice quoting that file number within 1095 days. Window closes 2023-12-16.  
  **Happened** 2023-05-30, 530 days later: FUNDACIÓN PARA LA INVESTIGACION BIOMÉDICA DEL HOSPITAL UNIVERSITARIO 12 DE OCTUBRE, REACTIVOS PARA LA SEPARACIÓN INMUNOMAGNÉTICA, DETECCIÓN, CARACTERIZACIÓN Y CULTIVO DE POBLACIONES CELULARES. [ted:321289-2023](https://ted.europa.eu/en/notice/-/detail/321289-2023)
- **Saw** 2021-12-22: Institut de Recerca Biomèdica de Lleida, Fundació Dr. Pifarré, IFEQ 2021: scientific equipment grant funded (275.000,00 EUR) (IFEQ21/00073). [source](https://sede.isciii.gob.es/serviciosecontroller?action=downloadPub&idDocumento=22/12/2021-f325fe90cf&idPublicacion=51076)  
  **Predicted** If the Carlos III Health Institute lists a file number in a final award resolution, expect a tender notice quoting that file number within 1095 days. Window closes 2023-12-22.  
  **Happened** 2022-07-04, 194 days later: Institut de Recerca Biomèdica de Lleida, Fundació Dr. Pifarré, Suministro, instalación y puesta en condiciones de uso de un separador celular incluido en una cabina de bioseguridad de nivel 2 y con baño termostático para el Servicio de Citometría de flujo. [ted:358096-2022](https://ted.europa.eu/en/notice/-/detail/358096-2022)
- **Saw** 2021-12-22: FUNDACIÓN PARA LA INVESTIGACION BIOMÉDICA DEL HOSPITAL UNIVERSITARIO 12 DE OCTUBRE, IFEQ 2021: scientific equipment grant funded (400.000,00 EUR) (IFEQ21/00012). [source](https://sede.isciii.gob.es/serviciosecontroller?action=downloadPub&idDocumento=22/12/2021-f325fe90cf&idPublicacion=51076)  
  **Predicted** If the Carlos III Health Institute lists a file number in a final award resolution, expect a tender notice quoting that file number within 1095 days. Window closes 2023-12-22.  
  **Happened** 2023-03-14, 447 days later: FUNDACIÓN PARA LA INVESTIGACION BIOMÉDICA DEL HOSPITAL UNIVERSITARIO 12 DE OCTUBRE, SUMINISTRO DE MICROSCOPIO DE FLUORESCENCIA CON ESCANEO DE FIBRA ÓPTICA GALVANOMÉTRICA Y SEPARACIÓN ESPECTRAL HOLOGRÁFICA QUE INTEGRE MÓDULO CONFOCAL Y SUPERRESOLUCIÓN. [ted:153114-2023](https://ted.europa.eu/en/notice/-/detail/153114-2023)
- **Saw** 2022-12-22: Fundación para la Investigación Biosanitaria de Andalucía Oriental (FIBAO), IFEQ 2022: scientific equipment grant funded (260.000,00 EUR) (IFEQ22/00025). [source](https://sede.isciii.gob.es/serviciosecontroller?action=downloadPub&idDocumento=22/12/2022-9a53268bd6&idPublicacion=51189)  
  **Predicted** If the Carlos III Health Institute lists a file number in a final award resolution, expect a tender notice quoting that file number within 1095 days. Window closes 2024-12-21.  
  **Happened** 2023-12-01, 344 days later: FIBAO, SUMINISTRO DE UN CITÓMETRO DE FLUJO SEPARADOR Y ANALIZADOR (CELL SORTER). [ted:730207-2023](https://ted.europa.eu/en/notice/-/detail/730207-2023)
- **Saw** 2022-12-22: FUNDACIÓN PARA LA INVESTIGACIÓN BIOMÉDICA HOSPITAL UNIVERSITARIO LA PAZ, IFEQ 2022: scientific equipment grant funded (165.000,00 EUR) (IFEQ22/00004). [source](https://sede.isciii.gob.es/serviciosecontroller?action=downloadPub&idDocumento=22/12/2022-9a53268bd6&idPublicacion=51189)  
  **Predicted** If the Carlos III Health Institute lists a file number in a final award resolution, expect a tender notice quoting that file number within 1095 days. Window closes 2024-12-21.  
  **Happened** 2023-03-08, 76 days later: FUNDACIÓN PARA LA INVESTIGACIÓN BIOMÉDICA HOSPITAL UNIVERSITARIO LA PAZ, CONTRATO DE SUMINISTRO DE EQUIPAMIENTO DE INVESTIGACIÓN BIOMEDICA EN BIOLOGÍA MOLECULAR A ADJUDICAR POR PROCEDIMIENTO ABIERTO MEDIANTE CRITERIO ÚNICO. [ted:141649-2023](https://ted.europa.eu/en/notice/-/detail/141649-2023)

Signals with no tender (false alarms): 2021-12-16 Fundació Institut d'Investigació Biomèdica de Girona Dr. Josep Trueta (ICI21/00005); 2021-12-22 Beneficiary with tax number G60805462 (IFEQ21/00125); 2022-12-22 FUNDACION PUBLICA ANDALUZA PARA LA INVESTIGACIÓN DE MALAGA EN BIOMEDICINA Y SALUD (FIMABIS) (IFEQ22/00098).
Tenders with no signal (misses): [ted:824608-2026](https://ted.europa.eu/en/notice/-/detail/824608-2026) 2026-11-27; [ted:824622-2026](https://ted.europa.eu/en/notice/-/detail/824622-2026) 2026-11-27; [ted:824626-2026](https://ted.europa.eu/en/notice/-/detail/824626-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
