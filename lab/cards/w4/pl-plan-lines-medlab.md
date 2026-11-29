# PARTIAL: Poland: medical and laboratory supply lines of the yearly procurement plans (BZP)

**Idea.** A supplies line in a Polish plan whose text names medical or laboratory goods should come out as a CPV 33/38 tender quoting that line.
**Rule.** If a supplies line (position 1.2.x) with medical or laboratory words appears in a Polish buyer's procurement plan, expect a BZP notice with CPV 33 or 38 quoting that plan number and position within 180 days of the day the line first appeared.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** Plan postępowań o udzielenie zamówień (Pzp art. 23), Biuletyn Zamówień Publicznych on e-Zamówienia

**Verdict: PARTIAL.** fails: the code is not in tenders before the signal (694 of 4556 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.03 (95% interval 1.02 to 1.04) over a baseline of 93%; need 1.5 with the lower end above 1.2); fails: signal really ahead of the tender (13% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)); fails: lead time (median 28.0 days (need 30))

| | |
|---|---|
| Signals | 6940 in the file, 6873 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 45%: 3069 of 6873 (95% interval 43% to 46%) |
| Baseline 1: same organisations, random days away from the signal's own window | 93% (organisation level; after the signal: 96%; n=6838) |
| Baseline 2: matched organisations without the signal | 81% (456 control organisations) |
| Same organisations, same length of time just before the signal | 90% |
| Lift over random days | 1.03 (95% interval 1.02 to 1.04) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.18 (95% interval 1.17 to 1.19) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 694 of 4556 codes ever seen in a notice |
| Lead time (signal to tender) | median 28.0 days; middle half 7.0 to 84.0; 49% at least 30 days ahead (n=3069) |
| Real tenders in scope | 46157; caught 2983 (6.5%); missed 43174 |
| Of those in Viran's dataset | 168 in scope, 0 caught |

## What to tune: how long we wait for the notice after the line first appears
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 6891 | 34% (2369) | 4.7% (2165 of 46157) | 1.03 |
| balanced | 180 | 6873 | 45% (3069) | 6.5% (2983 of 46157) | 1.03 |
| wide | 365 | 6510 | 58% (3745) | 8.8% (4043 of 46157) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 6873 scoreable signals (need 30)
- PASS **hit rate**: 45%, 95% interval 43% to 46% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 694 of 4556 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.03 (95% interval 1.02 to 1.04) over a baseline of 93%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- FAIL **signal really ahead of the tender**: 13% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 28.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-06-04: before 42% (2023 of 4821), after 51% (1046 of 2052)

## Leakage
- Signals with any linked tender: 4556. Tender on or before the signal (and none after): 604. Same procedure as the signal: 0. Share not ahead: 13%.
- Hits inside 7 days: 734 (24%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 4556; already in a notice on or before the signal date: 694; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2025-06-04: before 42% (2023 of 4821), after 51% (1046 of 2052). Holds.

## Organisations
- 1263 organisations in the signals, 1262 found as buyers in the corpus (528 exact name, 3 by name inside name, 0 by key words, 731 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-01-14: Samodzielny Publiczny Szpital Kliniczny Nr 1 Im. Prof. Stanisława Szyszko Śląskiego Uniwersytetu Medycznego w Katowicach, 1.2.1 | Dostawa odczynników wraz z dzierżawą analizatorów do badań koagulologicznych | planned start: I - IV kwartał 2025 | in first plan version (2025/BZP 00029504/P/1.2.1). [source](https://ezamowienia.gov.pl/mo-board/api/v1/Board/GetTenderPlanFile?bzpNoticeNumber=2025%2FBZP%2000029504%2F01%2FP)  
  **Predicted** If a supplies line (position 1.2.x) with medical or laboratory words appears in a Polish buyer's procurement plan, expect a BZP notice with CPV 33 or 38 quoting that plan number and position within 180 days of the day the line first appeared. Window closes 2025-07-13.  
  **Happened** 2025-04-08, 84 days later: Samodzielny Publiczny Szpital Kliniczny Nr 1 Im. Prof. Stanisława Szyszko Śląskiego Uniwersytetu Medycznego w Katowicach, DOSTAWA ODCZYNNIKÓW WRAZ Z DZIERŻAWĄ ANALIZATORÓW DO BADAŃ KOAGULOLOGICZNYCH. [bzp:2025/BZP 00180663/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08dd7672-eae4-68cb-8f1b-b600017e28d1)
- **Saw** 2025-01-28: SAMODZIELNY PUBLICZNY ZESPÓŁ OPIEKI ZDROWOTNEJ W USTRZYKACH DOLNYCH, 1.2.1 | Sukcesywne dostawy rękawic chirurgicznych | planned start: II kwartał | in first plan version (2025/BZP 00068210/P/1.2.1). [source](https://ezamowienia.gov.pl/mo-board/api/v1/Board/GetTenderPlanFile?bzpNoticeNumber=2025%2FBZP%2000068210%2F01%2FP)  
  **Predicted** If a supplies line (position 1.2.x) with medical or laboratory words appears in a Polish buyer's procurement plan, expect a BZP notice with CPV 33 or 38 quoting that plan number and position within 180 days of the day the line first appeared. Window closes 2025-07-27.  
  **Happened** 2025-06-16, 139 days later: SAMODZIELNY PUBLICZNY ZESPÓŁ OPIEKI ZDROWOTNEJ W USTRZYKACH DOLNYCH, Sukcesywne dostawy rękawic chirurgicznych i diagnostycznych. [bzp:2025/BZP 00279394/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08ddaca7-ba29-39eb-e710-760001dee417)
- **Saw** 2025-02-13: SAMODZIELNY PUBLICZNY ZAKŁAD OPIEKI ZDROWOTNEJ W KROTOSZYNIE, 1.2.1 | Dostawa sprzętu medycznego jednorazowego ogólnego użytku | planned start: I kwartał | in first plan version (2025/BZP 00103636/P/1.2.1). [source](https://ezamowienia.gov.pl/mo-board/api/v1/Board/GetTenderPlanFile?bzpNoticeNumber=2025%2FBZP%2000103636%2F01%2FP)  
  **Predicted** If a supplies line (position 1.2.x) with medical or laboratory words appears in a Polish buyer's procurement plan, expect a BZP notice with CPV 33 or 38 quoting that plan number and position within 180 days of the day the line first appeared. Window closes 2025-08-12.  
  **Happened** 2025-03-13, 28 days later: SAMODZIELNY PUBLICZNY ZAKŁAD OPIEKI ZDROWOTNEJ W KROTOSZYNIE, Dostawa jednorazowego  sprzętu medycznego ogólnego zastosowania, papierów rejestrujących i elektrod EKG dla SPZOZ w Krotoszynie. [bzp:2025/BZP 00143748/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08dd61fe-0e39-11b0-8f1b-b600017d4223)
- **Saw** 2025-04-30: Beskidzkie Centrum Onkologii - Szpital Miejski im. Jana Pawła II w Bielsku - Białej, 1.2.5 | Dostawa odczynników, kalibratorów, materiałów kontrolnych, zużywalnych i eksploatacyjnych do wykonywania badań parametrów krytycznych wraz z dzierżawą analizatora parametrów krytycznych dla OIOM | planned start: II kwartał | added in plan update no 3 (2025/BZP 00047602/P/1.2.5). [source](https://ezamowienia.gov.pl/mo-board/api/v1/Board/GetTenderPlanFile?bzpNoticeNumber=2025%2FBZP%2000047602%2F03%2FP)  
  **Predicted** If a supplies line (position 1.2.x) with medical or laboratory words appears in a Polish buyer's procurement plan, expect a BZP notice with CPV 33 or 38 quoting that plan number and position within 180 days of the day the line first appeared. Window closes 2025-10-27.  
  **Happened** 2025-05-07, 7 days later: Beskidzkie Centrum Onkologii - Szpital Miejski im. Jana Pawła II w Bielsku - Białej, Dostawa odczynników kalibratorów materiałów kontrolnych oraz materiałów zużywalnych  do wykonywania badań parametrów krytycznych wraz z dzierżawą analizatora dla potrzeb BCO-SM w Bielsku-Białej. [bzp:2025/BZP 00219238/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08dd8d3f-0a75-86a6-eaaa-350001a40735)
- **Saw** 2025-10-13: Szpital Wojewódzki w Bielsku-Białej, 1.2.13 | Dostawa przyrządów używanych na salach operacyjnych - akcesoria do termolezji | planned start: IV kwartał | added in plan update no 13 (2025/BZP 00030845/P/1.2.13). [source](https://ezamowienia.gov.pl/mo-board/api/v1/Board/GetTenderPlanFile?bzpNoticeNumber=2025%2FBZP%2000030845%2F13%2FP)  
  **Predicted** If a supplies line (position 1.2.x) with medical or laboratory words appears in a Polish buyer's procurement plan, expect a BZP notice with CPV 33 or 38 quoting that plan number and position within 180 days of the day the line first appeared. Window closes 2026-04-11.  
  **Happened** 2025-10-15, 2 days later: Szpital Wojewódzki w Bielsku-Białej, 45/25 – Dostawa przyrządów używanych na salach operacyjnych – akcesoria do termolezji. [bzp:2025/BZP 00475185/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08de0bb4-f635-2f2a-342c-650001970fa7)

Signals with no tender (false alarms): 2025-10-16 Samodzielny Publiczny Wojewódzki Szpital Chirurgii Urazowej im. dr. Janusza Daaba w Piekarach Śląskich (2025/BZP 00000032/P/1.2.32); 2025-01-20 Samodzielny Publiczny Zespół Opieki Zdrowotnej w Krasnymstawie (2025/BZP 00046394/P/1.2.17); 2025-09-24 Samodzielny Publiczny Zespół Zakładów Opieki Zdrowotnej w Nisku (2025/BZP 00107079/P/1.2.15).
Tenders with no signal (misses): [ted:824618-2026](https://ted.europa.eu/en/notice/-/detail/824618-2026) 2026-11-27; [ted:824620-2026](https://ted.europa.eu/en/notice/-/detail/824620-2026) 2026-11-27; [ted:824744-2026](https://ted.europa.eu/en/notice/-/detail/824744-2026) 2026-11-27.

## Earlier claim
- {"where": "signals/proof/statutory-plans-europe.md (Poland)", "text": "80% of CPV 33/38 BZP notices cite a plan; notices citing version 01: median 38 days lead, p25 11; many buyers publish or update the plan 0-3 days before the notice"}

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-02 to 2026-11-28; plus lab/corpus_extra/w4pe-pl-bzp-notices.jsonl (259647 tenders). Thresholds: lab/bench.py, top of file.
