# DEAD: France: BOAMP notice for an owner's assistant (AMO), procurement assistance or master plan, then the works call it prepares

**Idea.** A buyer hires an owner's assistant or a procurement adviser for a named project; the works call follows.
**Rule.** If a French buyer publishes on BOAMP a call or award notice for an AMO, procurement-assistance or master-plan contract naming a project, expect a works call from the same buyer whose title holds the project's distinctive words within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** BOAMP, Bulletin officiel des annonces des marchés publics (open API boamp-datadila.opendatasoft.com, Licence Ouverte 2.0)

**Verdict: DEAD.** almost never followed by a tender: 3.8% of 20803, interval tops out at 4.1%

| | |
|---|---|
| Signals | 26492 in the file, 20803 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 3.8%: 799 of 20803 (95% interval 3.6% to 4.1%) |
| Baseline 1: same organisations, random days away from the signal's own window | 1.5% (organisation level; after the signal: 3.8%; n=18800) |
| Baseline 2: matched organisations without the signal | 0.1% (770 control organisations) |
| Same organisations, same length of time just before the signal | 0.6% |
| Lift over random days | 2.60 (95% interval 2.27 to 2.98) |
| Lift over matched organisations | 43.22 (95% interval 27.27 to 68.49) |
| Lead time (signal to tender) | median 314.0 days; middle half 152.5 to 483.5; 94% at least 30 days ahead (n=799) |
| Real tenders in scope | 181539; caught 1165 (0.6%); missed 180374 |
| Of those in Viran's dataset | 74 in scope, 5 caught |

## What to tune: how specific the project name must be: 3 distinctive words (0.9), 2 or more (0.6), 1 or more (0.3); all of them must be in the tender title
Fewer false alarms: raise the confidence threshold: keep only the signals the source or the extraction is sure about. Fewer misses: lower the confidence threshold.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 0.9 | 17457 | 3.4% (594) | 0.5% (832 of 181539) | 2.90 |
| balanced | 0.6 | 20803 | 3.8% (799) | 0.6% (1165 of 181539) | 2.60 |
| wide | 0.3 | 21961 | 4.5% (980) | 0.8% (1487 of 181539) | 2.39 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 20803 scoreable signals (need 30)
- FAIL **hit rate**: 3.8%, 95% interval 3.6% to 4.1% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.60 (95% interval 2.27 to 2.98) over a baseline of 1.5%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 43.22 (95% interval 27.27 to 68.49) over a baseline of 0.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 314.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-01-01: before 3.9% (616 of 15772), after 3.6% (183 of 5031)

## Leakage
- Signals with any linked tender: 1103. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 21 (2.6%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 20.

## Out of time
- cut 2023-01-01: before 3.9% (616 of 15772), after 3.6% (183 of 5031). Holds.

## Organisations
- 9107 organisations in the signals, 9097 found as buyers in the corpus (9036 exact name, 50 by name inside name, 11 by key words, 0 by national id); 10 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2017-07-19: Département du Loiret (dept 45), Mission d'assistance pour la passation d'un marché global de performance relatif à la construction de 2 collèges sur le Pithiverais (17-103444). [source](https://www.boamp.fr/pages/avis/?q=idweb:17-103444)  
  **Predicted** If a French buyer publishes on BOAMP a call or award notice for an AMO, procurement-assistance or master-plan contract naming a project, expect a works call from the same buyer whose title holds the project's distinctive words within 730 days. Window closes 2019-07-19.  
  **Happened** 2018-11-14, 483 days later: Département du Loiret (dept 45), Construction De Deux Colleges Sur Le PithiveraisMarché global de performance. [boamp:18-158163](https://www.boamp.fr/pages/avis/?q=idweb:18-158163)
- **Saw** 2020-05-15: COMMUNE DE MAUGES SUR LOIRE (dept 49), Mission de programmation et d'assistance à maîtrise d'ouvrage en vue de la réhabilitation d'une piscine d'été sur la commune déléguée de Saint Florent le Vieil (20-64471). [source](https://www.boamp.fr/pages/avis/?q=idweb:20-64471)  
  **Predicted** If a French buyer publishes on BOAMP a call or award notice for an AMO, procurement-assistance or master-plan contract naming a project, expect a works call from the same buyer whose title holds the project's distinctive words within 730 days. Window closes 2022-05-15.  
  **Happened** 2020-07-08, 54 days later: COMMUNE DE MAUGES SUR LOIRE (dept 49), Travaux de rénovation énergétique des salles de la Bergerie et Coubertin, commune déléguée de Saint Florent-le-Vieil (49410). [boamp:20-87940](https://www.boamp.fr/pages/avis/?q=idweb:20-87940)
- **Saw** 2021-03-31: brest metropole amenagement (dept 29), assistance à maîtrise d'ouvrage en aquariologie dans le cadre de la réalisation de l'extension et de la restructuration d'océanopolis, centre de culture scientifique, technique et indus (21-43399). [source](https://www.boamp.fr/pages/avis/?q=idweb:21-43399)  
  **Predicted** If a French buyer publishes on BOAMP a call or award notice for an AMO, procurement-assistance or master-plan contract naming a project, expect a works call from the same buyer whose title holds the project's distinctive words within 730 days. Window closes 2023-03-31.  
  **Happened** 2022-12-16, 625 days later: brest metropole amenagement, travaux de réhabilitation du centre culturel, scientifique, technique et industriel Océanopolis à Brest. [ted:702701-2022](https://ted.europa.eu/en/notice/-/detail/702701-2022)
- **Saw** 2021-10-22: SMEPE - Syndicat Mixte Entre Pic et Et (dept 30), Mission d'assistance à maîtrise d'ouvrage pour le renouvellement du contrat de délégation de service public d'exploitation de l'unité de valorisation énergétique de Lunel-Viel (21-140503). [source](https://www.boamp.fr/pages/avis/?q=idweb:21-140503)  
  **Predicted** If a French buyer publishes on BOAMP a call or award notice for an AMO, procurement-assistance or master-plan contract naming a project, expect a works call from the same buyer whose title holds the project's distinctive words within 730 days. Window closes 2023-10-22.  
  **Happened** 2022-03-23, 152 days later: smepe - syndicat Mixte Entre Pic et Et, consultation relative à une concession de service public pour l'exploitation de l'unité de Valorisation Energétique des déchets de Lunel-Viel. [ted:153393-2022](https://ted.europa.eu/en/notice/-/detail/153393-2022)
- **Saw** 2022-12-15: SA CO GI VA (dept 13), Mission d'Assistance à Maitrise d'Ouvrage pour la réhabilitation en Conception-Réalisation des Résidences MARGUERIDE & ESPARELLE de 254 logements collectifs à Aix-en-Provence (22-165816). [source](https://www.boamp.fr/pages/avis/?q=idweb:22-165816)  
  **Predicted** If a French buyer publishes on BOAMP a call or award notice for an AMO, procurement-assistance or master-plan contract naming a project, expect a works call from the same buyer whose title holds the project's distinctive words within 730 days. Window closes 2024-12-14.  
  **Happened** 2023-10-25, 314 days later: SA CO GI VA (dept 13), Travaux de réhabilitation en conception-réalisation des résidences 'Margueride' et 'Esparelle' situées sur la commune d'Aix-en-Provence. [boamp:23-149037](https://www.boamp.fr/pages/avis/?q=idweb:23-149037)

Signals with no tender (false alarms): 2017-01-02 Ville de Clermont-Ferrand (dept 63) (17-119); 2019-09-10 Ville de Calais (dept 62) (19-137296); 2022-04-27 Le Mans Métropole - Communauté Urbaine (dept 72) (22-58589).
Tenders with no signal (misses): [boamp:26-114971](https://www.boamp.fr/pages/avis/?q=idweb:26-114971) 2026-11-28; [boamp:26-114988](https://www.boamp.fr/pages/avis/?q=idweb:26-114988) 2026-11-28; [boamp:26-115092](https://www.boamp.fr/pages/avis/?q=idweb:26-115092) 2026-11-28.

Corpus: 4,720,359 notices (2,120,847 calls), 2017-01-01 to 2026-11-28; plus lab/corpus_extra/w4-precursors-fr-boamp-calls.jsonl (916463 tenders). Thresholds: lab/bench.py, top of file.
