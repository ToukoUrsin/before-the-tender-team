# PARTIAL: France: planned purchases of the State on APProch (projets-achats.marches-publics.gouv.fr)

**Idea.** When a ministry lists a planned purchase on APProch, the call for tenders follows on the State platform PLACE, and the APProch record itself later links to it.
**Rule.** If a planned purchase appears on APProch, expect a BOAMP call for tenders quoting the PLACE consultation number that the APProch record links to, within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** APProch, the French State's planned-purchases site (public GraphQL endpoint, no key)

**Verdict: PARTIAL.** fails: complete tender list (only matched tenders exist for this source: no baseline); fails: hit rate (1.6%, 95% interval 1.5% to 1.8% (lower end must reach 10%)); fails: holds after the cut date (cut 2025-02-15: before 2.0% (527 of 25897), after 0.7% (78 of 10947))

| | |
|---|---|
| Signals | 44346 in the file, 36844 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 1.6%: 605 of 36844 (95% interval 1.5% to 1.8%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | n/a (0 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | n/a |
| Placebo: the code in a notice on or before the signal date | 5 of 873 codes ever seen in a notice |
| Lead time (signal to tender) | median 64.0 days; middle half 25.0 to 138.0; 71% at least 30 days ahead (n=605) |
| Real tenders in scope | 17563; caught 86 (0.5%); missed 17477 |
| Of those in Viran's dataset | 61 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 42934 | 1.3% (568) | 0.4% (75 of 17563) | n/a |
| balanced | 365 | 36844 | 1.6% (605) | 0.5% (86 of 17563) | n/a |
| wide | 730 | 22904 | 2.7% (609) | 0.6% (99 of 17563) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- FAIL **complete tender list**: only matched tenders exist for this source: no baseline
- PASS **enough signals**: 36844 scoreable signals (need 30)
- FAIL **hit rate**: 1.6%, 95% interval 1.5% to 1.8% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 5 of 868 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **signal dates are public dates**: 44346 of 44346 dates are estimates; scored 1 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0.5% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 64.0 days (need 30)
- FAIL **holds after the cut date**: cut 2025-02-15: before 2.0% (527 of 25897), after 0.7% (78 of 10947)

## Leakage
- Signals with any linked tender: 868. Tender on or before the signal (and none after): 4. Same procedure as the signal: 0. Share not ahead: 0.5%.
- Hits inside 7 days: 29 (4.8%). Signals dated by an archive copy or an estimate: 44346. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 873; already in a notice on or before the signal date: 5; only ever in awards, direct awards or prior notices (no call): 5.

## Out of time
- cut 2025-02-15: before 2.0% (527 of 25897), after 0.7% (78 of 10947). Does not hold.

## Organisations
- 204 organisations in the signals, 172 found as buyers in the corpus (118 exact name, 31 by name inside name, 23 by key words, 0 by national id); 32 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-03-02: Ministères sociaux (santé, travail, jeunesse et sports) / Ministère des Affaires sociales, Mise à disposition de salles équipées pour l’organisation des épreuves orales des concours d’accès aux corps des inspecteurs du travail par le ministère du travail, de l’emploi et (PLACE2007895). [source](https://projets-achats.marches-publics.gouv.fr/project/24632)  
  **Predicted** If a planned purchase appears on APProch, expect a BOAMP call for tenders quoting the PLACE consultation number that the APProch record links to, within 365 days. Window closes 2023-03-02.  
  **Happened** 2022-05-05, 64 days later: Ministères santé, travail et sport, MISE A DISPOSITION DE SALLES EQUIPEES POUR L'ORGANISATION DES ÉPREUVES ORALES DES CONCOURS INTERNES, EXTERNES ET TROISIEME CONCOURS DU CORPS DES INSPECTEURS DU TRAVAIL - SESSION 2022. [boamp:22-63211](https://www.boamp.fr/pages/avis/?q=idweb:22-63211)
- **Saw** 2022-11-24: Ministère de l'Intérieur, Extension du Commissariat de police de Cenon par la construction de modulaires 2D et 3D (PLACE2137892). [source](https://projets-achats.marches-publics.gouv.fr/project/30091)  
  **Predicted** If a planned purchase appears on APProch, expect a BOAMP call for tenders quoting the PLACE consultation number that the APProch record links to, within 365 days. Window closes 2023-11-24.  
  **Happened** 2022-12-19, 25 days later: SGAMI Sud-Ouest, 2022-71-TX Marché de travaux d'extension du commissariat de police de Cenon par la construction de bâtiments modulaires 2D ou 3D. [boamp:22-167477](https://www.boamp.fr/pages/avis/?q=idweb:22-167477)
- **Saw** 2023-01-25: Ministère de la Justice, SAINT-BRIEUC MA - Fourniture et livraison des repas en détention (PLACE2377232). [source](https://projets-achats.marches-publics.gouv.fr/project/31048)  
  **Predicted** If a planned purchase appears on APProch, expect a BOAMP call for tenders quoting the PLACE consultation number that the APProch record links to, within 365 days. Window closes 2024-01-25.  
  **Happened** 2023-09-20, 238 days later: DIR INTERREGIONALE SCES PENITENTIAIRES, Accord-cadre pour la fourniture et livraison des repas à la Maison d'Arrêt de SAINT-BRIEUC. [boamp:23-129770](https://www.boamp.fr/pages/avis/?q=idweb:23-129770)
- **Saw** 2023-02-05: Ministère de la Transition écologique et solidaire - Ministère de la Cohésion des Territoires, Mission d'animation de déclinaisons régionales des plans nationaux d'actions (PNA) (PLACE2325414). [source](https://projets-achats.marches-publics.gouv.fr/project/31459)  
  **Predicted** If a planned purchase appears on APProch, expect a BOAMP call for tenders quoting the PLACE consultation number that the APProch record links to, within 365 days. Window closes 2024-02-05.  
  **Happened** 2023-06-23, 138 days later: DREAL de Corse, Mission d'animation des Plans Nationaux d'Actions (PNA) ou de leur déclinaison régionale. [boamp:23-86372](https://www.boamp.fr/pages/avis/?q=idweb:23-86372)
- **Saw** 2025-10-09: Ministère de l'Intérieur, Remplacement chaudière à l'EGM DECIZE (58) (PLACE2872692). [source](https://projets-achats.marches-publics.gouv.fr/project/59419)  
  **Predicted** If a planned purchase appears on APProch, expect a BOAMP call for tenders quoting the PLACE consultation number that the APProch record links to, within 365 days. Window closes 2026-10-09.  
  **Happened** 2025-10-21, 12 days later: SGAMI EST, La consultation a pour objet le remplacement d’une chaudière et mise en conformité d’une chaufferie à l’Escadron de Gendarmerie Mobile à DECIZE (58).. [boamp:25-117172](https://www.boamp.fr/pages/avis/?q=idweb:25-117172)

Signals with no tender (false alarms): 2022-02-22 Ministère des Armées (APPROCH19702); 2023-02-22 VILLE DE PARIS (APPROCH32098); 2025-02-12 Ministère des Armées (APPROCH47599).
Tenders with no signal (misses): [ted:824757-2026](https://ted.europa.eu/en/notice/-/detail/824757-2026) 2026-11-27; [ted:825816-2026](https://ted.europa.eu/en/notice/-/detail/825816-2026) 2026-11-27; [ted:826032-2026](https://ted.europa.eu/en/notice/-/detail/826032-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-28; plus lab/corpus_extra/w4pe-fr-boamp-place.jsonl (12969 tenders). Thresholds: lab/bench.py, top of file.
