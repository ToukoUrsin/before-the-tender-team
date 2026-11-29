# PARTIAL: A direct award or contract change that gives the buyer's own merger as the reason

**Idea.** A merged body that prolongs an inherited contract 'because of the merger' has told the market that the joint tender is still to come.
**Rule.** If a buyer publishes a direct award or contract change for a service or supply contract (not an IT system) and gives its own merger, founding or take-over of another body as the reason, expect an open call from the same buyer for the same object within 730 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** Find a Tender and Contracts Finder: direct-award, award-without-call and contract-change notices whose justification names the buyer's own merger, founding or reorganisation

**Verdict: PARTIAL.** fails: hit rate (8.5%, 95% interval 3.9% to 17% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 1.28 (95% interval 0.42 to 3.91) over a baseline of 6.4%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 5.00 (95% interval 0.78 to 31.94) over a baseline of 1.1%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2023-03-10: before 10% (5 of 50), after 4.8% (1 of 21))

| | |
|---|---|
| Signals | 165 in the file, 71 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 8.5%: 6 of 71 (95% interval 3.9% to 17%) |
| Baseline 1: same organisations, random days away from the signal's own window | 6.4% (organisation level; after the signal: 8.5%; n=71) |
| Baseline 2: matched organisations without the signal | 1.1% (292 control organisations) |
| Same organisations, same length of time just before the signal | 9.9% |
| Lift over random days | 1.28 (95% interval 0.42 to 3.91) |
| Lift over matched organisations | 5.00 (95% interval 0.78 to 31.94) |
| Lead time (signal to tender) | median 376.5 days; middle half 286.5 to 477.8; 100% at least 30 days ahead (n=6) |
| Real tenders in scope | 9743; caught 10 (0.1%); missed 9733 |
| Of those in Viran's dataset | 3 in scope, 0 caught |

## What to tune: what kind of contract was prolonged or topped up
Fewer false alarms: keep only the strictest source. Fewer misses: add the looser sources.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | ["service or maintenance contract"] | 70 | 7.1% (5) | 0.1% (9 of 9743) | 1.09 |
| balanced | ["service or maintenance contract", "supply contract"] | 71 | 8.5% (6) | 0.1% (10 of 9743) | 1.28 |
| wide | ["service or maintenance contract", "supply contract", "IT system"] | 77 | 7.8% (6) | 0.1% (10 of 9743) | 1.28 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 71 scoreable signals (need 30)
- FAIL **hit rate**: 8.5%, 95% interval 3.9% to 17% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.28 (95% interval 0.42 to 3.91) over a baseline of 6.4%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 5.00 (95% interval 0.78 to 31.94) over a baseline of 1.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 376.5 days (need 30)
- FAIL **holds after the cut date**: cut 2023-03-10: before 10% (5 of 50), after 4.8% (1 of 21)

## Leakage
- Signals with any linked tender: 10. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 142.

## Out of time
- cut 2023-03-10: before 10% (5 of 50), after 4.8% (1 of 21). Does not hold.

## Organisations
- 118 organisations in the signals, 113 found as buyers in the corpus (111 exact name, 2 by name inside name, 0 by key words, 0 by national id); 5 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-01-08: NHS City and Hackney Clinical Commissioning Group, Direct award or contract change justified by the buyer's own merger or founding: Bereavement service (PRJ-1005 City and Hackney CCG Bereavement Service) (000416-2021). [source](https://www.find-tender.service.gov.uk/Notice/000416-2021)  
  **Predicted** If a buyer publishes a direct award or contract change for a service or supply contract (not an IT system) and gives its own merger, founding or take-over of another body as the reason, expect an open call from the same buyer for the same object within 730 days. Window closes 2023-01-08.  
  **Happened** 2022-05-11, 488 days later: NHS North East London ICB, PRJ-1125 NEL  Bereavement Service for City and Hackney. [FTS-ocds-h6vhtk-0335da](https://www.find-tender.service.gov.uk/api/1.0/ocdsRecordPackages/ocds-h6vhtk-0335da)
- **Saw** 2022-02-02: Stratford-On-Avon District Council, Direct award or contract change justified by the buyer's own merger or founding: Grounds maintenance (Grounds Maintenance Contract Extension) (002955-2022). [source](https://www.find-tender.service.gov.uk/Notice/002955-2022)  
  **Predicted** If a buyer publishes a direct award or contract change for a service or supply contract (not an IT system) and gives its own merger, founding or take-over of another body as the reason, expect an open call from the same buyer for the same object within 730 days. Window closes 2024-02-02.  
  **Happened** 2023-04-25, 447 days later: Stratford District Council (SDC), SDC - Grounds Maintenance Contract. [CF-7540a7c1-abeb-483c-a5cf-93dc208d02a5](https://www.contractsfinder.service.gov.uk/Notice/7540a7c1-abeb-483c-a5cf-93dc208d02a5)
- **Saw** 2022-03-18: NHS Mid Essex Clinical Commissioning Group, Direct award or contract change justified by the buyer's own merger or founding: Termination of pregnancy services (Mid and South Essex Termination of Pregnancy Services) (007495-2022). [source](https://www.find-tender.service.gov.uk/Notice/007495-2022)  
  **Predicted** If a buyer publishes a direct award or contract change for a service or supply contract (not an IT system) and gives its own merger, founding or take-over of another body as the reason, expect an open call from the same buyer for the same object within 730 days. Window closes 2024-03-17.  
  **Happened** 2023-01-18, 306 days later: NHS Mid and South Essex Integrated Care Board, Termination of Pregnancy Services (TOPS) for NHS MSE ICB. [FTS-ocds-h6vhtk-0399f6](https://www.find-tender.service.gov.uk/api/1.0/ocdsRecordPackages/ocds-h6vhtk-0399f6)
- **Saw** 2022-10-17: Foreign Commonwealth and Development Office, Direct award or contract change justified by the buyer's own merger or founding: Hardship and cost of living data processing and provision (Hardship and Cost of Living Data Processing and Provision) (029106-2022). [source](https://www.find-tender.service.gov.uk/Notice/029106-2022)  
  **Predicted** If a buyer publishes a direct award or contract change for a service or supply contract (not an IT system) and gives its own merger, founding or take-over of another body as the reason, expect an open call from the same buyer for the same object within 730 days. Window closes 2024-10-16.  
  **Happened** 2023-07-24, 280 days later: Foreign Commonwealth and Development Office, Hardship and Cost of Living Data Processing & Provision. [CF-8ba5f0c0-a8e9-4226-8175-5abbc590221e](https://www.contractsfinder.service.gov.uk/Notice/8ba5f0c0-a8e9-4226-8175-5abbc590221e)
- **Saw** 2023-06-06: NHS Cheshire and Merseyside Integrated Care Board, Direct award or contract change justified by the buyer's own merger or founding: Alternative provider medical services contract (GP practice) (NHS Cheshire & Merseyside Integrated Care Board – APMS Contract – Old Hall Surgery) (016012-2023). [source](https://www.find-tender.service.gov.uk/Notice/016012-2023)  
  **Predicted** If a buyer publishes a direct award or contract change for a service or supply contract (not an IT system) and gives its own merger, founding or take-over of another body as the reason, expect an open call from the same buyer for the same object within 730 days. Window closes 2025-06-05.  
  **Happened** 2024-02-03, 242 days later: NHS Cheshire and Merseyside ICB, Cheshire West APMS, Homeless and SAS ITT. [FTS-ocds-h6vhtk-03f91d](https://www.find-tender.service.gov.uk/api/1.0/ocdsRecordPackages/ocds-h6vhtk-03f91d)

Signals with no tender (false alarms): 2021-01-08 NHS City and Hackney Clinical Commissioning Group (000391-2021); 2021-04-29 NHS North West London Clinical Commissioning Group (D678EEFB-0786-431B-9CC6-2F999816ADC3); 2022-12-13 Bournemouth Christchurch and Poole Council (035204-2022).
Tenders with no signal (misses): [FTS-112313-2026](https://www.find-tender.service.gov.uk/Notice/112313-2026) 2026-11-26; [FTS-112085-2026](https://www.find-tender.service.gov.uk/Notice/112085-2026) 2026-11-26; [FTS-111908-2026](https://www.find-tender.service.gov.uk/Notice/111908-2026) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2014-12-17 to 2026-11-26; plus lab/corpus_extra/w4oc-uk-calls-r4.jsonl (262817 tenders). Thresholds: lab/bench.py, top of file.
