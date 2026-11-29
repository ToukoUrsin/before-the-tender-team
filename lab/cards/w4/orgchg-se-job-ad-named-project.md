# PARTIAL: Sweden: a public body advertises a project manager or buyer for a NAMED project

**Idea.** The advert names the project (a new hospital, a pool, a treatment plant, a new record system) months before its tenders.
**Rule.** If a Swedish public body's advert for a project manager or procurement officer names a new building or system in its headline, expect a call from the same body whose text names the same object within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Arbetsförmedlingen / JobTech open archive of all Platsbanken job adverts (CC0)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.09 (95% interval 0.61 to 1.96) over a baseline of 32%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 71 in the file, 52 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 33%: 17 of 52 (95% interval 22% to 46%) |
| Baseline 1: same organisations, random days away from the signal's own window | 32% (organisation level; after the signal: 35%; n=43) |
| Baseline 2: matched organisations without the signal | 2.7% (130 control organisations) |
| Same organisations, same length of time just before the signal | 40% |
| Lift over random days | 1.09 (95% interval 0.61 to 1.96) |
| Lift over matched organisations | 9.21 (95% interval 2.17 to 39.18) |
| Lead time (signal to tender) | median 325.0 days; middle half 242.0 to 462.0; 94% at least 30 days ahead (n=17) |
| Real tenders in scope | 14992; caught 61 (0.4%); missed 14931 |
| Of those in Viran's dataset | 204 in scope, 0 caught |

## What to tune: how long we wait for the project's call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 61 | 23% (14) | 0.2% (24 of 14992) | 1.28 |
| balanced | 730 | 52 | 33% (17) | 0.4% (61 of 14992) | 1.09 |
| wide | 1095 | 42 | 43% (18) | 0.6% (86 of 14992) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 52 scoreable signals (need 30)
- PASS **hit rate**: 33%, 95% interval 22% to 46% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.09 (95% interval 0.61 to 1.96) over a baseline of 32%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 9.21 (95% interval 2.17 to 39.18) over a baseline of 2.7%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 325.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-05-16: before 28% (10 of 36), after 44% (7 of 16)

## Leakage
- Signals with any linked tender: 27. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-05-16: before 28% (10 of 36), after 44% (7 of 16). Holds.

## Organisations
- 55 organisations in the signals, 55 found as buyers in the corpus (15 exact name, 0 by name inside name, 1 by key words, 39 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-04-22: Jönköpings kommun, Job advert: Senior Projektledare [text: byggnation av ett badhus] (7EA0B7419B76BCAEB71CA03B8850266C02BD9FF0). [source](https://historical.api.jobtechdev.se/ad/7ea0b7419b76bcaeb71ca03b8850266c02bd9ff0)  
  **Predicted** If a Swedish public body's advert for a project manager or procurement officer names a new building or system in its headline, expect a call from the same body whose text names the same object within 730 days. Window closes 2024-04-21.  
  **Happened** 2023-10-16, 542 days later: Jönköpings kommun, Brandskyddskonsult till nya Rosenlundsbadet. [ted:624133-2023](https://ted.europa.eu/en/notice/-/detail/624133-2023)
- **Saw** 2023-03-24: Tyresö kommun, Job advert: Förändringsvillig projektledare för införande av verksamhetssystem [text: upphandling av lönesystem] (4B2DBF9AF9EDE44D948535442FAC4B3F682F9C9B). [source](https://historical.api.jobtechdev.se/ad/4b2dbf9af9ede44d948535442fac4b3f682f9c9b)  
  **Predicted** If a Swedish public body's advert for a project manager or procurement officer names a new building or system in its headline, expect a call from the same body whose text names the same object within 730 days. Window closes 2025-03-23.  
  **Happened** 2024-06-28, 462 days later: Tyresö kommun, Lönesystem. [ted:386489-2024](https://ted.europa.eu/en/notice/-/detail/386489-2024)
- **Saw** 2023-08-31: Ängelholms kommun, Job advert: Projektledare Infrastruktur [text: nytt Stadshus] (3B24206320F5AD8CCFDA030171D1B75125792DB9). [source](https://historical.api.jobtechdev.se/ad/3b24206320f5ad8ccfda030171d1b75125792db9)  
  **Predicted** If a Swedish public body's advert for a project manager or procurement officer names a new building or system in its headline, expect a call from the same body whose text names the same object within 730 days. Window closes 2025-08-30.  
  **Happened** 2024-04-29, 242 days later: AB Ängelholmshem, Lundvivan. [ted:252631-2024](https://ted.europa.eu/en/notice/-/detail/252631-2024)
- **Saw** 2023-11-15: Falkenbergs kommun, Job advert: Byggprojektledare [text: ny brandstation] (9F71E000D722CFB20467980F86C93D2CC702ED84). [source](https://historical.api.jobtechdev.se/ad/9f71e000d722cfb20467980f86c93d2cc702ed84)  
  **Predicted** If a Swedish public body's advert for a project manager or procurement officer names a new building or system in its headline, expect a call from the same body whose text names the same object within 730 days. Window closes 2025-11-14.  
  **Happened** 2024-04-09, 146 days later: Markaryds kommun, Totalentreprenad avseende ny ambulans- och brandstation. [ted:208491-2024](https://ted.europa.eu/en/notice/-/detail/208491-2024)
- **Saw** 2024-08-12: Trafikverket, Job advert: Projektledare Resecentrum Vagnhärad, Ostlänken [text: nytt resecentrum] (3F651DE76E736C7F727C628C6C10EF300BA3A13C). [source](https://historical.api.jobtechdev.se/ad/3f651de76e736c7f727c628c6c10ef300ba3a13c)  
  **Predicted** If a Swedish public body's advert for a project manager or procurement officer names a new building or system in its headline, expect a call from the same body whose text names the same object within 730 days. Window closes 2026-08-12.  
  **Happened** 2025-07-03, 325 days later: Trafikverket Myndighet, Totalentreprenad OL31 Vagnhärad samt OL32 Skavsta. [ted:430545-2025](https://ted.europa.eu/en/notice/-/detail/430545-2025)

Signals with no tender (false alarms): 2022-01-14 Ulricehamns kommun (0FFF3A3D4CEDEE8048DBE4DB6059A0E74D5915DF); 2022-07-13 Halmstads kommun (78E6DB0263C311D0DF800040CB3A4C85579B8F7F); 2023-02-23 Tingsryds kommun (F9CFC451A22BE43597E46C1E4AD5F615E9A10D44).
Tenders with no signal (misses): [ted:824712-2026](https://ted.europa.eu/en/notice/-/detail/824712-2026) 2026-11-27; [ted:824955-2026](https://ted.europa.eu/en/notice/-/detail/824955-2026) 2026-11-27; [ted:825287-2026](https://ted.europa.eu/en/notice/-/detail/825287-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
