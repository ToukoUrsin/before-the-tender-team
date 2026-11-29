# PARTIAL: Poland, September 2024 flood: gmina or powiat inside the state-of-disaster area, award without a call naming the flood in the national bulletin

**Idea.** The regulation names the area; the local governments inside it buy the first repairs without a call (wolna ręka, negotiation without notice) and publish a result notice in the national bulletin.
**Rule.** If a gmina or powiat lies in the area named in the state-of-disaster regulation, expect a result notice of an award without a call from it in the national bulletin that names the flood within 180 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Rozporządzenie Rady Ministrów of 16 September 2024 introducing the state of natural disaster, and its amendments of 17, 20, 21 and 25 September 2024 (Dz.U. 2024 poz. 1365, 1380, 1392, 1394, 1412)

**Verdict: PARTIAL.** fails: hit rate (11%, 95% interval 7.0% to 16% (lower end must reach 10%)); fails: beats matched organisations without the signal (lift 0.16 (95% interval 0.11 to 0.24) over a baseline of 67%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 198 in the file, 198 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 11%: 21 of 198 (95% interval 7.0% to 16%) |
| Baseline 1: same organisations, random days away from the signal's own window | 1.1% (organisation level; after the signal: 11%; n=198) |
| Baseline 2: matched organisations without the signal | 67% (3 control organisations) |
| Same organisations, same length of time just before the signal | 0% |
| Lift over random days | 8.05 (95% interval 2.29 to 28.29) |
| Lift over matched organisations | 0.16 (95% interval 0.11 to 0.24) |
| Lead time (signal to tender) | median 66.0 days; middle half 43.0 to 87.0; 86% at least 30 days ahead (n=21) |
| Real tenders in scope | 83; caught 47 (57%); missed 36 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 198 | 8.1% (16) | 34% (28 of 83) | 6.53 |
| balanced | 180 | 198 | 11% (21) | 57% (47 of 83) | 8.05 |
| wide | 730 | 198 | 15% (29) | 96% (80 of 83) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 198 scoreable signals (need 30)
- FAIL **hit rate**: 11%, 95% interval 7.0% to 16% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 8.05 (95% interval 2.29 to 28.29) over a baseline of 1.1%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 0.16 (95% interval 0.11 to 0.24) over a baseline of 67%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 66.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-09-17: before 10% (16 of 157), after 12% (5 of 41)

## Leakage
- Signals with any linked tender: 32. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-09-17: before 10% (16 of 157), after 12% (5 of 41). Holds.

## Organisations
- 198 organisations in the signals, 198 found as buyers in the corpus (197 exact name, 0 by name inside name, 1 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-09-16: Gmina Czechowice-Dziedzice (powiat bielski), State of natural disaster, flood of September 2024 (Dz.U. 2024 poz. 1365): area named in the regulation: powiat bielski; body: Gmina Czechowice-Dziedzice (powiat bielski). [source](https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU20240001365)  
  **Predicted** If a gmina or powiat lies in the area named in the state-of-disaster regulation, expect a result notice of an award without a call from it in the national bulletin that names the flood within 180 days. Window closes 2025-03-15.  
  **Happened** 2024-11-21, 66 days later: Gmina Czechowice-Dziedzice (powiat bielski), Świadczenie usługi w zakresie usunięciu i zagospodarowania odpadów powstałych w wyniku klęski żywiołowej w postaci powodzi  z września 2024 r. i jej skutków.. [bzp:2024/BZP 00609348/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08dd0a4b-1eee-1b93-985c-bb0001350f80)
- **Saw** 2024-09-16: Gmina Lądek-Zdrój (powiat kłodzki), State of natural disaster, flood of September 2024 (Dz.U. 2024 poz. 1365): area named in the regulation: powiat kłodzki; body: Gmina Lądek-Zdrój (powiat kłodzki). [source](https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU20240001365)  
  **Predicted** If a gmina or powiat lies in the area named in the state-of-disaster regulation, expect a result notice of an award without a call from it in the national bulletin that names the flood within 180 days. Window closes 2025-03-15.  
  **Happened** 2024-12-12, 87 days later: Gmina Lądek-Zdrój (powiat kłodzki), Odbudowa sieci wodociągowej w Stójkowie. [bzp:2024/BZP 00650407/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08dd1ac8-8481-5a62-a8d2-3c0001586129)
- **Saw** 2024-09-17: Gmina Lewin Brzeski (powiat brzeski), State of natural disaster, flood of September 2024 (Dz.U. 2024 poz. 1380): area named in the regulation: powiat brzeski; body: Gmina Lewin Brzeski (powiat brzeski). [source](https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU20240001380)  
  **Predicted** If a gmina or powiat lies in the area named in the state-of-disaster regulation, expect a result notice of an award without a call from it in the national bulletin that names the flood within 180 days. Window closes 2025-03-16.  
  **Happened** 2024-10-30, 43 days later: Gmina Lewin Brzeski (powiat brzeski), PRZEBUDOWY DROGI GMINNEJ W MIEJSCOWOŚCI KANTOROWICE. [bzp:2024/BZP 00570397/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08dcf8b2-14cd-0b05-985c-bb0001342372)
- **Saw** 2024-09-20: Gmina Bolesławiec (powiat bolesławiecki), State of natural disaster, flood of September 2024 (Dz.U. 2024 poz. 1392): area named in the regulation: powiat bolesławiecki; body: Gmina Bolesławiec (powiat bolesławiecki). [source](https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU20240001392)  
  **Predicted** If a gmina or powiat lies in the area named in the state-of-disaster regulation, expect a result notice of an award without a call from it in the national bulletin that names the flood within 180 days. Window closes 2025-03-19.  
  **Happened** 2024-10-18, 28 days later: Gmina Bolesławiec (powiat bolesławiecki), Usuwanie skutków zdarzeń spowodowanych wystąpieniem powodzi na terenie Gminy Bolesławiec. [bzp:2024/BZP 00553796/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08dcef78-5a1c-fc56-985c-bb0001c78d0a)
- **Saw** 2024-09-21: Gmina Zgorzelec (powiat zgorzelecki), State of natural disaster, flood of September 2024 (Dz.U. 2024 poz. 1394): area named in the regulation: powiat zgorzelecki; body: Gmina Zgorzelec (powiat zgorzelecki). [source](https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU20240001394)  
  **Predicted** If a gmina or powiat lies in the area named in the state-of-disaster regulation, expect a result notice of an award without a call from it in the national bulletin that names the flood within 180 days. Window closes 2025-03-20.  
  **Happened** 2024-12-30, 100 days later: Gmina Zgorzelec (powiat zgorzelecki), „Remont przepustów 4 szt. na drogach publicznych w Jerzmankach nr 109123D, 109124D, 109131D, działka nr 329”. [bzp:2024/BZP 00675958/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08dd28ab-6fc5-2d50-aa0d-d80001d38e48)

Signals with no tender (false alarms): 2024-09-20 Gmina Gromadka (powiat bolesławiecki); 2024-09-16 Gmina Mieroszów (powiat wałbrzyski); 2024-09-17 Gmina Tarnów Opolski (powiat opolski).
Tenders with no signal (misses): [bzp:2026/BZP 00527705/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08df3c01-4620-9de3-c1c5-d5000193dbaa) 2026-11-06; [bzp:2026/BZP 00510742/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08df3650-6f85-8ab3-e2d6-6b000120a91e) 2026-10-30; [bzp:2026/BZP 00496146/01](https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08df2e8d-7fd8-9fb9-701a-d0000155f2b3) 2026-10-20.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-09-01 to 2026-11-27; plus lab/corpus_extra/w4sa-disasters-pl-bzp.jsonl (35866 tenders). Thresholds: lab/bench.py, top of file.
