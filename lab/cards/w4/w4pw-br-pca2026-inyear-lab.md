# PARTIAL: Brazil: PCA 2026 line added inside the plan year -> tender, lab

**Idea.** Brazilian law (Lei 14.133/2021 art. 12 VII) makes public bodies publish next year's purchase plan line by line on PNCP; each line names the object, the value and the wanted date before the tender exists.
**Rule.** If a buying unit adds a future purchase for laboratory goods worth more than BRL 62,725.59 (the 2025 limit for buying without a tender) to its annual plan (PCA) after the plan year has begun, expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 180 days of the day the line was published.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** PNCP, Plano de Contratacoes Anual 2026 (item API)

**Verdict: PARTIAL.** fails: hit rate (8.4%, 95% interval 6.8% to 10% (lower end must reach 10%))

| | |
|---|---|
| Signals | 1195 in the file, 949 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 8.4%: 80 of 949 (95% interval 6.8% to 10%) |
| Baseline 1: same organisations, random days away from the signal's own window | 4.7% (organisation level; after the signal: 8.4%; n=949) |
| Baseline 2: matched organisations without the signal | 0.2% (429 control organisations) |
| Same organisations, same length of time just before the signal | 5.1% |
| Lift over random days | 1.79 (95% interval 1.26 to 2.55) |
| Lift over matched organisations | 38.33 (95% interval 9.77 to 150.42) |
| Lead time (signal to tender) | median 85.5 days; middle half 50.2 to 142.0; 81% at least 30 days ahead (n=80) |
| Real tenders in scope | 10178; caught 100 (1.0%); missed 10078 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender after the plan line
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 1070 | 4.7% (50) | 0.5% (56 of 10178) | 1.85 |
| balanced | 180 | 949 | 8.4% (80) | 1.0% (100 of 10178) | 1.79 |
| wide | 270 | 1 | 0% (0) | 1.1% (109 of 10178) | 1.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 949 scoreable signals (need 30)
- FAIL **hit rate**: 8.4%, 95% interval 6.8% to 10% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 1.79 (95% interval 1.26 to 2.55) over a baseline of 4.7%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 38.33 (95% interval 9.77 to 150.42) over a baseline of 0.2%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 85.5 days (need 30)
- PASS **holds after the cut date**: cut 2026-05-20: before 7.4% (51 of 689), after 11% (29 of 260)

## Leakage
- Signals with any linked tender: 106. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 2 (2.5%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-05-20: before 7.4% (51 of 689), after 11% (29 of 260). Holds.

## Organisations
- 259 organisations in the signals, 245 found as buyers in the corpus (240 exact name, 0 by name inside name, 5 by key words, 0 by national id); 14 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2026-05-02: UASG 120629 GRUPAMENTO DE APOIO DE CANOAS, Aquisição de materiais químico laboratoriais de microbiologia em proveito do HACO. | EQUIPAMENTOS E ARTIGOS DE LABORATÓRIO (120629-31/2026). [source](https://pncp.gov.br/app/pca/00394429000100/2026#120629-31/2026)  
  **Predicted** If a buying unit adds a future purchase for laboratory goods worth more than BRL 62,725.59 (the 2025 limit for buying without a tender) to its annual plan (PCA) after the plan year has begun, expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 180 days of the day the line was published. Window closes 2026-10-29.  
  **Happened** 2026-06-19, 48 days later: UASG 120629 GRUPAMENTO DE APOIO DE CANOAS, Aquisicao de materiais quimico laboratoriais de microbiologia em proveito do Hospital de Aeronautica de Canoas (HACO).. [pncp:00394429000100-1-001389/2026](https://pncp.gov.br/app/editais/00394429000100/2026/1389)
- **Saw** 2026-05-02: UASG 120629 GRUPAMENTO DE APOIO DE CANOAS, Registro de Preços para aquisição de equipamentos laboratoriais para o HACO. | EQUIPAMENTOS E ARTIGOS DE LABORATÓRIO (120629-30/2026). [source](https://pncp.gov.br/app/pca/00394429000100/2026#120629-30/2026)  
  **Predicted** If a buying unit adds a future purchase for laboratory goods worth more than BRL 62,725.59 (the 2025 limit for buying without a tender) to its annual plan (PCA) after the plan year has begun, expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 180 days of the day the line was published. Window closes 2026-10-29.  
  **Happened** 2026-09-21, 142 days later: UASG 120629 GRUPAMENTO DE APOIO DE CANOAS, Aquisição de insumos para equipamentos laboratoriais em proveito do Hospital de Aeronáutica de Canoas (HACO).. [pncp:00394429000100-1-002407/2026](https://pncp.gov.br/app/editais/00394429000100/2026/2407)
- **Saw** 2026-05-10: UASG 090172 ESP-CONJUNTO HOSPITALAR DO MANDAQUI-CHM, Aquisição KIT COLETA SECREÇÃO, | SUBSTÂNCIAS PARA DIAGNÓSTICO "IN VITRO",  REAGENTES,  CONJUNTOS E JOGOS PARA TESTE (90172-79/2026). [source](https://pncp.gov.br/app/pca/46374500000194/2026#90172-79/2026)  
  **Predicted** If a buying unit adds a future purchase for laboratory goods worth more than BRL 62,725.59 (the 2025 limit for buying without a tender) to its annual plan (PCA) after the plan year has begun, expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 180 days of the day the line was published. Window closes 2026-11-06.  
  **Happened** 2026-10-15, 158 days later: UASG 090172 ESP-CONJUNTO HOSPITALAR DO MANDAQUI-CHM, AQUISIÇÃO DE KIT SONDAGEM VESICAL E COLETA DE SECREÇÃO SISTEMA FECHADO. [pncp:46374500000194-1-008653/2026](https://pncp.gov.br/app/editais/46374500000194/2026/8653)
- **Saw** 2026-05-19: UASG 250103 HOSPITAL GERAL DE IPANEMA, Aquisição de material para os processos de esterilização | SUBSTÂNCIAS PARA DIAGNÓSTICO "IN VITRO",  REAGENTES,  CONJUNTOS E JOGOS PARA TESTE (250103-286/2026). [source](https://pncp.gov.br/app/pca/00394544000185/2026#250103-286/2026)  
  **Predicted** If a buying unit adds a future purchase for laboratory goods worth more than BRL 62,725.59 (the 2025 limit for buying without a tender) to its annual plan (PCA) after the plan year has begun, expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 180 days of the day the line was published. Window closes 2026-11-15.  
  **Happened** 2026-06-03, 15 days later: UASG 250103 HOSPITAL GERAL DE IPANEMA, Reaproveitamento dos autos para aquisição de consumíveis para o suporte ao desenvolvimento dos processos de esterilização por vapor de peróxido de hidrogênio (baixa temperatura), fracassado no Pregão eletrônico nº 90080/2025 - para o exercício de 202. [pncp:00394544000185-1-001085/2026](https://pncp.gov.br/app/editais/00394544000185/2026/1085)
- **Saw** 2026-05-21: UASG 250059 INSTITUTO NACIONAL DE CARDIOLOGIA, MATERIAIS DE LABORATÓRIO - MICROBIOLOGIA - ANTIBIOGRAMA - DFD 363 | SUBSTÂNCIAS PARA DIAGNÓSTICO "IN VITRO",  REAGENTES,  CONJUNTOS E JOGOS PARA TESTE (250059-284/2026). [source](https://pncp.gov.br/app/pca/00394544000185/2026#250059-284/2026)  
  **Predicted** If a buying unit adds a future purchase for laboratory goods worth more than BRL 62,725.59 (the 2025 limit for buying without a tender) to its annual plan (PCA) after the plan year has begun, expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 180 days of the day the line was published. Window closes 2026-11-17.  
  **Happened** 2026-08-11, 82 days later: UASG 250059 INSTITUTO NACIONAL DE CARDIOLOGIA, MATERIAIS DE LABORATÓRIO - MICROBIOLOGIA - ANTIBIOGRAMA. [pncp:00394544000185-1-001641/2026](https://pncp.gov.br/app/editais/00394544000185/2026/1641)

Signals with no tender (false alarms): 2026-01-22 UASG 261100 POLÍCIA MILITAR DO ESTADO DO RIO DE JANEIRO (ITEM-4-10057); 2026-05-03 UASG 183039 SUPERINTENDENCIA DO INMETRO NO ESTADO DO RS (183039-25/2026); 2026-05-18 UASG 200406 DIRETORIA TECNICO-CIENTIFICA/DPF (200406-252/2026).
Tenders with no signal (misses): [pncp:00394429000100-1-003185/2026](https://pncp.gov.br/app/editais/00394429000100/2026/3185) 2026-11-27; [pncp:00394429000100-1-003186/2026](https://pncp.gov.br/app/editais/00394429000100/2026/3186) 2026-11-27; [pncp:00394429000100-1-003187/2026](https://pncp.gov.br/app/editais/00394429000100/2026/3187) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2024-01-02 to 2026-11-27; plus lab/corpus_extra/w4pw-br-compras-2026.jsonl (228536 tenders). Thresholds: lab/bench.py, top of file.
