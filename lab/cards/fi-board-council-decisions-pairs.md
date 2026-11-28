# PARTIAL: Finland: a board or council decides to tender (4 named cases)

**Idea.** A municipal board or council decision to start a procurement is public in the minutes before the notice appears.
**Rule.** If a Finnish board or council decides to start a procurement, expect the buyer's competition notice within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Finnish municipal and wellbeing-county meeting minutes (hand-found cases in signals/measured.md)

**Verdict: PARTIAL.** fails: complete signal list (only signals already matched to a tender: no hit rate can be computed); fails: enough signals (4 scoreable signals (need 30)); fails: hit rate (100%, 95% interval 51% to 100% (lower end must reach 10%); not a hit rate, the list holds only signals someone already matched); fails: beats the same organisations on random days (lift 1.05 (95% interval 0.66 to 1.68) over a baseline of 94%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 1.00 (95% interval 0.66 to 1.51) over a baseline of 100%; need 1.5 with the lower end above 1.2); fails: lead time (median 5.5 days (need 30)); fails: holds after the cut date (cut 2025-06-17: before 100% (3 of 3), after 100% (1 of 1); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 4 in the file, 4 can be scored (window closed, source link present, inside the corpus) **matched pairs only: no hit rate** |
| A matching tender followed | 100%: 4 of 4 (95% interval 51% to 100%) |
| Baseline 1: same organisations, random days away from the signal's own window | 94% (organisation level; after the signal: 100%; n=4) |
| Baseline 2: matched organisations without the signal | 100% (20 control organisations) |
| Same organisations, same length of time just before the signal | 100% |
| Lift over random days | 1.05 (95% interval 0.66 to 1.68) |
| Lift over matched organisations | 1.00 (95% interval 0.66 to 1.51) |
| Lead time (signal to tender) | median 5.5 days; middle half 2.5 to 8.8; 0% at least 30 days ahead (n=4) |
| Real tenders in scope | 942; caught 380 (40%); missed 562 |
| Of those in Viran's dataset | 41 in scope, 18 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 60 | 4 | 100% (4) | 7.9% (74 of 942) | 1.09 |
| balanced | 365 | 4 | 100% (4) | 40% (380 of 942) | 1.05 |
| wide | 730 | 1 | 100% (1) | 66% (626 of 942) | 1.00 |

## Checks
- FAIL **complete signal list**: only signals already matched to a tender: no hit rate can be computed
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 4 scoreable signals (need 30)
- FAIL **hit rate**: 100%, 95% interval 51% to 100% (lower end must reach 10%); not a hit rate, the list holds only signals someone already matched
- FAIL **beats the same organisations on random days**: lift 1.05 (95% interval 0.66 to 1.68) over a baseline of 94%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.00 (95% interval 0.66 to 1.51) over a baseline of 100%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 5.5 days (need 30)
- FAIL **holds after the cut date**: cut 2025-06-17: before 100% (3 of 3), after 100% (1 of 1); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 4. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 2 (50%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-06-17: before 100% (3 of 3), after 100% (1 of 1); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 4 organisations in the signals, 4 found as buyers in the corpus (4 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-04-08: Hyvinkään kaupunki, Hyvinkää board item 79 (2024-04-08) | object: Hangonsillan monitoimihalli. [source](/home/ubuntu/work/prompthack-viran/hackathon/signals/proof/signals/measured.md)  
  **Predicted** If a Finnish board or council decides to start a procurement, expect the buyer's competition notice within 365 days. Window closes 2025-04-08.  
  **Happened** 2024-04-16, 8 days later: Sarastia Oy, Päiväkotitekstiilien pesulapalvelut. [ted:224655-2024](https://ted.europa.eu/en/notice/-/detail/224655-2024)
- **Saw** 2025-03-12: Helsingin kaupunki, kaupunkiympäristön toimiala, Helsinki council item 60 (2025-03-12) | object: Töölön ala-aste, perusparannus ja uusi lisärakennus, projektinjohtourakka. [source](/home/ubuntu/work/prompthack-viran/hackathon/signals/proof/signals/measured.md)  
  **Predicted** If a Finnish board or council decides to start a procurement, expect the buyer's competition notice within 365 days. Window closes 2026-03-12.  
  **Happened** 2025-03-13, 1 days later: HUS-yhtymä, Keskiriskin painehaavapatjat. [ted:162946-2025](https://ted.europa.eu/en/notice/-/detail/162946-2025)
- **Saw** 2025-06-17: Keski-Uudenmaan hyvinvointialue, Keski-Uusimaa wellbeing county board item 159 (2025-06-17) | object: Hyvinkään ikääntyneiden asumispalveluyksikkö - rakennettavan vuokratilan hankinta. [source](/home/ubuntu/work/prompthack-viran/hackathon/signals/proof/signals/measured.md)  
  **Predicted** If a Finnish board or council decides to start a procurement, expect the buyer's competition notice within 365 days. Window closes 2026-06-17.  
  **Happened** 2025-06-20, 3 days later: Keski-Uudenmaan hyvinvointialue, Lastensuojeluyksikkönä käytettävän vuokratilan hankinta. [ted:400077-2025](https://ted.europa.eu/en/notice/-/detail/400077-2025)
- **Saw** 2025-11-03: Salon kaupunki, Salo board item 177 (2025-11-03) | object: Tupurin koulun ja päiväkodin peruskorjauksen hankinta. [source](/home/ubuntu/work/prompthack-viran/hackathon/signals/proof/signals/measured.md)  
  **Predicted** If a Finnish board or council decides to start a procurement, expect the buyer's competition notice within 365 days. Window closes 2026-11-03.  
  **Happened** 2025-11-14, 11 days later: Numera-Palvelut Oy, Liikunta- ja leikkivälineet sekä soittimet. [ted:754661-2025](https://ted.europa.eu/en/notice/-/detail/754661-2025)
Tenders with no signal (misses): [ted:825487-2026](https://ted.europa.eu/en/notice/-/detail/825487-2026) 2026-11-27; [ted:825932-2026](https://ted.europa.eu/en/notice/-/detail/825932-2026) 2026-11-27; [ted:827016-2026](https://ted.europa.eu/en/notice/-/detail/827016-2026) 2026-11-27.

## Earlier claim
- {"where": "signals/measured.md lines 106-109 and 'Decision citations in dataset documents'", "n_signals": 4, "hit_rate": null, "median_lead_days": null, "baseline": null, "verdict": "PARTIAL", "text": "4 named cases, lead 14, 26, 216 and 347 days; decision citations in dataset documents are thin: 15 of 606 Finnish procedures"}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
