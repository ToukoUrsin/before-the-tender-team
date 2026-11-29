# PROVEN: Japan: pre-tender notices before national tenders, sector IT (100-day window)

**Idea.** Japanese national bodies must publish a request for materials and a call for comments on the draft specification before a large tender; the tender notice for the same item follows.
**Rule.** If a national body publishes a request for materials or a call for comments on a draft specification for an item, expect the tender notice for the same item name from the same agency group and prefecture within 100 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** JETRO government procurement database, central government register, notice types 04 and 05

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 883 in the file, 525 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 53%: 279 of 525 (95% interval 49% to 57%) |
| Baseline 1: same organisations, random days away from the signal's own window | 7.9% (organisation level; after the signal: 53%; n=509) |
| Baseline 2: matched organisations without the signal | 0% (123 control organisations) |
| Same organisations, same length of time just before the signal | 0.7% |
| Lift over random days | 6.59 (95% interval 4.86 to 8.94) |
| Lift over matched organisations | 559.00 (95% interval 34.97 to 8936.08) |
| Lead time (signal to tender) | median 63.0 days; middle half 50.0 to 79.0; 99% at least 30 days ahead (n=279) |
| Real tenders in scope | 6255; caught 308 (4.9%); missed 5947 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender (100 days fits the one-year register; 240 days is the first card's rule, where no random-day baseline fits)
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 75 | 572 | 37% (210) | 3.5% (221 of 6255) | 4.65 |
| balanced | 100 | 525 | 53% (279) | 4.9% (308 of 6255) | 6.59 |
| wide | 240 | 229 | 73% (167) | 6.0% (378 of 6255) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 525 scoreable signals (need 30)
- PASS **hit rate**: 53%, 95% interval 49% to 57% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 6.59 (95% interval 4.86 to 8.94) over a baseline of 7.9%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 559.00 (95% interval 34.97 to 8936.08) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 63.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-06-10: before 52% (193 of 370), after 55% (86 of 155)

## Leakage
- Signals with any linked tender: 408. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-06-10: before 52% (193 of 370), after 55% (86 of 155). Holds.

## Organisations
- 179 organisations in the signals, 178 found as buyers in the corpus (172 exact name, 0 by name inside name, 6 by key words, 0 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2026-01-19: 厚生労働省 (13), 令和８年度情報セキュリティ監査支援業務　一式 | call for comments on draft specification | classes 0027|0071 | sector it. [source](https://www.jetro.go.jp/gov_procurement/national/articles/379055/2026011900630000.html)  
  **Predicted** If a national body publishes a request for materials or a call for comments on a draft specification for an item, expect the tender notice for the same item name from the same agency group and prefecture within 100 days. Window closes 2026-04-29.  
  **Happened** 2026-04-08, 79 days later: 厚生労働省 (13), 令和8年度情報セキュリティ監査支援業務. [JETRO-387170-2026040800070000](https://www.jetro.go.jp/gov_procurement/national/articles/387170/2026040800070000.html)
- **Saw** 2026-02-06: 文部科学省 (13), 教員免許管理システムにおける個人番号活用に関する改修業務（第二期）　一式 | call for comments on draft specification | classes 0027|0071 | sector it. [source](https://www.jetro.go.jp/gov_procurement/national/articles/381470/2026020600750001.html)  
  **Predicted** If a national body publishes a request for materials or a call for comments on a draft specification for an item, expect the tender notice for the same item name from the same agency group and prefecture within 100 days. Window closes 2026-05-17.  
  **Happened** 2026-03-16, 38 days later: 文部科学省 (13), 教員免許管理システムにおける個人番号活用に関する改修業務(第二期). [JETRO-385121-2026031600050001](https://www.jetro.go.jp/gov_procurement/national/articles/385121/2026031600050001.html)
- **Saw** 2026-05-07: 財務省 (13), 令和８年度国税ネットワーク環境のヘルプデスク・運用支援業務の委託　一式 | call for comments on draft specification | classes 0027|0071 | sector it. [source](https://www.jetro.go.jp/gov_procurement/national/articles/390901/2026050700260002.html)  
  **Predicted** If a national body publishes a request for materials or a call for comments on a draft specification for an item, expect the tender notice for the same item name from the same agency group and prefecture within 100 days. Window closes 2026-08-15.  
  **Happened** 2026-07-09, 63 days later: 財務省 (13), 令和8年度国税ネットワーク環境のヘルプデスク・運用支援業務の委託. [JETRO-397809-2026070900010002](https://www.jetro.go.jp/gov_procurement/national/articles/397809/2026070900010002.html)
- **Saw** 2026-05-14: 外務省 (13), ＩＴ資産統合管理ツールライセンス一式 | call for comments on draft specification | classes 0027|0071 | sector it. [source](https://www.jetro.go.jp/gov_procurement/national/articles/391927/2026051400290001.html)  
  **Predicted** If a national body publishes a request for materials or a call for comments on a draft specification for an item, expect the tender notice for the same item name from the same agency group and prefecture within 100 days. Window closes 2026-08-22.  
  **Happened** 2026-07-03, 50 days later: 外務省 (13), IT資産統合管理ツールライセンス. [JETRO-397576-2026070300030001](https://www.jetro.go.jp/gov_procurement/national/articles/397576/2026070300030001.html)
- **Saw** 2026-05-26: 日本郵政公社を承継した機関 (36), ゆうちょ総合情報システムの徳島貯金事務センターにおけるオペレーションの委託 | call for comments on draft specification | classes 0027|0071 | sector it. [source](https://www.jetro.go.jp/gov_procurement/national/articles/393172/2026052600550001.html)  
  **Predicted** If a national body publishes a request for materials or a call for comments on a draft specification for an item, expect the tender notice for the same item name from the same agency group and prefecture within 100 days. Window closes 2026-09-03.  
  **Happened** 2026-08-24, 90 days later: 日本郵政公社を承継した機関 (36), ゆうちょ総合情報システムの徳島貯金事務センターにおけるオペレーションの委託. [JETRO-401234-2026082400350001](https://www.jetro.go.jp/gov_procurement/national/articles/401234/2026082400350001.html)

Signals with no tender (false alarms): 2026-01-09 法務省 (13); 2026-03-09 国立研究開発法人情報通信研究機構 (13); 2026-05-29 厚生労働省 (13).
Tenders with no signal (misses): [JETRO-409429-2026112700010001](https://www.jetro.go.jp/gov_procurement/national/articles/409429/2026112700010001.html) 2026-11-27; [JETRO-409422-2026112700360001](https://www.jetro.go.jp/gov_procurement/national/articles/409422/2026112700360001.html) 2026-11-27; [JETRO-409418-2026112700490001](https://www.jetro.go.jp/gov_procurement/national/articles/409418/2026112700490001.html) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2026-01-05 to 2026-11-27; plus lab/corpus_extra/w4-exhaust-jpkr-jetro-central.jsonl (9650 tenders). Thresholds: lab/bench.py, top of file.
