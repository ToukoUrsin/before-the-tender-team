# PARTIAL: Lithuania: 2023-2024 plan lines, energy (CPV 09, 31, 65)

**Idea.** Lithuanian buyers must publish each planned purchase in the national system before the year starts and when the plan changes; each line names the object, CPV, planned start and procedure.
**Rule.** If a Lithuanian buyer publishes a plan line for energy (CPV 09, 31, 65), expect a TED contract notice from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Lithuania CVP IS planned procurement list (Planuojami pirkimai), plan years 2023 and 2024, international and simplified purchases

**Verdict: PARTIAL.** fails: hit rate (8.7%, 95% interval 7.5% to 10% (lower end must reach 10%))

| | |
|---|---|
| Signals | 2399 in the file, 1988 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 8.7%: 173 of 1988 (95% interval 7.5% to 10%) |
| Baseline 1: same organisations, random days away from the signal's own window | 3.7% (organisation level; after the signal: 8.7%; n=1988) |
| Baseline 2: matched organisations without the signal | 0.2% (24 control organisations) |
| Same organisations, same length of time just before the signal | 3.4% |
| Lift over random days | 2.36 (95% interval 1.81 to 3.08) |
| Lift over matched organisations | 31.55 (95% interval 13.53 to 73.56) |
| Lead time (signal to tender) | median 47.0 days; middle half 11.0 to 99.0; 60% at least 30 days ahead (n=173) |
| Real tenders in scope | 968; caught 201 (21%); missed 767 |
| Of those in Viran's dataset | 12 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 1988 | 7.4% (147) | 17% (166 of 968) | 3.33 |
| balanced | 365 | 1988 | 8.7% (173) | 21% (201 of 968) | 2.36 |
| wide | 540 | 1988 | 10% (199) | 25% (246 of 968) | 2.14 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1988 scoreable signals (need 30)
- FAIL **hit rate**: 8.7%, 95% interval 7.5% to 10% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.36 (95% interval 1.81 to 3.08) over a baseline of 3.7%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 31.55 (95% interval 13.53 to 73.56) over a baseline of 0.2%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 47.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-02-26: before 8.7% (121 of 1394), after 8.8% (52 of 594)

## Leakage
- Signals with any linked tender: 211. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 29 (17%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-02-26: before 8.7% (121 of 1394), after 8.8% (52 of 594). Holds.

## Organisations
- 577 organisations in the signals, 387 found as buyers in the corpus (52 exact name, 4 by name inside name, 25 by key words, 306 by national id); 190 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-01-13: Valstybės įmonė Valstybinių miškų urėdija, Transmisinės alyvos | CPV 09211500 | planned start: 2023-I ketv. - 2023-I ketv. | Atviras konkursas | value  (240916). [source](https://cvpp.eviesiejipirkimai.lt/PlannedProcurement/Details/240916?type=1)  
  **Predicted** If a Lithuanian buyer publishes a plan line for energy (CPV 09, 31, 65), expect a TED contract notice from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2024-01-13.  
  **Happened** 2023-08-16, 215 days later: Valstybės įmonė Valstybinių miškų urėdija, Variklinių ir transmisinių alyvų, bei konsitensinių tepalų pirkimas. [ted:497732-2023](https://ted.europa.eu/en/notice/-/detail/497732-2023)
- **Saw** 2023-06-16: VĮ Turto bankas, PASTATŲ INŽINERINIŲ SISTEMŲ AUTOMATIZAVIMO ĮRANGOS ĮRENGIMO IR INŽINERINIŲ SISTEMŲ STEBĖSENOS PASLAUGOS | CPV 31710000 45315000 71314300 | planned start: 2023-III ketv. - 2023-III ketv. | Atviras konkursas | value 800 000 (281261). [source](https://cvpp.eviesiejipirkimai.lt/PlannedProcurement/Details/281261?type=1)  
  **Predicted** If a Lithuanian buyer publishes a plan line for energy (CPV 09, 31, 65), expect a TED contract notice from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2024-06-15.  
  **Happened** 2023-06-21, 5 days later: VĮ Turto bankas, VP-851 Pastatų inžinerinių sistemų automatizavimo įranga, įrengimas ir inžinerinių sistemų stebėsena. [ted:370731-2023](https://ted.europa.eu/en/notice/-/detail/370731-2023)
- **Saw** 2024-01-18: Valstybės įmonė Ignalinos atominė elektrinė, Apsaugos sistemos atsarginių dalių pirkimas | CPV 31711100 | planned start: 2024-III ketv. - 2024-III ketv. | Atviras konkursas | value  (303437). [source](https://cvpp.eviesiejipirkimai.lt/PlannedProcurement/Details/303437?type=1)  
  **Predicted** If a Lithuanian buyer publishes a plan line for energy (CPV 09, 31, 65), expect a TED contract notice from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2025-01-17.  
  **Happened** 2024-04-26, 99 days later: Valstybės įmonė Ignalinos atominė elektrinė, Apsaugos sistemos atsarginių dalių pirkimas. [ted:250159-2024](https://ted.europa.eu/en/notice/-/detail/250159-2024)
- **Saw** 2024-02-29: Lietuvos sveikatos mokslų universiteto ligoninė Kauno klinikos, Apšvietimo įranga ir elektros šviestuvai | CPV 31500000 | planned start: 2024-I ketv. - 2024-IV ketv. | Atviras konkursas | value 123 966,94 (316912). [source](https://cvpp.eviesiejipirkimai.lt/PlannedProcurement/Details/316912?type=1)  
  **Predicted** If a Lithuanian buyer publishes a plan line for energy (CPV 09, 31, 65), expect a TED contract notice from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2025-02-28.  
  **Happened** 2024-04-16, 47 days later: Lietuvos sveikatos mokslų universiteto ligoninė Kauno klinikos, Apšvietimo įranga ir elektros šviestuvai. [ted:222664-2024](https://ted.europa.eu/en/notice/-/detail/222664-2024)
- **Saw** 2024-10-03: VšĮ Vilniaus universiteto ligoninė Santaros klinikos, Nenutrūkstamo maitinimo šaltinis (8230) | CPV 31154000 | planned start: 2024-IV ketv. - 2024-IV ketv. | Atviras konkursas | value 38028,92 (294567). [source](https://cvpp.eviesiejipirkimai.lt/PlannedProcurement/Details/294567?type=1)  
  **Predicted** If a Lithuanian buyer publishes a plan line for energy (CPV 09, 31, 65), expect a TED contract notice from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2025-10-03.  
  **Happened** 2024-10-14, 11 days later: VšĮ Vilniaus universiteto ligoninė Santaros klinikos, Nenutrūkstamojo maitinimo šaltinių su montavimo darbais pirkimas. [ted:620129-2024](https://ted.europa.eu/en/notice/-/detail/620129-2024)

Signals with no tender (false alarms): 2022-12-29 Uždaroji akcinė bendrovė "Plungės šilumos tinklai" (234502); 2023-03-15 KLAIPĖDOS PAULIAUS LINDENAU MOKYMO CENTRAS (270494); 2024-02-15 Viešoji įstaiga "Lazdijų rajono savivaldybės sveikatos centras" (313062).
Tenders with no signal (misses): [ted:825164-2026](https://ted.europa.eu/en/notice/-/detail/825164-2026) 2026-11-27; [ted:825437-2026](https://ted.europa.eu/en/notice/-/detail/825437-2026) 2026-11-27; [ted:826730-2026](https://ted.europa.eu/en/notice/-/detail/826730-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
