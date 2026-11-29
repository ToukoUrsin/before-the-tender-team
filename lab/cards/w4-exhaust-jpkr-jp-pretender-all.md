# PROVEN: Japan: pre-tender notices before national tenders, every item class (100-day window)

**Idea.** Japanese national bodies must publish a request for materials and a call for comments on the draft specification before a large tender; the tender notice for the same item follows.
**Rule.** If a national body publishes a request for materials or a call for comments on a draft specification for an item, expect the tender notice for the same item name from the same agency group and prefecture within 100 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** JETRO government procurement database, central government register, notice types 04 and 05

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 1506 in the file, 982 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 59%: 577 of 982 (95% interval 56% to 62%) |
| Baseline 1: same organisations, random days away from the signal's own window | 7.7% (organisation level; after the signal: 59%; n=962) |
| Baseline 2: matched organisations without the signal | 0.0% (97 control organisations) |
| Same organisations, same length of time just before the signal | 0.7% |
| Lift over random days | 7.54 (95% interval 6.03 to 9.44) |
| Lift over matched organisations | 825.00 (95% interval 79.28 to 8585.10) |
| Lead time (signal to tender) | median 59.0 days; middle half 48.0 to 72.0; 99% at least 30 days ahead (n=577) |
| Real tenders in scope | 7326; caught 658 (9.0%); missed 6668 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender (100 days fits the one-year register; 240 days is the first card's rule, where no random-day baseline fits)
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 75 | 1077 | 46% (493) | 7.2% (530 of 7326) | 5.93 |
| balanced | 100 | 982 | 59% (577) | 9.0% (658 of 7326) | 7.54 |
| wide | 240 | 393 | 79% (310) | 10% (752 of 7326) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 982 scoreable signals (need 30)
- PASS **hit rate**: 59%, 95% interval 56% to 62% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 7.54 (95% interval 6.03 to 9.44) over a baseline of 7.7%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 825.00 (95% interval 79.28 to 8585.10) over a baseline of 0.0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 59.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-06-12: before 58% (397 of 688), after 61% (180 of 294)

## Leakage
- Signals with any linked tender: 850. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (0.2%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-06-12: before 58% (397 of 688), after 61% (180 of 294). Holds.

## Organisations
- 240 organisations in the signals, 238 found as buyers in the corpus (231 exact name, 0 by name inside name, 7 by key words, 0 by national id); 2 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2026-02-12: 総務省 (13), 海水利用型消防水利システム（新規） | call for comments on draft specification | classes 0017 | sector transport. [source](https://www.jetro.go.jp/gov_procurement/national/articles/381734/2026021200510000.html)  
  **Predicted** If a national body publishes a request for materials or a call for comments on a draft specification for an item, expect the tender notice for the same item name from the same agency group and prefecture within 100 days. Window closes 2026-05-23.  
  **Happened** 2026-04-01, 48 days later: 総務省 (13), 海水利用型消防水利システム(新規). [JETRO-386269-2026040100040000](https://www.jetro.go.jp/gov_procurement/national/articles/386269/2026040100040000.html)
- **Saw** 2026-05-25: 国土交通省 (13), 空港管制処理システム（ＴＡＰＳ）性能向上、更改機器一式の製造及び調整　１式 | call for comments on draft specification | classes 0014|0027|0071 | sector it. [source](https://www.jetro.go.jp/gov_procurement/national/articles/393104/2026052500290001.html)  
  **Predicted** If a national body publishes a request for materials or a call for comments on a draft specification for an item, expect the tender notice for the same item name from the same agency group and prefecture within 100 days. Window closes 2026-09-02.  
  **Happened** 2026-08-20, 87 days later: 国土交通省 (13), 空港管制処理システム(TAPS)性能向上、更改機器の製造調整. [JETRO-400732-2026082000060001](https://www.jetro.go.jp/gov_procurement/national/articles/400732/2026082000060001.html)
- **Saw** 2026-06-11: 国立大学法人 (23), 血管撮影システム　一式 | call for comments on draft specification | classes 0022|0031 | sector medical. [source](https://www.jetro.go.jp/gov_procurement/national/articles/394837/2026061100740001.html)  
  **Predicted** If a national body publishes a request for materials or a call for comments on a draft specification for an item, expect the tender notice for the same item name from the same agency group and prefecture within 100 days. Window closes 2026-09-19.  
  **Happened** 2026-07-16, 35 days later: 国立大学法人 (23), 血管撮影システム. [JETRO-398351-2026071600280001](https://www.jetro.go.jp/gov_procurement/national/articles/398351/2026071600280001.html)
- **Saw** 2026-07-07: デジタル庁 (13), 令和８年度～令和９年度　旅費等内部管理業務共通システムの運用業務　１式 | call for comments on draft specification | classes 0027|0071 | sector it. [source](https://www.jetro.go.jp/gov_procurement/national/articles/397737/2026070700310000.html)  
  **Predicted** If a national body publishes a request for materials or a call for comments on a draft specification for an item, expect the tender notice for the same item name from the same agency group and prefecture within 100 days. Window closes 2026-10-15.  
  **Happened** 2026-09-04, 59 days later: デジタル庁 (13), 令和8年度~令和9年度旅費内部管理業務共通システムの運用業務. [JETRO-402078-2026090400010000](https://www.jetro.go.jp/gov_procurement/national/articles/402078/2026090400010000.html)
- **Saw** 2026-07-08: 国土交通省 (40), 令和８―12年度福岡国道事務所管内ＬＥＤ道路照明賃貸借 | call for comments on draft specification | classes 0021 | sector other. [source](https://www.jetro.go.jp/gov_procurement/national/articles/397797/2026070800350000.html)  
  **Predicted** If a national body publishes a request for materials or a call for comments on a draft specification for an item, expect the tender notice for the same item name from the same agency group and prefecture within 100 days. Window closes 2026-10-16.  
  **Happened** 2026-09-18, 72 days later: 国土交通省 (40), 令和8―12年度福岡国道事務所管内LED道路照明(電子入札対象案件). [JETRO-403023-2026091800090001](https://www.jetro.go.jp/gov_procurement/national/articles/403023/2026091800090001.html)

Signals with no tender (false alarms): 2026-01-05 国立大学法人 (18); 2026-03-16 国立大学法人 (40); 2026-05-29 厚生労働省 (13).
Tenders with no signal (misses): [JETRO-409435-2026112700540000](https://www.jetro.go.jp/gov_procurement/national/articles/409435/2026112700540000.html) 2026-11-27; [JETRO-409429-2026112700010001](https://www.jetro.go.jp/gov_procurement/national/articles/409429/2026112700010001.html) 2026-11-27; [JETRO-409422-2026112700360001](https://www.jetro.go.jp/gov_procurement/national/articles/409422/2026112700360001.html) 2026-11-27.

## Earlier claim
- {"where": "lab/cards/jp-national-pre-tender-notices.md (first card, window 240 days, classes 22/31/24)", "n_signals": 383, "hit_rate": 0.9, "median_lead_days": 76, "baseline": null, "verdict": "PARTIAL", "text": "91 of 101 scoreable signals followed within 240 days; no random-day baseline could be computed"}

Corpus: 4,720,359 notices (2,120,847 calls), 2026-01-05 to 2026-11-27; plus lab/corpus_extra/w4-exhaust-jpkr-jetro-central.jsonl (9650 tenders). Thresholds: lab/bench.py, top of file.
