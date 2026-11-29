# PARTIAL: Korea: KONEPS order plan published a month or more ahead, medical and laboratory

**Idea.** Korean public bodies publish order plans on KONEPS: one line per planned purchase with a name, a budget and the planned month. The tender notice with the same name follows around the planned month.
**Rule.** If a Korean public body publishes an order plan line (발주계획) on KONEPS, expect the tender notice of the same demand body with the same name on KONEPS between 90 days before the planned month and 90 days after it (and after the plan line appeared).
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** KONEPS (나라장터, g2b.go.kr) order list, search type order plans (발주계획현황)

**Verdict: PARTIAL.** fails: lead time (median 24.0 days (need 30))

| | |
|---|---|
| Signals | 2964 in the file, 2217 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 33%: 723 of 2217 (95% interval 31% to 35%) |
| Baseline 1: same organisations, random days away from the signal's own window | 6.3% (organisation level; after the signal: 32%; n=1776) |
| Baseline 2: matched organisations without the signal | 0% (1140 control organisations) |
| Same organisations, same length of time just before the signal | 5.4% |
| Lift over random days | 5.02 (95% interval 4.15 to 6.09) |
| Lift over matched organisations | 1447.00 (95% interval 90.47 to 23142.81) |
| Lead time (signal to tender) | median 24.0 days; middle half 9.0 to 109.5; 47% at least 30 days ahead (n=723) |
| Real tenders in scope | 178060; caught 1476 (0.8%); missed 176584 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how far from the planned month the tender may be
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | [-30, 60] | 2360 | 20% (474) | 0.4% (793 of 178060) | 4.77 |
| balanced | 120 | 2217 | 33% (723) | 0.8% (1476 of 178060) | 5.02 |
| wide | [-180, 210] | 1995 | 35% (695) | 0.9% (1576 of 178060) | 3.18 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 2217 scoreable signals (need 30)
- PASS **hit rate**: 33%, 95% interval 31% to 35% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 5.02 (95% interval 4.15 to 6.09) over a baseline of 6.3%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 1447.00 (95% interval 90.47 to 23142.81) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 24.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-01-13: before 33% (515 of 1570), after 32% (208 of 647)

## Leakage
- Signals with any linked tender: 1222. Tender on or before the signal (and none after): 181. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 94 (13%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-01-13: before 33% (515 of 1570), after 32% (208 of 647). Holds.

## Organisations
- 395 organisations in the signals, 394 found as buyers in the corpus (388 exact name, 6 by name inside name, 0 by key words, 0 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-11-14: 충청북도청주의료원, 2026년 청주의료원 장례식장 근조화 구매 입찰 | 발주계획 R25DD20438706 | planned month 2026-01 | 물품 | 제한경쟁 | sector medical | budget 100m-230m. [source](https://www.g2b.go.kr/link/PRCA001_04/?oderPlanNo=R25DD20438706)  
  **Predicted** If a Korean public body publishes an order plan line (발주계획) on KONEPS, expect the tender notice of the same demand body with the same name on KONEPS between 90 days before the planned month and 90 days after it (and after the plan line appeared). Window closes 2026-05-01.  
  **Happened** 2025-11-20, 6 days later: 충청북도청주의료원, 2026년청주의료원장례식장근조화구매입찰. [KONEPS-R25BK01167921-000](https://www.g2b.go.kr/link/PNPE027_01/?bidPbancNo=R25BK01167921&bidPbancOrd=000)
- **Saw** 2026-01-09: 부산대학교한방병원, 2026년도 부산대학교한방병원 한약제제 단가 계약 | 발주계획 R26DD20515101 | planned month 2026-04 | 물품 | 제한경쟁 | sector medical | budget under 50m KRW. [source](https://www.g2b.go.kr/link/PRCA001_04/?oderPlanNo=R26DD20515101)  
  **Predicted** If a Korean public body publishes an order plan line (발주계획) on KONEPS, expect the tender notice of the same demand body with the same name on KONEPS between 90 days before the planned month and 90 days after it (and after the plan line appeared). Window closes 2026-07-30.  
  **Happened** 2026-02-02, 24 days later: 부산대학교한방병원, 2026년도부산대학교한방병원한약제제단가계약. [KONEPS-R26BK01310801-000](https://www.g2b.go.kr/link/PNPE027_01/?bidPbancNo=R26BK01310801&bidPbancOrd=000)
- **Saw** 2026-01-29: 한국국제보건의료재단, 아시아 지역 보건의료 개발협력사업 종료평가 | 발주계획 R26DD20626592 | planned month 2026-05 | 일반용역 | 제한경쟁 | sector medical | budget 100m-230m. [source](https://www.g2b.go.kr/link/PRCA001_04/?oderPlanNo=R26DD20626592)  
  **Predicted** If a Korean public body publishes an order plan line (발주계획) on KONEPS, expect the tender notice of the same demand body with the same name on KONEPS between 90 days before the planned month and 90 days after it (and after the plan line appeared). Window closes 2026-08-29.  
  **Happened** 2026-05-18, 109 days later: 한국국제보건의료재단, 아시아지역보건의료개발협력사업종료평가. [KONEPS-R26BK01528826-000](https://www.g2b.go.kr/link/PNPE027_01/?bidPbancNo=R26BK01528826&bidPbancOrd=000)
- **Saw** 2026-01-29: 한국국제보건의료재단, 2026년 이종욱펠로우십 프로그램 고위 2개 (고위정책 및 병원운영전문가) 과정 위탁운영 | 발주계획 R26DD20626613 | planned month 2026-06 | 일반용역 | 일반경쟁 | sector medical | budget 230m-500m. [source](https://www.g2b.go.kr/link/PRCA001_04/?oderPlanNo=R26DD20626613)  
  **Predicted** If a Korean public body publishes an order plan line (발주계획) on KONEPS, expect the tender notice of the same demand body with the same name on KONEPS between 90 days before the planned month and 90 days after it (and after the plan line appeared). Window closes 2026-09-29.  
  **Happened** 2026-07-06, 158 days later: 한국국제보건의료재단, 2026년이종욱펠로우십프로그램고위2개고위정책및병원운영전문가과정위탁운영. [KONEPS-R26BK01613640-000](https://www.g2b.go.kr/link/PNPE027_01/?bidPbancNo=R26BK01613640&bidPbancOrd=000)
- **Saw** 2026-02-25: 한국보훈복지의료공단 중앙보훈병원, 2026년 중앙보훈병원 직원 특수건강진단 용역 | 발주계획 R26DD20667382 | planned month 2026-05 | 일반용역 | 제한경쟁 | sector medical | budget 50m-100m. [source](https://www.g2b.go.kr/link/PRCA001_04/?oderPlanNo=R26DD20667382)  
  **Predicted** If a Korean public body publishes an order plan line (발주계획) on KONEPS, expect the tender notice of the same demand body with the same name on KONEPS between 90 days before the planned month and 90 days after it (and after the plan line appeared). Window closes 2026-08-29.  
  **Happened** 2026-03-06, 9 days later: 한국보훈복지의료공단 중앙보훈병원, 2026년중앙보훈병원직원특수건강진단용역. [KONEPS-R26BK01373999-000](https://www.g2b.go.kr/link/PNPE027_01/?bidPbancNo=R26BK01373999&bidPbancOrd=000)

Signals with no tender (false alarms): 2025-01-06 경기도의료원 이천병원; 2025-01-21 대구광역시 보건환경연구원; 2026-01-06 경기도의료원.
Tenders with no signal (misses): [KONEPS-R26BK01863326-000](https://www.g2b.go.kr/link/PNPE027_01/?bidPbancNo=R26BK01863326&bidPbancOrd=000) 2026-11-27; [KONEPS-R26BK01863320-000](https://www.g2b.go.kr/link/PNPE027_01/?bidPbancNo=R26BK01863320&bidPbancOrd=000) 2026-11-27; [KONEPS-R26BK01863265-001](https://www.g2b.go.kr/link/PNPE027_01/?bidPbancNo=R26BK01863265&bidPbancOrd=001) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-02 to 2026-11-27; plus lab/corpus_extra/w4-exhaust-jpkr-koneps-tenders.jsonl (1064841 tenders). Thresholds: lab/bench.py, top of file.
