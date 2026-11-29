# PROVEN: Poland: medical and laboratory supply lines of the FIRST version of each yearly procurement plan (BZP)

**Idea.** Read a Polish buyer's plan on the day it is first published: each supplies line naming medical or laboratory goods should come out as a CPV 33/38 tender during the year.
**Rule.** If a supplies line (1.2.x) with medical or laboratory words is in the first published version of a Polish buyer's procurement plan, expect a BZP notice with CPV 33 or 38 quoting that plan number and position within 240 days of the plan's publication.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** Plan postępowań o udzielenie zamówień (Pzp art. 23), Biuletyn Zamówień Publicznych on e-Zamówienia

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 4189 in the file, 4176 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 45%: 1899 of 4176 (95% interval 44% to 47%) |
| Baseline 1: same organisations, random days away from the signal's own window | 96% (organisation level; after the signal: 97%; n=4037) |
| Baseline 2: matched organisations without the signal | 85% (458 control organisations) |
| Same organisations, same length of time just before the signal | 94% |
| Lift over random days | 1.01 (95% interval 1.01 to 1.02) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.15 (95% interval 1.13 to 1.16) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 63 of 2418 codes ever seen in a notice |
| Lead time (signal to tender) | median 84.0 days; middle half 34.0 to 151.0; 77% at least 30 days ahead (n=1899) |
| Real tenders in scope | 43201; caught 1980 (4.6%); missed 41221 |
| Of those in Viran's dataset | 155 in scope, 0 caught |

## What to tune: how long we wait for the notice after the plan is first published
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 120 | 4176 | 29% (1202) | 2.6% (1145 of 43201) | 1.01 |
| balanced | 240 | 4176 | 45% (1899) | 4.6% (1980 of 43201) | 1.01 |
| wide | 365 | 4024 | 57% (2294) | 5.9% (2567 of 43201) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 4176 scoreable signals (need 30)
- PASS **hit rate**: 45%, 95% interval 44% to 47% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 63 of 2418 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.01 (95% interval 1.01 to 1.02) over a baseline of 96%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 1.7% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 84.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-02-28: before 49% (1442 of 2948), after 37% (457 of 1228)

## Leakage
- Signals with any linked tender: 2418. Tender on or before the signal (and none after): 41. Same procedure as the signal: 0. Share not ahead: 1.7%.
- Hits inside 7 days: 135 (7.1%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 2418; already in a notice on or before the signal date: 63; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2025-02-28: before 49% (1442 of 2948), after 37% (457 of 1228). Holds.

## Organisations
- 945 organisations in the signals, 944 found as buyers in the corpus (383 exact name, 2 by name inside name, 0 by key words, 559 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-01-09: Uniwersyteckie Centrum Stomatologii Śląskiego Uniwersytetu Medycznego sp. z o.o., 1.2.2 | Sukcesywna dostawa leków i znieczuleń | planned start: I kw | in first plan version (2025/BZP 00020273/P/1.2.2). [source](https://ezamowienia.gov.pl/mo-board/api/v1/Board/GetTenderPlanFile?bzpNoticeNumber=2025%2FBZP%2000020273%2F01%2FP)  
  **Predicted** If a supplies line (1.2.x) with medical or laboratory words is in the first published version of a Polish buyer's procurement plan, expect a BZP notice with CPV 33 or 38 quoting that plan number and position within 240 days of the plan's publication. Window closes 2025-09-06.  
  **Happened** 2025-04-03, 84 days later: Uniwersyteckie Centrum Stomatologii Śląskiego Uniwersytetu Medycznego sp. z o.o., Sukcesywna dostawa materiałów jednorazowego użytku oraz leków i znieczuleń. [bzp:2025/BZP 00176237/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08dd72e0-676e-39e9-8f1b-b600017e0b7c)
- **Saw** 2025-01-24: KLINICZNE CENTRUM GINEKOLOGII, POŁOŻNICTWA I NEONATOLOGII W OPOLU, 1.2.1 | Rękawice diagnostyczne i chirurgiczne | planned start: I kwartał | in first plan version (2025/BZP 00060774/P/1.2.1). [source](https://ezamowienia.gov.pl/mo-board/api/v1/Board/GetTenderPlanFile?bzpNoticeNumber=2025%2FBZP%2000060774%2F01%2FP)  
  **Predicted** If a supplies line (1.2.x) with medical or laboratory words is in the first published version of a Polish buyer's procurement plan, expect a BZP notice with CPV 33 or 38 quoting that plan number and position within 240 days of the plan's publication. Window closes 2025-09-21.  
  **Happened** 2025-02-27, 34 days later: KLINICZNE CENTRUM GINEKOLOGII, POŁOŻNICTWA I NEONATOLOGII W OPOLU, Zakup wraz z dostawą rękawic diagnostycznych i chirurgicznych (z podziałem na 3 zadania). [bzp:2025/BZP 00122804/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08dd570b-6859-9030-8f1b-b600017cbf91)
- **Saw** 2025-01-31: Katowickie Centrum Onkologii, 1.2.13 | Zakup i dostarczanie systemu zakniętego do przygotowywania i podaży leków cytostatycznych | planned start: III kwartał | in first plan version (2025/BZP 00083623/P/1.2.13). [source](https://ezamowienia.gov.pl/mo-board/api/v1/Board/GetTenderPlanFile?bzpNoticeNumber=2025%2FBZP%2000083623%2F01%2FP)  
  **Predicted** If a supplies line (1.2.x) with medical or laboratory words is in the first published version of a Polish buyer's procurement plan, expect a BZP notice with CPV 33 or 38 quoting that plan number and position within 240 days of the plan's publication. Window closes 2025-09-28.  
  **Happened** 2025-08-20, 201 days later: Katowickie Centrum Onkologii, Zakup i dostarczanie systemu zamkniętego do przygotowania i podaży leków cytostatycznych. [bzp:2025/BZP 00382745/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08dddfc9-8c67-4253-e769-360001c79468)
- **Saw** 2025-02-13: SAMODZIELNY PUBLICZNY ZAKŁAD OPIEKI ZDROWOTNEJ W KROTOSZYNIE, 1.2.17 | Dostawa odczynników do gazometrii | planned start: III kwartał | in first plan version (2025/BZP 00103636/P/1.2.17). [source](https://ezamowienia.gov.pl/mo-board/api/v1/Board/GetTenderPlanFile?bzpNoticeNumber=2025%2FBZP%2000103636%2F01%2FP)  
  **Predicted** If a supplies line (1.2.x) with medical or laboratory words is in the first published version of a Polish buyer's procurement plan, expect a BZP notice with CPV 33 or 38 quoting that plan number and position within 240 days of the plan's publication. Window closes 2025-10-11.  
  **Happened** 2025-07-14, 151 days later: SAMODZIELNY PUBLICZNY ZAKŁAD OPIEKI ZDROWOTNEJ W KROTOSZYNIE, Dostawa odczynników, materiałów kontrolnych i zużywalnych na 42 600 oznaczeń wraz z dzierżawą 2 aparatów do gazometrii dla SPZOZ w Krotoszynie. [bzp:2025/BZP 00323217/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08ddc2a7-9989-8937-e769-360001c629b7)
- **Saw** 2025-02-17: INSTYTUT IMMUNOLOGII I TERAPII DOŚWIADCZALNEJ IM.LUDWIKA HIRSZFELDA PAN WE WROCŁAWIU, 1.2.1 | Dostawa aparatury kontrolno-badawczej | planned start: I kwartał | in first plan version (2025/BZP 00107573/P/1.2.1). [source](https://ezamowienia.gov.pl/mo-board/api/v1/Board/GetTenderPlanFile?bzpNoticeNumber=2025%2FBZP%2000107573%2F01%2FP)  
  **Predicted** If a supplies line (1.2.x) with medical or laboratory words is in the first published version of a Polish buyer's procurement plan, expect a BZP notice with CPV 33 or 38 quoting that plan number and position within 240 days of the plan's publication. Window closes 2025-10-15.  
  **Happened** 2025-02-27, 10 days later: INSTYTUT IMMUNOLOGII I TERAPII DOŚWIADCZALNEJ IM.LUDWIKA HIRSZFELDA PAN WE WROCŁAWIU, Dostawa aparatury kontrolno-badawczej niezbędnej do realizacji grantu OPUS27 - powtórka. [bzp:2025/BZP 00123687/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08dd5726-1614-5de2-8f1b-b600017cc3e5)

Signals with no tender (false alarms): 2025-01-02 Szpital Specjalistyczny im. Henryka Klimontowicza w Gorlicach (2025/BZP 00000140/P/1.2.5); 2025-01-22 SPECJALISTYCZNY SZPITAL WOJEWÓDZKI W CIECHANOWIE (2025/BZP 00054085/P/1.2.3); 2025-03-03 GMINA TRZCIŃSKO-ZDRÓJ (2025/BZP 00128644/P/1.2.11).
Tenders with no signal (misses): [ted:824618-2026](https://ted.europa.eu/en/notice/-/detail/824618-2026) 2026-11-27; [ted:824620-2026](https://ted.europa.eu/en/notice/-/detail/824620-2026) 2026-11-27; [ted:824744-2026](https://ted.europa.eu/en/notice/-/detail/824744-2026) 2026-11-27.

## Earlier claim
- {"where": "signals/proof/statutory-plans-europe.md (Poland)", "text": "80% of CPV 33/38 BZP notices cite a plan; notices citing version 01: median 38 days lead, p25 11; many buyers publish or update the plan 0-3 days before the notice"}

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-02 to 2026-11-28; plus lab/corpus_extra/w4pe-pl-bzp-notices.jsonl (259647 tenders). Thresholds: lab/bench.py, top of file.
