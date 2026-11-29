# PROVEN: World Bank control: any other consultant call, then a works tender

**Idea.** Control for the two consultant rules: consultant calls that are neither supervision nor design.
**Rule.** If a World Bank project publishes a request for expressions of interest that is neither for supervision nor for design, expect an invitation for bids for civil works quoting the same project ID within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** World Bank procurement notices API

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 43262 in the file, 35272 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 35%: 12218 of 35272 (95% interval 34% to 35%) |
| Baseline 1: same organisations, random days away from the signal's own window | 5.7% (organisation level; after the signal: 35%; n=35188) |
| Baseline 2: matched organisations without the signal | 8.6% (140 control organisations) |
| Same organisations, same length of time just before the signal | 25% |
| Lift over random days | 6.04 (95% interval 5.78 to 6.32) |
| Lift over matched organisations | 3.98 (95% interval 3.79 to 4.19) |
| Lead time (signal to tender) | median 118.0 days; middle half 42.0 to 226.0; 81% at least 30 days ahead (n=12218) |
| Real tenders in scope | 0; caught 0 (n/a); missed 0 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the works tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 37745 | 24% (8901) | n/a (0 of 0) | 4.91 |
| balanced | 365 | 35272 | 35% (12218) | n/a (0 of 0) | 6.04 |
| wide | 730 | 29953 | 45% (13594) | n/a (0 of 0) | 8.52 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 35272 scoreable signals (need 30)
- PASS **hit rate**: 35%, 95% interval 34% to 35% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 6.04 (95% interval 5.78 to 6.32) over a baseline of 5.7%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 3.98 (95% interval 3.79 to 4.19) over a baseline of 8.6%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 118.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-12-04: before 31% (7763 of 24691), after 42% (4455 of 10581)

## Leakage
- Signals with any linked tender: 20176. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 625 (5.1%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-12-04: before 31% (7763 of 24691), after 42% (4455 of 10581). Holds.

## Organisations
- 3009 organisations in the signals, 2508 found as buyers in the corpus (2274 exact name, 0 by name inside name, 234 by key words, 0 by national id); 501 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-12-03: World Bank project P145268 (Niger), Sélection d'un consultant pour l'Elaboration du Manuel de Procédure de Gestion Administrative, Financière et Passation de Marchés du PIDUREM | NE-PGRC-DU-258865-CS-CQS (P145268). [source](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00156993)  
  **Predicted** If a World Bank project publishes a request for expressions of interest that is neither for supervision nor for design, expect an invitation for bids for civil works quoting the same project ID within 365 days. Window closes 2022-12-03.  
  **Happened** 2022-01-14, 42 days later: World Bank project P145268 (Niger), Travaux de Construction de 2250 ml de chaussées drainantes dans la Ville de Konni Region de Tahoua. [OP00162147](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00162147)
- **Saw** 2024-05-30: World Bank project P179550 (Cote d'Ivoire), Recrutement d'un Expert Senior en santé publique  pour la DG CMU (Consultant) | CI-CEP-PSNDPE-417745-CS-INDV (P179550). [source](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00293131)  
  **Predicted** If a World Bank project publishes a request for expressions of interest that is neither for supervision nor for design, expect an invitation for bids for civil works quoting the same project ID within 365 days. Window closes 2025-05-30.  
  **Happened** 2025-04-01, 306 days later: World Bank project P179550 (Cote d'Ivoire), Travaux de réalisation des FRANCS (Foyers de Renforcement des Activités de Nutrition Communautaires) dans la région du BAFING. [OP00349107](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00349107)
- **Saw** 2025-01-22: World Bank project P174684 (Madagascar), Assistant technique Développement Local à Mananara Nord, Région Analanjorofo | C-391-PIC3-GOUV (P174684). [source](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00334855)  
  **Predicted** If a World Bank project publishes a request for expressions of interest that is neither for supervision nor for design, expect an invitation for bids for civil works quoting the same project ID within 365 days. Window closes 2026-01-22.  
  **Happened** 2025-09-05, 226 days later: World Bank project P174684 (Madagascar), Travaux de réhabilitation du port fluviale de Manangareza Toamasina - Région Atsinanana. [OP00372111](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00372111)
- **Saw** 2025-04-09: World Bank project P172657 (Mozambique), Analyse and diagnostic of the sector's human resources within the scope of the preparation of the Sector's PDRH | 187/CS/ILEGP/23 (P172657). [source](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00350868)  
  **Predicted** If a World Bank project publishes a request for expressions of interest that is neither for supervision nor for design, expect an invitation for bids for civil works quoting the same project ID within 365 days. Window closes 2026-04-09.  
  **Happened** 2025-04-23, 14 days later: World Bank project P172657 (Mozambique), Construction of 40 pre-primary centers in Zambézia (10), Niassa (20) and Nampula (10) Province.. [OP00345084](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00345084)
- **Saw** 2025-10-30: World Bank project P179558 (Mauritania), Recrutement d'un Cabinet pour la mise en place d’un système Gestion Electronique des Documents (GED) et d’un Système d’archivage numérique (SAN/ SAE) du Projet INAYA ELARGI | 36/PI/INAYA ELARGI/2025 (P179558). [source](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00405330)  
  **Predicted** If a World Bank project publishes a request for expressions of interest that is neither for supervision nor for design, expect an invitation for bids for civil works quoting the same project ID within 365 days. Window closes 2026-10-30.  
  **Happened** 2026-02-25, 118 days later: World Bank project P168847 (Mauritania), Recrutement d'une entreprise pour réaliser les travaux de réhabilitation du CPB-Ext. [OP00428586](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00428586)

Signals with no tender (false alarms): 2025-11-27 World Bank project P181391 (Zambia) (P181391); 2023-06-27 World Bank project P164932 (Liberia) (P164932); 2021-02-25 World Bank project P168756 (Congo, Democratic Republic of) (P168756).

Corpus: 4,720,359 notices (2,120,847 calls), 2005-08-30 to 2026-11-27; plus lab/corpus_extra/w4df-wb-notices.jsonl (46431 tenders). Thresholds: lab/bench.py, top of file.
