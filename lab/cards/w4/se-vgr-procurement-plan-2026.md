# PARTIAL: Sweden: Västra Götaland procurement plans, medical, lab and drug rows

**Idea.** A Swedish region lists each device procurement it will start and when; the tender for that device follows.
**Rule.** If the plan lists a medical, lab or drug procurement, expect a TED notice (contract notice or direct-award notice) from the region naming that item within 285 days of the plan.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Västra Götalandsregionen Upphandlingsplan (PDFs in the region's public records archive): plans 2023, 2024, 2026-2027 and June 2026 to Dec 2027

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.38 (95% interval 1.16 to 1.64) over a baseline of 44%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 310 in the file, 251 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 61%: 152 of 251 (95% interval 54% to 66%) |
| Baseline 1: same organisations, random days away from the signal's own window | 44% (organisation level; after the signal: 61%; n=251) |
| Baseline 2: matched organisations without the signal | 33% (5 control organisations) |
| Same organisations, same length of time just before the signal | 49% |
| Lift over random days | 1.38 (95% interval 1.16 to 1.64) |
| Lift over matched organisations | 1.86 (95% interval 1.52 to 2.28) |
| Lead time (signal to tender) | median 70.0 days; middle half 27.8 to 121.0; 72% at least 30 days ahead (n=152) |
| Real tenders in scope | 526; caught 250 (48%); missed 276 |
| Of those in Viran's dataset | 13 in scope, 10 caught |

## What to tune: which plan rows count: only rows with a fixed start date, or also the rows that give only a quarter or half-year
Fewer false alarms: keep only the strictest source. Fewer misses: add the looser sources.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | ["spring 2026", "autumn 2026"] | 35 | 74% (26) | 15% (78 of 526) | 1.49 |
| balanced | ["autumn 2026", "autumn 2026 to spring 2027", "plan 2023 by quarter", "plan 2024 by quarter", "spring 2026", "spring 2027 to autumn 2027"] | 251 | 61% (152) | 48% (250 of 526) | 1.38 |
| wide | ["autumn 2026", "autumn 2026 to spring 2027", "plan 2023 by quarter", "plan 2024 by quarter", "spring 2026", "spring 2027 to autumn 2027"] | 251 | 61% (152) | 48% (250 of 526) | 1.38 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 251 scoreable signals (need 30)
- PASS **hit rate**: 61%, 95% interval 54% to 66% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.38 (95% interval 1.16 to 1.64) over a baseline of 44%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 1.86 (95% interval 1.52 to 2.28) over a baseline of 33%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 70.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-02-12: before 60% (110 of 182), after 61% (42 of 69)

## Leakage
- Signals with any linked tender: 174. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-02-12: before 60% (110 of 182), after 61% (42 of 69). Holds.

## Organisations
- 1 organisations in the signals, 1 found as buyers in the corpus (1 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-02-10: Västra Götalandsregionen, Handkirurgiska implantat | Opererande specialiteter | plan 2023, planned to be finished in quarter 1 of 2023. [source](https://web.archive.org/web/20240706132046/https://mellanarkiv-offentlig.vgregion.se/alfresco/s/archive/stream/public/v1/source/available/sofia/rs6082-777419440-473/native/Upphandlingsplan%20VGR%202023.pdf)  
  **Predicted** If the plan lists a medical, lab or drug procurement, expect a TED notice (contract notice or direct-award notice) from the region naming that item within 285 days of the plan. Window closes 2023-11-22.  
  **Happened** 2023-04-21, 70 days later: Västra Götalandsregionen, Ortopediska frakturimplantat. [ted:239424-2023](https://ted.europa.eu/en/notice/-/detail/239424-2023)
- **Saw** 2024-02-12: Västra Götalandsregionen, Förlossningssängar | Opererande specialiteter | plan 2024, planned to be finished in quarter 3 of 2024. [source](https://web.archive.org/web/20250504030715/https://mellanarkiv-offentlig.vgregion.se/alfresco/s/archive/stream/public/v1/source/available/sofia/rs6082-777419440-708/surrogate/Upphandlingsplan%20VGR%202024.pdf)  
  **Predicted** If the plan lists a medical, lab or drug procurement, expect a TED notice (contract notice or direct-award notice) from the region naming that item within 285 days of the plan. Window closes 2024-11-23.  
  **Happened** 2024-06-12, 121 days later: Västra Götalandsregionen, Förlossningssängar. [ted:347198-2024](https://ted.europa.eu/en/notice/-/detail/347198-2024)
- **Saw** 2024-02-12: Västra Götalandsregionen, Ögon förbrukning mottagning | Opererande specialiteter | plan 2024, planned to be finished in quarter 4 of 2024. [source](https://web.archive.org/web/20250504030715/https://mellanarkiv-offentlig.vgregion.se/alfresco/s/archive/stream/public/v1/source/available/sofia/rs6082-777419440-708/surrogate/Upphandlingsplan%20VGR%202024.pdf)  
  **Predicted** If the plan lists a medical, lab or drug procurement, expect a TED notice (contract notice or direct-award notice) from the region naming that item within 285 days of the plan. Window closes 2024-11-23.  
  **Happened** 2024-02-27, 15 days later: Västra Götalandsregionen, Endoskopisk utrustning. [ted:120821-2024](https://ted.europa.eu/en/notice/-/detail/120821-2024)
- **Saw** 2026-02-11: Västra Götalandsregionen, Regional anestesi och centrala infarter | Opererande specialiteter | planned start 2026-01-12. [source](https://mellanarkiv-offentlig.vgregion.se/alfresco/s/archive/stream/public/v1/source/available/sofia/rs6082-777419440-1224/native/Upphandlingsplan%202026-2027.pdf)  
  **Predicted** If the plan lists a medical, lab or drug procurement, expect a TED notice (contract notice or direct-award notice) from the region naming that item within 285 days of the plan. Window closes 2026-11-23.  
  **Happened** 2026-03-10, 27 days later: Västra Götalandsregionen, Patientmonitoreringssystem. [ted:164336-2026](https://ted.europa.eu/en/notice/-/detail/164336-2026)
- **Saw** 2026-02-11: Västra Götalandsregionen, HLR dockor | Medicinska specialiteter | planned start 2026-01-05. [source](https://mellanarkiv-offentlig.vgregion.se/alfresco/s/archive/stream/public/v1/source/available/sofia/rs6082-777419440-1224/native/Upphandlingsplan%202026-2027.pdf)  
  **Predicted** If the plan lists a medical, lab or drug procurement, expect a TED notice (contract notice or direct-award notice) from the region naming that item within 285 days of the plan. Window closes 2026-11-23.  
  **Happened** 2026-09-16, 217 days later: Västra Götalandsregionen, HLR dockor RFI Request for Information. [ted:638666-2026](https://ted.europa.eu/en/notice/-/detail/638666-2026)

Signals with no tender (false alarms): 2023-02-10 Västra Götalandsregionen; 2024-02-12 Västra Götalandsregionen; 2024-02-12 Västra Götalandsregionen.
Tenders with no signal (misses): [ted:599101-2026](https://ted.europa.eu/en/notice/-/detail/599101-2026) 2026-08-31; [ted:591098-2026](https://ted.europa.eu/en/notice/-/detail/591098-2026) 2026-08-27; [ted:570303-2026](https://ted.europa.eu/en/notice/-/detail/570303-2026) 2026-08-18.

## Earlier claim
- {"where": "signals/proof/portal-lag-exhaust.md Part 2b; WRITEUP.md section 3 (Swedish region plans 54 to 63%); AUDIT.md section 2", "n_signals": 35, "hit_rate": 0.63, "median_lead_days": 203, "baseline": null, "verdict": "PROVEN", "text": "spring-2026 medical rows: 22 of 35 (63%) got a TED contract notice or direct-award notice after 2026-02-11 within 9.5 months (2 inferred; 71% counting RFIs); medtech median 203 days; hits matched by hand"}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
