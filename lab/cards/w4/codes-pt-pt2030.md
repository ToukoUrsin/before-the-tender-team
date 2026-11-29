# PARTIAL: Portugal 2030: operation code in the published list of approved operations (ERDF / Cohesion Fund)

**Idea.** When a Portuguese public body gets a Portugal 2030 operation approved, the operation code is in the published list and the tender that spends the money quotes it.
**Rule.** If a Portugal 2030 operation (ERDF or Cohesion Fund) appears with its operation code in the published list of approved operations, expect a tender from the beneficiary quoting the code on TED within 540 days. (Cautious setting 365 days, wide setting 730 days.)
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** Portugal 2030 Lista de Operações Aprovadas (versions kept on the Lisboa 2030 site)

**Verdict: PARTIAL.** fails: hit rate (0.2%, 95% interval 0.1% to 0.5% (lower end must reach 10%)); fails: the code is not in tenders before the signal (14 of 30 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.09 (95% interval 1.01 to 1.17) over a baseline of 79%; need 1.5 with the lower end above 1.2); fails: signal really ahead of the tender (33% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)); fails: holds after the cut date (cut 2024-11-26: before 0.3% (2 of 729), after 0.1% (1 of 1035))

| | |
|---|---|
| Signals | 10314 in the file, 1764 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 0.2%: 3 of 1764 (95% interval 0.1% to 0.5%) |
| Baseline 1: same organisations, random days away from the signal's own window | 79% (organisation level; after the signal: 86%; n=296) |
| Baseline 2: matched organisations without the signal | 71% (386 control organisations) |
| Same organisations, same length of time just before the signal | 80% |
| Lift over random days | 1.09 (95% interval 1.01 to 1.17) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.21 (95% interval 1.11 to 1.32) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 21 of 57 codes ever seen in a notice |
| Lead time (signal to tender) | median 253.0 days; middle half 205.5 to 270.5; 100% at least 30 days ahead (n=3) |
| Real tenders in scope | 10664; caught 28 (0.3%); missed 10636 |
| Of those in Viran's dataset | 160 in scope, 4 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 5309 | 0.2% (13) | 0.2% (26 of 10664) | 1.12 |
| balanced | 540 | 1764 | 0.2% (3) | 0.3% (28 of 10664) | 1.09 |
| wide | 730 | 729 | 0.3% (2) | 0.3% (28 of 10664) | 1.05 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1764 scoreable signals (need 30)
- FAIL **hit rate**: 0.2%, 95% interval 0.1% to 0.5% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 14 of 30 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.09 (95% interval 1.01 to 1.17) over a baseline of 79%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- FAIL **signal really ahead of the tender**: 33% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 253.0 days (need 30)
- FAIL **holds after the cut date**: cut 2024-11-26: before 0.3% (2 of 729), after 0.1% (1 of 1035)

## Leakage
- Signals with any linked tender: 30. Tender on or before the signal (and none after): 10. Same procedure as the signal: 0. Share not ahead: 33%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 57; already in a notice on or before the signal date: 21; only ever in awards, direct awards or prior notices (no call): 27.

## Out of time
- cut 2024-11-26: before 0.3% (2 of 729), after 0.1% (1 of 1035). Does not hold.

## Organisations
- 5734 organisations in the signals, 623 found as buyers in the corpus (529 exact name, 18 by name inside name, 76 by key words, 0 by national id); 5111 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-05-23: AGÊNCIA PORTUGUESA DO AMBIENTE, I.P., Migração Sedimentar para a Praia do Vau (Portimão) (PACS-FC-00256500). [source](https://lisboa.portugal2030.pt/wp-content/uploads/sites/14/2024/05/Lisboa2030-Lista-Operacoes-aprovadas_30-abril-2024.xlsx)  
  **Predicted** If a Portugal 2030 operation (ERDF or Cohesion Fund) appears with its operation code in the published list of approved operations, expect a tender from the beneficiary quoting the code on TED within 540 days. (Cautious setting 365 days, wide setting 730 days.). Window closes 2025-11-14.  
  **Happened** 2025-03-07, 288 days later: Agência Portuguesa do Ambiente, I. P., Empreitada de Migração Sedimentar para a Praia do Vau - Portimão. [ted:150321-2025](https://ted.europa.eu/en/notice/-/detail/150321-2025)
- **Saw** 2024-08-14: AGÊNCIA PORTUGUESA DO AMBIENTE, I.P., Reabilitação do Esporão Sul de Espinho (PACS-FC-00465600). [source](https://lisboa.portugal2030.pt/wp-content/uploads/sites/14/2024/08/Lisboa2030_Operacoes-aprovadas_30-junho-2024.xlsx)  
  **Predicted** If a Portugal 2030 operation (ERDF or Cohesion Fund) appears with its operation code in the published list of approved operations, expect a tender from the beneficiary quoting the code on TED within 540 days. (Cautious setting 365 days, wide setting 730 days.). Window closes 2026-02-05.  
  **Happened** 2025-04-24, 253 days later: Agência Portuguesa do Ambiente, I. P., Empreitada de reabilitação do esporão sul de Espinho. [ted:264944-2025](https://ted.europa.eu/en/notice/-/detail/264944-2025)
- **Saw** 2025-02-20: SECRETARIA REGIONAL DE EQUIPAMENTOS E INFRAESTRUTURAS, Unidade Local de Saúde do Porto Santo (M2030-FEDER-01335300). [source](https://lisboa.portugal2030.pt/wp-content/uploads/sites/14/2025/02/Lisboa2030-Lista-Operacoes-aprovadas-_31-janeiro-2025.xlsx)  
  **Predicted** If a Portugal 2030 operation (ERDF or Cohesion Fund) appears with its operation code in the published list of approved operations, expect a tender from the beneficiary quoting the code on TED within 540 days. (Cautious setting 365 days, wide setting 730 days.). Window closes 2026-08-14.  
  **Happened** 2025-07-28, 158 days later: Secretaria Regional de Equipamentos e Infraestruturas, Unidade Local de Saúde do Porto Santo - 2.ª Fase. [ted:490122-2025](https://ted.europa.eu/en/notice/-/detail/490122-2025)

Signals with no tender (false alarms): 2024-02-29 SECRETARIA REGIONAL DO TURISMO, MOBILIDADE E INFRAESTRUTURAS (ACORES2030-FEDER-00245400); 2024-11-26 ZUMUB, S.A. (LISBOA2030-FEDER-01205300); 2025-02-20 MUNICÍPIO DE POMBAL (CENTRO2030-FEDER-01291100).
Tenders with no signal (misses): [ted:824623-2026](https://ted.europa.eu/en/notice/-/detail/824623-2026) 2026-11-27; [ted:825580-2026](https://ted.europa.eu/en/notice/-/detail/825580-2026) 2026-11-27; [ted:826381-2026](https://ted.europa.eu/en/notice/-/detail/826381-2026) 2026-11-27.

## Earlier claim
- {"where": "signals/proof/w3-codes-wide.md, Portugal 2030 operation codes", "n_signals": 5309, "hit_rate": 0.0015, "median_lead_days": -22, "baseline": null, "verdict": "WEAK", "text": "8 of 5,309 ERDF / Cohesion Fund codes listed by 2025-09-19 followed by a TED competition notice"}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
