# PARTIAL: Germany: cities over 50,000 after the heat planning law took effect (1 Jan 2024)

**Idea.** The heat-plan tenders came in the year the law took effect, not in the year before the deadline: a city without a heat-plan tender when the law starts tenders within 12 months.
**Rule.** If a German city over 50,000 inhabitants has no heat-plan call when the Wärmeplanungsgesetz takes effect on 1 Jan 2024, expect its call for municipal heat planning within 366 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Wärmeplanungsgesetz (in force 1 Jan 2024) § 4 + Destatis city list

**Verdict: PARTIAL.** fails: hit rate (9.3%, 95% interval 5.8% to 15% (lower end must reach 10%)); fails: holds after the cut date (cut 2024-01-01: before 9.3% (16 of 172), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 178 in the file, 172 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 9.3%: 16 of 172 (95% interval 5.8% to 15%) |
| Baseline 1: same organisations, random days away from the signal's own window | 0.4% (organisation level; after the signal: 9.3%; n=172) |
| Baseline 2: matched organisations without the signal | 1.3% (13 control organisations) |
| Same organisations, same length of time just before the signal | 0.6% |
| Lift over random days | 13.08 (95% interval 2.17 to 79.03) |
| Lift over matched organisations | 6.11 (95% interval 1.72 to 21.75) |
| Lead time (signal to tender) | median 192.5 days; middle half 132.8 to 252.0; 100% at least 30 days ahead (n=16) |
| Real tenders in scope | 23; caught 19 (83%); missed 4 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long after the law took effect we wait
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 183 | 172 | 3.5% (6) | 30% (7 of 23) | 4.02 |
| balanced | 366 | 172 | 9.3% (16) | 83% (19 of 23) | 13.08 |
| wide | 731 | 172 | 9.9% (17) | 96% (22 of 23) | 12.38 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 172 scoreable signals (need 30)
- FAIL **hit rate**: 9.3%, 95% interval 5.8% to 15% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 13.08 (95% interval 2.17 to 79.03) over a baseline of 0.4%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 6.11 (95% interval 1.72 to 21.75) over a baseline of 1.3%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 192.5 days (need 30)
- FAIL **holds after the cut date**: cut 2024-01-01: before 9.3% (16 of 172), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 18. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-01-01: before 9.3% (16 of 172), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 178 organisations in the signals, 172 found as buyers in the corpus (167 exact name, 5 by name inside name, 0 by key words, 0 by national id); 6 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-01-01: Stadt Münster, City with 308,258 inhabitants; Wärmeplanungsgesetz in force 1 Jan 2024, heat plan due 30 Jun 2026; no heat-plan call found before 2024. [source](https://www.gesetze-im-internet.de/wpg/__4.html)  
  **Predicted** If a German city over 50,000 inhabitants has no heat-plan call when the Wärmeplanungsgesetz takes effect on 1 Jan 2024, expect its call for municipal heat planning within 366 days. Window closes 2025-01-01.  
  **Happened** 2024-07-08, 189 days later: Stadt Münster, Erstellung einer kommunalen Wärmeplanung (kWP) / Energienutzungsplanung (ENP) für die Stadt Münster. [ted:406145-2024](https://ted.europa.eu/en/notice/-/detail/406145-2024)
- **Saw** 2024-01-01: Stadt Marburg, City with 73,544 inhabitants; Wärmeplanungsgesetz in force 1 Jan 2024, heat plan due 30 Jun 2028; no heat-plan call found before 2024. [source](https://www.gesetze-im-internet.de/wpg/__4.html)  
  **Predicted** If a German city over 50,000 inhabitants has no heat-plan call when the Wärmeplanungsgesetz takes effect on 1 Jan 2024, expect its call for municipal heat planning within 366 days. Window closes 2025-01-01.  
  **Happened** 2024-04-15, 105 days later: Magistrat der Universitätsstadt Marburg, Kommunale Wärmeplanung der Universitätsstadt Marburg. [ted:221645-2024](https://ted.europa.eu/en/notice/-/detail/221645-2024)
- **Saw** 2024-01-01: Stadt Bottrop, City with 118,535 inhabitants; Wärmeplanungsgesetz in force 1 Jan 2024, heat plan due 30 Jun 2026; no heat-plan call found before 2024. [source](https://www.gesetze-im-internet.de/wpg/__4.html)  
  **Predicted** If a German city over 50,000 inhabitants has no heat-plan call when the Wärmeplanungsgesetz takes effect on 1 Jan 2024, expect its call for municipal heat planning within 366 days. Window closes 2025-01-01.  
  **Happened** 2024-09-09, 252 days later: Stadt Gelsenkirchen, Gemeinsamer Wärmeplan für Bottrop, Gelsenkirchen und Gladbeck, 45875 Gelsenkirchen. [ted:541128-2024](https://ted.europa.eu/en/notice/-/detail/541128-2024)
- **Saw** 2024-01-01: Stadt Zwickau, City with 87,410 inhabitants; Wärmeplanungsgesetz in force 1 Jan 2024, heat plan due 30 Jun 2028; no heat-plan call found before 2024. [source](https://www.gesetze-im-internet.de/wpg/__4.html)  
  **Predicted** If a German city over 50,000 inhabitants has no heat-plan call when the Wärmeplanungsgesetz takes effect on 1 Jan 2024, expect its call for municipal heat planning within 366 days. Window closes 2025-01-01.  
  **Happened** 2024-03-20, 79 days later: Stadtverwaltung Zwickau, Umweltbüro, Kommunale Wärmeplanung Zwickau. [ted:167569-2024](https://ted.europa.eu/en/notice/-/detail/167569-2024)
- **Saw** 2024-01-01: Stadt Saarbrücken, City with 182,971 inhabitants; Wärmeplanungsgesetz in force 1 Jan 2024, heat plan due 30 Jun 2026; no heat-plan call found before 2024. [source](https://www.gesetze-im-internet.de/wpg/__4.html)  
  **Predicted** If a German city over 50,000 inhabitants has no heat-plan call when the Wärmeplanungsgesetz takes effect on 1 Jan 2024, expect its call for municipal heat planning within 366 days. Window closes 2025-01-01.  
  **Happened** 2024-09-30, 273 days later: Landeshauptstadt Saarbrücken, Amt für Klima- und Umweltschutz, Erstellung einer Kommunalen Wärmeplanung für die Landeshauptstadt Saarbrücken. [ted:585071-2024](https://ted.europa.eu/en/notice/-/detail/585071-2024)

Signals with no tender (false alarms): 2024-01-01 Stadt Berlin; 2024-01-01 Stadt Remscheid; 2024-01-01 Stadt Fulda.
Tenders with no signal (misses): [ted:564560-2026](https://ted.europa.eu/en/notice/-/detail/564560-2026) 2026-08-14; [ted:539584-2025](https://ted.europa.eu/en/notice/-/detail/539584-2025) 2025-08-19; [ted:303262-2025](https://ted.europa.eu/en/notice/-/detail/303262-2025) 2025-05-13.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
