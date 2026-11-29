# PROVEN: Japan: works order forecast, notice planned within 4 months -> tender notice (construction works)

**Idea.** A ministry office lists a works job in its mandatory order forecast; the tender notice with the same works name follows from the same office.
**Rule.** If an office lists a construction works job in its order forecast on PPI with the notice planned for the posting month or the three months after it, expect the tender notice with the same works name from the same office within 120 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** PPI 入札情報サービス (JACIC), 発注の見通し（工事）

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 1834 in the file, 1432 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 59%: 850 of 1432 (95% interval 57% to 62%) |
| Baseline 1: same organisations, random days away from the signal's own window | 0.6% (organisation level; after the signal: 59%; n=1432) |
| Baseline 2: matched organisations without the signal | 0% (141 control organisations) |
| Same organisations, same length of time just before the signal | 2.7% |
| Lift over random days | 93.53 (95% interval 48.86 to 179.05) |
| Lift over matched organisations | 1701.00 (95% interval 106.41 to 27191.99) |
| Lead time (signal to tender) | median 49.0 days; middle half 20.0 to 77.0; 66% at least 30 days ahead (n=850) |
| Real tenders in scope | 3071; caught 1005 (33%); missed 2066 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 60 | 1455 | 36% (517) | 21% (658 of 3071) | 18.19 |
| balanced | 120 | 1432 | 59% (850) | 33% (1005 of 3071) | 93.53 |
| wide | 180 | 1182 | 62% (729) | 34% (1058 of 3071) | 66.98 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1432 scoreable signals (need 30)
- PASS **hit rate**: 59%, 95% interval 57% to 62% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 93.53 (95% interval 48.86 to 179.05) over a baseline of 0.6%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 1701.00 (95% interval 106.41 to 27191.99) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 25 of 1834 dates are estimates; scored 0 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 49.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-04-14: before 58% (659 of 1141), after 66% (191 of 291)

## Leakage
- Signals with any linked tender: 1077. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 52 (6.1%). Signals dated by an archive copy or an estimate: 25. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-04-14: before 58% (659 of 1141), after 66% (191 of 291). Holds.

## Organisations
- 267 organisations in the signals, 266 found as buyers in the corpus (266 exact name, 0 by name inside name, 0 by key words, 0 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2026-04-01: 国土交通省近畿地方整備局 ／ 大和川河川事務所, Ｒ８亀の瀬地区稲葉山地すべり対策鋼管杭他（その７）工事. [source](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=2)  
  **Predicted** If an office lists a construction works job in its order forecast on PPI with the notice planned for the posting month or the three months after it, expect the tender notice with the same works name from the same office within 120 days. Window closes 2026-07-30.  
  **Happened** 2026-04-10, 9 days later: 国土交通省近畿地方整備局 ／ 大和川河川事務所, R8亀の瀬地区稲葉山地すべり対策鋼管杭他(その7)工事. [ppi:f5d91222878207](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=3#ppi:f5d91222878207)
- **Saw** 2026-04-09: 国土交通省北陸地方整備局 ／ 新潟国道事務所, Ｒ８国道１１３号春木山大沢川橋（仮称）上部工事. [source](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=2)  
  **Predicted** If an office lists a construction works job in its order forecast on PPI with the notice planned for the posting month or the three months after it, expect the tender notice with the same works name from the same office within 120 days. Window closes 2026-08-07.  
  **Happened** 2026-06-25, 77 days later: 国土交通省北陸地方整備局 ／ 新潟国道事務所, R8国道113号春木山大沢川橋(仮称)上部工事. [ppi:a2f97ae2652d96](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=3#ppi:a2f97ae2652d96)
- **Saw** 2026-04-14: 国土交通省近畿地方整備局 ／ 姫路河川国道事務所, Ｒ８加古川神吉中津線Ａ２橋台（２期）他工事. [source](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=2)  
  **Predicted** If an office lists a construction works job in its order forecast on PPI with the notice planned for the posting month or the three months after it, expect the tender notice with the same works name from the same office within 120 days. Window closes 2026-08-12.  
  **Happened** 2026-06-02, 49 days later: 国土交通省近畿地方整備局 ／ 姫路河川国道事務所, R8加古川神吉中津線A2橋台(2期)他工事. [ppi:e90ffcc4cb0bb6](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=3#ppi:e90ffcc4cb0bb6)
- **Saw** 2026-04-14: 国土交通省近畿地方整備局 ／ 紀南河川国道事務所, Ｒ８すさみ串本道路串本町域他整備工事. [source](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=2)  
  **Predicted** If an office lists a construction works job in its order forecast on PPI with the notice planned for the posting month or the three months after it, expect the tender notice with the same works name from the same office within 120 days. Window closes 2026-08-12.  
  **Happened** 2026-07-21, 98 days later: 国土交通省近畿地方整備局 ／ 紀南河川国道事務所, R8すさみ串本道路串本町域他整備工事. [ppi:ac8637f4fbce95](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=3#ppi:ac8637f4fbce95)
- **Saw** 2026-07-01: 国土交通省近畿地方整備局 ／ 和歌山河川国道事務所, Ｒ８和歌山河川国道事務所管内区画線設置他工事. [source](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=2)  
  **Predicted** If an office lists a construction works job in its order forecast on PPI with the notice planned for the posting month or the three months after it, expect the tender notice with the same works name from the same office within 120 days. Window closes 2026-10-29.  
  **Happened** 2026-07-21, 20 days later: 国土交通省近畿地方整備局 ／ 和歌山河川国道事務所, R8和歌山河川国道事務所管内区画線設置他工事. [ppi:17f63b2e9fcf5a](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=3#ppi:17f63b2e9fcf5a)

Signals with no tender (false alarms): 2026-04-08 国土交通省大臣官房官庁営繕部 ／ 大臣官房官庁営繕部; 2026-04-09 国土交通省北海道開発局 ／ 旭川河川事務所; 2026-04-13 国土交通省関東地方整備局 ／ 相武国道事務所.
Tenders with no signal (misses): [ppi:1fa87169d795ea](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=3#ppi:1fa87169d795ea) 2026-11-27; [ppi:63928233efcbeb](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=3#ppi:63928233efcbeb) 2026-11-27; [ppi:9491d99e710f72](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=3#ppi:9491d99e710f72) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-04-01 to 2026-11-27; plus lab/corpus_extra/w4pw-jp-ppi-works-notices.jsonl (16089 tenders). Thresholds: lab/bench.py, top of file.
