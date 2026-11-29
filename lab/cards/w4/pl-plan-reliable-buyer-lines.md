# PARTIAL: Poland: first-version plan lines of buyers who delivered last year's plan (out-of-time rule)

**Idea.** Some Polish buyers tender most of what their plan says and some do not; last year's record tells which, before this year's plan is published.
**Rule.** If a below-threshold line is in the first version of a Polish buyer's 2026 plan and the buyer tendered at least 60% of the first-version lines of its 2025 plan, expect a BZP contract notice quoting that plan number and position within 240 days of the plan's publication.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** Plan postępowań o udzielenie zamówień (Pzp art. 23), Biuletyn Zamówień Publicznych on e-Zamówienia

**Verdict: PARTIAL.** fails: complete signal list (only signals already matched to a tender: no hit rate can be computed); fails: hit rate (60%, 95% interval 59% to 61% (lower end must reach 10%); not a hit rate, the list holds only signals someone already matched)

| | |
|---|---|
| Signals | 33004 in the file, 8912 can be scored (window closed, source link present, inside the corpus) **matched pairs only: no hit rate** |
| A matching tender followed | 60%: 5370 of 8912 (95% interval 59% to 61%) |
| Baseline 1: same organisations, random days away from the signal's own window | 100% (organisation level; after the signal: 99%; n=6115) |
| Baseline 2: matched organisations without the signal | 93% (1423 control organisations) |
| Same organisations, same length of time just before the signal | 100% |
| Lift over random days | 1.00 (95% interval 0.99 to 1.00) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.07 (95% interval 1.06 to 1.08) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 245 of 19106 codes ever seen in a notice |
| Lead time (signal to tender) | median 83.0 days; middle half 39.0 to 147.0; 80% at least 30 days ahead (n=5370) |
| Real tenders in scope | 85186; caught 6289 (7.4%); missed 78897 |
| Of those in Viran's dataset | 352 in scope, 0 caught |

## What to tune: share of last year's plan lines the buyer really tendered
Fewer false alarms: raise the confidence threshold: keep only the signals the source or the extraction is sure about. Fewer misses: lower the confidence threshold.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 0.8 | 1821 | 66% (1209) | 1.6% (1395 of 85186) | 0.99 |
| balanced | 0.6 | 8912 | 60% (5370) | 7.4% (6289 of 85186) | 1.00 |
| wide | 0.4 | 21181 | 54% (11410) | 16% (13476 of 85186) | 1.00 |

## Checks
- FAIL **complete signal list**: only signals already matched to a tender: no hit rate can be computed
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 8912 scoreable signals (need 30)
- FAIL **hit rate**: 60%, 95% interval 59% to 61% (lower end must reach 10%); not a hit rate, the list holds only signals someone already matched
- PASS **the code is not in tenders before the signal**: 245 of 19106 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.00 (95% interval 0.99 to 1.00) over a baseline of 100%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 1.1% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 83.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-01-26: before 60% (3793 of 6328), after 61% (1577 of 2584)

## Leakage
- Signals with any linked tender: 19106. Tender on or before the signal (and none after): 208. Same procedure as the signal: 0. Share not ahead: 1.1%.
- Hits inside 7 days: 240 (4.5%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 19106; already in a notice on or before the signal date: 245; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2026-01-26: before 60% (3793 of 6328), after 61% (1577 of 2584). Holds.

## Organisations
- 2852 organisations in the signals, 2844 found as buyers in the corpus (1337 exact name, 11 by name inside name, 2 by key words, 1494 by national id); 8 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2026-01-08: Centrum Pomocy Społecznej Dzielnicy Śródmieście im. prof. Andrzeja Tymowskiego, 1.2.3 | Dostawy ryb | planned start: I kwartał | buyer tendered 24 of 37 first-version lines of its 2025 plan within 240 days (2026/BZP 00013093/P/1.2.3). [source](https://ezamowienia.gov.pl/mo-board/api/v1/Board/GetTenderPlanFile?bzpNoticeNumber=2026%2FBZP%2000013093%2F01%2FP)  
  **Predicted** If a below-threshold line is in the first version of a Polish buyer's 2026 plan and the buyer tendered at least 60% of the first-version lines of its 2025 plan, expect a BZP contract notice quoting that plan number and position within 240 days of the plan's publication. Window closes 2026-09-05.  
  **Happened** 2026-02-16, 39 days later: Centrum Pomocy Społecznej Dzielnicy Śródmieście im. prof. Andrzeja Tymowskiego, Dostawy świeżego pieczywa, ciast i wyrobów ciastkarskich, ryb wykonywane sukcesywnie w okresie 12 miesięcy. [bzp:2026/BZP 00112040/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08de6d38-a6a4-402b-056e-e50001ab7523)
- **Saw** 2026-01-15: Powiat Gdański, 1.3.1 | Wykonanie usługi związanej z zagospodarowaniem terenów zieleni w pasach drogowych dróg powiatowych położonych na terenie Powiatu Gdańskiego | planned start: I kwartał 2026 | buyer tendered 27 of 39 first-version lines of its 2025 plan within 240 days (2026/BZP 00039390/P/1.3.1). [source](https://ezamowienia.gov.pl/mo-board/api/v1/Board/GetTenderPlanFile?bzpNoticeNumber=2026%2FBZP%2000039390%2F01%2FP)  
  **Predicted** If a below-threshold line is in the first version of a Polish buyer's 2026 plan and the buyer tendered at least 60% of the first-version lines of its 2025 plan, expect a BZP contract notice quoting that plan number and position within 240 days of the plan's publication. Window closes 2026-09-12.  
  **Happened** 2026-01-30, 15 days later: Powiat Gdański, Wykonanie usługi związanej z zagospodarowaniem terenów zieleni w pasach drogowych dróg powiatowych położonych na terenie Powiatu Gdańskiego w 2026 roku. [bzp:2026/BZP 00083739/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08de5fe2-966b-ece2-4c32-fc0001f11870)
- **Saw** 2026-01-16: POWIAT CHEŁMIŃSKI, 1.3.1 | Pełnienie nadzoru inwestorskiego nad realizacją inwestycji pn. Rozbudowa drogi powiatowej nr 1627C Unisław – Żygląd, Etap I – odcinek 1 | planned start: II kwartał | buyer tendered 7 of 9 first-version lines of its 2025 plan within 240 days (2026/BZP 00043998/P/1.3.1). [source](https://ezamowienia.gov.pl/mo-board/api/v1/Board/GetTenderPlanFile?bzpNoticeNumber=2026%2FBZP%2000043998%2F01%2FP)  
  **Predicted** If a below-threshold line is in the first version of a Polish buyer's 2026 plan and the buyer tendered at least 60% of the first-version lines of its 2025 plan, expect a BZP contract notice quoting that plan number and position within 240 days of the plan's publication. Window closes 2026-09-13.  
  **Happened** 2026-04-09, 83 days later: POWIAT CHEŁMIŃSKI, Pełnienie nadzoru inwestorskiego nad realizacją inwestycji pn. "Rozbudowa drogi powiatowej nr 1627C Unisław – Żygląd, Etap I – odcinek 1”. [bzp:2026/BZP 00190366/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08de960c-bf30-b764-5fad-95000119679f)
- **Saw** 2026-01-29: SZKOŁA ASPIRANTÓW PAŃSTWOWEJ STRAŻY POŻARNEJ, 1.2.3 | Dostawa warzyw i owoców dla Szkoły Aspirantów Państwowej Straży Pożarnej w Krakowie | planned start: II kwartał 2026 r. | buyer tendered 13 of 20 first-version lines of its 2025 plan within 240 days (2026/BZP 00080411/P/1.2.3). [source](https://ezamowienia.gov.pl/mo-board/api/v1/Board/GetTenderPlanFile?bzpNoticeNumber=2026%2FBZP%2000080411%2F01%2FP)  
  **Predicted** If a below-threshold line is in the first version of a Polish buyer's 2026 plan and the buyer tendered at least 60% of the first-version lines of its 2025 plan, expect a BZP contract notice quoting that plan number and position within 240 days of the plan's publication. Window closes 2026-09-26.  
  **Happened** 2026-06-25, 147 days later: SZKOŁA ASPIRANTÓW PAŃSTWOWEJ STRAŻY POŻARNEJ, Dostawa warzyw i owoców dla Szkoły Aspirantów Państwowej Straży Pożarnej w Krakowie. [bzp:2026/BZP 00309473/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08ded2c9-3a4c-f290-92be-eb0001c2475b)
- **Saw** 2026-02-13: GENERALNA DYREKCJA OCHRONY ŚRODOWISKA, 1.3.30 | Usługa organizacji jednodniowego szkolenia dla rdoóś oraz organów centralnych w zakresie strategicznej oceny oddziaływania na środowisko - ze środków NFOŚiGW | planned start: II/III kwartał | buyer tendered 14 of 19 first-version lines of its 2025 plan within 240 days (2026/BZP 00110326/P/1.3.30). [source](https://ezamowienia.gov.pl/mo-board/api/v1/Board/GetTenderPlanFile?bzpNoticeNumber=2026%2FBZP%2000110326%2F01%2FP)  
  **Predicted** If a below-threshold line is in the first version of a Polish buyer's 2026 plan and the buyer tendered at least 60% of the first-version lines of its 2025 plan, expect a BZP contract notice quoting that plan number and position within 240 days of the plan's publication. Window closes 2026-10-11.  
  **Happened** 2026-08-26, 194 days later: GENERALNA DYREKCJA OCHRONY ŚRODOWISKA, Organizacja i obsługa warsztatów dla pracowników regionalnych dyrekcji ochrony środowiska z zakresu prowadzenia postępowań strategicznych i transgranicznych ooś.. [bzp:2026/BZP 00407966/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08df035a-b888-c9f9-ab56-940001283b1f)

Signals with no tender (false alarms): 2026-01-02 Gmina Pawonków (2026/BZP 00000368/P/1.1.1); 2026-01-15 Powiat Świecki (2026/BZP 00036489/P/1.2.2); 2026-01-22 Wielkopolski Ośrodek Doradztwa Rolniczego w Poznaniu (2026/BZP 00060315/P/1.2.1).
Tenders with no signal (misses): [bzp:2026/BZP 00565960/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08df4d3f-0b3a-a320-9ef4-5c0001e812d7) 2026-11-28; [bzp:2026/BZP 00565962/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08df4d49-adde-2857-9ef4-5c0001e812de) 2026-11-28; [bzp:2026/BZP 00565965/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08df4d4b-752e-8c64-9ef4-5c0001e812e1) 2026-11-28.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-02 to 2026-11-28; plus lab/corpus_extra/w4pe-pl-bzp-notices.jsonl (259647 tenders). Thresholds: lab/bench.py, top of file.
