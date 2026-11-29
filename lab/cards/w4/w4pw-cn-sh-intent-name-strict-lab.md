# PROVEN: China (Shanghai): procurement intentions, lab, strict join on the project name

**Idea.** A Chinese public buyer must publish its procurement intention (project name, budget, expected month) at least 30 days before buying; the tender notice of the same buyer reuses the project name.
**Rule.** If a Shanghai buyer publishes a procurement intention whose cleaned project name has 4 characters or more, expect within 180 days a tender notice of the same buyer whose project name repeats it (a run of at least 80% of the cleaned name, 6 characters or more), not counting tenders that are only the agency, supervision, design, survey, cost-audit, consulting, testing or assessment contract of the project unless the intention itself was for that service.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Shanghai government procurement portal (政采云), 采购意向公开

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 164 in the file, 150 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 67%: 101 of 150 (95% interval 59% to 74%) |
| Baseline 1: same organisations, random days away from the signal's own window | 5.9% (organisation level; after the signal: 67%; n=150) |
| Baseline 2: matched organisations without the signal | 0% (191 control organisations) |
| Same organisations, same length of time just before the signal | 1.0% |
| Lift over random days | 10.80 (95% interval 5.76 to 20.26) |
| Lift over matched organisations | 203.00 (95% interval 12.73 to 3238.00) |
| Lead time (signal to tender) | median 65.0 days; middle half 49.0 to 89.0; 100% at least 30 days ahead (n=101) |
| Real tenders in scope | 2737; caught 116 (4.2%); missed 2621 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 150 | 51% (76) | 3.0% (81 of 2737) | 9.44 |
| balanced | 180 | 150 | 67% (101) | 4.2% (116 of 2737) | 10.80 |
| wide | 365 | 64 | 77% (49) | 4.8% (130 of 2737) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 150 scoreable signals (need 30)
- PASS **hit rate**: 67%, 95% interval 59% to 74% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 10.80 (95% interval 5.76 to 20.26) over a baseline of 5.9%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 203.00 (95% interval 12.73 to 3238.00) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 65.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-03-09: before 65% (70 of 108), after 74% (31 of 42)

## Leakage
- Signals with any linked tender: 103. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-03-09: before 65% (70 of 108), after 74% (31 of 42). Holds.

## Organisations
- 81 organisations in the signals, 72 found as buyers in the corpus (72 exact name, 0 by name inside name, 0 by key words, 0 by national id); 9 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-03-03: 上海市虹口区疾病预防控制中心, 气相色谱质谱三重四极杆质谱联用仪（含多功能进样系统） |  (FYXV0KDTEEYFQHQ6HUO48G==#1). [source](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=fyxv0kDteEYfqHQ6huo48g%3D%3D)  
  **Predicted** If a Shanghai buyer publishes a procurement intention whose cleaned project name has 4 characters or more, expect within 180 days a tender notice of the same buyer whose project name repeats it (a run of at least 80% of the cleaned name, 6 characters or more), not counting tenders that are only the agency, supervision, design, survey, cost-audit, consulting, testing or assessment contract of the project unless the intention itself was for that service. Window closes 2025-08-30.  
  **Happened** 2025-07-10, 129 days later: 上海市虹口区疾病预防控制中心, 气相色谱质谱三重四极杆质谱联用仪（含多功能进样系统）的公开招标公告. [sh:qxVIPrRAOyUZr0YWUlyGhw==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=qxVIPrRAOyUZr0YWUlyGhw%3D%3D)
- **Saw** 2025-03-25: 上海交通大学医学院, 专家公寓及教师活动中心、门诊家具 |  (QLHHSQRZHC4VMKADPBSAHA==#1). [source](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=qlhHSqrZhc4VMkADpBSahA%3D%3D)  
  **Predicted** If a Shanghai buyer publishes a procurement intention whose cleaned project name has 4 characters or more, expect within 180 days a tender notice of the same buyer whose project name repeats it (a run of at least 80% of the cleaned name, 6 characters or more), not counting tenders that are only the agency, supervision, design, survey, cost-audit, consulting, testing or assessment contract of the project unless the intention itself was for that service. Window closes 2025-09-21.  
  **Happened** 2025-04-29, 35 days later: 上海交通大学医学院, 上海交通大学医学院专家公寓及教师活动中心、门诊家具的公开招标公告. [sh:qH+NjguWe+5NIAw5EWYL2A==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=qH%2BNjguWe%2B5NIAw5EWYL2A%3D%3D)
- **Saw** 2025-03-28: 上海市精神卫生中心, 上海市精神卫生中心检验设备 |  (EKCRJHRBXOE6GL7CVITXXG==#1). [source](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=ekcrJhrbxOe6gL7cVITxxg%3D%3D)  
  **Predicted** If a Shanghai buyer publishes a procurement intention whose cleaned project name has 4 characters or more, expect within 180 days a tender notice of the same buyer whose project name repeats it (a run of at least 80% of the cleaned name, 6 characters or more), not counting tenders that are only the agency, supervision, design, survey, cost-audit, consulting, testing or assessment contract of the project unless the intention itself was for that service. Window closes 2025-09-24.  
  **Happened** 2025-06-25, 89 days later: 上海市精神卫生中心, 上海市精神卫生中心检验设备的公开招标公告. [sh:/MA26h0VaxicHXrqYtRlXg==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=%2FMA26h0VaxicHXrqYtRlXg%3D%3D)
- **Saw** 2025-09-30: 上海市崇明区卫生综合管理服务中心, 社区卫生服务中心、卫校污水处理系统运维服务 |  (HP+JGJULV/ZCSUGG2YLMQW==#1). [source](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=hp%2BJGJULV%2FZcSugg2yLmQw%3D%3D)  
  **Predicted** If a Shanghai buyer publishes a procurement intention whose cleaned project name has 4 characters or more, expect within 180 days a tender notice of the same buyer whose project name repeats it (a run of at least 80% of the cleaned name, 6 characters or more), not counting tenders that are only the agency, supervision, design, survey, cost-audit, consulting, testing or assessment contract of the project unless the intention itself was for that service. Window closes 2026-03-29.  
  **Happened** 2025-11-18, 49 days later: 上海市崇明区卫生综合管理服务中心, 社区卫生服务中心、卫校污水处理系统运维服务的公开招标公告. [sh:f9YKUKFkb4/5yEy289RU9A==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=f9YKUKFkb4%2F5yEy289RU9A%3D%3D)
- **Saw** 2026-03-04: 上海市浦东中学, 生物智慧实验室 |  (F0RW+YVASDPWU40PANECTQ==#1). [source](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=f0Rw%2BYVaSdPwu40PaneCtQ%3D%3D)  
  **Predicted** If a Shanghai buyer publishes a procurement intention whose cleaned project name has 4 characters or more, expect within 180 days a tender notice of the same buyer whose project name repeats it (a run of at least 80% of the cleaned name, 6 characters or more), not counting tenders that are only the agency, supervision, design, survey, cost-audit, consulting, testing or assessment contract of the project unless the intention itself was for that service. Window closes 2026-08-31.  
  **Happened** 2026-05-08, 65 days later: 上海市浦东中学, 2026年浦东中学生物智慧实验室项目的公开招标公告. [sh:XACquhkyEOP7nxZh70jM/w==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=XACquhkyEOP7nxZh70jM%2Fw%3D%3D)

Signals with no tender (false alarms): 2025-03-03 上海中医药大学 (IGS5G4FCU3WVP0INMB7PNA==#1); 2025-09-29 上海科技大学 (X73TUYOVSQU9YIZ7BQLOBA==#1); 2026-03-04 上海市浦东中学 (WKJWFSUAMQ1A1M2YGJISZQ==#1).
Tenders with no signal (misses): [sh:4BUCYRM+6stpXlyokWD2Ag==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=4BUCYRM%2B6stpXlyokWD2Ag%3D%3D) 2026-11-28; [sh:jUTskxhkyrrIuT4Xj3lWTw==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=jUTskxhkyrrIuT4Xj3lWTw%3D%3D) 2026-11-27; [sh:JziVMv1xD1tbipKAcLN+vw==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=JziVMv1xD1tbipKAcLN%2Bvw%3D%3D) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-01 to 2026-11-28; plus lab/corpus_extra/w4pw-cn-sh-tenders-strict.jsonl (32711 tenders). Thresholds: lab/bench.py, top of file.
