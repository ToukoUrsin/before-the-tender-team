# PROVEN: Japan: survey/design order forecast with planned notice month -> tender notice around that month

**Idea.** A ministry office lists a survey or design job (業務) in its mandatory order forecast; the tender notice with the same job name follows from the same office. Design and survey jobs are the step before the works.
**Rule.** If an office lists a survey or design job with a planned notice month in its order forecast on PPI, expect the tender notice with the same job name from the same office within 45 days of the middle of that month.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** PPI 入札情報サービス (JACIC), 発注の見通し（業務）

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 4659 in the file, 3185 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 45%: 1430 of 3185 (95% interval 43% to 47%) |
| Baseline 1: same organisations, random days away from the signal's own window | 0.8% (organisation level; after the signal: 45%; n=3185) |
| Baseline 2: matched organisations without the signal | 0% (145 control organisations) |
| Same organisations, same length of time just before the signal | 3.2% |
| Lift over random days | 57.44 (95% interval 38.77 to 85.10) |
| Lift over matched organisations | 2861.00 (95% interval 178.93 to 45744.85) |
| Lead time (signal to tender) | median 39.0 days; middle half 15.0 to 64.0; 60% at least 30 days ahead (n=1430) |
| Real tenders in scope | 4339; caught 1753 (40%); missed 2586 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how far from the planned month we accept
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | [-20, 20] | 3631 | 36% (1294) | 31% (1352 of 4339) | 38.90 |
| balanced | 45 | 3185 | 45% (1430) | 40% (1753 of 4339) | 57.44 |
| wide | 105 | 2811 | 53% (1487) | 46% (2003 of 4339) | 78.89 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 3185 scoreable signals (need 30)
- PASS **hit rate**: 45%, 95% interval 43% to 47% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 57.44 (95% interval 38.77 to 85.10) over a baseline of 0.8%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 2861.00 (95% interval 178.93 to 45744.85) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 21 of 4659 dates are estimates; scored 0 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 39.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-04-14: before 43% (1054 of 2479), after 53% (376 of 706)

## Leakage
- Signals with any linked tender: 2135. Tender on or before the signal (and none after): 135. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 126 (8.8%). Signals dated by an archive copy or an estimate: 21. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-04-14: before 43% (1054 of 2479), after 53% (376 of 706). Holds.

## Organisations
- 386 organisations in the signals, 372 found as buyers in the corpus (372 exact name, 0 by name inside name, 0 by key words, 0 by national id); 14 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2026-04-09: 国土交通省九州地方整備局 ／ 河川部, 令和８年度有明海流域別下水道整備総合計画検討業務. [source](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=5)  
  **Predicted** If an office lists a survey or design job with a planned notice month in its order forecast on PPI, expect the tender notice with the same job name from the same office within 45 days of the middle of that month. Window closes 2026-05-30.  
  **Happened** 2026-05-18, 39 days later: 国土交通省九州地方整備局 ／ 河川部, 令和8年度有明海流域別下水道整備総合計画検討業務. [ppig:311daa6ad7c68f](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=6#ppig:311daa6ad7c68f)
- **Saw** 2026-04-09: 国土交通省北海道開発局 ／ 帯広農業事務所, 新更別地区 上更別第１幹線排水路数量計算業務. [source](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=5)  
  **Predicted** If an office lists a survey or design job with a planned notice month in its order forecast on PPI, expect the tender notice with the same job name from the same office within 45 days of the middle of that month. Window closes 2026-05-30.  
  **Happened** 2026-04-24, 15 days later: 国土交通省北海道開発局 ／ 帯広農業事務所, 新更別地区上更別第1幹線排水路数量計算業務. [ppig:9df81a61d853fa](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=6#ppig:9df81a61d853fa)
- **Saw** 2026-04-09: 国土交通省九州地方整備局 ／ 宮崎河川国道事務所, 令和８・９年度宮崎管内トンネル点検（その１）業務. [source](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=5)  
  **Predicted** If an office lists a survey or design job with a planned notice month in its order forecast on PPI, expect the tender notice with the same job name from the same office within 45 days of the middle of that month. Window closes 2026-08-29.  
  **Happened** 2026-06-12, 64 days later: 国土交通省九州地方整備局 ／ 宮崎河川国道事務所, 令和8・9年度宮崎管内トンネル点検(その1)業務. [ppig:d52c564a234b34](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=6#ppig:d52c564a234b34)
- **Saw** 2026-04-09: 国土交通省北陸地方整備局 ／ 信濃川河川事務所, 令和８年度信濃川河川事務所土地評価業務. [source](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=5)  
  **Predicted** If an office lists a survey or design job with a planned notice month in its order forecast on PPI, expect the tender notice with the same job name from the same office within 45 days of the middle of that month. Window closes 2026-05-30.  
  **Happened** 2026-04-16, 7 days later: 国土交通省北陸地方整備局 ／ 信濃川河川事務所, 令和8年度信濃川河川事務所土地評価業務. [ppig:73d1ca033f3b4a](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=6#ppig:73d1ca033f3b4a)
- **Saw** 2026-04-09: 国土交通省九州地方整備局 ／ 延岡河川国道事務所, 令和８年度 延岡管内不法占用物件調査等業務. [source](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=5)  
  **Predicted** If an office lists a survey or design job with a planned notice month in its order forecast on PPI, expect the tender notice with the same job name from the same office within 45 days of the middle of that month. Window closes 2026-08-29.  
  **Happened** 2026-07-14, 96 days later: 国土交通省九州地方整備局 ／ 延岡河川国道事務所, 令和8年度延岡管内不法占用物件調査等業務. [ppig:604e01d798ec14](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=6#ppig:604e01d798ec14)

Signals with no tender (false alarms): 2026-04-08 国土交通省大臣官房官庁営繕部 ／ 大臣官房官庁営繕部; 2026-04-09 国土交通省北陸地方整備局 ／ 長岡国道事務所; 2026-04-13 国土交通省関東地方整備局 ／ 東京国道事務所.
Tenders with no signal (misses): [ppig:40283982d8db8b](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=6#ppig:40283982d8db8b) 2026-11-27; [ppig:4e152ad3f5250c](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=6#ppig:4e152ad3f5250c) 2026-11-27; [ppig:9b486c7bef1c74](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=6#ppig:9b486c7bef1c74) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-04-01 to 2026-11-27; plus lab/corpus_extra/w4pw-jp-ppi-design-notices.jsonl (20765 tenders). Thresholds: lab/bench.py, top of file.
