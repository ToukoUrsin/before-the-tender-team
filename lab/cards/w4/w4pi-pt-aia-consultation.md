# PROVEN: Portugal: environmental impact public consultation opened for a public body's project

**Idea.** An environmental permission step is a dated public record that comes before the works tender of the same project.
**Rule.** If a Portuguese public body (infrastructure manager, water company, port, municipality, metro) has its project put to environmental impact public consultation on participa.pt, expect its works tender naming the same project within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** participa.pt, all consultations of type "Avaliação de Impacte Ambiental" (sub-type assessment procedure)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 103 in the file, 89 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 25%: 22 of 89 (95% interval 17% to 35%) |
| Baseline 1: same organisations, random days away from the signal's own window | 7.9% (organisation level; after the signal: 25%; n=89) |
| Baseline 2: matched organisations without the signal | 0% (80 control organisations) |
| Same organisations, same length of time just before the signal | 1.4% |
| Lift over random days | 2.99 (95% interval 1.38 to 6.46) |
| Lift over matched organisations | 45.00 (95% interval 2.77 to 730.61) |
| Lead time (signal to tender) | median 338.5 days; middle half 230.2 to 514.8; 100% at least 30 days ahead (n=22) |
| Real tenders in scope | 3984; caught 52 (1.3%); missed 3932 |
| Of those in Viran's dataset | 21 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 96 | 14% (13) | 0.6% (25 of 3984) | 1.94 |
| balanced | 730 | 89 | 25% (22) | 1.3% (52 of 3984) | 2.99 |
| wide | 1095 | 75 | 31% (23) | 1.7% (69 of 3984) | 2.79 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 89 scoreable signals (need 30)
- PASS **hit rate**: 25%, 95% interval 17% to 35% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.99 (95% interval 1.38 to 6.46) over a baseline of 7.9%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 45.00 (95% interval 2.77 to 730.61) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 338.5 days (need 30)
- PASS **holds after the cut date**: cut 2023-03-20: before 27% (17 of 62), after 19% (5 of 27)

## Leakage
- Signals with any linked tender: 30. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-03-20: before 27% (17 of 62), after 19% (5 of 27). Holds.

## Organisations
- 46 organisations in the signals, 42 found as buyers in the corpus (41 exact name, 1 by name inside name, 0 by key words, 0 by national id); 4 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2019-12-05: Infraestruturas de Portugal, SA, Projeto de Eletrificação da Linha do Algarve no troço Faro – Vila Real de Santo António. [source](https://participa.pt/pt/consulta/eletrificacao-da-linha-do-algarve-no-troco-faro-vila-real-de-santo)  
  **Predicted** If a Portuguese public body (infrastructure manager, water company, port, municipality, metro) has its project put to environmental impact public consultation on participa.pt, expect its works tender naming the same project within 730 days. Window closes 2021-12-04.  
  **Happened** 2020-10-30, 330 days later: Infraestruturas de Portugal, SA, Eletrificação da Linha do Algarve no troço Faro / Vila Real de Santo António (E-contratos 45234100). [base:12407/2020](https://dre.pt/application/file/147227797)
- **Saw** 2020-05-12: Infraestruturas de Portugal, SA, AIA 3319 Eletrificação da Linha do Algarve no troço Tunes – Lagos. [source](https://participa.pt/pt/consulta/aia-3319-eletrificacao-da-linha-do-algarve-no-troco-tunes-lagos)  
  **Predicted** If a Portuguese public body (infrastructure manager, water company, port, municipality, metro) has its project put to environmental impact public consultation on participa.pt, expect its works tender naming the same project within 730 days. Window closes 2022-05-12.  
  **Happened** 2020-12-21, 223 days later: Infraestruturas de Portugal, SA, Empreitada da 'Linha do Algarve - troço Tunes/Lagos - Eletrificação' (Processo n.º 10003896). [base:14887/2020](https://dre.pt/application/file/151735440)
- **Saw** 2021-07-15: Município de Oliveira do Bairro, Unidade de Execução da Ampliação da Zona Industrial de Vila Verde. [source](https://participa.pt/pt/consulta/ampliacao-da-zona-industrial-de-vila-verde)  
  **Predicted** If a Portuguese public body (infrastructure manager, water company, port, municipality, metro) has its project put to environmental impact public consultation on participa.pt, expect its works tender naming the same project within 730 days. Window closes 2023-07-15.  
  **Happened** 2021-12-03, 141 days later: Município de Oliveira do Bairro, Expansão Norte da Zona Industrial de Vila Verde. [base:15224/2021](https://dre.pt/application/file/175398388)
- **Saw** 2023-05-18: Agência Portuguesa do Ambiente, IP, Alimentação artificial da praia no troço costeiro a sul da Figueira da Foz (Cova Gala-Costa de Lavos). [source](https://participa.pt/pt/consulta/alimentacao-artificial-da-praia-troco-costeiro-a-sul-da-figueira-da-foz-cova-gala-costa-de-lavos)  
  **Predicted** If a Portuguese public body (infrastructure manager, water company, port, municipality, metro) has its project put to environmental impact public consultation on participa.pt, expect its works tender naming the same project within 730 days. Window closes 2025-05-17.  
  **Happened** 2025-01-07, 600 days later: Agência Portuguesa do Ambiente, I. P., Empreitada de Alimentação Artificial de Praia no Troço Costeiro a Sul da Figueira da
Foz (Cova-Gala Costa de Lavos).. [ted:6414-2025](https://ted.europa.eu/en/notice/-/detail/6414-2025)
- **Saw** 2023-10-12: Infraestruturas de Portugal, SA, Linha do Alentejo - Modernização e Duplicação do Troço Poçeirão - Bombel. [source](https://participa.pt/pt/consulta/linha-do-alentejo-modernizacao-e-duplicacao-do-troco-poceirao-bombel)  
  **Predicted** If a Portuguese public body (infrastructure manager, water company, port, municipality, metro) has its project put to environmental impact public consultation on participa.pt, expect its works tender naming the same project within 730 days. Window closes 2025-10-11.  
  **Happened** 2025-01-29, 475 days later: Infraestruturas de Portugal, S. A., Empreitada LINHA DO ALENTEJO MODERNIZAÇÃO E DUPLICAÇÃO DO TROÇO POCEIRÃO-BOMBEL. [ted:60435-2025](https://ted.europa.eu/en/notice/-/detail/60435-2025)

Signals with no tender (false alarms): 2019-01-03 REN - REDE ELÉCTRICA NACIONAL, S.A.; 2021-05-28 Infraestruturas de Portugal, SA; 2023-03-20 Agência Portuguesa do Ambiente, IP.
Tenders with no signal (misses): [ted:802066-2026](https://ted.europa.eu/en/notice/-/detail/802066-2026) 2026-11-18; [base:27549/2026](https://files.diariodarepublica.pt/cp_hora/2026/11/224/419977956.pdf) 2026-11-18; [ted:796636-2026](https://ted.europa.eu/en/notice/-/detail/796636-2026) 2026-11-17.

Corpus: 4,720,359 notices (2,120,847 calls), 2018-01-05 to 2026-11-18; plus lab/corpus_extra/w4pi-pt-base-works.jsonl (6253 tenders). Thresholds: lab/bench.py, top of file.
