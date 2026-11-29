# PROVEN: Poland: lines of the FIRST version of each yearly procurement plan (BZP), all sectors

**Idea.** Read a Polish buyer's plan on the day it is first published: each line is a tender that should come out during the year, quoting the plan number and the line number.
**Rule.** If a below-threshold line is in the first published version of a Polish buyer's procurement plan, expect a BZP contract notice quoting that plan number and position within 240 days of the plan's publication.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** Plan postępowań o udzielenie zamówień (Pzp art. 23), Biuletyn Zamówień Publicznych on e-Zamówienia

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 81949 in the file, 81885 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 45%: 37230 of 81885 (95% interval 45% to 46%) |
| Baseline 1: same organisations, random days away from the signal's own window | 99% (organisation level; after the signal: 99%; n=50187) |
| Baseline 2: matched organisations without the signal | 87% (906 control organisations) |
| Same organisations, same length of time just before the signal | 93% |
| Lift over random days | 1.01 (95% interval 1.00 to 1.01) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.14 (95% interval 1.14 to 1.15) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 1955 of 49748 codes ever seen in a notice |
| Lead time (signal to tender) | median 84.0 days; middle half 35.0 to 149.0; 78% at least 30 days ahead (n=37230) |
| Real tenders in scope | 328094; caught 43617 (13%); missed 284477 |
| Of those in Viran's dataset | 594 in scope, 0 caught |

## What to tune: how long we wait for the notice after the plan is first published
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 120 | 81885 | 29% (23905) | 8.0% (26263 of 328094) | 1.00 |
| balanced | 240 | 81885 | 45% (37230) | 13% (43617 of 328094) | 1.01 |
| wide | 365 | 78789 | 59% (46423) | 17% (56967 of 328094) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 81885 scoreable signals (need 30)
- PASS **hit rate**: 45%, 95% interval 45% to 46% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 1955 of 49748 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.01 (95% interval 1.00 to 1.01) over a baseline of 99%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 3.1% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 84.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-02-07: before 46% (26532 of 57365), after 44% (10698 of 24520)

## Leakage
- Signals with any linked tender: 49748. Tender on or before the signal (and none after): 1562. Same procedure as the signal: 0. Share not ahead: 3.1%.
- Hits inside 7 days: 2629 (7.1%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 49748; already in a notice on or before the signal date: 1955; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2025-02-07: before 46% (26532 of 57365), after 44% (10698 of 24520). Holds.

## Organisations
- 12003 organisations in the signals, 11922 found as buyers in the corpus (8120 exact name, 229 by name inside name, 17 by key words, 3556 by national id); 81 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-01-02: Miasto Gliwice, 1.1.27 | Montaż 2 latarni solarnych na ul. Jeziornej w rejonie wjazdu od ul. Spacerowej w systemie zaprojektuj i wybuduj wniosek nr 259 w ramach GBO2025 | planned start: I kwartał | in first plan version (2025/BZP 00002670/P/1.1.27). [source](https://ezamowienia.gov.pl/mo-board/api/v1/Board/GetTenderPlanFile?bzpNoticeNumber=2025%2FBZP%2000002670%2F01%2FP)  
  **Predicted** If a below-threshold line is in the first published version of a Polish buyer's procurement plan, expect a BZP contract notice quoting that plan number and position within 240 days of the plan's publication. Window closes 2025-08-30.  
  **Happened** 2025-02-06, 35 days later: Miasto Gliwice, Montaż 2 latarni solarnych na ul. Jeziornej w rejonie wjazdu od ul. Spacerowej w systemie zaprojektuj i wybuduj wniosek nr 259 w ramach GBO2025. [bzp:2025/BZP 00093409/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08dd46bc-7ee9-c720-8f1b-b600017c0673)
- **Saw** 2025-01-02: Politechnika Śląska, 1.3.1 | Organizacja pobytu uczestników XV Międzynarodowej Konferencji Procesów Membranowych i Separacyjnych i X Konferencji Membranowej Krajów Wyszehradzkich - PERMEA 2025 - Gr. U193 | planned start: I kwartał 2025 r. | in first plan version (2025/BZP 00002645/P/1.3.1). [source](https://ezamowienia.gov.pl/mo-board/api/v1/Board/GetTenderPlanFile?bzpNoticeNumber=2025%2FBZP%2000002645%2F01%2FP)  
  **Predicted** If a below-threshold line is in the first published version of a Polish buyer's procurement plan, expect a BZP contract notice quoting that plan number and position within 240 days of the plan's publication. Window closes 2025-08-30.  
  **Happened** 2025-01-13, 11 days later: Politechnika Śląska, Organizacja pobytu uczestników XV Międzynarodowej Konferencji Procesów Membranowych i Separacyjnych i X Konferencji Membranowej Krajów Wyszehradzkich - PERMEA 2025, znak sprawy: DZPZ.283.2.2025.AP. [bzp:2025/BZP 00024876/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08dd33a0-b8cc-8f09-aa0d-d80001d42d71)
- **Saw** 2025-01-16: POWIATOWY ZARZĄD DRÓG W KOLNIE, 1.1.3 | Rozbudowa drogi powiatowej nr 1898B na odcinku Mały Płock-Mściwuje | planned start: I-II kwartał | in first plan version (2025/BZP 00039653/P/1.1.3). [source](https://ezamowienia.gov.pl/mo-board/api/v1/Board/GetTenderPlanFile?bzpNoticeNumber=2025%2FBZP%2000039653%2F01%2FP)  
  **Predicted** If a below-threshold line is in the first published version of a Polish buyer's procurement plan, expect a BZP contract notice quoting that plan number and position within 240 days of the plan's publication. Window closes 2025-09-13.  
  **Happened** 2025-04-10, 84 days later: POWIATOWY ZARZĄD DRÓG W KOLNIE, Rozbudowa drogi powiatowej nr 1898B na odcinku Mały Płock – Mściwuje. [bzp:2025/BZP 00184598/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08dd7800-105e-2755-8f1b-b600017e415b)
- **Saw** 2025-01-29: Szkoła Podstawowa z dodatkowym nauczaniem języka białoruskiego w Orli, 1.2.1 | dostawa pelletu drzewnego do kotłowni szkoły | planned start: II kwartał | in first plan version (2025/BZP 00074133/P/1.2.1). [source](https://ezamowienia.gov.pl/mo-board/api/v1/Board/GetTenderPlanFile?bzpNoticeNumber=2025%2FBZP%2000074133%2F01%2FP)  
  **Predicted** If a below-threshold line is in the first published version of a Polish buyer's procurement plan, expect a BZP contract notice quoting that plan number and position within 240 days of the plan's publication. Window closes 2025-09-26.  
  **Happened** 2025-08-14, 197 days later: Szkoła Podstawowa z dodatkowym nauczaniem języka białoruskiego w Orli, Dostawa pelletu drzewnego do Szkoły Podstawowej z dodatkowym nauczaniem języka białoruskiego w Orli w sezonie grzewczym 2025/2026. [bzp:2025/BZP 00376865/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08dddb1f-6ef4-c642-e769-360001c77094)
- **Saw** 2025-12-22: SP ZOZ WSPR w Białymstoku, 1.3.1 | Wsparcie techniczne | planned start: 2 kwartał | in first plan version (2025/BZP 00615889/P/1.3.1). [source](https://ezamowienia.gov.pl/mo-board/api/v1/Board/GetTenderPlanFile?bzpNoticeNumber=2025%2FBZP%2000615889%2F01%2FP)  
  **Predicted** If a below-threshold line is in the first published version of a Polish buyer's procurement plan, expect a BZP contract notice quoting that plan number and position within 240 days of the plan's publication. Window closes 2026-08-19.  
  **Happened** 2026-05-20, 149 days later: SP ZOZ WSPR w Białymstoku, Usługa wsparcia technicznego. [bzp:2026/BZP 00253545/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08deb66f-6b52-317e-5fad-950001835a98)

Signals with no tender (false alarms): 2025-01-02 WIGIERSKI  PARK  NARODOWY (2025/BZP 00000062/P/1.1.1); 2025-01-16 Gmina Miejska Pruszcz Gdański (2025/BZP 00039637/P/1.2.1); 2025-02-05 Zachodniopomorski Komendant Wojewódzki Państwowej Straży Pożarnej (2025/BZP 00089935/P/1.2.2).
Tenders with no signal (misses): [bzp:2026/BZP 00565960/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08df4d3f-0b3a-a320-9ef4-5c0001e812d7) 2026-11-28; [bzp:2026/BZP 00565962/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08df4d49-adde-2857-9ef4-5c0001e812de) 2026-11-28; [bzp:2026/BZP 00565965/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08df4d4b-752e-8c64-9ef4-5c0001e812e1) 2026-11-28.

## Earlier claim
- {"where": "signals/proof/statutory-plans-europe.md (Poland)", "text": "80% of CPV 33/38 BZP notices cite a plan; notices citing version 01: median 38 days lead, p25 11; many buyers publish or update the plan 0-3 days before the notice"}

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-02 to 2026-11-28; plus lab/corpus_extra/w4pe-pl-bzp-notices.jsonl (259647 tenders). Thresholds: lab/bench.py, top of file.
