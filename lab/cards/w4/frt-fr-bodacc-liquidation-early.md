# DEAD: France: liquidation of a contract holder early in the contract (first half, more than 12 months left)

**Idea.** When the company holding a running public contract is put into liquidation, the buyer has lost its supplier and must tender the object again.
**Rule.** If BODACC announces the liquidation judiciaire of a winner of a French buyer's running contract in the first half of the contract period and with more than 12 months left, expect a new competition notice from the same buyer for the same object within 365 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** BODACC (Bulletin officiel des annonces civiles et commerciales), family 'Procédures collectives', joined to winners of French TED award notices by SIREN (first 9 digits of the SIRET in the notice)

**Verdict: DEAD.** no better than the same organisations on a random day: lift 0.70, interval 0.43 to 1.14, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 302 in the file, 132 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 17%: 22 of 132 (95% interval 11% to 24%) |
| Baseline 1: same organisations, random days away from the signal's own window | 24% (organisation level; after the signal: 17%; n=132) |
| Baseline 2: matched organisations without the signal | 0.3% (739 control organisations) |
| Same organisations, same length of time just before the signal | 22% |
| Lift over random days | 0.70 (95% interval 0.43 to 1.14) |
| Lift over matched organisations | 25.00 (95% interval 3.08 to 202.77) |
| Lead time (signal to tender) | median 118.5 days; middle half 28.8 to 184.2; 73% at least 30 days ahead (n=22) |
| Real tenders in scope | 36318; caught 60 (0.2%); missed 36258 |
| Of those in Viran's dataset | 107 in scope, 0 caught |

## What to tune: how exposed the buyer is (number of winners on the contract)
Fewer false alarms: keep only the strictest source. Fewer misses: add the looser sources.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | ["sole winner"] | 112 | 18% (20) | 0.1% (43 of 36318) | 0.80 |
| balanced | ["sole winner", "2-3 winners"] | 132 | 17% (22) | 0.2% (60 of 36318) | 0.70 |
| wide | ["sole winner", "2-3 winners", "4+ winners"] | 146 | 16% (23) | 0.2% (64 of 36318) | 0.66 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 132 scoreable signals (need 30)
- PASS **hit rate**: 17%, 95% interval 11% to 24% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.70 (95% interval 0.43 to 1.14) over a baseline of 24%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 25.00 (95% interval 3.08 to 202.77) over a baseline of 0.3%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 118.5 days (need 30)
- FAIL **holds after the cut date**: cut 2025-06-20: before 18% (17 of 92), after 12% (5 of 40)

## Leakage
- Signals with any linked tender: 40. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 2 (9.1%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-06-20: before 18% (17 of 92), after 12% (5 of 40). Does not hold.

## Organisations
- 263 organisations in the signals, 263 found as buyers in the corpus (82 exact name, 0 by name inside name, 0 by key words, 181 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-03-12: SODIAC, Jugement de conversion en liquidation judiciaire of VIDANGE SERVICE (SIREN 437500507), a holder of the running contract "Lot 1 : Entretien et réparation des ouvrages et installations techniques des réseaux EU-EV-EP sur l'ensemble du patrimoine des membres du groupement - Secteur N" (TED award 189690 (A202500504663). [source](https://www.bodacc.fr/pages/annonces-commerciales-detail/?q.id=id:A202500504663)  
  **Predicted** If BODACC announces the liquidation judiciaire of a winner of a French buyer's running contract in the first half of the contract period and with more than 12 months left, expect a new competition notice from the same buyer for the same object within 365 days. Window closes 2026-03-12.  
  **Happened** 2025-06-20, 100 days later: SODIAC, Accord-cadre « composite » l'entretien et réparation des ouvrages et installations techniques des réseaux EU-EV-EP du patrimoine locatif de la SODIAC, SIDR, CDC Habitat Outre-Mer, SEMADER
RECONSULTATION DU LOT 1 : SECTEUR NORD-EST. [ted:400644-2025](https://ted.europa.eu/en/notice/-/detail/400644-2025)
- **Saw** 2025-03-21: Ville de Puteaux, Jugement de conversion en liquidation judiciaire of BATI OUEST (SIREN 785428822), a holder of the running contract "Travaux de gros entretien et de maçonnerie pour l'entretien des bâtiments" (TED award 249084-2024 of 2024-04-26; sole winner; runs to 2026-04-02: award + 24 months (nothing given)) (A202500573647). [source](https://www.bodacc.fr/pages/annonces-commerciales-detail/?q.id=id:A202500573647)  
  **Predicted** If BODACC announces the liquidation judiciaire of a winner of a French buyer's running contract in the first half of the contract period and with more than 12 months left, expect a new competition notice from the same buyer for the same object within 365 days. Window closes 2026-03-21.  
  **Happened** 2025-04-18, 28 days later: Ville de Puteaux, Travaux de gros oeuvre et de maçonnerie pour l'entretien des bâtiments. [ted:255172-2025](https://ted.europa.eu/en/notice/-/detail/255172-2025)
- **Saw** 2025-05-04: CMAR Occitanie, Jugement de conversion en liquidation judiciaire of LA MAISON DE L'INITIATIVE (SIREN 398386102), a holder of the running contract "Bien gérer votre stress - CMA TARN | Bien gérer votre stress - CMA TARN ET GARONNE | L'indispensable pour devenir formation de manière occasionnelle - CMA TARN " (TED aw (A202500864319). [source](https://www.bodacc.fr/pages/annonces-commerciales-detail/?q.id=id:A202500864319)  
  **Predicted** If BODACC announces the liquidation judiciaire of a winner of a French buyer's running contract in the first half of the contract period and with more than 12 months left, expect a new competition notice from the same buyer for the same object within 365 days. Window closes 2026-05-04.  
  **Happened** 2025-12-04, 214 days later: CMAR Occitanie, PRESTATIONS DE FORMATION POUR LES CHAMBRE DE MÉTIERS ET DE L'ARTISANAT DU GARD, DE L'HERAULT ET DU TARN-ET-GARONNE. [ted:806850-2025](https://ted.europa.eu/en/notice/-/detail/806850-2025)
- **Saw** 2025-05-16: DEPARTEMENT DE SAONE ET LOIRE, Jugement d'ouverture de liquidation judiciaire of SAS DEMETER (SIREN 890841497), a holder of the running contract "Ouvrages d'art - Inspections détaillées - Campagne 2025-2026" (TED award 191769-2025 of 2025-03-25; sole winner; runs to 2026-12-31: lot period in the award notice) (A202500942449). [source](https://www.bodacc.fr/pages/annonces-commerciales-detail/?q.id=id:A202500942449)  
  **Predicted** If BODACC announces the liquidation judiciaire of a winner of a French buyer's running contract in the first half of the contract period and with more than 12 months left, expect a new competition notice from the same buyer for the same object within 365 days. Window closes 2026-05-16.  
  **Happened** 2025-05-26, 10 days later: DEPARTEMENT DE SAONE ET LOIRE, Ouvrages d'art - Inspections détaillées - Campagne 2025-2026. [ted:336769-2025](https://ted.europa.eu/en/notice/-/detail/336769-2025)
- **Saw** 2025-10-07: GUSTAVE ROUSSY, Jugement de conversion en liquidation judiciaire of TEO LLS (SIREN 523206704), a holder of the running contract "Lot 2 Prestation de transport d'échantillons" (TED award 134422-2025 of 2025-02-28; sole winner; runs to 2029-02-28: lot period in the award notice) (A202501925702). [source](https://www.bodacc.fr/pages/annonces-commerciales-detail/?q.id=id:A202501925702)  
  **Predicted** If BODACC announces the liquidation judiciaire of a winner of a French buyer's running contract in the first half of the contract period and with more than 12 months left, expect a new competition notice from the same buyer for the same object within 365 days. Window closes 2026-10-07.  
  **Happened** 2026-04-07, 182 days later: GUSTAVE ROUSSY, Prestations de transport par Voitures de Transport avec Chauffeur (VTC) pour le personnel de Gustave Roussy. [ted:236169-2026](https://ted.europa.eu/en/notice/-/detail/236169-2026)

Signals with no tender (false alarms): 2023-07-21 HABITAT DU NORD (A202301391593); 2025-01-22 PROMOCIL (A202500153105); 2025-06-10 Angers Loire Habitat (A202501105049).
Tenders with no signal (misses): [ted:824727-2026](https://ted.europa.eu/en/notice/-/detail/824727-2026) 2026-11-27; [ted:824982-2026](https://ted.europa.eu/en/notice/-/detail/824982-2026) 2026-11-27; [ted:825211-2026](https://ted.europa.eu/en/notice/-/detail/825211-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-06-01 to 2026-11-27; plus lab/corpus_extra/w4frt-fr-boamp-national.jsonl (155359 tenders). Thresholds: lab/bench.py, top of file.
