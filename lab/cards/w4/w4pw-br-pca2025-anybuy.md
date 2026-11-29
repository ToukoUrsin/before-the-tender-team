# PROVEN: Brazil: PCA 2025 line -> any purchase notice (incl. dispensa) of the same unit for the same object

**Idea.** Brazilian law (Lei 14.133/2021 art. 12 VII) makes public bodies publish next year's purchase plan line by line on PNCP; each line names the object, the value and the wanted date before the tender exists.
**Rule.** If a buying unit's annual plan (PCA) lists a future purchase worth more than the direct-purchase limit (BRL 62,725.59), expect a purchase notice (pregao, concorrencia, dispensa or inexigibilidade) from the same unit whose object has the plan line's two or three most distinctive object words within 365 days of the day the line was published.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** PNCP, Plano de Contratacoes Anual 2025 (item API)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 34677 in the file, 15180 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 17%: 2529 of 15180 (95% interval 16% to 17%) |
| Baseline 1: same organisations, random days away from the signal's own window | 11% (organisation level; after the signal: 17%; n=7090) |
| Baseline 2: matched organisations without the signal | 1.9% (530 control organisations) |
| Same organisations, same length of time just before the signal | 11% |
| Lift over random days | 1.55 (95% interval 1.42 to 1.68) |
| Lift over matched organisations | 8.84 (95% interval 7.84 to 9.96) |
| Lead time (signal to tender) | median 98.0 days; middle half 35.0 to 196.0; 78% at least 30 days ahead (n=2529) |
| Real tenders in scope | 86876; caught 3841 (4.4%); missed 83035 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: smallest plan-line value we act on, in EUR at 0.16 EUR per BRL (balanced = BRL 62,725.59, the legal limit for buying without a tender)
Fewer false alarms: raise the minimum value: keep only large signals. Fewer misses: lower the minimum value: let smaller signals through.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 160000 | 5207 | 17% (908) | 1.8% (1565 of 86876) | 1.40 |
| balanced | 10036 | 15180 | 17% (2529) | 4.4% (3841 of 86876) | 1.55 |
| wide | 0 | 32300 | 18% (5829) | 9.3% (8054 of 86876) | 1.86 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 15180 scoreable signals (need 30)
- PASS **hit rate**: 17%, 95% interval 16% to 17% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 1.55 (95% interval 1.42 to 1.68) over a baseline of 11%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 8.84 (95% interval 7.84 to 9.96) over a baseline of 1.9%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 98.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-02-14: before 14% (1456 of 10630), after 24% (1073 of 4550)

## Leakage
- Signals with any linked tender: 6080. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 150 (5.9%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-02-14: before 14% (1456 of 10630), after 24% (1073 of 4550). Holds.

## Organisations
- 558 organisations in the signals, 548 found as buyers in the corpus (541 exact name, 0 by name inside name, 7 by key words, 0 by national id); 10 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-10-07: UASG 200390 SUPERINTENDENCIA REG.DEP.POLICIA FEDERAL - PI, Contração de mão de obra Terceirizada | SERVIÇOS DE AGÊNCIAS DE EMPREGOS E FORNECIMENTO DE PESSOAL, SERVIÇOS ADMINISTRATIVOS DO GOVERNO (200390-33/2025). [source](https://pncp.gov.br/app/pca/00394494000136/2025#200390-33/2025)  
  **Predicted** If a buying unit's annual plan (PCA) lists a future purchase worth more than the direct-purchase limit (BRL 62,725.59), expect a purchase notice (pregao, concorrencia, dispensa or inexigibilidade) from the same unit whose object has the plan line's two or three most distinctive object words within 365 days of the day the line was published. Window closes 2025-10-07.  
  **Happened** 2025-07-23, 289 days later: UASG 200390 SUPERINTENDENCIA REG.DEP.POLICIA FEDERAL - PI, Contratação de serviços terceirizados em regime de dedicação exclusiva de mão de obra com fornecimento de materiais sob demanda.. [pncp:00394494000136-1-000834/2025](https://pncp.gov.br/app/editais/00394494000136/2025/834)
- **Saw** 2024-12-23: UASG 154049 FUNDACAO UNIVERSIDADE FEDERAL DE SAO CARLOS, Aquisição de materiais permanentes para diversos departamentos e unidades da UFSCar | EQUIPAMENTOS E ARTIGOS DE LABORATÓRIO (154049-23/2025). [source](https://pncp.gov.br/app/pca/45358058000140/2025#154049-23/2025)  
  **Predicted** If a buying unit's annual plan (PCA) lists a future purchase worth more than the direct-purchase limit (BRL 62,725.59), expect a purchase notice (pregao, concorrencia, dispensa or inexigibilidade) from the same unit whose object has the plan line's two or three most distinctive object words within 365 days of the day the line was published. Window closes 2025-12-23.  
  **Happened** 2025-07-07, 196 days later: UASG 154049 FUNDACAO UNIVERSIDADE FEDERAL DE SAO CARLOS, Execução com fornecimento de serviços, materiais e equipamentos para a Conclusão do Edifício 2 do Departamento de Medicina - DMed II, localizado no campus São Carlos da Universidade Federal de São Carlos – UFSCar. [pncp:45358058000140-1-000083/2025](https://pncp.gov.br/app/editais/45358058000140/2025/83)
- **Saw** 2025-02-11: UASG 373055 SUPERINTEND.ESTADUAL DE M.GERAIS - INCRA, Prestação de serviços de manutenção preventiva e corretiva, veículos com peças | SERVIÇOS DE MANUTENÇÃO E REPARO DE PRODUTOS FABRICADOS DE METAL,MAQUINARIA E EQUIPAMENTOS (373055-17/2025). [source](https://pncp.gov.br/app/pca/03204421000122/2025#373055-17/2025)  
  **Predicted** If a buying unit's annual plan (PCA) lists a future purchase worth more than the direct-purchase limit (BRL 62,725.59), expect a purchase notice (pregao, concorrencia, dispensa or inexigibilidade) from the same unit whose object has the plan line's two or three most distinctive object words within 365 days of the day the line was published. Window closes 2026-02-11.  
  **Happened** 2025-05-20, 98 days later: UASG 373055 SUPERINTEND.ESTADUAL DE M.GERAIS - INCRA, MANUTENÇÃO DE ELEVADORES - Contratação de serviços continuados de manutenção preventiva e corretiva de elevadores, com fornecimento de peças, para 02 (dois) elevadores instalados no prédio sede do Incra/MG.. [pncp:03204421000122-1-000130/2025](https://pncp.gov.br/app/editais/03204421000122/2025/130)
- **Saw** 2025-06-12: UASG 120195 CENTRO DE AQUISIÇÕES ESPECIFICAS, Aquisição de Equipamentos Médicos para o Hospital de Força Aérea do Galeão (HFAG) | INSTRUMENTOS, EQUIPAMENTOS E SUPRIMENTOS MÉDICOS  E  CIRÚRGICOS (120195-648/2025). [source](https://pncp.gov.br/app/pca/00394429000100/2025#120195-648/2025)  
  **Predicted** If a buying unit's annual plan (PCA) lists a future purchase worth more than the direct-purchase limit (BRL 62,725.59), expect a purchase notice (pregao, concorrencia, dispensa or inexigibilidade) from the same unit whose object has the plan line's two or three most distinctive object words within 365 days of the day the line was published. Window closes 2026-06-12.  
  **Happened** 2025-06-24, 12 days later: UASG 120195 CENTRO DE AQUISIÇÕES ESPECIFICAS, Aquisição, mediante Registro de Preços, de materiais de consumo para a Seção de Pneumática, do Hospital de Força Aérea do Galeão (HFAG). [pncp:00394429000100-1-001318/2025](https://pncp.gov.br/app/editais/00394429000100/2025/1318)
- **Saw** 2025-09-17: UASG 130058 LABORATÓRIO FEDERAL DE DEFESA AGROPECUÁRIA, Aquisição de óleo BPF B1, para atendimento das necessidades do LFDA-MG | ÓLEOS COMBUSTÍVEIS (130058-194/2025). [source](https://pncp.gov.br/app/pca/00396895000125/2025#130058-194/2025)  
  **Predicted** If a buying unit's annual plan (PCA) lists a future purchase worth more than the direct-purchase limit (BRL 62,725.59), expect a purchase notice (pregao, concorrencia, dispensa or inexigibilidade) from the same unit whose object has the plan line's two or three most distinctive object words within 365 days of the day the line was published. Window closes 2026-09-17.  
  **Happened** 2025-10-22, 35 days later: UASG 130058 LABORATÓRIO FEDERAL DE DEFESA AGROPECUÁRIA, Aquisição de óleo BPF B1, para atendimento das necessidades do LFDA/MG.. [pncp:00396895000125-1-000509/2025](https://pncp.gov.br/app/editais/00396895000125/2025/509)

Signals with no tender (false alarms): 2024-02-17 UASG 200392 SUPERINTENDENCIA REG.DEP.POLICIA FEDERAL - CE (200392-1/2025); 2024-05-14 UASG 930441 SECRETARIA MUN.DE OBRAS E HABITAÇAO/P.KRNNEDY (930441-28/2025); 2024-12-30 UASG 183023 INST.NAC.DE METROLOGIA QUALIDADE E TECNOLOGIA (183023-98/2025).
Tenders with no signal (misses): [pncp:00059311000126-1-000435/2026](https://pncp.gov.br/app/editais/00059311000126/2026/435) 2026-11-27; [pncp:00059311000126-1-000433/2026](https://pncp.gov.br/app/editais/00059311000126/2026/433) 2026-11-27; [pncp:00394429000100-1-003185/2026](https://pncp.gov.br/app/editais/00394429000100/2026/3185) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2024-01-02 to 2026-11-27; plus lab/corpus_extra/w4pw-br-compras-2025.jsonl (161052 tenders). Thresholds: lab/bench.py, top of file.
