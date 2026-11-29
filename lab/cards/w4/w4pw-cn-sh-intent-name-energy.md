# PARTIAL: China (Shanghai): procurement intentions, energy, join on the project name

**Idea.** A Chinese public buyer must publish its procurement intention (project name, budget, expected month) at least 30 days before buying; the tender notice of the same buyer reuses the project name.
**Rule.** If a Shanghai buyer publishes a procurement intention, expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Shanghai government procurement portal (政采云), 采购意向公开

**Verdict: PARTIAL.** fails: enough signals (29 scoreable signals (need 30))

| | |
|---|---|
| Signals | 36 in the file, 29 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 62%: 18 of 29 (95% interval 44% to 77%) |
| Baseline 1: same organisations, random days away from the signal's own window | 0.9% (organisation level; after the signal: 62%; n=29) |
| Baseline 2: matched organisations without the signal | 0% (111 control organisations) |
| Same organisations, same length of time just before the signal | 0% |
| Lift over random days | 24.67 (95% interval 2.59 to 234.61) |
| Lift over matched organisations | 37.00 (95% interval 2.33 to 586.41) |
| Lead time (signal to tender) | median 39.5 days; middle half 33.8 to 82.0; 100% at least 30 days ahead (n=18) |
| Real tenders in scope | 1470; caught 18 (1.2%); missed 1452 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 29 | 48% (14) | 0.9% (13 of 1470) | 9.99 |
| balanced | 180 | 29 | 62% (18) | 1.2% (18 of 1470) | 24.67 |
| wide | 365 | 20 | 65% (13) | 1.3% (19 of 1470) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 29 scoreable signals (need 30)
- PASS **hit rate**: 62%, 95% interval 44% to 77% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 24.67 (95% interval 2.59 to 234.61) over a baseline of 0.9%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 37.00 (95% interval 2.33 to 586.41) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 39.5 days (need 30)
- PASS **holds after the cut date**: cut 2025-09-29: before 67% (12 of 18), after 55% (6 of 11)

## Leakage
- Signals with any linked tender: 18. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-09-29: before 67% (12 of 18), after 55% (6 of 11). Holds.

## Organisations
- 30 organisations in the signals, 28 found as buyers in the corpus (27 exact name, 0 by name inside name, 1 by key words, 0 by national id); 2 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-03-24: 上海市青浦监狱, 变电所增容设备采购购置费 |  (VEFG9WUJUV+ULETWF0QUUA==#1). [source](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=VEfg9WUJuv%2BUletwf0QUuA%3D%3D)  
  **Predicted** If a Shanghai buyer publishes a procurement intention, expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days. Window closes 2025-09-20.  
  **Happened** 2025-07-24, 122 days later: 上海市青浦监狱, 变电所增容设备采购 的公开招标公告. [sh:ziXej1hAL149NWfTVCj6EQ==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=ziXej1hAL149NWfTVCj6EQ%3D%3D)
- **Saw** 2025-03-28: 上海市浦东新区商务委员会, 新场粮库西侧电力管线搬迁项目 |  (BF0+0NQ12DWHOLBAMA3SHG==#1). [source](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=BF0%2B0nq12DWHoLBAma3shg%3D%3D)  
  **Predicted** If a Shanghai buyer publishes a procurement intention, expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days. Window closes 2025-09-24.  
  **Happened** 2025-04-28, 31 days later: 上海市浦东新区商务委员会（本部）, 新场粮库西侧电力管线搬迁项目的公开招标公告. [sh:7jjnWZyTKukPIq7Dr3cu+w==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=7jjnWZyTKukPIq7Dr3cu%2Bw%3D%3D)
- **Saw** 2025-09-18: 上海市闵行区七宝镇城市运行管理中心, 七宝镇电动自行车地面车棚加装自动报警灭火装置 |  (LNEN1EUCKS0PLFF/R4QUIA==#1). [source](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=lNen1euckS0pLFF%2Fr4QUIA%3D%3D)  
  **Predicted** If a Shanghai buyer publishes a procurement intention, expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days. Window closes 2026-03-17.  
  **Happened** 2025-10-21, 33 days later: 上海市闵行区七宝镇城市运行管理中心, 七宝镇电动自行车地面车棚加装自动报警灭火装置的公开招标公告. [sh:lYhwAsDwO3qXsGu/z/6tQQ==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=lYhwAsDwO3qXsGu%2Fz%2F6tQQ%3D%3D)
- **Saw** 2026-03-16: 上海市闵行区排水管理所, 2026年宝秀雨水泵站电力设备更换项目 |  (9U3AQ/+N4AGVVC1GTI2WAQ==#1). [source](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=9u3AQ%2F%2Bn4AGvVC1gti2WAQ%3D%3D)  
  **Predicted** If a Shanghai buyer publishes a procurement intention, expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days. Window closes 2026-09-12.  
  **Happened** 2026-05-28, 73 days later: 上海市闵行区排水管理所, 2026年宝秀雨水泵站电力设备更换项目的公开招标公告. [sh:fJRtwAxIJT5JRfUWI2l1tg==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=fJRtwAxIJT5JRfUWI2l1tg%3D%3D)
- **Saw** 2026-03-30: 上海市体育场馆设施管理中心, 仙霞网球中心配电设备更换采购 |  (5NIKV3CXDYJR7VXMY75IZG==#1). [source](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=5NiKv3CxDYJR7vxMY75iZg%3D%3D)  
  **Predicted** If a Shanghai buyer publishes a procurement intention, expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days. Window closes 2026-09-26.  
  **Happened** 2026-05-08, 39 days later: 上海市体育场馆设施管理中心, 仙霞网球中心配电设备更换采购的公开招标公告. [sh:/DTJqzI4TMHsjKFaC9jYPg==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=%2FDTJqzI4TMHsjKFaC9jYPg%3D%3D)

Signals with no tender (false alarms): 2025-03-14 上海市崇明区生态环境局 (8PY1UTM28DCCCS3QMNABDA==#1); 2025-03-25 上海市东方医院 (F7TLC7TLOHBY0ELH00LING==#1); 2025-09-30 上海市绿化和市容管理局 (HNPE+USQ+IVVWB1R+/I9JA==#1).
Tenders with no signal (misses): [sh:8IMDLW568DQTlFmsu8euJw==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=8IMDLW568DQTlFmsu8euJw%3D%3D) 2026-11-27; [sh:mgVZbGYxFEaSe72MI3PaxQ==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=mgVZbGYxFEaSe72MI3PaxQ%3D%3D) 2026-11-27; [sh:4eGJvKOg5XPRI1VGBb3krg==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=4eGJvKOg5XPRI1VGBb3krg%3D%3D) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-01 to 2026-11-28; plus lab/corpus_extra/w4pw-cn-sh-tenders.jsonl (32711 tenders). Thresholds: lab/bench.py, top of file.
