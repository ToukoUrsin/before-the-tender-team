# PROVEN: Japan: survey/design order forecast, notice planned within 4 months -> tender notice (geology jobs)

**Idea.** A ministry office lists a survey or design job (業務) in its mandatory order forecast; the tender notice with the same job name follows from the same office. Design and survey jobs are the step before the works.
**Rule.** If an office lists a geology survey/design job in its order forecast on PPI with the notice planned for the posting month or the three months after it, expect the tender notice with the same job name from the same office within 120 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** PPI 入札情報サービス (JACIC), 発注の見通し（業務）

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 283 in the file, 232 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 59%: 136 of 232 (95% interval 52% to 65%) |
| Baseline 1: same organisations, random days away from the signal's own window | 0.5% (organisation level; after the signal: 59%; n=232) |
| Baseline 2: matched organisations without the signal | 0% (179 control organisations) |
| Same organisations, same length of time just before the signal | 2.2% |
| Lift over random days | 80.17 (95% interval 17.88 to 359.48) |
| Lift over matched organisations | 273.00 (95% interval 17.09 to 4361.01) |
| Lead time (signal to tender) | median 48.0 days; middle half 18.8 to 68.0; 70% at least 30 days ahead (n=136) |
| Real tenders in scope | 2229; caught 161 (7.2%); missed 2068 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 60 | 233 | 39% (92) | 5.2% (116 of 2229) | 18.15 |
| balanced | 120 | 232 | 59% (136) | 7.2% (161 of 2229) | 80.17 |
| wide | 180 | 190 | 61% (115) | 7.4% (166 of 2229) | 69.25 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 232 scoreable signals (need 30)
- PASS **hit rate**: 59%, 95% interval 52% to 65% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 80.17 (95% interval 17.88 to 359.48) over a baseline of 0.5%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 273.00 (95% interval 17.09 to 4361.01) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 1 of 283 dates are estimates; scored 0 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 48.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-04-13: before 58% (99 of 171), after 61% (37 of 61)

## Leakage
- Signals with any linked tender: 168. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 8 (5.9%). Signals dated by an archive copy or an estimate: 1. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-04-13: before 58% (99 of 171), after 61% (37 of 61). Holds.

## Organisations
- 106 organisations in the signals, 105 found as buyers in the corpus (105 exact name, 0 by name inside name, 0 by key words, 0 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2026-04-09: 国土交通省四国地方整備局 ／ 中村河川国道事務所, 令和８年度 大方四万十道路外地質調査（その２）業務. [source](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=5)  
  **Predicted** If an office lists a geology survey/design job in its order forecast on PPI with the notice planned for the posting month or the three months after it, expect the tender notice with the same job name from the same office within 120 days. Window closes 2026-08-07.  
  **Happened** 2026-04-27, 18 days later: 国土交通省四国地方整備局 ／ 中村河川国道事務所, 令和8年度大方四万十道路外地質調査(その2)業務. [ppig:349a8e1b16cee5](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=6#ppig:349a8e1b16cee5)
- **Saw** 2026-04-09: 国土交通省北海道開発局 ／ 浦河港湾事務所, 浦河港外２港地質調査その他業務. [source](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=5)  
  **Predicted** If an office lists a geology survey/design job in its order forecast on PPI with the notice planned for the posting month or the three months after it, expect the tender notice with the same job name from the same office within 120 days. Window closes 2026-08-07.  
  **Happened** 2026-04-17, 8 days later: 国土交通省北海道開発局 ／ 浦河港湾事務所, 浦河港外2港地質調査その他業務. [ppig:b4d7db8590d1fb](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=6#ppig:b4d7db8590d1fb)
- **Saw** 2026-04-10: 国土交通省中国地方整備局 ／ 鳥取河川国道事務所, 令和８年度津ノ井バイパス地質調査その１業務. [source](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=5)  
  **Predicted** If an office lists a geology survey/design job in its order forecast on PPI with the notice planned for the posting month or the three months after it, expect the tender notice with the same job name from the same office within 120 days. Window closes 2026-08-08.  
  **Happened** 2026-05-28, 48 days later: 国土交通省中国地方整備局 ／ 鳥取河川国道事務所, 令和8年度津ノ井バイパス地質調査その1業務. [ppig:2f27718f926596](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=6#ppig:2f27718f926596)
- **Saw** 2026-04-10: 国土交通省中国地方整備局 ／ 山陰西部国道事務所, 令和８年度俵山・豊田道路大羽山地区水文調査業務. [source](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=5)  
  **Predicted** If an office lists a geology survey/design job in its order forecast on PPI with the notice planned for the posting month or the three months after it, expect the tender notice with the same job name from the same office within 120 days. Window closes 2026-08-08.  
  **Happened** 2026-06-17, 68 days later: 国土交通省中国地方整備局 ／ 山陰西部国道事務所, 令和8年度俵山・豊田道路大羽山地区水文調査業務. [ppig:ad649fe2fd9cde](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=6#ppig:ad649fe2fd9cde)
- **Saw** 2026-04-10: 国土交通省中国地方整備局 ／ 山陰西部国道事務所, 令和８年度大井・萩道路大井地区外水文調査業務. [source](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=5)  
  **Predicted** If an office lists a geology survey/design job in its order forecast on PPI with the notice planned for the posting month or the three months after it, expect the tender notice with the same job name from the same office within 120 days. Window closes 2026-08-08.  
  **Happened** 2026-07-17, 98 days later: 国土交通省中国地方整備局 ／ 山陰西部国道事務所, 令和8年度大井・萩道路大井地区外水文調査業務(契約解除). [ppig:f8c4bf3503b29a](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=6#ppig:f8c4bf3503b29a)

Signals with no tender (false alarms): 2026-04-09 国土交通省九州地方整備局 ／ 北九州国道事務所; 2026-04-09 国土交通省四国地方整備局 ／ 徳島河川国道事務所; 2026-04-10 国土交通省中国地方整備局 ／ 浜田河川国道事務所.
Tenders with no signal (misses): [ppig:40283982d8db8b](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=6#ppig:40283982d8db8b) 2026-11-27; [ppig:4e152ad3f5250c](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=6#ppig:4e152ad3f5250c) 2026-11-27; [ppig:9b486c7bef1c74](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=6#ppig:9b486c7bef1c74) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-04-01 to 2026-11-27; plus lab/corpus_extra/w4pw-jp-ppi-design-notices.jsonl (20765 tenders). Thresholds: lab/bench.py, top of file.
