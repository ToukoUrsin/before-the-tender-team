# PARTIAL: Finland: an in-house company loses its status or is sold (matched pairs)

**Idea.** When a court rules an in-house company is not in-house, or it is sold, its owner-customers must tender what they bought from it.
**Rule.** If an in-house company loses its status or is sold, expect bridge direct awards and competitions from its customers within 730 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** Market Court and Supreme Administrative Court rulings, competition authority merger decisions (Numera, Sarastia)

**Verdict: PARTIAL.** fails: complete signal list (only signals already matched to a tender: no hit rate can be computed); fails: enough signals (1 scoreable signals (need 30)); fails: hit rate (100%, 95% interval 21% to 100% (lower end must reach 10%); not a hit rate, the list holds only signals someone already matched); fails: beats the same organisations on random days (lift 1.00 (95% interval 0.32 to 3.10) over a baseline of 100%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 1.00 (95% interval 0.32 to 3.10) over a baseline of 100%; need 1.5 with the lower end above 1.2); fails: lead time (median 10.0 days (need 30)); fails: holds after the cut date (cut 2024-03-15: before 100% (1 of 1), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 16 in the file, 1 can be scored (window closed, source link present, inside the corpus) **matched pairs only: no hit rate** |
| A matching tender followed | 100%: 1 of 1 (95% interval 21% to 100%) |
| Baseline 1: same organisations, random days away from the signal's own window | 100% (organisation level; after the signal: 100%; n=1) |
| Baseline 2: matched organisations without the signal | 100% (54 control organisations) |
| Same organisations, same length of time just before the signal | 100% |
| Lift over random days | 1.00 (95% interval 0.32 to 3.10) |
| Lift over matched organisations | 1.00 (95% interval 0.32 to 3.10) |
| Lead time (signal to tender) | median 10.0 days; middle half 10.0 to 10.0; 0% at least 30 days ahead (n=1) |
| Real tenders in scope | 1276; caught 644 (50%); missed 632 |
| Of those in Viran's dataset | 61 in scope, 48 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 2 | 100% (2) | 45% (580 of 1276) | 1.00 |
| balanced | 730 | 1 | 100% (1) | 50% (644 of 1276) | 1.00 |
| wide | 1460 | 0 | n/a (0) | 50% (644 of 1276) | n/a |

## Checks
- FAIL **complete signal list**: only signals already matched to a tender: no hit rate can be computed
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 1 scoreable signals (need 30)
- FAIL **hit rate**: 100%, 95% interval 21% to 100% (lower end must reach 10%); not a hit rate, the list holds only signals someone already matched
- FAIL **beats the same organisations on random days**: lift 1.00 (95% interval 0.32 to 3.10) over a baseline of 100%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.00 (95% interval 0.32 to 3.10) over a baseline of 100%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 10.0 days (need 30)
- FAIL **holds after the cut date**: cut 2024-03-15: before 100% (1 of 1), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 16. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-03-15: before 100% (1 of 1), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 13 organisations in the signals, 13 found as buyers in the corpus (13 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-03-15: Länsi-Uudenmaan hyvinvointialue, Numera in-house status (MAO 2024 rulings) | 15.3.2024 (MAO 154/2024) | object: Kutsu markkinavuoropuheluun: Ostolaskujärjestelmän hankinta. [source](/home/ubuntu/work/prompthack-viran/hackathon/signals/proof/inhouse-loss.md)  
  **Predicted** If an in-house company loses its status or is sold, expect bridge direct awards and competitions from its customers within 730 days. Window closes 2026-03-15.  
  **Happened** 2024-03-25, 10 days later: HUS-yhtymä, Laitoshuollon ja välinehuollon pesu-, puhdistus- ja desinfiointiaineet ja tarvikkeet (DPS). [ted:176416-2024](https://ted.europa.eu/en/notice/-/detail/176416-2024)
Tenders with no signal (misses): [ted:376012-2026](https://ted.europa.eu/en/notice/-/detail/376012-2026) 2026-06-02; [ted:323539-2026](https://ted.europa.eu/en/notice/-/detail/323539-2026) 2026-05-12; [ted:292761-2026](https://ted.europa.eu/en/notice/-/detail/292761-2026) 2026-04-29.

## Earlier claim
- {"where": "signals/proof/inhouse-loss.md", "n_signals": null, "hit_rate": null, "median_lead_days": null, "baseline": null, "verdict": "PARTIAL", "text": "11 buyers published bridge direct awards or tenders citing the lost status or sale; only 4 competitive tenders linked (2 by text, 2 inferred); lead to the real tender 6 to 18 months; objects are finance, payroll, HR and ICT"}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
