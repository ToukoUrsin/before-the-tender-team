# PROVEN: Colombia: annual purchase plan line, then the process created from that line (frozen plans, all sectors)

**Idea.** Every Colombian public body must publish an item-level purchase plan by 31 January; SECOP II later writes onto the plan line which procurement process was created from it.
**Rule.** If a Colombian body's annual purchase plan, published by the end of February and not revised since, lists a line of COP 100 million or more, expect the SECOP II procurement process created from that very line (open call or special-regime process, not a direct contract) within 270 days of the plan's publication.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** SECOP II Plan Anual de Adquisiciones, line detail (datos.gov.co dataset 9sue-ezhx, CC BY-SA 4.0) + plan headers (b6m4-qgqv)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 8125 in the file, 7499 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 18%: 1334 of 7499 (95% interval 17% to 19%) |
| Baseline 1: same organisations, random days away from the signal's own window | 98% (organisation level; after the signal: 99%; n=7266) |
| Baseline 2: matched organisations without the signal | 98% (162 control organisations) |
| Same organisations, same length of time just before the signal | 99% |
| Lift over random days | 1.00 (95% interval 1.00 to 1.01) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.00 (95% interval 1.00 to 1.01) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 175 of 1670 codes ever seen in a notice |
| Lead time (signal to tender) | median 40.5 days; middle half 8.0 to 169.8; 54% at least 30 days ahead (n=1334) |
| Real tenders in scope | 182710; caught 36329 (20%); missed 146381 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: which plan lines count, by planned month
Fewer false alarms: keep only the strictest source. Fewer misses: add the looser sources.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | ["planned for a later month"] | 1948 | 14% (275) | 0.8% (1450 of 182710) | 1.00 |
| balanced | ["planned for a later month", "planned for the publication month or earlier"] | 7499 | 18% (1334) | 20% (36329 of 182710) | 1.00 |
| wide | ["planned for a later month", "planned for the publication month or earlier", "no month stated"] | 8125 | 17% (1363) | 20% (37036 of 182710) | 1.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 7499 scoreable signals (need 30)
- PASS **hit rate**: 18%, 95% interval 17% to 19% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 133 of 1538 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.00 (95% interval 1.00 to 1.01) over a baseline of 98%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 1.8% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 40.5 days (need 30)
- PASS **holds after the cut date**: cut 2026-01-30: before 18% (952 of 5329), after 18% (382 of 2170)

## Leakage
- Signals with any linked tender: 1538. Tender on or before the signal (and none after): 28. Same procedure as the signal: 0. Share not ahead: 1.8%.
- Hits inside 7 days: 238 (18%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 1670; already in a notice on or before the signal date: 175; only ever in awards, direct awards or prior notices (no call): 132.

## Out of time
- cut 2026-01-30: before 18% (952 of 5329), after 18% (382 of 2170). Holds.

## Organisations
- 581 organisations in the signals, 575 found as buyers in the corpus (571 exact name, 0 by name inside name, 4 by key words, 0 by national id); 6 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2026-01-15: METROLINEA S.A [704323872], OTROS SERVICIOS DE SEGUROS DISTINTOS DE LOS SEGUROS DE VIDA NCP | UNSPSC 84131500;84131600 | planned Enero 2026 | No Definido (MARKETPLACECO1659844898). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1659844898)  
  **Predicted** If a Colombian body's annual purchase plan, published by the end of February and not revised since, lists a line of COP 100 million or more, expect the SECOP II procurement process created from that very line (open call or special-regime process, not a direct contract) within 270 days of the plan's publication. Window closes 2026-10-12.  
  **Happened** 2026-07-03, 169 days later: METROLINEA S.A [704323872], CONTRATO DE COMPRAVENTA. [secop2:CO1.NTC.10448719](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.10448719)
- **Saw** 2026-01-27: ESE HOSPITAL SANTAMARIA [703935999], CONTRATAR EL SUMINISTRO DE MEDICAMENTOS Y MATERIAL MEDICO QUIRURGICO PARA LA PRESTACION DEL SERVICIO DE SALUD DEL HOSPITAL | UNSPSC 46191601;44103100;14111828;51141600;51101500 | planned Enero 2026 | No Definido (MARKETPLACECO1664458492). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1664458492)  
  **Predicted** If a Colombian body's annual purchase plan, published by the end of February and not revised since, lists a line of COP 100 million or more, expect the SECOP II procurement process created from that very line (open call or special-regime process, not a direct contract) within 270 days of the plan's publication. Window closes 2026-10-24.  
  **Happened** 2026-01-30, 3 days later: ESE HOSPITAL SANTAMARIA [703935999], BIOTECNICA. [secop2:CO1.NTC.9923695](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.9923695)
- **Saw** 2026-01-30: ESE METROSALUD [704755099], SUMINISTRO DE MONTURAS | UNSPSC 31242101;42142903 | planned Enero 2026 | CONTRATACION REGIMEN ESPECIAL (MARKETPLACECO1667147459). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1667147459)  
  **Predicted** If a Colombian body's annual purchase plan, published by the end of February and not revised since, lists a line of COP 100 million or more, expect the SECOP II procurement process created from that very line (open call or special-regime process, not a direct contract) within 270 days of the plan's publication. Window closes 2026-10-27.  
  **Happened** 2026-10-05, 248 days later: ESE METROSALUD [704755099], CJ CONSULTORIAS INTEGRALES EN SALUD S.A.S.. [secop2:CO1.NTC.11009877](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.11009877)
- **Saw** 2026-02-24: Aquamana e.s.p entidad [718746993], ADQUISICION DE PAQUETES DE SOFTWARE Y LICENCIASPARA LA EMPRESA AQUAMANA ESP | UNSPSC 43231512 | planned Enero 2026 | CONTRATACION DIRECTA (MARKETPLACECO1670942915). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1670942915)  
  **Predicted** If a Colombian body's annual purchase plan, published by the end of February and not revised since, lists a line of COP 100 million or more, expect the SECOP II procurement process created from that very line (open call or special-regime process, not a direct contract) within 270 days of the plan's publication. Window closes 2026-11-21.  
  **Happened** 2026-03-04, 8 days later: Aquamana e.s.p entidad [718746993], PRESTACIÓN DE SERVICIOS PARA REALIZAR EL SOPORTE Y MANTENIMIENTO DE LOS  MODULOS DEL SISTEMA INTEGRADO DE INFORMACION DE CONTROL ORGANIZACIONAL SIICO PARA LA EMPRESA AQUAMANA E.S.P. [secop2:CO1.NTC.10091059](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.10091059)
- **Saw** 2026-02-28: EMPRESA SOCIAL DEL ESTADO HOSPITAL SAN ANTONIO DE TARQUI [706548054], SEGUROS Y POLIZAS SEGURO PREVIHOSPITAL; MANEJO; RESPONSABILIDAD CIVIL ;VEHICULOS; SOAT ETC | UNSPSC 84131500;84131600;84131700;84131800 | planned Enero 2026 | No Definido (MARKETPLACECO1671997685). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1671997685)  
  **Predicted** If a Colombian body's annual purchase plan, published by the end of February and not revised since, lists a line of COP 100 million or more, expect the SECOP II procurement process created from that very line (open call or special-regime process, not a direct contract) within 270 days of the plan's publication. Window closes 2026-11-25.  
  **Happened** 2026-04-09, 40 days later: EMPRESA SOCIAL DEL ESTADO HOSPITAL SAN ANTONIO DE TARQUI [706548054], LA PREVISORA S.A CÌA DE SEGUROS. [secop2:CO1.NTC.10191652](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.10191652)

Signals with no tender (false alarms): 2025-12-02 CONTRALORIA GENERAL DE LA REPUBLICA GERENCIA DEPARTAMENTAL COLEGIADA DE BOLIVAR [708637244] (MARKETPLACECO1647103505); 2026-01-27 UNIVERSIDAD MILITAR NUEVA GRANADA** [701723561] (MARKETPLACECO1664757677); 2026-01-30 POSITIVA S.A [701350050] (MARKETPLACECO1667592721).
Tenders with no signal (misses): [secop2:CO1.NTC.11277318](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.11277318) 2026-11-25; [secop2:CO1.NTC.11277330](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.11277330) 2026-11-25; [secop2:CO1.NTC.11277332](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.11277332) 2026-11-25.

## Earlier claim
- {"where": "lab/cards/co-annual-purchase-plan-equipment-2026.md (DEAD); signals/proof/global-plans.md", "n_signals": 2560, "hit_rate": 0.3, "median_lead_days": 44, "baseline": 0.74, "verdict": "DEAD", "text": "medical/lab only, lines dated by the latest plan version: 84% of linked lines had the tender on or before the signal date; 66 of 2,560 scoreable"}

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-01 to 2026-11-25; plus lab/corpus_extra/w4pw-co-secop2-processes.jsonl (445361 tenders). Thresholds: lab/bench.py, top of file.
