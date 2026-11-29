# PROVEN: Poland, January to April 2025: BZP contract performance notice says a WORKS contract was not performed or was ended early

**Idea.** Both months together (January 2025 = the month in which the works-only effect was found, February to April 2025 = the test months).
**Rule.** If a BZP contract performance notice says a works contract was not performed or was ended early, expect a new BZP contract notice from the same buyer whose title shares the two rarest words of the old title within 180 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** Biuletyn Zamówień Publicznych, ogłoszenie o wykonaniu umowy (open API ezamowienia.gov.pl/mo-board/api/v1/notice, NoticeType=ContractPerformingNotice)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 125 in the file, 125 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 37%: 46 of 125 (95% interval 29% to 46%) |
| Baseline 1: same organisations, random days away from the signal's own window | 20% (organisation level; after the signal: 46%; n=67) |
| Baseline 2: matched organisations without the signal | 0% (385 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | 2.25 (95% interval 1.32 to 3.83) |
| Lift over matched organisations | 93.00 (95% interval 5.79 to 1492.72) |
| Lead time (signal to tender) | median 58.5 days; middle half 20.8 to 108.2; 67% at least 30 days ahead (n=46) |
| Real tenders in scope | 13014; caught 90 (0.7%); missed 12924 |
| Of those in Viran's dataset | 1 in scope, 0 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 125 | 24% (30) | 0.4% (51 of 13014) | 1.70 |
| balanced | 180 | 125 | 37% (46) | 0.7% (90 of 13014) | 2.25 |
| wide | 365 | 72 | 53% (38) | 1.1% (138 of 13014) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 125 scoreable signals (need 30)
- PASS **hit rate**: 37%, 95% interval 29% to 46% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.25 (95% interval 1.32 to 3.83) over a baseline of 20%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 93.00 (95% interval 5.79 to 1492.72) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 58.5 days (need 30)
- PASS **holds after the cut date**: cut 2025-03-11: before 41% (36 of 87), after 26% (10 of 38)

## Leakage
- Signals with any linked tender: 51. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 5 (11%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-03-11: before 41% (36 of 87), after 26% (10 of 38). Holds.

## Organisations
- 108 organisations in the signals, 108 found as buyers in the corpus (39 exact name, 1 by name inside name, 0 by key words, 68 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-01-21: Skarb Państwa Państwowe Gospodarstwo Leśne Lasy Państwowe NADLEŚNICTWO ŚWIERADÓW, not performed: ,,Remont/przebudowa zbiorników retencyjnych na terenie Nadleśnictwa Świeradów” (2025/BZP 00053121/01). [source](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08dd3a21-13cb-f3b6-8f1b-b600017b3139)  
  **Predicted** If a BZP contract performance notice says a works contract was not performed or was ended early, expect a new BZP contract notice from the same buyer whose title shares the two rarest words of the old title within 180 days. Window closes 2025-07-20.  
  **Happened** 2025-03-20, 58 days later: Skarb Państwa Państwowe Gospodarstwo Leśne Lasy Państwowe NADLEŚNICTWO ŚWIERADÓW, ,,Wykonanie dokumentacji projektowej wraz z pełnieniem nadzoru autorskiego dla zadania pn. : Przebudowa punktów czerpania wody Nadleśnictwa Świeradów”. [bzp:2025/BZP 00156062/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08dd67b5-9116-4218-8f1b-b600017d8c2c)
- **Saw** 2025-01-21: GMINA ANDRESPOL, not performed: Budowa świetlicy modułowej dla sołectwa Nowy Bedoń (2025/BZP 00050736/01). [source](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08dd39f8-ec7d-df64-8f1b-b600017b2648)  
  **Predicted** If a BZP contract performance notice says a works contract was not performed or was ended early, expect a new BZP contract notice from the same buyer whose title shares the two rarest words of the old title within 180 days. Window closes 2025-07-20.  
  **Happened** 2025-06-30, 160 days later: GMINA ANDRESPOL, Budowa świetlicy modułowej w sołectwie Nowy Bedoń. [bzp:2025/BZP 00299592/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08ddb7c3-211b-256d-e769-360001c59c22)
- **Saw** 2025-03-18: Miasto Luboń, not performed: withdrawal: Przebudowa chodnika po południowej stronie ul. Kwiatowej (2025/BZP 00150431/01). [source](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08dd65f9-0cb4-6afe-8f1b-b600017d6acf)  
  **Predicted** If a BZP contract performance notice says a works contract was not performed or was ended early, expect a new BZP contract notice from the same buyer whose title shares the two rarest words of the old title within 180 days. Window closes 2025-09-14.  
  **Happened** 2025-04-07, 20 days later: Miasto Luboń, Przebudowa chodnika po południowej stronie ul. Kwiatowej. [bzp:2025/BZP 00179123/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08dd75bd-9ba0-7d1d-8f1b-b600017e1ee6)
- **Saw** 2025-04-04: ZARZĄD ZASOBU KOMUNALNEGO, performed in part, ended early: dissolved: Naprawy i usuwanie awarii w zakresie robót elektrycznych w nieruchomościach oraz na terenach zewnętrznych zarządzanych przez ZZK. (2025/BZP 00176531/01). [source](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08dd7347-bd57-f3eb-8f1b-b600017e0ecd)  
  **Predicted** If a BZP contract performance notice says a works contract was not performed or was ended early, expect a new BZP contract notice from the same buyer whose title shares the two rarest words of the old title within 180 days. Window closes 2025-10-01.  
  **Happened** 2025-04-09, 5 days later: ZARZĄD ZASOBU KOMUNALNEGO, Naprawy i usuwanie awarii w zakresie robót budowlanych w nieruchomościach oraz na terenach zewnętrznych zarządzanych przez ZZK.. [bzp:2025/BZP 00182901/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08dd7746-17fb-fed6-8f1b-b600017e36c7)
- **Saw** 2025-04-30: Powiat Sztumski, not performed: withdrawal: Poprawa infrastruktury społecznej poprzez inwestycje w OZE oraz modernizację placówek wsparcia osób wykluczonych na terenie Powiatu Sztumskiego (2025/BZP 00212258/01). [source](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08dd87c1-3ed4-16c9-eaaa-350001a3dc08)  
  **Predicted** If a BZP contract performance notice says a works contract was not performed or was ended early, expect a new BZP contract notice from the same buyer whose title shares the two rarest words of the old title within 180 days. Window closes 2025-10-27.  
  **Happened** 2025-08-14, 106 days later: Powiat Sztumski, Poprawa infrastruktury społecznej poprzez inwestycje w OZE oraz modernizację placówek wsparcia osób wykluczonych na terenie Powiatu Sztumskiego. [bzp:2025/BZP 00376075/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08dddb08-9352-a32d-e769-360001c76c97)

Signals with no tender (false alarms): 2025-01-03 GMINA WIDAWA (2025/BZP 00006856/01); 2025-01-29 Miasto Kutno (2025/BZP 00074570/01); 2025-03-12 MIASTO JELENIA GÓRA (2025/BZP 00143202/01).
Tenders with no signal (misses): [ted:137981-2026](https://ted.europa.eu/en/notice/-/detail/137981-2026) 2026-02-27; [ted:138080-2026](https://ted.europa.eu/en/notice/-/detail/138080-2026) 2026-02-27; [ted:138158-2026](https://ted.europa.eu/en/notice/-/detail/138158-2026) 2026-02-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-02 to 2026-02-27; plus lab/corpus_extra/w4frt-pl-bzp-contract-notices-2m.jsonl (17623 tenders). Thresholds: lab/bench.py, top of file.
