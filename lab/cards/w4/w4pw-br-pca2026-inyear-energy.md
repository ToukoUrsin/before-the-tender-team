# PARTIAL: Brazil: PCA 2026 line added inside the plan year -> tender, energy

**Idea.** Brazilian law (Lei 14.133/2021 art. 12 VII) makes public bodies publish next year's purchase plan line by line on PNCP; each line names the object, the value and the wanted date before the tender exists.
**Rule.** If a buying unit adds a future purchase for electrical or energy goods or services worth more than BRL 62,725.59 (the 2025 limit for buying without a tender) to its annual plan (PCA) after the plan year has begun, expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 180 days of the day the line was published.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** PNCP, Plano de Contratacoes Anual 2026 (item API)

**Verdict: PARTIAL.** fails: hit rate (6.3%, 95% interval 4.7% to 8.3% (lower end must reach 10%))

| | |
|---|---|
| Signals | 851 in the file, 734 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 6.3%: 46 of 734 (95% interval 4.7% to 8.3%) |
| Baseline 1: same organisations, random days away from the signal's own window | 2.9% (organisation level; after the signal: 6.3%; n=734) |
| Baseline 2: matched organisations without the signal | 1.0% (446 control organisations) |
| Same organisations, same length of time just before the signal | 3.4% |
| Lift over random days | 2.17 (95% interval 1.31 to 3.58) |
| Lift over matched organisations | 6.04 (95% interval 2.84 to 12.86) |
| Lead time (signal to tender) | median 73.5 days; middle half 41.5 to 103.5; 85% at least 30 days ahead (n=46) |
| Real tenders in scope | 12653; caught 63 (0.5%); missed 12590 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender after the plan line
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 790 | 4.6% (36) | 0.3% (36 of 12653) | 2.82 |
| balanced | 180 | 734 | 6.3% (46) | 0.5% (63 of 12653) | 2.17 |
| wide | 270 | 8 | 0% (0) | 0.5% (69 of 12653) | 1.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 734 scoreable signals (need 30)
- FAIL **hit rate**: 6.3%, 95% interval 4.7% to 8.3% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.17 (95% interval 1.31 to 3.58) over a baseline of 2.9%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 6.04 (95% interval 2.84 to 12.86) over a baseline of 1.0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 73.5 days (need 30)
- PASS **holds after the cut date**: cut 2026-05-13: before 6.6% (34 of 515), after 5.5% (12 of 219)

## Leakage
- Signals with any linked tender: 61. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (2.2%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-05-13: before 6.6% (34 of 515), after 5.5% (12 of 219). Holds.

## Organisations
- 460 organisations in the signals, 447 found as buyers in the corpus (443 exact name, 0 by name inside name, 4 by key words, 0 by national id); 13 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2026-05-05: UASG 158155 INST.FED.DE EDUC.,CIENC.E TEC.DO R.G.DO NORTE, Contrato: fornecimento de energia elétrica/Reitoria | SERVIÇOS DE DISTRIBUIÇÃO DE ELETRICIDADE E DISTRIBUIÇÃO DE  GÁS ATRAVÉS DE TUBULAÇÃO (158155-32/2026). [source](https://pncp.gov.br/app/pca/10877412000168/2026#158155-32/2026)  
  **Predicted** If a buying unit adds a future purchase for electrical or energy goods or services worth more than BRL 62,725.59 (the 2025 limit for buying without a tender) to its annual plan (PCA) after the plan year has begun, expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 180 days of the day the line was published. Window closes 2026-11-01.  
  **Happened** 2026-07-17, 73 days later: UASG 158155 INST.FED.DE EDUC.,CIENC.E TEC.DO R.G.DO NORTE, Serviço de gestão independente de energia para apoio à fiscalização dos contratos de fornecimento de energia elétrica no ambiente de contratação livre.. [pncp:10877412000168-1-000131/2026](https://pncp.gov.br/app/editais/10877412000168/2026/131)
- **Saw** 2026-05-09: UASG 380222 ESP-CTO.DETEN.PROV.'AEVP RENATO G RODRIG" AME, GERENCIAMENTO DE COMBUSTIVEL - CDP AMERICANA | COMBUSTÍVEIS E PROPELENTES LÍQUIDOS À BASE DE PETRÓLEO (380222-101/2026). [source](https://pncp.gov.br/app/pca/96291141000180/2026#380222-101/2026)  
  **Predicted** If a buying unit adds a future purchase for electrical or energy goods or services worth more than BRL 62,725.59 (the 2025 limit for buying without a tender) to its annual plan (PCA) after the plan year has begun, expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 180 days of the day the line was published. Window closes 2026-11-05.  
  **Happened** 2026-10-16, 160 days later: UASG 380222 ESP-CTO.DETEN.PROV.'AEVP RENATO G RODRIG" AME, Contratação de gerenciamento do abastecimento de combustíveis para os veículos oficiais do Centro de Detenção Provisória “AEVP Renato Gonçalves Rodrigues” de Americana. [pncp:96291141000180-1-007028/2026](https://pncp.gov.br/app/editais/96291141000180/2026/7028)
- **Saw** 2026-05-11: UASG 450161 ESP-UNIVERSIDADE ESTADUAL DE CAMPINAS, Contratação de SERVICOS DE FORNECIMENTO DE ENERGIA ELETRICA para diversas áreas da Universidade | SERVIÇOS DE DISTRIBUIÇÃO DE ELETRICIDADE E DISTRIBUIÇÃO DE  GÁS ATRAVÉS DE TUBULAÇÃO (450161-15/2026). [source](https://pncp.gov.br/app/pca/46068425000133/2026#450161-15/2026)  
  **Predicted** If a buying unit adds a future purchase for electrical or energy goods or services worth more than BRL 62,725.59 (the 2025 limit for buying without a tender) to its annual plan (PCA) after the plan year has begun, expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 180 days of the day the line was published. Window closes 2026-11-07.  
  **Happened** 2026-05-26, 15 days later: UASG 450161 ESP-UNIVERSIDADE ESTADUAL DE CAMPINAS, Contratação de serviço de fornecimento de energia elétrica de fonte incentivada I-5, no Ambiente de Contratação Livre (ACL) durante período de três anos, com entrega no Submercado Sudeste/Centro-Oeste e fornecimento à Unicamp. [pncp:46068425000133-1-001091/2026](https://pncp.gov.br/app/editais/46068425000133/2026/1091)
- **Saw** 2026-05-15: UASG 380173 ESP-C.D.P I DE OSASCO, EDERSON VIEIRA DE JESU, Serviço de Gerenciamento de Combustível | COMPONENTES DE FREIO, DIREÇÃO, EIXO, RODA E LAGARTA  DE  VEÍCULOS, OUTROS SERVIÇOS DE SUPORTE (380173-37/2026). [source](https://pncp.gov.br/app/pca/96291141000180/2026#380173-37/2026)  
  **Predicted** If a buying unit adds a future purchase for electrical or energy goods or services worth more than BRL 62,725.59 (the 2025 limit for buying without a tender) to its annual plan (PCA) after the plan year has begun, expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 180 days of the day the line was published. Window closes 2026-11-11.  
  **Happened** 2026-06-24, 40 days later: UASG 380173 ESP-C.D.P I DE OSASCO, EDERSON VIEIRA DE JESU, Contratação de serviços de Gerenciamento do Abastecimento de Combustíveis em Veículos e Outros Serviços Prestados por postos credenciados, destinado à frota de veículos automotores deste complexo Penal de Osasco. [pncp:96291141000180-1-004068/2026](https://pncp.gov.br/app/editais/96291141000180/2026/4068)
- **Saw** 2026-05-25: UASG 200370 SUPERINTENDENCIA REG.DEP.POLICIA FEDERAL - SC, Reforma do telhado e usina solar DF Lages [37] | SISTEMA DE ENERGIA ELÉTRICA SOLAR (200370-81/2026). [source](https://pncp.gov.br/app/pca/00394494000136/2026#200370-81/2026)  
  **Predicted** If a buying unit adds a future purchase for electrical or energy goods or services worth more than BRL 62,725.59 (the 2025 limit for buying without a tender) to its annual plan (PCA) after the plan year has begun, expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 180 days of the day the line was published. Window closes 2026-11-21.  
  **Happened** 2026-09-04, 102 days later: UASG 200370 SUPERINTENDENCIA REG.DEP.POLICIA FEDERAL - SC, Contratação de empresa especializada em serviços comuns de engenharia para substituição da cobertura e instalação de usina solar fotovoltaica na Delegacia de Polícia Federal em Lages/SC – DPF/LGE/SC. [pncp:00394494000136-1-000994/2026](https://pncp.gov.br/app/editais/00394494000136/2026/994)

Signals with no tender (false alarms): 2026-01-08 UASG 404500 Univ Est do Norte Fluminense Darcy Rib (ITEM-72-885); 2026-05-06 UASG 158123 INST.FED.DE EDUC.,CIENC.E TEC.DO SUDESTE MG (158123-272/2026); 2026-05-12 UASG 450161 ESP-UNIVERSIDADE ESTADUAL DE CAMPINAS (450161-453/2026).
Tenders with no signal (misses): [pncp:00394429000100-1-003185/2026](https://pncp.gov.br/app/editais/00394429000100/2026/3185) 2026-11-27; [pncp:00394429000100-1-003186/2026](https://pncp.gov.br/app/editais/00394429000100/2026/3186) 2026-11-27; [pncp:00394429000100-1-003187/2026](https://pncp.gov.br/app/editais/00394429000100/2026/3187) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2024-01-02 to 2026-11-27; plus lab/corpus_extra/w4pw-br-compras-2026.jsonl (228536 tenders). Thresholds: lab/bench.py, top of file.
