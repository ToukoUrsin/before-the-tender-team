# DEAD: Colombia: 2026 annual purchase plan lines for medical and lab equipment

**Idea.** Every Colombian public body must publish an item-level purchase plan with a planned month; the plan line is later linked to the tender process.
**Rule.** If a 2026 plan lists an equipment line of COP 100 million or more, expect a SECOP II process linked to that line within 300 days of the plan version date.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** SECOP II Plan Anual de Adquisiciones, line detail (datos.gov.co dataset 9sue-ezhx)

**Verdict: DEAD.** not ahead of the tender: 84% of linked signals have the tender on or before the signal or in the same procedure

| | |
|---|---|
| Signals | 2560 in the file, 66 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 30%: 20 of 66 (95% interval 21% to 42%) |
| Baseline 1: same organisations, random days away from the signal's own window | 74% (organisation level; after the signal: 98%; n=64) |
| Baseline 2: matched organisations without the signal | 82% (414 control organisations) |
| Same organisations, same length of time just before the signal | 72% |
| Lift over random days | 1.33 (95% interval 1.15 to 1.55) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.20 (95% interval 1.06 to 1.36) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 1008 of 1128 codes ever seen in a notice |
| Lead time (signal to tender) | median 44.0 days; middle half 10.0 to 179.0; 50% at least 30 days ahead (n=20) |
| Real tenders in scope | 22874; caught 1819 (8.0%); missed 21055 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: smallest planned line value (EUR) that counts
Fewer false alarms: raise the minimum value: keep only large signals. Fewer misses: lower the minimum value: let smaller signals through.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 220000 | 27 | 30% (8) | 7.5% (1720 of 22874) | 1.61 |
| balanced | 66000 | 66 | 30% (20) | 8.0% (1819 of 22874) | 1.33 |
| wide | 0 | 145 | 21% (31) | 8.6% (1976 of 22874) | 1.21 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 66 scoreable signals (need 30)
- PASS **hit rate**: 30%, 95% interval 21% to 42% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 1008 of 1128 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.33 (95% interval 1.15 to 1.55) over a baseline of 74%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- FAIL **signal really ahead of the tender**: 84% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 44.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-01-22: before 27% (13 of 48), after 39% (7 of 18)

## Leakage
- Signals with any linked tender: 1128. Tender on or before the signal (and none after): 947. Same procedure as the signal: 0. Share not ahead: 84%.
- Hits inside 7 days: 4 (20%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 1128; already in a notice on or before the signal date: 1008; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2026-01-22: before 27% (13 of 48), after 39% (7 of 18). Holds.

## Organisations
- 702 organisations in the signals, 674 found as buyers in the corpus (662 exact name, 3 by name inside name, 9 by key words, 0 by national id); 28 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2026-01-02: E.S.E. HOSPITAL FRAY LUIS DE LEON, ADQUISICIONES DE EQUIPOS DE RAYOS X | UNSPSC 41111808 | planned Enero (MARKETPLACECO1657107838). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1657107838)  
  **Predicted** If a 2026 plan lists an equipment line of COP 100 million or more, expect a SECOP II process linked to that line within 300 days of the plan version date. Window closes 2026-10-29.  
  **Happened** 2026-06-11, 160 days later: E.S.E. HOSPITAL FRAY LUIS DE LEON, ORDEN DE SERIVICIO ODS-022-2026. [CO1.REQ.10517430](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.10373408)
- **Saw** 2026-01-19: EMPRESA SOCIAL DEL ESTADO HOSPITAL SAN RAFAEL.*, INSUMOS LABORATORIO CLINICO Y HEMOCOMPONENTES | UNSPSC 41115800;41116000;41121800;85121809 | planned Enero (MARKETPLACECO1661174896). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1661174896)  
  **Predicted** If a 2026 plan lists an equipment line of COP 100 million or more, expect a SECOP II process linked to that line within 300 days of the plan version date. Window closes 2026-11-15.  
  **Happened** 2026-01-20, 1 days later: EMPRESA SOCIAL DEL ESTADO HOSPITAL SAN RAFAEL.*, MATERIAL LABORATORIO. [CO1.REQ.9799429](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.9645369)
- **Saw** 2026-01-19: EMPRESA SOCIAL DEL ESTADO HOSPITAL SAN RAFAEL.*, EQUIPOS MEDICOS Y REPUESTOS | UNSPSC 42171600;42181800;42182000;42182200;4218 | planned Enero (MARKETPLACECO1661174902). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1661174902)  
  **Predicted** If a 2026 plan lists an equipment line of COP 100 million or more, expect a SECOP II process linked to that line within 300 days of the plan version date. Window closes 2026-11-15.  
  **Happened** 2026-10-08, 262 days later: EMPRESA SOCIAL DEL ESTADO HOSPITAL SAN RAFAEL.*, MANTENIMIENTO PARTES ACCESORIOS HERRAMIENTAS. [CO1.REQ.11180339](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.11034448)
- **Saw** 2026-01-23: ESE HOSPITAL SAN JUAN DE DIOS DE YARUMAL, APARATOS MEDICOS QUIRURGICOS Y ORTESICOS | UNSPSC 42201701 | planned Enero (MARKETPLACECO1663053143). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1663053143)  
  **Predicted** If a 2026 plan lists an equipment line of COP 100 million or more, expect a SECOP II process linked to that line within 300 days of the plan version date. Window closes 2026-11-19.  
  **Happened** 2026-02-16, 24 days later: ESE HOSPITAL SAN JUAN DE DIOS DE YARUMAL, COMPRA DE ACCESORIOS DE MONITORES Y SIGNOS VITALES. [CO1.REQ.10175993](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.10033589)
- **Saw** 2026-01-28: EMPRESA DE SERVICIOS PUBLICOS DE EL CARMEN DE VIBORAL -E.S.P.C.V.-, INSTALACION DE SENSORES EN EL SISTEMA DE ACUEDUCTO Y PROCESOS DE TRATAMIENTO DE AGUAS RESIDUALES; ASI COMO LA INSTALACION DE MACROMEDIDORES Y ELECTROVALVULAS EN BOCATOMAS Y PLANTA DE POTABILIZACION DE AGUA INVERSION QUE VA EN BUSQUEDA DE LA MEJORA CONTINUA E INNOVACION TECNOLOGICA DE LA CIMARRONA ES (MARKETPLACECO1665100930). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1665100930)  
  **Predicted** If a 2026 plan lists an equipment line of COP 100 million or more, expect a SECOP II process linked to that line within 300 days of the plan version date. Window closes 2026-11-24.  
  **Happened** 2026-02-04, 7 days later: EMPRESA DE SERVICIOS PUBLICOS DE EL CARMEN DE VIBORAL -E.S.P.C.V.-, Realizar la adquisición; instalación y conexiones de sensores con telemedia en el sistema de acueducto y de alcantarillado de La Cimarrona ESP. [CO1.REQ.10116189](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.9971459)

Signals with no tender (false alarms): 2026-01-02 E.S.E. HOSPITAL FRAY LUIS DE LEON (MARKETPLACECO1657107810); 2026-01-14 ESE HOSPITAL DEPARTAMENTAL SAN ANTONIO DE PITALITO HUILA (MARKETPLACECO1659806611); 2026-01-22 ENELAR E.S.P (MARKETPLACECO1662590365).
Tenders with no signal (misses): [CO1.REQ.11425765](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.11277900) 2026-11-25; [CO1.REQ.11425828](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.11278029) 2026-11-25; [CO1.REQ.11425503](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.11277827) 2026-11-25.

## Earlier claim
- {"where": "signals/proof/global-plans.md; signals_summary.csv row global-plans", "n_signals": 3951, "hit_rate": 0.63, "median_lead_days": 104, "baseline": null, "verdict": "PROVEN (Colombia)", "text": "2026 equipment lines of COP 100m+: 2,494 of 3,951 (63%) have an exact link to a process; 1,893 dateable equipment pairs, median at least 104 days (lower bound); competitive subset only 77 dateable pairs, median at least 42 days; 2025: 13% linked"}

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-01 to 2026-11-25; plus lab/corpus_extra/co-secop2-medlab-processes.jsonl (78500 tenders). Thresholds: lab/bench.py, top of file.
