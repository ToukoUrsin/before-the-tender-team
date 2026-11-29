# DEAD: Colombia: plan line then same body + same UNSPSC family around the planned month, construction lines

**Idea.** Sector cut of w4pw-co-paa-org-unspsc.
**Rule.** If a Colombian body's frozen annual purchase plan lists a line of COP 100 million or more with a planned start month, expect a SECOP II process (open call or special-regime process) from the same body in the same UNSPSC family (first 4 digits) between 30 days before and 60 days after the first day of that month.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** SECOP II Plan Anual de Adquisiciones, line detail (datos.gov.co dataset 9sue-ezhx, CC BY-SA 4.0) + plan headers (b6m4-qgqv)

**Verdict: DEAD.** no better than the same organisations on a random day: lift 1.01, interval 0.90 to 1.14, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 1212 in the file, 1182 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 32%: 380 of 1182 (95% interval 30% to 35%) |
| Baseline 1: same organisations, random days away from the signal's own window | 32% (organisation level; after the signal: 32%; n=1182) |
| Baseline 2: matched organisations without the signal | 23% (159 control organisations) |
| Same organisations, same length of time just before the signal | 43% |
| Lift over random days | 1.01 (95% interval 0.90 to 1.14) |
| Lift over matched organisations | 1.41 (95% interval 1.23 to 1.61) |
| Lead time (signal to tender) | median 18.0 days; middle half 6.0 to 57.0; 38% at least 30 days ahead (n=380) |
| Real tenders in scope | 6920; caught 720 (10%); missed 6200 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how far from the planned month the process may fall
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | [0, 31] | 1185 | 14% (165) | 3.6% (251 of 6920) | 0.90 |
| balanced | 60 | 1182 | 32% (380) | 10% (720 of 6920) | 1.01 |
| wide | [-60, 120] | 1166 | 47% (551) | 18% (1252 of 6920) | 1.03 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1182 scoreable signals (need 30)
- PASS **hit rate**: 32%, 95% interval 30% to 35% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.01 (95% interval 0.90 to 1.14) over a baseline of 32%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.41 (95% interval 1.23 to 1.61) over a baseline of 23%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 18.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-01-29: before 33% (283 of 867), after 31% (97 of 315)

## Leakage
- Signals with any linked tender: 620. Tender on or before the signal (and none after): 58. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 102 (27%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-01-29: before 33% (283 of 867), after 31% (97 of 315). Holds.

## Organisations
- 289 organisations in the signals, 284 found as buyers in the corpus (281 exact name, 0 by name inside name, 3 by key words, 0 by national id); 5 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-01-30: EMPRESA DE SERVICIOS PUBLICOS DE TENJO SA ESP [704019751], MEJORAMIENTO; MANTENIMIENTO Y OPTIMIZACION DE LA PLANTA DE TRATAMIENTO DE AGUAS RESIDUALES PTAR URBANA DEL MUNICIPIO DE TENJO - CUNDINAMARCA | UNSPSC 72121500;72102900 | planned Marzo 2025 | CONTRATACION REGIMEN ESPECIAL (MARKETPLACECO1543331210). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1543331210)  
  **Predicted** If a Colombian body's frozen annual purchase plan lists a line of COP 100 million or more with a planned start month, expect a SECOP II process (open call or special-regime process) from the same body in the same UNSPSC family (first 4 digits) between 30 days before and 60 days after the first day of that month. Window closes 2025-04-30.  
  **Happened** 2025-03-28, 57 days later: EMPRESA DE SERVICIOS PUBLICOS DE TENJO SA ESP [704019751], FELIX GABRIEL LOPEZ ROJAS. [secop2:CO1.NTC.7911358](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.7911358)
- **Saw** 2025-02-05: NARIÑO - IPS MUNICIPAL DE IPIALES E.S.E. [709634349], MANTENIMIENTO PREVENTIVO Y CORRECTIVO INCLUYE SUMINISTRO DE REPUESTOS; MATERIALES DE FERRETERIA Y MANO DE OBRA PROFESIONAL Y TECNICA PARA: I | UNSPSC 72103300;72121500;72141000;72151000;72151500 | planned Enero 2025 | CONTRATACION REGIMEN ESPECIAL (MARKETPLACECO1550248534). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1550248534)  
  **Predicted** If a Colombian body's frozen annual purchase plan lists a line of COP 100 million or more with a planned start month, expect a SECOP II process (open call or special-regime process) from the same body in the same UNSPSC family (first 4 digits) between 30 days before and 60 days after the first day of that month. Window closes 2025-03-02.  
  **Happened** 2025-02-11, 6 days later: NARIÑO - IPS MUNICIPAL DE IPIALES E.S.E. [709634349], STERILIZE SERVICE SAS. [secop2:CO1.NTC.7599672](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.7599672)
- **Saw** 2026-01-05: E.S.E. HOSPITAL SAN JOSE DE TIERRALTA [703996983], MANTENIMIENTO A LOS CENTROS DE SALUD EN LOS CORREGIMIENTOS DE VOLADOR; MANTAGORDAL; SEVERINERA; CADILLO Y EL REASENTAMIENTO NUEVA UNION PERT | UNSPSC 72101507 | planned Febrero 2026 | No Definido (MARKETPLACECO1657318328). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1657318328)  
  **Predicted** If a Colombian body's frozen annual purchase plan lists a line of COP 100 million or more with a planned start month, expect a SECOP II process (open call or special-regime process) from the same body in the same UNSPSC family (first 4 digits) between 30 days before and 60 days after the first day of that month. Window closes 2026-04-02.  
  **Happened** 2026-01-23, 18 days later: E.S.E. HOSPITAL SAN JOSE DE TIERRALTA [703996983], MANTENIMIENTO DE MUROS Y CIELO RASO EN ÁREAS DE URGENCIAS; HOSPITALIZACIÓN; CUIDADO PRIORITARIO; PASILLOS; ODONTOLOGÍA Y OBSERVACIÓN DE LA EMPRESA SOCIAL DEL ESTADO E.S.E HOSPITAL . [secop2:CO1.NTC.9721713](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.9721713)
- **Saw** 2026-01-27: ESE HOSPITAL LOCAL SANTA CATALINA DE ALEJANDRIA [718477953], MANTENIMIENTO HOSPITALARIO DE LA ESE HOSPITAL LOCAL SANTA CATALINA DE ALEJANDRIA | UNSPSC 72101507 | planned Enero 2026 | CONTRATACION DIRECTA (MARKETPLACECO1664887989). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1664887989)  
  **Predicted** If a Colombian body's frozen annual purchase plan lists a line of COP 100 million or more with a planned start month, expect a SECOP II process (open call or special-regime process) from the same body in the same UNSPSC family (first 4 digits) between 30 days before and 60 days after the first day of that month. Window closes 2026-03-02.  
  **Happened** 2026-01-29, 2 days later: ESE HOSPITAL LOCAL SANTA CATALINA DE ALEJANDRIA [718477953], PRESTAR SERVICIOS DE APOYO A LA GESTIÓN PARA LA PREPARACIÓN DEL PLAN DE MANTENIMIENTO HOSPITALARIO Y PRESTAR SERVICIOS DE MANTENIMIENTO PREVENTIVOS Y CORRECTIVOS; ELABORACIÓN DE LA. [secop2:CO1.NTC.9879085](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.9879085)
- **Saw** 2026-02-01: ALCALDIA MUNICIPIO DE LA CAPILLA [702266396], CONSTRUCCION PLACA HUELLA | UNSPSC 30121705 | planned Abril 2026 | SELECCION ABREVIADA DE MENOR CUANTIA (MARKETPLACECO1668267281). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1668267281)  
  **Predicted** If a Colombian body's frozen annual purchase plan lists a line of COP 100 million or more with a planned start month, expect a SECOP II process (open call or special-regime process) from the same body in the same UNSPSC family (first 4 digits) between 30 days before and 60 days after the first day of that month. Window closes 2026-05-31.  
  **Happened** 2026-05-26, 114 days later: ALCALDIA MUNICIPIO DE LA CAPILLA [702266396], ESTUDIOS Y DISEÑOS PARA EL MEJORAMIENTO DE VÍAS TERCIARIAS MEDIANTE LA CONSTRUCCIÓN DE PLACA HUELLA EN EL MUNICIPIO DE LA CAPILLA; BOYACÁ. [secop2:CO1.NTC.10329036](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.10329036)

Signals with no tender (false alarms): 2025-01-02 ESE HOSPITAL SAN VICENTE DE PAUL DE LORICA [704199546] (MARKETPLACECO1535220797); 2025-01-31 EMPRESA A.A.A. DE TOLUVIEJO S.A. E.S.P [720056217] (MARKETPLACECO1543965895); 2026-01-29 COLEGIO TOBERIN IED [704290824] (MARKETPLACECO1664957936).
Tenders with no signal (misses): [secop2:CO1.NTC.11277318](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.11277318) 2026-11-25; [secop2:CO1.NTC.11277544](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.11277544) 2026-11-25; [secop2:CO1.NTC.11277762](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.11277762) 2026-11-25.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-01 to 2026-11-25; plus lab/corpus_extra/w4pw-co-secop2-processes.jsonl (445361 tenders). Thresholds: lab/bench.py, top of file.
