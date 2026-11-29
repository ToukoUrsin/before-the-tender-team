# DEAD: The bid deadline of a running tender is moved back a second time

**Idea.** A tender whose deadline is pushed back twice is in trouble, so it may be cancelled and called again.
**Rule.** If a buyer moves the bid deadline of a running call back for the second time, expect a NEW call (a different procedure) from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED change notices (eForms): the second time the deadline for receipt of tenders of a procedure is moved to a later day

**Verdict: DEAD.** not ahead of the tender: 58% of linked signals have the tender on or before the signal or in the same procedure

| | |
|---|---|
| Signals | 6000 in the file, 6000 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 16%: 944 of 6000 (95% interval 15% to 17%) |
| Baseline 1: same organisations, random days away from the signal's own window | 7.6% (organisation level; after the signal: 16%; n=6000) |
| Baseline 2: matched organisations without the signal | 0.4% (6624 control organisations) |
| Same organisations, same length of time just before the signal | 16% |
| Lift over random days | 2.06 (95% interval 1.85 to 2.29) |
| Lift over matched organisations | 35.91 (95% interval 24.42 to 52.82) |
| Lead time (signal to tender) | median 41.0 days; middle half 12.0 to 95.2; 57% at least 30 days ahead (n=944) |
| Real tenders in scope | 414833; caught 4818 (1.2%); missed 410015 |
| Of those in Viran's dataset | 3525 in scope, 26 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 6000 | 11% (684) | 0.7% (2809 of 414833) | 2.16 |
| balanced | 180 | 6000 | 16% (944) | 1.2% (4818 of 414833) | 2.06 |
| wide | 365 | 4546 | 21% (934) | 1.8% (7380 of 414833) | 1.85 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 6000 scoreable signals (need 30)
- PASS **hit rate**: 16%, 95% interval 15% to 17% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.06 (95% interval 1.85 to 2.29) over a baseline of 7.6%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 35.91 (95% interval 24.42 to 52.82) over a baseline of 0.4%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- FAIL **signal really ahead of the tender**: 58% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 41.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-10-16: before 16% (657 of 4208), after 16% (287 of 1792)

## Leakage
- Signals with any linked tender: 3133. Tender on or before the signal (and none after): 0. Same procedure as the signal: 2409. Share not ahead: 58%.
- Hits inside 7 days: 154 (16%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 6000.

## Out of time
- cut 2025-10-16: before 16% (657 of 4208), after 16% (287 of 1792). Holds.

## Organisations
- 3487 organisations in the signals, 3487 found as buyers in the corpus (3487 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-03-07: Bundesamt für Bauwesen und Raumordnung, in
Vertretung der Stiftung Preußischer Kulturbesitz, Second deadline extension of the running call: Staatliche Museen zu Berlin - Pergamonmuseum - Wandvitrinen  - Vergabe 3043/2023. [source](https://ted.europa.eu/en/notice/-/detail/141504-2024)  
  **Predicted** If a buyer moves the bid deadline of a running call back for the second time, expect a NEW call (a different procedure) from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days. Window closes 2024-09-03.  
  **Happened** 2024-03-19, 12 days later: Bundesamt für Bauwesen und Raumordnung, in
Vertretung der Stiftung Preußischer Kulturbesitz, Staatliche Museen zu Berlin - Pergamonmuseum - Sonderbauten Ebene 20 (ISL/VAM)  - Vergabe 36/2024. [ted:165358-2024](https://ted.europa.eu/en/notice/-/detail/165358-2024)
- **Saw** 2024-03-07: Municipiul Cluj-Napoca, Second deadline extension of the running call: Servicii de dirigentie de santier la obiectivul de investitii Renovare energetică ”ȘCOALA GIMNAZIALĂ LIVIU REBREANU”,  Aleea Retezat nr.4, Cluj-Napoca. [source](https://ted.europa.eu/en/notice/-/detail/140938-2024)  
  **Predicted** If a buyer moves the bid deadline of a running call back for the second time, expect a NEW call (a different procedure) from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days. Window closes 2024-09-03.  
  **Happened** 2024-03-11, 4 days later: Municipiul Cluj-Napoca, Servicii de dirigentie de santier la obiectivul -Renovare energetică SCOALA GIMNAZIALA CONSTANTIN BRANCUSI. [ted:146085-2024](https://ted.europa.eu/en/notice/-/detail/146085-2024)
- **Saw** 2024-05-07: Voltra S.A. - Pełnomocnik Zamawiających, Second deadline extension of the running call: Kompleksowa dostawa paliwa gazowego - Gazowa Grupa Zakupowa 41/2024 Voltra. [source](https://ted.europa.eu/en/notice/-/detail/268516-2024)  
  **Predicted** If a buyer moves the bid deadline of a running call back for the second time, expect a NEW call (a different procedure) from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days. Window closes 2024-11-03.  
  **Happened** 2024-06-17, 41 days later: Voltra S.A. - Pełnomocnik Zamawiających, Kompleksowa dostawa paliwa gazowego - Gazowa Grupa Zakupowa 42/2024 Voltra. [ted:357211-2024](https://ted.europa.eu/en/notice/-/detail/357211-2024)
- **Saw** 2025-11-27: Zakład Ubezpieczeń Społecznych, Second deadline extension of the running call: Rozwój posiadanego przez Zamawiającego systemu do obsługi raportów statystycznych, opartego na 10 bezterminowych licencjach oprogramowania SAP Business Objects . [source](https://ted.europa.eu/en/notice/-/detail/788908-2025)  
  **Predicted** If a buyer moves the bid deadline of a running call back for the second time, expect a NEW call (a different procedure) from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days. Window closes 2026-05-26.  
  **Happened** 2026-04-16, 140 days later: Zakład Ubezpieczeń Społecznych, Rozbudowa systemu monitorowania sieci wraz ze wsparciem.. [ted:258612-2026](https://ted.europa.eu/en/notice/-/detail/258612-2026)
- **Saw** 2026-04-17: ОБЩИНА БУРГАС, Second deadline extension of the running call: „Определяне на изпълнител за строителство, основен ремонт, рехабилитация (вкл. проектиране) и текущо поддържане на улиците в обособен подрайон 4 „Център“ на тер. [source](https://ted.europa.eu/en/notice/-/detail/262501-2026)  
  **Predicted** If a buyer moves the bid deadline of a running call back for the second time, expect a NEW call (a different procedure) from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days. Window closes 2026-10-14.  
  **Happened** 2026-07-21, 95 days later: ОБЩИНА БУРГАС, „Определяне на изпълнител за строителство, основен ремонт, рехабилитация (вкл. проектиране) и текущо поддържане на улиците, общинските пътища и техните съоръжения в Обособен подрайон (ОП) 9 „Освобождение“ на територията на община Бургас“. [ted:503054-2026](https://ted.europa.eu/en/notice/-/detail/503054-2026)

Signals with no tender (false alarms): 2024-01-03 Uniwersytecki Szpital Kliniczny w Poznaniu; 2024-12-02 KLINIČKI BOLNIČKI CENTAR SPLIT; 2025-09-18 Lesy České republiky, s.p..
Tenders with no signal (misses): [ted:824547-2026](https://ted.europa.eu/en/notice/-/detail/824547-2026) 2026-11-27; [ted:824560-2026](https://ted.europa.eu/en/notice/-/detail/824560-2026) 2026-11-27; [ted:824566-2026](https://ted.europa.eu/en/notice/-/detail/824566-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
