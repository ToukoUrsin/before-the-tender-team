# PROVEN: China (Zhejiang): procurement intentions, all sectors, join on the project name

**Idea.** A Chinese public buyer must publish its procurement intention (project name, budget, expected month) at least 30 days before buying; the tender notice of the same buyer reuses the project name.
**Rule.** If a Zhejiang buyer publishes a procurement intention, expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Zhejiang government procurement portal (政采云), 采购意向公开

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 22667 in the file, 21947 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 56%: 12357 of 21947 (95% interval 56% to 57%) |
| Baseline 1: same organisations, random days away from the signal's own window | 9.0% (organisation level; after the signal: 56%; n=17943) |
| Baseline 2: matched organisations without the signal | 0.2% (151 control organisations) |
| Same organisations, same length of time just before the signal | 2.5% |
| Lift over random days | 6.23 (95% interval 5.93 to 6.53) |
| Lift over matched organisations | 262.37 (95% interval 197.20 to 349.07) |
| Lead time (signal to tender) | median 55.0 days; middle half 38.0 to 81.0; 88% at least 30 days ahead (n=12357) |
| Real tenders in scope | 83582; caught 13757 (16%); missed 69825 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 21947 | 46% (9998) | 13% (10630 of 83582) | 9.09 |
| balanced | 180 | 21947 | 56% (12357) | 16% (13757 of 83582) | 6.23 |
| wide | 365 | 13835 | 59% (8205) | 18% (15079 of 83582) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 21947 scoreable signals (need 30)
- PASS **hit rate**: 56%, 95% interval 56% to 57% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 6.23 (95% interval 5.93 to 6.53) over a baseline of 9.0%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 262.37 (95% interval 197.20 to 349.07) over a baseline of 0.2%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 55.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-03-05: before 55% (8520 of 15403), after 59% (3837 of 6544)

## Leakage
- Signals with any linked tender: 13211. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 261 (2.1%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-03-05: before 55% (8520 of 15403), after 59% (3837 of 6544). Holds.

## Organisations
- 6058 organisations in the signals, 5716 found as buyers in the corpus (5696 exact name, 0 by name inside name, 20 by key words, 0 by national id); 342 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-03-03: 浙江省杭州第九中学, 杭州第九中学树范学校音视频系统 | A02080805视频会议系统及会议室音频系统 (SDYXMBDGQ1G/HQV1T01GDW==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=sdYXmBdgQ1g%2FHQv1t01gDw%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention, expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days. Window closes 2025-08-30.  
  **Happened** 2025-05-23, 81 days later: 浙江省杭州第九中学, 关于杭州第九中学树范学校音视频系统采购项目的公开招标公告[杭州市公共资源交易中心]. [zj:ExQQQVT6uzQYZ70oXegaYw==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=ExQQQVT6uzQYZ70oXegaYw%3D%3D)
- **Saw** 2025-03-13: 玉环市楚门镇人民政府, 玉环市楚门镇建成区保洁项目 | C99000000其他服务 (KHU7V4GR4FDLMSRV1WJ5LQ==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=kHu7V4gr4fDlmsRv1Wj5LQ%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention, expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days. Window closes 2025-09-09.  
  **Happened** 2025-05-07, 55 days later: 玉环市楚门镇人民政府, 关于玉环市楚门镇建成区保洁项目的公开招标公告[台州邦元工程咨询有限公司]. [zj:yktqqZnh81g3CpbBx+7anA==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=yktqqZnh81g3CpbBx%2B7anA%3D%3D)
- **Saw** 2025-03-14: 瑞安市高楼镇人民政府, 2025-2026年瑞安市高楼镇青山白化治理生态墓改造工程项目 | C99000000其他服务 (JGXKZFJBQXFKIYRRPA9GSG==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=jGxkZfJBQxFkIYrrPa9gSg%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention, expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days. Window closes 2025-09-10.  
  **Happened** 2025-04-21, 38 days later: 瑞安市高楼镇人民政府, 关于2025-2026年瑞安市高楼镇青山白化治理生态墓改造项目的公开招标公告[温州嘉德工程项目管理有限公司]. [zj:sUXxepZh/gPsAc/fKwr9Ww==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=sUXxepZh%2FgPsAc%2FfKwr9Ww%3D%3D)
- **Saw** 2025-09-29: 杭州市西湖职业高级中学, 杭州市西湖职业高级中学2025年校园安全立体化防控AI预警平台采购项目 | C16010500信息安全软件开发服务 (HIZJV7OO0NJGEM1OTMVBKA==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=Hizjv7oo0njGEm1otmvbkA%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention, expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days. Window closes 2026-03-28.  
  **Happened** 2025-10-24, 25 days later: 杭州市西湖职业高级中学, 关于杭州市西湖职业高级中学2025年校园安全立体化防控AI预警平台采购项目（电子交易）的公开招标公告[浙江天弘招标代理有限公司]. [zj:UYGXJfmqmZzsdzpSp5VNfQ==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=UYGXJfmqmZzsdzpSp5VNfQ%3D%3D)
- **Saw** 2026-03-03: 中国美术学院, 中国美术学院象山校区山北生活区围墙翻新及道路整修 | B08990000其他建筑物、构筑物修缮 (PBYTA9QSNXEJUESMCHM25W==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=PbyTa9QsNXejUesMCHm25w%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention, expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days. Window closes 2026-08-30.  
  **Happened** 2026-06-26, 115 days later: 中国美术学院, 关于中国美术学院象山校区山北生活区围墙翻新及道路整修工程项目的竞争性磋商公告[浙江省成套招标代理有限公司]. [zj:pVfr2Q36n7HwbSFavv49Zg==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=pVfr2Q36n7HwbSFavv49Zg%3D%3D)

Signals with no tender (false alarms): 2025-03-01 绍兴市柯桥区柯岩街道办事处 (GDZWCTDZEPTFM28PUDAQJW==); 2025-03-26 宁波市鄞州区人民政府中河街道办事处 (WNIIX+C9QM4ZG+CPQW8PSG==); 2026-03-03 杭州市第一人民医院 (B+KUI7HIVH9LRZO4VQTQEG==).
Tenders with no signal (misses): [zj:uF5UyceMSyCTnbqZbSsjeg==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=uF5UyceMSyCTnbqZbSsjeg%3D%3D) 2026-11-28; [zj:MKgbr7eOeI2pWpsD8J+07Q==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=MKgbr7eOeI2pWpsD8J%2B07Q%3D%3D) 2026-11-28; [zj:YXzvM2970p5VgKbtXMKquA==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=YXzvM2970p5VgKbtXMKquA%3D%3D) 2026-11-28.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-01 to 2026-11-28; plus lab/corpus_extra/w4pw-cn-zj-tenders.jsonl (105849 tenders). Thresholds: lab/bench.py, top of file.
