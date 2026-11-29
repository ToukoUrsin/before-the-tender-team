# PROVEN: Colombia: annual purchase plan line then its process, medical lines

**Idea.** Sector cut of w4pw-co-paa-line-link: lines whose first UNSPSC code is in segment 42.
**Rule.** If a Colombian body's annual purchase plan, published by the end of February and not revised since, lists a line of COP 100 million or more, expect the SECOP II procurement process created from that very line (open call or special-regime process, not a direct contract) within 270 days of the plan's publication.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** SECOP II Plan Anual de Adquisiciones, line detail (datos.gov.co dataset 9sue-ezhx, CC BY-SA 4.0) + plan headers (b6m4-qgqv)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 274 in the file, 251 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 18%: 45 of 251 (95% interval 14% to 23%) |
| Baseline 1: same organisations, random days away from the signal's own window | 85% (organisation level; after the signal: 85%; n=250) |
| Baseline 2: matched organisations without the signal | 86% (111 control organisations) |
| Same organisations, same length of time just before the signal | 85% |
| Lift over random days | 1.00 (95% interval 0.93 to 1.08) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 0.98 (95% interval 0.91 to 1.06) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 3 of 55 codes ever seen in a notice |
| Lead time (signal to tender) | median 47.0 days; middle half 14.0 to 101.0; 64% at least 30 days ahead (n=45) |
| Real tenders in scope | 4057; caught 1462 (36%); missed 2595 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: which plan lines count, by planned month
Fewer false alarms: keep only the strictest source. Fewer misses: add the looser sources.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | ["planned for a later month"] | 59 | 14% (8) | 0.5% (20 of 4057) | 0.98 |
| balanced | ["planned for a later month", "planned for the publication month or earlier"] | 251 | 18% (45) | 36% (1462 of 4057) | 1.00 |
| wide | ["planned for a later month", "planned for the publication month or earlier", "no month stated"] | 274 | 18% (49) | 36% (1477 of 4057) | 1.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 251 scoreable signals (need 30)
- PASS **hit rate**: 18%, 95% interval 14% to 23% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 3 of 55 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.00 (95% interval 0.93 to 1.08) over a baseline of 85%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 47.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-01-31: before 16% (35 of 214), after 27% (10 of 37)

## Leakage
- Signals with any linked tender: 55. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 6 (13%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 55; already in a notice on or before the signal date: 3; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2026-01-31: before 16% (35 of 214), after 27% (10 of 37). Holds.

## Organisations
- 106 organisations in the signals, 105 found as buyers in the corpus (104 exact name, 0 by name inside name, 1 by key words, 0 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2026-01-02: E.S.E. HOSPITAL FRAY LUIS DE LEON [704356708], SUMINISTRO DE MATERIAL DE OSTEOSINTESIS | UNSPSC 42142600;42141900;42142700;42143100;42142500 | planned Enero 2026 | CONTRATACION DIRECTA (MARKETPLACECO1657107782). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1657107782)  
  **Predicted** If a Colombian body's annual purchase plan, published by the end of February and not revised since, lists a line of COP 100 million or more, expect the SECOP II procurement process created from that very line (open call or special-regime process, not a direct contract) within 270 days of the plan's publication. Window closes 2026-09-29.  
  **Happened** 2026-01-16, 14 days later: E.S.E. HOSPITAL FRAY LUIS DE LEON [704356708], CONTRATO DE SUMNISTROS CD-008-2026. [secop2:CO1.NTC.9569319](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.9569319)
- **Saw** 2026-01-04: ESE HOSPITAL DEPARTAMENTAL SAN RAFAEL [702598335], ADQUISICION DE APARATOS MEDICOS; FONENDOSCOPIO; ESTETOSCOPIO; EQUIPO DE ORGANOS; OXIMENTOS; TENSIOMETROS; SILLAS DE RUEDAS; CAMAS HOSPITALAR | UNSPSC 42182100;42182103;42182005;41112200;41112212 | planned Enero 2026 | No Definido (MARKETPLACECO1657261554). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1657261554)  
  **Predicted** If a Colombian body's annual purchase plan, published by the end of February and not revised since, lists a line of COP 100 million or more, expect the SECOP II procurement process created from that very line (open call or special-regime process, not a direct contract) within 270 days of the plan's publication. Window closes 2026-10-01.  
  **Happened** 2026-04-15, 101 days later: ESE HOSPITAL DEPARTAMENTAL SAN RAFAEL [702598335], SUMINISTRO. [secop2:CO1.NTC.10209335](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.10209335)
- **Saw** 2026-01-23: HOSPITAL SAN VICENTE FERRER ESE [704246693], SUMINISTRO DEL MATERIAL MEDICOQUIRURGICO PARA LAS DIFERENTES AREAS ASISTENCIALES DEL HOSPITAL SAN VICENTE FERRER DE ANDALUCIA | UNSPSC 42141500;42142600;42281800;42295400;42311500 | planned Febrero 2026 | CONTRATACION REGIMEN ESPECIAL (MARKETPLACECO1663061723). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1663061723)  
  **Predicted** If a Colombian body's annual purchase plan, published by the end of February and not revised since, lists a line of COP 100 million or more, expect the SECOP II procurement process created from that very line (open call or special-regime process, not a direct contract) within 270 days of the plan's publication. Window closes 2026-10-20.  
  **Happened** 2026-01-28, 5 days later: HOSPITAL SAN VICENTE FERRER ESE [704246693], SUMINISTRO DE MEDICAMENTOS Y MATERIAL MEDICO QUIRURGICO PARA EL HOSPITAL SAN VICENTE FERRER DE ANDALUCIA.. [secop2:CO1.NTC.9849198](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.9849198)
- **Saw** 2026-01-30: ESE METROSALUD [704755099], MATERIAL MEDICO QUIRURGICO | UNSPSC 42291501;42291502;42291601;42291602;42291603 | planned Enero 2026 | CONTRATACION REGIMEN ESPECIAL (MARKETPLACECO1667147591). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1667147591)  
  **Predicted** If a Colombian body's annual purchase plan, published by the end of February and not revised since, lists a line of COP 100 million or more, expect the SECOP II procurement process created from that very line (open call or special-regime process, not a direct contract) within 270 days of the plan's publication. Window closes 2026-10-27.  
  **Happened** 2026-03-18, 47 days later: ESE METROSALUD [704755099], BIOSYSTEMS S.A.S.. [secop2:CO1.NTC.10134913](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.10134913)
- **Saw** 2026-01-30: EMPRESA SOCIAL DEL ESTADO MARIA AUXILIADORA DE GARZON [702510470], ADQUISICION DE EQUIPOS DE IMAGENOLOGIA ( RAYOS X FIJO; MAMOGRAFO Y ECOGRAFOS ) NUEVA TORRE ASISTENCIAL | UNSPSC 42201803 | planned Febrero 2026 | CONTRATACION DIRECTA (MARKETPLACECO1667573325). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1667573325)  
  **Predicted** If a Colombian body's annual purchase plan, published by the end of February and not revised since, lists a line of COP 100 million or more, expect the SECOP II procurement process created from that very line (open call or special-regime process, not a direct contract) within 270 days of the plan's publication. Window closes 2026-10-27.  
  **Happened** 2026-07-06, 157 days later: EMPRESA SOCIAL DEL ESTADO MARIA AUXILIADORA DE GARZON [702510470], DOTACIÓN DE EQUIPOS BIOMÉDICOS. [secop2:CO1.NTC.10464312](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.10464312)

Signals with no tender (false alarms): 2025-12-30 E.S.E HOSPITAL SAN ROQUE [704741198] (MARKETPLACECO1656225996); 2026-01-15 ESE HOSPITAL DEPARTAMENTAL SAN ANTONIO DE PITALITO HUILA [700562036] (MARKETPLACECO1659806130); 2026-01-30 ESE HOSPITAL NUESTRA SEÑORA DEL CARMEN [717978142] (MARKETPLACECO1667708527).
Tenders with no signal (misses): [secop2:CO1.NTC.11277532](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.11277532) 2026-11-25; [secop2:CO1.NTC.11277549](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.11277549) 2026-11-25; [secop2:CO1.NTC.11277669](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.11277669) 2026-11-25.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-01 to 2026-11-25; plus lab/corpus_extra/w4pw-co-secop2-processes.jsonl (445361 tenders). Thresholds: lab/bench.py, top of file.
