# PROVEN: Portugal: favourable environmental impact statement (DIA) for a public body's project

**Idea.** An environmental permission step is a dated public record that comes before the works tender of the same project.
**Rule.** If a Portuguese public body receives a favourable (or conditionally favourable) environmental impact statement for a project, expect its works tender naming the same project within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** APA SIAIA register of environmental impact assessment processes (siaia.apambiente.pt), processes with a favourable or conditionally favourable decision

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 101 in the file, 79 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 32%: 25 of 79 (95% interval 22% to 43%) |
| Baseline 1: same organisations, random days away from the signal's own window | 6.1% (organisation level; after the signal: 32%; n=79) |
| Baseline 2: matched organisations without the signal | 0% (66 control organisations) |
| Same organisations, same length of time just before the signal | 12% |
| Lift over random days | 4.78 (95% interval 1.98 to 11.52) |
| Lift over matched organisations | 51.00 (95% interval 3.16 to 823.46) |
| Lead time (signal to tender) | median 239.0 days; middle half 133.0 to 459.0; 92% at least 30 days ahead (n=25) |
| Real tenders in scope | 4655; caught 66 (1.4%); missed 4589 |
| Of those in Viran's dataset | 11 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 93 | 23% (21) | 0.9% (41 of 4655) | 4.00 |
| balanced | 730 | 79 | 32% (25) | 1.4% (66 of 4655) | 4.78 |
| wide | 1095 | 65 | 38% (25) | 1.7% (77 of 4655) | 3.45 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 79 scoreable signals (need 30)
- PASS **hit rate**: 32%, 95% interval 22% to 43% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 4.78 (95% interval 1.98 to 11.52) over a baseline of 6.1%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 51.00 (95% interval 3.16 to 823.46) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 101 of 101 dates are estimates; scored 21 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 239.0 days (need 30)
- PASS **holds after the cut date**: cut 2022-12-29: before 35% (19 of 55), after 25% (6 of 24)

## Leakage
- Signals with any linked tender: 37. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 101. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2022-12-29: before 35% (19 of 55), after 25% (6 of 24). Holds.

## Organisations
- 46 organisations in the signals, 42 found as buyers in the corpus (40 exact name, 2 by name inside name, 0 by key words, 0 by national id); 4 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2020-06-19: Infraestruturas de Portugal, SA, Projeto de Eletrificação da Linha do Algarve no troço Faro – Vila Real de Santo António. [source](https://siaia.apambiente.pt/ProcessoAIA/Detalhes/3291)  
  **Predicted** If a Portuguese public body receives a favourable (or conditionally favourable) environmental impact statement for a project, expect its works tender naming the same project within 730 days. Window closes 2022-06-19.  
  **Happened** 2020-10-30, 133 days later: Infraestruturas de Portugal, SA, Eletrificação da Linha do Algarve no troço Faro / Vila Real de Santo António (E-contratos 45234100). [base:12407/2020](https://dre.pt/application/file/147227797)
- **Saw** 2020-12-17: Municipio de Viseu, Área de Acolhimento Empresarial de Lordosa. [source](https://siaia.apambiente.pt/ProcessoAIA/Detalhes/3335)  
  **Predicted** If a Portuguese public body receives a favourable (or conditionally favourable) environmental impact statement for a project, expect its works tender naming the same project within 730 days. Window closes 2022-12-17.  
  **Happened** 2021-08-13, 239 days later: Municipio de Viseu, Área de Acolhimento Empresarial de Lordosa - 1.ª Fase. [base:10488/2021](https://dre.pt/application/file/169622112)
- **Saw** 2021-10-11: Município de Vila Flor, Barragem Redonda das Olgas. [source](https://siaia.apambiente.pt/ProcessoAIA/Detalhes/3381)  
  **Predicted** If a Portuguese public body receives a favourable (or conditionally favourable) environmental impact statement for a project, expect its works tender naming the same project within 730 days. Window closes 2023-10-11.  
  **Happened** 2023-03-20, 525 days later: Município de Vila Flor, Concurso Público - 01/2023 - Construção das Infraestruturas Hidráulicas do Aproveitamento Hidroagrícola de Freixiel ( Lotes ). [base:4274/2023](https://dre.pt/application/file/210454657)
- **Saw** 2021-11-26: Município de Vouzela, Ampliação da Zona Industrial de Monte Cavalo. [source](https://siaia.apambiente.pt/ProcessoAIA/Detalhes/3614)  
  **Predicted** If a Portuguese public body receives a favourable (or conditionally favourable) environmental impact statement for a project, expect its works tender naming the same project within 730 days. Window closes 2023-11-26.  
  **Happened** 2023-02-28, 459 days later: Município de Vouzela, EOP202304 - Zona Industrial do Monte Cavalo - Ampliação Sul. [base:2971/2023](https://dre.pt/application/file/207989917)
- **Saw** 2023-03-31: Metro do Porto, SA, Linha Casa da Música – Santo Ovídio (Linha Rubi). [source](https://siaia.apambiente.pt/ProcessoAIA/Detalhes/3532)  
  **Predicted** If a Portuguese public body receives a favourable (or conditionally favourable) environmental impact statement for a project, expect its works tender naming the same project within 730 days. Window closes 2025-03-30.  
  **Happened** 2023-05-12, 42 days later: Metro do Porto, S. A., CONCURSO PÚBLICO PARA A EMPREITADA DE EXECUÇÃO DA LINHA RUBI: CASA DA MÚSICA - SANTO OVÍDIO. [ted:280489-2023](https://ted.europa.eu/en/notice/-/detail/280489-2023)

Signals with no tender (false alarms): 2019-03-08 Metro do Porto, SA; 2021-04-22 APS - Administração dos Portos de Sines e do Algarve, SA; 2023-05-01 METROPOLITANO DE LISBOA, E.P.E.
Tenders with no signal (misses): [ted:802066-2026](https://ted.europa.eu/en/notice/-/detail/802066-2026) 2026-11-18; [base:27549/2026](https://files.diariodarepublica.pt/cp_hora/2026/11/224/419977956.pdf) 2026-11-18; [ted:796636-2026](https://ted.europa.eu/en/notice/-/detail/796636-2026) 2026-11-17.

Corpus: 4,720,359 notices (2,120,847 calls), 2018-01-05 to 2026-11-18; plus lab/corpus_extra/w4pi-pt-base-works.jsonl (6253 tenders). Thresholds: lab/bench.py, top of file.
