# PROVEN: Japan: pre-tender notices before national tenders, sector lab (100-day window)

**Idea.** Japanese national bodies must publish a request for materials and a call for comments on the draft specification before a large tender; the tender notice for the same item follows.
**Rule.** If a national body publishes a request for materials or a call for comments on a draft specification for an item, expect the tender notice for the same item name from the same agency group and prefecture within 100 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** JETRO government procurement database, central government register, notice types 04 and 05

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 142 in the file, 112 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 80%: 90 of 112 (95% interval 72% to 87%) |
| Baseline 1: same organisations, random days away from the signal's own window | 5.1% (organisation level; after the signal: 81%; n=108) |
| Baseline 2: matched organisations without the signal | 0% (90 control organisations) |
| Same organisations, same length of time just before the signal | 2.8% |
| Lift over random days | 14.49 (95% interval 6.64 to 31.62) |
| Lift over matched organisations | 181.00 (95% interval 11.37 to 2880.57) |
| Lead time (signal to tender) | median 50.0 days; middle half 44.0 to 63.5; 97% at least 30 days ahead (n=90) |
| Real tenders in scope | 1911; caught 97 (5.1%); missed 1814 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender (100 days fits the one-year register; 240 days is the first card's rule, where no random-day baseline fits)
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 75 | 119 | 66% (79) | 4.3% (83 of 1911) | 12.84 |
| balanced | 100 | 112 | 80% (90) | 5.1% (97 of 1911) | 14.49 |
| wide | 240 | 33 | 91% (30) | 5.3% (102 of 1911) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 112 scoreable signals (need 30)
- PASS **hit rate**: 80%, 95% interval 72% to 87% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 14.49 (95% interval 6.64 to 31.62) over a baseline of 5.1%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 181.00 (95% interval 11.37 to 2880.57) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 50.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-06-16: before 80% (68 of 85), after 81% (22 of 27)

## Leakage
- Signals with any linked tender: 109. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (1.1%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-06-16: before 80% (68 of 85), after 81% (22 of 27). Holds.

## Organisations
- 35 organisations in the signals, 35 found as buyers in the corpus (34 exact name, 0 by name inside name, 1 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2026-01-13: 大学共同利用機関法人 (08), 高電界Ｓバンドディスクロード型進行波管の製作　一式 | call for comments on draft specification | classes 0024 | sector lab. [source](https://www.jetro.go.jp/gov_procurement/national/articles/378142/2026011301340001.html)  
  **Predicted** If a national body publishes a request for materials or a call for comments on a draft specification for an item, expect the tender notice for the same item name from the same agency group and prefecture within 100 days. Window closes 2026-04-23.  
  **Happened** 2026-02-26, 44 days later: 大学共同利用機関法人 (08), A高電界Sバンドディスクロード型進行波管の製作、Bクライオモジュール真空ベッセル一次加工. [JETRO-383286-2026022600280002](https://www.jetro.go.jp/gov_procurement/national/articles/383286/2026022600280002.html)
- **Saw** 2026-04-13: 大学共同利用機関法人 (08), クライストロン用パルスモジュレータ電源システム　３式 | call for comments on draft specification | classes 0024 | sector lab. [source](https://www.jetro.go.jp/gov_procurement/national/articles/387392/2026041300550001.html)  
  **Predicted** If a national body publishes a request for materials or a call for comments on a draft specification for an item, expect the tender notice for the same item name from the same agency group and prefecture within 100 days. Window closes 2026-07-22.  
  **Happened** 2026-05-21, 38 days later: 大学共同利用機関法人 (08), Aクライストロン用パルスモジュレータ電源システム3台、Bサイラトロン. [JETRO-392145-2026052100360002](https://www.jetro.go.jp/gov_procurement/national/articles/392145/2026052100360002.html)
- **Saw** 2026-06-01: 国立大学法人 (13), ソーシャル・データサイエンス研究科　ＡＩ基盤等調達　一式 | call for comments on draft specification | classes 0024 | sector lab. [source](https://www.jetro.go.jp/gov_procurement/national/articles/393515/2026060100800001.html)  
  **Predicted** If a national body publishes a request for materials or a call for comments on a draft specification for an item, expect the tender notice for the same item name from the same agency group and prefecture within 100 days. Window closes 2026-09-09.  
  **Happened** 2026-07-21, 50 days later: 国立大学法人 (13), ソーシャル・データサイエンス研究科AI基盤. [JETRO-398523-2026072100350001](https://www.jetro.go.jp/gov_procurement/national/articles/398523/2026072100350001.html)
- **Saw** 2026-06-12: 国立研究開発法人量子科学技術研究開発機構 (12), ＳＸイメージングビームライン用楕円偏光アンジュレータの整備　一式 | call for comments on draft specification | classes 0024 | sector lab. [source](https://www.jetro.go.jp/gov_procurement/national/articles/395693/2026061200460001.html)  
  **Predicted** If a national body publishes a request for materials or a call for comments on a draft specification for an item, expect the tender notice for the same item name from the same agency group and prefecture within 100 days. Window closes 2026-09-20.  
  **Happened** 2026-08-13, 62 days later: 国立研究開発法人量子科学技術研究開発機構 (12), SXイメージングビームライン用楕円偏光アンジュレータの整備. [JETRO-400500-2026081300100001](https://www.jetro.go.jp/gov_procurement/national/articles/400500/2026081300100001.html)
- **Saw** 2026-06-16: 国立大学法人 (27), 激光XII号用第三高調波発生ＫＤＰ結晶装置　一式 | call for comments on draft specification | classes 0024 | sector lab. [source](https://www.jetro.go.jp/gov_procurement/national/articles/395862/2026061600560001.html)  
  **Predicted** If a national body publishes a request for materials or a call for comments on a draft specification for an item, expect the tender notice for the same item name from the same agency group and prefecture within 100 days. Window closes 2026-09-24.  
  **Happened** 2026-09-11, 87 days later: 国立大学法人 (27), 激光XII号用第三高調波発生KDP結晶装置. [JETRO-402392-2026091100370001](https://www.jetro.go.jp/gov_procurement/national/articles/402392/2026091100370001.html)

Signals with no tender (false alarms): 2026-02-12 国立大学法人 (40); 2026-04-10 国立大学法人 (14); 2026-05-21 国立研究開発法人物質・材料研究機構 (08).
Tenders with no signal (misses): [JETRO-409357-2026112700510000](https://www.jetro.go.jp/gov_procurement/national/articles/409357/2026112700510000.html) 2026-11-27; [JETRO-409354-2026112700480001](https://www.jetro.go.jp/gov_procurement/national/articles/409354/2026112700480001.html) 2026-11-27; [JETRO-409348-2026112700400001](https://www.jetro.go.jp/gov_procurement/national/articles/409348/2026112700400001.html) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2026-01-05 to 2026-11-27; plus lab/corpus_extra/w4-exhaust-jpkr-jetro-central.jsonl (9650 tenders). Thresholds: lab/bench.py, top of file.
