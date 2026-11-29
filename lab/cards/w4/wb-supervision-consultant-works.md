# PROVEN: World Bank: call for a works supervision consultant, then the works tender

**Idea.** A project that asks for a consultant to supervise construction is about to tender the construction itself.
**Rule.** If a World Bank project publishes a request for expressions of interest for a works supervision consultant, expect an invitation for bids for civil works quoting the same project ID within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** World Bank procurement notices API

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 3433 in the file, 2875 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 64%: 1847 of 2875 (95% interval 62% to 66%) |
| Baseline 1: same organisations, random days away from the signal's own window | 9.5% (organisation level; after the signal: 64%; n=2875) |
| Baseline 2: matched organisations without the signal | 18% (545 control organisations) |
| Same organisations, same length of time just before the signal | 43% |
| Lift over random days | 6.77 (95% interval 6.03 to 7.61) |
| Lift over matched organisations | 3.55 (95% interval 3.26 to 3.87) |
| Lead time (signal to tender) | median 86.0 days; middle half 28.0 to 179.5; 73% at least 30 days ahead (n=1847) |
| Real tenders in scope | 0; caught 0 (n/a); missed 0 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the works tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 3093 | 49% (1521) | n/a (0 of 0) | 6.04 |
| balanced | 365 | 2875 | 64% (1847) | n/a (0 of 0) | 6.77 |
| wide | 730 | 2469 | 78% (1929) | n/a (0 of 0) | 8.71 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 2875 scoreable signals (need 30)
- PASS **hit rate**: 64%, 95% interval 62% to 66% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 6.77 (95% interval 6.03 to 7.61) over a baseline of 9.5%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 3.55 (95% interval 3.26 to 3.87) over a baseline of 18%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 86.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-10-18: before 63% (1274 of 2012), after 66% (573 of 863)

## Leakage
- Signals with any linked tender: 2653. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 147 (8.0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-10-18: before 63% (1274 of 2012), after 66% (573 of 863). Holds.

## Organisations
- 1063 organisations in the signals, 990 found as buyers in the corpus (971 exact name, 0 by name inside name, 19 by key words, 0 by national id); 73 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2017-10-25: World Bank project P161392 (Malawi), Consultancy to carry out an assessment Designs and Construction Supervision for Gravity Piped water Supply system | MW-MOFED-19366-CS-QCBS (P161392). [source](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00046579)  
  **Predicted** If a World Bank project publishes a request for expressions of interest for a works supervision consultant, expect an invitation for bids for civil works quoting the same project ID within 365 days. Window closes 2018-10-25.  
  **Happened** 2018-07-25, 273 days later: World Bank project P161392 (Malawi), Rehabilitation of Existing Irrigation Schemes 1,268(HA). [OP00055898](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00055898)
- **Saw** 2018-02-01: World Bank project P154807 (Western and Central Africa), Recrutement d'un bureau d'études d'ingénierie civil pour les études et le contrôle des travaux de construction et la rénovation de laboratoires et PIF | GN-PASSP-28115-CS-QCBS (P154807). [source](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00049067)  
  **Predicted** If a World Bank project publishes a request for expressions of interest for a works supervision consultant, expect an invitation for bids for civil works quoting the same project ID within 365 days. Window closes 2019-02-01.  
  **Happened** 2018-07-30, 179 days later: World Bank project P154807 (Western and Central Africa), Réhabilitation des parcs à vaccination des animaux domestiques du Sénégal en 6 lots au profit du Ministère de l'Elevage et de la Production animale. [OP00056134](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00056134)
- **Saw** 2022-11-18: World Bank project P163353 (Nigeria), Consultancy Services for Design and Supervision of physical improvement of 5 to 6 nos. Agro-logistics Centers (ALCs) | NG-KWARA RAAMP-280447-CS-QCBS (P163353). [source](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00206089)  
  **Predicted** If a World Bank project publishes a request for expressions of interest for a works supervision consultant, expect an invitation for bids for civil works quoting the same project ID within 365 days. Window closes 2023-11-18.  
  **Happened** 2022-12-16, 28 days later: World Bank project P163353 (Nigeria), Upgrading/ Construction of 11km of priority pilot Road. [OP00209461](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00209461)
- **Saw** 2023-06-14: World Bank project P166415 (Tanzania), Provision of Consultancy Services for design review and Construction Supervision of Buildings at Ardhi University-Mwanza Campus | TZ-ARU-338550-CS-CQS (P166415). [source](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00231477)  
  **Predicted** If a World Bank project publishes a request for expressions of interest for a works supervision consultant, expect an invitation for bids for civil works quoting the same project ID within 365 days. Window closes 2024-06-13.  
  **Happened** 2023-06-22, 8 days later: World Bank project P166415 (Tanzania), Construction of Main University Campus-Butiama. [OP00231791](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00231791)
- **Saw** 2023-10-10: World Bank project P166415 (Tanzania), PROVISION OF CONSULTANCY SERVICES FOR DESIGN REVIEW AND CONSTRUCTION SUPERVISION OF BUILDINGS AT INSTITUTE OF ACCOUNTANCY ARUSHA �€“ SONGEA CAMPUS. | TZ-IAA-364210-CS-QCBS (P166415). [source](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00251232)  
  **Predicted** If a World Bank project publishes a request for expressions of interest for a works supervision consultant, expect an invitation for bids for civil works quoting the same project ID within 365 days. Window closes 2024-10-09.  
  **Happened** 2024-01-04, 86 days later: World Bank project P166415 (Tanzania), CONSTRUCTION OF NEW BUILDINGS AND RELATED INFRASTRUCTURE FOR KAGERA CAMPUS. [OP00266379](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00266379)

Signals with no tender (false alarms): 2025-11-26 World Bank project P505856 (Seychelles) (P505856); 2023-06-08 World Bank project P178157 (Tanzania) (P178157); 2020-11-02 World Bank project P159303 (Sri Lanka) (P159303).

Corpus: 4,720,359 notices (2,120,847 calls), 2005-08-30 to 2026-11-27; plus lab/corpus_extra/w4df-wb-notices.jsonl (46431 tenders). Thresholds: lab/bench.py, top of file.
