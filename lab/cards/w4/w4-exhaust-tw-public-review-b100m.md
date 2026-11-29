# PARTIAL: Taiwan: public review of tender documents (PCC), budget of TWD 100 million or more

**Idea.** A Taiwanese agency posts its draft tender documents for public review; the tender notice with the same case number follows. Slice: stated budget of TWD 100 million or more.
**Rule.** If an agency posts its tender documents for public review with a budget of TWD 100 million or more, expect its tender notice with the same case number (same organisation) within 90 days of the review notice.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** Government e-Procurement System of Taiwan (PCC), daily notice lists, read through the g0v/OpenFun mirror API

**Verdict: PARTIAL.** fails: lead time (median 20.0 days (need 30))

| | |
|---|---|
| Signals | 2879 in the file, 2699 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 75%: 2034 of 2699 (95% interval 74% to 77%) |
| Baseline 1: same organisations, random days away from the signal's own window | 95% (organisation level; after the signal: 99%; n=2682) |
| Baseline 2: matched organisations without the signal | 96% (835 control organisations) |
| Same organisations, same length of time just before the signal | 98% |
| Lift over random days | 1.04 (95% interval 1.03 to 1.05) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.03 (95% interval 1.02 to 1.04) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 16 of 2340 codes ever seen in a notice |
| Lead time (signal to tender) | median 20.0 days; middle half 13.0 to 35.0; 31% at least 30 days ahead (n=2034) |
| Real tenders in scope | 376646; caught 3663 (1.0%); missed 372983 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 2879 | 53% (1529) | 0.4% (1682 of 376646) | 1.05 |
| balanced | 90 | 2699 | 75% (2034) | 1.0% (3663 of 376646) | 1.04 |
| wide | 180 | 2452 | 80% (1957) | 1.1% (4266 of 376646) | 1.04 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 2699 scoreable signals (need 30)
- PASS **hit rate**: 75%, 95% interval 74% to 77% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 2320 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.04 (95% interval 1.03 to 1.05) over a baseline of 95%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 20.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-09-25: before 75% (1410 of 1889), after 77% (624 of 810)

## Leakage
- Signals with any linked tender: 2320. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 2340; already in a notice on or before the signal date: 16; only ever in awards, direct awards or prior notices (no call): 20.

## Out of time
- cut 2025-09-25: before 75% (1410 of 1889), after 77% (624 of 810). Holds.

## Organisations
- 488 organisations in the signals, 476 found as buyers in the corpus (475 exact name, 0 by name inside name, 1 by key words, 0 by national id); 12 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-11-07: 屏東縣屏東市公所, 屏東市歸園第三納骨堂新建統包工程 | case number 112049 | construction | works | budget TWD 126,700,000 (3.76.53.51:112049). [source](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.76.53.51&job_number=112049&date=20231107&filename=DTG-1-70005738)  
  **Predicted** If an agency posts its tender documents for public review with a budget of TWD 100 million or more, expect its tender notice with the same case number (same organisation) within 90 days of the review notice. Window closes 2024-02-05.  
  **Happened** 2023-12-12, 35 days later: 屏東縣屏東市公所, 屏東市歸園第三納骨堂新建統包工程. [pcc:TIQ-1-70389651](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.76.53.51&job_number=112049&date=20231212&filename=TIQ-1-70389651)
- **Saw** 2024-01-31: 臺東縣政府, 111年0918地震-鹿野鄉寶華大橋改建工程 | case number 113190110044 | construction | works | budget TWD 560,770,000 (3.76.54:113190110044). [source](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.76.54&job_number=113190110044&date=20240131&filename=DTG-1-70006468)  
  **Predicted** If an agency posts its tender documents for public review with a budget of TWD 100 million or more, expect its tender notice with the same case number (same organisation) within 90 days of the review notice. Window closes 2024-04-30.  
  **Happened** 2024-02-20, 20 days later: 臺東縣政府, 111年0918地震-鹿野鄉寶華大橋改建工程. [pcc:TIQ-1-70438120](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.76.54&job_number=113190110044&date=20240220&filename=TIQ-1-70438120)
- **Saw** 2024-11-13: 國營臺灣鐵路股份有限公司, 臺鐵電務智慧化提升計畫(變電站氣體絕緣開關設備GIS購置及相關設備更新) | case number 113LC0060Q | it | goods | budget TWD 1,012,011,000 (A.15.24:113LC0060Q). [source](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=A.15.24&job_number=113LC0060Q&date=20241113&filename=DTG-1-70008856)  
  **Predicted** If an agency posts its tender documents for public review with a budget of TWD 100 million or more, expect its tender notice with the same case number (same organisation) within 90 days of the review notice. Window closes 2025-02-11.  
  **Happened** 2024-11-26, 13 days later: 國營臺灣鐵路股份有限公司, 臺鐵電務智慧化提升計畫(變電站氣體絕緣開關設備GIS購置及相關設備更新). [pcc:TIQ-1-70630653](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=A.15.24&job_number=113LC0060Q&date=20241126&filename=TIQ-1-70630653)
- **Saw** 2026-02-06: 衛生福利部苗栗醫院, 衛生福利部所屬醫院第十三屆衛材及醫療用器械聯合採購案 | case number MLH11502000 | medical | goods | budget TWD 7,826,692,468 (A.21.100.34:MLH11502000). [source](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=A.21.100.34&job_number=MLH11502000&date=20260206&filename=DTG-1-70012471)  
  **Predicted** If an agency posts its tender documents for public review with a budget of TWD 100 million or more, expect its tender notice with the same case number (same organisation) within 90 days of the review notice. Window closes 2026-05-07.  
  **Happened** 2026-04-02, 55 days later: 衛生福利部苗栗醫院, 衛生福利部所屬醫院第十三屆衛材及醫療用器械聯合採購案. [pcc:TIQ-7-70994256](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=A.21.100.34&job_number=MLH11502000&date=20260402&filename=TIQ-7-70994256)
- **Saw** 2026-06-26: 台北市電腦商業同業公會, 115年度第一次「加強投資綠色成長淨零產業委託投資管理計畫」 | case number TCAGN11501 | other | services | budget TWD 712,800,000 (04170821:TCAGN11501). [source](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=04170821&job_number=TCAGN11501&date=20260626&filename=DTG-1-70013882)  
  **Predicted** If an agency posts its tender documents for public review with a budget of TWD 100 million or more, expect its tender notice with the same case number (same organisation) within 90 days of the review notice. Window closes 2026-09-24.  
  **Happened** 2026-07-06, 10 days later: 台北市電腦商業同業公會, 115年度第一次「加強投資綠色成長淨零產業委託投資管理計畫」. [pcc:TIQ-3-71063648](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=04170821&job_number=TCAGN11501&date=20260706&filename=TIQ-3-71063648)

Signals with no tender (false alarms): 2023-01-03 臺北自來水事業處 (3.79.27:11205004203); 2024-06-14 新北市政府水利局 (3.82.25:1131117442); 2025-07-17 交通部高速公路局南區養護工程分局 (3.15.28.3:114D010P020).
Tenders with no signal (misses): [pcc:TIQ-1-71177724](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.13.31&job_number=0081400091&date=20261127&filename=TIQ-1-71177724) 2026-11-27; [pcc:TIQ-1-71176187](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=A.19.6&job_number=TT114A02&date=20261127&filename=TIQ-1-71176187) 2026-11-27; [pcc:TIQ-1-71178132](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.76.58&job_number=115A038&date=20261127&filename=TIQ-1-71178132) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-01-03 to 2026-11-27; plus lab/corpus_extra/w4-exhaust-tw-pcc-tenders.jsonl (705875 tenders). Thresholds: lab/bench.py, top of file.
