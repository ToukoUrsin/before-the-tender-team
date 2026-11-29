# PARTIAL: Poland, test months February to April 2025: BZP contract performance notice says a WORKS contract was not performed or was ended early

**Idea.** Test on three fresh months of the works-only reading found in January 2025: a works contract that was not performed, or was dissolved, withdrawn from or terminated, leaves a building job unfinished; the buyer calls a new works tender.
**Rule.** If a BZP contract performance notice says a works contract was not performed or was ended early, expect a new BZP contract notice from the same buyer whose title shares the two rarest words of the old title within 180 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** Biuletyn Zamówień Publicznych, ogłoszenie o wykonaniu umowy (open API ezamowienia.gov.pl/mo-board/api/v1/notice, NoticeType=ContractPerformingNotice)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 5.67 (95% interval 1.18 to 27.23) over a baseline of 7.7%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 73 in the file, 73 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 30%: 22 of 73 (95% interval 21% to 41%) |
| Baseline 1: same organisations, random days away from the signal's own window | 7.7% (organisation level; after the signal: 62%; n=13) |
| Baseline 2: matched organisations without the signal | 0% (249 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | 5.67 (95% interval 1.18 to 27.23) |
| Lift over matched organisations | 45.00 (95% interval 2.78 to 728.19) |
| Lead time (signal to tender) | median 42.5 days; middle half 16.2 to 101.0; 59% at least 30 days ahead (n=22) |
| Real tenders in scope | 7295; caught 40 (0.5%); missed 7255 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 73 | 22% (16) | 0.3% (25 of 7295) | 2.01 |
| balanced | 180 | 73 | 30% (22) | 0.5% (40 of 7295) | 5.67 |
| wide | 365 | 20 | 55% (11) | 0.8% (60 of 7295) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 73 scoreable signals (need 30)
- PASS **hit rate**: 30%, 95% interval 21% to 41% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 5.67 (95% interval 1.18 to 27.23) over a baseline of 7.7%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 45.00 (95% interval 2.78 to 728.19) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 42.5 days (need 30)
- PASS **holds after the cut date**: cut 2025-03-31: before 33% (17 of 51), after 23% (5 of 22)

## Leakage
- Signals with any linked tender: 24. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 4 (18%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-03-31: before 33% (17 of 51), after 23% (5 of 22). Holds.

## Organisations
- 61 organisations in the signals, 61 found as buyers in the corpus (23 exact name, 1 by name inside name, 0 by key words, 37 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-02-12: GMINA ANDRYCHÓW, not performed: withdrawal: „Prace konserwacyjne przy kapliczce domkowej pw. Matki Boskiej w Rzykach na osiedlu Za Kościołem” (2025/BZP 00100030/01). [source](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08dd4b36-6be0-e1fc-8f1b-b600017c3039)  
  **Predicted** If a BZP contract performance notice says a works contract was not performed or was ended early, expect a new BZP contract notice from the same buyer whose title shares the two rarest words of the old title within 180 days. Window closes 2025-08-11.  
  **Happened** 2025-03-26, 42 days later: GMINA ANDRYCHÓW, „Prace konserwacyjne przy kapliczce domkowej pw. Matki Boskiej w Rzykach na osiedlu Za Kościołem”. [bzp:2025/BZP 00163448/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08dd6c57-9734-70f3-8f1b-b600017dbb70)
- **Saw** 2025-02-18: Uniwersyteckie Centrum Kliniczne im. prof. K.Gibińskiego Śląskiego Uniwersytetu Medycznego w Katowicach, not performed: Projekt i adaptacja pomieszczeń na potrzeby Pracowni Badań Translacyjnych w Okulistyce wraz z modernizacja ciągów komunikacyjnych (2025/BZP 00108312/01). [source](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08dd4fec-7433-1d8c-8f1b-b600017c64a3)  
  **Predicted** If a BZP contract performance notice says a works contract was not performed or was ended early, expect a new BZP contract notice from the same buyer whose title shares the two rarest words of the old title within 180 days. Window closes 2025-08-17.  
  **Happened** 2025-03-05, 15 days later: Uniwersyteckie Centrum Kliniczne im. prof. K.Gibińskiego Śląskiego Uniwersytetu Medycznego w Katowicach, Projekt i adaptacja pomieszczeń na potrzeby pracowni Badań Translacyjnych w Okulistyce wraz z modernizacja ciągów komunikacyjnych. [bzp:2025/BZP 00132363/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08dd5bd7-507a-1127-8f1b-b600017cf8d2)
- **Saw** 2025-02-18: Gmina Głogów, not performed: Budowa Punktu Selektywnego Zbierania Odpadów Komunalnych wraz z infrastrukturą w miejscowości Ruszowice (2025/BZP 00108296/01). [source](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08dd4feb-7732-e9a7-8f1b-b600017c6485)  
  **Predicted** If a BZP contract performance notice says a works contract was not performed or was ended early, expect a new BZP contract notice from the same buyer whose title shares the two rarest words of the old title within 180 days. Window closes 2025-08-17.  
  **Happened** 2025-05-15, 86 days later: Gmina Głogów, Budowa Punktu Selektywnego Zbierania Odpadów Komunalnych wraz z infrastrukturą w miejscowości Ruszowice. [bzp:2025/BZP 00232874/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08dd93a1-6081-f5bf-eaaa-350001a45b76)
- **Saw** 2025-02-20: ZAMEK KRÓLEWSKI NA WAWELU - PAŃSTWOWE ZBIORY SZTUKI, not performed: „REMONT DWORU W STRYSZOWIE” (2025/BZP 00113834/01). [source](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08dd51af-b1a9-9d46-8f1b-b600017c8595)  
  **Predicted** If a BZP contract performance notice says a works contract was not performed or was ended early, expect a new BZP contract notice from the same buyer whose title shares the two rarest words of the old title within 180 days. Window closes 2025-08-19.  
  **Happened** 2025-02-24, 4 days later: ZAMEK KRÓLEWSKI NA WAWELU - PAŃSTWOWE ZBIORY SZTUKI, „Remont Dworu w Stryszowie – dokończenie robót rozpoczętych w roku 2024.”. [bzp:2025/BZP 00118244/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08dd5500-2e50-5ad9-8f1b-b600017ca141)
- **Saw** 2025-03-26: Miasto Stołeczne Warszawa, not performed: Opracowanie kompletnej dokumentacji projektowej, wykonanie robót budowlanych w ramach zadania pn. Odbudowa i naprawa elementów małej architektury w Parku im. Rydza – Śmigłego na Powiślu (2025/BZP 00163967/01). [source](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08dd6c66-21d4-f845-8f1b-b600017dbdda)  
  **Predicted** If a BZP contract performance notice says a works contract was not performed or was ended early, expect a new BZP contract notice from the same buyer whose title shares the two rarest words of the old title within 180 days. Window closes 2025-09-22.  
  **Happened** 2025-07-30, 126 days later: Miasto Stołeczne Warszawa, Wykonanie wszelkich robót budowlanych i prac w związku z realizacją projektu z Budżetu Obywatelskiego nr 138 „Odbudowa i naprawa elementów małej architektury w Parku im. Rydza Śmigłego na Powiślu”.. [bzp:2025/BZP 00352746/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08ddcf4c-4d19-b6b9-e769-360001c6dbbb)

Signals with no tender (false alarms): 2025-02-04 Zarząd Dróg Miejskich w Legnicy (2025/BZP 00086638/01); 2025-03-05 Gmina Jaworze (2025/BZP 00133120/01); 2025-04-04 Gmina Tuszów Narodowy (2025/BZP 00176355/01).
Tenders with no signal (misses): [ted:137981-2026](https://ted.europa.eu/en/notice/-/detail/137981-2026) 2026-02-27; [ted:138080-2026](https://ted.europa.eu/en/notice/-/detail/138080-2026) 2026-02-27; [ted:138158-2026](https://ted.europa.eu/en/notice/-/detail/138158-2026) 2026-02-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-02 to 2026-02-27; plus lab/corpus_extra/w4frt-pl-bzp-contract-notices-2m.jsonl (17623 tenders). Thresholds: lab/bench.py, top of file.
