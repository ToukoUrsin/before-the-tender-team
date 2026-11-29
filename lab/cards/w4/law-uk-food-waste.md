# PARTIAL: England: weekly food-waste collections from every household by 31 Mar 2026 (Environment Act 2021, Simpler Recycling)

**Idea.** Defra names each council that gets new-burdens money to start weekly food-waste collections; a named council must buy caddies, vehicles, a collection service or treatment capacity before the 31 Mar 2026 deadline.
**Rule.** If a council is named in Defra's food-waste grant determinations, expect its call for food-waste caddies, containers, collection or treatment within 175 days of the list (by the 31 Mar 2026 deadline).
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** GOV.UK: Food waste collections - additional funding for local authorities (four section 31 grant determinations with per-council annexes)

**Verdict: PARTIAL.** fails: hit rate (2.5%, 95% interval 1.2% to 5.4% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 0.78 (95% interval 0.26 to 2.36) over a baseline of 2.8%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 0.07 (95% interval 0.03 to 0.14) over a baseline of 41%; need 1.5 with the lower end above 1.2); fails: lead time (median 18.5 days (need 30)); fails: holds after the cut date (cut 2025-10-07: before 2.6% (6 of 233), after 0% (0 of 5); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 251 in the file, 238 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 2.5%: 6 of 238 (95% interval 1.2% to 5.4%) |
| Baseline 1: same organisations, random days away from the signal's own window | 2.8% (organisation level; after the signal: 2.1%; n=235) |
| Baseline 2: matched organisations without the signal | 41% (10 control organisations) |
| Same organisations, same length of time just before the signal | 4.2% |
| Lift over random days | 0.78 (95% interval 0.26 to 2.36) |
| Lift over matched organisations | 0.07 (95% interval 0.03 to 0.14) |
| Lead time (signal to tender) | median 18.5 days; middle half 8.2 to 61.8; 33% at least 30 days ahead (n=6) |
| Real tenders in scope | 15; caught 7 (47%); missed 8 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait after the list: 90 days, to the deadline, to today
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 238 | 2.5% (6) | 47% (7 of 15) | 1.92 |
| balanced | 175 | 238 | 2.5% (6) | 47% (7 of 15) | 0.78 |
| wide | 417 | 0 | n/a (0) | 100% (15 of 15) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 238 scoreable signals (need 30)
- FAIL **hit rate**: 2.5%, 95% interval 1.2% to 5.4% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.78 (95% interval 0.26 to 2.36) over a baseline of 2.8%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 0.07 (95% interval 0.03 to 0.14) over a baseline of 41%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 18.5 days (need 30)
- FAIL **holds after the cut date**: cut 2025-10-07: before 2.6% (6 of 233), after 0% (0 of 5); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 14. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (17%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-10-07: before 2.6% (6 of 233), after 0% (0 of 5); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 251 organisations in the signals, 238 found as buyers in the corpus (220 exact name, 1 by name inside name, 17 by key words, 0 by national id); 13 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-10-07: County Durham, County Durham is named in Defra's food waste collection grant determinations (No 31/7220 £9,903; No 31/7654 £909,734; No 31/7989 £462,726.15) for the weekly food-waste collection duty, deadline 31 Mar 2026. [source](https://www.gov.uk/government/publications/food-waste-collections-additional-funding-for-local-authorities/food-waste-collection-grant-determination-2025-no-317654)  
  **Predicted** If a council is named in Defra's food-waste grant determinations, expect its call for food-waste caddies, containers, collection or treatment within 175 days of the list (by the 31 Mar 2026 deadline). Window closes 2026-03-31.  
  **Happened** 2025-10-16, 9 days later: Durham County Council, Contract for Food Waste Treatment. [FTS-065947-2025](https://www.find-tender.service.gov.uk/Notice/065947-2025)
- **Saw** 2025-10-07: Central Bedfordshire, Central Bedfordshire is named in Defra's food waste collection grant determinations (No 31/7654 £129,355; No 31/7989 £32,568.47) for the weekly food-waste collection duty, deadline 31 Mar 2026. [source](https://www.gov.uk/government/publications/food-waste-collections-additional-funding-for-local-authorities/food-waste-collection-grant-determination-2025-no-317654)  
  **Predicted** If a council is named in Defra's food-waste grant determinations, expect its call for food-waste caddies, containers, collection or treatment within 175 days of the list (by the 31 Mar 2026 deadline). Window closes 2026-03-31.  
  **Happened** 2025-10-15, 8 days later: Central Bedfordshire Council, CBC-1834-T-TS Food Waste Treatment and Disposal 4 Lots. [FTS-065653-2025](https://www.find-tender.service.gov.uk/Notice/065653-2025)
- **Saw** 2025-10-07: Wyre Forest District Council, Wyre Forest District Council is named in Defra's food waste collection grant determinations (No 31/7220 £117,144; No 31/7654 £216,010; No 31/7989 £81,865.53) for the weekly food-waste collection duty, deadline 31 Mar 2026. [source](https://www.gov.uk/government/publications/food-waste-collections-additional-funding-for-local-authorities/food-waste-collection-grant-determination-2025-no-317654)  
  **Predicted** If a council is named in Defra's food-waste grant determinations, expect its call for food-waste caddies, containers, collection or treatment within 175 days of the list (by the 31 Mar 2026 deadline). Window closes 2026-03-31.  
  **Happened** 2025-11-04, 28 days later: Wyre Forest District Council, JOINT FOOD WASTE COLLECTION SERVICE. [FTS-071051-2025](https://www.find-tender.service.gov.uk/Notice/071051-2025)
- **Saw** 2025-10-07: Medway Borough Council, Medway Borough Council is named in Defra's food waste collection grant determinations (No 31/7220 £1,397; No 31/7654 £139,652; No 31/7989 £40,482.01) for the weekly food-waste collection duty, deadline 31 Mar 2026. [source](https://www.gov.uk/government/publications/food-waste-collections-additional-funding-for-local-authorities/food-waste-collection-grant-determination-2025-no-317654)  
  **Predicted** If a council is named in Defra's food-waste grant determinations, expect its call for food-waste caddies, containers, collection or treatment within 175 days of the list (by the 31 Mar 2026 deadline). Window closes 2026-03-31.  
  **Happened** 2025-10-08, 1 days later: Medway Council, THE PROVISION OF FOOD WASTE CONTAINER (AND WELCOME PACK DELIVERIES) TO FLATS THROUGHOUT MEDWAY.. [FTS-063493-2025](https://www.find-tender.service.gov.uk/Notice/063493-2025)
- **Saw** 2025-10-07: Blackburn with Darwen Borough Council, Blackburn with Darwen Borough Council is named in Defra's food waste collection grant determinations (No 31/7654 £255,380; No 31/7989 £107,468.28) for the weekly food-waste collection duty, deadline 31 Mar 2026. [source](https://www.gov.uk/government/publications/food-waste-collections-additional-funding-for-local-authorities/food-waste-collection-grant-determination-2025-no-317654)  
  **Predicted** If a council is named in Defra's food-waste grant determinations, expect its call for food-waste caddies, containers, collection or treatment within 175 days of the list (by the 31 Mar 2026 deadline). Window closes 2026-03-31.  
  **Happened** 2025-12-19, 73 days later: Blackburn With Darwen Borough Council, BwDBC Waste Contracts 2026. [FTS-085127-2025](https://www.find-tender.service.gov.uk/Notice/085127-2025)

Signals with no tender (false alarms): 2025-10-07 Adur District Council; 2025-10-07 Watford Borough Council; 2025-10-07 Lambeth LB.
Tenders with no signal (misses): [FTS-108257-2026](https://www.find-tender.service.gov.uk/Notice/108257-2026) 2026-11-15; [FTS-064284-2026](https://www.find-tender.service.gov.uk/Notice/064284-2026) 2026-07-08; [FTS-056932-2026](https://www.find-tender.service.gov.uk/Notice/056932-2026) 2026-06-17.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-02-24 to 2026-11-26; plus lab/corpus_extra/uk-fts-notices.jsonl (66788 tenders). Thresholds: lab/bench.py, top of file.
