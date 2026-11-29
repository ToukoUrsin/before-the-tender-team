# DEAD: Waste or transport handed in-house: the in-house company buys vehicles, fuel and containers

**Idea.** A municipal company that gets waste collection or bus services in-house needs trucks, buses, fuel and bins.
**Rule.** If a buyer publishes an in-house direct award for waste or transport services on TED, expect a call for vehicles, fuel, machinery or containers (CPV 34, 09, 42, 43, 44) from the in-house company within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TED direct-award notices whose justification is an in-house award (Art. 12 Directive 2014/24; Poland: art. 214 ust. 1 pkt 11-14 Pzp)

**Verdict: DEAD.** no better than the same organisations on a random day: lift 1.05, interval 0.97 to 1.13, a lift of 1.5 is ruled out; these organisations publish such a tender anyway: 79% of random days are followed by one inside the window, so the best possible lift is 1.26 and the measured one is 1.05

| | |
|---|---|
| Signals | 476 in the file, 294 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 83%: 244 of 294 (95% interval 78% to 87%) |
| Baseline 1: same organisations, random days away from the signal's own window | 79% (organisation level; after the signal: 83%; n=294) |
| Baseline 2: matched organisations without the signal | 74% (352 control organisations) |
| Same organisations, same length of time just before the signal | 79% |
| Lift over random days | 1.05 (95% interval 0.97 to 1.13) |
| Lift over matched organisations | 1.12 (95% interval 1.03 to 1.22) |
| Lead time (signal to tender) | median 49.0 days; middle half 14.0 to 110.8; 63% at least 30 days ahead (n=244) |
| Real tenders in scope | 2323; caught 1326 (57%); missed 997 |
| Of those in Viran's dataset | 11 in scope, 7 caught |

## What to tune: how long we wait for the vehicle or fuel call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 383 | 75% (287) | 36% (846 of 2323) | 1.10 |
| balanced | 365 | 294 | 83% (244) | 57% (1326 of 2323) | 1.05 |
| wide | 540 | 272 | 86% (234) | 63% (1466 of 2323) | 1.04 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 294 scoreable signals (need 30)
- PASS **hit rate**: 83%, 95% interval 78% to 87% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.05 (95% interval 0.97 to 1.13) over a baseline of 79%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.12 (95% interval 1.03 to 1.22) over a baseline of 74%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 49.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-12-09: before 82% (169 of 206), after 85% (75 of 88)

## Leakage
- Signals with any linked tender: 346. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 32 (13%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 476.

## Out of time
- cut 2024-12-09: before 82% (169 of 206), after 85% (75 of 88). Holds.

## Organisations
- 263 organisations in the signals, 227 found as buyers in the corpus (98 exact name, 34 by name inside name, 9 by key words, 86 by national id); 36 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-01-10: Przedsiębiorstwo Usług Komunalnych w Chojnie Sp. z o.o., In-house award by Gmina Chojna: Świadczenie usługi odbioru i transportu odpadów komunalnych powstających na terenach nieruchomości zamieszkałych gminy Chojna oraz zagospodarowanie tych odpadów. [source](https://ted.europa.eu/en/notice/-/detail/16610-2023)  
  **Predicted** If a buyer publishes an in-house direct award for waste or transport services on TED, expect a call for vehicles, fuel, machinery or containers (CPV 34, 09, 42, 43, 44) from the in-house company within 365 days. Window closes 2024-01-10.  
  **Happened** 2023-08-04, 206 days later: Powiat Gryficki, Gryficka Grupa Zakupowa. Dostawa energii elektrycznej w okresie od 01.01.2024r. do 31.12.2024r.. [ted:471707-2023](https://ted.europa.eu/en/notice/-/detail/471707-2023)
- **Saw** 2023-01-17: ZGKiM w Malborku Sp. z o.o., In-house award by MIASTO MALBORK: Utrzymanie czystości i porządku na terenie miasta, utrzymanie miejskich terenów rekreacyjnych i urządzeń sportowych oraz utrzymanie zieleni gminnej i zadrzewień. [source](https://ted.europa.eu/en/notice/-/detail/31256-2023)  
  **Predicted** If a buyer publishes an in-house direct award for waste or transport services on TED, expect a call for vehicles, fuel, machinery or containers (CPV 34, 09, 42, 43, 44) from the in-house company within 365 days. Window closes 2024-01-17.  
  **Happened** 2023-03-07, 49 days later: Zakład Gospodarki Komunalnej i Mieszkaniowej w Malborku Sp. z o.o., Sukcesywna sprzedaż paliw płynnych.. [ted:139020-2023](https://ted.europa.eu/en/notice/-/detail/139020-2023)
- **Saw** 2023-04-07: Miejskie Przedsiębiorstwo Gospodarki Komunalnej Sp. z o.o., In-house award by Gmina Miasto Darłowo: Odbiór odpadów komunalnych z nieruchomości zamieszkałych i nieruchomości w części zamieszkałych i w części niezamieszkałych na terenie miasta Darłowo w 2023 rok. [source](https://ted.europa.eu/en/notice/-/detail/210196-2023)  
  **Predicted** If a buyer publishes an in-house direct award for waste or transport services on TED, expect a call for vehicles, fuel, machinery or containers (CPV 34, 09, 42, 43, 44) from the in-house company within 365 days. Window closes 2024-04-06.  
  **Happened** 2023-04-21, 14 days later: Miejski Zakład Komunikacji Spółka z ograniczoną odpowiedzialnością w Koszalinie, Dostawa paliw ciekłych i gazu. [ted:234713-2023](https://ted.europa.eu/en/notice/-/detail/234713-2023)
- **Saw** 2025-01-08: Zakład Gospodarki Odpadami w Ziębicach Sp. z o.o. - oferent, In-house award by Gmina Ziębice: Nazwa postępowania: ŚWIADCZENIE USŁUG ZWIĄZANYCH Z ODBIOREM I ZAGOSPODAROWANIEM ODPADÓW KOMUNALNYCH OD WŁAŚCICIELI NIERUCHOMOŚCI ZAMIESZKAŁYCH, NA KTÓRYCH POWST. [source](https://ted.europa.eu/en/notice/-/detail/10574-2025)  
  **Predicted** If a buyer publishes an in-house direct award for waste or transport services on TED, expect a call for vehicles, fuel, machinery or containers (CPV 34, 09, 42, 43, 44) from the in-house company within 365 days. Window closes 2026-01-08.  
  **Happened** 2025-01-13, 5 days later: Zakład Gospodarki Odpadami Komunalnymi Spółka z ograniczoną odpowiedzialnością, Najem długoterminowy fabrycznie nowej ładowarki teleskopowej. [ted:20705-2025](https://ted.europa.eu/en/notice/-/detail/20705-2025)
- **Saw** 2025-11-12: Elbląskie Przedsiębiorstwo Gospodarki Komunalnej Sp. z o.o., In-house award by Gmina - Miasto Elbląg: „Zimowe utrzymanie dróg i gruntów Gminy Miasto Elbląg”. [source](https://ted.europa.eu/en/notice/-/detail/750782-2025)  
  **Predicted** If a buyer publishes an in-house direct award for waste or transport services on TED, expect a call for vehicles, fuel, machinery or containers (CPV 34, 09, 42, 43, 44) from the in-house company within 365 days. Window closes 2026-11-12.  
  **Happened** 2026-03-02, 110 days later: Przedsiębiorstwo Gospodarki Komunalnej Sp. z o.o., Dostawa 3 specjalistycznych, fabrycznie nowych pojazdów do zbierania odpadów komunalnych, w tym jednego z napędem elektrycznym. [ted:144932-2026](https://ted.europa.eu/en/notice/-/detail/144932-2026)

Signals with no tender (false alarms): 2023-01-18 Przedsiębiorstwo Komunalne "Gniewkowo" Sp. z o.o.; 2023-11-27 Gminna Spółka Komunalna Bierkom Sp. z o.o.; 2024-06-10 Zakład Usług Komunalnych w Chmielniku Sp. z o.o..
Tenders with no signal (misses): [ted:820563-2026](https://ted.europa.eu/en/notice/-/detail/820563-2026) 2026-11-26; [ted:822596-2026](https://ted.europa.eu/en/notice/-/detail/822596-2026) 2026-11-26; [ted:822945-2026](https://ted.europa.eu/en/notice/-/detail/822945-2026) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
