# DEAD: Portugal: gazette authorisations for hospitals to commit multi-year spending on a device

**Idea.** A Portuguese hospital needs a published ministerial authorisation before it can commit multi-year money for equipment; the tender for that equipment appears around it.
**Rule.** If the gazette authorises a hospital to commit money for a device class, expect a TED contract notice from that hospital naming the same device class within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Diário da República, Series II: portarias authorising a health body to assume a multi-year charge

**Verdict: DEAD.** no better than the same organisations on a random day: lift 1.07, interval 0.83 to 1.39, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 147 in the file, 139 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 47%: 65 of 139 (95% interval 39% to 55%) |
| Baseline 1: same organisations, random days away from the signal's own window | 44% (organisation level; after the signal: 47%; n=139) |
| Baseline 2: matched organisations without the signal | 9.2% (35 control organisations) |
| Same organisations, same length of time just before the signal | 54% |
| Lift over random days | 1.07 (95% interval 0.83 to 1.39) |
| Lift over matched organisations | 4.92 (95% interval 2.87 to 8.46) |
| Lead time (signal to tender) | median 114.0 days; middle half 65.0 to 239.0; 86% at least 30 days ahead (n=65) |
| Real tenders in scope | 6275; caught 125 (2.0%); missed 6150 |
| Of those in Viran's dataset | 69 in scope, 0 caught |

## What to tune: which authorisations count: only those whose text says the tender is still to be launched, or all
Fewer false alarms: keep only the strictest source. Fewer misses: add the looser sources.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | ["pre_contract_phrase"] | 4 | 100% (4) | 0.4% (25 of 6275) | 1.65 |
| balanced | ["pre_contract_phrase", "general"] | 139 | 47% (65) | 2.0% (125 of 6275) | 1.07 |
| wide | ["pre_contract_phrase", "general"] | 139 | 47% (65) | 2.0% (125 of 6275) | 1.07 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 139 scoreable signals (need 30)
- PASS **hit rate**: 47%, 95% interval 39% to 55% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.07 (95% interval 0.83 to 1.39) over a baseline of 44%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 4.92 (95% interval 2.87 to 8.46) over a baseline of 9.2%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 114.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-01-15: before 43% (44 of 102), after 57% (21 of 37)

## Leakage
- Signals with any linked tender: 69. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 2 (3.1%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-01-15: before 43% (44 of 102), after 57% (21 of 37). Holds.

## Organisations
- 45 organisations in the signals, 45 found as buyers in the corpus (45 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-02-07: Hospital do Espírito Santo de Évora, Autoriza o Hospital do Espírito Santo de Évora, E. P. E., a assumir um encargo plurianual referente à aquisição de reagentes para a deteção e monitorização de parâmetros de imunoquímica (PORTARIA 140/2022). [source](https://diariodarepublica.pt/dr/detalhe/portaria/140-2022-178716245)  
  **Predicted** If the gazette authorises a hospital to commit money for a device class, expect a TED contract notice from that hospital naming the same device class within 365 days. Window closes 2023-02-07.  
  **Happened** 2022-10-04, 239 days later: Hospital do Espírito Santo de Évora, E. P. E., Reagentes para a Imunologia. [ted:540325-2022](https://ted.europa.eu/en/notice/-/detail/540325-2022)
- **Saw** 2022-02-09: Centro Hospitalar Universitário de Lisboa Central, Autoriza o Centro Hospitalar Universitário de Lisboa Central, E. P. E., a assumir um encargo plurianual referente à aquisição de material de eletrofisiologia - cateter de ablação decapolar, quadripolar e mapeamento para 2022 (PORTARIA 210/2022). [source](https://diariodarepublica.pt/dr/detalhe/portaria/210-2022-178860655)  
  **Predicted** If the gazette authorises a hospital to commit money for a device class, expect a TED contract notice from that hospital naming the same device class within 365 days. Window closes 2023-02-09.  
  **Happened** 2022-12-27, 321 days later: Centro Hospitalar Universitário Lisboa Central, E. P. E., Concurso Público Internacional N.º 1-2.0058/23 tendente ao fornecimento de Material de Eletrofisiologia - Cateter de Ablação Decapolar, Quadripolar e Mapeamento. [ted:729140-2022](https://ted.europa.eu/en/notice/-/detail/729140-2022)
- **Saw** 2023-12-04: Instituto Português de Oncologia de Coimbra Francisco Gentil, Autoriza o Instituto Português de Oncologia de Coimbra Francisco Gentil, E. P. E., a assumir um encargo plurianual referente à aquisição de reagentes para laboratório de patologia clínica com cedência de equipamentos - hematologia (PORTARIA 746/2023). [source](https://diariodarepublica.pt/dr/detalhe/portaria/746-2023-225124694)  
  **Predicted** If the gazette authorises a hospital to commit money for a device class, expect a TED contract notice from that hospital naming the same device class within 365 days. Window closes 2024-12-03.  
  **Happened** 2024-03-27, 114 days later: Instituto Português de Oncologia de Coimbra Francisco Gentil, E. P. E., Reagentes para Serviço de Patologia Clinica com disponibilização de equipamentos – Hematologia. [ted:184264-2024](https://ted.europa.eu/en/notice/-/detail/184264-2024)
- **Saw** 2024-01-15: Centro Hospitalar de Lisboa Ocidental, Autoriza o Centro Hospitalar de Lisboa Ocidental, E. P. E., a assumir um encargo plurianual referente à aquisição de reagentes para deteção de poliomavírus BKV, JCV e vírus do CMV, com colocação de equipamento no laboratório de biologia molecular do Serviço de Patologia Clínica (PORTARIA 62/2024). [source](https://diariodarepublica.pt/dr/detalhe/portaria/62-2024-836630798)  
  **Predicted** If the gazette authorises a hospital to commit money for a device class, expect a TED contract notice from that hospital naming the same device class within 365 days. Window closes 2025-01-14.  
  **Happened** 2024-03-20, 65 days later: Unidade Local de Saúde de Lisboa Ocidental, E.P.E., Aquisição de Reagentes para realização de Testes Genéticos e de Biologia Molecular através da técnica RT-PCR. [ted:167585-2024](https://ted.europa.eu/en/notice/-/detail/167585-2024)
- **Saw** 2025-11-21: Unidade Local de Saúde de Santa Maria, Autoriza a Unidade Local de Saúde de Santa Maria, E. P. E., a assumir um encargo para o ano de 2026, referente à ampliação do Hospital de Dia de Hematologia. (PORTARIA 682/2025/2). [source](https://diariodarepublica.pt/dr/detalhe/portaria/682-2025-947237965)  
  **Predicted** If the gazette authorises a hospital to commit money for a device class, expect a TED contract notice from that hospital naming the same device class within 365 days. Window closes 2026-11-21.  
  **Happened** 2025-12-05, 14 days later: Unidade Local de Saúde de Santa Maria, EPE, 261A000029 - Reagentes para o Laboratório de Hematologia (Subpopulações linfocitárias) para a técnica de citometria de fluxo, englobando a colocação, instalação e montagem de equipamentos. [ted:807484-2025](https://ted.europa.eu/en/notice/-/detail/807484-2025)

Signals with no tender (false alarms): 2021-01-06 Centro Hospitalar Universitário de Lisboa Central (PORTARIA 5/2021); 2022-02-10 Centro Hospitalar do Baixo Vouga (PORTARIA 231/2022); 2023-12-06 Unidade Local de Saúde do Litoral Alentejano (PORTARIA 753/2023).
Tenders with no signal (misses): [ted:826582-2026](https://ted.europa.eu/en/notice/-/detail/826582-2026) 2026-11-27; [ted:827180-2026](https://ted.europa.eu/en/notice/-/detail/827180-2026) 2026-11-27; [ted:827326-2026](https://ted.europa.eu/en/notice/-/detail/827326-2026) 2026-11-27.

## Earlier claim
- {"where": "signals/proof/permission-registers-2.md; signals_summary.csv row permission-registers-2", "n_signals": 82, "hit_rate": 0.37, "median_lead_days": 98, "baseline": 0.24, "verdict": "PARTIAL", "text": "general cohort Jul 2023 to Nov 2025: 30 of 82 (37%) followed by a same-hospital same-class tender within 365 days with none in the 180 days before; 25 (30%) came after the tender; placebo 24%; pre-contract subtype: 7 of 9 heavy-equipment authorisations followed by the tender in 6 to 81 days (eye-checked)"}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
