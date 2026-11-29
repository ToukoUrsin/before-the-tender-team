# PROVEN: Japan: call for comments on the draft specification before national tenders (100-day window)

**Idea.** Japanese national bodies must publish a request for materials and a call for comments on the draft specification before a large tender; the tender notice for the same item follows.
**Rule.** If a national body publishes a call for comments on a draft specification for an item, expect the tender notice for the same item name from the same agency group and prefecture within 100 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** JETRO government procurement database, central government register, notice types 04 and 05

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 1255 in the file, 799 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 71%: 571 of 799 (95% interval 68% to 74%) |
| Baseline 1: same organisations, random days away from the signal's own window | 5.1% (organisation level; after the signal: 71%; n=775) |
| Baseline 2: matched organisations without the signal | 0.1% (99 control organisations) |
| Same organisations, same length of time just before the signal | 0.9% |
| Lift over random days | 13.83 (95% interval 10.19 to 18.76) |
| Lift over matched organisations | 635.00 (95% interval 80.50 to 5008.79) |
| Lead time (signal to tender) | median 59.0 days; middle half 47.5 to 72.0; 99% at least 30 days ahead (n=571) |
| Real tenders in scope | 7274; caught 656 (9.0%); missed 6618 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender (100 days fits the one-year register; 240 days is the first card's rule, where no random-day baseline fits)
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 75 | 885 | 55% (491) | 7.3% (528 of 7274) | 10.14 |
| balanced | 100 | 799 | 71% (571) | 9.0% (656 of 7274) | 13.83 |
| wide | 240 | 314 | 83% (262) | 10% (748 of 7274) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 799 scoreable signals (need 30)
- PASS **hit rate**: 71%, 95% interval 68% to 74% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 13.83 (95% interval 10.19 to 18.76) over a baseline of 5.1%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 635.00 (95% interval 80.50 to 5008.79) over a baseline of 0.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 59.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-06-16: before 72% (412 of 571), after 70% (159 of 228)

## Leakage
- Signals with any linked tender: 744. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (0.2%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-06-16: before 72% (412 of 571), after 70% (159 of 228). Holds.

## Organisations
- 230 organisations in the signals, 228 found as buyers in the corpus (222 exact name, 0 by name inside name, 6 by key words, 0 by national id); 2 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2026-02-09: 全国健康保険協会 (13), 全国健康保険協会次期間接システム導入に係る要件定義及び調達支援等業務 | call for comments on draft specification | classes 0027|0071 | sector it. [source](https://www.jetro.go.jp/gov_procurement/national/articles/381568/2026020900250000.html)  
  **Predicted** If a national body publishes a call for comments on a draft specification for an item, expect the tender notice for the same item name from the same agency group and prefecture within 100 days. Window closes 2026-05-20.  
  **Happened** 2026-04-09, 59 days later: 全国健康保険協会 (13), 全国健康保険協会次期間接システム導入に係る要件定義支援業務. [JETRO-387246-2026040900070000](https://www.jetro.go.jp/gov_procurement/national/articles/387246/2026040900070000.html)
- **Saw** 2026-04-13: 独立行政法人国立高等専門学校機構 (07), 高分解能核磁気共鳴装置　一式 | call for comments on draft specification | classes 0024 | sector lab. [source](https://www.jetro.go.jp/gov_procurement/national/articles/387390/2026041300530001.html)  
  **Predicted** If a national body publishes a call for comments on a draft specification for an item, expect the tender notice for the same item name from the same agency group and prefecture within 100 days. Window closes 2026-07-22.  
  **Happened** 2026-06-24, 72 days later: 独立行政法人国立高等専門学校機構 (07), 高分解能核磁気共鳴装置. [JETRO-396734-2026062400110001](https://www.jetro.go.jp/gov_procurement/national/articles/396734/2026062400110001.html)
- **Saw** 2026-06-03: 国立研究開発法人量子科学技術研究開発機構 (12), ＸＡＦＳビームライン用光学系・輸送チャンネル機器の整備　一式 | call for comments on draft specification | classes 0024 | sector lab. [source](https://www.jetro.go.jp/gov_procurement/national/articles/394398/2026060300300001.html)  
  **Predicted** If a national body publishes a call for comments on a draft specification for an item, expect the tender notice for the same item name from the same agency group and prefecture within 100 days. Window closes 2026-09-11.  
  **Happened** 2026-08-28, 86 days later: 国立研究開発法人量子科学技術研究開発機構 (12), XAFSビームライン用光学系・輸送チャンネル機器の整備. [JETRO-401415-2026082800160001](https://www.jetro.go.jp/gov_procurement/national/articles/401415/2026082800160001.html)
- **Saw** 2026-06-11: 国立大学法人 (23), 血管撮影システム　一式 | call for comments on draft specification | classes 0022|0031 | sector medical. [source](https://www.jetro.go.jp/gov_procurement/national/articles/394837/2026061100740001.html)  
  **Predicted** If a national body publishes a call for comments on a draft specification for an item, expect the tender notice for the same item name from the same agency group and prefecture within 100 days. Window closes 2026-09-19.  
  **Happened** 2026-07-16, 35 days later: 国立大学法人 (23), 血管撮影システム. [JETRO-398351-2026071600280001](https://www.jetro.go.jp/gov_procurement/national/articles/398351/2026071600280001.html)
- **Saw** 2026-07-23: 国立研究開発法人産業技術総合研究所 (08), 厚膜レジスト対応マスクレス露光装置　一式 | call for comments on draft specification | classes 0024 | sector lab. [source](https://www.jetro.go.jp/gov_procurement/national/articles/398951/2026072300370001.html)  
  **Predicted** If a national body publishes a call for comments on a draft specification for an item, expect the tender notice for the same item name from the same agency group and prefecture within 100 days. Window closes 2026-10-31.  
  **Happened** 2026-09-08, 47 days later: 国立研究開発法人産業技術総合研究所 (08), 厚膜レジスト対応マスクレス露光装置. [JETRO-402216-2026090800220002](https://www.jetro.go.jp/gov_procurement/national/articles/402216/2026090800220002.html)

Signals with no tender (false alarms): 2026-01-06 日本中央競馬会 (13); 2026-03-10 独立行政法人労働者健康安全機構 (28); 2026-06-10 国立研究開発法人情報通信研究機構 (13).
Tenders with no signal (misses): [JETRO-409435-2026112700540000](https://www.jetro.go.jp/gov_procurement/national/articles/409435/2026112700540000.html) 2026-11-27; [JETRO-409429-2026112700010001](https://www.jetro.go.jp/gov_procurement/national/articles/409429/2026112700010001.html) 2026-11-27; [JETRO-409422-2026112700360001](https://www.jetro.go.jp/gov_procurement/national/articles/409422/2026112700360001.html) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2026-01-05 to 2026-11-27; plus lab/corpus_extra/w4-exhaust-jpkr-jetro-central.jsonl (9650 tenders). Thresholds: lab/bench.py, top of file.
