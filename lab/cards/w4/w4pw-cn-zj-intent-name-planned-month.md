# PROVEN: China (Zhejiang): procurement intentions, tender expected around the stated month (预计采购时间)

**Idea.** A Chinese public buyer must publish its procurement intention (project name, budget, expected month) at least 30 days before buying; the tender notice of the same buyer reuses the project name.
**Rule.** If a Zhejiang buyer publishes a procurement intention with an expected purchase month, expect the tender notice of the same buyer repeating the project name between 1 month before and 2 months after the first day of that month.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Zhejiang government procurement portal (政采云), 采购意向公开

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 8473 in the file, 8101 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 42%: 3376 of 8101 (95% interval 41% to 43%) |
| Baseline 1: same organisations, random days away from the signal's own window | 4.5% (organisation level; after the signal: 42%; n=8101) |
| Baseline 2: matched organisations without the signal | 0.1% (255 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | 9.18 (95% interval 8.28 to 10.18) |
| Lift over matched organisations | 397.24 (95% interval 202.78 to 778.17) |
| Lead time (signal to tender) | median 50.0 days; middle half 36.0 to 69.0; 87% at least 30 days ahead (n=3376) |
| Real tenders in scope | 62352; caught 3581 (5.7%); missed 58771 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how far from the stated month the tender may come
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | [-1, 31] | 8101 | 22% (1743) | 2.8% (1717 of 62352) | 7.92 |
| balanced | 61 | 8101 | 42% (3376) | 5.7% (3581 of 62352) | 9.18 |
| wide | [-62, 123] | 8101 | 52% (4222) | 7.4% (4643 of 62352) | 6.30 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 8101 scoreable signals (need 30)
- PASS **hit rate**: 42%, 95% interval 41% to 43% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 9.18 (95% interval 8.28 to 10.18) over a baseline of 4.5%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 397.24 (95% interval 202.78 to 778.17) over a baseline of 0.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 50.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-03-21: before 42% (2375 of 5684), after 41% (1001 of 2417)

## Leakage
- Signals with any linked tender: 4241. Tender on or before the signal (and none after): 19. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 83 (2.5%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-03-21: before 42% (2375 of 5684), after 41% (1001 of 2417). Holds.

## Organisations
- 3373 organisations in the signals, 3184 found as buyers in the corpus (3177 exact name, 0 by name inside name, 7 by key words, 0 by national id); 189 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-03-06: 义乌市产品（商品）质量检验研究院, 义乌市产品（商品）质量检验研究院测汞仪采购项目 | A02109900其他仪器仪表 (ABVUG1P7MSJCALPUU40+YQ==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=ABvug1P7MSJCAlpuu40%2BYQ%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention with an expected purchase month, expect the tender notice of the same buyer repeating the project name between 1 month before and 2 months after the first day of that month. Window closes 2025-06-01.  
  **Happened** 2025-04-25, 50 days later: 义乌市产品（商品）质量检验研究院, 关于义乌市产品（商品）质量检验研究院测汞仪采购项目的公开招标公告[浙江至诚工程咨询有限责任公司]. [zj:0jH4B55s230HDShPChClHg==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=0jH4B55s230HDShPChClHg%3D%3D)
- **Saw** 2025-03-06: 绍兴市公安局上虞区分局, 虞小娥·警网通采购项目 | C16010302行业应用软件开发服务 (E0M8SBS4ZVLNW1B3EZMMIA==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=E0m8Sbs4zVlnw1B3eZmmIA%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention with an expected purchase month, expect the tender notice of the same buyer repeating the project name between 1 month before and 2 months after the first day of that month. Window closes 2025-05-01.  
  **Happened** 2025-04-11, 36 days later: 绍兴市公安局上虞区分局, 关于绍兴市公安局上虞区分局“虞小娥•警网通”采购项目的竞争性磋商公告[绍兴虞宸招标代理有限公司]. [zj:b2jdFZlX7OuX1Vjlq8geTg==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=b2jdFZlX7OuX1Vjlq8geTg%3D%3D)
- **Saw** 2025-03-10: 宁波市鄞州区排水管理中心, 鄞州区20座泵站机电设备日常养护项目 | C12990000其他水利管理服务 (YQXQFR50PY4ANPFANH/AUW==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=yqXqfR50py4aNPFAnh%2FAUw%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention with an expected purchase month, expect the tender notice of the same buyer repeating the project name between 1 month before and 2 months after the first day of that month. Window closes 2025-06-01.  
  **Happened** 2025-04-01, 22 days later: 宁波市鄞州区排水管理中心, 关于鄞州区20座泵站机电设备日常养护项目的公开招标公告[浙江绿邦招标代理有限公司]. [zj:wG3JbARbd+JsSK1Y7Hy82w==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=wG3JbARbd%2BJsSK1Y7Hy82w%3D%3D)
- **Saw** 2025-03-20: 宁波市北仑区人民政府大榭街道办事处, 2025年大榭市政道路及排水管网综合养护项目 | C16080300基础设施运营服务 (CW75UN+CW/YTLRSLBVPAEG==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=cW75UN%2BCw%2FYtLRSlbvPAEg%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention with an expected purchase month, expect the tender notice of the same buyer repeating the project name between 1 month before and 2 months after the first day of that month. Window closes 2025-07-01.  
  **Happened** 2025-06-18, 90 days later: 宁波市北仑区人民政府大榭街道办事处, 关于2025年大榭市政道路及排水管网综合养护项目的公开招标公告[宁波国际投资咨询有限公司]. [zj:MAp6mLD3WI0G8C0WeMq2/A==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=MAp6mLD3WI0G8C0WeMq2%2FA%3D%3D)
- **Saw** 2025-03-26: 杭州市数据资源管理局, 杭州市党政机关信息化设施托管服务（2025） | C23119900其他租赁服务 (2BNMMWTPX/T0OBWXQLY7OW==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=2BNmmWTpx%2Ft0OBwxQlY7Ow%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention with an expected purchase month, expect the tender notice of the same buyer repeating the project name between 1 month before and 2 months after the first day of that month. Window closes 2025-07-01.  
  **Happened** 2025-06-03, 69 days later: 杭州市数据资源管理局, 关于杭州市党政机关信息化设施托管服务(2025)项目的公开招标公告[杭州市公共资源交易中心]. [zj:wd/t/OO6W2YsEJXT+FbEkw==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=wd%2Ft%2FOO6W2YsEJXT%2BFbEkw%3D%3D)

Signals with no tender (false alarms): 2025-03-01 绍兴市柯桥区柯岩街道办事处 (GDZWCTDZEPTFM28PUDAQJW==); 2025-03-11 宁波市自然资源和规划局 (L/YQAFUTXWIB7JQUS3FQWG==); 2025-03-21 浙江省人民医院 (B7EG5UMACSX7TYO8YQJ1KQ==).
Tenders with no signal (misses): [zj:uF5UyceMSyCTnbqZbSsjeg==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=uF5UyceMSyCTnbqZbSsjeg%3D%3D) 2026-11-28; [zj:YXzvM2970p5VgKbtXMKquA==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=YXzvM2970p5VgKbtXMKquA%3D%3D) 2026-11-28; [zj:F12c5Tm9sOQLnBlwWZJYlw==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=F12c5Tm9sOQLnBlwWZJYlw%3D%3D) 2026-11-28.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-01 to 2026-11-28; plus lab/corpus_extra/w4pw-cn-zj-tenders.jsonl (105849 tenders). Thresholds: lab/bench.py, top of file.
