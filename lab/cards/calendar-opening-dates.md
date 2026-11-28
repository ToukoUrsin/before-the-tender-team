# PARTIAL: A published opening date of a new hospital or research building

**Idea.** Once the owner publishes when a new hospital or research building opens, its equipment tenders can be timed backwards from that date.
**Rule.** If an owner publishes the opening month of a new hospital or research building, expect its competition notices for medical, lab or furnishing equipment from 48 months before to 3 months after opening (and after the statement).
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Owners' and ministries' press releases and board reports stating an opening date (hand-collected, 12 facilities in FI, NO, DK, SE, DE, IS)

**Verdict: PARTIAL.** fails: complete signal list (only signals already matched to a tender: no hit rate can be computed); fails: enough signals (2 scoreable signals (need 30)); fails: hit rate (100%, 95% interval 34% to 100% (lower end must reach 10%); not a hit rate, the list holds only signals someone already matched); fails: beats the same organisations on random days (no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)); fails: beats matched organisations without the signal (lift 1.09 (95% interval 0.49 to 2.43) over a baseline of 90%; need 1.5 with the lower end above 1.2); fails: lead time (median 7.5 days (need 30)); fails: holds after the cut date (cut 2024-09-10: before 100% (1 of 1), after 100% (1 of 1); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 9 in the file, 2 can be scored (window closed, source link present, inside the corpus) **matched pairs only: no hit rate** |
| A matching tender followed | 100%: 2 of 2 (95% interval 34% to 100%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | 90% (38 control organisations) |
| Same organisations, same length of time just before the signal | 100% |
| Lift over random days | n/a |
| Lift over matched organisations | 1.09 (95% interval 0.49 to 2.43) |
| Lead time (signal to tender) | median 7.5 days; middle half 6.2 to 8.8; 0% at least 30 days ahead (n=2) |
| Real tenders in scope | 1104; caught 467 (42%); missed 637 |
| Of those in Viran's dataset | 86 in scope, 64 caught |

## What to tune: how long after opening we still count
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 0 | 2 | 100% (2) | 40% (443 of 1104) | n/a |
| balanced | 90 | 2 | 100% (2) | 42% (467 of 1104) | n/a |
| wide | 365 | 0 | n/a (0) | 47% (516 of 1104) | n/a |

## Checks
- FAIL **complete signal list**: only signals already matched to a tender: no hit rate can be computed
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 2 scoreable signals (need 30)
- FAIL **hit rate**: 100%, 95% interval 34% to 100% (lower end must reach 10%); not a hit rate, the list holds only signals someone already matched
- FAIL **beats the same organisations on random days**: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- FAIL **beats matched organisations without the signal**: lift 1.09 (95% interval 0.49 to 2.43) over a baseline of 90%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 7.5 days (need 30)
- FAIL **holds after the cut date**: cut 2024-09-10: before 100% (1 of 1), after 100% (1 of 1); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 8. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (50%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-09-10: before 100% (1 of 1), after 100% (1 of 1); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 9 organisations in the signals, 9 found as buyers in the corpus (9 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-09-10: Kanta-Hämeen hyvinvointialue, Published opening date of Assi hospital, Hämeenlinna: 2026-03. [source](https://yle.fi/a/74-20110420)  
  **Predicted** If an owner publishes the opening month of a new hospital or research building, expect its competition notices for medical, lab or furnishing equipment from 48 months before to 3 months after opening (and after the statement). Window closes 2026-05-30.  
  **Happened** 2024-09-20, 10 days later: Tuomi Logistiikka Oy, Intraoraaliskannerit. [ted:568202-2024](https://ted.europa.eu/en/notice/-/detail/568202-2024)
- **Saw** 2025-07-26: Azienda Sanitaria Locale della Provincia di Bari, Published opening date of New Monopoli-Fasano hospital: 2026-06. [source](https://www.agi.it/cronaca/news/2025-07-26/inaugurato-nuovo-ospedale-monopoli-fasano-299-posti-32465098/)  
  **Predicted** If an owner publishes the opening month of a new hospital or research building, expect its competition notices for medical, lab or furnishing equipment from 48 months before to 3 months after opening (and after the statement). Window closes 2026-08-30.  
  **Happened** 2025-07-31, 5 days later: ASL BA, sistemi di preservazione e trasferimento dei campioni biologici. [ted:502869-2025](https://ted.europa.eu/en/notice/-/detail/502869-2025)
Tenders with no signal (misses): [ted:811264-2026](https://ted.europa.eu/en/notice/-/detail/811264-2026) 2026-11-23; [ted:786703-2026](https://ted.europa.eu/en/notice/-/detail/786703-2026) 2026-11-12; [ted:789086-2026](https://ted.europa.eu/en/notice/-/detail/789086-2026) 2026-11-12.

## Earlier claim
- {"where": "signals_summary.csv row calendar-and-events; calendar-and-events.md; WRITEUP.md section 3", "n_signals": 12, "hit_rate": null, "median_lead_days": 611, "baseline": null, "verdict": "PARTIAL", "text": "43 tenders from 12 facilities; 20 signal-then-tender pairs, median 611 days; imaging median 27 months before opening, built-in 48, lab 10; 12 of 12 picked facilities had tenders naming them (not a rate); Helse Sør-Øst board list 6 of 6 somatic projects"}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
