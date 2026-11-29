# PROVEN: Ukraine: plans ahead of their start month, open tenders only

**Idea.** The buyer must publish a plan line before it can open the tender; the question is how long before.
**Rule.** If a Ukrainian buyer publishes a Prozorro plan with the open-tender procedure type (aboveThreshold) whose planned start month begins after the publication day, expect the tender that cites this plan within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** Prozorro plans (public API)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 449 in the file, 240 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 85%: 205 of 240 (95% interval 80% to 89%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | 2.2% (459 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | 36.36 (95% interval 16.36 to 80.77) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 30 of 390 codes ever seen in a notice |
| Lead time (signal to tender) | median 111.0 days; middle half 76.0 to 173.0; 96% at least 30 days ahead (n=205) |
| Real tenders in scope | 40029; caught 205 (0.5%); missed 39824 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how far ahead the planned start month lies when the plan is published
Fewer false alarms: keep only the strictest source. Fewer misses: add the looser sources.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | ["gap60+"] | 193 | 87% (168) | 0.4% (168 of 40029) | n/a |
| balanced | ["gap60+", "gap30-59"] | 240 | 85% (205) | 0.5% (205 of 40029) | n/a |
| wide | ["gap60+", "gap30-59", "gap1-29"] | 449 | 80% (360) | 0.9% (360 of 40029) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 240 scoreable signals (need 30)
- PASS **hit rate**: 85%, 95% interval 80% to 89% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 30 of 390 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 7.7% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 111.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-09-24: before 78% (120 of 154), after 99% (85 of 86)

## Leakage
- Signals with any linked tender: 390. Tender on or before the signal (and none after): 30. Same procedure as the signal: 0. Share not ahead: 7.7%.
- Hits inside 7 days: 1 (0.5%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 390; already in a notice on or before the signal date: 30; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2025-09-24: before 78% (120 of 154), after 99% (85 of 86). Holds.

## Organisations
- 110 organisations in the signals, 110 found as buyers in the corpus (109 exact name, 0 by name inside name, 1 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-01-23: Український науково-дослідний інститут спеціальної техніки та судових експертиз Служби безпеки України [EDR 20001993],  Знаряддя Лещата слюсарні поворотніі (44510000-8) (Знаряддя; 15000.0 UAH; planned start 2025-08; aboveThreshold) (C0FB7467D2CB4A21878F350DDCD6965A). [source](https://prozorro.gov.ua/plan/UA-P-2025-01-23-005456-a)  
  **Predicted** If a Ukrainian buyer publishes a Prozorro plan with the open-tender procedure type (aboveThreshold) whose planned start month begins after the publication day, expect the tender that cites this plan within 365 days. Window closes 2026-01-23.  
  **Happened** 2025-07-15, 173 days later: Український науково-дослідний інститут спеціальної техніки та судових експертиз Служби безпеки України [EDR 20001993],  Знаряддя Лещата слюсарні поворотніі (44510000-8). [prozorro:UA-2025-07-15-000554-a](https://prozorro.gov.ua/tender/UA-2025-07-15-000554-a)
- **Saw** 2025-10-31: АКЦІОНЕРНЕ ТОВАРИСТВО "ЖИТОМИРОБЛЕНЕРГО" [EDR 22048622], код 31210000-1 за ДК 021:2015 «Електрична апаратура для комутування та захисту електричних кіл» (вентильні розрядники та роз’єднувачі) (Електрична апаратура для комутування та захисту електричних кіл; 8700000.0 UAH; planned start 2026-02; aboveThreshold) (DD99D3AAE0F142C6A00EA96116BF4FCF). [source](https://prozorro.gov.ua/plan/UA-P-2025-10-31-012721-a)  
  **Predicted** If a Ukrainian buyer publishes a Prozorro plan with the open-tender procedure type (aboveThreshold) whose planned start month begins after the publication day, expect the tender that cites this plan within 365 days. Window closes 2026-10-31.  
  **Happened** 2026-02-19, 111 days later: АКЦІОНЕРНЕ ТОВАРИСТВО "ЖИТОМИРОБЛЕНЕРГО" [EDR 22048622], код 31210000-1 за ДК 021:2015 «Електрична апаратура для комутування та захисту електричних кіл» (вентильні розрядники та роз’єднувачі). [prozorro:UA-2026-02-19-013755-a](https://prozorro.gov.ua/tender/UA-2026-02-19-013755-a)
- **Saw** 2025-10-31: АКЦІОНЕРНЕ ТОВАРИСТВО "ЖИТОМИРОБЛЕНЕРГО" [EDR 22048622], код 30230000-0 за ДК 021:2015 «Комп'ютерне обладнання» (приладдя та запасні частини до комп’ютерного обладнання) (Комп’ютерне обладнання; 360000.0 UAH; planned start 2026-01; aboveThreshold) (03CEA6706615429D8F631751637F5374). [source](https://prozorro.gov.ua/plan/UA-P-2025-10-31-012823-a)  
  **Predicted** If a Ukrainian buyer publishes a Prozorro plan with the open-tender procedure type (aboveThreshold) whose planned start month begins after the publication day, expect the tender that cites this plan within 365 days. Window closes 2026-10-31.  
  **Happened** 2026-01-15, 76 days later: АКЦІОНЕРНЕ ТОВАРИСТВО "ЖИТОМИРОБЛЕНЕРГО" [EDR 22048622], код 30230000-0 за ДК 021:2015 «Комп'ютерне обладнання» (приладдя та запасні частини до комп’ютерного обладнання). [prozorro:UA-2026-01-15-014495-a](https://prozorro.gov.ua/tender/UA-2026-01-15-014495-a)
- **Saw** 2025-10-31: АКЦІОНЕРНЕ ТОВАРИСТВО "ЖИТОМИРОБЛЕНЕРГО" [EDR 22048622], код 09310000-5 за ДК 021:2015 «Електрична енергія» (електрична енергія, господарські потреби для групи «А») (Електрична енергія; 166457500.0 UAH; planned start 2025-12; aboveThreshold) (EB6C82CC7A9146C6B98D20693938AA9D). [source](https://prozorro.gov.ua/plan/UA-P-2025-10-31-012665-a)  
  **Predicted** If a Ukrainian buyer publishes a Prozorro plan with the open-tender procedure type (aboveThreshold) whose planned start month begins after the publication day, expect the tender that cites this plan within 365 days. Window closes 2026-10-31.  
  **Happened** 2025-12-16, 46 days later: АКЦІОНЕРНЕ ТОВАРИСТВО "ЖИТОМИРОБЛЕНЕРГО" [EDR 22048622], код 09310000-5 за ДК 021:2015 «Електрична енергія» (електрична енергія, господарські потреби для групи «А»). [prozorro:UA-2025-12-16-024396-a](https://prozorro.gov.ua/tender/UA-2025-12-16-024396-a)
- **Saw** 2025-10-31: АКЦІОНЕРНЕ ТОВАРИСТВО "ЖИТОМИРОБЛЕНЕРГО" [EDR 22048622], код 44420000-0 за ДК 021:2015 «Будівельні товари» (драбини) (Будівельні товари; 945000.0 UAH; planned start 2026-06; aboveThreshold) (C1C1498EC5AB4DA38A3404753BB9E732). [source](https://prozorro.gov.ua/plan/UA-P-2025-10-31-012569-a)  
  **Predicted** If a Ukrainian buyer publishes a Prozorro plan with the open-tender procedure type (aboveThreshold) whose planned start month begins after the publication day, expect the tender that cites this plan within 365 days. Window closes 2026-10-31.  
  **Happened** 2026-06-11, 223 days later: АКЦІОНЕРНЕ ТОВАРИСТВО "ЖИТОМИРОБЛЕНЕРГО" [EDR 22048622], код 44420000-0 за ДК 021:2015 «Будівельні товари» (драбини). [prozorro:UA-2026-06-11-013559-a](https://prozorro.gov.ua/tender/UA-2026-06-11-013559-a)

Signals with no tender (false alarms): 2025-01-23 Квартирно-експлуатаційний відділ міста Рівне [EDR 8005801] (06DC4335E6E643ACADD6143DA29A9150); 2025-01-23 Національне агентство з питань запобігання корупціїї [EDR 40381452] (AE9C24AC22BA42AB8E0614A2FF11A561); 2025-01-23 Квартирно-експлуатаційний відділ міста Рівне [EDR 8005801] (67DF5E9FCD3A45648FD27359A33AE6CC).
Tenders with no signal (misses): [prozorro:UA-2026-11-28-001100-a](https://prozorro.gov.ua/tender/UA-2026-11-28-001100-a) 2026-11-28; [prozorro:UA-2026-11-27-000921-a](https://prozorro.gov.ua/tender/UA-2026-11-27-000921-a) 2026-11-27; [prozorro:UA-2026-11-27-001807-a](https://prozorro.gov.ua/tender/UA-2026-11-27-001807-a) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-01 to 2026-11-28; plus lab/corpus_extra/w4pe-ua-prozorro-tenders.jsonl (716174 tenders). Thresholds: lab/bench.py, top of file.
