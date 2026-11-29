# PROVEN: Brazil: PCA 2025 line -> tender, construction

**Idea.** Brazilian law (Lei 14.133/2021 art. 12 VII) makes public bodies publish next year's purchase plan line by line on PNCP; each line names the object, the value and the wanted date before the tender exists.
**Rule.** If a buying unit's annual plan (PCA) lists a future purchase worth more than the direct-purchase limit (BRL 62,725.59), expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 365 days of the day the line was published.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** PNCP, Plano de Contratacoes Anual 2025 (item API)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 3445 in the file, 2840 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 11%: 321 of 2840 (95% interval 10% to 13%) |
| Baseline 1: same organisations, random days away from the signal's own window | 7.0% (organisation level; after the signal: 11%; n=2266) |
| Baseline 2: matched organisations without the signal | 0.8% (305 control organisations) |
| Same organisations, same length of time just before the signal | 11% |
| Lift over random days | 1.63 (95% interval 1.35 to 1.97) |
| Lift over matched organisations | 13.92 (95% interval 9.15 to 21.16) |
| Lead time (signal to tender) | median 97.0 days; middle half 39.0 to 188.0; 82% at least 30 days ahead (n=321) |
| Real tenders in scope | 16502; caught 370 (2.2%); missed 16132 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: smallest plan-line value we act on, in EUR at 0.16 EUR per BRL (balanced = BRL 62,725.59, the legal limit for buying without a tender)
Fewer false alarms: raise the minimum value: keep only large signals. Fewer misses: lower the minimum value: let smaller signals through.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 160000 | 1673 | 14% (229) | 1.6% (266 of 16502) | 1.62 |
| balanced | 10036 | 2840 | 11% (321) | 2.2% (370 of 16502) | 1.63 |
| wide | 0 | 3370 | 10% (345) | 2.4% (387 of 16502) | 1.65 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 2840 scoreable signals (need 30)
- PASS **hit rate**: 11%, 95% interval 10% to 13% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 1.63 (95% interval 1.35 to 1.97) over a baseline of 7.0%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 13.92 (95% interval 9.15 to 21.16) over a baseline of 0.8%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 97.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-01-20: before 8.2% (163 of 1988), after 19% (158 of 852)

## Leakage
- Signals with any linked tender: 355. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 7 (2.2%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-01-20: before 8.2% (163 of 1988), after 19% (158 of 852). Holds.

## Organisations
- 392 organisations in the signals, 388 found as buyers in the corpus (386 exact name, 0 by name inside name, 2 by key words, 0 by national id); 4 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-05-02: UASG 393031 SUP. REG. DO DNIT NO ESTADO DE MINAS GERAIS, Serviços de conservação rodoviária na BR-259, km 85,0 ao km 171,9 e BR-381/MG, km 145,7 ao km 148,0 | SERVIÇOS DE ENGENHARIA (393031-28/2025). [source](https://pncp.gov.br/app/pca/04892707000100/2025#393031-28/2025)  
  **Predicted** If a buying unit's annual plan (PCA) lists a future purchase worth more than the direct-purchase limit (BRL 62,725.59), expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 365 days of the day the line was published. Window closes 2025-05-02.  
  **Happened** 2024-05-23, 21 days later: UASG 393031 SUP. REG. DO DNIT NO ESTADO DE MINAS GERAIS, Contratação de empresa especializada para execução dos serviços necessários de manutenção rodoviária (conservação/recuperação) na rodovia BR-267/MG, segmento do Entr. MG-457 (Bom Jardim de Minas) ao Entr. BR-354(B), sob jurisdição da Superintendência. [pncp:04892707000100-1-000385/2024](https://pncp.gov.br/app/editais/04892707000100/2024/385)
- **Saw** 2025-01-17: UASG 393022 SUP. REG. DO DNIT NO ESTADO DO PIAUI, Duplicação/Implantação de Interseções de vias laterais BR 316/PI 33,54 - 55,60 | SERVIÇOS DE ENGENHARIA (393022-55/2025). [source](https://pncp.gov.br/app/pca/04892707000100/2025#393022-55/2025)  
  **Predicted** If a buying unit's annual plan (PCA) lists a future purchase worth more than the direct-purchase limit (BRL 62,725.59), expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 365 days of the day the line was published. Window closes 2026-01-17.  
  **Happened** 2025-02-25, 39 days later: UASG 393022 SUP. REG. DO DNIT NO ESTADO DO PIAUI, Execução dos Serviços de Engenharia para as obras de Duplicação, com Implantação de Interseções, de Vias Laterais e de Obras de Artes especiais, incluindo a restauração da pista existente da Rodovia BR-316/PI, no subtrecho Demerval Lobão (Km 33,54) -. [pncp:04892707000100-1-000132/2025](https://pncp.gov.br/app/editais/04892707000100/2025/132)
- **Saw** 2025-01-27: UASG 393003 DEPARTAMENTO NACIONAL INFRAEST.DE TRANSPORTES, Elaboração dos Proj. para a reconstrução da BR-319/AM, entre o km 218,2 e o km 250,0. | SERVIÇOS DE ENGENHARIA (393003-275/2025). [source](https://pncp.gov.br/app/pca/04892707000100/2025#393003-275/2025)  
  **Predicted** If a buying unit's annual plan (PCA) lists a future purchase worth more than the direct-purchase limit (BRL 62,725.59), expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 365 days of the day the line was published. Window closes 2026-01-27.  
  **Happened** 2025-11-13, 290 days later: UASG 393003 DEPARTAMENTO NACIONAL INFRAEST.DE TRANSPORTES, Contratação de empresa especializada para Elaboração dos Estudos, Projetos Básicos e Executivos de demolição e reconstrução dos dolfins de proteção dos pilares do vão navegável da Ponte Hélio Serejo na BR 267/MS/SP sobre o rio Paraná e construção dos. [pncp:04892707000100-1-000488/2025](https://pncp.gov.br/app/editais/04892707000100/2025/488)
- **Saw** 2025-05-27: UASG 153031 MEC-UNIVERSIDADE FEDERAL DE SAO PAULO/SP, Campus Guarulhos - Contratação Integrada Projeto e Execução do Telhado | SERVIÇOS DE ENGENHARIA (153031-472/2025). [source](https://pncp.gov.br/app/pca/60453032000174/2025#153031-472/2025)  
  **Predicted** If a buying unit's annual plan (PCA) lists a future purchase worth more than the direct-purchase limit (BRL 62,725.59), expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 365 days of the day the line was published. Window closes 2026-05-27.  
  **Happened** 2025-09-01, 97 days later: UASG 153031 MEC-UNIVERSIDADE FEDERAL DE SAO PAULO/SP, Contratação integrada de empresa para elaboração de projeto básico e executivo de engenharia; e execução do telhado do prédio acadêmico da Universidade Federal de São Paulo (Unifesp) campus Guarulhos.. [pncp:60453032000174-1-000164/2025](https://pncp.gov.br/app/editais/60453032000174/2025/164)
- **Saw** 2025-06-26: UASG 393003 DEPARTAMENTO NACIONAL INFRAEST.DE TRANSPORTES, Projetos Básicos e Executivos de Engenharia da BR-104/PB entre Cuité e a Div. PB/PE | SERVIÇOS DE ENGENHARIA (393003-447/2025). [source](https://pncp.gov.br/app/pca/04892707000100/2025#393003-447/2025)  
  **Predicted** If a buying unit's annual plan (PCA) lists a future purchase worth more than the direct-purchase limit (BRL 62,725.59), expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 365 days of the day the line was published. Window closes 2026-06-26.  
  **Happened** 2025-12-31, 188 days later: UASG 393003 DEPARTAMENTO NACIONAL INFRAEST.DE TRANSPORTES, Contratação de empresa especializada para a Elaboração dos Estudos e dos Projetos Básicos e Executivos de Engenharia, na metodologia BIM (Building Information Modeling), visando a execução das obras de Implantação, Duplicação, Adequação de Capacidade. [pncp:04892707000100-1-000521/2025](https://pncp.gov.br/app/editais/04892707000100/2025/521)

Signals with no tender (false alarms): 2024-03-08 UASG 393012 SUP. REG. DO DNIT NO EST.DO RIO GRANDE DO SUL (393012-1/2025); 2024-05-14 UASG 200390 SUPERINTENDENCIA REG.DEP.POLICIA FEDERAL - PI (200390-9/2025); 2024-11-18 UASG 393023 SUP. REG. DO DNIT NO ESTADO DO TOCANTINS (393023-56/2025).
Tenders with no signal (misses): [pncp:00394429000100-1-003185/2026](https://pncp.gov.br/app/editais/00394429000100/2026/3185) 2026-11-27; [pncp:00394429000100-1-003186/2026](https://pncp.gov.br/app/editais/00394429000100/2026/3186) 2026-11-27; [pncp:00394429000100-1-003187/2026](https://pncp.gov.br/app/editais/00394429000100/2026/3187) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2024-01-02 to 2026-11-27; plus lab/corpus_extra/w4pw-br-compras-2025.jsonl (161052 tenders). Thresholds: lab/bench.py, top of file.
