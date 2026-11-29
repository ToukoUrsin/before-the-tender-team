# DEAD: Asset age from the buyer's own past award: ambulances, 6 years on

**Idea.** The buyer's own award notice is the birth certificate of the asset: 6 years later it is due for replacement.
**Rule.** If a buyer's TED award notice shows it bought ambulances, expect its call for the same class (same first five CPV digits) within one year either side of the 6th anniversary of that award.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED contract award notices 2006-2023 (Commission TED CSV open data) 

**Verdict: DEAD.** no better than the same organisations on a random day: lift 0.96, interval 0.84 to 1.10, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 635 in the file, 603 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 43%: 257 of 603 (95% interval 39% to 47%) |
| Baseline 1: same organisations, random days away from the signal's own window | 44% (organisation level; after the signal: 42%; n=563) |
| Baseline 2: matched organisations without the signal | 53% (327 control organisations) |
| Same organisations, same length of time just before the signal | 49% |
| Lift over random days | 0.96 (95% interval 0.84 to 1.10) |
| Lift over matched organisations | 0.81 (95% interval 0.72 to 0.91) |
| Lead time (signal to tender) | median 198.0 days; middle half 73.0 to 341.0; 86% at least 30 days ahead (n=257) |
| Real tenders in scope | 1255; caught 670 (53%); missed 585 |
| Of those in Viran's dataset | 7 in scope, 2 caught |

## What to tune: how far after the anniversary we still wait
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 603 | 39% (236) | 44% (557 of 1255) | 1.01 |
| balanced | 365 | 603 | 43% (257) | 53% (670 of 1255) | 0.96 |
| wide | 730 | 423 | 46% (195) | 66% (830 of 1255) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 603 scoreable signals (need 30)
- PASS **hit rate**: 43%, 95% interval 39% to 47% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.96 (95% interval 0.84 to 1.10) over a baseline of 44%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 0.81 (95% interval 0.72 to 0.91) over a baseline of 53%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 198.0 days (need 30)
- FAIL **holds after the cut date**: cut 2023-07-02: before 42% (176 of 423), after 45% (81 of 180)

## Leakage
- Signals with any linked tender: 292. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 6 (2.3%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 635.

## Out of time
- cut 2023-07-02: before 42% (176 of 423), after 45% (81 of 180). Does not hold.

## Organisations
- 501 organisations in the signals, 473 found as buyers in the corpus (399 exact name, 64 by name inside name, 10 by key words, 0 by national id); 28 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-05-13: Inköp Gävleborg, ambulances (award notice of 2016-05-13, CPV 34114110). [source](https://ted.europa.eu/en/notice/-/detail/169289-2016)  
  **Predicted** If a buyer's TED award notice shows it bought ambulances, expect its call for the same class (same first five CPV digits) within one year either side of the 6th anniversary of that award. Window closes 2023-05-13.  
  **Happened** 2022-10-24, 529 days later: Inköp Gävleborg, Släckfordon till Gästrike Räddningstjänst med leverans under 2024. [ted:584000-2022](https://ted.europa.eu/en/notice/-/detail/584000-2022)
- **Saw** 2021-05-19: Wojewódzka Stacja Pogotowia Ratunkowego w Szczecinie, Dostawa ambulansów szt. 15 (award notice of 2016-05-19, CPV 34114100). [source](https://ted.europa.eu/en/notice/-/detail/174154-2016)  
  **Predicted** If a buyer's TED award notice shows it bought ambulances, expect its call for the same class (same first five CPV digits) within one year either side of the 6th anniversary of that award. Window closes 2023-05-19.  
  **Happened** 2021-06-11, 23 days later: Stacja Pogotowia Ratunkowego, Dostawa ambulansów drogowych typu C. [ted:291762-2021](https://ted.europa.eu/en/notice/-/detail/291762-2021)
- **Saw** 2021-06-27: Kreis Höxter -Der Landrat-, Lieferung und Ausbau von 6 Rettungstransportwagen nach DIN EN 1789:2007+A2:2014 Typ C (award notice of 2016-06-27, CPV 34114110). [source](https://ted.europa.eu/en/notice/-/detail/223092-2016)  
  **Predicted** If a buyer's TED award notice shows it bought ambulances, expect its call for the same class (same first five CPV digits) within one year either side of the 6th anniversary of that award. Window closes 2023-06-27.  
  **Happened** 2022-06-03, 341 days later: Kreis Lippe - Der Landrat, Lieferung von Rettungswagen nach DIN EN 1789:2020-12 für die Kreise Höxter, Lippe, Paderborn in 2022. [ted:296562-2022](https://ted.europa.eu/en/notice/-/detail/296562-2022)
- **Saw** 2022-07-01: Wojewódzka Stacja Pogotowia Ratunkowego i Transportu Sanitarnego „Meditrans” SPZOZ w Warszawie, Zakup w formie leasingu operacyjnego, z opcją wykupu: ambulansów z wyposażeniem medycznym rozszerzonym (6 szt.) (award notice of 2017-07-01, CPV 34114121). [source](https://ted.europa.eu/en/notice/-/detail/47500-2017)  
  **Predicted** If a buyer's TED award notice shows it bought ambulances, expect its call for the same class (same first five CPV digits) within one year either side of the 6th anniversary of that award. Window closes 2024-06-30.  
  **Happened** 2022-09-12, 73 days later: Stacja Pogotowia Ratunkowego, Dostawa ambulansu drogowego typu C wraz ze sprzętem medycznym. [ted:494858-2022](https://ted.europa.eu/en/notice/-/detail/494858-2022)
- **Saw** 2024-07-01: Zdravotnická záchranná služba Moravskoslezského kraje; příspěvková organizace, Dodání vozidel RV (award notice of 2019-07-01, CPV 34114122). [source](https://ted.europa.eu/en/notice/-/detail/185974-2019)  
  **Predicted** If a buyer's TED award notice shows it bought ambulances, expect its call for the same class (same first five CPV digits) within one year either side of the 6th anniversary of that award. Window closes 2026-07-01.  
  **Happened** 2025-01-15, 198 days later: Zdravotnická záchranná služba Moravskoslezského kraje, příspěvková organizace, Dodání sanitních vozidel. [ted:28430-2025](https://ted.europa.eu/en/notice/-/detail/28430-2025)

Signals with no tender (false alarms): 2021-01-05 SDIS 33 Gironde; 2022-07-01 Region Skåne, Koncerninköp; 2023-07-02 Ministero dell'Interno — Dipartimento dei Vigili del Fuoco, del Soccorso Pubblico e della Difesa Civile — Direzione Centrale per le Risorse Logistiche e Strumentali — Ufficio Mezzi, Materiali ed Attrezzature.
Tenders with no signal (misses): [ted:821895-2026](https://ted.europa.eu/en/notice/-/detail/821895-2026) 2026-11-26; [ted:822521-2026](https://ted.europa.eu/en/notice/-/detail/822521-2026) 2026-11-26; [ted:819879-2026](https://ted.europa.eu/en/notice/-/detail/819879-2026) 2026-11-25.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
