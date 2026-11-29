# PARTIAL: UK: research-council equipment grants (Gateway to Research) (Contracts Finder or Find a Tender)

**Idea.** A UK research council funds a named instrument at a university; the university then tenders the instrument.
**Rule.** If a research council funds an equipment grant, expect a Contracts Finder or Find a Tender notice from the same university naming the instrument within 365 days of the grant start.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** UKRI Gateway to Research, grants whose title names equipment

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.40 (95% interval 1.05 to 1.88) over a baseline of 30%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 176 in the file, 164 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 43%: 70 of 164 (95% interval 35% to 50%) |
| Baseline 1: same organisations, random days away from the signal's own window | 30% (organisation level; after the signal: 43%; n=164) |
| Baseline 2: matched organisations without the signal | 25% (123 control organisations) |
| Same organisations, same length of time just before the signal | 45% |
| Lift over random days | 1.40 (95% interval 1.05 to 1.88) |
| Lift over matched organisations | 1.70 (95% interval 1.24 to 2.33) |
| Lead time (signal to tender) | median 74.5 days; middle half 21.2 to 166.8; 67% at least 30 days ahead (n=70) |
| Real tenders in scope | 9548; caught 711 (7.4%); missed 8837 |
| Of those in Viran's dataset | 2 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 168 | 33% (56) | 3.6% (340 of 9548) | 1.41 |
| balanced | 365 | 164 | 43% (70) | 7.4% (711 of 9548) | 1.40 |
| wide | 730 | 147 | 49% (72) | 12% (1169 of 9548) | 1.31 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 164 scoreable signals (need 30)
- PASS **hit rate**: 43%, 95% interval 35% to 50% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.40 (95% interval 1.05 to 1.88) over a baseline of 30%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 1.70 (95% interval 1.24 to 2.33) over a baseline of 25%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 176 of 176 dates are estimates; scored 90 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 74.5 days (need 30)
- PASS **holds after the cut date**: cut 2023-04-03: before 45% (54 of 121), after 37% (16 of 43)

## Leakage
- Signals with any linked tender: 85. Tender on or before the signal (and none after): 1. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 5 (7.1%). Signals dated by an archive copy or an estimate: 176. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-04-03: before 45% (54 of 121), after 37% (16 of 43). Holds.

## Organisations
- 59 organisations in the signals, 57 found as buyers in the corpus (55 exact name, 1 by name inside name, 1 by key words, 0 by national id); 2 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2020-02-29: University of Sheffield, An X-ray Micro-Computed Tomography Facility with in-situ/in operando testing. | EPSRC (EP/T006390/1). [source](https://gtr.ukri.org/projects?ref=EP/T006390/1)  
  **Predicted** If a research council funds an equipment grant, expect a Contracts Finder or Find a Tender notice from the same university naming the instrument within 365 days of the grant start. Window closes 2021-02-28.  
  **Happened** 2020-08-07, 160 days later: University Of Sheffield, 2631/492/MY/NW/20 High Performance Computer (HPC). [cf:b0488c5e-ac9a-4766-99c3-20e19fecdf0a](https://www.contractsfinder.service.gov.uk/Notice/b0488c5e-ac9a-4766-99c3-20e19fecdf0a)
- **Saw** 2020-03-04: University of Liverpool, EPSRC Capital Award for Core Equipment: Transformative Upgrade of NMR Facilities | EPSRC (EP/T023147/1). [source](https://gtr.ukri.org/projects?ref=EP/T023147/1)  
  **Predicted** If a research council funds an equipment grant, expect a Contracts Finder or Find a Tender notice from the same university naming the instrument within 365 days of the grant start. Window closes 2021-03-04.  
  **Happened** 2020-11-13, 254 days later: University of Liverpool, GB-Liverpool: Mixed Immersive Reality Lab Equipment. [cf:4a6f3cb5-d584-407b-bfde-0ebb6ad36773](https://www.contractsfinder.service.gov.uk/Notice/4a6f3cb5-d584-407b-bfde-0ebb6ad36773)
- **Saw** 2021-02-04: University of Warwick, The UK High-Field Solid-State NMR National Research Facility: EPSRC Capital Award for Core Equipment 2020/21 | EPSRC (EP/V03622X/1). [source](https://gtr.ukri.org/projects?ref=EP/V03622X/1)  
  **Predicted** If a research council funds an equipment grant, expect a Contracts Finder or Find a Tender notice from the same university naming the instrument within 365 days of the grant start. Window closes 2022-02-04.  
  **Happened** 2021-02-12, 8 days later: The University of Warwick, TCSPC Equipment. [cf:7afea080-a002-47ea-b28f-3473b0c6e44c](https://www.contractsfinder.service.gov.uk/Notice/7afea080-a002-47ea-b28f-3473b0c6e44c)
- **Saw** 2023-01-29: University of Sheffield, An Airyscan 2 confocal laser scanning microscope for the Wolfson Light Microscopy Facility | MRC (MC_PC_MR/X012077/1). [source](https://gtr.ukri.org/projects?ref=MC_PC_MR/X012077/1)  
  **Predicted** If a research council funds an equipment grant, expect a Contracts Finder or Find a Tender notice from the same university naming the instrument within 365 days of the grant start. Window closes 2024-01-29.  
  **Happened** 2023-04-13, 74 days later: UNIVERSITY OF SHEFFIELD, 3693/JN - Multi-Photon Microscope System. [fts:010678-2023](https://www.find-tender.service.gov.uk/Notice/010678-2023)
- **Saw** 2023-04-03: University of Sheffield, Underpinning Equipment Enhancing Semiconductor Characterisation Capabilities in the EPSRC National Epitaxy Facility | EPSRC (EP/X034674/1). [source](https://gtr.ukri.org/projects?ref=EP/X034674/1)  
  **Predicted** If a research council funds an equipment grant, expect a Contracts Finder or Find a Tender notice from the same university naming the instrument within 365 days of the grant start. Window closes 2024-04-02.  
  **Happened** 2023-04-24, 21 days later: UNIVERSITY OF SHEFFIELD, 3743/JN - Sustainable Aviation Fuels - Innovation Centre: Supplementary Aviation Characterisation Laboratory Equipment (2 Lots). [fts:011720-2023](https://www.find-tender.service.gov.uk/Notice/011720-2023)

Signals with no tender (false alarms): 2017-04-01 University College London (ST/P005772/1); 2020-12-29 King'S College London (MR/T04067X/1); 2023-04-03 University of Surrey (EP/X034577/1).
Tenders with no signal (misses): [fts:112757-2026](https://www.find-tender.service.gov.uk/Notice/112757-2026) 2026-11-27; [fts:112039-2026](https://www.find-tender.service.gov.uk/Notice/112039-2026) 2026-11-26; [fts:112076-2026](https://www.find-tender.service.gov.uk/Notice/112076-2026) 2026-11-26.

## Earlier claim
- {"where": "signals/proof/uk-research-equipment.md; signals_summary.csv row uk-research-equipment", "n_signals": 176, "hit_rate": null, "median_lead_days": 76, "baseline": null, "verdict": "PARTIAL", "text": "16 hand-confirmed grant to tender pairs, tender a median of about 76 days after the grant start date, often within days; the grant is visible in the register only after it starts, so it is a weak early signal"}

Corpus: 4,720,359 notices (2,120,847 calls), 2011-09-15 to 2026-11-28; plus lab/corpus_extra/uk-cf-fts-full.jsonl (976797 tenders). Thresholds: lab/bench.py, top of file.
