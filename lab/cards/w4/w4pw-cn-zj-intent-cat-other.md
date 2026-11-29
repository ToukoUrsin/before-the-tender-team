# PROVEN: China (Zhejiang): procurement intentions, other, join on project name or catalogue item

**Idea.** A Chinese public buyer must publish its procurement intention (project name, budget, expected month) at least 30 days before buying; the tender notice of the same buyer reuses the project name.
**Rule.** If a Zhejiang buyer publishes a procurement intention, expect a tender notice of the same buyer that repeats the intention's project name or carries the same 采购品目 (catalogue item) within 180 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Zhejiang government procurement portal (政采云), 采购意向公开

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 14594 in the file, 14116 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 79%: 11144 of 14116 (95% interval 78% to 80%) |
| Baseline 1: same organisations, random days away from the signal's own window | 38% (organisation level; after the signal: 79%; n=12932) |
| Baseline 2: matched organisations without the signal | 3.8% (193 control organisations) |
| Same organisations, same length of time just before the signal | 30% |
| Lift over random days | 2.07 (95% interval 2.02 to 2.12) |
| Lift over matched organisations | 20.57 (95% interval 18.93 to 22.35) |
| Lead time (signal to tender) | median 45.0 days; middle half 30.0 to 67.0; 76% at least 30 days ahead (n=11144) |
| Real tenders in scope | 76098; caught 18016 (24%); missed 58082 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 14116 | 69% (9782) | 17% (12593 of 76098) | 2.71 |
| balanced | 180 | 14116 | 79% (11144) | 24% (18016 of 76098) | 2.07 |
| wide | 365 | 8963 | 82% (7351) | 29% (21890 of 76098) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 14116 scoreable signals (need 30)
- PASS **hit rate**: 79%, 95% interval 78% to 80% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.07 (95% interval 2.02 to 2.12) over a baseline of 38%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 20.57 (95% interval 18.93 to 22.35) over a baseline of 3.8%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 45.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-03-05: before 78% (7754 of 9902), after 80% (3390 of 4214)

## Leakage
- Signals with any linked tender: 11693. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 724 (6.5%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-03-05: before 78% (7754 of 9902), after 80% (3390 of 4214). Holds.

## Organisations
- 4877 organisations in the signals, 4634 found as buyers in the corpus (4621 exact name, 0 by name inside name, 13 by key words, 0 by national id); 243 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-03-04: 浙江省教育技术中心, 2025年数据中心机房运维服务 | C23120100计算机设备维修和保养服务 (20R0AZXGHWN/BVYNIWG/7W==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=20r0AZXGHwN%2FbvynIwg%2F7w%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention, expect a tender notice of the same buyer that repeats the intention's project name or carries the same 采购品目 (catalogue item) within 180 days. Window closes 2025-08-31.  
  **Happened** 2025-06-10, 98 days later: 浙江省教育技术中心, 2025年视频会议室运维服务项目公开招标公告. [zj:5Pef/5/CCUP25nuEUaUWdA==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=5Pef%2F5%2FCCUP25nuEUaUWdA%3D%3D)
- **Saw** 2025-03-25: 平阳县文化和广电旅游体育局, 平阳县公共文化服务辅助事务性工作社会化服务 | C05990000其他社会服务 (E9H/3PL1QT90NXLLKQLJ0A==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=e9h%2F3Pl1Qt90NxLlkQLj0A%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention, expect a tender notice of the same buyer that repeats the intention's project name or carries the same 采购品目 (catalogue item) within 180 days. Window closes 2025-09-21.  
  **Happened** 2025-05-09, 45 days later: 平阳县文化和广电旅游体育局, 关于平阳县公共文化服务辅助事务性工作社会化服务的竞争性磋商公告[新征程(杭州)招标代理有限公司]. [zj:qVUfUlBGKvq48PKlilyanA==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=qVUfUlBGKvq48PKlilyanA%3D%3D)
- **Saw** 2025-09-08: 建德市行政审批服务管理办公室, 建德市政务服务城乡一体化改革 服务项目 | C99000000其他服务 (CI5SL/F0DYVVZ38MXTVXJQ==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=CI5SL%2FF0DYVvZ38mXtVXJQ%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention, expect a tender notice of the same buyer that repeats the intention's project name or carries the same 采购品目 (catalogue item) within 180 days. Window closes 2026-03-07.  
  **Happened** 2025-09-19, 11 days later: 建德市行政审批服务管理办公室, 关于建德市政务服务城乡一体化改革采购项目的竞争性磋商公告[杭州市公共资源交易中心建德分中心（建德市公共资源交易中心）]. [zj:qIGvisbpNxKzY3abaY02+A==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=qIGvisbpNxKzY3abaY02%2BA%3D%3D)
- **Saw** 2026-03-16: 江山市农业农村局, 2026年江山市食用农产品质量安全检测 | C19010000技术测试和分析服务 (OYL97ZKEWKGOLNRK13JYCW==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=oYl97zKEwkGolnrk13JyCw%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention, expect a tender notice of the same buyer that repeats the intention's project name or carries the same 采购品目 (catalogue item) within 180 days. Window closes 2026-09-12.  
  **Happened** 2026-05-22, 67 days later: 江山市农业农村局, 关于2026年江山市食用农产品质量安全检测的公开招标公告[江山惠捷信息技术咨询有限公司]. [zj:8ajzRWhvroXdcmpTjqvBrw==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=8ajzRWhvroXdcmpTjqvBrw%3D%3D)
- **Saw** 2026-03-25: 遂昌县文化和广电旅游体育局, 2026年中国魔方运动巡回赛（浙江遂昌站） | C06040100体育组织服务 (9FF2AIRI4VVLXOAKC1B2NQ==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=9ff2aIrI4vvLXOaKC1b2nQ%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention, expect a tender notice of the same buyer that repeats the intention's project name or carries the same 采购品目 (catalogue item) within 180 days. Window closes 2026-09-21.  
  **Happened** 2026-04-24, 30 days later: 遂昌县文化和广电旅游体育局, 关于2026年丽水市幼儿体育大会暨丽水市第七届幼儿篮球嘉年华的竞争性磋商公告[浙江三琟项目管理有限公司]. [zj:tA68oqUhY4iCUDARCi/J2Q==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=tA68oqUhY4iCUDARCi%2FJ2Q%3D%3D)

Signals with no tender (false alarms): 2025-03-01 浙江省嵊州市浦口街道办事处 (JB9CF434URXF0WX3HVIXAW==); 2025-03-25 诸暨市浣东初级中学 (G1ILCNKDF/ZMCYJGYQIWHQ==); 2026-03-03 瑞安市妇幼保健院 (IUABNCKJLX0UJOYUG4WNCA==).
Tenders with no signal (misses): [zj:uF5UyceMSyCTnbqZbSsjeg==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=uF5UyceMSyCTnbqZbSsjeg%3D%3D) 2026-11-28; [zj:MKgbr7eOeI2pWpsD8J+07Q==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=MKgbr7eOeI2pWpsD8J%2B07Q%3D%3D) 2026-11-28; [zj:YXzvM2970p5VgKbtXMKquA==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=YXzvM2970p5VgKbtXMKquA%3D%3D) 2026-11-28.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-01 to 2026-11-28; plus lab/corpus_extra/w4pw-cn-zj-tenders.jsonl (105849 tenders). Thresholds: lab/bench.py, top of file.
