# PARTIAL: Denmark: device named on a region's yearly list of approved medical equipment purchases over DKK 1 million -> any procurement notice of the region for that device (call for tenders, direct-award notice or award notice)

**Idea.** The same list read as a forecast of the purchase itself, whatever the route: an open tender, a notice of an intended direct award, or an award notice after a call-off.
**Rule.** If a region's approved yearly equipment list names a device, expect a TED notice from that region naming the same device (call for tenders, direct-award notice or contract award; CPV 33 or 38) within 540 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Region Midtjylland, regional council agenda item on medical equipment purchases, attachment 'pulje 2' (devices over DKK 1 million)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.09 (95% interval 0.69 to 1.72) over a baseline of 45%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 1.29 (95% interval 0.79 to 2.12) over a baseline of 38%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 41 in the file, 41 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 49%: 20 of 41 (95% interval 34% to 64%) |
| Baseline 1: same organisations, random days away from the signal's own window | 45% (organisation level; after the signal: 49%; n=41) |
| Baseline 2: matched organisations without the signal | 38% (5 control organisations) |
| Same organisations, same length of time just before the signal | 48% |
| Lift over random days | 1.09 (95% interval 0.69 to 1.72) |
| Lift over matched organisations | 1.29 (95% interval 0.79 to 2.12) |
| Lead time (signal to tender) | median 320.0 days; middle half 55.0 to 386.8; 90% at least 30 days ahead (n=20) |
| Real tenders in scope | 580; caught 21 (3.6%); missed 559 |
| Of those in Viran's dataset | 55 in scope, 0 caught |

## What to tune: how long we wait for the notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 41 | 34% (14) | 2.1% (12 of 580) | 0.98 |
| balanced | 540 | 41 | 49% (20) | 3.6% (21 of 580) | 1.09 |
| wide | 730 | 41 | 56% (23) | 4.8% (28 of 580) | 1.36 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 41 scoreable signals (need 30)
- PASS **hit rate**: 49%, 95% interval 34% to 64% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.09 (95% interval 0.69 to 1.72) over a baseline of 45%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.29 (95% interval 0.79 to 2.12) over a baseline of 38%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 320.0 days (need 30)
- PASS **holds after the cut date**: cut 2022-01-01: before 44% (8 of 18), after 52% (12 of 23)

## Leakage
- Signals with any linked tender: 25. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2022-01-01: before 44% (8 of 18), after 52% (12 of 23). Holds.

## Organisations
- 1 organisations in the signals, 1 found as buyers in the corpus (1 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-01-27: Region Midtjylland, Aarhus Universitetshospital: Operationsmikroskop (microscope), approved DKK 1,875,000. [source](https://www.rm.dk/api/NewESDHBlock/DownloadFile?agendaPath=%5C%5CRMAPPS0221.onerm.dk%5CCMS01-EXT%5CESDH%20Data%5CRM_Internet%5Cdagsordener%5Cregionsraadet%202021%5C27-01-2021%5CAaben_dagsorden&appendixId=293687)  
  **Predicted** If a region's approved yearly equipment list names a device, expect a TED notice from that region naming the same device (call for tenders, direct-award notice or contract award; CPV 33 or 38) within 540 days. Window closes 2022-07-21.  
  **Happened** 2021-12-13, 320 days later: Region Midtjylland, Neuronavigationsudstyr. [ted:635415-2021](https://ted.europa.eu/en/notice/-/detail/635415-2021)
- **Saw** 2021-01-27: Region Midtjylland, Hospitalsenheden Vest: CT-skanner (CT scanner), approved DKK 6,000,000. [source](https://www.rm.dk/api/NewESDHBlock/DownloadFile?agendaPath=%5C%5CRMAPPS0221.onerm.dk%5CCMS01-EXT%5CESDH%20Data%5CRM_Internet%5Cdagsordener%5Cregionsraadet%202021%5C27-01-2021%5CAaben_dagsorden&appendixId=293687)  
  **Predicted** If a region's approved yearly equipment list names a device, expect a TED notice from that region naming the same device (call for tenders, direct-award notice or contract award; CPV 33 or 38) within 540 days. Window closes 2022-07-21.  
  **Happened** 2021-03-23, 55 days later: Region Midtjylland, Udbud af rammeaftaler om MR-scannere, CT-scannere, angioudstyr til intervention og gennemlysningslejer. [ted:143298-2021](https://ted.europa.eu/en/notice/-/detail/143298-2021)
- **Saw** 2021-01-27: Region Midtjylland, Hospitalsenhed Midt: LC-MS til analysering af vitamin A og E, MMA og projektprøver (LC-MS mass spectrometer), approved DKK 3,100,000. [source](https://www.rm.dk/api/NewESDHBlock/DownloadFile?agendaPath=%5C%5CRMAPPS0221.onerm.dk%5CCMS01-EXT%5CESDH%20Data%5CRM_Internet%5Cdagsordener%5Cregionsraadet%202021%5C27-01-2021%5CAaben_dagsorden&appendixId=293687)  
  **Predicted** If a region's approved yearly equipment list names a device, expect a TED notice from that region naming the same device (call for tenders, direct-award notice or contract award; CPV 33 or 38) within 540 days. Window closes 2022-07-21.  
  **Happened** 2022-02-16, 385 days later: Region Midtjylland, udstyr til væskekromatografi-tandemmassespektrometri (LC/MS-MS). [ted:84053-2022](https://ted.europa.eu/en/notice/-/detail/84053-2022)
- **Saw** 2021-01-27: Region Midtjylland, Regionshospitalet Horsens: 2 stk. Ekko apparatur (ultrasound / echocardiography), approved DKK 2,100,000. [source](https://www.rm.dk/api/NewESDHBlock/DownloadFile?agendaPath=%5C%5CRMAPPS0221.onerm.dk%5CCMS01-EXT%5CESDH%20Data%5CRM_Internet%5Cdagsordener%5Cregionsraadet%202021%5C27-01-2021%5CAaben_dagsorden&appendixId=293687)  
  **Predicted** If a region's approved yearly equipment list names a device, expect a TED notice from that region naming the same device (call for tenders, direct-award notice or contract award; CPV 33 or 38) within 540 days. Window closes 2022-07-21.  
  **Happened** 2022-04-15, 443 days later: Region Hovedstaden, Ultralydsudstyr 2022 - 2026. [ted:199127-2022](https://ted.europa.eu/en/notice/-/detail/199127-2022)
- **Saw** 2023-01-25: Region Midtjylland, Aarhus Universitetshospital: Delfinansiering af helkrops PET-CT skanner, jf. andet punkt på dagsordenen (PET/CT scanner), approved DKK 12,700,000. [source](https://www.rm.dk/api/NewESDHBlock/DownloadFile?agendaPath=%5C%5CRMAPPS0221.onerm.dk%5CCMS01-EXT%5CESDH%20Data%5CRM_Internet%5Cdagsordener%5Cregionsraadet%202023%5C25-01-2023%5CAaben_dagsorden&appendixId=366044)  
  **Predicted** If a region's approved yearly equipment list names a device, expect a TED notice from that region naming the same device (call for tenders, direct-award notice or contract award; CPV 33 or 38) within 540 days. Window closes 2024-07-18.  
  **Happened** 2023-02-10, 16 days later: Region Midtjylland, Levering, installation og idriftsættelse af 1 stk. helkrops PET/CT-skanner til AUH samt service på udstyret.. [ted:86247-2023](https://ted.europa.eu/en/notice/-/detail/86247-2023)

Signals with no tender (false alarms): 2021-01-27 Region Midtjylland; 2021-01-27 Region Midtjylland; 2023-01-25 Region Midtjylland.
Tenders with no signal (misses): [ted:824879-2026](https://ted.europa.eu/en/notice/-/detail/824879-2026) 2026-11-27; [ted:825479-2026](https://ted.europa.eu/en/notice/-/detail/825479-2026) 2026-11-27; [ted:825567-2026](https://ted.europa.eu/en/notice/-/detail/825567-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
