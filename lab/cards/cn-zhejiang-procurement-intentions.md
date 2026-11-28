# PARTIAL: China (Zhejiang): published procurement intentions for medical imaging and lab devices

**Idea.** A Chinese public buyer must publish its intention to buy, with budget and expected month, before the tender; the tender notice from the same buyer for the same device follows.
**Rule.** If a Zhejiang buyer publishes an intention to buy a device, expect a tender notice from the same buyer naming the same device keyword within 180 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Zhejiang government procurement portal, procurement intention notices

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.31 (95% interval 1.25 to 1.39) over a baseline of 52%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 2336 in the file, 1859 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 68%: 1270 of 1859 (95% interval 66% to 70%) |
| Baseline 1: same organisations, random days away from the signal's own window | 52% (organisation level; after the signal: 68%; n=1856) |
| Baseline 2: matched organisations without the signal | 23% (102 control organisations) |
| Same organisations, same length of time just before the signal | 48% |
| Lift over random days | 1.31 (95% interval 1.25 to 1.39) |
| Lift over matched organisations | 2.96 (95% interval 2.71 to 3.23) |
| Lead time (signal to tender) | median 57.0 days; middle half 26.0 to 105.0; 73% at least 30 days ahead (n=1270) |
| Real tenders in scope | 3348; caught 1614 (48%); missed 1734 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 2106 | 49% (1035) | 37% (1223 of 3348) | 1.29 |
| balanced | 180 | 1859 | 68% (1270) | 48% (1614 of 3348) | 1.31 |
| wide | 365 | 1119 | 83% (926) | 54% (1812 of 3348) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1859 scoreable signals (need 30)
- PASS **hit rate**: 68%, 95% interval 66% to 70% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.31 (95% interval 1.25 to 1.39) over a baseline of 52%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 2.96 (95% interval 2.71 to 3.23) over a baseline of 23%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 57.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-02-11: before 66% (860 of 1302), after 74% (410 of 557)

## Leakage
- Signals with any linked tender: 1808. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 94 (7.4%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-02-11: before 66% (860 of 1302), after 74% (410 of 557). Holds.

## Organisations
- 317 organisations in the signals, 281 found as buyers in the corpus (277 exact name, 2 by name inside name, 2 by key words, 0 by national id); 36 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-02-06: 浙江省医疗器械检验研究院, 信创服务器 | A02010104服务器. [source](https://zfcg.czt.zj.gov.cn/)  
  **Predicted** If a Zhejiang buyer publishes an intention to buy a device, expect a tender notice from the same buyer naming the same device keyword within 180 days. Window closes 2025-08-05.  
  **Happened** 2025-06-20, 134 days later: 浙江省医疗器械检验研究院, 浙江省医疗器械检验研究院高纯锗伽马谱仪采购项目公开招标公告. [ZJ-jDLL9snzp0q3BWX6uIsshQ==](None)
- **Saw** 2025-05-06: 浙江大学医学院附属邵逸夫医院, 手术床 | A02322400手术室设备及附件. [source](https://zfcg.czt.zj.gov.cn/)  
  **Predicted** If a Zhejiang buyer publishes an intention to buy a device, expect a tender notice from the same buyer naming the same device keyword within 180 days. Window closes 2025-11-02.  
  **Happened** 2025-05-16, 10 days later: 浙江大学医学院附属邵逸夫医院, 浙江大学医学院附属邵逸夫医院碳纤维手术床项目公开招标公告. [ZJ-zU/xpxmKnraXKSN6mgNjKA==](None)
- **Saw** 2025-07-18: 磐安县人民医院, 医用血管造影X射线系统（DSA） | A02321200医用 X 线诊断设备. [source](https://zfcg.czt.zj.gov.cn/)  
  **Predicted** If a Zhejiang buyer publishes an intention to buy a device, expect a tender notice from the same buyer naming the same device keyword within 180 days. Window closes 2026-01-14.  
  **Happened** 2025-10-31, 105 days later: 磐安县人民医院, 关于磐安县人民医院X射线计算机体层摄影设备(128排及以上）、医用血管造影X射线系统（DSA）采购项目的公开招标公告[浙江五石中正工程咨询有限公司]. [ZJ-0ZBdcLIc0v9Mu88r2VoVuQ==](None)
- **Saw** 2025-09-10: 绍兴文理学院附属医院, 明峰16排CT维保 | C23120500医疗设备维修和保养服务. [source](https://zfcg.czt.zj.gov.cn/)  
  **Predicted** If a Zhejiang buyer publishes an intention to buy a device, expect a tender notice from the same buyer naming the same device keyword within 180 days. Window closes 2026-03-09.  
  **Happened** 2025-11-06, 57 days later: 绍兴文理学院附属医院, 关于明峰16排CT维保项目的公开招标公告[浙江天源工程管理咨询有限公司]. [ZJ-u9sS9T+/lNKAfEy4z1zMQQ==](None)
- **Saw** 2026-02-25: 浙江省医疗器械检验研究院, 高分辨质谱液相色谱质谱联用仪 | A02100407质谱仪. [source](https://zfcg.czt.zj.gov.cn/)  
  **Predicted** If a Zhejiang buyer publishes an intention to buy a device, expect a tender notice from the same buyer naming the same device keyword within 180 days. Window closes 2026-08-24.  
  **Happened** 2026-03-23, 26 days later: 浙江省医疗器械检验研究院, 浙江省医疗器械检验研究院科研项目管理系统采购项目公开招标公告. [ZJ-TnGqHt/x0Fxojx2VuxTaUg==](None)

Signals with no tender (false alarms): 2025-01-02 平阳县人民医院; 2025-04-11 温州市农产品检验测试中心(市动物疫病预防控制中心）; 2026-01-21 海宁市中医院.
Tenders with no signal (misses): [ZJ-V/+90k1npcKN/XPpZmy42Q==](None) 2026-11-27; [ZJ-HKyL7xb/dh6JfAiMhol22Q==](None) 2026-11-27; [ZJ-fwYzgHnqhQt7KsYuvbc7Jw==](None) 2026-11-27.

## Earlier claim
- {"where": "signals/proof/east-asia-prespec.md", "n_signals": null, "hit_rate": 0.28, "median_lead_days": 60, "baseline": null, "verdict": "PARTIAL", "text": "name-matched follow rate 28%, median 60 days; dated signal with an expected month"}

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-02 to 2026-11-27; plus lab/corpus_extra/cn-zhejiang-tender-notices.jsonl (6363 tenders). Thresholds: lab/bench.py, top of file.
