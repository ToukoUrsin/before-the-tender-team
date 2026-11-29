# PROVEN: Japan: survey/design order forecast, notice planned within 4 months -> tender notice (survey jobs)

**Idea.** A ministry office lists a survey or design job (業務) in its mandatory order forecast; the tender notice with the same job name follows from the same office. Design and survey jobs are the step before the works.
**Rule.** If an office lists a survey survey/design job in its order forecast on PPI with the notice planned for the posting month or the three months after it, expect the tender notice with the same job name from the same office within 120 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** PPI 入札情報サービス (JACIC), 発注の見通し（業務）

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 597 in the file, 402 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 51%: 204 of 402 (95% interval 46% to 56%) |
| Baseline 1: same organisations, random days away from the signal's own window | 2.1% (organisation level; after the signal: 51%; n=402) |
| Baseline 2: matched organisations without the signal | 0% (209 control organisations) |
| Same organisations, same length of time just before the signal | 4.5% |
| Lift over random days | 22.97 (95% interval 11.91 to 44.29) |
| Lift over matched organisations | 409.00 (95% interval 25.58 to 6538.89) |
| Lead time (signal to tender) | median 43.5 days; middle half 16.0 to 78.2; 60% at least 30 days ahead (n=204) |
| Real tenders in scope | 2961; caught 244 (8.2%); missed 2717 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 60 | 405 | 33% (134) | 5.7% (170 of 2961) | 14.70 |
| balanced | 120 | 402 | 51% (204) | 8.2% (244 of 2961) | 22.97 |
| wide | 180 | 325 | 49% (159) | 8.3% (247 of 2961) | 15.29 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 402 scoreable signals (need 30)
- PASS **hit rate**: 51%, 95% interval 46% to 56% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 22.97 (95% interval 11.91 to 44.29) over a baseline of 2.1%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 409.00 (95% interval 25.58 to 6538.89) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 2 of 597 dates are estimates; scored 0 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 43.5 days (need 30)
- PASS **holds after the cut date**: cut 2026-04-14: before 46% (129 of 283), after 63% (75 of 119)

## Leakage
- Signals with any linked tender: 249. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 21 (10%). Signals dated by an archive copy or an estimate: 2. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-04-14: before 46% (129 of 283), after 63% (75 of 119). Holds.

## Organisations
- 190 organisations in the signals, 182 found as buyers in the corpus (182 exact name, 0 by name inside name, 0 by key words, 0 by national id); 8 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2026-04-09: 国土交通省北海道開発局 ／ 苫小牧砂防海岸事務所, 胆振海岸深浅測量外業務. [source](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=5)  
  **Predicted** If an office lists a survey survey/design job in its order forecast on PPI with the notice planned for the posting month or the three months after it, expect the tender notice with the same job name from the same office within 120 days. Window closes 2026-08-07.  
  **Happened** 2026-05-22, 43 days later: 国土交通省北海道開発局 ／ 苫小牧砂防海岸事務所, 胆振海岸深浅測量外業務. [ppig:02eadbacac25da](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=6#ppig:02eadbacac25da)
- **Saw** 2026-04-09: 国土交通省九州地方整備局 ／ 長崎河川国道事務所, 令和８年度雲仙岳航空レーザ測量業務. [source](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=5)  
  **Predicted** If an office lists a survey survey/design job in its order forecast on PPI with the notice planned for the posting month or the three months after it, expect the tender notice with the same job name from the same office within 120 days. Window closes 2026-08-07.  
  **Happened** 2026-07-16, 98 days later: 国土交通省九州地方整備局 ／ 長崎河川国道事務所, 令和8年度雲仙岳航空レーザ測量業務. [ppig:e95748359d48cf](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=6#ppig:e95748359d48cf)
- **Saw** 2026-04-13: 国土交通省関東地方整備局 ／ 首都国道事務所, Ｒ８首都国道道路台帳整備他業務. [source](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=5)  
  **Predicted** If an office lists a survey survey/design job in its order forecast on PPI with the notice planned for the posting month or the three months after it, expect the tender notice with the same job name from the same office within 120 days. Window closes 2026-08-11.  
  **Happened** 2026-06-30, 78 days later: 国土交通省関東地方整備局 ／ 首都国道事務所, R8首都国道道路台帳整備他業務. [ppig:8138d4cff9f3cc](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=6#ppig:8138d4cff9f3cc)
- **Saw** 2026-04-27: 国土交通省東北地方整備局 ／ 秋田港湾事務所, 能代港大森地区外深浅測量. [source](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=5)  
  **Predicted** If an office lists a survey survey/design job in its order forecast on PPI with the notice planned for the posting month or the three months after it, expect the tender notice with the same job name from the same office within 120 days. Window closes 2026-08-25.  
  **Happened** 2026-05-13, 16 days later: 国土交通省東北地方整備局 ／ 秋田港湾事務所, 能代港大森地区外深浅測量. [ppig:3d7a30f4770d2c](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=6#ppig:3d7a30f4770d2c)
- **Saw** 2026-07-01: 国土交通省近畿地方整備局 ／ 滋賀国道事務所, Ｒ８彦根東近江バイパス（１期）測量業務. [source](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=5)  
  **Predicted** If an office lists a survey survey/design job in its order forecast on PPI with the notice planned for the posting month or the three months after it, expect the tender notice with the same job name from the same office within 120 days. Window closes 2026-10-29.  
  **Happened** 2026-07-07, 6 days later: 国土交通省近畿地方整備局 ／ 滋賀国道事務所, R8彦根東近江バイパス(1期)測量業務. [ppig:a2249f51a52c3b](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=6#ppig:a2249f51a52c3b)

Signals with no tender (false alarms): 2026-04-09 国土交通省九州地方整備局 ／ 佐伯河川国道事務所; 2026-04-09 国土交通省北海道開発局 ／ 空知川河川事務所; 2026-04-13 国土交通省関東地方整備局 ／ 常総国道事務所.
Tenders with no signal (misses): [ppig:40283982d8db8b](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=6#ppig:40283982d8db8b) 2026-11-27; [ppig:4e152ad3f5250c](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=6#ppig:4e152ad3f5250c) 2026-11-27; [ppig:9b486c7bef1c74](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=6#ppig:9b486c7bef1c74) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-04-01 to 2026-11-27; plus lab/corpus_extra/w4pw-jp-ppi-design-notices.jsonl (20765 tenders). Thresholds: lab/bench.py, top of file.
