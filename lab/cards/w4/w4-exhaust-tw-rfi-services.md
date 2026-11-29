# PROVEN: Taiwan: public request for reference information from suppliers (PCC), services (勞務) by title words

**Idea.** A Taiwanese agency publicly asks suppliers for reference information (specifications, prices) before it tenders; the tender notice with the same case number follows. Slice: services (勞務).
**Rule.** If an agency publicly asks suppliers for reference information for services, expect its tender notice with the same case number (same organisation) within 90 days.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** Government e-Procurement System of Taiwan (PCC), daily notice lists, read through the g0v/OpenFun mirror API

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 25879 in the file, 23050 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 16%: 3771 of 23050 (95% interval 16% to 17%) |
| Baseline 1: same organisations, random days away from the signal's own window | 93% (organisation level; after the signal: 97%; n=22139) |
| Baseline 2: matched organisations without the signal | 95% (793 control organisations) |
| Same organisations, same length of time just before the signal | 97% |
| Lift over random days | 1.04 (95% interval 1.04 to 1.05) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.02 (95% interval 1.02 to 1.03) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 202 of 6280 codes ever seen in a notice |
| Lead time (signal to tender) | median 35.0 days; middle half 19.0 to 56.0; 58% at least 30 days ahead (n=3771) |
| Real tenders in scope | 480911; caught 5754 (1.2%); missed 475157 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 60 | 23958 | 13% (3136) | 0.9% (4302 of 480911) | 1.04 |
| balanced | 90 | 23050 | 16% (3771) | 1.2% (5754 of 480911) | 1.04 |
| wide | 180 | 20622 | 20% (4112) | 1.5% (7347 of 480911) | 1.03 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 23050 scoreable signals (need 30)
- PASS **hit rate**: 16%, 95% interval 16% to 17% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 185 of 5107 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.04 (95% interval 1.04 to 1.05) over a baseline of 93%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 2.3% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 35.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-11-18: before 17% (2714 of 16136), after 15% (1057 of 6914)

## Leakage
- Signals with any linked tender: 5107. Tender on or before the signal (and none after): 117. Same procedure as the signal: 0. Share not ahead: 2.3%.
- Hits inside 7 days: 254 (6.7%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 6280; already in a notice on or before the signal date: 202; only ever in awards, direct awards or prior notices (no call): 1173.

## Out of time
- cut 2025-11-18: before 17% (2714 of 16136), after 15% (1057 of 6914). Holds.

## Organisations
- 1165 organisations in the signals, 1079 found as buyers in the corpus (1078 exact name, 0 by name inside name, 1 by key words, 0 by national id); 86 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-02-22: 花蓮縣政府, 113年縣政宣導農民曆暨春聯設計印製案 | case number SK1120220C | other | services (3.76.55:SK1120220C). [source](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.76.55&job_number=SK1120220C&date=20230222&filename=PPW-1-70014401)  
  **Predicted** If an agency publicly asks suppliers for reference information for services, expect its tender notice with the same case number (same organisation) within 90 days. Window closes 2023-05-23.  
  **Happened** 2023-05-05, 72 days later: 花蓮縣政府, 花蓮縣政府113年縣政宣導農民曆暨春聯設計印製案. [pcc:TIQ-3-70241230](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.76.55&job_number=SK1120220C&date=20230505&filename=TIQ-3-70241230)
- **Saw** 2023-06-01: 財團法人國家衛生研究院, 委外檢測開口契約: 次世代基因體核酸定序實驗 一批 | case number 112B0E0461 | medical | services (92019239:112B0E0461). [source](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=92019239&job_number=112B0E0461&date=20230601&filename=PPW-1-70019842)  
  **Predicted** If an agency publicly asks suppliers for reference information for services, expect its tender notice with the same case number (same organisation) within 90 days. Window closes 2023-08-30.  
  **Happened** 2023-07-27, 56 days later: 財團法人國家衛生研究院, 委外檢測開口契約：次世代基因體核酸定序實驗一批. [pcc:TIQ-3-70293596](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=92019239&job_number=112B0E0461&date=20230727&filename=TIQ-3-70293596)
- **Saw** 2024-02-21: 花蓮縣政府, 113年度花蓮縣水土保持管理專業服務計畫 | case number HLSWC-113-003 | other | services (3.76.55:HLSWC-113-003). [source](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.76.55&job_number=HLSWC-113-003&date=20240221&filename=PPW-1-70035836)  
  **Predicted** If an agency publicly asks suppliers for reference information for services, expect its tender notice with the same case number (same organisation) within 90 days. Window closes 2024-05-21.  
  **Happened** 2024-03-11, 19 days later: 花蓮縣政府, 113年度花蓮縣水土保持管理專業服務計畫. [pcc:TIQ-3-70449450](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.76.55&job_number=HLSWC-113-003&date=20240311&filename=TIQ-3-70449450)
- **Saw** 2024-04-22: 國防部陸軍司令部, 關西營區手榴彈投擲場設施整修工程委託規劃設計技術服務 | case number 113-1141137103700190 | construction | services (3.5.47:113-1141137103700190). [source](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.5.47&job_number=113-1141137103700190&date=20240422&filename=PPW-1-70039732)  
  **Predicted** If an agency publicly asks suppliers for reference information for services, expect its tender notice with the same case number (same organisation) within 90 days. Window closes 2024-07-21.  
  **Happened** 2024-04-30, 8 days later: 國防部陸軍司令部, 關西營區手榴彈投擲場設施整修工程委託規劃設計技術服務. [pcc:TIQ-3-70483996](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.5.47&job_number=113-1141137103700190&date=20240430&filename=TIQ-3-70483996)
- **Saw** 2025-12-26: 國防部軍醫局, 照顧服務員勞務委外 | case number NM15028P028 | other | services (3.5.11:NM15028P028). [source](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.5.11&job_number=NM15028P028&date=20251226&filename=PPW-1-70088576)  
  **Predicted** If an agency publicly asks suppliers for reference information for services, expect its tender notice with the same case number (same organisation) within 90 days. Window closes 2026-03-26.  
  **Happened** 2026-01-30, 35 days later: 國防部軍醫局, 照顧服務員勞務委外. [pcc:TIQ-1-70954757](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.5.11&job_number=NM15028P028&date=20260130&filename=TIQ-1-70954757)

Signals with no tender (false alarms): 2023-01-03 行政院原子能委員會核能研究所 (3.37.1:111123000001); 2024-09-06 國防部海軍司令部 (3.5.48:PE14602P); 2025-10-23 台灣電力股份有限公司台中發電廠 (3.13.31.45:C20253711020).
Tenders with no signal (misses): [pcc:TIQ-1-71177724](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.13.31&job_number=0081400091&date=20261127&filename=TIQ-1-71177724) 2026-11-27; [pcc:TIQ-1-71176187](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=A.19.6&job_number=TT114A02&date=20261127&filename=TIQ-1-71176187) 2026-11-27; [pcc:TIQ-1-71178132](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.76.58&job_number=115A038&date=20261127&filename=TIQ-1-71178132) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-01-03 to 2026-11-27; plus lab/corpus_extra/w4-exhaust-tw-pcc-tenders.jsonl (705875 tenders). Thresholds: lab/bench.py, top of file.
