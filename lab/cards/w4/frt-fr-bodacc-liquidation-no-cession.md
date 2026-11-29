# DEAD: France: liquidation of a contract holder with no plan de cession announced for the firm

**Idea.** When the company holding a running public contract is put into liquidation, the buyer has lost its supplier and must tender the object again.
**Rule.** If BODACC announces the liquidation judiciaire of a winner of a French buyer's running contract and BODACC carries no plan de cession for that firm, expect a new competition notice from the same buyer for the same object within 365 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** BODACC (Bulletin officiel des annonces civiles et commerciales), family 'Procédures collectives', joined to winners of French TED award notices by SIREN (first 9 digits of the SIRET in the notice)

**Verdict: DEAD.** no better than the same organisations on a random day: lift 0.66, interval 0.41 to 1.06, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 463 in the file, 178 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 13%: 23 of 178 (95% interval 8.8% to 19%) |
| Baseline 1: same organisations, random days away from the signal's own window | 20% (organisation level; after the signal: 13%; n=178) |
| Baseline 2: matched organisations without the signal | 0.4% (888 control organisations) |
| Same organisations, same length of time just before the signal | 15% |
| Lift over random days | 0.66 (95% interval 0.41 to 1.06) |
| Lift over matched organisations | 18.08 (95% interval 3.13 to 104.42) |
| Lead time (signal to tender) | median 63.0 days; middle half 28.5 to 175.5; 70% at least 30 days ahead (n=23) |
| Real tenders in scope | 46774; caught 96 (0.2%); missed 46678 |
| Of those in Viran's dataset | 112 in scope, 0 caught |

## What to tune: how exposed the buyer is (number of winners on the contract)
Fewer false alarms: keep only the strictest source. Fewer misses: add the looser sources.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | ["sole winner"] | 149 | 13% (20) | 0.1% (69 of 46774) | 0.73 |
| balanced | ["sole winner", "2-3 winners"] | 178 | 13% (23) | 0.2% (96 of 46774) | 0.66 |
| wide | ["sole winner", "2-3 winners", "4+ winners"] | 200 | 12% (25) | 0.2% (102 of 46774) | 0.63 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 178 scoreable signals (need 30)
- FAIL **hit rate**: 13%, 95% interval 8.8% to 19% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.66 (95% interval 0.41 to 1.06) over a baseline of 20%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 18.08 (95% interval 3.13 to 104.42) over a baseline of 0.4%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 63.0 days (need 30)
- FAIL **holds after the cut date**: cut 2025-06-20: before 13% (16 of 124), after 13% (7 of 54)

## Leakage
- Signals with any linked tender: 51. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 2 (8.7%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-06-20: before 13% (16 of 124), after 13% (7 of 54). Does not hold.

## Organisations
- 373 organisations in the signals, 373 found as buyers in the corpus (128 exact name, 0 by name inside name, 0 by key words, 245 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-03-21: Ville de Puteaux, Jugement de conversion en liquidation judiciaire of BATI OUEST (SIREN 785428822), a holder of the running contract "Travaux de gros entretien et de maçonnerie pour l'entretien des bâtiments" (TED award 249084-2024 of 2024-04-26; sole winner; runs to 2026-04-02: award + 24 months (nothing given)) (A202500573647). [source](https://www.bodacc.fr/pages/annonces-commerciales-detail/?q.id=id:A202500573647)  
  **Predicted** If BODACC announces the liquidation judiciaire of a winner of a French buyer's running contract and BODACC carries no plan de cession for that firm, expect a new competition notice from the same buyer for the same object within 365 days. Window closes 2026-03-21.  
  **Happened** 2025-04-18, 28 days later: Ville de Puteaux, Travaux de gros oeuvre et de maçonnerie pour l'entretien des bâtiments. [ted:255172-2025](https://ted.europa.eu/en/notice/-/detail/255172-2025)
- **Saw** 2025-04-04: ACTIS (38), Jugement d'ouverture de liquidation judiciaire of EMS (SIREN 477726889), a holder of the running contract "Vitrerie - Territoire Paul Cocat" (TED award 795228-2024 of 2024-12-27; sole winner; runs to 2028-12-27: lot period in the award notice) (A202500673450). [source](https://www.bodacc.fr/pages/annonces-commerciales-detail/?q.id=id:A202500673450)  
  **Predicted** If BODACC announces the liquidation judiciaire of a winner of a French buyer's running contract and BODACC carries no plan de cession for that firm, expect a new competition notice from the same buyer for the same object within 365 days. Window closes 2026-04-04.  
  **Happened** 2025-09-17, 166 days later: ACTIS (38), Marché de travaux d’entretien courant sur le patrimoine d’Actis (relance 3 lots). [ted:607691-2025](https://ted.europa.eu/en/notice/-/detail/607691-2025)
- **Saw** 2025-05-04: CMAR Occitanie, Jugement de conversion en liquidation judiciaire of LA MAISON DE L'INITIATIVE (SIREN 398386102), a holder of the running contract "Bien gérer votre stress - CMA TARN | Bien gérer votre stress - CMA TARN ET GARONNE | L'indispensable pour devenir formation de manière occasionnelle - CMA TARN " (TED aw (A202500864319). [source](https://www.bodacc.fr/pages/annonces-commerciales-detail/?q.id=id:A202500864319)  
  **Predicted** If BODACC announces the liquidation judiciaire of a winner of a French buyer's running contract and BODACC carries no plan de cession for that firm, expect a new competition notice from the same buyer for the same object within 365 days. Window closes 2026-05-04.  
  **Happened** 2025-12-04, 214 days later: CMAR Occitanie, PRESTATIONS DE FORMATION POUR LES CHAMBRE DE MÉTIERS ET DE L'ARTISANAT DU GARD, DE L'HERAULT ET DU TARN-ET-GARONNE. [ted:806850-2025](https://ted.europa.eu/en/notice/-/detail/806850-2025)
- **Saw** 2025-05-16: DEPARTEMENT DE SAONE ET LOIRE, Jugement d'ouverture de liquidation judiciaire of SAS DEMETER (SIREN 890841497), a holder of the running contract "Ouvrages d'art - Inspections détaillées - Campagne 2025-2026" (TED award 191769-2025 of 2025-03-25; sole winner; runs to 2026-12-31: lot period in the award notice) (A202500942449). [source](https://www.bodacc.fr/pages/annonces-commerciales-detail/?q.id=id:A202500942449)  
  **Predicted** If BODACC announces the liquidation judiciaire of a winner of a French buyer's running contract and BODACC carries no plan de cession for that firm, expect a new competition notice from the same buyer for the same object within 365 days. Window closes 2026-05-16.  
  **Happened** 2025-05-26, 10 days later: DEPARTEMENT DE SAONE ET LOIRE, Ouvrages d'art - Inspections détaillées - Campagne 2025-2026. [ted:336769-2025](https://ted.europa.eu/en/notice/-/detail/336769-2025)
- **Saw** 2025-06-05: Musée du quai Branly - Jacques Chirac, Jugement d'ouverture de liquidation judiciaire of ASTROLABE - CONSEIL (SIREN 451866750), a holder of the running contract "Opérations périodiques de suivi de l'état matériel des collections. | Opérations de conservation préventive ou curative et de conditionnement des collections." (TED award 287202 (A202501074596). [source](https://www.bodacc.fr/pages/annonces-commerciales-detail/?q.id=id:A202501074596)  
  **Predicted** If BODACC announces the liquidation judiciaire of a winner of a French buyer's running contract and BODACC carries no plan de cession for that firm, expect a new competition notice from the same buyer for the same object within 365 days. Window closes 2026-06-05.  
  **Happened** 2025-08-07, 63 days later: Musée du quai Branly-Jacques Chirac, ACCORD-CADRE ALLOTI RELATIF À LA CONSERVATION-RESTAURATION DES OBJETS COMPOSITES, DES SCULPTURES ET DES PEINTURES POUR LE MUSÉE DU QUAI BRANLY - JACQUES CHIRAC. [ted:519142-2025](https://ted.europa.eu/en/notice/-/detail/519142-2025)

Signals with no tender (false alarms): 2023-11-19 CIVR (A202302232485); 2025-01-16 Commune de Noisy-le-Grand (A202500114103); 2025-06-10 Région Bourgogne Franche Comté (A202501105401).
Tenders with no signal (misses): [ted:824727-2026](https://ted.europa.eu/en/notice/-/detail/824727-2026) 2026-11-27; [ted:824982-2026](https://ted.europa.eu/en/notice/-/detail/824982-2026) 2026-11-27; [ted:825146-2026](https://ted.europa.eu/en/notice/-/detail/825146-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-06-01 to 2026-11-27; plus lab/corpus_extra/w4frt-fr-boamp-national.jsonl (155359 tenders). Thresholds: lab/bench.py, top of file.
