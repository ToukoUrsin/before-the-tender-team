# PARTIAL: Japan: notice of a planned tender (type 07) before national tenders, every item class

**Idea.** Some Japanese national bodies announce in the gazette that a tender notice is planned; the tender notice for the same item follows.
**Rule.** If a national body publishes a notice of a planned tender for an item, expect the tender notice for the same item name from the same agency group and prefecture within 100 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** JETRO government procurement database, central government register, notice type 07

**Verdict: PARTIAL.** fails: hit rate (12%, 95% interval 9.4% to 14% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 1.63 (95% interval 1.16 to 2.30) over a baseline of 7.3%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 717 in the file, 711 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 12%: 82 of 711 (95% interval 9.4% to 14%) |
| Baseline 1: same organisations, random days away from the signal's own window | 7.3% (organisation level; after the signal: 12%; n=644) |
| Baseline 2: matched organisations without the signal | 0.0% (142 control organisations) |
| Same organisations, same length of time just before the signal | 3.4% |
| Lift over random days | 1.63 (95% interval 1.16 to 2.30) |
| Lift over matched organisations | 117.86 (95% interval 11.24 to 1236.13) |
| Lead time (signal to tender) | median 62.0 days; middle half 35.0 to 76.5; 77% at least 30 days ahead (n=82) |
| Real tenders in scope | 2961; caught 75 (2.5%); missed 2886 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 75 | 711 | 8.6% (61) | 2.0% (59 of 2961) | 1.27 |
| balanced | 100 | 711 | 12% (82) | 2.5% (75 of 2961) | 1.63 |
| wide | 240 | 15 | 47% (7) | 4.7% (138 of 2961) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 711 scoreable signals (need 30)
- FAIL **hit rate**: 12%, 95% interval 9.4% to 14% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.63 (95% interval 1.16 to 2.30) over a baseline of 7.3%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 117.86 (95% interval 11.24 to 1236.13) over a baseline of 0.0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 62.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-05-01: before 12% (76 of 633), after 7.7% (6 of 78)

## Leakage
- Signals with any linked tender: 163. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 2 (2.4%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-05-01: before 12% (76 of 633), after 7.7% (6 of 78). Holds.

## Organisations
- 87 organisations in the signals, 86 found as buyers in the corpus (85 exact name, 0 by name inside name, 1 by key words, 0 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2026-04-17: 最高裁判所 (13), 法律雑誌等検索システムの利用に係る環境構築及びシステム利用　一式 | notice of planned tender | classes 0027|0071 | sector it. [source](https://www.jetro.go.jp/gov_procurement/national/articles/388024/2026041700280000.html)  
  **Predicted** If a national body publishes a notice of a planned tender for an item, expect the tender notice for the same item name from the same agency group and prefecture within 100 days. Window closes 2026-07-26.  
  **Happened** 2026-07-13, 87 days later: 最高裁判所 (13), 法律雑誌検索システムの利用に係る環境構築システム利用. [JETRO-397961-2026071300220002](https://www.jetro.go.jp/gov_procurement/national/articles/397961/2026071300220002.html)
- **Saw** 2026-04-21: 日本郵政公社を承継した機関 (13), 血管造影室周辺機器　一式 | notice of planned tender | classes 0022|0031 | sector medical. [source](https://www.jetro.go.jp/gov_procurement/national/articles/388233/2026042100470001.html)  
  **Predicted** If a national body publishes a notice of a planned tender for an item, expect the tender notice for the same item name from the same agency group and prefecture within 100 days. Window closes 2026-07-30.  
  **Happened** 2026-06-22, 62 days later: 日本郵政公社を承継した機関 (13), 血管造影室周辺機器(循環器内科). [JETRO-396065-2026062200370001](https://www.jetro.go.jp/gov_procurement/national/articles/396065/2026062200370001.html)
- **Saw** 2026-05-01: 国土交通省 (13), エプロン監視用ＩＴＶ装置　一式 | notice of planned tender | classes 0015 | sector it. [source](https://www.jetro.go.jp/gov_procurement/national/articles/389242/2026050100700016.html)  
  **Predicted** If a national body publishes a notice of a planned tender for an item, expect the tender notice for the same item name from the same agency group and prefecture within 100 days. Window closes 2026-08-09.  
  **Happened** 2026-06-05, 35 days later: 国土交通省 (13), 東京国際空港エプロン監視用ITV装置機器. [JETRO-394486-2026060500150001](https://www.jetro.go.jp/gov_procurement/national/articles/394486/2026060500150001.html)
- **Saw** 2026-05-01: 国土交通省 (11), Ｒ８―12千葉国道管内ＬＥＤ道路照明１式賃貸借 | notice of planned tender | classes 0021 | sector other. [source](https://www.jetro.go.jp/gov_procurement/national/articles/389297/2026050100680017.html)  
  **Predicted** If a national body publishes a notice of a planned tender for an item, expect the tender notice for the same item name from the same agency group and prefecture within 100 days. Window closes 2026-08-09.  
  **Happened** 2026-07-15, 75 days later: 国土交通省 (11), R8―12千葉国道管内LED道路照明(電子システム対象案件). [JETRO-398320-2026071500140000](https://www.jetro.go.jp/gov_procurement/national/articles/398320/2026071500140000.html)
- **Saw** 2026-05-01: 国土交通省 (28), 船舶（海面清掃兼油回収船）「Dr. 海洋」外２隻修理　１式 | notice of planned tender | classes 0077 | sector other. [source](https://www.jetro.go.jp/gov_procurement/national/articles/389321/2026050100680027.html)  
  **Predicted** If a national body publishes a notice of a planned tender for an item, expect the tender notice for the same item name from the same agency group and prefecture within 100 days. Window closes 2026-08-09.  
  **Happened** 2026-05-14, 13 days later: 国土交通省 (28), 船舶(海面清掃兼油回収船)「Dr.海洋」外2隻修理. [JETRO-391908-2026051400040001](https://www.jetro.go.jp/gov_procurement/national/articles/391908/2026051400040001.html)

Signals with no tender (false alarms): 2026-01-08 独立行政法人国立病院機構 (26); 2026-05-01 独立行政法人都市再生機構 (13); 2026-05-01 国土交通省 (13).
Tenders with no signal (misses): [JETRO-409420-2026112700440001](https://www.jetro.go.jp/gov_procurement/national/articles/409420/2026112700440001.html) 2026-11-27; [JETRO-409419-2026112700460001](https://www.jetro.go.jp/gov_procurement/national/articles/409419/2026112700460001.html) 2026-11-27; [JETRO-409399-2026112700440002](https://www.jetro.go.jp/gov_procurement/national/articles/409399/2026112700440002.html) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2026-01-05 to 2026-11-27; plus lab/corpus_extra/w4-exhaust-jpkr-jetro-central.jsonl (9650 tenders). Thresholds: lab/bench.py, top of file.
