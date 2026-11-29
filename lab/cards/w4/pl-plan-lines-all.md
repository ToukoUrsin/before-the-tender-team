# PARTIAL: Poland: every line of the yearly procurement plans (BZP), all sectors

**Idea.** A Polish public buyer must publish a plan of its tenders for the year; each line later shows up as a tender notice that quotes the plan number and the line number.
**Rule.** If a below-threshold line appears in a Polish buyer's procurement plan, expect a BZP contract notice quoting that plan number and position within 180 days of the day the line first appeared.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** Plan postępowań o udzielenie zamówień (Pzp art. 23), Biuletyn Zamówień Publicznych on e-Zamówienia

**Verdict: PARTIAL.** fails: the code is not in tenders before the signal (14291 of 91354 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.01 (95% interval 1.01 to 1.01) over a baseline of 98%; need 1.5 with the lower end above 1.2); fails: signal really ahead of the tender (13% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%))

| | |
|---|---|
| Signals | 134190 in the file, 133036 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 46%: 61191 of 133036 (95% interval 46% to 46%) |
| Baseline 1: same organisations, random days away from the signal's own window | 98% (organisation level; after the signal: 99%; n=100575) |
| Baseline 2: matched organisations without the signal | 85% (883 control organisations) |
| Same organisations, same length of time just before the signal | 98% |
| Lift over random days | 1.01 (95% interval 1.01 to 1.01) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.16 (95% interval 1.16 to 1.16) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 14291 of 91354 codes ever seen in a notice |
| Lead time (signal to tender) | median 31.0 days; middle half 7.0 to 84.0; 51% at least 30 days ahead (n=61191) |
| Real tenders in scope | 329627; caught 70586 (21%); missed 259041 |
| Of those in Viran's dataset | 597 in scope, 0 caught |

## What to tune: how long we wait for the notice after the line first appears
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 133584 | 36% (47465) | 16% (52537 of 329627) | 1.01 |
| balanced | 180 | 133036 | 46% (61191) | 21% (70586 of 329627) | 1.01 |
| wide | 365 | 126122 | 60% (75215) | 28% (93089 of 329627) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 133036 scoreable signals (need 30)
- PASS **hit rate**: 46%, 95% interval 46% to 46% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 14291 of 91354 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.01 (95% interval 1.01 to 1.01) over a baseline of 98%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- FAIL **signal really ahead of the tender**: 13% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 31.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-06-11: before 43% (39912 of 93299), after 54% (21279 of 39737)

## Leakage
- Signals with any linked tender: 91354. Tender on or before the signal (and none after): 11983. Same procedure as the signal: 0. Share not ahead: 13%.
- Hits inside 7 days: 13736 (22%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 91354; already in a notice on or before the signal date: 14291; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2025-06-11: before 43% (39912 of 93299), after 54% (21279 of 39737). Holds.

## Organisations
- 12101 organisations in the signals, 12019 found as buyers in the corpus (8168 exact name, 229 by name inside name, 17 by key words, 3605 by national id); 82 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-01-15: GMINA ANDRESPOL, 1.1.2 | Rozbudowa i modernizacja sieci oświetleniowej na terenie gminy Andrespol | planned start: I kwartał | in first plan version (2025/BZP 00035974/P/1.1.2). [source](https://ezamowienia.gov.pl/mo-board/api/v1/Board/GetTenderPlanFile?bzpNoticeNumber=2025%2FBZP%2000035974%2F01%2FP)  
  **Predicted** If a below-threshold line appears in a Polish buyer's procurement plan, expect a BZP contract notice quoting that plan number and position within 180 days of the day the line first appeared. Window closes 2025-07-14.  
  **Happened** 2025-01-17, 2 days later: GMINA ANDRESPOL, Rozbudowa i modernizacja sieci oświetleniowej na terenie gminy Andrespol. [bzp:2025/BZP 00045134/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08dd36f8-014e-e811-8f1b-b600017b07d9)
- **Saw** 2025-01-23: Zarząd Dróg Powiatowych w Trzebnicy, 1.1.11 | Przebudowa drogi powiatowej nr 1332 D Brzezie z podziałem na Etap I i Etap II wraz z opracowaniem dokumentacji | planned start: I-II kwartał 2025 r. | in first plan version (2025/BZP 00058631/P/1.1.11). [source](https://ezamowienia.gov.pl/mo-board/api/v1/Board/GetTenderPlanFile?bzpNoticeNumber=2025%2FBZP%2000058631%2F01%2FP)  
  **Predicted** If a below-threshold line appears in a Polish buyer's procurement plan, expect a BZP contract notice quoting that plan number and position within 180 days of the day the line first appeared. Window closes 2025-07-22.  
  **Happened** 2025-06-09, 137 days later: Zarząd Dróg Powiatowych w Trzebnicy, Przebudowa drogi powiatowej nr 1332 D Brzezie – Etap I. [bzp:2025/BZP 00269267/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08dda74e-87b3-4aa8-e710-760001dea371)
- **Saw** 2025-03-17: Gmina Sosnowiec- miasto posiadające prawa powiatu, 1.3.21 | Patrolowanie przestrzeni miejskiej w Centrum Sosnowca | planned start: 1 kwartał | added in plan update no 4 (2025/BZP 00053978/P/1.3.21). [source](https://ezamowienia.gov.pl/mo-board/api/v1/Board/GetTenderPlanFile?bzpNoticeNumber=2025%2FBZP%2000053978%2F04%2FP)  
  **Predicted** If a below-threshold line appears in a Polish buyer's procurement plan, expect a BZP contract notice quoting that plan number and position within 180 days of the day the line first appeared. Window closes 2025-09-13.  
  **Happened** 2025-04-17, 31 days later: Gmina Sosnowiec- miasto posiadające prawa powiatu, Patrolowanie przestrzeni miejskiej w Centrum Sosnowca. [bzp:2025/BZP 00196626/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08dd7da1-feab-edf7-eaaa-350001a378ea)
- **Saw** 2025-06-03: Gmina Zawiercie jednostka organizacyjna - Zakład Gospodarki Mieszkaniowej, 1.1.7 | Wykonanie instalacji gazowej c.o. i cwu w mieszkaniach gminnych w budynku przy Wojska Polskiego 4a | planned start: III kwartał 2025 r. | added in plan update no 3 (2025/BZP 00049089/P/1.1.7). [source](https://ezamowienia.gov.pl/mo-board/api/v1/Board/GetTenderPlanFile?bzpNoticeNumber=2025%2FBZP%2000049089%2F03%2FP)  
  **Predicted** If a below-threshold line appears in a Polish buyer's procurement plan, expect a BZP contract notice quoting that plan number and position within 180 days of the day the line first appeared. Window closes 2025-11-30.  
  **Happened** 2025-08-26, 84 days later: Gmina Zawiercie jednostka organizacyjna - Zakład Gospodarki Mieszkaniowej, Wykonanie  instalacji gazowych, c.o. i c.w.u  w mieszkaniach gminnych, w budynku przy ul. Wojska Polskiego  4a. [bzp:2025/BZP 00390524/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08dde469-156f-55de-e769-360001c7c4c6)
- **Saw** 2025-07-09: PAŃSTWOWA AKADEMIA NAUK STOSOWANYCH W KOSZALINIE, 1.2.1 | Zakup sprzętu dydaktycznego na potrzeby Państwowej Akademii Nauk Stosowanych w Koszalinie | planned start: III kwartał | in first plan version (2025/BZP 00315412/P/1.2.1). [source](https://ezamowienia.gov.pl/mo-board/api/v1/Board/GetTenderPlanFile?bzpNoticeNumber=2025%2FBZP%2000315412%2F01%2FP)  
  **Predicted** If a below-threshold line appears in a Polish buyer's procurement plan, expect a BZP contract notice quoting that plan number and position within 180 days of the day the line first appeared. Window closes 2026-01-05.  
  **Happened** 2025-07-16, 7 days later: PAŃSTWOWA AKADEMIA NAUK STOSOWANYCH W KOSZALINIE, Dostawa medycznych artykułów dydaktycznych oraz sprzętu medycznego. [bzp:2025/BZP 00327850/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08ddc438-3267-85fa-e769-360001c6465d)

Signals with no tender (false alarms): 2025-04-11 GMINNY OŚRODEK POMOCY SPOŁECZNEJ W ZAMOŚCIU (2025/BZP 00000025/P/1.3.4); 2025-08-07 POWIAT WRZESIŃSKI (2025/BZP 00038062/P/1.2.4); 2025-01-30 ZESPÓŁ LECZNICTWA OTWARTEGO SPÓŁKA Z OGRANICZONĄ ODPOWIEDZIALNOŚCIĄ (2025/BZP 00079855/P/1.3.1).
Tenders with no signal (misses): [bzp:2026/BZP 00565960/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08df4d3f-0b3a-a320-9ef4-5c0001e812d7) 2026-11-28; [bzp:2026/BZP 00565962/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08df4d49-adde-2857-9ef4-5c0001e812de) 2026-11-28; [bzp:2026/BZP 00565965/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08df4d4b-752e-8c64-9ef4-5c0001e812e1) 2026-11-28.

## Earlier claim
- {"where": "signals/proof/statutory-plans-europe.md (Poland)", "text": "80% of CPV 33/38 BZP notices cite a plan; notices citing version 01: median 38 days lead, p25 11; many buyers publish or update the plan 0-3 days before the notice"}

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-02 to 2026-11-28; plus lab/corpus_extra/w4pe-pl-bzp-notices.jsonl (259647 tenders). Thresholds: lab/bench.py, top of file.
