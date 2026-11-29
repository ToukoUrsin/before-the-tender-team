# PARTIAL: Brazil: PCA 2025 line -> tender, transport

**Idea.** Brazilian law (Lei 14.133/2021 art. 12 VII) makes public bodies publish next year's purchase plan line by line on PNCP; each line names the object, the value and the wanted date before the tender exists.
**Rule.** If a buying unit's annual plan (PCA) lists a future purchase worth more than the direct-purchase limit (BRL 62,725.59), expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 365 days of the day the line was published.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** PNCP, Plano de Contratacoes Anual 2025 (item API)

**Verdict: PARTIAL.** fails: hit rate (8.7%, 95% interval 6.4% to 12% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 1.62 (95% interval 0.96 to 2.72) over a baseline of 5.5%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 647 in the file, 424 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 8.7%: 37 of 424 (95% interval 6.4% to 12%) |
| Baseline 1: same organisations, random days away from the signal's own window | 5.5% (organisation level; after the signal: 9.0%; n=376) |
| Baseline 2: matched organisations without the signal | 1.2% (336 control organisations) |
| Same organisations, same length of time just before the signal | 4.4% |
| Lift over random days | 1.62 (95% interval 0.96 to 2.72) |
| Lift over matched organisations | 6.82 (95% interval 2.81 to 16.52) |
| Lead time (signal to tender) | median 122.0 days; middle half 30.0 to 221.0; 76% at least 30 days ahead (n=37) |
| Real tenders in scope | 14030; caught 44 (0.3%); missed 13986 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: smallest plan-line value we act on, in EUR at 0.16 EUR per BRL (balanced = BRL 62,725.59, the legal limit for buying without a tender)
Fewer false alarms: raise the minimum value: keep only large signals. Fewer misses: lower the minimum value: let smaller signals through.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 160000 | 149 | 11% (16) | 0.1% (21 of 14030) | 1.38 |
| balanced | 10036 | 424 | 8.7% (37) | 0.3% (44 of 14030) | 1.62 |
| wide | 0 | 604 | 6.3% (38) | 0.3% (46 of 14030) | 1.50 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 424 scoreable signals (need 30)
- FAIL **hit rate**: 8.7%, 95% interval 6.4% to 12% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.62 (95% interval 0.96 to 2.72) over a baseline of 5.5%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 6.82 (95% interval 2.81 to 16.52) over a baseline of 1.2%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 122.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-03-25: before 6.0% (18 of 302), after 16% (19 of 122)

## Leakage
- Signals with any linked tender: 39. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 5 (14%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-03-25: before 6.0% (18 of 302), after 16% (19 of 122). Holds.

## Organisations
- 263 organisations in the signals, 258 found as buyers in the corpus (255 exact name, 0 by name inside name, 3 by key words, 0 by national id); 5 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-05-02: UASG 120064 ESCOLA DE ESPECIALISTAS DE AERONAUTICA, Contratação de Serviço de transporte rodoviário | SERVIÇOS DE TRANSPORTE RODOVIÁRIO (120064-50/2025). [source](https://pncp.gov.br/app/pca/00394429000100/2025#120064-50/2025)  
  **Predicted** If a buying unit's annual plan (PCA) lists a future purchase worth more than the direct-purchase limit (BRL 62,725.59), expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 365 days of the day the line was published. Window closes 2025-05-02.  
  **Happened** 2024-05-07, 5 days later: UASG 120064 ESCOLA DE ESPECIALISTAS DE AERONAUTICA, Registro de Preços para Contratação de empresa especializada para transporte rodoviário de pessoas, intermunicipal e interestadual.. [pncp:00394429000100-1-000640/2024](https://pncp.gov.br/app/editais/00394429000100/2024/640)
- **Saw** 2025-01-24: UASG 240101 MCT-COORD. GERAL DE RECURSOS LOGÍSTICOS/DF, Prestação de serviços especializados de transporte rodoviário, fluvial e marítimo de cargas na modal | SERVIÇOS DE TRANSPORTE RODOVIÁRIO (240101-96/2025). [source](https://pncp.gov.br/app/pca/01263896000164/2025#240101-96/2025)  
  **Predicted** If a buying unit's annual plan (PCA) lists a future purchase worth more than the direct-purchase limit (BRL 62,725.59), expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 365 days of the day the line was published. Window closes 2026-01-24.  
  **Happened** 2025-09-02, 221 days later: UASG 240101 MCT-COORD. GERAL DE RECURSOS LOGÍSTICOS/DF, Contratação de serviços especializados de transporte de cargas fracionadas, na modalidade porta a porta, utilizando a via rodoviária e, quando aplicável, as vias fluvial, marítima ou multimodal. O serviço abrange cargas em geral de interesse do Minis. [pncp:01263896000164-1-000609/2025](https://pncp.gov.br/app/editais/01263896000164/2025/609)
- **Saw** 2025-08-21: UASG 158123 INST.FED.DE EDUC.,CIENC.E TEC.DO SUDESTE MG, RPB - Contratação de serviços de transporte por demanda (incluindo Veículos e Motorista | SERVIÇOS DE TRANSPORTE RODOVIÁRIO (158123-584/2025). [source](https://pncp.gov.br/app/pca/10723648000140/2025#158123-584/2025)  
  **Predicted** If a buying unit's annual plan (PCA) lists a future purchase worth more than the direct-purchase limit (BRL 62,725.59), expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 365 days of the day the line was published. Window closes 2026-08-21.  
  **Happened** 2026-07-06, 319 days later: UASG 158123 INST.FED.DE EDUC.,CIENC.E TEC.DO SUDESTE MG, Contratação de serviços contínuos de Transporte Eventual Terrestre de Passageiros (individual e coletivo) e Transporte de Cargas, incluindo veículos e motoristas.. [pncp:10723648000140-1-000078/2026](https://pncp.gov.br/app/editais/10723648000140/2026/78)
- **Saw** 2025-09-17: UASG 130005 COORD.-GERAL DE EXECUCAO ORç.E FIN./DA/MAPA, Locação de veículos de representação elétricos e contratação de veículos utilitários | SERVIÇOS DE TRANSPORTE RODOVIÁRIO (130005-212/2025). [source](https://pncp.gov.br/app/pca/00396895000125/2025#130005-212/2025)  
  **Predicted** If a buying unit's annual plan (PCA) lists a future purchase worth more than the direct-purchase limit (BRL 62,725.59), expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 365 days of the day the line was published. Window closes 2026-09-17.  
  **Happened** 2025-10-17, 30 days later: UASG 130005 COORD.-GERAL DE EXECUCAO ORç.E FIN./DA/MAPA, Contratação dos serviços de empresa especializada para locação de 06 (seis) veículos de representação e 01 (um) veículo utilitário, todos sem motorista, além de outros veículos comuns e utilitários em caráter eventual, com motorista, para o transport. [pncp:00396895000125-1-000497/2025](https://pncp.gov.br/app/editais/00396895000125/2025/497)
- **Saw** 2025-10-20: UASG 130007 SECRETARIA DE DEFESA AGROPECUARIA, Aquisição de véículo tipo pick-up para atendimento às emergências fitossanitárias | VEÍCULOS SOBRE RODAS (130007-3/2025). [source](https://pncp.gov.br/app/pca/00396895000125/2025#130007-3/2025)  
  **Predicted** If a buying unit's annual plan (PCA) lists a future purchase worth more than the direct-purchase limit (BRL 62,725.59), expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 365 days of the day the line was published. Window closes 2026-10-20.  
  **Happened** 2026-02-19, 122 days later: UASG 130007 SECRETARIA DE DEFESA AGROPECUARIA, Aquisição de Veículo tipo PICK-UP 4x4 para atendimento às emergências fitossanitárias, conforme condições, quantidades e exigências estabelecidas no Edital e seus anexos.. [pncp:00396895000125-1-000049/2026](https://pncp.gov.br/app/editais/00396895000125/2026/49)

Signals with no tender (false alarms): 2024-02-17 UASG 200392 SUPERINTENDENCIA REG.DEP.POLICIA FEDERAL - CE (200392-1/2025); 2024-05-18 UASG 120637 BASE AÉREA DE BOAVISTA (120637-5/2025); 2025-02-20 UASG 194005 COORDENAÇÃO REGIONAL ALTO PURUS (194005-11/2025).
Tenders with no signal (misses): [pncp:00394429000100-1-003186/2026](https://pncp.gov.br/app/editais/00394429000100/2026/3186) 2026-11-27; [pncp:00394429000100-1-003187/2026](https://pncp.gov.br/app/editais/00394429000100/2026/3187) 2026-11-27; [pncp:00394429000100-1-003188/2026](https://pncp.gov.br/app/editais/00394429000100/2026/3188) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2024-01-02 to 2026-11-27; plus lab/corpus_extra/w4pw-br-compras-2025.jsonl (161052 tenders). Thresholds: lab/bench.py, top of file.
