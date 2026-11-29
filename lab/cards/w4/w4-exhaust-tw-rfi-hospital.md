# PROVEN: Taiwan: public request for reference information from suppliers (PCC), hospitals

**Idea.** A Taiwanese agency publicly asks suppliers for reference information (specifications, prices) before it tenders; the tender notice with the same case number follows. Slice: public hospitals.
**Rule.** If a public hospital publicly asks suppliers for reference information, expect its tender notice with the same case number (same organisation) within 90 days.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** Government e-Procurement System of Taiwan (PCC), daily notice lists, read through the g0v/OpenFun mirror API

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 3123 in the file, 2881 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 42%: 1200 of 2881 (95% interval 40% to 43%) |
| Baseline 1: same organisations, random days away from the signal's own window | 99% (organisation level; after the signal: 100%; n=2881) |
| Baseline 2: matched organisations without the signal | 98% (169 control organisations) |
| Same organisations, same length of time just before the signal | 99% |
| Lift over random days | 1.01 (95% interval 1.00 to 1.01) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.02 (95% interval 1.01 to 1.02) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 31 of 1641 codes ever seen in a notice |
| Lead time (signal to tender) | median 30.0 days; middle half 20.0 to 47.0; 51% at least 30 days ahead (n=1200) |
| Real tenders in scope | 73817; caught 1945 (2.6%); missed 71872 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 60 | 2961 | 36% (1052) | 2.1% (1519 of 73817) | 1.01 |
| balanced | 90 | 2881 | 42% (1200) | 2.6% (1945 of 73817) | 1.01 |
| wide | 180 | 2591 | 50% (1284) | 3.3% (2420 of 73817) | 1.01 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 2881 scoreable signals (need 30)
- PASS **hit rate**: 42%, 95% interval 40% to 43% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 31 of 1530 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.01 (95% interval 1.00 to 1.01) over a baseline of 99%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 1.0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 30.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-10-29: before 42% (857 of 2018), after 40% (343 of 863)

## Leakage
- Signals with any linked tender: 1530. Tender on or before the signal (and none after): 16. Same procedure as the signal: 0. Share not ahead: 1.0%.
- Hits inside 7 days: 27 (2.2%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 1641; already in a notice on or before the signal date: 31; only ever in awards, direct awards or prior notices (no call): 111.

## Out of time
- cut 2025-10-29: before 42% (857 of 2018), after 40% (343 of 863). Holds.

## Organisations
- 48 organisations in the signals, 48 found as buyers in the corpus (48 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-05-25: 臺北榮民總醫院, 臺北榮民總醫院冰箱、冷凍冷藏櫃維修開口契約 | case number 11221076 | medical | services (3.32.80:11221076). [source](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.32.80&job_number=11221076&date=20230525&filename=PPW-1-70019435)  
  **Predicted** If a public hospital publicly asks suppliers for reference information, expect its tender notice with the same case number (same organisation) within 90 days. Window closes 2023-08-23.  
  **Happened** 2023-06-08, 14 days later: 臺北榮民總醫院, 臺北榮民總醫院冰箱、冷凍冷藏櫃維修開口契約. [pcc:ttd-70311978](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.32.80&job_number=11221076&date=20230608&filename=ttd-70311978)
- **Saw** 2023-07-27: 臺北榮民總醫院, 結核菌實驗室空調及附屬設備維護保養 | case number 11222114 | medical | services (3.32.80:11222114). [source](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.32.80&job_number=11222114&date=20230727&filename=PPW-1-70023111)  
  **Predicted** If a public hospital publicly asks suppliers for reference information, expect its tender notice with the same case number (same organisation) within 90 days. Window closes 2023-10-25.  
  **Happened** 2023-08-16, 20 days later: 臺北榮民總醫院, 結核菌實驗室空調及附屬設備維護保養. [pcc:TIQ-1-70304109](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.32.80&job_number=11222114&date=20230816&filename=TIQ-1-70304109)
- **Saw** 2023-08-31: 衛生福利部彰化醫院, 球曩椎體成形術系統等6項醫療器材採購案 | case number CHH112142 | medical | goods (A.21.100.37:CHH112142). [source](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=A.21.100.37&job_number=CHH112142&date=20230831&filename=PPW-1-70025209)  
  **Predicted** If a public hospital publicly asks suppliers for reference information, expect its tender notice with the same case number (same organisation) within 90 days. Window closes 2023-11-29.  
  **Happened** 2023-10-17, 47 days later: 衛生福利部彰化醫院, 球囊椎體成形術系統等5項醫療器材採購案. [pcc:ttd-70401382](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=A.21.100.37&job_number=CHH112142&date=20231017&filename=ttd-70401382)
- **Saw** 2024-03-07: 衛生福利部屏東醫院, 麻醉深度感測器 | case number 113OR-05 | medical | goods (A.21.100.44:113OR-05). [source](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=A.21.100.44&job_number=113OR-05&date=20240307&filename=PPW-1-70036922)  
  **Predicted** If a public hospital publicly asks suppliers for reference information, expect its tender notice with the same case number (same organisation) within 90 days. Window closes 2024-06-05.  
  **Happened** 2024-05-16, 70 days later: 衛生福利部屏東醫院, 麻醉深度感測器. [pcc:TIQ-11-70496456](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=A.21.100.44&job_number=113OR-05&date=20240516&filename=TIQ-11-70496456)
- **Saw** 2025-04-08: 臺中榮民總醫院, 全自動採血試管備管系統四年期維護保養開口合約 | case number 114I71402 | medical | services (3.32.81:114I71402). [source](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.32.81&job_number=114I71402&date=20250408&filename=PPW-1-70063714)  
  **Predicted** If a public hospital publicly asks suppliers for reference information, expect its tender notice with the same case number (same organisation) within 90 days. Window closes 2025-07-07.  
  **Happened** 2025-05-08, 30 days later: 臺中榮民總醫院, 全自動採血試管備管系統四年期維護保養開口合約. [pcc:TIQ-1-70754075](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.32.81&job_number=114I71402&date=20250508&filename=TIQ-1-70754075)

Signals with no tender (false alarms): 2023-01-03 臺北榮民總醫院 (3.32.80:111003Q); 2024-08-15 衛生福利部花蓮醫院 (A.21.100.47:115); 2025-10-08 臺北榮民總醫院桃園分院 (3.32.80.5:TYM11410-09).
Tenders with no signal (misses): [pcc:TIQ-7-71178766](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.9.26.3&job_number=S115-K25&date=20261127&filename=TIQ-7-71178766) 2026-11-27; [pcc:ttd-71403125](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=A.21.100.34&job_number=MLH11502011&date=20261127&filename=ttd-71403125) 2026-11-27; [pcc:TIQ-7-71178043](https://openfunltd.github.io/pcc-viewer/tender.html?unit_id=3.9.26.3&job_number=S115-K28C&date=20261127&filename=TIQ-7-71178043) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-01-03 to 2026-11-27; plus lab/corpus_extra/w4-exhaust-tw-pcc-tenders.jsonl (705875 tenders). Thresholds: lab/bench.py, top of file.
