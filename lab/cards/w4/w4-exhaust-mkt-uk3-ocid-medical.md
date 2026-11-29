# PARTIAL: UK: planned procurement notices (Find a Tender UK3), same procurement (medical only)

**Idea.** A UK buyer may publish a planned procurement notice to shorten the later tender period; the tender notice later appears under the same procurement identifier.
**Rule.** If a UK buyer publishes a planned procurement notice (UK3), expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** Find a Tender, OCDS bulk files of the Open Contracting Data Registry (publication 41); the same data is in the Find a Tender OCDS API (no key, Open Government Licence v3.0)

**Verdict: PARTIAL.** fails: enough signals (21 scoreable signals (need 30)); fails: holds after the cut date (cut 2025-09-16: before 27% (4 of 15), after 33% (2 of 6); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 33 in the file, 21 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 29%: 6 of 21 (95% interval 14% to 50%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | 77% (87 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | 1.17 (95% interval 0.88 to 1.54) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 11 of 17 codes ever seen in a notice |
| Lead time (signal to tender) | median 64.5 days; middle half 39.0 to 76.5; 83% at least 30 days ahead (n=6) |
| Real tenders in scope | 491; caught 12 (2.4%); missed 479 |
| Of those in Viran's dataset | 2 in scope, 0 caught |

## What to tune: how long we wait for the tender notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 27 | 37% (10) | 2.4% (12 of 491) | 1.54 |
| balanced | 365 | 21 | 29% (6) | 2.4% (12 of 491) | n/a |
| wide | 540 | 3 | 67% (2) | 2.4% (12 of 491) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 21 scoreable signals (need 30)
- PASS **hit rate**: 29%, 95% interval 14% to 50% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 13 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 64.5 days (need 30)
- FAIL **holds after the cut date**: cut 2025-09-16: before 27% (4 of 15), after 33% (2 of 6); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 13. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 17; already in a notice on or before the signal date: 11; only ever in awards, direct awards or prior notices (no call): 4.

## Out of time
- cut 2025-09-16: before 27% (4 of 15), after 33% (2 of 6); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 20 organisations in the signals, 20 found as buyers in the corpus (20 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-03-13: Llywodraeth Cymru / Welsh Government, Baby Bundles | CPV 33750000 64121200 79822500 79810000 79342200 79920000 (OCDS-H6VHTK-04EBCB). [source](https://www.find-tender.service.gov.uk/Notice/009118-2025)  
  **Predicted** If a UK buyer publishes a planned procurement notice (UK3), expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days. Window closes 2026-03-13.  
  **Happened** 2025-04-02, 20 days later: Llywodraeth Cymru / Welsh Government, Baby Bundles. [FTS-012477-2025](https://www.find-tender.service.gov.uk/Notice/012477-2025)
- **Saw** 2025-06-04: ROYAL FREE LONDON NHS FOUNDATION TRUST, Royal Free London NHS Foundation Trust Renal Dialysis Service Managed Service Agreement | CPV 33181000 70220000 79993100 85111900 85121220 (OCDS-H6VHTK-04F947). [source](https://www.find-tender.service.gov.uk/Notice/029784-2025)  
  **Predicted** If a UK buyer publishes a planned procurement notice (UK3), expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days. Window closes 2026-06-04.  
  **Happened** 2025-08-06, 63 days later: ROYAL FREE LONDON NHS FOUNDATION TRUST, Royal Free London NHS Foundation Trust Renal Dialysis Service Managed Service Agreement. [FTS-046534-2025](https://www.find-tender.service.gov.uk/Notice/046534-2025)
- **Saw** 2025-09-05: ANIMAL AND PLANT HEALTH AGENCY, Appt. of a Contract Manufacturing Organisation for Production of DST-F to GMP | CPV 33600000 (OCDS-H6VHTK-052AC4). [source](https://www.find-tender.service.gov.uk/Notice/054409-2025)  
  **Predicted** If a UK buyer publishes a planned procurement notice (UK3), expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days. Window closes 2026-09-05.  
  **Happened** 2025-11-10, 66 days later: ANIMAL AND PLANT HEALTH AGENCY, Appt. of a Contract Manufacturing Organisation for Production of DST-F to GMP. [FTS-072500-2025](https://www.find-tender.service.gov.uk/Notice/072500-2025)
- **Saw** 2025-11-04: Secretary of State for Health and Social Care acting as part of the Crown through UK Health Security Agency, Combined Needles and Syringes Lot 1 | CPV 33600000 (OCDS-H6VHTK-05DA10). [source](https://www.find-tender.service.gov.uk/Notice/070908-2025)  
  **Predicted** If a UK buyer publishes a planned procurement notice (UK3), expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days. Window closes 2026-11-04.  
  **Happened** 2025-12-05, 31 days later: Secretary of State for Health and Social Care acting as part of the Crown through UK Health Security Agency, Combined Needles and Syringes Lot 1. [FTS-080057-2025](https://www.find-tender.service.gov.uk/Notice/080057-2025)
- **Saw** 2025-11-18: LEIDOS SUPPLY, LIMITED, The Supply of Three Section Plinths | CPV 33192100 33192150 (OCDS-H6VHTK-058BD0). [source](https://www.find-tender.service.gov.uk/Notice/074709-2025)  
  **Predicted** If a UK buyer publishes a planned procurement notice (UK3), expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days. Window closes 2026-11-18.  
  **Happened** 2026-02-06, 80 days later: LEIDOS SUPPLY, LIMITED, The Supply of Three Section Plinths. [FTS-010906-2026](https://www.find-tender.service.gov.uk/Notice/010906-2026)

Signals with no tender (false alarms): 2025-04-22 NORTH EAST LONDON NHS FOUNDATION TRUST (OCDS-H6VHTK-0501C5); 2025-06-19 Norfolk and Norwich University Hospitals NHS Foundation Trust (OCDS-H6VHTK-054FA8); 2025-09-16 Norfolk and Norwich University Hospitals NHS Foundation Trust (OCDS-H6VHTK-059B05).
Tenders with no signal (misses): [FTS-112192-2026](https://www.find-tender.service.gov.uk/Notice/112192-2026) 2026-11-26; [FTS-111398-2026](https://www.find-tender.service.gov.uk/Notice/111398-2026) 2026-11-25; [FTS-111535-2026](https://www.find-tender.service.gov.uk/Notice/111535-2026) 2026-11-25.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-02-24 to 2026-11-26; plus lab/corpus_extra/w4-exhaust-mkt-uk-fts.jsonl (77378 tenders). Thresholds: lab/bench.py, top of file.
