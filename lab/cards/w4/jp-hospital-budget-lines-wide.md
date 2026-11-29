# PROVEN: Japan: every line of the important-asset clause in hospital budget bills, 31 buyers, FY2021 to FY2026

**Idea.** A Japanese public hospital's budget bill must list each important asset it will buy in the year; the tender for that item follows within nine months.
**Rule.** If a hospital budget bill names an item in its important-asset clause, expect a tender notice from the same city or prefecture for the same item class within 270 days of the day the bill was public.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** hospital-enterprise budget bills of cities and prefectures (PDF), clause 重要な資産の取得

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 174 in the file, 75 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 49%: 37 of 75 (95% interval 38% to 60%) |
| Baseline 1: same organisations, random days away from the signal's own window | 7.0% (organisation level; after the signal: 49%; n=75) |
| Baseline 2: matched organisations without the signal | 2.9% (48 control organisations) |
| Same organisations, same length of time just before the signal | 8.0% |
| Lift over random days | 6.52 (95% interval 2.88 to 14.77) |
| Lift over matched organisations | 13.89 (95% interval 4.21 to 45.81) |
| Lead time (signal to tender) | median 105.0 days; middle half 69.0 to 168.0; 97% at least 30 days ahead (n=37) |
| Real tenders in scope | 2037; caught 79 (3.9%); missed 1958 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: which lines count: only buyers with the fullest tender list, all buyers with any tender list, or every line (lines we cannot check then count as misses)
Fewer false alarms: keep only the strictest source. Fewer misses: add the looser sources.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | ["A tender list: WTO register and city portal"] | 10 | 90% (9) | 1.5% (30 of 2037) | 19.00 |
| balanced | ["A tender list: WTO register and city portal", "B tender list: WTO register 2026", "C tender list: city or prefecture portal, or the hospital's own tender board", "C tender list: city or prefecture portal, or the hospital's own tender board"] | 75 | 49% (37) | 3.9% (79 of 2037) | 6.52 |
| wide | ["A tender list: WTO register and city portal", "B tender list: WTO register 2026", "C tender list: city or prefecture portal, or the hospital's own tender board", "C tender list: city or prefecture portal, or the hospital's own tender board", "D no tender list for this buyer and year"] | 101 | 38% (38) | 3.9% (80 of 2037) | 6.17 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 75 scoreable signals (need 30)
- PASS **hit rate**: 49%, 95% interval 38% to 60% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 6.52 (95% interval 2.88 to 14.77) over a baseline of 7.0%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 13.89 (95% interval 4.21 to 45.81) over a baseline of 2.9%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 65 of 174 dates are estimates; scored 30 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 105.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-04-03: before 46% (25 of 54), after 57% (12 of 21)

## Leakage
- Signals with any linked tender: 53. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (2.7%). Signals dated by an archive copy or an estimate: 65. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-04-03: before 46% (25 of 54), after 57% (12 of 21). Holds.

## Organisations
- 31 organisations in the signals, 16 found as buyers in the corpus (16 exact name, 0 by name inside name, 0 by key words, 0 by national id); 15 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-02-18: 池田市, 医療情報システム 一式 | 病院事業 budget FY2025, clause on important asset purchases, p. 10 (池田市-2025-病院事業-04). [source](https://www.city.ikeda.osaka.jp/material/files/group/42/R07byoin-yosan.pdf)  
  **Predicted** If a hospital budget bill names an item in its important-asset clause, expect a tender notice from the same city or prefecture for the same item class within 270 days of the day the bill was public. Window closes 2025-11-15.  
  **Happened** 2025-06-03, 105 days later: 池田市, 市立池田病院制限付一般競争入札の実施（医療情報部門システム一式）について. [IKEDAHP-integrated-healthcare-information-system-2025](https://www.hosp.ikeda.osaka.jp/outline/council/integrated_healthcare_information_system_2025/)
- **Saw** 2025-02-26: 千葉市, 放射線治療装置 ( リニアック ) ((仮称)幕張海浜病院) 1 | 病院事業 budget FY2025, clause on important asset purchases, p. 8 (千葉市-2025-病院事業-01). [source](https://www.city.chiba.jp/zaiseikyoku/zaisei/zaisei/documents/03_r7yosansho_byoin.pdf)  
  **Predicted** If a hospital budget bill names an item in its important-asset clause, expect a tender notice from the same city or prefecture for the same item class within 270 days of the day the bill was public. Window closes 2025-11-23.  
  **Happened** 2025-04-10, 43 days later: 千葉市, 放射線治療装置(リニアック). [kkj:Y2hpYmEvY2hpYmFfY2l0eS8yMDI1LzIwMjUwNDEwXzAwMzgyCg==](https://www.city.chiba.jp/somu/somu/somu/kojibunsyo/documents/07byokk0006.pdf)
- **Saw** 2025-04-03: 宇和島市, ウォッシャーディスインフェクター 1式 | 病院事業 budget FY2025, clause on important asset purchases, p. 4 (宇和島市-2025-病院事業-02). [source](https://www.city.uwajima.ehime.jp/uploaded/life/113805_470962_misc.pdf)  
  **Predicted** If a hospital budget bill names an item in its important-asset clause, expect a tender notice from the same city or prefecture for the same item class within 270 days of the day the bill was public. Window closes 2025-12-29.  
  **Happened** 2025-09-18, 168 days later: 宇和島市, M25024 ウォッシャーディスインフェクター. [UWAJIMA-2025-T-029](https://www.uwajima-mh.jp/info/bid/35348)
- **Saw** 2026-02-13: 千葉市, 生理検査システム関連機器( 青葉病院 ) 1 | 病院事業 budget FY2026, clause on important asset purchases, p. 8 (千葉市-2026-病院事業-01). [source](https://www.city.chiba.jp/zaiseikyoku/zaisei/zaisei/documents/r8yosansho_byouin.pdf)  
  **Predicted** If a hospital budget bill names an item in its important-asset clause, expect a tender notice from the same city or prefecture for the same item class within 270 days of the day the bill was public. Window closes 2026-11-10.  
  **Happened** 2026-04-23, 69 days later: 千葉市, 生理検査・採血総合受付システム. [kkj:Y2hpYmEvY2hpYmFfY2l0eS8yMDI2LzIwMjYwNDIzXzAzMDAwCg==](https://www.city.chiba.jp/somu/somu/somu/kojibunsyo/documents/08byokk0033.pdf)
- **Saw** 2026-02-13: 千葉市, ロボット手術支援装置 ((仮称)幕張海浜病院) 1 | 病院事業 budget FY2026, clause on important asset purchases, p. 8 (千葉市-2026-病院事業-03). [source](https://www.city.chiba.jp/zaiseikyoku/zaisei/zaisei/documents/r8yosansho_byouin.pdf)  
  **Predicted** If a hospital budget bill names an item in its important-asset clause, expect a tender notice from the same city or prefecture for the same item class within 270 days of the day the bill was public. Window closes 2026-11-10.  
  **Happened** 2026-08-27, 195 days later: 千葉市, 内視鏡手術支援ロボット. [JETRO-bb296e78296ccf6b](https://www.jetro.go.jp/gov_procurement/local/articles/bb296e78296ccf6b.html)

Signals with no tender (false alarms): 2024-03-15 仙台市 (仙台市-2024-病院事業-02); 2024-03-28 宇和島市 (宇和島市-2024-病院事業-08); 2025-02-18 池田市 (池田市-2025-病院事業-02).
Tenders with no signal (misses): [UWAJIMA-2026-Q-092](https://www.uwajima-mh.jp/info/bid/38756) 2026-11-26; [UWAJIMA-2026-Q-093](https://www.uwajima-mh.jp/info/bid/38756) 2026-11-26; [JETRO-84fdb809edbba336](https://www.jetro.go.jp/gov_procurement/local/articles/84fdb809edbba336.html) 2026-11-24.

## Earlier claim
- {"where": "signals/proof/w4-budget-lines/jp.md", "n_signals": 92, "hit_rate": 0.576, "median_lead_days": 128, "baseline": 0.158, "verdict": "PARTIAL", "text": "own join: 53 of 92 checkable lines followed by a same-class tender within 270 days; item classes not named in the clause at the same buyers: 102 of 644"}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-05-19 to 2026-11-26; plus lab/corpus_extra/w4-budget-lines-jp-tenders.jsonl (10107 tenders). Thresholds: lab/bench.py, top of file.
