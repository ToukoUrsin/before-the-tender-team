# PARTIAL: Japan: device lines in hospital budget bills, buyers with a tender list back to 2021 (千葉市)

**Idea.** A Japanese public hospital's budget bill must name each important asset it will buy that year; the tender for that device follows within the fiscal year.
**Rule.** If a hospital budget bill names a device, expect a tender notice from that city or prefecture for the same device class within 260 days of the bill.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** hospital-enterprise budget bills of cities and prefectures (PDF), clause on important asset purchases

**Verdict: PARTIAL.** fails: enough signals (25 scoreable signals (need 30)); fails: holds after the cut date (cut 2026-03-20: before 80% (20 of 25), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 25 in the file, 25 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 80%: 20 of 25 (95% interval 61% to 91%) |
| Baseline 1: same organisations, random days away from the signal's own window | 14% (organisation level; after the signal: 80%; n=25) |
| Baseline 2: matched organisations without the signal | 0% (5 control organisations) |
| Same organisations, same length of time just before the signal | 28% |
| Lift over random days | 5.07 (95% interval 2.02 to 12.68) |
| Lift over matched organisations | 41.00 (95% interval 2.62 to 642.82) |
| Lead time (signal to tender) | median 90.0 days; middle half 37.8 to 172.2; 85% at least 30 days ahead (n=20) |
| Real tenders in scope | 2946; caught 47 (1.6%); missed 2899 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 120 | 25 | 44% (11) | 0.7% (20 of 2946) | 3.48 |
| balanced | 238 | 25 | 80% (20) | 1.6% (47 of 2946) | 5.07 |
| wide | 365 | 16 | 81% (13) | 1.7% (49 of 2946) | 4.37 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 25 scoreable signals (need 30)
- PASS **hit rate**: 80%, 95% interval 61% to 91% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 5.07 (95% interval 2.02 to 12.68) over a baseline of 14%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 41.00 (95% interval 2.62 to 642.82) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 25 of 25 dates are estimates; scored 30 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 90.0 days (need 30)
- FAIL **holds after the cut date**: cut 2026-03-20: before 80% (20 of 25), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 21. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 25. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-03-20: before 80% (20 of 25), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 2 organisations in the signals, 2 found as buyers in the corpus (2 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-03-20: 千葉市, 病院情報システム院内ネットワーク（青葉病院） | hospital-enterprise budget FY2022 | class EHR | clause read by hand. [source](https://www.city.chiba.jp/zaiseikyoku/zaisei/zaisei/documents/r4byouin.pdf)  
  **Predicted** If a hospital budget bill names a device, expect a tender notice from that city or prefecture for the same device class within 260 days of the bill. Window closes 2022-11-13.  
  **Happened** 2022-09-12, 176 days later: 千葉市, 千葉市立青葉病院情報システム用モニタ. [KKJ-64915b23346915d3](https://www.city.chiba.jp/somu/somu/somu/kojibunsyo/documents/04byokk019.pdf)
- **Saw** 2024-03-22: 千葉市, 超電導磁石式全身用 M R 装置 (青葉病院) 1 | hospital-enterprise budget FY2024 | class MRI. [source](https://www.city.chiba.jp/zaiseikyoku/zaisei/zaisei/documents/byouinnzigyoukaikei.pdf)  
  **Predicted** If a hospital budget bill names a device, expect a tender notice from that city or prefecture for the same device class within 260 days of the bill. Window closes 2024-11-15.  
  **Happened** 2024-09-09, 171 days later: 千葉市, 超電導磁石式全身用MR装置一式. [KKJ-2762f80a913118c0](https://www.city.chiba.jp/somu/somu/somu/kojibunsyo/documents/06byokk09.pdf)
- **Saw** 2025-03-07: 千葉市, M R I 装置 ((仮称)幕張海浜病院) 1 | hospital-enterprise budget FY2025 | class MRI. [source](https://www.city.chiba.jp/zaiseikyoku/zaisei/zaisei/documents/03_r7yosansho_byoin.pdf)  
  **Predicted** If a hospital budget bill names a device, expect a tender notice from that city or prefecture for the same device class within 260 days of the bill. Window closes 2025-10-31.  
  **Happened** 2025-05-22, 76 days later: 千葉市, MRI(超電導磁気共鳴診断装置). [KKJ-906b64f7e0625f83](https://www.city.chiba.jp/somu/somu/somu/kojibunsyo/documents/07byokk0009.pdf)
- **Saw** 2026-03-20: 千葉市, 生理検査システム関連機器( 青葉病院 ) 1 | hospital-enterprise budget FY2026 | class PHYSIO. [source](https://www.city.chiba.jp/zaiseikyoku/zaisei/zaisei/documents/r8yosansho_byouin.pdf)  
  **Predicted** If a hospital budget bill names a device, expect a tender notice from that city or prefecture for the same device class within 260 days of the bill. Window closes 2026-11-13.  
  **Happened** 2026-04-23, 34 days later: 千葉市, 生理検査・採血総合受付システム. [KKJ-116c2913848b45ba](https://www.city.chiba.jp/somu/somu/somu/kojibunsyo/documents/08byokk0033.pdf)
- **Saw** 2026-03-20: 千葉市, 手術台 ((仮称)幕張海浜病院) 1 | hospital-enterprise budget FY2026 | class OR. [source](https://www.city.chiba.jp/zaiseikyoku/zaisei/zaisei/documents/r8yosansho_byouin.pdf)  
  **Predicted** If a hospital budget bill names a device, expect a tender notice from that city or prefecture for the same device class within 260 days of the bill. Window closes 2026-11-13.  
  **Happened** 2026-04-02, 13 days later: 千葉市, 無影灯. [KKJ-49fd0d3784aaf063](https://www.city.chiba.jp/somu/somu/somu/kojibunsyo/documents/08byokk0026.pdf)

Signals with no tender (false alarms): 2025-03-07 千葉市; 2025-03-07 千葉市; 2025-03-07 千葉市.
Tenders with no signal (misses): [KKJ-0c21a0c0782e0a80](https://www.city.chiba.jp/somu/somu/somu/kojibunsyo/documents/08kk0873.pdf) 2026-11-27; [KKJ-cf82dd9aef689ca5](https://www.city.chiba.jp/somu/somu/somu/kojibunsyo/documents/08kk0864.pdf) 2026-11-24; [KKJ-572823571f479dc0](https://www.city.chiba.jp/somu/somu/somu/kojibunsyo/documents/08kk0863.pdf) 2026-11-24.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-04-01 to 2026-11-27; plus lab/corpus_extra/w4-near-miss-jp-local-notices.jsonl (3351 tenders). Thresholds: lab/bench.py, top of file.
