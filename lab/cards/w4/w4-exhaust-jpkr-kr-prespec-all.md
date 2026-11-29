# PARTIAL: Korea: KONEPS pre-specification before tenders, all business types (every 7th number)

**Idea.** Korean public bodies must publish the draft specification of a purchase on KONEPS for comments before the tender notice; the tender notice with the same name follows.
**Rule.** If a Korean public body publishes a pre-specification (사전규격 공개) for a purchase on KONEPS, expect the tender notice with the same name for the same demand body on KONEPS within 45 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** KONEPS (나라장터, g2b.go.kr) order list, search type pre-specification (사전규격공개)

**Verdict: PARTIAL.** fails: lead time (median 7.0 days (need 30))

| | |
|---|---|
| Signals | 41515 in the file, 37864 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 75%: 28370 of 37864 (95% interval 74% to 75%) |
| Baseline 1: same organisations, random days away from the signal's own window | 0.8% (organisation level; after the signal: 75%; n=37686) |
| Baseline 2: matched organisations without the signal | 0% (878 control organisations) |
| Same organisations, same length of time just before the signal | 1.3% |
| Lift over random days | 92.19 (95% interval 82.45 to 103.09) |
| Lift over matched organisations | 14931.84 (95% interval 3602.35 to 61892.91) |
| Lead time (signal to tender) | median 7.0 days; middle half 6.0 to 13.0; 3.7% at least 30 days ahead (n=28370) |
| Real tenders in scope | 766701; caught 40726 (5.3%); missed 725975 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 38859 | 72% (28173) | 4.9% (37150 of 766701) | 89.86 |
| balanced | 45 | 37864 | 75% (28370) | 5.3% (40726 of 766701) | 92.19 |
| wide | 60 | 37126 | 76% (28203) | 5.6% (42720 of 766701) | 89.27 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 37864 scoreable signals (need 30)
- PASS **hit rate**: 75%, 95% interval 74% to 75% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 92.19 (95% interval 82.45 to 103.09) over a baseline of 0.8%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 14931.84 (95% interval 3602.35 to 61892.91) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 7.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-03-19: before 74% (19685 of 26609), after 77% (8685 of 11255)

## Leakage
- Signals with any linked tender: 31062. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 9805 (35%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-03-19: before 74% (19685 of 26609), after 77% (8685 of 11255). Holds.

## Organisations
- 7777 organisations in the signals, 7688 found as buyers in the corpus (7667 exact name, 15 by name inside name, 6 by key words, 0 by national id); 89 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-04-10: 대한적십자사경기도지사, 2025년 5월, 8월 희망풍차 지원물품 제작 | 사전규격 공개 R25BD00052406 | 물품 | sector other | budget 230m-500m. [source](https://www.g2b.go.kr/link/PRVA004_02/?bfSpecRegNo=R25BD00052406)  
  **Predicted** If a Korean public body publishes a pre-specification (사전규격 공개) for a purchase on KONEPS, expect the tender notice with the same name for the same demand body on KONEPS within 45 days. Window closes 2025-05-25.  
  **Happened** 2025-04-23, 13 days later: 대한적십자사경기도지사, 2025년5월8월희망풍차지원물품제작. [KONEPS-R25BK00809105-000](https://www.g2b.go.kr/link/PNPE027_01/?bidPbancNo=R25BK00809105&bidPbancOrd=000)
- **Saw** 2025-06-18: 국립소방병원, 국립소방병원 [의료기기] 자동혈구세척기 1SET | 사전규격 공개 R25BD00082238 | 물품 | sector medical | budget no budget. [source](https://www.g2b.go.kr/link/PRVA004_02/?bfSpecRegNo=R25BD00082238)  
  **Predicted** If a Korean public body publishes a pre-specification (사전규격 공개) for a purchase on KONEPS, expect the tender notice with the same name for the same demand body on KONEPS within 45 days. Window closes 2025-08-02.  
  **Happened** 2025-07-09, 21 days later: 국립소방병원, 국립소방병원의료기기자동혈구세척기1set. [KONEPS-R25BK00950527-000](https://www.g2b.go.kr/link/PNPE027_01/?bidPbancNo=R25BK00950527&bidPbancOrd=000)
- **Saw** 2025-06-26: 한국지방재정공제회, 지방계약에서의 지역제한 제도개선 연구용역 | 사전규격 공개 R25BD00085308 | 일반용역 | sector other | budget under 50m KRW. [source](https://www.g2b.go.kr/link/PRVA004_02/?bfSpecRegNo=R25BD00085308)  
  **Predicted** If a Korean public body publishes a pre-specification (사전규격 공개) for a purchase on KONEPS, expect the tender notice with the same name for the same demand body on KONEPS within 45 days. Window closes 2025-08-10.  
  **Happened** 2025-07-01, 5 days later: 한국지방재정공제회, 지방계약에서의지역제한제도개선연구용역. [KONEPS-R25BK00935838-000](https://www.g2b.go.kr/link/PNPE027_01/?bidPbancNo=R25BK00935838&bidPbancOrd=000)
- **Saw** 2026-01-14: 나사렛대학교, 나사렛대학교 정보시스템 간편인증 구축 사업 | 사전규격 공개 R26BD00165693 | 물품 | sector IT | budget under 50m KRW. [source](https://www.g2b.go.kr/link/PRVA004_02/?bfSpecRegNo=R26BD00165693)  
  **Predicted** If a Korean public body publishes a pre-specification (사전규격 공개) for a purchase on KONEPS, expect the tender notice with the same name for the same demand body on KONEPS within 45 days. Window closes 2026-02-28.  
  **Happened** 2026-01-20, 6 days later: 나사렛대학교, 나사렛대학교정보시스템간편인증구축사업. [KONEPS-R26BK01282851-000](https://www.g2b.go.kr/link/PNPE027_01/?bidPbancNo=R26BK01282851&bidPbancOrd=000)
- **Saw** 2026-09-21: 수성대학교, 수성대학교 기숙사(안나관) 집기비품 철거 및 폐기 시행 용역 업체선정 공고 | 사전규격 공개 R26BD00276966 | 일반용역 | sector other | budget no budget. [source](https://www.g2b.go.kr/link/PRVA004_02/?bfSpecRegNo=R26BD00276966)  
  **Predicted** If a Korean public body publishes a pre-specification (사전규격 공개) for a purchase on KONEPS, expect the tender notice with the same name for the same demand body on KONEPS within 45 days. Window closes 2026-11-05.  
  **Happened** 2026-09-28, 7 days later: 수성대학교, 수성대학교기숙사안나관집기비품철거및폐기시행용역업체선정공고. [KONEPS-R26BK01747215-000](https://www.g2b.go.kr/link/PNPE027_01/?bidPbancNo=R26BK01747215&bidPbancOrd=000)

Signals with no tender (false alarms): 2025-01-04 한국토지주택공사; 2025-07-02 경기도교육청 경기도용인교육지원청 처인초등학교; 2026-02-11 강릉영동대학.
Tenders with no signal (misses): [KONEPS-R26BK01863370-000](https://www.g2b.go.kr/link/PNPE027_01/?bidPbancNo=R26BK01863370&bidPbancOrd=000) 2026-11-27; [KONEPS-R26BK01857376-000](https://www.g2b.go.kr/link/PNPE027_01/?bidPbancNo=R26BK01857376&bidPbancOrd=000) 2026-11-27; [KONEPS-R26BK01857372-000](https://www.g2b.go.kr/link/PNPE027_01/?bidPbancNo=R26BK01857372&bidPbancOrd=000) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-02 to 2026-11-27; plus lab/corpus_extra/w4-exhaust-jpkr-koneps-tenders.jsonl (1064841 tenders). Thresholds: lab/bench.py, top of file.
