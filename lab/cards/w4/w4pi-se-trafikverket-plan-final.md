# PARTIAL: SE: Trafikverket road or rail plan, step "confirmed" (project news, archived)

**Idea.** When Trafikverket tells in its project news that a road plan or railway plan reaches the step where the plan is confirmed or gains legal force (fastställd, laga kraft), a Trafikverket works call for tenders naming the same stretch follows.
**Rule.** If Trafikverket announces that a road or railway plan reaches the step where the plan is confirmed or gains legal force (fastställd, laga kraft), expect a Trafikverket works call for tenders naming the same stretch within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Trafikverket project news pages as kept by the Internet Archive (Wayback Machine index), open, no key

**Verdict: PARTIAL.** fails: complete signal list (only signals already matched to a tender: no hit rate can be computed); fails: enough signals (13 scoreable signals (need 30)); fails: hit rate (23%, 95% interval 8.2% to 50% (lower end must reach 10%); not a hit rate, the list holds only signals someone already matched); fails: beats the same organisations on random days (lift 0.96 (95% interval 0.28 to 3.27) over a baseline of 29%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 7.00 (95% interval 0.40 to 123.35) over a baseline of 0%; need 1.5 with the lower end above 1.2); fails: signal dates are public dates (5 of 25 dates are estimates and the file does not say how late the real public day can be (limit 10%)); fails: holds after the cut date (cut 2023-12-05: before 33% (3 of 9), after 0% (0 of 4); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 25 in the file, 13 can be scored (window closed, source link present, inside the corpus) **matched pairs only: no hit rate** |
| A matching tender followed | 23%: 3 of 13 (95% interval 8.2% to 50%) |
| Baseline 1: same organisations, random days away from the signal's own window | 29% (organisation level; after the signal: 27%; n=11) |
| Baseline 2: matched organisations without the signal | 0% (5 control organisations) |
| Same organisations, same length of time just before the signal | 0% |
| Lift over random days | 0.96 (95% interval 0.28 to 3.27) |
| Lift over matched organisations | 7.00 (95% interval 0.40 to 123.35) |
| Lead time (signal to tender) | median 79.0 days; middle half 78.0 to 95.5; 100% at least 30 days ahead (n=3) |
| Real tenders in scope | 918; caught 4 (0.4%); missed 914 |
| Of those in Viran's dataset | 2 in scope, 0 caught |

## What to tune: how long we wait for the works tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 23 | 13% (3) | 0.3% (3 of 918) | 1.43 |
| balanced | 730 | 13 | 23% (3) | 0.4% (4 of 918) | 0.96 |
| wide | 1095 | 8 | 38% (3) | 0.7% (6 of 918) | n/a |

## Checks
- FAIL **complete signal list**: only signals already matched to a tender: no hit rate can be computed
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 13 scoreable signals (need 30)
- FAIL **hit rate**: 23%, 95% interval 8.2% to 50% (lower end must reach 10%); not a hit rate, the list holds only signals someone already matched
- FAIL **beats the same organisations on random days**: lift 0.96 (95% interval 0.28 to 3.27) over a baseline of 29%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 7.00 (95% interval 0.40 to 123.35) over a baseline of 0%; need 1.5 with the lower end above 1.2
- FAIL **signal dates are public dates**: 5 of 25 dates are estimates and the file does not say how late the real public day can be (limit 10%)
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 79.0 days (need 30)
- FAIL **holds after the cut date**: cut 2023-12-05: before 33% (3 of 9), after 0% (0 of 4); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 8. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 5. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-12-05: before 33% (3 of 9), after 0% (0 of 4); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 1 organisations in the signals, 1 found as buyers in the corpus (1 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-05-21: Trafikverket, final: Väg 562, Njurunda–Sundsvall, ombyggnad - Vägplanen för sträckan Nolby - Sundsvalls resecentrum har vunnit laga kraft (SE-0110). [source](https://web.archive.org/web/20210802091113/https://www.trafikverket.se/nara-dig/Vasternorrland/vi-bygger-och-forbattrar/vag-562-njurunda-sundsvall-ombyggnad/Nyheter/2021/vagplanen-for-strackan-nolby---sundsvalls-resecentrum-har-vunnit-laga-kraft)  
  **Predicted** If Trafikverket announces that a road or railway plan reaches the step where the plan is confirmed or gains legal force (fastställd, laga kraft), expect a Trafikverket works call for tenders naming the same stretch within 730 days. Window closes 2023-05-21.  
  **Happened** 2021-09-10, 112 days later: Trafikverket, Väg 562 (gamla E4:an) delen Nolby-Sundsvalls resecentrum inklusive nytt industrispår från Sundsvall c till södra kajen . #6886. [ted:455513-2021](https://ted.europa.eu/en/notice/-/detail/455513-2021)
- **Saw** 2021-09-14: Trafikverket, final: E22, Förbifart Söderköping - Vägplanen är nu fastställd för E22 Förbifart Söderköping (SE-0050). [source](https://web.archive.org/web/20211022184528/https://www.trafikverket.se/nara-dig/ostergotland/vi-bygger-och-forbattrar/E22-forbi-Soderkoping/nyheter-forbifart-soderkoping/2021/vagplanen-ar-nu-faststalld-for-e22-forbifart-soderkoping)  
  **Predicted** If Trafikverket announces that a road or railway plan reaches the step where the plan is confirmed or gains legal force (fastställd, laga kraft), expect a Trafikverket works call for tenders naming the same stretch within 730 days. Window closes 2023-09-14.  
  **Happened** 2021-11-30, 77 days later: Trafikverket, Produktion E22 Förbifart Söderköping. [ted:610175-2021](https://ted.europa.eu/en/notice/-/detail/610175-2021)
- **Saw** 2023-12-05: Trafikverket, final: Östra infarten Nyköping - Vägplanen för Östra infarten har vunnit laga kraft (SE-0154). [source](https://web.archive.org/web/20240222142429/https://www.trafikverket.se/vara-projekt/projekt-i-sodermanlands-lan/ostra-infarten-nykoping-kapacitets--och-trafiksakerhetshojande-atgarder/nyheter/2023-12/vagplanen-for-ostra-infarten-har-vunnit-laga-kraft)  
  **Predicted** If Trafikverket announces that a road or railway plan reaches the step where the plan is confirmed or gains legal force (fastställd, laga kraft), expect a Trafikverket works call for tenders naming the same stretch within 730 days. Window closes 2025-12-04.  
  **Happened** 2024-02-22, 79 days later: Trafikverket Myndighet, Östra infarten nyköping. [ted:111901-2024](https://ted.europa.eu/en/notice/-/detail/111901-2024)

Signals with no tender (false alarms): 2021-03-15 Trafikverket (SE-0068); 2022-03-25 Trafikverket (SE-0183); 2023-12-08 Trafikverket (SE-0186).
Tenders with no signal (misses): [ted:826421-2026](https://ted.europa.eu/en/notice/-/detail/826421-2026) 2026-11-27; [ted:827772-2026](https://ted.europa.eu/en/notice/-/detail/827772-2026) 2026-11-27; [ted:827827-2026](https://ted.europa.eu/en/notice/-/detail/827827-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
