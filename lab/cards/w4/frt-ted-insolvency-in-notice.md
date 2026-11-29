# DEAD: A notice names the contractor's insolvency

**Idea.** When a modification or direct-award notice says the contractor is insolvent, the buyer has lost its supplier and must tender the rest.
**Rule.** If a modification or direct-award notice names the insolvency of the contractor, expect a new call from the same buyer for the same object within 365 days. The same object = the call's title, lots or description contain the two most distinctive words of the old contract's title, and it shares the CPV division.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED (Tenders Electronic Daily), all contract modification notices and direct-award notices 2023-01-02..2026-11-27 from the bulk packages, full-text classified in 24 languages

**Verdict: DEAD.** no better than the same organisations on a random day: lift 0.79, interval 0.52 to 1.22, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 307 in the file, 216 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 14%: 31 of 216 (95% interval 10% to 20%) |
| Baseline 1: same organisations, random days away from the signal's own window | 18% (organisation level; after the signal: 14%; n=216) |
| Baseline 2: matched organisations without the signal | 1.6% (871 control organisations) |
| Same organisations, same length of time just before the signal | 24% |
| Lift over random days | 0.79 (95% interval 0.52 to 1.22) |
| Lift over matched organisations | 8.08 (95% interval 2.87 to 22.74) |
| Lead time (signal to tender) | median 71.0 days; middle half 30.5 to 174.0; 74% at least 30 days ahead (n=31) |
| Real tenders in scope | 49412; caught 103 (0.2%); missed 49309 |
| Of those in Viran's dataset | 355 in scope, 0 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 264 | 9.8% (26) | 0.1% (57 of 49412) | 1.01 |
| balanced | 365 | 216 | 14% (31) | 0.2% (103 of 49412) | 0.79 |
| wide | 730 | 144 | 20% (29) | 0.3% (141 of 49412) | 0.53 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 216 scoreable signals (need 30)
- PASS **hit rate**: 14%, 95% interval 10% to 20% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.79 (95% interval 0.52 to 1.22) over a baseline of 18%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 8.08 (95% interval 2.87 to 22.74) over a baseline of 1.6%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 71.0 days (need 30)
- FAIL **holds after the cut date**: cut 2024-12-16: before 16% (24 of 152), after 11% (7 of 64)

## Leakage
- Signals with any linked tender: 48. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 3 (9.7%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 307.

## Out of time
- cut 2024-12-16: before 16% (24 of 152), after 11% (7 of 64). Does not hold.

## Organisations
- 238 organisations in the signals, 238 found as buyers in the corpus (115 exact name, 0 by name inside name, 0 by key words, 123 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-01-10: Wojskowy Instytut Medyczny, Notice names the insolvency of the contractor ("ogłoszeniu upadłości"): Dostawa środków antyseptycznych i dezynfekcyjnych oraz różnych wyrobów i produktów medycznych wraz z dzierżawą urządzeń. (14713-2023). [source](https://ted.europa.eu/en/notice/-/detail/14713-2023)  
  **Predicted** If a modification or direct-award notice names the insolvency of the contractor, expect a new call from the same buyer for the same object within 365 days. The same object = the call's title, lots or description contain the two most distinctive words of the old contract's title, and it shares the CPV division. Window closes 2024-01-10.  
  **Happened** 2023-01-20, 10 days later: Wojskowy Instytut Medyczny - Państwowy Instytut Badawczy, Dostawa wyrobów medycznych, soczewek kontaktowych, cewników, strzykawek, środków antyseptycznych i dezynfekcyjnych, kocy, opatrunków, soczewek śródocznych, wyrobów włókienniczych  oraz innych wyrobów.. [ted:39974-2023](https://ted.europa.eu/en/notice/-/detail/39974-2023)
- **Saw** 2023-01-23: Wojskowy Instytut Medyczny - Państwowy Instytut Badawczy, Notice names the insolvency of the contractor ("ogłoszeniu upadłości"): Dostawa zestawów medycznych, soczewek śródocznych, kaniul, cewników i drenów, artykułów do infuzji, igieł medycznych, strzykawek oraz innych urządzeń i produktó (44550-2023). [source](https://ted.europa.eu/en/notice/-/detail/44550-2023)  
  **Predicted** If a modification or direct-award notice names the insolvency of the contractor, expect a new call from the same buyer for the same object within 365 days. The same object = the call's title, lots or description contain the two most distinctive words of the old contract's title, and it shares the CPV division. Window closes 2024-01-23.  
  **Happened** 2023-04-04, 71 days later: Wojskowy Instytut Medyczny - Państwowy Instytut Badawczy, Dostawa zestawów medycznych, opatrunków, soczewek śródocznych, wyrobów włókienniczych, produktów z tworzyw sztucznych, odzieży medycznej oraz innych produktów i wyrobów medycznych (w tym ...).. [ted:200068-2023](https://ted.europa.eu/en/notice/-/detail/200068-2023)
- **Saw** 2023-03-03: Jätekukko Oy, Notice names the insolvency of the contractor ("konkurssiin"): Lajitteluasemien vastaanottopalvelu (129036-2023). [source](https://ted.europa.eu/en/notice/-/detail/129036-2023)  
  **Predicted** If a modification or direct-award notice names the insolvency of the contractor, expect a new call from the same buyer for the same object within 365 days. The same object = the call's title, lots or description contain the two most distinctive words of the old contract's title, and it shares the CPV division. Window closes 2024-03-02.  
  **Happened** 2023-03-29, 26 days later: Sansia Oy, Lajitteluasemien vastaanottopalvelu. [ted:188151-2023](https://ted.europa.eu/en/notice/-/detail/188151-2023)
- **Saw** 2024-11-18: Fővárosi Törvényszék, Notice names the insolvency of the contractor ("csődeljárás"): A Fővárosi Törvényszék szervezeti egységei elhelyezésére szolgáló épületek élőerős személy-, és vagyonvédelmi feladatai (699822-2024). [source](https://ted.europa.eu/en/notice/-/detail/699822-2024)  
  **Predicted** If a modification or direct-award notice names the insolvency of the contractor, expect a new call from the same buyer for the same object within 365 days. The same object = the call's title, lots or description contain the two most distinctive words of the old contract's title, and it shares the CPV division. Window closes 2025-11-18.  
  **Happened** 2025-04-28, 161 days later: Fővárosi Törvényszék, A Fővárosi Törvényszék szervezeti egységei elhelyezésére szolgáló épületek élőerős személy- és vagyonvédelmi feladatainak ellátása. [ted:270549-2025](https://ted.europa.eu/en/notice/-/detail/270549-2025)
- **Saw** 2025-08-06: Województwo Łódzkie – Zarząd Dróg Wojewódzkich w Łodzi, Notice names the insolvency of the contractor ("ogłoszeniu upadłości"): Wyk. dok. projek. – PB i PW wraz z uzys. decyzji o zezwoleniu na realizację inwestycji drog. dla zad. pn. „Rozbudowa drogi wojewódzkiej nr 450 na odcinku Mirków (516007-2025). [source](https://ted.europa.eu/en/notice/-/detail/516007-2025)  
  **Predicted** If a modification or direct-award notice names the insolvency of the contractor, expect a new call from the same buyer for the same object within 365 days. The same object = the call's title, lots or description contain the two most distinctive words of the old contract's title, and it shares the CPV division. Window closes 2026-08-06.  
  **Happened** 2026-04-13, 250 days later: Województwo Łódzkie - Zarząd Dróg Wojewódzkich w Łodzi, Rozbudowa drogi wojewódzkiej Nr 486 na odcinku Krzeczów - Szczyty w systemie „zaprojektuj i wybuduj”. [ted:249516-2026](https://ted.europa.eu/en/notice/-/detail/249516-2026)

Signals with no tender (false alarms): 2023-01-03 Bundesministerium für Wirtschaft und Klimaschutz (4171-2023); 2023-10-17 DB Station&Service AG (Bukr 11) (627399-2023); 2024-12-05 Ministerium für Wirtschaft, Industrie, Klimaschutz und Energie des Landes Nordrhein-Westfalen (742654-2024).
Tenders with no signal (misses): [ted:824640-2026](https://ted.europa.eu/en/notice/-/detail/824640-2026) 2026-11-27; [ted:824677-2026](https://ted.europa.eu/en/notice/-/detail/824677-2026) 2026-11-27; [ted:824733-2026](https://ted.europa.eu/en/notice/-/detail/824733-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
