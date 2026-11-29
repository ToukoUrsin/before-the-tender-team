# PARTIAL: Brazil: PCA 2025 line -> tender, energy

**Idea.** Brazilian law (Lei 14.133/2021 art. 12 VII) makes public bodies publish next year's purchase plan line by line on PNCP; each line names the object, the value and the wanted date before the tender exists.
**Rule.** If a buying unit's annual plan (PCA) lists a future purchase worth more than the direct-purchase limit (BRL 62,725.59), expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 365 days of the day the line was published.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** PNCP, Plano de Contratacoes Anual 2025 (item API)

**Verdict: PARTIAL.** fails: hit rate (7.9%, 95% interval 5.6% to 11% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 1.61 (95% interval 0.90 to 2.89) over a baseline of 5.1%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 812 in the file, 392 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 7.9%: 31 of 392 (95% interval 5.6% to 11%) |
| Baseline 1: same organisations, random days away from the signal's own window | 5.1% (organisation level; after the signal: 8.4%; n=323) |
| Baseline 2: matched organisations without the signal | 1.6% (332 control organisations) |
| Same organisations, same length of time just before the signal | 4.2% |
| Lift over random days | 1.61 (95% interval 0.90 to 2.89) |
| Lift over matched organisations | 4.57 (95% interval 2.03 to 10.28) |
| Lead time (signal to tender) | median 125.0 days; middle half 46.0 to 214.0; 84% at least 30 days ahead (n=31) |
| Real tenders in scope | 14126; caught 38 (0.3%); missed 14088 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: smallest plan-line value we act on, in EUR at 0.16 EUR per BRL (balanced = BRL 62,725.59, the legal limit for buying without a tender)
Fewer false alarms: raise the minimum value: keep only large signals. Fewer misses: lower the minimum value: let smaller signals through.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 160000 | 105 | 5.7% (6) | 0.1% (9 of 14126) | 0.80 |
| balanced | 10036 | 392 | 7.9% (31) | 0.3% (38 of 14126) | 1.61 |
| wide | 0 | 793 | 4.8% (38) | 0.3% (48 of 14126) | 1.57 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 392 scoreable signals (need 30)
- FAIL **hit rate**: 7.9%, 95% interval 5.6% to 11% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.61 (95% interval 0.90 to 2.89) over a baseline of 5.1%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 4.57 (95% interval 2.03 to 10.28) over a baseline of 1.6%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 125.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-02-13: before 6.6% (18 of 275), after 11% (13 of 117)

## Leakage
- Signals with any linked tender: 38. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-02-13: before 6.6% (18 of 275), after 11% (13 of 117). Holds.

## Organisations
- 320 organisations in the signals, 317 found as buyers in the corpus (315 exact name, 0 by name inside name, 2 by key words, 0 by national id); 3 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-11-14: UASG 193105 IBAMA - SUPERINTENDENCIA ESTADUAL/AC, Contratação de fornecimento de energia elétrica para a sede da Superintendência do Ibama no Acre | SERVIÇOS DE DISTRIBUIÇÃO DE ELETRICIDADE E DISTRIBUIÇÃO DE  GÁS ATRAVÉS DE TUBULAÇÃO (193105-37/2025). [source](https://pncp.gov.br/app/pca/03659166001931/2025#193105-37/2025)  
  **Predicted** If a buying unit's annual plan (PCA) lists a future purchase worth more than the direct-purchase limit (BRL 62,725.59), expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 365 days of the day the line was published. Window closes 2025-11-14.  
  **Happened** 2024-12-27, 43 days later: UASG 193105 IBAMA - SUPERINTENDENCIA ESTADUAL/AC, Serviços de apoio administrativo, abrangendo Auxiliar Administrativo, Assistente Administrativo II e Motorista, para atendimento a demandas da Superintendência do IBAMA no Acre, do Centro de Triagem de Animais Silvestres do IBAMA em Rio Branco/AC, da. [pncp:03659166001931-1-000408/2024](https://pncp.gov.br/app/editais/03659166001931/2024/408)
- **Saw** 2025-03-07: UASG 200109 MJ-DPRF-DEPART.DE POL.RODOVIARIA FEDERAL/DF, Aquisição de pilhas e baterias. | BATERIAS NAO RECARREGÁVEIS, BATERIAS RECARREGÁVEIS (200109-213/2025). [source](https://pncp.gov.br/app/pca/00394494010441/2025#200109-213/2025)  
  **Predicted** If a buying unit's annual plan (PCA) lists a future purchase worth more than the direct-purchase limit (BRL 62,725.59), expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 365 days of the day the line was published. Window closes 2026-03-07.  
  **Happened** 2025-10-01, 208 days later: UASG 200109 MJ-DPRF-DEPART.DE POL.RODOVIARIA FEDERAL/DF, Aquisição de pilhas e baterias.. [pncp:00394494010441-1-000551/2025](https://pncp.gov.br/app/editais/00394494010441/2025/551)
- **Saw** 2025-05-16: UASG 194064 COORDENAÇÃO REGIONAL DOURADOS - MS, Contratação de uma solução integrada de abastecimento e manutenção de viaturas | ÓLEOS COMBUSTÍVEIS, ÓLEOS E GRAXAS PARA CORTE, LUBRIFICAÇÃO E SISTEMAS  HIDRÁULICOS (194064-14/2025). [source](https://pncp.gov.br/app/pca/00059311000126/2025#194064-14/2025)  
  **Predicted** If a buying unit's annual plan (PCA) lists a future purchase worth more than the direct-purchase limit (BRL 62,725.59), expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 365 days of the day the line was published. Window closes 2026-05-16.  
  **Happened** 2025-09-18, 125 days later: UASG 194064 COORDENAÇÃO REGIONAL DOURADOS - MS, Contratação des empresas especializadas na prestação de serviços integrados de abastecimento e manutenção de viaturas, embarcações e motores (popa e estacionários), com fornecimento de combustíveis, óleos lubrificantes, peças e componentes genuínos, . [pncp:00059311000126-1-000497/2025](https://pncp.gov.br/app/editais/00059311000126/2025/497)
- **Saw** 2025-05-29: UASG 070017 TRIBUNAL REGIONAL ELEITORAL DO RIO DE JANEIRO, Cabos de elétrica | FIOS E CABOS ELÉTRICOS (70017-63/2025). [source](https://pncp.gov.br/app/pca/00509018000113/2025#70017-63/2025)  
  **Predicted** If a buying unit's annual plan (PCA) lists a future purchase worth more than the direct-purchase limit (BRL 62,725.59), expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 365 days of the day the line was published. Window closes 2026-05-29.  
  **Happened** 2025-06-18, 20 days later: UASG 070017 TRIBUNAL REGIONAL ELEITORAL DO RIO DE JANEIRO, Aquisição de cabos de elétrica. [pncp:00509018000113-1-001432/2025](https://pncp.gov.br/app/editais/00509018000113/2025/1432)
- **Saw** 2025-08-05: UASG 170177 SUP.REGIONAL RECEITA FEDERAL 10A.RF/RS, Suprimento a necessidade de energia elétrica das unidades consumidoras da 10ª Região Fiscal. | SERVIÇOS DE DISTRIBUIÇÃO DE ELETRICIDADE E DISTRIBUIÇÃO DE  GÁS ATRAVÉS DE TUBULAÇÃO (170177-118/2025). [source](https://pncp.gov.br/app/pca/00394460000141/2025#170177-118/2025)  
  **Predicted** If a buying unit's annual plan (PCA) lists a future purchase worth more than the direct-purchase limit (BRL 62,725.59), expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 365 days of the day the line was published. Window closes 2026-08-05.  
  **Happened** 2026-06-12, 311 days later: UASG 170177 SUP.REGIONAL RECEITA FEDERAL 10A.RF/RS, Contratação de serviços comuns de suprimento contínuo, regular e eficiente de energia elétrica para as unidades consumidoras de média e alta tensão da Superintendência da Receita Federal do Brasil da 10ª Região Fiscal conforme condições, quantidades . [pncp:00394460000141-1-000386/2026](https://pncp.gov.br/app/editais/00394460000141/2026/386)

Signals with no tender (false alarms): 2024-03-18 UASG 120630 GRUPAMENTO DE APOIO DE MANAUS (120630-65/2025); 2024-05-14 UASG 120625 GRUPAMENTO DE APOIO DO DF (120625-76/2025); 2025-01-27 UASG 393003 DEPARTAMENTO NACIONAL INFRAEST.DE TRANSPORTES (393003-267/2025).
Tenders with no signal (misses): [pncp:00394429000100-1-003185/2026](https://pncp.gov.br/app/editais/00394429000100/2026/3185) 2026-11-27; [pncp:00394429000100-1-003186/2026](https://pncp.gov.br/app/editais/00394429000100/2026/3186) 2026-11-27; [pncp:00394429000100-1-003187/2026](https://pncp.gov.br/app/editais/00394429000100/2026/3187) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2024-01-02 to 2026-11-27; plus lab/corpus_extra/w4pw-br-compras-2025.jsonl (161052 tenders). Thresholds: lab/bench.py, top of file.
