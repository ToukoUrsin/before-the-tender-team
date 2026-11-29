# DEAD: France: owner's assistant (AMO), procurement assistance or master-plan contract in the register, then the works call it prepares

**Idea.** A buyer hires an owner's assistant or a procurement adviser for a named project; the works call follows.
**Rule.** If a French buyer's AMO, procurement-assistance, master-plan or advisory (CPV 79418000, 71241000, 71242000, 71541000, 72224000) contract naming a project is published in the DECP register, expect a works call from the same buyer whose title holds the project's distinctive words within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** DECP, données essentielles de la commande publique (consolidated tabular file, data.gouv.fr, Licence Ouverte 2.0)

**Verdict: DEAD.** almost never followed by a tender: 2.4% of 14610, interval tops out at 2.7%

| | |
|---|---|
| Signals | 23741 in the file, 14610 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 2.4%: 355 of 14610 (95% interval 2.2% to 2.7%) |
| Baseline 1: same organisations, random days away from the signal's own window | 0.8% (organisation level; after the signal: 2.4%; n=14042) |
| Baseline 2: matched organisations without the signal | 0.1% (898 control organisations) |
| Same organisations, same length of time just before the signal | 0.8% |
| Lift over random days | 3.11 (95% interval 2.51 to 3.85) |
| Lift over matched organisations | 27.99 (95% interval 16.00 to 48.97) |
| Lead time (signal to tender) | median 309.0 days; middle half 133.5 to 477.5; 95% at least 30 days ahead (n=355) |
| Real tenders in scope | 160226; caught 895 (0.6%); missed 159331 |
| Of those in Viran's dataset | 86 in scope, 2 caught |

## What to tune: how specific the project name must be: 3 distinctive words (0.9), 2 or more (0.6), 1 or more (0.3); all of them must be in the tender title
Fewer false alarms: raise the confidence threshold: keep only the signals the source or the extraction is sure about. Fewer misses: lower the confidence threshold.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 0.9 | 12300 | 1.9% (231) | 0.4% (601 of 160226) | 3.47 |
| balanced | 0.6 | 14610 | 2.4% (355) | 0.6% (895 of 160226) | 3.11 |
| wide | 0.3 | 15531 | 3.1% (489) | 0.8% (1213 of 160226) | 2.85 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 14610 scoreable signals (need 30)
- FAIL **hit rate**: 2.4%, 95% interval 2.2% to 2.7% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 3.11 (95% interval 2.51 to 3.85) over a baseline of 0.8%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 27.99 (95% interval 16.00 to 48.97) over a baseline of 0.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 740 of 23741 dates are estimates; scored 0 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 309.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-01-01: before 2.6% (188 of 7174), after 2.2% (167 of 7436)

## Leakage
- Signals with any linked tender: 635. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 6 (1.7%). Signals dated by an archive copy or an estimate: 740. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-01-01: before 2.6% (188 of 7174), after 2.2% (167 of 7436). Holds.

## Organisations
- 5221 organisations in the signals, 5077 found as buyers in the corpus (1220 exact name, 282 by name inside name, 70 by key words, 3505 by national id); 144 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-02-02: Commune de Romorantin Lanthenay (Mairie) (dept 41), Assistance à maîtrise d’ouvrage dans le cadre d’un projet de CPE (contrat de performance énergétique) (214101941000182022000000002000_79311000). [source](https://colibre.fr/marches/214101941000182022000000002000_79311000)  
  **Predicted** If a French buyer's AMO, procurement-assistance, master-plan or advisory (CPV 79418000, 71241000, 71242000, 71541000, 72224000) contract naming a project is published in the DECP register, expect a works call from the same buyer whose title holds the project's distinctive words within 730 days. Window closes 2025-02-01.  
  **Happened** 2023-12-08, 309 days later: ville de Romorantin-Lanthenay, marché d'exploitation des installations thermiques des bâtiments communaux de la Ville de Romorantin-Lanthenay et de la Ccrm. [ted:743854-2023](https://ted.europa.eu/en/notice/-/detail/743854-2023)
- **Saw** 2023-07-19: Commune D Hendaye (Port de Plaisance) (dept 64), AMO PLAISANCE RECHARGEMENT DE LA PLAGE ET DRAGAGE DE LA BAIE (216402602001992023P0040100_79311000). [source](https://colibre.fr/marches/216402602001992023P0040100_79311000)  
  **Predicted** If a French buyer's AMO, procurement-assistance, master-plan or advisory (CPV 79418000, 71241000, 71242000, 71541000, 72224000) contract naming a project is published in the DECP register, expect a works call from the same buyer whose title holds the project's distinctive words within 730 days. Window closes 2025-07-18.  
  **Happened** 2023-11-29, 133 days later: VILLE D'HENDAYE (dept 64), Dragage de la baie de txingudi, les immersions afférentes et le rechargement de la plage d'hendaye. [boamp:23-163241](https://www.boamp.fr/pages/avis/?q=idweb:23-163241)
- **Saw** 2024-03-28: CC Vallées de l'Orne et de l'Odon (dept 14), MARCHE D’ASSISTANCE A MAITRISE D’OUVRAGE :PROJET MUTUALISE REHABILITATION/EXTENSION DU GROUPE SCOLAIRE ET CONSTRUCTION D’UN POLE COMMUNAUTAIRE (20006672800011202411FBA151800_71300000). [source](https://colibre.fr/marches/20006672800011202411FBA151800_71300000)  
  **Predicted** If a French buyer's AMO, procurement-assistance, master-plan or advisory (CPV 79418000, 71241000, 71242000, 71541000, 72224000) contract naming a project is published in the DECP register, expect a works call from the same buyer whose title holds the project's distinctive words within 730 days. Window closes 2026-03-28.  
  **Happened** 2025-12-10, 622 days later: CC Vallées de l'Orne et de l'Odon (dept 14), Projet mutualisé comprenant la réhabilitation/extension du groupe scolaire CHARLES HUARD et la construction d'un pôle communautaire petite enfance - enfance - école de musique à St Martin de May. [boamp:25-135029](https://www.boamp.fr/pages/avis/?q=idweb:25-135029)
- **Saw** 2024-09-08: Métropole Nantes Métropole (dept 44), Marché subséquent n°43 - AMO réalisation d’une étude et d’un bilan hydraulique - Opération réalisation d’une continuité piétonne route de Brimberne à Couëron et Sautron (244400404001292024S00020_71241000). [source](https://colibre.fr/marches/244400404001292024S00020_71241000)  
  **Predicted** If a French buyer's AMO, procurement-assistance, master-plan or advisory (CPV 79418000, 71241000, 71242000, 71541000, 72224000) contract naming a project is published in the DECP register, expect a works call from the same buyer whose title holds the project's distinctive words within 730 days. Window closes 2026-09-08.  
  **Happened** 2024-11-04, 57 days later: Nantes Métropole (dept 44), La consultation a pour objet : Réalisation d'une continuité piétonne route de Brimberne à Couëron et Sautron. Lieu d'exécution des prestations : Couëron et Sautron. [boamp:24-125141](https://www.boamp.fr/pages/avis/?q=idweb:24-125141)
- **Saw** 2024-10-07: Commune de Ronchin (Mairie) (dept 59), Mission d’assistance à maîtrise d’ouvrage pour la mise en accessibilité et la modernisation de la piscine municipale (215905076000182022S00022_71240000). [source](https://colibre.fr/marches/215905076000182022S00022_71240000)  
  **Predicted** If a French buyer's AMO, procurement-assistance, master-plan or advisory (CPV 79418000, 71241000, 71242000, 71541000, 72224000) contract naming a project is published in the DECP register, expect a works call from the same buyer whose title holds the project's distinctive words within 730 days. Window closes 2026-10-07.  
  **Happened** 2026-01-27, 477 days later: Commune de Ronchin (dept 59), Relance du marché relatif aux travaux de mise en accessibilité et de modernisation de la piscine municipale de Ronchin. [boamp:26-9370](https://www.boamp.fr/pages/avis/?q=idweb:26-9370)

Signals with no tender (false alarms): 2018-03-02 Direction Générale de l'Aviation Civile (dept 75) (1200640190007420182018S1917800_71300000); 2022-02-14 Commune de Saint Denis (Mairie) (dept 974) (219740115000152022M22000400_71241000); 2024-01-26 Centre Communal d'Action Sociale (dept 34) (263400285001972023C30012DG00_71241000).
Tenders with no signal (misses): [boamp:26-115092](https://www.boamp.fr/pages/avis/?q=idweb:26-115092) 2026-11-28; [boamp:26-115112](https://www.boamp.fr/pages/avis/?q=idweb:26-115112) 2026-11-28; [ted:824727-2026](https://ted.europa.eu/en/notice/-/detail/824727-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2017-01-01 to 2026-11-28; plus lab/corpus_extra/w4-precursors-fr-boamp-calls.jsonl (916463 tenders). Thresholds: lab/bench.py, top of file.
