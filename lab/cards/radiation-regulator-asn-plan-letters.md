# PARTIAL: France: a radiation inspection letter quotes the hospital's equipment plan

**Idea.** Inspection follow-up letters of the French nuclear safety authority mention the planned new accelerator, PET-CT or scanner before the hospital tenders it.
**Rule.** If an ASN inspection letter quotes a hospital's plan to install or replace an accelerator, PET-CT or scanner, expect the hospital's competition notice for that kind of device within 540 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** ASN/ASNR inspection follow-up letters (lettres de suite) for radiotherapy, nuclear medicine and radiology, published on the regulator's site

**Verdict: PARTIAL.** fails: hit rate (0%, 95% interval 0% to 8.2% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 0.30 (95% interval 0.01 to 6.81) over a baseline of 2.7%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 0.26 (95% interval 0.01 to 5.77) over a baseline of 3.3%; need 1.5 with the lower end above 1.2); fails: lead time (median None days (need 30)); fails: holds after the cut date (cut 2024-02-05: before 0% (0 of 30), after 0% (0 of 13); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 102 in the file, 43 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 0%: 0 of 43 (95% interval 0% to 8.2%) |
| Baseline 1: same organisations, random days away from the signal's own window | 2.7% (organisation level; after the signal: 0%; n=43) |
| Baseline 2: matched organisations without the signal | 3.3% (62 control organisations) |
| Same organisations, same length of time just before the signal | 3.5% |
| Lift over random days | 0.30 (95% interval 0.01 to 6.81) |
| Lift over matched organisations | 0.26 (95% interval 0.01 to 5.77) |
| Lead time (signal to tender) | median None days; middle half None to None; n/a at least 30 days ahead (n=0) |
| Real tenders in scope | 574; caught 2 (0.4%); missed 572 |
| Of those in Viran's dataset | 5 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 270 | 46 | 2.2% (1) | 0.4% (2 of 574) | 1.34 |
| balanced | 540 | 43 | 0% (0) | 0.4% (2 of 574) | 0.30 |
| wide | 900 | 32 | 0% (0) | 0.4% (2 of 574) | 1.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 43 scoreable signals (need 30)
- FAIL **hit rate**: 0%, 95% interval 0% to 8.2% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.30 (95% interval 0.01 to 6.81) over a baseline of 2.7%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 0.26 (95% interval 0.01 to 5.77) over a baseline of 3.3%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 102 of 102 dates are estimates; scored 60 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median None days (need 30)
- FAIL **holds after the cut date**: cut 2024-02-05: before 0% (0 of 30), after 0% (0 of 13); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 1. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (n/a). Signals dated by an archive copy or an estimate: 102. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-02-05: before 0% (0 of 30), after 0% (0 of 13); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 85 organisations in the signals, 43 found as buyers in the corpus (29 exact name, 11 by name inside name, 3 by key words, 0 by national id); 42 not found.

## Examples: what we saw, what we predicted, what happened

Signals with no tender (false alarms): 2021-08-29 Nouvel hôpital civil (NHC) (INSNP-STR-2021-0829); 2022-07-12 Centre hospitalier d'Angoulême (INSNP-BDX-2022-0070); 2023-08-29 Centre d'oncologie - radiothérapie d'Eure-et-Loir (COREL) - Hôpital de Chartres (INSNP-OLS-2023-0770).
Tenders with no signal (misses): [ted:795253-2026](https://ted.europa.eu/en/notice/-/detail/795253-2026) 2026-11-16; [ted:771313-2026](https://ted.europa.eu/en/notice/-/detail/771313-2026) 2026-11-05; [ted:766503-2026](https://ted.europa.eu/en/notice/-/detail/766503-2026) 2026-11-04.

## Earlier claim
- {"where": "signals/proof/radiation-regulator.md", "n_signals": 15, "hit_rate": 0.33, "median_lead_days": 174, "baseline": null, "verdict": "PARTIAL", "text": "about 1 in 3 forward statements (5 of 15) is followed by an own tender; 6 dated forward pairs (3 same buyer and object, 3 inferred), median 174 days. Spain's CSN records come 190-461 days after the tender (dead)."}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
