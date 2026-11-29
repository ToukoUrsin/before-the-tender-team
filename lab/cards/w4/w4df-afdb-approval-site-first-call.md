# PROVEN: AfDB: project approved, then the first invitation for bids or specific procurement notice on the AfDB site list matched to the project

**Idea.** Same approval signal as w4df-afdb-approval-first-call, scored against the AfDB site list of notices (posting date as listed) instead of the notices AfDB links in IATI.
**Rule.** If AfDB approves a project, expect an invitation for bids or specific procurement notice on the AfDB notice list (afdb.org) that can be tied to the project (AfDB's own IATI link to the same file, or the project id, the loan or grant number or the project name printed in the notice) within 730 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** AfDB IATI activity files

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 1103 in the file, 839 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 17%: 141 of 839 (95% interval 14% to 19%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | n/a (0 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | n/a |
| Placebo: the code in a notice on or before the signal date | 18 of 256 codes ever seen in a notice |
| Lead time (signal to tender) | median 390.0 days; middle half 215.0 to 579.0; 99% at least 30 days ahead (n=141) |
| Real tenders in scope | 0; caught 0 (n/a); missed 0 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 988 | 7.5% (74) | n/a (0 of 0) | n/a |
| balanced | 730 | 839 | 17% (141) | n/a (0 of 0) | n/a |
| wide | 1095 | 685 | 23% (156) | n/a (0 of 0) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 839 scoreable signals (need 30)
- PASS **hit rate**: 17%, 95% interval 14% to 19% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 18 of 256 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 4.3% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 390.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-03-08: before 15% (90 of 589), after 20% (51 of 250)

## Leakage
- Signals with any linked tender: 256. Tender on or before the signal (and none after): 11. Same procedure as the signal: 0. Share not ahead: 4.3%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 256; already in a notice on or before the signal date: 18; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2023-03-08: before 15% (90 of 589), after 20% (51 of 250). Holds.

## Organisations
- 1103 organisations in the signals, 0 found as buyers in the corpus (0 exact name, 0 by name inside name, 0 by key words, 0 by national id); 1103 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2019-04-30: AfDB project P-TZ-DB0-025, AfDB approves Tanzania - Dodoma City Outer Ring Road (110.2 Km) Construction Project (transport) (P-TZ-DB0-025). [source](https://mapafrica.afdb.org/en/projects/46002-P-TZ-DB0-025)  
  **Predicted** If AfDB approves a project, expect an invitation for bids or specific procurement notice on the AfDB notice list (afdb.org) that can be tied to the project (AfDB's own IATI link to the same file, or the project id, the loan or grant number or the project name printed in the notice) within 730 days. Window closes 2021-04-29.  
  **Happened** 2019-08-26, 118 days later: AfDB project P-TZ-DB0-025, IFB - Tanzania - Construction of Dodoma City Outer Dual Carriageway Ring Road (112.3 km) to Bitumen Standard, Lot 2: Ihumwa Dry Port – Matumbulu – Nala (60.0 km). [afdbsite:2dd3ef6e579b5c7d](https://www.afdb.org/en/documents/ifb-tanzania-construction-dodoma-city-outer-dual-carriageway-ring-road-1123-km-bitumen-standard-lot-2-ihumwa-dry-port-matumbulu-nala-600-km)
- **Saw** 2021-05-26: AfDB project P-RW-FA0-009, AfDB approves Rwanda - Rwanda Transmission System Reinforcement and Last Mile Connectivity (energy) (P-RW-FA0-009). [source](https://mapafrica.afdb.org/en/projects/46002-P-RW-FA0-009)  
  **Predicted** If AfDB approves a project, expect an invitation for bids or specific procurement notice on the AfDB notice list (afdb.org) that can be tied to the project (AfDB's own IATI link to the same file, or the project id, the loan or grant number or the project name printed in the notice) within 730 days. Window closes 2023-05-26.  
  **Happened** 2021-12-27, 215 days later: AfDB project P-RW-FA0-009, SPN - Rwanda - Plant Design, Supply and Installation of 110/30KV Bugesera Industrial Park Substation and 110kV Transmission line - TSRLMC. [afdbsite:5ac93283ce99742a](https://www.afdb.org/en/documents/spn-rwanda-plant-design-supply-and-installation-110/30kv-bugesera-industrial-park-substation-and-110kv-transmission-line-tsrlmc)
- **Saw** 2021-10-20: AfDB project P-Z1-AAF-015, AfDB approves Multinational - Programme for Improving Fisheries Governance and Blue Economy Trade Corridors in SADC Region (other) (P-Z1-AAF-015). [source](https://mapafrica.afdb.org/en/projects/46002-P-Z1-AAF-015)  
  **Predicted** If AfDB approves a project, expect an invitation for bids or specific procurement notice on the AfDB notice list (afdb.org) that can be tied to the project (AfDB's own IATI link to the same file, or the project id, the loan or grant number or the project name printed in the notice) within 730 days. Window closes 2023-10-20.  
  **Happened** 2023-05-22, 579 days later: AfDB project P-Z1-AAF-015, SPN - Botswana - Supply and Delivery of 7 No Refrigerated Trucks - PROFISHBLUE. [afdbsite:6600799d8907dd6e](https://www.afdb.org/en/documents/spn-botswana-supply-and-delivery-7-no-refrigerated-trucks-profishblue)
- **Saw** 2021-12-16: AfDB project P-TG-KF0-010, AfDB approves Togo - Support project for the promotion of investments and the development of private-public partnerships (other) (P-TG-KF0-010). [source](https://mapafrica.afdb.org/en/projects/46002-P-TG-KF0-010)  
  **Predicted** If AfDB approves a project, expect an invitation for bids or specific procurement notice on the AfDB notice list (afdb.org) that can be tied to the project (AfDB's own IATI link to the same file, or the project id, the loan or grant number or the project name printed in the notice) within 730 days. Window closes 2023-12-16.  
  **Happened** 2023-09-26, 649 days later: AfDB project P-TG-KF0-010, AAO - Togo - Service d’assistance technique pour l’organisation du Forum des investisseurs - PAPIDPPP. [afdbsite:c1fa447d1e1d29d2](https://www.afdb.org/en/documents/aao-togo-service-dassistance-technique-pour-lorganisation-du-forum-des-investisseurs-papidppp)
- **Saw** 2024-10-04: AfDB project P-Z1-K00-158, AfDB approves Burundi - Burundi-Rwanda Integrated Development Project (BRIDEP) (other) (P-Z1-K00-158). [source](https://mapafrica.afdb.org/en/projects/46002-P-Z1-K00-158)  
  **Predicted** If AfDB approves a project, expect an invitation for bids or specific procurement notice on the AfDB notice list (afdb.org) that can be tied to the project (AfDB's own IATI link to the same file, or the project id, the loan or grant number or the project name printed in the notice) within 730 days. Window closes 2026-10-04.  
  **Happened** 2025-10-29, 390 days later: AfDB project P-Z1-K00-158, AOI - Burundi - Exécution des travaux d’aménagements de trois bassins versants totalisant 9 199 ha attenants aux trois périmètres à irriguer - BRIDEP. [afdbsite:3ac653a10d6f2fe7](https://www.afdb.org/en/documents/aoi-burundi-execution-des-travaux-damenagements-de-trois-bassins-versants-totalisant-9-199-ha-attenants-aux-trois-perimetres-irriguer-bridep)

Signals with no tender (false alarms): 2023-12-13 AfDB project P-AO-AA0-011 (P-AO-AA0-011); 2024-06-26 AfDB project P-MA-K00-023 (P-MA-K00-023); 2021-09-08 AfDB project P-TZ-HAB-014 (P-TZ-HAB-014).

Corpus: 4,720,359 notices (2,120,847 calls), 2019-01-02 to 2026-11-27; plus lab/corpus_extra/w4df-afdb-site-notices.jsonl (1551 tenders). Thresholds: lab/bench.py, top of file.
