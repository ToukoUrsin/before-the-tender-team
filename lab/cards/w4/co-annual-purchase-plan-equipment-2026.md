# DEAD: Colombia: 2026 annual purchase plan lines for medical and lab equipment

**Idea.** Every Colombian public body must publish an item-level purchase plan with a planned month; the plan line is later linked to the tender process.
**Rule.** If a 2026 plan lists an equipment line of COP 100 million or more, expect a SECOP II process linked to that line within 300 days of the plan version date.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** SECOP II Plan Anual de Adquisiciones, line detail (datos.gov.co dataset 9sue-ezhx)

**Verdict: DEAD.** not ahead of the tender: 85% of linked signals have the tender on or before the signal or in the same procedure

| | |
|---|---|
| Signals | 2560 in the file, 85 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 36%: 31 of 85 (95% interval 27% to 47%) |
| Baseline 1: same organisations, random days away from the signal's own window | 77% (organisation level; after the signal: 99%; n=81) |
| Baseline 2: matched organisations without the signal | 80% (950 control organisations) |
| Same organisations, same length of time just before the signal | 76% |
| Lift over random days | 1.28 (95% interval 1.13 to 1.45) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.23 (95% interval 1.10 to 1.37) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 1073 of 1193 codes ever seen in a notice |
| Lead time (signal to tender) | median 46.0 days; middle half 22.0 to 158.5; 64% at least 30 days ahead (n=31) |
| Real tenders in scope | 49731; caught 1819 (3.7%); missed 47912 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: smallest planned line value (EUR) that counts
Fewer false alarms: raise the minimum value: keep only large signals. Fewer misses: lower the minimum value: let smaller signals through.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 220000 | 34 | 41% (14) | 3.5% (1720 of 49731) | 1.49 |
| balanced | 66000 | 85 | 36% (31) | 3.7% (1819 of 49731) | 1.28 |
| wide | 0 | 177 | 27% (47) | 4.0% (1976 of 49731) | 1.17 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 85 scoreable signals (need 30)
- PASS **hit rate**: 36%, 95% interval 27% to 47% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 1070 of 1190 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.28 (95% interval 1.13 to 1.45) over a baseline of 77%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- FAIL **signal really ahead of the tender**: 85% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 46.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-01-29: before 30% (20 of 66), after 58% (11 of 19)

## Leakage
- Signals with any linked tender: 1190. Tender on or before the signal (and none after): 1009. Same procedure as the signal: 0. Share not ahead: 85%.
- Hits inside 7 days: 4 (13%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 1193; already in a notice on or before the signal date: 1073; only ever in awards, direct awards or prior notices (no call): 3.

## Out of time
- cut 2026-01-29: before 30% (20 of 66), after 58% (11 of 19). Holds.

## Organisations
- 702 organisations in the signals, 690 found as buyers in the corpus (684 exact name, 3 by name inside name, 3 by key words, 0 by national id); 12 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2026-01-19: EMPRESA SOCIAL DEL ESTADO HOSPITAL SAN RAFAEL.*, EQUIPOS MEDICOS Y REPUESTOS | UNSPSC 42171600;42181800;42182000;42182200;4218 | planned Enero (MARKETPLACECO1661174902). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1661174902)  
  **Predicted** If a 2026 plan lists an equipment line of COP 100 million or more, expect a SECOP II process linked to that line within 300 days of the plan version date. Window closes 2026-11-15.  
  **Happened** 2026-10-08, 262 days later: EMPRESA SOCIAL DEL ESTADO HOSPITAL SAN RAFAEL.*, MANTENIMIENTO PARTES ACCESORIOS HERRAMIENTAS. [CO1.REQ.11180339](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.11034448)
- **Saw** 2026-01-29: E.S.E. HOSPITAL DEPARTAMENTAL SAN VICENTE DE PAUL, 1EQUIPOS Y SUMINISTROS DE LABORATORIO DE MEDICION; DE OBSERVACION Y DE PRUEBAS 2INSTRUMENTOS DE MEDIDA; OBSERVACION Y ENSAYO 3 ANALIZADORES; ACCESORIOS Y SUMINISTROS CLINICOS Y DIAGNOSTICOS 4 REACTIVOS DE ANALIZADORES CLINICOS Y DIAGNOSTICOS 5 KITS DE ENSAYOS MANUALES; CONTROLES DE CALIDAD; CALIBRAD (MARKETPLACECO1666016249). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1666016249)  
  **Predicted** If a 2026 plan lists an equipment line of COP 100 million or more, expect a SECOP II process linked to that line within 300 days of the plan version date. Window closes 2026-11-25.  
  **Happened** 2026-02-04, 6 days later: E.S.E. HOSPITAL DEPARTAMENTAL SAN VICENTE DE PAUL, Suministro de insumos de laboratorio necesarios para el procesamiento de exámenes de diagnóstico. [CO1.REQ.10115859](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.9970836)
- **Saw** 2026-01-30: EMPRESA SOCIAL DEL ESTADO MARIA AUXILIADORA DE GARZON, SUMINISTRO DE EQUIPOS MEDICOS; DISPOSITIVOS; ACCESORIOS Y CONSUMIBLES PARA LA ATENCION DE PACIENTES EN LAS DIFERENTES AREAS ASISTENCIALES DE LA ESE | UNSPSC 42131500;42131600;42132100;42132200;4214 | planned Marzo (MARKETPLACECO1667573258). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1667573258)  
  **Predicted** If a 2026 plan lists an equipment line of COP 100 million or more, expect a SECOP II process linked to that line within 300 days of the plan version date. Window closes 2026-11-26.  
  **Happened** 2026-03-17, 46 days later: EMPRESA SOCIAL DEL ESTADO MARIA AUXILIADORA DE GARZON, DISTRIBUCIONES LABOMEDIKA GROUP S.A.S. [CO1.REQ.10266521](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.10132514)
- **Saw** 2026-01-30: ESE METROSALUD, ADQUISICION DE MATERIALES Y REACTIVOS DE LABORATORIO CLINICO | UNSPSC 41116000;41113035 | planned Enero (MARKETPLACECO1667147409). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1667147409)  
  **Predicted** If a 2026 plan lists an equipment line of COP 100 million or more, expect a SECOP II process linked to that line within 300 days of the plan version date. Window closes 2026-11-26.  
  **Happened** 2026-02-20, 21 days later: ESE METROSALUD, M&M DIAGNOSTICS S.A.S.. [CO1.REQ.10194799](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.10052472)
- **Saw** 2026-01-30: EMPRESA SOCIAL DEL ESTADO MARIA AUXILIADORA DE GARZON, ADQUISICION DE EQUIPOS DE IMAGENOLOGIA ( RAYOS X FIJO; MAMOGRAFO Y ECOGRAFOS ) NUEVA TORRE ASISTENCIAL | UNSPSC 42201803 | planned Febrero (MARKETPLACECO1667573325). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1667573325)  
  **Predicted** If a 2026 plan lists an equipment line of COP 100 million or more, expect a SECOP II process linked to that line within 300 days of the plan version date. Window closes 2026-11-26.  
  **Happened** 2026-07-06, 157 days later: EMPRESA SOCIAL DEL ESTADO MARIA AUXILIADORA DE GARZON, DOTACIÓN DE EQUIPOS BIOMÉDICOS. [CO1.REQ.10605315](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.10464312)

Signals with no tender (false alarms): 2026-01-02 E.S.E. HOSPITAL FRAY LUIS DE LEON (MARKETPLACECO1657107810); 2026-01-16 ESE HOSPITAL DEL SUR GABRIEL JARAMILLO PIEDRAHITA (MARKETPLACECO1660334535); 2026-01-26 GOBERNACION DEL CHOCÓ. (MARKETPLACECO1663787758).
Tenders with no signal (misses): [CO1.REQ.11415856](https://community.secop.gov.co/STS/Users/Login/Index) 2026-11-26; [CO1.REQ.11429785](https://community.secop.gov.co/STS/Users/Login/Index) 2026-11-26; [CO1.REQ.11215800](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.11282385) 2026-11-25.

## Earlier claim
- {"where": "signals/proof/global-plans.md; signals_summary.csv row global-plans", "n_signals": 3951, "hit_rate": 0.63, "median_lead_days": 104, "baseline": null, "verdict": "PROVEN (Colombia)", "text": "2026 equipment lines of COP 100m+: 2,494 of 3,951 (63%) have an exact link to a process; 1,893 dateable equipment pairs, median at least 104 days (lower bound); competitive subset only 77 dateable pairs, median at least 42 days; 2025: 13% linked"}

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-01 to 2026-11-26; plus lab/corpus_extra/co-secop2-processes-2025-2026-competitive-plus-medlab.jsonl (391790 tenders). Thresholds: lab/bench.py, top of file.
