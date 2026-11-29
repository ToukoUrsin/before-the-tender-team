# PROVEN: Brazil: PCA 2025 line added inside the plan year -> tender, construction

**Idea.** Brazilian law (Lei 14.133/2021 art. 12 VII) makes public bodies publish next year's purchase plan line by line on PNCP; each line names the object, the value and the wanted date before the tender exists.
**Rule.** If a buying unit adds a future purchase for works or engineering services worth more than BRL 62,725.59 (the 2025 limit for buying without a tender) to its annual plan (PCA) after the plan year has begun, expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 180 days of the day the line was published.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** PNCP, Plano de Contratacoes Anual 2025 (item API)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 922 in the file, 919 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 16%: 144 of 919 (95% interval 13% to 18%) |
| Baseline 1: same organisations, random days away from the signal's own window | 5.6% (organisation level; after the signal: 16%; n=919) |
| Baseline 2: matched organisations without the signal | 0.7% (302 control organisations) |
| Same organisations, same length of time just before the signal | 7.9% |
| Lift over random days | 2.76 (95% interval 2.04 to 3.74) |
| Lift over matched organisations | 21.57 (95% interval 9.99 to 46.54) |
| Lead time (signal to tender) | median 43.0 days; middle half 23.0 to 91.2; 64% at least 30 days ahead (n=144) |
| Real tenders in scope | 6836; caught 163 (2.4%); missed 6673 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender after the plan line
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 919 | 12% (107) | 1.7% (117 of 6836) | 3.29 |
| balanced | 180 | 919 | 16% (144) | 2.4% (163 of 6836) | 2.76 |
| wide | 365 | 878 | 19% (167) | 3.1% (214 of 6836) | 1.96 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 919 scoreable signals (need 30)
- PASS **hit rate**: 16%, 95% interval 13% to 18% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.76 (95% interval 2.04 to 3.74) over a baseline of 5.6%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 21.57 (95% interval 9.99 to 46.54) over a baseline of 0.7%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 43.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-06-24: before 12% (79 of 645), after 24% (65 of 274)

## Leakage
- Signals with any linked tender: 185. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 6 (4.2%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-06-24: before 12% (79 of 645), after 24% (65 of 274). Holds.

## Organisations
- 223 organisations in the signals, 221 found as buyers in the corpus (221 exact name, 0 by name inside name, 0 by key words, 0 by national id); 2 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-01-10: UASG 158125 INST.FED.DE EDUC., CIENC. E TEC. CATARINENSE, Contratação de empresa especializada para execução de remanescente de obra de construção do CIE | SERVIÇOS GERAIS DE CONSTRUÇÃO PARA OBRAS DE ENGENHARIA CIVIL (158125-322/2025). [source](https://pncp.gov.br/app/pca/10635424000186/2025#158125-322/2025)  
  **Predicted** If a buying unit adds a future purchase for works or engineering services worth more than BRL 62,725.59 (the 2025 limit for buying without a tender) to its annual plan (PCA) after the plan year has begun, expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 180 days of the day the line was published. Window closes 2025-07-09.  
  **Happened** 2025-04-11, 91 days later: UASG 158125 INST.FED.DE EDUC., CIENC. E TEC. CATARINENSE, Contratação de empresa especializada para execução de remanescente de obra de construção do CIE – Centro de Iniciação ao Esporte do Instituto Federal Catarinense – Campus Camboriú. [pncp:10635424000186-1-000074/2025](https://pncp.gov.br/app/editais/10635424000186/2025/74)
- **Saw** 2025-04-22: UASG 393031 SUP. REG. DO DNIT NO ESTADO DE MINAS GERAIS, Implantação, Pavimentação, incluindo Melhoramentos e Adequação da Capacidade de segmento rodoviário | SERVIÇOS DE ENGENHARIA (393031-341/2025). [source](https://pncp.gov.br/app/pca/04892707000100/2025#393031-341/2025)  
  **Predicted** If a buying unit adds a future purchase for works or engineering services worth more than BRL 62,725.59 (the 2025 limit for buying without a tender) to its annual plan (PCA) after the plan year has begun, expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 180 days of the day the line was published. Window closes 2025-10-19.  
  **Happened** 2025-05-15, 23 days later: UASG 393031 SUP. REG. DO DNIT NO ESTADO DE MINAS GERAIS, Contratação de empresa especializada para atualização e complementação do projeto básico e executivo de engenharia para implantação, pavimentação, incluindo melhoramentos e adequação da capacidade de segmento rodoviário, na rodovia BR-367/MG.. [pncp:04892707000100-1-000372/2025](https://pncp.gov.br/app/editais/04892707000100/2025/372)
- **Saw** 2025-05-28: UASG 120073 MAER - BASE AEREA DE FLORIANOPOLIS - SC, Construção de pista de corrida | SERVIÇOS GERAIS DE CONSTRUÇÃO PARA OBRAS DE ENGENHARIA CIVIL (120073-99/2025). [source](https://pncp.gov.br/app/pca/00394429000100/2025#120073-99/2025)  
  **Predicted** If a buying unit adds a future purchase for works or engineering services worth more than BRL 62,725.59 (the 2025 limit for buying without a tender) to its annual plan (PCA) after the plan year has begun, expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 180 days of the day the line was published. Window closes 2025-11-24.  
  **Happened** 2025-10-02, 127 days later: UASG 120073 MAER - BASE AEREA DE FLORIANOPOLIS - SC, Contratação de empresa especializada para construção de pista de corrida na Base Aérea de Florianópolis (BAFL), conforme condições, quantidades e exigências estabelecidas neste edital e seus anexos.. [pncp:00394429000100-1-002816/2025](https://pncp.gov.br/app/editais/00394429000100/2025/2816)
- **Saw** 2025-08-20: UASG 120060 ACADEMIA DA FORCA AEREA, CONTRATAÇÃO DE SERVIÇO PARA A MANUTENÇÃO DA SALA DO CADETE DE DIA DA ACADEMIA DA FORÇA AÉREA | TIPOS ESPECIAIS DE SERVIÇOS DE CONSTRUÇÃO (120060-255/2025). [source](https://pncp.gov.br/app/pca/00394429000100/2025#120060-255/2025)  
  **Predicted** If a buying unit adds a future purchase for works or engineering services worth more than BRL 62,725.59 (the 2025 limit for buying without a tender) to its annual plan (PCA) after the plan year has begun, expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 180 days of the day the line was published. Window closes 2026-02-16.  
  **Happened** 2025-10-02, 43 days later: UASG 120060 ACADEMIA DA FORCA AEREA, Contratação serviços de engenharia para Manutenção da Sala do Cadete de Dia da Academia da Força Aérea. [pncp:00394429000100-1-002827/2025](https://pncp.gov.br/app/editais/00394429000100/2025/2827)
- **Saw** 2025-10-13: UASG 393003 DEPARTAMENTO NACIONAL INFRAEST.DE TRANSPORTES, manutenção de 53 Obras de Arte Especiais nas rodovias BR-020/BA, BR-135/BA, BR-242/BA e BR-349/BA | SERVIÇOS GERAIS DE CONSTRUÇÃO PARA OBRAS DE ENGENHARIA CIVIL (393003-543/2025). [source](https://pncp.gov.br/app/pca/04892707000100/2025#393003-543/2025)  
  **Predicted** If a buying unit adds a future purchase for works or engineering services worth more than BRL 62,725.59 (the 2025 limit for buying without a tender) to its annual plan (PCA) after the plan year has begun, expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 180 days of the day the line was published. Window closes 2026-04-11.  
  **Happened** 2025-10-22, 9 days later: UASG 393003 DEPARTAMENTO NACIONAL INFRAEST.DE TRANSPORTES, Contratação de empresa para elaboração dos estudos, projetos básico e executivo de engenharia, execução das obras de reabilitação de 01 (uma) obra de arte especial (Ponte Sobre Rio Santo Antônio), localizada na rodovia BR-242/BA.. [pncp:04892707000100-1-000472/2025](https://pncp.gov.br/app/editais/04892707000100/2025/472)

Signals with no tender (false alarms): 2025-01-03 UASG 393014 SUPERINT. REG. DO DNIT NO EST. DE RONDONIA (393014-6/2025); 2025-04-15 UASG 170133 SUP.REGIONAL RECEITA FEDERAL DA 8A.RF/SP (170133-117/2025); 2025-05-23 UASG 130063 SUPERINT.FEDERAL DE AGRIC.PECUARIA E ABASTEC. (130063-12/2025).
Tenders with no signal (misses): [pncp:00394429000100-1-003186/2026](https://pncp.gov.br/app/editais/00394429000100/2026/3186) 2026-11-27; [pncp:00394429000100-1-003187/2026](https://pncp.gov.br/app/editais/00394429000100/2026/3187) 2026-11-27; [pncp:00394429000100-1-003188/2026](https://pncp.gov.br/app/editais/00394429000100/2026/3188) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2024-01-02 to 2026-11-27; plus lab/corpus_extra/w4pw-br-compras-2025.jsonl (161052 tenders). Thresholds: lab/bench.py, top of file.
