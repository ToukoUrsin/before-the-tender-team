# PARTIAL: Brazil: annual purchase plan (PCA 2025) line -> tender of the same unit for the same object

**Idea.** Brazilian law (Lei 14.133/2021 art. 12 VII) makes public bodies publish next year's purchase plan line by line on PNCP; each line names the object, the value and the wanted date before the tender exists.
**Rule.** If a buying unit's annual plan (PCA) lists a future purchase worth more than the direct-purchase limit (BRL 62,725.59), expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 365 days of the day the line was published.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** PNCP, Plano de Contratacoes Anual 2025 (item API)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.42 (95% interval 1.29 to 1.57) over a baseline of 8.2%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 34677 in the file, 15180 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 11%: 1693 of 15180 (95% interval 11% to 12%) |
| Baseline 1: same organisations, random days away from the signal's own window | 8.2% (organisation level; after the signal: 12%; n=7061) |
| Baseline 2: matched organisations without the signal | 1.1% (294 control organisations) |
| Same organisations, same length of time just before the signal | 7.0% |
| Lift over random days | 1.42 (95% interval 1.29 to 1.57) |
| Lift over matched organisations | 10.26 (95% interval 8.76 to 12.02) |
| Lead time (signal to tender) | median 109.0 days; middle half 45.0 to 203.0; 83% at least 30 days ahead (n=1693) |
| Real tenders in scope | 18666; caught 1976 (11%); missed 16690 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: smallest plan-line value we act on, in EUR at 0.16 EUR per BRL (balanced = BRL 62,725.59, the legal limit for buying without a tender)
Fewer false alarms: raise the minimum value: keep only large signals. Fewer misses: lower the minimum value: let smaller signals through.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 160000 | 5207 | 13% (695) | 4.8% (894 of 18666) | 1.29 |
| balanced | 10036 | 15180 | 11% (1693) | 11% (1976 of 18666) | 1.42 |
| wide | 0 | 32300 | 6.9% (2232) | 13% (2391 of 18666) | 1.45 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 15180 scoreable signals (need 30)
- PASS **hit rate**: 11%, 95% interval 11% to 12% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.42 (95% interval 1.29 to 1.57) over a baseline of 8.2%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 10.26 (95% interval 8.76 to 12.02) over a baseline of 1.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 109.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-02-14: before 9.5% (1011 of 10630), after 15% (682 of 4550)

## Leakage
- Signals with any linked tender: 2302. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 55 (3.2%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-02-14: before 9.5% (1011 of 10630), after 15% (682 of 4550). Holds.

## Organisations
- 558 organisations in the signals, 548 found as buyers in the corpus (541 exact name, 0 by name inside name, 7 by key words, 0 by national id); 10 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-11-14: UASG 170069 SUPERINTENDÊNCIA DE ADMINISTRAÇÃO DO MF - SE, Contratação de assistente administrativo I | SERVIÇOS ADMINISTRATIVOS DO GOVERNO (170069-45/2025). [source](https://pncp.gov.br/app/pca/00394460000141/2025#170069-45/2025)  
  **Predicted** If a buying unit's annual plan (PCA) lists a future purchase worth more than the direct-purchase limit (BRL 62,725.59), expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 365 days of the day the line was published. Window closes 2025-11-14.  
  **Happened** 2024-12-03, 19 days later: UASG 170069 SUPERINTENDÊNCIA DE ADMINISTRAÇÃO DO MF - SE, Contratação de empresa especializada na prestação, de forma contínua, de serviços terceirizados de Assistente Administrativo I, a fim de garantir a execução dos serviços nas dependências da Superintendência Regional de Administração no Estado de Serg. [pncp:00394460000141-1-001940/2024](https://pncp.gov.br/app/editais/00394460000141/2024/1940)
- **Saw** 2025-02-27: UASG 200334 COORDENACAO DE ADMINISTRACAO-COAD, Aquisição de coletes balísticos | EQUIPAMENTO PARA SEGURANÇA E SALVAMENTO (200334-211/2025). [source](https://pncp.gov.br/app/pca/00394494000136/2025#200334-211/2025)  
  **Predicted** If a buying unit's annual plan (PCA) lists a future purchase worth more than the direct-purchase limit (BRL 62,725.59), expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 365 days of the day the line was published. Window closes 2026-02-27.  
  **Happened** 2025-06-16, 109 days later: UASG 200334 COORDENACAO DE ADMINISTRACAO-COAD, Aquisição de coletes balísticos de utilização velada e ostensiva.. [pncp:00394494000136-1-001567/2024](https://pncp.gov.br/app/editais/00394494000136/2024/1567)
- **Saw** 2025-02-28: UASG 240105 INSTIT.NACIONAL DE PESQUISA DA AMAZONIA/MCT, Processo para Aquisição de Alimentação Humana | ALIMENTOS ESPECIAIS DIETÉTICOS E PREPARADOS ALIMENTÍCIOS (240105-64/2025). [source](https://pncp.gov.br/app/pca/01263896000164/2025#240105-64/2025)  
  **Predicted** If a buying unit's annual plan (PCA) lists a future purchase worth more than the direct-purchase limit (BRL 62,725.59), expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 365 days of the day the line was published. Window closes 2026-02-28.  
  **Happened** 2025-09-19, 203 days later: UASG 240105 INSTIT.NACIONAL DE PESQUISA DA AMAZONIA/MCT, Aquisição de Alimentação Humana (proteínas). [pncp:01263896000164-1-000666/2025](https://pncp.gov.br/app/editais/01263896000164/2025/666)
- **Saw** 2025-05-07: UASG 120039 MAER-GRUPAMENTO DE APOIO/RJ, Contratação de empresa especializada para forneciment e estruturas metálicas arquivos deslizantes | SERVIÇOS DE INSTALAÇÃO(À EXCEÇÃO DA CONSTRUÇÃO) (120039-147/2025). [source](https://pncp.gov.br/app/pca/00394429000100/2025#120039-147/2025)  
  **Predicted** If a buying unit's annual plan (PCA) lists a future purchase worth more than the direct-purchase limit (BRL 62,725.59), expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 365 days of the day the line was published. Window closes 2026-05-07.  
  **Happened** 2026-03-03, 300 days later: UASG 120039 MAER-GRUPAMENTO DE APOIO/RJ, Contratação de serviços de instalação com fornecimento de arquivos deslizantes e soluções metálicas de armazenagem para o Parque de Material de Eletrônica da Aeronáutica do Rio de Janeiro (PAME-RJ).. [pncp:00394429000100-1-000305/2026](https://pncp.gov.br/app/editais/00394429000100/2026/305)
- **Saw** 2025-11-11: UASG 130017 LABORATORIO NACIONAL AGROPECUARIO NO PARA, Material biológico para o LFDA-PA | SUBSTÂNCIAS PARA DIAGNÓSTICO "IN VITRO",  REAGENTES,  CONJUNTOS E JOGOS PARA TESTE (130017-65/2025). [source](https://pncp.gov.br/app/pca/00396895000125/2025#130017-65/2025)  
  **Predicted** If a buying unit's annual plan (PCA) lists a future purchase worth more than the direct-purchase limit (BRL 62,725.59), expect a competitive tender (pregao or concorrencia) from the same unit whose object has the plan line's two or three most distinctive object words within 365 days of the day the line was published. Window closes 2026-11-11.  
  **Happened** 2025-12-26, 45 days later: UASG 130017 LABORATORIO NACIONAL AGROPECUARIO NO PARA, Aquisição de material biológico para atender a unidade analítica de Microbiologia de Alimentos e Água do LFDAPA.. [pncp:00396895000125-1-000710/2025](https://pncp.gov.br/app/editais/00396895000125/2025/710)

Signals with no tender (false alarms): 2024-02-17 UASG 200392 SUPERINTENDENCIA REG.DEP.POLICIA FEDERAL - CE (200392-1/2025); 2024-05-15 UASG 120013 MAER-GR.IMP.CENT.DE LANCAM.DE ALCANTARA/MA (120013-43/2025); 2025-01-17 UASG 935002 TRIBUNAL DE CONTAS DO ESTADO DE RONDONIA (935002-20/2025).
Tenders with no signal (misses): [pncp:00394429000100-1-003185/2026](https://pncp.gov.br/app/editais/00394429000100/2026/3185) 2026-11-27; [pncp:00394429000100-1-003186/2026](https://pncp.gov.br/app/editais/00394429000100/2026/3186) 2026-11-27; [pncp:00394429000100-1-003187/2026](https://pncp.gov.br/app/editais/00394429000100/2026/3187) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2024-01-02 to 2026-11-27; plus lab/corpus_extra/w4pw-br-compras-2025.jsonl (161052 tenders). Thresholds: lab/bench.py, top of file.
