# PROVEN: China (Zhejiang): procurement intentions, construction, join on the project name

**Idea.** A Chinese public buyer must publish its procurement intention (project name, budget, expected month) at least 30 days before buying; the tender notice of the same buyer reuses the project name.
**Rule.** If a Zhejiang buyer publishes a procurement intention, expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Zhejiang government procurement portal (政采云), 采购意向公开

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 9986 in the file, 8480 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 60%: 5108 of 8480 (95% interval 59% to 61%) |
| Baseline 1: same organisations, random days away from the signal's own window | 4.2% (organisation level; after the signal: 60%; n=8277) |
| Baseline 2: matched organisations without the signal | 0.0% (324 control organisations) |
| Same organisations, same length of time just before the signal | 1.9% |
| Lift over random days | 14.48 (95% interval 13.04 to 16.08) |
| Lift over matched organisations | 3005.00 (95% interval 668.36 to 13510.64) |
| Lead time (signal to tender) | median 52.0 days; middle half 33.0 to 79.0; 80% at least 30 days ahead (n=5108) |
| Real tenders in scope | 49957; caught 6352 (13%); missed 43605 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 9765 | 50% (4889) | 10% (5128 of 49957) | 17.28 |
| balanced | 180 | 8480 | 60% (5108) | 13% (6352 of 49957) | 14.48 |
| wide | 365 | 5468 | 62% (3377) | 13% (6652 of 49957) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 8480 scoreable signals (need 30)
- PASS **hit rate**: 60%, 95% interval 59% to 61% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 14.48 (95% interval 13.04 to 16.08) over a baseline of 4.2%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 3005.00 (95% interval 668.36 to 13510.64) over a baseline of 0.0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 52.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-01-14: before 59% (3487 of 5936), after 64% (1621 of 2544)

## Leakage
- Signals with any linked tender: 6212. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 168 (3.3%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-01-14: before 59% (3487 of 5936), after 64% (1621 of 2544). Holds.

## Organisations
- 2936 organisations in the signals, 2777 found as buyers in the corpus (2772 exact name, 0 by name inside name, 5 by key words, 0 by national id); 159 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-01-14: 兰溪经济开发区管理委员会, 2025年兰溪经济开发区建设工程初步设计项目 | C11020000工程设计服务 (QCQD4R+P/OBJPXBOIDX9FQ==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=QCqD4r%2Bp%2FOBJpxbOidx9fQ%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention, expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days. Window closes 2025-07-13.  
  **Happened** 2025-03-07, 52 days later: 兰溪经济开发区管理委员会, 关于浙江兰溪经济开发区基础设施及配套项目-经四路、映月路、建安路建设工程初步设计的竞争性磋商公告[兰溪格谊招标代理有限公司]. [zj:pBZw4OVrjrrbbIq22N6csQ==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=pBZw4OVrjrrbbIq22N6csQ%3D%3D)
- **Saw** 2025-02-24: 浙江农业商贸职业学院, 学生“一站式”社区建设项目室外装修 | B07000000装修工程 (XBDZD6MHZPSQRL8UB73DIW==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=XBDZd6MhZPsqrl8uB73dIw%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention, expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days. Window closes 2025-08-23.  
  **Happened** 2025-06-19, 115 days later: 浙江农业商贸职业学院, 关于学生一站式社区建设项目室外装修的竞争性磋商公告[浙江首信工程项目管理有限公司]. [zj:7sURhNGiYJik7af1kFeV0w==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=7sURhNGiYJik7af1kFeV0w%3D%3D)
- **Saw** 2025-06-11: 长兴县人民政府画溪街道办事处, 雉城供电所拆迁安置办公场所（画溪街道办事处旧址）房屋维修改造工程 | B08010000房屋修缮 (UNS7WDKGSI/UOEMGBBXCCW==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=unS7Wdkgsi%2FuOeMGBbxcCw%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention, expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days. Window closes 2025-12-08.  
  **Happened** 2025-06-26, 15 days later: 长兴县人民政府画溪街道办事处, 关于雉城供电所拆迁安置办公场所（画溪街道办事处旧址）房屋维修改造工程的竞争性磋商公告[浙江建杭工程咨询有限公司]. [zj:7xMQtQ6yG5M+OlQFXmpwJA==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=7xMQtQ6yG5M%2BOlQFXmpwJA%3D%3D)
- **Saw** 2025-11-05: 浙江省人民医院, 浙江省人民医院望江山院区改扩建工程（一期）项目基坑监测及桩基检测服务 | C11990000其他工程管理服务 (FRWMF7RCFLYNVRN+84WZUG==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=fRWMf7rCflyNVrN%2B84WZug%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention, expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days. Window closes 2026-05-04.  
  **Happened** 2025-12-08, 33 days later: 浙江省人民医院, 关于浙江省人民医院望江山院区改扩建工程（一期）项目基坑监测及桩基检测服务的竞争性磋商公告[国信招标集团股份有限公司]. [zj:pCbndQXbG2AM6hvDGwe53w==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=pCbndQXbG2AM6hvDGwe53w%3D%3D)
- **Saw** 2026-04-29: 宁波市鄞州区人民政府聚贤街道办事处, 宁波市科技园区兴荣服饰有限公司和宁波市汇融教育科技有限公司（部分）旧厂房拆除处置项目 | B03030000拆除工程 (IXSIBJULG4L8RZ3NZPCXNW==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=IXsIbJuLg4l8rZ3NZPcXnw%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention, expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days. Window closes 2026-10-26.  
  **Happened** 2026-07-17, 79 days later: 宁波市鄞州区人民政府聚贤街道办事处, 关于宁波市科技园区兴荣服饰有限公司和宁波市汇融教育科技有限公司（部分）旧厂房拆除处置项目的竞争性磋商公告[浙江联达工程项目管理有限公司]. [zj:GmLBsg4dUfQt27YXkvWVkQ==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=GmLBsg4dUfQt27YXkvWVkQ%3D%3D)

Signals with no tender (false alarms): 2025-01-02 平湖市乍浦镇人民政府 (4NV2A+DFFT3JJ5FV50G88G==); 2025-05-13 浙江省嘉善中学 (WFAVIKZFJXNVKNM2SESBQA==); 2025-12-02 长兴县公路与运输管理中心 (OF0NIQVJ7VXEKDP/U/WVOQ==).
Tenders with no signal (misses): [zj:uF5UyceMSyCTnbqZbSsjeg==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=uF5UyceMSyCTnbqZbSsjeg%3D%3D) 2026-11-28; [zj:F12c5Tm9sOQLnBlwWZJYlw==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=F12c5Tm9sOQLnBlwWZJYlw%3D%3D) 2026-11-28; [zj:WUov5P8b3g/sg9534Y4buQ==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=WUov5P8b3g%2Fsg9534Y4buQ%3D%3D) 2026-11-28.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-01 to 2026-11-28; plus lab/corpus_extra/w4pw-cn-zj-tenders.jsonl (105849 tenders). Thresholds: lab/bench.py, top of file.
