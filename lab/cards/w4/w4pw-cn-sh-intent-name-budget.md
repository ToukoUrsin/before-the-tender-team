# PROVEN: China (Shanghai): procurement intentions, rule A with a minimum budget

**Idea.** A Chinese public buyer must publish its procurement intention (project name, budget, expected month) at least 30 days before buying; the tender notice of the same buyer reuses the project name.
**Rule.** If a Shanghai buyer publishes a procurement intention with a budget of at least CNY 1 million (EUR 128,000 at the fixed rate 0.128), expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Shanghai government procurement portal (政采云), 采购意向公开

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 8227 in the file, 6304 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 63%: 3945 of 6304 (95% interval 61% to 64%) |
| Baseline 1: same organisations, random days away from the signal's own window | 8.9% (organisation level; after the signal: 62%; n=6277) |
| Baseline 2: matched organisations without the signal | 0.1% (139 control organisations) |
| Same organisations, same length of time just before the signal | 2.1% |
| Lift over random days | 7.01 (95% interval 6.46 to 7.60) |
| Lift over matched organisations | 443.31 (95% interval 229.86 to 854.99) |
| Lead time (signal to tender) | median 54.0 days; middle half 38.0 to 80.0; 96% at least 30 days ahead (n=3945) |
| Real tenders in scope | 23131; caught 4034 (17%); missed 19097 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: minimum budget of the intention in EUR (CNY 4m / 1m / 0.5m at 0.128)
Fewer false alarms: raise the minimum value: keep only large signals. Fewer misses: lower the minimum value: let smaller signals through.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 512000 | 1698 | 53% (895) | 4.2% (962 of 23131) | 5.73 |
| balanced | 128000 | 6304 | 63% (3945) | 17% (4034 of 23131) | 7.01 |
| wide | 64000 | 6459 | 61% (3961) | 17% (4037 of 23131) | 6.95 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 6304 scoreable signals (need 30)
- PASS **hit rate**: 63%, 95% interval 61% to 64% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 7.01 (95% interval 6.46 to 7.60) over a baseline of 8.9%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 443.31 (95% interval 229.86 to 854.99) over a baseline of 0.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 54.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-03-05: before 61% (2760 of 4501), after 66% (1185 of 1803)

## Leakage
- Signals with any linked tender: 3982. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 28 (0.7%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-03-05: before 61% (2760 of 4501), after 66% (1185 of 1803). Holds.

## Organisations
- 1768 organisations in the signals, 1535 found as buyers in the corpus (1469 exact name, 1 by name inside name, 65 by key words, 0 by national id); 233 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-03-04: 上海市体育训练基地管理中心, （游泳中心）智慧泳道 |  (MBT9ZCSVS2GWD8AXHTE2LA==#1). [source](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=mBt9Zcsvs2gwD8AXHte2LA%3D%3D)  
  **Predicted** If a Shanghai buyer publishes a procurement intention with a budget of at least CNY 1 million (EUR 128,000 at the fixed rate 0.128), expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days. Window closes 2025-08-31.  
  **Happened** 2025-05-23, 80 days later: 上海市体育训练基地管理中心, （游泳中心）智慧泳道项目的公开招标公告. [sh:4SiWxMh5JVQg5oxHywrmNQ==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=4SiWxMh5JVQg5oxHywrmNQ%3D%3D)
- **Saw** 2025-03-27: 上海市闵行区七宝镇经济发展服务中心, 七宝镇丽友新村综合修缮项目电力配套工程 |  (CG6PCQ3LOL1SK50C1ZH/DQ==#1). [source](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=Cg6PcQ3LOL1sk50C1zh%2FDQ%3D%3D)  
  **Predicted** If a Shanghai buyer publishes a procurement intention with a budget of at least CNY 1 million (EUR 128,000 at the fixed rate 0.128), expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days. Window closes 2025-09-23.  
  **Happened** 2025-07-18, 113 days later: 上海市闵行区七宝镇经济发展服务中心, 七宝镇丽友新村综合修缮项目电力配套工程的竞争性磋商公告. [sh:arDE3MDIuw8n/CEq5w29sg==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=arDE3MDIuw8n%2FCEq5w29sg%3D%3D)
- **Saw** 2025-09-22: 上海市东方医院, 彩色多普勒超声诊断仪（心脏） |  (I4DTHBWHKHZYSBX+THLRVW==#1). [source](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=i4DthBwhKHzysbX%2BTHlRvw%3D%3D)  
  **Predicted** If a Shanghai buyer publishes a procurement intention with a budget of at least CNY 1 million (EUR 128,000 at the fixed rate 0.128), expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days. Window closes 2026-03-21.  
  **Happened** 2025-10-30, 38 days later: 上海市东方医院, 彩色多普勒超声诊断仪（心脏）的公开招标公告. [sh:xMvOzAD9Nyiw1shAfLABVw==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=xMvOzAD9Nyiw1shAfLABVw%3D%3D)
- **Saw** 2025-09-28: 上海市临港新片区生态环境绿化市容事务中心, 滴水湖国际中心配套交通及环境改善项目施工 |  (9Y4FG0VAEDBHOVFHUTDWMQ==#1). [source](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=9Y4Fg0vAedBHoVFhUTdwMQ%3D%3D)  
  **Predicted** If a Shanghai buyer publishes a procurement intention with a budget of at least CNY 1 million (EUR 128,000 at the fixed rate 0.128), expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days. Window closes 2026-03-27.  
  **Happened** 2025-11-21, 54 days later: 上海市临港新片区生态环境绿化市容事务中心, 滴水湖国际中心配套交通及环境改善项目通信管线搬迁的竞争性磋商公告. [sh:Nzac2e2YZTp1FapVi1JkJQ==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=Nzac2e2YZTp1FapVi1JkJQ%3D%3D)
- **Saw** 2025-09-29: 上海市长宁区住宅建设管理中心, 长宁区新泾镇南片区雨污混接管网改造工程代建管理 |  (U8BIRG51XEQ2BROIE7EPKA==#1). [source](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=U8BiRG51xEq2BRoIe7epkA%3D%3D)  
  **Predicted** If a Shanghai buyer publishes a procurement intention with a budget of at least CNY 1 million (EUR 128,000 at the fixed rate 0.128), expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days. Window closes 2026-03-28.  
  **Happened** 2025-10-31, 32 days later: 上海市长宁区住宅建设管理中心, 长宁区新泾镇南片区雨污混接管网改造工程代建管理的公开招标公告. [sh:60hrSUsXjCZu9+U7hS5cgg==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=60hrSUsXjCZu9%2BU7hS5cgg%3D%3D)

Signals with no tender (false alarms): 2025-03-03 上海市闵行区市容环境卫生管理中心 (KLYJDBHRM3KYBSV7GRXZQ==#1); 2025-03-25 上海市闵行区交通设施管理中心 (GJKP/2CBVNOERUOSJVI1YW==#1); 2026-03-02 上海市养志康复医院（上海市阳光康复中心） (FHUCVU0DEJIA3MCFASASYA==#1).
Tenders with no signal (misses): [sh:c2mjUeEB3ybuzbygfYQPvg==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=c2mjUeEB3ybuzbygfYQPvg%3D%3D) 2026-11-28; [sh:sQxS72OWGKWjy/OAU2xxpA==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=sQxS72OWGKWjy%2FOAU2xxpA%3D%3D) 2026-11-28; [sh:3C78BU4vjvxQq8qWaR7EZw==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=3C78BU4vjvxQq8qWaR7EZw%3D%3D) 2026-11-28.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-01 to 2026-11-28; plus lab/corpus_extra/w4pw-cn-sh-tenders.jsonl (32711 tenders). Thresholds: lab/bench.py, top of file.
