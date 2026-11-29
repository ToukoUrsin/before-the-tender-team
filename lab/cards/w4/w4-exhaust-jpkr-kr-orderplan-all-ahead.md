# PROVEN: Korea: KONEPS order plan published a month or more ahead, all business types (every 2th plan number)

**Idea.** Korean public bodies publish order plans on KONEPS: one line per planned purchase with a name, a budget and the planned month. The tender notice with the same name follows around the planned month.
**Rule.** If a Korean public body publishes an order plan line (발주계획) on KONEPS, expect the tender notice of the same demand body with the same name on KONEPS between 90 days before the planned month and 90 days after it (and after the plan line appeared).
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** KONEPS (나라장터, g2b.go.kr) order list, search type order plans (발주계획현황)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 31833 in the file, 26869 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 21%: 5596 of 26869 (95% interval 20% to 21%) |
| Baseline 1: same organisations, random days away from the signal's own window | 4.5% (organisation level; after the signal: 19%; n=16175) |
| Baseline 2: matched organisations without the signal | 0.0% (1396 control organisations) |
| Same organisations, same length of time just before the signal | 3.9% |
| Lift over random days | 4.32 (95% interval 4.00 to 4.67) |
| Lift over matched organisations | 533.00 (95% interval 291.00 to 976.25) |
| Lead time (signal to tender) | median 73.0 days; middle half 22.0 to 126.0; 72% at least 30 days ahead (n=5596) |
| Real tenders in scope | 464171; caught 8965 (1.9%); missed 455206 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how far from the planned month the tender may be
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | [-30, 60] | 28510 | 14% (3983) | 1.2% (5512 of 464171) | 4.54 |
| balanced | 120 | 26869 | 21% (5596) | 1.9% (8965 of 464171) | 4.32 |
| wide | [-180, 210] | 23980 | 23% (5579) | 2.2% (10208 of 464171) | 4.26 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 26869 scoreable signals (need 30)
- PASS **hit rate**: 21%, 95% interval 20% to 21% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 4.32 (95% interval 4.00 to 4.67) over a baseline of 4.5%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 533.00 (95% interval 291.00 to 976.25) over a baseline of 0.0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 73.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-01-16: before 20% (3830 of 18966), after 22% (1766 of 7903)

## Leakage
- Signals with any linked tender: 8239. Tender on or before the signal (and none after): 771. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 522 (9.3%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-01-16: before 20% (3830 of 18966), after 22% (1766 of 7903). Holds.

## Organisations
- 2852 organisations in the signals, 2813 found as buyers in the corpus (2780 exact name, 31 by name inside name, 2 by key words, 0 by national id); 39 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-01-16: 경기도교육청 경기도파주교육지원청, 학교지원센터 내부 리모델링 기계 설비 공사 | 발주계획 R25DD20040804 | planned month 2025-03 | 공사 | 제한경쟁 | sector construction | budget 230m-500m. [source](https://www.g2b.go.kr/link/PRCA001_04/?oderPlanNo=R25DD20040804)  
  **Predicted** If a Korean public body publishes an order plan line (발주계획) on KONEPS, expect the tender notice of the same demand body with the same name on KONEPS between 90 days before the planned month and 90 days after it (and after the plan line appeared). Window closes 2025-06-29.  
  **Happened** 2025-05-22, 126 days later: 경기도교육청 경기도파주교육지원청, 학교지원센터내부리모델링기계설비공사. [KONEPS-R25BK00861627-000](https://www.g2b.go.kr/link/PNPE027_01/?bidPbancNo=R25BK00861627&bidPbancOrd=000)
- **Saw** 2025-04-30: 서울특별시서부교육청 이화여자대학교사범대학부속초등학교, 2025학년도 이대부속초등학교 6학년 수련활동 용역업체선정 입찰 공고 | 발주계획 R25DD20249580 | planned month 2025-06 | 일반용역 | 제한경쟁 | sector other | budget under 50m KRW. [source](https://www.g2b.go.kr/link/PRCA001_04/?oderPlanNo=R25DD20249580)  
  **Predicted** If a Korean public body publishes an order plan line (발주계획) on KONEPS, expect the tender notice of the same demand body with the same name on KONEPS between 90 days before the planned month and 90 days after it (and after the plan line appeared). Window closes 2025-09-29.  
  **Happened** 2025-05-07, 7 days later: 서울특별시서부교육청 이화여자대학교사범대학부속초등학교, 2025학년도이대부속초등학교6학년수련활동용역업체선정입찰공고. [KONEPS-R25BK00828363-000](https://www.g2b.go.kr/link/PNPE027_01/?bidPbancNo=R25BK00828363&bidPbancOrd=000)
- **Saw** 2025-05-01: 경기도교육청 이천양정여자고등학교, 이천양정여고 공간재구조화사업 전기공사 | 발주계획 R25DD20251322 | planned month 2025-07 | 공사 | 일반경쟁 | sector construction | budget 1bn-5bn. [source](https://www.g2b.go.kr/link/PRCA001_04/?oderPlanNo=R25DD20251322)  
  **Predicted** If a Korean public body publishes an order plan line (발주계획) on KONEPS, expect the tender notice of the same demand body with the same name on KONEPS between 90 days before the planned month and 90 days after it (and after the plan line appeared). Window closes 2025-10-29.  
  **Happened** 2025-05-23, 22 days later: 경기도교육청 이천양정여자고등학교, 이천양정여고공간재구조화사업전기공사. [KONEPS-R25BK00859794-000](https://www.g2b.go.kr/link/PNPE027_01/?bidPbancNo=R25BK00859794&bidPbancOrd=000)
- **Saw** 2026-01-05: 인천광역시 소방본부, 재난안전통신망 단말기 주먹마이크 구매 | 발주계획 R26DD20504042 | planned month 2026-03 | 물품 | 일반경쟁 | sector IT | budget 50m-100m. [source](https://www.g2b.go.kr/link/PRCA001_04/?oderPlanNo=R26DD20504042)  
  **Predicted** If a Korean public body publishes an order plan line (발주계획) on KONEPS, expect the tender notice of the same demand body with the same name on KONEPS between 90 days before the planned month and 90 days after it (and after the plan line appeared). Window closes 2026-06-29.  
  **Happened** 2026-03-19, 73 days later: 인천광역시 소방본부, 재난안전통신망단말기주먹마이크구매. [KONEPS-R26BK01407944-000](https://www.g2b.go.kr/link/PNPE027_01/?bidPbancNo=R26BK01407944&bidPbancOrd=000)
- **Saw** 2026-01-19: 충청남도, 종이없는 회의 시스템 구축 | 발주계획 R26DD20570820 | planned month 2026-05 | 일반용역 | 제한경쟁 | sector IT | budget 50m-100m. [source](https://www.g2b.go.kr/link/PRCA001_04/?oderPlanNo=R26DD20570820)  
  **Predicted** If a Korean public body publishes an order plan line (발주계획) on KONEPS, expect the tender notice of the same demand body with the same name on KONEPS between 90 days before the planned month and 90 days after it (and after the plan line appeared). Window closes 2026-08-29.  
  **Happened** 2026-07-28, 190 days later: 충청남도, 종이없는회의시스템구축사업. [KONEPS-R26BK01654840-000](https://www.g2b.go.kr/link/PNPE027_01/?bidPbancNo=R26BK01654840&bidPbancOrd=000)

Signals with no tender (false alarms): 2025-01-05 한국수력원자력주식회사; 2025-01-20 (재)우체국시설관리단; 2026-01-16 국토교통부 원주지방국토관리청.
Tenders with no signal (misses): [KONEPS-R26BK01863370-000](https://www.g2b.go.kr/link/PNPE027_01/?bidPbancNo=R26BK01863370&bidPbancOrd=000) 2026-11-27; [KONEPS-R26BK01863362-000](https://www.g2b.go.kr/link/PNPE027_01/?bidPbancNo=R26BK01863362&bidPbancOrd=000) 2026-11-27; [KONEPS-R26BK01863346-000](https://www.g2b.go.kr/link/PNPE027_01/?bidPbancNo=R26BK01863346&bidPbancOrd=000) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-02 to 2026-11-27; plus lab/corpus_extra/w4-exhaust-jpkr-koneps-tenders.jsonl (1064841 tenders). Thresholds: lab/bench.py, top of file.
