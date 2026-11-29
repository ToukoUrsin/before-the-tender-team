# PARTIAL: Korea: KONEPS order plan before tenders, all business types (every 20th plan number)

**Idea.** Korean public bodies publish order plans on KONEPS: one line per planned purchase with a name, a budget and the planned month. The tender notice with the same name follows around the planned month.
**Rule.** If a Korean public body publishes an order plan line (발주계획) on KONEPS, expect the tender notice of the same demand body with the same name on KONEPS between 90 days before the planned month and 90 days after it (and after the plan line appeared).
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** KONEPS (나라장터, g2b.go.kr) order list, search type order plans (발주계획현황)

**Verdict: PARTIAL.** fails: lead time (median 7.0 days (need 30))

| | |
|---|---|
| Signals | 43856 in the file, 36663 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 34%: 12645 of 36663 (95% interval 34% to 35%) |
| Baseline 1: same organisations, random days away from the signal's own window | 1.5% (organisation level; after the signal: 34%; n=21385) |
| Baseline 2: matched organisations without the signal | 0.0% (816 control organisations) |
| Same organisations, same length of time just before the signal | 3.6% |
| Lift over random days | 22.59 (95% interval 20.24 to 25.23) |
| Lift over matched organisations | 1781.06 (95% interval 853.48 to 3716.73) |
| Lead time (signal to tender) | median 7.0 days; middle half 4.0 to 14.0; 13% at least 30 days ahead (n=12645) |
| Real tenders in scope | 772318; caught 20493 (2.6%); missed 751825 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how far from the planned month the tender may be
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | [-30, 60] | 39182 | 33% (13035) | 2.4% (18618 of 772318) | 43.36 |
| balanced | 120 | 36663 | 34% (12645) | 2.6% (20493 of 772318) | 22.59 |
| wide | [-180, 210] | 33497 | 34% (11532) | 2.8% (21207 of 772318) | 26.88 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 36663 scoreable signals (need 30)
- PASS **hit rate**: 34%, 95% interval 34% to 35% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 22.59 (95% interval 20.24 to 25.23) over a baseline of 1.5%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 1781.06 (95% interval 853.48 to 3716.73) over a baseline of 0.0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 7.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-01-20: before 32% (8430 of 26198), after 40% (4215 of 10465)

## Leakage
- Signals with any linked tender: 24407. Tender on or before the signal (and none after): 9254. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 5780 (46%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-01-20: before 32% (8430 of 26198), after 40% (4215 of 10465). Holds.

## Organisations
- 7092 organisations in the signals, 6942 found as buyers in the corpus (6838 exact name, 97 by name inside name, 7 by key words, 0 by national id); 150 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-04-10: 전북대학교, 대동관 내부 환경개선공사(기계) | 발주계획 R25DD20226400 | planned month 2025-04 | 공사 | 수의계약 | sector construction | budget 50m-100m. [source](https://www.g2b.go.kr/link/PRCA001_04/?oderPlanNo=R25DD20226400)  
  **Predicted** If a Korean public body publishes an order plan line (발주계획) on KONEPS, expect the tender notice of the same demand body with the same name on KONEPS between 90 days before the planned month and 90 days after it (and after the plan line appeared). Window closes 2025-07-30.  
  **Happened** 2025-04-14, 4 days later: 전북대학교, 대동관내부환경개선공사기계. [KONEPS-R25BK00780689-000](https://www.g2b.go.kr/link/PNPE027_01/?bidPbancNo=R25BK00780689&bidPbancOrd=000)
- **Saw** 2025-10-10: 한영대학, AI-XR 융합 플랫폼 및 수소에너지 교육 콘텐츠 개발 | 발주계획 R25DD20395880 | planned month 2025-10 | 기술용역 | 제한경쟁 | sector IT | budget 50m-100m. [source](https://www.g2b.go.kr/link/PRCA001_04/?oderPlanNo=R25DD20395880)  
  **Predicted** If a Korean public body publishes an order plan line (발주계획) on KONEPS, expect the tender notice of the same demand body with the same name on KONEPS between 90 days before the planned month and 90 days after it (and after the plan line appeared). Window closes 2026-01-29.  
  **Happened** 2025-10-17, 7 days later: 한영대학, aixr융합플랫폼및수소에너지교육콘텐츠개발. [KONEPS-R25BK01087937-001](https://www.g2b.go.kr/link/PNPE027_01/?bidPbancNo=R25BK01087937&bidPbancOrd=001)
- **Saw** 2026-01-07: 경기도 수원시, 2026년 권선경찰서 관내 교통안전표지 유지관리(단가계약)  | 발주계획 R26DD20509800 | planned month 2026-01 | 공사 | 수의계약 | sector construction | budget 100m-230m. [source](https://www.g2b.go.kr/link/PRCA001_04/?oderPlanNo=R26DD20509800)  
  **Predicted** If a Korean public body publishes an order plan line (발주계획) on KONEPS, expect the tender notice of the same demand body with the same name on KONEPS between 90 days before the planned month and 90 days after it (and after the plan line appeared). Window closes 2026-05-01.  
  **Happened** 2026-01-08, 1 days later: 경기도 수원시, 2026년권선경찰서관내교통안전표지유지관리단가계약. [KONEPS-R26BK01263316-000](https://www.g2b.go.kr/link/PNPE027_01/?bidPbancNo=R26BK01263316&bidPbancOrd=000)
- **Saw** 2026-02-13: 사단법인 한국정보통신진흥협회, 2026년 WFK NIPA자문단 홈페이지 및 파견지원시스템 유지보수 및 운영지원 | 발주계획 R26DD20657760 | planned month 2026-02 | 일반용역 | 일반경쟁 | sector IT | budget 50m-100m. [source](https://www.g2b.go.kr/link/PRCA001_04/?oderPlanNo=R26DD20657760)  
  **Predicted** If a Korean public body publishes an order plan line (발주계획) on KONEPS, expect the tender notice of the same demand body with the same name on KONEPS between 90 days before the planned month and 90 days after it (and after the plan line appeared). Window closes 2026-06-01.  
  **Happened** 2026-02-27, 14 days later: 사단법인 한국정보통신진흥협회, 2026년wfknipa자문단홈페이지및파견지원시스템유지보수및운영지원. [KONEPS-R26BK01361536-000](https://www.g2b.go.kr/link/PNPE027_01/?bidPbancNo=R26BK01361536&bidPbancOrd=000)
- **Saw** 2026-05-08: 한국토지주택공사, 화성향남2 국도39호선 방음벽 설치공사 시공단계 감독 권한대행 등 건설사업관리엔지니어링 | 발주계획 R26DD20754100 | planned month 2026-06 | 기술용역 | 일반경쟁 | sector other | budget 5bn and more. [source](https://www.g2b.go.kr/link/PRCA001_04/?oderPlanNo=R26DD20754100)  
  **Predicted** If a Korean public body publishes an order plan line (발주계획) on KONEPS, expect the tender notice of the same demand body with the same name on KONEPS between 90 days before the planned month and 90 days after it (and after the plan line appeared). Window closes 2026-09-29.  
  **Happened** 2026-06-15, 38 days later: 한국토지주택공사, 화성향남2국도39호선방음벽설치공사시공단계감독권한대행등건설사업관리엔지니어링. [KONEPS-2602012-00](https://www.g2b.go.kr/link/PNPE027_01/?bidPbancNo=2602012&bidPbancOrd=00)

Signals with no tender (false alarms): 2025-01-05 대전광역시 한밭도서관; 2025-05-08 경기도 용인시; 2026-01-16 경기도 용인시 수지구보건소.
Tenders with no signal (misses): [KONEPS-R26BK01863370-000](https://www.g2b.go.kr/link/PNPE027_01/?bidPbancNo=R26BK01863370&bidPbancOrd=000) 2026-11-27; [KONEPS-R26BK01857376-000](https://www.g2b.go.kr/link/PNPE027_01/?bidPbancNo=R26BK01857376&bidPbancOrd=000) 2026-11-27; [KONEPS-R26BK01857372-000](https://www.g2b.go.kr/link/PNPE027_01/?bidPbancNo=R26BK01857372&bidPbancOrd=000) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-02 to 2026-11-27; plus lab/corpus_extra/w4-exhaust-jpkr-koneps-tenders.jsonl (1064841 tenders). Thresholds: lab/bench.py, top of file.
