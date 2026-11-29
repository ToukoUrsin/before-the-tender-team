# PARTIAL: Japan: device lines in municipal and prefectural hospital budget bills (scored against the KKJ list of Chiba City), public dates proven

**Idea.** A Japanese public hospital's budget bill must name each important asset it will buy that year; the tender for that device follows within the fiscal year.
**Rule.** If a hospital budget bill names a device, expect a tender notice from that city or prefecture for the same device class within 260 days of the bill.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** hospital-enterprise budget bills of cities and prefectures (PDF), clause on important asset purchases

**Verdict: PARTIAL.** fails: enough signals (18 scoreable signals (need 30)); fails: holds after the cut date (cut 2026-02-18: before 89% (16 of 18), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 87 in the file, 18 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 89%: 16 of 18 (95% interval 67% to 97%) |
| Baseline 1: same organisations, random days away from the signal's own window | 24% (organisation level; after the signal: 89%; n=18) |
| Baseline 2: matched organisations without the signal | 0% (5 control organisations) |
| Same organisations, same length of time just before the signal | 17% |
| Lift over random days | 3.38 (95% interval 1.54 to 7.42) |
| Lift over matched organisations | 33.00 (95% interval 2.13 to 511.45) |
| Lead time (signal to tender) | median 71.0 days; middle half 43.0 to 139.2; 94% at least 30 days ahead (n=16) |
| Real tenders in scope | 1182; caught 43 (3.6%); missed 1139 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: which Chiba budget rows count: fiscal 2026 only, or fiscal 2025 and 2026
Fewer false alarms: keep only the strictest source. Fewer misses: add the looser sources.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | ["FY2026 covered"] | 9 | 100% (9) | 2.7% (32 of 1182) | 19.00 |
| balanced | ["FY2025 covered", "FY2026 covered"] | 18 | 89% (16) | 3.6% (43 of 1182) | 3.38 |
| wide | ["FY2025 covered", "FY2025 not covered", "FY2026 covered", "FY2026 not covered"] | 18 | 89% (16) | 3.6% (43 of 1182) | 3.38 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 18 scoreable signals (need 30)
- PASS **hit rate**: 89%, 95% interval 67% to 97% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 3.38 (95% interval 1.54 to 7.42) over a baseline of 24%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 33.00 (95% interval 2.13 to 511.45) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 69 of 87 dates are estimates; scored 0 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 71.0 days (need 30)
- FAIL **holds after the cut date**: cut 2026-02-18: before 89% (16 of 18), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 16. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 69. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-02-18: before 89% (16 of 18), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 24 organisations in the signals, 1 found as buyers in the corpus (1 exact name, 0 by name inside name, 0 by key words, 0 by national id); 23 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-02-26: 千葉市, 放射線治療装置 ( リニアック ) ((仮称)幕張海浜病院) 1 | hospital-enterprise budget FY2025 | class LINAC. [source](https://www.city.chiba.jp/zaiseikyoku/zaisei/zaisei/documents/03_r7yosansho_byoin.pdf)  
  **Predicted** If a hospital budget bill names a device, expect a tender notice from that city or prefecture for the same device class within 260 days of the bill. Window closes 2025-11-13.  
  **Happened** 2025-04-10, 43 days later: 千葉県千葉市, 放射線治療装置（リニアック）. [kkj:Y2hpYmEvY2hpYmFfY2l0eS8yMDI1LzIwMjUwNDEwXzAwMzgyCg==](https://www.kkj.go.jp/d/?D=Y2hpYmEvY2hpYmFfY2l0eS8yMDI1LzIwMjUwNDEwXzAwMzgyCg==&L=ja)
- **Saw** 2025-02-26: 千葉市, S P E C T - C T 装置 ((仮称)幕張海浜病院) 1 | hospital-enterprise budget FY2025 | class NUCLEAR. [source](https://www.city.chiba.jp/zaiseikyoku/zaisei/zaisei/documents/03_r7yosansho_byoin.pdf)  
  **Predicted** If a hospital budget bill names a device, expect a tender notice from that city or prefecture for the same device class within 260 days of the bill. Window closes 2025-11-13.  
  **Happened** 2025-08-19, 174 days later: 千葉県千葉市, 安全キャビネット一式. [kkj:Y2hpYmEvY2hpYmFfY2l0eS8yMDI1LzIwMjUwODE5XzAwMTU5Cg==](https://www.kkj.go.jp/d/?D=Y2hpYmEvY2hpYmFfY2l0eS8yMDI1LzIwMjUwODE5XzAwMTU5Cg==&L=ja)
- **Saw** 2026-02-18: 千葉市, 生理検査システム関連機器( 青葉病院 ) 1 | hospital-enterprise budget FY2026 | class PHYSIO. [source](https://www.city.chiba.jp/zaiseikyoku/zaisei/zaisei/documents/r8yosansho_byouin.pdf)  
  **Predicted** If a hospital budget bill names a device, expect a tender notice from that city or prefecture for the same device class within 260 days of the bill. Window closes 2026-11-05.  
  **Happened** 2026-04-23, 64 days later: 千葉県千葉市, 生理検査・採血総合受付システム. [kkj:Y2hpYmEvY2hpYmFfY2l0eS8yMDI2LzIwMjYwNDIzXzAzMDAwCg==](https://www.kkj.go.jp/d/?D=Y2hpYmEvY2hpYmFfY2l0eS8yMDI2LzIwMjYwNDIzXzAzMDAwCg==&L=ja)
- **Saw** 2026-02-18: 千葉市, シーリングペンダント ((仮称)幕張海浜病院) 1 | hospital-enterprise budget FY2026 | class OR. [source](https://www.city.chiba.jp/zaiseikyoku/zaisei/zaisei/documents/r8yosansho_byouin.pdf)  
  **Predicted** If a hospital budget bill names a device, expect a tender notice from that city or prefecture for the same device class within 260 days of the bill. Window closes 2026-11-05.  
  **Happened** 2026-04-02, 43 days later: 千葉県千葉市, 無影灯. [kkj:Y2hpYmEvY2hpYmFfY2l0eS8yMDI2LzIwMjYwNDAyXzAyOTcyCg==](https://www.kkj.go.jp/d/?D=Y2hpYmEvY2hpYmFfY2l0eS8yMDI2LzIwMjYwNDAyXzAyOTcyCg==&L=ja)
- **Saw** 2026-02-18: 千葉市, 超音波診断装置 ((仮称)幕張海浜病院) 1 | hospital-enterprise budget FY2026 | class US. [source](https://www.city.chiba.jp/zaiseikyoku/zaisei/zaisei/documents/r8yosansho_byouin.pdf)  
  **Predicted** If a hospital budget bill names a device, expect a tender notice from that city or prefecture for the same device class within 260 days of the bill. Window closes 2026-11-05.  
  **Happened** 2026-07-02, 134 days later: 千葉県千葉市, 超音波画像診断装置. [kkj:Y2hpYmEvY2hpYmFfY2l0eS8yMDI2LzIwMjYwNzAyXzAzMTgxCg==](https://www.kkj.go.jp/d/?D=Y2hpYmEvY2hpYmFfY2l0eS8yMDI2LzIwMjYwNzAyXzAzMTgxCg==&L=ja)

Signals with no tender (false alarms): 2025-02-26 千葉市; 2025-02-26 千葉市.
Tenders with no signal (misses): [kkj:Y2hpYmEvY2hpYmFfY2l0eS8yMDI2LzIwMjYxMTI3XzAzNDc2Cg==](https://www.kkj.go.jp/d/?D=Y2hpYmEvY2hpYmFfY2l0eS8yMDI2LzIwMjYxMTI3XzAzNDc2Cg==&L=ja) 2026-11-27; [kkj:Y2hpYmEvY2hpYmFfY2l0eS8yMDI2LzIwMjYxMTI0XzAzNDY4Cg==](https://www.kkj.go.jp/d/?D=Y2hpYmEvY2hpYmFfY2l0eS8yMDI2LzIwMjYxMTI0XzAzNDY4Cg==&L=ja) 2026-11-24; [kkj:Y2hpYmEvY2hpYmFfY2l0eS8yMDI2LzIwMjYxMTI0XzAzNDY5Cg==](https://www.kkj.go.jp/d/?D=Y2hpYmEvY2hpYmFfY2l0eS8yMDI2LzIwMjYxMTI0XzAzNDY5Cg==&L=ja) 2026-11-24.

## Earlier claim
- {"where": "signals/proof/japan-budget-scale.md; japan-upstream.md (same signal, hand-read on 6 plans: 24 of 27 lines, median 162 days)", "n_signals": 21, "hit_rate": 0.67, "median_lead_days": 144, "baseline": 0.1, "verdict": "PARTIAL to PROVEN", "text": "FY2026 rows at register-covered buyers: 14 of 21 (67%) matched by the automatic rule (13 correct on hand-check), median 144 days after the bill; baseline 10% for device classes not in the clause (14 of 134)"}

Corpus: 4,720,359 notices (2,120,847 calls), 2024-01-04 to 2026-11-27; plus lab/corpus_extra/jp-kkj-chiba-city-2024-2026.jsonl (1853 tenders). Thresholds: lab/bench.py, top of file.
