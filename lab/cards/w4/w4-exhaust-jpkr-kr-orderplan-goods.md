# PARTIAL: Korea: KONEPS order plan before goods tenders (every 7th plan number)

**Idea.** Korean public bodies publish order plans on KONEPS: one line per planned purchase with a name, a budget and the planned month. The tender notice with the same name follows around the planned month.
**Rule.** If a Korean public body publishes an order plan line (발주계획) on KONEPS, expect the tender notice of the same demand body with the same name on KONEPS between 90 days before the planned month and 90 days after it (and after the plan line appeared).
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** KONEPS (나라장터, g2b.go.kr) order list, search type order plans (발주계획현황)

**Verdict: PARTIAL.** fails: lead time (median 8.0 days (need 30))

| | |
|---|---|
| Signals | 40563 in the file, 31570 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 30%: 9515 of 31570 (95% interval 30% to 31%) |
| Baseline 1: same organisations, random days away from the signal's own window | 2.0% (organisation level; after the signal: 30%; n=18461) |
| Baseline 2: matched organisations without the signal | 0.0% (981 control organisations) |
| Same organisations, same length of time just before the signal | 4.6% |
| Lift over random days | 14.73 (95% interval 13.29 to 16.32) |
| Lift over matched organisations | 2114.56 (95% interval 839.29 to 5327.51) |
| Lead time (signal to tender) | median 8.0 days; middle half 6.0 to 15.0; 12% at least 30 days ahead (n=9515) |
| Real tenders in scope | 729483; caught 16380 (2.2%); missed 713103 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how far from the planned month the tender may be
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | [-30, 60] | 34420 | 29% (9984) | 2.0% (14746 of 729483) | 26.47 |
| balanced | 120 | 31570 | 30% (9515) | 2.2% (16380 of 729483) | 14.73 |
| wide | [-180, 210] | 28382 | 30% (8524) | 2.3% (16919 of 729483) | 10.71 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 31570 scoreable signals (need 30)
- PASS **hit rate**: 30%, 95% interval 30% to 31% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 14.73 (95% interval 13.29 to 16.32) over a baseline of 2.0%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 2114.56 (95% interval 839.29 to 5327.51) over a baseline of 0.0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 8.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-01-21: before 28% (6293 of 22221), after 34% (3222 of 9349)

## Leakage
- Signals with any linked tender: 17294. Tender on or before the signal (and none after): 5466. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 3659 (38%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-01-21: before 28% (6293 of 22221), after 34% (3222 of 9349). Holds.

## Organisations
- 6905 organisations in the signals, 6751 found as buyers in the corpus (6667 exact name, 75 by name inside name, 9 by key words, 0 by national id); 154 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-02-26: 국립공원공단 내장산국립공원사무소, 내장산국립공원 깃대종(비다니) 캐릭터 조형물 구매 | 발주계획 R25DD20162420 | planned month 2025-02 | 물품 | 수의계약 | sector other | budget under 50m KRW. [source](https://www.g2b.go.kr/link/PRCA001_04/?oderPlanNo=R25DD20162420)  
  **Predicted** If a Korean public body publishes an order plan line (발주계획) on KONEPS, expect the tender notice of the same demand body with the same name on KONEPS between 90 days before the planned month and 90 days after it (and after the plan line appeared). Window closes 2025-06-01.  
  **Happened** 2025-03-04, 6 days later: 국립공원공단 내장산국립공원사무소, 내장산국립공원깃대종비다니캐릭터조형물구매. [KONEPS-R25BK00674909-000](https://www.g2b.go.kr/link/PNPE027_01/?bidPbancNo=R25BK00674909&bidPbancOrd=000)
- **Saw** 2025-03-20: 충청북도, 2025년 상반기 식의약품 분야 시약 및 재료 구매 | 발주계획 R25DD20196280 | planned month 2025-03 | 물품 | 제한경쟁 | sector medical | budget 230m-500m. [source](https://www.g2b.go.kr/link/PRCA001_04/?oderPlanNo=R25DD20196280)  
  **Predicted** If a Korean public body publishes an order plan line (발주계획) on KONEPS, expect the tender notice of the same demand body with the same name on KONEPS between 90 days before the planned month and 90 days after it (and after the plan line appeared). Window closes 2025-06-29.  
  **Happened** 2025-03-28, 8 days later: 충청북도, 2025년상반기식의약품분야시약및재료구매. [KONEPS-R25BK00750333-000](https://www.g2b.go.kr/link/PNPE027_01/?bidPbancNo=R25BK00750333&bidPbancOrd=000)
- **Saw** 2025-10-16: 경기도 소방재난본부, 소방차량(도심형 경량소방차 1대) 구매 | 발주계획 R25DD20404742 | planned month 2025-10 | 물품 | 제한경쟁 | sector transport | budget 230m-500m. [source](https://www.g2b.go.kr/link/PRCA001_04/?oderPlanNo=R25DD20404742)  
  **Predicted** If a Korean public body publishes an order plan line (발주계획) on KONEPS, expect the tender notice of the same demand body with the same name on KONEPS between 90 days before the planned month and 90 days after it (and after the plan line appeared). Window closes 2026-01-29.  
  **Happened** 2025-10-31, 15 days later: 경기도 소방재난본부, 소방차량도심형경량소방차1대구매. [KONEPS-R25BK01126804-000](https://www.g2b.go.kr/link/PNPE027_01/?bidPbancNo=R25BK01126804&bidPbancOrd=000)
- **Saw** 2026-02-19: 방위사업청, 26년~27년 (T-50) 오링 등 2종 | 발주계획 R26DD20660700 | planned month 2026-04 | 물품 | 일반경쟁 | sector other | budget no budget. [source](https://www.g2b.go.kr/link/PRCA001_04/?oderPlanNo=R26DD20660700)  
  **Predicted** If a Korean public body publishes an order plan line (발주계획) on KONEPS, expect the tender notice of the same demand body with the same name on KONEPS between 90 days before the planned month and 90 days after it (and after the plan line appeared). Window closes 2026-07-30.  
  **Happened** 2026-03-26, 35 days later: 방위사업청, 26년27년t50오링등2종. [KONEPS-2026EBB0020A7784-01](https://www.g2b.go.kr/link/PNPE027_01/?bidPbancNo=2026EBB0020A7784&bidPbancOrd=01)
- **Saw** 2026-07-13: 전남광주통합특별시교육청 전남청사, 가칭 순천정원초등학교 신축공사 관급자재(콘크리트파일) 구입 | 발주계획 R26DD20817840 | planned month 2026-07 | 물품 | 제한경쟁 | sector other | budget 230m-500m. [source](https://www.g2b.go.kr/link/PRCA001_04/?oderPlanNo=R26DD20817840)  
  **Predicted** If a Korean public body publishes an order plan line (발주계획) on KONEPS, expect the tender notice of the same demand body with the same name on KONEPS between 90 days before the planned month and 90 days after it (and after the plan line appeared). Window closes 2026-10-29.  
  **Happened** 2026-07-14, 1 days later: 전남광주통합특별시교육청 전남청사, 가칭순천정원초등학교신축공사관급자재콘크리트파일구입. [KONEPS-R26BK01628941-000](https://www.g2b.go.kr/link/PNPE027_01/?bidPbancNo=R26BK01628941&bidPbancOrd=000)

Signals with no tender (false alarms): 2025-01-05 한국수력원자력주식회사; 2025-06-06 한국수자원공사; 2026-01-16 한국농어촌공사.
Tenders with no signal (misses): [KONEPS-R26BK01863370-000](https://www.g2b.go.kr/link/PNPE027_01/?bidPbancNo=R26BK01863370&bidPbancOrd=000) 2026-11-27; [KONEPS-R26BK01857376-000](https://www.g2b.go.kr/link/PNPE027_01/?bidPbancNo=R26BK01857376&bidPbancOrd=000) 2026-11-27; [KONEPS-R26BK01857372-000](https://www.g2b.go.kr/link/PNPE027_01/?bidPbancNo=R26BK01857372&bidPbancOrd=000) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-02 to 2026-11-27; plus lab/corpus_extra/w4-exhaust-jpkr-koneps-tenders.jsonl (1064841 tenders). Thresholds: lab/bench.py, top of file.
