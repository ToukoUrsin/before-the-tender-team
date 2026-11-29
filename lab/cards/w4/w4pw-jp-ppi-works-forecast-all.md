# PARTIAL: Japan: works order forecast (発注の見通し) on PPI, every line -> works tender notice

**Idea.** A ministry office lists a works job in its mandatory order forecast; the tender notice with the same works name follows from the same office.
**Rule.** If a national or prefectural office lists a works job in its order forecast on PPI, expect the tender notice with the same works name from the same office within 120 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** PPI 入札情報サービス (JACIC), 発注の見通し（工事）

**Verdict: PARTIAL.** fails: complete tender list (only matched tenders exist for this source: no baseline); fails: beats the same organisations on random days (no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)); fails: beats matched organisations without the signal (no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window))

| | |
|---|---|
| Signals | 6117 in the file, 4431 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 33%: 1482 of 4431 (95% interval 32% to 35%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | n/a (0 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | n/a |
| Lead time (signal to tender) | median 50.0 days; middle half 22.0 to 80.0; 69% at least 30 days ahead (n=1482) |
| Real tenders in scope | 8706; caught 1754 (20%); missed 6952 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 60 | 4732 | 19% (918) | 13% (1147 of 8706) | n/a |
| balanced | 120 | 4431 | 33% (1482) | 20% (1754 of 8706) | n/a |
| wide | 180 | 3487 | 39% (1352) | 22% (1937 of 8706) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- FAIL **complete tender list**: only matched tenders exist for this source: no baseline
- PASS **enough signals**: 4431 scoreable signals (need 30)
- PASS **hit rate**: 33%, 95% interval 32% to 35% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- FAIL **beats matched organisations without the signal**: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **signal dates are public dates**: 121 of 6117 dates are estimates; scored 0 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 50.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-04-14: before 35% (1105 of 3125), after 29% (377 of 1306)

## Leakage
- Signals with any linked tender: 2061. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 91 (6.1%). Signals dated by an archive copy or an estimate: 121. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-04-14: before 35% (1105 of 3125), after 29% (377 of 1306). Holds.

## Organisations
- 506 organisations in the signals, 452 found as buyers in the corpus (452 exact name, 0 by name inside name, 0 by key words, 0 by national id); 54 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2026-04-09: 国土交通省九州地方整備局 ／ 大隅河川国道事務所, 桜島管内除石管理外工事. [source](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=2)  
  **Predicted** If a national or prefectural office lists a works job in its order forecast on PPI, expect the tender notice with the same works name from the same office within 120 days. Window closes 2026-08-07.  
  **Happened** 2026-07-21, 103 days later: 国土交通省九州地方整備局 ／ 大隅河川国道事務所, R8桜島管内除石管理外工事. [ppi:21ee50f2be2fb3](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=3#ppi:21ee50f2be2fb3)
- **Saw** 2026-04-13: 国土交通省関東地方整備局 ／ 下館河川事務所, Ｒ８鬼怒川右岸坪井排水樋管改築工事. [source](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=2)  
  **Predicted** If a national or prefectural office lists a works job in its order forecast on PPI, expect the tender notice with the same works name from the same office within 120 days. Window closes 2026-08-11.  
  **Happened** 2026-06-02, 50 days later: 国土交通省関東地方整備局 ／ 下館河川事務所, R8鬼怒川右岸坪井排水樋管改築工事. [ppi:3fd6eb356364db](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=3#ppi:3fd6eb356364db)
- **Saw** 2026-04-13: 国土交通省関東地方整備局 ／ 甲府河川国道事務所, Ｒ８甲府・峡南国道出張所管内緑地管理工事. [source](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=2)  
  **Predicted** If a national or prefectural office lists a works job in its order forecast on PPI, expect the tender notice with the same works name from the same office within 120 days. Window closes 2026-08-11.  
  **Happened** 2026-07-02, 80 days later: 国土交通省関東地方整備局 ／ 甲府河川国道事務所, R8甲府・峡南国道出張所管内緑地管理工事. [ppi:9620c4ba3e1713](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=3#ppi:9620c4ba3e1713)
- **Saw** 2026-05-18: 国土交通省九州地方整備局 ／ 宮崎河川国道事務所, 令和８年度 宮崎河川国道事務所外空調設備改修工事. [source](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=2)  
  **Predicted** If a national or prefectural office lists a works job in its order forecast on PPI, expect the tender notice with the same works name from the same office within 120 days. Window closes 2026-09-15.  
  **Happened** 2026-06-09, 22 days later: 国土交通省九州地方整備局 ／ 宮崎河川国道事務所, 令和8年度宮崎河川国道事務所外空調設備改修工事. [ppi:556b52099d767b](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=3#ppi:556b52099d767b)
- **Saw** 2026-07-01: 国土交通省北海道開発局 ／ 中標津道路事務所, 一般国道３３５号 標津町 薫別舗装補修工事. [source](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=2)  
  **Predicted** If a national or prefectural office lists a works job in its order forecast on PPI, expect the tender notice with the same works name from the same office within 120 days. Window closes 2026-10-29.  
  **Happened** 2026-07-10, 9 days later: 国土交通省北海道開発局 ／ 中標津道路事務所, 一般国道335号標津町薫別舗装補修工事. [ppi:d551fabcc94151](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=3#ppi:d551fabcc94151)

Signals with no tender (false alarms): 2025-12-26 農林水産省北陸農政局 ／ 信濃川左岸流域農業水利事業所; 2026-04-09 国土交通省北海道開発局 ／ 岩見沢河川事務所; 2026-04-14 国土交通省近畿地方整備局 ／ 滋賀国道事務所.
Tenders with no signal (misses): [ppi:525b6230fb8b15](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=3#ppi:525b6230fb8b15) 2026-11-27; [ppi:79547da40bf7f5](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=3#ppi:79547da40bf7f5) 2026-11-27; [ppi:02bc4ef8bea46c](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=3#ppi:02bc4ef8bea46c) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27; plus lab/corpus_extra/w4pw-jp-ppi-works-notices.jsonl (16089 tenders). Thresholds: lab/bench.py, top of file.
