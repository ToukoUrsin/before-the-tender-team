# PROVEN: China (Shanghai): procurement intentions, all sectors, join on the project name

**Idea.** A Chinese public buyer must publish its procurement intention (project name, budget, expected month) at least 30 days before buying; the tender notice of the same buyer reuses the project name.
**Rule.** If a Shanghai buyer publishes a procurement intention, expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Shanghai government procurement portal (政采云), 采购意向公开

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 8227 in the file, 7289 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 55%: 3982 of 7289 (95% interval 53% to 56%) |
| Baseline 1: same organisations, random days away from the signal's own window | 7.9% (organisation level; after the signal: 54%; n=7199) |
| Baseline 2: matched organisations without the signal | 0.1% (139 control organisations) |
| Same organisations, same length of time just before the signal | 1.9% |
| Lift over random days | 6.89 (95% interval 6.35 to 7.48) |
| Lift over matched organisations | 402.27 (95% interval 215.78 to 749.94) |
| Lead time (signal to tender) | median 54.0 days; middle half 38.0 to 80.0; 96% at least 30 days ahead (n=3982) |
| Real tenders in scope | 23131; caught 4092 (18%); missed 19039 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 7289 | 44% (3232) | 14% (3152 of 23131) | 10.08 |
| balanced | 180 | 7289 | 55% (3982) | 18% (4092 of 23131) | 6.89 |
| wide | 365 | 4575 | 58% (2663) | 19% (4459 of 23131) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 7289 scoreable signals (need 30)
- PASS **hit rate**: 55%, 95% interval 53% to 56% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 6.89 (95% interval 6.35 to 7.48) over a baseline of 7.9%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 402.27 (95% interval 215.78 to 749.94) over a baseline of 0.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 54.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-03-05: before 54% (2791 of 5162), after 56% (1191 of 2127)

## Leakage
- Signals with any linked tender: 4211. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 29 (0.7%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-03-05: before 54% (2791 of 5162), after 56% (1191 of 2127). Holds.

## Organisations
- 1768 organisations in the signals, 1535 found as buyers in the corpus (1469 exact name, 1 by name inside name, 65 by key words, 0 by national id); 233 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-03-18: 上海市奉贤区交通建设管理中心, 2025年奉贤区交通设施更新改造工程 |  (JWUEZRBCH292Z6BVIKJGGG==#6). [source](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=jWUEzrBcH292Z6bvIKjGgg%3D%3D)  
  **Predicted** If a Shanghai buyer publishes a procurement intention, expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days. Window closes 2025-09-14.  
  **Happened** 2025-06-06, 80 days later: 上海市奉贤区交通建设管理中心, 2025年奉贤区公路交通设施更新改造工程的竞争性磋商公告. [sh:QT4b5G9hNPFtu6t3EXM63A==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=QT4b5G9hNPFtu6t3EXM63A%3D%3D)
- **Saw** 2025-09-29: 上海市长宁区住宅建设管理中心, 长宁区北新泾等五个街道雨污混接管网改造工程代建管理 |  (XJCOCJGTZAJELEBAGBHARQ==#1). [source](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=xjcocjGtzAjELEBaGBHArQ%3D%3D)  
  **Predicted** If a Shanghai buyer publishes a procurement intention, expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days. Window closes 2026-03-28.  
  **Happened** 2025-10-31, 32 days later: 上海市长宁区住宅建设管理中心, 长宁区北新泾等五个街道雨污混接管网改造工程代建管理服务的公开招标公告. [sh:pNpYSpreGq7SVStnJ64IbQ==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=pNpYSpreGq7SVStnJ64IbQ%3D%3D)
- **Saw** 2025-09-30: 上海市绿化和市容管理局, 驾驶会务服务 |  (BLBYFOC2HL6X+UT30EVRYQ==#1). [source](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=bLByfoc2hL6X%2BUT30eVrYQ%3D%3D)  
  **Predicted** If a Shanghai buyer publishes a procurement intention, expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days. Window closes 2026-03-29.  
  **Happened** 2025-11-07, 38 days later: 上海市绿化和市容管理局, 上海市绿化和市容管理局驾驶会务服务项目的公开招标公告. [sh:+S8q6zGwRw7g7SXmPOk/yw==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=%2BS8q6zGwRw7g7SXmPOk%2Fyw%3D%3D)
- **Saw** 2026-03-05: 复旦大学附属金山医院, 超高档实时四维彩色多普勒超声诊断仪 |  (5QOGBHO8FQTC4TMEWRIFVA==#1). [source](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=5qOGBHO8FQTC4TmewRIFvA%3D%3D)  
  **Predicted** If a Shanghai buyer publishes a procurement intention, expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days. Window closes 2026-09-01.  
  **Happened** 2026-06-26, 113 days later: 复旦大学附属金山医院, 复旦大学附属金山医院超高档实时四维彩色多普勒超声诊断仪采购项目的公开招标公告. [sh:WO+/DDQy2FcVingNZNBDpw==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=WO%2B%2FDDQy2FcVingNZNBDpw%3D%3D)
- **Saw** 2026-03-18: 上海市农业农村委员会, 农业源大气氨和温室气体排放监测评估 |  (NOEVMXOIIKOEUTV6VOR/HG==#1). [source](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=noEVmXOiiKoEutv6vOr%2Fhg%3D%3D)  
  **Predicted** If a Shanghai buyer publishes a procurement intention, expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days. Window closes 2026-09-14.  
  **Happened** 2026-05-11, 54 days later: 上海市农业农村委员会, 农业源大气氨和温室气体排放监测评估的公开招标公告. [sh:/sXuNqOJjGkQ8+tQhe9ntA==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=%2FsXuNqOJjGkQ8%2BtQhe9ntA%3D%3D)

Signals with no tender (false alarms): 2025-03-03 上海市闵行区市容环境卫生管理中心 (KLYJDBHRM3KYBSV7GRXZQ==#1); 2025-03-26 上海市徐汇区住宅发展和征收事务中心 (9CT4C8WCUJDI5GWVZHV9NG==#1); 2026-03-03 上海市司法干部学校 (ZYY913C0V9R/+HHGXCV/PG==#1).
Tenders with no signal (misses): [sh:c2mjUeEB3ybuzbygfYQPvg==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=c2mjUeEB3ybuzbygfYQPvg%3D%3D) 2026-11-28; [sh:sQxS72OWGKWjy/OAU2xxpA==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=sQxS72OWGKWjy%2FOAU2xxpA%3D%3D) 2026-11-28; [sh:3C78BU4vjvxQq8qWaR7EZw==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=3C78BU4vjvxQq8qWaR7EZw%3D%3D) 2026-11-28.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-01 to 2026-11-28; plus lab/corpus_extra/w4pw-cn-sh-tenders.jsonl (32711 tenders). Thresholds: lab/bench.py, top of file.
