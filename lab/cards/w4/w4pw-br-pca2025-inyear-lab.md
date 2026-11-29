# PARTIAL: Brazil: PCA 2025 line added inside the plan year -> tender, lab

**Idea.** Brazilian law (Lei 14.133/2021 art. 12 VII) makes public bodies publish next year's purchase plan line by line on PNCP; each line names the object, the value and the wanted date before the tender exists.
**Rule.** If a buying unit adds a future purchase for laboratory goods worth more than BRL 62,725.59 (the 2025 limit for buying without a tender) to its annual plan (PCA) after the plan year has begun, expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 180 days of the day the line was published.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** PNCP, Plano de Contratacoes Anual 2025 (item API)

**Verdict: PARTIAL.** fails: hit rate (11%, 95% interval 6.7% to 18% (lower end must reach 10%))

| | |
|---|---|
| Signals | 117 in the file, 116 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 11%: 13 of 116 (95% interval 6.7% to 18%) |
| Baseline 1: same organisations, random days away from the signal's own window | 1.2% (organisation level; after the signal: 11%; n=116) |
| Baseline 2: matched organisations without the signal | 0% (164 control organisations) |
| Same organisations, same length of time just before the signal | 2.6% |
| Lift over random days | 7.00 (95% interval 1.58 to 30.94) |
| Lift over matched organisations | 27.00 (95% interval 1.62 to 448.95) |
| Lead time (signal to tender) | median 74.0 days; middle half 36.0 to 126.0; 77% at least 30 days ahead (n=13) |
| Real tenders in scope | 2757; caught 15 (0.5%); missed 2742 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender after the plan line
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 116 | 6.0% (7) | 0.3% (8 of 2757) | 4.51 |
| balanced | 180 | 116 | 11% (13) | 0.5% (15 of 2757) | 7.00 |
| wide | 365 | 110 | 14% (15) | 0.7% (20 of 2757) | 3.63 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 116 scoreable signals (need 30)
- FAIL **hit rate**: 11%, 95% interval 6.7% to 18% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 7.00 (95% interval 1.58 to 30.94) over a baseline of 1.2%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 27.00 (95% interval 1.62 to 448.95) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 74.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-08-22: before 9.9% (8 of 81), after 14% (5 of 35)

## Leakage
- Signals with any linked tender: 16. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-08-22: before 9.9% (8 of 81), after 14% (5 of 35). Holds.

## Organisations
- 49 organisations in the signals, 48 found as buyers in the corpus (48 exact name, 0 by name inside name, 0 by key words, 0 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-06-25: UASG 130058 LABORATÓRIO FEDERAL DE DEFESA AGROPECUÁRIA, Aquisição de insumos das categorias "EPIs" | EQUIPAMENTOS E ARTIGOS DE LABORATÓRIO (130058-150/2025). [source](https://pncp.gov.br/app/pca/00396895000125/2025#130058-150/2025)  
  **Predicted** If a buying unit adds a future purchase for laboratory goods worth more than BRL 62,725.59 (the 2025 limit for buying without a tender) to its annual plan (PCA) after the plan year has begun, expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 180 days of the day the line was published. Window closes 2025-12-22.  
  **Happened** 2025-10-29, 126 days later: UASG 130058 LABORATÓRIO FEDERAL DE DEFESA AGROPECUÁRIA, Aquisição de insumos das categorias "EPIs", proveito dos laboratórios do LFDA-MG.. [pncp:00396895000125-1-000524/2025](https://pncp.gov.br/app/editais/00396895000125/2025/524)
- **Saw** 2025-06-26: UASG 120071 CENTRO LOGISTICO DA AERONAUTICA, AQUISIÇÃO DE MATERIAIS DE CONSUMO DE LABORATÓRIO DE PAVIMENTAÇÃO | EQUIPAMENTOS E ARTIGOS DE LABORATÓRIO, EQUIPAMENTOS PARA TESTES DE PROPRIEDADES FÍSICAS (120071-234/2025). [source](https://pncp.gov.br/app/pca/00394429000100/2025#120071-234/2025)  
  **Predicted** If a buying unit adds a future purchase for laboratory goods worth more than BRL 62,725.59 (the 2025 limit for buying without a tender) to its annual plan (PCA) after the plan year has begun, expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 180 days of the day the line was published. Window closes 2025-12-23.  
  **Happened** 2025-11-03, 130 days later: UASG 120071 CENTRO LOGISTICO DA AERONAUTICA, Aquisição de materiais de consumo de Laboratório de Pavimentação para o Centro de Estudos e Projetos de Engenharia da Aeronáutica. [pncp:00394429000100-1-003321/2025](https://pncp.gov.br/app/editais/00394429000100/2025/3321)
- **Saw** 2025-08-21: UASG 130067 SUPERINTENDENCIA FED DE AGRIC DO EST DE SP, Compra de equipamentos e insumos | EQUIPAMENTOS E ARTIGOS DE LABORATÓRIO, EQUIPAMENTO PARA REFRIGERAÇÃO (130067-36/2025). [source](https://pncp.gov.br/app/pca/00396895000125/2025#130067-36/2025)  
  **Predicted** If a buying unit adds a future purchase for laboratory goods worth more than BRL 62,725.59 (the 2025 limit for buying without a tender) to its annual plan (PCA) after the plan year has begun, expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 180 days of the day the line was published. Window closes 2026-02-17.  
  **Happened** 2025-09-26, 36 days later: UASG 130067 SUPERINTENDENCIA FED DE AGRIC DO EST DE SP, Contratação de empresa especializada em de serviços continuados de vigilância orgânica e segurança patrimonial armada, com disponibilização de mão de obra em regime de dedicação exclusiva, a serem prestados nas unidades da Superintendência de Agricul. [pncp:00396895000125-1-000470/2025](https://pncp.gov.br/app/editais/00396895000125/2025/470)
- **Saw** 2025-09-25: UASG 120630 GRUPAMENTO DE APOIO DE MANAUS, Aquisição de reagentes de bioquímica, coagulação e hematologia para o HAMN | SUBSTÂNCIAS PARA DIAGNÓSTICO "IN VITRO",  REAGENTES,  CONJUNTOS E JOGOS PARA TESTE (120630-250/2025). [source](https://pncp.gov.br/app/pca/00394429000100/2025#120630-250/2025)  
  **Predicted** If a buying unit adds a future purchase for laboratory goods worth more than BRL 62,725.59 (the 2025 limit for buying without a tender) to its annual plan (PCA) after the plan year has begun, expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 180 days of the day the line was published. Window closes 2026-03-24.  
  **Happened** 2025-12-08, 74 days later: UASG 120630 GRUPAMENTO DE APOIO DE MANAUS, Aquisição de reagentes de bioquímica, coagulação e hematologia, com disponibilização de equipamentos em regime de comodato, para atender às necessidades da Seção de Análises Clínicas (SANC) do Hospital de Aeronáutica de Manaus (HAMN). [pncp:00394429000100-1-003815/2025](https://pncp.gov.br/app/editais/00394429000100/2025/3815)
- **Saw** 2025-10-14: UASG 240129 CENTRO DE TEC. DA INFORMAçAO RENATO ARCHER, Equipamentos para laboratórios. | EQUIPAMENTOS E ARTIGOS DE LABORATÓRIO (240129-71/2025). [source](https://pncp.gov.br/app/pca/01263896000164/2025#240129-71/2025)  
  **Predicted** If a buying unit adds a future purchase for laboratory goods worth more than BRL 62,725.59 (the 2025 limit for buying without a tender) to its annual plan (PCA) after the plan year has begun, expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 180 days of the day the line was published. Window closes 2026-04-12.  
  **Happened** 2025-10-30, 16 days later: UASG 240129 CENTRO DE TEC. DA INFORMAçAO RENATO ARCHER, Aquisição de ferramentas para manutenção de rede de TIC e equipamentos para laboratórios.. [pncp:01263896000164-1-000834/2025](https://pncp.gov.br/app/editais/01263896000164/2025/834)

Signals with no tender (false alarms): 2025-01-24 UASG 130058 LABORATÓRIO FEDERAL DE DEFESA AGROPECUÁRIA (130058-115/2025); 2025-04-15 UASG 240106 INSTIT.NAC.DE PESQ.ESPACIAIS-S.J.CAMPOS - MCT (240106-155/2025); 2025-07-17 UASG 240106 INSTIT.NAC.DE PESQ.ESPACIAIS-S.J.CAMPOS - MCT (240106-220/2025).
Tenders with no signal (misses): [pncp:00394429000100-1-003186/2026](https://pncp.gov.br/app/editais/00394429000100/2026/3186) 2026-11-27; [pncp:00394429000100-1-003192/2026](https://pncp.gov.br/app/editais/00394429000100/2026/3192) 2026-11-27; [pncp:00394502000144-1-017722/2026](https://pncp.gov.br/app/editais/00394502000144/2026/17722) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2024-01-02 to 2026-11-27; plus lab/corpus_extra/w4pw-br-compras-2025.jsonl (161052 tenders). Thresholds: lab/bench.py, top of file.
