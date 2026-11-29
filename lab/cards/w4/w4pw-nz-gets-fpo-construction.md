# PARTIAL: New Zealand: future procurement opportunities on GETS, construction

**Idea.** New Zealand agencies publish a "Future Procurement Opportunity" (FPO) on GETS to warn the market of a tender to come; when the tender is published the agency links it on the FPO page as a related tender.
**Rule.** If a New Zealand agency publishes a future procurement opportunity on GETS, expect the tender that GETS links to it as a related tender within 365 days of the day the opportunity became public.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** GETS (New Zealand Government Electronic Tenders Service), future procurement opportunities

**Verdict: PARTIAL.** fails: complete tender list (only matched tenders exist for this source: no baseline); fails: hit rate (19%, 95% interval 8.9% to 35% (lower end must reach 10%))

| | |
|---|---|
| Signals | 75 in the file, 32 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 19%: 6 of 32 (95% interval 8.9% to 35%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | n/a (0 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | n/a |
| Placebo: the code in a notice on or before the signal date | 0 of 16 codes ever seen in a notice |
| Lead time (signal to tender) | median 69.0 days; middle half 29.2 to 96.8; 67% at least 30 days ahead (n=6) |
| Real tenders in scope | 52; caught 16 (31%); missed 36 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 36 | 19% (7) | 31% (16 of 52) | n/a |
| balanced | 365 | 32 | 19% (6) | 31% (16 of 52) | n/a |
| wide | 730 | 23 | 13% (3) | 31% (16 of 52) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- FAIL **complete tender list**: only matched tenders exist for this source: no baseline
- PASS **enough signals**: 32 scoreable signals (need 30)
- FAIL **hit rate**: 19%, 95% interval 8.9% to 35% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 16 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **signal dates are public dates**: 41 of 75 dates are estimates; scored 7 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 69.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-10-01: before 14% (3 of 22), after 30% (3 of 10)

## Leakage
- Signals with any linked tender: 16. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 75. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 16; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2024-10-01: before 14% (3 of 22), after 30% (3 of 10). Holds.

## Organisations
- 35 organisations in the signals, 21 found as buyers in the corpus (21 exact name, 0 by name inside name, 0 by key words, 0 by national id); 14 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2020-12-07: Financial Markets Authority, Office Fit-out (Auckland) | 72000000 - Building and Facility Construction and Maintenance Services | open Q1 2021 | indicative release Q1 2021 | value $500K - $1M | Confirmed (23708215). [source](https://www.gets.govt.nz/FMA/ExternalTenderDetails.htm?id=23708215)  
  **Predicted** If a New Zealand agency publishes a future procurement opportunity on GETS, expect the tender that GETS links to it as a related tender within 365 days of the day the opportunity became public. Window closes 2021-12-07.  
  **Happened** 2021-02-17, 72 days later: Financial Markets Authority, Office Fit-out (Auckland). [gets-nz:23983972](https://www.gets.govt.nz/FMA/ExternalTenderDetails.htm?id=23983972)
- **Saw** 2024-06-12: Health New Zealand (Te Whatu Ora), Advance Notice- Technical Advisory and Design Services for the Regional Hospital Redevelopment Programme | 72120000 - Nonresidential building construction services 81100000 - Professional | open Q2 2024 | indicative release Q2 2024 | value $25M - $50M | Confirmed (29543232). [source](https://www.gets.govt.nz/HEALTHNZ/ExternalTenderDetails.htm?id=29543232)  
  **Predicted** If a New Zealand agency publishes a future procurement opportunity on GETS, expect the tender that GETS links to it as a related tender within 365 days of the day the opportunity became public. Window closes 2025-06-12.  
  **Happened** 2024-06-27, 15 days later: Health New Zealand (Te Whatu Ora), Regional Hospital Redevelopment Programme - Technical Advisory & Design Services. [gets-nz:29668635](https://www.gets.govt.nz/HEALTHNZ/ExternalTenderDetails.htm?id=29668635)
- **Saw** 2025-02-03: KiwiRail Group, Wellington Metro Upgrade Programme - Procurement Pipeline | 72000000 - Building and Facility Construction and Maintenance Services 78110000  | open Q1 2025 | indicative release Q3 2025 | value $100M + | Initial development (30972786). [source](https://web.archive.org/web/20250203080821/https://www.gets.govt.nz/FutureProcurementOpportunitiesIndex.htm)  
  **Predicted** If a New Zealand agency publishes a future procurement opportunity on GETS, expect the tender that GETS links to it as a related tender within 365 days of the day the opportunity became public. Window closes 2026-02-03.  
  **Happened** 2025-04-10, 66 days later: KiwiRail Group, Regional Rail Lotted Interactive Procurement Opportunity - civil and track design services. [gets-nz:31381852](https://www.gets.govt.nz/KRG/ExternalTenderDetails.htm?id=31381852)
- **Saw** 2025-05-07: Parliamentary Service, Parliamentary South Library Seismic Remediation | 22000000 - Building and Construction Machinery and Accessories 26000000 - Power  | open Q2 2025 | indicative release Q3 2025 | value $10M - $25M | Initial development (31585446). [source](https://web.archive.org/web/20250507114936/https://www.gets.govt.nz/FutureProcurementOpportunitiesIndex.htm)  
  **Predicted** If a New Zealand agency publishes a future procurement opportunity on GETS, expect the tender that GETS links to it as a related tender within 365 days of the day the opportunity became public. Window closes 2026-05-07.  
  **Happened** 2025-08-20, 105 days later: Parliamentary Service, Parliamentary Library South Seismic Remediation and Fit Out. [gets-nz:32313748](https://www.gets.govt.nz/PS/ExternalTenderDetails.htm?id=32313748)
- **Saw** 2025-10-26: New Zealand Transport Agency (Waka Kotahi) - HISTORIC, 13233 - Independent Testing of Electroinc Distance Recorders (EDRs) | 30000000 - Structures and Building and Construction and Manufacturing Components | open Q4 2025 | indicative release Q4 2025 | value - | Initial development (32814073). [source](https://www.gets.govt.nz/NZTAHNO/ExternalTenderDetails.htm?id=32814073)  
  **Predicted** If a New Zealand agency publishes a future procurement opportunity on GETS, expect the tender that GETS links to it as a related tender within 365 days of the day the opportunity became public. Window closes 2026-10-26.  
  **Happened** 2025-11-12, 17 days later: New Zealand Transport Agency (Waka Kotahi) - HISTORIC, 13233 - Independent Testing of Electroinc Distance Recorders (EDRs) (ROI). [gets-nz:32977266](https://www.gets.govt.nz/NZTAHNO/ExternalTenderDetails.htm?id=32977266)

Signals with no tender (false alarms): 2021-08-06 Counties Manukau District Health Board (24638066); 2022-12-28 Department of the Prime Minister and Cabinet (26758378); 2024-08-26 Wellington City Council (30001514).
Tenders with no signal (misses): [gets-nz:35709239](https://www.gets.govt.nz/DOC/ExternalTenderDetails.htm?id=35709239) 2026-11-27; [gets-nz:35464616](https://www.gets.govt.nz/DC/ExternalTenderDetails.htm?id=35464616) 2026-11-10; [gets-nz:35390174](https://www.gets.govt.nz/NZTAHNO/ExternalTenderDetails.htm?id=35390174) 2026-11-02.

Corpus: 4,720,359 notices (2,120,847 calls), 2020-10-05 to 2026-11-27; plus lab/corpus_extra/w4pw-nz-gets-related-tenders.jsonl (119 tenders). Thresholds: lab/bench.py, top of file.
