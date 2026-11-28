# PARTIAL: Radiation regulator letters and records (matched pairs)

**Idea.** Inspection letters of the French nuclear regulator quote the hospital's planned new accelerator or PET-CT before it is tendered.
**Rule.** If a regulator letter quotes a hospital's plan for a new accelerator or scanner, expect its competition notice within 540 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** ASN/ASNR inspection follow-up letters (France); CSN plenary records (Spain)

**Verdict: PARTIAL.** fails: complete signal list (only signals already matched to a tender: no hit rate can be computed); fails: enough signals (4 scoreable signals (need 30)); fails: hit rate (25%, 95% interval 4.6% to 70% (lower end must reach 10%); not a hit rate, the list holds only signals someone already matched); fails: beats the same organisations on random days (lift 1.02 (95% interval 0.15 to 6.83) over a baseline of 24%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 0.79 (95% interval 0.14 to 4.52) over a baseline of 35%; need 1.5 with the lower end above 1.2); fails: lead time (median 11.0 days (need 30)); fails: holds after the cut date (cut 2022-12-16: before 33% (1 of 3), after 0% (0 of 1); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 4 in the file, 4 can be scored (window closed, source link present, inside the corpus) **matched pairs only: no hit rate** |
| A matching tender followed | 25%: 1 of 4 (95% interval 4.6% to 70%) |
| Baseline 1: same organisations, random days away from the signal's own window | 24% (organisation level; after the signal: 25%; n=4) |
| Baseline 2: matched organisations without the signal | 35% (10 control organisations) |
| Same organisations, same length of time just before the signal | 50% |
| Lift over random days | 1.02 (95% interval 0.15 to 6.83) |
| Lift over matched organisations | 0.79 (95% interval 0.14 to 4.52) |
| Lead time (signal to tender) | median 11.0 days; middle half 11.0 to 11.0; 0% at least 30 days ahead (n=1) |
| Real tenders in scope | 22; caught 11 (50%); missed 11 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 270 | 4 | 25% (1) | 41% (9 of 22) | 0.88 |
| balanced | 540 | 4 | 25% (1) | 50% (11 of 22) | 1.02 |
| wide | 1080 | 3 | 67% (2) | 59% (13 of 22) | n/a |

## Checks
- FAIL **complete signal list**: only signals already matched to a tender: no hit rate can be computed
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 4 scoreable signals (need 30)
- FAIL **hit rate**: 25%, 95% interval 4.6% to 70% (lower end must reach 10%); not a hit rate, the list holds only signals someone already matched
- FAIL **beats the same organisations on random days**: lift 1.02 (95% interval 0.15 to 6.83) over a baseline of 24%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 0.79 (95% interval 0.14 to 4.52) over a baseline of 35%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 11.0 days (need 30)
- FAIL **holds after the cut date**: cut 2022-12-16: before 33% (1 of 3), after 0% (0 of 1); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 3. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2022-12-16: before 33% (1 of 3), after 0% (0 of 1); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 3 organisations in the signals, 3 found as buyers in the corpus (3 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-06-30: chu de Martinique, 2022-06-30 (inspection 2022-06-03) | CHU Martinique: "projet de construction d'un nouveau bâtiment ... nouveau service de médecine nucléaire et un cyclotron" | object: travaux de realisation de la production D'Eau glacee du batiment cyclotron (icn). [source](https://reglementation-controle.asnr.fr/content/download/184170/download_file/INSNP-PRS-2022-0841.pdf)  
  **Predicted** If a regulator letter quotes a hospital's plan for a new accelerator or scanner, expect its competition notice within 540 days. Window closes 2023-12-22.  
  **Happened** 2022-07-11, 11 days later: chu de Martinique, fourniture de réactifs et consommables pour le laboratoire d'anatomie et Cytologie du CHU de Martinique.. [ted:372878-2022](https://ted.europa.eu/en/notice/-/detail/372878-2022)

Signals with no tender (false alarms): 2022-12-16 CENTRE ANTOINE LACASSAGNE; 2022-12-16 CENTRE FRANCOIS BACLESSE; 2025-02-04 CENTRE ANTOINE LACASSAGNE.
Tenders with no signal (misses): [ted:674427-2026](https://ted.europa.eu/en/notice/-/detail/674427-2026) 2026-10-01; [ted:432178-2026](https://ted.europa.eu/en/notice/-/detail/432178-2026) 2026-06-25; [ted:414414-2026](https://ted.europa.eu/en/notice/-/detail/414414-2026) 2026-06-17.

## Earlier claim
- {"where": "signals/proof/radiation-regulator.md", "n_signals": null, "hit_rate": null, "median_lead_days": 174, "baseline": null, "verdict": "PARTIAL", "text": "France: 6 dated forward pairs (3 same buyer and object, 3 inferred), median 174 days; 5 of 15 forward statements followed by an own tender. Spain CSN records come 190-461 days AFTER the tender (6 of 6): dead"}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
