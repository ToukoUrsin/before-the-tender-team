# PROVEN: Poland: works lines public at least 30 days before their planned start (cautious rule, construction)

**Idea.** Only trust a works line that was already public a month or more before its planned start; then watch from one month before that start.
**Rule.** If a works line (1.1.x) was first public at least 30 days before its planned start, expect a BZP works notice (CPV 45) quoting that plan number and position between 30 days before and 120 days after the first day of the planned month or quarter.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** Plan postępowań o udzielenie zamówień (Pzp art. 23), Biuletyn Zamówień Publicznych on e-Zamówienia

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 16361 in the file, 16280 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 34%: 5480 of 16280 (95% interval 33% to 34%) |
| Baseline 1: same organisations, random days away from the signal's own window | 92% (organisation level; after the signal: 95%; n=15857) |
| Baseline 2: matched organisations without the signal | 74% (538 control organisations) |
| Same organisations, same length of time just before the signal | 91% |
| Lift over random days | 1.03 (95% interval 1.02 to 1.04) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.28 (95% interval 1.27 to 1.29) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 17 of 7816 codes ever seen in a notice |
| Lead time (signal to tender) | median 135.0 days; middle half 92.0 to 174.0; 99% at least 30 days ahead (n=5480) |
| Real tenders in scope | 78530; caught 5932 (7.5%); missed 72598 |
| Of those in Viran's dataset | 60 in scope, 0 caught |

## What to tune: how long after the planned start we still wait
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 60 | 16285 | 20% (3271) | 4.3% (3391 of 78530) | 1.04 |
| balanced | 120 | 16280 | 34% (5480) | 7.5% (5932 of 78530) | 1.03 |
| wide | 240 | 16051 | 43% (6878) | 10% (7909 of 78530) | 1.01 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 16280 scoreable signals (need 30)
- PASS **hit rate**: 34%, 95% interval 33% to 34% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 17 of 7816 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.03 (95% interval 1.02 to 1.04) over a baseline of 92%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0.2% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 135.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-01-29: before 33% (3824 of 11475), after 34% (1656 of 4805)

## Leakage
- Signals with any linked tender: 7816. Tender on or before the signal (and none after): 17. Same procedure as the signal: 0. Share not ahead: 0.2%.
- Hits inside 7 days: 1 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 7816; already in a notice on or before the signal date: 17; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2025-01-29: before 33% (3824 of 11475), after 34% (1656 of 4805). Holds.

## Organisations
- 3844 organisations in the signals, 3830 found as buyers in the corpus (1694 exact name, 27 by name inside name, 2 by key words, 2107 by national id); 14 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-01-16: Gmina Biała Podlaska, 1.1.1 | Utrzymanie dróg gruntowych | planned start: II kwartał | in first plan version (2025/BZP 00037643/P/1.1.1). [source](https://ezamowienia.gov.pl/mo-board/api/v1/Board/GetTenderPlanFile?bzpNoticeNumber=2025%2FBZP%2000037643%2F01%2FP)  
  **Predicted** If a works line (1.1.x) was first public at least 30 days before its planned start, expect a BZP works notice (CPV 45) quoting that plan number and position between 30 days before and 120 days after the first day of the planned month or quarter. Window closes 2025-07-30.  
  **Happened** 2025-03-21, 64 days later: Gmina Biała Podlaska, Naprawa dróg gruntowych na terenie Gminy Biała Podlaska w sezonie wiosennym 2025 r.. [bzp:2025/BZP 00158017/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08dd687c-7f89-2218-8f1b-b600017d986e)
- **Saw** 2025-01-20: GMINA DĘBOWA KŁODA, 1.1.2 | Zagospodarowanie miejsca do rozwoju infrastruktury kulturalnej i turystycznej nad. J Bialskim w miejscowości Białka gmina Dębowa Kłoda | planned start: II Kwartał | in first plan version (2025/BZP 00048987/P/1.1.2). [source](https://ezamowienia.gov.pl/mo-board/api/v1/Board/GetTenderPlanFile?bzpNoticeNumber=2025%2FBZP%2000048987%2F01%2FP)  
  **Predicted** If a works line (1.1.x) was first public at least 30 days before its planned start, expect a BZP works notice (CPV 45) quoting that plan number and position between 30 days before and 120 days after the first day of the planned month or quarter. Window closes 2025-07-30.  
  **Happened** 2025-06-04, 135 days later: GMINA DĘBOWA KŁODA, Przedmiotem zamówienia są roboty budowlane pn: Zagospodarowanie miejsca do rozwoju infrastruktury kulturalnej i turystycznej nad Jeziorem Bialskim w miejscowości Białka. [bzp:2025/BZP 00263201/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08dda363-ecd2-5a50-eaaa-350001a5171c)
- **Saw** 2025-01-24: ZARZĄD ZASOBU KOMUNALNEGO, 1.1.10 | Naprawy i usuwanie awarii w zakresie robót sanitarnych w budynkach i na terenach zewnętrznych zarządzanych przez ZZK w rejonach A, B, R, S, U, O, P, T. | planned start: IV kwartał | in first plan version (2025/BZP 00062751/P/1.1.10). [source](https://ezamowienia.gov.pl/mo-board/api/v1/Board/GetTenderPlanFile?bzpNoticeNumber=2025%2FBZP%2000062751%2F01%2FP)  
  **Predicted** If a works line (1.1.x) was first public at least 30 days before its planned start, expect a BZP works notice (CPV 45) quoting that plan number and position between 30 days before and 120 days after the first day of the planned month or quarter. Window closes 2026-01-29.  
  **Happened** 2025-09-09, 228 days later: ZARZĄD ZASOBU KOMUNALNEGO, Naprawy i usuwanie awarii w zakresie robót sanitarnych 
w nieruchomościach oraz na terenach zewnętrznych  stanowiącym własność Gminy Wrocław. [bzp:2025/BZP 00412402/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08ddef61-2c66-fb3c-d903-3900014e885f)
- **Saw** 2025-02-24: Muzeum Wsi Lubelskiej w Lublinie, 1.1.2 | Zaprojektowanie i wykonanie robót budowlanych pn.: „Renowacja zabytkowego XIX-wiecznego drewnianego dworu rezydencjonalnego z Huty Dzierążyńskiej w sektorze dworskim Muzeum Wsi Lubelskiej w Lublinie” | planned start: II kwartał | in first plan version (2025/BZP 00117110/P/1.1.2). [source](https://ezamowienia.gov.pl/mo-board/api/v1/Board/GetTenderPlanFile?bzpNoticeNumber=2025%2FBZP%2000117110%2F01%2FP)  
  **Predicted** If a works line (1.1.x) was first public at least 30 days before its planned start, expect a BZP works notice (CPV 45) quoting that plan number and position between 30 days before and 120 days after the first day of the planned month or quarter. Window closes 2025-07-30.  
  **Happened** 2025-05-27, 92 days later: Muzeum Wsi Lubelskiej w Lublinie, Renowacja zabytkowego XIX-wiecznego drewnianego dworu rezydencjonalnego z Huty Dzierążyńskiej w sektorze dworskim Muzeum Wsi Lubelskiej w Lublinie. [bzp:2025/BZP 00248817/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08dd9cee-c7b0-718b-eaaa-350001a4c0be)
- **Saw** 2025-12-23: Agencja Mienia Wojskowego, 1.1.45 | Remont klatek schodowych w buynku - OR Gdynia | planned start: II kw. | in first plan version (2025/BZP 00619195/P/1.1.45). [source](https://ezamowienia.gov.pl/mo-board/api/v1/Board/GetTenderPlanFile?bzpNoticeNumber=2025%2FBZP%2000619195%2F01%2FP)  
  **Predicted** If a works line (1.1.x) was first public at least 30 days before its planned start, expect a BZP works notice (CPV 45) quoting that plan number and position between 30 days before and 120 days after the first day of the planned month or quarter. Window closes 2026-07-30.  
  **Happened** 2026-06-15, 174 days later: Agencja Mienia Wojskowego, Malowanie latek schodowych wraz z wymianą instalacji domofonowej, drzwi wejściowych  - Hel, ul. Żeromskiego 2. [bzp:2026/BZP 00289640/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08decab9-1047-8049-5fad-9500015f439c)

Signals with no tender (false alarms): 2025-01-24 WIGIERSKI  PARK  NARODOWY (2025/BZP 00000062/P/1.1.2); 2025-09-01 GMINA KOŚCIERZYNA (2025/BZP 00035290/P/1.1.7); 2025-01-23 Gmina Borzęcin (2025/BZP 00059466/P/1.1.6).
Tenders with no signal (misses): [ted:824547-2026](https://ted.europa.eu/en/notice/-/detail/824547-2026) 2026-11-27; [ted:824553-2026](https://ted.europa.eu/en/notice/-/detail/824553-2026) 2026-11-27; [ted:824566-2026](https://ted.europa.eu/en/notice/-/detail/824566-2026) 2026-11-27.

## Earlier claim
- {"where": "signals/proof/statutory-plans-europe.md (Poland)", "text": "80% of CPV 33/38 BZP notices cite a plan; notices citing version 01: median 38 days lead, p25 11; many buyers publish or update the plan 0-3 days before the notice"}

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-02 to 2026-11-28; plus lab/corpus_extra/w4pe-pl-bzp-notices.jsonl (259647 tenders). Thresholds: lab/bench.py, top of file.
