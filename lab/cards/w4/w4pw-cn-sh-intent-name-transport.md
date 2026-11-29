# PROVEN: China (Shanghai): procurement intentions, transport, join on the project name

**Idea.** A Chinese public buyer must publish its procurement intention (project name, budget, expected month) at least 30 days before buying; the tender notice of the same buyer reuses the project name.
**Rule.** If a Shanghai buyer publishes a procurement intention, expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Shanghai government procurement portal (政采云), 采购意向公开

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 284 in the file, 244 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 48%: 117 of 244 (95% interval 42% to 54%) |
| Baseline 1: same organisations, random days away from the signal's own window | 12% (organisation level; after the signal: 48%; n=244) |
| Baseline 2: matched organisations without the signal | 0.1% (266 control organisations) |
| Same organisations, same length of time just before the signal | 4.6% |
| Lift over random days | 3.90 (95% interval 2.72 to 5.58) |
| Lift over matched organisations | 167.86 (95% interval 16.12 to 1747.68) |
| Lead time (signal to tender) | median 47.0 days; middle half 37.0 to 71.0; 96% at least 30 days ahead (n=117) |
| Real tenders in scope | 4097; caught 137 (3.3%); missed 3960 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 244 | 42% (103) | 2.7% (111 of 4097) | 7.43 |
| balanced | 180 | 244 | 48% (117) | 3.3% (137 of 4097) | 3.90 |
| wide | 365 | 141 | 53% (75) | 3.8% (155 of 4097) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 244 scoreable signals (need 30)
- PASS **hit rate**: 48%, 95% interval 42% to 54% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 3.90 (95% interval 2.72 to 5.58) over a baseline of 12%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 167.86 (95% interval 16.12 to 1747.68) over a baseline of 0.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 47.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-03-05: before 49% (84 of 173), after 46% (33 of 71)

## Leakage
- Signals with any linked tender: 121. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (0.9%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-03-05: before 49% (84 of 173), after 46% (33 of 71). Holds.

## Organisations
- 164 organisations in the signals, 142 found as buyers in the corpus (131 exact name, 1 by name inside name, 10 by key words, 0 by national id); 22 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-03-07: 上海市闵行区江川路街道城市建设管理事务中心, 部分老小区、单位生活垃圾上门收集 |  (RAULKEV19Z9NCBSBXZ5V2A==#1). [source](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=rAUlKeV19z9ncBSBxz5v2A%3D%3D)  
  **Predicted** If a Shanghai buyer publishes a procurement intention, expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days. Window closes 2025-09-03.  
  **Happened** 2025-04-23, 47 days later: 上海市闵行区江川路街道城市建设管理事务中心, 江川路街道城建中心部分老小区、单位生活垃圾上门收集的公开招标公告. [sh:o32E6WgOeOsgzl+3qGXvzQ==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=o32E6WgOeOsgzl%2B3qGXvzQ%3D%3D)
- **Saw** 2025-03-24: 上海市浦东新区张江镇人民政府, 2025年道路交通优化项目 |  (OOFNAK7N+LFXVLCGKAVUWG==#1). [source](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=OofnAK7n%2BLfxvLcgKaVUWg%3D%3D)  
  **Predicted** If a Shanghai buyer publishes a procurement intention, expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days. Window closes 2025-09-20.  
  **Happened** 2025-06-25, 93 days later: 上海市浦东新区张江镇人民政府, 2025年道路交通优化项目的竞争性磋商公告. [sh:IPZu3N7ZV+xHRUo9ef4x0w==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=IPZu3N7ZV%2BxHRUo9ef4x0w%3D%3D)
- **Saw** 2025-09-17: 上海市浦东新区南汇新城镇人民政府, 社区级微型消防站购买服务项目 |  (K+D0APRH8B3N2QI/O1F39W==#1). [source](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=K%2BD0apRH8B3n2qi%2Fo1F39w%3D%3D)  
  **Predicted** If a Shanghai buyer publishes a procurement intention, expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days. Window closes 2026-03-16.  
  **Happened** 2025-10-24, 37 days later: 上海市浦东新区南汇新城镇人民政府, 2025年社区级微型消防站购买服务项目的公开招标公告. [sh:hFJtne5e2MyAKfEaT/fFNg==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=hFJtne5e2MyAKfEaT%2FfFNg%3D%3D)
- **Saw** 2025-09-29: 上海第48届世界技能大赛事务执行局, 2026年大赛准备周套餐销售项目 |  (PPOQYVNU/MOO/GVDKWUCPQ==#1). [source](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=ppoqyvNU%2FmOO%2FgVDKwUcPQ%3D%3D)  
  **Predicted** If a Shanghai buyer publishes a procurement intention, expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days. Window closes 2026-03-28.  
  **Happened** 2025-12-09, 71 days later: 上海第48届世界技能大赛事务执行局, 2026年大赛准备周套餐销售项目的公开招标公告. [sh:D8Vhpg0fBkOuJ8A6WpQt3g==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=D8Vhpg0fBkOuJ8A6WpQt3g%3D%3D)
- **Saw** 2025-09-29: 上海市浦东新区唐镇人民政府, 唐镇特殊管理单元秩序保障辅助服务 |  (WGARV/OK2/NZ6GG5KRP8AG==#1). [source](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=wgaRV%2Fok2%2FNz6Gg5kRP8Ag%3D%3D)  
  **Predicted** If a Shanghai buyer publishes a procurement intention, expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days. Window closes 2026-03-28.  
  **Happened** 2025-10-31, 32 days later: 上海市浦东新区唐镇人民政府, 唐镇特殊管理单元秩序保障辅助服务的竞争性磋商公告. [sh:E5jVeIAE+xZy+BG7Buz7Pw==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=E5jVeIAE%2BxZy%2BBG7Buz7Pw%3D%3D)

Signals with no tender (false alarms): 2025-03-04 上海市浦东新区航务事业发展中心 (4ELE9MDWHJOG+HDA758X9Q==#1); 2025-03-21 上海市浦东新区江镇社区卫生服务中心 (NX1BLU0K2QUOBEHLQNIRTQ==#1); 2026-03-04 上海市宝山区张庙街道泗塘社区卫生服务中心 (JYNNSVNF13V8AINFKBIVMA==#1).
Tenders with no signal (misses): [sh:mgVZbGYxFEaSe72MI3PaxQ==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=mgVZbGYxFEaSe72MI3PaxQ%3D%3D) 2026-11-27; [sh:Vc/vOU4H1FoesdPz1XIsXw==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=Vc%2FvOU4H1FoesdPz1XIsXw%3D%3D) 2026-11-27; [sh:0qlH8VCb0OVsVFg0cd9pcw==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=0qlH8VCb0OVsVFg0cd9pcw%3D%3D) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-01 to 2026-11-28; plus lab/corpus_extra/w4pw-cn-sh-tenders.jsonl (32711 tenders). Thresholds: lab/bench.py, top of file.
