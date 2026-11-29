# PROVEN: China (Shanghai): procurement intentions, tender expected around the stated month (预计采购时间)

**Idea.** A Chinese public buyer must publish its procurement intention (project name, budget, expected month) at least 30 days before buying; the tender notice of the same buyer reuses the project name.
**Rule.** If a Shanghai buyer publishes a procurement intention with an expected purchase month, expect the tender notice of the same buyer repeating the project name between 1 month before and 2 months after the first day of that month.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Shanghai government procurement portal (政采云), 采购意向公开

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 8227 in the file, 7249 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 41%: 2946 of 7249 (95% interval 40% to 42%) |
| Baseline 1: same organisations, random days away from the signal's own window | 3.8% (organisation level; after the signal: 41%; n=7249) |
| Baseline 2: matched organisations without the signal | 0.1% (139 control organisations) |
| Same organisations, same length of time just before the signal | 0.8% |
| Lift over random days | 10.61 (95% interval 9.42 to 11.95) |
| Lift over matched organisations | 555.94 (95% interval 237.26 to 1302.68) |
| Lead time (signal to tender) | median 45.0 days; middle half 35.0 to 62.0; 95% at least 30 days ahead (n=2946) |
| Real tenders in scope | 23131; caught 2852 (12%); missed 20279 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how far from the stated month the tender may come
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | [-1, 31] | 7269 | 20% (1468) | 6.0% (1390 of 23131) | 7.77 |
| balanced | 61 | 7249 | 41% (2946) | 12% (2852 of 23131) | 10.61 |
| wide | [-62, 123] | 7201 | 53% (3839) | 17% (3850 of 23131) | 8.40 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 7249 scoreable signals (need 30)
- PASS **hit rate**: 41%, 95% interval 40% to 42% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 10.61 (95% interval 9.42 to 11.95) over a baseline of 3.8%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 555.94 (95% interval 237.26 to 1302.68) over a baseline of 0.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 45.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-03-05: before 41% (2133 of 5147), after 39% (813 of 2102)

## Leakage
- Signals with any linked tender: 3875. Tender on or before the signal (and none after): 9. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 26 (0.9%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-03-05: before 41% (2133 of 5147), after 39% (813 of 2102). Holds.

## Organisations
- 1768 organisations in the signals, 1535 found as buyers in the corpus (1469 exact name, 1 by name inside name, 65 by key words, 0 by national id); 233 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-03-14: 上海市崇明区新海镇人民政府, 新海镇镇级河道社会化养护 |  (PJUFVGPTOYAS1QKVNYN2VW==#1). [source](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=pJuFVGptOYas1qkvNyN2vw%3D%3D)  
  **Predicted** If a Shanghai buyer publishes a procurement intention with an expected purchase month, expect the tender notice of the same buyer repeating the project name between 1 month before and 2 months after the first day of that month. Window closes 2025-06-01.  
  **Happened** 2025-05-15, 62 days later: 上海市崇明区新海镇人民政府, 新海镇镇级河道社会化养护的公开招标公告. [sh:VTDpysY5OBDYRfWGxWDgxA==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=VTDpysY5OBDYRfWGxWDgxA%3D%3D)
- **Saw** 2025-09-22: 上海市公共卫生临床中心, 公卫中心开办费场景类2 |  (DIGEVU7JK45MM1ZYPRYNMA==#1). [source](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=DIgEVu7Jk45MM1zYpRynmA%3D%3D)  
  **Predicted** If a Shanghai buyer publishes a procurement intention with an expected purchase month, expect the tender notice of the same buyer repeating the project name between 1 month before and 2 months after the first day of that month. Window closes 2026-01-01.  
  **Happened** 2025-12-08, 77 days later: 上海市公共卫生临床中心, 公卫中心开办费场景类2的公开招标公告. [sh:mM5CTQQO9u0BLQYHJtXoxg==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=mM5CTQQO9u0BLQYHJtXoxg%3D%3D)
- **Saw** 2026-03-04: 上海市浦东新区市场监督管理局, 窗口受理辅助性服务 |  (UKQILBMDLXFVRJT1LG1UHW==#1). [source](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=uKqILBmdlXFvRJT1lg1uhw%3D%3D)  
  **Predicted** If a Shanghai buyer publishes a procurement intention with an expected purchase month, expect the tender notice of the same buyer repeating the project name between 1 month before and 2 months after the first day of that month. Window closes 2026-06-01.  
  **Happened** 2026-04-04, 31 days later: 上海市浦东新区市场监督管理局, 窗口受理辅助性服务的公开招标公告. [sh:fpBA1xtH+fHcgaSBiKnDTg==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=fpBA1xtH%2BfHcgaSBiKnDTg%3D%3D)
- **Saw** 2026-03-09: 上海市闵行区莘庄镇人民政府, 莘庄镇商务区招商引资与园区管理公共服务项目 |  (MGPZWOCABSCFT5UED4K1FA==#1). [source](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=MGpzWOCabSCfT5uED4K1FA%3D%3D)  
  **Predicted** If a Shanghai buyer publishes a procurement intention with an expected purchase month, expect the tender notice of the same buyer repeating the project name between 1 month before and 2 months after the first day of that month. Window closes 2026-06-01.  
  **Happened** 2026-04-23, 45 days later: 上海市闵行区莘庄镇人民政府, 莘庄镇商务区招商引资与园区管理公共服务项目的公开招标公告. [sh:Yar+gRM87lN61hroDNoA+Q==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=Yar%2BgRM87lN61hroDNoA%2BQ%3D%3D)
- **Saw** 2026-03-23: 上海市普陀区体育局, 上海苏州河城市龙舟邀请赛 |  (A6P5VIQTJ7AN8AOIYG/VZQ==#1). [source](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=A6p5ViqTJ7An8aoIyG%2FvZQ%3D%3D)  
  **Predicted** If a Shanghai buyer publishes a procurement intention with an expected purchase month, expect the tender notice of the same buyer repeating the project name between 1 month before and 2 months after the first day of that month. Window closes 2026-06-01.  
  **Happened** 2026-04-27, 35 days later: 上海市普陀区体育局（机关）, 上海苏州河城市龙舟邀请赛的公开招标公告. [sh:y4ssu4iQEbwC2/lWUpuOJg==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=y4ssu4iQEbwC2%2FlWUpuOJg%3D%3D)

Signals with no tender (false alarms): 2025-03-03 上海市闵行区市容环境卫生管理中心 (KLYJDBHRM3KYBSV7GRXZQ==#1); 2025-03-25 上海市松江区机关事务管理局（本级） (TA1AJNLKSUSKNZ9BADVSAQ==#1); 2026-03-04 上海市职业技能鉴定中心 (PXXCZHXBATB+1U+81/DA8A==#1).
Tenders with no signal (misses): [sh:c2mjUeEB3ybuzbygfYQPvg==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=c2mjUeEB3ybuzbygfYQPvg%3D%3D) 2026-11-28; [sh:sQxS72OWGKWjy/OAU2xxpA==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=sQxS72OWGKWjy%2FOAU2xxpA%3D%3D) 2026-11-28; [sh:3C78BU4vjvxQq8qWaR7EZw==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=3C78BU4vjvxQq8qWaR7EZw%3D%3D) 2026-11-28.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-01 to 2026-11-28; plus lab/corpus_extra/w4pw-cn-sh-tenders.jsonl (32711 tenders). Thresholds: lab/bench.py, top of file.
