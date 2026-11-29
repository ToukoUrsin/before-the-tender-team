# PROVEN: China (Shanghai): procurement intentions, all sectors, strict join on the project name

**Idea.** A Chinese public buyer must publish its procurement intention (project name, budget, expected month) at least 30 days before buying; the tender notice of the same buyer reuses the project name.
**Rule.** If a Shanghai buyer publishes a procurement intention whose cleaned project name has 4 characters or more, expect within 180 days a tender notice of the same buyer whose project name repeats it (a run of at least 80% of the cleaned name, 6 characters or more), not counting tenders that are only the agency, supervision, design, survey, cost-audit, consulting, testing or assessment contract of the project unless the intention itself was for that service.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Shanghai government procurement portal (政采云), 采购意向公开

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 7737 in the file, 6945 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 54%: 3752 of 6945 (95% interval 53% to 55%) |
| Baseline 1: same organisations, random days away from the signal's own window | 7.4% (organisation level; after the signal: 54%; n=6876) |
| Baseline 2: matched organisations without the signal | 0.1% (141 control organisations) |
| Same organisations, same length of time just before the signal | 1.8% |
| Lift over random days | 7.32 (95% interval 6.71 to 7.98) |
| Lift over matched organisations | 915.24 (95% interval 347.67 to 2409.38) |
| Lead time (signal to tender) | median 55.0 days; middle half 38.0 to 80.0; 96% at least 30 days ahead (n=3752) |
| Real tenders in scope | 22980; caught 3915 (17%); missed 19065 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 6945 | 44% (3040) | 13% (3011 of 22980) | 10.17 |
| balanced | 180 | 6945 | 54% (3752) | 17% (3915 of 22980) | 7.32 |
| wide | 365 | 4391 | 57% (2503) | 18% (4251 of 22980) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 6945 scoreable signals (need 30)
- PASS **hit rate**: 54%, 95% interval 53% to 55% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 7.32 (95% interval 6.71 to 7.98) over a baseline of 7.4%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 915.24 (95% interval 347.67 to 2409.38) over a baseline of 0.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 55.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-03-05: before 53% (2615 of 4915), after 56% (1137 of 2030)

## Leakage
- Signals with any linked tender: 3984. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 28 (0.7%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-03-05: before 53% (2615 of 4915), after 56% (1137 of 2030). Holds.

## Organisations
- 1685 organisations in the signals, 1476 found as buyers in the corpus (1412 exact name, 1 by name inside name, 63 by key words, 0 by national id); 209 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-03-31: 中国（上海）自由贸易试验区临港新片区管理委员会, 临港新片区建设项目规划实施平台统筹和评估 |  (QSGWHTWXNTQFYDZVSWIK/A==#1). [source](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=qSgwhTWXNTQfydzVswiK%2FA%3D%3D)  
  **Predicted** If a Shanghai buyer publishes a procurement intention whose cleaned project name has 4 characters or more, expect within 180 days a tender notice of the same buyer whose project name repeats it (a run of at least 80% of the cleaned name, 6 characters or more), not counting tenders that are only the agency, supervision, design, survey, cost-audit, consulting, testing or assessment contract of the project unless the intention itself was for that service. Window closes 2025-09-27.  
  **Happened** 2025-06-19, 80 days later: 中国（上海）自由贸易试验区临港新片区管理委员会, 临港新片区建设项目规划实施平台统筹和评估的竞争性磋商公告. [sh:VmtR8P+hsL/TJpYmWGPH/w==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=VmtR8P%2BhsL%2FTJpYmWGPH%2Fw%3D%3D)
- **Saw** 2025-09-26: 上海市浦东新区周浦镇文化服务中心, 周浦剧院及文化中心二楼报告厅专业设施设备 |  (WZRXIVD5B/WFFQXN/I180A==#1). [source](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=wZrxIVd5B%2FWffqXn%2Fi180A%3D%3D)  
  **Predicted** If a Shanghai buyer publishes a procurement intention whose cleaned project name has 4 characters or more, expect within 180 days a tender notice of the same buyer whose project name repeats it (a run of at least 80% of the cleaned name, 6 characters or more), not counting tenders that are only the agency, supervision, design, survey, cost-audit, consulting, testing or assessment contract of the project unless the intention itself was for that service. Window closes 2026-03-25.  
  **Happened** 2025-11-20, 55 days later: 上海市浦东新区周浦镇文化服务中心, 周浦剧院及文化中心二楼报告厅专业设施设备的公开招标公告. [sh:fWISbDrx/l6pPrk/OWa1Rg==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=fWISbDrx%2Fl6pPrk%2FOWa1Rg%3D%3D)
- **Saw** 2026-03-07: 上海科技馆, 上海科技馆中国天文诗词互动体验展 |  (C80D/K94BDFDUNGHV+OH3G==#1). [source](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=c80d%2Fk94bDFDuNGhV%2BOh3g%3D%3D)  
  **Predicted** If a Shanghai buyer publishes a procurement intention whose cleaned project name has 4 characters or more, expect within 180 days a tender notice of the same buyer whose project name repeats it (a run of at least 80% of the cleaned name, 6 characters or more), not counting tenders that are only the agency, supervision, design, survey, cost-audit, consulting, testing or assessment contract of the project unless the intention itself was for that service. Window closes 2026-09-03.  
  **Happened** 2026-04-08, 32 days later: 上海科技馆, 上海天文馆（上海科技馆分馆）中国天文诗词互动体验展的公开招标公告. [sh:IclE2G+o11a0NInqkFJjbw==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=IclE2G%2Bo11a0NInqkFJjbw%3D%3D)
- **Saw** 2026-03-20: 上海市闵行区梅陇镇人民政府, 梅陇镇永联村、曹中村城中村改造项目安置房地块土方外运项目 |  (RHHAPWPXDAN0MLTR22/+MQ==#1). [source](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=RHHapWPXdaN0mlTr22%2F%2BmQ%3D%3D)  
  **Predicted** If a Shanghai buyer publishes a procurement intention whose cleaned project name has 4 characters or more, expect within 180 days a tender notice of the same buyer whose project name repeats it (a run of at least 80% of the cleaned name, 6 characters or more), not counting tenders that are only the agency, supervision, design, survey, cost-audit, consulting, testing or assessment contract of the project unless the intention itself was for that service. Window closes 2026-09-16.  
  **Happened** 2026-04-27, 38 days later: 上海市闵行区梅陇镇人民政府, 梅陇镇永联村、曹中村城中村改造项目安置房地块土方外运服务项目的公开招标公告. [sh:9q24syNEqb3BL81lyCrMGQ==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=9q24syNEqb3BL81lyCrMGQ%3D%3D)
- **Saw** 2026-03-31: 中国(上海)自由贸易试验区管理委员会保税区管理局, 人力资源公共服务平台服务项目 |  (JHM8ZPRJ7EDRYICZ9W8AJW==#1). [source](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=JHm8zPRJ7EdrYiCZ9W8aJw%3D%3D)  
  **Predicted** If a Shanghai buyer publishes a procurement intention whose cleaned project name has 4 characters or more, expect within 180 days a tender notice of the same buyer whose project name repeats it (a run of at least 80% of the cleaned name, 6 characters or more), not counting tenders that are only the agency, supervision, design, survey, cost-audit, consulting, testing or assessment contract of the project unless the intention itself was for that service. Window closes 2026-09-27.  
  **Happened** 2026-07-24, 115 days later: 中国(上海)自由贸易试验区管理委员会保税区管理局, 人力资源公共服务平台服务项目的竞争性磋商公告. [sh:uRTPJ6Gi2CjJrn/39uSIEQ==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=uRTPJ6Gi2CjJrn%2F39uSIEQ%3D%3D)

Signals with no tender (false alarms): 2025-03-03 上海市闵行区市容环境卫生管理中心 (KLYJDBHRM3KYBSV7GRXZQ==#1); 2025-03-25 上海市松江区机关事务管理局（本级） (OYKGX6IVFRWGUDKFKH8D6W==#1); 2026-03-03 上海市浦东新区金桥幼儿园 (WKMBBYVCJEHMFS2+MO/2JQ==#1).
Tenders with no signal (misses): [sh:c2mjUeEB3ybuzbygfYQPvg==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=c2mjUeEB3ybuzbygfYQPvg%3D%3D) 2026-11-28; [sh:sQxS72OWGKWjy/OAU2xxpA==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=sQxS72OWGKWjy%2FOAU2xxpA%3D%3D) 2026-11-28; [sh:3C78BU4vjvxQq8qWaR7EZw==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=3C78BU4vjvxQq8qWaR7EZw%3D%3D) 2026-11-28.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-01 to 2026-11-28; plus lab/corpus_extra/w4pw-cn-sh-tenders-strict.jsonl (32711 tenders). Thresholds: lab/bench.py, top of file.
