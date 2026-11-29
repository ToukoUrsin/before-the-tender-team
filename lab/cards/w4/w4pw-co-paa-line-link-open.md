# PARTIAL: Colombia: annual purchase plan line, then an open competitive process created from that line (strict)

**Idea.** Same as the line-link rule, but only open competitive processes count as the tender; special-regime publications and direct contracts do not.
**Rule.** If a Colombian body's annual purchase plan, published by the end of February and not revised since, lists a line of COP 100 million or more, expect an OPEN competitive SECOP II process (licitacion, seleccion abreviada, minima cuantia, concurso, special regime with offers) created from that very line within 270 days of the plan's publication.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** SECOP II Plan Anual de Adquisiciones, line detail (datos.gov.co dataset 9sue-ezhx, CC BY-SA 4.0) + plan headers (b6m4-qgqv)

**Verdict: PARTIAL.** fails: hit rate (2.3%, 95% interval 1.9% to 2.6% (lower end must reach 10%))

| | |
|---|---|
| Signals | 8125 in the file, 7499 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 2.3%: 170 of 7499 (95% interval 1.9% to 2.6%) |
| Baseline 1: same organisations, random days away from the signal's own window | 40% (organisation level; after the signal: 40%; n=7262) |
| Baseline 2: matched organisations without the signal | 67% (88 control organisations) |
| Same organisations, same length of time just before the signal | 45% |
| Lift over random days | 0.99 (95% interval 0.95 to 1.03) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 0.59 (95% interval 0.58 to 0.61) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 175 of 1670 codes ever seen in a notice |
| Lead time (signal to tender) | median 99.0 days; middle half 41.2 to 162.0; 80% at least 30 days ahead (n=170) |
| Real tenders in scope | 4253; caught 265 (6.2%); missed 3988 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: which plan lines count, by planned month
Fewer false alarms: keep only the strictest source. Fewer misses: add the looser sources.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | ["planned for a later month"] | 1948 | 5.0% (97) | 3.1% (132 of 4253) | 0.98 |
| balanced | ["planned for a later month", "planned for the publication month or earlier"] | 7499 | 2.3% (170) | 6.2% (265 of 4253) | 0.99 |
| wide | ["planned for a later month", "planned for the publication month or earlier", "no month stated"] | 8125 | 2.1% (172) | 6.3% (267 of 4253) | 0.97 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 7499 scoreable signals (need 30)
- FAIL **hit rate**: 2.3%, 95% interval 1.9% to 2.6% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 8 of 200 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 0.99 (95% interval 0.95 to 1.03) over a baseline of 40%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 3.0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 99.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-01-30: before 2.4% (129 of 5329), after 1.9% (41 of 2170)

## Leakage
- Signals with any linked tender: 200. Tender on or before the signal (and none after): 6. Same procedure as the signal: 0. Share not ahead: 3.0%.
- Hits inside 7 days: 5 (2.9%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 1670; already in a notice on or before the signal date: 175; only ever in awards, direct awards or prior notices (no call): 1470.

## Out of time
- cut 2026-01-30: before 2.4% (129 of 5329), after 1.9% (41 of 2170). Holds.

## Organisations
- 581 organisations in the signals, 575 found as buyers in the corpus (571 exact name, 0 by name inside name, 4 by key words, 0 by national id); 6 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2026-01-07: MUNICIPIO DE BOYACA [703949370], IMPLEMENTACION Y EJECUCION DEL PROGRAMA PAE COMO ESTRATEGIA PARA GARANTIZAR LOS DERECHOS A LA EDUCACION Y LA ALIMENTACION ADECUADA DE LOS ES | UNSPSC 85151605 | planned Enero 2026 | No Definido (MARKETPLACECO1657726194). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1657726194)  
  **Predicted** If a Colombian body's annual purchase plan, published by the end of February and not revised since, lists a line of COP 100 million or more, expect an OPEN competitive SECOP II process (licitacion, seleccion abreviada, minima cuantia, concurso, special regime with offers) created from that very line within 270 days of the plan's publication. Window closes 2026-10-04.  
  **Happened** 2026-08-24, 229 days later: MUNICIPIO DE BOYACA [703949370], PLAN DE ALIMENTACION ESCOLAR PAE 2026. [secop2:CO1.NTC.10765324](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.10765324)
- **Saw** 2026-01-15: METROLINEA S.A [704323872], ALQUILER O ARRENDAMIENTO OPERATIVO DE 15 BUSES PADRONES | UNSPSC 78111802;78111803;78111808 | planned Enero 2026 | No Definido (MARKETPLACECO1659857025). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1659857025)  
  **Predicted** If a Colombian body's annual purchase plan, published by the end of February and not revised since, lists a line of COP 100 million or more, expect an OPEN competitive SECOP II process (licitacion, seleccion abreviada, minima cuantia, concurso, special regime with offers) created from that very line within 270 days of the plan's publication. Window closes 2026-10-12.  
  **Happened** 2026-01-30, 15 days later: METROLINEA S.A [704323872], ARRENDAMIENTO DE QUINCE (15) VEHÍCULOS TIPO PADRÓN DUAL CON MANTENIMIENTO INCLUIDO PARA LA PRESTACIÓN DEL SERVICIO PÚBLICO DE TRANSPORTE EN LA INFRAESTRUCTURA DEL SITM DEL ÁREA MET. [secop2:CO1.NTC.9932863](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.9932863)
- **Saw** 2026-01-26: GOBERNACION DEL CHOCÓ. [710188293], ALQUILER DE OFICINA EN DONDE FUNCIONARA EL PROGRAMA DE ANTI CONTRABANDO Y LA OFICINA DE COBRO PERSUASIVO Y COACTIVO | UNSPSC 80131500 | planned Abril 2026 | MINIMA CUANTIA (MARKETPLACECO1663787690). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1663787690)  
  **Predicted** If a Colombian body's annual purchase plan, published by the end of February and not revised since, lists a line of COP 100 million or more, expect an OPEN competitive SECOP II process (licitacion, seleccion abreviada, minima cuantia, concurso, special regime with offers) created from that very line within 270 days of the plan's publication. Window closes 2026-10-23.  
  **Happened** 2026-05-04, 98 days later: GOBERNACION DEL CHOCÓ. [710188293], MINIMA CUANTIA. [secop2:CO1.NTC.10264984](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.10264984)
- **Saw** 2026-01-30: ALCALDIA MUNICIPAL SAN CARLOS [701263113], SUMINISTRO DE MATERIALES E INSUMOS DE CONSTRUCCION Y FERRETERIA PARA EL MANTENIMIENTO Y ADECUACION DE LOS BIENES DE USO PUBLICO; VIAS URBANA | UNSPSC 11111700;30102403;30121709;30151508;31211502 | planned Enero 2026 | SELECCION ABREVIADA DE MENOR CUANTIA (MARKETPLACECO1667058352). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1667058352)  
  **Predicted** If a Colombian body's annual purchase plan, published by the end of February and not revised since, lists a line of COP 100 million or more, expect an OPEN competitive SECOP II process (licitacion, seleccion abreviada, minima cuantia, concurso, special regime with offers) created from that very line within 270 days of the plan's publication. Window closes 2026-10-27.  
  **Happened** 2026-07-08, 159 days later: ALCALDIA MUNICIPAL SAN CARLOS [701263113], CSA-001-2026 copia (Manifestación de interés (Menor Cuantía)) (Presentación de oferta). [secop2:CO1.NTC.10478487](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.10478487)
- **Saw** 2026-02-12: MUNICIPIO DE ASTREA [702157108], MEJORAMIENTO DE LA INFRAESTRUCTURA RED VIAL; EN EL MUNICIPIO DE ASTREA; CESAR | UNSPSC 95111600;72141000;72141001;72141003 | planned Febrero 2026 | No Definido (MARKETPLACECO1670038770). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1670038770)  
  **Predicted** If a Colombian body's annual purchase plan, published by the end of February and not revised since, lists a line of COP 100 million or more, expect an OPEN competitive SECOP II process (licitacion, seleccion abreviada, minima cuantia, concurso, special regime with offers) created from that very line within 270 days of the plan's publication. Window closes 2026-11-09.  
  **Happened** 2026-03-25, 41 days later: MUNICIPIO DE ASTREA [702157108], MEJORAMIENTO DE LA VÍA QUE CONDUCE DESDE LA YE PAVÍA HASTA EL LÍMITE CON MAGDALENA EN LA VEREDA BÉLGICA EN EL MUNICIPIO DE ASTREA; DEPARTAMENTO DEL CESAR. [secop2:CO1.NTC.10154598](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.10154598)

Signals with no tender (false alarms): 2025-12-02 CONTRALORIA GENERAL DE LA REPUBLICA GERENCIA DEPARTAMENTAL COLEGIADA DE BOLIVAR [708637244] (MARKETPLACECO1647103505); 2026-01-27 UNIVERSIDAD MILITAR NUEVA GRANADA** [701723561] (MARKETPLACECO1664756785); 2026-01-30 POSITIVA S.A [701350050] (MARKETPLACECO1667592696).
Tenders with no signal (misses): [secop2:CO1.NTC.11278104](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.11278104) 2026-11-25; [secop2:CO1.NTC.11278187](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.11278187) 2026-11-25; [secop2:CO1.NTC.11278770](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.11278770) 2026-11-25.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-01 to 2026-11-25; plus lab/corpus_extra/w4pw-co-secop2-processes.jsonl (445361 tenders). Thresholds: lab/bench.py, top of file.
