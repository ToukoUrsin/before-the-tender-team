# PROVEN: World Bank: project enters the pipeline, then the first tender of any kind

**Idea.** When the World Bank first publishes the information document of a planned project, the first works or goods tender quoting that project number follows about two years later.
**Rule.** If the first project information document of a World Bank investment project is disclosed, expect an invitation for bids (works, goods or non-consulting services) quoting the project ID within 1,095 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** World Bank Documents and Reports API (v3)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 2778 in the file, 2471 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 39%: 957 of 2471 (95% interval 37% to 41%) |
| Baseline 1: same organisations, random days away from the signal's own window | 21% (organisation level; after the signal: 70%; n=1785) |
| Baseline 2: matched organisations without the signal | 32% (1738 control organisations) |
| Same organisations, same length of time just before the signal | 16% |
| Lift over random days | 3.32 (95% interval 3.02 to 3.65) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 2.23 (95% interval 2.06 to 2.41) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 14 of 1556 codes ever seen in a notice |
| Lead time (signal to tender) | median 690.0 days; middle half 464.0 to 882.0; 100% at least 30 days ahead (n=957) |
| Real tenders in scope | 0; caught 0 (n/a); missed 0 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the first tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 730 | 2679 | 22% (595) | n/a (0 of 0) | 1.99 |
| balanced | 1095 | 2471 | 39% (957) | n/a (0 of 0) | 3.32 |
| wide | 1460 | 2243 | 48% (1085) | n/a (0 of 0) | 4.60 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 2471 scoreable signals (need 30)
- PASS **hit rate**: 39%, 95% interval 37% to 41% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 14 of 1556 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 3.32 (95% interval 3.02 to 3.65) over a baseline of 21%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0.3% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 690.0 days (need 30)
- PASS **holds after the cut date**: cut 2021-03-01: before 36% (624 of 1730), after 45% (333 of 741)

## Leakage
- Signals with any linked tender: 1556. Tender on or before the signal (and none after): 4. Same procedure as the signal: 0. Share not ahead: 0.3%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 1556; already in a notice on or before the signal date: 14; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2021-03-01: before 36% (624 of 1730), after 45% (333 of 741). Holds.

## Organisations
- 2778 organisations in the signals, 1955 found as buyers in the corpus (1556 exact name, 0 by name inside name, 399 by key words, 0 by national id); 823 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2016-02-01: World Bank project P155038 (India), First project information document: Project Information Document (Concept Stage) - 24x7 - Power for all in Andhra Pradesh - P155038 (P155038). [source](http://documents.worldbank.org/curated/en/579991468034211649)  
  **Predicted** If the first project information document of a World Bank investment project is disclosed, expect an invitation for bids (works, goods or non-consulting services) quoting the project ID within 1,095 days. Window closes 2019-01-31.  
  **Happened** 2016-11-21, 294 days later: World Bank project P155038 (India), SYSTEM IMPROVEMENT PROJECT FOR CONVERSION OF EXISTING LT NETWORK INTO HIGH VOLTAGE DISTRIBUTION SYSTEM IN  Kurnool & Dhone DIVISIONS OF KURNOOL DISTRICT. [OP00039975](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00039975)
- **Saw** 2017-05-17: World Bank project P163438 (Ethiopia), First project information document: Concept Integrated Safeguards Data Sheet-Integrated Safeguards Document - Ethiopia Rural Safety Net Project - P163438 (P163438). [source](http://documents.worldbank.org/curated/en/885551495048631794)  
  **Predicted** If the first project information document of a World Bank investment project is disclosed, expect an invitation for bids (works, goods or non-consulting services) quoting the project ID within 1,095 days. Window closes 2020-05-16.  
  **Happened** 2020-02-13, 1002 days later: World Bank project P163438 (Ethiopia), Primary Data Collection of PSNP Household characteristics and Development of Electronic of PSNP beneficiaries household registry in SNNP and Afar regions. [OP00084450](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00084450)
- **Saw** 2021-03-23: World Bank project P175745 (Latin America), First project information document: Project Information Document (PID) - FCPF CAPACITY BUILDING ON REDD+ FOR INDIGENOUS PEOPLES, CIVIL SOCIETY AND LOCAL COMMUNITIES IN LAC PROJECT - P175745 (P175745). [source](http://documents.worldbank.org/curated/en/363491616513088577)  
  **Predicted** If the first project information document of a World Bank investment project is disclosed, expect an invitation for bids (works, goods or non-consulting services) quoting the project ID within 1,095 days. Window closes 2024-03-22.  
  **Happened** 2022-06-30, 464 days later: World Bank project P175745 (Latin America), Taller Intercambio CA - Regional/Internacional: Servicio de hospedaje, alimentación, boletos aéreos y viáticos. [OP00186053](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00186053)
- **Saw** 2021-10-14: World Bank project P177069 (Pakistan), First project information document: Concept Project Information Document (PID) - Khyber Pakhtunkhwa Rural Accessibility Project (KPRAP) - P177069 (P177069). [source](http://documents.worldbank.org/curated/en/970371634193980457)  
  **Predicted** If the first project information document of a World Bank investment project is disclosed, expect an invitation for bids (works, goods or non-consulting services) quoting the project ID within 1,095 days. Window closes 2024-10-13.  
  **Happened** 2023-09-04, 690 days later: World Bank project P177069 (Pakistan), Package-4: Rehabilitation and Improvement of Flood Affected and Rural Access Roads & Bridges in Dir Upper, Dir Lower & Bajaur [Lot-1 and Lot-2]. [OP00245804](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00245804)
- **Saw** 2023-05-03: World Bank project P180153 (Moldova), First project information document: Concept Project Information Document (PID) - Moldova Solidarity and Regional Connectivity Project - P180153 (P180153). [source](http://documents.worldbank.org/curated/en/099050323101515474)  
  **Predicted** If the first project information document of a World Bank investment project is disclosed, expect an invitation for bids (works, goods or non-consulting services) quoting the project ID within 1,095 days. Window closes 2026-05-02.  
  **Happened** 2025-10-01, 882 days later: World Bank project P180153 (Moldova), Rehabilitation of Corridor 8
Lot 1: "G88: Cornești – Boghenii Noi – Năpădeni – M5, km 0+00 – km 16+200" 
Lot 2: "Section 2.1: G88: Cornești – Boghenii Noi – Năpădeni – M5, km 16+200 – km 25+090, and Section 2.2: G86: G88–Dereneu–G85, km 0+00 - km 8+395". [OP00381211](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00381211)

Signals with no tender (false alarms): 2023-11-02 World Bank project P179190 (Congo, Republic of) (P179190); 2021-03-27 World Bank project P175911 (Sudan) (P175911); 2016-12-21 World Bank project P162538 (Tanzania) (P162538).

Corpus: 4,720,359 notices (2,120,847 calls), 2005-08-30 to 2026-11-27; plus lab/corpus_extra/w4df-wb-notices.jsonl (46431 tenders). Thresholds: lab/bench.py, top of file.
