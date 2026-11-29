# PARTIAL: Brazil: PCA 2025 line added inside the plan year -> tender, other

**Idea.** Brazilian law (Lei 14.133/2021 art. 12 VII) makes public bodies publish next year's purchase plan line by line on PNCP; each line names the object, the value and the wanted date before the tender exists.
**Rule.** If a buying unit adds a future purchase of any other kind worth more than BRL 62,725.59 (the 2025 limit for buying without a tender) to its annual plan (PCA) after the plan year has begun, expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 180 days of the day the line was published.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** PNCP, Plano de Contratacoes Anual 2025 (item API)

**Verdict: PARTIAL.** fails: hit rate (11%, 95% interval 9.9% to 12% (lower end must reach 10%))

| | |
|---|---|
| Signals | 3680 in the file, 3610 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 11%: 394 of 3610 (95% interval 9.9% to 12%) |
| Baseline 1: same organisations, random days away from the signal's own window | 3.8% (organisation level; after the signal: 11%; n=3610) |
| Baseline 2: matched organisations without the signal | 0.6% (303 control organisations) |
| Same organisations, same length of time just before the signal | 3.9% |
| Lift over random days | 2.89 (95% interval 2.39 to 3.49) |
| Lift over matched organisations | 18.35 (95% interval 11.92 to 28.25) |
| Lead time (signal to tender) | median 63.5 days; middle half 26.2 to 109.0; 74% at least 30 days ahead (n=394) |
| Real tenders in scope | 9440; caught 442 (4.7%); missed 8998 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender after the plan line
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 3610 | 7.1% (258) | 3.0% (286 of 9440) | 3.05 |
| balanced | 180 | 3610 | 11% (394) | 4.7% (442 of 9440) | 2.89 |
| wide | 365 | 3293 | 15% (494) | 6.8% (638 of 9440) | 2.23 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 3610 scoreable signals (need 30)
- FAIL **hit rate**: 11%, 95% interval 9.9% to 12% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.89 (95% interval 2.39 to 3.49) over a baseline of 3.8%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 18.35 (95% interval 11.92 to 28.25) over a baseline of 0.6%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 63.5 days (need 30)
- PASS **holds after the cut date**: cut 2025-08-19: before 10% (263 of 2528), after 12% (131 of 1082)

## Leakage
- Signals with any linked tender: 557. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 26 (6.6%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-08-19: before 10% (263 of 2528), after 12% (131 of 1082). Holds.

## Organisations
- 383 organisations in the signals, 377 found as buyers in the corpus (374 exact name, 0 by name inside name, 3 by key words, 0 by national id); 6 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-02-25: UASG 194022 MUSEU DO ÍNDIO - RJ, Aquisição de equipamentos de audiovisual | EQUIPAMENTO FOTOGRÁFICO E ACESSÓRIOS (194022-12/2025). [source](https://pncp.gov.br/app/pca/00059311000126/2025#194022-12/2025)  
  **Predicted** If a buying unit adds a future purchase of any other kind worth more than BRL 62,725.59 (the 2025 limit for buying without a tender) to its annual plan (PCA) after the plan year has begun, expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 180 days of the day the line was published. Window closes 2025-08-24.  
  **Happened** 2025-07-23, 148 days later: UASG 194022 MUSEU DO ÍNDIO - RJ, Contratação de serviços contínuos de limpeza, asseio e conservação, com fornecimento de todos os materiais e equipamentos, a serem executados com regime de dedicação exclusiva de mão de obra no Centro Audiovisual (CAUD), em Goiânia/GO. [pncp:00059311000126-1-000371/2025](https://pncp.gov.br/app/editais/00059311000126/2025/371)
- **Saw** 2025-02-27: UASG 200334 COORDENACAO DE ADMINISTRACAO-COAD, Aquisição de coletes balísticos | EQUIPAMENTO PARA SEGURANÇA E SALVAMENTO (200334-211/2025). [source](https://pncp.gov.br/app/pca/00394494000136/2025#200334-211/2025)  
  **Predicted** If a buying unit adds a future purchase of any other kind worth more than BRL 62,725.59 (the 2025 limit for buying without a tender) to its annual plan (PCA) after the plan year has begun, expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 180 days of the day the line was published. Window closes 2025-08-26.  
  **Happened** 2025-06-16, 109 days later: UASG 200334 COORDENACAO DE ADMINISTRACAO-COAD, Aquisição de coletes balísticos de utilização velada e ostensiva.. [pncp:00394494000136-1-001567/2024](https://pncp.gov.br/app/editais/00394494000136/2024/1567)
- **Saw** 2025-06-26: UASG 120016 GRUPAMENTO DE APOIO DE SÃO JOSÉ DOS CAMPOS, Aquisição de sistemas eletrônicos de detecção e alarme de incêndio, para implantação e manutenção de | SISTEMAS DIVERSOS DE SINALIZAÇÃO, ALARME E DETECÇÃO PARA  SEGURANÇA, FONÓGRAFOS, RÁDIOS E TELEVISORE (120016-867/2025). [source](https://pncp.gov.br/app/pca/00394429000100/2025#120016-867/2025)  
  **Predicted** If a buying unit adds a future purchase of any other kind worth more than BRL 62,725.59 (the 2025 limit for buying without a tender) to its annual plan (PCA) after the plan year has begun, expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 180 days of the day the line was published. Window closes 2025-12-23.  
  **Happened** 2025-07-22, 26 days later: UASG 120016 GRUPAMENTO DE APOIO DE SÃO JOSÉ DOS CAMPOS, Serviço de manutenção preventiva no sistema de detecção e alarme de incêndio.. [pncp:00394429000100-1-001655/2025](https://pncp.gov.br/app/editais/00394429000100/2025/1655)
- **Saw** 2025-11-06: UASG 765720 HOSPITAL NAVAL MARCILIO DIAS - MM, Aquisição de gêneros alimentícios (pão francês). | PRODUTOS DE PANIFICAÇÃO E CEREAIS (765720-169/2025). [source](https://pncp.gov.br/app/pca/00394502000144/2025#765720-169/2025)  
  **Predicted** If a buying unit adds a future purchase of any other kind worth more than BRL 62,725.59 (the 2025 limit for buying without a tender) to its annual plan (PCA) after the plan year has begun, expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 180 days of the day the line was published. Window closes 2026-05-05.  
  **Happened** 2026-01-08, 63 days later: UASG 765720 HOSPITAL NAVAL MARCILIO DIAS - MM, Aquisição de gêneros alimentícios (pão francês assado e pré assado).. [pncp:00394502000144-1-014581/2025](https://pncp.gov.br/app/editais/00394502000144/2025/14581)
- **Saw** 2025-11-11: UASG 120632 GRUPAMENTO DE APOIO DE RECIFE, Contratação de serviço de transporte de bagagem e/ou automóveis/motocicletas | EQUIPAMENTOS DIVERSOS PARA MOVIMENTAÇÃO DE MATERIAIS (120632-190/2025). [source](https://pncp.gov.br/app/pca/00394429000100/2025#120632-190/2025)  
  **Predicted** If a buying unit adds a future purchase of any other kind worth more than BRL 62,725.59 (the 2025 limit for buying without a tender) to its annual plan (PCA) after the plan year has begun, expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 180 days of the day the line was published. Window closes 2026-05-10.  
  **Happened** 2025-11-21, 10 days later: UASG 120632 GRUPAMENTO DE APOIO DE RECIFE, Contratacao de servico de transporte de bagagem e/ou automoveis/motocicletas, desacompanhada de militar, regionalizado, no sistema de porta a porta, no modal Terrestre, em regime de empreitada por preco unitario, com base na Instrucao Normativa SLTI/. [pncp:00394429000100-1-003637/2025](https://pncp.gov.br/app/editais/00394429000100/2025/3637)

Signals with no tender (false alarms): 2025-01-02 UASG 158127 INST.FEDERAL DE EDUC.,CIENC.E TEC.FARROUPILHA (158127-89/2025); 2025-03-28 UASG 200334 COORDENACAO DE ADMINISTRACAO-COAD (200334-299/2025); 2025-07-18 UASG 373083 INCRA-SEDE/DF (373083-54/2025).
Tenders with no signal (misses): [pncp:00394429000100-1-003185/2026](https://pncp.gov.br/app/editais/00394429000100/2026/3185) 2026-11-27; [pncp:00394429000100-1-003186/2026](https://pncp.gov.br/app/editais/00394429000100/2026/3186) 2026-11-27; [pncp:00394429000100-1-003187/2026](https://pncp.gov.br/app/editais/00394429000100/2026/3187) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2024-01-02 to 2026-11-27; plus lab/corpus_extra/w4pw-br-compras-2025.jsonl (161052 tenders). Thresholds: lab/bench.py, top of file.
