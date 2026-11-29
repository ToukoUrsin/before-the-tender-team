# PARTIAL: Brazil: PCA 2025 line -> tender, lab

**Idea.** Brazilian law (Lei 14.133/2021 art. 12 VII) makes public bodies publish next year's purchase plan line by line on PNCP; each line names the object, the value and the wanted date before the tender exists.
**Rule.** If a buying unit's annual plan (PCA) lists a future purchase worth more than the direct-purchase limit (BRL 62,725.59), expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 365 days of the day the line was published.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** PNCP, Plano de Contratacoes Anual 2025 (item API)

**Verdict: PARTIAL.** fails: hit rate (12%, 95% interval 9.4% to 16% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 1.37 (95% interval 0.88 to 2.14) over a baseline of 9.9%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 699 in the file, 354 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 12%: 44 of 354 (95% interval 9.4% to 16%) |
| Baseline 1: same organisations, random days away from the signal's own window | 9.9% (organisation level; after the signal: 14%; n=292) |
| Baseline 2: matched organisations without the signal | 0.6% (295 control organisations) |
| Same organisations, same length of time just before the signal | 3.6% |
| Lift over random days | 1.37 (95% interval 0.88 to 2.14) |
| Lift over matched organisations | 17.80 (95% interval 5.02 to 63.09) |
| Lead time (signal to tender) | median 122.0 days; middle half 67.0 to 179.0; 89% at least 30 days ahead (n=44) |
| Real tenders in scope | 10737; caught 47 (0.4%); missed 10690 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: smallest plan-line value we act on, in EUR at 0.16 EUR per BRL (balanced = BRL 62,725.59, the legal limit for buying without a tender)
Fewer false alarms: raise the minimum value: keep only large signals. Fewer misses: lower the minimum value: let smaller signals through.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 160000 | 94 | 9.6% (9) | 0.1% (14 of 10737) | 0.89 |
| balanced | 10036 | 354 | 12% (44) | 0.4% (47 of 10737) | 1.37 |
| wide | 0 | 674 | 8.8% (59) | 0.6% (62 of 10737) | 1.33 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 354 scoreable signals (need 30)
- FAIL **hit rate**: 12%, 95% interval 9.4% to 16% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.37 (95% interval 0.88 to 2.14) over a baseline of 9.9%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 17.80 (95% interval 5.02 to 63.09) over a baseline of 0.6%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 122.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-02-03: before 12% (30 of 248), after 13% (14 of 106)

## Leakage
- Signals with any linked tender: 60. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-02-03: before 12% (30 of 248), after 13% (14 of 106). Holds.

## Organisations
- 150 organisations in the signals, 149 found as buyers in the corpus (149 exact name, 0 by name inside name, 0 by key words, 0 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-04-30: UASG 120023 BASE AEREA DE SALVADOR, Aquisição de kits laboratoriais | SUBSTÂNCIAS PARA DIAGNÓSTICO "IN VITRO",  REAGENTES,  CONJUNTOS E JOGOS PARA TESTE (120023-9/2025). [source](https://pncp.gov.br/app/pca/00394429000100/2025#120023-9/2025)  
  **Predicted** If a buying unit's annual plan (PCA) lists a future purchase worth more than the direct-purchase limit (BRL 62,725.59), expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 365 days of the day the line was published. Window closes 2025-04-30.  
  **Happened** 2024-08-27, 119 days later: UASG 120023 BASE AEREA DE SALVADOR, Aquisição de reagentes kits laboratoriais com fornecimento de insumos e equipamentos que serão cedidos em regime de COMODATO (manutenção e assistência técnica) com integração do SOFTWARE LABORATORIAL junto ao sistema de gestão do GSAU-SV (Complab) pa. [pncp:00394429000100-1-001830/2024](https://pncp.gov.br/app/editais/00394429000100/2024/1830)
- **Saw** 2024-05-03: UASG 130017 LABORATORIO NACIONAL AGROPECUARIO NO PARA, Aquisição de material biológico para o LFDA-PA (MIC e DIA) | SUBSTÂNCIAS PARA DIAGNÓSTICO "IN VITRO",  REAGENTES,  CONJUNTOS E JOGOS PARA TESTE (130017-11/2025). [source](https://pncp.gov.br/app/pca/00396895000125/2025#130017-11/2025)  
  **Predicted** If a buying unit's annual plan (PCA) lists a future purchase worth more than the direct-purchase limit (BRL 62,725.59), expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 365 days of the day the line was published. Window closes 2025-05-03.  
  **Happened** 2024-10-29, 179 days later: UASG 130017 LABORATORIO NACIONAL AGROPECUARIO NO PARA, Aquisição de material biológico em atendimento à Unidade de Diagnóstico e Identificação Genética Animal do Serviço Técnico Laboratorial do LFDA-PA.. [pncp:00396895000125-1-000676/2024](https://pncp.gov.br/app/editais/00396895000125/2024/676)
- **Saw** 2024-05-09: UASG 113202 COMISSAO NACIONAL DE ENERGIA NUCLEAR, Aquisição de produtos químicos importados | SUBSTÂNCIAS PARA DIAGNÓSTICO "IN VITRO",  REAGENTES,  CONJUNTOS E JOGOS PARA TESTE, PRODUTOS QUÍMICO (113202-83/2025). [source](https://pncp.gov.br/app/pca/00402552000126/2025#113202-83/2025)  
  **Predicted** If a buying unit's annual plan (PCA) lists a future purchase worth more than the direct-purchase limit (BRL 62,725.59), expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 365 days of the day the line was published. Window closes 2025-05-09.  
  **Happened** 2024-06-24, 46 days later: UASG 113202 COMISSAO NACIONAL DE ENERGIA NUCLEAR, Aquisição de produtos químicos importados para o Centro de Radiofarmácia do IPEN/CNEN-SP.. [pncp:00402552000126-1-000330/2024](https://pncp.gov.br/app/editais/00402552000126/2024/330)
- **Saw** 2024-05-15: UASG 153031 MEC-UNIVERSIDADE FEDERAL DE SAO PAULO/SP, CSP - Aquisição de Material de Laboratório- Laboratórios Didáticos | EQUIPAMENTOS E ARTIGOS DE LABORATÓRIO (153031-380/2025). [source](https://pncp.gov.br/app/pca/60453032000174/2025#153031-380/2025)  
  **Predicted** If a buying unit's annual plan (PCA) lists a future purchase worth more than the direct-purchase limit (BRL 62,725.59), expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 365 days of the day the line was published. Window closes 2025-05-15.  
  **Happened** 2024-06-04, 20 days later: UASG 153031 MEC-UNIVERSIDADE FEDERAL DE SAO PAULO/SP, Registro de Preços para contratação de empresa especializada na prestação de serviços de montador de equipamentos eletrônicos (computadores e equipamentos auxiliares), atuando na organização de ambientes de salas de aula, laboratórios didáticos, even. [pncp:60453032000174-1-000082/2024](https://pncp.gov.br/app/editais/60453032000174/2024/82)
- **Saw** 2024-12-23: UASG 154049 FUNDACAO UNIVERSIDADE FEDERAL DE SAO CARLOS, Aquisição de materiais permanentes para diversos departamentos e unidades da UFSCar | EQUIPAMENTOS E ARTIGOS DE LABORATÓRIO (154049-23/2025). [source](https://pncp.gov.br/app/pca/45358058000140/2025#154049-23/2025)  
  **Predicted** If a buying unit's annual plan (PCA) lists a future purchase worth more than the direct-purchase limit (BRL 62,725.59), expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 365 days of the day the line was published. Window closes 2025-12-23.  
  **Happened** 2025-07-07, 196 days later: UASG 154049 FUNDACAO UNIVERSIDADE FEDERAL DE SAO CARLOS, Execução com fornecimento de serviços, materiais e equipamentos para a Construção do Departamento de Artes e Comunicação - DAC, localizado no campus São Carlos da Universidade federal de São Carlos – UFSCar.. [pncp:45358058000140-1-000084/2025](https://pncp.gov.br/app/editais/45358058000140/2025/84)

Signals with no tender (false alarms): 2024-03-18 UASG 120630 GRUPAMENTO DE APOIO DE MANAUS (120630-102/2025); 2024-05-14 UASG 120025 MAER-EPCAR-ESCOLA PREPARAT.CADETES DO AR/MG (120025-35/2025); 2024-12-17 UASG 791191 POLICLINICA NAVAL DE SAO PEDRO D`ALDEIA (791191-10/2025).
Tenders with no signal (misses): [pncp:00394429000100-1-003186/2026](https://pncp.gov.br/app/editais/00394429000100/2026/3186) 2026-11-27; [pncp:00394429000100-1-003187/2026](https://pncp.gov.br/app/editais/00394429000100/2026/3187) 2026-11-27; [pncp:00394429000100-1-003188/2026](https://pncp.gov.br/app/editais/00394429000100/2026/3188) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2024-01-02 to 2026-11-27; plus lab/corpus_extra/w4pw-br-compras-2025.jsonl (161052 tenders). Thresholds: lab/bench.py, top of file.
