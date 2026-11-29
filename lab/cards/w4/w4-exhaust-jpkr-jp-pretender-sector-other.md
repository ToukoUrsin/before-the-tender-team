# PARTIAL: Japan: pre-tender notices before national tenders, sector other (100-day window)

**Idea.** Japanese national bodies must publish a request for materials and a call for comments on the draft specification before a large tender; the tender notice for the same item follows.
**Rule.** If a national body publishes a request for materials or a call for comments on a draft specification for an item, expect the tender notice for the same item name from the same agency group and prefecture within 100 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** JETRO government procurement database, central government register, notice types 04 and 05

**Verdict: PARTIAL.** fails: holds after the cut date (cut 2026-07-17: before 77% (62 of 81), after 31% (11 of 35))

| | |
|---|---|
| Signals | 189 in the file, 116 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 63%: 73 of 116 (95% interval 54% to 71%) |
| Baseline 1: same organisations, random days away from the signal's own window | 6.3% (organisation level; after the signal: 63%; n=115) |
| Baseline 2: matched organisations without the signal | 0.5% (143 control organisations) |
| Same organisations, same length of time just before the signal | 0% |
| Lift over random days | 9.29 (95% interval 4.65 to 18.56) |
| Lift over matched organisations | 66.82 (95% interval 10.35 to 431.46) |
| Lead time (signal to tender) | median 54.0 days; middle half 39.0 to 65.0; 100% at least 30 days ahead (n=73) |
| Real tenders in scope | 3983; caught 102 (2.6%); missed 3881 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender (100 days fits the one-year register; 240 days is the first card's rule, where no random-day baseline fits)
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 75 | 137 | 57% (78) | 2.3% (93 of 3983) | 13.06 |
| balanced | 100 | 116 | 63% (73) | 2.6% (102 of 3983) | 9.29 |
| wide | 240 | 42 | 90% (38) | 2.9% (114 of 3983) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 116 scoreable signals (need 30)
- PASS **hit rate**: 63%, 95% interval 54% to 71% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 9.29 (95% interval 4.65 to 18.56) over a baseline of 6.3%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 66.82 (95% interval 10.35 to 431.46) over a baseline of 0.5%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 54.0 days (need 30)
- FAIL **holds after the cut date**: cut 2026-07-17: before 77% (62 of 81), after 31% (11 of 35)

## Leakage
- Signals with any linked tender: 117. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-07-17: before 77% (62 of 81), after 31% (11 of 35). Does not hold.

## Organisations
- 80 organisations in the signals, 79 found as buyers in the corpus (78 exact name, 0 by name inside name, 1 by key words, 0 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2026-01-19: 国土交通省 (13), 令和８年度自動車事故被害者へのアウトリーチ・自動車ユーザー理解促進業務　一式 | call for comments on draft specification | classes 0073 | sector other. [source](https://www.jetro.go.jp/gov_procurement/national/articles/379078/2026011900660002.html)  
  **Predicted** If a national body publishes a request for materials or a call for comments on a draft specification for an item, expect the tender notice for the same item name from the same agency group and prefecture within 100 days. Window closes 2026-04-29.  
  **Happened** 2026-02-27, 39 days later: 国土交通省 (13), 令和8年度自動車事故被害者へのアウトリーチ・自動車ユーザー理解促進業務. [JETRO-383406-2026022700120002](https://www.jetro.go.jp/gov_procurement/national/articles/383406/2026022700120002.html)
- **Saw** 2026-03-10: 国土交通省 (28), 船舶（海面清掃兼油回収船）「Dr.海洋」外２隻修理　１式 | call for comments on draft specification | classes 0077 | sector other. [source](https://www.jetro.go.jp/gov_procurement/national/articles/384314/2026031000200001.html)  
  **Predicted** If a national body publishes a request for materials or a call for comments on a draft specification for an item, expect the tender notice for the same item name from the same agency group and prefecture within 100 days. Window closes 2026-06-18.  
  **Happened** 2026-05-14, 65 days later: 国土交通省 (28), 船舶(海面清掃兼油回収船)「Dr.海洋」外2隻修理. [JETRO-391908-2026051400040001](https://www.jetro.go.jp/gov_procurement/national/articles/391908/2026051400040001.html)
- **Saw** 2026-03-24: 国立研究開発法人日本原子力研究開発機構 (08), ターボ冷凍機の購入　一式 | call for comments on draft specification | classes 0013 | sector other. [source](https://www.jetro.go.jp/gov_procurement/national/articles/385950/2026032400300001.html)  
  **Predicted** If a national body publishes a request for materials or a call for comments on a draft specification for an item, expect the tender notice for the same item name from the same agency group and prefecture within 100 days. Window closes 2026-07-02.  
  **Happened** 2026-06-05, 73 days later: 国立研究開発法人日本原子力研究開発機構 (08), ターボ冷凍機. [JETRO-394544-2026060500250001](https://www.jetro.go.jp/gov_procurement/national/articles/394544/2026060500250001.html)
- **Saw** 2026-05-21: 国立大学法人 (13), 高感度次世代シーケンサー用タンパク質定量解析試薬キット（単価契約）　一式 | call for comments on draft specification | classes 0026 | sector other. [source](https://www.jetro.go.jp/gov_procurement/national/articles/392238/2026052100530003.html)  
  **Predicted** If a national body publishes a request for materials or a call for comments on a draft specification for an item, expect the tender notice for the same item name from the same agency group and prefecture within 100 days. Window closes 2026-08-29.  
  **Happened** 2026-06-22, 32 days later: 国立大学法人 (13), 高感度次世代シーケンサー用タンパク質定量解析試薬キット(単価契約). [JETRO-396046-2026062200220001](https://www.jetro.go.jp/gov_procurement/national/articles/396046/2026062200220001.html)
- **Saw** 2026-07-16: 環境省 (07), 令和８～９年度中間貯蔵施設区域内の不燃性廃棄物処分等業務　一式 | call for comments on draft specification | classes 0078 | sector other. [source](https://www.jetro.go.jp/gov_procurement/national/articles/398365/2026071600440000.html)  
  **Predicted** If a national body publishes a request for materials or a call for comments on a draft specification for an item, expect the tender notice for the same item name from the same agency group and prefecture within 100 days. Window closes 2026-10-24.  
  **Happened** 2026-09-08, 54 days later: 環境省 (07), 令和8~9年度中間貯蔵施設区域内の不燃性廃棄物処分業務. [JETRO-402204-2026090800080000](https://www.jetro.go.jp/gov_procurement/national/articles/402204/2026090800080000.html)

Signals with no tender (false alarms): 2026-01-05 独立行政法人国立病院機構 (33); 2026-05-26 国立大学法人 (32); 2026-08-12 独立行政法人都市再生機構 (23).
Tenders with no signal (misses): [JETRO-409435-2026112700540000](https://www.jetro.go.jp/gov_procurement/national/articles/409435/2026112700540000.html) 2026-11-27; [JETRO-409420-2026112700440001](https://www.jetro.go.jp/gov_procurement/national/articles/409420/2026112700440001.html) 2026-11-27; [JETRO-409399-2026112700440002](https://www.jetro.go.jp/gov_procurement/national/articles/409399/2026112700440002.html) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2026-01-05 to 2026-11-27; plus lab/corpus_extra/w4-exhaust-jpkr-jetro-central.jsonl (9650 tenders). Thresholds: lab/bench.py, top of file.
