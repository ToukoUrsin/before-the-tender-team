# PROVEN: China (Zhejiang): procurement intentions, lab, join on the project name

**Idea.** A Chinese public buyer must publish its procurement intention (project name, budget, expected month) at least 30 days before buying; the tender notice of the same buyer reuses the project name.
**Rule.** If a Zhejiang buyer publishes a procurement intention, expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Zhejiang government procurement portal (政采云), 采购意向公开

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 2048 in the file, 1795 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 53%: 959 of 1795 (95% interval 51% to 56%) |
| Baseline 1: same organisations, random days away from the signal's own window | 5.1% (organisation level; after the signal: 53%; n=1791) |
| Baseline 2: matched organisations without the signal | 0.2% (387 control organisations) |
| Same organisations, same length of time just before the signal | 2.6% |
| Lift over random days | 10.43 (95% interval 8.51 to 12.79) |
| Lift over matched organisations | 195.82 (95% interval 80.79 to 474.59) |
| Lead time (signal to tender) | median 69.0 days; middle half 44.0 to 104.0; 91% at least 30 days ahead (n=959) |
| Real tenders in scope | 16368; caught 1294 (7.9%); missed 15074 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 2035 | 39% (793) | 5.1% (831 of 16368) | 9.45 |
| balanced | 180 | 1795 | 53% (959) | 7.9% (1294 of 16368) | 10.43 |
| wide | 365 | 1163 | 57% (666) | 8.7% (1421 of 16368) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1795 scoreable signals (need 30)
- PASS **hit rate**: 53%, 95% interval 51% to 56% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 10.43 (95% interval 8.51 to 12.79) over a baseline of 5.1%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 195.82 (95% interval 80.79 to 474.59) over a baseline of 0.2%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 69.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-01-29: before 51% (640 of 1256), after 59% (319 of 539)

## Leakage
- Signals with any linked tender: 1216. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 13 (1.4%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-01-29: before 51% (640 of 1256), after 59% (319 of 539). Holds.

## Organisations
- 521 organisations in the signals, 509 found as buyers in the corpus (504 exact name, 1 by name inside name, 4 by key words, 0 by national id); 12 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-03-06: 杭州市生态环境局临平分局, 2025年生态环境监测与现场监管能力提升装备采购项目 | A02100414多种原理分析仪 (1QEA1PTDVDRBIOEMKLMKDW==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=1qea1pTdVdrBiOEmklmkDw%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention, expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days. Window closes 2025-09-02.  
  **Happened** 2025-05-14, 69 days later: 杭州市生态环境局临平分局, 关于2025年生态环境监测与现场监管能力提升装备采购项目的公开招标公告[杭州瑞拓工程咨询有限公司]. [zj:z6PXpETFs32c0AbbH5T7qQ==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=z6PXpETFs32c0AbbH5T7qQ%3D%3D)
- **Saw** 2025-05-19: 绍兴市质量技术监督检测院, 化工检测仪器一批 | A02109900其他仪器仪表 (3KRQJNG3X7GPECNXIFRAGA==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=3KrQjng3X7gPecnxifrAgA%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention, expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days. Window closes 2025-11-15.  
  **Happened** 2025-07-02, 44 days later: 绍兴市质量技术监督检测院, 关于绍兴市质量技术监督检测院检测装置更新购置（化工检测仪器一批）采购项目的公开招标公告[绍兴虬实企业管理咨询有限公司]. [zj:5vYNS2dmKZ8QZReGj6EFhg==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=5vYNS2dmKZ8QZReGj6EFhg%3D%3D)
- **Saw** 2025-05-30: 浙江师范大学, 道路工程实训设备 | A02100402物理特性分析仪器及校准仪器 (C8VI3CGBMMOSB77W+NCSJW==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=C8vi3cGBmmOSb77w%2BnCSJw%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention, expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days. Window closes 2025-11-26.  
  **Happened** 2025-09-11, 104 days later: 浙江师范大学, 关于道路工程实训设备公开招标公告[浙江师范大学]. [zj:qSAQLK+3Vn6/jycKMtIuzA==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=qSAQLK%2B3Vn6%2FjycKMtIuzA%3D%3D)
- **Saw** 2025-06-05: 浙江省应急管理科学研究院, 工矿重大事故隐患防控技术研究设备采购项目 | A02100599其他试验机,A02100499其他分析仪器 (ULEHNIGNZMJCG+YYPLU8WG==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=ULeHnIGNzMjcG%2BYYplU8wg%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention, expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days. Window closes 2025-12-02.  
  **Happened** 2025-10-19, 136 days later: 浙江省应急管理科学研究院, 工矿重大事故隐患防控技术研究设备采购项目公开招标公告. [zj:z8FDNfibZIZ+VHsKKlXI5w==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=z8FDNfibZIZ%2BVHsKKlXI5w%3D%3D)
- **Saw** 2025-08-05: 浙江大学医学院附属第一医院, 植入式无线动物生理遥测系统 | A02100499其他分析仪器 (OEMEJUB1EUAVCMY9OKUJ3A==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=OEMEJUb1euAvcMY9OKUJ3A%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention, expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days. Window closes 2026-02-01.  
  **Happened** 2025-09-05, 31 days later: 浙江大学医学院附属第一医院, 浙江大学医学院附属第一医院植入式无线动物生理遥测系统项目公开招标公告. [zj:kAMwz+/TYLh+vmFG3f3+kA==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=kAMwz%2B%2FTYLh%2BvmFG3f3%2BkA%3D%3D)

Signals with no tender (false alarms): 2025-01-02 缙云县七里小学 (+CSNVOE1VLF8VEHPUK//4A==); 2025-05-21 浙江工业大学 (8+TLE16A9MFBYCQDM3N7TQ==); 2025-12-03 绍兴文理学院 (17QXXPADIGS2XAUL5OU+SG==).
Tenders with no signal (misses): [zj:F12c5Tm9sOQLnBlwWZJYlw==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=F12c5Tm9sOQLnBlwWZJYlw%3D%3D) 2026-11-28; [zj:r6Zed74GE0ly5s4I6zWfyA==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=r6Zed74GE0ly5s4I6zWfyA%3D%3D) 2026-11-27; [zj:BxoP6TKEOv12MwAmEwLHyA==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=BxoP6TKEOv12MwAmEwLHyA%3D%3D) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-01 to 2026-11-28; plus lab/corpus_extra/w4pw-cn-zj-tenders.jsonl (105849 tenders). Thresholds: lab/bench.py, top of file.
