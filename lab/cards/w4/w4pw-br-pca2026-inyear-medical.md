# DEAD: Brazil: PCA 2026 line added inside the plan year -> tender, medical

**Idea.** Brazilian law (Lei 14.133/2021 art. 12 VII) makes public bodies publish next year's purchase plan line by line on PNCP; each line names the object, the value and the wanted date before the tender exists.
**Rule.** If a buying unit adds a future purchase for medical goods or services worth more than BRL 62,725.59 (the 2025 limit for buying without a tender) to its annual plan (PCA) after the plan year has begun, expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 180 days of the day the line was published.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** PNCP, Plano de Contratacoes Anual 2026 (item API)

**Verdict: DEAD.** no better than the same organisations on a random day: lift 1.15, interval 1.00 to 1.31, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 4432 in the file, 3721 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 11%: 425 of 3721 (95% interval 10% to 12%) |
| Baseline 1: same organisations, random days away from the signal's own window | 10.0% (organisation level; after the signal: 11%; n=3721) |
| Baseline 2: matched organisations without the signal | 0.4% (393 control organisations) |
| Same organisations, same length of time just before the signal | 10% |
| Lift over random days | 1.15 (95% interval 1.00 to 1.31) |
| Lift over matched organisations | 29.76 (95% interval 17.60 to 50.30) |
| Lead time (signal to tender) | median 75.0 days; middle half 24.0 to 128.0; 73% at least 30 days ahead (n=425) |
| Real tenders in scope | 15314; caught 586 (3.8%); missed 14728 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender after the plan line
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 4040 | 7.5% (302) | 2.1% (318 of 15314) | 1.31 |
| balanced | 180 | 3721 | 11% (425) | 3.8% (586 of 15314) | 1.15 |
| wide | 270 | 14 | 0% (0) | 4.2% (646 of 15314) | 1.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 3721 scoreable signals (need 30)
- PASS **hit rate**: 11%, 95% interval 10% to 12% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.15 (95% interval 1.00 to 1.31) over a baseline of 10.0%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 29.76 (95% interval 17.60 to 50.30) over a baseline of 0.4%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 75.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-05-12: before 11% (305 of 2675), after 11% (120 of 1046)

## Leakage
- Signals with any linked tender: 576. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 28 (6.6%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-05-12: before 11% (305 of 2675), after 11% (120 of 1046). Holds.

## Organisations
- 323 organisations in the signals, 312 found as buyers in the corpus (305 exact name, 0 by name inside name, 7 by key words, 0 by national id); 11 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2026-05-03: UASG 090118 ESP-HOSP.GERAL PREF. MIGUEL GUALDA DE PROMIS, AQUISIÇÃO DE MATERIAL CIRURGICO ORTOPÉDICO | INSTRUMENTOS, EQUIPAMENTOS E SUPRIMENTOS MÉDICOS  E  CIRÚRGICOS (90118-41/2026). [source](https://pncp.gov.br/app/pca/46374500000194/2026#90118-41/2026)  
  **Predicted** If a buying unit adds a future purchase for medical goods or services worth more than BRL 62,725.59 (the 2025 limit for buying without a tender) to its annual plan (PCA) after the plan year has begun, expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 180 days of the day the line was published. Window closes 2026-10-30.  
  **Happened** 2026-09-08, 128 days later: UASG 090118 ESP-HOSP.GERAL PREF. MIGUEL GUALDA DE PROMIS, AQUISIÇÃO DE MATERIAL ORTOPEDICO PARA CIRURGIA. [pncp:46374500000194-1-007371/2026](https://pncp.gov.br/app/editais/46374500000194/2026/7371)
- **Saw** 2026-05-08: UASG 090102 ESP-COORD. GERAL ADMINIST. - CGA, Aquisição de produtos de higiene | COSMÉTICOS E ARTIGOS DE TOUCADOR DE NATUREZA MEDICINAL, PRODUTOS QUÍMICOS (90102-81/2026). [source](https://pncp.gov.br/app/pca/46374500000194/2026#90102-81/2026)  
  **Predicted** If a buying unit adds a future purchase for medical goods or services worth more than BRL 62,725.59 (the 2025 limit for buying without a tender) to its annual plan (PCA) after the plan year has begun, expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 180 days of the day the line was published. Window closes 2026-11-04.  
  **Happened** 2026-06-01, 24 days later: UASG 090102 ESP-COORD. GERAL ADMINIST. - CGA, Aquisição de Produtos de Higiene. [pncp:46374500000194-1-004231/2026](https://pncp.gov.br/app/editais/46374500000194/2026/4231)
- **Saw** 2026-05-08: UASG 090102 ESP-COORD. GERAL ADMINIST. - CGA, Serviços de atenção domiciliar em saúde em cumprimento a demanda judicial - N.A.H.I. | SERVIÇOS DE SAÚDE HUMANA (90102-163/2026). [source](https://pncp.gov.br/app/pca/46374500000194/2026#90102-163/2026)  
  **Predicted** If a buying unit adds a future purchase for medical goods or services worth more than BRL 62,725.59 (the 2025 limit for buying without a tender) to its annual plan (PCA) after the plan year has begun, expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 180 days of the day the line was published. Window closes 2026-11-04.  
  **Happened** 2026-05-20, 12 days later: UASG 090102 ESP-COORD. GERAL ADMINIST. - CGA, Prestação de Serviços de Atenção Domiciliar em Saúde, na modalidade Internação Domiciliar, em cumprimento à Ação Judicial. [pncp:46374500000194-1-003798/2026](https://pncp.gov.br/app/editais/46374500000194/2026/3798)
- **Saw** 2026-05-10: UASG 090172 ESP-CONJUNTO HOSPITALAR DO MANDAQUI-CHM, ASPIRADOR ULTRASSÔNICO | INSTRUMENTOS, EQUIPAMENTOS E SUPRIMENTOS MÉDICOS  E  CIRÚRGICOS (90172-159/2026). [source](https://pncp.gov.br/app/pca/46374500000194/2026#90172-159/2026)  
  **Predicted** If a buying unit adds a future purchase for medical goods or services worth more than BRL 62,725.59 (the 2025 limit for buying without a tender) to its annual plan (PCA) after the plan year has begun, expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 180 days of the day the line was published. Window closes 2026-11-06.  
  **Happened** 2026-10-05, 148 days later: UASG 090172 ESP-CONJUNTO HOSPITALAR DO MANDAQUI-CHM, AQUISIÇÃO DE ASPIRADOR ULTRASSÔNICO. [pncp:46374500000194-1-008278/2026](https://pncp.gov.br/app/editais/46374500000194/2026/8278)
- **Saw** 2026-05-21: UASG 254446 INSTITUTO DE TECNOLOGIA EM FARMACOS, Aquisição de Material Laboratorial/Vidraria - NAC SRP LABORATORIAL 07 - MAT. LABORAT./VIDRARIA | INSTRUMENTOS, EQUIPAMENTOS E SUPRIMENTOS MÉDICOS  E  CIRÚRGICOS, EQUIPAMENTOS E ARTIGOS DE LABORATÓR (254446-580/2026). [source](https://pncp.gov.br/app/pca/33781055000135/2026#254446-580/2026)  
  **Predicted** If a buying unit adds a future purchase for medical goods or services worth more than BRL 62,725.59 (the 2025 limit for buying without a tender) to its annual plan (PCA) after the plan year has begun, expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 180 days of the day the line was published. Window closes 2026-11-17.  
  **Happened** 2026-08-04, 75 days later: UASG 254446 INSTITUTO DE TECNOLOGIA EM FARMACOS, Vidraria Volumétrica Laboratorial. [pncp:33781055000135-1-001289/2026](https://pncp.gov.br/app/editais/33781055000135/2026/1289)

Signals with no tender (false alarms): 2026-02-04 UASG 166100 FUNDO ESPECIAL DO CORPO DE BOMBEIROS (ITEM-7-17735); 2026-05-07 UASG 090183 ESP-INST. INFECTOLOGIA EMILIO RIBAS (90183-448/2026); 2026-05-11 UASG 090200 ESP-GRUPO DE RESGATE - GRAU (90200-89/2026).
Tenders with no signal (misses): [pncp:00394429000100-1-003185/2026](https://pncp.gov.br/app/editais/00394429000100/2026/3185) 2026-11-27; [pncp:00394429000100-1-003186/2026](https://pncp.gov.br/app/editais/00394429000100/2026/3186) 2026-11-27; [pncp:00394429000100-1-003187/2026](https://pncp.gov.br/app/editais/00394429000100/2026/3187) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2024-01-02 to 2026-11-27; plus lab/corpus_extra/w4pw-br-compras-2026.jsonl (228536 tenders). Thresholds: lab/bench.py, top of file.
