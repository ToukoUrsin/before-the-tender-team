# PARTIAL: Brazil: PCA 2026 line added inside the plan year -> tender, other

**Idea.** Brazilian law (Lei 14.133/2021 art. 12 VII) makes public bodies publish next year's purchase plan line by line on PNCP; each line names the object, the value and the wanted date before the tender exists.
**Rule.** If a buying unit adds a future purchase of any other kind worth more than BRL 62,725.59 (the 2025 limit for buying without a tender) to its annual plan (PCA) after the plan year has begun, expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 180 days of the day the line was published.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** PNCP, Plano de Contratacoes Anual 2026 (item API)

**Verdict: PARTIAL.** fails: hit rate (7.1%, 95% interval 6.7% to 7.5% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 1.46 (95% interval 1.34 to 1.59) over a baseline of 4.9%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 25601 in the file, 17495 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 7.1%: 1238 of 17495 (95% interval 6.7% to 7.5%) |
| Baseline 1: same organisations, random days away from the signal's own window | 4.9% (organisation level; after the signal: 7.1%; n=16859) |
| Baseline 2: matched organisations without the signal | 0.6% (311 control organisations) |
| Same organisations, same length of time just before the signal | 5.8% |
| Lift over random days | 1.46 (95% interval 1.34 to 1.59) |
| Lift over matched organisations | 11.63 (95% interval 9.55 to 14.16) |
| Lead time (signal to tender) | median 81.0 days; middle half 35.0 to 124.0; 78% at least 30 days ahead (n=1238) |
| Real tenders in scope | 20833; caught 1804 (8.7%); missed 19029 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender after the plan line
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 19481 | 4.8% (942) | 5.4% (1118 of 20833) | 1.78 |
| balanced | 180 | 17495 | 7.1% (1238) | 8.7% (1804 of 20833) | 1.46 |
| wide | 270 | 391 | 2.3% (9) | 9.4% (1967 of 20833) | 0.71 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 17495 scoreable signals (need 30)
- FAIL **hit rate**: 7.1%, 95% interval 6.7% to 7.5% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.46 (95% interval 1.34 to 1.59) over a baseline of 4.9%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 11.63 (95% interval 9.55 to 14.16) over a baseline of 0.6%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 81.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-05-15: before 7.2% (890 of 12343), after 6.8% (348 of 5152)

## Leakage
- Signals with any linked tender: 1871. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 70 (5.7%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-05-15: before 7.2% (890 of 12343), after 6.8% (348 of 5152). Holds.

## Organisations
- 1128 organisations in the signals, 1020 found as buyers in the corpus (975 exact name, 0 by name inside name, 45 by key words, 0 by national id); 108 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2026-05-03: UASG 170116 SUP.REGIONAL RECEITA FEDERAL 7A.RF/RJ, Manutenção preventiva e corretiva das embarcações da 7ªRF. | SERVIÇOS DE MANUTENÇÃO E REPARO DE PRODUTOS FABRICADOS DE METAL,MAQUINARIA E EQUIPAMENTOS (170116-16/2026). [source](https://pncp.gov.br/app/pca/00394460000141/2026#170116-16/2026)  
  **Predicted** If a buying unit adds a future purchase of any other kind worth more than BRL 62,725.59 (the 2025 limit for buying without a tender) to its annual plan (PCA) after the plan year has begun, expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 180 days of the day the line was published. Window closes 2026-10-30.  
  **Happened** 2026-09-04, 124 days later: UASG 170116 SUP.REGIONAL RECEITA FEDERAL 7A.RF/RJ, serviços de engenharia contínuos de manutenção preventiva e corretiva, com fornecimento de peças, materiais e equipamentos necessários, apoio técnico operacional, inclusive serviços de controle técnico e de conservação e limpeza das embarcações perte. [pncp:00394460000141-1-000617/2026](https://pncp.gov.br/app/editais/00394460000141/2026/617)
- **Saw** 2026-05-07: UASG 120016 GRUPAMENTO DE APOIO DE SÃO JOSÉ DOS CAMPOS, SSU - Serviço de Manutenção dos Equipamentos da SSU. | SERVIÇOS DE MANUTENÇÃO E REPARO DE PRODUTOS FABRICADOS DE METAL,MAQUINARIA E EQUIPAMENTOS (120016-535/2026). [source](https://pncp.gov.br/app/pca/00394429000100/2026#120016-535/2026)  
  **Predicted** If a buying unit adds a future purchase of any other kind worth more than BRL 62,725.59 (the 2025 limit for buying without a tender) to its annual plan (PCA) after the plan year has begun, expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 180 days of the day the line was published. Window closes 2026-11-03.  
  **Happened** 2026-05-19, 12 days later: UASG 120016 GRUPAMENTO DE APOIO DE SÃO JOSÉ DOS CAMPOS, Contratação de serviços de manutenção corretiva dos equipamento. [pncp:00394429000100-1-001042/2026](https://pncp.gov.br/app/editais/00394429000100/2026/1042)
- **Saw** 2026-05-09: UASG 380127 ESP-PENIT. JOSE PARADA NETO, AQUISIÇÃO DE MATERIAL DE CONSTRUÇÃO, HIDRÁULICA, ELÉTICA E PINTURA PARA MANUTENÇÃO E REFORMAS DAS IN | TINTAS, VERNIZES E PRODUTOS CORRELATOS (380127-24/2026). [source](https://pncp.gov.br/app/pca/96291141000180/2026#380127-24/2026)  
  **Predicted** If a buying unit adds a future purchase of any other kind worth more than BRL 62,725.59 (the 2025 limit for buying without a tender) to its annual plan (PCA) after the plan year has begun, expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 180 days of the day the line was published. Window closes 2026-11-05.  
  **Happened** 2026-10-09, 153 days later: UASG 380127 ESP-PENIT. JOSE PARADA NETO, AQUISIÇÃO DE MATERIAL DE CONSTRUÇÃO, HIDRÁULICA, ELÉTICA E PINTURA PARA MANUTENÇÃO E REFORMAS DAS INIDADES PRISIONAIS DO COMPLEXO PENAL I DE GUARULHOS. [pncp:96291141000180-1-006880/2026](https://pncp.gov.br/app/editais/96291141000180/2026/6880)
- **Saw** 2026-05-11: UASG 090159 ESP-HOSP. GERAL S.MATEUS, DR.MANOEL BIFULCO, CONTRATAÇÃO DE EMPRESAS PARA MANUTENÇÃO DE EQUIP | SERVIÇOS DE MANUTENÇÃO E REPARO DE PRODUTOS FABRICADOS DE METAL,MAQUINARIA E EQUIPAMENTOS (90159-59/2026). [source](https://pncp.gov.br/app/pca/46374500000194/2026#90159-59/2026)  
  **Predicted** If a buying unit adds a future purchase of any other kind worth more than BRL 62,725.59 (the 2025 limit for buying without a tender) to its annual plan (PCA) after the plan year has begun, expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 180 days of the day the line was published. Window closes 2026-11-07.  
  **Happened** 2026-07-31, 81 days later: UASG 090159 ESP-HOSP. GERAL S.MATEUS, DR.MANOEL BIFULCO, MANUTENÇÃO EM EQUIPAMENTOS MÉDICO HOSPITALARES (VENTILADORES PULMONARES, MESA CIRÚRGICA, APARELHO DE ANESTESIA, MONITOR MULTIPARÂMETROS, COM FORNECIMENTO DE TODOS OS MATERIAIS NECESSÁRIOS. [pncp:46374500000194-1-006173/2026](https://pncp.gov.br/app/editais/46374500000194/2026/6173)
- **Saw** 2026-05-13: UASG 380159 ESP-PENIT. JOAO BATISTA A. SAMPAIO, Aquisição de gêneros alimentícios estocáveis para esta Unidade e o CRM de Rio Claro para 2026 | FRUTAS, VERDURAS E LEGUMES (380159-43/2026). [source](https://pncp.gov.br/app/pca/96291141000180/2026#380159-43/2026)  
  **Predicted** If a buying unit adds a future purchase of any other kind worth more than BRL 62,725.59 (the 2025 limit for buying without a tender) to its annual plan (PCA) after the plan year has begun, expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 180 days of the day the line was published. Window closes 2026-11-09.  
  **Happened** 2026-06-17, 35 days later: UASG 380159 ESP-PENIT. JOAO BATISTA A. SAMPAIO, Aquisição de gêneros alimentícios estocáveis para o período de 01 de julho a 31 de agosto de 2026. [pncp:96291141000180-1-003868/2026](https://pncp.gov.br/app/editais/96291141000180/2026/3868)

Signals with no tender (false alarms): 2026-01-02 UASG 200036 PROCURADORIA REG.DO TRABALHO 3A. REGIAO - MG (35363); 2026-05-06 UASG 153165 UNIVERSIDADE FEDERAL RURAL DE PERNAMBUCO (153165-467/2026); 2026-05-13 UASG 254420 FUNDACAO OSWALDO CRUZ/RJ (254420-419/2026).
Tenders with no signal (misses): [pncp:00394429000100-1-003185/2026](https://pncp.gov.br/app/editais/00394429000100/2026/3185) 2026-11-27; [pncp:00394429000100-1-003186/2026](https://pncp.gov.br/app/editais/00394429000100/2026/3186) 2026-11-27; [pncp:00394429000100-1-003187/2026](https://pncp.gov.br/app/editais/00394429000100/2026/3187) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2024-01-02 to 2026-11-27; plus lab/corpus_extra/w4pw-br-compras-2026.jsonl (228536 tenders). Thresholds: lab/bench.py, top of file.
