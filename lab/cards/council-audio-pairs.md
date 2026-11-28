# PARTIAL: Finland: council audio, the 11 hand-kept pairs

**Idea.** Something said in a streamed council meeting comes before the buyer's tender.
**Rule.** If a Finnish council meeting mentions a coming purchase, expect a competition notice from the same body within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** YouTube captions of Finnish council meetings (hand-checked pairs)

**Verdict: PARTIAL.** fails: complete signal list (only signals already matched to a tender: no hit rate can be computed); fails: enough signals (8 scoreable signals (need 30)); fails: hit rate (100%, 95% interval 68% to 100% (lower end must reach 10%); not a hit rate, the list holds only signals someone already matched); fails: beats the same organisations on random days (lift 1.32 (95% interval 0.85 to 2.05) over a baseline of 74%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 1.05 (95% interval 0.80 to 1.37) over a baseline of 95%; need 1.5 with the lower end above 1.2); fails: lead time (median 3.0 days (need 30)); fails: holds after the cut date (cut 2025-04-08: before 100% (5 of 5), after 100% (3 of 3); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 11 in the file, 8 can be scored (window closed, source link present, inside the corpus) **matched pairs only: no hit rate** |
| A matching tender followed | 100%: 8 of 8 (95% interval 68% to 100%) |
| Baseline 1: same organisations, random days away from the signal's own window | 74% (organisation level; after the signal: 100%; n=8) |
| Baseline 2: matched organisations without the signal | 95% (10 control organisations) |
| Same organisations, same length of time just before the signal | 100% |
| Lift over random days | 1.32 (95% interval 0.85 to 2.05) |
| Lift over matched organisations | 1.05 (95% interval 0.80 to 1.37) |
| Lead time (signal to tender) | median 3.0 days; middle half 2.5 to 6.2; 0% at least 30 days ahead (n=8) |
| Real tenders in scope | 923; caught 560 (61%); missed 363 |
| Of those in Viran's dataset | 95 in scope, 65 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 120 | 10 | 100% (10) | 28% (258 of 923) | 1.33 |
| balanced | 365 | 8 | 100% (8) | 61% (560 of 923) | 1.32 |
| wide | 730 | 0 | n/a (0) | 66% (609 of 923) | n/a |

## Checks
- FAIL **complete signal list**: only signals already matched to a tender: no hit rate can be computed
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 8 scoreable signals (need 30)
- FAIL **hit rate**: 100%, 95% interval 68% to 100% (lower end must reach 10%); not a hit rate, the list holds only signals someone already matched
- FAIL **beats the same organisations on random days**: lift 1.32 (95% interval 0.85 to 2.05) over a baseline of 74%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.05 (95% interval 0.80 to 1.37) over a baseline of 95%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 3.0 days (need 30)
- FAIL **holds after the cut date**: cut 2025-04-08: before 100% (5 of 5), after 100% (3 of 3); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 11. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 6 (75%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-04-08: before 100% (5 of 5), after 100% (3 of 3); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 5 organisations in the signals, 5 found as buyers in the corpus (5 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-12-10: Etelä-Karjalan hyvinvointialue, Etelä-Karjala hva | object: Etelä-Karjalan pelastuslaitoksen nostolava-auton koritöiden hankinta. [source](https://www.youtube.com/watch?v=9_lsd5dXqSU&t=8053s)  
  **Predicted** If a Finnish council meeting mentions a coming purchase, expect a competition notice from the same body within 365 days. Window closes 2025-12-10.  
  **Happened** 2024-12-17, 7 days later: HUS-yhtymä, HENKILÖHYGIENIA. [ted:772370-2024](https://ted.europa.eu/en/notice/-/detail/772370-2024)
- **Saw** 2025-01-28: Etelä-Karjalan hyvinvointialue, Etelä-Karjala hva | object: Etelä-Karjalan hyvinvointialueen uusi Sote-keskus. [source](https://www.youtube.com/watch?v=Nm4sLWdcQcQ&t=1420s)  
  **Predicted** If a Finnish council meeting mentions a coming purchase, expect a competition notice from the same body within 365 days. Window closes 2026-01-28.  
  **Happened** 2025-01-29, 1 days later: HUS-yhtymä, Peritoneaalidialyysipaketit (uusi ilmoitus). [ted:62521-2025](https://ted.europa.eu/en/notice/-/detail/62521-2025)
- **Saw** 2025-03-04: Etelä-Karjalan hyvinvointialue, Etelä-Karjala hva | object: Henkilökohtainen apu. [source](https://www.youtube.com/watch?v=JjpJ-XLZTYY&t=3356s)  
  **Predicted** If a Finnish council meeting mentions a coming purchase, expect a competition notice from the same body within 365 days. Window closes 2026-03-04.  
  **Happened** 2025-03-05, 1 days later: HUS-yhtymä, Kompressiosukat, -hihat ja -vaatteet sekä pukemisen ja riisumisen apuvälineet. [ted:144226-2025](https://ted.europa.eu/en/notice/-/detail/144226-2025)
- **Saw** 2025-04-08: Etelä-Karjalan hyvinvointialue, Etelä-Karjala hva | object: Vammaisten henkilöiden asumispalvelut. [source](https://www.youtube.com/watch?v=o4KLiUF0gjs&t=1415s)  
  **Predicted** If a Finnish council meeting mentions a coming purchase, expect a competition notice from the same body within 365 days. Window closes 2026-04-08.  
  **Happened** 2025-04-14, 6 days later: HUS-yhtymä, Välinehuollon koneiden dynaaminen hankintajärjestelmä. [ted:239391-2025](https://ted.europa.eu/en/notice/-/detail/239391-2025)
- **Saw** 2025-09-09: Etelä-Karjalan hyvinvointialue, Etelä-Karjala hva | object: Uusi sote-keskushanke, Etelä-Karjalan hyvinvointialue. [source](https://www.youtube.com/watch?v=rkJOQux7kFY&t=1613s)  
  **Predicted** If a Finnish council meeting mentions a coming purchase, expect a competition notice from the same body within 365 days. Window closes 2026-09-09.  
  **Happened** 2025-09-12, 3 days later: Sansia Oy, Urologiset tarvikkeet 2. [ted:598197-2025](https://ted.europa.eu/en/notice/-/detail/598197-2025)
Tenders with no signal (misses): [ted:824333-2026](https://ted.europa.eu/en/notice/-/detail/824333-2026) 2026-11-26; [ted:812889-2026](https://ted.europa.eu/en/notice/-/detail/812889-2026) 2026-11-23; [ted:813738-2026](https://ted.europa.eu/en/notice/-/detail/813738-2026) 2026-11-23.

## Earlier claim
- {"where": "signals_summary.csv row council-audio; WRITEUP.md section 3", "n_signals": null, "hit_rate": null, "median_lead_days": null, "baseline": null, "verdict": "PARTIAL", "text": "11 pairs in the proof table, lead 3 to 230 days; agenda items 'tarjouspyynnön hyväksyminen' followed by a TED notice in 3-8 days (4 of 4)"}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
