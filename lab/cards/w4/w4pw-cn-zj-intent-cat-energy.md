# PROVEN: China (Zhejiang): procurement intentions, energy, join on project name or catalogue item

**Idea.** A Chinese public buyer must publish its procurement intention (project name, budget, expected month) at least 30 days before buying; the tender notice of the same buyer reuses the project name.
**Rule.** If a Zhejiang buyer publishes a procurement intention, expect a tender notice of the same buyer that repeats the intention's project name or carries the same 采购品目 (catalogue item) within 180 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Zhejiang government procurement portal (政采云), 采购意向公开

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 473 in the file, 393 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 65%: 254 of 393 (95% interval 60% to 69%) |
| Baseline 1: same organisations, random days away from the signal's own window | 11% (organisation level; after the signal: 65%; n=393) |
| Baseline 2: matched organisations without the signal | 0.3% (373 control organisations) |
| Same organisations, same length of time just before the signal | 8.2% |
| Lift over random days | 5.71 (95% interval 4.29 to 7.61) |
| Lift over matched organisations | 149.71 (95% interval 33.34 to 672.13) |
| Lead time (signal to tender) | median 62.0 days; middle half 38.5 to 92.0; 87% at least 30 days ahead (n=254) |
| Real tenders in scope | 13615; caught 333 (2.5%); missed 13282 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 460 | 49% (225) | 1.7% (234 of 13615) | 6.58 |
| balanced | 180 | 393 | 65% (254) | 2.5% (333 of 13615) | 5.71 |
| wide | 365 | 255 | 69% (177) | 2.8% (380 of 13615) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 393 scoreable signals (need 30)
- PASS **hit rate**: 65%, 95% interval 60% to 69% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 5.71 (95% interval 4.29 to 7.61) over a baseline of 11%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 149.71 (95% interval 33.34 to 672.13) over a baseline of 0.3%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 62.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-01-09: before 66% (181 of 275), after 62% (73 of 118)

## Leakage
- Signals with any linked tender: 322. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 4 (1.6%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-01-09: before 66% (181 of 275), after 62% (73 of 118). Holds.

## Organisations
- 296 organisations in the signals, 286 found as buyers in the corpus (285 exact name, 0 by name inside name, 1 by key words, 0 by national id); 10 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-06-16: 柯桥区稽东镇人民政府, 稽东镇2025年度农村饮用水改造提升工程设备采购项目 | A02069900其他电气设备 (WL/WRXUOUH2E0/+AP9MNLA==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=wL%2FWRXuouH2e0%2F%2BAp9MNLA%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention, expect a tender notice of the same buyer that repeats the intention's project name or carries the same 采购品目 (catalogue item) within 180 days. Window closes 2025-12-13.  
  **Happened** 2025-07-09, 23 days later: 柯桥区稽东镇人民政府, 关于稽东镇2025年度农村饮用水改造提升工程设备采购项目的公开招标公告[绍兴诚业工程项目管理有限公司]. [zj:S38aA20H8Yi352koE5/B7Q==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=S38aA20H8Yi352koE5%2FB7Q%3D%3D)
- **Saw** 2025-06-27: 浙江树人学院, 测量实验室无人机测绘 | A02069900其他电气设备 (DDJBXOZS/SQMIIJWIZ+ZNG==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=ddjBXOzs%2FsQmiijwIz%2Bzng%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention, expect a tender notice of the same buyer that repeats the intention's project name or carries the same 采购品目 (catalogue item) within 180 days. Window closes 2025-12-24.  
  **Happened** 2025-08-28, 62 days later: 浙江树人学院, 关于浙江树人学院测量实验室无人机测绘项目的竞争性磋商公告[浙江求是招标代理有限公司]. [zj:jQ/EFQTKbuVq55akBpUaQw==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=jQ%2FEFQTKbuVq55akBpUaQw%3D%3D)
- **Saw** 2025-09-04: 浙江警官职业学院, 浙江警官职业学院超声实弹射击靶场采购意向 | A02069900其他电气设备 (YPSIUMCHCNJQWEMUW5GJCA==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=YpSiumCHcnjqWeMuw5GJcA%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention, expect a tender notice of the same buyer that repeats the intention's project name or carries the same 采购品目 (catalogue item) within 180 days. Window closes 2026-03-03.  
  **Happened** 2025-12-05, 92 days later: 浙江警官职业学院, 浙江警官职业学院超声实弹射击靶场更新项目公开招标公告. [zj:GXM16W9yx04e/gTCfueQ9g==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=GXM16W9yx04e%2FgTCfueQ9g%3D%3D)
- **Saw** 2025-09-26: 浙江国际海运职业技术学院, 浙江国际海运职业技术学院新质电匠实训室建设设备采购项目 | A02069900其他电气设备 (WK0DTFZ/AOAVSAKWCRWHRG==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=WK0DtfZ%2FAoAvSakwcrWhRg%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention, expect a tender notice of the same buyer that repeats the intention's project name or carries the same 采购品目 (catalogue item) within 180 days. Window closes 2026-03-25.  
  **Happened** 2025-11-03, 38 days later: 浙江国际海运职业技术学院, 关于浙江国际海运职业技术学院新质电匠实训室建设设备采购项目的公开招标公告[ ]. [zj:WgM2CTQH7PGuB4VtR9E1rQ==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=WgM2CTQH7PGuB4VtR9E1rQ%3D%3D)
- **Saw** 2025-10-17: 临海市机关事务中心, 临海市行政中心配电房改造-安装工程 | A02069900其他电气设备 (37G/MDXTVR1FBY85V5KTDW==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=37G%2FmDxTvR1FBY85v5KtDw%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention, expect a tender notice of the same buyer that repeats the intention's project name or carries the same 采购品目 (catalogue item) within 180 days. Window closes 2026-04-15.  
  **Happened** 2026-02-25, 131 days later: 临海市机关事务中心, 关于临海市行政中心配电房改造工程的公开招标公告[欧邦工程管理集团有限公司]. [zj:oabjzk8CdEa1edie6dSPhw==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=oabjzk8CdEa1edie6dSPhw%3D%3D)

Signals with no tender (false alarms): 2025-01-03 杭州市社会福利中心 (WV86XAYFZLNVAYWPC+YSYQ==); 2025-06-11 金华市金东区教育体育局 (BQHJMNQ0OCDJXKI5R48H5A==); 2025-12-31 宁波大学 (W7XIQ7VTVKGMYY1Q52DBJA==).
Tenders with no signal (misses): [zj:F12c5Tm9sOQLnBlwWZJYlw==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=F12c5Tm9sOQLnBlwWZJYlw%3D%3D) 2026-11-28; [zj:r6Zed74GE0ly5s4I6zWfyA==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=r6Zed74GE0ly5s4I6zWfyA%3D%3D) 2026-11-27; [zj:NmHFg/rDRaFVTWabUG/VqQ==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=NmHFg%2FrDRaFVTWabUG%2FVqQ%3D%3D) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-01 to 2026-11-28; plus lab/corpus_extra/w4pw-cn-zj-tenders.jsonl (105849 tenders). Thresholds: lab/bench.py, top of file.
