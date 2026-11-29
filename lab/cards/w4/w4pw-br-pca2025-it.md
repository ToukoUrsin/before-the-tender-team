# PARTIAL: Brazil: PCA 2025 line -> tender, it

**Idea.** Brazilian law (Lei 14.133/2021 art. 12 VII) makes public bodies publish next year's purchase plan line by line on PNCP; each line names the object, the value and the wanted date before the tender exists.
**Rule.** If a buying unit's annual plan (PCA) lists a future purchase worth more than the direct-purchase limit (BRL 62,725.59), expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 365 days of the day the line was published.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** PNCP, Plano de Contratacoes Anual 2025 (item API)

**Verdict: PARTIAL.** fails: hit rate (6.7%, 95% interval 5.5% to 8.1% (lower end must reach 10%))

| | |
|---|---|
| Signals | 2692 in the file, 1435 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 6.7%: 96 of 1435 (95% interval 5.5% to 8.1%) |
| Baseline 1: same organisations, random days away from the signal's own window | 3.4% (organisation level; after the signal: 6.6%; n=1207) |
| Baseline 2: matched organisations without the signal | 0.9% (311 control organisations) |
| Same organisations, same length of time just before the signal | 2.1% |
| Lift over random days | 1.97 (95% interval 1.36 to 2.84) |
| Lift over matched organisations | 7.60 (95% interval 4.25 to 13.58) |
| Lead time (signal to tender) | median 119.0 days; middle half 61.5 to 194.5; 85% at least 30 days ahead (n=96) |
| Real tenders in scope | 16322; caught 119 (0.7%); missed 16203 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: smallest plan-line value we act on, in EUR at 0.16 EUR per BRL (balanced = BRL 62,725.59, the legal limit for buying without a tender)
Fewer false alarms: raise the minimum value: keep only large signals. Fewer misses: lower the minimum value: let smaller signals through.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 160000 | 524 | 8.2% (43) | 0.4% (59 of 16322) | 1.69 |
| balanced | 10036 | 1435 | 6.7% (96) | 0.7% (119 of 16322) | 1.97 |
| wide | 0 | 2565 | 5.1% (130) | 0.9% (150 of 16322) | 1.91 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1435 scoreable signals (need 30)
- FAIL **hit rate**: 6.7%, 95% interval 5.5% to 8.1% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 1.97 (95% interval 1.36 to 2.84) over a baseline of 3.4%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 7.60 (95% interval 4.25 to 13.58) over a baseline of 0.9%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 119.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-03-20: before 6.2% (62 of 1005), after 7.9% (34 of 430)

## Leakage
- Signals with any linked tender: 136. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 6 (6.2%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-03-20: before 6.2% (62 of 1005), after 7.9% (34 of 430). Holds.

## Organisations
- 387 organisations in the signals, 378 found as buyers in the corpus (375 exact name, 0 by name inside name, 3 by key words, 0 by national id); 9 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-05-03: UASG 153035 UNIVERSIDADE FEDERAL DO TRIANGULO MINEIRO, Renovação de garantia de fabricante de nobreak 40kva pelo período de 05 anos ON SITE, em regime 24x7 | SERVIÇOS DE MANUTENÇÃO E INSTALAÇÃO DE EQUIPAMENTOS DE TIC (153035-24/2025). [source](https://pncp.gov.br/app/pca/25437484000161/2025#153035-24/2025)  
  **Predicted** If a buying unit's annual plan (PCA) lists a future purchase worth more than the direct-purchase limit (BRL 62,725.59), expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 365 days of the day the line was published. Window closes 2025-05-03.  
  **Happened** 2024-11-13, 194 days later: UASG 153035 UNIVERSIDADE FEDERAL DO TRIANGULO MINEIRO, Contratação de empresa especializada para renovação de garantia de fabricante de 04 servidores pelo período de 24 meses ON SITE, em regime 24 x 7, com substituição de peças em caso de falha, sem ônus adicionais para a CONTRATANTE.. [pncp:25437484000161-1-000127/2024](https://pncp.gov.br/app/editais/25437484000161/2024/127)
- **Saw** 2024-05-14: UASG 413001 AGENCIA NACIONAL DE TELECOMUNICACOES, (PDTIC09) Serviço de outsourcing de impressão | OUTSOURCING DE IMPRESSÃO - MODALIDADE LOCAÇÃO DE EQUIPAMENTOMAIS PÁGINAS IMPRESSAS (413001-21/2025). [source](https://pncp.gov.br/app/pca/02030715000112/2025#413001-21/2025)  
  **Predicted** If a buying unit's annual plan (PCA) lists a future purchase worth more than the direct-purchase limit (BRL 62,725.59), expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 365 days of the day the line was published. Window closes 2025-05-14.  
  **Happened** 2025-03-11, 301 days later: UASG 413001 AGENCIA NACIONAL DE TELECOMUNICACOES, Contratação de serviços de outsourcing de impressão na modalidade franquia mensal de páginas mais pagamento por páginas excedentes, com fornecimento de equipamentos, sistema de gerenciamento de impressões efetivamente realizadas, manutenção preventiv. [pncp:02030715000112-1-000019/2025](https://pncp.gov.br/app/editais/02030715000112/2025/19)
- **Saw** 2024-11-13: UASG 070028 TRIBUNAL REGIONAL ELEITORAL/RR, Suporte de infraestrutura de TIC | SERVICOS PARA  A  INFRAESTRUTURA DE TECNOLOGIA DA INFORMAÇÃOE COMUNICAÇÃO (TIC),  NAO CLASSIFICADOS  (70028-69/2025). [source](https://pncp.gov.br/app/pca/00509018000113/2025#70028-69/2025)  
  **Predicted** If a buying unit's annual plan (PCA) lists a future purchase worth more than the direct-purchase limit (BRL 62,725.59), expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 365 days of the day the line was published. Window closes 2025-11-13.  
  **Happened** 2025-01-09, 57 days later: UASG 070028 TRIBUNAL REGIONAL ELEITORAL/RR, O objeto da presente licitação é a formação de registro de preços para eventual contratação de empresa para a contratação de serviços de suporte à infraestrutura de Tecnologia da Informação e Comunicação, com serviços técnicos especializados em Tecno. [pncp:00509018000113-1-000087/2025](https://pncp.gov.br/app/editais/00509018000113/2025/87)
- **Saw** 2025-03-17: UASG 153164 UNIVERSIDADE FEDERAL DE STA.MARIA/RS, Aquisição de equipamentos para informática | EQUIPAMENTOS DE ARMAZENAMENTO DE DADOS (153164-289/2025). [source](https://pncp.gov.br/app/pca/95591764000105/2025#153164-289/2025)  
  **Predicted** If a buying unit's annual plan (PCA) lists a future purchase worth more than the direct-purchase limit (BRL 62,725.59), expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 365 days of the day the line was published. Window closes 2026-03-17.  
  **Happened** 2025-04-01, 15 days later: UASG 153164 UNIVERSIDADE FEDERAL DE STA.MARIA/RS, Contratação de empresa especializada para gerenciamento, controle e fornecimento de combustíveis para atender a frota, equipamentos e geradores da UFSM, por meio de sistema informatizado e implantação de cartão magnético, chip ou outro meio tecnológi. [pncp:95591764000105-1-000073/2025](https://pncp.gov.br/app/editais/95591764000105/2025/73)
- **Saw** 2025-04-24: UASG 170607 CENTRO DE SERVIÇOS COMPARTILHADOS, S115 - Contratação de serviços de segurança da informação. Solução de Cyber Threat Intelligence (CTI | SERVIÇOS DE COMPUTAÇÃO EM NUVEM (170607-228/2025). [source](https://pncp.gov.br/app/pca/00489828000155/2025#170607-228/2025)  
  **Predicted** If a buying unit's annual plan (PCA) lists a future purchase worth more than the direct-purchase limit (BRL 62,725.59), expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 365 days of the day the line was published. Window closes 2026-04-24.  
  **Happened** 2025-08-20, 118 days later: UASG 170607 CENTRO DE SERVIÇOS COMPARTILHADOS, Contratação de solução de Inteligência de Ameaças Cibernéticas (Cyber Threat Intelligence-CTI) para o Departamento de Privacidade e Segurança da Informação da Secretaria de Governo Digital do Ministério da Gestão e da Inovação em Serviços Públicos, i. [pncp:00489828000155-1-000475/2025](https://pncp.gov.br/app/editais/00489828000155/2025/475)

Signals with no tender (false alarms): 2024-02-27 UASG 113801 DNOCS - 3A.DIRETORIA REGIONAL - PE (113801-4/2025); 2024-05-24 UASG 200327 DEPEN - DIR. DE INTELIGENCIA PENITENCIARIA (200327-39/2025); 2025-02-18 UASG 200124 SUPERINTENDENCIA REG. POL. RODV. FEDERAL-MA (200124-17/2025).
Tenders with no signal (misses): [pncp:00394429000100-1-003185/2026](https://pncp.gov.br/app/editais/00394429000100/2026/3185) 2026-11-27; [pncp:00394429000100-1-003186/2026](https://pncp.gov.br/app/editais/00394429000100/2026/3186) 2026-11-27; [pncp:00394429000100-1-003187/2026](https://pncp.gov.br/app/editais/00394429000100/2026/3187) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2024-01-02 to 2026-11-27; plus lab/corpus_extra/w4pw-br-compras-2025.jsonl (161052 tenders). Thresholds: lab/bench.py, top of file.
