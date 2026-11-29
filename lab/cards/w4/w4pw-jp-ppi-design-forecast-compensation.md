# PROVEN: Japan: survey/design order forecast, notice planned within 4 months -> tender notice (compensation jobs)

**Idea.** A ministry office lists a survey or design job (業務) in its mandatory order forecast; the tender notice with the same job name follows from the same office. Design and survey jobs are the step before the works.
**Rule.** If an office lists a compensation survey/design job in its order forecast on PPI with the notice planned for the posting month or the three months after it, expect the tender notice with the same job name from the same office within 120 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** PPI 入札情報サービス (JACIC), 発注の見通し（業務）

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 396 in the file, 306 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 47%: 144 of 306 (95% interval 42% to 53%) |
| Baseline 1: same organisations, random days away from the signal's own window | 0.4% (organisation level; after the signal: 47%; n=306) |
| Baseline 2: matched organisations without the signal | 0% (158 control organisations) |
| Same organisations, same length of time just before the signal | 2.0% |
| Lift over random days | 79.18 (95% interval 18.55 to 338.02) |
| Lift over matched organisations | 289.00 (95% interval 18.07 to 4621.92) |
| Lead time (signal to tender) | median 48.5 days; middle half 28.0 to 67.2; 72% at least 30 days ahead (n=144) |
| Real tenders in scope | 2613; caught 172 (6.6%); missed 2441 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 60 | 307 | 30% (92) | 4.6% (120 of 2613) | 18.24 |
| balanced | 120 | 306 | 47% (144) | 6.6% (172 of 2613) | 79.18 |
| wide | 180 | 240 | 48% (114) | 7.0% (183 of 2613) | 54.20 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 306 scoreable signals (need 30)
- PASS **hit rate**: 47%, 95% interval 42% to 53% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 79.18 (95% interval 18.55 to 338.02) over a baseline of 0.4%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 289.00 (95% interval 18.07 to 4621.92) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 1 of 396 dates are estimates; scored 0 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 48.5 days (need 30)
- PASS **holds after the cut date**: cut 2026-04-14: before 42% (100 of 236), after 63% (44 of 70)

## Leakage
- Signals with any linked tender: 184. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 3 (2.1%). Signals dated by an archive copy or an estimate: 1. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-04-14: before 42% (100 of 236), after 63% (44 of 70). Holds.

## Organisations
- 129 organisations in the signals, 124 found as buyers in the corpus (124 exact name, 0 by name inside name, 0 by key words, 0 by national id); 5 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2026-04-09: 国土交通省九州地方整備局 ／ 有明海沿岸国道事務所, 令和８年度 有明海沿岸国道事務所管内事業損失事後調査等業務. [source](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=5)  
  **Predicted** If an office lists a compensation survey/design job in its order forecast on PPI with the notice planned for the posting month or the three months after it, expect the tender notice with the same job name from the same office within 120 days. Window closes 2026-08-07.  
  **Happened** 2026-05-07, 28 days later: 国土交通省九州地方整備局 ／ 有明海沿岸国道事務所, 令和8年度有明海沿岸国道事務所管内事業損失事後調査等業務. [ppig:8ec3beb650b90e](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=6#ppig:8ec3beb650b90e)
- **Saw** 2026-04-09: 国土交通省北陸地方整備局 ／ 飯豊山系砂防事務所, Ｒ８荒川下流土砂・流木対策砂防堰堤改築（下鍬江沢第１号）用地. [source](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=5)  
  **Predicted** If an office lists a compensation survey/design job in its order forecast on PPI with the notice planned for the posting month or the three months after it, expect the tender notice with the same job name from the same office within 120 days. Window closes 2026-08-07.  
  **Happened** 2026-07-13, 95 days later: 国土交通省北陸地方整備局 ／ 飯豊山系砂防事務所, R8荒川下流土砂・流木対策砂防堰堤改築(下鍬江沢第1号)用地調査等業務. [ppig:7bf8cf52fd5897](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=6#ppig:7bf8cf52fd5897)
- **Saw** 2026-07-01: 国土交通省九州地方整備局 ／ 菊池川河川事務所, 令和８年度下津原地区事業損失事前調査業務. [source](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=5)  
  **Predicted** If an office lists a compensation survey/design job in its order forecast on PPI with the notice planned for the posting month or the three months after it, expect the tender notice with the same job name from the same office within 120 days. Window closes 2026-10-29.  
  **Happened** 2026-08-18, 48 days later: 国土交通省九州地方整備局 ／ 菊池川河川事務所, 令和8年度下津原地区事業損失事前調査業務. [ppig:6677517d272166](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=6#ppig:6677517d272166)
- **Saw** 2026-07-01: 国土交通省関東地方整備局 ／ 川崎国道事務所, Ｒ８国道２４６号厚木秦野道路用地調査等業務（その３）. [source](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=5)  
  **Predicted** If an office lists a compensation survey/design job in its order forecast on PPI with the notice planned for the posting month or the three months after it, expect the tender notice with the same job name from the same office within 120 days. Window closes 2026-10-29.  
  **Happened** 2026-07-10, 9 days later: 国土交通省関東地方整備局 ／ 川崎国道事務所, R8国道246号厚木秦野道路用地調査等業務(その3). [ppig:cc0d6ee9d7e6af](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=6#ppig:cc0d6ee9d7e6af)
- **Saw** 2026-07-03: 国土交通省北陸地方整備局 ／ 羽越河川国道事務所, Ｒ８板屋越~早稲田地区交通安全対策用地調査等業務（その２）. [source](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=5)  
  **Predicted** If an office lists a compensation survey/design job in its order forecast on PPI with the notice planned for the posting month or the three months after it, expect the tender notice with the same job name from the same office within 120 days. Window closes 2026-10-31.  
  **Happened** 2026-09-08, 67 days later: 国土交通省北陸地方整備局 ／ 羽越河川国道事務所, R8板屋越~早稲田地区交通安全対策用地調査等業務(その2). [ppig:e80d9ba16e8aca](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=6#ppig:e80d9ba16e8aca)

Signals with no tender (false alarms): 2026-04-09 国土交通省九州地方整備局 ／ 佐伯河川国道事務所; 2026-04-09 国土交通省北陸地方整備局 ／ 羽越河川国道事務所; 2026-04-13 国土交通省関東地方整備局 ／ 渡良瀬川河川事務所.
Tenders with no signal (misses): [ppig:40283982d8db8b](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=6#ppig:40283982d8db8b) 2026-11-27; [ppig:36b49aab9d9098](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=6#ppig:36b49aab9d9098) 2026-11-27; [ppig:2b23c74308de4a](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=6#ppig:2b23c74308de4a) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-04-01 to 2026-11-27; plus lab/corpus_extra/w4pw-jp-ppi-design-notices.jsonl (20765 tenders). Thresholds: lab/bench.py, top of file.
