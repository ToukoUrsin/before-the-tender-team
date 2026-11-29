# PARTIAL: England: a new integrated care board is founded -> quiet for 9 months, then its own calls in months 9 to 18

**Idea.** The event-time profile shows no extra calls from the commissioners in the first three quarters after the boards started, then about three times the old volume in quarters +3 to +5 (April to December 2023 for the 2022 cohort). The rule waits for that window instead of the start day.
**Rule.** If a new integrated care board is founded, expect a call for competition in its own name between 270 and 548 days after its start day (quarters +3 to +5), not in the first 9 months.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** NHS Organisation Data Service (ODS) ORD API, role RO318 integrated care board; Health and Care Act 2022 on legislation.gov.uk

**Verdict: PARTIAL.** fails: holds after the cut date (cut 2022-04-28: before 62% (25 of 40), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 48 in the file, 40 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 62%: 25 of 40 (95% interval 47% to 76%) |
| Baseline 1: same organisations, random days away from the signal's own window | 15% (organisation level; after the signal: 62%; n=40) |
| Baseline 2: matched organisations without the signal | 22% (80 control organisations) |
| Same organisations, same length of time just before the signal | 5.0% |
| Lift over random days | 3.86 (95% interval 1.84 to 8.07) |
| Lift over matched organisations | 2.68 (95% interval 1.46 to 4.92) |
| Lead time (signal to tender) | median 400.0 days; middle half 351.0 to 469.0; 100% at least 30 days ahead (n=25) |
| Real tenders in scope | 487; caught 145 (30%); missed 342 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: last day of the wave window after the start day (first day fixed at 270)
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 456 | 40 | 52% (21) | 21% (104 of 487) | 3.52 |
| balanced | 548 | 40 | 62% (25) | 30% (145 of 487) | 3.86 |
| wide | 730 | 40 | 68% (27) | 38% (183 of 487) | 4.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 40 scoreable signals (need 30)
- PASS **hit rate**: 62%, 95% interval 47% to 76% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 3.86 (95% interval 1.84 to 8.07) over a baseline of 15%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 2.68 (95% interval 1.46 to 4.92) over a baseline of 22%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 400.0 days (need 30)
- FAIL **holds after the cut date**: cut 2022-04-28: before 62% (25 of 40), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 33. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2022-04-28: before 62% (25 of 40), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 48 organisations in the signals, 43 found as buyers in the corpus (38 exact name, 2 by name inside name, 3 by key words, 0 by national id); 5 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-04-28: NHS SUFFOLK AND NORTH EAST ESSEX INTEGRATED CARE BOARD, Integrated care board QJG founded 1 July 2022 under the Health and Care Act 2022 (Royal Assent 28 April 2022), replacing clinical commissioning groups. [source](https://www.legislation.gov.uk/ukpga/2022/31/introduction/enacted)  
  **Predicted** If a new integrated care board is founded, expect a call for competition in its own name between 270 and 548 days after its start day (quarters +3 to +5), not in the first 9 months. Window closes 2023-12-31.  
  **Happened** 2023-06-02, 400 days later: NHS Suffolk and North East Essex Integrated Care Board, ICB Funded Short Breaks - Children and Young People. [CF-3056d89c-f676-4ec8-93a9-f597e77d3602](https://www.contractsfinder.service.gov.uk/Notice/3056d89c-f676-4ec8-93a9-f597e77d3602)
- **Saw** 2022-04-28: NHS STAFFORDSHIRE AND STOKE-ON-TRENT INTEGRATED CARE BOARD, Integrated care board QNC founded 1 July 2022 under the Health and Care Act 2022 (Royal Assent 28 April 2022), replacing clinical commissioning groups. [source](https://www.legislation.gov.uk/ukpga/2022/31/introduction/enacted)  
  **Predicted** If a new integrated care board is founded, expect a call for competition in its own name between 270 and 548 days after its start day (quarters +3 to +5), not in the first 9 months. Window closes 2023-12-31.  
  **Happened** 2023-04-14, 351 days later: NHS Staffordshire and Stoke-on-Trent Integrated Care Board, NHS Staffordshire & Stoke-on-Trent ICB Invitation to Quote for GP/ANP Cover for Marrow House. [CF-d8d91301-6ffb-487f-b2dd-bda8dd30fba5](https://www.contractsfinder.service.gov.uk/Notice/d8d91301-6ffb-487f-b2dd-bda8dd30fba5)
- **Saw** 2022-04-28: NHS LINCOLNSHIRE INTEGRATED CARE BOARD, Integrated care board QJM founded 1 July 2022 under the Health and Care Act 2022 (Royal Assent 28 April 2022), replacing clinical commissioning groups. [source](https://www.legislation.gov.uk/ukpga/2022/31/introduction/enacted)  
  **Predicted** If a new integrated care board is founded, expect a call for competition in its own name between 270 and 548 days after its start day (quarters +3 to +5), not in the first 9 months. Window closes 2023-12-31.  
  **Happened** 2023-08-10, 469 days later: NHS Lincolnshire Integrated Care Board, Social Prescribing Link Workers across Lincolnshire. [CF-a50f596b-f66b-4aae-95cd-e1e4280801a1](https://www.contractsfinder.service.gov.uk/Notice/a50f596b-f66b-4aae-95cd-e1e4280801a1)
- **Saw** 2022-04-28: NHS SOUTH EAST LONDON INTEGRATED CARE BOARD, Integrated care board QKK founded 1 July 2022 under the Health and Care Act 2022 (Royal Assent 28 April 2022), replacing clinical commissioning groups. [source](https://www.legislation.gov.uk/ukpga/2022/31/introduction/enacted)  
  **Predicted** If a new integrated care board is founded, expect a call for competition in its own name between 270 and 548 days after its start day (quarters +3 to +5), not in the first 9 months. Window closes 2023-12-31.  
  **Happened** 2023-04-05, 342 days later: South East London Integrated Care Board (SELICB), PRJ1258 Diabetes Book and Learn (DBL) - Call Centre. [CF-35a39dd3-c1ce-47c3-b9d2-58c51b406894](https://www.contractsfinder.service.gov.uk/Notice/35a39dd3-c1ce-47c3-b9d2-58c51b406894)
- **Saw** 2022-04-28: NHS BIRMINGHAM AND SOLIHULL INTEGRATED CARE BOARD, Integrated care board QHL founded 1 July 2022 under the Health and Care Act 2022 (Royal Assent 28 April 2022), replacing clinical commissioning groups. [source](https://www.legislation.gov.uk/ukpga/2022/31/introduction/enacted)  
  **Predicted** If a new integrated care board is founded, expect a call for competition in its own name between 270 and 548 days after its start day (quarters +3 to +5), not in the first 9 months. Window closes 2023-12-31.  
  **Happened** 2023-10-03, 523 days later: NHS Birmingham & Solihull Integrated Care Board, Provision of Primary Medical Services (APMS)for Hodge Hill Family Practice on behalf of NHS Birmingham & Solihull ICB. [CF-edad20a5-aa1a-48b0-af8d-7da2ce56f1aa](https://www.contractsfinder.service.gov.uk/Notice/edad20a5-aa1a-48b0-af8d-7da2ce56f1aa)

Signals with no tender (false alarms): 2022-04-28 NHS LANCASHIRE AND SOUTH CUMBRIA INTEGRATED CARE BOARD; 2022-04-28 NHS NORTH CENTRAL LONDON INTEGRATED CARE BOARD; 2022-04-28 NHS CORNWALL AND THE ISLES OF SCILLY INTEGRATED CARE BOARD.
Tenders with no signal (misses): [FTS-110185-2026](https://www.find-tender.service.gov.uk/Notice/110185-2026) 2026-11-20; [FTS-108569-2026](https://www.find-tender.service.gov.uk/Notice/108569-2026) 2026-11-16; [FTS-107729-2026](https://www.find-tender.service.gov.uk/Notice/107729-2026) 2026-11-12.

Corpus: 4,720,359 notices (2,120,847 calls), 2014-12-17 to 2026-11-26; plus lab/corpus_extra/w4oc-uk-calls.jsonl (222664 tenders). Thresholds: lab/bench.py, top of file.
