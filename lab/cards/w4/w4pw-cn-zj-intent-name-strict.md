# PROVEN: China (Zhejiang): procurement intentions, all sectors, strict join on the project name

**Idea.** A Chinese public buyer must publish its procurement intention (project name, budget, expected month) at least 30 days before buying; the tender notice of the same buyer reuses the project name.
**Rule.** If a Zhejiang buyer publishes a procurement intention whose cleaned project name has 4 characters or more, expect within 180 days a tender notice of the same buyer whose project name repeats it (a run of at least 80% of the cleaned name, 6 characters or more), not counting tenders that are only the agency, supervision, design, survey, cost-audit, consulting, testing or assessment contract of the project unless the intention itself was for that service.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Zhejiang government procurement portal (政采云), 采购意向公开

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 21943 in the file, 21304 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 55%: 11764 of 21304 (95% interval 55% to 56%) |
| Baseline 1: same organisations, random days away from the signal's own window | 8.6% (organisation level; after the signal: 55%; n=17542) |
| Baseline 2: matched organisations without the signal | 0.1% (154 control organisations) |
| Same organisations, same length of time just before the signal | 1.9% |
| Lift over random days | 6.44 (95% interval 6.12 to 6.77) |
| Lift over matched organisations | 730.71 (95% interval 448.35 to 1190.90) |
| Lead time (signal to tender) | median 55.0 days; middle half 38.0 to 80.0; 88% at least 30 days ahead (n=11764) |
| Real tenders in scope | 83238; caught 12975 (16%); missed 70263 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 21304 | 45% (9540) | 12% (10109 of 83238) | 9.55 |
| balanced | 180 | 21304 | 55% (11764) | 16% (12975 of 83238) | 6.44 |
| wide | 365 | 13466 | 58% (7825) | 17% (14131 of 83238) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 21304 scoreable signals (need 30)
- PASS **hit rate**: 55%, 95% interval 55% to 56% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 6.44 (95% interval 6.12 to 6.77) over a baseline of 8.6%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 730.71 (95% interval 448.35 to 1190.90) over a baseline of 0.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 55.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-03-05: before 54% (8114 of 14961), after 58% (3650 of 6343)

## Leakage
- Signals with any linked tender: 12575. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 252 (2.1%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-03-05: before 54% (8114 of 14961), after 58% (3650 of 6343). Holds.

## Organisations
- 5960 organisations in the signals, 5643 found as buyers in the corpus (5623 exact name, 0 by name inside name, 20 by key words, 0 by national id); 317 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-03-03: 杭州市钱塘区人民政府临江街道办事处, 临江街道天网工程二期升级改造租赁服务项目 | C99000000其他服务 (D1F6AD2NFDWVMUAUDDTTW==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=%2Fd1F6aD2nfdwvmUaUDdTTw%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention whose cleaned project name has 4 characters or more, expect within 180 days a tender notice of the same buyer whose project name repeats it (a run of at least 80% of the cleaned name, 6 characters or more), not counting tenders that are only the agency, supervision, design, survey, cost-audit, consulting, testing or assessment contract of the project unless the intention itself was for that service. Window closes 2025-08-30.  
  **Happened** 2025-04-27, 55 days later: 杭州市钱塘区人民政府临江街道办事处, 关于临江街道天网工程二期升级改造租赁服务项目的公开招标公告[浙江经济建设投资咨询中心有限公司]. [zj:5tc+Oll3raq5X6+gi7X4zw==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=5tc%2BOll3raq5X6%2Bgi7X4zw%3D%3D)
- **Saw** 2025-03-03: 临平区文化和广电旅游体育局, 2025年浙江（杭州）国际时尚体育周 | C06990000其他文化、体育、娱乐服务 (LMV9FFG5FDVXXJUFPQI+YG==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=LMv9FFg5FdvXXjUFPqi%2BYg%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention whose cleaned project name has 4 characters or more, expect within 180 days a tender notice of the same buyer whose project name repeats it (a run of at least 80% of the cleaned name, 6 characters or more), not counting tenders that are only the agency, supervision, design, survey, cost-audit, consulting, testing or assessment contract of the project unless the intention itself was for that service. Window closes 2025-08-30.  
  **Happened** 2025-04-10, 38 days later: 临平区文化和广电旅游体育局, 关于2025年浙江（杭州）国际时尚体育周的竞争性磋商公告[杭州中京工程咨询代理有限公司]. [zj:bjFOyBhsUlsIY9VI7K1vsA==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=bjFOyBhsUlsIY9VI7K1vsA%3D%3D)
- **Saw** 2025-09-19: 开化县林业局, 开化县怀玉山区水土保持与生态修复项目（二期） | C09020200林木抚育管理服务 (SMVVFPX3I+2HYKLSKKQW5G==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=smVvFpX3i%2B2HYKLSkKqW5g%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention whose cleaned project name has 4 characters or more, expect within 180 days a tender notice of the same buyer whose project name repeats it (a run of at least 80% of the cleaned name, 6 characters or more), not counting tenders that are only the agency, supervision, design, survey, cost-audit, consulting, testing or assessment contract of the project unless the intention itself was for that service. Window closes 2026-03-18.  
  **Happened** 2025-10-14, 25 days later: 开化县林业局, 关于开化县怀玉山区水土保持与生态修复项目（二期）第一批的公开招标公告[衢州友成项目管理有限公司]. [zj:3pCmIG4WMGnFlCJN+ZlRZQ==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=3pCmIG4WMGnFlCJN%2BZlRZQ%3D%3D)
- **Saw** 2026-03-16: 丽水市莲都区南明山街道公共服务中心, 丽水经开区公办托育服务机构二期采购项目（机器人） | A02019900其他信息化设备 (PRPUZDA7DRPARKF23U9Z/Q==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=PRpuzdA7DRPaRkf23U9z%2FQ%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention whose cleaned project name has 4 characters or more, expect within 180 days a tender notice of the same buyer whose project name repeats it (a run of at least 80% of the cleaned name, 6 characters or more), not counting tenders that are only the agency, supervision, design, survey, cost-audit, consulting, testing or assessment contract of the project unless the intention itself was for that service. Window closes 2026-09-12.  
  **Happened** 2026-06-04, 80 days later: 丽水市莲都区南明山街道公共服务中心, 丽水经开区公办托育服务机构 二期采购项目（办公家具）询价公告. [zj:tNfwQDeh8ahazR4p9fJMIQ==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=tNfwQDeh8ahazR4p9fJMIQ%3D%3D)
- **Saw** 2026-03-23: 海宁市人民政府硖石街道办事处, 硖石街道2026-2027年度社会组织服务中心及社会工作站托管运营项目 | C05990000其他社会服务 (HD00XIK3HC+WZMQZJST6GG==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=hd00XIk3HC%2BWzMQZJst6Gg%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention whose cleaned project name has 4 characters or more, expect within 180 days a tender notice of the same buyer whose project name repeats it (a run of at least 80% of the cleaned name, 6 characters or more), not counting tenders that are only the agency, supervision, design, survey, cost-audit, consulting, testing or assessment contract of the project unless the intention itself was for that service. Window closes 2026-09-19.  
  **Happened** 2026-07-15, 114 days later: 海宁市人民政府硖石街道办事处, 关于硖石街道2026-2027年度社会组织服务中心及社会工作站托管运营项目的公开招标公告[浙江富力诚欣工程顾问有限公司]. [zj:jRzqYXx4nVnP08/1bC0N1A==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=jRzqYXx4nVnP08%2F1bC0N1A%3D%3D)

Signals with no tender (false alarms): 2025-03-01 绍兴市柯桥区柯岩街道办事处 (GDZWCTDZEPTFM28PUDAQJW==); 2025-03-26 嘉兴秀洲高新技术产业开发区管理委员会（本级） (ZVNRLVKKJ6A8HFMSY2W8GW==); 2026-03-03 中国美术学院 (ZYAOZPS9UU+P9DBEGEV9LW==).
Tenders with no signal (misses): [zj:uF5UyceMSyCTnbqZbSsjeg==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=uF5UyceMSyCTnbqZbSsjeg%3D%3D) 2026-11-28; [zj:MKgbr7eOeI2pWpsD8J+07Q==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=MKgbr7eOeI2pWpsD8J%2B07Q%3D%3D) 2026-11-28; [zj:YXzvM2970p5VgKbtXMKquA==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=YXzvM2970p5VgKbtXMKquA%3D%3D) 2026-11-28.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-01 to 2026-11-28; plus lab/corpus_extra/w4pw-cn-zj-tenders-strict.jsonl (105849 tenders). Thresholds: lab/bench.py, top of file.
