# DEAD: UK: National Audit Office report on a named system, building or estate that is ageing, unfit or being replaced

**Idea.** The NAO publishes about 60 value-for-money reports a year. A few are about one named system, building or estate that is at end of life or in a troubled replacement programme. After such a report the owner should tender the replacement or the next stage.
**Rule.** If the UK National Audit Office publishes a report on a named government system, building or estate that is ageing, unfit or being replaced, the owning department publishes a tender, prior notice or market engagement naming that object on Contracts Finder or Find a Tender within 730 days.
**Kind of demand.** not stated. **Join.** same organisation plus the rule. **Source.** National Audit Office, all reports 2021-01 to 2026-11 (392: 309 value-for-money/investigations, 83 financial audits)

**Verdict: DEAD.** no better than the same organisations on a random day: lift 0.91, interval 0.58 to 1.41, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 31 in the file, 24 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 58%: 14 of 24 (95% interval 39% to 76%) |
| Baseline 1: same organisations, random days away from the signal's own window | 65% (organisation level; after the signal: 58%; n=24) |
| Baseline 2: matched organisations without the signal | 1.7% (18 control organisations) |
| Same organisations, same length of time just before the signal | 50% |
| Lift over random days | 0.91 (95% interval 0.58 to 1.41) |
| Lift over matched organisations | 16.11 (95% interval 2.06 to 125.87) |
| Lead time (signal to tender) | median 259.0 days; middle half 116.2 to 397.0; 93% at least 30 days ahead (n=14) |
| Real tenders in scope | 12313; caught 44 (0.4%); missed 12269 |
| Of those in Viran's dataset | 54 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 29 | 31% (9) | 0.2% (23 of 12313) | 0.79 |
| balanced | 730 | 24 | 58% (14) | 0.4% (44 of 12313) | 0.91 |
| wide | 1095 | 19 | 63% (12) | 0.5% (64 of 12313) | 0.95 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 24 scoreable signals (need 30)
- PASS **hit rate**: 58%, 95% interval 39% to 76% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.91 (95% interval 0.58 to 1.41) over a baseline of 65%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 16.11 (95% interval 2.06 to 125.87) over a baseline of 1.7%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 259.0 days (need 30)
- FAIL **holds after the cut date**: cut 2023-06-12: before 57% (8 of 14), after 60% (6 of 10)

## Leakage
- Signals with any linked tender: 18. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-06-12: before 57% (8 of 14), after 60% (6 of 10). Does not hold.

## Organisations
- 19 organisations in the signals, 19 found as buyers in the corpus (19 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-02-03: Ministry of Defence, NAO report: Improving Single Living Accommodation | object: Single Living Accommodation blocks (poor condition) (NAO-23572). [source](https://www.nao.org.uk/reports/improving-single-living-accommodation/)  
  **Predicted** If the UK National Audit Office publishes a report on a named government system, building or estate that is ageing, unfit or being replaced, the owning department publishes a tender, prior notice or market engagement naming that object on Contracts Finder or Find a Tender within 730 days. Window closes 2023-02-03.  
  **Happened** 2021-05-24, 110 days later: MINISTRY OF DEFENCE, RAF Digby Single Living Accommodation - ITT. [cf:df3443bf-931f-4661-8316-2325e454afef](https://www.contractsfinder.service.gov.uk/Notice/df3443bf-931f-4661-8316-2325e454afef)
- **Saw** 2022-01-28: Nuclear Decommissioning Authority, NAO report: The decommissioning of the AGR nuclear power stations | object: AGR stations decommissioning (NAO-23470). [source](https://www.nao.org.uk/reports/the-decommissioning-of-the-agr-nuclear-power-stations/)  
  **Predicted** If the UK National Audit Office publishes a report on a named government system, building or estate that is ageing, unfit or being replaced, the owning department publishes a tender, prior notice or market engagement naming that object on Contracts Finder or Find a Tender within 730 days. Window closes 2024-01-28.  
  **Happened** 2023-11-01, 642 days later: Magnox Ltd, PIN - HR Permanent Recruitment. [cf:eaf05ea5-0ad4-4d06-add0-8133dd43c813](https://www.contractsfinder.service.gov.uk/Notice/eaf05ea5-0ad4-4d06-add0-8133dd43c813)
- **Saw** 2022-11-30: Cabinet Office, NAO report: Government Shared Services | object: Shared-service ERP systems of the five clusters (NAO-48843). [source](https://www.nao.org.uk/reports/government-shared-services/)  
  **Predicted** If the UK National Audit Office publishes a report on a named government system, building or estate that is ageing, unfit or being replaced, the owning department publishes a tender, prior notice or market engagement naming that object on Contracts Finder or Find a Tender within 730 days. Window closes 2024-11-29.  
  **Happened** 2023-12-20, 385 days later: Crown Commercial Service, Back Office Software 2. [cf:99ec45ea-af2a-4e0d-bc6e-77317fc50427](https://www.contractsfinder.service.gov.uk/Notice/99ec45ea-af2a-4e0d-bc6e-77317fc50427)
- **Saw** 2023-01-18: Cabinet Office, NAO report: Investigation into the performance of UK Security Vetting | object: National Security Vetting System (NAO-49512). [source](https://www.nao.org.uk/reports/investigation-into-the-performance-of-uk-security-vetting/)  
  **Predicted** If the UK National Audit Office publishes a report on a named government system, building or estate that is ageing, unfit or being replaced, the owning department publishes a tender, prior notice or market engagement naming that object on Contracts Finder or Find a Tender within 730 days. Window closes 2025-01-17.  
  **Happened** 2023-07-31, 194 days later: Cabinet Office, Host, manage, maintain and running of The National Security Vetting SystemHost, manage, maintain and running of The National Security Vetting System. [cf:de45274e-3738-4bef-adba-e11ad3d6d0f7](https://www.contractsfinder.service.gov.uk/Notice/de45274e-3738-4bef-adba-e11ad3d6d0f7)
- **Saw** 2023-03-08: Home Office, NAO report: Progress with delivering the Emergency Services Network | object: Emergency Services Network (Airwave replacement) (NAO-50292). [source](https://www.nao.org.uk/reports/progress-with-delivering-the-emergency-services-network/)  
  **Predicted** If the UK National Audit Office publishes a report on a named government system, building or estate that is ageing, unfit or being replaced, the owning department publishes a tender, prior notice or market engagement naming that object on Contracts Finder or Find a Tender within 730 days. Window closes 2025-03-07.  
  **Happened** 2023-05-18, 71 days later: Home Office, ESN Calibrated Testing Solution. [cf:06296d6a-cabb-418c-a336-ee3ab181505e](https://www.contractsfinder.service.gov.uk/Notice/06296d6a-cabb-418c-a336-ee3ab181505e)

Signals with no tender (false alarms): 2021-06-11 Ministry of Defence (NAO-23609); 2022-12-06 Department for Environment, Food & Rural Affairs (NAO-49012); 2023-06-28 Department for Education (NAO-52027).
Tenders with no signal (misses): [FTS-112227-2026](https://www.find-tender.service.gov.uk/Notice/112227-2026) 2026-11-26; [FTS-112116-2026](https://www.find-tender.service.gov.uk/Notice/112116-2026) 2026-11-26; [FTS-112267-2026](https://www.find-tender.service.gov.uk/Notice/112267-2026) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2019-01-01 to 2026-11-27; plus lab/corpus_extra/w4sa-audits-uk-central-cf-fts.jsonl (81608 tenders). Thresholds: lab/bench.py, top of file.
