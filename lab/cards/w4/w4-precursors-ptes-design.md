# PROVEN: Portugal: design contract for a named project, then the tender (Portal BASE)

**Idea.** A council that pays an engineer to design the new school will tender the building works a year later.
**Rule.** If a Portuguese public buyer publishes on Portal BASE a contract for the design of a named project (projeto de execução, estudo prévio, projeto de arquitetura or especialidades), expect that buyer's tender call naming the same project in Diário da República within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Portal BASE contract register (IMPIC), yearly open data files on dados.gov.pt

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 15380 in the file, 9868 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 16%: 1601 of 9868 (95% interval 16% to 17%) |
| Baseline 1: same organisations, random days away from the signal's own window | 1.8% (organisation level; after the signal: 16%; n=9864) |
| Baseline 2: matched organisations without the signal | 0% (393 control organisations) |
| Same organisations, same length of time just before the signal | 2.7% |
| Lift over random days | 8.83 (95% interval 7.59 to 10.27) |
| Lift over matched organisations | 1779.44 (95% interval 225.35 to 14051.30) |
| Lead time (signal to tender) | median 341.0 days; middle half 189.0 to 492.0; 97% at least 30 days ahead (n=1601) |
| Real tenders in scope | 170761; caught 2495 (1.5%); missed 168266 |
| Of those in Viran's dataset | 506 in scope, 0 caught |

## What to tune: how many distinctive words of the project name must all be in the tender title (0.5 = 2 words, 0.75 = 3, 1.0 = 4)
Fewer false alarms: raise the confidence threshold: keep only the signals the source or the extraction is sure about. Fewer misses: lower the confidence threshold.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 1.0 | 7814 | 15% (1137) | 1.0% (1689 of 170761) | 10.81 |
| balanced | 0.75 | 9868 | 16% (1601) | 1.5% (2495 of 170761) | 8.83 |
| wide | 0.5 | 11641 | 18% (2122) | 2.1% (3550 of 170761) | 7.25 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 9868 scoreable signals (need 30)
- PASS **hit rate**: 16%, 95% interval 16% to 17% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 8.83 (95% interval 7.59 to 10.27) over a baseline of 1.8%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 1779.44 (95% interval 225.35 to 14051.30) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 341.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-05-26: before 16% (1122 of 6908), after 16% (479 of 2960)

## Leakage
- Signals with any linked tender: 2443. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 4 (0.2%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-05-26: before 16% (1122 of 6908), after 16% (479 of 2960). Holds.

## Organisations
- 1356 organisations in the signals, 1212 found as buyers in the corpus (385 exact name, 4 by name inside name, 30 by key words, 793 by national id); 144 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2018-04-11: Município da Marinha Grande (NIF 505776758), Elaboração de anteprojeto e projeto de execução da requalificação arquitetónica e energética do edifício da Biblioteca Municipal (BASE-CONTRATO-4405400). [source](https://www.base.gov.pt/Base4/pt/detalhe/?type=contratos&id=4405400)  
  **Predicted** If a Portuguese public buyer publishes on Portal BASE a contract for the design of a named project (projeto de execução, estudo prévio, projeto de arquitetura or especialidades), expect that buyer's tender call naming the same project in Diário da República within 730 days. Window closes 2020-04-10.  
  **Happened** 2019-03-18, 341 days later: Município da Marinha Grande (NIF 505776758), Requalificação Arquitetónica e Energética do Edifício da Biblioteca Municipal. [base:172777](https://www.base.gov.pt/Base4/pt/detalhe/?type=anuncios&id=172777)
- **Saw** 2018-11-28: Municipio de Rio Maior (NIF 505656000), Elaboração dos Projetos de Ampliação da Creche da Chainça e da Creche de Malaqueijo (BASE-CONTRATO-4991493). [source](https://www.base.gov.pt/Base4/pt/detalhe/?type=contratos&id=4991493)  
  **Predicted** If a Portuguese public buyer publishes on Portal BASE a contract for the design of a named project (projeto de execução, estudo prévio, projeto de arquitetura or especialidades), expect that buyer's tender call naming the same project in Diário da República within 730 days. Window closes 2020-11-27.  
  **Happened** 2019-02-19, 83 days later: Municipio de Rio Maior (NIF 505656000), Ampliação da Creche da Chainça e da Creche de Malaqueijo. [base:162463](https://www.base.gov.pt/Base4/pt/detalhe/?type=anuncios&id=162463)
- **Saw** 2020-12-22: Município de Aveiro (NIF 505931192), Elaboração do Projeto de Requalificação da antiga Escola primária de Sarrazola (BASE-CONTRATO-7350863). [source](https://www.base.gov.pt/Base4/pt/detalhe/?type=contratos&id=7350863)  
  **Predicted** If a Portuguese public buyer publishes on Portal BASE a contract for the design of a named project (projeto de execução, estudo prévio, projeto de arquitetura or especialidades), expect that buyer's tender call naming the same project in Diário da República within 730 days. Window closes 2022-12-22.  
  **Happened** 2021-06-29, 189 days later: Município de Aveiro (NIF 505931192), Requalificação da Antiga Escola Primária de Sarrazola. [base:276715](https://www.base.gov.pt/Base4/pt/detalhe/?type=anuncios&id=276715)
- **Saw** 2022-08-12: Município de Figueira de Castelo Rodrigo (NIF 505987449), Aquisição de serviços – Projeto de Arquitetura e especialidades “Requalificação de espaço público entre a Av.ª Sá Carneiro e a Av.ª 25 de Abril” (BASE-CONTRATO-9410390). [source](https://www.base.gov.pt/Base4/pt/detalhe/?type=contratos&id=9410390)  
  **Predicted** If a Portuguese public buyer publishes on Portal BASE a contract for the design of a named project (projeto de execução, estudo prévio, projeto de arquitetura or especialidades), expect that buyer's tender call naming the same project in Diário da República within 730 days. Window closes 2024-08-11.  
  **Happened** 2024-04-18, 615 days later: Município de Figueira de Castelo Rodrigo (NIF 505987449), Requalificação de espaço verde entre a Av.ª 25 de Abril e Av.ª Sá Carneiro.. [base:378478](https://www.base.gov.pt/Base4/pt/detalhe/?type=anuncios&id=378478)
- **Saw** 2024-05-29: Unidade Local de Saúde de Coimbra, EPE (NIF 510103448), Aquisição de serviços com vista à elaboração do “Projeto de execução para a ampliação do Serviço de Oncologia – criação de nova zona de espera no Ed. S. Jerónimo do polo HUC” da Unidade Local de Saúde de Coimbra, EPE (BASE-CONTRATO-10741995). [source](https://www.base.gov.pt/Base4/pt/detalhe/?type=contratos&id=10741995)  
  **Predicted** If a Portuguese public buyer publishes on Portal BASE a contract for the design of a named project (projeto de execução, estudo prévio, projeto de arquitetura or especialidades), expect that buyer's tender call naming the same project in Diário da República within 730 days. Window closes 2026-05-29.  
  **Happened** 2025-10-03, 492 days later: Unidade Local de Saúde de Coimbra, EPE (NIF 510103448), Empreitada para ampliação do Serviço de Oncologia– Criação de nova zona de espera no Edifício S. Jerónimo do Polo HUC da Unidade Local de Saúde de Coimbra, E.P.E.. [base:425556](https://www.base.gov.pt/Base4/pt/detalhe/?type=anuncios&id=425556)

Signals with no tender (false alarms): 2018-01-02 Município de Setúbal (NIF 501294104) (BASE-CONTRATO-4072968); 2020-10-09 Município do Porto (NIF 501306099) (BASE-CONTRATO-7120667); 2023-03-17 Universidade Politécnica de Setúbal (NIF 503720364) (BASE-CONTRATO-9869822).
Tenders with no signal (misses): [ted:807540-2026](https://ted.europa.eu/en/notice/-/detail/807540-2026) 2026-11-20; [ted:808262-2026](https://ted.europa.eu/en/notice/-/detail/808262-2026) 2026-11-20; [ted:808339-2026](https://ted.europa.eu/en/notice/-/detail/808339-2026) 2026-11-20.

Corpus: 4,720,359 notices (2,120,847 calls), 2012-01-02 to 2026-11-20; plus lab/corpus_extra/w4-precursors-ptes-base-anuncios.jsonl (230281 tenders). Thresholds: lab/bench.py, top of file.
