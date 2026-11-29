# PARTIAL: United Kingdom: a call for temporary premises for a named school or public building, then the main works call

**Idea.** A buyer that tenders temporary premises (modular units, pavilions, containers) for a named building is about to renovate, demolish, extend or replace that building: the main works or design call follows.
**Rule.** If a buyer in United Kingdom publishes a call for temporary premises for a named building, expect a separate call from the same buyer for the design, renovation, demolition, extension or replacement of that building within 365 days (the later call is a different procedure and not itself a temporary-premises call).
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Contracts Finder and Find a Tender, every call from 2015-01-01 whose title has a temporary-premises word and a named building

**Verdict: PARTIAL.** fails: hit rate (13%, 95% interval 7.6% to 22% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 3.77 (95% interval 1.11 to 12.83) over a baseline of 3.1%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 86 in the file, 83 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 13%: 11 of 83 (95% interval 7.6% to 22%) |
| Baseline 1: same organisations, random days away from the signal's own window | 3.1% (organisation level; after the signal: 13%; n=83) |
| Baseline 2: matched organisations without the signal | 0% (165 control organisations) |
| Same organisations, same length of time just before the signal | 4.8% |
| Lift over random days | 3.77 (95% interval 1.11 to 12.83) |
| Lift over matched organisations | 23.00 (95% interval 1.38 to 384.05) |
| Lead time (signal to tender) | median 175.0 days; middle half 62.5 to 240.5; 91% at least 30 days ahead (n=11) |
| Real tenders in scope | 5706; caught 15 (0.3%); missed 5691 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the main works call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 83 | 7.2% (6) | 0.1% (8 of 5706) | 2.90 |
| balanced | 365 | 83 | 13% (11) | 0.3% (15 of 5706) | 3.77 |
| wide | 730 | 74 | 18% (13) | 0.5% (27 of 5706) | 3.69 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 83 scoreable signals (need 30)
- FAIL **hit rate**: 13%, 95% interval 7.6% to 22% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 3.77 (95% interval 1.11 to 12.83) over a baseline of 3.1%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 23.00 (95% interval 1.38 to 384.05) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 175.0 days (need 30)
- PASS **holds after the cut date**: cut 2020-06-19: before 8.6% (5 of 58), after 24% (6 of 25)

## Leakage
- Signals with any linked tender: 20. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2020-06-19: before 8.6% (5 of 58), after 24% (6 of 25). Holds.

## Organisations
- 49 organisations in the signals, 47 found as buyers in the corpus (47 exact name, 0 by name inside name, 0 by key words, 0 by national id); 2 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2015-10-28: CUMBRIA COUNTY COUNCIL, Flimby school: School Maintenance Programme - Flimby Primary School Temporary Classroom. [source](https://www.contractsfinder.service.gov.uk/Notice/7d9d2751-dfa4-481e-a02f-a024c6b9b5ad)  
  **Predicted** If a buyer in United Kingdom publishes a call for temporary premises for a named building, expect a separate call from the same buyer for the design, renovation, demolition, extension or replacement of that building within 365 days (the later call is a different procedure and not itself a temporary-premises call). Window closes 2016-10-27.  
  **Happened** 2016-06-23, 239 days later: CUMBRIA COUNTY COUNCIL, Heating Replacement at Flimby School (PCM Programme 16/17). [cf:44f44efd-3e9a-490b-817e-310e02a4b13e](https://www.contractsfinder.service.gov.uk/Notice/44f44efd-3e9a-490b-817e-310e02a4b13e)
- **Saw** 2017-12-19: Derbyshire County Council, Allitt school: CP2847 - Temporary Accommodation at The William Allitt School, Sunnyside, Newhall Swadlincote Derbyshire DE11 0TL. [source](https://www.contractsfinder.service.gov.uk/Notice/b5c14f62-c9ce-4acb-967d-7a0f3be4ccd8)  
  **Predicted** If a buyer in United Kingdom publishes a call for temporary premises for a named building, expect a separate call from the same buyer for the design, renovation, demolition, extension or replacement of that building within 365 days (the later call is a different procedure and not itself a temporary-premises call). Window closes 2018-12-19.  
  **Happened** 2018-01-30, 42 days later: Derbyshire County Council, CP2851 - Internal Refurbishment of the Changing Rooms at William Allitt School, Sunnyside, Newhall, Swadlincote Derbyshire DE11 0TL. [cf:60bc010b-a634-4541-846d-a21cabb0783c](https://www.contractsfinder.service.gov.uk/Notice/60bc010b-a634-4541-846d-a21cabb0783c)
- **Saw** 2021-05-25: West Sussex County Council, Palatine school: WSCC - DW - Palatine School - Temporary Double Classroom. [source](https://www.contractsfinder.service.gov.uk/Notice/0f5e2c2a-46c7-4422-963f-971eae7a12bf)  
  **Predicted** If a buyer in United Kingdom publishes a call for temporary premises for a named building, expect a separate call from the same buyer for the design, renovation, demolition, extension or replacement of that building within 365 days (the later call is a different procedure and not itself a temporary-premises call). Window closes 2022-05-25.  
  **Happened** 2021-06-28, 34 days later: West Sussex County Council, WSCC F&G Palatine SEN Expansion. [cf:96032cc2-80e5-473f-9aa5-eba424bb013b](https://www.contractsfinder.service.gov.uk/Notice/96032cc2-80e5-473f-9aa5-eba424bb013b)
- **Saw** 2025-02-05: North Northamptonshire Council, Millbrook school: Temporary Classroom at Millbrook School, Ketteringh. [source](https://www.contractsfinder.service.gov.uk/Notice/bc7e2d60-b927-4bc6-ba3e-a74ec4e82e09)  
  **Predicted** If a buyer in United Kingdom publishes a call for temporary premises for a named building, expect a separate call from the same buyer for the design, renovation, demolition, extension or replacement of that building within 365 days (the later call is a different procedure and not itself a temporary-premises call). Window closes 2026-02-05.  
  **Happened** 2025-07-30, 175 days later: North Northamptonshire Council, ​​Millbrook Junior School Modular Replacement Project​. [fts:044306-2025](https://www.find-tender.service.gov.uk/Notice/044306-2025)
- **Saw** 2025-08-29: GLOUCESTERSHIRE HOSPITALS SUBSIDIARY COMPANY LIMITED, Royal hospital: Supply and fitout of Modular wards for Gloucester Royal Hospital. [source](https://www.find-tender.service.gov.uk/Notice/052555-2025)  
  **Predicted** If a buyer in United Kingdom publishes a call for temporary premises for a named building, expect a separate call from the same buyer for the design, renovation, demolition, extension or replacement of that building within 365 days (the later call is a different procedure and not itself a temporary-premises call). Window closes 2026-08-29.  
  **Happened** 2026-05-01, 245 days later: GLOUCESTERSHIRE HOSPITALS SUBSIDIARY COMPANY LIMITED, Refurbishment of GRH Tower Block. [fts:040535-2026](https://www.find-tender.service.gov.uk/Notice/040535-2026)

Signals with no tender (false alarms): 2015-04-07 Leicester city council; 2017-12-05 AECOM LIMITED; 2019-11-12 South Gloucestershire Council.
Tenders with no signal (misses): [fts:112703-2026](https://www.find-tender.service.gov.uk/Notice/112703-2026) 2026-11-27; [fts:112793-2026](https://www.find-tender.service.gov.uk/Notice/112793-2026) 2026-11-27; [fts:112192-2026](https://www.find-tender.service.gov.uk/Notice/112192-2026) 2026-11-26.

## Earlier claim
- {"where": "wave 4, replication of w4sa-fi-temp-premises-then-works outside Finland", "n_signals": null, "hit_rate": null, "median_lead_days": null, "baseline": null, "verdict": null, "text": "new in wave 4"}

Corpus: 4,720,359 notices (2,120,847 calls), 2011-09-15 to 2026-11-28; plus lab/corpus_extra/w4sa-uk-cf-fts-no-temp.jsonl (975135 tenders). Thresholds: lab/bench.py, top of file.
