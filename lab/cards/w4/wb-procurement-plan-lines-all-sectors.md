# PARTIAL: World Bank: every not-yet-launched line in borrowers' published procurement plans (goods, works, services)

**Idea.** Every World Bank project publishes a procurement plan listing each contract with a reference number before it is tendered; the notice later quotes the same reference.
**Rule.** If a published plan lists a line that has not been launched, expect a World Bank notice (bid invitation or request for expressions of interest) quoting the same reference within 540 days of the plan.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** World Bank Documents and Reports, procurement plans (STEP exports)

**Verdict: PARTIAL.** fails: hit rate (5.5%, 95% interval 5.1% to 5.8% (lower end must reach 10%)); fails: the code is not in tenders before the signal (797 of 2293 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 2.27 (95% interval 2.22 to 2.32) over a baseline of 31%; need 1.5 with the lower end above 1.2); fails: signal really ahead of the tender (35% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%))

| | |
|---|---|
| Signals | 25964 in the file, 19507 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 5.5%: 1065 of 19507 (95% interval 5.1% to 5.8%) |
| Baseline 1: same organisations, random days away from the signal's own window | 31% (organisation level; after the signal: 71%; n=19206) |
| Baseline 2: matched organisations without the signal | 22% (1651 control organisations) |
| Same organisations, same length of time just before the signal | 77% |
| Lift over random days | 2.27 (95% interval 2.22 to 2.32) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 3.16 (95% interval 3.08 to 3.25) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 3199 of 9138 codes ever seen in a notice |
| Lead time (signal to tender) | median 89.0 days; middle half 39.0 to 196.0; 78% at least 30 days ahead (n=1065) |
| Real tenders in scope | 0; caught 0 (n/a); missed 0 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 25964 | 5.1% (1329) | n/a (0 of 0) | 2.47 |
| balanced | 540 | 19507 | 5.5% (1065) | n/a (0 of 0) | 2.27 |
| wide | 730 | 4646 | 6.9% (319) | n/a (0 of 0) | 1.71 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 19507 scoreable signals (need 30)
- FAIL **hit rate**: 5.5%, 95% interval 5.1% to 5.8% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 797 of 2293 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 2.27 (95% interval 2.22 to 2.32) over a baseline of 31%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- FAIL **signal really ahead of the tender**: 35% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 89.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-12-31: before 5.4% (743 of 13660), after 5.5% (322 of 5847)

## Leakage
- Signals with any linked tender: 2293. Tender on or before the signal (and none after): 793. Same procedure as the signal: 0. Share not ahead: 35%.
- Hits inside 7 days: 52 (4.9%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 9138; already in a notice on or before the signal date: 3199; only ever in awards, direct awards or prior notices (no call): 6845.

## Out of time
- cut 2024-12-31: before 5.4% (743 of 13660), after 5.5% (322 of 5847). Holds.

## Organisations
- 990 organisations in the signals, 986 found as buyers in the corpus (986 exact name, 0 by name inside name, 0 by key words, 0 by national id); 4 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-10-31: World Bank project P179918 (South Sudan),  Procurement of IT Equipment for the Jebel PIU Offices at e Ministry of Roads and Bridges | method RFQ | status PendingImplementation (SS-MOTRB-423121-GO-RFQ). [source](http://documents.worldbank.org/curated/en/099103124102027517)  
  **Predicted** If a published plan lists a line that has not been launched, expect a World Bank notice (bid invitation or request for expressions of interest) quoting the same reference within 540 days of the plan. Window closes 2026-04-24.  
  **Happened** 2025-05-15, 196 days later: World Bank project P179918 (South Sudan), Procurement of IT Equipment for the Jebel PIU Offices at the Ministry of Roads and Bridges. [OP00357819](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00357819)
- **Saw** 2024-12-18: World Bank project P171449 (Mozambique), C onstruction of SW Recovery IDCenters | method RFB | status not readable (MZ-CMM-357030-CW-RFB). [source](http://documents.worldbank.org/curated/en/099121824112528497)  
  **Predicted** If a published plan lists a line that has not been launched, expect a World Bank notice (bid invitation or request for expressions of interest) quoting the same reference within 540 days of the plan. Window closes 2026-06-11.  
  **Happened** 2025-12-05, 352 days later: World Bank project P171449 (Mozambique), Construction of SW buyback Centers. [OP00413978](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00413978)
- **Saw** 2025-04-10: World Bank project P177093 (South Sudan),  Senior Financial Management ISpecialist | method INDV | status PendingImplementation (SS-MOFP-484217-CS-INDV). [source](http://documents.worldbank.org/curated/en/099041025031513412)  
  **Predicted** If a published plan lists a line that has not been launched, expect a World Bank notice (bid invitation or request for expressions of interest) quoting the same reference within 540 days of the plan. Window closes 2026-10-02.  
  **Happened** 2025-07-08, 89 days later: World Bank project P177093 (South Sudan), Senior Financial Management Specialist. [OP00367023](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00367023)
- **Saw** 2025-04-16: World Bank project P163328 (India),  / Procurement for fabricationof Interceptor vehicles to Support Enforcement Operations of HP Police. | method RFB | status PendingImplementation (IN-HPRIDC-483504-GO-RFB). [source](http://documents.worldbank.org/curated/en/099041625071542192)  
  **Predicted** If a published plan lists a line that has not been launched, expect a World Bank notice (bid invitation or request for expressions of interest) quoting the same reference within 540 days of the plan. Window closes 2026-10-08.  
  **Happened** 2025-04-28, 12 days later: World Bank project P163328 (India), Procurement for fabrication of Interceptor vehicles to Support Enforcement Operations of HP Police.. [OP00354437](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00354437)
- **Saw** 2025-06-05: World Bank project P168115 (Somalia, Federal Republic of), C onsultancy to Develop Com IDAmunication and Engagement Strategy for DPA | method CQS | status PendingImplementation (SO-MOF-492029-CS-CQS). [source](http://documents.worldbank.org/curated/en/099060525055510781)  
  **Predicted** If a published plan lists a line that has not been launched, expect a World Bank notice (bid invitation or request for expressions of interest) quoting the same reference within 540 days of the plan. Window closes 2026-11-27.  
  **Happened** 2025-07-14, 39 days later: World Bank project P168115 (Somalia), Consultancy to Develop Communication and Engagement Strategy for DPA. [OP00368074](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00368074)

Signals with no tender (false alarms): 2024-12-17 World Bank project P179507 (Zambia) (ZM-MCTI-460038-NC-RFQ); 2024-11-13 World Bank project P172800 (Cote d'Ivoire) (CI-BCP-EMPLOI-390181-NC-DIR); 2024-12-19 World Bank project P178954 (Malawi) (MW-BWB-447498-NC-RFQ).

Corpus: 4,720,359 notices (2,120,847 calls), 2015-01-01 to 2026-11-27; plus lab/corpus_extra/wb-procurement-notices-all.jsonl (398912 tenders). Thresholds: lab/bench.py, top of file.
