# DEAD: Ireland: lobbying return of a known public-contract winner that names a purchase

**Idea.** A company that sells to the state tells the register it talked to body B about a purchase; B should publish the call.
**Rule.** If a company that has won Irish public contracts files a lobbying return that names a procurement, tender, contract or purchase and lists public body B, expect a call from B whose text contains at least two of the return's three most distinctive object words within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Ireland Register of Lobbying (lobbying.ie), returns export

**Verdict: DEAD.** almost never followed by a tender: 1.2% of 164, interval tops out at 4.3%

| | |
|---|---|
| Signals | 224 in the file, 164 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 1.2%: 2 of 164 (95% interval 0.3% to 4.3%) |
| Baseline 1: same organisations, random days away from the signal's own window | 1.6% (organisation level; after the signal: 1.2%; n=164) |
| Baseline 2: matched organisations without the signal | 0.1% (110 control organisations) |
| Same organisations, same length of time just before the signal | 2.3% |
| Lift over random days | 0.79 (95% interval 0.15 to 4.10) |
| Lift over matched organisations | 3.57 (95% interval 0.25 to 50.13) |
| Lead time (signal to tender) | median 126.0 days; middle half 66.5 to 185.5; 50% at least 30 days ahead (n=2) |
| Real tenders in scope | 3744; caught 9 (0.2%); missed 3735 |
| Of those in Viran's dataset | 45 in scope, 0 caught |

## What to tune: how long we wait for the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 183 | 194 | 0.5% (1) | 0.2% (8 of 3744) | 0.79 |
| balanced | 365 | 164 | 1.2% (2) | 0.2% (9 of 3744) | 0.79 |
| wide | 730 | 132 | 4.5% (6) | 0.2% (9 of 3744) | 1.10 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 164 scoreable signals (need 30)
- FAIL **hit rate**: 1.2%, 95% interval 0.3% to 4.3% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.79 (95% interval 0.15 to 4.10) over a baseline of 1.6%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 3.57 (95% interval 0.25 to 50.13) over a baseline of 0.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 126.0 days (need 30)
- FAIL **holds after the cut date**: cut 2024-05-21: before 1.6% (2 of 124), after 0% (0 of 40)

## Leakage
- Signals with any linked tender: 7. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-05-21: before 1.6% (2 of 124), after 0% (0 of 40). Does not hold.

## Organisations
- 36 organisations in the signals, 35 found as buyers in the corpus (34 exact name, 0 by name inside name, 1 by key words, 0 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-05-19: Department of Housing, Local Government and Heritage, Lobbying return 97716: Public policy or programme / Environment; object stems: biodive, expert, below. [source](https://www.lobbying.ie/return/97716)  
  **Predicted** If a company that has won Irish public contracts files a lobbying return that names a procurement, tender, contract or purchase and lists public body B, expect a call from B whose text contains at least two of the return's three most distinctive object words within 365 days. Window closes 2024-05-18.  
  **Happened** 2024-01-19, 245 days later: Department of Housing Local Government and Heritage, Heritage Landscape Management Strategy for the State-Owned Land on the Hill of Tara. [ted:38631-2024](https://ted.europa.eu/en/notice/-/detail/38631-2024)
- **Saw** 2024-01-19: Sligo County Council, Lobbying return 107129: Matters involving public funds / Employment; object stems: article, sligo, adopt. [source](https://www.lobbying.ie/return/107129)  
  **Predicted** If a company that has won Irish public contracts files a lobbying return that names a procurement, tender, contract or purchase and lists public body B, expect a call from B whose text contains at least two of the return's three most distinctive object words within 365 days. Window closes 2025-01-18.  
  **Happened** 2024-01-26, 7 days later: Sligo County Council, SCC2023 039 Sligo County Council Establishment of a Regional Consultant Architect Framework - Lot 1 – Architectural Services. [ted:54592-2024](https://ted.europa.eu/en/notice/-/detail/54592-2024)

Signals with no tender (false alarms): 2021-01-19 Department of Public Expenditure and Reform; 2022-09-19 Department of Housing, Local Government and Heritage; 2024-01-19 Dublin City Council.
Tenders with no signal (misses): [ted:824601-2026](https://ted.europa.eu/en/notice/-/detail/824601-2026) 2026-11-27; [ted:827186-2026](https://ted.europa.eu/en/notice/-/detail/827186-2026) 2026-11-27; [ted:822937-2026](https://ted.europa.eu/en/notice/-/detail/822937-2026) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
