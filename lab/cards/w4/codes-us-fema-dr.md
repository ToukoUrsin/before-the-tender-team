# PARTIAL: United States: FEMA disaster declaration number, then the FEMA notice on SAM.gov quoting it

**Idea.** Every presidential disaster or emergency declaration gets a number (DR-4673-FL); FEMA quotes it in the solicitations it posts for that disaster (portable toilets, guards, housing leases, generators).
**Rule.** If FEMA issues a major disaster or emergency declaration number, expect a SAM.gov solicitation quoting that number within 365 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** OpenFEMA: FEMA Web Disaster Declarations

**Verdict: PARTIAL.** fails: lead time (median 16.0 days (need 30))

| | |
|---|---|
| Signals | 501 in the file, 435 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 15%: 67 of 435 (95% interval 12% to 19%) |
| Baseline 1: same organisations, random days away from the signal's own window | 100% (organisation level; after the signal: 100%; n=435) |
| Baseline 2: matched organisations without the signal | 20% (5 control organisations) |
| Same organisations, same length of time just before the signal | 100% |
| Lift over random days | 1.00 (95% interval 1.00 to 1.00) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 5.06 (95% interval 4.19 to 6.11) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 3 of 90 codes ever seen in a notice |
| Lead time (signal to tender) | median 16.0 days; middle half 9.0 to 40.5; 33% at least 30 days ahead (n=67) |
| Real tenders in scope | 229; caught 155 (68%); missed 74 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 60 | 477 | 12% (58) | 52% (118 of 229) | 1.03 |
| balanced | 180 | 435 | 15% (67) | 68% (155 of 229) | 1.00 |
| wide | 365 | 404 | 16% (65) | 70% (161 of 229) | 1.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 435 scoreable signals (need 30)
- PASS **hit rate**: 15%, 95% interval 12% to 19% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 1 of 71 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.00 (95% interval 1.00 to 1.00) over a baseline of 100%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 1.4% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 16.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-08-21: before 17% (51 of 304), after 12% (16 of 131)

## Leakage
- Signals with any linked tender: 71. Tender on or before the signal (and none after): 1. Same procedure as the signal: 0. Share not ahead: 1.4%.
- Hits inside 7 days: 11 (16%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 90; already in a notice on or before the signal date: 3; only ever in awards, direct awards or prior notices (no call): 19.

## Out of time
- cut 2024-08-21: before 17% (51 of 304), after 12% (16 of 131). Holds.

## Organisations
- 1 organisations in the signals, 1 found as buyers in the corpus (1 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-09-22: Federal Emergency Management Agency, DR-4671-PR Hurricane Fiona, Puerto Rico (major disaster declaration; incident type Hurricane) (DR-4671). [source](https://www.fema.gov/disaster/4671)  
  **Predicted** If FEMA issues a major disaster or emergency declaration number, expect a SAM.gov solicitation quoting that number within 365 days. Window closes 2023-03-21.  
  **Happened** 2022-10-01, 9 days later: FEDERAL EMERGENCY MANAGEMENT AGENCY, W--OPTION - Lease Box trucks to support DR4671-PR. [sam:606bcd7154c740df8052e099e9328f36](https://sam.gov/opp/606bcd7154c740df8052e099e9328f36/view)
- **Saw** 2023-08-12: Federal Emergency Management Agency, DR-4727-MS Severe Storms, Straight-Line Winds, And Tornadoes., Mississippi (major disaster declaration; incident type Severe Storm) (DR-4727). [source](https://www.fema.gov/disaster/4727)  
  **Predicted** If FEMA issues a major disaster or emergency declaration number, expect a SAM.gov solicitation quoting that number within 365 days. Window closes 2024-02-08.  
  **Happened** 2023-08-17, 5 days later: FEDERAL EMERGENCY MANAGEMENT AGENCY, 70FBR423Q00000174 Sign Language/Cart Services - DR4727-MS. [sam:fffe63d79e22453eb3e51c1268aa1bac](https://sam.gov/opp/fffe63d79e22453eb3e51c1268aa1bac/view)
- **Saw** 2024-05-01: Federal Emergency Management Agency, DR-4776-OK Severe Storms, Straight-Line Winds, Tornadoes, And Flooding, Oklahoma (major disaster declaration; incident type Tornado) (DR-4776). [source](https://www.fema.gov/disaster/4776)  
  **Predicted** If FEMA issues a major disaster or emergency declaration number, expect a SAM.gov solicitation quoting that number within 365 days. Window closes 2024-10-28.  
  **Happened** 2024-05-17, 16 days later: FEDERAL EMERGENCY MANAGEMENT AGENCY, Janitorial Services DR-4776-OK. [sam:904744dd87cd40ca9c193e0fb36e9857](https://sam.gov/opp/904744dd87cd40ca9c193e0fb36e9857/view)
- **Saw** 2025-05-23: Federal Emergency Management Agency, DR-4874-MS Severe Storms, Straight-Line Winds, Tornadoes, And Flooding, Mississippi (major disaster declaration; incident type Severe Storm) (DR-4874). [source](https://www.fema.gov/disaster/4874)  
  **Predicted** If FEMA issues a major disaster or emergency declaration number, expect a SAM.gov solicitation quoting that number within 365 days. Window closes 2025-11-19.  
  **Happened** 2025-06-30, 38 days later: FEDERAL EMERGENCY MANAGEMENT AGENCY, 70FBR425Q00000159 Copier Rental - DR4874-MS. [sam:9bc8ecc92a8e4d52876bc8a4f6d8f975](https://sam.gov/opp/9bc8ecc92a8e4d52876bc8a4f6d8f975/view)
- **Saw** 2026-02-06: Federal Emergency Management Agency, DR-4898-TN Severe Winter Storm, Tennessee (major disaster declaration; incident type Winter Storm) (DR-4898). [source](https://www.fema.gov/disaster/4898)  
  **Predicted** If FEMA issues a major disaster or emergency declaration number, expect a SAM.gov solicitation quoting that number within 365 days. Window closes 2026-08-05.  
  **Happened** 2026-04-14, 67 days later: FEDERAL EMERGENCY MANAGEMENT AGENCY, Level II Armed Security Guard Service. [sam:4a94ef24a7164f46a28dfbafa3d84869](https://sam.gov/opp/4a94ef24a7164f46a28dfbafa3d84869/view)

Signals with no tender (false alarms): 2020-10-08 Federal Emergency Management Agency (EM-3547); 2022-10-01 Federal Emergency Management Agency (DR-4675); 2024-08-07 Federal Emergency Management Agency (EM-3608).
Tenders with no signal (misses): [sam:6a4f4e775cc846acb6ec299db0477c9c](https://sam.gov/opp/6a4f4e775cc846acb6ec299db0477c9c/view) 2026-11-18; [ted:747055-2026](https://ted.europa.eu/en/notice/-/detail/747055-2026) 2026-10-28; [ted:748376-2026](https://ted.europa.eu/en/notice/-/detail/748376-2026) 2026-10-28.

Corpus: 4,720,359 notices (2,120,847 calls), 2020-10-05 to 2026-11-18; plus lab/corpus_extra/w4ca-us-fema-dr.jsonl (425 tenders). Thresholds: lab/bench.py, top of file.
