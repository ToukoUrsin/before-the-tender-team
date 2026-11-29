# PROVEN: Japan: works order forecast, notice planned within 4 months -> tender notice (energy works)

**Idea.** A ministry office lists a works job in its mandatory order forecast; the tender notice with the same works name follows from the same office.
**Rule.** If an office lists a energy works job in its order forecast on PPI with the notice planned for the posting month or the three months after it, expect the tender notice with the same works name from the same office within 120 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** PPI 入札情報サービス (JACIC), 発注の見通し（工事）

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 135 in the file, 103 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 57%: 59 of 103 (95% interval 48% to 66%) |
| Baseline 1: same organisations, random days away from the signal's own window | 0% (organisation level; after the signal: 57%; n=103) |
| Baseline 2: matched organisations without the signal | 0% (180 control organisations) |
| Same organisations, same length of time just before the signal | 3.9% |
| Lift over random days | 119.00 (95% interval 7.46 to 1899.42) |
| Lift over matched organisations | 119.00 (95% interval 7.46 to 1899.42) |
| Lead time (signal to tender) | median 45.0 days; middle half 15.5 to 66.5; 64% at least 30 days ahead (n=59) |
| Real tenders in scope | 1383; caught 73 (5.3%); missed 1310 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 60 | 104 | 40% (42) | 4.0% (55 of 1383) | 25.14 |
| balanced | 120 | 103 | 57% (59) | 5.3% (73 of 1383) | 119.00 |
| wide | 180 | 88 | 59% (52) | 5.4% (75 of 1383) | 105.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 103 scoreable signals (need 30)
- PASS **hit rate**: 57%, 95% interval 48% to 66% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 119.00 (95% interval 7.46 to 1899.42) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 119.00 (95% interval 7.46 to 1899.42) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 1 of 135 dates are estimates; scored 0 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 45.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-04-13: before 53% (40 of 75), after 68% (19 of 28)

## Leakage
- Signals with any linked tender: 75. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 4 (6.8%). Signals dated by an archive copy or an estimate: 1. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-04-13: before 53% (40 of 75), after 68% (19 of 28). Holds.

## Organisations
- 81 organisations in the signals, 80 found as buyers in the corpus (80 exact name, 0 by name inside name, 0 by key words, 0 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2026-04-09: 国土交通省北海道開発局 ／ 網走開発建設部本部（本部事業課）, 一般国道２４２号 湧別町外 道路照明設備更新工事. [source](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=2)  
  **Predicted** If an office lists a energy works job in its order forecast on PPI with the notice planned for the posting month or the three months after it, expect the tender notice with the same works name from the same office within 120 days. Window closes 2026-08-07.  
  **Happened** 2026-04-24, 15 days later: 国土交通省北海道開発局 ／ 網走開発建設部本部（本部事業課）, 一般国道242号湧別町外道路照明設備更新工事. [ppi:c3e23e869e3f5c](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=3#ppi:c3e23e869e3f5c)
- **Saw** 2026-04-09: 国土交通省北海道開発局 ／ 胆振農業事務所, 美河地区三石ダム水管理設備製作工事. [source](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=2)  
  **Predicted** If an office lists a energy works job in its order forecast on PPI with the notice planned for the posting month or the three months after it, expect the tender notice with the same works name from the same office within 120 days. Window closes 2026-08-07.  
  **Happened** 2026-04-16, 7 days later: 国土交通省北海道開発局 ／ 胆振農業事務所, 美河地区三石ダム水管理設備製作工事. [ppi:f13086e306940f](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=3#ppi:f13086e306940f)
- **Saw** 2026-04-09: 国土交通省九州地方整備局 ／ 長崎河川国道事務所, 令和８年度長崎南部地区道路照明設備設置工事. [source](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=2)  
  **Predicted** If an office lists a energy works job in its order forecast on PPI with the notice planned for the posting month or the three months after it, expect the tender notice with the same works name from the same office within 120 days. Window closes 2026-08-07.  
  **Happened** 2026-07-17, 99 days later: 国土交通省九州地方整備局 ／ 長崎河川国道事務所, 令和8年度長崎南部地区道路照明設備設置工事. [ppi:8876b3cb19018c](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=3#ppi:8876b3cb19018c)
- **Saw** 2026-04-13: 国土交通省関東地方整備局 ／ 東京第二営繕事務所, 有明の丘基幹的広域防災拠点施設（２６）電気設備改修工事. [source](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=2)  
  **Predicted** If an office lists a energy works job in its order forecast on PPI with the notice planned for the posting month or the three months after it, expect the tender notice with the same works name from the same office within 120 days. Window closes 2026-08-11.  
  **Happened** 2026-06-16, 64 days later: 国土交通省関東地方整備局 ／ 東京第二営繕事務所, 有明の丘基幹的広域防災拠点施設(26)電気設備改修工事. [ppi:16fdc3b83ecaad](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=3#ppi:16fdc3b83ecaad)
- **Saw** 2026-04-14: 国土交通省近畿地方整備局 ／ 兵庫国道事務所, Ｒ８兵庫国道事務所管内道路照明施設設置工事. [source](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=2)  
  **Predicted** If an office lists a energy works job in its order forecast on PPI with the notice planned for the posting month or the three months after it, expect the tender notice with the same works name from the same office within 120 days. Window closes 2026-08-12.  
  **Happened** 2026-05-29, 45 days later: 国土交通省近畿地方整備局 ／ 兵庫国道事務所, R8兵庫国道事務所管内道路照明施設設置工事. [ppi:232a13ab29a407](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=3#ppi:232a13ab29a407)

Signals with no tender (false alarms): 2026-04-09 国土交通省中国地方整備局 ／ 倉吉河川国道事務所; 2026-04-09 国土交通省九州地方整備局 ／ 鹿児島営繕事務所; 2026-04-09 国土交通省北陸地方整備局 ／ 千曲川河川事務所.
Tenders with no signal (misses): [ppi:71f29376bd3189](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=3#ppi:71f29376bd3189) 2026-11-27; [ppi:1fa87169d795ea](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=3#ppi:1fa87169d795ea) 2026-11-27; [ppi:8072399ef32d7e](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=3#ppi:8072399ef32d7e) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-04-01 to 2026-11-27; plus lab/corpus_extra/w4pw-jp-ppi-works-notices.jsonl (16089 tenders). Thresholds: lab/bench.py, top of file.
