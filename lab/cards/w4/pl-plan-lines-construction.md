# PARTIAL: Poland: construction works lines of the yearly procurement plans (BZP)

**Idea.** Every works line (position 1.1.x) in a Polish buyer's yearly plan is a building job that should come out as a works tender quoting that line.
**Rule.** If a works line (position 1.1.x) appears in a Polish buyer's procurement plan, expect a BZP works notice (CPV 45) quoting that plan number and position within 180 days of the day the line first appeared.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** Plan postępowań o udzielenie zamówień (Pzp art. 23), Biuletyn Zamówień Publicznych on e-Zamówienia

**Verdict: PARTIAL.** fails: the code is not in tenders before the signal (5005 of 31627 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.03 (95% interval 1.03 to 1.03) over a baseline of 94%; need 1.5 with the lower end above 1.2); fails: signal really ahead of the tender (14% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%))

| | |
|---|---|
| Signals | 46233 in the file, 45843 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 51%: 23218 of 45843 (95% interval 50% to 51%) |
| Baseline 1: same organisations, random days away from the signal's own window | 94% (organisation level; after the signal: 96%; n=34833) |
| Baseline 2: matched organisations without the signal | 73% (406 control organisations) |
| Same organisations, same length of time just before the signal | 94% |
| Lift over random days | 1.03 (95% interval 1.03 to 1.03) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.32 (95% interval 1.32 to 1.33) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 5005 of 31627 codes ever seen in a notice |
| Lead time (signal to tender) | median 36.0 days; middle half 8.0 to 89.8; 54% at least 30 days ahead (n=23218) |
| Real tenders in scope | 93002; caught 25818 (28%); missed 67184 |
| Of those in Viran's dataset | 66 in scope, 0 caught |

## What to tune: how long we wait for the notice after the line first appears
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 46075 | 38% (17651) | 20% (18734 of 93002) | 1.05 |
| balanced | 180 | 45843 | 51% (23218) | 28% (25818 of 93002) | 1.03 |
| wide | 365 | 43852 | 59% (25861) | 33% (30952 of 93002) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 45843 scoreable signals (need 30)
- PASS **hit rate**: 51%, 95% interval 50% to 51% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 5005 of 31627 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.03 (95% interval 1.03 to 1.03) over a baseline of 94%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- FAIL **signal really ahead of the tender**: 14% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 36.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-06-04: before 49% (15693 of 32206), after 55% (7525 of 13637)

## Leakage
- Signals with any linked tender: 31627. Tender on or before the signal (and none after): 4394. Same procedure as the signal: 0. Share not ahead: 14%.
- Hits inside 7 days: 4898 (21%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 31627; already in a notice on or before the signal date: 5005; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2025-06-04: before 49% (15693 of 32206), after 55% (7525 of 13637). Holds.

## Organisations
- 6526 organisations in the signals, 6499 found as buyers in the corpus (3417 exact name, 48 by name inside name, 5 by key words, 3029 by national id); 27 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-01-02: Gmina Włocławek, 1.1.1 | Budowa i przebudowa sieci, instalacji i urządzeń wod.-kan. na terenie Gminy Włocławek wraz z dostawą sprzętu specjalistycznego oraz budowa oczyszczlani lokalnej dla budynku użyteczności publicznej | planned start: II kwartał | in first plan version (2025/BZP 00002366/P/1.1.1). [source](https://ezamowienia.gov.pl/mo-board/api/v1/Board/GetTenderPlanFile?bzpNoticeNumber=2025%2FBZP%2000002366%2F01%2FP)  
  **Predicted** If a works line (position 1.1.x) appears in a Polish buyer's procurement plan, expect a BZP works notice (CPV 45) quoting that plan number and position within 180 days of the day the line first appeared. Window closes 2025-07-01.  
  **Happened** 2025-02-07, 36 days later: Gmina Włocławek, Budowa i przebudowa sieci, przyłączy, instalacji i urządzeń wodno-kanalizacyjnych na terenie Gminy Włocławek wraz z dostawą sprzętu specjalistycznego (zaprojektuj i wybuduj). [bzp:2025/BZP 00094673/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08dd4766-79f5-7654-8f1b-b600017c0eeb)
- **Saw** 2025-01-16: Gmina Leszno, 1.1.18 | Budowa punktów świetlnych w Feliksowie od ul. Stołecznej | planned start: II kwartał | in first plan version (2025/BZP 00041257/P/1.1.18). [source](https://ezamowienia.gov.pl/mo-board/api/v1/Board/GetTenderPlanFile?bzpNoticeNumber=2025%2FBZP%2000041257%2F01%2FP)  
  **Predicted** If a works line (position 1.1.x) appears in a Polish buyer's procurement plan, expect a BZP works notice (CPV 45) quoting that plan number and position within 180 days of the day the line first appeared. Window closes 2025-07-15.  
  **Happened** 2025-06-03, 138 days later: Gmina Leszno, "Budowa punktów świetlnych na terenie gminy Leszno". [bzp:2025/BZP 00259618/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08dda278-397d-f809-eaaa-350001a502c6)
- **Saw** 2025-02-03: MIASTO PUSZCZYKOWO, 1.1.6 | Budowa ulicy Pszenicznej w Puszczykowie | planned start: I kwatał | added in plan update no 2 (2025/BZP 00040754/P/1.1.6). [source](https://ezamowienia.gov.pl/mo-board/api/v1/Board/GetTenderPlanFile?bzpNoticeNumber=2025%2FBZP%2000040754%2F02%2FP)  
  **Predicted** If a works line (position 1.1.x) appears in a Polish buyer's procurement plan, expect a BZP works notice (CPV 45) quoting that plan number and position within 180 days of the day the line first appeared. Window closes 2025-08-02.  
  **Happened** 2025-02-05, 2 days later: MIASTO PUSZCZYKOWO, Budowa ulicy Pszenicznej w Puszczykowie. [bzp:2025/BZP 00090820/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08dd45e3-31f3-5791-8f1b-b600017bf71a)
- **Saw** 2025-07-02: Gmina i Miasto Lwówek Śląski, 1.1.21 | Remont świetlicy wiejskiej w Skorzycicach | planned start: III-ci kwartła 2025r. | added in plan update no 6 (2025/BZP 00056934/P/1.1.21). [source](https://ezamowienia.gov.pl/mo-board/api/v1/Board/GetTenderPlanFile?bzpNoticeNumber=2025%2FBZP%2000056934%2F06%2FP)  
  **Predicted** If a works line (position 1.1.x) appears in a Polish buyer's procurement plan, expect a BZP works notice (CPV 45) quoting that plan number and position within 180 days of the day the line first appeared. Window closes 2025-12-29.  
  **Happened** 2025-07-10, 8 days later: Gmina i Miasto Lwówek Śląski, „Remont Świetlicy wiejskiej w Skorzynicach”. [bzp:2025/BZP 00320127/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08ddbfb7-4559-7c92-e769-360001c615a4)
- **Saw** 2025-12-31: Miasto Stołeczne Warszawa, 1.1.2 | Montaż instalacji klimatyzacji w lokalu użytkowanym przez Urząd Dzielnicy przy ul. Wilczej 2/4 | planned start: I kwartał | in first plan version (2025/BZP 00632432/P/1.1.2). [source](https://ezamowienia.gov.pl/mo-board/api/v1/Board/GetTenderPlanFile?bzpNoticeNumber=2025%2FBZP%2000632432%2F01%2FP)  
  **Predicted** If a works line (position 1.1.x) appears in a Polish buyer's procurement plan, expect a BZP works notice (CPV 45) quoting that plan number and position within 180 days of the day the line first appeared. Window closes 2026-06-29.  
  **Happened** 2026-03-30, 89 days later: Miasto Stołeczne Warszawa Dzielnica Śródmieście, Montaż instalacji klimatyzacji w lokalu użytkowanym przez Urząd Dzielnicy przy ul. Wilczej 2/4 w Warszawie (numer postępowania UD-IX-ZP-10-2026). [bzp:2026/BZP 00177351/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08de8e54-cb09-300a-5fad-950001e72dd9)

Signals with no tender (false alarms): 2025-01-02 WIGIERSKI  PARK  NARODOWY (2025/BZP 00000062/P/1.1.1); 2025-11-25 WIELKOPOLSKI ZARZĄD DRÓG WOJEWÓDZKICH W POZNANIU (2025/BZP 00035051/P/1.1.117); 2025-01-24 Gmina Miejska Lubaczów (2025/BZP 00061236/P/1.1.1).
Tenders with no signal (misses): [ted:824547-2026](https://ted.europa.eu/en/notice/-/detail/824547-2026) 2026-11-27; [ted:824553-2026](https://ted.europa.eu/en/notice/-/detail/824553-2026) 2026-11-27; [ted:824566-2026](https://ted.europa.eu/en/notice/-/detail/824566-2026) 2026-11-27.

## Earlier claim
- {"where": "signals/proof/statutory-plans-europe.md (Poland)", "text": "80% of CPV 33/38 BZP notices cite a plan; notices citing version 01: median 38 days lead, p25 11; many buyers publish or update the plan 0-3 days before the notice"}

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-02 to 2026-11-28; plus lab/corpus_extra/w4pe-pl-bzp-notices.jsonl (259647 tenders). Thresholds: lab/bench.py, top of file.
