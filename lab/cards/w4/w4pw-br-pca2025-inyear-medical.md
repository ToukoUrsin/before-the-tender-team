# PARTIAL: Brazil: PCA 2025 line added inside the plan year -> tender, medical

**Idea.** Brazilian law (Lei 14.133/2021 art. 12 VII) makes public bodies publish next year's purchase plan line by line on PNCP; each line names the object, the value and the wanted date before the tender exists.
**Rule.** If a buying unit adds a future purchase for medical goods or services worth more than BRL 62,725.59 (the 2025 limit for buying without a tender) to its annual plan (PCA) after the plan year has begun, expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 180 days of the day the line was published.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** PNCP, Plano de Contratacoes Anual 2025 (item API)

**Verdict: PARTIAL.** fails: hit rate (10%, 95% interval 7.0% to 15% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 1.99 (95% interval 1.00 to 3.96) over a baseline of 5.1%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 213 in the file, 211 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 10%: 22 of 211 (95% interval 7.0% to 15%) |
| Baseline 1: same organisations, random days away from the signal's own window | 5.1% (organisation level; after the signal: 10%; n=211) |
| Baseline 2: matched organisations without the signal | 0.9% (183 control organisations) |
| Same organisations, same length of time just before the signal | 4.3% |
| Lift over random days | 1.99 (95% interval 1.00 to 3.96) |
| Lift over matched organisations | 9.78 (95% interval 2.55 to 37.49) |
| Lead time (signal to tender) | median 64.0 days; middle half 34.0 to 83.8; 82% at least 30 days ahead (n=22) |
| Real tenders in scope | 4089; caught 35 (0.9%); missed 4054 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender after the plan line
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 211 | 8.1% (17) | 0.6% (25 of 4089) | 2.51 |
| balanced | 180 | 211 | 10% (22) | 0.9% (35 of 4089) | 1.99 |
| wide | 365 | 208 | 13% (27) | 1.2% (50 of 4089) | 1.42 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 211 scoreable signals (need 30)
- FAIL **hit rate**: 10%, 95% interval 7.0% to 15% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.99 (95% interval 1.00 to 3.96) over a baseline of 5.1%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 9.78 (95% interval 2.55 to 37.49) over a baseline of 0.9%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 64.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-08-25: before 9.9% (15 of 151), after 12% (7 of 60)

## Leakage
- Signals with any linked tender: 29. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-08-25: before 9.9% (15 of 151), after 12% (7 of 60). Holds.

## Organisations
- 61 organisations in the signals, 60 found as buyers in the corpus (59 exact name, 0 by name inside name, 1 by key words, 0 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-02-05: UASG 120195 CENTRO DE AQUISIÇÕES ESPECIFICAS, A aquisição de utensílios e equipamentos médicos para a Unidade de Saúde Mental do HAAF | MOBILIÁRIO, EQUIPAMENTOS, UTENSÍLIOS E  SUPRIMENTOS  HOSPITALARES (120195-630/2025). [source](https://pncp.gov.br/app/pca/00394429000100/2025#120195-630/2025)  
  **Predicted** If a buying unit adds a future purchase for medical goods or services worth more than BRL 62,725.59 (the 2025 limit for buying without a tender) to its annual plan (PCA) after the plan year has begun, expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 180 days of the day the line was published. Window closes 2025-08-04.  
  **Happened** 2025-05-16, 100 days later: UASG 120195 CENTRO DE AQUISIÇÕES ESPECIFICAS, Aquisicao de equipamentos e utensilios medio-hospitalares para a unidade de saude mental do HAAF.. [pncp:00394429000100-1-000856/2025](https://pncp.gov.br/app/editais/00394429000100/2025/856)
- **Saw** 2025-03-10: UASG 983873 PREF.MUN.DE SANTO ANTONIO DE JESUS/BA, aquisição parcelada de materiais penso, injetáveis, soluções, saneantes e materiais hospitalares. | INSTRUMENTOS, EQUIPAMENTOS E SUPRIMENTOS MÉDICOS  E  CIRÚRGICOS, MATERIAIS CIRÚRGICOS PARA CURATIVOS (983873-7/2025). [source](https://pncp.gov.br/app/pca/13937032000160/2025#983873-7/2025)  
  **Predicted** If a buying unit adds a future purchase for medical goods or services worth more than BRL 62,725.59 (the 2025 limit for buying without a tender) to its annual plan (PCA) after the plan year has begun, expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 180 days of the day the line was published. Window closes 2025-09-06.  
  **Happened** 2025-03-31, 21 days later: UASG 983873 PREF.MUN.DE SANTO ANTONIO DE JESUS/BA, Contratação da aquisição parcelada de materiais penso, injetáveis, soluções, saneantes e materiais hospitalares para suprir as demandas da Secretaria Municipal de Saúde do Município de Santo Antônio de Jesus/BA, mediante Sistema de Registro de Preços. [pncp:13937032000160-1-000560/2025](https://pncp.gov.br/app/editais/13937032000160/2025/560)
- **Saw** 2025-03-27: UASG 983873 PREF.MUN.DE SANTO ANTONIO DE JESUS/BA, Contratação do fornecimento de Coberturas Especiais destinadas ao tratamento de usuários do SUS | MATERIAIS CIRÚRGICOS PARA CURATIVOS, INSTRUMENTOS, EQUIPAMENTOS E SUPRIMENTOS MÉDICOS  E  CIRÚRGICOS (983873-23/2025). [source](https://pncp.gov.br/app/pca/13937032000160/2025#983873-23/2025)  
  **Predicted** If a buying unit adds a future purchase for medical goods or services worth more than BRL 62,725.59 (the 2025 limit for buying without a tender) to its annual plan (PCA) after the plan year has begun, expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 180 days of the day the line was published. Window closes 2025-09-23.  
  **Happened** 2025-04-30, 34 days later: UASG 983873 PREF.MUN.DE SANTO ANTONIO DE JESUS/BA, Contratação de empresa especializada no fornecimento de Coberturas Especiais destinadas ao tratamento de usuários do Sistema Único de Saúde, portadores de lesões de diversas etiologias, no âmbito das atividades desenvolvidas no Centro Especializado e. [pncp:13937032000160-1-000731/2025](https://pncp.gov.br/app/editais/13937032000160/2025/731)
- **Saw** 2025-06-26: UASG 120195 CENTRO DE AQUISIÇÕES ESPECIFICAS, Aquisição de bate maca com instalação para o HFAG | INSTRUMENTOS, EQUIPAMENTOS E SUPRIMENTOS MÉDICOS  E  CIRÚRGICOS (120195-683/2025). [source](https://pncp.gov.br/app/pca/00394429000100/2025#120195-683/2025)  
  **Predicted** If a buying unit adds a future purchase for medical goods or services worth more than BRL 62,725.59 (the 2025 limit for buying without a tender) to its annual plan (PCA) after the plan year has begun, expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 180 days of the day the line was published. Window closes 2025-12-23.  
  **Happened** 2025-08-29, 64 days later: UASG 120195 CENTRO DE AQUISIÇÕES ESPECIFICAS, Aquisição de, mediante Registro de Preços, de bate maca com instalação para o Hospital de Força Aérea do Galeão (HFAG). [pncp:00394429000100-1-002248/2025](https://pncp.gov.br/app/editais/00394429000100/2025/2248)
- **Saw** 2025-11-11: UASG 765720 HOSPITAL NAVAL MARCILIO DIAS - MM, Aquisição de próteses transfemurais, transtibiais e funcionais de antepé para amputados, destinadas | INSTRUMENTOS, EQUIPAMENTOS E SUPRIMENTOS MÉDICOS  E  CIRÚRGICOS (765720-172/2025). [source](https://pncp.gov.br/app/pca/00394502000144/2025#765720-172/2025)  
  **Predicted** If a buying unit adds a future purchase for medical goods or services worth more than BRL 62,725.59 (the 2025 limit for buying without a tender) to its annual plan (PCA) after the plan year has begun, expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 180 days of the day the line was published. Window closes 2026-05-10.  
  **Happened** 2026-02-02, 83 days later: UASG 765720 HOSPITAL NAVAL MARCILIO DIAS - MM, Aquisição de próteses transfemurais, transtibiais e funcionais de antepé para amputados, destinadas à Clínica de Traumato-Ortopedia do Hospital Naval Marcílio Dias, para atendimento dos usuários do Sistema de Saúde da Marinha do Brasil.. [pncp:00394502000144-1-000517/2026](https://pncp.gov.br/app/editais/00394502000144/2026/517)

Signals with no tender (false alarms): 2025-01-14 UASG 120073 MAER - BASE AEREA DE FLORIANOPOLIS - SC (120073-61/2025); 2025-03-28 UASG 200334 COORDENACAO DE ADMINISTRACAO-COAD (200334-303/2025); 2025-08-08 UASG 120641 BASE AÉREA DE PORTOVELHO (120641-100/2025).
Tenders with no signal (misses): [pncp:00394429000100-1-003186/2026](https://pncp.gov.br/app/editais/00394429000100/2026/3186) 2026-11-27; [pncp:00394429000100-1-003187/2026](https://pncp.gov.br/app/editais/00394429000100/2026/3187) 2026-11-27; [pncp:00394429000100-1-003192/2026](https://pncp.gov.br/app/editais/00394429000100/2026/3192) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2024-01-02 to 2026-11-27; plus lab/corpus_extra/w4pw-br-compras-2025.jsonl (161052 tenders). Thresholds: lab/bench.py, top of file.
