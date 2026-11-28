# PARTIAL: UK: research-council equipment grants (Gateway to Research)

**Idea.** A UK research council funds a named instrument at a university; the university then tenders the instrument.
**Rule.** If a research council funds an equipment grant, expect a Contracts Finder notice from the same university naming the instrument within 365 days of the grant start.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** UKRI Gateway to Research, grants whose title names equipment

**Verdict: PARTIAL.** fails: complete tender list (only matched tenders exist for this source: no baseline); fails: beats the same organisations on random days (no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)); fails: beats matched organisations without the signal (no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window))

| | |
|---|---|
| Signals | 176 in the file, 123 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 26%: 32 of 123 (95% interval 19% to 34%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | n/a (0 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | n/a |
| Lead time (signal to tender) | median 106.5 days; middle half 48.2 to 213.8; 78% at least 30 days ahead (n=32) |
| Real tenders in scope | 259; caught 93 (36%); missed 166 |
| Of those in Viran's dataset | 2 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 127 | 17% (21) | 17% (45 of 259) | n/a |
| balanced | 365 | 123 | 26% (32) | 36% (93 of 259) | n/a |
| wide | 730 | 108 | 35% (38) | 56% (145 of 259) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- FAIL **complete tender list**: only matched tenders exist for this source: no baseline
- PASS **enough signals**: 123 scoreable signals (need 30)
- PASS **hit rate**: 26%, 95% interval 19% to 34% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- FAIL **beats matched organisations without the signal**: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **signal dates are public dates**: 176 of 176 dates are estimates; scored 90 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 106.5 days (need 30)
- PASS **holds after the cut date**: cut 2023-04-03: before 29% (26 of 89), after 18% (6 of 34)

## Leakage
- Signals with any linked tender: 47. Tender on or before the signal (and none after): 3. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 2 (6.2%). Signals dated by an archive copy or an estimate: 176. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-04-03: before 29% (26 of 89), after 18% (6 of 34). Holds.

## Organisations
- 59 organisations in the signals, 40 found as buyers in the corpus (35 exact name, 3 by name inside name, 2 by key words, 0 by national id); 19 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2019-02-13: University of East Anglia, Application by the School of Chemistry and the School of Pharmacy, University of East Anglia, for enhanced single-crystal X-ray diffraction facilities | EPSRC (EP/S005854/1). [source](https://gtr.ukri.org/projects?ref=EP/S005854/1)  
  **Predicted** If a research council funds an equipment grant, expect a Contracts Finder notice from the same university naming the instrument within 365 days of the grant start. Window closes 2020-02-13.  
  **Happened** 2019-05-29, 105 days later: UNIVERSITY OF EAST ANGLIA, PURCON851 Powder X-ray diffractometer system. [CF-77846463-8fc7-4b91-8d45-a891c8846a79](https://www.contractsfinder.service.gov.uk/notice/77846463-8fc7-4b91-8d45-a891c8846a79)
- **Saw** 2021-01-30: University of Manchester, National Research Facility for Lab X-ray CT | EPSRC (EP/T02593X/1). [source](https://gtr.ukri.org/projects?ref=EP/T02593X/1)  
  **Predicted** If a research council funds an equipment grant, expect a Contracts Finder notice from the same university naming the instrument within 365 days of the grant start. Window closes 2022-01-30.  
  **Happened** 2021-08-31, 213 days later: The University of Manchester, Vibrating Sample Magnetometer (VSM). [ted:440958-2021](https://ted.europa.eu/en/notice/-/detail/440958-2021)
- **Saw** 2021-02-12: University of Sheffield, Underpinning Equipment Enhancing Semiconductor Characterisation Capabilities in the EPSRC National Epitaxy Facility | EPSRC (EP/V036203/1). [source](https://gtr.ukri.org/projects?ref=EP/V036203/1)  
  **Predicted** If a research council funds an equipment grant, expect a Contracts Finder notice from the same university naming the instrument within 365 days of the grant start. Window closes 2022-02-12.  
  **Happened** 2021-03-24, 40 days later: University of Sheffield, 2730/JN - Mask Aligner. [CF-5cbb78e5-3bcd-475f-9c3f-c529fb53d749](https://www.contractsfinder.service.gov.uk/notice/5cbb78e5-3bcd-475f-9c3f-c529fb53d749)
- **Saw** 2022-03-01: Newcastle University, North East Ultrafast Transient Absorption Spectroscopy Facility | EPSRC (EP/W006340/1). [source](https://gtr.ukri.org/projects?ref=EP/W006340/1)  
  **Predicted** If a research council funds an equipment grant, expect a Contracts Finder notice from the same university naming the instrument within 365 days of the grant start. Window closes 2023-03-01.  
  **Happened** 2022-10-18, 231 days later: NEWCASTLE UNIVERSITY, (NU/1722) Supply of a comprehensive Ultrafast Transient Absorption Spectroscopy and Microscopy Facility. [CF-e56b653f-28e9-4537-837f-3162a119c8e4](https://www.contractsfinder.service.gov.uk/notice/e56b653f-28e9-4537-837f-3162a119c8e4)
- **Saw** 2023-01-29: University of Sheffield, An Airyscan 2 confocal laser scanning microscope for the Wolfson Light Microscopy Facility | MRC (MC_PC_MR/X012077/1). [source](https://gtr.ukri.org/projects?ref=MC_PC_MR/X012077/1)  
  **Predicted** If a research council funds an equipment grant, expect a Contracts Finder notice from the same university naming the instrument within 365 days of the grant start. Window closes 2024-01-29.  
  **Happened** 2023-02-08, 10 days later: University of Sheffield, 3580/JN - Atomic Force Microscope (AFM). [CF-2d365670-f2bb-48a7-bec2-25e854f019c8](https://www.contractsfinder.service.gov.uk/notice/2d365670-f2bb-48a7-bec2-25e854f019c8)

Signals with no tender (false alarms): 2018-07-29 University of Warwick (EP/R029946/1); 2021-04-01 University of Warwick (EP/V007688/1); 2023-04-03 University of Manchester (EP/X034623/1).
Tenders with no signal (misses): [v:public_contracts_scotland:GB:AUG562545](None) 2026-08-18; [CF-7676b4f8-b6e5-4c26-b56a-99f72981d0cd](https://www.contractsfinder.service.gov.uk/notice/7676b4f8-b6e5-4c26-b56a-99f72981d0cd) 2026-07-17; [ted:486360-2026](https://ted.europa.eu/en/notice/-/detail/486360-2026) 2026-07-14.

## Earlier claim
- {"where": "signals/proof/uk-research-equipment.md; signals_summary.csv row uk-research-equipment", "n_signals": 176, "hit_rate": null, "median_lead_days": 76, "baseline": null, "verdict": "PARTIAL", "text": "16 hand-confirmed grant to tender pairs, tender a median of about 76 days after the grant start date, often within days; the grant is visible in the register only after it starts, so it is a weak early signal"}

Corpus: 4,720,359 notices (2,120,847 calls), 2018-02-23 to 2026-11-27; plus lab/corpus_extra/uk-contracts-finder-matched-grants.jsonl (194 tenders). Thresholds: lab/bench.py, top of file.
