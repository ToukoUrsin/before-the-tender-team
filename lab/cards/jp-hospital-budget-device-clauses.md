# PARTIAL: Japan: device lines in municipal and prefectural hospital budget bills

**Idea.** A Japanese public hospital's budget bill must name each important asset it will buy that year; the tender for that device follows within the fiscal year.
**Rule.** If a hospital budget bill names a device, expect a tender notice from that city or prefecture for the same device class within 260 days of the bill.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** hospital-enterprise budget bills of cities and prefectures (PDF), clause on important asset purchases

**Verdict: PARTIAL.** fails: enough signals (24 scoreable signals (need 30)); fails: beats the same organisations on random days (no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window))

| | |
|---|---|
| Signals | 87 in the file, 24 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 58%: 14 of 24 (95% interval 39% to 76%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | 11% (30 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | 4.68 (95% interval 1.57 to 13.97) |
| Lead time (signal to tender) | median 118.0 days; middle half 38.2 to 198.0; 79% at least 30 days ahead (n=14) |
| Real tenders in scope | 672; caught 20 (3.0%); missed 652 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: which budget rows count: only fiscal-2026 rows of buyers the tender register covers, or all rows
Fewer false alarms: keep only the strictest source. Fewer misses: add the looser sources.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | ["FY2026 covered"] | 24 | 58% (14) | 3.0% (20 of 672) | n/a |
| balanced | ["FY2026 covered", "FY2026 not covered"] | 24 | 58% (14) | 3.0% (20 of 672) | n/a |
| wide | ["FY2025 covered", "FY2025 not covered", "FY2026 covered", "FY2026 not covered"] | 24 | 58% (14) | 3.0% (20 of 672) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 24 scoreable signals (need 30)
- PASS **hit rate**: 58%, 95% interval 39% to 76% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **beats matched organisations without the signal**: lift 4.68 (95% interval 1.57 to 13.97) over a baseline of 11%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 87 of 87 dates are estimates; scored 30 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 118.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-03-18: before 42% (5 of 12), after 75% (9 of 12)

## Leakage
- Signals with any linked tender: 14. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 87. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-03-18: before 42% (5 of 12), after 75% (9 of 12). Holds.

## Organisations
- 24 organisations in the signals, 8 found as buyers in the corpus (8 exact name, 0 by name inside name, 0 by key words, 0 by national id); 16 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2026-03-14: 川崎市, 財務会計システム | hospital-enterprise budget FY2026 | class none. [source](https://www.city.kawasaki.jp/830-1/cmsfiles/contents/0000173/173696/r8_yosan.pdf)  
  **Predicted** If a hospital budget bill names a device, expect a tender notice from that city or prefecture for the same device class within 260 days of the bill. Window closes 2026-11-07.  
  **Happened** 2026-09-04, 174 days later: 川崎市, 財務会計システム基盤賃貸借一式. [JETRO-d4243e993387f13e](https://www.jetro.go.jp/gov_procurement/local/articles/d4243e993387f13e.html)
- **Saw** 2026-03-20: 千葉市, 超音波診断装置 ((仮称)幕張海浜病院) 1 | hospital-enterprise budget FY2026 | class US. [source](https://www.city.chiba.jp/zaiseikyoku/zaisei/zaisei/documents/r8yosansho_byouin.pdf)  
  **Predicted** If a hospital budget bill names a device, expect a tender notice from that city or prefecture for the same device class within 260 days of the bill. Window closes 2026-11-13.  
  **Happened** 2026-07-02, 104 days later: 千葉市, 超音波画像診断装置. [JETRO-bfc64bedbfc10ab0](https://www.jetro.go.jp/gov_procurement/local/articles/bfc64bedbfc10ab0.html)
- **Saw** 2026-03-20: 千葉市, 生理検査システム関連機器( 青葉病院 ) 1 | hospital-enterprise budget FY2026 | class PHYSIO. [source](https://www.city.chiba.jp/zaiseikyoku/zaisei/zaisei/documents/r8yosansho_byouin.pdf)  
  **Predicted** If a hospital budget bill names a device, expect a tender notice from that city or prefecture for the same device class within 260 days of the bill. Window closes 2026-11-13.  
  **Happened** 2026-04-23, 34 days later: 千葉市, 生理検査・採血総合受付システム. [JETRO-e3cba96acf2bc2a5](https://www.jetro.go.jp/gov_procurement/local/articles/e3cba96acf2bc2a5.html)
- **Saw** 2026-03-20: 千葉市, 手術台 ((仮称)幕張海浜病院) 1 | hospital-enterprise budget FY2026 | class OR. [source](https://www.city.chiba.jp/zaiseikyoku/zaisei/zaisei/documents/r8yosansho_byouin.pdf)  
  **Predicted** If a hospital budget bill names a device, expect a tender notice from that city or prefecture for the same device class within 260 days of the bill. Window closes 2026-11-13.  
  **Happened** 2026-04-02, 13 days later: 千葉市, 無影灯. [JETRO-93be0dc77757d0a6](https://www.jetro.go.jp/gov_procurement/local/articles/93be0dc77757d0a6.html)
- **Saw** 2026-03-31: 愛知県, 人工心肺装置一式 | hospital-enterprise budget FY2026 | class HLM. [source](https://www5.pref.aichi.jp/kofu/8-g6.pdf)  
  **Predicted** If a hospital budget bill names a device, expect a tender notice from that city or prefecture for the same device class within 260 days of the bill. Window closes 2026-11-24.  
  **Happened** 2026-11-10, 224 days later: 愛知県, 人工心肺装置一式. [JETRO-6bc251587cc6313d](https://www.jetro.go.jp/gov_procurement/local/articles/6bc251587cc6313d.html)

Signals with no tender (false alarms): 2026-03-14 川崎市; 2026-03-18 熊本市; 2026-03-18 熊本市.
Tenders with no signal (misses): [JETRO-97424a08364163ab](https://www.jetro.go.jp/gov_procurement/local/articles/97424a08364163ab.html) 2026-11-25; [JETRO-d6a41181d5811bb4](https://www.jetro.go.jp/gov_procurement/local/articles/d6a41181d5811bb4.html) 2026-11-24; [JETRO-84fdb809edbba336](https://www.jetro.go.jp/gov_procurement/local/articles/84fdb809edbba336.html) 2026-11-24.

## Earlier claim
- {"where": "signals/proof/japan-budget-scale.md; japan-upstream.md (same signal, hand-read on 6 plans: 24 of 27 lines, median 162 days)", "n_signals": 21, "hit_rate": 0.67, "median_lead_days": 144, "baseline": 0.1, "verdict": "PARTIAL to PROVEN", "text": "FY2026 rows at register-covered buyers: 14 of 21 (67%) matched by the automatic rule (13 correct on hand-check), median 144 days after the bill; baseline 10% for device classes not in the clause (14 of 134)"}

Corpus: 4,720,359 notices (2,120,847 calls), 2026-01-05 to 2026-11-26; plus lab/corpus_extra/jp-jetro-local-notices-2026.jsonl (7187 tenders). Thresholds: lab/bench.py, top of file.
