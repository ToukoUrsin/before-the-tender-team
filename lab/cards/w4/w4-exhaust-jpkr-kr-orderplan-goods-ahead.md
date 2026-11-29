# PROVEN: Korea: KONEPS order plan published a month or more ahead, goods

**Idea.** Korean public bodies publish order plans on KONEPS: one line per planned purchase with a name, a budget and the planned month. The tender notice with the same name follows around the planned month.
**Rule.** If a Korean public body publishes an order plan line (발주계획) on KONEPS, expect the tender notice of the same demand body with the same name on KONEPS between 90 days before the planned month and 90 days after it (and after the plan line appeared).
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** KONEPS (나라장터, g2b.go.kr) order list, search type order plans (발주계획현황)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 19288 in the file, 15891 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 21%: 3260 of 15891 (95% interval 20% to 21%) |
| Baseline 1: same organisations, random days away from the signal's own window | 7.7% (organisation level; after the signal: 19%; n=10818) |
| Baseline 2: matched organisations without the signal | 0.0% (1464 control organisations) |
| Same organisations, same length of time just before the signal | 8.0% |
| Lift over random days | 2.44 (95% interval 2.26 to 2.63) |
| Lift over matched organisations | 693.72 (95% interval 280.79 to 1713.92) |
| Lead time (signal to tender) | median 39.0 days; middle half 10.0 to 89.0; 55% at least 30 days ahead (n=3260) |
| Real tenders in scope | 301223; caught 4638 (1.5%); missed 296585 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how far from the planned month the tender may be
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | [-30, 60] | 16918 | 13% (2151) | 0.8% (2416 of 301223) | 2.53 |
| balanced | 120 | 15891 | 21% (3260) | 1.5% (4638 of 301223) | 2.44 |
| wide | [-180, 210] | 14252 | 22% (3191) | 1.7% (5043 of 301223) | 2.16 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 15891 scoreable signals (need 30)
- PASS **hit rate**: 21%, 95% interval 20% to 21% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.44 (95% interval 2.26 to 2.63) over a baseline of 7.7%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 693.72 (95% interval 280.79 to 1713.92) over a baseline of 0.0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 39.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-01-16: before 19% (2141 of 11250), after 24% (1119 of 4641)

## Leakage
- Signals with any linked tender: 5611. Tender on or before the signal (and none after): 887. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 478 (15%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-01-16: before 19% (2141 of 11250), after 24% (1119 of 4641). Holds.

## Organisations
- 2185 organisations in the signals, 2158 found as buyers in the corpus (2139 exact name, 17 by name inside name, 2 by key words, 0 by national id); 27 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-02-20: 한국세라믹기술원, 클링커 분석용 XRD 자동 시료 교환기 | 발주계획 R25DD20153155 | planned month 2025-04 | 물품 | 제한경쟁 | sector other | budget 50m-100m. [source](https://www.g2b.go.kr/link/PRCA001_04/?oderPlanNo=R25DD20153155)  
  **Predicted** If a Korean public body publishes an order plan line (발주계획) on KONEPS, expect the tender notice of the same demand body with the same name on KONEPS between 90 days before the planned month and 90 days after it (and after the plan line appeared). Window closes 2025-07-30.  
  **Happened** 2025-05-20, 89 days later: 한국세라믹기술원, 클링커분석용xrd자동시료교환기. [KONEPS-R25BK00856521-000](https://www.g2b.go.kr/link/PNPE027_01/?bidPbancNo=R25BK00856521&bidPbancOrd=000)
- **Saw** 2025-08-22: 경기도교육청 진접고등학교, 2026학년도 진접고등학교 교복 및 간편복 학교주관구매 업체 선정 공고(재공고) | 발주계획 R25DD20362302 | planned month 2025-10 | 물품 | 제한경쟁 | sector other | budget under 50m KRW. [source](https://www.g2b.go.kr/link/PRCA001_04/?oderPlanNo=R25DD20362302)  
  **Predicted** If a Korean public body publishes an order plan line (발주계획) on KONEPS, expect the tender notice of the same demand body with the same name on KONEPS between 90 days before the planned month and 90 days after it (and after the plan line appeared). Window closes 2026-01-29.  
  **Happened** 2025-08-28, 6 days later: 경기도교육청 진접고등학교, 2026학년도진접고등학교교복및간편복학교주관구매업체선정공고. [KONEPS-R25BK01030691-000](https://www.g2b.go.kr/link/PNPE027_01/?bidPbancNo=R25BK01030691&bidPbancOrd=000)
- **Saw** 2026-01-06: 경기도의료원, 경기도의료원 파주병원 마취기 1set 구매 | 발주계획 R26DD20505743 | planned month 2026-05 | 물품 | 일반경쟁 | sector medical | budget 100m-230m. [source](https://www.g2b.go.kr/link/PRCA001_04/?oderPlanNo=R26DD20505743)  
  **Predicted** If a Korean public body publishes an order plan line (발주계획) on KONEPS, expect the tender notice of the same demand body with the same name on KONEPS between 90 days before the planned month and 90 days after it (and after the plan line appeared). Window closes 2026-08-29.  
  **Happened** 2026-06-01, 146 days later: 경기도의료원, 경기도의료원파주병원마취기1set구매. [KONEPS-R26BK01553925-000](https://www.g2b.go.kr/link/PNPE027_01/?bidPbancNo=R26BK01553925&bidPbancOrd=000)
- **Saw** 2026-01-19: 강원특별자치도, 춘천 퇴계119안전센터 신축 | 발주계획 R26DD20563418 | planned month 2026-03 | 물품 | 일반경쟁 | sector other | budget under 50m KRW. [source](https://www.g2b.go.kr/link/PRCA001_04/?oderPlanNo=R26DD20563418)  
  **Predicted** If a Korean public body publishes an order plan line (발주계획) on KONEPS, expect the tender notice of the same demand body with the same name on KONEPS between 90 days before the planned month and 90 days after it (and after the plan line appeared). Window closes 2026-06-29.  
  **Happened** 2026-02-27, 39 days later: 강원특별자치도, 건설공사안전점검수행기관지정춘천퇴계119안전센터신축공사. [KONEPS-R26BK01361087-000](https://www.g2b.go.kr/link/PNPE027_01/?bidPbancNo=R26BK01361087&bidPbancOrd=000)
- **Saw** 2026-02-23: 새만금개발공사, 새만금 스마트 수변도시 1단계 조성공사 | 발주계획 R26DD20664346 | planned month 2026-06 | 물품 | 일반경쟁 | sector other | budget 230m-500m. [source](https://www.g2b.go.kr/link/PRCA001_04/?oderPlanNo=R26DD20664346)  
  **Predicted** If a Korean public body publishes an order plan line (발주계획) on KONEPS, expect the tender notice of the same demand body with the same name on KONEPS between 90 days before the planned month and 90 days after it (and after the plan line appeared). Window closes 2026-09-29.  
  **Happened** 2026-03-05, 10 days later: 새만금개발공사, 새만금스마트수변도시1단계조성공사3차공사관급자재비규격레미콘입찰공고. [KONEPS-R26BK01370852-000](https://www.g2b.go.kr/link/PNPE027_01/?bidPbancNo=R26BK01370852&bidPbancOrd=000)

Signals with no tender (false alarms): 2025-01-05 한국수력원자력주식회사; 2025-01-20 한국가스공사; 2026-01-16 한국가스안전공사.
Tenders with no signal (misses): [KONEPS-R26BK01857376-000](https://www.g2b.go.kr/link/PNPE027_01/?bidPbancNo=R26BK01857376&bidPbancOrd=000) 2026-11-27; [KONEPS-R26BK01857372-000](https://www.g2b.go.kr/link/PNPE027_01/?bidPbancNo=R26BK01857372&bidPbancOrd=000) 2026-11-27; [KONEPS-R26BK01863346-000](https://www.g2b.go.kr/link/PNPE027_01/?bidPbancNo=R26BK01863346&bidPbancOrd=000) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-02 to 2026-11-27; plus lab/corpus_extra/w4-exhaust-jpkr-koneps-tenders.jsonl (1064841 tenders). Thresholds: lab/bench.py, top of file.
