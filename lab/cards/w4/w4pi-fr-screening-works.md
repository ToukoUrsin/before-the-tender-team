# PARTIAL: France: environmental screening decision (examen au cas par cas) for a public body, then its works call for the same kind of works

**Idea.** Before applying for the permit, a town, inter-municipal body or department must ask the regional prefect whether its project needs an impact study. The decision and the filled form are public. The works tender should follow.
**Rule.** If a public body receives a screening decision (examen au cas par cas) for a project, expect a works call from the same body naming the same kind of works (and the commune, when the body is not the commune itself) within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Regional lists of screening decisions on projects (DREAL Pays de la Loire, DRIEAT Île-de-France, DREAL Bourgogne-Franche-Comté), open data

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.50 (95% interval 1.12 to 1.99) over a baseline of 23%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 390 in the file, 239 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 35%: 83 of 239 (95% interval 29% to 41%) |
| Baseline 1: same organisations, random days away from the signal's own window | 23% (organisation level; after the signal: 35%; n=239) |
| Baseline 2: matched organisations without the signal | 9.9% (493 control organisations) |
| Same organisations, same length of time just before the signal | 28% |
| Lift over random days | 1.50 (95% interval 1.12 to 1.99) |
| Lift over matched organisations | 3.46 (95% interval 2.28 to 5.25) |
| Lead time (signal to tender) | median 83.0 days; middle half 41.0 to 213.0; 83% at least 30 days ahead (n=83) |
| Real tenders in scope | 10942; caught 307 (2.8%); missed 10635 |
| Of those in Viran's dataset | 14 in scope, 0 caught |

## What to tune: kind of works named in the decision
Fewer false alarms: keep only the strictest source. Fewer misses: add the looser sources.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | ["named structure"] | 183 | 37% (67) | 2.3% (253 of 10942) | 1.48 |
| balanced | ["named structure", "linear or river works"] | 239 | 35% (83) | 2.8% (307 of 10942) | 1.50 |
| wide | ["named structure", "linear or river works", "zone or land"] | 330 | 28% (91) | 2.9% (323 of 10942) | 1.47 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 239 scoreable signals (need 30)
- PASS **hit rate**: 35%, 95% interval 29% to 41% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.50 (95% interval 1.12 to 1.99) over a baseline of 23%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 3.46 (95% interval 2.28 to 5.25) over a baseline of 9.9%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 390 of 390 dates are estimates; scored 7 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 83.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-02-19: before 35% (59 of 167), after 33% (24 of 72)

## Leakage
- Signals with any linked tender: 95. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 3 (3.6%). Signals dated by an archive copy or an estimate: 390. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-02-19: before 35% (59 of 167), after 33% (24 of 72). Holds.

## Organisations
- 284 organisations in the signals, 253 found as buyers in the corpus (70 exact name, 31 by name inside name, 6 by key words, 146 by national id); 31 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-01-25: DEPARTEMENT DE LA SEINE SAINT DENIS (229300082), Screening decision (examen au cas par cas) IDF-6765, Île-de-France list: Réaménagement du parc de la Bergère - Baignade; commune: Bobigny; owner type departement; decision or opinion dated 2022-01-18 (IDF-6765). [source](http://piece-jointe-carto.developpement-durable.gouv.fr/REG011B/DRIEE/Carto_Ae/Geol/2021-006765-33255_DRIEAT-SCDD-2022-012.pdf)  
  **Predicted** If a public body receives a screening decision (examen au cas par cas) for a project, expect a works call from the same body naming the same kind of works (and the commune, when the body is not the commune itself) within 365 days. Window closes 2023-01-25.  
  **Happened** 2022-08-20, 207 days later: DEPARTEMENT DE LA SEINE SAINT DENIS (229300082), Travaux de plantations sur rues départementales : Rd1bis, Rd932 et Rd901. [boamp:22-112869](https://www.boamp.fr/pages/avis/?q=idweb:"22-112869")
- **Saw** 2022-04-25: COMMUNE DE DRANCY (219300290), Screening decision (examen au cas par cas) IDF-6941, Île-de-France list: Blvrd Paul Vaillant Couturier - Parking souterrain, Dojo, gymnase et extension centre aquatique; commune: Drancy; owner type commune; decision or opinion dated 2022-04-18 (IDF-6941). [source](http://piece-jointe-carto.developpement-durable.gouv.fr/REG011B/DRIEE/Carto_Ae/Geol/2022-006941-34004_DRIEAT-SCDD-2022-079.pdf)  
  **Predicted** If a public body receives a screening decision (examen au cas par cas) for a project, expect a works call from the same body naming the same kind of works (and the commune, when the body is not the commune itself) within 365 days. Window closes 2023-04-25.  
  **Happened** 2023-02-04, 285 days later: CENTRE COMMUNAL D'ACTION SOCIALE, Amenagement Urbain De La Rue Du Manoir-Laigne En Belin. [boamp:23-16950](https://www.boamp.fr/pages/avis/?q=idweb:"23-16950")
- **Saw** 2023-01-18: COMMUNE DE CHOLET (214900995), Screening decision (examen au cas par cas) PDL-2022-006508, Pays de la Loire list: Création d'un parking pour le complexe sportif du Puy-Saint-Bonnet - Cholet; commune: Cholet; owner type commune; decision or opinion dated 2023-01-11 (PDL-2022-006508). [source](https://www.pays-de-la-loire.developpement-durable.gouv.fr/maine-et-loire-a5866.html)  
  **Predicted** If a public body receives a screening decision (examen au cas par cas) for a project, expect a works call from the same body naming the same kind of works (and the commune, when the body is not the commune itself) within 365 days. Window closes 2024-01-18.  
  **Happened** 2023-02-04, 17 days later: CENTRE COMMUNAL D'ACTION SOCIALE, Amenagement Urbain De La Rue Du Manoir-Laigne En Belin. [boamp:23-16950](https://www.boamp.fr/pages/avis/?q=idweb:"23-16950")
- **Saw** 2023-02-23: COMMUNE DE CHAMPIGNY SUR MARNE (219400173), Screening decision (examen au cas par cas) IDF-7684, Île-de-France list: Construction d’une médiathèque quai Victor Hugo; commune: Champigny-sur-Marne; owner type commune; decision or opinion dated 2023-02-16 (IDF-7684). [source](http://piece-jointe-carto.developpement-durable.gouv.fr/REG011B/DRIEE/Carto_Ae/Geol/2023-007684-36543_DRIEAT-2023-021.pdf)  
  **Predicted** If a public body receives a screening decision (examen au cas par cas) for a project, expect a works call from the same body naming the same kind of works (and the commune, when the body is not the commune itself) within 365 days. Window closes 2024-02-23.  
  **Happened** 2023-04-05, 41 days later: COMMUNE DE CHAMPIGNY SUR MARNE, Création du poste de livraison de chaleur de la résidence les Bordes du 1-5 rue Jean Mermoz 94430 Chennevières-sur-Marne. [boamp:23-46152](https://www.boamp.fr/pages/avis/?q=idweb:"23-46152")
- **Saw** 2023-06-15: COMMUNAUTE  DE COMMUNES CHATEAUBRIANT-DERVAL (200072726), Screening decision (examen au cas par cas) PDL-2023-007016, Pays de la Loire list: Réhabilitation et extension de l'espace aquatique des Dauphins - Châteaubriant; commune: Châteaubriant; owner type intercommunal; decision or opinion dated 2023-06-08 (PDL-2023-007016). [source](https://www.pays-de-la-loire.developpement-durable.gouv.fr/loire-atlantique-a6134.html)  
  **Predicted** If a public body receives a screening decision (examen au cas par cas) for a project, expect a works call from the same body naming the same kind of works (and the commune, when the body is not the commune itself) within 365 days. Window closes 2024-06-14.  
  **Happened** 2023-09-06, 83 days later: COMMUNAUTE  DE COMMUNES CHATEAUBRIANT-DERVAL (200072726), Travaux de démolition piscine Espace Dauphins à Châteaubriant. [boamp:23-123022](https://www.boamp.fr/pages/avis/?q=idweb:"23-123022")

Signals with no tender (false alarms): 2022-01-12 REGION ILE DE FRANCE (237500079) (IDF-6747); 2023-02-24 GRAND ORLY SEINE BIEVRE (200058014) (IDF-7670); 2024-01-31 COMMUNE DE PORNICHET (214401325) (PDL-2023-007470).
Tenders with no signal (misses): [ted:826303-2026](https://ted.europa.eu/en/notice/-/detail/826303-2026) 2026-11-27; [ted:826988-2026](https://ted.europa.eu/en/notice/-/detail/826988-2026) 2026-11-27; [boamp:26-114455](https://www.boamp.fr/pages/avis/?q=idweb:"26-114455") 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-01 to 2026-11-28; plus lab/corpus_extra/w4pi-fr-boamp-works-r2.jsonl (146890 tenders). Thresholds: lab/bench.py, top of file.
