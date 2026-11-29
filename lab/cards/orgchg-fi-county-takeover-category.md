# DEAD: Finland: wellbeing county takes over services on a date fixed by law -> its call per CPV division

**Idea.** The law fixed 1 Jan 2023 as the day 21 new counties take over every health, social and rescue contract of some 200 municipalities and joint authorities; around that day each county re-tenders category by category.
**Rule.** If a law moves services to a new body on a fixed date (1 Jan 2023), expect that body's call in the given CPV division between 6 months before and 12 months after the takeover date.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Finlex statute book: act 616/2021 (implementation act of the health, social and rescue reform), sections 5 and 7

**Verdict: DEAD.** no better than the same organisations on a random day: lift 0.98, interval 0.90 to 1.06, a lift of 1.5 is ruled out; these organisations publish such a tender anyway: 78% of random days are followed by one inside the window, so the best possible lift is 1.28 and the measured one is 0.98

| | |
|---|---|
| Signals | 315 in the file, 315 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 77%: 241 of 315 (95% interval 72% to 81%) |
| Baseline 1: same organisations, random days away from the signal's own window | 78% (organisation level; after the signal: 77%; n=315) |
| Baseline 2: matched organisations without the signal | 46% (6 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | 0.98 (95% interval 0.90 to 1.06) |
| Lift over matched organisations | 1.68 (95% interval 1.47 to 1.92) |
| Lead time (signal to tender) | median 506.0 days; middle half 446.0 to 671.0; 100% at least 30 days ahead (n=241) |
| Real tenders in scope | 6588; caught 1258 (19%); missed 5330 |
| Of those in Viran's dataset | 280 in scope, 11 caught |

## What to tune: how long after the takeover date we wait
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 315 | 63% (197) | 10% (679 of 6588) | 1.00 |
| balanced | 365 | 315 | 77% (241) | 19% (1258 of 6588) | 0.98 |
| wide | 730 | 315 | 84% (265) | 39% (2601 of 6588) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 315 scoreable signals (need 30)
- PASS **hit rate**: 77%, 95% interval 72% to 81% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.98 (95% interval 0.90 to 1.06) over a baseline of 78%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 1.68 (95% interval 1.47 to 1.92) over a baseline of 46%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 506.0 days (need 30)
- FAIL **holds after the cut date**: cut 2021-06-30: before 77% (241 of 315), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 275. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2021-06-30: before 77% (241 of 315), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 21 organisations in the signals, 21 found as buyers in the corpus (11 exact name, 0 by name inside name, 0 by key words, 10 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-06-30: Pohjois-Pohjanmaan hyvinvointialue, Takes over health, social and rescue services from municipalities and joint authorities on 1 Jan 2023: expect a call in CPV division 79 (business services (audit, consulting, staffing)). [source](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/2021/616)  
  **Predicted** If a law moves services to a new body on a fixed date (1 Jan 2023), expect that body's call in the given CPV division between 6 months before and 12 months after the takeover date. Window closes 2024-01-01.  
  **Happened** 2022-11-18, 506 days later: Pohjois-Pohjanmaan hyvinvointialue, Lakiasiainpalvelut ajalle 1.1.2023 - 31.12.2024, optiot 1.1. - 31.12.2025 ja 1.1. - 31.12.2026. [ted:640108-2022](https://ted.europa.eu/en/notice/-/detail/640108-2022)
- **Saw** 2021-06-30: Itä-Uudenmaan hyvinvointialue, Takes over health, social and rescue services from municipalities and joint authorities on 1 Jan 2023: expect a call in CPV division 66 (insurance and banking). [source](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/2021/616)  
  **Predicted** If a law moves services to a new body on a fixed date (1 Jan 2023), expect that body's call in the given CPV division between 6 months before and 12 months after the takeover date. Window closes 2024-01-01.  
  **Happened** 2022-09-19, 446 days later: Itä-Uudenmaan hyvinvointialue, Vakuutusten hankinta - Itä-Uudenmaan hyvinvointialue. [ted:509610-2022](https://ted.europa.eu/en/notice/-/detail/509610-2022)
- **Saw** 2021-06-30: Satakunnan hyvinvointialue, Takes over health, social and rescue services from municipalities and joint authorities on 1 Jan 2023: expect a call in CPV division 90 (cleaning and waste). [source](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/2021/616)  
  **Predicted** If a law moves services to a new body on a fixed date (1 Jan 2023), expect that body's call in the given CPV division between 6 months before and 12 months after the takeover date. Window closes 2024-01-01.  
  **Happened** 2023-05-02, 671 days later: Varsinais-Suomen hyvinvointialue, TP508/23EU Tietosuojajätteen keräily, kuljetus ja käsittely. [ted:260975-2023](https://ted.europa.eu/en/notice/-/detail/260975-2023)
- **Saw** 2021-06-30: Varsinais-Suomen hyvinvointialue, Takes over health, social and rescue services from municipalities and joint authorities on 1 Jan 2023: expect a call in CPV division 38 (laboratory and measuring instruments). [source](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/2021/616)  
  **Predicted** If a law moves services to a new body on a fixed date (1 Jan 2023), expect that body's call in the given CPV division between 6 months before and 12 months after the takeover date. Window closes 2024-01-01.  
  **Happened** 2022-08-01, 397 days later: Varsinais-Suomen sairaanhoitopiirin kuntayhtymä (1.1.2023 alkaen Varsinais-Suomen hyvinvointialue Y:3221065-1), Sekvensaattori. [ted:417030-2022](https://ted.europa.eu/en/notice/-/detail/417030-2022)
- **Saw** 2021-06-30: Pohjois-Karjalan hyvinvointialue, Takes over health, social and rescue services from municipalities and joint authorities on 1 Jan 2023: expect a call in CPV division 45 (construction works). [source](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/2021/616)  
  **Predicted** If a law moves services to a new body on a fixed date (1 Jan 2023), expect that body's call in the given CPV division between 6 months before and 12 months after the takeover date. Window closes 2024-01-01.  
  **Happened** 2023-09-05, 797 days later: Pohjois-Karjalan hyvinvointialue, Urakoiden puitesopimusjärjestely v. 2024 – 2026, Rakennustekniset työt. [ted:533730-2023](https://ted.europa.eu/en/notice/-/detail/533730-2023)

Signals with no tender (false alarms): 2021-06-30 Varsinais-Suomen hyvinvointialue; 2021-06-30 Kymenlaakson hyvinvointialue; 2021-06-30 Keski-Pohjanmaan hyvinvointialue.
Tenders with no signal (misses): [ted:824677-2026](https://ted.europa.eu/en/notice/-/detail/824677-2026) 2026-11-27; [ted:824930-2026](https://ted.europa.eu/en/notice/-/detail/824930-2026) 2026-11-27; [ted:825213-2026](https://ted.europa.eu/en/notice/-/detail/825213-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
