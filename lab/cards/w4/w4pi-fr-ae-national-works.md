# PARTIAL: France: opinion of the national environmental authority (Ae) on a project, then a works call from the project owner naming the place and the kind of works

**Idea.** Projects of the State and its operators (rail, grid, ports, waterways, national roads, State development bodies) get a public opinion from the national environmental authority before the public inquiry. The works tender of the owner should follow.
**Rule.** If the national environmental authority issues an opinion on a project, expect a works call from the project owner naming a place of the project title and the kind of works within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Autorité environnementale (IGEDD): yearly lists of deliberated opinions, 2022 to 2026

**Verdict: PARTIAL.** fails: complete signal list (only signals already matched to a tender: no hit rate can be computed); fails: hit rate (35%, 95% interval 22% to 50% (lower end must reach 10%); not a hit rate, the list holds only signals someone already matched); fails: beats the same organisations on random days (lift 1.29 (95% interval 0.69 to 2.40) over a baseline of 27%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 69 in the file, 43 can be scored (window closed, source link present, inside the corpus) **matched pairs only: no hit rate** |
| A matching tender followed | 35%: 15 of 43 (95% interval 22% to 50%) |
| Baseline 1: same organisations, random days away from the signal's own window | 27% (organisation level; after the signal: 35%; n=43) |
| Baseline 2: matched organisations without the signal | 2.3% (97 control organisations) |
| Same organisations, same length of time just before the signal | 37% |
| Lift over random days | 1.29 (95% interval 0.69 to 2.40) |
| Lift over matched organisations | 10.33 (95% interval 2.04 to 52.37) |
| Lead time (signal to tender) | median 113.0 days; middle half 31.5 to 162.0; 73% at least 30 days ahead (n=15) |
| Real tenders in scope | 7272; caught 264 (3.6%); missed 7008 |
| Of those in Viran's dataset | 3 in scope, 0 caught |

## What to tune: kind of works named in the opinion title
Fewer false alarms: keep only the strictest source. Fewer misses: add the looser sources.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | ["named structure"] | 14 | 50% (7) | 2.7% (196 of 7272) | 1.50 |
| balanced | ["named structure", "linear or river works"] | 43 | 35% (15) | 3.6% (264 of 7272) | 1.29 |
| wide | ["named structure", "linear or river works", "zone or land"] | 56 | 30% (17) | 3.7% (266 of 7272) | 1.29 |

## Checks
- FAIL **complete signal list**: only signals already matched to a tender: no hit rate can be computed
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 43 scoreable signals (need 30)
- FAIL **hit rate**: 35%, 95% interval 22% to 50% (lower end must reach 10%); not a hit rate, the list holds only signals someone already matched
- FAIL **beats the same organisations on random days**: lift 1.29 (95% interval 0.69 to 2.40) over a baseline of 27%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 10.33 (95% interval 2.04 to 52.37) over a baseline of 2.3%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 69 of 69 dates are estimates; scored 7 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 113.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-09-19: before 30% (9 of 30), after 46% (6 of 13)

## Leakage
- Signals with any linked tender: 18. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 2 (13%). Signals dated by an archive copy or an estimate: 69. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-09-19: before 30% (9 of 30), after 46% (6 of 13). Holds.

## Organisations
- 31 organisations in the signals, 31 found as buyers in the corpus (15 exact name, 0 by name inside name, 0 by key words, 16 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-09-14: REGIE AUTONOME DES TRANSPORTS PARISIENS (775663438), Opinion of the national environmental authority (Ae) 2023-46 on the project: Aménagement d'un vertiport sur la Seine, quai d'Austerlitz à Paris (75); session of 2023-09-07 (AE-2023-46). [source](https://www.igedd.developpement-durable.gouv.fr/IMG/pdf/230818_vertiport_quai_austerlitz_75_delibere_cle521667.pdf)  
  **Predicted** If the national environmental authority issues an opinion on a project, expect a works call from the project owner naming a place of the project title and the kind of works within 365 days. Window closes 2024-09-13.  
  **Happened** 2024-03-13, 181 days later: RATP, RER LIGNE B 
Gare de Cité Universitaire
Lot T01
Création d'un nouveau accès
Génie civil et Aménagement. [ted:152775-2024](https://ted.europa.eu/en/notice/-/detail/152775-2024)
- **Saw** 2023-09-28: RENNES METROPOLE (243500139), Opinion of the national environmental authority (Ae) 2023-69 on the project: Suppression du passage à niveau n° 4 à Saint-Grégoire (35); session of 2023-09-21 (AE-2023-69). [source](https://www.igedd.developpement-durable.gouv.fr/IMG/pdf/pn4_delibere_cle78bf65.pdf)  
  **Predicted** If the national environmental authority issues an opinion on a project, expect a works call from the project owner naming a place of the project title and the kind of works within 365 days. Window closes 2024-09-27.  
  **Happened** 2024-02-26, 151 days later: RENNES METROPOLE (243500139), Réseau express vélo métropolitain - Rennes-Betton - Travaux. [boamp:24-23476](https://www.boamp.fr/pages/avis/?q=idweb:"24-23476")
- **Saw** 2023-10-12: SA AEROPORT MONTPELLIER MEDITERRANEE (508364155), Opinion of the national environmental authority (Ae) 2023-64 on the project: Développement de la zone de fret de l'aéroport de Montpellier et la création d'un barreau routier (34); session of 2023-10-05 (AE-2023-64). [source](https://www.igedd.developpement-durable.gouv.fr/IMG/pdf/05__barreau_routier_cgcg_figures_delibere_cle615d17.pdf)  
  **Predicted** If the national environmental authority issues an opinion on a project, expect a works call from the project owner naming a place of the project title and the kind of works within 365 days. Window closes 2024-10-11.  
  **Happened** 2024-02-02, 113 days later: SA AEROPORT MONTPELLIER MEDITERRANEE, Travaux sur les voiries, réseaux et signalisation. [boamp:24-12080](https://www.boamp.fr/pages/avis/?q=idweb:"24-12080")
- **Saw** 2025-01-23: SNCF RESEAU (412280737), Opinion of the national environmental authority (Ae) 2024-110 on the project: Projet de modernisation de la ligne ferroviaire Paris - Clermont-Ferrand (03, 45, 58, 63, 75, 77, 91, 94); session of 2025-01-16 (AE-2024-110). [source](https://www.igedd.developpement-durable.gouv.fr/IMG/pdf/2_-_ligne_ferroviaire_paris_clermont-ferrand_delibere_cle01837a.pdf)  
  **Predicted** If the national environmental authority issues an opinion on a project, expect a works call from the project owner naming a place of the project title and the kind of works within 365 days. Window closes 2026-01-23.  
  **Happened** 2025-02-21, 29 days later: SNCF RESEAU, CCR OP1 EE11 (13) - Energie Electrique + Création 2 bâtiments (EE11 + BAT9). [ted:119262-2025](https://ted.europa.eu/en/notice/-/detail/119262-2025)
- **Saw** 2025-09-18: ASSISTANCE PUBLIQUE HOPITAUX DE PARIS (267500452), Opinion of the national environmental authority (Ae) 2025-081 on the project: Opération d'aménagement du campus hospitalo-universitaire Grand Paris Nord à Saint-Ouen-sur-Seine (93) – 3e avis; session of 2025-09-11 (AE-2025-081). [source](https://www.igedd.developpement-durable.gouv.fr/IMG/pdf/1_-_operation_d_amenagement_du_campus_hospitalo-universitaire_grand_paris_nord_a_saint-ouen-sur-seine_93_-_3e_avis_cle5e24ab.pdf)  
  **Predicted** If the national environmental authority issues an opinion on a project, expect a works call from the project owner naming a place of the project title and the kind of works within 365 days. Window closes 2026-09-18.  
  **Happened** 2025-09-23, 5 days later: ASSISTANCE PUBLIQUE HOPITAUX DE PARIS (267500452), Modernisation infrastructures informatiques. [boamp:25-105586](https://www.boamp.fr/pages/avis/?q=idweb:"25-105586")

Signals with no tender (false alarms): 2022-06-30 SNCF RESEAU (412280737) (AE-2022-26); 2023-07-27 REGIE AUTONOME DES TRANSPORTS PARISIENS (775663438) (AE-2023-45); 2024-06-06 DIRMED (130001761) (AE-2024-31).
Tenders with no signal (misses): [ted:825716-2026](https://ted.europa.eu/en/notice/-/detail/825716-2026) 2026-11-27; [ted:826303-2026](https://ted.europa.eu/en/notice/-/detail/826303-2026) 2026-11-27; [boamp:26-114455](https://www.boamp.fr/pages/avis/?q=idweb:"26-114455") 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-01 to 2026-11-28; plus lab/corpus_extra/w4pi-fr-boamp-works-r3.jsonl (146890 tenders). Thresholds: lab/bench.py, top of file.
