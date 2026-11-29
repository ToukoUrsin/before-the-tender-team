# PARTIAL: Korea: KONEPS order plan before medical and laboratory tenders

**Idea.** Korean public bodies publish order plans on KONEPS: one line per planned purchase with a name, a budget and the planned month. The tender notice with the same name follows around the planned month.
**Rule.** If a Korean public body publishes an order plan line (발주계획) on KONEPS, expect the tender notice of the same demand body with the same name on KONEPS between 90 days before the planned month and 90 days after it (and after the plan line appeared).
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** KONEPS (나라장터, g2b.go.kr) order list, search type order plans (발주계획현황)

**Verdict: PARTIAL.** fails: lead time (median 8.0 days (need 30))

| | |
|---|---|
| Signals | 38938 in the file, 31310 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 44%: 13716 of 31310 (95% interval 43% to 44%) |
| Baseline 1: same organisations, random days away from the signal's own window | 2.1% (organisation level; after the signal: 45%; n=17825) |
| Baseline 2: matched organisations without the signal | 0.0% (1162 control organisations) |
| Same organisations, same length of time just before the signal | 4.2% |
| Lift over random days | 21.77 (95% interval 19.65 to 24.13) |
| Lift over matched organisations | 3919.00 (95% interval 1374.59 to 11173.19) |
| Lead time (signal to tender) | median 8.0 days; middle half 6.0 to 14.0; 10% at least 30 days ahead (n=13716) |
| Real tenders in scope | 616989; caught 24018 (3.9%); missed 592971 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how far from the planned month the tender may be
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | [-30, 60] | 34322 | 42% (14447) | 3.5% (21788 of 616989) | 41.28 |
| balanced | 120 | 31310 | 44% (13716) | 3.9% (24018 of 616989) | 21.77 |
| wide | [-180, 210] | 28047 | 43% (12161) | 4.0% (24386 of 616989) | 24.67 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 31310 scoreable signals (need 30)
- PASS **hit rate**: 44%, 95% interval 43% to 44% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 21.77 (95% interval 19.65 to 24.13) over a baseline of 2.1%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 3919.00 (95% interval 1374.59 to 11173.19) over a baseline of 0.0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 8.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-01-28: before 41% (8926 of 21939), after 51% (4790 of 9371)

## Leakage
- Signals with any linked tender: 23030. Tender on or before the signal (and none after): 5874. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 5024 (37%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-01-28: before 41% (8926 of 21939), after 51% (4790 of 9371). Holds.

## Organisations
- 2707 organisations in the signals, 2629 found as buyers in the corpus (2607 exact name, 19 by name inside name, 3 by key words, 0 by national id); 78 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-05-12: 한국환경공단, 2025년 통합환경실험실 분석 소모품 구매 | 발주계획 R25DD20258820 | planned month 2025-05 | 물품 | 제한경쟁 | sector lab | budget 100m-230m. [source](https://www.g2b.go.kr/link/PRCA001_04/?oderPlanNo=R25DD20258820)  
  **Predicted** If a Korean public body publishes an order plan line (발주계획) on KONEPS, expect the tender notice of the same demand body with the same name on KONEPS between 90 days before the planned month and 90 days after it (and after the plan line appeared). Window closes 2025-08-29.  
  **Happened** 2025-05-20, 8 days later: 한국환경공단, 2025년통합환경실험실분석소모품구매. [KONEPS-R25BK00854543-000](https://www.g2b.go.kr/link/PNPE027_01/?bidPbancNo=R25BK00854543&bidPbancOrd=000)
- **Saw** 2025-06-12: 경상북도 영양군, 2025년도 하반기 진료의약품 구매(단가계약)(입찰대행) | 발주계획 R25DD20293324 | planned month 2025-06 | 물품 | 제한경쟁 | sector medical | budget 100m-230m. [source](https://www.g2b.go.kr/link/PRCA001_04/?oderPlanNo=R25DD20293324)  
  **Predicted** If a Korean public body publishes an order plan line (발주계획) on KONEPS, expect the tender notice of the same demand body with the same name on KONEPS between 90 days before the planned month and 90 days after it (and after the plan line appeared). Window closes 2025-09-29.  
  **Happened** 2025-06-18, 6 days later: 경상북도 영양군, 2025년도하반기진료의약품구매단가계약입찰대행. [KONEPS-R25BK00914472-000](https://www.g2b.go.kr/link/PNPE027_01/?bidPbancNo=R25BK00914472&bidPbancOrd=000)
- **Saw** 2026-02-11: 한국보건산업진흥원, AI-Robot 병원모델 구축사업 기획 연구 | 발주계획 R26DD20654100 | planned month 2026-03 | 일반용역 | 제한경쟁 | sector medical | budget 50m-100m. [source](https://www.g2b.go.kr/link/PRCA001_04/?oderPlanNo=R26DD20654100)  
  **Predicted** If a Korean public body publishes an order plan line (발주계획) on KONEPS, expect the tender notice of the same demand body with the same name on KONEPS between 90 days before the planned month and 90 days after it (and after the plan line appeared). Window closes 2026-06-29.  
  **Happened** 2026-03-13, 30 days later: 한국보건산업진흥원, airobot병원모델구축사업기획연구. [KONEPS-R26BK01393640-000](https://www.g2b.go.kr/link/PNPE027_01/?bidPbancNo=R26BK01393640&bidPbancOrd=000)
- **Saw** 2026-06-10: 울산광역시 울주군 울주병원, 울주병원 급식재료 구매 단가계약 | 발주계획 R26DD20787311 | planned month 2026-06 | 물품 | 제한경쟁 | sector medical | budget 50m-100m. [source](https://www.g2b.go.kr/link/PRCA001_04/?oderPlanNo=R26DD20787311)  
  **Predicted** If a Korean public body publishes an order plan line (발주계획) on KONEPS, expect the tender notice of the same demand body with the same name on KONEPS between 90 days before the planned month and 90 days after it (and after the plan line appeared). Window closes 2026-09-29.  
  **Happened** 2026-06-12, 2 days later: 울산광역시 울주군 울주병원, 울주병원급식재료구매단가계약입찰공고. [KONEPS-R26BK01572959-001](https://www.g2b.go.kr/link/PNPE027_01/?bidPbancNo=R26BK01572959&bidPbancOrd=001)
- **Saw** 2026-06-24: 대한적십자사 서울중앙혈액원, 2026년 서울중앙혈액원 혈액공급차량 구매(2인승) | 발주계획 R26DD20802194 | planned month 2026-06 | 물품 | 일반경쟁 | sector medical | budget under 50m KRW. [source](https://www.g2b.go.kr/link/PRCA001_04/?oderPlanNo=R26DD20802194)  
  **Predicted** If a Korean public body publishes an order plan line (발주계획) on KONEPS, expect the tender notice of the same demand body with the same name on KONEPS between 90 days before the planned month and 90 days after it (and after the plan line appeared). Window closes 2026-09-29.  
  **Happened** 2026-07-08, 14 days later: 대한적십자사 서울중앙혈액원, 2026년서울중앙혈액원혈액공급차량구매2인승. [KONEPS-R26BK01622535-000](https://www.g2b.go.kr/link/PNPE027_01/?bidPbancNo=R26BK01622535&bidPbancOrd=000)

Signals with no tender (false alarms): 2025-01-05 한국수력원자력주식회사; 2025-06-12 충북대학교병원; 2026-01-19 세종특별자치시.
Tenders with no signal (misses): [KONEPS-R26BK01863370-000](https://www.g2b.go.kr/link/PNPE027_01/?bidPbancNo=R26BK01863370&bidPbancOrd=000) 2026-11-27; [KONEPS-R26BK01863365-000](https://www.g2b.go.kr/link/PNPE027_01/?bidPbancNo=R26BK01863365&bidPbancOrd=000) 2026-11-27; [KONEPS-R26BK01863216-000](https://www.g2b.go.kr/link/PNPE027_01/?bidPbancNo=R26BK01863216&bidPbancOrd=000) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-02 to 2026-11-27; plus lab/corpus_extra/w4-exhaust-jpkr-koneps-tenders.jsonl (1064841 tenders). Thresholds: lab/bench.py, top of file.
