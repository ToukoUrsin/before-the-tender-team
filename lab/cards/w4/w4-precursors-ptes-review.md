# PROVEN: Portugal: design review contract for a named project, then the tender (Portal BASE)

**Idea.** A buyer that pays for an independent review of a finished design is about to tender the works.
**Rule.** If a Portuguese public buyer publishes on Portal BASE a contract to review the design of a named project (revisão de projeto), expect that buyer's tender call naming the same project in Diário da República within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Portal BASE contract register (IMPIC), yearly open data files on dados.gov.pt

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 2024 in the file, 1237 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 31%: 384 of 1237 (95% interval 29% to 34%) |
| Baseline 1: same organisations, random days away from the signal's own window | 3.5% (organisation level; after the signal: 31%; n=1237) |
| Baseline 2: matched organisations without the signal | 0.2% (441 control organisations) |
| Same organisations, same length of time just before the signal | 9.5% |
| Lift over random days | 8.74 (95% interval 6.46 to 11.82) |
| Lift over matched organisations | 142.41 (95% interval 43.13 to 470.17) |
| Lead time (signal to tender) | median 204.0 days; middle half 107.0 to 311.2; 97% at least 30 days ahead (n=384) |
| Real tenders in scope | 118732; caught 798 (0.7%); missed 117934 |
| Of those in Viran's dataset | 365 in scope, 0 caught |

## What to tune: how many distinctive words of the project name must all be in the tender title (0.5 = 2 words, 0.75 = 3, 1.0 = 4)
Fewer false alarms: raise the confidence threshold: keep only the signals the source or the extraction is sure about. Fewer misses: lower the confidence threshold.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 1.0 | 938 | 28% (259) | 0.4% (503 of 118732) | 12.78 |
| balanced | 0.75 | 1237 | 31% (384) | 0.7% (798 of 118732) | 8.74 |
| wide | 0.5 | 1461 | 33% (485) | 0.9% (1037 of 118732) | 7.28 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1237 scoreable signals (need 30)
- PASS **hit rate**: 31%, 95% interval 29% to 34% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 8.74 (95% interval 6.46 to 11.82) over a baseline of 3.5%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 142.41 (95% interval 43.13 to 470.17) over a baseline of 0.2%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 204.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-03-11: before 30% (256 of 866), after 34% (128 of 371)

## Leakage
- Signals with any linked tender: 631. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 2 (0.5%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-03-11: before 30% (256 of 866), after 34% (128 of 371). Holds.

## Organisations
- 436 organisations in the signals, 436 found as buyers in the corpus (60 exact name, 0 by name inside name, 2 by key words, 374 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2018-06-13: Gestão e Obras do Porto, E.M. (NIF 505037238), Revisão de Projeto do Terminal Intermodal de Campanhã (BASE-CONTRATO-4547299). [source](https://www.base.gov.pt/Base4/pt/detalhe/?type=contratos&id=4547299)  
  **Predicted** If a Portuguese public buyer publishes on Portal BASE a contract to review the design of a named project (revisão de projeto), expect that buyer's tender call naming the same project in Diário da República within 730 days. Window closes 2020-06-12.  
  **Happened** 2018-09-28, 107 days later: Gestão e Obras do Porto, E.M. (NIF 505037238), Empreitada de Obras Públicas do Terminal Intermodal de Campanhã. [base:183726](https://www.base.gov.pt/Base4/pt/detalhe/?type=anuncios&id=183726)
- **Saw** 2019-08-29: Município de Santa Maria da Feira (NIF 501157280), Revisão do Projeto de execução ciclovia da Feira - Percurso urbano Cáster (BASE-CONTRATO-5804524). [source](https://www.base.gov.pt/Base4/pt/detalhe/?type=contratos&id=5804524)  
  **Predicted** If a Portuguese public buyer publishes on Portal BASE a contract to review the design of a named project (revisão de projeto), expect that buyer's tender call naming the same project in Diário da República within 730 days. Window closes 2021-08-28.  
  **Happened** 2020-12-15, 474 days later: Município de Santa Maria da Feira (NIF 501157280), Ciclovia da Feira - Percurso Urbano do Cáster. [base:255701](https://www.base.gov.pt/Base4/pt/detalhe/?type=anuncios&id=255701)
- **Saw** 2022-07-14: Município de Oeiras (NIF 500745943), Aquisição de serviços de revisão dos projetos de execução de arquitetura e especialidades do novo estaleiro da Junta de Freguesia de Linda-a-Velha (BASE-CONTRATO-9350088). [source](https://www.base.gov.pt/Base4/pt/detalhe/?type=contratos&id=9350088)  
  **Predicted** If a Portuguese public buyer publishes on Portal BASE a contract to review the design of a named project (revisão de projeto), expect that buyer's tender call naming the same project in Diário da República within 730 days. Window closes 2024-07-13.  
  **Happened** 2023-02-01, 202 days later: Município de Oeiras (NIF 500745943), 18/DPE/2022 - Novo Estaleiro da Junta de Freguesia de Linda-a-Velha. [base:339259](https://www.base.gov.pt/Base4/pt/detalhe/?type=anuncios&id=339259)
- **Saw** 2023-12-22: Município de Vila Velha de Ródão (NIF 506642798), Aquisição de serviços para a “revisão de projeto - requalificação urbanística da rua da estrada (BASE-CONTRATO-10404300). [source](https://www.base.gov.pt/Base4/pt/detalhe/?type=contratos&id=10404300)  
  **Predicted** If a Portuguese public buyer publishes on Portal BASE a contract to review the design of a named project (revisão de projeto), expect that buyer's tender call naming the same project in Diário da República within 730 days. Window closes 2025-12-21.  
  **Happened** 2024-10-28, 311 days later: Município de Vila Velha de Ródão (NIF 506642798), Requalificação urbanística da rua da estrada. [base:390503](https://www.base.gov.pt/Base4/pt/detalhe/?type=anuncios&id=390503)
- **Saw** 2024-05-03: Município de Santa Cruz (NIF 511244681), Aquisição de serviços de Revisão de Projeto relativo a Reabilitação, adaptação e ampliação da nova Esquadra da Polícia de Segurança Pública de Santa Cruz (BASE-CONTRATO-10697493). [source](https://www.base.gov.pt/Base4/pt/detalhe/?type=contratos&id=10697493)  
  **Predicted** If a Portuguese public buyer publishes on Portal BASE a contract to review the design of a named project (revisão de projeto), expect that buyer's tender call naming the same project in Diário da República within 730 days. Window closes 2026-05-03.  
  **Happened** 2024-06-27, 55 days later: Município de Santa Cruz (NIF 511244681), Empreitada para a obra de Reabilitação, adaptação e ampliação da nova Esquadra da Polícia de Segurança Pública de Santa Cruz. [base:382458](https://www.base.gov.pt/Base4/pt/detalhe/?type=anuncios&id=382458)

Signals with no tender (false alarms): 2018-01-10 Município de Lisboa (NIF 500051070) (BASE-CONTRATO-4109667); 2021-08-03 Município de Loures (NIF 501294996) (BASE-CONTRATO-7782933); 2023-12-19 Município de Póvoa de Varzim (NIF 506741400) (BASE-CONTRATO-10398245).
Tenders with no signal (misses): [ted:809586-2026](https://ted.europa.eu/en/notice/-/detail/809586-2026) 2026-11-20; [ted:810208-2026](https://ted.europa.eu/en/notice/-/detail/810208-2026) 2026-11-20; [ted:810291-2026](https://ted.europa.eu/en/notice/-/detail/810291-2026) 2026-11-20.

Corpus: 4,720,359 notices (2,120,847 calls), 2012-01-02 to 2026-11-20; plus lab/corpus_extra/w4-precursors-ptes-base-anuncios.jsonl (230281 tenders). Thresholds: lab/bench.py, top of file.
