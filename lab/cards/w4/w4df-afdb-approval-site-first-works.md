# PARTIAL: AfDB: project approved, then the first works notice on the AfDB site list matched to the project

**Idea.** Same approval signal as w4df-afdb-approval-first-call, scored against the AfDB site list of notices (posting date as listed) instead of the notices AfDB links in IATI.
**Rule.** If AfDB approves a project, expect a works notice on the AfDB notice list (afdb.org) that can be tied to the project (AfDB's own IATI link to the same file, or the project id, the loan or grant number or the project name printed in the notice) within 730 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** AfDB IATI activity files

**Verdict: PARTIAL.** fails: hit rate (8.7%, 95% interval 7.0% to 11% (lower end must reach 10%))

| | |
|---|---|
| Signals | 1103 in the file, 830 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 8.7%: 72 of 830 (95% interval 7.0% to 11%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | n/a (0 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | n/a |
| Placebo: the code in a notice on or before the signal date | 11 of 154 codes ever seen in a notice |
| Lead time (signal to tender) | median 391.5 days; middle half 207.2 to 582.2; 100% at least 30 days ahead (n=72) |
| Real tenders in scope | 0; caught 0 (n/a); missed 0 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 986 | 4.1% (40) | n/a (0 of 0) | n/a |
| balanced | 730 | 830 | 8.7% (72) | n/a (0 of 0) | n/a |
| wide | 1095 | 684 | 13% (88) | n/a (0 of 0) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 830 scoreable signals (need 30)
- FAIL **hit rate**: 8.7%, 95% interval 7.0% to 11% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 11 of 154 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 4.5% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 391.5 days (need 30)
- PASS **holds after the cut date**: cut 2022-12-16: before 7.2% (42 of 582), after 12% (30 of 248)

## Leakage
- Signals with any linked tender: 154. Tender on or before the signal (and none after): 7. Same procedure as the signal: 0. Share not ahead: 4.5%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 154; already in a notice on or before the signal date: 11; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2022-12-16: before 7.2% (42 of 582), after 12% (30 of 248). Holds.

## Organisations
- 1103 organisations in the signals, 0 found as buyers in the corpus (0 exact name, 0 by name inside name, 0 by key words, 0 by national id); 1103 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2019-04-30: AfDB project P-TZ-DB0-025, AfDB approves Tanzania - Dodoma City Outer Ring Road (110.2 Km) Construction Project (transport) (P-TZ-DB0-025). [source](https://mapafrica.afdb.org/en/projects/46002-P-TZ-DB0-025)  
  **Predicted** If AfDB approves a project, expect a works notice on the AfDB notice list (afdb.org) that can be tied to the project (AfDB's own IATI link to the same file, or the project id, the loan or grant number or the project name printed in the notice) within 730 days. Window closes 2021-04-29.  
  **Happened** 2019-08-26, 118 days later: AfDB project P-TZ-DB0-025, IFB - Tanzania - Construction of Dodoma City Outer Dual Carriageway Ring Road (112.3 km) to Bitumen Standard, Lot 2: Ihumwa Dry Port – Matumbulu – Nala (60.0 km). [afdbsite:2dd3ef6e579b5c7d](https://www.afdb.org/en/documents/ifb-tanzania-construction-dodoma-city-outer-dual-carriageway-ring-road-1123-km-bitumen-standard-lot-2-ihumwa-dry-port-matumbulu-nala-600-km)
- **Saw** 2022-11-21: AfDB project P-ET-E00-016, AfDB approves Ethiopia - Borana Resilient Water Development for Improved Livelihoods Program (PHASE 1) (construction) (P-ET-E00-016). [source](https://mapafrica.afdb.org/en/projects/46002-P-ET-E00-016)  
  **Predicted** If AfDB approves a project, expect a works notice on the AfDB notice list (afdb.org) that can be tied to the project (AfDB's own IATI link to the same file, or the project id, the loan or grant number or the project name printed in the notice) within 730 days. Window closes 2024-11-20.  
  **Happened** 2023-06-14, 205 days later: AfDB project P-ET-E00-016, SPN - Ethiopia - Well field backbone water infrastructure: Civil Work Construction of 4 Reservoirs with capacity 1000m3 each and Sanitation and hygiene for Gelchet-Sarite Water Supply Project in Borana Zone - BRWDILP. [afdbsite:bb63ed30031311fa](https://www.afdb.org/en/documents/spn-ethiopia-well-field-backbone-water-infrastructure-civil-work-construction-4-reservoirs-capacity-1000m3-each-and-sanitation-and-hygiene-gelchet-sarite-water-supply-project-borana-zone-brwdilp)
- **Saw** 2023-12-14: AfDB project P-Z1-FA0-214, AfDB approves Mauritania -  Desert to Power Initiative - 225 KV Mauritania-Mali Power Interconnection and Related Solar Power Plants Development Project (energy) (P-Z1-FA0-214). [source](https://mapafrica.afdb.org/en/projects/46002-P-Z1-FA0-214)  
  **Predicted** If AfDB approves a project, expect a works notice on the AfDB notice list (afdb.org) that can be tied to the project (AfDB's own IATI link to the same file, or the project id, the loan or grant number or the project name printed in the notice) within 730 days. Window closes 2025-12-13.  
  **Happened** 2025-10-06, 662 days later: AfDB project P-Z1-FA0-214, AOI - Mauritanie - Construction d’un Poste 225/33kV à l’Est de Nouakchott (Poste- Est) - PIEMM. [afdbsite:e5a7f0694bbff7cc](https://www.afdb.org/en/documents/aoi-mauritanie-construction-dun-poste-225/33kv-lest-de-nouakchott-poste-est-piemm)
- **Saw** 2024-10-04: AfDB project P-Z1-K00-158, AfDB approves Burundi - Burundi-Rwanda Integrated Development Project (BRIDEP) (other) (P-Z1-K00-158). [source](https://mapafrica.afdb.org/en/projects/46002-P-Z1-K00-158)  
  **Predicted** If AfDB approves a project, expect a works notice on the AfDB notice list (afdb.org) that can be tied to the project (AfDB's own IATI link to the same file, or the project id, the loan or grant number or the project name printed in the notice) within 730 days. Window closes 2026-10-04.  
  **Happened** 2025-10-29, 390 days later: AfDB project P-Z1-K00-158, AOI - Burundi - Exécution des travaux d’aménagements de trois bassins versants totalisant 9 199 ha attenants aux trois périmètres à irriguer - BRIDEP. [afdbsite:3ac653a10d6f2fe7](https://www.afdb.org/en/documents/aoi-burundi-execution-des-travaux-damenagements-de-trois-bassins-versants-totalisant-9-199-ha-attenants-aux-trois-perimetres-irriguer-bridep)
- **Saw** 2024-11-20: AfDB project P-Z1-AA0-178, AfDB approves Gambia - Regional West Africa Resilient Rice Value Chains Development Program (other) (P-Z1-AA0-178). [source](https://mapafrica.afdb.org/en/projects/46002-P-Z1-AA0-178)  
  **Predicted** If AfDB approves a project, expect a works notice on the AfDB notice list (afdb.org) that can be tied to the project (AfDB's own IATI link to the same file, or the project id, the loan or grant number or the project name printed in the notice) within 730 days. Window closes 2026-11-20.  
  **Happened** 2026-06-22, 579 days later: AfDB project P-Z1-AA0-178, SPN - Gambia - Rehabilitation and Development of Rice Irrigation Scheme, and Construction of Access & Feeder Roads - REWARD–Gambia. [afdbsite:9789e993c97a08f8](https://www.afdb.org/en/documents/spn-gambia-rehabilitation-and-development-rice-irrigation-scheme-and-construction-access-feeder-roads-reward-gambia)

Signals with no tender (false alarms): 2023-12-13 AfDB project P-AO-AA0-011 (P-AO-AA0-011); 2020-11-02 AfDB project P-MA-I00-016 (P-MA-I00-016); 2023-10-19 AfDB project P-TZ-A00-016 (P-TZ-A00-016).

Corpus: 4,720,359 notices (2,120,847 calls), 2019-01-02 to 2026-11-25; plus lab/corpus_extra/w4df-afdb-site-works-notices.jsonl (590 tenders). Thresholds: lab/bench.py, top of file.
