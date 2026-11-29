# PARTIAL: UK: national infrastructure consent register, step 'decision' (public applicants)

**Idea.** When a public body's nationally significant infrastructure project reaches the step 'development consent decision issued' in the Planning Inspectorate register, a call for tenders from that body naming the scheme follows.
**Rule.** If a public applicant's project reaches the step 'development consent decision issued' in the national infrastructure register, expect a call for tenders from that applicant naming the scheme within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Planning Inspectorate, register of nationally significant infrastructure projects (CSV download, Open Government Licence)

**Verdict: PARTIAL.** fails: hit rate (2.7%, 95% interval 0.5% to 14% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 0.32 (95% interval 0.05 to 1.90) over a baseline of 11%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 3.00 (95% interval 0.13 to 71.35) over a baseline of 0%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2022-11-16: before 3.7% (1 of 27), after 0% (0 of 10))

| | |
|---|---|
| Signals | 48 in the file, 37 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 2.7%: 1 of 37 (95% interval 0.5% to 14%) |
| Baseline 1: same organisations, random days away from the signal's own window | 11% (organisation level; after the signal: 2.7%; n=37) |
| Baseline 2: matched organisations without the signal | 0% (48 control organisations) |
| Same organisations, same length of time just before the signal | 9.7% |
| Lift over random days | 0.32 (95% interval 0.05 to 1.90) |
| Lift over matched organisations | 3.00 (95% interval 0.13 to 71.35) |
| Lead time (signal to tender) | median 131.0 days; middle half 131.0 to 131.0; 100% at least 30 days ahead (n=1) |
| Real tenders in scope | 57; caught 6 (11%); missed 51 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 44 | 4.5% (2) | 7.0% (4 of 57) | 0.73 |
| balanced | 730 | 37 | 2.7% (1) | 11% (6 of 57) | 0.32 |
| wide | 1095 | 30 | 3.3% (1) | 12% (7 of 57) | 0.46 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 37 scoreable signals (need 30)
- FAIL **hit rate**: 2.7%, 95% interval 0.5% to 14% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.32 (95% interval 0.05 to 1.90) over a baseline of 11%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 3.00 (95% interval 0.13 to 71.35) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 131.0 days (need 30)
- FAIL **holds after the cut date**: cut 2022-11-16: before 3.7% (1 of 27), after 0% (0 of 10)

## Leakage
- Signals with any linked tender: 2. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2022-11-16: before 3.7% (1 of 27), after 0% (0 of 10). Does not hold.

## Organisations
- 18 organisations in the signals, 16 found as buyers in the corpus (14 exact name, 1 by name inside name, 1 by key words, 0 by national id); 2 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2017-02-24: North London Waste Authority, decision: North London Heat and Power Project (EN01 - Generating Stations) (EN010071). [source](https://national-infrastructure-consenting.planninginspectorate.gov.uk/projects/EN010071)  
  **Predicted** If a public applicant's project reaches the step 'development consent decision issued' in the national infrastructure register, expect a call for tenders from that applicant naming the scheme within 730 days. Window closes 2019-02-24.  
  **Happened** 2017-07-05, 131 days later: North London Waste Authority, Planning Consultancy Services.. [ted:256852-2017](https://ted.europa.eu/en/notice/-/detail/256852-2017)

Signals with no tender (false alarms): 2024-09-12 National Grid Electricity Transmission (NGET) Plc (EN020002); 2023-07-14 Highways England (TR010025); 2022-06-22 Highways England (TR010040).
Tenders with no signal (misses): [FTS-096995-2026](https://www.find-tender.service.gov.uk/Notice/096995-2026) 2026-10-14; [FTS-097092-2026](https://www.find-tender.service.gov.uk/Notice/097092-2026) 2026-10-14; [FTS-097121-2026](https://www.find-tender.service.gov.uk/Notice/097121-2026) 2026-10-14.

Corpus: 4,720,359 notices (2,120,847 calls), 2016-11-29 to 2026-11-20; plus lab/corpus_extra/w4pi-uk-nsip-scheme-notices.jsonl (304 tenders). Thresholds: lab/bench.py, top of file.
