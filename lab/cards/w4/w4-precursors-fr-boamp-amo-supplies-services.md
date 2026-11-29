# DEAD: France: BOAMP notice for an owner's assistant (AMO), procurement assistance or master plan, then the supply or service call it prepares

**Idea.** A buyer hires an owner's assistant or a procurement adviser for a named purchase (software, vehicles, equipment, insurance, catering); the supply or service call follows.
**Rule.** If a French buyer publishes on BOAMP a call or award notice for an AMO, procurement-assistance or master-plan contract naming a project, expect a supply or non-advisory service call from the same buyer whose title holds the project's distinctive words within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** BOAMP, Bulletin officiel des annonces des marchés publics (open API boamp-datadila.opendatasoft.com, Licence Ouverte 2.0)

**Verdict: DEAD.** almost never followed by a tender: 2.9% of 20784, interval tops out at 3.1%

| | |
|---|---|
| Signals | 26378 in the file, 20784 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 2.9%: 595 of 20784 (95% interval 2.6% to 3.1%) |
| Baseline 1: same organisations, random days away from the signal's own window | 0.9% (organisation level; after the signal: 2.8%; n=18808) |
| Baseline 2: matched organisations without the signal | 0.1% (959 control organisations) |
| Same organisations, same length of time just before the signal | 0.2% |
| Lift over random days | 3.09 (95% interval 2.61 to 3.67) |
| Lift over matched organisations | 31.84 (95% interval 20.11 to 50.44) |
| Lead time (signal to tender) | median 272.0 days; middle half 142.0 to 434.0; 95% at least 30 days ahead (n=595) |
| Real tenders in scope | 306224; caught 622 (0.2%); missed 305602 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how specific the project name must be: 3 distinctive words (0.9), 2 or more (0.6), 1 or more (0.3); all of them must be in the tender title
Fewer false alarms: raise the confidence threshold: keep only the signals the source or the extraction is sure about. Fewer misses: lower the confidence threshold.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 0.9 | 17463 | 2.3% (406) | 0.1% (431 of 306224) | 4.30 |
| balanced | 0.6 | 20784 | 2.9% (595) | 0.2% (622 of 306224) | 3.09 |
| wide | 0.3 | 21885 | 3.6% (783) | 0.3% (881 of 306224) | 2.79 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 20784 scoreable signals (need 30)
- FAIL **hit rate**: 2.9%, 95% interval 2.6% to 3.1% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 3.09 (95% interval 2.61 to 3.67) over a baseline of 0.9%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 31.84 (95% interval 20.11 to 50.44) over a baseline of 0.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 272.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-01-01: before 3.0% (471 of 15773), after 2.5% (124 of 5011)

## Leakage
- Signals with any linked tender: 870. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 12 (2.0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 20.

## Out of time
- cut 2023-01-01: before 3.0% (471 of 15773), after 2.5% (124 of 5011). Holds.

## Organisations
- 9098 organisations in the signals, 9088 found as buyers in the corpus (9027 exact name, 50 by name inside name, 11 by key words, 0 by national id); 10 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2017-10-04: ACFCI (dept 75), AMO frais de santé (17-139443). [source](https://www.boamp.fr/pages/avis/?q=idweb:17-139443)  
  **Predicted** If a French buyer publishes on BOAMP a call or award notice for an AMO, procurement-assistance or master-plan contract naming a project, expect a supply or non-advisory service call from the same buyer whose title holds the project's distinctive words within 730 days. Window closes 2019-10-04.  
  **Happened** 2018-02-23, 142 days later: ACFCI (dept 75), Marché National Frais de Santé. [boamp:18-25341](https://www.boamp.fr/pages/avis/?q=idweb:18-25341)
- **Saw** 2019-05-17: CH INTERCOMMUNAL EMILE DURKHEIM (dept 88), Assistance à maîtrise d'ouvrage pour l'organisation du déménagement de l'hôpital Emile Durkheim d'Epinal vers le nouvel hôpital (19-77791). [source](https://www.boamp.fr/pages/avis/?q=idweb:19-77791)  
  **Predicted** If a French buyer publishes on BOAMP a call or award notice for an AMO, procurement-assistance or master-plan contract naming a project, expect a supply or non-advisory service call from the same buyer whose title holds the project's distinctive words within 730 days. Window closes 2021-05-16.  
  **Happened** 2020-07-23, 433 days later: CH INTERCOMMUNAL EMILE DURKHEIM (dept 88), déménagement des activités du centre hospitalier emile durkheim d'epinal vers le nouvel hôpital d'epinal. [boamp:20-93542](https://www.boamp.fr/pages/avis/?q=idweb:20-93542)
- **Saw** 2022-01-13: C.C. des Pays du Sel et du Vermois (dept 54), Mission d'assistance à maîtrise d'ouvrage pour le renouvellement du contrat de délégation de service public relatif à l'exploitation du centre aquatique l'Atrium. (22-6848). [source](https://www.boamp.fr/pages/avis/?q=idweb:22-6848)  
  **Predicted** If a French buyer publishes on BOAMP a call or award notice for an AMO, procurement-assistance or master-plan contract naming a project, expect a supply or non-advisory service call from the same buyer whose title holds the project's distinctive words within 730 days. Window closes 2024-01-13.  
  **Happened** 2022-03-18, 64 days later: C.C. des Pays du Sel et du Vermois (dept 54), Concession de service public pour l'exploitation du centre aquatique et de remise en forme l'atrium. [boamp:22-37894](https://www.boamp.fr/pages/avis/?q=idweb:22-37894)
- **Saw** 2022-05-20: GRAND ANNECY (dept 74), Mission d'assistance à maîtrise d'ouvrage - Campagne de sensibilisation engageante au tri des déchets sur le territoire du Grand Annecy (22-72390). [source](https://www.boamp.fr/pages/avis/?q=idweb:22-72390)  
  **Predicted** If a French buyer publishes on BOAMP a call or award notice for an AMO, procurement-assistance or master-plan contract naming a project, expect a supply or non-advisory service call from the same buyer whose title holds the project's distinctive words within 730 days. Window closes 2024-05-19.  
  **Happened** 2024-01-09, 599 days later: GRAND ANNECY (dept 74), Campagnes de sensibilisation engageante au tri des déchets sur le territoire du Grand Annecy. [boamp:24-3447](https://www.boamp.fr/pages/avis/?q=idweb:24-3447)
- **Saw** 2023-07-06: sydetom-66 (dept 66), Amo Concession Uve De Calce (23-95053). [source](https://www.boamp.fr/pages/avis/?q=idweb:23-95053)  
  **Predicted** If a French buyer publishes on BOAMP a call or award notice for an AMO, procurement-assistance or master-plan contract naming a project, expect a supply or non-advisory service call from the same buyer whose title holds the project's distinctive words within 730 days. Window closes 2025-07-05.  
  **Happened** 2024-04-03, 272 days later: SYDETOM 66 (dept 66), CONCESSION DE SERVICE PUBLIC POUR L'EXPLOITATION DU SITE DE TRAITEMENT ET DE VALORISATION ENERGETIQUE DES DECHETS SITUE A CALCE, ET POUR LA CONCEPTION, LA CONSTRUCTION ET LE FINANCEMENT D‘OUVRAGES NEC. [boamp:24-38194](https://www.boamp.fr/pages/avis/?q=idweb:24-38194)

Signals with no tender (false alarms): 2017-01-02 Ville de Clermont-Ferrand (dept 63) (17-119); 2019-09-20 Synd.des transports de l'Agglo. (dept 64) (19-143688); 2022-04-27 METROPOLE D AIX MARSEILLE PROVENCE (dept 13) (22-58608).
Tenders with no signal (misses): [boamp:26-114918](https://www.boamp.fr/pages/avis/?q=idweb:26-114918) 2026-11-28; [boamp:26-114920](https://www.boamp.fr/pages/avis/?q=idweb:26-114920) 2026-11-28; [boamp:26-114921](https://www.boamp.fr/pages/avis/?q=idweb:26-114921) 2026-11-28.

Corpus: 4,720,359 notices (2,120,847 calls), 2017-01-01 to 2026-11-28; plus lab/corpus_extra/w4-precursors-fr-boamp-calls.jsonl (916463 tenders). Thresholds: lab/bench.py, top of file.
