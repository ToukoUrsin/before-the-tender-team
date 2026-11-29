# PROVEN: Poland: plan lines that were public at least 30 days before their planned start (cautious rule)

**Idea.** Only trust a plan line that was already public a month or more before the quarter or month the buyer says the tender will start; then watch from one month before that start.
**Rule.** If a below-threshold plan line was first public at least 30 days before its planned start, expect a BZP contract notice quoting that plan number and position between 30 days before and 120 days after the first day of the planned month or quarter.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** Plan postępowań o udzielenie zamówień (Pzp art. 23), Biuletyn Zamówień Publicznych on e-Zamówienia

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 48494 in the file, 47886 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 44%: 20909 of 47886 (95% interval 43% to 44%) |
| Baseline 1: same organisations, random days away from the signal's own window | 98% (organisation level; after the signal: 99%; n=39381) |
| Baseline 2: matched organisations without the signal | 87% (1003 control organisations) |
| Same organisations, same length of time just before the signal | 97% |
| Lift over random days | 1.02 (95% interval 1.01 to 1.02) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.14 (95% interval 1.14 to 1.15) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 58 of 26851 codes ever seen in a notice |
| Lead time (signal to tender) | median 180.0 days; middle half 121.0 to 273.0; 99% at least 30 days ahead (n=20909) |
| Real tenders in scope | 309600; caught 22707 (7.3%); missed 286893 |
| Of those in Viran's dataset | 540 in scope, 0 caught |

## What to tune: how long after the planned start we still wait
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 60 | 47903 | 27% (13003) | 4.4% (13635 of 309600) | 1.02 |
| balanced | 120 | 47886 | 44% (20909) | 7.3% (22707 of 309600) | 1.02 |
| wide | 240 | 47287 | 52% (24563) | 9.0% (27946 of 309600) | 1.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 47886 scoreable signals (need 30)
- PASS **hit rate**: 44%, 95% interval 43% to 44% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 58 of 26851 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.02 (95% interval 1.01 to 1.02) over a baseline of 98%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0.2% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 180.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-02-05: before 44% (14882 of 33574), after 42% (6027 of 14312)

## Leakage
- Signals with any linked tender: 26851. Tender on or before the signal (and none after): 52. Same procedure as the signal: 0. Share not ahead: 0.2%.
- Hits inside 7 days: 8 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 26851; already in a notice on or before the signal date: 58; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2025-02-05: before 44% (14882 of 33574), after 42% (6027 of 14312). Holds.

## Organisations
- 8053 organisations in the signals, 8011 found as buyers in the corpus (4712 exact name, 163 by name inside name, 12 by key words, 3124 by national id); 42 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-01-09: Samodzielny Publiczny Zakład Opieki Zdrowotnej w Działdowie, 1.3.3 | Serwis oprogramowania Simple.ERP | planned start: lipiec | in first plan version (2025/BZP 00016327/P/1.3.3). [source](https://ezamowienia.gov.pl/mo-board/api/v1/Board/GetTenderPlanFile?bzpNoticeNumber=2025%2FBZP%2000016327%2F01%2FP)  
  **Predicted** If a below-threshold plan line was first public at least 30 days before its planned start, expect a BZP contract notice quoting that plan number and position between 30 days before and 120 days after the first day of the planned month or quarter. Window closes 2025-10-29.  
  **Happened** 2025-07-08, 180 days later: Samodzielny Publiczny Zakład Opieki Zdrowotnej w Działdowie, Zapewnienie dostępu do nowych wersji programu Simple.ERP oraz realizacja opieki serwisowej w zakresie eksploatacji produktu. [bzp:2025/BZP 00312890/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08ddbde2-dedf-8939-e769-360001c5ec58)
- **Saw** 2025-01-16: Gmina Miasto Świdnica, 1.3.13 | Utrzymanie sprawności oświetlenia miejskiego stanowiącego własność Gminy Miasto Świdnica w 2025 roku | planned start: III kwartał 2025 | in first plan version (2025/BZP 00038637/P/1.3.13). [source](https://ezamowienia.gov.pl/mo-board/api/v1/Board/GetTenderPlanFile?bzpNoticeNumber=2025%2FBZP%2000038637%2F01%2FP)  
  **Predicted** If a below-threshold plan line was first public at least 30 days before its planned start, expect a BZP contract notice quoting that plan number and position between 30 days before and 120 days after the first day of the planned month or quarter. Window closes 2025-10-29.  
  **Happened** 2025-10-16, 273 days later: Gmina Miasto Świdnica, Utrzymanie sprawności urządzeń oświetlenia miejskiego stanowiącego majątek Gminy Miasto Świdnica w 2026 roku. [bzp:2025/BZP 00478290/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08de0c8e-273d-5251-342c-650001972242)
- **Saw** 2025-02-04: Akademia Marynarki Wojennej im. Bohaterów Westerplatte, 1.1.9 | Budowa systemu klimatyzacji w audytorium budynku nr 600 w systemie zaprojektuj i wybuduj. | planned start: II kwartał | in first plan version (2025/BZP 00088585/P/1.1.9). [source](https://ezamowienia.gov.pl/mo-board/api/v1/Board/GetTenderPlanFile?bzpNoticeNumber=2025%2FBZP%2000088585%2F01%2FP)  
  **Predicted** If a below-threshold plan line was first public at least 30 days before its planned start, expect a BZP contract notice quoting that plan number and position between 30 days before and 120 days after the first day of the planned month or quarter. Window closes 2025-07-30.  
  **Happened** 2025-04-23, 78 days later: Akademia Marynarki Wojennej im. Bohaterów Westerplatte, Budowa systemu klimatyzacji w audytorium budynku nr 600 na terenie Akademii Marynarki Wojennej w Gdyni w systemie „zaprojektuj i wybuduj”. [bzp:2025/BZP 00201771/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08dd8249-06d9-8038-eaaa-350001a39a51)
- **Saw** 2025-02-21: Centrum Onkologii im. prof. Franciszka Łukaszczyka, 1.2.82 | ODCZYNNIKI DO BADAŃ HYBRYDYZACJI | planned start: IV kwartał | in first plan version (2025/BZP 00115946/P/1.2.82). [source](https://ezamowienia.gov.pl/mo-board/api/v1/Board/GetTenderPlanFile?bzpNoticeNumber=2025%2FBZP%2000115946%2F01%2FP)  
  **Predicted** If a below-threshold plan line was first public at least 30 days before its planned start, expect a BZP contract notice quoting that plan number and position between 30 days before and 120 days after the first day of the planned month or quarter. Window closes 2026-01-29.  
  **Happened** 2025-12-29, 311 days later: Centrum Onkologii im. prof. Franciszka Łukaszczyka, Dostawa sond, odczynników i materiałów eksploatacyjnych do wykonywania badań metodą fluorescencyjną hybrydyzacji in situ. [bzp:2025/BZP 00622248/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08de46b9-e6f7-5aca-d6d3-f5000162805c)
- **Saw** 2025-02-26: Wrocławskie Mieszkania Sp. z o. o., 1.1.17 | 55_Termomodernizacja - realizacja robót (balkony), Grunwaldzka 8a | planned start: II kwartał 2025 | in first plan version (2025/BZP 00122238/P/1.1.17). [source](https://ezamowienia.gov.pl/mo-board/api/v1/Board/GetTenderPlanFile?bzpNoticeNumber=2025%2FBZP%2000122238%2F01%2FP)  
  **Predicted** If a below-threshold plan line was first public at least 30 days before its planned start, expect a BZP contract notice quoting that plan number and position between 30 days before and 120 days after the first day of the planned month or quarter. Window closes 2025-07-30.  
  **Happened** 2025-06-27, 121 days later: Wrocławskie Mieszkania Sp. z o. o., Remont budynku mieszkalnego wielorodzinnego przy ul. Grunwaldzkiej 8a, 10a, 12a we Wrocławiu.. [bzp:2025/BZP 00298196/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08ddb585-6fb1-70fe-e769-360001c591f8)

Signals with no tender (false alarms): 2025-01-24 WIGIERSKI  PARK  NARODOWY (2025/BZP 00000062/P/1.1.2); 2025-01-16 Powiat Piotrkowski (2025/BZP 00038139/P/1.3.8); 2025-01-29 Szkoła Podstawowa z dodatkowym nauczaniem języka białoruskiego w Orli (2025/BZP 00074133/P/1.2.1).
Tenders with no signal (misses): [bzp:2026/BZP 00565960/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08df4d3f-0b3a-a320-9ef4-5c0001e812d7) 2026-11-28; [bzp:2026/BZP 00565962/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08df4d49-adde-2857-9ef4-5c0001e812de) 2026-11-28; [bzp:2026/BZP 00565965/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08df4d4b-752e-8c64-9ef4-5c0001e812e1) 2026-11-28.

## Earlier claim
- {"where": "signals/proof/statutory-plans-europe.md (Poland)", "text": "80% of CPV 33/38 BZP notices cite a plan; notices citing version 01: median 38 days lead, p25 11; many buyers publish or update the plan 0-3 days before the notice"}

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-02 to 2026-11-28; plus lab/corpus_extra/w4pe-pl-bzp-notices.jsonl (259647 tenders). Thresholds: lab/bench.py, top of file.
