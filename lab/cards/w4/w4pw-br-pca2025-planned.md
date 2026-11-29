# PARTIAL: Brazil: PCA 2025 line above the direct-purchase limit -> tender around the desired date

**Idea.** Brazilian law (Lei 14.133/2021 art. 12 VII) makes public bodies publish next year's purchase plan line by line on PNCP; each line names the object, the value and the wanted date before the tender exists.
**Rule.** If a buying unit's annual plan (PCA) lists a future purchase worth more than the direct-purchase limit (BRL 62,725.59), expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words between 180 days before and 90 days after the line's desired date (dataDesejada).
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** PNCP, Plano de Contratacoes Anual 2025 (item API)

**Verdict: PARTIAL.** fails: hit rate (8.6%, 95% interval 8.2% to 9.1% (lower end must reach 10%))

| | |
|---|---|
| Signals | 15761 in the file, 15617 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 8.6%: 1351 of 15617 (95% interval 8.2% to 9.1%) |
| Baseline 1: same organisations, random days away from the signal's own window | 5.3% (organisation level; after the signal: 8.6%; n=13817) |
| Baseline 2: matched organisations without the signal | 0.7% (296 control organisations) |
| Same organisations, same length of time just before the signal | 5.5% |
| Lift over random days | 1.61 (95% interval 1.48 to 1.76) |
| Lift over matched organisations | 12.67 (95% interval 10.41 to 15.41) |
| Lead time (signal to tender) | median 182.0 days; middle half 64.0 to 382.5; 87% at least 30 days ahead (n=1351) |
| Real tenders in scope | 18314; caught 1463 (8.0%); missed 16851 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how many days after the desired date we still wait
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 0 | 15617 | 5.9% (921) | 5.4% (990 of 18314) | 1.58 |
| balanced | 90 | 15617 | 8.6% (1351) | 8.0% (1463 of 18314) | 1.61 |
| wide | 180 | 15617 | 10% (1598) | 10.0% (1824 of 18314) | 1.52 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 15617 scoreable signals (need 30)
- FAIL **hit rate**: 8.6%, 95% interval 8.2% to 9.1% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 1.61 (95% interval 1.48 to 1.76) over a baseline of 5.3%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 12.67 (95% interval 10.41 to 15.41) over a baseline of 0.7%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 182.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-03-10: before 7.8% (856 of 10937), after 11% (495 of 4680)

## Leakage
- Signals with any linked tender: 1882. Tender on or before the signal (and none after): 111. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 38 (2.8%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-03-10: before 7.8% (856 of 10937), after 11% (495 of 4680). Holds.

## Organisations
- 519 organisations in the signals, 510 found as buyers in the corpus (504 exact name, 0 by name inside name, 6 by key words, 0 by national id); 9 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-05-09: UASG 120195 CENTRO DE AQUISIÇÕES ESPECIFICAS, Aquisição de Material Permanente para a clínica de Cirurgia Geral do HFAG | INSTRUMENTOS, EQUIPAMENTOS E SUPRIMENTOS MÉDICOS  E  CIRÚRGICOS (120195-261/2025). [source](https://pncp.gov.br/app/pca/00394429000100/2025#120195-261/2025)  
  **Predicted** If a buying unit's annual plan (PCA) lists a future purchase worth more than the direct-purchase limit (BRL 62,725.59), expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words between 180 days before and 90 days after the line's desired date (dataDesejada). Window closes 2026-03-31.  
  **Happened** 2025-09-11, 490 days later: UASG 120195 CENTRO DE AQUISIÇÕES ESPECIFICAS, Aquisição de fios de sutura para Clínica de Cirurgia Cardíaca do Hospital de Força Aérea do Galeão (HFAG).. [pncp:00394429000100-1-002428/2025](https://pncp.gov.br/app/editais/00394429000100/2025/2428)
- **Saw** 2024-05-13: UASG 120645 GRUPAMENTO DE APOIO DO GALEÃO, AQUISIÇÃO DE UTENSÍLIOS DE RANCHO | LOUÇA E ARTIGOS DE MESA (120645-37/2025). [source](https://pncp.gov.br/app/pca/00394429000100/2025#120645-37/2025)  
  **Predicted** If a buying unit's annual plan (PCA) lists a future purchase worth more than the direct-purchase limit (BRL 62,725.59), expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words between 180 days before and 90 days after the line's desired date (dataDesejada). Window closes 2025-07-29.  
  **Happened** 2024-11-11, 182 days later: UASG 120645 GRUPAMENTO DE APOIO DO GALEÃO, Aquisicao de utensilios de rancho.. [pncp:00394429000100-1-002740/2024](https://pncp.gov.br/app/editais/00394429000100/2024/2740)
- **Saw** 2024-11-15: UASG 120624 BASE AÉREA DE ANÁPOLIS, MATERIAL DE HIGIENIZAÇÃO E LIMPEZA | COMPOSTOS E PREPARADOS PARA LIMPEZA E POLIMENTO, VASSOURAS, ESCOVAS, RODOS, ESPONJAS E ESFREGÕES (120624-156/2025). [source](https://pncp.gov.br/app/pca/00394429000100/2025#120624-156/2025)  
  **Predicted** If a buying unit's annual plan (PCA) lists a future purchase worth more than the direct-purchase limit (BRL 62,725.59), expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words between 180 days before and 90 days after the line's desired date (dataDesejada). Window closes 2025-12-04.  
  **Happened** 2025-12-02, 382 days later: UASG 120624 BASE AÉREA DE ANÁPOLIS, Registro de precos para eventual aquisicao de materiais de higienizacao e limpeza, a fim de atender as demandas da Base Aerea de Anapolis, conforme condicoes e exigencias estabelecidas neste Edital e seus anexos.. [pncp:00394429000100-1-003762/2025](https://pncp.gov.br/app/editais/00394429000100/2025/3762)
- **Saw** 2025-06-26: UASG 120195 CENTRO DE AQUISIÇÕES ESPECIFICAS, Aquisição de bate maca com instalação para o HFAG | INSTRUMENTOS, EQUIPAMENTOS E SUPRIMENTOS MÉDICOS  E  CIRÚRGICOS (120195-683/2025). [source](https://pncp.gov.br/app/pca/00394429000100/2025#120195-683/2025)  
  **Predicted** If a buying unit's annual plan (PCA) lists a future purchase worth more than the direct-purchase limit (BRL 62,725.59), expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words between 180 days before and 90 days after the line's desired date (dataDesejada). Window closes 2026-03-31.  
  **Happened** 2025-08-29, 64 days later: UASG 120195 CENTRO DE AQUISIÇÕES ESPECIFICAS, Aquisição de, mediante Registro de Preços, de bate maca com instalação para o Hospital de Força Aérea do Galeão (HFAG). [pncp:00394429000100-1-002248/2025](https://pncp.gov.br/app/editais/00394429000100/2025/2248)
- **Saw** 2025-10-23: UASG 120060 ACADEMIA DA FORCA AEREA, Aquisição de material de consumo e ferramentas, para utilização na manutenção e na restauração de ae | ITENS DIVERSOS (120060-269/2025). [source](https://pncp.gov.br/app/pca/00394429000100/2025#120060-269/2025)  
  **Predicted** If a buying unit's annual plan (PCA) lists a future purchase worth more than the direct-purchase limit (BRL 62,725.59), expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words between 180 days before and 90 days after the line's desired date (dataDesejada). Window closes 2026-03-30.  
  **Happened** 2025-11-13, 21 days later: UASG 120060 ACADEMIA DA FORCA AEREA, Aquisicao de material diversos e ferramentas, para utilizacao na manutencao e na restauracao de aeronaves historicas e demais itens de valor museologico.. [pncp:00394429000100-1-003545/2025](https://pncp.gov.br/app/editais/00394429000100/2025/3545)

Signals with no tender (false alarms): 2024-02-17 UASG 200392 SUPERINTENDENCIA REG.DEP.POLICIA FEDERAL - CE (200392-1/2025); 2024-05-15 UASG 120624 BASE AÉREA DE ANÁPOLIS (120624-23/2025); 2025-01-30 UASG 200398 SUPERINTENDENCIA REG.DEP.POLICIA FEDERAL- PE (200398-26/2025).
Tenders with no signal (misses): [pncp:00394429000100-1-003185/2026](https://pncp.gov.br/app/editais/00394429000100/2026/3185) 2026-11-27; [pncp:00394429000100-1-003186/2026](https://pncp.gov.br/app/editais/00394429000100/2026/3186) 2026-11-27; [pncp:00394429000100-1-003187/2026](https://pncp.gov.br/app/editais/00394429000100/2026/3187) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2024-01-02 to 2026-11-27; plus lab/corpus_extra/w4pw-br-compras-2025.jsonl (161052 tenders). Thresholds: lab/bench.py, top of file.
