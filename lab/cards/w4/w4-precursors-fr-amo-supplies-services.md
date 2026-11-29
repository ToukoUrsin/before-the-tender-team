# DEAD: France: owner's assistant (AMO), procurement assistance or master-plan contract in the register, then the supply or service call it prepares

**Idea.** A buyer hires an owner's assistant or a procurement adviser for a named purchase (software, vehicles, equipment, insurance, catering); the supply or service call follows.
**Rule.** If a French buyer's AMO, procurement-assistance, master-plan or advisory (CPV 79418000, 71241000, 71242000, 71541000, 72224000) contract naming a project is published in the DECP register, expect a supply or non-advisory service call from the same buyer whose title holds the project's distinctive words within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** DECP, données essentielles de la commande publique (consolidated tabular file, data.gouv.fr, Licence Ouverte 2.0)

**Verdict: DEAD.** almost never followed by a tender: 3.2% of 14537, interval tops out at 3.5%

| | |
|---|---|
| Signals | 23575 in the file, 14537 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 3.2%: 469 of 14537 (95% interval 2.9% to 3.5%) |
| Baseline 1: same organisations, random days away from the signal's own window | 1.6% (organisation level; after the signal: 3.2%; n=13957) |
| Baseline 2: matched organisations without the signal | 0.2% (1299 control organisations) |
| Same organisations, same length of time just before the signal | 3.2% |
| Lift over random days | 2.03 (95% interval 1.73 to 2.39) |
| Lift over matched organisations | 15.81 (95% interval 10.92 to 22.89) |
| Lead time (signal to tender) | median 298.0 days; middle half 143.0 to 471.0; 96% at least 30 days ahead (n=469) |
| Real tenders in scope | 389592; caught 987 (0.2%); missed 388605 |
| Of those in Viran's dataset | 450 in scope, 12 caught |

## What to tune: how specific the project name must be: 3 distinctive words (0.9), 2 or more (0.6), 1 or more (0.3); all of them must be in the tender title
Fewer false alarms: raise the confidence threshold: keep only the signals the source or the extraction is sure about. Fewer misses: lower the confidence threshold.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 0.9 | 12246 | 2.4% (291) | 0.1% (598 of 389592) | 1.95 |
| balanced | 0.6 | 14537 | 3.2% (469) | 0.2% (987 of 389592) | 2.03 |
| wide | 0.3 | 15432 | 4.3% (662) | 0.4% (1621 of 389592) | 1.95 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 14537 scoreable signals (need 30)
- FAIL **hit rate**: 3.2%, 95% interval 2.9% to 3.5% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.03 (95% interval 1.73 to 2.39) over a baseline of 1.6%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 15.81 (95% interval 10.92 to 22.89) over a baseline of 0.2%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 729 of 23575 dates are estimates; scored 0 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 298.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-01-01: before 3.2% (229 of 7132), after 3.2% (240 of 7405)

## Leakage
- Signals with any linked tender: 858. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 4 (0.9%). Signals dated by an archive copy or an estimate: 729. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-01-01: before 3.2% (229 of 7132), after 3.2% (240 of 7405). Holds.

## Organisations
- 5222 organisations in the signals, 5078 found as buyers in the corpus (1224 exact name, 282 by name inside name, 70 by key words, 3502 by national id); 144 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2020-11-06: Batigere GIE (dept 57), Mission de conseil et d’assistance à maîtrise d’ouvrage pour l’acquisition d’une solution numérique à destination des services administratifs et financiers (4805578910001120200977931700_79419000). [source](https://colibre.fr/marches/4805578910001120200977931700_79419000)  
  **Predicted** If a French buyer's AMO, procurement-assistance, master-plan or advisory (CPV 79418000, 71241000, 71242000, 71541000, 72224000) contract naming a project is published in the DECP register, expect a supply or non-advisory service call from the same buyer whose title holds the project's distinctive words within 730 days. Window closes 2022-11-06.  
  **Happened** 2021-03-29, 143 days later: GIE Amphithéâtre, Intégration, développement et maintenance d'une solution numérique à destination des services administratifs et financiers — projet Safin. [ted:155009-2021](https://ted.europa.eu/en/notice/-/detail/155009-2021)
- **Saw** 2021-03-29: Commune de Garons (Mairie) (dept 30), MARCHE D’ASSISTANCE A MAITRISE D’OUVRAGE POUR LA CONSTRUCTION D’UN GROUPE SCOLAIRE A GARONS (2130012580001020210300_71241000). [source](https://colibre.fr/marches/2130012580001020210300_71241000)  
  **Predicted** If a French buyer's AMO, procurement-assistance, master-plan or advisory (CPV 79418000, 71241000, 71242000, 71541000, 72224000) contract naming a project is published in the DECP register, expect a supply or non-advisory service call from the same buyer whose title holds the project's distinctive words within 730 days. Window closes 2023-03-29.  
  **Happened** 2022-12-23, 634 days later: commune de Garons, construction D'Un Groupe Scolaire A Garons. [ted:714007-2022](https://ted.europa.eu/en/notice/-/detail/714007-2022)
- **Saw** 2023-10-24: Université Clermont Auvergne (dept 63), Op 1070 - Assistance et conseil à la rédaction d’un dossier de labellisation, à la mise en place d’un assistant technique à maitrise d’ouvrage et au suivi du marché global de performance de la restructuration et l’extens (1300280610001320232023S2147500_71310000). [source](https://colibre.fr/marches/1300280610001320232023S2147500_71310000)  
  **Predicted** If a French buyer's AMO, procurement-assistance, master-plan or advisory (CPV 79418000, 71241000, 71242000, 71541000, 72224000) contract naming a project is published in the DECP register, expect a supply or non-advisory service call from the same buyer whose title holds the project's distinctive words within 730 days. Window closes 2025-10-23.  
  **Happened** 2025-02-06, 471 days later: Université Clermont Auvergne, Op 1070 - Marché Global de Performances pour la réhabilitation extension du site Gergovia.. [ted:81084-2025](https://ted.europa.eu/en/notice/-/detail/81084-2025)
- **Saw** 2024-05-06: CC Val de Saône Centre (Visionis 7) (dept 01), Assistance à maîtrise d’ouvrage pour l’opération d’aménagement du parc d’activité économique VISIONIS 7 (2000701180015924-1017311-1_71241000). [source](https://colibre.fr/marches/2000701180015924-1017311-1_71241000)  
  **Predicted** If a French buyer's AMO, procurement-assistance, master-plan or advisory (CPV 79418000, 71241000, 71242000, 71541000, 72224000) contract naming a project is published in the DECP register, expect a supply or non-advisory service call from the same buyer whose title holds the project's distinctive words within 730 days. Window closes 2026-05-06.  
  **Happened** 2025-02-28, 298 days later: Communauté de Communes Val de Saône Centre, Etudes réglementaires et permis d'aménager pour la création du parc d'activités Visionis 7. [ted:133340-2025](https://ted.europa.eu/en/notice/-/detail/133340-2025)
- **Saw** 2024-07-31: Office Public de l'Habitat du Département du Doubs (Habitat 25) (dept 25), Elaboration du Schéma Directeur du Système d’Information d’Habitat 25 (272500018000102024ZXPHH0000000_72246000). [source](https://colibre.fr/marches/272500018000102024zxphh0000000_72246000)  
  **Predicted** If a French buyer's AMO, procurement-assistance, master-plan or advisory (CPV 79418000, 71241000, 71242000, 71541000, 72224000) contract naming a project is published in the DECP register, expect a supply or non-advisory service call from the same buyer whose title holds the project's distinctive words within 730 days. Window closes 2026-07-31.  
  **Happened** 2024-10-01, 62 days later: Habitat 25 - Office Public de l'Habitat du Département du Doubs (25) (dept 25), Evolution de l'infrastructure du système d'information. [boamp:24-110890](https://www.boamp.fr/pages/avis/?q=idweb:24-110890)

Signals with no tender (false alarms): 2018-03-02 Direction Générale de l'Aviation Civile (dept 75) (1200640190007420182018S1917800_71300000); 2022-02-15 Assemblee Nationale (dept 75) (1100000150001320222022S0222500_71318000); 2024-01-26 Commune de Balaruc-les-Bains (Mairie) (dept 34) (2134002370001120240126083900_79311100).
Tenders with no signal (misses): [boamp:26-114920](https://www.boamp.fr/pages/avis/?q=idweb:26-114920) 2026-11-28; [boamp:26-114921](https://www.boamp.fr/pages/avis/?q=idweb:26-114921) 2026-11-28; [boamp:26-114923](https://www.boamp.fr/pages/avis/?q=idweb:26-114923) 2026-11-28.

Corpus: 4,720,359 notices (2,120,847 calls), 2017-01-01 to 2026-11-28; plus lab/corpus_extra/w4-precursors-fr-boamp-calls.jsonl (916463 tenders). Thresholds: lab/bench.py, top of file.
