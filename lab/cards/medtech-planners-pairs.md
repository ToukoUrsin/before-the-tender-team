# DEAD: A planning-services notice for medical or lab technology (matched pairs)

**Idea.** A hospital that tenders medical-technology planning services will tender the equipment itself later.
**Rule.** If a buyer tenders medical-technology or lab planning services, expect its equipment competition within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TED planning-services notices (CPV 71) naming medical-technology or lab planning

**Verdict: DEAD.** these organisations publish such a tender anyway: 84% of random days are followed by one inside the window, so the best possible lift is 1.20 and the measured one is 1.19

| | |
|---|---|
| Signals | 39 in the file, 25 can be scored (window closed, source link present, inside the corpus) **matched pairs only: no hit rate** |
| A matching tender followed | 100%: 25 of 25 (95% interval 87% to 100%) |
| Baseline 1: same organisations, random days away from the signal's own window | 84% (organisation level; after the signal: 100%; n=22) |
| Baseline 2: matched organisations without the signal | 89% (123 control organisations) |
| Same organisations, same length of time just before the signal | 93% |
| Lift over random days | 1.19 (95% interval 0.97 to 1.45) |
| Lift over matched organisations | 1.12 (95% interval 0.96 to 1.31) |
| Lead time (signal to tender) | median 49.0 days; middle half 17.0 to 172.0; 64% at least 30 days ahead (n=25) |
| Real tenders in scope | 8704; caught 2453 (28%); missed 6251 |
| Of those in Viran's dataset | 82 in scope, 8 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 28 | 96% (27) | 14% (1182 of 8704) | 1.18 |
| balanced | 730 | 25 | 100% (25) | 28% (2453 of 8704) | 1.19 |
| wide | 1460 | 9 | 100% (9) | 57% (4977 of 8704) | n/a |

## Checks
- FAIL **complete signal list**: only signals already matched to a tender: no hit rate can be computed
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 25 scoreable signals (need 30)
- FAIL **hit rate**: 100%, 95% interval 87% to 100% (lower end must reach 10%); not a hit rate, the list holds only signals someone already matched
- FAIL **beats the same organisations on random days**: lift 1.19 (95% interval 0.97 to 1.45) over a baseline of 84%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.12 (95% interval 0.96 to 1.31) over a baseline of 89%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 49.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-05-15: before 100% (15 of 15), after 100% (10 of 10)

## Leakage
- Signals with any linked tender: 39. Tender on or before the signal (and none after): 0. Same procedure as the signal: 1. Share not ahead: 0%.
- Hits inside 7 days: 5 (20%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 39.

## Out of time
- cut 2023-05-15: before 100% (15 of 15), after 100% (10 of 10). Holds.

## Organisations
- 37 organisations in the signals, 37 found as buyers in the corpus (37 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-12-24: Health Service Executive (HSE), TED planning-services notice 659759-2021 (med-tech planner) | object: Mini-Competition for Civil/Structural Engineering for the Decentralization of the Campus Central Heating System at University Hospital Galway. [source](https://ted.europa.eu/en/notice/-/detail/659759-2021)  
  **Predicted** If a buyer tenders medical-technology or lab planning services, expect its equipment competition within 730 days. Window closes 2023-12-24.  
  **Happened** 2022-02-11, 49 days later: Health Service Executive (HSE), RFI Cytology Slide Processor Solution. [ted:73839-2022](https://ted.europa.eu/en/notice/-/detail/73839-2022)
- **Saw** 2022-09-06: Erzgebirgsklinikum gGmbH, TED planning-services notice 484886-2022 (med-tech planner) | object: Erzgebirgsklinikum Haus Olbernhau - Ersatzbeschaffung Computertomograph. [source](https://ted.europa.eu/en/notice/-/detail/484886-2022)  
  **Predicted** If a buyer tenders medical-technology or lab planning services, expect its equipment competition within 730 days. Window closes 2024-09-05.  
  **Happened** 2022-09-23, 17 days later: Erzgebirgsklinikum gGmbH, Haus Annaberg, Patientenlifter und Bettenwaage. [ted:518133-2022](https://ted.europa.eu/en/notice/-/detail/518133-2022)
- **Saw** 2022-09-06: Region Skåne, Koncernstab inköp och ekonomistyrning, TED planning-services notice 483873-2022 (med-tech planner) | object: SPECT och SPECT-CT. [source](https://ted.europa.eu/en/notice/-/detail/483873-2022)  
  **Predicted** If a buyer tenders medical-technology or lab planning services, expect its equipment competition within 730 days. Window closes 2024-09-05.  
  **Happened** 2022-09-09, 3 days later: Region Skåne, Koncernstab inköp och ekonomistyrning, Kontrastmedel 2023. [ted:489775-2022](https://ted.europa.eu/en/notice/-/detail/489775-2022)
- **Saw** 2023-05-15: Schwarzwald-Baar Klinikum Villingen-Schwenningen GmbH, 2023-05-15 | object: SBK / Beschaffung einer Lösung zur Saalvernetzung im Bereich OP-Säle im Krankenhausbetrieb (OP-DVMS). [source](https://ted.europa.eu/en/notice/-/detail/286931-2023)  
  **Predicted** If a buyer tenders medical-technology or lab planning services, expect its equipment competition within 730 days. Window closes 2025-05-14.  
  **Happened** 2024-01-31, 261 days later: Schwarzwald-Baar-Klinikum Villingen-Schwenningen GmbH, Technische Ausrüstung Radioonkologie Schwarzwald-Baar Klinikum. [ted:64391-2024](https://ted.europa.eu/en/notice/-/detail/64391-2024)
- **Saw** 2024-08-08: DB InfraGO AG – Geschäftsbereich Fahrweg (Bukr 16), TED planning-services notice 477759-2024 (med-tech planner) | object: BIM Planungsleistung für die EÜ An der Petersburg in Osnabrück Lph.1-3 übertr.; Lph. 4+6-7 opt.. [source](https://ted.europa.eu/en/notice/-/detail/477759-2024)  
  **Predicted** If a buyer tenders medical-technology or lab planning services, expect its equipment competition within 730 days. Window closes 2026-08-08.  
  **Happened** 2025-01-27, 172 days later: DB InfraGO AG – Geschäftsbereich Fahrweg (Bukr 16), mIRA München - VE02 Ver- u. Entsorgung und 50Hz EEA DB Fernverkehr AG (losweise)(Neuausschreibung). [ted:56469-2025](https://ted.europa.eu/en/notice/-/detail/56469-2025)
Tenders with no signal (misses): [ted:824721-2026](https://ted.europa.eu/en/notice/-/detail/824721-2026) 2026-11-27; [ted:824986-2026](https://ted.europa.eu/en/notice/-/detail/824986-2026) 2026-11-27; [ted:825243-2026](https://ted.europa.eu/en/notice/-/detail/825243-2026) 2026-11-27.

## Earlier claim
- {"where": "signals/proof/medtech-planners.md; work/medtech-planners/measure.json", "n_signals": null, "hit_rate": null, "median_lead_days": 120, "baseline": null, "verdict": "PARTIAL", "text": "Buyer-level cohort 2023H1-2024H1: 56 of 105 buyers with a planning notice later tendered equipment (53%) vs 604 of 1,241 other CPV-71 buyers of the same types (49%); Germany 52% vs 31%; median 120 days to first; covers 2.8% of equipment tenders"}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
