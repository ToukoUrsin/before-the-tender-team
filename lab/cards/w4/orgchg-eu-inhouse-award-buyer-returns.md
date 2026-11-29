# DEAD: A service is handed in-house: when does the buyer come back to market for it?

**Idea.** An in-house award takes a service off the market for a while; in-house deals are short, so the same buyer comes back with a real tender in the same service class one to two years later.
**Rule.** If a buyer publishes an in-house direct award on TED, expect a call for tenders from the same buyer in the same CPV class (first 4 digits) within 730 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED direct-award notices whose justification is an in-house award (Art. 12 Directive 2014/24; Poland: art. 214 ust. 1 pkt 11-14 Pzp)

**Verdict: DEAD.** no better than the same organisations on a random day: lift 0.98, interval 0.81 to 1.19, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 867 in the file, 563 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 27%: 153 of 563 (95% interval 24% to 31%) |
| Baseline 1: same organisations, random days away from the signal's own window | 28% (organisation level; after the signal: 27%; n=562) |
| Baseline 2: matched organisations without the signal | 29% (748 control organisations) |
| Same organisations, same length of time just before the signal | 30% |
| Lift over random days | 0.98 (95% interval 0.81 to 1.19) |
| Lift over matched organisations | 0.95 (95% interval 0.78 to 1.14) |
| Lead time (signal to tender) | median 243.0 days; middle half 92.0 to 307.0; 90% at least 30 days ahead (n=153) |
| Real tenders in scope | 25402; caught 696 (2.7%); missed 24706 |
| Of those in Viran's dataset | 181 in scope, 3 caught |

## What to tune: how long we wait for the buyer's own call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 623 | 23% (144) | 2.3% (587 of 25402) | 1.01 |
| balanced | 540 | 563 | 27% (153) | 2.7% (696 of 25402) | 0.98 |
| wide | 730 | 413 | 30% (124) | 3.2% (810 of 25402) | 1.01 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 563 scoreable signals (need 30)
- PASS **hit rate**: 27%, 95% interval 24% to 31% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.98 (95% interval 0.81 to 1.19) over a baseline of 28%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 0.95 (95% interval 0.78 to 1.14) over a baseline of 29%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 243.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-10-28: before 24% (95 of 395), after 35% (58 of 168)

## Leakage
- Signals with any linked tender: 269. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 4 (2.6%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 867.

## Out of time
- cut 2024-10-28: before 24% (95 of 395), after 35% (58 of 168). Holds.

## Organisations
- 372 organisations in the signals, 372 found as buyers in the corpus (188 exact name, 0 by name inside name, 0 by key words, 184 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-01-13: Gmina Chełmek, In-house award to Miejski Zakład Gospodarki Komunalnej W Chełmek Spółka z o.o.: Odbiór, transport i zagospodarowanie odpadów komunalnych pochodzących z nieruchomości zamieszkałych Gminy Chełmek wraz z organizacją i prowadzeniem punktu selek. [source](https://ted.europa.eu/en/notice/-/detail/20312-2023)  
  **Predicted** If a buyer publishes an in-house direct award on TED, expect a call for tenders from the same buyer in the same CPV class (first 4 digits) within 730 days. Window closes 2024-07-06.  
  **Happened** 2023-09-13, 243 days later: Gmina Chełmek, Urząd Miejski w Chełmku, Zagospodarowanie odpadów komunalnych pochodzących z nieruchomości zamieszkałych z terenu Gminy Chełmek w instalacji komunalnej w roku 2024. [ted:551943-2023](https://ted.europa.eu/en/notice/-/detail/551943-2023)
- **Saw** 2023-06-21: Pohjois-Pohjanmaan hyvinvointialue, In-house award to 2M-IT Oy: Etähoivajärjestelmä Pohjois-Pohjnmaan hyvinvointialueen eri etähoivatarpeisiin.. [source](https://ted.europa.eu/en/notice/-/detail/369234-2023)  
  **Predicted** If a buyer publishes an in-house direct award on TED, expect a call for tenders from the same buyer in the same CPV class (first 4 digits) within 730 days. Window closes 2024-12-12.  
  **Happened** 2023-07-24, 33 days later: Pohjois-Pohjanmaan hyvinvointialue, Diagnostiset näytöt ja mittarit. [ted:448586-2023](https://ted.europa.eu/en/notice/-/detail/448586-2023)
- **Saw** 2023-07-11: Województwo Wielkopolskie z siedzibą Urzędu Marszałkowskiego Województwa Wielkopolskiego w Poznaniu, In-house award to "Szpitale Wielkopolski" Sp. z o.o.: Powierzenie Spółce Szpitale Wielkopolski Sp. z o.o., realizacji zadania publicznego na rzecz Województwa Wielkopolskiego obejmującego wykonanie usługi Operatora. [source](https://ted.europa.eu/en/notice/-/detail/417632-2023)  
  **Predicted** If a buyer publishes an in-house direct award on TED, expect a call for tenders from the same buyer in the same CPV class (first 4 digits) within 730 days. Window closes 2025-01-01.  
  **Happened** 2024-09-24, 441 days later: Województwo Wielkopolskie z siedzibą Urzędu Marszałkowskiego Województwa Wielkopolskiego w Poznaniu, Zapewnienie aktualizacji, wsparcia i serwisu koniecznego dla prawidłowego działania oprogramowania urządzeń bezpieczeństwa stanowiących część Systemu EDM.. [ted:573227-2024](https://ted.europa.eu/en/notice/-/detail/573227-2024)
- **Saw** 2024-12-19: Gmina Ustrzyki Dolne, In-house award to Gospodarka Odpadami Ustrzyki Dolne SP. z o. o.: Odbiór odpadów komunalnych od właścicieli nieruchomości, na których zamieszkują mieszkańcy położonych na obszarze Gminy Ustrzyki Dolne. [source](https://ted.europa.eu/en/notice/-/detail/778325-2024)  
  **Predicted** If a buyer publishes an in-house direct award on TED, expect a call for tenders from the same buyer in the same CPV class (first 4 digits) within 730 days. Window closes 2026-06-12.  
  **Happened** 2025-10-22, 307 days later: Gmina Ustrzyki Dolne, Zagospodarowanie niesegregowanych (zmieszanych) odpadów komunalnych z terenu Gminy Ustrzyki Dolne. [ted:697497-2025](https://ted.europa.eu/en/notice/-/detail/697497-2025)
- **Saw** 2025-06-04: Gmina Koronowo, In-house award to Zakład Gospodarki Komunalnej i Mieszkaniowej w Koronowie Sp. z o.o.: Odbiór zmieszanych i selektywnie zbieranych odpadów od właścicieli nieruchomości na których zamieszkują mieszkańcy z terenu Gminy Koronowo w okresie od 1.07.202. [source](https://ted.europa.eu/en/notice/-/detail/361626-2025)  
  **Predicted** If a buyer publishes an in-house direct award on TED, expect a call for tenders from the same buyer in the same CPV class (first 4 digits) within 730 days. Window closes 2026-11-26.  
  **Happened** 2025-09-04, 92 days later: Gmina Koronowo, Przetransportowanie i zagospodarowanie odpadów zebranych selektywnie w 2026 roku – 9 części.. [ted:576292-2025](https://ted.europa.eu/en/notice/-/detail/576292-2025)

Signals with no tender (false alarms): 2023-01-09 Kopalnia Soli "Wieliczka" Spółka Akcyjna; 2023-08-14 Miasto Bielsko-Biała Urząd Miejski w Bielsku-Białej; 2024-07-08 SURF B.V..
Tenders with no signal (misses): [ted:824644-2026](https://ted.europa.eu/en/notice/-/detail/824644-2026) 2026-11-27; [ted:824647-2026](https://ted.europa.eu/en/notice/-/detail/824647-2026) 2026-11-27; [ted:824677-2026](https://ted.europa.eu/en/notice/-/detail/824677-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
