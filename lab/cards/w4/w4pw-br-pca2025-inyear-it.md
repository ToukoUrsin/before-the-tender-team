# PARTIAL: Brazil: PCA 2025 line added inside the plan year -> tender, it

**Idea.** Brazilian law (Lei 14.133/2021 art. 12 VII) makes public bodies publish next year's purchase plan line by line on PNCP; each line names the object, the value and the wanted date before the tender exists.
**Rule.** If a buying unit adds a future purchase for IT worth more than BRL 62,725.59 (the 2025 limit for buying without a tender) to its annual plan (PCA) after the plan year has begun, expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 180 days of the day the line was published.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** PNCP, Plano de Contratacoes Anual 2025 (item API)

**Verdict: PARTIAL.** fails: hit rate (6.2%, 95% interval 4.6% to 8.4% (lower end must reach 10%))

| | |
|---|---|
| Signals | 633 in the file, 624 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 6.2%: 39 of 624 (95% interval 4.6% to 8.4%) |
| Baseline 1: same organisations, random days away from the signal's own window | 1.7% (organisation level; after the signal: 6.2%; n=624) |
| Baseline 2: matched organisations without the signal | 0.4% (274 control organisations) |
| Same organisations, same length of time just before the signal | 1.4% |
| Lift over random days | 3.62 (95% interval 1.87 to 7.02) |
| Lift over matched organisations | 13.62 (95% interval 4.15 to 44.65) |
| Lead time (signal to tender) | median 74.0 days; middle half 25.0 to 119.0; 69% at least 30 days ahead (n=39) |
| Real tenders in scope | 5647; caught 52 (0.9%); missed 5595 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender after the plan line
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 625 | 4.3% (27) | 0.5% (30 of 5647) | 3.61 |
| balanced | 180 | 624 | 6.2% (39) | 0.9% (52 of 5647) | 3.62 |
| wide | 365 | 561 | 8.6% (48) | 1.3% (72 of 5647) | 3.23 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 624 scoreable signals (need 30)
- FAIL **hit rate**: 6.2%, 95% interval 4.6% to 8.4% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 3.62 (95% interval 1.87 to 7.02) over a baseline of 1.7%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 13.62 (95% interval 4.15 to 44.65) over a baseline of 0.4%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 74.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-07-08: before 5.9% (26 of 438), after 7.0% (13 of 186)

## Leakage
- Signals with any linked tender: 56. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 4 (10%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-07-08: before 5.9% (26 of 438), after 7.0% (13 of 186). Holds.

## Organisations
- 153 organisations in the signals, 149 found as buyers in the corpus (148 exact name, 0 by name inside name, 1 by key words, 0 by national id); 4 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-02-13: UASG 158123 INST.FED.DE EDUC.,CIENC.E TEC.DO SUDESTE MG, REI - Impressão e Digitalização | OUTSOURCING DE IMPRESSÃO - MODALIDADE LOCAÇÃO DE EQUIPAMENTOMAIS PÁGINAS IMPRESSAS (158123-458/2025). [source](https://pncp.gov.br/app/pca/10723648000140/2025#158123-458/2025)  
  **Predicted** If a buying unit adds a future purchase for IT worth more than BRL 62,725.59 (the 2025 limit for buying without a tender) to its annual plan (PCA) after the plan year has begun, expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 180 days of the day the line was published. Window closes 2025-08-12.  
  **Happened** 2025-04-28, 74 days later: UASG 158123 INST.FED.DE EDUC.,CIENC.E TEC.DO SUDESTE MG, Contratação de serviço de outsourcing de impressão para atender as necessidades de impressão e digitalização de provas e gabaritos para os processos seletivos do IF Sudeste MG. [pncp:10723648000140-1-000181/2024](https://pncp.gov.br/app/editais/10723648000140/2024/181)
- **Saw** 2025-04-24: UASG 170607 CENTRO DE SERVIÇOS COMPARTILHADOS, S115 - Contratação de serviços de segurança da informação. Solução de Cyber Threat Intelligence (CTI | SERVIÇOS DE COMPUTAÇÃO EM NUVEM (170607-228/2025). [source](https://pncp.gov.br/app/pca/00489828000155/2025#170607-228/2025)  
  **Predicted** If a buying unit adds a future purchase for IT worth more than BRL 62,725.59 (the 2025 limit for buying without a tender) to its annual plan (PCA) after the plan year has begun, expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 180 days of the day the line was published. Window closes 2025-10-21.  
  **Happened** 2025-08-20, 118 days later: UASG 170607 CENTRO DE SERVIÇOS COMPARTILHADOS, Contratação de solução de Inteligência de Ameaças Cibernéticas (Cyber Threat Intelligence-CTI) para o Departamento de Privacidade e Segurança da Informação da Secretaria de Governo Digital do Ministério da Gestão e da Inovação em Serviços Públicos, i. [pncp:00489828000155-1-000475/2025](https://pncp.gov.br/app/editais/00489828000155/2025/475)
- **Saw** 2025-06-25: UASG 200109 MJ-DPRF-DEPART.DE POL.RODOVIARIA FEDERAL/DF, serviços técnicos especializados na área de tecnologia da informação e comunicação (TIC) | SERVICOS PARA  A  INFRAESTRUTURA DE TECNOLOGIA DA INFORMAÇÃOE COMUNICAÇÃO (TIC),  NAO CLASSIFICADOS  (200109-225/2025). [source](https://pncp.gov.br/app/pca/00394494010441/2025#200109-225/2025)  
  **Predicted** If a buying unit adds a future purchase for IT worth more than BRL 62,725.59 (the 2025 limit for buying without a tender) to its annual plan (PCA) after the plan year has begun, expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 180 days of the day the line was published. Window closes 2025-12-22.  
  **Happened** 2025-12-03, 161 days later: UASG 200109 MJ-DPRF-DEPART.DE POL.RODOVIARIA FEDERAL/DF, Equipamentos de tecnologia da informação e comunicação, com o objetivo de atender às demandas do Projeto Estratégico "ALERTA BRASIL 5.0" e às necessidades das unidades administrativas e operacionais da Polícia Rodoviária Federal,. [pncp:00394494010441-1-000735/2025](https://pncp.gov.br/app/editais/00394494010441/2025/735)
- **Saw** 2025-10-09: UASG 120633 GRUPAMENTO DE APOIO DE SÃO PAULO, Aquisição de Software para máquinas CNC | SERVIÇOS ESPECIALIZADOS DE INSTALAÇÃO, TRANSIÇÃO, CONFIGURA-ÇÃO / CUSTOMIZAÇÃO DE SOFTWARE (120633-414/2025). [source](https://pncp.gov.br/app/pca/00394429000100/2025#120633-414/2025)  
  **Predicted** If a buying unit adds a future purchase for IT worth more than BRL 62,725.59 (the 2025 limit for buying without a tender) to its annual plan (PCA) after the plan year has begun, expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 180 days of the day the line was published. Window closes 2026-04-07.  
  **Happened** 2025-10-30, 21 days later: UASG 120633 GRUPAMENTO DE APOIO DE SÃO PAULO, Contratação de serviço de instalação, parametrização e treinamento de software CAD (Desenho Assistido por Computador) e CAM (Manufatura Assistida por Computador), incluindo aquisição de licença para uso perpétuo, e desenvolvimento e instalação de pós. [pncp:00394429000100-1-003247/2025](https://pncp.gov.br/app/editais/00394429000100/2025/3247)
- **Saw** 2025-12-10: UASG 925814 TRIBUNAL DE JUSTIÇA DO ESTADO DE TOCANTINS, Aquisição de monitor de vídeo | Equipamentos e Material permanente (ITEM-5-756). [source](https://pncp.gov.br/app/pca/25053190000136/2025#item-5-756)  
  **Predicted** If a buying unit adds a future purchase for IT worth more than BRL 62,725.59 (the 2025 limit for buying without a tender) to its annual plan (PCA) after the plan year has begun, expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 180 days of the day the line was published. Window closes 2026-06-08.  
  **Happened** 2025-12-15, 5 days later: UASG 925814 TRIBUNAL DE JUSTIÇA DO ESTADO DE TOCANTINS, Contratação de empresa especializada para a prestação de serviços continuados de segurança eletrônica com fornecimento por meio de locação de sistemas integrados de controle de acesso (SCA) e vídeo-monitoramento por circuito fechado de televisão (CFT. [pncp:25053190000136-1-000386/2025](https://pncp.gov.br/app/editais/25053190000136/2025/386)

Signals with no tender (false alarms): 2025-01-16 UASG 170010 MF-SRF-SECRETARIA DA RECEITA FEDERAL/DF (170010-155/2025); 2025-04-22 UASG 170011 SECRETARIA DO PATRIMONIO DA UNIAO (170011-16/2025); 2025-06-25 UASG 200406 DIRETORIA TECNICO-CIENTIFICA/DPF (200406-303/2025).
Tenders with no signal (misses): [pncp:00394429000100-1-003186/2026](https://pncp.gov.br/app/editais/00394429000100/2026/3186) 2026-11-27; [pncp:00394429000100-1-003187/2026](https://pncp.gov.br/app/editais/00394429000100/2026/3187) 2026-11-27; [pncp:00394429000100-1-003192/2026](https://pncp.gov.br/app/editais/00394429000100/2026/3192) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2024-01-02 to 2026-11-27; plus lab/corpus_extra/w4pw-br-compras-2025.jsonl (161052 tenders). Thresholds: lab/bench.py, top of file.
