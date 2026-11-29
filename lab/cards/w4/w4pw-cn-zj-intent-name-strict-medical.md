# PROVEN: China (Zhejiang): procurement intentions, medical, strict join on the project name

**Idea.** A Chinese public buyer must publish its procurement intention (project name, budget, expected month) at least 30 days before buying; the tender notice of the same buyer reuses the project name.
**Rule.** If a Zhejiang buyer publishes a procurement intention whose cleaned project name has 4 characters or more, expect within 180 days a tender notice of the same buyer whose project name repeats it (a run of at least 80% of the cleaned name, 6 characters or more), not counting tenders that are only the agency, supervision, design, survey, cost-audit, consulting, testing or assessment contract of the project unless the intention itself was for that service.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Zhejiang government procurement portal (政采云), 采购意向公开

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 8496 in the file, 7475 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 25%: 1846 of 7475 (95% interval 24% to 26%) |
| Baseline 1: same organisations, random days away from the signal's own window | 3.5% (organisation level; after the signal: 24%; n=7367) |
| Baseline 2: matched organisations without the signal | 0.0% (378 control organisations) |
| Same organisations, same length of time just before the signal | 3.0% |
| Lift over random days | 6.93 (95% interval 6.11 to 7.86) |
| Lift over matched organisations | 595.65 (95% interval 195.58 to 1814.06) |
| Lead time (signal to tender) | median 68.0 days; middle half 41.0 to 112.0; 90% at least 30 days ahead (n=1846) |
| Real tenders in scope | 25083; caught 2538 (10%); missed 22545 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 8343 | 16% (1359) | 6.3% (1577 of 25083) | 5.14 |
| balanced | 180 | 7475 | 25% (1846) | 10% (2538 of 25083) | 6.93 |
| wide | 365 | 4950 | 29% (1442) | 12% (3121 of 25083) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 7475 scoreable signals (need 30)
- PASS **hit rate**: 25%, 95% interval 24% to 26% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 6.93 (95% interval 6.11 to 7.86) over a baseline of 3.5%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 595.65 (95% interval 195.58 to 1814.06) over a baseline of 0.0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 68.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-01-13: before 25% (1328 of 5233), after 23% (518 of 2242)

## Leakage
- Signals with any linked tender: 2516. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 37 (2.0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-01-13: before 25% (1328 of 5233), after 23% (518 of 2242). Holds.

## Organisations
- 1048 organisations in the signals, 977 found as buyers in the corpus (966 exact name, 0 by name inside name, 11 by key words, 0 by national id); 71 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-02-20: 海宁市120急救站, 自动心肺复苏仪采购项目 | A02322500急救和生命支持设备 (OCALOUC4OYABRITU0KRMFG==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=OCALOuc4oyabRITu0kRmFg%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention whose cleaned project name has 4 characters or more, expect within 180 days a tender notice of the same buyer whose project name repeats it (a run of at least 80% of the cleaned name, 6 characters or more), not counting tenders that are only the agency, supervision, design, survey, cost-audit, consulting, testing or assessment contract of the project unless the intention itself was for that service. Window closes 2025-08-19.  
  **Happened** 2025-04-29, 68 days later: 海宁市120急救站, 关于海宁市120自动心肺复苏仪采购项目的公开招标公告[海宁永圣工程管理咨询有限公司]. [zj:lA8IWME2ByWosqU5jNls9Q==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=lA8IWME2ByWosqU5jNls9Q%3D%3D)
- **Saw** 2025-03-31: 浙江大学医学院附属邵逸夫医院, 全自动细胞形态学分析仪 | A02321900临床检验设备 (O/QNBIOBF45SWZGMBQYHSQ==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=o%2FqnBIoBf45SwZgmBqYHsQ%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention whose cleaned project name has 4 characters or more, expect within 180 days a tender notice of the same buyer whose project name repeats it (a run of at least 80% of the cleaned name, 6 characters or more), not counting tenders that are only the agency, supervision, design, survey, cost-audit, consulting, testing or assessment contract of the project unless the intention itself was for that service. Window closes 2025-09-27.  
  **Happened** 2025-04-30, 30 days later: 浙江大学医学院附属邵逸夫医院, 浙江大学医学院附属邵逸夫医院全自动细胞形态学分析仪公开招标公告. [zj:5/Q+WSVUO99ej86tMCp2zw==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=5%2FQ%2BWSVUO99ej86tMCp2zw%3D%3D)
- **Saw** 2025-04-02: 嘉善县人民政府罗星街道办事处, 公共场所配置自动体外除颤仪 | A02322500急救和生命支持设备 (OOI6AKHQIYTTPK6/07/NKA==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=oOI6AKhQIyTTPk6%2F07%2FNkA%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention whose cleaned project name has 4 characters or more, expect within 180 days a tender notice of the same buyer whose project name repeats it (a run of at least 80% of the cleaned name, 6 characters or more), not counting tenders that are only the agency, supervision, design, survey, cost-audit, consulting, testing or assessment contract of the project unless the intention itself was for that service. Window closes 2025-09-29.  
  **Happened** 2025-05-13, 41 days later: 嘉善县人民政府罗星街道办事处, 关于公共场所配置自动体外除颤仪项目的公开招标公告[嘉兴市宏泽招标咨询有限公司]. [zj:HNsAxZsaOXkEFSGvjWDIDA==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=HNsAxZsaOXkEFSGvjWDIDA%3D%3D)
- **Saw** 2025-06-03: 宁波市海曙区洞桥镇卫生院, 干眼检测仪 | A02320400医用光学仪器 (GXPFPTHEYYNPIDZL+ZESQG==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=GxPFPtHeYYnpidZl%2BZEsqg%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention whose cleaned project name has 4 characters or more, expect within 180 days a tender notice of the same buyer whose project name repeats it (a run of at least 80% of the cleaned name, 6 characters or more), not counting tenders that are only the agency, supervision, design, survey, cost-audit, consulting, testing or assessment contract of the project unless the intention itself was for that service. Window closes 2025-11-30.  
  **Happened** 2025-10-31, 150 days later: 宁波市海曙区洞桥镇卫生院, 关于宁波市海曙区洞桥镇卫生院干眼检测仪采购项目的公开招标公告[宁波中基国际招标有限公司]. [zj:3aAm3i2RcFM65GeyhT5PIw==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=3aAm3i2RcFM65GeyhT5PIw%3D%3D)
- **Saw** 2026-02-23: 衢州市人民医院, 麻醉工作站采购 | A02329900其他医疗设备 (A0JKB98VV5TITAUTIAHRAA==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=a0Jkb98vV5tITAutiAHraA%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention whose cleaned project name has 4 characters or more, expect within 180 days a tender notice of the same buyer whose project name repeats it (a run of at least 80% of the cleaned name, 6 characters or more), not counting tenders that are only the agency, supervision, design, survey, cost-audit, consulting, testing or assessment contract of the project unless the intention itself was for that service. Window closes 2026-08-22.  
  **Happened** 2026-06-15, 112 days later: 衢州市人民医院, 关于衢州市人民医院麻醉工作站采购项目的公开招标公告[浙江衢州公信工程管理有限公司]. [zj:3WjjUGViUNQNUyalkjTtLg==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=3WjjUGViUNQNUyalkjTtLg%3D%3D)

Signals with no tender (false alarms): 2025-01-02 台州市中医院 (KXIGR8JNILGJACBSABO/LW==); 2025-04-18 温州市中医院 (BVDUBYK//88DATWOJLLLWQ==); 2025-12-12 庆元县中医院 (PNJ4GPNU/WKSJ+P+ZIKTQA==).
Tenders with no signal (misses): [zj:YXzvM2970p5VgKbtXMKquA==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=YXzvM2970p5VgKbtXMKquA%3D%3D) 2026-11-28; [zj:WUov5P8b3g/sg9534Y4buQ==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=WUov5P8b3g%2Fsg9534Y4buQ%3D%3D) 2026-11-28; [zj:XXOhy+w6V/QX+1tFoSqqBg==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=XXOhy%2Bw6V%2FQX%2B1tFoSqqBg%3D%3D) 2026-11-28.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-01 to 2026-11-28; plus lab/corpus_extra/w4pw-cn-zj-tenders-strict.jsonl (105849 tenders). Thresholds: lab/bench.py, top of file.
