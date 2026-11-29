# PROVEN: Poland: Medical Research Agency project numbers

**Idea.** When the Medical Research Agency publishes the ranking list of a call, every project recommended for funding has a project number; hospitals, medical universities and institutes quote it in the tenders they pay from the grant (study drugs, research services, insurance, laboratory tests, equipment).
**Rule.** If the Medical Research Agency recommends a project for funding in a published ranking list, expect a tender notice quoting the project number within 1095 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** Agencja Badań Medycznych: ranking lists published with the result announcement of each call

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 380 in the file, 237 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 19%: 44 of 237 (95% interval 14% to 24%) |
| Baseline 1: same organisations, random days away from the signal's own window | 99% (organisation level; after the signal: 99%; n=113) |
| Baseline 2: matched organisations without the signal | 97% (114 control organisations) |
| Same organisations, same length of time just before the signal | 100% |
| Lift over random days | 1.00 (95% interval 0.97 to 1.03) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.02 (95% interval 0.98 to 1.06) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 0 of 73 codes ever seen in a notice |
| Lead time (signal to tender) | median 328.5 days; middle half 210.0 to 513.5; 100% at least 30 days ahead (n=44) |
| Real tenders in scope | 265905; caught 126 (0.1%); missed 265779 |
| Of those in Viran's dataset | 747 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 257 | 10% (26) | 0.0% (70 of 265905) | 1.01 |
| balanced | 730 | 237 | 19% (44) | 0.1% (126 of 265905) | 1.00 |
| wide | 1095 | 196 | 20% (39) | 0.1% (148 of 265905) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 237 scoreable signals (need 30)
- PASS **hit rate**: 19%, 95% interval 14% to 24% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 65 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.00 (95% interval 0.97 to 1.03) over a baseline of 99%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 328.5 days (need 30)
- PASS **holds after the cut date**: cut 2023-09-27: before 20% (35 of 177), after 15% (9 of 60)

## Leakage
- Signals with any linked tender: 65. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 73; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 8.

## Out of time
- cut 2023-09-27: before 20% (35 of 177), after 15% (9 of 60). Holds.

## Organisations
- 98 organisations in the signals, 76 found as buyers in the corpus (64 exact name, 12 by name inside name, 0 by key words, 0 by national id); 22 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-07-09: Pomorski Uniwersytet Medyczny w Szczecinie, call 2021/ABM/01: project recommended for funding (9,769,125 PLN) (2021/ABM/01/00015). [source](https://abm.gov.pl/download/1/2985/Chorobyrzadkielistarankingowa02072021.pdf)  
  **Predicted** If the Medical Research Agency recommends a project for funding in a published ranking list, expect a tender notice quoting the project number within 1095 days. Window closes 2023-07-09.  
  **Happened** 2022-02-04, 210 days later: Pomorski Uniwersytet Medyczny w Szczecinie, Usługa nadzoru nad realizacją niekomercyjnego badania klinicznego (Contract Research Organization - CRO) do umowy nr 2021/ABM/01/00015-00 z dnia 5.08.2021r.. [ted:62485-2022](https://ted.europa.eu/en/notice/-/detail/62485-2022)
- **Saw** 2022-06-14: Narodowy Instytut Geriatrii, Reumatologii i Rehabilitacji im. prof. dr hab. med. Eleonory Reicher, call 2022/ABM/01: project recommended for funding (0 PLN) (2022/ABM/01/00004). [source](https://abm.gov.pl/download/1/4284/ListarankingowaNBK2022-sig.pdf)  
  **Predicted** If the Medical Research Agency recommends a project for funding in a published ranking list, expect a tender notice quoting the project number within 1095 days. Window closes 2024-06-13.  
  **Happened** 2024-01-11, 576 days later: Narodowy Instytut Geriatrii, Reumatologii i Rehabilitacji im. prof. dr hab. med. Eleonory Reicher, Dostawa leków do niekomercyjnego badania klinicznego NINTOC-TU. [ted:19072-2024](https://ted.europa.eu/en/notice/-/detail/19072-2024)
- **Saw** 2023-03-30: Instytut Matki i Dziecka, call 2022/ABM/03: project recommended for funding (14,446,599 PLN) (2022/ABM/03/00007). [source](https://abm.gov.pl/download/1/6751/Listarankingowakonkursunabadaniahead-to-head-ABM20223-sig.pdf)  
  **Predicted** If the Medical Research Agency recommends a project for funding in a published ranking list, expect a tender notice quoting the project number within 1095 days. Window closes 2025-03-29.  
  **Happened** 2023-07-19, 111 days later: Instytut Matki i Dziecka, Kompleksowa usługa CRO (ang. Contract Research Organization) w niekomercyjny badaniu klinicznym w dwóch ośrodkach wraz z przygotowaniem, konfiguracją, udostępnieniem systemu eCRF wraz z modułem IWRS. [ted:438798-2023](https://ted.europa.eu/en/notice/-/detail/438798-2023)
- **Saw** 2024-02-29: Narodowy Instytut Onkologii im. Marii Skłodowskiej-Curie - Państwowy Instytut Badawczy, call 2023/ABM/03: project recommended for funding (21,800,838 PLN) (2023/ABM/03/00004). [source](https://abm.gov.pl/download/1/7731/2EPI-Listarankingowa-20240228-sig.pdf)  
  **Predicted** If the Medical Research Agency recommends a project for funding in a published ranking list, expect a tender notice quoting the project number within 1095 days. Window closes 2026-02-28.  
  **Happened** 2025-07-23, 510 days later: Narodowy Instytut Onkologii im. Marii Skłodowskiej-Curie - Państwowy Instytut Badawczy, Wyłonienie podmiotu, który zorganizuje i przeprowadzi rekrutację uczestników do pierwszego etapu badania naukowego „MULTI-PONS: Kontynuacja obserwacyjnego kohortowego badania prospektywnego PONS w zakresie monitorowania zjawiska wielochorobowości w populacji Polski”.. [ted:482062-2025](https://ted.europa.eu/en/notice/-/detail/482062-2025)
- **Saw** 2024-11-05: Uniwersytecki Szpital Kliniczny w Poznaniu, call 2024/ABM/01: project recommended for funding (17,966,010 PLN) (2024/ABM/01/00056). [source](https://abm.gov.pl/download/1/8669/ListarankingowaNBK24-sig.pdf)  
  **Predicted** If the Medical Research Agency recommends a project for funding in a published ranking list, expect a tender notice quoting the project number within 1095 days. Window closes 2026-11-05.  
  **Happened** 2025-09-25, 324 days later: Uniwersytecki Szpital Kliniczny w Poznaniu, Świadczenie kompleksowych usług w zakresie laboratorium centralnego na wykonanie profilu steroidowego w moczu w ramach eksperymentu badawczego. [ted:626212-2025](https://ted.europa.eu/en/notice/-/detail/626212-2025)

Signals with no tender (false alarms): 2021-02-02 Invicta sp. z o.o. w Gdańsku (2020/ABM/01/00095); 2022-11-08 Applicant named in the ranking list (2022/ABM/04/00015); 2023-09-18 Uniwersytecki Szpital Kliniczny nr 4 w Lublinie (2023/ABM/02/00019).
Tenders with no signal (misses): [ted:824547-2026](https://ted.europa.eu/en/notice/-/detail/824547-2026) 2026-11-27; [ted:824549-2026](https://ted.europa.eu/en/notice/-/detail/824549-2026) 2026-11-27; [ted:824553-2026](https://ted.europa.eu/en/notice/-/detail/824553-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
