# DEAD: Asset age from the buyer's own past award: ambulances, 4 years on

**Idea.** The buyer's own award notice is the birth certificate of the asset: 4 years later it is due for replacement.
**Rule.** If a buyer's TED award notice shows it bought ambulances, expect its call for the same class (same first five CPV digits) within one year either side of the 4th anniversary of that award.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED contract award notices 2006-2023 (Commission TED CSV open data) 

**Verdict: DEAD.** no better than the same organisations on a random day: lift 0.96, interval 0.86 to 1.07, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 732 in the file, 724 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 49%: 352 of 724 (95% interval 45% to 52%) |
| Baseline 1: same organisations, random days away from the signal's own window | 51% (organisation level; after the signal: 49%; n=677) |
| Baseline 2: matched organisations without the signal | 55% (394 control organisations) |
| Same organisations, same length of time just before the signal | 52% |
| Lift over random days | 0.96 (95% interval 0.86 to 1.07) |
| Lift over matched organisations | 0.89 (95% interval 0.80 to 0.98) |
| Lead time (signal to tender) | median 216.0 days; middle half 73.0 to 365.0; 86% at least 30 days ahead (n=352) |
| Real tenders in scope | 1516; caught 891 (59%); missed 625 |
| Of those in Viran's dataset | 7 in scope, 2 caught |

## What to tune: how far after the anniversary we still wait
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 724 | 45% (324) | 47% (715 of 1516) | 1.00 |
| balanced | 365 | 724 | 49% (352) | 59% (891 of 1516) | 0.96 |
| wide | 730 | 521 | 53% (278) | 76% (1158 of 1516) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 724 scoreable signals (need 30)
- PASS **hit rate**: 49%, 95% interval 45% to 52% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.96 (95% interval 0.86 to 1.07) over a baseline of 51%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 0.89 (95% interval 0.80 to 0.98) over a baseline of 55%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 216.0 days (need 30)
- FAIL **holds after the cut date**: cut 2023-07-02: before 46% (241 of 521), after 55% (111 of 203)

## Leakage
- Signals with any linked tender: 406. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 12 (3.4%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 732.

## Out of time
- cut 2023-07-02: before 46% (241 of 521), after 55% (111 of 203). Does not hold.

## Organisations
- 571 organisations in the signals, 563 found as buyers in the corpus (511 exact name, 48 by name inside name, 4 by key words, 0 by national id); 8 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-07-01: Inspectoratul General pentru Situații de Urgență, ambulances (award notice of 2018-07-01, CPV 34114121). [source](https://ted.europa.eu/en/notice/-/detail/404294-2018)  
  **Predicted** If a buyer's TED award notice shows it bought ambulances, expect its call for the same class (same first five CPV digits) within one year either side of the 4th anniversary of that award. Window closes 2023-07-01.  
  **Happened** 2022-07-01, 365 days later: Inspectoratul General pentru Situatii de Urgenta, Autospecială pentru acces în zone foarte greu accesibile. [ted:352745-2022](https://ted.europa.eu/en/notice/-/detail/352745-2022)
- **Saw** 2021-07-01: Oblastní nemocnice Kladno, a.s., nemocnice Středočeského kraje, Obnova sanitních vozů (award notice of 2018-07-01, CPV 34114122). [source](https://ted.europa.eu/en/notice/-/detail/125849-2018)  
  **Predicted** If a buyer's TED award notice shows it bought ambulances, expect its call for the same class (same first five CPV digits) within one year either side of the 4th anniversary of that award. Window closes 2023-07-01.  
  **Happened** 2022-11-21, 508 days later: Oblastní nemocnice Kladno, a.s., nemocnice Středočeského kraje, Obnova sanitních vozidel. [ted:645680-2022](https://ted.europa.eu/en/notice/-/detail/645680-2022)
- **Saw** 2022-07-01: "Wojewódzka Stacja Pogotowia Ratunkowego i Transportu Sanitarnego ""Meditrans"" Samodzielny Publiczny Zakład Opieki Zdrowotnej w Warszawie"---Samodzielny Publiczny Zakład Opieki Zdrowotnej Wojewódzka Stacja Pogotowia Ratunkowego i Transportu Sanitarnego w Płocku---Samodzielny Publiczny Zakład Opieki Zdrowotnej „Meditrans Ostrołęka” Stacja Pogotowia Ratunkowego i Transportu Sanitarnego w Ostrołęce---Samodzielny Publiczny Zakład Opieki Zdrowotnej „RM-Meditrans” Stacja Pogotowia Ratunkowego i Transportu Sanitarnego w Siedlcach, Zakup 13 ambulansów typu C dla WSPRiTS Meditrans Warszawa (award notice of 2019-07-01, CPV 34114121). [source](https://ted.europa.eu/en/notice/-/detail/293830-2019)  
  **Predicted** If a buyer's TED award notice shows it bought ambulances, expect its call for the same class (same first five CPV digits) within one year either side of the 4th anniversary of that award. Window closes 2024-06-30.  
  **Happened** 2022-09-12, 73 days later: Stacja Pogotowia Ratunkowego, Dostawa ambulansu drogowego typu C wraz ze sprzętem medycznym. [ted:494858-2022](https://ted.europa.eu/en/notice/-/detail/494858-2022)
- **Saw** 2024-07-01: Stadt Alsdorf, Langzeitmiete von 2 + optional 1 Rettungstransportwagen (award notice of 2021-07-01, CPV 34114110). [source](https://ted.europa.eu/en/notice/-/detail/594607-2021)  
  **Predicted** If a buyer's TED award notice shows it bought ambulances, expect its call for the same class (same first five CPV digits) within one year either side of the 4th anniversary of that award. Window closes 2026-07-01.  
  **Happened** 2025-01-31, 214 days later: Stadt Alsdorf, Langzeitmiete von 2 RTW + 1 optional für 72 Montate mit Fahrgestellwechsel, Feuer- und Rettungswache. [ted:70252-2025](https://ted.europa.eu/en/notice/-/detail/70252-2025)
- **Saw** 2024-07-01: Wojewódzka Stacja Pogotowia Ratunkowego, ambulances (award notice of 2021-07-01, CPV 34114100). [source](https://ted.europa.eu/en/notice/-/detail/296496-2021)  
  **Predicted** If a buyer's TED award notice shows it bought ambulances, expect its call for the same class (same first five CPV digits) within one year either side of the 4th anniversary of that award. Window closes 2026-07-01.  
  **Happened** 2024-07-24, 23 days later: Wojewódzka Stacja Pogotowia Ratunkowego w Przemyślu Samodzielny Publiczny Zakład Opieki Zdrowotnej, Zakup ambulansów medycznych z napędem 4 x 4. [ted:444439-2024](https://ted.europa.eu/en/notice/-/detail/444439-2024)

Signals with no tender (false alarms): 2021-07-01 Stadt Leipzig, Branddirektion; 2022-07-01 Kujawsko-Pomorskie Inwestycje Medyczne Sp. z o.o.; 2023-07-02 Stadt Osnabrück – Fachdienst Öffentliche Aufträge.
Tenders with no signal (misses): [ted:821895-2026](https://ted.europa.eu/en/notice/-/detail/821895-2026) 2026-11-26; [ted:822521-2026](https://ted.europa.eu/en/notice/-/detail/822521-2026) 2026-11-26; [ted:823007-2026](https://ted.europa.eu/en/notice/-/detail/823007-2026) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
