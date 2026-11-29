# PROVEN: China (Zhejiang): procurement intentions, transport, join on project name or catalogue item

**Idea.** A Chinese public buyer must publish its procurement intention (project name, budget, expected month) at least 30 days before buying; the tender notice of the same buyer reuses the project name.
**Rule.** If a Zhejiang buyer publishes a procurement intention, expect a tender notice of the same buyer that repeats the intention's project name or carries the same 采购品目 (catalogue item) within 180 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Zhejiang government procurement portal (政采云), 采购意向公开

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 2280 in the file, 1884 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 64%: 1203 of 1884 (95% interval 62% to 66%) |
| Baseline 1: same organisations, random days away from the signal's own window | 19% (organisation level; after the signal: 64%; n=1882) |
| Baseline 2: matched organisations without the signal | 0.0% (391 control organisations) |
| Same organisations, same length of time just before the signal | 11% |
| Lift over random days | 3.31 (95% interval 3.00 to 3.66) |
| Lift over matched organisations | 1094.09 (95% interval 168.87 to 7088.50) |
| Lead time (signal to tender) | median 51.0 days; middle half 36.0 to 81.0; 83% at least 30 days ahead (n=1203) |
| Real tenders in scope | 26905; caught 1601 (5.9%); missed 25304 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 2167 | 53% (1151) | 4.7% (1254 of 26905) | 4.37 |
| balanced | 180 | 1884 | 64% (1203) | 5.9% (1601 of 26905) | 3.31 |
| wide | 365 | 1258 | 68% (856) | 6.3% (1696 of 26905) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1884 scoreable signals (need 30)
- PASS **hit rate**: 64%, 95% interval 62% to 66% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 3.31 (95% interval 3.00 to 3.66) over a baseline of 19%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 1094.09 (95% interval 168.87 to 7088.50) over a baseline of 0.0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 51.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-01-05: before 65% (864 of 1324), after 61% (339 of 560)

## Leakage
- Signals with any linked tender: 1494. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 56 (4.7%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-01-05: before 65% (864 of 1324), after 61% (339 of 560). Holds.

## Organisations
- 1128 organisations in the signals, 1057 found as buyers in the corpus (1057 exact name, 0 by name inside name, 0 by key words, 0 by national id); 71 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-01-27: 桐庐县公安局交通警察大队, 桐庐县公安局交通警察大队采购智慧巡逻车 | A02039900其他车辆 (XMCC6FW6KJCGVPQ3MGWRBW==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=xMCC6fW6kJCGvpQ3MGwRBw%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention, expect a tender notice of the same buyer that repeats the intention's project name or carries the same 采购品目 (catalogue item) within 180 days. Window closes 2025-07-26.  
  **Happened** 2025-03-19, 51 days later: 桐庐县公安局交通警察大队, 关于交警大队采购智慧巡逻车（桐庐县智能网联车“车路云一体化”无人巡防车）服务项目的竞争性磋商公告[桐庐鸿泰工程咨询有限公司]. [zj:LcILa+Gb3Nez5qJQYuecXg==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=LcILa%2BGb3Nez5qJQYuecXg%3D%3D)
- **Saw** 2025-02-26: 浙江省交通运输厅(本级), 浙江省综合交通经济运行监测管理制度研究 | C15080000交通运输管理服务 (NU+WX4ULKGPMF4/NSRRCBW==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=NU%2BWx4ULKgPMF4%2FnSrrCbw%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention, expect a tender notice of the same buyer that repeats the intention's project name or carries the same 采购品目 (catalogue item) within 180 days. Window closes 2025-08-25.  
  **Happened** 2025-06-24, 118 days later: 浙江省交通运输厅(本级), 关于浙江省普通国省道路网运行现状调研和监测体系研究公开招标公告[浙江省建设工程设备招标有限公司]. [zj:um4OmLiZnIx0Dggh1A95ng==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=um4OmLiZnIx0Dggh1A95ng%3D%3D)
- **Saw** 2025-03-20: 温岭市石塘镇卫生院, 石塘镇卫生院巡回诊疗车配套医疗设备采购意向公告 | A02030621医疗车 (YILUQB4PE6/LUGZJEB/FCQ==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=YiLUQb4Pe6%2FluGzjEb%2FfcQ%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention, expect a tender notice of the same buyer that repeats the intention's project name or carries the same 采购品目 (catalogue item) within 180 days. Window closes 2025-09-16.  
  **Happened** 2025-06-09, 81 days later: 温岭市石塘镇卫生院, 温岭市石塘镇卫生院巡回诊疗车配套医疗设备采购的公开招标公告. [zj:n33dVyMCW4gVxUREC/i3Dw==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=n33dVyMCW4gVxUREC%2Fi3Dw%3D%3D)
- **Saw** 2025-07-03: 丽水学院, 丽水学院松阳校区-莲都校区通勤车租赁服务 | C23110300车辆及其他运输机械租赁服务 (MAUKFJ1MPZ6QB+SPXVAQUQ==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=MAukfj1Mpz6Qb%2BSPxvAqUQ%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention, expect a tender notice of the same buyer that repeats the intention's project name or carries the same 采购品目 (catalogue item) within 180 days. Window closes 2025-12-30.  
  **Happened** 2025-08-08, 36 days later: 丽水学院, 关于丽水学院松阳校区-莲都校区通勤车租赁服务的公开招标公告[丽水市公共资源交易中心]. [zj:QShrEZNsGWDNzE+eeQqC5w==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=QShrEZNsGWDNzE%2BeeQqC5w%3D%3D)
- **Saw** 2025-10-13: 杭州市余杭区交通运输局, 2026-2027年余杭区公路绿化养护项目（第二批次） | C15020400公路管理和养护服务 (JLTYD2/DAU1/PG9WNHM/IW==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=JLtyd2%2FDAU1%2FpG9wNhm%2Fiw%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention, expect a tender notice of the same buyer that repeats the intention's project name or carries the same 采购品目 (catalogue item) within 180 days. Window closes 2026-04-11.  
  **Happened** 2025-10-28, 15 days later: 杭州市余杭区交通运输局, 关于2026年余杭区公路桥隧检测服务项目的公开招标公告[海标工程管理有限公司]. [zj:fciJU0oDfPNCbWy5UAx5Pg==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=fciJU0oDfPNCbWy5UAx5Pg%3D%3D)

Signals with no tender (false alarms): 2025-01-02 浙江省杭州学军中学 (5C7/OTOC3DNQZAHCGPBTBG==); 2025-04-25 杭州市美术职业学校 (WWHGLTG1OSJBSDRNQHHODW==); 2026-01-04 浙江科技大学 (50Q7F1EK+ZSSPBSZQ2CSUG==).
Tenders with no signal (misses): [zj:F12c5Tm9sOQLnBlwWZJYlw==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=F12c5Tm9sOQLnBlwWZJYlw%3D%3D) 2026-11-28; [zj:+NXb0Luw/YoEpogkGBfRBg==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=%2BNXb0Luw%2FYoEpogkGBfRBg%3D%3D) 2026-11-27; [zj:bt9oa/i/+S1uG5MR7HLMfw==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=bt9oa%2Fi%2F%2BS1uG5MR7HLMfw%3D%3D) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-01 to 2026-11-28; plus lab/corpus_extra/w4pw-cn-zj-tenders.jsonl (105849 tenders). Thresholds: lab/bench.py, top of file.
