# PROVEN: Japan: works order forecast, notice planned within 4 months -> tender notice (it works)

**Idea.** A ministry office lists a works job in its mandatory order forecast; the tender notice with the same works name follows from the same office.
**Rule.** If an office lists a it works job in its order forecast on PPI with the notice planned for the posting month or the three months after it, expect the tender notice with the same works name from the same office within 120 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** PPI 入札情報サービス (JACIC), 発注の見通し（工事）

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 130 in the file, 106 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 57%: 60 of 106 (95% interval 47% to 66%) |
| Baseline 1: same organisations, random days away from the signal's own window | 0% (organisation level; after the signal: 57%; n=106) |
| Baseline 2: matched organisations without the signal | 0% (181 control organisations) |
| Same organisations, same length of time just before the signal | 2.8% |
| Lift over random days | 121.00 (95% interval 7.58 to 1931.69) |
| Lift over matched organisations | 121.00 (95% interval 7.58 to 1931.69) |
| Lead time (signal to tender) | median 42.0 days; middle half 21.5 to 56.0; 70% at least 30 days ahead (n=60) |
| Real tenders in scope | 1500; caught 66 (4.4%); missed 1434 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 60 | 106 | 46% (49) | 3.7% (55 of 1500) | 29.88 |
| balanced | 120 | 106 | 57% (60) | 4.4% (66 of 1500) | 121.00 |
| wide | 180 | 85 | 60% (51) | 4.7% (71 of 1500) | 69.96 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 106 scoreable signals (need 30)
- PASS **hit rate**: 57%, 95% interval 47% to 66% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 121.00 (95% interval 7.58 to 1931.69) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 121.00 (95% interval 7.58 to 1931.69) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 1 of 130 dates are estimates; scored 0 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 42.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-04-14: before 54% (44 of 81), after 64% (16 of 25)

## Leakage
- Signals with any linked tender: 73. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 5 (8.3%). Signals dated by an archive copy or an estimate: 1. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-04-14: before 54% (44 of 81), after 64% (16 of 25). Holds.

## Organisations
- 85 organisations in the signals, 84 found as buyers in the corpus (84 exact name, 0 by name inside name, 0 by key words, 0 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2026-04-09: 国土交通省九州地方整備局 ／ 福岡国道事務所, 令和８年度 外環状共同溝附帯設備更新工事. [source](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=2)  
  **Predicted** If an office lists a it works job in its order forecast on PPI with the notice planned for the posting month or the three months after it, expect the tender notice with the same works name from the same office within 120 days. Window closes 2026-08-07.  
  **Happened** 2026-05-21, 42 days later: 国土交通省九州地方整備局 ／ 福岡国道事務所, 令和8年度外環状共同溝附帯設備更新工事. [ppi:67f83cd856b5a1](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=3#ppi:67f83cd856b5a1)
- **Saw** 2026-04-09: 国土交通省九州地方整備局 ／ 福岡国道事務所, 令和８年度 福岡国道管内ＣＣＴＶ設備外設置工事. [source](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=2)  
  **Predicted** If an office lists a it works job in its order forecast on PPI with the notice planned for the posting month or the three months after it, expect the tender notice with the same works name from the same office within 120 days. Window closes 2026-08-07.  
  **Happened** 2026-06-04, 56 days later: 国土交通省九州地方整備局 ／ 福岡国道事務所, 令和8年度福岡国道管内CCTV設備外設置工事. [ppi:df0275892194b3](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=3#ppi:df0275892194b3)
- **Saw** 2026-04-09: 国土交通省九州地方整備局 ／ 大分河川国道事務所, 令和８年度大分管内ＣＣＴＶ設備更新工事. [source](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=2)  
  **Predicted** If an office lists a it works job in its order forecast on PPI with the notice planned for the posting month or the three months after it, expect the tender notice with the same works name from the same office within 120 days. Window closes 2026-08-07.  
  **Happened** 2026-06-22, 74 days later: 国土交通省九州地方整備局 ／ 大分河川国道事務所, 令和8年度大分管内CCTV設備更新工事. [ppi:20dd22ab71ec2b](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=3#ppi:20dd22ab71ec2b)
- **Saw** 2026-04-13: 国土交通省関東地方整備局 ／ 千葉国道事務所, Ｒ８国道１２７号遠隔遮断機設置工事. [source](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=2)  
  **Predicted** If an office lists a it works job in its order forecast on PPI with the notice planned for the posting month or the three months after it, expect the tender notice with the same works name from the same office within 120 days. Window closes 2026-08-11.  
  **Happened** 2026-04-20, 7 days later: 国土交通省関東地方整備局 ／ 千葉国道事務所, R8国道127号遠隔遮断機設置工事. [ppi:744a8cab90228c](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=3#ppi:744a8cab90228c)
- **Saw** 2026-07-01: 国土交通省近畿地方整備局 ／ 兵庫国道事務所, Ｒ８国道２号大明石道路情報表示装置設置工事. [source](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=2)  
  **Predicted** If an office lists a it works job in its order forecast on PPI with the notice planned for the posting month or the three months after it, expect the tender notice with the same works name from the same office within 120 days. Window closes 2026-10-29.  
  **Happened** 2026-07-21, 20 days later: 国土交通省近畿地方整備局 ／ 兵庫国道事務所, R8国道2号大明石道路情報表示装置設置工事. [ppi:0e91fd8066e0ce](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=3#ppi:0e91fd8066e0ce)

Signals with no tender (false alarms): 2026-04-09 国土交通省中国地方整備局 ／ 倉吉河川国道事務所; 2026-04-09 国土交通省北陸地方整備局 ／ 羽越河川国道事務所; 2026-04-14 国土交通省近畿地方整備局 ／ 奈良国道事務所.
Tenders with no signal (misses): [ppi:71f29376bd3189](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=3#ppi:71f29376bd3189) 2026-11-27; [ppi:8072399ef32d7e](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=3#ppi:8072399ef32d7e) 2026-11-27; [ppi:10e14889214ae2](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=3#ppi:10e14889214ae2) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-04-01 to 2026-11-27; plus lab/corpus_extra/w4pw-jp-ppi-works-notices.jsonl (16089 tenders). Thresholds: lab/bench.py, top of file.
