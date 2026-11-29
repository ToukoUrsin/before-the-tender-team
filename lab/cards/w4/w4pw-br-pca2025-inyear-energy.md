# PARTIAL: Brazil: PCA 2025 line added inside the plan year -> tender, energy

**Idea.** Brazilian law (Lei 14.133/2021 art. 12 VII) makes public bodies publish next year's purchase plan line by line on PNCP; each line names the object, the value and the wanted date before the tender exists.
**Rule.** If a buying unit adds a future purchase for electrical or energy goods or services worth more than BRL 62,725.59 (the 2025 limit for buying without a tender) to its annual plan (PCA) after the plan year has begun, expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 180 days of the day the line was published.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** PNCP, Plano de Contratacoes Anual 2025 (item API)

**Verdict: PARTIAL.** fails: hit rate (6.0%, 95% interval 3.2% to 11% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 2.12 (95% interval 0.71 to 6.38) over a baseline of 2.7%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 6.33 (95% interval 1.15 to 34.92) over a baseline of 0.7%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 151 in the file, 149 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 6.0%: 9 of 149 (95% interval 3.2% to 11%) |
| Baseline 1: same organisations, random days away from the signal's own window | 2.7% (organisation level; after the signal: 6.0%; n=149) |
| Baseline 2: matched organisations without the signal | 0.7% (247 control organisations) |
| Same organisations, same length of time just before the signal | 3.4% |
| Lift over random days | 2.12 (95% interval 0.71 to 6.38) |
| Lift over matched organisations | 6.33 (95% interval 1.15 to 34.92) |
| Lead time (signal to tender) | median 52.0 days; middle half 35.0 to 78.0; 78% at least 30 days ahead (n=9) |
| Real tenders in scope | 3610; caught 9 (0.2%); missed 3601 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender after the plan line
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 149 | 4.7% (7) | 0.2% (7 of 3610) | 2.36 |
| balanced | 180 | 149 | 6.0% (9) | 0.2% (9 of 3610) | 2.12 |
| wide | 365 | 144 | 10% (15) | 0.4% (15 of 3610) | 2.81 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 149 scoreable signals (need 30)
- FAIL **hit rate**: 6.0%, 95% interval 3.2% to 11% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 2.12 (95% interval 0.71 to 6.38) over a baseline of 2.7%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 6.33 (95% interval 1.15 to 34.92) over a baseline of 0.7%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 52.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-06-26: before 3.9% (4 of 104), after 11% (5 of 45)

## Leakage
- Signals with any linked tender: 19. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-06-26: before 3.9% (4 of 104), after 11% (5 of 45). Holds.

## Organisations
- 98 organisations in the signals, 96 found as buyers in the corpus (96 exact name, 0 by name inside name, 0 by key words, 0 by national id); 2 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-05-16: UASG 194064 COORDENAÇÃO REGIONAL DOURADOS - MS, Contratação de uma solução integrada de abastecimento e manutenção de viaturas | ÓLEOS COMBUSTÍVEIS, ÓLEOS E GRAXAS PARA CORTE, LUBRIFICAÇÃO E SISTEMAS  HIDRÁULICOS (194064-14/2025). [source](https://pncp.gov.br/app/pca/00059311000126/2025#194064-14/2025)  
  **Predicted** If a buying unit adds a future purchase for electrical or energy goods or services worth more than BRL 62,725.59 (the 2025 limit for buying without a tender) to its annual plan (PCA) after the plan year has begun, expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 180 days of the day the line was published. Window closes 2025-11-12.  
  **Happened** 2025-09-18, 125 days later: UASG 194064 COORDENAÇÃO REGIONAL DOURADOS - MS, Contratação des empresas especializadas na prestação de serviços integrados de abastecimento e manutenção de viaturas, embarcações e motores (popa e estacionários), com fornecimento de combustíveis, óleos lubrificantes, peças e componentes genuínos, . [pncp:00059311000126-1-000497/2025](https://pncp.gov.br/app/editais/00059311000126/2025/497)
- **Saw** 2025-06-16: UASG 120623 GRUPAMENTO DE APOIO DOS AFONSOS, Aquisição de um grupo gerador de energia elétrica para atender à nova Unidade de Saúde Mental do HAA | GERADORES E CONJUNTOS GERADORES ELÉTRICOS (120623-378/2025). [source](https://pncp.gov.br/app/pca/00394429000100/2025#120623-378/2025)  
  **Predicted** If a buying unit adds a future purchase for electrical or energy goods or services worth more than BRL 62,725.59 (the 2025 limit for buying without a tender) to its annual plan (PCA) after the plan year has begun, expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 180 days of the day the line was published. Window closes 2025-12-13.  
  **Happened** 2025-08-07, 52 days later: UASG 120623 GRUPAMENTO DE APOIO DOS AFONSOS, Aquisição de um grupo gerador de energia elétrica atender à nova Unidade de Saúde Mental do Hospital de Aeronáutica dos Afonsos (HAAF). [pncp:00394429000100-1-001876/2025](https://pncp.gov.br/app/editais/00394429000100/2025/1876)
- **Saw** 2025-07-15: UASG 130058 LABORATÓRIO FEDERAL DE DEFESA AGROPECUÁRIA, Aquisição de materiais elétricos - Sistema de alimentação de Energia NB3 Plus | EQUIPAMENTOS DIVERSOS PARA GERAÇÃO E DISTRIBUIÇÃO DE ENERGIA (130058-185/2025). [source](https://pncp.gov.br/app/pca/00396895000125/2025#130058-185/2025)  
  **Predicted** If a buying unit adds a future purchase for electrical or energy goods or services worth more than BRL 62,725.59 (the 2025 limit for buying without a tender) to its annual plan (PCA) after the plan year has begun, expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 180 days of the day the line was published. Window closes 2026-01-11.  
  **Happened** 2025-10-01, 78 days later: UASG 130058 LABORATÓRIO FEDERAL DE DEFESA AGROPECUÁRIA, Aquisição de materiais elétricos, por meio da modalidade de Registro de Preço, destinados à implantação e adequação da infraestrutura de alimentação de energia do Laboratório de Biossegurança NB3 Plus do LFDA/MG.. [pncp:00396895000125-1-000477/2025](https://pncp.gov.br/app/editais/00396895000125/2025/477)
- **Saw** 2025-09-17: UASG 130058 LABORATÓRIO FEDERAL DE DEFESA AGROPECUÁRIA, Aquisição de óleo BPF B1, para atendimento das necessidades do LFDA-MG | ÓLEOS COMBUSTÍVEIS (130058-194/2025). [source](https://pncp.gov.br/app/pca/00396895000125/2025#130058-194/2025)  
  **Predicted** If a buying unit adds a future purchase for electrical or energy goods or services worth more than BRL 62,725.59 (the 2025 limit for buying without a tender) to its annual plan (PCA) after the plan year has begun, expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 180 days of the day the line was published. Window closes 2026-03-16.  
  **Happened** 2025-10-22, 35 days later: UASG 130058 LABORATÓRIO FEDERAL DE DEFESA AGROPECUÁRIA, Aquisição de óleo BPF B1, para atendimento das necessidades do LFDA/MG.. [pncp:00396895000125-1-000509/2025](https://pncp.gov.br/app/editais/00396895000125/2025/509)
- **Saw** 2025-11-13: UASG 120643 BASE AÉREA DE SANTA MARIA, AQUISIÇÃO DE GERADORES DE ENERGIA | GERADORES E CONJUNTOS GERADORES ELÉTRICOS (120643-145/2025). [source](https://pncp.gov.br/app/pca/00394429000100/2025#120643-145/2025)  
  **Predicted** If a buying unit adds a future purchase for electrical or energy goods or services worth more than BRL 62,725.59 (the 2025 limit for buying without a tender) to its annual plan (PCA) after the plan year has begun, expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 180 days of the day the line was published. Window closes 2026-05-12.  
  **Happened** 2025-11-24, 11 days later: UASG 120643 BASE AÉREA DE SANTA MARIA, Aquisição de Gerador de Energia. [pncp:00394429000100-1-003644/2025](https://pncp.gov.br/app/editais/00394429000100/2025/3644)

Signals with no tender (false alarms): 2025-01-03 UASG 170177 SUP.REGIONAL RECEITA FEDERAL 10A.RF/RS (170177-87/2025); 2025-03-26 UASG 200125 SUPERINTENDENCIA REG. POL. RODV. FEDERAL-SC (200125-25/2025); 2025-06-23 UASG 200396 SUPERINTENDENCIA REG.DEP.POLICIA FEDERAL- PB (200396-32/2025).
Tenders with no signal (misses): [pncp:00394429000100-1-003187/2026](https://pncp.gov.br/app/editais/00394429000100/2026/3187) 2026-11-27; [pncp:00394429000100-1-003188/2026](https://pncp.gov.br/app/editais/00394429000100/2026/3188) 2026-11-27; [pncp:00394429000100-1-003190/2026](https://pncp.gov.br/app/editais/00394429000100/2026/3190) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2024-01-02 to 2026-11-27; plus lab/corpus_extra/w4pw-br-compras-2025.jsonl (161052 tenders). Thresholds: lab/bench.py, top of file.
