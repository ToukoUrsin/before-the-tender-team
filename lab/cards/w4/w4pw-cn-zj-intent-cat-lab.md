# PROVEN: China (Zhejiang): procurement intentions, lab, join on project name or catalogue item

**Idea.** A Chinese public buyer must publish its procurement intention (project name, budget, expected month) at least 30 days before buying; the tender notice of the same buyer reuses the project name.
**Rule.** If a Zhejiang buyer publishes a procurement intention, expect a tender notice of the same buyer that repeats the intention's project name or carries the same 采购品目 (catalogue item) within 180 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Zhejiang government procurement portal (政采云), 采购意向公开

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 2048 in the file, 1795 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 75%: 1346 of 1795 (95% interval 73% to 77%) |
| Baseline 1: same organisations, random days away from the signal's own window | 29% (organisation level; after the signal: 75%; n=1794) |
| Baseline 2: matched organisations without the signal | 0.3% (387 control organisations) |
| Same organisations, same length of time just before the signal | 26% |
| Lift over random days | 2.55 (95% interval 2.37 to 2.76) |
| Lift over matched organisations | 207.15 (95% interval 96.12 to 446.44) |
| Lead time (signal to tender) | median 61.0 days; middle half 36.0 to 99.0; 83% at least 30 days ahead (n=1346) |
| Real tenders in scope | 16368; caught 1827 (11%); missed 14541 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 2035 | 55% (1126) | 7.6% (1238 of 16368) | 2.69 |
| balanced | 180 | 1795 | 75% (1346) | 11% (1827 of 16368) | 2.55 |
| wide | 365 | 1163 | 80% (930) | 12% (2021 of 16368) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1795 scoreable signals (need 30)
- PASS **hit rate**: 75%, 95% interval 73% to 77% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.55 (95% interval 2.37 to 2.76) over a baseline of 29%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 207.15 (95% interval 96.12 to 446.44) over a baseline of 0.3%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 61.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-01-29: before 73% (912 of 1256), after 81% (434 of 539)

## Leakage
- Signals with any linked tender: 1669. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 69 (5.1%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-01-29: before 73% (912 of 1256), after 81% (434 of 539). Holds.

## Organisations
- 521 organisations in the signals, 509 found as buyers in the corpus (504 exact name, 1 by name inside name, 4 by key words, 0 by national id); 12 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-02-20: 浙江省食品药品检验研究院, 安捷伦气相色谱仪、高效液相色谱仪等设备耗材 | A02100420分析仪器辅助装置 (HLFYGDQPBFHD5X1IEVW53Q==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=HLFYGDQpbfHD5X1IEVW53Q%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention, expect a tender notice of the same buyer that repeats the intention's project name or carries the same 采购品目 (catalogue item) within 180 days. Window closes 2025-08-19.  
  **Happened** 2025-05-30, 99 days later: 浙江省食品药品检验研究院, 2025年气相色谱仪、高效液相色谱仪等仪器设备配套耗材及实验耗材（适用于岛津品牌仪器设备）采购项目公开招标公告. [zj:QcbjXOI4Nz/22tlzi6S2+Q==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=QcbjXOI4Nz%2F22tlzi6S2%2BQ%3D%3D)
- **Saw** 2025-04-02: 舟山市疾病预防控制中心（舟山市卫生监督所）, 舟山市疾病预防控制中心（舟山市卫生监督所）氮气集中供气系统、单四级杆气质联用仪采购项目 | A02100420分析仪器辅助装置,A02100407质谱仪 (F+NC2DN5URRZVBIIWZOKJQ==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=F%2BnC2Dn5UrrZvbiiWzOKJQ%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention, expect a tender notice of the same buyer that repeats the intention's project name or carries the same 采购品目 (catalogue item) within 180 days. Window closes 2025-09-29.  
  **Happened** 2025-05-08, 36 days later: 舟山市疾病预防控制中心（舟山市卫生监督所）, 关于舟山市疾病预防控制中心（舟山市卫生监督所）氮气集中供气系统、单四级杆气质联用仪采购项目的公开招标公告[浙江宇康工程管理咨询有限公司]. [zj:SuuH6m/14wuutmowlgfGkw==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=SuuH6m%2F14wuutmowlgfGkw%3D%3D)
- **Saw** 2025-07-02: 浙江建设技师学院(本级）, 智能水表改造及水平衡报告 | A02101800水文仪器设备 (O+N1+ZMBHDMCSRKMOMUQ7G==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=O%2BN1%2BzmBhDMcsrKMOMuQ7g%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention, expect a tender notice of the same buyer that repeats the intention's project name or carries the same 采购品目 (catalogue item) within 180 days. Window closes 2025-12-29.  
  **Happened** 2025-07-16, 14 days later: 浙江建设技师学院(本级）, 关于浙江建设技师学院水平衡监测管理建设采购项目的竞争性磋商公告[杭州好邦建筑工程咨询有限公司]. [zj:O8rDIp/FSLWA6CGJAR8TKg==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=O8rDIp%2FFSLWA6CGJAR8TKg%3D%3D)
- **Saw** 2025-07-25: 岱山县农业农村局, 岱山县农业农村局兽医实验室仪器设备采购与安装项目 | A02101000农林牧渔仪器 (LN5YFQWYECS/AFJ0AY2J2A==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=lN5YfqWyEcs%2FAfj0ay2j2A%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention, expect a tender notice of the same buyer that repeats the intention's project name or carries the same 采购品目 (catalogue item) within 180 days. Window closes 2026-01-21.  
  **Happened** 2025-09-24, 61 days later: 岱山县农业农村局, 关于岱山县农业农村局兽医实验室仪器设备采购与安装项目的公开招标公告[舟山建银工程造价审查中心有限公司]. [zj:5cI9B4B/K7uPqk0KjZdPGg==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=5cI9B4B%2FK7uPqk0KjZdPGg%3D%3D)
- **Saw** 2026-04-30: 浙江省质量科学研究院, 质量比较仪 | A02120301质量计量标准器具 (ECZ5+Q8ANYPZDRPVMAEM9Q==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=Ecz5%2BQ8ANYPZDRPvmaEm9Q%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention, expect a tender notice of the same buyer that repeats the intention's project name or carries the same 采购品目 (catalogue item) within 180 days. Window closes 2026-10-27.  
  **Happened** 2026-09-15, 138 days later: 浙江省质量科学研究院, 浙江省质量科学研究院30t电子吊秤智慧检测装置公开招标公告. [zj:goJEGx7HMiU0hk4kes5stA==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=goJEGx7HMiU0hk4kes5stA%3D%3D)

Signals with no tender (false alarms): 2025-01-02 缙云县七里小学 (+CSNVOE1VLF8VEHPUK//4A==); 2025-04-21 浙江理工大学 (CKAVBCRT2EAGDPULLQ8RWQ==); 2025-11-05 杭州市第一人民医院 (YC11ZNAM0CAQF/IF96WDQA==).
Tenders with no signal (misses): [zj:F12c5Tm9sOQLnBlwWZJYlw==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=F12c5Tm9sOQLnBlwWZJYlw%3D%3D) 2026-11-28; [zj:r6Zed74GE0ly5s4I6zWfyA==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=r6Zed74GE0ly5s4I6zWfyA%3D%3D) 2026-11-27; [zj:BxoP6TKEOv12MwAmEwLHyA==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=BxoP6TKEOv12MwAmEwLHyA%3D%3D) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-01 to 2026-11-28; plus lab/corpus_extra/w4pw-cn-zj-tenders.jsonl (105849 tenders). Thresholds: lab/bench.py, top of file.
