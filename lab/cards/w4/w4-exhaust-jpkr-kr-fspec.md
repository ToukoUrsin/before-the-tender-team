# PROVEN: Korea: KONEPS foreign-goods specification before the tender

**Idea.** For purchases of foreign goods the specification is published on KONEPS before the tender notice.
**Rule.** If a Korean public body publishes a foreign-goods specification (외자규격공개) on KONEPS, expect the tender notice with the same name for the same demand body within 90 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** KONEPS (나라장터, g2b.go.kr) order list, search type foreign-goods specification (외자규격공개)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 1503 in the file, 1342 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 52%: 695 of 1342 (95% interval 49% to 54%) |
| Baseline 1: same organisations, random days away from the signal's own window | 6.7% (organisation level; after the signal: 52%; n=1342) |
| Baseline 2: matched organisations without the signal | 0.1% (858 control organisations) |
| Same organisations, same length of time just before the signal | 4.8% |
| Lift over random days | 7.66 (95% interval 6.24 to 9.40) |
| Lift over matched organisations | 535.00 (95% interval 95.90 to 2984.67) |
| Lead time (signal to tender) | median 33.0 days; middle half 20.0 to 44.0; 56% at least 30 days ahead (n=695) |
| Real tenders in scope | 162532; caught 920 (0.6%); missed 161612 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 60 | 1373 | 47% (642) | 0.4% (704 of 162532) | 8.74 |
| balanced | 90 | 1342 | 52% (695) | 0.6% (920 of 162532) | 7.66 |
| wide | 120 | 1311 | 53% (699) | 0.6% (977 of 162532) | 6.03 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1342 scoreable signals (need 30)
- PASS **hit rate**: 52%, 95% interval 49% to 54% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 7.66 (95% interval 6.24 to 9.40) over a baseline of 6.7%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 535.00 (95% interval 95.90 to 2984.67) over a baseline of 0.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 33.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-02-12: before 52% (495 of 947), after 51% (200 of 395)

## Leakage
- Signals with any linked tender: 776. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 21 (3.0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-02-12: before 52% (495 of 947), after 51% (200 of 395). Holds.

## Organisations
- 294 organisations in the signals, 289 found as buyers in the corpus (286 exact name, 3 by name inside name, 0 by key words, 0 by national id); 5 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-03-06: 관세청 인천공항세관, 밀리미터파 신변검색기 | 외자규격공개 R25DG00000203 |  | sector other | budget no budget. [source](https://www.g2b.go.kr/link/PRVA004_02/?bfSpecRegNo=R25DG00000203)  
  **Predicted** If a Korean public body publishes a foreign-goods specification (외자규격공개) on KONEPS, expect the tender notice with the same name for the same demand body within 90 days. Window closes 2025-06-04.  
  **Happened** 2025-04-08, 33 days later: 관세청 인천공항세관, 2025년도밀리미터파신변검색기외자구매. [KONEPS-R25BK00770325-000](https://www.g2b.go.kr/link/PNPE027_01/?bidPbancNo=R25BK00770325&bidPbancOrd=000)
- **Saw** 2025-06-27: 한국자동차연구원, 전기 회전제어시스템용 복합환경 성능평가 시스템 | 외자규격공개 R25DG00000557 |  | sector energy | budget no budget. [source](https://www.g2b.go.kr/link/PRVA004_02/?bfSpecRegNo=R25DG00000557)  
  **Predicted** If a Korean public body publishes a foreign-goods specification (외자규격공개) on KONEPS, expect the tender notice with the same name for the same demand body within 90 days. Window closes 2025-09-25.  
  **Happened** 2025-07-17, 20 days later: 한국자동차연구원, 전기회전제어시스템용복합환경성능평가시스템. [KONEPS-R25BK00964371-000](https://www.g2b.go.kr/link/PNPE027_01/?bidPbancNo=R25BK00964371&bidPbancOrd=000)
- **Saw** 2025-07-13: 국립순천대학교 산학협력단, 기체크로마토그래프  텐덤 질량분석기 | 외자규격공개 R25DG00000584 |  | sector lab | budget no budget. [source](https://www.g2b.go.kr/link/PRVA004_02/?bfSpecRegNo=R25DG00000584)  
  **Predicted** If a Korean public body publishes a foreign-goods specification (외자규격공개) on KONEPS, expect the tender notice with the same name for the same demand body within 90 days. Window closes 2025-10-11.  
  **Happened** 2025-07-24, 11 days later: 국립순천대학교 산학협력단, 기체크로마토그래프텐덤질량분석기1종set외자조달. [KONEPS-R25BK00976453-000](https://www.g2b.go.kr/link/PNPE027_01/?bidPbancNo=R25BK00976453&bidPbancOrd=000)
- **Saw** 2026-01-25: 식품의약품안전처, 고성능액체크로마토그래피(PDA/FLD/Reactor) | 외자규격공개 R26DG00000952 |  | sector lab | budget no budget. [source](https://www.g2b.go.kr/link/PRVA004_02/?bfSpecRegNo=R26DG00000952)  
  **Predicted** If a Korean public body publishes a foreign-goods specification (외자규격공개) on KONEPS, expect the tender notice with the same name for the same demand body within 90 days. Window closes 2026-04-25.  
  **Happened** 2026-03-10, 44 days later: 식품의약품안전처, 외자실검11고성능액체크로마토그래피pdafldreactorpda시스템. [KONEPS-R26BK01382098-000](https://www.g2b.go.kr/link/PNPE027_01/?bidPbancNo=R26BK01382098&bidPbancOrd=000)
- **Saw** 2026-08-28: 서울대학교산학협력단, 구리 박막 전기 도금 장치 | 외자규격공개 R26DG00001554 |  | sector energy | budget no budget. [source](https://www.g2b.go.kr/link/PRVA004_02/?bfSpecRegNo=R26DG00001554)  
  **Predicted** If a Korean public body publishes a foreign-goods specification (외자규격공개) on KONEPS, expect the tender notice with the same name for the same demand body within 90 days. Window closes 2026-11-26.  
  **Happened** 2026-10-26, 59 days later: 서울대학교산학협력단, 구리박막전기도금장치electroplatingepcu. [KONEPS-R26BK01792082-000](https://www.g2b.go.kr/link/PNPE027_01/?bidPbancNo=R26BK01792082&bidPbancOrd=000)

Signals with no tender (false alarms): 2025-01-03 농림축산식품부 국립농산물품질관리원; 2025-05-20 농림축산식품부 국립농산물품질관리원 시험연구소; 2026-02-03 농림축산식품부 국립농산물품질관리원 시험연구소.
Tenders with no signal (misses): [KONEPS-R26BK01863216-000](https://www.g2b.go.kr/link/PNPE027_01/?bidPbancNo=R26BK01863216&bidPbancOrd=000) 2026-11-27; [KONEPS-R26BK01863362-000](https://www.g2b.go.kr/link/PNPE027_01/?bidPbancNo=R26BK01863362&bidPbancOrd=000) 2026-11-27; [KONEPS-R26BK01863350-000](https://www.g2b.go.kr/link/PNPE027_01/?bidPbancNo=R26BK01863350&bidPbancOrd=000) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-02 to 2026-11-27; plus lab/corpus_extra/w4-exhaust-jpkr-koneps-tenders.jsonl (1064841 tenders). Thresholds: lab/bench.py, top of file.
