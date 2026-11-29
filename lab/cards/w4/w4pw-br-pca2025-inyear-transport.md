# PARTIAL: Brazil: PCA 2025 line added inside the plan year -> tender, transport

**Idea.** Brazilian law (Lei 14.133/2021 art. 12 VII) makes public bodies publish next year's purchase plan line by line on PNCP; each line names the object, the value and the wanted date before the tender exists.
**Rule.** If a buying unit adds a future purchase for vehicles or transport worth more than BRL 62,725.59 (the 2025 limit for buying without a tender) to its annual plan (PCA) after the plan year has begun, expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 180 days of the day the line was published.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** PNCP, Plano de Contratacoes Anual 2025 (item API)

**Verdict: PARTIAL.** fails: hit rate (9.3%, 95% interval 5.9% to 14% (lower end must reach 10%))

| | |
|---|---|
| Signals | 206 in the file, 194 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 9.3%: 18 of 194 (95% interval 5.9% to 14%) |
| Baseline 1: same organisations, random days away from the signal's own window | 2.6% (organisation level; after the signal: 9.3%; n=194) |
| Baseline 2: matched organisations without the signal | 0.5% (268 control organisations) |
| Same organisations, same length of time just before the signal | 2.6% |
| Lift over random days | 3.34 (95% interval 1.32 to 8.46) |
| Lift over matched organisations | 12.33 (95% interval 2.36 to 64.35) |
| Lead time (signal to tender) | median 32.5 days; middle half 11.5 to 77.0; 56% at least 30 days ahead (n=18) |
| Real tenders in scope | 4626; caught 22 (0.5%); missed 4604 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender after the plan line
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 194 | 7.2% (14) | 0.4% (16 of 4626) | 4.22 |
| balanced | 180 | 194 | 9.3% (18) | 0.5% (22 of 4626) | 3.34 |
| wide | 365 | 181 | 13% (23) | 0.6% (29 of 4626) | 2.72 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 194 scoreable signals (need 30)
- FAIL **hit rate**: 9.3%, 95% interval 5.9% to 14% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 3.34 (95% interval 1.32 to 8.46) over a baseline of 2.6%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 12.33 (95% interval 2.36 to 64.35) over a baseline of 0.5%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 32.5 days (need 30)
- PASS **holds after the cut date**: cut 2025-08-29: before 7.3% (10 of 136), after 14% (8 of 58)

## Leakage
- Signals with any linked tender: 25. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 4 (22%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-08-29: before 7.3% (10 of 136), after 14% (8 of 58). Holds.

## Organisations
- 108 organisations in the signals, 104 found as buyers in the corpus (102 exact name, 0 by name inside name, 2 by key words, 0 by national id); 4 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-01-27: UASG 393018 SUP. REG. DO DNIT NO ESTADO DO ESPIRITO SANTO, Serviços de agenciamento de viagens | SERVIÇOS DE TRANSPORTE AÉREO DE PASSAGEIROS (393018-52/2025). [source](https://pncp.gov.br/app/pca/04892707000100/2025#393018-52/2025)  
  **Predicted** If a buying unit adds a future purchase for vehicles or transport worth more than BRL 62,725.59 (the 2025 limit for buying without a tender) to its annual plan (PCA) after the plan year has begun, expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 180 days of the day the line was published. Window closes 2025-07-26.  
  **Happened** 2025-04-11, 74 days later: UASG 393018 SUP. REG. DO DNIT NO ESTADO DO ESPIRITO SANTO, Contratação de serviços contínuos de agenciamento de viagens, compreendendo: cotação, reserva, emissão, marcação, remarcação, reembolso e cancelamento de bilhetes de passagens aéreas em vôos domésticos por um período de 24 meses, conforme condições e. [pncp:04892707000100-1-000265/2025](https://pncp.gov.br/app/editais/04892707000100/2025/265)
- **Saw** 2025-08-29: UASG 153164 UNIVERSIDADE FEDERAL DE STA.MARIA/RS, Contratação de empresa de transporte rodoviário de passageiros | SERVIÇOS DE TRANSPORTE RODOVIÁRIO (153164-549/2025). [source](https://pncp.gov.br/app/pca/95591764000105/2025#153164-549/2025)  
  **Predicted** If a buying unit adds a future purchase for vehicles or transport worth more than BRL 62,725.59 (the 2025 limit for buying without a tender) to its annual plan (PCA) after the plan year has begun, expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 180 days of the day the line was published. Window closes 2026-02-25.  
  **Happened** 2025-09-09, 11 days later: UASG 153164 UNIVERSIDADE FEDERAL DE STA.MARIA/RS, Registro de preços para prestação de serviços de transporte rodoviário de passageiros em vans, microônibus e ônibus para deslocamentos urbanos e viagens intermunicipais, interestaduais e internacionais dos servidores, alunos e colaboradores dos campi. [pncp:95591764000105-1-000397/2025](https://pncp.gov.br/app/editais/95591764000105/2025/397)
- **Saw** 2025-09-17: UASG 130005 COORD.-GERAL DE EXECUCAO ORç.E FIN./DA/MAPA, Locação de veículos de representação elétricos e contratação de veículos utilitários | SERVIÇOS DE TRANSPORTE RODOVIÁRIO (130005-212/2025). [source](https://pncp.gov.br/app/pca/00396895000125/2025#130005-212/2025)  
  **Predicted** If a buying unit adds a future purchase for vehicles or transport worth more than BRL 62,725.59 (the 2025 limit for buying without a tender) to its annual plan (PCA) after the plan year has begun, expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 180 days of the day the line was published. Window closes 2026-03-16.  
  **Happened** 2025-10-17, 30 days later: UASG 130005 COORD.-GERAL DE EXECUCAO ORç.E FIN./DA/MAPA, Contratação dos serviços de empresa especializada para locação de 06 (seis) veículos de representação e 01 (um) veículo utilitário, todos sem motorista, além de outros veículos comuns e utilitários em caráter eventual, com motorista, para o transport. [pncp:00396895000125-1-000497/2025](https://pncp.gov.br/app/editais/00396895000125/2025/497)
- **Saw** 2025-10-20: UASG 130007 SECRETARIA DE DEFESA AGROPECUARIA, Aquisição de véículo tipo pick-up para atendimento às emergências fitossanitárias | VEÍCULOS SOBRE RODAS (130007-3/2025). [source](https://pncp.gov.br/app/pca/00396895000125/2025#130007-3/2025)  
  **Predicted** If a buying unit adds a future purchase for vehicles or transport worth more than BRL 62,725.59 (the 2025 limit for buying without a tender) to its annual plan (PCA) after the plan year has begun, expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 180 days of the day the line was published. Window closes 2026-04-18.  
  **Happened** 2026-02-19, 122 days later: UASG 130007 SECRETARIA DE DEFESA AGROPECUARIA, Aquisição de Veículo tipo PICK-UP 4x4 para atendimento às emergências fitossanitárias, conforme condições, quantidades e exigências estabelecidas no Edital e seus anexos.. [pncp:00396895000125-1-000049/2026](https://pncp.gov.br/app/editais/00396895000125/2026/49)
- **Saw** 2025-11-11: UASG 785810 CENTRO DE INTEND.DA MARINHA EM RIO GRANDE, Contratação de Empresa de Transporte de Bagagem | SERVIÇOS DE TRANSPORTE RODOVIÁRIO (785810-114/2025). [source](https://pncp.gov.br/app/pca/00394502000144/2025#785810-114/2025)  
  **Predicted** If a buying unit adds a future purchase for vehicles or transport worth more than BRL 62,725.59 (the 2025 limit for buying without a tender) to its annual plan (PCA) after the plan year has begun, expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 180 days of the day the line was published. Window closes 2026-05-10.  
  **Happened** 2025-11-14, 3 days later: UASG 785810 CENTRO DE INTEND.DA MARINHA EM RIO GRANDE, Contratação de serviços de empresa especializada para prestação de Serviço de Transporte Nacional de Bagagem (veículos - carros e motos) com abrangência Nacional (interestadual), constando todas as despesas e seguro específico, porta a porta em camin. [pncp:00394502000144-1-012189/2025](https://pncp.gov.br/app/editais/00394502000144/2025/12189)

Signals with no tender (false alarms): 2025-01-07 UASG 200118 SUPERINTENDENCIA REG. POL. RODV. FEDERAL-PR (200118-49/2025); 2025-03-26 UASG 200334 COORDENACAO DE ADMINISTRACAO-COAD (200334-286/2025); 2025-07-30 UASG 120633 GRUPAMENTO DE APOIO DE SÃO PAULO (120633-300/2025).
Tenders with no signal (misses): [pncp:00394429000100-1-003186/2026](https://pncp.gov.br/app/editais/00394429000100/2026/3186) 2026-11-27; [pncp:00394429000100-1-003187/2026](https://pncp.gov.br/app/editais/00394429000100/2026/3187) 2026-11-27; [pncp:00394429000100-1-003188/2026](https://pncp.gov.br/app/editais/00394429000100/2026/3188) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2024-01-02 to 2026-11-27; plus lab/corpus_extra/w4pw-br-compras-2025.jsonl (161052 tenders). Thresholds: lab/bench.py, top of file.
