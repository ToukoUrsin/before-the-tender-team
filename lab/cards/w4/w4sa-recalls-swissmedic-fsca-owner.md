# DEAD: Swissmedic field safety notice for a device model: its known owners tender the same device class

**Idea.** When a ventilator, pump, heart-support or anaesthesia model gets a field safety corrective action in Europe, the hospitals known to own that model tender a replacement.
**Rule.** If a hospital named a device model in an earlier notice and that model gets a field safety corrective action on the Swissmedic list, expect its call for tenders in the same device class within 365 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** Swissmedic list of field safety corrective actions (FSCA), joined to model names in TED notices

**Verdict: DEAD.** no better than the same organisations on a random day: lift 1.01, interval 0.92 to 1.10, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 2505 in the file, 1871 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 34%: 633 of 1871 (95% interval 32% to 36%) |
| Baseline 1: same organisations, random days away from the signal's own window | 34% (organisation level; after the signal: 34%; n=1871) |
| Baseline 2: matched organisations without the signal | 13% (1289 control organisations) |
| Same organisations, same length of time just before the signal | 36% |
| Lift over random days | 1.01 (95% interval 0.92 to 1.10) |
| Lift over matched organisations | 2.60 (95% interval 2.28 to 2.97) |
| Lead time (signal to tender) | median 121.0 days; middle half 41.0 to 223.0; 78% at least 30 days ahead (n=633) |
| Real tenders in scope | 64888; caught 1779 (2.7%); missed 63109 |
| Of those in Viran's dataset | 741 in scope, 27 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 2077 | 22% (461) | 1.6% (1053 of 64888) | 1.02 |
| balanced | 365 | 1871 | 34% (633) | 2.7% (1779 of 64888) | 1.01 |
| wide | 540 | 1525 | 41% (623) | 3.3% (2163 of 64888) | 0.94 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1871 scoreable signals (need 30)
- PASS **hit rate**: 34%, 95% interval 32% to 36% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.01 (95% interval 0.92 to 1.10) over a baseline of 34%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 2.60 (95% interval 2.28 to 2.97) over a baseline of 13%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 121.0 days (need 30)
- FAIL **holds after the cut date**: cut 2024-12-20: before 36% (471 of 1324), after 30% (162 of 547)

## Leakage
- Signals with any linked tender: 954. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 26 (4.1%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-12-20: before 36% (471 of 1324), after 30% (162 of 547). Does not hold.

## Organisations
- 916 organisations in the signals, 911 found as buyers in the corpus (901 exact name, 6 by name inside name, 4 by key words, 0 by national id); 5 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-08-23: Uniwersytecki Szpital Dziecięcy w Krakowie, Swissmedic field safety corrective action Vk_20230818_25 (B. Braun Melsungen AG): Spaceplus Infusomat 8719050. Owner evidence: TED notice 489804-2023 of 2023-08-11 names the model.. [source](https://fsca.swissmedic.ch/mep/#?q=Vk_20230818_25)  
  **Predicted** If a hospital named a device model in an earlier notice and that model gets a field safety corrective action on the Swissmedic list, expect its call for tenders in the same device class within 365 days. Window closes 2024-08-22.  
  **Happened** 2023-10-03, 41 days later: Uniwersytecki Szpital Dziecięcy w Krakowie, DOSTAWA PREPARATÓW DO SPORZĄDZANIA ŻYWIENIA POZAJELITOWEGO I OSPRZĘT DO POMPY STRZYKAWKOWEJ. [ted:593616-2023](https://ted.europa.eu/en/notice/-/detail/593616-2023)
- **Saw** 2024-03-11: Institutul Regional de Oncologie Iasi, Swissmedic field safety corrective action Vk_20240311_06 (Drägerwerk AG & Co. KGaA): Perseus A500 MK06000. Owner evidence: TED notice 379575-2023 of 2023-06-26 names the model.. [source](https://fsca.swissmedic.ch/mep/#?q=Vk_20240311_06)  
  **Predicted** If a hospital named a device model in an earlier notice and that model gets a field safety corrective action on the Swissmedic list, expect its call for tenders in the same device class within 365 days. Window closes 2025-03-11.  
  **Happened** 2024-07-10, 121 days later: Institutul Regional de Oncologie Iasi, ACHIZIȚIE DE APARATURĂ MEDICALĂ ȘI ECHIPAMENTE MEDICALE PENTRU INSTITUTUL REGIONAL DE ONCOLOGIE IAȘI - Proiect „ONCO-PERFMED – Performanță pentru pacientul oncologic la Institutul Regional de Oncologie Iași”. [ted:412080-2024](https://ted.europa.eu/en/notice/-/detail/412080-2024)
- **Saw** 2024-10-15: Samodzielny Publiczny Zakład Opieki Zdrowotnej - Szpital Uniwersytecki nr 2 im. dr Jana Biziela w Bydgoszczy, Swissmedic field safety corrective action Vk_20241011_20 (Datex-Ohmeda Inc.): Giraffe OmniBed Carestation . Owner evidence: TED notice 604162-2024 of 2024-10-08 names the model.. [source](https://fsca.swissmedic.ch/mep/#?q=Vk_20241011_20)  
  **Predicted** If a hospital named a device model in an earlier notice and that model gets a field safety corrective action on the Swissmedic list, expect its call for tenders in the same device class within 365 days. Window closes 2025-10-15.  
  **Happened** 2025-05-26, 223 days later: Samodzielny Publiczny Zakład Opieki Zdrowotnej - Szpital Uniwersytecki nr 2 im. dr Jana Biziela w Bydgoszczy, NZP/37/P/25 Dostawa urządzeń medycznych. [ted:339137-2025](https://ted.europa.eu/en/notice/-/detail/339137-2025)
- **Saw** 2025-07-22: SAMODZIELNY PUBLICZNY ZAKŁAD OPIEKI ZDROWOTNEJ W KĘPNIE, Swissmedic field safety corrective action Vk_20250718_24 (Fresenius Kabi AG): Agilia Connect Z0195XX, Z0196XX, Z0197XX. Owner evidence: TED notice 454728-2025 of 2025-07-11 names the model.. [source](https://fsca.swissmedic.ch/mep/#?q=Vk_20250718_24)  
  **Predicted** If a hospital named a device model in an earlier notice and that model gets a field safety corrective action on the Swissmedic list, expect its call for tenders in the same device class within 365 days. Window closes 2026-07-22.  
  **Happened** 2025-08-05, 14 days later: Samodzielny Publiczny Zakład Opieki Zdrowotnej, Dostawa sprzętu medycznego w ramach projektu „Modernizacja oraz doposażenie Szpitalnego Oddziału Ratunkowego w Mławie oraz Pracowni diagnostycznych współpracujących z SOR w celu podniesienia jakości i dostępności doświadczeń zdrowotnych pacjentów SPZOZ w Mławie”. [ted:512581-2025](https://ted.europa.eu/en/notice/-/detail/512581-2025)
- **Saw** 2025-07-22: Wojewódzki Szpital Zespolony im. L. Rydygiera w Toruniu, Swissmedic field safety corrective action Vk_20250718_24 (Fresenius Kabi AG): Agilia Connect Z0195XX, Z0196XX, Z0197XX. Owner evidence: TED notice 70771-2023 of 2023-02-03 names the model.. [source](https://fsca.swissmedic.ch/mep/#?q=Vk_20250718_24)  
  **Predicted** If a hospital named a device model in an earlier notice and that model gets a field safety corrective action on the Swissmedic list, expect its call for tenders in the same device class within 365 days. Window closes 2026-07-22.  
  **Happened** 2026-05-15, 297 days later: Wojewódzki Szpital Zespolony im. L. Rydygiera w Toruniu, Dostawa wyrobów medycznych z podziałem na 15 zadań.. [ted:332569-2026](https://ted.europa.eu/en/notice/-/detail/332569-2026)

Signals with no tender (false alarms): 2021-02-16 Serviciul de Ambulanță Județean Iași; 2023-07-05 Azienda ospedaliera universitaria policlinico G. Martino di Messina; 2024-11-19 Stadt Leipzig, Branddirektion.
Tenders with no signal (misses): [ted:824574-2026](https://ted.europa.eu/en/notice/-/detail/824574-2026) 2026-11-27; [ted:824618-2026](https://ted.europa.eu/en/notice/-/detail/824618-2026) 2026-11-27; [ted:824715-2026](https://ted.europa.eu/en/notice/-/detail/824715-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
