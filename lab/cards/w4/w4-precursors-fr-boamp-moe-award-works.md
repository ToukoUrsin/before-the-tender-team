# PROVEN: France: award notice for a design contract (maîtrise d'œuvre) on BOAMP, then the works call with the same project name

**Idea.** When a French buyer publishes the award of a design contract (maîtrise d'œuvre) for a named project, the works call for that project follows within two years.
**Rule.** If a French buyer publishes on BOAMP an award notice for a maîtrise d'œuvre contract naming a project, and that buyer has no works call with that name in the two years before, expect a works call from the same buyer whose title holds the project's distinctive words within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** BOAMP, Bulletin officiel des annonces des marchés publics (open API boamp-datadila.opendatasoft.com, Licence Ouverte 2.0)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 20208 in the file, 15591 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 22%: 3433 of 15591 (95% interval 21% to 23%) |
| Baseline 1: same organisations, random days away from the signal's own window | 2.9% (organisation level; after the signal: 22%; n=14889) |
| Baseline 2: matched organisations without the signal | 0.1% (770 control organisations) |
| Same organisations, same length of time just before the signal | 1.2% |
| Lift over random days | 7.73 (95% interval 7.01 to 8.53) |
| Lift over matched organisations | 213.26 (95% interval 130.76 to 347.80) |
| Lead time (signal to tender) | median 358.0 days; middle half 236.0 to 489.0; 99% at least 30 days ahead (n=3433) |
| Real tenders in scope | 188030; caught 7176 (3.8%); missed 180854 |
| Of those in Viran's dataset | 82 in scope, 10 caught |

## What to tune: how specific the project name must be: 3 distinctive words (0.9), 2 or more (0.6), 1 or more (0.3); all of them must be in the tender title
Fewer false alarms: raise the confidence threshold: keep only the signals the source or the extraction is sure about. Fewer misses: lower the confidence threshold.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 0.9 | 13348 | 21% (2759) | 3.1% (5779 of 188030) | 8.47 |
| balanced | 0.6 | 15591 | 22% (3433) | 3.8% (7176 of 188030) | 7.73 |
| wide | 0.3 | 16377 | 23% (3720) | 4.2% (7895 of 188030) | 7.07 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 15591 scoreable signals (need 30)
- PASS **hit rate**: 22%, 95% interval 21% to 23% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 7.73 (95% interval 7.01 to 8.53) over a baseline of 2.9%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 213.26 (95% interval 130.76 to 347.80) over a baseline of 0.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 358.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-01-01: before 23% (2621 of 11369), after 19% (812 of 4222)

## Leakage
- Signals with any linked tender: 4092. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 9 (0.3%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 9.

## Out of time
- cut 2023-01-01: before 23% (2621 of 11369), after 19% (812 of 4222). Holds.

## Organisations
- 9208 organisations in the signals, 9144 found as buyers in the corpus (8909 exact name, 188 by name inside name, 47 by key words, 0 by national id); 64 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2019-03-22: Communauté Urbaine Caen la mer (dept 14), Marché de maîtrise d'oeuvre relatif au réaménagement de la zone d'activités du Martray à Giberville (19-44408). [source](https://www.boamp.fr/pages/avis/?q=idweb:19-44408)  
  **Predicted** If a French buyer publishes on BOAMP an award notice for a maîtrise d'œuvre contract naming a project, and that buyer has no works call with that name in the two years before, expect a works call from the same buyer whose title holds the project's distinctive words within 730 days. Window closes 2021-03-21.  
  **Happened** 2019-11-13, 236 days later: Communauté Urbaine Caen la mer (dept 14), Zone dactivités du Martray à Giberville  Réaménagement des voiries de la zone dactivités avec création dun carrefour giratoire sur le RD 230. [boamp:19-170542](https://www.boamp.fr/pages/avis/?q=idweb:19-170542)
- **Saw** 2020-04-17: SYNDICAT MIXTE DES TRANSPORTS URBAINS (dept 64), Mission d'ingénierie conseil et maîtrise d'oeuvre pour le suivi technique du funiculaire da la Gare de Pau (20-53984). [source](https://www.boamp.fr/pages/avis/?q=idweb:20-53984)  
  **Predicted** If a French buyer publishes on BOAMP an award notice for a maîtrise d'œuvre contract naming a project, and that buyer has no works call with that name in the two years before, expect a works call from the same buyer whose title holds the project's distinctive words within 730 days. Window closes 2022-04-17.  
  **Happened** 2020-08-26, 131 days later: SYNDICAT MIXTE DES TRANSPORTS URBAINS (dept 64), Travaux de Grande Inspection du funiculaire de la gare (gares, voie, viaduc). [boamp:20-105965](https://www.boamp.fr/pages/avis/?q=idweb:20-105965)
- **Saw** 2020-05-19: COMMUNE DE CHATENAY MALABRY (dept 92), Mission de maîtrise d'oeuvre pour les travaux de restauration du Clos/Couvert du Pavillon Colbert (20-65849). [source](https://www.boamp.fr/pages/avis/?q=idweb:20-65849)  
  **Predicted** If a French buyer publishes on BOAMP an award notice for a maîtrise d'œuvre contract naming a project, and that buyer has no works call with that name in the two years before, expect a works call from the same buyer whose title holds the project's distinctive words within 730 days. Window closes 2022-05-19.  
  **Happened** 2021-05-12, 358 days later: COMMUNE DE CHATENAY MALABRY (dept 92), Travaux de restauration du Clos-Couvert et mise en accessibilité du pavillon Colbert. [boamp:21-64575](https://www.boamp.fr/pages/avis/?q=idweb:21-64575)
- **Saw** 2022-03-03: Ville de Tours (dept 37), Concours de maîtrise d'oeuvre en vue de l'attribution du marché de maîtrise d'oeuvre pour la démolition et la reconstruction de l'élémentaire Claude Bernard (22-30657). [source](https://www.boamp.fr/pages/avis/?q=idweb:22-30657)  
  **Predicted** If a French buyer publishes on BOAMP an award notice for a maîtrise d'œuvre contract naming a project, and that buyer has no works call with that name in the two years before, expect a works call from the same buyer whose title holds the project's distinctive words within 730 days. Window closes 2024-03-02.  
  **Happened** 2023-07-05, 489 days later: Ville de Tours (dept 37), Travaux de Déconstruction et de Désamiantage de l'Ecole élémentaire Claude Bernard. [boamp:23-94629](https://www.boamp.fr/pages/avis/?q=idweb:23-94629)
- **Saw** 2022-07-30: Région Provence Alpes Côte d'Azur (dept 04), Concours restreint de maîtrise d'oeuvre pour la construction et l'aménagement d'un bâtiment des Archives Régionales à Bouc-Bel-Air (13320) (22-105402). [source](https://www.boamp.fr/pages/avis/?q=idweb:22-105402)  
  **Predicted** If a French buyer publishes on BOAMP an award notice for a maîtrise d'œuvre contract naming a project, and that buyer has no works call with that name in the two years before, expect a works call from the same buyer whose title holds the project's distinctive words within 730 days. Window closes 2024-07-29.  
  **Happened** 2024-04-08, 618 days later: Région Provence-Alpes-Côte d'Azur (dept 04), Construction du bâtiment des Archives régionales à Bouc-Bel-Air (13). [boamp:24-41312](https://www.boamp.fr/pages/avis/?q=idweb:24-41312)

Signals with no tender (false alarms): 2017-01-02 Sde Hp (dept 65) (17-153); 2019-09-25 Ets Public Foncier Local de l'Oise (dept 60) (19-145535); 2022-08-06 MAIRIE DE TROYES (dept 10) (22-108687).
Tenders with no signal (misses): [boamp:26-114988](https://www.boamp.fr/pages/avis/?q=idweb:26-114988) 2026-11-28; [boamp:26-115092](https://www.boamp.fr/pages/avis/?q=idweb:26-115092) 2026-11-28; [boamp:26-115112](https://www.boamp.fr/pages/avis/?q=idweb:26-115112) 2026-11-28.

Corpus: 4,720,359 notices (2,120,847 calls), 2017-01-01 to 2026-11-28; plus lab/corpus_extra/w4-precursors-fr-boamp-calls.jsonl (916463 tenders). Thresholds: lab/bench.py, top of file.
