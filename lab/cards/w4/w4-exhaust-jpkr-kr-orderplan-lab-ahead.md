# PROVEN: Korea: KONEPS order plan published a month or more ahead, laboratory names

**Idea.** Korean public bodies publish order plans on KONEPS: one line per planned purchase with a name, a budget and the planned month. The tender notice with the same name follows around the planned month.
**Rule.** If a Korean public body publishes an order plan line (발주계획) on KONEPS, expect the tender notice of the same demand body with the same name on KONEPS between 90 days before the planned month and 90 days after it (and after the plan line appeared).
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** KONEPS (나라장터, g2b.go.kr) order list, search type order plans (발주계획현황)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 755 in the file, 654 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 24%: 155 of 654 (95% interval 21% to 27%) |
| Baseline 1: same organisations, random days away from the signal's own window | 4.7% (organisation level; after the signal: 24%; n=597) |
| Baseline 2: matched organisations without the signal | 0% (658 control organisations) |
| Same organisations, same length of time just before the signal | 1.9% |
| Lift over random days | 4.96 (95% interval 3.37 to 7.30) |
| Lift over matched organisations | 311.00 (95% interval 19.41 to 4984.01) |
| Lead time (signal to tender) | median 88.0 days; middle half 39.0 to 132.5; 80% at least 30 days ahead (n=155) |
| Real tenders in scope | 107585; caught 269 (0.2%); missed 107316 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how far from the planned month the tender may be
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | [-30, 60] | 695 | 16% (113) | 0.1% (153 of 107585) | 5.78 |
| balanced | 120 | 654 | 24% (155) | 0.2% (269 of 107585) | 4.96 |
| wide | [-180, 210] | 596 | 24% (143) | 0.3% (300 of 107585) | 1.94 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 654 scoreable signals (need 30)
- PASS **hit rate**: 24%, 95% interval 21% to 27% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 4.96 (95% interval 3.37 to 7.30) over a baseline of 4.7%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 311.00 (95% interval 19.41 to 4984.01) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 88.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-01-16: before 21% (103 of 482), after 30% (52 of 172)

## Leakage
- Signals with any linked tender: 201. Tender on or before the signal (and none after): 3. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 17 (11%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-01-16: before 21% (103 of 482), after 30% (52 of 172). Holds.

## Organisations
- 181 organisations in the signals, 181 found as buyers in the corpus (180 exact name, 1 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-01-20: 한국환경공단, 기체크로마토그래프 | 발주계획 R25DD20071836 | planned month 2025-03 | 물품 | 일반경쟁 | sector lab | budget 100m-230m. [source](https://www.g2b.go.kr/link/PRCA001_04/?oderPlanNo=R25DD20071836)  
  **Predicted** If a Korean public body publishes an order plan line (발주계획) on KONEPS, expect the tender notice of the same demand body with the same name on KONEPS between 90 days before the planned month and 90 days after it (and after the plan line appeared). Window closes 2025-06-29.  
  **Happened** 2025-04-18, 88 days later: 한국환경공단, 기체크로마토그래프질량분석기gcms구매. [KONEPS-R25BK00797437-000](https://www.g2b.go.kr/link/PNPE027_01/?bidPbancNo=R25BK00797437&bidPbancOrd=000)
- **Saw** 2025-07-21: 전북대학교병원, 요화학 및 침사 자동분석기 2대 시약사용조건부 장비 임대(소모품단가계약) | 발주계획 R25DD20332694 | planned month 2025-11 | 물품 | 제한경쟁 | sector lab | budget under 50m KRW. [source](https://www.g2b.go.kr/link/PRCA001_04/?oderPlanNo=R25DD20332694)  
  **Predicted** If a Korean public body publishes an order plan line (발주계획) on KONEPS, expect the tender notice of the same demand body with the same name on KONEPS between 90 days before the planned month and 90 days after it (and after the plan line appeared). Window closes 2026-03-01.  
  **Happened** 2025-08-27, 37 days later: 전북대학교병원, 요화학및침사자동분석기2대시약사용조건부장비임대소모품단가계약변경공고. [KONEPS-R25BK01012065-002](https://www.g2b.go.kr/link/PNPE027_01/?bidPbancNo=R25BK01012065&bidPbancOrd=002)
- **Saw** 2026-01-19: 한국환경공단, 2026년 실내공기질 자동측정망 신규지점 측정장비 | 발주계획 R26DD20560009 | planned month 2026-04 | 물품 | 일반경쟁 | sector lab | budget 500m-1bn. [source](https://www.g2b.go.kr/link/PRCA001_04/?oderPlanNo=R26DD20560009)  
  **Predicted** If a Korean public body publishes an order plan line (발주계획) on KONEPS, expect the tender notice of the same demand body with the same name on KONEPS between 90 days before the planned month and 90 days after it (and after the plan line appeared). Window closes 2026-07-30.  
  **Happened** 2026-07-02, 164 days later: 한국환경공단, 2026년실내공기질자동측정망신규지점측정장비. [KONEPS-R26BK01611914-000](https://www.g2b.go.kr/link/PNPE027_01/?bidPbancNo=R26BK01611914&bidPbancOrd=000)
- **Saw** 2026-01-20: 경상남도 창녕군 건설산업국 수도과, 장마 동정마을 하수도 증설사업 전기 및 계측제어공사 | 발주계획 R26DD20581334 | planned month 2026-03 | 공사 | 제한경쟁 | sector lab | budget 500m-1bn. [source](https://www.g2b.go.kr/link/PRCA001_04/?oderPlanNo=R26DD20581334)  
  **Predicted** If a Korean public body publishes an order plan line (발주계획) on KONEPS, expect the tender notice of the same demand body with the same name on KONEPS between 90 days before the planned month and 90 days after it (and after the plan line appeared). Window closes 2026-06-29.  
  **Happened** 2026-06-01, 132 days later: 경상남도 창녕군, 장마동정마을하수도증설사업전기및계측제어공사. [KONEPS-R26BK01554532-000](https://www.g2b.go.kr/link/PNPE027_01/?bidPbancNo=R26BK01554532&bidPbancOrd=000)
- **Saw** 2026-04-21: 서울대학교산학협력단, 인체측정기_PA202600397 | 발주계획 R26DD20735940 | planned month 2026-07 | 물품 | 제한경쟁 | sector lab | budget under 50m KRW. [source](https://www.g2b.go.kr/link/PRCA001_04/?oderPlanNo=R26DD20735940)  
  **Predicted** If a Korean public body publishes an order plan line (발주계획) on KONEPS, expect the tender notice of the same demand body with the same name on KONEPS between 90 days before the planned month and 90 days after it (and after the plan line appeared). Window closes 2026-10-29.  
  **Happened** 2026-04-27, 6 days later: 서울대학교산학협력단, 인체측정기pa202600397. [KONEPS-R26BK01490593-000](https://www.g2b.go.kr/link/PNPE027_01/?bidPbancNo=R26BK01490593&bidPbancOrd=000)

Signals with no tender (false alarms): 2025-01-09 서울과학기술대학교; 2025-01-20 한국원자력환경공단; 2026-01-13 한국수자원공사.
Tenders with no signal (misses): [KONEPS-R26BK01863296-001](https://www.g2b.go.kr/link/PNPE027_01/?bidPbancNo=R26BK01863296&bidPbancOrd=001) 2026-11-27; [KONEPS-R26BK01863291-001](https://www.g2b.go.kr/link/PNPE027_01/?bidPbancNo=R26BK01863291&bidPbancOrd=001) 2026-11-27; [KONEPS-R26BK01863299-000](https://www.g2b.go.kr/link/PNPE027_01/?bidPbancNo=R26BK01863299&bidPbancOrd=000) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-02 to 2026-11-27; plus lab/corpus_extra/w4-exhaust-jpkr-koneps-tenders.jsonl (1064841 tenders). Thresholds: lab/bench.py, top of file.
