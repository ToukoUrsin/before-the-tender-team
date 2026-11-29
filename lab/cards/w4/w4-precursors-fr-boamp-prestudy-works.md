# DEAD: France: BOAMP notice for a programming or feasibility study, operation management or delegated-owner contract, then the works call

**Idea.** A feasibility study, a programming mission, a 'conduite d'opération' or an owner's mandate for a named project is bought before the works.
**Rule.** If a French buyer publishes on BOAMP a call or award notice for a feasibility study, programming mission, operation-management or owner's-mandate contract naming a project, expect a works call from the same buyer whose title holds the project's distinctive words within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** BOAMP, Bulletin officiel des annonces des marchés publics (open API boamp-datadila.opendatasoft.com, Licence Ouverte 2.0)

**Verdict: DEAD.** almost never followed by a tender: 3.3% of 4635, interval tops out at 3.9%

| | |
|---|---|
| Signals | 5612 in the file, 4635 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 3.3%: 153 of 4635 (95% interval 2.8% to 3.9%) |
| Baseline 1: same organisations, random days away from the signal's own window | 2.2% (organisation level; after the signal: 3.3%; n=4634) |
| Baseline 2: matched organisations without the signal | 0.1% (1047 control organisations) |
| Same organisations, same length of time just before the signal | 0.3% |
| Lift over random days | 1.51 (95% interval 1.18 to 1.93) |
| Lift over matched organisations | 32.66 (95% interval 13.06 to 81.70) |
| Lead time (signal to tender) | median 400.0 days; middle half 160.0 to 561.0; 90% at least 30 days ahead (n=153) |
| Real tenders in scope | 117905; caught 219 (0.2%); missed 117686 |
| Of those in Viran's dataset | 60 in scope, 0 caught |

## What to tune: how specific the project name must be: 3 distinctive words (0.9), 2 or more (0.6), 1 or more (0.3); all of them must be in the tender title
Fewer false alarms: raise the confidence threshold: keep only the signals the source or the extraction is sure about. Fewer misses: lower the confidence threshold.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 0.9 | 3964 | 3.1% (123) | 0.1% (160 of 117905) | 1.77 |
| balanced | 0.6 | 4635 | 3.3% (153) | 0.2% (219 of 117905) | 1.51 |
| wide | 0.3 | 4867 | 3.7% (180) | 0.2% (255 of 117905) | 1.54 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 4635 scoreable signals (need 30)
- FAIL **hit rate**: 3.3%, 95% interval 2.8% to 3.9% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.51 (95% interval 1.18 to 1.93) over a baseline of 2.2%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 32.66 (95% interval 13.06 to 81.70) over a baseline of 0.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 400.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-01-01: before 3.4% (124 of 3606), after 2.8% (29 of 1029)

## Leakage
- Signals with any linked tender: 188. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 6 (3.9%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 4.

## Out of time
- cut 2023-01-01: before 3.4% (124 of 3606), after 2.8% (29 of 1029). Holds.

## Organisations
- 2968 organisations in the signals, 2965 found as buyers in the corpus (2954 exact name, 9 by name inside name, 2 by key words, 0 by national id); 3 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2017-12-31: Conseil Général de la Dordogne (dept 24), Mandat de maîtrise d'ouvrage publique dans le cadre de la restructuration, l'adaptation et l'extension du Campus Périgord à Périgueux (17-183513). [source](https://www.boamp.fr/pages/avis/?q=idweb:17-183513)  
  **Predicted** If a French buyer publishes on BOAMP a call or award notice for a feasibility study, programming mission, operation-management or owner's-mandate contract naming a project, expect a works call from the same buyer whose title holds the project's distinctive words within 730 days. Window closes 2019-12-31.  
  **Happened** 2019-10-31, 669 days later: Conseil Général de la Dordogne (dept 24), Restructuration, adaptation et extension du Campus Périgord à Périgueux. 15 lots. [boamp:19-166168](https://www.boamp.fr/pages/avis/?q=idweb:19-166168)
- **Saw** 2020-01-07: CROUS de Nantes (dept 44), Mission de conduite d'opération pour l'extension/réhabilitation du Restaurant Universitaire Heinlex à St Nazaire (20-1737). [source](https://www.boamp.fr/pages/avis/?q=idweb:20-1737)  
  **Predicted** If a French buyer publishes on BOAMP a call or award notice for a feasibility study, programming mission, operation-management or owner's-mandate contract naming a project, expect a works call from the same buyer whose title holds the project's distinctive words within 730 days. Window closes 2022-01-06.  
  **Happened** 2020-02-10, 34 days later: CROUS de Nantes (dept 44), Remplacement de lits relevables à la Cité Universitaire Heinlex à St Nazaire. [boamp:20-20283](https://www.boamp.fr/pages/avis/?q=idweb:20-20283)
- **Saw** 2021-12-21: DEPARTEMENT DES PYRENEES-ORIENTALES (dept 66), ETUDES DE PROGRAMMATION POUR LA RESTAURATION ET L'AMENAGEMENT DU CHATEAU DE CASTELNOU (21-167815). [source](https://www.boamp.fr/pages/avis/?q=idweb:21-167815)  
  **Predicted** If a French buyer publishes on BOAMP a call or award notice for a feasibility study, programming mission, operation-management or owner's-mandate contract naming a project, expect a works call from the same buyer whose title holds the project's distinctive words within 730 days. Window closes 2023-12-21.  
  **Happened** 2022-05-30, 160 days later: DEPARTEMENT DES PYRENEES-ORIENTALES (dept 66), Chateau De Castelnou - Pre-Consolidation Des Facades 1, 2, 3, 4, 5, 6. [boamp:22-75704](https://www.boamp.fr/pages/avis/?q=idweb:22-75704)
- **Saw** 2022-01-20: SDIS25 (dept 25), Conduite d'Opération pour la construction du centre d'incendie et de secours de Saint-Hippolyte (22-10361). [source](https://www.boamp.fr/pages/avis/?q=idweb:22-10361)  
  **Predicted** If a French buyer publishes on BOAMP a call or award notice for a feasibility study, programming mission, operation-management or owner's-mandate contract naming a project, expect a works call from the same buyer whose title holds the project's distinctive words within 730 days. Window closes 2024-01-20.  
  **Happened** 2023-08-04, 561 days later: SDIS25 (dept 25), Construction du Centre d'Incendie et de Secours de Saint Hippolyte. [boamp:23-111487](https://www.boamp.fr/pages/avis/?q=idweb:23-111487)
- **Saw** 2022-11-02: Ville de Vincennes (dept 94), Conduite d'opérations pour la restructuration et l'extension du centre culturel et sportif Georges Pompidou à Vincennes (22-146902). [source](https://www.boamp.fr/pages/avis/?q=idweb:22-146902)  
  **Predicted** If a French buyer publishes on BOAMP a call or award notice for a feasibility study, programming mission, operation-management or owner's-mandate contract naming a project, expect a works call from the same buyer whose title holds the project's distinctive words within 730 days. Window closes 2024-11-01.  
  **Happened** 2023-12-07, 400 days later: Ville de Vincennes (dept 94), Travaux de la phase 1 pour la restructuration et l'extension du centre culturel et sportif Georges Pompidou à Vincennes. [boamp:23-169602](https://www.boamp.fr/pages/avis/?q=idweb:23-169602)

Signals with no tender (false alarms): 2017-01-03 Cté d'Agglomération du Pays Ajaccien (dept 20A) (16-171463); 2019-06-07 COMMUNAUTE URBAINE DU GRAND REIMS (dept 51) (19-88255); 2022-02-08 COBAS (dept 33) (22-19920).
Tenders with no signal (misses): [boamp:26-114988](https://www.boamp.fr/pages/avis/?q=idweb:26-114988) 2026-11-28; [boamp:26-115112](https://www.boamp.fr/pages/avis/?q=idweb:26-115112) 2026-11-28; [ted:825246-2026](https://ted.europa.eu/en/notice/-/detail/825246-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2017-01-01 to 2026-11-28; plus lab/corpus_extra/w4-precursors-fr-boamp-calls.jsonl (916463 tenders). Thresholds: lab/bench.py, top of file.
