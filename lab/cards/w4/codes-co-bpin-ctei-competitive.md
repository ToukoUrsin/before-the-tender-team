# PARTIAL: Colombia: science project approved by OCAD CTeI under a BPIN code, then a competitive SECOP II process tied to the same BPIN

**Idea.** The science royalties board (OCAD CTeI) approves each project by a published agreement that names its BPIN code; SECOP II processes paid from the project are tied to the same BPIN in the open BPIN-per-process table.
**Rule.** If the science royalties board (OCAD CTeI) approves a project by agreement under a BPIN code, expect a competitive SECOP II process tied to that BPIN within 365 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** Colombia, General Royalties System (SGR), science board OCAD CTeI: approval agreements and the matrix of approved projects, Minciencias

**Verdict: PARTIAL.** fails: hit rate (1.0%, 95% interval 0.2% to 5.3% (lower end must reach 10%)); fails: holds after the cut date (cut 2025-01-07: before 0% (0 of 74), after 3.5% (1 of 29); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 276 in the file, 103 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 1.0%: 1 of 103 (95% interval 0.2% to 5.3%) |
| Baseline 1: same organisations, random days away from the signal's own window | 54% (organisation level; after the signal: 54%; n=13) |
| Baseline 2: matched organisations without the signal | 38% (21 control organisations) |
| Same organisations, same length of time just before the signal | 45% |
| Lift over random days | 0.99 (95% interval 0.50 to 1.97) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.36 (95% interval 0.60 to 3.08) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 0 of 15 codes ever seen in a notice |
| Lead time (signal to tender) | median 129.0 days; middle half 129.0 to 129.0; 100% at least 30 days ahead (n=1) |
| Real tenders in scope | 46; caught 14 (30%); missed 32 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 104 | 1.0% (1) | 8.7% (4 of 46) | 1.12 |
| balanced | 365 | 103 | 1.0% (1) | 30% (14 of 46) | 0.99 |
| wide | 730 | 55 | 3.6% (2) | 54% (25 of 46) | 3.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 103 scoreable signals (need 30)
- FAIL **hit rate**: 1.0%, 95% interval 0.2% to 5.3% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 15 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 0.99 (95% interval 0.50 to 1.97) over a baseline of 54%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 276 of 276 dates are estimates; scored 7 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 129.0 days (need 30)
- FAIL **holds after the cut date**: cut 2025-01-07: before 0% (0 of 74), after 3.5% (1 of 29); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 15. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 276. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 15; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2025-01-07: before 0% (0 of 74), after 3.5% (1 of 29); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 121 organisations in the signals, 13 found as buyers in the corpus (3 exact name, 3 by name inside name, 7 by key words, 0 by national id); 108 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-09-08: INSTITUTO TECNOLÓGICO METROPOLITANO DE MEDELLÍN, FORTALECIMIENTO DE LAS CAPACIDADES CIENTÍFICOTECNOLÓGICAS E INTEGRACIÓN DE ESTRATEGIAS BASADAS EN CIENCIA DE DATOS Y BIOECONOMÍA PARA CONTRIBUIR A LA PRODUCTIVIDAD SOSTENIBLE DE LOS SECTORES DEL CAFÉ  (CO-CTEI-2024000100094). [source](https://minciencias.gov.co/sites/default/files/upload/reportes/acuerdo_no._60_de_2025.pdf#bpin=2024000100094)  
  **Predicted** If the science royalties board (OCAD CTeI) approves a project by agreement under a BPIN code, expect a competitive SECOP II process tied to that BPIN within 365 days. Window closes 2026-09-08.  
  **Happened** 2026-01-15, 129 days later: INSTITUCIÓN UNIVERSITARIA ITM, ADQUISICIÓN DE EQUIPOS ANALÍTICOS DE LABORATORIO PROYECTO REGISTRADO ANTE LA DIRECCIÓN DE GESTIÓN DE LA INVESTIGACIÓN; IDENTIFICADO CON CÓDIGO BPIN 2024000100094.. [secop2:CO1.REQ.9666636](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.9528924)

Signals with no tender (false alarms): 2022-08-16 UNIVERSIDAD SIMÓN BOLÍVAR (CO-CTEI-2021000100224); 2023-08-23 UP HOLDING S.A.S. (CO-CTEI-2021000100442); 2025-01-07 UNIVERSIDAD INDUSTRIAL DE SANTANDER -UIS (CO-CTEI-2024000100031).
Tenders with no signal (misses): [secop2:CO1.REQ.10300684](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.10157288) 2026-03-26; [secop2:CO1.REQ.9176911](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.9037032) 2025-10-30; [secop2:CO1.REQ.8680384](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.8548686) 2025-08-04.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-06-24 to 2026-10-22; plus lab/corpus_extra/w4ca-co-bpin-ctei-competitive.jsonl (128 tenders). Thresholds: lab/bench.py, top of file.
