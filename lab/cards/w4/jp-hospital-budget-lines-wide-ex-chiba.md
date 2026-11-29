# PARTIAL: Japan: every line of the important-asset clause in hospital budget bills, 31 buyers, FY2021 to FY2026 (Chiba City left out)

**Idea.** A Japanese public hospital's budget bill must list each important asset it will buy in the year; the tender for that item follows within nine months.
**Rule.** If a hospital budget bill names an item in its important-asset clause, expect a tender notice from the same city or prefecture for the same item class within 270 days of the day the bill was public.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** hospital-enterprise budget bills of cities and prefectures (PDF), clause 重要な資産の取得

**Verdict: PARTIAL.** fails: complete signal list (only signals already matched to a tender: no hit rate can be computed); fails: hit rate (36%, 95% interval 24% to 49% (lower end must reach 10%); not a hit rate, the list holds only signals someone already matched)

| | |
|---|---|
| Signals | 154 in the file, 56 can be scored (window closed, source link present, inside the corpus) **matched pairs only: no hit rate** |
| A matching tender followed | 36%: 20 of 56 (95% interval 24% to 49%) |
| Baseline 1: same organisations, random days away from the signal's own window | 7.6% (organisation level; after the signal: 36%; n=56) |
| Baseline 2: matched organisations without the signal | 4.3% (48 control organisations) |
| Same organisations, same length of time just before the signal | 7.1% |
| Lift over random days | 4.30 (95% interval 1.70 to 10.87) |
| Lift over matched organisations | 7.07 (95% interval 2.19 to 22.86) |
| Lead time (signal to tender) | median 148.0 days; middle half 99.5 to 171.8; 100% at least 30 days ahead (n=20) |
| Real tenders in scope | 1424; caught 40 (2.8%); missed 1384 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: which lines count: only buyers with the fullest tender list, all buyers with any tender list, or every line (lines we cannot check then count as misses)
Fewer false alarms: keep only the strictest source. Fewer misses: add the looser sources.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | ["A tender list: WTO register and city portal"] | 1 | 0% (0) | 0% (0 of 1424) | 1.00 |
| balanced | ["A tender list: WTO register and city portal", "B tender list: WTO register 2026", "C tender list: city or prefecture portal, or the hospital's own tender board", "C tender list: city or prefecture portal, or the hospital's own tender board"] | 56 | 36% (20) | 2.8% (40 of 1424) | 4.30 |
| wide | ["A tender list: WTO register and city portal", "B tender list: WTO register 2026", "C tender list: city or prefecture portal, or the hospital's own tender board", "C tender list: city or prefecture portal, or the hospital's own tender board", "D no tender list for this buyer and year"] | 81 | 26% (21) | 2.9% (41 of 1424) | 4.07 |

## Checks
- FAIL **complete signal list**: only signals already matched to a tender: no hit rate can be computed
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 56 scoreable signals (need 30)
- FAIL **hit rate**: 36%, 95% interval 24% to 49% (lower end must reach 10%); not a hit rate, the list holds only signals someone already matched
- PASS **beats the same organisations on random days**: lift 4.30 (95% interval 1.70 to 10.87) over a baseline of 7.6%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 7.07 (95% interval 2.19 to 22.86) over a baseline of 4.3%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 65 of 154 dates are estimates; scored 30 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 148.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-03-22: before 38% (15 of 40), after 31% (5 of 16)

## Leakage
- Signals with any linked tender: 36. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 65. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-03-22: before 38% (15 of 40), after 31% (5 of 16). Holds.

## Organisations
- 30 organisations in the signals, 15 found as buyers in the corpus (15 exact name, 0 by name inside name, 0 by key words, 0 by national id); 15 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-04-08: 町田市, デジタルX線TVシステム機器 1 | 病院事業 budget FY2022, clause on important asset purchases, p. 4 (町田市-2022-病院事業-03). [source](https://machida-city-hospital-tokyo.jp/media/yosan2022.pdf)  
  **Predicted** If a hospital budget bill names an item in its important-asset clause, expect a tender notice from the same city or prefecture for the same item class within 270 days of the day the bill was public. Window closes 2023-01-03.  
  **Happened** 2022-09-26, 171 days later: 町田市, デジタルX線テレビシステム 購入. [MACHIDA-2022-ffe9ca](https://machida-city-hospital-tokyo.jp/agreement/2022/)
- **Saw** 2023-03-15: 仙台市, 血管造影装置 一式 | 病院事業 budget FY2023, clause on important asset purchases, p. 6 (仙台市-2023-病院事業-01). [source](https://hospital.city.sendai.jp/wp-content/uploads/2023/03/5yosan.pdf)  
  **Predicted** If a hospital budget bill names an item in its important-asset clause, expect a tender notice from the same city or prefecture for the same item class within 270 days of the day the bill was public. Window closes 2023-12-10.  
  **Happened** 2023-05-15, 61 days later: 仙台市, 血管造影装置. [SENDAIHP-20230515-0eb7a5](https://web.archive.org/web/20250607124732id_/https://hospital.city.sendai.jp/keiyaku.html)
- **Saw** 2024-03-15: 仙台市, CT撮影装置 一式 | 病院事業 budget FY2024, clause on important asset purchases, p. 6 (仙台市-2024-病院事業-03). [source](https://hospital.city.sendai.jp/wp-content/uploads/2024/03/6yosan.pdf)  
  **Predicted** If a hospital budget bill names an item in its important-asset clause, expect a tender notice from the same city or prefecture for the same item class within 270 days of the day the bill was public. Window closes 2024-12-10.  
  **Happened** 2024-10-25, 224 days later: 仙台市, コンピュータ断層撮影装置. [SENDAIHP-20241025-abf1e9](https://web.archive.org/web/20260215045254id_/https://hospital.city.sendai.jp/keiyaku.html)
- **Saw** 2024-03-23: 町田市, 心臓超音波診断装置 1 | 病院事業 budget FY2024, clause on important asset purchases, p. 4 (町田市-2024-病院事業-01). [source](https://machida-city-hospital-tokyo.jp/media/yosan2024.pdf)  
  **Predicted** If a hospital budget bill names an item in its important-asset clause, expect a tender notice from the same city or prefecture for the same item class within 270 days of the day the bill was public. Window closes 2024-12-18.  
  **Happened** 2024-08-15, 145 days later: 町田市, 汎用超音波画像診断装置購入その2. [MACHIDA-2024-480273](https://machida-city-hospital-tokyo.jp/agreement/2024/)
- **Saw** 2025-04-03: 宇和島市, 核医学診断装置 1式 | 病院事業 budget FY2025, clause on important asset purchases, p. 4 (宇和島市-2025-病院事業-01). [source](https://www.city.uwajima.ehime.jp/uploaded/life/113805_470962_misc.pdf)  
  **Predicted** If a hospital budget bill names an item in its important-asset clause, expect a tender notice from the same city or prefecture for the same item class within 270 days of the day the bill was public. Window closes 2025-12-29.  
  **Happened** 2025-07-04, 92 days later: 宇和島市, M25013 核医学診断装置. [UWAJIMA-2025-T-011](https://www.uwajima-mh.jp/info/bid/35348)

Signals with no tender (false alarms): 2024-03-15 仙台市 (仙台市-2024-病院事業-02); 2025-04-03 宇和島市 (宇和島市-2025-病院事業-04); 2026-02-09 熊本市 (熊本市-2026-病院事業-04).
Tenders with no signal (misses): [UWAJIMA-2026-Q-092](https://www.uwajima-mh.jp/info/bid/38756) 2026-11-26; [UWAJIMA-2026-Q-093](https://www.uwajima-mh.jp/info/bid/38756) 2026-11-26; [JETRO-84fdb809edbba336](https://www.jetro.go.jp/gov_procurement/local/articles/84fdb809edbba336.html) 2026-11-24.

## Earlier claim
- {"where": "signals/proof/w4-budget-lines/jp.md", "n_signals": 61, "hit_rate": 0.393, "median_lead_days": 160.0, "baseline": 0.117, "verdict": "PARTIAL", "text": "own join without Chiba City, closed windows only: 24 of 61 checkable lines followed by a same-class tender within 270 days; item classes not named in the clause at the same buyers: 64 of 545"}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-05-19 to 2026-11-26; plus lab/corpus_extra/w4-budget-lines-jp-tenders.jsonl (10107 tenders). Thresholds: lab/bench.py, top of file.
