# PARTIAL: France: planned purchases of the State on APProch (projets-achats.marches-publics.gouv.fr): construction works

**Idea.** When a ministry lists a planned purchase on APProch, the call for tenders follows on the State platform PLACE, and the APProch record itself later links to it.
**Rule.** If a planned purchase appears on APProch, expect a BOAMP call for tenders quoting the PLACE consultation number that the APProch record links to, within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** APProch, the French State's planned-purchases site (public GraphQL endpoint, no key)

**Verdict: PARTIAL.** fails: complete tender list (only matched tenders exist for this source: no baseline); fails: hit rate (1.5%, 95% interval 1.3% to 1.8% (lower end must reach 10%))

| | |
|---|---|
| Signals | 10586 in the file, 8417 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 1.5%: 126 of 8417 (95% interval 1.3% to 1.8%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | n/a (0 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | n/a |
| Placebo: the code in a notice on or before the signal date | 2 of 187 codes ever seen in a notice |
| Lead time (signal to tender) | median 48.0 days; middle half 19.2 to 126.5; 65% at least 30 days ahead (n=126) |
| Real tenders in scope | 12770; caught 9 (0.1%); missed 12761 |
| Of those in Viran's dataset | 38 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 10123 | 1.2% (127) | 0.1% (8 of 12770) | n/a |
| balanced | 365 | 8417 | 1.5% (126) | 0.1% (9 of 12770) | n/a |
| wide | 730 | 5358 | 2.1% (114) | 0.1% (10 of 12770) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- FAIL **complete tender list**: only matched tenders exist for this source: no baseline
- PASS **enough signals**: 8417 scoreable signals (need 30)
- FAIL **hit rate**: 1.5%, 95% interval 1.3% to 1.8% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 2 of 187 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **signal dates are public dates**: 10586 of 10586 dates are estimates; scored 1 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 1.1% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 48.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-02-12: before 1.6% (101 of 6160), after 1.1% (25 of 2257)

## Leakage
- Signals with any linked tender: 187. Tender on or before the signal (and none after): 2. Same procedure as the signal: 0. Share not ahead: 1.1%.
- Hits inside 7 days: 10 (7.9%). Signals dated by an archive copy or an estimate: 10586. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 187; already in a notice on or before the signal date: 2; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2025-02-12: before 1.6% (101 of 6160), after 1.1% (25 of 2257). Holds.

## Organisations
- 97 organisations in the signals, 82 found as buyers in the corpus (52 exact name, 18 by name inside name, 12 by key words, 0 by national id); 15 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-03-09: Ministère de l'Intérieur, Travaux réhabilitation bâtiment J11 - Extension du Commissariat HP de Nancy (54) (PLACE2111891). [source](https://projets-achats.marches-publics.gouv.fr/project/25068)  
  **Predicted** If a planned purchase appears on APProch, expect a BOAMP call for tenders quoting the PLACE consultation number that the APProch record links to, within 365 days. Window closes 2023-03-09.  
  **Happened** 2022-10-14, 219 days later: Sgap Est, 2022SGAMI57027 - Réhabilitation du bâtiment J11 hôtel de police de Nancy. [boamp:22-138418](https://www.boamp.fr/pages/avis/?q=idweb:22-138418)
- **Saw** 2023-04-14: Ministère de l'Intérieur, Remplacement des conduites d’évacuation et d’alimentation en eau d’un immeuble de résidents Caserne Ganeval à STRASBOURG (67) (PLACE2366374). [source](https://projets-achats.marches-publics.gouv.fr/project/33634)  
  **Predicted** If a planned purchase appears on APProch, expect a BOAMP call for tenders quoting the PLACE consultation number that the APProch record links to, within 365 days. Window closes 2024-04-13.  
  **Happened** 2023-08-17, 125 days later: SGAMI Est DAGF BCP, Remplacement des conduites d'évacuation et d'alimentation en eau d'un immeuble de résidents Caserne Ganeval à STRASBOURG (67). [boamp:23-115974](https://www.boamp.fr/pages/avis/?q=idweb:23-115974)
- **Saw** 2023-08-12: Ministère de l'Intérieur, CREATION ATELIER POIDS LOURD EGM SELESTAT (PLACE2369254). [source](https://projets-achats.marches-publics.gouv.fr/project/35532)  
  **Predicted** If a planned purchase appears on APProch, expect a BOAMP call for tenders quoting the PLACE consultation number that the APProch record links to, within 365 days. Window closes 2024-08-11.  
  **Happened** 2023-09-29, 48 days later: SGAMI Est DAGF BCP, Création d'un atelier poids lourd à l'Escadron de Gendarmerie Mobile de SELESTAT (67). [boamp:23-135927](https://www.boamp.fr/pages/avis/?q=idweb:23-135927)
- **Saw** 2024-07-09: Ministère de l'Intérieur, SGAMI33-2024-42-TX Création de locaux d’attente pour les personnes RVDS et ESI sur le site de la SIPAF à HENDAYE (64) (PLACE2586409). [source](https://projets-achats.marches-publics.gouv.fr/project/44890)  
  **Predicted** If a planned purchase appears on APProch, expect a BOAMP call for tenders quoting the PLACE consultation number that the APProch record links to, within 365 days. Window closes 2025-07-09.  
  **Happened** 2024-07-17, 8 days later: SGAMI SUD OUEST, La présente consultation est un marché de travaux de Création de locaux d'attente pour les RVDS et pour les ESI à la SIPAF Hendaye (64).. [boamp:24-84418](https://www.boamp.fr/pages/avis/?q=idweb:24-84418)
- **Saw** 2025-06-15: Ministère de l'Intérieur, Brest (29) - Création d'un atelier auto mutualisé à la caserne GN Buquet (PLACE2803303). [source](https://projets-achats.marches-publics.gouv.fr/project/58407)  
  **Predicted** If a planned purchase appears on APProch, expect a BOAMP call for tenders quoting the PLACE consultation number that the APProch record links to, within 365 days. Window closes 2026-06-15.  
  **Happened** 2025-07-04, 19 days later: SGAMI Ouest, SGAMIO_Brest29_Tvx_GN_Buquet. [boamp:25-76124](https://www.boamp.fr/pages/avis/?q=idweb:25-76124)

Signals with no tender (false alarms): 2022-02-22 Ministères de l'Économie, des Finances et de la Relance (APPROCH19733); 2023-04-19 Ministère des Armées (APPROCH34186); 2025-01-29 Ministères de l'Économie, des Finances et de la Relance (APPROCH46625).
Tenders with no signal (misses): [ted:824757-2026](https://ted.europa.eu/en/notice/-/detail/824757-2026) 2026-11-27; [ted:826032-2026](https://ted.europa.eu/en/notice/-/detail/826032-2026) 2026-11-27; [ted:826068-2026](https://ted.europa.eu/en/notice/-/detail/826068-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-28; plus lab/corpus_extra/w4pe-fr-boamp-place.jsonl (12969 tenders). Thresholds: lab/bench.py, top of file.
