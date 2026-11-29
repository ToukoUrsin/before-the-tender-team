# PARTIAL: Norway: a call for temporary premises for a named school or public building, then the main works call

**Idea.** A buyer that tenders temporary premises (modular units, pavilions, containers) for a named building is about to renovate, demolish, extend or replace that building: the main works or design call follows.
**Rule.** If a buyer in Norway publishes a call for temporary premises for a named building, expect a separate call from the same buyer for the design, renovation, demolition, extension or replacement of that building within 730 days (the later call is a different procedure and not itself a temporary-premises call).
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Doffin (national notice portal), every call from 2017-01-02 whose title has a temporary-premises word and a named building (harvested through the portal's public search: 13 temporary-premises words x 18 building types, then every notice naming each building)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.99 (95% interval 1.06 to 3.73) over a baseline of 11%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 127 in the file, 106 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 23%: 24 of 106 (95% interval 16% to 31%) |
| Baseline 1: same organisations, random days away from the signal's own window | 11% (organisation level; after the signal: 23%; n=106) |
| Baseline 2: matched organisations without the signal | 0% (50 control organisations) |
| Same organisations, same length of time just before the signal | 18% |
| Lift over random days | 1.99 (95% interval 1.06 to 3.73) |
| Lift over matched organisations | 49.00 (95% interval 3.02 to 795.50) |
| Lead time (signal to tender) | median 140.5 days; middle half 64.2 to 460.8; 83% at least 30 days ahead (n=24) |
| Real tenders in scope | 640; caught 72 (11%); missed 568 |
| Of those in Viran's dataset | 92 in scope, 3 caught |

## What to tune: how long we wait for the main works call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 117 | 18% (21) | 8.8% (56 of 640) | 2.16 |
| balanced | 730 | 106 | 23% (24) | 11% (72 of 640) | 1.99 |
| wide | 1095 | 92 | 26% (24) | 14% (92 of 640) | 1.86 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 106 scoreable signals (need 30)
- PASS **hit rate**: 23%, 95% interval 16% to 31% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.99 (95% interval 1.06 to 3.73) over a baseline of 11%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 49.00 (95% interval 3.02 to 795.50) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 140.5 days (need 30)
- PASS **holds after the cut date**: cut 2022-05-23: before 24% (18 of 74), after 19% (6 of 32)

## Leakage
- Signals with any linked tender: 36. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 3 (12%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2022-05-23: before 24% (18 of 74), after 19% (6 of 32). Holds.

## Organisations
- 92 organisations in the signals, 89 found as buyers in the corpus (87 exact name, 1 by name inside name, 1 by key words, 0 by national id); 3 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2017-02-15: Kongsberg kommunale eiendom KF, Vestsiden ungdomsskole: Vestsiden ungdomsskole - Leie av paviljonger for midlertidig skole. [source](https://doffin.no/notices/2017-271290)  
  **Predicted** If a buyer in Norway publishes a call for temporary premises for a named building, expect a separate call from the same buyer for the design, renovation, demolition, extension or replacement of that building within 730 days (the later call is a different procedure and not itself a temporary-premises call). Window closes 2019-02-15.  
  **Happened** 2017-02-21, 6 days later: Kongsberg kommunale eiendom KF, Ny Vestsiden ungdomsskole - Totalentreprise i samspill. [doffin:2017-046552](https://doffin.no/notices/2017-046552)
- **Saw** 2017-12-13: Sørlandet Sykehus HF, Kristiansand sykehus: Leieavtale modulbygg akuttmottak Kristiansand sykehus Eg. [source](https://doffin.no/notices/2017-827918)  
  **Predicted** If a buyer in Norway publishes a call for temporary premises for a named building, expect a separate call from the same buyer for the design, renovation, demolition, extension or replacement of that building within 730 days (the later call is a different procedure and not itself a temporary-premises call). Window closes 2019-12-13.  
  **Happened** 2019-02-25, 439 days later: Sørlandet sykehus HF, Ventilasjon operasjonstue 1 og 2 sykehuset i Kristiansand. [doffin:2019-318690](https://doffin.no/notices/2019-318690)
- **Saw** 2020-03-06: Overhalla Kommune, Hunn skole: 2020 - Innkjøp midlertidige lokaler Hunn skole. [source](https://doffin.no/notices/2020-335696)  
  **Predicted** If a buyer in Norway publishes a call for temporary premises for a named building, expect a separate call from the same buyer for the design, renovation, demolition, extension or replacement of that building within 730 days (the later call is a different procedure and not itself a temporary-premises call). Window closes 2022-03-06.  
  **Happened** 2020-07-09, 125 days later: Overhalla Kommune, 2020 - Innkjøp Hunn Skole. [doffin:2020-306840](https://doffin.no/notices/2020-306840)
- **Saw** 2020-09-24: Porsgrunn kommune, Tveten ungdomsskole: Paviljong Tveten ungdomsskole. [source](https://doffin.no/notices/2020-304204)  
  **Predicted** If a buyer in Norway publishes a call for temporary premises for a named building, expect a separate call from the same buyer for the design, renovation, demolition, extension or replacement of that building within 730 days (the later call is a different procedure and not itself a temporary-premises call). Window closes 2022-09-24.  
  **Happened** 2020-11-04, 41 days later: Porsgrunn kommune, Nye Tveten skole. [doffin:2020-355154](https://doffin.no/notices/2020-355154)
- **Saw** 2021-01-22: SYKEHUSINNKJØP HF, Ullevål sykehus: Modulbygg for heroinassistert behandling, Oslo universitetssykehus (lokalisasjon Ullevål sykehus). [source](https://doffin.no/notices/2021-389802)  
  **Predicted** If a buyer in Norway publishes a call for temporary premises for a named building, expect a separate call from the same buyer for the design, renovation, demolition, extension or replacement of that building within 730 days (the later call is a different procedure and not itself a temporary-premises call). Window closes 2023-01-22.  
  **Happened** 2022-10-05, 621 days later: SYKEHUSINNKJØP HF, Invitasjon til markedsdialog - nye lokaler til Prehospital stab og AMK i Stor-Oslo. [doffin:2022-902933](https://doffin.no/notices/2022-902933)

Signals with no tender (false alarms): 2017-01-20 Stavanger kommune; 2019-02-18 Gloppen kommune; 2022-04-08 Larvik kommune.
Tenders with no signal (misses): [doffin:2026-118233](https://doffin.no/notices/2026-118233) 2026-11-24; [v:doffin:NO:2026-118264](https://doffin.no/en/Notice/Details/2026-118264) 2026-11-23; [doffin:2026-117561](https://doffin.no/notices/2026-117561) 2026-11-12.

## Earlier claim
- {"where": "wave 4, replication of w4sa-fi-temp-premises-then-works outside Finland", "n_signals": null, "hit_rate": null, "median_lead_days": null, "baseline": null, "verdict": null, "text": "new in wave 4"}

Corpus: 4,720,359 notices (2,120,847 calls), 2017-01-03 to 2026-11-28; plus lab/corpus_extra/w4sa-no-doffin-named-buildings-no-temp.jsonl (1238 tenders). Thresholds: lab/bench.py, top of file.
