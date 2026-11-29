# PROVEN: China (Zhejiang): procurement intentions, rule A with a minimum budget

**Idea.** A Chinese public buyer must publish its procurement intention (project name, budget, expected month) at least 30 days before buying; the tender notice of the same buyer reuses the project name.
**Rule.** If a Zhejiang buyer publishes a procurement intention with a budget of at least CNY 1 million (EUR 128,000 at the fixed rate 0.128), expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Zhejiang government procurement portal (政采云), 采购意向公开

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 22667 in the file, 10673 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 62%: 6644 of 10673 (95% interval 61% to 63%) |
| Baseline 1: same organisations, random days away from the signal's own window | 9.8% (organisation level; after the signal: 62%; n=9539) |
| Baseline 2: matched organisations without the signal | 0.3% (151 control organisations) |
| Same organisations, same length of time just before the signal | 3.0% |
| Lift over random days | 6.32 (95% interval 5.94 to 6.73) |
| Lift over matched organisations | 226.77 (95% interval 157.92 to 325.66) |
| Lead time (signal to tender) | median 57.0 days; middle half 39.0 to 83.0; 89% at least 30 days ahead (n=6644) |
| Real tenders in scope | 83582; caught 7553 (9.0%); missed 76029 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: minimum budget of the intention in EUR (CNY 4m / 1m / 0.5m at 0.128)
Fewer false alarms: raise the minimum value: keep only large signals. Fewer misses: lower the minimum value: let smaller signals through.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 512000 | 2441 | 59% (1448) | 2.1% (1768 of 83582) | 5.80 |
| balanced | 128000 | 10673 | 62% (6644) | 9.0% (7553 of 83582) | 6.32 |
| wide | 64000 | 16627 | 62% (10262) | 14% (11523 of 83582) | 6.27 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 10673 scoreable signals (need 30)
- PASS **hit rate**: 62%, 95% interval 61% to 63% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 6.32 (95% interval 5.94 to 6.73) over a baseline of 9.8%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 226.77 (95% interval 157.92 to 325.66) over a baseline of 0.3%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 57.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-03-05: before 62% (4664 of 7555), after 64% (1980 of 3118)

## Leakage
- Signals with any linked tender: 12357. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 135 (2.0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-03-05: before 62% (4664 of 7555), after 64% (1980 of 3118). Holds.

## Organisations
- 6058 organisations in the signals, 5716 found as buyers in the corpus (5696 exact name, 0 by name inside name, 20 by key words, 0 by national id); 342 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-03-21: 海盐县人民医院, 海盐县人民医院一批医疗设备 | A02320500医用超声波仪器及设备 (R4DF0ICTOJ5YR6KZREX9MQ==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=R4DF0icTOj5yR6kZReX9mQ%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention with a budget of at least CNY 1 million (EUR 128,000 at the fixed rate 0.128), expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days. Window closes 2025-09-17.  
  **Happened** 2025-04-17, 27 days later: 海盐县人民医院, 关于海盐县人民医院影像设备及放射类设备维保服务项目的竞争性磋商公告[浙江国际招投标有限公司]. [zj:e+oqHpboSc3yC5WPYLhS2A==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=e%2BoqHpboSc3yC5WPYLhS2A%3D%3D)
- **Saw** 2025-03-31: 杭州市临平区人民政府临平街道办事处, 环境整治应急处置项目 | C99000000其他服务 (9PBC2UH2QGGQIJ920OZAMQ==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=9PbC2Uh2QggQij920OZAmQ%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention with a budget of at least CNY 1 million (EUR 128,000 at the fixed rate 0.128), expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days. Window closes 2025-09-27.  
  **Happened** 2025-05-09, 39 days later: 杭州市临平区人民政府临平街道办事处, 关于2025年临平街道环境整治应急处置项目的公开招标公告[杭州兴恒项目管理有限公司]. [zj:ftjKNya9ntjcU+Qm8PFadg==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=ftjKNya9ntjcU%2BQm8PFadg%3D%3D)
- **Saw** 2025-09-03: 乐清市机关事务管理中心, 乐清市行政管理中心物业服务 | C21040000物业管理服务 (OBNVW4XQYJQ01V5DGRS4BQ==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=oBNVw4XqYjQ01V5DgrS4bQ%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention with a budget of at least CNY 1 million (EUR 128,000 at the fixed rate 0.128), expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days. Window closes 2026-03-02.  
  **Happened** 2025-10-30, 57 days later: 乐清市机关事务管理中心, 关于乐清市行政管理中心物业服务的公开招标公告[乐清市公共资源交易中心]. [zj:3hvYfP8I/qjmYTt2GMtdBQ==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=3hvYfP8I%2FqjmYTt2GMtdBQ%3D%3D)
- **Saw** 2026-03-02: 舟山市公安局普陀山分局, 普陀山-朱家尖公共视频监控一体化（三期）项目 | C23119900其他租赁服务 (TSC7/G8KYQJXZTUW76DB5A==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=tSc7%2Fg8KyQjxztUW76DB5A%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention with a budget of at least CNY 1 million (EUR 128,000 at the fixed rate 0.128), expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days. Window closes 2026-08-29.  
  **Happened** 2026-06-26, 116 days later: 舟山市公安局普陀山分局, 关于普陀山-朱家尖公共视频监控一体化（三期）服务项目的公开招标公告[中金招标有限责任公司]. [zj:dRg9jvV7NJAQrBlss5Hufw==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=dRg9jvV7NJAQrBlss5Hufw%3D%3D)
- **Saw** 2026-03-20: 浙江省福利彩票管理中心（本级）, 即开票手持无线终端 | A02470500彩票销售设备 (P2P2IQY8VK7NRUNHAQS01W==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=P2p2Iqy8VK7nrUNHaQs01w%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention with a budget of at least CNY 1 million (EUR 128,000 at the fixed rate 0.128), expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days. Window closes 2026-09-16.  
  **Happened** 2026-06-11, 83 days later: 浙江省福利彩票管理中心（本级）, 关于浙江省福利彩票管理中心即开票手持无线终端采购项目公开招标公告[浙江信镧建设工程咨询有限公司]. [zj:U8KhazVNH8g8Id/honpWrw==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=U8KhazVNH8g8Id%2FhonpWrw%3D%3D)

Signals with no tender (false alarms): 2025-03-01 浙江省嵊州市浦口街道办事处 (JB9CF434URXF0WX3HVIXAW==); 2025-03-27 宁波市北仑区霞浦街道社区卫生服务中心 (7HOE/LC3UGZZP+DCSCAVGQ==); 2026-03-03 玉环市清港镇人民政府 (CVS0FYXMXDKWXZN7/ROZLW==).
Tenders with no signal (misses): [zj:uF5UyceMSyCTnbqZbSsjeg==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=uF5UyceMSyCTnbqZbSsjeg%3D%3D) 2026-11-28; [zj:MKgbr7eOeI2pWpsD8J+07Q==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=MKgbr7eOeI2pWpsD8J%2B07Q%3D%3D) 2026-11-28; [zj:YXzvM2970p5VgKbtXMKquA==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=YXzvM2970p5VgKbtXMKquA%3D%3D) 2026-11-28.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-01 to 2026-11-28; plus lab/corpus_extra/w4pw-cn-zj-tenders.jsonl (105849 tenders). Thresholds: lab/bench.py, top of file.
