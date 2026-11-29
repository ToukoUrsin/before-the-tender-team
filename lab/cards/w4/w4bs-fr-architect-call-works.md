# PROVEN: France: architect call for a named building, then the works call (BOAMP)

**Idea.** When a French buyer looks for the architect of a named building, the works call for that building follows one to three years later.
**Rule.** If a French public buyer publishes on BOAMP a call for a designer (maîtrise d'oeuvre or design contest) for a named building operation, expect a works call from the same buyer whose object holds the operation's distinctive words within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** BOAMP, Bulletin officiel des annonces des marchés publics (open API boamp-datadila.opendatasoft.com, Licence Ouverte 2.0)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 14800 in the file, 14370 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 26%: 3776 of 14370 (95% interval 26% to 27%) |
| Baseline 1: same organisations, random days away from the signal's own window | 4.5% (organisation level; after the signal: 26%; n=13944) |
| Baseline 2: matched organisations without the signal | 0.2% (736 control organisations) |
| Same organisations, same length of time just before the signal | 0.1% |
| Lift over random days | 5.80 (95% interval 5.35 to 6.29) |
| Lift over matched organisations | 163.48 (95% interval 108.67 to 245.95) |
| Lead time (signal to tender) | median 435.0 days; middle half 294.0 to 568.0; 99% at least 30 days ahead (n=3776) |
| Real tenders in scope | 163011; caught 5730 (3.5%); missed 157281 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the works call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 14513 | 9.9% (1437) | 1.1% (1861 of 163011) | 2.24 |
| balanced | 730 | 14370 | 26% (3776) | 3.5% (5730 of 163011) | 5.80 |
| wide | 1095 | 12165 | 35% (4273) | 5.0% (8140 of 163011) | 7.10 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 14370 scoreable signals (need 30)
- PASS **hit rate**: 26%, 95% interval 26% to 27% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 5.80 (95% interval 5.35 to 6.29) over a baseline of 4.5%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 163.48 (95% interval 108.67 to 245.95) over a baseline of 0.2%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 435.0 days (need 30)
- PASS **holds after the cut date**: cut 2022-12-24: before 29% (2881 of 10065), after 21% (895 of 4305)

## Leakage
- Signals with any linked tender: 5271. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 12 (0.3%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 4.

## Out of time
- cut 2022-12-24: before 29% (2881 of 10065), after 21% (895 of 4305). Holds.

## Organisations
- 6840 organisations in the signals, 6574 found as buyers in the corpus (5843 exact name, 636 by name inside name, 95 by key words, 0 by national id); 266 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2018-05-11: Commune de Bédoin (dept 84), MAITRISE D'OEUVRE LA ROMANITE A BEDOINRéhabilitation / transformation de l'ancienne caserne des pompiers en un espace d'attractivité touristique et culturelle + Mise en valeur de la Vi (18-64296). [source](https://www.boamp.fr/pages/avis/?q=idweb:"18-64296")  
  **Predicted** If a French public buyer publishes on BOAMP a call for a designer (maîtrise d'oeuvre or design contest) for a named building operation, expect a works call from the same buyer whose object holds the operation's distinctive words within 730 days. Window closes 2020-05-10.  
  **Happened** 2019-07-20, 435 days later: Commune de Bédoin (dept 84), La Romanité à Bédoin : Réhabilitation et transformation de l'ancienne caserne des pompiers en un espace d'attractivité touristique et culturelle et Mise en valeur de la Villa des Bruns.. [boamp:19-113498](https://www.boamp.fr/pages/avis/?q=idweb:"19-113498")
- **Saw** 2018-06-18: Mairie de Pélissanne (dept 13), Mission de maîtrise d'oeuvre pour l'aménagement de la nouvelle école de musique dans un bâtiment à réhabiliter (18-83559). [source](https://www.boamp.fr/pages/avis/?q=idweb:"18-83559")  
  **Predicted** If a French public buyer publishes on BOAMP a call for a designer (maîtrise d'oeuvre or design contest) for a named building operation, expect a works call from the same buyer whose object holds the operation's distinctive words within 730 days. Window closes 2020-06-17.  
  **Happened** 2019-04-08, 294 days later: Mairie de Pélissanne (dept 13), Travaux de démolitions préalables pour l'aménagement de la nouvelle école de musique dans un bâtiment à réhabiliter. [boamp:19-55928](https://www.boamp.fr/pages/avis/?q=idweb:"19-55928")
- **Saw** 2018-12-14: DINAN AGGLOMERATION (dept 22), Marché de maîtrise d'oeuvre pour la réalisation d'une maison de l'enfance à Lanvallay. (18-175103). [source](https://www.boamp.fr/pages/avis/?q=idweb:"18-175103")  
  **Predicted** If a French public buyer publishes on BOAMP a call for a designer (maîtrise d'oeuvre or design contest) for a named building operation, expect a works call from the same buyer whose object holds the operation's distinctive words within 730 days. Window closes 2020-12-13.  
  **Happened** 2020-10-02, 658 days later: DINAN AGGLOMERATION (dept 22), Travaux de réalisation d'une maison de l'enfance à Lanvallay. [boamp:20-120408](https://www.boamp.fr/pages/avis/?q=idweb:"20-120408")
- **Saw** 2019-10-15: VetAgro Sup (dept 63), MISSION DE MAITRISE D'OEUVRE TRAVAUX DE RENOVATION DE L'AMPHITHEATRE DEBATISSE CAMPUS AGRONOMIQUE DE VETAGRO SUP (63) (19-156020). [source](https://www.boamp.fr/pages/avis/?q=idweb:"19-156020")  
  **Predicted** If a French public buyer publishes on BOAMP a call for a designer (maîtrise d'oeuvre or design contest) for a named building operation, expect a works call from the same buyer whose object holds the operation's distinctive words within 730 days. Window closes 2021-10-14.  
  **Happened** 2020-04-17, 185 days later: VetAgro Sup (dept 63), Travaux de rénovation de l'amphithéâtre debâtisse -campus agronomique de Lempdes (63). [boamp:20-53842](https://www.boamp.fr/pages/avis/?q=idweb:"20-53842")
- **Saw** 2023-05-25: Conseil Général du Var (dept 83), Maîtrise D'Oeuvre Pour Les Travaux D'Amélioration Fonctionnelle Et D'Accessibilité - Travaux De Réhabilitation Du Collège Pierre De Coubertin Au Luc En Provence (23-71243). [source](https://www.boamp.fr/pages/avis/?q=idweb:"23-71243")  
  **Predicted** If a French public buyer publishes on BOAMP a call for a designer (maîtrise d'oeuvre or design contest) for a named building operation, expect a works call from the same buyer whose object holds the operation's distinctive words within 730 days. Window closes 2025-05-24.  
  **Happened** 2024-12-13, 568 days later: Conseil Général du Var (dept 83), Travaux D'Améliorations Fonctionnelles Et  D'Accessibilité  Collège Pierre De Coubertin Au Luc En Provence - Lot 07 - Etancheite - Travaux d'urgence relatifs à l'isolation et l'éta. [boamp:24-140206](https://www.boamp.fr/pages/avis/?q=idweb:"24-140206")

Signals with no tender (false alarms): 2018-01-04 DEPARTEMENT DE L ISERE (dept 38) (18-3); 2020-08-24 INRA (dept 35) (20-104913); 2022-12-01 mairie de loon plage (dept 59) (22-159155).
Tenders with no signal (misses): [boamp:26-114930](https://www.boamp.fr/pages/avis/?q=idweb:"26-114930") 2026-11-28; [boamp:26-115112](https://www.boamp.fr/pages/avis/?q=idweb:"26-115112") 2026-11-28; [boamp:26-115066](https://www.boamp.fr/pages/avis/?q=idweb:"26-115066") 2026-11-28.

Corpus: 4,720,359 notices (2,120,847 calls), 2017-01-01 to 2026-11-28; plus lab/corpus_extra/w4bs-fr-boamp-works.jsonl (274114 tenders). Thresholds: lab/bench.py, top of file.
