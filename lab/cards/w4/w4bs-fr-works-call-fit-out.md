# DEAD: France: first works call of a named building, then the fit-out supplies call (furniture, kitchen, equipment)

**Idea.** Once the works for a building are tendered, the buyer later buys the furniture and equipment for it in a separate supplies call.
**Rule.** If the first works call for a named building operation is published on BOAMP, expect a supplies call for furniture or equipment from the same buyer naming the same operation within 1,095 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** BOAMP, Bulletin officiel des annonces des marchés publics (open API boamp-datadila.opendatasoft.com, Licence Ouverte 2.0)

**Verdict: DEAD.** almost never followed by a tender: 2.6% of 3671, interval tops out at 3.1%

| | |
|---|---|
| Signals | 4663 in the file, 3671 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 2.6%: 94 of 3671 (95% interval 2.1% to 3.1%) |
| Baseline 1: same organisations, random days away from the signal's own window | 0.3% (organisation level; after the signal: 2.6%; n=3671) |
| Baseline 2: matched organisations without the signal | 0.0% (441 control organisations) |
| Same organisations, same length of time just before the signal | 0.4% |
| Lift over random days | 7.37 (95% interval 4.12 to 13.18) |
| Lift over matched organisations | 55.59 (95% interval 12.21 to 253.15) |
| Lead time (signal to tender) | median 408.0 days; middle half 228.5 to 552.2; 93% at least 30 days ahead (n=94) |
| Real tenders in scope | 20082; caught 119 (0.6%); missed 19963 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the supplies call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 4190 | 1.1% (48) | 0.3% (58 of 20082) | 4.00 |
| balanced | 730 | 3671 | 2.6% (94) | 0.6% (119 of 20082) | 7.37 |
| wide | 1095 | 3137 | 3.2% (101) | 0.7% (147 of 20082) | 6.98 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 3671 scoreable signals (need 30)
- FAIL **hit rate**: 2.6%, 95% interval 2.1% to 3.1% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 7.37 (95% interval 4.12 to 13.18) over a baseline of 0.3%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 55.59 (95% interval 12.21 to 253.15) over a baseline of 0.0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 408.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-03-17: before 2.8% (72 of 2572), after 2.0% (22 of 1099)

## Leakage
- Signals with any linked tender: 126. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 5 (5.3%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 5.

## Out of time
- cut 2023-03-17: before 2.8% (72 of 2572), after 2.0% (22 of 1099). Holds.

## Organisations
- 2786 organisations in the signals, 2602 found as buyers in the corpus (2196 exact name, 355 by name inside name, 51 by key words, 0 by national id); 184 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2019-10-31: CROUS de Versailles (dept 78), Travaux de désamiantage et de déconstruction dans le cadre des travaux de réhabilitation du restaurant universitaire " Les Etats-Unis " situé au sein de l'UFR des Sciences de Versailles, pour le (19-166048). [source](https://www.boamp.fr/pages/avis/?q=idweb:"19-166048")  
  **Predicted** If the first works call for a named building operation is published on BOAMP, expect a supplies call for furniture or equipment from the same buyer naming the same operation within 1,095 days. Window closes 2021-10-30.  
  **Happened** 2021-05-03, 550 days later: CROUS de Versailles (dept 78), fourniture, livraison et mise en place de mobiliers dans le cadre de la réhabilitation du restaurant universitaire les etats-unis à versailles (78) du crous de l'académie de versailles. [boamp:21-58925](https://www.boamp.fr/pages/avis/?q=idweb:"21-58925")
- **Saw** 2020-02-21: Institut d'Etudes Politiques (dept 59), Travaux d'extension de la bibliothèque de Sciences Po Lille (20-27301). [source](https://www.boamp.fr/pages/avis/?q=idweb:"20-27301")  
  **Predicted** If the first works call for a named building operation is published on BOAMP, expect a supplies call for furniture or equipment from the same buyer naming the same operation within 1,095 days. Window closes 2022-02-20.  
  **Happened** 2020-10-06, 228 days later: Institut d'Etudes Politiques (dept 59), Fourniture, livraison et installation d'éléments mobiliers pour la bibliothèque de Sciences Po Lille. [boamp:20-121926](https://www.boamp.fr/pages/avis/?q=idweb:"20-121926")
- **Saw** 2021-04-21: SYDEC (dept 40), service technique général - création d'un bâtiment d'exploitation à tartas (21-49925). [source](https://www.boamp.fr/pages/avis/?q=idweb:"21-49925")  
  **Predicted** If the first works call for a named building operation is published on BOAMP, expect a supplies call for furniture or equipment from the same buyer naming the same operation within 1,095 days. Window closes 2023-04-21.  
  **Happened** 2021-07-23, 93 days later: SYDEC (dept 40), fourniture de matériel pour les services d'exploitation du sydec. [boamp:21-100200](https://www.boamp.fr/pages/avis/?q=idweb:"21-100200")
- **Saw** 2022-04-05: Ville du Chambon-Feugerolles (dept 42), Réhabilitation Et Extension Du Gymnase Le Rabelais (22-49184). [source](https://www.boamp.fr/pages/avis/?q=idweb:"22-49184")  
  **Predicted** If the first works call for a named building operation is published on BOAMP, expect a supplies call for furniture or equipment from the same buyer naming the same operation within 1,095 days. Window closes 2024-04-04.  
  **Happened** 2023-05-12, 402 days later: Ville du Chambon-Feugerolles (dept 42), Fourniture Et Pose D'Equipements Sportifs Pour Le Gymnase Le Rabelais. [boamp:23-63440](https://www.boamp.fr/pages/avis/?q=idweb:"23-63440")
- **Saw** 2023-06-09: COMMUNE DE BISCARROSSE (dept 40), CONSTRUCTION D UN BATIMENT EN LIEU ET PLACE DU CAFE DE L ORME A BISCARROSSE BOURG (23-79292). [source](https://www.boamp.fr/pages/avis/?q=idweb:"23-79292")  
  **Predicted** If the first works call for a named building operation is published on BOAMP, expect a supplies call for furniture or equipment from the same buyer naming the same operation within 1,095 days. Window closes 2025-06-08.  
  **Happened** 2025-03-28, 658 days later: COMMUNE DE BISCARROSSE (dept 40), FOURNITURE, LIVRAISON ET INSTALLATION DE MOBILIER POUR L AMENAGEMENT DU CAFE DE L ORME A BISCARROSSE BOURG. [boamp:25-35390](https://www.boamp.fr/pages/avis/?q=idweb:"25-35390")

Signals with no tender (false alarms): 2018-10-22 CACP (dept 95) (18-148204); 2021-04-08 Commune de Saint Gratien (dept 95) (21-46870); 2022-04-04 OFFICE PUB DE L HABITAT DE LA CREUSE (dept 23) (22-48432).
Tenders with no signal (misses): [boamp:26-114975](https://www.boamp.fr/pages/avis/?q=idweb:"26-114975") 2026-11-28; [boamp:26-114865](https://www.boamp.fr/pages/avis/?q=idweb:"26-114865") 2026-11-27; [boamp:26-114525](https://www.boamp.fr/pages/avis/?q=idweb:"26-114525") 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2017-01-01 to 2026-11-28; plus lab/corpus_extra/w4bs-fr-boamp-supplies.jsonl (201201 tenders). Thresholds: lab/bench.py, top of file.
