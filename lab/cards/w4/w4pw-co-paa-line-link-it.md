# PARTIAL: Colombia: annual purchase plan line then its process, it lines

**Idea.** Sector cut of w4pw-co-paa-line-link: lines whose first UNSPSC code is in segment 43/81.
**Rule.** If a Colombian body's annual purchase plan, published by the end of February and not revised since, lists a line of COP 100 million or more, expect the SECOP II procurement process created from that very line (open call or special-regime process, not a direct contract) within 270 days of the plan's publication.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** SECOP II Plan Anual de Adquisiciones, line detail (datos.gov.co dataset 9sue-ezhx, CC BY-SA 4.0) + plan headers (b6m4-qgqv)

**Verdict: PARTIAL.** fails: hit rate (10%, 95% interval 8.2% to 13% (lower end must reach 10%))

| | |
|---|---|
| Signals | 668 in the file, 608 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 10%: 63 of 608 (95% interval 8.2% to 13%) |
| Baseline 1: same organisations, random days away from the signal's own window | 91% (organisation level; after the signal: 92%; n=606) |
| Baseline 2: matched organisations without the signal | 92% (192 control organisations) |
| Same organisations, same length of time just before the signal | 91% |
| Lift over random days | 1.01 (95% interval 0.97 to 1.04) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.00 (95% interval 0.97 to 1.04) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 8 of 75 codes ever seen in a notice |
| Lead time (signal to tender) | median 80.0 days; middle half 13.0 to 160.5; 62% at least 30 days ahead (n=63) |
| Real tenders in scope | 2968; caught 214 (7.2%); missed 2754 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: which plan lines count, by planned month
Fewer false alarms: keep only the strictest source. Fewer misses: add the looser sources.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | ["planned for a later month"] | 229 | 12% (27) | 2.7% (80 of 2968) | 1.00 |
| balanced | ["planned for a later month", "planned for the publication month or earlier"] | 608 | 10% (63) | 7.2% (214 of 2968) | 1.01 |
| wide | ["planned for a later month", "planned for the publication month or earlier", "no month stated"] | 668 | 9.4% (63) | 7.2% (214 of 2968) | 1.01 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 608 scoreable signals (need 30)
- FAIL **hit rate**: 10%, 95% interval 8.2% to 13% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 4 of 69 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.01 (95% interval 0.97 to 1.04) over a baseline of 91%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 80.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-01-30: before 8.8% (42 of 477), after 16% (21 of 131)

## Leakage
- Signals with any linked tender: 69. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 8 (13%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 75; already in a notice on or before the signal date: 8; only ever in awards, direct awards or prior notices (no call): 6.

## Out of time
- cut 2026-01-30: before 8.8% (42 of 477), after 16% (21 of 131). Holds.

## Organisations
- 144 organisations in the signals, 142 found as buyers in the corpus (141 exact name, 0 by name inside name, 1 by key words, 0 by national id); 2 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2026-01-25: Empresa Social del Estado Hospital La Candelaria* [703918599], ADQUISICION DE COMPUTADORES Y RELACIONADOS | UNSPSC 43211507;43211711;43212105 | planned Enero 2026 | No Definido (MARKETPLACECO1663698455). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1663698455)  
  **Predicted** If a Colombian body's annual purchase plan, published by the end of February and not revised since, lists a line of COP 100 million or more, expect the SECOP II procurement process created from that very line (open call or special-regime process, not a direct contract) within 270 days of the plan's publication. Window closes 2026-10-22.  
  **Happened** 2026-07-01, 157 days later: Empresa Social del Estado Hospital La Candelaria* [703918599], SUMINISTRO DE MATERIALES DE OFICINAS; EQUIPOS COMPUTOS Y RELACIONADOS PARA LA E.S.E. HOSPITAL LA CANDELARIA DE EL BANCO MAGDALENA. [secop2:CO1.NTC.10434354](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.10434354)
- **Saw** 2026-01-27: ESE HOSPITAL SANTAMARIA [703935999], CONTRATAR EL SERVICIO DE SOPORTE TECNICO; MANTENIMIENTO PREVENTIVO Y CORRECTIVO DE EQUIPOS | UNSPSC 81141800;85161503;81111801 | planned Enero 2026 | No Definido (MARKETPLACECO1664441001). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1664441001)  
  **Predicted** If a Colombian body's annual purchase plan, published by the end of February and not revised since, lists a line of COP 100 million or more, expect the SECOP II procurement process created from that very line (open call or special-regime process, not a direct contract) within 270 days of the plan's publication. Window closes 2026-10-24.  
  **Happened** 2026-01-30, 3 days later: ESE HOSPITAL SANTAMARIA [703935999], MUNDOMEDICOS. [secop2:CO1.NTC.9937699](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.9937699)
- **Saw** 2026-01-28: E.S.E. HOSPITAL SAN ANTONIO TARAZÁ [704038199], MANTENIMIENTO SOFTWARE | UNSPSC 81112220;81112501;81161501;81112210 | planned Enero 2026 | CONTRATACION DIRECTA (MARKETPLACECO1665309593). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1665309593)  
  **Predicted** If a Colombian body's annual purchase plan, published by the end of February and not revised since, lists a line of COP 100 million or more, expect the SECOP II procurement process created from that very line (open call or special-regime process, not a direct contract) within 270 days of the plan's publication. Window closes 2026-10-25.  
  **Happened** 2026-02-10, 13 days later: E.S.E. HOSPITAL SAN ANTONIO TARAZÁ [704038199], ACTUALIZACIÓN Y SOPORTE TELEFÓNICO PARA LOS MÓDULOS DE CONTABILIDAD; INVENTARIOS; NÓMINA; CARTERA; TESORERÍA; PRESUPUESTO; GLOSAS; ACTIVOS FIJOS; GESTIÓN HOSPITALARIA; HISTORIA CLÍ. [secop2:CO1.NTC.10006370](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.10006370)
- **Saw** 2026-01-31: DIRECCION DE BIENESTAR DE LA POLICIA NACIONAL [701698169], ADQUISICION DE LICENCIAS Y PROGRAMAS INFORMATICOS | UNSPSC 43232400;43232600;43232100;43233000 | planned Abril 2026 | SELECCION ABREVIADA CON SUBASTA INVERSA (MARKETPLACECO1667893334). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1667893334)  
  **Predicted** If a Colombian body's annual purchase plan, published by the end of February and not revised since, lists a line of COP 100 million or more, expect the SECOP II procurement process created from that very line (open call or special-regime process, not a direct contract) within 270 days of the plan's publication. Window closes 2026-10-28.  
  **Happened** 2026-04-21, 80 days later: DIRECCION DE BIENESTAR DE LA POLICIA NACIONAL [701698169], ADQUISICIÓN E INSTALACIÓN  DE LICENCIAS  (Presentación de oferta). [secop2:CO1.NTC.10228533](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.10228533)
- **Saw** 2026-02-10: ESE HOSPITAL SAN JOSE [700577141], PRESTACION DE SERVICIOS TECNICOS EN EL SOPORTE DE MANTENIMIENTO; ACTUALIZACION; SOPORTE DE ERRORES Y NUEVAS FUNCIONALIDADES DE SOFTWARE | UNSPSC 81112210;86101810;43232310;80161500 | planned Enero 2026 | CONTRATACION REGIMEN ESPECIAL (MARKETPLACECO1669423142). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1669423142)  
  **Predicted** If a Colombian body's annual purchase plan, published by the end of February and not revised since, lists a line of COP 100 million or more, expect the SECOP II procurement process created from that very line (open call or special-regime process, not a direct contract) within 270 days of the plan's publication. Window closes 2026-11-07.  
  **Happened** 2026-10-02, 234 days later: ESE HOSPITAL SAN JOSE [700577141], PRESTACIÓN DE SERVICIOS PARA EL ARRENDAMIENTO Y SOPORTE INTEGRAL DE OCHO (8) MÓDULOS COMPLEMENTARIOS DE COGNISALUD INCLUYENDO LA PARAMETRIZACIÓN; IMPLEMENTACIÓN; SOPORTE TÉCNICO; M. [secop2:CO1.NTC.10999747](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.10999747)

Signals with no tender (false alarms): 2025-12-02 UNIVERSIDAD DE CALDAS. [717864078] (MARKETPLACECO1647275771); 2026-01-22 ENELAR E.S.P [701237117] (MARKETPLACECO1662587589); 2026-01-30 POSITIVA S.A [701350050] (MARKETPLACECO1667592397).
Tenders with no signal (misses): [secop2:CO1.NTC.11277496](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.11277496) 2026-11-25; [secop2:CO1.NTC.11277645](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.11277645) 2026-11-25; [secop2:CO1.NTC.11277674](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.11277674) 2026-11-25.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-01 to 2026-11-25; plus lab/corpus_extra/w4pw-co-secop2-processes.jsonl (445361 tenders). Thresholds: lab/bench.py, top of file.
