# PARTIAL: UK: national infrastructure consent register, step 'accepted' (public applicants)

**Idea.** When a public body's nationally significant infrastructure project reaches the step 'application accepted for examination' in the Planning Inspectorate register, a call for tenders from that body naming the scheme follows.
**Rule.** If a public applicant's project reaches the step 'application accepted for examination' in the national infrastructure register, expect a call for tenders from that applicant naming the scheme within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Planning Inspectorate, register of nationally significant infrastructure projects (CSV download, Open Government Licence)

**Verdict: PARTIAL.** fails: hit rate (13%, 95% interval 5.6% to 27% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 1.84 (95% interval 0.48 to 7.03) over a baseline of 6.4%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 11.00 (95% interval 0.63 to 192.41) over a baseline of 0%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 47 in the file, 39 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 13%: 5 of 39 (95% interval 5.6% to 27%) |
| Baseline 1: same organisations, random days away from the signal's own window | 6.4% (organisation level; after the signal: 13%; n=39) |
| Baseline 2: matched organisations without the signal | 0% (42 control organisations) |
| Same organisations, same length of time just before the signal | 13% |
| Lift over random days | 1.84 (95% interval 0.48 to 7.03) |
| Lift over matched organisations | 11.00 (95% interval 0.63 to 192.41) |
| Lead time (signal to tender) | median 140.0 days; middle half 44.0 to 225.0; 80% at least 30 days ahead (n=5) |
| Real tenders in scope | 46; caught 10 (22%); missed 36 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 42 | 12% (5) | 17% (8 of 46) | 2.31 |
| balanced | 730 | 39 | 13% (5) | 22% (10 of 46) | 1.84 |
| wide | 1095 | 36 | 14% (5) | 28% (13 of 46) | 2.10 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 39 scoreable signals (need 30)
- FAIL **hit rate**: 13%, 95% interval 5.6% to 27% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.84 (95% interval 0.48 to 7.03) over a baseline of 6.4%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 11.00 (95% interval 0.63 to 192.41) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 140.0 days (need 30)
- PASS **holds after the cut date**: cut 2022-07-19: before 11% (3 of 27), after 17% (2 of 12)

## Leakage
- Signals with any linked tender: 5. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2022-07-19: before 11% (3 of 27), after 17% (2 of 12). Holds.

## Organisations
- 15 organisations in the signals, 13 found as buyers in the corpus (11 exact name, 1 by name inside name, 1 by key words, 0 by national id); 2 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2017-11-21: Port of Tilbury London Limited, accepted: Tilbury2 (TR03 - Harbour Facilities) (TR030003). [source](https://national-infrastructure-consenting.planninginspectorate.gov.uk/projects/TR030003)  
  **Predicted** If a public applicant's project reaches the step 'application accepted for examination' in the national infrastructure register, expect a call for tenders from that applicant naming the scheme within 730 days. Window closes 2019-11-21.  
  **Happened** 2018-04-10, 140 days later: Port of Tilbury London Limited, Tilbury 2 Port Expansion — Terrestrial Works. [ted:153697-2018](https://ted.europa.eu/en/notice/-/detail/153697-2018)
- **Saw** 2018-08-09: Suffolk County Council, accepted: Lake Lothing Third Crossing (TR01 - Highways) (TR010023). [source](https://national-infrastructure-consenting.planninginspectorate.gov.uk/projects/TR010023)  
  **Predicted** If a public applicant's project reaches the step 'application accepted for examination' in the national infrastructure register, expect a call for tenders from that applicant naming the scheme within 730 days. Window closes 2020-08-08.  
  **Happened** 2018-09-22, 44 days later: Suffolk County Council, Contract Management Team for Lake Lothing Third Crossing Design and Build Contract. [ted:414259-2018](https://ted.europa.eu/en/notice/-/detail/414259-2018)
- **Saw** 2018-11-16: Highways England, accepted: A303 Stonehenge (TR01 - Highways) (TR010025). [source](https://national-infrastructure-consenting.planninginspectorate.gov.uk/projects/TR010025)  
  **Predicted** If a public applicant's project reaches the step 'application accepted for examination' in the national infrastructure register, expect a call for tenders from that applicant naming the scheme within 730 days. Window closes 2020-11-15.  
  **Happened** 2019-07-15, 241 days later: Highways England Company Ltd, A303 Amesbury to Berwick Down. [ted:328673-2019](https://ted.europa.eu/en/notice/-/detail/328673-2019)
- **Saw** 2022-11-28: National Highways, accepted: Lower Thames Crossing (TR01 - Highways) (TR010032). [source](https://national-infrastructure-consenting.planninginspectorate.gov.uk/projects/TR010032)  
  **Predicted** If a public applicant's project reaches the step 'application accepted for examination' in the national infrastructure register, expect a call for tenders from that applicant naming the scheme within 730 days. Window closes 2024-11-27.  
  **Happened** 2023-07-11, 225 days later: National Highways Limited, Lower Thames Crossing (LTC) Low Carbon Hydrogen Supply. [FTS-019856-2023](https://www.find-tender.service.gov.uk/Notice/019856-2023)
- **Saw** 2023-10-19: Associated British Ports, accepted: Immingham Green Energy Terminal (TR03 - Harbour Facilities) (TR030008). [source](https://national-infrastructure-consenting.planninginspectorate.gov.uk/projects/TR030008)  
  **Predicted** If a public applicant's project reaches the step 'application accepted for examination' in the national infrastructure register, expect a call for tenders from that applicant naming the scheme within 730 days. Window closes 2025-10-18.  
  **Happened** 2023-10-31, 12 days later: Associated British Ports, Immingham Green Energy Terminal (IGET). [FTS-032076-2023](https://www.find-tender.service.gov.uk/Notice/032076-2023)

Signals with no tender (false alarms): 2023-05-23 National Grid Electricity Transmission (NGET) Plc (EN020002); 2019-09-10 Highways England (TR010031); 2022-12-15 National Highways (TR010055).
Tenders with no signal (misses): [FTS-096995-2026](https://www.find-tender.service.gov.uk/Notice/096995-2026) 2026-10-14; [FTS-097092-2026](https://www.find-tender.service.gov.uk/Notice/097092-2026) 2026-10-14; [FTS-097121-2026](https://www.find-tender.service.gov.uk/Notice/097121-2026) 2026-10-14.

Corpus: 4,720,359 notices (2,120,847 calls), 2016-11-29 to 2026-11-20; plus lab/corpus_extra/w4pi-uk-nsip-scheme-notices.jsonl (304 tenders). Thresholds: lab/bench.py, top of file.
