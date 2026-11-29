# DEAD: France: liquidation of a contract holder, any replacement notice (call, direct-award notice or new award)

**Idea.** After the liquidation of a contract holder the buyer needs a replacement; it may run a new call, announce a direct award, or simply publish a new award. This card counts all three, so it measures DEMAND, not a call a supplier can still bid on.
**Rule.** If BODACC announces the liquidation judiciaire of a winner of a French buyer's running contract, expect within 365 days a new competition notice, a direct-award transparency notice or a new award notice from the same buyer for the same object.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** BODACC (Bulletin officiel des annonces civiles et commerciales), family 'Procédures collectives', joined to winners of French TED award notices by SIREN (first 9 digits of the SIRET in the notice)

**Verdict: DEAD.** no better than the same organisations on a random day: lift 0.49, interval 0.34 to 0.69, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 593 in the file, 252 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 14%: 36 of 252 (95% interval 10% to 19%) |
| Baseline 1: same organisations, random days away from the signal's own window | 30% (organisation level; after the signal: 14%; n=251) |
| Baseline 2: matched organisations without the signal | 0.2% (1093 control organisations) |
| Same organisations, same length of time just before the signal | 23% |
| Lift over random days | 0.49 (95% interval 0.34 to 0.69) |
| Lift over matched organisations | 33.18 (95% interval 5.02 to 219.36) |
| Lead time (signal to tender) | median 67.0 days; middle half 30.5 to 161.5; 75% at least 30 days ahead (n=36) |
| Real tenders in scope | 81693; caught 190 (0.2%); missed 81503 |
| Of those in Viran's dataset | 210 in scope, 0 caught |

## What to tune: how exposed the buyer is (number of winners on the contract)
Fewer false alarms: keep only the strictest source. Fewer misses: add the looser sources.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | ["sole winner"] | 216 | 15% (32) | 0.2% (142 of 81693) | 0.50 |
| balanced | ["sole winner", "2-3 winners"] | 252 | 14% (36) | 0.2% (190 of 81693) | 0.49 |
| wide | ["sole winner", "2-3 winners", "4+ winners"] | 282 | 14% (39) | 0.2% (202 of 81693) | 0.46 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 252 scoreable signals (need 30)
- PASS **hit rate**: 14%, 95% interval 10% to 19% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.49 (95% interval 0.34 to 0.69) over a baseline of 30%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 33.18 (95% interval 5.02 to 219.36) over a baseline of 0.2%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 1.4% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 67.0 days (need 30)
- FAIL **holds after the cut date**: cut 2025-06-30: before 14% (25 of 176), after 14% (11 of 76)

## Leakage
- Signals with any linked tender: 74. Tender on or before the signal (and none after): 0. Same procedure as the signal: 1. Share not ahead: 1.4%.
- Hits inside 7 days: 3 (8.3%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-06-30: before 14% (25 of 176), after 14% (11 of 76). Does not hold.

## Organisations
- 478 organisations in the signals, 478 found as buyers in the corpus (167 exact name, 0 by name inside name, 0 by key words, 311 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-04-09: VILLE DE BOUGUENAIS, Jugement de conversion en liquidation judiciaire of MAISON BONINI (SIREN 389941204), a holder of the running contract "Pâtes fraîches" (TED award 47754-2024 of 2024-01-24; sole winner; runs to 2026-01-23: award + 24 months (nothing given)) (A202400702816). [source](https://www.bodacc.fr/pages/annonces-commerciales-detail/?q.id=id:A202400702816)  
  **Predicted** If BODACC announces the liquidation judiciaire of a winner of a French buyer's running contract, expect within 365 days a new competition notice, a direct-award transparency notice or a new award notice from the same buyer for the same object. Window closes 2025-04-09.  
  **Happened** 2024-09-16, 160 days later: Mairie de Bouguenais, Fournitures de denrées alimentaires pour la mairie de Bouguenais. [ted:552662-2024](https://ted.europa.eu/en/notice/-/detail/552662-2024)
- **Saw** 2025-05-04: CMAR Occitanie, Jugement de conversion en liquidation judiciaire of LA MAISON DE L'INITIATIVE (SIREN 398386102), a holder of the running contract "Bien gérer votre stress - CMA TARN | Bien gérer votre stress - CMA TARN ET GARONNE | L'indispensable pour devenir formation de manière occasionnelle - CMA TARN " (TED aw (A202500864319). [source](https://www.bodacc.fr/pages/annonces-commerciales-detail/?q.id=id:A202500864319)  
  **Predicted** If BODACC announces the liquidation judiciaire of a winner of a French buyer's running contract, expect within 365 days a new competition notice, a direct-award transparency notice or a new award notice from the same buyer for the same object. Window closes 2026-05-04.  
  **Happened** 2025-12-04, 214 days later: CMAR Occitanie, PRESTATIONS DE FORMATION POUR LES CHAMBRE DE MÉTIERS ET DE L'ARTISANAT DU GARD, DE L'HERAULT ET DU TARN-ET-GARONNE. [ted:806850-2025](https://ted.europa.eu/en/notice/-/detail/806850-2025)
- **Saw** 2025-05-16: DEPARTEMENT DE SAONE ET LOIRE, Jugement d'ouverture de liquidation judiciaire of SAS DEMETER (SIREN 890841497), a holder of the running contract "Ouvrages d'art - Inspections détaillées - Campagne 2025-2026" (TED award 191769-2025 of 2025-03-25; sole winner; runs to 2026-12-31: lot period in the award notice) (A202500942449). [source](https://www.bodacc.fr/pages/annonces-commerciales-detail/?q.id=id:A202500942449)  
  **Predicted** If BODACC announces the liquidation judiciaire of a winner of a French buyer's running contract, expect within 365 days a new competition notice, a direct-award transparency notice or a new award notice from the same buyer for the same object. Window closes 2026-05-16.  
  **Happened** 2025-05-26, 10 days later: DEPARTEMENT DE SAONE ET LOIRE, Ouvrages d'art - Inspections détaillées - Campagne 2025-2026. [ted:336769-2025](https://ted.europa.eu/en/notice/-/detail/336769-2025)
- **Saw** 2025-07-18: Région Nouvelle Aquitaine, Jugement de conversion en liquidation judiciaire of INNOV'EDUC (SIREN 794926063), a holder of the running contract "32-Métiers du numérique et de l'informatique , CHARENTE, CHARENTE MARITIME" (TED award 707900-2024 of 2024-11-20; sole winner; runs to 2026-01-24: award + 24 months (nothing given)) (A202501363667). [source](https://www.bodacc.fr/pages/annonces-commerciales-detail/?q.id=id:A202501363667)  
  **Predicted** If BODACC announces the liquidation judiciaire of a winner of a French buyer's running contract, expect within 365 days a new competition notice, a direct-award transparency notice or a new award notice from the same buyer for the same object. Window closes 2026-07-18.  
  **Happened** 2025-09-22, 66 days later: Région Nouvelle Aquitaine, FORMATIONS PROFESSIONNELLES QUALIFIANTES 3e CAMPAGNE 2023. [ted:618717-2025](https://ted.europa.eu/en/notice/-/detail/618717-2025)
- **Saw** 2025-10-23: Ville de Puteaux, Jugement d'ouverture de liquidation judiciaire of LSF (SIREN 529769945), a holder of the running contract "Lot 1 : Prothèses dentaires pour adultes" (TED award 452931-2025 of 2025-07-11; sole winner; runs to 2026-06-10: lot period in the award notice) (A202502044090). [source](https://www.bodacc.fr/pages/annonces-commerciales-detail/?q.id=id:A202502044090)  
  **Predicted** If BODACC announces the liquidation judiciaire of a winner of a French buyer's running contract, expect within 365 days a new competition notice, a direct-award transparency notice or a new award notice from the same buyer for the same object. Window closes 2026-10-23.  
  **Happened** 2025-11-21, 29 days later: Ville de Puteaux, Fourniture de prothèses dentaires. [ted:773580-2025](https://ted.europa.eu/en/notice/-/detail/773580-2025)

Signals with no tender (false alarms): 2023-07-21 SEM TERRITOIRES SOIXANTE-DEUX (A202301391593); 2024-12-29 Service Départemental d'Incendie et de Secours de Seine-et-Marne (A202402511944); 2025-06-13 shema (A202501123800).
Tenders with no signal (misses): [ted:824727-2026](https://ted.europa.eu/en/notice/-/detail/824727-2026) 2026-11-27; [ted:824883-2026](https://ted.europa.eu/en/notice/-/detail/824883-2026) 2026-11-27; [ted:824982-2026](https://ted.europa.eu/en/notice/-/detail/824982-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-06-01 to 2026-11-27; plus lab/corpus_extra/w4frt-fr-boamp-national.jsonl (155359 tenders). Thresholds: lab/bench.py, top of file.
