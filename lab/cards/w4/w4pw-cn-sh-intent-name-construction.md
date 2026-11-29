# PROVEN: China (Shanghai): procurement intentions, construction, join on the project name

**Idea.** A Chinese public buyer must publish its procurement intention (project name, budget, expected month) at least 30 days before buying; the tender notice of the same buyer reuses the project name.
**Rule.** If a Shanghai buyer publishes a procurement intention, expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Shanghai government procurement portal (政采云), 采购意向公开

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 2791 in the file, 2568 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 60%: 1530 of 2568 (95% interval 58% to 61%) |
| Baseline 1: same organisations, random days away from the signal's own window | 4.8% (organisation level; after the signal: 60%; n=2567) |
| Baseline 2: matched organisations without the signal | 0.1% (208 control organisations) |
| Same organisations, same length of time just before the signal | 1.7% |
| Lift over random days | 12.49 (95% interval 10.48 to 14.89) |
| Lift over matched organisations | 437.29 (95% interval 153.42 to 1246.41) |
| Lead time (signal to tender) | median 54.0 days; middle half 38.0 to 84.0; 96% at least 30 days ahead (n=1530) |
| Real tenders in scope | 16376; caught 1421 (8.7%); missed 14955 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 2568 | 47% (1219) | 6.7% (1091 of 16376) | 13.58 |
| balanced | 180 | 2568 | 60% (1530) | 8.7% (1421 of 16376) | 12.49 |
| wide | 365 | 1735 | 62% (1084) | 9.3% (1528 of 16376) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 2568 scoreable signals (need 30)
- PASS **hit rate**: 60%, 95% interval 58% to 61% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 12.49 (95% interval 10.48 to 14.89) over a baseline of 4.8%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 437.29 (95% interval 153.42 to 1246.41) over a baseline of 0.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 54.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-03-04: before 59% (1075 of 1818), after 61% (455 of 750)

## Leakage
- Signals with any linked tender: 1624. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 6 (0.4%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-03-04: before 59% (1075 of 1818), after 61% (455 of 750). Holds.

## Organisations
- 758 organisations in the signals, 704 found as buyers in the corpus (673 exact name, 1 by name inside name, 30 by key words, 0 by national id); 54 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-03-10: 上海市公安局杨浦分局, 杨浦分局所属单位非机动车棚安全改造项目 |  (PES4PLF0IENYCQBBE19MOG==#1). [source](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=Pes4pLf0IeNYcqBBE19mog%3D%3D)  
  **Predicted** If a Shanghai buyer publishes a procurement intention, expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days. Window closes 2025-09-06.  
  **Happened** 2025-04-17, 38 days later: 上海市公安局杨浦分局, 杨浦分局所属单位非机动车棚安全改造项目的竞争性磋商公告. [sh:CI/I/8OWkz108vj2pmDOSw==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=CI%2FI%2F8OWkz108vj2pmDOSw%3D%3D)
- **Saw** 2025-03-21: 上海市杨浦区教育基建中心, 上海市杨浦区白城路幼儿园室外总体修缮工程 |  (PSKQBMZR3NP2QUPUTDIGAG==#1). [source](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=PsKqBMzR3np2QUpUtdIgag%3D%3D)  
  **Predicted** If a Shanghai buyer publishes a procurement intention, expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days. Window closes 2025-09-17.  
  **Happened** 2025-06-13, 84 days later: 上海市杨浦区教育基建中心, 上海市杨浦区白城路幼儿园室外总体修缮工程的竞争性磋商公告. [sh:hKJaC0LvK/EFyz3i8xeAng==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=hKJaC0LvK%2FEFyz3i8xeAng%3D%3D)
- **Saw** 2025-09-18: 上海市闵行区江川路街道办事处, 沪闵路凤庆路口袋公园建设项目 |  (3MO+KQQNCELONEJJMC0QA==#1). [source](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=%2F3Mo%2BKqQnCeLonEjjMc0QA%3D%3D)  
  **Predicted** If a Shanghai buyer publishes a procurement intention, expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days. Window closes 2026-03-17.  
  **Happened** 2025-11-11, 54 days later: 上海市闵行区江川路街道办事处, 沪闵路凤庆路口袋公园改造工程的竞争性磋商公告. [sh:mbR4Dj9pvanr7cLMMqaURA==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=mbR4Dj9pvanr7cLMMqaURA%3D%3D)
- **Saw** 2025-09-29: 上海市长宁区住宅建设管理中心, 长宁区新泾镇北片区雨污混接管网改造工程代建管理 |  (YW/LNA/5T2DHGQOLXMGZIA==#1). [source](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=yW%2FlNa%2F5t2dHgqOLXmgzIA%3D%3D)  
  **Predicted** If a Shanghai buyer publishes a procurement intention, expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days. Window closes 2026-03-28.  
  **Happened** 2025-10-31, 32 days later: 上海市长宁区住宅建设管理中心, 长宁区新泾镇北片区雨污混接管网改造工程代建管理的公开招标公告. [sh:NEr1PfMVHoQMMl47umrutg==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=NEr1PfMVHoQMMl47umrutg%3D%3D)
- **Saw** 2026-03-13: 上海市就业促进中心, 杨浦实训基地公共场所安全维修工程 |  (4PKSDHDWWKOE3ISTI64MPA==#1). [source](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=4PkSDHDwWKOE3istI64MPA%3D%3D)  
  **Predicted** If a Shanghai buyer publishes a procurement intention, expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days. Window closes 2026-09-09.  
  **Happened** 2026-07-03, 112 days later: 上海市就业促进中心, 杨浦实训基地公共场所安全维修工程的竞争性磋商公告. [sh:Ex7j+ASQ/y2ABqqIu+xsBw==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=Ex7j%2BASQ%2Fy2ABqqIu%2BxsBw%3D%3D)

Signals with no tender (false alarms): 2025-03-03 上海市浦东新区祝桥镇人民政府 (AFR7ATMF/CR7JRWPFITVW==#1); 2025-03-28 上海市莘庄工业区管理委员会 (4EN0EW2F2PPCFQSVYZ7QMW==#1); 2025-09-30 上海市杨浦区民兵管理保障中心 (F3G28DPABGVG1DT3K9U7NA==#1).
Tenders with no signal (misses): [sh:c2mjUeEB3ybuzbygfYQPvg==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=c2mjUeEB3ybuzbygfYQPvg%3D%3D) 2026-11-28; [sh:sQxS72OWGKWjy/OAU2xxpA==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=sQxS72OWGKWjy%2FOAU2xxpA%3D%3D) 2026-11-28; [sh:4BUCYRM+6stpXlyokWD2Ag==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=4BUCYRM%2B6stpXlyokWD2Ag%3D%3D) 2026-11-28.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-01 to 2026-11-28; plus lab/corpus_extra/w4pw-cn-sh-tenders.jsonl (32711 tenders). Thresholds: lab/bench.py, top of file.
