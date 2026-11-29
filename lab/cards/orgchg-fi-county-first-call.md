# DEAD: Finland: a law founds 21 wellbeing counties -> the new body's first own call

**Idea.** When a law founds a new public body, that body must buy its own insurance, audit, bank, ICT and consulting before it can operate, so its first calls come within about a year of the law.
**Rule.** If a law founds a new public body (Finland's 21 wellbeing counties, act published 30 June 2021), expect that body's first own call for tenders within 540 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Finlex statute book: act 616/2021 (implementation act of the health, social and rescue reform), sections 5 and 7

**Verdict: DEAD.** no better than the same organisations on a random day: lift 1.00, interval 0.91 to 1.09, a lift of 1.5 is ruled out; these organisations publish such a tender anyway: 100% of random days are followed by one inside the window, so the best possible lift is 1.00 and the measured one is 1.00

| | |
|---|---|
| Signals | 21 in the file, 21 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 100%: 21 of 21 (95% interval 85% to 100%) |
| Baseline 1: same organisations, random days away from the signal's own window | 100% (organisation level; after the signal: 100%; n=21) |
| Baseline 2: matched organisations without the signal | 100% (6 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | 1.00 (95% interval 0.91 to 1.09) |
| Lift over matched organisations | 1.00 (95% interval 0.91 to 1.09) |
| Lead time (signal to tender) | median 133.0 days; middle half 100.0 to 338.0; 76% at least 30 days ahead (n=21) |
| Real tenders in scope | 6588; caught 657 (10.0%); missed 5931 |
| Of those in Viran's dataset | 280 in scope, 4 caught |

## What to tune: how long we wait for the new body's first call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 21 | 90% (19) | 5.0% (330 of 6588) | 0.91 |
| balanced | 540 | 21 | 100% (21) | 10.0% (657 of 6588) | 1.00 |
| wide | 730 | 21 | 100% (21) | 18% (1164 of 6588) | 1.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 21 scoreable signals (need 30)
- PASS **hit rate**: 100%, 95% interval 85% to 100% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.00 (95% interval 0.91 to 1.09) over a baseline of 100%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.00 (95% interval 0.91 to 1.09) over a baseline of 100%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 133.0 days (need 30)
- FAIL **holds after the cut date**: cut 2021-06-30: before 100% (21 of 21), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 21. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 2 (9.5%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2021-06-30: before 100% (21 of 21), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 21 organisations in the signals, 21 found as buyers in the corpus (11 exact name, 0 by name inside name, 0 by key words, 10 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-06-30: Lapin hyvinvointialue, New public body founded by law: wellbeing county, takes over health, social and rescue services on 1 Jan 2023. [source](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/2021/616)  
  **Predicted** If a law founds a new public body (Finland's 21 wellbeing counties, act published 30 June 2021), expect that body's first own call for tenders within 540 days. Window closes 2022-12-22.  
  **Happened** 2021-11-10, 133 days later: DigiFinland Oy, Vanhojen sote-tietojen arkistointi. [ted:574453-2021](https://ted.europa.eu/en/notice/-/detail/574453-2021)
- **Saw** 2021-06-30: Länsi-Uudenmaan hyvinvointialue, New public body founded by law: wellbeing county, takes over health, social and rescue services on 1 Jan 2023. [source](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/2021/616)  
  **Predicted** If a law founds a new public body (Finland's 21 wellbeing counties, act published 30 June 2021), expect that body's first own call for tenders within 540 days. Window closes 2022-12-22.  
  **Happened** 2021-10-08, 100 days later: Espoon kaupunki, Valokuvaus-, videotuotanto- ja suoratoistopalvelujen hankinta 2021. [ted:510073-2021](https://ted.europa.eu/en/notice/-/detail/510073-2021)
- **Saw** 2021-06-30: Varsinais-Suomen hyvinvointialue, New public body founded by law: wellbeing county, takes over health, social and rescue services on 1 Jan 2023. [source](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/2021/616)  
  **Predicted** If a law founds a new public body (Finland's 21 wellbeing counties, act published 30 June 2021), expect that body's first own call for tenders within 540 days. Window closes 2022-12-22.  
  **Happened** 2022-06-03, 338 days later: Varsinais-Suomen sairaanhoitopiirin kuntayhtymä (1.1.2023 alkaen Varsinais-Suomen hyvinvointialue), Verikaasuanalysaattorit sekä niiden tarvikkeet ja reagenssit. [ted:296385-2022](https://ted.europa.eu/en/notice/-/detail/296385-2022)
- **Saw** 2021-06-30: Pohjois-Savon hyvinvointialue, New public body founded by law: wellbeing county, takes over health, social and rescue services on 1 Jan 2023. [source](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/2021/616)  
  **Predicted** If a law founds a new public body (Finland's 21 wellbeing counties, act published 30 June 2021), expect that body's first own call for tenders within 540 days. Window closes 2022-12-22.  
  **Happened** 2021-07-19, 19 days later: Sansia Oy, Pehmopaperit, z-taittoinen käsipyyhepaperi ja pehmopapereiden annostelijat. [ted:364126-2021](https://ted.europa.eu/en/notice/-/detail/364126-2021)
- **Saw** 2021-06-30: Pohjois-Pohjanmaan hyvinvointialue, New public body founded by law: wellbeing county, takes over health, social and rescue services on 1 Jan 2023. [source](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/2021/616)  
  **Predicted** If a law founds a new public body (Finland's 21 wellbeing counties, act published 30 June 2021), expect that body's first own call for tenders within 540 days. Window closes 2022-12-22.  
  **Happened** 2022-06-21, 356 days later: Pohjois-Pohjanmaan hyvinvointialue, Pohjois-Pohjanmaan hyvinvointialue - Vakuutusturvan hankinta. [ted:332973-2022](https://ted.europa.eu/en/notice/-/detail/332973-2022)
Tenders with no signal (misses): [ted:824677-2026](https://ted.europa.eu/en/notice/-/detail/824677-2026) 2026-11-27; [ted:824930-2026](https://ted.europa.eu/en/notice/-/detail/824930-2026) 2026-11-27; [ted:825213-2026](https://ted.europa.eu/en/notice/-/detail/825213-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
