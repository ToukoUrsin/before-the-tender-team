# PARTIAL: France: planned purchases of the State on APProch (projets-achats.marches-publics.gouv.fr): design and engineering services (CPV 71)

**Idea.** When a ministry lists a planned purchase on APProch, the call for tenders follows on the State platform PLACE, and the APProch record itself later links to it.
**Rule.** If a planned purchase appears on APProch, expect a BOAMP call for tenders quoting the PLACE consultation number that the APProch record links to, within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** APProch, the French State's planned-purchases site (public GraphQL endpoint, no key)

**Verdict: PARTIAL.** fails: complete tender list (only matched tenders exist for this source: no baseline); fails: hit rate (3.6%, 95% interval 3.0% to 4.3% (lower end must reach 10%))

| | |
|---|---|
| Signals | 3870 in the file, 3173 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 3.6%: 114 of 3173 (95% interval 3.0% to 4.3%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | n/a (0 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | n/a |
| Placebo: the code in a notice on or before the signal date | 0 of 157 codes ever seen in a notice |
| Lead time (signal to tender) | median 59.0 days; middle half 23.0 to 117.0; 67% at least 30 days ahead (n=114) |
| Real tenders in scope | 8145; caught 18 (0.2%); missed 8127 |
| Of those in Viran's dataset | 30 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 3670 | 3.0% (109) | 0.2% (14 of 8145) | n/a |
| balanced | 365 | 3173 | 3.6% (114) | 0.2% (18 of 8145) | n/a |
| wide | 730 | 2314 | 4.4% (102) | 0.2% (18 of 8145) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- FAIL **complete tender list**: only matched tenders exist for this source: no baseline
- PASS **enough signals**: 3173 scoreable signals (need 30)
- FAIL **hit rate**: 3.6%, 95% interval 3.0% to 4.3% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 156 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **signal dates are public dates**: 3870 of 3870 dates are estimates; scored 1 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 59.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-09-13: before 3.8% (85 of 2221), after 3.0% (29 of 952)

## Leakage
- Signals with any linked tender: 156. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 6 (5.3%). Signals dated by an archive copy or an estimate: 3870. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 157; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 1.

## Out of time
- cut 2024-09-13: before 3.8% (85 of 2221), after 3.0% (29 of 952). Holds.

## Organisations
- 62 organisations in the signals, 53 found as buyers in the corpus (36 exact name, 11 by name inside name, 6 by key words, 0 by national id); 9 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-02-22: Ministères de l'Économie, des Finances et de la Relance, Modernisation et extension d'un Datacenter de la DGDDI à Toulouse - MOE (PLACE2008002). [source](https://projets-achats.marches-publics.gouv.fr/project/23014)  
  **Predicted** If a planned purchase appears on APProch, expect a BOAMP call for tenders quoting the PLACE consultation number that the APProch record links to, within 365 days. Window closes 2023-02-22.  
  **Happened** 2022-04-22, 59 days later: Antenne immo safi gim, Mission de maîtrise d'oeuvre pour l'opération d'extension et de rénovation d'un datacentre à la Direction Nationale des Statistiques et du Commerce Extérieur (DNSCE).. [boamp:22-56866](https://www.boamp.fr/pages/avis/?q=idweb:22-56866)
- **Saw** 2022-04-16: Ministère de la Transition écologique et solidaire - Ministère de la Cohésion des Territoires, Missions G2 (G2AVP et G2PRO) y compris la réalisation des reconnaissances géotechniques et G4 et G5 des opérations d'amélioration de l’itinéraire Lyon - Saint-Étienne (PLACE2137652). [source](https://projets-achats.marches-publics.gouv.fr/project/28610)  
  **Predicted** If a planned purchase appears on APProch, expect a BOAMP call for tenders quoting the PLACE consultation number that the APProch record links to, within 365 days. Window closes 2023-04-16.  
  **Happened** 2022-12-24, 252 days later: DIR INTERDEP ROUTES CENTRE EST, Accord-cadre relatif à la réalisation de certaines missions géotechniques relatives aux opérations d'amélioration de l'itinéraire Lyon Saint-Étienne. [boamp:22-169429](https://www.boamp.fr/pages/avis/?q=idweb:22-169429)
- **Saw** 2022-11-04: Ministère de la Transition écologique et solidaire - Ministère de la Cohésion des Territoires, Marché de maitrise d’œuvre rocade de Gap - Section Centrale - tronçon Aurouze/Varsie (PLACE2240602). [source](https://projets-achats.marches-publics.gouv.fr/project/29996)  
  **Predicted** If a planned purchase appears on APProch, expect a BOAMP call for tenders quoting the PLACE consultation number that the APProch record links to, within 365 days. Window closes 2023-11-04.  
  **Happened** 2023-03-01, 117 days later: DREAL PACA, Mission de maîtrise d'oeuvre relative à la réalisation des travaux de la rocade de Gap-section centrale-Val de Bonne-Aurouze/Varsie. [boamp:23-27018](https://www.boamp.fr/pages/avis/?q=idweb:23-27018)
- **Saw** 2023-02-10: Ministère de l'Intérieur, Marché AMO programmiste pour implantation d'une 4ème UIISC en zone Sud-Ouest (PLACE2223092). [source](https://projets-achats.marches-publics.gouv.fr/project/31630)  
  **Predicted** If a planned purchase appears on APProch, expect a BOAMP call for tenders quoting the PLACE consultation number that the APProch record links to, within 365 days. Window closes 2024-02-10.  
  **Happened** 2023-02-23, 13 days later: SGAMI Sud-Ouest, 2023-03-FCS AMO pour la rédaction du programme dans le cadre de l'implantation d'une 4ème UIISC en Zone Sud-Ouest. [boamp:23-25722](https://www.boamp.fr/pages/avis/?q=idweb:23-25722)
- **Saw** 2024-03-27: Ministère de l'Intérieur, Contrôleur Technique - Construction d’un CRA en Côte d’Or (PLACE2525611). [source](https://projets-achats.marches-publics.gouv.fr/project/42916)  
  **Predicted** If a planned purchase appears on APProch, expect a BOAMP call for tenders quoting the PLACE consultation number that the APProch record links to, within 365 days. Window closes 2025-03-27.  
  **Happened** 2024-04-19, 23 days later: Secrétariat Général pour l'Administration du Ministère de l'Intérieur (SGAMI) EST
Espace Riberpray - Rue Belle Isle
BP 51064
57036 METZ CEDEX 01, La consultation a pour objet de fixer le cadre de l'intervention du contrôleur technique pour le futur Centre de Rétention Administrative (CRA) en Côte d'Or (21).. [boamp:24-46676](https://www.boamp.fr/pages/avis/?q=idweb:24-46676)

Signals with no tender (false alarms): 2022-02-22 Ministères de l'Économie, des Finances et de la Relance (APPROCH19809); 2023-03-11 Ministère de la Transition écologique et solidaire - Ministère de la Cohésion des Territoires (APPROCH32872); 2024-06-21 Ministère de la Transition écologique et solidaire - Ministère de la Cohésion des Territoires (APPROCH44472).
Tenders with no signal (misses): [ted:826068-2026](https://ted.europa.eu/en/notice/-/detail/826068-2026) 2026-11-27; [ted:826625-2026](https://ted.europa.eu/en/notice/-/detail/826625-2026) 2026-11-27; [ted:827043-2026](https://ted.europa.eu/en/notice/-/detail/827043-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-28; plus lab/corpus_extra/w4pe-fr-boamp-place.jsonl (12969 tenders). Thresholds: lab/bench.py, top of file.
