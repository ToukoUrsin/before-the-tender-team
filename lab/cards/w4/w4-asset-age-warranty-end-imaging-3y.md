# DEAD: Warranty and service end after the buyer's own award: a CT, MRI or radiotherapy unit, 3 years on -> maintenance tender

**Idea.** A new scanner comes with a warranty or a first service period. When it ends, the hospital must buy maintenance. The award notice dates the start of that clock.
**Rule.** If a buyer's TED award notice shows it bought a CT, MRI or radiotherapy unit, expect its call for repair and maintenance of medical equipment that names that kind of device within one year either side of the 3rd anniversary of the award.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED contract award notices (Commission TED CSV open data 2006-2023, TED 2023-2026)

**Verdict: DEAD.** no better than the same organisations on a random day: lift 1.10, interval 0.88 to 1.38, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 1097 in the file, 1080 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 14%: 147 of 1080 (95% interval 12% to 16%) |
| Baseline 1: same organisations, random days away from the signal's own window | 12% (organisation level; after the signal: 13%; n=1018) |
| Baseline 2: matched organisations without the signal | 8.2% (825 control organisations) |
| Same organisations, same length of time just before the signal | 12% |
| Lift over random days | 1.10 (95% interval 0.88 to 1.38) |
| Lift over matched organisations | 1.65 (95% interval 1.29 to 2.12) |
| Lead time (signal to tender) | median 282.0 days; middle half 117.0 to 481.0; 87% at least 30 days ahead (n=147) |
| Real tenders in scope | 4494; caught 284 (6.3%); missed 4210 |
| Of those in Viran's dataset | 34 in scope, 6 caught |

## What to tune: how far after the anniversary we still wait
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 1080 | 11% (117) | 4.7% (210 of 4494) | 1.03 |
| balanced | 365 | 1080 | 14% (147) | 6.3% (284 of 4494) | 1.10 |
| wide | 730 | 770 | 15% (118) | 8.8% (397 of 4494) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1080 scoreable signals (need 30)
- PASS **hit rate**: 14%, 95% interval 12% to 16% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.10 (95% interval 0.88 to 1.38) over a baseline of 12%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 1.65 (95% interval 1.29 to 2.12) over a baseline of 8.2%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 282.0 days (need 30)
- FAIL **holds after the cut date**: cut 2023-07-02: before 13% (102 of 770), after 15% (45 of 310)

## Leakage
- Signals with any linked tender: 181. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 4 (2.7%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 1097.

## Out of time
- cut 2023-07-02: before 13% (102 of 770), after 15% (45 of 310). Does not hold.

## Organisations
- 875 organisations in the signals, 858 found as buyers in the corpus (818 exact name, 32 by name inside name, 8 by key words, 0 by national id); 17 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-07-01: Ministrstvo za zdravje---Univerzitetni klinični center Maribor, a CT, MRI or radiotherapy unit (award notice of 2020-07-01, CPV 33113000). [source](https://ted.europa.eu/en/notice/-/detail/16213-2020)  
  **Predicted** If a buyer's TED award notice shows it bought a CT, MRI or radiotherapy unit, expect its call for repair and maintenance of medical equipment that names that kind of device within one year either side of the 3rd anniversary of the award. Window closes 2024-06-30.  
  **Happened** 2023-10-25, 481 days later: UNIVERZITETNI KLINIČNI CENTER MARIBOR, Polno vzdrževanje naprave MR GE Signa Excite HDXt 3.0T na Radiološkem oddelku. [ted:647263-2023](https://ted.europa.eu/en/notice/-/detail/647263-2023)
- **Saw** 2023-07-02: Centrum Onkologii Ziemi Lubelskiej im. św. Jana z Dukli, „Dostawa Aparatu HDR dla Brachyterapii w ramach zadania Narodowej Strategii Onkologicznej pn. „Doposażenie zakładów radioterapii”– wymiana aparatów HDR na lata  (award notice of 2021-07-01, CPV 33151000). [source](https://ted.europa.eu/en/notice/-/detail/396407-2021)  
  **Predicted** If a buyer's TED award notice shows it bought a CT, MRI or radiotherapy unit, expect its call for repair and maintenance of medical equipment that names that kind of device within one year either side of the 3rd anniversary of the award. Window closes 2025-07-01.  
  **Happened** 2024-04-09, 282 days later: Centrum Onkologii Ziemi Lubelskiej im. św. Jana z Dukli, „Usługa przeprowadzenia przeglądów okresowych, konserwacji, kontroli bezpieczeństwa elektrycznego, napraw w ramach pogwarancyjnej obsługi technicznej akceleratora Radixact X oraz urządzeń i systemów z nim współpracujących w COZL” COZL/DZP/AW/3411/PN-41/24. [ted:209200-2024](https://ted.europa.eu/en/notice/-/detail/209200-2024)
- **Saw** 2023-07-02: Narodowy Instytut Onkologii im. Marii Skłodowskiej-Curie – Państwowy Instytut Badawczy, Oddział w Krakowie, Umożliwienie realizacji procedury radioterapii protonowej w odniesieniu do pacjentów z nowotworami zlokalizowanymi poza narządem wzroku poprzez wytworzenie i do (award notice of 2021-07-01, CPV 33151000). [source](https://ted.europa.eu/en/notice/-/detail/55040-2021)  
  **Predicted** If a buyer's TED award notice shows it bought a CT, MRI or radiotherapy unit, expect its call for repair and maintenance of medical equipment that names that kind of device within one year either side of the 3rd anniversary of the award. Window closes 2025-07-01.  
  **Happened** 2023-10-27, 117 days later: Narodowy Instytut Onkologii im. Marii Skłodowskiej–Curie - Państwowy Instytut Badawczy, Świadczenie  usług serwisowych aparatury medycznej i laboratoryjnej, PN-210/23/KK. [ted:657448-2023](https://ted.europa.eu/en/notice/-/detail/657448-2023)
- **Saw** 2023-07-02: Szpital Specjalistyczny im. Stefana Żeromskiego SPZOZ w Krakowie, Zakup i dostawa wraz z montażem i uruchomieniem 1 szt. tomografu komputerowego oraz przeszkoleniem pracowników Zamawiającego, przeprowadzenie testów akceptacyjn (award notice of 2021-07-01, CPV 33115000). [source](https://ted.europa.eu/en/notice/-/detail/180637-2021)  
  **Predicted** If a buyer's TED award notice shows it bought a CT, MRI or radiotherapy unit, expect its call for repair and maintenance of medical equipment that names that kind of device within one year either side of the 3rd anniversary of the award. Window closes 2025-07-01.  
  **Happened** 2023-07-26, 24 days later: Szpital Specjalistyczny im. Stefana Żeromskiego SPZOZ w Krakowie, Wykonanie przeglądów okresowych sprzętu medycznego na potrzeby Oddziałów Szpitalnych (76 grup). [ted:454956-2023](https://ted.europa.eu/en/notice/-/detail/454956-2023)
- **Saw** 2024-07-01: SPITALUL CLINIC DE URGENTA SF. PANTELIMON, Contract FURNIZARE RMN (award notice of 2022-07-01, CPV 33113000). [source](https://ted.europa.eu/en/notice/-/detail/101481-2022)  
  **Predicted** If a buyer's TED award notice shows it bought a CT, MRI or radiotherapy unit, expect its call for repair and maintenance of medical equipment that names that kind of device within one year either side of the 3rd anniversary of the award. Window closes 2026-07-01.  
  **Happened** 2026-04-01, 639 days later: SPITALUL CLINIC DE URGENTA SF. PANTELIMON, SERVICII DE MENTENANTA PREVENTIVA PENTRU ECHIPAMENTE SI APARATURA MEDICALA. [ted:225547-2026](https://ted.europa.eu/en/notice/-/detail/225547-2026)

Signals with no tender (false alarms): 2021-07-01 Centre hospitalier de Perpignan; 2022-07-01 Universitätsklinikum Regensburg; 2023-07-02 centre hospitalier reg unvt de tours.
Tenders with no signal (misses): [ted:825074-2026](https://ted.europa.eu/en/notice/-/detail/825074-2026) 2026-11-27; [ted:825459-2026](https://ted.europa.eu/en/notice/-/detail/825459-2026) 2026-11-27; [ted:825784-2026](https://ted.europa.eu/en/notice/-/detail/825784-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
