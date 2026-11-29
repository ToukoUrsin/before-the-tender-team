# PARTIAL: Japan: request for materials before national tenders (150-day window)

**Idea.** Japanese national bodies must publish a request for materials and a call for comments on the draft specification before a large tender; the tender notice for the same item follows.
**Rule.** If a national body publishes a request for materials for an item, expect the tender notice for the same item name from the same agency group and prefecture within 150 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** JETRO government procurement database, central government register, notice types 04 and 05

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.86 (95% interval 0.58 to 5.91) over a baseline of 14%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 251 in the file, 153 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 37%: 56 of 153 (95% interval 29% to 44%) |
| Baseline 1: same organisations, random days away from the signal's own window | 14% (organisation level; after the signal: 29%; n=21) |
| Baseline 2: matched organisations without the signal | 0% (156 control organisations) |
| Same organisations, same length of time just before the signal | 0% |
| Lift over random days | 1.86 (95% interval 0.58 to 5.91) |
| Lift over matched organisations | 113.00 (95% interval 7.04 to 1812.59) |
| Lead time (signal to tender) | median 127.0 days; middle half 111.2 to 135.8; 100% at least 30 days ahead (n=56) |
| Real tenders in scope | 2773; caught 60 (2.2%); missed 2713 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender (the register covers 327 days, so long windows leave few days for a baseline)
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 120 | 172 | 16% (27) | 1.0% (28 of 2773) | 0.70 |
| balanced | 150 | 153 | 37% (56) | 2.2% (60 of 2773) | 1.86 |
| wide | 180 | 131 | 53% (69) | 2.9% (80 of 2773) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 153 scoreable signals (need 30)
- PASS **hit rate**: 37%, 95% interval 29% to 44% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.86 (95% interval 0.58 to 5.91) over a baseline of 14%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 113.00 (95% interval 7.04 to 1812.59) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 127.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-05-01: before 37% (40 of 109), after 36% (16 of 44)

## Leakage
- Signals with any linked tender: 103. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-05-01: before 37% (40 of 109), after 36% (16 of 44). Holds.

## Organisations
- 94 organisations in the signals, 94 found as buyers in the corpus (88 exact name, 0 by name inside name, 6 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2026-03-16: 国立大学法人 (40), 生体情報モニタリングシステム　一式 | request for materials | classes 0022|0031 | sector medical. [source](https://www.jetro.go.jp/gov_procurement/national/articles/385155/2026031600470001.html)  
  **Predicted** If a national body publishes a request for materials for an item, expect the tender notice for the same item name from the same agency group and prefecture within 150 days. Window closes 2026-08-13.  
  **Happened** 2026-07-21, 127 days later: 国立大学法人 (40), A放射線画像診断システム、B生体情報モニタリングシステム、C総合外科手術システム. [JETRO-398851-2026072100470001](https://www.jetro.go.jp/gov_procurement/national/articles/398851/2026072100470001.html)
- **Saw** 2026-04-01: 国立大学法人 (18), 救急X線総合診断システム　一式 | request for materials | classes 0022|0031 | sector medical. [source](https://www.jetro.go.jp/gov_procurement/national/articles/386332/2026040100630001.html)  
  **Predicted** If a national body publishes a request for materials for an item, expect the tender notice for the same item name from the same agency group and prefecture within 150 days. Window closes 2026-08-29.  
  **Happened** 2026-07-13, 103 days later: 国立大学法人 (18), 救急X線総合診断システム. [JETRO-397997-2026071300570001](https://www.jetro.go.jp/gov_procurement/national/articles/397997/2026071300570001.html)
- **Saw** 2026-05-18: NTT東日本株式会社 (22), 医療従事者用ユニフォームの賃貸借　一式 | request for materials | classes 0022 | sector medical. [source](https://www.jetro.go.jp/gov_procurement/national/articles/392054/2026051800360001.html)  
  **Predicted** If a national body publishes a request for materials for an item, expect the tender notice for the same item name from the same agency group and prefecture within 150 days. Window closes 2026-10-15.  
  **Happened** 2026-09-04, 109 days later: NTT東日本株式会社 (22), 医療従事者用ユニフォーム. [JETRO-402101-2026090400250001](https://www.jetro.go.jp/gov_procurement/national/articles/402101/2026090400250001.html)
- **Saw** 2026-05-18: 国立大学法人 (28), 遠隔操作型手術システム　一式 | request for materials | classes 0022|0031 | sector medical. [source](https://www.jetro.go.jp/gov_procurement/national/articles/392041/2026051800350001.html)  
  **Predicted** If a national body publishes a request for materials for an item, expect the tender notice for the same item name from the same agency group and prefecture within 150 days. Window closes 2026-10-15.  
  **Happened** 2026-10-06, 141 days later: 国立大学法人 (28), 遠隔操作型手術システム. [JETRO-404627-2026100600330001](https://www.jetro.go.jp/gov_procurement/national/articles/404627/2026100600330001.html)
- **Saw** 2026-06-01: 国立大学法人 (23), コンピュータ断層撮影装置　一式 | request for materials | classes 0022|0031 | sector medical. [source](https://www.jetro.go.jp/gov_procurement/national/articles/393505/2026060100710001.html)  
  **Predicted** If a national body publishes a request for materials for an item, expect the tender notice for the same item name from the same agency group and prefecture within 150 days. Window closes 2026-10-29.  
  **Happened** 2026-10-14, 135 days later: 国立大学法人 (23), コンピュータ断層撮影装置. [JETRO-405377-2026101400230002](https://www.jetro.go.jp/gov_procurement/national/articles/405377/2026101400230002.html)

Signals with no tender (false alarms): 2026-01-05 独立行政法人国立病院機構 (33); 2026-03-09 国立研究開発法人情報通信研究機構 (13); 2026-04-27 独立行政法人国立病院機構 (41).
Tenders with no signal (misses): [JETRO-409429-2026112700010001](https://www.jetro.go.jp/gov_procurement/national/articles/409429/2026112700010001.html) 2026-11-27; [JETRO-409422-2026112700360001](https://www.jetro.go.jp/gov_procurement/national/articles/409422/2026112700360001.html) 2026-11-27; [JETRO-409418-2026112700490001](https://www.jetro.go.jp/gov_procurement/national/articles/409418/2026112700490001.html) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2026-01-05 to 2026-11-27; plus lab/corpus_extra/w4-exhaust-jpkr-jetro-central.jsonl (9650 tenders). Thresholds: lab/bench.py, top of file.
