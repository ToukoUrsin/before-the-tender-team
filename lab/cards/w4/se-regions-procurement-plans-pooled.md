# PARTIAL: Sweden: regional procurement plans pooled (3 regions), device, lab and medical rows

**Idea.** A Swedish region lists in its yearly procurement plan each device it will tender and the planned quarter; the tender for that device follows.
**Rule.** If the region's procurement plan lists a device row, expect a TED contract notice (CPV 33 or 38) from the region naming that device within 540 days of the plan being public.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Upphandlingsplan PDFs of Region Skåne, Region Halland and Västra Götalandsregionen, medical-technology, laboratory and medical rows

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.38 (95% interval 1.22 to 1.56) over a baseline of 42%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 835 in the file, 537 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 59%: 315 of 537 (95% interval 54% to 63%) |
| Baseline 1: same organisations, random days away from the signal's own window | 42% (organisation level; after the signal: 59%; n=537) |
| Baseline 2: matched organisations without the signal | 32% (6 control organisations) |
| Same organisations, same length of time just before the signal | 47% |
| Lift over random days | 1.38 (95% interval 1.22 to 1.56) |
| Lift over matched organisations | 1.81 (95% interval 1.57 to 2.08) |
| Lead time (signal to tender) | median 121.0 days; middle half 52.5 to 290.0; 81% at least 30 days ahead (n=315) |
| Real tenders in scope | 1300; caught 813 (63%); missed 487 |
| Of those in Viran's dataset | 49 in scope, 37 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 537 | 51% (272) | 53% (690 of 1300) | 1.40 |
| balanced | 540 | 537 | 59% (315) | 63% (813 of 1300) | 1.38 |
| wide | 730 | 444 | 64% (282) | 74% (962 of 1300) | 1.34 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 537 scoreable signals (need 30)
- PASS **hit rate**: 59%, 95% interval 54% to 63% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.38 (95% interval 1.22 to 1.56) over a baseline of 42%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 1.81 (95% interval 1.57 to 2.08) over a baseline of 32%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 121.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-04-25: before 62% (234 of 377), after 51% (81 of 160)

## Leakage
- Signals with any linked tender: 457. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 8 (2.5%). Signals dated by an archive copy or an estimate: 239. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-04-25: before 62% (234 of 377), after 51% (81 of 160). Holds.

## Organisations
- 3 organisations in the signals, 3 found as buyers in the corpus (3 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-05-11: Region Skåne, Strålbehandling - utrustning för Brachyterapi | plan 2021, category MT, planned quarter not given. [source](http://web.archive.org/web/20210511065158/https://www.skane.se/siteassets/gora_affarer/dokument/upphandlingsplan_2021.pdf)  
  **Predicted** If the region's procurement plan lists a device row, expect a TED contract notice (CPV 33 or 38) from the region naming that device within 540 days of the plan being public. Window closes 2022-11-02.  
  **Happened** 2022-06-15, 400 days later: Region Skåne, Koncernstab inköp och ekonomistyrning, Utrustning för brachyterapi. [ted:320464-2022](https://ted.europa.eu/en/notice/-/detail/320464-2022)
- **Saw** 2023-03-06: Region Skåne, Endoskopi (ÖNH, urologi, kirurgi) | plan 2023, category MT, planned Q1. [source](http://web.archive.org/web/20230306112521/https://www.skane.se/siteassets/gora_affarer/dokument/upphandlingsplan_2023.pdf)  
  **Predicted** If the region's procurement plan lists a device row, expect a TED contract notice (CPV 33 or 38) from the region naming that device within 540 days of the plan being public. Window closes 2024-08-27.  
  **Happened** 2023-07-05, 121 days later: Region Skåne, Koncernstab inköp och ekonomistyrning, Ramavtal flexibel gastrointestinal endoskopi samt flexibel bronkoskopi. [ted:405887-2023](https://ted.europa.eu/en/notice/-/detail/405887-2023)
- **Saw** 2024-02-12: Västra Götalandsregionen, Ventilatorer neonatalvård | Opererande specialiteter | plan 2024, planned to be finished in quarter 4 of 2024. [source](https://web.archive.org/web/20250504030715/https://mellanarkiv-offentlig.vgregion.se/alfresco/s/archive/stream/public/v1/source/available/sofia/rs6082-777419440-708/surrogate/Upphandlingsplan%20VGR%202024.pdf)  
  **Predicted** If the region's procurement plan lists a device row, expect a TED contract notice (CPV 33 or 38) from the region naming that device within 540 days of the plan being public. Window closes 2025-08-05.  
  **Happened** 2024-04-04, 52 days later: Västra Götalandsregionen, Ventilatorer Neonatalvård. [ted:199708-2024](https://ted.europa.eu/en/notice/-/detail/199708-2024)
- **Saw** 2024-02-12: Västra Götalandsregionen, Digital-PCR utrustning | Laboratoriemedicin | plan 2024, planned to be finished in quarter 2 of 2024. [source](https://web.archive.org/web/20250504030715/https://mellanarkiv-offentlig.vgregion.se/alfresco/s/archive/stream/public/v1/source/available/sofia/rs6082-777419440-708/surrogate/Upphandlingsplan%20VGR%202024.pdf)  
  **Predicted** If the region's procurement plan lists a device row, expect a TED contract notice (CPV 33 or 38) from the region naming that device within 540 days of the plan being public. Window closes 2025-08-05.  
  **Happened** 2024-11-27, 289 days later: Västra Götalandsregionen, Digital-PCR utrustning. [ted:725057-2024](https://ted.europa.eu/en/notice/-/detail/725057-2024)
- **Saw** 2024-02-12: Västra Götalandsregionen, Förbrukning till ultraljud | Bild- och funktionsmedicin | plan 2024, planned to be finished in quarter 3 of 2024. [source](https://web.archive.org/web/20250504030715/https://mellanarkiv-offentlig.vgregion.se/alfresco/s/archive/stream/public/v1/source/available/sofia/rs6082-777419440-708/surrogate/Upphandlingsplan%20VGR%202024.pdf)  
  **Predicted** If the region's procurement plan lists a device row, expect a TED contract notice (CPV 33 or 38) from the region naming that device within 540 days of the plan being public. Window closes 2025-08-05.  
  **Happened** 2024-03-05, 22 days later: Västra Götalandsregionen, Ultraljudsutrustning för ögondiagnostik. [ted:133715-2024](https://ted.europa.eu/en/notice/-/detail/133715-2024)

Signals with no tender (false alarms): 2021-05-11 Region Skåne; 2023-02-10 Västra Götalandsregionen; 2024-05-24 Region Halland.
Tenders with no signal (misses): [ted:816128-2026](https://ted.europa.eu/en/notice/-/detail/816128-2026) 2026-11-24; [ted:807804-2026](https://ted.europa.eu/en/notice/-/detail/807804-2026) 2026-11-20; [ted:802904-2026](https://ted.europa.eu/en/notice/-/detail/802904-2026) 2026-11-18.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
