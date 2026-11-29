# PROVEN: Brazil: PCA 2025 line added inside the plan year -> tender

**Idea.** Brazilian law (Lei 14.133/2021 art. 12 VII) makes public bodies publish next year's purchase plan line by line on PNCP; each line names the object, the value and the wanted date before the tender exists.
**Rule.** If a buying unit adds a future purchase worth more than BRL 62,725.59 (the 2025 limit for buying without a tender) to its annual plan (PCA) after the plan year has begun, expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 180 days of the day the line was published.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** PNCP, Plano de Contratacoes Anual 2025 (item API)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 5922 in the file, 5823 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 11%: 639 of 5823 (95% interval 10% to 12%) |
| Baseline 1: same organisations, random days away from the signal's own window | 3.9% (organisation level; after the signal: 11%; n=5823) |
| Baseline 2: matched organisations without the signal | 0.5% (294 control organisations) |
| Same organisations, same length of time just before the signal | 4.2% |
| Lift over random days | 2.81 (95% interval 2.43 to 3.26) |
| Lift over matched organisations | 19.92 (95% interval 14.00 to 28.35) |
| Lead time (signal to tender) | median 60.0 days; middle half 24.5 to 104.0; 71% at least 30 days ahead (n=639) |
| Real tenders in scope | 9781; caught 716 (7.3%); missed 9065 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender after the plan line
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 5824 | 7.5% (437) | 4.9% (477 of 9781) | 3.18 |
| balanced | 180 | 5823 | 11% (639) | 7.3% (716 of 9781) | 2.81 |
| wide | 365 | 5375 | 15% (789) | 10% (1007 of 9781) | 2.37 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 5823 scoreable signals (need 30)
- PASS **hit rate**: 11%, 95% interval 10% to 12% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.81 (95% interval 2.43 to 3.26) over a baseline of 3.9%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 19.92 (95% interval 14.00 to 28.35) over a baseline of 0.5%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 60.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-08-04: before 10% (412 of 4079), after 13% (227 of 1744)

## Leakage
- Signals with any linked tender: 887. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 40 (6.3%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-08-04: before 10% (412 of 4079), after 13% (227 of 1744). Holds.

## Organisations
- 418 organisations in the signals, 411 found as buyers in the corpus (408 exact name, 0 by name inside name, 3 by key words, 0 by national id); 7 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-02-03: UASG 120001 GABINETE DO COMANDANTE DA AERONAUTICA, Aquisição de Revista Aerovisão para Força Aérea Brasileira | JORNAIS E PERIÓDICOS (120001-35/2025). [source](https://pncp.gov.br/app/pca/00394429000100/2025#120001-35/2025)  
  **Predicted** If a buying unit adds a future purchase worth more than BRL 62,725.59 (the 2025 limit for buying without a tender) to its annual plan (PCA) after the plan year has begun, expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 180 days of the day the line was published. Window closes 2025-08-02.  
  **Happened** 2025-06-30, 147 days later: UASG 120001 GABINETE DO COMANDANTE DA AERONAUTICA, Registro de Preços para aquisição de Revista Aerovisão da Força Aérea Brasileira para o ano de 2025, conforme temática definida pelo CENTRO DE COMUNICAÇÃO SOCIAL DA AERONÁUTICA, doravante denominado CECOMSAER.. [pncp:00394429000100-1-001378/2025](https://pncp.gov.br/app/editais/00394429000100/2025/1378)
- **Saw** 2025-03-11: UASG 194044 COORDENAÇÃO REGIONAL KAYAPÓ SUL DO PARÁ, Contratação de Serviços de Vigilância Armada | SERVIÇOS DE INVESTIGAÇÃO E SEGURANÇA (194044-9/2025). [source](https://pncp.gov.br/app/pca/00059311000126/2025#194044-9/2025)  
  **Predicted** If a buying unit adds a future purchase worth more than BRL 62,725.59 (the 2025 limit for buying without a tender) to its annual plan (PCA) after the plan year has begun, expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 180 days of the day the line was published. Window closes 2025-09-07.  
  **Happened** 2025-06-23, 104 days later: UASG 194044 COORDENAÇÃO REGIONAL KAYAPÓ SUL DO PARÁ, Contratação de serviço vigilância e segurança patrimonial armada, para atender às necessidades institucionais da Coordenação Regional Kayapó Sul do Pará, da Fundação Nacional dos Povos Indígenas - FUNAI, conforme condições e exigências estabelecidas . [pncp:00059311000126-1-000308/2025](https://pncp.gov.br/app/editais/00059311000126/2025/308)
- **Saw** 2025-10-14: UASG 787010 CENTRO DE INTENDÊNCIA DA MARINHA EM BRASÍLIA, Reforma e Adequação do Alojamento Feminino do 3ºBtlProtDefNBQR | TIPOS ESPECIAIS DE SERVIÇOS DE CONSTRUÇÃO (787010-120/2025). [source](https://pncp.gov.br/app/pca/00394502000144/2025#787010-120/2025)  
  **Predicted** If a buying unit adds a future purchase worth more than BRL 62,725.59 (the 2025 limit for buying without a tender) to its annual plan (PCA) after the plan year has begun, expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 180 days of the day the line was published. Window closes 2026-04-12.  
  **Happened** 2025-11-07, 24 days later: UASG 787010 CENTRO DE INTENDÊNCIA DA MARINHA EM BRASÍLIA, Contratação de serviços de engenharia para Reforma e Adequação do Alojamento Feminino do 3º Batalhão de Proteção e Defesa Nuclear, Biológica, Química e Radiológica (3ºBtlProtDefNBQR).. [pncp:00394502000144-1-011139/2025](https://pncp.gov.br/app/editais/00394502000144/2025/11139)
- **Saw** 2025-10-30: UASG 200356 SUPERINTENDENCIA REG.DEP.POLICIA FEDERAL - RJ, Contratação de serviços de mão de obra com dedicação exclusiva. | SERVIÇOS DE AGÊNCIAS DE EMPREGOS E FORNECIMENTO DE PESSOAL, OUTROS SERVIÇOS DE SUPORTE (200356-61/2025). [source](https://pncp.gov.br/app/pca/00394494000136/2025#200356-61/2025)  
  **Predicted** If a buying unit adds a future purchase worth more than BRL 62,725.59 (the 2025 limit for buying without a tender) to its annual plan (PCA) after the plan year has begun, expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 180 days of the day the line was published. Window closes 2026-04-28.  
  **Happened** 2025-12-29, 60 days later: UASG 200356 SUPERINTENDENCIA REG.DEP.POLICIA FEDERAL - RJ, Contratação de empresa especializada na prestação dos serviços contínuos de vigilância, operador de telemarketing, carregador, motorista, conferente, projetista de civil, elétrica e arquitetura, técnicos de química, contabilidade, obras civis, meio a. [pncp:00394494000136-1-001635/2025](https://pncp.gov.br/app/editais/00394494000136/2025/1635)
- **Saw** 2025-10-31: UASG 785810 CENTRO DE INTEND.DA MARINHA EM RIO GRANDE, Aquisição de material eletroeletrônico e mobiliario | EQUIPAMENTO DE AR CONDICIONADO, MOBILIÁRIO DOMÉSTICO (785810-112/2025). [source](https://pncp.gov.br/app/pca/00394502000144/2025#785810-112/2025)  
  **Predicted** If a buying unit adds a future purchase worth more than BRL 62,725.59 (the 2025 limit for buying without a tender) to its annual plan (PCA) after the plan year has begun, expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 180 days of the day the line was published. Window closes 2026-04-29.  
  **Happened** 2025-11-10, 10 days later: UASG 785810 CENTRO DE INTEND.DA MARINHA EM RIO GRANDE, Aquisição de material eletroeletrônico e mobiliário, nos termos da tabela anexa (Planilha de Especificações e Quantidades), conforme condições e exigências estabelecidas neste instrumento.. [pncp:00394502000144-1-011396/2025](https://pncp.gov.br/app/editais/00394502000144/2025/11396)

Signals with no tender (false alarms): 2025-01-02 UASG 158127 INST.FEDERAL DE EDUC.,CIENC.E TEC.FARROUPILHA (158127-89/2025); 2025-04-01 UASG 170011 SECRETARIA DO PATRIMONIO DA UNIAO (170011-4/2025); 2025-07-01 UASG 120016 GRUPAMENTO DE APOIO DE SÃO JOSÉ DOS CAMPOS (120016-881/2025).
Tenders with no signal (misses): [pncp:00394429000100-1-003185/2026](https://pncp.gov.br/app/editais/00394429000100/2026/3185) 2026-11-27; [pncp:00394429000100-1-003186/2026](https://pncp.gov.br/app/editais/00394429000100/2026/3186) 2026-11-27; [pncp:00394429000100-1-003187/2026](https://pncp.gov.br/app/editais/00394429000100/2026/3187) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2024-01-02 to 2026-11-27; plus lab/corpus_extra/w4pw-br-compras-2025.jsonl (161052 tenders). Thresholds: lab/bench.py, top of file.
