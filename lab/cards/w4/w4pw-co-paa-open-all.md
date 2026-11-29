# PARTIAL: Colombia: any plan line, then the open competitive process created from that line (comparison file for the open-method card)

**Idea.** Same lines as w4pw-co-paa-line-link (all planned methods), same window knob as w4pw-co-paa-open-method, only open competitive processes count as the tender.
**Rule.** If a Colombian body's annual purchase plan, published by the end of February and not revised since, lists a line of COP 100 million or more (any planned method), expect an open competitive SECOP II process created from that very line within 180 days of the plan's publication.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** SECOP II Plan Anual de Adquisiciones, line detail (datos.gov.co dataset 9sue-ezhx, CC BY-SA 4.0) + plan headers (b6m4-qgqv)

**Verdict: PARTIAL.** fails: hit rate (1.6%, 95% interval 1.4% to 1.9% (lower end must reach 10%))

| | |
|---|---|
| Signals | 8125 in the file, 8125 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 1.6%: 133 of 8125 (95% interval 1.4% to 1.9%) |
| Baseline 1: same organisations, random days away from the signal's own window | 36% (organisation level; after the signal: 38%; n=7969) |
| Baseline 2: matched organisations without the signal | 52% (88 control organisations) |
| Same organisations, same length of time just before the signal | 41% |
| Lift over random days | 1.05 (95% interval 1.01 to 1.09) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 0.72 (95% interval 0.70 to 0.75) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 175 of 1670 codes ever seen in a notice |
| Lead time (signal to tender) | median 84.0 days; middle half 28.0 to 114.0; 74% at least 30 days ahead (n=133) |
| Real tenders in scope | 4253; caught 187 (4.4%); missed 4066 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the open call after the plan is published
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 8125 | 0.9% (72) | 2.1% (90 of 4253) | 0.95 |
| balanced | 180 | 8125 | 1.6% (133) | 4.4% (187 of 4253) | 1.05 |
| wide | 270 | 8125 | 2.1% (172) | 6.3% (267 of 4253) | 0.97 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 8125 scoreable signals (need 30)
- FAIL **hit rate**: 1.6%, 95% interval 1.4% to 1.9% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 8 of 200 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.05 (95% interval 1.01 to 1.09) over a baseline of 36%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 3.0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 84.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-01-31: before 1.6% (107 of 6741), after 1.9% (26 of 1384)

## Leakage
- Signals with any linked tender: 200. Tender on or before the signal (and none after): 6. Same procedure as the signal: 0. Share not ahead: 3.0%.
- Hits inside 7 days: 5 (3.8%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 1670; already in a notice on or before the signal date: 175; only ever in awards, direct awards or prior notices (no call): 1470.

## Out of time
- cut 2026-01-31: before 1.6% (107 of 6741), after 1.9% (26 of 1384). Holds.

## Organisations
- 581 organisations in the signals, 575 found as buyers in the corpus (571 exact name, 0 by name inside name, 4 by key words, 0 by national id); 6 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2026-01-26: GOBERNACION DEL CHOCÓ. [710188293], CONTRATACION DEL TALENTO HUMANO DE CARACTER PROFESIONAL Y ESPECIALIZADO QUE DESARROLLE FUNCIONES OPERATIVO Y TECNICO (10 PERSONAS) | UNSPSC 80111600;80111620;80111604 | planned Febrero 2026 | CONTRATACION DIRECTA (MARKETPLACECO1663787275). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1663787275)  
  **Predicted** If a Colombian body's annual purchase plan, published by the end of February and not revised since, lists a line of COP 100 million or more (any planned method), expect an open competitive SECOP II process created from that very line within 180 days of the plan's publication. Window closes 2026-07-25.  
  **Happened** 2026-05-20, 114 days later: GOBERNACION DEL CHOCÓ. [710188293], S.A-GDCH-002SS DE 2026 (Manifestación de interés (Menor Cuantía)) (Presentación de oferta). [secop2:CO1.NTC.10312888](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.10312888)
- **Saw** 2026-01-28: ALCALDIA MUNICIPIO DE CUCAITA [701638074], AUNAR ESFUERZOS ADMINISTRATIVOS; TECNICOS FINANCIEROS Y LOGISTICOS PARA PROMOVER LAS MANIFESTACIONES CULTURALES; EXPRESIONES ARTISTICAS DENT | UNSPSC 93141700 | planned Enero 2026 | CONTRATACION REGIMEN ESPECIAL (CON OFERTAS) (MARKETPLACECO1665578523). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1665578523)  
  **Predicted** If a Colombian body's annual purchase plan, published by the end of February and not revised since, lists a line of COP 100 million or more (any planned method), expect an open competitive SECOP II process created from that very line within 180 days of the plan's publication. Window closes 2026-07-27.  
  **Happened** 2026-04-22, 84 days later: ALCALDIA MUNICIPIO DE CUCAITA [701638074], PRESTACION DE SERVICIOS LOGISTICOS Y ADQUISICION DE ELEMENTOS NECESARIOS PARA LA REALIZACION DE EVENTOS DE CARACTER CULTURAL E INSTITUCIONAL EN EL MUNICIPIO DE CUCAITA. [secop2:CO1.NTC.10232158](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.10232158)
- **Saw** 2026-01-29: MUNICIPIO DE CUBARA BOYACA [703750323], OPTIMIZACION DEL ALUMBRADO PUBLICO EN LA ZONA URBANA DEL MUNICIPIO DE CUBARA | UNSPSC 39101600;39111800;72151501 | planned Abril 2026 | SELECCION ABREVIADA DE MENOR CUANTIA (MARKETPLACECO1666412767). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1666412767)  
  **Predicted** If a Colombian body's annual purchase plan, published by the end of February and not revised since, lists a line of COP 100 million or more (any planned method), expect an open competitive SECOP II process created from that very line within 180 days of the plan's publication. Window closes 2026-07-28.  
  **Happened** 2026-02-26, 28 days later: MUNICIPIO DE CUBARA BOYACA [703750323], SUMINISTRO DE MATERIALES ELÉCTRICOS REQUERIDOS PARA EL MANTENIMIENTO PREVENTIVO Y CORRECTIVO DEL SISTEMA DE ALUMBRADO PÚBLICO EN PARQUES Y PLAZOLETAS DEL MUNICIPIO DE CUBÁRA; DEPAR. [secop2:CO1.NTC.10073355](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.10073355)
- **Saw** 2026-01-29: MUNICIPIO DE AGUADAS [704661545], SUMINISTRO TENIS | UNSPSC 53111901 | planned Marzo 2026 | SELECCION ABREVIADA CON SUBASTA INVERSA (MARKETPLACECO1666528347). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1666528347)  
  **Predicted** If a Colombian body's annual purchase plan, published by the end of February and not revised since, lists a line of COP 100 million or more (any planned method), expect an open competitive SECOP II process created from that very line within 180 days of the plan's publication. Window closes 2026-07-28.  
  **Happened** 2026-06-26, 148 days later: MUNICIPIO DE AGUADAS [704661545], ADQUISICIÓN DE IMPLEMENTOS DEPORTIVOS PARA EL DESARROLLO DE ACTIVIDADES ENCAMINADAS AL FOMENTO DE ESTILOS DE VIDA SALUDABLE CON LOS NIÑOS; NIÑAS Y ADOLESCENTES EN LAS DIFERENTES IN. [secop2:CO1.NTC.10420520](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.10420520)
- **Saw** 2026-02-12: MUNICIPIO DE ASTREA [702157108], APOYO PARA EL FORTALECIMIENTO DEL BUEN GOBIERNO PARA EL RESPETO Y GARANTIA DE LOS DERECHOS HUMANOS EN EL MUNICIPIO DE ASTREA; CESAR | UNSPSC 80111600 | planned Enero 2026 | No Definido (MARKETPLACECO1670038784). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1670038784)  
  **Predicted** If a Colombian body's annual purchase plan, published by the end of February and not revised since, lists a line of COP 100 million or more (any planned method), expect an open competitive SECOP II process created from that very line within 180 days of the plan's publication. Window closes 2026-08-11.  
  **Happened** 2026-02-24, 12 days later: MUNICIPIO DE ASTREA [702157108], INTERVENTORÍA TÉCNICA; ADMINISTRATIVA Y FINANCIERA A LA PRESTACIÓN DEL SERVICIO DE ALUMBRADO PÚBLICO EN EL MUNICIPIO DE ASTREA; CESAR. [secop2:CO1.NTC.10062971](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.10062971)

Signals with no tender (false alarms): 2025-12-02 CONTRALORIA GENERAL DE LA REPUBLICA GERENCIA DEPARTAMENTAL COLEGIADA DE BOLIVAR [708637244] (MARKETPLACECO1647103505); 2026-01-27 UNIVERSIDAD MILITAR NUEVA GRANADA** [701723561] (MARKETPLACECO1664757691); 2026-01-30 ESENTTIA S.A. [719761322] (MARKETPLACECO1667663166).
Tenders with no signal (misses): [secop2:CO1.NTC.11278104](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.11278104) 2026-11-25; [secop2:CO1.NTC.11278187](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.11278187) 2026-11-25; [secop2:CO1.NTC.11278770](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.11278770) 2026-11-25.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-01 to 2026-11-25; plus lab/corpus_extra/w4pw-co-secop2-processes.jsonl (445361 tenders). Thresholds: lab/bench.py, top of file.
