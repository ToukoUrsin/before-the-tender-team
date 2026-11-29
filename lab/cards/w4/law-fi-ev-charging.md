# PARTIAL: Finland: charging points at existing non-residential buildings by 31 Dec 2024 (Act 733/2020)

**Idea.** Every municipality and wellbeing county owns buildings with more than 20 parking spaces, so each needs charging points by the end of 2024: one year before the deadline, expect their call for charging points or a charging operator.
**Rule.** For every municipality and wellbeing county, expect a call for electric-vehicle charging points or charging operator services within 366 days from 31 Dec 2023, i.e. by the 31 Dec 2024 deadline.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Act 733/2020 (Finlex) + list of municipalities (TEM Excel of municipalities by employment area) and wellbeing counties

**Verdict: PARTIAL.** fails: hit rate (5.9%, 95% interval 3.7% to 9.2% (lower end must reach 10%)); fails: holds after the cut date (cut 2023-12-31: before 5.9% (17 of 290), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 290 in the file, 290 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 5.9%: 17 of 290 (95% interval 3.7% to 9.2%) |
| Baseline 1: same organisations, random days away from the signal's own window | 1.1% (organisation level; after the signal: 5.9%; n=290) |
| Baseline 2: matched organisations without the signal | 0.4% (16 control organisations) |
| Same organisations, same length of time just before the signal | 1.0% |
| Lift over random days | 4.66 (95% interval 1.55 to 14.02) |
| Lift over matched organisations | 10.29 (95% interval 2.15 to 49.29) |
| Lead time (signal to tender) | median 148.0 days; middle half 112.0 to 221.0; 94% at least 30 days ahead (n=17) |
| Real tenders in scope | 53; caught 26 (49%); missed 27 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait: deadline minus 6 months, the deadline, deadline plus 12 months
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 183 | 290 | 3.8% (11) | 28% (15 of 53) | 2.89 |
| balanced | 366 | 290 | 5.9% (17) | 49% (26 of 53) | 4.66 |
| wide | 731 | 290 | 7.6% (22) | 81% (43 of 53) | 5.67 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 290 scoreable signals (need 30)
- FAIL **hit rate**: 5.9%, 95% interval 3.7% to 9.2% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 4.66 (95% interval 1.55 to 14.02) over a baseline of 1.1%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 10.29 (95% interval 2.15 to 49.29) over a baseline of 0.4%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 290 of 290 dates are estimates; scored 0 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 148.0 days (need 30)
- FAIL **holds after the cut date**: cut 2023-12-31: before 5.9% (17 of 290), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 24. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 290. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-12-31: before 5.9% (17 of 290), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 290 organisations in the signals, 290 found as buyers in the corpus (95 exact name, 0 by name inside name, 0 by key words, 195 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-12-31: Espoon kaupunki, Municipality Espoo owns non-residential buildings with more than 20 parking spaces: at least one charging point each by 31 Dec 2024 (Act 733/2020); no deadline-year call yet on this day. [source](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/2020/733)  
  **Predicted** For every municipality and wellbeing county, expect a call for electric-vehicle charging points or charging operator services within 366 days from 31 Dec 2023, i.e. by the 31 Dec 2024 deadline. Window closes 2024-12-31.  
  **Happened** 2024-05-27, 148 days later: Espoon kaupunki, Sähköautojen latausasemien ja -palveluiden hankinta. [ted:309778-2024](https://ted.europa.eu/en/notice/-/detail/309778-2024)
- **Saw** 2023-12-31: Lappeenrannan kaupunki, Municipality Lappeenranta owns non-residential buildings with more than 20 parking spaces: at least one charging point each by 31 Dec 2024 (Act 733/2020); no deadline-year call yet on this day. [source](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/2020/733)  
  **Predicted** For every municipality and wellbeing county, expect a call for electric-vehicle charging points or charging operator services within 366 days from 31 Dec 2023, i.e. by the 31 Dec 2024 deadline. Window closes 2024-12-31.  
  **Happened** 2024-04-21, 112 days later: Lappeenrannan kaupunki, Pormestarinkadun kadunvarsipysäköintiin sijoitettavien HPC latauspisteiden käyttöoikeuden kilpailutus. [hilma-first:p6605-8585](https://www.hankintailmoitukset.fi/fi/public/procedure/6605/enotice/8585/)
- **Saw** 2023-12-31: Viitasaaren kaupunki, Municipality Viitasaari owns non-residential buildings with more than 20 parking spaces: at least one charging point each by 31 Dec 2024 (Act 733/2020); no deadline-year call yet on this day. [source](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/2020/733)  
  **Predicted** For every municipality and wellbeing county, expect a call for electric-vehicle charging points or charging operator services within 366 days from 31 Dec 2023, i.e. by the 31 Dec 2024 deadline. Window closes 2024-12-31.  
  **Happened** 2024-08-08, 221 days later: Viitasaaren kaupunki, Logistiikkakeskukseen sijoittuvien yritysten palveluiden tarjoajat. [hilma:2024-146948](https://www.hankintailmoitukset.fi/fi/public/procurement/100526/notice/146948/overview)
- **Saw** 2023-12-31: Lahden kaupunki, Municipality Lahti owns non-residential buildings with more than 20 parking spaces: at least one charging point each by 31 Dec 2024 (Act 733/2020); no deadline-year call yet on this day. [source](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/2020/733)  
  **Predicted** For every municipality and wellbeing county, expect a call for electric-vehicle charging points or charging operator services within 366 days from 31 Dec 2023, i.e. by the 31 Dec 2024 deadline. Window closes 2024-12-31.  
  **Happened** 2024-04-05, 96 days later: Lahden kaupunki, Ajoneuvojen latauslaitteiden operaattoripalvelut - Lahti. [hilma:2024-144584](https://www.hankintailmoitukset.fi/fi/public/procurement/98625/notice/144584/overview)
- **Saw** 2023-12-31: Vantaan kaupunki, Municipality Vantaa owns non-residential buildings with more than 20 parking spaces: at least one charging point each by 31 Dec 2024 (Act 733/2020); no deadline-year call yet on this day. [source](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/2020/733)  
  **Predicted** For every municipality and wellbeing county, expect a call for electric-vehicle charging points or charging operator services within 366 days from 31 Dec 2023, i.e. by the 31 Dec 2024 deadline. Window closes 2024-12-31.  
  **Happened** 2024-10-04, 278 days later: Vantaan kaupunki, Sähköautojen julkisten latauspalveluiden  järjestäminen käyttöoikeussopimuksella (sopimuserä A). [ted:599968-2024](https://ted.europa.eu/en/notice/-/detail/599968-2024)

Signals with no tender (false alarms): 2023-12-31 Akaan kaupunki; 2023-12-31 Kuortaneen kunta; 2023-12-31 Rautalammin kunta.
Tenders with no signal (misses): [ted:789682-2026](https://ted.europa.eu/en/notice/-/detail/789682-2026) 2026-11-13; [hilma:2026-060503](https://www.hankintailmoitukset.fi/fi/public/procedure/39276/enotice/60503/) 2026-10-27; [ted:497208-2026](https://ted.europa.eu/en/notice/-/detail/497208-2026) 2026-07-17.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-01 to 2026-11-28; plus lab/corpus_extra/w4-law-deadlines-fi-hilma-calls-2021-firstpub.jsonl (69898 tenders). Thresholds: lab/bench.py, top of file.
