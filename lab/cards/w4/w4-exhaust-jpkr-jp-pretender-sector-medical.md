# PROVEN: Japan: pre-tender notices before national tenders, sector medical (100-day window)

**Idea.** Japanese national bodies must publish a request for materials and a call for comments on the draft specification before a large tender; the tender notice for the same item follows.
**Rule.** If a national body publishes a request for materials or a call for comments on a draft specification for an item, expect the tender notice for the same item name from the same agency group and prefecture within 100 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** JETRO government procurement database, central government register, notice types 04 and 05

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 253 in the file, 200 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 57%: 114 of 200 (95% interval 50% to 64%) |
| Baseline 1: same organisations, random days away from the signal's own window | 12% (organisation level; after the signal: 57%; n=193) |
| Baseline 2: matched organisations without the signal | 0.2% (153 control organisations) |
| Same organisations, same length of time just before the signal | 0% |
| Lift over random days | 4.58 (95% interval 3.09 to 6.78) |
| Lift over matched organisations | 127.22 (95% interval 16.14 to 1003.07) |
| Lead time (signal to tender) | median 61.0 days; middle half 51.0 to 71.0; 98% at least 30 days ahead (n=114) |
| Real tenders in scope | 1971; caught 126 (6.4%); missed 1845 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender (100 days fits the one-year register; 240 days is the first card's rule, where no random-day baseline fits)
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 75 | 216 | 48% (104) | 5.5% (109 of 1971) | 3.81 |
| balanced | 100 | 200 | 57% (114) | 6.4% (126 of 1971) | 4.58 |
| wide | 240 | 73 | 90% (66) | 6.8% (133 of 1971) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 200 scoreable signals (need 30)
- PASS **hit rate**: 57%, 95% interval 50% to 64% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 4.58 (95% interval 3.09 to 6.78) over a baseline of 12%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 127.22 (95% interval 16.14 to 1003.07) over a baseline of 0.2%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 61.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-06-03: before 51% (72 of 140), after 70% (42 of 60)

## Leakage
- Signals with any linked tender: 191. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-06-03: before 51% (72 of 140), after 70% (42 of 60). Holds.

## Organisations
- 72 organisations in the signals, 72 found as buyers in the corpus (72 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2026-01-21: 国立大学法人 (28), 鏡視下手術システム　一式 | call for comments on draft specification | classes 0022|0031 | sector medical. [source](https://www.jetro.go.jp/gov_procurement/national/articles/379267/2026012101150001.html)  
  **Predicted** If a national body publishes a request for materials or a call for comments on a draft specification for an item, expect the tender notice for the same item name from the same agency group and prefecture within 100 days. Window closes 2026-05-01.  
  **Happened** 2026-03-23, 61 days later: 国立大学法人 (28), 鏡視下手術システム. [JETRO-385350-2026032300300001](https://www.jetro.go.jp/gov_procurement/national/articles/385350/2026032300300001.html)
- **Saw** 2026-02-02: 独立行政法人国立病院機構 (20), 内視鏡下手術用ロボット装置　一式 | call for comments on draft specification | classes 0022|0031 | sector medical. [source](https://www.jetro.go.jp/gov_procurement/national/articles/380436/2026020200970001.html)  
  **Predicted** If a national body publishes a request for materials or a call for comments on a draft specification for an item, expect the tender notice for the same item name from the same agency group and prefecture within 100 days. Window closes 2026-05-13.  
  **Happened** 2026-03-19, 45 days later: 独立行政法人国立病院機構 (20), 内視鏡下手術用ロボット装置. [JETRO-385274-2026031900230001](https://www.jetro.go.jp/gov_procurement/national/articles/385274/2026031900230001.html)
- **Saw** 2026-03-05: 国立大学法人 (39), 高精度放射線治療システム　一式 | call for comments on draft specification | classes 0022|0031 | sector medical. [source](https://www.jetro.go.jp/gov_procurement/national/articles/384001/2026030500260001.html)  
  **Predicted** If a national body publishes a request for materials or a call for comments on a draft specification for an item, expect the tender notice for the same item name from the same agency group and prefecture within 100 days. Window closes 2026-06-13.  
  **Happened** 2026-05-22, 78 days later: 国立大学法人 (39), 高精度放射線治療システム(割賦). [JETRO-393053-2026052200200001](https://www.jetro.go.jp/gov_procurement/national/articles/393053/2026052200200001.html)
- **Saw** 2026-03-16: 国立大学法人 (15), ＭＲＩ装置システムＢ　一式 | call for comments on draft specification | classes 0022|0031 | sector medical. [source](https://www.jetro.go.jp/gov_procurement/national/articles/385161/2026031600520001.html)  
  **Predicted** If a national body publishes a request for materials or a call for comments on a draft specification for an item, expect the tender notice for the same item name from the same agency group and prefecture within 100 days. Window closes 2026-06-24.  
  **Happened** 2026-05-26, 71 days later: 国立大学法人 (15), MRI装置システムB. [JETRO-393139-2026052600180001](https://www.jetro.go.jp/gov_procurement/national/articles/393139/2026052600180001.html)
- **Saw** 2026-04-21: 国立大学法人 (45), ハイブリッド手術システム　一式 | call for comments on draft specification | classes 0022|0031 | sector medical. [source](https://www.jetro.go.jp/gov_procurement/national/articles/388241/2026042100530001.html)  
  **Predicted** If a national body publishes a request for materials or a call for comments on a draft specification for an item, expect the tender notice for the same item name from the same agency group and prefecture within 100 days. Window closes 2026-07-30.  
  **Happened** 2026-06-11, 51 days later: 国立大学法人 (45), ハイブリッド手術システム. [JETRO-394820-2026061100540001](https://www.jetro.go.jp/gov_procurement/national/articles/394820/2026061100540001.html)

Signals with no tender (false alarms): 2026-01-05 国立大学法人 (18); 2026-03-16 国立大学法人 (40); 2026-05-11 独立行政法人国立病院機構 (37).
Tenders with no signal (misses): [JETRO-409422-2026112700360001](https://www.jetro.go.jp/gov_procurement/national/articles/409422/2026112700360001.html) 2026-11-27; [JETRO-409421-2026112700380001](https://www.jetro.go.jp/gov_procurement/national/articles/409421/2026112700380001.html) 2026-11-27; [JETRO-409418-2026112700490001](https://www.jetro.go.jp/gov_procurement/national/articles/409418/2026112700490001.html) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2026-01-05 to 2026-11-27; plus lab/corpus_extra/w4-exhaust-jpkr-jetro-central.jsonl (9650 tenders). Thresholds: lab/bench.py, top of file.
