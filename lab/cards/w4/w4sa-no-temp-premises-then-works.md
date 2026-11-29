# PARTIAL: Norway: a call for temporary premises for a named school or public building, then the main works call

**Idea.** A buyer that tenders temporary premises (modular units, pavilions, containers) for a named building is about to renovate, demolish, extend or replace that building: the main works or design call follows.
**Rule.** If a buyer in Norway publishes a call for temporary premises for a named building, expect a separate call from the same buyer for the design, renovation, demolition, extension or replacement of that building within 365 days (the later call is a different procedure and not itself a temporary-premises call).
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Doffin (national notice portal), every call from 2023-01-02 whose title has a temporary-premises word and a named building

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 2.82 (95% interval 1.00 to 7.96) over a baseline of 9.4%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 45 in the file, 38 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 29%: 11 of 38 (95% interval 17% to 45%) |
| Baseline 1: same organisations, random days away from the signal's own window | 9.4% (organisation level; after the signal: 29%; n=38) |
| Baseline 2: matched organisations without the signal | 0% (119 control organisations) |
| Same organisations, same length of time just before the signal | 12% |
| Lift over random days | 2.82 (95% interval 1.00 to 7.96) |
| Lift over matched organisations | 23.00 (95% interval 1.40 to 376.89) |
| Lead time (signal to tender) | median 98.0 days; middle half 47.5 to 179.0; 73% at least 30 days ahead (n=11) |
| Real tenders in scope | 2699; caught 23 (0.9%); missed 2676 |
| Of those in Viran's dataset | 61 in scope, 4 caught |

## What to tune: how long we wait for the main works call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 43 | 19% (8) | 0.7% (18 of 2699) | 3.01 |
| balanced | 365 | 38 | 29% (11) | 0.9% (23 of 2699) | 2.82 |
| wide | 730 | 26 | 23% (6) | 1.1% (29 of 2699) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 38 scoreable signals (need 30)
- PASS **hit rate**: 29%, 95% interval 17% to 45% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 2.82 (95% interval 1.00 to 7.96) over a baseline of 9.4%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 23.00 (95% interval 1.40 to 376.89) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 98.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-10-08: before 19% (5 of 26), after 50% (6 of 12)

## Leakage
- Signals with any linked tender: 13. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (9.1%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-10-08: before 19% (5 of 26), after 50% (6 of 12). Holds.

## Organisations
- 39 organisations in the signals, 39 found as buyers in the corpus (39 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-03-21: Fredrikstad kommune, Lunde skole: Paviljong Lunde skole - Totalentreprise. [source](https://doffin.no/notices/2023-604605)  
  **Predicted** If a buyer in Norway publishes a call for temporary premises for a named building, expect a separate call from the same buyer for the design, renovation, demolition, extension or replacement of that building within 365 days (the later call is a different procedure and not itself a temporary-premises call). Window closes 2024-03-20.  
  **Happened** 2023-08-24, 156 days later: Fredrikstad kommune, Kunstgressbane erstatning for Trolldalen IF - Totalentreprise. [doffin:2023-382422](https://doffin.no/notices/2023-382422)
- **Saw** 2024-01-13: SYKEHUSINNKJØP HF, Voss sjukehus: Anskaffelse: Leie av brakkerigg kjøkken, Voss sjukehus. [source](https://doffin.no/notices/2024-100472)  
  **Predicted** If a buyer in Norway publishes a call for temporary premises for a named building, expect a separate call from the same buyer for the design, renovation, demolition, extension or replacement of that building within 365 days (the later call is a different procedure and not itself a temporary-premises call). Window closes 2025-01-12.  
  **Happened** 2024-04-20, 98 days later: SYKEHUSINNKJØP HF, Totalentreprise Nytt kjøkken – Voss sjukehus, saksnr. 2024/408. [doffin:2024-105676](https://doffin.no/notices/2024-105676)
- **Saw** 2024-10-08: Giske kommune, Vigra skule: Midlertidig brakkerigg Vigra skule. [source](https://doffin.no/notices/2024-114288)  
  **Predicted** If a buyer in Norway publishes a call for temporary premises for a named building, expect a separate call from the same buyer for the design, renovation, demolition, extension or replacement of that building within 365 days (the later call is a different procedure and not itself a temporary-premises call). Window closes 2025-10-08.  
  **Happened** 2024-10-31, 23 days later: Giske kommune, Nye Vigra Skule, totalentreprise.. [doffin:2024-115571](https://doffin.no/notices/2024-115571)
- **Saw** 2025-03-01: Asker kommune, Sætre ungdomsskole: Midlertidig Sætre ungdomsskole - entreprise. [source](https://doffin.no/notices/2025-103160)  
  **Predicted** If a buyer in Norway publishes a call for temporary premises for a named building, expect a separate call from the same buyer for the design, renovation, demolition, extension or replacement of that building within 365 days (the later call is a different procedure and not itself a temporary-premises call). Window closes 2026-03-01.  
  **Happened** 2025-11-13, 257 days later: Asker kommune, Demontering av gamle Sætre ungdomsskole. [doffin:2025-116807](https://doffin.no/notices/2025-116807)
- **Saw** 2025-10-16: Inderøy kommune, Sakshaug skole: (25266) Midlertidig Sakshaug skole, totalentreprise. [source](https://doffin.no/notices/2025-114914)  
  **Predicted** If a buyer in Norway publishes a call for temporary premises for a named building, expect a separate call from the same buyer for the design, renovation, demolition, extension or replacement of that building within 365 days (the later call is a different procedure and not itself a temporary-premises call). Window closes 2026-10-16.  
  **Happened** 2025-10-28, 12 days later: Inderøy kommune, (25273) Utbygging og rehabilitering Sakshaug skole, totalentreprise. [v:doffin:NO:2025-115596](https://doffin.no/en/Notice/Details/2025-115596) (in Viran's dataset)

Signals with no tender (false alarms): 2023-02-01 Kristiansund kommune; 2023-08-14 Lillehammer Kommune; 2024-05-24 Bergen kommune.
Tenders with no signal (misses): [doffin:2026-118461](https://doffin.no/notices/2026-118461) 2026-11-28; [doffin:2026-118381](https://doffin.no/notices/2026-118381) 2026-11-27; [doffin:2026-118405](https://doffin.no/notices/2026-118405) 2026-11-27.

## Earlier claim
- {"where": "wave 4, replication of w4sa-fi-temp-premises-then-works outside Finland", "n_signals": null, "hit_rate": null, "median_lead_days": null, "baseline": null, "verdict": null, "text": "new in wave 4"}

Corpus: 4,720,359 notices (2,120,847 calls), 2023-01-02 to 2026-11-28; plus lab/corpus_extra/w4sa-no-doffin-notices-no-temp.jsonl (64582 tenders). Thresholds: lab/bench.py, top of file.
