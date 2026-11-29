# PROVEN: France: design contract (maîtrise d'œuvre) in the contract register, then the works call with the same project name

**Idea.** When a French buyer's design contract (maîtrise d'œuvre) for a named project appears in the public contract register, the works call for that project follows within two years.
**Rule.** If a French buyer's maîtrise d'œuvre contract naming a project is published in the DECP register, and that buyer has no works call with that name in the two years before, expect a works call from the same buyer whose title holds the project's distinctive words within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** DECP, données essentielles de la commande publique (consolidated tabular file, data.gouv.fr, Licence Ouverte 2.0)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 40006 in the file, 24310 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 14%: 3380 of 24310 (95% interval 13% to 14%) |
| Baseline 1: same organisations, random days away from the signal's own window | 1.8% (organisation level; after the signal: 14%; n=22164) |
| Baseline 2: matched organisations without the signal | 0.1% (833 control organisations) |
| Same organisations, same length of time just before the signal | 1.4% |
| Lift over random days | 7.48 (95% interval 6.76 to 8.27) |
| Lift over matched organisations | 123.83 (95% interval 85.00 to 180.39) |
| Lead time (signal to tender) | median 311.5 days; middle half 189.0 to 463.2; 98% at least 30 days ahead (n=3380) |
| Real tenders in scope | 181741; caught 7222 (4.0%); missed 174519 |
| Of those in Viran's dataset | 87 in scope, 7 caught |

## What to tune: how specific the project name must be: 3 distinctive words (0.9), 2 or more (0.6), 1 or more (0.3); all of them must be in the tender title
Fewer false alarms: raise the confidence threshold: keep only the signals the source or the extraction is sure about. Fewer misses: lower the confidence threshold.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 0.9 | 20454 | 12% (2547) | 3.0% (5409 of 181741) | 8.21 |
| balanced | 0.6 | 24310 | 14% (3380) | 4.0% (7222 of 181741) | 7.48 |
| wide | 0.3 | 25884 | 15% (3851) | 4.6% (8392 of 181741) | 6.72 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 24310 scoreable signals (need 30)
- PASS **hit rate**: 14%, 95% interval 13% to 14% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 7.48 (95% interval 6.76 to 8.27) over a baseline of 1.8%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 123.83 (95% interval 85.00 to 180.39) over a baseline of 0.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 989 of 40006 dates are estimates; scored 0 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 311.5 days (need 30)
- PASS **holds after the cut date**: cut 2023-01-01: before 15% (1811 of 12187), after 13% (1569 of 12123)

## Leakage
- Signals with any linked tender: 4888. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 10 (0.3%). Signals dated by an archive copy or an estimate: 989. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-01-01: before 15% (1811 of 12187), after 13% (1569 of 12123). Holds.

## Organisations
- 7932 organisations in the signals, 7636 found as buyers in the corpus (1931 exact name, 859 by name inside name, 108 by key words, 4738 by national id); 296 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2019-12-18: Syndicat Mixte Atlantic'Eau (dept 44), Maîtrise d’oeuvre pour les travaux de rénovation et de démolition d’ouvrages de stockage d’eau potable - programme 2019: Lot 1: Maîtrise d’oeuvre pour la rénovation de 4 ouvrages (25440109400068201968537600_71000000). [source](https://colibre.fr/marches/25440109400068201968537600_71000000)  
  **Predicted** If a French buyer's maîtrise d'œuvre contract naming a project is published in the DECP register, and that buyer has no works call with that name in the two years before, expect a works call from the same buyer whose title holds the project's distinctive words within 730 days. Window closes 2021-12-17.  
  **Happened** 2020-06-24, 189 days later: Atlantic'eau (dept 44), Démolition d'ouvrages de stockage d'eau potable Lot 1 Chateau d'eau d'Ancenis, Lot 2 Réservoir de Corcoué sur Logne. [boamp:20-80705](https://www.boamp.fr/pages/avis/?q=idweb:20-80705)
- **Saw** 2020-10-05: Centre Hospitalier Régional (CHR Hôpital Cimiez) (dept 06), MARCHE DE MAITRISE D’OEUVRE POUR LA REHABILITATION ET AMENAGEMENT DE 2 PLATEAUX R+1 ET R+2 DU BATIMENT L’OLIVIER (2606007050004020202020S1549600_71336000). [source](https://colibre.fr/marches/2606007050004020202020S1549600_71336000)  
  **Predicted** If a French buyer's maîtrise d'œuvre contract naming a project is published in the DECP register, and that buyer has no works call with that name in the two years before, expect a works call from the same buyer whose title holds the project's distinctive words within 730 days. Window closes 2022-10-05.  
  **Happened** 2021-01-08, 95 days later: C.H.U. de Nice (dept 06), TRAVAUX DE DESAMIANTAGE DES PLATEAUX R+1 ET R+2 DU BATIMENT L'OLIVIER - CH DE GRASSE. [boamp:21-3221](https://www.boamp.fr/pages/avis/?q=idweb:21-3221)
- **Saw** 2021-01-07: Commune de Bethune (Mairie) (dept 62), Mission de maîtrise d’oeuvre relative aux travaux de restauration et de mise en accessibilité de l’Hôtel de Ville de Béthune (216209106000142020M194900_71300000). [source](https://colibre.fr/marches/216209106000142020M194900_71300000)  
  **Predicted** If a French buyer's maîtrise d'œuvre contract naming a project is published in the DECP register, and that buyer has no works call with that name in the two years before, expect a works call from the same buyer whose title holds the project's distinctive words within 730 days. Window closes 2023-01-07.  
  **Happened** 2022-08-31, 601 days later: Mairie de Béthune (dept 62), Travaux de restauration et mise en accessibilité de l'Hôtel de ville (repère 6) - Phase 01. [boamp:22-116375](https://www.boamp.fr/pages/avis/?q=idweb:22-116375)
- **Saw** 2024-10-06: Communauté Urbaine du Grand Reims (dept 51), CONSTRUCTION D’UNE DECHETTERIE A REIMS, RUE DE L’ESCAUT - Mission de maîtrise d’œuvre -  (200067213000132023S00076_71240000). [source](https://colibre.fr/marches/200067213000132023S00076_71240000)  
  **Predicted** If a French buyer's maîtrise d'œuvre contract naming a project is published in the DECP register, and that buyer has no works call with that name in the two years before, expect a works call from the same buyer whose title holds the project's distinctive words within 730 days. Window closes 2026-10-06.  
  **Happened** 2025-08-13, 311 days later: Communauté Urbaine du Grand Reims (dept 51), CONSTRUCTION D UNE DÉCHETTERIE A REIMS RUE DE L ESCAUT. [boamp:25-91909](https://www.boamp.fr/pages/avis/?q=idweb:25-91909)
- **Saw** 2024-10-28: Département de la Corrèze (dept 19), 2024/110 - Maîtrise d’oeuvre - lot 2 collège Uzerche - modernisation (221927205001972024110_71315200). [source](https://colibre.fr/marches/221927205001972024110_71315200)  
  **Predicted** If a French buyer's maîtrise d'œuvre contract naming a project is published in the DECP register, and that buyer has no works call with that name in the two years before, expect a works call from the same buyer whose title holds the project's distinctive words within 730 days. Window closes 2026-10-28.  
  **Happened** 2026-02-03, 463 days later: Conseil Départemental de la Corrèze, Modernisation du Collège Gaucelm Faidit à Uzerche (2025AFF054). [ted:76604-2026](https://ted.europa.eu/en/notice/-/detail/76604-2026)

Signals with no tender (false alarms): 2018-01-02 Direction Régionale de l'Environnement de l'Aménagement et du Logement Bretagne (dept 35) (130010002000172018110004062600_71420000); 2022-01-12 Département de la Drôme (dept 26) (22260001700016202104930000_71322000); 2024-01-03 SOC H L M UN Toit pour Tous (dept 30) (68020136500029202311113734_71221000).
Tenders with no signal (misses): [boamp:26-114988](https://www.boamp.fr/pages/avis/?q=idweb:26-114988) 2026-11-28; [boamp:26-115092](https://www.boamp.fr/pages/avis/?q=idweb:26-115092) 2026-11-28; [boamp:26-115112](https://www.boamp.fr/pages/avis/?q=idweb:26-115112) 2026-11-28.

Corpus: 4,720,359 notices (2,120,847 calls), 2017-01-01 to 2026-11-28; plus lab/corpus_extra/w4-precursors-fr-boamp-calls.jsonl (916463 tenders). Thresholds: lab/bench.py, top of file.
