# PROVEN: China (Zhejiang): procurement intentions, all sectors, join on project name or catalogue item

**Idea.** A Chinese public buyer must publish its procurement intention (project name, budget, expected month) at least 30 days before buying; the tender notice of the same buyer reuses the project name.
**Rule.** If a Zhejiang buyer publishes a procurement intention, expect a tender notice of the same buyer that repeats the intention's project name or carries the same 采购品目 (catalogue item) within 180 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Zhejiang government procurement portal (政采云), 采购意向公开

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 22667 in the file, 21947 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 75%: 16464 of 21947 (95% interval 74% to 76%) |
| Baseline 1: same organisations, random days away from the signal's own window | 35% (organisation level; after the signal: 75%; n=18036) |
| Baseline 2: matched organisations without the signal | 4.7% (151 control organisations) |
| Same organisations, same length of time just before the signal | 29% |
| Lift over random days | 2.16 (95% interval 2.11 to 2.20) |
| Lift over matched organisations | 15.98 (95% interval 15.05 to 16.97) |
| Lead time (signal to tender) | median 49.0 days; middle half 32.0 to 77.0; 79% at least 30 days ahead (n=16464) |
| Real tenders in scope | 83582; caught 24832 (30%); missed 58750 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 21947 | 62% (13613) | 20% (16893 of 83582) | 2.63 |
| balanced | 180 | 21947 | 75% (16464) | 30% (24832 of 83582) | 2.16 |
| wide | 365 | 13835 | 79% (10961) | 36% (30473 of 83582) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 21947 scoreable signals (need 30)
- PASS **hit rate**: 75%, 95% interval 74% to 76% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.16 (95% interval 2.11 to 2.20) over a baseline of 35%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 15.98 (95% interval 15.05 to 16.97) over a baseline of 4.7%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 49.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-03-05: before 74% (11422 of 15403), after 77% (5042 of 6544)

## Leakage
- Signals with any linked tender: 17596. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 908 (5.5%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-03-05: before 74% (11422 of 15403), after 77% (5042 of 6544). Holds.

## Organisations
- 6058 organisations in the signals, 5716 found as buyers in the corpus (5696 exact name, 0 by name inside name, 20 by key words, 0 by national id); 342 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-03-13: 常山县芳村镇人民政府, 常山县芳村镇环境卫生保洁服务采购项目 | C99000000其他服务 (LBZRRZLA+VYQADPIUCFN2W==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=LbzrRzLA%2BVYqADpIucfn2w%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention, expect a tender notice of the same buyer that repeats the intention's project name or carries the same 采购品目 (catalogue item) within 180 days. Window closes 2025-09-09.  
  **Happened** 2025-05-29, 77 days later: 常山县芳村镇人民政府, 关于常山县芳村镇环境卫生保洁服务采购项目的公开招标公告[浙江九越建设管理有限公司]. [zj:CxH6dIfB1pzZTphUTpKkjg==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=CxH6dIfB1pzZTphUTpKkjg%3D%3D)
- **Saw** 2025-09-04: 宁海县公路与运输管理中心, 宁海县普通国道综合治超提质升级项目 | A02019900其他信息化设备 (W5+RBS5IWPMMHTHL3OGJXG==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=w5%2BrBs5IWPmMHTHL3ogJxg%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention, expect a tender notice of the same buyer that repeats the intention's project name or carries the same 采购品目 (catalogue item) within 180 days. Window closes 2026-03-03.  
  **Happened** 2025-12-25, 112 days later: 宁海县公路与运输管理中心, 关于宁海县普通国道综合治超提质升级项目的公开招标公告[宁波中欣工程造价咨询有限公司]. [zj:9dZQH9ynPwS8gWXT34qTxw==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=9dZQH9ynPwS8gWXT34qTxw%3D%3D)
- **Saw** 2025-09-10: 杭州市余杭区瓶窑镇人民政府, 2026年度瓶窑镇环卫保洁及生活垃圾清运等项目（标项六） | C99000000其他服务 (TFQEQZAFXAWUNQOE3WLNGG==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=tFQEqzAFxAWuNqOe3wLngg%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention, expect a tender notice of the same buyer that repeats the intention's project name or carries the same 采购品目 (catalogue item) within 180 days. Window closes 2026-03-09.  
  **Happened** 2025-09-23, 13 days later: 杭州市余杭区瓶窑镇人民政府, 关于瓶窑镇未来乡村示范带建设项目（南山村、窑北村）文物影响评估报告服务的公开招标公告[杭州诚华工程项目管理有限公司]. [zj:uY565a8RTIupOsURBs5n7w==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=uY565a8RTIupOsURBs5n7w%3D%3D)
- **Saw** 2025-09-12: 杭州电子科技大学, 基于无人值守的大跨距高净空的柔性大型光伏电站智能在线监控技术研究项目设备采购 | A02019900其他信息化设备,A02089900其他通信设备,A02039900其他车辆,A02010700信息化设备零部件,A02112300计算机用测量仪器,A02112700综合测量仪,C99000000其他服务 (USQKKEOGJTNZ65QUIBGDVQ==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=UsQKKeOgJTNZ65qUiBGdVQ%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention, expect a tender notice of the same buyer that repeats the intention's project name or carries the same 采购品目 (catalogue item) within 180 days. Window closes 2026-03-11.  
  **Happened** 2025-10-14, 32 days later: 杭州电子科技大学, 关于杭州电子科技大学基于无人值守的大跨距高净空的柔性大型光伏电站智能在线监控技术研究项目设备采购的公开招标公告[浙江求是招标代理有限公司]. [zj:bCCDQ8YVxcL3uvp9cW4Fuw==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=bCCDQ8YVxcL3uvp9cW4Fuw%3D%3D)
- **Saw** 2026-03-19: 景宁畲族自治县生态林业发展中心, 公益林专职管护（森林消防专业扑火）队伍采购 | C99000000其他服务 (0FIXVJPPPE04OD+ZH2JMKQ==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=0fiXVjpppE04Od%2BzH2jmKQ%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention, expect a tender notice of the same buyer that repeats the intention's project name or carries the same 采购品目 (catalogue item) within 180 days. Window closes 2026-09-15.  
  **Happened** 2026-05-07, 49 days later: 景宁畲族自治县生态林业发展中心, 关于公益林专职管护（森林消防专业扑火）队伍采购的竞争性磋商公告[浙江鼎峰工程咨询有限公司]. [zj:U9fBMLBBg7XYkhm6O8hzJg==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=U9fBMLBBg7XYkhm6O8hzJg%3D%3D)

Signals with no tender (false alarms): 2025-03-01 浙江省嵊州市浦口街道办事处 (JB9CF434URXF0WX3HVIXAW==); 2025-03-25 温州市龙湾区第一人民医院 (QY/KHUSZKMD19PGM6YHMLA==); 2026-03-03 湖州师范学院 (K96D05/MRFLUMQCVCO6/IG==).
Tenders with no signal (misses): [zj:uF5UyceMSyCTnbqZbSsjeg==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=uF5UyceMSyCTnbqZbSsjeg%3D%3D) 2026-11-28; [zj:MKgbr7eOeI2pWpsD8J+07Q==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=MKgbr7eOeI2pWpsD8J%2B07Q%3D%3D) 2026-11-28; [zj:YXzvM2970p5VgKbtXMKquA==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=YXzvM2970p5VgKbtXMKquA%3D%3D) 2026-11-28.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-01 to 2026-11-28; plus lab/corpus_extra/w4pw-cn-zj-tenders.jsonl (105849 tenders). Thresholds: lab/bench.py, top of file.
