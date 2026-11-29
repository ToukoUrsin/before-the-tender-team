# PROVEN: China (Zhejiang): procurement intentions, medical, join on the project name

**Idea.** A Chinese public buyer must publish its procurement intention (project name, budget, expected month) at least 30 days before buying; the tender notice of the same buyer reuses the project name.
**Rule.** If a Zhejiang buyer publishes a procurement intention, expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Zhejiang government procurement portal (政采云), 采购意向公开

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 9311 in the file, 8182 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 27%: 2176 of 8182 (95% interval 26% to 28%) |
| Baseline 1: same organisations, random days away from the signal's own window | 5.0% (organisation level; after the signal: 27%; n=7964) |
| Baseline 2: matched organisations without the signal | 0.1% (378 control organisations) |
| Same organisations, same length of time just before the signal | 4.9% |
| Lift over random days | 5.28 (95% interval 4.77 to 5.85) |
| Lift over matched organisations | 179.88 (95% interval 102.32 to 316.23) |
| Lead time (signal to tender) | median 69.0 days; middle half 41.0 to 113.0; 90% at least 30 days ahead (n=2176) |
| Real tenders in scope | 25238; caught 3175 (13%); missed 22063 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 9130 | 17% (1564) | 7.5% (1887 of 25238) | 4.06 |
| balanced | 180 | 8182 | 27% (2176) | 13% (3175 of 25238) | 5.28 |
| wide | 365 | 5399 | 31% (1674) | 16% (3997 of 25238) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 8182 scoreable signals (need 30)
- PASS **hit rate**: 27%, 95% interval 26% to 28% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 5.28 (95% interval 4.77 to 5.85) over a baseline of 5.0%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 179.88 (95% interval 102.32 to 316.23) over a baseline of 0.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 69.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-01-15: before 27% (1554 of 5740), after 25% (622 of 2442)

## Leakage
- Signals with any linked tender: 2937. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 43 (2.0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-01-15: before 27% (1554 of 5740), after 25% (622 of 2442). Holds.

## Organisations
- 1098 organisations in the signals, 1008 found as buyers in the corpus (997 exact name, 0 by name inside name, 11 by key words, 0 by national id); 90 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-03-05: 杭州市临安区第三人民医院, 临安区第三人民医院彩超采购项目 | A02329900其他医疗设备 (9VDO98RLJN3I3EIJ9H7HFG==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=9vDO98rlJn3i3EiJ9H7hfg%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention, expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days. Window closes 2025-09-01.  
  **Happened** 2025-04-15, 41 days later: 杭州市临安区第三人民医院, 关于杭州市临安区第三人民医院保安服务外包采购项目的公开招标公告[杭州中易招标代理有限公司]. [zj:8tJE++ewVbMQYH4rcVWy7A==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=8tJE%2B%2BewVbMQYH4rcVWy7A%3D%3D)
- **Saw** 2025-03-10: 兰溪市中医院, 超声内镜 | A02320700医用内窥镜 (DA9BHUEEYG1LRBTBHKG/YW==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=Da9bhueEyG1LrbTBHkG%2FYw%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention, expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days. Window closes 2025-09-06.  
  **Happened** 2025-04-07, 28 days later: 兰溪市中医院, 关于兰溪市中医院超声内镜采购项目的公开招标公告[金华景鹏工程咨询有限公司]. [zj:Zll1Mp0GOmHYnBaFv6I2cw==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=Zll1Mp0GOmHYnBaFv6I2cw%3D%3D)
- **Saw** 2025-07-16: 义乌市中医医院（义乌市中医医院医共体）, 体外冲击波碎石机 | A02322400手术室设备及附件 (AYXZVAEUNBP/SDA+RJODSW==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=aYxzvaEunBp%2FSDa%2BRjoDsw%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention, expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days. Window closes 2026-01-12.  
  **Happened** 2025-09-23, 69 days later: 义乌市中医医院（义乌市中医医院医共体）, 关于义乌市中医医院体外冲击波碎石机采购项目的公开招标公告[浙江至诚工程咨询有限责任公司]. [zj:7cRWqezWNxi40ay9QLU1Wg==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=7cRWqezWNxi40ay9QLU1Wg%3D%3D)
- **Saw** 2026-02-10: 嘉兴市中心血站, 全自动生化分析仪 | A02321900临床检验设备 (AWCSJKF+DSF6NIBZM0U2RA==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=AWCsJkf%2BDsf6nIbZm0U2rA%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention, expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days. Window closes 2026-08-09.  
  **Happened** 2026-06-03, 113 days later: 嘉兴市中心血站, 关于嘉兴市中心血站全自动生化分析仪的公开招标公告[浙江国际招投标有限公司]. [zj:bwjwRt99e/BKaL/O7gxtWw==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=bwjwRt99e%2FBKaL%2FO7gxtWw%3D%3D)
- **Saw** 2026-03-18: 温州市中西医结合医院, 温州市中西医结合医院三维步态动作捕捉与训练系统（带测力台）采购意向 | A02320800物理治疗、康复及体育治疗仪器设备 (6JP6P7FYG3GMXQI+Y5WDGQ==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=6Jp6P7fYg3gMXQI%2By5WdgQ%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention, expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days. Window closes 2026-09-14.  
  **Happened** 2026-08-17, 152 days later: 温州市中西医结合医院, 关于温州市中西医结合医院三维步态动作捕捉与训练系统（带测力台)采购项目的公开招标公告[浙江省成套工程有限公司]. [zj:TdXkp/YMxD7cYOH+m3elDw==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=TdXkp%2FYMxD7cYOH%2Bm3elDw%3D%3D)

Signals with no tender (false alarms): 2025-01-02 台州市中医院 (KXIGR8JNILGJACBSABO/LW==); 2025-04-18 绍兴文理学院附属医院 (EZJHI1KP8RITJ8OMF3SFWG==); 2025-12-12 温岭市中医院 (LGQTKIRX41CDHDAEJNSFWQ==).
Tenders with no signal (misses): [zj:YXzvM2970p5VgKbtXMKquA==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=YXzvM2970p5VgKbtXMKquA%3D%3D) 2026-11-28; [zj:WUov5P8b3g/sg9534Y4buQ==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=WUov5P8b3g%2Fsg9534Y4buQ%3D%3D) 2026-11-28; [zj:XXOhy+w6V/QX+1tFoSqqBg==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=XXOhy%2Bw6V%2FQX%2B1tFoSqqBg%3D%3D) 2026-11-28.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-01 to 2026-11-28; plus lab/corpus_extra/w4pw-cn-zj-tenders.jsonl (105849 tenders). Thresholds: lab/bench.py, top of file.
