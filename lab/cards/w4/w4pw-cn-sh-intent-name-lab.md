# PROVEN: China (Shanghai): procurement intentions, lab, join on the project name

**Idea.** A Chinese public buyer must publish its procurement intention (project name, budget, expected month) at least 30 days before buying; the tender notice of the same buyer reuses the project name.
**Rule.** If a Shanghai buyer publishes a procurement intention, expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Shanghai government procurement portal (政采云), 采购意向公开

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 166 in the file, 152 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 69%: 105 of 152 (95% interval 61% to 76%) |
| Baseline 1: same organisations, random days away from the signal's own window | 6.2% (organisation level; after the signal: 69%; n=152) |
| Baseline 2: matched organisations without the signal | 0% (191 control organisations) |
| Same organisations, same length of time just before the signal | 2.0% |
| Lift over random days | 10.62 (95% interval 5.77 to 19.55) |
| Lift over matched organisations | 211.00 (95% interval 13.23 to 3365.14) |
| Lead time (signal to tender) | median 65.0 days; middle half 49.0 to 83.0; 100% at least 30 days ahead (n=105) |
| Real tenders in scope | 2744; caught 121 (4.4%); missed 2623 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 152 | 53% (80) | 3.1% (86 of 2744) | 10.97 |
| balanced | 180 | 152 | 69% (105) | 4.4% (121 of 2744) | 10.62 |
| wide | 365 | 64 | 77% (49) | 5.0% (137 of 2744) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 152 scoreable signals (need 30)
- PASS **hit rate**: 69%, 95% interval 61% to 76% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 10.62 (95% interval 5.77 to 19.55) over a baseline of 6.2%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 211.00 (95% interval 13.23 to 3365.14) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 65.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-03-09: before 67% (73 of 109), after 74% (32 of 43)

## Leakage
- Signals with any linked tender: 108. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-03-09: before 67% (73 of 109), after 74% (32 of 43). Holds.

## Organisations
- 83 organisations in the signals, 74 found as buyers in the corpus (74 exact name, 0 by name inside name, 0 by key words, 0 by national id); 9 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-03-20: 上海市农产品质量安全中心, 全自动微生物质谱检测系统 |  (1RBSFB3HGP4M75YFFO+FBQ==#1). [source](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=1RbSfB3hGp4m75yFfo%2BfbQ%3D%3D)  
  **Predicted** If a Shanghai buyer publishes a procurement intention, expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days. Window closes 2025-09-16.  
  **Happened** 2025-04-24, 35 days later: 上海市农产品质量安全中心, 全自动微生物质谱检测系统的公开招标公告. [sh:jcElNfcD558R9tZcwF9apQ==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=jcElNfcD558R9tZcwF9apQ%3D%3D)
- **Saw** 2025-03-27: 上海市上海中学, 2025年上海中学航空实验室升级设备采购 |  (2MOSN/RJB0UZP0NZQXDDAW==#1). [source](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=2mOSn%2FRjb0uzP0NzqXDdAw%3D%3D)  
  **Predicted** If a Shanghai buyer publishes a procurement intention, expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days. Window closes 2025-09-23.  
  **Happened** 2025-06-18, 83 days later: 上海市上海中学, 2025年上海中学航空实验室升级设备采购的公开招标公告. [sh:VnAZ6AktbbPnyVyHcdftJA==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=VnAZ6AktbbPnyVyHcdftJA%3D%3D)
- **Saw** 2025-09-30: 上海市崇明区卫生综合管理服务中心, 社区卫生服务中心、卫校污水处理系统运维服务 |  (HP+JGJULV/ZCSUGG2YLMQW==#1). [source](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=hp%2BJGJULV%2FZcSugg2yLmQw%3D%3D)  
  **Predicted** If a Shanghai buyer publishes a procurement intention, expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days. Window closes 2026-03-29.  
  **Happened** 2025-11-18, 49 days later: 上海市崇明区卫生综合管理服务中心, 社区卫生服务中心、卫校污水处理系统运维服务的公开招标公告. [sh:f9YKUKFkb4/5yEy289RU9A==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=f9YKUKFkb4%2F5yEy289RU9A%3D%3D)
- **Saw** 2026-03-04: 上海市浦东中学, 生物智慧实验室 |  (F0RW+YVASDPWU40PANECTQ==#1). [source](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=f0Rw%2BYVaSdPwu40PaneCtQ%3D%3D)  
  **Predicted** If a Shanghai buyer publishes a procurement intention, expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days. Window closes 2026-08-31.  
  **Happened** 2026-05-08, 65 days later: 上海市浦东中学, 2026年浦东中学生物智慧实验室项目的公开招标公告. [sh:XACquhkyEOP7nxZh70jM/w==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=XACquhkyEOP7nxZh70jM%2Fw%3D%3D)
- **Saw** 2026-03-25: 上海海洋大学, 激光共聚焦显微镜 |  (FV9CWAR02Q1CBOTVHNYGOA==#1). [source](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=fv9cwAR02q1cboTVHnygOA%3D%3D)  
  **Predicted** If a Shanghai buyer publishes a procurement intention, expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days. Window closes 2026-09-21.  
  **Happened** 2026-07-29, 126 days later: 上海海洋大学, 激光共聚焦显微拉曼光谱仪国际公开招标公告. [sh:NG0/j1dt7jPee+zZghkskw==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=NG0%2Fj1dt7jPee%2BzZghkskw%3D%3D)

Signals with no tender (false alarms): 2025-03-03 上海中医药大学 (IGS5G4FCU3WVP0INMB7PNA==#1); 2025-09-12 上海市第五人民医院 (FQTZQVZSRSAUTPBN6S2/CQ==#1); 2026-03-04 上海市浦东中学 (WKJWFSUAMQ1A1M2YGJISZQ==#1).
Tenders with no signal (misses): [sh:4BUCYRM+6stpXlyokWD2Ag==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=4BUCYRM%2B6stpXlyokWD2Ag%3D%3D) 2026-11-28; [sh:jUTskxhkyrrIuT4Xj3lWTw==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=jUTskxhkyrrIuT4Xj3lWTw%3D%3D) 2026-11-27; [sh:JziVMv1xD1tbipKAcLN+vw==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=JziVMv1xD1tbipKAcLN%2Bvw%3D%3D) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-01 to 2026-11-28; plus lab/corpus_extra/w4pw-cn-sh-tenders.jsonl (32711 tenders). Thresholds: lab/bench.py, top of file.
