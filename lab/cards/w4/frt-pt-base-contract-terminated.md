# PARTIAL: Portugal: the buyer closes a contract in BASE as terminated (resolução do contrato)

**Idea.** When a buyer terminates a contract before it is performed, the need is still there and the buyer must buy the same object again.
**Rule.** If a Portuguese buyer closes a contract in BASE as terminated (resolução do contrato), expect a new competition notice from that buyer for the same object within 365 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** Portal BASE (IMPIC), open data 'Contratos de 2012 a 2026', field tipoFimContrato = 'Resolução do Contrato' or 'Revogação do Contrato', with dataFechoContrato

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.22 (95% interval 0.94 to 1.58) over a baseline of 34%; need 1.5 with the lower end above 1.2); fails: signal dates are public dates (463 of 463 dates are estimates and the file does not say how late the real public day can be (limit 10%)); fails: holds after the cut date (cut 2025-02-04: before 40% (53 of 134), after 46% (26 of 57))

| | |
|---|---|
| Signals | 463 in the file, 191 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 41%: 79 of 191 (95% interval 35% to 48%) |
| Baseline 1: same organisations, random days away from the signal's own window | 34% (organisation level; after the signal: 41%; n=191) |
| Baseline 2: matched organisations without the signal | 2.9% (477 control organisations) |
| Same organisations, same length of time just before the signal | 41% |
| Lift over random days | 1.22 (95% interval 0.94 to 1.58) |
| Lift over matched organisations | 13.03 (95% interval 5.86 to 28.97) |
| Lead time (signal to tender) | median 90.0 days; middle half 36.5 to 181.5; 76% at least 30 days ahead (n=79) |
| Real tenders in scope | 51762; caught 281 (0.5%); missed 51481 |
| Of those in Viran's dataset | 253 in scope, 0 caught |

## What to tune: how the contract ended and how it was first awarded
Fewer false alarms: keep only the strictest source. Fewer misses: add the looser sources.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | ["termination, contract first awarded by open competition"] | 156 | 47% (73) | 0.5% (261 of 51762) | 1.25 |
| balanced | ["termination, contract first awarded by open competition", "termination, other procedure (framework call-off, direct award)"] | 191 | 41% (79) | 0.5% (281 of 51762) | 1.22 |
| wide | ["termination, contract first awarded by open competition", "termination, other procedure (framework call-off, direct award)", "ended by mutual agreement (revoga\u00e7\u00e3o)"] | 333 | 38% (125) | 0.8% (410 of 51762) | 1.23 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 191 scoreable signals (need 30)
- PASS **hit rate**: 41%, 95% interval 35% to 48% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.22 (95% interval 0.94 to 1.58) over a baseline of 34%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 13.03 (95% interval 5.86 to 28.97) over a baseline of 2.9%; need 1.5 with the lower end above 1.2
- FAIL **signal dates are public dates**: 463 of 463 dates are estimates and the file does not say how late the real public day can be (limit 10%)
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 90.0 days (need 30)
- FAIL **holds after the cut date**: cut 2025-02-04: before 40% (53 of 134), after 46% (26 of 57)

## Leakage
- Signals with any linked tender: 143. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 7 (8.9%). Signals dated by an archive copy or an estimate: 463. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-02-04: before 40% (53 of 134), after 46% (26 of 57). Does not hold.

## Organisations
- 257 organisations in the signals, 250 found as buyers in the corpus (33 exact name, 0 by name inside name, 0 by key words, 217 by national id); 7 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-02-27: Município de Vimioso, BASE: Município de Vimioso closed the contract "Aquisição de Material de Transporte - Aquisição de Cisterna" with TradiValladarys - Export/Import, Lda (NIF 516105752) as 'Resolução do Contrato' on 2023-02-27 (contract value 75000 EUR, Concurso público, signed 2022-11-22); buyer's note: | Incumprimen (BASE-9614333). [source](https://www.base.gov.pt/Base4/pt/detalhe/?type=contratos&id=9614333)  
  **Predicted** If a Portuguese buyer closes a contract in BASE as terminated (resolução do contrato), expect a new competition notice from that buyer for the same object within 365 days. Window closes 2024-02-27.  
  **Happened** 2023-03-06, 7 days later: Município de Vimioso, Aquisição de Material de Transporte - Aquisição de Cisterna. [basept:3336/2023](https://dre.pt/application/file/208222186)
- **Saw** 2023-09-07: Município de Cinfães, BASE: Município de Cinfães closed the contract "Requalificação do Espaço Cultural de Tarouquela" with C.M. Carvalho, Unipessoal, Lda. (NIF 508634385) as 'Resolução do Contrato' on 2023-09-07 (contract value 359600 EUR, Concurso público, signed 2021-03-08); buyer's note: Suspensão da obras | Revisões (BASE-7568044). [source](https://www.base.gov.pt/Base4/pt/detalhe/?type=contratos&id=7568044)  
  **Predicted** If a Portuguese buyer closes a contract in BASE as terminated (resolução do contrato), expect a new competition notice from that buyer for the same object within 365 days. Window closes 2024-09-06.  
  **Happened** 2024-07-11, 308 days later: Município de Cinfães, Requalificação do Espaço Cultural de Tarouquela. [basept:14186/2024](https://files.diariodarepublica.pt/cp_hora/2024/07/133/417888182.pdf)
- **Saw** 2023-10-06: Município de Mirandela, BASE: Município de Mirandela closed the contract "PARU 2 - Reabilitação da Estrutura Verde no Vale da Azenha entre o Parque Império e a Reginorde - Fase 1." with Sigmacometa, Lda. (NIF 513337920) as 'Resolução do Contrato' on 2023-10-06 (contract value 299816 EUR, Concurso público, signed 2023-04-18 (BASE-9939510). [source](https://www.base.gov.pt/Base4/pt/detalhe/?type=contratos&id=9939510)  
  **Predicted** If a Portuguese buyer closes a contract in BASE as terminated (resolução do contrato), expect a new competition notice from that buyer for the same object within 365 days. Window closes 2024-10-05.  
  **Happened** 2024-04-03, 180 days later: Município de Mirandela, PARU 2 - Reabilitação da Estrutura Verde no Vale da Azenha entre o Parque Império e a Reginorde - fase 1. [basept:6073/2024](https://files.diariodarepublica.pt/cp_hora/2024/04/066/417560155.pdf)
- **Saw** 2024-12-04: Serviços Partilhados do Ministério da Saúde, EPE, BASE: Serviços Partilhados do Ministério da Saúde, EPE closed the contract "Serviços de gestão de projeto e serviços de desenvolvimento e manutenção no âmbito da Prescrição Eletrónica Mé" with Marcos Barrosa, Unipessoal, Lda., (NIF 515371378) as 'Resolução do Contrato' on 2024-12-04 (contract value  (BASE-10885251). [source](https://www.base.gov.pt/Base4/pt/detalhe/?type=contratos&id=10885251)  
  **Predicted** If a Portuguese buyer closes a contract in BASE as terminated (resolução do contrato), expect a new competition notice from that buyer for the same object within 365 days. Window closes 2025-12-04.  
  **Happened** 2025-03-04, 90 days later: SPMS, EPE - Serviços Partilhados do Ministério da Saúde, EPE, (DAG) Aquisição de serviços de desenvolvimento de uma solução de inteligência artificial para integração de Prescrição Eletrónica Médica (PEM), para o Pilar 4 – Reforma dos SI dos Registos Nacionais   [PRR] [20250056]. [ted:141781-2025](https://ted.europa.eu/en/notice/-/detail/141781-2025)
- **Saw** 2025-09-30: Universidade Politécnica de Viana do Castelo, BASE: Universidade Politécnica de Viana do Castelo closed the contract "2023/CPI/004 - Aquisição de Serviços de Limpeza" with Rego de Almeida,Lda (NIF 508266548) as 'Resolução do Contrato' on 2025-09-30 (contract value 716309 EUR, Concurso público, signed 2024-03-19); buyer's note: Resolução do cont (BASE-10634281). [source](https://www.base.gov.pt/Base4/pt/detalhe/?type=contratos&id=10634281)  
  **Predicted** If a Portuguese buyer closes a contract in BASE as terminated (resolução do contrato), expect a new competition notice from that buyer for the same object within 365 days. Window closes 2026-09-30.  
  **Happened** 2025-11-03, 34 days later: Instituto Politécnico de Viana do Castelo, 2025/CPI/006 - Aquisição de Serviços de Limpeza. [ted:725953-2025](https://ted.europa.eu/en/notice/-/detail/725953-2025)

Signals with no tender (false alarms): 2023-01-12 Município de Grândola (BASE-7668605); 2023-12-13 Serviços Partilhados do Ministério da Saúde, EPE (BASE-9593791); 2024-12-11 Serviços Partilhados do Ministério da Saúde, EPE (BASE-10310104).
Tenders with no signal (misses): [ted:807540-2026](https://ted.europa.eu/en/notice/-/detail/807540-2026) 2026-11-20; [ted:808115-2026](https://ted.europa.eu/en/notice/-/detail/808115-2026) 2026-11-20; [ted:808899-2026](https://ted.europa.eu/en/notice/-/detail/808899-2026) 2026-11-20.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-01-02 to 2026-11-20; plus lab/corpus_extra/w4frt-pt-base-anuncios.jsonl (105055 tenders). Thresholds: lab/bench.py, top of file.
