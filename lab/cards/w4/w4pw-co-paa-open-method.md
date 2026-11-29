# PARTIAL: Colombia: plan line with an open planned method, then the open competitive process created from that line

**Idea.** The plan line states the planned procurement method. Lines planned as an open method are the ones a seller can bid on; special-regime and direct lines rarely end in an open call.
**Rule.** If a Colombian body's annual purchase plan, published by the end of February and not revised since, lists a line of COP 100 million or more whose planned method is an open competitive one (seleccion abreviada, minima cuantia, licitacion publica, concurso de meritos, subasta inversa), expect an open competitive SECOP II process created from that very line within 180 days of the plan's publication.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** SECOP II Plan Anual de Adquisiciones, line detail (datos.gov.co dataset 9sue-ezhx, CC BY-SA 4.0) + plan headers (b6m4-qgqv)

**Verdict: PARTIAL.** fails: hit rate (9.6%, 95% interval 7.7% to 12% (lower end must reach 10%))

| | |
|---|---|
| Signals | 742 in the file, 742 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 9.6%: 71 of 742 (95% interval 7.7% to 12%) |
| Baseline 1: same organisations, random days away from the signal's own window | 89% (organisation level; after the signal: 87%; n=731) |
| Baseline 2: matched organisations without the signal | 91% (110 control organisations) |
| Same organisations, same length of time just before the signal | 91% |
| Lift over random days | 0.98 (95% interval 0.95 to 1.02) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 0.96 (95% interval 0.93 to 1.00) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 4 of 133 codes ever seen in a notice |
| Lead time (signal to tender) | median 91.0 days; middle half 33.5 to 114.5; 78% at least 30 days ahead (n=71) |
| Real tenders in scope | 2638; caught 92 (3.5%); missed 2546 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the open call after the plan is published
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 742 | 4.7% (35) | 1.4% (38 of 2638) | 0.99 |
| balanced | 180 | 742 | 9.6% (71) | 3.5% (92 of 2638) | 0.98 |
| wide | 270 | 742 | 13% (96) | 5.4% (143 of 2638) | 1.03 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 742 scoreable signals (need 30)
- FAIL **hit rate**: 9.6%, 95% interval 7.7% to 12% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 1 of 112 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 0.98 (95% interval 0.95 to 1.02) over a baseline of 89%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0.9% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 91.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-01-31: before 10% (65 of 628), after 5.3% (6 of 114)

## Leakage
- Signals with any linked tender: 112. Tender on or before the signal (and none after): 1. Same procedure as the signal: 0. Share not ahead: 0.9%.
- Hits inside 7 days: 2 (2.8%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 133; already in a notice on or before the signal date: 4; only ever in awards, direct awards or prior notices (no call): 21.

## Out of time
- cut 2026-01-31: before 10% (65 of 628), after 5.3% (6 of 114). Holds.

## Organisations
- 55 organisations in the signals, 54 found as buyers in the corpus (54 exact name, 0 by name inside name, 0 by key words, 0 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2026-01-26: GOBERNACION DEL CHOCÓ. [710188293], LAS TECNOLOGIAS DE LA INFORMACION Y LA COMUNICACION TIC COMO HERRAMIENTAS PARA MODERNIZACION DEL DEPARTAMENTO DEL CHOCO | UNSPSC 82121503 | planned Mayo 2026 | MINIMA CUANTIA (MARKETPLACECO1663787642). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1663787642)  
  **Predicted** If a Colombian body's annual purchase plan, published by the end of February and not revised since, lists a line of COP 100 million or more whose planned method is an open competitive one (seleccion abreviada, minima cuantia, licitacion publica, concurso de meritos, subasta inversa), expect an open competitive SECOP II process created from that very line within 180 days of the plan's publication. Window closes 2026-07-25.  
  **Happened** 2026-04-27, 91 days later: GOBERNACION DEL CHOCÓ. [710188293], CONSULTORIA. [secop2:CO1.NTC.10244065](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.10244065)
- **Saw** 2026-01-26: GOBERNACION DEL CHOCÓ. [710188293], CONTRATAR A UN OPERADOR LOGISTICO PARA LA CELEBRACION Y EVENTOS DE LA SECRETARIA DE DESARROLLO ECONOMICO DEL DEPARTAMENTO DEL CHOCO | UNSPSC 21111602;24131501;25101913;25101911;24131503 | planned Abril 2026 | MINIMA CUANTIA (MARKETPLACECO1663787458). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1663787458)  
  **Predicted** If a Colombian body's annual purchase plan, published by the end of February and not revised since, lists a line of COP 100 million or more whose planned method is an open competitive one (seleccion abreviada, minima cuantia, licitacion publica, concurso de meritos, subasta inversa), expect an open competitive SECOP II process created from that very line within 180 days of the plan's publication. Window closes 2026-07-25.  
  **Happened** 2026-05-20, 114 days later: GOBERNACION DEL CHOCÓ. [710188293], SEMANA DE LA PRODUCTIVIDAD; COMPETITIVIDAD E INNOVACIÓN DEL DEPARTAMENTO DEL CHOCÓ.. [secop2:CO1.NTC.10312974](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.10312974)
- **Saw** 2026-01-29: MUNICIPIO DE AGUADAS [704661545], PRESTACION DE SERVICIOS DE MANTENIMIENTO PREVENTIVO Y CORRECTIVO A TODO COSTO; ASI COMO EL SUMINISTRO DE REPUESTOS E INSUMOS PARA EL ADECUAD | UNSPSC 73152108 | planned Enero 2026 | SELECCION ABREVIADA DE MENOR CUANTIA (MARKETPLACECO1666528278). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1666528278)  
  **Predicted** If a Colombian body's annual purchase plan, published by the end of February and not revised since, lists a line of COP 100 million or more whose planned method is an open competitive one (seleccion abreviada, minima cuantia, licitacion publica, concurso de meritos, subasta inversa), expect an open competitive SECOP II process created from that very line within 180 days of the plan's publication. Window closes 2026-07-28.  
  **Happened** 2026-02-16, 18 days later: MUNICIPIO DE AGUADAS [704661545], PRESTACION DE SERVICIOS DE MANTENIMIENTO PREVENTIVO Y CORRECTIVO A TODO COSTO; ASI COMO EL SUMINISTRO DE REPUESTOS E INSUMOS PARA EL ADECUADO FUNCIONAMIENTO DE LOS AUTOMOTORES Y MO. [secop2:CO1.NTC.10034850](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.10034850)
- **Saw** 2026-01-29: MUNICIPIO DE AGUADAS [704661545], SUMINISTRO TENIS | UNSPSC 53111901 | planned Marzo 2026 | SELECCION ABREVIADA CON SUBASTA INVERSA (MARKETPLACECO1666528347). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1666528347)  
  **Predicted** If a Colombian body's annual purchase plan, published by the end of February and not revised since, lists a line of COP 100 million or more whose planned method is an open competitive one (seleccion abreviada, minima cuantia, licitacion publica, concurso de meritos, subasta inversa), expect an open competitive SECOP II process created from that very line within 180 days of the plan's publication. Window closes 2026-07-28.  
  **Happened** 2026-06-26, 148 days later: MUNICIPIO DE AGUADAS [704661545], ADQUISICIÓN DE IMPLEMENTOS DEPORTIVOS PARA EL DESARROLLO DE ACTIVIDADES ENCAMINADAS AL FOMENTO DE ESTILOS DE VIDA SALUDABLE CON LOS NIÑOS; NIÑAS Y ADOLESCENTES EN LAS DIFERENTES IN. [secop2:CO1.NTC.10420520](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.10420520)
- **Saw** 2026-01-30: ALCALDIA MUNICIPAL SAN CARLOS [701263113], FOMENTAR EL DESARROLLO TERRITORIAL DEL MUNICIPIO DE SAN CARLOS-ANTIOQUIA; A TRAVES DE ACTIVIDADES DE MANTENIMIENTO PREVENTIVO Y CORRECTIVO A | UNSPSC 25191700;22101700;78181502;78181503;78181505 | planned Febrero 2026 | SELECCION ABREVIADA DE MENOR CUANTIA (MARKETPLACECO1667058368). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1667058368)  
  **Predicted** If a Colombian body's annual purchase plan, published by the end of February and not revised since, lists a line of COP 100 million or more whose planned method is an open competitive one (seleccion abreviada, minima cuantia, licitacion publica, concurso de meritos, subasta inversa), expect an open competitive SECOP II process created from that very line within 180 days of the plan's publication. Window closes 2026-07-29.  
  **Happened** 2026-03-04, 33 days later: ALCALDIA MUNICIPAL SAN CARLOS [701263113], FOMENTAR EL DESARROLLO TERRITORIAL DEL MUNICIPIO DE SAN CARLOS-ANTIOQUIA; A TRAVÉS DE ACTIVIDADES DE MANTENIMIENTO PREVENTIVO Y CORRECTIVO AL PARQUE AUTOMOTOR; DESTINADOS AL DESARR. [secop2:CO1.NTC.10093303](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.10093303)

Signals with no tender (false alarms): 2025-12-02 CONTRALORIA GENERAL DE LA REPUBLICA GERENCIA DEPARTAMENTAL COLEGIADA DE BOLIVAR [708637244] (MARKETPLACECO1647103508); 2026-01-27 SOCIEDAD DE TELEVISIÓN DE CALDAS QUINDÍO Y RISARALDA LTDA [702239732] (MARKETPLACECO1664821779); 2026-01-30 IE SAN SEBASTIAN DE YASCUAL [719366247] (MARKETPLACECO1667795939).
Tenders with no signal (misses): [secop2:CO1.NTC.11278187](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.11278187) 2026-11-25; [secop2:CO1.NTC.11278770](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.11278770) 2026-11-25; [secop2:CO1.NTC.11279329](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.11279329) 2026-11-25.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-01 to 2026-11-25; plus lab/corpus_extra/w4pw-co-secop2-processes.jsonl (445361 tenders). Thresholds: lab/bench.py, top of file.
