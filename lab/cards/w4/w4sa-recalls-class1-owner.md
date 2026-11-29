# DEAD: FDA Class I recall of a device model: its known owners tender the same device class

**Idea.** When a ventilator, pump, balloon pump or anaesthesia machine gets a Class I recall, the hospitals known to own that model will tender a replacement.
**Rule.** If a hospital named a device model in an earlier notice and that model gets an FDA Class I recall, expect its call for tenders in the same device class within 365 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** openFDA device enforcement reports (Class I), joined to model names in TED notices

**Verdict: DEAD.** no better than the same organisations on a random day: lift 0.99, interval 0.91 to 1.08, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 2005 in the file, 1759 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 36%: 633 of 1759 (95% interval 34% to 38%) |
| Baseline 1: same organisations, random days away from the signal's own window | 36% (organisation level; after the signal: 36%; n=1759) |
| Baseline 2: matched organisations without the signal | 20% (1175 control organisations) |
| Same organisations, same length of time just before the signal | 39% |
| Lift over random days | 0.99 (95% interval 0.91 to 1.08) |
| Lift over matched organisations | 1.84 (95% interval 1.64 to 2.06) |
| Lead time (signal to tender) | median 117.0 days; middle half 44.0 to 224.0; 79% at least 30 days ahead (n=633) |
| Real tenders in scope | 60009; caught 1720 (2.9%); missed 58289 |
| Of those in Viran's dataset | 661 in scope, 24 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 1868 | 23% (437) | 1.7% (1036 of 60009) | 0.99 |
| balanced | 365 | 1759 | 36% (633) | 2.9% (1720 of 60009) | 0.99 |
| wide | 540 | 1489 | 41% (614) | 3.5% (2077 of 60009) | 0.94 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1759 scoreable signals (need 30)
- PASS **hit rate**: 36%, 95% interval 34% to 38% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.99 (95% interval 0.91 to 1.08) over a baseline of 36%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 1.84 (95% interval 1.64 to 2.06) over a baseline of 20%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 117.0 days (need 30)
- FAIL **holds after the cut date**: cut 2024-11-20: before 35% (434 of 1233), after 38% (199 of 526)

## Leakage
- Signals with any linked tender: 880. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 28 (4.4%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-11-20: before 35% (434 of 1233), after 38% (199 of 526). Does not hold.

## Organisations
- 696 organisations in the signals, 688 found as buyers in the corpus (677 exact name, 8 by name inside name, 3 by key words, 0 by national id); 8 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-10-27: Consorcio Corporació Sanitària Parc Taulí de Sabadell, FDA Class I recall Z-0107-2022 (Smiths Medical ASD Inc.): CADD-Solis VIP ambulatory infusion pump, Model Numbers:  a. 21-2120-0105-02L  b. 21-2120-0. Owner evidence: TED notice 276503-2021 of 2021-06-02 names the model.. [source](https://api.fda.gov/device/enforcement.json?search=recall_number:%22Z-0107-2022%22)  
  **Predicted** If a hospital named a device model in an earlier notice and that model gets an FDA Class I recall, expect its call for tenders in the same device class within 365 days. Window closes 2022-10-27.  
  **Happened** 2022-06-08, 224 days later: CONSORCIO CORPORACIÓ SANITÀRIA PARC TAULÍ DE SABADELL, SUMINISTRO DE MATERIAL FUNGIBLE EQUIPOS INFUSIÓN SUERO. [ted:307024-2022](https://ted.europa.eu/en/notice/-/detail/307024-2022)
- **Saw** 2024-08-14: Consorcio Corporació Sanitària Parc Taulí de Sabadell, FDA Class I recall Z-2421-2024 (Smiths Medical ASD Inc.): CADD-Solis Ambulatory Infusion Pumps, Model 2100. Intended for the following uses:  Indica. Owner evidence: TED notice 276503-2021 of 2021-06-02 names the model.. [source](https://api.fda.gov/device/enforcement.json?search=recall_number:%22Z-2421-2024%22)  
  **Predicted** If a hospital named a device model in an earlier notice and that model gets an FDA Class I recall, expect its call for tenders in the same device class within 365 days. Window closes 2025-08-14.  
  **Happened** 2025-06-04, 294 days later: CONSORCIO CORPORACIÓ SANITÀRIA PARC TAULÍ DE SABADELL, SUMINISTRO DE MATERIAL DE SOLUCIONES INFUSIÓN, LIMPIEZA Y IRRIGACIÓN. [ted:361515-2025](https://ted.europa.eu/en/notice/-/detail/361515-2025)
- **Saw** 2025-05-07: Kliniczny Szpital Wojewódzki nr 2 im. Św. Jadwigi Królowej w Rzeszowie, FDA Class I recall Z-1625-2025 (GE Medical Systems China Co., Ltd.): GE Healthcare CARESTATION 620 A1, Model/REF Number 1012-9620-000. anesthesia systems ; GE . Owner evidence: TED notice 43813-2025 of 2025-01-22 names the model.. [source](https://api.fda.gov/device/enforcement.json?search=recall_number:%22Z-1625-2025%22)  
  **Predicted** If a hospital named a device model in an earlier notice and that model gets an FDA Class I recall, expect its call for tenders in the same device class within 365 days. Window closes 2026-05-07.  
  **Happened** 2025-06-20, 44 days later: Kliniczny Szpital Wojewódzki nr 2 im. św. Jadwigi Królowej w Rzeszowie, Zakup i dostawy wyrobów medycznych oraz sprzętu medycznego. [ted:399493-2025](https://ted.europa.eu/en/notice/-/detail/399493-2025)
- **Saw** 2025-05-07: Region Östergötland, FDA Class I recall Z-1625-2025 (GE Medical Systems China Co., Ltd.): GE Healthcare CARESTATION 620 A1, Model/REF Number 1012-9620-000. anesthesia systems ; GE . Owner evidence: TED notice 353119-2022 of 2022-07-01 names the model.. [source](https://api.fda.gov/device/enforcement.json?search=recall_number:%22Z-1625-2025%22)  
  **Predicted** If a hospital named a device model in an earlier notice and that model gets an FDA Class I recall, expect its call for tenders in the same device class within 365 days. Window closes 2026-05-07.  
  **Happened** 2025-05-20, 13 days later: Region Östergötland, Ventilatorslangar. [ted:324379-2025](https://ted.europa.eu/en/notice/-/detail/324379-2025)
- **Saw** 2025-11-26: Szpital Specjalistyczny im. Świętej Rodziny Samodzielny Publiczny Zakład Opieki Zdrowotnej, FDA Class I recall Z-0430-2026 (CareFusion 303, Inc.): BD Alaris infusion Pump Module 8100, REF: 8100;   KIT, BEZEL ASSY 8100BD, REF: 49000437;  . Owner evidence: TED notice 43517-2024 of 2024-01-23 names the model.. [source](https://api.fda.gov/device/enforcement.json?search=recall_number:%22Z-0430-2026%22)  
  **Predicted** If a hospital named a device model in an earlier notice and that model gets an FDA Class I recall, expect its call for tenders in the same device class within 365 days. Window closes 2026-11-26.  
  **Happened** 2026-03-23, 117 days later: SAMODZIELNY PUBLICZNY ZAKŁAD OPIEKI ZDROWOTNEJ, Sukcesywna dostawa leków dla SPZOZ w Grodzisku Wielkopolskim. [ted:199314-2026](https://ted.europa.eu/en/notice/-/detail/199314-2026)

Signals with no tender (false alarms): 2021-02-10 Gottsegen György Országos Kardiológiai Intézet; 2023-10-04 HOSPITAL CLINICO SAN CARLOS DE MADRID; 2024-10-23 Samodzielny Publiczny Specjalistyczny Zakład Opieki Zdrowotnej „Zdroje”.
Tenders with no signal (misses): [ted:824618-2026](https://ted.europa.eu/en/notice/-/detail/824618-2026) 2026-11-27; [ted:824715-2026](https://ted.europa.eu/en/notice/-/detail/824715-2026) 2026-11-27; [ted:824721-2026](https://ted.europa.eu/en/notice/-/detail/824721-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
