# PARTIAL: Colombia: plan line then same body + same UNSPSC family around the planned month, lab lines

**Idea.** Sector cut of w4pw-co-paa-org-unspsc.
**Rule.** If a Colombian body's frozen annual purchase plan lists a line of COP 100 million or more with a planned start month, expect a SECOP II process (open call or special-regime process) from the same body in the same UNSPSC family (first 4 digits) between 30 days before and 60 days after the first day of that month.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** SECOP II Plan Anual de Adquisiciones, line detail (datos.gov.co dataset 9sue-ezhx, CC BY-SA 4.0) + plan headers (b6m4-qgqv)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.21 (95% interval 0.97 to 1.50) over a baseline of 35%; need 1.5 with the lower end above 1.2); fails: lead time (median 11.0 days (need 30))

| | |
|---|---|
| Signals | 264 in the file, 259 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 42%: 110 of 259 (95% interval 37% to 49%) |
| Baseline 1: same organisations, random days away from the signal's own window | 35% (organisation level; after the signal: 42%; n=259) |
| Baseline 2: matched organisations without the signal | 21% (88 control organisations) |
| Same organisations, same length of time just before the signal | 38% |
| Lift over random days | 1.21 (95% interval 0.97 to 1.50) |
| Lift over matched organisations | 1.97 (95% interval 1.50 to 2.58) |
| Lead time (signal to tender) | median 11.0 days; middle half 2.0 to 21.8; 19% at least 30 days ahead (n=110) |
| Real tenders in scope | 2292; caught 199 (8.7%); missed 2093 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how far from the planned month the process may fall
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | [0, 31] | 259 | 18% (47) | 2.8% (64 of 2292) | 1.37 |
| balanced | 60 | 259 | 42% (110) | 8.7% (199 of 2292) | 1.21 |
| wide | [-60, 120] | 254 | 53% (135) | 19% (426 of 2292) | 1.13 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 259 scoreable signals (need 30)
- PASS **hit rate**: 42%, 95% interval 37% to 49% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.21 (95% interval 0.97 to 1.50) over a baseline of 35%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 1.97 (95% interval 1.50 to 2.58) over a baseline of 21%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 11.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-01-28: before 47% (87 of 186), after 32% (23 of 73)

## Leakage
- Signals with any linked tender: 148. Tender on or before the signal (and none after): 10. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 46 (42%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-01-28: before 47% (87 of 186), after 32% (23 of 73). Holds.

## Organisations
- 116 organisations in the signals, 113 found as buyers in the corpus (112 exact name, 0 by name inside name, 1 by key words, 0 by national id); 3 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-02-01: ESENTTIA S.A. [719761322], COMPRAS SENSORES Y COMPONENTES | UNSPSC 41112403 | planned Enero 2025 | CONTRATACION REGIMEN ESPECIAL (MARKETPLACECO1549834758). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1549834758)  
  **Predicted** If a Colombian body's frozen annual purchase plan lists a line of COP 100 million or more with a planned start month, expect a SECOP II process (open call or special-regime process) from the same body in the same UNSPSC family (first 4 digits) between 30 days before and 60 days after the first day of that month. Window closes 2025-03-02.  
  **Happened** 2025-02-03, 2 days later: ESENTTIA S.A. [719761322], Suministro de Sensores Inductivos. [secop2:CO1.NTC.7525978](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.7525978)
- **Saw** 2026-01-20: EMPRESA SOCIAL DEL ESTADO HOSPITAL SAN ANTONIO DE SESQUILE [704079086], SUMINISTRO DE INSUMOS Y/O MATERIAL DE LABORATORIO CLINICO | UNSPSC 41121500;41121700;41121800 | planned Enero 2026 | CONTRATACION REGIMEN ESPECIAL (MARKETPLACECO1661281802). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1661281802)  
  **Predicted** If a Colombian body's frozen annual purchase plan lists a line of COP 100 million or more with a planned start month, expect a SECOP II process (open call or special-regime process) from the same body in the same UNSPSC family (first 4 digits) between 30 days before and 60 days after the first day of that month. Window closes 2026-03-02.  
  **Happened** 2026-02-28, 39 days later: EMPRESA SOCIAL DEL ESTADO HOSPITAL SAN ANTONIO DE SESQUILE [704079086], ADQUISCION DE KITS PARA EL CONTROL DE CALIDAD DEL LABORATORIO CLINICO DE LA E.S.E. HOSPITAL SAN ANTONIO DE SESQUILE Y PUESTO DE SALUD DE GACHANCIPA. [secop2:CO1.NTC.10080114](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.10080114)
- **Saw** 2026-01-30: ESE METROSALUD [704755099], ADQUISICION DE MATERIALES Y REACTIVOS DE LABORATORIO CLINICO | UNSPSC 41116000;41113035 | planned Enero 2026 | CONTRATACION REGIMEN ESPECIAL (MARKETPLACECO1667147409). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1667147409)  
  **Predicted** If a Colombian body's frozen annual purchase plan lists a line of COP 100 million or more with a planned start month, expect a SECOP II process (open call or special-regime process) from the same body in the same UNSPSC family (first 4 digits) between 30 days before and 60 days after the first day of that month. Window closes 2026-03-02.  
  **Happened** 2026-02-20, 21 days later: ESE METROSALUD [704755099], M&M DIAGNOSTICS S.A.S.. [secop2:CO1.NTC.10052472](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.10052472)
- **Saw** 2026-01-30: ESE METROSALUD [704755099], MATERIAL MEDICO QUIRURGICO (INSUMOS M/POX) | UNSPSC 41121502;41123403;42311502;73101702 | planned Enero 2026 | CONTRATACION REGIMEN ESPECIAL (MARKETPLACECO1667147504). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1667147504)  
  **Predicted** If a Colombian body's frozen annual purchase plan lists a line of COP 100 million or more with a planned start month, expect a SECOP II process (open call or special-regime process) from the same body in the same UNSPSC family (first 4 digits) between 30 days before and 60 days after the first day of that month. Window closes 2026-03-02.  
  **Happened** 2026-01-31, 1 days later: ESE METROSALUD [704755099], M2R CONSULTORIAS. [secop2:CO1.NTC.9947012](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.9947012)
- **Saw** 2026-01-31: EMPRESA SOCIAL DEL ESTADO HOSPITAL SAN VICENTE DE PAUL REMEDIOS [703985846], SUMINISTRO DE INSUMOS DE LABORATORIO PARA LA ESE HOSPITAL SAN VICENTE DE PAUL | UNSPSC 41121800;41104929;41105908;41115819;41115830 | planned Enero 2026 | CONTRATACION DIRECTA (MARKETPLACECO1668126536). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1668126536)  
  **Predicted** If a Colombian body's frozen annual purchase plan lists a line of COP 100 million or more with a planned start month, expect a SECOP II process (open call or special-regime process) from the same body in the same UNSPSC family (first 4 digits) between 30 days before and 60 days after the first day of that month. Window closes 2026-03-02.  
  **Happened** 2026-02-11, 11 days later: EMPRESA SOCIAL DEL ESTADO HOSPITAL SAN VICENTE DE PAUL REMEDIOS [703985846], VINALAB DISTRIBUCIONES SAS. [secop2:CO1.NTC.10014108](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.10014108)

Signals with no tender (false alarms): 2025-01-07 ESE HOSPITAL NUESTRA SEÑORA DEL PERPETUO SOCORRO DE DABEIBA [704180488] (MARKETPLACECO1536417866); 2025-02-16 EMPRESAS PUBLICAS MUNICIPALES DE SIBATE S.C.A. E.S.P. [701106817] (MARKETPLACECO1553869619); 2026-01-28 EMPRESA DE SERVICIOS PUBLICOS DE COTA SA ESP [712431139] (MARKETPLACECO1665077984).
Tenders with no signal (misses): [secop2:CO1.NTC.11277368](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.11277368) 2026-11-25; [secop2:CO1.NTC.11277571](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.11277571) 2026-11-25; [secop2:CO1.NTC.11277695](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.11277695) 2026-11-25.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-01 to 2026-11-25; plus lab/corpus_extra/w4pw-co-secop2-processes.jsonl (445361 tenders). Thresholds: lab/bench.py, top of file.
