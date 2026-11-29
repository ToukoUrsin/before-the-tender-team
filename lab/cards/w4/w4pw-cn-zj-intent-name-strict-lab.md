# PROVEN: China (Zhejiang): procurement intentions, lab, strict join on the project name

**Idea.** A Chinese public buyer must publish its procurement intention (project name, budget, expected month) at least 30 days before buying; the tender notice of the same buyer reuses the project name.
**Rule.** If a Zhejiang buyer publishes a procurement intention whose cleaned project name has 4 characters or more, expect within 180 days a tender notice of the same buyer whose project name repeats it (a run of at least 80% of the cleaned name, 6 characters or more), not counting tenders that are only the agency, supervision, design, survey, cost-audit, consulting, testing or assessment contract of the project unless the intention itself was for that service.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Zhejiang government procurement portal (政采云), 采购意向公开

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 2010 in the file, 1762 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 49%: 870 of 1762 (95% interval 47% to 52%) |
| Baseline 1: same organisations, random days away from the signal's own window | 4.2% (organisation level; after the signal: 49%; n=1759) |
| Baseline 2: matched organisations without the signal | 0.1% (387 control organisations) |
| Same organisations, same length of time just before the signal | 2.1% |
| Lift over random days | 11.80 (95% interval 9.39 to 14.83) |
| Lift over matched organisations | 669.62 (95% interval 120.02 to 3735.93) |
| Lead time (signal to tender) | median 70.0 days; middle half 44.0 to 104.0; 91% at least 30 days ahead (n=870) |
| Real tenders in scope | 16321; caught 1183 (7.2%); missed 15138 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 1997 | 36% (723) | 4.7% (764 of 16321) | 10.75 |
| balanced | 180 | 1762 | 49% (870) | 7.2% (1183 of 16321) | 11.80 |
| wide | 365 | 1140 | 53% (599) | 7.8% (1280 of 16321) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1762 scoreable signals (need 30)
- PASS **hit rate**: 49%, 95% interval 47% to 52% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 11.80 (95% interval 9.39 to 14.83) over a baseline of 4.2%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 669.62 (95% interval 120.02 to 3735.93) over a baseline of 0.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 70.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-01-29: before 47% (580 of 1233), after 55% (290 of 529)

## Leakage
- Signals with any linked tender: 1104. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 13 (1.5%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-01-29: before 47% (580 of 1233), after 55% (290 of 529). Holds.

## Organisations
- 517 organisations in the signals, 505 found as buyers in the corpus (500 exact name, 1 by name inside name, 4 by key words, 0 by national id); 12 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-01-27: 浙江省应急管理科学研究院, 大量程精密实验室天平采购项目 | A02100601分析天平及专用天平 (EGK7HAKERYFBYFAINIONKA==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=egK7HaKERyfbyfaiNIonkA%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention whose cleaned project name has 4 characters or more, expect within 180 days a tender notice of the same buyer whose project name repeats it (a run of at least 80% of the cleaned name, 6 characters or more), not counting tenders that are only the agency, supervision, design, survey, cost-audit, consulting, testing or assessment contract of the project unless the intention itself was for that service. Window closes 2025-07-26.  
  **Happened** 2025-06-11, 135 days later: 浙江省应急管理科学研究院, 浙江省应急管理科学研究院大量程精密实验室天平采购项目公开招标公告. [zj:rXSTDmoxqstwvoEWYm1jsg==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=rXSTDmoxqstwvoEWYm1jsg%3D%3D)
- **Saw** 2025-02-07: 绍兴市质量技术监督检测院, 医疗检测仪器一批 | A02109900其他仪器仪表 (IU+IPGVBNMKJVATELGNLMW==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=iu%2BipGvBNmKJVaTELgNlMw%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention whose cleaned project name has 4 characters or more, expect within 180 days a tender notice of the same buyer whose project name repeats it (a run of at least 80% of the cleaned name, 6 characters or more), not counting tenders that are only the agency, supervision, design, survey, cost-audit, consulting, testing or assessment contract of the project unless the intention itself was for that service. Window closes 2025-08-06.  
  **Happened** 2025-04-18, 70 days later: 绍兴市质量技术监督检测院, 关于医疗检测仪器一批采购项目的公开招标公告[绍兴虬实企业管理咨询有限公司]. [zj:iPKyXgiLlvbHbAz4tewQaA==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=iPKyXgiLlvbHbAz4tewQaA%3D%3D)
- **Saw** 2025-05-19: 绍兴市质量技术监督检测院, 油品综合分析仪 | A02109900其他仪器仪表 (GORYJ5IJ0EE6UDOTCYH+OA==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=gORYJ5ij0ee6udoTCYH%2BOA%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention whose cleaned project name has 4 characters or more, expect within 180 days a tender notice of the same buyer whose project name repeats it (a run of at least 80% of the cleaned name, 6 characters or more), not counting tenders that are only the agency, supervision, design, survey, cost-audit, consulting, testing or assessment contract of the project unless the intention itself was for that service. Window closes 2025-11-15.  
  **Happened** 2025-07-02, 44 days later: 绍兴市质量技术监督检测院, 关于绍兴市质量技术监督检测院检测装置更新购置（油品综合分析仪）采购项目的公开招标公告[绍兴虬实企业管理咨询有限公司]. [zj:r2+KPKCPsIW4raM+2+TqOQ==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=r2%2BKPKCPsIW4raM%2B2%2BTqOQ%3D%3D)
- **Saw** 2025-06-27: 浙江师范大学, 离子色谱仪 | A02100408色谱仪 (QDMJA2DDX8MD1P2MNJGHKA==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=qdmja2DdX8md1P2mnJgHkA%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention whose cleaned project name has 4 characters or more, expect within 180 days a tender notice of the same buyer whose project name repeats it (a run of at least 80% of the cleaned name, 6 characters or more), not counting tenders that are only the agency, supervision, design, survey, cost-audit, consulting, testing or assessment contract of the project unless the intention itself was for that service. Window closes 2025-12-24.  
  **Happened** 2025-07-28, 31 days later: 浙江师范大学, 关于浙江师范大学离子色谱仪采购项目公开招标公告[金华市万全招标代理有限公司]. [zj:BYfZhUzE0T/xB01K4h4f4A==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=BYfZhUzE0T%2FxB01K4h4f4A%3D%3D)
- **Saw** 2026-04-07: 金华市特种设备检验检测院, 金华市特种设备检验检测院电梯核心部件智能诊断与可靠性评价实验室装备采购项目信息更正 | A02109900其他仪器仪表 (XYD5XMB+XFU4H5IKI5TQRA==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=XYD5xMb%2BXfU4H5IKi5tqRA%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention whose cleaned project name has 4 characters or more, expect within 180 days a tender notice of the same buyer whose project name repeats it (a run of at least 80% of the cleaned name, 6 characters or more), not counting tenders that are only the agency, supervision, design, survey, cost-audit, consulting, testing or assessment contract of the project unless the intention itself was for that service. Window closes 2026-10-04.  
  **Happened** 2026-07-20, 104 days later: 金华市特种设备检验检测院, 关于金华市特种设备检验检测院电梯核心部件智能诊断与可靠性评价实验室装备采购项目的公开招标公告[金华市天盈招标代理有限公司]. [zj:/TfJQmFZEwbxI9nLsrjhog==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=%2FTfJQmFZEwbxI9nLsrjhog%3D%3D)

Signals with no tender (false alarms): 2025-01-02 缙云县七里小学 (+CSNVOE1VLF8VEHPUK//4A==); 2025-05-21 金华市水文管理中心 (OXQNA5PUMKHWZ0KF6SCXEA==); 2025-12-03 绍兴文理学院 (34WUXJABFADNVA2QZ0R+7W==).
Tenders with no signal (misses): [zj:F12c5Tm9sOQLnBlwWZJYlw==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=F12c5Tm9sOQLnBlwWZJYlw%3D%3D) 2026-11-28; [zj:r6Zed74GE0ly5s4I6zWfyA==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=r6Zed74GE0ly5s4I6zWfyA%3D%3D) 2026-11-27; [zj:BxoP6TKEOv12MwAmEwLHyA==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=BxoP6TKEOv12MwAmEwLHyA%3D%3D) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-01 to 2026-11-28; plus lab/corpus_extra/w4pw-cn-zj-tenders-strict.jsonl (105849 tenders). Thresholds: lab/bench.py, top of file.
