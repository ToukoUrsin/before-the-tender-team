# PARTIAL: Korea: KONEPS pre-specification before medical and laboratory tenders

**Idea.** Korean public bodies must publish the draft specification of a purchase on KONEPS for comments before the tender notice; the tender notice with the same name follows.
**Rule.** If a Korean public body publishes a pre-specification (사전규격 공개) for a purchase on KONEPS, expect the tender notice with the same name for the same demand body on KONEPS within 45 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** KONEPS (나라장터, g2b.go.kr) order list, search type pre-specification (사전규격공개)

**Verdict: PARTIAL.** fails: lead time (median 8.0 days (need 30))

| | |
|---|---|
| Signals | 23018 in the file, 21027 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 76%: 16037 of 21027 (95% interval 76% to 77%) |
| Baseline 1: same organisations, random days away from the signal's own window | 1.3% (organisation level; after the signal: 76%; n=21008) |
| Baseline 2: matched organisations without the signal | 0% (1269 control organisations) |
| Same organisations, same length of time just before the signal | 1.6% |
| Lift over random days | 57.88 (95% interval 51.48 to 65.08) |
| Lift over matched organisations | 14579.55 (95% interval 2249.86 to 94478.52) |
| Lead time (signal to tender) | median 8.0 days; middle half 6.0 to 14.0; 4.9% at least 30 days ahead (n=16037) |
| Real tenders in scope | 545753; caught 24980 (4.6%); missed 520773 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 21609 | 73% (15766) | 4.0% (22046 of 545753) | 56.08 |
| balanced | 45 | 21027 | 76% (16037) | 4.6% (24980 of 545753) | 57.88 |
| wide | 60 | 20580 | 78% (15967) | 4.8% (26330 of 545753) | 55.62 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 21027 scoreable signals (need 30)
- PASS **hit rate**: 76%, 95% interval 76% to 77% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 57.88 (95% interval 51.48 to 65.08) over a baseline of 1.3%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 14579.55 (95% interval 2249.86 to 94478.52) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 8.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-04-10: before 75% (11114 of 14756), after 78% (4923 of 6271)

## Leakage
- Signals with any linked tender: 17777. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 4578 (28%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-04-10: before 75% (11114 of 14756), after 78% (4923 of 6271). Holds.

## Organisations
- 2084 organisations in the signals, 2045 found as buyers in the corpus (2039 exact name, 4 by name inside name, 2 by key words, 0 by national id); 39 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-03-05: 한국화학연구원, 액체크로마토그래피 질량분석기 | 사전규격 공개 R25BD00031446 | 물품 | sector lab | budget 100m-230m. [source](https://www.g2b.go.kr/link/PRVA004_02/?bfSpecRegNo=R25BD00031446)  
  **Predicted** If a Korean public body publishes a pre-specification (사전규격 공개) for a purchase on KONEPS, expect the tender notice with the same name for the same demand body on KONEPS within 45 days. Window closes 2025-04-19.  
  **Happened** 2025-03-11, 6 days later: 한국화학연구원, 액체크로마토그래피질량분석기. [KONEPS-R25BK00702262-000](https://www.g2b.go.kr/link/PNPE027_01/?bidPbancNo=R25BK00702262&bidPbancOrd=000)
- **Saw** 2025-09-22: 충남대학교 산학협력단, 공초점 현미경 구매(신진연구자 인프라 지원사업) | 사전규격 공개 R25BD00117424 | 물품 | sector lab | budget 230m-500m. [source](https://www.g2b.go.kr/link/PRVA004_02/?bfSpecRegNo=R25BD00117424)  
  **Predicted** If a Korean public body publishes a pre-specification (사전규격 공개) for a purchase on KONEPS, expect the tender notice with the same name for the same demand body on KONEPS within 45 days. Window closes 2025-11-06.  
  **Happened** 2025-10-15, 23 days later: 충남대학교 산학협력단, 공초점현미경구매신진연구자인프라지원사업. [KONEPS-R25BK01090063-000](https://www.g2b.go.kr/link/PNPE027_01/?bidPbancNo=R25BK01090063&bidPbancOrd=000)
- **Saw** 2026-03-23: 서울대학교병원, 서울대학교병원 [의료기기]Automatic Coverslipper 1SET | 사전규격 공개 R26BD00201039 | 물품 | sector medical | budget under 50m KRW. [source](https://www.g2b.go.kr/link/PRVA004_02/?bfSpecRegNo=R26BD00201039)  
  **Predicted** If a Korean public body publishes a pre-specification (사전규격 공개) for a purchase on KONEPS, expect the tender notice with the same name for the same demand body on KONEPS within 45 days. Window closes 2026-05-07.  
  **Happened** 2026-04-06, 14 days later: 서울대학교병원, 서울대학교병원의료기기automaticcoverslipper1set. [KONEPS-R26BK01443690-000](https://www.g2b.go.kr/link/PNPE027_01/?bidPbancNo=R26BK01443690&bidPbancOrd=000)
- **Saw** 2026-04-08: 조달청 조달품질원, 시험실 물품 구매(지구력시험기) | 사전규격 공개 R26BD00210033 | 물품 | sector lab | budget 100m-230m. [source](https://www.g2b.go.kr/link/PRVA004_02/?bfSpecRegNo=R26BD00210033)  
  **Predicted** If a Korean public body publishes a pre-specification (사전규격 공개) for a purchase on KONEPS, expect the tender notice with the same name for the same demand body on KONEPS within 45 days. Window closes 2026-05-23.  
  **Happened** 2026-04-16, 8 days later: 조달청 조달품질원, 시험실물품구매지구력시험기. [KONEPS-R26BK01468936-000](https://www.g2b.go.kr/link/PNPE027_01/?bidPbancNo=R26BK01468936&bidPbancOrd=000)
- **Saw** 2026-07-02: 충청남도 서산의료원, 서산의료원 의료폐기물 처리 용역 사전규격 공개 | 사전규격 공개 R26BD00247690 | 일반용역 | sector medical | budget 50m-100m. [source](https://www.g2b.go.kr/link/PRVA004_02/?bfSpecRegNo=R26BD00247690)  
  **Predicted** If a Korean public body publishes a pre-specification (사전규격 공개) for a purchase on KONEPS, expect the tender notice with the same name for the same demand body on KONEPS within 45 days. Window closes 2026-08-16.  
  **Happened** 2026-07-08, 6 days later: 충청남도 서산의료원, 서산의료원의료폐기물처리용역입찰공고. [KONEPS-R26BK01623483-000](https://www.g2b.go.kr/link/PNPE027_01/?bidPbancNo=R26BK01623483&bidPbancOrd=000)

Signals with no tender (false alarms): 2025-01-06 서울시 시립보라매병원; 2025-07-25 전남광주통합특별시 고흥군; 2026-03-12 경북대학교병원.
Tenders with no signal (misses): [KONEPS-R26BK01863370-000](https://www.g2b.go.kr/link/PNPE027_01/?bidPbancNo=R26BK01863370&bidPbancOrd=000) 2026-11-27; [KONEPS-R26BK01863365-000](https://www.g2b.go.kr/link/PNPE027_01/?bidPbancNo=R26BK01863365&bidPbancOrd=000) 2026-11-27; [KONEPS-R26BK01863216-000](https://www.g2b.go.kr/link/PNPE027_01/?bidPbancNo=R26BK01863216&bidPbancOrd=000) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-02 to 2026-11-27; plus lab/corpus_extra/w4-exhaust-jpkr-koneps-tenders.jsonl (1064841 tenders). Thresholds: lab/bench.py, top of file.
