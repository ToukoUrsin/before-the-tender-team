# PARTIAL: Colombia: annual purchase plan line then its process, lab lines

**Idea.** Sector cut of w4pw-co-paa-line-link: lines whose first UNSPSC code is in segment 41.
**Rule.** If a Colombian body's annual purchase plan, published by the end of February and not revised since, lists a line of COP 100 million or more, expect the SECOP II procurement process created from that very line (open call or special-regime process, not a direct contract) within 270 days of the plan's publication.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** SECOP II Plan Anual de Adquisiciones, line detail (datos.gov.co dataset 9sue-ezhx, CC BY-SA 4.0) + plan headers (b6m4-qgqv)

**Verdict: PARTIAL.** fails: lead time (median 28.0 days (need 30))

| | |
|---|---|
| Signals | 157 in the file, 147 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 25%: 37 of 147 (95% interval 19% to 33%) |
| Baseline 1: same organisations, random days away from the signal's own window | 63% (organisation level; after the signal: 60%; n=147) |
| Baseline 2: matched organisations without the signal | 73% (87 control organisations) |
| Same organisations, same length of time just before the signal | 66% |
| Lift over random days | 0.95 (95% interval 0.79 to 1.14) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 0.82 (95% interval 0.70 to 0.97) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 0 of 43 codes ever seen in a notice |
| Lead time (signal to tender) | median 28.0 days; middle half 9.0 to 80.0; 49% at least 30 days ahead (n=37) |
| Real tenders in scope | 867; caught 298 (34%); missed 569 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: which plan lines count, by planned month
Fewer false alarms: keep only the strictest source. Fewer misses: add the looser sources.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | ["planned for a later month"] | 28 | 21% (6) | 3.3% (29 of 867) | 0.97 |
| balanced | ["planned for a later month", "planned for the publication month or earlier"] | 147 | 25% (37) | 34% (298 of 867) | 0.95 |
| wide | ["planned for a later month", "planned for the publication month or earlier", "no month stated"] | 157 | 25% (39) | 35% (304 of 867) | 0.94 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 147 scoreable signals (need 30)
- PASS **hit rate**: 25%, 95% interval 19% to 33% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 42 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 0.95 (95% interval 0.79 to 1.14) over a baseline of 63%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 28.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-01-31: before 27% (34 of 125), after 14% (3 of 22)

## Leakage
- Signals with any linked tender: 42. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 8 (22%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 43; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 1.

## Out of time
- cut 2026-01-31: before 27% (34 of 125), after 14% (3 of 22). Holds.

## Organisations
- 94 organisations in the signals, 94 found as buyers in the corpus (93 exact name, 0 by name inside name, 1 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2026-01-02: E.S.E. HOSPITAL FRAY LUIS DE LEON [704356708], ADQUISICIONES DE EQUIPOS DE RAYOS X | UNSPSC 41111808 | planned Enero 2026 | CONTRATACION DIRECTA (MARKETPLACECO1657107838). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1657107838)  
  **Predicted** If a Colombian body's annual purchase plan, published by the end of February and not revised since, lists a line of COP 100 million or more, expect the SECOP II procurement process created from that very line (open call or special-regime process, not a direct contract) within 270 days of the plan's publication. Window closes 2026-09-29.  
  **Happened** 2026-06-11, 160 days later: E.S.E. HOSPITAL FRAY LUIS DE LEON [704356708], ORDEN DE SERIVICIO ODS-022-2026. [secop2:CO1.NTC.10373408](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.10373408)
- **Saw** 2026-01-15: HOSPITAL SAN JUAN BOSCO [704929405], ADQUSICION DE INSUMOS; MATERIALES; REACTIVOS; EQUIPOS DE LABORATORIO Y ODONTOLOGIA CON EL FIN DE GARANTIZAR LA PRESTACION DE LOS SERVICIOS Q | UNSPSC 41101500 | planned Febrero 2026 | CONTRATACION REGIMEN ESPECIAL (MARKETPLACECO1660174862). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1660174862)  
  **Predicted** If a Colombian body's annual purchase plan, published by the end of February and not revised since, lists a line of COP 100 million or more, expect the SECOP II procurement process created from that very line (open call or special-regime process, not a direct contract) within 270 days of the plan's publication. Window closes 2026-10-12.  
  **Happened** 2026-01-24, 9 days later: HOSPITAL SAN JUAN BOSCO [704929405], DIPHARMED SAS. [secop2:CO1.NTC.9752870](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.9752870)
- **Saw** 2026-01-29: E.S.E. HOSPITAL SAN JUAN DE DIOS VALDIVIA [700575111], MATERIAL LABORATORIO | UNSPSC 41123300 | planned Enero 2026 | No Definido (MARKETPLACECO1665581277). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1665581277)  
  **Predicted** If a Colombian body's annual purchase plan, published by the end of February and not revised since, lists a line of COP 100 million or more, expect the SECOP II procurement process created from that very line (open call or special-regime process, not a direct contract) within 270 days of the plan's publication. Window closes 2026-10-26.  
  **Happened** 2026-01-30, 1 days later: E.S.E. HOSPITAL SAN JUAN DE DIOS VALDIVIA [700575111], HUMMALAB SAS. [secop2:CO1.NTC.9916820](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.9916820)
- **Saw** 2026-01-30: ESE HOSPITAL PONEDERA [703591511], ADQUISICION DE INSUMOS PARA LABORATORIO | UNSPSC 41115800;41116000;41116100;41121600;41121700 | planned Enero 2026 | CONTRATACION DIRECTA (MARKETPLACECO1667216826). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1667216826)  
  **Predicted** If a Colombian body's annual purchase plan, published by the end of February and not revised since, lists a line of COP 100 million or more, expect the SECOP II procurement process created from that very line (open call or special-regime process, not a direct contract) within 270 days of the plan's publication. Window closes 2026-10-27.  
  **Happened** 2026-04-20, 80 days later: ESE HOSPITAL PONEDERA [703591511], GIL PAREJA & CIA S.C.A.//  GUILLERMO ANTONIO GIL ROSADO. [secop2:CO1.NTC.10223362](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.10223362)
- **Saw** 2026-01-31: EMPRESA SOCIAL DEL ESTADO HOSPITAL SAN CARLOS AIPE [703122382], DOTACION E INSTALACION DE EQUIPOS BIOMEDICOS PARA LOS SERVICIOS DE URGENCIAS; LABORATORIO CLINICO Y ODONTOLOGIA DE LA ESE HOSPITAL SAN CARLO | UNSPSC 41111508;42181706;42201712;42201709;39101602 | planned Enero 2026 | No Definido (MARKETPLACECO1668149902). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1668149902)  
  **Predicted** If a Colombian body's annual purchase plan, published by the end of February and not revised since, lists a line of COP 100 million or more, expect the SECOP II procurement process created from that very line (open call or special-regime process, not a direct contract) within 270 days of the plan's publication. Window closes 2026-10-28.  
  **Happened** 2026-02-28, 28 days later: EMPRESA SOCIAL DEL ESTADO HOSPITAL SAN CARLOS AIPE [703122382], COMPRA DE INSUMOS DE ODONTOLOGIA PARA LA E.S.E HOSPITAL SAN CARLOS. [secop2:CO1.NTC.10081165](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.10081165)

Signals with no tender (false alarms): 2025-12-30 E.S.E HOSPITAL SAN ROQUE [704741198] (MARKETPLACECO1656225995); 2026-01-22 ENELAR E.S.P [701237117] (MARKETPLACECO1662587550); 2026-01-30 EMPRESA SOCIAL DEL ESTADO SAN FRANCISCO DE MOSQUERA [718906175] (MARKETPLACECO1667746785).
Tenders with no signal (misses): [secop2:CO1.NTC.11277368](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.11277368) 2026-11-25; [secop2:CO1.NTC.11277571](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.11277571) 2026-11-25; [secop2:CO1.NTC.11277695](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.11277695) 2026-11-25.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-01 to 2026-11-25; plus lab/corpus_extra/w4pw-co-secop2-processes.jsonl (445361 tenders). Thresholds: lab/bench.py, top of file.
