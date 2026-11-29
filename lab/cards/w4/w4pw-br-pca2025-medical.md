# PARTIAL: Brazil: PCA 2025 line -> tender, medical

**Idea.** Brazilian law (Lei 14.133/2021 art. 12 VII) makes public bodies publish next year's purchase plan line by line on PNCP; each line names the object, the value and the wanted date before the tender exists.
**Rule.** If a buying unit's annual plan (PCA) lists a future purchase worth more than the direct-purchase limit (BRL 62,725.59), expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 365 days of the day the line was published.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** PNCP, Plano de Contratacoes Anual 2025 (item API)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.20 (95% interval 0.91 to 1.58) over a baseline of 15%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 1055 in the file, 606 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 16%: 97 of 606 (95% interval 13% to 19%) |
| Baseline 1: same organisations, random days away from the signal's own window | 15% (organisation level; after the signal: 18%; n=529) |
| Baseline 2: matched organisations without the signal | 0.6% (295 control organisations) |
| Same organisations, same length of time just before the signal | 8.2% |
| Lift over random days | 1.20 (95% interval 0.91 to 1.58) |
| Lift over matched organisations | 25.00 (95% interval 9.14 to 68.36) |
| Lead time (signal to tender) | median 89.0 days; middle half 53.0 to 204.0; 84% at least 30 days ahead (n=97) |
| Real tenders in scope | 13205; caught 142 (1.1%); missed 13063 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: smallest plan-line value we act on, in EUR at 0.16 EUR per BRL (balanced = BRL 62,725.59, the legal limit for buying without a tender)
Fewer false alarms: raise the minimum value: keep only large signals. Fewer misses: lower the minimum value: let smaller signals through.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 160000 | 185 | 22% (40) | 0.6% (80 of 13205) | 1.10 |
| balanced | 10036 | 606 | 16% (97) | 1.1% (142 of 13205) | 1.20 |
| wide | 0 | 1035 | 11% (111) | 1.2% (159 of 13205) | 1.26 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 606 scoreable signals (need 30)
- PASS **hit rate**: 16%, 95% interval 13% to 19% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.20 (95% interval 0.91 to 1.58) over a baseline of 15%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 25.00 (95% interval 9.14 to 68.36) over a baseline of 0.6%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 89.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-01-27: before 17% (71 of 426), after 14% (26 of 180)

## Leakage
- Signals with any linked tender: 111. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-01-27: before 17% (71 of 426), after 14% (26 of 180). Holds.

## Organisations
- 191 organisations in the signals, 189 found as buyers in the corpus (187 exact name, 0 by name inside name, 2 by key words, 0 by national id); 2 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-05-09: UASG 120195 CENTRO DE AQUISIÇÕES ESPECIFICAS, Aquisição de materiais para os Centros de Terapia Intensiva das Organizações de Saúde da Aeronáutica | INSTRUMENTOS, EQUIPAMENTOS E SUPRIMENTOS MÉDICOS  E  CIRÚRGICOS (120195-417/2025). [source](https://pncp.gov.br/app/pca/00394429000100/2025#120195-417/2025)  
  **Predicted** If a buying unit's annual plan (PCA) lists a future purchase worth more than the direct-purchase limit (BRL 62,725.59), expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 365 days of the day the line was published. Window closes 2025-05-09.  
  **Happened** 2024-08-06, 89 days later: UASG 120195 CENTRO DE AQUISIÇÕES ESPECIFICAS, Aquisição mediante registro de preços, de Material de Consumo Hospitalar para o Centro de Terapia Intensiva ( CTI), do (HFA).. [pncp:00394429000100-1-001629/2024](https://pncp.gov.br/app/editais/00394429000100/2024/1629)
- **Saw** 2024-05-09: UASG 120195 CENTRO DE AQUISIÇÕES ESPECIFICAS, Aquisição de material médico-hospitalar comum para as Organizações de Saúde da Aeronáutica | INSTRUMENTOS, EQUIPAMENTOS E SUPRIMENTOS MÉDICOS  E  CIRÚRGICOS (120195-414/2025). [source](https://pncp.gov.br/app/pca/00394429000100/2025#120195-414/2025)  
  **Predicted** If a buying unit's annual plan (PCA) lists a future purchase worth more than the direct-purchase limit (BRL 62,725.59), expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 365 days of the day the line was published. Window closes 2025-05-09.  
  **Happened** 2024-07-01, 53 days later: UASG 120195 CENTRO DE AQUISIÇÕES ESPECIFICAS, Aquisição de Material Médico-Hospitalar (PENSO) para as Organizações de Saúde da Aeronáutica II. [pncp:00394429000100-1-001261/2024](https://pncp.gov.br/app/editais/00394429000100/2024/1261)
- **Saw** 2024-05-09: UASG 120072 SEGUNDO CENTRO INT.DEF.AEREA CONTR.TFG.AEREO, Mobiliário e equipamento hospitalar e odontológico | INSTRUMENTOS, EQUIPAMENTOS E SUPRIMENTOS MÉDICOS  E  CIRÚRGICOS (120072-10/2025). [source](https://pncp.gov.br/app/pca/00394429000100/2025#120072-10/2025)  
  **Predicted** If a buying unit's annual plan (PCA) lists a future purchase worth more than the direct-purchase limit (BRL 62,725.59), expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 365 days of the day the line was published. Window closes 2025-05-09.  
  **Happened** 2024-11-29, 204 days later: UASG 120072 SEGUNDO CENTRO INT.DEF.AEREA CONTR.TFG.AEREO, Aquisição de mobiliário e equipamentos hospitalar e odontológicos para atender ao GSAU-CT do CINDACTA II. [pncp:00394429000100-1-002942/2024](https://pncp.gov.br/app/editais/00394429000100/2024/2942)
- **Saw** 2024-05-15: UASG 120632 GRUPAMENTO DE APOIO DE RECIFE, Aquisição de medicamentos quimioterápicos | DROGAS E MEDICAMENTOS (120632-30/2025). [source](https://pncp.gov.br/app/pca/00394429000100/2025#120632-30/2025)  
  **Predicted** If a buying unit's annual plan (PCA) lists a future purchase worth more than the direct-purchase limit (BRL 62,725.59), expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 365 days of the day the line was published. Window closes 2025-05-15.  
  **Happened** 2024-06-11, 27 days later: UASG 120632 GRUPAMENTO DE APOIO DE RECIFE, Registro de precos para aquisicao de MEDICAMENTOS QUIMIOTERAPICOS, para atender as necessidades do HOSPITAL DE AERONAUTICA DE RECIFE.. [pncp:00394429000100-1-001012/2024](https://pncp.gov.br/app/editais/00394429000100/2024/1012)
- **Saw** 2024-05-16: UASG 120641 BASE AÉREA DE PORTOVELHO, Serviço de Limpeza Hospitalar | SERVIÇOS DE SAÚDE HUMANA (120641-37/2025). [source](https://pncp.gov.br/app/pca/00394429000100/2025#120641-37/2025)  
  **Predicted** If a buying unit's annual plan (PCA) lists a future purchase worth more than the direct-purchase limit (BRL 62,725.59), expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 365 days of the day the line was published. Window closes 2025-05-16.  
  **Happened** 2025-03-13, 301 days later: UASG 120641 BASE AÉREA DE PORTOVELHO, Contratação de serviços continuados de limpeza, conservação e higienização hospitalar com fornecimento de mão de obra. [pncp:00394429000100-1-000349/2025](https://pncp.gov.br/app/editais/00394429000100/2025/349)

Signals with no tender (false alarms): 2024-03-18 UASG 120630 GRUPAMENTO DE APOIO DE MANAUS (120630-100/2025); 2024-05-14 UASG 130016 LABORATÓRIO FEDERAL DE DEFESA AGROPECURIO/PE (130016-40/2025); 2025-01-21 UASG 120641 BASE AÉREA DE PORTOVELHO (120641-48/2025).
Tenders with no signal (misses): [pncp:00394429000100-1-003185/2026](https://pncp.gov.br/app/editais/00394429000100/2026/3185) 2026-11-27; [pncp:00394429000100-1-003186/2026](https://pncp.gov.br/app/editais/00394429000100/2026/3186) 2026-11-27; [pncp:00394429000100-1-003187/2026](https://pncp.gov.br/app/editais/00394429000100/2026/3187) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2024-01-02 to 2026-11-27; plus lab/corpus_extra/w4pw-br-compras-2025.jsonl (161052 tenders). Thresholds: lab/bench.py, top of file.
