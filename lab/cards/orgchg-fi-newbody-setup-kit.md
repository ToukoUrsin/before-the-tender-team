# PARTIAL: Finland: a law founds a new public body -> it tenders its set-up kit (insurance, bank, audit, occupational health)

**Idea.** A body that did not exist cannot inherit its insurance, its bank, its auditor or its occupational health contract: it must tender each of them before it starts.
**Rule.** If a law founds a new public body, expect its call for insurance, banking, audit and occupational health, each within 549 days of the law's publication.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Finlex statute book: act 616/2021 (implementation act of the health, social and rescue reform), sections 5 and 7

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.52 (95% interval 1.11 to 2.08) over a baseline of 40%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2021-06-30: before 61% (51 of 84), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 84 in the file, 84 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 61%: 51 of 84 (95% interval 50% to 70%) |
| Baseline 1: same organisations, random days away from the signal's own window | 40% (organisation level; after the signal: 61%; n=84) |
| Baseline 2: matched organisations without the signal | 15% (6 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | 1.52 (95% interval 1.11 to 2.08) |
| Lift over matched organisations | 3.93 (95% interval 2.32 to 6.66) |
| Lead time (signal to tender) | median 371.0 days; middle half 352.0 to 448.0; 96% at least 30 days ahead (n=51) |
| Real tenders in scope | 6588; caught 56 (0.9%); missed 6532 |
| Of those in Viran's dataset | 280 in scope, 0 caught |

## What to tune: how long after the law we wait
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 84 | 24% (20) | 0.3% (20 of 6588) | 0.79 |
| balanced | 549 | 84 | 61% (51) | 0.9% (56 of 6588) | 1.52 |
| wide | 730 | 84 | 64% (54) | 1.0% (64 of 6588) | 1.32 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 84 scoreable signals (need 30)
- PASS **hit rate**: 61%, 95% interval 50% to 70% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.52 (95% interval 1.11 to 2.08) over a baseline of 40%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 3.93 (95% interval 2.32 to 6.66) over a baseline of 15%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 371.0 days (need 30)
- FAIL **holds after the cut date**: cut 2021-06-30: before 61% (51 of 84), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 64. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2021-06-30: before 61% (51 of 84), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 21 organisations in the signals, 21 found as buyers in the corpus (11 exact name, 0 by name inside name, 0 by key words, 10 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-06-30: Satakunnan hyvinvointialue, New public body founded by law: expect its call for banking. [source](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/2021/616)  
  **Predicted** If a law founds a new public body, expect its call for insurance, banking, audit and occupational health, each within 549 days of the law's publication. Window closes 2022-12-31.  
  **Happened** 2022-07-06, 371 days later: Satakunnan hyvinvointialue, Pankkipalvelut Satakunnan hyvinvointialueelle. [ted:364710-2022](https://ted.europa.eu/en/notice/-/detail/364710-2022)
- **Saw** 2021-06-30: Etelä-Karjalan hyvinvointialue, New public body founded by law: expect its call for insurance. [source](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/2021/616)  
  **Predicted** If a law founds a new public body, expect its call for insurance, banking, audit and occupational health, each within 549 days of the law's publication. Window closes 2022-12-31.  
  **Happened** 2022-06-17, 352 days later: Kanta-Hämeen hyvinvointialue, Kanta-Hämeen hyvinvointialue - Vakuutusturvan hankinta. [ted:325950-2022](https://ted.europa.eu/en/notice/-/detail/325950-2022)
- **Saw** 2021-06-30: Itä-Uudenmaan hyvinvointialue, New public body founded by law: expect its call for insurance. [source](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/2021/616)  
  **Predicted** If a law founds a new public body, expect its call for insurance, banking, audit and occupational health, each within 549 days of the law's publication. Window closes 2022-12-31.  
  **Happened** 2022-09-19, 446 days later: Itä-Uudenmaan hyvinvointialue, Vakuutusten hankinta - Itä-Uudenmaan hyvinvointialue. [ted:509610-2022](https://ted.europa.eu/en/notice/-/detail/509610-2022)
- **Saw** 2021-06-30: Etelä-Savon hyvinvointialue, New public body founded by law: expect its call for audit. [source](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/2021/616)  
  **Predicted** If a law founds a new public body, expect its call for insurance, banking, audit and occupational health, each within 549 days of the law's publication. Window closes 2022-12-31.  
  **Happened** 2022-04-22, 296 days later: Etelä-Savon hyvinvointialue, Etelä-Savon hyvinvointialueen tilintarkastuspalvelut. [ted:212643-2022](https://ted.europa.eu/en/notice/-/detail/212643-2022)
- **Saw** 2021-06-30: Etelä-Pohjanmaan hyvinvointialue, New public body founded by law: expect its call for audit. [source](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/2021/616)  
  **Predicted** If a law founds a new public body, expect its call for insurance, banking, audit and occupational health, each within 549 days of the law's publication. Window closes 2022-12-31.  
  **Happened** 2022-10-28, 485 days later: Etelä-Pohjanmaan hyvinvointialue, Etelä-Pohjanmaan hyvinvointialueen tilintarkastuspalvelut. [ted:596744-2022](https://ted.europa.eu/en/notice/-/detail/596744-2022)

Signals with no tender (false alarms): 2021-06-30 Kymenlaakson hyvinvointialue; 2021-06-30 Pohjois-Pohjanmaan hyvinvointialue; 2021-06-30 Vantaan ja Keravan hyvinvointialue.
Tenders with no signal (misses): [ted:824677-2026](https://ted.europa.eu/en/notice/-/detail/824677-2026) 2026-11-27; [ted:824930-2026](https://ted.europa.eu/en/notice/-/detail/824930-2026) 2026-11-27; [ted:825213-2026](https://ted.europa.eu/en/notice/-/detail/825213-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
