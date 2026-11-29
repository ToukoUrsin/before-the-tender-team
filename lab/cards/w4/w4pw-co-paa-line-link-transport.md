# PROVEN: Colombia: annual purchase plan line then its process, transport lines

**Idea.** Sector cut of w4pw-co-paa-line-link: lines whose first UNSPSC code is in segment 25/78.
**Rule.** If a Colombian body's annual purchase plan, published by the end of February and not revised since, lists a line of COP 100 million or more, expect the SECOP II procurement process created from that very line (open call or special-regime process, not a direct contract) within 270 days of the plan's publication.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** SECOP II Plan Anual de Adquisiciones, line detail (datos.gov.co dataset 9sue-ezhx, CC BY-SA 4.0) + plan headers (b6m4-qgqv)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 405 in the file, 373 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 23%: 85 of 373 (95% interval 19% to 27%) |
| Baseline 1: same organisations, random days away from the signal's own window | 86% (organisation level; after the signal: 87%; n=371) |
| Baseline 2: matched organisations without the signal | 86% (182 control organisations) |
| Same organisations, same length of time just before the signal | 87% |
| Lift over random days | 1.01 (95% interval 0.96 to 1.07) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.02 (95% interval 0.96 to 1.08) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 6 of 97 codes ever seen in a notice |
| Lead time (signal to tender) | median 55.0 days; middle half 15.0 to 187.0; 60% at least 30 days ahead (n=85) |
| Real tenders in scope | 6061; caught 180 (3.0%); missed 5881 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: which plan lines count, by planned month
Fewer false alarms: keep only the strictest source. Fewer misses: add the looser sources.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | ["planned for a later month"] | 135 | 17% (23) | 0.7% (41 of 6061) | 1.00 |
| balanced | ["planned for a later month", "planned for the publication month or earlier"] | 373 | 23% (85) | 3.0% (180 of 6061) | 1.01 |
| wide | ["planned for a later month", "planned for the publication month or earlier", "no month stated"] | 405 | 21% (87) | 3.1% (188 of 6061) | 1.01 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 373 scoreable signals (need 30)
- PASS **hit rate**: 23%, 95% interval 19% to 27% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 6 of 95 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.01 (95% interval 0.96 to 1.07) over a baseline of 86%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 55.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-01-31: before 22% (67 of 300), after 25% (18 of 73)

## Leakage
- Signals with any linked tender: 95. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 5 (5.9%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 97; already in a notice on or before the signal date: 6; only ever in awards, direct awards or prior notices (no call): 2.

## Out of time
- cut 2026-01-31: before 22% (67 of 300), after 25% (18 of 73). Holds.

## Organisations
- 190 organisations in the signals, 189 found as buyers in the corpus (186 exact name, 0 by name inside name, 3 by key words, 0 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2026-01-15: METROLINEA S.A [704323872], ALQUILER O ARRENDAMIENTO OPERATIVO DE 15 BUSES PADRONES | UNSPSC 78111802;78111803;78111808 | planned Enero 2026 | No Definido (MARKETPLACECO1659857025). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1659857025)  
  **Predicted** If a Colombian body's annual purchase plan, published by the end of February and not revised since, lists a line of COP 100 million or more, expect the SECOP II procurement process created from that very line (open call or special-regime process, not a direct contract) within 270 days of the plan's publication. Window closes 2026-10-12.  
  **Happened** 2026-01-30, 15 days later: METROLINEA S.A [704323872], ARRENDAMIENTO DE QUINCE (15) VEHÍCULOS TIPO PADRÓN DUAL CON MANTENIMIENTO INCLUIDO PARA LA PRESTACIÓN DEL SERVICIO PÚBLICO DE TRANSPORTE EN LA INFRAESTRUCTURA DEL SITM DEL ÁREA MET. [secop2:CO1.NTC.9932863](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.9932863)
- **Saw** 2026-01-17: EMPRESA SOCIAL DEL ESTADO SAN ANTONIO DE RIONEGRO [705117687], CONDUCTOR DE AMBULANCIA | UNSPSC 25101700;25101703;92101902 | planned Enero 2026 | No Definido (MARKETPLACECO1660792658). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1660792658)  
  **Predicted** If a Colombian body's annual purchase plan, published by the end of February and not revised since, lists a line of COP 100 million or more, expect the SECOP II procurement process created from that very line (open call or special-regime process, not a direct contract) within 270 days of the plan's publication. Window closes 2026-10-14.  
  **Happened** 2026-01-25, 8 days later: EMPRESA SOCIAL DEL ESTADO SAN ANTONIO DE RIONEGRO [705117687], RICKY OSWALDO LIZCANO RINCON. [secop2:CO1.NTC.9774654](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.9774654)
- **Saw** 2026-01-30: ESE METROSALUD [704755099], SERVICIO DE TRANSPORTE (CAMIONETA; VANS Y MICROBUSES | UNSPSC 78111800 | planned Febrero 2026 | CONTRATACION REGIMEN ESPECIAL (MARKETPLACECO1667147537). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1667147537)  
  **Predicted** If a Colombian body's annual purchase plan, published by the end of February and not revised since, lists a line of COP 100 million or more, expect the SECOP II procurement process created from that very line (open call or special-regime process, not a direct contract) within 270 days of the plan's publication. Window closes 2026-10-27.  
  **Happened** 2026-08-05, 187 days later: ESE METROSALUD [704755099], TRANSPORTE ESPECIAL NUEVO DESTINO S.A.S.. [secop2:CO1.NTC.10655071](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.10655071)
- **Saw** 2026-01-31: DIRECCION DE BIENESTAR DE LA POLICIA NACIONAL [701698169], MANTENIMIENTO DE EQUIPO AUTMOTOR | UNSPSC 78181500 | planned Abril 2026 | MINIMA CUANTIA (MARKETPLACECO1667893286). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1667893286)  
  **Predicted** If a Colombian body's annual purchase plan, published by the end of February and not revised since, lists a line of COP 100 million or more, expect the SECOP II procurement process created from that very line (open call or special-regime process, not a direct contract) within 270 days of the plan's publication. Window closes 2026-10-28.  
  **Happened** 2026-03-27, 55 days later: DIRECCION DE BIENESTAR DE LA POLICIA NACIONAL [701698169], MANTENIMIENTO PREVENTIVO Y CORRECTIVO DE VEHICULOS. [secop2:CO1.NTC.10161712](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.10161712)
- **Saw** 2026-02-01: ESE CENTRO HOSPITAL LAS MERCEDES [713392587], OTROS GASTOS POR ADQUISICION DE SERVICIOS | UNSPSC 78181500;72103300;72154302;30191800;44121600 | planned Enero 2026 | CONTRATACION REGIMEN ESPECIAL (MARKETPLACECO1668254797). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1668254797)  
  **Predicted** If a Colombian body's annual purchase plan, published by the end of February and not revised since, lists a line of COP 100 million or more, expect the SECOP II procurement process created from that very line (open call or special-regime process, not a direct contract) within 270 days of the plan's publication. Window closes 2026-10-29.  
  **Happened** 2026-09-14, 225 days later: ESE CENTRO HOSPITAL LAS MERCEDES [713392587], LA CONTRATISTA; EN SU CALIDAD DE PERSONA NATURAL COMERCIANTE; SE OBLIGA PARA CON LA ENTIDAD A SUMINISTRAR REPUESTOS ORIGINALES PARA EL MANTENIMIENTO Y REPARACIÓN DE MOTORES FUERA D. [secop2:CO1.NTC.10893999](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.10893999)

Signals with no tender (false alarms): 2025-12-02 UNIVERSIDAD DE CALDAS. [717864078] (MARKETPLACECO1647275925); 2026-01-28 Alcaldía De Villamaria [701238073] (MARKETPLACECO1664558774); 2026-01-31 EMPRESA DE SERVICIOS PÚBLICOS DE AGUACHICA E.S.P [718665367] (MARKETPLACECO1667663363).
Tenders with no signal (misses): [secop2:CO1.NTC.11277605](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.11277605) 2026-11-25; [secop2:CO1.NTC.11278349](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.11278349) 2026-11-25; [secop2:CO1.NTC.11278778](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.11278778) 2026-11-25.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-01 to 2026-11-25; plus lab/corpus_extra/w4pw-co-secop2-processes.jsonl (445361 tenders). Thresholds: lab/bench.py, top of file.
