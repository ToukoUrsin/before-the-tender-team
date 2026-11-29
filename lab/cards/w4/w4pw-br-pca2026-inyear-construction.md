# PARTIAL: Brazil: PCA 2026 line added inside the plan year -> tender, construction

**Idea.** Brazilian law (Lei 14.133/2021 art. 12 VII) makes public bodies publish next year's purchase plan line by line on PNCP; each line names the object, the value and the wanted date before the tender exists.
**Rule.** If a buying unit adds a future purchase for works or engineering services worth more than BRL 62,725.59 (the 2025 limit for buying without a tender) to its annual plan (PCA) after the plan year has begun, expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 180 days of the day the line was published.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** PNCP, Plano de Contratacoes Anual 2026 (item API)

**Verdict: PARTIAL.** fails: hit rate (6.2%, 95% interval 5.5% to 7.0% (lower end must reach 10%))

| | |
|---|---|
| Signals | 4389 in the file, 3866 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 6.2%: 241 of 3866 (95% interval 5.5% to 7.0%) |
| Baseline 1: same organisations, random days away from the signal's own window | 3.4% (organisation level; after the signal: 6.2%; n=3866) |
| Baseline 2: matched organisations without the signal | 0.5% (407 control organisations) |
| Same organisations, same length of time just before the signal | 4.7% |
| Lift over random days | 1.81 (95% interval 1.47 to 2.23) |
| Lift over matched organisations | 12.01 (95% interval 7.64 to 18.90) |
| Lead time (signal to tender) | median 87.0 days; middle half 44.0 to 123.0; 84% at least 30 days ahead (n=241) |
| Real tenders in scope | 15369; caught 375 (2.4%); missed 14994 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender after the plan line
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 4121 | 4.6% (189) | 1.5% (223 of 15369) | 2.13 |
| balanced | 180 | 3866 | 6.2% (241) | 2.4% (375 of 15369) | 1.81 |
| wide | 270 | 4 | 25% (1) | 2.6% (408 of 15369) | 3.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 3866 scoreable signals (need 30)
- FAIL **hit rate**: 6.2%, 95% interval 5.5% to 7.0% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 1.81 (95% interval 1.47 to 2.23) over a baseline of 3.4%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 12.01 (95% interval 7.64 to 18.90) over a baseline of 0.5%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 87.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-05-20: before 5.6% (159 of 2831), after 7.9% (82 of 1035)

## Leakage
- Signals with any linked tender: 396. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 10 (4.1%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-05-20: before 5.6% (159 of 2831), after 7.9% (82 of 1035). Holds.

## Organisations
- 699 organisations in the signals, 688 found as buyers in the corpus (685 exact name, 0 by name inside name, 3 by key words, 0 by national id); 11 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2026-04-09: UASG 120630 GRUPAMENTO DE APOIO DE MANAUS, Construção de Tanque Tático no GSD-MN | SERVIÇOS GERAIS DE CONSTRUÇÃO PARA OBRAS DE ENGENHARIA CIVIL (120630-235/2026). [source](https://pncp.gov.br/app/pca/00394429000100/2026#120630-235/2026)  
  **Predicted** If a buying unit adds a future purchase for works or engineering services worth more than BRL 62,725.59 (the 2025 limit for buying without a tender) to its annual plan (PCA) after the plan year has begun, expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 180 days of the day the line was published. Window closes 2026-10-06.  
  **Happened** 2026-09-04, 148 days later: UASG 120630 GRUPAMENTO DE APOIO DE MANAUS, Contratação de empresa para Construção de 1 (um) Tanque Tático no Grupo de Segurança e Defesa (GSD) na Base Aérea de Manaus (BAMN). [pncp:00394429000100-1-002231/2026](https://pncp.gov.br/app/editais/00394429000100/2026/2231)
- **Saw** 2026-05-10: UASG 180341 ESP-ESCOLA DE EDUCACAO FISICA - EEF, Reforma e Climatização da Academia | TIPOS ESPECIAIS DE SERVIÇOS DE CONSTRUÇÃO (180341-22/2026). [source](https://pncp.gov.br/app/pca/46377800000127/2026#180341-22/2026)  
  **Predicted** If a buying unit adds a future purchase for works or engineering services worth more than BRL 62,725.59 (the 2025 limit for buying without a tender) to its annual plan (PCA) after the plan year has begun, expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 180 days of the day the line was published. Window closes 2026-11-06.  
  **Happened** 2026-09-10, 123 days later: UASG 180341 ESP-ESCOLA DE EDUCACAO FISICA - EEF, A contratação se faz necessária para viabilizar a execução de serviços comuns de engenharia destinados à manutenção corretiva e adequação da academia da Escola de Educação Física da Polícia Militar do Estado de São Paulo – EEF/PMESP, especialmente na. [pncp:46377800000127-1-003847/2026](https://pncp.gov.br/app/editais/46377800000127/2026/3847)
- **Saw** 2026-05-11: UASG 180156 ESP-COMANDO POLIC.INT.-7 SOROCABA, Serviço de Pintura Predial - 7BPMI | SERVIÇOS GERAIS DE CONSTRUÇÃO PARA OBRAS DE ENGENHARIA CIVIL (180156-151/2026). [source](https://pncp.gov.br/app/pca/46377800000127/2026#180156-151/2026)  
  **Predicted** If a buying unit adds a future purchase for works or engineering services worth more than BRL 62,725.59 (the 2025 limit for buying without a tender) to its annual plan (PCA) after the plan year has begun, expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 180 days of the day the line was published. Window closes 2026-11-07.  
  **Happened** 2026-06-03, 23 days later: UASG 180156 ESP-COMANDO POLIC.INT.-7 SOROCABA, Contratação de empresa para execução de serviços de manutenção e pintura predial de imóvel pertencente ao CPI-7. [pncp:46377800000127-1-002270/2026](https://pncp.gov.br/app/editais/46377800000127/2026/2270)
- **Saw** 2026-05-26: UASG 257054 DISTRITO SANIT.ESP.INDÍGENA - TOCANTINS, Implantação do sistema de abastecimento de água (SAA) da Aldeia Palmeiras (Apinajé), Tocantinópolis. | TIPOS ESPECIAIS DE SERVIÇOS DE CONSTRUÇÃO (257054-30/2026). [source](https://pncp.gov.br/app/pca/00394544000185/2026#257054-30/2026)  
  **Predicted** If a buying unit adds a future purchase for works or engineering services worth more than BRL 62,725.59 (the 2025 limit for buying without a tender) to its annual plan (PCA) after the plan year has begun, expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 180 days of the day the line was published. Window closes 2026-11-22.  
  **Happened** 2026-08-21, 87 days later: UASG 257054 DISTRITO SANIT.ESP.INDÍGENA - TOCANTINS, Serviço de execução da Implantação do Sistema de Abastecimento de Água - SAA, na comunidade indígena Palmeiras, no âmbito da Etnia Apinajé, situada no município de Tocantinópolis/TO.. [pncp:00394544000185-1-001757/2026](https://pncp.gov.br/app/editais/00394544000185/2026/1757)
- **Saw** 2026-05-26: UASG 200111 SUPERINTENDENCIA REG. POL. RODV. FEDERAL-PA, Fiscalizadora da obra - Altamira | SERVIÇOS DE ENGENHARIA (200111-29/2026). [source](https://pncp.gov.br/app/pca/00394494010441/2026#200111-29/2026)  
  **Predicted** If a buying unit adds a future purchase for works or engineering services worth more than BRL 62,725.59 (the 2025 limit for buying without a tender) to its annual plan (PCA) after the plan year has begun, expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 180 days of the day the line was published. Window closes 2026-11-22.  
  **Happened** 2026-07-09, 44 days later: UASG 200111 SUPERINTENDENCIA REG. POL. RODV. FEDERAL-PA, O objeto da presente licitação é Contratação de serviços de engenharia de fiscalização auxiliar da obra de construção da Unidade Operacional da Polícia Rodoviária Federal em Altamira-PA (UOP Altamira)., conforme condições, quantidades e exigências es. [pncp:00394494010441-1-000521/2026](https://pncp.gov.br/app/editais/00394494010441/2026/521)

Signals with no tender (false alarms): 2026-01-12 UASG 180152 ESP-DEPTO DE SUPORTE ADM. COMANDO GERAL-DSA/C (180152-76/2026); 2026-05-07 UASG 254462 DIRETORIA DE ADMINISTRAçãO DO CAMPUS-FIOCRUZ (254462-105/2026); 2026-05-19 UASG 200398 SUPERINTENDENCIA REG.DEP.POLICIA FEDERAL- PE (200398-66/2026).
Tenders with no signal (misses): [pncp:00394429000100-1-003186/2026](https://pncp.gov.br/app/editais/00394429000100/2026/3186) 2026-11-27; [pncp:00394429000100-1-003187/2026](https://pncp.gov.br/app/editais/00394429000100/2026/3187) 2026-11-27; [pncp:00394429000100-1-003188/2026](https://pncp.gov.br/app/editais/00394429000100/2026/3188) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2024-01-02 to 2026-11-27; plus lab/corpus_extra/w4pw-br-compras-2026.jsonl (228536 tenders). Thresholds: lab/bench.py, top of file.
