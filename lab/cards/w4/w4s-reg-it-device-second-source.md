# PARTIAL: Italy: a second manufacturer registers in a device class that had one; the buyers that bought it without competition must now compete

**Idea.** A hospital that buys a device by direct award because only one maker exists loses that argument the day a second maker registers the same device class; a competitive call should follow.
**Rule.** If a second manufacturer registers a device in an Italian device class (CND) that had one manufacturer for a year or more, expect a competitive call (open, restricted or negotiated with publication) naming that device class within 365 days from each buyer that had bought the class by direct award or negotiated procedure without publication.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** Ministero della Salute open data: Elenco dei dispositivi medici (device register, weekly CSV, IODL 2.0), field data_prima_pubblicazione; buyers from ANAC contract codes (CIG)

**Verdict: PARTIAL.** fails: hit rate (0%, 95% interval 0% to 11% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 0.41 (95% interval 0.02 to 10.68) over a baseline of 2.4%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 1.00 (95% interval 0.02 to 48.83) over a baseline of 0%; need 1.5 with the lower end above 1.2); fails: lead time (median None days (need 30)); fails: holds after the cut date (cut 2025-04-24: before 0% (0 of 14), after 0% (0 of 16); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 60 in the file, 30 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 0%: 0 of 30 (95% interval 0% to 11%) |
| Baseline 1: same organisations, random days away from the signal's own window | 2.4% (organisation level; after the signal: 0%; n=30) |
| Baseline 2: matched organisations without the signal | 0% (97 control organisations) |
| Same organisations, same length of time just before the signal | 3.3% |
| Lift over random days | 0.41 (95% interval 0.02 to 10.68) |
| Lift over matched organisations | 1.00 (95% interval 0.02 to 48.83) |
| Lead time (signal to tender) | median None days; middle half None to None; n/a at least 30 days ahead (n=0) |
| Real tenders in scope | 7197; caught 2 (0.0%); missed 7195 |
| Of those in Viran's dataset | 3 in scope, 0 caught |

## What to tune: how long we wait for the competitive call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 47 | 2.1% (1) | 0.0% (2 of 7197) | 0.94 |
| balanced | 365 | 30 | 0% (0) | 0.0% (2 of 7197) | 0.41 |
| wide | 540 | 14 | 0% (0) | 0.0% (2 of 7197) | 1.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 30 scoreable signals (need 30)
- FAIL **hit rate**: 0%, 95% interval 0% to 11% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.41 (95% interval 0.02 to 10.68) over a baseline of 2.4%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.00 (95% interval 0.02 to 48.83) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median None days (need 30)
- FAIL **holds after the cut date**: cut 2025-04-24: before 0% (0 of 14), after 0% (0 of 16); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 1. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (n/a). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-04-24: before 0% (0 of 14), after 0% (0 of 16); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 37 organisations in the signals, 37 found as buyers in the corpus (37 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened

Signals with no tender (false alarms): 2025-06-13 AZIENDA U.L.S.S. N. 2 MARCA TREVIGIANA (C010401020180); 2025-04-24 AZIENDA ULSS N. 3 SERENISSIMA (P070301030202); 2025-06-13 AZIENDA UNITA LOCALE SOCIO-SANITARIA N. 8 BERICA (K01020120).
Tenders with no signal (misses): [ted:745670-2026](https://ted.europa.eu/en/notice/-/detail/745670-2026) 2026-10-28; [anac:BD857C31E9](https://dettaglio-cig.anticorruzione.it/cig/BD857C31E9) 2026-10-28; [ted:743485-2026](https://ted.europa.eu/en/notice/-/detail/743485-2026) 2026-10-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-01-01 to 2026-10-30; plus lab/corpus_extra/it-anac-cig-33-38.jsonl (98540 tenders). Thresholds: lab/bench.py, top of file.
