# PARTIAL: Japan: pre-tender notices before national tenders, sector transport (100-day window)

**Idea.** Japanese national bodies must publish a request for materials and a call for comments on the draft specification before a large tender; the tender notice for the same item follows.
**Rule.** If a national body publishes a request for materials or a call for comments on a draft specification for an item, expect the tender notice for the same item name from the same agency group and prefecture within 100 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** JETRO government procurement database, central government register, notice types 04 and 05

**Verdict: PARTIAL.** fails: enough signals (28 scoreable signals (need 30))

| | |
|---|---|
| Signals | 38 in the file, 28 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 71%: 20 of 28 (95% interval 53% to 85%) |
| Baseline 1: same organisations, random days away from the signal's own window | 5.7% (organisation level; after the signal: 71%; n=28) |
| Baseline 2: matched organisations without the signal | 0% (53 control organisations) |
| Same organisations, same length of time just before the signal | 0% |
| Lift over random days | 9.84 (95% interval 2.60 to 37.17) |
| Lift over matched organisations | 41.00 (95% interval 2.60 to 646.39) |
| Lead time (signal to tender) | median 48.0 days; middle half 48.0 to 53.0; 100% at least 30 days ahead (n=20) |
| Real tenders in scope | 1110; caught 24 (2.2%); missed 1086 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender (100 days fits the one-year register; 240 days is the first card's rule, where no random-day baseline fits)
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 75 | 32 | 66% (21) | 2.1% (23 of 1110) | 13.20 |
| balanced | 100 | 28 | 71% (20) | 2.2% (24 of 1110) | 9.84 |
| wide | 240 | 16 | 56% (9) | 2.2% (24 of 1110) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 28 scoreable signals (need 30)
- PASS **hit rate**: 71%, 95% interval 53% to 85% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 9.84 (95% interval 2.60 to 37.17) over a baseline of 5.7%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 41.00 (95% interval 2.60 to 646.39) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 48.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-04-13: before 56% (10 of 18), after 100% (10 of 10)

## Leakage
- Signals with any linked tender: 24. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-04-13: before 56% (10 of 18), after 100% (10 of 10). Holds.

## Organisations
- 18 organisations in the signals, 18 found as buyers in the corpus (18 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2026-02-12: 総務省 (13), 拠点機能形成車 | call for comments on draft specification | classes 0017 | sector transport. [source](https://www.jetro.go.jp/gov_procurement/national/articles/381739/2026021200560000.html)  
  **Predicted** If a national body publishes a request for materials or a call for comments on a draft specification for an item, expect the tender notice for the same item name from the same agency group and prefecture within 100 days. Window closes 2026-05-23.  
  **Happened** 2026-04-01, 48 days later: 総務省 (13), 拠点機能形成車. [JETRO-387001-2026040100070000](https://www.jetro.go.jp/gov_procurement/national/articles/387001/2026040100070000.html)
- **Saw** 2026-02-12: 総務省 (13), 海水利用型消防水利システム（更新） | call for comments on draft specification | classes 0017 | sector transport. [source](https://www.jetro.go.jp/gov_procurement/national/articles/381733/2026021200500000.html)  
  **Predicted** If a national body publishes a request for materials or a call for comments on a draft specification for an item, expect the tender notice for the same item name from the same agency group and prefecture within 100 days. Window closes 2026-05-23.  
  **Happened** 2026-04-01, 48 days later: 総務省 (13), 海水利用型消防水利システム(更新). [JETRO-386270-2026040100030000](https://www.jetro.go.jp/gov_procurement/national/articles/386270/2026040100030000.html)
- **Saw** 2026-03-04: 財務省 (13), 令和８年度　乗用自動車の購入等（区分１～区分６）一式 | call for comments on draft specification | classes 0017 | sector transport. [source](https://www.jetro.go.jp/gov_procurement/national/articles/383937/2026030400240000.html)  
  **Predicted** If a national body publishes a request for materials or a call for comments on a draft specification for an item, expect the tender notice for the same item name from the same agency group and prefecture within 100 days. Window closes 2026-06-12.  
  **Happened** 2026-04-15, 42 days later: 財務省 (13), 令和8年度乗用自動車(区分1~区分6). [JETRO-387911-2026041500070001](https://www.jetro.go.jp/gov_procurement/national/articles/387911/2026041500070001.html)
- **Saw** 2026-07-03: 国土交通省 (40), 令和８年度北九州港港湾業務艇建造工事 | call for comments on draft specification | classes 0020 | sector transport. [source](https://www.jetro.go.jp/gov_procurement/national/articles/397630/2026070300440001.html)  
  **Predicted** If a national body publishes a request for materials or a call for comments on a draft specification for an item, expect the tender notice for the same item name from the same agency group and prefecture within 100 days. Window closes 2026-10-11.  
  **Happened** 2026-08-28, 56 days later: 国土交通省 (40), 令和8年度北九州港港湾業務艇建造工事1隻. [JETRO-401414-2026082800130001](https://www.jetro.go.jp/gov_procurement/national/articles/401414/2026082800130001.html)
- **Saw** 2026-07-23: 株式会社日本政策金融公庫 (13), 小型乗用自動車（２ＷＤ）74台の借入 | call for comments on draft specification | classes 0017 | sector transport. [source](https://www.jetro.go.jp/gov_procurement/national/articles/398953/2026072300390000.html)  
  **Predicted** If a national body publishes a request for materials or a call for comments on a draft specification for an item, expect the tender notice for the same item name from the same agency group and prefecture within 100 days. Window closes 2026-10-31.  
  **Happened** 2026-09-14, 53 days later: 株式会社日本政策金融公庫 (13), 小型乗用自動車(2WD). [JETRO-402819-2026091400180000](https://www.jetro.go.jp/gov_procurement/national/articles/402819/2026091400180000.html)

Signals with no tender (false alarms): 2026-02-02 独立行政法人鉄道建設・運輸施設整備支援機構 (13); 2026-02-24 総務省 (13); 2026-02-24 総務省 (13).
Tenders with no signal (misses): [JETRO-409419-2026112700460001](https://www.jetro.go.jp/gov_procurement/national/articles/409419/2026112700460001.html) 2026-11-27; [JETRO-409418-2026112700490001](https://www.jetro.go.jp/gov_procurement/national/articles/409418/2026112700490001.html) 2026-11-27; [JETRO-409417-2026112700500001](https://www.jetro.go.jp/gov_procurement/national/articles/409417/2026112700500001.html) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2026-01-05 to 2026-11-27; plus lab/corpus_extra/w4-exhaust-jpkr-jetro-central.jsonl (9650 tenders). Thresholds: lab/bench.py, top of file.
