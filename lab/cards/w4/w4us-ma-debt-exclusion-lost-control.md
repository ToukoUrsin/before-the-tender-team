# PARTIAL: Massachusetts (control, expected weak): voters REJECT the debt for a named public building, then a main construction notice for it

**Idea.** Control rule. A lost debt exclusion vote should not be followed by the main construction notice.
**Rule.** If the voters of a Massachusetts town reject a debt exclusion for a named building, expect a Central Register main construction notice from that town for that building within 730 days (control: should be rare).
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Massachusetts Division of Local Services, Gateway report of all Proposition 2 1/2 debt exclusion votes (wins and losses)

**Verdict: PARTIAL.** fails: hit rate (18%, 95% interval 9.3% to 31% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 1.48 (95% interval 0.56 to 3.93) over a baseline of 12%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 2.58 (95% interval 0.77 to 8.58) over a baseline of 6.2%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 73 in the file, 45 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 18%: 8 of 45 (95% interval 9.3% to 31%) |
| Baseline 1: same organisations, random days away from the signal's own window | 12% (organisation level; after the signal: 18%; n=45) |
| Baseline 2: matched organisations without the signal | 6.2% (119 control organisations) |
| Same organisations, same length of time just before the signal | 22% |
| Lift over random days | 1.48 (95% interval 0.56 to 3.93) |
| Lift over matched organisations | 2.58 (95% interval 0.77 to 8.58) |
| Lead time (signal to tender) | median 272.0 days; middle half 74.5 to 396.2; 100% at least 30 days ahead (n=8) |
| Real tenders in scope | 884; caught 12 (1.4%); missed 872 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 61 | 11% (7) | 0.8% (7 of 884) | 2.05 |
| balanced | 730 | 45 | 18% (8) | 1.4% (12 of 884) | 1.48 |
| wide | 1095 | 37 | 22% (8) | 2.0% (18 of 884) | 1.61 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 45 scoreable signals (need 30)
- FAIL **hit rate**: 18%, 95% interval 9.3% to 31% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.48 (95% interval 0.56 to 3.93) over a baseline of 12%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 2.58 (95% interval 0.77 to 8.58) over a baseline of 6.2%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 73 of 73 dates are estimates; scored 30 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 272.0 days (need 30)
- PASS **holds after the cut date**: cut 2022-06-01: before 19% (6 of 31), after 14% (2 of 14)

## Leakage
- Signals with any linked tender: 19. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 73. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2022-06-01: before 19% (6 of 31), after 14% (2 of 14). Holds.

## Organisations
- 44 organisations in the signals, 44 found as buyers in the corpus (44 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2017-06-15: Groton, Debt exclusion vote LOST (247 yes, 1327 no): Bonds For Land Purchase Farmers Row For Senior Center. [source](https://dlsgateway.dor.state.ma.us/reports/rdPage.aspx?rdReport=Votes.Prop2_5.DebtExclusionVotes)  
  **Predicted** If the voters of a Massachusetts town reject a debt exclusion for a named building, expect a Central Register main construction notice from that town for that building within 730 days (control: should be rare). Window closes 2019-06-15.  
  **Happened** 2018-03-14, 272 days later: Groton, Town of, [CR2-GENERAL-BIGBID] New Senior Center. [macr:2018-03-14:g0053](https://archives.lib.state.ma.us/server/api/core/bitstreams/98c07462-dc36-4aab-9d78-a37fe01aa4f0/content#page=31)
- **Saw** 2019-03-28: Hatfield, Debt exclusion vote LOST (94 yes, 109 no): Bonds For Town Hall 2nd Exterior Ramp, Kitchen Expansion And Relocate Building Inspectors Office. [source](https://dlsgateway.dor.state.ma.us/reports/rdPage.aspx?rdReport=Votes.Prop2_5.DebtExclusionVotes)  
  **Predicted** If the voters of a Massachusetts town reject a debt exclusion for a named building, expect a Central Register main construction notice from that town for that building within 730 days (control: should be rare). Window closes 2021-03-27.  
  **Happened** 2019-05-15, 48 days later: Hatfield, Town of, [CR2-GENERAL-BIGBID] Hatfield Memorial Town Hall Phase II Building Improvements Re-Bid. The Project consists of a new, exterior accessible sidewalk and new stair to the first floor . [macr:2019-05-15:g0060](https://archives.lib.state.ma.us/server/api/core/bitstreams/d08d9a54-7ff2-4eb9-8b31-57b82dea6a0d/content#page=34)
- **Saw** 2019-09-12: Charlton, Debt exclusion vote LOST (491 yes, 860 no): Bonds For The New Public Safety Building Construction And Equipment Including All Associate Costs. [source](https://dlsgateway.dor.state.ma.us/reports/rdPage.aspx?rdReport=Votes.Prop2_5.DebtExclusionVotes)  
  **Predicted** If the voters of a Massachusetts town reject a debt exclusion for a named building, expect a Central Register main construction notice from that town for that building within 730 days (control: should be rare). Window closes 2021-09-11.  
  **Happened** 2020-07-29, 321 days later: Charlton, Town of, [CR2-GENERAL-BIGBID] Charlton Public Safety Facility 75 Masonic Home Road, Charlton, MA 01507. [macr:2020-07-29:g0026](https://archives.lib.state.ma.us/server/api/core/bitstreams/67dff3e9-71ef-4f30-aacc-1001de8a91d8/content#page=18)
- **Saw** 2022-06-01: Groveland, Debt exclusion vote LOST (445 yes, 729 no): Bond To Pay Petucket Regional School Annual Assessment. [source](https://dlsgateway.dor.state.ma.us/reports/rdPage.aspx?rdReport=Votes.Prop2_5.DebtExclusionVotes)  
  **Predicted** If the voters of a Massachusetts town reject a debt exclusion for a named building, expect a Central Register main construction notice from that town for that building within 730 days (control: should be rare). Window closes 2024-05-31.  
  **Happened** 2022-07-20, 49 days later: Groveland, Town of, [CR2-GENERAL-PREQUAL] Sidewalk Installation/Reconstruction of Route 97 (School Street) from Parker Street to Gardner Street. The scope of work includes, but is not limited to, minor . [macr:2022-07-20:g0046](https://archives.lib.state.ma.us/server/api/core/bitstreams/8777d18b-231b-40dd-aaba-916de0e0ebf4/content#page=27)
- **Saw** 2024-07-11: Stoughton, Debt exclusion vote LOST (2320 yes, 2884 no): K-5 Elementary School. [source](https://dlsgateway.dor.state.ma.us/reports/rdPage.aspx?rdReport=Votes.Prop2_5.DebtExclusionVotes)  
  **Predicted** If the voters of a Massachusetts town reject a debt exclusion for a named building, expect a Central Register main construction notice from that town for that building within 730 days (control: should be rare). Window closes 2026-07-11.  
  **Happened** 2026-03-25, 622 days later: Stoughton, Town of, [CR2-GENERAL-PREQUAL] Stoughton South Elementary School Trade Prequalification. Construction of a new K-5, all electric, 101,590 SF three-story school located on the 27-acre Town-own. [macr:2026-03-25:g0109](https://archives.lib.state.ma.us/server/api/core/bitstreams/b512b3b2-e96e-4458-92f6-4ca67d66e2e5/content#page=59)

Signals with no tender (false alarms): 2024-07-17 Belchertown; 2021-06-05 Hamilton; 2020-12-31 Orleans.
Tenders with no signal (misses): [macr:2026-11-25:g0031](https://archives.lib.state.ma.us/server/api/core/bitstreams/8c3d2b55-e01b-4f5d-bf4b-4fefcc329504/content#page=20) 2026-11-25; [macr:2026-11-25:g0032](https://archives.lib.state.ma.us/server/api/core/bitstreams/8c3d2b55-e01b-4f5d-bf4b-4fefcc329504/content#page=21) 2026-11-25; [macr:2026-11-25:g0056](https://archives.lib.state.ma.us/server/api/core/bitstreams/8c3d2b55-e01b-4f5d-bf4b-4fefcc329504/content#page=33) 2026-11-25.

Corpus: 4,720,359 notices (2,120,847 calls), 2016-01-06 to 2026-11-25; plus lab/corpus_extra/w4us-ma-central-register.jsonl (67640 tenders). Thresholds: lab/bench.py, top of file.
