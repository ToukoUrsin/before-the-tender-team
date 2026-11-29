# PROVEN: China (Zhejiang): procurement intentions, energy, join on the project name

**Idea.** A Chinese public buyer must publish its procurement intention (project name, budget, expected month) at least 30 days before buying; the tender notice of the same buyer reuses the project name.
**Rule.** If a Zhejiang buyer publishes a procurement intention, expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Zhejiang government procurement portal (政采云), 采购意向公开

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 473 in the file, 393 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 56%: 220 of 393 (95% interval 51% to 61%) |
| Baseline 1: same organisations, random days away from the signal's own window | 4.6% (organisation level; after the signal: 56%; n=393) |
| Baseline 2: matched organisations without the signal | 0% (373 control organisations) |
| Same organisations, same length of time just before the signal | 2.1% |
| Lift over random days | 11.94 (95% interval 7.58 to 18.79) |
| Lift over matched organisations | 441.00 (95% interval 27.59 to 7048.21) |
| Lead time (signal to tender) | median 62.5 days; middle half 41.8 to 93.2; 89% at least 30 days ahead (n=220) |
| Real tenders in scope | 13615; caught 292 (2.1%); missed 13323 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 460 | 42% (193) | 1.5% (206 of 13615) | 10.51 |
| balanced | 180 | 393 | 56% (220) | 2.1% (292 of 13615) | 11.94 |
| wide | 365 | 255 | 59% (151) | 2.4% (329 of 13615) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 393 scoreable signals (need 30)
- PASS **hit rate**: 56%, 95% interval 51% to 61% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 11.94 (95% interval 7.58 to 18.79) over a baseline of 4.6%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 441.00 (95% interval 27.59 to 7048.21) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 62.5 days (need 30)
- PASS **holds after the cut date**: cut 2026-01-09: before 57% (156 of 275), after 54% (64 of 118)

## Leakage
- Signals with any linked tender: 273. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (0.5%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-01-09: before 57% (156 of 275), after 54% (64 of 118). Holds.

## Organisations
- 296 organisations in the signals, 286 found as buyers in the corpus (285 exact name, 0 by name inside name, 1 by key words, 0 by national id); 10 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-03-12: 杭州市市容景观发展中心, 路灯、景观灯开关箱更新工程（2025年） | A02069900其他电气设备 (BA9ABE7HGCRWBC4WWRBEHW==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=bA9AbE7HgCrWBc4WwrBehw%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention, expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days. Window closes 2025-09-08.  
  **Happened** 2025-06-13, 93 days later: 杭州市市容景观发展中心, 关于路灯、景观灯开关箱更新工程（2025年）的公开招标公告[浙江豪圣建设项目管理有限公司]. [zj:eG+yHdwCwjxa07K68fvXYg==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=eG%2ByHdwCwjxa07K68fvXYg%3D%3D)
- **Saw** 2025-06-24: 象山港高级技工学校, 象山港高级技工学校开放式基础操作鉴定装置 | A02069900其他电气设备 (BTRDOWCEIQMVVGUVO5CZ+A==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=BtrDoWCeiqMVVGUVo5cZ%2BA%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention, expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days. Window closes 2025-12-21.  
  **Happened** 2025-07-21, 27 days later: 象山港高级技工学校, 关于象山港高级技工学校开放式基础操作鉴定装置采购项目的公开招标公告[浙江凯翔工程咨询管理有限公司]. [zj:OKud7htYAgDgubhDQWgABg==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=OKud7htYAgDgubhDQWgABg%3D%3D)
- **Saw** 2025-07-04: 松阳县职业中等专业学校, 松阳县职业中等专业学校自动控制工学一体化实训室 | A02062099其他电气机械设备 (+VY2AEPSS9FWUVEJHT7ZPQ==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=%2BvY2aePsS9fwuVeJHt7zPQ%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention, expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days. Window closes 2025-12-31.  
  **Happened** 2025-11-13, 132 days later: 松阳县职业中等专业学校, 关于松阳县职业中等专业学校自动控制工学一体化实训室项目的公开招标公告[松阳县公共资源交易中心]. [zj:umuRqL9hm473IQ11d1pkMw==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=umuRqL9hm473IQ11d1pkMw%3D%3D)
- **Saw** 2025-07-15: 海宁市周王庙镇人民政府, 海宁市周王庙镇钱塘江幼儿园厨房设备采购 | A02069900其他电气设备 (59MIX5RCNO0CZGWCBMOSVW==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=59Mix5rcNo0czGWCBMoSVw%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention, expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days. Window closes 2026-01-11.  
  **Happened** 2025-08-25, 41 days later: 海宁市周王庙镇人民政府, 关于海宁市周王庙镇钱塘江幼儿园厨房设备的公开招标公告[浙江正大工程管理咨询有限公司]. [zj:MrZhJ2X06wtoGYmYyyrN1Q==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=MrZhJ2X06wtoGYmYyyrN1Q%3D%3D)
- **Saw** 2026-04-24: 瑞安市人民医院, 瑞安市人民医院两院区五金电料采购 | A02069900其他电气设备 (D1P4YMNM0WB8B6YJTIZQ4W==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=d1p4yMNM0wB8b6YjTizq4w%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention, expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days. Window closes 2026-10-21.  
  **Happened** 2026-06-25, 62 days later: 瑞安市人民医院, 关于2026年-2028两年度瑞安市人民医院两院区五金电料采购的公开招标公告[浙江嘉晟工程项目管理有限公司]. [zj:7CKfcZHLveDdGLbkiA9Y1A==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=7CKfcZHLveDdGLbkiA9Y1A%3D%3D)

Signals with no tender (false alarms): 2025-01-03 杭州市社会福利中心 (WV86XAYFZLNVAYWPC+YSYQ==); 2025-06-11 杭州市萧山区市政绿化养护保障中心 (FARHL4AME7WP3LBDACQ7IQ==); 2025-12-17 宁波市数据服务中心 (0YN28EXQCMZIVFAFWY0/JW==).
Tenders with no signal (misses): [zj:F12c5Tm9sOQLnBlwWZJYlw==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=F12c5Tm9sOQLnBlwWZJYlw%3D%3D) 2026-11-28; [zj:r6Zed74GE0ly5s4I6zWfyA==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=r6Zed74GE0ly5s4I6zWfyA%3D%3D) 2026-11-27; [zj:NmHFg/rDRaFVTWabUG/VqQ==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=NmHFg%2FrDRaFVTWabUG%2FVqQ%3D%3D) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-01 to 2026-11-28; plus lab/corpus_extra/w4pw-cn-zj-tenders.jsonl (105849 tenders). Thresholds: lab/bench.py, top of file.
