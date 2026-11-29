# PROVEN: China (Shanghai): procurement intentions, other, join on the project name

**Idea.** A Chinese public buyer must publish its procurement intention (project name, budget, expected month) at least 30 days before buying; the tender notice of the same buyer reuses the project name.
**Rule.** If a Shanghai buyer publishes a procurement intention, expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Shanghai government procurement portal (政采云), 采购意向公开

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 3404 in the file, 2885 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 48%: 1372 of 2885 (95% interval 46% to 49%) |
| Baseline 1: same organisations, random days away from the signal's own window | 9.3% (organisation level; after the signal: 48%; n=2882) |
| Baseline 2: matched organisations without the signal | 0.1% (219 control organisations) |
| Same organisations, same length of time just before the signal | 1.4% |
| Lift over random days | 5.11 (95% interval 4.53 to 5.76) |
| Lift over matched organisations | 292.02 (95% interval 118.23 to 721.25) |
| Lead time (signal to tender) | median 49.0 days; middle half 37.0 to 69.0; 96% at least 30 days ahead (n=1372) |
| Real tenders in scope | 16436; caught 1495 (9.1%); missed 14941 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 2885 | 41% (1194) | 7.3% (1208 of 16436) | 9.09 |
| balanced | 180 | 2885 | 48% (1372) | 9.1% (1495 of 16436) | 5.11 |
| wide | 365 | 1752 | 51% (885) | 10% (1686 of 16436) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 2885 scoreable signals (need 30)
- PASS **hit rate**: 48%, 95% interval 46% to 49% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 5.11 (95% interval 4.53 to 5.76) over a baseline of 9.3%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 292.02 (95% interval 118.23 to 721.25) over a baseline of 0.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 49.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-03-05: before 47% (961 of 2035), after 48% (411 of 850)

## Leakage
- Signals with any linked tender: 1431. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 15 (1.1%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-03-05: before 47% (961 of 2035), after 48% (411 of 850). Holds.

## Organisations
- 1104 organisations in the signals, 942 found as buyers in the corpus (899 exact name, 1 by name inside name, 42 by key words, 0 by national id); 162 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-03-10: 上海市宝山区小精灵幼儿园, 2025年保育员 |  (LROAWW2GK6IWFMLG6HGKIQ==#1). [source](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=LroAwW2gk6iwfMLG6hGKIQ%3D%3D)  
  **Predicted** If a Shanghai buyer publishes a procurement intention, expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days. Window closes 2025-09-06.  
  **Happened** 2025-04-16, 37 days later: 上海市宝山区小精灵幼儿园, 上海市宝山区小精灵幼儿园保育员服务项目的竞争性磋商公告. [sh:FYSMhbiwoPy1BLlaRo6yBA==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=FYSMhbiwoPy1BLlaRo6yBA%3D%3D)
- **Saw** 2025-03-26: 上海市徐汇区水务管理中心, 2025年市政泵站放江口水质处置项目 |  (IUM2S2ZXAUB3RKV5VP1CBA==#1). [source](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=Ium2S2ZXauB3RKV5Vp1CbA%3D%3D)  
  **Predicted** If a Shanghai buyer publishes a procurement intention, expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days. Window closes 2025-09-22.  
  **Happened** 2025-06-03, 69 days later: 上海市徐汇区水务管理中心, 2025年市政泵站放江口水质处置项目的竞争性磋商公告. [sh:MOkerBOilaa9ysUt/PXk0g==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=MOkerBOilaa9ysUt%2FPXk0g%3D%3D)
- **Saw** 2025-03-28: 嘉定区消防救援支队, 餐饮社会化服务 |  (3QPNYPXXTVHIHCDLXSK0PA==#1). [source](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=3qpNYpxxtVHIHCdlxsk0PA%3D%3D)  
  **Predicted** If a Shanghai buyer publishes a procurement intention, expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days. Window closes 2025-09-24.  
  **Happened** 2025-07-09, 103 days later: 嘉定区消防救援支队, 嘉定支队2025年度餐饮社会化服务的公开招标公告. [sh:rCXi8QgIJnIVh+HfV8XgEA==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=rCXi8QgIJnIVh%2BHfV8XgEA%3D%3D)
- **Saw** 2026-03-19: 上海市奉贤区绿化管理所, 南桥城区绿化养护三标段经费 |  (ESX9W0CEZIDCX5O5N0CNOG==#1). [source](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=Esx9w0cEZIdcX5o5n0CnOg%3D%3D)  
  **Predicted** If a Shanghai buyer publishes a procurement intention, expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days. Window closes 2026-09-15.  
  **Happened** 2026-05-07, 49 days later: 上海市奉贤区绿化管理所（上海市奉贤区公园管理所）, 上海市奉贤区政府采购2026-051—南桥城区绿化养护三标段项目的公开招标公告. [sh:xI9JfGeJ76rx0iJWdjoJ8g==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=xI9JfGeJ76rx0iJWdjoJ8g%3D%3D)
- **Saw** 2026-03-24: 上海金融法院, 特保经费-政府采购 |  (XRKQYDKUCNTXBRAO854ZSG==#1). [source](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=XrkqyDKuCNtXbRaO854ZSg%3D%3D)  
  **Predicted** If a Shanghai buyer publishes a procurement intention, expect a tender notice of the same buyer whose project name repeats the intention's project name (a run of at least 80% of its distinctive core, 6 characters or more) within 180 days. Window closes 2026-09-20.  
  **Happened** 2026-04-24, 31 days later: 上海金融法院, 上海金融法院2026年特保经费项目的竞争性磋商公告. [sh:xfK6tuf9eo2ZWVSq+UFVdw==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=xfK6tuf9eo2ZWVSq%2BUFVdw%3D%3D)

Signals with no tender (false alarms): 2025-03-03 上海市闵行区市容环境卫生管理中心 (KLYJDBHRM3KYBSV7GRXZQ==#1); 2025-03-25 上海市社会保险事业管理中心 (ULQ5R6X0KVRCM3MMDRFVXA==#1); 2026-03-04 上海市马术运动管理中心 (EU9IZK0C30IJOS3+ZCF0MQ==#1).
Tenders with no signal (misses): [sh:3C78BU4vjvxQq8qWaR7EZw==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=3C78BU4vjvxQq8qWaR7EZw%3D%3D) 2026-11-28; [sh:36kn088jPWksz7aDMEmY0w==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=36kn088jPWksz7aDMEmY0w%3D%3D) 2026-11-28; [sh:+sLrk7MAn+NTBooo0Pf1TQ==](https://www.zfcg.sh.gov.cn/site/detail?parentId=137027&articleId=%2BsLrk7MAn%2BNTBooo0Pf1TQ%3D%3D) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-01 to 2026-11-28; plus lab/corpus_extra/w4pw-cn-sh-tenders.jsonl (32711 tenders). Thresholds: lab/bench.py, top of file.
