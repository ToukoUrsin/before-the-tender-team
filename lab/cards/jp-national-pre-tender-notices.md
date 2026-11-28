# PARTIAL: Japan: requests for materials and calls for comments before national medical and scientific tenders

**Idea.** Japanese national bodies must publish a request for materials and a draft-specification notice before a large tender; the tender notice for the same item follows.
**Rule.** If a national body publishes a pre-tender notice for an item, expect the tender notice for the same item name from the same agency group and prefecture within 240 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** JETRO government procurement database, central government register, notice types 04 and 05, item classes 22, 31 and 24

**Verdict: PARTIAL.** fails: beats the same organisations on random days (no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window))

| | |
|---|---|
| Signals | 383 in the file, 101 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 90%: 91 of 101 (95% interval 83% to 95%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | 0% (154 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | 183.00 (95% interval 11.51 to 2908.30) |
| Lead time (signal to tender) | median 76.0 days; middle half 51.5 to 127.0; 98% at least 30 days ahead (n=91) |
| Real tenders in scope | 2961; caught 226 (7.6%); missed 2735 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: which pre-tender step counts: only the later draft-specification notice, or also the earlier request for materials
Fewer false alarms: keep only the strictest source. Fewer misses: add the looser sources.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | ["call for comments on draft specification"] | 68 | 91% (62) | 7.6% (226 of 2961) | n/a |
| balanced | ["call for comments on draft specification", "request for materials"] | 101 | 90% (91) | 7.6% (226 of 2961) | n/a |
| wide | ["call for comments on draft specification", "request for materials"] | 101 | 90% (91) | 7.6% (226 of 2961) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 101 scoreable signals (need 30)
- PASS **hit rate**: 90%, 95% interval 83% to 95% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **beats matched organisations without the signal**: lift 183.00 (95% interval 11.51 to 2908.30) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 76.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-03-11: before 89% (63 of 71), after 93% (28 of 30)

## Leakage
- Signals with any linked tender: 291. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (1.1%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-03-11: before 89% (63 of 71), after 93% (28 of 30). Holds.

## Organisations
- 92 organisations in the signals, 92 found as buyers in the corpus (91 exact name, 0 by name inside name, 1 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2026-01-06: 国立大学法人 (15), 内視鏡手術支援ロボット　一式 | call for comments on draft specification | classes 0022|0031. [source](https://www.jetro.go.jp/gov_procurement/national/articles/377553/2026010601110001.html)  
  **Predicted** If a national body publishes a pre-tender notice for an item, expect the tender notice for the same item name from the same agency group and prefecture within 240 days. Window closes 2026-09-03.  
  **Happened** 2026-02-26, 51 days later: 国立大学法人 (15), 内視鏡手術支援ロボット. [JETRO-383279-2026022600230001](https://www.jetro.go.jp/gov_procurement/national/articles/383279/2026022600230001.html)
- **Saw** 2026-01-07: 国立研究開発法人産業技術総合研究所 (08), KrFステッパー　一式 | call for comments on draft specification | classes 0024. [source](https://www.jetro.go.jp/gov_procurement/national/articles/377706/2026010701370001.html)  
  **Predicted** If a national body publishes a pre-tender notice for an item, expect the tender notice for the same item name from the same agency group and prefecture within 240 days. Window closes 2026-09-04.  
  **Happened** 2026-02-18, 42 days later: 国立研究開発法人産業技術総合研究所 (08), KrFステッパー. [JETRO-382394-2026021800300001](https://www.jetro.go.jp/gov_procurement/national/articles/382394/2026021800300001.html)
- **Saw** 2026-03-06: 国立大学法人 (42), 極低温立体構造解析システム　一式 | call for comments on draft specification | classes 0024. [source](https://www.jetro.go.jp/gov_procurement/national/articles/384134/2026030600360001.html)  
  **Predicted** If a national body publishes a pre-tender notice for an item, expect the tender notice for the same item name from the same agency group and prefecture within 240 days. Window closes 2026-11-01.  
  **Happened** 2026-05-21, 76 days later: 国立大学法人 (42), 極低温立体構造解析システム. [JETRO-392212-2026052100330001](https://www.jetro.go.jp/gov_procurement/national/articles/392212/2026052100330001.html)
- **Saw** 2026-03-16: 国立大学法人 (15), 自動注射薬払出システム　一式 | request for materials | classes 0022|0031. [source](https://www.jetro.go.jp/gov_procurement/national/articles/385154/2026031600460001.html)  
  **Predicted** If a national body publishes a pre-tender notice for an item, expect the tender notice for the same item name from the same agency group and prefecture within 240 days. Window closes 2026-11-11.  
  **Happened** 2026-07-21, 127 days later: 国立大学法人 (15), 自動注射薬払出システム. [JETRO-398531-2026072100390001](https://www.jetro.go.jp/gov_procurement/national/articles/398531/2026072100390001.html)
- **Saw** 2026-04-01: 国立大学法人 (04), 最先端ＡＩ内視鏡システム　一式 | request for materials | classes 0022|0031. [source](https://www.jetro.go.jp/gov_procurement/national/articles/386330/2026040100610001.html)  
  **Predicted** If a national body publishes a pre-tender notice for an item, expect the tender notice for the same item name from the same agency group and prefecture within 240 days. Window closes 2026-11-27.  
  **Happened** 2026-08-26, 147 days later: 国立大学法人 (04), 最先端AI内視鏡システム. [JETRO-401318-2026082600230001](https://www.jetro.go.jp/gov_procurement/national/articles/401318/2026082600230001.html)

Signals with no tender (false alarms): 2026-01-14 独立行政法人国立病院機構 (26); 2026-02-03 独立行政法人国立病院機構 (13); 2026-02-20 国立大学法人 (10).
Tenders with no signal (misses): [JETRO-409344-2026112700350000](https://www.jetro.go.jp/gov_procurement/national/articles/409344/2026112700350000.html) 2026-11-27; [JETRO-409422-2026112700360001](https://www.jetro.go.jp/gov_procurement/national/articles/409422/2026112700360001.html) 2026-11-27; [JETRO-409346-2026112700370001](https://www.jetro.go.jp/gov_procurement/national/articles/409346/2026112700370001.html) 2026-11-27.

## Earlier claim
- {"where": "signals/proof/us-japan-identifiers.md; proof/us-japan-identifiers/out/jp_pairs.csv", "n_signals": 383, "hit_rate": 0.76, "median_lead_days": 131, "baseline": null, "verdict": "PROVEN (Japan)", "text": "291 signal to tender pairs and 92 signals still open; request for materials to tender: median 131 days (IQR 115 to 148); call for comments to tender: median 56 days (IQR 47 to 70); only 208 of 1,551 tenders since April had such a prior notice"}

Corpus: 4,720,359 notices (2,120,847 calls), 2026-01-05 to 2026-11-27; plus lab/corpus_extra/jp-jetro-central-notices-2026.jsonl (9333 tenders). Thresholds: lab/bench.py, top of file.
