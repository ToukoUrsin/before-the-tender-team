# PARTIAL: Portugal: procurement advice or feasibility study for a named project, then the tender (Portal BASE)

**Idea.** A buyer that hires help to write tender documents or a feasibility study will tender the thing itself next.
**Rule.** If a Portuguese public buyer publishes on Portal BASE a contract for procurement advice, tender documents, a feasibility study or project management naming a project, expect that buyer's tender call naming the same project in Diário da República within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Portal BASE contract register (IMPIC), yearly open data files on dados.gov.pt

**Verdict: PARTIAL.** fails: hit rate (3.3%, 95% interval 2.0% to 5.2% (lower end must reach 10%))

| | |
|---|---|
| Signals | 828 in the file, 491 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 3.3%: 16 of 491 (95% interval 2.0% to 5.2%) |
| Baseline 1: same organisations, random days away from the signal's own window | 0.7% (organisation level; after the signal: 3.3%; n=491) |
| Baseline 2: matched organisations without the signal | 0.0% (616 control organisations) |
| Same organisations, same length of time just before the signal | 2.9% |
| Lift over random days | 4.01 (95% interval 1.37 to 11.71) |
| Lift over matched organisations | 23.57 (95% interval 2.16 to 256.88) |
| Lead time (signal to tender) | median 281.0 days; middle half 88.2 to 426.8; 94% at least 30 days ahead (n=16) |
| Real tenders in scope | 83525; caught 35 (0.0%); missed 83490 |
| Of those in Viran's dataset | 272 in scope, 0 caught |

## What to tune: how many distinctive words of the project name must all be in the tender title (0.5 = 2 words, 0.75 = 3, 1.0 = 4)
Fewer false alarms: raise the confidence threshold: keep only the signals the source or the extraction is sure about. Fewer misses: lower the confidence threshold.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 1.0 | 404 | 2.2% (9) | 0.0% (18 of 83525) | 3.62 |
| balanced | 0.75 | 491 | 3.3% (16) | 0.0% (35 of 83525) | 4.01 |
| wide | 0.5 | 573 | 4.4% (25) | 0.1% (49 of 83525) | 3.86 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 491 scoreable signals (need 30)
- FAIL **hit rate**: 3.3%, 95% interval 2.0% to 5.2% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 4.01 (95% interval 1.37 to 11.71) over a baseline of 0.7%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 23.57 (95% interval 2.16 to 256.88) over a baseline of 0.0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 281.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-01-30: before 2.9% (10 of 344), after 4.1% (6 of 147)

## Leakage
- Signals with any linked tender: 34. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-01-30: before 2.9% (10 of 344), after 4.1% (6 of 147). Holds.

## Organisations
- 384 organisations in the signals, 370 found as buyers in the corpus (56 exact name, 0 by name inside name, 7 by key words, 307 by national id); 14 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2018-03-06: EGEAC - Empresa de Gestão de Equipamentos e Animação Cultural, EM, SA (NIF 503584215), Aquisição de serviços de coordenação de projecto, assessoria técnica e promoção do concurso público para a obra de remodelação da Casa Fernando Pessoa. (BASE-CONTRATO-4327750). [source](https://www.base.gov.pt/Base4/pt/detalhe/?type=contratos&id=4327750)  
  **Predicted** If a Portuguese public buyer publishes on Portal BASE a contract for procurement advice, tender documents, a feasibility study or project management naming a project, expect that buyer's tender call naming the same project in Diário da República within 730 days. Window closes 2020-03-05.  
  **Happened** 2018-05-25, 80 days later: EGEAC - Empresa de Gestão de Equipamentos e Animação Cultural, EM, SA (NIF 503584215), Contrato de empreitada de reabilitação da Casa Fernando Pessoa, sita na Rua Coelho da Rocha, nº 16, em Lisboa. [base:139026](https://www.base.gov.pt/Base4/pt/detalhe/?type=anuncios&id=139026)
- **Saw** 2019-07-30: SERVIÇOS MUNICIPALIZADOS DE ELECTRICIDADE, ÁGUA E SANEAMENTO DA MAIA (NIF 680015124), PRESTAÇÃO DE SERVIÇOS DE ELABORAÇÃO DE CADERNO DE ENCARGOS PARA ADJUDICAÇÃO DA EXPLORAÇÃO DA ETAR DE PARADA E DA ESTAÇÃO DE COMPOSTAGEM DE LAMAS (BASE-CONTRATO-5741212). [source](https://www.base.gov.pt/Base4/pt/detalhe/?type=contratos&id=5741212)  
  **Predicted** If a Portuguese public buyer publishes on Portal BASE a contract for procurement advice, tender documents, a feasibility study or project management naming a project, expect that buyer's tender call naming the same project in Diário da República within 730 days. Window closes 2021-07-29.  
  **Happened** 2020-09-10, 408 days later: SERVIÇOS MUNICIPALIZADOS DE ELECTRICIDADE, ÁGUA E SANEAMENTO DA MAIA (NIF 680015124), PRESTAÇÃO DE SERVIÇOS DE OPERAÇÃO, MANUTENÇÃO E CONSERVAÇÃO DA ETAR DE PARADA E DA ESTAÇÃO DE COMPOSTAGEM DE LAMAS DE PARADA. [base:220094](https://www.base.gov.pt/Base4/pt/detalhe/?type=anuncios&id=220094)
- **Saw** 2023-06-26: Municipio de Rio Maior (NIF 505656000), Assessoria ao júri do procedimento do concurso limitado por prévia qualificação, com publicação de anúncio no JOUE para "Conceção-construção das ações previstas no Projeto de Investimento Nº 76 - “Parque Empresarial de Á (BASE-CONTRATO-10091547). [source](https://www.base.gov.pt/Base4/pt/detalhe/?type=contratos&id=10091547)  
  **Predicted** If a Portuguese public buyer publishes on Portal BASE a contract for procurement advice, tender documents, a feasibility study or project management naming a project, expect that buyer's tender call naming the same project in Diário da República within 730 days. Window closes 2025-06-25.  
  **Happened** 2025-01-31, 585 days later: Municipio de Rio Maior (NIF 505656000), Conceção-construção das ações previstas no Projeto de Investimento C07-i01.03 – “Áreas de Acolhimento Empresarial (AAE) - Rio Maior New Generation Business” (Aviso nº 02/c7-i01/2021 -PRR, componente 7. [base:400780](https://www.base.gov.pt/Base4/pt/detalhe/?type=anuncios&id=400780)
- **Saw** 2023-07-25: Associação de Municípios para a Gestão Sustentável de Resíduos do Grande Porto - LIPOR (NIF 501394192), 1023000553 - Ajuste Direto para a Prestação de Serviços de Consultoria à Elaboração de um Caderno de Encargos para Montagem de uma Unidade Piloto de Triagem de Têxteis (BASE-CONTRATO-10158707). [source](https://www.base.gov.pt/Base4/pt/detalhe/?type=contratos&id=10158707)  
  **Predicted** If a Portuguese public buyer publishes on Portal BASE a contract for procurement advice, tender documents, a feasibility study or project management naming a project, expect that buyer's tender call naming the same project in Diário da República within 730 days. Window closes 2025-07-24.  
  **Happened** 2024-04-19, 269 days later: Associação de Municípios para a Gestão Sustentável de Resíduos do Grande Porto - LIPOR (NIF 501394192), Concurso Público com Publicidade Internacional para aquisição e montagem de uma unidade piloto de triagem de têxteis, no âmbito do Projeto BE@T - Projeto Nº C12 de bioeconomia na Indústria Têxtil. [base:378429](https://www.base.gov.pt/Base4/pt/detalhe/?type=anuncios&id=378429)
- **Saw** 2023-09-18: Secretaria-Geral do Ministério do Trabalho, Solidariedade e Segurança Social (NIF 600081966), Aquisição de Serviços de Consultoria para elaboração das peças dos procedimentos referente à operação de melhoria da eficiência energética do edifício da Secretaria-Geral do MTSSS (BASE-CONTRATO-10244277). [source](https://www.base.gov.pt/Base4/pt/detalhe/?type=contratos&id=10244277)  
  **Predicted** If a Portuguese public buyer publishes on Portal BASE a contract for procurement advice, tender documents, a feasibility study or project management naming a project, expect that buyer's tender call naming the same project in Diário da República within 730 days. Window closes 2025-09-17.  
  **Happened** 2023-10-30, 42 days later: Secretaria-Geral do Ministério do Trabalho, Solidariedade e Segurança Social (NIF 600081966), Ação M4 Instalação de sistema fotovoltaico para autoconsumo referente à operação de melhoria da eficiência energética do edifício da Secretaria&#8208;Geral do MTSSS. [base:359876](https://www.base.gov.pt/Base4/pt/detalhe/?type=anuncios&id=359876)

Signals with no tender (false alarms): 2018-01-02 Serviços Partilhados do Ministério da Saúde, EPE (NIF 509540716) (BASE-CONTRATO-4073062); 2020-10-29 Município de Gondomar (NIF 506848957) (BASE-CONTRATO-7237633); 2022-12-05 Secretaria-Geral do Ministério do Ambiente e Energia (NIF 600086330) (BASE-CONTRATO-9602200).
Tenders with no signal (misses): [ted:807540-2026](https://ted.europa.eu/en/notice/-/detail/807540-2026) 2026-11-20; [ted:808899-2026](https://ted.europa.eu/en/notice/-/detail/808899-2026) 2026-11-20; [ted:809586-2026](https://ted.europa.eu/en/notice/-/detail/809586-2026) 2026-11-20.

Corpus: 4,720,359 notices (2,120,847 calls), 2012-01-02 to 2026-11-20; plus lab/corpus_extra/w4-precursors-ptes-base-anuncios.jsonl (230281 tenders). Thresholds: lab/bench.py, top of file.
