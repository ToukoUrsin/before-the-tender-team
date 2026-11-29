# PROVEN: UK: preliminary market engagement notices (Find a Tender UK2), same procurement (construction only)

**Idea.** A UK buyer that wants to talk to the market before buying publishes a preliminary market engagement notice; the tender notice later appears under the same procurement identifier. It is the same procurement, like a prior notice, but it is outside TED.
**Rule.** If a UK buyer publishes a preliminary market engagement notice (UK2), expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** Find a Tender, OCDS bulk files of the Open Contracting Data Registry (publication 41); the same data is in the Find a Tender OCDS API (no key, Open Government Licence v3.0)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 1846 in the file, 779 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 41%: 319 of 779 (95% interval 38% to 44%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | 81% (305 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | 1.21 (95% interval 1.17 to 1.25) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 272 of 882 codes ever seen in a notice |
| Lead time (signal to tender) | median 83.0 days; middle half 42.0 to 157.0; 83% at least 30 days ahead (n=319) |
| Real tenders in scope | 14457; caught 616 (4.3%); missed 13841 |
| Of those in Viran's dataset | 101 in scope, 2 caught |

## What to tune: how long we wait for the tender notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 1304 | 33% (432) | 3.6% (521 of 14457) | 1.05 |
| balanced | 365 | 779 | 41% (319) | 4.3% (616 of 14457) | n/a |
| wide | 540 | 255 | 44% (113) | 4.4% (633 of 14457) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 779 scoreable signals (need 30)
- PASS **hit rate**: 41%, 95% interval 38% to 44% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 14 of 655 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 2.1% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 83.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-09-10: before 42% (231 of 545), after 38% (88 of 234)

## Leakage
- Signals with any linked tender: 655. Tender on or before the signal (and none after): 14. Same procedure as the signal: 0. Share not ahead: 2.1%.
- Hits inside 7 days: 6 (1.9%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 882; already in a notice on or before the signal date: 272; only ever in awards, direct awards or prior notices (no call): 227.

## Out of time
- cut 2025-09-10: before 42% (231 of 545), after 38% (88 of 234). Holds.

## Organisations
- 666 organisations in the signals, 666 found as buyers in the corpus (666 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-04-17: International Nuclear Services Limited, Provision to Design & Build a Universal Transport Container | CPV 71300000 (OCDS-H6VHTK-05048F). [source](https://www.find-tender.service.gov.uk/Notice/015787-2025)  
  **Predicted** If a UK buyer publishes a preliminary market engagement notice (UK2), expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days. Window closes 2026-04-17.  
  **Happened** 2025-05-09, 22 days later: International Nuclear Services Limited, Provision to Design & Build a Universal Transport Container. [FTS-020073-2025](https://www.find-tender.service.gov.uk/Notice/020073-2025)
- **Saw** 2025-04-22: GREAT BRITISH ENERGY - NUCLEAR, Owner's Engineer | CPV 71300000 71500000 71600000 79417000 (OCDS-H6VHTK-0505A0). [source](https://www.find-tender.service.gov.uk/Notice/016232-2025)  
  **Predicted** If a UK buyer publishes a preliminary market engagement notice (UK2), expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days. Window closes 2026-04-22.  
  **Happened** 2025-06-03, 42 days later: GREAT BRITISH ENERGY - NUCLEAR, Owner's Engineer. [FTS-029471-2025](https://www.find-tender.service.gov.uk/Notice/029471-2025)
- **Saw** 2025-05-20: East Devon District Council, ED0373-25 Sidmouth & East Beach Coastal Defence Scheme, Engineering Construction Works. | CPV 45244000 45245000 45220000 45241000 45243000 45246000 (OCDS-H6VHTK-051908). [source](https://www.find-tender.service.gov.uk/Notice/023331-2025)  
  **Predicted** If a UK buyer publishes a preliminary market engagement notice (UK2), expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days. Window closes 2026-05-20.  
  **Happened** 2026-01-23, 248 days later: East Devon District Council, ED0373-25 Sidmouth & East Beach Coastal Defence Scheme, Engineering Construction Works.. [FTS-006110-2026](https://www.find-tender.service.gov.uk/Notice/006110-2026)
- **Saw** 2025-06-24: Warwickshire County Council, Nuneaton Library and Business Centre (Nuneaton LABC) | CPV 45000000 (OCDS-H6VHTK-0552E2). [source](https://www.find-tender.service.gov.uk/Notice/034855-2025)  
  **Predicted** If a UK buyer publishes a preliminary market engagement notice (UK2), expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days. Window closes 2026-06-24.  
  **Happened** 2025-11-28, 157 days later: Warwickshire County Council, Nuneaton Library and Business Centre (Nuneaton LABC). [FTS-078131-2025](https://www.find-tender.service.gov.uk/Notice/078131-2025)
- **Saw** 2025-10-28: Ulster University, Centre for Digital Healthcare Technology Main Build | CPV 45000000 45200000 45210000 (OCDS-H6VHTK-05D5BA). [source](https://www.find-tender.service.gov.uk/Notice/069162-2025)  
  **Predicted** If a UK buyer publishes a preliminary market engagement notice (UK2), expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days. Window closes 2026-10-28.  
  **Happened** 2026-01-19, 83 days later: Ulster University, Centre for Digital Healthcare Technology Main Build. [FTS-004556-2026](https://www.find-tender.service.gov.uk/Notice/004556-2026)

Signals with no tender (false alarms): 2025-02-26 London Stadium 185 Limited (OCDS-H6VHTK-04E814); 2025-06-06 GENTOO GROUP LIMITED (OCDS-H6VHTK-054419); 2025-09-09 Home Office (OCDS-H6VHTK-05967E).
Tenders with no signal (misses): [FTS-112273-2026](https://www.find-tender.service.gov.uk/Notice/112273-2026) 2026-11-26; [FTS-111927-2026](https://www.find-tender.service.gov.uk/Notice/111927-2026) 2026-11-26; [FTS-112188-2026](https://www.find-tender.service.gov.uk/Notice/112188-2026) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-02-24 to 2026-11-26; plus lab/corpus_extra/w4-exhaust-mkt-uk-fts.jsonl (77378 tenders). Thresholds: lab/bench.py, top of file.
