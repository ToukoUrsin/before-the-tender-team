# PARTIAL: UK: research-council equipment grants (Gateway to Research) (laboratory equipment notices only)

**Idea.** A UK research council funds a named instrument at a university; the university then tenders the instrument.
**Rule.** If a research council funds an equipment grant, expect a Contracts Finder notice from the same university with a laboratory, optical and precision equipment code (CPV 38) naming the instrument within 365 days of the grant start.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** UKRI Gateway to Research, grants whose title names equipment

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.43 (95% interval 0.97 to 2.12) over a baseline of 20%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2023-04-03: before 34% (39 of 116), after 17% (7 of 42))

| | |
|---|---|
| Signals | 176 in the file, 158 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 29%: 46 of 158 (95% interval 23% to 37%) |
| Baseline 1: same organisations, random days away from the signal's own window | 20% (organisation level; after the signal: 29%; n=158) |
| Baseline 2: matched organisations without the signal | 13% (62 control organisations) |
| Same organisations, same length of time just before the signal | 34% |
| Lift over random days | 1.43 (95% interval 0.97 to 2.12) |
| Lift over matched organisations | 2.14 (95% interval 1.35 to 3.39) |
| Lead time (signal to tender) | median 75.0 days; middle half 22.5 to 176.8; 67% at least 30 days ahead (n=46) |
| Real tenders in scope | 1632; caught 230 (14%); missed 1402 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 162 | 22% (35) | 6.0% (98 of 1632) | 1.41 |
| balanced | 365 | 158 | 29% (46) | 14% (230 of 1632) | 1.43 |
| wide | 730 | 141 | 35% (50) | 22% (353 of 1632) | 1.24 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 158 scoreable signals (need 30)
- PASS **hit rate**: 29%, 95% interval 23% to 37% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.43 (95% interval 0.97 to 2.12) over a baseline of 20%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 2.14 (95% interval 1.35 to 3.39) over a baseline of 13%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 176 of 176 dates are estimates; scored 90 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 75.0 days (need 30)
- FAIL **holds after the cut date**: cut 2023-04-03: before 34% (39 of 116), after 17% (7 of 42)

## Leakage
- Signals with any linked tender: 53. Tender on or before the signal (and none after): 2. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 3 (6.5%). Signals dated by an archive copy or an estimate: 176. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-04-03: before 34% (39 of 116), after 17% (7 of 42). Does not hold.

## Organisations
- 59 organisations in the signals, 55 found as buyers in the corpus (54 exact name, 0 by name inside name, 1 by key words, 0 by national id); 4 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2019-01-30: University of Leeds, University of Leeds AFM Facility | EPSRC (EP/R043337/1). [source](https://gtr.ukri.org/projects?ref=EP/R043337/1)  
  **Predicted** If a research council funds an equipment grant, expect a Contracts Finder notice from the same university with a laboratory, optical and precision equipment code (CPV 38) naming the instrument within 365 days of the grant start. Window closes 2020-01-30.  
  **Happened** 2019-04-15, 75 days later: University of Leeds, Vibration Isolation Equipment. [cf:6327c27a-f282-47a8-a811-cebdb6a72d79](https://www.contractsfinder.service.gov.uk/Notice/6327c27a-f282-47a8-a811-cebdb6a72d79)
- **Saw** 2021-02-04: University of East Anglia, Addressing Interdisciplinary challenges through Raman Microscopy - a new facility for UEA | EPSRC (EP/V034014/1). [source](https://gtr.ukri.org/projects?ref=EP/V034014/1)  
  **Predicted** If a research council funds an equipment grant, expect a Contracts Finder notice from the same university with a laboratory, optical and precision equipment code (CPV 38) naming the instrument within 365 days of the grant start. Window closes 2022-02-04.  
  **Happened** 2021-07-27, 173 days later: University of East Anglia, PURCON 923 Confocal Raman Microscope. [cf:7a5bee69-8f96-4990-a223-2c5789486a0a](https://www.contractsfinder.service.gov.uk/Notice/7a5bee69-8f96-4990-a223-2c5789486a0a)
- **Saw** 2021-03-01: University of Manchester, A regionally strategic NMR spectrometer with globally unique high pressure and reaction monitoring capability | EPSRC (EP/V007580/1). [source](https://gtr.ukri.org/projects?ref=EP/V007580/1)  
  **Predicted** If a research council funds an equipment grant, expect a Contracts Finder notice from the same university with a laboratory, optical and precision equipment code (CPV 38) naming the instrument within 365 days of the grant start. Window closes 2022-03-01.  
  **Happened** 2021-12-10, 284 days later: The University Of Manchester, Fluorescence Lifetime and Steady State Spectrometer (Fluorimeter). [cf:4f676add-ac61-4517-b27e-dcd53f113d72](https://www.contractsfinder.service.gov.uk/Notice/4f676add-ac61-4517-b27e-dcd53f113d72)
- **Saw** 2024-06-09: University of Southampton, Instrument Development: A lab-scale soft X-ray microscope for biological systems | EPSRC (EP/Z53108X/1). [source](https://gtr.ukri.org/projects?ref=EP/Z53108X/1)  
  **Predicted** If a research council funds an equipment grant, expect a Contracts Finder notice from the same university with a laboratory, optical and precision equipment code (CPV 38) naming the instrument within 365 days of the grant start. Window closes 2025-06-09.  
  **Happened** 2024-06-18, 9 days later: UNIVERSITY OF SOUTHAMPTON, Infrared Femtosecond Laser System. [cf:00a08b27-6265-437b-ab3a-46dfb8e78d24](https://www.contractsfinder.service.gov.uk/Notice/00a08b27-6265-437b-ab3a-46dfb8e78d24)
- **Saw** 2024-10-29: Nottingham Trent University, East Midlands Light Sheet Fluorescence Microscopy Facility for the Evaluation of Complex Biological Applications | BBSRC (BB/Z515760/1). [source](https://gtr.ukri.org/projects?ref=BB/Z515760/1)  
  **Predicted** If a research council funds an equipment grant, expect a Contracts Finder notice from the same university with a laboratory, optical and precision equipment code (CPV 38) naming the instrument within 365 days of the grant start. Window closes 2025-10-29.  
  **Happened** 2024-11-20, 22 days later: Nottingham Trent University (NTU), High Speed Camera. [cf:ba2a886d-c8cf-419a-8508-ce807b4c343a](https://www.contractsfinder.service.gov.uk/Notice/ba2a886d-c8cf-419a-8508-ce807b4c343a)

Signals with no tender (false alarms): 2017-04-01 University College London (ST/P005772/1); 2021-01-30 University of Nottingham (MR/T025638/1); 2023-04-03 University of Manchester (EP/X034623/1).
Tenders with no signal (misses): [cf:21933349-7465-49c1-a0c0-59f1caeb33ed](https://www.contractsfinder.service.gov.uk/Notice/21933349-7465-49c1-a0c0-59f1caeb33ed) 2026-07-01; [cf:5b465ae6-1c39-4a0a-84c0-dc7fdf01db16](https://www.contractsfinder.service.gov.uk/Notice/5b465ae6-1c39-4a0a-84c0-dc7fdf01db16) 2026-07-01; [cf:b65612b7-cb9d-4178-8c5c-4e8564f13f8d](https://www.contractsfinder.service.gov.uk/Notice/b65612b7-cb9d-4178-8c5c-4e8564f13f8d) 2026-04-21.

Corpus: 4,720,359 notices (2,120,847 calls), 2011-09-15 to 2026-11-27; plus lab/corpus_extra/uk-contracts-finder-full.jsonl (667157 tenders). Thresholds: lab/bench.py, top of file.
