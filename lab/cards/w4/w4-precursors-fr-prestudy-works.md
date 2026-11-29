# DEAD: France: programming or feasibility study, operation management or delegated-owner contract in the register, then the works call

**Idea.** A feasibility study, a programming mission, a 'conduite d'opération' or an owner's mandate for a named project is bought before the works.
**Rule.** If a French buyer's feasibility study, programming mission, operation-management or owner's-mandate contract naming a project is published in the DECP register, expect a works call from the same buyer whose title holds the project's distinctive words within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** DECP, données essentielles de la commande publique (consolidated tabular file, data.gouv.fr, Licence Ouverte 2.0)

**Verdict: DEAD.** almost never followed by a tender: 3.1% of 2288, interval tops out at 3.9%

| | |
|---|---|
| Signals | 3693 in the file, 2288 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 3.1%: 70 of 2288 (95% interval 2.4% to 3.9%) |
| Baseline 1: same organisations, random days away from the signal's own window | 1.5% (organisation level; after the signal: 3.1%; n=2288) |
| Baseline 2: matched organisations without the signal | 0.1% (1041 control organisations) |
| Same organisations, same length of time just before the signal | 0.6% |
| Lift over random days | 2.03 (95% interval 1.36 to 3.04) |
| Lift over matched organisations | 18.08 (95% interval 6.53 to 50.03) |
| Lead time (signal to tender) | median 392.0 days; middle half 202.8 to 577.5; 93% at least 30 days ahead (n=70) |
| Real tenders in scope | 93228; caught 166 (0.2%); missed 93062 |
| Of those in Viran's dataset | 60 in scope, 0 caught |

## What to tune: how specific the project name must be: 3 distinctive words (0.9), 2 or more (0.6), 1 or more (0.3); all of them must be in the tender title
Fewer false alarms: raise the confidence threshold: keep only the signals the source or the extraction is sure about. Fewer misses: lower the confidence threshold.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 0.9 | 1916 | 2.4% (45) | 0.1% (113 of 93228) | 2.26 |
| balanced | 0.6 | 2288 | 3.1% (70) | 0.2% (166 of 93228) | 2.03 |
| wide | 0.3 | 2444 | 3.6% (88) | 0.2% (224 of 93228) | 1.94 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 2288 scoreable signals (need 30)
- FAIL **hit rate**: 3.1%, 95% interval 2.4% to 3.9% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.03 (95% interval 1.36 to 3.04) over a baseline of 1.5%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 18.08 (95% interval 6.53 to 50.03) over a baseline of 0.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 100 of 3693 dates are estimates; scored 0 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 392.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-01-01: before 3.3% (38 of 1160), after 2.8% (32 of 1128)

## Leakage
- Signals with any linked tender: 106. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (1.4%). Signals dated by an archive copy or an estimate: 100. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-01-01: before 3.3% (38 of 1160), after 2.8% (32 of 1128). Holds.

## Organisations
- 1722 organisations in the signals, 1696 found as buyers in the corpus (380 exact name, 61 by name inside name, 8 by key words, 1247 by national id); 26 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2018-12-19: Centre des Monuments Nationaux (Hôtel Bethune-Sully) (dept 75), Mission de programmiste dans le cadre de l’opération de restauration et d’aménagements du château de Villers-Cotterêts (1800460130001720182018S1871500_71000000). [source](https://colibre.fr/marches/1800460130001720182018S1871500_71000000)  
  **Predicted** If a French buyer's feasibility study, programming mission, operation-management or owner's-mandate contract naming a project is published in the DECP register, expect a works call from the same buyer whose title holds the project's distinctive words within 730 days. Window closes 2020-12-18.  
  **Happened** 2019-07-06, 199 days later: Centre des monuments nationaux (dept 02), accords-cadres de travaux pour la mise en se?curité, la mise hors d'eau et les travaux d'urgence de structure du château de villers-cotterêts. [boamp:19-103093](https://www.boamp.fr/pages/avis/?q=idweb:19-103093)
- **Saw** 2020-01-20: Chambre de Commerce et d'Industrie de Région Auvergne-Rhône-Alpes (Ccit du Puy-de-Dome - Siege) (dept 63), Le présent marché a pour objet une mission de conduite d’opération dans le cadre de la construction du futur siège de la CCIT Puy-de-Dôme Clermont Auvergne Métropole. (1300226920031820202019S2705300_71520000). [source](https://colibre.fr/marches/1300226920031820202019S2705300_71520000)  
  **Predicted** If a French buyer's feasibility study, programming mission, operation-management or owner's-mandate contract naming a project is published in the DECP register, expect a works call from the same buyer whose title holds the project's distinctive words within 730 days. Window closes 2022-01-19.  
  **Happened** 2021-02-15, 392 days later: CCIT du Puy-de-Dôme, Marché global de performance pour la construction du nouveau siège de la CCI Puy-de-Dôme Clermont Auvergne Métropole. [ted:76132-2021](https://ted.europa.eu/en/notice/-/detail/76132-2021)
- **Saw** 2020-07-08: Département de la Charente (dept 16), Etude de faisabilité pour la rénovation des salles de science dans divers collèges du Département. (221600018000162020200020300_71241000). [source](https://colibre.fr/marches/221600018000162020200020300_71241000)  
  **Predicted** If a French buyer's feasibility study, programming mission, operation-management or owner's-mandate contract naming a project is published in the DECP register, expect a works call from the same buyer whose title holds the project's distinctive words within 730 days. Window closes 2022-07-08.  
  **Happened** 2022-05-09, 670 days later: Département de la Charente (dept 16), rénovation des salles de sciences dans les collèges de gond-pontouvre, chabanais et villefagnan. [boamp:22-65294](https://www.boamp.fr/pages/avis/?q=idweb:22-65294)
- **Saw** 2021-01-11: Grand Paris Habitat (dept 75), CDCH-DP4-PA-2019-03-ÉTUDE DE FAISABILITÉ TECHNIQUE DÉMOLITION DE LA DALLE DES GRAVIERS (808776355000142019OLNHDU7ZYT00_71621000). [source](https://colibre.fr/marches/808776355000142019OlnHDu7zYT00_71621000)  
  **Predicted** If a French buyer's feasibility study, programming mission, operation-management or owner's-mandate contract naming a project is published in the DECP register, expect a works call from the same buyer whose title holds the project's distinctive words within 730 days. Window closes 2023-01-11.  
  **Happened** 2022-08-10, 576 days later: Groupe CDC Habitat - GIE GRAND PARIS HABITAT, Réhabilitation/résidentialisation de 270 logements collectifs Démolition partielle dalle et restructuration locaux RDC à Villeneuve Saint Georges (94) - résidence les Graviers. [ted:436211-2022](https://ted.europa.eu/en/notice/-/detail/436211-2022)
- **Saw** 2024-02-13: Commune de Metz (Mairie) (dept 57), MISSION PROGRAMMISTE - RECONSTRUCTION DE LA MEDIATHEQUE DE BORNY (21570463600012202423079_71241000). [source](https://colibre.fr/marches/21570463600012202423079_71241000)  
  **Predicted** If a French buyer's feasibility study, programming mission, operation-management or owner's-mandate contract naming a project is published in the DECP register, expect a works call from the same buyer whose title holds the project's distinctive words within 730 days. Window closes 2026-02-12.  
  **Happened** 2024-04-26, 73 days later: Mairie de Metz (dept 57), Reconstruction de la médiathèque Jean Macé Metz - Borny. [boamp:24-49541](https://www.boamp.fr/pages/avis/?q=idweb:24-49541)

Signals with no tender (false alarms): 2018-08-14 Chambre de Commerce et d'Industrie Territoriale de la Marne en Champagne (dept 51) (1300228330006020182018S8001000_79933000); 2022-01-19 Commune de Saint Flour (Mairie) (dept 15) (21150187900012202191GQJYS4HC00_79311000); 2023-12-18 Etab Public Aménagement Euromediterranee (dept 13) (4041322920002420232024S0013400_71241000).
Tenders with no signal (misses): [boamp:26-115092](https://www.boamp.fr/pages/avis/?q=idweb:26-115092) 2026-11-28; [boamp:26-115112](https://www.boamp.fr/pages/avis/?q=idweb:26-115112) 2026-11-28; [ted:824757-2026](https://ted.europa.eu/en/notice/-/detail/824757-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2017-01-01 to 2026-11-28; plus lab/corpus_extra/w4-precursors-fr-boamp-calls.jsonl (916463 tenders). Thresholds: lab/bench.py, top of file.
