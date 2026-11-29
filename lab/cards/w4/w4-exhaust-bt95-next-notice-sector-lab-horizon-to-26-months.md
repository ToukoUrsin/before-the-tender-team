# PARTIAL: TED next-notice field, sector lab (stated date at most 26 months ahead)

**Idea.** When a buyer writes in its own tender notice when the next call for the same thing will be published, the next call comes then.
**Rule.** If a buyer's notice states that the next call comes within 26 months, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED notices 2021 to 2026: the old form field 'Estimated timing for further notices to be published' (recurrent procurement, section VI.1) and its eForms successor BT-95 (RecurringProcurementDescription)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.71 (95% interval 1.04 to 2.81) over a baseline of 29%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 52 in the file, 51 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 51%: 26 of 51 (95% interval 38% to 64%) |
| Baseline 1: same organisations, random days away from the signal's own window | 29% (organisation level; after the signal: 51%; n=51) |
| Baseline 2: matched organisations without the signal | 9.8% (160 control organisations) |
| Same organisations, same length of time just before the signal | 41% |
| Lift over random days | 1.71 (95% interval 1.04 to 2.81) |
| Lift over matched organisations | 4.82 (95% interval 2.09 to 11.09) |
| Lead time (signal to tender) | median 358.0 days; middle half 257.0 to 651.8; 96% at least 30 days ahead (n=26) |
| Real tenders in scope | 6421; caught 42 (0.7%); missed 6379 |
| Of those in Viran's dataset | 13 in scope, 0 caught |

## What to tune: how far from the stated date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 51 | 47% (24) | 0.4% (27 of 6421) | 2.01 |
| balanced | 90 | 51 | 51% (26) | 0.7% (42 of 6421) | 1.71 |
| wide | 270 | 51 | 55% (28) | 0.9% (59 of 6421) | 1.27 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 51 scoreable signals (need 30)
- PASS **hit rate**: 51%, 95% interval 38% to 64% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.71 (95% interval 1.04 to 2.81) over a baseline of 29%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 4.82 (95% interval 2.09 to 11.09) over a baseline of 9.8%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 358.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-04-19: before 50% (18 of 36), after 53% (8 of 15)

## Leakage
- Signals with any linked tender: 31. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (3.8%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 52.

## Out of time
- cut 2023-04-19: before 50% (18 of 36), after 53% (8 of 15). Holds.

## Organisations
- 36 organisations in the signals, 36 found as buyers in the corpus (18 exact name, 0 by name inside name, 0 by key words, 18 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-08-20: Instytut "Centrum Zdrowia Matki Polki", ZP/61/2021 – Dostawa sprzętu laboratoryjnego dla Instytutu „CZMP” | Estimated timing for further notices: 24 miesiace | parsed window 2023-05-20..2023-11-20 (relative) (422613-2021). [source](https://ted.europa.eu/en/notice/-/detail/422613-2021)  
  **Predicted** If a buyer's notice states that the next call comes within 26 months, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2023-11-18.  
  **Happened** 2023-07-31, 710 days later: Instytut "Centrum Zdrowia Matki Polki", „ZP/58/2023 - Dostawa sprzętu do aspiracyjno – próżniowego systemu pobierania krwi do badań laboratoryjnych oraz sprzętu do aspiracyjnego zamkniętego systemu pobierania moczu dla Instytutu „CZMP”,. [ted:462495-2023](https://ted.europa.eu/en/notice/-/detail/462495-2023)
- **Saw** 2021-10-08: Instytut Niskich Temperatur i Badań Strukturalnych im. Włodzimierza Trzebiatowskiego Polskiej Akademii Nauk, Dostawa aparatury naukowo – badawczej dla INTiBS PAN we Wrocławiu z podziałem na 2 zadania | Estimated timing for further notices: 12.2021 | parsed window 2021-12-01..2021-12-31 (month) (508200-2021). [source](https://ted.europa.eu/en/notice/-/detail/508200-2021)  
  **Predicted** If a buyer's notice states that the next call comes within 26 months, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2022-03-16.  
  **Happened** 2021-12-10, 63 days later: Instytut Niskich Temperatur i Badań Strukturalnych im. Włodzimierza Trzebiatowskiego Polskiej Akademii Nauk, Przedmiotem zamówienia jest dostawa aparatury naukowo – badawczej dla INTiBS PAN we Wrocławiu z podziałem na 2 zadania.. [ted:629876-2021](https://ted.europa.eu/en/notice/-/detail/629876-2021)
- **Saw** 2021-11-26: Statens Serum Institut, Levering af sealing mats | Estimated timing for further notices: 2022 | parsed window 2022-01-01..2022-12-31 (year) (603069-2021). [source](https://ted.europa.eu/en/notice/-/detail/603069-2021)  
  **Predicted** If a buyer's notice states that the next call comes within 26 months, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2022-09-30.  
  **Happened** 2022-07-20, 236 days later: Statens Serum Institut, Udbud på levering af 50 µl conductive filter tips til brug på Hamilton® Microlab® vantage liquid handling systems®. [ted:393947-2022](https://ted.europa.eu/en/notice/-/detail/393947-2022)
- **Saw** 2022-09-28: Pomorski Uniwersytet Medyczny w Szczecinie, Dostawa akcesoriów i materiałów laboratoryjnych | Estimated timing for further notices: IV kwartał 2023 roku | parsed window 2023-10-01..2023-12-31 (quarter) (528711-2022). [source](https://ted.europa.eu/en/notice/-/detail/528711-2022)  
  **Predicted** If a buyer's notice states that the next call comes within 26 months, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2024-02-13.  
  **Happened** 2023-09-15, 352 days later: Pomorski Uniwersytet Medyczny w Szczecinie, Dzierżawa spektrometru mas z chromatografem cieczowym do analiz toksykologicznych: UHPLC-MS/MS. [ted:557698-2023](https://ted.europa.eu/en/notice/-/detail/557698-2023)
- **Saw** 2023-10-23: Samodzielny Publiczny Zakład Opieki Zdrowotnej MSWiA we Wrocławiu, Dostawa odczynników z dzierżawą analizatorów dla Laboratorium we Wrocławiu i Jeleniej Górze | Estimated timing for further notices: październik 2025 | parsed window 2025-10-01..2025-10-31 (month) (640427-2023). [source](https://ted.europa.eu/en/notice/-/detail/640427-2023)  
  **Predicted** If a buyer's notice states that the next call comes within 26 months, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2026-01-14.  
  **Happened** 2025-08-01, 648 days later: Samodzielny Publiczny Zakład Opieki Zdrowotnej, Sukcesywne dostawy art. laboratoryjnych i bakteriologicznych (odczynniki, testy, materiały kontrolne, zużywalne, jednorazowe) wraz z dzierżawą analizatorów. [ted:506408-2025](https://ted.europa.eu/en/notice/-/detail/506408-2025)

Signals with no tender (false alarms): 2023-01-20 uniha GCS (41187-2023); 2023-09-04 Instytut Fizyki Jądrowej im. Henryka Niewodniczańskiego Polskiej Akademii Nauk (532128-2023); 2021-09-01 Międzynarodowy Instytut Mechanizmów i Maszyn Molekularnych Polskiej Akademii Nauk (441380-2021).
Tenders with no signal (misses): [ted:824834-2026](https://ted.europa.eu/en/notice/-/detail/824834-2026) 2026-11-27; [ted:825870-2026](https://ted.europa.eu/en/notice/-/detail/825870-2026) 2026-11-27; [ted:826473-2026](https://ted.europa.eu/en/notice/-/detail/826473-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
