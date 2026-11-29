# PARTIAL: UK: research-council equipment grants (Gateway to Research)

**Idea.** A UK research council funds a named instrument at a university; the university then tenders the instrument.
**Rule.** If a research council funds an equipment grant, expect a Contracts Finder notice from the same university naming the instrument within 365 days of the grant start.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** UKRI Gateway to Research, grants whose title names equipment

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.31 (95% interval 0.95 to 1.81) over a baseline of 28%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 1.61 (95% interval 1.13 to 2.29) over a baseline of 23%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2023-04-03: before 42% (49 of 116), after 21% (9 of 42))

| | |
|---|---|
| Signals | 176 in the file, 158 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 37%: 58 of 158 (95% interval 30% to 44%) |
| Baseline 1: same organisations, random days away from the signal's own window | 28% (organisation level; after the signal: 37%; n=158) |
| Baseline 2: matched organisations without the signal | 23% (128 control organisations) |
| Same organisations, same length of time just before the signal | 43% |
| Lift over random days | 1.31 (95% interval 0.95 to 1.81) |
| Lift over matched organisations | 1.61 (95% interval 1.13 to 2.29) |
| Lead time (signal to tender) | median 74.5 days; middle half 21.2 to 182.5; 66% at least 30 days ahead (n=58) |
| Real tenders in scope | 6920; caught 595 (8.6%); missed 6325 |
| Of those in Viran's dataset | 2 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 162 | 27% (44) | 4.2% (290 of 6920) | 1.22 |
| balanced | 365 | 158 | 37% (58) | 8.6% (595 of 6920) | 1.31 |
| wide | 730 | 141 | 45% (63) | 14% (964 of 6920) | 1.19 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 158 scoreable signals (need 30)
- PASS **hit rate**: 37%, 95% interval 30% to 44% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.31 (95% interval 0.95 to 1.81) over a baseline of 28%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.61 (95% interval 1.13 to 2.29) over a baseline of 23%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 176 of 176 dates are estimates; scored 90 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 74.5 days (need 30)
- FAIL **holds after the cut date**: cut 2023-04-03: before 42% (49 of 116), after 21% (9 of 42)

## Leakage
- Signals with any linked tender: 70. Tender on or before the signal (and none after): 3. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 5 (8.6%). Signals dated by an archive copy or an estimate: 176. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-04-03: before 42% (49 of 116), after 21% (9 of 42). Does not hold.

## Organisations
- 59 organisations in the signals, 55 found as buyers in the corpus (54 exact name, 0 by name inside name, 1 by key words, 0 by national id); 4 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-02-04: University of Warwick, The UK High-Field Solid-State NMR National Research Facility: EPSRC Capital Award for Core Equipment 2020/21 | EPSRC (EP/V03622X/1). [source](https://gtr.ukri.org/projects?ref=EP/V03622X/1)  
  **Predicted** If a research council funds an equipment grant, expect a Contracts Finder notice from the same university naming the instrument within 365 days of the grant start. Window closes 2022-02-04.  
  **Happened** 2021-02-12, 8 days later: The University of Warwick, TCSPC Equipment. [cf:7afea080-a002-47ea-b28f-3473b0c6e44c](https://www.contractsfinder.service.gov.uk/Notice/7afea080-a002-47ea-b28f-3473b0c6e44c)
- **Saw** 2023-01-29: University of Sheffield, An Airyscan 2 confocal laser scanning microscope for the Wolfson Light Microscopy Facility | MRC (MC_PC_MR/X012077/1). [source](https://gtr.ukri.org/projects?ref=MC_PC_MR/X012077/1)  
  **Predicted** If a research council funds an equipment grant, expect a Contracts Finder notice from the same university naming the instrument within 365 days of the grant start. Window closes 2024-01-29.  
  **Happened** 2023-04-13, 74 days later: UNIVERSITY OF SHEFFIELD, 3693/JN - Multi-Photon Microscope System. [cf:f462baad-c0c1-4f48-aace-d2eced098932](https://www.contractsfinder.service.gov.uk/Notice/f462baad-c0c1-4f48-aace-d2eced098932)
- **Saw** 2023-04-01: University of Warwick, A National Electron Diffraction Facility for Nanomaterial Structural Studies | EPSRC (EP/X014606/1). [source](https://gtr.ukri.org/projects?ref=EP/X014606/1)  
  **Predicted** If a research council funds an equipment grant, expect a Contracts Finder notice from the same university naming the instrument within 365 days of the grant start. Window closes 2024-03-31.  
  **Happened** 2023-09-26, 178 days later: The University of Warwick, Sensors & Telescopes for the Digital Telescope Prototype. [cf:a25021e3-9c85-4494-bc3b-3e6cdc5f99a8](https://www.contractsfinder.service.gov.uk/Notice/a25021e3-9c85-4494-bc3b-3e6cdc5f99a8)
- **Saw** 2023-04-03: University of Sheffield, Underpinning Equipment Enhancing Semiconductor Characterisation Capabilities in the EPSRC National Epitaxy Facility | EPSRC (EP/X034674/1). [source](https://gtr.ukri.org/projects?ref=EP/X034674/1)  
  **Predicted** If a research council funds an equipment grant, expect a Contracts Finder notice from the same university naming the instrument within 365 days of the grant start. Window closes 2024-04-02.  
  **Happened** 2023-04-24, 21 days later: UNIVERSITY OF SHEFFIELD, 3743/JN - Sustainable Aviation Fuels - Innovation Centre: Supplementary Aviation Characterisation Laboratory Equipment (2 Lots). [cf:d14dbce6-221d-4b9c-8cfa-22a5bf3fb20c](https://www.contractsfinder.service.gov.uk/Notice/d14dbce6-221d-4b9c-8cfa-22a5bf3fb20c)
- **Saw** 2025-06-29: University College London, National Dark Fibre Facility | EPSRC (UKRI508). [source](https://gtr.ukri.org/projects?ref=UKRI508)  
  **Predicted** If a research council funds an equipment grant, expect a Contracts Finder notice from the same university naming the instrument within 365 days of the grant start. Window closes 2026-06-29.  
  **Happened** 2026-04-02, 277 days later: University College London Hospitals NHS Foundation Trust, UCLH-7264 - Non-Emergency Patient Transport Services. [cf:396ed90d-7a66-40e8-9ad7-b0009a40cabc](https://www.contractsfinder.service.gov.uk/Notice/396ed90d-7a66-40e8-9ad7-b0009a40cabc)

Signals with no tender (false alarms): 2017-04-01 University College London (ST/P005772/1); 2021-02-03 University of East Anglia (BB/T017708/1); 2023-04-03 University of Edinburgh (EP/X035174/1).
Tenders with no signal (misses): [cf:684f64ce-652f-428f-9b70-2390d7641481](https://www.contractsfinder.service.gov.uk/Notice/684f64ce-652f-428f-9b70-2390d7641481) 2026-11-16; [cf:382dcd02-e90d-46d3-a0d4-d58205dc7ca2](https://www.contractsfinder.service.gov.uk/Notice/382dcd02-e90d-46d3-a0d4-d58205dc7ca2) 2026-10-23; [cf:56f3a7e8-fba0-46cd-b133-f3f200942fd2](https://www.contractsfinder.service.gov.uk/Notice/56f3a7e8-fba0-46cd-b133-f3f200942fd2) 2026-10-15.

## Earlier claim
- {"where": "signals/proof/uk-research-equipment.md; signals_summary.csv row uk-research-equipment", "n_signals": 176, "hit_rate": null, "median_lead_days": 76, "baseline": null, "verdict": "PARTIAL", "text": "16 hand-confirmed grant to tender pairs, tender a median of about 76 days after the grant start date, often within days; the grant is visible in the register only after it starts, so it is a weak early signal"}

Corpus: 4,720,359 notices (2,120,847 calls), 2011-09-15 to 2026-11-27; plus lab/corpus_extra/uk-contracts-finder-full.jsonl (667157 tenders). Thresholds: lab/bench.py, top of file.
