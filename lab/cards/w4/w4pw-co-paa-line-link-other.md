# PROVEN: Colombia: annual purchase plan line then its process, other lines

**Idea.** Sector cut of w4pw-co-paa-line-link: lines whose first UNSPSC code is in segment outside 41, 42, 72, 30, 95, 43, 81, 25, 78, 26, 15.
**Rule.** If a Colombian body's annual purchase plan, published by the end of February and not revised since, lists a line of COP 100 million or more, expect the SECOP II procurement process created from that very line (open call or special-regime process, not a direct contract) within 270 days of the plan's publication.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** SECOP II Plan Anual de Adquisiciones, line detail (datos.gov.co dataset 9sue-ezhx, CC BY-SA 4.0) + plan headers (b6m4-qgqv)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 5749 in the file, 5325 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 17%: 925 of 5325 (95% interval 16% to 18%) |
| Baseline 1: same organisations, random days away from the signal's own window | 98% (organisation level; after the signal: 99%; n=5228) |
| Baseline 2: matched organisations without the signal | 98% (218 control organisations) |
| Same organisations, same length of time just before the signal | 99% |
| Lift over random days | 1.00 (95% interval 1.00 to 1.01) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.01 (95% interval 1.00 to 1.01) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 141 of 1184 codes ever seen in a notice |
| Lead time (signal to tender) | median 34.0 days; middle half 8.0 to 178.0; 52% at least 30 days ahead (n=925) |
| Real tenders in scope | 178097; caught 32561 (18%); missed 145536 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: which plan lines count, by planned month
Fewer false alarms: keep only the strictest source. Fewer misses: add the looser sources.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | ["planned for a later month"] | 1190 | 14% (170) | 0.7% (1176 of 178097) | 1.00 |
| balanced | ["planned for a later month", "planned for the publication month or earlier"] | 5325 | 17% (925) | 18% (32561 of 178097) | 1.00 |
| wide | ["planned for a later month", "planned for the publication month or earlier", "no month stated"] | 5749 | 16% (940) | 19% (33191 of 178097) | 1.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 5325 scoreable signals (need 30)
- PASS **hit rate**: 17%, 95% interval 16% to 18% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 103 of 1061 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.00 (95% interval 1.00 to 1.01) over a baseline of 98%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 2.1% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 34.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-01-30: before 17% (664 of 3802), after 17% (261 of 1523)

## Leakage
- Signals with any linked tender: 1061. Tender on or before the signal (and none after): 22. Same procedure as the signal: 0. Share not ahead: 2.1%.
- Hits inside 7 days: 184 (20%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 1184; already in a notice on or before the signal date: 141; only ever in awards, direct awards or prior notices (no call): 123.

## Out of time
- cut 2026-01-30: before 17% (664 of 3802), after 17% (261 of 1523). Holds.

## Organisations
- 520 organisations in the signals, 515 found as buyers in the corpus (513 exact name, 0 by name inside name, 2 by key words, 0 by national id); 5 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2026-01-02: E.S.E. HOSPITAL FRAY LUIS DE LEON [704356708], GARANTIZAR ACTIVIDADES EXTRA MURALES DE GESTION DEL RIESGO PARA LA INTERVENCION PRIMARIA EN SALUD; BAJO EL PROGRAMA DE MEDICO EN TU CASA | UNSPSC 85111500 | planned Enero 2026 | CONTRATACION DIRECTA (MARKETPLACECO1657107827). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1657107827)  
  **Predicted** If a Colombian body's annual purchase plan, published by the end of February and not revised since, lists a line of COP 100 million or more, expect the SECOP II procurement process created from that very line (open call or special-regime process, not a direct contract) within 270 days of the plan's publication. Window closes 2026-09-29.  
  **Happened** 2026-01-10, 8 days later: E.S.E. HOSPITAL FRAY LUIS DE LEON [704356708], PRESTACION DE SERVICIOS Y APOYO A LA GESTION. [secop2:CO1.NTC.9455930](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.9455930)
- **Saw** 2026-01-23: HOSPITAL SAN VICENTE FERRER ESE [704246693], TRANSPORTE DE PERSONAL | UNSPSC 20102301 | planned Enero 2026 | CONTRATACION REGIMEN ESPECIAL (MARKETPLACECO1663061774). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1663061774)  
  **Predicted** If a Colombian body's annual purchase plan, published by the end of February and not revised since, lists a line of COP 100 million or more, expect the SECOP II procurement process created from that very line (open call or special-regime process, not a direct contract) within 270 days of the plan's publication. Window closes 2026-10-20.  
  **Happened** 2026-01-26, 3 days later: HOSPITAL SAN VICENTE FERRER ESE [704246693], PRESTACIÓN DE SERVICIOS DE TRANSPORTE A TODO COSTO PARA EL PERSONAL DE LA E.S.E. QUE DESARROLLA LAS DIFERENTES ACTIVIDADES DEL PROGRAMA DE FORTALECIMIENTO TERRITORIAL EN ATENCIÓN P. [secop2:CO1.NTC.9785176](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.9785176)
- **Saw** 2026-01-26: GOBERNACION DEL CHOCÓ. [710188293], CONTRATAR OPERADOR LOGISTICO PARA DESARROLLAR LAS ACTIVIDADES DE APOYO Y ATENCION INTEGRAL A NIÑOS; NIÑAS; ADOLESCENTES Y JOVENES; CON EL FI | UNSPSC 50192500;52161509;90111601;49161504;53102900 | planned Enero 2026 | CONTRATACION DIRECTA (MARKETPLACECO1663787572). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1663787572)  
  **Predicted** If a Colombian body's annual purchase plan, published by the end of February and not revised since, lists a line of COP 100 million or more, expect the SECOP II procurement process created from that very line (open call or special-regime process, not a direct contract) within 270 days of the plan's publication. Window closes 2026-10-23.  
  **Happened** 2026-07-23, 178 days later: GOBERNACION DEL CHOCÓ. [710188293], CONVENIO DE ASOCIACIÓN ENTORNOS PROTECTORES PARA LA VIDA. [secop2:CO1.NTC.10566449](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.10566449)
- **Saw** 2026-01-28: ESE HOSPITAL SAN VICENTE DE PAUL ANSERMA CALDAS [704019355], ADQUISICION DE MAQUINARIA Y EQUIPO; DE EQUIPOS DE LABORATORIO; DE EQUIPO CLINICO | UNSPSC 85121800 | planned Enero 2026 | CONTRATACION REGIMEN ESPECIAL (MARKETPLACECO1661902036). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1661902036)  
  **Predicted** If a Colombian body's annual purchase plan, published by the end of February and not revised since, lists a line of COP 100 million or more, expect the SECOP II procurement process created from that very line (open call or special-regime process, not a direct contract) within 270 days of the plan's publication. Window closes 2026-10-25.  
  **Happened** 2026-03-03, 34 days later: ESE HOSPITAL SAN VICENTE DE PAUL ANSERMA CALDAS [704019355], PRESTAR LOS SERVICIOS PARA INSTALACION DEL SISTEMA DE DISTRIBUCION DE AIRE Y OXIGENO MEDICINAL GRUPO QUIRURGICO PARA LA ESE HOSPITAL SAN VICENTE DE PAUL DE ANSERMA CALDAS. [secop2:CO1.NTC.10088004](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.10088004)
- **Saw** 2026-02-06: HOSPITAL DEL MUNICIPIO DE SAN ZENON E.S.E. [719945032], COMPRA DE MEDICAMENTOS Y PRODUCTOS FARMACEUTICOS; MATERIAL PARA RAYOS X; MATERIAL DE LABORATORIO; MATERIAL MEDICO QUIRURGICO Y MATERIAL DE O | UNSPSC 51161812;51161606;51142121;51142109;51142106 | planned Enero 2026 | CONTRATACION REGIMEN ESPECIAL (MARKETPLACECO1669122455). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1669122455)  
  **Predicted** If a Colombian body's annual purchase plan, published by the end of February and not revised since, lists a line of COP 100 million or more, expect the SECOP II procurement process created from that very line (open call or special-regime process, not a direct contract) within 270 days of the plan's publication. Window closes 2026-11-03.  
  **Happened** 2026-10-13, 249 days later: HOSPITAL DEL MUNICIPIO DE SAN ZENON E.S.E. [719945032], CONTRATO DE SUMINISTRO197-2026. [secop2:CO1.NTC.11055945](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.11055945)

Signals with no tender (false alarms): 2025-12-02 CONTRALORIA GENERAL DE LA REPUBLICA GERENCIA DEPARTAMENTAL COLEGIADA DE BOLIVAR [708637244] (MARKETPLACECO1647103505); 2026-01-27 UNIVERSIDAD MILITAR NUEVA GRANADA** [701723561] (MARKETPLACECO1664757935); 2026-01-30 POSITIVA S.A [701350050] (MARKETPLACECO1667592649).
Tenders with no signal (misses): [secop2:CO1.NTC.11277318](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.11277318) 2026-11-25; [secop2:CO1.NTC.11277330](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.11277330) 2026-11-25; [secop2:CO1.NTC.11277332](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.11277332) 2026-11-25.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-01 to 2026-11-25; plus lab/corpus_extra/w4pw-co-secop2-processes.jsonl (445361 tenders). Thresholds: lab/bench.py, top of file.
