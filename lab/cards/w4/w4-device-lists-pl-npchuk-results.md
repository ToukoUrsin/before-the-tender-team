# PARTIAL: Poland: hospital on a result list of a Ministry of Health cardiology equipment competition (echocardiograph, angiograph) -> its own tender for that device

**Idea.** The ministry's result announcement names every hospital that gets a grant for one named device; the hospital must buy the device itself.
**Rule.** If a hospital is on a Ministry of Health result list for an echocardiograph or angiograph grant, expect its own call for tenders on TED with a medical CPV (33) whose text names that device within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Polish Ministry of Health (gov.pl): announcements of the equipment competitions of the National Programme for Circulatory Diseases (NPChUK 2022-2032) and POLKARD

**Verdict: PARTIAL.** fails: lead time (median 14.5 days (need 30))

| | |
|---|---|
| Signals | 125 in the file, 108 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 46%: 50 of 108 (95% interval 37% to 56%) |
| Baseline 1: same organisations, random days away from the signal's own window | 26% (organisation level; after the signal: 46%; n=108) |
| Baseline 2: matched organisations without the signal | 18% (131 control organisations) |
| Same organisations, same length of time just before the signal | 33% |
| Lift over random days | 1.79 (95% interval 1.23 to 2.61) |
| Lift over matched organisations | 2.56 (95% interval 1.64 to 4.01) |
| Lead time (signal to tender) | median 14.5 days; middle half 7.0 to 27.8; 22% at least 30 days ahead (n=50) |
| Real tenders in scope | 22900; caught 154 (0.7%); missed 22746 |
| Of those in Viran's dataset | 84 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 108 | 42% (45) | 0.4% (90 of 22900) | 3.82 |
| balanced | 365 | 108 | 46% (50) | 0.7% (154 of 22900) | 1.79 |
| wide | 540 | 108 | 62% (67) | 1.2% (266 of 22900) | 1.89 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 108 scoreable signals (need 30)
- PASS **hit rate**: 46%, 95% interval 37% to 56% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 1.79 (95% interval 1.23 to 2.61) over a baseline of 26%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 2.56 (95% interval 1.64 to 4.01) over a baseline of 18%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 14.5 days (need 30)
- PASS **holds after the cut date**: cut 2024-10-10: before 32% (26 of 81), after 89% (24 of 27)

## Leakage
- Signals with any linked tender: 72. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 12 (24%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-10-10: before 32% (26 of 81), after 89% (24 of 27). Holds.

## Organisations
- 125 organisations in the signals, 108 found as buyers in the corpus (69 exact name, 37 by name inside name, 2 by key words, 0 by national id); 17 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-07-23: Narodowy Instytut Kardiologii Stefana kardynała Wyszyńskiego – Państwowy Instytut Badawczy, Result list: Narodowy Instytut Kardiologii Stefana kardynała Wyszyńskiego – Państwowy Instytut Badawczy, echocardiograph (competition of 2021), grant PLN 250000.0. [source](https://www.gov.pl/attachment/099ff619-40d8-40bd-a240-794e427d0f2d)  
  **Predicted** If a hospital is on a Ministry of Health result list for an echocardiograph or angiograph grant, expect its own call for tenders on TED with a medical CPV (33) whose text names that device within 365 days. Window closes 2022-07-23.  
  **Happened** 2021-10-13, 82 days later: Narodowy Instytut Kardiologii Stefana Kardynała Wyszyńskiego - Państwowy Instytut Badawczy, Dostawa aparatów echokoardiograficznych. [ted:518304-2021](https://ted.europa.eu/en/notice/-/detail/518304-2021)
- **Saw** 2024-10-08: UNI. SZPITAL KLINICZNY W BIAŁYMSTOKU, Result list: UNIWERSYTECKI SZPITAL KLINICZNY W BIAŁYMSTOKU, echocardiograph (Zakup echokardiografu z wieloma funkcjami echokardiografii tj. echokardiografu z), grant PLN 800000.0. [source](https://www.gov.pl/attachment/383e5fd8-dd18-4e23-9cc6-97f6968f4286)  
  **Predicted** If a hospital is on a Ministry of Health result list for an echocardiograph or angiograph grant, expect its own call for tenders on TED with a medical CPV (33) whose text names that device within 365 days. Window closes 2025-10-08.  
  **Happened** 2024-10-15, 7 days later: Uniwersytecki Szpital Kliniczny w Białymstoku, Dostawa echokardiografu z funkcją echokardiografii przezprzełykowej oraz wewnątrzsercowej. [ted:621431-2024](https://ted.europa.eu/en/notice/-/detail/621431-2024)
- **Saw** 2024-10-08: 4 WOJSKOWY SZPITAL KLINICZNY Z POLIKLINIKĄ SAM. PUBLICZNY ZAKŁAD OPIEKI ZDROWOTNEJ WE WROCŁAWIU, Result list: 4 WOJSKOWY SZPITAL KLINICZNY Z POLIKLINIKĄ SAMODZIELNY PUBLICZNY ZAKŁAD OPIEKI ZDROWOTNEJ WE WROCŁAWIU, echocardiograph (Zakup echokardiografu z funkcją echokardiografii przezprzełykowej. Kryterium oce), grant PLN 600000.0. [source](https://www.gov.pl/attachment/383e5fd8-dd18-4e23-9cc6-97f6968f4286)  
  **Predicted** If a hospital is on a Ministry of Health result list for an echocardiograph or angiograph grant, expect its own call for tenders on TED with a medical CPV (33) whose text names that device within 365 days. Window closes 2025-10-08.  
  **Happened** 2024-10-10, 2 days later: 4. Wojskowy Szpital Kliniczny z Polikliniką Samodzielny Publiczny Zakład Opieki Zdrowotnej we Wrocławiu, Dostawa echokardiografu i ultrasonografów. [ted:611520-2024](https://ted.europa.eu/en/notice/-/detail/611520-2024)
- **Saw** 2024-10-17: Wojewódzki Szpital Specjalistyczny Im. Stefana Kardynała Wyszyńskiego Sam. Publiczny Zakład Opieki Zdrowotnej w Lublinie, Result list: Wojewódzki Szpital Specjalistyczny Im. Stefana Kardynała Wyszyńskiego Samodzielny Publiczny Zakład Opieki Zdrowotnej w Lublinie, angiograph (Angiograf jednopłaszczyznowy), grant PLN 3000000.0. [source](https://www.gov.pl/attachment/5d519896-7a05-42ad-80e0-888137145080)  
  **Predicted** If a hospital is on a Ministry of Health result list for an echocardiograph or angiograph grant, expect its own call for tenders on TED with a medical CPV (33) whose text names that device within 365 days. Window closes 2025-10-17.  
  **Happened** 2024-10-31, 14 days later: Wojewódzki Szpital Specjalistyczny im. Stefana Kardynała Wyszyńskiego Samodzielny Publiczny Zakład Opieki Zdrowotnej, Dostawa wyrobów radiodiagnostycznych dla potrzeb Zakładu Diagnostyki Radiologicznej i Oddziału Chirurgii Naczyniowej z możliwością składania ofert częściowych. [ted:664119-2024](https://ted.europa.eu/en/notice/-/detail/664119-2024)
- **Saw** 2024-10-17: Wojewódzki Szpital im. św. Ojca Pio w Przemyślu, Result list: Wojewódzki Szpital im. św. Ojca Pio w Przemyślu, angiograph (Angiograf dwupłaszczyznowy), grant PLN 4500000.0. [source](https://www.gov.pl/attachment/5d519896-7a05-42ad-80e0-888137145080)  
  **Predicted** If a hospital is on a Ministry of Health result list for an echocardiograph or angiograph grant, expect its own call for tenders on TED with a medical CPV (33) whose text names that device within 365 days. Window closes 2025-10-17.  
  **Happened** 2024-11-13, 27 days later: Wojewódzki Szpital im. Św. Ojca Pio w Przemyślu, Zakup angiografu dwupłaszczyznowego wraz z niezbędnym wyposażeniem oraz dostosowaniem pomieszczeń. [ted:691206-2024](https://ted.europa.eu/en/notice/-/detail/691206-2024)

Signals with no tender (false alarms): 2021-07-23 Kliniczny Szpital Wojewódzki Nr 2 im. św. Jadwigi Królowej w Rzeszowie; 2024-10-08 WOJ. SZPITAL ZESPOLONY IM. L. RYDYGIERA W TORUNIU; 2024-10-08 SAMODZIELNY PUBLICZNY ZESPÓŁ ZAKŁADÓW OPIEKI ZDROWOTNEJ POWIATOWY SZPITAL SPECJALISTYCZNY W STALOWEJ WOLI.
Tenders with no signal (misses): [ted:824744-2026](https://ted.europa.eu/en/notice/-/detail/824744-2026) 2026-11-27; [ted:825130-2026](https://ted.europa.eu/en/notice/-/detail/825130-2026) 2026-11-27; [ted:825470-2026](https://ted.europa.eu/en/notice/-/detail/825470-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
