# PROVEN: The buyer announces its plan: every TED prior information notice since 2023

**Idea.** A buyer that publishes a prior information notice has budget and a plan, so the call follows.
**Rule.** If a buyer publishes a prior information notice, expect its call in the same CPV class (first 4 digits) within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** TED prior information and planning notices

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 74942 in the file, 56141 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 74%: 41354 of 56141 (95% interval 73% to 74%) |
| Baseline 1: same organisations, random days away from the signal's own window | 42% (organisation level; after the signal: 74%; n=50629) |
| Baseline 2: matched organisations without the signal | 14% (10518 control organisations) |
| Same organisations, same length of time just before the signal | 49% |
| Lift over random days | 1.73 (95% interval 1.71 to 1.75) |
| Lift over matched organisations | 5.13 (95% interval 5.02 to 5.24) |
| Lead time (signal to tender) | median 42.0 days; middle half 15.0 to 97.0; 61% at least 30 days ahead (n=41354) |
| Real tenders in scope | 578263; caught 106679 (18%); missed 471584 |
| Of those in Viran's dataset | 5628 in scope, 1487 caught |

## What to tune: how long we wait for the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 67041 | 66% (43964) | 15% (84081 of 578263) | 2.01 |
| balanced | 365 | 56141 | 74% (41354) | 18% (106679 of 578263) | 1.73 |
| wide | 540 | 47565 | 76% (36388) | 20% (117695 of 578263) | 1.61 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 56141 scoreable signals (need 30)
- PASS **hit rate**: 74%, 95% interval 73% to 74% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 1.73 (95% interval 1.71 to 1.75) over a baseline of 42%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 5.13 (95% interval 5.02 to 5.24) over a baseline of 14%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 42.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-01-28: before 73% (28714 of 39343), after 75% (12640 of 16798)

## Leakage
- Signals with any linked tender: 55213. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 5460 (13%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 74942.

## Out of time
- cut 2025-01-28: before 73% (28714 of 39343), after 75% (12640 of 16798). Holds.

## Organisations
- 12658 organisations in the signals, 12657 found as buyers in the corpus (12657 exact name, 0 by name inside name, 0 by key words, 0 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-07-04: Latvijas Biozinātņu un tehnoloģiju universitāte, Prior information notice (Prior information notice without call for competition): Būvniecības ieceres dokumentācijas izstrādes un autoruzraudzības pakalpojumi LBTU 8.studentu viesnīcas energoefektivitātes paaugstināšanai. [source](https://ted.europa.eu/en/notice/-/detail/399393-2023)  
  **Predicted** If a buyer publishes a prior information notice, expect its call in the same CPV class (first 4 digits) within 365 days. Window closes 2024-07-03.  
  **Happened** 2023-07-19, 15 days later: Latvijas Biozinātņu un tehnoloģiju universitāte, Būvniecības ieceres dokumentācijas izstrāde un autoruzraudzības pakalpojumi LBTU Veterinārmedicīnas fakultātes korpusa (kadastra apzīmējums 09000270156018) energoefektivitātes paaugstināšanai. [ted:437119-2023](https://ted.europa.eu/en/notice/-/detail/437119-2023)
- **Saw** 2023-08-11: Ministerie van Volksgezondheid, Welzijn en Sport dtv RIS, Prior information notice (Prior information notice without call for competition): VWS MC (Marktconsultatie) Arbeidsaanbodpanel 2024-2029 tbv SCP.  Svp reageren op het Marktconsultatiedocument (invullen Bijlage 2) voor 1-9-2023, vóór 10.00 uur. [source](https://ted.europa.eu/en/notice/-/detail/490743-2023)  
  **Predicted** If a buyer publishes a prior information notice, expect its call in the same CPV class (first 4 digits) within 365 days. Window closes 2024-08-10.  
  **Happened** 2023-11-16, 97 days later: Ministerie van Volksgezondheid, Welzijn en Sport dtv RIS, VWS EA Arbeidsaanbodpanel 2024-2029. [ted:695607-2023](https://ted.europa.eu/en/notice/-/detail/695607-2023)
- **Saw** 2023-09-12: Izba Administracji Skarbowej w Lublinie, Prior information notice (Prior information notice without call for competition): Świadczenie usługi utrzymania czystości obiektów i terenów zewnętrznych Izby Administracji Skarbowej w Lublinie w okresie 12 miesięcy.. [source](https://ted.europa.eu/en/notice/-/detail/549610-2023)  
  **Predicted** If a buyer publishes a prior information notice, expect its call in the same CPV class (first 4 digits) within 365 days. Window closes 2024-09-11.  
  **Happened** 2023-10-24, 42 days later: Izba Administracji Skarbowej w Lublinie, Świadczenie usługi utrzymania czystości obiektów i terenów zewnętrznych Izby Administracji Skarbowej w Lublinie w okresie 12 miesięcy.. [ted:644307-2023](https://ted.europa.eu/en/notice/-/detail/644307-2023)
- **Saw** 2023-11-16: Nodrošinājuma valsts aģentūra, Prior information notice (pin-only): Mikroautobusu iegāde PMLP vajadzībām. [source](https://ted.europa.eu/en/notice/-/detail/695492-2023)  
  **Predicted** If a buyer publishes a prior information notice, expect its call in the same CPV class (first 4 digits) within 365 days. Window closes 2024-11-15.  
  **Happened** 2023-11-21, 5 days later: Nodrošinājuma valsts aģentūra, Mikroautobusu iegāde PMLP vajadzībām. [ted:707755-2023](https://ted.europa.eu/en/notice/-/detail/707755-2023)
- **Saw** 2025-01-27: CANAL DE ISABEL II, S.A., M.P., Prior information notice (pin-only): SERVICIOS DE TELECOMUNICACIONES POR SATÉLITE PARA CONEXIÓN EMPLAZAMIENTOS CYII. [source](https://ted.europa.eu/en/notice/-/detail/54127-2025)  
  **Predicted** If a buyer publishes a prior information notice, expect its call in the same CPV class (first 4 digits) within 365 days. Window closes 2026-01-27.  
  **Happened** 2025-07-30, 184 days later: CANAL DE ISABEL II, S.A., M.P., SERVICIO DE TELECOMUNICACIONES DE BANDA ANCHA POR SATÉLITE PARA LA CONEXIÓN DE EMPLAZAMIENTOS AISLADOS DEL CANAL DE ISABEL II, S.A., M.P.. [ted:498126-2025](https://ted.europa.eu/en/notice/-/detail/498126-2025)

Signals with no tender (false alarms): 2023-01-02 Regione Liguria - Settore Stazione Unica Appaltante Regionale - SUAR; 2024-01-09 AVINOR AS; 2024-12-18 Landkreis Ravensburg.
Tenders with no signal (misses): [ted:824558-2026](https://ted.europa.eu/en/notice/-/detail/824558-2026) 2026-11-27; [ted:824569-2026](https://ted.europa.eu/en/notice/-/detail/824569-2026) 2026-11-27; [ted:824573-2026](https://ted.europa.eu/en/notice/-/detail/824573-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
