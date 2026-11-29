# PROVEN: China (Zhejiang): procurement intentions, transport, join on the project name

**Idea.** A Chinese public buyer must publish its procurement intention (project name, budget, expected month) at least 30 days before buying; the tender notice of the same buyer reuses the project name.
**Rule.** If a Zhejiang buyer publishes a procurement intention, expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Zhejiang government procurement portal (政采云), 采购意向公开

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 2280 in the file, 1884 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 51%: 966 of 1884 (95% interval 49% to 54%) |
| Baseline 1: same organisations, random days away from the signal's own window | 6.8% (organisation level; after the signal: 51%; n=1881) |
| Baseline 2: matched organisations without the signal | 0.0% (391 control organisations) |
| Same organisations, same length of time just before the signal | 1.6% |
| Lift over random days | 7.55 (95% interval 6.35 to 8.98) |
| Lift over matched organisations | 1073.89 (95% interval 136.05 to 8476.38) |
| Lead time (signal to tender) | median 58.0 days; middle half 39.2 to 86.0; 88% at least 30 days ahead (n=966) |
| Real tenders in scope | 26905; caught 1293 (4.8%); missed 25612 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 2167 | 42% (914) | 3.7% (1006 of 26905) | 9.68 |
| balanced | 180 | 1884 | 51% (966) | 4.8% (1293 of 26905) | 7.55 |
| wide | 365 | 1258 | 55% (693) | 5.1% (1376 of 26905) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1884 scoreable signals (need 30)
- PASS **hit rate**: 51%, 95% interval 49% to 54% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 7.55 (95% interval 6.35 to 8.98) over a baseline of 6.8%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 1073.89 (95% interval 136.05 to 8476.38) over a baseline of 0.0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 58.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-01-05: before 53% (696 of 1324), after 48% (270 of 560)

## Leakage
- Signals with any linked tender: 1218. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 24 (2.5%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-01-05: before 53% (696 of 1324), after 48% (270 of 560). Holds.

## Organisations
- 1128 organisations in the signals, 1057 found as buyers in the corpus (1057 exact name, 0 by name inside name, 0 by key words, 0 by national id); 71 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-02-10: 杭州市急救中心余杭分中心, 杭州市急救中心余杭分中心负压救护车采购项目 | A02030699其他专用车辆 (YIE2OOXGS+ER7OB8PUVZVA==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=Yie2OOXgs%2BEr7OB8PUVZvA%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention, expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days. Window closes 2025-08-09.  
  **Happened** 2025-05-07, 86 days later: 杭州市急救中心余杭分中心, 关于杭州市急救中心余杭分中心负压救护车的询价公告[浙江省国际技术设备招标有限公司]. [zj:0fazeNJPvKbJwx5pE8T2Ig==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=0fazeNJPvKbJwx5pE8T2Ig%3D%3D)
- **Saw** 2025-04-29: 衢州市柯城区人民医院, 负压救护车 | A02030621医疗车 (UGSK8LMN6BKVBEYX2NOYQW==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=ugSK8LMN6bKVbeYX2NOYqw%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention, expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days. Window closes 2025-10-26.  
  **Happened** 2025-08-27, 120 days later: 衢州市柯城区人民医院, 关于衢州市公立医院改革与高质量发展示范项目-“生命接力”急救圈建设计划项目-负压救护车的公开招标公告[浙江衢州公信工程管理有限公司]. [zj:TRockatTFFawcn8HE03EvA==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=TRockatTFFawcn8HE03EvA%3D%3D)
- **Saw** 2026-01-14: 杭州高级中学钱塘学校, 杭州高级中学钱塘学校2026年学生接送车项目 | C15030300出租车客运服务 (KFQXB0YJBF3NCIJXSGB9FW==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=KfQxB0yjBF3NCIJxSgB9Fw%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention, expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days. Window closes 2026-07-13.  
  **Happened** 2026-03-13, 58 days later: 杭州高级中学钱塘学校, 关于杭州高级中学钱塘学校2026年学生接送车项目的竞争性磋商公告（电子交易）[浙江天弘招标代理有限公司]. [zj:I0+JZ3oZNIWabYkVE9c0/w==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=I0%2BJZ3oZNIWabYkVE9c0%2Fw%3D%3D)
- **Saw** 2026-03-09: 浦江县公路与运输事业发展中心, 2026-2027年浦江县农村公路应急项目(小修保养)采购项目 | C15020400公路管理和养护服务 (UYTRBW5F+EZRRNEPHSHUBQ==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=uyTRbW5F%2BeZRrnePhSHuBQ%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention, expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days. Window closes 2026-09-05.  
  **Happened** 2026-03-31, 22 days later: 浦江县公路与运输事业发展中心, 关于2026-2027年浦江县农村公路应急项目（小修保养）采购项目的公开招标公告[浙江华杰工程咨询有限公司]. [zj:h975/rLGpxbMoVNsbBvgwQ==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=h975%2FrLGpxbMoVNsbBvgwQ%3D%3D)
- **Saw** 2026-05-29: 平阳县昆阳镇人民政府, 平阳县昆阳镇环卫机动车采购 | A02030627垃圾车 (YNZSG0AKLYGC3OBJAPKZOG==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=ynzSG0aKLYgC3obJapKZog%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention, expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days. Window closes 2026-11-25.  
  **Happened** 2026-07-07, 39 days later: 平阳县昆阳镇人民政府, 关于平阳县昆阳镇环卫机动车采购的竞争性磋商公告[浙江亿邦建设咨询有限公司]. [zj:ke6mDXTctY2D7dzPyh2uaw==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=ke6mDXTctY2D7dzPyh2uaw%3D%3D)

Signals with no tender (false alarms): 2025-01-02 浙江省杭州学军中学 (5C7/OTOC3DNQZAHCGPBTBG==); 2025-05-08 浙江省交通运输厅(本级) (B7TADPBNJFMQDFRK3DEMYQ==); 2025-12-26 浙江开化经济开发区管理委员会 (5TX/2FJH+C/TYFNLUVCABQ==).
Tenders with no signal (misses): [zj:F12c5Tm9sOQLnBlwWZJYlw==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=F12c5Tm9sOQLnBlwWZJYlw%3D%3D) 2026-11-28; [zj:+NXb0Luw/YoEpogkGBfRBg==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=%2BNXb0Luw%2FYoEpogkGBfRBg%3D%3D) 2026-11-27; [zj:bt9oa/i/+S1uG5MR7HLMfw==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=bt9oa%2Fi%2F%2BS1uG5MR7HLMfw%3D%3D) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-01 to 2026-11-28; plus lab/corpus_extra/w4pw-cn-zj-tenders.jsonl (105849 tenders). Thresholds: lab/bench.py, top of file.
