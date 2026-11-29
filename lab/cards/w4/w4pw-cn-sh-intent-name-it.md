# PROVEN: China (Shanghai): procurement intentions, it, join on the project name

**Idea.** A Chinese public buyer must publish its procurement intention (project name, budget, expected month) at least 30 days before buying; the tender notice of the same buyer reuses the project name.
**Rule.** If a Shanghai buyer publishes a procurement intention, expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Shanghai government procurement portal (政采云), 采购意向公开

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 1319 in the file, 1197 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 59%: 709 of 1197 (95% interval 56% to 62%) |
| Baseline 1: same organisations, random days away from the signal's own window | 11% (organisation level; after the signal: 59%; n=1197) |
| Baseline 2: matched organisations without the signal | 0.1% (265 control organisations) |
| Same organisations, same length of time just before the signal | 2.7% |
| Lift over random days | 5.49 (95% interval 4.63 to 6.50) |
| Lift over matched organisations | 337.86 (95% interval 87.40 to 1306.08) |
| Lead time (signal to tender) | median 63.0 days; middle half 42.0 to 89.0; 96% at least 30 days ahead (n=709) |
| Real tenders in scope | 11370; caught 805 (7.1%); missed 10565 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 1197 | 45% (536) | 5.1% (580 of 11370) | 7.39 |
| balanced | 180 | 1197 | 59% (709) | 7.1% (805 of 11370) | 5.49 |
| wide | 365 | 739 | 65% (479) | 8.2% (931 of 11370) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1197 scoreable signals (need 30)
- PASS **hit rate**: 59%, 95% interval 56% to 62% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 5.49 (95% interval 4.63 to 6.50) over a baseline of 11%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 337.86 (95% interval 87.40 to 1306.08) over a baseline of 0.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 63.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-03-05: before 59% (497 of 847), after 61% (212 of 350)

## Leakage
- Signals with any linked tender: 770. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 7 (1.0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-03-05: before 59% (497 of 847), after 61% (212 of 350). Holds.

## Organisations
- 523 organisations in the signals, 451 found as buyers in the corpus (431 exact name, 0 by name inside name, 20 by key words, 0 by national id); 72 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-03-17: 上海市长宁区数据发展中心, 2025年长宁区电子政务外网重要硬件设备质保及服务项目 |  (LG7UR3O81EU2MIT+HEEOBQ==#1). [source](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=lg7UR3O81Eu2mIt%2BhEeOBQ%3D%3D)  
  **Predicted** If a Shanghai buyer publishes a procurement intention, expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days. Window closes 2025-09-13.  
  **Happened** 2025-05-19, 63 days later: 上海市长宁区数据发展中心, 2025年长宁区电子政务外网重要硬件设备质保及增补服务的竞争性磋商公告. [sh:UIitDwnaE+pWnaoDkAqtng==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=UIitDwnaE%2BpWnaoDkAqtng%3D%3D)
- **Saw** 2025-03-20: 中共上海市委网络安全和信息化委员会办公室, 开幕式、系列论坛、网络安全展览、优秀评选、知识竞赛、主题日等特色活动 |  (SGWJKNEOMVFLH5OAACLF1W==#1). [source](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=SGwJkNEOMvflH5oaaclF1w%3D%3D)  
  **Predicted** If a Shanghai buyer publishes a procurement intention, expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days. Window closes 2025-09-16.  
  **Happened** 2025-06-17, 89 days later: 中共上海市委网络安全和信息化委员会办公室, 开幕式、系列论坛、网络安全展览、优秀评选、知识竞赛、主题日等特色活动的竞争性磋商公告. [sh:JthQ8DyGMeKZ4OS/KATwcg==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=JthQ8DyGMeKZ4OS%2FKATwcg%3D%3D)
- **Saw** 2025-09-10: 上海市闵行区大数据中心, 闵行区基础软件统一运维服务 |  (FQMBDEEAFPS+YVTAKJKWGG==#1). [source](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=fqMBdEeafPS%2ByvtaKJKwGg%3D%3D)  
  **Predicted** If a Shanghai buyer publishes a procurement intention, expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days. Window closes 2026-03-09.  
  **Happened** 2025-10-13, 33 days later: 上海市闵行区大数据中心, 闵行区基础软件统一运维服务的公开招标公告. [sh:7fuqKy6WEE2LsIyltOwOpg==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=7fuqKy6WEE2LsIyltOwOpg%3D%3D)
- **Saw** 2026-03-04: 上海市闵行区古美路街道城市运行管理中心, 数智古美综合管理平台建设项目 |  (YXCSQXXXI1MHQBABM+OFYQ==#1). [source](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=YXcsqxxxI1MhQbabM%2BOFYQ%3D%3D)  
  **Predicted** If a Shanghai buyer publishes a procurement intention, expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days. Window closes 2026-08-31.  
  **Happened** 2026-04-15, 42 days later: 上海市闵行区古美路街道城市运行管理中心, 数智古美综合管理平台建设项目的公开招标公告. [sh:d6sOhQxByR/241DtYvoxMQ==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=d6sOhQxByR%2F241DtYvoxMQ%3D%3D)
- **Saw** 2026-03-16: 上海市科技创新服务中心（上海市科技成果档案资料馆）, 应用软件 |  (+/DC5LAD5FT4YMIFQT634G==#1). [source](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=%2B%2FdC5lAd5Ft4ymiFqT634g%3D%3D)  
  **Predicted** If a Shanghai buyer publishes a procurement intention, expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days. Window closes 2026-09-12.  
  **Happened** 2026-07-16, 122 days later: 上海市科技创新服务中心（上海市科技成果档案资料馆）, “上海市‘AI+科技政务’一体化服务子系统”应用软件开发的竞争性磋商公告. [sh:r3TTzfieMnwzvL33y5ctXA==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=r3TTzfieMnwzvL33y5ctXA%3D%3D)

Signals with no tender (false alarms): 2025-03-03 上海海事大学 (5I+TZQW3ISHJCT6X1XOO6G==#1); 2025-03-24 上海市教师教育学院（上海市教育委员会教学研究室） (PHONOZI4E1FAY1HTR1SJRG==#1); 2026-03-03 中国共产党第一次全国代表大会纪念馆 (KKDLMPFCT+W3EWQWR+AOZG==#1).
Tenders with no signal (misses): [sh:36kn088jPWksz7aDMEmY0w==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=36kn088jPWksz7aDMEmY0w%3D%3D) 2026-11-28; [sh:4BUCYRM+6stpXlyokWD2Ag==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=4BUCYRM%2B6stpXlyokWD2Ag%3D%3D) 2026-11-28; [sh:eTDe9skD2tE4wX8GgdM+JA==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=eTDe9skD2tE4wX8GgdM%2BJA%3D%3D) 2026-11-28.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-01 to 2026-11-28; plus lab/corpus_extra/w4pw-cn-sh-tenders.jsonl (32711 tenders). Thresholds: lab/bench.py, top of file.
