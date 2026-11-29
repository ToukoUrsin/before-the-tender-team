# PROVEN: Japan: survey/design order forecast (発注の見通し（業務）) on PPI, notice planned within 4 months -> tender notice

**Idea.** A ministry office lists a survey or design job (業務) in its mandatory order forecast; the tender notice with the same job name follows from the same office. Design and survey jobs are the step before the works.
**Rule.** If a national office lists a survey or design job in its order forecast on PPI with the notice planned for the posting month or the three months after it, expect the tender notice with the same job name from the same office within 120 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** PPI 入札情報サービス (JACIC), 発注の見通し（業務）

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 4266 in the file, 3038 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 51%: 1561 of 3038 (95% interval 50% to 53%) |
| Baseline 1: same organisations, random days away from the signal's own window | 0.8% (organisation level; after the signal: 51%; n=3038) |
| Baseline 2: matched organisations without the signal | 0% (146 control organisations) |
| Same organisations, same length of time just before the signal | 3.4% |
| Lift over random days | 63.89 (95% interval 42.98 to 94.97) |
| Lift over matched organisations | 3123.00 (95% interval 195.33 to 49930.92) |
| Lead time (signal to tender) | median 42.0 days; middle half 16.0 to 68.0; 63% at least 30 days ahead (n=1561) |
| Real tenders in scope | 4334; caught 1832 (42%); missed 2502 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 60 | 3054 | 36% (1099) | 31% (1353 of 4334) | 21.00 |
| balanced | 120 | 3038 | 51% (1561) | 42% (1832 of 4334) | 63.89 |
| wide | 180 | 2427 | 53% (1297) | 44% (1918 of 4334) | 45.49 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 3038 scoreable signals (need 30)
- PASS **hit rate**: 51%, 95% interval 50% to 53% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 63.89 (95% interval 42.98 to 94.97) over a baseline of 0.8%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 3123.00 (95% interval 195.33 to 49930.92) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 21 of 4266 dates are estimates; scored 0 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 42.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-04-14: before 50% (1145 of 2307), after 57% (416 of 731)

## Leakage
- Signals with any linked tender: 1939. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 125 (8.0%). Signals dated by an archive copy or an estimate: 21. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-04-14: before 50% (1145 of 2307), after 57% (416 of 731). Holds.

## Organisations
- 382 organisations in the signals, 368 found as buyers in the corpus (368 exact name, 0 by name inside name, 0 by key words, 0 by national id); 14 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2026-04-09: 国土交通省四国地方整備局 ／ 徳島河川国道事務所, 令和８年度 吉野川盛土拠点検討業務. [source](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=5)  
  **Predicted** If a national office lists a survey or design job in its order forecast on PPI with the notice planned for the posting month or the three months after it, expect the tender notice with the same job name from the same office within 120 days. Window closes 2026-08-07.  
  **Happened** 2026-05-21, 42 days later: 国土交通省四国地方整備局 ／ 徳島河川国道事務所, 令和8年度吉野川盛土拠点検討業務. [ppig:7490009680feb2](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=6#ppig:7490009680feb2)
- **Saw** 2026-04-09: 国土交通省九州地方整備局 ／ 福岡国道事務所, 令和８年度 福岡国道管内北部地区橋梁外構造物補修設計業務. [source](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=5)  
  **Predicted** If a national office lists a survey or design job in its order forecast on PPI with the notice planned for the posting month or the three months after it, expect the tender notice with the same job name from the same office within 120 days. Window closes 2026-08-07.  
  **Happened** 2026-06-16, 68 days later: 国土交通省九州地方整備局 ／ 福岡国道事務所, 令和8年度福岡国道管内北部地区橋梁外構造物補修設計業務. [ppig:cdf30d85866aa3](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=6#ppig:cdf30d85866aa3)
- **Saw** 2026-04-10: 国土交通省中国地方整備局 ／ 岡山国道事務所, 令和８年度玉島笠岡道路外道路設計他業務. [source](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=5)  
  **Predicted** If a national office lists a survey or design job in its order forecast on PPI with the notice planned for the posting month or the three months after it, expect the tender notice with the same job name from the same office within 120 days. Window closes 2026-08-08.  
  **Happened** 2026-07-13, 94 days later: 国土交通省中国地方整備局 ／ 岡山国道事務所, 令和8年度玉島笠岡道路外道路設計他業務. [ppig:e6085b4056003a](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=6#ppig:e6085b4056003a)
- **Saw** 2026-04-14: 国土交通省近畿地方整備局 ／ 浪速国道事務所, Ｒ８清滝生駒道路土地評価業務. [source](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=5)  
  **Predicted** If a national office lists a survey or design job in its order forecast on PPI with the notice planned for the posting month or the three months after it, expect the tender notice with the same job name from the same office within 120 days. Window closes 2026-08-12.  
  **Happened** 2026-04-21, 7 days later: 国土交通省近畿地方整備局 ／ 浪速国道事務所, R8清滝生駒道路土地評価業務. [ppig:0c121c54c6b929](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=6#ppig:0c121c54c6b929)
- **Saw** 2026-07-01: 国土交通省関東地方整備局 ／ 利根川水系砂防事務所, Ｒ８神流川流域（神流町）地形図作成業務. [source](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=5)  
  **Predicted** If a national office lists a survey or design job in its order forecast on PPI with the notice planned for the posting month or the three months after it, expect the tender notice with the same job name from the same office within 120 days. Window closes 2026-10-29.  
  **Happened** 2026-07-17, 16 days later: 国土交通省関東地方整備局 ／ 利根川水系砂防事務所, R8神流川流域(神流町)地形図作成業務. [ppig:651fd419e989b3](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=6#ppig:651fd419e989b3)

Signals with no tender (false alarms): 2026-04-08 国土交通省大臣官房官庁営繕部 ／ 大臣官房官庁営繕部; 2026-04-09 国土交通省北陸地方整備局 ／ 阿賀野川河川事務所; 2026-04-13 国土交通省関東地方整備局 ／ 渡良瀬川河川事務所.
Tenders with no signal (misses): [ppig:40283982d8db8b](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=6#ppig:40283982d8db8b) 2026-11-27; [ppig:4e152ad3f5250c](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=6#ppig:4e152ad3f5250c) 2026-11-27; [ppig:9b486c7bef1c74](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=6#ppig:9b486c7bef1c74) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-04-01 to 2026-11-27; plus lab/corpus_extra/w4pw-jp-ppi-design-notices.jsonl (20765 tenders). Thresholds: lab/bench.py, top of file.
