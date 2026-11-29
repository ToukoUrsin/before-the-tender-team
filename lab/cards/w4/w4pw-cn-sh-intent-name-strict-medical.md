# PROVEN: China (Shanghai): procurement intentions, medical, strict join on the project name

**Idea.** A Chinese public buyer must publish its procurement intention (project name, budget, expected month) at least 30 days before buying; the tender notice of the same buyer reuses the project name.
**Rule.** If a Shanghai buyer publishes a procurement intention whose cleaned project name has 4 characters or more, expect within 180 days a tender notice of the same buyer whose project name repeats it (a run of at least 80% of the cleaned name, 6 characters or more), not counting tenders that are only the agency, supervision, design, survey, cost-audit, consulting, testing or assessment contract of the project unless the intention itself was for that service.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Shanghai government procurement portal (政采云), 采购意向公开

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 222 in the file, 209 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 59%: 124 of 209 (95% interval 53% to 66%) |
| Baseline 1: same organisations, random days away from the signal's own window | 8.2% (organisation level; after the signal: 59%; n=209) |
| Baseline 2: matched organisations without the signal | 0% (208 control organisations) |
| Same organisations, same length of time just before the signal | 5.3% |
| Lift over random days | 7.05 (95% interval 4.45 to 11.18) |
| Lift over matched organisations | 249.00 (95% interval 15.59 to 3976.98) |
| Lead time (signal to tender) | median 75.0 days; middle half 47.8 to 107.2; 98% at least 30 days ahead (n=124) |
| Real tenders in scope | 2849; caught 149 (5.2%); missed 2700 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 209 | 39% (81) | 3.2% (91 of 2849) | 5.65 |
| balanced | 180 | 209 | 59% (124) | 5.2% (149 of 2849) | 7.05 |
| wide | 365 | 121 | 61% (74) | 5.7% (163 of 2849) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 209 scoreable signals (need 30)
- PASS **hit rate**: 59%, 95% interval 53% to 66% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 7.05 (95% interval 4.45 to 11.18) over a baseline of 8.2%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 249.00 (95% interval 15.59 to 3976.98) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 75.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-03-09: before 55% (83 of 151), after 71% (41 of 58)

## Leakage
- Signals with any linked tender: 132. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-03-09: before 55% (83 of 151), after 71% (41 of 58). Holds.

## Organisations
- 96 organisations in the signals, 92 found as buyers in the corpus (90 exact name, 0 by name inside name, 2 by key words, 0 by national id); 4 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-03-03: 上海市虹口区四川北路街道社区卫生服务中心, 彩色多普勒超声诊断仪（具备心脏超声）） |  (GEMUSY+AEZ7U1GFIGWR3DA==#1). [source](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=geMusY%2BaEz7U1gfiGwR3DA%3D%3D)  
  **Predicted** If a Shanghai buyer publishes a procurement intention whose cleaned project name has 4 characters or more, expect within 180 days a tender notice of the same buyer whose project name repeats it (a run of at least 80% of the cleaned name, 6 characters or more), not counting tenders that are only the agency, supervision, design, survey, cost-audit, consulting, testing or assessment contract of the project unless the intention itself was for that service. Window closes 2025-08-30.  
  **Happened** 2025-06-17, 106 days later: 上海市虹口区四川北路街道社区卫生服务中心, 彩色多普勒超声诊断仪（具备心脏超声）的公开招标公告. [sh:DbT7nxjORWZqvJveO5SMvg==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=DbT7nxjORWZqvJveO5SMvg%3D%3D)
- **Saw** 2025-09-05: 上海市浦东新区卫生财务资产与工程安全事务中心, 医用X线诊断设备 |  (HIVLOMKMBIPRNK8O3KWJZG==#1). [source](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=HIvLOmKMBIprNK8o3kWJZg%3D%3D)  
  **Predicted** If a Shanghai buyer publishes a procurement intention whose cleaned project name has 4 characters or more, expect within 180 days a tender notice of the same buyer whose project name repeats it (a run of at least 80% of the cleaned name, 6 characters or more), not counting tenders that are only the agency, supervision, design, survey, cost-audit, consulting, testing or assessment contract of the project unless the intention itself was for that service. Window closes 2026-03-04.  
  **Happened** 2025-10-11, 36 days later: 上海市浦东新区卫生财务资产与工程安全事务中心, 医用X线诊断设备国际公开招标公告. [sh:GVYkAMs+UJ9qTw0WwWTg2w==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=GVYkAMs%2BUJ9qTw0WwWTg2w%3D%3D)
- **Saw** 2025-09-12: 上海市胸科医院, 手术室电动手术床、无影灯 |  (A7JCLZVFKHNXPUP94KFE4W==#1). [source](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=A7JClZVFKHnxPUp94kFE4w%3D%3D)  
  **Predicted** If a Shanghai buyer publishes a procurement intention whose cleaned project name has 4 characters or more, expect within 180 days a tender notice of the same buyer whose project name repeats it (a run of at least 80% of the cleaned name, 6 characters or more), not counting tenders that are only the agency, supervision, design, survey, cost-audit, consulting, testing or assessment contract of the project unless the intention itself was for that service. Window closes 2026-03-11.  
  **Happened** 2025-10-29, 47 days later: 上海市胸科医院, 手术室电动手术床、无影灯的公开招标公告. [sh:gf95NNHaShu8ciWlq/o8Mw==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=gf95NNHaShu8ciWlq%2Fo8Mw%3D%3D)
- **Saw** 2026-03-20: 上海市徐汇区精神卫生中心, 1.5T磁共振成像系统 |  (HFINTK3SC4+YAUNZZZCLYQ==#1). [source](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=HfinTK3sc4%2BYaunZzzClyQ%3D%3D)  
  **Predicted** If a Shanghai buyer publishes a procurement intention whose cleaned project name has 4 characters or more, expect within 180 days a tender notice of the same buyer whose project name repeats it (a run of at least 80% of the cleaned name, 6 characters or more), not counting tenders that are only the agency, supervision, design, survey, cost-audit, consulting, testing or assessment contract of the project unless the intention itself was for that service. Window closes 2026-09-16.  
  **Happened** 2026-06-01, 73 days later: 上海市徐汇区精神卫生中心, 上海市徐汇区政府采购中心--徐汇区精神卫生中心1.5T磁共振成像系统的公开招标公告. [sh:T0Ap4MCaHGcyKgtvfN0UWw==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=T0Ap4MCaHGcyKgtvfN0UWw%3D%3D)
- **Saw** 2026-03-24: 上海市黄浦区五里桥街道社区卫生服务中心, 血液透析机及配套设备 |  (LZ0ZVFXWMGTEVFYMRJRHJW==#1). [source](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=lZ0zvfXWMgTevfYMRJrhjw%3D%3D)  
  **Predicted** If a Shanghai buyer publishes a procurement intention whose cleaned project name has 4 characters or more, expect within 180 days a tender notice of the same buyer whose project name repeats it (a run of at least 80% of the cleaned name, 6 characters or more), not counting tenders that are only the agency, supervision, design, survey, cost-audit, consulting, testing or assessment contract of the project unless the intention itself was for that service. Window closes 2026-09-20.  
  **Happened** 2026-08-06, 135 days later: 上海市黄浦区五里桥街道社区卫生服务中心, 2026年五里桥街道社区卫生服务中心血液透析机及配套设备采购的公开招标公告. [sh:fshvaZbNSUaQK1cBix9hUg==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=fshvaZbNSUaQK1cBix9hUg%3D%3D)

Signals with no tender (false alarms): 2025-03-03 上海市徐汇区牙病防治所 (VSY7CXZQAXC1QZFMIO92WW==#1); 2025-03-26 上海市宝山区吴淞中心医院 (XIKKED41P1QHGZAYNWTFHA==#1); 2026-03-04 上海交通大学医学院附属瑞金医院卢湾分院 (16JAOITFMYLZ7I0A3XXVIA==#1).
Tenders with no signal (misses): [sh:36kn088jPWksz7aDMEmY0w==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=36kn088jPWksz7aDMEmY0w%3D%3D) 2026-11-28; [sh:HiQAUDlELC+4EqRtoBTqMw==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=HiQAUDlELC%2B4EqRtoBTqMw%3D%3D) 2026-11-27; [sh:jUTskxhkyrrIuT4Xj3lWTw==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=jUTskxhkyrrIuT4Xj3lWTw%3D%3D) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-01 to 2026-11-28; plus lab/corpus_extra/w4pw-cn-sh-tenders-strict.jsonl (32711 tenders). Thresholds: lab/bench.py, top of file.
