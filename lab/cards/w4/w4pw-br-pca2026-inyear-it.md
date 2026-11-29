# DEAD: Brazil: PCA 2026 line added inside the plan year -> tender, it

**Idea.** Brazilian law (Lei 14.133/2021 art. 12 VII) makes public bodies publish next year's purchase plan line by line on PNCP; each line names the object, the value and the wanted date before the tender exists.
**Rule.** If a buying unit adds a future purchase for IT worth more than BRL 62,725.59 (the 2025 limit for buying without a tender) to its annual plan (PCA) after the plan year has begun, expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 180 days of the day the line was published.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** PNCP, Plano de Contratacoes Anual 2026 (item API)

**Verdict: DEAD.** almost never followed by a tender: 3.3% of 2262, interval tops out at 4.1%

| | |
|---|---|
| Signals | 2832 in the file, 2262 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 3.3%: 75 of 2262 (95% interval 2.6% to 4.1%) |
| Baseline 1: same organisations, random days away from the signal's own window | 1.9% (organisation level; after the signal: 3.3%; n=2262) |
| Baseline 2: matched organisations without the signal | 0.3% (421 control organisations) |
| Same organisations, same length of time just before the signal | 2.0% |
| Lift over random days | 1.76 (95% interval 1.21 to 2.54) |
| Lift over matched organisations | 9.32 (95% interval 4.53 to 19.19) |
| Lead time (signal to tender) | median 77.0 days; middle half 31.5 to 109.0; 77% at least 30 days ahead (n=75) |
| Real tenders in scope | 15200; caught 113 (0.7%); missed 15087 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender after the plan line
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 2456 | 2.5% (61) | 0.5% (73 of 15200) | 2.23 |
| balanced | 180 | 2262 | 3.3% (75) | 0.7% (113 of 15200) | 1.76 |
| wide | 270 | 29 | 0% (0) | 0.8% (118 of 15200) | 1.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 2262 scoreable signals (need 30)
- FAIL **hit rate**: 3.3%, 95% interval 2.6% to 4.1% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 1.76 (95% interval 1.21 to 2.54) over a baseline of 1.9%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 9.32 (95% interval 4.53 to 19.19) over a baseline of 0.3%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 77.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-05-19: before 3.2% (55 of 1710), after 3.6% (20 of 552)

## Leakage
- Signals with any linked tender: 111. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 4 (5.3%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-05-19: before 3.2% (55 of 1710), after 3.6% (20 of 552). Holds.

## Organisations
- 595 organisations in the signals, 554 found as buyers in the corpus (538 exact name, 0 by name inside name, 16 by key words, 0 by national id); 41 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2026-05-02: UASG 254488 CASA DE OSWALDO CRUZ, SERVIÇOS DE LICENCIAMENTO DE USO SOFTWARE - TIC | SERVIÇOS DE  LICENCIAMENTO E  CONTRATOS DE TRANSFERÊNCIA DE TECNOLOGIA, SERVIÇOS DE MANUTENÇÃO E SUS (254488-48/2026). [source](https://pncp.gov.br/app/pca/33781055000135/2026#254488-48/2026)  
  **Predicted** If a buying unit adds a future purchase for IT worth more than BRL 62,725.59 (the 2025 limit for buying without a tender) to its annual plan (PCA) after the plan year has begun, expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 180 days of the day the line was published. Window closes 2026-10-29.  
  **Happened** 2026-06-02, 31 days later: UASG 254488 CASA DE OSWALDO CRUZ, Contratação de Renovação de Licenças de Software, em uso na Casa de Oswaldo Cruz, conforme condições, quantidades e exigências estabelecidas neste Edital e seus anexos.. [pncp:33781055000135-1-000777/2026](https://pncp.gov.br/app/editais/33781055000135/2026/777)
- **Saw** 2026-05-06: UASG 180153 ESP-DIRETORIA DE EDUCACAO E CULTURA(DEC), Contratação de Serviços de Administração e Suporte para Ambiente Virtual de Ensino e Aprendizagem. | SERVIÇOS  DE DESENVOLVIMENTO E MANUTENÇÃO DE SOFTWARE (180153-56/2026). [source](https://pncp.gov.br/app/pca/46377800000127/2026#180153-56/2026)  
  **Predicted** If a buying unit adds a future purchase for IT worth more than BRL 62,725.59 (the 2025 limit for buying without a tender) to its annual plan (PCA) after the plan year has begun, expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 180 days of the day the line was published. Window closes 2026-11-02.  
  **Happened** 2026-07-22, 77 days later: UASG 180153 ESP-DIRETORIA DE EDUCACAO E CULTURA(DEC), Contratação de serviços contínuos de manutenção e estabilidade relacionados ao Ambiente Virtual De Ensino e Aprendizagem (AVEA) Moodle da PMESP.. [pncp:46377800000127-1-003073/2026](https://pncp.gov.br/app/editais/46377800000127/2026/3073)
- **Saw** 2026-05-15: UASG 380173 ESP-C.D.P I DE OSASCO, EDERSON VIEIRA DE JESU, Aquisição de materiais de escritório e informática - 1 | PEÇAS E ACESSÓRIOS PARA COMPUTADORES, ARTIGOS PARA ESCRITÓRIO (380173-16/2026). [source](https://pncp.gov.br/app/pca/96291141000180/2026#380173-16/2026)  
  **Predicted** If a buying unit adds a future purchase for IT worth more than BRL 62,725.59 (the 2025 limit for buying without a tender) to its annual plan (PCA) after the plan year has begun, expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 180 days of the day the line was published. Window closes 2026-11-11.  
  **Happened** 2026-09-01, 109 days later: UASG 380173 ESP-C.D.P I DE OSASCO, EDERSON VIEIRA DE JESU, Aquisição de materiais de escritório e informática. [pncp:96291141000180-1-005426/2026](https://pncp.gov.br/app/editais/96291141000180/2026/5426)
- **Saw** 2026-05-19: UASG 254488 CASA DE OSWALDO CRUZ, LICENCIAMENTO DE SOFTWARE | SERVIÇOS DE  LICENCIAMENTO E  CONTRATOS DE TRANSFERÊNCIA DE TECNOLOGIA, SERVIÇOS DE MANUTENÇÃO E SUS (254488-97/2026). [source](https://pncp.gov.br/app/pca/33781055000135/2026#254488-97/2026)  
  **Predicted** If a buying unit adds a future purchase for IT worth more than BRL 62,725.59 (the 2025 limit for buying without a tender) to its annual plan (PCA) after the plan year has begun, expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 180 days of the day the line was published. Window closes 2026-11-15.  
  **Happened** 2026-06-02, 14 days later: UASG 254488 CASA DE OSWALDO CRUZ, Contratação de Renovação de Licenças de Software, em uso na Casa de Oswaldo Cruz, conforme condições, quantidades e exigências estabelecidas neste Edital e seus anexos.. [pncp:33781055000135-1-000777/2026](https://pncp.gov.br/app/editais/33781055000135/2026/777)
- **Saw** 2026-05-21: UASG 120016 GRUPAMENTO DE APOIO DE SÃO JOSÉ DOS CAMPOS, Aquisição de Bens de Tecnologia da Informação | EQUIPAMENTOS DE REDE DE TIC - LOCAL E REMOTA, COMPUTADORES (120016-772/2026). [source](https://pncp.gov.br/app/pca/00394429000100/2026#120016-772/2026)  
  **Predicted** If a buying unit adds a future purchase for IT worth more than BRL 62,725.59 (the 2025 limit for buying without a tender) to its annual plan (PCA) after the plan year has begun, expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 180 days of the day the line was published. Window closes 2026-11-17.  
  **Happened** 2026-10-06, 138 days later: UASG 120016 GRUPAMENTO DE APOIO DE SÃO JOSÉ DOS CAMPOS, Eventual Aquisição de equipamentos para processamento, armazenamento e gerenciamento de serviços críticos de Tecnologia da Informação destinados ao Instituto Tecnológico de Aeronáutica - Campus São José dos Campos (ITA-SJ) e ao Instituto Tecnológico . [pncp:00394429000100-1-002584/2026](https://pncp.gov.br/app/editais/00394429000100/2026/2584)

Signals with no tender (false alarms): 2026-01-02 UASG 200091 PROCURADORIA REG.DO TRABALHO 6A. REGIAO- PE (39104); 2026-05-06 UASG 090171 ESP-COMPLEXO HOSP. PE.BENTO, DE GUARULHOS (90171-11/2026); 2026-05-18 UASG 200327 DEPEN - DIR. DE INTELIGENCIA PENITENCIARIA (200327-5/2026).
Tenders with no signal (misses): [pncp:00394429000100-1-003185/2026](https://pncp.gov.br/app/editais/00394429000100/2026/3185) 2026-11-27; [pncp:00394429000100-1-003186/2026](https://pncp.gov.br/app/editais/00394429000100/2026/3186) 2026-11-27; [pncp:00394429000100-1-003187/2026](https://pncp.gov.br/app/editais/00394429000100/2026/3187) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2024-01-02 to 2026-11-27; plus lab/corpus_extra/w4pw-br-compras-2026.jsonl (228536 tenders). Thresholds: lab/bench.py, top of file.
