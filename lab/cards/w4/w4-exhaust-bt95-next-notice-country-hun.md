# PROVEN: TED next-notice field, buyers in HUN

**Idea.** When a buyer writes in its own tender notice when the next call for the same thing will be published, the next call comes then.
**Rule.** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED notices 2021 to 2026: the old form field 'Estimated timing for further notices to be published' (recurrent procurement, section VI.1) and its eForms successor BT-95 (RecurringProcurementDescription)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 588 in the file, 544 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 53%: 289 of 544 (95% interval 49% to 57%) |
| Baseline 1: same organisations, random days away from the signal's own window | 31% (organisation level; after the signal: 53%; n=544) |
| Baseline 2: matched organisations without the signal | 6.7% (238 control organisations) |
| Same organisations, same length of time just before the signal | 28% |
| Lift over random days | 1.73 (95% interval 1.49 to 2.01) |
| Lift over matched organisations | 7.89 (95% interval 5.72 to 10.89) |
| Lead time (signal to tender) | median 385.0 days; middle half 312.0 to 746.0; 100% at least 30 days ahead (n=289) |
| Real tenders in scope | 8853; caught 360 (4.1%); missed 8493 |
| Of those in Viran's dataset | 133 in scope, 4 caught |

## What to tune: how far from the stated date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 544 | 37% (199) | 2.8% (245 of 8853) | 1.59 |
| balanced | 90 | 544 | 53% (289) | 4.1% (360 of 8853) | 1.73 |
| wide | 270 | 510 | 67% (341) | 6.1% (540 of 8853) | 1.48 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 544 scoreable signals (need 30)
- PASS **hit rate**: 53%, 95% interval 49% to 57% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 1.73 (95% interval 1.49 to 2.01) over a baseline of 31%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 7.89 (95% interval 5.72 to 10.89) over a baseline of 6.7%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 385.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-03-29: before 51% (194 of 382), after 59% (95 of 162)

## Leakage
- Signals with any linked tender: 377. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 588.

## Out of time
- cut 2023-03-29: before 51% (194 of 382), after 59% (95 of 162). Holds.

## Organisations
- 191 organisations in the signals, 191 found as buyers in the corpus (30 exact name, 0 by name inside name, 0 by key words, 161 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-08-30: ELI-HU Nonprofit Kft., Sugárvédelmi detektorok karbantartása | Estimated timing for further notices: 2023 utolsó negyedév | parsed window 2023-01-01..2023-12-31 (year) (438010-2021). [source](https://ted.europa.eu/en/notice/-/detail/438010-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2023-09-30.  
  **Happened** 2023-09-15, 746 days later: ELI-HU Nonprofit Kft., Sugárvédelmi műszerek karbantartása. [ted:556427-2023](https://ted.europa.eu/en/notice/-/detail/556427-2023)
- **Saw** 2022-02-18: Bábolna Nemzeti Ménesbirtok, BNM 2022. évi tavaszi növényvédő-szer beszerzése | Estimated timing for further notices: 2023. I. negyedév | parsed window 2023-01-01..2023-03-31 (quarter) (87713-2022). [source](https://ted.europa.eu/en/notice/-/detail/87713-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2023-05-15.  
  **Happened** 2022-12-27, 312 days later: Bábolna Nemzeti Ménesbirtok, BNM 2023. évi tavaszi növényvédő-szer beszerzése. [ted:726046-2022](https://ted.europa.eu/en/notice/-/detail/726046-2022)
- **Saw** 2022-05-27: Innovációs és Technológiai Minisztérium, Nagygép. gyűjt., előkez., kez. átad (MKB6/2022) | Estimated timing for further notices: 2022. IV.negyedév | parsed window 2022-10-01..2022-12-31 (quarter) (285091-2022). [source](https://ted.europa.eu/en/notice/-/detail/285091-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2023-02-13.  
  **Happened** 2022-12-21, 208 days later: Energiaügyi Minisztérium, Nagygép. gyűjt., előkez., kez. átad (MKB6/2023). [ted:711811-2022](https://ted.europa.eu/en/notice/-/detail/711811-2022)
- **Saw** 2022-12-02: Magyar Földgáztároló Zártkörűen Működő Részvénytársaság, Építési műszaki ellenőri tevékenység 3 évre -2022 | Estimated timing for further notices: 2025. III. negyedév | parsed window 2025-07-01..2025-09-30 (quarter) (668248-2022). [source](https://ted.europa.eu/en/notice/-/detail/668248-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2025-11-13.  
  **Happened** 2025-10-08, 1041 days later: Magyar Földgáztároló Zártkörűen Működő Részvénytársaság, Építési műszaki ellenőri tevékenység 3 évre- 2025. [ted:658005-2025](https://ted.europa.eu/en/notice/-/detail/658005-2025)
- **Saw** 2024-06-28: Budapest Főváros IX. kerület Ferencváros Önkormányzata, Fás szárú növények fenntartása 2024-25. ism. | BT-95: A további hirdetmények közzétételének tervezett ideje: 2025. II. negyedév | parsed window 2025-04-01..2025-06-30 (quarter) (384394-2024). [source](https://ted.europa.eu/en/notice/-/detail/384394-2024)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2025-08-14.  
  **Happened** 2025-07-18, 385 days later: Budapest Főváros IX. kerület Ferencváros Önkormányzata, Fás szárú növények fenntartási feladatai 2025-2027. [ted:472997-2025](https://ted.europa.eu/en/notice/-/detail/472997-2025)

Signals with no tender (false alarms): 2023-01-20 Szent Borbála Kórház (39574-2023); 2021-02-12 BKV Vasúti Járműjavító Szolgáltató Korlátolt Felelősségű Társaság (72171-2021); 2022-05-31 Miskolci Városgazda Városgazdálkodási Közhasznú Nonprofit Korlátolt Felelősségű Társaság (291611-2022).
Tenders with no signal (misses): [ted:824781-2026](https://ted.europa.eu/en/notice/-/detail/824781-2026) 2026-11-27; [ted:825029-2026](https://ted.europa.eu/en/notice/-/detail/825029-2026) 2026-11-27; [ted:825249-2026](https://ted.europa.eu/en/notice/-/detail/825249-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
