# PROVEN: Japan: works order forecast, notice planned within 4 months -> tender notice (transport works)

**Idea.** A ministry office lists a works job in its mandatory order forecast; the tender notice with the same works name follows from the same office.
**Rule.** If an office lists a transport works job in its order forecast on PPI with the notice planned for the posting month or the three months after it, expect the tender notice with the same works name from the same office within 120 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** PPI 入札情報サービス (JACIC), 発注の見通し（工事）

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 915 in the file, 695 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 57%: 397 of 695 (95% interval 53% to 61%) |
| Baseline 1: same organisations, random days away from the signal's own window | 0.7% (organisation level; after the signal: 57%; n=695) |
| Baseline 2: matched organisations without the signal | 0% (188 control organisations) |
| Same organisations, same length of time just before the signal | 2.0% |
| Lift over random days | 76.93 (95% interval 32.51 to 182.06) |
| Lift over matched organisations | 795.00 (95% interval 49.74 to 12707.56) |
| Lead time (signal to tender) | median 54.0 days; middle half 27.0 to 83.0; 73% at least 30 days ahead (n=397) |
| Real tenders in scope | 2517; caught 470 (19%); missed 2047 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 60 | 708 | 34% (239) | 12% (300 of 2517) | 14.31 |
| balanced | 120 | 695 | 57% (397) | 19% (470 of 2517) | 76.93 |
| wide | 180 | 563 | 58% (329) | 20% (494 of 2517) | 68.76 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 695 scoreable signals (need 30)
- PASS **hit rate**: 57%, 95% interval 53% to 61% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 76.93 (95% interval 32.51 to 182.06) over a baseline of 0.7%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 795.00 (95% interval 49.74 to 12707.56) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 17 of 915 dates are estimates; scored 0 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 54.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-04-24: before 56% (272 of 486), after 60% (125 of 209)

## Leakage
- Signals with any linked tender: 502. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 26 (6.5%). Signals dated by an archive copy or an estimate: 17. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-04-24: before 56% (272 of 486), after 60% (125 of 209). Holds.

## Organisations
- 183 organisations in the signals, 181 found as buyers in the corpus (181 exact name, 0 by name inside name, 0 by key words, 0 by national id); 2 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2026-04-09: 国土交通省中国地方整備局 ／ 浜田河川国道事務所, 令和８年度福光・浅利道路黒松地区外整備工事. [source](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=2)  
  **Predicted** If an office lists a transport works job in its order forecast on PPI with the notice planned for the posting month or the three months after it, expect the tender notice with the same works name from the same office within 120 days. Window closes 2026-08-07.  
  **Happened** 2026-06-02, 54 days later: 国土交通省中国地方整備局 ／ 浜田河川国道事務所, 令和8年度福光・浅利道路黒松地区外整備工事(取りやめ). [ppi:d9879a6778ef50](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=3#ppi:d9879a6778ef50)
- **Saw** 2026-04-09: 国土交通省四国地方整備局 ／ 土佐国道事務所, 令和８年度 土佐管内トンネル補修工事. [source](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=2)  
  **Predicted** If an office lists a transport works job in its order forecast on PPI with the notice planned for the posting month or the three months after it, expect the tender notice with the same works name from the same office within 120 days. Window closes 2026-08-07.  
  **Happened** 2026-07-01, 83 days later: 国土交通省四国地方整備局 ／ 土佐国道事務所, 令和8年度土佐管内トンネル補修工事. [ppi:7cbbc5e3267a6b](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=3#ppi:7cbbc5e3267a6b)
- **Saw** 2026-04-14: 国土交通省近畿地方整備局 ／ 滋賀国道事務所, Ｒ８国道８号鳥居本地区歩道整備他工事. [source](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=2)  
  **Predicted** If an office lists a transport works job in its order forecast on PPI with the notice planned for the posting month or the three months after it, expect the tender notice with the same works name from the same office within 120 days. Window closes 2026-08-12.  
  **Happened** 2026-04-24, 10 days later: 国土交通省近畿地方整備局 ／ 滋賀国道事務所, R8国道8号鳥居本地区歩道整備他工事. [ppi:328d5dd7b94e6c](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=3#ppi:328d5dd7b94e6c)
- **Saw** 2026-07-01: 国土交通省近畿地方整備局 ／ 紀南河川国道事務所, Ｒ８紀勢道防護柵設置工事. [source](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=2)  
  **Predicted** If an office lists a transport works job in its order forecast on PPI with the notice planned for the posting month or the three months after it, expect the tender notice with the same works name from the same office within 120 days. Window closes 2026-10-29.  
  **Happened** 2026-07-28, 27 days later: 国土交通省近畿地方整備局 ／ 紀南河川国道事務所, R8紀勢道防護柵設置工事. [ppi:4afd8eb8b9557b](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=3#ppi:4afd8eb8b9557b)
- **Saw** 2026-07-06: 国土交通省中国地方整備局 ／ 福山河川国道事務所, 令和８年度福山道路地頭分第１高架橋鋼第２上部工事. [source](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=2)  
  **Predicted** If an office lists a transport works job in its order forecast on PPI with the notice planned for the posting month or the three months after it, expect the tender notice with the same works name from the same office within 120 days. Window closes 2026-11-03.  
  **Happened** 2026-10-19, 105 days later: 国土交通省中国地方整備局 ／ 福山河川国道事務所, 令和8年度福山道路地頭分第1高架橋鋼第2上部工事. [ppi:18b849981e582d](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=3#ppi:18b849981e582d)

Signals with no tender (false alarms): 2026-04-09 国土交通省中国地方整備局 ／ 三次河川国道事務所; 2026-04-09 国土交通省北海道開発局 ／ 士別道路事務所; 2026-04-13 国土交通省関東地方整備局 ／ 首都国道事務所.
Tenders with no signal (misses): [ppi:71f29376bd3189](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=3#ppi:71f29376bd3189) 2026-11-27; [ppi:8072399ef32d7e](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=3#ppi:8072399ef32d7e) 2026-11-27; [ppi:271854074750f5](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=3#ppi:271854074750f5) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-04-01 to 2026-11-27; plus lab/corpus_extra/w4pw-jp-ppi-works-notices.jsonl (16089 tenders). Thresholds: lab/bench.py, top of file.
