# PARTIAL: SE: Trafikverket road or rail plan, step "on display" (project news, archived)

**Idea.** When Trafikverket tells in its project news that a road plan or railway plan reaches the step where the plan is put on public display for review (granskning), a Trafikverket works call for tenders naming the same stretch follows.
**Rule.** If Trafikverket announces that a road or railway plan reaches the step where the plan is put on public display for review (granskning), expect a Trafikverket works call for tenders naming the same stretch within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Trafikverket project news pages as kept by the Internet Archive (Wayback Machine index), open, no key

**Verdict: PARTIAL.** fails: complete signal list (only signals already matched to a tender: no hit rate can be computed); fails: enough signals (17 scoreable signals (need 30)); fails: hit rate (18%, 95% interval 6.2% to 41% (lower end must reach 10%); not a hit rate, the list holds only signals someone already matched); fails: beats the same organisations on random days (lift 0.94 (95% interval 0.20 to 4.43) over a baseline of 18%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 7.00 (95% interval 0.39 to 125.99) over a baseline of 0%; need 1.5 with the lower end above 1.2); fails: signal dates are public dates (7 of 22 dates are estimates and the file does not say how late the real public day can be (limit 10%)); fails: holds after the cut date (cut 2023-06-02: before 17% (2 of 12), after 20% (1 of 5); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 22 in the file, 17 can be scored (window closed, source link present, inside the corpus) **matched pairs only: no hit rate** |
| A matching tender followed | 18%: 3 of 17 (95% interval 6.2% to 41%) |
| Baseline 1: same organisations, random days away from the signal's own window | 18% (organisation level; after the signal: 17%; n=12) |
| Baseline 2: matched organisations without the signal | 0% (5 control organisations) |
| Same organisations, same length of time just before the signal | 0% |
| Lift over random days | 0.94 (95% interval 0.20 to 4.43) |
| Lift over matched organisations | 7.00 (95% interval 0.39 to 125.99) |
| Lead time (signal to tender) | median 347.0 days; middle half 345.0 to 393.5; 100% at least 30 days ahead (n=3) |
| Real tenders in scope | 931; caught 3 (0.3%); missed 928 |
| Of those in Viran's dataset | 2 in scope, 0 caught |

## What to tune: how long we wait for the works tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 20 | 10% (2) | 0.2% (2 of 931) | 1.64 |
| balanced | 730 | 17 | 18% (3) | 0.3% (3 of 931) | 0.94 |
| wide | 1095 | 14 | 14% (2) | 0.4% (4 of 931) | n/a |

## Checks
- FAIL **complete signal list**: only signals already matched to a tender: no hit rate can be computed
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 17 scoreable signals (need 30)
- FAIL **hit rate**: 18%, 95% interval 6.2% to 41% (lower end must reach 10%); not a hit rate, the list holds only signals someone already matched
- FAIL **beats the same organisations on random days**: lift 0.94 (95% interval 0.20 to 4.43) over a baseline of 18%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 7.00 (95% interval 0.39 to 125.99) over a baseline of 0%; need 1.5 with the lower end above 1.2
- FAIL **signal dates are public dates**: 7 of 22 dates are estimates and the file does not say how late the real public day can be (limit 10%)
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 347.0 days (need 30)
- FAIL **holds after the cut date**: cut 2023-06-02: before 17% (2 of 12), after 20% (1 of 5); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 4. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 7. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-06-02: before 17% (2 of 12), after 20% (1 of 5); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 1 organisations in the signals, 1 found as buyers in the corpus (1 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-11-29: Trafikverket, display: Mälarbanan, Tomteboda–Kallhäll - Nu ställer vi ut järnvägsplanen Duvbo-Spånga på granskning (SE-0076). [source](https://web.archive.org/web/20211204164723/https://www.trafikverket.se/nara-dig/Stockholm/vi-bygger-och-forbattrar/Malarbanan-Tomteboda-Kallhall/nyheter-malarbanan-tomebodakallhall/2021-11/granskning-av-jarnvagsplanen-duvbo-spanga)  
  **Predicted** If Trafikverket announces that a road or railway plan reaches the step where the plan is put on public display for review (granskning), expect a Trafikverket works call for tenders naming the same stretch within 730 days. Window closes 2023-11-29.  
  **Happened** 2022-11-07, 343 days later: Trafikverket Myndighet, E9973 Duvbo-Spånga etapp 1 Mälarbanan. [ted:615553-2022](https://ted.europa.eu/en/notice/-/detail/615553-2022)
- **Saw** 2023-04-04: Trafikverket, display: Ostlänken, en ny dubbelspårig järnväg - Järnvägsplan Bibana Nyköping ute för granskning (SE-0197). [source](https://web.archive.org/web/20230528072601/https://www.trafikverket.se/vara-projekt/projekt-som-stracker-sig-over-flera-lan/nya-stambanor-mellan-stockholm-goteborg-och-malmo/ostlanken-en-ny-dubbelsparig-jarnvag/nyheter-for-ostlanken---forsta-steget-mot-nya-stambanor-i-sverige/2023/jarnvagsplan-bibana-nykoping-ute-for-granskning)  
  **Predicted** If Trafikverket announces that a road or railway plan reaches the step where the plan is put on public display for review (granskning), expect a Trafikverket works call for tenders naming the same stretch within 730 days. Window closes 2025-04-03.  
  **Happened** 2024-06-17, 440 days later: Trafikverket Myndighet, Entreprenad Nyköping Bibana. [ted:354742-2024](https://ted.europa.eu/en/notice/-/detail/354742-2024)
- **Saw** 2024-04-04: Trafikverket, display: Uppställningspår Pilekrogen - Järnvägsplanen för uppställningsspår Pilekrogen och depå Sandbäck är ute på granskning (SE-0181). [source](https://web.archive.org/web/20240519015710/https://www.trafikverket.se/vara-projekt/projekt-i-vastra-gotalands-lan/uppstallningsspar-pilekrogen/nyheter-for-projekt-xxx/jarnvagsplanen-for-pilekrogen-uppstallningsspar-ute-pa-granskning)  
  **Predicted** If Trafikverket announces that a road or railway plan reaches the step where the plan is put on public display for review (granskning), expect a Trafikverket works call for tenders naming the same stretch within 730 days. Window closes 2026-04-04.  
  **Happened** 2025-03-17, 347 days later: Trafikverket Myndighet, Göteborg och Västsverige Omloppsnära uppställningspår,PILEKROGEN, Produktion.. [ted:169726-2025](https://ted.europa.eu/en/notice/-/detail/169726-2025)

Signals with no tender (false alarms): 2021-01-24 Trafikverket (SE-0078); 2021-06-21 Trafikverket (SE-0021); 2023-05-02 Trafikverket (SE-0198).
Tenders with no signal (misses): [ted:826421-2026](https://ted.europa.eu/en/notice/-/detail/826421-2026) 2026-11-27; [ted:827772-2026](https://ted.europa.eu/en/notice/-/detail/827772-2026) 2026-11-27; [ted:827827-2026](https://ted.europa.eu/en/notice/-/detail/827827-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
