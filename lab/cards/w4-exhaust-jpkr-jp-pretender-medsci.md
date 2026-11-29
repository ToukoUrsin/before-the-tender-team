# PROVEN: Japan: pre-tender notices before national medical and scientific tenders (100-day window)

**Idea.** Japanese national bodies must publish a request for materials and a call for comments on the draft specification before a large tender; the tender notice for the same item follows.
**Rule.** If a national body publishes a request for materials or a call for comments on a draft specification for an item, expect the tender notice for the same item name from the same agency group and prefecture within 100 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** JETRO government procurement database, central government register, notice types 04 and 05

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 383 in the file, 305 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 65%: 199 of 305 (95% interval 60% to 70%) |
| Baseline 1: same organisations, random days away from the signal's own window | 9.7% (organisation level; after the signal: 66%; n=297) |
| Baseline 2: matched organisations without the signal | 0% (156 control organisations) |
| Same organisations, same length of time just before the signal | 1.1% |
| Lift over random days | 6.69 (95% interval 4.70 to 9.53) |
| Lift over matched organisations | 399.00 (95% interval 24.98 to 6372.61) |
| Lead time (signal to tender) | median 56.0 days; middle half 47.0 to 69.0; 98% at least 30 days ahead (n=199) |
| Real tenders in scope | 2987; caught 216 (7.2%); missed 2771 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender (100 days fits the one-year register; 240 days is the first card's rule, where no random-day baseline fits)
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 75 | 327 | 55% (180) | 6.3% (187 of 2987) | 5.48 |
| balanced | 100 | 305 | 65% (199) | 7.2% (216 of 2987) | 6.69 |
| wide | 240 | 101 | 90% (91) | 7.6% (226 of 2987) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 305 scoreable signals (need 30)
- PASS **hit rate**: 65%, 95% interval 60% to 70% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 6.69 (95% interval 4.70 to 9.53) over a baseline of 9.7%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 399.00 (95% interval 24.98 to 6372.61) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 56.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-06-11: before 60% (129 of 215), after 78% (70 of 90)

## Leakage
- Signals with any linked tender: 292. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (0.5%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-06-11: before 60% (129 of 215), after 78% (70 of 90). Holds.

## Organisations
- 92 organisations in the signals, 92 found as buyers in the corpus (91 exact name, 0 by name inside name, 1 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2026-01-21: 国立大学法人 (16), PET-CT装置　一式 | call for comments on draft specification | classes 0022|0031 | sector medical. [source](https://www.jetro.go.jp/gov_procurement/national/articles/379266/2026012101140001.html)  
  **Predicted** If a national body publishes a request for materials or a call for comments on a draft specification for an item, expect the tender notice for the same item name from the same agency group and prefecture within 100 days. Window closes 2026-05-01.  
  **Happened** 2026-04-13, 82 days later: 国立大学法人 (16), PET-CT装置. [JETRO-387358-2026041300300001](https://www.jetro.go.jp/gov_procurement/national/articles/387358/2026041300300001.html)
- **Saw** 2026-05-13: 独立行政法人国立病院機構 (25), 内視鏡機器症例単価払契約　一式 | call for comments on draft specification | classes 0022|0031 | sector medical. [source](https://www.jetro.go.jp/gov_procurement/national/articles/391889/2026051300160001.html)  
  **Predicted** If a national body publishes a request for materials or a call for comments on a draft specification for an item, expect the tender notice for the same item name from the same agency group and prefecture within 100 days. Window closes 2026-08-21.  
  **Happened** 2026-06-29, 47 days later: 独立行政法人国立病院機構 (25), 内視鏡機器症例単価払契約. [JETRO-396896-2026062900170001](https://www.jetro.go.jp/gov_procurement/national/articles/396896/2026062900170001.html)
- **Saw** 2026-05-15: 国立研究開発法人理化学研究所 (11), 液体窒素循環装置Ⅱ　一式 | call for comments on draft specification | classes 0024 | sector lab. [source](https://www.jetro.go.jp/gov_procurement/national/articles/391988/2026051500180001.html)  
  **Predicted** If a national body publishes a request for materials or a call for comments on a draft specification for an item, expect the tender notice for the same item name from the same agency group and prefecture within 100 days. Window closes 2026-08-23.  
  **Happened** 2026-06-24, 40 days later: 国立研究開発法人理化学研究所 (11), 液体窒素循環装置II. [JETRO-396733-2026062400100001](https://www.jetro.go.jp/gov_procurement/national/articles/396733/2026062400100001.html)
- **Saw** 2026-05-21: 独立行政法人国立病院機構 (33), 令和８年度医療機器等整備　一式 | call for comments on draft specification | classes 0004|0013|0016|0022|0027|0031|0032 | sector medical. [source](https://www.jetro.go.jp/gov_procurement/national/articles/392235/2026052100520001.html)  
  **Predicted** If a national body publishes a request for materials or a call for comments on a draft specification for an item, expect the tender notice for the same item name from the same agency group and prefecture within 100 days. Window closes 2026-08-29.  
  **Happened** 2026-07-28, 68 days later: 独立行政法人国立病院機構 (33), 令和8年度医療機器整備. [JETRO-399147-2026072800150001](https://www.jetro.go.jp/gov_procurement/national/articles/399147/2026072800150001.html)
- **Saw** 2026-05-26: 国立大学法人 (40), 放射線画像診断システム　一式 | call for comments on draft specification | classes 0022|0031 | sector medical. [source](https://www.jetro.go.jp/gov_procurement/national/articles/393160/2026052600430001.html)  
  **Predicted** If a national body publishes a request for materials or a call for comments on a draft specification for an item, expect the tender notice for the same item name from the same agency group and prefecture within 100 days. Window closes 2026-09-03.  
  **Happened** 2026-07-21, 56 days later: 国立大学法人 (40), A放射線画像診断システム、B生体情報モニタリングシステム、C総合外科手術システム. [JETRO-398851-2026072100470001](https://www.jetro.go.jp/gov_procurement/national/articles/398851/2026072100470001.html)

Signals with no tender (false alarms): 2026-01-05 国立大学法人 (18); 2026-03-27 国立大学法人 (20); 2026-05-11 国立研究開発法人日本原子力研究開発機構 (08).
Tenders with no signal (misses): [JETRO-409422-2026112700360001](https://www.jetro.go.jp/gov_procurement/national/articles/409422/2026112700360001.html) 2026-11-27; [JETRO-409421-2026112700380001](https://www.jetro.go.jp/gov_procurement/national/articles/409421/2026112700380001.html) 2026-11-27; [JETRO-409418-2026112700490001](https://www.jetro.go.jp/gov_procurement/national/articles/409418/2026112700490001.html) 2026-11-27.

## Earlier claim
- {"where": "lab/cards/jp-national-pre-tender-notices.md (first card, window 240 days, classes 22/31/24)", "n_signals": 383, "hit_rate": 0.9, "median_lead_days": 76, "baseline": null, "verdict": "PARTIAL", "text": "91 of 101 scoreable signals followed within 240 days; no random-day baseline could be computed"}

Corpus: 4,720,359 notices (2,120,847 calls), 2026-01-05 to 2026-11-27; plus lab/corpus_extra/w4-exhaust-jpkr-jetro-central.jsonl (9650 tenders). Thresholds: lab/bench.py, top of file.
