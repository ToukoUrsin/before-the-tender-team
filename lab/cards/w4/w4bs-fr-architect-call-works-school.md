# PROVEN: France: architect call for a named building, then the works call (BOAMP): school

**Idea.** When a French buyer looks for the architect of a named building, the works call for that building follows one to three years later.
**Rule.** If a French public buyer publishes on BOAMP a call for a designer (maîtrise d'oeuvre or design contest) for a named building operation, expect a works call from the same buyer whose object holds the operation's distinctive words within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** BOAMP, Bulletin officiel des annonces des marchés publics (open API boamp-datadila.opendatasoft.com, Licence Ouverte 2.0)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 2626 in the file, 2526 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 31%: 790 of 2526 (95% interval 30% to 33%) |
| Baseline 1: same organisations, random days away from the signal's own window | 4.4% (organisation level; after the signal: 31%; n=2526) |
| Baseline 2: matched organisations without the signal | 0.2% (836 control organisations) |
| Same organisations, same length of time just before the signal | 0.1% |
| Lift over random days | 7.03 (95% interval 5.82 to 8.50) |
| Lift over matched organisations | 149.15 (95% interval 63.59 to 349.81) |
| Lead time (signal to tender) | median 454.0 days; middle half 320.0 to 577.5; 100% at least 30 days ahead (n=790) |
| Real tenders in scope | 55985; caught 1217 (2.2%); missed 54768 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the works call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 2560 | 11% (271) | 0.6% (349 of 55985) | 2.07 |
| balanced | 730 | 2526 | 31% (790) | 2.2% (1217 of 55985) | 7.03 |
| wide | 1095 | 2114 | 42% (879) | 3.1% (1724 of 55985) | 9.85 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 2526 scoreable signals (need 30)
- PASS **hit rate**: 31%, 95% interval 30% to 33% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 7.03 (95% interval 5.82 to 8.50) over a baseline of 4.4%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 149.15 (95% interval 63.59 to 349.81) over a baseline of 0.2%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 454.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-01-28: before 34% (597 of 1769), after 26% (193 of 757)

## Leakage
- Signals with any linked tender: 1085. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 2 (0.3%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 1.

## Out of time
- cut 2023-01-28: before 34% (597 of 1769), after 26% (193 of 757). Holds.

## Organisations
- 1883 organisations in the signals, 1821 found as buyers in the corpus (1664 exact name, 142 by name inside name, 15 by key words, 0 by national id); 62 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2018-03-20: Commune de Valdahon (dept 25), mission de maitrise d'oeuvre pour la construction d'un centre périscolaire et d'une salle de restauration scolaire - locaux modulaires - sur le site du pole scolaire lavoisier de valdahon (18-38106). [source](https://www.boamp.fr/pages/avis/?q=idweb:"18-38106")  
  **Predicted** If a French public buyer publishes on BOAMP a call for a designer (maîtrise d'oeuvre or design contest) for a named building operation, expect a works call from the same buyer whose object holds the operation's distinctive words within 730 days. Window closes 2020-03-19.  
  **Happened** 2019-06-17, 454 days later: Commune de Valdahon (dept 25), Construction d'un centre périscolaire et salle de restauration sur le site du pôle Lavoisier de Valdahon. [boamp:19-93023](https://www.boamp.fr/pages/avis/?q=idweb:"19-93023")
- **Saw** 2018-04-13: COMMUNE DE TERRES DE CAUX (dept 76), marché de maîtrise d'oeuvre pour l'extension d'une école élémentaire à ricarville - terres-de-caux (18-45556). [source](https://www.boamp.fr/pages/avis/?q=idweb:"18-45556")  
  **Predicted** If a French public buyer publishes on BOAMP a call for a designer (maîtrise d'oeuvre or design contest) for a named building operation, expect a works call from the same buyer whose object holds the operation's distinctive words within 730 days. Window closes 2020-04-12.  
  **Happened** 2018-11-07, 208 days later: COMMUNE DE TERRES DE CAUX (dept 76), agrandissement de l'école élémentaire luc ferry à ricarville , commune de terres-de-caux. [boamp:18-154758](https://www.boamp.fr/pages/avis/?q=idweb:"18-154758")
- **Saw** 2020-08-17: Commune de Basse-Goulaine (dept 44), maîtrise d'oeuvre pour l'extension du centre de loisirs de la herdrie (20-102776). [source](https://www.boamp.fr/pages/avis/?q=idweb:"20-102776")  
  **Predicted** If a French public buyer publishes on BOAMP a call for a designer (maîtrise d'oeuvre or design contest) for a named building operation, expect a works call from the same buyer whose object holds the operation's distinctive words within 730 days. Window closes 2022-08-17.  
  **Happened** 2021-07-03, 320 days later: Commune de Basse-Goulaine (dept 44), EXTENSION DU CENTRE DE LOISIRS DE LA HERDRIE A BASSE-GOULAINE. [boamp:21-91120](https://www.boamp.fr/pages/avis/?q=idweb:"21-91120")
- **Saw** 2021-12-21: Mairie de Châteaufort (dept 78), Marché de maîtrise d'oeuvre pour la construction d'une école maternelle pour la commune de CHATEAUFORT - Phase candidature (21-168197). [source](https://www.boamp.fr/pages/avis/?q=idweb:"21-168197")  
  **Predicted** If a French public buyer publishes on BOAMP a call for a designer (maîtrise d'oeuvre or design contest) for a named building operation, expect a works call from the same buyer whose object holds the operation's distinctive words within 730 days. Window closes 2023-12-21.  
  **Happened** 2023-10-11, 659 days later: Mairie de Châteaufort (dept 78), Marché public de travaux de construction d'une école maternelle pour la commune de Chateaufort (78). [boamp:23-141896](https://www.boamp.fr/pages/avis/?q=idweb:"23-141896")
- **Saw** 2023-03-03: Var Aménagement Développement (dept 83), Marché public de maitrise d'oeuvre portant sur les travaux de rénovation du bâtiment m. cepet au pôle ecole méditerranéee (pem) de saint mandrier (23-28372). [source](https://www.boamp.fr/pages/avis/?q=idweb:"23-28372")  
  **Predicted** If a French public buyer publishes on BOAMP a call for a designer (maîtrise d'oeuvre or design contest) for a named building operation, expect a works call from the same buyer whose object holds the operation's distinctive words within 730 days. Window closes 2025-03-02.  
  **Happened** 2024-09-29, 576 days later: Var Aménagement Développement (dept 83), Rénovation bâtiment M CEPET PEM Saint Mandrier. [boamp:24-109679](https://www.boamp.fr/pages/avis/?q=idweb:"24-109679")

Signals with no tender (false alarms): 2018-01-05 ELOGIE SIEMP (dept 75) (18-600); 2021-03-04 Ville de Paris (dept 75) (21-29140); 2023-01-18 Ville d'Asnières-sur-Seine (dept 92) (23-8561).
Tenders with no signal (misses): [boamp:26-115112](https://www.boamp.fr/pages/avis/?q=idweb:"26-115112") 2026-11-28; [boamp:26-115092](https://www.boamp.fr/pages/avis/?q=idweb:"26-115092") 2026-11-28; [boamp:26-114620](https://www.boamp.fr/pages/avis/?q=idweb:"26-114620") 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2017-01-01 to 2026-11-28; plus lab/corpus_extra/w4bs-fr-boamp-works.jsonl (274114 tenders). Thresholds: lab/bench.py, top of file.
