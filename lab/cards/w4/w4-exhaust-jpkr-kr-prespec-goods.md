# PARTIAL: Korea: KONEPS pre-specification before goods tenders (every 3th number)

**Idea.** Korean public bodies must publish the draft specification of a purchase on KONEPS for comments before the tender notice; the tender notice with the same name follows.
**Rule.** If a Korean public body publishes a pre-specification (사전규격 공개) for a purchase on KONEPS, expect the tender notice with the same name for the same demand body on KONEPS within 45 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** KONEPS (나라장터, g2b.go.kr) order list, search type pre-specification (사전규격공개)

**Verdict: PARTIAL.** fails: lead time (median 8.0 days (need 30))

| | |
|---|---|
| Signals | 37286 in the file, 33781 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 69%: 23300 of 33781 (95% interval 68% to 69%) |
| Baseline 1: same organisations, random days away from the signal's own window | 1.1% (organisation level; after the signal: 69%; n=33623) |
| Baseline 2: matched organisations without the signal | 0% (985 control organisations) |
| Same organisations, same length of time just before the signal | 1.7% |
| Lift over random days | 60.84 (95% interval 55.05 to 67.25) |
| Lift over matched organisations | 15533.67 (95% interval 3135.21 to 76962.90) |
| Lead time (signal to tender) | median 8.0 days; middle half 6.0 to 14.0; 5.4% at least 30 days ahead (n=23300) |
| Real tenders in scope | 726204; caught 34233 (4.7%); missed 691971 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 34726 | 66% (22833) | 4.2% (30749 of 726204) | 63.16 |
| balanced | 45 | 33781 | 69% (23300) | 4.7% (34233 of 726204) | 60.84 |
| wide | 60 | 33087 | 70% (23191) | 4.9% (35786 of 726204) | 56.03 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 33781 scoreable signals (need 30)
- PASS **hit rate**: 69%, 95% interval 68% to 69% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 60.84 (95% interval 55.05 to 67.25) over a baseline of 1.1%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 15533.67 (95% interval 3135.21 to 76962.90) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 8.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-04-08: before 68% (15989 of 23661), after 72% (7311 of 10120)

## Leakage
- Signals with any linked tender: 25672. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 7017 (30%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-04-08: before 68% (15989 of 23661), after 72% (7311 of 10120). Holds.

## Organisations
- 6895 organisations in the signals, 6796 found as buyers in the corpus (6776 exact name, 16 by name inside name, 4 by key words, 0 by national id); 99 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-02-28: 부산교통공사, 2025년 운반용 트롤리 제작구매 | 사전규격 공개 R25BD00030390 | 물품 | sector other | budget 100m-230m. [source](https://www.g2b.go.kr/link/PRVA004_02/?bfSpecRegNo=R25BD00030390)  
  **Predicted** If a Korean public body publishes a pre-specification (사전규격 공개) for a purchase on KONEPS, expect the tender notice with the same name for the same demand body on KONEPS within 45 days. Window closes 2025-04-14.  
  **Happened** 2025-03-24, 24 days later: 부산교통공사, 2025년운반용트롤리제작구매. [KONEPS-R25BK00735895-000](https://www.g2b.go.kr/link/PNPE027_01/?bidPbancNo=R25BK00735895&bidPbancOrd=000)
- **Saw** 2026-03-03: 한국지역난방공사 수원사업소, 수원사업소 동수원열원 기중차단기 구매설치 | 사전규격 공개 R26BD00189375 | 물품 | sector other | budget 100m-230m. [source](https://www.g2b.go.kr/link/PRVA004_02/?bfSpecRegNo=R26BD00189375)  
  **Predicted** If a Korean public body publishes a pre-specification (사전규격 공개) for a purchase on KONEPS, expect the tender notice with the same name for the same demand body on KONEPS within 45 days. Window closes 2026-04-17.  
  **Happened** 2026-03-11, 8 days later: 한국지역난방공사 수원사업소, 수원사업소동수원열원기중차단기구매설치. [KONEPS-R26BK01384737-000](https://www.g2b.go.kr/link/PNPE027_01/?bidPbancNo=R26BK01384737&bidPbancOrd=000)
- **Saw** 2026-04-16: 대통령경호처, 이동형 검색차량 도입 | 사전규격 공개 R26BD00214771 | 물품 | sector transport | budget 230m-500m. [source](https://www.g2b.go.kr/link/PRVA004_02/?bfSpecRegNo=R26BD00214771)  
  **Predicted** If a Korean public body publishes a pre-specification (사전규격 공개) for a purchase on KONEPS, expect the tender notice with the same name for the same demand body on KONEPS within 45 days. Window closes 2026-05-31.  
  **Happened** 2026-04-30, 14 days later: 대통령경호처, 이동형검색차량도입. [KONEPS-R26BK01500634-000](https://www.g2b.go.kr/link/PNPE027_01/?bidPbancNo=R26BK01500634&bidPbancOrd=000)
- **Saw** 2026-05-14: 광주과학기술원, 고성능 GPU 시스템 미니 박스 | 사전규격 공개 R26BD00227555 | 물품 | sector other | budget 100m-230m. [source](https://www.g2b.go.kr/link/PRVA004_02/?bfSpecRegNo=R26BD00227555)  
  **Predicted** If a Korean public body publishes a pre-specification (사전규격 공개) for a purchase on KONEPS, expect the tender notice with the same name for the same demand body on KONEPS within 45 days. Window closes 2026-06-28.  
  **Happened** 2026-05-20, 6 days later: 광주과학기술원, 고성능gpu시스템미니박스. [KONEPS-R26BK01534585-000](https://www.g2b.go.kr/link/PNPE027_01/?bidPbancNo=R26BK01534585&bidPbancOrd=000)
- **Saw** 2026-07-29: 법무부 서울지방교정청 서울남부구치소, 2026년 서울남부구치소 수용자 자비부담 도서 구매 입찰 공고 | 사전규격 공개 R26BD00258081 | 물품 | sector other | budget 100m-230m. [source](https://www.g2b.go.kr/link/PRVA004_02/?bfSpecRegNo=R26BD00258081)  
  **Predicted** If a Korean public body publishes a pre-specification (사전규격 공개) for a purchase on KONEPS, expect the tender notice with the same name for the same demand body on KONEPS within 45 days. Window closes 2026-09-12.  
  **Happened** 2026-08-03, 5 days later: 법무부 서울지방교정청 서울남부구치소, 2026년서울남부구치소수용자자비부담도서구매입찰공고. [KONEPS-R26BK01662519-000](https://www.g2b.go.kr/link/PNPE027_01/?bidPbancNo=R26BK01662519&bidPbancOrd=000)

Signals with no tender (false alarms): 2025-01-06 국립공주대학교; 2025-07-17 인하대학교 의과대학 부속병원; 2026-03-03 국방부 국군의무사령부.
Tenders with no signal (misses): [KONEPS-R26BK01863370-000](https://www.g2b.go.kr/link/PNPE027_01/?bidPbancNo=R26BK01863370&bidPbancOrd=000) 2026-11-27; [KONEPS-R26BK01857376-000](https://www.g2b.go.kr/link/PNPE027_01/?bidPbancNo=R26BK01857376&bidPbancOrd=000) 2026-11-27; [KONEPS-R26BK01857372-000](https://www.g2b.go.kr/link/PNPE027_01/?bidPbancNo=R26BK01857372&bidPbancOrd=000) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-02 to 2026-11-27; plus lab/corpus_extra/w4-exhaust-jpkr-koneps-tenders.jsonl (1064841 tenders). Thresholds: lab/bench.py, top of file.
