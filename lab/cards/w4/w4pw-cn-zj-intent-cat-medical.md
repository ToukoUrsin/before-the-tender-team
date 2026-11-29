# PROVEN: China (Zhejiang): procurement intentions, medical, join on project name or catalogue item

**Idea.** A Chinese public buyer must publish its procurement intention (project name, budget, expected month) at least 30 days before buying; the tender notice of the same buyer reuses the project name.
**Rule.** If a Zhejiang buyer publishes a procurement intention, expect a tender notice of the same buyer that repeats the intention's project name or carries the same 采购品目 (catalogue item) within 180 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Zhejiang government procurement portal (政采云), 采购意向公开

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 9311 in the file, 8182 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 59%: 4804 of 8182 (95% interval 58% to 60%) |
| Baseline 1: same organisations, random days away from the signal's own window | 34% (organisation level; after the signal: 59%; n=7996) |
| Baseline 2: matched organisations without the signal | 0.2% (378 control organisations) |
| Same organisations, same length of time just before the signal | 36% |
| Lift over random days | 1.73 (95% interval 1.67 to 1.80) |
| Lift over matched organisations | 326.84 (95% interval 196.05 to 544.86) |
| Lead time (signal to tender) | median 63.0 days; middle half 34.0 to 112.0; 80% at least 30 days ahead (n=4804) |
| Real tenders in scope | 25238; caught 5582 (22%); missed 19656 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 9130 | 39% (3530) | 15% (3680 of 25238) | 1.56 |
| balanced | 180 | 8182 | 59% (4804) | 22% (5582 of 25238) | 1.73 |
| wide | 365 | 5399 | 74% (3969) | 27% (6790 of 25238) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 8182 scoreable signals (need 30)
- PASS **hit rate**: 59%, 95% interval 58% to 60% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 1.73 (95% interval 1.67 to 1.80) over a baseline of 34%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 326.84 (95% interval 196.05 to 544.86) over a baseline of 0.2%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 63.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-01-15: before 60% (3423 of 5740), after 57% (1381 of 2442)

## Leakage
- Signals with any linked tender: 6553. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 241 (5.0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-01-15: before 60% (3423 of 5740), after 57% (1381 of 2442). Holds.

## Organisations
- 1098 organisations in the signals, 1008 found as buyers in the corpus (997 exact name, 0 by name inside name, 11 by key words, 0 by national id); 90 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-08-05: 余姚市第四人民医院, 各类病床、抢救车设备一批 | A02329900其他医疗设备 (EI4RSIXCH/FTPLVJBGGL0G==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=Ei4rSIXCh%2FfTPlvjBggL0g%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention, expect a tender notice of the same buyer that repeats the intention's project name or carries the same 采购品目 (catalogue item) within 180 days. Window closes 2026-02-01.  
  **Happened** 2025-12-31, 148 days later: 余姚市第四人民医院, 关于余姚市第四人民医院呼吸机等急救设备、监护仪设备采购项目的公开招标公告[余姚市建筑工程咨询有限公司]. [zj:RwXAKJtVHf5itrei/CTMzg==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=RwXAKJtVHf5itrei%2FCTMzg%3D%3D)
- **Saw** 2025-09-09: 杭州市第一人民医院, 无创射频治疗仪（原名称为热玛吉） | A02320800物理治疗、康复及体育治疗仪器设备 (TTKHSCCRBDVH+RZXCFEZDW==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=TtKhScCRbdvH%2BrzXcFEzdw%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention, expect a tender notice of the same buyer that repeats the intention's project name or carries the same 采购品目 (catalogue item) within 180 days. Window closes 2026-03-08.  
  **Happened** 2025-11-11, 63 days later: 杭州市第一人民医院, 关于2025年杭州市医疗设备政府采购公开招标项目（第二百九十七期）的公开招标公告[杭州市卫生健康事业发展中心]. [zj:E7yQ2CkxcUgQ4cuX1p/YOQ==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=E7yQ2CkxcUgQ4cuX1p%2FYOQ%3D%3D)
- **Saw** 2025-09-10: 余姚市第四人民医院, 妇产科设备一批 | A02329900其他医疗设备 (XZWSWGQYZ5ZD7DSCGVZZOW==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=xzWsWgQyZ5ZD7DSCGvZZOw%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention, expect a tender notice of the same buyer that repeats the intention's project name or carries the same 采购品目 (catalogue item) within 180 days. Window closes 2026-03-09.  
  **Happened** 2025-12-31, 112 days later: 余姚市第四人民医院, 关于余姚市第四人民医院呼吸机等急救设备、监护仪设备采购项目的公开招标公告[余姚市建筑工程咨询有限公司]. [zj:RwXAKJtVHf5itrei/CTMzg==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=RwXAKJtVHf5itrei%2FCTMzg%3D%3D)
- **Saw** 2025-09-15: 宁波市江北区庄桥街道社区卫生服务中心, 宁波市江北区庄桥街道社区卫生服务中心采购数字化医用X射线摄影设备 | A02321200医用 X 线诊断设备 (GO66/5P/GAAYKV++KEV5CA==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=go66%2F5P%2FGaAYkv%2B%2BKEv5cA%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention, expect a tender notice of the same buyer that repeats the intention's project name or carries the same 采购品目 (catalogue item) within 180 days. Window closes 2026-03-14.  
  **Happened** 2025-09-28, 13 days later: 宁波市江北区庄桥街道社区卫生服务中心, 关于32排螺旋CT采购项目的公开招标公告[宁波建兴招标有限公司]. [zj:kyZoWh81ZYa3yRQw71zWrw==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=kyZoWh81ZYa3yRQw71zWrw%3D%3D)
- **Saw** 2026-02-11: 衢州市人民医院, 电子鼻咽喉镜采购 | A02320700医用内窥镜 (R1JLBTQA7IIR5GLC/FEN2G==). [source](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=r1JLBtqA7iIR5glc%2FFEn2g%3D%3D)  
  **Predicted** If a Zhejiang buyer publishes a procurement intention, expect a tender notice of the same buyer that repeats the intention's project name or carries the same 采购品目 (catalogue item) within 180 days. Window closes 2026-08-10.  
  **Happened** 2026-03-17, 34 days later: 衢州市人民医院, 关于衢州市人民医院关节镜系统采购项目的第三次公开招标公告[浙江衢州公信工程管理有限公司]. [zj:g17gAvEa53F4qhThwHjyAA==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=g17gAvEa53F4qhThwHjyAA%3D%3D)

Signals with no tender (false alarms): 2025-01-02 台州市中医院 (KXIGR8JNILGJACBSABO/LW==); 2025-04-08 桐庐县第二人民医院（杭州市第一人民医院桐庐分院） (NXHBURSGMO4CMGITGU3O+G==); 2026-01-04 玉环市人民医院（玉环市人民医院健共体集团） (GNSLZDEN6TD8KFYYRYNHYW==).
Tenders with no signal (misses): [zj:YXzvM2970p5VgKbtXMKquA==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=YXzvM2970p5VgKbtXMKquA%3D%3D) 2026-11-28; [zj:WUov5P8b3g/sg9534Y4buQ==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=WUov5P8b3g%2Fsg9534Y4buQ%3D%3D) 2026-11-28; [zj:XXOhy+w6V/QX+1tFoSqqBg==](https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=XXOhy%2Bw6V%2FQX%2B1tFoSqqBg%3D%3D) 2026-11-28.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-01 to 2026-11-28; plus lab/corpus_extra/w4pw-cn-zj-tenders.jsonl (105849 tenders). Thresholds: lab/bench.py, top of file.
