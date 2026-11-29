# PROVEN: France: architect call for a named building, then the works call (BOAMP): sports-pool

**Idea.** When a French buyer looks for the architect of a named building, the works call for that building follows one to three years later.
**Rule.** If a French public buyer publishes on BOAMP a call for a designer (maîtrise d'oeuvre or design contest) for a named building operation, expect a works call from the same buyer whose object holds the operation's distinctive words within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** BOAMP, Bulletin officiel des annonces des marchés publics (open API boamp-datadila.opendatasoft.com, Licence Ouverte 2.0)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 1531 in the file, 1498 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 33%: 492 of 1498 (95% interval 31% to 35%) |
| Baseline 1: same organisations, random days away from the signal's own window | 4.4% (organisation level; after the signal: 33%; n=1498) |
| Baseline 2: matched organisations without the signal | 0.2% (893 control organisations) |
| Same organisations, same length of time just before the signal | 0.1% |
| Lift over random days | 7.40 (95% interval 5.79 to 9.46) |
| Lift over matched organisations | 140.71 (95% interval 49.29 to 401.69) |
| Lead time (signal to tender) | median 422.5 days; middle half 294.5 to 533.2; 100% at least 30 days ahead (n=492) |
| Real tenders in scope | 52424; caught 736 (1.4%); missed 51688 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the works call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 1509 | 13% (189) | 0.5% (240 of 52424) | 2.54 |
| balanced | 730 | 1498 | 33% (492) | 1.4% (736 of 52424) | 7.40 |
| wide | 1095 | 1284 | 42% (536) | 2.0% (1026 of 52424) | 8.56 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1498 scoreable signals (need 30)
- PASS **hit rate**: 33%, 95% interval 31% to 35% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 7.40 (95% interval 5.79 to 9.46) over a baseline of 4.4%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 140.71 (95% interval 49.29 to 401.69) over a baseline of 0.2%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 422.5 days (need 30)
- PASS **holds after the cut date**: cut 2022-11-19: before 35% (369 of 1048), after 27% (123 of 450)

## Leakage
- Signals with any linked tender: 647. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 1.

## Out of time
- cut 2022-11-19: before 35% (369 of 1048), after 27% (123 of 450). Holds.

## Organisations
- 1201 organisations in the signals, 1179 found as buyers in the corpus (1124 exact name, 52 by name inside name, 3 by key words, 0 by national id); 22 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2018-09-11: commune de Portet sur Garonne (dept 31), marché de maîtrise d'oeuvre pour la création d'une salle associative au gymnase jules vallès à portet sur garonne (18-120617). [source](https://www.boamp.fr/pages/avis/?q=idweb:"18-120617")  
  **Predicted** If a French public buyer publishes on BOAMP a call for a designer (maîtrise d'oeuvre or design contest) for a named building operation, expect a works call from the same buyer whose object holds the operation's distinctive words within 730 days. Window closes 2020-09-10.  
  **Happened** 2019-03-26, 196 days later: commune de Portet sur Garonne (dept 31), La présente consultation à pour objet relatif à la mise en conformité et aux travaux d'extension du gymnase Jules Vallès à Portet sur Garonne. [boamp:19-47298](https://www.boamp.fr/pages/avis/?q=idweb:"19-47298")
- **Saw** 2018-12-13: CC DU BASSIN AUTERIVAIN HAUT GARONNAIS (dept 31), Maîtrise d'oeuvre pour la construction d'un gymnase à Cintegabelle (18-173774). [source](https://www.boamp.fr/pages/avis/?q=idweb:"18-173774")  
  **Predicted** If a French public buyer publishes on BOAMP a call for a designer (maîtrise d'oeuvre or design contest) for a named building operation, expect a works call from the same buyer whose object holds the operation's distinctive words within 730 days. Window closes 2020-12-12.  
  **Happened** 2020-05-29, 533 days later: CC DU BASSIN AUTERIVAIN HAUT GARONNAIS (dept 31), Construction du gymnase et rénovation des vestiaires de Cintegabelle. [boamp:20-69949](https://www.boamp.fr/pages/avis/?q=idweb:"20-69949")
- **Saw** 2021-10-17: DINAN AGGLOMERATION (dept 22), Concours restreint de maitrise d'oeuvre sur 'esquisse +' pour la maitrise d'oeuvre pour la construction du centre aquatique de Dinan Agglomération (21-138810). [source](https://www.boamp.fr/pages/avis/?q=idweb:"21-138810")  
  **Predicted** If a French public buyer publishes on BOAMP a call for a designer (maîtrise d'oeuvre or design contest) for a named building operation, expect a works call from the same buyer whose object holds the operation's distinctive words within 730 days. Window closes 2023-10-17.  
  **Happened** 2023-07-21, 642 days later: DINAN AGGLOMERATION (dept 22), Construction du centre aquatique de Dinan Agglomération. [boamp:23-102849](https://www.boamp.fr/pages/avis/?q=idweb:"23-102849")
- **Saw** 2022-07-22: commune de Parigné l'Evêque (dept 72), Restructuration et extension du bâtiment vestiaires - tribunes de football à Parigné l'évêque (72) (22-102670). [source](https://www.boamp.fr/pages/avis/?q=idweb:"22-102670")  
  **Predicted** If a French public buyer publishes on BOAMP a call for a designer (maîtrise d'oeuvre or design contest) for a named building operation, expect a works call from the same buyer whose object holds the operation's distinctive words within 730 days. Window closes 2024-07-21.  
  **Happened** 2023-05-11, 293 days later: commune de Parigné l'Evêque (dept 72), Restructuration Et Extension Du Bâtiment Vestiaires - Tribunes De Football Sur La Commune De Parigné L'évêque. [boamp:23-64123](https://www.boamp.fr/pages/avis/?q=idweb:"23-64123")
- **Saw** 2024-06-05: Ville de Vidauban (dept 83), mission de maitrise d’œuvre pour la création d’un bâtiment à usage sportif et associatif (SAINT PONS). (24-65446). [source](https://www.boamp.fr/pages/avis/?q=idweb:"24-65446")  
  **Predicted** If a French public buyer publishes on BOAMP a call for a designer (maîtrise d'oeuvre or design contest) for a named building operation, expect a works call from the same buyer whose object holds the operation's distinctive words within 730 days. Window closes 2026-06-05.  
  **Happened** 2025-08-01, 422 days later: Ville de Vidauban (dept 83), Création d’un bâtiment à usage sportif et associatif. [boamp:25-88335](https://www.boamp.fr/pages/avis/?q=idweb:"25-88335")

Signals with no tender (false alarms): 2018-01-06 DEUX SEVRES AMENAGEMENT (dept 79) (18-1089); 2020-05-17 CENOVIA CITES (dept 72) (20-64510); 2022-10-23 Commune du Thoronet (dept 83) (22-141958).
Tenders with no signal (misses): [boamp:26-115092](https://www.boamp.fr/pages/avis/?q=idweb:"26-115092") 2026-11-28; [boamp:26-114620](https://www.boamp.fr/pages/avis/?q=idweb:"26-114620") 2026-11-27; [boamp:26-114490](https://www.boamp.fr/pages/avis/?q=idweb:"26-114490") 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2017-01-01 to 2026-11-28; plus lab/corpus_extra/w4bs-fr-boamp-works.jsonl (274114 tenders). Thresholds: lab/bench.py, top of file.
