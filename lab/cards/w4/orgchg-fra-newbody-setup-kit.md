# PARTIAL: France: new public body in a buying category (SIRENE) -> set-up kit calls (office furniture, catering) within 24 months

**Idea.** A legally new body has to buy its set-up kit. In France only two kit categories come more often from new bodies than from existing bodies of the same legal category: office furniture (CPV 39.1) and canteen and catering services (CPV 55.5). Insurance, banking, audit, IT, vehicles, telecom, cleaning and energy supply come less often than from existing bodies.
**Rule.** If a new French public body in a buying category is created in the SIRENE register, expect a call for tenders from it for office furniture (CPV 39.1) or catering services (CPV 55.5) within 730 days of creation.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** SIRENE stock file of legal units (INSEE, data.gouv.fr, Licence Ouverte 2.0), 1 Nov 2026 edition

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.37 (95% interval 0.91 to 2.05) over a baseline of 10%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 0.54 (95% interval 0.39 to 0.74) over a baseline of 26%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 698 in the file, 349 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 14%: 48 of 349 (95% interval 11% to 18%) |
| Baseline 1: same organisations, random days away from the signal's own window | 10% (organisation level; after the signal: 14%; n=348) |
| Baseline 2: matched organisations without the signal | 26% (120 control organisations) |
| Same organisations, same length of time just before the signal | 7.5% |
| Lift over random days | 1.37 (95% interval 0.91 to 2.05) |
| Lift over matched organisations | 0.54 (95% interval 0.39 to 0.74) |
| Lead time (signal to tender) | median 172.0 days; middle half 46.2 to 312.2; 83% at least 30 days ahead (n=48) |
| Real tenders in scope | 430; caught 152 (35%); missed 278 |
| Of those in Viran's dataset | 2 in scope, 0 caught |

## What to tune: how long we wait for the new body's set-up kit call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 361 | 11% (40) | 22% (94 of 430) | 1.30 |
| balanced | 549 | 349 | 14% (48) | 35% (152 of 430) | 1.37 |
| wide | 730 | 293 | 13% (39) | 43% (185 of 430) | 1.09 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 349 scoreable signals (need 30)
- PASS **hit rate**: 14%, 95% interval 11% to 18% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.37 (95% interval 0.91 to 2.05) over a baseline of 10%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 0.54 (95% interval 0.39 to 0.74) over a baseline of 26%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 698 of 698 dates are estimates; scored 30 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 172.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-01-31: before 13% (35 of 262), after 15% (13 of 87)

## Leakage
- Signals with any linked tender: 54. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 3 (6.2%). Signals dated by an archive copy or an estimate: 698. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-01-31: before 13% (35 of 262), after 15% (13 of 87). Holds.

## Organisations
- 698 organisations in the signals, 397 found as buyers in the corpus (25 exact name, 195 by name inside name, 41 by key words, 136 by national id); 301 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-10-22: UNIVERSITE DE LILLE, New public legal unit in SIRENE, legal category 7383 (EP national scientifique) (130029754). [source](https://recherche-entreprises.api.gouv.fr/search?q=130029754&minimal=true)  
  **Predicted** If a new French public body in a buying category is created in the SIRENE register, expect a call for tenders from it for office furniture (CPV 39.1) or catering services (CPV 55.5) within 730 days of creation. Window closes 2023-04-24.  
  **Happened** 2022-04-08, 168 days later: universite de lille, prestations de traiteurs pour les différents sites de l'université de Lille. [ted:184990-2022](https://ted.europa.eu/en/notice/-/detail/184990-2022)
- **Saw** 2024-01-31: COMMUNE D'OULLINS-PIERRE-BENITE, New public legal unit in SIRENE, legal category 7210 (commune (incl. commune nouvelle)) (200102747). [source](https://recherche-entreprises.api.gouv.fr/search?q=200102747&minimal=true)  
  **Predicted** If a new French public body in a buying category is created in the SIRENE register, expect a call for tenders from it for office furniture (CPV 39.1) or catering services (CPV 55.5) within 730 days of creation. Window closes 2025-08-02.  
  **Happened** 2025-04-02, 427 days later: Ville d'Oullins-Pierre-Bénite, Achats de fournitures scolaires, matériel pédagogique pour les écoles élémentaires, maternelles, les activités périscolaires et extrascolaires et les crèches. [ted:212045-2025](https://ted.europa.eu/en/notice/-/detail/212045-2025)
- **Saw** 2024-08-17: UNIVERSITE DE MONTPELLIER PAUL-VALERY, New public legal unit in SIRENE, legal category 7383 (EP national scientifique) (932490899). [source](https://recherche-entreprises.api.gouv.fr/search?q=932490899&minimal=true)  
  **Predicted** If a new French public body in a buying category is created in the SIRENE register, expect a call for tenders from it for office furniture (CPV 39.1) or catering services (CPV 55.5) within 730 days of creation. Window closes 2026-02-17.  
  **Happened** 2025-06-25, 312 days later: Université de Montpellier, Conception et réalisation du stand de l'Université de Montpellier pour le salon de l'Enseignement supérieur de Montpellier. [ted:410617-2025](https://ted.europa.eu/en/notice/-/detail/410617-2025)
- **Saw** 2025-01-05: UNIVERSITE BOURGOGNE EUROPE, New public legal unit in SIRENE, legal category 7383 (EP national scientifique) (938230612). [source](https://recherche-entreprises.api.gouv.fr/search?q=938230612&minimal=true)  
  **Predicted** If a new French public body in a buying category is created in the SIRENE register, expect a call for tenders from it for office furniture (CPV 39.1) or catering services (CPV 55.5) within 730 days of creation. Window closes 2026-07-08.  
  **Happened** 2025-02-18, 44 days later: UNIVERSITE BOURGOGNE EUROPE, Mobilier de conservation pour les collections paléontologiques de l'UBE. [ted:109198-2025](https://ted.europa.eu/en/notice/-/detail/109198-2025)
- **Saw** 2025-01-05: UNIVERSITE DE TOULOUSE, New public legal unit in SIRENE, legal category 7383 (EP national scientifique) (938271392). [source](https://recherche-entreprises.api.gouv.fr/search?q=938271392&minimal=true)  
  **Predicted** If a new French public body in a buying category is created in the SIRENE register, expect a call for tenders from it for office furniture (CPV 39.1) or catering services (CPV 55.5) within 730 days of creation. Window closes 2026-07-08.  
  **Happened** 2025-01-15, 10 days later: UNIVERSITÉ DE TOULOUSE (EX UNIVERSITÉ PAUL SABATIER), Prestations d'impression, de création graphique, de fourniture d'objets promotionnels, de fabrication de supports et de vidéos de communication pour l'Université Toulouse-III Paul Sabatier. [ted:27528-2025](https://ted.europa.eu/en/notice/-/detail/27528-2025)

Signals with no tender (false alarms): 2024-07-25 OFFICE DE TOURISME DE CILAOS (102659158); 2022-03-03 SYNDICAT MIXTE MOSELLE AMONT (200097434); 2023-01-31 OFFICE DE TOURISME DE PERIGUEUX (922754361).
Tenders with no signal (misses): [ted:815222-2026](https://ted.europa.eu/en/notice/-/detail/815222-2026) 2026-11-24; [ted:812240-2026](https://ted.europa.eu/en/notice/-/detail/812240-2026) 2026-11-23; [ted:785286-2026](https://ted.europa.eu/en/notice/-/detail/785286-2026) 2026-11-11.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
