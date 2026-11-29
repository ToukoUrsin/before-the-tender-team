# PROVEN: Japan: survey/design order forecast, notice planned within 4 months -> tender notice (building jobs)

**Idea.** A ministry office lists a survey or design job (業務) in its mandatory order forecast; the tender notice with the same job name follows from the same office. Design and survey jobs are the step before the works.
**Rule.** If an office lists a building survey/design job in its order forecast on PPI with the notice planned for the posting month or the three months after it, expect the tender notice with the same job name from the same office within 120 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** PPI 入札情報サービス (JACIC), 発注の見通し（業務）

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 247 in the file, 187 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 37%: 70 of 187 (95% interval 31% to 45%) |
| Baseline 1: same organisations, random days away from the signal's own window | 0% (organisation level; after the signal: 37%; n=187) |
| Baseline 2: matched organisations without the signal | 0% (189 control organisations) |
| Same organisations, same length of time just before the signal | 0.5% |
| Lift over random days | 141.00 (95% interval 8.80 to 2259.90) |
| Lift over matched organisations | 141.00 (95% interval 8.80 to 2259.90) |
| Lead time (signal to tender) | median 35.0 days; middle half 22.5 to 53.0; 64% at least 30 days ahead (n=70) |
| Real tenders in scope | 1117; caught 84 (7.5%); missed 1033 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 60 | 187 | 31% (58) | 6.5% (72 of 1117) | 56.33 |
| balanced | 120 | 187 | 37% (70) | 7.5% (84 of 1117) | 141.00 |
| wide | 180 | 144 | 39% (56) | 7.6% (85 of 1117) | 113.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 187 scoreable signals (need 30)
- PASS **hit rate**: 37%, 95% interval 31% to 45% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 141.00 (95% interval 8.80 to 2259.90) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 141.00 (95% interval 8.80 to 2259.90) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 3 of 247 dates are estimates; scored 0 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 35.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-04-14: before 39% (54 of 140), after 34% (16 of 47)

## Leakage
- Signals with any linked tender: 86. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 3 (4.3%). Signals dated by an archive copy or an estimate: 3. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-04-14: before 39% (54 of 140), after 34% (16 of 47). Holds.

## Organisations
- 67 organisations in the signals, 64 found as buyers in the corpus (64 exact name, 0 by name inside name, 0 by key words, 0 by national id); 3 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2026-04-08: 国土交通省大臣官房官庁営繕部 ／ 大臣官房官庁営繕部, 令和８年度建築保全業務労務費等調査業務. [source](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=5)  
  **Predicted** If an office lists a building survey/design job in its order forecast on PPI with the notice planned for the posting month or the three months after it, expect the tender notice with the same job name from the same office within 120 days. Window closes 2026-08-06.  
  **Happened** 2026-05-13, 35 days later: 国土交通省大臣官房官庁営繕部 ／ 大臣官房官庁営繕部, 令和8年度建築保全業務労務費等調査業務. [ppig:14cf63231283f4](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=6#ppig:14cf63231283f4)
- **Saw** 2026-04-09: 国土交通省四国地方整備局 ／ 徳島河川国道事務所, 令和８年度 吉野川上流出張所外執務環境改善設計業務. [source](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=5)  
  **Predicted** If an office lists a building survey/design job in its order forecast on PPI with the notice planned for the posting month or the three months after it, expect the tender notice with the same job name from the same office within 120 days. Window closes 2026-08-07.  
  **Happened** 2026-06-25, 77 days later: 国土交通省四国地方整備局 ／ 徳島河川国道事務所, 令和8年度吉野川上流出張所外執務環境改善設計業務. [ppig:aed0157acc5cd2](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=6#ppig:aed0157acc5cd2)
- **Saw** 2026-04-10: 国土交通省中国地方整備局 ／ 営繕部, 令和８年度中国地方建築工事資機材価格調査業務. [source](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=5)  
  **Predicted** If an office lists a building survey/design job in its order forecast on PPI with the notice planned for the posting month or the three months after it, expect the tender notice with the same job name from the same office within 120 days. Window closes 2026-08-08.  
  **Happened** 2026-04-21, 11 days later: 国土交通省中国地方整備局 ／ 営繕部, 令和8年度中国地方建築工事資機材価格調査業務(取り止め). [ppig:045823c31d79fa](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=6#ppig:045823c31d79fa)
- **Saw** 2026-04-13: 国土交通省関東地方整備局 ／ 営繕部, 富士吉田公共職安大月出張所（２６）建築設備改修設計業務. [source](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=5)  
  **Predicted** If an office lists a building survey/design job in its order forecast on PPI with the notice planned for the posting month or the three months after it, expect the tender notice with the same job name from the same office within 120 days. Window closes 2026-08-11.  
  **Happened** 2026-06-05, 53 days later: 国土交通省関東地方整備局 ／ 営繕部, 富士吉田公共職安大月出張所(26)建築設備改修設計業務. [ppig:11bc859e7e13ec](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=6#ppig:11bc859e7e13ec)
- **Saw** 2026-07-01: 国土交通省関東地方整備局 ／ 霞ヶ浦導水工事事務所, Ｒ８利根機場建築改修その他設計業務. [source](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=5)  
  **Predicted** If an office lists a building survey/design job in its order forecast on PPI with the notice planned for the posting month or the three months after it, expect the tender notice with the same job name from the same office within 120 days. Window closes 2026-10-29.  
  **Happened** 2026-07-23, 22 days later: 国土交通省関東地方整備局 ／ 霞ヶ浦導水工事事務所, R8利根機場建築改修その他設計業務. [ppig:df4b16774d397e](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=6#ppig:df4b16774d397e)

Signals with no tender (false alarms): 2026-04-08 国土交通省大臣官房官庁営繕部 ／ 大臣官房官庁営繕部; 2026-04-09 国土交通省四国地方整備局 ／ 営繕部; 2026-04-14 国土交通省近畿地方整備局 ／ 営繕部.
Tenders with no signal (misses): [ppig:e04e83754ff6c0](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=6#ppig:e04e83754ff6c0) 2026-11-27; [ppig:06621d538facac](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=6#ppig:06621d538facac) 2026-11-27; [ppig:ba0b144b0695e6](https://www.i-ppi.jp/IPPI/SearchServices/Web/Search/Search/Search.aspx?tab=6#ppig:ba0b144b0695e6) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-04-01 to 2026-11-27; plus lab/corpus_extra/w4pw-jp-ppi-design-notices.jsonl (20765 tenders). Thresholds: lab/bench.py, top of file.
