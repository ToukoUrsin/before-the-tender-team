# PROVEN: France: architect call for a named building, then the works call (BOAMP): hospital-ehpad

**Idea.** When a French buyer looks for the architect of a named building, the works call for that building follows one to three years later.
**Rule.** If a French public buyer publishes on BOAMP a call for a designer (maîtrise d'oeuvre or design contest) for a named building operation, expect a works call from the same buyer whose object holds the operation's distinctive words within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** BOAMP, Bulletin officiel des annonces des marchés publics (open API boamp-datadila.opendatasoft.com, Licence Ouverte 2.0)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 1171 in the file, 1128 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 26%: 298 of 1128 (95% interval 24% to 29%) |
| Baseline 1: same organisations, random days away from the signal's own window | 3.1% (organisation level; after the signal: 26%; n=1128) |
| Baseline 2: matched organisations without the signal | 0.1% (830 control organisations) |
| Same organisations, same length of time just before the signal | 0% |
| Lift over random days | 8.33 (95% interval 5.95 to 11.67) |
| Lift over matched organisations | 199.00 (95% interval 40.09 to 987.85) |
| Lead time (signal to tender) | median 426.5 days; middle half 295.5 to 582.0; 99% at least 30 days ahead (n=298) |
| Real tenders in scope | 27397; caught 435 (1.6%); missed 26962 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the works call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 1146 | 9.9% (113) | 0.5% (139 of 27397) | 2.79 |
| balanced | 730 | 1128 | 26% (298) | 1.6% (435 of 27397) | 8.33 |
| wide | 1095 | 925 | 34% (310) | 2.2% (600 of 27397) | 9.06 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1128 scoreable signals (need 30)
- PASS **hit rate**: 26%, 95% interval 24% to 29% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 8.33 (95% interval 5.95 to 11.67) over a baseline of 3.1%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 199.00 (95% interval 40.09 to 987.85) over a baseline of 0.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 426.5 days (need 30)
- PASS **holds after the cut date**: cut 2023-02-25: before 30% (234 of 789), after 19% (64 of 339)

## Leakage
- Signals with any linked tender: 392. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (0.3%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-02-25: before 30% (234 of 789), after 19% (64 of 339). Holds.

## Organisations
- 806 organisations in the signals, 782 found as buyers in the corpus (697 exact name, 69 by name inside name, 16 by key words, 0 by national id); 24 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2018-09-16: Ville de Paris (dept 75), Maîtrise d'oeuvre pour la restructuration du Centre de santé Edison situé 44, rue Charles Moureu, 75013 Paris (18-128396). [source](https://www.boamp.fr/pages/avis/?q=idweb:"18-128396")  
  **Predicted** If a French public buyer publishes on BOAMP a call for a designer (maîtrise d'oeuvre or design contest) for a named building operation, expect a works call from the same buyer whose object holds the operation's distinctive words within 730 days. Window closes 2020-09-15.  
  **Happened** 2019-03-27, 192 days later: Ville de Paris (dept 75), Travaux pour le réaménagement des aires extérieures du Centre Sportif Charles Moureu 17/47 avenue Edison 75013 Paris - consultation en 4 lots juridiques Lot 1 Rénovation des surfaces sportives et c... [boamp:19-48329](https://www.boamp.fr/pages/avis/?q=idweb:"19-48329")
- **Saw** 2020-01-23: Centre Hospitalier de Versailles (dept 78), Missions de Maîtrise d'oeuvre pour l'aménagement de locaux en Hôpital De Jour de médecine thérapeutique au Centre Hospitalier de Versailles (20-9675). [source](https://www.boamp.fr/pages/avis/?q=idweb:"20-9675")  
  **Predicted** If a French public buyer publishes on BOAMP a call for a designer (maîtrise d'oeuvre or design contest) for a named building operation, expect a works call from the same buyer whose object holds the operation's distinctive words within 730 days. Window closes 2022-01-22.  
  **Happened** 2021-08-27, 582 days later: Centre Hospitalier de Versailles (dept 78), Travaux d'aménagement de locaux en hôpital de jour de médecine thérapeutique du Centre Hospitalier de Versailles. [boamp:21-116430](https://www.boamp.fr/pages/avis/?q=idweb:"21-116430")
- **Saw** 2022-04-07: HOPITAUX UNIVERSITAIRES DE STRASBOURG (dept 67), Marché de maitrise d'oeuvre pour l'aménagement d'appartements thérapeutiques au Centre Hospitalier d'Erstein (22-50906). [source](https://www.boamp.fr/pages/avis/?q=idweb:"22-50906")  
  **Predicted** If a French public buyer publishes on BOAMP a call for a designer (maîtrise d'oeuvre or design contest) for a named building operation, expect a works call from the same buyer whose object holds the operation's distinctive words within 730 days. Window closes 2024-04-06.  
  **Happened** 2023-01-27, 295 days later: HOPITAUX UNIVERSITAIRES DE STRASBOURG (dept 67), Travaux pour l'aménagement d'appartements thérapeutiques au Centre Hospitalier Erstein. [boamp:23-13409](https://www.boamp.fr/pages/avis/?q=idweb:"23-13409")
- **Saw** 2023-01-18: Cté de Cnes du Gévaudan (dept 48), marché de maîtrise d'oeuvre pour la réhabilitation de l'îlot Châtillon à Marvejols (intégration d'une maison de santé, de France Services, de logements et d'un espace culturel) (23-7132). [source](https://www.boamp.fr/pages/avis/?q=idweb:"23-7132")  
  **Predicted** If a French public buyer publishes on BOAMP a call for a designer (maîtrise d'oeuvre or design contest) for a named building operation, expect a works call from the same buyer whose object holds the operation's distinctive words within 730 days. Window closes 2025-01-17.  
  **Happened** 2024-11-08, 660 days later: Cté de Cnes du Gévaudan (dept 48), RÉHABILITATION DE L'ILOT CHATILLON EN MAISON DE SANTÉ, LOCAUX POUR FRANCE SERVICES ET LOGEMENTS A MARVEJOLS - lot 14 - peinture. [boamp:24-126682](https://www.boamp.fr/pages/avis/?q=idweb:"24-126682")
- **Saw** 2024-02-25: Centre Hospitalier de Valence - Etablissement support GHT DAV (dept 26), Concours de maîtrise d'oeuvre pour la construction d'un EHPAD de 60 lits sur le site Rocher (07110) (24-22867). [source](https://www.boamp.fr/pages/avis/?q=idweb:"24-22867")  
  **Predicted** If a French public buyer publishes on BOAMP a call for a designer (maîtrise d'oeuvre or design contest) for a named building operation, expect a works call from the same buyer whose object holds the operation's distinctive words within 730 days. Window closes 2026-02-24.  
  **Happened** 2025-04-25, 425 days later: Centre Hospitalier de Valence - Etablissement support GHT DAV (dept 26), Travaux d'extension de 60 lits d'EHPAD site de Rocher 07. [boamp:25-46214](https://www.boamp.fr/pages/avis/?q=idweb:"25-46214")

Signals with no tender (false alarms): 2018-01-05 Noues de Sienne (dept 14) (18-1036); 2021-02-10 Blangy Pont l'Evêque Intercom (dept 14) (21-17562); 2023-02-21 Centre Hospitalier de Pau (dept 64) (23-24808).
Tenders with no signal (misses): [boamp:26-115233](https://www.boamp.fr/pages/avis/?q=idweb:"26-115233") 2026-11-27; [boamp:26-114689](https://www.boamp.fr/pages/avis/?q=idweb:"26-114689") 2026-11-27; [boamp:26-115508](https://www.boamp.fr/pages/avis/?q=idweb:"26-115508") 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2017-01-01 to 2026-11-28; plus lab/corpus_extra/w4bs-fr-boamp-works.jsonl (274114 tenders). Thresholds: lab/bench.py, top of file.
