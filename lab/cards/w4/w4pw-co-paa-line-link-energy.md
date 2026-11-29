# PROVEN: Colombia: annual purchase plan line then its process, energy lines

**Idea.** Sector cut of w4pw-co-paa-line-link: lines whose first UNSPSC code is in segment 26/15.
**Rule.** If a Colombian body's annual purchase plan, published by the end of February and not revised since, lists a line of COP 100 million or more, expect the SECOP II procurement process created from that very line (open call or special-regime process, not a direct contract) within 270 days of the plan's publication.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** SECOP II Plan Anual de Adquisiciones, line detail (datos.gov.co dataset 9sue-ezhx, CC BY-SA 4.0) + plan headers (b6m4-qgqv)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 152 in the file, 144 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 20%: 29 of 144 (95% interval 14% to 27%) |
| Baseline 1: same organisations, random days away from the signal's own window | 72% (organisation level; after the signal: 68%; n=144) |
| Baseline 2: matched organisations without the signal | 68% (114 control organisations) |
| Same organisations, same length of time just before the signal | 66% |
| Lift over random days | 0.95 (95% interval 0.82 to 1.11) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.00 (95% interval 0.86 to 1.18) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 2 of 36 codes ever seen in a notice |
| Lead time (signal to tender) | median 39.0 days; middle half 9.0 to 97.0; 52% at least 30 days ahead (n=29) |
| Real tenders in scope | 1597; caught 121 (7.6%); missed 1476 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: which plan lines count, by planned month
Fewer false alarms: keep only the strictest source. Fewer misses: add the looser sources.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | ["planned for a later month"] | 33 | 3.0% (1) | 0.1% (1 of 1597) | 0.92 |
| balanced | ["planned for a later month", "planned for the publication month or earlier"] | 144 | 20% (29) | 7.6% (121 of 1597) | 0.95 |
| wide | ["planned for a later month", "planned for the publication month or earlier", "no month stated"] | 152 | 20% (31) | 8.9% (142 of 1597) | 0.96 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 144 scoreable signals (need 30)
- PASS **hit rate**: 20%, 95% interval 14% to 27% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 2 of 36 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 0.95 (95% interval 0.82 to 1.11) over a baseline of 72%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 2.8% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 39.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-01-31: before 20% (22 of 110), after 21% (7 of 34)

## Leakage
- Signals with any linked tender: 36. Tender on or before the signal (and none after): 1. Same procedure as the signal: 0. Share not ahead: 2.8%.
- Hits inside 7 days: 5 (17%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 36; already in a notice on or before the signal date: 2; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2026-01-31: before 20% (22 of 110), after 21% (7 of 34). Holds.

## Organisations
- 112 organisations in the signals, 112 found as buyers in the corpus (111 exact name, 0 by name inside name, 1 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2026-01-29: EMPRESAS PÚBLICAS DE VEGACHÍ SA ESP [718089238], SUMINISTRO DE COMBUSTIBLE PARA LA OPERACION DE LOS AUTOMOTORES Y MAQUINARIAS PROPIEDAD Y/O A CARGO DE EMPRESAS PUBLICAS DE VEGACHI SA ESP | UNSPSC 15101505;15101506 | planned Enero 2026 | CONTRATACION REGIMEN ESPECIAL (MARKETPLACECO1666357168). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1666357168)  
  **Predicted** If a Colombian body's annual purchase plan, published by the end of February and not revised since, lists a line of COP 100 million or more, expect the SECOP II procurement process created from that very line (open call or special-regime process, not a direct contract) within 270 days of the plan's publication. Window closes 2026-10-26.  
  **Happened** 2026-02-02, 4 days later: EMPRESAS PÚBLICAS DE VEGACHÍ SA ESP [718089238], ADQUISICION DE COMBUSTIBLE PARA LA OPERACION DE LOS AUTOMOTORES Y MAQUINARIA DE PROPIEDAD Y/O A CARGO DE EMPRESAS PUBLICAS DE VEGACHI S.A E.S.P. [secop2:CO1.NTC.9957482](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.9957482)
- **Saw** 2026-01-30: ALCALDIA MUNICIPAL SAN CARLOS [701263113], GARANTIZAR EL NORMAL FUNCIONAMIENTO DE LOS VEHICULOS QUE COMPONEN EL PARQUE AUTOMOTOR PROPIEDAD DE LA ADMINISTRACION MUNICIPAL; MEDIANTE EL  | UNSPSC 15101505;15101506;15121501;15121504;15121902 | planned Febrero 2026 | SELECCION ABREVIADA DE MENOR CUANTIA (MARKETPLACECO1667058367). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1667058367)  
  **Predicted** If a Colombian body's annual purchase plan, published by the end of February and not revised since, lists a line of COP 100 million or more, expect the SECOP II procurement process created from that very line (open call or special-regime process, not a direct contract) within 270 days of the plan's publication. Window closes 2026-10-27.  
  **Happened** 2026-08-26, 208 days later: ALCALDIA MUNICIPAL SAN CARLOS [701263113], GARANTIZAR EL NORMAL FUNCIONAMIENTO DE LOS VEHÍCULOS QUE COMPONEN EL PARQUE AUTOMOTOR PROPIEDAD DE LA ADMINISTRACIÓN MUNICIPAL; MEDIANTE EL SUMINISTRO CONTINUO DE COMBUSTIBLE; LUBR. [secop2:CO1.NTC.10780193](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.10780193)
- **Saw** 2026-01-31: ESE HOSPITAL LOCAL DE CALAMAR [704446905], COMBUSTIBLES; GRASAS Y LUBRICANTES | UNSPSC 15101505;15101506;15121501;15121504;15121508 | planned Enero 2026 | CONTRATACION DIRECTA (MARKETPLACECO1668178823). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1668178823)  
  **Predicted** If a Colombian body's annual purchase plan, published by the end of February and not revised since, lists a line of COP 100 million or more, expect the SECOP II procurement process created from that very line (open call or special-regime process, not a direct contract) within 270 days of the plan's publication. Window closes 2026-10-28.  
  **Happened** 2026-02-09, 9 days later: ESE HOSPITAL LOCAL DE CALAMAR [704446905], SUMINISTRO DE COMBUSTIBLE. [secop2:CO1.NTC.10000736](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.10000736)
- **Saw** 2026-02-12: EMPRESA DE SERVICIOS PUBLICOS DE GALERAS S.A. E.S.P. [703713198], SUMINISTRO DE COMBUSTIBLE (ACPM Y GASOLINA CORRIENTE) PARA EL AUTOMOTOR DE LA EMPRESA DE SERVICIOS PUBLICOS DE GALERAS SA ESP | UNSPSC 15101505;15101506 | planned Enero 2026 | No Definido (MARKETPLACECO1668940564). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1668940564)  
  **Predicted** If a Colombian body's annual purchase plan, published by the end of February and not revised since, lists a line of COP 100 million or more, expect the SECOP II procurement process created from that very line (open call or special-regime process, not a direct contract) within 270 days of the plan's publication. Window closes 2026-11-09.  
  **Happened** 2026-03-23, 39 days later: EMPRESA DE SERVICIOS PUBLICOS DE GALERAS S.A. E.S.P. [703713198], SUMINISTRO DE COMBUSTIBLE. [secop2:CO1.NTC.10147219](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.10147219)
- **Saw** 2026-02-12: ESE CENTRO DE SALUD CON CAMA** [700654072], SUMINISTRO DE COMBUSTIBLE Y LUBRICANTES PARA LOS VEHICULO Y LA PLANTA ELECTRICA DE LA ESE CON CAMA DE SAN JACINTO DEL CAUCA | UNSPSC 15101505 | planned Enero 2026 | CONTRATACION REGIMEN ESPECIAL (MARKETPLACECO1670071944). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1670071944)  
  **Predicted** If a Colombian body's annual purchase plan, published by the end of February and not revised since, lists a line of COP 100 million or more, expect the SECOP II procurement process created from that very line (open call or special-regime process, not a direct contract) within 270 days of the plan's publication. Window closes 2026-11-09.  
  **Happened** 2026-05-20, 97 days later: ESE CENTRO DE SALUD CON CAMA** [700654072], SUMINISTRO DE MEDICAMENTOS; MEDICO QUIRURGICOS; MATERIALES PARA LABORATORIO Y ODONTOLOGIA PARA LA ESE CENTRO DE SALUD CON CAMA DE SAN JACINTO DEL CAUCA-BOLÍVAR. [secop2:CO1.NTC.10310569](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.10310569)

Signals with no tender (false alarms): 2025-12-15 E.S.E HOSPITAL SAN JUAN DE DIOS DE ABEJORRAL [704045293] (MARKETPLACECO1651672797); 2026-01-29 EMPRESA DE SERVICIOS PUBLICOS DE TENJO SA ESP [704019751] (MARKETPLACECO1665999572); 2026-01-31 ESE HNSR [700591225] (MARKETPLACECO1668032929).
Tenders with no signal (misses): [secop2:CO1.NTC.11278286](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.11278286) 2026-11-25; [secop2:CO1.NTC.11278828](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.11278828) 2026-11-25; [secop2:CO1.NTC.11281060](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.11281060) 2026-11-25.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-01 to 2026-11-25; plus lab/corpus_extra/w4pw-co-secop2-processes.jsonl (445361 tenders). Thresholds: lab/bench.py, top of file.
