# PROVEN: TED prior notices with a planned date: lab (same title start)

**Idea.** A prior information notice in the new TED forms can carry the planned publication date of the contract notice. Almost nobody reads that field. If buyers keep it, a supplier knows the month of the call from the day of the prior notice.
**Rule.** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV and the same title start within 90 days either side of that date.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TED search API, field future-notice (eForms BT-127, planned date of the future contract notice) on planning notices

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 1038 in the file, 893 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 38%: 336 of 893 (95% interval 35% to 41%) |
| Baseline 1: same organisations, random days away from the signal's own window | 2.1% (organisation level; after the signal: 38%; n=893) |
| Baseline 2: matched organisations without the signal | 0.1% (1074 control organisations) |
| Same organisations, same length of time just before the signal | 4.8% |
| Lift over random days | 17.84 (95% interval 11.33 to 28.11) |
| Lift over matched organisations | 258.85 (95% interval 46.36 to 1445.32) |
| Lead time (signal to tender) | median 41.0 days; middle half 21.0 to 72.0; 65% at least 30 days ahead (n=336) |
| Real tenders in scope | 44858; caught 466 (1.0%); missed 44392 |
| Of those in Viran's dataset | 1094 in scope, 13 caught |

## What to tune: how far from the planned date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 956 | 27% (262) | 0.7% (328 of 44858) | 18.40 |
| balanced | 90 | 893 | 38% (336) | 1.0% (466 of 44858) | 17.84 |
| wide | 270 | 721 | 40% (291) | 1.2% (536 of 44858) | 10.94 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 893 scoreable signals (need 30)
- PASS **hit rate**: 38%, 95% interval 35% to 41% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 17.84 (95% interval 11.33 to 28.11) over a baseline of 2.1%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 258.85 (95% interval 46.36 to 1445.32) over a baseline of 0.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 41.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-10-02: before 35% (219 of 628), after 44% (117 of 265)

## Leakage
- Signals with any linked tender: 404. Tender on or before the signal (and none after): 1. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 28 (8.3%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 1038.

## Out of time
- cut 2025-10-02: before 35% (219 of 628), after 44% (117 of 265). Holds.

## Organisations
- 346 organisations in the signals, 346 found as buyers in the corpus (128 exact name, 0 by name inside name, 0 by key words, 218 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-01-27: Latvijas Valsts koksnes ķīmijas institūts, Latvia – Laboratory, optical and precision equipments (excl. glasses) – Par bioreaktora prototipa komponenšu, laboratorijas materiālu un reaģentu piegādi | planned date of the contract notice (BT-127): 2025-02-14 | notice type pin-only (54577-2025). [source](https://ted.europa.eu/en/notice/-/detail/54577-2025)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV and the same title start within 90 days either side of that date. Window closes 2025-05-15.  
  **Happened** 2025-02-17, 21 days later: Latvijas Valsts koksnes ķīmijas institūts, Par bioreaktora prototipa komponenšu, laboratorijas materiālu un reaģentu piegādi. [ted:105673-2025](https://ted.europa.eu/en/notice/-/detail/105673-2025)
- **Saw** 2025-04-30: Ministerstvo obrany, Czechia – Apparatus for measuring radiation – Sada radiačních detektorů | planned date of the contract notice (BT-127): 2025-05-19 | notice type pin-rtl (278577-2025). [source](https://ted.europa.eu/en/notice/-/detail/278577-2025)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV and the same title start within 90 days either side of that date. Window closes 2025-08-17.  
  **Happened** 2025-07-11, 72 days later: Ministerstvo obrany, Sada radiačních detektorů. [ted:453648-2025](https://ted.europa.eu/en/notice/-/detail/453648-2025)
- **Saw** 2025-11-11: Latvijas Universitāte, Latvia – Research, testing and scientific technical simulator – LED bāzētas saules simulācijas sistēmas un programmējama elektrometra piegāde | planned date of the contract notice (BT-127): 2025-12-15 | notice type pin-rtl (747122-2025). [source](https://ted.europa.eu/en/notice/-/detail/747122-2025)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV and the same title start within 90 days either side of that date. Window closes 2026-03-15.  
  **Happened** 2025-12-22, 41 days later: Latvijas Universitāte, LED bāzētas saules simulācijas sistēmas un programmējama elektrometra piegāde. [ted:851699-2025](https://ted.europa.eu/en/notice/-/detail/851699-2025)
- **Saw** 2026-02-18: Luonnonvarakeskus, Finland – Laboratory, optical and precision equipments (excl. glasses) – MARKET SURVEY: laboratory-scale biogas reactors for the Natural Resources Institute Finland. | planned date of the contract notice (BT-127): 2026-03-31 | notice type pin-only (114175-2026). [source](https://ted.europa.eu/en/notice/-/detail/114175-2026)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV and the same title start within 90 days either side of that date. Window closes 2026-06-29.  
  **Happened** 2026-06-05, 107 days later: Luonnonvarakeskus, Laboratory-scale biogas reactors for the Natural Resources Institute Finland. [ted:387725-2026](https://ted.europa.eu/en/notice/-/detail/387725-2026) (in Viran's dataset)
- **Saw** 2026-06-17: Agenția de Mediu, Moldova – Laboratory, optical and precision equipments (excl. glasses) – Laborator mobil pentru calitatea apei | planned date of the contract notice (BT-127): 2026-06-22 | notice type pin-only (414305-2026). [source](https://ted.europa.eu/en/notice/-/detail/414305-2026)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV and the same title start within 90 days either side of that date. Window closes 2026-09-20.  
  **Happened** 2026-06-24, 7 days later: Agenția de Mediu, Laborator mobil pentru calitatea apei. [ted:431523-2026](https://ted.europa.eu/en/notice/-/detail/431523-2026)

Signals with no tender (false alarms): 2023-10-04 Ministerie van Infrastructuur en Waterstaat (599618-2023); 2024-09-27 Tullverket (583109-2024); 2025-07-09 Stichting Hogeschool Utrecht (445694-2025).
Tenders with no signal (misses): [ted:824549-2026](https://ted.europa.eu/en/notice/-/detail/824549-2026) 2026-11-27; [ted:824632-2026](https://ted.europa.eu/en/notice/-/detail/824632-2026) 2026-11-27; [ted:824701-2026](https://ted.europa.eu/en/notice/-/detail/824701-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
