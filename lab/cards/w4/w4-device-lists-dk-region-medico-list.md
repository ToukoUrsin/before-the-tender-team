# PARTIAL: Denmark: device named on a region's yearly list of approved medical equipment purchases over DKK 1 million -> the region's own call for tenders for that device

**Idea.** Each January the regional council approves next year's big medical equipment purchases; the attachment names the device, the hospital and the amount, so a supplier knows months ahead which scanner or robot the region is about to buy.
**Rule.** If a region's approved yearly equipment list names a device, expect a call for tenders on TED (CPV 33 or 38) from that region naming the same device within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Region Midtjylland, regional council agenda item on medical equipment purchases, attachment 'pulje 2' (devices over DKK 1 million)

**Verdict: PARTIAL.** fails: hit rate (17%, 95% interval 8.5% to 31% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 0.72 (95% interval 0.31 to 1.66) over a baseline of 24%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 1.09 (95% interval 0.42 to 2.79) over a baseline of 16%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2022-01-01: before 28% (5 of 18), after 8.7% (2 of 23))

| | |
|---|---|
| Signals | 41 in the file, 41 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 17%: 7 of 41 (95% interval 8.5% to 31%) |
| Baseline 1: same organisations, random days away from the signal's own window | 24% (organisation level; after the signal: 17%; n=41) |
| Baseline 2: matched organisations without the signal | 16% (5 control organisations) |
| Same organisations, same length of time just before the signal | 4.3% |
| Lift over random days | 0.72 (95% interval 0.31 to 1.66) |
| Lift over matched organisations | 1.09 (95% interval 0.42 to 2.79) |
| Lead time (signal to tender) | median 55.0 days; middle half 55.0 to 90.5; 100% at least 30 days ahead (n=7) |
| Real tenders in scope | 278; caught 4 (1.4%); missed 274 |
| Of those in Viran's dataset | 34 in scope, 0 caught |

## What to tune: smallest approved amount we act on (EUR; DKK 1 m = EUR 134,000)
Fewer false alarms: raise the minimum value: keep only large signals. Fewer misses: lower the minimum value: let smaller signals through.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 670000 | 20 | 30% (6) | 1.4% (4 of 278) | 0.87 |
| balanced | 134000 | 41 | 17% (7) | 1.4% (4 of 278) | 0.72 |
| wide | 0 | 41 | 17% (7) | 1.4% (4 of 278) | 0.72 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 41 scoreable signals (need 30)
- FAIL **hit rate**: 17%, 95% interval 8.5% to 31% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.72 (95% interval 0.31 to 1.66) over a baseline of 24%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.09 (95% interval 0.42 to 2.79) over a baseline of 16%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 55.0 days (need 30)
- FAIL **holds after the cut date**: cut 2022-01-01: before 28% (5 of 18), after 8.7% (2 of 23)

## Leakage
- Signals with any linked tender: 7. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2022-01-01: before 28% (5 of 18), after 8.7% (2 of 23). Does not hold.

## Organisations
- 1 organisations in the signals, 1 found as buyers in the corpus (1 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-01-27: Region Midtjylland, Aarhus Universitetshospital: CT-skanner (CT scanner), approved DKK 8,000,000. [source](https://www.rm.dk/api/NewESDHBlock/DownloadFile?agendaPath=%5C%5CRMAPPS0221.onerm.dk%5CCMS01-EXT%5CESDH%20Data%5CRM_Internet%5Cdagsordener%5Cregionsraadet%202021%5C27-01-2021%5CAaben_dagsorden&appendixId=293687)  
  **Predicted** If a region's approved yearly equipment list names a device, expect a call for tenders on TED (CPV 33 or 38) from that region naming the same device within 365 days. Window closes 2022-01-27.  
  **Happened** 2021-03-23, 55 days later: Region Midtjylland, Udbud af rammeaftaler om MR-scannere, CT-scannere, angioudstyr til intervention og gennemlysningslejer. [ted:143298-2021](https://ted.europa.eu/en/notice/-/detail/143298-2021)
- **Saw** 2021-01-27: Region Midtjylland, Hospitalsenhed Midt: 1,5 T MR-scanner (MR scanner), approved DKK 9,000,000. [source](https://www.rm.dk/api/NewESDHBlock/DownloadFile?agendaPath=%5C%5CRMAPPS0221.onerm.dk%5CCMS01-EXT%5CESDH%20Data%5CRM_Internet%5Cdagsordener%5Cregionsraadet%202021%5C27-01-2021%5CAaben_dagsorden&appendixId=293687)  
  **Predicted** If a region's approved yearly equipment list names a device, expect a call for tenders on TED (CPV 33 or 38) from that region naming the same device within 365 days. Window closes 2022-01-27.  
  **Happened** 2021-03-23, 55 days later: Region Midtjylland, Udbud af rammeaftaler om MR-scannere, CT-scannere, angioudstyr til intervention og gennemlysningslejer. [ted:143298-2021](https://ted.europa.eu/en/notice/-/detail/143298-2021)
- **Saw** 2021-01-27: Region Midtjylland, Aarhus Universitetshospital: Interventionsstuer, 2 stk. (angiography / interventional room), approved DKK 13,600,000. [source](https://www.rm.dk/api/NewESDHBlock/DownloadFile?agendaPath=%5C%5CRMAPPS0221.onerm.dk%5CCMS01-EXT%5CESDH%20Data%5CRM_Internet%5Cdagsordener%5Cregionsraadet%202021%5C27-01-2021%5CAaben_dagsorden&appendixId=293687)  
  **Predicted** If a region's approved yearly equipment list names a device, expect a call for tenders on TED (CPV 33 or 38) from that region naming the same device within 365 days. Window closes 2022-01-27.  
  **Happened** 2021-03-23, 55 days later: Region Midtjylland, Udbud af rammeaftaler om MR-scannere, CT-scannere, angioudstyr til intervention og gennemlysningslejer. [ted:143298-2021](https://ted.europa.eu/en/notice/-/detail/143298-2021)
- **Saw** 2021-01-27: Region Midtjylland, Regionshospitalet Horsens: 3T MR-skanner (MR scanner), approved DKK 12,000,000. [source](https://www.rm.dk/api/NewESDHBlock/DownloadFile?agendaPath=%5C%5CRMAPPS0221.onerm.dk%5CCMS01-EXT%5CESDH%20Data%5CRM_Internet%5Cdagsordener%5Cregionsraadet%202021%5C27-01-2021%5CAaben_dagsorden&appendixId=293687)  
  **Predicted** If a region's approved yearly equipment list names a device, expect a call for tenders on TED (CPV 33 or 38) from that region naming the same device within 365 days. Window closes 2022-01-27.  
  **Happened** 2021-03-23, 55 days later: Region Midtjylland, Udbud af rammeaftaler om MR-scannere, CT-scannere, angioudstyr til intervention og gennemlysningslejer. [ted:143298-2021](https://ted.europa.eu/en/notice/-/detail/143298-2021)
- **Saw** 2023-01-25: Region Midtjylland, Regionshospitalet Horsens: Opgradering af MR skanner (MR scanner), approved DKK 4,300,000. [source](https://www.rm.dk/api/NewESDHBlock/DownloadFile?agendaPath=%5C%5CRMAPPS0221.onerm.dk%5CCMS01-EXT%5CESDH%20Data%5CRM_Internet%5Cdagsordener%5Cregionsraadet%202023%5C25-01-2023%5CAaben_dagsorden&appendixId=366044)  
  **Predicted** If a region's approved yearly equipment list names a device, expect a call for tenders on TED (CPV 33 or 38) from that region naming the same device within 365 days. Window closes 2024-01-25.  
  **Happened** 2023-05-31, 126 days later: Region Midtjylland, Kontrakt om Indkøb af 3T MR skanner til Aarhus Universitetshospital. [ted:324273-2023](https://ted.europa.eu/en/notice/-/detail/324273-2023)

Signals with no tender (false alarms): 2021-01-27 Region Midtjylland; 2021-01-27 Region Midtjylland; 2023-01-25 Region Midtjylland.
Tenders with no signal (misses): [ted:825479-2026](https://ted.europa.eu/en/notice/-/detail/825479-2026) 2026-11-27; [ted:825567-2026](https://ted.europa.eu/en/notice/-/detail/825567-2026) 2026-11-27; [ted:823483-2026](https://ted.europa.eu/en/notice/-/detail/823483-2026) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
