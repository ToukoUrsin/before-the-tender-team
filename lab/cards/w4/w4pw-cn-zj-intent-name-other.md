# PROVEN: China (Zhejiang): procurement intentions, other, join on the project name

**Idea.** A Chinese public buyer must publish its procurement intention (project name, budget, expected month) at least 30 days before buying; the tender notice of the same buyer reuses the project name.
**Rule.** If a Zhejiang buyer publishes a procurement intention, expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Zhejiang government procurement portal (政采云), 采购意向公开

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 14594 in the file, 14116 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 61%: 8659 of 14116 (95% interval 61% to 62%) |
| Baseline 1: same organisations, random days away from the signal's own window | 11% (organisation level; after the signal: 61%; n=12982) |
| Baseline 2: matched organisations without the signal | 0.2% (193 control organisations) |
| Same organisations, same length of time just before the signal | 2.2% |
| Lift over random days | 5.63 (95% interval 5.35 to 5.93) |
| Lift over matched organisations | 285.79 (95% interval 200.20 to 407.97) |
| Lead time (signal to tender) | median 51.0 days; middle half 36.0 to 74.0; 88% at least 30 days ahead (n=8659) |
| Real tenders in scope | 76098; caught 9632 (13%); missed 66466 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 14116 | 52% (7337) | 10% (7784 of 76098) | 9.40 |
| balanced | 180 | 14116 | 61% (8659) | 13% (9632 of 76098) | 5.63 |
| wide | 365 | 8963 | 63% (5664) | 14% (10320 of 76098) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 14116 scoreable signals (need 30)
- PASS **hit rate**: 61%, 95% interval 61% to 62% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 5.63 (95% interval 5.35 to 5.93) over a baseline of 11%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 285.79 (95% interval 200.20 to 407.97) over a baseline of 0.2%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 51.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-03-05: before 60% (5988 of 9902), after 63% (2671 of 4214)

## Leakage
- Signals with any linked tender: 9107. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 192 (2.2%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-03-05: before 60% (5988 of 9902), after 63% (2671 of 4214). Holds.

## Organisations
- 4877 organisations in the signals, 4634 found as buyers in the corpus (4621 exact name, 0 by name inside name, 13 by key words, 0 by national id); 243 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-03-03: 浙江中医药大学, 浙江中医药大学教学试剂耗材供应合同 | A07026899其他非病人用诊断检验、实验用试
剂 (XHBRLJBOMCDUGAQYR+MOPG==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=XhbRljbOmCDUgAqyr%2BMOpg%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention, expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days. Window closes 2025-08-30.  
  **Happened** 2025-06-17, 106 days later: 浙江中医药大学, 关于浙江中医药大学教学试剂耗材供应（2025年-2026年）的公开招标公告[浙江省成套招标代理有限公司]. [zj:UWYduYCSzTjIQVM+YXDqEw==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=UWYduYCSzTjIQVM%2BYXDqEw%3D%3D)
- **Saw** 2025-09-01: 浙江三门经济开发区管理委员会, 浙江三门经济开发区区域规划水土保持、水资源论证、防洪评估项目 | C99000000其他服务 (LGWT1GC3KTZ1IK8DMCX7/W==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=lgWT1GC3kTZ1IK8dMCX7%2Fw%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention, expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days. Window closes 2026-02-28.  
  **Happened** 2025-09-25, 24 days later: 浙江三门经济开发区管理委员会, 关于浙江三门经济开发区区域规划水土保持、水资源论证、防洪评估项目的公开招标公告[台州市天诚工程造价咨询有限公司]. [zj:Q6AverI/RoFj3czpCbsRhg==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=Q6AverI%2FRoFj3czpCbsRhg%3D%3D)
- **Saw** 2025-09-08: 文成县气象局, 2025年自动站维保服务项目 | C07010100生态资源调查与监测服务 (BCMUYXLD4B5TYEOZ78IAMG==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=BCmuyXlD4b5TYeOz78IaMg%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention, expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days. Window closes 2026-03-07.  
  **Happened** 2025-11-21, 74 days later: 文成县气象局, 关于文成县气象局2025年区域气象自动站维保服务的竞争性磋商公告[浙江欣源工程项目管理有限公司]. [zj:2DPpV+IE1gbO4TMnk5Sl/w==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=2DPpV%2BIE1gbO4TMnk5Sl%2Fw%3D%3D)
- **Saw** 2025-09-22: 浙江省疾病预防控制中心, 2026年微生物实验室系统维护及耗材采购项目 | C23129900其他维修和保养服务 (WWUW/RZNDOKXJPVWPD97GG==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=WwUW%2FrZndOkxJpvWPD97gg%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention, expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days. Window closes 2026-03-21.  
  **Happened** 2025-11-12, 51 days later: 浙江省疾病预防控制中心, 关于浙江省疾病预防控制中心微生物实验室系统维护及耗材采购的竞争性磋商公告[浙江省国际技术设备招标有限公司]. [zj:/7bEhmZjwe/C9EFhEkXg4Q==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=%2F7bEhmZjwe%2FC9EFhEkXg4Q%3D%3D)
- **Saw** 2026-03-23: 温州市体育局, 全民健身公共服务流动驿站委托服务 | C06990000其他文化、体育、娱乐服务 (7VIRKUPRLRSDOOOZ+OAJ4Q==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=7vIrKuprLrSDoOoZ%2BoAJ4Q%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention, expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days. Window closes 2026-09-19.  
  **Happened** 2026-04-28, 36 days later: 温州市体育局, 关于全民健身公共服务流动驿站委托服务的竞争性磋商公告[温州元信工程项目管理有限公司]. [zj:DpBre5uCw7L5MOrziB/V9Q==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=DpBre5uCw7L5MOrziB%2FV9Q%3D%3D)

Signals with no tender (false alarms): 2025-03-01 绍兴市柯桥区柯岩街道办事处 (GDZWCTDZEPTFM28PUDAQJW==); 2025-03-25 杭州市西湖区商务局 (JBJBFZ9DAZPWHSPNDYMWNQ==); 2026-03-03 宁波市自然资源和规划局北仑分局 (UKGWYGQ46LZA5X5OSGP/SQ==).
Tenders with no signal (misses): [zj:uF5UyceMSyCTnbqZbSsjeg==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=uF5UyceMSyCTnbqZbSsjeg%3D%3D) 2026-11-28; [zj:MKgbr7eOeI2pWpsD8J+07Q==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=MKgbr7eOeI2pWpsD8J%2B07Q%3D%3D) 2026-11-28; [zj:YXzvM2970p5VgKbtXMKquA==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=YXzvM2970p5VgKbtXMKquA%3D%3D) 2026-11-28.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-01 to 2026-11-28; plus lab/corpus_extra/w4pw-cn-zj-tenders.jsonl (105849 tenders). Thresholds: lab/bench.py, top of file.
