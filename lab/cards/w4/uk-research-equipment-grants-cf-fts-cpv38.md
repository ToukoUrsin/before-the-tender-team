# PARTIAL: UK: research-council equipment grants (Gateway to Research) (Contracts Finder or Find a Tender) (laboratory equipment notices only)

**Idea.** A UK research council funds a named instrument at a university; the university then tenders the instrument.
**Rule.** If a research council funds an equipment grant, expect a Contracts Finder or Find a Tender notice from the same university with a laboratory, optical and precision equipment code (CPV 38) naming the instrument within 365 days of the grant start.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** UKRI Gateway to Research, grants whose title names equipment

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.49 (95% interval 1.03 to 2.15) over a baseline of 21%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 176 in the file, 164 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 32%: 52 of 164 (95% interval 25% to 39%) |
| Baseline 1: same organisations, random days away from the signal's own window | 21% (organisation level; after the signal: 32%; n=164) |
| Baseline 2: matched organisations without the signal | 14% (75 control organisations) |
| Same organisations, same length of time just before the signal | 35% |
| Lift over random days | 1.49 (95% interval 1.03 to 2.15) |
| Lift over matched organisations | 2.18 (95% interval 1.42 to 3.35) |
| Lead time (signal to tender) | median 75.5 days; middle half 23.5 to 174.2; 69% at least 30 days ahead (n=52) |
| Real tenders in scope | 2093; caught 258 (12%); missed 1835 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 168 | 24% (40) | 5.3% (112 of 2093) | 1.50 |
| balanced | 365 | 164 | 32% (52) | 12% (258 of 2093) | 1.49 |
| wide | 730 | 147 | 37% (55) | 19% (404 of 2093) | 1.34 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 164 scoreable signals (need 30)
- PASS **hit rate**: 32%, 95% interval 25% to 39% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.49 (95% interval 1.03 to 2.15) over a baseline of 21%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 2.18 (95% interval 1.42 to 3.35) over a baseline of 14%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 176 of 176 dates are estimates; scored 90 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 75.5 days (need 30)
- PASS **holds after the cut date**: cut 2023-04-03: before 36% (43 of 121), after 21% (9 of 43)

## Leakage
- Signals with any linked tender: 61. Tender on or before the signal (and none after): 1. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 3 (5.8%). Signals dated by an archive copy or an estimate: 176. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-04-03: before 36% (43 of 121), after 21% (9 of 43). Holds.

## Organisations
- 59 organisations in the signals, 57 found as buyers in the corpus (55 exact name, 1 by name inside name, 1 by key words, 0 by national id); 2 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-02-04: University of East Anglia, Addressing Interdisciplinary challenges through Raman Microscopy - a new facility for UEA | EPSRC (EP/V034014/1). [source](https://gtr.ukri.org/projects?ref=EP/V034014/1)  
  **Predicted** If a research council funds an equipment grant, expect a Contracts Finder or Find a Tender notice from the same university with a laboratory, optical and precision equipment code (CPV 38) naming the instrument within 365 days of the grant start. Window closes 2022-02-04.  
  **Happened** 2021-07-27, 173 days later: University of East Anglia, PURCON 923 Confocal Raman Microscope. [fts:017870-2021](https://www.find-tender.service.gov.uk/Notice/017870-2021)
- **Saw** 2021-02-12: University of Sheffield, Underpinning Equipment Enhancing Semiconductor Characterisation Capabilities in the EPSRC National Epitaxy Facility | EPSRC (EP/V036203/1). [source](https://gtr.ukri.org/projects?ref=EP/V036203/1)  
  **Predicted** If a research council funds an equipment grant, expect a Contracts Finder or Find a Tender notice from the same university with a laboratory, optical and precision equipment code (CPV 38) naming the instrument within 365 days of the grant start. Window closes 2022-02-12.  
  **Happened** 2021-04-28, 75 days later: UNIVERSITY OF SHEFFIELD, 2868/JN - Solid State 532nm Pump Laser and TiSa Tuneable Laser System. [cf:ec3f0984-fac0-432c-96d5-823c3ff28791](https://www.contractsfinder.service.gov.uk/Notice/ec3f0984-fac0-432c-96d5-823c3ff28791)
- **Saw** 2021-03-01: University of Manchester, A regionally strategic NMR spectrometer with globally unique high pressure and reaction monitoring capability | EPSRC (EP/V007580/1). [source](https://gtr.ukri.org/projects?ref=EP/V007580/1)  
  **Predicted** If a research council funds an equipment grant, expect a Contracts Finder or Find a Tender notice from the same university with a laboratory, optical and precision equipment code (CPV 38) naming the instrument within 365 days of the grant start. Window closes 2022-03-01.  
  **Happened** 2021-12-10, 284 days later: The University Of Manchester, Fluorescence Lifetime and Steady State Spectrometer (Fluorimeter). [cf:4f676add-ac61-4517-b27e-dcd53f113d72](https://www.contractsfinder.service.gov.uk/Notice/4f676add-ac61-4517-b27e-dcd53f113d72)
- **Saw** 2024-06-09: University of Southampton, Instrument Development: A lab-scale soft X-ray microscope for biological systems | EPSRC (EP/Z53108X/1). [source](https://gtr.ukri.org/projects?ref=EP/Z53108X/1)  
  **Predicted** If a research council funds an equipment grant, expect a Contracts Finder or Find a Tender notice from the same university with a laboratory, optical and precision equipment code (CPV 38) naming the instrument within 365 days of the grant start. Window closes 2025-06-09.  
  **Happened** 2024-06-18, 9 days later: UNIVERSITY OF SOUTHAMPTON, Infrared Femtosecond Laser System. [cf:00a08b27-6265-437b-ab3a-46dfb8e78d24](https://www.contractsfinder.service.gov.uk/Notice/00a08b27-6265-437b-ab3a-46dfb8e78d24)
- **Saw** 2024-10-29: Nottingham Trent University, East Midlands Light Sheet Fluorescence Microscopy Facility for the Evaluation of Complex Biological Applications | BBSRC (BB/Z515760/1). [source](https://gtr.ukri.org/projects?ref=BB/Z515760/1)  
  **Predicted** If a research council funds an equipment grant, expect a Contracts Finder or Find a Tender notice from the same university with a laboratory, optical and precision equipment code (CPV 38) naming the instrument within 365 days of the grant start. Window closes 2025-10-29.  
  **Happened** 2024-11-20, 22 days later: Nottingham Trent University (NTU), High Speed Camera. [cf:ba2a886d-c8cf-419a-8508-ce807b4c343a](https://www.contractsfinder.service.gov.uk/Notice/ba2a886d-c8cf-419a-8508-ce807b4c343a)

Signals with no tender (false alarms): 2017-04-01 University College London (ST/P005772/1); 2020-12-29 King'S College London (MR/T04067X/1); 2023-04-03 University of Liverpool (EP/X035220/1).
Tenders with no signal (misses): [fts:109937-2026](https://www.find-tender.service.gov.uk/Notice/109937-2026) 2026-11-19; [fts:107482-2026](https://www.find-tender.service.gov.uk/Notice/107482-2026) 2026-11-12; [fts:107222-2026](https://www.find-tender.service.gov.uk/Notice/107222-2026) 2026-11-11.

Corpus: 4,720,359 notices (2,120,847 calls), 2011-09-15 to 2026-11-28; plus lab/corpus_extra/uk-cf-fts-full.jsonl (976797 tenders). Thresholds: lab/bench.py, top of file.
