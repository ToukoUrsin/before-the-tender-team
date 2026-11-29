# DEAD: France: liquidation of a contract holder, services and supplies contracts only

**Idea.** When the company holding a running public contract is put into liquidation, the buyer has lost its supplier and must tender the object again.
**Rule.** If BODACC announces the liquidation judiciaire of a winner of a French buyer's running services or supplies contract, expect a new competition notice from the same buyer for the same object within 365 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** BODACC (Bulletin officiel des annonces civiles et commerciales), family 'Procédures collectives', joined to winners of French TED award notices by SIREN (first 9 digits of the SIRET in the notice)

**Verdict: DEAD.** no better than the same organisations on a random day: lift 0.61, interval 0.38 to 0.99, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 396 in the file, 169 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 13%: 22 of 169 (95% interval 8.8% to 19%) |
| Baseline 1: same organisations, random days away from the signal's own window | 21% (organisation level; after the signal: 13%; n=169) |
| Baseline 2: matched organisations without the signal | 0.2% (808 control organisations) |
| Same organisations, same length of time just before the signal | 20% |
| Lift over random days | 0.61 (95% interval 0.38 to 0.99) |
| Lift over matched organisations | 25.00 (95% interval 3.07 to 203.38) |
| Lead time (signal to tender) | median 99.0 days; middle half 34.5 to 184.2; 77% at least 30 days ahead (n=22) |
| Real tenders in scope | 41473; caught 75 (0.2%); missed 41398 |
| Of those in Viran's dataset | 119 in scope, 0 caught |

## What to tune: how exposed the buyer is (number of winners on the contract)
Fewer false alarms: keep only the strictest source. Fewer misses: add the looser sources.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | ["sole winner"] | 144 | 13% (19) | 0.2% (65 of 41473) | 0.61 |
| balanced | ["sole winner", "2-3 winners"] | 169 | 13% (22) | 0.2% (75 of 41473) | 0.61 |
| wide | ["sole winner", "2-3 winners", "4+ winners"] | 193 | 13% (25) | 0.2% (85 of 41473) | 0.61 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 169 scoreable signals (need 30)
- FAIL **hit rate**: 13%, 95% interval 8.8% to 19% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.61 (95% interval 0.38 to 0.99) over a baseline of 21%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 25.00 (95% interval 3.07 to 203.38) over a baseline of 0.2%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 99.0 days (need 30)
- FAIL **holds after the cut date**: cut 2025-06-10: before 13% (15 of 119), after 14% (7 of 50)

## Leakage
- Signals with any linked tender: 46. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 2 (9.1%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-06-10: before 13% (15 of 119), after 14% (7 of 50). Does not hold.

## Organisations
- 329 organisations in the signals, 329 found as buyers in the corpus (127 exact name, 0 by name inside name, 0 by key words, 202 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-03-11: Département de l'Eure, Jugement de conversion en liquidation judiciaire of GUARDIAN PRIVATE SECURITY (SIREN 843648601), a holder of the running contract "Permanence d'astreinte et prestations de gardiennage sur les bâtiments du Département de l'Eure. RELANCE Lot 1 “Foyer de l'enfance: Gardiennage”" (TED award 669982-2024  (A202500494471). [source](https://www.bodacc.fr/pages/annonces-commerciales-detail/?q.id=id:A202500494471)  
  **Predicted** If BODACC announces the liquidation judiciaire of a winner of a French buyer's running services or supplies contract, expect a new competition notice from the same buyer for the same object within 365 days. Window closes 2026-03-11.  
  **Happened** 2025-04-11, 31 days later: Département de l'Eure, Permanence d'astreinte, gardiennage et télégardiennage sur l'ensemble des bâtiments du Département de l'Eure - RELANCE Lot 1 “Foyer de l'enfance: Gardiennage”. [ted:235590-2025](https://ted.europa.eu/en/notice/-/detail/235590-2025)
- **Saw** 2025-05-04: CMAR Occitanie, Jugement de conversion en liquidation judiciaire of LA MAISON DE L'INITIATIVE (SIREN 398386102), a holder of the running contract "Bien gérer votre stress - CMA TARN | Bien gérer votre stress - CMA TARN ET GARONNE | L'indispensable pour devenir formation de manière occasionnelle - CMA TARN " (TED aw (A202500864319). [source](https://www.bodacc.fr/pages/annonces-commerciales-detail/?q.id=id:A202500864319)  
  **Predicted** If BODACC announces the liquidation judiciaire of a winner of a French buyer's running services or supplies contract, expect a new competition notice from the same buyer for the same object within 365 days. Window closes 2026-05-04.  
  **Happened** 2025-12-04, 214 days later: CMAR Occitanie, PRESTATIONS DE FORMATION POUR LES CHAMBRE DE MÉTIERS ET DE L'ARTISANAT DU GARD, DE L'HERAULT ET DU TARN-ET-GARONNE. [ted:806850-2025](https://ted.europa.eu/en/notice/-/detail/806850-2025)
- **Saw** 2025-05-16: DEPARTEMENT DE SAONE ET LOIRE, Jugement d'ouverture de liquidation judiciaire of SAS DEMETER (SIREN 890841497), a holder of the running contract "Ouvrages d'art - Inspections détaillées - Campagne 2025-2026" (TED award 191769-2025 of 2025-03-25; sole winner; runs to 2026-12-31: lot period in the award notice) (A202500942449). [source](https://www.bodacc.fr/pages/annonces-commerciales-detail/?q.id=id:A202500942449)  
  **Predicted** If BODACC announces the liquidation judiciaire of a winner of a French buyer's running services or supplies contract, expect a new competition notice from the same buyer for the same object within 365 days. Window closes 2026-05-16.  
  **Happened** 2025-05-26, 10 days later: DEPARTEMENT DE SAONE ET LOIRE, Ouvrages d'art - Inspections détaillées - Campagne 2025-2026. [ted:336769-2025](https://ted.europa.eu/en/notice/-/detail/336769-2025)
- **Saw** 2025-06-02: OPCO AKTO, Jugement prononçant la résolution du plan de redressement et la liquidation judiciaire of AXIO-LUTION (SIREN 879194710), a holder of the running contract "Sud-Ouest - Conception et animation de formation" (TED award 264265-2024 of 2024-05-03; 2-3 winners; runs to 2026-05-03: award + 24 months (nothi (A202501054363). [source](https://www.bodacc.fr/pages/annonces-commerciales-detail/?q.id=id:A202501054363)  
  **Predicted** If BODACC announces the liquidation judiciaire of a winner of a French buyer's running services or supplies contract, expect a new competition notice from the same buyer for the same object within 365 days. Window closes 2026-06-02.  
  **Happened** 2025-09-08, 98 days later: OPCO AKTO, Actions de Formation hygiène alimentaire pour les salariés du secteur de l'Hébergement et des Restaurations rattachés à AKTO. [ted:584052-2025](https://ted.europa.eu/en/notice/-/detail/584052-2025)
- **Saw** 2025-10-07: GUSTAVE ROUSSY, Jugement de conversion en liquidation judiciaire of TEO LLS (SIREN 523206704), a holder of the running contract "Lot 2 Prestation de transport d'échantillons" (TED award 134422-2025 of 2025-02-28; sole winner; runs to 2029-02-28: lot period in the award notice) (A202501925702). [source](https://www.bodacc.fr/pages/annonces-commerciales-detail/?q.id=id:A202501925702)  
  **Predicted** If BODACC announces the liquidation judiciaire of a winner of a French buyer's running services or supplies contract, expect a new competition notice from the same buyer for the same object within 365 days. Window closes 2026-10-07.  
  **Happened** 2026-04-07, 182 days later: GUSTAVE ROUSSY, Prestations de transport par Voitures de Transport avec Chauffeur (VTC) pour le personnel de Gustave Roussy. [ted:236169-2026](https://ted.europa.eu/en/notice/-/detail/236169-2026)

Signals with no tender (false alarms): 2023-11-07 commune de boulogne billancourt (A202302142893); 2024-12-27 Mairie de Boulogne-Billancourt (A202402504657); 2025-05-20 La Maison pour Tous (A202500965184).
Tenders with no signal (misses): [ted:824727-2026](https://ted.europa.eu/en/notice/-/detail/824727-2026) 2026-11-27; [ted:824982-2026](https://ted.europa.eu/en/notice/-/detail/824982-2026) 2026-11-27; [ted:825146-2026](https://ted.europa.eu/en/notice/-/detail/825146-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-06-01 to 2026-11-27; plus lab/corpus_extra/w4frt-fr-boamp-national.jsonl (155359 tenders). Thresholds: lab/bench.py, top of file.
