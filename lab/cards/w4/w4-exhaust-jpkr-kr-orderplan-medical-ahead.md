# PARTIAL: Korea: KONEPS order plan published a month or more ahead, medical names

**Idea.** Korean public bodies publish order plans on KONEPS: one line per planned purchase with a name, a budget and the planned month. The tender notice with the same name follows around the planned month.
**Rule.** If a Korean public body publishes an order plan line (발주계획) on KONEPS, expect the tender notice of the same demand body with the same name on KONEPS between 90 days before the planned month and 90 days after it (and after the plan line appeared).
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** KONEPS (나라장터, g2b.go.kr) order list, search type order plans (발주계획현황)

**Verdict: PARTIAL.** fails: lead time (median 16.0 days (need 30))

| | |
|---|---|
| Signals | 2209 in the file, 1563 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 36%: 568 of 1563 (95% interval 34% to 39%) |
| Baseline 1: same organisations, random days away from the signal's own window | 7.4% (organisation level; after the signal: 36%; n=1170) |
| Baseline 2: matched organisations without the signal | 0% (946 control organisations) |
| Same organisations, same length of time just before the signal | 6.6% |
| Lift over random days | 4.81 (95% interval 3.87 to 5.97) |
| Lift over matched organisations | 1137.00 (95% interval 71.09 to 18184.77) |
| Lead time (signal to tender) | median 16.0 days; middle half 8.0 to 89.0; 38% at least 30 days ahead (n=568) |
| Real tenders in scope | 132063; caught 1207 (0.9%); missed 130856 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how far from the planned month the tender may be
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | [-30, 60] | 1665 | 22% (361) | 0.5% (640 of 132063) | 4.44 |
| balanced | 120 | 1563 | 36% (568) | 0.9% (1207 of 132063) | 4.81 |
| wide | [-180, 210] | 1399 | 39% (552) | 1.0% (1276 of 132063) | 4.65 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1563 scoreable signals (need 30)
- PASS **hit rate**: 36%, 95% interval 34% to 39% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 4.81 (95% interval 3.87 to 5.97) over a baseline of 7.4%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 1137.00 (95% interval 71.09 to 18184.77) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 16.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-01-08: before 37% (408 of 1098), after 34% (160 of 465)

## Leakage
- Signals with any linked tender: 1021. Tender on or before the signal (and none after): 178. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 77 (14%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-01-08: before 37% (408 of 1098), after 34% (160 of 465). Holds.

## Organisations
- 282 organisations in the signals, 281 found as buyers in the corpus (276 exact name, 5 by name inside name, 0 by key words, 0 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-01-20: 강원대학교병원, 강원대학교병원 장례식장 장의용품 및 위생용품 단가계약 | 발주계획 R25DD20090014 | planned month 2025-05 | 물품 | 제한경쟁 | sector medical | budget no budget. [source](https://www.g2b.go.kr/link/PRCA001_04/?oderPlanNo=R25DD20090014)  
  **Predicted** If a Korean public body publishes an order plan line (발주계획) on KONEPS, expect the tender notice of the same demand body with the same name on KONEPS between 90 days before the planned month and 90 days after it (and after the plan line appeared). Window closes 2025-08-29.  
  **Happened** 2025-06-25, 156 days later: 강원대학교병원, 강원대학교병원장례식장장의용품및위생용품단가계약. [KONEPS-R25BK00913979-001](https://www.g2b.go.kr/link/PNPE027_01/?bidPbancNo=R25BK00913979&bidPbancOrd=001)
- **Saw** 2025-11-04: 창원경상국립대학교병원, 창원경상국립대학교병원 정보보호시스템 통합 유지보수 용역 | 발주계획 R25DD20426041 | planned month 2026-01 | 일반용역 | 제한경쟁 | sector medical | budget 500m-1bn. [source](https://www.g2b.go.kr/link/PRCA001_04/?oderPlanNo=R25DD20426041)  
  **Predicted** If a Korean public body publishes an order plan line (발주계획) on KONEPS, expect the tender notice of the same demand body with the same name on KONEPS between 90 days before the planned month and 90 days after it (and after the plan line appeared). Window closes 2026-05-01.  
  **Happened** 2025-11-20, 16 days later: 창원경상국립대학교병원, 창원경상국립대학교병원정보보호시스템통합유지보수용역. [KONEPS-R25BK01168920-000](https://www.g2b.go.kr/link/PNPE027_01/?bidPbancNo=R25BK01168920&bidPbancOrd=000)
- **Saw** 2025-11-14: 충청북도청주의료원, 2026년 청주의료원 사업장 폐기물 처리 용역 | 발주계획 R25DD20438681 | planned month 2026-01 | 일반용역 | 제한경쟁 | sector medical | budget 100m-230m. [source](https://www.g2b.go.kr/link/PRCA001_04/?oderPlanNo=R25DD20438681)  
  **Predicted** If a Korean public body publishes an order plan line (발주계획) on KONEPS, expect the tender notice of the same demand body with the same name on KONEPS between 90 days before the planned month and 90 days after it (and after the plan line appeared). Window closes 2026-05-01.  
  **Happened** 2025-11-20, 6 days later: 충청북도청주의료원, 2026년청주의료원사업장폐기물처리용역. [KONEPS-R25BK01164517-000](https://www.g2b.go.kr/link/PNPE027_01/?bidPbancNo=R25BK01164517&bidPbancOrd=000)
- **Saw** 2026-01-05: 충청북도 청주시 상당보건소, 상당보건소 유휴공간 재정비 사업 | 발주계획 R26DD20505102 | planned month 2026-03 | 공사 | 제한경쟁 | sector medical | budget 50m-100m. [source](https://www.g2b.go.kr/link/PRCA001_04/?oderPlanNo=R26DD20505102)  
  **Predicted** If a Korean public body publishes an order plan line (발주계획) on KONEPS, expect the tender notice of the same demand body with the same name on KONEPS between 90 days before the planned month and 90 days after it (and after the plan line appeared). Window closes 2026-06-29.  
  **Happened** 2026-04-03, 88 days later: 충청북도 청주시, 상당보건소유휴공간재정비사업. [KONEPS-R26BK01442021-000](https://www.g2b.go.kr/link/PNPE027_01/?bidPbancNo=R26BK01442021&bidPbancOrd=000)
- **Saw** 2026-03-25: 대한적십자사강원도혈액원, 2026년 강원혈액원 혈액 및 물품 운송 용역 | 발주계획 R26DD20702635 | planned month 2026-05 | 일반용역 | 제한경쟁 | sector medical | budget 50m-100m. [source](https://www.g2b.go.kr/link/PRCA001_04/?oderPlanNo=R26DD20702635)  
  **Predicted** If a Korean public body publishes an order plan line (발주계획) on KONEPS, expect the tender notice of the same demand body with the same name on KONEPS between 90 days before the planned month and 90 days after it (and after the plan line appeared). Window closes 2026-08-29.  
  **Happened** 2026-04-02, 8 days later: 대한적십자사강원도혈액원, 2026년강원혈액원혈액및물품운송용역. [KONEPS-R26BK01438435-001](https://www.g2b.go.kr/link/PNPE027_01/?bidPbancNo=R26BK01438435&bidPbancOrd=001)

Signals with no tender (false alarms): 2025-01-06 경기도의료원 이천병원; 2025-02-27 강원대학교병원; 2026-01-06 경기도의료원.
Tenders with no signal (misses): [KONEPS-R26BK01863326-000](https://www.g2b.go.kr/link/PNPE027_01/?bidPbancNo=R26BK01863326&bidPbancOrd=000) 2026-11-27; [KONEPS-R26BK01863320-000](https://www.g2b.go.kr/link/PNPE027_01/?bidPbancNo=R26BK01863320&bidPbancOrd=000) 2026-11-27; [KONEPS-R26BK01863265-001](https://www.g2b.go.kr/link/PNPE027_01/?bidPbancNo=R26BK01863265&bidPbancOrd=001) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-02 to 2026-11-27; plus lab/corpus_extra/w4-exhaust-jpkr-koneps-tenders.jsonl (1064841 tenders). Thresholds: lab/bench.py, top of file.
