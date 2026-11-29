# PARTIAL: Poland, national bulletin: cancelled because every price was over the budget

**Idea.** All bids came in above the money the buyer had set aside (art. 255 pkt 3 of the Polish procurement law); the buyer cancels and asks again.
**Rule.** If a BZP result notice cancels the whole procedure under art. 255 pkt 3 (price over budget), expect a new BZP contract notice from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** BZP result notices, legal basis art. 255 pkt 3

**Verdict: PARTIAL.** fails: lead time (median 10.0 days (need 30))

| | |
|---|---|
| Signals | 11763 in the file, 11762 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 57%: 6670 of 11762 (95% interval 56% to 58%) |
| Baseline 1: same organisations, random days away from the signal's own window | 19% (organisation level; after the signal: 57%; n=10996) |
| Baseline 2: matched organisations without the signal | 0.7% (958 control organisations) |
| Same organisations, same length of time just before the signal | 40% |
| Lift over random days | 2.95 (95% interval 2.83 to 3.08) |
| Lift over matched organisations | 81.65 (95% interval 65.74 to 101.40) |
| Lead time (signal to tender) | median 10.0 days; middle half 4.0 to 30.0; 25% at least 30 days ahead (n=6670) |
| Real tenders in scope | 287812; caught 9438 (3.3%); missed 278374 |
| Of those in Viran's dataset | 543 in scope, 7 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 11762 | 52% (6158) | 2.7% (7773 of 287812) | 4.34 |
| balanced | 180 | 11762 | 57% (6670) | 3.3% (9438 of 287812) | 2.95 |
| wide | 365 | 8159 | 63% (5115) | 4.1% (11764 of 287812) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 11762 scoreable signals (need 30)
- PASS **hit rate**: 57%, 95% interval 56% to 58% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.95 (95% interval 2.83 to 3.08) over a baseline of 19%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 81.65 (95% interval 65.74 to 101.40) over a baseline of 0.7%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 10.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-12-01: before 57% (4715 of 8246), after 56% (1955 of 3516)

## Leakage
- Signals with any linked tender: 7297. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 2537 (38%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-12-01: before 57% (4715 of 8246), after 56% (1955 of 3516). Holds.

## Organisations
- 4644 organisations in the signals, 4643 found as buyers in the corpus (2261 exact name, 3 by name inside name, 0 by key words, 2379 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-01-29: GMINA SZCZEBRZESZYN, Result notice, cancelled because the lowest price is over the budget (art. 255 pkt 3): Przebudowa drogi wewnętrznej dz. nr ew. 306/1 oś. Klemensów. [source](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08dd404f-7522-954e-8f1b-b600017b9ad2)  
  **Predicted** If a BZP result notice cancels the whole procedure under art. 255 pkt 3 (price over budget), expect a new BZP contract notice from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days. Window closes 2025-07-28.  
  **Happened** 2025-01-30, 1 days later: GMINA SZCZEBRZESZYN, Przebudowa drogi wewnętrznej dz. nr ew. 306/1 oś. Klemensów. [bzp:2025/BZP_00078073/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08dd4123-c491-3cd1-8f1b-b600017bb329)
- **Saw** 2025-02-07: Powiat Legionowski, Result notice, cancelled because the lowest price is over the budget (art. 255 pkt 3): Remonty chodników istniejących w ciągach dróg powiatowych 
powiatu legionowskiego.. [source](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08dd4773-262a-60b7-8f1b-b600017c10ce)  
  **Predicted** If a BZP result notice cancels the whole procedure under art. 255 pkt 3 (price over budget), expect a new BZP contract notice from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days. Window closes 2025-08-06.  
  **Happened** 2025-02-17, 10 days later: Powiat Legionowski, Remonty chodników istniejących w ciągach dróg powiatowych 
powiatu legionowskiego. [bzp:2025/BZP_00107149/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08dd4f44-5b86-efae-8f1b-b600017c5c21)
- **Saw** 2025-02-18: Miasto Radymno, Result notice, cancelled because the lowest price is over the budget (art. 255 pkt 3): Zagospodarowanie terenu nad zalewem ZEK w Radymnie poprzez budowę infrastruktury. [source](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08dd5023-91dd-4cca-8f1b-b600017c6d37)  
  **Predicted** If a BZP result notice cancels the whole procedure under art. 255 pkt 3 (price over budget), expect a new BZP contract notice from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days. Window closes 2025-08-17.  
  **Happened** 2025-03-20, 30 days later: Miasto Radymno, Zagospodarowanie terenu nad zalewem ZEK w Radymnie poprzez budowę infrastruktury”
w ramach dofinansowania z Rządowego Funduszu Polski Ład Program Inwestycji Strategicznych.. [bzp:2025/BZP_00155315/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08dd67a1-29a3-2b10-8f1b-b600017d8876)
- **Saw** 2025-08-07: Centrum Usług Społecznych w Goleniowie, Result notice, cancelled because the lowest price is over the budget (art. 255 pkt 3): Usługi wsparcia poprzez rozwój usług społecznych: psychologa i logopedy dla mieszkańców Gminy Goleniów - w podziale na części. [source](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08ddd5ec-7e68-76d9-e769-360001c73386)  
  **Predicted** If a BZP result notice cancels the whole procedure under art. 255 pkt 3 (price over budget), expect a new BZP contract notice from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days. Window closes 2026-02-03.  
  **Happened** 2025-08-11, 4 days later: Centrum Usług Społecznych w Goleniowie, Usługi wsparcia poprzez rozwój usług społecznych: psychologa i logopedy dla mieszkańców Gminy Goleniów - w podziale na części. [bzp:2025/BZP_00371198/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08ddd8f0-8e91-e399-e769-360001c74c7b)
- **Saw** 2025-11-26: Szkoła Podstawowa nr 2 z Oddziałami Integracyjnymi, Result notice, cancelled because the lowest price is over the budget (art. 255 pkt 3): Wykonanie instalacji przeciwpożarowej budynku Szkoły Podstawowej nr 2 z Oddziałami Integracyjnymi w Stargardzie.. [source](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08de2d0f-4cc0-15d8-0560-490001413a31)  
  **Predicted** If a BZP result notice cancels the whole procedure under art. 255 pkt 3 (price over budget), expect a new BZP contract notice from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days. Window closes 2026-05-25.  
  **Happened** 2026-02-10, 76 days later: Szkoła Podstawowa nr 2 z Oddziałami Integracyjnymi, Wykonanie instalacji przeciwpożarowej budynku Szkoły Podstawowej nr 2 
z Oddziałami Integracyjnymi w Stargardzie.. [bzp:2026/BZP_00105368/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08de68e2-f761-f98d-056e-e50001ab4865)

Signals with no tender (false alarms): 2025-04-11 GMINA WĄCHOCK; 2026-01-27 Powiatowe Centrum Pomocy Rodzinie; 2026-03-17 Gmina Kamień Krajeński.
Tenders with no signal (misses): [ted:824547-2026](https://ted.europa.eu/en/notice/-/detail/824547-2026) 2026-11-27; [ted:824549-2026](https://ted.europa.eu/en/notice/-/detail/824549-2026) 2026-11-27; [ted:824553-2026](https://ted.europa.eu/en/notice/-/detail/824553-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-02 to 2026-11-27; plus lab/corpus_extra/w4cd-pl-bzp-contract-notices.jsonl (259640 tenders). Thresholds: lab/bench.py, top of file.
