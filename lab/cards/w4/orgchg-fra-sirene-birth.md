# PARTIAL: France: a new public body appears in the SIRENE register -> its first call for tenders

**Idea.** A newly created public body (merged commune, new syndicate, public-interest group, local public operator) has to buy things under its own name, so its first calls should come soon after it is registered.
**Rule.** If a new French public body is created in the SIRENE register, expect its first call for tenders on TED within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** SIRENE stock file of legal units (INSEE, data.gouv.fr, Licence Ouverte 2.0), 1 Nov 2026 edition

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.12 (95% interval 1.02 to 1.22) over a baseline of 52%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 1.49 (95% interval 1.35 to 1.66) over a baseline of 39%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 1896 in the file, 795 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 58%: 465 of 795 (95% interval 55% to 62%) |
| Baseline 1: same organisations, random days away from the signal's own window | 52% (organisation level; after the signal: 58%; n=795) |
| Baseline 2: matched organisations without the signal | 39% (604 control organisations) |
| Same organisations, same length of time just before the signal | 47% |
| Lift over random days | 1.12 (95% interval 1.02 to 1.22) |
| Lift over matched organisations | 1.49 (95% interval 1.35 to 1.66) |
| Lead time (signal to tender) | median 79.0 days; middle half 14.0 to 284.0; 66% at least 30 days ahead (n=465) |
| Real tenders in scope | 16633; caught 4521 (27%); missed 12112 |
| Of those in Viran's dataset | 57 in scope, 4 caught |

## What to tune: how long we wait for the new body's first call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 183 | 865 | 38% (328) | 16% (2681 of 16633) | 0.95 |
| balanced | 365 | 795 | 58% (465) | 27% (4521 of 16633) | 1.12 |
| wide | 730 | 665 | 68% (454) | 44% (7323 of 16633) | 1.06 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 795 scoreable signals (need 30)
- PASS **hit rate**: 58%, 95% interval 55% to 62% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.12 (95% interval 1.02 to 1.22) over a baseline of 52%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.49 (95% interval 1.35 to 1.66) over a baseline of 39%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 1896 of 1896 dates are estimates; scored 30 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 79.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-01-31: before 58% (353 of 609), after 60% (112 of 186)

## Leakage
- Signals with any linked tender: 652. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 86 (18%). Signals dated by an archive copy or an estimate: 1896. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-01-31: before 58% (353 of 609), after 60% (112 of 186). Holds.

## Organisations
- 1896 organisations in the signals, 885 found as buyers in the corpus (61 exact name, 402 by name inside name, 219 by key words, 203 by national id); 1011 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-01-31: SECRETARIAT GENERAL COMMUN DEPARTEMENTAL LOIR-ET-CHER, New public legal unit in SIRENE, legal category 7172 (service deconcentre departemental) (130027535). [source](https://recherche-entreprises.api.gouv.fr/search?q=130027535&minimal=true)  
  **Predicted** If a new French public body is created in the SIRENE register, expect its first call for tenders on TED within 730 days. Window closes 2022-01-31.  
  **Happened** 2021-11-12, 285 days later: prefecture de la reunion, fourniture et livraison de matériels informatiques de bureautique. [ted:576636-2021](https://ted.europa.eu/en/notice/-/detail/576636-2021)
- **Saw** 2022-10-01: LYCEE POLYVALENT SIMONE DE BEAUVOIR, New public legal unit in SIRENE, legal category 7331 (EPLE) (200096600). [source](https://recherche-entreprises.api.gouv.fr/search?q=200096600&minimal=true)  
  **Predicted** If a new French public body is created in the SIRENE register, expect its first call for tenders on TED within 730 days. Window closes 2023-10-01.  
  **Happened** 2023-07-12, 284 days later: lycée polyvalent Simone Veil, achat de produits surgeles 2024 à 2026 - groupement de commandes établissements publics d'enseignement de Corrèze et Haute-Vienne. [ted:421871-2023](https://ted.europa.eu/en/notice/-/detail/421871-2023)
- **Saw** 2022-12-07: CAISSE DES ECOLES DE LUCAY-LE-MALE, New public legal unit in SIRENE, legal category 7362 (caisse credit municipal) (200099067). [source](https://recherche-entreprises.api.gouv.fr/search?q=200099067&minimal=true)  
  **Predicted** If a new French public body is created in the SIRENE register, expect its first call for tenders on TED within 730 days. Window closes 2023-12-07.  
  **Happened** 2022-12-21, 14 days later: caisse des Ecoles, livraison De Formules Dejeuner Pour Les Membres Du Personnel De Creche. [ted:711676-2022](https://ted.europa.eu/en/notice/-/detail/711676-2022)
- **Saw** 2023-04-22: CENTRE COMMUNAL D ACTION SOCIALE DE MONTBOLO, New public legal unit in SIRENE, legal category 7361 (CCAS) (200103067). [source](https://recherche-entreprises.api.gouv.fr/search?q=200103067&minimal=true)  
  **Predicted** If a new French public body is created in the SIRENE register, expect its first call for tenders on TED within 730 days. Window closes 2024-04-21.  
  **Happened** 2023-04-26, 4 days later: cc de pont audemer val de risle, fourniture et acheminement d'électricité. [ted:249749-2023](https://ted.europa.eu/en/notice/-/detail/249749-2023)
- **Saw** 2025-03-31: ECOLE NATIONALE SUPERIEURE D'ARCHITECTURE DE LA REUNION, New public legal unit in SIRENE, legal category 7384 (autre EP national enseignement) (940431091). [source](https://recherche-entreprises.api.gouv.fr/search?q=940431091&minimal=true)  
  **Predicted** If a new French public body is created in the SIRENE register, expect its first call for tenders on TED within 730 days. Window closes 2026-03-31.  
  **Happened** 2025-06-18, 79 days later: ECOLE NATIONALE SUPERIEURE D'ARCHITECTURE DE NANCY, Marché de maitrise d'uvre pour travaux d'amélioration de l'enveloppe énergétique du bâtiment de l'ENSA de Nancy. [ted:393148-2025](https://ted.europa.eu/en/notice/-/detail/393148-2025)

Signals with no tender (false alarms): 2025-10-29 GROUPEMENT DE COOPERATION SOCIALE OU MEDICO-SOCIALE SAD PUBLIC RANCE FREMUR (102458072); 2022-01-31 SYNDICAT ADOUR MIDOUZE (200096725); 2022-01-31 EPIC PORT DE ROSCOFF - VIEUX PORT (909290215).
Tenders with no signal (misses): [ted:824903-2026](https://ted.europa.eu/en/notice/-/detail/824903-2026) 2026-11-27; [ted:825040-2026](https://ted.europa.eu/en/notice/-/detail/825040-2026) 2026-11-27; [ted:825080-2026](https://ted.europa.eu/en/notice/-/detail/825080-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
