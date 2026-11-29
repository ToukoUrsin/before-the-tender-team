# PROVEN: China (Zhejiang): procurement intentions, it, join on the project name

**Idea.** A Chinese public buyer must publish its procurement intention (project name, budget, expected month) at least 30 days before buying; the tender notice of the same buyer reuses the project name.
**Rule.** If a Zhejiang buyer publishes a procurement intention, expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Zhejiang government procurement portal (政采云), 采购意向公开

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 15843 in the file, 13535 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 53%: 7134 of 13535 (95% interval 52% to 54%) |
| Baseline 1: same organisations, random days away from the signal's own window | 7.1% (organisation level; after the signal: 53%; n=12280) |
| Baseline 2: matched organisations without the signal | 0.1% (253 control organisations) |
| Same organisations, same length of time just before the signal | 2.0% |
| Lift over random days | 7.36 (95% interval 6.89 to 7.86) |
| Lift over matched organisations | 561.77 (95% interval 324.13 to 973.66) |
| Lead time (signal to tender) | median 62.0 days; middle half 42.0 to 95.0; 91% at least 30 days ahead (n=7134) |
| Real tenders in scope | 66812; caught 8667 (13%); missed 58145 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 15412 | 40% (6121) | 9.2% (6171 of 66812) | 9.68 |
| balanced | 180 | 13535 | 53% (7134) | 13% (8667 of 66812) | 7.36 |
| wide | 365 | 8929 | 56% (5007) | 14% (9541 of 66812) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 13535 scoreable signals (need 30)
- PASS **hit rate**: 53%, 95% interval 52% to 54% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 7.36 (95% interval 6.89 to 7.86) over a baseline of 7.1%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 561.77 (95% interval 324.13 to 973.66) over a baseline of 0.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 62.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-01-09: before 52% (4943 of 9482), after 54% (2191 of 4053)

## Leakage
- Signals with any linked tender: 9035. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 128 (1.8%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-01-09: before 52% (4943 of 9482), after 54% (2191 of 4053). Holds.

## Organisations
- 3991 organisations in the signals, 3765 found as buyers in the corpus (3749 exact name, 0 by name inside name, 16 by key words, 0 by national id); 226 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-02-24: 温州理工学院, 翻译专业教学与实训系统 | A08060303应用软件 (JKGEEAFAETCFHBMA5BFSZQ==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=JKGEeaFAetcfhBMa5BfSzQ%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention, expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days. Window closes 2025-08-23.  
  **Happened** 2025-07-07, 133 days later: 温州理工学院, 关于翻译专业教学与实训系统的公开招标公告[浙江建科工程项目管理有限公司]. [zj:ZBRwD1UEpsECyaT37BmtjQ==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=ZBRwD1UEpsECyaT37BmtjQ%3D%3D)
- **Saw** 2025-03-13: 余姚市泗门镇人民政府, 余姚市泗门镇“雪亮工程”二期维护服务采购项目运维服务(2025-2028年) | C16079900其他运行维护服务 (OCU9SVINGFLDMJT2GH2QVQ==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=oCu9SVIngFlDMJt2gH2QvQ%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention, expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days. Window closes 2025-09-09.  
  **Happened** 2025-04-24, 42 days later: 余姚市泗门镇人民政府, 关于余姚市泗门镇“雪亮工程”二期维护服务采购项目运维服务(2025-2028年)的竞争性磋商公告[浙江省成套工程有限公司]. [zj:lZaTWSL4r9SQ9/KYi/OzOw==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=lZaTWSL4r9SQ9%2FKYi%2FOzOw%3D%3D)
- **Saw** 2025-03-20: 丽水市建设技术管理中心, 丽水建设综合智能运维服务项目 | C16079900其他运行维护服务 (0LOWREICEVLB9RB04YJ/KA==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=0LOWReiCEVlb9RB04yj%2FkA%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention, expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days. Window closes 2025-09-16.  
  **Happened** 2025-06-23, 95 days later: 丽水市建设技术管理中心, 关于丽水建设综合智能运维服务项目的公开招标公告[浙江建航工程咨询有限公司]. [zj:5v9OKJ61wi9S2Ib1aZP75w==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=5v9OKJ61wi9S2Ib1aZP75w%3D%3D)
- **Saw** 2025-04-25: 绍兴市口腔医院, 护理敏感指标管理和培训管理系统 | A08060399其他计算机软件 (BBHPTUKZ+ETFG7TLOY/0SQ==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=bBHpTukZ%2BeTFg7tlOy%2F0sQ%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention, expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days. Window closes 2025-10-22.  
  **Happened** 2025-05-26, 31 days later: 绍兴市口腔医院, 关于绍兴市口腔医院护理敏感指标管理和培训管理系统项目的公开招标公告[浙江泛亚工程咨询有限公司]. [zj:khsKpBSqLHFuT7xgCmnqLQ==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=khsKpBSqLHFuT7xgCmnqLQ%3D%3D)
- **Saw** 2026-02-06: 绍兴市人力资源和社会保障局（本级）, 市人力社保局商用密码应用安全性评估项目 | C16070300软件运维服务 (UU8ZG6KMLRKHOUWTLQJ4BA==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=Uu8zg6kmLrkHOuwTLqj4bA%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention, expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days. Window closes 2026-08-05.  
  **Happened** 2026-04-09, 62 days later: 绍兴市人力资源和社会保障局（本级）, 关于2026年市人力社保局商用密码应用安全性评估项目的公开招标公告[浙江筑脸全过程工程咨询有限公司]. [zj:9W+YID4PkbUMpcM71pxoig==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=9W%2BYID4PkbUMpcM71pxoig%3D%3D)

Signals with no tender (false alarms): 2025-01-02 海宁市政务服务管理办公室 (0TEDCGSNMVIJ86UD9GYWDA==); 2025-05-08 中国美术学院 (VXIC5LKD+LOWCXWJKP/O0W==); 2025-11-26 宁波市第六医院 (KI+KDPQW2JNFVVT8ZXUNPG==).
Tenders with no signal (misses): [zj:YXzvM2970p5VgKbtXMKquA==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=YXzvM2970p5VgKbtXMKquA%3D%3D) 2026-11-28; [zj:F12c5Tm9sOQLnBlwWZJYlw==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=F12c5Tm9sOQLnBlwWZJYlw%3D%3D) 2026-11-28; [zj:LDaIp680YXyrA5f8tFKL2A==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=LDaIp680YXyrA5f8tFKL2A%3D%3D) 2026-11-28.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-01 to 2026-11-28; plus lab/corpus_extra/w4pw-cn-zj-tenders.jsonl (105849 tenders). Thresholds: lab/bench.py, top of file.
