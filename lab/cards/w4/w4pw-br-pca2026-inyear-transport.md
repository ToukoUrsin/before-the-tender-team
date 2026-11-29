# PARTIAL: Brazil: PCA 2026 line added inside the plan year -> tender, transport

**Idea.** Brazilian law (Lei 14.133/2021 art. 12 VII) makes public bodies publish next year's purchase plan line by line on PNCP; each line names the object, the value and the wanted date before the tender exists.
**Rule.** If a buying unit adds a future purchase for vehicles or transport worth more than BRL 62,725.59 (the 2025 limit for buying without a tender) to its annual plan (PCA) after the plan year has begun, expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 180 days of the day the line was published.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** PNCP, Plano de Contratacoes Anual 2026 (item API)

**Verdict: PARTIAL.** fails: hit rate (5.5%, 95% interval 4.1% to 7.4% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 1.40 (95% interval 0.89 to 2.23) over a baseline of 3.9%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2026-05-21: before 6.2% (34 of 549), after 3.6% (7 of 193))

| | |
|---|---|
| Signals | 950 in the file, 742 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 5.5%: 41 of 742 (95% interval 4.1% to 7.4%) |
| Baseline 1: same organisations, random days away from the signal's own window | 3.9% (organisation level; after the signal: 5.5%; n=742) |
| Baseline 2: matched organisations without the signal | 0.6% (469 control organisations) |
| Same organisations, same length of time just before the signal | 5.7% |
| Lift over random days | 1.40 (95% interval 0.89 to 2.23) |
| Lift over matched organisations | 8.83 (95% interval 3.42 to 22.80) |
| Lead time (signal to tender) | median 96.0 days; middle half 37.0 to 139.0; 80% at least 30 days ahead (n=41) |
| Real tenders in scope | 10304; caught 68 (0.7%); missed 10236 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender after the plan line
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 812 | 3.5% (28) | 0.4% (39 of 10304) | 1.52 |
| balanced | 180 | 742 | 5.5% (41) | 0.7% (68 of 10304) | 1.40 |
| wide | 270 | 16 | 0% (0) | 0.7% (74 of 10304) | 1.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 742 scoreable signals (need 30)
- FAIL **hit rate**: 5.5%, 95% interval 4.1% to 7.4% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.40 (95% interval 0.89 to 2.23) over a baseline of 3.9%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 8.83 (95% interval 3.42 to 22.80) over a baseline of 0.6%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 96.0 days (need 30)
- FAIL **holds after the cut date**: cut 2026-05-21: before 6.2% (34 of 549), after 3.6% (7 of 193)

## Leakage
- Signals with any linked tender: 69. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (2.4%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-05-21: before 6.2% (34 of 549), after 3.6% (7 of 193). Does not hold.

## Organisations
- 449 organisations in the signals, 428 found as buyers in the corpus (420 exact name, 0 by name inside name, 8 by key words, 0 by national id); 21 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2026-04-15: UASG 120006 MAER-GAPBR-GRUPAMENTO DE APOIO DE BRASILIA/DF, Contratação de empresa especializada na prestação de serviço de transporte internacional de bagagem | SERVIÇOS DE TRANSPORTE MARÍTIMO/COSTEIRO E TRANSOCEÂNICO (120006-278/2026). [source](https://pncp.gov.br/app/pca/00394429000100/2026#120006-278/2026)  
  **Predicted** If a buying unit adds a future purchase for vehicles or transport worth more than BRL 62,725.59 (the 2025 limit for buying without a tender) to its annual plan (PCA) after the plan year has begun, expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 180 days of the day the line was published. Window closes 2026-10-12.  
  **Happened** 2026-09-24, 162 days later: UASG 120006 MAER-GAPBR-GRUPAMENTO DE APOIO DE BRASILIA/DF, Contratação de empresa especializada na prestação de serviço de transporte internacional de bagagem desacompanhada, com seguro específico, porta a porta, de cidades no exterior para o Brasil. [pncp:00394429000100-1-002465/2026](https://pncp.gov.br/app/editais/00394429000100/2026/2465)
- **Saw** 2026-04-22: UASG 257028 DISTRITO SANIT.ESP.INDIGENA MEDIO PURUS AM, Aquisição de 1 Lancha tipo Expresso para atender o DSEI Médio Rio Purus | NAVIOS DE GUERRA E EMBARCACOES DE DESEMBARQUE (257028-116/2026). [source](https://pncp.gov.br/app/pca/00394544000185/2026#257028-116/2026)  
  **Predicted** If a buying unit adds a future purchase for vehicles or transport worth more than BRL 62,725.59 (the 2025 limit for buying without a tender) to its annual plan (PCA) after the plan year has begun, expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 180 days of the day the line was published. Window closes 2026-10-19.  
  **Happened** 2026-05-08, 16 days later: UASG 257028 DISTRITO SANIT.ESP.INDIGENA MEDIO PURUS AM, Aquisição de 1 Lancha tipo Expresso para atender o DSEI Médio Rio Purus. [pncp:00394544000185-1-000850/2026](https://pncp.gov.br/app/editais/00394544000185/2026/850)
- **Saw** 2026-04-30: UASG 153164 UNIVERSIDADE FEDERAL DE STA.MARIA/RS, Serviços de transporte rodoviário | SERVIÇOS DE TRANSPORTE RODOVIÁRIO (153164-39/2026). [source](https://pncp.gov.br/app/pca/95591764000105/2026#153164-39/2026)  
  **Predicted** If a buying unit adds a future purchase for vehicles or transport worth more than BRL 62,725.59 (the 2025 limit for buying without a tender) to its annual plan (PCA) after the plan year has begun, expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 180 days of the day the line was published. Window closes 2026-10-27.  
  **Happened** 2026-09-16, 139 days later: UASG 153164 UNIVERSIDADE FEDERAL DE STA.MARIA/RS, Registro de preços para prestação de serviços de transporte rodoviário de passageiros em vans, micro-ônibus e ônibus para deslocamentos em todo o território nacional dos servidores, alunos e colaboradores da UFSM, saindo dos campi de Frederico Westph. [pncp:95591764000105-1-000238/2026](https://pncp.gov.br/app/editais/95591764000105/2026/238)
- **Saw** 2026-05-09: UASG 180223 ESP-COM.POLIC.AREA METROP-9, aquisição de peças automotivas para o CPA/M-9 | EQUIPAMENTO E ACESSÓRIOS PARA VEÍCULOS, COMPONENTES DE FREIO, DIREÇÃO, EIXO, RODA E LAGARTA  DE  VEÍ (180223-1/2026). [source](https://pncp.gov.br/app/pca/46377800000127/2026#180223-1/2026)  
  **Predicted** If a buying unit adds a future purchase for vehicles or transport worth more than BRL 62,725.59 (the 2025 limit for buying without a tender) to its annual plan (PCA) after the plan year has begun, expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 180 days of the day the line was published. Window closes 2026-11-05.  
  **Happened** 2026-06-15, 37 days later: UASG 180223 ESP-COM.POLIC.AREA METROP-9, Aquisição de peças automotivas para manutenção rápida das viaturas da frota do CPAM/9 e subordinadas.. [pncp:46377800000127-1-002419/2026](https://pncp.gov.br/app/editais/46377800000127/2026/2419)
- **Saw** 2026-05-21: UASG 180120 ESP-DIVISAO DE TRANSPORTES, Aquisição de viaturas caracterizadas | VEÍCULOS SOBRE RODAS (180120-23/2026). [source](https://pncp.gov.br/app/pca/46377800000127/2026#180120-23/2026)  
  **Predicted** If a buying unit adds a future purchase for vehicles or transport worth more than BRL 62,725.59 (the 2025 limit for buying without a tender) to its annual plan (PCA) after the plan year has begun, expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 180 days of the day the line was published. Window closes 2026-11-17.  
  **Happened** 2026-08-25, 96 days later: UASG 180120 ESP-DIVISAO DE TRANSPORTES, Aquisição de viaturas caracterizadas tipo motocicletas Big Trail. [pncp:46377800000127-1-003591/2026](https://pncp.gov.br/app/editais/46377800000127/2026/3591)

Signals with no tender (false alarms): 2026-01-02 UASG 200108 PROCURAD.REGIONAL DO TRABALHO-18ª REGIÃO/GO (39068); 2026-05-08 UASG 180132 ESP-DELEG.SECC.POLICIA DE FRANCA (180132-4/2026); 2026-05-20 UASG 170347 SUPERINTENDêNCIA REG ADMINISTRAçãO DO MGI-RR (170347-1/2026).
Tenders with no signal (misses): [pncp:00394429000100-1-003185/2026](https://pncp.gov.br/app/editais/00394429000100/2026/3185) 2026-11-27; [pncp:00394429000100-1-003186/2026](https://pncp.gov.br/app/editais/00394429000100/2026/3186) 2026-11-27; [pncp:00394429000100-1-003187/2026](https://pncp.gov.br/app/editais/00394429000100/2026/3187) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2024-01-02 to 2026-11-27; plus lab/corpus_extra/w4pw-br-compras-2026.jsonl (228536 tenders). Thresholds: lab/bench.py, top of file.
