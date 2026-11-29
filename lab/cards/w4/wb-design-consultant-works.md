# PROVEN: World Bank: call for a design or feasibility consultant, then the works tender

**Idea.** A project that asks for a consultant to design a building or road will tender the works once the design is done.
**Rule.** If a World Bank project publishes a request for expressions of interest for a design or feasibility consultant, expect an invitation for bids for civil works quoting the same project ID within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** World Bank procurement notices API

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 1451 in the file, 943 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 59%: 554 of 943 (95% interval 56% to 62%) |
| Baseline 1: same organisations, random days away from the signal's own window | 6.5% (organisation level; after the signal: 59%; n=943) |
| Baseline 2: matched organisations without the signal | 36% (695 control organisations) |
| Same organisations, same length of time just before the signal | 35% |
| Lift over random days | 9.00 (95% interval 7.03 to 11.53) |
| Lift over matched organisations | 1.60 (95% interval 1.44 to 1.78) |
| Lead time (signal to tender) | median 170.5 days; middle half 50.5 to 356.8; 84% at least 30 days ahead (n=554) |
| Real tenders in scope | 0; caught 0 (n/a); missed 0 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the works tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 1130 | 46% (517) | n/a (0 of 0) | 6.40 |
| balanced | 730 | 943 | 59% (554) | n/a (0 of 0) | 9.00 |
| wide | 1095 | 746 | 65% (486) | n/a (0 of 0) | 9.71 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 943 scoreable signals (need 30)
- PASS **hit rate**: 59%, 95% interval 56% to 62% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 9.00 (95% interval 7.03 to 11.53) over a baseline of 6.5%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 1.60 (95% interval 1.44 to 1.78) over a baseline of 36%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 170.5 days (need 30)
- PASS **holds after the cut date**: cut 2023-06-12: before 57% (377 of 660), after 63% (177 of 283)

## Leakage
- Signals with any linked tender: 889. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 19 (3.4%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-06-12: before 57% (377 of 660), after 63% (177 of 283). Holds.

## Organisations
- 692 organisations in the signals, 616 found as buyers in the corpus (581 exact name, 0 by name inside name, 35 by key words, 0 by national id); 76 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2020-02-19: World Bank project P168308 (Cote d'Ivoire), Etude de faisabilité technique du projet de modernisation et de gestion intercommunale des déchets solides des villes de Korhogo, Sinematiali, Ferkessedougou et Ouangolodougou, et du mode de contractualisation des infrastructures avec le secteur privé. | CI-PARU-155231-CS-QBS (P168308). [source](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00084757)  
  **Predicted** If a World Bank project publishes a request for expressions of interest for a design or feasibility consultant, expect an invitation for bids for civil works quoting the same project ID within 730 days. Window closes 2022-02-18.  
  **Happened** 2021-08-03, 531 days later: World Bank project P168308 (Cote d'Ivoire), Recrutement d'une entreprise pour la réalisation des travaux de construction des ouvrages de drainage des eaux pluviales de Anonkoua-kouté commune d'Abobo. [OP00140952](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00140952)
- **Saw** 2020-06-30: World Bank project P133828 (Georgia), Feasibility Study for 20 Reservoirs | IDIC/AF/CS/QCBS/01 (P133828). [source](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00090792)  
  **Predicted** If a World Bank project publishes a request for expressions of interest for a design or feasibility consultant, expect an invitation for bids for civil works quoting the same project ID within 730 days. Window closes 2022-06-30.  
  **Happened** 2020-08-19, 50 days later: World Bank project P133828 (Georgia), Kvemo Samgori On-Farm Network Rehabilitation, section G33. G33-1. [OP00094594](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00094594)
- **Saw** 2022-07-22: World Bank project P163592 (Central Asia), Selection of Consulting company to develop of a feasibility study of economic objects | IDA-ARIS-CSP-CQ-2022-08 (P163592). [source](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00188103)  
  **Predicted** If a World Bank project publishes a request for expressions of interest for a design or feasibility consultant, expect an invitation for bids for civil works quoting the same project ID within 730 days. Window closes 2024-07-21.  
  **Happened** 2022-08-10, 19 days later: World Bank project P163592 (Central Asia), Construction of playground in the village of Kashka-Terek, Uzgen rayon of Osh oblast.. [OP00190754](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00190754)
- **Saw** 2022-08-01: World Bank project P163568 (Gambia, The), CONSULTING FIRM TO CONDUCT FEASIBILITY STUDY - WASTEWATER SYSTEMS FOR BANJUL AND KOTU - EMERGENCY WORKS AND MEDIUM-LONG TERM PLANS | GM-NAWEC-299228-CS-CQS (P163568). [source](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00189447)  
  **Predicted** If a World Bank project publishes a request for expressions of interest for a design or feasibility consultant, expect an invitation for bids for civil works quoting the same project ID within 730 days. Window closes 2024-07-31.  
  **Happened** 2023-01-18, 170 days later: World Bank project P163568 (Gambia, The), Intervention boreholes in GBA and Provinces with associated infrastructure. [OP00207841](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00207841)
- **Saw** 2024-07-16: World Bank project P178389 (Congo, Democratic Republic of), Etudes d'Avant-Projet détaillé (APD) et élaboration du Dossier d'appel d'offres (DAO) pour les systèmes d'alimentation en eau potable des sites prioritaires sélectionnés des provinces du Kasaï Central et du Kasaï Oriental | ZR-CEP-O-434637-CS-QCBS (P178389). [source](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00300601)  
  **Predicted** If a World Bank project publishes a request for expressions of interest for a design or feasibility consultant, expect an invitation for bids for civil works quoting the same project ID within 730 days. Window closes 2026-07-16.  
  **Happened** 2025-07-07, 356 days later: World Bank project P178389 (Congo, Democratic Republic of), Travaux d’exécution des forages dans les provinces suivantes : Kwilu, Kasaï, Kasaï Central et Kasaï Oriental
Lot 1:  MANGAI , LUEBO, MWEKA ET VILLE DE BANDUNDU
Lot 2:  LUIZA, DEMBA, KATANDA, DIMBELENGE , TSHIBOTE ET LUSONGE. [OP00363113](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00363113)

Signals with no tender (false alarms): 2024-11-17 World Bank project P176297 (Peru) (P176297); 2023-01-10 World Bank project P159577 (Pakistan) (P159577); 2020-07-14 World Bank project P152281 (Bolivia) (P152281).

Corpus: 4,720,359 notices (2,120,847 calls), 2005-08-30 to 2026-11-27; plus lab/corpus_extra/w4df-wb-notices.jsonl (46431 tenders). Thresholds: lab/bench.py, top of file.
