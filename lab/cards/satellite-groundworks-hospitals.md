# PARTIAL: Groundworks for a new hospital seen in Sentinel-2 images

**Idea.** When satellite images show the ground being cleared for a new hospital, the imaging tenders for it follow about two and a half years later.
**Rule.** If Sentinel-2 shows groundworks starting on a hospital plot, expect the owner's competition notices for imaging equipment (CPV 3311) 730 to 1,100 days later.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Sentinel-2 L2A scenes over hand-picked hospital building sites (Element84 STAC API)

**Verdict: PARTIAL.** fails: complete signal list (only signals already matched to a tender: no hit rate can be computed); fails: enough signals (2 scoreable signals (need 30)); fails: hit rate (100%, 95% interval 34% to 100% (lower end must reach 10%); not a hit rate, the list holds only signals someone already matched); fails: beats the same organisations on random days (lift 1.00 (95% interval 0.49 to 2.05) over a baseline of 100%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 1.19 (95% interval 0.49 to 2.92) over a baseline of 80%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2021-08-14: before 100% (1 of 1), after 100% (1 of 1); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 4 in the file, 2 can be scored (window closed, source link present, inside the corpus) **matched pairs only: no hit rate** |
| A matching tender followed | 100%: 2 of 2 (95% interval 34% to 100%) |
| Baseline 1: same organisations, random days away from the signal's own window | 100% (organisation level; after the signal: 100%; n=2) |
| Baseline 2: matched organisations without the signal | 80% (11 control organisations) |
| Same organisations, same length of time just before the signal | 100% |
| Lift over random days | 1.00 (95% interval 0.49 to 2.05) |
| Lift over matched organisations | 1.19 (95% interval 0.49 to 2.92) |
| Lead time (signal to tender) | median 885.5 days; middle half 830.2 to 940.8; 100% at least 30 days ahead (n=2) |
| Real tenders in scope | 91; caught 25 (27%); missed 66 |
| Of those in Viran's dataset | 17 in scope, 10 caught |

## What to tune: how late after groundworks we still count
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 950 | 2 | 50% (1) | 16% (15 of 91) | 0.66 |
| balanced | 1100 | 2 | 100% (2) | 27% (25 of 91) | 1.00 |
| wide | 1800 | 1 | 100% (1) | 51% (46 of 91) | n/a |

## Checks
- FAIL **complete signal list**: only signals already matched to a tender: no hit rate can be computed
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 2 scoreable signals (need 30)
- FAIL **hit rate**: 100%, 95% interval 34% to 100% (lower end must reach 10%); not a hit rate, the list holds only signals someone already matched
- FAIL **beats the same organisations on random days**: lift 1.00 (95% interval 0.49 to 2.05) over a baseline of 100%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.19 (95% interval 0.49 to 2.92) over a baseline of 80%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 4 of 4 dates are estimates; scored 1 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 885.5 days (need 30)
- FAIL **holds after the cut date**: cut 2021-08-14: before 100% (1 of 1), after 100% (1 of 1); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 4. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 4. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2021-08-14: before 100% (1 of 1), after 100% (1 of 1); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 4 organisations in the signals, 4 found as buyers in the corpus (4 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-08-14: Kanta-Hämeen hyvinvointialue, Assi hospital, Hämeenlinna: forest cleared between scenes 2021-07-26 and 2021-08-13. [source](https://earth-search.aws.element84.com/v1/collections/sentinel-2-l2a)  
  **Predicted** If Sentinel-2 shows groundworks starting on a hospital plot, expect the owner's competition notices for imaging equipment (CPV 3311) 730 to 1,100 days later. Window closes 2024-08-18.  
  **Happened** 2023-09-28, 775 days later: Kanta-Hämeen hyvinvointialue, Ultraäänilaitteiden hankinta Kanta-Hämeen hyvinvointialueelle. [ted:583551-2023](https://ted.europa.eu/en/notice/-/detail/583551-2023)
- **Saw** 2023-06-19: Helsingin kaupunki, Laakso hospital, Helsinki: plot bare between scenes 2022-09-09 and 2023-06-18. [source](https://earth-search.aws.element84.com/v1/collections/sentinel-2-l2a)  
  **Predicted** If Sentinel-2 shows groundworks starting on a hospital plot, expect the owner's competition notices for imaging equipment (CPV 3311) 730 to 1,100 days later. Window closes 2026-06-23.  
  **Happened** 2026-03-11, 996 days later: HUS-yhtymä, Angiografialaitteistot (1+3 kpl) HUS Sydän- ja keuhkokeskukseen vuosille 2026-2030. [v:hilma:FI:43232_20260311](https://www.hankintailmoitukset.fi/fi/public/procedure/28800/enotice/43232/) (in Viran's dataset)
Tenders with no signal (misses): [ted:822025-2026](https://ted.europa.eu/en/notice/-/detail/822025-2026) 2026-11-26; [ted:808583-2026](https://ted.europa.eu/en/notice/-/detail/808583-2026) 2026-11-20; [ted:806577-2026](https://ted.europa.eu/en/notice/-/detail/806577-2026) 2026-11-19.

## Earlier claim
- {"where": "signals_summary.csv row satellite-construction; satellite-construction.md; AUDIT.md section 3 (Assi)", "n_signals": 4, "hit_rate": null, "median_lead_days": 862, "baseline": null, "verdict": "PARTIAL", "text": "groundworks rule fires on 4 of 4 vegetated sites; Assi imaging calls 838, 839, 885, 936 days after the bare-soil scene (n=1 hospital); rate cannot be measured; the published opening date predicts better"}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
