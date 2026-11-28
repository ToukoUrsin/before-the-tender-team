# Spain: AEI scientific-equipment grant codes (EQC) quoted in tenders

Researcher: es-aei-equipment sub-agent, 28 Nov 2026. Everything below was measured today unless marked "not checked".

## Verdict
PROVEN for Spain: exact shared identifier; all 205 dated tenders (2021, 2024, 2025 calls) came after the AEI provisional list naming the code, median 6 to 12 months later; 258 granted 2025 codes are open now. Narrow coverage (6 to 7% of research-instrument tenders on TED). Portugal: not proven.

## Rule
1. When the State Research Agency (AEI) publishes the provisional list of its yearly "Adquisición de equipamiento científico-técnico" call, every code on Annex I (EQCyyyy-nnnnnn-P, with beneficiary tax ID, centre and budget) is a scientific-instrument tender to come from that beneficiary.
2. Expect it 3 to 20 months later (2024 cohort: p10 201 days, median 337, p90 517 after the provisional list); grants with a budget of EUR 221k or more should appear on TED, smaller ones only on PLACSP or the regional portal. The tender quotes the code, so the match is exact.

Whom to contact: the beneficiary's research vice-rectorate or the named centre or core facility on the AEI list (e.g. "Servicio de Microscopía", "Centro de Instrumentación Científica"); its procurement office ("Servicio de Contratación") publishes the tender. Supplier action: technical meeting with the facility manager before the specification is written.

## Sources (exact URLs, fields, how the date is known)
| Source | URL | Fields | Date and how we know |
|---|---|---|---|
| AEI call page 2024 | https://www.aei.gob.es/convocatorias/buscador-convocatorias/equipamiento-cientifico-tecnico-2024 | text notices | Page says: partial concession order published 27/12/2024; definitive proposal 20/03/2025; final order 25/03/2025 |
| AEI provisional proposal EQC2024 (copy hosted by Univ. Málaga, AEI CSV code GEN-6cb6-...) | https://www.uma.es/media/files/Propuesta_Resolucion_provisional_EQC2024_vf.pdf | Annex I granted, Annex II refused: code, coordinated code, NIF, entity, centre, department, budget, grant, loan | PDF CreationDate 2024-11-07 (date of the document; AEI publication date not separately checked) |
| AEI call page 2025 | https://www.aei.gob.es/convocatorias/buscador-convocatorias/equipamiento-cientifico-tecnico-2025 | text | Page says: final order published 24/09/2026 |
| Ministry news, provisional resolution EQC2025 | https://www.ciencia.gob.es/Noticias/2026/abril/resolucion-provisional-adquisicion-equipamiento-cientifico-tecnico.html | 268 grants, EUR 103.8m | News dated 17 Apr 2026 (the provisional list itself not fetched) |
| AEI definitive proposal EQC2025 (copy at Univ. Málaga, CSV GEN-0550-...) | https://www.uma.es/media/files/Resoluci%C3%B3n_definitiva_EQC_2025.pdf | as above, 266 granted + refused | PDF CreationDate 2026-07-14 |
| AEI concession resolution EQC2021 (copy at Univ. Málaga, CSV 1452285-18522881) | https://www.uma.es/media/files/RD_EQC2021_vf_fda.pdf | 217 grants: code, NIF, entity, centre, **instrument title**, budget | PDF signed/created 2021-12-15 |
| AEI call page 2019 | https://www.aei.gob.es/convocatorias/buscador-convocatorias/equipamiento-cientifico-tecnico-2019 | text | "Resolución de Concesión de Ayudas, publicadas el 5 de diciembre de 2019" (no code list fetched; university copies return 403) |
| BDNS national grants database (open API, no key) | https://www.infosubvenciones.es/bdnstrans/api/concesiones/busqueda?numeroConvocatoria=749748&pageSize=1000&vpd=GE (2024), =844319 (2025) | beneficiary NIF+name, amount, fechaConcesion, fechaAlta | 2024 call: 562 rows, fechaConcesion 2024-12-27, EUR 152.3m. 2025 call: 339 rows, fechaConcesion 2026-09-24, fechaAlta 2026-10-02, EUR 102.8m. **No project code in BDNS**, so BDNS is the confirmation date per beneficiary, not the join key. 2018/2019/2021 calls: 0 concession rows in BDNS |
| TED full text | POST https://api.ted.europa.eu/v3/notices/search, query FT~"EQC2018" ... "EQC2025", plus each notice XML https://ted.europa.eu/en/notice/<id>/xml | code regex EQC\s*20yy-?nnnnnn on all notice text | publication date of the notice |
| Viran dataset | /bulk2/runs/prompthack-viran/hf/{notices,documents}.parquet | code regex | 3 procedures quote a code; 2 of them only in documents on national/regional portals |

Signal date used = the earliest dated list that names the code: 2021-10-25 (2021 call: provisional proposal of 217 actions, ministry news https://www.ciencia.gob.es/Noticias/2021/Octubre/La-AEI-destina-cerca-de-180-millones-de-euros-a-la-adquisicion-de-equipamiento-cientifico-tecnico-en-centros-publicos-de-investigacion-y-universidades.html ; the list I hold is the definitive one of 2021-12-15), 2024-11-07 (2024 call), 2026-04-17 (2025 call; the list I hold is dated 2026-07-14). 2019: 2019-12-05 (resolution publication, code list not held). 2018: not checked.

## Measured numbers
TED, all notices whose text quotes an EQC code (1,321 notices from full-text search; XML read for 1,280): 1,276 notices, 567 distinct codes.

| Call | Codes quoted on TED | With a competition or prior-info notice | In the AEI list I hold | Lead days, median (p10 to p90) from signal date | Tender before signal date |
|---|---|---|---|---|---|
| 2018 | 143 | 130 | list not held | not measured (resolution date not checked) | - |
| 2019 | 191 | 171 | list not held | 328 (167 to 607) from 2019-12-05 | 1 |
| 2021 | 149 | 130 | 148 of 149 | 371 (210 to 676) from the provisional list 2021-10-25 | 0 (CNIC tendered 14 and 43 days after the provisional list, before the definitive resolution of 2021-12-15) |
| 2024 | 75 | 67 | 75 of 75 (73 on provisional Annex I, 2 added after appeal) | 337 (201 to 517) from 2024-11-07; 287 (151 to 467) from the 2024-12-27 order | 0 |
| 2025 | 9 | 8 | 8 of 9 (the 9th is the coordinated-project code EQC2025-001078) | 194 (110 to 214) from 2026-04-17 | 0 |

Forward rate (of N granted codes, how many reached TED): 2021 cohort 148 of 217 (68%) within 5 years; 2024 cohort 75 of 315 (24%) within 2 years and still rising (the 2021 cohort shows tenders keep coming up to 3 years later). The rest are below EU thresholds (PLACSP/regional only, not scanned), bought by other routes, or not yet tendered.

Totals for the three cohorts with lists (2021, 2024, 2025): 205 codes with a competition/PIN notice, 0 tendered before the provisional list, shortest lead 14 days (CNIC flow cytometer, EQC2021-007031-P).

Coverage (how many tenders had no such signal): Spanish cn-standard notices on TED since 2025-01-01, buyer is a university or research body, CPV lab/optical/medical instruments: 2025: 541 notices, 37 quote an EQC code (7%); 2026 to date: 425, 25 (6%). So the signal is exact but covers a small slice; the rest of research-instrument buying is funded by other programmes (regional ERDF, PRTR, own funds), which use other codes.

## Cases (exact shared identifier: the tender quotes the same EQC code that the AEI list names)
Days = tender date minus the signal date. For 2025 codes, days from the 2026-07-14 list would be 88 days shorter. Full table: pairs.csv (all 567 codes).

| Code | Signal date | Signal URL | Tender date | Tender URL | Days | Link type | Buyer: tender |
|---|---|---|---|---|---|---|---|
| EQC2021-007031-P | 2021-10-25 | https://www.ciencia.gob.es/Noticias/2021/Octubre/La-AEI-destina-cerca-de-180-millones-de-euros-a-la-adquisicion-de-equipamiento-cientifico-tecnico-en-centros-publicos-de-investigacion-y-universidades.html (list: https://www.uma.es/media/files/RD_EQC2021_vf_fda.pdf) | 2021-11-08 | https://ted.europa.eu/en/notice/-/detail/567815-2021 | 14 | exact shared identifier | Centro Nacional de Investigaciones Cardiovasc: España-Madrid: Citómetros |
| EQC2021-006797-P | 2021-10-25 | https://www.ciencia.gob.es/Noticias/2021/Octubre/La-AEI-destina-cerca-de-180-millones-de-euros-a-la-adquisicion-de-equipamiento-cientifico-tecnico-en-centros-publicos-de-investigacion-y-universidades.html (list: https://www.uma.es/media/files/RD_EQC2021_vf_fda.pdf) | 2024-01-26 | https://ted.europa.eu/en/notice/-/detail/54580-2024 | 823 | exact shared identifier | Fundación del Sector Público Estatal Centro N: Unidad de resonancia magnética – Suministro de Equipo de Resonancia Magnética de Alta Resolución 3 Teslas para |
| EQC2021-006909-P | 2021-10-25 | https://www.ciencia.gob.es/Noticias/2021/Octubre/La-AEI-destina-cerca-de-180-millones-de-euros-a-la-adquisicion-de-equipamiento-cientifico-tecnico-en-centros-publicos-de-investigacion-y-universidades.html (list: https://www.uma.es/media/files/RD_EQC2021_vf_fda.pdf) | 2022-05-23 | https://ted.europa.eu/en/notice/-/detail/273354-2022 | 210 | exact shared identifier | Presidencia de la Agencia Estatal Consejo Sup: España-Madrid: CT Escáneres para tomografía computerizada |
| EQC2021-006849-P | 2021-10-25 | https://www.ciencia.gob.es/Noticias/2021/Octubre/La-AEI-destina-cerca-de-180-millones-de-euros-a-la-adquisicion-de-equipamiento-cientifico-tecnico-en-centros-publicos-de-investigacion-y-universidades.html (list: https://www.uma.es/media/files/RD_EQC2021_vf_fda.pdf) | 2022-05-31 | https://ted.europa.eu/en/notice/-/detail/291166-2022 | 218 | exact shared identifier | Instituto Aragonés de Ciencias de la Salud: España-Zaragoza: Espectrómetros de masas |
| EQC2021-007610-P | 2021-10-25 | https://www.ciencia.gob.es/Noticias/2021/Octubre/La-AEI-destina-cerca-de-180-millones-de-euros-a-la-adquisicion-de-equipamiento-cientifico-tecnico-en-centros-publicos-de-investigacion-y-universidades.html (list: https://www.uma.es/media/files/RD_EQC2021_vf_fda.pdf) | 2021-12-07 | https://ted.europa.eu/en/notice/-/detail/623499-2021 | 43 | exact shared identifier | Centro Nacional de Investigaciones Cardiovasc: España-Madrid: Microscopios |
| EQC2021-007165-P | 2021-10-25 | https://www.ciencia.gob.es/Noticias/2021/Octubre/La-AEI-destina-cerca-de-180-millones-de-euros-a-la-adquisicion-de-equipamiento-cientifico-tecnico-en-centros-publicos-de-investigacion-y-universidades.html (list: https://www.uma.es/media/files/RD_EQC2021_vf_fda.pdf) | 2023-04-05 | https://ted.europa.eu/en/notice/-/detail/204652-2023 | 527 | exact shared identifier | UNIVERSIDAD DE CANTABRIA: España-Santander: Microscopios de fluorescencia |
| EQC2024-008845-P | 2024-11-07 | https://www.uma.es/media/files/Propuesta_Resolucion_provisional_EQC2024_vf.pdf | 2025-09-04 | https://ted.europa.eu/en/notice/-/detail/576750-2025 | 301 | exact shared identifier | Rectorado de la Universidad de Murcia: Citómetros – Suministro e instalación de un citómetro de flujo analizador y separador con tecnología espectral |
| EQC2024-008613-P | 2024-11-07 | https://www.uma.es/media/files/Propuesta_Resolucion_provisional_EQC2024_vf.pdf | 2025-09-18 | https://ted.europa.eu/en/notice/-/detail/608954-2025 | 315 | exact shared identifier | FUNDACIÓN CENTRO DE REGULACIÓN GENÓMICA: Equipo biomédico – SUMINISTRO E INSTALACIÓN DE UN SECUENCIADOR DE NUEVA GENERACIÓN (NGS) DE LECTURAS CORTAS Y  |
| EQC2024-008329-P | 2024-11-07 | https://www.uma.es/media/files/Propuesta_Resolucion_provisional_EQC2024_vf.pdf | 2025-07-03 | https://ted.europa.eu/en/notice/-/detail/430598-2025 | 238 | exact shared identifier | Rectorado de la Universidad Complutense de Ma: Espectrómetros de masas – Suministro e Instalación de un Espectrómetro de masas de tipo MALDI -TOF/TOF con apl |
| EQC2024-008093-P | 2024-11-07 | https://www.uma.es/media/files/Propuesta_Resolucion_provisional_EQC2024_vf.pdf | 2025-11-24 | https://ted.europa.eu/en/notice/-/detail/779193-2025 | 382 | exact shared identifier | Rectorado de la Universidad Complutense de Ma: CT Escáneres para tomografía computerizada – Suministro e Instalación de un equipo de Bioimagen Preclínica Mic |
| EQC2024-008973-P | 2024-11-07 | https://www.uma.es/media/files/Propuesta_Resolucion_provisional_EQC2024_vf.pdf | 2026-04-08 | https://ted.europa.eu/en/notice/-/detail/237568-2026 | 517 | exact shared identifier | Fundació Institut d'Investigació Biomèdica de: Equipamiento médico – EXP 202601 |
| EQC2024-008350-P | 2024-11-07 | https://www.uma.es/media/files/Propuesta_Resolucion_provisional_EQC2024_vf.pdf | 2025-06-13 | https://ted.europa.eu/en/notice/-/detail/381816-2025 | 218 | exact shared identifier | FUNDACIÓN CENTRO DE REGULACIÓN GENÓMICA: Microscopios – SUMINISTRO E INSTALACIÓN DE UN MICROSCOPIO CONFOCAL DE BARRIDO LÁSER CON SUPERRESOLUCIÓN Y MULT |
| EQC2024-008818-P | 2024-11-07 | https://www.uma.es/media/files/Propuesta_Resolucion_provisional_EQC2024_vf.pdf | 2025-06-27 | https://ted.europa.eu/en/notice/-/detail/415427-2025 | 232 | exact shared identifier | Rectorado de la Universidad de Murcia: Espectrómetros de masas – Suministro e instalación de un sistema de cromatografía líquida de ultra alto rendim |
| EQC2025-009632-P | 2026-04-17 | https://www.ciencia.gob.es/Noticias/2026/abril/resolucion-provisional-adquisicion-equipamiento-cientifico-tecnico.html (list: https://www.uma.es/media/files/Resoluci%C3%B3n_definitiva_EQC_2025.pdf, 2026-07-14) | 2026-10-27 | https://ted.europa.eu/en/notice/-/detail/742554-2026 | 193 | exact shared identifier | Rectorado de la Universitat Politècnica de Va: Material de imaginería ecográfica, doppler y por ultrasonidos – Tomógrafo optoacústico para imagen molecular.  |
| EQC2025-009124-P | 2026-04-17 | https://www.ciencia.gob.es/Noticias/2026/abril/resolucion-provisional-adquisicion-equipamiento-cientifico-tecnico.html (list: https://www.uma.es/media/files/Resoluci%C3%B3n_definitiva_EQC_2025.pdf, 2026-07-14) | 2026-11-24 | https://ted.europa.eu/en/notice/-/detail/816658-2026 | 221 | exact shared identifier | Rectorado de la Universidad Miguel Hernández : Aparatos de mecanoterapia – Suministro de dispositivo robótico de marcha asistida para rehabilitación y evalua |
| EQC2025-009177-P | 2026-04-17 | https://www.ciencia.gob.es/Noticias/2026/abril/resolucion-provisional-adquisicion-equipamiento-cientifico-tecnico.html (list: https://www.uma.es/media/files/Resoluci%C3%B3n_definitiva_EQC_2025.pdf, 2026-07-14) | 2026-09-15 | https://ted.europa.eu/en/notice/-/detail/634093-2026 | 151 | exact shared identifier | Fundación del Sector Público Estatal Centro N: Microscopio electrónico de transmisión – Suministro de Crio-Microscopio Electrónico de Transmisión de Última G |
| EQC2025-009163-P | 2026-04-17 | https://www.ciencia.gob.es/Noticias/2026/abril/resolucion-provisional-adquisicion-equipamiento-cientifico-tecnico.html (list: https://www.uma.es/media/files/Resoluci%C3%B3n_definitiva_EQC_2025.pdf, 2026-07-14) | 2026-10-22 | https://ted.europa.eu/en/notice/-/detail/733378-2026 | 188 | exact shared identifier | Rectorado de la Universidad de les Illes Bale: Equipo de laboratorio, óptico y de precisión (excepto gafas) – Suministro de un equipo de espectrometría de ma |
| EQC2025-009467-P | 2026-04-17 | https://www.ciencia.gob.es/Noticias/2026/abril/resolucion-provisional-adquisicion-equipamiento-cientifico-tecnico.html (list: https://www.uma.es/media/files/Resoluci%C3%B3n_definitiva_EQC_2025.pdf, 2026-07-14) | 2026-08-05 | https://ted.europa.eu/en/notice/-/detail/543121-2026 | 110 | exact shared identifier | UNIVERSIDAD PUBLICA DE NAVARRA: Aparatos de detección y análisis – ABR0023/2026 CONTRATACIÓN PARA LA ADQUISICIÓN DE UN ELIPSÓMETRO ESPECTROSCÓ |
| EQC2024-008324-P | 2024-11-07 | https://www.uma.es/media/files/Propuesta_Resolucion_provisional_EQC2024_vf.pdf | 2026-10-05 | https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=D12m93eByAUzjChw4z%2FXvw%3D%3D | 697 | exact shared identifier (code only in tender documents; PLACSP only, not on TED) | CSIC: equipment for recording electrical activity of excitable tissue |
| EQC2024-008053-P | 2024-11-07 | same | 2026-09-08 | https://contractaciopublica.cat/ca/detall-publicacio/b0276242-dcfd-4f50-be41-682fa9e73715/300877928 | 670 | exact shared identifier (in documents; Catalan portal) | Universitat de Barcelona: 3 climate chambers |
| EQC2025-009819-P | 2026-04-17 | ciencia.gob.es news above | 2026-11-16 (prior information notice) | https://ted.europa.eu/en/notice/-/detail/794836-2026 | 213 | exact shared identifier (Viran dataset) | Fundación MEDINA: high-throughput Spectral Shift instrument |

Instrument named in the grant: the 2021 resolution carries the instrument title. Example: EQC2021-006797-P, CNIO (G81972242), "...para pequeño animal de 3T basada en un imán superconductor sin helio..." (budget EUR 899,030), tendered 2024-01-26 as "Equipo de Resonancia Magnética de Alta Resolución 3 Teslas" (TED 54580-2024), 823 days after the provisional list. The 2024 and 2025 lists carry centre and department, not the instrument title.

## Open predictions
File: open_predictions_2025.csv. 2025 call: 266 codes granted (definitive proposal 2026-07-14, final order 2026-09-24); 258 have no tender on TED or in Viran's dataset yet; 207 of them have a budget of EUR 221k or more (largest amount on the row; entity/centre text is parsed from a PDF table and partly garbled, the NIF is reliable). Expected window, from the 2024 cohort's lags applied to the 2025 provisional date (2026-04-17): p10 2026-11-04, median 2027-03-20, p90 2027-09-16. So most of them are due in the next 4 to 10 months; the first ones are coming out now (2 in November 2026). Largest:
- EQC2025-009211-P, NIF G64946387, EUR 2,000,000: FUNDACIO INSTITUT DE RECERCA DE AREA DE MATERIALES AVANZADOS AREA DE MATERIALES AVANZADOS PARA L ENERGIA DE CA
- EQC2025-009818-P, NIF Q0818002H, EUR 1,999,880: UNIVERSIDAD AUTONOMA DE SERVICIO DE MICROSCOPIA SERVICIO DE MICROSCOPIA ELECTRONICA BARCELONA ELECTRONICA
- EQC2025-009620-P, NIF Q1132001G, EUR 1,999,319: SERVICIO CENTRAL DE INVESTIGACION EN UNIVERSIDAD DE CADIZ INVESTIGACION EN CIENCIAS DE LA CIENCIAS DE LA SALUD
- EQC2025-009347-P, NIF Q2918001E, EUR 1,999,128: SERVICIOS CENTRALES DE APOYO A SERVICIOS CENTRALES DE APOYO A LA UNIVERSIDAD DE MALAGA LA INVESTIGACION INVEST
- EQC2025-009334-P, NIF Q2918001E, EUR 1,998,920: UNIVERSIDAD DE MALAGA INGENIERIA DE DPTO. INGENIERIA DE COMUNICACIONES
- EQC2025-009166-P, NIF G62819537, EUR 1,998,920: AGR-INSTITUTO DE CIENCIAS INSTITUTO DE CIENCIAS FOTONICAS AGR-INSTITUTO DE CIENCIAS FOTONICAS FOTONICAS
- EQC2025-009697-P, NIF Q6550005J, EUR 1,994,417: SERVICIOS GENERALES DE APOYO A SERVICIOS GENERALES DE APOYO A LA UNIVERSIDADE DA CORUÑA LA INVESTIGACION (SXAI
- EQC2025-009616-P, NIF Q4118001I, EUR 1,959,940: VICERRECTORADO DE CENTRO DE INVESTIGACIÓN, TECNOLOGÍA UNIVERSIDAD DE SEVILLA INVESTIGACION E INNOVACIÓN (CITIU
- EQC2025-009169-P, NIF Q2818029G, EUR 1,956,361: UNIVERSIDAD CARLOS III DE VICERRECTORADO DE VICERRECTORADO DE POLITICA MADRID INVESTIGACION E INNOVACION CIENT
- EQC2025-009205-P, NIF Q4618001D, EUR 1,954,661: UNIVERSITAT DE VALÈNCIA INSTITUTO DE CIENCIA MOLECULAR INSTITUTO DE CIENCIA MOLECULAR 0

## Other countries
- Same mechanism, verified elsewhere by other researchers: Italy CUP (measured.md), Poland project numbers.
- Same source type, not checked here: Portugal FCT EQUIPAR+2 (PRR RE-C05-i13, EUR 50m, provisional results 2025-11-05 for 186 research units, https://www.fct.pt/wp-content/uploads/2025/11/2025_11_05-NI-Resultados-Provisorios-EQUIPAR2.pdf). A TED full-text search for "EQUIPAR2" returned 0 notices and "EQUIPAR" only matches the Spanish/Portuguese verb, so no shared code found. Germany DFG Großgeräte, France ANR Equipex, US NIH S10 / NSF MRI follow the same "grant list names the instrument" pattern (separate proof files in this folder).
- Spanish regional equivalents (not checked): Galicia, Basque Country (INKER), Andalusia, Madrid calls for scientific equipment; ISCIII "Infraestructuras" for hospitals (BDNS call 638771).

## Limits
- Coverage is small (6 to 7% of research-instrument tenders on TED).
- Hit rate is moderate: 2021 cohort 137 of 217 codes (63%) reached TED within 5 years; 2024 cohort 75 of 315 (24%) within 2 years so far. Many grants are below the EU threshold and go only to PLACSP or regional portals, which I could not scan: contrataciondelsectorpublico.gob.es open-data zips return "Request Rejected" from this box (needs the home-IP machines).
- Codes are assigned at application, not at grant: one 2019 code (list not held) was tendered 125 days before the resolution (EQC2019-006132-P, ICN2, TED 363810-2019). Use the provisional list as the trigger, not the application.
- 2024 signal date is the PDF creation date of the provisional proposal; the AEI publication date of that PDF was not separately checked (the partial order 2024-12-27 is confirmed by AEI page and BDNS; days from it are in pairs.csv, column days_from_final_order).
- 2018 and 2019 code lists not held (university copies return 403), so those cohorts have no hit rate.
- TED XML was fetched for 1,280 of 1,321 matching notices; the rest were scanned on API fields only.

## How to rerun
```
P=/home/ubuntu/work/prompthack-viran/hackathon/signals/proof/es-aei-equipment
W=/bulk2/runs/prompthack-viran/work/es-aei-equipment
python3 -I $P/ted_pull.py $W/ted EQC2018 EQC2019 EQC2021 EQC2024 EQC2025      # TED full-text hits (cached)
bash $P/fetch_xml.sh $W/xml <publication numbers>                              # notice XML
pdftotext -layout $W/pdf/pp2024.pdf $W/pdf/pp2024.txt;   # PDFs: curl the uma.es URLs in Sources to $W/pdf/{rd2021,pp2024,rd2025}.pdf
 python3 -I $P/parse_res.py $W/pdf/pp2024.txt 2024 $P/grants_2024.json   # same for rd2021 2021, rd2025 2025
python3 -I $P/build.py $W/ted $W/xml        # pairs.csv, lead days per cohort, open_2025.json
python3 -I $P/forward.py                    # open_predictions_2025.csv
python3 -I $P/ted_cov.py $W/ted_cov_es_cn_2025_2026.json '<query in file>' ; python3 -I $P/coverage.py $W/ted_cov_es_cn_2025_2026.json $W/ted $W/xml
/bulk2/runs/prompthack-viran/venv/bin/python -I $P/hf_eqc.py   # Viran dataset
curl 'https://www.infosubvenciones.es/bdnstrans/api/concesiones/busqueda?numeroConvocatoria=844319&pageSize=1000&vpd=GE'   # BDNS
```
