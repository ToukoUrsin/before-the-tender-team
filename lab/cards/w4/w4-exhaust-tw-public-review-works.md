# PARTIAL: Taiwan: public review of tender documents (PCC), works (工程)

**Idea.** A Taiwanese agency posts its draft tender documents for public review; the tender notice with the same case number follows. Slice: works (工程).
**Rule.** If an agency posts tender documents for works for public review, expect its tender notice with the same case number (same organisation) within 90 days of the review notice.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** Government e-Procurement System of Taiwan (PCC), daily notice lists, read through the g0v/OpenFun mirror API

**Verdict: PARTIAL.** fails: lead time (median 16.0 days (need 30))

| | |
|---|---|
| Signals | 5055 in the file, 4611 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 78%: 3606 of 4611 (95% interval 77% to 79%) |
| Baseline 1: same organisations, random days away from the signal's own window | 94% (organisation level; after the signal: 99%; n=4592) |
| Baseline 2: matched organisations without the signal | 97% (873 control organisations) |
| Same organisations, same length of time just before the signal | 98% |
| Lift over random days | 1.06 (95% interval 1.05 to 1.07) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.02 (95% interval 1.02 to 1.03) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 12 of 4094 codes ever seen in a notice |
| Lead time (signal to tender) | median 16.0 days; middle half 12.0 to 29.0; 24% at least 30 days ahead (n=3606) |
| Real tenders in scope | 456552; caught 7001 (1.5%); missed 449551 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 4885 | 60% (2950) | 0.8% (3676 of 456552) | 1.07 |
| balanced | 90 | 4611 | 78% (3606) | 1.5% (7001 of 456552) | 1.06 |
| wide | 180 | 4213 | 82% (3470) | 1.7% (7877 of 456552) | 1.05 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 4611 scoreable signals (need 30)
- PASS **hit rate**: 78%, 95% interval 77% to 79% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 4067 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.06 (95% interval 1.05 to 1.07) over a baseline of 94%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 16.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-09-24: before 79% (2551 of 3231), after 76% (1055 of 1380)

## Leakage
- Signals with any linked tender: 4067. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 2 (0.1%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 4094; already in a notice on or before the signal date: 12; only ever in awards, direct awards or prior notices (no call): 27.

## Out of time
- cut 2025-09-24: before 79% (2551 of 3231), after 76% (1055 of 1380). Holds.

## Organisations
- 709 organisations in the signals, 699 found as buyers in the corpus (699 exact name, 0 by name inside name, 0 by key words, 0 by national id); 10 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-03-20: 經濟部水利署北區水資源局, 石門水庫至新竹聯通管－道路埋設段工程 | case number 112B02 | construction | works | budget TWD 2,560,000,000 (3.13.20.1:112B02). [source](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.13.20.1&job_number=112B02&date=20230320&filename=DTG-1-70003528)  
  **Predicted** If an agency posts tender documents for works for public review, expect its tender notice with the same case number (same organisation) within 90 days of the review notice. Window closes 2023-06-18.  
  **Happened** 2023-05-08, 49 days later: 經濟部水利署北區水資源局, 石門水庫至新竹聯通管－道路埋設段工程. [pcc:TIQ-1-70241778](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.13.20.1&job_number=112B02&date=20230508&filename=TIQ-1-70241778)
- **Saw** 2023-06-27: 國家人權博物館, 國家人權博物館（白色恐怖景美紀念園區）修增建工程 | case number 11114 | construction | works | budget TWD 704,630,266 (A.25.12:11114). [source](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=A.25.12&job_number=11114&date=20230627&filename=DTG-1-70004563)  
  **Predicted** If an agency posts tender documents for works for public review, expect its tender notice with the same case number (same organisation) within 90 days of the review notice. Window closes 2023-09-25.  
  **Happened** 2023-07-26, 29 days later: 國家人權博物館, 國家人權博物館（白色恐怖景美紀念園區）修增建工程. [pcc:TIQ-1-70293074](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=A.25.12&job_number=11114&date=20230726&filename=TIQ-1-70293074)
- **Saw** 2024-07-12: 台灣電力股份有限公司雲林區營業處, 雲林區營業處113年丙工區配電外線工程 | case number 1201370003 | construction | works | budget TWD 175,000,000 (3.13.31.14:1201370003). [source](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.13.31.14&job_number=1201370003&date=20240712&filename=DTG-1-70007892)  
  **Predicted** If an agency posts tender documents for works for public review, expect its tender notice with the same case number (same organisation) within 90 days of the review notice. Window closes 2024-10-10.  
  **Happened** 2024-07-22, 10 days later: 台灣電力股份有限公司雲林區營業處, 雲林區營業處113年丙工區配電外線工程. [pcc:TIQ-1-70540606](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.13.31.14&job_number=1201370003&date=20240722&filename=TIQ-1-70540606)
- **Saw** 2024-12-25: 農業部農田水利署, 八卦山名間鄉旱灌區既有貯水池及蓄水池結構及附屬設施韌性工程(S3下池工區) | case number CH1131067 | construction | works | budget TWD 64,983,371 (A.19.6:CH1131067). [source](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=A.19.6&job_number=CH1131067&date=20241225&filename=DTG-1-70009193)  
  **Predicted** If an agency posts tender documents for works for public review, expect its tender notice with the same case number (same organisation) within 90 days of the review notice. Window closes 2025-03-25.  
  **Happened** 2025-01-10, 16 days later: 農業部農田水利署, 八卦山名間鄉旱灌區既有貯水池及蓄水池結構及附屬設施韌性工程(S3下池工區). [pcc:TIQ-1-70673510](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=A.19.6&job_number=CH1131067&date=20250110&filename=TIQ-1-70673510)
- **Saw** 2025-09-11: 交通部公路局南區養護工程分局, 甲仙段寶來站115年度轄管省道公路預約經常性災害緊急修復工程 | case number 1145025237 | construction | works | budget TWD 8,329,474 (A.15.3.3:1145025237). [source](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=A.15.3.3&job_number=1145025237&date=20250911&filename=DTG-1-70011175)  
  **Predicted** If an agency posts tender documents for works for public review, expect its tender notice with the same case number (same organisation) within 90 days of the review notice. Window closes 2025-12-10.  
  **Happened** 2025-09-23, 12 days later: 交通部公路局南區養護工程分局, 甲仙段寶來站115年度轄管省道公路預約經常性災害緊急修復工程. [pcc:TIQ-1-70846460](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=A.15.3.3&job_number=1145025237&date=20250923&filename=TIQ-1-70846460)

Signals with no tender (false alarms): 2023-01-03 臺北自來水事業處 (3.79.27:11205004203); 2024-07-08 臺灣港務股份有限公司臺中港務分公司 (3.15.86.2:A2E240666); 2025-09-17 屏東縣潮州鎮公所 (3.76.53.52:114-12-01).
Tenders with no signal (misses): [pcc:TIQ-1-71177724](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.13.31&job_number=0081400091&date=20261127&filename=TIQ-1-71177724) 2026-11-27; [pcc:TIQ-1-71176187](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=A.19.6&job_number=TT114A02&date=20261127&filename=TIQ-1-71176187) 2026-11-27; [pcc:TIQ-1-71178132](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.76.58&job_number=115A038&date=20261127&filename=TIQ-1-71178132) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-01-03 to 2026-11-27; plus lab/corpus_extra/w4-exhaust-tw-pcc-tenders.jsonl (705875 tenders). Thresholds: lab/bench.py, top of file.
