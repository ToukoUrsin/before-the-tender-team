# PROVEN: Japan: works order forecast with planned notice month -> tender notice around that month

**Idea.** A ministry office lists a works job in its mandatory order forecast; the tender notice with the same works name follows from the same office.
**Rule.** If an office lists a works job with a planned notice month in its order forecast on PPI, expect the tender notice with the same works name from the same office within 45 days of the middle of that month.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** PPI 入札情報サービス (JACIC), 発注の見通し（工事）

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 3653 in the file, 2511 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 51%: 1282 of 2511 (95% interval 49% to 53%) |
| Baseline 1: same organisations, random days away from the signal's own window | 0.7% (organisation level; after the signal: 51%; n=2511) |
| Baseline 2: matched organisations without the signal | 0% (135 control organisations) |
| Same organisations, same length of time just before the signal | 2.4% |
| Lift over random days | 71.42 (95% interval 44.98 to 113.41) |
| Lift over matched organisations | 2565.00 (95% interval 160.43 to 41009.58) |
| Lead time (signal to tender) | median 47.0 days; middle half 19.0 to 75.0; 65% at least 30 days ahead (n=1282) |
| Real tenders in scope | 3211; caught 1606 (50%); missed 1605 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how far from the planned month we accept
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | [-20, 20] | 2838 | 39% (1103) | 38% (1224 of 3211) | 42.07 |
| balanced | 45 | 2511 | 51% (1282) | 50% (1606 of 3211) | 71.42 |
| wide | 105 | 2193 | 61% (1328) | 57% (1838 of 3211) | 96.84 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 2511 scoreable signals (need 30)
- PASS **hit rate**: 51%, 95% interval 49% to 53% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 71.42 (95% interval 44.98 to 113.41) over a baseline of 0.7%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 2565.00 (95% interval 160.43 to 41009.58) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 45 of 3653 dates are estimates; scored 0 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 47.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-04-14: before 48% (943 of 1966), after 62% (339 of 545)

## Leakage
- Signals with any linked tender: 1912. Tender on or before the signal (and none after): 76. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 91 (7.1%). Signals dated by an archive copy or an estimate: 45. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-04-14: before 48% (943 of 1966), after 62% (339 of 545). Holds.

## Organisations
- 326 organisations in the signals, 322 found as buyers in the corpus (322 exact name, 0 by name inside name, 0 by key words, 0 by national id); 4 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2026-04-09: 国土交通省中国地方整備局 ／ 浜田河川国道事務所, 令和８年度福光・浅利道路１号橋鋼上部工事. [source](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=2)  
  **Predicted** If an office lists a works job with a planned notice month in its order forecast on PPI, expect the tender notice with the same works name from the same office within 45 days of the middle of that month. Window closes 2026-06-29.  
  **Happened** 2026-05-26, 47 days later: 国土交通省中国地方整備局 ／ 浜田河川国道事務所, 令和8年度福光・浅利道路1号橋鋼上部工事. [ppi:74074f28b4bf3e](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=3#ppi:74074f28b4bf3e)
- **Saw** 2026-04-09: 国土交通省北海道開発局 ／ 帯広開発建設部本部（本部事業課）, 十勝川応急対策工事の内 愛牛第２樋門機械設備更新外工事. [source](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=2)  
  **Predicted** If an office lists a works job with a planned notice month in its order forecast on PPI, expect the tender notice with the same works name from the same office within 45 days of the middle of that month. Window closes 2026-05-30.  
  **Happened** 2026-04-28, 19 days later: 国土交通省北海道開発局 ／ 帯広開発建設部本部（本部事業課）, 十勝川応急対策工事の内愛牛第2樋門機械設備更新外工事. [ppi:8cd5c51d135177](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=3#ppi:8cd5c51d135177)
- **Saw** 2026-04-09: 国土交通省九州地方整備局 ／ 阿蘇砂防事務所, 上の小屋川１砂防堰堤新設（５期）工事. [source](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=2)  
  **Predicted** If an office lists a works job with a planned notice month in its order forecast on PPI, expect the tender notice with the same works name from the same office within 45 days of the middle of that month. Window closes 2026-07-30.  
  **Happened** 2026-06-23, 75 days later: 国土交通省九州地方整備局 ／ 阿蘇砂防事務所, 上の小屋川1砂防堰堤新設(5期)工事. [ppi:f4ae37160b3c4c](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=3#ppi:f4ae37160b3c4c)
- **Saw** 2026-04-09: 国土交通省北陸地方整備局 ／ 羽越河川国道事務所, Ｒ８羽越管内消雪設備修繕工事. [source](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=2)  
  **Predicted** If an office lists a works job with a planned notice month in its order forecast on PPI, expect the tender notice with the same works name from the same office within 45 days of the middle of that month. Window closes 2026-07-30.  
  **Happened** 2026-07-22, 104 days later: 国土交通省北陸地方整備局 ／ 羽越河川国道事務所, R8羽越管内消雪設備修繕工事. [ppi:88bb27fb0b2d24](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=3#ppi:88bb27fb0b2d24)
- **Saw** 2026-04-13: 国土交通省関東地方整備局 ／ 利根川水系砂防事務所, Ｒ８浅間山北麓砂防施設整備工事. [source](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=2)  
  **Predicted** If an office lists a works job with a planned notice month in its order forecast on PPI, expect the tender notice with the same works name from the same office within 45 days of the middle of that month. Window closes 2026-05-30.  
  **Happened** 2026-04-21, 8 days later: 国土交通省関東地方整備局 ／ 利根川水系砂防事務所, R8浅間山北麓砂防施設整備工事. [ppi:aef14040103999](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=3#ppi:aef14040103999)

Signals with no tender (false alarms): 2026-04-08 国土交通省大臣官房官庁営繕部 ／ 大臣官房官庁営繕部; 2026-04-09 国土交通省北海道開発局 ／ 士別道路事務所; 2026-04-13 国土交通省関東地方整備局 ／ 横浜国道事務所.
Tenders with no signal (misses): [ppi:02bc4ef8bea46c](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=3#ppi:02bc4ef8bea46c) 2026-11-27; [ppi:f6a7ccd502cec7](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=3#ppi:f6a7ccd502cec7) 2026-11-27; [ppi:45b5148ef67d46](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=3#ppi:45b5148ef67d46) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-04-01 to 2026-11-27; plus lab/corpus_extra/w4pw-jp-ppi-works-notices.jsonl (16089 tenders). Thresholds: lab/bench.py, top of file.
