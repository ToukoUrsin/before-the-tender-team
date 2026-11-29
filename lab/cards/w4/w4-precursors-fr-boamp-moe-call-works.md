# PROVEN: France: call for a designer (maîtrise d'œuvre) on BOAMP, then the works call with the same project name

**Idea.** When a French buyer looks for a designer (maîtrise d'œuvre) for a named project, the works call for that project follows within two years.
**Rule.** If a French buyer publishes on BOAMP a call for a maîtrise d'œuvre contract naming a project, and that buyer has no works call with that name in the two years before, expect a works call from the same buyer whose title holds the project's distinctive words within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** BOAMP, Bulletin officiel des annonces des marchés publics (open API boamp-datadila.opendatasoft.com, Licence Ouverte 2.0)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 47317 in the file, 37466 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 19%: 6942 of 37466 (95% interval 18% to 19%) |
| Baseline 1: same organisations, random days away from the signal's own window | 2.8% (organisation level; after the signal: 19%; n=34063) |
| Baseline 2: matched organisations without the signal | 0.1% (524 control organisations) |
| Same organisations, same length of time just before the signal | 0.3% |
| Lift over random days | 6.57 (95% interval 6.15 to 7.02) |
| Lift over matched organisations | 308.56 (95% interval 204.03 to 466.63) |
| Lead time (signal to tender) | median 409.0 days; middle half 275.0 to 554.0; 98% at least 30 days ahead (n=6942) |
| Real tenders in scope | 231105; caught 10890 (4.7%); missed 220215 |
| Of those in Viran's dataset | 84 in scope, 7 caught |

## What to tune: how specific the project name must be: 3 distinctive words (0.9), 2 or more (0.6), 1 or more (0.3); all of them must be in the tender title
Fewer false alarms: raise the confidence threshold: keep only the signals the source or the extraction is sure about. Fewer misses: lower the confidence threshold.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 0.9 | 32077 | 17% (5574) | 3.7% (8587 of 231105) | 7.10 |
| balanced | 0.6 | 37466 | 19% (6942) | 4.7% (10890 of 231105) | 6.57 |
| wide | 0.3 | 39305 | 19% (7549) | 5.3% (12150 of 231105) | 6.16 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 37466 scoreable signals (need 30)
- PASS **hit rate**: 19%, 95% interval 18% to 19% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 6.57 (95% interval 6.15 to 7.02) over a baseline of 2.8%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 308.56 (95% interval 204.03 to 466.63) over a baseline of 0.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 409.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-01-01: before 19% (5423 of 27833), after 16% (1519 of 9633)

## Leakage
- Signals with any linked tender: 8180. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 117 (1.7%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 15.

## Out of time
- cut 2023-01-01: before 19% (5423 of 27833), after 16% (1519 of 9633). Holds.

## Organisations
- 19614 organisations in the signals, 19614 found as buyers in the corpus (19614 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2017-01-25: Ville de Paris (dept 75), Mission de maîtrise d'oeuvre pour la construction d'une crèche multi-accueil démontable au sein de l'Hôpital de la Pitié-Salpêtrière, 48 boulevard Vincent Auriol à Paris 13ème. (17-12007). [source](https://www.boamp.fr/pages/avis/?q=idweb:17-12007)  
  **Predicted** If a French buyer publishes on BOAMP a call for a maîtrise d'œuvre contract naming a project, and that buyer has no works call with that name in the two years before, expect a works call from the same buyer whose title holds the project's distinctive words within 730 days. Window closes 2019-01-25.  
  **Happened** 2018-08-02, 554 days later: Ville de Paris (dept 75), Construction d'une crèche multi-accueil démontable au sein de l'Hôpital La Pitié Salpêtrière, 48 boulevard Vincent Auriol à Paris 13ème en 2 lots séparés. [boamp:18-110888](https://www.boamp.fr/pages/avis/?q=idweb:18-110888)
- **Saw** 2017-02-21: EPF Lorraine (dept 54), CORNIMONT - Usine du Faing - Mission de maîtrise d'oeuvre - Travaux de désamiantage, déconstruction et pré-aménagement. (17-25108). [source](https://www.boamp.fr/pages/avis/?q=idweb:17-25108)  
  **Predicted** If a French buyer publishes on BOAMP a call for a maîtrise d'œuvre contract naming a project, and that buyer has no works call with that name in the two years before, expect a works call from the same buyer whose title holds the project's distinctive words within 730 days. Window closes 2019-02-21.  
  **Happened** 2018-04-06, 409 days later: EPF Lorraine (dept 54), ALLAMPS - Site DAUM - Travaux de dévoiement de réseaux (lot 1), travaux de désamiantage (lot 2), et travaux de déconstruction/pré-aménagement (lot 3). [boamp:18-47418](https://www.boamp.fr/pages/avis/?q=idweb:18-47418)
- **Saw** 2017-05-05: Le Grésivaudan (dept 38), Marché de maitrise d'oeuvreRénovation Centre nautique intercommunal de Crolles (17-63161). [source](https://www.boamp.fr/pages/avis/?q=idweb:17-63161)  
  **Predicted** If a French buyer publishes on BOAMP a call for a maîtrise d'œuvre contract naming a project, and that buyer has no works call with that name in the two years before, expect a works call from the same buyer whose title holds the project's distinctive words within 730 days. Window closes 2019-05-05.  
  **Happened** 2019-02-18, 654 days later: Le Grésivaudan (dept 38), RESTRUCTURATION ET EXTENSION DU CENTRE NAUTIQUE INTERCOMMUNAL DE CROLLES. [boamp:19-26444](https://www.boamp.fr/pages/avis/?q=idweb:19-26444)
- **Saw** 2017-09-18: SAEP de Verneuil Est (dept 27), maîtrise d'oeuvre pour la réalisation de travaux de sécurisation de l'alimentation en eau potable du SAEP de Verneuil Est (17-131357). [source](https://www.boamp.fr/pages/avis/?q=idweb:17-131357)  
  **Predicted** If a French buyer publishes on BOAMP a call for a maîtrise d'œuvre contract naming a project, and that buyer has no works call with that name in the two years before, expect a works call from the same buyer whose title holds the project's distinctive words within 730 days. Window closes 2019-09-18.  
  **Happened** 2018-03-02, 165 days later: SAEP de Verneuil Est (dept 27), accord-cadre à bons de commandes d'études géotechniques pour les travaux de sécurisation de l'alimentation en eau potable du saep verneuil est. [boamp:18-28461](https://www.boamp.fr/pages/avis/?q=idweb:18-28461)
- **Saw** 2019-03-28: Préfecture de la région Rhône-Alpes (dept 01), Accord-cadre régional de maitrise d oeuvre pour les travaux de remplacement ou de mise aux normes des appareils élévateurs du patrimoine de l État en région Auvergne-Rhône-Alpes. (19-47081). [source](https://www.boamp.fr/pages/avis/?q=idweb:19-47081)  
  **Predicted** If a French buyer publishes on BOAMP a call for a maîtrise d'œuvre contract naming a project, and that buyer has no works call with that name in the two years before, expect a works call from the same buyer whose title holds the project's distinctive words within 730 days. Window closes 2021-03-27.  
  **Happened** 2019-12-28, 275 days later: Préfecture de la région Rhône-Alpes (dept 01), Accord-cadre régional de travaux de remplacement et de mise aux normes des appareils élévateurs du patrimoine de l'Etat en région Auvergne-Rhône-Alpes. [boamp:19-191853](https://www.boamp.fr/pages/avis/?q=idweb:19-191853)

Signals with no tender (false alarms): 2017-01-01 Grand Port Maritime de Marseille (dept 13) (16-181902); 2019-07-31 SIRMOTOM (dept 77) (19-119408); 2022-06-20 Ville de Montereau (dept 77) (22-51743).
Tenders with no signal (misses): [boamp:26-114971](https://www.boamp.fr/pages/avis/?q=idweb:26-114971) 2026-11-28; [boamp:26-114988](https://www.boamp.fr/pages/avis/?q=idweb:26-114988) 2026-11-28; [boamp:26-115092](https://www.boamp.fr/pages/avis/?q=idweb:26-115092) 2026-11-28.

Corpus: 4,720,359 notices (2,120,847 calls), 2017-01-01 to 2026-11-28; plus lab/corpus_extra/w4-precursors-fr-boamp-calls.jsonl (916463 tenders). Thresholds: lab/bench.py, top of file.
