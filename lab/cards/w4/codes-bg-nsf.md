# PARTIAL: Bulgaria: National Science Fund notice of signed research-university contracts (BG-RRP-2.004)

**Idea.** The science fund announces the signed research-university contracts with their numbers; the universities then buy equipment for years and quote the number.
**Rule.** If a university is in the National Science Fund notice of signed research-university contracts (BG-RRP-2.004, 3 Jan 2023), expect its TED tenders quoting the contract number within 1,095 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** National Science Fund (Фонд „Научни изследвания“), notice of signed contracts

**Verdict: PARTIAL.** fails: enough signals (9 scoreable signals (need 30)); fails: holds after the cut date (cut 2023-01-03: before 89% (8 of 9), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 9 in the file, 9 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 89%: 8 of 9 (95% interval 56% to 98%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | 100% (13 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | 1.00 (95% interval 0.80 to 1.25) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 0 of 8 codes ever seen in a notice |
| Lead time (signal to tender) | median 177.5 days; middle half 152.0 to 221.2; 100% at least 30 days ahead (n=8) |
| Real tenders in scope | 1943; caught 355 (18%); missed 1588 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 730 | 9 | 89% (8) | 11% (211 of 1943) | n/a |
| balanced | 1095 | 9 | 89% (8) | 18% (355 of 1943) | n/a |
| wide | 1400 | 9 | 89% (8) | 20% (397 of 1943) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 9 scoreable signals (need 30)
- PASS **hit rate**: 89%, 95% interval 56% to 98% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 8 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 177.5 days (need 30)
- FAIL **holds after the cut date**: cut 2023-01-03: before 89% (8 of 9), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 8. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 8; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2023-01-03: before 89% (8 of 9), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 9 organisations in the signals, 8 found as buyers in the corpus (8 exact name, 0 by name inside name, 0 by key words, 0 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-01-03: СОФИЙСКИ УНИВЕРСИТЕТ "СВ.КЛИМЕНТ ОХРИДСКИ", Research-university programme contract BG-RRP-2.004-0008 (BG-RRP-2.004-0008). [source](https://www.fni.bg/?q=node/1527)  
  **Predicted** If a university is in the National Science Fund notice of signed research-university contracts (BG-RRP-2.004, 3 Jan 2023), expect its TED tenders quoting the contract number within 1,095 days. Window closes 2026-01-02.  
  **Happened** 2023-06-22, 170 days later: СОФИЙСКИ УНИВЕРСИТЕТ "СВ.КЛИМЕНТ ОХРИДСКИ", Доставка, инсталиране и въвеждането в експлоатация на Анализатор на пори и специфична повърхност за нуждите на проект BG-RRP-2.004-0008-С01 (SUMMIT). [ted:374459-2023](https://ted.europa.eu/en/notice/-/detail/374459-2023)
- **Saw** 2023-01-03: ХИМИКОТЕХНОЛОГИЧЕН И МЕТАЛУРГИЧЕН УНИВЕРСИТЕТ (ХТМУ), Research-university programme contract BG-RRP-2.004-0002 (BG-RRP-2.004-0002). [source](https://www.fni.bg/?q=node/1527)  
  **Predicted** If a university is in the National Science Fund notice of signed research-university contracts (BG-RRP-2.004, 3 Jan 2023), expect its TED tenders quoting the contract number within 1,095 days. Window closes 2026-01-02.  
  **Happened** 2023-04-11, 98 days later: ХИМИКОТЕХНОЛОГИЧЕН И МЕТАЛУРГИЧЕН УНИВЕРСИТЕТ (ХТМУ), ДОСТАВКА, МОНТАЖ И ВЪВЕЖДАНЕ В ЕКСПЛОАТАЦИЯ НА спектрофотометър за изследователски цели, Флаш хроматограф и Ротационен вакуум изпарител. [ted:218693-2023](https://ted.europa.eu/en/notice/-/detail/218693-2023)
- **Saw** 2023-01-03: МЕДИЦИНСКИ УНИВЕРСИТЕТ, Research-university programme contract BG-RRP-2.004-0003 (BG-RRP-2.004-0003). [source](https://www.fni.bg/?q=node/1527)  
  **Predicted** If a university is in the National Science Fund notice of signed research-university contracts (BG-RRP-2.004, 3 Jan 2023), expect its TED tenders quoting the contract number within 1,095 days. Window closes 2026-01-02.  
  **Happened** 2023-07-10, 188 days later: МЕДИЦИНСКИ УНИВЕРСИТЕТ, Доставка, монтаж, въвеждане в експлоатация и обучение на персонал на медицинска апаратура, за нуждите на Медицински Университет- Плевен по обособени позиции,по Проект BG-RRP-2.004-0003-C02 „Изследов. [ted:413842-2023](https://ted.europa.eu/en/notice/-/detail/413842-2023)
- **Saw** 2023-01-03: МЕДИЦИНСКИ УНИВЕРСИТЕТ - ПЛОВДИВ, Research-university programme contract BG-RRP-2.004-0007 (BG-RRP-2.004-0007). [source](https://www.fni.bg/?q=node/1527)  
  **Predicted** If a university is in the National Science Fund notice of signed research-university contracts (BG-RRP-2.004, 3 Jan 2023), expect its TED tenders quoting the contract number within 1,095 days. Window closes 2026-01-02.  
  **Happened** 2023-04-07, 94 days later: МЕДИЦИНСКИ УНИВЕРСИТЕТ - ПЛОВДИВ, „Провеждане на количествено-социологическо проучване относно здравния статус и благополучието на населението и средата/условията на живот в пет български града“. [ted:215134-2023](https://ted.europa.eu/en/notice/-/detail/215134-2023)
- **Saw** 2023-01-03: МЕДИЦИНСКИ УНИВЕРСИТЕТ-ВАРНА "ПРОФ. Д-Р ПАРАСКЕВ ИВ.СТОЯНОВ", Research-university programme contract BG-RRP-2.004-0009 (BG-RRP-2.004-0009). [source](https://www.fni.bg/?q=node/1527)  
  **Predicted** If a university is in the National Science Fund notice of signed research-university contracts (BG-RRP-2.004, 3 Jan 2023), expect its TED tenders quoting the contract number within 1,095 days. Window closes 2026-01-02.  
  **Happened** 2023-11-20, 321 days later: МЕДИЦИНСКИ УНИВЕРСИТЕТ-ВАРНА "ПРОФ. Д-Р ПАРАСКЕВ ИВ.СТОЯНОВ", „Доставка на апаратура и оборудване по седем обособени позиции за научна група 3.1.3. „Хранене и невроразвитие“, по договор №BG-RRP-2.004-0009-C02, финансиран от ЕС – NextGenerationEU, чрез НПВУ“. [ted:702080-2023](https://ted.europa.eu/en/notice/-/detail/702080-2023)

Signals with no tender (false alarms): 2023-01-03 Research university named in the notice (BG-RRP-2.004-0001).
Tenders with no signal (misses): [ted:825499-2026](https://ted.europa.eu/en/notice/-/detail/825499-2026) 2026-11-27; [ted:818217-2026](https://ted.europa.eu/en/notice/-/detail/818217-2026) 2026-11-25; [ted:815598-2026](https://ted.europa.eu/en/notice/-/detail/815598-2026) 2026-11-24.

## Earlier claim
- {"where": "signals/proof/w3-codes-wide.md, Bulgaria route D", "n_signals": 9, "hit_rate": 0.889, "median_lead_days": 694, "baseline": null, "verdict": "PROVEN", "text": "8 of 9 universities; 397 pairs"}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27; plus lab/corpus_extra/w4ca-bg.jsonl (5418 tenders). Thresholds: lab/bench.py, top of file.
