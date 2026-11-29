# PROVEN: Poland: works lines of the FIRST version of each yearly procurement plan (BZP)

**Idea.** Read a Polish buyer's plan on the day it is first published: each works line is a building job that should come out as a works tender during the year.
**Rule.** If a works line (1.1.x) is in the first published version of a Polish buyer's procurement plan, expect a BZP works notice (CPV 45) quoting that plan number and position within 240 days of the plan's publication.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** Plan postępowań o udzielenie zamówień (Pzp art. 23), Biuletyn Zamówień Publicznych on e-Zamówienia

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 27027 in the file, 27020 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 52%: 13941 of 27020 (95% interval 51% to 52%) |
| Baseline 1: same organisations, random days away from the signal's own window | 96% (organisation level; after the signal: 98%; n=17079) |
| Baseline 2: matched organisations without the signal | 78% (490 control organisations) |
| Same organisations, same length of time just before the signal | 93% |
| Lift over random days | 1.02 (95% interval 1.01 to 1.02) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.25 (95% interval 1.24 to 1.26) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 461 of 15933 codes ever seen in a notice |
| Lead time (signal to tender) | median 87.0 days; middle half 41.0 to 146.0; 81% at least 30 days ahead (n=13941) |
| Real tenders in scope | 87743; caught 15899 (18%); missed 71844 |
| Of those in Viran's dataset | 65 in scope, 0 caught |

## What to tune: how long we wait for the notice after the plan is first published
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 120 | 27020 | 33% (9010) | 11% (9566 of 87743) | 1.03 |
| balanced | 240 | 27020 | 52% (13941) | 18% (15899 of 87743) | 1.02 |
| wide | 365 | 26040 | 57% (14939) | 21% (18021 of 87743) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 27020 scoreable signals (need 30)
- PASS **hit rate**: 52%, 95% interval 51% to 52% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 461 of 15933 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.02 (95% interval 1.01 to 1.02) over a baseline of 96%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 2.4% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 87.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-01-28: before 53% (10140 of 19004), after 47% (3801 of 8016)

## Leakage
- Signals with any linked tender: 15933. Tender on or before the signal (and none after): 382. Same procedure as the signal: 0. Share not ahead: 2.4%.
- Hits inside 7 days: 670 (4.8%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 15933; already in a notice on or before the signal date: 461; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2025-01-28: before 53% (10140 of 19004), after 47% (3801 of 8016). Holds.

## Organisations
- 5527 organisations in the signals, 5503 found as buyers in the corpus (2833 exact name, 45 by name inside name, 5 by key words, 2620 by national id); 24 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-01-14: MIEJSKI ZESPÓŁ OBSŁUGI PLACÓWEK OŚWIATOWO-WYCHOWAWCZYCH W JAWORZNIE, 1.1.16 | Remont pokrycia dachu budynku Szkoły Podstawowej Nr 20 w Jaworznie | planned start: III kwarał | in first plan version (2025/BZP 00030840/P/1.1.16). [source](https://ezamowienia.gov.pl/mo-board/api/v1/Board/GetTenderPlanFile?bzpNoticeNumber=2025%2FBZP%2000030840%2F01%2FP)  
  **Predicted** If a works line (1.1.x) is in the first published version of a Polish buyer's procurement plan, expect a BZP works notice (CPV 45) quoting that plan number and position within 240 days of the plan's publication. Window closes 2025-09-11.  
  **Happened** 2025-02-24, 41 days later: MIEJSKI ZESPÓŁ OBSŁUGI PLACÓWEK OŚWIATOWO-WYCHOWAWCZYCH W JAWORZNIE, Remont pokrycia dachu na budynku Szkoły Podstawowej Nr 20 w Jaworznie                                             przy ul. Nauczycielskiej 20. [bzp:2025/BZP 00116967/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08dd54b6-e030-698d-8f1b-b600017c9a79)
- **Saw** 2025-01-15: GMINA OLSZANKA, 1.1.1 | Budowa i przebudowa cżęści ciągu dróg powiatowych o nr 3666W i 2032W na terenie gminy Olszanka | planned start: kwiecień | in first plan version (2025/BZP 00034416/P/1.1.1). [source](https://ezamowienia.gov.pl/mo-board/api/v1/Board/GetTenderPlanFile?bzpNoticeNumber=2025%2FBZP%2000034416%2F01%2FP)  
  **Predicted** If a works line (1.1.x) is in the first published version of a Polish buyer's procurement plan, expect a BZP works notice (CPV 45) quoting that plan number and position within 240 days of the plan's publication. Window closes 2025-09-12.  
  **Happened** 2025-07-28, 194 days later: GMINA OLSZANKA, Budowa  i przebudowa części ciągu dróg powiatowych o nr 3666W i 2032W  na terenie gminy Olszanka. [bzp:2025/BZP 00348380/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08ddcdc2-ef26-5049-e769-360001c6c131)
- **Saw** 2025-01-17: Gmina Miasto Marki, 1.1.10 | Kompleksowa modernizacja rowu melioracyjno-komunalnego R-2A (dawniej Rbo-1) od ul. Fiołkowej do ul. Długiej | planned start: II KWARTAŁ | in first plan version (2025/BZP 00045877/P/1.1.10). [source](https://ezamowienia.gov.pl/mo-board/api/v1/Board/GetTenderPlanFile?bzpNoticeNumber=2025%2FBZP%2000045877%2F01%2FP)  
  **Predicted** If a works line (1.1.x) is in the first published version of a Polish buyer's procurement plan, expect a BZP works notice (CPV 45) quoting that plan number and position within 240 days of the plan's publication. Window closes 2025-09-14.  
  **Happened** 2025-04-14, 87 days later: Gmina Miasto Marki, Kompleksowa modernizacja rowu melioracyjno-komunalnego R-2A (dawniej Rbo-1) od ul. Fiołkowej do ul. Długiej. [bzp:2025/BZP 00190352/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08dd7b5d-75e0-da07-eaaa-350001a352e0)
- **Saw** 2025-01-22: Gmina Wieruszów, 1.1.4 | Modernizacja łazienek szkolnych w Szkole Podstawowej nr 3 w Wieruszowie | planned start: II KW | in first plan version (2025/BZP 00054154/P/1.1.4). [source](https://ezamowienia.gov.pl/mo-board/api/v1/Board/GetTenderPlanFile?bzpNoticeNumber=2025%2FBZP%2000054154%2F01%2FP)  
  **Predicted** If a works line (1.1.x) is in the first published version of a Polish buyer's procurement plan, expect a BZP works notice (CPV 45) quoting that plan number and position within 240 days of the plan's publication. Window closes 2025-09-19.  
  **Happened** 2025-06-17, 146 days later: Gmina Wieruszów, Przebudowa łazienek szkolnych w Szkole Podstawowej nr 3 w Wieruszowie. [bzp:2025/BZP 00282075/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08ddad7c-fdce-85e4-e710-760001def4c0)
- **Saw** 2025-09-29: GALERIA SZTUKI WSPÓŁCZESNEJ, 1.1.1 | Rozbudowa i przebudowa budynku Galerii Sztuki Współczesnej w Opolu wraz z zagospodarowaniem terenu i infrastrukturą | planned start: IV kwartał 2025 | in first plan version (2025/BZP 00446752/P/1.1.1). [source](https://ezamowienia.gov.pl/mo-board/api/v1/Board/GetTenderPlanFile?bzpNoticeNumber=2025%2FBZP%2000446752%2F01%2FP)  
  **Predicted** If a works line (1.1.x) is in the first published version of a Polish buyer's procurement plan, expect a BZP works notice (CPV 45) quoting that plan number and position within 240 days of the plan's publication. Window closes 2026-05-27.  
  **Happened** 2025-10-13, 14 days later: GALERIA SZTUKI WSPÓŁCZESNEJ, Rozbudowa i przebudowa budynku Galerii Sztuki Współczesnej w Opolu wraz z zagospodarowaniem terenu i infrastrukturą techniczną. [bzp:2025/BZP 00472123/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08de0a5b-f64a-675b-342c-65000196fa44)

Signals with no tender (false alarms): 2025-01-02 WIGIERSKI  PARK  NARODOWY (2025/BZP 00000062/P/1.1.1); 2025-01-16 GMINA MIASTO SZCZECIN (2025/BZP 00037922/P/1.1.4); 2025-01-28 Gmina Miejska Nowa Ruda (2025/BZP 00068616/P/1.1.12).
Tenders with no signal (misses): [ted:824547-2026](https://ted.europa.eu/en/notice/-/detail/824547-2026) 2026-11-27; [ted:824566-2026](https://ted.europa.eu/en/notice/-/detail/824566-2026) 2026-11-27; [ted:824647-2026](https://ted.europa.eu/en/notice/-/detail/824647-2026) 2026-11-27.

## Earlier claim
- {"where": "signals/proof/statutory-plans-europe.md (Poland)", "text": "80% of CPV 33/38 BZP notices cite a plan; notices citing version 01: median 38 days lead, p25 11; many buyers publish or update the plan 0-3 days before the notice"}

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-02 to 2026-11-28; plus lab/corpus_extra/w4pe-pl-bzp-notices.jsonl (259647 tenders). Thresholds: lab/bench.py, top of file.
