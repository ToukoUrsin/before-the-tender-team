# PROVEN: France: first works call of a named building, then a further works call (later lots, relaunched lots)

**Idea.** After the first works call for a building, more works calls for the same building come: later lots and lots that got no bid.
**Rule.** If the first works call for a named building operation is published on BOAMP, expect a further works call from the same buyer for the same operation between 15 and 365 days later.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** BOAMP, Bulletin officiel des annonces des marchés publics (open API boamp-datadila.opendatasoft.com, Licence Ouverte 2.0)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 4663 in the file, 4381 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 41%: 1778 of 4381 (95% interval 39% to 42%) |
| Baseline 1: same organisations, random days away from the signal's own window | 2.2% (organisation level; after the signal: 41%; n=4381) |
| Baseline 2: matched organisations without the signal | 0.2% (958 control organisations) |
| Same organisations, same length of time just before the signal | 0.1% |
| Lift over random days | 18.15 (95% interval 14.88 to 22.15) |
| Lift over matched organisations | 225.13 (95% interval 112.06 to 452.28) |
| Lead time (signal to tender) | median 90.0 days; middle half 49.0 to 151.0; 89% at least 30 days ahead (n=1778) |
| Real tenders in scope | 115796; caught 2824 (2.4%); missed 112972 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the further works call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 4558 | 33% (1507) | 1.8% (2021 of 115796) | 19.55 |
| balanced | 365 | 4381 | 41% (1778) | 2.4% (2824 of 115796) | 18.15 |
| wide | 730 | 3840 | 46% (1751) | 3.0% (3445 of 115796) | 16.33 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 4381 scoreable signals (need 30)
- PASS **hit rate**: 41%, 95% interval 39% to 42% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 18.15 (95% interval 14.88 to 22.15) over a baseline of 2.2%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 225.13 (95% interval 112.06 to 452.28) over a baseline of 0.2%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 90.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-08-31: before 43% (1331 of 3068), after 34% (447 of 1313)

## Leakage
- Signals with any linked tender: 2105. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 5.

## Out of time
- cut 2023-08-31: before 43% (1331 of 3068), after 34% (447 of 1313). Holds.

## Organisations
- 2786 organisations in the signals, 2786 found as buyers in the corpus (2786 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2019-10-18: MAIRIE DE SAINT-MEDARD-EN-JALLES (dept 33), Travaux de réaménagement de la gare cycliste (19-158606). [source](https://www.boamp.fr/pages/avis/?q=idweb:"19-158606")  
  **Predicted** If the first works call for a named building operation is published on BOAMP, expect a further works call from the same buyer for the same operation between 15 and 365 days later. Window closes 2020-10-17.  
  **Happened** 2019-11-15, 28 days later: MAIRIE DE SAINT-MEDARD-EN-JALLES (dept 33), Travaux de réaménagement de la gare cycliste. [boamp:19-172415](https://www.boamp.fr/pages/avis/?q=idweb:"19-172415")
- **Saw** 2020-08-13: Mairie de Talence (dept 33), Réhabilitation du stade nautique Henri Deschamps (20-102114). [source](https://www.boamp.fr/pages/avis/?q=idweb:"20-102114")  
  **Predicted** If the first works call for a named building operation is published on BOAMP, expect a further works call from the same buyer for the same operation between 15 and 365 days later. Window closes 2021-08-13.  
  **Happened** 2021-01-11, 151 days later: Mairie de Talence (dept 33), Réhabilitation du stade nautique Henri DeschampsPrécédemment, deux consultations passées en procédure formalisée et en procédure adaptée ont été lancées de la manière suivante : Procédure formal... [boamp:21-3893](https://www.boamp.fr/pages/avis/?q=idweb:"21-3893")
- **Saw** 2022-02-07: SDIS de la Guadeloupe (dept 971), construction d'un (01) centre d'incendie et de secours (cis) pour le compte du service départemental d'incendie et de secours de la guadeloupe (sdis 971) à pointe-noire (22-17805). [source](https://www.boamp.fr/pages/avis/?q=idweb:"22-17805")  
  **Predicted** If the first works call for a named building operation is published on BOAMP, expect a further works call from the same buyer for the same operation between 15 and 365 days later. Window closes 2023-02-07.  
  **Happened** 2022-10-03, 238 days later: SDIS de la Guadeloupe (dept 971), marché public de travaux relancé suite à une déclaration sans suite ou infurctueux des lots 02 à 11 pour le compte du sdis 971 à pointe-noire. [boamp:22-129335](https://www.boamp.fr/pages/avis/?q=idweb:"22-129335")
- **Saw** 2022-10-27: Conseil départemental du Gard (dept 30), Construction d'un Centre Médico-social à Villeneuve-lez-Avignon (I) (22-144664). [source](https://www.boamp.fr/pages/avis/?q=idweb:"22-144664")  
  **Predicted** If the first works call for a named building operation is published on BOAMP, expect a further works call from the same buyer for the same operation between 15 and 365 days later. Window closes 2023-10-27.  
  **Happened** 2023-01-25, 90 days later: Conseil départemental du Gard (dept 30), Construction d'un Centre Médico-social à Villeneuve-lez-Avignon (I). [boamp:23-12009](https://www.boamp.fr/pages/avis/?q=idweb:"23-12009")
- **Saw** 2022-12-23: Centre Hospitalier Emile Durkheim (dept 88), Désamiantage des plateaux du bâtiment Saint Charles du CHI Hôpitaux du Massif des Vosges (Site de Saint-Dié) (22-170161). [source](https://www.boamp.fr/pages/avis/?q=idweb:"22-170161")  
  **Predicted** If the first works call for a named building operation is published on BOAMP, expect a further works call from the same buyer for the same operation between 15 and 365 days later. Window closes 2023-12-23.  
  **Happened** 2023-02-10, 49 days later: Centre Hospitalier Emile Durkheim (dept 88), Intégration IFSI IFAS et sécurisation incendie du bâtiment Saint Charles - Site de Saint Dié Des Vosges du CHI HMV. [boamp:23-20157](https://www.boamp.fr/pages/avis/?q=idweb:"23-20157")

Signals with no tender (false alarms): 2018-06-28 Cté Cnes Coeur d'Ostrevent (dept 59) (18-89820); 2022-01-31 Ministère de la Justice (dept 41) (22-15680); 2023-05-23 COMMUNE DE SONCHAMP (dept 78) (23-70013).
Tenders with no signal (misses): [boamp:26-115112](https://www.boamp.fr/pages/avis/?q=idweb:"26-115112") 2026-11-28; [boamp:26-115066](https://www.boamp.fr/pages/avis/?q=idweb:"26-115066") 2026-11-28; [boamp:26-115092](https://www.boamp.fr/pages/avis/?q=idweb:"26-115092") 2026-11-28.

Corpus: 4,720,359 notices (2,120,847 calls), 2017-01-01 to 2026-11-28; plus lab/corpus_extra/w4bs-fr-boamp-works.jsonl (274114 tenders). Thresholds: lab/bench.py, top of file.
