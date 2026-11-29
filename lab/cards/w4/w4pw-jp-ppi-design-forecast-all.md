# PARTIAL: Japan: survey/design order forecast on PPI, every line -> tender notice

**Idea.** A ministry office lists a survey or design job (業務) in its mandatory order forecast; the tender notice with the same job name follows from the same office. Design and survey jobs are the step before the works.
**Rule.** If an office lists a survey or design job in its order forecast on PPI, expect the tender notice with the same job name from the same office within 120 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** PPI 入札情報サービス (JACIC), 発注の見通し（業務）

**Verdict: PARTIAL.** fails: complete tender list (only matched tenders exist for this source: no baseline); fails: beats the same organisations on random days (no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)); fails: beats matched organisations without the signal (no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window))

| | |
|---|---|
| Signals | 8547 in the file, 6003 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 30%: 1797 of 6003 (95% interval 29% to 31%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | n/a (0 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | n/a |
| Lead time (signal to tender) | median 41.0 days; middle half 16.0 to 68.0; 63% at least 30 days ahead (n=1797) |
| Real tenders in scope | 10364; caught 2109 (20%); missed 8255 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 60 | 6361 | 20% (1288) | 15% (1564 of 10364) | n/a |
| balanced | 120 | 6003 | 30% (1797) | 20% (2109 of 10364) | n/a |
| wide | 180 | 4758 | 34% (1605) | 22% (2291 of 10364) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- FAIL **complete tender list**: only matched tenders exist for this source: no baseline
- PASS **enough signals**: 6003 scoreable signals (need 30)
- PASS **hit rate**: 30%, 95% interval 29% to 31% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- FAIL **beats matched organisations without the signal**: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **signal dates are public dates**: 77 of 8547 dates are estimates; scored 0 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 41.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-04-14: before 31% (1330 of 4258), after 27% (467 of 1745)

## Leakage
- Signals with any linked tender: 2370. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 153 (8.5%). Signals dated by an archive copy or an estimate: 77. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-04-14: before 31% (1330 of 4258), after 27% (467 of 1745). Holds.

## Organisations
- 563 organisations in the signals, 500 found as buyers in the corpus (500 exact name, 0 by name inside name, 0 by key words, 0 by national id); 63 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2026-04-09: 国土交通省北海道開発局 ／ 小樽開発建設部本部（本部事業課）, 小樽開発建設部管内 橋梁補修設計業務. [source](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=5)  
  **Predicted** If an office lists a survey or design job in its order forecast on PPI, expect the tender notice with the same job name from the same office within 120 days. Window closes 2026-08-07.  
  **Happened** 2026-05-20, 41 days later: 国土交通省北海道開発局 ／ 小樽開発建設部本部（本部事業課）, 小樽開発建設部管内橋梁補修設計業務. [ppig:2f851bf96c3c96](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=6#ppig:2f851bf96c3c96)
- **Saw** 2026-04-09: 国土交通省九州地方整備局 ／ 福岡国道事務所, 令和８年度 福岡国道管内北部地区橋梁外構造物補修設計業務. [source](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=5)  
  **Predicted** If an office lists a survey or design job in its order forecast on PPI, expect the tender notice with the same job name from the same office within 120 days. Window closes 2026-08-07.  
  **Happened** 2026-06-16, 68 days later: 国土交通省九州地方整備局 ／ 福岡国道事務所, 令和8年度福岡国道管内北部地区橋梁外構造物補修設計業務. [ppig:cdf30d85866aa3](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=6#ppig:cdf30d85866aa3)
- **Saw** 2026-04-09: 国土交通省北陸地方整備局 ／ 飯豊山系砂防事務所, Ｒ８荒川下流土砂・流木対策砂防堰堤改築（下鍬江沢第１号）用地. [source](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=5)  
  **Predicted** If an office lists a survey or design job in its order forecast on PPI, expect the tender notice with the same job name from the same office within 120 days. Window closes 2026-08-07.  
  **Happened** 2026-07-13, 95 days later: 国土交通省北陸地方整備局 ／ 飯豊山系砂防事務所, R8荒川下流土砂・流木対策砂防堰堤改築(下鍬江沢第1号)用地調査等業務. [ppig:7bf8cf52fd5897](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=6#ppig:7bf8cf52fd5897)
- **Saw** 2026-04-14: 国土交通省近畿地方整備局 ／ 大和川河川事務所, Ｒ８亀の瀬地区物件調査業務. [source](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=5)  
  **Predicted** If an office lists a survey or design job in its order forecast on PPI, expect the tender notice with the same job name from the same office within 120 days. Window closes 2026-08-12.  
  **Happened** 2026-04-21, 7 days later: 国土交通省近畿地方整備局 ／ 大和川河川事務所, R8亀の瀬地区物件調査業務. [ppig:4cec7be89947f4](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=6#ppig:4cec7be89947f4)
- **Saw** 2026-07-01: 国土交通省近畿地方整備局 ／ 豊岡河川国道事務所, Ｒ８兵庫北部地域道路網調査業務. [source](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=5)  
  **Predicted** If an office lists a survey or design job in its order forecast on PPI, expect the tender notice with the same job name from the same office within 120 days. Window closes 2026-10-29.  
  **Happened** 2026-07-17, 16 days later: 国土交通省近畿地方整備局 ／ 豊岡河川国道事務所, R8兵庫北部地域道路網調査業務. [ppig:6d389c8c444199](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=6#ppig:6d389c8c444199)

Signals with no tender (false alarms): 2025-12-26 農林水産省北陸農政局 ／ 信濃川水系土地改良調査管理事務所; 2026-04-09 国土交通省北海道開発局 ／ 根室港湾事務所; 2026-04-14 国土交通省近畿地方整備局 ／ 六甲砂防事務所.
Tenders with no signal (misses): [ppig:40283982d8db8b](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=6#ppig:40283982d8db8b) 2026-11-27; [ppig:4e152ad3f5250c](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=6#ppig:4e152ad3f5250c) 2026-11-27; [ppig:9b486c7bef1c74](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=6#ppig:9b486c7bef1c74) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27; plus lab/corpus_extra/w4pw-jp-ppi-design-notices.jsonl (20765 tenders). Thresholds: lab/bench.py, top of file.
