# DEAD: France: environmental screening decision for a public body, then any works call from the same body

**Idea.** Control for w4pi-fr-screening-works: the same decisions, any works call of the same body.
**Rule.** If a public body receives a screening decision (examen au cas par cas) for a project, expect a works call (CPV 45) from the same body within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Regional lists of screening decisions on projects (DREAL Pays de la Loire, DRIEAT Île-de-France, DREAL Bourgogne-Franche-Comté), open data

**Verdict: DEAD.** no better than the same organisations on a random day: lift 1.03, interval 0.93 to 1.14, a lift of 1.5 is ruled out; these organisations publish such a tender anyway: 69% of random days are followed by one inside the window, so the best possible lift is 1.45 and the measured one is 1.03

| | |
|---|---|
| Signals | 504 in the file, 330 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 71%: 234 of 330 (95% interval 66% to 76%) |
| Baseline 1: same organisations, random days away from the signal's own window | 69% (organisation level; after the signal: 71%; n=330) |
| Baseline 2: matched organisations without the signal | 67% (549 control organisations) |
| Same organisations, same length of time just before the signal | 69% |
| Lift over random days | 1.03 (95% interval 0.93 to 1.14) |
| Lift over matched organisations | 1.06 (95% interval 0.95 to 1.17) |
| Lead time (signal to tender) | median 23.5 days; middle half 9.0 to 72.2; 47% at least 30 days ahead (n=234) |
| Real tenders in scope | 13072; caught 4172 (32%); missed 8900 |
| Of those in Viran's dataset | 14 in scope, 1 caught |

## What to tune: kind of works named in the decision
Fewer false alarms: keep only the strictest source. Fewer misses: add the looser sources.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | ["named structure"] | 183 | 74% (135) | 23% (2948 of 13072) | 1.05 |
| balanced | ["named structure", "linear or river works", "zone or land"] | 330 | 71% (234) | 32% (4172 of 13072) | 1.03 |
| wide | ["named structure", "linear or river works", "zone or land", "no kind-of-works word"] | 432 | 73% (314) | 40% (5283 of 13072) | 1.04 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 330 scoreable signals (need 30)
- PASS **hit rate**: 71%, 95% interval 66% to 76% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.03 (95% interval 0.93 to 1.14) over a baseline of 69%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.06 (95% interval 0.95 to 1.17) over a baseline of 67%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 504 of 504 dates are estimates; scored 7 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 23.5 days (need 30)
- FAIL **holds after the cut date**: cut 2024-04-15: before 76% (175 of 231), after 60% (59 of 99)

## Leakage
- Signals with any linked tender: 334. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 41 (18%). Signals dated by an archive copy or an estimate: 504. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-04-15: before 76% (175 of 231), after 60% (59 of 99). Does not hold.

## Organisations
- 352 organisations in the signals, 318 found as buyers in the corpus (87 exact name, 37 by name inside name, 7 by key words, 187 by national id); 34 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-06-09: VENDEE EAU (258500222), Screening decision (examen au cas par cas) PDL-2022-006052, Pays de la Loire list: Travaux de pose d'une canalisation d'adduction gravitaire d'eau potable de diamètre 700 mm - Liaison Chaigneau  - Les Sables-d'Olonne; commune: Les Sables-d'Olonne; owner type other; decision or opinion dated 2022-06- (PDL-2022-006052). [source](https://www.pays-de-la-loire.developpement-durable.gouv.fr/vendee-a5869.html)  
  **Predicted** If a public body receives a screening decision (examen au cas par cas) for a project, expect a works call (CPV 45) from the same body within 365 days. Window closes 2023-06-09.  
  **Happened** 2022-06-12, 3 days later: VENDEE EAU (258500222), TRAVAUX DE RENOUVELLEMENT D'UNE CANALISATION D'ADDUCTION D'EAU POTABLE 500 mm entre l'usine du Graon et la Baffardière - Communes de Champ-Saint-Père et Rives de L'Yon.. [boamp:22-82023](https://www.boamp.fr/pages/avis/?q=idweb:"22-82023")
- **Saw** 2023-08-17: DEPARTEMENT DE VENDEE (228500013), Screening decision (examen au cas par cas) PDL-2023-007053, Pays de la Loire list: Conception et réalisation d'une passerelle piétonne - L'Aiguillon-la-Presqu'île (Aiguillon-sur-Mer (L')); commune: L'Aiguillon-la-Presqu'île ); owner type departement; decision or opinion dated 2023-08-10 (PDL-2023-007053). [source](https://www.pays-de-la-loire.developpement-durable.gouv.fr/vendee-a6138.html)  
  **Predicted** If a public body receives a screening decision (examen au cas par cas) for a project, expect a works call (CPV 45) from the same body within 365 days. Window closes 2024-08-16.  
  **Happened** 2023-08-26, 9 days later: DEPARTEMENT DE VENDEE (228500013), Travaux multi-attributaire relatif à l'installation et à la location de bâtiments modulaires pour les bâtiments et collèges publics du Département. [boamp:23-118834](https://www.boamp.fr/pages/avis/?q=idweb:"23-118834")
- **Saw** 2024-02-01: CC LE GRAND CHAROLAIS (200071884), Screening decision (examen au cas par cas) BFC-4187, Bourgogne-Franche-Comté list: Défrichement pour classement de digue, Digoin (71); commune: Digoin; owner type intercommunal; decision or opinion dated 2024-01-25 (BFC-4187). [source](https://piece-jointe-carto.developpement-durable.gouv.fr/REG043B/DOCS/AVIS_AE/240125_ap_kpark_dispense_projet_defrichement_digue_digoin_71.pdf)  
  **Predicted** If a public body receives a screening decision (examen au cas par cas) for a project, expect a works call (CPV 45) from the same body within 365 days. Window closes 2025-01-31.  
  **Happened** 2024-04-11, 70 days later: Communauté de communes, Prestations de rénovation, d'extension et de maintenance du système de Vidéoprotection sur différentes communes de la Communauté de Communes de Médoc- Estuaire. [boamp:24-43036](https://www.boamp.fr/pages/avis/?q=idweb:"24-43036")
- **Saw** 2024-12-20: VENDEE EAU (258500222), Screening decision (examen au cas par cas) PDL-2023-007463, Pays de la Loire list: Renouvellement de canalisation d'adduction d'eau potable - Angles ; Grues ; Tranche-sur-Mer (La); commune: Angles; owner type other; decision or opinion dated 2024-12-13 (PDL-2023-007463). [source](https://www.pays-de-la-loire.developpement-durable.gouv.fr/vendee-a6138.html)  
  **Predicted** If a public body receives a screening decision (examen au cas par cas) for a project, expect a works call (CPV 45) from the same body within 365 days. Window closes 2025-12-20.  
  **Happened** 2025-01-12, 23 days later: VENDEE EAU (258500222), Travaux de renouvellement de canalisations AEP « LE PERRIER - route de St Urbain – RD 59 ». [boamp:25-3016](https://www.boamp.fr/pages/avis/?q=idweb:"25-3016")
- **Saw** 2025-01-03: COMMUNE DE SAINT-BERTHEVIN (215302019), Screening decision (examen au cas par cas) PDL-2024-008172, Pays de la Loire list: Requalification des espaces extérieurs de l'espace sportif Bernard Le Godais - Secteur parking ombrières - Saint-Berthevin; commune: Saint-Berthevin; owner type commune; decision or opinion dated 2024-12-27 (PDL-2024-008172). [source](https://www.pays-de-la-loire.developpement-durable.gouv.fr/mayenne-a6439.html)  
  **Predicted** If a public body receives a screening decision (examen au cas par cas) for a project, expect a works call (CPV 45) from the same body within 365 days. Window closes 2026-01-03.  
  **Happened** 2025-06-06, 154 days later: COMMUNE DE SAINT-BERTHEVIN (215302019), Requalification des espaces extérieurs de l'Espace Sportif Bernard Le Godais - Aménagement d'un parking. [boamp:25-64197](https://www.boamp.fr/pages/avis/?q=idweb:"25-64197")

Signals with no tender (false alarms): 2022-01-14 CC MAINE COEUR DE SARTHE (200068963) (PDL-2021-005437); 2023-04-06 COMMUNE DE BEAUPREAU-EN-MAUGES (200053619) (PDL-2022-006057); 2024-08-29 COMMUNE DE SAINT-HILAIRE-LA-FORET (218502318) (PDL-2024-007903).
Tenders with no signal (misses): [ted:826303-2026](https://ted.europa.eu/en/notice/-/detail/826303-2026) 2026-11-27; [ted:826988-2026](https://ted.europa.eu/en/notice/-/detail/826988-2026) 2026-11-27; [ted:827677-2026](https://ted.europa.eu/en/notice/-/detail/827677-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-01 to 2026-11-28; plus lab/corpus_extra/w4pi-fr-boamp-works-r2.jsonl (146890 tenders). Thresholds: lab/bench.py, top of file.
