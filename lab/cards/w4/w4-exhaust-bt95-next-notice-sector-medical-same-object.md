# PROVEN: TED next-notice field, sector medical (same title start)

**Idea.** When a buyer writes in its own tender notice when the next call for the same thing will be published, the next call comes then.
**Rule.** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV and the same title start within 90 days either side of the stated date.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED notices 2021 to 2026: the old form field 'Estimated timing for further notices to be published' (recurrent procurement, section VI.1) and its eForms successor BT-95 (RecurringProcurementDescription)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 4565 in the file, 3941 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 36%: 1399 of 3941 (95% interval 34% to 37%) |
| Baseline 1: same organisations, random days away from the signal's own window | 23% (organisation level; after the signal: 36%; n=3941) |
| Baseline 2: matched organisations without the signal | 2.5% (2193 control organisations) |
| Same organisations, same length of time just before the signal | 26% |
| Lift over random days | 1.51 (95% interval 1.41 to 1.62) |
| Lift over matched organisations | 14.44 (95% interval 11.81 to 17.66) |
| Lead time (signal to tender) | median 392.0 days; middle half 341.0 to 693.0; 99% at least 30 days ahead (n=1399) |
| Real tenders in scope | 113829; caught 2114 (1.9%); missed 111715 |
| Of those in Viran's dataset | 897 in scope, 3 caught |

## What to tune: how far from the stated date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 4003 | 28% (1102) | 1.3% (1489 of 113829) | 1.49 |
| balanced | 90 | 3941 | 36% (1399) | 1.9% (2114 of 113829) | 1.51 |
| wide | 270 | 3587 | 45% (1618) | 2.8% (3225 of 113829) | 1.26 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 3941 scoreable signals (need 30)
- PASS **hit rate**: 36%, 95% interval 34% to 37% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 1.51 (95% interval 1.41 to 1.62) over a baseline of 23%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 14.44 (95% interval 11.81 to 17.66) over a baseline of 2.5%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 392.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-02-08: before 34% (929 of 2760), after 40% (470 of 1181)

## Leakage
- Signals with any linked tender: 1813. Tender on or before the signal (and none after): 0. Same procedure as the signal: 1. Share not ahead: 0%.
- Hits inside 7 days: 2 (0.1%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 4565.

## Out of time
- cut 2023-02-08: before 34% (929 of 2760), after 40% (470 of 1181). Holds.

## Organisations
- 1082 organisations in the signals, 1082 found as buyers in the corpus (601 exact name, 0 by name inside name, 0 by key words, 481 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-08-25: Instytut "Centrum Zdrowia Matki Polki", ZP/53/2021 - Dostawa produktów leczniczych - cytostatyków dla Instytutu „CZMP” | Estimated timing for further notices: 24 miesiące | parsed window 2023-05-25..2023-11-25 (relative) (430573-2021). [source](https://ted.europa.eu/en/notice/-/detail/430573-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV and the same title start within 90 days either side of the stated date. Window closes 2023-11-23.  
  **Happened** 2023-11-09, 806 days later: Instytut "Centrum Zdrowia Matki Polki", ZP/90/2023 - Dostawa produktów leczniczych stosowanych w ramach programów lekowych oraz immunoglobulin ludzkich dla Instytutu „CZMP”. [ted:679423-2023](https://ted.europa.eu/en/notice/-/detail/679423-2023)
- **Saw** 2023-03-10: Zespół Opieki Zdrowotnej w Dębicy, PRODUKTY LECZNICZE: LEKI RÓŻNE W PAKIETACH I – IV DLA APTEKI SZPITALNEJ W ZESPOLE OPIEKI ZDROWOTNEJ W DĘBICY | Estimated timing for further notices: Marzec 2025r. | parsed window 2025-03-01..2025-03-31 (month) (146760-2023). [source](https://ted.europa.eu/en/notice/-/detail/146760-2023)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV and the same title start within 90 days either side of the stated date. Window closes 2025-06-14.  
  **Happened** 2025-01-31, 693 days later: Zespół Opieki Zdrowotnej w Dębicy, PRODUKTY LECZNICZE: LEKI RÓŻNE W PAKIETACH II – III  DLA APTEKI SZPITALNEJ  W ZESPOLE OPIEKI ZDROWOTNEJ W DĘBICY. [ted:69043-2025](https://ted.europa.eu/en/notice/-/detail/69043-2025)
- **Saw** 2023-07-07: Uniwersytet Warmińsko-Mazurski w Olsztynie, Dostawa sukcesywna leków weterynaryjnych dla dużych zwierząt do Wydziału Medycyny Weterynaryjnej Uniwersytetu Warmińsko-Mazurskiego w Olsztynie. | Estimated timing for further notices: Termin realizacji umowy wynosi 12 miesięcy od daty zawarcia umowy. Przewidywany termin publikacji kolejnych ogłosze (409231-2023). [source](https://ted.europa.eu/en/notice/-/detail/409231-2023)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV and the same title start within 90 days either side of the stated date. Window closes 2024-09-29.  
  **Happened** 2024-06-12, 341 days later: UNIWERSYTET WARMIŃSKO-MAZURSKI W OLSZTYNIE, „Dostawa sukcesywna leków weterynaryjnych dla małych zwierząt do jednostek Wydziału Medycyny Weterynaryjnej.”. [ted:347201-2024](https://ted.europa.eu/en/notice/-/detail/347201-2024)
- **Saw** 2023-08-02: Szpital Specjalistyczny w Brzozowie Podkarpacki Ośrodek Onkologiczny im. ks. B. Markiewicza, Dostawa produktów leczniczych | Estimated timing for further notices: lipiec 2024r. | parsed window 2024-07-01..2024-07-31 (month) (469398-2023). [source](https://ted.europa.eu/en/notice/-/detail/469398-2023)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV and the same title start within 90 days either side of the stated date. Window closes 2024-10-14.  
  **Happened** 2024-05-03, 275 days later: Szpital Specjalistyczny w Brzozowie Podkarpacki Ośrodek Onkologiczny im.Ks. B.Markiewicza, Dostawa produktów leczniczych. [ted:263841-2024](https://ted.europa.eu/en/notice/-/detail/263841-2024)
- **Saw** 2023-08-30: Uniwersyteckie Centrum Medycyny Morskiej i Tropikalnej, SUKCESYWNE DOSTAWY SZCZEPIONEK | Estimated timing for further notices: III /IV kwartał 2024 r. | parsed window 2024-10-01..2024-12-31 (quarter) (524083-2023). [source](https://ted.europa.eu/en/notice/-/detail/524083-2023)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV and the same title start within 90 days either side of the stated date. Window closes 2025-02-13.  
  **Happened** 2024-09-25, 392 days later: UNIWERSYTECKIE CENTRUM MEDYCYNY MORSKIEJ I TROPIKALNEJ, SUKCESYWNE DOSTAWY SZCZEPIONEK. [ted:575541-2024](https://ted.europa.eu/en/notice/-/detail/575541-2024)

Signals with no tender (false alarms): 2023-01-30 СПЕЦИАЛИЗИРАНА БОЛНИЦА ЗА АКТИВНО ЛЕЧЕНИЕ НА ОНКОЛОГИЧНИ ЗАБОЛЯВАНИЯ Д-Р МАРКО АНТОНОВ МАРКОВ-ВАРНА ЕООД (60270-2023); 2021-02-16 Centre hospitalier régional d'Orléans (79040-2021); 2022-01-19 Institut Català de la Salut-Hospital Universitari Vall d'Hebron (28568-2022).
Tenders with no signal (misses): [ted:824574-2026](https://ted.europa.eu/en/notice/-/detail/824574-2026) 2026-11-27; [ted:824618-2026](https://ted.europa.eu/en/notice/-/detail/824618-2026) 2026-11-27; [ted:824628-2026](https://ted.europa.eu/en/notice/-/detail/824628-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
