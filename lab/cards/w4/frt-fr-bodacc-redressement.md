# DEAD: France: the holder of a running contract enters redressement judiciaire (BODACC)

**Idea.** Receivership (redressement judiciaire) of a contract holder is an early warning: the contract may be terminated or the firm liquidated, and the buyer tenders again.
**Rule.** If BODACC announces the opening of redressement judiciaire for a winner of a French buyer's running contract, expect a new competition notice from the same buyer for the same object (text shares the distinctive word stems of the old contract) within 365 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** BODACC (Bulletin officiel des annonces civiles et commerciales), family 'Procédures collectives', joined to winners of French TED award notices by SIREN (first 9 digits of the SIRET in the notice)

**Verdict: DEAD.** no better than the same organisations on a random day: lift 0.54, interval 0.38 to 0.76, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 847 in the file, 338 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 12%: 42 of 338 (95% interval 9.3% to 16%) |
| Baseline 1: same organisations, random days away from the signal's own window | 23% (organisation level; after the signal: 12%; n=337) |
| Baseline 2: matched organisations without the signal | 0.3% (1173 control organisations) |
| Same organisations, same length of time just before the signal | 20% |
| Lift over random days | 0.54 (95% interval 0.38 to 0.76) |
| Lift over matched organisations | 28.33 (95% interval 5.60 to 143.37) |
| Lead time (signal to tender) | median 117.0 days; middle half 52.5 to 232.2; 86% at least 30 days ahead (n=42) |
| Real tenders in scope | 64882; caught 137 (0.2%); missed 64745 |
| Of those in Viran's dataset | 173 in scope, 0 caught |

## What to tune: how exposed the buyer is (number of winners on the contract)
Fewer false alarms: keep only the strictest source. Fewer misses: add the looser sources.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | ["sole winner"] | 299 | 13% (39) | 0.2% (106 of 64882) | 0.57 |
| balanced | ["sole winner", "2-3 winners"] | 338 | 12% (42) | 0.2% (137 of 64882) | 0.54 |
| wide | ["sole winner", "2-3 winners", "4+ winners"] | 380 | 12% (45) | 0.2% (140 of 64882) | 0.50 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 338 scoreable signals (need 30)
- FAIL **hit rate**: 12%, 95% interval 9.3% to 16% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.54 (95% interval 0.38 to 0.76) over a baseline of 23%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 28.33 (95% interval 5.60 to 143.37) over a baseline of 0.3%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 117.0 days (need 30)
- FAIL **holds after the cut date**: cut 2025-07-11: before 13% (30 of 238), after 12% (12 of 100)

## Leakage
- Signals with any linked tender: 71. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 2 (4.8%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-07-11: before 13% (30 of 238), after 12% (12 of 100). Does not hold.

## Organisations
- 680 organisations in the signals, 680 found as buyers in the corpus (233 exact name, 0 by name inside name, 0 by key words, 447 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-10-06: Communauté d'Agglomération Seine Normandie Agglomération (27), Jugement d'ouverture d'une procédure de redressement judiciaire of TILLY ENTREPRISE SERVICE (SIREN 509511234), a holder of the running contract "2023/042 Entretien des espaces verts sur le territoire de Seine Normandie Agglomération" (TED award 306526-2024 of 2024-05-24; 2-3 winners; runs to 2028-05 (A202401942191). [source](https://www.bodacc.fr/pages/annonces-commerciales-detail/?q.id=id:A202401942191)  
  **Predicted** If BODACC announces the opening of redressement judiciaire for a winner of a French buyer's running contract, expect a new competition notice from the same buyer for the same object (text shares the distinctive word stems of the old contract) within 365 days. Window closes 2025-10-06.  
  **Happened** 2024-11-27, 52 days later: Seine Normandie Agglomération, Concession de service public pour l'exploitation des centres aquatiques Espace Nautique de la Grande Garenne et Piscine Robert Taron. [ted:721902-2024](https://ted.europa.eu/en/notice/-/detail/721902-2024)
- **Saw** 2024-10-18: Communauté d’agglomération PARIS-VALLEE DE LA MARNE, Jugement de conversion en redressement judiciaire de la procédure de sauvegarde of G.A.M. (GROUPEMENT D'ACHAT POUR MEDIATHEQUES) (SIREN 348646449), a holder of the running contract "Acquisition de CD pour les services de la Communauté d’Agglomération Paris-Vallée de la Marne" (TED award 156562-2024  (A202402033100). [source](https://www.bodacc.fr/pages/annonces-commerciales-detail/?q.id=id:A202402033100)  
  **Predicted** If BODACC announces the opening of redressement judiciaire for a winner of a French buyer's running contract, expect a new competition notice from the same buyer for the same object (text shares the distinctive word stems of the old contract) within 365 days. Window closes 2025-10-18.  
  **Happened** 2024-11-08, 21 days later: Communauté d'agglomération PARIS-VALLEE DE LA MARNE, La présente consultation a pour objet la réalisation de prestations de sécurité incendie, de surveillance, de gardiennage et de sûreté des équipements communautaires et évènements de la Communauté d?Agglomération Paris-Vallée de la Marne.. [ted:683028-2024](https://ted.europa.eu/en/notice/-/detail/683028-2024)
- **Saw** 2024-12-15: Département de l'Eure, Jugement d'ouverture d'une procédure de redressement judiciaire of GUARDIAN PRIVATE SECURITY (SIREN 843648601), a holder of the running contract "Permanence d'astreinte et prestations de gardiennage sur les bâtiments du Département de l'Eure. RELANCE Lot 1 “Foyer de l'enfance: Gardiennage”" (TED awa (A202402422005). [source](https://www.bodacc.fr/pages/annonces-commerciales-detail/?q.id=id:A202402422005)  
  **Predicted** If BODACC announces the opening of redressement judiciaire for a winner of a French buyer's running contract, expect a new competition notice from the same buyer for the same object (text shares the distinctive word stems of the old contract) within 365 days. Window closes 2025-12-15.  
  **Happened** 2025-04-11, 117 days later: Département de l'Eure, Permanence d'astreinte, gardiennage et télégardiennage sur l'ensemble des bâtiments du Département de l'Eure - RELANCE Lot 1 “Foyer de l'enfance: Gardiennage”. [ted:235590-2025](https://ted.europa.eu/en/notice/-/detail/235590-2025)
- **Saw** 2025-07-13: VILLE DE CHOLET (coordonnateur) - GROUPEMENT DE COMMANDE, Jugement d'ouverture d'une procédure de redressement judiciaire of GROUPE DELTA OUEST (SIREN 528633175), a holder of the running contract "FOURNITURES DE BUREAU | FOURNITURES DE PAPIERS DE REPROGRAPHIE" (TED award 759282-2024 of 2024-12-12; sole winner; runs to 2026-11-07: award + 24 months (nothing (A202501332013). [source](https://www.bodacc.fr/pages/annonces-commerciales-detail/?q.id=id:A202501332013)  
  **Predicted** If BODACC announces the opening of redressement judiciaire for a winner of a French buyer's running contract, expect a new competition notice from the same buyer for the same object (text shares the distinctive word stems of the old contract) within 365 days. Window closes 2026-07-13.  
  **Happened** 2026-02-16, 218 days later: Ville de Cholet, FOURNITURE ET LIVRAISON DE FOURNITURES ADMINISTRATIVES (2026-2030) - GROUPEMENT DE COMMANDES. [ted:109036-2026](https://ted.europa.eu/en/notice/-/detail/109036-2026)
- **Saw** 2025-09-23: Ville d'Issy-les-Moulineaux, Jugement d'ouverture d'une procédure de redressement judiciaire of AYME RESTAURATION (SIREN 977724384), a holder of the running contract "Boulangerie" (TED award 211054-2025 of 2025-04-02; sole winner; runs to 2027-02-12: lot period in the award notice) (A202501825550). [source](https://www.bodacc.fr/pages/annonces-commerciales-detail/?q.id=id:A202501825550)  
  **Predicted** If BODACC announces the opening of redressement judiciaire for a winner of a French buyer's running contract, expect a new competition notice from the same buyer for the same object (text shares the distinctive word stems of the old contract) within 365 days. Window closes 2026-09-23.  
  **Happened** 2026-07-30, 310 days later: Issy-les-Moulineaux, Marché de prestation traiteur et de boulangerie pour les cocktails et évènements organisés par la Ville d’Issy-les-Moulineaux. [ted:526641-2026](https://ted.europa.eu/en/notice/-/detail/526641-2026)

Signals with no tender (false alarms): 2023-06-02 SEM TERRITOIRES SOIXANTE-DEUX (A202301051554); 2024-12-24 Mairie de Le Grau Du Roi (A202402483417); 2025-07-10 Conseil Départemental des Bouches-du-Rhône (A202501312313).
Tenders with no signal (misses): [ted:824546-2026](https://ted.europa.eu/en/notice/-/detail/824546-2026) 2026-11-27; [ted:824821-2026](https://ted.europa.eu/en/notice/-/detail/824821-2026) 2026-11-27; [ted:824875-2026](https://ted.europa.eu/en/notice/-/detail/824875-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-06-01 to 2026-11-27; plus lab/corpus_extra/w4frt-fr-boamp-national.jsonl (155359 tenders). Thresholds: lab/bench.py, top of file.
