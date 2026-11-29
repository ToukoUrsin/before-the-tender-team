# PROVEN: Japan: works order forecast (発注の見通し) on PPI, notice planned within 4 months -> works tender notice

**Idea.** A ministry office lists a works job in its mandatory order forecast; the tender notice with the same works name follows from the same office.
**Rule.** If a national office lists a works job in its order forecast on PPI with the notice planned for the posting month or the three months after it, expect the tender notice with the same works name from the same office within 120 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** PPI 入札情報サービス (JACIC), 発注の見通し（工事）

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 3014 in the file, 2336 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 58%: 1366 of 2336 (95% interval 56% to 60%) |
| Baseline 1: same organisations, random days away from the signal's own window | 0.5% (organisation level; after the signal: 58%; n=2336) |
| Baseline 2: matched organisations without the signal | 0% (136 control organisations) |
| Same organisations, same length of time just before the signal | 2.6% |
| Lift over random days | 106.49 (95% interval 61.64 to 183.97) |
| Lift over matched organisations | 2733.00 (95% interval 170.95 to 43692.33) |
| Lead time (signal to tender) | median 50.0 days; middle half 21.2 to 77.0; 68% at least 30 days ahead (n=1366) |
| Real tenders in scope | 3211; caught 1614 (50%); missed 1597 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 60 | 2373 | 36% (847) | 33% (1068 of 3211) | 16.73 |
| balanced | 120 | 2336 | 58% (1366) | 50% (1614 of 3211) | 106.49 |
| wide | 180 | 1918 | 61% (1161) | 53% (1698 of 3211) | 78.61 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 2336 scoreable signals (need 30)
- PASS **hit rate**: 58%, 95% interval 56% to 60% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 106.49 (95% interval 61.64 to 183.97) over a baseline of 0.5%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 2733.00 (95% interval 170.95 to 43692.33) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 44 of 3014 dates are estimates; scored 0 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 50.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-04-14: before 57% (1022 of 1793), after 63% (344 of 543)

## Leakage
- Signals with any linked tender: 1727. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 87 (6.4%). Signals dated by an archive copy or an estimate: 44. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-04-14: before 57% (1022 of 1793), after 63% (344 of 543). Holds.

## Organisations
- 324 organisations in the signals, 320 found as buyers in the corpus (320 exact name, 0 by name inside name, 0 by key words, 0 by national id); 4 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2026-04-01: 国土交通省近畿地方整備局 ／ 豊岡河川国道事務所, Ｒ８国道４８３号丹波地区道路維持工事. [source](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=2)  
  **Predicted** If a national office lists a works job in its order forecast on PPI with the notice planned for the posting month or the three months after it, expect the tender notice with the same works name from the same office within 120 days. Window closes 2026-07-30.  
  **Happened** 2026-04-10, 9 days later: 国土交通省近畿地方整備局 ／ 豊岡河川国道事務所, R8国道483号丹波地区道路維持工事. [ppi:ad8b32169205e5](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=3#ppi:ad8b32169205e5)
- **Saw** 2026-04-09: 国土交通省九州地方整備局 ／ 筑後川河川事務所, 巨瀬川田主丸地区下流築堤護岸工事. [source](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=2)  
  **Predicted** If a national office lists a works job in its order forecast on PPI with the notice planned for the posting month or the three months after it, expect the tender notice with the same works name from the same office within 120 days. Window closes 2026-08-07.  
  **Happened** 2026-05-29, 50 days later: 国土交通省九州地方整備局 ／ 筑後川河川事務所, 巨瀬川田主丸地区下流築堤護岸工事. [ppi:bcd173e3802f21](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=3#ppi:bcd173e3802f21)
- **Saw** 2026-04-14: 国土交通省近畿地方整備局 ／ 紀南河川国道事務所, Ｒ８国道４２号紀南管内越波防止対策他工事. [source](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=2)  
  **Predicted** If a national office lists a works job in its order forecast on PPI with the notice planned for the posting month or the three months after it, expect the tender notice with the same works name from the same office within 120 days. Window closes 2026-08-12.  
  **Happened** 2026-06-30, 77 days later: 国土交通省近畿地方整備局 ／ 紀南河川国道事務所, R8国道42号紀南管内越波防止対策他工事. [ppi:4725ad184656c6](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=3#ppi:4725ad184656c6)
- **Saw** 2026-07-01: 国土交通省四国地方整備局 ／ 那賀川河川事務所, 令和８年度 住吉地区河道掘削外（その２）工事. [source](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=2)  
  **Predicted** If a national office lists a works job in its order forecast on PPI with the notice planned for the posting month or the three months after it, expect the tender notice with the same works name from the same office within 120 days. Window closes 2026-10-29.  
  **Happened** 2026-07-22, 21 days later: 国土交通省四国地方整備局 ／ 那賀川河川事務所, 令和8年度住吉地区河道掘削外(その2)工事. [ppi:738a7dcfbc1c5e](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=3#ppi:738a7dcfbc1c5e)
- **Saw** 2026-07-01: 国土交通省四国地方整備局 ／ 大洲河川国道事務所, 令和８ー１０年度 肱川都谷川排水機場基礎（その３）工事. [source](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=2)  
  **Predicted** If a national office lists a works job in its order forecast on PPI with the notice planned for the posting month or the three months after it, expect the tender notice with the same works name from the same office within 120 days. Window closes 2026-10-29.  
  **Happened** 2026-10-09, 100 days later: 国土交通省四国地方整備局 ／ 大洲河川国道事務所, 令和8ー10年度肱川都谷川排水機場基礎(その3)工事. [ppi:c0697f4a5e51e2](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=3#ppi:c0697f4a5e51e2)

Signals with no tender (false alarms): 2026-04-08 国土交通省大臣官房官庁営繕部 ／ 大臣官房官庁営繕部; 2026-04-09 国土交通省北海道開発局 ／ 岩見沢農業事務所; 2026-04-13 国土交通省関東地方整備局 ／ 荒川上流河川事務所.
Tenders with no signal (misses): [ppi:525b6230fb8b15](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=3#ppi:525b6230fb8b15) 2026-11-27; [ppi:79547da40bf7f5](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=3#ppi:79547da40bf7f5) 2026-11-27; [ppi:02bc4ef8bea46c](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=3#ppi:02bc4ef8bea46c) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-04-01 to 2026-11-27; plus lab/corpus_extra/w4pw-jp-ppi-works-notices.jsonl (16089 tenders). Thresholds: lab/bench.py, top of file.
