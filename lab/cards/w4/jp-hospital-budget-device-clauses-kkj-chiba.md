# PARTIAL: Japan: device lines in municipal and prefectural hospital budget bills (scored against the KKJ list of Chiba City)

**Idea.** A Japanese public hospital's budget bill must name each important asset it will buy that year; the tender for that device follows within the fiscal year.
**Rule.** If a hospital budget bill names a device, expect a tender notice from that city or prefecture for the same device class within 260 days of the bill.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** hospital-enterprise budget bills of cities and prefectures (PDF), clause on important asset purchases

**Verdict: PARTIAL.** fails: enough signals (9 scoreable signals (need 30)); fails: beats matched organisations without the signal (lift 17.00 (95% interval 1.13 to 256.57) over a baseline of 0%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2026-03-20: before 89% (8 of 9), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 87 in the file, 9 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 89%: 8 of 9 (95% interval 56% to 98%) |
| Baseline 1: same organisations, random days away from the signal's own window | 1.5% (organisation level; after the signal: 89%; n=9) |
| Baseline 2: matched organisations without the signal | 0% (5 control organisations) |
| Same organisations, same length of time just before the signal | 22% |
| Lift over random days | 13.42 (95% interval 1.22 to 147.61) |
| Lift over matched organisations | 17.00 (95% interval 1.13 to 256.57) |
| Lead time (signal to tender) | median 51.5 days; middle half 28.8 to 118.0; 75% at least 30 days ahead (n=8) |
| Real tenders in scope | 1098; caught 33 (3.0%); missed 1065 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: which budget rows count: only fiscal-2026 rows of buyers the tender register covers, or all rows
Fewer false alarms: keep only the strictest source. Fewer misses: add the looser sources.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | ["FY2026 covered"] | 9 | 89% (8) | 3.0% (33 of 1098) | 13.42 |
| balanced | ["FY2026 covered", "FY2026 not covered"] | 9 | 89% (8) | 3.0% (33 of 1098) | 13.42 |
| wide | ["FY2025 covered", "FY2025 not covered", "FY2026 covered", "FY2026 not covered"] | 18 | 78% (14) | 3.6% (40 of 1098) | 3.63 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 9 scoreable signals (need 30)
- PASS **hit rate**: 89%, 95% interval 56% to 98% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 13.42 (95% interval 1.22 to 147.61) over a baseline of 1.5%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 17.00 (95% interval 1.13 to 256.57) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 87 of 87 dates are estimates; scored 30 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 51.5 days (need 30)
- FAIL **holds after the cut date**: cut 2026-03-20: before 89% (8 of 9), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 14. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 87. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-03-20: before 89% (8 of 9), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 24 organisations in the signals, 1 found as buyers in the corpus (1 exact name, 0 by name inside name, 0 by key words, 0 by national id); 23 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2026-03-20: 千葉市, 人工呼吸器 ((仮称)幕張海浜病院) 1 | hospital-enterprise budget FY2026 | class VENT. [source](https://www.city.chiba.jp/zaiseikyoku/zaisei/zaisei/documents/r8yosansho_byouin.pdf)  
  **Predicted** If a hospital budget bill names a device, expect a tender notice from that city or prefecture for the same device class within 260 days of the bill. Window closes 2026-11-13.  
  **Happened** 2026-05-07, 48 days later: 千葉県千葉市, 人工呼吸器（新生児用）. [kkj:Y2hpYmEvY2hpYmFfY2l0eS8yMDI2LzIwMjYwNTA3XzAzMDA5Cg==](https://www.kkj.go.jp/d/?D=Y2hpYmEvY2hpYmFfY2l0eS8yMDI2LzIwMjYwNTA3XzAzMDA5Cg==&L=ja)
- **Saw** 2026-03-20: 千葉市, 手術台 ((仮称)幕張海浜病院) 1 | hospital-enterprise budget FY2026 | class OR. [source](https://www.city.chiba.jp/zaiseikyoku/zaisei/zaisei/documents/r8yosansho_byouin.pdf)  
  **Predicted** If a hospital budget bill names a device, expect a tender notice from that city or prefecture for the same device class within 260 days of the bill. Window closes 2026-11-13.  
  **Happened** 2026-04-02, 13 days later: 千葉県千葉市, 無影灯. [kkj:Y2hpYmEvY2hpYmFfY2l0eS8yMDI2LzIwMjYwNDAyXzAyOTcyCg==](https://www.kkj.go.jp/d/?D=Y2hpYmEvY2hpYmFfY2l0eS8yMDI2LzIwMjYwNDAyXzAyOTcyCg==&L=ja)
- **Saw** 2026-03-20: 千葉市, 超音波診断装置 ((仮称)幕張海浜病院) 1 | hospital-enterprise budget FY2026 | class US. [source](https://www.city.chiba.jp/zaiseikyoku/zaisei/zaisei/documents/r8yosansho_byouin.pdf)  
  **Predicted** If a hospital budget bill names a device, expect a tender notice from that city or prefecture for the same device class within 260 days of the bill. Window closes 2026-11-13.  
  **Happened** 2026-07-02, 104 days later: 千葉県千葉市, 超音波画像診断装置. [kkj:Y2hpYmEvY2hpYmFfY2l0eS8yMDI2LzIwMjYwNzAyXzAzMTgxCg==](https://www.kkj.go.jp/d/?D=Y2hpYmEvY2hpYmFfY2l0eS8yMDI2LzIwMjYwNzAyXzAzMTgxCg==&L=ja)
- **Saw** 2026-03-20: 千葉市, シーリングペンダント ((仮称)幕張海浜病院) 1 | hospital-enterprise budget FY2026 | class OR. [source](https://www.city.chiba.jp/zaiseikyoku/zaisei/zaisei/documents/r8yosansho_byouin.pdf)  
  **Predicted** If a hospital budget bill names a device, expect a tender notice from that city or prefecture for the same device class within 260 days of the bill. Window closes 2026-11-13.  
  **Happened** 2026-04-02, 13 days later: 千葉県千葉市, 無影灯. [kkj:Y2hpYmEvY2hpYmFfY2l0eS8yMDI2LzIwMjYwNDAyXzAyOTcyCg==](https://www.kkj.go.jp/d/?D=Y2hpYmEvY2hpYmFfY2l0eS8yMDI2LzIwMjYwNDAyXzAyOTcyCg==&L=ja)
- **Saw** 2026-03-20: 千葉市, ロボット手術支援装置 ((仮称)幕張海浜病院) 1 | hospital-enterprise budget FY2026 | class ROBOT. [source](https://www.city.chiba.jp/zaiseikyoku/zaisei/zaisei/documents/r8yosansho_byouin.pdf)  
  **Predicted** If a hospital budget bill names a device, expect a tender notice from that city or prefecture for the same device class within 260 days of the bill. Window closes 2026-11-13.  
  **Happened** 2026-08-27, 160 days later: 千葉県千葉市, 内視鏡手術支援ロボット. [kkj:Y2hpYmEvY2hpYmFfY2l0eS8yMDI2LzIwMjYwODI3XzAzMzAyCg==](https://www.kkj.go.jp/d/?D=Y2hpYmEvY2hpYmFfY2l0eS8yMDI2LzIwMjYwODI3XzAzMzAyCg==&L=ja)

Signals with no tender (false alarms): 2026-03-20 千葉市.
Tenders with no signal (misses): [kkj:Y2hpYmEvY2hpYmFfY2l0eS8yMDI2LzIwMjYxMTI3XzAzNDc2Cg==](https://www.kkj.go.jp/d/?D=Y2hpYmEvY2hpYmFfY2l0eS8yMDI2LzIwMjYxMTI3XzAzNDc2Cg==&L=ja) 2026-11-27; [kkj:Y2hpYmEvY2hpYmFfY2l0eS8yMDI2LzIwMjYxMTI0XzAzNDY4Cg==](https://www.kkj.go.jp/d/?D=Y2hpYmEvY2hpYmFfY2l0eS8yMDI2LzIwMjYxMTI0XzAzNDY4Cg==&L=ja) 2026-11-24; [kkj:Y2hpYmEvY2hpYmFfY2l0eS8yMDI2LzIwMjYxMTI0XzAzNDY5Cg==](https://www.kkj.go.jp/d/?D=Y2hpYmEvY2hpYmFfY2l0eS8yMDI2LzIwMjYxMTI0XzAzNDY5Cg==&L=ja) 2026-11-24.

## Earlier claim
- {"where": "signals/proof/japan-budget-scale.md; japan-upstream.md (same signal, hand-read on 6 plans: 24 of 27 lines, median 162 days)", "n_signals": 21, "hit_rate": 0.67, "median_lead_days": 144, "baseline": 0.1, "verdict": "PARTIAL to PROVEN", "text": "FY2026 rows at register-covered buyers: 14 of 21 (67%) matched by the automatic rule (13 correct on hand-check), median 144 days after the bill; baseline 10% for device classes not in the clause (14 of 134)"}

Corpus: 4,720,359 notices (2,120,847 calls), 2024-01-04 to 2026-11-27; plus lab/corpus_extra/jp-kkj-chiba-city-2024-2026.jsonl (1853 tenders). Thresholds: lab/bench.py, top of file.
