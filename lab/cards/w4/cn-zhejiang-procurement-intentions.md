# PARTIAL: China (Zhejiang): published procurement intentions for medical imaging and lab devices

**Idea.** A Chinese public buyer must publish its intention to buy, with budget and expected month, before the tender; the tender notice from the same buyer for the same device follows.
**Rule.** If a Zhejiang buyer publishes an intention to buy a device, expect a tender notice from the same buyer naming the same device keyword within 180 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Zhejiang government procurement portal, procurement intention notices

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.42 (95% interval 1.36 to 1.47) over a baseline of 51%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 3845 in the file, 3363 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 72%: 2435 of 3363 (95% interval 71% to 74%) |
| Baseline 1: same organisations, random days away from the signal's own window | 51% (organisation level; after the signal: 72%; n=3363) |
| Baseline 2: matched organisations without the signal | 29% (134 control organisations) |
| Same organisations, same length of time just before the signal | 52% |
| Lift over random days | 1.42 (95% interval 1.36 to 1.47) |
| Lift over matched organisations | 2.47 (95% interval 2.33 to 2.61) |
| Lead time (signal to tender) | median 47.0 days; middle half 23.0 to 90.0; 69% at least 30 days ahead (n=2435) |
| Real tenders in scope | 6798; caught 2825 (42%); missed 3973 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 3610 | 55% (1998) | 31% (2095 of 6798) | 1.47 |
| balanced | 180 | 3363 | 72% (2435) | 42% (2825 of 6798) | 1.42 |
| wide | 365 | 2616 | 84% (2191) | 47% (3170 of 6798) | 1.29 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 3363 scoreable signals (need 30)
- PASS **hit rate**: 72%, 95% interval 71% to 74% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.42 (95% interval 1.36 to 1.47) over a baseline of 51%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 2.47 (95% interval 2.33 to 2.61) over a baseline of 29%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 47.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-08-14: before 73% (1723 of 2355), after 71% (712 of 1008)

## Leakage
- Signals with any linked tender: 3118. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 189 (7.8%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-08-14: before 73% (1723 of 2355), after 71% (712 of 1008). Holds.

## Organisations
- 418 organisations in the signals, 386 found as buyers in the corpus (380 exact name, 2 by name inside name, 4 by key words, 0 by national id); 32 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-01-31: 瑞安市人民医院, 2024年度医疗设备采购 | A02320000医疗设备. [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=gKD8vq9ui9dncfWY%2FDoBcw%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes an intention to buy a device, expect a tender notice from the same buyer naming the same device keyword within 180 days. Window closes 2024-07-29.  
  **Happened** 2024-04-30, 90 days later: 瑞安市人民医院, 关于瑞安市人民医院西门子CT维保的公开招标公告[浙江国际招投标有限公司]. [ZJ-PTbb4qUa1Xz+dpV8wFqSKA==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=PTbb4qUa1Xz%2BdpV8wFqSKA%3D%3D)
- **Saw** 2024-07-31: 浙江省食品药品检验研究院, 实验室净化系统安全保障维护项目 | C19990000其他专业技术服务. [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=%2Bs9JcFB%2FfL%2FXXQK0BxUusw%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes an intention to buy a device, expect a tender notice from the same buyer naming the same device keyword within 180 days. Window closes 2025-01-27.  
  **Happened** 2024-08-23, 23 days later: 浙江省食品药品检验研究院, 关于浙江省食品药品检验研究院压差法气体透过率测试仪采购项目的公开招标公告[浙江国际招投标有限公司]. [ZJ-KqQqqJBcqH7Ilyy+82u1AQ==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=KqQqqJBcqH7Ilyy%2B82u1AQ%3D%3D)
- **Saw** 2025-02-11: 浙江省医疗器械检验研究院, 氙灯老化测试仪采购项目 | A02100603试验箱及气候环境试验设备. [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=Vm7nSCdnvrtyxL0KrzcLww%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes an intention to buy a device, expect a tender notice from the same buyer naming the same device keyword within 180 days. Window closes 2025-08-10.  
  **Happened** 2025-02-19, 8 days later: 浙江省医疗器械检验研究院, 浙江省医疗器械检验研究院光学轮廓仪采购项目公开招标公告. [ZJ-x2DV025YoxPp1X8edRwAcQ==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=x2DV025YoxPp1X8edRwAcQ%3D%3D)
- **Saw** 2025-12-08: 绍兴市人民医院, 医疗设备管理系统升级项目 | C16010301通用应用软件开发服务. [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=ilsHPYlr0yGsIZtHNzBH6g%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes an intention to buy a device, expect a tender notice from the same buyer naming the same device keyword within 180 days. Window closes 2026-06-06.  
  **Happened** 2026-04-21, 134 days later: 绍兴市人民医院, 关于绍兴市人民医院手术机器人维保服务项目的公开招标公告[耀华建设管理有限公司]. [ZJ-iGFzApfEjw/On1ByZCRS5A==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=iGFzApfEjw%2FOn1ByZCRS5A%3D%3D)
- **Saw** 2026-04-09: 金华职业技术大学, 手性液相色谱仪购置 | A02100408色谱仪. [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=vCR%2BdF9fKWmvTBQgHNu0jQ%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes an intention to buy a device, expect a tender notice from the same buyer naming the same device keyword within 180 days. Window closes 2026-10-06.  
  **Happened** 2026-05-26, 47 days later: 金华职业技术大学, 关于金华职业技术大学手性液相色谱仪购置项目的公开招标公告[金华市恒信招标代理有限公司]. [ZJ-7oVAtUO7opGg+Jw1OFrU/A==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=7oVAtUO7opGg%2BJw1OFrU%2FA%3D%3D)

Signals with no tender (false alarms): 2023-01-03 浙江省肿瘤医院; 2024-08-18 东阳市红会医院; 2025-07-31 浙江省农业科学院（本级）.
Tenders with no signal (misses): [ZJ-fwYzgHnqhQt7KsYuvbc7Jw==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=fwYzgHnqhQt7KsYuvbc7Jw%3D%3D) 2026-11-27; [ZJ-V/+90k1npcKN/XPpZmy42Q==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=V%2F%2B90k1npcKN%2FXPpZmy42Q%3D%3D) 2026-11-27; [ZJ-PmCevKUQdTqu4IfmKx36kw==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=PmCevKUQdTqu4IfmKx36kw%3D%3D) 2026-11-27.

## Earlier claim
- {"where": "signals/proof/east-asia-prespec.md", "n_signals": null, "hit_rate": 0.28, "median_lead_days": 60, "baseline": null, "verdict": "PARTIAL", "text": "name-matched follow rate 28%, median 60 days; dated signal with an expected month"}

Corpus: 4,720,359 notices (2,120,847 calls), 2023-01-03 to 2026-11-27; plus lab/corpus_extra/w4-near-miss-cn-zhejiang-tender-notices.jsonl (12667 tenders). Thresholds: lab/bench.py, top of file.
