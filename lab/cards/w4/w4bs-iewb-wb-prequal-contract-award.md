# PROVEN: World Bank: prequalification notice, then the contract award notice for the same contract

**Idea.** After a prequalification the invitation goes to the prequalified firms only; the next public document is usually the contract award notice.
**Rule.** If a World Bank borrower publishes a prequalification (or initial selection) notice, expect a contract award notice for the same contract on the bank's notice list within 1095 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** World Bank procurement notices API, notice type 'Invitation for Prequalification'

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 529 in the file, 431 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 22%: 93 of 431 (95% interval 18% to 26%) |
| Baseline 1: same organisations, random days away from the signal's own window | 15% (organisation level; after the signal: 41%; n=395) |
| Baseline 2: matched organisations without the signal | 13% (263 control organisations) |
| Same organisations, same length of time just before the signal | 24% |
| Lift over random days | 2.65 (95% interval 2.04 to 3.44) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 3.23 (95% interval 2.39 to 4.35) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 0 of 158 codes ever seen in a notice |
| Lead time (signal to tender) | median 643.0 days; middle half 491.0 to 823.0; 98% at least 30 days ahead (n=93) |
| Real tenders in scope | 0; caught 0 (n/a); missed 0 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 730 | 463 | 16% (75) | n/a (0 of 0) | 2.83 |
| balanced | 1095 | 431 | 22% (93) | n/a (0 of 0) | 2.65 |
| wide | 1460 | 403 | 20% (81) | n/a (0 of 0) | 2.68 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 431 scoreable signals (need 30)
- PASS **hit rate**: 22%, 95% interval 18% to 26% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 158 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 2.65 (95% interval 2.04 to 3.44) over a baseline of 15%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 643.0 days (need 30)
- PASS **holds after the cut date**: cut 2017-12-18: before 3.0% (9 of 302), after 65% (84 of 129)

## Leakage
- Signals with any linked tender: 158. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 158; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2017-12-18: before 3.0% (9 of 302), after 65% (84 of 129). Holds.

## Organisations
- 284 organisations in the signals, 261 found as buyers in the corpus (251 exact name, 0 by name inside name, 10 by key words, 0 by national id); 23 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2018-04-11: World Bank project P146330 (Nigeria), NTP-TR2 | Rehabilitation and Reinforcement 330/132kV Transmission Substations (Package 2) | power | Western and Central Africa | RFB | applications due 2018-06-13 (PQAOP00051641). [source](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00051641)  
  **Predicted** If a World Bank borrower publishes a prequalification (or initial selection) notice, expect a contract award notice for the same contract on the bank's notice list within 1095 days. Window closes 2021-04-10.  
  **Happened** 2020-11-05, 939 days later: World Bank project P146330 (Nigeria), Rehabilitation and Reinforcement 330/132kV Transmission Substations (Package 2). [OP00103947](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00103947)
- **Saw** 2018-05-10: World Bank project P156186 (Senegal), SN-AGEROUTE-58879-CW-RFB | Travaux de réalisation des infrastructures routières et des équipements connexes (Pôles d'échanges, Stations, Dépôt, Terminaux, Systèmes d'Aide à l'Exploitation | rail, ports, airports | Western and Central Africa | RFB | applications due 2018-07-10 (PQAOP00052838). [source](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00052838)  
  **Predicted** If a World Bank borrower publishes a prequalification (or initial selection) notice, expect a contract award notice for the same contract on the bank's notice list within 1095 days. Window closes 2021-05-09.  
  **Happened** 2019-06-22, 408 days later: World Bank project P156186 (Senegal), Travaux de réalisation des infrastructures routières et des équipements connexes (Pôles d'échanges, Stations, Dépôt, Terminaux, Systèmes d'Aide à l'Exploitation et d'Information aux Voyageurs (SAEIV) et de Billettique) du projet pilote Bus Rapid Transit. [OP00074298](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00074298)
- **Saw** 2019-11-04: World Bank project P150361 (Tanzania), TZ-DAWASA-91667-CW-RFB | Dar es Salaam Performance Based Water Loss Reduction and Management Contract | water, sanitation, irrigation, dams | Eastern and Southern Africa | RFB | applications due 2019-12-10 (PQAOP00079766). [source](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00079766)  
  **Predicted** If a World Bank borrower publishes a prequalification (or initial selection) notice, expect a contract award notice for the same contract on the bank's notice list within 1095 days. Window closes 2022-11-03.  
  **Happened** 2022-02-04, 823 days later: World Bank project P150361 (Tanzania), Dar es Salaam Performance Based Water Loss Reduction and Management Contract. [OP00164890](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00164890)
- **Saw** 2020-12-16: World Bank project P171793 (Niger), NE-ENNC-195842-CW-RFB | Travaux de la Réhabilitation et l’Entretien Pluriannuel du Corridor Transaharien (RN 11 Nord) entre Agadez et Zinder | roads and bridges | Western and Central Africa | RFB | applications due 2021-01-20 (PQAOP00109507). [source](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00109507)  
  **Predicted** If a World Bank borrower publishes a prequalification (or initial selection) notice, expect a contract award notice for the same contract on the bank's notice list within 1095 days. Window closes 2023-12-16.  
  **Happened** 2022-09-20, 643 days later: World Bank project P171793 (Niger), Travaux de la Réhabilitation et l’Entretien Pluriannuel du Corridor Transaharien (RN 11 Nord) entre Agadez et Zinder. [OP00197525](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00197525)
- **Saw** 2022-08-15: World Bank project P167798 (Western and Central Africa), TD-CCTCP-274901-CW-RFB | Marchés MROR pour les travaux de réhabilitation et d’entretien en deux (02) lots des tronçons (01) N’Djamena – Guelendeng (y compris le Pont de Moulkou et le co | roads and bridges | Western and Central Africa | RFB | applications due 2022-10-17 (PQAOP00191250). [source](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00191250)  
  **Predicted** If a World Bank borrower publishes a prequalification (or initial selection) notice, expect a contract award notice for the same contract on the bank's notice list within 1095 days. Window closes 2025-08-14.  
  **Happened** 2023-12-19, 491 days later: World Bank project P167798 (Western and Central Africa), Marchés MROR pour les travaux de réhabilitation et d’entretien en deux (02) lots des tronçons (01) N’Djamena – Guelendeng (y compris le Pont de Moulkou et le contrôle de la charge à l’essieu) et (02) Bongor-Kélo-Moundou- frontière Cameroun. [OP00264206](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00264206)

Signals with no tender (false alarms): 2023-11-23 World Bank project P164920 (Tanzania) (PQAOP00259342); 2014-07-09 World Bank project P096360 (Angola) (PQAOP00028146); 2012-01-09 World Bank project P090990 (Indonesia) (PQAOP00012872).

Corpus: 4,720,359 notices (2,120,847 calls), 2005-08-30 to 2026-11-27; plus lab/corpus_extra/w4bs-iewb-wb-notices.jsonl (62955 tenders). Thresholds: lab/bench.py, top of file.
