# DEAD: France: the holder of a running contract goes into liquidation (BODACC)

**Idea.** When the company holding a running public contract is put into liquidation, the buyer has lost its supplier and must tender the object again.
**Rule.** If BODACC announces the liquidation judiciaire of a winner of a French buyer's running contract, expect a new competition notice from the same buyer for the same object (text shares the distinctive word stems of the old contract) within 365 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** BODACC (Bulletin officiel des annonces civiles et commerciales), family 'Procédures collectives', joined to winners of French TED award notices by SIREN (first 9 digits of the SIRET in the notice)

**Verdict: DEAD.** no better than the same organisations on a random day: lift 0.57, interval 0.38 to 0.85, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 593 in the file, 252 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 12%: 31 of 252 (95% interval 8.8% to 17%) |
| Baseline 1: same organisations, random days away from the signal's own window | 22% (organisation level; after the signal: 12%; n=252) |
| Baseline 2: matched organisations without the signal | 0.3% (984 control organisations) |
| Same organisations, same length of time just before the signal | 18% |
| Lift over random days | 0.57 (95% interval 0.38 to 0.85) |
| Lift over matched organisations | 24.23 (95% interval 4.23 to 138.81) |
| Lead time (signal to tender) | median 98.0 days; middle half 30.0 to 194.0; 74% at least 30 days ahead (n=31) |
| Real tenders in scope | 55067; caught 112 (0.2%); missed 54955 |
| Of those in Viran's dataset | 138 in scope, 0 caught |

## What to tune: how exposed the buyer is (number of winners on the contract)
Fewer false alarms: keep only the strictest source. Fewer misses: add the looser sources.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | ["sole winner"] | 216 | 12% (27) | 0.1% (83 of 55067) | 0.58 |
| balanced | ["sole winner", "2-3 winners"] | 252 | 12% (31) | 0.2% (112 of 55067) | 0.57 |
| wide | ["sole winner", "2-3 winners", "4+ winners"] | 282 | 12% (34) | 0.2% (122 of 55067) | 0.55 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 252 scoreable signals (need 30)
- FAIL **hit rate**: 12%, 95% interval 8.8% to 17% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.57 (95% interval 0.38 to 0.85) over a baseline of 22%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 24.23 (95% interval 4.23 to 138.81) over a baseline of 0.3%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 98.0 days (need 30)
- FAIL **holds after the cut date**: cut 2025-06-30: before 11% (20 of 176), after 14% (11 of 76)

## Leakage
- Signals with any linked tender: 64. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 2 (6.5%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-06-30: before 11% (20 of 176), after 14% (11 of 76). Does not hold.

## Organisations
- 478 organisations in the signals, 478 found as buyers in the corpus (167 exact name, 0 by name inside name, 0 by key words, 311 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-06-02: OPCO AKTO, Jugement prononçant la résolution du plan de redressement et la liquidation judiciaire of AXIO-LUTION (SIREN 879194710), a holder of the running contract "Sud-Ouest - Conception et animation de formation" (TED award 264265-2024 of 2024-05-03; 2-3 winners; runs to 2026-05-03: award + 24 months (nothi (A202501054363). [source](https://www.bodacc.fr/pages/annonces-commerciales-detail/?q.id=id:A202501054363)  
  **Predicted** If BODACC announces the liquidation judiciaire of a winner of a French buyer's running contract, expect a new competition notice from the same buyer for the same object (text shares the distinctive word stems of the old contract) within 365 days. Window closes 2026-06-02.  
  **Happened** 2025-09-08, 98 days later: OPCO AKTO, Actions de formation métiers pour les salariés de la branche de la Restauration Rapide rattachée à AKTO. [ted:585141-2025](https://ted.europa.eu/en/notice/-/detail/585141-2025)
- **Saw** 2025-06-02: COMMUNE DE GONFREVILLE L ORCHER, Jugement de conversion en liquidation judiciaire of ANTALVERT (SIREN 017180043), a holder of the running contract "FAUCHAGE ET DÉBROUSSAILLAGE" (TED award 2659-2025 of 2025-01-03; sole winner; runs to 2026-11-12: award + 24 months (nothing given)) (A202501054834). [source](https://www.bodacc.fr/pages/annonces-commerciales-detail/?q.id=id:A202501054834)  
  **Predicted** If BODACC announces the liquidation judiciaire of a winner of a French buyer's running contract, expect a new competition notice from the same buyer for the same object (text shares the distinctive word stems of the old contract) within 365 days. Window closes 2026-06-02.  
  **Happened** 2026-01-19, 231 days later: COMMUNE DE GONFREVILLE L ORCHER, Entretien des espaces verts  sur différents sites de la Ville  de Gonfreville-l’Orcher. [ted:38373-2026](https://ted.europa.eu/en/notice/-/detail/38373-2026)
- **Saw** 2025-08-10: Région Nouvelle Aquitaine, Jugement d'ouverture de liquidation judiciaire of Rich-ID (SIREN 437897796), a holder of the running contract "Maintenance et suivi d'un extranet unique de gestion des porteurs de projets de création / reprise d'entreprise pour la Région Nouvelle-Aquitaine" (TED award 629128-2024 of 2024-10-17; sole (A202501524124). [source](https://www.bodacc.fr/pages/annonces-commerciales-detail/?q.id=id:A202501524124)  
  **Predicted** If BODACC announces the liquidation judiciaire of a winner of a French buyer's running contract, expect a new competition notice from the same buyer for the same object (text shares the distinctive word stems of the old contract) within 365 days. Window closes 2026-08-10.  
  **Happened** 2026-02-11, 185 days later: Région Nouvelle-Aquitaine, MAINTENANCE ET SUIVI D'UN EXTRANET UNIQUE DE GESTION DES PORTEURS DE PROJETS DE CREATION / REPRISE D'ENTREPRISE POUR LA REGION NOUVELLE-AQUITAINE. [ted:98481-2026](https://ted.europa.eu/en/notice/-/detail/98481-2026)
- **Saw** 2025-10-10: Mairie de Neuilly-Plaisance, Jugement de conversion en liquidation judiciaire of SCOP CABROL (SIREN 812836385), a holder of the running contract "Revêtement des façades" (TED award 239025-2025 of 2025-04-14; sole winner; runs to 2026-07-03: lot period in the award notice) (A202501953570). [source](https://www.bodacc.fr/pages/annonces-commerciales-detail/?q.id=id:A202501953570)  
  **Predicted** If BODACC announces the liquidation judiciaire of a winner of a French buyer's running contract, expect a new competition notice from the same buyer for the same object (text shares the distinctive word stems of the old contract) within 365 days. Window closes 2026-10-10.  
  **Happened** 2025-10-28, 18 days later: Commune de Neuilly-Plaisance, Rénovation de la piscine municipale de Neuilly-Plaisance - Lot 04 : Revêtement des façades. [ted:712825-2025](https://ted.europa.eu/en/notice/-/detail/712825-2025)
- **Saw** 2025-10-23: Ville de Puteaux, Jugement d'ouverture de liquidation judiciaire of LSF (SIREN 529769945), a holder of the running contract "Lot 1 : Prothèses dentaires pour adultes" (TED award 452931-2025 of 2025-07-11; sole winner; runs to 2026-06-10: lot period in the award notice) (A202502044090). [source](https://www.bodacc.fr/pages/annonces-commerciales-detail/?q.id=id:A202502044090)  
  **Predicted** If BODACC announces the liquidation judiciaire of a winner of a French buyer's running contract, expect a new competition notice from the same buyer for the same object (text shares the distinctive word stems of the old contract) within 365 days. Window closes 2026-10-23.  
  **Happened** 2025-11-21, 29 days later: Ville de Puteaux, Fourniture de prothèses dentaires. [ted:773580-2025](https://ted.europa.eu/en/notice/-/detail/773580-2025)

Signals with no tender (false alarms): 2023-07-21 SEM TERRITOIRES SOIXANTE-DEUX (A202301391593); 2024-12-29 Service Départemental d'Incendie et de Secours de Seine-et-Marne (A202402511944); 2025-06-13 société Villeurbannaise d'urbanisme (A202501123531).
Tenders with no signal (misses): [ted:824727-2026](https://ted.europa.eu/en/notice/-/detail/824727-2026) 2026-11-27; [ted:824982-2026](https://ted.europa.eu/en/notice/-/detail/824982-2026) 2026-11-27; [ted:825146-2026](https://ted.europa.eu/en/notice/-/detail/825146-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-06-01 to 2026-11-27; plus lab/corpus_extra/w4frt-fr-boamp-national.jsonl (155359 tenders). Thresholds: lab/bench.py, top of file.
