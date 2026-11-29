# PARTIAL: UK: MHRA safety alert (NatPSA, Device Safety Information) quoted by number in a later procurement notice

**Idea.** When the UK regulator issues a device safety alert, buyers that must act on it publish a purchase that quotes the alert number.
**Rule.** If the MHRA issues a National Patient Safety Alert or Device Safety Information notice, expect a UK procurement notice that quotes the alert number within 1095 days.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** MHRA alerts, recalls and safety information: National Patient Safety Alerts and Device Safety Information

**Verdict: PARTIAL.** fails: hit rate (2.7%, 95% interval 0.5% to 14% (lower end must reach 10%)); fails: holds after the cut date (cut 2023-02-20: before 0% (0 of 26), after 9.1% (1 of 11); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 69 in the file, 37 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 2.7%: 1 of 37 (95% interval 0.5% to 14%) |
| Baseline 1: same organisations, random days away from the signal's own window | 42% (organisation level; after the signal: 100%; n=37) |
| Baseline 2: matched organisations without the signal | 83% (5 control organisations) |
| Same organisations, same length of time just before the signal | 100% |
| Lift over random days | 2.31 (95% interval 1.60 to 3.35) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.20 (95% interval 1.03 to 1.39) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 0 of 1 codes ever seen in a notice |
| Lead time (signal to tender) | median 915.0 days; middle half 915.0 to 915.0; 100% at least 30 days ahead (n=1) |
| Real tenders in scope | 49816; caught 1 (0%); missed 49815 |
| Of those in Viran's dataset | 419 in scope, 0 caught |

## What to tune: how long we wait for the notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 53 | 0% (0) | 0% (0 of 49816) | 1.86 |
| balanced | 1095 | 37 | 2.7% (1) | 0% (1 of 49816) | 2.31 |
| wide | 1460 | 21 | 0% (0) | 0% (1 of 49816) | 2.57 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 37 scoreable signals (need 30)
- FAIL **hit rate**: 2.7%, 95% interval 0.5% to 14% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 1 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 2.31 (95% interval 1.60 to 3.35) over a baseline of 42%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 915.0 days (need 30)
- FAIL **holds after the cut date**: cut 2023-02-20: before 0% (0 of 26), after 9.1% (1 of 11); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 1. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 1; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2023-02-20: before 0% (0 of 26), after 9.1% (1 of 11); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 1 organisations in the signals, 1 found as buyers in the corpus (1 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-08-30: Medicines and Healthcare products Regulatory Agency, National Patient Safety Alert: Medical beds, trolleys, bed rails, bed grab handles and lateral turning devices: risk of death from entrapment or falls (NatPSA/2023/010/MHRA) (NATPSA/2023/010/MHRA). [source](https://www.gov.uk/drug-device-alerts/national-patient-safety-alert-medical-beds-trolleys-bed-rails-bed-grab-handles-and-lateral-turning-devices-risk-of-death-from-entrapment-or-falls-natpsa-slash-2023-slash-010-slash-mhra)  
  **Predicted** If the MHRA issues a National Patient Safety Alert or Device Safety Information notice, expect a UK procurement notice that quotes the alert number within 1095 days. Window closes 2026-08-29.  
  **Happened** 2026-03-02, 915 days later: Hampshire County Council, MHRA Alert NatPSA/2023/010/MHRA - Bed Rail Entrapment Risk. [uk:fts:ocds-h6vhtk-065fac](https://www.find-tender.service.gov.uk/Notice/018468-2026)

Signals with no tender (false alarms): 2023-11-24 Medicines and Healthcare products Regulatory Agency (DSI/2023/11); 2023-02-01 Medicines and Healthcare products Regulatory Agency (NATPSA/2023/003/MHRA); 2021-11-24 Medicines and Healthcare products Regulatory Agency (DSI/2021/009).
Tenders with no signal (misses): [uk:fts:ocds-h6vhtk-054604](https://www.find-tender.service.gov.uk/Notice/112273-2026) 2026-11-26; [uk:fts:ocds-h6vhtk-06a0ae](https://www.find-tender.service.gov.uk/Notice/112126-2026) 2026-11-26; [uk:fts:ocds-h6vhtk-077801](https://www.find-tender.service.gov.uk/Notice/112240-2026) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2015-03-17 to 2026-11-26; plus lab/corpus_extra/w4sa-recalls-uk-health.jsonl (37782 tenders). Thresholds: lab/bench.py, top of file.
