# PROVEN: France: architect call for a named building, then the works call (BOAMP): college-lycee

**Idea.** When a French buyer looks for the architect of a named building, the works call for that building follows one to three years later.
**Rule.** If a French public buyer publishes on BOAMP a call for a designer (maîtrise d'oeuvre or design contest) for a named building operation, expect a works call from the same buyer whose object holds the operation's distinctive words within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** BOAMP, Bulletin officiel des annonces des marchés publics (open API boamp-datadila.opendatasoft.com, Licence Ouverte 2.0)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 1224 in the file, 1209 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 27%: 324 of 1209 (95% interval 24% to 29%) |
| Baseline 1: same organisations, random days away from the signal's own window | 9.6% (organisation level; after the signal: 27%; n=1209) |
| Baseline 2: matched organisations without the signal | 0.0% (501 control organisations) |
| Same organisations, same length of time just before the signal | 0.1% |
| Lift over random days | 2.79 (95% interval 2.29 to 3.40) |
| Lift over matched organisations | 360.56 (95% interval 45.62 to 2849.78) |
| Lead time (signal to tender) | median 495.0 days; middle half 318.5 to 625.2; 98% at least 30 days ahead (n=324) |
| Real tenders in scope | 33489; caught 508 (1.5%); missed 32981 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the works call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 1221 | 8.5% (104) | 0.4% (138 of 33489) | 1.16 |
| balanced | 730 | 1209 | 27% (324) | 1.5% (508 of 33489) | 2.79 |
| wide | 1095 | 1027 | 38% (390) | 2.3% (768 of 33489) | 3.57 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1209 scoreable signals (need 30)
- PASS **hit rate**: 27%, 95% interval 24% to 29% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.79 (95% interval 2.29 to 3.40) over a baseline of 9.6%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 360.56 (95% interval 45.62 to 2849.78) over a baseline of 0.0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 495.0 days (need 30)
- PASS **holds after the cut date**: cut 2022-12-02: before 29% (242 of 846), after 23% (82 of 363)

## Leakage
- Signals with any linked tender: 506. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2022-12-02: before 29% (242 of 846), after 23% (82 of 363). Holds.

## Organisations
- 319 organisations in the signals, 316 found as buyers in the corpus (294 exact name, 18 by name inside name, 4 by key words, 0 by national id); 3 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2018-04-24: Conseil Général de Saône-et-Loire (dept 71), Maîtrise d'oeuvre pour la restructuration de la demi-pension au collège " Olivier de la Marche " à SAINT-MARTIN-EN-BRESSE (18-56971). [source](https://www.boamp.fr/pages/avis/?q=idweb:"18-56971")  
  **Predicted** If a French public buyer publishes on BOAMP a call for a designer (maîtrise d'oeuvre or design contest) for a named building operation, expect a works call from the same buyer whose object holds the operation's distinctive words within 730 days. Window closes 2020-04-23.  
  **Happened** 2019-03-07, 317 days later: Conseil Général de Saône-et-Loire (dept 71), Restructuration de la demi-pension au collège 'Olivier de la Marche' à SAINT-MARTIN-EN-BRESSE. [boamp:19-35260](https://www.boamp.fr/pages/avis/?q=idweb:"19-35260")
- **Saw** 2018-08-24: DEPARTEMENT DE L ISERE (dept 38), Numéro de la consultation : A18TAG13-JJ006 Mission de maîtrise d'oeuvre pour la rénovation des 2ème et 3ème étages du collège E. VAILLANT à St Martin d'Hères (18-119268). [source](https://www.boamp.fr/pages/avis/?q=idweb:"18-119268")  
  **Predicted** If a French public buyer publishes on BOAMP a call for a designer (maîtrise d'oeuvre or design contest) for a named building operation, expect a works call from the same buyer whose object holds the operation's distinctive words within 730 days. Window closes 2020-08-23.  
  **Happened** 2019-01-14, 143 days later: DEPARTEMENT DE L ISERE (dept 38), Numéro de la consultation : A19TAG13-SR001 Travaux de désamiantage pour la rénovation des 2ème et 3ème étages du Collège E.Vaillant à St Martin D'Hères. [boamp:19-6248](https://www.boamp.fr/pages/avis/?q=idweb:"19-6248")
- **Saw** 2021-02-05: REGION GRAND EST (dept 51), mission de maîtrise d'oeuvre relative à des travaux de rénovation énergétique du bâtiment unesco au lycée françois 1er à vitry-le-francois (51). (21-15238). [source](https://www.boamp.fr/pages/avis/?q=idweb:"21-15238")  
  **Predicted** If a French public buyer publishes on BOAMP a call for a designer (maîtrise d'oeuvre or design contest) for a named building operation, expect a works call from the same buyer whose object holds the operation's distinctive words within 730 days. Window closes 2023-02-05.  
  **Happened** 2022-06-14, 494 days later: REGION GRAND EST (dept 51), rénovation énergétique du bâtiment unesco au lycée françois 1er à vitry-le-francois (51). [boamp:22-82943](https://www.boamp.fr/pages/avis/?q=idweb:"22-82943")
- **Saw** 2021-06-09: Conseil Départemental des Vosges (dept 88), Marché de Maîtrise d'Oeuvre pour les travaux de construction d'un préau, de restructurations de la vie scolaire et de mise aux normes d'accessibilité au collège Georges Clémenceau d'Epinal (21-69814). [source](https://www.boamp.fr/pages/avis/?q=idweb:"21-69814")  
  **Predicted** If a French public buyer publishes on BOAMP a call for a designer (maîtrise d'oeuvre or design contest) for a named building operation, expect a works call from the same buyer whose object holds the operation's distinctive words within 730 days. Window closes 2023-06-09.  
  **Happened** 2023-04-20, 680 days later: Conseil Départemental des Vosges (dept 88), travaux de construction d'un préau, de restructuration de la vie scolaire et mise en accessibilité du collège georges clemenceau à epinal. [boamp:23-50585](https://www.boamp.fr/pages/avis/?q=idweb:"23-50585")
- **Saw** 2024-05-15: Conseil Départemental de Côte d'Or (21) (dept 21), Mission de maîtrise d’oeuvre pour la construction d'un préau et réfection des clôtures et portails au collège Camille Claudel à Chevigny-Saint-Sauveur (24-56725). [source](https://www.boamp.fr/pages/avis/?q=idweb:"24-56725")  
  **Predicted** If a French public buyer publishes on BOAMP a call for a designer (maîtrise d'oeuvre or design contest) for a named building operation, expect a works call from the same buyer whose object holds the operation's distinctive words within 730 days. Window closes 2026-05-15.  
  **Happened** 2026-01-30, 625 days later: Conseil Départemental de Côte d'Or (21) (dept 21), Collège Camille CLAUDEL à Chevigny-Saint-Sauveur - Construction d'un préau, extension de l'atelier et réfection des clôtures et portails. [boamp:26-10615](https://www.boamp.fr/pages/avis/?q=idweb:"26-10615")

Signals with no tender (false alarms): 2018-01-04 DEPARTEMENT DE L ISERE (dept 38) (18-3); 2020-07-01 Région Nouvelle Aquitaine (dept 86) (20-82917); 2022-10-16 Département des Pyrénées-Atlantiques (dept 64) (22-137804).
Tenders with no signal (misses): [boamp:26-115066](https://www.boamp.fr/pages/avis/?q=idweb:"26-115066") 2026-11-28; [boamp:26-114514](https://www.boamp.fr/pages/avis/?q=idweb:"26-114514") 2026-11-27; [boamp:26-114844](https://www.boamp.fr/pages/avis/?q=idweb:"26-114844") 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2017-01-01 to 2026-11-28; plus lab/corpus_extra/w4bs-fr-boamp-works.jsonl (274114 tenders). Thresholds: lab/bench.py, top of file.
