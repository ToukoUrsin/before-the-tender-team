# PROVEN: France: architect call for a named building, then the works call (BOAMP): housing

**Idea.** When a French buyer looks for the architect of a named building, the works call for that building follows one to three years later.
**Rule.** If a French public buyer publishes on BOAMP a call for a designer (maîtrise d'oeuvre or design contest) for a named building operation, expect a works call from the same buyer whose object holds the operation's distinctive words within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** BOAMP, Bulletin officiel des annonces des marchés publics (open API boamp-datadila.opendatasoft.com, Licence Ouverte 2.0)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 1251 in the file, 1207 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 13%: 162 of 1207 (95% interval 12% to 15%) |
| Baseline 1: same organisations, random days away from the signal's own window | 2.6% (organisation level; after the signal: 13%; n=1207) |
| Baseline 2: matched organisations without the signal | 0.0% (810 control organisations) |
| Same organisations, same length of time just before the signal | 0% |
| Lift over random days | 5.12 (95% interval 3.53 to 7.43) |
| Lift over matched organisations | 180.56 (95% interval 22.78 to 1431.16) |
| Lead time (signal to tender) | median 433.0 days; middle half 272.5 to 580.0; 99% at least 30 days ahead (n=162) |
| Real tenders in scope | 21281; caught 261 (1.2%); missed 21020 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the works call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 1220 | 5.6% (68) | 0.4% (95 of 21281) | 2.21 |
| balanced | 730 | 1207 | 13% (162) | 1.2% (261 of 21281) | 5.12 |
| wide | 1095 | 1017 | 19% (192) | 1.8% (377 of 21281) | 5.69 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1207 scoreable signals (need 30)
- PASS **hit rate**: 13%, 95% interval 12% to 15% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 5.12 (95% interval 3.53 to 7.43) over a baseline of 2.6%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 180.56 (95% interval 22.78 to 1431.16) over a baseline of 0.0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 433.0 days (need 30)
- PASS **holds after the cut date**: cut 2022-11-05: before 15% (124 of 845), after 10% (38 of 362)

## Leakage
- Signals with any linked tender: 243. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (0.6%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2022-11-05: before 15% (124 of 845), after 10% (38 of 362). Holds.

## Organisations
- 623 organisations in the signals, 600 found as buyers in the corpus (526 exact name, 61 by name inside name, 13 by key words, 0 by national id); 23 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2019-10-29: Département des Alpes de Hte Provence (dept 4), Numéro de la consultation : 19SCN004 Marché de maîtrise d'oeuvre pour la réhabilitation de l'hébergement du centre d'astronomie - St Michel l'Observatoire (19-164229). [source](https://www.boamp.fr/pages/avis/?q=idweb:"19-164229")  
  **Predicted** If a French public buyer publishes on BOAMP a call for a designer (maîtrise d'oeuvre or design contest) for a named building operation, expect a works call from the same buyer whose object holds the operation's distinctive words within 730 days. Window closes 2021-10-28.  
  **Happened** 2021-08-26, 667 days later: Département des Alpes de Hte Provence (dept 4), Réhabilitation du Centre d'Astronomie de Saint Michel L'Observatoire. [boamp:21-115797](https://www.boamp.fr/pages/avis/?q=idweb:"21-115797")
- **Saw** 2020-01-10: Pantin Habitat (dept 93), Mission de maîtrise d'oeuvre pour l'exécution des travaux de rénovation et d'amélioration thermique des bâtiments situés 42 et 44 rue des Pommiers à Pantin (20-3919). [source](https://www.boamp.fr/pages/avis/?q=idweb:"20-3919")  
  **Predicted** If a French public buyer publishes on BOAMP a call for a designer (maîtrise d'oeuvre or design contest) for a named building operation, expect a works call from the same buyer whose object holds the operation's distinctive words within 730 days. Window closes 2022-01-09.  
  **Happened** 2021-03-17, 432 days later: Pantin Habitat (dept 93), Travaux de rénovation et amélioration thermique du bâtiment d'habitations situé 42 et 44 rue des Pommiers à Pantin. [boamp:21-35631](https://www.boamp.fr/pages/avis/?q=idweb:"21-35631")
- **Saw** 2022-02-10: SEMPA (dept 13), Maitrise d'oeuvre: Rénovation globale de la résidence des Ferrages - commune de Tarascon (22-20122). [source](https://www.boamp.fr/pages/avis/?q=idweb:"22-20122")  
  **Predicted** If a French public buyer publishes on BOAMP a call for a designer (maîtrise d'oeuvre or design contest) for a named building operation, expect a works call from the same buyer whose object holds the operation's distinctive words within 730 days. Window closes 2024-02-10.  
  **Happened** 2022-11-09, 272 days later: SEMPA (dept 13), Mise en sécurité des façades - Résidence les Ferrages - Tarascon. [boamp:22-149642](https://www.boamp.fr/pages/avis/?q=idweb:"22-149642")
- **Saw** 2024-02-08: CHU de Lille - ES du GHT LMFI (dept 59), Mission de Maitrise d'oeuvre pour la rénovation et l'extension de la résidence Jean de Luxembourg à Haubourdin et l'extension de la résidence les magnolias de Loos (24-15228). [source](https://www.boamp.fr/pages/avis/?q=idweb:"24-15228")  
  **Predicted** If a French public buyer publishes on BOAMP a call for a designer (maîtrise d'oeuvre or design contest) for a named building operation, expect a works call from the same buyer whose object holds the operation's distinctive words within 730 days. Window closes 2026-02-07.  
  **Happened** 2024-07-24, 167 days later: CHU de Lille - ES du GHT LMFI (dept 59), Travaux pour la création d'un Pôle d'Activités et de Soins Adaptés (Pasa) sur le site Jean de Luxembourg à Haubourdin du Groupe Hospitalier Loos Haubourdin. [boamp:24-87356](https://www.boamp.fr/pages/avis/?q=idweb:"24-87356")
- **Saw** 2024-02-28: Société immobilière picarde d'HLM (dept 80), Mission de Maitrise d'OEuvre pour la Réhabilitation de 128 logements collectifs rue Ambroise Paré, rue Victor Hugo et Boulevard du Poilu à PERONNE (24-24199). [source](https://www.boamp.fr/pages/avis/?q=idweb:"24-24199")  
  **Predicted** If a French public buyer publishes on BOAMP a call for a designer (maîtrise d'oeuvre or design contest) for a named building operation, expect a works call from the same buyer whose object holds the operation's distinctive words within 730 days. Window closes 2026-02-27.  
  **Happened** 2025-09-21, 571 days later: Société immobilière picarde d'HLM (dept 80), REHABILITATION DE 128 LOGEMENTS COLLECTIFS SITUES RUE AMBROISE PARE, BOULEVARD DU POILU ET RUE VICTOR HUGO A PERONNE (80200). [boamp:25-104627](https://www.boamp.fr/pages/avis/?q=idweb:"25-104627")

Signals with no tender (false alarms): 2018-01-10 Maison Familiale de Loire Atlantique (dept 44) (18-283); 2020-05-17 SAGEM (dept 83) (20-64908); 2022-08-06 DRSID Lyon (dept 83) (22-108901).
Tenders with no signal (misses): [boamp:26-115511](https://www.boamp.fr/pages/avis/?q=idweb:"26-115511") 2026-11-27; [boamp:26-115234](https://www.boamp.fr/pages/avis/?q=idweb:"26-115234") 2026-11-27; [boamp:26-115242](https://www.boamp.fr/pages/avis/?q=idweb:"26-115242") 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2017-01-01 to 2026-11-28; plus lab/corpus_extra/w4bs-fr-boamp-works.jsonl (274114 tenders). Thresholds: lab/bench.py, top of file.
