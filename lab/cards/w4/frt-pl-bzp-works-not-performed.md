# PARTIAL: Poland: BZP contract performance notice says a WORKS contract was not performed or was ended early

**Idea.** The construction-only reading of the Polish performance notice: a works contract that was not performed, or was dissolved, withdrawn from or terminated, leaves a building job unfinished; the buyer calls a new works tender.
**Rule.** If a BZP contract performance notice says a works contract was not performed or was ended early, expect a new BZP contract notice from the same buyer whose title shares the two rarest words of the old title within 180 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** Biuletyn Zamówień Publicznych, ogłoszenie o wykonaniu umowy (open API ezamowienia.gov.pl/mo-board/api/v1/notice, NoticeType=ContractPerformingNotice)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 2.16 (95% interval 1.18 to 3.94) over a baseline of 21%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 52 in the file, 52 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 46%: 24 of 52 (95% interval 33% to 60%) |
| Baseline 1: same organisations, random days away from the signal's own window | 21% (organisation level; after the signal: 47%; n=49) |
| Baseline 2: matched organisations without the signal | 0% (203 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | 2.16 (95% interval 1.18 to 3.94) |
| Lift over matched organisations | 49.00 (95% interval 3.06 to 785.10) |
| Lead time (signal to tender) | median 66.0 days; middle half 35.8 to 114.8; 75% at least 30 days ahead (n=24) |
| Real tenders in scope | 6608; caught 50 (0.8%); missed 6558 |
| Of those in Viran's dataset | 1 in scope, 0 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 52 | 27% (14) | 0.4% (26 of 6608) | 1.41 |
| balanced | 180 | 52 | 46% (24) | 0.8% (50 of 6608) | 2.16 |
| wide | 365 | 52 | 52% (27) | 1.2% (78 of 6608) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 52 scoreable signals (need 30)
- PASS **hit rate**: 46%, 95% interval 33% to 60% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 2.16 (95% interval 1.18 to 3.94) over a baseline of 21%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 49.00 (95% interval 3.06 to 785.10) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 66.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-01-21: before 49% (18 of 37), after 40% (6 of 15)

## Leakage
- Signals with any linked tender: 27. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (4.2%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-01-21: before 49% (18 of 37), after 40% (6 of 15). Holds.

## Organisations
- 49 organisations in the signals, 49 found as buyers in the corpus (17 exact name, 0 by name inside name, 0 by key words, 32 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-01-15: ZARZĄD KOMUNALNYCH ZASOBÓW LOKALOWYCH SPÓŁKA Z OGRANICZONĄ ODPOWIEDZIALNOŚCIĄ, performed in part, ended early: withdrawal: Zaprojektowanie i wykonanie wymiany instalacji elektrycznych w budynkach komunalnych położonych w Poznaniu w podziale na 8 części. (2025/BZP 00034728/01). [source](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08dd354c-837f-1177-aa0d-d80001d45e4a)  
  **Predicted** If a BZP contract performance notice says a works contract was not performed or was ended early, expect a new BZP contract notice from the same buyer whose title shares the two rarest words of the old title within 180 days. Window closes 2025-07-14.  
  **Happened** 2025-01-28, 13 days later: ZARZĄD KOMUNALNYCH ZASOBÓW LOKALOWYCH SPÓŁKA Z OGRANICZONĄ ODPOWIEDZIALNOŚCIĄ, Świadczenie usług konserwacji, drobnych napraw i usuwania awarii w zakresie branży dekarskiej na terenie nieruchomości  ZKZL Sp. z o.o. w Poznaniu w podziale na 5 części. [ted:58603-2025](https://ted.europa.eu/en/notice/-/detail/58603-2025)
- **Saw** 2025-01-20: Gmina Nieporęt, not performed: Przebudowa ul. Cichej w Rembelszczyźnie – etap I (2025/BZP 00047433/01). [source](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08dd393c-cefc-522a-8f1b-b600017b14fa)  
  **Predicted** If a BZP contract performance notice says a works contract was not performed or was ended early, expect a new BZP contract notice from the same buyer whose title shares the two rarest words of the old title within 180 days. Window closes 2025-07-19.  
  **Happened** 2025-03-26, 65 days later: Gmina Nieporęt, Przebudowa ul. Cichej w Rembelszczyźnie – etap II. [bzp:2025/BZP 00163265/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08dd6c51-4abe-f995-8f1b-b600017dba94)
- **Saw** 2025-01-21: GMINA ANDRESPOL, not performed: Budowa świetlicy modułowej dla sołectwa Nowy Bedoń (2025/BZP 00050736/01). [source](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08dd39f8-ec7d-df64-8f1b-b600017b2648)  
  **Predicted** If a BZP contract performance notice says a works contract was not performed or was ended early, expect a new BZP contract notice from the same buyer whose title shares the two rarest words of the old title within 180 days. Window closes 2025-07-20.  
  **Happened** 2025-06-30, 160 days later: GMINA ANDRESPOL, Budowa świetlicy modułowej w sołectwie Nowy Bedoń. [bzp:2025/BZP 00299592/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08ddb7c3-211b-256d-e769-360001c59c22)
- **Saw** 2025-01-27: Gmina Miasto Szczecin - Zakład Usług Komunalnych, not performed: withdrawal: Zagospodarowanie terenu na cele rekreacyjno-wypoczynkowe w ramach inwestycji i wygranego projektu SBO 2022 - Nasz Ocean park wypoczynkowo-rekreacyjny  (Płonia - Śmierdnica - Jezierzyce) - etap I (2025/BZP 00065224/01). [source](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08dd3eb9-e45a-dc2f-8f1b-b600017b723e)  
  **Predicted** If a BZP contract performance notice says a works contract was not performed or was ended early, expect a new BZP contract notice from the same buyer whose title shares the two rarest words of the old title within 180 days. Window closes 2025-07-26.  
  **Happened** 2025-05-16, 109 days later: Gmina Miasto Szczecin - Zakład Usług Komunalnych, Zagospodarowanie terenu na cele rekreacyjno-wypoczynkowe w ramach inwestycji i wygranego projektu SBO 2022 - Nasz Ocean park wypoczynkowo-rekreacyjny  (Płonia - Śmierdnica - Jezierzyce) - etap I. [bzp:2025/BZP 00234190/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08dd9452-96aa-1f73-eaaa-350001a4646a)
- **Saw** 2025-01-29: Regionalny Ośrodek Psychiatrii Sądowej, not performed: withdrawal: „Dostosowanie obiektu do obowiązujących przepisów przeciwpożarowych na podstawie decyzji Państwowej Straży Pożarnej I etap” – II postępowanie (2025/BZP 00074478/01). [source](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08dd4066-2cb0-3f4f-8f1b-b600017ba0ee)  
  **Predicted** If a BZP contract performance notice says a works contract was not performed or was ended early, expect a new BZP contract notice from the same buyer whose title shares the two rarest words of the old title within 180 days. Window closes 2025-07-28.  
  **Happened** 2025-02-27, 29 days later: Regionalny Ośrodek Psychiatrii Sądowej, Przebudowa budynku z dostosowaniem do wymagań ppoż., w ramach zadania inwestycyjnego pn.: "Dostosowanie obiektu do obowiązujących przepisów ppoż na podstawie decyzji Państwowej Straży Pożarnej". [bzp:2025/BZP 00123425/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08dd571f-e14e-2729-8f1b-b600017cc2b0)

Signals with no tender (false alarms): 2025-01-03 GMINA WIDAWA (2025/BZP 00006856/01); 2025-01-10 GMINA KAMIENICA (2025/BZP 00021462/01); 2025-01-15 Gmina Kobylnica (2025/BZP 00037031/01).
Tenders with no signal (misses): [ted:138333-2026](https://ted.europa.eu/en/notice/-/detail/138333-2026) 2026-02-27; [ted:138471-2026](https://ted.europa.eu/en/notice/-/detail/138471-2026) 2026-02-27; [ted:138798-2026](https://ted.europa.eu/en/notice/-/detail/138798-2026) 2026-02-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-02 to 2026-02-27; plus lab/corpus_extra/w4frt-pl-bzp-contract-notices.jsonl (14953 tenders). Thresholds: lab/bench.py, top of file.
