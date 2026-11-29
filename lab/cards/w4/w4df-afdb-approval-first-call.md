# PARTIAL: AfDB: project approved, then the first invitation for bids or specific procurement notice AfDB links to the project

**Idea.** The African Development Bank lists, inside each project record of its open IATI files, the procurement notices of that project. The approval date is in the same record.
**Rule.** If AfDB approves a project, expect an invitation for bids or specific procurement notice that AfDB itself links to that project id (document link in the project record of its IATI file) within 730 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** AfDB IATI activity files

**Verdict: PARTIAL.** fails: complete tender list (only matched tenders exist for this source: no baseline); fails: hit rate (10%, 95% interval 8.2% to 12% (lower end must reach 10%))

| | |
|---|---|
| Signals | 1103 in the file, 788 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 10%: 80 of 788 (95% interval 8.2% to 12%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | n/a (0 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | n/a |
| Placebo: the code in a notice on or before the signal date | 33 of 406 codes ever seen in a notice |
| Lead time (signal to tender) | median 347.5 days; middle half 212.5 to 533.0; 99% at least 30 days ahead (n=80) |
| Real tenders in scope | 0; caught 0 (n/a); missed 0 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 937 | 5.1% (48) | n/a (0 of 0) | n/a |
| balanced | 730 | 788 | 10% (80) | n/a (0 of 0) | n/a |
| wide | 1095 | 634 | 15% (94) | n/a (0 of 0) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- FAIL **complete tender list**: only matched tenders exist for this source: no baseline
- PASS **enough signals**: 788 scoreable signals (need 30)
- FAIL **hit rate**: 10%, 95% interval 8.2% to 12% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 13 of 161 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 6.2% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 347.5 days (need 30)
- PASS **holds after the cut date**: cut 2023-04-06: before 12% (64 of 551), after 6.8% (16 of 237)

## Leakage
- Signals with any linked tender: 161. Tender on or before the signal (and none after): 10. Same procedure as the signal: 0. Share not ahead: 6.2%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 406; already in a notice on or before the signal date: 33; only ever in awards, direct awards or prior notices (no call): 245.

## Out of time
- cut 2023-04-06: before 12% (64 of 551), after 6.8% (16 of 237). Holds.

## Organisations
- 1103 organisations in the signals, 0 found as buyers in the corpus (0 exact name, 0 by name inside name, 0 by key words, 0 by national id); 1103 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2019-07-17: AfDB project P-SL-AA0-019, AfDB approves Sierra Leone - Agribusiness and Rice Value Chain Support Project (SLARiS) (other) (P-SL-AA0-019). [source](https://mapafrica.afdb.org/en/projects/46002-P-SL-AA0-019)  
  **Predicted** If AfDB approves a project, expect an invitation for bids or specific procurement notice that AfDB itself links to that project id (document link in the project record of its IATI file) within 730 days. Window closes 2021-07-16.  
  **Happened** 2020-06-25, 344 days later: AfDB project P-SL-AA0-019, finalised_specific_procurement_notice_-_procurement_of_vehicles_and_motorcycles.pdf. [afdb:94a7178fc4e18971](https://www.afdb.org/sites/default/files/documents/project-related-procurement/finalised_specific_procurement_notice_-_procurement_of_vehicles_and_motorcycles.pdf)
- **Saw** 2021-01-25: AfDB project P-CF-AA0-010, AfDB approves Central African Republic - Resilience, Food and Nutrition Security Support Project in Kemo and Ouaka Prefectures (PARSANKO) (other) (P-CF-AA0-010). [source](https://mapafrica.afdb.org/en/projects/46002-P-CF-AA0-010)  
  **Predicted** If AfDB approves a project, expect an invitation for bids or specific procurement notice that AfDB itself links to that project id (document link in the project record of its IATI file) within 730 days. Window closes 2023-01-25.  
  **Happened** 2022-11-16, 660 days later: AfDB project P-CF-AA0-010, aao_engins_et_equipements_agricoles_31_octobre_2022_1.pdf. [afdb:ecb694bc26990c84](https://www.afdb.org/sites/default/files/documents/project-related-procurement/aao_engins_et_equipements_agricoles_31_octobre_2022_1.pdf)
- **Saw** 2022-09-28: AfDB project P-UG-DB0-031, AfDB approves Uganda - Namagumba Budaduri-Naluguga Road Upgrading Project (transport) (P-UG-DB0-031). [source](https://mapafrica.afdb.org/en/projects/46002-P-UG-DB0-031)  
  **Predicted** If AfDB approves a project, expect an invitation for bids or specific procurement notice that AfDB itself links to that project id (document link in the project record of its IATI file) within 730 days. Window closes 2024-09-27.  
  **Happened** 2023-01-16, 110 days later: AfDB project P-UG-DB0-031, uganda_-_transport_sector_-_spn_-_civil_works_-_namagumba-budadiri-nalugugu_upgrading_project_-_jan_2023.pdf. [afdb:f4cefe225c977f37](https://www.afdb.org/sites/default/files/documents/project-related-procurement/uganda_-_transport_sector_-_spn_-_civil_works_-_namagumba-budadiri-nalugugu_upgrading_project_-_jan_2023.pdf)
- **Saw** 2022-11-21: AfDB project P-ET-E00-016, AfDB approves Ethiopia - Borana Resilient Water Development for Improved Livelihoods Program (PHASE 1) (construction) (P-ET-E00-016). [source](https://mapafrica.afdb.org/en/projects/46002-P-ET-E00-016)  
  **Predicted** If AfDB approves a project, expect an invitation for bids or specific procurement notice that AfDB itself links to that project id (document link in the project record of its IATI file) within 730 days. Window closes 2024-11-20.  
  **Happened** 2023-06-14, 205 days later: AfDB project P-ET-E00-016, brwdilp_ifb_reservoirs_12_june_2023_final.pdf. [afdb:851c81a00aa255ec](https://www.afdb.org/sites/default/files/documents/project-related-procurement/brwdilp_ifb_reservoirs_12_june_2023_final.pdf)
- **Saw** 2023-10-31: AfDB project P-NA-DZ0-002, AfDB approves Namibia - Transport Infrastructure Improvement Project -  Phase II (transport) (P-NA-DZ0-002). [source](https://mapafrica.afdb.org/en/projects/46002-P-NA-DZ0-002)  
  **Predicted** If AfDB approves a project, expect an invitation for bids or specific procurement notice that AfDB itself links to that project id (document link in the project record of its IATI file) within 730 days. Window closes 2025-10-30.  
  **Happened** 2025-04-14, 531 days later: AfDB project P-NA-DZ0-002, final_spn_-_supply_of_rails_and_turnouts_lot_2_-_tiip_ii_publication_09042025.pdf. [afdb:08a5017e7dc520f9](https://www.afdb.org/sites/default/files/documents/project-related-procurement/final_spn_-_supply_of_rails_and_turnouts_lot_2_-_tiip_ii_publication_09042025.pdf)

Signals with no tender (false alarms): 2023-12-13 AfDB project P-AO-AA0-011 (P-AO-AA0-011); 2024-06-26 AfDB project P-MA-K00-023 (P-MA-K00-023); 2023-12-04 AfDB project P-TZ-HAB-022 (P-TZ-HAB-022).

Corpus: 4,720,359 notices (2,120,847 calls), 2019-07-02 to 2026-11-27; plus lab/corpus_extra/w4df-afdb-notices.jsonl (1259 tenders). Thresholds: lab/bench.py, top of file.
