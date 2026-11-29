# DEAD: Ireland: lobbying return of a known public-contract winner, no procurement word (control)

**Idea.** Control: the same join for returns of companies that won Irish public contracts but whose text names no purchase.
**Rule.** If a company that has won Irish public contracts (TED awards 2023-2026) files a lobbying return that names no purchase and lists public body B, expect a call from B whose text contains at least two of the return's three most distinctive object words within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Ireland Register of Lobbying (lobbying.ie), returns export

**Verdict: DEAD.** no better than the same organisations on a random day: lift 1.12, interval 0.86 to 1.46, a lift of 1.5 is ruled out; almost never followed by a tender: 1.6% of 7246, interval tops out at 1.9%

| | |
|---|---|
| Signals | 9465 in the file, 7246 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 1.6%: 116 of 7246 (95% interval 1.3% to 1.9%) |
| Baseline 1: same organisations, random days away from the signal's own window | 1.4% (organisation level; after the signal: 1.6%; n=7241) |
| Baseline 2: matched organisations without the signal | 0.2% (167 control organisations) |
| Same organisations, same length of time just before the signal | 1.5% |
| Lift over random days | 1.12 (95% interval 0.86 to 1.46) |
| Lift over matched organisations | 7.82 (95% interval 4.56 to 13.39) |
| Lead time (signal to tender) | median 117.5 days; middle half 58.0 to 241.0; 87% at least 30 days ahead (n=116) |
| Real tenders in scope | 8579; caught 169 (2.0%); missed 8410 |
| Of those in Viran's dataset | 88 in scope, 0 caught |

## What to tune: how long we wait for the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 183 | 8300 | 1.1% (89) | 1.2% (106 of 8579) | 1.32 |
| balanced | 365 | 7246 | 1.6% (116) | 2.0% (169 of 8579) | 1.12 |
| wide | 730 | 5649 | 2.7% (154) | 3.2% (275 of 8579) | 1.30 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 7246 scoreable signals (need 30)
- FAIL **hit rate**: 1.6%, 95% interval 1.3% to 1.9% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.12 (95% interval 0.86 to 1.46) over a baseline of 1.4%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 7.82 (95% interval 4.56 to 13.39) over a baseline of 0.2%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 117.5 days (need 30)
- PASS **holds after the cut date**: cut 2024-05-21: before 1.5% (78 of 5167), after 1.8% (38 of 2079)

## Leakage
- Signals with any linked tender: 268. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 4 (3.4%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-05-21: before 1.5% (78 of 5167), after 1.8% (38 of 2079). Holds.

## Organisations
- 115 organisations in the signals, 106 found as buyers in the corpus (89 exact name, 11 by name inside name, 6 by key words, 0 by national id); 9 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-09-20: Department of Enterprise, Trade and Employment, Lobbying return 73973: Public policy or programme / Food; object stems: labour, process, shortag. [source](https://www.lobbying.ie/return/73973)  
  **Predicted** If a company that has won Irish public contracts (TED awards 2023-2026) files a lobbying return that names no purchase and lists public body B, expect a call from B whose text contains at least two of the return's three most distinctive object words within 365 days. Window closes 2022-09-20.  
  **Happened** 2021-11-17, 58 days later: Department of Enterprise, Trade and Employment, Microsoft Dynamics services for the Development of a Case Management System for The Labour Court. [ted:587127-2021](https://ted.europa.eu/en/notice/-/detail/587127-2021)
- **Saw** 2023-09-20: Clare County Council, Lobbying return 102266: Zoning or development / Development and Zoning; object stems: clareca, clare, ennis. [source](https://www.lobbying.ie/return/102266)  
  **Predicted** If a company that has won Irish public contracts (TED awards 2023-2026) files a lobbying return that names no purchase and lists public body B, expect a call from B whose text contains at least two of the return's three most distinctive object words within 365 days. Window closes 2024-09-19.  
  **Happened** 2023-10-09, 19 days later: Clare County Council, 23-031 Weed Control 2024 and 2025 - Ennis Area. [ted:607354-2023](https://ted.europa.eu/en/notice/-/detail/607354-2023)
- **Saw** 2025-01-21: Department of Health, Lobbying return 117283: Public policy or programme / Economic Development and Industry; object stems: priorit, growth, recomme. [source](https://www.lobbying.ie/return/117283)  
  **Predicted** If a company that has won Irish public contracts (TED awards 2023-2026) files a lobbying return that names no purchase and lists public body B, expect a call from B whose text contains at least two of the return's three most distinctive object words within 365 days. Window closes 2026-01-21.  
  **Happened** 2025-09-19, 241 days later: Department of Health_1121, RFT for Evaluation of the National Children’s Palliative Care Policy (2009) for Department of Health. [ted:612894-2025](https://ted.europa.eu/en/notice/-/detail/612894-2025)
- **Saw** 2025-05-20: Department of Further and Higher Education, Research, Innovation and Science, Lobbying return 125847: Public policy or programme / Education and Training; object stems: reached, higher, science. [source](https://www.lobbying.ie/return/125847)  
  **Predicted** If a company that has won Irish public contracts (TED awards 2023-2026) files a lobbying return that names no purchase and lists public body B, expect a call from B whose text contains at least two of the return's three most distinctive object words within 365 days. Window closes 2026-05-20.  
  **Happened** 2026-04-02, 317 days later: Department of Further and Higher Education Research Innovation and Science, Media Strategy, Planning and Buying Services. [ted:227938-2026](https://ted.europa.eu/en/notice/-/detail/227938-2026)
- **Saw** 2025-10-15: Department of Social Protection, Lobbying return 132173: Matters involving public funds / Food; object stems: poverty, emailed, continu. [source](https://www.lobbying.ie/return/132173)  
  **Predicted** If a company that has won Irish public contracts (TED awards 2023-2026) files a lobbying return that names no purchase and lists public body B, expect a call from B whose text contains at least two of the return's three most distinctive object words within 365 days. Window closes 2026-10-15.  
  **Happened** 2026-02-06, 114 days later: Department of Social Protection_349, RFT for the continuation of pilot caseworker services by organisations involved in emergency food provision in the regions of Dublin, Cork, Limerick, and their environs. [ted:88871-2026](https://ted.europa.eu/en/notice/-/detail/88871-2026)

Signals with no tender (false alarms): 2021-01-21 Department of Finance; 2022-05-18 Department of Housing, Local Government and Heritage; 2024-05-02 Department of the Taoiseach.
Tenders with no signal (misses): [ted:824601-2026](https://ted.europa.eu/en/notice/-/detail/824601-2026) 2026-11-27; [ted:825429-2026](https://ted.europa.eu/en/notice/-/detail/825429-2026) 2026-11-27; [ted:826130-2026](https://ted.europa.eu/en/notice/-/detail/826130-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
