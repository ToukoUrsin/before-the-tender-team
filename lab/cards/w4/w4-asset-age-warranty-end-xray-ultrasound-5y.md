# DEAD: Warranty and service end after the buyer's own award: an X-ray or ultrasound device, 5 years on -> maintenance tender

**Idea.** A new scanner comes with a warranty or a first service period. When it ends, the hospital must buy maintenance. The award notice dates the start of that clock.
**Rule.** If a buyer's TED award notice shows it bought an X-ray or ultrasound device, expect its call for repair and maintenance of medical equipment that names that kind of device within one year either side of the 5th anniversary of the award.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED contract award notices (Commission TED CSV open data 2006-2023, TED 2023-2026)

**Verdict: DEAD.** no better than the same organisations on a random day: lift 0.97, interval 0.84 to 1.13, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 2211 in the file, 2117 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 14%: 298 of 2117 (95% interval 13% to 16%) |
| Baseline 1: same organisations, random days away from the signal's own window | 15% (organisation level; after the signal: 15%; n=1979) |
| Baseline 2: matched organisations without the signal | 11% (827 control organisations) |
| Same organisations, same length of time just before the signal | 15% |
| Lift over random days | 0.97 (95% interval 0.84 to 1.13) |
| Lift over matched organisations | 1.33 (95% interval 1.13 to 1.57) |
| Lead time (signal to tender) | median 249.0 days; middle half 90.2 to 464.2; 90% at least 30 days ahead (n=298) |
| Real tenders in scope | 5880; caught 564 (9.6%); missed 5316 |
| Of those in Viran's dataset | 40 in scope, 3 caught |

## What to tune: how far after the anniversary we still wait
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 2117 | 12% (248) | 7.4% (438 of 5880) | 0.94 |
| balanced | 365 | 2117 | 14% (298) | 9.6% (564 of 5880) | 0.97 |
| wide | 730 | 1551 | 18% (282) | 12% (733 of 5880) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 2117 scoreable signals (need 30)
- PASS **hit rate**: 14%, 95% interval 13% to 16% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.97 (95% interval 0.84 to 1.13) over a baseline of 15%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.33 (95% interval 1.13 to 1.57) over a baseline of 11%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 249.0 days (need 30)
- FAIL **holds after the cut date**: cut 2023-07-02: before 14% (222 of 1551), after 13% (76 of 566)

## Leakage
- Signals with any linked tender: 406. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 3 (1.0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 2211.

## Out of time
- cut 2023-07-02: before 14% (222 of 1551), after 13% (76 of 566). Does not hold.

## Organisations
- 1521 organisations in the signals, 1445 found as buyers in the corpus (1278 exact name, 120 by name inside name, 47 by key words, 0 by national id); 76 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-07-01: Świętokrzyskie Centrum Onkologii Samodzielny Publiczny Zakład Opieki Zdrowotnej, Stacja opisowa lekarska mammograficzna - szt. 1. (award notice of 2017-07-01, CPV 33112200). [source](https://ted.europa.eu/en/notice/-/detail/489771-2017)  
  **Predicted** If a buyer's TED award notice shows it bought an X-ray or ultrasound device, expect its call for repair and maintenance of medical equipment that names that kind of device within one year either side of the 5th anniversary of the award. Window closes 2023-07-01.  
  **Happened** 2022-03-07, 249 days later: Świętokrzyskie Centrum Onkologii Samodzielny Publiczny Zakład Opieki Zdrowotnej, Wykonywanie obsługi serwisowej urządzeń medycznych dla Świętokrzyskiego Centrum Onkologii w Kielcach. [ted:119880-2022](https://ted.europa.eu/en/notice/-/detail/119880-2022)
- **Saw** 2021-07-01: Markusovszky Egyetemi Oktatókórház, 1 db Digitális panoráma röntgen beszerzése. (award notice of 2017-07-01, CPV 33111000). [source](https://ted.europa.eu/en/notice/-/detail/354268-2017)  
  **Predicted** If a buyer's TED award notice shows it bought an X-ray or ultrasound device, expect its call for repair and maintenance of medical equipment that names that kind of device within one year either side of the 5th anniversary of the award. Window closes 2023-07-01.  
  **Happened** 2021-09-29, 90 days later: Markusovszky Egyetemi Oktatókórház, Különféle kórházi készülékek karbantartása. [ted:491981-2021](https://ted.europa.eu/en/notice/-/detail/491981-2021)
- **Saw** 2021-07-01: Instytut „Pomnik-Centrum Zdrowia Dziecka”, an X-ray or ultrasound device (award notice of 2017-07-01, CPV 33112200). [source](https://ted.europa.eu/en/notice/-/detail/327093-2017)  
  **Predicted** If a buyer's TED award notice shows it bought an X-ray or ultrasound device, expect its call for repair and maintenance of medical equipment that names that kind of device within one year either side of the 5th anniversary of the award. Window closes 2023-07-01.  
  **Happened** 2021-08-03, 33 days later: Instytut "Pomnik-Centrum Zdrowia Dziecka", ZP/CZD/097/21 Obsługa serwisowa aparatury medycznej - 36 pakietów. [ted:394369-2021](https://ted.europa.eu/en/notice/-/detail/394369-2021)
- **Saw** 2022-07-01: Podhalański Szpital Specjalistyczny im. Jana Pawła II, Zestaw bezpolimerowy do angioplastyki wieńcowej (award notice of 2018-07-01, CPV 33111710). [source](https://ted.europa.eu/en/notice/-/detail/352918-2018)  
  **Predicted** If a buyer's TED award notice shows it bought an X-ray or ultrasound device, expect its call for repair and maintenance of medical equipment that names that kind of device within one year either side of the 5th anniversary of the award. Window closes 2024-06-30.  
  **Happened** 2023-10-06, 462 days later: Podhalański Szpital Specjalistyczny im. Jana Pawła II, Pogwarancyjna obsługa serwisowa angiografu ARTIS ZEE FLOOR, stacji roboczej   SYNGO X WORKPLACE, polifizjografu SENSIS VIBE HEMO, aparatu RTG CIOS ALPHA u Zamawiającego. [ted:601522-2023](https://ted.europa.eu/en/notice/-/detail/601522-2023)
- **Saw** 2023-07-02: Szpital Uniwersytecki w Krakowie, 1 (award notice of 2019-07-01, CPV 33111400). [source](https://ted.europa.eu/en/notice/-/detail/337306-2019)  
  **Predicted** If a buyer's TED award notice shows it bought an X-ray or ultrasound device, expect its call for repair and maintenance of medical equipment that names that kind of device within one year either side of the 5th anniversary of the award. Window closes 2025-07-01.  
  **Happened** 2025-03-17, 624 days later: SZPITAL UNIWERSYTECKI W KRAKOWIE, DFP.271.34.2025.AB - Obsługa serwisowa myjni, aparatów usg, aparatów rtg, analizatora do amplifikacji. [ted:169322-2025](https://ted.europa.eu/en/notice/-/detail/169322-2025)

Signals with no tender (false alarms): 2021-07-01 Spitalul Orasenesc Negresti Oas; 2022-07-01 Fondation Adolphe-de-Rothschild; 2023-07-02 Departamento de Salud Valencia Arnau de Vilanova-Llíria; Dirección Económica-Gerencia.
Tenders with no signal (misses): [ted:825074-2026](https://ted.europa.eu/en/notice/-/detail/825074-2026) 2026-11-27; [ted:825196-2026](https://ted.europa.eu/en/notice/-/detail/825196-2026) 2026-11-27; [ted:825459-2026](https://ted.europa.eu/en/notice/-/detail/825459-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
