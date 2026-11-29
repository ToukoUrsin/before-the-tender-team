# PARTIAL: UK: NHS hospital site on the confirmed-RAAC list, then a notice that says RAAC from its trust or naming the site

**Idea.** When a hospital site is on the government list of NHS sites with confirmed RAAC, its trust publishes surveys, propping, roof replacement, enabling works or new-hospital design contracts that say RAAC.
**Rule.** If an NHS hospital site is on the list of sites with confirmed RAAC, expect a notice (tender, planning notice or award) that says RAAC and names the site or comes from its trust within 730 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** Department of Health and Social Care: hospital sites with confirmed RAAC in England (gov.uk, editions 19 Oct 2023, 29 Feb 2024, 3 Oct 2024, 10 Sep 2025)

**Verdict: PARTIAL.** fails: hit rate (15%, 95% interval 8.1% to 26% (lower end must reach 10%)); fails: the code is not in tenders before the signal (4 of 15 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 5.50 (95% interval 0.70 to 43.16) over a baseline of 2.0%; need 1.5 with the lower end above 1.2); fails: signal really ahead of the tender (20% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%))

| | |
|---|---|
| Signals | 61 in the file, 60 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 15%: 9 of 60 (95% interval 8.1% to 26%) |
| Baseline 1: same organisations, random days away from the signal's own window | 2.0% (organisation level; after the signal: 20%; n=25) |
| Baseline 2: matched organisations without the signal | 50% (17 control organisations) |
| Same organisations, same length of time just before the signal | 0% |
| Lift over random days | 5.50 (95% interval 0.70 to 43.16) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 0.43 (95% interval 0.20 to 0.93) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 4 of 15 codes ever seen in a notice |
| Lead time (signal to tender) | median 221.0 days; middle half 90.0 to 582.0; 89% at least 30 days ahead (n=9) |
| Real tenders in scope | 147; caught 22 (15%); missed 125 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the RAAC notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 61 | 8.2% (5) | 6.8% (10 of 147) | 0.74 |
| balanced | 730 | 60 | 15% (9) | 15% (22 of 147) | 5.50 |
| wide | 1095 | 45 | 22% (10) | 23% (34 of 147) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 60 scoreable signals (need 30)
- FAIL **hit rate**: 15%, 95% interval 8.1% to 26% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 4 of 15 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 5.50 (95% interval 0.70 to 43.16) over a baseline of 2.0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- FAIL **signal really ahead of the tender**: 20% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 221.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-10-19: before 16% (7 of 45), after 13% (2 of 15)

## Leakage
- Signals with any linked tender: 15. Tender on or before the signal (and none after): 3. Same procedure as the signal: 0. Share not ahead: 20%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 15; already in a notice on or before the signal date: 4; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2023-10-19: before 16% (7 of 45), after 13% (2 of 15). Holds.

## Organisations
- 56 organisations in the signals, 28 found as buyers in the corpus (18 exact name, 3 by name inside name, 7 by key words, 0 by national id); 28 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-10-19: Leighton Hospital, Leighton Hospital (Leighton Hospital):  (RAACSITE-LEIGHTONHOSPITAL). [source](https://www.gov.uk/government/publications/reinforced-autoclaved-aerated-concrete-raac-in-hospitals-management-information)  
  **Predicted** If an NHS hospital site is on the list of sites with confirmed RAAC, expect a notice (tender, planning notice or award) that says RAAC and names the site or comes from its trust within 730 days. Window closes 2025-10-18.  
  **Happened** 2024-01-17, 90 days later: Mid Cheshire Hospitals NHS Foundation Trust, Architect Lead Design Team for the New  Leighton Hospital. [cf:ocds-b5fd17-b9d5540c-3fe0-4136-a7d1-c07f1913d7f9](https://www.contractsfinder.service.gov.uk/Published/OCDS/Record/ocds-b5fd17-b9d5540c-3fe0-4136-a7d1-c07f1913d7f9)
- **Saw** 2023-10-19: Harrogate and District NHS Foundation Trust, Harrogate Hospital (Harrogate and District NHS Foundation Trust): RAAC confirmed; in national programme (joined prior to May 2023) (RAACSITE-HARROGATEHOSPITAL). [source](https://www.gov.uk/government/publications/reinforced-autoclaved-aerated-concrete-raac-in-hospitals-management-information)  
  **Predicted** If an NHS hospital site is on the list of sites with confirmed RAAC, expect a notice (tender, planning notice or award) that says RAAC and names the site or comes from its trust within 730 days. Window closes 2025-10-18.  
  **Happened** 2025-05-23, 582 days later: Harrogate and District NHS Foundation Trust, HDH RAAC Eradication 25/26 - 26/27. [fts:ocds-h6vhtk-052369](https://www.find-tender.service.gov.uk/Notice/026603-2025)
- **Saw** 2023-10-19: The Queen Elizabeth Hospital Kings Lynn, The Queen Elizabeth Hospital Kings Lynn (The Queen Elizabeth Hospital Kings Lynn):  (RAACSITE-THEQUEENELIZABETHHOSPITALKIN). [source](https://www.gov.uk/government/publications/reinforced-autoclaved-aerated-concrete-raac-in-hospitals-management-information)  
  **Predicted** If an NHS hospital site is on the list of sites with confirmed RAAC, expect a notice (tender, planning notice or award) that says RAAC and names the site or comes from its trust within 730 days. Window closes 2025-10-18.  
  **Happened** 2023-11-03, 15 days later: The Queen Elizabeth Hospital King's Lynn Nhs Foundation Trust, RAAC Steelwork. [cf:ocds-b5fd17-18662074-c270-4b8b-9389-219cb3fd6be7](https://www.contractsfinder.service.gov.uk/Published/OCDS/Record/ocds-b5fd17-18662074-c270-4b8b-9389-219cb3fd6be7)
- **Saw** 2023-10-19: Frimley Health NHS Foundation Trust, Frimley Park Hospital (Frimley Health NHS Foundation Trust): RAAC confirmed; in national programme (joined prior to May 2023) (RAACSITE-FRIMLEYPARKHOSPITAL). [source](https://www.gov.uk/government/publications/reinforced-autoclaved-aerated-concrete-raac-in-hospitals-management-information)  
  **Predicted** If an NHS hospital site is on the list of sites with confirmed RAAC, expect a notice (tender, planning notice or award) that says RAAC and names the site or comes from its trust within 730 days. Window closes 2025-10-18.  
  **Happened** 2025-05-25, 584 days later: FRIMLEY HEALTH NHS FOUNDATION TRUST, NHS FHFT F11 RAAC Project. [fts:ocds-h6vhtk-0525e9](https://www.find-tender.service.gov.uk/Notice/027381-2025)
- **Saw** 2024-02-29: Kettering General Hospital NHS Foundation Trust, Kettering General Hospital (Kettering General Hospital NHS Foundation Trust): RAAC confirmed; in national programme (joined since May 2023) (RAACSITE-KETTERINGGENERALHOSPITAL). [source](https://www.gov.uk/government/publications/reinforced-autoclaved-aerated-concrete-raac-in-hospitals-management-information)  
  **Predicted** If an NHS hospital site is on the list of sites with confirmed RAAC, expect a notice (tender, planning notice or award) that says RAAC and names the site or comes from its trust within 730 days. Window closes 2026-02-28.  
  **Happened** 2024-10-07, 221 days later: Kettering General Hospital NHS Foundation Trust, GB-Kettering: Professional Services - Rockingham Extension. [cf:ocds-b5fd17-4b1bc6aa-dee5-4443-9918-396f0ac767b8](https://www.contractsfinder.service.gov.uk/Published/OCDS/Record/ocds-b5fd17-4b1bc6aa-dee5-4443-9918-396f0ac767b8)

Signals with no tender (false alarms): 2023-10-19 Barnet, Enfield and Haringey Mental Health NHS Trust (RAACSITE-CHASEFARMHOSPITAL); 2023-10-19 North Tees and Hartlepool NHS Foundation Trust (RAACSITE-UNIVERSITYHOSPITALOFNORTHTEE); 2024-02-29 University Hospitals Sussex NHS Foundation Trust (RAACSITE-WORTHINGHOSPITAL).
Tenders with no signal (misses): [fts:ocds-h6vhtk-029f9e](https://www.find-tender.service.gov.uk/Notice/006661-2022) 2026-11-24; [fts:ocds-h6vhtk-07796d](https://www.find-tender.service.gov.uk/api/1.0/ocdsRecordPackages/ocds-h6vhtk-07796d) 2026-09-24; [cf:ocds-b5fd17-054742ac-470d-4d99-abc4-df47d6686720](https://www.contractsfinder.service.gov.uk/Published/OCDS/Record/ocds-b5fd17-054742ac-470d-4d99-abc4-df47d6686720) 2026-09-18.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-02-15 to 2026-11-24; plus lab/corpus_extra/w4sa-uk-raac-notices.jsonl (229 tenders). Thresholds: lab/bench.py, top of file.
