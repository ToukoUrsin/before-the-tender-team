# PROVEN: Ukraine: Prozorro plans published 30+ days before their planned start month

**Idea.** The buyer must publish a plan line before it can open the tender; the question is how long before.
**Rule.** If a Ukrainian buyer publishes a Prozorro plan with a competitive procedure type whose planned start month begins 30 days or more after the publication day, expect the tender that cites this plan within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** Prozorro plans (public API)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 324 in the file, 324 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 69%: 223 of 324 (95% interval 64% to 74%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | 1.9% (163 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | 37.24 (95% interval 17.56 to 78.97) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 0 of 224 codes ever seen in a notice |
| Lead time (signal to tender) | median 111.0 days; middle half 76.5 to 172.5; 96% at least 30 days ahead (n=223) |
| Real tenders in scope | 9992; caught 223 (2.2%); missed 9769 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 120 | 324 | 35% (115) | 1.1% (115 of 9992) | 5.01 |
| balanced | 365 | 324 | 69% (223) | 2.2% (223 of 9992) | n/a |
| wide | 540 | 236 | 58% (137) | 2.2% (224 of 9992) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 324 scoreable signals (need 30)
- PASS **hit rate**: 69%, 95% interval 64% to 74% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 224 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 111.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-01-23: before 58% (137 of 236), after 98% (86 of 88)

## Leakage
- Signals with any linked tender: 224. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (0.4%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 224; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2025-01-23: before 58% (137 of 236), after 98% (86 of 88). Holds.

## Organisations
- 33 organisations in the signals, 33 found as buyers in the corpus (31 exact name, 0 by name inside name, 1 by key words, 1 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-01-23: Український науково-дослідний інститут спеціальної техніки та судових експертиз Служби безпеки України [EDR 20001993], Електричні акумулятори Електричні акумулятори (31430000-9) (Електричні акумулятори; 478700.0 UAH; planned start 2025-05; aboveThreshold) (E7291FCC257D41DEA100BFEFD2F103E4). [source](https://prozorro.gov.ua/plan/UA-P-2025-01-23-005394-a)  
  **Predicted** If a Ukrainian buyer publishes a Prozorro plan with a competitive procedure type whose planned start month begins 30 days or more after the publication day, expect the tender that cites this plan within 365 days. Window closes 2026-01-23.  
  **Happened** 2025-05-14, 111 days later: Український науково-дослідний інститут спеціальної техніки та судових експертиз Служби безпеки України [EDR 20001993], Електричні акумулятори Електричні акумулятори (31430000-9). [prozorro:UA-2025-05-14-003767-a](https://prozorro.gov.ua/tender/UA-2025-05-14-003767-a)
- **Saw** 2025-01-23: Західно-Донбаський професійний ліцей [EDR 02541355], Жалюзі вертикальні (Жалюзі; 9396.0 UAH; planned start 2025-09; belowThreshold) (B9A10BCE043A43E1A2DAC8E03DAA48E5). [source](https://prozorro.gov.ua/plan/UA-P-2025-01-23-009502-a)  
  **Predicted** If a Ukrainian buyer publishes a Prozorro plan with a competitive procedure type whose planned start month begins 30 days or more after the publication day, expect the tender that cites this plan within 365 days. Window closes 2026-01-23.  
  **Happened** 2025-09-09, 229 days later: Західно-Донбаський професійний ліцей [EDR 02541355], Жалюзі вертикальні. [prozorro:UA-2025-09-09-007924-a](https://prozorro.gov.ua/tender/UA-2025-09-09-007924-a)
- **Saw** 2025-10-31: АКЦІОНЕРНЕ ТОВАРИСТВО "ЖИТОМИРОБЛЕНЕРГО" [EDR 22048622], код 30230000-0 за ДК 021:2015 «Комп'ютерне обладнання» (приладдя та запасні частини до комп’ютерного обладнання) (Комп’ютерне обладнання; 360000.0 UAH; planned start 2026-01; aboveThreshold) (03CEA6706615429D8F631751637F5374). [source](https://prozorro.gov.ua/plan/UA-P-2025-10-31-012823-a)  
  **Predicted** If a Ukrainian buyer publishes a Prozorro plan with a competitive procedure type whose planned start month begins 30 days or more after the publication day, expect the tender that cites this plan within 365 days. Window closes 2026-10-31.  
  **Happened** 2026-01-15, 76 days later: АКЦІОНЕРНЕ ТОВАРИСТВО "ЖИТОМИРОБЛЕНЕРГО" [EDR 22048622], код 30230000-0 за ДК 021:2015 «Комп'ютерне обладнання» (приладдя та запасні частини до комп’ютерного обладнання). [prozorro:UA-2026-01-15-014495-a](https://prozorro.gov.ua/tender/UA-2026-01-15-014495-a)
- **Saw** 2025-10-31: АКЦІОНЕРНЕ ТОВАРИСТВО "ЖИТОМИРОБЛЕНЕРГО" [EDR 22048622], код 50730000-1 за ДК 021:2015 «Послуги з ремонту і технічного обслуговування охолоджувальних установок» (послуги з ремонту і технічного обслуговування кондиціонерів) (Послуги з ремонту і технічного обслуговування охолоджувальних установок; 420000.0 UAH; planned start 2026-04; aboveThreshol (0D81425C05EC4778A96913A3530AC5E5). [source](https://prozorro.gov.ua/plan/UA-P-2025-10-31-012566-a)  
  **Predicted** If a Ukrainian buyer publishes a Prozorro plan with a competitive procedure type whose planned start month begins 30 days or more after the publication day, expect the tender that cites this plan within 365 days. Window closes 2026-10-31.  
  **Happened** 2026-04-21, 172 days later: АКЦІОНЕРНЕ ТОВАРИСТВО "ЖИТОМИРОБЛЕНЕРГО" [EDR 22048622], код 50730000-1 за ДК 021:2015 «Послуги з ремонту і технічного обслуговування охолоджувальних установок» (послуги з ремонту і технічного обслуговування кондиціонерів). [prozorro:UA-2026-04-21-012323-a](https://prozorro.gov.ua/tender/UA-2026-04-21-012323-a)
- **Saw** 2025-10-31: АКЦІОНЕРНЕ ТОВАРИСТВО "ЖИТОМИРОБЛЕНЕРГО" [EDR 22048622], код 09310000-5 за ДК 021:2015 «Електрична енергія» (електрична енергія, господарські потреби для групи «А») (Електрична енергія; 166457500.0 UAH; planned start 2025-12; aboveThreshold) (EB6C82CC7A9146C6B98D20693938AA9D). [source](https://prozorro.gov.ua/plan/UA-P-2025-10-31-012665-a)  
  **Predicted** If a Ukrainian buyer publishes a Prozorro plan with a competitive procedure type whose planned start month begins 30 days or more after the publication day, expect the tender that cites this plan within 365 days. Window closes 2026-10-31.  
  **Happened** 2025-12-16, 46 days later: АКЦІОНЕРНЕ ТОВАРИСТВО "ЖИТОМИРОБЛЕНЕРГО" [EDR 22048622], код 09310000-5 за ДК 021:2015 «Електрична енергія» (електрична енергія, господарські потреби для групи «А»). [prozorro:UA-2025-12-16-024396-a](https://prozorro.gov.ua/tender/UA-2025-12-16-024396-a)

Signals with no tender (false alarms): 2025-01-23 Тестовий замовник [EDR 00000000] (00000B9F14324B19A474755017BA4BD9); 2025-01-23 Західно-Донбаський професійний ліцей [EDR 02541355] (A9B883FE3CD34CEA8B6C51BB4D265EB7); 2025-01-23 Західно-Донбаський професійний ліцей [EDR 02541355] (5495E4A181CE410DBC218218C44E5970).
Tenders with no signal (misses): [prozorro:UA-2026-11-28-001100-a](https://prozorro.gov.ua/tender/UA-2026-11-28-001100-a) 2026-11-28; [prozorro:UA-2026-11-27-003109-a](https://prozorro.gov.ua/tender/UA-2026-11-27-003109-a) 2026-11-27; [prozorro:UA-2026-11-27-003543-a](https://prozorro.gov.ua/tender/UA-2026-11-27-003543-a) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-01 to 2026-11-28; plus lab/corpus_extra/w4pe-ua-prozorro-tenders.jsonl (716174 tenders). Thresholds: lab/bench.py, top of file.
