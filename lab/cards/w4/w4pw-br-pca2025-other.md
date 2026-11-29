# PARTIAL: Brazil: PCA 2025 line -> tender, other

**Idea.** Brazilian law (Lei 14.133/2021 art. 12 VII) makes public bodies publish next year's purchase plan line by line on PNCP; each line names the object, the value and the wanted date before the tender exists.
**Rule.** If a buying unit's annual plan (PCA) lists a future purchase worth more than the direct-purchase limit (BRL 62,725.59), expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 365 days of the day the line was published.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** PNCP, Plano de Contratacoes Anual 2025 (item API)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.44 (95% interval 1.27 to 1.63) over a baseline of 8.8%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 25327 in the file, 9129 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 12%: 1067 of 9129 (95% interval 11% to 12%) |
| Baseline 1: same organisations, random days away from the signal's own window | 8.8% (organisation level; after the signal: 13%; n=4303) |
| Baseline 2: matched organisations without the signal | 1.2% (296 control organisations) |
| Same organisations, same length of time just before the signal | 7.3% |
| Lift over random days | 1.44 (95% interval 1.27 to 1.63) |
| Lift over matched organisations | 9.36 (95% interval 7.73 to 11.32) |
| Lead time (signal to tender) | median 114.0 days; middle half 47.5 to 206.5; 84% at least 30 days ahead (n=1067) |
| Real tenders in scope | 18502; caught 1299 (7.0%); missed 17203 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: smallest plan-line value we act on, in EUR at 0.16 EUR per BRL (balanced = BRL 62,725.59, the legal limit for buying without a tender)
Fewer false alarms: raise the minimum value: keep only large signals. Fewer misses: lower the minimum value: let smaller signals through.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 160000 | 2477 | 14% (352) | 2.6% (480 of 18502) | 1.25 |
| balanced | 10036 | 9129 | 12% (1067) | 7.0% (1299 of 18502) | 1.44 |
| wide | 0 | 23259 | 6.5% (1511) | 9.1% (1678 of 18502) | 1.49 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 9129 scoreable signals (need 30)
- PASS **hit rate**: 12%, 95% interval 11% to 12% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.44 (95% interval 1.27 to 1.63) over a baseline of 8.8%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 9.36 (95% interval 7.73 to 11.32) over a baseline of 1.2%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 114.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-02-17: before 9.9% (635 of 6407), after 16% (432 of 2722)

## Leakage
- Signals with any linked tender: 1563. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 37 (3.5%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-02-17: before 9.9% (635 of 6407), after 16% (432 of 2722). Holds.

## Organisations
- 550 organisations in the signals, 541 found as buyers in the corpus (534 exact name, 0 by name inside name, 7 by key words, 0 by national id); 9 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-11-14: UASG 170045 SUPERINTENDÊNCIA DE ADMINISTRAÇÃO DO MF - RN, Contratação de apoio administrativo de nível superior para a SRA/RN | SERVIÇOS ADMINISTRATIVOS DO GOVERNO (170045-43/2025). [source](https://pncp.gov.br/app/pca/00394460000141/2025#170045-43/2025)  
  **Predicted** If a buying unit's annual plan (PCA) lists a future purchase worth more than the direct-purchase limit (BRL 62,725.59), expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 365 days of the day the line was published. Window closes 2025-11-14.  
  **Happened** 2024-12-03, 19 days later: UASG 170045 SUPERINTENDÊNCIA DE ADMINISTRAÇÃO DO MF - RN, Escolha da proposta mais vantajosa para a contratação de empresa especializada na prestação de serviços de apoio administrativo de nível superior (Supervisor - CBO 4101-05) e nível médio (Técnico em Secretariado - CBO 3515-05) para a Superintendência. [pncp:00394460000141-1-001939/2024](https://pncp.gov.br/app/editais/00394460000141/2024/1939)
- **Saw** 2025-02-11: UASG 373055 SUPERINTEND.ESTADUAL DE M.GERAIS - INCRA, Prestação de serviços de manutenção preventiva e corretiva, veículos com peças | SERVIÇOS DE MANUTENÇÃO E REPARO DE PRODUTOS FABRICADOS DE METAL,MAQUINARIA E EQUIPAMENTOS (373055-17/2025). [source](https://pncp.gov.br/app/pca/03204421000122/2025#373055-17/2025)  
  **Predicted** If a buying unit's annual plan (PCA) lists a future purchase worth more than the direct-purchase limit (BRL 62,725.59), expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 365 days of the day the line was published. Window closes 2026-02-11.  
  **Happened** 2025-12-09, 301 days later: UASG 373055 SUPERINTEND.ESTADUAL DE M.GERAIS - INCRA, Contratação de serviços contínuos, informatizados e integrados de gerenciamento de frota de veículos, para a prestação de serviços de manutenção preventiva e corretiva, lavagem dos veículos e os serviços de guincho, incluindo o fornecimento de peças,. [pncp:03204421000122-1-000397/2025](https://pncp.gov.br/app/editais/03204421000122/2025/397)
- **Saw** 2025-05-09: UASG 120623 GRUPAMENTO DE APOIO DOS AFONSOS, Aquisição de GÊNEROS ALIMENTÍCIOS (HORTIFRUTIGRANJEIROS 1) - GAP-AF | FRUTAS, VERDURAS E LEGUMES (120623-366/2025). [source](https://pncp.gov.br/app/pca/00394429000100/2025#120623-366/2025)  
  **Predicted** If a buying unit's annual plan (PCA) lists a future purchase worth more than the direct-purchase limit (BRL 62,725.59), expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 365 days of the day the line was published. Window closes 2026-05-09.  
  **Happened** 2025-06-25, 47 days later: UASG 120623 GRUPAMENTO DE APOIO DOS AFONSOS, Aquisição de gêneros alimentícios (hortifrutigranjeiros) para atender às necessidades do Serviço de Subsistência do Grupamento de Apoio dos Afonsos (GAP-AF).. [pncp:00394429000100-1-001323/2025](https://pncp.gov.br/app/editais/00394429000100/2025/1323)
- **Saw** 2025-05-27: UASG 120016 GRUPAMENTO DE APOIO DE SÃO JOSÉ DOS CAMPOS, Serviço de instalação de rede de fibra óptica da UCA/IAE. | OUTROS SERVIÇOS DE SUPORTE (120016-844/2025). [source](https://pncp.gov.br/app/pca/00394429000100/2025#120016-844/2025)  
  **Predicted** If a buying unit's annual plan (PCA) lists a future purchase worth more than the direct-purchase limit (BRL 62,725.59), expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 365 days of the day the line was published. Window closes 2026-05-27.  
  **Happened** 2025-09-18, 114 days later: UASG 120016 GRUPAMENTO DE APOIO DE SÃO JOSÉ DOS CAMPOS, Contratação de adequação de rede de fibra óptica da Usina Coronel Abner do Instituto de Aeronáutica e Espaço (UCA/IAE). [pncp:00394429000100-1-002547/2025](https://pncp.gov.br/app/editais/00394429000100/2025/2547)
- **Saw** 2025-09-16: UASG 740034 ESTALEIRO DE MANUTENÇÃO DA ILHA DA MADEIRA, Aquisição de Sobressalentes dos Submarinos da Classe Riachuelo - Porcas e Parafusos | PARAFUSOS SEM PORCA, PORCAS E ARRUELAS (740034-89/2025). [source](https://pncp.gov.br/app/pca/00394502000144/2025#740034-89/2025)  
  **Predicted** If a buying unit's annual plan (PCA) lists a future purchase worth more than the direct-purchase limit (BRL 62,725.59), expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 365 days of the day the line was published. Window closes 2026-09-16.  
  **Happened** 2026-04-10, 206 days later: UASG 740034 ESTALEIRO DE MANUTENÇÃO DA ILHA DA MADEIRA, Aquisição de itens de sobressalentes destinados a manutenção dos Submarinos da Classe Riachuelo - Porcas e Parafusos A4L80.. [pncp:00394502000144-1-002676/2026](https://pncp.gov.br/app/editais/00394502000144/2026/2676)

Signals with no tender (false alarms): 2024-02-17 UASG 200392 SUPERINTENDENCIA REG.DEP.POLICIA FEDERAL - CE (200392-3/2025); 2024-05-14 UASG 931166 SECRETARIA MUNICIPAL DE ADMINISTRAÇAO (931166-57/2025); 2025-01-21 UASG 200118 SUPERINTENDENCIA REG. POL. RODV. FEDERAL-PR (200118-50/2025).
Tenders with no signal (misses): [pncp:00394429000100-1-003185/2026](https://pncp.gov.br/app/editais/00394429000100/2026/3185) 2026-11-27; [pncp:00394429000100-1-003186/2026](https://pncp.gov.br/app/editais/00394429000100/2026/3186) 2026-11-27; [pncp:00394429000100-1-003187/2026](https://pncp.gov.br/app/editais/00394429000100/2026/3187) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2024-01-02 to 2026-11-27; plus lab/corpus_extra/w4pw-br-compras-2025.jsonl (161052 tenders). Thresholds: lab/bench.py, top of file.
