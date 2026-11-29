# PARTIAL: Ukraine: plans ahead of their start month, construction works (CPV 45)

**Idea.** The buyer must publish a plan line before it can open the tender; the question is how long before.
**Rule.** If a Ukrainian buyer publishes a Prozorro plan with a competitive procedure type and CPV 45 whose planned start month begins after the publication day, expect the tender that cites this plan within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** Prozorro plans (public API)

**Verdict: PARTIAL.** fails: the code is not in tenders before the signal (9 of 44 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)); fails: signal really ahead of the tender (20% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%))

| | |
|---|---|
| Signals | 63 in the file, 34 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 65%: 22 of 34 (95% interval 48% to 79%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | 22% (31 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | 2.90 (95% interval 1.52 to 5.54) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 9 of 44 codes ever seen in a notice |
| Lead time (signal to tender) | median 161.0 days; middle half 104.0 to 161.0; 91% at least 30 days ahead (n=22) |
| Real tenders in scope | 47; caught 22 (47%); missed 25 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how far ahead the planned start month lies when the plan is published
Fewer false alarms: keep only the strictest source. Fewer misses: add the looser sources.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | ["gap60+"] | 27 | 74% (20) | 43% (20 of 47) | n/a |
| balanced | ["gap60+", "gap30-59"] | 34 | 65% (22) | 47% (22 of 47) | n/a |
| wide | ["gap60+", "gap30-59", "gap1-29"] | 63 | 56% (35) | 74% (35 of 47) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 34 scoreable signals (need 30)
- PASS **hit rate**: 65%, 95% interval 48% to 79% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 9 of 44 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **signal dates are public dates**: every date is the day the signal was public
- FAIL **signal really ahead of the tender**: 20% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 161.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-01-23: before 39% (7 of 18), after 94% (15 of 16)

## Leakage
- Signals with any linked tender: 44. Tender on or before the signal (and none after): 9. Same procedure as the signal: 0. Share not ahead: 20%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 44; already in a notice on or before the signal date: 9; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2025-01-23: before 39% (7 of 18), after 94% (15 of 16). Holds.

## Organisations
- 23 organisations in the signals, 23 found as buyers in the corpus (22 exact name, 0 by name inside name, 1 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-01-23: Український науково-дослідний інститут спеціальної техніки та судових експертиз Служби безпеки України [EDR 20001993], Інші завершальні будівельні роботи Капітальний  ремонт  теплових рамок. Наказ Мінрегіону від 01.11.2021 № 281 (45450000-6) (Інші завершальні будівельні роботи; 400000.0 UAH; planned start 2025-05; aboveThreshold) (81578AB6602145D9877B4122297C4EB8). [source](https://prozorro.gov.ua/plan/UA-P-2025-01-23-005491-a)  
  **Predicted** If a Ukrainian buyer publishes a Prozorro plan with a competitive procedure type and CPV 45 whose planned start month begins after the publication day, expect the tender that cites this plan within 365 days. Window closes 2026-01-23.  
  **Happened** 2025-04-02, 69 days later: Український науково-дослідний інститут спеціальної техніки та судових експертиз Служби безпеки України [EDR 20001993], Інші завершальні будівельні роботи Капітальний  ремонт  теплових рамок. Наказ Мінрегіону від 01.11.2021 № 281 (45450000-6). [prozorro:UA-2025-04-02-012413-a](https://prozorro.gov.ua/tender/UA-2025-04-02-012413-a)
- **Saw** 2025-10-31: АКЦІОНЕРНЕ ТОВАРИСТВО "ЖИТОМИРОБЛЕНЕРГО" [EDR 22048622], код 45317000-2 за ДК 021:2015 «Інші електромонтажні роботи» (реконструкція РП-42 м. Житомир, Житомирської області) (Інші електромонтажні роботи; 9459920.41 UAH; planned start 2026-04; aboveThreshold) (7613147176B34B70B39D988AE80AB2E3). [source](https://prozorro.gov.ua/plan/UA-P-2025-10-31-012637-a)  
  **Predicted** If a Ukrainian buyer publishes a Prozorro plan with a competitive procedure type and CPV 45 whose planned start month begins after the publication day, expect the tender that cites this plan within 365 days. Window closes 2026-10-31.  
  **Happened** 2026-04-10, 161 days later: АКЦІОНЕРНЕ ТОВАРИСТВО "ЖИТОМИРОБЛЕНЕРГО" [EDR 22048622], код 45317000-2 за ДК 021:2015 «Інші електромонтажні роботи» (реконструкція РП-42 м. Житомир, Житомирської області). [prozorro:UA-2026-04-10-005603-a](https://prozorro.gov.ua/tender/UA-2026-04-10-005603-a)
- **Saw** 2025-10-31: АКЦІОНЕРНЕ ТОВАРИСТВО "ЖИТОМИРОБЛЕНЕРГО" [EDR 22048622], код 45317000-2 за ДК 021:2015 «Інші електромонтажні роботи» (реконструкція ПЛ-0,4 кВ від ТП-3 м. Новоград-Волинський, Новоград-Волинського району, Житомирської області) (Інші електромонтажні роботи; 5897160.0 UAH; planned start 2026-02; aboveThreshold) (03ED2A74D1AE4F9F8E456C7CD5EBE218). [source](https://prozorro.gov.ua/plan/UA-P-2025-10-31-012623-a)  
  **Predicted** If a Ukrainian buyer publishes a Prozorro plan with a competitive procedure type and CPV 45 whose planned start month begins after the publication day, expect the tender that cites this plan within 365 days. Window closes 2026-10-31.  
  **Happened** 2026-02-12, 104 days later: АКЦІОНЕРНЕ ТОВАРИСТВО "ЖИТОМИРОБЛЕНЕРГО" [EDR 22048622], код 45317000-2 за ДК 021:2015 «Інші електромонтажні роботи» (реконструкція ПЛ-0,4 кВ від ТП-3 м. Новоград-Волинський, Новоград-Волинського району, Житомирської області). [prozorro:UA-2026-02-12-014434-a](https://prozorro.gov.ua/tender/UA-2026-02-12-014434-a)
- **Saw** 2025-10-31: АКЦІОНЕРНЕ ТОВАРИСТВО "ЖИТОМИРОБЛЕНЕРГО" [EDR 22048622], код 45317000-2 за ДК 021:2015 «Інші електромонтажні роботи» (реконструкція РП-90 смт. Зарічани, Житомирського району, Житомирської області) (Інші електромонтажні роботи; 5198412.0 UAH; planned start 2026-04; aboveThreshold) (3A5278F78D2C449580CEAB13936E96EA). [source](https://prozorro.gov.ua/plan/UA-P-2025-10-31-012867-a)  
  **Predicted** If a Ukrainian buyer publishes a Prozorro plan with a competitive procedure type and CPV 45 whose planned start month begins after the publication day, expect the tender that cites this plan within 365 days. Window closes 2026-10-31.  
  **Happened** 2026-04-10, 161 days later: АКЦІОНЕРНЕ ТОВАРИСТВО "ЖИТОМИРОБЛЕНЕРГО" [EDR 22048622], код 45317000-2 за ДК 021:2015 «Інші електромонтажні роботи» (реконструкція РП-90 смт. Зарічани, Житомирського району, Житомирської області). [prozorro:UA-2026-04-10-006954-a](https://prozorro.gov.ua/tender/UA-2026-04-10-006954-a)
- **Saw** 2025-10-31: АКЦІОНЕРНЕ ТОВАРИСТВО "ЖИТОМИРОБЛЕНЕРГО" [EDR 22048622], код 45317000-2 за ДК 021:2015 «Інші електромонтажні роботи» (реконструкція РП-14 м. Житомир, Житомирської області) (Інші електромонтажні роботи; 16197825.0 UAH; planned start 2026-04; aboveThreshold) (B729AB7524EB40DCA561970F6E4FA1B5). [source](https://prozorro.gov.ua/plan/UA-P-2025-10-31-012787-a)  
  **Predicted** If a Ukrainian buyer publishes a Prozorro plan with a competitive procedure type and CPV 45 whose planned start month begins after the publication day, expect the tender that cites this plan within 365 days. Window closes 2026-10-31.  
  **Happened** 2026-04-10, 161 days later: АКЦІОНЕРНЕ ТОВАРИСТВО "ЖИТОМИРОБЛЕНЕРГО" [EDR 22048622], код 45317000-2 за ДК 021:2015 «Інші електромонтажні роботи» (реконструкція РП-14 м. Житомир, Житомирської області). [prozorro:UA-2026-04-10-004567-a](https://prozorro.gov.ua/tender/UA-2026-04-10-004567-a)

Signals with no tender (false alarms): 2025-01-23 Квартирно-експлуатаційний відділ міста Рівне [EDR 8005801] (14B6FEC089C543739C90EF66B4E54ABE); 2025-01-23 ФІЛІЯ «ВІДОКРЕМЛЕНИЙ ПІДРОЗДІЛ «АТОМЕНЕРГОМАШ» АКЦІОНЕРНОГО ТОВАРИСТВА «НАЦІОНАЛЬНА АТОМНА ЕНЕРГОГЕНЕРУЮЧА КОМПАНІЯ «ЕНЕРГОАТОМ» [EDR 26444970] (0B004BF42E144FAEA2ACD4856AFC611E); 2025-01-23 Квартирно-експлуатаційний відділ міста Рівне [EDR 8005801] (C5B11B4666B945F5AD51EAAD2DE8DAE4).
Tenders with no signal (misses): [prozorro:UA-2025-10-31-005609-a](https://prozorro.gov.ua/tender/UA-2025-10-31-005609-a) 2025-10-31; [prozorro:UA-2025-10-31-000606-a](https://prozorro.gov.ua/tender/UA-2025-10-31-000606-a) 2025-10-31; [prozorro:UA-2025-10-31-000972-a](https://prozorro.gov.ua/tender/UA-2025-10-31-000972-a) 2025-10-31.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-01 to 2026-11-28; plus lab/corpus_extra/w4pe-ua-prozorro-tenders.jsonl (716174 tenders). Thresholds: lab/bench.py, top of file.
