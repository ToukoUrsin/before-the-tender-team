# PROVEN: China (Shanghai): procurement intentions, medical, join on the project name

**Idea.** A Chinese public buyer must publish its procurement intention (project name, budget, expected month) at least 30 days before buying; the tender notice of the same buyer reuses the project name.
**Rule.** If a Shanghai buyer publishes a procurement intention, expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Shanghai government procurement portal (政采云), 采购意向公开

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 227 in the file, 214 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 61%: 131 of 214 (95% interval 55% to 67%) |
| Baseline 1: same organisations, random days away from the signal's own window | 8.1% (organisation level; after the signal: 61%; n=214) |
| Baseline 2: matched organisations without the signal | 0% (213 control organisations) |
| Same organisations, same length of time just before the signal | 5.1% |
| Lift over random days | 7.41 (95% interval 4.68 to 11.71) |
| Lift over matched organisations | 263.00 (95% interval 16.47 to 4199.98) |
| Lead time (signal to tender) | median 77.0 days; middle half 48.5 to 106.5; 98% at least 30 days ahead (n=131) |
| Real tenders in scope | 2877; caught 164 (5.7%); missed 2713 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 214 | 40% (86) | 3.5% (102 of 2877) | 5.72 |
| balanced | 180 | 214 | 61% (131) | 5.7% (164 of 2877) | 7.41 |
| wide | 365 | 124 | 63% (78) | 6.5% (186 of 2877) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 214 scoreable signals (need 30)
- PASS **hit rate**: 61%, 95% interval 55% to 67% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 7.41 (95% interval 4.68 to 11.71) over a baseline of 8.1%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 263.00 (95% interval 16.47 to 4199.98) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 77.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-03-09: before 57% (88 of 155), after 73% (43 of 59)

## Leakage
- Signals with any linked tender: 139. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-03-09: before 57% (88 of 155), after 73% (43 of 59). Holds.

## Organisations
- 97 organisations in the signals, 93 found as buyers in the corpus (91 exact name, 0 by name inside name, 2 by key words, 0 by national id); 4 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-03-03: 上海市虹口区四川北路街道社区卫生服务中心, 彩色多普勒超声诊断仪（具备心脏超声）） |  (GEMUSY+AEZ7U1GFIGWR3DA==#1). [source](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=geMusY%2BaEz7U1gfiGwR3DA%3D%3D)  
  **Predicted** If a Shanghai buyer publishes a procurement intention, expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days. Window closes 2025-08-30.  
  **Happened** 2025-06-17, 106 days later: 上海市虹口区四川北路街道社区卫生服务中心, 彩色多普勒超声诊断仪（具备心脏超声）的公开招标公告. [sh:DbT7nxjORWZqvJveO5SMvg==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=DbT7nxjORWZqvJveO5SMvg%3D%3D)
- **Saw** 2025-09-22: 上海市公共卫生临床中心, 公卫中心场景类开办费1 |  (1D9SWVWTWW0EFRCRSEEVOA==#1). [source](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=1d9SwVwTWw0EFRCrsEEVoA%3D%3D)  
  **Predicted** If a Shanghai buyer publishes a procurement intention, expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days. Window closes 2026-03-21.  
  **Happened** 2025-12-08, 77 days later: 上海市公共卫生临床中心, 公卫中心场景类开办费6的公开招标公告. [sh:sqDvIF2vDHqucVw3rADkIg==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=sqDvIF2vDHqucVw3rADkIg%3D%3D)
- **Saw** 2026-03-09: 上海市同仁医院, 上海市同仁医院PET-CT维保 |  (MSSRJMSRH/TW6YWTLEHFDA==#1). [source](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=MssrJMsRh%2FTw6ywtLEHfdA%3D%3D)  
  **Predicted** If a Shanghai buyer publishes a procurement intention, expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days. Window closes 2026-09-05.  
  **Happened** 2026-04-14, 36 days later: 上海市同仁医院, 上海市同仁医院PET-CT维保的公开招标公告. [sh:aTXK3fy7o3WUWPcr3kpDZg==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=aTXK3fy7o3WUWPcr3kpDZg%3D%3D)
- **Saw** 2026-03-10: 上海市闵行区浦江社区卫生服务中心, 高端彩色多普勒超声诊断仪 |  (SGPYJREJPHOVWQU5NUFLKW==#1). [source](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=sGPyjrEJPhOVWqU5NUflkw%3D%3D)  
  **Predicted** If a Shanghai buyer publishes a procurement intention, expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days. Window closes 2026-09-06.  
  **Happened** 2026-04-27, 48 days later: 上海市闵行区浦江社区卫生服务中心, 高端彩色多普勒超声诊断仪的公开招标公告. [sh:hS9IFGrJGrNYH5ZDtkvBJg==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=hS9IFGrJGrNYH5ZDtkvBJg%3D%3D)
- **Saw** 2026-03-24: 上海市黄浦区五里桥街道社区卫生服务中心, 血液透析机及配套设备 |  (LZ0ZVFXWMGTEVFYMRJRHJW==#1). [source](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=lZ0zvfXWMgTevfYMRJrhjw%3D%3D)  
  **Predicted** If a Shanghai buyer publishes a procurement intention, expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days. Window closes 2026-09-20.  
  **Happened** 2026-08-06, 135 days later: 上海市黄浦区五里桥街道社区卫生服务中心, 2026年五里桥街道社区卫生服务中心血液透析机及配套设备采购的公开招标公告. [sh:fshvaZbNSUaQK1cBix9hUg==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=fshvaZbNSUaQK1cBix9hUg%3D%3D)

Signals with no tender (false alarms): 2025-03-03 上海市徐汇区牙病防治所 (VSY7CXZQAXC1QZFMIO92WW==#1); 2025-03-25 上海市东方医院 (R3PSBJK/JX7FFCYCE2SPMA==#1); 2026-03-03 上海中医药大学附属龙华医院 (XYHJBHIP+5QCO+MN5PIZLW==#1).
Tenders with no signal (misses): [sh:36kn088jPWksz7aDMEmY0w==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=36kn088jPWksz7aDMEmY0w%3D%3D) 2026-11-28; [sh:HiQAUDlELC+4EqRtoBTqMw==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=HiQAUDlELC%2B4EqRtoBTqMw%3D%3D) 2026-11-27; [sh:jUTskxhkyrrIuT4Xj3lWTw==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=jUTskxhkyrrIuT4Xj3lWTw%3D%3D) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-01 to 2026-11-28; plus lab/corpus_extra/w4pw-cn-sh-tenders.jsonl (32711 tenders). Thresholds: lab/bench.py, top of file.
