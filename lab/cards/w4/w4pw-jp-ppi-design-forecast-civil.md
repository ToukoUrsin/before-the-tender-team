# PROVEN: Japan: survey/design order forecast, notice planned within 4 months -> tender notice (civil jobs)

**Idea.** A ministry office lists a survey or design job (業務) in its mandatory order forecast; the tender notice with the same job name follows from the same office. Design and survey jobs are the step before the works.
**Rule.** If an office lists a civil survey/design job in its order forecast on PPI with the notice planned for the posting month or the three months after it, expect the tender notice with the same job name from the same office within 120 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** PPI 入札情報サービス (JACIC), 発注の見通し（業務）

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 2743 in the file, 1911 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 53%: 1007 of 1911 (95% interval 50% to 55%) |
| Baseline 1: same organisations, random days away from the signal's own window | 0.7% (organisation level; after the signal: 53%; n=1911) |
| Baseline 2: matched organisations without the signal | 0% (161 control organisations) |
| Same organisations, same length of time just before the signal | 3.8% |
| Lift over random days | 74.66 (95% interval 43.80 to 127.26) |
| Lift over matched organisations | 2015.00 (95% interval 126.03 to 32215.28) |
| Lead time (signal to tender) | median 41.0 days; middle half 15.0 to 67.0; 62% at least 30 days ahead (n=1007) |
| Real tenders in scope | 4109; caught 1171 (28%); missed 2938 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 60 | 1922 | 38% (723) | 21% (875 of 4109) | 21.73 |
| balanced | 120 | 1911 | 53% (1007) | 28% (1171 of 4109) | 74.66 |
| wide | 180 | 1528 | 56% (853) | 30% (1237 of 4109) | 50.17 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1911 scoreable signals (need 30)
- PASS **hit rate**: 53%, 95% interval 50% to 55% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 74.66 (95% interval 43.80 to 127.26) over a baseline of 0.7%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 2015.00 (95% interval 126.03 to 32215.28) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 14 of 2743 dates are estimates; scored 0 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 41.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-04-14: before 52% (752 of 1459), after 56% (255 of 452)

## Leakage
- Signals with any linked tender: 1252. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 90 (8.9%). Signals dated by an archive copy or an estimate: 14. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-04-14: before 52% (752 of 1459), after 56% (255 of 452). Holds.

## Organisations
- 328 organisations in the signals, 324 found as buyers in the corpus (324 exact name, 0 by name inside name, 0 by key words, 0 by national id); 4 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2026-04-09: 国土交通省九州地方整備局 ／ 佐伯河川国道事務所, 令和８年度 番匠川河道計画検討外業務. [source](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=5)  
  **Predicted** If an office lists a civil survey/design job in its order forecast on PPI with the notice planned for the posting month or the three months after it, expect the tender notice with the same job name from the same office within 120 days. Window closes 2026-08-07.  
  **Happened** 2026-05-20, 41 days later: 国土交通省九州地方整備局 ／ 佐伯河川国道事務所, 令和8年度番匠川河道計画検討外業務. [ppig:b913e4a3a50f71](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=6#ppig:b913e4a3a50f71)
- **Saw** 2026-04-09: 国土交通省北海道開発局 ／ 空知川河川事務所, 堰堤改良の内 金山ダム堆砂対策施工計画検討業務. [source](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=5)  
  **Predicted** If an office lists a civil survey/design job in its order forecast on PPI with the notice planned for the posting month or the three months after it, expect the tender notice with the same job name from the same office within 120 days. Window closes 2026-08-07.  
  **Happened** 2026-06-15, 67 days later: 国土交通省北海道開発局 ／ 空知川河川事務所, 堰堤改良の内金山ダム堆砂対策施工計画検討業務. [ppig:c12e8698ea1471](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=6#ppig:c12e8698ea1471)
- **Saw** 2026-04-09: 国土交通省北海道開発局 ／ 釧路開発建設部本部（本部事業課）, 釧路道路事務所管内 道路附属物点検外一連業務. [source](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=5)  
  **Predicted** If an office lists a civil survey/design job in its order forecast on PPI with the notice planned for the posting month or the three months after it, expect the tender notice with the same job name from the same office within 120 days. Window closes 2026-08-07.  
  **Happened** 2026-04-16, 7 days later: 国土交通省北海道開発局 ／ 釧路開発建設部本部（本部事業課）, 釧路道路事務所管内道路附属物点検外一連業務. [ppig:24c74501dca4fb](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=6#ppig:24c74501dca4fb)
- **Saw** 2026-04-09: 国土交通省四国地方整備局 ／ 土佐国道事務所, 令和８年度 土佐管内トンネル補修設計業務. [source](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=5)  
  **Predicted** If an office lists a civil survey/design job in its order forecast on PPI with the notice planned for the posting month or the three months after it, expect the tender notice with the same job name from the same office within 120 days. Window closes 2026-08-07.  
  **Happened** 2026-07-10, 92 days later: 国土交通省四国地方整備局 ／ 土佐国道事務所, 令和8年度土佐管内トンネル補修設計業務. [ppig:64d7bbae638ed7](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=6#ppig:64d7bbae638ed7)
- **Saw** 2026-04-30: 国土交通省九州地方整備局 ／ 唐津港湾事務所, 令和８年度伊万里港整備効果検討業務. [source](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=5)  
  **Predicted** If an office lists a civil survey/design job in its order forecast on PPI with the notice planned for the posting month or the three months after it, expect the tender notice with the same job name from the same office within 120 days. Window closes 2026-08-28.  
  **Happened** 2026-05-15, 15 days later: 国土交通省九州地方整備局 ／ 唐津港湾事務所, 令和8年度伊万里港整備効果検討業務. [ppig:67af29913edc79](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=6#ppig:67af29913edc79)

Signals with no tender (false alarms): 2026-04-09 国土交通省九州地方整備局 ／ 九州技術事務所; 2026-04-09 国土交通省四国地方整備局 ／ 中村河川国道事務所; 2026-04-13 国土交通省関東地方整備局 ／ 甲府河川国道事務所.
Tenders with no signal (misses): [ppig:40283982d8db8b](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=6#ppig:40283982d8db8b) 2026-11-27; [ppig:4e152ad3f5250c](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=6#ppig:4e152ad3f5250c) 2026-11-27; [ppig:9b486c7bef1c74](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=6#ppig:9b486c7bef1c74) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-04-01 to 2026-11-27; plus lab/corpus_extra/w4pw-jp-ppi-design-notices.jsonl (20765 tenders). Thresholds: lab/bench.py, top of file.
