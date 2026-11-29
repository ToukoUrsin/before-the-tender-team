# DEAD: NL: water board, project plan under the Water Act, step "final decision" (Waterschapsblad)

**Idea.** When a Dutch water board announces in the Waterschapsblad that a project plan under the Water Act (projectplan Waterwet) or project decision (projectbesluit) reaches the step where the final decision is announced (vastgesteld, definitief, goedkeuring), a works call for tenders from the body that builds it, naming the same project, follows.
**Rule.** If a Dutch water board announces that a project plan under the Water Act reaches the step where the final decision is announced (vastgesteld, definitief, goedkeuring), expect a works call for tenders from the building body naming the same project within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Officiele bekendmakingen (Waterschapsblad), search service SRU of the national repository, open, no key

**Verdict: DEAD.** almost never followed by a tender: 1.0% of 797, interval tops out at 2.0%

| | |
|---|---|
| Signals | 813 in the file, 797 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 1.0%: 8 of 797 (95% interval 0.5% to 2.0%) |
| Baseline 1: same organisations, random days away from the signal's own window | 0.9% (organisation level; after the signal: 1.2%; n=675) |
| Baseline 2: matched organisations without the signal | 0% (66 control organisations) |
| Same organisations, same length of time just before the signal | 3.8% |
| Lift over random days | 1.28 (95% interval 0.47 to 3.52) |
| Lift over matched organisations | 17.00 (95% interval 0.98 to 294.05) |
| Lead time (signal to tender) | median 216.5 days; middle half 74.5 to 361.0; 75% at least 30 days ahead (n=8) |
| Real tenders in scope | 539; caught 16 (3.0%); missed 523 |
| Of those in Viran's dataset | 10 in scope, 0 caught |

## What to tune: how long we wait for the works tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 813 | 1.0% (8) | 2.0% (11 of 539) | 1.97 |
| balanced | 730 | 797 | 1.0% (8) | 3.0% (16 of 539) | 1.28 |
| wide | 1095 | 715 | 0.7% (5) | 3.5% (19 of 539) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 797 scoreable signals (need 30)
- FAIL **hit rate**: 1.0%, 95% interval 0.5% to 2.0% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.28 (95% interval 0.47 to 3.52) over a baseline of 0.9%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 17.00 (95% interval 0.98 to 294.05) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 216.5 days (need 30)
- PASS **holds after the cut date**: cut 2023-04-28: before 0.5% (3 of 560), after 2.1% (5 of 237)

## Leakage
- Signals with any linked tender: 12. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (12%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-04-28: before 0.5% (3 of 560), after 2.1% (5 of 237). Holds.

## Organisations
- 21 organisations in the signals, 21 found as buyers in the corpus (21 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-02-04: Hoogheemraadschap Hollands Noorderkwartier, final: Bekendmaking vaststelling Projectplan Verbetering Boezemkade Starnmeer (WSB-2021-1347). [source](https://zoek.officielebekendmakingen.nl/wsb-2021-1347.html)  
  **Predicted** If a Dutch water board announces that a project plan under the Water Act reaches the step where the final decision is announced (vastgesteld, definitief, goedkeuring), expect a works call for tenders from the building body naming the same project within 730 days. Window closes 2023-02-04.  
  **Happened** 2022-02-09, 370 days later: Hoogheemraadschap Hollands Noorderkwartier, Verbetering boezemkade Starnmeer. [ted:70315-2022](https://ted.europa.eu/en/notice/-/detail/70315-2022)
- **Saw** 2024-01-23: Waterschap Rijn en IJssel, final: Projectplan Waterwet ‘Herinrichting Berkel Lochem - Almen’ (WSB-2024-1008). [source](https://zoek.officielebekendmakingen.nl/wsb-2024-1008.html)  
  **Predicted** If a Dutch water board announces that a project plan under the Water Act reaches the step where the final decision is announced (vastgesteld, definitief, goedkeuring), expect a works call for tenders from the building body naming the same project within 730 days. Window closes 2026-01-22.  
  **Happened** 2025-01-15, 358 days later: Waterschap Rijn en IJssel, Berkel Lochem Almen - realisatie Hoge Weide. [ted:27188-2025](https://ted.europa.eu/en/notice/-/detail/27188-2025)
- **Saw** 2024-03-29: Hoogheemraadschap De Stichtse Rijnlanden, final: Hoogheemraadschap De Stichtse Rijnlanden – Definitief Projectplan Dijk- en oeververbetering Willeskop Zuid GHIJ (WSB-2024-5877). [source](https://zoek.officielebekendmakingen.nl/wsb-2024-5877.html)  
  **Predicted** If a Dutch water board announces that a project plan under the Water Act reaches the step where the final decision is announced (vastgesteld, definitief, goedkeuring), expect a works call for tenders from the building body naming the same project within 730 days. Window closes 2026-03-29.  
  **Happened** 2024-04-05, 7 days later: waterschap Hoogheemraadschap De Stichtse Rijnlanden, Kadeverbetering GHIJ Willeskop zuidzijde. [ted:200629-2024](https://ted.europa.eu/en/notice/-/detail/200629-2024)
- **Saw** 2024-06-24: Waterschap Aa en Maas, final: Projectplan Waterwet Beekherstel Blauwe Poort – Fase 2 (WSB-2024-13025). [source](https://zoek.officielebekendmakingen.nl/wsb-2024-13025.html)  
  **Predicted** If a Dutch water board announces that a project plan under the Water Act reaches the step where the final decision is announced (vastgesteld, definitief, goedkeuring), expect a works call for tenders from the building body naming the same project within 730 days. Window closes 2026-06-24.  
  **Happened** 2024-06-25, 1 days later: Waterschap Aa en Maas, Beekherstel Blauwe Poort fase 2. [ted:376175-2024](https://ted.europa.eu/en/notice/-/detail/376175-2024)
- **Saw** 2024-09-19: Waterschap Vallei en Veluwe, final: Projectbesluit dijkversterking Grebbedijk (WSB-2024-19741). [source](https://zoek.officielebekendmakingen.nl/wsb-2024-19741.html)  
  **Predicted** If a Dutch water board announces that a project plan under the Water Act reaches the step where the final decision is announced (vastgesteld, definitief, goedkeuring), expect a works call for tenders from the building body naming the same project within 730 days. Window closes 2026-09-19.  
  **Happened** 2025-01-03, 106 days later: Waterschap Vallei en Veluwe, Gebiedsontwikkeling Grebbedijk. [ted:3527-2025](https://ted.europa.eu/en/notice/-/detail/3527-2025)

Signals with no tender (false alarms): 2021-01-05 Waterschap Hunze en Aa's (WSB-2021-6); 2021-12-13 Hoogheemraadschap van Rijnland (WSB-2021-15050); 2023-02-22 Waterschap Limburg (WSB-2023-2134).
Tenders with no signal (misses): [ted:826117-2026](https://ted.europa.eu/en/notice/-/detail/826117-2026) 2026-11-27; [ted:816041-2026](https://ted.europa.eu/en/notice/-/detail/816041-2026) 2026-11-24; [ted:808040-2026](https://ted.europa.eu/en/notice/-/detail/808040-2026) 2026-11-20.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
