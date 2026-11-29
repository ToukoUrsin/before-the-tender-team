# PARTIAL: Brazil: PCA 2026 line added inside the plan year -> tender

**Idea.** Brazilian law (Lei 14.133/2021 art. 12 VII) makes public bodies publish next year's purchase plan line by line on PNCP; each line names the object, the value and the wanted date before the tender exists.
**Rule.** If a buying unit adds a future purchase worth more than BRL 62,725.59 (the 2025 limit for buying without a tender) to its annual plan (PCA) after the plan year has begun, expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 180 days of the day the line was published.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** PNCP, Plano de Contratacoes Anual 2026 (item API)

**Verdict: PARTIAL.** fails: hit rate (7.2%, 95% interval 6.9% to 7.5% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 1.43 (95% interval 1.34 to 1.53) over a baseline of 5.0%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 40250 in the file, 29769 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 7.2%: 2146 of 29769 (95% interval 6.9% to 7.5%) |
| Baseline 1: same organisations, random days away from the signal's own window | 5.0% (organisation level; after the signal: 7.2%; n=28672) |
| Baseline 2: matched organisations without the signal | 0.5% (309 control organisations) |
| Same organisations, same length of time just before the signal | 5.8% |
| Lift over random days | 1.43 (95% interval 1.34 to 1.53) |
| Lift over matched organisations | 13.53 (95% interval 11.52 to 15.88) |
| Lead time (signal to tender) | median 81.0 days; middle half 35.0 to 125.0; 78% at least 30 days ahead (n=2146) |
| Real tenders in scope | 20857; caught 2941 (14%); missed 17916 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender after the plan line
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 32770 | 4.9% (1608) | 8.6% (1785 of 20857) | 1.70 |
| balanced | 180 | 29769 | 7.2% (2146) | 14% (2941 of 20857) | 1.43 |
| wide | 270 | 463 | 2.2% (10) | 15% (3198 of 20857) | 0.94 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 29769 scoreable signals (need 30)
- FAIL **hit rate**: 7.2%, 95% interval 6.9% to 7.5% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.43 (95% interval 1.34 to 1.53) over a baseline of 5.0%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 13.53 (95% interval 11.52 to 15.88) over a baseline of 0.5%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 81.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-05-18: before 7.1% (1512 of 21150), after 7.4% (634 of 8619)

## Leakage
- Signals with any linked tender: 3190. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 116 (5.4%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-05-18: before 7.1% (1512 of 21150), after 7.4% (634 of 8619). Holds.

## Organisations
- 1139 organisations in the signals, 1031 found as buyers in the corpus (984 exact name, 0 by name inside name, 47 by key words, 0 by national id); 108 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2026-05-01: UASG 158277 INST.FED.BAIANO/CAMPUS SANTA INES, Materiais de pintura predial | PINCEL PARA ARTISTAS E PINTORES, TINTAS, VERNIZES E PRODUTOS CORRELATOS (158277-21/2026). [source](https://pncp.gov.br/app/pca/10724903000179/2026#158277-21/2026)  
  **Predicted** If a buying unit adds a future purchase worth more than BRL 62,725.59 (the 2025 limit for buying without a tender) to its annual plan (PCA) after the plan year has begun, expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 180 days of the day the line was published. Window closes 2026-10-28.  
  **Happened** 2026-09-03, 125 days later: UASG 158277 INST.FED.BAIANO/CAMPUS SANTA INES, Registro de preço para eventual aquisição de materiais de pintura para atender as demandas de manutenção e conservação das instalações prediais do IF Baiano - Campus Santa Inês. [pncp:10724903000179-1-000180/2026](https://pncp.gov.br/app/editais/10724903000179/2026/180)
- **Saw** 2026-05-01: UASG 120631 BASE AEREA DE NATAL - BANT, LOCAÇÃO DE EQUIPAMENTO ANALISADOR DE BIOQUÍMICA CLÍNICA E FORNECIMENTO DE REAGENTES | INSTRUMENTOS, EQUIPAMENTOS E SUPRIMENTOS MÉDICOS  E  CIRÚRGICOS (120631-33/2026). [source](https://pncp.gov.br/app/pca/00394429000100/2026#120631-33/2026)  
  **Predicted** If a buying unit adds a future purchase worth more than BRL 62,725.59 (the 2025 limit for buying without a tender) to its annual plan (PCA) after the plan year has begun, expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 180 days of the day the line was published. Window closes 2026-10-28.  
  **Happened** 2026-10-01, 153 days later: UASG 120631 BASE AEREA DE NATAL - BANT, LOCAÇÃO DE EQUIPAMENTO ANALISADOR DE BIOQUÍMICA CLÍNICA E FORNECIMENTO DE REAGENTES. [pncp:00394429000100-1-002528/2026](https://pncp.gov.br/app/editais/00394429000100/2026/2528)
- **Saw** 2026-05-07: UASG 090165 ESP-COMPLEXO HOSP.DO JUQUERY, EM FRANCO ROCHA, Aquisição de materiais de enfermagem (Compressa Cirurgica) 4t | MATERIAIS CIRÚRGICOS PARA CURATIVOS (90165-71/2026). [source](https://pncp.gov.br/app/pca/46374500000194/2026#90165-71/2026)  
  **Predicted** If a buying unit adds a future purchase worth more than BRL 62,725.59 (the 2025 limit for buying without a tender) to its annual plan (PCA) after the plan year has begun, expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 180 days of the day the line was published. Window closes 2026-11-03.  
  **Happened** 2026-06-11, 35 days later: UASG 090165 ESP-COMPLEXO HOSP.DO JUQUERY, EM FRANCO ROCHA, Aquisição de materiais de enfermagem(Compressas Cirúrgicas). [pncp:46374500000194-1-004525/2026](https://pncp.gov.br/app/editais/46374500000194/2026/4525)
- **Saw** 2026-05-15: UASG 380270 ESP-PENIT. FEMININA DE VOTORANTIM, Aquisição de gêneros alimentícios hortifrutigranjeiros | FRUTAS, VERDURAS E LEGUMES, CONDIMENTOS E PRODUTOS CORRELATOS (380270-62/2026). [source](https://pncp.gov.br/app/pca/96291141000180/2026#380270-62/2026)  
  **Predicted** If a buying unit adds a future purchase worth more than BRL 62,725.59 (the 2025 limit for buying without a tender) to its annual plan (PCA) after the plan year has begun, expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 180 days of the day the line was published. Window closes 2026-11-11.  
  **Happened** 2026-08-04, 81 days later: UASG 380270 ESP-PENIT. FEMININA DE VOTORANTIM, Aquisição de gêneros alimentícios hortifrutigranjeiros - Setembro a Dezembro 2026. [pncp:96291141000180-1-004781/2026](https://pncp.gov.br/app/editais/96291141000180/2026/4781)
- **Saw** 2026-05-21: UASG 120016 GRUPAMENTO DE APOIO DE SÃO JOSÉ DOS CAMPOS, Manutenção/calibração de equipamentos dos laboratórios do IAE. | SERVIÇOS DE REPARO DE OUTROS BENS (120016-780/2026). [source](https://pncp.gov.br/app/pca/00394429000100/2026#120016-780/2026)  
  **Predicted** If a buying unit adds a future purchase worth more than BRL 62,725.59 (the 2025 limit for buying without a tender) to its annual plan (PCA) after the plan year has begun, expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 180 days of the day the line was published. Window closes 2026-11-17.  
  **Happened** 2026-06-02, 12 days later: UASG 120016 GRUPAMENTO DE APOIO DE SÃO JOSÉ DOS CAMPOS, Contratação de empresa especializada para realização de manutenção preventiva e calibração para os equipamentos dos laboratórios da Divisão de Materiais (AMR) do Instituto de Aeronáutica e Espaço (IAE), conforme condições e exigências estabelecidas n. [pncp:00394429000100-1-001213/2026](https://pncp.gov.br/app/editais/00394429000100/2026/1213)

Signals with no tender (false alarms): 2026-01-02 UASG 200036 PROCURADORIA REG.DO TRABALHO 3A. REGIAO - MG (35363); 2026-05-06 UASG 180182 ESP-DIRETORIA DE PESSOAL (180182-3/2026); 2026-05-13 UASG 380265 ESP-PENITENCIARIA DE TAQUARITUBA (380265-34/2026).
Tenders with no signal (misses): [pncp:00394429000100-1-003185/2026](https://pncp.gov.br/app/editais/00394429000100/2026/3185) 2026-11-27; [pncp:00394429000100-1-003186/2026](https://pncp.gov.br/app/editais/00394429000100/2026/3186) 2026-11-27; [pncp:00394429000100-1-003187/2026](https://pncp.gov.br/app/editais/00394429000100/2026/3187) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2024-01-02 to 2026-11-27; plus lab/corpus_extra/w4pw-br-compras-2026.jsonl (228536 tenders). Thresholds: lab/bench.py, top of file.
